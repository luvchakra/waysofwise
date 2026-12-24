"""The penguin, his chick and the fish, in clay. The penguin is seen from the front; (x, y) is the ice between his feet."""
import math
from clay import blob, fill, stroke, bez, taper, mix, lerp, clamp, rrect
from cast_kit import CLAY, INK, placer, step, eye, brow

COAT, BELLY, GOLD, FOOT = '#2f3a55', '#fdfaf2', '#ffb52e', '#ff9a3c'
BASE = dict(x=430, y=1330, s=1.3, ang=0.0, hop=0.0, squash=0.0, gait=0.0, dist=0.0, stride=90.0, t=0.0, look=(0, 0), blink=0.0, smile=0.6, open=0.0, worry=0.0, shiver=0.0,
            knock=0.0, coat=0.0, rows=0.0, flip=0.0, arms=(0.0, 0.0), hug=0.0, jumper=0.0, frozen=0.0, upright=0.0, side=0.0, egg=0.0, crack=0.0, chick=0.0, blanket=0.0, kick=0.0,
            c_body=0.0, c_flip=0.0, c_head=0.0)


def egg(cl, place, x, y, r, crack=0.0):
    cl.add(place(lambda c: (blob(c, x, y - r * 1.2, r, r * 1.22), fill(c, '#f6f0df'))), 14)
    if crack > 0.05:
        pts = [(-0.98, -0.95), (-0.6, -0.68), (-0.3, -1.05), (0.0, -0.66), (0.3, -1.05), (0.62, -0.68), (0.98, -0.95)]
        n = max(2, int(round(len(pts) * min(1, crack))))
        cl.add(place(lambda c: stroke(c, [(x + a * r, y + b * r) for a, b in pts[:n]], 6, '#6b5a4a')))


def chick(cl, place, x, y, s, t, up=1.0, look=(0, 0)):
    """A fluffy grey chick: only his head and shoulders peep out."""
    q = lambda f: place(lambda c: (c.translate(x, y + (1 - up) * 90 * s), c.scale(s, s), f(c)))
    cl.add(q(lambda c: (blob(c, 0, -34, 54, 58), fill(c, '#b9c0cc'))), 16)
    cl.add(q(lambda c: (blob(c, 0, -96, 48, 45), fill(c, '#3b4258'))), 14)

    def face(c):
        for k in (-1, 1):
            blob(c, k * 19, -94, 22, 25)
            fill(c, '#ffffff')
        for k in (-1, 1):
            blob(c, k * 17 + 3 * look[0], -96 + 3 * look[1], 8, 9)
            fill(c, '#171024')
            blob(c, k * 17 + 3 * look[0] + 3, -99 + 3 * look[1], 3, 3)
            fill(c, '#ffffff')
        o = 0.5 + 0.5 * math.sin(t * 9)
        c.move_to(-10, -80)
        c.line_to(10, -80)
        c.line_to(0, -66 + 5 * o)
        c.close_path()
        fill(c, '#4a4258')
    cl.add(q(face), 3, 0.6)
    cl.add(q(lambda c: [(c.save(), c.translate(k * 50, -52), c.rotate(-k * (0.5 + 0.35 * math.sin(t * 11))), blob(c, 0, 18, 13, 28), fill(c, '#a5adbb'), c.restore()) for k in (-1, 1)]), 6)


def penguin(cl, **kw):
    g = {**BASE, **kw}
    t = g['t']
    if g['shiver']:
        g['x'] += 5 * g['shiver'] * math.sin(t * 57)
    up = placer(g, 0.07)
    coat, flip, head = (mix(CLAY, COAT, g[k]) for k in ('c_body', 'c_flip', 'c_head'))
    belly = mix('#f3e9d8', BELLY, g['c_body'])
    ice = lambda col: mix(col, '#cfeeff', 0.55 * g['frozen'])
    br = 1 + 0.014 * math.sin(t * 2.4)
    kn = g['knock'] * math.sin(t * 34)

    def feet(c):
        for k, s in enumerate((-1, 1)):
            dx, lift, _ = step(g, k)
            x, y = s * (50 - 9 * kn * s) + 0.25 * dx, -10 - 24 * lift
            stroke(c, [(s * 44, -52), (x, y - 8)], 28, ice(mix(CLAY, FOOT, g['c_body'])))
            for a in (-1, 0, 1):
                kick = 26 * g['kick'] * math.sin(t * 16 + s)
                blob(c, x + a * 17, y + 3 + kick * 0.3, 15, 13 + 4 * (a == 0))
                fill(c, ice(mix(CLAY, FOOT, g['c_body'])))
    cl.add(up(feet), 7)
    cl.add(up(lambda c: (c.move_to(-34, -44), c.line_to(0, 14 if not g['egg'] else -40), c.line_to(34, -44), c.close_path(), fill(c, mix(coat, INK, 0.2)))), 6)

    def arm(k, s):
        """A flipper; before it is built it is a short, thin wing."""
        def d(c):
            q = g['flip']
            c.translate(s * 104, -262)
            c.rotate(-s * (0.16 + g['arms'][k]) + s * 0.95 * g['hug'])
            L, w = lerp(112, 176, q), lerp(24, 36, q)
            c.move_to(-s * 6, -16)
            c.curve_to(s * w * 1.5, 10, s * w * 1.35, L * 0.75, s * 6, L)
            c.curve_to(-s * w * 0.7, L * 0.8, -s * w * 0.8, L * 0.3, -s * 26, 6)
            c.close_path()
            fill(c, ice(flip))
        return d
    sd = g['side']                                        # seen from the side, tummy down (swimming and sliding)

    def oar(a, far):
        def d(c):
            c.translate(-4, -268)
            c.rotate(a)
            c.move_to(-30, -14)
            c.curve_to(-46, 50, -34, 140, 4, 186)
            c.curve_to(34, 130, 40, 40, 30, -14)
            c.close_path()
            fill(c, mix(flip, INK, 0.25) if far else mix(flip, '#7f8fb5', 0.22))
        return d
    if sd > 0.5:
        cl.add(up(oar(g['arms'][0] - 0.5, True)), 12)
    elif not g['hug']:
        for k, s in enumerate((-1, 1)):
            cl.add(up(arm(k, s)), 12)

    def torso(c):
        c.move_to(0, -352)
        c.curve_to(92 * br, -340, 142 * br, -190, 124 * br, -96)
        c.curve_to(112, -26, 60, -20, 0, -20)
        c.curve_to(-60, -20, -112, -26, -124 * br, -96)
        c.curve_to(-142 * br, -190, -92 * br, -340, 0, -352)
        c.close_path()
        fill(c, ice(coat))
    cl.add(up(torso), 34)
    cl.add(up(lambda c: (blob(c, 72 * sd, -152, lerp(92, 50, sd), 128), fill(c, ice(belly)))), 20, 0.7)
    if sd > 0.5:
        cl.add(up(oar(g['arms'][1] - 0.5, False)), 10)
    if g['rows'] > 0.02 and sd < 0.5:                                  # tiny feathers, one row over the other, like the tiles of a roof
        def rows(c):
            blob(c, 0, -152, 92, 128)
            c.clip()
            for j in range(15):
                y = -36 - j * 17
                a = clamp(g['rows'] * 1.8 - j * 0.055)
                for i in range(-6, 7):
                    x = i * 17 + (8.5 if j % 2 else 0)
                    stroke(c, [(x - 8, y - 6), (x, y + 6), (x + 8, y - 6)], 3, '#8fa0b8', 0.75 * a, curve=True)
            c.reset_clip()
        cl.add(up(rows))
    if g['coat'] > 0.02:                                  # the golden glow under the chin
        cl.add(up(lambda c: (blob(c, 0, -262, 62 * g['c_head'] + 1, 26 * g['c_head'] + 1), fill(c, '#ffe08a', 0.8 * g['c_head']))), 10, 0.5)

    if g['jumper'] > 0.02:
        def wool(c):
            u = g['jumper']
            c.save()
            c.translate(0, -160 - 300 * (1 - min(1, u)))
            c.move_to(-66, -122)
            c.curve_to(-150, -90, -146, 40, -130, 82)
            c.curve_to(-60, 104, 60, 104, 130, 82)
            c.curve_to(146, 40, 150, -90, 66, -122)
            c.curve_to(30, -104, -30, -104, -66, -122)
            c.close_path()
            fill(c, ice('#ff5d73'))
            c.restore()
        cl.add(up(wool), 24)

        def knit(c):
            c.translate(0, -160 - 300 * (1 - min(1, g['jumper'])))
            for j, y in enumerate((-58, -12, 34)):
                for i in range(-6, 7):
                    x = i * 19
                    if abs(x) < 122 - 8 * (j == 0):
                        stroke(c, [(x - 9, y + 8 * (i % 2)), (x, y + 8 * ((i + 1) % 2)), (x + 9, y + 8 * (i % 2))], 7, ('#ffffff', '#ffd23f', '#ffffff')[j], 0.95)
            stroke(c, [(-60, -112), (0, -96), (60, -112)], 26, ice('#ffd23f'), curve=True)
            stroke(c, [(-126, 78), (0, 100), (126, 78)], 22, ice('#ffd23f'), curve=True)
            if g['frozen'] > 0.05:
                for i, x in enumerate(range(-110, 121, 37)):
                    n = (54 + 26 * (i % 3 == 1)) * g['frozen']
                    c.move_to(x - 13, 82 + 8 * (abs(x) < 70))
                    c.line_to(x, 88 + n)
                    c.line_to(x + 13, 82 + 8 * (abs(x) < 70))
                    c.close_path()
                    fill(c, '#e9f9ff', 0.95)
        cl.add(up(knit), 4)

    # ---- the egg on his feet, and the blanket
    if g['egg'] > 0.02 and not g['chick']:
        egg(cl, up, 0, -14, 44 * min(1, g['egg']), g['crack'])
    if g['chick'] > 0.02:
        chick(cl, up, 0, 10, 0.8, t, g['chick'], g['look'])
    if g['blanket'] > 0.02:
        def flap(c):
            q = g['blanket'] * (1 - 1.1 * g['chick'])
            c.move_to(-96, -128)
            c.curve_to(-104, -84, -84, -112 + 24 * q, -52, -104 + 24 * q)
            c.curve_to(-20, -96 + 20 * q, 20, -96 + 20 * q, 52, -104 + 24 * q)
            c.curve_to(84, -112 + 24 * q, 104, -84, 96, -128)
            c.curve_to(60, -170, -60, -170, -96, -128)
            c.close_path()
            fill(c, belly)
        cl.add(up(flap), 13, 0.8)

    # ---- the head
    def hd(f):
        return up(lambda c: (c.translate(0, -352), c.rotate(-g['upright']), f(c)))
    cl.add(hd(lambda c: (blob(c, 0, 0, 94, 86), fill(c, ice(head)))), 28)
    if g['c_head'] > 0.03:                                # the white and golden cheeks of a grown-up penguin
        cl.add(hd(lambda c: [(blob(c, k * 70, 26, 25, 36, k * 0.35), fill(c, mix(head, GOLD, g['c_head']))) for k in (-1, 1)]), 8)
    cl.add(hd(lambda c: [(blob(c, k * 34, -6, 32, 34), fill(c, ice(mix(head, '#ffffff', 0.85 * g['c_head'])))) for k in (-1, 1)]), 6)

    def eyes(c):
        for k in (-1, 1):
            eye(c, k * 34, -6, 25, g['look'], 0.64, g['blink'], mix(head, '#dde5f2', 0.9 * g['c_head']) if g['c_head'] > 0.3 else mix(head, INK, 0.1))
            brow(c, k * 34, -47, 15, -k * 0.7, mix(head, INK, 0.6) if g['c_head'] < 0.5 else '#e9eef7', g['worry'])
    cl.add(hd(eyes), 4, 0.4)

    def beak(c):
        o = g['open']
        if o > 0.04:
            c.move_to(-17, 32)
            c.curve_to(-14, 44 + 26 * o, 14, 44 + 26 * o, 17, 32)
            c.close_path()
            fill(c, '#7a1f38')
        c.move_to(-22, 22)
        c.curve_to(-10, 10, 10, 10, 22, 22)
        c.curve_to(14, 38, 6, 48 - 8 * o, 0, 50 - 10 * o)
        c.curve_to(-6, 48 - 8 * o, -14, 38, -22, 22)
        c.close_path()
        fill(c, ice(mix('#d8b98c', '#ff9a3c', g['c_body'])))
    cl.add(hd(beak), 7)

    def cheeks(c):
        for k in (-1, 1):
            blob(c, k * 58, 30, 15, 10)
            fill(c, '#ff8f7a', 0.5 * (1 - g['c_head']))
        if g['smile'] < 0:
            stroke(c, [(-13, 62), (0, 56), (13, 62)], 5, INK, 0.7 * -g['smile'] * (1 - clamp(g['open'] * 3)), curve=True)
    cl.add(hd(cheeks))
    if g['hug']:
        for k, s in enumerate((-1, 1)):
            cl.add(up(arm(k, s)), 12)


def fish(cl, x, y, s, t, face=1, col='#ffb04a', ph=0.0):
    w = math.sin(t * 9 + ph)
    pl = lambda f: (lambda c: (c.translate(x, y), c.scale(s * face, s), c.rotate(0.05 * w), f(c)))
    cl.add(pl(lambda c: (c.move_to(-46, 0), c.line_to(-88, -30 + 9 * w), c.line_to(-80, 9 * w), c.line_to(-88, 30 + 9 * w), c.close_path(), fill(c, mix(col, '#ffffff', 0.25)))), 6)
    cl.add(pl(lambda c: (blob(c, 0, 0, 58, 32), fill(c, col))), 14)
    cl.add(pl(lambda c: (blob(c, 30, -6, 11, 11), fill(c, '#ffffff'), blob(c, 33, -6, 6, 7), fill(c, '#171024'), stroke(c, [(2, -12), (-6, 0), (2, 12)], 4, mix(col, INK, 0.3), 0.7, curve=True))))
