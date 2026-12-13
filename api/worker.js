/* POST /api/worker  (Claude's cloud sessions; header X-Worker-Token, checked against the hash in worker_access)
   {op: 'presign', method: 'GET'|'PUT', keys: ['hi/ep02.mp4', ...]} -> {urls: [...]}  short-lived R2 links (1 hour)
   so media can be uploaded or fetched from a session without a temporary deployment. Making dub lines with the
   saved Sarvam key goes through /api/dub with the same header. Kunal can turn this off in Admin > Voices. */
const {rpc, presign} = require('../lib/shared.js');
const okKey = k => typeof k === 'string' && /^[A-Za-z0-9][A-Za-z0-9_.\/-]{0,200}$/.test(k) && !k.includes('..') && !k.includes('//');

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).end();
  const t = String(req.headers['x-worker-token'] || '');
  let ok = false; try { ok = t.length >= 32 && (await rpc('worker_ok', {p_token: t})) === true; } catch(e){}
  if (!ok) return res.status(403).json({error: 'not allowed'});
  const b = typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {});
  if (b.op !== 'presign') return res.status(400).json({error: 'unknown op'});
  const method = b.method === 'PUT' ? 'PUT' : 'GET', keys = Array.isArray(b.keys) ? b.keys.slice(0, 200) : [];
  if (!keys.length || !keys.every(okKey)) return res.status(400).json({error: 'bad keys'});
  const E = process.env;
  return res.status(200).json({urls: keys.map(key => presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key, expires: 3600, method}))});
};
