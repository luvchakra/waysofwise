/* /api/worker  (Claude's cloud sessions; token in header X-Worker-Token or ?t=, checked against the hash in worker_access)
   presign: POST {op: 'presign', method: 'GET'|'PUT', keys: [...]}  or  GET ?op=presign&method=PUT&keys=a,b
            -> {urls: [...]}  short-lived R2 links (1 hour), so media can be uploaded or fetched from a session
            without a temporary deployment.
   dub:     POST {op: 'dub', job, n, voice}  or  GET ?op=dub&job=&n=&voice=  -> same answer as /api/dub
            (makes one line with the saved Sarvam key).
   GET is there because Claude's sessions can only reach the site through a fetch tool that sends plain GETs.
   Kunal can turn this off in Admin > Voices. */
const {rpc, presign} = require('../lib/shared.js');
const dub = require('./dub.js');
const okKey = k => typeof k === 'string' && /^[A-Za-z0-9][A-Za-z0-9_.\/-]{0,200}$/.test(k) && !k.includes('..') && !k.includes('//');

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store'); res.setHeader('X-Robots-Tag', 'noindex');
  if (req.method !== 'POST' && req.method !== 'GET') return res.status(405).end();
  const q = req.query || {}, b = req.method === 'GET' ? q : (typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {}));
  const t = String(req.headers['x-worker-token'] || q.t || '');
  let ok = false; try { ok = t.length >= 32 && (await rpc('worker_ok', {p_token: t})) === true; } catch(e){}
  if (!ok) return res.status(403).json({error: 'not allowed'});
  if (b.op === 'dub') return dub({method: 'POST', headers: {'x-worker-token': t}, query: {}, body: {job: b.job, n: Number(b.n), voice: b.voice}}, res);
  if (b.op !== 'presign') return res.status(400).json({error: 'unknown op'});
  const method = b.method === 'PUT' ? 'PUT' : 'GET';
  const keys = (Array.isArray(b.keys) ? b.keys : String(b.keys || '').split(',')).filter(Boolean).slice(0, 200);
  if (!keys.length || !keys.every(okKey)) return res.status(400).json({error: 'bad keys'});
  const E = process.env;
  return res.status(200).json({urls: keys.map(key => presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key, expires: 3600, method}))});
};
