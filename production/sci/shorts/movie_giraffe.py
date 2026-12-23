"""The giraffe: scenes and sound. Words are in script_giraffe.py, the character in giraffe_cast.py."""
import math
import random
import cairo
import cv2
import numpy as np
import kit
from kit import (A, E_, S, B, SC, TOTAL, W, H, Cam, Clay, Flat, blob, fill, stroke, rrect, lerp, clamp, pop, ramp, keys,
                 big_words, star, burst, night, chip, qmark)
from cast_kit import vgrad
from giraffe_cast import giraffe, acacia, head_at
from kid_cast import kid

GY = 1560                                  # the ground line
X0, TX = 420, 1010                         # where he stands, the foot of the tree
POOL = 2350                                # the middle of the water
WX, WY, WW, WH = -900, -900, 4600, 3700


def make_world():
    buf = np.zeros((WH, WW, 4), np.uint8)
    s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, WW, WH)
    c = cairo.Context(s)
    c.translate(-WX, -WY)
    vgrad(c, WY, 1420, (0, '#3b9bd6'), (0.5, '#7ccbe8'), (0.8, '#ffe7ba'), (1, '#ffd394'))
    c.paint()
    r = random.Random(6)
    for i in range(12):
        x, y = WX + 160 + i * 400 + r.uniform(-90, 90), r.uniform(-560, 640)
        for dx, dy, q in ((-80, 8, 48), (-20, -16, 66), (55, 4, 54), (115, 16, 34)):
            blob(c, x + dx, y + dy, q * 1.25, q * 0.72)
            fill(c, '#ffffff', 0.45)
    for base, amp, per, ph, top, bot in ((1290, 110, 1500, 0.4, '#a9c7a0', '#9dbf86'), (1390, 60, 1000, 2.0, '#c3cf7d', '#b9c76c')):
        c.move_to(WX, WY + WH)
        for i in range(WW // 20 + 2):
            x = WX + i * 20
            c.line_to(x, base - amp * (0.5 + 0.5 * math.sin(2 * math.pi * x / per + ph)) - 12 * math.sin(x / 170))
        c.line_to(WX + WW, WY + WH)
        c.close_path()
        vgrad(c, base - amp - 20, base + 200, (0, top), (1, bot))
        c.fill()
    for i in range(9):                                              # far trees
        x, q = WX + 260 + i * 520 + r.uniform(-120, 120), r.uniform(0.7, 1.1)
        stroke(c, [(x, 1420), (x + 4, 1420 - 80 * q)], 9 * q, '#86784f')
        for dx in (-46, 0, 46):
            blob(c, x + dx * q, 1420 - 92 * q - (10 if dx == 0 else 0), 48 * q, 19 * q)
            fill(c, '#7fae72')
    c.rectangle(WX, 1452, WW, WY + WH - 1452)
    vgrad(c, 1452, 2200, (0, '#d6cf6d'), (0.3, '#c2c257'), (1, '#8fa03c'))
    c.fill()
    for i in range(420):                                            # grass
        y = 1480 + 1100 * r.random() ** 1.6
        x, q = r.uniform(WX, WX + WW), 0.7 + (y - 1480) / 700
        for d in (-10, 0, 10):
            stroke(c, [(x + d * 0.4 * q, y), (x + d * q, y - 26 * q)], 4.5 * q, r.choice(['#a9b548', '#e2da80', '#94a53d']), 0.75)
    s.flush()
    return buf[:, :, :3].copy()


WORLD = None


def savanna(img, cam):
    global WORLD
    if WORLD is None:
        WORLD = make_world()
    z = cam.z
    M = np.float32([[z, 0, cam.sx + (WX - cam.x) * z], [0, z, cam.sy + (WY - cam.y) * z]])
    cv2.warpAffine(WORLD, M, (W, H), dst=img, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def sun(img, cam, k=0.0):
    q = Clay(cam)
    q.add(lambda c: (blob(c, 90, 520, 84, 84), fill(c, '#ffd34d' if k < 0.5 else '#fff0c4')), 28, 0.7)
    q.onto(img, 0)


def pool(img, cam, t):
    with Flat(img, cam) as c:
        blob(c, POOL, GY + 66, 360, 62)
        fill(c, '#8a7f3e', 0.8)
        blob(c, POOL, GY + 70, 345, 54)
        fill(c, '#49b4ea')
        blob(c, POOL - 40, GY + 58, 240, 28)
        fill(c, '#9fdcf6', 0.6)
        for i in range(3):
            q = (t * 0.6 + i / 3) % 1
            blob(c, POOL - 50, GY + 62, 40 + 150 * q, 8 + 24 * q)
            c.set_source_rgba(1, 1, 1, 0.6 * (1 - q))
            c.set_line_width(5)
            c.stroke()


def ladder(cl, x, y, ang, n=9, up=1.0):
    def pl(f):
        return lambda c: (c.translate(x, y), c.rotate(ang), c.scale(up, up), f(c))
    top = -n * 78 - 30
    cl.add(pl(lambda c: [stroke(c, [(-62, -i * 78 - 60), (62, -i * 78 - 60)], 17, '#ffcf6b') for i in range(n)]), 6)
    cl.add(pl(lambda c: [stroke(c, [(s * 66, 0), (s * 66, top)], 24, '#ff8a3c') for s in (-1, 1)]), 8)


def bust(img, u, t, n):
    """A child in a round picture: seven little bones in a neck, too."""
    if u < 0.02:
        return
    R, x, y = 235 * pop(u), 770, 1330
    with Flat(img) as c:
        blob(c, x, y, R + 20, R + 20)
        fill(c, '#ffd23f')
        blob(c, x, y, R + 6, R + 6)
        fill(c, '#1b1036')
        blob(c, x, y, R, R)
        fill(c, '#5a4a9c')
    if u < 0.9:
        return
    layer = np.zeros((H, W, 3), np.uint8)
    layer[:] = (156, 74, 90)
    k = Clay(Cam(0, 0, 1, 0, 0))
    kid(k, x=x, y=y + 640, s=1.95, t=t, c_skin=1, c_hair=1, c_cloth=1, smile=0.9, tilt=0.15 * math.sin(t * 2))
    k.onto(layer, 0.3)
    k = Clay(Cam(0, 0, 1, 0, 0))
    ny = y + 640 - 1.95 * 262
    k.add(lambda c: (rrect(c, x - 30, ny - 88, 60, 122, 28), fill(c, '#4a3350')), 5, 0.4)
    for i in range(7):
        q = clamp(n - i)
        if q > 0.02:
            k.add(lambda c, i=i, q=q: (blob(c, x, ny + 22 - i * 16, 19 * q, 7.4 * q), fill(c, '#fffaf0')), 3)
    k.onto(layer, 0)
    m = np.zeros((H, W), np.uint8)
    cv2.circle(m, (x, y), int(R), 255, -1, cv2.LINE_AA)
    m3 = cv2.merge([m] * 3)
    img[:] = cv2.add(cv2.multiply(img, 255 - m3, scale=1 / 255), cv2.multiply(layer, m3, scale=1 / 255))


def hit(t, a, d=0.5):
    return math.sin(clamp((t - a) / d) * math.pi) if t > a else 0.0


def after(t, a, d):
    return pop((t - a) / d) if t > a else 0.0


def built(t):
    f3, f3b, r2 = A('f3'), A('f3', 1), A('r2')
    n = f3b + (E_('f3', 1) - f3b) * 0.15
    return dict(legs=after(t, f3 + 0.8, 0.8), c_leg=ramp(t, f3 + 0.6, 0.7), neck=keys(t, [(n, 0.0), (n + 0.45, 0.36), (n + 0.75, 0.33), (n + 1.15, 0.68), (n + 1.4, 0.65), (n + 2.0, 1.03), (n + 2.3, 1.0)]), c_neck=ramp(t, n, 1.2),
                purple=ramp(t, A('t3') - 0.05, 0.45), c_head=ramp(t, A('t2') + 0.2, 0.7), c_body=ramp(t, r2 - 0.1, 0.7), spots=after(t, r2 + 0.35, 0.7))


def thump(t):
    """How hard his heart is beating: two beats for each "boom, boom", then a steady one."""
    v = 0.0
    for i in (1, 2):
        a, e = A('b3', i), E_('b3', i)
        for k in (0.12, 0.6):
            v = max(v, hit(t, a + (e - a) * k, 0.3))
    if t > E_('b3', 2):
        v = max(v, 0.6 * max(0, math.sin(t * 7.5)) ** 2)
    return v


def frame(t):
    img = np.empty((H, W, 3), np.uint8)
    g = dict(t=t, x=X0, y=GY, s=1.0, **built(t))
    cam = Cam(560, 1010, 0.82)
    top, dusk, rayu, eaten, tree, water, behind = [], 0.0, 0.0, 0.0, True, False, []
    if t < B['intro']['start']:                                      # ---- cold open and cliffhanger
        c1, c1b, c2, c3 = A('c1'), A('c1', 1), A('c2'), A('cliffhanger')
        g.update(x=560, s=1.25)
        hop = 0.0
        for a, d, h in ((c1 - 0.35, 0.75, 250), (c1 + 0.75, 0.75, 290), (c1b - 0.9, 0.85, 330)):
            hop = max(hop, h * hit(t, a, d))
        for a in (c2 + 1.1, c2 + 1.8):
            hop = max(hop, 150 * hit(t, a, 0.6))
        plop = hit(t, c1b, 0.45)
        cx, cy, z = keys(t, [(0, (600, 1080, 0.86)), (c2 - 0.1, (600, 1080, 0.86)), (c2 + 0.8, (680, 960, 0.84)), (A('c2', 1) - 0.2, (680, 960, 0.84)), (A('c2', 1) + 0.6, (620, 1090, 0.92)),
                             (c3 - 0.3, (620, 1090, 0.92)), (c3 + 1.3, (600, 1290, 1.45))])
        cam = Cam(cx, cy, z, 540, 1010)
        sad = ramp(t, c1b - 0.1, 0.3)
        rum = ramp(t, c3 + 1.5, 0.4)
        g.update(hop=-hop, squash=1.2 * plop + 0.15 * rum * math.sin(t * 22), worry=max(0.3, sad), smile=lerp(0.5, -0.7, sad), open=0.7 * clamp(hop / 200) + 0.5 * plop, look=(0.6, -0.9) if t < c3 - 0.2 else (0, -0.1),
                 ang=-0.08 * clamp(hop / 300))
    elif t < S('f1'):                                                # ---- title
        u = t - A('t1')
        g.update(x=490, s=1.7)
        tree = False
        cam = Cam(540, 1230, lerp(0.92, 1.0, ramp(t, S('t1') + 0.3, S('f1') - S('t1') - 0.3)), 540, 1090)
        g.update(squash=0.8 * math.sin(max(0, u) * 9) * math.exp(-max(0, u) * 3), smile=0.9, look=(0.1, 0), hop=-50 * hit(t, A('t1') + 0.9, 0.5))
        if u > -0.15:
            top.append(lambda: big_words(img, SC.TITLE, u + 0.15, 345, [70, 128], ['#ffffff', '#ffd23f']))
    elif t < S('f3'):                                                # ---- too high; a ladder
        q, f2, f2b = A('f1', 1), A('f2'), A('f2', 1)
        g.update(s=1.15)
        cx, cy, z = keys(t, [(S('f1'), (620, 1030, 0.84)), (f2 - 0.2, (620, 1030, 0.84)), (f2 + 0.8, (600, 1010, 0.86)), (S('f3'), (600, 1010, 0.84))])
        cam = Cam(cx, cy, z, 540, 1010)
        climb = ramp(t, f2 + 0.25, 0.7)
        fall = ramp(t, S('f3') - 0.55, 0.45)
        wob = ramp(t, f2b - 0.3, 0.4) * (1 - fall)
        an = 0.05 + 0.085 * wob * math.sin(t * 7)
        lx, ly = 600, GY + 6
        n = 330 * climb * (1 - fall)
        lu = after(t, f2 - 0.15, 0.4) * (1 - ramp(t, S('f3') - 0.3, 0.3))
        if lu > 0.02:
            behind.append(lambda: ladder_on(img, cam, lx, ly, an, lu))
        g.update(x=lerp(X0, lx + math.sin(an) * n - 20, climb * (1 - fall)), y=GY - math.cos(an) * n, ang=an * 1.3 * climb * (1 - fall), worry=wob, smile=lerp(lerp(-0.2, 0.9, ramp(t, f2, 0.3)), -0.7, wob), open=0.6 * wob * (0.6 + 0.4 * math.sin(t * 8)),
                 look=(0.5, -0.9) if t < q - 0.2 else (0, 0) if t < f2 - 0.1 else (0.2, 0.9 * wob - 0.4))
        top.append(lambda: qmark(img, cam, X0 + 20, 1130, t - q))
    elif t < S('b1'):                                                # ---- long legs, long neck, seven bones
        f3, f3b, f4, f4b, f4c, f5 = A('f3'), A('f3', 1), A('f4'), A('f4', 1), A('f4', 2), A('f5')
        cx, cy, z = keys(t, [(S('f3'), (600, 1010, 0.84)), (f4 + 0.1, (600, 1010, 0.84)), (f4 + 1.0, (X0 + 190, 900, 1.12)), (f5 - 0.5, (X0 + 190, 900, 1.12)), (f5 + 0.5, (600, 1000, 0.84))])
        cam = Cam(cx, cy, z, 540, 1010)
        dn = (E_('f4', 1) - f4b) * 0.75
        bones = 7 * clamp((t - f4b - 0.1) / dn) * (1 - ramp(t, f5 - 0.45, 0.35))
        st = max(hit(t, f5 + 0.9, 0.9), hit(t, E_('f5') + 0.35, 1.1))
        if t > f5:
            g['neck'] = 1 - 0.24 * ramp(t, f5 + 0.2, 0.6) * (1 - ramp(t, f5 + 1.0, 0.4)) + 0.05 * st
        g.update(bones=bones, smile=0.9, open=0.5 * max(hit(t, f3b + 0.2, 1.6), 0.6 * st), look=(0.5, -0.4) if t < f4 else (-0.2, 0.5) if t < f5 else (0, 0), blink=0.0)
        if t > f4c - 0.3:
            u = ramp(t, f4c - 0.2, 0.35) * (1 - ramp(t, f5 - 0.35, 0.3))
            top.append(lambda: bust(img, u, t, 7 * clamp((t - f4c - 0.15) / 0.8)))
        top.append(lambda: chip(img, '7 bones', 330, 1420, after(t, f4b + dn, 0.35) * (1 - ramp(t, f5 - 0.45, 0.25))))
        for j, lx in enumerate((-70, 80)):
            top.append(lambda lx=lx, j=j: burst(img, cam, X0 + lx, GY - 120, (t - f3 - 0.95) / 0.7, 10, 160, j))
        top.append(lambda: burst(img, cam, *head_at(g), (t - f3b - 2.4) / 0.7, 12, 190, 7))
    elif t < S('t1b'):                                               # ---- dizzy, then a big heart
        b1, b1b, b2, b3, b4 = A('b1'), A('b1', 1), A('b2'), A('b3'), A('b4')
        cx, cy, z = keys(t, [(S('b1'), (600, 1000, 0.84)), (b1 + 0.8, (X0 + 170, 760, 1.05)), (b1b + 0.9, (X0 + 170, 860, 0.98)), (b3 - 0.1, (X0 + 170, 860, 0.98)), (b3 + 0.7, (X0 + 90, 1060, 1.35)),
                             (b4 - 0.1, (X0 + 90, 1060, 1.35)), (b4 + 1.4, (X0 + 170, 860, 1.0)), (S('t1b'), (X0 + 190, 880, 0.95))])
        cam = Cam(cx, cy, z, 540, 1010)
        arrive = b4 + (E_('b4') - b4) * 0.85
        dz = ramp(t, b1 - 0.1, 0.4) * (1 - ramp(t, arrive, 0.35))
        ht = after(t, b3 + 0.6, 0.6)
        blood = 0.38 * ramp(t, b1b + 0.5, 0.8) if t < b4 else lerp(0.38, 1.0, ramp(t, b4 + 0.1, arrive - b4 - 0.1))
        g.update(dizzy=dz, worry=0.8 * dz, smile=lerp(0.9, -0.5, dz), open=0.4 * hit(t, arrive + 0.2, 0.9), heart=ht * (1 - ramp(t, S('t1b') - 0.4, 0.35)), beat=thump(t), blood=blood * (1 - ramp(t, S('t1b') - 0.4, 0.35)), look=(0, 0))
        if dz > 0.05:
            def dizzy_stars():
                x, y = head_at(g)
                with Flat(img, cam) as c:
                    for i in range(5):
                        an = t * 3.4 + i * 2 * math.pi / 5
                        star(c, x - 30 + 105 * math.cos(an), y - 92 + 26 * math.sin(an), 20 + 5 * math.sin(an), ('#ffd23f', '#ffffff', '#ff9ab0')[i % 3], dz, an)
            top.append(dizzy_stars)
        top.append(lambda: qmark(img, cam, X0 - 120, 850, t - b2))
        top.append(lambda: burst(img, cam, X0 + 40, GY - 370, (t - b3 - 0.75) / 0.7, 12, 190, 5, ('#ff5d73', '#ffffff', '#ffd23f')))
        for i in (1, 2):
            a, e = A('b3', i), E_('b3', i)
            for kk in (0.12, 0.6):
                v = (t - a - (e - a) * kk) / 0.55
                if 0 < v < 1:
                    def ring(v=v):
                        with Flat(img, cam) as c:
                            blob(c, X0 + 40, GY - 378, 70 + 190 * v, 70 + 190 * v)
                            c.set_source_rgba(1, 0.35, 0.45, 0.75 * (1 - v))
                            c.set_line_width(12)
                            c.stroke()
                    top.append(ring)
        top.append(lambda: burst(img, cam, *head_at(g), (t - arrive - 0.1) / 0.7, 12, 180, 8))
    elif t < S('d1'):                                                # ---- thorns, and a purple tongue
        a1, a1b, t2, t2b, t3, t3b = A('t1b'), A('t1b', 1), A('t2'), A('t2', 1), A('t3'), A('t3', 1)
        gx = lerp(X0, X0 + 64, ramp(t, a1, 0.9))
        hx, hy = 690, 750
        cx, cy, z = keys(t, [(S('t1b'), (X0 + 190, 880, 0.95)), (a1b - 0.4, (650, 830, 1.05)), (a1b + 0.5, (hx + 30, hy + 60, 1.5)), (t2 + 0.2, (hx + 30, hy + 60, 1.5)), (t2 + 1.2, (hx + 50, hy + 50, 1.75)),
                             (t3b - 0.1, (hx + 50, hy + 50, 1.75)), (S('d1'), (hx + 30, hy + 40, 1.6))])
        cam = Cam(cx, cy, z, 540, 1010)
        ow = hit(t, a1b - 0.1, 0.5)
        sad = ramp(t, a1b, 0.2) * (1 - ramp(t, t2 + 0.4, 0.5))
        m = t3b + (E_('t3', 1) - t3b) * 0.55
        out = after(t, t2 + (E_('t2') - t2) * 0.55, 0.7)
        back = ramp(t, m + 0.35, 0.35)
        wrap = ramp(t, t3b + 0.1, m - t3b - 0.1)
        eaten = ramp(t, m + 0.35, 0.3)
        g.update(x=gx, dist=gx, gait=hit(t, a1, 0.9), hop=0, ang=-0.02 * ow, worry=sad, smile=lerp(0.9, -0.8, sad), open=max(0.8 * ow, 0.5 * clamp(out) * (1 - back)), tongue=out * (1 - back), wrap=wrap, look=(0.8, -0.2) if t < t2b or t > t3b else (0, 0.1),
                 lean=-1.32 - 0.05 * ow + 0.03 * hit(t, a1b - 0.5, 0.8), chew=ramp(t, m + 0.7, 0.1) * (1 - ramp(t, S('d1') - 0.35, 0.3)), blink=0.9 * ow if ow > 0.2 else 0)
        top.append(lambda: burst(img, cam, hx + 60, hy - 20, (t - a1b + 0.05) / 0.5, 9, 140, 2, ('#ff5d73', '#ffffff', '#ffd23f')))
        top.append(lambda: qmark(img, cam, hx - 130, hy + 270, t - E_('t2', 1) + 0.25))
        top.append(lambda: burst(img, cam, hx + 130, hy + 40, (t - t3 - 0.1) / 0.7, 12, 190, 4, ('#b98cff', '#ffffff', '#ffd23f')))
        top.append(lambda: burst(img, cam, hx + 160, hy - 60, (t - m - 0.35) / 0.6, 10, 150, 9, ('#62c26f', '#bff0b0', '#ffffff')))
    elif t < S('r1'):                                                # ---- the splits, and a drink
        d1, d1b = A('d1'), A('d1', 1)
        w = [A('w1', i) for i in range(3)]
        tree, water = False, True
        x = POOL - 610
        sp = after(t, d1b + 0.45, 0.6) * (1 - ramp(t, w[2] + 0.75, 0.6))
        dn = ramp(t, d1b + 0.7, 0.8) * (1 - ramp(t, w[2] + 0.7, 0.7))
        try1 = hit(t, d1 + 1.0, 1.9)
        cx, cy, z = keys(t, [(S('d1'), (x + 190, 1010, 0.86)), (d1b, (x + 190, 1010, 0.86)), (d1b + 1.3, (x + 300, 1200, 1.08)), (w[2] + 0.4, (x + 330, 1230, 1.12)), (S('r1'), (x + 190, 1010, 0.88))])
        cam = Cam(cx, cy, z, 540, 1040)
        lap = max(hit(t, a - 0.05, 0.45) for a in w) if t < w[2] + 0.6 else 0
        g.update(x=x, split=sp, lean=lerp(-1.32 + 0.75 * try1, 0.74, dn), smile=lerp(0.8, -0.3, try1), worry=0.6 * try1, look=(0.4, 0.8) if t < d1b else (0.2, 0.3) if t < w[2] + 0.5 else (0, 0), tongue=clamp(dn * 1.2 - 0.2) * (0.35 + 0.65 * lap) * 0.8,
                 open=0.45 * dn * lap + 0.5 * hit(t, w[2] + 1.3, 1.0), squash=0.4 * hit(t, d1b + 0.9, 0.35), blink=clamp(0.95 * hit(t, w[2] + 1.0, 1.0)))
        for i, a in enumerate(w):
            top.append(lambda i=i, a=a: burst(img, cam, POOL - 130, GY + 40, (t - a - 0.05) / 0.6, 10, 130, 30 + i, ('#9fdcf6', '#ffffff', '#49b4ea')))
    elif t < S('h1'):                                                # ---- everything he has now
        r = [A('r1', i) for i in range(4)]
        r2 = A('r2')
        cam = Cam(560, 1000, lerp(0.86, 0.92, ramp(t, S('r1'), 6)), 540, 1050)
        g.update(x=460, smile=0.9, squash=0.5 * hit(t, r[0]) + (0.9 * math.sin((t - r2) * 9) * math.exp(-(t - r2) * 2.4) if t > r2 else 0), heart=after(t, r[2] - 0.05, 0.4) * (1 - ramp(t, r[3] - 0.1, 0.25)),
                 beat=max(hit(t, r[2] + 0.3, 0.3), hit(t, r[2] + 0.75, 0.3)), tongue=after(t, r[3] + 0.4, 0.4) * (1 - ramp(t, r2 - 0.35, 0.25)), wrap=0.5 + 0.5 * math.sin(t * 7), open=0.6 * ramp(t, r2, 0.2) * (1 - ramp(t, r2 + 2.4, 0.4)), look=(0, 0),
                 hop=-60 * abs(math.sin((t - r2 - 0.5) * 6)) * (1 - ramp(t, r2 + 1.8, 0.4)) if t > r2 + 0.5 else 0)
        g['neck'] = 1 - 0.1 * hit(t, r[1], 0.35) + 0.07 * hit(t, r[1] + 0.3, 0.8)
        tree = False
        rayu = ramp(t, r2 - 0.1, 0.5) * (1 - ramp(t, S('h1') - 0.4, 0.4))
        for j, lx in enumerate((-70, 80)):
            top.append(lambda lx=lx, j=j: burst(img, cam, 460 + lx, GY - 120, (t - r[0] - 0.1) / 0.6, 9, 140, j))
        top.append(lambda: burst(img, cam, 560, GY - 620, (t - r[1] - 0.25) / 0.6, 10, 190, 12))
        top.append(lambda: burst(img, cam, 500, GY - 378, (t - r[2] - 0.1) / 0.6, 10, 170, 13, ('#ff5d73', '#ffffff', '#ffd23f')))
        top.append(lambda: burst(img, cam, 760, GY - 760, (t - r[3] - 0.4) / 0.6, 10, 140, 14, ('#b98cff', '#ffffff', '#ffd23f')))
        top.append(lambda: kit.confetti(img, t - r2, ramp(t, S('h1') - 0.3, 0.5)))
    else:                                                            # ---- heart to heart, at dusk, with a little one
        h1, h2, h2b, h2c = A('h1'), A('h2'), A('h2', 1), A('h2', 2)
        cx, cy, z = keys(t, [(S('h1'), (560, 1000, 0.92)), (h1 + 3.5, (600, 1010, 0.8)), (h2 + 0.4, (600, 1010, 0.8)), (h2b + 1.2, (620, 1110, 1.0)), (TOTAL - 1.8, (620, 1130, 1.06))])
        cam = Cam(cx, cy, z, 540, 1030)
        dusk = ramp(t, h1 - 0.2, 2.2)
        down = ramp(t, h2b - 0.2, 1.4)
        g.update(x=340, smile=0.95, look=(0.2, 0.1) if t < h2 else (0.5, 0.6), lean=lerp(-1.32, -0.12, down), blink=clamp(hit(t, h1 + 2.2, 0.35) + hit(t, h2c + 1.0, 0.5) + hit(t, TOTAL - 2.7, 0.5)), wig=0.2)
        tree = False
        come = ramp(t, h2 - 0.6, 1.6)
        bx = lerp(1750, 1075, come)
        stretch = hit(t, h2c + 0.3, 1.6)
        baby = dict(t=t + 1, x=bx, y=GY + 34, s=0.62, face=-1, dist=-bx, gait=math.sin(math.pi * come) if 0 < come < 1 else 0, stride=150.0, legs=0.75, neck=0.62 + 0.12 * stretch, c_leg=1, c_neck=1, c_head=1, c_body=1, spots=1, smile=0.95,
                    look=(0.3, -0.7), lean=-1.32 + 0.05 * math.sin(t * 2), blink=hit(t, h2 + 2.0, 0.35), open=0.3 * stretch)

    savanna(img, cam)
    sun(img, cam)
    kit.rays(img, 540, 900, t, rayu, '#fff3b0')
    if water:
        pool(img, cam, t)
    if tree:
        k = Clay(cam)
        acacia(k, TX, GY, t, eaten, near=S('t1b') - 0.01 < t < S('d1'))
        k.onto(img, 0.3)
    for f in behind:
        f()
    if t >= S('h1'):
        k = Clay(cam)
        giraffe(k, **baby)
        k.onto(img, 0.3)
    k = Clay(cam)
    giraffe(k, **g)
    k.onto(img, 0.3)
    if dusk:
        night(img, 0.6 * dusk, [(*cam.pt(620, GY - 420), 520 * cam.z)])
        sun(img, cam, dusk)
        with Flat(img) as c:
            q = random.Random(9)
            for i in range(60):
                a = 0.5 + 0.5 * math.sin(t * q.uniform(0.8, 2.4) + i)
                star(c, q.uniform(20, W - 20), q.uniform(20, 860), q.uniform(4, 11), '#fff6df', (0.35 + 0.6 * a) * dusk, i)
    for f in top:
        f()
    kit.iris(img, t, S('d1'))
    kit.iris(img, t, S('r1'))
    return img


def ladder_on(img, cam, x, y, an, u):
    k = Clay(cam)
    ladder(k, x, y, an, up=u)
    k.onto(img, 0.3)


# ------------------------------------------------------------------ sound
def cues():
    return (('twist', 0.1, S('intro') - 0.1), ('playful', S('t1') + 0.3, A('f2', 1)), ('discovery', A('f3', 1) - 0.2, S('b1')),
            ('reveal', S('t1b') + 0.2, A('t3', 1) + 1.0), ('triumph', A('r2'), S('h1')), ('wise', S('h1') + 0.1, TOTAL))      # each once, then silence


def fx():
    f3b = A('f3', 1) + (E_('f3', 1) - A('f3', 1)) * 0.15
    out = [(A('c1') - 0.35, 'boing'), (A('c1') + 0.75, 'boing'), (A('c1', 1) + 0.0, 'thud'), (E_('cliffhanger', 1) + 0.1, 'gulp'), (A('t1') - 0.1, 'pop'),
           (A('f2') - 0.1, 'pop'), (A('f2') + 0.35, 'tiptoe'), (E_('f2', 2) + 0.35, 'slide_down'), (A('f3') + 0.8, 'boing'), (f3b, 'slide_up'), (f3b + 1.9, 'ding'),
           (A('b1') + 0.1, 'slide_down'), (A('b3') + 0.65, 'pop'), (E_('b4') - 0.1, 'sparkle'), (A('t1b', 1) - 0.15, 'boing'), (A('t2') + (E_('t2') - A('t2')) * 0.55, 'pop'), (A('t3') + 0.1, 'sparkle'),
           (E_('t3', 1) + 0.05, 'gulp'), (A('d1', 1) + 0.6, 'boing'), (A('r1', 1) + 0.3, 'pop'), (A('r1', 3) + 0.4, 'pop'), (A('r2') + 0.1, 'sparkle')]
    for i in (1, 2):
        a, e = A('b3', i), E_('b3', i)
        out += [(a + (e - a) * k + 0.05, 'thud') for k in (0.12, 0.6)]
    return out
