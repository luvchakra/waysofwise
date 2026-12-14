"""Episode 34: Every Day Is a Good Day (happiness).
Everything episode-specific lives here so shared framework code is untouched:
Tiger's kinked tail, the big blue drum the cats sit on, the stripe of sunlight (beam, lit band, dust motes),
Whisker's stretched paw, thought bubbles with icons (rat, spring, running, open door, big cat), neem branch with
Chhotu the sparrow, Mithu's crate, tea steam, the tea boy's pour, Sultan's window painting, the 'road of when'
painting, and sounds chirp / chime / pop / purr."""
import math, random
import cairo
import numpy as np
import whisker.art as A
import whisker.engine as E
import whisker.score as SC
from whisker.engine import *

S = SPOTS
EP = Episode(
    id='ep34', title='Every Day Is a Good Day',
    nugget='Stop, and notice the sun on your paw.',
    nugget_sub="Happiness isn't waiting at the end of “I'll be happy when.” It's in the ordinary things "
               "you step over on the way.",
    source='Zen master Yunmen, and Tao Te Ching, chapter 80', tod='morning', rain=False, seed=34)

EP.lines([
    ('n1', 'narrator', 'Tiger wanted to find out what happiness was, and went around the alley, asking.'),
    ('k1', 'kaalu', "I'll be happy when I catch the big rat behind the bakery."),
    ('m1', 'megh', "I'll be happy when winter is over."),
    ('b1', 'bruno', 'When my leg stops aching.'),
    ('s1', 'sultan', 'When the door opens.'),
    ('mi1', 'mithu', "When I'm big!"),
    ('n2', 'narrator', 'Tiger carried the answers back to the blue drum, puzzled.'),
    ('t1', 'tiger', "Everyone's happiness is somewhere else, Whisker. After the rat. After winter. After the door. Nobody has it now."),
    ('n3', 'narrator', 'Whisker was lying in a thin stripe of sunlight, washing one front paw.'),
    ('t3', 'tiger', 'And you? When will you be happy?'),
    ('w1', 'whisker', 'I was. Just now.'),
    ('t4', 'tiger', 'Just now? Why? What was it?'),
    ('w2', 'whisker', 'The sun moved onto my paw.'),
    ('t5', 'tiger', "That's it?"),
    ('w3a', 'whisker', 'That is a great deal.'),
    ('w4', 'whisker', 'Then you came up the drum, talking. That was another one, and it is not yet noon.'),
    ('t6', 'tiger', 'But those are just... ordinary things.'),
    ('w5', 'whisker', "Yes. That is where it's kept."),
    ('w6', 'whisker', 'The others have put their happiness at the end of a when. It is a long road.'),
    ('w7', 'whisker', 'Kaalu will catch his rat, and by evening, he will want a bigger one.'),
    ('t7', 'tiger', 'So how do I get it?'),
    ('w8', 'whisker', "You don't get it. You notice it. Sit."),
    ('n4', 'narrator', 'Tiger sat. For a while, there was nothing.'),
    ('n5', 'narrator', 'Then, slowly, there was the warmth under four paws. The smell of ginger tea.'),
    ('n6', 'narrator', "A sparrow in the neem tree. Mithu asleep in the crate, one ear twitching. Whisker's side, rising and falling."),
    ('n7', 'narrator', "Something in Tiger's chest loosened, like a knot coming undone."),
    ('t8', 'tiger', 'Oh.'),
    ('w9', 'whisker', 'Mm.'),
    ('t9', 'tiger', 'It was here already.'),
    ('w10', 'whisker', 'It usually is.'),
    ('n8', 'narrator', 'That evening, Megh asked whether Tiger had found out what happiness was.'),
    ('t10', 'tiger', "Yes. It's the sun on your paw. You just have to be there when it arrives."),
])

# ================================================================ framework patches (this process only)
E.foreground = lambda ctx, t: None          # the stock front drum is replaced by this episode's big drum

# -- Tiger's tail has a kink (since story 15)
_tail0 = A._tail


def _bez(p0, p1, p2, p3, n=12):
    out = []
    for i in range(n + 1):
        u = i / n
        a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def _tail(ctx, P, pts, width, s):
    if P is not A.TIGER:
        return _tail0(ctx, P, pts, width, s)
    pl = _bez(*pts[:4])
    if len(pts) > 4:
        pl += _bez(pts[3], *pts[4:7])[1:]
    k = int(len(pl) * 0.66)
    px, py = pl[k]
    # direction just before the kink, then the tip turns sharply
    dx, dy = px - pl[k - 2][0], py - pl[k - 2][1]
    ang = math.atan2(dy, dx) + 1.25
    L = sum(math.hypot(pl[i + 1][0] - pl[i][0], pl[i + 1][1] - pl[i][1]) for i in range(k, len(pl) - 1))
    tip = (px + math.cos(ang) * L, py + math.sin(ang) * L)
    path = pl[:k + 1] + [tip]
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_MITER)

    def trace():
        ctx.move_to(*path[0])
        for p in path[1:]:
            ctx.line_to(*p)
    for col, w in ((P['line'], width + 8 * s), (P['body'], width)):
        trace()
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    ctx.set_dash([10 * s, 18 * s])
    trace()
    setc(ctx, P['stripe'])
    ctx.set_line_width(width * 0.9)
    ctx.stroke()
    ctx.set_dash([])


A._tail = _tail

# -- ear twitch for a sleeping (curled) cat
TW = [0.0]
_head0 = A.draw_head


def _head(ctx, P, hx, hy, s, *a, **k):
    if TW[0]:
        k['twitch'] = max(k.get('twitch', 0.0), TW[0])
    return _head0(ctx, P, hx, hy, s, *a, **k)


A.draw_head = _head

# -- extra sounds
_sfx0 = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR = SC.SR
    r = self.rng
    if name == 'chirp':
        tt = 0.0
        for k in range(int(r.integers(3, 6))):
            m = int(0.075 * SR); tm = np.arange(m) / SR
            f0 = r.uniform(3300, 4300)
            ph = 2 * np.pi * np.cumsum(f0 * (1 + 0.35 * np.sin(np.pi * tm / 0.075))) / SR
            self.add(self.sfx, t + tt, np.sin(ph) * np.sin(np.pi * tm / 0.075) ** 2, 0.03)
            tt += r.uniform(0.1, 0.2)
    elif name == 'chime':
        for j, (f, dl) in enumerate(((SC.hz('P', 1), 0.0), (SC.hz('S', 2), 0.22), (SC.hz('G', 2), 0.5))):
            m = int(3.2 * SR); tm = np.arange(m) / SR
            sgl = (np.sin(2 * np.pi * f * tm) + 0.35 * np.sin(2 * np.pi * f * 2.01 * tm) * np.exp(-tm * 3)) * np.exp(-tm * 1.6)
            self.add(self.sfx, t + dl, sgl * np.minimum(tm / 0.01, 1), 0.035)
    elif name == 'pop':
        m = int(0.11 * SR); tm = np.arange(m) / SR
        ph = 2 * np.pi * np.cumsum(520 + 700 * tm / 0.11) / SR
        self.add(self.sfx, t, np.sin(ph) * np.exp(-tm * 28), 0.07)
    elif name == 'purr':
        m = int(3.5 * SR); tm = np.arange(m) / SR
        n = SC.lp(r.standard_normal(m), 260)
        am = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 24 * tm)) * 0.9
        breath = 0.6 + 0.4 * np.sin(2 * np.pi * 0.42 * tm)
        self.add(self.sfx, t, n * am * breath * np.sin(np.pi * tm / 3.5) ** 0.7, 0.22)
    else:
        _sfx0(self, t, name)


SC.Mix.sfx_at = _sfx


# ================================================================ helpers
def lin(a, b, t0, t1):
    return lambda tl, d: lerp(a, b, min(max((tl - t0) / (t1 - t0), 0), 1))


def sm(a, b, t0, t1):
    return lambda tl, d: lerp(a, b, smooth((tl - t0) / (t1 - t0)))


def catp(ctx, x, y, s=1.0, t=0.0, char='tiger', pose='sit', sy=1.0, face=1, phase=None, twitch=0.0, **kw):
    """A cat as a prop (so x/y/scale can be animated and it can sit inside paintings)."""
    P = E.CAST[char]['pal']
    s2 = s * E.CAST[char]['size']
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, sy)
    ctx.translate(-x, -y)
    TW[0] = twitch
    if pose == 'sit':
        cat_sit(ctx, P, x, y, s2, t, **kw)
    elif pose == 'curl':
        cat_curl(ctx, P, x, y, s2, t, **kw)
    else:
        cat_walk(ctx, P, x, y, s2, t, phase=t * 7 if phase is None else phase, face=face, **kw)
    TW[0] = 0.0
    ctx.restore()


# ---------------------------------------------------------------- the big blue drum
DX, DBASE, DS = 310, 1910, 2.1
LIDY = DBASE - 210 * DS          # 1469
LRX, LRY = 120 * DS, 26 * DS


def bigdrum(ctx, x=0, y=0, s=1.0, t=0.0, warm=0.0):
    drum(ctx, DX, DBASE, DS)
    ellipse(ctx, DX, LIDY, LRX, LRY)
    fill_stroke(ctx, mix('#2f6fa8', '#ffffff', 0.2 + 0.1 * warm), 5)
    ellipse(ctx, DX, LIDY + 3, LRX * 0.9, LRY * 0.8)
    setc(ctx, mix('#2f6fa8', '#ffffff', 0.08 + 0.12 * warm))
    ctx.fill()
    rnd = random.Random(3)
    for _ in range(7):
        a, rr = rnd.uniform(0, 6.28), rnd.uniform(0.2, 0.85)
        setc(ctx, '#9a5a2c', 0.3)
        ellipse(ctx, DX + math.cos(a) * LRX * rr, LIDY + math.sin(a) * LRY * rr, rnd.uniform(4, 12), rnd.uniform(2, 5))
        ctx.fill()
    ctx.arc(DX, LIDY - 6, LRX * 0.96, math.pi * 1.08, math.pi * 1.45)
    ctx.save()
    ctx.restore()
    ctx.new_path()


# ---------------------------------------------------------------- the stripe of sunlight
SL = 0.6      # the beam leans this much to the right as it rises


def stripe(ctx, x, y=0, s=1.0, t=0.0, w=60, a=1.0, beam=1.0, motes=1.0):
    """x = centre of the lit band on the drum lid; w = its width."""
    if a <= 0.01:
        return
    a = a * min(1.0, 80.0 / w) ** 0.62
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_ADD)
    top, y0 = 250, LIDY + 46
    dxx = (y0 - top) * SL
    poly(ctx, [(x - w / 2 - 26, y0), (x + w / 2 - 26, y0), (x + w / 2 + dxx + w * 0.5, top), (x - w / 2 + dxx, top)])
    ctx.set_source(lin_grad(x, y0, x + dxx, top, [(0, (1, 0.84, 0.5, 0.2 * a * beam)), (0.6, (1, 0.88, 0.58, 0.1 * a * beam)),
                                                  (1, (1, 0.9, 0.6, 0.0))]))
    ctx.fill()
    ctx.save()
    ellipse(ctx, DX, LIDY, LRX, LRY)
    ctx.clip()
    poly(ctx, [(x - w / 2 + 30, LIDY - 62), (x + w / 2 + 30, LIDY - 62), (x + w / 2 - 34, LIDY + 62), (x - w / 2 - 34, LIDY + 62)])
    setc(ctx, (1, 0.78, 0.4, 0.4 * a))
    ctx.fill()
    ctx.restore()
    rnd = random.Random(7)
    for k in range(34):
        u, v0, sp = rnd.random(), rnd.random(), 0.5 + rnd.random()
        v = (v0 + t * 0.018 * sp) % 1
        yy = lerp(y0 - 30, top + 200, v)
        xx = x + (y0 - yy) * SL + (u - 0.5) * (w + 20) + math.sin(t * 0.6 + k) * 7
        tw = 0.45 + 0.55 * math.sin(t * 1.2 + k * 2.1)
        setc(ctx, (1, 0.95, 0.75, 0.55 * a * beam * motes * max(tw, 0) * (1 - v * 0.6)))
        ellipse(ctx, xx, yy, 2.4, 2.4)
        ctx.fill()
    ctx.restore()


def sunwash(ctx, x=0, y=0, s=1.0, t=0.0, a=1.0):
    """Soft warm bloom (the moment everything is noticed)."""
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_ADD)
    ctx.set_source(rad_grad(x, y, 10, 520 * s, [(0, (1, 0.8, 0.45, 0.3 * a)), (0.5, (1, 0.75, 0.4, 0.12 * a)), (1, (1, 0.7, 0.4, 0))]))
    ctx.paint()
    ctx.restore()


def wpaw(ctx, x, y, s=1.0, t=0.0, ext=1.0, lift=0.0, spread=0.0):
    """Whisker's front paw reaching out to the left from the chest at (x, y)."""
    P = A.WHISKER
    L = (40 + 52 * ext) * s
    ang = lift * 0.95
    tx, ty = x - L * math.cos(ang), y + 5 * s - L * math.sin(ang)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for col, w in ((P['line'], 31 * s), (P['white'], 24 * s)):
        ctx.move_to(x, y)
        ctx.curve_to(x - L * 0.4, y - 6 * s, tx + L * 0.3, ty - 4 * s, tx, ty)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    ellipse(ctx, tx - 2 * s, ty, (17 + 3 * spread) * s, (13 + 2 * spread) * s)
    fill_stroke(ctx, P['white'], 3.2 * s, P['line'])
    for k in (-1, 0, 1):
        ctx.move_to(tx - (12 + 2 * spread) * s, ty + k * (5 + 2 * spread) * s)
        ctx.line_to(tx - (4) * s, ty + k * 4.5 * s)
        setc(ctx, P['line'])
        ctx.set_line_width(1.8 * s)
        ctx.stroke()


# ---------------------------------------------------------------- thought bubbles
def rat(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(34, -6)
    ctx.curve_to(60, -4, 62, -34 + math.sin(t * 3) * 4, 82, -30)
    setc(ctx, '#d99a9a')
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.move_to(-46, -6)
    ctx.curve_to(-30, -40, 30, -44, 40, -6)
    ctx.close_path()
    fill_stroke(ctx, '#8a8790', 3, (0.2, 0.18, 0.22))
    ellipse(ctx, -22, -30, 9, 10)
    fill_stroke(ctx, '#e8a8a8', 2.5, (0.2, 0.18, 0.22))
    ellipse(ctx, -34, -15, 3, 3)
    setc(ctx, '#151515')
    ctx.fill()
    ellipse(ctx, -47, -8, 3.5, 3)
    setc(ctx, '#e88a8a')
    ctx.fill()
    for k in (-1, 1):
        ctx.move_to(-44, -9)
        ctx.line_to(-58, -9 + k * 6)
        setc(ctx, (0.2, 0.18, 0.22))
        ctx.set_line_width(1.2)
        ctx.stroke()
    ctx.restore()


def _icon(ctx, kind, t):
    if kind == 'rat':
        rat(ctx, 0, 22, 1.0, t)
    elif kind == 'bigrat':
        rat(ctx, -4, 34, 1.55, t)
    elif kind == 'spring':
        for k in range(10):
            a = k / 10 * 6.283 + t * 0.4
            ctx.move_to(-18 + math.cos(a) * 26, -14 + math.sin(a) * 26)
            ctx.line_to(-18 + math.cos(a) * 38, -14 + math.sin(a) * 38)
        setc(ctx, '#f2a51a')
        ctx.set_line_width(5)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        ellipse(ctx, -18, -14, 21, 21)
        fill_stroke(ctx, '#ffd23a', 2.5, (0.5, 0.3, 0.05))
        ctx.move_to(34, 44)
        ctx.curve_to(30, 28, 38, 18, 34, 6)
        setc(ctx, '#4f8a3a')
        ctx.set_line_width(4)
        ctx.stroke()
        for k in range(5):
            a = k / 5 * 6.283
            ellipse(ctx, 34 + math.cos(a) * 9, 4 + math.sin(a) * 9, 7, 7)
            setc(ctx, '#f08aa8')
            ctx.fill()
        ellipse(ctx, 34, 4, 5, 5)
        setc(ctx, '#ffe07a')
        ctx.fill()
    elif kind == 'run':
        cat_walk(ctx, A.BRUNO, 0, 46, 0.36, t, phase=t * 13, run=1, face=1, tail_up=0.9)
    elif kind == 'door':
        poly(ctx, [(-34, -46), (30, -46), (30, 46), (-34, 46)])
        ctx.set_source(lin_grad(0, -46, 0, 46, [(0, '#fff3c0'), (1, '#ffc95a')]))
        ctx.fill_preserve()
        setc(ctx, (0.3, 0.18, 0.1))
        ctx.set_line_width(3)
        ctx.stroke()
        op = 0.55 + 0.1 * math.sin(t * 1.5)
        poly(ctx, [(30, -46), (30 + 40 * op, -56), (30 + 40 * op, 54), (30, 46)])
        fill_stroke(ctx, '#8a4a2c', 3, (0.3, 0.18, 0.1))
        ellipse(ctx, 30 + 30 * op, 4, 3.5, 3.5)
        setc(ctx, '#e8c23a')
        ctx.fill()
        setc(ctx, '#6aa84a')
        ctx.rectangle(-34, 36, 64, 10)
        ctx.fill()
    elif kind == 'big':
        cat_sit(ctx, A.MITHU, 0, 52, 0.47, t, look=(0, -0.1), smile=0.6)
        for sx, sy in ((-50, -30), (52, -20)):
            ctx.move_to(sx, sy - 9)
            ctx.line_to(sx + 3, sy - 3); ctx.line_to(sx + 9, sy); ctx.line_to(sx + 3, sy + 3)
            ctx.line_to(sx, sy + 9); ctx.line_to(sx - 3, sy + 3); ctx.line_to(sx - 9, sy); ctx.line_to(sx - 3, sy - 3)
            ctx.close_path()
            setc(ctx, '#f2b21a')
            ctx.fill()


def bubble(ctx, x, y, s=1.0, t=0.0, kind='rat', a=1.0, tail=(-1, 1), glow=0.0, bob=1.0):
    """Thought bubble. a = pop-in 0..1. tail = direction of the little trailing circles."""
    if a <= 0.02:
        return
    k = a * (1 + 0.18 * math.sin(min(a, 1) * math.pi))
    y = y + math.sin(t * 1.4 + x * 0.01) * 5 * s * bob
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s * k, s * k)
    if glow:
        ctx.set_source(rad_grad(0, 0, 40, 190, [(0, (1, 0.92, 0.7, 0.5 * glow)), (1, (1, 0.9, 0.6, 0))]))
        ctx.paint()
    ln = (0.3, 0.26, 0.3)
    for i, (d, r) in enumerate(((118, 13), (146, 8))):
        ellipse(ctx, tail[0] * d * 0.72, tail[1] * d * 0.72, r, r)
        fill_stroke(ctx, (1, 1, 1, 0.96), 3, ln)
    blobs = [(0, 0, 84, 64), (-58, -22, 44, 38), (-64, 22, 40, 34), (56, -26, 46, 38), (62, 22, 42, 34),
             (0, -44, 50, 34), (-4, 44, 52, 30)]
    for bx, by, rx, ry in blobs:
        ellipse(ctx, bx, by, rx + 3, ry + 3)
        setc(ctx, ln)
        ctx.fill()
    for bx, by, rx, ry in blobs:
        ellipse(ctx, bx, by, rx, ry)
        setc(ctx, (1, 1, 1, 1))
        ctx.fill()
    ctx.save()
    ctx.scale(0.92, 0.92)
    _icon(ctx, kind, t)
    ctx.restore()
    ctx.restore()


def minis(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """The five answers, bobbing along above Tiger."""
    for i, kd in enumerate(('rat', 'spring', 'run', 'door', 'big')):
        bx = x + (i - 2) * 80 * s + math.sin(t * 1.1 + i) * 6
        by = y - (abs(i - 2) * -16 + 40) * s + math.sin(t * 1.7 + i * 1.3) * 9
        bubble(ctx, bx, by, 0.4 * s, t + i, kd, a=a, tail=(0, 0), bob=0)


# ---------------------------------------------------------------- neem branch + Chhotu the sparrow
def sparrow(ctx, x, y, s=1.0, t=0.0, face=-1, hop=0.0, sing=0.0):
    ctx.save()
    ctx.translate(x, y - abs(math.sin(hop * math.pi)) * 16 * s)
    ctx.scale(face * s, s)
    ln = (0.25, 0.15, 0.1)
    for lx in (-4, 6):
        ctx.move_to(lx, -6)
        ctx.line_to(lx + 2, 4)
        setc(ctx, '#b0703a')
        ctx.set_line_width(2.4)
        ctx.stroke()
    poly(ctx, [(-18, -20), (-44, -12), (-40, -24)])
    fill_stroke(ctx, '#7a5234', 2.2, ln)
    ellipse(ctx, 0, -22, 24, 18)
    fill_stroke(ctx, '#c9a27a', 2.5, ln)
    ctx.move_to(-18, -28)
    ctx.curve_to(-8, -40, 12, -34, 10, -20)
    ctx.curve_to(0, -14, -12, -16, -18, -28)
    fill_stroke(ctx, '#8a5a34', 2.2, ln)
    hb = math.sin(t * 2.3) * 1.5 - sing * 3
    ellipse(ctx, 20, -38 + hb, 14, 13)
    fill_stroke(ctx, '#a8703c', 2.5, ln)
    ellipse(ctx, 22, -33 + hb, 9, 6)
    setc(ctx, '#efe2cc')
    ctx.fill()
    op = sing * 5
    poly(ctx, [(32, -40 + hb - op), (44, -37 + hb), (32, -34 + hb + op)])
    fill_stroke(ctx, '#3a2a20', 1.5, ln)
    ellipse(ctx, 24, -41 + hb, 2.6, 2.6)
    setc(ctx, '#111')
    ctx.fill()
    ctx.restore()


_LEAVES = None


def neem(ctx, x=0, y=0, s=1.0, t=0.0, bird=1.0, hop=0.0, sing=0.0, lit=0.0):
    """Neem branch leaning in over the right-hand wall. Chhotu perches at BIRD."""
    global _LEAVES
    ln = (0.22, 0.14, 0.08)
    limbs = [((1090, 600), (980, 640), (900, 740), (790, 770)), ((960, 668), (930, 600), (880, 560), (830, 548)),
             ((900, 735), (880, 800), (850, 850), (800, 880)), ((1000, 640), (1020, 560), (990, 500), (960, 470))]
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, (p0, p1, p2, p3) in enumerate(limbs):
        for col, w in ((ln, 22 if i == 0 else 12), ('#7a5236', 15 if i == 0 else 7)):
            ctx.move_to(*p0)
            ctx.curve_to(*p1, *p2, *p3)
            setc(ctx, col)
            ctx.set_line_width(w)
            ctx.stroke()
    if _LEAVES is None:
        rnd = random.Random(11)
        _LEAVES = []
        for (p0, p1, p2, p3) in limbs:
            for q in _bez(p0, p1, p2, p3, 9)[2:]:
                for _ in range(7):
                    _LEAVES.append((q[0] + rnd.uniform(-62, 62), q[1] + rnd.uniform(-58, 50), rnd.uniform(0, 3.14),
                                    rnd.uniform(15, 24), rnd.choice(['#3f7a34', '#57953f', '#6fae4c', '#2f6230', '#86bd58']),
                                    rnd.uniform(0, 6)))
    for lx, ly, la, ll, col, ph in _LEAVES:
        if (lx - BIRD[0]) ** 2 + (ly - (BIRD[1] - 26)) ** 2 < 50 ** 2:
            continue
        ctx.save()
        ctx.translate(lx + math.sin(t * 1.1 + ph) * 3, ly + math.cos(t * 0.9 + ph) * 2)
        ctx.rotate(la + math.sin(t * 1.3 + ph) * 0.08)
        ctx.move_to(-ll, 0)
        ctx.curve_to(-ll * 0.3, -ll * 0.36, ll * 0.5, -ll * 0.3, ll, 0)
        ctx.curve_to(ll * 0.5, ll * 0.3, -ll * 0.3, ll * 0.36, -ll, 0)
        setc(ctx, mix(col, '#fff2a0', 0.25 * lit))
        ctx.fill_preserve()
        setc(ctx, (0.1, 0.25, 0.1, 0.55))
        ctx.set_line_width(1.5)
        ctx.stroke()
        ctx.restore()
    if bird:
        sparrow(ctx, BIRD[0], BIRD[1], 1.0, t, face=-1, hop=hop, sing=sing)


BIRD = (812, 768)


# ---------------------------------------------------------------- Mithu's crate
CRATE = (958, 1560)


def mcrate(ctx, x, y, s=1.0, t=0.0, kitten=1.0, twitch=0.0, sy=1.0):
    w, h = 176 * s, 128 * s
    ln = (0.2, 0.13, 0.08)
    ctx.rectangle(x - w / 2, y - h, w, h)
    fill_stroke(ctx, '#4a321e', 4, ln)
    for k in range(5):
        ctx.move_to(x - w / 2 + 8, y - h + 8 + k * h / 5)
        ctx.line_to(x + w / 2 - 8, y - h + 8 + k * h / 5)
    setc(ctx, (0.25, 0.16, 0.09, 0.8))
    ctx.set_line_width(3)
    ctx.stroke()
    rnd = random.Random(4)
    for _ in range(16):
        sx = x + rnd.uniform(-w / 2 + 10, w / 2 - 10)
        ctx.move_to(sx, y - 4)
        ctx.line_to(sx + rnd.uniform(-22, 22) * s, y - rnd.uniform(10, 26) * s)
    setc(ctx, '#d9b866')
    ctx.set_line_width(3 * s)
    ctx.stroke()
    if kitten:
        catp(ctx, x + 14 * s, y - 6 * s, 0.62 * s, t, char='mithu', pose='curl', twitch=twitch, sy=sy, smile=0.4)
    for sx in (-1, 1):
        ctx.rectangle(x + sx * (w / 2 - 9 * s) - 9 * s, y - h - 4, 18 * s, h + 8)
        fill_stroke(ctx, '#b98a5a', 3.5, ln)
    ctx.rectangle(x - w / 2 - 4, y - 24 * s, w + 8, 24 * s)
    fill_stroke(ctx, '#a5774a', 3.5, ln)
    ctx.rectangle(x - w / 2 - 4, y - h - 6, w + 8, 16 * s)
    fill_stroke(ctx, '#b98a5a', 3.5, ln)


# ---------------------------------------------------------------- tea steam, the tea boy's pour
def steam(ctx, x, y, s=1.0, t=0.0, a=1.0, drift=-0.5):
    ctx.save()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(7):
        ph = (t * 0.16 + k / 7) % 1
        for j in range(10):
            u0, u1 = j / 10, (j + 1) / 10
            f0, f1 = ph * 0.3 + u0 * 0.7, ph * 0.3 + u1 * 0.7
            def pt(f):
                return (x + (k - 3) * 9 * s + math.sin(f * 7 + k * 1.7 + t * 0.8) * (10 + 46 * f) * s + drift * f * f * 260 * s,
                        y - f * 330 * s)
            ctx.move_to(*pt(f0))
            ctx.line_to(*pt(f1))
            setc(ctx, (1, 0.98, 0.94, 0.3 * a * (1 - f1) * math.sin(min(f1 * 6, 1) * 1.57)))
            ctx.set_line_width((7 + 20 * f1) * s)
            ctx.stroke()
    ctx.restore()


def pour(ctx, x, y, s=1.0, t=0.0, flow=1.0, fill=1.0):
    """Steel bowl at (x, y) with water poured from a tumbler held by a small hand."""
    ln = (0.2, 0.14, 0.12)
    E.PROPS['bowl'](ctx, x, y, s, t, water=1.0 if fill > 0.2 else 0.0)
    jx, jy = x + 92 * s, y - 250 * s
    # arm + hand
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for col, w in ((ln, 40 * s), ('#a86a42', 33 * s)):
        ctx.move_to(jx + 190 * s, jy - 150 * s)
        ctx.line_to(jx + 26 * s, jy - 8 * s)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    poly(ctx, [(jx + 150 * s, jy - 160 * s), (jx + 260 * s, jy - 250 * s), (jx + 300 * s, jy - 200 * s), (jx + 190 * s, jy - 110 * s)])
    fill_stroke(ctx, '#d84b3a', 3, ln)
    # tumbler tilted
    tilt = -0.95 * flow - 0.15
    ctx.save()
    ctx.translate(jx, jy)
    ctx.rotate(tilt)
    poly(ctx, [(-30 * s, -44 * s), (30 * s, -44 * s), (24 * s, 44 * s), (-24 * s, 44 * s)])
    ctx.set_source(lin_grad(-30 * s, 0, 30 * s, 0, [(0, '#8a9096'), (0.3, '#f2f4f6'), (0.6, '#b8bec4'), (1, '#6c7278')]))
    ctx.fill_preserve()
    setc(ctx, ln)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.restore()
    for k in range(4):
        ellipse(ctx, jx + (10 + k * 3) * s, jy + (-20 + k * 13) * s, 9 * s, 7 * s)
        fill_stroke(ctx, '#a86a42', 2.5, ln)
    if flow > 0.05:
        lipx, lipy = jx - 50 * s, jy - 10 * s
        for col, w in (((0.75, 0.9, 1.0, 0.85), 9 * s * flow), ((1, 1, 1, 0.8), 3 * s * flow)):
            ctx.move_to(lipx, lipy)
            ctx.curve_to(lipx - 34 * s, lipy + 20 * s, x - 2 * s + math.sin(t * 9) * 2, lipy + 120 * s, x + math.sin(t * 11) * 2, y - 36 * s)
            setc(ctx, col)
            ctx.set_line_width(w)
            ctx.stroke()
        for k in range(3):
            f = (t * 1.6 + k / 3) % 1
            ellipse(ctx, x, y - 33 * s, (8 + 40 * f) * s, (2 + 8 * f) * s)
            setc(ctx, (1, 1, 1, 0.7 * (1 - f)))
            ctx.set_line_width(2)
            ctx.stroke()
        for k in range(5):
            f = (t * 2.2 + k * 0.21) % 1
            ellipse(ctx, x + (k - 2) * 12 * s * f * 2, y - 40 * s - math.sin(f * 3.14) * 34 * s, 3 * s, 3 * s)
            setc(ctx, (0.85, 0.95, 1, 0.8 * (1 - f)))
            ctx.fill()


def breath(ctx, x, y, s=1.0, t=0.0):
    """A little puff of cold-morning breath."""
    f = (t * 0.45) % 1
    for k in range(3):
        setc(ctx, (1, 1, 1, 0.3 * (1 - f)))
        ellipse(ctx, x - f * 40 * s - k * 9 * s, y - f * 18 * s - k * 4 * s, (8 + 16 * f) * s, (6 + 10 * f) * s)
        ctx.fill()


def bandage(ctx, x, y, s=1.0, t=0.0):
    ctx.rectangle(x - 15 * s, y - 16 * s, 30 * s, 26 * s)
    fill_stroke(ctx, '#f2ead8', 2.5 * s, (0.3, 0.25, 0.2))
    for k in (-1, 1):
        ctx.move_to(x - 15 * s, y - 3 * s + k * 6 * s)
        ctx.line_to(x + 15 * s, y - 3 * s + k * 6 * s - 4 * s)
    setc(ctx, (0.6, 0.55, 0.5))
    ctx.set_line_width(1.6 * s)
    ctx.stroke()


# ---------------------------------------------------------------- Sultan behind his window (full-frame painting)
def sultanwin(ctx, x=0, y=0, s=1.0, t=0.0, talk=0.0):
    ln = (0.28, 0.2, 0.14)
    ctx.rectangle(-200, -200, 1480, 2320)
    ctx.set_source(lin_grad(0, 0, 0, 1920, [(0, '#f2c964'), (1, '#dba445')]))
    ctx.fill()
    rnd = random.Random(21)
    for _ in range(26):
        setc(ctx, rnd.choice(['#f8dc8c', '#cf9838', '#e9b852']), 0.4)
        ellipse(ctx, rnd.uniform(0, 1080), rnd.uniform(0, 1920), rnd.uniform(30, 120), rnd.uniform(14, 50))
        ctx.fill()
    L, R, T, B = 250, 850, 640, 1400
    # frame
    ctx.rectangle(L - 46, T - 46, R - L + 92, B - T + 92)
    fill_stroke(ctx, '#fbf4e2', 6, ln)
    # interior
    ctx.rectangle(L, T, R - L, B - T)
    ctx.set_source(lin_grad(L, T, R, B, [(0, '#2c4a52'), (1, '#16282e')]))
    ctx.fill()
    ctx.save()
    ctx.rectangle(L, T, R - L, B - T)
    ctx.clip()
    # warm lamp inside + curtain
    ctx.set_source(rad_grad(R - 90, T + 120, 10, 360, [(0, (1, 0.8, 0.45, 0.55)), (1, (1, 0.7, 0.4, 0))]))
    ctx.paint()
    for k in range(5):
        xx = L + k * 34
        ctx.move_to(xx, T)
        ctx.curve_to(xx + 26 + math.sin(t * 0.8 + k) * 3, T + 250, xx - 6, T + 520, xx + 14, B)
        ctx.line_to(xx - 40, B)
        ctx.line_to(xx - 40, T)
        ctx.close_path()
        setc(ctx, '#b8405a' if k % 2 else '#9c3049')
        ctx.fill()
    # cushion + Sultan
    ellipse(ctx, 560, B - 6, 250, 54)
    fill_stroke(ctx, '#c9a23a', 4, ln)
    cat_sit(ctx, A.SULTAN, 560, B - 30, 1.5, t, look=(-0.7, 0.45), mouth=talk, brows=0.0, head_dx=-8,
            eye_open=E.blink(t, 0.4))
    # glass: cool film + reflections
    ctx.rectangle(L, T, R - L, B - T)
    setc(ctx, (0.75, 0.9, 1.0, 0.13))
    ctx.fill()
    for (a0, wv, al) in ((0, 70, 0.22), (150, 26, 0.16), (420, 110, 0.12)):
        poly(ctx, [(L + a0 + 180, T), (L + a0 + 180 + wv, T), (L + a0 + wv - 240, B), (L + a0 - 240, B)])
        setc(ctx, (1, 1, 1, al))
        ctx.fill()
    # fog of breath on the glass
    f = 0.6 + 0.4 * math.sin(t * 1.3)
    ctx.set_source(rad_grad(505, 1128, 4, 70 + 26 * f, [(0, (1, 1, 1, 0.42 * f)), (1, (1, 1, 1, 0))]))
    ctx.paint()
    ctx.restore()
    # muntins
    setc(ctx, '#fbf4e2')
    ctx.rectangle(548 - 9, T, 18, B - T)
    ctx.fill()
    ctx.rectangle(L, 900 - 9, R - L, 18)
    ctx.fill()
    setc(ctx, ln)
    ctx.set_line_width(3)
    ctx.rectangle(548 - 9, T, 18, B - T)
    ctx.stroke()
    ctx.rectangle(L, 900 - 9, R - L, 18)
    ctx.stroke()
    ctx.rectangle(L, T, R - L, B - T)
    ctx.set_line_width(5)
    ctx.stroke()
    # latch (locked)
    ctx.rectangle(548 - 16, 1150, 32, 60)
    fill_stroke(ctx, '#c9a23a', 3, ln)
    # outer sill
    poly(ctx, [(L - 80, B + 46), (R + 80, B + 46), (R + 110, B + 100), (L - 110, B + 100)])
    fill_stroke(ctx, '#e9dcc0', 5, ln)
    ctx.rectangle(L - 110, B + 100, R - L + 220, 26)
    fill_stroke(ctx, '#c9b894', 5, ln)
    # flower pot on the sill
    px, py = R + 20, B + 50
    poly(ctx, [(px - 34, py - 50), (px + 34, py - 50), (px + 24, py), (px - 24, py)])
    fill_stroke(ctx, '#c4623a', 4, ln)
    for k in range(7):
        ang = -math.pi / 2 + (k - 3) * 0.3 + math.sin(t * 1.3 + k) * 0.05
        ctx.move_to(px, py - 50)
        ctx.line_to(px + math.cos(ang) * 64, py - 50 + math.sin(ang) * 64)
        setc(ctx, '#3f7a3a')
        ctx.set_line_width(8)
        ctx.stroke()
        ellipse(ctx, px + math.cos(ang) * 68, py - 50 + math.sin(ang) * 68, 10, 10)
        setc(ctx, '#f29a1a' if k % 2 else '#e8c22a')
        ctx.fill()


# ---------------------------------------------------------------- the road of 'when' (full-frame painting)
def _road(u):
    y = lerp(1960, 905, u ** 0.82)
    x = 540 + 170 * math.sin(u * 5.2) * (1 - u) ** 0.7 + 95 * u
    hw = lerp(330, 9, u ** 0.7)
    return x, y, hw


def whenroad(ctx, x=0, y=0, s=1.0, t=0.0, dusk=0.0):
    ctx.rectangle(-200, -200, 1480, 2320)
    top, mid, hor = mix('#3f6f9f', '#3a2f5e', dusk), mix('#9fc6d9', '#8a5f95', dusk), mix('#ffe9bf', '#f5a878', dusk)
    ctx.set_source(lin_grad(0, 0, 0, 905, [(0, top), (0.62, mid), (1, hor)]))
    ctx.fill()
    # the far sun the road runs towards
    ctx.set_source(rad_grad(636, 905, 10, 420, [(0, (1, 0.95, 0.75, 0.95)), (0.3, (1, 0.85, 0.55, 0.5)), (1, (1, 0.8, 0.5, 0))]))
    ctx.paint()
    if dusk > 0.3:
        rnd = random.Random(5)
        for _ in range(40):
            sx, sy = rnd.uniform(0, 1080), rnd.uniform(0, 620)
            setc(ctx, (1, 1, 0.9, dusk * (0.4 + 0.4 * math.sin(t * 2 + sx))))
            ellipse(ctx, sx, sy, 2.2, 2.2)
            ctx.fill()
    # hills
    for i, (base, amp, col) in enumerate(((905, 70, '#a9b88a'), (960, 55, '#8fa878'), (1040, 40, '#7d9a6a'))):
        ctx.move_to(-10, 1930)
        for k in range(0, 56):
            xx = k * 20
            ctx.line_to(xx, base - amp * (0.5 + 0.5 * math.sin(xx * 0.006 + i * 2.1)) + (20 if abs(xx - 640) < 120 and i == 0 else 0))
        ctx.line_to(1090, 1930)
        ctx.close_path()
        setc(ctx, mix(col, '#4a4470', dusk * 0.75))
        ctx.fill()
    ctx.rectangle(-10, 1100, 1100, 840)
    ctx.set_source(lin_grad(0, 1040, 0, 1920, [(0, mix('#7d9a6a', '#4a4470', dusk * 0.75)), (1, mix('#5f8052', '#35315a', dusk * 0.75))]))
    ctx.fill()
    # road
    us = [i / 60 for i in range(61)]
    left = [(_road(u)[0] - _road(u)[2], _road(u)[1]) for u in us]
    right = [(_road(u)[0] + _road(u)[2], _road(u)[1]) for u in us]
    poly(ctx, left + right[::-1])
    ctx.set_source(lin_grad(0, 1920, 0, 905, [(0, mix('#e9d3aa', '#b79ab0', dusk * 0.7)), (1, mix('#fff3d6', '#f2c9a8', dusk * 0.6))]))
    ctx.fill()
    for pts in (left, right):
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        setc(ctx, (0.35, 0.28, 0.2, 0.55))
        ctx.set_line_width(4)
        ctx.stroke()
    # milestones sliding past (the road never ends)
    for k in range(9):
        u = ((k / 9 - t * 0.012) % 1) ** 1.6
        rx_, ry_, hw = _road(u)
        sc = hw / 330
        if sc < 0.03:
            continue
        mx = rx_ + hw * 1.12
        ctx.rectangle(mx - 20 * sc, ry_ - 70 * sc, 40 * sc, 70 * sc)
        fill_stroke(ctx, '#f4efe2', 3 * sc + 0.5, (0.3, 0.25, 0.2))
        ctx.rectangle(mx - 20 * sc, ry_ - 70 * sc, 40 * sc, 22 * sc)
        setc(ctx, '#e0b23a')
        ctx.fill()


def roadcat(ctx, u, y=0, s=1.0, t=0.0, char='kaalu', pose='walk', **kw):
    rx_, ry_, hw = _road(u)
    sc = hw / 330 * 1.9 * s
    setc(ctx, (0, 0, 0, 0.18))
    ellipse(ctx, rx_, ry_, 120 * sc, 18 * sc)
    ctx.fill()
    catp(ctx, rx_, ry_, sc, t, char=char, pose=pose, **kw)


def roadbubble(ctx, u, dx=0, s=1.0, t=0.0, kind='rat', a=1.0, lift=1.0):
    rx_, ry_, hw = _road(u)
    sc = lerp(1.25, 0.6, u) * s
    bubble(ctx, rx_ + dx * sc, ry_ - 190 * sc * lift, sc, t, kind, a=a, tail=(0, 0), glow=1.0)


PROPS.update(catp=catp, bigdrum=bigdrum, stripe=stripe, sunwash=sunwash, wpaw=wpaw, bubble=bubble, minis=minis, neem=neem,
             mcrate=mcrate, steam=steam, pour=pour, breath=breath, bandage=bandage, sultanwin=sultanwin,
             whenroad=whenroad, roadcat=roadcat, roadbubble=roadbubble, rat=rat)


# ================================================================ staging
BASE = dict(puddle_on=False, wet=0.3)
T_AT, W_AT, CS = (160, 1482), (395, 1486), 0.72
PAW = (359, 1477)
TWO = (310, 1330, 2.05)
WCLOSE = (330, 1395, 3.0)
TCLOSE = (205, 1350, 3.0)
COOL = (0.97, 1.0, 1.04)
WARM = (1.05, 0.99, 0.9)
GOLD = (1.08, 0.98, 0.84)
MC = ('mcrate', *CRATE, 1.0, dict(twitch=lambda tl, d: max(0, math.sin(tl * 2.1)) ** 10))
NEEM = ('neem', 0, 0, 1.0)
DRUM = ('bigdrum', 0, 0, 1.0)
BACK = [NEEM, MC, DRUM]
STEAM = ('steam', 825, 1150, 0.6, dict(a=0.8))


def T(**k):
    k.setdefault('look', (0.8, 0.05))
    return Actor('tiger', 'sit', at=T_AT, scale=CS, **k)


def Wk(**k):
    k.setdefault('eye', 0.55)
    k.setdefault('look', (-0.7, -0.1))
    k.setdefault('head_lift', 0.35)
    return Actor('whisker', 'curl', at=W_AT, scale=CS, **k)


def paw(**k):
    k.setdefault('ext', 1.0)
    return ('wpaw', *PAW, CS, k)


def sun(x=272, **k):
    return ('stripe', x, 0, 1.0, k)


def bub(kind, x, y, s, t0=0.5, tail=(-1, 1)):
    return ('bubble', x, y, s, dict(kind=kind, a=lambda tl, d: smooth((tl - t0) / 0.35), tail=tail))


# ================================================================ shots
EP.shot('title', cam=move((560, 1010, 1.08), (500, 1150, 1.28)), music='intro', tint=COOL, **BASE,
        sfx=[(0.8, 'chirp'), (3.4, 'chirp')],
        props_back=BACK + [STEAM], props_front=[paw(ext=0.6), sun(190, w=46)],
        actors=[T(look=lambda tl, d: (0.5 * math.sin(tl * 0.8), -0.5), tilt=lambda tl, d: 0.06 * math.sin(tl * 0.8)),
                Wk(eye=0.0)])

EP.shot('quest', lines=['n1'], pre=0.2, post=0.2, music='playful', tint=COOL, **BASE,
        cam=FnCam(lambda tl, d: (lerp(430, 640, smooth(tl / d)), lerp(1300, 1160, smooth(tl / d)), 1.75)),
        sfx=[(0.3, 'footsteps'), (2.4, 'footsteps'), (4.2, 'chirp')],
        props_back=[NEEM, MC], props_front=[STEAM],
        actors=[Actor('megh', 'curl', at=(300, 1420), eye=0.7, head_lift=0.4),
                Actor('kaalu', 'sit', at=(650, 1250), look=(-0.5, 0.2)),
                Actor('tiger', 'walk', at=(330, 1610), to=(560, 1300), move=(0.0, 6.6), then='sit', tail_up=1.0)])

K_AT, TK = (650, 1250), (500, 1262)
EP.shot('kaalu', lines=['k1'], pre=0.1, post=0.25, tint=COOL, **BASE, sfx=[(0.5, 'pop')],
        cam=move((590, 1130, 2.7), (596, 1124, 2.85)),
        props_front=[bub('rat', 720, 1005, 0.72)],
        actors=[Actor('tiger', 'sit', at=TK, look=(0.8, -0.35), tilt=0.08),
                Actor('kaalu', 'sit', at=K_AT, look=lambda tl, d: (0.5, -0.7) if tl > 0.6 else (-0.6, 0.1), mood='alert',
                      smile=0.4, tail=1.0)])

M_AT, TM = (310, 1425), (470, 1432)
EP.shot('megh', lines=['m1'], pre=0.1, post=0.25, tint=(0.94, 1.0, 1.08), **BASE, sfx=[(0.5, 'pop')],
        cam=move((370, 1320, 2.7), (366, 1316, 2.85)),
        props_front=[bub('spring', 300, 1205, 0.68, tail=(-0.2, 1.1)), ('breath', 236, 1392, 1.0)],
        actors=[Actor('megh', 'curl', at=M_AT, eye=0.75, head_lift=lambda tl, d: 0.45 + 0.05 * math.sin(tl * 9), look=(0.6, -0.3)),
                Actor('tiger', 'sit', at=TM, look=(-0.8, 0.1), tilt=-0.08)])

B_AT, TB_ = (585, 1090), (470, 1098)
EP.shot('bruno', lines=['b1'], pre=0.1, post=0.25, tint=COOL, **BASE, sfx=[(0.5, 'pop')],
        cam=move((540, 995, 3.3), (544, 990, 3.45)),
        props_front=[('bandage', B_AT[0] - 10.2, B_AT[1] - 30, 0.42), bub('run', 650, 900, 0.5)],
        actors=[Actor('tiger', 'sit', at=TB_, look=(0.8, -0.2), tilt=0.06),
                Actor('bruno', 'sit', at=B_AT, paw_raise=0.55, brows=0.7, look=lambda tl, d: (-0.3, 0.7) if tl < 1.0 else (0.3, -0.5))])

EP.shot('sultan', lines=['s1'], pre=0.15, post=0.3, set='alley', props=False, tint=WARM, **BASE, sfx=[(0.1, 'bell'), (0.6, 'pop')],
        cam=move((540, 1000, 1.0), (540, 1010, 1.06)),
        props_back=[('sultanwin', 0, 0, 1.0, dict(talk=lambda tl, d: 0.0)),
                    ('catp', 235, 1548, 1.05, dict(char='tiger', pose='sit', look=(0.7, -0.6), tilt=0.1))],
        props_front=[bub('door', 770, 770, 1.15, t0=0.6, tail=(-0.8, 1.0))])

MI_AT, TMI = (850, 1600), (715, 1606)
EP.shot('mithu', lines=['mi1'], pre=0.1, post=0.45, tint=COOL, **BASE, sfx=[(0.35, 'pop'), (0.0, 'meow')],
        cam=move((800, 1470, 2.5), (804, 1466, 2.62)),
        props_back=[('mcrate', *CRATE, 1.0, dict(kitten=0))],
        props_front=[bub('big', 905, 1345, 0.74, t0=0.35, tail=(-0.5, 1.1))],
        actors=[Actor('tiger', 'sit', at=TMI, look=(0.8, 0.1)),
                Actor('mithu', 'sit', at=MI_AT, look=(-0.3, -0.5), smile=0.8, mood='alert',
                      head_dy=lambda tl, d: -abs(math.sin(tl * 6)) * 16)])

TWX = lin(880, 660, 0.0, 5.4)
EP.shot('back', lines=['n2'], pre=0.2, post=0.3, music='calm', tint=COOL, **BASE, sfx=[(0.2, 'footsteps'), (2.0, 'footsteps')],
        cam=move((480, 1270, 1.5), (450, 1275, 1.56)),
        props_back=BACK + [STEAM],
        props_front=[paw(ext=0.6), sun(205, w=48), ('minis', lambda tl, d: TWX(tl, d) - 10, 1400, 1.0)],
        actors=[Wk(eye=0.0),
                Actor('tiger', 'walk', at=(880, 1575), to=(660, 1600), move=(0.0, 5.4), then='walk', face=-1, head_down=0.25, tail_up=0.45)])

EP.shot('puzzled', lines=['t1'], pre=0.2, post=0.3, tint=COOL, **BASE,
        cam=move(TWO, (300, 1338, 2.2)),
        props_back=BACK, props_front=[paw(ext=0.6), sun(lin(215, 232, 0, 8), w=50)],
        actors=[T(brows=0.5, look=lambda tl, d: (0.8, 0.05) if tl < 3.2 or tl > 7.0 else (0.2 + 0.6 * math.sin(tl * 2.2), -0.4),
                  tilt=lambda tl, d: 0.07 * math.sin(tl * 1.7), head_dy=lambda tl, d: 6 * smooth((tl - 6.6) / 0.8)),
                Wk(eye=0.25, head_lift=0.2)])

EP.shot('stripe', lines=['n3'], pre=0.4, post=0.4, music='wise', tint=WARM, **BASE, sfx=[(0.3, 'chime')],
        cam=move((335, 1400, 2.5), (322, 1418, 3.05)),
        props_back=BACK,
        props_front=[paw(ext=0.75, lift=lambda tl, d: 0.55 + 0.25 * math.sin(tl * 3.4)), sun(lin(238, 250, 0, 7), w=54)],
        actors=[T(look=(0.8, 0.2)),
                Wk(eye=0.2, look=(-0.3, 0.6), head_lift=lambda tl, d: 0.05 - 0.2 * math.sin(tl * 3.4),
                   mouth=lambda tl, d: 0.35 + 0.35 * math.sin(tl * 3.4))])

EP.shot('ask', lines=['t3', 'w1'], pre=0.3, gap=0.75, post=0.5, tint=WARM, **BASE,
        cam=move(TWO, (318, 1340, 2.25)),
        props_back=BACK, props_front=[paw(ext=sm(0.7, 1.0, 2.6, 3.6)), sun(lin(250, 258, 0, 6), w=56)],
        actors=[T(tilt=0.1, brows=0.2),
                Wk(eye=sm(0.2, 0.65, 2.2, 3.0), head_lift=sm(0.1, 0.45, 2.2, 3.2), smile=0.4)])

EP.shot('why', lines=['t4'], pre=0.2, post=0.3, tint=WARM, **BASE,
        cam=move(TCLOSE, (208, 1346, 3.15)),
        props_back=BACK, props_front=[paw(), sun(260, w=56)],
        actors=[T(mood='alert', brows=0.4, look=lambda tl, d: (0.9 * math.sin(tl * 2.6), -0.2 + 0.3 * math.cos(tl * 1.9)),
                  head_dx=lambda tl, d: 9 * math.sin(tl * 2.6), tilt=lambda tl, d: 0.08 * math.sin(tl * 2.6)),
                Wk()])

EP.shot('sunpaw', lines=['w2'], pre=0.4, post=0.6, tint=GOLD, **BASE, sfx=[(0.4, 'chime')],
        cam=move((300, 1452, 3.7), (290, 1458, 4.3)),
        props_back=BACK,
        props_front=[paw(ext=sm(1.0, 1.5, 0.6, 2.6), spread=sm(0, 1, 1.6, 3.0)), sun(sm(292, 270, 0, 3.2), w=58)],
        actors=[T(look=(0.8, 0.5)), Wk(eye=0.3, look=(-0.6, 0.5), smile=0.6)])

EP.shot('deal', lines=['t5', 'w3a'], pre=0.25, gap=0.7, post=0.4, tint=WARM, **BASE,
        cam=move(TWO, (314, 1336, 2.15)),
        props_back=BACK, props_front=[paw(ext=lambda tl, d: 1.5 + 0.15 * math.sin(tl * 2.2), spread=1), sun(270, w=60)],
        actors=[T(mood='alert', brows=0.6, tilt=-0.12, look=(0.8, 0.3)),
                Wk(eye=0.6, smile=0.5)])

EP.shot('third', lines=['w4'], pre=0.3, post=0.5, tint=WARM, **BASE,
        cam=move((322, 1345, 2.3), (318, 1352, 2.5)),
        props_back=BACK, props_front=[paw(ext=1.4, spread=0.6), sun(lin(270, 280, 0, 8), w=62)],
        actors=[T(look=(0.8, 0.0), smile=sm(0, 0.5, 1.0, 2.5), tilt=0.06),
                Wk(eye=0.65, smile=0.7, head_lift=0.5, look=lambda tl, d: (-0.8, -0.15) if tl < 4.3 else (0.5, -0.8))])

EP.shot('ordinary', lines=['t6', 'w5'], pre=0.25, gap=0.7, post=0.5, tint=WARM, **BASE,
        cam=move(TWO, (312, 1338, 2.15)),
        props_back=BACK, props_front=[paw(ext=1.4, spread=0.6), sun(282, w=64)],
        actors=[T(brows=0.5, look=lambda tl, d: (0.3, 0.7) if 0.8 < tl < 2.6 else (0.8, 0.05)),
                Wk(eye=0.6, smile=0.5)])

RK = lin(0.2, 0.47, 0, 7.5)
RB_ = lambda off: (lambda tl, d: lerp(0.56 + off, 0.86 + off * 0.4, smooth(tl / 7.5)))
EP.shot('road', lines=['w6'], pre=0.3, post=0.4, set='alley', props=False, music='sad', fade=True, tint=(1.0, 1.0, 1.0), **BASE,
        cam=move((540, 1010, 1.0), (552, 985, 1.07)), sfx=[(0.6, 'footsteps'), (3.2, 'footsteps'), (5.6, 'footsteps')],
        props_back=[('whenroad', 0, 0, 1.0, dict(dusk=sm(0.0, 0.45, 1.0, 7.5))),
                    ('roadbubble', RB_(0.03), -235, 0.8, dict(kind='spring')),
                    ('roadbubble', RB_(0.05), 235, 0.8, dict(kind='door')),
                    ('roadbubble', RB_(0.0), 0, 1.0, dict(kind='rat')),
                    ('roadcat', RK, 0, 1.0, dict(char='kaalu', face=1, tail_up=0.8))])

EP.shot('bigger', lines=['w7'], pre=0.2, post=0.6, set='alley', props=False, tint=(1.0, 1.0, 1.0), **BASE, sfx=[(3.6, 'pop')],
        cam=move((552, 985, 1.07), (566, 950, 1.16)),
        props_back=[('whenroad', 0, 0, 1.0, dict(dusk=sm(0.45, 0.72, 0, 5))),
                    ('roadbubble', 0.8, 20, 1.5, dict(kind='bigrat', a=lambda tl, d: smooth((tl - 3.6) / 0.4))),
                    ('roadcat', 0.47, 0, 1.0, dict(char='kaalu', pose='sit', smile=lambda tl, d: 0.7 * (1 - smooth((tl - 3.4) / 0.5)),
                                                    look=lambda tl, d: (-0.6, 0.6) if tl < 3.5 else (0.45, -0.8),
                                                    brows=lambda tl, d: 0.6 * smooth((tl - 3.8) / 0.5))),
                    ('rat', lambda tl, d: _road(0.47)[0] - 95, lambda tl, d: _road(0.47)[1] + 6, 0.85)])

EP.shot('how', lines=['t7', 'w8'], pre=0.3, gap=0.8, post=0.5, music='calm', fade=True, tint=WARM, **BASE,
        cam=move(TWO, (312, 1340, 2.2)),
        props_back=BACK, props_front=[paw(ext=1.3, spread=0.4), sun(lin(284, 290, 0, 8), w=66)],
        actors=[T(brows=0.3, tilt=0.1),
                Wk(eye=0.6, smile=0.5, head_lift=lambda tl, d: 0.45 + 0.12 * smooth((tl - 6.3) / 0.4))])

EP.shot('sat', lines=['n4'], pre=0.4, post=0.7, music='none', tint=WARM, **BASE,
        cam=move((312, 1340, 2.2), (316, 1330, 2.0)),
        props_back=BACK, props_front=[paw(ext=1.2), sun(lin(290, 296, 0, 6), w=68)],
        actors=[T(look=lambda tl, d: (0.8 * (1 - smooth((tl - 0.3) / 0.9)), 0.0), eye=sm(1.0, 0.12, 1.2, 2.4), brows=sm(0.4, 0.0, 1, 3),
                  head_dy=sm(0, 5, 1.2, 2.6), blink=False),
                Wk(eye=sm(0.5, 0.1, 1.0, 2.5), head_lift=sm(0.45, 0.1, 1.0, 2.6))])

def _cuts(lid, n):
    """Local times of the sentence breaks inside one voice line (longest silences)."""
    import soundfile as sf
    from whisker import voices
    l = EP.L[lid]
    path, dur = voices.synth(l['text'], E.CAST[l['spk']]['voice'])
    a, sr = sf.read(path)
    hop = sr // 100
    env = np.array([np.abs(a[i:i + hop]).max() for i in range(0, len(a) - hop, hop)])
    quiet = env < 0.03
    runs, i = [], 0
    while i < len(quiet):
        if quiet[i]:
            j = i
            while j < len(quiet) and quiet[j]:
                j += 1
            if i > 30 and j < len(quiet) - 30:
                runs.append((j - i, (i + j) / 2 / 100))
            i = j
        else:
            i += 1
    runs.sort(reverse=True)
    return sorted(c for _, c in runs[:n])


def cutcam(times, cams):
    """Hard cuts inside one shot: cams[i] = ((x, y, z) start, (x, y, z) end) used until times[i]."""
    def f(tl, d):
        t0 = 0.0
        for i, c in enumerate(cams):
            t1 = times[i] if i < len(times) else d
            if tl < t1 or i == len(cams) - 1:
                k = smooth((tl - t0) / max(t1 - t0, 0.1))
                return tuple(lerp(c[0][j], c[1][j], k) for j in range(3))
            t0 = t1
    return FnCam(f)


L0 = 0.4 + E.EXTRA_PRE                      # line start inside the two 'noticing' shots (pre=0.4)
C5 = [L0 + c + 0.1 for c in _cuts('n5', 1)]
C6 = [L0 + c + 0.1 for c in _cuts('n6', 2)]
SUNW = dict(w=sm(68, 190, 0, 4.0), motes=1.5)
EP.shot('warm', lines=['n5'], pre=0.4, post=0.6, music='calm', tint=WARM, **BASE, sfx=[(0.5, 'chime')],
        cam=cutcam(C5, [((215, 1455, 3.6), (205, 1448, 4.1)), ((820, 1150, 2.2), (790, 1120, 2.35))]),
        props_back=BACK, props_front=[paw(ext=1.2), sun(sm(296, 228, 0, 4.0), **SUNW),
                                      ('steam', 825, 1160, 0.75, dict(a=1.5, drift=-0.9))],
        actors=[T(look=(0, 0), eye=0.12, blink=False), Wk(eye=0.1, head_lift=0.1)])

EP.shot('notice', lines=['n6'], pre=0.4, post=0.8, tint=WARM, **BASE,
        sfx=[(0.3, 'chirp'), (1.5, 'chirp'), (C6[0] + 0.9, 'purr'), (C6[1] + 0.2, 'purr')],
        cam=cutcam(C6, [((842, 770, 2.5), (836, 764, 2.85)), ((880, 1500, 2.7), (884, 1504, 3.0)),
                        ((400, 1430, 3.2), (392, 1426, 3.45))]),
        props_back=[('neem', 0, 0, 1.0, dict(hop=lambda tl, d: max(0, math.sin(tl * 2.4)) ** 6,
                                             sing=lambda tl, d: max(0, math.sin(tl * 12)) * (1 if (tl % 1.2) < 0.5 else 0), lit=1.0)),
                    ('mcrate', *CRATE, 1.0, dict(twitch=lambda tl, d: max(0, math.sin((tl - C6[0]) * 4.2)) ** 3 * (1 if tl > C6[0] + 1.2 else 0.2),
                                                 sy=lambda tl, d: 1 + 0.03 * math.sin(tl * 2.0))),
                    DRUM,
                    ('catp', *W_AT, CS, dict(char='whisker', pose='curl', eye_open=0.0, smile=0.5,
                                             sy=lambda tl, d: 1 + 0.075 * math.sin(tl * 1.75 - 0.8)))],
        props_front=[paw(ext=1.2), sun(228, w=190)],
        actors=[T(look=(0, 0), eye=0.12, blink=False)])

EP.shot('knot', lines=['n7'], pre=0.4, post=0.6, music='reveal', tint=GOLD, **BASE, sfx=[(2.6, 'chime')],
        cam=move((208, 1352, 3.0), (212, 1344, 3.4)),
        props_back=BACK,
        props_front=[paw(ext=1.2), sun(sm(228, 250, 0, 5), w=sm(190, 420, 0.5, 5.0), motes=1.6),
                     ('sunwash', 190, 1380, 1.0, dict(a=sm(0, 0.42, 1.5, 5.5)))],
        actors=[T(look=lambda tl, d: (0.25 * smooth((tl - 3.5) / 1.5), 0.0), eye=sm(0.12, 0.85, 3.0, 4.6), smile=sm(0, 1.0, 2.0, 4.6), blink=False,
                  head_dy=sm(5, -4, 2.4, 4.6), breathe=2.5),
                Wk(eye=0.1, head_lift=0.1)])

EP.shot('oh', lines=['t8', 'w9'], pre=0.5, gap=1.0, post=0.7, tint=GOLD, **BASE, sfx=[(2.2, 'purr')],
        cam=move((314, 1338, 2.2), (312, 1334, 2.1)),
        props_back=BACK, props_front=[paw(ext=1.2), sun(250, w=430, motes=1.4), ('sunwash', 260, 1400, 1.0, dict(a=0.32))],
        actors=[T(smile=1.0, look=lambda tl, d: (0.2 + 0.6 * smooth((tl - 0.8) / 0.8), 0.0), eye=0.9),
                Wk(eye=sm(0.1, 0.45, 1.0, 2.0), smile=0.8, head_lift=sm(0.1, 0.3, 1.0, 2.0))])

EP.shot('here', lines=['t9', 'w10'], pre=0.4, gap=0.8, post=0.5, music='finale', tint=GOLD, **BASE, sfx=[(3.0, 'chirp')],
        cam=move((312, 1334, 2.1), (420, 1200, 1.45), 0.5, 7.5),
        props_back=BACK + [STEAM], props_front=[paw(ext=1.2), sun(250, w=430, motes=1.4), ('sunwash', 260, 1400, 1.0, dict(a=0.32))],
        actors=[T(smile=1.0, eye=0.9, look=lambda tl, d: (0.8, 0.05) if tl < 4.5 else (0.3, -0.5)),
                Wk(eye=0.4, smile=0.9, head_lift=0.3)])

TE, ME = (610, 1612), (770, 1606)
EVE = [NEEM, ('mcrate', *CRATE, 1.0, dict(kitten=0)), DRUM,
       ('catp', *W_AT, CS, dict(char='whisker', pose='curl', eye_open=0.0, smile=0.5))]
EP.shot('evening', lines=['n8'], pre=0.4, post=0.2, tod='sunset', fade=True, **BASE,
        cam=move((640, 1330, 1.55), (680, 1410, 1.95)),
        props_back=EVE,
        actors=[Actor('megh', 'sit', at=ME, look=(-0.8, 0.0), tilt=-0.1),
                Actor('tiger', 'sit', at=TE, look=(0.8, 0.0), smile=0.6)])

EP.shot('arrives', lines=['t10'], pre=0.2, post=0.5, tod='sunset', **BASE, sfx=[(1.2, 'chime')],
        cam=move((680, 1410, 1.95), (660, 1440, 2.3)),
        props_back=EVE,
        props_front=[('sunwash', 600, 1560, 0.5, dict(a=sm(0, 0.9, 0.8, 2.6)))],
        actors=[Actor('megh', 'sit', at=ME, look=(-0.8, 0.3), tilt=-0.1, smile=sm(0, 0.6, 3, 4.5)),
                Actor('tiger', 'sit', at=TE, smile=0.9, paw_raise=sm(0, 0.5, 0.9, 1.8),
                      look=lambda tl, d: (-0.3, 0.8) if 1.0 < tl < 2.8 else (0.8, 0.0))])

EP.shot('end', dur=13.0, tod='sunset', **BASE,
        cam=move((640, 1380, 1.6), (600, 1300, 1.4)),
        props_back=EVE,
        props_front=[('sunwash', 600, 1560, 0.5, dict(a=0.8))],
        actors=[Actor('megh', 'sit', at=ME, look=(-0.4, 0.3), smile=0.6),
                Actor('tiger', 'sit', at=TE, smile=0.9, paw_raise=0.5, look=(-0.3, 0.8))])
