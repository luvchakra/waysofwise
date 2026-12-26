"""The woodpecker: scenes and sound. Words are in script_woodpecker.py, the characters in woodpecker_cast.py."""
import math
import random
import numpy as np
import kit
from kit import (A, E_, S, B, SC, TOTAL, W, H, Cam, Clay, Flat, blob, fill, stroke, lerp, clamp, pop, mix, ramp, keys, hit, after,
                 big_words, burst, night, qmark)
from cast_kit import vgrad, tuft
from woodpecker_cast import woodpecker, chick, grub, beak_tip

TX, TY = 680, 1090                         # the edge of the trunk, and where she holds on
BEAK = TY - 190 * 1.3                      # how high her beak taps
GX = TX + 262                              # the grub, deep inside
DOOR = (TX + 190, -190)                    # the little round door, higher up
UP = 60                                    # where she holds on beside the door


def paint(c):
    x0, x1, y0, y1 = -900, 2100, -1400, 2500
    vgrad(c, y0, y1, (0, '#8fd0ea'), (0.4, '#cdebd3'), (0.62, '#e4f2c4'), (1, '#a9d48a'))
    c.paint()
    r = random.Random(4)
    for col, w0, w1, n in (('#b9dcae', 40, 80, 11), ('#97c48f', 70, 120, 8)):                         # far trees
        for i in range(n):
            x, w = lerp(x0, x1, (i + r.uniform(0.1, 0.9)) / n), r.uniform(w0, w1)
            c.move_to(x - w / 2, y0)
            c.line_to(x + w / 2, y0)
            c.line_to(x + w * 0.7, y1)
            c.line_to(x - w * 0.7, y1)
            c.close_path()
            fill(c, col)
    for i in range(46):                                                                              # leaves far away
        tuft(c, r.uniform(x0, x1), r.uniform(y0, -350) if i % 3 else r.uniform(1750, 2500), r.uniform(70, 150), '#8fc583', '#a6d596', seed=i)
    for i in range(26):
        blob(c, r.uniform(x0, TX - 60), r.uniform(-900, 1700), *([r.uniform(12, 34)] * 2))
        fill(c, '#ffffff', 0.22)
    c.move_to(TX + 6, y0)                                                                            # her tree
    y = y0
    while y < y1:
        c.line_to(TX + 6 * math.sin(y / 130), y)
        y += 20
    c.line_to(1500, y1)
    c.line_to(1500, y0)
    c.close_path()
    fill(c, '#a87246')
    for i in range(170):                                                                             # bark
        x, y, n = r.uniform(TX + 30, 1480), r.uniform(y0, y1), r.uniform(40, 130)
        stroke(c, [(x, y), (x + r.uniform(-9, 9), y + n / 2), (x, y + n)], r.uniform(6, 13), r.choice(['#8f5d37', '#96643c', '#bb8455']), 0.75, curve=True)
    c.rectangle(TX - 8, y0, 34, y1 - y0)
    fill(c, '#c98f5f', 0.5)
    blob(c, *DOOR, 136, 140)                                                                         # the door of her home
    fill(c, '#c58a58')
    blob(c, *DOOR, 116, 120)
    fill(c, '#4d2c1c')


WORLD = kit.Backdrop(-900, -1400, 3000, 3900, paint)


def tunnel(img, cam, t, depth, room=1.0):
    """We can look into the wood: the grub's little room, and the hole that she has tapped (depth 0..1)."""
    with Flat(img, cam) as c:
        blob(c, GX + 6, BEAK, 122 * room, 82 * room)
        fill(c, '#e2b27c')
        blob(c, GX + 6, BEAK, 104 * room, 64 * room)
        fill(c, '#6b3f26')
        if depth > 0.01:
            x1 = lerp(TX, GX - 60, depth)
            stroke(c, [(TX - 6, BEAK), (x1, BEAK)], 70, '#e2b27c')
            stroke(c, [(TX - 6, BEAK), (x1, BEAK)], 46, '#6b3f26')


def chips(img, cam, t, ts):
    """Bits of wood that fly at every tap."""
    with Flat(img, cam) as c:
        for k, a in enumerate(ts):
            v = (t - a) / 0.6
            if 0 < v < 1:
                r = random.Random(k)
                for i in range(7):
                    vx, vy, q = r.uniform(-420, -90), r.uniform(-420, 60), r.uniform(7, 14)
                    c.save()
                    c.translate(TX - 8 + vx * v, BEAK + vy * v + 520 * v * v)
                    c.rotate(v * 9 + i)
                    c.rectangle(-q, -q * 0.5, q * 2, q)
                    fill(c, r.choice(['#f0c995', '#d9a066', '#ffe3b8']), 1 - v ** 3)
                    c.restore()


def feather(img, cam, t, u):
    """As light as a feather."""
    if u < 0.02:
        return
    with Flat(img, cam) as c:
        c.translate(250 + 46 * math.sin(t * 1.9), 760 + 34 * math.sin(t * 1.3) + 60 * (1 - u))
        c.rotate(0.5 * math.sin(t * 1.9) - 0.5)
        c.scale(min(1.05, u), min(1.05, u))
        c.move_to(0, -120)
        c.curve_to(64, -60, 54, 50, 0, 100)
        c.curve_to(-54, 50, -64, -60, 0, -120)
        c.close_path()
        fill(c, '#ffffff')
        for i in range(6):
            stroke(c, [(0, -70 + i * 28), (34, -92 + i * 28)], 5, '#cfe0ee')
            stroke(c, [(0, -70 + i * 28), (-34, -92 + i * 28)], 5, '#cfe0ee')
        stroke(c, [(0, -96), (0, 136)], 8, '#9fb4c8')


def even(b, i, n, lead=0.0):
    """n moments spread over a line of words."""
    a, e = A(b, i), E_(b, i)
    return [a + lead + (e - a - lead) * k / n for k in range(n)]


def taps():
    """Every moment her beak hits the tree."""
    b1, n1 = A('b1'), A('n1')
    d = max(0.9, E_('b1') - b1)
    return ([x + 0.12 for x in even('f4', 0, 4)] + [A('f4', 1) + 1.0 + 0.32 * k for k in range(int((S('n1') - A('f4', 1) - 1.3) / 0.32))]
            + [n1 + 0.55, n1 + 1.25, n1 + 1.95] + [b1 + 0.11 * k for k in range(int(d / 0.11))])


TAPS = taps()


def tapping(t):
    """(nod, how far back) while she taps; None when she does not."""
    nxt = [a for a in TAPS if a - 0.3 < t < a + 0.16]
    if not nxt:
        return None
    a = min(nxt, key=lambda q: abs(q - t))
    v = abs(t - a) / (0.16 if t > a else 0.22)
    v = min(1, v)
    return -0.34 * v, 20 * v


def built(t):
    f3, n3, n4, r2 = A('f3'), A('n3'), A('n4'), A('r2')
    return dict(beak=after(t, f3 + 0.8, 0.5) if t > f3 + 0.8 else 0.0, c_head=ramp(t, f3 + 0.9, 0.7), toes=after(t, n3 + 0.4, 0.5), tail=after(t, n4 + 0.35, 0.5), c_body=ramp(t, n4 + 0.4, 0.8), crest=after(t, r2 - 0.1, 0.5))


def depth_at(t):
    f4, b1 = A('f4'), A('b1')
    return keys(t, [(f4, 0.0), (S('n1'), 0.22), (b1, 0.3), (E_('b1'), 1.0)])


def frame(t):
    img = np.empty((H, W, 3), np.uint8)
    g = dict(t=t, x=TX, y=TY, **built(t))
    cam = Cam(600, 1000, 1.0, 540, 1010)
    top, dusk, rayu, eaten, room, pull = [], 0.0, 0.0, 0.0, 1.0, 0.0
    family = False
    tp = tapping(t)
    if tp:
        g.update(nod=tp[0], back=tp[1])
    if t < S('intro'):                                               # ---- cold open and cliffhanger
        c1, c1b, c2, c2b, c3 = A('c1'), A('c1', 1), A('c2'), A('c2', 1), A('cliffhanger')
        cx, cy, z = keys(t, [(0, (560, 960, 1.25)), (c2 - 0.1, (560, 960, 1.25)), (c2 + 0.8, (690, 930, 1.12)), (c3 - 0.2, (690, 930, 1.12)), (c3 + 1.2, (560, 930, 1.45))])
        cam = Cam(cx, cy, z, 540, 1040)
        bang = [c1 - 0.05, c1 + 0.75, c1b + 0.45, c1b + 1.1]
        w, fwd = 0.0, 0.0
        for a in bang:
            if t > a:
                w += math.sin((t - a) * 26) * math.exp(-(t - a) * 3.2)
            fwd = max(fwd, hit(t, a - 0.22, 0.44))
        g.update(nod=-0.32 + 0.36 * fwd, back=22 * (1 - fwd), bend=0.55 + 1.0 * w + 0.35 * ramp(t, c3 + 0.4, 1.5) + 0.12 * math.sin(t * 6), worry=0.9, look=(0.9, 0.1) if t < c3 else (0.1, 0.1), blink=max(hit(t, c2 + 0.9, 0.25), hit(t, c3 + 1.2, 0.25)), ang=-0.04 * fwd)
        room = 1 + 0.12 * hit(t, c2 + 0.8, 0.8)
        for k, a in enumerate(bang):
            top.append(lambda a=a, k=k: burst(img, cam, TX - 10, BEAK, (t - a) / 0.5, 8, 130, k))
    elif t < S('f1'):                                                # ---- title
        u = t - A('t1')
        cam = Cam(600, 1000, lerp(0.98, 1.08, ramp(t, S('t1') + 0.3, S('f1') - S('t1') - 0.3)), 540, 1060)
        wv = ramp(t, A('t1') + 0.6, 0.3) * (1 - ramp(t, S('f1') - 0.45, 0.35))
        g.update(squash=0.8 * math.sin(max(0, u) * 9) * math.exp(-max(0, u) * 3), bend=0.5 + 0.12 * math.sin(t * 5), look=(0, 0), wing=wv * (0.6 + 0.2 * math.sin(t * 12)))
        if u > -0.15:
            top.append(lambda: big_words(img, SC.TITLE, u + 0.15, 345, [70, 108], ['#ffffff', '#ffd23f']))
    elif t < S('f3'):                                                # ---- noodle beak; the hammer
        f1, q, f2, f2b, f2c = A('f1'), A('f1', 1), A('f2'), A('f2', 1), A('f2', 2)
        cam = Cam(*keys(t, [(S('f1'), (600, 1000, 1.05)), (f1 + 0.8, (600, 980, 1.25)), (S('f3'), (600, 1000, 1.2))]), 540, 1060)
        on = after(t, f2 - 0.05, 0.4) * (1 - ramp(t, S('f3') - 0.3, 0.25))
        heavy = ramp(t, f2b - 0.3, 0.35) * (1 - ramp(t, S('f3') - 0.35, 0.3))
        g.update(bend=(0.6 + 0.3 * math.sin(t * 7) * (t > f1)) * (1 - on), hammer=on, nod=lerp(-0.3, 0.75, heavy) - 0.25 * hit(t, f2 + 0.35, 0.6), back=lerp(14, 8, heavy), ang=-0.55 * heavy + 0.07 * math.sin(t * 5) * heavy, worry=max(0.6 * (1 - ramp(t, f2 - 0.2, 0.2)), heavy),
                 look=(0.8, 0.6) if t < q else (0, 0) if t < f2 or t > f2c else (0.9, 0.2), blink=max(hit(t, f1 + 0.6, 0.25), hit(t, f2c + 0.9, 0.25)), wing=0.5 * heavy * (0.6 + 0.4 * math.sin(t * 20)))
        top.append(lambda: qmark(img, cam, 260, 840, t - q))
    elif t < S('n1'):                                                # ---- a pointy beak, tap tap tap
        f3, f4b = A('f3'), A('f4', 1)
        cam = Cam(*keys(t, [(S('f3'), (600, 1000, 1.2)), (f3 + 0.8, (600, 930, 1.5)), (E_('f3'), (600, 930, 1.5)), (A('f4') + 0.4, (620, 960, 1.25)), (f4b, (620, 960, 1.25)), (f4b + 0.8, (600, 980, 1.15))]), 540, 1050)
        if t < f3 + 0.8:
            g.update(bend=0.6)
        g.update(look=(0.9, 0.1) if tp or t < f3 + 1.4 else (0, 0), blink=hit(t, f3 + 1.6, 0.25))
        if not tp:
            g.update(nod=-0.3, back=16)
        x, y = TX - 60, BEAK
        top.append(lambda: burst(img, cam, x, y, (t - f3 - 0.85) / 0.7, 14, 220, 5))
    elif t < S('b1'):                                                # ---- she slips; toes and tail
        n1, n1b, n2, n3, n3b, n4, n4b = A('n1'), A('n1', 1), A('n2'), A('n3'), A('n3', 1), A('n4'), A('n4', 1)
        drop = keys(t, [(n1 + 0.55, 0), (n1 + 0.9, 90), (n1 + 1.25, 90), (n1 + 1.6, 180), (n1 + 1.95, 180), (n1 + 2.35, 270), (n3 - 0.35, 285), (n3 + 0.25, 0)])
        cam = Cam(*keys(t, [(S('n1'), (600, 1000, 1.1)), (n1 + 2.2, (600, 1110, 1.05)), (n3 - 0.4, (600, 1110, 1.05)), (n3 + 0.4, (640, 1040, 1.55)), (n4 - 0.1, (640, 1040, 1.55)), (n4 + 0.6, (600, 1120, 1.35)), (n4b, (600, 1120, 1.35)), (S('b1'), (600, 1020, 1.15))]), 540, 1060)
        sit = hit(t, n4b + 0.2, 0.5) + 0.7 * hit(t, n4b + 0.8, 0.5)
        fall = clamp(drop / 90) * (1 - ramp(t, n3 - 0.2, 0.3))
        g.update(y=TY + drop, ang=-0.10 * fall + 0.05 * math.sin(t * 22) * fall * (t < n1b), worry=0.9 * ramp(t, n1 + 0.4, 0.2) * (1 - ramp(t, n3, 0.3)), look=(0.6, 0.7) if n3 < t < n4b else (0, 0.1), squash=0.7 * sit, hop=9 * sit, blink=max(hit(t, n2 + 0.7, 0.25), 0.9 * hit(t, n4b + 0.9, 0.8)),
                 wing=0.55 * fall * (0.5 + 0.5 * math.sin(t * 24)) * (t < n1b + 0.4))
        if not tp:
            g.update(nod=-0.25, back=10)
        top.append(lambda: qmark(img, cam, 260, 1080, t - n2))
        for k, (a, dy) in enumerate(((n3 + 0.45, -10), (n3b + 0.2, 80))):
            top.append(lambda a=a, dy=dy, k=k: burst(img, cam, TX + 40, TY + dy, (t - a) / 0.6, 9, 120, 6 + k))
        top.append(lambda: burst(img, cam, TX - 30, TY + 250, (t - n4 - 0.4) / 0.6, 11, 170, 9))
    elif t < S('t1b'):                                               # ---- does it hurt?
        b1, b1b, b2, b2b = A('b1'), A('b1', 1), A('b2'), A('b2', 1)
        cam = Cam(*keys(t, [(S('b1'), (600, 1020, 1.15)), (b1b - 0.2, (600, 1020, 1.15)), (b1b + 0.7, (560, 930, 1.5)), (b2, (560, 930, 1.5)), (b2 + 0.6, (430, 890, 1.35)), (b2b - 0.1, (430, 890, 1.35)), (b2b + 0.7, (560, 960, 1.3))]), 540, 1040)
        br = after(t, b2 + 0.5, 0.45) * (1 - ramp(t, b2b - 0.3, 0.3))
        shake = ramp(t, b2b + 0.6, 0.3) * (1 - ramp(t, b2b + 2.6, 0.4))
        g.update(brain=br, look=(0.9, 0) if t < b1b else (0, 0), blink=max(hit(t, b1b + 0.7, 0.25), hit(t, b2b + 2.7, 0.3)))
        if not tp:
            g.update(nod=-0.25 + 0.12 * shake * math.sin(t * 9), back=10)
        top.append(lambda: qmark(img, cam, 330, 640, t - b1b - 0.5))
        top.append(lambda: feather(img, cam, t, after(t, b2 + 1.6, 0.5) * (1 - ramp(t, b2b - 0.3, 0.3))))
    elif t < S('r1'):                                                # ---- the long tongue
        a, t2, t2b, t3, w1, w1b = A('t1b'), A('t2'), A('t2', 1), A('t3'), A('w1'), A('w1', 1)
        cam = Cam(*keys(t, [(S('t1b'), (680, 960, 1.15)), (t2b - 0.1, (680, 960, 1.15)), (t2b + 0.7, (560, 930, 1.45)), (t3 + 0.2, (540, 900, 1.6)), (w1 - 0.3, (540, 900, 1.6)), (w1 + 0.3, (690, 940, 1.2)), (w1b + 0.4, (600, 960, 1.3))]), 540, 1040)
        reach = ramp(t, a + 0.7, 0.4) * (1 - ramp(t, t2 - 0.3, 0.4))
        show = after(t, t2 + 0.8, 0.6) * (1 - ramp(t, t2b - 0.2, 0.35))
        inn = w1 + 0.65
        slurp = max(inn + 0.45, E_('w1') - 0.35)
        go = ramp(t, inn - 0.35, 0.4) * (1 - ramp(t, slurp, 0.25))
        pull = ramp(t, slurp, 0.25)
        see = ramp(t, t3 - 0.1, 0.3) * (1 - ramp(t, w1 - 0.35, 0.3))
        chew = ramp(t, slurp + 0.3, 0.1) * (1 - ramp(t, w1b + 1.4, 0.3))
        g.update(nod=lerp(-0.25, 0.0, max(reach, go)) + 0.05 * chew * math.sin(t * 16), back=lerp(12, -14, max(reach, go)), tongue=max(0.72 * show, 0.94 * go), wig=show, xray=see, wrap=ramp(t, t3 + 0.15, 1.2) if see > 0 else 0.0, worry=0.8 * ramp(t, a + 0.9, 0.3) * (1 - ramp(t, t2, 0.3)),
                 open=max(0.5 * hit(t, a + 0.7, 0.5), 0.8 * show, 0.6 * go, 0.4 * chew * abs(math.sin(t * 14))), look=(0.9, 0.3) if t < t2b else (0, 0) if t < w1 or t > w1b else (0.9, 0.2), blink=max(hit(t, t2b + 0.6, 0.25), 0.95 * hit(t, slurp + 0.4, 1.0)), wing=0.3 * hit(t, w1b, 1.0))
        top.append(lambda: qmark(img, cam, 320, 640, t - t2b - 0.3))
        top.append(lambda: burst(img, cam, TX, BEAK, (t - slurp - 0.2) / 0.6, 12, 190, 11))
        if t > slurp + 0.25:
            eaten = 1.0
    elif t < S('h1'):                                                # ---- everything she has now
        r, r2 = [A('r1', i) for i in range(4)], A('r2')
        cam = Cam(610, 1000, lerp(1.08, 1.14, ramp(t, S('r1'), 7)), 540, 1060)
        joy, rayu = kit.cheer(t, r2, S('h1'))
        joy['hop'] = 0.4 * joy.get('hop', 0.0)
        tg = after(t, r[3] + 0.3, 0.5) * (1 - ramp(t, r2 - 0.25, 0.25))
        g.update(nod=-0.2 + 0.2 * hit(t, r[0] + 0.1, 0.3), back=8, look=(0, 0), tongue=0.7 * tg, wig=1.0, wing=ramp(t, r2, 0.3) * (0.7 + 0.4 * math.sin(t * 13)) * (1 - ramp(t, S('h1') - 0.6, 0.5)), blink=hit(t, r[2] + 0.2, 0.25))
        g.update(**{**joy, 'open': max(joy.get('open', 0), 0.8 * tg)})
        eaten = 1.0
        for a, x, y, k in ((r[0], TX - 30, BEAK, 1), (r[1], TX + 30, TY + 40, 2), (r[2], TX - 30, TY + 240, 3), (r[3], TX + 60, BEAK, 4)):
            top.append(lambda a=a, x=x, y=y, k=k: burst(img, cam, x, y, (t - a - 0.1) / 0.6, 12, 170, k))
        top.append(lambda: kit.confetti(img, t - r2, ramp(t, S('h1') - 0.3, 0.5)))
    else:                                                            # ---- heart to heart: her home
        h1, h2, h2b, h2c = A('h1'), A('h2'), A('h2', 1), A('h2', 2)
        cam = Cam(*keys(t, [(S('h1'), (640, UP - 80, 1.0)), (h2 - 0.3, (640, UP - 80, 1.05)), (h2 + 1.0, (700, UP - 170, 1.25)), (h2b, (700, UP - 170, 1.25)), (h2b + 1.2, (690, UP - 130, 1.15)), (TOTAL - 1.6, (690, UP - 140, 1.25))]), 540, 1040)
        dusk = ramp(t, h1 - 0.2, 2.2)
        one = h2c + 0.75 * (E_('h2', 2) - h2c)
        g.update(y=UP, nod=-0.2 + 0.05 * math.sin(t * 1.3), back=10, look=(0, 0) if t < h2 or t > h2b else (0.9, 0.1), blink=clamp(hit(t, h1 + 1.5, 0.35) + hit(t, h2 + 1.6, 0.35) + hit(t, h2b + 1.4, 0.4) + hit(t, TOTAL - 2.6, 0.5)))
        v = clamp(1 - abs(t - one) / 0.3)
        if v > 0:
            g.update(nod=lerp(-0.2, 0.0, v), back=lerp(10, 0, v))
        eaten, family = 1.0, True
        top.append(lambda: burst(img, cam, TX, UP - 247, (t - one) / 0.6, 8, 110, 21))

    WORLD.onto(img, cam)
    if not family:
        tunnel(img, cam, t, depth_at(t), room)
    kit.rays(img, 540, 900, t, rayu)
    if not family and not eaten:
        k = Clay(cam)
        gx = lerp(GX, beak_tip(g)[0] + 30, pull)
        grub(k, gx, BEAK + 4, lerp(1.0, 0.7, pull), t)
        k.onto(img, 0)
    if family:
        with Flat(img, cam) as c:
            for q in range(5):
                blob(c, *DOOR, 112 - q * 18, 116 - q * 18)
                fill(c, '#ffc766', 0.13 * dusk)
        k = Clay(cam)
        u = after(t, A('h2') + 0.5, 0.6)
        if u > 0.02:
            for dx, ph in ((-46, 0.0), (48, 1.7)):
                chick(k, DOOR[0] + dx, DOOR[1] + 34, 0.86, t, ph, u, (*DOOR, 114, 118))
            k.onto(img, 0)
    k = Clay(cam)
    woodpecker(k, **g)
    k.onto(img, 0.3)
    chips(img, cam, t, [a for a in TAPS if a < S('b2')])
    if dusk:
        x, y = cam.pt(TX - 60, UP - 150)
        night(img, 0.6 * dusk, [(x, y, 430 * cam.z)])
        fire(img, cam, t, dusk)
    for f in top:
        f()
    kit.iris(img, t, S('h1'))
    return img


def fire(img, cam, t, u):
    """Fireflies."""
    r = random.Random(3)
    with Flat(img, cam) as c:
        for i in range(20):
            x, y = r.uniform(80, 640) + 30 * math.sin(t * 0.7 + i), r.uniform(-650, 900) + 26 * math.sin(t * 0.9 + i * 2)
            a = u * (0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 2 + i * 1.7)))
            blob(c, x, y, 22, 22)
            fill(c, '#ffe27a', 0.2 * a)
            blob(c, x, y, 7, 7)
            fill(c, '#fff6c8', a)


# ------------------------------------------------------------------ sound
def cues():
    return (('twist', 0.1, S('intro') - 0.1), ('playful', S('t1') + 0.3, A('f2', 1)), ('discovery', A('f3') + 0.6, A('f4', 1)),
            ('reveal', A('t3') - 0.1, S('r1')), ('triumph', A('r2'), S('h1')), ('wise', S('h1') + 0.1, TOTAL))


def fx():
    c1, c1b, n1 = A('c1'), A('c1', 1), A('n1')
    one = A('h2', 2) + 0.75 * (E_('h2', 2) - A('h2', 2))
    soft = [(a, 'click') for a in TAPS if a < S('b1')] + [(a, 'click') for a in TAPS[-60:] if a >= S('b1')][::2]
    return soft + [(c1 - 0.05, 'boing'), (c1b + 0.45, 'boing'), (A('t1') - 0.1, 'pop'), (A('f2') - 0.05, 'pop'), (A('f2', 1) - 0.2, 'thud'), (A('f3') + 0.8, 'sparkle'),
                   (n1 + 0.6, 'slide_down'), (n1 + 1.95, 'slide_down'), (A('n3') + 0.45, 'pop'), (A('n3', 1) + 0.2, 'pop'), (A('n4') + 0.4, 'boing'), (A('b2') + 0.5, 'pop'),
                   (A('t2') + 0.8, 'slide_up'), (A('w1') + 0.35, 'whoosh'), (E_('w1') - 0.2, 'gulp'), (A('r2') + 0.1, 'sparkle'), (A('h2') + 0.6, 'birds'), (one, 'click')]
