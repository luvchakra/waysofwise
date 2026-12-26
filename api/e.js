/* GET /e/<id>?t=<seconds>&r=<share code>   (vercel.json rewrites it to /api/e?id=<id>)
   The short link people share. It answers a tiny page with the episode's link preview (title, the episode's
   one-line lesson, its poster) for WhatsApp, Instagram, Telegram, X and iMessage, then sends the visitor
   straight on to the episode in its feed, keeping ?t= (start time) and ?r= (who shared it).
   Edge-cached for a day, so it costs nothing per visit. */
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..');
const read = f => { try { return JSON.parse(fs.readFileSync(path.join(ROOT, f), 'utf8')); } catch(e){ return []; } };
let CAT = null;
function catalog(){
  if (CAT) return CAT;
  let cfg = ''; try { cfg = fs.readFileSync(path.join(ROOT, 'config.js'), 'utf8'); } catch(e){}
  const on = k => new RegExp(k + '\\s*:\\s*true').test(cfg);
  CAT = {};
  for (const e of read('episodes.json')) if (e && e.video) CAT[e.id] = {...e, show: 'The Ways of Whisker', page: `/season?s=${Math.ceil(e.n / 12)}`};
  for (const e of read('science.json')) if (e && e.video) CAT[e.id] = {...e, show: 'The Ways of Superstitions', page: on('SCIENCE_ON_SITE') ? `/season?s=${e.season || 1}&series=superstitions` : '', ext: e.artifact};
  for (const e of read('eng.json')) if (e && e.video) CAT[e.id] = {...e, show: 'The Ways of English', page: on('ENG_ON_SITE') ? `/season?s=${e.season || 1}&series=eng` : '', ext: e.artifact};
  for (const e of read('num.json')) if (e && e.video) CAT[e.id] = {...e, show: 'The Ways of Numbers', page: on('NUM_ON_SITE') ? `/season?s=${e.season || 1}&series=num` : '', ext: e.artifact};
  for (const e of read('mon.json')) if (e && e.video) CAT[e.id] = {...e, show: 'The Ways of Money', page: on('MON_ON_SITE') ? `/season?s=${e.season || 1}&series=mon` : '', ext: e.artifact};
  for (const e of read('comp.json')) if (e && e.video) CAT[e.id] = {...e, show: 'The Ways of Computers', page: on('COMP_ON_SITE') ? `/season?s=${e.season || 1}&series=comp` : '', ext: e.artifact};
  for (const e of read('sci.json')) if (e && e.video) CAT[e.id] = {...e, show: 'The Ways of Science', page: on('SCI_ON_SITE') ? `/season?s=${e.season || 1}&series=sci` : '', ext: e.artifact};
  for (const e of read('vedas.json')) if (e && e.video) CAT[e.id] = {...e, show: 'The Way of Vedas', page: on('VEDAS_ON_SITE') ? `/season?s=${e.season || 1}&series=vedas` : '', ext: e.artifact};
  return CAT;
}
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

/* where a visitor came from, kept in their tab until they join (source.js): inside the page, so the link opens as fast as before */
let FROM = ''; try { FROM = fs.readFileSync(path.join(ROOT, 'source.js'), 'utf8').replace(/<\//g, '<\\/'); } catch(e){}

const {flaggedOff} = require('../lib/shared.js');
const {brand} = require('../lib/brand.js');
const {guard} = require('../lib/alert.js');
module.exports = guard('e', async (req, res) => {
  const id = String(req.query.id || '').toLowerCase(), c = catalog()[id];
  // an episode behind a feature flag that is still off has no public preview yet (lib/shared.js)
  const e = c && !(await flaggedOff(id)) ? c : null;
  const host = String(req.headers['x-forwarded-host'] || req.headers.host || 'waysofwise.com').replace(/[^a-z0-9.:-]/gi, '');
  const origin = `${req.headers['x-forwarded-proto'] === 'http' ? 'http' : 'https'}://${host}`;
  if (!e){ res.setHeader('Cache-Control', 'public, max-age=300'); res.writeHead(302, {Location: origin + '/'}); return res.end(); }
  const t = Math.max(0, Math.floor(+req.query.t || 0)), r = /^[a-z0-9]{8}$/.test(req.query.r || '') ? req.query.r : '';
  const q = (t ? `&t=${t}` : '') + (r ? `&r=${r}` : '');
  const to = e.page ? `${origin}${e.page}${q}#${e.id}` : /^https:\/\/claude\.ai\/artifact\/[A-Za-z0-9]+(#[a-z0-9]+)?$/.test(e.ext || '') ? e.ext : origin + '/';
  const img = origin + '/' + String(e.poster || 'img/ep01-v2.webp').replace(/\.webp$/, '.jpg');
  const mm = Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0');
  const title = `${e.title} · ${e.show}`, desc = `\u201C${e.nugget || ''}\u201D ${e.len ? '· a ' + e.len + ' story' : ''}${t ? ' · starts at ' + mm : ''}`.trim();
  const self = `${origin}/e/${e.id}`, B = await brand(), K = B.colors;
  res.setHeader('Content-Type', 'text/html; charset=utf-8');
  res.setHeader('Cache-Control', 'public, max-age=300, s-maxage=86400, stale-while-revalidate=604800');
  res.status(200).end(`<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>${esc(title)}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="${esc(desc)}">
<link rel="canonical" href="${esc(self)}">
<meta property="og:type" content="video.episode">
<meta property="og:site_name" content="${esc(B.name)}">
<meta property="og:title" content="${esc(title)}">
<meta property="og:description" content="${esc(desc)}">
<meta property="og:url" content="${esc(self)}">
<meta property="og:image" content="${esc(img)}">
<meta property="og:image:width" content="540"><meta property="og:image:height" content="960">
<meta property="og:image:alt" content="${esc(e.title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="${esc(title)}"><meta name="twitter:description" content="${esc(desc)}"><meta name="twitter:image" content="${esc(img)}">
<meta http-equiv="refresh" content="0;url=${esc(to)}">
<style>body{margin:0;background:${K.bg};color:${K.text};font:16px/1.5 system-ui,sans-serif;display:grid;place-items:center;min-height:100vh;text-align:center}a{color:${K.accent}}</style>
</head><body><p>Opening <a href="${esc(to)}">${esc(e.title)}</a>…</p>
<script>${FROM}</script>
<script>location.replace(${JSON.stringify(to).replace(/</g, '\\u003c')})</script></body></html>`);
});
