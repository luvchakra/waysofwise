"""The penguin: scenes and sound. Words are in script_penguin.py, the characters in penguin_cast.py."""
import math
import random
import cairo
import numpy as np
import kit
from kit import (A, E_, S, B, SC, TOTAL, W, H, Cam, Clay, Flat, blob, fill, stroke, lerp, clamp, pop, mix, ramp, keys, hit, after,
                 big_words, burst, night, qmark)
from cast_kit import vgrad
from penguin_cast import penguin, egg, fish

GY = 1330                                  # the top of the ice
X0 = 430
HOLE = (800, 1130)                         # the hole in the ice
DEEP = 1590                                # where the ice ends and the sea begins
XW = 2050                                  # where he starts to walk home
XE = 3700                                  # home: the egg
XH = 4700                                  # where they all stand together
SEA = '#1c7fb8'


def paint(c):
    x0, x1 = -1000, 5600
    vgrad(c, -900, GY, (0, '#5aa6dc'), (0.5, '#9fd3ef'), (0.85, '#dff1f7'), (1, '#f6f4ee'))
    c.paint()
    r = random.Random(5)
    for layer, (col, col2, hh) in enumerate((('#c3dfee', '#a9cfe4', 300), ('#d9edf6', '#bcdcec', 190))):       # icebergs
        x = x0
        while x < x1:
            w, h = r.uniform(260, 520), hh * r.uniform(0.6, 1.1)
            c.move_to(x, GY)
            c.line_to(x + w * 0.2, GY - h * 0.75)
            c.line_to(x + w * 0.42, GY - h)
            c.line_to(x + w * 0.7, GY - h * 0.6)
            c.line_to(x + w, GY)
            c.close_path()
            fill(c, col)
            c.move_to(x + w * 0.42, GY - h)
            c.line_to(x + w * 0.7, GY - h * 0.6)
            c.line_to(x + w, GY)
            c.line_to(x + w * 0.5, GY)
            c.close_path()
            fill(c, col2)
            x += w * r.uniform(0.7, 1.5)
    c.rectangle(x0, GY, x1 - x0, 2000)                              # the sea, under the ice
    vgrad(c, GY, 2900, (0, '#3aa8d8'), (0.3, '#1f84bd'), (1, '#0d3f74'))
    c.fill()
    for i in range(14):                                             # light that comes down through the hole
        a = r.uniform(-0.5, 0.5)
        xm = (HOLE[0] + HOLE[1]) / 2
        c.move_to(xm - 60 + i * 9, GY + 40)
        c.line_to(xm + a * 1500 - 60, 2900)
        c.line_to(xm + a * 1500 + 60, 2900)
        c.close_path()
        fill(c, '#bff0ff', 0.055)
    for a, b in ((x0, HOLE[0]), (HOLE[1], x1)):                      # the ice
        c.move_to(a, GY + 14)
        c.line_to(b + (24 if b == HOLE[0] else 0), GY + 14)
        c.line_to(b + (6 if b == HOLE[0] else 0), DEEP - 60)
        n = max(3, int((b - a) / 90))
        for i in range(n + 1):
            x = lerp(b, a, i / n)
            c.line_to(x, DEEP + 46 * math.sin(i * 1.7) + 26 * (i % 2))
        c.close_path()
        vgrad(c, GY, DEEP + 40, (0, '#e8f7fd'), (0.25, '#bfe6f6'), (1, '#7cc6e6'))
        c.fill()
        for i in range(int((b - a) / 130)):
            x, y = r.uniform(a + 40, b - 120), r.uniform(GY + 90, DEEP - 40)
            stroke(c, [(x, y), (x + r.uniform(30, 80), y - r.uniform(20, 60))], 7, '#ffffff', 0.5)
    for a, b in ((x0, HOLE[0] + 26), (HOLE[1] - 26, x1)):            # the snow on top
        c.move_to(a, GY + 46)
        for i in range(int((b - a) / 20) + 1):
            x = a + i * 20
            c.line_to(x, GY - 10 - 7 * math.sin(x / 90) - 5 * math.sin(x / 37))
        c.line_to(b, GY + 34)
        for i in range(int((b - a) / 20), -1, -1):
            x = a + i * 20
            c.line_to(x, GY + 44 + 14 * math.sin(x / 60))
        c.close_path()
        fill(c, '#ffffff')


WORLD = kit.Backdrop(-1000, -900, 6600, 3800, paint)


def snow(img, t, u, seed=12):
    """Wind and snow from the right."""
    if u < 0.02:
        return
    r = random.Random(seed)
    with Flat(img) as c:
        for i in range(int(150 * u)):
            sp, q = r.uniform(500, 1300), r.uniform(4, 11)
            x = (r.uniform(0, W + 200) - sp * t) % (W + 200) - 100
            y = (r.uniform(0, H + 100) + 260 * t * r.uniform(0.6, 1.2)) % (H + 100) - 50
            blob(c, x, y, q * 1.5, q)
            fill(c, '#ffffff', 0.85)
        for i in range(5):
            y = 280 + i * 330 + 50 * math.sin(t * 1.3 + i)
            x = 1500 - (t * 850 + i * 420) % 2400
            stroke(c, [(x, y), (x + 210, y - 60), (x + 420, y + 50), (x + 640, y - 10)], 11, '#ffffff', 0.42 * u, curve=True)


def shoal(img, cam, t, scare=0.0):
    k = Clay(cam)
    for i, (dx, dy, s, col) in enumerate(((0, 0, 0.8, '#ffb04a'), (150, 90, 0.66, '#ff7d95'), (-120, 130, 0.7, '#ffd23f'), (60, 230, 0.6, '#8be07a'), (260, -20, 0.6, '#ffb04a'))):
        x = 560 + dx + 190 * math.sin(t * 0.6 + i * 0.8) + 900 * scare
        f = 1 if math.cos(t * 0.6 + i * 0.8) > 0 or scare else -1
        fish(k, x, 1800 + dy + 14 * math.sin(t * 2 + i), s, t, f, col, i)
    k.onto(img, 0)


def bubbles(img, cam, x, y, t, n=16, seed=3):
    r = random.Random(seed)
    with Flat(img, cam) as c:
        for i in range(n):
            v = (t * r.uniform(0.6, 1.1) + r.random()) % 1
            q = r.uniform(6, 15)
            c.new_sub_path()
            c.arc(x + r.uniform(-60, 60) - 90 * v, y - 170 * v + r.uniform(-50, 50), q, 0, 7)
            c.set_source_rgba(0.85, 0.97, 1, 0.75 * math.sin(math.pi * v))
            c.set_line_width(5)
            c.stroke()


def splash(img, cam, x, y, t, a, seed=5):
    v = (t - a) / 0.9
    if not 0 < v < 1:
        return
    r = random.Random(seed)
    with Flat(img, cam) as c:
        for i in range(44):
            vx, vy, q = r.uniform(-330, 330), r.uniform(-900, -350), r.uniform(8, 20)
            blob(c, x + vx * v, y + vy * v + 950 * v * v, q, q * 1.2)
            fill(c, r.choice(['#7fd3ff', '#d9f5ff', '#ffffff']), 1 - v * v)


def spray(img, cam, x, y, t, u):
    """Snow that flies up behind him as he slides."""
    r = random.Random(8)
    with Flat(img, cam) as c:
        for i in range(46):
            v = (t * r.uniform(1.6, 2.6) + r.random()) % 1
            q = r.uniform(7, 19) * (1 - 0.6 * v)
            blob(c, x - 60 - 380 * v * r.uniform(0.5, 1), y - 150 * r.uniform(0.2, 1) * math.sin(math.pi * v * 0.8) + 6, q, q)
            fill(c, '#ffffff', 0.9 * u * (1 - v))


def built(t):
    f3, n3, r2 = A('f3'), A('n3'), A('r2')
    return dict(coat=after(t, f3 + 0.8, 0.6), rows=ramp(t, f3 + 0.8, 1.6), c_body=ramp(t, f3 + 0.7, 0.8), flip=after(t, n3 + 0.7, 0.6), c_flip=ramp(t, n3 + 0.6, 0.6), c_head=ramp(t, r2 - 0.1, 0.7))


def frame(t):
    img = np.empty((H, W, 3), np.uint8)
    g = dict(t=t, x=X0, y=GY, **built(t))
    cam = Cam(520, 1010, 0.98, 540, 1040)
    top, front, dusk, rayu, wind, sea_t, scare, nest, extra = [], [], 0.0, 0.0, 0.0, True, 0.0, None, []
    under = False
    if t < S('intro'):                                               # ---- cold open and cliffhanger
        c1, c1b, c2, c3 = A('c1'), A('c1', 1), A('c2'), A('cliffhanger')
        cx, cy, z = keys(t, [(0, (X0 + 20, 1030, 1.15)), (c1b - 0.3, (X0 + 20, 1030, 1.15)), (c1b + 0.3, (X0, 1090, 1.5)), (E_('c1', 1), (X0, 1090, 1.5)), (c2 + 0.7, (520, 1000, 0.95)), (c3 - 0.2, (520, 1000, 0.95)), (c3 + 1.2, (X0 + 10, 960, 1.4))])
        cam = Cam(cx, cy, z, 540, 1040)
        wind = lerp(0.55, 1, ramp(t, c2 - 0.3, 0.8))
        ic = 0.55 * ramp(t, c3 - 0.1, 2.0)
        g.update(shiver=1, knock=1.0, worry=0.95, smile=-0.8, hug=0.75, open=0.35 * (0.5 + 0.5 * math.sin(t * 40)) * hit(t, c1 - 0.2, 1.4), ang=-0.05 * ramp(t, c2, 0.5), look=(0.5 * ramp(t, c2, 0.4) * (1 - ramp(t, c3, 0.3)), 0.4 if t < c2 else 0), frozen=ic,
                 blink=max(hit(t, c1 + 1.4, 0.25), hit(t, c2 + 2.0, 0.25)))
    elif t < S('f1'):                                                # ---- title
        u = t - A('t1')
        cam = Cam(X0 + 40, 1010, lerp(0.98, 1.08, ramp(t, S('t1') + 0.3, S('f1') - S('t1') - 0.3)), 540, 1100)
        wv = ramp(t, A('t1') + 0.6, 0.3) * (1 - ramp(t, S('f1') - 0.45, 0.35))
        g.update(squash=0.8 * math.sin(max(0, u) * 9) * math.exp(-max(0, u) * 3), smile=0.9, arms=(0.15, wv * (1.7 + 0.3 * math.sin(t * 12))))
        wind = 0.2
        if u > -0.15:
            top.append(lambda: big_words(img, SC.TITLE, u + 0.15, 345, [70, 128], ['#ffffff', '#ffd23f']))
    elif t < S('f3'):                                                # ---- nothing on; the jumper
        f1, q, f2, f2b, f2c = A('f1'), A('f1', 1), A('f2'), A('f2', 1), A('f2', 2)
        cx, cy, z = keys(t, [(S('f1'), (X0 + 40, 1010, 1.05)), (f1 + 0.8, (X0 + 20, 1040, 1.3)), (S('f3'), (X0 + 20, 1040, 1.3))])
        cam = Cam(cx, cy, z, 540, 1060)
        on = after(t, f2 - 0.05, 0.45) * (1 - ramp(t, S('f3') - 0.3, 0.25))
        fz = ramp(t, f2b - 0.4, 0.8) * (1 - ramp(t, S('f3') - 0.3, 0.25))
        wind = 0.25 + 0.6 * ramp(t, f2b - 0.5, 0.4) * (1 - ramp(t, S('f3') - 0.4, 0.3))
        stiff = ramp(t, f2c - 0.1, 0.2)
        g.update(jumper=on, frozen=fz, shiver=0.5 * (1 - ramp(t, f2 - 0.2, 0.2)) + 0.0, worry=max(0.5 * (1 - ramp(t, f2 - 0.2, 0.2)), ramp(t, f2b - 0.1, 0.2)), smile=lerp(lerp(-0.4, 1, ramp(t, f2, 0.2)), -0.8, ramp(t, f2b - 0.1, 0.2)),
                 arms=(0.1 + 1.25 * fz, 0.1 + 1.25 * fz), ang=0.10 * math.sin(t * 5) * stiff, open=0.5 * hit(t, f2b, 0.8), look=(0, 0.8) if t < q or f2 < t < f2b else (0, -0.3))
        top.append(lambda: qmark(img, cam, X0, 700, t - q))
        top.append(lambda: burst(img, cam, X0, GY - 220, (t - f2b + 0.1) / 0.6, 14, 330, 4, ('#e9f9ff', '#bfe9ff', '#ffffff')))
    elif t < S('n1'):                                                # ---- the coat of feathers, the hug
        f3, f3b, f4 = A('f3'), A('f3', 1), A('f4')
        cx, cy, z = keys(t, [(S('f3'), (X0 + 20, 1040, 1.3)), (f3 + 0.9, (X0, GY - 260, 1.6)), (f3b - 0.2, (X0, GY - 260, 1.6)), (f3b + 0.9, (X0, GY - 280, 1.9)), (E_('f3', 1), (X0, GY - 280, 1.9)), (f4 + 0.6, (X0 + 20, 1040, 1.25))])
        cam = Cam(cx, cy, z, 540, 1090)
        wind = 0.25 + 0.75 * ramp(t, f3b, 0.5) * (1 - ramp(t, f4, 0.4))
        hg = ramp(t, f4 + 0.5, 0.35) * (1 - ramp(t, S('n1') - 0.4, 0.3))
        g.update(smile=0.95, hug=hg * (1 + 0.08 * math.sin(t * 6)) if hg > 0.02 else 0.0, ang=0.05 * math.sin(t * 2.6) * hg, blink=0.95 * hg * (1 if t > f4 + 0.8 else 0), arms=(0.35 * hit(t, f3 + 1.0, 1.6),) * 2, look=(0, 0.7) if t < f3b else (0, 0))
        top.append(lambda: burst(img, cam, X0, GY - 230, (t - f3 - 0.85) / 0.7, 14, 260, 5))
    elif t < S('s1'):                                                # ---- hungry; flippers; the dive
        n1, n1b, n2, n3, n3b, n4 = A('n1'), A('n1', 1), A('n2'), A('n3'), A('n3', 1), A('n4')
        d3 = E_('n3', 1) - n3b
        jump = n3b + 0.72 * d3 - 0.25                                # one, two, three, splash!
        hx = (HOLE[0] + HOLE[1]) / 2
        land = jump + 0.55
        cx, cy, z = keys(t, [(S('n1'), (X0 + 20, 1040, 1.2)), (n1b - 0.2, (X0 + 40, 1060, 1.2)), (n1b + 1.0, (650, 1310, 0.9)), (n2 + 1.2, (650, 1310, 0.9)), (n3 - 0.1, (620, 1240, 0.95)), (n3 + 0.7, (560, 1150, 1.1)), (n3b, (720, 1240, 0.95)), (land, (820, 1360, 0.95)), (n4 + 0.4, (900, 1930, 0.92)), (S('s1'), (1500, 1960, 0.92))])
        cam = Cam(cx, cy, z, 540, 1040)
        wind = 0.2 * (1 - ramp(t, jump, 0.5))
        tum = max(hit(t, n1 + 0.2, 0.5), hit(t, n1 + 0.9, 0.5))
        xs = keys(t, [(n3b - 0.1, X0), (jump - 0.1, 690)])
        g.update(x=xs, gait=1.0 if n3b - 0.1 < t < jump - 0.15 else 0.0, dist=xs, stride=110.0, squash=0.25 * tum + 0.5 * hit(t, jump - 0.25, 0.3), arms=(0.2 + 0.3 * abs(math.sin(t * 8)) * ramp(t, n3 + 0.8, 0.2),) * 2, smile=0.6 if t > n3 else -0.2, worry=0.5 * ramp(t, n1b, 0.3) * (1 - ramp(t, n3, 0.3)),
                 look=(0.2, 0.9) if t < n1b else (0.7, 0.8) if t < n3 else (0.4, 0.2))
        if jump < t:
            v = (t - jump) / 0.55
            if v < 1:                                                # in the air, over the hole
                g.update(x=lerp(690, hx, v), y=GY - 330 * 4 * v * (1 - v) * 0.8, ang=2.7 * v * v, upright=2.2 * v * v, arms=(1.3, 1.3), gait=0)
            else:                                                    # flying under water
                w = t - land
                x = hx + 300 * w - 60 * math.exp(-w * 2)
                y = lerp(GY + 260, 1980, ramp(w, 0, 1.3)) + 60 * math.sin(w * 1.6)
                an = lerp(2.5, 1.42, ramp(w, 0.1, 0.9)) + 0.16 * math.cos(w * 1.6)
                f = math.sin(w * 11)
                g.update(x=x - 200 * 1.1 * math.sin(an), y=y + 200 * 1.1 * math.cos(an), s=1.1, ang=an, upright=an - 0.25, arms=(0.5 + 0.9 * f, 0.5 + 0.9 * f), side=1.0, kick=1.0, gait=0, look=(0.6, 0.1), open=0.35 * hit(t, n4 + 0.3, 1.2), smile=1)
                under = True
                cam = Cam(lerp(cx, x + 60, ramp(w, 0.2, 1.2)), cy, z, 540, 1040)
                scare = ramp(w, 0.1, 1.6)
                top.append(lambda: bubbles(img, cam, x - 230, y + 10, t, 22))
        top.append(lambda: splash(img, cam, hx, GY + 40, t, land - 0.08))
        top.append(lambda: qmark(img, cam, X0 + 270, 880, t - n2))
        for s in (-1, 1):
            top.append(lambda s=s: burst(img, cam, X0 + s * 160, GY - 250, (t - n3 - 0.75) / 0.7, 10, 150, 6 + s))
    elif t < S('g1'):                                                # ---- the long way home, on his tummy
        s1, s1b, s2, s2b = A('s1'), A('s1', 1), A('s2'), A('s2', 1)
        flop = ramp(t, s2 + 0.45, 0.4)
        w = max(0.0, t - s2b + 0.1)
        x = XW + 70 * max(0, t - S('s1')) if t < s2 else XW + 70 * (s2 - S('s1')) + 90 * flop + 760 * w * ramp(w, 0, 0.5)
        cx, cy, z = keys(t, [(S('s1'), (260, 1000, 0.85)), (s1b, (200, 1020, 0.95)), (s1b + 0.9, (40, GY - 170, 1.35)), (s2 - 0.1, (40, GY - 170, 1.35)), (s2 + 0.6, (130, 1050, 1.0)), (s2b + 0.8, (170, 1050, 0.92)), (S('g1'), (110, 1050, 0.92))])
        cam = Cam(x + cx, cy, z, 540, 1080)
        an = 1.5 * flop
        g.update(x=x - 250 * math.sin(an) * flop * 0.4, y=GY - 118 * flop - 130 * hit(t, s2 + 0.4, 0.45) + 5 * math.sin(t * 31) * min(1, w * 2), ang=an, upright=an, gait=1.0 if t < s2 else 0.0, dist=x, stride=76.0, arms=(0.15, 0.15) if t < s2 else (0.35 + 0.2 * math.sin(t * 9), 0.35 + 0.2 * math.sin(t * 9)),
                 smile=1 if t > s2 else 0.1, open=0.85 * ramp(t, s2b, 0.2), worry=0.6 * ramp(t, s1 + 0.4, 0.3) * (1 - ramp(t, s2, 0.3)), look=(0.6, 0.0) if t < s1b or t > s2 else (0, 0.9), side=1.0 if flop > 0.5 else 0.0, kick=0.6 * flop, blink=0.4 * ramp(t, s2b, 0.3))
        wind = 0.15 + 0.35 * min(1, w)
        if w > 0.05:
            top.append(lambda: spray(img, cam, x - 180, GY, t, min(1, w * 2)))
    elif t < S('r1'):                                                # ---- the egg
        g1, g1b, g2, g2b, w1, w1b = A('g1'), A('g1', 1), A('g2'), A('g2', 1), A('w1'), A('w1', 1)
        cx, cy, z = keys(t, [(S('g1'), (XE + 60, 1010, 1.0)), (g1 + 1.0, (XE + 60, 1010, 1.0)), (E_('g1') + 0.2, (XE + 130, GY - 190, 1.45)), (g2 - 0.1, (XE + 130, GY - 190, 1.45)), (g2 + 0.7, (XE, GY - 200, 1.5)), (w1 - 0.2, (XE, GY - 210, 1.6)), (w1b + 0.4, (XE, GY - 210, 1.6))])
        cam = Cam(cx, cy, z, 540, 1090)
        wind = 0.3
        hop = clamp((t - g2 + 0.15) / 0.5)                            # the egg rolls to him and hops onto his feet
        if hop < 1:
            ex = lerp(XE + 260, XE, hop)
            ey = GY - 110 * math.sin(math.pi * hop) - 14 * hop
            nest = (ex, ey, 0.06 * math.sin(t * 6) if hop == 0 else 0)
        ck = after(t, w1b - 0.45, 0.5)
        hatch = ramp(t, w1 - 0.1, 0.5)
        g.update(x=XE, egg=1.0 if hop >= 1 else 0.0, blanket=after(t, g2b - 0.1, 0.6), crack=hatch, chick=ck, look=(0.7, 0.8) if t < g2 else (0, 0.95), smile=0.95 if t < g1b or t > g2 else 0.0, worry=0.6 * ramp(t, g1b, 0.3) * (1 - ramp(t, g2, 0.3)), arms=(0.2 + 0.5 * hit(t, w1b - 0.4, 1.2),) * 2,
                 open=max(0.5 * hit(t, g1 + 1.4, 0.8), 0.6 * hit(t, w1, 0.9)), blink=max(hit(t, g1b + 1.0, 0.25), 0.9 * hit(t, w1b + 1.0, 0.7)), squash=0.4 * hit(t, g2 + 0.3, 0.3), ang=0.03 * math.sin(t * 2))
        top.append(lambda: qmark(img, cam, XE + 250, GY - 330, t - E_('g1', 1) + 0.6))
        top.append(lambda: burst(img, cam, XE, GY - 60, (t - g2 - 0.35) / 0.6, 11, 170, 7))
        top.append(lambda: burst(img, cam, XE, GY - 100, (t - w1b + 0.45) / 0.7, 14, 220, 8))
    elif t < S('h1'):                                                # ---- everything he has now
        r, r2 = [A('r1', i) for i in range(3)], A('r2')
        cam = Cam(XE + 10, 1000, lerp(1.0, 1.08, ramp(t, S('r1'), 6)), 540, 1070)
        joy, rayu = kit.cheer(t, r2, S('h1'))
        f = max(hit(t, r[1] - 0.05, 1.3), ramp(t, r2, 0.3) * (1 - ramp(t, S('h1') - 0.6, 0.5)))
        hold = ramp(t, r[2] + 0.4, 0.3)
        g.update(x=XE, smile=1, arms=(0.15 + f * (1.0 + 0.5 * math.sin(t * 13)),) * 2, egg=hold, chick=after(t, r[2] + 0.5, 0.5), blanket=after(t, r[2] + 0.4, 0.4), **joy)
        wind = 0.12
        top.append(lambda: burst(img, cam, XE, GY - 220, (t - r[0] - 0.1) / 0.6, 12, 230, 2))
        for s in (-1, 1):
            top.append(lambda s=s: burst(img, cam, XE + s * 190, GY - 260, (t - r[1] - 0.1) / 0.6, 9, 140, 3 + s))
        top.append(lambda: burst(img, cam, XE, GY - 80, (t - r[2] - 0.5) / 0.6, 11, 180, 13))
        top.append(lambda: kit.confetti(img, t - r2, ramp(t, S('h1') - 0.3, 0.5)))
    else:                                                            # ---- heart to heart: they all stand close
        h1, h2, h2b, h2c = A('h1'), A('h2'), A('h2', 1), A('h2', 2)
        cx, cy, z = keys(t, [(S('h1'), (XH, 990, 1.05)), (h2 - 0.4, (XH, 990, 1.0)), (h2 + 1.2, (XH, 1010, 0.8)), (h2b + 1.0, (XH, 1010, 0.8)), (TOTAL - 1.6, (XH, 1000, 1.2))])
        cam = Cam(cx, cy, z, 540, 1080)
        dusk = ramp(t, h1 - 0.2, 2.2)
        wind = lerp(0.15, 0.8, ramp(t, h2 - 0.6, 1.0)) * (1 - 0.6 * ramp(t, h2c, 1.5))
        near = ramp(t, h2 - 0.5, 1.8)
        come = ramp(t, h2c + 0.2, 0.6)
        sway = 0.035 * math.sin(t * 1.6)
        g.update(x=XH, chick=1.0, egg=1.0, blanket=1.0, smile=0.95, ang=sway, arms=(0.12 + 0.9 * come, 0.12 + 0.9 * come), blink=clamp(hit(t, h1 + 1.5, 0.35) + hit(t, h2 + 1.2, 0.5) + hit(t, h2c + 1.6, 0.4) + hit(t, TOTAL - 2.6, 0.5)), look=(0, 0) if t < h2 or t > h2c else (0.4 * math.sin(t), 0.2))
        turn = ramp(t, h2b, 2.0)                                      # they take turns: one walks to the middle, one goes out
        friends = [(-250, -34, 1.16, 0.9), (250, -34, 1.16, 1.7), (-460 + 290 * turn, -64, 1.04, 2.6), (120 + 290 * turn, -64, 1.04, 3.3)]
        for dx, dy, s, ph in sorted(friends, key=lambda f: f[1]):
            far = (1 - near) * 700 * (1 if dx > 0 else -1)
            walking = 0 < near < 1 or (0 < turn < 1 and dy < -50)
            extra.append(dict(t=t + ph, x=XH + dx + far, y=GY + dy, s=s, coat=1, rows=1, c_body=1, c_flip=1, c_head=1, flip=1, smile=0.8, ang=0.035 * math.sin(t * 1.6 + ph), gait=0.8 if walking else 0, dist=t * 90, stride=80.0, blink=1.0 if (t + ph * 1.7) % 3.4 < 0.16 or (dx < 0 and h2 + 1.5 < t < h2c) else 0.0,
                              look=(-0.5 if dx > 0 else 0.5, 0.1) if t < h2c else (0, 0)))

    WORLD.onto(img, cam)
    if t < S('s1'):
        shoal(img, cam, t, scare)
    kit.rays(img, 540, 900, t, rayu, '#fff3b0')
    for e in extra:
        k = Clay(cam)
        penguin(k, **e)
        k.onto(img, 0.3)
    k = Clay(cam)
    penguin(k, **g)
    k.onto(img, 0.12 if under else 0.3)
    if nest:
        k = Clay(cam)
        ex, ey, a = nest
        egg(k, lambda f: (lambda c: (c.translate(ex, ey), c.rotate(a), f(c))), 0, 0, 58)
        k.onto(img, 0.3)
    if dusk:
        night(img, 0.62 * dusk, [(*cam.pt(XH, GY - 260), 480 * cam.z)])
        kit.stars(img, t, dusk, 760)
        aurora(img, t, dusk)
    snow(img, t, wind)
    for f in top:
        f()
    kit.iris(img, t, S('s1'))
    kit.iris(img, t, S('g1'))
    kit.iris(img, t, S('h1'))
    return img


def aurora(img, t, u):
    """Green lights in the polar sky."""
    with Flat(img) as c:
        for j, (col, y0) in enumerate((('#6cf0b0', 250), ('#7fd8ff', 330))):
            for i in range(27):
                x = i * 42 - 20
                y = y0 + 46 * math.sin(x / 190 + t * 0.5 + j) + 20 * math.sin(x / 70 - t * 0.7)
                g = cairo.LinearGradient(0, y - 190, 0, y + 40)
                g.add_color_stop_rgba(0, *kit.rgb(col, 0))
                g.add_color_stop_rgba(0.8, *kit.rgb(col, 0.3 * u * (0.7 + 0.3 * math.sin(i * 0.9 + t * 1.4))))
                g.add_color_stop_rgba(1, *kit.rgb(col, 0))
                c.rectangle(x, y - 190, 42, 230)
                c.set_source(g)
                c.fill()


# ------------------------------------------------------------------ sound
def cues():
    return (('twist', 0.1, S('intro') - 0.1), ('playful', S('t1') + 0.3, A('f2', 1)), ('discovery', A('f3', 1) - 0.2, S('n1')),
            ('reveal', A('n3', 1) + 0.2, S('s1')), ('triumph', A('r2'), S('h1')), ('wise', S('h1') + 0.1, TOTAL))


def fx():
    d3 = E_('n3', 1) - A('n3', 1)
    return [(0.3, 'whoosh'), (A('c2') - 0.2, 'whoosh'), (E_('cliffhanger', 1) + 0.15, 'gulp'), (A('t1') - 0.1, 'pop'), (A('f2') - 0.05, 'pop'), (A('f2', 1) - 0.25, 'click'), (A('f3') + 0.8, 'sparkle'), (A('f3', 1) + 0.6, 'whoosh'),
            (A('n1') + 0.9, 'gulp'), (A('n3') + 0.75, 'boing'), (A('n3', 1) + 0.72 * d3 + 0.2, 'splash'), (E_('n4') + 0.1, 'sparkle'), (A('s2') + 0.8, 'thud'), (A('s2', 1) + 0.1, 'whoosh'), (E_('s2', 1) + 0.05, 'slide_up'),
            (A('g1') + 0.2, 'ding'), (A('g2') + 0.3, 'pop'), (A('w1') - 0.05, 'click'), (A('w1', 1) - 0.45, 'pop'), (A('w1', 1) - 0.3, 'birds'), (A('r1', 2) + 0.5, 'pop'), (A('r2') + 0.1, 'sparkle'), (A('h2') - 0.3, 'whoosh')]
