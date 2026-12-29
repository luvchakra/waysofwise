/* The "Full text" download, made on request (the founder, 2026-12-25: "Don't have those copies ready-made for the admin. Just make
   them on request"). Admin page only. The device that asks makes it: the episode is fetched once, the player's words (series,
   season and episode, title, moral) are drawn onto every frame, and the result is saved. Nothing is stored in R2, and the sound
   is copied as it is.

     WOTW_FULLTEXT.make(videoBlob, {show, where, title, nugget, low}, share => ...)  ->  Blob (mp4)

   low = [[t0, t1, y], ...] from R2 times/<key>.json (production/tools/caption_times.py): while a caption reaches down into
   the block, the block fades out, so it never covers a caption.
   Place and sizes: inside production/safe-zones.json. The last line ends at 78% (above Instagram's own buttons) and the words
   stay between x 160 and 920 of 1080, so tall phones don't crop them.
   Reading and writing the mp4: vendor/mediabunny.min.mjs (MPL 2.0), loaded only when a video is made. */
(() => {
const W = 1080, H = 1920, X0 = 160, X1 = 920, Y1 = 1498, ACC = 'rgb(242,154,46)', INK = 'rgb(255,248,236)', CREAM = 'rgb(255,230,192)';
const YATRA = '"Yatra One"', KALAM = 'Kalam', INTER = 'Inter';

/* at most max lines, evenly filled like CSS text-wrap: balance; null when it doesn't fit */
function wrap(c, text, width, max){
  const words = text.split(/\s+/).filter(Boolean), w = s => c.measureText(s).width;
  for (let n = 1; n <= max; n++){
    const target = w(text) / n, lines = []; let cur = [];
    for (const x of words){
      if (cur.length && (w([...cur, x].join(' ')) > width || (lines.length < n - 1 && w(cur.join(' ')) >= target))){ lines.push(cur.join(' ')); cur = [x]; }
      else cur.push(x);
    }
    if (cur.length) lines.push(cur.join(' '));
    if (lines.length <= n && lines.every(l => w(l) <= width)) return lines;
  }
  return null;
}
function fit(c, text, weight, family, sizes, max){
  for (const s of sizes){ c.font = `${weight} ${s}px ${family}`; const l = wrap(c, text, X1 - X0, max); if (l) return {l, s}; }
  const s = sizes[sizes.length - 1]; return {l: wrap(c, text, X1 - X0, 9) || [text], s};
}
/* the block as one transparent picture, w wide; top = where its words start (of 1920) */
async function block(o, w, h){   // o.big: a larger season and episode line, for Instagram (production/tools/insta_reel.js)
  await Promise.all([`400 72px ${YATRA}`, `700 46px ${KALAM}`, `600 34px ${INTER}`].map(f => document.fonts.load(f, o.title + o.nugget + o.show + o.where)));
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  const c = cv.getContext('2d'); c.scale(w / W, h / H);
  const t = fit(c, o.title, 400, YATRA, [72, 66, 60, 56], 2);
  let n = o.nugget ? fit(c, o.nugget, 700, KALAM, [46, 44], 2) : {l: [], s: 44};
  if (n.l.length > 2) n = fit(c, o.nugget, 700, KALAM, [44, 40], 3);
  const rows = [[o.show, `400 42px ${YATRA}`, INK, 42 * 1.15, 6], [o.where, `${o.big ? 700 : 600} ${o.big || 34}px ${INTER}`, o.big ? 'rgb(255,196,84)' : ACC, (o.big || 34) * 1.3, 8],
    ...t.l.map((l, i) => [l, `400 ${t.s}px ${YATRA}`, INK, t.s * 1.08, i === t.l.length - 1 ? 10 : 0]), ...n.l.map(l => [l, `700 ${n.s}px ${KALAM}`, CREAM, n.s * 1.3, 0])];
  const top = Y1 - rows.reduce((a, r) => a + r[3] + r[4], 0), f0 = Math.max(0, top - 260);
  const g = c.createLinearGradient(0, f0, 0, Y1); for (let i = 0; i <= 12; i++) g.addColorStop(i / 12, `rgba(10,4,10,${(0.8 * (i / 12) ** 1.3).toFixed(3)})`);
  c.fillStyle = g; c.fillRect(0, f0, W, H - f0);
  c.textBaseline = 'alphabetic'; c.shadowColor = 'rgba(0,0,0,.67)'; c.shadowBlur = 14 * w / W; c.shadowOffsetY = 3 * w / W;
  let y = top;
  for (const [text, font, col, lh, gap] of rows){
    c.font = font; c.fillStyle = col; const m = c.measureText(text), a = m.fontBoundingBoxAscent, d = m.fontBoundingBoxDescent;
    if (o.big){ c.lineJoin = 'round'; c.lineWidth = 9; c.strokeStyle = 'rgba(20,8,18,.9)'; c.strokeText(text, X0, y + (lh - a - d) / 2 + a); }   // a dark edge: reads on any picture
    c.fillText(text, X0, y + (lh - a - d) / 2 + a); y += lh + gap;
  }
  return {cv, top, from: Math.floor(f0 * h / H)};
}
/* 1 = block shown; fades over 0.3 s around the moments a caption is in its place */
function strength(t, spans){ let s = 1; for (const [a, b] of spans) if (t > a - 0.3 && t < b + 0.3) s = Math.min(s, Math.max(0, (a - t) / 0.3, (t - b) / 0.3)); return s; }

async function make(blob, o, onShare = () => {}){
  const no = () => Object.assign(new Error('This browser can\'t make videos. Please use an up-to-date Chrome.'), {code: 'unsupported'});
  if (!window.VideoEncoder || !window.VideoDecoder) throw no();
  const M = await import('/vendor/mediabunny.min.mjs');
  const input = new M.Input({source: new M.BlobSource(blob), formats: M.ALL_FORMATS});
  const track = await input.getPrimaryVideoTrack(); if (!track) throw new Error('the video could not be read');
  const w = await track.getDisplayWidth(), h = await track.getDisplayHeight(), b = await block(o, w, h);
  const spans = (o.low || []).filter(x => x[2] * H > b.top - 48);
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const c = cv.getContext('2d', {alpha: false});
  const output = new M.Output({format: new M.Mp4OutputFormat({fastStart: 'in-memory'}), target: new M.BufferTarget()});
  const job = await M.Conversion.init({input, output, showWarnings: false,
    video: {codec: 'avc', bitrate: Math.round(2.6e6 * Math.max(0.5, w * h / (W * H))), keyFrameInterval: 2, forceTranscode: true, processedWidth: w, processedHeight: h,
      process: s => { s.draw(c, 0, 0, w, h); const k = strength(s.timestamp, spans); if (k > 0){ c.globalAlpha = k; c.drawImage(b.cv, 0, b.from, w, h - b.from, 0, b.from, w, h - b.from); c.globalAlpha = 1; } return cv; }}});
  const lost = job.discardedTracks.filter(d => d.track.type === 'video' || d.track.type === 'audio');
  if (!job.isValid || lost.length) throw lost.some(d => /codec|encod|decod/.test(d.reason)) || !lost.length ? no() : new Error('the video could not be read');
  job.onProgress = p => onShare(p);
  /* a phone that dims its screen would pause the work */
  let lock = null; try { lock = await navigator.wakeLock.request('screen'); } catch(e){}
  try { await job.execute(); } finally { lock && lock.release().catch(() => {}); input.dispose(); }
  return new Blob([output.target.buffer], {type: 'video/mp4'});
}
window.WOTW_FULLTEXT = {make, block, strength};
})();
