"""The spider in clay, seen from the front and a little from above. (x, y) is the middle of her body."""
import math
from clay import blob, fill, stroke, bez, mix, lerp, clamp, rrect
from cast_kit import CLAY, INK, placer, eye, brow

FUR, FUR2, SOCK = '#8a5bd0', '#6f43b4', '#ffd23f'
BASE = dict(x=540, y=1000, s=1.0, ang=0.0, hop=0.0, squash=0.0, gait=0.0, dist=0.0, stride=90.0, t=0.0, look=(0, 0), blink=0.0, worry=0.0, open=0.0, smile=0.7,
            curl=0.0, wave=0.0, walk=0.0, socks=0.0, count=0.0, feel=0.0, more=0.0, wool=0.0, hug=0.0, c_body=0.0, c_leg=0.0, silk=0.0)
REST = ((150, 196), (232, 118), (242, -14), (196, -138))          # where the four feet of one side stand (front to back)


def feet(g):
    """[(x, y)] of the eight feet in local units, in the order we count them: 1-4 on her one side, 5-8 on the other."""
    g = {**BASE, **g}
    t, out = g['t'], []
    for s in (-1, 1):
        for i, (x, y) in enumerate(REST):
            x, y = lerp(x, 96 + 18 * i, g['curl']), lerp(y, 70 - 42 * i, g['curl'])
            if g['walk']:
                p = t * 9 + (i + (s > 0)) % 2 * math.pi
                x, y = x + 14 * g['walk'] * math.cos(p), y - 22 * g['walk'] * max(0, math.sin(p))
            if g['wave']:
                a = t * 11 + i * 1.3 + (s > 0) * 2
                x, y = x + 26 * g['wave'] * math.cos(a), y - 26 * g['wave'] + 34 * g['wave'] * math.sin(a)
            if g['feel']:
                x, y = x + 5 * g['feel'] * math.sin(t * 41 + i * 2), y + 5 * g['feel'] * math.cos(t * 37 + i)
            if g['hug'] and i == 0:
                x, y = lerp(x, 40, g['hug']), lerp(y, 108, g['hug'])
            out.append((s * x, y))
    return out


def spider(cl, **kw):
    g = {**BASE, **kw}
    t, up = g['t'], placer(g, 0)
    fur, dark = mix(CLAY, FUR, g['c_body']), mix(CLAY, FUR2, g['c_leg'])
    br = 1 + 0.018 * math.sin(t * 2.6)
    ft = feet(g)

    def leg(k):
        """Hip, knee, foot. The knee is always higher than both (that is what makes it a spider's leg)."""
        s, i = (-1, 1)[k // 4], k % 4
        x, y = ft[k]
        hx, hy = s * 44, 26 - 20 * i
        d = math.hypot(x - hx, y - hy)
        kx, ky = lerp(hx, x, 0.56) + s * 12, min(hy, y) - lerp(78, 46, i / 3) - 0.10 * max(0, 250 - d)
        big = 1 + 0.28 * clamp(1 - abs(g['count'] - (k + 1)) * 1.4) if g['count'] else 1

        def d_(c):
            pts = bez([(hx, hy), (lerp(hx, kx, 0.7), ky + 4), (kx, ky - 10), (kx + s * 6, ky + 14)], 14) + bez([(kx + s * 6, ky + 14), (lerp(kx, x, 0.55) + s * 8, lerp(ky, y, 0.35)), (lerp(kx, x, 0.9), lerp(ky, y, 0.7)), (x, y)], 14)[1:]
            stroke(c, pts, 21, dark)
            blob(c, x, y, 15 * big, 14 * big)
            fill(c, dark)
        cl.add(up(d_), 7)
        q = clamp(g['socks'] * 8 - k) if g['socks'] < 1 else 1.0
        if q > 0.02:                                       # hairy little feet that do not stick
            def sock(c):
                for j in range(11):
                    a = j / 11 * 2 * math.pi
                    stroke(c, [(x, y), (x + 29 * big * q * math.cos(a), y + 27 * big * q * math.sin(a))], 7, SOCK)
                blob(c, x, y, 19 * q * big, 18 * q * big)
                fill(c, SOCK)
            cl.add(up(sock), 6)
    for k in (3, 7, 2, 6):
        leg(k)

    # the big round tummy behind, and what silk comes out of
    if g['silk'] > 0.02:
        cl.add(up(lambda c: (blob(c, 0, -206, 15 * g['silk'], 20 * g['silk']), fill(c, mix(fur, INK, 0.25)))), 6)
    cl.add(up(lambda c: (blob(c, 0, -100, 112 * br, 104 * br), fill(c, fur))), 36)
    if g['c_body'] > 0.05:
        def dots(c):
            for x, y, r in ((0, -150, 19), (-46, -128, 14), (46, -128, 14), (-72, -90, 10), (72, -90, 10)):
                blob(c, x, y, r, r * 0.9)
                fill(c, '#ffc2e2', g['c_body'])
        cl.add(up(dots), 4)
    for k in (1, 5, 0, 4):
        leg(k)
    cl.add(up(lambda c: (blob(c, 0, 26, 98, 86), fill(c, fur))), 32)
    if g['c_body'] > 0.05:                                 # a soft tuft of hair
        cl.add(up(lambda c: [stroke(c, [(dx * 0.4, -44), (dx, -78 + abs(dx) * 0.5)], 12, mix(fur, '#ffffff', 0.25), g['c_body']) for dx in (-24, 0, 24)]), 5)

    if g['wool'] > 0.02:                                   # all tangled up
        def yarn(c):
            pts = []
            for i in range(int(112 * min(1, g['wool']))):
                a, b = i * 0.3, i * 0.1
                x, y = 138 * math.cos(a), 74 * math.sin(a)
                pts.append((x * math.cos(b) - y * math.sin(b), -26 + x * math.sin(b) + y * math.cos(b)))
            if len(pts) > 2:
                stroke(c, pts, 11, '#ff5d73', curve=True)
        cl.add(up(yarn), 6)

    def face(c):
        q = g['more']                                      # six more little eyes
        if q > 0.02:
            for x, y, r in ((-24, -34, 12), (24, -34, 12), (-56, -26, 10), (56, -26, 10), (-79, 0, 9), (79, 0, 9)):
                eye(c, x, y, r * min(1.1, q), g['look'], 0.72, g['blink'], mix(fur, INK, 0.1), iris='#2b1b4a')
        for k in (-1, 1):
            eye(c, k * 34, 14, 31, g['look'], 0.68, g['blink'], mix(fur, INK, 0.1), iris='#3a2a78')
            brow(c, k * 36, -30 - 18 * (q < 0.02) * 0 - 8, 17, -k * 0.7, mix(fur, INK, 0.65), g['worry'])
            blob(c, k * 66, 50, 15, 10)
            fill(c, '#ff8fa8', 0.6)
        o = g['open']
        if o > 0.05:
            blob(c, 0, 66, 15 + 5 * o, 6 + 17 * o)
            fill(c, '#7a1f38')
            blob(c, 0, 72 + 9 * o, 9, 6 * o)
            fill(c, '#ff8fa8')
        elif g['smile'] < 0:
            stroke(c, [(-15, 72), (0, 62), (15, 72)], 6, INK, 0.85, curve=True)
        else:
            stroke(c, [(-20, 60), (0, 60 + 15 * g['smile']), (20, 60)], 6, INK, 0.85, curve=True)
    cl.add(up(face), 3, 0.4)


def leaf(cl, x, y, s, a, face=True, look=(0, 0)):
    """A little autumn leaf."""
    def d(c):
        c.translate(x, y)
        c.rotate(a)
        c.scale(s, s)
        c.move_to(-86, 8)
        c.curve_to(-40, -66, 44, -60, 92, 0)
        c.curve_to(40, 62, -40, 60, -86, 8)
        c.close_path()
        fill(c, '#ff9d3c')
    cl.add(d, 14)

    def v(c):
        c.translate(x, y)
        c.rotate(a)
        c.scale(s, s)
        stroke(c, [(-122, 20), (-86, 8), (0, 4), (72, 0)], 8, '#c96a1e', curve=True)
        for i in range(4):
            stroke(c, [(-50 + i * 30, 6), (-30 + i * 30, -24 + i * 2)], 5, '#c96a1e', 0.8)
            stroke(c, [(-50 + i * 30, 6), (-30 + i * 30, 30 - i * 2)], 5, '#c96a1e', 0.8)
    cl.add(v)
