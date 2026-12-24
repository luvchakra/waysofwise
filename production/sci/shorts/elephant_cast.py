"""The elephant, in clay, seen from the side (he looks to the right). (x, y): the ground under his middle."""
import math
from clay import blob, fill, stroke, bez, taper, mix, lerp, clamp, rrect
from cast_kit import CLAY, INK, placer, step, eye, brow

SKIN, PINK, NAIL = '#8fa3bd', '#eeb0b4', '#f4ecdf'
BASE = dict(x=430, y=1330, s=1.28, ang=0.0, hop=0.0, squash=0.0, gait=0.0, dist=0.0, stride=210.0, t=0.0, look=(0.3, 0), blink=0.0, smile=0.6, open=0.0, worry=0.0,
            pads=0.0, press=0.0, sore=0.0, skates=0.0, xray=0.0, ears=0.0, flap=0.0, veins=0.0, trunk=0.0, tip=(70, 190), curl=30.0, water=0.0, hot=0.0, nod=0.0,
            c_leg=0.0, c_ear=0.0, c_head=0.0, c_body=0.0)
UP = 236                                # how high the middle of his body is
HX, HY = 208, -74                       # the middle of his head, from there
LEGX = (112, 66, -66, -116)             # front near, front far, back far, back near
NOSE = (HX + 84, HY + 26)               # where the trunk starts


def at(g, x, y):
    """A point of his body (local, from the middle of the body) in the picture."""
    g = {**BASE, **g}
    return g['x'] + x * g['s'], g['y'] + g['hop'] + (y - UP) * g['s']


def elephant(cl, **kw):
    g = {**BASE, **kw}
    t, place = g['t'], placer(g, 0.012)
    leg, ear, head, body = (mix(CLAY, SKIN, g[k]) for k in ('c_leg', 'c_ear', 'c_head', 'c_body'))
    head = mix(head, '#ff7a5c', 0.42 * g['hot'])
    body = mix(body, '#ff8a66', 0.3 * g['hot'])
    legd = mix(leg, INK, 0.15)
    up = lambda f: place(lambda c: (c.translate(0, -UP), f(c)))
    br = 1 + 0.012 * math.sin(t * 2.4)
    hx, hy = HX, HY + 2 * math.sin(t * 2.4) + 34 * g['nod']

    def one(k):
        def d(c):
            dx, lift, _ = step(g, k)
            x, fy = LEGX[k], UP - 26 * lift
            col = leg if k in (0, 3) else legd
            stroke(c, [(x, 40), (x + dx * 0.4 + 8 * lift, 130), (x + dx, fy - 44)], 76, col, curve=True)
            p = g['pads']
            rx, ry = lerp(36, 52, p) * (1 + 0.16 * g['press']), lerp(26, 31, p) * (1 - 0.22 * g['press'])
            blob(c, x + dx + 3 * p, fy - ry, rx, ry)
            fill(c, mix(col, '#ff5a4a', 0.75 * g['sore']))
            if p < 0.9:                                   # hard, flat soles
                rrect(c, x + dx - 40, fy - 15, 80, 15, 4)
                fill(c, mix(mix(col, '#ff5a4a', 0.75 * g['sore']), INK, 0.12), 1 - p)
        return d

    def nails(c):
        for k in (0, 3):
            dx, lift, _ = step(g, k)
            for i in range(3):
                blob(c, LEGX[k] + dx + 14 + i * 16, UP - 26 * lift - 15 - (i == 2) * 3, 8 * g['pads'], 10 * g['pads'])
                fill(c, NAIL)
    for k in (1, 2):
        cl.add(up(one(k)), 14)
    wag = math.sin(t * 4)
    cl.add(up(lambda c: (taper(c, bez([(-184, -30), (-226, 0), (-222 + 12 * wag, 60), (-232 + 22 * wag, 104)]), 22, 10, body),
                         blob(c, -232 + 22 * wag, 112, 12, 20), fill(c, mix(body, INK, 0.45)))), 6)
    cl.add(up(lambda c: (blob(c, 0, 0, 198, 142 * br), fill(c, body), blob(c, 96, -14, 122, 122), fill(c, body))), 46)
    for k in (3, 0):
        cl.add(up(one(k)), 14)
    if g['pads'] > 0.05:
        cl.add(up(nails), 3)
    if g['xray'] > 0.02:                                  # inside the front foot: tiptoe bones, and the cushion under the heel
        def xr(c):
            u, x = g['xray'], LEGX[0]
            rrect(c, x - 34, 62, 72, 158, 32)
            fill(c, '#4b3a78', u)
            blob(c, x - 12, 194 + 3 * g['press'], 27 * (1 + 0.15 * g['press']), 19 * (1 - 0.25 * g['press']))
            fill(c, '#ffd76a', u)
            stroke(c, [(x - 2, 78), (x + 2, 138)], 17, '#fff8ea', u)
            stroke(c, [(x + 4, 150), (x + 15, 178)], 14, '#fff8ea', u)
            stroke(c, [(x + 18, 188), (x + 26, 207)], 11, '#fff8ea', u)
        cl.add(up(xr), 4, 0.5)
    if g['skates'] > 0.02:
        def skates(c):
            q = g['skates']
            for x in LEGX:
                rrect(c, x - 44 * q, UP - 34 * q, 96 * q, 30 * q, 12 * q)
                fill(c, '#ff5d73')
                for dx in (-24, 30):
                    blob(c, x + dx * q, UP + 6, 17 * q, 17 * q)
                    fill(c, '#ffd23f')
                    a = g['x'] / 22
                    blob(c, x + dx * q + 7 * math.cos(a), UP + 6 + 7 * math.sin(a), 5 * q, 5 * q)
                    fill(c, '#d98a1f')
        cl.add(up(skates), 7)

    # ---- the ears fan like big leaves; before they are built they are only two little buttons
    def fan(side):
        def d(c):
            u, f = g['ears'], g['flap']
            c.translate(hx - (52 if side else -8), hy - 22)
            c.scale((1 - 0.62 * abs(f)) * (1 if side else 0.8), 1)
            c.rotate(0.10 * f)
            q = lerp(0.2, 1, u)
            c.scale(q, q)
            c.move_to(26, -74)
            c.curve_to(-40, -150, -190, -120, -186, -14)
            c.curve_to(-184, 70, -128, 150, -70, 142)
            c.curve_to(-26, 134, 10, 74, 26, 34)
            c.close_path()
            fill(c, mix(ear, INK, 0 if side else 0.16))
        return d

    def inner(c):
        c.translate(hx - 52, hy - 22)
        c.scale(1 - 0.62 * abs(g['flap']), 1)
        c.rotate(0.10 * g['flap'])
        q = lerp(0.2, 1, g['ears'])
        c.scale(q * 0.76, q * 0.76)
        c.translate(-20, 2)
        c.move_to(20, -74)
        c.curve_to(-40, -150, -190, -120, -186, -14)
        c.curve_to(-184, 70, -128, 150, -70, 142)
        c.curve_to(-26, 134, 10, 74, 20, 34)
        c.close_path()
        fill(c, mix(CLAY, PINK, g['c_ear']), 0.85)
        if g['veins'] > 0.02:
            col = mix('#ff6b5c', '#55b8ff', clamp(g['veins'] * 2 - 1))
            for pts in ([(4, 0), (-60, -20), (-104, -66), (-146, -70)], [(-40, -14), (-90, -6), (-130, 0), (-164, 10)], [(4, 10), (-50, 30), (-80, 70), (-84, 112)], [(-52, 38), (-90, 40), (-120, 60), (-134, 84)]):
                stroke(c, pts, 9, col, 0.8 * min(1, g['veins'] * 2), curve=True)
    cl.add(up(fan(0)), 12)

    def skull(c):
        blob(c, hx, hy, 104, 98)
        fill(c, head)
        blob(c, hx + 10, hy - 50, 74, 60)
        fill(c, head)
        blob(c, hx + 60, hy + 34, 52, 50)
        fill(c, head)
    cl.add(up(skull), 30)
    # the mouth is under the trunk
    if g['open'] > 0.04:
        cl.add(up(lambda c: (blob(c, hx + 42, hy + 78, 30, 7 + 22 * g['open'], -0.2), fill(c, '#7a1f38'))))
    cl.add(up(lambda c: (blob(c, hx + 32, hy + 88 + 22 * g['open'], 38, 17, -0.25), fill(c, head))), 8)
    cl.add(up(fan(1)), 16)
    if g['ears'] > 0.3:
        cl.add(up(inner), 8, 0.7)

    # ---- the trunk
    nx, ny = hx + 84, hy + 26
    T = g['trunk']
    tx, ty = nx + lerp(26, g['tip'][0], T), ny + lerp(26, g['tip'][1], T)
    cu = g['curl'] * T
    path = bez([(nx - 20, ny - 6), (nx + 34 + 26 * T, ny + 10 + 30 * T), (tx + cu, lerp(ny, ty, 0.55)), (tx, ty)], 30)
    cl.add(up(lambda c: taper(c, path, 84, lerp(56, 38, T), head)), 15)

    def rings(c):
        for i in range(7, 29, 3):
            (x0, y0), (x1, y1) = path[i - 1], path[i + 1]
            d = math.hypot(x1 - x0, y1 - y0) or 1
            px, py = -(y1 - y0) / d, (x1 - x0) / d
            w = lerp(84, lerp(56, 38, T), i / 30) * 0.33
            x, y = path[i]
            stroke(c, [(x - px * w, y - py * w), (x + (x1 - x0) / d * 6, y + (y1 - y0) / d * 6), (x + px * w, y + py * w)], 4, mix(head, INK, 0.45), 0.5 * T, curve=True)
        (x0, y0), (x1, y1) = path[-3], path[-1]
        a = math.atan2(y1 - y0, x1 - x0)
        for s in (-1, 1):                                 # two nostrils at the tip
            blob(c, x1 + 8 * math.cos(a) - s * 8 * math.sin(a), y1 + 8 * math.sin(a) + s * 8 * math.cos(a), 5, 5)
            fill(c, INK, 0.75)
        if g['water'] > 0.02:                             # the water going up his nose
            n = int(30 * clamp(g['water']))
            for i in range(30 - n, 30):
                q = 0.5 + 0.5 * math.sin(i * 1.1 + t * 16)
                blob(c, *path[i], lerp(17, 11, i / 30) * (0.75 + 0.35 * q), lerp(17, 11, i / 30) * (0.75 + 0.35 * q))
                fill(c, '#46b7ff', 0.85)
    cl.add(up(rings))

    def face(c):
        sm = g['smile']
        stroke(c, [(hx + 4, hy + 66 - 10 * sm), (hx + 20, hy + 78 + 5 * sm), (hx + 48, hy + 80 + 3 * sm)], 5, INK, 0.75 * (1 - clamp(g['open'] * 3)), curve=True)
        blob(c, hx + 8, hy + 40, 19, 13)
        fill(c, '#ff8f7a', 0.45)
    cl.add(up(face))
    cl.add(up(lambda c: [(blob(c, hx + dx, hy - 14, r + 6, r + 6), fill(c, head)) for dx, r in ((74, 20), (26, 25))]), 7)

    def eyes(c):
        for dx, r in ((74, 20), (26, 25)):
            eye(c, hx + dx, hy - 14, r, g['look'], 0.62, g['blink'], mix(head, INK, 0.12), lash=0.55 * g['c_body'])
            brow(c, hx + dx, hy - 14 - r - 14, 15, 0.7 if dx < 50 else -0.7, mix(head, INK, 0.6), g['worry'])
    cl.add(up(eyes), 4, 0.4)
    return [at(g, *p) for p in (path[-1], (hx + 42, hy + 78))]        # the tip of the trunk, the mouth
