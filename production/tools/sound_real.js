#!/usr/bin/env node
/* Sound in real browsers: opens a story the ways a viewer does, with the browser's own autoplay rule on, and prints whether it
   starts with sound. Needs the test site on port 8000 (node production/tools/tv_check.js --serve 8000).
   node production/tools/sound_real.js firefox | android     (android: Chrome on a connected phone or emulator) */
const pw = require('playwright'), {execFileSync} = require('child_process'), what = process.argv[2], O = 'http://localhost:8000', wait = ms => new Promise(r => setTimeout(r, ms));
const log = () => { const f = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function(){ const m = this.muted, r = f.call(this); r.then(() => console.log('PLAY ' + (m ? 'silent' : 'sound')), e => console.log('PLAY refused ' + (m ? 'silent' : 'sound') + ' ' + e.name)); return r; }; };
(async () => {
  let c, tap, done;
  if (what === 'firefox') { const b = await pw.firefox.launch({firefoxUserPrefs: {'media.autoplay.default': 1, 'media.autoplay.blocking_policy': 0, 'media.autoplay.allow-muted': true}}); console.log('Firefox', b.version()); c = await b.newContext({viewport: {width: 1280, height: 800}, serviceWorkers: 'block'}); tap = (p, x, y) => p.mouse.click(x, y); done = () => b.close(); }
  else { const [d] = await pw._android.devices(); const sh = s => d.shell(s).then(String); console.log(d.model(), (await sh('dumpsys package com.android.chrome | grep versionName')).trim().split('\n')[0]);
    await sh('am force-stop com.android.chrome'); execFileSync('adb', ['reverse', 'tcp:8000', 'tcp:8000']); c = await d.launchBrowser({args: ['--disable-fre', '--no-first-run']});
    tap = async (p, x, y) => { const top = await p.evaluate(() => [(outerHeight - innerHeight) * devicePixelRatio, devicePixelRatio, innerHeight, outerHeight, screen.height, screenY]); if (!tap.said) { tap.said = 1; console.log('screen', JSON.stringify(top)); } await p.touchscreen.tap(x, y); }; done = () => c.close(); }
  await c.addInitScript(log); const p = await c.newPage(), out = []; p.on('console', m => /^PLAY/.test(m.text()) && out.push(m.text().slice(5)));
  const say = n => { console.log(`${n}: ${out.join(', then ') || 'nothing played'}   [${p.url().replace(O, '')}]`); out.length = 0; };
  const card = async () => { await p.goto(O + '/whisker'); await p.waitForSelector('.ep'); await wait(1500); const r = await p.locator('.ep').first().boundingBox(); await tap(p, r.x + r.width / 2, r.y + 60); await wait(6000); };
  try {
    await card(); say('tap on an episode card');
    await p.reload(); await wait(6000); say('refresh');
    await p.goto(O + '/season?s=1#ep02'); await wait(6000); say('opened from a link');
  } finally { await done(); }
})().catch(e => { console.error(e); process.exit(1); });
