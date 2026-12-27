/* The build step (vercel.json "buildCommand"): copies the site's files to public/ with the branding saved in
   Admin -> Branding written into them, so pages, the installed app, link previews and search engines all show the same name,
   logo and colours, with no extra request and no flash of the old ones. With nothing changed there, every file comes
   out exactly as it is in the repository.
   The settings come from the database; if it can't be reached, from the live site's own /brand.json, so a deploy during an
   outage never brings the old branding back. With neither, the build stops and the site stays as it is.
     node lib/brand-build.js [folder]          (default: public) */
const fs = require('fs'), path = require('path');
const B = require('../brand.js'), D = B.DEFAULTS, ROOT = path.join(__dirname, '..');
const SITE = 'https://waysofwise.com';
const FILES = {logo: 'png', 'icon-512': 'png', 'icon-192': 'png', 'icon-180': 'png', 'icon-48': 'png', 'maskable-512': 'png', share: 'jpg'};
const esc = s => s.replace(/&/g, '&amp;');   // the other special characters can't be in a setting (036_branding.sql)

/* ---- where the settings come from ---- */
async function fromDatabase(){
  const {rpc} = require('./shared.js'), b = await rpc('branding'), files = {};
  if (!b || typeof b.settings !== 'object') throw new Error('branding() gave no settings');
  for (const n of Object.keys(b.files || {})) if (FILES[n]) files[n] = {v: b.files[n], data: Buffer.from(await rpc('branding_file', {name: n}), 'base64')};
  return {version: b.version, settings: b.settings, files};
}
async function fromSite(){
  const get = async p => { const r = await fetch(SITE + p, {cache: 'no-store'}); if (!r.ok) throw new Error(`${p} ${r.status}`); return r; };
  const b = await (await get('/brand.json')).json(), files = {};
  for (const n of Object.keys(b.files || {})) if (FILES[n]) files[n] = {v: (/-([0-9a-f]+)\.\w+$/.exec(b.files[n]) || [])[1], data: Buffer.from(await (await get(b.files[n])).arrayBuffer())};
  return {version: b.version, settings: b.settings, files};
}
async function load(){
  let last;
  for (let i = 0; i < 4; i++){ try { return await fromDatabase(); } catch(e){ last = e; await new Promise(r => setTimeout(r, 1500 * (i + 1))); } }
  console.warn('branding: the database did not answer (' + last.message + '), using the live site\'s copy');
  return fromSite();
}

/* ---- one file ---- */
function painter({version = 0, settings = {}, files = {}}){
  const b = B.merge(settings), c = b.colors, d = D.colors, f = Object.fromEntries(Object.entries(files).map(([n, x]) => [n, `/img/brand/${n}-${x.v}.${FILES[n]}`]));
  const words = [], looks = [], fonts = [], pics = [];   // [what to find, what to write]; words get e, which escapes a setting where that is needed
  const say = (from, to, a = '', z = '') => { if (from !== to) words.push([a + from + z, e => a + e(to) + z]); };
  // whoever stands behind the site, in the legal lines
  for (const [a, z] of [['&copy; 2026 ', ''], ['<p>', ', India<br>'], ['<p>', ' (&ldquo;we&rdquo;'], ['agreement between you and ', ''], ['are owned by ', '']]) if (b.legal_name !== b.name) say(D.name, b.legal_name, a, z);
  say(D.description, b.description);
  if (b.tagline !== D.tagline){ say('Short animated stories for children, from old wisdom to school lessons.', b.tagline); say('Short animated stories for kids, from old wisdom to school lessons, each with one small lesson worth keeping.', b.tagline); }
  words.push([`<h1>${D.headline} <span>${D.headline2}</span></h1>`, e => `<h1>${e(b.headline)} <span>${e(b.headline2)}</span></h1>`]);
  if (f.share) words.push([/<meta property="og:image:alt" content="The Ways of the Wise: [^"]*">/g, e => `<meta property="og:image:alt" content="${e(b.name)}: ${e(b.tagline)}">`]);
  say(D.name, b.name); say(D.short_name, b.short_name); say(D.support_email, b.support_email);

  /* Colours. A series' own colour (--c) and colours kept in scripts (badges, charts) have a meaning and stay. */
  const hex = (from, to) => { if (from !== to) looks.push([new RegExp('(?<!--c:\\s*)(?<![\'"])' + from + '\\b', 'gi'), to]); };
  const see = (from, to) => { if (from !== to) looks.push([new RegExp('rgba\\(' + B.rgb(from).join(',\\s*') + ',', 'g'), `rgba(${B.rgb(to).join(',')},`]); };
  // words on a button that are another dark brown, and dark words on the accent colour, stay readable
  if (c.button !== d.button || c.button_ink !== d.button_ink) looks.push([/background:#ffd166;color:#[0-9a-f]{6}\b/g, `background:${c.button};color:${c.button_ink}`]);
  if (c.accent !== d.accent && B.contrast(c.accent, '#2b1a1e') < 4.5) looks.push([/background:var\(--acc\);color:#2b1a1e/g, `background:var(--acc);color:${B.contrast(c.accent, '#ffffff') > B.contrast(c.accent, '#2b1a1e') ? '#ffffff' : '#2b1a1e'}`]);
  for (const k of ['bg', 'card', 'text', 'muted', 'accent', 'button', 'button_ink', 'second']) hex(d[k], c[k]);
  for (const k of ['bg', 'accent', 'button']) see(d[k], c[k]);
  if (c.bg !== d.bg) looks.push([/(["'])#1a1020\1/g, (_, q) => q + c.bg + q]);                       // the phone's status bar and the app's opening screen
  if (c.card !== d.card || c.text !== d.text){ hex('#342536', B.mix(c.card, c.text, .06)); hex('#3e2d40', B.mix(c.card, c.text, .12)); }
  if (c.button !== d.button) for (const h of ['#c99a2e', '#c9971f']) hex(h, B.mix(c.button, '#000000', .22));
  // a font named in a script keeps the quotes it has: 'Baloo 2', \'Baloo 2\', or none
  for (const k in D.fonts) if (b.fonts[k] !== D.fonts[k]) fonts.push([new RegExp(`(?<![\\w-])(\\\\?['"])?${D.fonts[k]}(\\\\?['"])?(?=,)`, 'g'), script => (m, q, z) => q && q === z ? q + b.fonts[k] + q : q || z ? m : script ? b.fonts[k].replace(/ 2$/, ' \\\\32 ') : `'${b.fonts[k]}'`]);

  /* Pictures get a new address when they change: browsers keep /img/ for a week, and WhatsApp keeps link previews. */
  const pic = (from, n) => { if (f[n]) pics.push([from, f[n]]); };
  pic(/\/img\/logo\/mark\.svg/g, 'logo'); pic(/(?<=")\/?img\/app\/icon-192\.png/g, 'icon-192'); pic(/\/img\/app\/icon-192\.png/g, 'icon-192'); pic(/\/img\/app\/icon-512\.png/g, 'icon-512');
  pic(/\/img\/app\/apple-180\.png/g, 'icon-180'); pic(/\/img\/app\/maskable-512\.png/g, 'maskable-512');
  if (f['icon-48']) pics.push([/type="image\/svg\+xml" href="\/favicon\.svg"/g, `type="image/png" href="${f['icon-48']}"`]);
  if (f.share) pics.push([/\/img\/og-brief\.jpg/g, f.share]);

  /* t with every pair of a list replaced, all at once: what one pair wrote is never found by the next (two colours or fonts may
     swap places). arg goes to the replacements that ask for it. */
  const run = (t, list, arg) => {
    const put = [], keep = v => `\u0001${put.push(v) - 1}\u0002`;
    for (const [a, z] of list){ const to = arg === undefined ? z : z(arg); t = typeof a === 'string' ? t.split(a).join(keep(to)) : t.replace(a, (...m) => keep(typeof to === 'function' ? to(...m) : to)); }
    return put.length ? t.replace(/\u0001(\d+)\u0002/g, (_, n) => put[n]) : t;
  };
  const plain = x => x;
  const paint = (name, t) => {
    if (name === 'brand.js') return t;                       // holds the starting values themselves
    if (name === 'sw.js' && version) t = t.replace(/const C = '(wotw-v\d+)'/, (_, x) => `const C = '${x}-b${version}'`);   // installed apps fetch the new look at once
    t = run(run(t, pics), looks);
    if (!/\.html$/.test(name)) return run(/\.(js|css)$/.test(name) ? run(t, fonts, name.endsWith('.js')) : t, words, plain);
    // in a page the words are escaped, except inside its scripts
    return t.split(/(<script\b[\s\S]*?<\/script>)/).map((x, i) => run(run(x, fonts, !!(i % 2)), words, i % 2 ? plain : esc)).join('');
  };
  /* the old picture addresses still answer: installed apps and emails sent before use them */
  const extra = {'brand.json': Buffer.from(JSON.stringify({version, settings, files: f}))};
  for (const n in f) extra[f[n].slice(1)] = files[n].data;
  const over = (n, p) => { if (files[n]) extra[p] = files[n].data; }, svg = n => Buffer.from(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><image width="512" height="512" href="data:image/png;base64,${files[n].data.toString('base64')}"/></svg>`);
  over('icon-192', 'img/app/icon-192.png'); over('icon-192', 'img/logo/mark-192.png'); over('icon-512', 'img/app/icon-512.png'); over('icon-180', 'img/app/apple-180.png'); over('maskable-512', 'img/app/maskable-512.png');
  if (files.logo) extra['img/logo/mark.svg'] = svg('logo');
  if (files['icon-48']){ extra['favicon.svg'] = svg('icon-48'); const p = files['icon-48'].data, h = Buffer.alloc(22); h.writeUInt16LE(1, 2); h.writeUInt16LE(1, 4); h[6] = h[7] = 48; h.writeUInt16LE(1, 10); h.writeUInt16LE(32, 12); h.writeUInt32LE(p.length, 14); h.writeUInt32LE(22, 18); extra['favicon.ico'] = Buffer.concat([h, p]); }
  return {paint, extra, brand: b};
}

/* ---- the whole site ---- */
const skip = () => ['public', 'api', 'lib', 'scripts', 'node_modules', 'package.json', 'package-lock.json', 'vercel.json',
  ...(fs.existsSync(path.join(ROOT, '.vercelignore')) ? fs.readFileSync(path.join(ROOT, '.vercelignore'), 'utf8').split('\n').map(l => l.trim().replace(/\/$/, '')).filter(Boolean) : ['production', 'supabase', 'docs', 'tv-app', 'CLAUDE.md', 'README.md'])];
async function build(out, from){
  const p = painter(from || await load()), no = new Set(skip()); let n = 0;
  fs.rmSync(out, {recursive: true, force: true}); fs.mkdirSync(out, {recursive: true});
  for (const e of fs.readdirSync(ROOT, {withFileTypes: true})){
    if (no.has(e.name) || (e.name.startsWith('.') && e.name !== '.well-known') || path.join(ROOT, e.name) === path.resolve(out)) continue;
    const src = path.join(ROOT, e.name), dst = path.join(out, e.name);
    if (e.isDirectory()){ fs.cpSync(src, dst, {recursive: true}); continue; }
    if (/\.(html|js|css|webmanifest)$/.test(e.name)){ const t = fs.readFileSync(src, 'utf8'), z = p.paint(e.name, t); fs.writeFileSync(dst, z); if (z !== t) n++; }
    else fs.copyFileSync(src, dst);
  }
  const sec = path.join(out, '.well-known/security.txt'); if (fs.existsSync(sec)) fs.writeFileSync(sec, p.paint('security.txt', fs.readFileSync(sec, 'utf8')));
  for (const f in p.extra){ fs.mkdirSync(path.dirname(path.join(out, f)), {recursive: true}); fs.writeFileSync(path.join(out, f), p.extra[f]); }
  return {changed: n, name: p.brand.name};
}
module.exports = {build, painter, load};
if (require.main === module) build(path.resolve(ROOT, process.argv[2] || 'public')).then(r => console.log(`branding: "${r.name}", ${r.changed} files changed`), e => { console.error('branding: build stopped, the site stays as it is.', e); process.exit(1); });
