/* Adaptive streaming (HLS) playlists. Made by production/tools/hls_batch.py into R2 hls/<base>/ (base = ep01, hi/ep01,
   vedas/v01, science/wos01, eng/eng01, sci/sci01, comp/cmp01, num/num01, mon/mon01): master.m3u8 lists 2 quality levels (0 = 360p, 2 = full size), <n>/index.m3u8 lists one level's 4-second pieces.

   The bucket is private, so the playlists are never handed out as they are. /api/video?hls=1 checks sign-in and the
   paywall exactly as for the mp4 and answers a link to here, signed for that episode for 30 minutes:
     GET /api/hls?k=<base>&e=<expires>&s=<signature>          the master playlist, its levels pointing back here
     GET /api/hls?k=<base>&e=&s=&v=<n>                        one level, every piece a signed R2 link valid until e
   &d=1 (Safari, which plays HLS itself) gives direct R2 links. Otherwise pieces load straight from R2 when the bucket
   allows the site's scripts to read it (CORS, set by the "Adaptive streaming" workflow), else through /r2/ on this site
   (vercel.json rewrite). When a link runs out mid-episode the player asks /api/video for a fresh one. */
const crypto = require('crypto');
const {presign} = require('./shared.js');
const TTL = 1800;

const r2 = () => { const E = process.env; return E.R2_ACCOUNT_ID && E.R2_ACCESS_KEY_ID && E.R2_SECRET_ACCESS_KEY && E.R2_BUCKET ? {accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET} : null; };
const BASE = /^(?:[a-z]{2}\/)?(?:vedas\/|science\/|eng\/|sci\/|comp\/|num\/|mon\/)?(?:ep\d{2,3}|v\d{2}|s\d{1,2}e\d{2}|wos\d{2,3}|eng\d{2,3}|sci\d{2,3}|cmp\d{2,3}|num\d{2,3}|mon\d{2,3})$/;
const sig = (c, k, e) => crypto.createHmac('sha256', 'hls|' + c.secret).update(k + '|' + e).digest('base64url').slice(0, 27);

/* a signed link to this endpoint (used by api/video.js) */
function link(k, ttl = TTL){
  const c = r2(); if (!c || !BASE.test(k)) return '';
  const e = Math.floor(Date.now() / 1000) + ttl;
  return `/api/hls?k=${encodeURIComponent(k)}&e=${e}&s=${sig(c, k, e)}`;
}

/* is this episode's HLS copy there? (remembered per server instance: yes for 10 min, no for 2 min) */
const HAVE = new Map();
async function ready(k){
  const c = r2(); if (!c || !BASE.test(k)) return false;
  const h = HAVE.get(k); if (h && h.until > Date.now()) return h.ok;
  let ok = false;
  try { ok = (await fetch(presign({...c, key: `hls/${k}/master.m3u8`, expires: 60, method: 'HEAD'}), {method: 'HEAD'})).ok; } catch(e){ ok = false; }
  if (HAVE.size > 2000) HAVE.clear();
  HAVE.set(k, {ok, until: Date.now() + (ok ? 600000 : 120000)});
  return ok;
}

/* playlists are small and only change when an episode is re-made: kept 5 min per server instance */
const PL = new Map();
async function playlist(c, key){
  const h = PL.get(key); if (h && h.until > Date.now()) return h.text;
  const r = await fetch(presign({...c, key, expires: 60}));
  if (!r.ok) throw Object.assign(new Error('playlist ' + r.status), {status: r.status === 404 ? 404 : 502});
  const text = await r.text();
  if (PL.size > 2000) PL.clear();
  PL.set(key, {text, until: Date.now() + 300000});
  return text;
}

/* can the site's scripts read the bucket directly? (a CORS preflight, remembered 10 min) */
let CORS = null, CORSAT = 0;
async function corsOK(c){
  if (CORS !== null && Date.now() - CORSAT < 600000) return CORS;
  try {
    const r = await fetch(`https://${c.accountId}.r2.cloudflarestorage.com/${c.bucket}/hls/`, {method: 'OPTIONS',
      headers: {Origin: 'https://waysofwise.com', 'Access-Control-Request-Method': 'GET', 'Access-Control-Request-Headers': 'range'}});
    CORS = r.ok && !!r.headers.get('access-control-allow-origin');
  } catch(e){ CORS = false; }
  CORSAT = Date.now(); return CORS;
}

async function handler(req, res){
  res.setHeader('Cache-Control', 'private, no-store');
  const sfs = req.headers['sec-fetch-site'];
  if (sfs && sfs !== 'same-origin' && sfs !== 'none') return res.status(403).send('not allowed');
  const c = r2(); if (!c) return res.status(503).send('video storage not configured');
  const k = String(req.query.k || ''), e = parseInt(req.query.e, 10) || 0, s = String(req.query.s || ''), now = Math.floor(Date.now() / 1000);
  if (!BASE.test(k) || !e || e > now + TTL + 60) return res.status(400).send('bad link');
  const want = sig(c, k, e);
  if (s.length !== want.length || !crypto.timingSafeEqual(Buffer.from(s), Buffer.from(want))) return res.status(403).send('bad link');
  if (e < now) return res.status(410).send('link expired');
  const q = `k=${encodeURIComponent(k)}&e=${e}&s=${s}${req.query.d === '1' ? '&d=1' : ''}`;
  res.setHeader('Content-Type', 'application/vnd.apple.mpegurl');
  try {
    if (req.query.v === undefined){
      const text = await playlist(c, `hls/${k}/master.m3u8`);
      return res.status(200).send(text.replace(/^(\d+)\/index\.m3u8\s*$/gm, (m, n) => `/api/hls?${q}&v=${n}`));
    }
    const v = String(req.query.v); if (!/^\d$/.test(v)) return res.status(400).send('bad level');
    const text = await playlist(c, `hls/${k}/${v}/index.m3u8`);
    const direct = req.query.d === '1' || await corsOK(c), expires = Math.max(60, e - now + 300);
    const sign = f => { const u = presign({...c, key: `hls/${k}/${v}/${f}`, expires}); return direct ? u : u.replace(/^https:\/\/[^/]+/, '/r2'); };
    return res.status(200).send(text
      .replace(/#EXT-X-MAP:URI="([^"\/]+)"/, (m, f) => `#EXT-X-MAP:URI="${sign(f)}"`)
      .replace(/^([A-Za-z0-9_.-]+\.m4s)\s*$/gm, (m, f) => sign(f)));
  } catch(err){
    res.setHeader('Content-Type', 'text/plain');
    return res.status(err.status || 502).send('playlist unavailable');
  }
}

module.exports = {handler, link, ready};
