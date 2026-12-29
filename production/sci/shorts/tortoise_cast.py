"""The tortoise and the fox, in clay. Both are seen from the side; (x, y) is the ground under the middle. The shell has
the yellow stars of the Indian star tortoise."""
import math
from clay import blob, fill, stroke, bez, taper, mix, lerp, clamp, rrect
from cast_kit import CLAY, INK, step, eye, brow

SKIN, SHELL, STAR, UNDER = '#a9b957', '#5a3c28', '#ffd45e', '#e8c878'
FOX, FOXD, CREAM = '#f0813a', '#3a2430', '#fff3e2'
BASE = dict(x=430, y=1330, s=1.0, ang=0.0, hop=0.0, squash=0.0, gait=0.0, dist=0.0, stride=120.0, t=0.0, look=(0.3, 0), blink=0.0, smile=0.6, open=0.0, worry=0.0,
            shell=0.0, c_body=0.0, c_shell=0.0, beak=0.0, tuck=0.0, legs_in=0.0, neck=0.0, nod=0.0, bump=0.0, kick=0.0, bones=0.0, dent=0.0, face=1)


def tortoise(cl, **kw):
    """ang turns him about his middle (math.pi = on his back). tuck / legs_in 0..1: head / legs inside the shell. neck 0..1:
    stretched out long. dent: a dip in his soft back where the mango hit. bones: the ribs glow inside the shell."""
    g = {**BASE, **kw}
    t, s = g['t'], g['s']
    turned = (1 - math.cos(g['ang'])) / 2

    def pl(f):
        def d(c):
            c.translate(g['x'], g['y'] + g['hop'] - 26 * s * turned)
            c.scale(s * (1 + 0.1 * g['squash']) * g['face'], s * (1 - 0.1 * g['squash']))
            c.translate(0, -118)
            c.rotate(g['ang'])
            c.translate(0, 118)
            f(c)
        return d
    skin, sh = mix(CLAY, SKIN, g['c_body']), mix(CLAY, SHELL, g['c_shell'])
    dark = mix(skin, INK, 0.16)
    L = 1 - g['legs_in']

    def leg(k, x, far):
        def d(c):
            dx, up, _ = step(g, k)
            kk = g['kick'] * math.sin(t * 15 + k * 1.7)
            y0, y1 = -84, lerp(-70, -16, L) - 26 * up
            xx = x + 0.35 * dx + 26 * kk
            stroke(c, [(x, y0), (lerp(x, xx, 0.6), (y0 + y1) / 2), (xx, y1)], 58 if not far else 52, dark if far else skin, curve=True)
            if L > 0.6:
                blob(c, xx + 8, y1 + 4, 36, 17)
                fill(c, dark if far else skin)
                for a in (-1, 0, 1):
                    blob(c, xx + 16 + a * 15, y1 + 10, 6, 6)
                    fill(c, mix(skin, '#ffffff', 0.6))
        return d
    if L > 0.05:
        cl.add(pl(leg(1, -78, True)), 9)
        cl.add(pl(leg(2, 122, True)), 9)
    # tail
    cl.add(pl(lambda c: taper(c, [(-140, -84), (-172, -72), (-196 - 8 * math.sin(t * 5), -60)], 36 * L + 2, 10 * L + 1, skin)), 6)

    # ---- neck and head: they slide in under the front of the shell
    q = 1 - g['tuck']
    hx = lerp(96, 214 + 74 * g['neck'], q)
    hy = lerp(-104, -168 - 14 * g['neck'] * (1 - turned) + 10 * math.sin(t * 2.1) * (1 - turned) * 0.4 + 46 * g['nod'], q)
    if q > 0.03:
        cl.add(pl(lambda c: taper(c, bez([(88, -96), (150, -84), (hx - 46, hy + 60), (hx - 12, hy + 18)]), 78, 60, skin)), 13)

        def hd(f):
            return pl(lambda c: (c.translate(hx, hy), c.rotate(0.35 * g['nod'] - 0.06), f(c)))

        def skull(c):
            blob(c, 0, 0, 66, 56)
            fill(c, skin)
            blob(c, 40, 14, 40, 36)
            fill(c, skin)
        cl.add(hd(skull), 18)

        def mouth(c):
            o = g['open']
            if o > 0.04:
                c.move_to(30, 22)
                c.curve_to(48, 26 + 40 * o, 74, 24 + 34 * o, 79, 16)
                c.close_path()
                fill(c, '#7a1f38')
            elif g['smile'] >= 0:
                stroke(c, [(26, 24), (48, 24 + 17 * g['smile']), (74, 18)], 6, INK, 0.8, curve=True)
            else:
                stroke(c, [(32, 34), (52, 34 + 15 * g['smile']), (74, 32)], 6, INK, 0.8, curve=True)
            blob(c, 68, -1, 4, 3)
            fill(c, INK, 0.6)
            blob(c, 2, 24, 16, 10)
            fill(c, '#ff8f7a', 0.5)
        cl.add(hd(mouth))
        if g['beak'] > 0.02:
            def beak(c):
                o, b = g['open'], min(1.1, g['beak'])
                c.save()
                c.translate(54, 12)
                c.scale(b, b)
                c.move_to(-22, -10)
                c.curve_to(-4, -30, 26, -26, 34, -2)
                c.curve_to(36, 12, 30, 24, 24, 28)
                c.curve_to(20, 14, 0, 10, -24, 12)
                c.close_path()
                fill(c, '#e2a93e')
                c.move_to(-22, 14 + 12 * o)
                c.curve_to(-4, 16 + 20 * o, 12, 20 + 24 * o, 20, 22 + 26 * o)
                c.curve_to(8, 38 + 26 * o, -16, 34 + 18 * o, -22, 14 + 12 * o)
                c.close_path()
                fill(c, '#c98f2c')
                c.restore()
            cl.add(hd(beak), 6)

        def eyes(c):
            eye(c, 12, -20, 25, g['look'], 0.64, g['blink'], mix(skin, INK, 0.08))
            brow(c, 14, -56, 16, 0.7, mix(skin, INK, 0.65), g['worry'])
        cl.add(hd(eyes), 4, 0.4)

    # ---- the soft body, then the shell over it
    if g['shell'] < 0.98:
        def dough(c):
            d = g['dent']
            c.move_to(-158, -78)
            c.curve_to(-164, -152, -96, -172, -40, -170 + 44 * d)
            c.curve_to(0, -160 + 70 * d, 40, -176 + 36 * d, 70, -168)
            c.curve_to(132, -160, 160, -130, 152, -78)
            c.curve_to(120, -40, -120, -40, -158, -78)
            c.close_path()
            fill(c, skin)
        cl.add(pl(dough), 26)
    if L > 0.05:
        cl.add(pl(leg(0, -112, False)), 10)
        cl.add(pl(leg(3, 90, False)), 10)
    if g['shell'] > 0.02:
        u = g['shell']

        def on(f):
            return pl(lambda c: (c.translate(0, -78 - 300 * (1 - min(1, u))), c.scale(min(1.06, 0.6 + 0.4 * u), min(1.06, 0.6 + 0.4 * u)), f(c)))

        def dome(c):
            c.move_to(-188, 8)
            c.curve_to(-196, -100, -112, -196, 0, -196)
            c.curve_to(112, -196, 196, -100, 188, 8)
            c.curve_to(150, 30, -150, 30, -188, 8)
            c.close_path()
        cl.add(on(lambda c: (rrect(c, -150, -6, 300, 50, 25), fill(c, mix(CLAY, UNDER, g['c_shell'])))), 9)
        cl.add(on(lambda c: (dome(c), fill(c, sh))), 32)

        def plates(c):
            dome(c)
            c.clip()
            a = g['c_shell']
            for px, py, r in ((-118, -62, 58), (0, -104, 74), (118, -62, 58), (-64, -8, 44), (64, -8, 44), (-168, -4, 34), (168, -4, 34)):
                n = 8
                for i in range(n):
                    an = i * 2 * math.pi / n + 0.2
                    c.move_to(px + 7 * math.cos(an + 1.57), py + 7 * math.sin(an + 1.57))
                    c.line_to(px + r * math.cos(an - 0.09), py + r * 0.92 * math.sin(an - 0.09))
                    c.line_to(px + r * math.cos(an + 0.09), py + r * 0.92 * math.sin(an + 0.09))
                    c.line_to(px - 7 * math.cos(an + 1.57), py - 7 * math.sin(an + 1.57))
                    c.close_path()
                    fill(c, STAR, 0.95 * a)
                blob(c, px, py, r * 0.27, r * 0.25)
                fill(c, STAR, a)
            c.reset_clip()
        cl.add(on(plates), 5, 0.7)
        cl.add(on(lambda c: stroke(c, [(-186, 10), (-90, 31), (90, 31), (186, 10)], 17, mix(sh, STAR, 0.4 * g['c_shell']), curve=True)), 5)
        if g['bones'] > 0.02:                       # the back bone and the ribs, seen through the shell for a moment
            def ribs(c):
                b = g['bones']
                for i in range(-4, 5):
                    x = i * 36
                    top = -168 + 3.9 * i * i
                    stroke(c, [(x, top), (x * 1.13 + 3, top * 0.5), (x * 1.16, -4)], 13, '#ffffff', 0.92 * b, curve=True)
                stroke(c, [(-158, -84), (-88, -196), (88, -196), (158, -84)], 19, '#ffffff', 0.95 * b, curve=True)
            cl.add(on(ribs), 4, 0.6)
        if g['bump']:
            pass


FBASE = dict(x=900, y=1330, s=1.0, t=0.0, face=-1, gait=0.0, dist=0.0, stride=190.0, sniff=0.0, look=(0.4, 0.3), blink=0.0, down=0.0, open=0.0, puzzled=0.0, tongue=0.0, hop=0.0)


def fox(cl, **kw):
    """The hungry fox: funny, not frightening. down 0..1: nose to the ground."""
    g = {**FBASE, **kw}
    t, s = g['t'], g['s']
    g.setdefault('ang', 0)
    pl = lambda f: (lambda c: (c.translate(g['x'], g['y'] + g['hop']), c.scale(s * g['face'], s), f(c)))

    def leg(k, x, far):
        def d(c):
            dx, up, _ = step(g, k)
            col = mix(FOX, INK, 0.2) if far else FOX
            stroke(c, [(x, -170), (x + 0.5 * dx, -90), (x + dx, -22 - 34 * up)], 40, col, curve=True)
            stroke(c, [(x + 0.8 * dx, -56 - 30 * up), (x + dx, -18 - 34 * up)], 40, FOXD)
            blob(c, x + dx + 9, -13 - 34 * up, 27, 14)
            fill(c, FOXD)
        return d
    w = math.sin(t * 3)
    tail = bez([(-150, -205), (-250, -190), (-330, -240 + 20 * w), (-318, -345 + 30 * w)])
    cl.add(pl(lambda c: taper(c, tail, 44, 92, FOX)), 16)
    cl.add(pl(lambda c: (blob(c, -315, -362 + 31 * w, 43, 50, 0.1), fill(c, CREAM))), 12)
    for k, x in ((1, -88), (2, 128)):
        cl.add(pl(leg(k, x, True)), 8)
    cl.add(pl(lambda c: (blob(c, 0, -205, 176, 82), fill(c, FOX))), 28)
    for k, x in ((0, -120), (3, 98)):
        cl.add(pl(leg(k, x, False)), 9)
    hx, hy = lerp(196, 232, g['down']), lerp(-318, -150, g['down']) + 7 * g['sniff'] * math.sin(t * 17)
    cl.add(pl(lambda c: taper(c, [(108, -218), ((108 + hx) / 2, (-218 + hy) / 2 - 8), (hx - 22, hy + 10)], 118, 92, FOX)), 18)
    hd = lambda f: pl(lambda c: (c.translate(hx, hy), c.rotate(0.12 * g['down'] - 0.14 * g['puzzled']), f(c)))
    for q, col in ((1.0, FOX), (0.55, FOXD)):
        def ears(c, q=q, col=col):
            for dx, r in ((-42, -0.25), (26, 0.1)):
                c.save()
                c.translate(dx, -52)
                c.rotate(r - 0.25 * g['puzzled'])
                c.scale(q, q)
                c.move_to(-34, 18)
                c.curve_to(-22, -40, -6, -78, 4, -88)
                c.curve_to(16, -70, 32, -30, 34, 18)
                c.close_path()
                fill(c, col)
                c.restore()
        cl.add(hd(ears), 8)
    cl.add(hd(lambda c: (blob(c, 0, 0, 88, 74), fill(c, FOX))), 24)

    def snout(c):
        c.move_to(16, -22)
        c.curve_to(70, -20, 116, 4, 138, 14)
        c.curve_to(142, 30, 128, 40, 108, 42)
        c.curve_to(60, 62, 10, 66, -34, 54)
        c.curve_to(-10, 30, 0, 0, 16, -22)
        c.close_path()
        fill(c, CREAM)
    cl.add(hd(snout), 14)

    def face_(c):
        blob(c, 136, 14, 17, 14)
        fill(c, INK)
        blob(c, 131, 9, 5, 4)
        fill(c, '#ffffff', 0.8)
        if g['tongue'] > 0.03:
            blob(c, 84, 52 + 10 * g['tongue'], 15, 24 * g['tongue'])
            fill(c, '#ff7d95')
        stroke(c, [(116, 36), (84, 52 + 10 * g['open']), (44, 42)], 6, INK, 0.75, curve=True)
        eye(c, 22, -18, 23, g['look'], 0.62, g['blink'], mix(FOX, INK, 0.12))
        brow(c, 22, -52, 16, 0.5 * (1 - 2 * g['puzzled']), mix(FOX, INK, 0.6), 0.8)
    cl.add(hd(face_), 3, 0.4)
