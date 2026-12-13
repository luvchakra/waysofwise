"""Episode 24: Returning to the Root (Death). A gentle one: Whisker is ageing, the neem leaves are falling.

Episode-specific pieces live in this file (nothing shared is changed on disk):
  - neem tree set ('neem'): autumn or spring canopy of neem sprigs, leaf litter, wind-blown falling leaves
  - soil cross-section set ('soil'): a leaf softens in rain, becomes earth, and the roots drink it (glow travels up)
  - river set ('river'): rain on the hills, river to the sea, mist rising again as cloud
  - props: leaf (single leaflet), heroleaf (twirling follow-leaf), litter, leaffall
  - Tiger's kinked tail (patched _tail), old Whisker's frosted muzzle (patched draw_head)
  - sounds: wind, rustle, chime, rumble
"""
import math, random
import numpy as np
import cairo
import whisker.engine as _eng
import whisker.art as _art
import whisker.score as _score
from whisker.engine import *

S = SPOTS
EP = Episode(
    id='ep24', title='Returning to the Root',
    nugget='What we love returns to the root.',
    nugget_sub="Death isn't an end but a returning, like a leaf going back to feed the tree it fell from. "
               "What we love grows again in us.",
    source='Tao Te Ching, chapter 16', tod='sunset', rain=False, seed=24)

EP.lines([
    ('n1', 'narrator', 'That autumn, Tiger noticed things about Whisker that had not been there before.'),
    ('n2a', 'narrator', 'He slept longer in the mornings.'),
    ('n2b', 'narrator', 'There was white in the fur around his muzzle.'),
    ('n3', 'narrator', 'One evening, Tiger could not hold it in.'),
    ('t1', 'tiger', 'Whisker... are you going to die?'),
    ('w1', 'whisker', 'Yes. One day. So are you. So is everything.'),
    ('t2', 'tiger', "I don't want you to! It's the worst thing there is."),
    ('n4', 'narrator', 'Whisker did not answer. He led Tiger to the old neem tree.'),
    ('w2', 'whisker', 'Watch one.'),
    ('n5', 'narrator', 'Tiger watched a leaf twirl down, slowly, slowly, until it came to rest.'),
    ('w3', 'whisker', 'Is that the worst thing there is?'),
    ('t3', 'tiger', "It didn't look scared. It looked like it was dancing."),
    ('t3b', 'tiger', 'Where do they go?'),
    ('w4a', 'whisker', 'Into the ground. The rain softens them. They become earth.'),
    ('w4b', 'whisker', 'The roots drink the earth.'),
    ('w4c', 'whisker', 'And in spring, the tree puts out new leaves. Made, in a way, out of these.'),
    ('t4', 'tiger', "So they don't really... end?"),
    ('w5a', 'whisker', 'Everything returns to its root.'),
    ('w5b', 'whisker', 'The rain goes back to the river. The river goes back to the sea, and rises again as cloud.'),
    ('w5c', 'whisker', 'Nothing is ever lost. It just changes where it lives.'),
    ('t5', 'tiger', "Will I be sad? When it's you?"),
    ('w6', 'whisker', 'Yes. For a while. That is love, wearing its other face.'),
    ('w7a', 'whisker', 'But you will look for me, and you will find me.'),
    ('w7b', 'whisker', 'In the way you sit with Mithu, when the thunder comes.'),
    ('w7c', 'whisker', 'In the way you wait for the mud to settle.'),
    ('w7d', 'whisker', 'I will have gone back into the roots of you.'),
    ('n7', 'narrator', "A leaf drifted down and landed on Whisker's head. He did not shake it off."),
    ('w8', 'whisker', 'But not today. Today, I would like my dinner.'),
    ('n8', 'narrator', "Tiger laughed, a wet, surprised laugh. And they walked home together, slowly, through the falling leaves."),
])

# ================================================================== character patches (this process only)
_orig_tail = _art._tail


def _bez(p0, p1, p2, p3, u):
    a, b, c, d = (1 - u) ** 3, 3 * (1 - u) ** 2 * u, 3 * (1 - u) * u * u, u ** 3
    return (a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1])


def _tail(ctx, P, pts, width, s):
    """Tiger's tail has a kink near the tip (since story 15)."""
    if P is not TIGER:
        return _orig_tail(ctx, P, pts, width, s)
    poly_ = [_bez(*pts[:4], k / 16) for k in range(17)]
    if len(pts) > 4:
        poly_ += [_bez(pts[3], *pts[4:7], k / 12) for k in range(1, 13)]
    ki = int(len(poly_) * 0.64)
    kx, ky = poly_[ki]
    ca, sa = math.cos(-1.05), math.sin(-1.05)
    out = poly_[:ki + 1]
    for (px, py) in poly_[ki + 1:]:
        dx, dy = (px - kx) * 0.9, (py - ky) * 0.9
        out.append((kx + dx * ca - dy * sa, ky + dx * sa + dy * ca))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_MITER)
    ctx.set_miter_limit(6)
    for col, w, dash in ((P['line'], width + 8 * s, None), (P['body'], width, None), (P['stripe'], width * 0.9, [10 * s, 18 * s])):
        ctx.move_to(*out[0])
        for p in out[1:]:
            ctx.line_to(*p)
        setc(ctx, col)
        ctx.set_line_width(w)
        if dash:
            ctx.set_dash(dash)
        ctx.stroke()
        ctx.set_dash([])
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)


_art._tail = _tail

_orig_head = _art.draw_head
_FROST = []
_r = random.Random(5)
for _k in range(46):
    _a = _r.uniform(0, math.tau)
    _rad = _r.uniform(0.75, 1.25)
    _FROST.append((math.cos(_a) * 46 * _rad, 34 + math.sin(_a) * 26 * _rad, _a + _r.uniform(-0.4, 0.4), _r.uniform(7, 13)))


def _head(ctx, P, hx, hy, s, *a, **k):
    """Old Whisker: frosted white fur around the muzzle and over the brows."""
    _orig_head(ctx, P, hx, hy, s, *a, **k)
    if P is not WHISKER:
        return
    hs = s * P['head']
    tilt = k.get('tilt', a[4] if len(a) > 4 else 0.0)
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(tilt)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for side in (-1, 1):
        ctx.set_source(rad_grad(side * 44 * hs, 36 * hs, 2 * hs, 30 * hs, [(0, (1, 1, 1, 0.5)), (1, (1, 1, 1, 0))]))
        ellipse(ctx, side * 44 * hs, 36 * hs, 26 * hs, 20 * hs)
        ctx.fill()
    for dx, dy, ang, ln in _FROST:
        if abs(dx) < 15 and dy < 50:      # keep the nose and mouth clear
            continue
        if abs(dx) > 66 or dy > 55 or dy < 6:
            continue
        setc(ctx, (1, 1, 1, 0.9))
        ctx.set_line_width(2.4 * hs)
        ctx.move_to(dx * hs, dy * hs)
        ctx.line_to((dx + math.cos(ang) * ln) * hs, (dy + math.sin(ang) * ln * 0.8) * hs)
        ctx.stroke()
    for side in (-1, 1):                    # pale brow flecks
        for j in range(3):
            setc(ctx, (1, 1, 1, 0.75))
            ctx.set_line_width(2.2 * hs)
            bx, by = side * (22 + j * 7) * hs, (-27 - j * 1.5) * hs
            ctx.move_to(bx, by)
            ctx.line_to(bx + side * 3 * hs, by - 8 * hs)
            ctx.stroke()
    ctx.restore()


_art.draw_head = _head

# ================================================================== leaves
AUT = ['#e9bb3c', '#dba030', '#cc7f2c', '#a9672a', '#bfa83c', '#98a03e', '#e6cc5e', '#d8902e']
SPR = ['#8fcf4e', '#a9dc62', '#6fb840', '#c7e37a', '#d9906c', '#7fc648']
DRY = ['#a9672a', '#8f5526', '#b77a34', '#cc8a32', '#dba030', '#7d4c24', '#c79a3a']


def leaflet(ctx, x, y, L, ang, col, squash=1.0, alpha=1.0, rib=True):
    """One neem leaflet: a curved, pointed blade. (x, y) = stalk end; it points along ang."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(1, squash)
    ctx.move_to(0, 0)
    ctx.curve_to(L * 0.22, -L * 0.26, L * 0.66, -L * 0.2, L, L * 0.06)
    ctx.curve_to(L * 0.62, L * 0.13, L * 0.24, L * 0.15, 0, 0)
    c = hexc(col) if isinstance(col, str) else col
    ctx.set_source_rgba(c[0], c[1], c[2], alpha)
    ctx.fill_preserve()
    ctx.set_source_rgba(c[0] * 0.55, c[1] * 0.5, c[2] * 0.45, alpha * 0.8)
    ctx.set_line_width(max(1.0, L * 0.03))
    ctx.stroke()
    if rib and L > 16:
        ctx.move_to(L * 0.04, 0)
        ctx.curve_to(L * 0.35, -L * 0.06, L * 0.7, -L * 0.03, L * 0.96, L * 0.05)
        ctx.set_source_rgba(min(1, c[0] * 1.25), min(1, c[1] * 1.2), min(1, c[2] * 1.1), alpha * 0.7)
        ctx.set_line_width(max(0.8, L * 0.022))
        ctx.stroke()
    ctx.restore()


def big_leaf(ctx, x, y, L, ang, col, squash=1.0, alpha=1.0):
    """Hero leaflet with veins."""
    leaflet(ctx, x, y, L, ang, col, squash, alpha)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(1, squash)
    c = hexc(col) if isinstance(col, str) else col
    ctx.set_source_rgba(c[0] * 0.6, c[1] * 0.55, c[2] * 0.4, alpha * 0.55)
    ctx.set_line_width(L * 0.014)
    for k in range(1, 6):
        u = k / 6.5
        bx, by = L * u, -L * 0.05 * math.sin(u * 3)
        ctx.move_to(bx, by)
        ctx.line_to(bx + L * 0.1, by - L * 0.13 * (1 - u * 0.5))
        ctx.move_to(bx, by)
        ctx.line_to(bx + L * 0.1, by + L * 0.09 * (1 - u * 0.5))
    ctx.stroke()
    ctx.restore()


def leaf_prop(ctx, x, y, s=1.0, t=0.0, ang=0.3, col='#e9bb3c', squash=0.8, alpha=1.0):
    big_leaf(ctx, x, y, 46 * s, ang, col, squash, alpha)


def hero_xy(k):
    """Path of the leaf Tiger watches (k 0..1). Returns x, y, angle, squash."""
    y = 690 + 885 * k
    sw = math.sin(k * math.tau * 2.4)
    x = 652 + 95 * sw * (1 - 0.35 * k) - 70 * k
    ang = 0.5 + math.cos(k * math.tau * 2.4) * 0.95 + k * 1.2
    sq = 0.5 + 0.5 * math.cos(k * math.tau * 3.3)
    if k >= 1:
        ang, sq = 0.25, 0.42
    return x, y, ang, (sq if abs(sq) > 0.18 else 0.18)


def heroleaf(ctx, x, y, s=1.0, t=0.0, k=0.0, alpha=1.0):
    hx, hy, ang, sq = hero_xy(min(max(k, 0), 1))
    L = 84 * s
    gx, gy = hx + math.cos(ang) * L * 0.5, hy + math.sin(ang) * L * 0.5
    ctx.set_source(rad_grad(gx, gy, 4, L * 1.5, [(0, (1, 0.95, 0.7, 0.42 * alpha)), (1, (1, 0.9, 0.6, 0))]))
    ellipse(ctx, gx, gy, L * 1.5, L * 1.5)
    ctx.fill()
    big_leaf(ctx, hx, hy, L, ang, '#f4cc48', sq, alpha)


def litter(ctx, x, y, s=1.0, t=0.0, n=140, seed=3, x0=0, x1=1080, y0=1380, y1=1900, fixed=None, cols=DRY, wind=0.0):
    """Fallen leaves on the ground, smaller further away. fixed = leaf length (else by depth)."""
    r = random.Random(seed)
    for i in range(n):
        ly = y0 + (y1 - y0) * r.random() ** 0.8
        lx = r.uniform(x0, x1)
        L = fixed or 20 + 42 * (ly - 1000) / 900
        a = r.uniform(0, math.tau)
        col = r.choice(cols)
        sq = r.uniform(0.3, 0.55)
        if wind and i % 9 == 0:
            a += math.sin(t * 2.2 + i) * 0.25 * wind
        leaflet(ctx, lx, ly, L * s, a, col, sq)


def leaffall(ctx, x, y, s=1.0, t=0.0, n=40, seed=11, x0=-100, x1=1180, ytop=200, yg0=1400, yg1=1900, wind=1.0,
             size=1.0, layer=None, alpha=1.0, cols=AUT, rest=True):
    """Wind-blown falling leaves. layer='back' / 'front' draws half of them (by index)."""
    r = random.Random(seed)
    for i in range(n):
        T = r.uniform(7.5, 13)
        ph = r.random()
        sx = r.uniform(x0, x1)
        yt = ytop + r.uniform(-120, 320)
        yg = r.uniform(yg0, yg1)
        amp = r.uniform(30, 90)
        fr = r.uniform(1.6, 3.2)
        om = r.uniform(2.0, 4.5)
        col = r.choice(cols)
        a0 = r.uniform(0, math.tau)
        if layer == 'back' and i % 2 == 0 or layer == 'front' and i % 2 == 1:
            continue
        u = (t / T + ph) % 1.0
        uf = min(u / 0.82, 1.0)
        ly = yt + (yg - yt) * uf
        lx = sx + wind * 150 * uf + amp * math.sin(uf * math.tau * fr + a0) * (1 - 0.3 * uf)
        L = (20 + 40 * max(yg - 1000, 0) / 900) * size
        if uf < 1:
            ang = a0 + math.cos(uf * math.tau * fr + a0) * 0.9 + t * 0.3
            sq = 0.55 + 0.45 * math.cos(t * om + a0)
            sq = sq if abs(sq) > 0.2 else 0.2
            al = smooth(u / 0.05)
        else:
            if not rest:
                continue
            ang, sq = a0, 0.4
            al = 1 - smooth((u - 0.86) / 0.14)
        leaflet(ctx, lx, ly, L, ang, col, sq, al * alpha)


# ================================================================== the neem tree set
TRUNK_X, GY = 300, 1500
_LIMBS = [
    ((290, 940), (250, 700), (150, 480), (40, 150), 82, 30),
    ((312, 940), (345, 720), (470, 480), (560, 90), 76, 26),
    ((335, 905), (470, 770), (700, 655), (1030, 650), 60, 15),
    ((272, 965), (180, 865), (50, 805), (-90, 770), 40, 13),
    ((398, 565), (560, 485), (760, 405), (990, 290), 34, 10),
    ((188, 565), (255, 425), (325, 300), (385, 90), 30, 10),
    ((620, 690), (720, 720), (820, 790), (900, 900), 22, 7),
]


def _gen_tree():
    r = random.Random(24)
    twigs, sprigs = [], []
    for li, (p0, p1, p2, p3, w0, w1) in enumerate(_LIMBS):
        n = 10 if li in (2, 4) else 8
        for j in range(n):
            u = 0.3 + 0.7 * (j + r.random() * 0.6) / n
            u = min(u, 1.0)
            bx, by = _bez(p0, p1, p2, p3, u)
            ex, ey = _bez(p0, p1, p2, p3, min(u + 0.02, 1.02))
            tang = math.atan2(ey - by, ex - bx)
            ang = tang + r.choice((-1, 1)) * r.uniform(0.45, 1.15)
            ang = ang * 0.75 + (math.pi / 2) * 0.25 if math.sin(ang) < 0.2 else ang
            ln = r.uniform(110, 240)
            c1 = (bx + math.cos(ang) * ln * 0.4, by + math.sin(ang) * ln * 0.4)
            c2 = (bx + math.cos(ang) * ln * 0.8, by + math.sin(ang) * ln * 0.8 + ln * 0.1)
            e = (bx + math.cos(ang) * ln, by + math.sin(ang) * ln + ln * 0.28)
            twigs.append(((bx, by), c1, c2, e, 7 + 5 * (1 - u), li))
            for q in range(r.randint(3, 5)):
                v = 0.3 + 0.7 * (q + r.random()) / 5
                sx, sy = _bez((bx, by), c1, c2, e, min(v, 1))
                sprigs.append(dict(x=sx, y=sy, ang=math.pi / 2 + r.uniform(-0.85, 0.85), L=r.uniform(105, 170),
                                   n=r.randint(5, 7), col=r.random(), ph=r.uniform(0, 6.28), keep=r.random(),
                                   back=r.random() < 0.3, mask=[r.random() for _ in range(16)], jit=[r.random() for _ in range(16)]))
    return twigs, sprigs


_TWIGS, _SPRIGS = _gen_tree()


def _sprig(ctx, sp, t, wind, bare, spring, grow):
    if sp['keep'] < bare * 0.45:
        return
    pal = SPR if spring else AUT
    base = pal[int(sp['col'] * len(pal)) % len(pal)]
    dark = 0.72 if sp['back'] else 1.0
    L = sp['L'] * (grow if spring else 1.0)
    sway = (math.sin(t * 1.25 + sp['ph']) * 0.07 + math.sin(t * 0.47 + sp['ph'] * 2) * 0.06) * wind + 0.05 * wind
    ang = sp['ang'] - sway
    ca, sa = math.cos(ang), math.sin(ang)
    x, y = sp['x'], sp['y']
    ctx.move_to(x, y)
    ctx.line_to(x + ca * L, y + sa * L)
    setc(ctx, (0.42 * dark, 0.33 * dark, 0.16 * dark))
    ctx.set_line_width(2.4)
    ctx.stroke()
    n = sp['n']
    for k in range(n):
        u = (k + 0.6) / (n + 0.4)
        px, py = x + ca * L * u, y + sa * L * u
        ll = L * (0.44 - 0.16 * u)
        for side in (0, 1):
            m = sp['mask'][k * 2 + side]
            if m < bare * 0.75:
                continue
            j = sp['jit'][k * 2 + side]
            col = pal[int((sp['col'] + j * 0.35) * len(pal)) % len(pal)] if j > 0.45 else base
            c = hexc(col)
            a2 = ang + (1 if side else -1) * (0.95 - 0.25 * u) + (j - 0.5) * 0.25
            leaflet(ctx, px, py, ll, a2, (c[0] * dark, c[1] * dark, c[2] * dark), 0.95 if side else 0.85, rib=not sp['back'])
    c = hexc(base)
    leaflet(ctx, x + ca * L, y + sa * L, L * 0.3, ang, (c[0] * dark, c[1] * dark, c[2] * dark), 0.9)


def _taper(ctx, p0, p1, p2, p3, w0, w1, col, n=22, extra=0.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, col)
    prev = p0
    for k in range(1, n + 1):
        u = k / n
        p = _bez(p0, p1, p2, p3, u)
        ctx.set_line_width(lerp(w0, w1, u) + extra)
        ctx.move_to(*prev)
        ctx.line_to(*p)
        ctx.stroke()
        prev = p


BARK, BARK_D, BARK_L, BARK_LINE = '#6e4d36', '#4a3122', '#c98b58', '#2c1b12'


def _trunk_path(ctx):
    ctx.move_to(70, GY + 46)
    ctx.curve_to(150, GY + 20, 205, GY - 40, 222, GY - 190)
    ctx.curve_to(236, GY - 360, 246, GY - 480, 248, GY - 580)
    ctx.line_to(362, GY - 580)
    ctx.curve_to(364, GY - 470, 372, GY - 330, 386, GY - 180)
    ctx.curve_to(398, GY - 50, 450, GY + 14, 560, GY + 52)
    ctx.curve_to(470, GY + 62, 420, GY + 50, 380, GY + 40)
    ctx.curve_to(350, GY + 74, 300, GY + 84, 262, GY + 48)
    ctx.curve_to(210, GY + 66, 140, GY + 66, 70, GY + 46)
    ctx.close_path()


def neem_bg(ctx, t, spring=0.0):
    # sky
    ctx.rectangle(-500, -700, 2100, 2200)
    if spring:
        ctx.set_source(lin_grad(0, -200, 0, 1350, [(0, '#6fa8dc'), (0.5, '#b8dcf0'), (0.85, '#fff2cf'), (1, '#fff8e6')]))
    else:
        ctx.set_source(lin_grad(0, -200, 0, 1350, [(0, '#4f3a66'), (0.3, '#a8587a'), (0.58, '#ee8f5c'), (0.82, '#ffc98a'), (1, '#ffe7b4')]))
    ctx.fill()
    sx, sy = 850, 1215
    sun = (1, 0.97, 0.8) if spring else (1, 0.82, 0.5)
    ctx.set_source(rad_grad(sx, sy, 10, 720, [(0, (*sun, 0.95)), (0.12, (*sun, 0.55)), (0.45, (*sun, 0.16)), (1, (*sun, 0))]))
    ctx.paint()
    ellipse(ctx, sx, sy, 62, 62)
    setc(ctx, (1, 0.95, 0.8, 0.95))
    ctx.fill()
    # soft clouds
    r = random.Random(4)
    for k in range(7):
        cx, cy = r.uniform(-200, 1300) + math.sin(t * 0.03 + k) * 30, r.uniform(250, 1050)
        ctx.set_source(rad_grad(cx, cy, 10, 260, [(0, (1, 0.86, 0.72, 0.16)), (1, (1, 0.8, 0.7, 0))]))
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(1, 0.28)
        ctx.arc(0, 0, 260, 0, math.tau)
        ctx.restore()
        ctx.fill()
    # far town: hazy rooftops
    r = random.Random(9)
    for layer, (base, col, a) in enumerate(((1290, '#b06a6a', 0.55), (1330, '#8a5262', 0.8))):
        x = -420
        while x < 1560:
            w, h = r.uniform(90, 200), r.uniform(60, 190) * (0.8 if layer else 1)
            c = hexc('#9fc2d8' if spring and layer == 0 else ('#86a8b8' if spring else col))
            ctx.rectangle(x, base - h, w, h + 80)
            ctx.set_source_rgba(c[0], c[1], c[2], a)
            ctx.fill()
            if layer and r.random() < 0.6 and not spring:
                ctx.rectangle(x + w * 0.3, base - h * 0.6, 16, 20)
                setc(ctx, (1, 0.86, 0.5, 0.85))
                ctx.fill()
            if r.random() < 0.3:
                ctx.rectangle(x + w * 0.6, base - h - 26, 10, 26)
                ctx.set_source_rgba(c[0], c[1], c[2], a)
                ctx.fill()
            x += w + r.uniform(-10, 30)
    # the alley's end wall on the left, low compound wall on the right
    poly(ctx, [(-500, 900), (150, 1080), (150, 1400), (-500, 1470)])
    ctx.set_source(lin_grad(-500, 0, 150, 0, [(0, '#8a4f48'), (1, '#b46a52')] if not spring else [(0, '#b9785e'), (1, '#d79a72')]))
    ctx.fill()
    setc(ctx, (0.2, 0.1, 0.1, 0.25))
    ctx.set_line_width(2)
    for k in range(9):
        ctx.move_to(-500, 950 + k * 56)
        ctx.line_to(150, 1100 + k * 33)
    ctx.stroke()
    ctx.rectangle(560, 1262, 1100, 120)
    ctx.set_source(lin_grad(0, 1262, 0, 1382, [(0, '#c98466'), (1, '#9c5c4c')] if not spring else [(0, '#e0b08a'), (1, '#c08a6a')]))
    ctx.fill()
    setc(ctx, (0.3, 0.12, 0.12, 0.16))
    ctx.set_line_width(2)
    for k in range(1, 5):
        ctx.move_to(560, 1262 + k * 24)
        ctx.line_to(1660, 1262 + k * 24)
    for k in range(40):
        bx = 560 + k * 56 + (k % 2) * 20
        ctx.move_to(bx, 1262 + (k % 5) * 24)
        ctx.line_to(bx, 1286 + (k % 5) * 24)
    ctx.stroke()
    ctx.rectangle(560, 1252, 1100, 16)
    setc(ctx, '#e8b088' if not spring else '#f2d0a8')
    ctx.fill()
    # ground
    ctx.rectangle(-500, 1375, 2100, 900)
    if spring:
        ctx.set_source(lin_grad(0, 1375, 0, 1920, [(0, '#d8b888'), (0.5, '#b89468'), (1, '#8a6a4a')]))
    else:
        ctx.set_source(lin_grad(0, 1375, 0, 1920, [(0, '#d99a68'), (0.4, '#b2754e'), (1, '#77483a')]))
    ctx.fill()
    r = random.Random(12)
    for k in range(60):                      # packed-earth streaks
        gx, gy = r.uniform(-300, 1400), r.uniform(1390, 1920)
        ctx.move_to(gx, gy)
        ctx.line_to(gx + r.uniform(40, 130), gy + r.uniform(-3, 3))
        setc(ctx, (0.25, 0.12, 0.1, 0.10))
        ctx.set_line_width(r.uniform(2, 5))
        ctx.stroke()
    # long shadow of the trunk, away from the low sun
    poly(ctx, [(230, GY + 30), (400, GY + 40), (-420, GY + 330), (-500, GY + 190)])
    setc(ctx, (0.2, 0.08, 0.12, 0.22))
    ctx.fill()
    # pool of light on the ground
    ctx.set_source(rad_grad(820, 1420, 20, 700, [(0, (1, 0.85, 0.55, 0.30)), (1, (1, 0.8, 0.5, 0))]))
    ctx.rectangle(-500, 1375, 2100, 900)
    ctx.fill()


def neem(ctx, t, wind=1.0, bare=0.45, spring=0.0, grow=1.0, pile=1.0, part='back'):
    """part='back': everything behind the cats. part='front': a few near sprigs and leaves."""
    if part == 'front':
        return
    neem_bg(ctx, t, spring)
    # back sprigs (darker)
    for li, (p0, p1, p2, p3, w0, w1) in enumerate(_LIMBS):
        if li in (3, 5):
            _taper(ctx, p0, p1, p2, p3, w0 + 8, w1 + 6, BARK_LINE)
            _taper(ctx, p0, p1, p2, p3, w0, w1, BARK_D)
    for sp in _SPRIGS:
        if sp['back']:
            _sprig(ctx, sp, t, wind, bare, spring, grow)
    # trunk
    _trunk_path(ctx)
    path = ctx.copy_path()
    ctx.set_source(lin_grad(200, 0, 420, 0, [(0, BARK_D), (0.45, BARK), (0.85, '#8a5e40'), (1, BARK_L)]))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    r = random.Random(31)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(46):                      # furrowed bark
        bx = r.uniform(215, 395)
        by = r.uniform(GY - 600, GY + 20)
        ln = r.uniform(50, 150)
        ctx.move_to(bx, by)
        ctx.curve_to(bx + r.uniform(-8, 8), by + ln * 0.3, bx + r.uniform(-10, 10), by + ln * 0.7, bx + r.uniform(-6, 6), by + ln)
        setc(ctx, (0.17, 0.1, 0.07, 0.55))
        ctx.set_line_width(r.uniform(2.5, 5))
        ctx.stroke()
        ctx.move_to(bx + 5, by + 6)
        ctx.line_to(bx + 5 + r.uniform(-4, 4), by + ln * 0.8)
        setc(ctx, (0.9, 0.62, 0.4, 0.22))
        ctx.set_line_width(2)
        ctx.stroke()
    ctx.set_source(lin_grad(330, 0, 420, 0, [(0, (1, 0.7, 0.4, 0)), (1, (1, 0.72, 0.42, 0.5))]))
    ctx.paint()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, BARK_LINE)
    ctx.set_line_width(5)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    # limbs
    for li, (p0, p1, p2, p3, w0, w1) in enumerate(_LIMBS):
        if li in (3, 5):
            continue
        _taper(ctx, p0, p1, p2, p3, w0 + 9, w1 + 7, BARK_LINE)
    for li, (p0, p1, p2, p3, w0, w1) in enumerate(_LIMBS):
        if li in (3, 5):
            continue
        _taper(ctx, p0, p1, p2, p3, w0, w1, BARK)
        o = (5, -6) if li != 2 else (0, -8)
        _taper(ctx, (p0[0] + o[0], p0[1] + o[1]), (p1[0] + o[0], p1[1] + o[1]), (p2[0] + o[0], p2[1] + o[1]),
               (p3[0] + o[0], p3[1] + o[1]), w0 * 0.28, w1 * 0.28, (0.86, 0.6, 0.38, 0.55))
    # fork patch to hide the joins
    ellipse(ctx, 304, 925, 62, 40)
    setc(ctx, BARK)
    ctx.fill()
    for p0, c1, c2, e, w, li in _TWIGS:
        _taper(ctx, p0, c1, c2, e, w + 3, 4.5, BARK_LINE, n=8)
        _taper(ctx, p0, c1, c2, e, w, 2.5, BARK, n=8)
    for sp in _SPRIGS:
        if not sp['back']:
            _sprig(ctx, sp, t, wind, bare, spring, grow)
    # leaf pile around the roots and scattered down the lane
    if pile > 0:
        litter(ctx, 0, 0, 1, t, n=int(170 * pile), seed=41, x0=-250, x1=1300, y0=1400, y1=1900, wind=wind)
        r = random.Random(43)
        for k in range(int(170 * pile)):       # denser drift at the foot of the tree
            a, d = r.uniform(0, math.tau), r.random() ** 0.6
            lx, ly = 330 + math.cos(a) * 400 * d, GY + 75 + math.sin(a) * 85 * d
            leaflet(ctx, lx, ly, r.uniform(34, 52), r.uniform(0, math.tau), r.choice(DRY + AUT[:3]), r.uniform(0.3, 0.55))


# ================================================================== soil cross-section set
SURF = 780


def _gen_roots():
    r = random.Random(7)
    roots = []

    def grow(x, y, ang, length, w, depth, u0):
        pts = [(x, y, w, u0)]
        steps = max(int(length / 22), 3)
        for k in range(steps):
            ang += r.uniform(-0.22, 0.22) + (math.pi / 2 - ang) * 0.04
            x += math.cos(ang) * 22
            y += math.sin(ang) * 22
            if y < SURF + 30:
                y = SURF + 30 + r.random() * 6
                ang = ang * 0.5 + (0.25 if math.cos(ang) > 0 else math.pi - 0.25) * 0.5
            f = (k + 1) / steps
            pts.append((x, y, max(w * (1 - 0.8 * f), 2.0), u0 + (1 - u0) * f))
            if depth < 2 and k > 1 and r.random() < (0.2 if depth == 0 else 0.1):
                grow(x, y, ang + r.choice((-1, 1)) * r.uniform(0.45, 0.95), length * (1 - f) * 0.9 + 80, pts[-1][2] * 0.7,
                     depth + 1, pts[-1][3])
        roots.append(pts)

    for x, ang, ln in ((452, 2.75, 600), (490, 2.2, 720), (540, 1.6, 800), (592, 0.95, 740), (630, 0.4, 620)):
        grow(x, SURF + 6, ang, ln, 46, 0, 0.0)
    roots.sort(key=lambda p: -p[0][2])
    return roots


_ROOTS = _gen_roots()
_ROOT_PTS = [p for rt in _ROOTS for p in rt[2:] if p[3] > 0.35 and p[0] > 560]
LEAF_AT = (742, SURF - 4)


def _gen_motes():
    r = random.Random(17)
    ms = []
    for k in range(80):
        hx, hy = LEAF_AT[0] + r.uniform(-8, 64), LEAF_AT[1] + r.uniform(-6, 8)
        sx, sy = hx + r.uniform(-150, 190), SURF + r.uniform(50, 330)
        tx, ty, _, tu = min(_ROOT_PTS, key=lambda p: (p[0] - sx) ** 2 + (p[1] - sy) ** 2 + r.uniform(0, 9000))
        ms.append((hx, hy, sx, sy, tx, ty, r.uniform(3.5, 7.5), r.random(), tu))
    return ms


_MOTES = _gen_motes()


def soil(ctx, t, wet=0.0, crumble=0.0, drink=0.0):
    """wet: rain softens the leaf. crumble: the leaf becomes earth. drink: the roots take it up."""
    # above ground: dusk light
    ctx.rectangle(-300, -300, 1700, SURF + 300)
    ctx.set_source(lin_grad(0, 0, 0, SURF, [(0, '#5a4470'), (0.45, '#c26a6e'), (0.8, '#f2a66a'), (1, '#ffd89a')]))
    ctx.fill()
    r = random.Random(3)
    for k in range(9):                        # soft distant shrubs
        cx = -100 + k * 160 + r.uniform(-30, 30)
        ellipse(ctx, cx, SURF - 20, r.uniform(110, 170), r.uniform(60, 120))
        setc(ctx, (0.45, 0.25, 0.32, 0.5))
        ctx.fill()
    rain_a = smooth(wet * 3) * (1 - smooth((crumble - 0.5) * 2))
    if rain_a > 0.01:
        ctx.rectangle(-300, -300, 1700, SURF + 300)
        setc(ctx, (0.25, 0.25, 0.4, 0.28 * rain_a))
        ctx.fill()
    # soil layers
    ctx.rectangle(-300, SURF, 1700, 1500)
    ctx.set_source(lin_grad(0, SURF, 0, 1920, [(0, '#2f2019'), (0.1, '#48301f'), (0.45, '#6a4830'), (1, '#8a6240')]))
    ctx.fill()
    r = random.Random(8)
    for k in range(150):                      # crumbs, pebbles
        px, py = r.uniform(-250, 1330), SURF + 20 + r.random() ** 0.7 * 1150
        rr = r.uniform(2, 7) if r.random() < 0.85 else r.uniform(12, 26)
        ellipse(ctx, px, py, rr * 1.3, rr)
        if rr > 10:
            fill_stroke(ctx, mix('#9a8a7a', '#6a5a50', r.random()), 2.5, (0.15, 0.1, 0.08))
        else:
            setc(ctx, (0.16, 0.1, 0.07, 0.35) if r.random() < 0.6 else (0.75, 0.55, 0.36, 0.3))
            ctx.fill()
    damp = smooth(wet * 1.5)
    if damp > 0.01:                           # dampness soaking down from the top
        ctx.rectangle(-300, SURF, 1700, 420)
        ctx.set_source(lin_grad(0, SURF, 0, SURF + 420, [(0, (0.08, 0.05, 0.06, 0.45 * damp)), (1, (0.08, 0.05, 0.06, 0))]))
        ctx.fill()
    # an earthworm, minding its business
    wx, wy = 250 + math.sin(t * 0.5) * 14, 1420
    ctx.move_to(wx, wy)
    ctx.curve_to(wx + 40, wy - 30 + math.sin(t * 2) * 8, wx + 80, wy + 30 + math.cos(t * 2) * 8, wx + 130, wy + math.sin(t * 2 + 1) * 6)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    setc(ctx, (0.2, 0.1, 0.1))
    ctx.set_line_width(19)
    ctx.stroke_preserve()
    setc(ctx, '#d98a8a')
    ctx.set_line_width(13)
    ctx.stroke()
    # roots
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for col, extra, f in ((BARK_LINE, 7, 1.0), ('#8f6846', 0, 1.0), ((0.85, 0.66, 0.46, 0.5), 0, 0.3)):
        setc(ctx, col)
        for pts in _ROOTS:
            for a, b in zip(pts, pts[1:]):
                ctx.set_line_width(max(a[2] * f + extra, 1.2))
                off = -a[2] * 0.22 if f < 1 else 0
                ctx.move_to(a[0] + off, a[1] + off)
                ctx.line_to(b[0] + off, b[1] + off)
                ctx.stroke()
    if drink > 0.005:
        uc = 1.08 - drink * 1.35
        on = smooth(drink * 5)
        for pts in _ROOTS:
            for a, b in zip(pts, pts[1:]):
                g = math.exp(-((a[3] - uc) / 0.2) ** 2) * on
                trail = 0.35 * on * smooth((a[3] - uc) * 3 + 0.2)
                g = max(g, trail)
                if g < 0.03:
                    continue
                ctx.move_to(a[0], a[1])
                ctx.line_to(b[0], b[1])
                setc(ctx, (1, 0.8, 0.35, 0.25 * g))
                ctx.set_line_width(a[2] + 22)
                ctx.stroke_preserve()
                setc(ctx, (1, 0.88, 0.5, 0.85 * g))
                ctx.set_line_width(max(a[2] * 0.6, 2.5))
                ctx.stroke()
    # trunk rising out of the ground
    ctx.move_to(380, SURF + 26)
    ctx.curve_to(430, SURF - 10, 448, SURF - 120, 452, -300)
    ctx.line_to(628, -300)
    ctx.curve_to(632, SURF - 120, 650, SURF - 10, 706, SURF + 26)
    ctx.curve_to(600, SURF + 44, 480, SURF + 44, 380, SURF + 26)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source(lin_grad(430, 0, 660, 0, [(0, BARK_D), (0.45, BARK), (0.85, '#8a5e40'), (1, BARK_L)]))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    r = random.Random(33)
    for k in range(30):
        bx, by, ln = r.uniform(445, 640), r.uniform(-100, SURF), r.uniform(60, 160)
        ctx.move_to(bx, by)
        ctx.curve_to(bx + r.uniform(-8, 8), by + ln * 0.3, bx + r.uniform(-10, 10), by + ln * 0.7, bx, by + ln)
        setc(ctx, (0.17, 0.1, 0.07, 0.55))
        ctx.set_line_width(r.uniform(3, 6))
        ctx.stroke()
    up = smooth((drink - 0.62) / 0.38)
    if up > 0.01:                              # the glow climbs the trunk
        top = lerp(SURF, -200, up)
        ctx.set_source(lin_grad(0, SURF + 30, 0, top, [(0, (1, 0.85, 0.45, 0.75 * up)), (0.8, (1, 0.85, 0.45, 0.45 * up)), (1, (1, 0.85, 0.45, 0))]))
        ctx.paint()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, BARK_LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    # surface: a line of earth, grass tufts, fallen leaves
    ctx.move_to(-300, SURF)
    ctx.line_to(1400, SURF)
    setc(ctx, (0.13, 0.08, 0.06))
    ctx.set_line_width(6)
    ctx.stroke()
    r = random.Random(21)
    for k in range(26):
        gx = r.uniform(-250, 1330)
        if 360 < gx < 720:
            continue
        for j in range(4):
            ctx.move_to(gx + j * 5, SURF)
            ctx.curve_to(gx + j * 5 + r.uniform(-4, 4), SURF - 14, gx + j * 5 + r.uniform(-10, 10), SURF - 26, gx + j * 5 + r.uniform(-16, 16), SURF - r.uniform(26, 44))
        setc(ctx, mix('#8a8a3a', '#b89a3a', r.random()))
        ctx.set_line_width(3)
        ctx.stroke()
    litter(ctx, 0, 0, 1, t, n=34, seed=5, x0=-250, x1=1330, y0=SURF - 12, y1=SURF - 2, fixed=44)
    # the leaf
    lx, ly = LEAF_AT
    la = 1 - smooth(crumble * 1.6)
    col = mix(mix('#ecc040', '#9a622a', smooth(wet)), '#4a301e', smooth(crumble * 2))
    if la > 0.01:
        big_leaf(ctx, lx, ly, 96, 0.04 + 0.05 * smooth(wet), col, 0.5 - 0.12 * smooth(wet), la)
    # motes: leaf -> earth -> root
    for hx, hy, sx, sy, tx, ty, rad, ph, tu in _MOTES:
        b = smooth((crumble * 1.5 - ph * 0.5))
        if b <= 0:
            continue
        c = smooth((drink * 2.2 - ph * 0.9))
        x = lerp(lerp(hx, sx, b), tx, c)
        y = lerp(lerp(hy, sy, b), ty, c) + math.sin(t * 1.5 + ph * 20) * 3
        al = min(b * 2, 1) * (1 - smooth((c - 0.8) / 0.2))
        gl = smooth(drink * 4)
        if al < 0.02:
            continue
        if gl > 0:
            ctx.set_source(rad_grad(x, y, 0, rad * 4.5, [(0, (1, 0.85, 0.4, 0.5 * al * gl)), (1, (1, 0.85, 0.4, 0))]))
            ellipse(ctx, x, y, rad * 4.5, rad * 4.5)
            ctx.fill()
        cc = mix('#a06a36', '#ffe08a', gl)
        ellipse(ctx, x, y, rad, rad * 0.85)
        ctx.set_source_rgba(cc[0], cc[1], cc[2], al)
        ctx.fill()
    # rain
    if rain_a > 0.01:
        r = random.Random(2)
        ctx.set_line_width(3)
        for k in range(110):
            rx, sp_, ph = r.uniform(-250, 1330), r.uniform(900, 1300), r.random()
            yy = ((t * sp_ / (SURF + 300) + ph) % 1.0) * (SURF + 300) - 300
            if yy > SURF - 30:
                continue
            ctx.move_to(rx, yy)
            ctx.line_to(rx - 9, yy + 46)
            setc(ctx, (0.85, 0.9, 1, 0.5 * rain_a))
            ctx.stroke()
        for k in range(16):
            rx, ph = r.uniform(-250, 1330), r.random()
            u = (t * 1.6 + ph) % 1.0
            ellipse(ctx, rx, SURF - 3, 6 + 22 * u, 2 + 5 * u)
            setc(ctx, (0.9, 0.95, 1, 0.6 * (1 - u) * rain_a))
            ctx.set_line_width(2.5)
            ctx.stroke()


# ================================================================== river set
def _rc(y):
    k = (y - 700) / 800
    return 560 + 190 * math.sin(k * 5.2 + 2.3) * (1 - 0.45 * k) - 60 * k


def _rw(y):
    k = max((y - 700) / 800, 0)
    return 7 + k ** 1.7 * 330


def _puff(ctx, cx, cy, s, col, a=1.0, seed=1):
    r = random.Random(seed)
    for k in range(9):
        ex, ey, er = cx + r.uniform(-150, 150) * s, cy + r.uniform(-34, 30) * s, r.uniform(60, 105) * s
        c = hexc(col)
        ctx.set_source(rad_grad(ex, ey - er * 0.2, er * 0.2, er, [(0, (min(c[0] * 1.15, 1), min(c[1] * 1.12, 1), min(c[2] * 1.1, 1), a)), (0.75, (c[0], c[1], c[2], a * 0.9)), (1, (c[0], c[1], c[2], 0))]))
        ellipse(ctx, ex, ey, er, er * 0.8)
        ctx.fill()


def river(ctx, t, rise=1.0):
    ctx.rectangle(-300, -300, 1700, 1100)
    ctx.set_source(lin_grad(0, -100, 0, 720, [(0, '#463a70'), (0.4, '#9a5a80'), (0.75, '#ee9468'), (1, '#ffdca0')]))
    ctx.fill()
    ctx.set_source(rad_grad(760, 700, 10, 560, [(0, (1, 0.9, 0.6, 0.9)), (0.15, (1, 0.8, 0.5, 0.45)), (1, (1, 0.75, 0.45, 0))]))
    ctx.paint()
    # hills
    for base, amp, col, sd in ((640, 90, '#7a5f8c', 1.0), (680, 60, '#6a547e', 2.3), (712, 34, '#5c5270', 4.1)):
        ctx.move_to(-300, 760)
        for x in range(-300, 1420, 20):
            ctx.line_to(x, base - amp * (0.5 + 0.5 * math.sin(x * 0.006 * (1 + sd * 0.2) + sd)) - amp * 0.3 * math.sin(x * 0.017 + sd * 2))
        ctx.line_to(1400, 760)
        ctx.close_path()
        setc(ctx, col)
        ctx.fill()
    # rain cloud and its rain on the hills (left)
    r = random.Random(6)
    ctx.set_line_width(3)
    for k in range(60):
        rx, ph = r.uniform(110, 520), r.random()
        yy = 330 + ((t * 0.9 + ph) % 1.0) * 330
        ctx.move_to(rx, yy)
        ctx.line_to(rx - 8, yy + 38)
        setc(ctx, (0.88, 0.9, 1, 0.45 * (1 - abs((yy - 495) / 165) ** 3)))
        ctx.stroke()
    _puff(ctx, 320 + math.sin(t * 0.1) * 10, 300, 1.25, '#8a7a9c', 0.95, 3)
    # land
    ctx.rectangle(-300, 716, 1700, 900)
    ctx.set_source(lin_grad(0, 716, 0, 1520, [(0, '#7d7a66'), (0.3, '#74845a'), (1, '#54703f')]))
    ctx.fill()
    r = random.Random(14)
    for k in range(40):                       # fields
        fy = 740 + r.random() ** 1.5 * 760
        fx = r.uniform(-250, 1330)
        w = 60 + (fy - 716) * 0.28
        ellipse(ctx, fx, fy, w, w * 0.16)
        setc(ctx, mix('#8a9a58', '#c2a85a', r.random()), 0.35)
        ctx.fill()
    for k in range(26):                       # little trees
        ty = 760 + r.random() ** 1.3 * 700
        tx = r.uniform(-250, 1330)
        if abs(tx - _rc(ty)) < _rw(ty) / 2 + 30:
            continue
        sc = 0.25 + (ty - 716) / 800
        ellipse(ctx, tx, ty - 30 * sc, 26 * sc, 34 * sc)
        setc(ctx, mix('#3f5a34', '#b8862e', r.random() * 0.8))
        ctx.fill()
    # sea
    ctx.rectangle(-300, 1480, 1700, 900)
    ctx.set_source(lin_grad(0, 1480, 0, 1920, [(0, '#e9a878'), (0.3, '#8e7c9c'), (1, '#3f4a7c')]))
    ctx.fill()
    # river
    ys = list(range(700, 1541, 14))
    ctx.move_to(_rc(700) - _rw(700) / 2, 700)
    for y in ys:
        ctx.line_to(_rc(y) - _rw(y) / 2, y)
    ctx.line_to(-300, 1560)
    ctx.line_to(1400, 1560)
    for y in reversed(ys):
        ctx.line_to(_rc(y) + _rw(y) / 2, y)
    ctx.close_path()
    ctx.set_source(lin_grad(0, 700, 0, 1560, [(0, '#ffe6b0'), (0.35, '#f6b888'), (0.75, '#c090a0'), (1, '#e9a878')]))
    ctx.fill()
    # shore blend
    ctx.rectangle(-300, 1500, 1700, 80)
    ctx.set_source(lin_grad(0, 1500, 0, 1580, [(0, (0.91, 0.66, 0.47, 0)), (1, (0.91, 0.66, 0.47, 1))]))
    ctx.fill()
    ctx.rectangle(-300, 1575, 1700, 400)
    ctx.set_source(lin_grad(0, 1575, 0, 1920, [(0, '#e9a878'), (0.35, '#9a80a0'), (1, '#3f4a7c')]))
    ctx.fill()
    # flow glints
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    r = random.Random(19)
    for k in range(70):
        ph, off, sp_ = r.random(), r.uniform(-0.38, 0.38), r.uniform(0.05, 0.09)
        u = (t * sp_ + ph) % 1.0
        y = 705 + u ** 1.4 * 830
        x = _rc(y) + off * _rw(y)
        ln = 6 + u * 44
        ctx.move_to(x, y)
        ctx.line_to(x + (_rc(y + ln) - _rc(y)), y + ln)
        setc(ctx, (1, 1, 0.92, 0.75 * math.sin(u * math.pi) ** 0.5))
        ctx.set_line_width(1.5 + u * 4)
        ctx.stroke()
    for k in range(46):                       # sea swell lines and sun glitter
        ph = r.random()
        y = 1590 + r.random() * 330
        x = r.uniform(-250, 1330) + math.sin(t * 0.8 + ph * 6) * 26
        w = 30 + (y - 1580) * 0.3
        ctx.move_to(x - w, y)
        ctx.curve_to(x - w * 0.3, y - 7, x + w * 0.3, y - 7, x + w, y)
        setc(ctx, (1, 0.93, 0.8, 0.25 + 0.3 * abs(math.sin(t * 1.3 + ph * 9))))
        ctx.set_line_width(3)
        ctx.stroke()
    # mist rising off the sea on the right, becoming cloud
    r = random.Random(23)
    for k in range(26):
        ph, bx = r.random(), r.uniform(760, 1010)
        u = (t * 0.085 + ph) % 1.0
        y = 1640 - u * 1260
        x = bx + math.sin(u * 7 + ph * 9) * 46 - u * 70
        rad = 46 + 60 * u
        a = 0.3 * math.sin(u * math.pi) ** 0.7 * rise
        ctx.set_source(rad_grad(x, y, 2, rad, [(0, (1, 0.96, 0.92, a)), (1, (1, 0.94, 0.9, 0))]))
        ellipse(ctx, x, y, rad, rad * 1.25)
        ctx.fill()
    _puff(ctx, 800 - t * 5 % 60, 350, 1.0 + 0.1 * rise, '#f6cdb0', 0.95, 8)
    # birds
    for k in range(3):
        bx, by = 420 + k * 70 + t * 14, 520 - k * 26 + math.sin(t + k) * 6
        fl = math.sin(t * 5 + k) * 7
        ctx.move_to(bx - 14, by - fl)
        ctx.line_to(bx, by)
        ctx.line_to(bx + 14, by - fl)
        setc(ctx, (0.2, 0.15, 0.25, 0.7))
        ctx.set_line_width(3)
        ctx.stroke()


PROPS.update(leaf=leaf_prop, heroleaf=heroleaf, litter=litter, leaffall=leaffall)

# ---- hook the extra sets into the engine (this process only)
_orig_draw_set = _eng.draw_set


def _draw_set(ctx, ep, s, tl, tg):
    if s.set not in ('neem', 'soil', 'river'):
        return _orig_draw_set(ctx, ep, s, tl, tg)
    kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
    back, front = kw.pop('props_back', ()), kw.pop('props_front', ())
    kw.pop('tod', None)
    kw.pop('dim', None)
    if s.set == 'neem':
        fall = kw.pop('fall', 1.0)
        neem(ctx, tg, **kw)
        if fall and not kw.get('spring'):
            leaffall(ctx, 0, 0, 1, tg, n=int(56 * fall), seed=11, x0=-250, x1=1150, ytop=380, yg0=1420, yg1=1900,
                     wind=kw.get('wind', 1.0), layer='back')
        draw_props(ctx, back, tl, tg, s.dur)
        for a in s.actors:
            a.draw(ctx, tl, tg, s.dur, ep)
        draw_props(ctx, front, tl, tg, s.dur)
        if fall and not kw.get('spring'):
            leaffall(ctx, 0, 0, 1, tg, n=int(56 * fall), seed=11, x0=-250, x1=1150, ytop=380, yg0=1420, yg1=1900,
                     wind=kw.get('wind', 1.0), layer='front', rest=False)
    elif s.set == 'soil':
        soil(ctx, tg, **kw)
    else:
        river(ctx, tg, **kw)


_eng.draw_set = _draw_set

# ---- sounds
_orig_sfx = _score.Mix.sfx_at


def _sfx_at(self, t, name):
    SR = _score.SR
    lp = _score.lp
    if name.startswith('wind'):
        dur = float(name[4:] or 4)
        m = int(dur * SR); tm = np.arange(m) / SR
        nz = self.rng.standard_normal(m)
        s = lp(lp(nz, 420), 700) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.31 * tm + 1)) * np.sin(np.pi * tm / dur) ** 1.5
        self.add(self.sfx, t, s / (np.max(np.abs(s)) + 1e-9), 0.085)
    elif name == 'rustle':
        m = int(1.4 * SR); tm = np.arange(m) / SR
        nz = self.rng.standard_normal(m)
        hi = nz - lp(nz, 2500)
        env = np.sin(np.pi * tm / 1.4) ** 2 * (0.5 + 0.5 * np.abs(lp(self.rng.standard_normal(m), 14)) * 30).clip(0, 1.5)
        self.add(self.sfx, t, lp(hi, 7000) * env, 0.022)
    elif name == 'chime':
        m = int(3.5 * SR); tm = np.arange(m) / SR
        for j, f in enumerate((_score.hz('S', 2), _score.hz('P', 2), _score.hz('G', 3))):
            s = (np.sin(2 * np.pi * f * tm) + 0.3 * np.sin(2 * np.pi * f * 2.76 * tm) * np.exp(-tm * 4)) * np.exp(-tm * 1.6)
            self.add(self.sfx, t + j * 0.22, s, 0.028)
    elif name == 'rumble':
        m = int(3.6 * SR); tm = np.arange(m) / SR
        s = lp(lp(self.rng.standard_normal(m), 90), 140) * np.exp(-tm * 0.9) * np.clip(tm / 0.25, 0, 1)
        self.add(self.sfx, t, s / (np.max(np.abs(s)) + 1e-9), 0.3)
    else:
        _orig_sfx(self, t, name)


_score.Mix.sfx_at = _sfx_at

# Pacing: this story is long, so the automatic padding around each shot is trimmed a little (pauses between
# lines stay) to keep the reel under Instagram's 3:00.
_eng.EXTRA_PRE, _eng.EXTRA_POST = 0.2, 0.3
_SHOT = EP.shot


def _shot(name, **kw):
    kw.setdefault('pre', 0.3)
    kw.setdefault('post', 0.4)
    return _SHOT(name, **kw)


EP.shot = _shot


# ================================================================== staging
def P(name, x, y, sc, **k):
    return (name, x, y, sc, k)


LIT = P('litter', 0, 0, 1, n=120, seed=3, y0=1300, y1=1900)
LIT_FAR = P('litter', 0, 0, 1, n=50, seed=8, x0=250, x1=830, y0=1020, y1=1300)
FALL = P('leaffall', 0, 0, 1, n=26, seed=5, ytop=250, yg0=1350, yg1=1900, wind=0.8)


def AUTUMN(back=(), front=(), fall=True, **k):
    d = dict(rain=False, puddle_on=False, wet=0.3, props_back=[LIT_FAR, LIT, *back], props_front=[*front] + ([FALL] if fall else []))
    d.update(k)
    return d


GOLD = (1.05, 0.97, 0.88)
MEM = (1.08, 1.0, 0.86)
W_CARD = S['CARD']
T_BY = (700, 1790)
W_EVE, T_EVE = (400, 1800), (760, 1800)
UP = (-0.5, -0.8)

# neem tree staging: Tiger left, Whisker right, both a little in front of the roots
TN, WN = (540, 1705), (810, 1715)
CS = 1.0
TREE_WIDE = (540, 960, 1.0)
TREE_TWO = (675, 1500, 1.9)


def tn(**k):
    return Actor('tiger', 'sit', at=TN, scale=CS, **k)


def wn(**k):
    return Actor('whisker', 'sit', at=WN, scale=CS, **k)


T_HEAD = (TN[0], TN[1] - 205 * 0.68 * CS)
W_HEAD = (WN[0], WN[1] - 205 * CS)
T_CLOSE = (T_HEAD[0], T_HEAD[1] + 20, 3.3)
W_CLOSE = (W_HEAD[0], W_HEAD[1] + 30, 2.7)

# 1 title: the alley on an autumn evening, leaves drifting through
EP.shot('title', dur=6.4, cam=move((540, 900, 1.04), (540, 1080, 1.04)), music='intro', sfx=[(0.6, 'wind5'), (3.0, 'rustle')],
        **AUTUMN(), rays=0.35,
        actors=[Actor('whisker', 'curl', at=W_CARD),
                Actor('tiger', 'sit', at=T_BY, look=(-0.8, 0.3), tail=0.4)])

# 2 Tiger notices
EP.shot('notice', lines=['n1'], cam=move((560, 1640, 1.5), (640, 1640, 2.0)), music='calm', **AUTUMN(), rays=0.3,
        actors=[Actor('whisker', 'curl', at=W_CARD),
                Actor('tiger', 'sit', at=T_BY, look=(-0.9, 0.35), brows=-0.3, tilt=ease(0, -0.08), tail=0.4)])

# 3 he slept longer in the mornings
EP.shot('sleep', lines=['n2a'], cam=move((400, 1700, 2.1), (360, 1690, 2.4)), tod='morning', **AUTUMN(fall=False), rays=0.5,
        post=0.5, fade=True,
        actors=[Actor('whisker', 'curl', at=W_CARD),
                Actor('tiger', 'sit', at=(640, 1800), look=(-0.9, 0.2), tail=0.4)])

# 4 white in the fur
EP.shot('white', lines=['n2b'], cam=move(frame_on(W_EVE, 'whisker', 'sit', 2.6), frame_on(W_EVE, 'whisker', 'sit', 3.5)),
        tod='morning', **AUTUMN(fall=False), rays=0.4,
        actors=[Actor('whisker', 'sit', at=W_EVE, look=(0.3, 0.1), eye=0.62, smile=0.3)])

# 6 one evening
EP.shot('evening', lines=['n3'], cam=move((580, 1560, 1.35), (580, 1620, 1.6)), music='sad', fade=True, **AUTUMN(), rays=0.3,
        actors=[Actor('whisker', 'sit', at=W_EVE, look=(0.2, 0.3), eye=0.6),
                Actor('tiger', 'sit', at=T_EVE, look=(-0.8, 0.5), brows=-0.5, head_dy=6, tail=0.2)])

# 7 the question
EP.shot('ask', lines=['t1'], pre=0.6, post=0.9, cam=move(frame_on(T_EVE, 'tiger', 'sit', 3.0), frame_on(T_EVE, 'tiger', 'sit', 3.4)),
        **AUTUMN(fall=False),
        actors=[Actor('tiger', 'sit', at=T_EVE, look=lambda tl, d: (-0.8 * smooth((tl - 0.2) / 0.8), 0.2), brows=-0.8, eye=0.95, head_dy=5, mood='alert')])

# 8 yes
EP.shot('yes', lines=['w1'], pre=0.5, post=0.6, cam=move(frame_on(W_EVE, 'whisker', 'sit', 2.7), frame_on(W_EVE, 'whisker', 'sit', 3.0)),
        **AUTUMN(fall=False),
        actors=[Actor('whisker', 'sit', at=W_EVE, look=(0.75, 0.1), eye=0.7, smile=0.4)])

# 9 the worst thing
EP.shot('worst', lines=['t2'], cam=fixed(*frame_on(T_EVE, 'tiger', 'sit', 2.8), shake=0.15), **AUTUMN(fall=False),
        actors=[Actor('tiger', 'sit', at=T_EVE, look=(-0.8, -0.1), brows=-1.0, eye=1.0, mood='alert',
                      head_dy=lambda tl, d: 4 * math.sin(tl * 9) * (1 - smooth(tl / 3)))])

# 10 to the neem tree
EP.shot('walk', lines=['n4'], cam=move((540, 1450, 1.15), (620, 1450, 1.25)), music='calm', sfx=[(1.0, 'wind6'), (2.0, 'footsteps')],
        **AUTUMN(), rays=0.3,
        actors=[Actor('whisker', 'walk', at=(380, 1790), to=(1010, 1660), move=(0.4, 7.2), then='walk', tail_up=0.5, eye=0.7),
                Actor('tiger', 'walk', at=(140, 1810), to=(800, 1700), move=(1.3, 7.6), then='walk', tail_up=0.75, head_down=0.15)])

# 11 the tree
EP.shot('tree', dur=3.2, set='neem', cam=move((540, 700, 1.0), (540, 1010, 1.0), 0.2, 2.9), tint=GOLD, fade=True,
        sfx=[(0.3, 'wind6'), (1.2, 'rustle'), (3.2, 'rustle')],
        actors=[tn(look=UP, eye=1.0, head_dy=-6), wn(look=(-0.6, -0.7), eye=0.7)])

# 12 watch one
EP.shot('watch', lines=['w2'], set='neem', cam=move(TREE_TWO, (700, 1470, 2.1)), tint=GOLD,
        actors=[tn(look=lambda tl, d: (lerp(0.8, -0.3, smooth((tl - 1.2))), lerp(-0.2, -0.8, smooth((tl - 1.2)))), brows=-0.4), wn(look=(-0.5, -0.8), eye=0.7, smile=0.3)])


# 13 the leaf
def _k(tl, d):
    return min(max((tl - 0.5) / (d - 2.3), 0), 1)


def _leafcam(tl, d):
    k = _k(tl, d)
    x, y, _, _ = hero_xy(k)
    z = lerp(2.5, 1.85, smooth((k - 0.55) / 0.45))
    return (lerp(x, 600, 0.45), min(y + 40, 1500), z)


EP.shot('leaf', lines=['n5'], set='neem', cam=FnCam(_leafcam), tint=GOLD, music='wise', fall=0.6, pre=0.5, post=1.1,
        sfx=[(0.2, 'wind5'), (1.0, 'chime')],
        props_front=[P('heroleaf', 0, 0, 1, k=_k)],
        actors=[tn(look=lambda tl, d: (0.25, lerp(-0.9, 0.75, _k(tl, d))), eye=1.0, head_dy=lambda tl, d: lerp(-6, 6, _k(tl, d))),
                wn(look=(-0.7, 0.2), eye=0.65)])

# 14 is that the worst thing?
EP.shot('isit', lines=['w3'], set='neem', cam=move(W_CLOSE, (W_CLOSE[0] - 20, W_CLOSE[1], 2.9)), tint=GOLD, fall=0.6,
        props_front=[P('heroleaf', 0, 0, 1, k=1.0)],
        actors=[tn(look=(0.2, 0.7)), wn(look=(-0.85, 0.2), eye=0.7, smile=0.5)])

# 15 dancing / where do they go
EP.shot('dancing', lines=['t3', 't3b'], gap=0.9, set='neem', cam=move(T_CLOSE, (T_CLOSE[0] + 60, T_CLOSE[1] + 20, 2.4)), tint=GOLD, fall=0.6,
        props_front=[P('heroleaf', 0, 0, 1, k=1.0)],
        actors=[tn(look=lambda tl, d: (0.2, 0.7) if tl < 4.2 else (0.85, -0.2), brows=-0.15, eye=1.0, tilt=ease(0, 0.1, 4.0, 5.0)),
                wn(look=(-0.8, 0.2), eye=0.7, smile=0.4)])

# 16 into the ground
EP.shot('soil', lines=['w4a'], set='soil', cam=move((640, 800, 1.5), (660, 880, 1.32)), tint=(1.0, 0.98, 0.95), music='reveal', fade=True,
        post=0.6,
        wet=lambda tl, d: smooth((tl - 0.8) / (d * 0.45)),
        crumble=lambda tl, d: smooth((tl - d * 0.5) / (d * 0.5)))

# 17 the roots drink
EP.shot('drink', lines=['w4b'], set='soil', cam=move((660, 880, 1.32), (540, 760, 1.0)), tint=(1.0, 0.98, 0.95), pre=0.3, post=1.6,
        sfx=[(1.6, 'chime')], wet=1.0, crumble=1.0, drink=lambda tl, d: smooth((tl - 0.2) / (d - 0.6)))

# 18 spring
EP.shot('spring', lines=['w4c'], set='neem', cam=move((690, 760, 2.0), (640, 700, 1.45)), tint=(1.0, 1.02, 0.98), fade=True,
        spring=1.0, bare=0.0, wind=0.6, pile=0.2, fall=0, grow=lambda tl, d: 0.12 + 0.88 * smooth(tl / (d * 0.75)),
        sfx=[(0.6, 'chime')], post=0.7)

# 19 they don't end?
EP.shot('noend', lines=['t4'], set='neem', cam=move((T_CLOSE[0], T_CLOSE[1], 2.9), T_CLOSE), tint=GOLD, fall=0.6, music='wise', fade=True,
        actors=[tn(look=(0.85, -0.25), eye=1.0, brows=-0.2, tilt=0.08), wn(look=(-0.8, 0.2), eye=0.7, smile=0.4)])

# 20 everything returns to its root
EP.shot('root', lines=['w5a'], set='neem', cam=move((540, 1120, 1.12), (540, 960, 1.0)), tint=GOLD, pre=0.4, post=0.6,
        sfx=[(0.2, 'wind5'), (1.4, 'rustle')],
        actors=[tn(look=UP, eye=1.0), wn(look=(-0.5, -0.7), eye=0.7, smile=0.4)])


# 21 rain, river, sea, cloud
def _rivcam(tl, d):
    keys = [(0, (470, 520, 1.5)), (0.3, (540, 800, 1.45)), (0.62, (560, 1360, 1.35)), (1.0, (640, 600, 1.2))]
    u = tl / d
    for (u0, a), (u1, b) in zip(keys, keys[1:]):
        if u <= u1:
            k = smooth((u - u0) / (u1 - u0))
            return tuple(lerp(a[i], b[i], k) for i in range(3))
    return keys[-1][1]


EP.shot('river', lines=['w5b'], set='river', cam=FnCam(_rivcam), tint=(1.02, 0.98, 0.95), fade=True, post=0.9,
        rise=lambda tl, d: smooth((tl - d * 0.45) / (d * 0.3)))

# 22 nothing is ever lost
EP.shot('lost', lines=['w5c'], set='neem', cam=move(W_CLOSE, (W_CLOSE[0] - 60, W_CLOSE[1] + 10, 2.3)), tint=GOLD, fall=0.7, fade=True,
        actors=[tn(look=(0.85, -0.25), eye=1.0), wn(look=lambda tl, d: (lerp(-0.2, -0.85, smooth((tl - 1.5) / 1.5)), 0.1), eye=0.72, smile=0.5)])

# 23 will I be sad?
EP.shot('sad', lines=['t5'], set='neem', cam=move((T_CLOSE[0], T_CLOSE[1], 3.0), (T_CLOSE[0], T_CLOSE[1], 3.5)), tint=GOLD, fall=0.5,
        music='sad', pre=0.8, post=0.8,
        actors=[tn(look=lambda tl, d: (lerp(0.1, 0.85, smooth((tl - 0.8) / 1.2)), 0.2), eye=0.9, brows=-0.7, head_dy=7), wn(look=(-0.8, 0.2), eye=0.7)])

# 24 love's other face, and the nuzzle
TS, WS = (585, 1705), (745, 1712)
EP.shot('love', lines=['w6'], set='neem', cam=move((660, 1500, 2.3), (650, 1505, 2.6)), tint=GOLD, fall=0.6, pre=0.4, post=2.4,
        actors=[Actor('tiger', 'sit', at=TS, scale=CS, look=(0.85, -0.2), brows=-0.5,
                      eye=lambda tl, d: 0.9 * (1 - smooth((tl - (d - 3.2)) / 0.6)), smile=ease(0, 0.8, 6, 8), head_dy=6),
                Actor('whisker', 'sit', at=WS, scale=CS, look=(-0.85, 0.3),
                      eye=lambda tl, d: 0.72 * (1 - smooth((tl - (d - 3.4)) / 0.6)), smile=0.6,
                      head_dx=lambda tl, d: -46 * smooth((tl - (d - 3.6)) / 1.1),
                      head_dy=lambda tl, d: 16 * smooth((tl - (d - 3.6)) / 1.1),
                      tilt=lambda tl, d: -0.3 * smooth((tl - (d - 3.6)) / 1.1))])

# 25 you will find me
EP.shot('find', lines=['w7a'], set='neem', cam=move((660, 1505, 2.2), (660, 1490, 2.0)), tint=GOLD, fall=0.6, music='wise',
        actors=[Actor('tiger', 'sit', at=TS, scale=CS, look=(0.85, -0.3), eye=1.0, brows=-0.2),
                Actor('whisker', 'sit', at=WS, scale=CS, look=(-0.85, 0.3), eye=0.72, smile=0.6)])

# 26 memory: with Mithu in the thunder
MT, MM = (520, 1760), (665, 1772)
EP.shot('mithu', lines=['w7b'], cam=move((590, 1600, 1.9), (590, 1620, 2.2)), tod='night', rain=True, tint=(0.74, 0.76, 0.95), fade=True,
        sfx=[(0.5, 'rumble')], puddle_on=False,
        actors=[Actor('tiger', 'sit', at=MT, look=(0.7, 0.3), eye=0.75, smile=0.5),
                Actor('mithu', 'sit', at=MM, look=(-0.6, -0.3), eye=lambda tl, d: 1.0 - 0.6 * smooth((tl - 1.5) / 1.5), brows=-0.5,
                      head_dx=ease(0, -22, 1.0, 2.5), tilt=ease(0, -0.15, 1.0, 2.5))])

# 27 memory: waiting for the mud to settle
EP.shot('mud', lines=['w7c'], set='puddle_top', tod='dusk', faces=('tiger',), mud=lambda tl, d: 1.0 - 0.95 * smooth(tl / (d * 0.85)),
        tint=MEM, fade=True, post=0.6)

# 28 the roots of you
EP.shot('roots', lines=['w7d'], set='neem', cam=move((660, 1490, 2.0), (640, 1380, 1.45)), tint=GOLD, fall=0.8, fade=True, post=0.8,
        sfx=[(0.5, 'wind5')],
        actors=[Actor('tiger', 'sit', at=TS, scale=CS, look=(0.85, -0.3), eye=ease(1.0, 0.25, 2.5, 4.0), smile=0.7,
                      head_dx=ease(0, 16, 2.5, 4.0), tilt=ease(0, 0.14, 2.5, 4.0)),
                Actor('whisker', 'sit', at=WS, scale=CS, look=(-0.85, 0.3), eye=0.6, smile=0.7)])

# 29 a leaf lands on Whisker's head
HEAD_TOP = (WS[0] - 14, WS[1] - (205 + 60) * CS)


def _ly(tl, d):
    return lerp(HEAD_TOP[1] - 520, HEAD_TOP[1], min(tl / 3.6, 1))


def _lx(tl, d):
    k = min(tl / 3.6, 1)
    return HEAD_TOP[0] + 70 * math.sin(k * math.tau * 1.5) * (1 - k)


def _la(tl, d):
    k = min(tl / 3.6, 1)
    return 0.15 + math.cos(k * math.tau * 1.5) * 0.9 * (1 - k)


def _lsq(tl, d):
    k = min(tl / 3.6, 1)
    return lerp(0.5 + 0.45 * math.cos(tl * 4), 0.6, smooth((k - 0.8) / 0.2))


HEADLEAF = P('leaf', HEAD_TOP[0], HEAD_TOP[1], 1.5, ang=0.15, squash=0.6, col='#f4cc48')
EP.shot('lands', lines=['n7'], set='neem', cam=move((WS[0] - 30, WS[1] - 300, 2.0), (WS[0] - 20, WS[1] - 210, 2.6)), tint=GOLD, fall=0.5,
        music='playful', sfx=[(3.6, 'tap')][:0],
        props_front=[P('leaf', _lx, _ly, 1.5, ang=_la, squash=_lsq, col='#f4cc48')],
        actors=[Actor('tiger', 'sit', at=TS, scale=CS, look=(0.8, -0.7), eye=1.0, brows=-0.2),
                Actor('whisker', 'sit', at=WS, scale=CS, look=lambda tl, d: (0.0, -0.9 * smooth((tl - 3.4) / 0.6) * (1 - smooth((tl - 5.2) / 0.8))),
                      eye=0.72, smile=0.5)])

# 30 but not today
EP.shot('dinner', lines=['w8'], set='neem', cam=move((WS[0] - 20, WS[1] - 210, 2.6), (WS[0] - 20, WS[1] - 215, 2.8)), tint=GOLD, fall=0.5,
        props_front=[HEADLEAF], post=0.6,
        actors=[Actor('tiger', 'sit', at=TS, scale=CS, look=(0.8, -0.6), eye=1.0, brows=-0.2),
                Actor('whisker', 'sit', at=WS, scale=CS, look=lambda tl, d: (lerp(-0.85, 0.0, smooth((tl - 2.5) / 0.7)), 0.1), eye=0.75, smile=1.0,
                      eye_open_r=lambda tl, d: 0.75 if tl < d - 1.3 else 0.1)])

# 31 Tiger laughs
EP.shot('laugh', dur=2.5, set='neem', cam=move((TS[0] + 40, TS[1] - 150, 2.7), (TS[0] + 50, TS[1] - 150, 2.5)), tint=GOLD, fall=0.6,
        props_front=[HEADLEAF],
        actors=[Actor('tiger', 'sit', at=TS, scale=CS, look=(0.8, -0.4), eye=lambda tl, d: 0.25 if 0.4 < tl < 2.0 else 0.9, smile=1.0, brows=0.0,
                      mouth=lambda tl, d: 0.75 * abs(math.sin(tl * 9)) * smooth((tl - 0.4) / 0.2) * (1 - smooth((tl - 1.9) / 0.4)),
                      head_dy=lambda tl, d: -5 * abs(math.sin(tl * 9)) * (1 if 0.4 < tl < 2.0 else 0)),
                Actor('whisker', 'sit', at=WS, scale=CS, look=(-0.85, 0.3), eye=0.6, smile=1.0)])

# 32 home, slowly, through the falling leaves
WALK_LEAF = P('leaf', lambda tl, d: lerp(1150, 520, min(max((tl - 0.3) / (d - 0.6), 0), 1)) - 118 * 0.84,
              lambda tl, d: lerp(1690, 1780, min(max((tl - 0.3) / (d - 0.6), 0), 1)) - 232 * 0.8, 0.8, ang=3.0, squash=-0.5)
EP.shot('home', lines=['n8'], cam=move((560, 1420, 1.12), (540, 1250, 1.0)), music='finale', fade=True, pre=0.3, post=0.9,
        sfx=[(0.5, 'wind6'), (5.0, 'rustle'), (8.0, 'wind5')],
        **AUTUMN(front=[P('leaffall', 0, 0, 1, n=30, seed=9, ytop=250, yg0=1350, yg1=1900, wind=0.8)]), rays=0.4,
        actors=[Actor('tiger', 'walk', at=(960, 1760), to=(330, 1850), move=(0.3, 10.5), then='walk', tail_up=0.9, face=-1),
                Actor('whisker', 'walk', at=(1150, 1690), to=(520, 1780), move=(0.3, 10.5), then='walk', tail_up=0.7, eye=0.7, face=-1)])

# 33 the lesson, under the tree
EP.shot('end', dur=13.0, set='neem', cam=move((540, 900, 1.0), (540, 840, 1.06)), tint=GOLD, fall=1.0,
        sfx=[(0.5, 'wind6'), (6.0, 'wind6'), (2.0, 'chime')],
        actors=[tn(look=UP, eye=1.0, smile=0.6), wn(look=(-0.5, -0.7), eye=0.7, smile=0.6)])
