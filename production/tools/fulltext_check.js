/* The admin page's "Full text" maker (fulltext.js) really makes a video in Chrome: right size and length, sound kept, the
   words drawn at the bottom, and out of the way while a caption sits there. No keys, no network.
     CHROME=/usr/bin/google-chrome node production/tools/fulltext_check.js [film.mp4 low.json out.mp4]
   Needs ffmpeg, playwright and a Chrome that can write H.264 (Playwright's own Chromium can't). */
const fs = require('fs'), os = require('os'), path = require('path'), {execFileSync: run} = require('child_process'), {chromium} = require('playwright');
const ROOT = path.join(__dirname, '..', '..'), T = fs.mkdtempSync(path.join(os.tmpdir(), 'ft-')), [film, lowFile, keep] = process.argv.slice(2);
const TYPES = {js: 'text/javascript', mjs: 'text/javascript', css: 'text/css', woff2: 'font/woff2', mp4: 'video/mp4'};
let bad = 0; const ok = (what, yes, got) => { console.log((yes ? 'ok   ' : 'FAIL ') + what + (yes ? '' : ': ' + JSON.stringify(got))); if (!yes) bad++; };
(async () => {
  const src = film || path.join(T, 'in.mp4'), out = keep || path.join(T, 'out.mp4');
  if (!film) run('ffmpeg', ['-v', 'error', '-f', 'lavfi', '-i', 'color=c=0x3060a0:s=1080x1920:r=30:d=8', '-f', 'lavfi', '-i', 'sine=440:d=8', '-c:v', 'libx264', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', src]);
  const low = lowFile ? JSON.parse(fs.readFileSync(lowFile)).low : [[3, 5, 0.75], [6, 7, 0.3]];   // the second one is high up: the block stays
  const web = require('http').createServer((q, r) => { r.writeHead(200, {'Content-Type': 'video/mp4', 'Content-Length': fs.statSync(src).size, 'Access-Control-Allow-Origin': '*'}); fs.createReadStream(src).pipe(r); }); await new Promise(z => web.listen(0, '127.0.0.1', z));
  const b = await chromium.launch({executablePath: process.env.CHROME || '/usr/bin/google-chrome', headless: true, args: ['--allow-running-insecure-content', '--disable-web-security']});
  const p = await b.newPage(); p.on('crash', () => ok('the page survives', false, 'crashed')); p.on('pageerror', e => ok('no page error', false, e.message));
  await p.route('**/*', r => { if (r.request().url().includes('127.0.0.1')) return r.continue(); const u = new URL(r.request().url()).pathname;
    if (u === '/') return r.fulfill({contentType: 'text/html', body: '<!doctype html><link rel="stylesheet" href="/fonts/fonts.css"><script src="/fulltext.js"></script>'});
    const f = path.join(ROOT, path.normalize(u)); return fs.existsSync(f) ? r.fulfill({contentType: TYPES[f.split('.').pop()] || 'text/plain', headers: {'Access-Control-Allow-Origin': '*'}, body: fs.readFileSync(f)}) : r.fulfill({status: 404}); });
  await p.goto('https://waysofwise.com/');
  const t0 = Date.now(), dl = p.waitForEvent('download', {timeout: 1500000}); dl.catch(() => {});
  const res = await p.evaluate(async ([low, film]) => { const seen = [];
    try { const blob = await WOTW_FULLTEXT.make(await (await fetch(film)).blob(), {show: 'The Ways of Science', where: 'Basic · Episode 1', title: 'Why Does the Sky Turn Orange at Sunset?', nugget: 'Light travels a long way, and only the patient colours arrive.', low}, x => seen.push(x));
      const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'o.mp4'; document.body.append(a); a.click(); return {size: blob.size, steps: seen.length, last: seen.pop()}; }
    catch(e){ return {error: e.message, code: e.code}; } }, [low, `http://127.0.0.1:${web.address().port}/in.mp4`]);
  ok('the video is made', !res.error, res); if (res.error){ await b.close(); process.exit(1); }
  await (await dl).saveAs(out); await b.close(); console.log(`${(res.size / 1e6).toFixed(1)} MB in ${((Date.now() - t0) / 1000).toFixed(0)} s, ${res.steps} progress steps`);
  const probe = f => JSON.parse(run('ffprobe', ['-v', 'error', '-show_entries', 'stream=codec_name,width,height,nb_frames:format=duration', '-of', 'json', f]));
  const a = probe(src), z = probe(out), v = z.streams.find(s => s.width), s = z.streams.find(s => !s.width), v0 = a.streams.find(s => s.width);
  ok('same picture size, H.264', v.codec_name === 'h264' && v.width === v0.width && v.height === v0.height, v); ok('every frame is there', Math.abs(v.nb_frames - v0.nb_frames) <= 1, [v.nb_frames, v0.nb_frames]);
  ok('same length', Math.abs(z.format.duration - a.format.duration) < 0.2, [z.format.duration, a.format.duration]); ok('the sound is kept', s && s.codec_name === 'aac', z.streams);
  if (!film){
    // how many near-white pixels (the words) are between 60% and 78% of the height, and below 78%
    const words = (t, y, h) => { const px = run('ffmpeg', ['-v', 'error', '-ss', String(t), '-i', out, '-frames:v', '1', '-vf', `crop=1080:${h}:0:${y},format=gray`, '-f', 'rawvideo', '-'], {maxBuffer: 1e8}); let n = 0; for (const x of px) if (x > 215) n++; return n; };
    ok('the words show', words(1, 1050, 448) > 3000, words(1, 1050, 448)); ok('and end above Instagram\'s buttons', words(1, 1500, 420) === 0, words(1, 1500, 420));
    ok('they step aside for a low caption', words(4, 1050, 448) === 0, words(4, 1050, 448)); ok('and come back, also while a caption is high up', words(6.5, 1050, 448) > 3000, words(6.5, 1050, 448));
    run('ffmpeg', ['-v', 'error', '-y', '-ss', '1', '-i', out, '-frames:v', '1', path.join(os.tmpdir(), 'fulltext.png')]);
  }
  process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(1); });
