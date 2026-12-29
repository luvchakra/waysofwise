#!/usr/bin/env node
/* TV mode check: drives the real pages with a TV remote (arrow keys, OK, Back, media keys) and fails when something
   can't be reached or doesn't answer. Uses a small copy of the site on this machine: a pretend sign-in and one short
   test video for every episode, so it needs no account, no internet and never touches the live site.
   node production/tools/tv_check.js [--shots DIR]   run the checks (needs Playwright with Chromium, and ffmpeg)
   node production/tools/tv_check.js --serve 8000    only serve that copy (the Android app's emulator test and play_check.js use it) */
const fs = require('fs'), path = require('path'), os = require('os'), http = require('http'), {execFileSync} = require('child_process');
const ROOT = path.join(__dirname, '..', '..'), arg = k => { const i = process.argv.indexOf(k); return i < 0 ? '' : process.argv[i + 1]; };
const TYPES = {html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml', webp: 'image/webp', png: 'image/png', jpg: 'image/jpeg', woff2: 'font/woff2', webm: 'video/webm', webmanifest: 'application/manifest+json'};
const VIDEO = process.env.TV_VIDEO || path.join(os.tmpdir(), 'tv_check.webm');   // TV_VIDEO: a real episode, for the store pictures
if (!fs.existsSync(VIDEO)) execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc=size=360x640:rate=10:duration=130', '-f', 'lavfi', '-i', 'sine=frequency=220:duration=130', '-c:v', 'libvpx', '-deadline', 'realtime', '-b:v', '200k', '-g', '10', '-c:a', 'libopus', VIDEO]);
const SESSION = {access_token: 'test', refresh_token: 'test', token_type: 'bearer', expires_in: 1e6, expires_at: 4e9, user: {id: '00000000-0000-0000-0000-000000000000', email: 'tv@example.com', user_metadata: {display_name: 'Tara'}}};
function send(req, res, file){
  const size = fs.statSync(file).size, type = TYPES[path.extname(file).slice(1)] || 'application/octet-stream', m = /bytes=(\d+)-(\d*)/.exec(req.headers.range || '');
  const a = m ? +m[1] : 0, z = m && m[2] ? +m[2] : size - 1;
  res.writeHead(m ? 206 : 200, {'Content-Type': type, 'Accept-Ranges': 'bytes', 'Content-Length': z - a + 1, 'Cache-Control': 'no-store', ...(m ? {'Content-Range': `bytes ${a}-${z}/${size}`} : {})});
  fs.createReadStream(file, {start: a, end: z}).pipe(res);
}
const server = http.createServer((req, res) => {
  const u = new URL(req.url, 'http://localhost'), json = x => { res.writeHead(200, {'Content-Type': 'application/json'}); res.end(JSON.stringify(x)); };
  let p = path.posix.normalize(decodeURIComponent(u.pathname));
  if (p === '/__video.webm') return send(req, res, VIDEO);
  if (p === '/api/video') return json({url: '/__video.webm', ttl: 600});
  if (p.startsWith('/api/')) return json({});
  if (p === '/sb/auth/v1/user') return json(SESSION.user);
  if (p === '/sb/auth/v1/settings') return json({external: {google: true, email: true}});
  if (p.startsWith('/sb/')) return json(p.endsWith('my_account') ? {signed_in: true, email: SESSION.user.email} : p.endsWith('my_profile') ? {display_name: 'Tara'} : {});
  if (p === '/') p = '/index'; if (!path.extname(p)) p += '.html';
  const file = path.join(ROOT, p); if (!file.startsWith(ROOT) || !fs.existsSync(file)) { res.writeHead(404); return res.end('not found'); }
  if (p === '/config.js') { res.writeHead(200, {'Content-Type': 'text/javascript'});   // the pretend sign-in service, and signed in unless /?out=1 was opened
    return res.end(fs.readFileSync(file, 'utf8').replace(/SUPABASE_URL: '[^']+'/, "SUPABASE_URL: location.origin + '/sb'")
      .replace('/* Sign-in state shared by every page', () => `(function(){ var k = 'sb-' + window.WOTW.SUPABASE_URL.replace(/^https:\\/\\//, '').split('.')[0] + '-auth-token'; if (/[?&]out=1/.test(location.search)) sessionStorage.setItem('testout', '1'); if (sessionStorage.getItem('testout')) localStorage.removeItem(k); else localStorage.setItem(k, ${JSON.stringify(JSON.stringify(SESSION))}); })();\n/* Sign-in state shared by every page`)); }
  send(req, res, file);
});
if (process.argv.includes('--serve')) { server.listen(+arg('--serve') || 8000, () => console.log('serving')); return; }

const {chromium} = require('playwright');
server.listen(0, async () => {
  const O = `http://localhost:${server.address().port}`, SHOTS = arg('--shots'); let bad = 0, n = 0;
  if (SHOTS) fs.mkdirSync(SHOTS, {recursive: true});
  const b = await chromium.launch({args: ['--autoplay-policy=no-user-gesture-required']});
  // exactly what a 1080p Android TV gives a web page
  const c = await b.newContext({viewport: {width: 960, height: 540}, deviceScaleFactor: 2, serviceWorkers: 'block', userAgent: 'Mozilla/5.0 (Linux; Android 14; TV) AppleWebKit/537.36 Chrome/130 Safari/537.36 WaysOfWiseTV/1.0'});
  c.setDefaultTimeout(8000); const p = await c.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
  const ok = (name, v, more = '') => { n++; if (!v) bad++; console.log(`${v ? 'ok  ' : 'FAIL'} ${name}${v ? '' : ' ' + JSON.stringify(more)}`); };
  const shot = async name => { if (SHOTS) { await p.waitForTimeout(500); await p.screenshot({path: path.join(SHOTS, name + '.png')}); } };
  const key = async (k, times = 1) => { for (let i = 0; i < times; i++) { await p.keyboard.press(k); await p.waitForTimeout(90); } };
  const at = () => p.evaluate(() => { const a = document.activeElement, r = a.getBoundingClientRect(); return {tag: a.tagName, id: a.id, cls: a.className, href: a.getAttribute('href') || '', inside: r.top >= 0 && r.bottom <= innerHeight + 1 && r.left >= 0 && r.right <= innerWidth + 1}; });
  const vid = () => p.evaluate(() => { const v = document.querySelector('.stage video'); return v ? {t: v.currentTime, paused: v.paused, ep: location.hash} : {}; });
  const is = async (name, f, ms = 6000) => { const v = await p.waitForFunction(f, null, {timeout: ms}).then(() => true, () => false); ok(name, v, v || await at()); };

  /* Home */
  await p.goto(O + '/'); await p.waitForFunction(() => document.activeElement.id === 'feat', null, {timeout: 5000}).catch(() => {});
  ok('Home starts on the big Play card', (await at()).id === 'feat', await at()); await shot('home');
  await key('ArrowDown'); ok('down reaches the series tiles', /pal/.test((await at()).cls), await at());
  await key('ArrowRight'); ok('right moves one tile', (await at()).href === '/vedas' || (await at()).href === '/superstitions', await at()); await p.waitForTimeout(500); await shot('home-tiles');
  await p.locator('#feat').focus(); for (let i = 0; i < 4 && !/fbk|icon/.test((await at()).cls); i++) await key('ArrowUp'); for (let i = 0; i < 3 && (await at()).cls !== 'fbk'; i++) await key(i ? 'ArrowLeft' : 'ArrowRight');
  ok('the Feedback button in the top bar can be reached', (await at()).cls === 'fbk' && (await at()).inside, await at()); await shot('home-feedback');
  const got = new Set(); await p.evaluate(() => scrollTo(0, 0)); await p.locator('.pal').first().focus();
  for (let i = 0; i < 8; i++) { got.add((await at()).href); if (i === 3) { await key('ArrowDown'); await key('ArrowLeft', 4); } else await key('ArrowRight'); }
  ok('all eight series can be reached', got.size === 8, [...got]);
  await key('ArrowDown', 2); await p.waitForTimeout(600); ok('down reaches the story shelves, in full view', (await at()).cls === 'ep' && (await at()).inside, await at()); await shot('home-shelf');
  await key('ArrowRight', 9); await p.waitForTimeout(700); ok('a shelf scrolls along with the highlight', (await at()).cls === 'ep' && (await at()).inside, await at());
  await key('Escape'); await p.waitForTimeout(700); ok('Back returns to the top of Home first', await p.evaluate(() => scrollY < 50 && document.activeElement.id === 'feat'));
  ok('Back at the top of Home closes the app', await p.evaluate(() => wotwBack() === false));

  /* a series page and its episodes */
  await p.locator('.pal').first().focus(); await key('Enter'); await is('OK opens the series', () => location.pathname === '/whisker' && document.activeElement.id === 'play'); await shot('series');
  await key('ArrowDown', 3); await p.waitForTimeout(500); ok('down reaches the episodes', (await at()).cls === 'ep' && (await at()).inside, await at()); await shot('series-episodes');
  await p.locator('#chips a').nth(1).focus(); await key('Enter'); await p.waitForTimeout(700); ok('OK on Season 2 goes to its first episode', await p.evaluate(() => !!document.activeElement.closest('#s2 .ep'))); await p.locator('#s1 .ep').first().focus();
  await key('ArrowRight', 2); const ep = (await at()).href; await key('Enter');

  /* the player */
  await p.waitForURL(/season/); await is('OK on an episode plays it at once', () => { const v = document.querySelector('.stage video'); return v && !v.paused && v.currentTime > 0.3; });
  await shot('player-controls');
  await key('Enter'); ok('OK pauses', (await vid()).paused); await key('Enter'); await p.waitForTimeout(200); ok('OK plays again', !(await vid()).paused);
  let t = (await vid()).t; await key('ArrowRight', 2); ok('right skips 20 s in two presses', (await vid()).t - t > 18, await vid());
  t = (await vid()).t; await key('ArrowLeft'); ok('left goes back 10 s', (await vid()).t < t - 7, await vid());
  await is('the controls fade while it plays', () => !document.body.classList.contains('tvui') && getComputedStyle(document.querySelector('.ctl')).visibility === 'hidden', 8000); await shot('player-video-only');
  for (const [k, want] of [['MediaPlayPause', true], ['MediaPlayPause', false], ['MediaPause', true], ['MediaPlay', false]]) { await p.evaluate(k => dispatchEvent(new KeyboardEvent('keydown', {key: k})), k); await p.waitForTimeout(150); ok(`${k} works`, (await vid()).paused === want); }
  const over = await p.evaluate(() => { const S = innerHeight * 9 / 16, L = (innerWidth - S) / 2, R = L + S; document.body.classList.add('tvui'); return ['.meta', '.rail', 'header.top .ttl', '#sug'].filter(q => { const r = (document.querySelector(location.hash).querySelector(q) || document.querySelector(q)).getBoundingClientRect(); return r.right > L + 1 && r.left < R - 1; }); });
  ok('the title, buttons and stories never cover the video', !over.length, over);
  const cut = await p.evaluate(() => [...document.querySelectorAll('header.top h1, .tvkeys, #sug .row, ' + location.hash + ' .meta, ' + location.hash + ' .rail .act, ' + location.hash + ' .ctl')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.left < 40 || r.right > innerWidth - 40 || r.top < 20 || r.bottom > innerHeight - 10); }).map(e => e.className));
  ok('nothing sits at the very edge of the screen', !cut.length, cut);
  await key('ArrowDown'); ok('down goes to the play button', (await at()).cls === 'ppb', await at());
  await key('ArrowUp'); ok('up from there goes to Settings', /qb/.test((await at()).cls), await at());
  await key('Enter'); ok('OK opens Settings', await p.locator('.qm').count() === 1); await shot('player-settings');
  await key('ArrowDown'); ok('the menu keeps the highlight', await p.evaluate(() => !!document.activeElement.closest('.qm')));
  await key('Escape'); ok('Back closes only the menu', await p.locator('.qm').count() === 0 && /season/.test(p.url())); ok('and returns to Settings', /qb/.test((await at()).cls), await at());
  await key('ArrowRight'); ok('right goes to the suggested stories', await p.evaluate(() => !!document.activeElement.closest('#sug'))); await shot('player-stories');
  const before = (await vid()).ep; await key('Enter'); await is('OK there plays the next story', new Function(`const v = document.querySelector('.stage video'); return location.hash !== '${before}' && v && !v.paused && v.currentTime > 0.2`));
  await key('Escape'); await is('Back leaves the player for the series page', () => location.pathname === '/whisker');
  await is('with the highlight back on that episode', new Function(`return document.activeElement.getAttribute('href') === '${ep}'`));
  await key('Escape'); await is('Back goes up to Home', () => location.pathname === '/');

  /* the very last page of a season, and every tile that has a language choice */
  await p.evaluate(() => { location.href = '/season?s=1#ep12'; }); await is('the last episode plays', () => location.hash === '#ep12' && document.querySelector('.stage video')?.currentTime > 0.2);
  await key('ArrowDown'); await key('ArrowUp', 2); ok('the Language button can be reached', /lgb/.test((await at()).cls), await at()); await key('Enter'); await shot('player-language'); await key('Escape');
  await p.evaluate(() => wotwRemote('next')); await is('Next after the last episode shows the season page, ready for OK', () => !!document.activeElement.closest('.fin-s')); await p.waitForTimeout(700); await shot('player-season-end');
  await key('ArrowUp'); await is('up goes back to the episode', () => { const f = document.getElementById('feed'); return Math.round(f.scrollTop / f.clientHeight) === 11; });

  /* sums to answer (Numbers) */
  const q = JSON.parse(fs.readFileSync(path.join(ROOT, 'num.json'))).find(e => e.quiz && e.video && e.quiz[0].t0 < 100);
  if (q) {
    await p.evaluate(u => { location.href = u; }, `/season?series=num&s=${q.season || 1}#${q.id}`); await p.waitForFunction(() => document.querySelector('.stage video')?.currentTime > 0.2, null, {timeout: 8000}).catch(() => {});
    await p.evaluate(t => { document.querySelector('.stage video').currentTime = t; }, q.quiz[0].t0 + 0.5);
    await is('a sum puts the highlight on its answers', () => !!document.activeElement.closest('.qz')); await shot('player-sum');
    await key('ArrowDown', q.quiz[0].ans); await key('Enter'); await is('OK answers it', () => !!document.querySelector('.qzf.ok'));
  }
  /* leaving the app pauses the story */
  await p.evaluate(() => { const v = document.querySelector('.stage video'); v.currentTime = 1; return v.play(); });
  await p.evaluate(() => { Object.defineProperty(document, 'hidden', {value: true, configurable: true}); document.dispatchEvent(new Event('visibilitychange')); }); await p.waitForTimeout(300);
  ok('switching to another app pauses it', await p.evaluate(() => [...document.querySelectorAll('.stage video, .stage audio')].every(m => m.paused)));

  /* the other pages, and signed out */
  for (const u of ['/library', '/vedas', '/superstitions', '/english', '/science', '/computers', '/numbers', '/money']) { await p.goto(O + u); await is(`${u} starts with a highlight`, () => document.activeElement !== document.body); if (u === '/library' || u === '/science') await shot(u.slice(1)); }
  /* story search: type, OK goes to the first story, Back from the story returns to the same list */
  await p.goto(O + '/search'); await is('/search starts on the search box', () => document.activeElement.id === 'q'); await shot('search');
  await p.keyboard.type('moon'); await is('typing finds stories', () => !!document.querySelector('#out .ep')); await key('ArrowDown'); ok('down reaches the ages', !!(await p.evaluate(() => document.activeElement.closest('#ages'))), await at());
  await key('ArrowUp'); ok('up goes back to the box', (await at()).id === 'q', await at()); await key('Enter'); ok('OK goes to the first story', (await at()).cls === 'ep' && (await at()).inside, await at()); await shot('search-found');
  await key('Enter'); await is('OK opens it', () => location.pathname === '/season'); await p.waitForSelector('.stage video'); await p.evaluate(() => wotwBack()); if (new URL(p.url()).pathname === '/season') await p.evaluate(() => wotwBack()).catch(() => {});
  await is('Back returns to the search, still filled in', () => location.pathname === '/search' && document.querySelector('#q')?.value === 'moon' && !!document.querySelector('#out .ep'));
  await p.goto(O + '/feedback'); await is('/feedback starts with a highlight', () => document.activeElement !== document.body); await shot('feedback');
  await p.locator('[name=kind]').first().focus(); await key('ArrowRight'); await key('Enter'); ok('OK picks "A problem"', await p.evaluate(() => document.querySelector('[name=kind]:checked').value) === 'issue', await at());
  for (let i = 0; i < 8 && (await at()).id !== 't'; i++) await key('ArrowDown'); ok('down reaches the message', (await at()).id === 't', await at());
  for (let i = 0; i < 4 && (await at()).id !== 'go'; i++) await key('ArrowDown'); ok('and then Send', (await at()).id === 'go', await at()); await shot('feedback-send');
  /* the pop-up about the privacy page (privacyask.js) keeps the highlight inside it */
  await p.route('**/sb/**my_account', r => r.fulfill({json: {signed_in: true, privacy: 'ask'}})); await p.goto(O + '/'); await is('the privacy pop-up starts on "No, thank you"', () => document.activeElement.dataset.agree === 'no'); await shot('privacy');
  await key('ArrowLeft'); ok('left reaches "Yes, I agree"', await p.evaluate(() => document.activeElement.dataset.agree) === 'yes', await at()); await key('Enter'); await is('OK asks the grown-up sum', () => !!document.activeElement.closest('.gt'));
  for (let i = 0; i < 2; i++) await p.evaluate(() => wotwBack()); await is('Back returns to the pop-up', () => !!document.querySelector('dialog.pask:modal') && !!document.activeElement.closest('.pask button')); await p.evaluate(() => wotwBack()); await is('and Back again closes it, still on Home', () => !document.querySelector('.pask') && location.pathname === '/'); await p.unroute('**/sb/**my_account');
  await p.goto(O + '/?out=1'); await is('signed out: the highlight starts on "I have an account"', () => document.activeElement.classList.contains('si')); await shot('welcome');
  await key('Enter'); await is('OK opens the log-in page on the email box', () => location.pathname === '/account' && document.activeElement.id === 'email'); await shot('login');
  await p.keyboard.type('a@b.co'); await key('ArrowDown'); ok('down goes on to the password', (await at()).id === 'pw', await at());
  await key('ArrowDown'); ok('and then to Log in', (await at()).id === 'sub', await at());
  ok('no Google button, which Google blocks inside TV apps', !(await p.locator('#g').isVisible()));
  await key('Escape'); await is('Back goes to the welcome page', () => location.pathname === '/');
  ok('no script errors', !errs.length, errs);

  /* everyone else: nothing of this is loaded */
  const c2 = await b.newContext({serviceWorkers: 'block'}), p2 = await c2.newPage(), seen = []; p2.on('request', r => seen.push(new URL(r.url()).pathname));
  await p2.goto(O + '/'); await p2.goto(O + '/season?s=1#ep01'); ok('phones and computers never load TV mode', !seen.some(x => /^\/tv\./.test(x)) && !(await p2.evaluate(() => document.documentElement.classList.contains('tv'))));

  /* story search and the age guide on a phone and a computer: nothing typed leaves the device */
  for (const [what, view] of [['phone', {width: 360, height: 740}], ['computer', {width: 1280, height: 800}], ['small computer', {width: 910, height: 700}]]) {
    const cs = await b.newContext({viewport: view, serviceWorkers: 'block'}), q = await cs.newPage(), qe = [], sent = []; cs.setDefaultTimeout(8000); q.on('pageerror', e => qe.push(e.message)); q.on('request', r => sent.push(r.url() + (r.postData() || '')));
    const pic = async x => { if (SHOTS) { await q.waitForTimeout(400); await q.screenshot({path: path.join(SHOTS, `${what.replace(' ', '-')}-${x}.png`)}); } }, wide = () => q.evaluate(() => document.documentElement.scrollWidth <= innerWidth && [...document.querySelectorAll('.appbar .icon')].filter(i => i.checkVisibility()).every(i => { const r = i.getBoundingClientRect(); return r.width >= 40 && r.right <= innerWidth; }) && [...document.querySelectorAll('.toplinks a')].every(a => a.scrollWidth <= a.clientWidth));
    await q.goto(O + '/'); await q.waitForSelector('#sh-mon .ep'); ok(`${what}: every series on Home says its age`, await q.evaluate(() => [...document.querySelectorAll('.pal .age')].filter(a => /^Ages \d+\+$/.test(a.textContent)).length) === 8); ok(`${what}: Home fits`, await wide()); await pic('home');
    await q.goto(O + '/science'); await q.waitForSelector('.sea .age'); ok(`${what}: every level says its age`, (await q.locator('.sea .age').allInnerTexts()).join() === 'Ages 6+,Ages 9+,Ages 12+,Ages 3+'); ok(`${what}: Science fits`, await wide()); await pic('science');
    if (what === 'phone'){ /* the bottom tabs: every word in full, and the Series tab opens all eight */
      const cut = () => q.evaluate(() => [...document.querySelectorAll('.tabbar a, .sersh nav a')].filter(a => { const r = a.getBoundingClientRect(); return a.scrollWidth > a.clientWidth || r.height < 44 || r.left < 0 || r.right > innerWidth || r.bottom > innerHeight; }).map(a => a.innerText)), tabs = q.locator('.tabbar a');
      ok('phone: four tabs, and Series says which one is open', (await tabs.allInnerTexts()).join() === 'Home,Science,Search,Library' && await q.locator('.tabbar [aria-current]').innerText() === 'Science', await tabs.allInnerTexts());
      for (const width of [320, 360, 412]){ await q.setViewportSize({width, height: 740}); await q.click('.tabbar .ser'); await q.waitForTimeout(350); ok(`phone ${width}: no tab or series name is cut`, await q.locator('.sersh nav a').count() === 8 && !(await cut()).length, await cut()); if (width === 360) await pic('series'); await q.keyboard.press('Escape'); ok(`phone ${width}: and it closes`, !await q.locator('.sersh').isVisible()); }
      await q.setViewportSize(view); await q.click('.tabbar .ser'); await q.click('.sersh a[href="/money"]'); await q.waitForURL(/\/money$/); ok('phone: one tap goes to a series', await q.locator('.tabbar .ser').innerText() === 'Money'); }
    await q.click('.appbar a[href="/search"]:visible, .tabbar a:not(.ser)[href="/search"]:visible'); await q.waitForSelector('.shows a'); ok(`${what}: Search fits`, await wide()); await pic('search');
    await q.fill('#q', 'elefant'); await q.waitForSelector('#out a[href*="sci36"]'); ok(`${what}: a misspelt word finds the story`, /elephant/.test(await q.innerText('#note')), await q.innerText('#note')); await pic('search-found');
    await q.click('#ages [data-a="12"]'); ok(`${what}: another age says so`, /1 story for other ages/.test(await q.innerText('#note')), await q.innerText('#note')); await q.click('[data-all]'); ok(`${what}: and one tap shows it`, await q.locator('#out .ep').count() === 1);
    await q.click('#x'); await q.click('#ages [data-a="9"]'); await q.waitForSelector('#out .sec'); ok(`${what}: an age alone lists only stories that start there`, (await q.locator('#out .sec .age').allInnerTexts()).every(a => a === 'Ages 9+')); await pic('search-age');
    ok(`${what}: nothing typed was sent`, !sent.some(u => /elefant/i.test(u))); ok(`${what}: no script errors`, !qe.length, qe); await cs.close();
  }

  /* the Language menu on a phone: a captions switch only for a dub with captions of its own */
  const c3 = await b.newContext({viewport: {width: 390, height: 844}, deviceScaleFactor: 2, hasTouch: true, isMobile: true, serviceWorkers: 'block'}); c3.setDefaultTimeout(8000);
  await c3.addInitScript(() => localStorage.setItem('wotw.lang', 'hi'));
  const menu = async vtt => { const p3 = await c3.newPage();
    await p3.route('**/episodes.json*', r => { const l = JSON.parse(fs.readFileSync(path.join(ROOT, 'episodes.json'))); l[0].langs = {hi: {name: 'हिंदी', ...(vtt ? {vtt} : {})}}; return r.fulfill({json: l}); });
    await p3.goto(O + '/season?s=1#ep01'); await p3.click('#ep01 .lgb');
    await p3.waitForSelector('#ep01 .lgm'); if (SHOTS) await p3.screenshot({path: path.join(SHOTS, `phone-language${vtt ? '-captions' : ''}.png`)});
    const r = await p3.evaluate(() => { const m = document.querySelector('#ep01 .lgm'), r = m.getBoundingClientRect(); return {sw: !!m.querySelector('[data-dcaps]'), note: !!m.querySelector('.lgn'), inside: r.left >= 0 && r.right <= innerWidth}; }); await p3.close(); return r; };
  let lm = await menu(''); ok('Hindi without its own captions: no captions switch, and the menu says why', !lm.sw && lm.note && lm.inside, lm);
  lm = await menu('/x.vtt'); ok('a dub with its own captions keeps the switch', lm.sw && !lm.note, lm);

  /* a video that won't load: a message that stays, and a Try again that really loads it (WISE-19) */
  const stuck = async (name, ctx, brk, url = '/season?s=1#ep01') => { const q = await ctx.newPage(), qe = []; q.on('pageerror', e => qe.push(e.message)); let broken = true, asked = 0;
    await q.route(brk, r => { asked++; return broken ? r.fulfill({status: 500, contentType: 'application/json', body: '{}'}) : r.fallback(); });
    await q.goto(O + url);
    const box = q.locator('.stage .netoff'), btn = box.locator('.nrt'), up = await box.waitFor({timeout: 8000}).then(() => true, () => false);
    await q.waitForTimeout(4500); ok(`${name}: the message stays`, up && await box.isVisible() && await btn.textContent() === 'Try again');
    if (SHOTS) await q.screenshot({path: path.join(SHOTS, `stuck-${name.replace(/\W+/g, '-')}.png`)});
    const press = () => ctx === c ? q.keyboard.press('Enter') : btn.click();
    if (ctx === c) ok(`${name}: the remote is on Try again`, await q.evaluate(() => document.activeElement.matches('.nrt')));
    let was = asked; await press(); await q.waitForTimeout(1500); ok(`${name}: Try again asks again, and the message is back if it fails`, asked > was && await btn.isVisible() && await btn.textContent() === 'Try again', {asked, was});
    broken = false; await press();
    ok(`${name}: Try again plays it, with sound`, await q.waitForFunction(() => { const v = document.querySelector('.stage video'); return v && !v.paused && !v.muted && v.currentTime > 0.3 && !document.querySelector('.netoff'); }, null, {timeout: 8000}).then(() => true, () => false), await q.evaluate(() => { const v = document.querySelector('.stage video'); return {paused: v.paused, muted: v.muted, t: v.currentTime}; }));
    ok(`${name}: no script errors`, !qe.length, qe); return q; };
  await (await stuck('phone, no link', c3, '**/api/video*')).close(); await (await stuck('TV, no link', c, '**/api/video*')).close();
  const p4 = await stuck('phone, broken file', c3, '**/__video.webm*');
  // it breaks in the middle: the place is kept, and the play button is a Try again too
  await p4.evaluate(() => { document.querySelector('.stage video').currentTime = 60; }); await p4.waitForTimeout(700);
  await p4.unroute('**/__video.webm*'); let cutOff = true; await p4.route('**/__video.webm*', r => cutOff ? r.fulfill({status: 500, body: ''}) : r.fallback());
  await p4.evaluate(() => { const v = document.querySelector('.stage video'); v.src = v.src.split('#')[0] + '?x'; }); await p4.waitForSelector('.netoff'); cutOff = false; await p4.click('#ep01 .ppb');
  ok('phone, breaks in the middle: carries on from the same moment', await p4.waitForFunction(() => { const v = document.querySelector('.stage video'); return !v.paused && v.currentTime > 59 && !document.querySelector('.netoff'); }, null, {timeout: 8000}).then(() => true, () => false), await p4.evaluate(() => document.querySelector('.stage video').currentTime));
  await p4.close();
  await b.close(); server.close(); console.log(`${n - bad} of ${n} checks passed`); process.exit(bad ? 1 : 0);
});
