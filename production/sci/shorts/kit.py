"""What every "How Nature Built It" film shares: times, words on screen, sparkles, sound and the video file.

A film is movie_<name>.py with frame(t) -> picture without its captions, CUES (music), and fx() (sounds). Run it with make.py."""
import json
import math
import os
import random
import subprocess
import sys
import cairo
import cv2
import numpy as np
from clay import W, H, Cam, Clay, Flat, blob, fill, stroke, rrect, lerp, clamp, ease, pop, mix, rgb, bez, taper  # noqa: F401  (films import these from here)

HERE = os.path.dirname(os.path.abspath(__file__))
NAME, OUT = sys.argv[1], sys.argv[2]
SC = __import__(f'script_{NAME}')
FPS = 24
TL = json.load(open(f'{OUT}/timeline.json'))
B, TOTAL = TL['beats'], TL['total']
SKIP_CAP = ('t1',)                 # the title card says these words


def A(b, i=0):
    return B[b]['lines'][i]['at']


def E_(b, i=0):
    return B[b]['lines'][i]['end']


def S(b):
    return B[b]['start']


def ramp(t, a, d):
    return ease((t - a) / d)


def keys(t, ks):
    """[(time, value or tuple)] with eased moves between them."""
    if t <= ks[0][0]:
        return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t < t1:
            u = ease((t - t0) / (t1 - t0))
            return tuple(lerp(p, q, u) for p, q in zip(v0, v1)) if isinstance(v0, tuple) else lerp(v0, v1, u)
    return ks[-1][1]


def hit(t, a, d=0.5):
    """0 -> 1 -> 0 once, from time a."""
    return math.sin(clamp((t - a) / d) * math.pi) if t > a else 0.0


def after(t, a, d):
    """0 before time a, then pops up to 1."""
    return pop((t - a) / d) if t > a else 0.0


class Backdrop:
    """A painted place, drawn once and then moved with the camera. draw(c) uses world coordinates."""

    def __init__(self, x, y, w, h, draw):
        self.x, self.y, self.w, self.h, self.draw, self.pic = x, y, w, h, draw, None

    def onto(self, img, cam):
        if self.pic is None:
            buf = np.zeros((self.h, self.w, 4), np.uint8)
            s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, self.w, self.h)
            c = cairo.Context(s)
            c.translate(-self.x, -self.y)
            self.draw(c)
            s.flush()
            self.pic = buf[:, :, :3].copy()
        z = cam.z
        m = np.float32([[z, 0, cam.sx + (self.x - cam.x) * z], [0, z, cam.sy + (self.y - cam.y) * z]])
        cv2.warpAffine(self.pic, m, (W, H), dst=img, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def cheer(t, r2, end):
    """How the finished animal jumps for joy after "you just built": the character's settings, and how strong the rays are."""
    if t < r2:
        return {}, 0.0
    return (dict(open=0.7 * ramp(t, r2, 0.2) * (1 - ramp(t, r2 + 2.4, 0.4)), squash=0.9 * math.sin((t - r2) * 9) * math.exp(-(t - r2) * 2.4),
                 hop=-60 * abs(math.sin((t - r2 - 0.5) * 6)) * (1 - ramp(t, r2 + 1.8, 0.4)) if t > r2 + 0.5 else 0.0),
            ramp(t, r2 - 0.1, 0.5) * (1 - ramp(t, end - 0.4, 0.4)))


def stars(img, t, u, y1=820, seed=9):
    """Stars that come out as it gets dark (u 0..1)."""
    with Flat(img) as c:
        q = random.Random(seed)
        for i in range(60):
            a = 0.5 + 0.5 * math.sin(t * q.uniform(0.8, 2.4) + i)
            star(c, q.uniform(20, W - 20), q.uniform(20, y1), q.uniform(4, 11), '#fff6df', (0.35 + 0.6 * a) * u, i)


# ------------------------------------------------------------------ words
def font(c, size):
    c.select_font_face('Baloo 2', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    c.set_font_size(size)


def chunks(text):
    """[(word, yellow)] from *starred* text."""
    out, on = [], False
    for w in text.split():
        a = w.startswith('*')
        on = on or a
        out.append((w.replace('*', ''), on))
        if '*' in w[1:]:
            on = False
    return out


CX, CW = 512, 690                 # captions: x 160-864, y 14%-25%, two lines at most


def caption(img, t):
    for bid, b in B.items():
        if bid in SKIP_CAP:
            continue
        ls = b['lines']
        for i, l in enumerate(ls):
            nxt = ls[i + 1]['at'] if i + 1 < len(ls) else l['end'] + 0.35
            if l['at'] - 0.05 <= t < nxt - 0.02:
                words = chunks(l['text'])
                with Flat(img) as c:
                    for size in range(62, 45, -2):                   # long lines get a little smaller (never under 46)
                        font(c, size)
                        sp = c.text_extents('n n').x_advance - c.text_extents('nn').x_advance
                        wd = [c.text_extents(w).x_advance for w, _ in words]
                        rows = [list(range(len(words)))]
                        if sum(wd) + sp * (len(wd) - 1) > CW:        # break where the two lines are most even
                            best = min(range(1, len(words)), key=lambda n: abs(sum(wd[:n]) + sp * (n - 1) - (sum(wd[n:]) + sp * (len(wd) - n - 1))))
                            rows = [rows[0][:best], rows[0][best:]]
                        rw = [sum(wd[j] for j in r) + sp * (len(r) - 1) for r in rows]
                        if max(rw) <= CW:
                            break
                    assert max(rw) <= CW, l['text']
                    y0 = 385 - (len(rows) - 1) * 36
                    k = 0.9 + 0.1 * pop((t - l['at'] + 0.05) / 0.22)
                    c.translate(CX, 385)
                    c.scale(k, k)
                    c.translate(-CX, -385)
                    pw, ph = max(rw) + 64, 72 * len(rows) + 30
                    rrect(c, CX - pw / 2, y0 - 62, pw, ph, 26)
                    fill(c, '#120b2a', 0.45)
                    for q, r in enumerate(rows):
                        x, y = CX - rw[q] / 2, y0 + q * 72
                        for j in r:
                            c.move_to(x, y)
                            c.text_path(words[j][0])
                            c.set_line_join(cairo.LINE_JOIN_ROUND)
                            c.set_line_width(11)
                            c.set_source_rgb(*rgb('#1b1036')[:3])
                            c.stroke_preserve()
                            fill(c, '#ffd23f' if words[j][1] else '#ffffff')
                            x += wd[j] + sp
                return


def big_words(img, rows, t, y, sizes, cols):
    with Flat(img) as c:
        n = 0
        for i, (row, size, col) in enumerate(zip(rows, sizes, cols)):
            font(c, size)
            y += size * 0.92 if i else 0
            tw = c.text_extents(row).x_advance
            x = CX - tw / 2
            for ch in row:
                adv = c.text_extents(ch).x_advance
                k = pop((t - n * 0.035) / 0.3)
                if k > 0.02 and ch != ' ':
                    c.save()
                    c.translate(x + adv / 2, y - size * 0.3)
                    c.rotate(0.05 * math.sin(n * 1.7 + t * 2))
                    c.scale(k, k)
                    c.move_to(-adv / 2, size * 0.3)
                    c.text_path(ch)
                    c.set_line_join(cairo.LINE_JOIN_ROUND)
                    c.set_line_width(size * 0.2)
                    c.set_source_rgb(*rgb('#1b1036')[:3])
                    c.stroke_preserve()
                    fill(c, col)
                    c.restore()
                x += adv
                n += 1


def star(c, x, y, r, col, a=1.0, rot=0.0):
    for i in range(8):
        q = r if i % 2 == 0 else r * 0.36
        an = rot + i * math.pi / 4
        (c.move_to if i == 0 else c.line_to)(x + math.cos(an) * q, y + math.sin(an) * q)
    c.close_path()
    fill(c, col, a)


def burst(img, cam, x, y, u, n=10, r=150, seed=1, cols=('#ffd23f', '#ffffff', '#ff9ab0')):
    if not 0 < u < 1:
        return
    q = random.Random(seed)
    with Flat(img, cam) as c:
        for i in range(n):
            a = i / n * 6.283 + q.uniform(-0.2, 0.2)
            d = r * (1 - (1 - u) ** 3) * q.uniform(0.75, 1.15)
            star(c, x + math.cos(a) * d, y + math.sin(a) * d, 24 * (1 - u) + 5, cols[i % len(cols)], 1 - u * u, a)


def night(img, k, holes=()):
    """Darkens the picture by k; holes (screen x, y, radius) stay lighter."""
    if k < 0.01:
        return
    m = np.full((H // 8, W // 8), 1.0, np.float32)
    yy, xx = np.mgrid[0:H // 8, 0:W // 8].astype(np.float32) * 8
    for x, y, r in holes:
        m *= 1 - 0.8 * np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * r * r))
    m = cv2.resize(m, (W, H))
    f = cv2.merge([1 - k * 0.72 * m, 1 - k * 0.86 * m, 1 - k * 0.92 * m])
    img[:] = cv2.multiply(img, f, dtype=cv2.CV_8U)


def chip(img, text, x, y, u, col='#ffd23f'):
    if u < 0.02:
        return
    with Flat(img) as c:
        font(c, 60)
        w = c.text_extents(text).x_advance
        c.translate(x, y)
        c.scale(pop(u), pop(u))
        rrect(c, -w / 2 - 34, -48, w + 68, 96, 48)
        fill(c, col)
        c.move_to(-w / 2, 21)
        c.text_path(text)
        fill(c, '#1b1036')


def qmark(img, cam, x, y, t):
    u = pop(t / 0.35) * (1 - ramp(t, 1.7, 0.25))
    if u < 0.03:
        return
    with Flat(img, cam) as c:
        c.translate(x, y + 8 * math.sin(t * 5))
        c.rotate(0.14 * math.sin(t * 4))
        c.scale(u, u)
        font(c, 210)
        c.move_to(-c.text_extents('?').x_advance / 2, 70)
        c.text_path('?')
        c.set_line_width(34)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_source_rgb(*rgb('#1b1036')[:3])
        c.stroke_preserve()
        fill(c, '#ffd23f')


def rays(img, x, y, t, u, col='#ffe9a0'):
    """Turning sun rays behind the finished animal."""
    if u < 0.01:
        return
    with Flat(img) as c:
        for i in range(14):
            a = i * math.pi / 7 + t * 0.25
            c.move_to(x, y)
            c.line_to(x + 1500 * math.cos(a), y + 1500 * math.sin(a))
            c.line_to(x + 1500 * math.cos(a + 0.22), y + 1500 * math.sin(a + 0.22))
            c.close_path()
        fill(c, col, 0.26 * u)


def confetti(img, v, gone=0.0):
    """v: seconds since it began to fall; gone 0..1 fades it out."""
    if v < 0 or gone >= 1:
        return
    q = random.Random(33)
    with Flat(img) as c:
        for i in range(80):
            x0, sp, ph = q.uniform(0, W), q.uniform(420, 760), q.uniform(0, 6)
            yy = -80 - q.uniform(0, 700) + sp * v
            c.save()
            c.translate(x0 + 40 * math.sin(v * 3 + ph), yy)
            c.rotate(v * 4 + ph)
            c.scale(1, 0.35 + 0.65 * abs(math.sin(v * 6 + ph)))
            rrect(c, -11, -15, 22, 30, 5)
            fill(c, q.choice(['#ffd23f', '#ff7d95', '#79c95a', '#5ab8ff', '#ffffff']), 1 - gone)
            c.restore()


def iris(img, t, at):
    """A yellow circle closes and opens again at `at` (a change of place)."""
    v = (t - at) / 0.4
    if -1 < v < 1:
        with Flat(img) as c:
            blob(c, 540, 960, 1150 * ease(1 + min(v, 0)), 1150 * ease(1 + min(v, 0)))
            if v > 0:
                c.new_sub_path()
                c.arc_negative(540, 960, 1150 * ease(v), 2 * math.pi, 0)
                c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            fill(c, '#ffd23f')


def lights(img, cam, t, a, col='#fff0c0'):
    """A few floating lights in the quiet talk at the end, from time a."""
    with Flat(img, cam) as c:
        q = random.Random(9)
        for i in range(22):
            b = 0.5 + 0.5 * math.sin(t * q.uniform(0.8, 2) + i)
            star(c, q.uniform(-150, 1200), q.uniform(-200, 1500) - 14 * (t - a), q.uniform(7, 15), col, 0.55 * b * ramp(t, a + 0.5, 2), i)


# ------------------------------------------------------------------ sound
def audio(movie, path):
    os.environ['SCI_MUSIC'] = 'files'
    sys.path.insert(0, os.path.join(HERE, '..', 'framework'))
    import soundfile as sf
    from sci import score
    m = score.Mix(TOTAL, 3)
    m.cues = np.zeros(m.N)
    for name, a, b in movie.cues():
        m.cue(score.cue_file(name), a, b)              # each once, at a mood change, then silence
    intro = f'{OUT}/intro.wav'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{HERE}/../framework/eleven/intro.mp4', '-ac', '1', '-ar', str(score.SR), intro], check=True)
    ia, _ = sf.read(intro)
    m.add(m.cues, S('intro'), ia * 0.42 / (np.abs(ia).max() + 1e-9))
    for t, n in movie.fx():
        m.sfx_at(t, n)
    for b in B.values():
        for l in b['lines']:
            m.voice(l['at'], f"{OUT}/vo/{l['file']}", -2 if l['mood'] == 'hush' else 0)
    m.master(path)


def picture(movie, t, captions=True):
    """captions: True, False, or 'both' for (with, without) from one drawing."""
    a = S('intro')
    if a <= t < a + SC.INTRO:                          # the series intro, as it is
        if picture.intro is None:
            v = cv2.VideoCapture(f'{HERE}/../framework/eleven/intro.mp4')
            picture.intro = []
            while True:
                ok, f = v.read()
                if not ok:
                    break
                picture.intro.append(cv2.imencode('.jpg', f, [1, 95])[1])
        i = min(len(picture.intro) - 1, int((t - a) * 24))
        img = cv2.imdecode(picture.intro[i], 1)
        return (img, img) if captions == 'both' else img
    img = movie.frame(t)
    if captions == 'both':
        clean = img.copy()
        caption(img, t)
        return fades(img, t), fades(clean, t)
    if captions:
        caption(img, t)
    return fades(img, t)


def fades(img, t):
    fade = min(1, t / 0.3) * (1 - ramp(t, TOTAL - 1.0, 0.95))
    if S('t1') - 0.01 < t < S('t1') + 0.35:                          # opens out of the white circle of the intro
        u = clamp((t - S('t1')) / 0.35)
        cv2.addWeighted(img, u, np.full_like(img, 255), 1 - u, 0, dst=img)
    if fade < 1:
        img[:] = cv2.convertScaleAbs(img, alpha=fade)
    return img


picture.intro = None
