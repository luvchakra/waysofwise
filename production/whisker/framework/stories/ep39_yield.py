"""Episode 39: Yield, and Remain Whole (yielding).
Episode-specific pieces in this file:
- set 'wall': side-on view of the one-brick back wall (sun that climbs, far roofs, gutter, dustbin and crates as
  steps, puddle). Props: washing (line that sags, Bruno tangled in the sheet), market (fish stall, heads count),
  crow39, swish, splash39, drops, qmark.
- set 'stream': a stream winding to the sea, its water parting round stones.
- SideCat + route(): side-view cat on a keyed path with hops, spins (tumbling), spiky back fur and head overrides
  (brows, look, smile) for walking cats.
- a closing 'source' card (quote + reference) after the lesson card.
"""
import math, os, random
import cairo
import whisker.art as _art
import whisker.engine as _eng
from whisker.engine import *
from whisker.art import cat_walk, TIGER, WHISKER, BRUNO, crate as _crate, dustbin as _dustbin, crow as _crow, fish_head, drum as _drum
from whisker.sets import puddle as _puddle, sky as _sky

# Count a line as over shortly after its last audible sample; pauses are then set by the shots themselves.
import soundfile as _sf, numpy as _np
from whisker import voices as _voices
_synth0 = _voices.synth


def _synth_trim(text, vkey, out_path=None):
    path, dur = _synth0(text, vkey, out_path)
    x, sr = _sf.read(path)
    x = _np.abs(x if x.ndim == 1 else x.mean(1))
    idx = _np.where(x > 0.02 * x.max())[0]
    return path, min(dur, idx[-1] / sr + 0.3)


_voices.synth = _synth_trim
_eng.EXTRA_PRE, _eng.EXTRA_GAP, _eng.EXTRA_POST = 0.2, 0.3, 0.3


EP = Episode(
    id='ep39', title='Yield, and Remain Whole',
    nugget='Stepping aside is not losing.',
    nugget_sub='It is choosing where you really want to go.',
    source='Tao Te Ching, chapter 22', tod='morning', rain=False, seed=39,
    quotes=[('Yield and remain whole. Bend and be straight.', 'Tao Te Ching, chapter 22')])

EP.lines([
    ('n1a', 'narrator', 'The top of the back wall was one brick wide.'),
    ('n1b', 'narrator', 'Just room enough for one cat.'),
    ('n2', 'narrator', 'Tiger was halfway along it, on the way to the fish market, when Bruno jumped up at the other end.'),
    ('n3', 'narrator', 'They met in the middle, nose to nose.'),
    ('b1', 'bruno', 'Move.'),
    ('t1', 'tiger', 'You move. I was here first.'),
    ('n4a', 'narrator', 'Neither moved.'),
    ('n4b', 'narrator', "Bruno's tail lashed. Tiger's fur stood up."),
    ('n5a', 'narrator', 'They stared at each other while the sun climbed,'),
    ('n5b', 'narrator', 'and the fish market opened, and the best heads went to the crows.'),
    ('n6', 'narrator', 'At last, Bruno swiped. Tiger swiped back.'),
    ('n7a', 'narrator', 'They both lost their footing, and tumbled off.'),
    ('n7b', 'narrator', "Bruno, into Amma's washing."),
    ('n7c', 'narrator', 'Tiger, into a puddle.'),
    ('n8a', 'narrator', 'Tiger limped home, dripping.'),
    ('n8b', 'narrator', 'And there was Whisker on the blue drum, finishing a fish head. A big one.'),
    ('t2', 'tiger', 'How did you get that?'),
    ('w1', 'whisker', 'I came along the wall behind you.'),
    ('w2a', 'whisker', 'I got down, walked along the gutter,'),
    ('w2b', 'whisker', 'and got back up past you both.'),
    ('w3', 'whisker', 'You were very busy.'),
    ('t3', 'tiger', 'You went around? You let him win?'),
    ('w4', 'whisker', 'Win what? The wall?'),
    ('w5a', 'whisker', 'Bruno got the washing.'),
    ('w5b', 'whisker', 'You got the puddle.'),
    ('w5c', 'whisker', 'I got breakfast.'),
    ('w6', 'whisker', 'Who won?'),
    ('w7', 'whisker', 'Next time, ask yourself where you are going.'),
    ('w8', 'whisker', 'If you are going to the market, then go to the market.'),
    ('w9', 'whisker', 'If you are going to prove you are stronger than Bruno, that is a different journey.'),
    ('w10', 'whisker', 'And it usually ends in a puddle.'),
    ('t4', 'tiger', 'But stepping aside feels like losing.'),
    ('w11', 'whisker', 'Water steps aside for every stone in the stream.'),
    ('w12', 'whisker', 'And it still reaches the sea.'),
    ('n10', 'narrator', 'The next morning, Tiger met Bruno on the wall again.'),
    ('n11a', 'narrator', 'Tiger hopped down without a word, trotted along the gutter,'),
    ('n11b', 'narrator', 'and got to the market first.'),
    ('n12', 'narrator', 'Bruno stood alone on the wall for a long time, looking confused.'),
    ('w13', 'whisker', 'Stepping aside is not losing. It is choosing where you really want to go.'),
])

# ------------------------------------------------------------------ Tiger's kinked tail (from story 15 onward)
_tail0 = _art._tail


def _tail_kink(ctx, P, pts, width, s):
    if P is not TIGER:
        return _tail0(ctx, P, pts, width, s)
    (ex, ey), (px, py) = pts[-1], pts[-2]
    dx, dy = ex - px, ey - py
    n = math.hypot(dx, dy) or 1.0
    dx, dy = dx / n, dy / n
    a = 1.35
    kx, ky = dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
    L = width * 1.25
    tip = (ex + kx * L, ey + ky * L)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(ex, ey)
    ctx.line_to(*tip)
    setc(ctx, P['line'])
    ctx.set_line_width(width * 0.86 + 8 * s)
    ctx.stroke()
    _tail0(ctx, P, pts, width, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(ex, ey)
    ctx.line_to(*tip)
    setc(ctx, P['body'])
    ctx.set_line_width(width * 0.86)
    ctx.stroke()
    if P.get('stripe'):
        ctx.move_to(ex + kx * L * 0.45, ey + ky * L * 0.45)
        ctx.line_to(ex + kx * L * 0.7, ey + ky * L * 0.7)
        setc(ctx, P['stripe'])
        ctx.set_line_width(width * 0.78)
        ctx.set_line_cap(cairo.LINE_CAP_BUTT)
        ctx.stroke()
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)


_art._tail = _tail_kink

# ------------------------------------------------------------------ head overrides for walking cats
_dh0 = _art.draw_head
_HEADX = {}


def _dh(ctx, P, hx, hy, s, eye_open=1.0, look=(0, 0), mouth=0.0, **k):
    if _HEADX:
        o = dict(_HEADX)
        look = o.pop('look', look)
        eye_open = eye_open * o.pop('eye', 1.0)
        k.update(o)
    return _dh0(ctx, P, hx, hy, s, eye_open, look, mouth, **k)


_art.draw_head = _dh


# ------------------------------------------------------------------ side-view cat on a path
def route(keys, step=0.05):
    """keys: [(fraction of shot, x, y[, 'w' walk | 'h' hop]), ...] -> state function for SideCat."""
    def fn(tl, d):
        f = tl / d
        prev = keys[0]
        if f <= prev[0]:
            nxt = next((k for k in keys[1:] if abs(k[1] - prev[1]) > 1), None)
            return dict(x=prev[1], y=prev[2], face=1 if (nxt is None or nxt[1] >= prev[1]) else -1, phase=0.0)
        face, dist = 1, 0.0
        for b in keys[1:]:
            a = prev
            dx = b[1] - a[1]
            if abs(dx) > 1:
                face = 1 if dx > 0 else -1
            kind = b[3] if len(b) > 3 else 'w'
            seg = math.hypot(dx, b[2] - a[2])
            if f <= b[0]:
                k = (f - a[0]) / max(b[0] - a[0], 1e-6)
                if kind == 'h':
                    kk = smooth(k)
                    up = a[2] - b[2]
                    arc = 60 + abs(up) * 0.18
                    rot = -face * math.copysign(min(0.5, abs(up) / 700), up) * math.sin(math.pi * kk)
                    return dict(x=lerp(a[1], b[1], kk), y=lerp(a[2], b[2], kk) - math.sin(math.pi * kk) * arc, face=face,
                                phase=1.2, rot=rot, run=0.6)
                return dict(x=lerp(a[1], b[1], k), y=lerp(a[2], b[2], k), face=face, phase=(dist + seg * k) * step)
            if kind != 'h':
                dist += seg
            prev = b
        return dict(x=prev[1], y=prev[2], face=face, phase=0.0)
    return fn


def still(x, y, face=1):
    return lambda tl, d: dict(x=x, y=y, face=face, phase=0.0)


def plus(fn, **extra):
    """Add (possibly animated) state values to a state function."""
    def g(tl, d):
        st = fn(tl, d)
        for k, v in extra.items():
            st[k] = V(v, tl, d)
        return st
    return g


class SideCat:
    """State keys: x, y, face, phase, rot (about the feet), spin (about the body), hd, tail_up, eye, run, spiky,
    show, mouth, head (dict of draw_head overrides: brows, smile, look, mood, eye)."""

    def __init__(self, char, fn, scale=0.9):
        self.char, self.fn, self.scale = char, fn, scale

    def state(self, tl, d):
        st = dict(x=0, y=0, face=1, phase=0.0, rot=0.0, spin=0.0, hd=0.0, tail_up=1.0, eye=1.0, run=0.0, spiky=0.0,
                  show=1, mouth=0.0, head=None)
        st.update(self.fn(tl, d))
        return st

    def draw(self, ctx, tl, tg, d, ep):
        st = self.state(tl, d)
        if st['show'] < 0.5:
            return
        P = CAST[self.char]['pal']
        s = self.scale * CAST[self.char]['size']
        ctx.save()
        ctx.translate(st['x'], st['y'])
        if st['rot']:
            ctx.rotate(st['rot'])
        if st['spin']:
            ctx.translate(0, -125 * s)
            ctx.rotate(st['spin'])
            ctx.translate(0, 125 * s)
        if st['spiky'] > 0.02:
            ctx.save()
            ctx.scale(st['face'] * s, s)
            n = 11
            for i in range(n):
                a = math.radians(205 + i * 130 / (n - 1))
                bx, by = 104 * math.cos(a), -125 + 50 * math.sin(a)
                h = (20 + 8 * math.sin(i * 2.3 + tg * 16)) * st['spiky']
                ctx.move_to(bx - 11, by + 6)
                ctx.line_to(bx + 2 * math.cos(a) * h * 0.4, by - h)
                ctx.line_to(bx + 11, by + 6)
                ctx.close_path()
                fill_stroke(ctx, P['body'], 3.5, P['line'])
            ctx.restore()
        _HEADX.clear()
        if st['head']:
            _HEADX.update(st['head'])
        eye = st['eye'] * blink(tg, sum(map(ord, self.char)) % 7 * 0.37)
        cat_walk(ctx, P, 0, 0, s, tg, phase=st['phase'], face=st['face'], mouth=max(ep.mouth(self.char, tg), st['mouth']),
                 eye_open=eye, head_down=st['hd'], tail_up=st['tail_up'], run=st['run'])
        _HEADX.clear()
        ctx.restore()


class When:
    """Draw an actor only between local seconds t0..t1."""

    def __init__(self, actor, t0=0.0, t1=1e9):
        self.actor, self.t0, self.t1 = actor, t0, t1

    def draw(self, ctx, tl, tg, d, ep):
        if self.t0 <= tl < self.t1:
            self.actor.draw(ctx, tl, tg, d, ep)


# ------------------------------------------------------------------ the wall set
WT, GY = 1080, 1640            # wall top, ground line
WX0, WX1 = -1400, 1900
G = GY + 95                    # where a cat walks along the gutter
PUD = (330, 1815)
BINX, BIN_TOP = -60, GY + 70 - 190 * 1.25
CR_TOP = (1365, GY + 70 - 235)
MKT = (2240, GY + 130)


def wallset(ctx, t, sun=1.0, ripple=0.0, late=0.0):
    ctx.save()
    ctx.identity_matrix()
    _sky(ctx, t, 'morning')
    a = (1 - sun) * 0.6
    if a > 0.01:
        ctx.rectangle(0, 0, W, H)
        ctx.set_source(lin_grad(0, 0, 0, 1300, [(0, (0.75, 0.45, 0.55, a * 0.7)), (0.6, (1, 0.62, 0.36, a)), (1, (1, 0.8, 0.5, a * 0.6))]))
        ctx.fill()
    if late > 0.01:
        ctx.rectangle(0, 0, W, H)
        ctx.set_source(lin_grad(0, 0, 0, 1300, [(0, (0.4, 0.25, 0.5, late * 0.6)), (0.7, (1, 0.5, 0.3, late * 0.7)), (1, (1, 0.7, 0.4, late * 0.5))]))
        ctx.fill()
    ctx.restore()
    # the sun, rising from behind the wall
    sx, sy = 880, lerp(1070, 600, sun) + late * 300
    ctx.set_source(rad_grad(sx, sy, 20, 330, [(0, (1, 0.95, 0.7, 0.85)), (0.3, (1, 0.8, 0.45, 0.4)), (1, (1, 0.7, 0.4, 0))]))
    ctx.arc(sx, sy, 330, 0, 2 * math.pi)
    ctx.fill()
    ctx.arc(sx, sy, 66, 0, 2 * math.pi)
    setc(ctx, (1, 0.96, 0.78, 1))
    ctx.fill()
    # far roofs
    rnd = random.Random(39)
    x = -1500.0
    while x < 2900:
        w = rnd.uniform(110, 230)
        h = rnd.uniform(60, 215)
        col = mix('#d6c2c8', '#b9a6bb', rnd.random())
        ctx.rectangle(x, WT - h, w - 10, h + 20)
        setc(ctx, col, 0.92)
        ctx.fill()
        if rnd.random() < 0.4:
            ctx.rectangle(x + w * 0.3, WT - h - 34, 46, 34)
            setc(ctx, mix(col, '#6a5a78', 0.35), 0.92)
            ctx.fill()
        for k in range(int(h // 70)):
            ctx.rectangle(x + 22, WT - h + 22 + k * 62, 24, 30)
            ctx.rectangle(x + w - 66, WT - h + 22 + k * 62, 24, 30)
            setc(ctx, (1, 0.93, 0.75, 0.45))
            ctx.fill()
        x += w
    # the market lane beyond the end of the wall
    ctx.rectangle(WX1, 760, 1600, GY - 760)
    ctx.set_source(lin_grad(0, 760, 0, GY, [(0, hexc('#ecd3a8')), (1, hexc('#d4b184'))]))
    ctx.fill()
    for k in range(5):
        bx = WX1 + 90 + k * 290
        ctx.rectangle(bx, 860, 110, 150)
        fill_stroke(ctx, '#7fa7b5', 4)
        ctx.move_to(bx + 55, 860)
        ctx.line_to(bx + 55, 1010)
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
    # ground
    ctx.rectangle(-2000, GY, 5600, 1400)
    ctx.set_source(lin_grad(0, GY, 0, GY + 700, [(0, hexc('#cdae8a')), (1, hexc('#9a7858'))]))
    ctx.fill()
    rnd = random.Random(4)
    for _ in range(120):
        ellipse(ctx, rnd.uniform(-1500, 2900), rnd.uniform(GY + 140, GY + 760), rnd.uniform(5, 16), rnd.uniform(2, 6))
        setc(ctx, (0.45, 0.33, 0.24, rnd.uniform(0.12, 0.3)))
        ctx.fill()
    # the wall
    ctx.rectangle(WX0, WT, WX1 - WX0, GY - WT)
    ctx.set_source(lin_grad(0, WT, 0, GY, [(0, hexc('#c56a4e')), (0.7, hexc('#ad563f')), (1, hexc('#8b4334'))]))
    ctx.fill()
    rnd = random.Random(5)
    rows = (GY - WT - 26) // 40 + 1
    for _ in range(110):
        r = rnd.randrange(rows)
        bx = WX0 + (r % 2) * 55 + rnd.randrange(30) * 110
        ctx.rectangle(bx + 3, WT + 26 + r * 40 + 3, 104, 34)
        setc(ctx, (1, 0.85, 0.7, 0.10) if rnd.random() < 0.5 else (0.25, 0.08, 0.05, 0.13))
        ctx.fill()
    for r in range(rows + 1):
        y = WT + 26 + r * 40
        ctx.move_to(WX0, y)
        ctx.line_to(WX1, y)
        if r < rows:
            bx = WX0 + (r % 2) * 55
            while bx < WX1:
                ctx.move_to(bx, y)
                ctx.line_to(bx, min(y + 40, GY))
                bx += 110
    setc(ctx, (0.32, 0.14, 0.1, 0.4))
    ctx.set_line_width(3)
    ctx.stroke()
    rnd = random.Random(6)
    for _ in range(9):     # old plaster and damp
        px, py = rnd.uniform(WX0, WX1), rnd.uniform(WT + 120, GY - 60)
        ellipse(ctx, px, py, rnd.uniform(60, 150), rnd.uniform(30, 70))
        setc(ctx, (0.93, 0.85, 0.72, 0.16))
        ctx.fill()
    ctx.rectangle(WX0, GY - 44, WX1 - WX0, 44)
    ctx.set_source(lin_grad(0, GY - 44, 0, GY, [(0, (0.2, 0.3, 0.15, 0)), (1, (0.2, 0.3, 0.15, 0.4))]))
    ctx.fill()
    ctx.rectangle(WX0, WT, WX1 - WX0, GY - WT)
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.rectangle(WX0 - 12, WT - 2, WX1 - WX0 + 24, 28)       # the coping, one brick wide
    fill_stroke(ctx, '#dba583', 4.5)
    bx = WX0
    while bx < WX1:
        ctx.move_to(bx, WT)
        ctx.line_to(bx, WT + 24)
        bx += 150
    setc(ctx, (0.3, 0.15, 0.1, 0.45))
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.move_to(WX0, WT + 3)
    ctx.line_to(WX1, WT + 3)
    setc(ctx, (1, 0.95, 0.85, 0.55))
    ctx.set_line_width(4)
    ctx.stroke()
    # the gutter along the foot of the wall
    ctx.rectangle(-2000, GY + 14, 5600, 44)
    fill_stroke(ctx, '#565c63', 4)
    for k in range(18):
        gx = ((t * 46 + k * 233) % 4200) - 1500
        ellipse(ctx, gx, GY + 36 + 8 * math.sin(k * 1.7), 34, 4)
        setc(ctx, (0.75, 0.88, 1, 0.4))
        ctx.fill()
    ctx.rectangle(-2000, GY + 58, 5600, 12)
    fill_stroke(ctx, '#b9a48c', 3)
    # steps: dustbin on the left, crates on the right
    _dustbin(ctx, BINX, GY + 70, 1.25)
    _crate(ctx, 1290, GY + 70, 150, 130)
    _crate(ctx, 1310, GY + 70 - 130, 110, 105, '#b98a5a')
    _puddle(ctx, t, 0.45, ripple, PUD[0], PUD[1], 190, 50)


# ------------------------------------------------------------------ props for the wall
LA, LB, LY = 800, 1240, 1400


def washing(ctx, x=0, y=0, s=1.0, t=0.0, sag=0.0, bruno=0.0, eye=1.0, look=(0, 0), lash=1.0):
    def ly(u):
        return LY + (24 + sag) * 4 * u * (1 - u)

    def lx(u):
        return lerp(LA, LB, u)
    for px in (LA, LB):
        ctx.move_to(px, LY - 26)
        ctx.line_to(px, GY + 130)
        setc(ctx, LINE)
        ctx.set_line_width(20)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        ctx.move_to(px, LY - 26)
        ctx.line_to(px, GY + 130)
        setc(ctx, '#b89455')
        ctx.set_line_width(12)
        ctx.stroke()
    hx, hy = lx(0.52), ly(0.52) - 62
    if bruno > 0.5:
        # tail lashing out from under the sheet
        tw = math.sin(t * 9) * 40 * lash
        _tail0(ctx, BRUNO, [(hx + 40, ly(0.5) + 200), (hx + 90, ly(0.5) + 280), (hx + 150 + tw, ly(0.5) + 300),
                            (hx + 190 + tw * 1.4, ly(0.5) + 250)], 22, 0.9)
        _dh0(ctx, BRUNO, hx, hy, 0.9 * 1.05 * 0.92, eye, look, 0.0, brows=0.9, smile=-0.7, tilt=0.14)
    ctx.move_to(LA, LY)
    for i in range(1, 21):
        ctx.line_to(lx(i / 20), ly(i / 20))
    setc(ctx, '#3a2d25')
    ctx.set_line_width(4)
    ctx.stroke()
    items = [(0.13, 96, 128, '#d8483e', 'shirt'), (0.52, 212, 250, '#fbf6ea', 'sheet'), (0.88, 78, 160, '#f0c040', 'towel')]
    for u, w, h, col, kind in items:
        x0, x1 = lx(u) - w / 2, lx(u) + w / 2
        y0, y1 = ly(u - w / 2 / (LB - LA)), ly(u + w / 2 / (LB - LA))
        sw = math.sin(t * 1.7 + u * 5) * 7
        if kind == 'sheet' and bruno > 0.5:
            ctx.move_to(x0, y0)
            ctx.line_to(x1, y1)
            ctx.curve_to(x1 + 46, y1 + h * 0.4, x1 + 30, y1 + h * 0.8, x1 - 6 + sw, y1 + h)
            ctx.line_to(x0 + 6 + sw, y0 + h)
            ctx.curve_to(x0 - 30, y0 + h * 0.8, x0 - 46, y0 + h * 0.4, x0, y0)
        else:
            poly(ctx, [(x0, y0), (x1, y1), (x1 + sw, y1 + h), (x0 + sw, y0 + h)])
        path = ctx.copy_path()
        fill_stroke(ctx, col, 4)
        ctx.save()
        ctx.append_path(path)
        ctx.clip()
        if kind == 'sheet':
            for k in range(1, 6):
                ctx.move_to(x0 - 60, y0 + k * 42)
                ctx.line_to(x1 + 60, y1 + k * 42)
            setc(ctx, (0.35, 0.55, 0.8, 0.45))
            ctx.set_line_width(6)
            ctx.stroke()
            if bruno > 0.5:
                for k in (-1, 1):
                    ctx.move_to(lx(u) + k * 40, y0 + 30)
                    ctx.curve_to(lx(u) + k * 70, y0 + 100, lx(u) + k * 30, y0 + 170, lx(u) + k * 60, y0 + 240)
                setc(ctx, (0.5, 0.45, 0.4, 0.35))
                ctx.set_line_width(5)
                ctx.stroke()
        elif kind == 'towel':
            for k in range(4):
                ctx.rectangle(x0 - 20, y0 + 14 + k * 40, w + 40, 12)
            setc(ctx, (0.85, 0.4, 0.2, 0.7))
            ctx.fill()
        else:
            ctx.move_to(lx(u), y0)
            ctx.line_to(lx(u) + sw * 0.5, y0 + h)
            setc(ctx, (0.5, 0.1, 0.1, 0.5))
            ctx.set_line_width(3)
            ctx.stroke()
        ctx.restore()
        for px, py in ((x0 + 10, y0), (x1 - 10, y1)):
            ctx.rectangle(px - 5, py - 12, 10, 22)
            fill_stroke(ctx, '#c9a06a', 2.5)
    if bruno > 0.5:
        for k in (-1, 1):                      # paws hooked over the line
            ellipse(ctx, hx + k * 62, ly(0.52) + 6, 22, 17)
            fill_stroke(ctx, BRUNO['body'], 3.5, BRUNO['line'])
        ctx.save()                             # a sock on one ear
        ctx.translate(hx - 52, hy - 72)
        ctx.rotate(-0.5)
        ctx.move_to(-13, -34)
        ctx.line_to(13, -34)
        ctx.line_to(14, 20)
        ctx.curve_to(16, 44, -30, 46, -34, 30)
        ctx.curve_to(-34, 16, -14, 20, -13, 8)
        ctx.close_path()
        fill_stroke(ctx, '#f4f0e6', 3.5)
        for k in range(3):
            ctx.rectangle(-13, -28 + k * 12, 26, 5)
        setc(ctx, '#3d8fc4')
        ctx.fill()
        ctx.restore()


def market(ctx, x, y, s=1.0, t=0.0, heads=6):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for px in (-250, 250):
        ctx.rectangle(px - 9, -560, 18, 560)
        fill_stroke(ctx, '#8a6a45', 4)
    # awning
    n = 8
    for i in range(n):
        x0, x1 = -290 + i * 580 / n, -290 + (i + 1) * 580 / n
        ctx.move_to(x0 + 20, -640)
        ctx.line_to(x1 + 20 if i < n - 1 else x1 - 20, -640)
        ctx.line_to(x1, -520)
        ctx.curve_to(x1, -486, x0, -486, x0, -520)
        ctx.close_path()
        fill_stroke(ctx, '#d8483e' if i % 2 == 0 else '#fbf2df', 4)
    # sign
    ctx.rectangle(-120, -780, 240, 104)
    fill_stroke(ctx, '#2f6f8f', 5)
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(78)
    e = ctx.text_extents('FISH')
    ctx.move_to(-e.x_advance / 2, -700)
    setc(ctx, '#fff4d6')
    ctx.show_text('FISH')
    # table and ice tray
    for px in (-200, 200):
        ctx.rectangle(px - 10, -200, 20, 200)
        fill_stroke(ctx, '#7a5a3a', 4)
    ctx.rectangle(-240, -214, 480, 30)
    fill_stroke(ctx, '#a5774a', 4)
    ctx.rectangle(-222, -250, 444, 38)
    fill_stroke(ctx, '#d6eef4', 4)
    for k in range(9):
        ellipse(ctx, -200 + k * 50, -246, 16, 7)
        setc(ctx, (1, 1, 1, 0.8))
        ctx.fill()
    for i in range(int(heads)):
        fish_head(ctx, -180 + i * 68, -262 - (i % 2) * 4, 0.62)
    # basket
    ctx.move_to(-360, -90)
    ctx.line_to(-270, -90)
    ctx.line_to(-284, 0)
    ctx.line_to(-346, 0)
    ctx.close_path()
    fill_stroke(ctx, '#c9a35e', 4)
    ctx.restore()


def swish(ctx, x, y, s=1.0, t=0.0, a=0.0, flip=1):
    if a <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s * flip, s)
    for k in range(3):
        ctx.arc(0, 0, 60 + k * 16, -1.2 + k * 0.08, 0.5 - k * 0.08)
        setc(ctx, (1, 1, 1, a))
        ctx.set_line_width(7 - k)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    ctx.restore()


def splash39(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """k = seconds since the splash (<= 0 hides it)."""
    if k <= 0 or k > 1.1:
        return
    rnd = random.Random(8)
    for i in range(16):
        a = rnd.uniform(-2.7, -0.45)
        v = rnd.uniform(380, 720) * s
        px = x + math.cos(a) * v * k
        py = y + math.sin(a) * v * k + 900 * s * k * k
        ellipse(ctx, px, py, 9 * s, 13 * s)
        setc(ctx, (0.72, 0.86, 0.98, max(0, 1 - k / 1.1)))
        ctx.fill_preserve()
        setc(ctx, (0.25, 0.4, 0.6, max(0, 0.7 - k)))
        ctx.set_line_width(2)
        ctx.stroke()


def drops(ctx, x, y, s=1.0, t=0.0, a=1.0, n=5, w=110):
    if a <= 0.02:
        return
    for k in range(int(n)):
        f = (t * 1.25 + k * 0.37) % 1
        dx = (k / max(n - 1, 1) - 0.5) * w * s + 6 * math.sin(k * 5.1)
        ellipse(ctx, x + dx, y + f * 110 * s, 4.5 * s, 8 * s)
        setc(ctx, (0.7, 0.86, 1, a * (1 - f)))
        ctx.fill()


def qmark(ctx, x, y, s=1.0, t=0.0, a=1.0):
    if a <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y + math.sin(t * 2.2) * 6)
    ctx.rotate(0.12 * math.sin(t * 1.6))
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(130 * s)
    e = ctx.text_extents('?')
    ctx.move_to(-e.x_advance / 2, 0)
    ctx.text_path('?')
    setc(ctx, (0.1, 0.06, 0.05, 0.85 * a))
    ctx.set_line_width(12)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke_preserve()
    setc(ctx, (1, 0.93, 0.7, a))
    ctx.fill()
    ctx.restore()


PROPS.update(washing=washing, market=market, swish=swish, splash39=splash39, drops=drops, qmark=qmark,
             crow39=lambda ctx, x, y, s=1.0, t=0.0, landed=1.0: _crow(ctx, x, y, s, t, landed),
             wdrum=lambda ctx, x, y, s=1.0, t=0.0: _drum(ctx, x, y, s, col='#2a78b0'))


# ------------------------------------------------------------------ the stream set
STONES = [(0.84, 0.12, 74), (0.63, -0.38, 54), (0.45, 0.3, 38), (0.3, -0.12, 24)]


def _scx(v):
    return 540 + 150 * math.sin(v * 4.2 + 0.4) * v


def _sy(v):
    return 780 + 1700 * v ** 1.5


def _shw(v):
    return 26 + 270 * v


def streamset(ctx, t):
    ctx.save()
    ctx.identity_matrix()
    _sky(ctx, t, 'morning')
    ctx.restore()
    # the sea
    ctx.rectangle(-600, 640, 2400, 150)
    ctx.set_source(lin_grad(0, 640, 0, 790, [(0, hexc('#9fd6e4')), (1, hexc('#4fa3c4'))]))
    ctx.fill()
    for k in range(26):
        gx = 540 + math.sin(k * 7.3) * 420
        gy = 652 + (k * 37 % 120)
        a = 0.35 + 0.35 * math.sin(t * 2.4 + k)
        ellipse(ctx, gx, gy, 26 + k % 5 * 6, 2.5)
        setc(ctx, (1, 1, 0.92, max(0, a)))
        ctx.fill()
    # the land
    ctx.rectangle(-600, 780, 2400, 2200)
    ctx.set_source(lin_grad(0, 780, 0, 2500, [(0, hexc('#a9c27a')), (0.4, hexc('#86a85c')), (1, hexc('#5f8a48'))]))
    ctx.fill()
    rnd = random.Random(11)
    for _ in range(90):
        v = rnd.uniform(0.02, 1.0)
        side = rnd.choice((-1, 1))
        gx = _scx(v) + side * (_shw(v) + rnd.uniform(30, 520) * (0.3 + v))
        gy = _sy(v)
        sc = 0.3 + v
        for j in (-1, 0, 1):
            ctx.move_to(gx + j * 7 * sc, gy)
            ctx.line_to(gx + j * 16 * sc, gy - 26 * sc)
        setc(ctx, (0.25, 0.42, 0.2, 0.5))
        ctx.set_line_width(3 * sc)
        ctx.stroke()
    # the water
    vs = [i / 40 for i in range(41)]
    ctx.move_to(_scx(0) - _shw(0), _sy(0))
    for v in vs:
        ctx.line_to(_scx(v) - _shw(v), _sy(v))
    for v in reversed(vs):
        ctx.line_to(_scx(v) + _shw(v), _sy(v))
    ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source(lin_grad(0, 780, 0, 2480, [(0, hexc('#8fd0e0')), (0.5, hexc('#5fb4d2')), (1, hexc('#3f93bd'))]))
    ctx.fill()
    ctx.append_path(path)
    setc(ctx, (0.2, 0.33, 0.22, 0.9))
    ctx.set_line_width(6)
    ctx.stroke()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    rnd = random.Random(9)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)

    def off(u0, v):
        u = u0
        for vs_, us, r in STONES:
            g = math.exp(-((v - vs_) / 0.055) ** 2)
            u += (0.42 if u0 >= us else -0.42) * g * max(0.0, 1 - abs(u0 - us) / 0.75)
        return u
    for i in range(90):
        u0 = rnd.uniform(-0.88, 0.88)
        ph = rnd.random()
        sp = rnd.uniform(0.06, 0.1)
        v = (ph - t * sp) % 1
        ln = 0.04
        pts = [(_scx(vv) + off(u0, vv) * _shw(vv), _sy(vv)) for vv in (v, v + ln / 2, v + ln)]
        ctx.move_to(*pts[0])
        ctx.line_to(*pts[1])
        ctx.line_to(*pts[2])
        setc(ctx, (1, 1, 1, 0.6 * min(1, v * 6) * min(1, (1 - v) * 6)))
        ctx.set_line_width(1.5 + 6 * v)
        ctx.stroke()
    ctx.restore()
    for vs_, us, r in STONES:
        x, y = _scx(vs_) + us * _shw(vs_), _sy(vs_)
        ctx.arc(x, y + r * 0.42, r * 1.18, 0.15, math.pi - 0.15)       # water piling up, then parting
        setc(ctx, (1, 1, 1, 0.55 + 0.2 * math.sin(t * 5 + r)))
        ctx.set_line_width(max(3, r * 0.09))
        ctx.stroke()
        ellipse(ctx, x, y, r, r * 0.62)
        fill_stroke(ctx, '#8d8a86', 4)
        ellipse(ctx, x - r * 0.25, y - r * 0.22, r * 0.45, r * 0.2)
        setc(ctx, (1, 1, 1, 0.35))
        ctx.fill()
        ellipse(ctx, x + r * 0.3, y + r * 0.25, r * 0.4, r * 0.16)
        setc(ctx, (0.3, 0.4, 0.3, 0.35))
        ctx.fill()


# ------------------------------------------------------------------ engine hooks (this process only)
_orig_draw_set = _eng.draw_set


def _draw_set(ctx, ep, s, tl, tg):
    if s.set in ('wall', 'stream'):
        kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
        back, front = kw.pop('props_back', ()), kw.pop('props_front', ())
        for k in ('tod', 'rain'):
            kw.pop(k, None)
        (wallset if s.set == 'wall' else streamset)(ctx, tg, **kw)
        draw_props(ctx, back, tl, tg, s.dur)
        for a in s.actors:
            a.draw(ctx, tl, tg, s.dur, ep)
        draw_props(ctx, front, tl, tg, s.dur)
    else:
        _orig_draw_set(ctx, ep, s, tl, tg)


_eng.draw_set = _draw_set

# ------------------------------------------------------------------ staging
WS = 0.9                               # cats on the wall
TXW, BXW = 440, 730                    # Tiger and Bruno, nose to nose
ANGRY = dict(brows=0.8, smile=-0.5, mood='alert')
WASH = ('washing', 0, 0, 1.0)
WDRUM = ('wdrum', 335, 1738, 1.2)
W_ON = (335, 1496)
CAT = 0.8
TS = CAT * 1.06
T_HOME = (610, 1885)
NOPUD = dict(puddle_on=False, wet=0.5)
SEPIA = (1.07, 0.98, 0.86)
_LT = {}


def L0(shot, lid, k=0.0):
    """Local time in a shot at which a line starts (k=0) .. ends (k=1). Only valid once the episode is built."""
    if (shot, lid) not in _LT:
        s = next(x for x in EP.shots if x.name == shot)
        _LT[(shot, lid)] = (EP.L[lid]['at'] - s.start, EP.L[lid]['dur'])
    a, dur = _LT[(shot, lid)]
    return a + k * dur


def lash(tl, d):
    return 0.55 + 0.45 * math.sin(tl * 9)


def tiger_w(fn=None, **k):
    return SideCat('tiger', plus(fn or still(TXW, WT, 1), **k), WS)


def bruno_w(fn=None, **k):
    return SideCat('bruno', plus(fn or still(BXW, WT, -1), **k), WS)


def whisker(pose='sit', **k):
    return Actor('whisker', pose, at=W_ON, scale=CAT, **k)


def tiger(at=T_HOME, **k):
    return Actor('tiger', 'sit', at=at, scale=TS, **k)


def FISH(eaten=0.0):
    return ('fish', W_ON[0] - 20, W_ON[1] + 14, 1.25, dict(eaten=eaten))


def DRIP(a=1.0, at=T_HOME):
    return ('drops', at[0], at[1] - 150, 1.0, dict(a=a))


# 1 title: the empty wall at sunrise
EP.shot('title', dur=4.4, set='wall', sun=ease(0.0, 0.2), cam=move((540, 1300, 0.92), (540, 1240, 0.97)), music='intro',
        props_front=[WASH])

# 2 one brick wide
EP.shot('wall', lines=['n1a', 'n1b'], pre=0.4, gap=0.1, post=0.3, set='wall', sun=0.2, music='playful',
        cam=move((330, 1190, 1.25), (420, 1150, 1.45)), sfx=[(0.6, 'footsteps'), (3.0, 'footsteps')],
        props_front=[WASH],
        actors=[tiger_w(route([(0.0, -260, WT), (1.0, 300, WT)]), head=dict(smile=0.6))])

# 3 Bruno jumps up at the other end; nose to nose
EP.shot('meet', lines=['n2', 'n3'], pre=0.2, gap=0.1, post=0.2, set='wall', sun=0.25,
        cam=move((640, 1260, 0.95), (585, 1180, 1.25)), sfx=[(3.6, 'thud'), (4.4, 'footsteps')],
        props_front=[WASH],
        actors=[tiger_w(route([(0.0, 300, WT), (0.3, TXW - 60, WT), (0.62, TXW - 60, WT), (0.78, TXW, WT)]),
                        head=lambda tl, d: dict(smile=0.6) if tl / d < 0.45 else dict(brows=0.5, smile=-0.3)),
                bruno_w(route([(0.0, CR_TOP[0], CR_TOP[1]), (0.34, CR_TOP[0], CR_TOP[1]), (0.46, 1230, WT, 'h'), (0.8, BXW, WT)]),
                        head=dict(brows=0.6, smile=-0.3))])

# 4 "Move."  "You move. I was here first."
EP.shot('move', lines=['b1', 't1'], pre=0.5, gap=0.6, post=0.5, set='wall', sun=0.3, music='tension',
        cam=move((580, 1010, 2.0), (580, 1000, 2.15)),
        actors=[tiger_w(head=dict(brows=0.7, smile=-0.4)), bruno_w(head=ANGRY)])

# 5 neither moved
EP.shot('stare', lines=['n4a', 'n4b'], pre=0.3, gap=0.3, post=0.3, set='wall', sun=0.35,
        cam=move((585, 1060, 1.5), (585, 1050, 1.7)),
        actors=[tiger_w(head=ANGRY, spiky=lambda tl, d: smooth((tl - L0('stare', 'n4b', 0.5)) / 0.4)),
                bruno_w(head=ANGRY, tail_up=lambda tl, d: lash(tl, d) if tl > L0('stare', 'n4b', 0.05) else 1.0)])

# 6 while the sun climbed
EP.shot('sun', lines=['n5a'], pre=0.4, post=0.5, set='wall', sun=ease(0.3, 1.0), cam=move((560, 1290, 0.92), (560, 1250, 0.98)),
        props_front=[WASH],
        actors=[tiger_w(head=ANGRY, spiky=1.0), bruno_w(head=ANGRY, tail_up=lash)])

# 7 and the best heads went to the crows
MCAM = (MKT[0], 1440, 1.2)


def crow_fly(tl, d, t0=2.6):
    k = smooth((tl - t0) / 1.6)
    return MKT[0] + 60 - 520 * k, MKT[1] - 300 - 560 * k - math.sin(k * math.pi) * 60, k


EP.shot('market', lines=['n5b'], pre=0.3, post=0.3, set='wall', sun=1.0, cam=move(MCAM, (MKT[0], 1420, 1.3)), fade=True,
        sfx=[(0.3, 'bell'), (1.4, 'crow'), (2.8, 'crow'), (3.2, 'whoosh')],
        props_back=[('market', MKT[0], MKT[1], 1.0, dict(heads=lambda tl, d: max(1, 6 - int(tl / d * 6.5))))],
        props_front=[('crow39', MKT[0] - 150, MKT[1] - 248, 0.8), ('crow39', MKT[0] + 190, MKT[1] - 640, 0.8),
                     ('fish', lambda tl, d: crow_fly(tl, d)[0] - 10, lambda tl, d: crow_fly(tl, d)[1] + 34, 0.6,
                      dict(show=lambda tl, d: 1 if tl > 2.6 else 0)),
                     ('crow39', lambda tl, d: crow_fly(tl, d)[0], lambda tl, d: crow_fly(tl, d)[1], 0.8,
                      dict(landed=lambda tl, d: 1.0 if tl < 2.6 else 0.0))])

# 8 the swipes
def lunge(t0, amt):
    return lambda tl, d: amt * math.sin(min(max((tl - t0) / 0.45, 0), 1) * math.pi)


S1, S2 = 1.5, 3.1
EP.shot('swipe', lines=['n6'], pre=0.3, post=0.3, set='wall', sun=1.0, cam=fixed(585, 1040, 1.8, shake=0.5), fade=True,
        sfx=[(S1, 'whoosh'), (S1 + 0.1, 'meow'), (S2, 'whoosh')],
        props_front=[('swish', 560, 960, 1.0, dict(a=lambda tl, d: math.sin(min(max((tl - S1) / 0.5, 0), 1) * math.pi), flip=-1)),
                     ('swish', 600, 940, 1.0, dict(a=lambda tl, d: math.sin(min(max((tl - S2) / 0.5, 0), 1) * math.pi)))],
        actors=[tiger_w(lambda tl, d: dict(x=TXW + lunge(S2, 34)(tl, d) - lunge(S1, 16)(tl, d), y=WT, face=1, phase=0.0,
                                           rot=-0.1 * lunge(S2, 1)(tl, d)), head=ANGRY, spiky=1.0),
                bruno_w(lambda tl, d: dict(x=BXW - lunge(S1, 40)(tl, d) + lunge(S2, 16)(tl, d), y=WT, face=-1, phase=0.0,
                                           rot=0.1 * lunge(S1, 1)(tl, d)), head=ANGRY, tail_up=lash)])


# 9 they both tumbled off
def wobble_fall(x0, face, dx, t0=1.5):
    def fn(tl, d):
        if tl < t0:
            w = smooth(tl / 0.5) * math.sin(tl * 13) * 0.16
            return dict(x=x0, y=WT, face=face, phase=0.0, rot=w)
        k = (tl - t0) / 1.0
        return dict(x=x0 + dx * k, y=WT - 150 * k + 1500 * k * k, face=face, phase=1.0, spin=-face * 5.5 * k, run=1.0)
    return fn


EP.shot('tumble', lines=['n7a'], pre=0.2, post=0.2, set='wall', sun=1.0, cam=move((585, 1150, 1.25), (585, 1200, 1.15), shake=0.4),
        sfx=[(1.5, 'whoosh'), (1.7, 'meow')], music='playful',
        props_front=[WASH],
        actors=[tiger_w(wobble_fall(TXW, 1, -90), head=dict(brows=-0.7, mood='alert'), spiky=1.0),
                bruno_w(wobble_fall(BXW, -1, 200), head=dict(brows=-0.7, mood='alert'))])


def drop_in(x0, y0, x1, y1, face, t0=0.1, t1=0.6):
    def fn(tl, d):
        k = min(max((tl - t0) / (t1 - t0), 0), 1)
        return dict(x=lerp(x0, x1, k), y=lerp(y0, y1, k * k), face=face, phase=1.0, spin=-face * (2.0 + 4.5 * k), run=1.0,
                    show=1 if t0 <= tl < t1 else 0)
    return fn


def sag_after(t0):
    return lambda tl, d: 0.0 if tl < t0 else 26 + 70 * math.exp(-2.6 * (tl - t0)) * math.cos(13 * (tl - t0))


WCAM = (1020, 1420, 1.45)
PCAM = (340, 1600, 1.5)
P_SIT = (PUD[0], PUD[1] + 18)


def tiger_pud(**k):
    return Actor('tiger', 'sit', at=P_SIT, scale=0.85, brows=-0.7, smile=-0.6, tail=0.1, **k)


EP.shot('washing', lines=['n7b'], pre=0.7, post=0.5, set='wall', sun=1.0, cam=fixed(*WCAM, shake=0.25),
        sfx=[(0.58, 'thud'), (0.65, 'whoosh')],
        props_front=[('washing', 0, 0, 1.0, dict(sag=sag_after(0.6), bruno=lambda tl, d: 1.0 if tl >= 0.6 else 0.0,
                                                 look=lambda tl, d: (0.7 * math.sin(tl * 2.5), 0.2)))],
        actors=[bruno_w(drop_in(820, 980, 1028, 1420, -1))])

EP.shot('splash', lines=['n7c'], pre=0.7, post=0.6, set='wall', sun=1.0, cam=fixed(*PCAM, shake=0.25),
        ripple=lambda tl, d: 0.0 if tl < 0.6 else math.exp(-1.2 * (tl - 0.6)), sfx=[(0.58, 'splash'), (1.6, 'drips')],
        props_front=[('splash39', PUD[0], PUD[1] - 10, 1.0, dict(k=lambda tl, d: tl - 0.6)),
                     ('drops', P_SIT[0], P_SIT[1] - 150, 1.0, dict(a=lambda tl, d: 1.0 if tl > 1.1 else 0.0))],
        actors=[tiger_w(drop_in(400, 1100, PUD[0], PUD[1] - 20, 1)),
                When(tiger_pud(look=(0.0, 0.4), eye=lambda tl, d: 0.15 if tl < 1.3 else 1.0), 0.6)])

# 10 Tiger limps home
LIMP = route([(0.0, 1180, 1900), (0.85, T_HOME[0] + 40, 1890)], step=0.045)
EP.shot('limp', lines=['n8a'], pre=0.4, post=0.5, tod='morning', music='calm', fade=True, **NOPUD, rays=0.4,
        cam=move((640, 1520, 1.2), (600, 1540, 1.3)), sfx=[(0.5, 'footsteps'), (1.0, 'drips')],
        props_back=[WDRUM], props_front=[FISH()],
        actors=[whisker('sit', look=(0.1, 0.8), eye=0.6, head_dy=10, mouth=lambda tl, d: 0.5 * abs(math.sin(tl * 6)), talk=False),
                SideCat('tiger', plus(LIMP, hd=0.45, tail_up=0.05, head=dict(brows=-0.6, smile=-0.6),
                                      rot=lambda tl, d: 0.03 * math.sin(tl * 5)), TS)],
        )
EP.shots[-1].setkw['props_front'] = [FISH(), ('drops', lambda tl, d: LIMP(tl, d)['x'], 1790, 1.0, dict(a=1.0, w=150))]

EP.shot('fish', lines=['n8b'], pre=0.3, post=0.3, tod='morning', **NOPUD, rays=0.4,
        cam=move((350, 1400, 1.7), (340, 1400, 2.0)),
        props_back=[WDRUM], props_front=[FISH()],
        actors=[whisker('sit', look=(0.0, 0.9), eye=0.55, head_dy=12, smile=0.6,
                        mouth=lambda tl, d: 0.6 * abs(math.sin(tl * 6)), talk=False)])

# 11 "How did you get that?"
TWO = (480, 1610, 1.45)
EP.shot('how', lines=['t2', 'w1'], pre=0.4, gap=0.5, post=0.3, tod='morning', **NOPUD, rays=0.4,
        cam=move(TWO, (470, 1600, 1.55)),
        props_back=[WDRUM], props_front=[FISH(0.0), DRIP()],
        actors=[whisker('sit', look=lambda tl, d: (0.7, 0.6) if tl > L0('how', 't2', 0.8) else (0.0, 0.9), smile=0.5),
                tiger(look=(-0.8, -0.6), brows=-0.6, tail=0.2, paw_raise=lambda tl, d: 0.7 * math.sin(min(max((tl - 0.6) / 1.4, 0), 1) * math.pi))])

# 12 the way round (as Whisker tells it)
WPATH = route([(0.0, -470, WT), (0.13, BINX, WT), (0.21, BINX, BIN_TOP, 'h'), (0.28, 80, G, 'h'), (0.66, 1210, G),
               (0.74, CR_TOP[0], CR_TOP[1], 'h'), (0.83, 1470, WT, 'h'), (1.0, 1830, WT)], step=0.045)


def follow(tl, d):
    x = WPATH(tl, d)['x']
    return (min(max(x + 60, 300), 1200), 1330, 0.9)


EP.shot('detour', lines=['w2a', 'w2b'], pre=0.9, gap=1.2, post=1.0, set='wall', sun=0.6, tint=SEPIA, fade=True, music='playful',
        cam=FnCam(follow), sfx=[(0.2, 'footsteps'), (1.9, 'thud'), (2.6, 'footsteps'), (4.4, 'footsteps'), (6.6, 'thud')],
        props_front=[WASH],
        actors=[tiger_w(head=ANGRY, spiky=1.0), bruno_w(head=ANGRY, tail_up=lash),
                SideCat('whisker', plus(WPATH, tail_up=0.6, head=dict(smile=0.5, eye=0.8)), WS)])

EP.shot('busy', lines=['w3'], pre=0.3, post=0.5, set='wall', sun=0.7, tint=SEPIA, cam=move((585, 1030, 1.7), (585, 1020, 1.9), shake=0.2),
        actors=[tiger_w(head=ANGRY, spiky=1.0, mouth=lambda tl, d: 0.5 + 0.3 * math.sin(tl * 11)),
                bruno_w(head=ANGRY, tail_up=lash, mouth=lambda tl, d: 0.5 + 0.3 * math.sin(tl * 9 + 1))])

# 13 "You went around? You let him win?"
TCLOSE = (T_HOME[0], T_HOME[1] - 190, 2.2)
WCLOSE = (W_ON[0] + 10, W_ON[1] - 150, 2.0)
EP.shot('around', lines=['t3'], pre=0.4, post=0.4, tod='morning', **NOPUD, rays=0.4, fade=True, music='calm',
        cam=move(TCLOSE, (T_HOME[0], T_HOME[1] - 195, 2.35)),
        props_back=[WDRUM], props_front=[DRIP()],
        actors=[whisker('sit'), tiger(look=(-0.8, -0.7), brows=-0.8, mood='alert', tail=0.4)])

EP.shot('winwhat', lines=['w4'], pre=0.4, post=0.5, tod='morning', **NOPUD, rays=0.4,
        cam=move(WCLOSE, (WCLOSE[0], WCLOSE[1], 2.15)),
        props_back=[WDRUM], props_front=[FISH(1.0)],
        actors=[whisker('sit', look=(0.7, 0.5), smile=0.6, tilt=ease(0.0, 0.12))])

# 14 who got what
EP.shot('got1', lines=['w5a'], pre=0.3, post=0.3, set='wall', sun=1.0, tint=SEPIA, cam=move(WCAM, (1020, 1410, 1.6)),
        props_front=[('washing', 0, 0, 1.0, dict(sag=lambda tl, d: 26 + 8 * math.sin(tl * 4), bruno=1.0,
                                                 look=lambda tl, d: (0.7 * math.sin(tl * 2.5), 0.2)))])

EP.shot('got2', lines=['w5b'], pre=0.3, post=0.3, set='wall', sun=1.0, tint=SEPIA, cam=move(PCAM, (340, 1610, 1.65)),
        ripple=0.3, sfx=[(0.4, 'drips')],
        props_front=[('drops', P_SIT[0], P_SIT[1] - 150, 1.0)],
        actors=[tiger_pud(look=(0.0, 0.5))])

EP.shot('got3', lines=['w5c'], pre=0.3, post=0.4, tod='morning', **NOPUD, rays=0.4,
        cam=move((W_ON[0], W_ON[1] - 110, 2.1), (W_ON[0], W_ON[1] - 110, 2.3)),
        props_back=[WDRUM], props_front=[FISH(1.0)],
        actors=[whisker('sit', look=(0.0, 0.8), smile=0.9, eye=0.6)])

EP.shot('who', lines=['w6'], pre=0.4, post=1.6, tod='morning', **NOPUD, rays=0.4,
        cam=move((470, 1600, 1.55), TWO),
        props_back=[WDRUM], props_front=[FISH(1.0), DRIP(0.6)],
        actors=[whisker('sit', look=(0.7, 0.6), smile=0.5),
                tiger(look=lambda tl, d: (-0.8, -0.6) if tl < L0('who', 'w6', 1.0) + 0.5 else (0.1, 0.8), brows=-0.5,
                      head_dy=lambda tl, d: 10 * smooth((tl - L0('who', 'w6', 1.0) - 0.5) / 0.6), tail=0.1,
                      mouth=lambda tl, d: 0.5 * math.sin(min(max((tl - L0('who', 'w6', 1.0) - 0.2) / 0.9, 0), 1) * math.pi), talk=False)])

# 15 where are you going?
EP.shot('next', lines=['w7', 'w8'], pre=0.4, gap=0.4, post=0.3, tod='morning', **NOPUD, rays=0.45, music='wise',
        cam=move(WCLOSE, (WCLOSE[0] + 20, WCLOSE[1] + 10, 1.8)),
        props_back=[WDRUM], props_front=[FISH(1.0)],
        actors=[whisker('sit', look=(0.7, 0.6), smile=0.4, paw_raise=lambda tl, d: 0.5 * smooth((tl - L0('next', 'w8', 0.0)) / 0.5) * (1 - smooth((tl - L0('next', 'w8', 0.9)) / 0.5)))])

EP.shot('prove', lines=['w9', 'w10'], pre=0.3, gap=0.2, post=0.5, tod='morning', **NOPUD, rays=0.45,
        cam=move(TWO, (520, 1640, 1.7)),
        props_back=[WDRUM], props_front=[FISH(1.0), DRIP(0.5)],
        actors=[whisker('sit', look=(0.7, 0.6), smile=0.5),
                tiger(look=lambda tl, d: (-0.8, -0.6) if tl < L0('prove', 'w10', 0.3) else (0.0, 0.9), brows=-0.4, tail=0.2,
                      smile=lambda tl, d: -0.3 + 0.6 * smooth((tl - L0('prove', 'w10', 0.8)) / 0.5))])

# 16 "But stepping aside feels like losing."
EP.shot('losing', lines=['t4'], pre=0.3, post=0.3, tod='morning', **NOPUD, rays=0.45,
        cam=move((T_HOME[0], T_HOME[1] - 195, 2.3), TCLOSE),
        props_back=[WDRUM],
        actors=[whisker('sit'), tiger(look=(-0.7, -0.5), brows=-0.7, smile=-0.3, tail=0.3)])

# 17 water and the stone
EP.shot('stream', lines=['w11', 'w12'], pre=0.6, gap=0.8, post=1.0, set='stream', fade=True, music='reveal',
        cam=FnCam(lambda tl, d: (540, lerp(1760, 1180, smooth((tl - 3.0) / (d - 4.0))), lerp(1.3, 1.0, smooth((tl - 3.0) / (d - 4.0))))),
        sfx=[(0.2, 'drips'), (3.0, 'drips'), (6.0, 'drips')])

# 18 the next morning
EP.shot('again', lines=['n10'], pre=0.6, post=0.3, set='wall', sun=0.25, card='The next morning', fade=True, music='playful',
        cam=move((585, 1010, 1.2), (585, 1020, 1.35)), sfx=[(0.4, 'footsteps')],
        props_front=[WASH],
        actors=[tiger_w(route([(0.0, 120, WT), (0.6, TXW, WT)]), head=dict(smile=0.3)),
                bruno_w(route([(0.0, 1080, WT), (0.6, BXW, WT)]), head=ANGRY)])

TPATH = route([(0.0, TXW, WT), (0.1, TXW, WT), (0.24, 590, G, 'h'), (1.0, 1620, G)], step=0.06)


def follow_t(tl, d):
    st = TPATH(tl, d)
    k = smooth((tl / d - 0.1) / 0.2)
    return (min(max(st['x'] + 110, 585), 1500), lerp(1130, 1330, k), lerp(1.3, 0.95, k))


EP.shot('hop', lines=['n11a'], pre=0.5, post=0.2, set='wall', sun=0.3,
        cam=FnCam(follow_t), sfx=[(1.2, 'thud'), (1.6, 'footsteps'), (3.4, 'footsteps')],
        props_front=[WASH],
        actors=[bruno_w(head=lambda tl, d: dict(brows=0.8 - 1.3 * smooth((tl / d - 0.15) / 0.2), smile=-0.4,
                                                 look=(-0.6 + 1.4 * smooth((tl / d - 0.2) / 0.5), 0.7 * smooth((tl / d - 0.15) / 0.2)))),
                tiger_w(TPATH, head=dict(smile=0.7))])

TM = route([(0.0, 1760, MKT[1] + 40), (0.55, MKT[0] - 60, MKT[1] + 40)], step=0.06)
EP.shot('first', lines=['n11b'], pre=0.4, post=1.1, set='wall', sun=0.4, cam=move(MCAM, (MKT[0], 1450, 1.35)),
        sfx=[(0.2, 'footsteps'), (2.0, 'bell'), (2.6, 'meow')], music='reveal',
        props_back=[('market', MKT[0], MKT[1], 1.0, dict(heads=lambda tl, d: 6 if tl / d < 0.66 else 5))],
        props_front=[('fish', MKT[0] + 40, lambda tl, d: lerp(MKT[1] - 262, MKT[1] + 36, smooth((tl / d - 0.66) / 0.12) ** 2), 0.9,
                      dict(show=lambda tl, d: 1 if tl / d >= 0.66 else 0))],
        actors=[SideCat('tiger', plus(TM, head=dict(smile=1.0), hd=lambda tl, d: 0.75 * smooth((tl / d - 0.8) / 0.1),
                                      tail_up=1.0), WS)])

# 19 Bruno, alone and confused
EP.shot('confused', lines=['n12'], pre=0.4, post=0.7, set='wall', sun=1.0, late=ease(0.0, 0.8), fade=True, music='calm',
        cam=move((700, 1040, 1.5), (700, 1100, 1.1)),
        props_front=[WASH, ('qmark', BXW - 100, WT - 300, 1.0, dict(a=ease(0, 1, 0.6, 1.2)))],
        actors=[bruno_w(lambda tl, d: dict(x=BXW, y=WT, face=-1 if math.sin(tl * 1.3) > -0.2 else 1, phase=0.0),
                        head=dict(brows=-0.6, smile=-0.2), tail_up=0.35)])

# 20 the lesson card, then the source card
END = dict(tod='sunset', **NOPUD, props_back=[WDRUM],
           actors=[whisker('curl', eye=0.0, smile=1.0), Actor('tiger', 'curl', at=(520, 1850), scale=TS, eye=0.0, smile=0.9)])
EP.shot('end', lines=['w13'], pre=0.8, post=2.0, cam=move((500, 1450, 1.3), (510, 1460, 1.38)), music='finale', **END)
