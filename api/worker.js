/* /api/worker  (Claude's cloud sessions; token in header X-Worker-Token or ?t=, checked against the hash in worker_access)
   presign: POST {op: 'presign', method: 'GET'|'PUT', keys: [...]}  or  GET ?op=presign&method=PUT&keys=a,b
            -> {urls: [...]}  short-lived R2 links (1 hour), so media can be uploaded or fetched from a session
            without a temporary deployment. Add compact=1 for {base, query, sigs: [[date, signature], ...]}.
   dub:     POST {op: 'dub', job, n, voice}  or  GET ?op=dub&job=&n=&voice=  -> same answer as /api/dub
            (makes one line with the saved Sarvam key).
   bundle:  GET ?op=bundle&out=hi/work/x.tar&keys=a,b  -> packs those R2 files into one tar in R2 and answers
            {url, missing}: one link for many files.
   fill:    GET ?op=fill&job=ep05-hi  -> makes every line of the job whose file is not in R2 yet (first voice
            of each role), slowly, for up to ~45 s; answers {made, left, errors}. Call again until left is 0.
   GET is there because Claude's sessions can only reach the site through a fetch tool that sends plain GETs.
   The founder can turn this off in Admin > Voices. */
const {rpc, presign} = require('../lib/shared.js');
const {guard} = require('../lib/alert.js');
const dub = require('./dub.js');
const okKey = k => typeof k === 'string' && /^[A-Za-z0-9][A-Za-z0-9_.\/-]{0,200}$/.test(k) && !k.includes('..') && !k.includes('//');

const sign = (key, method, expires) => { const E = process.env;
  return presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key, expires: expires || 3600, method}); };
function tarHeader(name, size){
  const h = Buffer.alloc(512); h.write(name.slice(0, 99), 0); h.write('0000644\0', 100); h.write('0000000\0', 108); h.write('0000000\0', 116);
  h.write(size.toString(8).padStart(11, '0') + '\0', 124); h.write(Math.floor(Date.now()/1000).toString(8).padStart(11, '0') + '\0', 136);
  h.write('        ', 148); h.write('0', 156); h.write('ustar\0', 257); h.write('00', 263);
  let sum = 0; for (const c of h) sum += c; h.write(sum.toString(8).padStart(6, '0') + '\0 ', 148); return h; }
async function bundle(b, res){
  const keys = String(b.keys || '').split(',').filter(Boolean).slice(0, 200), out = String(b.out || '');
  if (!keys.length || !keys.every(okKey) || !okKey(out) || !out.endsWith('.tar')) return res.status(400).json({error: 'bad keys'});
  const got = new Array(keys.length); let i = 0;
  await Promise.all(Array.from({length: 8}, async () => { while (i < keys.length){ const j = i++;
    try { const r = await fetch(sign(keys[j], 'GET', 300)); got[j] = r.ok ? Buffer.from(await r.arrayBuffer()) : null; } catch(e){ got[j] = null; } } }));
  const parts = [], missing = [];
  keys.forEach((k, j) => { const d = got[j]; if (!d) return missing.push(k);
    parts.push(tarHeader(k, d.length), d); const pad = (512 - d.length % 512) % 512; if (pad) parts.push(Buffer.alloc(pad)); });
  parts.push(Buffer.alloc(1024));
  const r = await fetch(sign(out, 'PUT', 300), {method: 'PUT', body: Buffer.concat(parts)});
  if (!r.ok) return res.status(502).json({error: 'store failed ' + r.status});
  return res.status(200).json({url: sign(out, 'GET'), missing}); }

const call = (fn, req) => new Promise(done => { const r = {code: 200, setHeader(){}, status(c){ this.code = c; return this; },
  json(o){ done({code: this.code, body: o}); }, end(){ done({code: this.code, body: {}}); }}; fn(req, r); });
async function fill(b, t, res){
  const fs = require('fs'), path = require('path'), id = String(b.job || '');
  if (!/^[a-z0-9-]{3,40}$/.test(id)) return res.status(400).json({error: 'bad job'});
  let j; try { j = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'dubs', id + '.json'), 'utf8')); } catch(e){ return res.status(404).json({error: 'no such job'}); }
  const t0 = Date.now(), made = [], errors = [], todo = [];
  for (const l of j.lines){ const v = (j.cast[l.role] || [])[0]; if (!v) continue;
    const k = `${j.lang}/work/${j.episode}/${l.role}-${v}/l${String(l.n).padStart(2, '0')}.wav`;
    const h = await fetch(sign(k, 'HEAD', 300), {method: 'HEAD'}); if (!h.ok) todo.push([l.n, v]); }
  let left = todo.length;
  for (const [n, v] of todo){
    if (Date.now() - t0 > 45000) break;
    let r, tries = 0;
    do { r = await call(dub, {method: 'POST', headers: {'x-worker-token': t}, query: {}, body: {job: id, n, voice: v}});
      if (r.code === 502 && /429/.test(r.body.error || '')) await new Promise(z => setTimeout(z, 3000 * ++tries)); else break; } while (tries < 3 && Date.now() - t0 < 45000);
    if (r.code === 200){ made.push(n); left--; } else errors.push([n, r.body.error]);
    await new Promise(z => setTimeout(z, 700)); }
  return res.status(200).json({made, left, errors}); }

module.exports = guard('worker', async (req, res) => {
  res.setHeader('Cache-Control', 'no-store'); res.setHeader('X-Robots-Tag', 'noindex');
  if (req.method !== 'POST' && req.method !== 'GET') return res.status(405).end();
  const q = req.query || {}, b = req.method === 'GET' ? q : (typeof req.body === 'string' ? JSON.parse(req.body || '{}') : (req.body || {}));
  const t = String(req.headers['x-worker-token'] || q.t || '');
  let ok = false; try { ok = t.length >= 32 && (await rpc('worker_ok', {p_token: t})) === true; } catch(e){}
  if (!ok) return res.status(403).json({error: 'not allowed'});
  if (b.op === 'dub') return dub({method: 'POST', headers: {'x-worker-token': t}, query: {}, body: {job: b.job, n: Number(b.n), voice: b.voice}}, res);
  if (b.op === 'fill') return fill(b, t, res);
  if (b.op === 'bundle') return bundle(b, res);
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
});
