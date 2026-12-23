"""The giraffe, in clay, seen from the side (he looks to the right). (x, y): the ground under his middle."""
import math
from clay import blob, fill, stroke, bez, taper, mix, lerp, clamp
from cast_kit import CLAY, INK, placer, step, eye, brow

FUR, PATCH, PALE = '#ffc861', '#b8682c', '#fff0c9'
BASE = dict(x=400, y=1560, s=1.0, ang=0.0, hop=0.0, squash=0.0, gait=0.0, dist=0.0, stride=260.0, t=0.0, look=(0.4, 0), blink=0.0, smile=0.5, open=0.0, worry=0.0,
            legs=0.0, neck=0.0, lean=-1.32, split=0.0, bones=0.0, heart=0.0, beat=0.0, blood=0.0, tongue=0.0, wrap=0.0, purple=0.0, chew=0.0, dizzy=0.0,
            c_leg=0.0, c_neck=0.0, c_head=0.0, c_body=0.0, spots=0.0, wig=0.3)


def shape(g):
    """Where things are, in local units (0, 0 = the ground)."""
    L = lerp(92, 330, g['legs']) * (1 - 0.34 * g['split'])
    N = lerp(70, 430, g['neck'])
    a = g['lean'] + 0.05 * g['dizzy'] * math.sin(g['t'] * 4) + 0.012 * math.sin(g['t'] * 2)
    by = -L - 46
    nx, ny = 66, by - 26
    hx, hy = nx + N * math.cos(a), ny + N * math.sin(a)
    return L, N, a, by, nx, ny, hx, hy


def at(g, px, py):
    g = {**BASE, **g}
    return g['x'] + px * g['s'], g['y'] + g['hop'] + py * g['s']


def head_at(g):
    h = shape({**BASE, **g})
    return at(g, h[6] + 46, h[7] - 20)


def neck_pts(g, u0=0.0, u1=1.0, n=30):
    L, N, a, by, nx, ny, hx, hy = shape(g)
    bend = 0.16 * N * (1 if a < -0.4 else -1)
    p = bez([(nx - 8, ny + 26), (nx + math.cos(a) * N * 0.3 + bend * 0.5, ny + math.sin(a) * N * 0.25), (hx - math.cos(a) * N * 0.3 + bend * 0.2, hy - math.sin(a) * N * 0.3), (hx, hy)], n)
    return p[int(u0 * n):int(u1 * n) + 1]


def heart(c, x, y, r):
    c.move_to(x, y + r)
    c.curve_to(x - r * 1.5, y - r * 0.1, x - r * 0.9, y - r * 1.15, x, y - r * 0.4)
    c.curve_to(x + r * 0.9, y - r * 1.15, x + r * 1.5, y - r * 0.1, x, y + r)
    c.close_path()


def giraffe(cl, **kw):
    g = {**BASE, **kw}
    t, up = g['t'], placer(g, 0.015)
    L, N, a, by, nx, ny, hx, hy = shape(g)
    leg, neck, head, body = (mix(CLAY, FUR, g[k]) for k in ('c_leg', 'c_neck', 'c_head', 'c_body'))
    legd = mix(leg, INK, 0.16)
    hoof = mix(CLAY, '#7a4a2a', g['c_leg'])
    LX = (78, 44, -46, -80)

    def one(k):
        def d(c):
            x = LX[k]
            dx, lift, _ = step(g, k)
            col = leg if k in (0, 3) else legd
            top = by + (6 if k > 1 else -4)
            if k < 2:
                dx += (150 if k == 0 else -128) * g['split']
            fy = -30 * lift
            w = lerp(26, 32, g['legs'])
            stroke(c, [(x, top), (x + dx * 0.5 + 9 * lift, (top + fy) / 2), (x + dx, fy - 16)], w, col, curve=True)
            if g['legs'] > 0.1:
                blob(c, x + dx * 0.5 + 6 * lift, (top + fy) / 2 + 12, 20, 24)
                fill(c, col)
            blob(c, x + dx + 3, fy - 13, 22, 14)
            fill(c, mix(hoof, INK, 0.12 if k in (1, 2) else 0))
        return d
    for k in (1, 2):
        cl.add(up(one(k)), 9)
    tw = g['wig'] * math.sin(t * 5)
    cl.add(up(lambda c: (stroke(c, [(-96, by + 4), (-138, by + 40), (-128 + 26 * tw, by + 112)], 12, body, curve=True), blob(c, -128 + 28 * tw, by + 126, 13, 24), fill(c, mix(body, '#5b3420', 0.7)))), 6)
    P = neck_pts(g)
    if N > 90:                                               # the mane, behind the neck
        def mane(c):
            col = mix(neck, PATCH, 0.85 * g['c_neck'])
            for i in range(2, len(P)):
                (x0, y0), (x1, y1) = P[i - 1], P[i]
                d = math.hypot(x1 - x0, y1 - y0) or 1
                blob(c, x1 + (y1 - y0) / d * 27 * (1.35 - 0.5 * i / len(P)), y1 - (x1 - x0) / d * 27 * (1.35 - 0.5 * i / len(P)), 13, 13)
            fill(c, col)
        cl.add(up(mane), 6)
    cl.add(up(lambda c: taper(c, P, lerp(66, 84, g['neck']), 46, neck)), 16)

    def torso(c):
        blob(c, 0, by, 112, 66 + 1.5 * math.sin(t * 2.4), -0.16)
        fill(c, body)
    cl.add(up(torso), 28)
    for k in (3, 0):
        cl.add(up(one(k)), 9)
    if g['spots'] > 0.02:                                    # his patches
        def patches(c):
            u = g['spots']
            for px, py, q in ((-66, 8, 25), (-28, -26, 27), (-22, 24, 24), (18, -4, 27), (22, -44, 17), (56, 22, 22), (62, -26, 21), (-70, -26, 17)):
                c.new_sub_path()
                for i in range(6):
                    an = i * math.pi / 3 + px
                    r = q * u * (1 + 0.12 * math.sin(i * 2.3 + py))
                    (c.move_to if i == 0 else c.line_to)(px + math.cos(an) * r, by + py + math.sin(an) * r * 0.86)
                c.close_path()
                fill(c, PATCH, 0.92)
            for i in range(4, len(P) - 3, 4):
                x, y = P[i]
                r = lerp(19, 11, i / len(P)) * u
                sd = 9 if (i // 4) % 2 else -9
                blob(c, x + sd, y, r, r * 0.9, 0.5)
                fill(c, PATCH, 0.92)
        cl.add(up(patches), 3, 0.3)
    if g['heart'] > 0.02:                                    # his big heart, seen from outside
        def h(c):
            r = 38 * g['heart'] * (1 + 0.24 * g['beat'])
            blob(c, 40, by - 4, r * 1.5, r * 1.36)
            fill(c, '#5a1630', 0.5)
            heart(c, 40, by, r)
            fill(c, '#ff3d5e')
        cl.add(up(h), 8)
    if g['blood'] > 0.02:                                    # little red drops climb up his neck
        def drops(c):
            n = len(P) - 1
            for i in range(9):
                q = (i / 9 + t * 0.55) % 1
                if q < g['blood']:
                    x, y = P[int(q * n)]
                    heart(c, x, y, 9.5)
                    fill(c, '#ff3d5e')
        cl.add(up(drops), 3)
    if g['bones'] > 0.02:                                    # the seven bones of his neck
        def bones(c):
            taper(c, P, 50, 28, mix('#4a3350', '#4a3350', 0))
        cl.add(up(bones), 4, 0.4)
        for i in range(7):
            q = clamp(g['bones'] - i)
            if q > 0.02:
                u = (i + 0.62) / 7.3
                x, y = P[int(u * (len(P) - 1))]
                x1, y1 = P[min(len(P) - 1, int(u * (len(P) - 1)) + 1)]
                an = math.atan2(y1 - y, x1 - x)
                cl.add(up(lambda c, x=x, y=y, an=an, q=q, u=u: (blob(c, x, y, 23 * q, lerp(19, 13, u) * q, an), fill(c, '#fffaf0'), blob(c, x, y, 7 * q, lerp(25, 18, u) * q, an), fill(c, '#fffaf0'))), 5)

    # ---- the head
    tilt = clamp((g['lean'] + 1.32) / 2.1) * 0.7

    def hd(f):
        return up(lambda c: (c.translate(hx, hy - 10), c.rotate(tilt + 0.06 * g['dizzy'] * math.sin(t * 5)), f(c)))
    if g['tongue'] > 0.02:
        def tongue(c):
            u, w = g['tongue'], g['wrap']
            end = (lerp(178, 196, w), lerp(66, -34, w) + 6 * math.sin(t * 7) * (1 - w))
            pts = bez([(78, 24), (118, 44), (lerp(150, 214, w), lerp(66, 48, w)), end], 26)
            pts = pts[:max(2, int(len(pts) * u))]
            taper(c, pts, 21, 17, mix('#ff9aae', '#6d3aa8', g['purple']))
        cl.add(hd(tongue), 6)

    def horns(c):
        for x in (-20, 6):
            stroke(c, [(x, -34), (x - 6, -76)], 13, head)
            blob(c, x - 7, -80, 12, 11)
            fill(c, mix(head, '#5b3420', 0.75 * max(g['c_head'], 0)))
        blob(c, -48, -30, 28, 12, 0.5)
        fill(c, mix(head, INK, 0.08))
    cl.add(hd(horns), 6)

    def skull(c):
        blob(c, 0, 0, 50, 45)
        fill(c, head)
        blob(c, 48, 14, 46, 30, 0.14)
        fill(c, head)
    cl.add(hd(skull), 18)
    if g['open'] > 0.04:
        cl.add(hd(lambda c: (blob(c, 70, 32 + 4 * g['open'], 23, 5 + 15 * g['open']), fill(c, '#7a1f38'))))
    jaw = 7 * g['chew'] * math.sin(t * 15)

    def muzzle(c):
        col = mix(head, PALE, 0.7 * g['c_head'])
        if g['open'] > 0.04 or g['chew']:
            blob(c, 68 + jaw, 38 + 11 * g['open'], 24, 9)
            fill(c, col)
        blob(c, 72, 15, 28, 21)
        fill(c, col)
    cl.add(hd(muzzle), 7)

    def face(c):
        blob(c, 83, 7, 5, 4.4)
        fill(c, INK, 0.8)
        sm = g['smile']
        stroke(c, [(91, 24 + 2 * sm), (66, 30 + 7 * sm), (38, 30 - 11 * sm)], 4.5, INK, 0.8 * (1 - clamp(g['open'] * 3)), curve=True)
        blob(c, 20, 21, 12, 8)
        fill(c, '#ff8f7a', 0.45)
    cl.add(hd(face))
    cl.add(hd(lambda c: [(blob(c, dx, -13, r + 5, r + 5), fill(c, head)) for dx, r in ((30, 18), (-6, 22))]), 6)

    def eyes(c):
        for dx, r in ((30, 18), (-6, 22)):
            lk = g['look']
            if g['dizzy'] > 0.5:
                lk = (0.8 * math.cos(t * 9 + dx), 0.8 * math.sin(t * 9 + dx))
            eye(c, dx, -13, r, lk, 0.6, g['blink'], mix(head, INK, 0.12), lash=0.55 * g['c_head'])
            brow(c, dx, -13 - r - 11, 12, 0.7 if dx < 0 else -0.7, mix(head, INK, 0.6), g['worry'])
    cl.add(hd(eyes), 4, 0.4)


def acacia(cl, x, y, t, eaten=0.0, near=False, top=-960):
    """A tall flat-topped tree; (x, y) is the foot of its trunk. near: with thorns."""
    from cast_kit import tuft
    import random
    sway = 5 * math.sin(t * 1.3)
    cl.add(lambda c: (taper(c, bez([(x + 40, y + 20), (x - 10, y - 330), (x + 60, y - 600), (x + 20, y + top + 90)]), 84, 40, '#9a6b45'),
                      stroke(c, [(x + 36, y - 560), (x - 60, y + top + 180), (x - 150, y + top + 60)], 26, '#9a6b45', curve=True),
                      stroke(c, [(x + 30, y - 640), (x + 130, y + top + 200), (x + 210, y + top + 40)], 26, '#9a6b45', curve=True)), 14)
    P = ((-250, 30, 88), (-150, -34, 104), (-20, -70, 118), (120, -52, 110), (250, 0, 96), (-90, 44, 92), (60, 40, 100), (190, 60, 84), (-205, 84, 62))
    for i, (px, py, r) in enumerate(P):
        u = 1 - eaten if i == 8 else 1 - 0.45 * eaten if i == 0 else 1
        if u > 0.05:
            cl.add(lambda c, px=px, py=py, r=r, i=i, u=u: tuft(c, x + px + sway, y + top + py, r * u, '#3f9c52', '#62c26f', seed=i, flat=0.62), 12)
    if near:
        def thorns(c):
            q = random.Random(4)
            for i in range(16):
                bx, by, an = x + sway + q.uniform(-330, -120), y + top + q.uniform(-10, 130), q.uniform(1.6, 4.4)
                n = q.uniform(34, 50)
                c.move_to(bx - math.sin(an) * 6, by + math.cos(an) * 6)
                c.line_to(bx + math.cos(an) * n, by + math.sin(an) * n)
                c.line_to(bx + math.sin(an) * 6, by - math.cos(an) * 6)
                c.close_path()
                fill(c, '#fff3d6')
        cl.add(thorns, 3)
