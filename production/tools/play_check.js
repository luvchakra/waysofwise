#!/usr/bin/env node
/* Play check: a story plays by itself, with sound, when its page opens, and a tap pauses it (Kunal, 2026-12-25). Where the browser
   refuses sound before a tap, it starts without it and offers "Tap for sound". On a phone, a computer and a TV.
   Uses the small copy of the site that tv_check.js serves: no account, no internet.
   node production/tools/play_check.js [--shots DIR]   (needs Playwright with Chromium, and ffmpeg) */
const path = require('path'), fs = require('fs'), {spawn} = require('child_process'), {chromium} = require('playwright');
const i = process.argv.indexOf('--shots'), SHOTS = i < 0 ? '' : process.argv[i + 1], PORT = 8123, O = `http://localhost:${PORT}`;
const PHONE = {viewport: {width: 390, height: 844}, deviceScaleFactor: 2, hasTouch: true, isMobile: true}, PC = {viewport: {width: 1280, height: 800}},
  TV = {viewport: {width: 960, height: 540}, userAgent: 'Mozilla/5.0 (Linux; Android 14; TV) AppleWebKit/537.36 Chrome/130 Safari/537.36 WaysOfWiseTV/1.0'};
/* the browser's own rule, made here because Playwright's evaluate() counts as a tap in Chromium: a story with sound (or, with
   'all', any story) may start only after a real tap or key */
const refuse = what => { let tapped = false; for (const e of ['pointerup', 'keydown']) addEventListener(e, ev => { if (ev.isTrusted) tapped = true; }, true);
  const play = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function(){ return tapped || (what !== 'all' && this.muted) ? play.call(this) : Promise.reject(new DOMException('not allowed before a tap', 'NotAllowedError')); }; };
let bad = 0, n = 0; const ok = (what, v, more) => { n++; if (!v) bad++; console.log(`${v ? 'ok  ' : 'FAIL'} ${what}${v || more === undefined ? '' : ' ' + JSON.stringify(more)}`); };
const site = spawn(process.execPath, [path.join(__dirname, 'tv_check.js'), '--serve', String(PORT)], {stdio: ['ignore', 'pipe', 'inherit']});
(async () => {
  await new Promise((go, no) => { site.stdout.once('data', go); site.once('exit', () => no(new Error('the test site did not start'))); }); if (SHOTS) fs.mkdirSync(SHOTS, {recursive: true});
  const b = await chromium.launch({args: ['--autoplay-policy=no-user-gesture-required']});
  const page = async (view, init, arg) => { const c = await b.newContext({serviceWorkers: 'block', ...view}), p = await c.newPage(); c.setDefaultTimeout(8000); p.errs = []; p.on('pageerror', e => p.errs.push(e.message)); if (init) await p.addInitScript(init, arg); return p; };
  const open = async (...a) => { const p = await page(...a); await p.goto(O + '/season?s=1#ep01'); return p; };
  const state = p => p.evaluate(() => { const v = document.querySelector('.stage video'), s = [...document.querySelectorAll('.tsnd')].find(x => x.checkVisibility({visibilityProperty: true, opacityProperty: true})), r = s && s.getBoundingClientRect();
    return {on: !!v && !v.paused, t: v && v.currentTime, muted: !!v && v.muted, offer: !!r && r.left >= 0 && r.right <= innerWidth && r.height >= 40}; });
  const runs = (p, muted) => p.waitForFunction(m => { const v = document.querySelector('.stage video'); return v && !v.paused && v.currentTime > 0.3 && v.muted === m; }, muted, {timeout: 8000}).then(() => true, () => false);
  const picture = p => p.click('.slide:has(video) .tap', {position: {x: 190, y: 250}}), soon = p => p.waitForTimeout(500), shut = async (p, what) => { ok(`${what}: no script errors`, !p.errs.length, p.errs); await p.context().close(); };
  const checks = Object.entries({phone: PHONE, computer: PC, TV}).map(([what, view]) => async () => {
    let p = await open(view), s; ok(`${what}: a story plays by itself, with sound`, await runs(p, false) && !(await state(p)).offer, await state(p)); await shut(p, what);
    p = await open(view, refuse); ok(`${what}, sound refused: it plays without, and offers Tap for sound`, await runs(p, true) && (await state(p)).offer, await state(p));
    if (SHOTS) await p.screenshot({path: path.join(SHOTS, `play-${what}.png`)}); await p.waitForTimeout(6500); if (SHOTS) await p.screenshot({path: path.join(SHOTS, `play-${what}-later.png`)}); ok(`${what}: the offer stays`, (await state(p)).offer, await state(p));
    if (what === 'TV') await p.keyboard.press('Enter'); else await p.locator('#ep01 .tsnd').click(); await soon(p); s = await state(p); ok(`${what}: one tap brings the sound, and it plays on`, s.on && !s.muted && !s.offer, s);
    if (what === 'TV') await p.keyboard.press('Enter'); else await picture(p); await soon(p); ok(`${what}: the next one pauses`, !(await state(p)).on); await shut(p, what);
  });
  checks.push(async () => { const p = await open(PHONE, refuse); await runs(p, true); await picture(p); await soon(p); const s = await state(p); ok('a tap on the picture pauses, and its sound is back', !s.on && !s.muted && !s.offer, s); await picture(p); ok('and another plays it with sound', await runs(p, false)); await shut(p, 'picture'); });
  checks.push(async () => { const p = await open(PHONE, refuse); await runs(p, true); await p.click('#ep01 .snd'); await soon(p); const s = await state(p); ok('the Sound button brings the sound too', s.on && !s.muted && !s.offer, s); await shut(p, 'Sound button'); });
  checks.push(async () => { const p = await open(PC, refuse); await runs(p, true); await p.keyboard.press(' '); await soon(p); const s = await state(p); ok('the space bar pauses, and the sound is back', !s.on && !s.muted && !s.offer, s); await shut(p, 'space bar'); });
  checks.push(async () => { const p = await open(PHONE, refuse, 'all'); await p.waitForTimeout(2500); const s = await state(p); ok('nothing may start before a tap (an iPhone saving battery): it waits', !s.on && !s.offer && !s.muted, s); await picture(p); ok('and one tap plays it, with sound', await runs(p, false), await state(p)); await shut(p, 'saving battery'); });
  checks.push(async () => { const p = await open(PHONE, () => { let h = true; Object.defineProperty(document, 'hidden', {get: () => h, configurable: true}); window.look = () => { h = false; document.dispatchEvent(new Event('visibilitychange')); }; });
    await p.waitForTimeout(2500); ok('a tab opened in the background stays quiet', !(await state(p)).on); await p.evaluate(() => look()); ok('and plays when it is looked at', await runs(p, false), await state(p)); await shut(p, 'background tab'); });
  checks.push(async () => { const p = await open(PHONE); await runs(p, false); await p.evaluate(() => WOTW_PLAYER.go(1)); ok('the next story plays by itself too', await p.waitForFunction(() => { const v = document.querySelector('#ep02 video'); return v && !v.paused && v.currentTime > 0.3; }).then(() => true, () => false)); await shut(p, 'next story'); });
  checks.push(async () => { const p = await open(PC); await runs(p, false); await p.click('#ep01 .snd'); const other = async u => { await p.goto(O + u); return p.waitForSelector('.slide:has(video)'); };
    await other('/season?s=1&series=sci#sci03'); let s = await runs(p, true) && await state(p); ok('sound switched off: the next video, in another series, starts without it', s && s.muted && !s.offer, s); await p.click('.slide:has(video) .snd');
    await other('/season?s=1#ep02'); ok('switched on again: the next one starts with sound', await runs(p, false), await state(p)); await shut(p, 'sound choice'); });
  checks.push(async () => { const p = await open(PC, refuse); await runs(p, true); await p.goto(O + '/season?s=1#ep01'); await p.reload(); ok('a refused start is not kept as a choice', await runs(p, true) && (await state(p)).offer && await p.evaluate(() => localStorage.getItem('wotw.mute')) !== '1');
    await p.evaluate(() => WOTW_PLAYER.go(1)); await p.waitForFunction(() => document.querySelector('#ep02 video')?.currentTime > 0.3).catch(() => {}); ok('the next story offers the sound again', (await state(p)).offer, await state(p)); await shut(p, 'refused twice'); });
  const slowLink = async () => { const p = await page(PHONE); await p.route('**/api/video*', async r => { await new Promise(f => setTimeout(f, 2500)); await r.fallback(); }); await p.goto(O + '/season?s=1#ep01'); await p.waitForSelector('#ep01 .stage video'); return p; };
  checks.push(async () => { const p = await slowLink(); await picture(p); await soon(p); await picture(p); await p.waitForTimeout(3500); ok('paused while still loading: it stays paused', !(await state(p)).on, await state(p)); await picture(p); ok('and plays on a tap', await runs(p, false)); await shut(p, 'paused early'); });
  checks.push(async () => { const p = await slowLink(); await p.click('#ep01 .rail .shb'); await p.waitForTimeout(3500); ok('Share opened while still loading: the story waits behind it', !(await state(p)).on, await state(p)); await p.keyboard.press('Escape'); await soon(p); if (SHOTS) await p.screenshot({path: path.join(SHOTS, 'play-after-share.png')}); ok('and plays once Share is closed', await runs(p, false), await state(p)); await shut(p, 'Share'); });
  // the way Home (Kunal, 2026-12-25: "very easy to identify, locate, and click"): first in the top left corner of every page, on top, 44 px or more
  const home = p => p.evaluate(() => { const a = document.querySelector('.homeb, .hm'), r = a && a.getBoundingClientRect(); return !!a && a.getAttribute('href') === '/' && r.left >= 0 && r.left < 30 && r.top >= 0 && r.top < 30 && r.width >= 44 && r.height >= 44 && a.contains(document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2)) && (innerWidth < 900 || a.innerText.trim() === 'Home'); });
  for (const [what, view] of [['computer', PC], ['phone', PHONE]]) checks.push(async () => { const p = await page(view), miss = [];
    for (const f of fs.readdirSync(path.join(__dirname, '..', '..')).filter(f => f.endsWith('.html') && !['index.html', 'season.html', 'invite.html'].includes(f))){ await p.goto(`${O}/${f.slice(0, -5)}`); if (!await home(p)) miss.push(f); }
    p.errs = p.errs.filter(e => !/sandboxed/.test(e));   // Playwright's own service worker block, inside the admin page's sandboxed email preview
    ok(`${what}: every page has the Home button`, !miss.length, miss); await p.goto(O + '/season?s=1#ep01'); await runs(p, false); ok(`${what}: the player too, while a story plays`, await home(p)); if (SHOTS) await p.screenshot({path: path.join(SHOTS, `home-${what}.png`)});
    await p.click('.hm'); ok(`${what}: one click leads Home`, await p.waitForURL(O + '/').then(() => true, () => false), p.url()); await shut(p, `${what}, Home button`); });
  // the bright Feedback button (Kunal, 2026-12-26): whole, on top and clear of the tab bar on every browsing page; in the player beside the video on a computer, in the gear on a phone
  for (const [what, view] of [['computer', PC], ['phone', PHONE], ['small phone', {...PHONE, viewport: {width: 320, height: 568}}]]) checks.push(async () => { const p = await page(view), miss = [];
    const seen = () => p.waitForSelector('.fbk', {timeout: 3000}).then(() => p.evaluate(() => { const a = document.querySelector('.fbk'), r = a.getBoundingClientRect(); return r.height >= 44 && r.left >= 0 && r.right <= innerWidth && r.bottom <= innerHeight && a.innerText.trim() === 'Feedback' && a.contains(document.elementFromPoint(r.left + r.width / 2, r.bottom - 4)); }), () => false);
    for (const u of ['/', '/whisker', '/money', '/library', '/search']){ await p.goto(O + u); if (!await seen()) miss.push(u); if (SHOTS && u !== '/money') await p.screenshot({path: path.join(SHOTS, `feedback-${what}${u.replace('/', '-')}.png`)}); }
    ok(`${what}: the Feedback button is on every browsing page`, !miss.length, miss); await p.goto(O + '/feedback'); ok(`${what}: not on the feedback page itself`, !await p.locator('.fbk').count());
    await p.goto(O + '/season?s=1#ep01'); await runs(p, false); if (what === 'computer'){ ok('computer: beside the video too', await seen()); if (SHOTS) await p.screenshot({path: path.join(SHOTS, 'feedback-player.png')}); await p.click('.fbk'); ok('computer: and it attaches the story', await p.waitForURL(/\/feedback\?ep=ep01$/).then(() => true, () => false), p.url()); }
    else ok(`${what}: no extra button on the video`, !await p.locator('.fbk').isVisible()); await shut(p, `${what}, Feedback button`); });
  // three at a time
  await Promise.all([0, 1, 2].map(async () => { while (checks.length) await checks.shift()(); }));
  await b.close(); console.log(`${n - bad} of ${n} checks passed`);
})().catch(e => { bad++; console.error(e); }).finally(() => { site.kill(); process.exit(bad ? 1 : 0); });
