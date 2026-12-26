#!/usr/bin/env node
/* Sound in real Firefox: opens a story the ways a viewer does, with the browser's own autoplay rule on, and prints whether it
   starts with sound. Fails when one opened by a tap on our site doesn't; no browser lets a refreshed page or a direct link start with sound. Needs the test site on port 8000 (node production/tools/tv_check.js --serve 8000).
   node production/tools/sound_real.js */
const {firefox} = require('playwright'), O = 'http://localhost:8000', wait = ms => new Promise(r => setTimeout(r, ms));
const log = () => { const f = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function(){ const m = this.muted, r = f.call(this); r.then(() => console.log('PLAY ' + (m ? 'silent' : 'sound')), e => console.log('PLAY refused ' + (m ? 'silent' : 'sound') + ' ' + e.name)); return r; }; };
(async () => {
  const b = await firefox.launch({firefoxUserPrefs: {'media.autoplay.default': 1, 'media.autoplay.blocking_policy': 0, 'media.autoplay.allow-muted': true}}); console.log('Firefox', b.version());   // what every Firefox starts with: Block Audio
  const c = await b.newContext({viewport: {width: 1280, height: 800}, serviceWorkers: 'block'});
  await c.addInitScript(log); let bad = 0; const p = await c.newPage(), out = []; p.on('console', m => /^PLAY/.test(m.text()) && out.push(m.text().slice(5)));
  const say = (n, must) => { const good = !must || (out.length && out.every(x => x === 'sound')); if (!good) bad++; console.log(good ? 'ok  ' : 'FAIL', `${n}: ${out.join(', then ') || 'nothing played'}   [${p.url().replace(O, '')}]`); out.length = 0; };
  const card = async () => { await p.goto(O + '/whisker'); await p.waitForSelector('.ep'); await wait(1500); const r = await p.locator('.ep').first().boundingBox(); await p.mouse.click(r.x + r.width / 2, r.y + 60); await wait(6000); };
  try {
    await card(); say('tap on an episode card', true);
    const f = async () => (await p.$('.playerf')).contentFrame();
    await (await f()).evaluate(() => WOTW_PLAYER.go(1)); await wait(5000); say('the next episode', true);
    const s = (await f()).locator('#sug a[href*="series="]').first(); await s.scrollIntoViewIfNeeded(); await s.click(); await wait(6000); say('a suggestion from another series', true);
    await p.goBack(); await wait(3000); await p.goBack(); await wait(1500); out.length = 0; if (await p.$('.playerf')) { bad++; console.log('FAIL the player is still open', p.url()); }
    await p.goForward(); await wait(6000); say('Back, then Forward', true);
    await p.reload(); await wait(6000); say('refresh');
    await p.goto(O + '/season?s=1#ep02'); await wait(6000); say('opened from a link');
  } finally { await b.close(); }
  if (bad) process.exit(1);
})().catch(e => { console.error(e); process.exit(1); });
