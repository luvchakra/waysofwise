/* Server helpers for the Vercel functions in /api. No npm packages: Node's crypto and fetch only.

   Environment variables (Vercel → Project → Settings → Environment Variables):
   EDGE_CONFIG          set automatically when an Edge Config store is connected to the project
   VERCEL_API_TOKEN     a Vercel access token, used only to save paywall changes from the admin page
   VERCEL_TEAM_ID       the team that owns the Edge Config store (optional if the token's default scope owns it)
   ADMIN_PASSWORD       the admin page password (long and random)
   R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY, R2_BUCKET
                        Cloudflare R2 S3 credentials; videos are then served as short-lived signed links
   PUBLIC_VIDEO_BASE    fallback while R2 is not set up: a public folder URL holding epNN.mp4 (paywall NOT enforced) */
const crypto = require('crypto');

function edge(){
  const cs = process.env.EDGE_CONFIG || '';
  const m = cs.match(/edge-config\.vercel\.com\/(ecfg_[A-Za-z0-9]+)\?token=([^&]+)/);
  return m ? {id: m[1], token: m[2]} : null;
}

/* Paywall flags: Edge Config item "paywall" = {"ep05": true, ...}. Anything not listed is free. */
async function getPaywall(){
  const e = edge(); if (!e) return {};
  const r = await fetch(`https://edge-config.vercel.com/${e.id}/item/paywall?token=${e.token}`, {cache: 'no-store'});
  if (r.status === 404) return {};
  if (!r.ok) throw new Error('edge config read ' + r.status);
  const v = await r.json();
  return v && typeof v === 'object' ? v : {};
}

async function setPaywall(map){
  const e = edge(), tok = process.env.VERCEL_API_TOKEN;
  if (!e || !tok) throw Object.assign(new Error('Saving needs EDGE_CONFIG and VERCEL_API_TOKEN'), {status: 503});
  const team = process.env.VERCEL_TEAM_ID ? `?teamId=${encodeURIComponent(process.env.VERCEL_TEAM_ID)}` : '';
  const r = await fetch(`https://api.vercel.com/v1/edge-config/${e.id}/items${team}`, {
    method: 'PATCH', headers: {Authorization: `Bearer ${tok}`, 'Content-Type': 'application/json'},
    body: JSON.stringify({items: [{operation: 'upsert', key: 'paywall', value: map}]})
  });
  if (!r.ok) throw Object.assign(new Error('edge config write ' + r.status + ' ' + (await r.text()).slice(0, 200)), {status: 502});
}

function isAdmin(req){
  const want = process.env.ADMIN_PASSWORD || '', got = String(req.headers['x-admin-key'] || '');
  if (want.length < 8) return false;
  const a = crypto.createHash('sha256').update(want).digest(), b = crypto.createHash('sha256').update(got).digest();
  return crypto.timingSafeEqual(a, b);
}

/* Who may watch locked episodes. No paywall provider yet, so nobody: locked episodes are closed to all.
   Later this checks the viewer's login (e.g. Supabase session) and an active subscription. */
async function isMember(req){ return false; }

/* AWS Signature V4 query presign, as used by Cloudflare R2's S3 API (region "auto"). */
function presign({accountId, accessKeyId, secret, bucket, key, expires = 600, now = new Date(), host}){
  const h = host || `${accountId}.r2.cloudflarestorage.com`, region = host ? 'us-east-1' : 'auto';
  const amz = now.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, ''), day = amz.slice(0, 8);
  const scope = `${day}/${region}/s3/aws4_request`;
  const enc = s => encodeURIComponent(s).replace(/[!'()*]/g, c => '%' + c.charCodeAt(0).toString(16).toUpperCase());
  const path = host ? '/' + key.split('/').map(enc).join('/') : `/${enc(bucket)}/` + key.split('/').map(enc).join('/');
  const q = {'X-Amz-Algorithm': 'AWS4-HMAC-SHA256', 'X-Amz-Credential': `${accessKeyId}/${scope}`, 'X-Amz-Date': amz, 'X-Amz-Expires': String(expires), 'X-Amz-SignedHeaders': 'host'};
  const qs = Object.keys(q).sort().map(k => `${enc(k)}=${enc(q[k])}`).join('&');
  const creq = ['GET', path, qs, `host:${h}\n`, 'host', 'UNSIGNED-PAYLOAD'].join('\n');
  const sts = ['AWS4-HMAC-SHA256', amz, scope, crypto.createHash('sha256').update(creq).digest('hex')].join('\n');
  const hm = (k, d) => crypto.createHmac('sha256', k).update(d).digest();
  const sk = hm(hm(hm(hm('AWS4' + secret, day), region), 's3'), 'aws4_request');
  return `https://${h}${path}?${qs}&X-Amz-Signature=${crypto.createHmac('sha256', sk).update(sts).digest('hex')}`;
}

module.exports = {getPaywall, setPaywall, isAdmin, isMember, presign};
