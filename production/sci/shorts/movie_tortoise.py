"""The tortoise: scenes and sound. Words are in script_tortoise.py, the characters in tortoise_cast.py."""
import math
import random
import cairo
import numpy as np
import kit
from kit import (A, E_, S, SC, TOTAL, W, H, Cam, Clay, Flat, blob, fill, stroke, lerp, clamp, pop, ramp, keys, hit, after,
                 big_words, burst, night, qmark)
from cast_kit import vgrad, tuft
from tortoise_cast import tortoise, fox

GY = 1330                      # the ground
X0 = 430                       # under the mango tree
XL = 2300                      # the juicy leaves
XR = 3600                      # where he tips over
XH = 4900                      # evening
PI = math.pi


def mango(c, x, y, s=1.0, a=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(a)
    c.scale(s, s)
    blob(c, 0, 0, 40, 50, 0.35)
    fill(c, '#ffb82e')
    blob(c, 13, -14, 20, 26, 0.35)
    fill(c, '#ff8a4c', 0.75)
    stroke(c, [(-12, -46), (-15, -64)], 7, '#6b4a2a')
    c.restore()


def tree(c, x, y, s, mangoes=False):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.move_to(-58, 10)
    c.curve_to(-30, -160, -44, -330, -70, -480)
    c.line_to(70, -480)
    c.curve_to(40, -330, 34, -160, 66, 10)
    c.close_path()
    fill(c, '#8a5a3a')
    for dx, dy, r, k in ((-230, -560, 190, 0), (210, -570, 200, 1), (0, -700, 240, 2), (-110, -480, 150, 3), (120, -470, 150, 4)):
        tuft(c, dx, dy, r, '#4f9a45', '#63b354', 11, k)
    if mangoes:
        for dx, dy in ((-250, -430), (-60, -400), (250, -430), (90, -560), (-160, -620)):
            mango(c, dx, dy, 0.9)
    c.restore()


def paint(c):
    x0, x1 = -900, 6000
    vgrad(c, -900, GY, (0, '#57b6e6'), (0.55, '#a6dcf0'), (0.88, '#fdeec6'), (1, '#ffe3a6'))
    c.paint()
    r = random.Random(4)
    for col, base, amp, hh in (('#b8d9a0', GY - 60, 60, 1.0), ('#93c67c', GY - 10, 42, 1.6)):
        c.move_to(x0, 2900)
        for i in range(int((x1 - x0) / 40) + 1):
            x = x0 + i * 40
            c.line_to(x, base - 90 - amp * math.sin(x / 330 * hh) - amp * 0.5 * math.sin(x / 140 * hh + 2))
        c.line_to(x1, 2900)
        c.close_path()
        fill(c, col)
    for x, s in ((-420, 0.7), (1120, 0.62), (1640, 0.8), (2880, 0.66), (3150, 0.5), (4240, 0.75), (5520, 0.8)):
        tree(c, x, GY - 20, s)
    c.move_to(x0, 2900)
    for i in range(int((x1 - x0) / 30) + 1):
        x = x0 + i * 30
        c.line_to(x, GY - 14 + 7 * math.sin(x / 120))
    c.line_to(x1, 2900)
    c.close_path()
    vgrad(c, GY, 2300, (0, '#e9b765'), (0.12, '#dba351'), (1, '#a86a36'))
    c.fill()
    for i in range(420):                                              # grass and small stones
        x, y = r.uniform(x0, x1), GY + 30 + 900 * r.random() ** 1.6
        k = 0.6 + (y - GY) / 700
        if r.random() < 0.55:
            for a in (-0.5, 0, 0.5):
                stroke(c, [(x, y), (x + a * 26 * k, y - 42 * k)], 7 * k, r.choice(['#7fae4c', '#96c25a', '#6a9a42']))
        else:
            blob(c, x, y, 15 * k, 9 * k)
            fill(c, r.choice(['#c58d47', '#f2cb85', '#b87c3d']))
    tree(c, 150, GY + 4, 1.12, True)


WORLD = kit.Backdrop(-900, -900, 6900, 3800, paint)


def bush(img, cam, t, bites):
    """The juicy leaves, with a bite gone for every snip."""
    k = Clay(cam)
    x, y = XL + 400, GY

    def leaves(c):
        for i, (dx, dy, rr, a) in enumerate(((-88, -120, 62, -0.6), (-104, -190, 58, -0.4), (-60, -240, 58, -0.2), (0, -270, 64, 0.0), (70, -230, 62, 0.4), (90, -150, 64, 0.6), (0, -160, 74, 0.1), (-20, -80, 70, 0))):
            if i < bites:
                continue
            blob(c, x + dx + 4 * math.sin(t * 2 + i), y + dy, rr, rr * 0.62, a + 0.05 * math.sin(t * 3 + i))
            fill(c, ('#58a848', '#6cc257', '#4d9a40')[i % 3])
    k.add(lambda c: stroke(c, [(x, y), (x + 6, y - 90), (x, y - 180)], 18, '#6b8a3a', curve=True), 5)
    k.add(leaves, 14)
    k.onto(img, 0.3)


def umbrella(img, cam, x, y, s, a, t):
    k = Clay(cam)
    pl = lambda f: (lambda c: (c.translate(x, y), c.rotate(a), c.scale(s, s), f(c)))
    k.add(pl(lambda c: (stroke(c, [(0, -10), (0, 190)], 13, '#7a4a2e'), stroke(c, [(0, 188), (0, 226), (-38, 226), (-38, 200)], 13, '#7a4a2e', curve=True))), 4)

    def top(c):
        c.move_to(-190, 10)
        c.curve_to(-170, -150, 170, -150, 190, 10)
        for i in range(4):
            x1 = 190 - (i + 1) * 95
            c.curve_to(x1 + 70, -26, x1 + 25, -26, x1, 10)
        c.close_path()
        fill(c, '#ff5d73')
    k.add(pl(top), 18)

    def stripes(c):
        for dx in (-1, 1):
            c.move_to(0, -112)
            c.curve_to(dx * 60, -90, dx * 92, -40, dx * 95, 8)
            c.curve_to(dx * 70, -18, dx * 30, -20, 0, 8)
            c.close_path()
            fill(c, '#ffd23f')
    k.add(pl(stripes), 8)
    k.onto(img, 0.25)


def puffs(img, cam, x, y, u, n=9, r=170, seed=2, col='#f6dba8'):
    """A little cloud of dust."""
    if not 0 < u < 1:
        return
    q = random.Random(seed)
    with Flat(img, cam) as c:
        for i in range(n):
            a = PI + PI * i / (n - 1)
            d = r * (1 - (1 - u) ** 2) * q.uniform(0.8, 1.2)
            blob(c, x + math.cos(a) * d * 1.3, y + math.sin(a) * d * 0.45, 40 * (1 - 0.5 * u), 34 * (1 - 0.5 * u))
            fill(c, col, 0.8 * (1 - u))


def wind(img, t, u):
    if u < 0.02:
        return
    with Flat(img) as c:
        for i in range(7):
            y = 420 + i * 170 + 40 * math.sin(t * 1.4 + i)
            x = -900 + (t * 1500 + i * 510) % 2700
            stroke(c, [(x, y), (x + 180, y - 50), (x + 360, y + 44), (x + 560, y - 14)], 11, '#ffffff', 0.5 * u, curve=True)


def bits(img, cam, x, y, t, a):
    """Crumbs of leaf after a snip."""
    u = (t - a) / 0.6
    if not 0 < u < 1:
        return
    q = random.Random(int(a * 10))
    with Flat(img, cam) as c:
        for i in range(10):
            blob(c, x + q.uniform(-130, 90) * u, y + q.uniform(-120, 20) * u + 230 * u * u, 13, 7, q.uniform(0, 3) + 5 * u)
            fill(c, '#7fd05f', 1 - u * u)


def ring(img, cam, x, y, t, a):
    """Knock marks."""
    u = (t - a) / 0.45
    if not 0 < u < 1:
        return
    with Flat(img, cam) as c:
        for k in (0, 1):
            c.new_sub_path()
            c.arc(x, y, 50 + 90 * u + 34 * k, -2.5, -0.65)
            c.set_source_rgba(1, 1, 1, 0.9 * (1 - u))
            c.set_line_width(13)
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.stroke()


def built(t):
    f3, s2, r2 = A('f3'), A('s2'), A('r2')
    return dict(shell=after(t, f3 + 0.75, 0.55), c_shell=ramp(t, f3 + 1.5, 0.8), c_body=ramp(t, f3 + 1.9, 0.9), beak=after(t, s2 + 0.7, 0.5))


def frame(t):
    img = np.empty((H, W, 3), np.uint8)
    g = dict(t=t, x=X0, y=GY, s=1.25, **built(t))
    fx_, top, mid = None, [], []
    cam, rayu, blow, dusk, bites = Cam(540, 1010, 0.98, 540, 1080), 0.0, 0.0, 0.0, 0
    if t < S('intro'):                                               # ---- cold open: bonk!
        c1, c1b, c2, c2b, c3 = A('c1'), A('c1', 1), A('c2'), A('c2', 1), A('cliffhanger')
        cx, cy, z = keys(t, [(0, (480, 1010, 1.05)), (c1b - 0.3, (480, 1010, 1.05)), (c1b + 0.4, (470, 1120, 1.45)), (E_('c1', 1) + 0.1, (470, 1120, 1.45)), (c2 + 0.8, (640, 1030, 0.92)), (c3 - 0.1, (640, 1030, 0.92)), (c3 + 1.2, (580, 1060, 1.12))])
        cam = Cam(cx, cy, z, 540, 1080)
        fall = c1 - 0.42                                             # the mango lands just as she says it
        hd, bk, c1d = (X0 + 275, GY - 345), (X0 - 10, GY - 235), c1 + 0.62         # his head first, then his soft back
        if t < c1:
            v = clamp((t - fall) / 0.42)
            m = (lerp(585, hd[0], v), lerp(850, hd[1], v * v), 0.1 * math.sin(t * 7))
        elif t < c1d:
            v = (t - c1) / 0.62
            m = (lerp(hd[0], bk[0], v), lerp(hd[1], bk[1], v) - 4 * 190 * v * (1 - v), -4 * v)
        else:
            v = t - c1d
            m = (bk[0] - 400 * min(v, 0.62), min(GY - 40, bk[1] - 330 * v + 1300 * v * v), -4 - 6 * min(v, 0.62))
        mid.append(lambda c: mango(c, m[0], m[1], 1.15, m[2]))
        top.append(lambda: burst(img, cam, hd[0], hd[1] - 10, (t - c1 + 0.03) / 0.6, 12, 230, 3))
        wob = hit(t, c1d, 0.4)
        g.update(squash=1.6 * wob + 0.5 * math.sin(max(0, t - c1d) * 13) * math.exp(-max(0, t - c1d) * 2), dent=0.9 * ramp(t, c1d - 0.02, 0.1) * (1 - 0.35 * ramp(t, c2, 1)), worry=ramp(t, c1, 0.2), smile=lerp(0.6, -0.8, ramp(t, c1, 0.15)),
                 open=0.6 * hit(t, c1, 0.9), look=(0, -0.7) if t < c2 else (0.8, 0.0), blink=max(hit(t, c1 + 1.0, 0.25), hit(t, c2b + 1.0, 0.25)), nod=0.5 * hit(t, c1, 0.35))
        fxx = keys(t, [(c2 - 0.2, 1400), (E_('c2', 1), 1130), (S('intro'), 1090)])
        if t > c2 - 0.3:
            fx_ = dict(t=t, x=fxx, y=GY - 8, s=1.0, gait=0.8, dist=-fxx * 1.0, tongue=ramp(t, c2b, 0.4), look=(0.5, 0.4))
    elif t < S('f1'):                                                # ---- title
        u = t - A('t1')
        cam = Cam(X0 + 50, 1010, lerp(0.98, 1.08, ramp(t, S('t1') + 0.3, S('f1') - S('t1') - 0.3)), 540, 1100)
        g.update(squash=0.8 * math.sin(max(0, u) * 9) * math.exp(-max(0, u) * 3), smile=0.95, neck=0.5 * hit(t, A('t1') + 0.5, 1.6), nod=0.25 * math.sin(t * 6) * ramp(t, A('t1') + 0.4, 0.3), look=(0.1, -0.2))
        if u > -0.15:
            top.append(lambda: big_words(img, SC.TITLE, u + 0.15, 345, [70, 122], ['#ffffff', '#ffd23f']))
    elif t < S('f3'):                                                # ---- nowhere to hide; the umbrella
        f1, q, f2, f2b, f2c = A('f1'), A('f1', 1), A('f2'), A('f2', 1), A('f2', 2)
        cx, cy, z = keys(t, [(S('f1'), (X0 + 50, 1010, 1.05)), (f1 + 0.8, (X0 + 50, 1070, 1.25)), (f2 - 0.2, (X0 + 50, 1070, 1.25)), (f2 + 0.3, (X0 + 40, 1010, 1.05)), (S('f3'), (X0 + 40, 1010, 1.05))])
        cam = Cam(cx, cy, z, 540, 1080)
        on, fly = after(t, f2 - 0.05, 0.4), max(0.0, t - f2c + 0.15)
        blow = ramp(t, f2b - 0.3, 0.3) * (1 - ramp(t, S('f3') - 0.4, 0.3))
        g.update(worry=lerp(0.7, 0, ramp(t, f2 - 0.1, 0.2)) + ramp(t, f2b, 0.2), smile=lerp(lerp(-0.6, 1, ramp(t, f2, 0.2)), -0.8, ramp(t, f2b, 0.2)), look=(0.6 * math.sin(t * 2), 0) if t < q else (0.1, -0.2) if t < f2b else (0.4, -0.9),
                 neck=0.6 * ramp(t, f2c, 0.4), open=0.5 * hit(t, f2b, 0.8), blink=hit(t, q + 1.2, 0.25))
        if on > 0.02:
            shake = 0.12 * math.sin(t * 24) * ramp(t, f2b - 0.2, 0.2)
            top.insert(0, lambda: umbrella(img, cam, X0 - 30 + 420 * fly ** 1.4, GY - 455 - 620 * fly ** 1.7, 1.15 * on, shake + 1.5 * fly, t))
        top.append(lambda: qmark(img, cam, X0 - 60, 780, t - q))
    elif t < S('n1'):                                                # ---- the shell, the bones, the knock
        f3, f3b, f4, f4b = A('f3'), A('f3', 1), A('f4'), A('f4', 1)
        cx, cy, z = keys(t, [(S('f3'), (X0 + 40, 1010, 1.05)), (f3b - 0.2, (X0 + 40, 1040, 1.15)), (f3b + 0.8, (X0 + 20, GY - 200, 1.45)), (E_('f3', 1) + 0.2, (X0 + 20, GY - 200, 1.45)), (f4 + 0.3, (X0 + 40, 1060, 1.2))])
        cam = Cam(cx, cy, z, 540, 1080)
        land = f3 + 1.0
        kn = [f4 + (E_('f4') - f4) * k for k in (0.08, 0.38, 0.7)] + [f4b + 0.9 + 0.32 * k for k in range(3)]
        g.update(squash=0.9 * hit(t, land, 0.35) - 0.3 * sum(hit(t, a, 0.16) for a in kn), smile=1, look=(0.1, -0.7) if t < land + 0.4 else (0.2, 0), bones=ramp(t, f3b + 0.9, 0.5) * (1 - ramp(t, E_('f3', 1) + 0.1, 0.4)), open=0.4 * hit(t, land, 0.7), blink=hit(t, f3b + 0.4, 0.25), nod=0.3 * sum(hit(t, a, 0.2) for a in kn[3:]))
        top.append(lambda: burst(img, cam, X0, GY - 190, (t - land) / 0.7, 14, 330, 5))
        top.append(lambda: puffs(img, cam, X0, GY, (t - land) / 0.7))
        for a in kn[:3]:
            top.append(lambda a=a: ring(img, cam, X0, GY - 330, t, a))
        for a in kn[3:]:
            top.append(lambda a=a: ring(img, cam, X0 + 200, GY - 10, t, a))
    elif t < S('q1'):                                                # ---- the fox is here: hide!
        n1, n1b, n3, n3b, n3c, n4, n4b = A('n1'), A('n1', 1), A('n3'), A('n3', 1), A('n3', 2), A('n4'), A('n4', 1)
        cx, cy, z = keys(t, [(S('n1'), (X0 + 50, 1040, 1.1)), (n1 + 0.8, (640, 1040, 0.98)), (n1b + 0.4, (690, 1040, 0.98)), (n1b + 1.3, (700, 1090, 1.05)), (n3c + 0.6, (610, 1090, 1.12)), (S('q1'), (610, 1060, 1.0))])
        cam = Cam(cx, cy, z, 540, 1080)
        tk, lg = ramp(t, n3 + 0.3, 0.3), ramp(t, n3b + 0.3, 0.3)
        shut = hit(t, n3c + 0.6, 0.3)
        peep = ramp(t, n4b + 1.0, 0.5)
        shake = hit(t, n4 + 0.2, 0.9)
        g.update(tuck=tk * (1 - 0.75 * peep), legs_in=lg * (1 - 0.8 * peep), y=GY + 44 * 1.25 * lg * (1 - 0.8 * peep), worry=0.9 * (1 - peep), smile=lerp(-0.6, 0.9, peep), look=(0.8, -0.1), squash=0.6 * shut, ang=0.03 * math.sin(t * 18) * shake,
                 blink=hit(t, n1b + 1.5, 0.25), neck=0.0)
        fxx = keys(t, [(S('n1'), 1330), (n1 + 1.0, 1150), (n3 + 0.5, 1150), (n3b + 0.6, 1000), (n4 - 0.1, 985), (n4b, 985), (n4b + 0.7, 1000), (n4b + 2.2, 1750)])
        away = t > n4b + 0.35
        moving = t < n1 + 1.0 or n3 + 0.5 < t < n3b + 0.6 or t > n4b + 0.5
        fx_ = dict(t=t, x=fxx, y=GY - 8, s=1.0, face=1 if away else -1, gait=0.9 if moving else 0.0, dist=fxx if away else -fxx, sniff=max(hit(t, n1b, 2.0), ramp(t, n4 - 0.2, 0.2) * (1 - ramp(t, n4b - 0.2, 0.2))), down=ramp(t, n3 + 0.4, 0.6) * (1 - ramp(t, n4b - 0.2, 0.4)),
                   puzzled=ramp(t, n3c + 0.8, 0.3), tongue=0.8 * (1 - ramp(t, n3, 0.3)), blink=max(hit(t, n3 + 0.5, 0.2), hit(t, n4 + 1.2, 0.3)))
        top.append(lambda: qmark(img, cam, X0 + 30, 860, t - n1b - 1.0))
        top.append(lambda: burst(img, cam, X0 + 120, GY - 130, (t - n3c - 0.6) / 0.5, 10, 210, 7))
    elif t < S('s1'):                                                # ---- can he take it off?
        q1, q1b = A('q1'), A('q1', 1)
        cam = Cam(X0 + 50, 1050, lerp(1.1, 1.25, ramp(t, S('q1'), 4)), 540, 1080)
        tug = ramp(t, q1 + 0.4, 0.2) * (1 - ramp(t, q1b - 0.15, 0.2))
        g.update(smile=0.9 if t > q1b else 0.2, look=(-0.7, -0.5) if t < q1b else (0.2, 0), squash=0.35 * math.sin(t * 16) * tug - 0.6 * hit(t, q1b, 0.4), hop=-12 * abs(math.sin(t * 8)) * tug, worry=0.4 * tug, nod=0.28 * math.sin((t - q1b) * 11) * hit(t, q1b, 1.0) if t > q1b else 0.0,
                 s=1.25 * (1 + 0.08 * ramp(t, q1b + 0.7, 1.4)), blink=hit(t, q1b + 1.6, 0.3))
        top.append(lambda: burst(img, cam, X0, GY - 220, (t - q1b - 0.7) / 0.8, 12, 320, 9))
    elif t < S('g1'):                                                # ---- hungry; the beak
        s1, s2, s2b = A('s1'), A('s2'), A('s2', 1)
        x = keys(t, [(S('s1'), XL - 60), (s1 + 1.4, XL + 10), (s2b - 0.3, XL + 10), (s2b, XL + 24)])
        d = E_('s2', 1) - s2b
        sn = [s2b + d * k for k in (0.06, 0.4, 0.72)]
        bites = sum(t > a + 0.12 for a in sn)
        cx, cy, z = keys(t, [(S('s1'), (XL + 110, 1010, 0.98)), (s1 + 1.2, (XL + 150, 1050, 1.15)), (s2 + 0.2, (XL + 150, 1050, 1.15)), (s2 + 0.9, (XL + 210, 1110, 1.5)), (s2b - 0.3, (XL + 210, 1110, 1.5)), (s2b + 0.2, (XL + 170, 1060, 1.2))])
        cam = Cam(cx, cy, z, 540, 1080)
        gum = hit(t, E_('s1') - 1.0, 0.5) + hit(t, E_('s1') - 0.4, 0.5)
        chomp = sum(hit(t, a - 0.12, 0.32) for a in sn)
        chew = ramp(t, sn[2] + 0.3, 0.2) * abs(math.sin(t * 9)) * 0.25
        g.update(x=x, gait=1.0 if t < s1 + 1.4 else 0.0, dist=x, neck=0.55 * chomp + 0.3 * gum, open=0.9 * gum + 0.9 * chomp + chew, worry=0.6 * ramp(t, s1 + 1.4, 0.3) * (1 - ramp(t, s2, 0.3)), smile=lerp(0.2, 1, ramp(t, s2, 0.3)), look=(0.8, 0.1), blink=max(hit(t, s1 + 1.0, 0.25), hit(t, sn[2] + 0.7, 0.6)))
        top.append(lambda: burst(img, cam, XL + 300, GY - 205, (t - s2 - 0.75) / 0.6, 12, 190, 4))
        for a in sn:
            top.append(lambda a=a: bits(img, cam, XL + 330, GY - 190, t, a + 0.1))
    elif t < S('r1'):                                                # ---- upside down
        g1, g1b, g2, g2b = A('g1'), A('g1', 1), A('g2'), A('g2', 1)
        d = E_('g2', 1) - g2b
        flop = g2b + 0.72 * d
        cx, cy, z = keys(t, [(S('g1'), (XR + 20, 1030, 1.05)), (g1b, (XR + 20, 1080, 1.25)), (g2, (XR + 20, 1080, 1.25)), (g2b, (XR + 20, 1040, 1.1)), (S('r1'), (XR + 30, 1030, 1.1))])
        cam = Cam(cx, cy, z, 540, 1080)
        rock = 0.10 * math.sin(t * 3)
        push = hit(t, g2 + 0.2, 1.2) + ramp(t, g2b - 0.2, 0.2) * (1 - ramp(t, flop, 0.1))
        w = max(0.0, t - g2 - 0.7)
        amp = ramp(t, g2 + 0.6, 0.4) * lerp(0.2, 0.55, ramp(t, g2b, flop - g2b))
        an = PI + rock * (1 - ramp(t, g2 + 0.6, 0.3)) - amp * math.sin(w * 5.2) * (t > g2 + 0.6)
        if t > flop:                                                # over he goes, back on his feet
            v = clamp((t - flop) / 0.42)
            an0 = PI - lerp(0.2, 0.55, 1) * math.sin((flop - g2 - 0.7) * 5.2)
            an = lerp(an0, 2 * PI, v * v)
        up = t > flop + 0.42
        ok = ramp(t, flop + 0.4, 0.2)
        g.update(x=XR, ang=an, hop=-150 * hit(t, flop, 0.42), kick=(1.0 - ok), neck=0.9 * push * (1 - ok), worry=0.9 * (1 - ok), smile=lerp(-0.7, 1, ok), open=0.5 * hit(t, g1 + 0.1, 0.9) + 0.6 * hit(t, flop + 0.45, 1.0), look=(0.3 * math.sin(t * 5), 0.3), squash=0.9 * hit(t, flop + 0.42, 0.35), blink=max(hit(t, g1b + 1, 0.25), hit(t, flop + 1.3, 0.3)))
        top.append(lambda: puffs(img, cam, XR, GY, (t - flop - 0.4) / 0.7, 11, 240))
        top.append(lambda: burst(img, cam, XR, GY - 200, (t - flop - 0.42) / 0.7, 14, 330, 6))
        top.append(lambda: qmark(img, cam, XR - 30, 830, t - E_('g1', 1) + 0.5))
    elif t < S('h1'):                                                # ---- everything he has now
        r, r2 = [A('r1', i) for i in range(4)], A('r2')
        cam = Cam(XR + 40, 1010, lerp(1.05, 1.13, ramp(t, S('r1'), 7)), 540, 1080)
        joy, rayu = kit.cheer(t, r2, S('h1'))
        dn = hit(t, r[0] + 0.1, 0.5)
        g.update(x=XR, smile=1, tuck=hit(t, r[1] + 0.25, 1.1) ** 0.6 if hit(t, r[1] + 0.25, 1.1) > 0 else 0.0, neck=0.95 * hit(t, r[3] + 0.3, 1.5), open=0.8 * (hit(t, r[2] + 0.5, 0.3) + hit(t, r[2] + 0.85, 0.3)), look=(0.2, -0.1), squash=0.5 * dn)
        g.update({k: v for k, v in joy.items() if t >= r2})
        top.append(lambda: burst(img, cam, XR, GY - 260, (t - r[0] - 0.1) / 0.6, 12, 300, 2))
        top.append(lambda: burst(img, cam, XR + 150, GY - 150, (t - r[1] - 0.25) / 0.6, 9, 170, 3))
        top.append(lambda: burst(img, cam, XR + 330, GY - 200, (t - r[2] - 0.5) / 0.6, 9, 150, 13))
        top.append(lambda: burst(img, cam, XR + 380, GY - 210, (t - r[3] - 0.7) / 0.6, 9, 150, 14))
        top.append(lambda: kit.confetti(img, t - r2, ramp(t, S('h1') - 0.3, 0.5)))
    else:                                                            # ---- heart to heart
        h1, h2, h2b, h2c = A('h1'), A('h2'), A('h2', 1), A('h2', 2)
        cx, cy, z = keys(t, [(S('h1'), (XH + 50, 1000, 1.05)), (h2 - 0.4, (XH + 50, 1020, 1.12)), (h2c, (XH + 50, 1060, 1.25)), (TOTAL - 1.6, (XH + 70, 1080, 1.42))])
        cam = Cam(cx, cy, z, 540, 1090)
        dusk = ramp(t, h1 - 0.2, 2.4)
        hide = ramp(t, h2 + 1.5, 0.9) * (1 - ramp(t, h2c + 0.5, 1.4))
        g.update(x=XH, tuck=hide, legs_in=hide, y=GY + 55 * hide, smile=0.95, look=(0.15, -0.05) if t > h2 else (0.2 + 0.2 * math.sin(t), -0.2), neck=0.18 * ramp(t, h2c + 1.6, 1.0), blink=clamp(hit(t, h1 + 1.5, 0.35) + hit(t, h2 + 0.7, 0.4) + hit(t, h2c + 2.4, 0.45) + hit(t, TOTAL - 2.6, 0.6)), squash=0.06 * math.sin(t * 2))

    WORLD.onto(img, cam)
    if S('s1') <= t < S('g1'):
        bush(img, cam, t, bites)
    kit.rays(img, 540, 960, t, rayu, '#fff3b0')
    if fx_:
        k = Clay(cam)
        fox(k, **fx_)
        k.onto(img, 0.3)
    k = Clay(cam)
    tortoise(k, **g)
    k.onto(img, 0.32)
    for f in mid:
        k = Clay(cam)
        k.add(f, 12)
        k.onto(img, 0.2)
    if dusk:
        night(img, 0.6 * dusk, [(*cam.pt(XH + 40, GY - 160), 460 * cam.z)])
        kit.stars(img, t, dusk, 760)
        kit.lights(img, Cam(540, 960, 1), t, S('h1'), '#f2ff9a')
    wind(img, t, blow)
    for f in top:
        f()
    for b in ('s1', 'g1', 'h1'):
        kit.iris(img, t, S(b))
    return img


# ------------------------------------------------------------------ sound
def cues():
    return (('twist', 0.1, S('intro') - 0.1), ('playful', S('t1') + 0.3, A('f2', 1)), ('discovery', A('f3') + 0.2, S('n1')),
            ('playful', S('s1') + 0.2, S('g1')), ('triumph', A('r2'), S('h1')), ('wise', S('h1') + 0.1, TOTAL))


def fx():
    f4, f4b, s2b, g2b = A('f4'), A('f4', 1), A('s2', 1), A('g2', 1)
    kn = [f4 + (E_('f4') - f4) * k for k in (0.08, 0.38, 0.7)] + [f4b + 0.9 + 0.32 * k for k in range(3)]
    sn = [s2b + (E_('s2', 1) - s2b) * k for k in (0.06, 0.4, 0.72)]
    flop = g2b + 0.72 * (E_('g2', 1) - g2b)
    return ([(A('c1') - 0.02, 'boing'), (E_('cliffhanger', 1) + 0.15, 'gulp'), (A('t1') - 0.1, 'pop'), (A('f2') - 0.05, 'pop'), (A('f2', 1) - 0.3, 'whoosh'), (A('f2', 2), 'slide_up'),
             (A('f3') + 1.0, 'thud'), (A('f3', 1) + 0.9, 'sparkle'), (A('n3') + 0.3, 'pop'), (A('n3', 1) + 0.3, 'pop'), (A('n3', 2) + 0.6, 'thud'), (A('q1', 1) + 0.8, 'sparkle'),
             (E_('s1') - 1.0, 'gulp'), (A('s2') + 0.7, 'ding'), (A('g1') - 0.1, 'slide_down'), (A('g2') + 0.3, 'boing'), (flop, 'whoosh'), (flop + 0.42, 'thud'), (flop + 0.6, 'sparkle'),
             (A('r1') + 0.1, 'ding'), (A('r1', 1) + 0.25, 'pop'), (A('r1', 2) + 0.5, 'click'), (A('r1', 2) + 0.85, 'click'), (A('r1', 3) + 0.4, 'slide_up'), (A('r2') + 0.1, 'sparkle')]
            + [(a, 'click') for a in kn] + [(a, 'click') for a in sn])
