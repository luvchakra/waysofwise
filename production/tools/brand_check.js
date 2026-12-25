#!/usr/bin/env node
/* Branding (Admin -> Branding) reaches every page. No keys, no network.   node production/tools/brand_check.js
   1. With nothing changed there, the build gives exactly the files in the repository.
   2. With everything changed, nothing of the old name, address, logo or colours is left, and every script still runs.
   3. brand.js, the pages and send-email agree on what the starting values are.
   A new page or script that writes the name or a colour in a way the build can't change fails here. */
const fs = require('fs'), path = require('path'), os = require('os'), vm = require('vm');
const ROOT = path.join(__dirname, '..', '..'), B = require('../../brand.js'), {build} = require('../../lib/brand-build.js');
const bad = [], ok = (what, good, more) => { console.log((good ? 'ok   ' : 'BAD  ') + what + (good || !more ? '' : ': ' + more)); if (!good) bad.push(what); };
const files = d => fs.readdirSync(d, {withFileTypes: true}).filter(e => e.isFile()).map(e => e.name), read = (d, f) => fs.readFileSync(path.join(d, f), 'utf8');
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'wotw-brand-'));
(async () => {
  const a = path.join(tmp, 'same'), z = path.join(tmp, 'new');
  await build(a, {version: 0, settings: {}, files: {}});
  ok('with no changes every file stays as it is', files(a).filter(f => f !== 'brand.json').every(f => fs.readFileSync(path.join(a, f)).equals(fs.readFileSync(path.join(ROOT, f)))));
  ok('the server\'s own files are not on the site', !['api', 'lib', 'production', 'supabase', 'package.json', 'vercel.json', 'CLAUDE.md'].some(f => fs.existsSync(path.join(a, f))));
  ok('every page is there', files(ROOT).filter(f => /\.html$/.test(f)).every(f => fs.existsSync(path.join(a, f))) && fs.existsSync(path.join(a, 'img/logo/mark.svg')) && fs.existsSync(path.join(a, '.well-known/security.txt')));

  const png = fs.readFileSync(path.join(ROOT, 'img/app/icon-512.png')), colors = Object.fromEntries(Object.keys(B.DEFAULTS.colors).map((k, i) => [k, '#0' + i + 'abcd']));
  const settings = {name: 'Tom & Co’s Tales', short_name: 'Tom’s', legal_name: 'Tom Trust', headline: 'Big tales.', headline2: 'Small lessons.', tagline: 'Tales & more.', description: 'All of Tom’s tales.', support_email: 'hi@tales.example',
    colors, fonts: {name: 'Fredoka', heading: 'Fredoka', note: 'Fredoka', text: 'Baloo 2'}};
  await build(z, {version: 7, settings, files: Object.fromEntries(['logo', 'icon-512', 'icon-192', 'icon-180', 'icon-48', 'maskable-512', 'share'].map(n => [n, {v: 'abc123', data: png}]))});
  const text = files(z).filter(f => /\.(html|js|css|webmanifest)$/.test(f) && f !== 'brand.js'), left = re => text.flatMap(f => (read(z, f).match(re) || []).map(m => `${f}: ${m}`));
  const none = (what, re) => { const l = left(re); ok(what, !l.length, [...new Set(l)].slice(0, 8).join(' | ')); };
  none('no old name is left', /[^\n]{0,30}\b(the\s+)?ways\s+of\s+(the\s+)?wise\b[^\n]{0,20}/gi);
  none('no old support address is left', /hello@waysofwise\.com/gi);
  none('no old logo, icon or share picture is left', /mark\.svg|mark-192|apple-180\.png|\/app\/icon-|maskable-512\.png|og-brief|href="\/favicon\.svg"/g);
  none('no old font is left', /(?<=(px|em|\)|\/[\d.]+) ?'?)(Yatra One|Kalam|Inter)'?,(?! )[^;}"]{0,30}/g);
  none('no old background, text or button colour is left', /(?<!--c:\s*)(?<!['"])(#170f19|#2a1d2c|#f6eadb|#c7b3a8|#ffd166|#3a2400|#c99a2e|#342536|#3e2d40)\b|["']#1a1020["']|rgba\((23,\s*15,\s*25|255,\s*209,\s*102|242,\s*154,\s*46),/gi);
  for (const [f, want] of [['index.html', ['<title>Tom &amp; Co’s Tales</title>', 'content="All of Tom’s tales."', '<h1>Big tales. <span>Small lessons.</span></h1>', '<p>Tales &amp; more. Calm', '&copy; 2026 Tom Trust', 'https://waysofwise.com/img/brand/share-abc123.jpg']],
    ['terms.html', ['between you and Tom Trust', 'owned by Tom Trust', '<p>Tom Trust, India']], ['privacy.html', ['<p>Tom Trust (&ldquo;we', '<p>Tom Trust, India', 'mailto:hi@tales.example']], ['share.js', ["NAME = 'Tom & Co’s Tales'"]],
    ['sw.js', ["-b7'", '/img/brand/logo-abc123.png']], ['config.js', ["label: 'Admin',  c: '#ffd166'"]], ['.well-known/security.txt', ['mailto:hi@tales.example']]])
    { const t = read(z, f), miss = want.filter(w => !t.includes(w)); ok(`${f} says the new things`, !miss.length, miss.join(' | ')); }
  const m = JSON.parse(read(z, 'manifest.webmanifest')); ok('the installed app gets the new name, colours and icons', m.name === settings.name && m.short_name === 'Tom’s' && m.theme_color === colors.bg && m.icons.every(i => /^\/img\/brand\//.test(i.src) && fs.existsSync(path.join(z, i.src))));
  const broken = [];
  for (const f of text) for (const s of /\.js$/.test(f) ? [read(z, f)] : /\.html$/.test(f) ? [...read(z, f).matchAll(/<script(?![^>]*\b(?:src|type)=)[^>]*>([\s\S]*?)<\/script>/g)].map(x => x[1]) : []) try { new vm.Script(s); } catch(e){ broken.push(f + ': ' + e.message); }
  ok('every script is still valid', !broken.length, broken.join(' | '));

  const D = B.DEFAULTS, home = read(ROOT, 'index.html'), man = JSON.parse(read(ROOT, 'manifest.webmanifest')), css = read(ROOT, 'site.css'), mail = read(ROOT, 'supabase/functions/send-email/index.ts'), sql = read(ROOT, 'supabase/036_branding.sql');
  ok('the starting words in brand.js are the ones on the pages', home.includes(`<title>${D.name}</title>`) && home.includes(D.description) && home.includes(`<h1>${D.headline} <span>${D.headline2}</span></h1>`) && home.includes(D.support_email) && man.name === D.name && man.short_name === D.short_name);
  ok('the starting colours too', css.includes(`--bg:${D.colors.bg};--ink:${D.colors.text};--mute:${D.colors.muted};--acc:${D.colors.accent};`) && css.includes(`--card:${D.colors.card};`));
  ok('send-email starts from the same name, tagline and colours', mail.includes(JSON.stringify(D.name)) && mail.includes(JSON.stringify(D.tagline)) && ['email_bg', 'email_link', 'text', 'button', 'button_ink'].every(k => mail.includes(`"${D.colors[k]}": "${k}"`)));
  ok('the database accepts every setting and font of brand.js', Object.keys(D).concat(Object.keys(D.colors), Object.keys(D.fonts), B.FONTS).every(k => sql.includes(`'${k}'`)));
  const full = B.merge(settings); ok('what is saved comes back the same', JSON.stringify(B.merge(B.diff(full))) === JSON.stringify(full) && JSON.stringify(B.diff(B.merge({}))) === '{}');
  ok('a new name is also the short and legal name', B.merge({name: 'New'}).short_name === 'New' && B.merge({name: 'New'}).legal_name === 'New'); ok('straight quotes become curly', B.tidy(' Asha\'s  "Tales" ') === 'Asha’s “Tales”');
  /* two settings that take each other's old value */
  const {painter} = require('../../lib/brand-build.js'), swap = painter({version: 1, settings: {colors: {button: '#8e7dff', second: '#ffd166'}, fonts: {heading: 'Kalam', note: 'Baloo 2'}}}).paint;
  ok('two colours or fonts can swap places', swap('x.css', "a{background:#ffd166;font:1px 'Baloo 2',x}b{color:#8e7dff;font:1px Kalam,x}") === "a{background:#8e7dff;font:1px 'Kalam',x}b{color:#ffd166;font:1px 'Baloo 2',x}");
  fs.rmSync(tmp, {recursive: true, force: true});
  if (bad.length){ console.log(`::error::branding: ${bad.length} check(s) failed`); process.exit(1); }
})();
