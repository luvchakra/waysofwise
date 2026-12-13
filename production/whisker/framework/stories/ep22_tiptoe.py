"""Episode 22: Who Stands on Tiptoe Cannot Stand Long (ego).
Episode-only pieces live here (no shared framework changes): the sunny wall-top set ('wall'), Tiger's kinked tail
(wraps art._tail for the TIGER palette), Bruno on tiptoe / toppling into the dustbin, the new cream cat ('naya'),
a flying pigeon, potato peel, and the sounds clang, flap, purr."""
import numpy as np
from whisker.engine import *
import whisker.engine as _eng
import whisker.art as _art
from whisker import score as _sc

S = SPOTS
EP = Episode(
    id='ep22', title='Who Stands on Tiptoe Cannot Stand Long',
    nugget='Being right is lonely. Make room.',
    nugget_sub='Ego stands on tiptoe to look big, and cannot stand there long. Put your feet back on the ground, '
               'and the sun shines just as warm on two as on one.',
    source='Tao Te Ching, chapter 24', tod='morning', rain=False, seed=22)

EP.lines([
    ('n1', 'narrator', 'There was one perfect sunny spot on the wall above the alley. Just one.'),
    ('n2', 'narrator', 'One morning, Tiger and Megh arrived at exactly the same time.'),
    ('t1', 'tiger', 'I was here first.'),
    ('m1', 'megh', 'No, I was. I was up the drainpipe before you even left the drum.'),
    ('t2', 'tiger', 'You were not!'),
    ('n3', 'narrator', "There was room for two. But something hot and prickly had risen in Tiger's chest."),
    ('t3', 'tiger', "It's my spot. Everyone knows it's my spot."),
    ('m2', 'megh', 'Fine. Keep it.'),
    ('n4', 'narrator', 'Tiger lay in the sun, feeling victorious. For about ten minutes. Then, lonely.'),
    ('n5', 'narrator', "The next day, Megh didn't come to the wall. Nor the day after."),
    ('n5b', 'narrator', 'By the tea stall, she looked the other way.'),
    ('t4', 'tiger', 'She should apologise, Whisker. I was there first.'),
    ('w1', 'whisker', 'Perhaps you were.'),
    ('t5', 'tiger', "So I'm right!"),
    ('w2', 'whisker', 'Perhaps. Come and watch Bruno.'),
    ('n6', 'narrator', 'Bruno was trying to impress a new cat. Up on the very tips of his toes, to look bigger.'),
    ('n7', 'narrator', 'Holding it. Holding it. Wobbling...'),
    ('n8', 'narrator', 'Then a pigeon flapped past, and Bruno toppled sideways into the dustbin.'),
    ('n9', 'narrator', 'The new cat walked away, unimpressed.'),
    ('w3', 'whisker', 'Whoever stands on tiptoe cannot stand for long.'),
    ('w3b', 'whisker', 'He was so busy looking big, he forgot to stand on his own feet.'),
    ('t6', 'tiger', "I've been on tiptoe. About the wall."),
    ('w4', 'whisker', 'For three days now. It must be very tiring.'),
    ('n10', 'narrator', "It was. All that being right. And the wall hadn't even felt warm since."),
    ('w5', 'whisker', 'Would you rather be right, or warm?'),
    ('n11', 'narrator', 'The next morning, Tiger lay down at one end of the sunny spot. Just the edge.'),
    ('n12', 'narrator', 'It was a long time before a grey shape came up the drainpipe.'),
    ('t7', 'tiger', "I don't actually know who was first. I just wanted to win. I'm sorry."),
    ('n13', 'narrator', "Megh was quiet for a moment. Then she lay down in the other half, pressed against Tiger's side."),
    ('n14', 'narrator', 'It turned out there had always been room for two.'),
])

# ================================================================== Tiger's kinked tail (from story 15 on)
_orig_tail = _art._tail


def _bez(p0, p1, p2, p3, n=12):
    out = []
    for i in range(n + 1):
        u = i / n
        a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def _tail_kink(ctx, P, pts, width, s):
    if P is not TIGER:
        return _orig_tail(ctx, P, pts, width, s)
    line = _bez(*pts[0:4])
    if len(pts) > 4:
        line += _bez(*pts[3:7])[1:]
    k = int(len(line) * 0.64)
    kx, ky = line[k]
    ca, sa = math.cos(1.05), math.sin(1.05)
    bent = line[:k + 1]
    for px, py in line[k + 1:]:
        dx, dy = px - kx, py - ky
        bent.append((kx + (dx * ca - dy * sa) * 0.9, ky + (dx * sa + dy * ca) * 0.9))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_MITER)
    for col, w, dash in ((P['line'], width + 8 * s, None), (P['body'], width, None), (P['stripe'], width * 0.9, [10 * s, 18 * s])):
        ctx.move_to(*bent[0])
        for p in bent[1:]:
            ctx.line_to(*p)
        if dash:
            ctx.set_dash(dash)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
        ctx.set_dash([])
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)


_art._tail = _tail_kink

# ================================================================== new cat from the next lane
NAYA = dict(body='#f1e0c2', shade='#d6bd96', light='#fff6e4', white='#fff8ea', eye='#5aa0e0', ear='#8a6450',
            stripe=None, notch=False, eye_size=1.1, head=1.0, line=(0.26, 0.18, 0.14))
CAST['naya'] = dict(pal=NAYA, voice='naya', size=0.86, sub='#ffeccc')

# ================================================================== the wall-top set
WY = 1340                 # where paws rest on the wall top
SX0, SX1 = 250, 850       # the sunny spot


def _houses(ctx, t):
    rnd = random.Random(22)
    x = -240
    while x < 1320:                                   # far, hazy skyline
        w, h = rnd.uniform(90, 190), rnd.uniform(140, 380)
        ctx.rectangle(x, 1200 - h, w, h + 300)
        setc(ctx, mix('#b7c7e0', '#f0dfcc', rnd.random() * 0.5), 0.92)
        ctx.fill()
        if rnd.random() < 0.45:
            ctx.rectangle(x + w * 0.3, 1200 - h - 34, 44, 34)
            setc(ctx, '#8f9fb8', 0.9)
            ctx.fill()
        x += w + rnd.uniform(-12, 16)
    ctx.rectangle(-300, 700, 1700, 800)
    ctx.set_source(lin_grad(0, 760, 0, 1240, [(0, (1, 0.95, 0.85, 0)), (1, (1, 0.93, 0.8, 0.6))]))
    ctx.fill()
    for hx, top, w, col in ((-200, 1030, 380, '#e8b48c'), (210, 1110, 270, '#9cc4bd'), (500, 1050, 260, '#f0d08a'),
                            (780, 990, 480, '#e39a86')):   # near houses
        ctx.rectangle(hx, top, w, 500)
        ctx.set_source(lin_grad(0, top, 0, top + 330, [(0, hexc(col)), (1, mix(col, '#6a4a5a', 0.35))]))
        ctx.fill_preserve()
        setc(ctx, LINE, 0.55)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.rectangle(hx - 6, top - 14, w + 12, 18)
        fill_stroke(ctx, mix(col, '#ffffff', 0.4), 3, mix(LINE + (1,), col, 0.4))
        n = int(w // 120)
        for k in range(n):
            wx = hx + (k + 0.5) * w / n - 30
            ctx.rectangle(wx, top + 60, 60, 84)
            fill_stroke(ctx, '#3d4a66', 3)
            for sx in (wx - 26, wx + 60):
                ctx.rectangle(sx, top + 60, 26, 84)
                fill_stroke(ctx, mix(col, '#2f6a6a', 0.6), 2.5)
    ctx.rectangle(560, 968, 84, 82)                   # water tank
    ctx.set_source(lin_grad(560, 0, 644, 0, [(0, hexc('#20242c')), (0.4, hexc('#4a5262')), (1, hexc('#15181e'))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.rectangle(552, 958, 100, 14)
    fill_stroke(ctx, '#2a2f3a', 3)
    setc(ctx, LINE, 0.8)                              # antenna
    ctx.set_line_width(3)
    ctx.move_to(960, 990)
    ctx.line_to(960, 850)
    for yy in (862, 884, 906):
        ctx.move_to(930, yy)
        ctx.line_to(990, yy)
    ctx.stroke()
    ctx.move_to(-40, 1000)                            # washing line
    ctx.curve_to(60, 1040, 180, 1070, 300, 1088)
    setc(ctx, LINE, 0.7)
    ctx.set_line_width(2)
    ctx.stroke()
    for k, col in enumerate(('#e25a6a', '#f3e9d6', '#4a8ad0', '#f2b33a')):
        cx = 10 + k * 68
        cy = 1016 + k * 19
        sw = math.sin(t * 1.3 + k) * 5
        poly(ctx, [(cx, cy), (cx + 48, cy + 13), (cx + 44 + sw, cy + 82), (cx - 4 + sw, cy + 68)])
        fill_stroke(ctx, col, 2.5)


def _wall(ctx, t, sun=1.0):
    rnd = random.Random(73)
    y0 = WY + 30
    ctx.rectangle(-300, y0, 1700, 700)
    setc(ctx, '#6e3a2a')
    ctx.fill()
    bh, bw, row, yy = 50, 112, 0, y0
    while yy < 1960:
        xx = -300 - (bw / 2 if row % 2 else 0)
        while xx < 1400:
            ctx.rectangle(xx + 3, yy + 3, bw - 6, bh - 6)
            setc(ctx, mix('#b25c3c', rnd.choice(['#c9774e', '#9a4a32', '#b9603f', '#a55236']), rnd.random()))
            ctx.fill()
            xx += bw
        yy += bh
        row += 1
    ctx.rectangle(-300, y0, 1700, 700)
    ctx.set_source(lin_grad(0, y0, 0, 1960, [(0, (0.1, 0.04, 0.1, 0.05)), (1, (0.1, 0.04, 0.1, 0.6))]))
    ctx.fill()
    if sun > 0:                                       # warm light spilling down the bricks
        poly(ctx, [(SX0 + 10, y0), (SX1 - 10, y0), (SX1 + 60, y0 + 380), (SX0 - 60, y0 + 380)])
        ctx.set_source(lin_grad(0, y0, 0, y0 + 380, [(0, (1, 0.8, 0.4, 0.34 * sun)), (1, (1, 0.8, 0.4, 0))]))
        ctx.fill()
    # top surface and front lip
    ctx.rectangle(-300, WY - 34, 1700, 44)
    ctx.set_source(lin_grad(0, WY - 34, 0, WY + 10, [(0, hexc('#cdb898')), (1, hexc('#e9d8ba'))]))
    ctx.fill()
    ctx.save()
    ctx.rectangle(-300, WY - 34, 1700, 44)
    ctx.clip()
    if sun > 0:
        ctx.save()
        ctx.translate((SX0 + SX1) / 2, WY - 12)
        ctx.scale((SX1 - SX0) / 2 + 30, 34)
        ctx.set_source(rad_grad(0, 0, 0.2, 1, [(0, (1, 0.86, 0.38, min(1, 0.95 * sun))), (0.75, (1, 0.84, 0.4, min(1, 0.8 * sun))), (1, (1, 0.84, 0.4, 0))]))
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.fill()
        ctx.restore()
    ctx.restore()
    ctx.rectangle(-300, WY + 10, 1700, 22)
    ctx.set_source(lin_grad(0, WY + 10, 0, WY + 32, [(0, hexc('#b89c78')), (1, hexc('#8c7256'))]))
    ctx.fill()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    for yy in (WY - 34, WY + 10, WY + 32):
        ctx.move_to(-300, yy)
        ctx.line_to(1400, yy)
        ctx.stroke()
    setc(ctx, LINE, 0.4)
    ctx.set_line_width(2)
    for k in range(-2, 9):
        ctx.move_to(40 + k * 170, WY + 10)
        ctx.line_to(40 + k * 170, WY + 32)
        ctx.stroke()
    # drainpipe on the wall face
    px = 930
    ctx.rectangle(px - 15, WY - 52, 30, 800)
    ctx.set_source(lin_grad(px - 15, 0, px + 15, 0, [(0, hexc('#566068')), (0.4, hexc('#b2bcc4')), (1, hexc('#454d55'))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    ctx.rectangle(px - 21, WY - 62, 42, 16)
    fill_stroke(ctx, '#7a848c', 3.5)
    for yy in (WY + 120, WY + 380):
        ctx.rectangle(px - 24, yy, 48, 14)
        fill_stroke(ctx, '#6c7680', 3)
    # tulsi pot at the far left
    for k in range(9):
        a = -2.4 + k * 0.42
        setc(ctx, mix('#3f8a4a', '#7fc060', (k % 3) / 2))
        ellipse(ctx, 96 + math.cos(a) * 34 + math.sin(t * 1.1 + k) * 2, WY - 104 + math.sin(a) * 40 - 20, 20, 30)
        ctx.fill()
    poly(ctx, [(52, WY - 96), (140, WY - 96), (128, WY - 12), (64, WY - 12)])
    fill_stroke(ctx, '#c86a42', 4)
    ctx.rectangle(46, WY - 106, 100, 18)
    fill_stroke(ctx, '#d98054', 4)


def _shaft(ctx, t, sun=1.0):
    if sun <= 0:
        return
    poly(ctx, [(SX0, WY - 10), (SX1, WY - 10), (SX1 - 620, -300), (SX0 - 500, -300)])
    ctx.set_source(lin_grad(0, -300, 0, WY, [(0, (1, 0.9, 0.6, 0)), (0.5, (1, 0.9, 0.6, 0.07 * sun)), (1, (1, 0.86, 0.5, 0.2 * sun))]))
    ctx.fill()
    rnd = random.Random(5)
    for _ in range(22):
        u = (rnd.random() + t * rnd.uniform(0.01, 0.03)) % 1
        v = rnd.random()
        yy = lerp(700, WY - 20, u)
        k = (WY - 10 - yy) / (WY + 290)
        xx = lerp(SX0, SX1, v) - k * 560 + math.sin(t * 0.7 + v * 20) * 10
        setc(ctx, (1, 0.95, 0.75, 0.55 * sun * (0.5 + 0.5 * math.sin(t * 2 + v * 40))))
        ellipse(ctx, xx, yy, 3, 3)
        ctx.fill()


_orig_draw_set = _eng.draw_set


def _draw_set(ctx, ep, s, tl, tg):
    if s.set != 'wall':
        return _orig_draw_set(ctx, ep, s, tl, tg)
    kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
    back, front = kw.pop('props_back', ()), kw.pop('props_front', ())
    sun = kw.get('sun', 1.0)
    sky(ctx, tg, 'morning')
    _houses(ctx, tg)
    for a in s.actors:
        if getattr(a, 'behind', None) and a.behind(tl):
            a.draw(ctx, tl, tg, s.dur, ep)
    _wall(ctx, tg, sun)
    draw_props(ctx, back, tl, tg, s.dur)
    for a in s.actors:
        if not (getattr(a, 'behind', None) and a.behind(tl)):
            a.draw(ctx, tl, tg, s.dur, ep)
    draw_props(ctx, front, tl, tg, s.dur)
    _shaft(ctx, tg, sun)


_eng.draw_set = _draw_set


class Path(Actor):
    """Actor whose place and pose come from fn(tl, d) -> (x, y, pose). behind(tl) -> drawn behind the wall."""
    def __init__(self, char, fn, behind=None, **kw):
        super().__init__(char, 'sit', **kw)
        self.fn, self.behind = fn, behind

    def draw(self, ctx, tl, tg, d, ep):
        x, y, self.pose = self.fn(tl, d)
        self.at = (x, y)
        super().draw(ctx, tl, tg, d, ep)


# ================================================================== episode props
def cat_tiptoe(ctx, P, x, y, s, t=0.0, tip=1.0, wob=0.0, rot=0.0, puff=1.0, eye=1.0, look=(0.8, -0.2), brows=0.0,
               smile=0.0, clip_bin=False):
    """Side-view cat facing right, up on the tips of all four toes. (x, y) = ground under the feet; rot tips him over."""
    lift = 46 * tip
    rot = rot + math.sin(t * 9) * 0.035 * wob + math.sin(t * 23) * 0.012 * wob
    ctx.save()
    if clip_bin:                               # while falling: nothing shows below the bin rim on the bin side
        ctx.rectangle(-600, -600, 2400, 600 + BIN_TOP)
        ctx.rectangle(BIN[0] + 66, -600, 2000, 3000)
        ctx.clip()
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    L = P['line']

    def leg(lx, col, k):
        a = math.sin(t * 21 + k * 2) * 0.05 * wob
        ctx.save()
        ctx.translate(lx, -100 - lift)
        ctx.rotate(a)
        ln = 92 + lift
        ctx.move_to(-13, 0)
        ctx.line_to(-8 + 3 * tip, ln - 12)
        ctx.curve_to(-8 + 3 * tip, ln + 2, 14 - 4 * tip, ln + 2, 12 - 4 * tip, ln - 10)
        ctx.line_to(13, 0)
        ctx.close_path()
        fill_stroke(ctx, col, 4, L)
        ctx.restore()

    for k, lx in enumerate((-50, 65)):
        leg(lx, P['shade'], k)
    # fluffed-up tail, straight up
    tw = math.sin(t * 6) * 6 * wob
    tp = [(-95, -120 - lift), (-150, -150 - lift), (-158 + tw, -250 - lift), (-128 + tw, -330 - lift * 0.6)]
    _orig_tail(ctx, P, tp, 24 + 20 * puff, 1)
    if puff > 0.3:
        setc(ctx, P['light'])
        ctx.set_line_width(4)
        for k in range(7):
            u = 0.25 + k * 0.11
            bx, by = _bez(*tp, n=20)[int(u * 20)]
            for sd in (-1, 1):
                ctx.move_to(bx + sd * (14 + 8 * puff), by)
                ctx.line_to(bx + sd * (26 + 14 * puff), by - 12)
                ctx.stroke()
    shapes = [lambda: ellipse(ctx, 0, -125 - lift, 108, 52), lambda: ellipse(ctx, 62, -136 - lift - 6 * puff, 56 + 12 * puff, 52 + 14 * puff)]
    for f in shapes:
        f()
        setc(ctx, L)
        ctx.set_line_width(8)
        ctx.stroke()
    for f in shapes:
        f()
        setc(ctx, P['body'])
        ctx.fill()
    ctx.save()
    shapes[0]()
    ctx.clip()
    setc(ctx, P['shade'])
    ellipse(ctx, 0, -70 - lift, 120, 30)
    ctx.fill()
    ctx.restore()
    setc(ctx, P['light'])
    ellipse(ctx, 78, -128 - lift, 30, 34)
    ctx.fill()
    for k, lx in enumerate((-60, 55)):
        leg(lx, P['body'], k + 2)
    ctx.restore()
    hx0, hy0 = 116 * s, -(182 + lift + 10 * puff) * s
    hx = x + hx0 * math.cos(rot) - hy0 * math.sin(rot)
    hy = y + hx0 * math.sin(rot) + hy0 * math.cos(rot)
    draw_head(ctx, P, hx, hy, s * 0.92, eye, look, 0.0, tilt=rot + 0.02, mood='alert', brows=brows, smile=smile)
    ctx.restore()


BIN = (150, 1360)
BIN_S = 0.75
BIN_TOP = BIN[1] - 190 * BIN_S


def bruno_tip(ctx, x, y, s=1.0, t=0.0, **k):
    cat_tiptoe(ctx, BRUNO, x, y, s, t, **k)


def binfront(ctx, x, y, s=1.0, t=0.0):
    dustbin(ctx, x, y, s)


def legs_up(ctx, x, y, s=1.0, t=0.0, kick=1.0):
    """Hind legs and tail sticking out of the bin, kicking. (x, y) = middle of the bin's rim."""
    P = BRUNO
    _orig_tail(ctx, P, [(x + 34 * s, y + 20 * s), (x + 60 * s, y - 40 * s), (x + 84 * s + math.sin(t * 7) * 10 * s * kick, y - 90 * s),
                        (x + 70 * s, y - 130 * s)], 22 * s, s)
    for k, lx in enumerate((-26, 14)):
        a = math.sin(t * 13 + k * 2.4) * 0.38 * kick + (k - 0.5) * 0.3
        ctx.save()
        ctx.translate(x + lx * s, y + 26 * s)
        ctx.rotate(a)
        ctx.scale(s, s)
        ctx.move_to(-13, 0)
        ctx.line_to(-11, -112)
        ctx.curve_to(-11, -128, 22, -128, 18, -112)
        ctx.line_to(13, 0)
        ctx.close_path()
        fill_stroke(ctx, P['shade'] if k == 0 else P['body'], 4, P['line'])
        ellipse(ctx, 4, -116, 9, 6)
        setc(ctx, '#c9a08a')
        ctx.fill()
        ctx.restore()


def peel(ctx, x, y, s=1.0, t=0.0, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    for col, w in ((LINE, 15), ('#b98a52', 10), ('#f2e0b4', 4)):
        ctx.move_to(-34, 6)
        ctx.curve_to(-22, -22, 0, -20, 4, 0)
        ctx.curve_to(8, 18, 30, 12, 38, -8)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    ctx.restore()


def bruno_head(ctx, x, y, s=1.0, t=0.0, eye=0.8, look=(0.4, 0.6), brows=0.0, shake=0.0, tilt=0.0):
    draw_head(ctx, BRUNO, x + math.sin(t * 30) * 9 * shake, y, s, eye, look, 0.0, tilt=tilt + math.sin(t * 30) * 0.1 * shake,
              brows=brows, mood='calm')


def flybird(ctx, x, y, s=1.0, t=0.0):
    """Pigeon flying left."""
    fl = math.sin(t * 24)
    ctx.save()
    ctx.translate(x, y + math.sin(t * 12) * 5)
    ctx.scale(s, s)
    poly(ctx, [(30, -4), (72, -14), (70, 10), (30, 8)])
    fill_stroke(ctx, '#6d7686', 3)
    poly(ctx, [(-10, -4), (28, -4), (34 + 14 * fl, 8 + 70 * fl), (4, 6 + 40 * fl)])       # far wing
    fill_stroke(ctx, '#7c8596', 3)
    ellipse(ctx, 0, 0, 44, 20)
    fill_stroke(ctx, '#9aa3b2', 3.5)
    ellipse(ctx, -40, -10, 15, 14)
    fill_stroke(ctx, '#8590a2', 3.5)
    setc(ctx, '#4fa07a', 0.7)
    ellipse(ctx, -30, -2, 10, 8)
    ctx.fill()
    poly(ctx, [(-54, -10), (-68, -6), (-54, -3)])
    fill_stroke(ctx, '#e0a040', 2)
    setc(ctx, '#1a1418')
    ellipse(ctx, -44, -13, 2.6, 2.6)
    ctx.fill()
    poly(ctx, [(-14, -6), (26, -6), (40 + 10 * fl, -10 - 78 * fl), (2, -8 - 46 * fl)])     # near wing
    fill_stroke(ctx, '#b4bcc9', 3.5)
    ctx.restore()


def prickle(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """The hot, prickly feeling in Tiger's chest."""
    if a <= 0.01:
        return
    pu = 0.75 + 0.25 * math.sin(t * 7)
    ctx.set_source(rad_grad(x, y, 2, 74 * s, [(0, (1, 0.25, 0.1, 0.75 * a * pu)), (0.5, (1, 0.3, 0.1, 0.35 * a * pu)), (1, (1, 0.3, 0.1, 0))]))
    ctx.arc(x, y, 74 * s, 0, math.tau)
    ctx.fill()
    setc(ctx, (1, 0.35, 0.12, 0.9 * a))
    ctx.set_line_width(5 * s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(9):
        an = k * math.tau / 9 + t * 0.8
        r0, r1 = 40 * s, (58 + 14 * math.sin(t * 9 + k * 1.7)) * s
        ctx.move_to(x + math.cos(an) * r0, y + math.sin(an) * r0)
        ctx.line_to(x + math.cos(an) * r1, y + math.sin(an) * r1)
        ctx.stroke()


def paws(ctx, x, y, s=1.0, t=0.0):
    for dx in (-34, 34):
        ellipse(ctx, x + dx * s, y, 22 * s, 12 * s)
        fill_stroke(ctx, MEGH['white'], 3.5, MEGH['line'])


def zzz(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Little hearts of warmth drifting up (purr)."""
    for k in range(3):
        u = (t * 0.28 + k / 3) % 1
        al = a * math.sin(u * math.pi)
        if al <= 0.02:
            continue
        cx, cy, r = x + math.sin(u * 5 + k) * 22 * s, y - u * 170 * s, (9 + 5 * u) * s
        ctx.move_to(cx, cy + r)
        ctx.curve_to(cx - 2.2 * r, cy - 0.6 * r, cx - 0.8 * r, cy - 1.9 * r, cx, cy - 0.7 * r)
        ctx.curve_to(cx + 0.8 * r, cy - 1.9 * r, cx + 2.2 * r, cy - 0.6 * r, cx, cy + r)
        setc(ctx, (1, 0.62, 0.55, 0.85 * al))
        ctx.fill()


PROPS.update(bruno_tip=bruno_tip, binfront=binfront, legs_up=legs_up, peel=peel, bruno_head=bruno_head, flybird=flybird,
             prickle=prickle, paws=paws, zzz=zzz)

# ================================================================== episode sounds
if not getattr(_sc.Mix, '_ep22', False):
    _orig_sfx = _sc.Mix.sfx_at

    def _sfx(self, t, name):
        SR = _sc.SR
        if name == 'clang':
            m = int(1.4 * SR)
            tm = np.arange(m) / SR
            s = sum(np.sin(2 * np.pi * f * tm + k) * np.exp(-tm * (4 + k * 1.5)) / (1 + k * 0.5)
                    for k, f in enumerate((212, 487, 731, 1190, 1764)))
            s += _sc.lp(self.rng.standard_normal(m), 3000) * np.exp(-tm * 16) * 1.5
            self.add(self.sfx, t, s, 0.13)
            self.add(self.sfx, t + 0.34, s[:m // 2] * 0.5, 0.13)
        elif name == 'flap':
            for k in range(7):
                m = int(0.09 * SR)
                tm = np.arange(m) / SR
                self.add(self.sfx, t + k * 0.13, _sc.lp(self.rng.standard_normal(m), 1500) * np.sin(np.pi * tm / 0.09) ** 2,
                         0.16 * math.sin((k + 0.5) / 7 * math.pi))
        elif name == 'purr':
            m = int(6.0 * SR)
            tm = np.arange(m) / SR
            s = _sc.lp(self.rng.standard_normal(m), 240) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 24 * tm))) * \
                (0.6 + 0.4 * np.sin(2 * np.pi * 0.42 * tm)) * np.sin(np.pi * tm / 6.0) ** 0.7
            self.add(self.sfx, t, s, 0.5)
        else:
            _orig_sfx(self, t, name)

    _sc.Mix.sfx_at = _sfx
    _sc.Mix._ep22 = True

# ================================================================== staging
GOLD = (1.06, 0.99, 0.88)
COOL = (0.95, 0.99, 1.06)
DRY = dict(puddle_on=False, wet=0.35)
CS = 1.5                           # cat scale on the wall
G = WY - 10                        # paws on the wall
TX, MX = 440, 665                  # the quarrel
TE, ME = 372, 652                  # the making up: Tiger at the edge, Megh in the other half


def P(name, x, y, sc, **k):
    return (name, x, y, sc, k)


def on(ch, pose, x, **k):
    return Actor(ch, pose, at=(x, G), scale=CS, **k)


def step(t0, a=0.0, b=1.0):
    return lambda tl, d: b if tl >= t0 else a


_shot = EP.shot


def _tight(name, **kw):          # trim pauses a little so the reel stays under 3:00
    if kw.get('lines'):
        kw.setdefault('pre', 0.15)
        kw.setdefault('post', 0.3)
    return _shot(name, **kw)


EP.shot = _tight

# --- 1 title: the empty sunny spot
EP.shot('title', set='wall', cam=move((540, 800, 1.02), (540, 980, 1.02)), music='intro', tint=GOLD)

EP.shot('spot', set='wall', lines=['n1'], cam=move((540, 980, 1.02), (550, 1200, 1.55)), tint=GOLD, sun=ease(0.9, 1.15))

# --- 2 both arrive at once
EP.shot('arrive', set='wall', lines=['n2'], cam=fixed(550, 1130, 1.3), tint=GOLD, sfx=[(0.3, 'footsteps')],
        actors=[Actor('tiger', 'walk', at=(-40, G), to=(TX, G), move=(0.2, 3.3), then='sit', scale=CS, tail_up=0.9, look=(0.7, 0)),
                Actor('megh', 'walk', at=(1140, G), to=(MX, G), move=(0.2, 3.3), then='sit', scale=CS, tail_up=0.9, look=(-0.7, 0))])

EP.shot('quarrel', set='wall', lines=['t1', 'm1', 't2'], cam=move((552, 1110, 1.6), (552, 1100, 1.72)), tint=GOLD, music='playful',
        actors=[on('tiger', 'sit', TX, look=(0.8, -0.1), brows=lambda tl, d: 0.3 if tl < 7.0 else 0.9, mood='alert'),
                on('megh', 'sit', MX, look=(-0.8, 0.1), brows=0.3, tilt=0.06)])

# --- 3 something hot and prickly
EP.shot('prickly', set='wall', lines=['n3'], cam=move((530, 1100, 1.7), (TX + 20, 1120, 2.5), 2.2, 6.0), tint=(1.1, 0.96, 0.86),
        music='tension', sun=ease(1.0, 0.8),
        actors=[on('tiger', 'sit', TX, look=(0.8, 0.0), brows=ease(0.3, 1.0, 2.2, 4.2), mood='alert', fur_spiky=step(3.0), tail=2.0),
                on('megh', 'sit', MX, look=(-0.8, 0.1), brows=0.0, smile=ease(0.5, 0.0, 2, 4))],
        props_front=[P('prickle', TX, G - 118, 1.0, a=ease(0, 1, 2.6, 4.0))])

EP.shot('myspot', set='wall', lines=['t3', 'm2'], gap=0.7, cam=fixed(552, 1100, 1.72), tint=(1.08, 0.97, 0.87),
        actors=[on('tiger', 'sit', TX, look=(0.8, -0.1), brows=1.0, mood='alert', fur_spiky=1, head_dx=8),
                on('megh', 'sit', MX, look=lambda tl, d: (-0.8, 0.1) if tl < 5.9 else (0.5, 0.4), brows=-0.5,
                   eye=lambda tl, d: 1.0 if tl < 3.6 else 0.55, head_dx=lambda tl, d: 0 if tl < 5.9 else 10)],
        props_front=[P('prickle', TX, G - 118, 1.0, a=0.8)])

EP.shot('megh_goes', set='wall', dur=2.5, cam=move((552, 1100, 1.72), (560, 1120, 1.4)), tint=GOLD, music='sad',
        sfx=[(0.2, 'footsteps')],
        actors=[on('tiger', 'sit', TX, look=(0.6, 0.1), brows=0.4, smile=0.5),
                Actor('megh', 'walk', at=(MX, G), to=(1220, G), move=(0.1, 2.5), then=None, scale=CS, tail_up=0.25, head_down=0.3)])

# --- 4 victorious, then lonely
EP.shot('alone', set='wall', lines=['n4'], cam=move((530, 1150, 1.75), (540, 1010, 1.05), 2.6, 7.2),
        tint=COOL, sun=ease(1.0, 0.55, 3.0, 7),
        actors=[on('tiger', 'curl', 540, eye=lambda tl, d: 0.25 if tl < 3.0 else 0.95, smile=ease(1.0, 0.0, 3.0, 4.8),
                   head_lift=ease(0.0, 0.8, 4.4, 5.6), look=lambda tl, d: (0, 0) if tl < 4.8 else (math.sin((tl - 4.8) * 1.5) * 0.8, 0))])

EP.shot('days', set='wall', lines=['n5'], cam=move((560, 1080, 1.25), (600, 1080, 1.35)), tint=COOL, sun=0.5, fade=True,
        actors=[on('tiger', 'sit', 500, look=(0.9, 0.1), brows=-0.6, tail=1.0)])

# --- 5 by the tea stall
TEA_M, TEA_MI = (742, 1432), (560, 1478)
EP.shot('teastall', lines=['n5b'], cam=move((560, 1330, 2.0), (590, 1330, 2.2)), **DRY, tint=COOL,
        actors=[Actor('megh', 'sit', at=TEA_M, look=(0.95, -0.1), brows=0.4, head_dx=10, eye=0.7),
                Actor('mithu', 'sit', at=TEA_MI, look=lambda tl, d: (0.8 if math.sin(tl * 2.2) > 0 else -0.8, 0), brows=-0.7),
                Actor('tiger', 'walk', at=(270, 1530), to=(400, 1530), move=(0, 1.5), then='sit', look=(0.8, -0.1), brows=-0.4)])

# --- 6 "She should apologise"
TWO = two_shot(S['CARD'], S['TSTAND'], 1.9)
W_CLOSE = frame_on(S['CARD'], 'whisker', 'curl', 2.5)
T_CLOSE = frame_on(S['TSTAND'], 'tiger', 'sit', 2.6)
whisk = lambda **k: Actor('whisker', 'curl', at=S['CARD'], **k)
tig = lambda **k: Actor('tiger', 'sit', at=S['TSTAND'], **k)

EP.shot('complain', lines=['t4', 'w1'], cam=move(TWO, (TWO[0], TWO[1], 2.05)), **DRY, music='calm',
        actors=[whisk(eye_open_r=lambda tl, d: 0.0 if tl < 4.2 else 0.8, eye=0.0, head_lift=ease(0, 0.4, 4.0, 4.8)),
                tig(look=(-0.8, 0.2), brows=0.8, mood='alert', tail=2.0)])

EP.shot('right', lines=['t5', 'w2'], gap=0.6, cam=fixed(*TWO), **DRY,
        actors=[whisk(eye=lambda tl, d: 0.75 if tl > 1.6 else 0.3, head_lift=0.5, smile=0.4),
                tig(look=(-0.8, 0.2), brows=lambda tl, d: 0.2 if tl < 1.8 else -0.3, smile=lambda tl, d: 0.8 if tl < 1.8 else 0.0,
                    paw_raise=lambda tl, d: 0.6 if 0.4 < tl < 1.4 else 0.0)])

# --- 7 Bruno on tiptoe
BRX, BRY, BRS = 345, 1404, 0.66
NAYA_AT = (535, 1414)
B_WIDE = (345, 1262, 2.05)
B_CLOSE = (350, 1240, 2.9)
naya = lambda **k: Actor('naya', 'sit', at=NAYA_AT, **k)

EP.shot('tiptoe', lines=['n6'], cam=move((370, 1290, 1.7), B_WIDE, 0, 4), **DRY, music='playful',
        props_back=[P('bruno_tip', BRX, BRY, BRS, tip=ease(0, 1, 3.0, 4.6), puff=ease(0, 1, 4.4, 6.0), wob=ease(0, 0.25, 5, 7.5),
                      smile=0.8, eye=0.7)],
        actors=[naya(look=(-0.8, -0.1), eye=0.75, tail=1.0)])

EP.shot('holding', lines=['n7'], gap=0.25, cam=move(B_CLOSE, (350, 1230, 3.1)), **DRY,
        props_back=[P('bruno_tip', BRX, BRY, BRS, tip=1, puff=1, wob=ease(0.3, 2.2), smile=ease(0.8, 0.0), eye=ease(0.7, 1.0),
                      brows=ease(0, -0.8))],
        actors=[naya(look=(-0.8, -0.2), eye=0.6)])

FALL0, FALL1 = 3.5, 4.2


def _fk(tl):
    return min(max((tl - FALL0) / (FALL1 - FALL0), 0), 1)


def _crash_cam(tl, d):
    a = 16 * math.exp(-(tl - FALL1) * 3.5) if tl >= FALL1 else 0
    return (B_WIDE[0] + math.sin(tl * 51) * a / 2.05, B_WIDE[1] + math.cos(tl * 43) * a / 2.05, B_WIDE[2])


EP.shot('topple', lines=['n8'], post=1.1, cam=FnCam(_crash_cam), **DRY,
        sfx=[(0.8, 'flap'), (FALL1, 'clang'), (FALL1, 'thud'), (FALL1 + 0.5, 'meow')],
        props_back=[P('bruno_tip', lambda tl, d: lerp(BRX, 222, _fk(tl) ** 1.5), lambda tl, d: lerp(BRY, BIN_TOP + 6, smooth(_fk(tl))), BRS,
                      tip=1, puff=1, wob=lambda tl, d: 2.2 if tl < FALL0 else 0,
                      rot=lambda tl, d: -0.1 * smooth((tl - 2.9) / 0.6) - 2.2 * _fk(tl) ** 2,
                      eye=1.0, brows=-0.9, look=lambda tl, d: (0.3, -0.9) if 1.2 < tl < 3.0 else (0.8, -0.2),
                      clip_bin=True, show=step(FALL1, 1, 0)),
                    P('legs_up', BIN[0], BIN_TOP, BRS, show=step(FALL1), kick=lambda tl, d: 1.0 if tl < FALL1 + 2 else 0.5),
                    P('binfront', BIN[0], BIN[1], BIN_S),
                    P('peel', lambda tl, d: BIN[0] + 30 + (tl - FALL1) * 70, lambda tl, d: BIN_TOP - 20 - 330 * (tl - FALL1) + 420 * (tl - FALL1) ** 2,
                      0.5, rot=lambda tl, d: tl * 9, show=lambda tl, d: 1 if FALL1 <= tl < FALL1 + 1.1 else 0)],
        props_front=[P('flybird', lambda tl, d: lerp(700, -40, (tl - 0.8) / 2.4), lambda tl, d: 1150 - 30 * math.sin((tl - 0.8) * 1.2), 0.5,
                       show=lambda tl, d: 1 if 0.8 < tl < 3.2 else 0)],
        actors=[naya(look=lambda tl, d: (-0.8, -0.5) if tl < FALL0 else (-0.9, 0.0), eye=lambda tl, d: 0.6 if tl < FALL1 else 1.0)])

EP.shot('unimpressed', lines=['n9'], cam=move(B_WIDE, (420, 1262, 2.05)), **DRY,
        props_back=[P('legs_up', BIN[0], BIN_TOP, BRS, kick=0.45), P('binfront', BIN[0], BIN[1], BIN_S)],
        actors=[Actor('naya', 'walk', at=NAYA_AT, to=(760, 1440), move=(0.7, 4.0), then=None, tail_up=1.0, eye=0.4)])

# --- 8 "cannot stand for long"
EP.shot('teach', lines=['w3'], cam=move(W_CLOSE, (W_CLOSE[0], W_CLOSE[1], 2.7)), **DRY, music='wise',
        actors=[whisk(eye=0.7, head_lift=0.7, smile=0.4), tig(look=(-0.6, -0.4))])

HB = (BIN[0], BIN_TOP - 4)
EP.shot('peel', lines=['w3b'], cam=move((235, 1215, 2.9), (235, 1205, 3.1)), **DRY,
        props_back=[P('bruno_head', HB[0], lambda tl, d: HB[1] + 70 - 78 * smooth((tl - 0.5) / 1.1), 0.62,
                      eye=lambda tl, d: 0.9 if tl < 3.4 else 0.45, look=lambda tl, d: (0.7, 0.1) if tl < 2.6 else (0.2, 0.8),
                      brows=-0.8, shake=lambda tl, d: 1.0 if 3.6 < tl < 4.3 else 0.0),
                    P('peel', lambda tl, d: HB[0] + 4 + max(0, tl - 3.9) * 110,
                      lambda tl, d: HB[1] + 70 - 78 * smooth((tl - 0.5) / 1.1) - 50 - 160 * max(0, tl - 3.9) + 520 * max(0, tl - 3.9) ** 2,
                      0.62, rot=lambda tl, d: max(0, tl - 3.9) * 8, show=lambda tl, d: 1 if tl < 4.9 else 0),
                    P('binfront', BIN[0], BIN[1], BIN_S)])

EP.shot('familiar', lines=['t6'], cam=move(T_CLOSE, (T_CLOSE[0], T_CLOSE[1], 2.8)), **DRY,
        actors=[whisk(eye=0.6, head_lift=0.6), tig(look=lambda tl, d: (-0.3, 0.7) if tl < 1.4 else (-0.8, 0.1), brows=-0.5, tail=1.0)])

EP.shot('tiring', lines=['w4'], cam=fixed(*TWO), **DRY,
        actors=[whisk(eye=0.6, head_lift=0.6, smile=0.7), tig(look=(-0.8, 0.2), brows=-0.6)])

EP.shot('weary', lines=['n10'], cam=move(T_CLOSE, (T_CLOSE[0], T_CLOSE[1] + 6, 3.0)), **DRY, tint=COOL, music='sad',
        actors=[tig(look=(-0.2, 0.6), brows=-0.9, eye=ease(0.9, 0.5), head_dy=ease(0, 12), tail=0.5)])

EP.shot('warm', lines=['w5'], cam=move(TWO, W_CLOSE, 0.5, 5), **DRY, music='wise',
        actors=[whisk(eye=0.75, head_lift=0.8, smile=0.6), tig(look=(-0.8, 0.1), brows=-0.3)])

# --- 9 the next morning: just the edge
EP.shot('edge', set='wall', lines=['n11'], cam=move((480, 1080, 1.2), (500, 1110, 1.45)), tint=GOLD, fade=True, music='reveal',
        sfx=[(0.2, 'footsteps')],
        actors=[Actor('tiger', 'walk', at=(-60, G), to=(TE, G), move=(0.1, 2.8), then='curl', scale=CS, tail_up=0.6,
                      eye=0.9, look=(0.2, 0.3), head_lift=0.3)])

RX = 800


def _rise(tl, d):
    if tl < 2.8:
        y = lerp(WY + 360, WY + 196, smooth((tl - 0.8) / 1.0))        # ears, then eyes, over the edge
    else:
        y = lerp(WY + 196, WY - 14, smooth((tl - 3.2) / 1.1))
    return (RX, y if tl < 4.4 else G, 'sit')


EP.shot('megh_back', set='wall', lines=['n12'], post=1.3, cam=move((520, 1100, 1.4), (590, 1110, 1.45), 0.8, 5.0), tint=GOLD,
        actors=[on('tiger', 'curl', TE, eye=0.9, look=(-0.3, 0.3), head_lift=0.3),
                Path('megh', _rise, behind=lambda tl: tl < 4.4, scale=CS, look=(-0.8, 0.1), brows=-0.4, mood='alert')],
        props_front=[P('paws', RX, WY - 34, 1.1, show=lambda tl, d: 1 if 1.5 < tl < 3.7 else 0)])

EP.shot('sorry', set='wall', lines=['t7'], gap=0.6, cam=move((500, 1140, 1.7), (470, 1150, 1.9)), tint=GOLD, music='calm',
        actors=[on('tiger', 'curl', TE, eye=0.85, look=lambda tl, d: (-0.4, 0.5) if tl < 4.4 else (0.7, 0.0), head_lift=0.55),
                on('megh', 'sit', RX, look=(-0.8, 0.2), brows=-0.3)])

EP.shot('together', set='wall', lines=['n13'], cam=move((560, 1130, 1.6), (520, 1150, 1.75), 2.5, 7.5), tint=GOLD, music='finale',
        sun=ease(1.0, 1.25, 3.5, 7.5), sfx=[(5.6, 'purr')],
        actors=[on('tiger', 'curl', TE, eye=lambda tl, d: 0.85 if tl < 6.0 else 0.0, look=(0.6, 0.0), head_lift=ease(0.55, 0.0, 5.4, 6.4),
                   smile=ease(0, 1, 4.6, 6)),
                Actor('megh', 'walk', at=(RX, G), to=(ME, G), move=(2.4, 4.4), then='curl', scale=CS, tail_up=0.5,
                      eye=lambda tl, d: 0.8 if tl < 6.3 else 0.0, smile=ease(0, 1, 4.6, 6))],
        props_front=[P('zzz', 520, G - 150, 1.0, a=ease(0, 1, 5.8, 7.0))])

EP.shot('room', set='wall', lines=['n14'], post=1.2, cam=move((520, 1150, 1.75), (540, 940, 1.05)), tint=(1.08, 1.0, 0.86), sun=1.3,
        sfx=[(0.5, 'purr')],
        actors=[on('tiger', 'curl', TE, eye=0.0, smile=1.0), on('megh', 'curl', ME, eye=0.0, smile=1.0)],
        props_front=[P('zzz', 520, G - 150, 1.0)])

EP.shot('end', set='wall', cam=fixed(540, 940, 1.05), tint=(1.08, 1.0, 0.86), sun=1.3, sfx=[(1.0, 'bell')],
        actors=[on('tiger', 'curl', TE, eye=0.0, smile=1.0), on('megh', 'curl', ME, eye=0.0, smile=1.0)],
        props_front=[P('zzz', 520, G - 150, 1.0, a=0.7)])
