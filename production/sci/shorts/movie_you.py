"""You: scenes and sound. Words are in script_you.py, the character in kid_cast.py."""
import math
import random
import cairo
import cv2
import numpy as np
import kit
from kit import (A, E_, S, B, SC, TOTAL, W, H, Cam, Clay, Flat, blob, fill, stroke, rrect, lerp, clamp, pop, ramp, keys,
                 big_words, star, burst, night, chip, qmark)
from cast_kit import CLAY, vgrad, tuft
from kid_cast import kid, mango, big_hand, hand_at, head_at

GY = 1500                                  # the ground line
X0, SZ = 500, 1.6                          # where she stands, her size
MX, MY = 775, 800                          # the mango on its branch
WX, WY, WW, WH = -900, -900, 2900, 3600


def make_world():
    buf = np.zeros((WH, WW, 4), np.uint8)
    s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, WW, WH)
    c = cairo.Context(s)
    c.translate(-WX, -WY)
    vgrad(c, WY, 1300, (0, '#46a6e0'), (0.6, '#92d6f0'), (1, '#e9f6e3'))
    c.paint()
    r = random.Random(5)
    for i in range(9):
        x, y = WX + 120 + i * 340 + r.uniform(-80, 80), r.uniform(-560, 620)
        for dx, dy, q in ((-80, 8, 48), (-20, -16, 66), (55, 4, 54), (115, 16, 34)):
            blob(c, x + dx, y + dy, q * 1.25, q * 0.72)
            fill(c, '#ffffff', 0.55)
    for base, amp, per, ph, top, bot in ((1180, 110, 1300, 0.2, '#a8d8a0', '#93cb8c'), (1270, 70, 900, 2.4, '#86c878', '#76bd6a')):
        c.move_to(WX, WY + WH)
        for i in range(WW // 20 + 2):
            x = WX + i * 20
            c.line_to(x, base - amp * (0.5 + 0.5 * math.sin(2 * math.pi * x / per + ph)))
        c.line_to(WX + WW, WY + WH)
        c.close_path()
        vgrad(c, base - amp - 20, base + 200, (0, top), (1, bot))
        c.fill()
    for i in range(30):                                             # a low garden fence
        x = WX + i * 100
        rrect(c, x, 1236, 52, 170, 20)
        fill(c, '#fff4dc')
    c.rectangle(WX, 1290, WW, 22)
    fill(c, '#f3e2bf')
    c.rectangle(WX, 1392, WW, WY + WH - 1392)
    vgrad(c, 1392, 2100, (0, '#7cc85e'), (0.4, '#62b34d'), (1, '#3f8a3c'))
    c.fill()
    for i in range(330):
        y = 1420 + 1000 * r.random() ** 1.6
        x, q = r.uniform(WX, WX + WW), 0.7 + (y - 1420) / 600
        if i % 9 == 0:
            for k in range(5):
                blob(c, x + 9 * q * math.cos(k * 1.257), y + 9 * q * math.sin(k * 1.257), 6.5 * q, 6.5 * q)
                fill(c, ('#ffffff', '#ffd9e6', '#fff0a8')[i % 3])
            blob(c, x, y, 5 * q, 5 * q)
            fill(c, '#ffb52e')
        else:
            for d in (-10, 0, 10):
                stroke(c, [(x + d * 0.4 * q, y), (x + d * q, y - 26 * q)], 4.5 * q, r.choice(['#8fd86e', '#4c9c42', '#a4e282']), 0.75)
    s.flush()
    return buf[:, :, :3].copy()


WORLD = None


def garden(img, cam):
    global WORLD
    if WORLD is None:
        WORLD = make_world()
    z = cam.z
    M = np.float32([[z, 0, cam.sx + (WX - cam.x) * z], [0, z, cam.sy + (WY - cam.y) * z]])
    cv2.warpAffine(WORLD, M, (W, H), dst=img, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def sun(img, cam, hot=0.0, k=0.0):
    x, y = 110, 610
    if hot > 0.02:
        with Flat(img, cam) as c:
            g = cairo.RadialGradient(x, y, 60, x, y, 520)
            g.add_color_stop_rgba(0, 1, 0.8, 0.25, 0.85 * hot)
            g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
            c.set_source(g)
            c.arc(x, y, 520, 0, 7)
            c.fill()
    q = Clay(cam)
    r = 84 + 20 * hot
    q.add(lambda c: (blob(c, x, y, r, r), fill(c, '#ffd34d' if k < 0.5 else '#fff0c4')), 28, 0.7)
    q.onto(img, 0)


def tree(img, cam, t, fruit=True):
    k = Clay(cam)
    sway = 5 * math.sin(t * 1.3)
    k.add(lambda c: (stroke(c, [(1130, GY + 10), (1080, 1100), (1120, 500)], 120, '#8f6446', curve=True), stroke(c, [(1090, 860), (960, 700), (770 + sway, 640)], 40, '#8f6446', curve=True)), 22)
    P = ((760, 560, 104), (880, 470, 130), (1010, 400, 140), (1150, 420, 150), (930, 590, 110), (1080, 560, 130), (690, 610, 70))
    for i, (x, y, r) in enumerate(P):
        k.add(lambda c, x=x, y=y, r=r, i=i: tuft(c, x + sway, y, r, '#2f8f4a', '#4fb35f', seed=i), 13)
    k.onto(img, 0.3)
    k = Clay(cam)
    for x, y, s in ((960, 720, 0.8), (1075, 700, 0.72)):
        k.add(lambda c, x=x, y=y: stroke(c, [(x + sway, y - 100), (x + 12, y - 52)], 7, '#7b5233'))
        mango(k, x + sway * 0.6, y, s, 0.08 * math.sin(t * 1.6 + x), leaf=False)
    if fruit:
        k.add(lambda c: stroke(c, [(MX + sway, MY - 150), (MX + 18, MY - 62)], 8, '#7b5233'))
        mango(k, MX + sway * 0.4, MY, 1.0, 0.1 * math.sin(t * 1.6))
    k.onto(img, 0.3)


def pole(img, cam, u):
    k = Clay(cam)
    k.add(lambda c: (stroke(c, [(X0 + 172, GY + 18), (X0 + 172, GY + 18 - 800 * u)], 40, '#b98a4e'), blob(c, X0 + 172, GY + 20 - 800 * u, 34, 34), fill(c, '#d9a866')), 12)
    k.onto(img, 0.3)


def hand_lens(img, u, t, thumb, grip, fruit):
    """Her hand, up close, in a round picture."""
    if u < 0.02:
        return
    R, x, y = 335 * pop(u), 540, 980
    with Flat(img) as c:
        blob(c, x, y, R + 24, R + 24)
        fill(c, '#ffd23f')
        blob(c, x, y, R + 7, R + 7)
        fill(c, '#1b1036')
    layer = np.zeros((H, W, 3), np.uint8)
    layer[:] = (214, 176, 110)
    k = Clay(Cam(0, 0, 1, 0, 0))
    big_hand(k, x + 15, y + 70, 1.45, t, thumb, grip, (lambda cl: mango(cl, x + 10, y + 20 - 330 * (1 - fruit), 2.5, 0.1)) if fruit > 0.01 else None, col=CLAY)
    k.onto(layer, 0.3)
    m = np.zeros((H, W), np.uint8)
    cv2.circle(m, (x, y), int(R), 255, -1, cv2.LINE_AA)
    m3 = cv2.merge([m] * 3)
    img[:] = cv2.add(cv2.multiply(img, 255 - m3, scale=1 / 255), cv2.multiply(layer, m3, scale=1 / 255))


def hit(t, a, d=0.5):
    return math.sin(clamp((t - a) / d) * math.pi) if t > a else 0.0


def after(t, a, d):
    return pop((t - a) / d) if t > a else 0.0


def exercise(t):
    """Bend (1) and stretch (-1): with the words, and again with the child."""
    v = 0.0
    for i in (1, 2):
        a, e = A('j3', i), E_('j3', i)
        m = a + (e - a) * 0.45
        v += ramp(t, a - 0.05, 0.3) * (1 - ramp(t, m, 0.25)) - ramp(t, m, 0.25) * (1 - ramp(t, e + 0.2, 0.3))
    a = E_('j4') + 0.1
    for k in (0, 1):
        b = a + k * 0.85
        v += ramp(t, b, 0.25) * (1 - ramp(t, b + 0.42, 0.2)) - ramp(t, b + 0.42, 0.2) * (1 - ramp(t, b + 0.8, 0.2))
    return v


def bendy(v):
    """Her arms and legs for v = 1 (bent) .. -1 (stretched up tall)."""
    d, u = max(v, 0), max(-v, 0)
    y = lerp(lerp(-112, -200, d), -392, u)
    x = lerp(lerp(98, 132, d), 118, u)
    return dict(crouch=1.0 * d, lh=(-x, y), rh=(x, y), feet=(-lerp(44, 66, d), lerp(44, 66, d)))


def frame(t):
    img = np.empty((H, W, 3), np.uint8)
    f3, j3, r2b, s2 = A('f3'), A('j3'), A('r2', 1), A('s2')
    g = dict(t=t, x=X0, y=GY, s=SZ, thumb=1.0 if t > S('s1') - 0.2 else 0.0, c_skin=ramp(t, s2 + 0.3, 1.0), c_hair=ramp(t, r2b - 0.1, 0.5), c_cloth=ramp(t, r2b + 0.05, 0.6))
    cam = Cam(540, 1010, 0.95)
    top, dusk, rayu, hot, up_, held, loose, front = [], 0.0, 0.0, 0.0, True, None, None, []
    if t < B['intro']['start']:                                      # ---- cold open and cliffhanger
        c1, c1b, c2, c2b, c3 = A('c1'), A('c1', 1), A('c2'), A('c2', 1), A('cliffhanger')
        fl = keys(t, [(0, 1.0), (c1 - 0.5, 0.45), (c1 + 0.2, 0.42), (c1 + 1.0, 1.0), (c1b - 0.7, 1.0), (c1b - 0.1, 0.35), (c1b + 0.15, 0.35), (c1b + 0.7, 1.0), (c2b - 0.1, 1.0), (c2b + 0.6, 0.6), (c2b + 1.3, 1.0)])
        plop = max(hit(t, c1 + 0.85, 0.4), hit(t, c1b + 0.6, 0.4))
        cx, cy, z = keys(t, [(0, (560, 1130, 1.0)), (c2 - 0.1, (560, 1130, 1.0)), (c2 + 0.9, (620, 1010, 0.98)), (c3 - 0.3, (620, 1010, 0.98)), (c3 + 1.3, (530, 1290, 1.6))])
        cam = Cam(cx, cy, z, 540, 1040)
        g.update(flop=fl, squash=1.1 * plop, worry=0.8, smile=-0.5, open=0.5 * max(hit(t, c1 + 0.3, 1.0), hit(t, c1b - 0.1, 0.9)), look=(0.7, -0.9) if c2 - 0.1 < t < c3 - 0.2 else (0, 0.1))
    elif t < S('f1'):                                                # ---- title
        u = t - A('t1')
        cam = Cam(520, 1230, lerp(1.12, 1.24, ramp(t, S('t1') + 0.3, S('f1') - S('t1') - 0.3)), 540, 1040)
        g.update(flop=0.92 + 0.08 * math.sin(t * 6), squash=0.8 * math.sin(max(0, u) * 9) * math.exp(-max(0, u) * 3), smile=0.9)
        if u > -0.15:
            top.append(lambda: big_words(img, SC.TITLE, u + 0.15, 345, [70, 118], ['#ffffff', '#ffd23f']))
    elif t < S('f3'):                                                # ---- jelly, a stick
        q, f2, f2b = A('f1', 1), A('f2'), A('f2', 1)
        cx, cy, z = keys(t, [(S('f1'), (520, 1230, 1.24)), (f2 - 0.4, (520, 1230, 1.24)), (f2 + 0.4, (540, 1120, 1.08))])
        cam = Cam(cx, cy, z, 540, 1040)
        cl = ramp(t, f2 + 0.05, 0.55)
        slide = ramp(t, f2b - 0.1, E_('f2', 2) - f2b - 0.1)
        fl = lerp(lerp(1.0, 0.12, cl), 1.0, slide)
        pu = after(t, f2 - 0.35, 0.35) * (1 - ramp(t, S('f3') - 0.3, 0.3))
        if pu > 0.02:
            front.append(lambda: pole(img, cam, pu))
        g.update(flop=fl, x=lerp(X0, X0 + 6, cl), rh=(lerp(98, 106, cl), lerp(-112, -236, cl)), worry=lerp(0.3, 0.9, slide) if t > f2 else 0.3, smile=lerp(0.2, 0.9, cl) if t < f2b - 0.1 else -0.6, open=0.6 * slide * (1 - ramp(t, S('f3') - 0.5, 0.3)), look=(0.5, -0.3) if cl > 0.5 and slide < 0.9 else (0, 0),
                 squash=0.25 * math.sin(t * 8) * (1 - cl) + 0.8 * hit(t, E_('f2', 2) - 0.1, 0.45))
        top.append(lambda: qmark(img, cam, X0 + 10, 1060, t - q))
    elif t < S('j1'):                                                # ---- bones
        f3b = A('f3', 1)
        cx, cy, z = keys(t, [(S('f3'), (540, 1120, 1.08)), (f3 + 1.3, (510, 1130, 1.3)), (S('j1'), (510, 1130, 1.3))])
        cam = Cam(cx, cy, z, 540, 1040)
        b = after(t, f3 + 0.9, 0.8)
        rise = after(t, f3 + 1.1, 0.7)
        g.update(flop=clamp(1 - rise), stiff=clamp(rise), bones=b, lh=(-190, -242), rh=(190, -242), hop=-60 * hit(t, f3 + 1.1, 0.5), smile=0.9, open=0.6 * hit(t, f3 + 1.2, 1.4))
        top.append(lambda: burst(img, cam, X0, GY - 330, (t - f3 - 1.1) / 0.8, 14, 330, 3))
        top.append(lambda: chip(img, '206 bones', 540, 1400, after(t, f3b + 0.6, 0.35) * (1 - ramp(t, S('j1') - 0.35, 0.25))))
    elif t < S('g1'):                                                # ---- stiff as a robot; knees and elbows
        j1, j1b, j2, j3b = A('j1'), A('j1', 1), A('j2'), A('j3', 1)
        cx, cy, z = keys(t, [(S('j1'), (510, 1130, 1.3)), (j1 + 0.8, (510, 1100, 1.12)), (S('g1'), (510, 1090, 1.1))])
        cam = Cam(cx, cy, z, 540, 1040)
        robot = ramp(t, j1b - 0.2, 0.3) * (1 - ramp(t, j2 - 0.1, 0.4))
        st = 1 - ramp(t, j3 + 0.7, 0.5)
        v = exercise(t)
        tick = math.sin(t * 7.5)
        p = bendy(v if t > j3b - 0.2 else 0)
        k = ramp(t, j3 + 1.0, 0.5)
        p['lh'], p['rh'] = tuple((lerp(s * 190, q[0], k), lerp(-242 + s * 42 * tick * robot, q[1], k)) for s, q in ((-1, p['lh']), (1, p['rh'])))
        g.update(p)
        g.update(stiff=st, bones=1 - ramp(t, S('j1') + 0.1, 0.5), ang=0.075 * tick * robot, joints=after(t, j3 + 0.7, 0.5) * (1 - ramp(t, E_('j3', 2) + 0.3, 0.4)), hop=-60 * abs(math.sin((t - j1) * 7)) * (1 - ramp(t, j1 + 0.8, 0.3)) if t > j1 else -26 * max(0, -v),
                 smile=lerp(0.9, -0.3, ramp(t, j1b, 0.4) * (1 - ramp(t, j3 + 0.7, 0.4))), worry=0.6 * ramp(t, j1b, 0.4) * (1 - ramp(t, j3 + 0.6, 0.4)), open=max(0.6 * hit(t, j1, 1.0), 0.5 * max(0, -v)))
        if t > j1 + 1.2 and v:
            g['hop'] = -30 * max(0, -v)
        top.append(lambda: qmark(img, cam, X0 + 10, 720, t - j2))
        for i, (px, py) in enumerate(((-120, -242), (120, -242), (-40, -74), (40, -74))):
            top.append(lambda px=px, py=py, i=i: burst(img, cam, X0 + px * SZ, GY + py * SZ, (t - j3 - 0.75) / 0.6, 8, 110, i))
    elif t < S('s1'):                                                # ---- the mango slips; a thumb
        g1, g1b, g2, g3, g3b = A('g1'), A('g1', 1), A('g2'), A('g3'), A('g3', 1)
        jump = g1 + 0.75
        got = jump + 0.42
        slip = g1b + 0.35
        cx, cy, z = keys(t, [(S('g1'), (510, 1090, 1.1)), (g1 + 0.6, (590, 1030, 1.0)), (S('s1'), (590, 1030, 1.0))])
        cam = Cam(cx, cy, z, 540, 1040)
        lu = ramp(t, g2 + 0.1, 0.45) * (1 - ramp(t, S('s1') - 0.4, 0.35))
        arm = ramp(t, jump - 0.05, 0.3)
        after_ = ramp(t, got + 0.35, 0.5)
        rx, ry = lerp(98, 168, arm), lerp(-112, -372, arm)
        rx, ry = lerp(rx, 150, after_), lerp(ry, -262, after_)
        again = ramp(t, g3b + 0.5, 0.3)
        g.update(crouch=0.9 * hit(t, g1 + 0.2, 0.6) + 0.5 * hit(t, jump + 0.85, 0.4), hop=-120 * hit(t, jump, 0.85), rh=(rx, ry), lh=(-lerp(98, 130, arm), lerp(-112, -200, arm)), smile=lerp(0.9, -0.6, ramp(t, slip, 0.2) * (1 - again)), worry=0.8 * ramp(t, slip, 0.2) * (1 - again),
                 open=max(0.7 * hit(t, jump, 1.3), 0.6 * hit(t, slip, 0.8)), look=(0.7, -0.8) if t < got + 0.3 else (0.8, 0.0) if t < slip else (0.7, 0.8), thumb=1.0 if again > 0.5 else 0.0)
        up_ = t < got
        hx, hy = hand_at(g, 1)
        if got <= t < slip or again > 0.5:
            held = (hx + 18, hy - 44, 1.0, 0.0)
        elif t >= slip:
            u = clamp((t - slip) / 0.55)
            hb = hand_at({**g, 'rh': (150, -262)}, 1)
            roll = ramp(t, slip + 0.5, 0.9)
            loose = (lerp(hb[0] + 18, hb[0] + 40, u) + 70 * roll, lerp(hb[1] - 44, GY - 24, u * u) - 50 * hit(t, slip + 0.55, 0.35), 1.0, 1.4 * u + 3 * roll)
        th = after(t, g3 + 0.1, 0.5)
        fr = ramp(t, g3b - 0.1, 0.45)
        gr = ramp(t, g3b + 0.35, 0.4)
        top.append(lambda: hand_lens(img, lu, t, th, gr, fr))
        top.append(lambda: qmark(img, cam, 395, 1035, t - A('g2', 1) - 0.2) if lu > 0.9 else None)
        top.append(lambda: burst(img, Cam(540, 960, 1, 540, 960), 330, 1000, (t - g3 - 0.15) / 0.7, 12, 210, 5))
        top.append(lambda: burst(img, cam, MX, MY, (t - got) / 0.6, 10, 160, 6))
        front.append(lambda: burst(img, cam, hx + 20, hy - 30, (t - slip) / 0.5, 7, 110, 7, ('#ffe58a', '#ffffff', '#ffb52e')))
    elif t < S('r1'):                                                # ---- hot, and then cool; a bite
        up_ = False
        s1, s2b, w1, w1b = A('s1'), A('s2', 1), A('w1'), A('w1', 1)
        cx, cy, z = keys(t, [(S('s1'), (590, 1030, 1.0)), (s1 + 1.2, (460, 1020, 1.08)), (s2 - 0.2, (460, 1020, 1.08)), (s2 + 0.9, (510, 960, 1.55)), (w1 - 0.1, (510, 960, 1.5)), (w1 + 1.0, (530, 940, 1.62))])
        cam = Cam(cx, cy, z, 540, 1040)
        cool = ramp(t, s2b + 0.2, 1.4)
        hot = ramp(t, S('s1') + 0.1, 1.2) * (1 - cool)
        bite = E_('w1') - 0.28
        lift = ramp(t, w1 + 0.1, bite - w1 - 0.1)
        mouth = lift * (1 - ramp(t, bite + 0.15, 0.4)) + hit(t, w1b + 1.0, 0.8)
        fan = hot * (1 - ramp(t, s2, 0.4))
        g.update(rh=(lerp(150, 62, mouth), lerp(-262, -300, mouth)), lh=(-lerp(98, 128, fan), lerp(-112, -330 + 34 * math.sin(t * 15), fan)), hot=hot, sweat=after(t, s2 + 0.9, 0.6) * (1 - ramp(t, w1 - 0.5, 0.4)), tilt=0.5 * math.sin(t * 2.2) * hot,
                 smile=lerp(-0.4, 0.95, cool) if hot > 0 or cool < 1 else 0.95, worry=0.7 * hot, blink=max(0.35 * hot, 0.95 * hit(t, s2b + 1.2, 0.9), 0.95 * hit(t, bite + 0.5, 1.4)), open=max(0.45 * hot * (0.6 + 0.4 * math.sin(t * 9)), 0.9 * lift * (1 - ramp(t, bite, 0.08))),
                 cheeks=ramp(t, bite, 0.12) * (0.75 + 0.25 * math.sin(t * 15)) * (1 - ramp(t, S('r1') - 0.5, 0.3)), look=(0.5, 0.4) if mouth > 0.5 else (0, 0))
        hx, hy = hand_at(g, 1)
        held = (hx + 6 + 10 * (1 - mouth), hy - lerp(44, 22, mouth), 1.0, ramp(t, bite, 0.06))
        if 0 < cool < 1:
            def breeze():
                with Flat(img) as c:
                    for i in range(6):
                        x = -500 + ((t * 620 + i * 330) % 2100)
                        y = 620 + i * 130 + 24 * math.sin(t * 2 + i)
                        stroke(c, [(x, y), (x + 120, y - 46), (x + 240, y + 40), (x + 380, y - 6)], 10, '#ffffff', 0.55 * math.sin(math.pi * cool), curve=True)
            top.append(breeze)
        top.append(lambda: burst(img, cam, hx, hy - 30, (t - bite) / 0.6, 12, 190, 8, ('#ffb52e', '#ffe58a', '#ffffff')))
    elif t < S('h1'):                                                # ---- everything she has now; who is she?
        r = [A('r1', i) for i in range(4)]
        r2 = A('r2')
        up_ = True
        cam = Cam(500, 1060, lerp(1.08, 1.16, ramp(t, S('r1'), 6)), 540, 1060)
        v = 0.9 * hit(t, r[1], 0.5) - 0.7 * hit(t, r[1] + 0.45, 0.6)
        g.update(bendy(v))
        th = ramp(t, r[2] - 0.05, 0.25) * (1 - ramp(t, r[3] - 0.15, 0.25))
        think = ramp(t, r2, 0.4) * (1 - ramp(t, r2b - 0.15, 0.2))
        yes = ramp(t, r2b, 0.2)
        L, R = g['lh'], g['rh']
        L = (lerp(L[0], -128, th), lerp(L[1], -262, th))
        R = (lerp(lerp(R[0], 128, th), 52, think), lerp(lerp(R[1], -262, th), -292, think))
        L = (lerp(L[0], -150, yes), lerp(L[1], -370, yes))
        R = (lerp(R[0], 150, yes), lerp(R[1], -370 + 22 * math.sin(t * 12), yes))
        g.update(lh=L, rh=R, bones=clamp(after(t, r[0] - 0.1, 0.3) * (1 - ramp(t, r[1] - 0.2, 0.25))), thumb=1 + 0.9 * th, sweat=after(t, r[3] + 0.1, 0.4) * (1 - ramp(t, r2 - 0.2, 0.3)), smile=0.9, tilt=0.6 * think, look=(0.3 * think, -0.7 * think),
                 open=0.8 * yes * (1 - ramp(t, r2b + 2.2, 0.4)), squash=0.9 * math.sin((t - r2b) * 9) * math.exp(-(t - r2b) * 2.4) if t > r2b else 0, hop=-70 * abs(math.sin((t - r2b - 0.4) * 6)) * (1 - ramp(t, r2b + 1.9, 0.4)) if t > r2b + 0.4 else -26 * max(0, -v))
        rayu = ramp(t, r2b - 0.1, 0.5) * (1 - ramp(t, S('h1') - 0.4, 0.4))
        for s in (-1, 1):
            top.append(lambda s=s: burst(img, cam, X0 + s * 205, GY - 430, (t - r[2] - 0.15) / 0.6, 9, 120, 12 + s))
            top.append(lambda s=s: burst(img, cam, X0 + s * 62, GY - 120, (t - r[1] - 0.05) / 0.6, 8, 110, 15 + s))
        top.append(lambda: qmark(img, cam, X0 + 235, 860, t - r2 - 0.3))
        top.append(lambda: burst(img, cam, X0, GY - 400, (t - r2b) / 0.8, 16, 430, 17))
        top.append(lambda: kit.confetti(img, t - r2b, ramp(t, S('h1') - 0.3, 0.5)))
    else:                                                            # ---- heart to heart, at dusk
        h1, h2, h2b, h2c = A('h1'), A('h2'), A('h2', 1), A('h2', 2)
        cx, cy, z = keys(t, [(S('h1'), (500, 1060, 1.16)), (h1 + 3.5, (540, 1000, 0.92)), (h2 + 0.4, (540, 1000, 0.92)), (TOTAL - 1.8, (505, 1000, 1.5))])
        cam = Cam(cx, cy, z, 540, 1060)
        dusk = ramp(t, h1 - 0.2, 2.2)
        w = ramp(t, h2c + 0.2, 0.4) * (1 - ramp(t, TOTAL - 1.7, 0.4))
        g.update(smile=0.95, tilt=0.35 * math.sin(t * 1.2), rh=(lerp(98, 160, w), lerp(-112, -356 + 0 * w, w) + 0), look=(0.2, -0.6) if h1 + 1.2 < t < h2 - 0.2 else (0, 0), blink=clamp(sum(hit(t, a, 0.35) for a in (h1 + 0.7, h2 + 1.0, h2b + 0.5, TOTAL - 2.7))))
        g['rh'] = (g['rh'][0] + 16 * w * math.sin(t * 9), g['rh'][1])

    garden(img, cam)
    sun(img, cam, hot)
    kit.rays(img, 540, 900, t, rayu, '#fff3b0')
    tree(img, cam, t, up_)
    if loose:
        k = Clay(cam)
        mango(k, *loose)
        k.onto(img, 0.3)
    k = Clay(cam)
    kid(k, **g)
    k.onto(img, 0.3)
    if held:
        k = Clay(cam)
        mango(k, held[0], held[1], held[2], 0.1, held[3])
        hx, hy = hand_at(g, 1)
        col = kit.mix(CLAY, '#b9774a', g['c_skin'])
        if t > S('s1') - 0.8:                                        # her thumb is in front of the mango
            k.add(lambda c: stroke(c, [(hx + 6, hy + 6), (hx - 8, hy - 24)], 24, col), 7)
        k.onto(img, 0.2)
    for f in front:
        f()
    if dusk:
        night(img, 0.6 * dusk, [(*cam.pt(*head_at(g)), 420 * cam.z)])
        sun(img, cam, 0, dusk)
        with Flat(img) as c:
            q = random.Random(9)
            for i in range(60):
                a = 0.5 + 0.5 * math.sin(t * q.uniform(0.8, 2.4) + i)
                star(c, q.uniform(20, W - 20), q.uniform(20, 820), q.uniform(4, 11), '#fff6df', (0.35 + 0.6 * a) * dusk, i)
        kit.lights(img, cam, t, S('h1'), '#ffe98a')
    for f in top:
        f()
    kit.iris(img, t, S('r1'))
    return img


# ------------------------------------------------------------------ sound
def cues():
    return (('twist', 0.1, S('intro') - 0.1), ('playful', S('t1') + 0.3, A('f2', 1)), ('discovery', A('f3', 1) - 0.2, S('j1')),
            ('reveal', S('g1') - 0.1, A('g3', 1) + 0.5), ('triumph', A('r2', 1), S('h1')), ('wise', S('h1') + 0.1, TOTAL))      # each once, then silence


def fx():
    out = [(A('c1') + 0.2, 'slide_down'), (A('c1', 1) + 0.15, 'slide_down'), (A('c1', 1) + 0.6, 'boing'), (E_('cliffhanger', 1) + 0.1, 'gulp'), (A('t1') - 0.1, 'pop'), (A('f2') - 0.3, 'pop'), (A('f2', 1), 'slide_down'), (E_('f2', 2) - 0.1, 'thud'),
           (A('f3') + 0.95, 'pop'), (A('f3') + 1.1, 'boing'), (E_('f3', 1) + 0.05, 'ding'), (A('j1', 1) + 0.1, 'whir'), (A('j3') + 0.75, 'pop'), (A('g1') + 0.75, 'boing'), (A('g1') + 1.2, 'pop'), (A('g1', 1) + 0.35, 'slide_down'), (A('g1', 1) + 0.9, 'thud'),
           (A('g3') + 0.12, 'pop'), (E_('g3', 1) - 0.4, 'click'), (A('s2') + 0.95, 'drips'), (A('s2', 1) + 0.4, 'whoosh'), (E_('w1') - 0.25, 'pop'), (E_('w1', 1) + 0.1, 'gulp'), (A('r1', 2) + 0.15, 'pop'), (A('r2', 1) + 0.1, 'sparkle')]
    for i in (1, 2):
        a, e = A('j3', i), E_('j3', i)
        out += [(a + 0.1, 'click'), (a + (e - a) * 0.45 + 0.1, 'pop')]
    return out
