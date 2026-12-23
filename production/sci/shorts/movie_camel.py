"""The camel: scenes and sound. Words are in script_camel.py, the character in camel_cast.py."""
import math
import random
import cairo
import cv2
import numpy as np
import kit
from kit import (A, E_, S, B, SC, TOTAL, W, H, Cam, Clay, Flat, blob, fill, stroke, lerp, clamp, pop, mix, ramp, keys,
                 big_words, star, burst, night, chip, qmark)
from cast_kit import vgrad, tuft
from camel_cast import camel, bush

GY = 1330                                  # the ground line
X0 = 400                                   # where she stands
XB = 2300                                  # where she stops at the bush
WX, WY, WW, WH = -900, -900, 4600, 3600


def make_world():
    buf = np.zeros((WH, WW, 4), np.uint8)
    s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, WW, WH)
    c = cairo.Context(s)
    c.translate(-WX, -WY)
    vgrad(c, WY, 1250, (0, '#2f86c9'), (0.45, '#4fb0e6'), (0.8, '#a9e0f2'), (1, '#ffeec2'))
    c.paint()
    r = random.Random(3)
    for i in range(12):                                             # soft clouds
        x, y = WX + 200 + i * 390 + r.uniform(-90, 90), r.uniform(-500, 560)
        for dx, dy, q in ((-80, 8, 48), (-20, -16, 66), (55, 4, 54), (115, 16, 34)):
            blob(c, x + dx, y + dy, q * 1.25, q * 0.72)
            fill(c, '#ffffff', 0.42)
    for base, amp, per, ph, top, bot in ((1090, 70, 1300, 0.4, '#f7cf8e', '#f0bd74'), (1180, 60, 900, 2.0, '#f3c079', '#e9ab5e')):
        c.move_to(WX, WY + WH)                                      # far dunes
        for i in range(WW // 20 + 2):
            x = WX + i * 20
            c.line_to(x, base - amp * (0.5 + 0.5 * math.sin(2 * math.pi * x / per + ph)) - 18 * math.sin(x / 170))
        c.line_to(WX + WW, WY + WH)
        c.close_path()
        vgrad(c, base - amp - 20, base + 220, (0, top), (1, bot))
        c.fill()
    c.rectangle(WX, 1262, WW, WY + WH - 1262)
    vgrad(c, 1262, 1900, (0, '#f2bd72'), (0.25, '#eeb064'), (1, '#d98f45'))
    c.fill()
    for i in range(170):                                            # ripples
        y = r.uniform(1290, 2600)
        x, w = r.uniform(WX, WX + WW), r.uniform(60, 170) * (0.6 + (y - 1290) / 900)
        stroke(c, [(x, y), (x + w * 0.3, y - 9), (x + w * 0.6, y + 8), (x + w, y - 2)], 6, '#c77f38', 0.28, curve=True)
    s.flush()
    return buf[:, :, :3].copy()


WORLD = None


def desert(img, cam):
    global WORLD
    if WORLD is None:
        WORLD = make_world()
    z = cam.z
    M = np.float32([[z, 0, cam.sx + (WX - cam.x) * z], [0, z, cam.sy + (WY - cam.y) * z]])
    cv2.warpAffine(WORLD, M, (W, H), dst=img, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    k = Clay(cam)                                                   # the sun
    k.add(lambda c: (blob(c, 120, 330, 92, 92), fill(c, '#ffd34d')), 30)
    k.onto(img, 0)
    for x, y, q in ((-260, 1420, 0.5), (1290, 1450, 0.62), (1760, 1236, 0.4), (3050, 1420, 0.6)):     # a few stones
        k = Clay(cam)
        k.add(lambda c: (blob(c, x, y, 120 * q, 70 * q), blob(c, x + 100 * q, y + 24 * q, 66 * q, 44 * q), fill(c, '#c9a27a')), 14)
        k.onto(img, 0.3)


def far_bush(img, cam, t, u=1.0):
    k = Clay(cam)
    k.add(lambda c: tuft(c, 930, 1120, 44 * u, '#3fa35a', '#5cc474'), 6)
    k.onto(img, 0.2)


def pit(img, cam, x, sink, t):
    """The sand she is sinking into: it is drawn in front of her legs."""
    k = Clay(cam)
    q = sink / 150

    def d(c):
        c.move_to(x - 800, GY + 1500)
        c.line_to(x - 800, GY + 40)
        c.curve_to(x - 420, GY + 30, x - 330, GY - 26 * q, x - 230, GY - 16 * q + 6)
        c.curve_to(x - 120, GY + 26, x + 130, GY + 26, x + 230, GY - 16 * q + 6)
        c.curve_to(x + 330, GY - 26 * q, x + 470, GY + 30, x + 900, GY + 40)
        c.line_to(x + 900, GY + 1500)
        c.close_path()
        vgrad(c, GY - 20, GY + 1500, (0, '#f0b468'), (0.3, '#eaa957'), (1, '#d98f45'))
        c.fill()
    k.add(d, 22, 0.35)
    k.onto(img, 0)


def storm(img, t, u):
    """Sand flying from right to left."""
    if u < 0.02:
        return
    tint = np.full_like(img, (92, 158, 226))
    cv2.addWeighted(img, 1 - 0.42 * u, tint, 0.42 * u, 0, dst=img)
    r = random.Random(12)
    with Flat(img) as c:
        for i in range(150):
            sp, y0, L = r.uniform(1100, 2300), r.uniform(-50, H + 50), r.uniform(26, 130)
            x = (r.uniform(0, W + 400) - sp * t) % (W + 400) - 200
            y = y0 + 40 * math.sin(t * 3 + i)
            stroke(c, [(x, y), (x + L, y - L * 0.12)], r.uniform(3, 8), r.choice(['#ffe3ad', '#f6c47c', '#d99c4c']), 0.7 * u)
        for i in range(5):
            y = 260 + i * 330 + 50 * math.sin(t * 1.3 + i)
            x = (1500 - (t * 900 + i * 420) % 2300)
            stroke(c, [(x, y), (x + 210, y - 70), (x + 420, y + 60), (x + 640, y - 10)], 12, '#fff3d6', 0.45 * u, curve=True)


def hit(t, a, d=0.5):
    return math.sin(clamp((t - a) / d) * math.pi) if t > a else 0.0


def after(t, a, d):
    return pop((t - a) / d) if t > a else 0.0


def built(t):
    """What she already has."""
    f3, n3, n4, b2, m2, r2 = A('f3'), A('n3'), A('n4'), A('b2'), A('m2'), A('r2')
    return dict(feet=after(t, f3 + 0.35, 0.6), c_leg=ramp(t, f3 + 0.3, 0.6), lash=after(t, n4 + 0.25, 0.8), c_head=ramp(t, n3 + 0.2, 0.7),
                hump=after(t, b2 + 0.7, 0.8), tough=after(t, m2 + 0.5, 0.6), c_body=ramp(t, r2 - 0.1, 0.7))


def frame(t):
    img = np.empty((H, W, 3), np.uint8)
    g = dict(t=t, x=X0, y=GY, **built(t))
    cam = Cam(540, 960, 1.0)
    top, sink, wind, dusk, left, rayu, far = [], 0.0, 0.0, 0.0, 1.0, 0.0, 0.0

    if t < B['intro']['start']:                                      # ---- cold open and cliffhanger
        c1, c1b, c2, c3 = A('c1'), A('c1', 1), A('c2'), A('cliffhanger')
        sink = keys(t, [(0, 20), (c1 - 0.4, 40), (c1 + 1.6, 120), (c1b - 0.1, 120), (c1b + 0.7, 185), (c3, 190), (S('intro'), 235)])
        cx, cy, z = keys(t, [(0, (560, 1000, 0.9)), (c2 - 0.2, (560, 1000, 0.9)), (c2 + 1.4, (640, 1010, 0.98)), (c3 - 0.3, (640, 1010, 0.98)), (c3 + 1.4, (690, 1060, 1.32))])
        cam = Cam(cx, cy, z, 540, 1000)
        wob = math.sin(t * 10) * (0.35 + 0.65 * max(hit(t, c1 - 0.4, 2), hit(t, c1b - 0.1, 0.9)))
        far = 1.0
        lk = ramp(t, c2, 0.5)
        g.update(y=GY + sink, ang=0.025 * wob, worry=0.95, smile=-0.7, open=0.6 * max(hit(t, c1 - 0.2, 1.6), hit(t, c1b, 0.9)), look=(lerp(0.2, 0.9, lk), lerp(0.7, 0.0, lk)))
        if t > c3:
            g['look'] = (-0.1, 0.2)
    elif t < S('f1'):                                                # ---- title
        u = t - A('t1')
        cam = Cam(560, 1010, lerp(0.88, 0.96, ramp(t, S('t1') + 0.3, S('f1') - S('t1') - 0.3)), 540, 1050)
        g.update(squash=0.8 * math.sin(max(0, u) * 9) * math.exp(-max(0, u) * 3), smile=0.9, look=(0.2, -0.2), nod=0.3 * hit(t, A('t1') + 0.7, 0.7))
        if u > -0.15:
            top.append(lambda: big_words(img, SC.TITLE, u + 0.15, 345, [70, 128], ['#ffffff', '#ffd23f']))
    elif t < S('f3'):                                                # ---- stick feet, rain boots
        q, f2, f2b, f2c = A('f1', 1), A('f2'), A('f2', 1), A('f2', 2)
        cx, cy, z = keys(t, [(S('f1'), (560, 1010, 0.96)), (S('f1') + 1.2, (560, 1030, 1.05))])
        cam = Cam(cx, cy, z, 540, 1040)
        sink = 34 * ramp(t, S('f1') + 0.2, 1.4) * (1 - ramp(t, f2 - 0.3, 0.4))
        bt = after(t, f2 + 0.05, 0.5) * (1 - ramp(t, S('f3') - 0.35, 0.35))
        sand = ramp(t, f2b - 0.3, 1.0)
        bad = ramp(t, f2b - 0.2, 0.3)
        hop = -46 * abs(math.sin((t - f2 - 0.1) * 9)) if f2 + 0.1 < t < f2 + 0.8 else 0
        g.update(y=GY + sink, hop=hop, boots=bt, sand=sand, worry=max(0.6 * (1 - ramp(t, f2 - 0.2, 0.3)), bad), smile=lerp(lerp(-0.3, 0.9, ramp(t, f2, 0.3)), -0.7, bad), open=0.5 * bad * (1 - ramp(t, f2c + 1.4, 0.4)),
                 look=(0.1, 0.9) if t < q - 0.2 or t > f2 - 0.2 else (0, -0.6), ang=0.02 * math.sin(t * 11) * ramp(t, f2c - 0.1, 0.2) * (1 - ramp(t, f2c + 1.6, 0.4)))
        top.append(lambda: qmark(img, cam, 420, 760, t - q))
        if 0 < t - f2b + 0.35 < 1.6:                                # sand pours in
            def pour():
                r = random.Random(5)
                with Flat(img, cam) as c:
                    for i in range(110):
                        a = f2b - 0.35 + r.uniform(0, 1.0)
                        v = (t - a) / 0.5
                        x = X0 + 1.5 * r.choice([98, 62, -62, -98]) + r.uniform(-26, 26)
                        if 0 < v < 1:
                            blob(c, x + 60 * (1 - v), GY - 420 + 300 * v * v, r.uniform(4, 9), r.uniform(4, 8))
                            fill(c, r.choice(['#f1c27a', '#ffdc9c']), 0.95)
            top.append(pour)
    elif t < S('n1'):                                                # ---- big soft feet
        f3, f3b = A('f3'), A('f3', 1)
        foot = (X0 + 60, GY - 60)
        cx, cy, z = keys(t, [(S('f3'), (560, 1030, 1.05)), (f3b - 0.5, (560, 1030, 1.05)), (f3b + 0.5, (X0 - 10, GY - 80, 1.9)), (E_('f4', 1) + 0.3, (X0 - 10, GY - 80, 1.9)), (A('f4', 2) + 1.0, (560, 1020, 1.0))])
        cam = Cam(cx, cy, z, 540, lerp(1040, 1120, clamp((z - 1.05) / 0.85)))
        sp = [0.0] * 4
        for i in (0, 1):
            a, e = A('f4', i), E_('f4', i)
            m = a + (e - a) * 0.5
            v = 0.5 * ramp(t, a, 0.15) * (1 - ramp(t, e + 0.3, 0.3)) + 0.5 * ramp(t, m, 0.2) * (1 - ramp(t, e + 0.35, 0.3))
            for j in range(4):
                sp[j] = max(sp[j], v)
        for a in (A('f4', 2) + 0.8, E_('f4', 2) + 0.5):
            v = hit(t, a, 0.8)
            for j in range(4):
                sp[j] = max(sp[j], v)
        g.update(spread=tuple(sp), y=GY + 6 * sp[0], squash=0.35 * sp[0], smile=0.9, look=(0.1, 0.7) if t < A('f4', 2) else (0, 0.1), open=0.4 * hit(t, f3 + 0.4, 1.2))
        for j, lx in enumerate((98, -98)):
            top.append(lambda lx=lx, j=j: burst(img, cam, X0 + lx * 1.5, GY - 30, (t - f3 - 0.45) / 0.7, 10, 130, j))
        for i in (0, 1):
            top.append(lambda i=i: burst(img, cam, foot[0] + 90, foot[1] + 60, (t - (A('f4', i) + E_('f4', i)) / 2) / 0.6, 8, 150, 20 + i, ('#ffe3ad', '#ffffff', '#f6c47c')))
    elif t < S('b1'):                                                # ---- the sandstorm, nose and eyelashes
        n1, n1b, n2, n3, n4 = A('n1'), A('n1', 1), A('n2'), A('n3'), A('n4')
        fx, fy = X0 + 250 * 1.5, GY - 405 * 1.5
        cx, cy, z = keys(t, [(S('n1'), (560, 1020, 1.0)), (n1b - 0.4, (560, 1000, 0.98)), (n1b + 1.0, (fx - 20, fy + 40, 1.75)), (n3 - 0.2, (fx - 20, fy + 40, 1.75)),
                             (n3 + 0.7, (fx + 30, fy + 20, 2.05)), (n4 - 0.3, (fx + 30, fy + 20, 2.05)), (n4 + 0.5, (fx - 20, fy + 20, 1.95)), (S('b1') - 0.2, (fx - 60, fy + 60, 1.6))])
        cam = Cam(cx, cy, z, 540, lerp(1040, 1010, clamp((z - 1) / 0.7)))
        wind = lerp(0.25, 1, ramp(t, n1b - 0.5, 0.6)) * ramp(t, n1 - 0.1, 0.8) * (1 - 0.55 * ramp(t, n2 - 0.2, 0.6)) * (1 - ramp(t, S('b1') - 0.9, 0.9))
        shut = 0.0
        a = n3 + 0.9
        shut = ramp(t, a, 0.4)
        for i in (1, 2):
            a, e = A('n3', i), E_('n3', i)
            shut *= 1 - ramp(t, a - 0.1, 0.15) * (1 - ramp(t, a + (e - a) * 0.55, 0.15))
        dirt = ramp(t, n1b + 0.6, 0.6) * (1 - ramp(t, n3 + 0.4, 0.5))
        sq = ramp(t, n1b - 0.2, 0.3) * (1 - ramp(t, n4 + 0.6, 0.6))
        bl = 0.45 * sq + 0.55 * max(hit(t, E_('n4') + 0.1, 0.35), hit(t, A('n4', 1) + 0.9, 0.35), hit(t, A('n4', 1) + 1.5, 0.35)) * (1 if t > n4 else 0)
        sneeze = hit(t, n1b + 1.5, 0.35)
        done = ramp(t, n3 + 1.2, 0.4)
        g.update(shut=shut, dirt=dirt, blink=clamp(bl), worry=0.9 * ramp(t, n1b - 0.2, 0.3) * (1 - done), smile=lerp(lerp(0.6, -0.7, ramp(t, n1b - 0.2, 0.3)), 0.9, done), nod=0.5 * sneeze, look=(0.6, 0.1),
                 open=0.6 * sneeze, ang=-0.02 * wind + 0.008 * math.sin(t * 13) * wind)
        top.append(lambda: qmark(img, cam, fx - 60, fy + 230, t - n2))
        top.append(lambda: burst(img, cam, fx + 90, fy - 20, (t - n3 - 1.0) / 0.7, 10, 120, 3))
        for dx in (0, 60):
            top.append(lambda dx=dx: burst(img, cam, fx - 60 + dx, fy - 50, (t - n4 - 0.4) / 0.8, 8, 110, 5 + dx))
    elif t < S('m1'):                                                # ---- the long walk, and the hump
        b1, b1b, b2, b2b, b2c, b3 = A('b1'), A('b1', 1), A('b2'), A('b2', 1), A('b2', 2), A('b3')
        walk = lerp(0, 1, clamp((t - S('b1')) / (b1b - S('b1') + 0.2)))
        x = X0 + 620 * walk
        g.update(x=x, dist=x, gait=clamp((t - S('b1')) * 3) * (1 - ramp(t, b1b - 0.1, 0.3)))
        hy = GY - 330 * 1.5
        cx, cy, z = keys(t, [(S('b1'), (150, 1020, 0.98)), (b2 - 0.1, (150, 1020, 0.98)), (b2 + 0.8, (110, 960, 1.05)), (b2b - 0.2, (110, 960, 1.05)), (b2b + 0.7, (40, hy + 60, 1.6)),
                             (E_('b3') - 0.2, (40, hy + 60, 1.6)), (S('m1'), (130, 1000, 1.0))])
        cam = Cam(x + cx, cy, z, 540, 1020)
        rum = ramp(t, b1b + 0.7, 0.3) * (1 - ramp(t, b2 - 0.1, 0.3))
        tired = ramp(t, b1 + 0.4, 0.8) * (1 - ramp(t, b2 + 0.4, 0.4))
        g.update(worry=0.8 * tired, smile=lerp(0.9, -0.5, tired), nod=0.55 * tired, blink=0.3 * tired, look=(lerp(-0.2, 0.3, tired), 0.5 * tired) if t < b2b else (-0.8, 0.1),
                 squash=0.12 * math.sin(t * 22) * rum, inside=after(t, b2b + 0.15, 0.4) * (1 - ramp(t, E_('b3') + 0.1, 0.3)), water=ramp(t, b2b + 0.4, 0.6) * (1 - ramp(t, b2c - 0.05, 0.4)),
                 fat=ramp(t, b3, 0.9), lunch=after(t, b3 + (E_('b3') - b3) * 0.55, 0.45) * (1 - ramp(t, S('m1') - 0.5, 0.4)))
        if rum > 0.02:
            def rumble():
                with Flat(img, cam) as c:
                    for i in range(3):
                        q = (t * 1.6 + i / 3) % 1
                        y0 = GY - 345 + 90 + 40 * q
                        stroke(c, [(x - 60 - 50 * q, y0 + 60 * q), (x - 20, y0 + 20 + 60 * q), (x + 20, y0 - 10 + 60 * q), (x + 60 + 50 * q, y0 + 12 + 60 * q)], 9, '#ffffff', 0.8 * rum * (1 - q), curve=True)
            top.append(rumble)
        top.append(lambda: burst(img, cam, x - 10, hy + 60, (t - b2 - 0.85) / 0.8, 14, 230, 6))
        top.append(lambda: burst(img, cam, x - 10, hy + 20, (t - b3 - (E_('b3') - b3) * 0.6) / 0.7, 10, 170, 7))
        top.append(lambda: chip(img, 'water: 0', 540, 1390, after(t, b2c + 0.1, 0.4) * (1 - ramp(t, b3 + 0.7, 0.25))))
    elif t < S('r1'):                                                # ---- the thorny bush
        m1, m1b, m2, m2b = A('m1'), A('m1', 1), A('m2'), A('m2', 1)
        x = lerp(XB - 330, XB, ramp(t, S('m1') - 0.2, m1 - S('m1') + 1.5))
        g.update(x=x, dist=x, gait=1 - ramp(t, m1 + 1.0, 0.3) if t < m1 + 1.3 else 0)
        px, py = XB + 250 * 1.5, GY - 380 * 1.5
        cx, cy, z = keys(t, [(S('m1'), (XB + 100, 1000, 0.92)), (m1b - 0.4, (XB + 210, 990, 0.95)), (m1b + 0.6, (px + 40, py + 160, 1.35)), (m2 + 0.2, (px + 40, py + 160, 1.35)), (m2 + 1.0, (px + 40, py + 60, 1.7)),
                             (m2b + 0.6, (px + 40, py + 80, 1.45)), (S('r1'), (px, py + 110, 1.35))])
        cam = Cam(cx, cy, z, 540, 1010)
        ow = hit(t, m1b - 0.15, 0.5)
        sad = ramp(t, m1b - 0.05, 0.2) * (1 - ramp(t, m2 + 0.6, 0.5))
        cr = [A('w1', i) for i in range(3)]
        eat = max(hit(t, a - 0.12, 0.45) for a in cr)
        chew = ramp(t, cr[0] + 0.15, 0.1) * (1 - ramp(t, S('r1') - 0.4, 0.3))
        left = 1 - sum(ramp(t, a + 0.05, 0.15) for a in cr) / 3
        reach = max(hit(t, m1b - 0.55, 0.8), eat)
        g.update(nod=1.25 * reach + 0.12, hop=-40 * ow, ang=0.035 * reach - 0.05 * ow, worry=sad, smile=lerp(0.9, -0.8, sad), open=max(0.8 * ow, 0.7 * eat if t < cr[2] + 0.4 else 0, 0.6 * hit(t, m1 + 0.2, 1.0)), chew=chew,
                 look=(0.8, 0.5) if t < cr[2] else (0, 0), blink=0.9 * ow if ow > 0.2 else (0.6 * hit(t, cr[2] + 1.0, 1.2)))
        top.append(lambda: burst(img, cam, px + 90, py + 70, (t - m1b + 0.1) / 0.5, 9, 150, 2, ('#ff5d73', '#ffffff', '#ffd23f')))
        top.append(lambda: burst(img, cam, px + 80, py + 40, (t - m2 - 0.55) / 0.7, 10, 140, 4))
        for i, a in enumerate(cr):
            top.append(lambda i=i, a=a: burst(img, cam, px + 120, py + 80, (t - a - 0.05) / 0.6, 10, 170, 30 + i, ('#5cc474', '#bff0b0', '#ffffff')))
    elif t < S('h1'):                                                # ---- everything she has now
        r = [A('r1', i) for i in range(4)]
        r2 = A('r2')
        cam = Cam(570, 1010, lerp(0.95, 1.02, ramp(t, S('r1'), 6)), 540, 1050)
        sh = hit(t, r[1] + 0.35, 0.8)
        g.update(spread=(hit(t, r[0]),) * 4, shut=1 - sh if r[1] - 0.2 < t < r[2] else 1.0, blink=clamp(hit(t, r[2] + 0.1, 0.4) + hit(t, r[2] + 0.7, 0.4)), smile=0.9,
                 lunch=after(t, r[3] + 0.3, 0.4) * (1 - ramp(t, r2 - 0.1, 0.3)), open=0.7 * ramp(t, r2, 0.2) * (1 - ramp(t, r2 + 2.4, 0.4)), look=(0, 0), squash=0.9 * math.sin((t - r2) * 9) * math.exp(-(t - r2) * 2.4) if t > r2 else 0.4 * hit(t, r[0]),
                 hop=-60 * abs(math.sin((t - r2 - 0.5) * 6)) * (1 - ramp(t, r2 + 1.8, 0.4)) if t > r2 + 0.5 else 0)
        rayu = ramp(t, r2 - 0.1, 0.5) * (1 - ramp(t, S('h1') - 0.4, 0.4))
        for j, lx in enumerate((98, -98)):
            top.append(lambda lx=lx, j=j: burst(img, cam, X0 + lx * 1.5, GY - 30, (t - r[0] - 0.1) / 0.6, 9, 120, j))
        hx_, hy_ = X0 + 250 * 1.5, GY - 405 * 1.5
        top.append(lambda: burst(img, cam, hx_ + 80, hy_, (t - r[1] - 0.1) / 0.6, 9, 110, 12))
        top.append(lambda: burst(img, cam, hx_ - 40, hy_ - 40, (t - r[2] - 0.1) / 0.6, 9, 120, 13))
        top.append(lambda: burst(img, cam, X0 - 10, GY - 560, (t - r[3] - 0.3) / 0.6, 10, 170, 14))
        top.append(lambda: kit.confetti(img, t - r2, ramp(t, S('h1') - 0.3, 0.5)))
    else:                                                            # ---- heart to heart, at dusk
        h1, h2, h2b, h2c = A('h1'), A('h2'), A('h2', 1), A('h2', 2)
        u = clamp((t - h1 - 1.0) / (TOTAL - h1 - 3.0))
        x = X0 + 560 * u
        go = ramp(t, h1 + 1.0, 0.5) * (1 - ramp(t, TOTAL - 2.3, 0.5))
        cx, cy, z = keys(t, [(S('h1'), (170, 1010, 1.02)), (h1 + 3.5, (170, 960, 0.78)), (h2 + 0.5, (170, 960, 0.78)), (TOTAL - 1.8, (190, 900, 1.12))])
        cam = Cam(x + cx, cy, z, 540, 1040)
        dusk = ramp(t, h1 - 0.2, 2.2)
        g.update(x=x, dist=x * 1.0, gait=go, stride=170.0, smile=0.95, look=(0.3, -0.1) if t < h2b else (0, 0), shut=0.0, blink=clamp(hit(t, h2 + 0.6, 0.4) + hit(t, h2c + 1.2, 0.4) + hit(t, TOTAL - 2.6, 0.5)))

    desert(img, cam)
    if far:
        far_bush(img, cam, t)
    kit.rays(img, 540, 900, t, rayu, '#fff3b0')
    if S('m1') <= t < S('r1'):
        k = Clay(cam)
        bush(k, XB + 610, GY + 10, 1.62, t, left)
        k.onto(img)
    k = Clay(cam)
    camel(k, **g)
    k.onto(img, 0.3)
    if sink > 1:
        pit(img, cam, X0, sink, t)
    if dusk:
        night(img, 0.62 * dusk, [(*cam.pt(g['x'] + 200, GY - 420), 430 * cam.z)])
        with Flat(img) as c:
            q = random.Random(9)
            for i in range(60):
                a = 0.5 + 0.5 * math.sin(t * q.uniform(0.8, 2.4) + i)
                star(c, q.uniform(20, W - 20), q.uniform(20, 820), q.uniform(4, 11), '#fff6df', (0.35 + 0.6 * a) * dusk, i)
        q = Clay(cam)                                                # the sun has gone and the moon is up
        q.add(lambda c: (blob(c, 120, 330, 92, 92), fill(c, mix('#a98f4a', '#fff0c4', dusk))), 30, 0.6)
        q.onto(img, 0)
    storm(img, t, wind)
    for f in top:
        f()
    kit.iris(img, t, S('m1'))
    kit.iris(img, t, S('r1'))
    return img


# ------------------------------------------------------------------ sound
def cues():
    return (('twist', 0.1, S('intro') - 0.1), ('playful', S('t1') + 0.3, A('f2', 1)), ('discovery', A('f3', 1) - 0.2, S('n1')),
            ('reveal', S('b1') + 0.5, A('b3') + 2.0), ('triumph', A('r2'), S('h1')), ('wise', S('h1') + 0.1, TOTAL))      # each once, then silence


def fx():
    f4 = [(A('f4', i) + E_('f4', i)) / 2 for i in (0, 1)]
    n3 = [A('n3', i) for i in (1, 2)]
    return [(A('c1') - 0.4, 'slide_down'), (A('c1', 1) - 0.1, 'slide_down'), (E_('cliffhanger', 1) + 0.15, 'gulp'), (A('t1') - 0.1, 'pop'),
            (A('f2') + 0.1, 'boing'), (E_('f2') + 0.05, 'splash'), (A('f3') + 0.4, 'pop'), (A('f3') + 0.55, 'pop'), (f4[0], 'pop'), (f4[1], 'pop'),
            (A('n1') + 0.3, 'whoosh'), (E_('n1') + 0.05, 'whoosh'), (E_('n1', 1) + 0.1, 'whoosh'), (A('n3') + 0.95, 'pop'), (n3[0] + 0.5, 'click'), (n3[1] + 0.5, 'click'),
            (A('n4') + 0.3, 'sparkle'), (E_('b1', 1) + 0.05, 'gulp'), (A('b2') + 0.75, 'boing'), (A('b2', 2) - 0.1, 'pop'),
            ((A('b3') + E_('b3')) / 2 + 0.2, 'click'), (E_('b3') + 0.05, 'ding'), (A('m1', 1) - 0.2, 'boing'), (A('m2') + 0.55, 'pop'), (E_('w1', 2) + 0.1, 'gulp'),
            (A('r1', 3) + 0.35, 'click'), (A('r2') + 0.1, 'sparkle')]
