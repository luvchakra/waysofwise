/* /api/worker  (Claude's cloud sessions; token in header X-Worker-Token or ?t=, checked against the hash in worker_access)
   presign: POST {op: 'presign', method: 'GET'|'PUT', keys: [...]}  or  GET ?op=presign&method=PUT&keys=a,b
            -> {urls: [...]}  short-lived R2 links (1 hour), so media can be uploaded or fetched from a session
            without a temporary deployment. Add compact=1 for {base, query, sigs: [[date, signature], ...]}.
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
  const urls = keys.map(key => presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key, expires: 3600, method}));
  // compact=1: the shared part of the link once, then only [date, signature] per key, so a session can sign
  // hundreds of files without reading hundreds of full links.
  if (b.compact){ const u = new URL(urls[0]); u.searchParams.delete('X-Amz-Date'); u.searchParams.delete('X-Amz-Signature'); u.pathname = u.pathname.slice(0, u.pathname.length - keys[0].length);
    return res.status(200).json({base: u.origin + u.pathname, query: u.search.slice(1), sigs: urls.map(x => { const q = new URL(x).searchParams; return [q.get('X-Amz-Date'), q.get('X-Amz-Signature')]; })}); }
  return res.status(200).json({urls});
};
