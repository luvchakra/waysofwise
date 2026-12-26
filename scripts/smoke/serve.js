/* A temporary copy of the site on this machine, made by the real build step (lib/brand-build.js) and served by vercel.json's
   rules, for the final check while Vercel's own build can't be opened (docs/releases.md). It reads the live database, the
   way a build waiting to go live does; it has no storage key and sends no crash emails.
     node scripts/smoke/serve.js 4173        prints "ready" */
const fs = require('fs'), http = require('http'), path = require('path');
const ROOT = path.join(__dirname, '..', '..'), PUB = path.join(ROOT, 'public'), PORT = +process.argv[2] || 4173;
const HEAD = JSON.parse(fs.readFileSync(path.join(ROOT, 'vercel.json'), 'utf8')).headers.find(h => h.source === '/(.*)').headers;
const TYPES = {html: 'text/html; charset=utf-8', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml', webp: 'image/webp', png: 'image/png', jpg: 'image/jpeg', ico: 'image/x-icon', woff2: 'font/woff2', webmanifest: 'application/manifest+json'};

async function answer(q, r){
  const u = new URL(q.url, 'http://x'); let p = path.posix.normalize(decodeURIComponent(u.pathname));
  q.query = Object.fromEntries(u.searchParams);
  // the copy has no https, so the rule that turns http into https is left out
  for (const h of HEAD) if (h.key !== 'Strict-Transport-Security') r.setHeader(h.key, h.value.replace('; upgrade-insecure-requests', ''));
  const e = /^\/e\/([^/]+)$/.exec(p); if (e){ p = '/api/e'; q.query.id = e[1]; }
  if (/^\/api\/[a-z]+$/.test(p) && fs.existsSync(path.join(ROOT, p + '.js'))){
    r.status = c => { r.statusCode = c; return r; }; r.send = b => { r.end(b); return r; };
    r.json = b => { r.setHeader('Content-Type', 'application/json'); return r.send(JSON.stringify(b)); };
    return require(path.join(ROOT, p + '.js'))(q, r);
  }
  if (p === '/') p = '/index'; if (!path.extname(p)) p += '.html';
  const f = path.join(PUB, p);
  if (!f.startsWith(PUB + path.sep) || !fs.existsSync(f)){ r.statusCode = 404; return r.end('not found'); }
  r.setHeader('Content-Type', TYPES[path.extname(f).slice(1)] || 'application/octet-stream'); fs.createReadStream(f).pipe(r);
}

require('../../lib/brand-build.js').build(PUB).then(() => http.createServer((q, r) => { answer(q, r).catch(e => { console.error(q.url, e); r.statusCode = 500; r.end(); }); }).listen(PORT, '127.0.0.1', () => console.log('ready')));
