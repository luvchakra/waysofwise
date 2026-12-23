"""Make the "Full text" version of an episode: the captioned video with the player's text burned in.

Usage:
  python3 production/tools/fulltext.py <id> captioned.mp4 out.mp4 [--clean clean.mp4] [--png preview.png]

What it draws (the same words the player shows over the video, in the site's fonts and colours):
  series name ("The Ways of Whisker"), "Season 1 · Episode 1", the episode title (Yatra One) and the moral
  (Kalam Bold, cream), as one block bottom-left on a dark fade, like season.html's .meta + .shade.
  No player buttons, progress bar or language chip.

Where: inside production/safe-zones.json. The block's last line ends at text_area.y1 (78%, above Instagram's
bottom UI), its words stay inside tall_phone x (so 20:9 phones don't crop them). The series name sits in the
block, not at the very top, because the top 14% is under Instagram's header and Whisker/Science captions use the
top slot right below it.

Captions in the low slots: with --clean (the caption-free copy of the same render, R2 clean/<key>), the tool finds
the moments a caption is drawn in the block's area (captioned vs clean frame difference) and fades the block out
for them, so it never covers a caption. Whisker captions always sit in the top slot, so Whisker needs no clean file.

Episode words come from episodes.json / vedas.json / science.json / eng.json / sci.json / comp.json / num.json / mon.json; numbering matches the admin page.
Upload result to R2 text/<same key as the captioned file>, e.g. text/ep01.mp4, text/vedas/v01.mp4,
text/science/wos01.mp4, text/eng/eng01.mp4, text/sci/sci01.mp4, text/comp/cmp01.mp4, text/num/num01.mp4, text/mon/mon01.mp4. Re-run whenever an episode's captioned video in R2 is replaced.
Needs: ffmpeg, pillow, numpy."""
import sys, os, json, subprocess, argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
FONTS = os.path.join(ROOT, 'production', 'vedas', 'animation-framework', 'assets', 'fonts')
W, H = 1080, 1920
SZ = json.load(open(os.path.join(ROOT, 'production', 'safe-zones.json')))
X0 = int(SZ['tall_phone']['x0'] * W)          # 160: left edge of words
X1 = int(SZ['tall_phone']['x1'] * W)          # 920: right edge of words
Y1 = int(SZ['text_area']['y1'] * H)           # 1498: last line ends here (Instagram's bottom UI below)
ACC, INK, CREAM = (242, 154, 46), (255, 248, 236), (255, 230, 192)   # site --acc, title ink, nugget cream

SERIES = {'whisker': ('episodes.json', 'The Ways of Whisker', ''), 'vedas': ('vedas.json', 'The Way of Vedas', 'vedas/'),
          'science': ('science.json', 'The Ways of Superstitions', 'science/'), 'eng': ('eng.json', 'The Ways of English', 'eng/'), 'sci': ('sci.json', 'The Ways of Science', 'sci/'),
          'comp': ('comp.json', 'The Ways of Computers', 'comp/'),
          'num': ('num.json', 'The Ways of Numbers', 'num/'),
          'mon': ('mon.json', 'The Ways of Money', 'mon/')}

def series_of(eid):
    if eid.startswith('ep'): return 'whisker'
    if eid.startswith('wos'): return 'science'
    if eid.startswith('eng'): return 'eng'
    if eid.startswith('sci'): return 'sci'
    if eid.startswith('cmp'): return 'comp'
    if eid.startswith('num'): return 'num'
    if eid.startswith('mon'): return 'mon'
    return 'vedas'

LEVELS = {s: ['Basic', 'Intermediate', 'Advanced'] for s in ('sci', 'eng', 'comp', 'num', 'mon')}   # same as config.js LEVELS
LEVELS['sci'].append('How Nature Built It')
def season_name(series, n):
    names = LEVELS.get(series, [])
    return names[n - 1] if n <= len(names) else f'Season {n}'

def episode(eid):
    s = series_of(eid); f, show, pre = SERIES[s]
    e = next(x for x in json.load(open(os.path.join(ROOT, f))) if x['id'] == eid)
    if s == 'whisker': season = (e['n'] - 1) // 12 + 1; ep = e['n'] - (season - 1) * 12
    else: season = e.get('season') or 1; ep = e['n']
    return {'id': eid, 'series': s, 'show': show, 'season': season, 'ep': ep, 'title': e['title'], 'nugget': e.get('nugget', ''),
            'key': f"{pre}{eid}.mp4"}

def font(name, size): return ImageFont.truetype(os.path.join(FONTS, name), size)
def inter(size):
    for p in ('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', os.path.join(FONTS, 'Baloo2-600.ttf')):
        if os.path.exists(p): return ImageFont.truetype(p, size)

def wrap(d, text, f, width, max_lines):
    """Balanced wrap (like CSS text-wrap: balance) into at most max_lines; None when it doesn't fit."""
    words = text.split(); best = None
    for n in range(1, max_lines + 1):
        lines, cur = [], []
        target = d.textlength(text, font=f) / n
        for w in words:
            t = ' '.join(cur + [w])
            if cur and (d.textlength(t, font=f) > width or (len(lines) < n - 1 and d.textlength(' '.join(cur), font=f) >= target)):
                lines.append(' '.join(cur)); cur = [w]
            else: cur.append(w)
        if cur: lines.append(' '.join(cur))
        if len(lines) <= n and all(d.textlength(l, font=f) <= width for l in lines): best = lines; break
    return best

def fit(d, text, name, sizes, width, max_lines):
    for s in sizes:
        f = font(name, s) if name else inter(s); l = wrap(d, text, f, width, max_lines)
        if l: return f, l, s
    f = font(name, sizes[-1]) if name else inter(sizes[-1])
    return f, wrap(d, text, f, width, 9) or [text], sizes[-1]

def overlay(e):
    """RGBA 1080x1920 overlay and the y where the text block starts."""
    m = Image.new('L', (1, 1)); d = ImageDraw.Draw(m); width = X1 - X0
    ft, tl, ts = fit(d, e['title'], 'YatraOne.ttf', [72, 66, 60, 56], width, 2)
    fn, nl, ns = fit(d, e['nugget'], 'Kalam-Bold.ttf', [46, 44], width, 2)
    if len(nl) > 2: fn, nl, ns = fit(d, e['nugget'], 'Kalam-Bold.ttf', [44, 40], width, 3)
    fs = font('YatraOne.ttf', 42); fe = inter(34)
    rows = [(e['show'], fs, INK, 42 * 1.15, 6), (f"{season_name(e['series'], e['season'])} · Episode {e['ep']}", fe, ACC, 34 * 1.3, 8)]
    rows += [(l, ft, INK, ts * 1.08, 0) for l in tl]; rows[-1] = rows[-1][:4] + (10,)
    rows += [(l, fn, CREAM, ns * 1.3, 0) for l in nl]
    total = sum(r[3] + r[4] for r in rows)
    top = Y1 - total
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    # dark fade behind the block, like the player's .shade (transparent -> rgba(10,4,10,.85) at the bottom)
    fade0 = max(0, int(top - 260)); g = np.zeros((H, W, 4), np.uint8); g[..., 0], g[..., 1], g[..., 2] = 10, 4, 10
    ramp = np.clip((np.arange(H) - fade0) / max(1, Y1 - fade0), 0, 1) ** 1.3 * 0.8
    g[..., 3] = (ramp * 255).astype(np.uint8)[:, None]
    img = Image.alpha_composite(img, Image.fromarray(g, 'RGBA'))
    txt = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    dt, ds = ImageDraw.Draw(txt), ImageDraw.Draw(sh); y = top
    for text, f, col, lh, gap in rows:
        asc, desc = f.getmetrics(); by = y + (lh - (asc + desc)) / 2
        dt.text((X0, by), text, font=f, fill=col + (255,)); ds.text((X0, by + 3), text, font=f, fill=(0, 0, 0, 170))
        y += lh + gap
    sh = sh.filter(ImageFilter.GaussianBlur(7))
    img = Image.alpha_composite(Image.alpha_composite(img, sh), txt)
    return img, int(top)

def probe(path):
    o = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate,nb_frames:format=duration',
                                   '-of', 'json', path], capture_output=True, text=True, check=True).stdout)
    s = o['streams'][0]; a, b = s['r_frame_rate'].split('/')
    return int(s['width']), int(s['height']), float(a) / float(b), float(o['format']['duration'])

def caption_times(cap, clean, y0, fps=5):
    """Spans (t0, t1) where a caption is drawn at or below y0: captioned and clean copies differ there."""
    sw, sh = 135, 240; ya = int(y0 / H * sh) - 6
    def frames(p):
        pr = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'fps={fps},scale={sw}:{sh},format=gray', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
        while True:
            b = pr.stdout.read(sw * sh)
            if len(b) < sw * sh: break
            yield np.frombuffer(b, np.uint8).reshape(sh, sw)
    hits = []
    for i, (a, b) in enumerate(zip(frames(cap), frames(clean))):
        diff = np.abs(a[ya:, :].astype(int) - b[ya:, :].astype(int)) > 40
        if diff.mean() > 0.004: hits.append(i / fps)
    spans = []
    for t in hits:
        if spans and t - spans[-1][1] <= 1.2: spans[-1][1] = t
        else: spans.append([t, t])
    return [(max(0, a - 0.35), b + 0.2 + 0.35) for a, b in spans]

def render(e, cap, out, clean=None, png=None):
    ov, top = overlay(e)
    if png: ov.save(png)
    w, h, fps, dur = probe(cap)
    if (w, h) != (W, H): ov = ov.resize((w, h), Image.LANCZOS); top = int(top * h / H)
    spans = caption_times(cap, clean, top) if clean else []
    arr = np.asarray(ov).astype(np.float32); y0 = max(0, int(np.argmax(arr[..., 3].max(axis=1) > 0)))
    rgb, al = arr[y0:, :, :3], arr[y0:, :, 3:] / 255.0
    def strength(t):   # 1 = block shown; fades over 0.3 s around caption spans
        s = 1.0
        for a, b in spans:
            if a - 0.3 < t < b + 0.3: s = min(s, max(0.0, (a - t) / 0.3, (t - b) / 0.3))
        return s
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', cap, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', f'{fps}', '-i', '-',
                            '-i', cap, '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264', '-preset', 'faster', '-crf', '23', '-pix_fmt', 'yuv420p',
                            '-c:a', 'copy', '-movflags', '+faststart', '-shortest', out], stdin=subprocess.PIPE)
    n, size = 0, w * h * 3
    while True:
        b = dec.stdout.read(size)
        if len(b) < size: break
        f = np.frombuffer(b, np.uint8).reshape(h, w, 3).copy(); k = strength(n / fps)
        if k > 0:
            a = al * k; f[y0:] = (f[y0:] * (1 - a) + rgb * a).astype(np.uint8)
        enc.stdin.write(f.tobytes()); n += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    if enc.returncode: raise SystemExit('encode failed')
    return {'frames': n, 'hidden': [(round(a, 2), round(b, 2)) for a, b in spans]}

if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('id'); p.add_argument('captioned'); p.add_argument('out')
    p.add_argument('--clean'); p.add_argument('--png'); a = p.parse_args()
    e = episode(a.id)
    print(json.dumps({'id': a.id, 'key': e['key'], **render(e, a.captioned, a.out, a.clean, a.png)}))
