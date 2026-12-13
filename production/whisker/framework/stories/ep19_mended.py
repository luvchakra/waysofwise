"""Episode 19: Worn Out, and Made New (healing).
Episode-only pieces live in this file: Tiger's kinked tail (a wrapper around the stock tail painter, active
only in this episode's process), the mended clay pot and the back of the tea stall, the tarp, Whisker's scar,
and the evening market (walking people, string lights, sacks)."""
import math, random
import cairo
import whisker.art as A
import whisker.engine as E
from whisker.engine import *

S = SPOTS
EP = Episode(
    id='ep19', title='Worn Out, and Made New',
    nugget='Your scars are your story.',
    nugget_sub="Healing isn't going back to how you were before. It's letting the wound close, "
               'and wearing the mend with pride.',
    source='Tao Te Ching, chapter 22', tod='morning', rain=False, seed=19)

EP.lines([
    ('n1', 'narrator', "Ever since the dustbin lid came crashing down on it, Tiger's tail had a bend in it. And Tiger hated it."),
    ('n3', 'narrator', 'Tiger licked it, and licked it, until the fur went thin, and pink, and sore.'),
    ('m1', 'mithu', 'Why is your tail wonky?'),
    ('n4', 'narrator', 'Tiger hid under the tarp for the rest of the day.'),
    ('t1', 'tiger', "It's ruined. I'm ruined. Everyone will stare at it forever."),
    ('w1', 'whisker', 'It would heal faster, if you let it.'),
    ('t2', 'tiger', "I'm trying to heal it!"),
    ('w2', 'whisker', 'You are trying to undo it. That is not the same thing.'),
    ('n5', 'narrator', 'Whisker led Tiger behind the tea stall.'),
    ('n6', 'narrator', 'On a shelf by the stove stood an old clay pot. Down one side ran a long crack, sealed with brass, that shone like gold.'),
    ('w3', 'whisker', 'His grandfather dropped it, the year the stall opened. He mended it, and he did not hide the mend.'),
    ('t3', 'tiger', "It's still broken."),
    ('w4', 'whisker', 'It was broken. Now, it is mended. A pot that was never dropped is just a pot. This one has a story.'),
    ('n7', 'narrator', 'Then Whisker turned his head, and showed Tiger a long, pale scar on his neck.'),
    ('w5', 'whisker', 'A dog. My first winter here. I thought I was ruined, too.'),
    ('n8', 'narrator', "It didn't look like ruin. It just looked like Whisker."),
    ('n9', 'narrator', 'That night, Tiger did the hardest thing, and left the tail alone.'),
    ('n10', 'narrator', 'Day by day, the fur grew back, soft and new.'),
    ('n11', 'narrator', 'Then came the evening of the big market. And little Mithu got lost in the crowd.'),
    ('t4', 'tiger', 'Mithu! Over here!'),
    ('n12', 'narrator', "But the kitten couldn't see over the feet."),
    ('n13', 'narrator', 'So Tiger climbed onto a crate, and held the bent tail high. A striped flag, with a bend in it.'),
    ('m2', 'mithu', 'I found you, because of your wonky tail! Nobody else has a tail like that.'),
    ('t5', 'tiger', "It's mended. Not straight. Just mended."),
    ('w6', 'whisker', 'Bend, and you become whole. Be worn, and you become new.'),
])


def lt(shot, lid):
    for s in EP.shots:
        if s.name == shot:
            return dict(s.line_at)[lid]
    return 0.0


# ================================================================ Tiger's kinked tail
TAIL = dict(sore=0.0, lift=0.0, flag=0.0, glow=0.0)
_stock_tail = A._tail


def _bez(p, u):
    a, b, c, d = p
    v = 1 - u
    return (v ** 3 * a[0] + 3 * v * v * u * b[0] + 3 * v * u * u * c[0] + u ** 3 * d[0],
            v ** 3 * a[1] + 3 * v * v * u * b[1] + 3 * v * u * u * c[1] + u ** 3 * d[1])


def _kinked_tail(ctx, P, pts, width, s):
    if P is not TIGER:
        return _stock_tail(ctx, P, pts, width, s)
    p = [tuple(q) for q in pts[:4]]
    p0 = p[0]
    walk = (s == 1 and width == 24)

    def blend(k, offs):
        for i in range(1, 4):
            tx, ty = p0[0] + offs[i - 1][0] * s, p0[1] + offs[i - 1][1] * s
            p[i] = (lerp(p[i][0], tx, k), lerp(p[i][1], ty, k))
    if not walk and abs(width / s - 24) < 0.5:   # sitting: the tail rises, then juts sideways at the bend
        sway = (p[3][1] - (p0[1] - 56 * s)) * 0.5
        p[1] = (p0[0] + 74 * s, p0[1] + 2 * s)
        p[2] = (p0[0] + 112 * s, p0[1] - 34 * s + sway * 0.5)
        p[3] = (p0[0] + 150 * s, p0[1] - 104 * s + sway)
    if TAIL['lift'] > 0 and not walk:      # tail pulled round to the mouth
        blend(TAIL['lift'], ((78, -4), (128, -74), (60, -138)))
    if TAIL['flag'] > 0 and not walk:      # tail held straight up like a flag
        blend(TAIL['flag'], ((62, -70), (78, -250), (62, -430)))
    N, K = 26, 17
    line = [_bez(p, i / N) for i in range(N + 1)]
    kx, ky = line[K]
    ang = -0.95 if walk else 0.95
    ca, sa = math.cos(ang), math.sin(ang)
    for i in range(K + 1, N + 1):
        dx, dy = line[i][0] - kx, line[i][1] - ky
        line[i] = (kx + dx * ca - dy * sa, ky + dx * sa + dy * ca)
    if TAIL['glow'] > 0:
        gx, gy = line[-4]
        ctx.set_source(rad_grad(gx, gy, 4 * s, 210 * s, [(0, (1, 0.9, 0.55, 0.5 * TAIL['glow'])), (1, (1, 0.85, 0.5, 0))]))
        ctx.arc(gx, gy, 210 * s, 0, 2 * math.pi)
        ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)

    def path():
        ctx.move_to(*line[0])
        for q in line[1:]:
            ctx.line_to(*q)
    for col, w in ((P['line'], width + 8 * s), (P['body'], width)):
        path()
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    ctx.set_dash([10 * s, 18 * s])
    path()
    setc(ctx, P['stripe'])
    ctx.set_line_width(width * 0.9)
    ctx.stroke()
    ctx.set_dash([])
    # cream tip
    ctx.move_to(*line[-2])
    ctx.line_to(*line[-1])
    setc(ctx, P['white'])
    ctx.set_line_width(width * 0.8)
    ctx.stroke()
    # crease at the bend
    d0 = (line[K][0] - line[K - 2][0], line[K][1] - line[K - 2][1])
    n = math.hypot(*d0) or 1
    nx, ny = -d0[1] / n, d0[0] / n
    setc(ctx, P['line'], 0.55)
    ctx.set_line_width(2.4 * s)
    ctx.move_to(kx - nx * width * 0.42, ky - ny * width * 0.42)
    ctx.line_to(kx + nx * width * 0.1, ky + ny * width * 0.1)
    ctx.stroke()
    so = TAIL['sore']
    if so > 0.01:
        ctx.save()
        ctx.translate(kx, ky)
        ctx.rotate(math.atan2(d0[1], d0[0]))
        ellipse(ctx, 0, 0, width * 0.95, width * 0.47)
        ctx.set_source(rad_grad(0, 0, 1, width * 0.95, [(0, (0.98, 0.62, 0.6, so)), (0.7, (0.97, 0.7, 0.66, 0.9 * so)),
                                                        (1, (0.97, 0.72, 0.66, 0))]))
        ctx.fill()
        setc(ctx, (0.8, 0.3, 0.3, 0.75 * so))
        ctx.set_line_width(1.6 * s)
        for dx in (-0.4, -0.05, 0.3):
            ctx.move_to(dx * width, -width * 0.16)
            ctx.line_to(dx * width + width * 0.1, width * 0.14)
            ctx.stroke()
        ctx.restore()


A._tail = _kinked_tail
E.foreground = lambda ctx, t: None     # the blue drum is placed per shot (props_back) so cats can sit on it


def tailstate(ctx, x, y, s=1.0, t=0.0, sore=0.0, lift=0.0, flag=0.0, glow=0.0):
    TAIL.update(sore=sore, lift=lift, flag=flag, glow=glow)


def TS(sore=0.0, lift=0.0, flag=0.0, glow=0.0):
    return ('tailstate', 0, 0, 1, dict(sore=sore, lift=lift, flag=flag, glow=glow))


# ================================================================ props
def sparkle(ctx, x, y, r, a=1.0):
    if a <= 0.02 or r <= 0.2:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.set_source(rad_grad(0, 0, 0, r * 1.6, [(0, (1, 0.97, 0.75, 0.55 * a)), (1, (1, 0.9, 0.5, 0))]))
    ctx.arc(0, 0, r * 1.6, 0, 2 * math.pi)
    ctx.fill()
    for rot, k in ((0, 1.0), (math.pi / 4, 0.45)):
        ctx.save()
        ctx.rotate(rot)
        ctx.move_to(0, -r * k)
        for i in range(4):
            ang = i * math.pi / 2
            ctx.line_to(math.sin(ang) * r * k, -math.cos(ang) * r * k)
            ctx.line_to(math.sin(ang + math.pi / 4) * r * k * 0.16, -math.cos(ang + math.pi / 4) * r * k * 0.16)
        ctx.close_path()
        setc(ctx, (1, 1, 0.92, a))
        ctx.fill()
        ctx.restore()
    ctx.restore()


CRACK = [(-18, -334), (-36, -292), (-8, -250), (-44, -200), (-20, -150), (-52, -100), (-28, -55), (-46, -8)]
BRANCH = [[(-8, -250), (28, -236), (50, -204)], [(-20, -150), (-72, -138), (-96, -112)], [(-52, -100), (-22, -84)]]


def matka(ctx, x, y, s=1.0, t=0.0, shine=1.0, glow=0.0):
    """Old clay water pot with a crack mended in brass. (x, y) = centre of the base."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    setc(ctx, (0.08, 0.04, 0.02, 0.4))
    ellipse(ctx, 14, 4, 150, 18)
    ctx.fill()
    ctx.move_to(-62, 0)
    ctx.curve_to(-152, -20, -192, -170, -122, -258)
    ctx.curve_to(-92, -298, -62, -306, -62, -334)
    ctx.line_to(-84, -360)
    ctx.line_to(84, -360)
    ctx.line_to(62, -334)
    ctx.curve_to(62, -306, 92, -298, 122, -258)
    ctx.curve_to(192, -170, 152, -20, 62, 0)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source(rad_grad(-70, -220, 10, 330, [(0, hexc('#eba56c')), (0.45, hexc('#c26d3c')), (1, hexc('#6a3018'))]))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    # painted bands and age marks
    setc(ctx, '#f4e2c0', 0.75)
    ctx.set_line_width(5)
    for yy in (-282, -268):
        ctx.move_to(-140, yy + 10)
        ctx.curve_to(-60, yy + 24, 60, yy + 24, 140, yy + 10)
        ctx.stroke()
    ctx.set_dash([4, 14])
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(8)
    ctx.move_to(-150, -232)
    ctx.curve_to(-60, -214, 60, -214, 150, -232)
    ctx.stroke()
    ctx.set_dash([])
    rnd = random.Random(5)
    for _ in range(26):
        setc(ctx, '#5a2a14', 0.16)
        ellipse(ctx, rnd.uniform(-150, 150), rnd.uniform(-240, -10), rnd.uniform(6, 22), rnd.uniform(4, 12))
        ctx.fill()
    setc(ctx, (0.2, 0.08, 0.04, 0.35))
    ellipse(ctx, 150, -110, 80, 200)
    ctx.fill()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    ellipse(ctx, 0, -360, 84, 15)
    fill_stroke(ctx, '#4a2412', 5)
    ellipse(ctx, 0, -357, 66, 9)
    setc(ctx, '#2a1208')
    ctx.fill()
    # the brass seam
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if glow > 0:
        for (px, py) in CRACK[1::2]:
            ctx.set_source(rad_grad(px, py, 2, 120, [(0, (1, 0.85, 0.4, 0.3 * glow)), (1, (1, 0.8, 0.4, 0))]))
            ctx.arc(px, py, 120, 0, 2 * math.pi)
            ctx.fill()

    def seam(lw, col):
        for ln, k in [(CRACK, 1.0)] + [(b, 0.6) for b in BRANCH]:
            ctx.move_to(*ln[0])
            for q in ln[1:]:
                ctx.line_to(*q)
            ctx.set_line_width(lw * k)
            if isinstance(col, cairo.Pattern):
                ctx.set_source(col)
            else:
                setc(ctx, col)
            ctx.stroke()
    seam(21, '#4a2a0c')
    seam(15, lin_grad(-80, -340, 60, 0, [(0, hexc('#fff0a8')), (0.3, hexc('#f2c644')), (0.6, hexc('#c8922a')),
                                        (0.8, hexc('#f6d660')), (1, hexc('#b07a1e'))]))
    ctx.save()
    ctx.translate(-3, -2)
    seam(3.5, (1, 0.98, 0.8, 0.8))
    ctx.restore()
    # hammer marks
    setc(ctx, '#8a5a14', 0.6)
    for i in range(len(CRACK) - 1):
        a, b = CRACK[i], CRACK[i + 1]
        for k in (0.3, 0.7):
            ellipse(ctx, lerp(a[0], b[0], k), lerp(a[1], b[1], k), 2.6, 2.6)
            ctx.fill()
    if shine > 0:
        # a glint that runs down the seam, plus small twinkles
        f = (t * 0.32) % 1.0
        seg = f * (len(CRACK) - 1)
        i = min(int(seg), len(CRACK) - 2)
        k = seg - i
        gx, gy = lerp(CRACK[i][0], CRACK[i + 1][0], k), lerp(CRACK[i][1], CRACK[i + 1][1], k)
        sparkle(ctx, gx, gy, 30 * shine, math.sin(f * math.pi) ** 0.5 * shine)
        for (px, py), ph in zip((CRACK[1], CRACK[3], BRANCH[0][2], CRACK[6], BRANCH[1][2]), (0.0, 1.7, 2.9, 4.1, 5.2)):
            tw = max(0.0, math.sin(t * 2.2 + ph)) ** 3
            sparkle(ctx, px, py, 20 * tw * shine, tw * shine)
    ctx.restore()


def stallback(ctx, x, y, s=1.0, t=0.0, shine=1.0, glow=0.5):
    """The back of the tea stall: stove, counter, shelf and the mended pot. Covers the whole frame."""
    ctx.rectangle(-300, -300, 1700, 3000)
    ctx.set_source(lin_grad(0, 300, 0, 1700, [(0, hexc('#2c1a14')), (1, hexc('#5c3826'))]))
    ctx.fill()
    # plank wall
    rnd = random.Random(3)
    for k in range(-2, 12):
        xx = k * 118 + 30
        ctx.rectangle(xx, -300, 112, 1960)
        setc(ctx, mix('#4a2c1e', '#6a4028', rnd.random()), 0.55)
        ctx.fill()
        setc(ctx, '#1e100a', 0.6)
        ctx.set_line_width(4)
        ctx.move_to(xx, -300)
        ctx.line_to(xx, 1660)
        ctx.stroke()
    # floor
    ctx.rectangle(-300, 1650, 1700, 1000)
    ctx.set_source(lin_grad(0, 1650, 0, 2000, [(0, hexc('#6a5040')), (1, hexc('#34261e'))]))
    ctx.fill()
    setc(ctx, '#1e120c')
    ctx.set_line_width(5)
    ctx.move_to(-300, 1650)
    ctx.line_to(1400, 1650)
    ctx.stroke()
    flick = 0.9 + 0.1 * math.sin(t * 11) * math.sin(t * 4.3)
    FX, FY = 250, 1330
    ctx.set_source(rad_grad(FX, FY, 20, 1150, [(0, (1, 0.62, 0.25, 0.62 * flick)), (0.4, (1, 0.55, 0.22, 0.24 * flick)),
                                               (1, (1, 0.5, 0.2, 0))]))
    ctx.rectangle(-300, -300, 1700, 3000)
    ctx.fill()
    # counter
    for lx in (90, 440):
        ctx.rectangle(lx, 1410, 26, 250)
        fill_stroke(ctx, '#4a2a18', 4)
    ctx.rectangle(60, 1392, 440, 30)
    fill_stroke(ctx, '#7a4a2a', 4)
    # clay stove with fire
    ctx.move_to(150, 1392)
    ctx.curve_to(140, 1300, 170, 1262, 250, 1262)
    ctx.curve_to(330, 1262, 360, 1300, 350, 1392)
    ctx.close_path()
    fill_stroke(ctx, '#8a5236', 4)
    ctx.move_to(200, 1392)
    ctx.curve_to(200, 1330, 300, 1330, 300, 1392)
    ctx.close_path()
    fill_stroke(ctx, '#2a120a', 3)
    for k in range(5):
        ph = t * 7 + k * 1.3
        fx = 215 + k * 18
        h = 34 + 16 * math.sin(ph) + 8 * math.sin(ph * 2.3)
        ctx.move_to(fx - 10, 1392)
        ctx.curve_to(fx - 12, 1392 - h * 0.5, fx - 2, 1392 - h * 0.7, fx + math.sin(ph) * 4, 1392 - h)
        ctx.curve_to(fx + 4, 1392 - h * 0.6, fx + 12, 1392 - h * 0.4, fx + 10, 1392)
        ctx.close_path()
        setc(ctx, '#ffb030' if k % 2 else '#ff7a20', 0.95)
        ctx.fill()
    # kettle on the stove
    ellipse(ctx, 250, 1222, 62, 46)
    fill_stroke(ctx, '#b9bcc0', 4)
    ellipse(ctx, 250, 1182, 34, 9)
    fill_stroke(ctx, '#8d9096', 3)
    ctx.move_to(306, 1218)
    ctx.curve_to(340, 1210, 348, 1180, 366, 1172)
    setc(ctx, LINE)
    ctx.set_line_width(13)
    ctx.stroke()
    ctx.move_to(306, 1218)
    ctx.curve_to(340, 1210, 348, 1180, 366, 1172)
    setc(ctx, '#b9bcc0')
    ctx.set_line_width(7)
    ctx.stroke()
    ctx.arc(250, 1196, 52, math.pi * 1.1, math.pi * 1.9)
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    for k in range(3):
        f = (t * 0.45 + k * 0.33) % 1
        setc(ctx, (1, 1, 1, 0.2 * (1 - f)))
        ellipse(ctx, 372 + math.sin((t + k) * 2) * 12, 1160 - f * 190, 12 + f * 34, 10 + f * 24)
        ctx.fill()
    # shelf with brackets
    setc(ctx, (0.05, 0.02, 0.01, 0.35))
    ctx.rectangle(400, 1176, 620, 26)
    ctx.fill()
    for bx in (450, 950):
        poly(ctx, [(bx, 1176), (bx + 16, 1176), (bx + 16, 1250), (bx, 1196)])
        fill_stroke(ctx, '#3a2014', 3)
    ctx.rectangle(390, 1150, 640, 28)
    fill_stroke(ctx, '#8a5630', 4)
    # tumblers and a tin
    for k in range(3):
        gx = 880 + k * 36
        poly(ctx, [(gx - 13, 1104), (gx + 13, 1104), (gx + 10, 1150), (gx - 10, 1150)])
        fill_stroke(ctx, (0.95, 0.95, 0.9, 0.55), 3)
    ctx.rectangle(428, 1092, 62, 58)
    fill_stroke(ctx, '#3f7d6a', 4)
    ctx.rectangle(424, 1082, 70, 14)
    fill_stroke(ctx, '#c9a24a', 3)
    matka(ctx, 660, 1150, 1.0, t, shine=shine, glow=glow)
    # warm rim light on the floor
    ctx.set_source(rad_grad(540, 1800, 10, 700, [(0, (1, 0.75, 0.45, 0.14)), (1, (1, 0.7, 0.4, 0))]))
    ctx.rectangle(-300, 1650, 1700, 800)
    ctx.fill()


def tarp(ctx, x, y, s=1.0, t=0.0, eyes=1.0):
    """Blue tarp thrown over crates, with Tiger hiding underneath. (x, y) = ground centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # dark hollow
    ctx.move_to(-150, 0)
    ctx.curve_to(-120, -110, 120, -110, 160, 0)
    ctx.close_path()
    setc(ctx, '#12100e')
    ctx.fill()
    # eyes in the dark
    bl = 0.12 if (t % 3.1) < 0.14 else 1.0
    for ex in (-30, 30):
        ellipse(ctx, ex + 6, -44, 17, 19 * bl * eyes)
        setc(ctx, '#f7d43a')
        ctx.fill()
        ellipse(ctx, ex + 10, -42, 6, 14 * bl * eyes)
        setc(ctx, '#1a1210')
        ctx.fill()
    # tarp
    ctx.move_to(-230, 6)
    ctx.curve_to(-200, -150, -150, -250, -60, -262)
    ctx.curve_to(40, -280, 150, -240, 190, -170)
    ctx.curve_to(220, -110, 235, -50, 250, 6)
    ctx.line_to(176, 2)
    ctx.curve_to(130, -120, -110, -124, -160, 2)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source(lin_grad(-230, -260, 250, 0, [(0, hexc('#5aa0d8')), (0.5, hexc('#2f6fb0')), (1, hexc('#1e4a80'))]))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    ctx.set_line_width(5)
    for (a, b, c, d) in (((-150, -240), (-170, -150), (-190, -80), (-196, 0)), ((-40, -264), (-70, -200), (-120, -150), (-150, -60)),
                         ((60, -268), (90, -210), (130, -160), (160, -70)), ((150, -230), (190, -150), (214, -80), (226, 0))):
        ctx.move_to(*a)
        ctx.curve_to(*b, *c, *d)
        setc(ctx, '#173a66', 0.6)
        ctx.stroke()
    setc(ctx, (1, 1, 1, 0.16))
    ellipse(ctx, -60, -230, 90, 22)
    ctx.fill()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    # eyelets and a brick holding it down
    for ex in (-206, 226):
        ellipse(ctx, ex, -12, 6, 6)
        fill_stroke(ctx, '#c9ced6', 2)
    ctx.rectangle(196, -30, 70, 32)
    fill_stroke(ctx, '#a5523a', 4)
    ctx.restore()
    # the bent tail tip poking out
    sw = math.sin(t * 1.4) * 5 * s
    _kinked_tail(ctx, TIGER, [(x - 100 * s, y - 14 * s), (x - 150 * s, y - 2 * s), (x - 215 * s, y + 10 * s + sw),
                              (x - 262 * s, y + 4 * s + sw)], 15 * s, s * 0.6)


def scar(ctx, x, y, s=1.0, t=0.0, a=1.0, glow=0.0):
    """Old pale scar on the side of Whisker's neck. (x, y, s) = Whisker's ground centre and scale."""
    if a <= 0.01:
        return
    pts = [(-40, -146), (-52, -128), (-58, -108), (-66, -90), (-70, -70)]
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if glow > 0:
        ctx.set_source(rad_grad(-56, -108, 4, 80, [(0, (1, 0.95, 0.8, 0.45 * glow)), (1, (1, 0.9, 0.7, 0))]))
        ctx.arc(-56, -108, 80, 0, 2 * math.pi)
        ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for col, lw in (((0.36, 0.38, 0.44, 0.8 * a), 9.5), ((0.95, 0.88, 0.86, a), 5.5)):
        ctx.move_to(*pts[0])
        ctx.curve_to(*pts[1], *pts[2], *pts[3])
        ctx.line_to(*pts[4])
        ctx.set_source_rgba(*col)
        ctx.set_line_width(lw)
        ctx.stroke()
    ctx.set_source_rgba(0.95, 0.88, 0.86, a)
    ctx.set_line_width(2.6)
    for (px, py) in ((-46, -134), (-55, -116), (-62, -98), (-68, -80)):
        ctx.move_to(px - 9, py - 3)
        ctx.line_to(px + 9, py + 4)
        ctx.stroke()
    ctx.restore()


def tears(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Mithu's tears. (x, y, s) = Mithu's ground centre and scale."""
    hs = s * 1.05
    hy = y - 205 * s
    for side, ph in ((-1, 0.0), (1, 0.45)):
        f = (t * 1.1 + ph) % 1
        px, py = x + side * 33 * hs, hy + 14 * hs + f * f * 70 * s
        ctx.move_to(px, py - 11 * s)
        ctx.curve_to(px + 8 * s, py, px + 5 * s, py + 8 * s, px, py + 8 * s)
        ctx.curve_to(px - 5 * s, py + 8 * s, px - 8 * s, py, px, py - 11 * s)
        ctx.set_source_rgba(0.62, 0.86, 1.0, 0.9 * a * (1 - f * 0.7))
        ctx.fill_preserve()
        ctx.set_source_rgba(0.2, 0.4, 0.6, 0.7 * a * (1 - f * 0.7))
        ctx.set_line_width(1.6 * s)
        ctx.stroke()


CLOTH = ['#c8483e', '#e0a030', '#3f7fa8', '#5a8a4a', '#8a4a8a', '#d8d0c0', '#c86a2a', '#2f6f7a', '#b83a6a', '#e8c860']
SKIN = ['#b98060', '#a06a4a', '#8a563a', '#c89474']


def person(ctx, x, y, s, phase, seed, face=1, dark=0.0):
    """A market-goer seen from the side, walking. (x, y) = feet. About 900 units tall at s=1."""
    rnd = random.Random(seed)
    kind = rnd.choice(['sari', 'kurta', 'pants', 'lungi', 'kurta'])
    c1, c2 = rnd.sample(CLOTH, 2)
    skin = rnd.choice(SKIN)
    bag = rnd.random() < 0.6
    D = '#141826'
    tone = lambda c: mix(c, D, dark)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s * face, s)
    bob = abs(math.sin(phase)) * 10
    lw = 5

    def leg(off, far):
        a = math.sin(phase + off) * 0.34
        ctx.save()
        ctx.translate(0, -440 - bob)
        ctx.rotate(a)
        col = c2 if kind in ('pants', 'kurta') else skin
        ctx.rectangle(-30, 0, 60, 400)
        fill_stroke(ctx, tone(mix(col, '#000000', 0.25 if far else 0)), lw)
        ctx.move_to(-32, 398)
        ctx.line_to(-32, 440)
        ctx.line_to(64, 440)
        ctx.curve_to(64, 418, 40, 404, 30, 398)
        ctx.close_path()
        fill_stroke(ctx, tone('#5a3a24'), lw)
        ctx.restore()
    leg(math.pi, True)
    leg(0, False)
    # garment
    hem = {'sari': -60, 'lungi': -150, 'kurta': -300, 'pants': -400}[kind]
    hw = {'sari': 120, 'lungi': 105, 'kurta': 100, 'pants': 82}[kind]
    sway = math.sin(phase) * 14
    ctx.move_to(-70, -770 - bob)
    ctx.line_to(74, -770 - bob)
    ctx.curve_to(96, -600 - bob, hw + sway, hem - 60 - bob, hw + sway, hem - bob)
    ctx.line_to(-hw + sway, hem - bob)
    ctx.curve_to(-hw + sway, hem - 60 - bob, -92, -600 - bob, -70, -770 - bob)
    ctx.close_path()
    path = ctx.copy_path()
    setc(ctx, tone(c1))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    setc(ctx, tone(mix(c1, '#000000', 0.3)))
    ellipse(ctx, -110, -400, 70, 420)
    ctx.fill()
    if kind in ('sari', 'lungi'):
        setc(ctx, tone(c2))
        ctx.rectangle(-200, hem - 46 - bob, 400, 22)
        ctx.fill()
    if kind == 'sari':
        ctx.move_to(-80, -770)
        ctx.line_to(90, -430)
        ctx.set_line_width(46)
        ctx.stroke()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, mix(LINE + (1,), D, dark))
    ctx.set_line_width(lw)
    ctx.stroke()
    # arm and bag
    aa = math.sin(phase + math.pi) * 0.28
    ctx.save()
    ctx.translate(10, -740 - bob)
    ctx.rotate(aa)
    ctx.rectangle(-22, 0, 44, 300)
    fill_stroke(ctx, tone(mix(c1, '#ffffff', 0.12)), lw)
    ellipse(ctx, 0, 312, 24, 26)
    fill_stroke(ctx, tone(skin), lw)
    if bag:
        ctx.move_to(-60, 340)
        ctx.line_to(60, 340)
        ctx.line_to(74, 500)
        ctx.line_to(-74, 500)
        ctx.close_path()
        fill_stroke(ctx, tone(rnd.choice(['#d8c8a0', '#7a9a5a', '#c87a4a'])), lw)
        for k, vc in enumerate(('#5a9a3a', '#e05a3a', '#e8b030')):
            ellipse(ctx, -34 + k * 34, 338, 22, 20)
            fill_stroke(ctx, tone(vc), 4)
    ctx.restore()
    # head
    ctx.rectangle(-22, -812 - bob, 44, 50)
    setc(ctx, tone(skin))
    ctx.fill()
    ellipse(ctx, 6, -860 - bob, 58, 64)
    fill_stroke(ctx, tone(skin), lw)
    ctx.arc(0, -872 - bob, 62, math.pi * 0.95, math.pi * 2.02)
    ctx.line_to(-10, -850 - bob)
    ctx.close_path()
    fill_stroke(ctx, tone('#2a1c16' if kind != 'lungi' else '#d8d0c0'), lw)
    ctx.restore()


def crowd(ctx, x, y, s=1.0, t=0.0, n=5, seed=1, speed=60.0, dark=0.0, lo=-260.0, hi=1340.0, amt=1.0):
    """A stream of walkers along ground line y. Walkers alternate direction. amt thins the crowd."""
    rnd = random.Random(seed * 77)
    span = hi - lo
    people = []
    for i in range(n):
        d = 1 if (i + seed) % 2 == 0 else -1
        v = speed * rnd.uniform(0.75, 1.3)
        base = lo + span * (i + rnd.uniform(-0.25, 0.25)) / n
        px = lo + ((base - lo) + d * v * t) % span
        py = y + rnd.uniform(-22, 22)
        if i >= n * amt:
            continue
        people.append((py, px, d, v, rnd.randrange(10 ** 6), rnd.uniform(0.92, 1.08), rnd.uniform(0, 6)))
    for py, px, d, v, sd, k, ph in sorted(people):
        setc(ctx, (0.05, 0.03, 0.05, 0.3))
        ellipse(ctx, px, py + 4 * s, 110 * s, 16 * s)
        ctx.fill()
        person(ctx, px, py, s * k, t * v / (62 * s * k) + ph, sd, face=d, dark=dark)


def lights(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Strings of market bulbs across the lane, plus a warm wash."""
    ctx.set_source(rad_grad(540, 1250, 60, 1100, [(0, (1, 0.72, 0.4, 0.22 * a)), (1, (1, 0.6, 0.3, 0))]))
    ctx.rectangle(-200, 200, 1500, 2300)
    ctx.fill()
    cols = ['#ffd27a', '#ff9a6a', '#ffe9a8', '#ff7a7a', '#9ae0ff', '#ffd27a']
    for j, (x0, y0, x1, y1, sag, n) in enumerate(((40, 940, 1040, 900, 90, 13), (200, 1000, 900, 1030, 60, 9),
                                                  (-20, 760, 1100, 800, 130, 15))):
        ctx.move_to(x0, y0)
        ctx.curve_to(lerp(x0, x1, 0.33), lerp(y0, y1, 0.33) + sag, lerp(x0, x1, 0.66), lerp(y0, y1, 0.66) + sag, x1, y1)
        setc(ctx, '#1a1418')
        ctx.set_line_width(3)
        ctx.stroke()
        for i in range(1, n):
            u = i / n
            bx = lerp(x0, x1, u)
            by = lerp(y0, y1, u) + sag * 3 * u * (1 - u) * 1.0 + 12
            tw = 0.8 + 0.2 * math.sin(t * 3 + i * 1.7 + j)
            c = hexc(cols[(i + j) % len(cols)])
            ctx.set_source(rad_grad(bx, by, 2, 46, [(0, c[:3] + (0.7 * tw * a,)), (1, c[:3] + (0,))]))
            ctx.arc(bx, by, 46, 0, 2 * math.pi)
            ctx.fill()
            ellipse(ctx, bx, by, 8, 10)
            setc(ctx, mix(c, '#ffffff', 0.5))
            ctx.fill()


def sacks(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for (dx, dy, w, h, col) in ((-70, 0, 92, 120, '#c9ab7a'), (60, 0, 100, 132, '#b8975f'), (-4, -112, 96, 110, '#d6bc8c')):
        ctx.move_to(dx - w, dy)
        ctx.curve_to(dx - w * 1.15, dy - h * 0.5, dx - w * 0.9, dy - h, dx - w * 0.3, dy - h)
        ctx.line_to(dx + w * 0.3, dy - h)
        ctx.curve_to(dx + w * 0.9, dy - h, dx + w * 1.15, dy - h * 0.5, dx + w, dy)
        ctx.close_path()
        fill_stroke(ctx, col, 5)
        ctx.move_to(dx - w * 0.3, dy - h)
        ctx.line_to(dx - w * 0.1, dy - h - 20)
        ctx.line_to(dx + w * 0.15, dy - h - 16)
        ctx.line_to(dx + w * 0.3, dy - h)
        fill_stroke(ctx, mix(col, '#000000', 0.2), 4)
        setc(ctx, mix(col, '#000000', 0.3))
        ctx.set_line_width(4)
        for k in (0.35, 0.65):
            ctx.move_to(dx - w * 0.9, dy - h * k)
            ctx.curve_to(dx - w * 0.3, dy - h * k + 12, dx + w * 0.3, dy - h * k + 12, dx + w * 0.9, dy - h * k)
            ctx.stroke()
    ctx.restore()


def bigcrate(ctx, x, y, s=1.0, t=0.0):
    A.crate(ctx, x - 110 * s, y, 220 * s, 180 * s, '#b07c4a')


PROPS.update(tailstate=tailstate, stallback=stallback, matka=matka, tarp=tarp, scar=scar, tears=tears, crowd=crowd,
             lights=lights, sacks=sacks, bigcrate=bigcrate)

# ================================================================ staging
W_AT = (410, 1785)             # Whisker on the cardboard
T_AT = (690, 1800)             # Tiger beside him
T_SUN = (600, 1780)            # Tiger alone in the opening shots
TARP = (330, 1500)
NOPUD = dict(puddle_on=False)
EVE = dict(tod='sunset', **NOPUD)
DRUM = ('drum', 120, 1720, 1.05)
SW, ST = (330, 1810), (770, 1820)      # Whisker and Tiger behind the tea stall
TS_T = 0.84 * 0.68                     # Tiger's on-screen scale near the camera
MKT = dict(tod='night', tint=(0.97, 0.84, 0.8), glow=1.0, **NOPUD)
CR = (760, 1800)                       # the crate in the market
T_UP = (CR[0], CR[1] - 180)            # Tiger on top of it
M_LOST = (330, 1760)


def SH(name, ts=None, back=(), front=(), drum=True, **kw):
    pb = [ts or TS()] + ([DRUM] if drum else []) + list(back)
    return EP.shot(name, props_back=pb, props_front=list(front), **kw)


def W_CURL(at=W_AT, **k):
    return Actor('whisker', 'curl', at=at, **k)


def lookx(a, b, t0, t1, y=0.0):
    e = ease(a, b, t0, t1)
    return lambda tl, d: (e(tl, d), y)


def tail_pt(at, sc=None):
    """Roughly where the bend of Tiger's sitting tail is on screen."""
    s = (sc if sc is not None else E.depth_scale(at[1])) * 0.68
    return (at[0] + 185 * s, at[1] - 90 * s)


# 1 title
SH('title', dur=5.8, cam=move((540, 800, 1.02), (560, 1500, 1.25), 0.5, 5.8), music='intro', **NOPUD, rays=0.4,
   actors=[W_CURL(), Actor('tiger', 'sit', at=T_AT, look=(0.7, 0.8), brows=0.5, eye=0.85)])

# 2 the bend
KX, KY = tail_pt(T_SUN)
SH('bend', lines=['n1'], pre=0.4, post=0.4, music='sad', **NOPUD, rays=0.4, sfx=[(2.3, 'thud')],
   cam=move((T_SUN[0] + 20, 1690, 2.0), (KX - 10, KY - 30, 3.6), 1.6, 6.5),
   actors=[Actor('tiger', 'sit', at=T_SUN, look=lookx(0.0, 0.85, 0.8, 2.0, y=0.8), eye=ease(0.9, 0.6, 5, 7.5), brows=ease(0, 1.2, 4, 7.5),
                 head_dx=ease(0, 14, 0.8, 2.0), tilt=ease(0, 0.12, 0.8, 2.0), tail=1.0)])

# 4 licking it sore
SH('lick', lines=['n3'], pre=0.4, post=0.55, **NOPUD, rays=0.3,
   ts=TS(sore=ease(0, 1, 2.0, 6.0), lift=ease(0, 1, 0.2, 1.2)),
   cam=move((T_SUN[0] + 40, 1670, 2.6), (T_SUN[0] + 52, 1668, 3.5), 2.0, 6.5),
   actors=[Actor('tiger', 'sit', at=T_SUN, look=(0.8, 0.9), eye=0.45, brows=0.7, talk=False,
                 head_dx=ease(14, 34, 0.2, 1.2), head_dy=ease(0, 46, 0.2, 1.2), tilt=ease(0.12, 0.34, 0.2, 1.2),
                 mouth=lambda tl, d: 0.75 * abs(math.sin(tl * 4.2)) * smooth((tl - 1.0) / 0.4) * (1 - smooth((tl - (d - 1.6)) / 0.6)))])

# 5 Mithu asks
M_AT = (840, 1800)
SH('wonky', lines=['m1'], pre=1.4, post=0.85, music='playful', **NOPUD, rays=0.35, ts=TS(sore=1.0),
   sfx=[(0.1, 'footsteps')], cam=move((690, 1650, 1.9), (700, 1660, 2.15)),
   actors=[Actor('tiger', 'sit', at=(560, 1790), look=lookx(0.3, 0.8, 0.8, 1.6, y=0.1),
                 eye=lambda tl, d: lerp(0.9, 1.25, smooth((tl - lt('wonky', 'm1') - 1.2) / 0.4)), mood='alert',
                 brows=lambda tl, d: -0.9 * smooth((tl - lt('wonky', 'm1') - 1.2) / 0.5),
                 head_dy=lambda tl, d: 10 * smooth((tl - lt('wonky', 'm1') - 1.8) / 0.8)),
           Actor('mithu', 'walk', at=(1060, 1800), to=M_AT, move=(0, 1.4), then='sit', look=(-0.8, 0.5), smile=0.5,
                 tilt=lambda tl, d: 0.2 * smooth((tl - 1.5) / 0.5), eye=1.1)])

# 6 under the tarp
SH('tarp', lines=['n4'], pre=0.4, post=0.4, music='sad', **NOPUD, rays=0.2, ts=TS(sore=1.0),
   cam=move((400, 1380, 1.5), (345, 1420, 2.2)),
   front=[('tarp', TARP[0], TARP[1], 0.85)], actors=[])

# 7 ruined
SH('ruined', lines=['t1', 'w1'], pre=1.3, gap=0.6, post=0.4, card='That evening', fade=True, music='calm', **EVE, rays=0.45,
   ts=TS(sore=1.0), cam=move((550, 1640, 1.55), (552, 1655, 1.85)),
   actors=[W_CURL(eye=lambda tl, d: 0.6 * smooth((tl - 1.2) / 0.6), eye_open_r=lambda tl, d: 0.6 * smooth((tl - 1.2) / 0.6),
                  look=(0.9, 0.2), head_lift=0.3),
           Actor('tiger', 'sit', at=T_AT, look=(-0.7, 0.5), eye=0.75, brows=-0.9, head_dy=8, fur_spiky=0.4)])
SH('trying', lines=['t2'], pre=0.3, post=0.4, **EVE, rays=0.45, ts=TS(sore=1.0),
   cam=move(frame_on(T_AT, 'tiger', zoom=2.6), frame_on(T_AT, 'tiger', zoom=2.9)),
   actors=[W_CURL(eye=0.6, eye_open_r=0.6, look=(0.9, 0.2), head_lift=0.3),
           Actor('tiger', 'sit', at=T_AT, look=(-0.8, 0.2), eye=1.15, mood='alert', brows=1.1, fur_spiky=0.7)])
SH('undo', lines=['w2'], pre=0.5, post=0.65, music='wise', **EVE, rays=0.45, ts=TS(sore=1.0),
   cam=move(frame_on(W_AT, 'whisker', 'curl', 2.3), frame_on(W_AT, 'whisker', 'curl', 2.7)),
   actors=[W_CURL(eye=0.6, eye_open_r=0.6, look=(0.9, 0.1), head_lift=0.35, smile=0.3),
           Actor('tiger', 'sit', at=T_AT, look=(-0.8, 0.2), eye=0.9, brows=0.3)])

# 9 the mended pot
STALL = dict(props=False, puddle_on=False, tod='night', tint=(1.04, 0.95, 0.86), rays=0)


def stall(shine=1.0, glow=0.5):
    return ('stallback', 0, 0, 1, dict(shine=shine, glow=glow))


def w_sit(**k):
    k.setdefault('look', (0.55, -0.8))
    return Actor('whisker', 'sit', at=SW, scale=0.86, **k)


def t_sit(**k):
    k.setdefault('look', (-0.3, -0.9))
    return Actor('tiger', 'sit', at=ST, scale=0.86, **k)


SH('pot', lines=['n5', 'n6'], pre=0.5, gap=0.3, post=0.4, drum=False, fade=True, music='reveal', **STALL, ts=TS(sore=1.0),
   back=[stall(shine=ease(0, 1, 6.5, 8.5), glow=ease(0.1, 0.8, 6, 10))],
   cam=move((540, 1700, 1.6), (655, 890, 2.2), 3.0, 7.5),
   actors=[w_sit(), t_sit(eye=ease(0.9, 1.2, 3, 5), mood='alert')])
SH('mend', lines=['w3'], pre=0.5, post=0.55, drum=False, music='wise', **STALL, ts=TS(sore=1.0), back=[stall(glow=0.8)],
   cam=move((600, 1000, 1.7), (540, 1150, 1.1), 0, 7),
   actors=[w_sit(look=lookx(0.55, 0.85, 6.5, 8, y=-0.1)), t_sit(eye=1.15, mood='alert')])
SH('still', lines=['t3'], pre=0.4, post=0.4, drum=False, **STALL, ts=TS(sore=1.0), back=[stall(glow=0.8)],
   cam=move(frame_on(ST, 'tiger', zoom=2.3), frame_on(ST, 'tiger', zoom=2.55)),
   actors=[w_sit(), t_sit(look=lookx(-0.3, -0.8, 0.3, 1.2, y=-0.3), eye=0.9, brows=-0.6, tilt=-0.08)])
SH('story', lines=['w4'], pre=0.4, post=0.45, drum=False, music='reveal', **STALL, ts=TS(sore=1.0),
   back=[stall(shine=1.3, glow=1.0)], cam=move((640, 930, 1.75), (655, 900, 2.5), 0.5, 9),
   actors=[w_sit(), t_sit()])

# 10 Whisker's scar
WS = 0.86
SH('scar', lines=['n7', 'w5'], pre=0.4, gap=0.6, post=0.4, drum=False, music='calm', **STALL, ts=TS(sore=1.0),
   back=[stall(shine=0.6, glow=0.5)],
   front=[('scar', SW[0], SW[1], WS, dict(a=ease(0.0, 1.0, 1.2, 2.4), glow=ease(0, 0.9, 1.8, 3.6)))],
   cam=move((SW[0] + 60, SW[1] - 150, 2.0), (SW[0] - 22, SW[1] - 132, 3.3), 1.0, 5.0),
   actors=[t_sit(look=(-0.9, -0.1), eye=ease(0.95, 1.25, 2.0, 3.0), mood='alert'),
           w_sit(look=lookx(0.55, 0.9, 0.6, 1.8, y=0.0), head_dx=ease(0, 30, 0.8, 2.2), tilt=ease(0, 0.3, 0.8, 2.2),
                 head_dy=ease(0, -6, 0.8, 2.2), eye=0.8)])
SH('looked', lines=['n8'], pre=0.3, post=0.4, drum=False, music='wise', **STALL, ts=TS(sore=1.0), back=[stall(shine=0.6, glow=0.5)],
   front=[('scar', SW[0], SW[1], WS, dict(glow=0.3))],
   cam=move((550, 1640, 1.75), (550, 1650, 1.95)),
   actors=[t_sit(look=(-0.9, -0.1), eye=1.1, smile=ease(0, 0.6, 2.5, 4.5), brows=ease(-0.5, 0, 1, 3)),
           w_sit(look=(0.9, 0.0), head_dx=30, tilt=0.3, head_dy=-6, eye=0.8, smile=0.6)])

# 11 the hardest thing
T_BED = (640, 1800)
NIGHT = dict(tod='night', **NOPUD)
SH('night', lines=['n9'], pre=1.4, post=0.4, card='That night', fade=True, music='calm', **NIGHT, rays=0, ts=TS(sore=1.0),
   cam=move((560, 1620, 1.6), (600, 1690, 2.4), 1.0, 8.0),
   actors=[W_CURL(eye=0.0),
           Actor('tiger', 'curl', at=T_BED, eye=lambda tl, d: 0.8 * (1 - smooth((tl - (d - 3.0)) / 1.6)),
                 eye_open_r=lambda tl, d: 0.8 * (1 - smooth((tl - (d - 3.0)) / 1.6)), look=(0.8, 0.7),
                 head_lift=lambda tl, d: 0.35 * (1 - smooth((tl - (d - 3.0)) / 1.6)), blink=False)])
SH('days', lines=['n10'], pre=1.2, post=0.65, card='Day by day', fade=True, music='reveal', **NOPUD, rays=0.6,
   ts=TS(sore=ease(1.0, 0.0, 1.0, 5.0)), cam=move((T_BED[0] - 30, 1730, 3.0), (T_BED[0] - 20, 1728, 3.5)),
   actors=[Actor('tiger', 'curl', at=T_BED, eye=0.0, smile=ease(0, 0.7, 2, 5))])

# 12 the big market
def BACK(amt=1.0, n=7):
    return ('crowd', 0, 1575, 0.6, dict(n=n, seed=4, speed=58, amt=amt))


def FRONT(n=3, amt=1.0, seed=9):
    return ('crowd', 0, 1990, 0.95, dict(n=n, seed=seed, speed=120, dark=0.42, amt=amt, lo=-500.0, hi=1600.0))


LIGHTS = ('lights', 0, 0, 1)
SACKS = ('sacks', 235, 1640, 0.8)
CRATE = ('bigcrate', CR[0], CR[1], 1.0)
SH('market', lines=['n11'], pre=1.4, post=0.75, card='Market evening', fade=True, music='tension', **MKT, rays=0,
   sfx=[(0.3, 'bell'), (1.0, 'footsteps'), (3.0, 'footsteps'), (5.0, 'meow')],
   cam=move((540, 1150, 1.0), (430, 1560, 1.75), 1.5, 8.0),
   back=[LIGHTS, BACK(), SACKS, CRATE], front=[('tears', M_LOST[0], M_LOST[1], E.depth_scale(M_LOST[1]) * 0.7,
                                                dict(a=ease(0, 1, 4.0, 5.0))), FRONT(n=2)],
   actors=[Actor('mithu', 'sit', at=M_LOST, look=lookx(-0.8, 0.8, 2, 6, y=-0.6), eye=0.85, brows=-1.0,
                 mouth=lambda tl, d: 0.6 * smooth((tl - 4.5) / 0.4) * abs(math.sin(tl * 3)), head_dy=6)])
T_CALL = (900, 1810)
SH('call', lines=['t4'], pre=0.4, post=0.4, **MKT, rays=0, sfx=[(0.2, 'footsteps')],
   cam=move((800, 1620, 1.8), (790, 1630, 2.0)),
   back=[LIGHTS, BACK(), CRATE], front=[FRONT(n=2, seed=5)],
   actors=[Actor('tiger', 'sit', at=T_CALL, look=lookx(-0.9, 0.4, 0.2, 2.2, y=-0.4), eye=1.2, mood='alert', brows=-0.5,
                 head_dy=-6)])
SH('lost', lines=['n12'], pre=0.3, post=0.4, **MKT, rays=0, sfx=[(0.3, 'footsteps'), (2.2, 'meow')],
   cam=move((M_LOST[0] + 40, 1560, 2.0), (M_LOST[0] + 30, 1575, 2.2)),
   back=[LIGHTS, BACK(), SACKS], front=[('tears', M_LOST[0], M_LOST[1], E.depth_scale(M_LOST[1]) * 0.7), FRONT(n=3, seed=3)],
   actors=[Actor('mithu', 'sit', at=M_LOST, look=lookx(-0.7, 0.7, 0.5, 3.5, y=-0.8), eye=0.9, brows=-1.0, head_dy=4,
                 mouth=lambda tl, d: 0.5 * abs(math.sin(tl * 3)))])

# 13 the flag
def hop(tl, d):
    return smooth((tl - 1.0) / 0.7)


def flag_k(tl, d):
    return smooth((tl - lt('flag', 'n13') - 3.1) / 1.1)


SH('flag', lines=['n13'], pre=0.4, post=1.05, music='reveal', **MKT, rays=0, sfx=[(1.0, 'tap'), (5.0, 'whoosh')],
   ts=TS(flag=flag_k, glow=lambda tl, d: 0.9 * flag_k(tl, d)),
   cam=FnCam(lambda tl, d: (lerp(790, 770, flag_k(tl, d)), lerp(1600, 1440, flag_k(tl, d)),
                            lerp(1.7, 1.55, flag_k(tl, d)) + 0.12 * smooth((tl - 8.5) / 3))),
   back=[LIGHTS, BACK(amt=0.75), CRATE], front=[FRONT(n=2, amt=1.0, seed=6)],
   actors=[Actor('tiger', 'sit', at=(T_CALL[0], T_CALL[1]), scale=lambda tl, d: lerp(E.depth_scale(T_CALL[1]), 0.95, hop(tl, d)),
                 look=lookx(-0.6, -0.8, 1, 3, y=0.2), eye=1.15, mood='alert', brows=ease(-0.4, 0.5, 1, 3),
                 head_dx=lambda tl, d: 0, head_dy=lambda tl, d: -6 * flag_k(tl, d), smile=lambda tl, d: 0.6 * flag_k(tl, d))])
# move Tiger up onto the crate with an arc (Actor only moves in straight lines, so animate the spot itself)
_flag_actor = EP.shots[-1].actors[0]


class _Hop(tuple):
    pass


def _flag_draw(ctx, tl, tg, d, ep, _a=_flag_actor, _draw=Actor.draw):
    k = hop(tl, d)
    _a.at = (lerp(T_CALL[0], T_UP[0], k), lerp(T_CALL[1], T_UP[1], k) - math.sin(k * math.pi) * 90)
    _draw(_a, ctx, tl, tg, d, ep)


_flag_actor.draw = _flag_draw

# 14 found
M_HOME = (CR[0] - 215, 1810)
SH('found', lines=['m2'], pre=1.5, post=0.55, music='playful', **MKT, rays=0, sfx=[(0.2, 'footsteps'), (1.0, 'meow')],
   ts=TS(flag=ease(1.0, 0.8, 4, 7), glow=ease(0.9, 0.4, 2, 6)),
   cam=move((660, 1560, 1.5), (650, 1600, 1.85), 0.3, 3.0),
   back=[LIGHTS, BACK(amt=0.6), CRATE], front=[],
   actors=[Actor('tiger', 'sit', at=T_UP, scale=0.95, look=lookx(-0.7, -0.75, 0, 2, y=0.75), eye=1.05, smile=0.9, head_dy=6),
           Actor('mithu', 'run', at=(60, 1790), to=M_HOME, move=(0.2, 1.8), then='sit', look=(0.7, -0.8), smile=1.0, eye=1.2,
                 brows=-0.3)])

# 15 on the blue drum
T_DRUM = (128, 1496)
W_END = (430, 1790)
SH('mended', lines=['t5'], pre=1.6, post=0.65, card='Later', fade=True, music='wise', **EVE, rays=0.6, glow=0.7,
   cam=move((440, 1540, 1.4), (345, 1470, 1.9), 1.0, 6.0),
   actors=[W_CURL(at=W_END, eye=0.5, eye_open_r=0.5, look=(-0.8, -0.7), head_lift=0.5, smile=0.5),
           Actor('tiger', 'sit', at=T_DRUM, scale=0.8, look=lookx(0.85, 0.75, 0, 3, y=0.75), eye=1.0,
                 smile=ease(0.1, 0.9, 1.5, 4.5), head_dx=10, tilt=0.1)])
SH('whole', lines=['w6'], pre=0.5, post=0.75, music='finale', **EVE, rays=0.7, glow=0.7,
   cam=move(frame_on(W_END, 'whisker', 'curl', 2.2), frame_on(W_END, 'whisker', 'curl', 2.6)),
   actors=[W_CURL(at=W_END, eye=0.45, eye_open_r=0.45, look=(-0.6, -0.8), head_lift=0.5, smile=0.9),
           Actor('tiger', 'sit', at=T_DRUM, scale=0.8, look=(0.8, 0.7), smile=0.9)])

# 16 lesson card
SH('end', dur=13.0, **EVE, rays=0.9, glow=0.8, cam=move((480, 1480, 1.3), (470, 1450, 1.42)),
   actors=[W_CURL(at=W_END, eye=0.0, smile=0.8),
           Actor('tiger', 'sit', at=T_DRUM, scale=0.8, look=(0.3, -0.6), smile=0.9, eye=0.9)])
