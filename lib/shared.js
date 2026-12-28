/* Server helpers for the Vercel functions in /api. No npm packages: Node's crypto and fetch only.

   Sign-in, memberships and paywall flags live in Supabase (tables profiles and paywall, functions
   is_member, is_admin, get_paywall, set_paywall). The viewer's Supabase access token arrives as
   "Authorization: Bearer <token>"; Supabase checks it, so these helpers never see a password.

   Environment variables (Vercel -> Project -> Settings -> Environment Variables):
   SUPABASE_URL, SUPABASE_KEY   optional overrides; default to the public values in config.js
   R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET
                        Cloudflare R2 S3 credentials; videos are served as short-lived signed links
   PUBLIC_VIDEO_BASE    fallback while R2 is not set up: a public folder URL holding epNN.mp4 (paywall NOT enforced) */
const crypto = require('crypto');

const SB_URL = (process.env.SUPABASE_URL || 'https://uunbndrocnohsicgiqdm.supabase.co').replace(/\/$/, '');
const SB_KEY = process.env.SUPABASE_KEY || 'sb_publishable_nd3-B_p48ErIHqVgA9-D6w_Al_xJkoi';

function bearer(req){
  const m = String(req.headers.authorization || '').match(/^Bearer\s+([A-Za-z0-9._-]{20,})$/);
  return m ? m[1] : '';
}

/* Calls a Supabase SQL function, as the viewer when a token is given, else anonymously. */
async function rpc(fn, args = {}, token = ''){
  const r = await fetch(`${SB_URL}/rest/v1/rpc/${fn}`, {
    method: 'POST', cache: 'no-store', signal: AbortSignal.timeout(10000),   // a stuck database becomes an error the page can show, not an endless wait
    headers: {apikey: SB_KEY, Authorization: `Bearer ${token || SB_KEY}`, 'Content-Type': 'application/json'},
    body: JSON.stringify(args)
  });
  if (!r.ok) throw Object.assign(new Error(`${fn} ${r.status} ${(await r.text()).slice(0, 200)}`), {status: r.status});
  return r.json();
}

/* Paywall flags: {"ep05": {"video": true}, ...}. Anything not listed is free. */
let PW = null, PWAT = 0; // kept 20 s per server instance so each video link doesn't wait on the database
async function getPaywall(fresh){
  if (!fresh && PW && Date.now() - PWAT < 20000) return PW;
  const v = await rpc('get_paywall'); PW = v && typeof v === 'object' ? v : {}; PWAT = Date.now(); return PW;
}

async function setPaywall(map, req){
  const t = bearer(req); if (!t) throw Object.assign(new Error('sign in first'), {status: 401});
  try { const r = await rpc('set_paywall', {flags: map}, t); PW = null; return r; }
  catch(e){ throw Object.assign(new Error(e.status === 401 || /admins only|42501/.test(e.message) ? 'admins only' : e.message), {status: e.status === 401 ? 401 : /admins only|42501/.test(e.message) ? 403 : 502}); }
}

async function isAdmin(req){ const t = bearer(req); if (!t) return false; try { return (await rpc('is_admin', {}, t)) === true; } catch(e){ return false; } }

/* THE single subscriber check: signed in, and an active membership in Supabase (admins always pass).
   When payments arrive, the payment webhook only has to keep profiles.membership_status / member_until current. */
async function isMember(req){ const t = bearer(req); if (!t) return false; try { return (await rpc('is_member', {}, t)) === true; } catch(e){ return false; } }

/* ---------- signed in at all (no membership needed) ----------
   Supabase signs access tokens with the project's JWT keys. New projects publish public keys (ES256/RS256) at
   /auth/v1/.well-known/jwks.json, so most tokens are checked right here with no round trip; anything else is
   asked of /auth/v1/user. Good answers are remembered per server instance until the token expires (5 min at most). */
let JWKS = null, JWKSAT = 0;
const OKT = new Map();
const b64u = s => Buffer.from(String(s).replace(/-/g, '+').replace(/_/g, '/'), 'base64');
async function jwks(){
  if (JWKS && Date.now() - JWKSAT < 600000) return JWKS;
  try { const r = await fetch(`${SB_URL}/auth/v1/.well-known/jwks.json`, {headers: {apikey: SB_KEY}, signal: AbortSignal.timeout(5000)}); JWKS = r.ok ? ((await r.json()).keys || []) : []; }
  catch(e){ JWKS = []; }
  JWKSAT = Date.now(); return JWKS;
}
async function localCheck(t){
  const [h, p, sig] = t.split('.'); if (!sig) return null;
  let head, body; try { head = JSON.parse(b64u(h)); body = JSON.parse(b64u(p)); } catch(e){ return null; }
  if (!/^(ES256|RS256)$/.test(head.alg || '')) return null;
  const jwk = (await jwks()).find(k => k.kid === head.kid); if (!jwk) return null;
  try {
    const key = crypto.createPublicKey({key: jwk, format: 'jwk'});
    const ok = crypto.verify('sha256', Buffer.from(h + '.' + p), head.alg === 'ES256' ? {key, dsaEncoding: 'ieee-p1363'} : key, b64u(sig));
    return ok ? body : false;
  } catch(e){ return null; }
}
async function signedIn(req){
  const t = bearer(req); if (!t) return false;
  const now = Date.now() / 1000, hit = OKT.get(t); if (hit && hit > now) return true;
  let body = await localCheck(t);
  if (body === false) return false;
  if (body === null){
    try {
      const r = await fetch(`${SB_URL}/auth/v1/user`, {headers: {apikey: SB_KEY, Authorization: `Bearer ${t}`}, cache: 'no-store', signal: AbortSignal.timeout(10000)});
      if (!r.ok) return false;
      try { body = JSON.parse(b64u(t.split('.')[1])); } catch(e){ body = {}; }
      body.role = body.role || 'authenticated';
    } catch(e){ throw Object.assign(new Error('sign-in service not reachable'), {status: 503}); }   // not "signed out": the player offers Try again
  }
  if (body.role !== 'authenticated' || (body.exp && body.exp < now)) return false;
  if (OKT.size > 5000) OKT.clear();
  OKT.set(t, Math.min(body.exp || now + 300, now + 300));
  return true;
}


/* AWS Signature V4 query presign, as used by Cloudflare R2's S3 API (region "auto"). */
function presign({accountId, accessKeyId, secret, bucket, key, expires = 600, now = new Date(), host, method = 'GET', disposition, query}){ // query: extra signed params (e.g. list-type for listing a prefix) // disposition: signed response-content-disposition (admin downloads) // method PUT/DELETE used by upload scripts
  const h = host || `${accountId}.r2.cloudflarestorage.com`, region = host ? 'us-east-1' : 'auto';
  const amz = now.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, ''), day = amz.slice(0, 8);
  const scope = `${day}/${region}/s3/aws4_request`;
  const enc = s => encodeURIComponent(s).replace(/[!'()*]/g, c => '%' + c.charCodeAt(0).toString(16).toUpperCase());
  const path = host ? '/' + key.split('/').map(enc).join('/') : `/${enc(bucket)}/` + key.split('/').map(enc).join('/');
  const q = {'X-Amz-Algorithm': 'AWS4-HMAC-SHA256', 'X-Amz-Credential': `${accessKeyId}/${scope}`, 'X-Amz-Date': amz, 'X-Amz-Expires': String(expires), 'X-Amz-SignedHeaders': 'host'};
  if (disposition) q['response-content-disposition'] = disposition;
  if (query) Object.assign(q, query);
  const qs = Object.keys(q).sort().map(k => `${enc(k)}=${enc(q[k])}`).join('&');
  const creq = [method, path, qs, `host:${h}\n`, 'host', 'UNSIGNED-PAYLOAD'].join('\n');
  const sts = ['AWS4-HMAC-SHA256', amz, scope, crypto.createHash('sha256').update(creq).digest('hex')].join('\n');
  const hm = (k, d) => crypto.createHmac('sha256', k).update(d).digest();
  const sk = hm(hm(hm(hm('AWS4' + secret, day), region), 's3'), 'aws4_request');
  return `https://${h}${path}?${qs}&X-Amz-Signature=${crypto.createHmac('sha256', sk).update(sts).digest('hex')}`;
}

/* ---------- feature flags (supabase/026_feature_flags.sql) ----------
   An episode whose series list gives it "flag": "<key>" is for platform admins only until that flag is switched on
   (admin page, Settings). A flag the database doesn't have, or a database that can't be reached, counts as off. */
const fs = require('fs'), path = require('path');
const LISTS = ['episodes.json', 'science.json', 'vedas.json', 'eng.json', 'sci.json', 'comp.json', 'num.json', 'mon.json'];
let EPF = null, DUE = {};
function episodeFlag(id){
  if (!EPF){
    EPF = {};
    for (const f of LISTS){
      let l = []; try { l = JSON.parse(fs.readFileSync(path.join(__dirname, '..', f), 'utf8')); } catch(e){}
      for (const e of Array.isArray(l) ? l : []) {
        if (e && e.id && e.flag) EPF[e.id] = String(e.flag);
        if (e && e.id && Date.parse(e.added) > Date.now()) DUE[e.id] = Date.parse(e.added);
      }
    }
  }
  return EPF[id] || '';
}
let FF = null, FFAT = 0; // kept 20 s per server instance, like the paywall flags
async function getFlags(){
  if (FF && Date.now() - FFAT < 20000) return FF;
  try { const v = await rpc('feature_flags'); FF = v && typeof v === 'object' ? v : {}; FFAT = Date.now(); } catch(e){ FF = FF || {}; }
  return FF;
}
/* true when this episode is behind a flag that is still off, or its "added" time (a Sunday release) is still to come
   (callers then let only admins through) */
async function flaggedOff(id){ const f = episodeFlag(id); if (DUE[id] > Date.now()) return true; return !!f && (await getFlags())[f] !== true; }

module.exports = {flaggedOff, episodeFlag, getFlags, getPaywall, setPaywall, isAdmin, isMember, signedIn, presign, rpc, bearer, SB_URL, SB_KEY};
