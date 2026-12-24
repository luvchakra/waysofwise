"""The dolphin in clay: from the side (facing right), and from the front for his half nap. (x, y) is the middle of his body."""
import math
from clay import blob, fill, stroke, taper, mix, lerp, clamp
from cast_kit import CLAY, INK, eye, brow

SKIN, PALE, MOUTH = '#4f8fd6', '#eef6ff', '#7a1f38'
BASE = dict(x=470, y=1080, s=0.95, ang=0.0, face=1, squash=0.0, hop=0.0, t=0.0, phase=0.0, amp=0.3, smooth=0.0, tail=0.0, nose=0.0, ring=0.0, look=(0.2, 0), blink=0.0, worry=0.0,
            open=0.0, smile=0.8, puffed=0.0, c=0.0, skin=SKIN, wiggle=0.0, fin=0.0)
#       how thick he is from the head (0) to the tail (1) once he is smooth
SLIM = ((0, 40), (0.08, 70), (0.22, 88), (0.4, 92), (0.58, 70), (0.75, 42), (0.9, 21), (1, 15))


def table(tb, u):
    for (a, p), (b, q) in zip(tb, tb[1:]):
        if u <= b:
            v = (u - a) / (b - a)
            return lerp(p, q, v * v * (3 - 2 * v))
    return tb[-1][1]


def spine(g, u):
    """A point of his back bone, u 0 (head) .. 1 (tail), and how thick he is there."""
    q = min(1.0, g['smooth'])
    L = lerp(330, 480, q)
    y = g['amp'] * (86 * u ** 1.5 * math.sin(g['phase'] - 2.4 * u) + 9 * math.sin(g['phase'] + 1.2) * (1 - u))
    x = L * (0.5 - u)
    lump = 118 * max(0.10, 1 - abs(2 * u - 1) ** 2.6) ** 0.5 * (1 + 0.08 * math.sin(u * 15 + 0.6))
    r = lerp(lump, table(SLIM, u), q)
    if g['wiggle']:
        y += 15 * g['wiggle'] * math.sin(g['t'] * 23 + u * 5)
        r *= 1 + 0.05 * g['wiggle'] * math.sin(g['t'] * 23 + u * 9)
    return x, y, r


def place(g, f):
    def d(c):
        c.translate(g['x'], g['y'] + g['hop'])
        c.rotate(g['ang'])
        s = g['s']
        c.scale(s * (1 + 0.1 * g['squash']) * g['face'], s * (1 - 0.1 * g['squash']))
        f(c)
    return d


def spot(g, x, y):
    """A place on him (local) as a place in the world."""
    g = {**BASE, **g}
    x, y = x * g['s'] * g['face'], y * g['s']
    a = g['ang']
    return g['x'] + x * math.cos(a) - y * math.sin(a), g['y'] + g['hop'] + x * math.sin(a) + y * math.cos(a)


def blowhole(g):
    x, y, r = spine({**BASE, **g}, 0.17)
    return spot(g, x, y - r)


def snout(g):
    x, y, _ = spine({**BASE, **g}, 0.0)
    return spot(g, x + 75, y + 16)


def dolphin(cl, **kw):
    g = {**BASE, **kw}
    up = lambda f: place(g, f)
    t, q = g['t'], min(1.0, g['smooth'])
    skin = mix(CLAY, g['skin'], g['c'])
    pale = mix('#f3e9d8', PALE, g['c'])
    U = [i / 30 for i in range(31)]
    P = [spine(g, u) for u in U]
    hx, hy, hr = P[0]

    # the tail: a soft stub, then two wide flukes that beat up and down
    tx, ty, _ = P[-1]
    px, py, _ = P[-4]
    ta = math.atan2(ty - py, tx - px)                       # the way the tail points (to the left)
    if g['tail'] > 0.02:
        w = min(1.1, g['tail'])
        beat = math.cos(g['phase'] - 2.4) * g['amp']

        def fluke(k):
            def d(c):
                c.translate(tx, ty)
                c.rotate(ta - math.pi)
                c.scale(-w, w)                              # local: +x goes away from the body
                h = (92 if k > 0 else -74) + 30 * beat
                c.move_to(-22, -9)
                c.curve_to(20, h * 0.25 - 8, 44, h * 0.8, 112, h * 1.02)
                c.curve_to(96, h * 0.55, 74, h * 0.22, 52, 0)
                c.curve_to(30, 8, 0, 14, -22, 10)
                c.close_path()
                fill(c, mix(skin, INK, 0.16 if k < 0 else 0.05))
            return d
        cl.add(up(fluke(-1)), 9)
        cl.add(up(fluke(1)), 10)
    else:
        cl.add(up(lambda c: (blob(c, tx - 8, ty, 34, 30), fill(c, skin))), 10)

    # the fin on the back, and the far flipper
    if g['fin'] > 0.02:
        def dorsal(c):
            x, y, r = spine(g, 0.47)
            k = min(1.1, g['fin'])
            c.move_to(x + 50, y - r + 16)
            c.curve_to(x + 26, y - r - 40 * k, x - 14, y - r - 74 * k, x - 62, y - r - 80 * k)
            c.curve_to(x - 40, y - r - 40 * k, x - 42, y - r, x - 44, y - r + 20)
            c.close_path()
            fill(c, mix(skin, INK, 0.08))
        cl.add(up(dorsal), 10)

    # the beak
    if q > 0.05:
        o = g['open']

        def jaw(c):
            c.translate(hx - 4, hy + 24)
            c.rotate(0.42 * o)
            stroke(c, [(0, 4), (70 * q, 2)], 26, mix(pale, INK, 0.05))
        cl.add(up(jaw), 7)
        if o > 0.05:
            def gap(c):
                c.move_to(hx - 4, hy + 16)
                c.line_to(hx + 66 * q, hy + 14)
                c.line_to(hx + 58 * q, hy + 24 + 28 * o)
                c.line_to(hx - 4, hy + 34)
                c.close_path()
                fill(c, MOUTH)
            cl.add(up(gap))
        cl.add(up(lambda c: taper(c, [(hx - 20, hy + 8), (hx + 40 * q, hy + 11), (hx + 80 * q, hy + 12)], 50, 27, skin)), 9)
        cl.add(up(lambda c: (blob(c, hx + 80 * q, hy + 12, 14, 13.5), fill(c, skin))), 6)

    def outline(c, k0, k1):
        for i, (x, y, r) in enumerate(P):
            (c.move_to if i == 0 else c.line_to)(x, y + k0 * r)
        for x, y, r in reversed(P):
            c.line_to(x, y + k1 * r)
        c.close_path()

    def body(c):
        outline(c, -1, 1)
        fill(c, skin)
        blob(c, hx, hy, hr, hr)
        fill(c, skin)
        blob(c, tx, ty, P[-1][2], P[-1][2])
        fill(c, skin)
    cl.add(up(body), 40)

    def belly(c):
        n = 25
        c.move_to(P[0][0] + 14, P[0][1] + 24)
        for x, y, r in P[1:n]:
            c.line_to(x, y + 0.42 * r)
        for x, y, r in reversed(P[1:n]):
            c.line_to(x, y + 0.99 * r)
        c.close_path()
        fill(c, pale)
    if q > 0.4:
        cl.add(up(belly), 16, 0.6)

    if g['nose'] > 0.02:                                    # the nose on top of his head
        x, y, r = spine(g, 0.17)
        cl.add(up(lambda c: (blob(c, x, y - r + 5, 25 * g['nose'], 11 * g['nose'], 0.12), fill(c, mix(skin, '#ffffff', 0.35)), blob(c, x, y - r + 4, 15 * g['nose'], 6 * g['nose'], 0.12), fill(c, INK))), 3)

    def flipper(c):
        x, y, r = spine(g, 0.32)
        c.translate(x, y + r * 0.5)
        c.rotate(0.35 + 0.35 * math.sin(g['phase'] * 0.5 + 1) * (0.4 + g['amp']))
        k = lerp(0.55, 1, q)
        c.move_to(30, -12)
        c.curve_to(20, 44 * k, -24, 104 * k, -72 * k, 124 * k)
        c.curve_to(-64 * k, 70 * k, -48, 20, -34, -10)
        c.close_path()
        fill(c, mix(skin, INK, 0.08))
    cl.add(up(flipper), 12)

    if g['ring'] > 0.02:                                    # a rubber ring round his middle
        def side(c):
            x, y, r = spine(g, 0.5)
            k = min(1.06, g['ring'])
            for i in range(9):
                a = -math.pi / 2 + i * math.pi / 9
                p = [(x + 30 * k * math.cos(b), y + (r + 26) * k * math.sin(b)) for b in (a, a + math.pi / 18, a + math.pi / 9)]
                stroke(c, p, 52, '#ff5d73' if i % 2 else '#ffffff')
        cl.add(up(side), 20)

    def face(c):
        x, y, r = spine(g, 0.16)
        y += 4
        eye(c, x, y, 27, g['look'], 0.7, g['blink'], mix(skin, INK, 0.1), iris='#2f3f7a')
        brow(c, x - 2, y - 40, 16, -0.6, mix(skin, INK, 0.6), g['worry'])
        blob(c, x - 6, y + 40, 17, 11)
        fill(c, '#ff8fa8', 0.55)
        if g['puffed'] > 0.05:                              # he holds his breath
            blob(c, x + 26, y + 42, 27 * g['puffed'], 24 * g['puffed'])
            fill(c, mix(skin, '#ffffff', 0.3))
        elif q > 0.5 and g['open'] < 0.05:
            stroke(c, [(hx + 74 * q, hy + 20), (hx + 8, hy + 23), (hx - 26, hy + 27 - 15 * g['smile'])], 5, mix(skin, INK, 0.7), curve=True)
        elif q <= 0.5:
            o = g['open']
            if o > 0.05:
                blob(c, hx - 12, hy + 34, 13, 6 + 13 * o)
                fill(c, MOUTH)
            else:
                stroke(c, [(hx - 32, hy + 34), (hx - 12, hy + 34 + 11 * g['smile']), (hx + 8, hy + 30)], 6, INK, 0.8, curve=True)
    cl.add(up(face), 4, 0.4)


def front(cl, x, y, s, t, blink=(0.0, 0.0), brain=0.0, nap=0.0, look=(0, 0), smile=1.0, ang=0.0):
    """He looks at us. blink: his two eyes; brain: we can see the two halves; nap: how fast asleep the one half is."""
    def pl(f):
        def d(c):
            c.translate(x, y)
            c.rotate(ang)
            c.scale(s, s)
            f(c)
        return d
    dk = mix(SKIN, INK, 0.1)
    cl.add(pl(lambda c: (c.move_to(-26, -170), c.curve_to(-14, -260, 16, -306, 44, -322), c.curve_to(34, -260, 34, -210, 30, -170), c.close_path(), fill(c, mix(SKIN, INK, 0.2)))), 10)
    for k in (-1, 1):
        cl.add(pl(lambda c, k=k: (c.move_to(k * 120, 60), c.curve_to(k * 220, 90, k * 290, 170, k * 316, 250 + 16 * math.sin(t * 2)), c.curve_to(k * 230, 236, k * 150, 210, k * 104, 150), c.close_path(), fill(c, dk))), 14)
    cl.add(pl(lambda c: (blob(c, 0, 40, 176, 190), fill(c, SKIN))), 50)
    cl.add(pl(lambda c: (blob(c, 0, 142, 112, 84), fill(c, PALE))), 20, 0.7)
    cl.add(pl(lambda c: (blob(c, 0, -50, 156, 136), fill(c, SKIN))), 44)
    if brain > 0.02:
        cl.add(pl(lambda c: (blob(c, 0, -92, 112 * brain, 80 * brain), fill(c, '#dff3ff', 0.92))))
        for k in (-1, 1):
            col = mix('#ff9fb8', '#6f7fc4', nap) if k < 0 else '#ffb3c4'

            def half(c, k=k, col=col):
                for dx, dy, r in ((24, -34, 26), (54, -22, 26), (30, 2, 28), (64, 10, 24), (34, 30, 23)):
                    blob(c, k * dx * brain, -92 + dy * brain, r * brain, r * 0.92 * brain)
                    fill(c, col)
            cl.add(pl(half), 9)
            cl.add(pl(lambda c, k=k, col=col: [stroke(c, [(k * a * brain, -92 + b * brain), (k * (a + 14) * brain, -92 + (b + 9) * brain), (k * (a + 28) * brain, -92 + b * brain)], 5, mix(col, INK, 0.3), curve=True) for a, b in ((22, -26), (40, 0), (22, 22))]))
    else:
        cl.add(pl(lambda c: (blob(c, 0, -168, 24, 9), fill(c, INK))), 2)

    def eyes(c):
        for i, k in enumerate((-1, 1)):
            eye(c, k * 116, 20, 38, look, 0.7, blink[i], dk, iris='#2f3f7a')
            blob(c, k * 112, 82, 24, 15)
            fill(c, '#ff8fa8', 0.55)
    cl.add(pl(eyes), 5, 0.4)
    cl.add(pl(lambda c: (blob(c, 0, 96, 62, 50), fill(c, mix(PALE, INK, 0.04)))), 16)
    cl.add(pl(lambda c: (blob(c, 0, 66, 66, 48), fill(c, SKIN))), 22)
    cl.add(pl(lambda c: stroke(c, [(-60, 84), (0, 112 + 8 * smile), (60, 84)], 6, mix(SKIN, INK, 0.7), curve=True)))
