#!/usr/bin/env node
/* Runs the test build of the TV app on an Android TV emulator and presses real remote buttons (adb input keyevent).
   The app shows the copy of the site that production/tools/tv_check.js --serve 8000 gives out; what the page did is read
   through the WebView's debugging port. At the end the app opens the live site once, for a picture.
   node tv-app/emulator_test.js app-debug.apk shots/     (one emulator running; the server on port 8000) */
const {execFileSync} = require('child_process'), fs = require('fs'), path = require('path');
const [apk, SHOTS] = process.argv.slice(2), PKG = 'com.waysofwise.tv', wait = ms => new Promise(r => setTimeout(r, ms));
fs.mkdirSync(SHOTS, {recursive: true});
const adb = (...a) => execFileSync('adb', a, {maxBuffer: 1 << 28}), sh = c => adb('shell', c).toString();
const key = async (...ks) => { for (const k of ks) { sh('input keyevent KEYCODE_' + k); await wait(350); } };
const shot = n => fs.writeFileSync(path.join(SHOTS, n + '.png'), adb('exec-out', 'screencap', '-p'));
const front = () => /ResumedActivity.*com\.waysofwise\.tv/.test(sh('dumpsys activity activities'));
async function page(js) {   // runs js in the page that is showing
  const pid = sh('pidof ' + PKG).trim(); adb('forward', 'tcp:9333', 'localabstract:webview_devtools_remote_' + pid);
  const t = (await (await fetch('http://127.0.0.1:9333/json')).json()).find(x => x.type === 'page');
  const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise((ok, no) => { ws.onopen = ok; ws.onerror = no; });
  const out = await new Promise((ok, no) => { setTimeout(() => no(new Error('page did not answer')), 8000); ws.onmessage = m => ok(JSON.parse(m.data)); ws.send(JSON.stringify({id: 1, method: 'Runtime.evaluate', params: {expression: js, returnByValue: true}})); });
  ws.close(); return out.result.result.value;
}
const crashes = () => sh('logcat -d -b crash').split('\n').slice(-40).join('\n').trim();
let bad = 0;
async function is(name, js, ms = 15000) {   // js: page code, or a function here
  const end = Date.now() + ms; let v;
  do { try { v = typeof js === 'function' ? await js() : await page(js); } catch (e) { v = false; } if (!v) await wait(400); } while (!v && Date.now() < end);
  console.log((v ? 'ok   ' : 'FAIL ') + name);
  if (!v) { bad++; try { shot('FAIL-' + bad); console.log(crashes() || 'no crash'); console.log(await page('location.href + " focus:" + document.activeElement.outerHTML.slice(0, 200)')); } catch (e) { console.log(e.message); } }
}
const V = "document.querySelector('.stage video')", awake = () => /KEEP_SCREEN_ON/.test(sh('dumpsys window windows').split('Window #').filter(w => w.includes(PKG + '/')).join(''));
(async () => {
  adb('install', '-r', apk); adb('reverse', 'tcp:8000', 'tcp:8000');
  ok_launcher();
  const start = () => sh(`am start -W -n ${PKG}/.MainActivity -e url http://localhost:8000/`);
  start();
  await is('the app opens Home in TV mode', "document.documentElement.classList.contains('tv') && document.activeElement.id === 'feat'", 60000);
  if (bad) { console.log(sh('logcat -d -t 400 | grep -iE "waysofwise|chromium|webview|ActivityTaskManager|ActivityManager" | tail -60')); process.exit(1); }
  console.log(await page('innerWidth + "x" + innerHeight + " @" + devicePixelRatio + " " + navigator.userAgent')); await wait(1500); shot('1-home');
  await key('DPAD_DOWN'); await is('down moves to the series tiles', "document.activeElement.matches('.pal')");
  await key('DPAD_LEFT', 'DPAD_LEFT', 'DPAD_CENTER'); await is('OK opens Whisker', "location.pathname === '/whisker' && document.activeElement.id === 'play'"); await wait(800); shot('2-series');
  await key('DPAD_CENTER'); await is('OK plays the story, with sound', `location.pathname === '/season' && !${V}.paused && !${V}.muted && ${V}.currentTime > 1`, 25000); shot('3-player');
  await is('the screen saver is held off while it plays', awake);
  await key('DPAD_CENTER'); await is('OK pauses', `${V}.paused`); await is('and lets the screen saver come', () => !awake());
  await key('MEDIA_PLAY_PAUSE'); await is('the play/pause button plays', `!${V}.paused`);
  await key('MEDIA_PLAY_PAUSE'); await is('and pauses', `${V}.paused`); await key('MEDIA_PLAY'); await is('the play button plays', `!${V}.paused`);
  const t = await page(V + '.currentTime'); await key('DPAD_RIGHT', 'DPAD_RIGHT'); await is('right skips ahead', `${V}.currentTime > ${t + 18}`);
  await key('HOME'); await wait(1500); await is('the TV home button leaves the app', () => !front()); 
  sh(`am start -W -n ${PKG}/.MainActivity`); await is('and the story waited, paused', `${V}.paused && location.pathname === '/season'`);
  await key('BACK'); await is('Back goes to the series page', "location.pathname === '/whisker'");
  await key('BACK'); await is('Back goes to Home', "location.pathname === '/' && document.activeElement !== document.body");
  await key('BACK'); await is('Back on Home leaves the app', () => !front());
  sh('am force-stop ' + PKG); sh(`am start -W -n ${PKG}/.MainActivity -e url 'http://localhost:8000/?out=1'`);
  await is('signed out: the welcome page', "document.activeElement.classList.contains('si')", 30000);
  await key('DPAD_CENTER'); await is('OK opens the log-in page', "document.activeElement.id === 'email'"); await key('DPAD_CENTER');
  await is('OK on the email box opens the keyboard', () => /mInputShown=true/.test(sh('dumpsys input_method'))); await wait(1200); shot('4-keyboard');
  sh('input text a@b.co'); await is('typing works', "document.getElementById('email').value === 'a@b.co'");
  await key('BACK'); await is('Back closes the keyboard first', () => !/mInputShown=true/.test(sh('dumpsys input_method')) && front());
  // a TV that opened the app before shows its saved Home without internet; a new one gets our message
  sh('pm clear ' + PKG); adb('reverse', '--remove-all'); start(); await wait(6000); shot('5-no-internet');
  await is('no connection: our own message, not a browser error', () => { sh('uiautomator dump /sdcard/u.xml'); return /No internet right now/.test(sh('cat /sdcard/u.xml')); });
  adb('reverse', 'tcp:8000', 'tcp:8000'); await key('DPAD_CENTER'); await is('Try again brings the site back', "document.documentElement.classList.contains('tv')", 30000);
  sh('am force-stop ' + PKG); sh(`am start -W -n ${PKG}/.MainActivity`); await wait(15000); shot('6-live-site'); try { console.log('live site: ' + await page('location.href + ", TV mode " + document.documentElement.classList.contains("tv")')); } catch (e) { console.log('live site: ' + e.message); }
  const crash = sh('logcat -d -b crash').split('\n').filter(l => l.includes(PKG)); if (crash.length) { bad++; console.log('FAIL the app crashed\n' + crash.join('\n')); }
  process.exit(bad ? 1 : 0);
})();
function ok_launcher() { const v = /MainActivity/.test(sh(`cmd package resolve-activity --brief -a android.intent.action.MAIN -c android.intent.category.LEANBACK_LAUNCHER ${PKG}`)); console.log((v ? 'ok   ' : 'FAIL ') + 'the TV home screen lists the app'); if (!v) bad++; }
