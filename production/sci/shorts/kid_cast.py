"""A child, in clay, seen from the front: she is "you". (x, y): the ground between her feet."""
import math
from clay import blob, fill, stroke, mix, lerp, rrect
from cast_kit import CLAY, INK, placer, eye, brow

SKIN, HAIR, TEE, SHORTS, SHOE = '#b9774a', '#2f2030', '#ffc02e', '#3f7fe0', '#ff5d73'
BASE = dict(x=540, y=1500, s=1.5, ang=0.0, hop=0.0, squash=0.0, gait=0.0, dist=0.0, stride=200.0, t=0.0, look=(0, 0), blink=0.0, smile=0.6, open=0.0, worry=0.0,
            flop=0.0, bones=0.0, stiff=0.0, lh=(-98, -112), rh=(98, -112), crouch=0.0, joints=0.0, thumb=0.0, sweat=0.0, hot=0.0, cheeks=0.0,
            c_skin=0.0, c_hair=0.0, c_cloth=0.0, tilt=0.0, lift=(0.0, 0.0), feet=(-44, 44))


def joint(ax, ay, bx, by, l1, l2, side):
    """The elbow or knee between a and b."""
    d = math.hypot(bx - ax, by - ay)
    k = min(1.0, (l1 + l2 - 0.5) / max(d, 1e-3))
    bx, by = ax + (bx - ax) * k, ay + (by - ay) * k
    d = max(1e-3, min(d, l1 + l2 - 0.5))
    p = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = math.sqrt(max(0, l1 * l1 - p * p)) * side
    ux, uy = (bx - ax) / d, (by - ay) / d
    return ax + ux * p - uy * h, ay + uy * p + ux * h, bx, by


def pose(g):
    f = g['flop']
    wob = math.sin(g['t'] * 5) * f
    hipy = lerp(-136 + 46 * g['crouch'], -52, f)
    shy = lerp(hipy - 120, hipy - 66, f)
    lean = 34 * f + 14 * wob
    head = (lean + 26 * f + 20 * g['tilt'], shy - lerp(98, 56, f) + 6 * wob)
    out = dict(hipy=hipy, shy=shy, lean=lean, head=head, arms=[], legs=[])
    for i, s in enumerate((-1, 1)):
        ax, ay = lean + s * 56, shy + 14
        hx, hy = g['lh'] if i == 0 else g['rh']
        hx, hy = lerp(hx, s * (150 + 10 * wob), f), lerp(hy, -20, f)
        ex, ey, hx, hy = joint(ax, ay, hx, hy, 74, 74, -s if hy > ay else s)
        fx, fy = lerp(g['feet'][i], s * 120, f), -10 - g['lift'][i] * 60
        kx, ky, fx, fy = joint(s * 28, hipy, fx, fy, 66, 66, -s)
        if g['stiff']:
            ex, ey = lerp(ex, (ax + hx) / 2, g['stiff']), lerp(ey, (ay + hy) / 2, g['stiff'])
            kx, ky = lerp(kx, (s * 28 + fx) / 2, g['stiff']), lerp(ky, (hipy + fy) / 2, g['stiff'])
        out['arms'].append(((ax, ay), (ex, ey), (hx, hy)))
        out['legs'].append(((s * 28, hipy), (kx, ky), (fx, fy)))
    return out


def at(g, px, py):
    g = {**BASE, **g}
    return g['x'] + px * g['s'], g['y'] + g['hop'] + py * g['s']


def hand_at(g, i):
    g = {**BASE, **g}
    return at(g, *pose(g)['arms'][i][2])


def head_at(g):
    g = {**BASE, **g}
    return at(g, *pose(g)['head'])


def limb(c, p, w, col, soft):
    a, b, d = p
    if soft > 0.5:                                           # no bones: it bends like jelly
        stroke(c, [a, (b[0], b[1] + 10), d], w, col, curve=True)
    else:
        stroke(c, [a, b, d], w, col)


def bone(c, a, b, w, col='#fffaf0'):
    stroke(c, [a, b], w, col)
    d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
    nx, ny = -(b[1] - a[1]) / d * w * 0.55, (b[0] - a[0]) / d * w * 0.55
    for p in (a, b):
        for s in (-1, 1):
            blob(c, p[0] + nx * s, p[1] + ny * s, w * 0.72, w * 0.72)
            fill(c, col)


def kid(cl, **kw):
    g = {**BASE, **kw}
    t, up, P = g['t'], placer(g, 0.02), None
    P = pose(g)
    f = g['flop']
    skin = mix(mix(CLAY, SKIN, g['c_skin']), '#f0503c', 0.3 * g['hot'])
    hair, tee, shorts, shoe = mix(CLAY, HAIR, g['c_hair']), mix(CLAY, TEE, g['c_cloth']), mix(CLAY, SHORTS, g['c_cloth']), mix(CLAY, SHOE, g['c_cloth'])
    if g['bones']:                                           # see-through purple, so the white bones stand out
        skin, tee, shorts, shoe = (mix(q, '#7a63a8', 0.72 * min(1, g['bones'])) for q in (skin, tee, shorts, shoe))
    X, Y = P['head']
    cl.add(up(lambda c: [(blob(c, X + s * 62, Y - 66, 34, 34), fill(c, mix(hair, INK, 0.0))) for s in (-1, 1)]), 11)       # two buns

    def legs(c):
        for p in P['legs']:
            limb(c, p, 33, skin, f)
        for s, p in zip((-1, 1), P['legs']):
            blob(c, p[2][0] + s * 9, p[2][1] - 4, 31, 17)
            fill(c, shoe)
    cl.add(up(legs), 9)

    def torso(c):
        h, sh, ln = P['hipy'], P['shy'], P['lean']
        c.move_to(ln - 56, sh - 6)
        c.curve_to(ln - 40, sh - 24, ln + 40, sh - 24, ln + 56, sh - 6)
        c.curve_to(ln + 66 + 20 * f, (h + sh) / 2, 60 + 34 * f, h, 56 + 40 * f, h + 24)
        c.curve_to(30, h + 38, -30, h + 38, -56 - 40 * f, h + 24)
        c.curve_to(-60 - 34 * f, h, ln - 66 - 20 * f, (h + sh) / 2, ln - 56, sh - 6)
        c.close_path()
        fill(c, tee)
    cl.add(up(torso), 18)

    def pants(c):
        h = P['hipy']
        rrect(c, -58 - 36 * f, h - 6, 116 + 72 * f, 42, 18)
        fill(c, shorts)
        for p in P['legs']:
            a, b, _ = p
            stroke(c, [a, (lerp(a[0], b[0], 0.62), lerp(a[1], b[1], 0.62))], 46, shorts)
    cl.add(up(pants), 10)

    def arms(c):
        for p in P['arms']:
            limb(c, p, 28, skin, f)
        for p in P['arms']:
            a, b, _ = p
            stroke(c, [a, (lerp(a[0], b[0], 0.5), lerp(a[1], b[1], 0.5))], 40, tee)
        for s, p in zip((-1, 1), P['arms']):
            blob(c, *p[2], 21, 21)
            fill(c, skin)
            if g['thumb'] > 0.02:
                stroke(c, [p[2], (p[2][0] - s * 20 * g['thumb'], p[2][1] - 14 * g['thumb'])], 14, skin)
    cl.add(up(arms), 8)
    if g['bones'] > 0.02:                                    # friendly white bones, seen through her
        u = g['bones']

        def bones(c):
            for i, p in enumerate(P['arms'] + P['legs']):
                w = (8.5 if i < 2 else 10.5) * u
                a, b, d = p
                cut = lambda p, q, k0, k1: ((lerp(p[0], q[0], k0), lerp(p[1], q[1], k0)), (lerp(p[0], q[0], k1), lerp(p[1], q[1], k1)))
                bone(c, *cut(a, b, 0.12, 0.88), w)
                bone(c, *cut(b, d, 0.12, 0.82), w)
            h, sh, ln = P['hipy'], P['shy'], P['lean']
            for i in range(6):
                blob(c, lerp(ln, 0, i / 5), lerp(sh + 4, h - 4, i / 5), 11 * u, 8 * u)
                fill(c, '#fffaf0')
            for i in range(3):
                y = sh + 18 + i * 21
                stroke(c, [(ln - 38 + 4 * i, y + 9), (ln, y - 7), (ln + 38 - 4 * i, y + 9)], 8 * u, '#fffaf0', curve=True)
            stroke(c, [(-32, h + 8), (0, h + 20), (32, h + 8)], 15 * u, '#fffaf0', curve=True)
        cl.add(up(bones), 4)
    if g['joints'] > 0.02:
        cl.add(up(lambda c: [(blob(c, *p[1], 19 * g['joints'], 19 * g['joints']), fill(c, mix(skin, '#ff9f5a', 0.45))) for p in P['arms'] + P['legs']]), 6)

    # ---- the head
    cl.add(up(lambda c: stroke(c, [(P['lean'], P['shy'] - 6), (X, Y + 60)], 34, skin)), 8)

    def hd(fn):
        return up(lambda c: (c.translate(X, Y), c.rotate(0.12 * g['tilt'] + 0.35 * f + 0.05 * f * math.sin(t * 5)), fn(c)))

    def skull(c):
        blob(c, 0, 0, 86 + 8 * g['cheeks'], 80)
        fill(c, skin)
        for s in (-1, 1):
            blob(c, s * 86, 8, 15, 19)
            fill(c, skin)
    cl.add(hd(skull), 26)

    def fringe(c):
        c.move_to(-88, -2)
        c.curve_to(-96, -74, -46, -96, 0, -95)
        c.curve_to(46, -96, 96, -74, 88, -2)
        c.curve_to(78, -26, 60, -42, 6, -50)
        c.curve_to(-50, -44, -78, -28, -88, -2)
        c.close_path()
        fill(c, hair)
    cl.add(hd(fringe), 14)

    def face(c):
        for s in (-1, 1):
            blob(c, s * 52, 28, 16 + 8 * g['cheeks'], 11 + 8 * g['cheeks'])
            fill(c, '#ff7f6e', 0.42 + 0.4 * g['hot'])
        blob(c, 0, 20, 7, 5)
        fill(c, mix(skin, INK, 0.3))
        sm, o = g['smile'], g['open']
        if o > 0.04:
            c.move_to(-24, 38)
            c.curve_to(-16, 42 + 34 * o, 16, 42 + 34 * o, 24, 38)
            c.curve_to(12, 42, -12, 42, -24, 38)
            c.close_path()
            fill(c, '#7a1f38')
        else:
            stroke(c, [(-25, 42 - 6 * sm), (0, 45 + 14 * sm), (25, 42 - 6 * sm)], 5.5, INK, 0.85, curve=True)
        for s in (-1, 1):
            eye(c, s * 34, -2, 21, g['look'], 0.6, g['blink'], mix(skin, INK, 0.1), lash=0.4 * g['c_hair'])
            brow(c, s * 34, -34, 13, s * -0.7 * g['worry'], mix(hair, INK, 0.5), max(0.55 * g['c_hair'], g['worry']))
    cl.add(hd(face), 3, 0.3)
    if g['sweat'] > 0.02:
        def drops(c):
            for i, (px, py) in enumerate(((-60, -34), (58, -40), (-78, 10), (76, 14), (22, -58), (-24, -54))):
                q = (t * 0.7 + i * 0.37) % 1
                r = 9 * g['sweat'] * min(1, 4 * q) * (1 - max(0, q - 0.8) * 5)
                x, y = px, py + 38 * q * q
                c.move_to(x, y - 2.1 * r)
                c.curve_to(x + 0.6 * r, y - r, x + r, y - 0.4 * r, x + r, y + 0.1 * r)
                c.arc(x, y + 0.1 * r, max(r, 0.01), 0, math.pi)
                c.curve_to(x - r, y - 0.4 * r, x - 0.6 * r, y - r, x, y - 2.1 * r)
                c.close_path()
                fill(c, '#5cc8ff')
        cl.add(hd(drops), 3)


def mango(cl, x, y, s=1.0, ang=0.0, bitten=0.0, leaf=True):
    def d(c):
        c.translate(x, y)
        c.rotate(ang)
        c.scale(s, s)
        blob(c, 0, 0, 44, 54, 0.35)
        fill(c, '#ffb52e')
        blob(c, 14, -14, 26, 30, 0.35)
        fill(c, '#ff7d4a', 0.75)
    cl.add(d, 16)

    def top(c):
        c.translate(x, y)
        c.rotate(ang)
        c.scale(s, s)
        stroke(c, [(16, -48), (20, -68)], 8, '#7b5233')
        if leaf:
            blob(c, 42, -68, 25, 11, -0.3)
            fill(c, '#4fae5d')
        if bitten > 0.05:
            for i, (px, py) in enumerate(((-40, -14), (-46, 14), (-28, 38))):
                blob(c, px, py, 21 * bitten, 21 * bitten)
                fill(c, '#ffe58a')
    cl.add(top, 4)


def big_hand(cl, x, y, s, t, thumb=0.0, grip=0.0, fruit=None, col=SKIN):
    """Her hand up close, palm towards us: four fingers, and then a thumb. grip 0..1 closes it round
    the fruit; fruit(cl) draws what lies on the palm."""
    def pl(f):
        return lambda c: (c.translate(x, y), c.rotate(0.05 * math.sin(t * 3)), c.scale(s, s), f(c))
    dark = mix(col, INK, 0.12)
    cl.add(pl(lambda c: (rrect(c, -58, 60, 116, 420, 50), fill(c, col))), 24)

    def fingers(c):
        for i, (fx, n) in enumerate(((-78, 128), (-27, 156), (25, 148), (74, 112))):
            k = 1 - 1.2 * grip
            stroke(c, [(fx * 0.86, -44), (fx * 1.1, -44 - n * k * 0.55), (fx * 1.2, -44 - n * k)], 45, col, curve=True)
    if grip < 0.5:
        cl.add(pl(fingers), 12)

    def palm(c):
        rrect(c, -104, -70, 208, 200, 74)
        fill(c, col)
    cl.add(pl(palm), 28)
    if fruit:
        fruit(cl)
    if grip >= 0.5:                                          # the fingers come over the top of it
        def over_(c):
            v = (grip - 0.5) * 2
            for i, (fx, n) in enumerate(((-66, 92), (-20, 112), (27, 106), (72, 82))):
                stroke(c, [(fx, -74), (fx * 1.1, -74 - 78), (fx * 1.02, lerp(-150, -74 + 0.42 * n, v))], 43, col, curve=True)
        cl.add(pl(over_), 12)
    if thumb > 0.02:
        def th(c):
            u = thumb
            ex, ey = lerp(-196, -34, grip), lerp(-46, 26, grip)
            stroke(c, [(-74, 66), (lerp(-74, -150, u), lerp(66, 30, u)), (lerp(-74, ex, u), lerp(66, ey, u))], 52, col, curve=True)
        cl.add(pl(th), 14)
    if grip < 0.5:
        cl.add(pl(lambda c: [stroke(c, [(-52, 20 + i * 34), (0, 34 + i * 30), (56, 14 + i * 34)], 5, dark, 0.7, curve=True) for i in (0, 1)]))
