/* Makes the Instagram copy of an episode: at most 2:59, with the series, season (or level), episode, title and moral on
   the picture for the whole video, so each post is its own advertisement (the founder, 2026-12-27).
     node production/tools/insta_reel.js <id> <in.mp4> <out.mp4> [times.json]
   The words are the "Full text" block of fulltext.js, so place, size and fonts are the same as the admin download.
   times.json (R2 times/<key>.json): the block steps aside for low captions; only fits the full-length video, not reel/ copies.
   A video longer than 2:59 gets its opening part: it stops in a pause between two lines, then a 5 s card says where to watch
   the rest. Give it the Reel copy (R2 reel/<key>) where there is one. Needs ffmpeg and playwright. */
const fs = require('fs'), os = require('os'), path = require('path'), {execFileSync} = require('child_process'), {chromium} = require('playwright');
const ROOT = path.join(__dirname, '..', '..'), MAX = 179, CARD = 5, FPS = 24;
const FILES = {whisker: 'episodes', vedas: 'vedas', science: 'science', sci: 'sci', eng: 'eng', comp: 'comp', num: 'num', mon: 'mon'};
const TYPES = {js: 'text/javascript; charset=utf-8', css: 'text/css', woff2: 'font/woff2', svg: 'image/svg+xml'};

function episode(id){
  for (const [series, f] of Object.entries(FILES)){
    const all = JSON.parse(fs.readFileSync(path.join(ROOT, f + '.json'))), e = all.find(x => x.id === id);
    if (e) return {...e, series, ep: all.filter(x => x.season === e.season).indexOf(e) + 1};
  }
  throw new Error('no episode ' + id);
}
/* the quietest moment of the voices in the last 35 s that still leave room for the card, so no word is cut in half.
   Music goes on under the voices in many episodes, so real silence can't be relied on. */
function cutAt(file){
  const end = MAX - CARD, from = end - 35, R = 8000, N = R / 20;   // 50 ms steps
  const x = execFileSync('ffmpeg', ['-v', 'error', '-ss', String(from), '-t', '35', '-i', file, '-vn', '-af', 'highpass=f=250,lowpass=f=3400', '-ac', '1', '-ar', String(R), '-f', 's16le', '-'], {maxBuffer: 1e8});
  const lev = []; for (let i = 0; i + N <= x.length / 2; i += N){ let e = 0; for (let j = i; j < i + N; j++) e += x.readInt16LE(j * 2) ** 2; lev.push(Math.sqrt(e / N)); }
  let best = [Infinity, lev.length - 5]; for (let i = 5; i < lev.length - 5; i++){ let e = 0; for (let j = i - 5; j <= i + 5; j++) e += lev[j]; if (e < best[0]) best = [e, i]; }
  return +(from + best[1] / 20).toFixed(2);
}
async function pictures(e, dir){
  const b = await chromium.launch(process.env.CHROME ? {executablePath: process.env.CHROME} : {}), p = await b.newPage({viewport: {width: 1080, height: 1920}});
  await p.route('**/*', r => { const u = new URL(r.request().url()).pathname;
    if (u === '/') return r.fulfill({contentType: 'text/html', body: '<!doctype html><meta charset=utf-8><link rel="stylesheet" href="/fonts/fonts.css"><script src="/config.js"></script><script src="/admin-upload.js"></script><script src="/fulltext.js"></script><body style="margin:0">'});
    const f = path.join(ROOT, path.normalize(u)); return fs.existsSync(f) ? r.fulfill({contentType: TYPES[f.split('.').pop()] || 'text/plain', body: fs.readFileSync(f)}) : r.fulfill({status: 404}); });
  await p.goto('https://waysofwise.com/');
  const o = await p.evaluate(async e => {
    const o = {show: WOTW_UPLOAD.SHOW[e.series], where: `${WOTW.seasonName(e.series, e.season)} · Episode ${e.ep}`, title: e.title, nugget: e.nugget, big: 48};
    const k = await WOTW_FULLTEXT.block(o, 1080, 1920); const caption = WOTW_UPLOAD.parts({...e, s: e.season}).find(x => x.label === 'Instagram caption').text;
    return {...o, caption, top: k.top, png: k.cv.toDataURL('image/png')};
  }, e);
  fs.writeFileSync(path.join(dir, 'block.png'), Buffer.from(o.png.split(',')[1], 'base64'));
  await p.setContent(`<!doctype html><link rel="stylesheet" href="https://waysofwise.com/fonts/fonts.css"><body style="margin:0;width:1080px;height:1920px;background:radial-gradient(circle at 50% 42%,#4a2a2e,#170F19 70%);color:#FFF8EC;text-align:center;font-family:'Yatra One'">
    <div style="position:absolute;left:160px;right:160px;top:440px"><img src="https://waysofwise.com/img/logo/mark.svg" width="220" height="220">
    <div style="font-size:84px;line-height:1.12;margin-top:56px">What happens next?</div>
    <div style="font:700 48px/1.35 Kalam;color:#FFE6C0;margin-top:30px">Watch the whole story at</div>
    <div style="font-size:78px;color:#F29A2E;margin-top:14px">waysofwise.com</div>
    <div style="font-size:42px;line-height:1.3;margin-top:70px">${o.show}</div><div style="font:600 34px/1.4 Inter;color:#F29A2E;margin-top:6px">${o.where}</div></div>`);
  await p.evaluate(() => document.fonts.ready); await p.waitForLoadState('networkidle');
  await p.screenshot({path: path.join(dir, 'card.png')}); await b.close(); return o;
}
async function main([id, src, out, times]){
  const e = episode(id), dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ig-')), o = await pictures(e, dir);
  const len = +execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], {encoding: 'utf8'});
  const cut = len > 179.5 ? cutAt(src) : 0, end = cut || len;
  const low = times ? (JSON.parse(fs.readFileSync(times)).low || []).filter(x => x[2] * 1920 > o.top - 48 && x[0] < end) : [];
  // the words fade over 0.3 s around the moments a low caption is in their place (as in fulltext.js); close moments become one
  const gaps = []; for (const [a, b] of low.map(x => [x[0], x[1]]).sort((x, y) => x[0] - y[0])){ const g = gaps[gaps.length - 1]; if (g && a - g[1] < 1) g[1] = Math.max(g[1], b); else gaps.push([a, b]); }
  const fades = gaps.map(([a, b]) => { const s = Math.max(0, a - 0.3); return `,fade=t=out:alpha=1:st=${s}:d=0.3:enable='between(t,${s},${b})',fade=t=in:alpha=1:st=${b}:d=0.3:enable='between(t,${b + 0.001},${b + 0.3})'`; }).join('');
  const top = Math.max(0, Math.floor((o.top - 262) / 2) * 2), args = ['-v', 'error', '-y', ...(cut ? ['-t', String(cut)] : []), '-i', src, '-loop', '1', '-framerate', String(FPS), '-i', path.join(dir, 'block.png')];
  let f = `[1:v]crop=1080:${1920 - top}:0:${top},format=rgba${fades}[w];[0:v]scale=1080:1920,setsar=1,fps=${FPS}[v0];[v0][w]overlay=0:${top}:shortest=1,format=yuv420p`;
  if (cut){
    args.push('-loop', '1', '-framerate', String(FPS), '-t', String(CARD), '-i', path.join(dir, 'card.png'), '-f', 'lavfi', '-t', String(CARD), '-i', 'anullsrc=r=44100:cl=stereo');
    f += `,fade=t=out:st=${cut - 0.4}:d=0.4,setsar=1[a];[2:v]format=yuv420p,setsar=1,fade=t=in:d=0.4[c];[0:a]aresample=44100,aformat=channel_layouts=stereo,afade=t=out:st=${cut - 0.4}:d=0.4[s];[a][s][c][3:a]concat=n=2:v=1:a=1[v][au]`;
  } else f += '[v]';
  execFileSync('ffmpeg', [...args, '-filter_complex', f, '-map', '[v]', '-map', cut ? '[au]' : '0:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-maxrate', '5M', '-bufsize', '10M', '-c:a', ...(cut ? ['aac', '-b:a', '160k'] : ['copy']), '-movflags', '+faststart', out], {stdio: 'inherit'});
  const got = +execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], {encoding: 'utf8'});
  if (got > 179.6) throw new Error(`${id} is ${got} s, over 2:59`);
  // the post's text, next to the video; an opening part says where the rest is
  fs.writeFileSync(out.replace(/\.mp4$/, '.txt'), cut ? o.caption.replace('More stories at', 'This is the opening. Watch the whole story at') : o.caption);
  fs.writeFileSync(out.replace(/\.mp4$/, '.gaps.json'), JSON.stringify({gaps, end}));   // when the words are away, for insta_pack.py
  fs.rmSync(dir, {recursive: true}); console.log(id, `${got.toFixed(1)} s`, cut ? `opening part, cut at ${cut.toFixed(1)} s` : 'whole', `${(fs.statSync(out).size / 1e6).toFixed(1)} MB`, `${gaps.length} caption gap(s)`);
}
main(process.argv.slice(2)).catch(e => { console.error(e.message || e); process.exit(1); });
