"""The spider: scenes and sound. Words are in script_spider.py, the characters in spider_cast.py."""
import math
import random
import numpy as np
import kit
from kit import (A, E_, S, B, SC, TOTAL, W, H, Cam, Clay, Flat, blob, fill, stroke, lerp, clamp, pop, mix, ramp, keys, hit, after,
                 big_words, burst, night, qmark)
from cast_kit import vgrad, tuft
from spider_cast import spider, leaf

CX, CY, R = 540, 1060, 430                 # the middle of her web, and how far it goes
TWIG = 545                                 # the big leaf she starts from
GY = 1640                                  # the moss below
N = 14                                     # threads from the middle to the edge
ANG = [i * 2 * math.pi / N + 0.12 * math.sin(i * 2.1) for i in range(N)]
RAD = [R * (1 + 0.13 * math.sin(i * 1.9 + 1)) for i in range(N)]


def reach(a):
    """How far a thread goes before it is tied: to a stem at the side, the moss below, or the branches above."""
    c, s = math.cos(a), math.sin(a)
    return min((600 if abs(c) < 1e-6 else 600 / abs(c)), (1100 / -s if s < -1e-6 else 600 / max(s, 1e-6)))


TIED = [max(RAD[i] * 1.05, reach(ANG[i])) for i in range(N)]
TURNS = 8


def paint(c):
    x0, x1, y0, y1 = -700, 1800, -700, 2500
    vgrad(c, y0, y1, (0, '#3f8fa8'), (0.4, '#62b0b0'), (0.62, '#8fc9a4'), (1, '#a9d48a'))
    c.paint()
    r = random.Random(6)
    for i in range(60):                                                                              # soft lights of the garden
        q = r.uniform(26, 110)
        blob(c, r.uniform(x0, x1), r.uniform(y0, 1500), q, q)
        fill(c, r.choice(['#ffffff', '#fff3c2', '#bfeee0', '#d8ecb0']), 0.13)
    for i in range(20):
        tuft(c, lerp(x0, x1, i / 19), GY - 60 + r.uniform(-30, 40), r.uniform(110, 190), '#a9cf7d', '#bcdd90', seed=i)
    c.move_to(x0, GY)
    for i in range(127):
        x = x0 + i * 20
        c.line_to(x, GY - 14 * math.sin(x / 120) - 8 * math.sin(x / 47))
    c.line_to(x1, y1)
    c.line_to(x0, y1)
    c.close_path()
    vgrad(c, GY, 2300, (0, '#86bd5b'), (1, '#4f8f45'))
    c.fill()
    for i in range(150):
        x, y = r.uniform(x0, x1), GY + r.uniform(0, 500)
        blob(c, x, y, r.uniform(16, 34), r.uniform(9, 16))
        fill(c, r.choice(['#9bd06c', '#79b552']), 0.6)
    for x, s in ((-60, 1), (1140, -1)):                                                              # two stems that hold the web
        pts = [(x + s * 46 * math.sin(y / 260), y) for y in range(-700, GY + 90, 30)]
        stroke(c, pts, 62, '#8a5f3a')
        stroke(c, [(a - 12, b) for a, b in pts], 16, '#a87a4e')
        for i, y in enumerate(range(-560, GY - 100, 230)):
            k = 1 if i % 2 else -1
            xx = x + s * 46 * math.sin(y / 260)
            c.save()
            c.translate(xx, y)
            c.rotate((0.3 if k > 0 else math.pi - 0.3) - 0.25)
            c.move_to(16, 0)
            c.curve_to(60, -56, 130, -46, 172, 4)
            c.curve_to(124, 44, 60, 40, 16, 0)
            c.close_path()
            fill(c, '#7dbb52')
            stroke(c, [(20, 0), (150, 2)], 5, '#5d9a3d')
            c.restore()
    for x, y, q in ((150, GY + 70, 1.0), (930, GY + 120, 1.25), (1420, GY + 60, 1.1), (-300, GY + 90, 1.2)):        # toadstools
        c.save()
        c.translate(x, y)
        c.scale(q, q)
        kit.rrect(c, -20, -70, 40, 84, 18)
        fill(c, '#fff3dc')
        c.move_to(-76, -62)
        c.curve_to(-64, -150, 64, -150, 76, -62)
        c.curve_to(30, -48, -30, -48, -76, -62)
        c.close_path()
        fill(c, '#ff6b5e')
        for a, b, rr in ((-34, -88, 11), (6, -108, 13), (38, -82, 9)):
            blob(c, a, b, rr, rr * 0.85)
            fill(c, '#ffffff')
        c.restore()


WORLD = kit.Backdrop(-700, -700, 2500, 3200, paint)


def big_leaf(img, cam, t, dip=0.0):
    """The leaf she sits on, up between the stems, until she has her web."""
    k = Clay(cam)

    def d(c):
        c.translate(1100, 1190)
        c.rotate(0.03 * math.sin(t * 1.4) - 0.07 * dip)
        c.move_to(0, 0)
        c.curve_to(-160, -110, -560, -90, -830, 10)
        c.curve_to(-600, 78, -200, 96, 0, 0)
        c.close_path()
        fill(c, '#6fb24a')
    k.add(d, 18)

    def v(c):
        c.translate(1100, 1190)
        c.rotate(0.03 * math.sin(t * 1.4) - 0.07 * dip)
        stroke(c, [(-10, 0), (-400, -8), (-790, 8)], 8, '#4f8f38', curve=True)
        for i in range(6):
            x = -110 - i * 108
            stroke(c, [(x, -4), (x - 50, -46 + 3 * i)], 6, '#4f8f38', 0.8)
            stroke(c, [(x, 0), (x - 60, 42 - 3 * i)], 6, '#4f8f38', 0.8)
    k.add(v)
    k.onto(img, 0.25)


def shiver(x, y, t, src, a):
    """How a thread moves when somebody shakes the web at src."""
    if a < 0.01:
        return x, y
    d = math.hypot(x - src[0], y - src[1])
    return x + a * 7 * math.sin(t * 34 - d / 34), y + a * 9 * math.cos(t * 31 - d / 34)


def spiral_at(p):
    """The place on the spiral, p 0..1 from the edge to the middle: (x, y)."""
    n = p * TURNS * N
    i = int(n)
    u = n - i
    q0, q1 = (lerp(0.93, 0.17, m / (TURNS * N)) for m in (n - u, n - u + 1))
    a, b = i % N, (i + 1) % N
    x0, y0 = CX + math.cos(ANG[a]) * RAD[a] * q0, CY + math.sin(ANG[a]) * RAD[a] * q0
    x1, y1 = CX + math.cos(ANG[b]) * RAD[b] * q1, CY + math.sin(ANG[b]) * RAD[b] * q1
    sag = 0.09 * math.sin(math.pi * u)
    x, y = lerp(x0, x1, u), lerp(y0, y1, u)
    return x + (CX - x) * sag, y + (CY - y) * sag


def web(img, cam, t, spokes, spiral, src=(CX, CY), shake=0.0, glue=0.0, torn=0.0, seed=0):
    """spokes, spiral: how much is made (0..1). torn 0..1: the wind takes it away."""
    if spokes < 0.01:
        return
    r = random.Random(2)

    def place(x, y, k):
        x, y = shiver(x, y, t, src, shake)
        if torn > 0.01:                                   # threads hang down and blow to the left
            f = max(0.0, (y - CY + R) / (2 * R)) * 0.6 + 0.4
            x += torn * f * (-190 + 70 * math.sin(t * 7 + k * 0.8 + y / 90))
            y += torn * f * (150 + 40 * math.sin(t * 5 + k))
        return x, y
    al = 1 - 0.75 * torn
    with Flat(img, cam) as c:
        for i in range(N):
            u = clamp(spokes * N * 0.35 - i * 0.28) if spokes < 1 else 1.0
            if torn > 0.35 and i % 3 == 1:
                continue
            if u > 0.01:
                L = TIED[i] * u
                pts = [place(CX + math.cos(ANG[i]) * L * j / 8, CY + math.sin(ANG[i]) * L * j / 8, i) for j in range(9)]
                stroke(c, pts, 5, '#ffffff', 0.95 * al)
        if spiral > 0.004:
            n = int(spiral * TURNS * N * 4)
            pts = [place(*spiral_at(j / (TURNS * N * 4)), j / 30) for j in range(n + 1)]
            if torn > 0.35:                               # big holes
                for a in range(0, n - 14, 26):
                    stroke(c, pts[a:a + 13], 4, '#ffffff', 0.9 * al)
            elif len(pts) > 1:
                stroke(c, pts, 4, '#ffffff', 0.92)
            if glue > 0.01:                               # little drops of glue
                for j in range(0, n, 7):
                    x, y = pts[j]
                    b = 0.6 + 0.4 * math.sin(t * 3 + j)
                    blob(c, x, y, 6.5 * glue, 6.5 * glue)
                    fill(c, '#fff3a8', b)
        stroke(c, [(CX - 9, CY), (CX + 9, CY)], 9, '#ffffff', 0.9 * al * (spokes > 0.3))


def wind(img, t, u):
    if u < 0.02:
        return
    r = random.Random(8)
    with Flat(img) as c:
        for i in range(8):
            y = 260 + i * 200 + 40 * math.sin(t * 1.5 + i)
            x = 1500 - (t * 1300 + i * 530) % 2700
            stroke(c, [(x, y), (x + 210, y - 46), (x + 430, y + 40), (x + 640, y - 10)], 10, '#ffffff', 0.5 * u, curve=True)
        for i in range(12):
            x, y = 1300 - (t * r.uniform(700, 1100) + r.uniform(0, 1600)) % 1600, r.uniform(500, 1700) + 60 * math.sin(t * 3 + i)
            blob(c, x, y, 22, 10, t * 6 + i)
            fill(c, r.choice(['#ffb04a', '#8cc85a', '#ff8a5e']), u)


def built(t):
    f3, n3, n4, v1, r2 = A('f3'), A('n3'), A('n4'), A('v1'), A('r2')
    d = E_('n4', 1) - n4
    return dict(silk=after(t, f3 + 0.7, 0.5), c_body=ramp(t, f3 + 0.7, 0.8), socks=1.0 if t > n3 + 1.6 else ramp(t, n3 + 0.4, 1.0) * 0.999, c_leg=ramp(t, n3 + 0.3, 0.9), more=after(t, v1 + 0.4, 0.6))


def number_at(t):
    """Which foot we are counting (1..8, 0 = none), and since when."""
    a, a2 = A('n4'), A('n4', 1)
    for i in range(8):
        a0, e0 = (a, E_('n4')) if i < 4 else (a2, E_('n4', 1))
        s = a0 + (e0 - a0) * (i % 4) / 4 + 0.05
        n = s + (e0 - a0) / 4 if i % 4 < 3 else (a2 if i == 3 else e0 + 0.3)
        if s <= t < n:
            return i + 1, t - s
    return 0, 0


SIT = (560, 1010)                          # on the big leaf


def frame(t):
    img = np.empty((H, W, 3), np.uint8)
    g = dict(t=t, x=SIT[0], y=SIT[1], s=0.92, **built(t))
    cam = Cam(540, 1010, 1.0, 540, 1010)
    top, dusk, rayu, blow = [], 0.0, 0.0, 0.0
    on_leaf, thread, visitor, dip = True, None, None, 0.0
    w = dict(spokes=0.0, spiral=0.0)
    f4, f4b = A('f4'), A('f4', 1)
    if t < S('intro'):                                               # ---- cold open and cliffhanger
        c1, c1b, c2, c2b, c3 = A('c1'), A('c1', 1), A('c2'), A('c2', 1), A('cliffhanger')
        LOW = GY - 110
        cam = Cam(*keys(t, [(0, (540, 1080, 0.92)), (c1 + 0.2, (540, 1080, 0.92)), (c1b, (540, 1240, 0.92)), (c2 - 0.1, (540, 1240, 0.92)), (c2 + 1.0, (540, 1180, 0.84)), (c3 - 0.2, (540, 1180, 0.84)), (c3 + 1.2, (540, 1420, 1.25))]), 540, 1080)
        x, y = 560, SIT[1]
        fall = 0.0
        for a, x0, y0, x1 in ((c1 - 0.35, 560, SIT[1], 360), (c1b + 0.15, 360, LOW, 560)):
            v = (t - a) / 0.8
            if v > 0:
                x = lerp(x0, x1, min(1, v))
                top_y = y0 if y0 < LOW else LOW - 330
                y = lerp(y0, LOW, clamp(v) ** 2) if y0 < LOW else LOW - 330 * 4 * clamp(v) * (1 - clamp(v))
                fall = math.sin(math.pi * clamp(v))
                g['squash'] = 1.6 * math.sin((v - 1) * 9) * math.exp(-(v - 1) * 2.6) if v > 1 else 0.0
        g.update(x=x, y=y, wave=max(fall, 0.15), ang=0.5 * fall * (1 if t < c1b else -1), worry=0.9, smile=-0.7, open=0.9 * fall, look=(0.1, -0.9) if c2 < t < c3 else (0, 0), blink=max(hit(t, c2 + 1.6, 0.25), hit(t, c3 + 1.2, 0.25)))
        dip = hit(t, c1 - 0.45, 0.6)
        for k, a in enumerate((c1 + 0.45, c1b + 0.95)):
            top.append(lambda a=a, k=k: burst(img, cam, (360, 560)[k], LOW + 90, (t - a) / 0.55, 11, 190, k))
    elif t < S('f1'):                                                # ---- title
        u = t - A('t1')
        cam = Cam(540, 1010, lerp(1.0, 1.1, ramp(t, S('t1') + 0.3, S('f1') - S('t1') - 0.3)), 540, 1070)
        g.update(squash=0.8 * math.sin(max(0, u) * 9) * math.exp(-max(0, u) * 3), smile=1, wave=0.5 * ramp(t, A('t1') + 0.6, 0.3) * (1 - ramp(t, S('f1') - 0.45, 0.35)))
        if u > -0.15:
            top.append(lambda: big_words(img, SC.TITLE, u + 0.15, 345, [70, 142], ['#ffffff', '#ffd23f']))
    elif t < S('f3'):                                                # ---- nothing to climb on; the wool
        f1, q, f2, f2b, f2c = A('f1'), A('f1', 1), A('f2'), A('f2', 1), A('f2', 2)
        cam = Cam(*keys(t, [(S('f1'), (540, 1010, 1.05)), (f1 + 0.8, (540, 1000, 1.2)), (S('f3'), (540, 1000, 1.2))]), 540, 1070)
        reach = ramp(t, f1 + 0.4, 0.4) * (1 - ramp(t, q, 0.4))
        tang = ramp(t, f2 + 0.55, 0.6) * (1 - ramp(t, S('f3') - 0.3, 0.25))
        g.update(look=(0, -0.9 * reach), wave=max(0.6 * reach, 0.7 * tang * (1 - ramp(t, f2c + 0.4, 0.4))), wool=tang, curl=0.45 * tang, ang=0.10 * math.sin(t * 6) * tang, worry=max(0.6 * (1 - ramp(t, f2 - 0.2, 0.2)), ramp(t, f2b - 0.1, 0.2)), smile=-0.7 if t > f2b - 0.1 else 0.0 if t < f2 else 1.0,
                 open=max(0.7 * hit(t, f2b, 0.7), 0.4 * hit(t, f2, 0.8)), blink=max(hit(t, f1 + 1.6, 0.25), hit(t, f2c + 1.2, 0.25)))
        u = after(t, f2 - 0.05, 0.4) * (1 - ramp(t, f2 + 0.6, 0.6))
        if u > 0.02:
            top.append(lambda: wool(img, cam, lerp(860, 600, ramp(t, f2 + 0.3, 0.5)), 1010 - 100 * hit(t, f2 + 0.4, 0.7), min(1.05, u), t))
        top.append(lambda: qmark(img, cam, 840, 760, t - q))
    elif t < S('n1'):                                                # ---- silk; round and round
        f3, f3b = A('f3'), A('f3', 1)
        e3, e4 = E_('f3', 1), E_('f4')
        if t < S('f4') - 0.1:
            cam = Cam(*keys(t, [(S('f3'), (540, 1000, 1.2)), (f3 + 0.8, (540, 960, 1.3)), (f3b - 0.2, (540, 960, 1.3)), (f3b + 0.8, (540, 860, 1.12)), (S('f4'), (540, 900, 1.05))]), 540, 1090)
            hang = ramp(t, f3b - 0.1, 0.8)                           # up she goes, on her own thread
            y = SIT[1] - 60 * hang + 16 * math.sin(t * 2.2) * hang
            g.update(y=y, x=SIT[0] - 20 * hang + 26 * math.sin(t * 1.5) * hang, smile=1, open=0.5 * hit(t, f3 + 0.8, 1.0), look=(0, -0.8) if t > f3b else (0, 0), curl=0.25 * hang, wave=0.12 * hang, blink=hit(t, f3 + 2.0, 0.25))
            u = ramp(t, f3 + 1.0, 0.5)
            thread = (g['x'], lerp(g['y'] - 190, -400, u)) if t > f3 + 1.0 else None
            top.append(lambda: burst(img, cam, g['x'], g['y'] - 190, (t - f3 - 0.75) / 0.7, 13, 220, 5))
            dip = 0.5 * (1 - hang)
        else:
            on_leaf = False
            cam = Cam(CX, CY - 10, 1.0, 540, 1080)
            sp = ramp(t, S('f4') - 0.1, 0.7)
            p = clamp((t - f4 - 0.25) / max(1.5, e4 - f4 + 0.1))
            p = p * p * (3 - 2 * p)
            w = dict(spokes=sp if sp < 1 else 1.0, spiral=p)
            x, y = spiral_at(min(p, 0.999))
            home = ramp(t, f4b - 0.35, 0.4)
            g.update(x=lerp(x, CX, home), y=lerp(y, CY, home), s=lerp(0.5, 0.86, home), walk=1 - home, smile=1, open=0.8 * hit(t, f4b, 1.2), wave=0.5 * hit(t, f4b, 1.6), look=(0, 0))
            top.append(lambda: burst(img, cam, CX, CY, (t - f4b) / 0.8, 16, 420, 6))
    elif t < S('v1'):                                                # ---- stuck; eight feet that don't stick
        on_leaf = False
        w = dict(spokes=1.0, spiral=1.0, glue=ramp(t, A('n1') + 0.2, 0.5))
        n1, n2, n3, n3b, n4 = A('n1'), A('n2'), A('n3'), A('n3', 1), A('n4')
        cam = Cam(*keys(t, [(S('n1'), (CX, CY - 10, 1.0)), (n1 + 0.9, (CX, CY, 1.3)), (n2 - 0.1, (CX, CY, 1.3)), (n2 + 0.6, (CX, CY, 1.15)), (n3 + 0.5, (CX, CY + 10, 1.35)), (S('v1'), (CX, CY + 10, 1.35))]), 540, 1080)
        pull = ramp(t, n1 + 0.2, 0.2) * (1 - ramp(t, n2, 0.4))
        k, since = number_at(t)
        w.update(shake=0.8 * pull, src=(CX, CY))
        free = ramp(t, n3 + 1.4, 0.3)
        g.update(x=CX + 10 * pull * math.sin(t * 19), y=CY - 12 * pull * abs(math.sin(t * 13)), s=0.86, ang=0.09 * pull * math.sin(t * 15), worry=ramp(t, n1 + 0.1, 0.2) * (1 - ramp(t, n3, 0.3)), smile=-0.7 if n1 < t < n3 else 1.0, open=max(0.6 * hit(t, n1, 0.8), 0.6 * hit(t, E_('n4', 1), 0.9)),
                 count=float(k), look=(0, 0.8) if n3 < t < n4 else (0, 0), blink=max(hit(t, n2 + 0.8, 0.25), hit(t, n3b + 0.6, 0.25)), wave=0.35 * hit(t, n3 + 1.4, 0.9) + 0.4 * hit(t, E_('n4', 1) + 0.05, 0.8), squash=0.3 * free * hit(t, n3 + 1.4, 0.4))
        top.append(lambda: qmark(img, cam, CX + 300, CY - 330, t - n2))
        if k:
            top.append(lambda n=k: number(img, n, since))
        top.append(lambda: burst(img, cam, CX, CY, (t - E_('n4', 1)) / 0.7, 14, 330, 12))
    elif t < S('r1'):                                                # ---- she feels it with her toes
        on_leaf = False
        v1, v1b, v2, v3, v3b, w1, w1b = A('v1'), A('v1', 1), A('v2'), A('v3'), A('v3', 1), A('w1'), A('w1', 1)
        ON = (CX + 262, CY - 218)                                    # where the visitor lands
        land = v2 - 0.15
        cam = Cam(*keys(t, [(S('v1'), (CX, CY, 1.3)), (v1 + 0.6, (CX, CY + 30, 1.6)), (v1b - 0.2, (CX, CY + 30, 1.6)), (v1b + 0.7, (CX, CY - 20, 1.05)), (v2, (CX, CY - 20, 1.05)), (v2 + 0.8, (CX, CY - 10, 1.2)), (v3b, (CX, CY - 10, 1.15)), (w1 + 0.4, (CX + 60, CY - 60, 1.15)), (w1b + 0.4, (CX + 70, CY - 60, 1.3))]), 540, 1080)
        sh = 0.35 * ramp(t, land, 0.2) + 0.65 * max(hit(t, v3 + (E_('v3') - v3) * i / 3, 0.45) for i in range(3))
        sh *= 1 - ramp(t, w1b - 0.2, 0.4)
        go = ramp(t, w1 - 0.1, max(0.7, E_('w1') - w1 + 0.1))
        big = ramp(t, w1b - 0.1, 0.25)
        g.update(x=lerp(CX, CX + 45, go), y=lerp(CY, CY + 10, go), s=0.86, walk=1.0 if 0 < go < 1 else 0.0, feel=1.0 * ramp(t, v2, 0.2) * (1 - ramp(t, w1 - 0.1, 0.2)), smile=0.6 if t < w1b else 1.0, open=max(0.7 * hit(t, v3b, 0.8), 0.8 * hit(t, w1b, 1.4)),
                 look=(0.5 * math.sin(t * 2.2), 0.1) if t < v2 else (0, 0.3) if t < v3b else (0.8, -0.7), blink=max(hit(t, v1 + 1.5, 0.25), 0.95 * ramp(t, v2 + 0.1, 0.2) * (1 - ramp(t, v3b - 0.1, 0.12))), wave=0.45 * big * (1 - ramp(t, S('r1') - 0.4, 0.3)), worry=0.5 * ramp(t, v1b, 0.3) * (1 - ramp(t, v2, 0.3)))
        w = dict(spokes=1.0, spiral=1.0, glue=0.7, shake=sh, src=ON)
        v = clamp((t - land + 1.0) / 1.0)
        if v > 0:
            lx, ly = lerp(ON[0] + 150, ON[0], v) + 60 * math.sin(v * 9) * (1 - v), lerp(200, ON[1], v)
            lx, ly = lx + 5 * sh * math.sin(t * 33), ly + 5 * sh * math.cos(t * 29)
            visitor = (lx, ly, 0.86, lerp(1.4, -0.35, v) + 0.12 * math.sin(t * 9) * sh)
        top.append(lambda: qmark(img, cam, CX - 300, CY - 340, t - v1b - 0.4))
        top.append(lambda: burst(img, cam, *ON, (t - w1b) / 0.7, 13, 210, 14))
        if v2 + 0.2 < t < w1:
            top.append(lambda: rings(img, cam, t, ON, ramp(t, v2 + 0.2, 0.3) * (1 - ramp(t, w1 - 0.3, 0.3))))
    elif t < S('h1'):                                                # ---- everything she has now
        on_leaf = False
        r, r2 = [A('r1', i) for i in range(3)], A('r2')
        cam = Cam(CX, CY - 10, lerp(1.0, 1.08, ramp(t, S('r1'), 6)), 540, 1080)
        joy, rayu = kit.cheer(t, r2, S('h1'))
        ring = hit(t, r[2] + 0.1, 1.4)
        w = dict(spokes=1.0, spiral=1.0, glue=0.6, shake=0.8 * ring + 0.3 * hit(t, r2, 1.5), src=(CX, CY))
        g.update(x=CX, y=CY, s=0.9, smile=1, wave=max(0.5 * hit(t, r[1], 1.2), 0.6 * ramp(t, r2, 0.3) * (1 - ramp(t, S('h1') - 0.6, 0.5))), feel=ring, blink=hit(t, r[2] - 0.2, 0.25), count=0.0)
        g.update(**joy)
        for a, rr, k in ((r[0], 420, 1), (r[1], 260, 2), (r[2], 420, 3)):
            top.append(lambda a=a, rr=rr, k=k: burst(img, cam, CX, CY, (t - a - 0.1) / 0.7, 15, rr, k))
        if r[2] < t < r2:
            top.append(lambda: rings(img, cam, t, (CX, CY), hit(t, r[2] + 0.1, 1.4)))
        top.append(lambda: kit.confetti(img, t - r2, ramp(t, S('h1') - 0.3, 0.5)))
    else:                                                            # ---- heart to heart: the wind, and a new web
        on_leaf = False
        h1, h2, h2b, h2c = A('h1'), A('h2'), A('h2', 1), A('h2', 2)
        cam = Cam(*keys(t, [(S('h1'), (CX, CY - 10, 1.0)), (h2 - 0.4, (CX, CY - 10, 1.06)), (h2 + 1.0, (CX, CY - 10, 0.95)), (h2c, (CX, CY - 10, 0.95)), (TOTAL - 1.4, (CX, CY - 10, 1.2))]), 540, 1080)
        dusk = ramp(t, h1 - 0.2, 2.2)
        blow = ramp(t, h2 - 0.3, 0.5) * (1 - ramp(t, E_('h2') + 0.1, 0.5))
        tear = ramp(t, h2 + 0.5, 1.0)
        mend = max(E_('h2') + 0.35, h2b + 0.45 * (E_('h2', 1) - h2b))
        if t < mend:
            w = dict(spokes=1.0, spiral=1.0, torn=tear, shake=blow, src=(CX + R, CY))
            nap = ramp(t, h2b, 0.5) * (1 - ramp(t, mend - 0.3, 0.3))
            g.update(x=CX - 30 * blow, y=CY + 40 * tear, s=0.86, curl=0.35 * max(blow, nap), ang=-0.12 * blow, worry=0.8 * blow, smile=0.6 if t < h2 else 0.0, blink=clamp(hit(t, h1 + 1.5, 0.35) + 1.0 * nap), wave=0.2 * blow)
        else:
            p = clamp((t - mend - 0.3) / max(1.6, h2c - mend + 0.4))
            home = ramp(t, mend + 0.3 + max(1.6, h2c - mend + 0.4) - 0.1, 0.6)
            back = ramp(t, mend, 0.35)
            p = p * p * (3 - 2 * p)
            x, y = spiral_at(min(p, 0.999))
            w = dict(spokes=min(1.0, ramp(t, mend, 0.5)) if t < mend + 0.5 else 1.0, spiral=p)
            sx, sy = lerp(CX, x, back), lerp(CY + 40, y, back)
            g.update(x=lerp(sx, CX, home), y=lerp(sy, CY, home), s=lerp(lerp(0.86, 0.5, back), 0.9, home), walk=1 - home, smile=1, blink=clamp(hit(t, h2c + 1.7, 0.4) + hit(t, TOTAL - 2.4, 0.5)), wave=0.3 * hit(t, h2c + 0.6, 1.2))

    WORLD.onto(img, cam)
    kit.rays(img, *cam.pt(CX, CY), t, rayu, '#fff6c8')
    if on_leaf:
        big_leaf(img, cam, t, dip)
    web(img, cam, t, **w)
    if thread:
        with Flat(img, cam) as c:
            stroke(c, [(g['x'], g['y'] - 185), (thread[0], thread[1])], 6, '#ffffff', 0.95)
    k = Clay(cam)
    spider(k, **g)
    k.onto(img, 0.26)
    if visitor:
        k = Clay(cam)
        leaf(k, *visitor)
        k.onto(img, 0.2)
    if dusk:
        x, y = cam.pt(CX, CY)
        night(img, 0.6 * dusk, [(x, y, 480 * cam.z)])
        kit.stars(img, t, dusk * 0.8, 620)
        dew(img, cam, t, dusk, w)
    wind(img, t, blow)
    for f in top:
        f()
    kit.iris(img, t, S('h1'))
    return img


def wool(img, cam, x, y, s, t):
    k = Clay(cam)
    k.add(lambda c: (blob(c, x, y, 96 * s, 92 * s), fill(c, '#ff5d73')), 26)

    def lines(c):
        c.translate(x, y)
        c.rotate(t * 1.4)
        for j, a in enumerate((0, 1.05, 2.1)):
            c.save()
            c.rotate(a)
            for q in (-34, 0, 34):
                stroke(c, [(-70 * s, q * 0.6 * s), (0, q * 1.5 * s), (70 * s, q * 0.6 * s)], 7, '#ff94a3' if j % 2 else '#d93c55', curve=True)
            c.restore()
    k.add(lines, 3)
    k.onto(img, 0.3)


def rings(img, cam, t, src, u):
    """The little shakes that run along the threads."""
    with Flat(img, cam) as c:
        for i in range(3):
            v = (t * 1.1 + i / 3) % 1
            c.new_sub_path()
            c.arc(*src, 40 + 330 * v, 0, 7)
            c.set_source_rgba(1, 0.82, 0.25, 0.8 * u * (1 - v))
            c.set_line_width(9)
            c.stroke()


def number(img, k, since):
    """The number we have come to, big, under her."""
    with Flat(img) as c:
        kit.font(c, 230)
        u = pop(since / 0.22)
        w = c.text_extents(str(k)).x_advance
        c.translate(540, 1610)
        c.scale(u, u)
        c.move_to(-w / 2, 76)
        c.text_path(str(k))
        c.set_line_join(1)
        c.set_line_width(38)
        c.set_source_rgb(*kit.rgb('#1b1036')[:3])
        c.stroke_preserve()
        fill(c, '#ffd23f')


def dew(img, cam, t, u, w):
    """Drops of dew that shine on the new web."""
    p = w.get('spiral', 0)
    if w.get('torn', 0) > 0.05 or t < S('h2'):
        return
    with Flat(img, cam) as c:
        for i in range(46):
            q = i / 46
            if q < p:
                x, y = spiral_at(q)
                b = 0.5 + 0.5 * math.sin(t * 2.4 + i * 1.7)
                kit.star(c, x, y, 7 + 13 * b, '#fff8d0', (0.35 + 0.65 * b) * u, i)


# ------------------------------------------------------------------ sound
def cues():
    return (('twist', 0.1, S('intro') - 0.1), ('playful', S('t1') + 0.3, A('f2', 1)), ('discovery', A('f3', 1) - 0.2, S('n1')),
            ('reveal', A('w1', 1) - 0.1, S('r1')), ('triumph', A('r2'), S('h1')), ('wise', S('h1') + 0.1, TOTAL))


def fx():
    c1, c1b, n4, n4b, v3 = A('c1'), A('c1', 1), A('n4'), A('n4', 1), A('v3')
    pops = [(a + (e - a) * i / 4 + 0.05, 'click') for a, e in ((n4, E_('n4')), (n4b, E_('n4', 1))) for i in range(4)]
    wig = [(v3 + (E_('v3') - v3) * i / 3 + 0.05, 'boing') for i in range(3)]
    return pops + wig + [(c1 - 0.3, 'slide_down'), (c1 + 0.45, 'thud'), (c1b + 0.95, 'thud'), (A('t1') - 0.1, 'pop'), (A('f2') - 0.05, 'pop'), (A('f2') + 0.8, 'whoosh'), (A('f3') + 0.75, 'sparkle'), (A('f4') + 0.2, 'whir'), (A('f4', 1) - 0.05, 'tada'),
                         (A('n1') + 0.15, 'boing'), (A('n3') + 0.4, 'slide_up'), (A('v1') + 0.4, 'pop'), (A('v2') - 0.15, 'pop'), (A('w1') - 0.1, 'tiptoe'), (A('w1', 1) - 0.05, 'ding'), (A('r1', 2) + 0.1, 'ding'), (A('r2') + 0.1, 'sparkle'),
                         (A('h2') - 0.2, 'whoosh'), (A('h2') + 0.8, 'whoosh'), (A('h2', 2) + 0.5, 'sparkle')]
