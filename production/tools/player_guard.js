#!/usr/bin/env node
/* Player guard: fails when the web player's own text or buttons would sit on top of a voiceover caption.
   Builds a page from season.html's real CSS with the player's title block (season line, title, nugget, language chip)
   and button rail, fills it with every published episode of every series, and measures it on reference screens.
   Fails when the top bar ends below the first caption slot's top, the title block starts above text_area.captions_y1, or the rail starts left of text_area.captions_x1,
   of the 9:16 picture (production/safe-zones.json), i.e. where the renderers may put captions.
   The lock chip is left out: a locked episode doesn't play for that viewer, so no captions show under it.
   Small 16:9 phones (iPhone SE, 375x667) are not covered: there the full block reaches the middle of the picture.
   Usage: node production/tools/player_guard.js   (needs Playwright with Chromium). Run by the Caption guard workflow. */
const fs = require('fs'), path = require('path'), os = require('os');
const { chromium, devices } = require('playwright');
const ROOT = path.join(__dirname, '..', '..');
const SZ = JSON.parse(fs.readFileSync(path.join(ROOT, 'production', 'safe-zones.json'), 'utf8'));
const CAP_Y0 = SZ.caption_slots[0].y0, CAP_Y1 = SZ.text_area.captions_y1, CAP_X1 = SZ.text_area.captions_x1;
const html = fs.readFileSync(path.join(ROOT, 'season.html'), 'utf8');
const css = html.match(/<style>([\s\S]*?)<\/style>/)[1];
// season names and ages as the player shows them (config.js, from LEVELS to ageLabel)
const CFG = {}, KEY = {'episodes.json': 'whisker', 'vedas.json': 'vedas', 'science.json': 'science', 'eng.json': 'eng', 'sci.json': 'sci', 'num.json': 'num', 'comp.json': 'comp', 'mon.json': 'mon'};
const cfg = fs.readFileSync(path.join(ROOT, 'config.js'), 'utf8'); require('vm').runInNewContext(cfg.slice(cfg.indexOf('  var BIA'), cfg.indexOf('  C.isAdminViewer')), {C: CFG});
const eps = [];
for (const f of ['episodes.json', 'vedas.json', 'science.json', 'eng.json', 'sci.json', 'num.json', 'comp.json', 'mon.json']) {
  const p = path.join(ROOT, f); if (!fs.existsSync(p)) continue;
  for (const e of JSON.parse(fs.readFileSync(p, 'utf8'))) if (e && e.video) eps.push({id: f.replace('.json', '') + '/' + e.id, title: e.title || '', nugget: e.nugget || '', len: e.len || '', langs: !!e.langs, top: `${CFG.seasonName(KEY[f], e.season || 1)} · Episode ${e.n} · ${e.len || ''} · ${CFG.ageFrom(KEY[f], e.season || 1)}+`});
}
const fonts = 'file://' + path.join(ROOT, 'fonts', 'fonts.css');
const page = `<!doctype html><html><head><meta name=viewport content="width=device-width"><link rel="stylesheet" href="${fonts}"><style>${css}</style></head><body>
<header class="top"><div><nav class="gob"><a class="hm"><svg width="22" height="22"></svg><span>Home</span></a><a class="bk"><svg width="22" height="22"></svg><span>All stories</span></a><a class="fbk"><svg width="22" height="22"></svg><span>Feedback / complaints</span></a></nav><div class="ttl"><h1>The Ways of Superstitions</h1><nav class="seas"><button>Season 1</button><button>Season 2</button><button>Season 3</button></nav></div><button class="act"></button></div></header>
<main class="feed"><div class="slide"><div class="stage"><div class="meta"><small></small><button class="lgchip">Watch in Hindi</button><h2></h2><p></p><button class="tsnd"><svg width="22" height="22"></svg>Tap for sound</button></div>
<div class="rail">${'<button class="act"></button>'.repeat(5)}</div><div class="ctl"><button class="ppb"></button><button class="fsb"></button></div></div></div></main><nav class="sug"><div class="row"></div></nav></body></html>`;
const file = path.join(os.tmpdir(), 'player_guard.html'); fs.writeFileSync(file, page);
const SCREENS = [['Pixel 7', devices['Pixel 7']], ['iPhone 14 Pro Max', devices['iPhone 14 Pro Max']], ['iPhone 13 mini', devices['iPhone 13 Mini']],
  ['Galaxy S9+', devices['Galaxy S9+']], ['Galaxy S8 (360x740)', devices['Galaxy S8']], ['iPad Mini', devices['iPad Mini']],
  // The founder's phone, installed app (2026-12-22): 100dvh is ~28px taller than the page, so the bottom bar slid under the suggestions
  ['Android app 388x804, dvh 28px too tall', {viewport: {width: 388, height: 804}, dvh: 28}],
  ['Laptop 1280x720', {viewport: {width: 1280, height: 720}}], ['Desktop 1920x1080', {viewport: {width: 1920, height: 1080}}]];
(async () => {
  const b = await chromium.launch(); let bad = 0;
  // every screen twice: with the suggested videos under the player, and in full screen
  for (const [scr, opt] of SCREENS) for (const fs of [false, true]) {
    const name = scr + (fs ? ', full screen' : '');
    if (!opt) { console.log(`skip ${name}: not in this Playwright`); continue; }
    const {dvh, ...ctx} = opt, c = await b.newContext(ctx), p = await c.newPage();
    if (dvh) { await p.setContent(page.replace(css, () => css.replaceAll('100dvh', `calc(100dvh + ${dvh}px)`))); } else await p.goto('file://' + file);
    await p.evaluate(on => document.body.classList.toggle('fs', on), fs); await p.evaluate(() => document.fonts.ready);
    const r = await p.evaluate(eps => {
      const st = document.querySelector('.stage'), m = st.querySelector('.meta'), rail = st.querySelector('.rail');
      const W = st.clientWidth, H = st.clientHeight, vh = Math.min(H, W * 16 / 9), vw = vh * 9 / 16, top = (H - vh) / 2, left = (W - vw) / 2;
      let worst = [9, ''];
      // twice: as usual, and with "Tap for sound" in the nugget's place
      for (const quiet of [false, true]) { document.body.classList.toggle('asnd', quiet); for (const e of eps) {
        m.querySelector('small').textContent = e.top; m.querySelector('h2').textContent = e.title;
        m.querySelector('p').textContent = e.nugget; m.querySelector('.lgchip').style.display = e.langs ? '' : 'none';
        const y = (m.offsetTop - top) / vh; if (y < worst[0]) worst = [y, e.id + (quiet ? ', Tap for sound' : '')];
      } }
      document.body.classList.remove('asnd');
      // the top bar's buttons, series name and season chips (not its fade) must end above the captions' top
      const box = q => [...document.querySelectorAll(q)].map(n => n.getBoundingClientRect()), pic = st.getBoundingClientRect(), gob = box('.gob a').filter(g => g.width);
      const hb = Math.max(...[...box('header.top .act, header.top h1, header.top .seas'), ...gob.filter(g => g.right > pic.left)].map(g => g.bottom));
      // Home and All stories (and Feedback, on a wide screen only): whole, at least 44 px; on a wide screen beside the picture, never on it, with their words
      const side = innerWidth / innerHeight >= 1.2 && !document.body.classList.contains('fs');
      const out = gob.length === (side ? 3 : 2) && gob.every(g => g.left >= 0 && g.width >= 44 && g.height >= 44 && (!side || (g.right <= pic.left && g.width > 90)));
      const sg = document.querySelector('.sug').getBoundingClientRect(), under = sg.width && sg.left <= 0 ? sg.top : innerHeight, ctl = st.querySelector('.ctl').getBoundingClientRect().bottom;
      return {out, over: Math.round(ctl - under), meta: worst, rail: (rail.offsetLeft - left) / vw, head: (hb - st.getBoundingClientRect().top - top) / vh};
    }, eps);
    const ok = r.meta[0] >= CAP_Y1 - 0.002 && r.rail >= CAP_X1 - 0.002 && r.head <= CAP_Y0 + 0.002 && r.over <= 0 && r.out;   // over: px of the bottom bar hidden under the suggestions or off the screen
    const pc = v => (v * 100).toFixed(1) + '%';
    console.log(`${ok ? 'ok  ' : 'FAIL'} ${name}: top bar to ${pc(r.head)} (captions from ${pc(CAP_Y0)}); title block from ${pc(r.meta[0])} (${r.meta[1]}; captions end ${pc(CAP_Y1)}); rail from ${pc(r.rail)} (captions end ${pc(CAP_X1)})${r.over > 0 ? `; bottom bar cut off by ${r.over}px` : ''}${r.out ? '' : '; Home, All stories or Feedback is missing, too small, cut off or on the picture'}`);
    bad += !ok; await c.close();
  }
  await b.close(); console.log(`${eps.length} episodes checked`); process.exit(bad ? 1 : 0);
})();
