"""Episode 21: The Duck's Short Legs (comparisons).
Everything episode-specific lives in this file and is patched in for this process only:
  - Tiger's kinked tail (TIGER['kink']) and a soot-covered Tiger (Tg(..., soot=0..1))
  - X: an Actor that can be nudged, lifted and rotated (rolls, shakes, tumbles)
  - sets: 'wall' (flat house wall with ledge / window / wall top), 'bakery' (chimney and soot heap),
    'birdsky' (egret and duck flying), 'imagine' (parchment daydream with standing birds whose legs
    stretch and shrink), 'tap' (wash under the tap), 'bowl' (steel bowl seen from above with a reflection)
  - props: bubble (thought bubble with any cat's face), puffs, burst, sparkles, bucket, butterfly, winfront
  - sounds: sneeze, clang, laugh, pop, boing, boing_down, water:N, sparkle, cough
"""
import math, random
import numpy as np
import cairo
import whisker.engine as _eng
import whisker.art as _art
from whisker import score as _score, voices as _voices
from whisker.engine import *

S = SPOTS
EP = Episode(
    id='ep21', title="The Duck's Short Legs",
    nugget="Stop measuring yourself with someone else's stick.",
    nugget_sub='Long legs or short, stripes or grey: each is perfect for the one who has it. Comparison always has a loser, and it is always you.',
    source='Zhuangzi, and Tao Te Ching chapter 2', tod='morning', rain=False, seed=21)

EP.lines([
    ('n1', 'narrator', 'It began the night Tiger saw Kaalu slip through the shadows. Black as ink. Invisible.'),
    ('t1', 'tiger', 'I wish I were black. Stripes are so loud.'),
    ('n2', 'narrator', 'Next day, Megh walked a narrow ledge, without a single wobble.'),
    ('t2', 'tiger', 'I wish I were graceful, like Megh.'),
    ('n3a', 'narrator', 'Then Sultan, fluffy as a cloud.'),
    ('t3a', 'tiger', 'I wish I were fluffy.'),
    ('n3b', 'narrator', 'Then Bruno, big and broad.'),
    ('t3b', 'tiger', 'I wish I were big.'),
    ('n4', 'narrator', 'By the end of the week, Tiger had wished to be every cat in the alley. And felt smaller every day.'),
    ('n5', 'narrator', 'On the seventh night, Tiger rolled in the soot behind the bakery, until every stripe was gone.'),
    ('n6b', 'narrator', 'It almost worked. Until Tiger sneezed, and walked straight into a bucket.'),
    ('t4', 'tiger', "Everyone else is something. Kaalu is dark. Megh is graceful. And I'm just... stripy."),
    ('w1b', 'whisker', "Look up. The egret's legs are long. The duck's legs are short."),
    ('w2', 'whisker', 'Suppose you felt sorry for the duck, and stretched its legs?'),
    ('t5', 'tiger', 'It would hurt the duck.'),
    ('w3', 'whisker', "And if you cut the egret's legs short?"),
    ('t6', 'tiger', 'That would hurt the egret.'),
    ('w4', 'whisker', 'Each is exactly right. Each is only wrong, when held next to the other.'),
    ('w5', 'whisker', "Measure yourself with someone else's stick, and you will always come up short."),
    ('w6', 'whisker', 'Megh came to me yesterday. She wished she had stripes like yours.'),
    ('t7', 'tiger', 'Megh? Wishes she were me?'),
    ('w7a', 'whisker', 'Kaalu wishes nobody flinched at him in the dark.'),
    ('w7b', 'whisker', 'Sultan wishes he could go outside.'),
    ('w7c', 'whisker', 'Every cat is comparing. And every cat is losing.'),
    ('n7a', 'narrator', 'That morning, Tiger washed off every bit of soot.'),
    ('n7b', 'narrator', 'In the steel bowl, the stripes shone back. Orange, and bright.'),
    ('n8', 'narrator', 'And the bent tail, kinked to one side.'),
    ('t8', 'tiger', 'Exactly right. For a Tiger.'),
    ('w8', 'whisker', "The duck's legs are short. And exactly right."),
])


def LD(i):
    """Length of a voice line in seconds (cached synthesis)."""
    l = EP.L[i]
    return _voices.synth(l['text'], CAST[l['spk']]['voice'])[1]


def lstart(pre, ids, k=0, gap=0.5):
    """Shot-local second at which the k-th line of a shot starts."""
    t = pre + EXTRA_PRE
    for i in ids[:k]:
        t += LD(i) + gap + EXTRA_GAP
    return t


def clamp(x, a=0.0, b=1.0):
    return min(max(x, a), b)


def popk(tl, t0, d=0.35):
    k = clamp((tl - t0) / d)
    return k * (1 + 0.22 * math.sin(math.pi * k))


def keycam(keys, shake_at=None):
    """keys: [(seconds, (x, y, zoom)), ...]; shake_at: second of an impact."""
    def f(tl, d):
        out = keys[-1][1]
        if tl <= keys[0][0]:
            out = keys[0][1]
        else:
            for (ta, a), (tb, b) in zip(keys, keys[1:]):
                if tl <= tb:
                    k = smooth((tl - ta) / max(tb - ta, 1e-6))
                    out = tuple(lerp(a[i], b[i], k) for i in range(3))
                    break
        if shake_at is not None and tl > shake_at:
            a = 16 * math.exp(-(tl - shake_at) * 4)
            out = (out[0] + math.sin(tl * 53) * a, out[1] + math.cos(tl * 47) * a, out[2])
        return out
    return FnCam(f)


# ================================================================== Tiger's kinked tail
TIGER['kink'] = True
_orig_tail = _art._tail


def _bez(p, u):
    a, b, c, d = p
    m = 1 - u
    return (m ** 3 * a[0] + 3 * m * m * u * b[0] + 3 * m * u * u * c[0] + u ** 3 * d[0],
            m ** 3 * a[1] + 3 * m * m * u * b[1] + 3 * m * u * u * c[1] + u ** 3 * d[1])


def _tail_kink(ctx, P, pts, width, s):
    if not P.get('kink'):
        return _orig_tail(ctx, P, pts, width, s)
    segs = [pts[0:4]] + ([[pts[3]] + list(pts[4:7])] if len(pts) > 4 else [])
    pp = []
    for sg in segs:
        for k in range(15):
            pp.append(_bez(sg, k / 14))
    n = len(pp)
    k0 = int(n * 0.70)
    px, py = pp[k0]
    ang = 1.05
    c, sn = math.cos(ang), math.sin(ang)
    for i in range(k0 + 1, n):
        dx, dy = pp[i][0] - px, pp[i][1] - py
        pp[i] = (px + dx * c - dy * sn, py + dx * sn + dy * c)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_MITER)
    ctx.set_miter_limit(6)

    def path():
        ctx.move_to(*pp[0])
        for q in pp[1:]:
            ctx.line_to(*q)
    for col, w in ((P['line'], width + 8 * s), (P['body'], width)):
        path()
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    if P.get('stripe'):
        ctx.set_dash([10 * s, 18 * s])
        path()
        setc(ctx, P['stripe'])
        ctx.set_line_width(width * 0.9)
        ctx.stroke()
        ctx.set_dash([])
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)


_art._tail = _tail_kink

# ================================================================== soot
SOOT = dict(body='#3d3937', shade='#2b2827', light='#59534f', white='#4d4845', stripe='#353130', ear='#6e5a55')
_T0 = dict(TIGER)


def _rgb(c):
    return hexc(c)[:3] if isinstance(c, str) else tuple(c)[:3]


def set_soot(k):
    for key, v in SOOT.items():
        if k <= 0.001:
            TIGER[key] = _T0[key]
        else:
            a, b = _rgb(_T0[key]), _rgb(v)
            TIGER[key] = tuple(lerp(a[i], b[i], k) for i in range(3))


class X(Actor):
    """Actor with extra animatable dx, dy (pixels) and rot (radians, about the body centre)."""

    def __init__(self, char, pose='sit', dx=0.0, dy=0.0, rot=0.0, pivot=95, **kw):
        super().__init__(char, pose, **kw)
        self.dx, self.dy, self.rot, self.pivot = dx, dy, rot, pivot

    def draw(self, ctx, tl, tg, d, ep):
        dx, dy, rot = V(self.dx, tl, d), V(self.dy, tl, d), V(self.rot, tl, d)
        x, y = self.at
        if self.to:
            t0, t1 = self.move or (0, d)
            k = clamp((tl - t0) / max(t1 - t0, 1e-6))
            if self.pose not in ('walk', 'run'):
                k = smooth(k)
            x, y = lerp(self.at[0], self.to[0], k), lerp(self.at[1], self.to[1], k)
        sc = (V(self.scale, tl, d) if self.scale is not None else depth_scale(y)) * CAST[self.char]['size']
        ctx.save()
        ctx.translate(dx, dy)
        if rot:
            ctx.translate(x, y - self.pivot * sc)
            ctx.rotate(rot)
            ctx.translate(-x, -(y - self.pivot * sc))
        super().draw(ctx, tl, tg, d, ep)
        ctx.restore()


class Tg(X):
    """Tiger, optionally covered in soot (0 clean .. 1 black)."""

    def __init__(self, pose='sit', soot=0.0, **kw):
        super().__init__('tiger', pose, **kw)
        self.soot = soot

    def draw(self, ctx, tl, tg, d, ep):
        set_soot(V(self.soot, tl, d))
        try:
            super().draw(ctx, tl, tg, d, ep)
        finally:
            set_soot(0)


# ================================================================== small props
def bubble(ctx, x, y, s=1.0, t=0.0, char='megh', pop=1.0, tail=(-60, 150), look=(0, 0), smile=0.3, eye=1.0, hs=1.0):
    """Thought bubble holding a cat's face. pop 0..1 (may overshoot). tail = offset of the thinker."""
    k = pop
    if k <= 0.02:
        return
    r = 118 * s * k
    for j, f in enumerate((0.55, 0.78)):
        setc(ctx, (1, 1, 1, 0.92))
        ellipse(ctx, x + tail[0] * s * (1 - f * 0.55), y + tail[1] * s * (1 - f * 0.55), (10 + j * 9) * s * k, (10 + j * 9) * s * k)
        ctx.fill_preserve()
        setc(ctx, (0.3, 0.25, 0.3, 0.6))
        ctx.set_line_width(2.5)
        ctx.stroke()
    lobes = [(math.cos(a) * r * 0.62, math.sin(a) * r * 0.5, r * 0.55) for a in [i * math.pi / 4 for i in range(8)]]
    for stroke in (True, False):
        for lx, ly, lr in lobes + [(0, 0, r * 0.9)]:
            ellipse(ctx, x + lx, y + ly, lr, lr * 0.92)
            if stroke:
                setc(ctx, (0.3, 0.25, 0.3, 0.7))
                ctx.set_line_width(6)
                ctx.stroke()
            else:
                setc(ctx, (1, 0.99, 0.96, 1))
                ctx.fill()
    ctx.save()
    ellipse(ctx, x, y, r * 1.05, r * 0.98)
    ctx.clip()
    bl = 0.1 if (t + x * 0.01) % 3.3 < 0.12 else 1.0
    draw_head(ctx, CAST[char]['pal'], x, y + 14 * s * k, 1.05 * s * k * hs, eye * bl, look, 0.0, smile=smile)
    ctx.restore()


def puffs(ctx, x, y, s=1.0, t=0.0, on=1.0, col=(0.16, 0.15, 0.15), n=9, seed=4, spread=170, rise=120):
    """Dust or soot clouds boiling up around (x, y)."""
    if on <= 0.02:
        return
    rnd = random.Random(seed)
    for k in range(n):
        ph = (t * rnd.uniform(0.7, 1.2) + rnd.random()) % 1.0
        px = x + rnd.uniform(-spread, spread) * s * (0.5 + ph * 0.6)
        py = y - ph * rise * s - rnd.uniform(0, 30) * s
        r = (26 + 46 * ph) * s * rnd.uniform(0.7, 1.2)
        setc(ctx, (*col, 0.5 * on * (1 - ph) ** 1.2))
        ellipse(ctx, px, py, r, r * 0.8)
        ctx.fill()


def burst(ctx, x, y, s=1.0, t=0.0, age=-1.0, col=(0.75, 0.9, 1.0), n=14, seed=2, speed=420, grav=900, size=9, life=1.1):
    """One-off spray of droplets. age = seconds since it went off (negative: not yet)."""
    if age < 0 or age > life:
        return
    rnd = random.Random(seed)
    for k in range(n):
        a = rnd.uniform(-math.pi * 0.95, -math.pi * 0.05)
        v = rnd.uniform(0.4, 1.0) * speed * s
        px = x + math.cos(a) * v * age
        py = y + math.sin(a) * v * age + 0.5 * grav * s * age * age
        setc(ctx, (*col, 0.9 * (1 - age / life)))
        ellipse(ctx, px, py, size * s * rnd.uniform(0.5, 1.1), size * s * rnd.uniform(0.7, 1.4))
        ctx.fill()


def sparkles(ctx, x, y, s=1.0, t=0.0, on=1.0, n=7, spread=160, seed=7, col=(1, 0.97, 0.75)):
    if on <= 0.02:
        return
    rnd = random.Random(seed)
    for k in range(n):
        px, py = x + rnd.uniform(-spread, spread) * s, y + rnd.uniform(-spread, spread) * s
        tw = max(0.0, math.sin(t * rnd.uniform(2.5, 4.5) + rnd.random() * 6.28))
        r = (8 + 20 * tw) * s * on
        setc(ctx, (*col, 0.95 * tw * on))
        ctx.move_to(px, py - r)
        for q in range(1, 8):
            a = -math.pi / 2 + q * math.pi / 4
            rr = r if q % 2 == 0 else r * 0.22
            ctx.line_to(px + math.cos(a) * rr, py + math.sin(a) * rr)
        ctx.close_path()
        ctx.fill()


def bucket(ctx, x, y, s=1.0, t=0.0, rot=0.0):
    """Tin bucket; (x, y) = centre of its base."""
    ctx.save()
    ctx.translate(x, y - 55 * s)
    ctx.rotate(rot)
    ctx.scale(s, s)
    poly(ctx, [(-52, -55), (52, -55), (40, 55), (-40, 55)])
    ctx.set_source(lin_grad(-52, 0, 52, 0, [(0, '#7d868e'), (0.3, '#e9edf0'), (0.6, '#aab2b9'), (1, '#666e76')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    for yy in (-30, 20):
        ctx.move_to(-49 + (yy + 55) * 0.11, yy)
        ctx.line_to(49 - (yy + 55) * 0.11, yy)
        setc(ctx, (0.25, 0.28, 0.32, 0.7))
        ctx.set_line_width(3)
        ctx.stroke()
    ellipse(ctx, 0, -55, 52, 13)
    fill_stroke(ctx, '#4b5158', 4)
    ctx.arc(0, -55, 56, math.pi * 1.05, math.pi * 1.95)
    setc(ctx, '#3a3a40')
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()


def butterfly(ctx, x, y, s=1.0, t=0.0):
    f = abs(math.sin(t * 11))
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(math.sin(t * 1.3) * 0.3)
    for side in (-1, 1):
        for (wx, wy, rx, ry, col) in ((16, -8, 16, 13, '#f39a2a'), (13, 9, 11, 9, '#f7c04a')):
            ellipse(ctx, side * wx * s * (0.25 + 0.75 * f), wy * s, rx * s * (0.25 + 0.75 * f), ry * s)
            fill_stroke(ctx, col, 2, (0.25, 0.15, 0.1))
    setc(ctx, '#2a1a12')
    ellipse(ctx, 0, 0, 3 * s, 13 * s)
    ctx.fill()
    ctx.restore()


def winfront(ctx, x, y, s=1.0, t=0.0, w=460, h=520, glass=0.0):
    """Sill, frame and (optionally) closed glass drawn in front of whoever sits in the window."""
    x0, y0 = x - w / 2, y - h / 2
    if glass > 0.02:
        ctx.rectangle(x0, y0, w, h)
        setc(ctx, (0.75, 0.88, 0.95, 0.16 * glass))
        ctx.fill()
        ctx.save()
        ctx.rectangle(x0, y0, w, h)
        ctx.clip()
        for k, wd in ((0.15, 46), (0.34, 18), (0.72, 30)):
            poly(ctx, [(x0 + w * k, y0 + h), (x0 + w * k + wd, y0 + h), (x0 + w * k + wd + 210, y0), (x0 + w * k + 210, y0)])
            setc(ctx, (1, 1, 1, 0.16 * glass))
            ctx.fill()
        ctx.restore()
        setc(ctx, (0.36, 0.22, 0.14, glass))
        ctx.set_line_width(12)
        ctx.move_to(x, y0)
        ctx.line_to(x, y0 + h)
        ctx.move_to(x0, y - h * 0.12)
        ctx.line_to(x0 + w, y - h * 0.12)
        ctx.stroke()
    ctx.rectangle(x0, y0, w, h)
    setc(ctx, '#6b3d24')
    ctx.set_line_width(18)
    ctx.stroke()
    ctx.rectangle(x0 - 9, y0 - 9, w + 18, h + 18)
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    poly(ctx, [(x0 - 46, y0 + h), (x0 + w + 46, y0 + h), (x0 + w + 34, y0 + h + 40), (x0 - 34, y0 + h + 40)])
    fill_stroke(ctx, '#e9dcc4', 4)
    ctx.rectangle(x0 - 34, y0 + h + 40, w + 68, 16)
    setc(ctx, (0.2, 0.12, 0.08, 0.3))
    ctx.fill()


PROPS.update(bubble=bubble, puffs=puffs, burst=burst, sparkles=sparkles, bucket=bucket, butterfly=butterfly,
             winfront=winfront)


# ================================================================== set: a flat wall
def _ground(ctx, t, y=1560, seed=9, dark=0.0):
    ctx.rectangle(-500, y, 2100, 900)
    ctx.set_source(lin_grad(0, y, 0, y + 500, [(0, '#8a796b'), (1, '#54483f')]))
    ctx.fill()
    rnd = random.Random(seed)
    for _ in range(90):
        gx, gy = rnd.uniform(-300, 1400), rnd.uniform(y + 14, y + 520)
        rr = rnd.uniform(26, 52) * (0.6 + (gy - y) / 600)
        setc(ctx, mix('#9a8a7a', '#5c5047', rnd.random()), 0.5)
        ellipse(ctx, gx, gy, rr, rr * 0.34)
        ctx.fill()
    ctx.rectangle(-500, y - 4, 2100, 16)
    setc(ctx, (0.1, 0.07, 0.06, 0.55))
    ctx.fill()


def wallset(ctx, t, tod='morning', col=('#e3b077', '#bd8048'), ledge=None, window=None, top=None, seed=3,
            bricks=0.0, lamp=None, win_warm=0.0):
    if top is not None:
        sky(ctx, t, tod)
    y0 = top if top is not None else -700
    ctx.rectangle(-500, y0, 2100, 1560 - y0)
    ctx.set_source(lin_grad(0, max(y0, 0), 0, 1560, [(0, col[0]), (1, col[1])]))
    ctx.fill()
    rnd = random.Random(seed)
    if bricks > 0:
        for row in range(int((1560 - y0) / 46) + 1):
            yy = y0 + row * 46
            for cx in range(-10, 30):
                xx = cx * 104 + (52 if row % 2 else 0) - 300
                ctx.rectangle(xx + 3, yy + 3, 98, 40)
                setc(ctx, mix(col[0], col[1], rnd.random()), 0.55 * bricks)
                ctx.fill()
    for _ in range(28):
        px, py = rnd.uniform(-200, 1250), rnd.uniform(max(y0 + 30, -250), 1500)
        setc(ctx, '#fff0d8' if rnd.random() < 0.55 else '#6a4426', 0.16)
        ellipse(ctx, px, py, rnd.uniform(40, 130), rnd.uniform(18, 60))
        ctx.fill()
    for _ in range(7):
        px = rnd.uniform(-100, 1180)
        ctx.rectangle(px, max(y0, -200), rnd.uniform(14, 36), rnd.uniform(200, 700))
        setc(ctx, (0.25, 0.15, 0.08, 0.07))
        ctx.fill()
    if top is not None:
        ctx.rectangle(-500, top - 30, 2100, 44)
        fill_stroke(ctx, '#d2c4ae', 4)
        ctx.rectangle(-500, top + 14, 2100, 22)
        setc(ctx, (0.15, 0.08, 0.05, 0.3))
        ctx.fill()
    if window:
        wx, wy, ww, wh = window
        x0, yw = wx - ww / 2, wy - wh / 2
        ctx.rectangle(x0 - 40, yw - 40, ww + 80, wh + 70)
        setc(ctx, '#fff3d6', 0.85)
        ctx.fill()
        ctx.rectangle(x0, yw, ww, wh)
        ctx.set_source(lin_grad(0, yw, 0, yw + wh, [(0, mix('#3a2c36', '#7a4a30', win_warm)), (1, mix('#57414a', '#c98a48', win_warm))]))
        ctx.fill()
        for side in (-1, 1):
            cx0 = wx + side * ww / 2
            ctx.move_to(cx0, yw)
            ctx.line_to(cx0 - side * 120, yw)
            ctx.curve_to(cx0 - side * 110, yw + wh * 0.4, cx0 - side * 40, yw + wh * 0.6, cx0 - side * 34, yw + wh)
            ctx.line_to(cx0, yw + wh)
            ctx.close_path()
            setc(ctx, '#c9486a')
            ctx.fill_preserve()
            setc(ctx, (0.3, 0.1, 0.15))
            ctx.set_line_width(3)
            ctx.stroke()
            for q in (30, 62, 92):
                ctx.move_to(cx0 - side * q, yw + 6)
                ctx.curve_to(cx0 - side * q * 0.9, yw + wh * 0.4, cx0 - side * q * 0.45, yw + wh * 0.6, cx0 - side * q * 0.3, yw + wh - 6)
                setc(ctx, (0.45, 0.12, 0.22, 0.5))
                ctx.set_line_width(3)
                ctx.stroke()
        for side in (-1, 1):
            sx = wx + side * (ww / 2 + 12)
            poly(ctx, [(sx, yw - 4), (sx + side * 120, yw + 22), (sx + side * 120, yw + wh - 22), (sx, yw + wh + 4)])
            fill_stroke(ctx, '#3f8a7c', 4)
            for q in range(1, 9):
                yy = yw + q * wh / 9
                ctx.move_to(sx + side * 10, yy)
                ctx.line_to(sx + side * 110, yy + (10 if q < 5 else -10) * (abs(q - 4.5) / 4.5))
                setc(ctx, (0.1, 0.25, 0.22, 0.6))
                ctx.set_line_width(3)
                ctx.stroke()
    if ledge is not None:
        ctx.rectangle(-500, ledge + 30, 2100, 60)
        ctx.set_source(lin_grad(0, ledge + 30, 0, ledge + 90, [(0, (0.15, 0.08, 0.04, 0.35)), (1, (0.15, 0.08, 0.04, 0))]))
        ctx.fill()
        ctx.rectangle(-500, ledge, 2100, 32)
        fill_stroke(ctx, '#cdbfa8', 4)
        ctx.rectangle(-500, ledge - 12, 2100, 14)
        fill_stroke(ctx, '#ece2cf', 3)
        for q in range(-3, 14):
            ctx.move_to(q * 150 + 30, ledge + 2)
            ctx.line_to(q * 150 + 30, ledge + 30)
            setc(ctx, (0.3, 0.25, 0.2, 0.35))
            ctx.set_line_width(2)
            ctx.stroke()
    _ground(ctx, t)
    if lamp:
        lx, ly = lamp
        ctx.set_source(rad_grad(lx, ly, 6, 520, [(0, (1, 0.9, 0.6, 0.75)), (0.2, (1, 0.8, 0.45, 0.3)), (1, (1, 0.7, 0.4, 0))]))
        ctx.paint()


# ================================================================== set: behind the bakery (night)
def bakery(ctx, t, tod='night', heap=1.0):
    sky(ctx, t, 'night')
    top = 470
    ctx.rectangle(-500, top, 2100, 1560 - top)
    ctx.set_source(lin_grad(0, top, 0, 1560, [(0, '#a8644a'), (1, '#7a4636')]))
    ctx.fill()
    rnd = random.Random(11)
    for row in range(25):
        yy = top + row * 46
        for cx in range(-6, 18):
            xx = cx * 104 + (52 if row % 2 else 0)
            ctx.rectangle(xx + 3, yy + 3, 98, 40)
            setc(ctx, mix('#b87458', '#8a4e3c', rnd.random()), 0.7)
            ctx.fill()
    ctx.rectangle(-500, top - 26, 2100, 40)
    fill_stroke(ctx, '#cbb9a2', 4)
    ctx.set_source(rad_grad(820, 1150, 40, 520, [(0, (0.08, 0.07, 0.07, 0.75)), (1, (0.08, 0.07, 0.07, 0))]))
    ctx.paint()
    ctx.rectangle(782, 250, 84, 960)
    ctx.set_source(lin_grad(782, 0, 866, 0, [(0, '#3d4046'), (0.35, '#8b9097'), (1, '#2c2e33')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    for yy in (420, 700, 980):
        ctx.rectangle(774, yy, 100, 20)
        fill_stroke(ctx, '#4a4d54', 3)
    poly(ctx, [(760, 250), (888, 250), (866, 214), (782, 214)])
    fill_stroke(ctx, '#3a3c42', 4)
    for k in range(7):
        ph = (t * 0.22 + k / 7) % 1.0
        setc(ctx, (0.75, 0.75, 0.8, 0.30 * (1 - ph)))
        r = 34 + ph * 90
        ellipse(ctx, 824 + math.sin(ph * 5 + k) * 40 - ph * 120, 200 - ph * 420, r, r * 0.8)
        ctx.fill()
    ctx.rectangle(700, 1200, 250, 200)
    fill_stroke(ctx, '#2a2a2e', 5)
    fl = 0.8 + 0.2 * math.sin(t * 9) * math.sin(t * 5.3)
    for q in range(5):
        ctx.rectangle(722 + q * 44, 1230, 26, 140)
        setc(ctx, (1.0, 0.72 + 0.1 * fl, 0.25, 1))
        ctx.fill()
    ctx.set_source(rad_grad(825, 1300, 20, 420, [(0, (1, 0.7, 0.3, 0.5 * fl)), (1, (1, 0.5, 0.2, 0))]))
    ctx.paint()
    _ground(ctx, t, seed=12)
    ctx.move_to(170, 1640)
    ctx.curve_to(260, 1500, 420, 1440, 560, 1500)
    ctx.curve_to(690, 1470, 800, 1540, 860, 1640)
    ctx.close_path()
    fill_stroke(ctx, '#252322', 5, (0.05, 0.05, 0.05))
    for _ in range(36):
        setc(ctx, mix('#3d3a38', '#151413', rnd.random()), 0.8)
        px = rnd.uniform(240, 800)
        ellipse(ctx, px, rnd.uniform(1530, 1640), rnd.uniform(8, 26), rnd.uniform(5, 12))
        ctx.fill()
    for _ in range(30):
        setc(ctx, (0.1, 0.1, 0.1, 0.6))
        ellipse(ctx, rnd.uniform(60, 1000), rnd.uniform(1640, 1780), rnd.uniform(5, 16), rnd.uniform(3, 7))
        ctx.fill()


# ================================================================== birds
BIRD_LINE = (0.33, 0.28, 0.26)


def _wing(ctx, f, length, fill, rootw=42):
    tipy = -length * f
    ctx.move_to(rootw, -6)
    ctx.curve_to(rootw * 0.6, tipy * 0.55, 10, tipy * 0.9, -18, tipy)
    ctx.curve_to(-52, tipy * 0.8, -rootw * 1.4, tipy * 0.35, -rootw, 2)
    ctx.close_path()
    fill_stroke(ctx, fill, 4, BIRD_LINE)


def egret_fly(ctx, x, y, s=1.0, t=0.0, rate=4.6):
    f = math.sin(t * rate)
    ctx.save()
    ctx.translate(x, y - f * 9 * s)
    ctx.scale(s, s)
    ctx.rotate(-0.10)
    ctx.save()
    ctx.translate(8, -14)
    _wing(ctx, math.sin(t * rate - 0.5) * 0.9, 150, '#dedbd2')
    ctx.restore()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for dy_ in (4, 13):
        ctx.move_to(-66, dy_)
        ctx.line_to(-238, dy_ + 16)
        setc(ctx, '#2c2a2a')
        ctx.set_line_width(6)
        ctx.stroke()
        ctx.move_to(-238, dy_ + 16)
        ctx.line_to(-262, dy_ + 22)
        setc(ctx, '#d8b030')
        ctx.set_line_width(7)
        ctx.stroke()
    shapes = [(0, 0, 88, 33), (76, -8, 30, 24), (112, -22, 22, 16)]
    poly(ctx, [(-70, -12), (-112, 2), (-70, 18)])
    fill_stroke(ctx, '#f4f1e8', 4, BIRD_LINE)
    for ex, ey, rx, ry in shapes:
        ellipse(ctx, ex, ey, rx, ry)
        setc(ctx, BIRD_LINE)
        ctx.set_line_width(8)
        ctx.stroke()
    for ex, ey, rx, ry in shapes:
        ellipse(ctx, ex, ey, rx, ry)
        setc(ctx, '#fdfcf6')
        ctx.fill()
    poly(ctx, [(128, -29), (204, -19), (128, -13)])
    fill_stroke(ctx, '#f2c230', 3, BIRD_LINE)
    setc(ctx, '#1c1a1a')
    ellipse(ctx, 118, -25, 3.6, 3.6)
    ctx.fill()
    ctx.translate(4, -16)
    _wing(ctx, f, 172, '#fdfcf6')
    ctx.restore()


def duck_fly(ctx, x, y, s=1.0, t=0.0, rate=15.0):
    f = math.sin(t * rate)
    ctx.save()
    ctx.translate(x, y - f * 5 * s + math.sin(t * 2.1) * 8 * s)
    ctx.scale(s, s)
    ctx.rotate(-0.08)
    ctx.save()
    ctx.translate(4, -18)
    _wing(ctx, math.sin(t * rate - 0.6) * 0.9, 92, '#6f4a26', 36)
    ctx.restore()
    for dx_ in (-46, -30):
        ctx.move_to(dx_, 30)
        ctx.line_to(dx_ - 16, 46)
        setc(ctx, '#f29a2a')
        ctx.set_line_width(8)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        poly(ctx, [(dx_ - 16, 42), (dx_ - 38, 52), (dx_ - 14, 54)])
        fill_stroke(ctx, '#f29a2a', 2, BIRD_LINE)
    poly(ctx, [(-64, -14), (-106, -24), (-70, 14)])
    fill_stroke(ctx, '#6f4a26', 4, BIRD_LINE)
    ellipse(ctx, 0, 0, 78, 44)
    fill_stroke(ctx, '#a8743e', 4, BIRD_LINE)
    ctx.save()
    ellipse(ctx, 0, 0, 78, 44)
    ctx.clip()
    setc(ctx, '#dcc090')
    ellipse(ctx, 10, 30, 70, 26)
    ctx.fill()
    ctx.restore()
    ctx.move_to(56, -10)
    ctx.line_to(104, -24)
    setc(ctx, BIRD_LINE)
    ctx.set_line_width(40)
    ctx.stroke()
    ctx.move_to(56, -10)
    ctx.line_to(104, -24)
    setc(ctx, '#6b4424')
    ctx.set_line_width(32)
    ctx.stroke()
    ctx.move_to(70, -30)
    ctx.line_to(80, 2)
    setc(ctx, '#f6efe0')
    ctx.set_line_width(7)
    ctx.stroke()
    ellipse(ctx, 108, -25, 25, 23)
    fill_stroke(ctx, '#6b4424', 4, BIRD_LINE)
    ctx.move_to(128, -32)
    ctx.curve_to(150, -34, 172, -26, 172, -20)
    ctx.curve_to(170, -14, 148, -12, 128, -15)
    ctx.close_path()
    fill_stroke(ctx, '#f2a030', 3, BIRD_LINE)
    setc(ctx, '#ffffff')
    ellipse(ctx, 114, -31, 7, 7)
    ctx.fill()
    setc(ctx, '#1c1a1a')
    ellipse(ctx, 116, -31, 3.6, 3.6)
    ctx.fill()
    ctx.translate(2, -20)
    _wing(ctx, f, 100, '#8a5c30', 36)
    ctx.restore()


def _sweat(ctx, x, y, t, k):
    for j in range(3):
        ph = (t * 1.3 + j / 3) % 1.0
        dx_, dy_ = -30 - j * 16 - ph * 26, -20 + j * 12 + ph * 50
        setc(ctx, (0.55, 0.8, 0.95, 0.9 * k * (1 - ph)))
        ctx.move_to(x + dx_, y + dy_ - 12)
        ctx.curve_to(x + dx_ + 9, y + dy_, x + dx_ + 7, y + dy_ + 9, x + dx_, y + dy_ + 9)
        ctx.curve_to(x + dx_ - 7, y + dy_ + 9, x + dx_ - 9, y + dy_, x + dx_, y + dy_ - 12)
        ctx.fill()


def duck_stand(ctx, x, gy, s=1.0, t=0.0, leg=38, worry=0.0, wob=0.0, happy=0.0):
    ctx.save()
    ctx.translate(x, gy)
    ctx.scale(s, s)
    for k in (-1, 1):
        fx = k * 20
        poly(ctx, [(fx - 8, -8), (fx + 30, -2), (fx + 26, 6), (fx - 12, 6)])
        fill_stroke(ctx, '#f29a2a', 3, BIRD_LINE)
    ctx.rotate(math.sin(t * 6.5) * wob * 0.085)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1):
        ctx.move_to(k * 20, -6)
        ctx.curve_to(k * 20 + math.sin(t * 9 + k) * wob * 22, -leg * 0.35, k * 16 - math.sin(t * 9 + k) * wob * 22,
                     -leg * 0.7, k * 16, -leg - 8)
        setc(ctx, BIRD_LINE)
        ctx.set_line_width(15)
        ctx.stroke_preserve()
        setc(ctx, '#f29a2a')
        ctx.set_line_width(9)
        ctx.stroke()
    by = -leg - 44 - happy * abs(math.sin(t * 5)) * 8
    poly(ctx, [(-60, by - 10), (-102, by - 40), (-66, by + 14)])
    fill_stroke(ctx, '#6f4a26', 4, BIRD_LINE)
    ellipse(ctx, 0, by, 78, 50)
    fill_stroke(ctx, '#a8743e', 4, BIRD_LINE)
    ctx.save()
    ellipse(ctx, 0, by, 78, 50)
    ctx.clip()
    setc(ctx, '#dcc090')
    ellipse(ctx, 14, by + 30, 64, 30)
    ctx.fill()
    ctx.restore()
    ellipse(ctx, -12, by - 4, 46, 27)
    fill_stroke(ctx, '#7d5228', 3, BIRD_LINE)
    for q in range(3):
        ctx.move_to(-44 + q * 18, by + 4)
        ctx.curve_to(-36 + q * 18, by + 14, -24 + q * 18, by + 14, -18 + q * 18, by + 4)
        setc(ctx, (0.3, 0.18, 0.08, 0.7))
        ctx.set_line_width(2.5)
        ctx.stroke()
    hx, hy = 62, by - 78
    for col, w in ((BIRD_LINE, 40), ('#6b4424', 32)):
        ctx.move_to(46, by - 22)
        ctx.line_to(hx - 2, hy + 6)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    ctx.move_to(32, by - 36)
    ctx.line_to(66, by - 30)
    setc(ctx, '#f6efe0')
    ctx.set_line_width(7)
    ctx.stroke()
    ellipse(ctx, hx, hy, 30, 28)
    fill_stroke(ctx, '#6b4424', 4, BIRD_LINE)
    ctx.move_to(hx + 24, hy - 8)
    ctx.curve_to(hx + 50, hy - 10, hx + 72, hy - 2, hx + 72, hy + 5)
    ctx.curve_to(hx + 70, hy + 12, hx + 46, hy + 14, hx + 24, hy + 10)
    ctx.close_path()
    fill_stroke(ctx, '#f2a030', 3, BIRD_LINE)
    if happy > 0.3 and worry < 0.3:
        ctx.move_to(hx + 30, hy + 9)
        ctx.curve_to(hx + 44, hy + 16, hx + 58, hy + 14, hx + 66, hy + 8)
        setc(ctx, BIRD_LINE)
        ctx.set_line_width(2.5)
        ctx.stroke()
    setc(ctx, '#ffffff')
    ellipse(ctx, hx + 8, hy - 8, 10, 10 + worry * 3)
    ctx.fill_preserve()
    setc(ctx, BIRD_LINE)
    ctx.set_line_width(2)
    ctx.stroke()
    setc(ctx, '#1c1a1a')
    pr = 5.5 - worry * 2.2
    ellipse(ctx, hx + 10, hy - 8 + worry * 3, pr, pr)
    ctx.fill()
    if worry > 0.15:
        ctx.move_to(hx - 4, hy - 30 + worry * 6)
        ctx.line_to(hx + 20, hy - 22 - worry * 6)
        setc(ctx, BIRD_LINE)
        ctx.set_line_width(4)
        ctx.stroke()
        _sweat(ctx, hx - 20, hy - 10, t, worry)
    ctx.restore()


def egret_stand(ctx, x, gy, s=1.0, t=0.0, leg=300, worry=0.0, wob=0.0, happy=0.0):
    ctx.save()
    ctx.translate(x, gy)
    ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for k in (-1, 1):
        fx = k * 16
        for a in (-0.5, 0.1, 0.6):
            ctx.move_to(fx, -3)
            ctx.line_to(fx + math.cos(a) * 30, -3 + math.sin(a) * 9 + 3)
        setc(ctx, '#d8b030')
        ctx.set_line_width(6)
        ctx.stroke()
        ctx.move_to(fx, -4)
        ctx.line_to(fx - 14 * min(1, leg / 200), -leg * 0.5)
        ctx.line_to(k * 12, -leg - 6)
        setc(ctx, '#2c2a2a')
        ctx.set_line_width(8)
        ctx.stroke()
    droop = worry * 70
    by = -leg - 40 - happy * abs(math.sin(t * 4)) * 6
    ctx.save()
    ctx.translate(0, by)
    ctx.rotate(-0.22)
    poly(ctx, [(-58, -6), (-124, 26), (-60, 26)])
    fill_stroke(ctx, '#f1eee4', 4, BIRD_LINE)
    ellipse(ctx, 0, 0, 82, 46)
    fill_stroke(ctx, '#fdfcf6', 4, BIRD_LINE)
    for q in range(3):
        ctx.move_to(-56 + q * 14, -6 + q * 10)
        ctx.curve_to(-20, 6 + q * 9, 20, 10 + q * 7, 48, -2 + q * 8)
        setc(ctx, (0.6, 0.58, 0.54, 0.6))
        ctx.set_line_width(2.5)
        ctx.stroke()
    ctx.restore()
    hx, hy = 78 + worry * 16, by - 228 + droop
    for col, w in ((BIRD_LINE, 30), ('#fdfcf6', 22)):
        ctx.move_to(48, by - 22)
        ctx.curve_to(104, by - 76, 12, by - 150 + droop * 0.5, hx - 8, hy + 8)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    for q in (0, 1):
        ctx.move_to(hx - 14, hy - 6)
        ctx.curve_to(hx - 50, hy - 6 + q * 12, hx - 76, hy + 12 + q * 14, hx - 86, hy + 34 + q * 14)
        setc(ctx, BIRD_LINE)
        ctx.set_line_width(3)
        ctx.stroke()
    poly(ctx, [(hx + 16, hy - 9 + worry * 6), (hx + 104, hy + 4 + worry * 22), (hx + 16, hy + 9 + worry * 6)])
    fill_stroke(ctx, '#f2c230', 3, BIRD_LINE)
    ellipse(ctx, hx, hy, 26, 20)
    fill_stroke(ctx, '#fdfcf6', 4, BIRD_LINE)
    setc(ctx, '#1c1a1a')
    ellipse(ctx, hx + 8, hy - 3 + worry * 3, 4.5, 4.5 - worry * 1.5)
    ctx.fill()
    if worry > 0.15:
        ctx.move_to(hx - 6, hy - 16 - worry * 5)
        ctx.line_to(hx + 16, hy - 12 + worry * 5)
        setc(ctx, BIRD_LINE)
        ctx.set_line_width(3.5)
        ctx.stroke()
        _sweat(ctx, hx - 16, hy, t, worry)
    ctx.restore()


# ================================================================== set: sky with the two birds
def birdsky(ctx, t, tod='morning', warm=0.0, birds=1.0, egret=(400, 800), duck=(700, 1030), es=1.0, ds=0.92):
    ctx.rectangle(-500, -900, 2100, 3800)
    top = mix('#5f9fd8', '#6a4a80', warm)
    mid = mix('#bfe0f2', '#f09a70', warm)
    low = mix('#ffe9c4', '#ffc070', warm)
    ctx.set_source(lin_grad(0, -300, 0, 1900, [(0, top), (0.55, mid), (0.85, low), (1, '#fff1d2')]))
    ctx.fill()
    ctx.set_source(rad_grad(540, 1820, 20, 900, [(0, (1, 0.97, 0.82, 0.95)), (0.35, (1, 0.85, 0.55, 0.45)), (1, (1, 0.7, 0.4, 0))]))
    ctx.paint()
    rnd = random.Random(8)
    for k in range(11):
        sp = rnd.uniform(26, 60)
        cx = (rnd.uniform(0, 1900) - t * sp) % 1900 - 400
        cy = rnd.uniform(-150, 1500)
        sc = rnd.uniform(0.7, 1.5)
        for j in range(6):
            setc(ctx, mix('#ffffff', '#ffd9b8', rnd.random() * (0.4 + 0.6 * warm)), 0.5)
            ellipse(ctx, cx + (j * 52 - 130) * sc, cy + rnd.uniform(-14, 14) * sc, rnd.uniform(60, 110) * sc, rnd.uniform(20, 34) * sc)
            ctx.fill()
    rnd = random.Random(5)
    xx = -500
    while xx < 1600:
        w_ = rnd.uniform(90, 220)
        h_ = rnd.uniform(60, 240)
        ctx.rectangle(xx, 1920 - h_, w_, h_ + 600)
        setc(ctx, mix(mix('#c58a6a', '#6a8f98', rnd.random()), '#5a3a50', warm * 0.5), 0.92)
        ctx.fill()
        if rnd.random() < 0.4:
            ctx.rectangle(xx + w_ * 0.3, 1920 - h_ - 34, 46, 34)
            setc(ctx, '#3d3540', 0.9)
            ctx.fill()
        xx += w_ + rnd.uniform(-10, 14)
    if birds > 0.5:
        duck_fly(ctx, duck[0], duck[1], ds, t)
        egret_fly(ctx, egret[0], egret[1], es, t)


# ================================================================== set: the daydream on parchment
GY = 1420


def imagine(ctx, t, tod='morning', duck=None, egret=None, duck_leg=38, egret_leg=300, dw=0.0, ew=0.0, dwob=0.0,
            ewob=0.0, stick=0.0, happy=0.0, bs=1.3):
    """duck / egret = x position or None."""
    ctx.rectangle(-500, -900, 2100, 3800)
    ctx.set_source(rad_grad(540, 1000, 80, 1300, [(0, '#fff8e2'), (0.55, '#f6e2b4'), (1, '#d2a868')]))
    ctx.fill()
    rnd = random.Random(14)
    for _ in range(40):
        setc(ctx, (0.6, 0.42, 0.2, 0.05))
        ellipse(ctx, rnd.uniform(-100, 1180), rnd.uniform(0, 1920), rnd.uniform(30, 160), rnd.uniform(10, 50))
        ctx.fill()
    setc(ctx, (0.95, 0.55, 0.3, 0.35))
    ellipse(ctx, 800, 700, 90, 90)
    ctx.fill()
    for (hy_, a, ph) in ((1180, 0.22, 0.0), (1260, 0.3, 1.7)):
        ctx.move_to(-500, 1500)
        for q in range(0, 43):
            xq = -500 + q * 50
            ctx.line_to(xq, hy_ + math.sin(q * 0.31 + ph) * 46 + math.sin(q * 0.83 + ph) * 16)
        ctx.line_to(1600, 1500)
        ctx.close_path()
        setc(ctx, (0.45, 0.55, 0.45, a))
        ctx.fill()
    ctx.rectangle(-500, GY - 30, 2100, 130)
    setc(ctx, '#cdb47a')
    ctx.fill()
    ctx.rectangle(-500, GY + 70, 2100, 1400)
    ctx.set_source(lin_grad(0, GY + 70, 0, GY + 520, [(0, '#a9d6dc'), (1, '#7fb6c8')]))
    ctx.fill()
    for q in range(16):
        yy = GY + 100 + q * 30
        off = math.sin(t * 0.9 + q) * 30
        for xq in range(-2, 9):
            x0 = xq * 190 + off + (q % 2) * 90
            ctx.move_to(x0, yy)
            ctx.curve_to(x0 + 30, yy - 7, x0 + 60, yy + 7, x0 + 90, yy)
        setc(ctx, (1, 1, 1, 0.38))
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.move_to(-500, GY + 70)
    ctx.line_to(1600, GY + 70)
    setc(ctx, (0.4, 0.3, 0.15, 0.5))
    ctx.set_line_width(4)
    ctx.stroke()
    for rx_ in (60, 110, 165, 930, 985, 1040):
        sw = math.sin(t * 1.1 + rx_) * 0.05
        hgt = 300 + (rx_ * 7) % 140
        ctx.move_to(rx_, GY + 40)
        ctx.curve_to(rx_ + 6, GY - hgt * 0.4, rx_ + sw * 300, GY - hgt * 0.8, rx_ + sw * 600, GY - hgt)
        setc(ctx, '#5f8a3e')
        ctx.set_line_width(7)
        ctx.stroke()
        ellipse(ctx, rx_ + sw * 600, GY - hgt - 26, 10, 34)
        fill_stroke(ctx, '#7a4a26', 2.5, BIRD_LINE)
    for bx in ([duck] if duck is not None else []) + ([egret] if egret is not None else []):
        setc(ctx, (0.3, 0.2, 0.1, 0.22))
        ellipse(ctx, bx, GY + 4, 110, 16)
        ctx.fill()
    if stick > 0.02 and duck is not None and egret is not None:
        mx = (duck + egret) / 2
        hgt = (egret_leg + 40 + 250) * bs * stick
        ctx.rectangle(mx - 13, GY - hgt, 26, hgt)
        fill_stroke(ctx, '#b07a3c', 4, BIRD_LINE)
        q = 0
        while q * 46 < hgt - 10:
            ctx.move_to(mx - 13, GY - q * 46)
            ctx.line_to(mx + (5 if q % 2 else 13), GY - q * 46)
            q += 1
        setc(ctx, BIRD_LINE)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.set_dash([18, 14])
        ctx.move_to(duck - 150, GY - hgt + 20)
        ctx.line_to(egret + 150, GY - hgt + 20)
        setc(ctx, (0.75, 0.2, 0.15, 0.75 * stick))
        ctx.set_line_width(5)
        ctx.stroke()
        ctx.set_dash([])
    if duck is not None:
        duck_stand(ctx, duck, GY, bs, t, leg=duck_leg, worry=dw, wob=dwob, happy=happy)
    if egret is not None:
        egret_stand(ctx, egret, GY, bs, t, leg=egret_leg, worry=ew, wob=ewob, happy=happy)


# ================================================================== set: under the tap
TAPX = 540


def tapset(ctx, t, tod='morning', flow=1.0, hit_y=1180, pool=0.0, dirty=0.0):
    wallset(ctx, t, tod, col=('#9ed0c4', '#5e9c98'), seed=6)
    poly(ctx, [(120, 1530), (960, 1530), (1040, 1650), (40, 1650)])
    fill_stroke(ctx, '#c7bdae', 5)
    ctx.rectangle(40, 1650, 1000, 36)
    fill_stroke(ctx, '#a39989', 4)
    if pool > 0.02:
        ellipse(ctx, TAPX, 1592, 330 * pool, 44 * pool)
        setc(ctx, mix('#9fd4e6', '#5a5a5e', dirty), 0.7)
        ctx.fill()
    ctx.rectangle(TAPX - 16, -700, 32, 1250)
    ctx.set_source(lin_grad(TAPX - 16, 0, TAPX + 16, 0, [(0, '#8a6a2a'), (0.4, '#f0d078'), (1, '#7a5a20')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    for yy in (120, 360):
        ctx.rectangle(TAPX - 30, yy, 60, 22)
        fill_stroke(ctx, '#7d8590', 3)
    ctx.rectangle(TAPX - 30, 540, 60, 70)
    fill_stroke(ctx, '#d9b455', 4)
    ctx.rectangle(TAPX - 70, 500, 140, 22)
    fill_stroke(ctx, '#c44a3a', 4)
    ctx.rectangle(TAPX - 10, 520, 20, 24)
    fill_stroke(ctx, '#d9b455', 3)
    poly(ctx, [(TAPX - 22, 610), (TAPX + 22, 610), (TAPX + 15, 650), (TAPX - 15, 650)])
    fill_stroke(ctx, '#c9a44a', 4)
    if flow > 0.02:
        w_ = 15 * flow
        ctx.rectangle(TAPX - w_, 650, w_ * 2, hit_y - 650)
        ctx.set_source(lin_grad(TAPX - w_, 0, TAPX + w_, 0, [(0, (0.6, 0.85, 0.95, 0.85)), (0.5, (0.92, 0.98, 1, 0.95)), (1, (0.55, 0.8, 0.92, 0.85))]))
        ctx.fill()
        for q in range(7):
            yy = 650 + ((t * 900 + q * 90) % (hit_y - 650))
            ctx.move_to(TAPX - w_ * 0.4 + (q % 3) * 5, yy)
            ctx.line_to(TAPX - w_ * 0.4 + (q % 3) * 5, min(yy + 40, hit_y))
            setc(ctx, (1, 1, 1, 0.8))
            ctx.set_line_width(3)
            ctx.stroke()


def wash_spray(ctx, x, y, s=1.0, t=0.0, on=1.0, dirty=0.0):
    """Water bouncing off Tiger's head and running off."""
    if on <= 0.02:
        return
    rnd = random.Random(3)
    for k in range(22):
        ph = (t * rnd.uniform(1.1, 1.8) + rnd.random()) % 1.0
        a = rnd.uniform(-math.pi * 0.95, -math.pi * 0.05)
        v = rnd.uniform(160, 330) * s
        px = x + math.cos(a) * v * ph
        py = y + math.sin(a) * v * ph * 0.8 + 620 * s * ph * ph
        c = mix('#d6f0fa', '#55555a', dirty * rnd.uniform(0.4, 1.0))
        setc(ctx, c, 0.9 * on * (1 - ph * 0.6))
        ellipse(ctx, px, py, 7 * s, 10 * s)
        ctx.fill()
    for k in (-1, 1):
        for j in range(3):
            ph = (t * 0.9 + j / 3 + k * 0.2) % 1.0
            setc(ctx, mix('#bfe6f5', '#4a4a50', dirty), 0.8 * on)
            ellipse(ctx, x + k * (120 + j * 22) * s, y + 60 * s + ph * 330 * s, 6 * s, 14 * s)
            ctx.fill()


PROPS.update(wash_spray=wash_spray)


# ================================================================== set: the steel bowl from above
def bowltop(ctx, t, tod='morning', show=1.0, smile=0.8, eye=1.0, look=(0, 0), glint=1.0):
    ctx.rectangle(-500, -900, 2100, 3800)
    ctx.set_source(rad_grad(540, 1000, 100, 1400, [(0, '#cfc5b5'), (1, '#8f8476')]))
    ctx.fill()
    rnd = random.Random(21)
    for _ in range(60):
        setc(ctx, mix('#e0d7c8', '#7c7265', rnd.random()), 0.3)
        ellipse(ctx, rnd.uniform(-200, 1280), rnd.uniform(-100, 2000), rnd.uniform(20, 90), rnd.uniform(10, 40))
        ctx.fill()
    for _ in range(9):
        setc(ctx, (0.45, 0.62, 0.7, 0.25))
        ellipse(ctx, rnd.uniform(0, 1080), rnd.uniform(200, 1800), rnd.uniform(40, 120), rnd.uniform(20, 60))
        ctx.fill()
    cx, cy, R = 540, 1010, 440
    setc(ctx, (0, 0, 0, 0.3))
    ellipse(ctx, cx + 26, cy + 34, R + 6, R + 6)
    ctx.fill()
    ellipse(ctx, cx, cy, R, R)
    ctx.set_source(lin_grad(cx - R, cy - R, cx + R, cy + R, [(0, '#f6f8fa'), (0.25, '#9aa2aa'), (0.5, '#eef1f4'), (0.75, '#8a929a'), (1, '#dfe4e8')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()
    r2 = R - 52
    ellipse(ctx, cx, cy, r2, r2)
    ctx.set_source(rad_grad(cx - 60, cy - 90, 40, r2 * 1.1, [(0, '#e4f6fb'), (0.6, '#a6d8e8'), (1, '#6aaac4')]))
    ctx.fill_preserve()
    setc(ctx, (0.25, 0.3, 0.35))
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.save()
    ellipse(ctx, cx, cy, r2 - 3, r2 - 3)
    ctx.clip()
    if show > 0.02:
        ctx.push_group()
        wob = math.sin(t * 1.7) * 5
        ellipse(ctx, cx + wob, cy + 420, 300, 200)
        fill_stroke(ctx, TIGER['body'], 8, TIGER['line'])
        setc(ctx, TIGER['stripe'])
        ctx.set_line_width(20)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in (-2, -1, 1, 2):
            ctx.move_to(cx + wob + k * 95, cy + 250 + abs(k) * 16)
            ctx.line_to(cx + wob + k * 82, cy + 330 + abs(k) * 10)
            ctx.stroke()
        draw_head(ctx, TIGER, cx + wob, cy + 40 + math.sin(t * 2.3) * 4, 2.75, eye * (0.1 if (t % 3.9) < 0.12 else 1.0),
                  look, EP.mouth('tiger', t), smile=smile)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(0.9 * show)
    setc(ctx, (0.72, 0.9, 0.97, 0.13))
    ctx.paint()
    for k in range(3):
        ph = (t * 0.35 + k / 3) % 1.0
        ellipse(ctx, cx - 40, cy - 30, 60 + ph * 330, 52 + ph * 300)
        setc(ctx, (1, 1, 1, 0.42 * (1 - ph)))
        ctx.set_line_width(5)
        ctx.stroke()
    poly(ctx, [(cx - 420, cy + 60), (cx - 340, cy + 60), (cx - 40, cy - 400), (cx - 120, cy - 400)])
    setc(ctx, (1, 1, 1, 0.10))
    ctx.fill()
    ctx.restore()
    if glint > 0.02:
        sparkles(ctx, cx, cy, 1.0, t, on=glint, n=9, spread=430, seed=5, col=(1, 1, 1))


SETS = dict(wall=wallset, bakery=bakery, birdsky=birdsky, imagine=imagine, tap=tapset, bowl=bowltop)
_orig_draw_set = _eng.draw_set


def _draw_set(ctx, ep, s, tl, tg):
    if s.set not in SETS:
        return _orig_draw_set(ctx, ep, s, tl, tg)
    kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
    back, front = kw.pop('props_back', ()), kw.pop('props_front', ())
    kw.pop('dim', None)
    SETS[s.set](ctx, tg, **kw)
    draw_props(ctx, back, tl, tg, s.dur)
    for a in s.actors:
        a.draw(ctx, tl, tg, s.dur, ep)
    draw_props(ctx, front, tl, tg, s.dur)


_eng.draw_set = _draw_set

# ================================================================== sounds
_orig_sfx = _score.Mix.sfx_at


def _sfx_at(self, t, name):
    SR, lp, adsr = _score.SR, _score.lp, _score.adsr
    r = self.rng
    if name == 'sneeze':
        m = int(0.32 * SR); tm = np.arange(m) / SR
        self.add(self.sfx, t - 0.34, lp(r.standard_normal(m), 2500) * (tm / 0.32) ** 2, 0.05)
        ph = 2 * np.pi * np.cumsum(700 + 900 * tm / 0.32) / SR
        self.add(self.sfx, t - 0.34, np.sin(ph) * (tm / 0.32) ** 2, 0.025)
        m = int(0.4 * SR); tm = np.arange(m) / SR
        s = lp(r.standard_normal(m), 5200) * np.exp(-tm * 13) * 1.5
        ph = 2 * np.pi * np.cumsum(1500 * np.exp(-tm * 7) + 500) / SR
        s += np.sin(ph) * np.exp(-tm * 10) * 0.7
        self.add(self.sfx, t, s, 0.20)
    elif name == 'clang':
        for dt, g in ((0.0, 1.0), (0.42, 0.5), (0.72, 0.3), (0.93, 0.18)):
            m = int(1.3 * SR); tm = np.arange(m) / SR
            s = sum(np.sin(2 * np.pi * f * tm + r.random() * 6) * np.exp(-tm * dk) * a
                    for f, dk, a in ((412, 4.5, 1.0), (957, 6, 0.8), (1583, 8, 0.6), (2290, 10, 0.5), (3171, 14, 0.4), (4420, 18, 0.25)))
            s += lp(r.standard_normal(m), 6000) * np.exp(-tm * 40) * 1.5
            self.add(self.sfx, t + dt, s, 0.11 * g)
        m = int(0.6 * SR); tm = np.arange(m) / SR
        self.add(self.sfx, t + 0.05, lp(r.standard_normal(m), 2400) * np.exp(-tm * 7), 0.22)
    elif name == 'laugh':
        for k in range(7):
            m = int(0.15 * SR); tm = np.arange(m) / SR
            f = 150 * (1 - 0.035 * k) * (1 + 0.25 * np.exp(-tm * 30))
            ph = 2 * np.pi * np.cumsum(f) / SR
            s = lp(2 * ((ph / 6.283) % 1) - 1, 1100) + 0.4 * lp(r.standard_normal(m), 1800)
            self.add(self.sfx, t + k * 0.19, s * adsr(m, 0.012, 0.08, 0.5, 0.05), 0.11 * (1 - 0.06 * k))
    elif name == 'pop':
        m = int(0.1 * SR); tm = np.arange(m) / SR
        ph = 2 * np.pi * np.cumsum(520 + 5200 * tm) / SR
        self.add(self.sfx, t, np.sin(ph) * np.exp(-tm * 24), 0.09)
    elif name in ('boing', 'boing_down'):
        m = int(1.5 * SR); tm = np.arange(m) / SR
        f = (220 + 420 * tm / 1.5) if name == 'boing' else (640 - 420 * tm / 1.5)
        f = f * (1 + 0.05 * np.sin(2 * np.pi * 11 * tm))
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = (np.sin(ph) + 0.3 * np.sin(2 * ph)) * adsr(m, 0.03, 0.6, 0.7, 0.3)
        self.add(self.sfx, t, s, 0.045)
    elif name.startswith('water:'):
        dur = float(name.split(':')[1])
        m = int(dur * SR); tm = np.arange(m) / SR
        s = lp(r.standard_normal(m), 5200) - lp(r.standard_normal(m), 700) * 0.6
        env = np.clip(tm / 0.4, 0, 1) * np.clip((dur - tm) / 0.5, 0, 1)
        self.add(self.sfx, t, s * env * (0.85 + 0.15 * np.sin(2 * np.pi * 3.1 * tm)), 0.085)
        for k in range(int(dur * 5)):
            mm = int(0.1 * SR); t2 = np.arange(mm) / SR
            f0 = r.uniform(900, 2600)
            d_ = np.sin(2 * np.pi * np.cumsum(f0 * (1 + 0.8 * np.exp(-t2 * 40))) / SR) * np.exp(-t2 * 45)
            self.add(self.sfx, t + r.uniform(0, dur), d_, 0.03)
    elif name == 'sparkle':
        for k, f in enumerate((1568, 1976, 2349, 3136, 2637, 3951)):
            m = int(0.9 * SR); tm = np.arange(m) / SR
            self.add(self.sfx, t + k * 0.11, np.sin(2 * np.pi * f * tm) * np.exp(-tm * 6), 0.022)
    elif name == 'cough':
        for dt in (0.0, 0.26):
            m = int(0.16 * SR); tm = np.arange(m) / SR
            s = lp(r.standard_normal(m), 2200) * np.exp(-tm * 22) + np.sin(2 * np.pi * 620 * tm) * np.exp(-tm * 30) * 0.5
            self.add(self.sfx, t + dt, s, 0.10)
    else:
        _orig_sfx(self, t, name)


_score.Mix.sfx_at = _sfx_at

# ================================================================== staging
DRY = dict(puddle_on=False, wet=0.35)
DAWN = (1.07, 0.96, 0.9)
OCHRE = ('#e3b077', '#bd8048')
YELLOW = ('#f3d67a', '#d9a644')
BRICK = ('#a8644a', '#7a4636')
PRE, POST = 0.15, 0.25


def P(name, x, y, sc=1.0, **k):
    return (name, x, y, sc, k)


def W_SIT(**k):
    k.setdefault('look', (0.7, 0.0))
    k.setdefault('eye', 0.55)
    return Actor('whisker', 'sit', at=S['WSIT'], **k)


def T_SIT(soot=0.55, **k):
    k.setdefault('look', (-0.8, 0.0))
    return Tg('sit', soot=soot, at=S['TSIT'], **k)


TWO = (690, 1680, 1.6)

# 1 title: night in the alley, Tiger gazing at the moon
EP.shot('title', dur=6.4, tod='night', cam=move((540, 800, 1.02), (540, 960, 1.02)), music='intro', **DRY,
        actors=[Actor('whisker', 'curl', at=S['CARD']),
                Tg('sit', at=(600, 1560), look=(0.2, -0.9), tilt=0.08)])

# 2 Kaalu melts into the dark
T_N = (430, 1690)
EP.shot('kaalu', lines=['n1'], pre=0.2, post=0.3, tod='night', **DRY, music='calm',
        cam=move((640, 1400, 1.45), (500, 1400, 1.7)), sfx=[(0.4, 'footsteps')],
        actors=[Actor('whisker', 'curl', at=S['CARD']),
                Actor('kaalu', 'walk', at=(1010, 1500), to=(250, 1345), move=(0.2, 6.6), then=None, tail_up=0.5,
                      scale=ease(0.72, 0.6)),
                Tg('sit', at=T_N, look=lambda tl, d: (lerp(0.9, -0.7, clamp(tl / 6.0)), -0.5), mood='alert')])

# 3 "I wish I were black"
EP.shot('wish_black', lines=['t1'], pre=PRE, post=0.25, tod='night', **DRY,
        cam=move(frame_on(T_N, 'tiger', zoom=2.5), frame_on(T_N, 'tiger', zoom=2.8)),
        actors=[Tg('sit', at=T_N, look=lambda tl, d: (0.5, 0.9) if tl < 1.9 else (-0.2, 0.2), brows=-0.5,
                   head_dy=lambda tl, d: 8 if tl < 1.9 else 0)])

# 4 Megh on the ledge, Tiger watching from below
_m_end = lstart(0.4, ['n2', 't2'], 1)
EP.shot('megh', lines=['n2', 't2'], pre=0.4, post=0.35, set='wall', col=OCHRE, ledge=1000, fade=True, music='playful',
        cam=keycam([(0, (480, 800, 1.35)), (_m_end - 1.6, (600, 800, 1.35)), (_m_end + 0.2, (500, 1500, 1.55))]),
        actors=[Actor('megh', 'walk', at=(140, 990), to=(1120, 990), move=(0, _m_end + 2.5), then=None, scale=1.3, tail_up=1.0),
                Tg('sit', at=(440, 1760), scale=1.5, look=lambda tl, d: (lerp(-0.6, 0.9, clamp(tl / _m_end)), -0.9) if tl < _m_end + 1.6 else (0, 0.4),
                   brows=-0.4)])

# 5 Sultan, fluffy as a cloud
_s_end = lstart(PRE, ['n3a', 't3a'], 1)
WIN = (540, 860, 460, 520)
EP.shot('sultan', lines=['n3a', 't3a'], pre=PRE, post=0.3, set='wall', col=YELLOW, window=WIN, win_warm=0.5, seed=8,
        cam=keycam([(0, (540, 930, 1.3)), (_s_end - 0.5, (540, 900, 1.42)), (_s_end + 0.5, (430, 1420, 1.5))]),
        actors=[Actor('sultan', 'sit', at=(540, 1118), scale=1.38, look=(0.1, -0.2), eye=0.6, smile=0.8, tilt=0.06),
                Tg('sit', at=(330, 1770), scale=1.4, look=(0.5, -1.0), brows=-0.4)],
        props_front=[P('winfront', 540, 860)], sfx=[(0.6, 'bell')])

# 6 Bruno, big and broad
_b_end = lstart(PRE, ['n3b', 't3b'], 1)
EP.shot('bruno', lines=['n3b', 't3b'], pre=PRE, post=0.35, **DRY, cam=move((560, 1500, 1.5), (540, 1500, 1.62)),
        sfx=[(0.3, 'thud'), (1.0, 'thud'), (1.7, 'thud'), (2.4, 'thud')],
        actors=[Tg('sit', at=(600, 1600), scale=0.95, look=lambda tl, d: (lerp(0.9, -0.9, clamp(tl / 3.6)), 0.1) if tl < _b_end else (0, 0.6),
                   brows=-0.5),
                Actor('bruno', 'walk', at=(1180, 1790), to=(-260, 1790), move=(0, 4.4), then=None, swagger=1, tail_up=0.9,
                      scale=1.3)])

# 7 every cat in the alley; Tiger shrinking
_n4 = LD('n4')
EP.shot('smaller', lines=['n4'], pre=0.3, post=0.3, tod='sunset', **DRY, music='sad', fade=True,
        cam=move((540, 1330, 1.55), (540, 1250, 1.15)),
        sfx=[(0.7, 'pop'), (1.5, 'pop'), (2.3, 'pop'), (3.1, 'pop')],
        actors=[Actor('whisker', 'curl', at=S['CARD']),
                Tg('sit', at=(540, 1580), scale=ease(1.05, 0.62, 1.0, _n4 + 0.6), look=(0, 0.7), brows=-0.7,
                   head_dy=ease(0, 14, 2.0, 6.0))],
        props_front=[P('bubble', 250, 1160, 0.95, char='kaalu', pop=lambda tl, d: popk(tl, 0.7), tail=(160, 230)),
                     P('bubble', 440, 1010, 0.95, char='megh', pop=lambda tl, d: popk(tl, 1.5), tail=(60, 300)),
                     P('bubble', 650, 1010, 0.95, char='sultan', pop=lambda tl, d: popk(tl, 2.3), tail=(-60, 300), hs=0.88),
                     P('bubble', 840, 1160, 0.95, char='bruno', pop=lambda tl, d: popk(tl, 3.1), tail=(-160, 230))])

# 8 rolling in the soot behind the bakery
_n5 = LD('n5')
_r0, _r1 = 1.2, 0.45 + _n5 - 0.6


def _roll(tl, d):
    return smooth((tl - _r0) / (_r1 - _r0)) * math.pi * 6


EP.shot('soot', lines=['n5'], pre=PRE, post=1.0, set='bakery', tod='night', fade=True, music='playful',
        cam=move((540, 1250, 1.2), (520, 1420, 1.6)),
        sfx=[(_r0, 'footsteps'), (_r0 + 1.5, 'footsteps'), (_r0 + 3.0, 'footsteps'), (_r1 + 0.7, 'sparkle')],
        actors=[Tg('walk', at=(520, 1570), scale=1.35, soot=ease(0.0, 1.0, _r0 + 0.3, _r1), rot=_roll, pivot=120,
                   dx=lambda tl, d: math.sin(tl * 2.6) * 70 * smooth((tl - _r0) / 0.5) * smooth((_r1 - tl) / 0.5),
                   dy=lambda tl, d: 30 * smooth((tl - _r0) / 0.4) * smooth((_r1 - tl) / 0.4), tail_up=0.9)],
        props_front=[P('puffs', 520, 1600, 1.0, on=lambda tl, d: smooth((tl - _r0) / 0.5) * smooth((_r1 + 0.6 - tl) / 0.8))])

# 10 the sneeze and the bucket
_c0 = lstart(0.2, ['n6b'])
T1 = _c0 + LD('n6b') * 0.60                  # sneeze
T2 = _c0 + LD('n6b') + 0.15      # crash


def _bx(tl, d):
    a = tl - T2
    return 800 if a < 0 else min(800 + a * 300, 985)


def _by(tl, d):
    a = tl - T2
    if a < 0:
        return 1585
    return 1585 - abs(math.sin(min(a, 1.2) * math.pi / 0.6)) * 120 * math.exp(-a * 2.2) + (22 if a > 0.9 else a * 24)


EP.shot('crash', lines=['n6b'], pre=0.2, post=2.0, tod='night', **DRY, music='tension',
        cam=keycam([(0, (520, 1420, 1.6)), (T2, (740, 1430, 1.7)), (T2 + 1.6, (760, 1450, 1.95))], shake_at=T2),
        sfx=[(T1, 'sneeze'), (T2, 'clang'), (T2 + 0.1, 'splash'), (T2 + 0.25, 'meow')],
        props_back=[P('bucket', _bx, _by, 1.0, rot=lambda tl, d: 0 if tl < T2 else min((tl - T2) * 5.0, math.pi / 2 + 0.05))],
        actors=[Tg('walk', at=(215, 1580), to=(725, 1580), move=(0, T2), then='sit', scale=0.95, tail_up=0.25,
                   soot=lambda tl, d: 1.0 if tl < T2 else lerp(1.0, 0.55, smooth((tl - T2) / 0.5)),
                   dy=lambda tl, d: -34 * math.exp(-((tl - T1) * 5) ** 2) - (60 * math.sin(clamp((tl - T2) / 0.5) * math.pi) if tl > T2 else 0),
                   rot=lambda tl, d: 0.0 if tl < T2 else math.sin(clamp((tl - T2) / 0.5) * math.pi) * -0.5,
                   fur_spiky=1, mood='alert', brows=1.0,
                   look=lambda tl, d: (math.cos(tl * 9) * 0.8, math.sin(tl * 9) * 0.8) if tl < T2 + 1.5 else (0, 0.3))],
        props_front=[P('puffs', lerp(215, 725, T1 / T2) + 60, 1440, 0.5, col=(0.75, 0.75, 0.78), n=5, seed=9,
                       on=lambda tl, d: math.exp(-((tl - T1 - 0.15) * 4) ** 2)),
                     P('burst', 790, 1560, 1.0, age=lambda tl, d: tl - T2, n=22, seed=6),
                     P('burst', 730, 1480, 0.8, age=lambda tl, d: tl - T2 - 0.1, n=12, seed=8, col=(0.2, 0.2, 0.22))])

# 11 Bruno on the wall, laughing himself silly
EP.shot('laugh', dur=2.4, set='wall', tod='night', col=BRICK, bricks=1.0, top=1100, seed=4, music='playful',
        cam=move((540, 960, 1.25), (540, 930, 1.45)), sfx=[(0.15, 'laugh'), (1.3, 'laugh')],
        actors=[X('bruno', 'sit', at=(540, 1072), scale=1.45, eye=0.12, blink=False, smile=1.0,
                  mouth=lambda tl, d: 0.45 + 0.55 * abs(math.sin(tl * 16)),
                  dy=lambda tl, d: -abs(math.sin(tl * 16)) * 10,
                  rot=lambda tl, d: math.sin(tl * 3.1) * 0.10 + 0.34 * math.exp(-((tl - 1.7) * 3) ** 2), pivot=0)])

# 12 Tiger, sooty and miserable
EP.shot('stripy', lines=['t4'], pre=0.6, post=0.4, **DRY, tint=DAWN, fade=True, music='sad', rays=0.3,
        cam=move((S['TSIT'][0] - 90, S['TSIT'][1] - 150, 2.1), (S['TSIT'][0] - 120, S['TSIT'][1] - 150, 2.3)),
        sfx=[(0.15, 'cough')],
        actors=[W_SIT(), T_SIT(fur_spiky=1, brows=-0.7, look=lambda tl, d: (-0.6, 0.5) if tl < 5.5 else (0, 0.9),
                               dy=lambda tl, d: -10 * (math.exp(-((tl - 0.2) * 9) ** 2) + math.exp(-((tl - 0.46) * 9) ** 2)))],
        props_front=[P('puffs', S['TSIT'][0], S['TSIT'][1] - 190, 0.45, n=5, seed=3, on=lambda tl, d: math.exp(-((tl - 0.45) * 2.6) ** 2))])

# 14 the egret and the duck
_w1b = lstart(PRE, ['w1b'])
_mid = _w1b + LD('w1b') * 0.56
EP.shot('birds', lines=['w1b'], pre=PRE, post=0.5, set='birdsky', fade=True, music='wise',
        cam=keycam([(0, (540, 960, 1.0)), (_w1b + 1.0, (330, 830, 1.8)), (_mid - 0.2, (300, 830, 1.9)),
                    (_mid + 0.6, (700, 1045, 2.1)), (_mid + 2.4, (690, 1040, 2.2)), (_mid + 3.6, (560, 950, 1.25))]))

# 15 stretch the duck's legs?
_w2 = lstart(PRE, ['w2', 't5'])
_st0 = _w2 + LD('w2') * 0.62
EP.shot('stretch', lines=['w2', 't5'], pre=PRE, post=0.45, set='imagine', fade=True, music='playful',
        cam=move((540, 1060, 1.12), (540, 1000, 1.0), _st0 - 0.2, _st0 + 1.3),
        duck=540, duck_leg=ease(38, 300, _st0, _st0 + 1.5), dw=ease(0, 1, _st0 + 0.2, _st0 + 1.3),
        dwob=ease(0, 1, _st0 + 0.3, _st0 + 1.4), happy=lambda tl, d: 1.0 if tl < _st0 else 0.0,
        sfx=[(_st0, 'boing')])

# 16 cut the egret's legs short?
_w3 = lstart(PRE, ['w3', 't6'])
_cu0 = _w3 + LD('w3') * 0.55
EP.shot('shrink', lines=['w3', 't6'], pre=PRE, post=0.45, set='imagine',
        cam=move((540, 1000, 1.0), (540, 1090, 1.15), _cu0, _cu0 + 1.3),
        egret=520, egret_leg=ease(300, 46, _cu0, _cu0 + 1.3), ew=ease(0, 1, _cu0 + 0.3, _cu0 + 1.3),
        happy=lambda tl, d: 1.0 if tl < _cu0 else 0.0, sfx=[(_cu0, 'boing_down'), (_cu0 + 1.3, 'thud')])

# 17 each is exactly right; only wrong next to the other
_w4 = lstart(PRE, ['w4'])
_sk = _w4 + LD('w4') * 0.44
EP.shot('each', lines=['w4'], pre=PRE, post=0.5, set='imagine', music='wise', cam=move((540, 1010, 1.0), (540, 1000, 1.06)),
        duck=310, egret=760, stick=ease(0, 1, _sk, _sk + 1.1), dw=ease(0, 0.8, _sk + 0.5, _sk + 1.4),
        ew=ease(0, 0.45, _sk + 0.5, _sk + 1.4), happy=lambda tl, d: 1.0 if tl < _sk + 0.4 else 0.0)

# 18 someone else's stick
EP.shot('stick', lines=['w5'], pre=PRE, post=0.4, **DRY, tint=DAWN, fade=True, rays=0.3,
        cam=move((S['WSIT'][0] + 30, S['WSIT'][1] - 160, 2.4), TWO, 2.4, 5.6),
        actors=[W_SIT(smile=0.3, look=lambda tl, d: (0.7, 0.0) if tl < 3.2 else (0.8, 0.5)),
                T_SIT(fur_spiky=1, brows=-0.3, look=lambda tl, d: (-0.8, 0.0) if tl < 3.4 else (0.0, 0.9))])

# 19 Megh's secret wish
_w6 = lstart(PRE, ['w6'])
_pop = _w6 + LD('w6') * 0.5
EP.shot('megh_wish', lines=['w6'], pre=PRE, post=0.3, set='wall', col=OCHRE, ledge=1000, fade=True, music='reveal',
        cam=move((560, 1340, 1.25), (590, 1300, 1.4)), sfx=[(_pop, 'pop'), (_pop + 0.4, 'sparkle')],
        actors=[Actor('megh', 'sit', at=(430, 1720), scale=1.6, look=lambda tl, d: (0.1, 0.6) if tl < _pop - 0.5 else (0.7, -0.9),
                      brows=-0.5, smile=ease(0, 0.6, _pop, _pop + 1))],
        props_front=[P('bubble', 730, 1130, 1.25, char='tiger', pop=lambda tl, d: popk(tl, _pop), tail=(-170, 190), smile=0.8),
                     P('sparkles', 730, 1130, 1.0, on=lambda tl, d: smooth((tl - _pop - 0.3) / 0.5), spread=190, n=8)])

# 20 "Megh? Wishes she were me?"
EP.shot('me', lines=['t7'], pre=0.3, post=0.45, **DRY, tint=DAWN, fade=True, rays=0.3,
        cam=move((852, S['TSIT'][1] - 150, 2.3), (858, S['TSIT'][1] - 155, 2.5)),
        actors=[W_SIT(), T_SIT(fur_spiky=1, mood='alert', brows=-0.2, tilt=0.12, mouth=0.35)])

# 21 Kaalu, alone under the lamp
EP.shot('kaalu_wish', lines=['w7a'], pre=0.3, post=0.35, tod='night', **DRY, fade=True, music='calm',
        cam=move((760, 1380, 1.7), (790, 1400, 2.1)),
        actors=[Actor('kaalu', 'sit', at=(800, 1560), scale=0.85, look=(-0.3, 0.8), eye=0.6, brows=-0.7, head_dy=8)])

# 22 Sultan, behind the glass
EP.shot('sultan_wish', lines=['w7b'], pre=0.3, post=0.4, set='wall', col=YELLOW, window=WIN, win_warm=0.2, seed=8,
        cam=move((540, 900, 1.3), (560, 880, 1.5)),
        actors=[Actor('sultan', 'sit', at=(540, 1118), scale=1.38, look=lambda tl, d: (0.6 + 0.3 * math.sin(tl * 1.3), -0.6),
                      brows=-0.6, paw_raise=0.9, eye=0.8)],
        props_front=[P('winfront', 540, 860, glass=1.0),
                     P('butterfly', lambda tl, d: 760 + math.sin(tl * 1.3) * 90 + tl * 14, lambda tl, d: 700 + math.sin(tl * 2.1) * 50 - tl * 16, 1.5)])

# 23 every cat is comparing
EP.shot('losing', lines=['w7c'], pre=0.35, post=0.4, **DRY, tint=DAWN, fade=True, music='wise', rays=0.4,
        cam=move(TWO, (600, 1420, 1.2)),
        actors=[W_SIT(smile=0.4, eye=0.45), T_SIT(fur_spiky=1, look=lambda tl, d: (-0.8, 0) if tl < 2.6 else (0, 0.9), tilt=0.08)])

# 24 washing off the soot
_n7 = LD('n7a')
_wd = 0.3 + PRE + _n7 + 2.3
T_W = (TAPX, 1560)
EP.shot('wash', lines=['n7a'], pre=PRE, post=1.8, set='tap', fade=True, music='finale',
        cam=move((540, 1080, 1.0), (540, 1230, 1.3)),
        flow=lambda tl, d: smooth(tl / 0.4) * smooth((d - 1.5 - tl) / 0.4), pool=ease(0.2, 1.0), dirty=ease(0.9, 0.0, 1.0, 5.0),
        sfx=[(0.1, f'water:{_wd - 1.6:.1f}'), (_wd - 1.3, 'sparkle')],
        actors=[Tg('sit', at=T_W, scale=1.9, soot=ease(0.55, 0.0, 0.8, _wd - 2.2), fur_spiky=1,
                   eye=lambda tl, d: 0.08 if tl < d - 1.5 else 1.0, blink=False, smile=ease(0, 1, 2.0, 5.0),
                   dx=lambda tl, d: math.sin(tl * 31) * 3 + (math.sin(tl * 40) * 14 * math.exp(-((tl - (d - 1.2)) * 4) ** 2)))],
        props_front=[P('wash_spray', TAPX, 1190, 1.0, on=lambda tl, d: smooth(tl / 0.4) * smooth((d - 1.5 - tl) / 0.4),
                       dirty=ease(0.9, 0.0, 1.0, 5.0)),
                     P('burst', TAPX, 1300, 1.2, age=lambda tl, d: tl - (d - 1.3), n=26, seed=4, speed=520),
                     P('sparkles', TAPX, 1330, 1.0, on=lambda tl, d: smooth((tl - (d - 1.1)) / 0.4), spread=260, n=9)])

# 25 the stripes shine back from the bowl
EP.shot('bowl', lines=['n7b'], pre=0.5, post=0.4, set='bowl', fade=True, music='reveal',
        cam=move((540, 1000, 1.0), (540, 1010, 1.12)), show=ease(0, 1, 0.2, 1.4), smile=ease(0.2, 1.0, 2.0, 4.0),
        glint=ease(0, 1, 1.0, 2.5), sfx=[(0.3, 'drips'), (2.4, 'sparkle')])

# 26 the bent tail
T_END = (600, 1650)
EP.shot('tail', lines=['n8'], pre=0.3, post=0.4, **DRY, rays=0.4, music='calm',
        cam=move((T_END[0] - 150, T_END[1] - 255, 3.0), (T_END[0] - 30, T_END[1] - 190, 1.9), 1.0, 3.6),
        actors=[Actor('whisker', 'curl', at=S['CARD'], eye_open_r=0.5, smile=0.8),
                Tg('walk', at=T_END, scale=1.5, face=1, tail_up=1.0)])

# 27 "Exactly right. For a Tiger."
EP.shot('right', lines=['t8'], pre=0.3, post=0.8, **DRY, rays=0.5, music='finale',
        cam=move(frame_on(T_END, 'tiger', zoom=1.9), frame_on(T_END, 'tiger', zoom=2.3)),
        sfx=[(0.2, 'sparkle')],
        actors=[Actor('whisker', 'curl', at=S['CARD'], eye_open_r=0.5, smile=0.8),
                Tg('sit', at=T_END, scale=1.5, smile=1.0, tilt=ease(0, 0.1, 0.5, 1.5), look=(0, 0))],
        props_front=[P('sparkles', T_END[0], T_END[1] - 260, 1.0, on=ease(0, 0.8, 0.2, 1.2), spread=230, n=8)])

# 28 end card over the two birds flying into the sunrise
EP.shot('end', lines=['w8'], pre=0.9, post=3.5, set='birdsky', warm=0.55, egret=(380, 1260), duck=(700, 1420),
        es=0.8, ds=0.75, cam=move((540, 960, 1.0), (540, 940, 1.08)))
