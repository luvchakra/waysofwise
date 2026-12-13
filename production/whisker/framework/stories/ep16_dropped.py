"""Episode 16: Every Day, Something Is Dropped (letting go). Whisker helps Kaalu across the big road; Tiger carries
the grudge all the way home.

Everything specific to this episode lives in this file, so the shared framework is untouched: the night street
(side-on strip of shops), the big road with trucks, Kaalu's gate, the jasmine, the "burden" Tiger carries, path-driven
walkers, and a few extra sounds.
"""
import math, random
import numpy as np
import cairo
import whisker.engine as E
import whisker.score as SC
import whisker.art as A
from whisker.engine import *

EP = Episode(
    id='ep16', title='Every Day, Something Is Dropped',
    nugget="What's past is only heavy if you keep carrying it.",
    nugget_sub="The one who hurt you has long since gone home. Open your paws, and you'll find your evening again.",
    source='Tao Te Ching, chapter 48, and a Zen tale of two monks', tod='night', rain=False, seed=16)

EP.lines([
    ('n1', 'narrator', "It was late when Whisker and Tiger found Kaalu, at the corner by the chemist's shop."),
    ('n2a', 'narrator', 'A scooter had clipped him. He was dazed, and wobbling.'),
    ('n2b', 'narrator', 'And his own lane was across the big road, where the trucks roared past, even at night.'),
    ('n3a', 'narrator', "Tiger's fur went stiff."),
    ('n3b', 'narrator', 'Only last week, Kaalu had pinned Tiger to the wall, and called Tiger a striped rat.'),
    ('t1', 'tiger', "Leave him. He'll be fine."),
    ('n4', 'narrator', "But Whisker had already gone to Kaalu's side, and walked with him. Slow step, by slow step."),
    ('n5', 'narrator', 'He waited for a gap in the trucks. Then he guided Kaalu across, all the way to his gate.'),
    ('n6', 'narrator', 'Kaalu limped inside, without even a thank you.'),
    ('n7', 'narrator', 'Tiger said nothing for one street. Nothing for two. By the third street, Tiger was boiling.'),
    ('t2', 'tiger', "I can't believe you did that! After what he said to me! A striped rat, Whisker!"),
    ('t3', 'tiger', "And he didn't even say thank you!"),
    ('n8', 'narrator', "Tiger ranted past the tailor's shop, the tea stall, the cinema, and the neem tree. All the way home, to the old blue drum."),
    ('n9', 'narrator', 'Whisker climbed up, turned around three times, and settled down.'),
    ('w1', 'whisker', 'I set Kaalu down at his gate, on the other side of the big road.'),
    ('w1b', 'whisker', 'Why are you still carrying him?'),
    ('n11a', 'narrator', "All five streets, Tiger hadn't noticed the moon, or the jasmine on the wall."),
    ('n11b', 'narrator', 'Tiger had been carrying Kaalu the whole way.'),
    ('n12', 'narrator', 'And Kaalu was fast asleep, not thinking about Tiger at all.'),
    ('t4', 'tiger', "I've been carrying him all week."),
    ('t5', 'tiger', 'How do I put him down?'),
    ('w3', 'whisker', "The same way you put down anything. You notice it's in your paws."),
    ('w3b', 'whisker', 'And you open them.'),
    ('n13', 'narrator', "Tiger sat a long time in the dark. It wasn't Kaalu at all. Just old words, circling. And Tiger let them, gently, go."),
    ('n14', 'narrator', 'The jasmine smelled wonderful.'),
    ('w4', 'whisker', "What's past is only heavy, if you keep carrying it."),
])

# ------------------------------------------------------------------ extra sounds (this episode only)
_sfx_orig = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR = SC.SR
    if name == 'truck':
        m = int(3.4 * SR); tm = np.arange(m) / SR
        env = np.sin(np.pi * tm / 3.4) ** 3
        f = 62 - 9 * (tm / 3.4)
        ph = 2 * np.pi * np.cumsum(f) / SR
        eng = SC.lp(2 * ((ph / 6.283) % 1) - 1, 420) * (0.75 + 0.25 * np.sin(2 * np.pi * 11 * tm))
        s = (SC.lp(self.rng.standard_normal(m), 500) * 2.4 + eng * 0.9) * env
        self.add(self.sfx, t - 1.5, s / (np.max(np.abs(s)) + 1e-9), 0.26)
    elif name == 'horn':
        for off, ln in ((0.0, 0.22), (0.32, 0.6)):
            m = int(ln * SR); tm = np.arange(m) / SR
            s = sum(SC.lp(np.sign(np.sin(2 * np.pi * f * (1 - 0.03 * tm) * tm)), 1900) for f in (349, 440))
            self.add(self.sfx, t + off, s * SC.adsr(m, 0.02, 0.3, 0.85, 0.08), 0.03)
    elif name == 'buzz':
        m = int(3.0 * SR); tm = np.arange(m) / SR
        ph = 2 * np.pi * 100 * tm
        fl = 0.6 + 0.4 * (SC.lp(self.rng.standard_normal(m), 9) * 14 > 0.2)
        s = SC.lp(2 * ((ph / 6.283) % 1) - 1, 2600) * fl * np.sin(np.pi * tm / 3.0) ** 0.5
        self.add(self.sfx, t, s, 0.016)
    elif name == 'chime':
        for k, (sw, o) in enumerate((('S', 2), ('R', 2), ('G', 2), ('P', 2), ('D', 2), ('S', 3), ('G', 3))):
            m = int(2.2 * SR); tm = np.arange(m) / SR
            f = SC.hz(sw, o)
            s = (np.sin(2 * np.pi * f * tm) + 0.35 * np.sin(2 * np.pi * f * 2.76 * tm) * np.exp(-tm * 5)) * np.exp(-tm * 2.2)
            self.add(self.sfx, t + k * 0.26, s, 0.028)
    else:
        _sfx_orig(self, t, name)


SC.Mix.sfx_at = _sfx

# ------------------------------------------------------------------ small helpers
NT = (0.90, 0.91, 1.03)          # tint for the sets painted here (already night-coloured)
AT = (0.74, 0.78, 1.0)           # tint for the stock alley at night
GY = 1600                        # street: base of the buildings
FY = 1722                        # street: where the cats walk
CS = 0.9                         # street cat scale


def view(ctx):
    return ctx.clip_extents()


def label(ctx, txt, cx, cy, size, col, font='Yatra One', a=1.0):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    e = ctx.text_extents(txt)
    ctx.move_to(cx - e.x_advance / 2, cy + e.height / 2)
    setc(ctx, col, a)
    ctx.show_text(txt)


def glow(ctx, x, y, r, col, a):
    ctx.save()
    ellipse(ctx, x, y, r, r)
    ctx.set_source(rad_grad(x, y, r * 0.05, r, [(0, col + (a,)), (0.4, col + (a * 0.4,)), (1, col + (0,))]))
    ctx.fill()
    ctx.restore()


def pool(ctx, x, y, rx, ry, a):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, ry / rx)
    ctx.arc(0, 0, rx, 0, 6.2832)
    ctx.set_source(rad_grad(0, 0, rx * 0.04, rx, [(0, (1, 0.86, 0.55, a)), (1, (1, 0.86, 0.55, 0))]))
    ctx.fill()
    ctx.restore()


def moon(ctx, x, y, r=70, a=1.0):
    glow(ctx, x, y, r * 4.2, (0.75, 0.82, 1.0), 0.30 * a)
    ellipse(ctx, x, y, r, r)
    ctx.set_source(rad_grad(x - r * 0.3, y - r * 0.3, r * 0.1, r * 1.2, [(0, (1, 1, 0.95, a)), (1, (0.93, 0.92, 0.80, a))]))
    ctx.fill()
    for dx, dy, q in ((-0.3, -0.2, 0.2), (0.25, 0.1, 0.26), (-0.1, 0.4, 0.15), (0.4, -0.35, 0.1)):
        ellipse(ctx, x + dx * r, y + dy * r, q * r, q * r * 0.9)
        setc(ctx, (0.80, 0.80, 0.72, 0.45 * a))
        ctx.fill()


def night_sky(ctx, t, moon_at=(0.74, 0.115), moon_w=None, moon_r=62):
    x0, y0, x1, y1 = view(ctx)
    ctx.rectangle(x0 - 5, y0 - 5, x1 - x0 + 10, y1 - y0 + 10)
    ctx.set_source(lin_grad(0, 300, 0, 1650, [(0, '#080d28'), (0.45, '#162252'), (0.8, '#39407e'), (1, '#6a5890')]))
    ctx.fill()
    rnd = random.Random(4)
    for k in range(150):
        u = (rnd.random() - x0 * 0.05 / 2600) % 1.0
        px, py = x0 - 300 + u * 2600, rnd.uniform(200, 1350)
        r = rnd.uniform(1.4, 3.4)
        setc(ctx, (1, 1, 0.9, rnd.uniform(0.3, 0.95) * (0.65 + 0.35 * math.sin(t * 2 + k * 1.7))))
        ellipse(ctx, px, py, r, r)
        ctx.fill()
    if moon_w:
        moon(ctx, moon_w[0], moon_w[1], moon_r)
    elif moon_at:
        moon(ctx, x0 + (x1 - x0) * moon_at[0], y0 + (y1 - y0) * moon_at[1], moon_r)


def skyline(ctx, base, par=0.45, step=170, hmin=500, hmax=770, seed=0):
    x0, y0, x1, y1 = view(ctx)
    off = x0 * par
    i0 = int(math.floor((x0 - off) / step)) - 1
    for i in range(i0, i0 + int((x1 - x0) / step) + 3):
        rnd = random.Random(i * 13 + seed)
        bx = off + i * step
        h = rnd.uniform(hmin, hmax)
        w = step * rnd.uniform(0.8, 1.15)
        ctx.rectangle(bx, base - h, w, h)
        setc(ctx, mix('#141a40', '#232a5c', rnd.random()))
        ctx.fill()
        if rnd.random() < 0.4:      # water tank
            ctx.rectangle(bx + w * 0.3, base - h - 34, 46, 34)
            ctx.fill()
        for wy in range(4):
            for wx in range(3):
                if rnd.random() < 0.13:
                    ctx.rectangle(bx + 22 + wx * 44, base - h + 34 + wy * 64, 22, 30)
                    setc(ctx, (1, 0.82, 0.48, 0.75))
                    ctx.fill()
                    setc(ctx, mix('#141a40', '#232a5c', 0.5))


# ------------------------------------------------------------------ jasmine, petals
def flower(ctx, x, y, r, t=0.0, gl=0.0, k=0):
    if gl > 0.01:
        glow(ctx, x, y, r * 4.5, (1, 1, 0.9), 0.36 * gl * (0.7 + 0.3 * math.sin(t * 2.2 + k)))
    for j in range(5):
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(j * 1.2566 + k)
        ellipse(ctx, r * 0.62, 0, r * 0.62, r * 0.34)
        setc(ctx, (1, 1, 0.97, 1))
        ctx.fill_preserve()
        setc(ctx, (0.70, 0.74, 0.80, 0.8))
        ctx.set_line_width(max(r * 0.09, 0.7))
        ctx.stroke()
        ctx.restore()
    ellipse(ctx, x, y, r * 0.24, r * 0.24)
    setc(ctx, '#ffd54a')
    ctx.fill()


def jasmine(ctx, x, y, s=1.0, t=0.0, gl=0.0, w=380, drop=420, seed=5, dense=1.0):
    rnd = random.Random(seed)
    n = max(int(w / 36), 2)
    if gl > 0.01:
        glow(ctx, x + w * s / 2, y + drop * s * 0.3, w * s * 0.95, (1, 1, 0.88), 0.22 * gl)
    fl = []
    for k in range(n):
        sx = x + (k + 0.5 + rnd.uniform(-0.35, 0.35)) * w * s / n
        L = drop * s * rnd.uniform(0.3, 1.0)
        ph, amp = rnd.uniform(0, 6), rnd.uniform(8, 22) * s
        pts = [(sx + math.sin(j / 12 * 4 + ph) * amp * j / 12 + math.sin(t * 0.9 + ph) * 7 * s * (j / 12) ** 2, y + L * j / 12)
               for j in range(13)]
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        setc(ctx, '#2a5f3a')
        ctx.set_line_width(3.6 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        for j in range(1, 13):
            px, py = pts[j]
            for side in (-1, 1):
                if rnd.random() < 0.85:
                    ctx.save()
                    ctx.translate(px, py)
                    ctx.rotate(1.57 + side * (0.95 + rnd.uniform(-0.35, 0.35)))
                    ellipse(ctx, 14 * s, 0, 15 * s, 6.5 * s)
                    setc(ctx, mix('#4a9a58', '#235634', rnd.random()))
                    ctx.fill()
                    ctx.restore()
            if rnd.random() < 0.40 * dense:
                fl.append((px + rnd.uniform(-16, 16) * s, py + rnd.uniform(-9, 9) * s, rnd.uniform(9, 13) * s, rnd.uniform(0, 6)))
    for k in range(int(w / 9)):          # thick band of leaves along the top
        px, py = x + rnd.uniform(-10, w + 10) * s, y + rnd.uniform(-26, 30) * s
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(rnd.uniform(0, 3.14))
        ellipse(ctx, 0, 0, 19 * s, 8 * s)
        setc(ctx, mix('#4a9a58', '#1f4c30', rnd.random()))
        ctx.fill()
        ctx.restore()
        if rnd.random() < 0.3 * dense:
            fl.append((px, py, rnd.uniform(9, 13) * s, rnd.uniform(0, 6)))
    for i, (px, py, r, k) in enumerate(fl):
        flower(ctx, px, py, r, t, gl, k)


def petals(ctx, x, y, s=1.0, t=0.0, a=1.0, n=30, w=1100, h=1300, seed=9):
    """Jasmine petals drifting down and across a w x h box whose top-left is (x, y)."""
    rnd = random.Random(seed)
    for k in range(n):
        sp = rnd.uniform(26, 60)
        px = x + (rnd.uniform(0, w) + t * sp * 0.7 + math.sin(t * 0.8 + k) * 40) % w
        py = y + (rnd.uniform(0, h) + t * sp) % h
        r = rnd.uniform(6, 12) * s
        edge = min((py - y) / 160, (y + h - py) / 160, 1)
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(t * rnd.uniform(0.5, 1.6) + k)
        ellipse(ctx, 0, 0, r, r * (0.35 + 0.3 * abs(math.sin(t * 1.3 + k))))
        setc(ctx, (1, 1, 0.96, 0.85 * a * max(edge, 0)))
        ctx.fill()
        ctx.restore()


# ------------------------------------------------------------------ the thing Tiger carries
def burden(ctx, x, y, s=1.0, t=0.0, a=1.0, words=1.0):
    """A dusky cloud with Kaalu's sneering face in it, riding on Tiger's back. (x, y) = where it rests."""
    if a <= 0.01 or s <= 0.01:
        return
    ctx.push_group()
    cy = y - 96 * s
    rnd = random.Random(2)
    for k in range(11):
        an = k / 11 * 6.283
        r = (64 + 16 * math.sin(t * 1.3 + k * 2.1)) * s
        ellipse(ctx, x + math.cos(an) * 74 * s, cy + math.sin(an) * 52 * s + 10 * s, r, r * 0.8)
        setc(ctx, mix('#2a2140', '#4a3a66', rnd.random()))
        ctx.fill()
    ellipse(ctx, x, cy, 104 * s, 80 * s)
    setc(ctx, '#33284e')
    ctx.fill()
    for k in range(3):                       # wisps trailing down to Tiger's back
        ctx.move_to(x + (k - 1) * 34 * s, cy + 60 * s)
        ctx.curve_to(x + (k - 1) * 40 * s + math.sin(t * 2 + k) * 10 * s, cy + 84 * s, x + (k - 1) * 14 * s, cy + 92 * s,
                     x + (k - 1) * 10 * s, y + 6 * s)
        setc(ctx, '#33284e')
        ctx.set_line_width(20 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    A.draw_head(ctx, A.KAALU, x, cy + 4 * s, s * 0.74, 0.62, (-0.3, 0.6), 0.25 + 0.25 * abs(math.sin(t * 5)) * words,
                tilt=0.08 * math.sin(t * 1.4), mood='alert', brows=-0.9, smile=0.9)
    if words > 0.05:                         # old words, circling
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(7):
            an = t * 1.5 + k * 0.898
            px, py = x + math.cos(an) * 140 * s, cy + math.sin(an) * 62 * s - 6 * s
            front = math.sin(an) > 0
            ln = (18 + 10 * (k % 3)) * s
            ctx.move_to(px - ln, py)
            ctx.curve_to(px - ln / 3, py - 9 * s, px + ln / 3, py + 9 * s, px + ln, py)
            setc(ctx, (0.93, 0.86, 1.0, (0.9 if front else 0.35) * words))
            ctx.set_line_width(5 * s)
            ctx.stroke()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(0.9 * a)


def release(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """The burden coming apart into petals and light. k = 0..1."""
    if k <= 0.001 or k >= 0.999:
        return
    rnd = random.Random(6)
    glow(ctx, x, y - 60 * s - k * 260 * s, (150 + 240 * k) * s, (1, 0.98, 0.86), 0.42 * math.sin(k * math.pi))
    for i in range(34):
        an = rnd.uniform(0, 6.283)
        d = rnd.uniform(40, 330) * s * (k ** 0.7)
        px = x + math.cos(an) * d * 1.1 + math.sin(t * 1.2 + i) * 14 * s
        py = y - 80 * s + math.sin(an) * d * 0.6 - k * rnd.uniform(160, 520) * s
        r = rnd.uniform(7, 13) * s
        al = math.sin(min(k * 1.15, 1) * math.pi) ** 0.7
        if i % 3 == 0:
            flower(ctx, px, py, r * 1.1 * (0.4 + k), t, al * 0.8, i)
        else:
            ctx.save()
            ctx.translate(px, py)
            ctx.rotate(t * 1.3 + i)
            ellipse(ctx, 0, 0, r, r * 0.5)
            setc(ctx, (1, 1, 0.95, 0.9 * al))
            ctx.fill()
            ctx.restore()


def fume(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Little puffs of steam and an anger mark over an angry head."""
    if a <= 0.01:
        return
    for k in range(3):
        f = (t * 0.9 + k / 3) % 1.0
        px, py = x + (k - 1) * 30 * s + math.sin(f * 5 + k) * 8 * s, y - f * 86 * s
        ellipse(ctx, px, py, (10 + 14 * f) * s, (8 + 11 * f) * s)
        setc(ctx, (1, 0.96, 0.9, 0.75 * a * (1 - f)))
        ctx.fill()
    p = 1 + 0.14 * math.sin(t * 9)
    ctx.save()
    ctx.translate(x + 62 * s, y + 8 * s)
    ctx.scale(p * s, p * s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for q in range(4):
        ctx.save()
        ctx.rotate(q * 1.5708)
        ctx.move_to(7, 20)
        ctx.curve_to(7, 10, 10, 7, 20, 7)
        setc(ctx, (1.0, 0.36, 0.30, a))
        ctx.set_line_width(6)
        ctx.stroke()
        ctx.restore()
    ctx.restore()


def dizzy(ctx, x, y, s=1.0, t=0.0, a=1.0):
    for k in range(3):
        an = t * 3.2 + k * 2.094
        px, py = x + math.cos(an) * 62 * s, y + math.sin(an) * 17 * s
        r = (13 + 4 * math.sin(an)) * s
        ctx.move_to(px, py - r)
        for j in range(1, 10):
            rr = r if j % 2 == 0 else r * 0.45
            ctx.line_to(px + math.sin(j * 0.6283) * rr, py - math.cos(j * 0.6283) * rr)
        ctx.close_path()
        setc(ctx, (1, 0.86, 0.35, a * (0.95 if math.sin(an) > 0 else 0.5)))
        ctx.fill()


def zzz(ctx, x, y, s=1.0, t=0.0, a=1.0):
    for k in range(3):
        f = (t * 0.33 + k / 3) % 1.0
        label(ctx, 'z', x + f * 46 * s + math.sin(f * 6) * 6 * s, y - f * 92 * s, (20 + 26 * f) * s, (0.90, 0.92, 1.0),
              'Kalam', a * math.sin(f * math.pi))


# ------------------------------------------------------------------ street set (side-on strip of night shops)
KINDS = ['house', 'chemist', 'house', 'house', 'house', 'house', 'bakery', 'jasmine', 'house', 'house', 'house',
         'house', 'house', 'tailor', 'chai', 'sweets', 'cinema', 'neem', 'house', 'house', 'house']
UNITS, LM = [], {}
_x = -720
for _i, _k in enumerate(KINDS):
    _w = {'cinema': 640, 'chemist': 600}.get(_k, 520)
    UNITS.append((_i, _x, _w, _k))
    LM.setdefault(_k, _x)
    _x += _w
WALLC = ['#4d4670', '#3f5578', '#614a66', '#3c5a66', '#5a5274', '#48507c']


def shutter(ctx, x, y, w, h, col='#68718a'):
    ctx.rectangle(x, y, w, h)
    ctx.set_source(lin_grad(0, y, 0, y + h, [(0, mix(col, '#0a0f2a', 0.1)), (1, mix(col, '#0a0f2a', 0.4))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    for k in range(1, int(h / 20)):
        ctx.move_to(x + 4, y + k * 20)
        ctx.line_to(x + w - 4, y + k * 20)
        setc(ctx, (0.08, 0.08, 0.2, 0.42))
        ctx.set_line_width(2.5)
        ctx.stroke()
    ctx.rectangle(x + w / 2 - 16, y + h - 26, 32, 16)
    fill_stroke(ctx, '#c9a23a', 2.5)


def board(ctx, x, y, w, h, col, txt, tcol='#fff3d6', size=58):
    ctx.rectangle(x, y, w, h)
    fill_stroke(ctx, col, 4)
    ctx.rectangle(x + 9, y + 9, w - 18, h - 18)
    setc(ctx, (1, 1, 1, 0.22))
    ctx.set_line_width(2.5)
    ctx.stroke()
    label(ctx, txt, x + w / 2, y + h / 2 + 2, size, tcol)


def lit_window(ctx, x, y, w, h, t, on=True, col=(1, 0.80, 0.42)):
    if on:
        glow(ctx, x + w / 2, y + h / 2, w * 1.9, col, 0.30)
    ctx.rectangle(x, y, w, h)
    if on:
        ctx.set_source(lin_grad(0, y, 0, y + h, [(0, col + (1,)), (1, (col[0], col[1] * 0.8, col[2] * 0.7, 1))]))
    else:
        setc(ctx, '#1b2148')
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.move_to(x + w / 2, y); ctx.line_to(x + w / 2, y + h)
    ctx.move_to(x, y + h * 0.45); ctx.line_to(x + w, y + h * 0.45)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.rectangle(x - 8, y + h, w + 16, 12)
    fill_stroke(ctx, '#8a86a8', 3)


def tree(ctx, x, y, s, t, seed=1):
    rnd = random.Random(seed)
    ctx.move_to(x - 36 * s, y)
    ctx.curve_to(x - 20 * s, y - 200 * s, x - 44 * s, y - 330 * s, x - 90 * s, y - 470 * s)
    ctx.line_to(x - 40 * s, y - 480 * s)
    ctx.curve_to(x - 10 * s, y - 400 * s, x + 6 * s, y - 400 * s, x + 50 * s, y - 520 * s)
    ctx.line_to(x + 92 * s, y - 500 * s)
    ctx.curve_to(x + 36 * s, y - 350 * s, x + 30 * s, y - 180 * s, x + 44 * s, y)
    ctx.close_path()
    fill_stroke(ctx, '#3a2c38', 4)
    for k in range(46):
        an, d = rnd.uniform(0, 6.283), rnd.random() ** 0.6
        px = x + math.cos(an) * d * 330 * s + math.sin(t * 0.7 + k) * 4
        py = y - 640 * s + math.sin(an) * d * 210 * s
        r = rnd.uniform(60, 110) * s
        ellipse(ctx, px, py, r, r * 0.74)
        setc(ctx, mix('#1c3f3a', '#2f6650', rnd.random() * (0.4 + 0.6 * (1 - d))))
        ctx.fill()
    for k in range(130):                     # feathery neem leaves catching the lamp
        an, d = rnd.uniform(0, 6.283), rnd.random() ** 0.5
        px = x + math.cos(an) * d * 360 * s + math.sin(t * 0.7 + k) * 5
        py = y - 640 * s + math.sin(an) * d * 240 * s
        ctx.move_to(px - 22 * s, py)
        ctx.curve_to(px - 6 * s, py - 12 * s, px + 8 * s, py - 10 * s, px + 24 * s, py + 5 * s)
        setc(ctx, (0.55, 0.80, 0.56, rnd.uniform(0.2, 0.65)))
        ctx.set_line_width(3.2 * s)
        ctx.stroke()
    ellipse(ctx, x, y + 4, 180 * s, 30 * s)          # round platform at the foot
    fill_stroke(ctx, '#77718f', 4)
    ctx.rectangle(x - 180 * s, y + 4, 360 * s, 34 * s)
    fill_stroke(ctx, '#5a5574', 4)


def facade(ctx, i, x0, w, kind, t):
    rnd = random.Random(i * 7 + 3)
    col = WALLC[i % 6]
    h = {'cinema': 740, 'jasmine': 0, 'neem': 0}.get(kind, rnd.uniform(500, 640))
    top = GY - h
    if h:
        ctx.rectangle(x0, top, w, h)
        ctx.set_source(lin_grad(0, top, 0, GY, [(0, mix(col, '#0a0f2a', 0.30)), (1, mix(col, '#0a0f2a', 0.08))]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(4)
        ctx.stroke()
        ctx.rectangle(x0 - 8, top - 20, w + 16, 24)
        fill_stroke(ctx, mix(col, '#ffffff', 0.14), 3.5)
        for k in range(5):                    # damp streaks
            sx = x0 + rnd.uniform(20, w - 20)
            ctx.move_to(sx, top + 6)
            ctx.line_to(sx + rnd.uniform(-6, 6), top + rnd.uniform(60, 190))
            setc(ctx, (0.04, 0.05, 0.16, 0.20))
            ctx.set_line_width(rnd.uniform(8, 22))
            ctx.stroke()
    if kind == 'house':
        dx = x0 + (50 if rnd.random() < 0.5 else w - 210)
        ctx.rectangle(dx, GY - 290, 160, 290)
        fill_stroke(ctx, mix(rnd.choice(['#7a4a3a', '#2f6a66', '#49558a', '#6a5a2c']), '#0a0f2a', 0.35), 4)
        ctx.move_to(dx + 80, GY - 290); ctx.line_to(dx + 80, GY)
        setc(ctx, LINE); ctx.set_line_width(3); ctx.stroke()
        for q in (-1, 1):
            ellipse(ctx, dx + 80 + q * 14, GY - 140, 5, 5)
            setc(ctx, '#d8b04a'); ctx.fill()
        ctx.rectangle(dx - 14, GY - 16, 188, 16)
        fill_stroke(ctx, '#77718f', 3)
        wx = x0 + (w - 200 if dx < x0 + w / 2 else 60)
        lit = rnd.random() < 0.45
        lit_window(ctx, wx, GY - 270, 140, 150, t, lit)
        if h > 560:
            for q in range(2):
                lit_window(ctx, x0 + 70 + q * (w - 280), top + 60, 120, 120, t, rnd.random() < 0.3)
        if rnd.random() < 0.6:                # pots by the door
            for q in range(2):
                px = dx + 190 + q * 62 if dx < x0 + w / 2 else dx - 60 - q * 62
                poly(ctx, [(px - 22, GY - 44), (px + 22, GY - 44), (px + 15, GY), (px - 15, GY)])
                fill_stroke(ctx, '#8f4f38', 3)
                for a in (-0.7, -0.2, 0.3, 0.8):
                    ctx.save()
                    ctx.translate(px, GY - 44)
                    ctx.rotate(a)
                    ellipse(ctx, 0, -34, 9, 34)
                    setc(ctx, mix('#2f6b45', '#1d4a36', rnd.random()))
                    ctx.fill()
                    ctx.restore()
    elif kind in ('chemist', 'tailor', 'sweets', 'bakery'):
        name, bc, tc = {'chemist': ('CHEMIST', '#e9efe6', '#1f7a4a'), 'tailor': ('TAILOR', '#7a2f3f', '#ffe6b8'),
                        'sweets': ('SWEETS', '#c9622a', '#fff0c8'), 'bakery': ('BAKERY', '#5a3a2a', '#ffd9a0')}[kind]
        board(ctx, x0 + 34, GY - 440, w - 68, 96, bc, name, tc)
        if kind == 'bakery':
            lit_window(ctx, x0 + 60, GY - 310, 250, 210, t, True, (1, 0.74, 0.36))
            for q in range(3):                # loaves on the sill
                ellipse(ctx, x0 + 110 + q * 74, GY - 122, 30, 17)
                fill_stroke(ctx, '#c98a45', 3)
            shutter(ctx, x0 + 350, GY - 300, 130, 300, '#6a5a50')
            for q in range(4):                # the warm smell, drifting out
                f = (t * 0.16 + q / 4) % 1.0
                bx, by = x0 + 190 + q * 30 - f * 250, GY - 330 - f * 260
                ctx.move_to(bx, by)
                ctx.curve_to(bx - 30, by - 30, bx + 24, by - 62, bx - 14, by - 100)
                setc(ctx, (1, 0.86, 0.62, 0.5 * math.sin(f * math.pi)))
                ctx.set_line_width(7)
                ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.stroke()
        else:
            shutter(ctx, x0 + 46, GY - 320, w - 92, 320)
        if kind == 'chemist':
            cx, cy = x0 + w - 6, GY - 520
            fl = 0.85 + 0.15 * math.sin(t * 19) * math.sin(t * 5.3)
            glow(ctx, cx, cy, 190, (0.35, 1.0, 0.6), 0.34 * fl)
            ctx.rectangle(cx - 48, cy - 48, 96, 96)
            fill_stroke(ctx, '#f2f7ee', 4)
            ctx.rectangle(cx - 12, cy - 36, 24, 72)
            ctx.rectangle(cx - 36, cy - 12, 72, 24)
            setc(ctx, (0.12, 0.72 * fl + 0.1, 0.38, 1))
            ctx.fill()
        if kind == 'tailor':                  # scissors painted on the shutter
            cx, cy = x0 + w / 2, GY - 175
            for q in (-1, 1):
                ctx.move_to(cx - 80, cy + q * 34)
                ctx.line_to(cx + 96, cy - q * 22)
                setc(ctx, (0.92, 0.90, 0.82, 0.8))
                ctx.set_line_width(9)
                ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.stroke()
                ellipse(ctx, cx - 104, cy + q * 44, 26, 18)
                setc(ctx, (0.85, 0.35, 0.32, 0.9))
                ctx.set_line_width(8)
                ctx.stroke()
        if kind == 'sweets':                  # striped awning
            for q in range(8):
                x1 = x0 + 30 + q * (w - 60) / 8
                poly(ctx, [(x1, GY - 344), (x1 + (w - 60) / 8, GY - 344), (x1 + (w - 60) / 8 + 10, GY - 286), (x1 - 10 + 10, GY - 286)])
                fill_stroke(ctx, '#d9862f' if q % 2 == 0 else '#f1e3c2', 3)
    elif kind == 'chai':
        lit_window(ctx, x0 + 60, top + 70, 120, 130, t, False)
        tea_stall(ctx, x0 + w / 2 + 10, GY + 62, 1.0, t)
    elif kind == 'cinema':
        ctx.rectangle(x0 + 50, top + 46, w - 100, 150)
        fill_stroke(ctx, '#7a2646', 4)
        label(ctx, 'CINEMA', x0 + w / 2, top + 122, 104, '#ffd870')
        for q in range(22):                   # chasing bulbs
            on = (q + int(t * 5)) % 3 == 0
            for yy in (top + 46, top + 196):
                bx = x0 + 60 + q * (w - 120) / 21
                if on:
                    glow(ctx, bx, yy, 30, (1, 0.85, 0.45), 0.6)
                ellipse(ctx, bx, yy, 8, 8)
                setc(ctx, '#ffe9a8' if on else '#8a6a3a')
                ctx.fill()
        for q in range(2):                    # posters
            px = x0 + 70 + q * 190
            ctx.rectangle(px, GY - 420, 150, 220)
            fill_stroke(ctx, ['#3a5f8f', '#8f5a3a'][q], 4)
            ellipse(ctx, px + 75, GY - 340, 34, 40)
            setc(ctx, (1, 0.86, 0.66, 0.75)); ctx.fill()
            ctx.rectangle(px + 22, GY - 262, 106, 16)
            setc(ctx, (1, 0.93, 0.7, 0.7)); ctx.fill()
        ctx.rectangle(x0 + w - 200, GY - 330, 150, 330)
        fill_stroke(ctx, '#2a2038', 4)
        ctx.rectangle(x0 + 30, GY - 160, w - 250, 14)
        fill_stroke(ctx, '#c9a23a', 3)
    elif kind == 'jasmine':
        for q, sd in ((0.25, 3), (0.8, 8)):   # dark garden trees behind the wall
            for k in range(8):
                rr = random.Random(sd * 10 + k)
                ellipse(ctx, x0 + w * q + rr.uniform(-110, 110), GY - 430 + rr.uniform(-90, 90), rr.uniform(70, 120), rr.uniform(60, 90))
                setc(ctx, mix('#16303a', '#234a48', rr.random()))
                ctx.fill()
        ctx.rectangle(x0, GY - 330, w, 330)
        ctx.set_source(lin_grad(0, GY - 330, 0, GY, [(0, '#6d6790'), (1, '#4a4670')]))
        ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
        for k in range(1, 6):
            ctx.move_to(x0, GY - 330 + k * 55); ctx.line_to(x0 + w, GY - 330 + k * 55)
            setc(ctx, (0.1, 0.1, 0.25, 0.25)); ctx.set_line_width(2.5); ctx.stroke()
        ctx.rectangle(x0 - 6, GY - 352, w + 12, 26)
        fill_stroke(ctx, '#8a86a8', 3.5)
        jasmine(ctx, x0 + 40, GY - 352, 1.0, t, 0.55, w=440, drop=250, seed=11)
    elif kind == 'neem':
        ctx.rectangle(x0, GY - 240, w, 240)
        fill_stroke(ctx, '#4f4a72', 4)
        ctx.rectangle(x0 - 6, GY - 262, w + 12, 24)
        fill_stroke(ctx, '#77718f', 3.5)
        tree(ctx, x0 + w / 2, GY + 44, 1.0, t)


def lamp_post(ctx, x, t, base=GY + 28, hgt=640, face=1):
    fl = 0.9 + 0.1 * math.sin(t * 23 + x) * math.sin(t * 7 + x * 0.3)
    hx, hy = x + face * 96, base - hgt + 14
    poly(ctx, [(hx - 34, hy + 12), (hx + 34, hy + 12), (hx + 250, base + 150), (hx - 250, base + 150)])
    ctx.set_source(lin_grad(0, hy, 0, base + 150, [(0, (1, 0.84, 0.5, 0.20 * fl)), (1, (1, 0.84, 0.5, 0.03))]))
    ctx.fill()
    pool(ctx, hx, base + 96, 270, 62, 0.30 * fl)
    ctx.rectangle(x - 7, base - hgt, 14, hgt)
    fill_stroke(ctx, '#2c2c3c', 3)
    ctx.rectangle(x - 13, base - 60, 26, 60)
    fill_stroke(ctx, '#3a3a4c', 3)
    ctx.move_to(x, base - hgt + 6)
    ctx.curve_to(x + face * 30, base - hgt - 22, x + face * 70, base - hgt - 16, hx, hy - 8)
    setc(ctx, '#2c2c3c'); ctx.set_line_width(9); ctx.stroke()
    poly(ctx, [(hx - 36, hy + 12), (hx + 36, hy + 12), (hx + 22, hy - 12), (hx - 22, hy - 12)])
    fill_stroke(ctx, '#3a3a4c', 3)
    glow(ctx, hx, hy + 14, 150, (1, 0.88, 0.55), 0.85 * fl)
    ellipse(ctx, hx, hy + 14, 24, 9)
    setc(ctx, (1, 0.97, 0.82, fl)); ctx.fill()


def street(ctx, x, y, sc, t=0.0, moon_w=None, moon_at=(0.74, 0.115)):
    x0, y0, x1, y1 = view(ctx)
    night_sky(ctx, t, moon_at, moon_w)
    skyline(ctx, GY)
    for i, ux, w, kind in UNITS:
        if ux + w + 420 > x0 and ux - 420 < x1:
            facade(ctx, i, ux, w, kind, t)
    ctx.rectangle(x0 - 5, GY, x1 - x0 + 10, 210)            # footpath
    ctx.set_source(lin_grad(0, GY, 0, GY + 210, [(0, '#55527a'), (1, '#3f3d62')]))
    ctx.fill()
    for k in range(int(x0 // 150) - 1, int(x1 // 150) + 2):
        ctx.move_to(k * 150, GY); ctx.line_to(k * 150 - 26, GY + 210)
        setc(ctx, (0.1, 0.1, 0.26, 0.38)); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(x0 - 5, GY + 92); ctx.line_to(x1 + 5, GY + 92)
    ctx.stroke()
    ctx.move_to(x0 - 5, GY); ctx.line_to(x1 + 5, GY)
    setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    for k in range(int(x0 // 90) - 1, int(x1 // 90) + 2):   # kerb
        ctx.rectangle(k * 90, GY + 210, 90, 30)
        setc(ctx, '#8d8aa6' if k % 2 else '#26263e'); ctx.fill()
    ctx.rectangle(x0 - 5, GY + 240, x1 - x0 + 10, max(y1 - GY - 235, 10))   # road
    ctx.set_source(lin_grad(0, GY + 240, 0, GY + 800, [(0, '#23233e'), (1, '#12122a')]))
    ctx.fill()
    for k in range(int(x0 // 300) - 1, int(x1 // 300) + 2):
        ctx.rectangle(k * 300, GY + 420, 150, 14)
        setc(ctx, (0.85, 0.82, 0.68, 0.35)); ctx.fill()
    for k in range(int((x0 - 400) // 780), int((x1 + 400) // 780) + 1):
        lamp_post(ctx, k * 780 + 330, t)


# ------------------------------------------------------------------ the big road, seen from the near footpath
GATE = (700, 860)            # x range of the opening to Kaalu's lane
FARY = 1090                  # foot of the far wall


def far_wall(ctx, xa, xb):
    ctx.rectangle(xa, 860, xb - xa, FARY - 860)
    ctx.set_source(lin_grad(0, 860, 0, FARY, [(0, '#5d5884'), (1, '#454168')]))
    ctx.fill()
    for k in range(1, 5):
        ctx.move_to(xa, 860 + k * 46); ctx.line_to(xb, 860 + k * 46)
        setc(ctx, (0.1, 0.1, 0.25, 0.22)); ctx.set_line_width(2); ctx.stroke()
    ctx.rectangle(xa, 846, xb - xa, 18)
    fill_stroke(ctx, '#8581a6', 3)
    ctx.move_to(xa, FARY); ctx.line_to(xb, FARY)
    setc(ctx, LINE); ctx.set_line_width(3.5); ctx.stroke()


def pillar(ctx, x, t, lamp=True):
    ctx.rectangle(x - 13, 818, 26, FARY - 818)
    fill_stroke(ctx, '#7a7598', 3)
    ctx.rectangle(x - 19, 806, 38, 14)
    fill_stroke(ctx, '#9692b4', 3)
    if lamp:
        glow(ctx, x, 786, 150, (1, 0.86, 0.55), 0.7)
        ellipse(ctx, x, 788, 15, 17)
        fill_stroke(ctx, '#fff0c4', 2.5)


def gate_front(ctx, x=0, y=0, s=1.0, t=0.0):
    """Wall and pillar to the right of the opening, drawn in front so a cat can walk in behind it."""
    far_wall(ctx, GATE[1], 1500)
    jasmine(ctx, 905, 850, 0.55, t, 0.3, w=330, drop=210, seed=4)
    pillar(ctx, GATE[1] + 4, t)


def truck(ctx, x, y, s=1.0, t=0.0, face=1, col='#d9622b', cab='#2f6fb2'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(face * s, s)
    poly(ctx, [(300, -150), (1050, -260), (1050, 30), (300, -92)])       # headlight beam
    ctx.set_source(lin_grad(300, 0, 1050, 0, [(0, (1, 0.93, 0.7, 0.42)), (1, (1, 0.93, 0.7, 0))]))
    ctx.fill()
    for k in range(5):                                                    # speed lines
        yy = -330 + k * 62
        ctx.move_to(-340, yy); ctx.line_to(-520 - 60 * (k % 2), yy)
        setc(ctx, (0.85, 0.88, 1, 0.22)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.rectangle(-320, -96, 640, 30)
    fill_stroke(ctx, '#1a1a26', 4)
    ctx.rectangle(-320, -400, 400, 306)                                   # painted cargo box
    ctx.set_source(lin_grad(0, -400, 0, -94, [(0, mix(col, '#ffffff', 0.12)), (1, mix(col, '#1a1030', 0.35))]))
    ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(-320, -400, 400, 44)
    fill_stroke(ctx, '#e9c03a', 4)
    ctx.rectangle(-320, -150, 400, 30)
    fill_stroke(ctx, '#2f8f7a', 4)
    for k in range(5):
        cx = -280 + k * 80
        poly(ctx, [(cx, -252), (cx + 30, -292), (cx + 60, -252), (cx + 30, -212)])
        fill_stroke(ctx, ['#f2e2b0', '#3f8fd0', '#e04a5a'][k % 3], 3)
        ellipse(ctx, cx + 30, -252, 9, 9)
        setc(ctx, '#e9c03a'); ctx.fill()
    for k in range(10):
        ellipse(ctx, -302 + k * 40, -378, 8, 8)
        setc(ctx, ['#e04a5a', '#2f8f7a'][k % 2]); ctx.fill()
    poly(ctx, [(96, -372), (236, -372), (300, -268), (312, -94), (96, -94)])   # cab
    fill_stroke(ctx, cab, 5)
    poly(ctx, [(150, -350), (228, -350), (280, -262), (150, -262)])
    fill_stroke(ctx, (0.75, 0.9, 1.0, 0.75), 4)
    ctx.rectangle(96, -402, 150, 30)
    fill_stroke(ctx, '#e04a5a', 4)
    for k in range(5):                                                    # tassels
        ctx.move_to(108 + k * 30, -372); ctx.line_to(108 + k * 30 + math.sin(t * 9 + k) * 5 - 8, -340)
        setc(ctx, '#e9c03a'); ctx.set_line_width(5); ctx.stroke()
    for wx in (-232, -130, 214):
        ellipse(ctx, wx, -62, 66, 66)
        fill_stroke(ctx, '#15151e', 5)
        ellipse(ctx, wx, -62, 30, 30)
        fill_stroke(ctx, '#8d8d9a', 4)
        for q in range(4):
            an = t * 16 + q * 0.785
            ctx.move_to(wx - math.cos(an) * 28, -62 - math.sin(an) * 28)
            ctx.line_to(wx + math.cos(an) * 28, -62 + math.sin(an) * 28)
            setc(ctx, '#4a4a58'); ctx.set_line_width(4); ctx.stroke()
    glow(ctx, 312, -128, 120, (1, 0.95, 0.7), 0.95)
    ellipse(ctx, 308, -128, 13, 20)
    setc(ctx, '#fff6cf'); ctx.fill()
    glow(ctx, -322, -120, 60, (1, 0.25, 0.2), 0.8)
    ctx.restore()


def bigroad(ctx, x, y, sc, t=0.0, lane_glow=0.5):
    x0, y0, x1, y1 = view(ctx)
    night_sky(ctx, t, moon_at=None, moon_w=(250, 520), moon_r=58)
    skyline(ctx, FARY - 200, par=0.0, hmin=260, hmax=520, seed=5)
    for k in range(9):                                    # trees behind the wall
        rr = random.Random(k)
        ellipse(ctx, 60 + k * 150 + rr.uniform(-30, 30), 850 + rr.uniform(-40, 10), rr.uniform(80, 120), rr.uniform(60, 90))
        setc(ctx, mix('#15303a', '#22484a', rr.random())); ctx.fill()
    far_wall(ctx, -400, GATE[0])
    ctx.rectangle(GATE[0], 872, GATE[1] - GATE[0], FARY - 872)          # the lane, glimpsed through the gate
    ctx.set_source(lin_grad(0, 872, 0, FARY, [(0, '#0c1030'), (1, '#262a55')]))
    ctx.fill()
    poly(ctx, [(GATE[0] + 10, FARY), (GATE[1] - 10, FARY), (GATE[0] + 100, 990), (GATE[0] + 62, 990)])
    setc(ctx, (0.45, 0.45, 0.68, 0.5)); ctx.fill()
    glow(ctx, GATE[0] + 52, 950, 70, (1, 0.8, 0.45), 0.5 * lane_glow)
    ctx.rectangle(GATE[0] + 40, 934, 24, 30)
    setc(ctx, (1, 0.84, 0.5, 0.9)); ctx.fill()
    for k in range(5):                                    # iron gate leaf, swung open
        bx = GATE[0] + 6 + k * 7
        ctx.move_to(bx, 880 + k * 3); ctx.line_to(bx, FARY - k * 2)
        setc(ctx, '#14142a'); ctx.set_line_width(3); ctx.stroke()
    pillar(ctx, GATE[0] - 4, t, lamp=False)
    gate_front(ctx, t=t)
    jasmine(ctx, 380, 850, 0.55, t, 0.3, w=300, drop=190, seed=14)
    ctx.rectangle(x0 - 5, FARY, x1 - x0 + 10, 62)                        # far footpath
    ctx.set_source(lin_grad(0, FARY, 0, FARY + 62, [(0, '#5a5780'), (1, '#44426a')]))
    ctx.fill()
    ctx.rectangle(x0 - 5, FARY + 54, x1 - x0 + 10, 12)
    setc(ctx, '#77749a'); ctx.fill()
    ctx.rectangle(x0 - 5, FARY + 66, x1 - x0 + 10, 560)                  # road
    ctx.set_source(lin_grad(0, FARY + 66, 0, 1716, [(0, '#2c2c4c'), (1, '#1c1c36')]))
    ctx.fill()
    for k in range(9):                                    # zebra crossing, slanting to the gate
        f = k / 9
        ya, yb = lerp(1690, 1172, f), lerp(1690, 1172, f + 0.062)
        xa, xb = lerp(250, 660, f), lerp(600, 900, f)
        xa2, xb2 = lerp(250, 660, f + 0.062), lerp(600, 900, f + 0.062)
        poly(ctx, [(xa, ya), (xb, ya), (xb2, yb), (xa2, yb)])
        setc(ctx, (0.9, 0.9, 0.86, 0.34)); ctx.fill()
    for k in range(int(x0 // 240) - 1, int(x1 // 240) + 2):
        if not (300 < k * 240 + 60 < 820):
            ctx.rectangle(k * 240, 1424, 130, 13)
            setc(ctx, (0.9, 0.86, 0.6, 0.5)); ctx.fill()
    rnd = random.Random(3)
    for k in range(60):                                    # worn tarmac
        px, py = rnd.uniform(-300, 1400), rnd.uniform(1170, 1690)
        ellipse(ctx, px, py, rnd.uniform(20, 70), rnd.uniform(3, 8))
        setc(ctx, (0.6, 0.62, 0.85, 0.05)); ctx.fill()
    lamp_post(ctx, 520, t, base=FARY + 30, hgt=470, face=-1)
    lamp_post(ctx, 1010, t, base=FARY + 30, hgt=470, face=-1)
    for k in range(int(x0 // 100) - 1, int(x1 // 100) + 2):              # near kerb
        ctx.rectangle(k * 100, 1700, 100, 34)
        setc(ctx, '#9895b2' if k % 2 else '#2a2a44'); ctx.fill()
    ctx.rectangle(x0 - 5, 1734, x1 - x0 + 10, max(y1 - 1730, 10))        # near footpath
    ctx.set_source(lin_grad(0, 1734, 0, 2300, [(0, '#55527a'), (1, '#35335a')]))
    ctx.fill()
    for k in range(int(x0 // 190) - 1, int(x1 // 190) + 3):
        ctx.move_to(k * 190, 1734); ctx.line_to(k * 190 - 90, 2300)
        setc(ctx, (0.1, 0.1, 0.26, 0.35)); ctx.set_line_width(3.5); ctx.stroke()
    ctx.move_to(x0, 1900); ctx.line_to(x1, 1900); ctx.stroke()
    pool(ctx, 330, 1850, 420, 110, 0.26)                    # pool of light where the cats wait


def nightwash(ctx, x, y, s=1.0, t=0.0, a=0.5):
    """Cool the stock alley down to moonlight, with a soft pool of light around the drum."""
    x0, y0, x1, y1 = view(ctx)
    ctx.rectangle(x0 - 5, y0 - 5, x1 - x0 + 10, y1 - y0 + 10)
    setc(ctx, (0.05, 0.07, 0.27, a))
    ctx.fill()
    glow(ctx, 330, 1500, 620, (0.62, 0.72, 1.0), 0.20)


def big_drum(ctx, x, y, s=1.0, t=0.0):
    ellipse(ctx, x + 20, y - 6, 150 * s, 26 * s)
    setc(ctx, (0.03, 0.03, 0.10, 0.45)); ctx.fill()
    drum(ctx, x, y, s)


PROPS.update(nightwash=nightwash, street=street, bigroad=bigroad, gatefront=gate_front, truck=truck, burden=burden, release=release,
             fume=fume, dizzy=dizzy, zzz=zzz, jasmine=jasmine, petals=petals, bigdrum=big_drum)

# the stock blue drum is only wanted in the flashback; everywhere else this episode places its own
STOCK_FG = {'flash'}
_fg_orig = E.foreground


def _foreground(ctx, tg):
    if EP.shot_at(tg).name in STOCK_FG:
        _fg_orig(ctx, tg)


E.foreground = _foreground

# ------------------------------------------------------------------ path-driven actor
_dh = A.draw_head


class Wk(Actor):
    """Actor on a path. Walks with leg phase tied to distance (no skating); posef can switch to sit/curl.
    Extra looks while walking: brows, smile, mood, mouth, limp, face."""

    def __init__(self, char, path, scale=CS, face=1, show=None, posef=None, limp=0.0, **kw):
        super().__init__(char, 'walk', scale=scale, **kw)
        self.path, self.face, self.show, self.posef, self.limp = path, face, show, posef, limp

    def draw(self, ctx, tl, tg, d, ep):
        if self.show and not (self.show[0] <= tl < self.show[1]):
            return
        x, y = self.path(tl, d)
        pose = self.posef(tl, d) if self.posef else 'walk'
        if pose != 'walk':
            self.at, self.pose, self.to = (x, y), pose, None
            return super().draw(ctx, tl, tg, d, ep)
        kw = {k: V(v, tl, d) for k, v in self.kw.items()}
        P = CAST[self.char]['pal']
        s = V(self.scale, tl, d) * CAST[self.char]['size']
        face = V(self.face, tl, d)
        ph = (x + 1.5 * y) * 0.044 / max(s, 0.05) * kw.pop('stride', 1.0)
        eye = kw.pop('eye', 1.0) * E.blink(tg, sum(map(ord, self.char)) % 7 * 0.37)
        mouth = max(ep.mouth(self.char, tg), kw.pop('mouth', 0.0))
        extra = {k: kw.pop(k) for k in ('brows', 'smile', 'mood') if k in kw}
        kw.pop('look', None)
        look = kw.pop('wlook', None)
        limp = V(self.limp, tl, d)

        def dh(c, P_, hx, hy, s_, eye_open=1.0, look_=(0, 0), mouth_=0.0, **k):
            k.update(extra)
            return _dh(c, P_, hx, hy, s_, eye_open, look or look_, mouth_, **k)
        ctx.save()
        if limp:
            ctx.translate(x, y)
            ctx.rotate(limp * 0.07 * math.sin(ph))
            ctx.translate(-x, -y + limp * 5 * abs(math.sin(ph)))
        A.draw_head = dh
        try:
            A.cat_walk(ctx, P, x, y, s, tg, phase=ph, face=face, mouth=mouth, eye_open=eye, **E._only(A.cat_walk, kw))
        finally:
            A.draw_head = _dh
        ctx.restore()


LK = lambda a, b, t0, t1, dy=0.0: lambda tl, d: (lerp(a, b, smooth((tl - t0) / (t1 - t0))), dy)


def lin(x0, v, y=FY, t0=0.0, t1=1e9):
    return lambda tl, d: (x0 + v * (min(max(tl, t0), t1) - t0), y)


def seg(a, b, t0, t1):
    return lambda tl, d: (lerp(a[0], b[0], smooth((tl - t0) / (t1 - t0))), lerp(a[1], b[1], smooth((tl - t0) / (t1 - t0))))


def St(name, **kw):
    """A shot on the night street."""
    st = kw.pop('st', {})
    back = [('street', 0, 0, 1, st)] + list(kw.pop('props_back', []))
    kw.setdefault('tint', NT)
    return EP.shot(name, props=False, puddle_on=False, props_back=back, **kw)


def Rd(name, trucks=(), front=(), **kw):
    """A shot on the big road. trucks: (t0, lane) with lane 'far' (heading left) or 'near' (heading right)."""
    back = [('bigroad', 0, 0, 1)]
    sfx = list(kw.pop('sfx', []))
    for k, (t0, lane) in enumerate(trucks):
        if lane == 'far':
            it = ('truck', (lambda t0: lambda tl, d: 1750 - (tl - t0) * 1150)(t0), 1345, 0.6,
                  dict(face=-1, col=['#3f8f6a', '#c94a5a'][k % 2], cab='#d9a02b'))
        else:
            it = ('truck', (lambda t0: lambda tl, d: -700 + (tl - t0) * 1500)(t0), 1640, 0.95,
                  dict(face=1, col=['#d9622b', '#7a4ab0'][k % 2]))
        back.append(it)
        sfx += [(t0 + 0.9, 'truck')] + ([(t0 + 0.5, 'horn')] if k % 2 == 0 else [])
    kw.setdefault('tint', NT)
    return EP.shot(name, props=False, puddle_on=False, props_back=back + list(kw.pop('props_back', [])),
                   props_front=list(front), sfx=sfx, **kw)


def Al(name, jas=0.35, pet=0.0, **kw):
    """A shot in the home alley at night, with the big blue drum and the jasmine on the wall."""
    back = [('nightwash', 0, 0, 1), ('jasmine', 6, 742, 1.0, dict(gl=jas, w=400, drop=560, seed=5, dense=1.25)),
            ('bigdrum', DRUM[0], DRUM[1], DRUM[2])] + list(kw.pop('props_back', []))
    front = list(kw.pop('props_front', []))
    if pet is not None and pet != 0.0:
        front.append(('petals', -100, 500, 1.0, dict(a=pet)))
    kw.setdefault('tint', AT)
    return EP.shot(name, puddle_on=False, wet=0.35, props_back=back, props_front=front, **kw)


# ------------------------------------------------------------------ staging
CH = LM['chemist']                           # chemist's shop spans CH .. CH + 600
K_AT = (CH + 430, FY)                        # Kaalu, dazed, under the green cross
W_AT, T_AT = (CH + 150, FY + 6), (CH - 30, FY + 16)
TS = CS * CAST['tiger']['size']              # Tiger's real scale on the street


def t_back(fx, dx=-8, up=112):
    """Where the burden rests on walking Tiger, given Tiger's path."""
    return (lambda tl, d: fx(tl, d)[0] + dx), (lambda tl, d: fx(tl, d)[1] - up * CS)


def kaalu_dazed(**k):
    kw = dict(look=(-0.2, 0.5), eye=0.5, brows=0.7, head_dy=10, tilt=lambda tl, d: 0.13 * math.sin(tl * 1.9),
              head_dx=lambda tl, d: 9 * math.sin(tl * 1.9 + 0.6))
    kw.update(k)
    return Actor('kaalu', 'sit', at=K_AT, scale=CS, **kw)


STARS = ('dizzy', K_AT[0], K_AT[1] - 330 * CS * 0.95, 0.9)

# -- 1. the corner
St('title', dur=6.6, music='intro', sfx=[(0.4, 'buzz'), (2.6, 'buzz')],
   cam=move((CH + 330, 1180, 0.92), (CH + 330, 1300, 1.08)), actors=[kaalu_dazed()], props_front=[STARS])
St('corner', lines=['n1'], pre=0.3, post=0.3, music='calm', sfx=[(0.2, 'footsteps'), (1.6, 'footsteps'), (3.4, 'buzz')],
   cam=move((CH + 250, 1330, 1.12), (CH + 290, 1380, 1.3)),
   actors=[Wk('tiger', seg((CH - 560, FY + 16), T_AT, 0.1, 4.0), stride=0.9),
           Wk('whisker', seg((CH - 380, FY + 6), W_AT, 0.1, 4.0), eye=0.6),
           kaalu_dazed()], props_front=[STARS])
St('dazed', lines=['n2a'], pre=0.2, post=0.3, music='sad',
   cam=move((K_AT[0], FY - 190, 2.0), (K_AT[0], FY - 200, 2.3)),
   actors=[kaalu_dazed()], props_front=[STARS])
Rd('road', lines=['n2b'], pre=0.3, post=0.3, music='tension', trucks=[(0.2, 'far'), (1.9, 'near'), (3.9, 'far'), (5.6, 'near')],
   cam=move((560, 1240, 1.0), (600, 1300, 1.12)))
St('stiff', lines=['n3a'], pre=0.2, post=0.2,
   cam=move((T_AT[0], FY - 100, 2.6), (T_AT[0], FY - 110, 3.0)),
   actors=[Actor('whisker', 'sit', at=W_AT, scale=CS, look=(0.7, 0.2), eye=0.6),
           Actor('tiger', 'sit', at=T_AT, scale=CS, look=(0.8, 0.1), mood='alert', brows=ease(0, -0.9, 0.3, 0.9),
                 fur_spiky=ease(0, 1.0, 0.3, 0.9), eye=ease(0.9, 0.7, 0.3, 0.9))])
# flashback in the home alley, washed out
EP.shot('flash', lines=['n3b'], pre=0.3, post=0.3, fade=True, tod='dusk', puddle_on=False, tint=(0.98, 0.9, 0.78),
        card='last week...', cam=move((760, 1500, 1.5), (800, 1540, 1.85), shake=0.25), sfx=[(1.2, 'thud'), (1.4, 'meow')],
        actors=[Actor('megh', 'sit', at=(330, 1500), look=(0.8, 0.2), eye=1.0, mood='alert', brows=0.5),
                Actor('mithu', 'sit', at=(470, 1470), look=(0.8, 0.2), eye=1.0, mood='alert', brows=0.5),
                Actor('tiger', 'sit', at=(960, 1700), scale=0.8, look=(-0.7, -0.5), eye=1.0, brows=0.9, fur_spiky=0.9,
                      head_dy=12, mood='alert', tilt=lambda tl, d: 0.03 * math.sin(tl * 30)),
                Actor('kaalu', 'sit', at=(760, 1740), scale=1.0, look=(0.8, 0.3), brows=-1.0, smile=0.9, eye=0.75,
                      paw_raise=ease(0, 1.0, 0.6, 1.3), head_dx=ease(0, 16, 0.6, 1.3),
                      mouth=lambda tl, d: 0.5 * abs(math.sin(tl * 6)) * (tl > 3.6))])
St('leave', lines=['t1'], pre=0.4, post=0.7, fade=True, music='tension',
   cam=move((T_AT[0] + 70, FY - 110, 2.1), (T_AT[0] + 90, FY - 110, 2.25)),
   actors=[Wk('whisker', seg(W_AT, (W_AT[0] + 170, W_AT[1]), 2.2, 4.0), eye=0.6,
              posef=lambda tl, d: 'sit' if tl < 2.2 else 'walk', look=(0.7, 0.2)),
           Actor('tiger', 'sit', at=T_AT, scale=CS, look=LK(0.8, -0.7, 0.9, 1.5), brows=-0.8, fur_spiky=0.7,
                 head_dy=-4, eye=0.75, tilt=-0.06)])
K2 = seg((K_AT[0] + 30, FY), (K_AT[0] + 400, FY), 2.6, 10.5)
St('side', lines=['n4'], pre=0.3, post=0.5, music='wise', sfx=[(3.2, 'footsteps'), (6.0, 'footsteps')],
   cam=FnCam(lambda tl, d: (K2(tl, d)[0] - 40, lerp(FY - 150, FY - 170, tl / d), lerp(1.45, 1.75, smooth(tl / 4)))),
   actors=[Wk('tiger', lambda tl, d: (T_AT[0] + 60, T_AT[1]), posef=lambda tl, d: 'sit', look=(0.8, 0.0), brows=-0.6,
              fur_spiky=0.5, eye=0.8),
           Wk('kaalu', K2, limp=1.0, eye=0.5, brows=0.6, tail_up=0.15, head_down=0.25,
              posef=lambda tl, d: 'sit' if tl < 2.4 else 'walk', look=(-0.6, 0.3), head_dy=10,
              tilt=lambda tl, d: 0.1 * math.sin(tl * 1.9)),
           Wk('whisker', lambda tl, d: (lerp(W_AT[0] + 170, K_AT[0] - 88, smooth(tl / 2.1)) if tl < 2.6 else K2(tl, d)[0] - 118,
                                        FY + 12), eye=0.6, smile=0.3, tail_up=0.8)],
   props_front=[('dizzy', K_AT[0] + 30, K_AT[1] - 300, 0.9, dict(a=ease(1, 0, 1.2, 2.4)))])

# -- 2. the big road
NK, NW, NT_ = (470, 1792), (352, 1806), (150, 1850)       # Kaalu, Whisker, Tiger on the near footpath
FK, FW = (770, 1128), (672, 1138)                         # at the gate
NS, FS = 0.86, 0.44
CR = (2.7, 8.0)
ksc = lambda tl, d: lerp(NS, FS, smooth((tl - CR[0]) / (CR[1] - CR[0])))
Rd('cross', lines=['n5'], pre=0.3, post=0.6, music='tension', trucks=[(0.1, 'near'), (1.1, 'far')],
   sfx=[(2.9, 'footsteps'), (4.6, 'footsteps'), (6.3, 'footsteps')],
   cam=FnCam(lambda tl, d: (lerp(500, 690, smooth((tl - 2.5) / 5.6)), lerp(1480, 1180, smooth((tl - 2.5) / 5.6)),
                            lerp(1.15, 1.75, smooth((tl - 2.5) / 5.6)))),
   actors=[Wk('kaalu', seg(NK, FK, *CR), scale=ksc, limp=1.0, eye=0.55, brows=0.6, tail_up=0.15, head_down=0.2),
           Wk('whisker', seg(NW, FW, *CR), scale=ksc, eye=0.7, smile=0.3, tail_up=0.8),
           Actor('tiger', 'sit', at=NT_, scale=NS, look=(0.7, -0.7), brows=-0.7, eye=0.8)])
GCAM = (790, 1010, 2.7)


def k_in(tl, d):
    if tl < 2.2:
        k = smooth((tl - 0.7) / 1.5)
        return (lerp(FK[0], 800, k), lerp(FK[1], 1087, k))
    return (lerp(800, 1010, smooth((tl - 2.2) / 2.6)), 1087)


Rd('gate', lines=['n6'], pre=0.4, post=0.9, music='calm', cam=move(GCAM, (800, 1005, 3.0)),
   actors=[Wk('kaalu', k_in, scale=FS, limp=1.0, eye=0.55, tail_up=0.15, head_down=0.2),
           Wk('whisker', seg(FW, (540, 1150), 4.6, 7.0), scale=FS, face=lambda tl, d: 1 if tl < 4.6 else -1,
              posef=lambda tl, d: 'sit' if tl < 4.6 else 'walk', look=(0.8, -0.1), eye=0.6, smile=0.4, tail_up=0.8)],
   front=[('gatefront', 0, 0, 1)])

# -- 3. the long walk home
BK, JS = LM['bakery'], LM['jasmine']
V1 = 118.0
WP1 = lin(BK - 330, V1, FY + 6)
TP1 = lin(BK - 330 - 215, V1, FY + 16)
bx, by = t_back(TP1)
St('silent', lines=['n7'], pre=0.4, post=0.4, fade=True, music='none', sfx=[(0.5, 'footsteps'), (3.5, 'footsteps'), (6.5, 'footsteps')],
   st=dict(moon_w=(JS + 250, 690)),
   cam=FnCam(lambda tl, d: (WP1(tl, d)[0] - 60, lerp(1250, 1330, smooth(tl / d)), lerp(1.12, 1.4, smooth(tl / d)))),
   actors=[Wk('tiger', TP1, brows=ease(-0.3, -1.0, 2, 8), head_down=0.22, tail_up=0.2, eye=0.75),
           Wk('whisker', WP1, eye=0.55, smile=0.3, tail_up=0.8)],
   props_front=[('burden', bx, by, ease(0.14, 0.42, 1.0, 8.5), dict(a=ease(0, 1, 0.8, 2.6), words=0.6)),
                ('fume', lambda tl, d: bx(tl, d) + 104, lambda tl, d: by(tl, d) - 78, 0.8, dict(a=ease(0, 1, 5.5, 7.5)))])
WP2 = lin(LM['house'] + 4500, 96, FY + 6)
TP2 = lin(LM['house'] + 4500 - 205, 96, FY + 16)
bx2, by2 = t_back(TP2)
RCAM = lambda fx, z0, z1: FnCam(lambda tl, d: (fx(tl, d)[0] - 95, FY - 150, lerp(z0, z1, smooth(tl / d))), shake=0.12)
St('rant1', lines=['t2'], pre=0.2, gap=0.4, post=0.2, music='playful', cam=RCAM(WP2, 1.7, 1.9),
   actors=[Wk('tiger', TP2, brows=-1.0, mood='alert', tail_up=1.0, eye=0.95),
           Wk('whisker', WP2, eye=0.5, smile=0.35, tail_up=0.8)],
   props_front=[('burden', bx2, by2, 0.45, dict(words=1.0)),
                ('fume', lambda tl, d: bx2(tl, d) + 104, lambda tl, d: by2(tl, d) - 78, 0.8)])
WP3 = lin(LM['house'] + 5560, 96, FY + 6)
TP3 = lin(LM['house'] + 5560 - 205, 96, FY + 16)
bx3, by3 = t_back(TP3)
St('rant2', lines=['t3'], pre=0.2, post=0.3, cam=RCAM(WP3, 1.9, 1.6),
   actors=[Wk('tiger', TP3, brows=-1.0, mood='alert', tail_up=1.0, eye=0.95),
           Wk('whisker', WP3, eye=0.5, smile=0.35, tail_up=0.8)],
   props_front=[('burden', bx3, by3, ease(0.47, 0.52), dict(words=1.0)),
                ('fume', lambda tl, d: bx3(tl, d) + 104, lambda tl, d: by3(tl, d) - 78, 0.8)])
PX0, PX1 = LM['tailor'] + 60, LM['neem'] + 420
WP4 = lambda tl, d: (lerp(PX0, PX1, tl / d), FY + 6)
TP4 = lambda tl, d: (lerp(PX0, PX1, tl / d) - 215, FY + 16)
bx4, by4 = t_back(TP4)
St('past', lines=['n8'], pre=0.2, post=0.4, sfx=[(0.5, 'footsteps'), (3, 'footsteps'), (5.5, 'footsteps'), (8, 'footsteps'), (10.5, 'footsteps')],
   cam=FnCam(lambda tl, d: (WP4(tl, d)[0] - 20, 1290, lerp(0.98, 1.08, tl / d))),
   actors=[Wk('tiger', TP4, brows=-1.0, mood='alert', tail_up=1.0, eye=0.95, stride=0.62,
              mouth=lambda tl, d: 0.75 * abs(math.sin(tl * 8.3)) * (0.5 + 0.5 * math.sin(tl * 1.7) ** 2)),
           Wk('whisker', WP4, eye=0.5, smile=0.35, tail_up=0.8, stride=0.62)],
   props_front=[('burden', bx4, by4, ease(0.52, 0.62), dict(words=1.0)),
                ('fume', lambda tl, d: bx4(tl, d) + 104, lambda tl, d: by4(tl, d) - 78, 0.8)])

# -- 4. home: the old blue drum
DRUM = (285, 1975, 1.75)
LID = DRUM[1] - 210 * DRUM[2]                # 1607.5
WL = (252, LID + 8)                          # Whisker curled on the lid
TL_ = (428, LID + 6)                         # Tiger sitting on the lid
TG = (690, 1880)                             # Tiger on the ground beside the drum
WSC, TSC, TGS = 0.66, 0.86, 0.95
T_BUR = (TG[0] - 4, TG[1] - 262 * TGS * 0.68)


def climb(tl, d):
    if tl < 1.2:
        return (lerp(880, 560, tl / 1.2), 1890)
    if tl < 2.0:
        k = smooth((tl - 1.2) / 0.8)
        return (lerp(560, 300, k), lerp(1890, LID + 8, k) - math.sin(k * math.pi) * 150)
    if tl < 5.3:
        return (WL[0] + 30 + 46 * math.cos((tl - 2.0) * 2.1), LID + 8 + 5 * math.sin((tl - 2.0) * 2.1))
    return WL


Al('climb', lines=['n9'], pre=0.3, post=1.3, fade=True, music='calm', sfx=[(1.25, 'whoosh'), (2.0, 'thud')],
   cam=move((470, 1480, 1.25), (430, 1500, 1.5)),
   actors=[Wk('whisker', climb, scale=lambda tl, d: lerp(0.8, WSC, smooth((tl - 1.2) / 0.8)),
              face=lambda tl, d: -1 if tl < 2.0 else (-1 if math.sin((tl - 2.0) * 2.1) > 0 else 1),
              posef=lambda tl, d: 'walk' if tl < 5.3 else 'curl', eye=0.5, tail_up=0.7, head_down=lambda tl, d: 0.3 * (2.2 < tl < 5.3),
              head_lift=0.0),
           Actor('tiger', 'sit', at=TG, scale=TGS, look=(-0.8, -0.6), brows=-0.7, fur_spiky=0.4, eye=0.9,
                 mouth=lambda tl, d: 0.35 * abs(math.sin(tl * 5)) * (tl < 4.5))],
   props_front=[('burden', T_BUR[0], T_BUR[1], 0.7, dict(words=0.8))])
WCLOSE = (WL[0] - 40, LID - 70, 2.5)
Al('setdown', lines=['w1', 'w1b'], pre=0.7, gap=0.9, post=1.0, music='wise', sfx=[(0.3, 'bell')],
   cam=move((WL[0] - 20, LID - 60, 2.1), WCLOSE),
   actors=[Actor('whisker', 'curl', at=WL, scale=WSC, eye=ease(0.0, 0.55, 0.3, 1.0), head_lift=ease(0, 0.7, 0.3, 1.1),
                 look=(0.8, 0.1), smile=0.45, eye_open_r=ease(0.0, 0.2, 0.3, 1.0))])
# what Tiger walked past: the moon, the jasmine, the bakery
MW = (JS + 250, 690)
TPM = lambda tl, d: (lerp(BK + 40, JS + 470, tl / d), FY + 16)
bxm, bym = t_back(TPM)


def missed_cam(tl, d):
    a, b, c = (JS + 250, 800, 1.8), (JS + 260, 1330, 1.75), (BK + 230, 1330, 1.6)
    k1, k2 = smooth((tl - 1.6) / 2.0), smooth((tl - 4.0) / 2.4)
    p = tuple(lerp(a[i], b[i], k1) for i in range(3))
    return tuple(lerp(p[i], c[i], k2) for i in range(3))


St('missed', lines=['n11a'], pre=0.3, post=0.4, fade=True, music='sad', st=dict(moon_w=MW), cam=FnCam(missed_cam),
   props_front=[('petals', JS - 100, 1150, 1.0, dict(a=0.8, n=16, w=700, h=560, seed=3))])
St('carry', lines=['n11b'], pre=0.3, post=0.5, st=dict(moon_w=MW), sfx=[(0.4, 'footsteps'), (3.2, 'footsteps')],
   cam=FnCam(lambda tl, d: (TPM(tl, d)[0] + 40, FY - 170, lerp(1.5, 1.9, smooth(tl / d)))),
   actors=[Wk('tiger', TPM, brows=-1.0, head_down=0.3, tail_up=0.15, eye=0.7, stride=0.9)],
   props_front=[('burden', bxm, bym, ease(0.6, 0.8), dict(words=1.0))])
Rd('asleep', lines=['n12'], pre=0.4, post=0.6, fade=True, music='calm', cam=move((800, 1020, 2.5), (806, 1030, 3.0)),
   actors=[Actor('kaalu', 'curl', at=(806, 1092), scale=0.40, smile=0.5)],
   front=[('gatefront', 0, 0, 1), ('zzz', 770, 1030, 0.5)])
DUO = (350, LID - 130, 1.95)
Al('week', lines=['t4', 't5'], pre=0.5, gap=1.0, post=0.6, fade=True, music='calm', jas=0.4,
   cam=move((360, LID - 110, 1.75), DUO),
   actors=[Actor('whisker', 'curl', at=WL, scale=WSC, eye=0.45, eye_open_r=0.15, head_lift=0.55, look=(0.8, -0.1), smile=0.5),
           Actor('tiger', 'sit', at=TL_, scale=TSC, look=LK(-0.2, -0.8, 3.0, 3.8), brows=0.6, eye=0.9,
                 head_dy=ease(10, 0, 3.0, 3.8), tail=1.0)],
   props_front=[('burden', TL_[0] + 6, TL_[1] - 262 * TSC * 0.68, 0.62, dict(words=0.5, a=0.9))])
Al('open', lines=['w3', 'w3b'], pre=0.4, gap=1.0, post=1.0, music='wise', jas=0.45,
   cam=move(WCLOSE, (WCLOSE[0], WCLOSE[1], 2.8)),
   actors=[Actor('whisker', 'curl', at=WL, scale=WSC, eye=ease(0.45, 0.0, 8.8, 10.2), eye_open_r=0.0, head_lift=ease(0.55, 0.2, 8.9, 10.3),
                 look=(0.8, -0.1), smile=0.6)])
BUR0 = (TL_[0] + 6, TL_[1] - 262 * TSC * 0.68)
REL = (6.2, 10.8)                            # when the burden comes apart (seconds into the shot)
rk = lambda tl, d: min(max((tl - REL[0]) / (REL[1] - REL[0]), 0), 1)
Al('letgo', lines=['n13'], pre=0.5, post=2.0, music='reveal', jas=ease(0.45, 1.0, 5.5, 10.5), pet=ease(0, 0.9, 7.5, 10.8),
   sfx=[(REL[0] + 0.2, 'chime')],
   cam=FnCam(lambda tl, d: (lerp(TL_[0] - 10, 380, smooth((tl - 5.6) / 5.2)), lerp(LID - 190, LID - 260, smooth((tl - 5.6) / 5.2)),
                            lerp(2.5, 1.55, smooth((tl - 5.6) / 5.2)))),
   actors=[Actor('whisker', 'curl', at=WL, scale=WSC, smile=0.6),
           Actor('tiger', 'sit', at=TL_, scale=TSC, look=(0, 0.4), brows=ease(0.6, 0, 4, 7), eye=ease(0.9, 0.12, 1.5, 4.0),
                 smile=ease(0, 0.8, 7.5, 10.5), head_dy=ease(8, -4, 7, 10.5), paw_raise=ease(0, 0.0), tail=1.0)],
   props_front=[('burden', BUR0[0], lambda tl, d: BUR0[1] - 150 * rk(tl, d) ** 1.5, lambda tl, d: 0.62 * (1 - 0.35 * rk(tl, d)),
                 dict(words=ease(0.9, 0.0, 4.2, 6.6), a=lambda tl, d: 0.9 * (1 - smooth(rk(tl, d) * 2.2)))),
                ('release', BUR0[0], BUR0[1], 1.0, dict(k=rk))])
Al('jasmine', lines=['n14'], pre=0.6, post=1.4, music='finale', jas=1.0, pet=0.9,
   cam=move((250, 1080, 1.9), (400, 1330, 1.38)),
   actors=[Actor('whisker', 'curl', at=WL, scale=WSC, smile=0.6),
           Actor('tiger', 'sit', at=TL_, scale=TSC, look=(-0.5, -0.9), eye=ease(0.3, 0.75, 1, 3), smile=1.0, head_dy=-8,
                 tilt=-0.08, tail=1.0)])
Al('end', lines=['w4'], pre=0.8, post=3.5, jas=1.0, pet=0.8, cam=move((430, 1260, 1.3), (450, 1230, 1.18)),
   actors=[Actor('whisker', 'curl', at=WL, scale=WSC, smile=0.6, talk=False),
           Actor('tiger', 'curl', at=(TL_[0] + 20, TL_[1] + 2), scale=0.8, smile=0.8)])
