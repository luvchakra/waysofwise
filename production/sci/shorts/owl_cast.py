"""The owl and the mouse, in clay, seen from the front. The owl's (x, y) is the branch between her feet."""
import math
from clay import blob, fill, stroke, bez, taper, mix, lerp, clamp
from cast_kit import CLAY, INK, placer, eye, brow

FEA, DARK, PALE, GOLD = '#a9713f', '#7d4f2b', '#f7e3bf', '#ffc42e'
BASE = dict(x=540, y=1240, s=1.25, ang=0.0, hop=0.0, squash=0.0, gait=0.0, dist=0.0, stride=100.0, t=0.0, look=(0, 0), blink=0.0, worry=0.0, open=0.0, smile=0.5,
            eyes=0.0, dish=0.0, fluff=0.0, turn=0.0, fly=0.0, flap=0.0, wide=1.0, wing=(0.0, 0.0), ears=1.0, tilt=0.0, shake=0.0, bump=0.0, star=0.0,
            c_head=0.0, c_body=0.0, c_wing=0.0)


def face_at(g):
    g = {**BASE, **g}
    return g['x'], g['y'] + g['hop'] - 318 * g['s']


def scallops(c, pts, r, col, edge=None):
    for i, (x, y) in enumerate(pts):
        blob(c, x, y, r, r * 1.15)
        fill(c, col if edge is None or i % 2 else edge)


def owl(cl, **kw):
    g = {**BASE, **kw}
    t, up = g['t'], placer(g, 0)
    head, body, wing = (mix(CLAY, FEA, g[k]) for k in ('c_head', 'c_body', 'c_wing'))
    pale = mix(CLAY, PALE, g['c_body'])
    fl, br = g['fly'], 1 + 0.015 * math.sin(t * 2.4)

    # tail
    cl.add(up(lambda c: [(blob(c, dx, -4 + 18 * fl, 24, 62), fill(c, mix(body, INK, 0.12))) for dx in (-34, 34, 0)]), 9)

    def spread(s):
        """One open wing: a fan of long feathers."""
        a = g['flap'] * 0.75 - 0.12
        sx, sy = s * 74, -212
        n = 7
        tips = []
        for i in range(n):
            q = i / (n - 1)
            an = -a + q * 1.25
            L = lerp(330, 150, q ** 1.3) * g['wide']
            tips.append((sx + s * math.cos(an) * L, sy + math.sin(an) * L))
        return sx, sy, tips
    if fl > 0.02:
        for s in (-1, 1):
            sx, sy, tips = spread(s)

            def fan(c):
                for i in range(len(tips) - 1, -1, -1):
                    x, y = tips[i]
                    stroke(c, [(sx, sy + 8 * i), (lerp(sx, x, fl), lerp(sy + 60, y, fl))], lerp(62, 48, i / 6), wing if i % 2 else mix(wing, INK, 0.13))
                    if g['fluff'] > 0.02:                    # a soft fringe on every feather
                        for k in range(3):
                            blob(c, lerp(sx, x, fl) + s * (k - 1) * 15, lerp(sy + 60, y, fl) + 15 + 7 * (k == 1), 15 * g['fluff'], 17 * g['fluff'])
                            fill(c, mix(wing, PALE, 0.65))
            cl.add(up(fan), 10)

    # feet
    def feet(c):
        for s in (-1, 1):
            for k in (-1, 0, 1):
                stroke(c, [(s * 40, -14 + 22 * fl), (s * 40 + k * 17, 10 + 34 * fl)], 15, mix(CLAY, '#ff9a3c', g['c_body']))
    if fl < 0.5:
        cl.add(up(feet), 6)

    def torso(c):
        c.move_to(0, -300)
        c.curve_to(118 * br, -292, 136 * br, -120, 92, -34)
        c.curve_to(62, 2, -62, 2, -92, -34)
        c.curve_to(-136 * br, -120, -118 * br, -292, 0, -300)
        c.close_path()
        fill(c, body)
    cl.add(up(torso), 30)
    cl.add(up(lambda c: (blob(c, 0, -122, 76, 100), fill(c, pale))), 14, 0.7)
    if g['c_body'] > 0.05:
        cl.add(up(lambda c: [stroke(c, [(x - 13, y - 6), (x, y + 7), (x + 13, y - 6)], 7, mix(pale, DARK, 0.6), g['c_body'], curve=True)
                             for y, xs in ((-176, (-26, 26)), (-138, (-46, 0, 46)), (-100, (-26, 26)), (-62, (0,))) for x in xs]))
    if fl < 0.98:
        for i, s in enumerate((-1, 1)):                      # folded wings; wing lifts one of them
            def fold(c, s=s, q=g['wing'][i]):
                c.save()
                c.translate(s * 100, -236)
                c.rotate(-s * (0.1 + 1.5 * q))
                k = 1 - fl
                blob(c, s * 4, 92 * k, 42, 108 * k + 6)
                fill(c, wing)
                if g['fluff'] > 0.02:
                    for j in range(5):
                        blob(c, s * 4 + (j - 2) * 16, (178 - 6 * abs(j - 2) ** 1.5) * k, 12 * g['fluff'], 17 * g['fluff'])
                        fill(c, mix(wing, PALE, 0.65))
                c.restore()
            cl.add(up(fold), 14)

    # ---- the head turns on its neck; turn: 0 = looking at us, 180 = looking behind her
    th = math.radians(g['turn'])
    fx, front = math.sin(th) * 92, math.cos(th)
    hy = -318

    def hd(f):
        return up(lambda c: (c.translate(5 * g['shake'] * math.sin(t * 34), hy), c.rotate(0.35 * g['tilt'] + 0.09 * g['bump']), f(c)))

    def tufts(c):
        for s in (-1, 1):
            x = s * 74 * (0.45 + 0.55 * abs(front))
            c.move_to(x - s * 34, -78)
            c.line_to(x + s * 26, -148 * g['ears'])
            c.line_to(x + s * 40, -36)
            c.close_path()
            c.set_line_width(16)
            c.set_line_join(1)
            c.set_source_rgb(*mix(head, INK, 0.1))
            c.stroke_preserve()
            c.fill()
    cl.add(hd(tufts), 8)
    cl.add(hd(lambda c: (blob(c, 0, 0, 128, 112), fill(c, head))), 32)
    if front < 0.55:                                         # the back of her head: little feathers
        cl.add(hd(lambda c: [stroke(c, [(x - 16 - fx * 0.7, y - 6), (x - fx * 0.7, y + 9), (x + 16 - fx * 0.7, y - 6)], 7, mix(head, DARK, 0.75), clamp((0.55 - front) * 2), curve=True)
                             for y, xs in ((-50, (-28, 28)), (-12, (-56, 0, 56)), (26, (-28, 28)), (62, (0,))) for x in xs if abs(x - fx * 0.7) < 92]))
    if front > 0.02:
        w = max(0.12, front) ** 0.7                          # features get narrow as they go round
        X = lambda dx: fx + dx * w
        if g['dish'] > 0.02:
            def dish(c):
                u = g['dish']
                for s in (-1, 1):
                    blob(c, X(s * 47), 0, 74 * w * u, 86 * u, s * -0.14)
                    fill(c, mix(CLAY, DARK, max(g['c_head'], 0.7)))
                for s in (-1, 1):
                    blob(c, X(s * 47), 0, 64 * w * u, 76 * u, s * -0.14)
                    fill(c, '#fff1d6')
            cl.add(hd(dish), 10, 0.8)
        r = lerp(13, 50, g['eyes'])
        if g['eyes'] > 0.05:
            cl.add(hd(lambda c: [(blob(c, X(s * 47), -4, (r + 8) * w, r + 8), fill(c, mix(head, '#fff1d6', 0.6 * g['dish']))) for s in (-1, 1)]), 6)

        def eyes(c):
            for s in (-1, 1):
                c.save()
                c.translate(X(s * 47), -4)
                c.scale(w, 1)
                if g['eyes'] < 0.05:
                    blob(c, 0, 0, r, r)
                    fill(c, INK)
                    blob(c, 4, -4, 4, 4)
                    fill(c, '#ffffff')
                    if g['blink'] > 0.6:
                        blob(c, 0, 0, r + 1, r + 1)
                        fill(c, head)
                        stroke(c, [(-r, 0), (0, 6), (r, 0)], 5, INK, 0.9, curve=True)
                else:
                    eye(c, 0, 0, r, g['look'], 0.66, g['blink'], mix(head, INK, 0.1), iris=GOLD)
                brow(c, 0, -r - 14, 18, -s * 0.7, mix(head, INK, 0.6), g['worry'])
                c.restore()
        cl.add(hd(eyes), 5, 0.4)

        def beak(c):
            o = g['open']
            if o > 0.04:
                blob(c, X(0), 46 + 9 * o, 12 * w, 8 + 13 * o)
                fill(c, '#7a1f38')
            c.move_to(X(-19), 26)
            c.curve_to(X(-8), 16, X(8), 16, X(19), 26)
            c.curve_to(X(14), 46, X(6), 58, X(0), 62 - 8 * o)
            c.curve_to(X(-6), 58, X(-14), 46, X(-19), 26)
            c.close_path()
            fill(c, mix('#d8b98c', '#ff9a3c', g['c_head']))
        cl.add(hd(beak), 7)
        if g['star'] > 0.02:                                 # a bump on the head, with a plaster
            def plaster(c):
                c.translate(X(44), -84)
                c.rotate(0.5)
                for a in (0, math.pi / 2):
                    c.save()
                    c.rotate(a)
                    stroke(c, [(-24 * g['star'], 0), (24 * g['star'], 0)], 19 * g['star'], '#ffb3a0')
                    c.restore()
            cl.add(hd(plaster), 4)


def mouse(cl, x, y, s, t, look=(0, 0), scare=0.0, wave=0.0, peek=1.0, face=1):
    """A little round mouse; (x, y) is the ground under her. peek < 1: only the top of her shows (the rest is hidden in front)."""
    fur = '#b9a3a0'
    dy = (1 - peek) * 170

    def pl(f):
        return lambda c: (c.translate(x, y + dy * s), c.scale(s * face, s), f(c))
    cl.add(pl(lambda c: taper(c, bez([(48, -20), (120, -6), (120, -70 + 10 * math.sin(t * 5)), (166, -56 + 16 * math.sin(t * 5))]), 13, 6, '#f0a3ae')), 4)
    cl.add(pl(lambda c: (blob(c, 0, -58, 62, 58), fill(c, fur))), 20)
    cl.add(pl(lambda c: [(blob(c, k * 50, -168 - 8 * scare, 38 + 5 * scare, 40 + 5 * scare), fill(c, fur)) for k in (-1, 1)]), 10)
    cl.add(pl(lambda c: [(blob(c, k * 50, -166 - 8 * scare, 23, 25), fill(c, '#f4b3bd')) for k in (-1, 1)]), 6)
    cl.add(pl(lambda c: (blob(c, 0, -118, 62, 54), fill(c, fur))), 20)

    def face_(c):
        blob(c, 0, -98, 27, 19)
        fill(c, '#efe0dc')
        for k in (-1, 1):
            eye(c, k * 25, -126, 15 + 3 * scare, look, 0.68, 0, fur)
            for j in (-1, 1):
                stroke(c, [(k * 22, -96 + j * 3), (k * 62, -98 + j * 12)], 3, '#ffffff', 0.8)
        blob(c, 0, -108, 8, 6)
        fill(c, '#e0607e')
        if scare > 0.4:
            blob(c, 0, -88, 8, 9)
            fill(c, '#7a1f38')
        else:
            stroke(c, [(-10, -92), (0, -86), (10, -92)], 4, INK, 0.8, curve=True)
    cl.add(pl(face_))

    def hands(c):
        stroke(c, [(-40, -62), (-26, -46)], 17, fur)
        stroke(c, [(40, -62), (lerp(26, 78, wave), lerp(-46, -112, wave) + 10 * wave * math.sin(t * 13))], 17, fur)
    cl.add(pl(hands), 5)
