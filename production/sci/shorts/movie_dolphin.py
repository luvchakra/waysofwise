"""The dolphin: scenes and sound. Words are in script_dolphin.py, the characters in dolphin_cast.py."""
import math
import random
import cairo
import cv2
import numpy as np
import kit
from kit import (A, E_, S, B, SC, TOTAL, W, H, Cam, Clay, Flat, blob, fill, stroke, lerp, clamp, pop, mix, ramp, keys, hit, after,
                 big_words, burst, night, qmark)
from cast_kit import vgrad
from dolphin_cast import dolphin, front, blowhole, snout

SEA = 620                                  # the top of the water
X0, Y0 = 470, 1080
FLOOR = 2720
ROCK = (2080, 2560)                        # the big rock in the dark
NAP = 3300                                 # where he gets sleepy
DEEP = (1330, 2390)
LEAP = 4200


def paint(c):
    x0, x1, y0, y1 = -900, 5300, -500, 3300
    vgrad(c, y0, SEA, (0, '#62b8ea'), (0.7, '#bfe8f4'), (1, '#fff3cf'))
    c.paint()
    r = random.Random(7)
    for i in range(15):                                                                       # clouds
        x, y = lerp(x0, x1, (i + r.random()) / 15), r.uniform(60, 420)
        for k in range(5):
            blob(c, x + k * 46 - 90, y - 16 * math.sin(k * 1.3), 58, 34)
            fill(c, '#ffffff', 0.85)
    for x, q in ((1150, 1.0), (2900, 1.3), (4900, 1.1)):                                       # far islands
        c.move_to(x - 260 * q, SEA + 10)
        c.curve_to(x - 150 * q, SEA - 120 * q, x + 60 * q, SEA - 130 * q, x + 250 * q, SEA + 10)
        c.close_path()
        fill(c, '#8cc79a')
    c.rectangle(x0, SEA, x1 - x0, y1 - SEA)
    vgrad(c, SEA, y1, (0, '#5fd0dc'), (0.12, '#37b3d2'), (0.4, '#1f84bd'), (0.68, '#155a96'), (1, '#0c3060'))
    c.fill()
    for i in range(52):                                                                       # sunlight in the water
        x, w, n = r.uniform(x0, x1), r.uniform(30, 90), r.uniform(700, 1300)
        g = cairo.LinearGradient(0, SEA, 0, SEA + n)
        g.add_color_stop_rgba(0, 0.85, 1, 1, 0.17)
        g.add_color_stop_rgba(1, 0.85, 1, 1, 0)
        c.move_to(x - w / 2, SEA)
        c.line_to(x + w / 2, SEA)
        c.line_to(x + w * 1.4 - n * 0.22, SEA + n)
        c.line_to(x - w * 1.4 - n * 0.22, SEA + n)
        c.close_path()
        c.set_source(g)
        c.fill()
    for lay, (col, base, hh) in enumerate((('#1a5a92', FLOOR - 170, 150), ('#17507f', FLOOR - 60, 90))):       # hills under the sea
        c.move_to(x0, y1)
        for i in range(311):
            x = x0 + i * 20
            c.line_to(x, base - hh * (0.5 + 0.5 * math.sin(x / 210 + lay * 2)) - 30 * math.sin(x / 71))
        c.line_to(x1, y1)
        c.close_path()
        fill(c, col)
    c.move_to(x0, y1)
    for i in range(311):
        x = x0 + i * 20
        c.line_to(x, FLOOR + 16 * math.sin(x / 130) + 8 * math.sin(x / 43))
    c.line_to(x1, y1)
    c.close_path()
    vgrad(c, FLOOR, y1, (0, '#e3cf9a'), (1, '#b49a68'))
    c.fill()
    for i in range(70):                                                                       # corals and weeds
        x = lerp(x0, x1, (i + r.random()) / 70)
        if abs(x - ROCK[0]) < 420:
            continue
        y, q = FLOOR + r.uniform(20, 90), r.uniform(0.7, 1.4)
        if i % 3:
            for k in range(4):
                xx = x + (k - 1.5) * 24 * q
                stroke(c, [(xx, y), (xx + 16 * q, y - 60 * q), (xx - 12 * q, y - 120 * q), (xx + 10 * q, y - (150 + 40 * (k % 2)) * q)], 15 * q, r.choice(['#3fa66a', '#57bd72']), curve=True)
        else:
            col = r.choice(['#ff7d95', '#ffa64d', '#c98bff'])
            for a in (-0.7, -0.25, 0.2, 0.65):
                stroke(c, [(x, y), (x + math.sin(a) * 80 * q, y - math.cos(a) * 90 * q)], 24 * q, col)
                blob(c, x + math.sin(a) * 80 * q, y - math.cos(a) * 90 * q, 19 * q, 19 * q)
                fill(c, col)
    x, y = ROCK                                                                                # the big rock
    for dx, dy, a, b, col in ((0, 0, 330, 330, '#6d6a86'), (-170, 110, 200, 210, '#7b7896'), (190, 120, 210, 200, '#625f7a'), (-40, -190, 170, 170, '#7f7c9a'), (70, 40, 200, 230, '#75728f')):
        c.move_to(x + dx + a, y + dy)
        for k in range(1, 11):
            q = k * math.pi / 5
            rr = 1 + 0.08 * math.sin(k * 2.3 + dx)
            c.line_to(x + dx + a * rr * math.cos(q), y + dy + b * rr * math.sin(q))
        c.close_path()
        fill(c, col)
    for i in range(24):
        blob(c, x + r.uniform(-260, 260), y + r.uniform(-230, 150), r.uniform(8, 22), r.uniform(6, 15))
        fill(c, r.choice(['#56536c', '#8f8cab']), 0.7)


WORLD = kit.Backdrop(-900, -500, 6200, 3800, paint)


def top_of_sea(img, cam, t, a=1.0):
    """The waves, which move."""
    y0 = cam.pt(0, SEA)[1]
    if not -120 < y0 < H + 60:
        return
    with Flat(img, cam) as c:
        x0 = cam.x - cam.sx / cam.z - 40
        x1 = x0 + W / cam.z + 80
        n = 46
        ys = [(lerp(x0, x1, i / n), wave_y(lerp(x0, x1, i / n), t)) for i in range(n + 1)]
        c.move_to(x0, SEA + 60)
        for x, y in ys:
            c.line_to(x, y)
        c.line_to(x1, SEA + 60)
        c.close_path()
        g = cairo.LinearGradient(0, SEA - 20, 0, SEA + 60)
        g.add_color_stop_rgba(0, 0.45, 0.86, 0.9, 0.95 * a)
        g.add_color_stop_rgba(1, 0.37, 0.8, 0.86, 0)
        c.set_source(g)
        c.fill()
        stroke(c, ys, 9, '#ffffff', 0.85 * a)


def wave_y(x, t):
    return SEA + 11 * math.sin(x / 95 + t * 1.9) + 6 * math.sin(x / 41 - t * 1.4)


def bubbles(img, cam, x, y, t, u=1.0, n=10, seed=3, wide=50):
    if u < 0.02:
        return
    r = random.Random(seed)
    with Flat(img, cam) as c:
        for i in range(n):
            v = (t * r.uniform(0.35, 0.6) + r.random()) % 1
            yy = y - 330 * v
            if yy < SEA + 14:
                continue
            c.new_sub_path()
            c.arc(x + r.uniform(-wide, wide) + 16 * math.sin(t * 3 + i), yy, r.uniform(6, 17), 0, 7)
            c.set_source_rgba(0.88, 0.98, 1, 0.85 * u * math.sin(math.pi * v))
            c.set_line_width(5)
            c.stroke()


def spout(img, cam, x, y, t, a, d=1.1):
    """Pfff!"""
    v = (t - a) / d
    if not 0 < v < 1:
        return
    r = random.Random(5)
    with Flat(img, cam) as c:
        for i in range(46):
            vx, vy, q = r.uniform(-120, 120), r.uniform(-640, -260), r.uniform(9, 24)
            u = clamp(v * 1.25 - r.uniform(0, 0.25))
            if u > 0:
                blob(c, x + vx * u, y + vy * u + 330 * u * u, q * (0.6 + u), q * (0.6 + u))
                fill(c, r.choice(['#ffffff', '#e2f7ff', '#c4edfb']), 0.8 * (1 - v ** 2))


def splash(img, cam, x, t, a, big=1.0):
    v = (t - a) / 0.95
    if not 0 < v < 1:
        return
    r = random.Random(6)
    with Flat(img, cam) as c:
        for i in range(44):
            vx, vy, q = r.uniform(-330, 330) * big, r.uniform(-820, -300) * big, r.uniform(8, 20)
            blob(c, x + vx * v, SEA + vy * v + 950 * v * v, q, q * 1.2)
            fill(c, r.choice(['#bfeffa', '#ffffff', '#7fd8ea']), 1 - v * v)


def arcs(img, cam, x, y, ang, t0, t, reach, col='#ffd23f', d=0.8, n=3, gap=0.13, back=False):
    """A sound that flies away from (x, y), or comes back to it."""
    with Flat(img, cam) as c:
        for i in range(n):
            v = (t - t0 - i * gap) / d
            if 0 < v < 1:
                q = 1 - v if back else v
                xx, yy = x + math.cos(ang) * reach * q, y + math.sin(ang) * reach * q
                rr = 30 + 95 * q
                c.new_sub_path()
                if back:
                    c.arc(xx + math.cos(ang) * rr * 0.6, yy + math.sin(ang) * rr * 0.6, rr, ang + math.pi - 0.75, ang + math.pi + 0.75)
                else:
                    c.arc(xx - math.cos(ang) * rr * 0.6, yy - math.sin(ang) * rr * 0.6, rr, ang - 0.75, ang + 0.75)
                c.set_line_cap(1)
                c.set_line_width(15)
                c.set_source_rgba(*kit.rgb(col, 0.95 * math.sin(math.pi * clamp(v * 0.9 + 0.1))))
                c.stroke()


def notes(img, cam, x, y, t, u, col='#ffe27a', side=1, seed=0):
    """A whistle: a curly line of light with little notes."""
    if u < 0.02:
        return
    with Flat(img, cam) as c:
        pts = [(x + side * i * 11, y - i * 5 + 34 * math.sin(i * 0.42 - t * 6) * min(1, i / 8)) for i in range(int(30 * min(1, u)) + 2)]
        stroke(c, pts, 9, col, 0.9 * min(1, u), curve=True)
        for k in range(4):
            v = (t * 0.45 + k / 4) % 1
            nx, ny = x + side * (60 + 300 * v), y - 70 - 170 * v + 26 * math.sin(t * 3 + k * 2)
            a = math.sin(math.pi * v) * min(1, u)
            blob(c, nx, ny, 17, 13, -0.35)
            fill(c, col, a)
            stroke(c, [(nx + 14, ny - 4), (nx + 14, ny - 56), (nx + 34, ny - 44)], 7, col, a)


def zzz(img, cam, x, y, t, u):
    if u < 0.02:
        return
    with Flat(img, cam) as c:
        for k in range(3):
            v = (t * 0.4 + k / 3) % 1
            kit.font(c, 60 + 70 * v)
            c.move_to(x - 90 * v + 14 * math.sin(t * 2 + k), y - 200 * v)
            c.text_path('z')
            c.set_line_join(1)
            c.set_line_width(16)
            c.set_source_rgba(*kit.rgb('#1b1036', math.sin(math.pi * v) * u))
            c.stroke_preserve()
            fill(c, '#ffffff', math.sin(math.pi * v) * u)


FRIEND = dict(smooth=1.0, tail=1.0, nose=1.0, fin=1.0, c=1.0)


def built(t):
    f3, b3 = A('f3'), A('b3')
    return dict(smooth=ramp(t, f3 + 0.7, 0.6), c=ramp(t, f3 + 0.7, 0.7), tail=after(t, E_('f3') - 0.7, 0.5), fin=after(t, f3 + 1.1, 0.5), nose=after(t, b3 + 0.4, 0.5))


def swim_x(t):
    """How far he has come since he got his tail."""
    a = A('f4') - 0.2
    b = S('b1') + 0.3
    u = max(0.0, min(t, b) - a)
    return X0 + 185 * u * ramp(u, 0, 0.8)


def frame(t):
    img = np.empty((H, W, 3), np.uint8)
    g = dict(t=t, x=X0, y=Y0, phase=t * 5, **built(t))
    cam = Cam(540, 1010, 1.0, 540, 1010)
    top, others, dusk, rayu, dark, glow = [], [], 0.0, 0.0, 0.0, []
    face = None
    if t < S('intro'):                                               # ---- cold open and cliffhanger
        c1, c1b, c2, c2b, c3 = A('c1'), A('c1', 1), A('c2'), A('c2', 1), A('cliffhanger')
        cam = Cam(*keys(t, [(0, (510, 1060, 1.2)), (c2 - 0.1, (510, 1060, 1.2)), (c2 + 0.9, (620, 990, 0.9)), (c3 - 0.2, (620, 990, 0.9)), (c3 + 1.2, (510, 1060, 1.35))]), 540, 1060)
        w = 1.0 if t < c1b else 0.45 + 0.55 * hit(t, c2b, 1.2)
        g.update(wiggle=w, amp=0.35, phase=t * 9, x=X0 + 9 * math.sin(t * 6), y=Y0 + 10 * math.sin(t * 4), ang=0.07 * math.sin(t * 8) * w, worry=0.9, smile=-0.7, open=0.5 * hit(t, c1 - 0.1, 1.0), look=(0.9, -0.25) if c2 < t < c3 else (0, 0), blink=max(hit(t, c2 + 1.4, 0.25), hit(t, c3 + 1.2, 0.25)))
        far = max(0.0, t - c2 + 0.6)
        for i, (dx, dy, s) in enumerate(((0, 0, 0.27), (-120, 95, 0.22), (120, 110, 0.24))):
            others.append(dict(t=t, x=850 + dx + 9 * far + 14 * math.sin(t + i), y=870 + dy - 2 * far, s=s * max(0.5, 1 - 0.03 * far), phase=t * 6 + i * 1.4, amp=0.9, **FRIEND))
        top.append(lambda: bubbles(img, cam, g['x'] - 150, g['y'], t, w, 12, 3, 90))
    elif t < S('f1'):                                                # ---- title
        u = t - A('t1')
        cam = Cam(510, 1010, lerp(1.0, 1.1, ramp(t, S('t1') + 0.3, S('f1') - S('t1') - 0.3)), 540, 1040)
        g.update(squash=0.8 * math.sin(max(0, u) * 9) * math.exp(-max(0, u) * 3), smile=1, y=Y0 + 12 * math.sin(t * 2), look=(0, 0), amp=0.3)
        if u > -0.15:
            top.append(lambda: big_words(img, SC.TITLE, u + 0.15, 345, [70, 136], ['#ffffff', '#ffd23f']))
    elif t < S('f3'):                                                # ---- a potato; the rubber ring
        f1, q, f2, f2b, f2c = A('f1'), A('f1', 1), A('f2'), A('f2', 1), A('f2', 2)
        cam = Cam(*keys(t, [(S('f1'), (510, 1010, 1.05)), (f1 + 0.8, (490, 1050, 1.35)), (q - 0.1, (490, 1050, 1.35)), (q + 0.6, (520, 1010, 1.1)), (S('f3'), (520, 1030, 1.05))]), 540, 1080)
        on = after(t, f2 - 0.05, 0.4) * (1 - ramp(t, S('f3') - 0.3, 0.25))
        sp = max(0.0, t - f2b + 0.15)
        go = ramp(t, f2b - 0.15, 0.5) * (1 - ramp(t, S('f3') - 0.5, 0.4))
        a = 5.2 * sp * ramp(sp, 0, 0.6)
        g.update(ring=on, x=X0 + 40 + go * 120 * math.sin(a), y=Y0 - go * 120 * (1 - math.cos(a)) * 0.6 + 8 * math.sin(t * 2.4), ang=(a % (2 * math.pi)) * go if go > 0.99 else a * go if sp < 1 else (a % (2 * math.pi) - 2 * math.pi) * go,
                 worry=max(0.5 * (1 - ramp(t, f2 - 0.2, 0.2)), ramp(t, f2b - 0.1, 0.2)), smile=-0.6 if t < f2 or t > f2b else 1.0, open=max(0.8 * hit(t, f2b, 0.9), 0.5 * hit(t, f2c, 1.0)), look=(0, 0) if t < f2 or t > f2b else (-0.7, 0.4), wiggle=0.35 * hit(t, f1 + 0.6, 1.0), blink=hit(t, f1 + 1.8, 0.25))
        top.append(lambda: qmark(img, cam, 830, 830, t - q))
        top.append(lambda: bubbles(img, cam, X0, Y0, t, go, 14, 4, 200))
    elif t < S('b1'):                                                # ---- smooth, with a strong tail; up and down
        f3, f4, f4b, f4c = A('f3'), A('f4'), A('f4', 1), A('f4', 2)
        x = swim_x(t)
        cam = Cam(*keys(t, [(S('f3'), (520, 1030, 1.05)), (f3 + 0.7, (490, 1070, 1.3)), (E_('f3'), (490, 1070, 1.3)), (f4 + 0.6, (510, 1040, 1.12)), (S('b1'), (540, 1010, 1.02))]), 540, 1080)
        cam.x += x - X0
        bp = [f4, lerp(f4, E_('f4'), 0.62), f4b, lerp(f4b, E_('f4', 1), 0.62)]            # up, down, up, down: with the words
        if t < f4c:
            ph = keys(t, [(f4 - 0.5, 0.9), (bp[0] + 0.3, 2.4 - math.pi / 2 + 0.0), (bp[1] + 0.3, 2.4 + math.pi / 2), (bp[2] + 0.3, 2.4 + 1.5 * math.pi), (bp[3] + 0.3, 2.4 + 2.5 * math.pi), (f4c + 0.2, 2.4 + 3.5 * math.pi)])
        else:
            ph = 2.4 + 3.5 * math.pi + 4.4 * (t - f4c - 0.2)
        am = lerp(0.3, 1.0, ramp(t, f4 - 0.4, 0.4))
        g.update(x=x, y=Y0 + 34 * am * math.sin(ph - 1.2) * ramp(t, f4 - 0.3, 0.4), ang=0.07 * am * math.cos(ph - 1.2), phase=ph if t > f4 - 0.5 else 0.9 + 0.5 * math.sin(t * 3), amp=am, smile=1, open=0.5 * hit(t, f3 + 0.9, 1.0), look=(0.5, 0) if t < f4c else (0, 0), blink=max(hit(t, f3 + 2.0, 0.25), hit(t, f4c + 1.4, 0.25)))
        top.append(lambda: burst(img, cam, X0, Y0, (t - f3 - 0.75) / 0.7, 15, 330, 5))
        top.append(lambda: burst(img, cam, X0 - 230, Y0, (t - E_('f3') + 0.65) / 0.6, 11, 170, 6))
        top.append(lambda: bubbles(img, cam, x - 260, g['y'], t, ramp(t, f4, 0.4), 12, 8, 60))
    elif t < S('e1'):                                                # ---- he needs to breathe
        b1, b1b, b2, b3, b3b = A('b1'), A('b1', 1), A('b2'), A('b3'), A('b3', 1)
        xx = swim_x(t)
        rise = ramp(t, b3 + 0.7, max(0.7, b3b - b3 - 0.6))
        y = lerp(Y0, SEA + 62, rise) + 9 * math.sin(t * 2.2)
        cam = Cam(*keys(t, [(S('b1'), (540, 1010, 1.02)), (b1 + 0.9, (520, 1040, 1.3)), (b1b - 0.1, (520, 1040, 1.3)), (b1b + 0.8, (560, 900, 0.95)), (b3 - 0.1, (560, 900, 0.95)), (b3 + 0.6, (560, 950, 1.2)), (b3 + 1.1, (560, 850, 1.15)), (b3b, (590, 560, 1.12)), (S('e1'), (590, 540, 1.12))]), 540, 1100)
        cam.x += xx - X0
        hold = ramp(t, b1 + 0.1, 0.3) * (1 - ramp(t, b3b - 0.15, 0.15))
        g.update(x=xx + 60 * rise, y=y, ang=-0.32 * math.sin(math.pi * rise) - 0.05 * rise, phase=t * (5 + 5 * (0 < rise < 1)), amp=0.45 + 0.5 * math.sin(math.pi * rise), puffed=hold, worry=0.9 * ramp(t, b1, 0.2) * (1 - ramp(t, b3 + 0.3, 0.3)), look=(0.1, -0.9) if b1b < t < b3 + 0.4 else (0, 0),
                 blink=max(hit(t, b2 + 1.0, 0.25), 0.95 * hit(t, b3b + 0.05, 1.0)), smile=1.0, squash=0.5 * hit(t, b3b - 0.1, 0.35))
        top.append(lambda: bubbles(img, cam, *snout(g), t, ramp(t, b1, 0.2) * (1 - rise), 9, 9, 24))
        top.append(lambda: qmark(img, cam, xx - 190, 830, t - b2))
        hx, hy = blowhole(g)
        top.append(lambda: burst(img, cam, hx, hy, (t - b3 - 0.45) / 0.6, 11, 150, 7))
        top.append(lambda: spout(img, cam, hx, hy, t, b3b))
        top.append(lambda: spout(img, cam, hx, hy, t, E_('b3', 1) + 0.25, 0.9))
    elif t < S('s1'):                                                # ---- in the dark: click
        e1, e1b, e2, e2b, e3, e3b = A('e1'), A('e1', 1), A('e2'), A('e2', 1), A('e3'), A('e3', 1)
        DX, DY = DEEP
        go = ramp(t, e3b + 0.35 * (E_('e3', 1) - e3b), max(1.6, S('s1') - e3b - 1.0))
        x, y = lerp(DX, ROCK[0] + 470, go), DY - 660 * math.sin(math.pi * clamp(go * 1.05)) ** 0.8 * (1 - 0.35 * go)
        cam = Cam(*keys(t, [(S('e1'), (DX + 130, DY - 60, 1.05)), (e2 - 0.1, (DX + 130, DY - 60, 1.05)), (e2 + 0.7, (DX + 250, DY - 80, 0.86)), (e3b, (DX + 250, DY - 80, 0.86)), (e3b + 0.6, (DX + 420, DY - 190, 0.8)), (S('s1'), (ROCK[0] + 190, DY - 190, 0.8))]), 540, 1060)
        dark = 1.0
        an = 0.0
        if 0 < go < 1:
            y2 = lambda u: DY - 660 * math.sin(math.pi * clamp(u * 1.05)) ** 0.8 * (1 - 0.35 * u)
            an = 0.7 * math.atan2(y2(min(1, go + 0.03)) - y2(max(0, go - 0.03)), 0.06 * (ROCK[0] + 470 - DX))
        g.update(x=x, y=y + 8 * math.sin(t * 2), ang=an, phase=t * (3 + 5 * (0 < go < 1)), amp=0.3 + 0.6 * (0 < go < 1), worry=0.8 * (1 - ramp(t, e2, 0.3)), look=(0.6 * math.sin(t * 2.4), 0.1) if t < e2 else (0.8, 0), smile=0.3 if t < e2 else 1.0, blink=max(hit(t, e1 + 1.6, 0.3), hit(t, e2b + 1.0, 0.25)))
        nx, ny = snout(g)
        hitx = ROCK[0] - 300
        d3 = (E_('e3') - e3) / 3
        clicks = [e2 + 0.75, E_('e2') + 0.25] + [e3 + d3 * i for i in range(3)]
        lit = 0.0
        for i, a in enumerate(clicks):
            if a < t:
                g['open'] = max(g.get('open', 0), 0.6 * hit(t, a, 0.3))
            if i == 0 or i >= 2:
                top.append(lambda a=a, i=i: arcs(img, cam, nx, ny, 0.02, a, t, hitx - nx, n=3 if i < 2 else 2, d=0.8 if i < 2 else 0.6))
            hitat = (e2b + 0.1) if i == 0 else a + 0.55
            if i != 1:
                top.append(lambda a=hitat, i=i: arcs(img, cam, nx, ny, 0.02, a, t, hitx - nx, col='#7fe9ff', n=3 if i < 2 else 2, d=0.9 if i < 2 else 0.6, back=True))
                lit = max(lit, 0.75 * hit(t, hitat - 0.25, 1.3))
        lit = max(lit, ramp(t, e3b - 0.15, 0.3))
        glow = [(*cam.pt(g['x'] + 40, g['y']), 330 * cam.z)] + ([(*cam.pt(lerp(hitx, ROCK[0], lit), lerp(DY, ROCK[1] - 30, lit)), 480 * cam.z * lit)] if lit > 0.05 else [])
        top.append(lambda: qmark(img, cam, DX + 420, DY - 270, t - E_('e1', 1) + 0.5))
        top.append(lambda: burst(img, cam, ROCK[0], ROCK[1] - 100, (t - e3b) / 0.7, 14, 430, 15))
    elif t < S('s2'):                                                # ---- sleepy
        s1 = A('s1')
        cam = Cam(*keys(t, [(S('s1'), (NAP + 40, 900, 1.0)), (S('s2'), (NAP + 40, 900, 1.12))]), 540, 1080)
        doze = 0.62 + 0.3 * math.sin(t * 1.7)
        dusk = 0.45
        g.update(x=NAP, y=960 + 16 * math.sin(t * 1.4), ang=0.07 * math.sin(t * 1.1) + 0.05, phase=t * 2, amp=0.25, blink=clamp(doze), open=0.9 * hit(t, s1 + 0.5, 1.3), smile=0.5, look=(0, 0.4))
        top.append(lambda: zzz(img, cam, NAP + 90, 800, t, 0.9))
        top.append(lambda: qmark(img, cam, NAP - 200, 760, t - E_('s1') + 0.7))
    elif t < S('r1'):                                                # ---- half a nap, seen from the front
        s2, s2b, s2c = A('s2'), A('s2', 1), A('s2', 2)
        cam = Cam(NAP, 1000, lerp(1.0, 1.06, ramp(t, S('s2'), 5)), 540, 1060)
        dusk = 0.45
        nap = ramp(t, s2 + 0.9, 0.5)
        shut = max(ramp(t, s2 + 1.0, 0.3), 0.0)
        wink = hit(t, s2c + 1.2, 0.5)
        face = dict(x=NAP, y=1040 + 12 * math.sin(t * 1.5), s=1.16, t=t, blink=(shut, hit(t, s2 + 0.5, 0.25) if t < s2b else 0.0), brain=after(t, s2 + 0.25, 0.5) * (1 - ramp(t, s2c - 0.2, 0.3)), nap=nap, look=(0, 0), ang=0.04 * math.sin(t * 1.3) + 0.08 * wink)
        top.append(lambda: zzz(img, cam, NAP - 150, 800, t, nap))
        top.append(lambda: burst(img, cam, NAP + 135, 1062, (t - lerp(s2b, E_('s2', 1), 0.55)) / 0.6, 9, 110, 8))
    elif t < S('h1'):                                                # ---- everything he has now
        r, r2 = [A('r1', i) for i in range(4)], A('r2')
        cam = Cam(LEAP + 30, 800, lerp(1.04, 1.12, ramp(t, S('r1'), 6)), 540, 1080)
        _, rayu = kit.cheer(t, r2, S('h1'))
        sw = hit(t, r[0], 1.2)
        g.update(x=LEAP, y=870 + 12 * math.sin(t * 2), phase=t * 4, amp=0.4 + 0.6 * sw, look=(0, 0), smile=1, blink=ramp(t, r[3] + 0.1, 0.2) * (1 - ramp(t, r2 - 0.3, 0.2)))
        lp = (t - r2 - 0.15) / 1.5
        if 0 < lp < 1:                                               # a big jump out of the water
            g.update(x=LEAP + 260 * (lp - 0.5) * math.sin(math.pi * lp), y=870 - 340 * math.sin(math.pi * lp), ang=-0.95 * math.cos(math.pi * lp) * math.sin(math.pi * lp) ** 0.4, phase=t * 9, amp=0.6, open=0.6)
        elif lp >= 1:
            g.update(open=0.5 * (1 - ramp(t, S('h1') - 0.6, 0.4)))
        hx, hy = blowhole(g)
        top.append(lambda: burst(img, cam, LEAP - 250, 870, (t - r[0] - 0.1) / 0.6, 11, 180, 1))
        top.append(lambda: spout(img, cam, hx, hy, t, r[1] + 0.05, 0.9))
        top.append(lambda: arcs(img, cam, *snout(g), 0.02, r[2] + 0.05, t, 330, d=0.8))
        top.append(lambda: zzz(img, cam, LEAP + 90, 740, t, ramp(t, r[3], 0.2) * (1 - ramp(t, r2 - 0.3, 0.2))))
        top.append(lambda: splash(img, cam, LEAP - 60, t, r2 + 0.15 + 1.5 * 0.17))
        top.append(lambda: splash(img, cam, LEAP + 60, t, r2 + 0.15 + 1.5 * 0.83))
        top.append(lambda: kit.confetti(img, t - r2, ramp(t, S('h1') - 0.3, 0.5)))
    else:                                                            # ---- heart to heart: somebody calls his name
        h1, h2, h2b, h2c = A('h1'), A('h2'), A('h2', 1), A('h2', 2)
        cam = Cam(*keys(t, [(S('h1'), (LEAP + 30, 830, 1.05)), (h2 - 0.3, (LEAP + 30, 830, 1.08)), (h2 + 1.0, (LEAP + 60, 830, 1.0)), (h2b + 1.0, (LEAP + 80, 830, 0.92)), (h2c + 1.0, (LEAP + 60, 850, 0.95)), (TOTAL - 1.4, (LEAP + 110, 860, 0.98))]), 540, 1080)
        dusk = ramp(t, h1 - 0.2, 2.2)
        dl = ramp(t, h2 + 0.9, 0.3) * (1 - ramp(t, h2b - 0.3, 0.3))
        call = ramp(t, h2b + 0.6 * (E_('h2', 1) - h2b), 0.4) * (1 - ramp(t, h2c + 0.1, 0.5))
        come = ramp(t, h2c - 0.4, 2.0)
        lost = ramp(t, h2b, 0.4) * (1 - ramp(t, h2c - 0.6, 0.4))
        near = ramp(t, h2c + 1.3, 0.8)
        g.update(x=LEAP - 90 * near, y=900 + 70 * near + 13 * math.sin(t * 1.5), s=lerp(0.95, 0.82, ramp(t, h2, 1.0)), phase=t * 2.6, amp=0.35, look=(0, 0) if t < h2b else (0.9, -0.1), smile=1 - 0.7 * lost, worry=0.7 * lost, open=0.35 * dl, blink=clamp(hit(t, h1 + 1.5, 0.35) + hit(t, h2 + 0.4, 0.3) + 0.97 * near), ang=-0.05 * near)
        if come > 0:
            mum = dict(t=t, x=lerp(LEAP + 1200, LEAP + 260, come), y=lerp(800, 752, come) + 13 * math.sin(t * 1.5 + 0.7), s=1.12, face=-1, phase=t * (6 - 3.4 * come), amp=0.9 - 0.5 * come, skin='#3f76b8', smile=1, ang=0.07 * near, blink=clamp(0.97 * near), look=(0, 0.4), **FRIEND)
            others.append(mum)
        top.append(lambda: notes(img, cam, snout(g)[0] + 26, snout(g)[1] - 10, t, dl))
        top.append(lambda: notes(img, cam, LEAP + 620, 800, t, call, '#ffb3d0', -1))
        if near > 0.3:
            top.append(lambda: heart(img, cam, LEAP - 110, 730 - 14 * math.sin(t * 2), pop((near - 0.3) / 0.7) * (1 + 0.05 * math.sin(t * 5))))

    WORLD.onto(img, cam)
    kit.rays(img, 540, 900, t, rayu)
    for o in others:
        k = Clay(cam)
        dolphin(k, **o)
        k.onto(img, 0.12)
    k = Clay(cam)
    if face:
        front(k, **face)
    else:
        dolphin(k, **g)
    k.onto(img, 0.16)
    top_of_sea(img, cam, t)
    if dark:
        cv2.convertScaleAbs(img, img, 0.95, 0)
        night(img, 1.06, glow)
        plankton(img, t)
    elif dusk:
        x, y = cam.pt(cam.x, 900)
        night(img, 0.6 * dusk, [(x, y, 470 * cam.z)])
        yy = int(max(0, cam.pt(0, SEA)[1]))
        sky = img[yy:].copy()
        kit.stars(img, t, dusk, max(60, yy - 30))
        img[yy:] = sky
    for f in top:
        f()
    kit.iris(img, t, S('e1'))
    kit.iris(img, t, S('s1'))
    kit.iris(img, t, S('s2'))
    kit.iris(img, t, S('r1'))
    kit.iris(img, t, S('h1'))
    return img


def plankton(img, t):
    """Tiny lights in the dark water."""
    r = random.Random(2)
    with Flat(img) as c:
        for i in range(46):
            x, y = (r.uniform(0, W) + 14 * t * r.uniform(-1, 1)) % W, r.uniform(420, H) + 18 * math.sin(t * 0.8 + i)
            b = 0.3 + 0.7 * (0.5 + 0.5 * math.sin(t * r.uniform(0.8, 2) + i))
            blob(c, x, y, 5, 5)
            fill(c, '#9fe8ff', 0.6 * b)


def heart(img, cam, x, y, u):
    if u < 0.02:
        return
    with Flat(img, cam) as c:
        c.translate(x, y)
        c.scale(u, u)
        c.move_to(0, 44)
        c.curve_to(-78, -10, -50, -66, 0, -30)
        c.curve_to(50, -66, 78, -10, 0, 44)
        c.close_path()
        fill(c, '#ff6f91')


# ------------------------------------------------------------------ sound
def cues():
    return (('twist', 0.1, S('intro') - 0.1), ('playful', S('t1') + 0.3, A('f2', 1)), ('discovery', A('f3') + 0.6, A('f4', 2)),
            ('reveal', A('e3', 1) - 0.1, S('s1')), ('triumph', A('r2'), S('h1')), ('wise', S('h1') + 0.1, TOTAL))


def fx():
    e3, r2 = A('e3'), A('r2')
    d3 = (E_('e3') - e3) / 3
    return [(0.3, 'splash'), (A('t1') - 0.1, 'pop'), (A('f2') - 0.05, 'pop'), (A('f2', 1) - 0.1, 'whir'), (A('f3') + 0.7, 'sparkle'), (E_('f3') - 0.7, 'boing'), (A('f4') + 0.1, 'whoosh'), (A('f4', 1) + 0.1, 'whoosh'),
            (A('b1') + 0.1, 'gulp'), (A('b3') + 0.4, 'pop'), (A('b3', 1) + 0.02, 'whoosh'), (E_('b3', 1) + 0.25, 'whoosh'), (A('e2') + 0.75, 'click'), (A('e2', 1) + 0.9, 'click'), (e3 + 0.02, 'click'), (e3 + d3, 'click'), (e3 + 2 * d3, 'click'),
            (E_('e3', 1) - 0.2, 'whoosh'), (A('s2') + 0.25, 'pop'), (A('r1') + 0.1, 'whoosh'), (A('r1', 1) + 0.05, 'whoosh'), (A('r1', 2) + 0.05, 'click'), (r2 + 0.35, 'splash'), (r2 + 1.4, 'splash'),
            (A('h2') + 1.0, 'slide_up'), (A('h2', 1) + 0.6 * (E_('h2', 1) - A('h2', 1)), 'slide_up')]
