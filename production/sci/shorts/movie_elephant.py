"""The elephant: scenes and sound. Words are in script_elephant.py, the character in elephant_cast.py."""
import math
import random
import numpy as np
import kit
from kit import (A, E_, S, B, SC, TOTAL, W, H, Cam, Clay, Flat, blob, fill, stroke, lerp, clamp, pop, mix, ramp, keys, hit, after,
                 big_words, burst, night, qmark)
from cast_kit import vgrad, tuft
from elephant_cast import elephant, at

GY = 1330
X0 = 430                                   # where he stands
XP = 2330                                  # where he stops at the water
POND = XP + 560


def paint(c):
    x0, x1 = -1200, 4200
    vgrad(c, -900, 1200, (0, '#3f9fdc'), (0.5, '#7cc8ee'), (0.85, '#d9f0dd'), (1, '#fdeec0'))
    c.paint()
    r = random.Random(6)
    for i in range(13):
        x, y = x0 + 200 + i * 410 + r.uniform(-90, 90), r.uniform(-480, 540)
        for dx, dy, q in ((-80, 8, 48), (-20, -16, 66), (55, 4, 54), (115, 16, 34)):
            blob(c, x + dx, y + dy, q * 1.25, q * 0.72)
            fill(c, '#ffffff', 0.5)
    for base, amp, per, col in ((1080, 90, 1500, '#a9cfae'), (1170, 60, 1000, '#8abf8c')):
        c.move_to(x0, 3000)
        for i in range(272):
            x = x0 + i * 20
            c.line_to(x, base - amp * (0.5 + 0.5 * math.sin(2 * math.pi * x / per)) - 14 * math.sin(x / 150))
        c.line_to(x1, 3000)
        c.close_path()
        fill(c, col)
    for i in range(16):                                             # a line of far trees
        x, q = x0 + 160 + i * 345 + r.uniform(-90, 90), r.uniform(60, 105)
        stroke(c, [(x, 1240), (x, 1240 - q * 1.6)], q * 0.24, '#7d6248')
        tuft(c, x, 1240 - q * 2, q, '#4f9a5e', '#68b574', seed=i)
    c.rectangle(x0, 1240, x1 - x0, 1800)
    vgrad(c, 1240, 1950, (0, '#a7cf72'), (0.3, '#8fbd5b'), (1, '#5f9442'))
    c.fill()
    for i in range(620):
        y = 1262 + 900 * r.random() ** 1.4
        x, q = r.uniform(x0, x1), 0.7 + (y - 1262) / 600
        for d in (-8, 0, 8):
            stroke(c, [(x + d * 0.4 * q, y), (x + d * q, y - 22 * q)], 4 * q, r.choice(['#b9dc85', '#6fa548', '#7fb556']), 0.75)
    for i in range(46):
        y = r.uniform(1400, 2100)
        x, q = r.uniform(x0, x1), (y - 900) / 700
        for a in range(5):
            blob(c, x + 9 * q * math.cos(a * 1.257), y + 7 * q * math.sin(a * 1.257), 6 * q, 5 * q)
            fill(c, ('#ffffff', '#ffd1dc', '#fff0a8')[i % 3])
        blob(c, x, y, 5 * q, 4 * q)
        fill(c, '#ffb52e')


WORLD = kit.Backdrop(-1200, -900, 5400, 3900, paint)


def pond(img, cam, x, y, rx, ry, t, ripple=()):
    with Flat(img, cam) as c:
        blob(c, x, y, rx + 26, ry + 16)
        fill(c, '#c9a565')
        blob(c, x, y, rx, ry)
        fill(c, '#3aa6e0')
        blob(c, x, y + ry * 0.12, rx * 0.93, ry * 0.8)
        fill(c, '#5cc3f2')
        for i in range(5):
            q = (t * 0.25 + i * 0.2) % 1
            stroke(c, [(x - rx * 0.6 + i * rx * 0.28, y - ry * 0.4 + i * ry * 0.18), (x - rx * 0.6 + i * rx * 0.28 + rx * 0.16, y - ry * 0.4 + i * ry * 0.18)], 7, '#ffffff', 0.55 * math.sin(math.pi * q))
        for a in ripple:
            v = (t - a) / 1.0
            if 0 < v < 1:
                c.save()
                c.translate(x - rx * 0.62, y - ry * 0.1)
                c.scale(1, 0.26)
                c.new_sub_path()
                c.arc(0, 0, 30 + 130 * v, 0, 7)
                c.restore()
                c.set_line_width(7)
                c.set_source_rgba(1, 1, 1, 0.8 * (1 - v))
                c.stroke()


def drops(img, cam, p, q, t, a, d, n=46, seed=2, arc=150):
    """A squirt of water from p to q, from time a, for d seconds."""
    r = random.Random(seed)
    with Flat(img, cam) as c:
        for i in range(n):
            v = (t - a - r.uniform(0, d)) / 0.45
            if 0 < v < 1:
                x = lerp(p[0], q[0], v) + r.uniform(-10, 10)
                y = lerp(p[1], q[1], v) - arc * 4 * v * (1 - v) + r.uniform(-10, 10)
                s = r.uniform(7, 14)
                blob(c, x, y, s, s * 1.15)
                fill(c, r.choice(['#46b7ff', '#9be0ff', '#d9f5ff']))


def wet_screen(img, t, a):
    """The splash lands on us: drops on the screen that run down."""
    if not 0 < t - a < 3.2:
        return
    r = random.Random(11)
    v = t - a
    with Flat(img) as c:
        for i in range(70):
            x, y, s = r.uniform(0, W), r.uniform(-100, H), r.uniform(18, 74)
            u = pop(clamp((v - r.uniform(0, 0.35)) / 0.2)) * (1 - ramp(v, r.uniform(1.1, 1.9), 0.5))
            if u < 0.03:
                continue
            y += r.uniform(40, 420) * max(0, v - 0.4) ** 1.5
            blob(c, x, y, s * u, s * 1.15 * u)
            fill(c, '#7fd3ff', 0.62)
            blob(c, x - s * 0.3 * u, y - s * 0.4 * u, s * 0.24 * u, s * 0.2 * u)
            fill(c, '#ffffff', 0.9)


def built(t):
    f3, e3, d2, r2 = A('f3'), A('e3'), A('d2'), A('r2')
    return dict(pads=after(t, f3 + 0.7, 0.6), c_leg=ramp(t, f3 + 0.6, 0.7), ears=after(t, e3 + 0.7, 0.7), c_ear=ramp(t, e3 + 0.6, 0.7), trunk=after(t, d2 + 0.9, 1.0), c_head=ramp(t, d2 + 0.7, 0.8), c_body=ramp(t, r2 - 0.1, 0.7))


def frame(t):
    img = np.empty((H, W, 3), np.uint8)
    g = dict(t=t, x=X0, y=GY, **built(t))
    cam = Cam(560, 1000, 0.95, 540, 1040)
    top, dusk, rayu, sun, far = [], 0.0, 0.0, 0.0, False
    ripple, water_on = [], S('d1') <= t < S('r1')
    if t < S('intro'):                                               # ---- cold open and cliffhanger
        c1, c1b, c2, c3 = A('c1'), A('c1', 1), A('c2'), A('cliffhanger')
        far = True
        booms = (c1 + 0.12, c1 + 1.25, c1 + 2.1)
        jump = sum(math.sin(clamp((t - b + 0.45) / 0.45) * math.pi) for b in booms if b - 0.45 < t < b)
        quake = max(math.exp(-(t - b) * 6) * math.sin((t - b) * 45) if t > b else 0 for b in booms)
        cx, cy, z = keys(t, [(0, (560, 1000, 0.95)), (c1b - 0.4, (560, 1000, 0.95)), (c1b + 0.3, (X0 + 20, GY - 130, 1.5)), (c2 - 0.3, (X0 + 20, GY - 130, 1.5)), (c2 + 0.8, (590, 1000, 0.92)), (c3 - 0.2, (590, 1000, 0.92)), (c3 + 1.3, (640, 1010, 1.18))])
        cam = Cam(cx, cy + 20 * quake, z, 540, 1040)
        sore = max(ramp(t, c1b - 0.3, 0.3) * (0.65 + 0.35 * math.sin(t * 9)), 0)
        tip = ramp(t, c3, 0.6)
        lk = ramp(t, c2, 0.4) * (1 - ramp(t, c3 - 0.1, 0.3))
        g.update(hop=-90 * jump, squash=0.9 * max((math.exp(-(t - b) * 5) if t > b else 0) for b in booms), sore=sore, worry=0.9 * ramp(t, booms[0], 0.2), smile=lerp(0.4, -0.7, ramp(t, booms[0], 0.3)), open=0.8 * max(hit(t, c1b - 0.05, 0.9), hit(t, booms[0], 0.6)),
                 ang=0.03 * math.sin(t * 8) * ramp(t, c1b, 0.2) * (1 - tip) + tip * 0.09 * math.sin(t * 5), look=(lerp(0.1, 0.9, lk), 0.1 if lk > 0.5 else 0.5))
        for i, b in enumerate(booms):
            top.append(lambda b=b, i=i: burst(img, cam, X0, GY, (t - b) / 0.6, 12, 300, i, ('#d9c58e', '#ffffff', '#b9a56a')))
        for i, dx in enumerate((112, -116)):
            top.append(lambda i=i, dx=dx: burst(img, cam, X0 + dx * 1.28, GY - 30, (t - c1b - 0.1 - 0.2 * i) / 0.7, 8, 130, 9 + i, ('#ff5d73', '#ffd23f', '#ffffff')))
    elif t < S('f1'):                                                # ---- title
        u = t - A('t1')
        cam = Cam(570, 1010, lerp(0.88, 0.96, ramp(t, S('t1') + 0.3, S('f1') - S('t1') - 0.3)), 540, 1090)
        g.update(squash=0.8 * math.sin(max(0, u) * 9) * math.exp(-max(0, u) * 3), smile=0.9, look=(0.2, -0.2), nod=0.5 * hit(t, A('t1') + 0.7, 0.7))
        if u > -0.15:
            top.append(lambda: big_words(img, SC.TITLE, u + 0.15, 345, [70, 120], ['#ffffff', '#ffd23f']))
    elif t < S('f3'):                                                # ---- flat feet, roller skates
        f1, q, f2, f2b, f2c = A('f1'), A('f1', 1), A('f2'), A('f2', 1), A('f2', 2)
        cx, cy, z = keys(t, [(S('f1'), (570, 1010, 0.96)), (f1 + 0.7, (X0 + 30, GY - 140, 1.45)), (q - 0.1, (X0 + 30, GY - 140, 1.45)), (q + 0.8, (570, 1000, 0.95))])
        cam = Cam(cx, cy, z, 540, 1040)
        on = after(t, f2 + 0.05, 0.4)
        roll = 90 * ramp(t, f2b - 0.1, 0.7) - 160 * ramp(t, f2b + 0.55, 0.7) + 1500 * clamp((t - f2c - 0.35) / 1.9) ** 2
        g.update(x=X0 + roll, skates=on, y=GY - 22 * on, worry=max(0.5 * (1 - ramp(t, f2 - 0.2, 0.2)), ramp(t, f2b, 0.2)), smile=lerp(lerp(-0.4, 1, ramp(t, f2, 0.2)), -0.6, ramp(t, f2b, 0.2)),
                 open=0.8 * ramp(t, f2b, 0.2), ang=0.12 * math.sin((t - f2b) * 7) * ramp(t, f2b, 0.3), look=(0, 0.9) if t < q or f2 - 0.2 < t < f2b else (0, -0.5), press=0.0)
        top.append(lambda: qmark(img, cam, X0 - 30, 760, t - q))
        if f2c + 0.4 < t:
            top.append(lambda: burst(img, cam, X0 - 60, GY - 20, (t - f2c - 0.5) / 0.8, 9, 180, 4, ('#ffffff', '#d9c58e')))
    elif t < S('e1'):                                                # ---- cushions, tiptoes
        f3, f3b, f4c = A('f3'), A('f3', 1), A('f4', 2)
        fx, fy = X0 + 112 * 1.28, GY - 110
        cx, cy, z = keys(t, [(S('f3'), (570, 1000, 0.95)), (f3 + 0.8, (X0 + 30, GY - 150, 1.45)), (f3b - 0.2, (X0 + 30, GY - 150, 1.45)), (f3b + 0.7, (fx, fy, 3.0)), (E_('f3', 1) + 0.2, (fx, fy, 3.0)), (A('f4') + 0.5, (X0 + 40, GY - 210, 1.35)), (f4c - 0.1, (X0 + 40, GY - 210, 1.35)), (f4c + 0.8, (570, 1000, 0.95))])
        cam = Cam(cx, cy, z, 540, 1060)
        pr = max(hit(t, a, 0.55) for a in [A('f4', i) + 0.05 for i in (0, 1)] + [A('f4', i) + 0.6 * (E_('f4', i) - A('f4', i)) for i in (0, 1)] + [f3b + 0.9, f3b + 1.7])
        tip = ramp(t, f4c + 0.5, 0.3) * (1 - ramp(t, S('e1') - 0.4, 0.3))
        g.update(press=pr if t < f4c else 0, y=GY + 5 * pr, xray=ramp(t, f3b + 0.1, 0.4) * (1 - ramp(t, E_('f3', 1) + 0.2, 0.35)), smile=0.9, look=(0.1, 0.8) if t < f4c else (0, 0.1), squash=0.25 * pr if t < f4c else 0,
                 gait=0.7 * tip, dist=(t - f4c) * 170 * tip, hop=-14 * tip * abs(math.sin(t * 7)), open=0.4 * hit(t, f3 + 0.9, 1.2))
        for j, dx in enumerate((112, -116)):
            top.append(lambda j=j, dx=dx: burst(img, cam, X0 + dx * 1.28, GY - 30, (t - f3 - 0.75) / 0.7, 10, 140, j))
    elif t < S('d1'):                                                # ---- too hot, the ears
        e1, e2, e3, e3b, e4 = A('e1'), A('e2'), A('e3'), A('e3', 1), A('e4')
        cx, cy, z = keys(t, [(S('e1'), (570, 1000, 0.95)), (e1 + 1.0, (X0 + 100, GY - 330, 1.15)), (e3 - 0.1, (X0 + 100, GY - 330, 1.15)), (e3 + 0.7, (X0 + 90, GY - 350, 1.25)), (S('d1') - 0.2, (X0 + 90, GY - 340, 1.12))])
        cam = Cam(cx, cy, z, 540, 1070)
        cool = ramp(t, e4 + 0.2, 1.4)
        hot = ramp(t, e1 - 0.1, 0.8) * (1 - cool)
        fl = abs(math.sin((t - e3b) * 2 * math.pi / ((E_('e3', 1) - e3b) / 3) * 0.5)) if t > e3b else 0.0
        if t > E_('e3', 1):
            fl = 0.75 * abs(math.sin((t - E_('e3', 1)) * 5))
        g.update(hot=hot, flap=fl, veins=ramp(t, e4 - 0.3, 0.5) * 0.5 + 0.5 * cool, worry=0.8 * hot, smile=lerp(0.95, -0.6, hot), open=0.45 * hot * (0.6 + 0.4 * math.sin(t * 9)), blink=max(0.35 * hot, 0.9 * hit(t, e4 + 1.8, 1.0)), look=(0.1, 0.3) if hot > 0.3 else (0, 0))
        sun = hot
        top.append(lambda: qmark(img, cam, X0 - 40, 760, t - e2))
        if hot > 0.1:
            def steam():
                with Flat(img, cam) as c:
                    for i in range(6):
                        v = (t * 0.7 + i / 6) % 1
                        x, y = X0 - 190 + i * 76, GY - 505 - 130 * v
                        stroke(c, [(x, y), (x + 18, y - 22), (x - 14, y - 46), (x + 6, y - 70)], 9, '#fff3e0', 0.7 * hot * math.sin(math.pi * v), curve=True)
            top.append(steam)
        if t > e3b:
            def breeze():
                with Flat(img, cam) as c:
                    for i in range(7):
                        v = (t * 1.1 + i * 0.31) % 1
                        x, y = X0 + 40 - 330 * v - 40 * (i % 3), GY - 560 + i * 74
                        stroke(c, [(x, y), (x - 40, y - 14), (x - 80, y + 14), (x - 130, y)], 8, '#eafaff', 0.8 * math.sin(math.pi * v) * ramp(t, e3b, 0.3), curve=True)
            top.append(breeze)
        top.append(lambda: burst(img, cam, X0 + 90, GY - 420, (t - e3 - 0.75) / 0.7, 14, 260, 5))
    elif t < S('r1'):                                                # ---- the water, the nose, the splash
        d1, d1b, d2, d2b, d4, d4b, w1, w1b = A('d1'), A('d1', 1), A('d2'), A('d2', 1), A('d4'), A('d4', 1), A('w1'), A('w1', 1)
        go = clamp((t - S('d1')) / (d1b - S('d1') - 0.3))
        x = lerp(XP - 420, XP, 1 - (1 - go) ** 1.6)
        cx, cy, z = keys(t, [(S('d1'), (XP - 60, 1000, 0.88)), (d1b - 0.2, (XP + 170, 1000, 0.9)), (d1b + 0.8, (XP + 230, GY - 250, 1.12)), (d2 - 0.1, (XP + 230, GY - 250, 1.12)), (d2 + 0.9, (XP + 200, GY - 270, 1.0)), (d4 - 0.1, (XP + 200, GY - 270, 1.0)), (d4 + 0.6, (XP + 250, GY - 260, 1.3)), (w1 - 0.2, (XP + 250, GY - 260, 1.3)), (w1 + 0.6, (XP + 190, GY - 320, 1.15))])
        cam = Cam(cx, cy, z, 540, 1080)
        reach = ramp(t, d1b + 0.1, 0.5) * (1 - ramp(t, d2 - 0.1, 0.4))
        # where the tip of the trunk goes: hanging, into the water, to the mouth, and then at us
        tip = keys(t, [(d2 + 0.9, (80, 170)), (d2b - 0.1, (80, 170)), (d2b + 0.8, (150, 224)), (d4 - 0.3, (150, 224)), (d4 + 0.1, (150, 238)), (E_('d4') + 0.05, (150, 238)), (d4b + 0.45, (-6, 84)), (E_('d4', 1) + 0.25, (-6, 84)), (w1 + 0.7, (150, -60)), (w1b + 1.2, (150, -60)), (S('r1'), (90, 160))])
        full = ramp(t, d4 + 0.15, max(0.5, E_('d4') - d4)) * (1 - ramp(t, d4b + 0.5, 0.7))
        full2 = ramp(t, w1 - 0.1, 0.8) * (1 - ramp(t, w1b, 0.3))
        gulp = ramp(t, d4b + 0.4, 0.2) * (1 - ramp(t, E_('d4', 1) + 0.4, 0.3))
        g.update(x=x, gait=1 - ramp(t, d1b - 0.5, 0.3), dist=x, ang=0.09 * reach, nod=1.0 * reach + 0.15 * math.sin(t * 6) * reach, tip=tip, curl=lerp(30, 110, gulp) if t < w1 else 60, water=max(full, full2), open=max(0.7 * gulp, 0.35 * reach, 0.6 * hit(t, d1 + 0.1, 0.9)),
                 smile=lerp(0.95, -0.6, reach), worry=0.8 * reach, look=(0.8, 0.8) if t < d4b else (0.4, 0.5) if t < w1 else (0, 0), flap=0.3 * abs(math.sin(t * 3)), blink=0.8 * hit(t, w1b, 0.7), squash=0.3 * hit(t, d2 + 0.9, 0.5))
        ripple = [d4 + 0.1, d4 + 0.6, d4 + 1.1, d2b + 0.8]
        top.append(lambda: burst(img, cam, *at(g, 320, -20), (t - d2 - 0.95) / 0.7, 12, 230, 6))
        top.append(lambda: qmark(img, cam, XP - 60, GY - 640, t - d2b - 0.2))
        tp = lambda: at(g, 208 + 84 + tip[0], -74 + 26 + tip[1])
        if d4b + 0.3 < t < w1:
            top.append(lambda: drops(img, cam, tp(), at(g, 250, 6), t, d4b + 0.45, 0.8, 34, 3, 10))
        top.append(lambda: drops(img, cam, tp(), (XP + 280, GY - 900), t, w1b - 0.05, 0.6, 70, 4, 40))
        top.append(lambda: wet_screen(img, t, w1b + 0.12))
    elif t < S('h1'):                                                # ---- everything he has now
        r, r2 = [A('r1', i) for i in range(3)], A('r2')
        cam = Cam(590, 1000, lerp(0.88, 0.94, ramp(t, S('r1'), 6)), 540, 1060)
        joy, rayu = kit.cheer(t, r2, S('h1'))
        wave = max(hit(t, r[2], 1.8), ramp(t, r2, 0.3) * (1 - ramp(t, S('h1') - 0.6, 0.5)))
        g.update(smile=0.95, look=(0, 0), press=hit(t, r[0], 0.7), flap=0.9 * abs(math.sin(t * 9)) * max(hit(t, r[1] - 0.05, 1.2), 0) + (0.7 * abs(math.sin(t * 7)) if r2 < t < r2 + 2 else 0),
                 tip=(lerp(80, 165, wave), lerp(170, -70 + 26 * math.sin(t * 9), wave)), curl=50, **joy)
        for j, dx in enumerate((112, -116)):
            top.append(lambda j=j, dx=dx: burst(img, cam, X0 + dx * 1.28, GY - 30, (t - r[0] - 0.1) / 0.6, 9, 130, j))
        top.append(lambda: burst(img, cam, X0 + 90, GY - 410, (t - r[1] - 0.1) / 0.6, 11, 220, 12))
        top.append(lambda: burst(img, cam, X0 + 570, GY - 480, (t - r[2] - 0.5) / 0.6, 11, 170, 13))
        top.append(lambda: kit.confetti(img, t - r2, ramp(t, S('h1') - 0.3, 0.5)))
    else:                                                            # ---- heart to heart: he walks softly past a sleeping bird
        h1, h2, h2b, h2c = A('h1'), A('h2'), A('h2', 1), A('h2', 2)
        u = clamp((t - h1 - 1.0) / (TOTAL - h1 - 3.0))
        x = X0 + 430 * u
        go = ramp(t, h1 + 1.0, 0.5) * (1 - ramp(t, TOTAL - 2.3, 0.5))
        cx, cy, z = keys(t, [(S('h1'), (170, 1000, 0.92)), (h1 + 3.5, (190, 960, 0.8)), (h2 + 0.5, (190, 960, 0.8)), (TOTAL - 1.6, (240, 920, 1.05))])
        cam = Cam(x + cx, cy, z, 540, 1060)
        dusk = ramp(t, h1 - 0.2, 2.2)
        g.update(x=x, dist=x, gait=0.8 * go, stride=150.0, smile=0.95, tip=(74 + 10 * math.sin(t * 1.5), 176), flap=0.18 * abs(math.sin(t * 1.4)), look=(0.4, 0.5) if h2b - 0.3 < t < h2c - 0.2 else (0, 0),
                 blink=clamp(hit(t, h1 + 1.6, 0.35) + hit(t, h2 + 1.0, 0.4) + hit(t, h2c + 1.4, 0.4) + hit(t, TOTAL - 2.6, 0.5)))

    WORLD.onto(img, cam)
    k = Clay(cam)                                                   # the sun
    k.add(lambda c: (blob(c, 130, 330, 92 + 26 * sun, 92 + 26 * sun), fill(c, mix('#ffd34d', '#ff9a3c', sun))), 30)
    if not dusk:
        k.onto(img, 0)
    if sun > 0.02:
        img[:] = np.minimum(255, img * np.array([1 - 0.16 * sun, 1 - 0.05 * sun, 1 + 0.06 * sun])).astype(np.uint8)
    if far:                                                         # the water, far away
        pond(img, cam, 1010, 1262, 78, 15, t)
    if water_on:
        pond(img, cam, POND + 120, GY + 40, 380, 62, t, ripple)
    kit.rays(img, 560, 900, t, rayu, '#fff3b0')
    k = Clay(cam)
    elephant(k, **g)
    k.onto(img, 0.3)
    if S('h1') <= t:                                                # a little bird asleep in its nest: he does not wake it
        bird(img, cam, X0 + 330, GY + 150, t)
    if dusk:
        night(img, 0.62 * dusk, [(*cam.pt(g['x'] + 230, GY - 380), 430 * cam.z)])
        kit.stars(img, t, dusk)
        k = Clay(cam)
        k.add(lambda c: (blob(c, 130, 330, 92, 92), fill(c, mix('#a98f4a', '#fff0c4', dusk))), 30, 0.6)
        k.onto(img, 0)
    for f in top:
        f()
    kit.iris(img, t, S('f3'))
    kit.iris(img, t, S('d1'))
    kit.iris(img, t, S('r1'))
    return img


def bird(img, cam, x, y, t):
    k = Clay(cam)
    b = 1 + 0.03 * math.sin(t * 2)
    k.add(lambda c: (blob(c, x, y - 34, 40, 36 * b), fill(c, '#ffb84d'), blob(c, x + 20, y - 66, 25, 23), fill(c, '#ffb84d')), 12)
    k.add(lambda c: (c.move_to(x + 42, y - 70), c.line_to(x + 60, y - 60), c.line_to(x + 40, y - 56), c.close_path(), fill(c, '#ff7a3c'), stroke(c, [(x + 18, y - 70), (x + 25, y - 65), (x + 32, y - 70)], 4, '#20162e', curve=True)))
    k.add(lambda c: [stroke(c, [(x - 64 + i * 3, y - 26 + i * 8), (x, y + 2 + i * 9), (x + 64 - i * 3, y - 26 + i * 8)], 13, ('#a57b48', '#8c6438', '#b98c55')[i], curve=True) for i in range(3)], 5)
    k.onto(img, 0.3)


# ------------------------------------------------------------------ sound
def cues():
    return (('twist', 0.1, S('intro') - 0.1), ('playful', S('t1') + 0.3, A('f2', 1)), ('discovery', A('f3') + 0.3, S('e1')),
            ('reveal', S('d1') + 0.3, A('d4') + 0.6), ('triumph', A('r2'), S('h1')), ('wise', S('h1') + 0.1, TOTAL))


def fx():
    c1 = A('c1')
    return [(c1 + 0.1, 'thud'), (c1 + 1.23, 'thud'), (c1 + 2.08, 'thud'), (E_('cliffhanger', 1) + 0.15, 'gulp'), (A('t1') - 0.1, 'pop'), (A('f2') + 0.05, 'pop'), (A('f2', 1) - 0.1, 'whir'), (A('f2', 2) + 0.5, 'slide_down'),
            (A('f3') + 0.75, 'boing'), (A('f3', 1) + 0.2, 'sparkle'), (A('e3') + 0.75, 'pop'), (A('e3', 1) + 0.1, 'whoosh'), (E_('e4') + 0.1, 'sparkle'), (A('d1', 1) - 0.2, 'slide_down'), (A('d2') + 0.95, 'slide_up'),
            (A('d4') - 0.05, 'pop'), (E_('d4', 1) + 0.05, 'gulp'), (A('w1', 1) - 0.05, 'splash'), (E_('w1', 1) + 0.05, 'splash'), (A('r2') + 0.1, 'sparkle')]
