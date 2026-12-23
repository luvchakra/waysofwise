"""The camel, in clay, seen from the side (she looks to the right). (x, y): the ground under her middle."""
import math
import random
from clay import blob, fill, stroke, bez, taper, mix, lerp, clamp
from cast_kit import CLAY, INK, placer, step, eye, brow, boot, tuft

FUR, DARK, PALE = '#c98544', '#a5672f', '#f0c890'
BASE = dict(x=400, y=1330, s=1.5, ang=0.0, hop=0.0, squash=0.0, gait=0.0, dist=0.0, stride=230.0, t=0.0, look=(0.4, 0), blink=0.0, smile=0.5, open=0.0,
            worry=0.0, feet=0.0, spread=(0, 0, 0, 0), boots=0.0, sand=0.0, shut=0.0, lash=0.0, hump=0.0, tough=0.0, inside=0.0, water=0.0, fat=0.0, lunch=0.0,
            c_leg=0.0, c_head=0.0, c_body=0.0, nod=0.0, chew=0.0, dirt=0.0, wig=0.3)
HEAD = (222, -188)                    # local, before the nod
LEGX = (98, 62, -62, -98)             # front near, front far, back far, back near


def head_at(g):
    """Where her head is in the picture (for bursts and lenses)."""
    return g['x'] + (HEAD[0] + 20) * g['s'], g['y'] + (HEAD[1] - 230) * g['s']


def camel(cl, **kw):
    g = {**BASE, **kw}
    t, place = g['t'], placer(g, 0.02)
    leg, head, body = (mix(CLAY, FUR, g[k]) for k in ('c_leg', 'c_head', 'c_body'))
    legd = mix(leg, INK, 0.16)
    up = lambda f: place(lambda c: (c.translate(0, -230), f(c)))
    bob = 3 * math.sin(4 * math.pi * g['dist'] / g['stride']) * g['gait'] + 2 * math.sin(t * 2.4)
    nx, ny = HEAD[0], HEAD[1] + bob + 46 * g['nod']

    def one(k):
        def d(c):
            x = LEGX[k]
            dx, lift, _ = step(g, k)
            col = leg if k in (0, 3) else legd
            fy = 230 - 30 * lift
            w = lerp(17, 33, g['feet'])
            kx = x + dx * 0.45 + 13 * lift * (1 if k < 2 else -1)
            stroke(c, [(x, 46), (kx, 138), (x + dx, fy - 14)], w, col, curve=True)
            if g['feet'] > 0.02:
                blob(c, kx, 140, 21 * g['feet'], 24 * g['feet'])
                fill(c, col)
            q = g['spread'][k]
            rx, ry = lerp(9, 45, g['feet']) * (1 + 0.38 * q), lerp(8, 20, g['feet']) * (1 - 0.32 * q)
            blob(c, x + dx + 6 * g['feet'], fy - ry, rx, ry)
            fill(c, mix(col, PALE, 0.35 * g['feet']))
            if g['boots'] > 0.02:
                boot(c, x + dx, 232, 0.86 * g['boots'], sand=g['sand'])
        return d

    def toes(c):
        if g['feet'] < 0.3:
            return
        for k in (0, 3):
            dx, lift, _ = step(g, k)
            x = LEGX[k] + dx + 6
            stroke(c, [(x + 14, 230 - 30 * lift - 27), (x + 17, 230 - 30 * lift - 7)], 5, mix(leg, INK, 0.5), g['feet'])
    for k in (1, 2):
        cl.add(up(one(k)), 9)
    # tail
    cl.add(up(lambda c: (taper(c, bez([(-128, -6), (-168, 20), (-160 + 26 * g['wig'] * math.sin(t * 5), 70), (-172 + 40 * g['wig'] * math.sin(t * 5 - 0.6), 104)]), 20, 10, body),
                         blob(c, -172 + 40 * g['wig'] * math.sin(t * 5 - 0.6), 112, 13, 22), fill(c, mix(body, INK, 0.35)))), 6)
    # the neck goes down and up again, like a camel's
    cl.add(up(lambda c: taper(c, bez([(92, 4 + bob * 0.3), (196, 74), (212, -30 + bob), (nx - 6, ny + 14)]), 92, 58, body)), 18)
    if g['hump'] > 0.02:
        def hump(c):
            h = g['hump']
            c.move_to(-98, -34)
            c.curve_to(-66, -50 - 40 * h, -52, -62 - 118 * h, -6, -62 - 118 * h)
            c.curve_to(40, -62 - 118 * h, 52, -50 - 40 * h, 86, -34)
            c.close_path()
            fill(c, body)
        cl.add(up(hump), 22)
    cl.add(up(lambda c: (blob(c, 0, 0, 142, 84 + 1.6 * math.sin(t * 2.4)), fill(c, body))), 34)
    for k in (3, 0):
        cl.add(up(one(k)), 9)
    cl.add(up(toes))
    if g['inside'] > 0.02:
        h = g['hump']

        def inside(c):
            """What is in the hump: water, or not."""
            c.save()
            c.translate(-6, -84)
            c.scale(g['inside'], g['inside'])
            c.move_to(-54, 18)
            c.curve_to(-42, -26, -34, -70 * h, 0, -72 * h)
            c.curve_to(34, -70 * h, 42, -26, 54, 18)
            c.curve_to(30, 34, -30, 34, -54, 18)
            c.close_path()
            fill(c, mix('#5a3a22', '#5a3a22', 0))
            c.move_to(-54, 18)
            c.curve_to(-42, -26, -34, -70 * h, 0, -72 * h)
            c.curve_to(34, -70 * h, 42, -26, 54, 18)
            c.curve_to(30, 34, -30, 34, -54, 18)
            c.close_path()
            c.clip()
            if g['water'] > 0.02:
                y = lerp(40, -44, g['water'])
                c.move_to(-70, 60)
                c.line_to(-70, y)
                for i in range(15):
                    c.line_to(-70 + i * 10, y + 5 * math.sin(i * 0.9 + t * 6))
                c.line_to(70, 60)
                c.close_path()
                fill(c, '#46b7ff')
            if g['fat'] > 0.02:
                r = random.Random(4)
                for i in range(26):
                    a = clamp(g['fat'] * 1.6 - i * 0.022)
                    blob(c, r.uniform(-46, 46), 26 - i * 3.6 + r.uniform(-5, 5), 17 * a, 14 * a)
                    fill(c, ('#ffe08a', '#ffd15c', '#fff0b8')[i % 3])
            c.restore()
        cl.add(up(inside), 5, 0.6)
    if g['lunch'] > 0.02:
        def handle(c):
            u, y = g['lunch'], -62 - 118 * g['hump']
            stroke(c, [(-34, y + 14), (-34, y - 38 * u), (22, y - 38 * u), (22, y + 14)], 13, '#ff5d73')
            for dx in (-34, 22):
                blob(c, dx, y + 14, 11 * u, 11 * u)
                fill(c, '#ffd23f')
        cl.add(up(handle), 6)

    # ---- the head
    def skull(c):
        for s in (-1, 1):                                   # ears
            blob(c, nx - 26 + s * 13, ny - 48, 11, 20, -0.5 + s * 0.25)
            fill(c, mix(head, INK, 0.1))
        blob(c, nx, ny, 57, 50)
        fill(c, head)
        blob(c, nx + 52, ny + 20, 52, 36, 0.12)
        fill(c, head)
    cl.add(up(skull), 20)
    jaw = 9 * g['chew'] * math.sin(t * 15)

    def lips(c):
        """Tough, rubbery lips."""
        u = g['tough']
        col = mix(head, '#8c4b34', 0.75 * u)
        blob(c, nx + 82 + jaw, ny + 46 + 12 * g['open'], 28 + 5 * u, 11 + 5 * u)
        fill(c, col)
        blob(c, nx + 84, ny + 26, 28 + 7 * u, 17 + 4 * u)
        fill(c, col)
    if g['open'] > 0.04:
        cl.add(up(lambda c: (blob(c, nx + 78, ny + 40 + 6 * g['open'], 25, 6 + 17 * g['open']), fill(c, '#7a1f38'))))
    cl.add(up(lips), 8)

    def face(c):
        # nostril: a round hole, or shut like a little smile
        hx, hy, q = nx + 86, ny + 8, g['shut']
        if q < 0.9:
            blob(c, hx, hy, 9, 8.5 * (1 - q) + 0.6, -0.5)
            fill(c, INK, 0.85)
        if q > 0.25:
            stroke(c, [(hx - 11, hy - 4), (hx, hy + 5), (hx + 11, hy - 2)], 5, INK, 0.8 * q, curve=True)
        if g['dirt'] > 0.02:
            r = random.Random(3)
            for i in range(12):
                blob(c, hx + r.uniform(-20, 18), hy + r.uniform(-11, 13), r.uniform(3, 5.5), r.uniform(3, 5))
                fill(c, r.choice(['#f1c27a', '#ffdc9c', '#d99c4c']), g['dirt'])
        sm = g['smile']
        stroke(c, [(nx + 102, ny + 38 + 3 * sm), (nx + 74, ny + 41 + 9 * sm), (nx + 42, ny + 40 - 13 * sm)], 5, INK, 0.8 * (1 - clamp(g['open'] * 3)), curve=True)
        blob(c, nx + 20, ny + 25, 14, 9)
        fill(c, '#ff8f7a', 0.4)
    cl.add(up(face))
    cl.add(up(lambda c: [(blob(c, nx + dx, ny - 15, r + 6, r + 6), fill(c, head)) for dx, r in ((34, 21), (-8, 25))]), 7)

    def eyes(c):
        for dx, r in ((34, 21), (-8, 25)):
            eye(c, nx + dx, ny - 15, r, g['look'], 0.6, g['blink'], mix(head, INK, 0.12), lash=g['lash'])
            brow(c, nx + dx, ny - 15 - r - 13, 14, 0.7 if dx < 0 else -0.7, mix(head, INK, 0.6), g['worry'])
    cl.add(up(eyes), 4, 0.4)
    return nx, ny


def bush(cl, x, y, s, t, left=1.0, near=True):
    """A thorny green bush; left: how much of it she has not eaten yet."""
    r = random.Random(8)
    at = [(-150, -60), (-90, -150), (0, -200), (95, -150), (150, -55), (45, -75), (-50, -80), (0, -20)]

    def pl(f):
        return lambda c: (c.translate(x, y), c.scale(s, s), c.rotate(0.012 * math.sin(t * 1.7)), f(c))
    cl.add(pl(lambda c: [stroke(c, [(0, 10), (px * 0.6, py * 0.5), (px, py)], 14, '#8a6a3a', curve=True) for px, py in at]), 6)
    for i, (px, py) in enumerate(at):
        u = 1.0 if i not in (0, 1, 6) else clamp(left * 3 - (0, 1, 2)[(0, 1, 6).index(i)])
        if u > 0.05:
            cl.add(pl(lambda c, px=px, py=py, u=u, i=i: tuft(c, px, py, 74 * u, '#3fa35a', '#5cc474', seed=i)), 10)
    if near:
        def thorns(c):
            for i, (px, py) in enumerate(at):
                for k in range(4):
                    a = r.uniform(0, 6.28)
                    bx, by = px + math.cos(a) * 48, py + math.sin(a) * 42
                    c.move_to(bx - math.sin(a) * 7, by + math.cos(a) * 7)
                    c.line_to(bx + math.cos(a) * 38, by + math.sin(a) * 38)
                    c.line_to(bx + math.sin(a) * 7, by - math.cos(a) * 7)
                    c.close_path()
                    fill(c, '#fff3d6')
        cl.add(pl(thorns), 3)
