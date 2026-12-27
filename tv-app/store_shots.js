#!/usr/bin/env node
/* The 1920x1080 TV screenshots for the Google Play page: the site in TV mode, with a real episode playing.
   node tv-app/store_shots.js EPISODE.mp4 "/season?series=sci&s=4#sci34" 30 OUT_DIR
   EPISODE.mp4 must be the episode that the link opens; 30 is the second to show. */
const path = require('path'), os = require('os'), fs = require('fs'), {spawn, execFileSync} = require('child_process'), {chromium} = require('playwright');
const [mp4, link, at, out] = process.argv.slice(2);
if (!out) { console.error('usage: store_shots.js EPISODE.mp4 LINK SECOND OUT_DIR'); process.exit(2); }
const webm = path.join(os.tmpdir(), 'store_shots.webm');
execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', mp4, '-vf', 'scale=-2:1080', '-c:v', 'libvpx', '-deadline', 'realtime', '-cpu-used', '8', '-b:v', '6M', '-g', '25', '-c:a', 'libopus', webm]);
const server = spawn('node', [path.join(__dirname, '../production/tools/tv_check.js'), '--serve', '8123'], {env: {...process.env, TV_VIDEO: webm}});
(async () => {
  await new Promise(r => server.stdout.once('data', r)); fs.mkdirSync(out, {recursive: true});
  const b = await chromium.launch({args: ['--autoplay-policy=no-user-gesture-required']}), O = 'http://localhost:8123';
  const p = await (await b.newContext({viewport: {width: 960, height: 540}, deviceScaleFactor: 2, serviceWorkers: 'block', userAgent: 'Mozilla/5.0 (Linux; Android 14; TV) AppleWebKit/537.36 Chrome/130 Safari/537.36 WaysOfWiseTV/1.0'})).newPage();
  const shot = async n => { await p.waitForTimeout(1200); await p.screenshot({path: path.join(out, n + '.png')}); };
  await p.goto(O + '/'); await shot('1-home');
  await p.goto(O + '/whisker'); await p.waitForTimeout(800); await p.keyboard.press('ArrowDown'); await p.keyboard.press('ArrowDown'); await shot('2-whisker');
  await p.evaluate(u => { sessionStorage.setItem('wotw.play', '1'); location.href = u; }, link);
  await p.waitForFunction(() => document.querySelector('.stage video')?.currentTime > 0.2);
  await p.evaluate(t => { document.querySelector('.stage video').currentTime = t; }, +at); await p.keyboard.press('ArrowDown'); await shot('3-story');
  await p.goto(O + '/vedas'); await shot('4-vedas');
  await b.close();
})().then(() => { server.kill(); }, e => { console.error(e); server.kill(); process.exit(1); });
