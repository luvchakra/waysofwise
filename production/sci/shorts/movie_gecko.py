"""The gecko: scenes and sound. Words are in script_gecko.py, the characters in gecko_cast.py."""
import math
import random
import cairo
import cv2
import numpy as np
import kit
from kit import (A, E_, S, B, SC, TOTAL, W, H, Cam, Clay, Flat, blob, fill, stroke, rrect, lerp, clamp, ease, pop, mix, rgb, ramp, keys,
                 big_words, star, burst, night, chip, qmark)
from gecko_cast import gecko, cat, paw, moth, glue_bottle, draw_tail, GREEN

LAMP = (800, 40)


# ------------------------------------------------------------------ the wall
WX, WY, WW, WH = -500, -900, 2080, 3200


def make_world():
    buf = np.zeros((WH, WW, 4), np.uint8)
    s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, WW, WH)
    c = cairo.Context(s)
    c.translate(-WX, -WY)
    g = cairo.LinearGradient(0, WY, 0, WY + WH)
    g.add_color_stop_rgb(0, *mix('#33318a', '#33318a', 0))
    g.add_color_stop_rgb(0.55, *mix('#3a4bb0', '#3a4bb0', 0))
    g.add_color_stop_rgb(1, *mix('#3d5cc0', '#3d5cc0', 0))
    c.set_source(g)
    c.paint()
    # hand-printed little leaves on the wall
    for j in range(24):
        for i in range(14):
            x, y = WX + 40 + i * 160 + (80 if j % 2 else 0), WY + 40 + j * 140
            blob(c, x, y, 17, 8, -0.8)
            fill(c, '#8fb0e6', 0.13)
            blob(c, x + 17, y - 4, 13, 6, 0.6)
            fill(c, '#8fb0e6', 0.13)
    g = cairo.RadialGradient(LAMP[0], LAMP[1], 20, LAMP[0], LAMP[1], 1250)   # lamp light on the wall
    for a, al in ((0, 0.95), (0.12, 0.62), (0.4, 0.3), (1, 0)):
        g.add_color_stop_rgba(a, 1, 0.62, 0.34, al)
    c.set_source(g)
    c.set_operator(cairo.OPERATOR_SCREEN)
    c.paint()
    s.flush()
    return buf[:, :, :3].copy()


def window_(c):
    rrect(c, 0, -330, 400, 560, 26)
    fill(c, '#f3e3c8')


def sky(c):
    g = cairo.LinearGradient(0, -300, 0, 200)
    g.add_color_stop_rgb(0, 0.05, 0.07, 0.22)
    g.add_color_stop_rgb(1, 0.18, 0.2, 0.46)
    for x in (30, 210):
        for y in (-300, -35):
            rrect(c, x, y, 160, 235, 10)
    c.set_source(g)
    c.fill()
    c.save()
    for x in (30, 210):
        for y in (-300, -35):
            rrect(c, x, y, 160, 235, 10)
    c.clip()
    blob(c, 285, -190, 52, 52)
    fill(c, '#fff3cf')
    blob(c, 306, -204, 45, 45)
    fill(c, '#0f1336')
    r = random.Random(5)
    for _ in range(26):
        blob(c, r.uniform(30, 370), r.uniform(-300, 200), *(2 * [r.uniform(1.6, 4)]))
        fill(c, '#fff6df', 0.9)
    c.restore()


def lamp(c):
    x, y = LAMP
    rrect(c, x - 34, y - 160, 68, 58, 14)
    fill(c, '#b98a4e')
    stroke(c, [(x, y - 110), (x, y - 56)], 18, '#b98a4e')
    c.move_to(x - 46, y - 62)
    c.line_to(x + 46, y - 62)
    c.line_to(x + 92, y + 18)
    c.line_to(x - 92, y + 18)
    c.close_path()
    fill(c, '#ffb84a')


def bulb(c):
    x, y = LAMP
    g = cairo.RadialGradient(x, y + 28, 6, x, y + 28, 190)
    g.add_color_stop_rgba(0, 1, 0.97, 0.8, 0.95)
    g.add_color_stop_rgba(0.25, 1, 0.9, 0.6, 0.5)
    g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    c.set_source(g)
    c.arc(x, y + 28, 190, 0, 7)
    c.fill()
    blob(c, x, y + 26, 30, 30)
    fill(c, '#fffbe6')


def shelf(c):
    rrect(c, -480, 1895, 2040, 900, 10)      # a chest of drawers
    fill(c, '#8a5232')
    for x in (-440, 60, 560, 1060):
        rrect(c, x, 1935, 460, 330, 26)
        fill(c, '#a3643d')


def shelf_top(c):
    rrect(c, -480, 1840, 2040, 64, 18)
    fill(c, '#b8754a')
    for x in (-210, 290, 790, 1290):
        blob(c, x, 2030, 26, 26)
        fill(c, '#ffcf6b')


def pot(c):
    for a, l in ((-0.75, 190), (-0.3, 250), (0.15, 230), (0.6, 180)):
        tx, ty = 890 + math.sin(a) * l, 1700 - math.cos(a) * l
        stroke(c, [(890, 1720), (890 + math.sin(a) * l * 0.4, 1700 - l * 0.6), (tx, ty)], 9, '#3f8f58', curve=True)
        blob(c, tx, ty, 30, 62, a)
        fill(c, '#54b06c')


def pot2(c):
    c.move_to(800, 1700)
    c.line_to(980, 1700)
    c.line_to(955, 1842)
    c.line_to(825, 1842)
    c.close_path()
    fill(c, '#e2713f')
    rrect(c, 786, 1680, 208, 42, 14)
    fill(c, '#f08a53')


WORLD = None


def wall(img, cam):
    global WORLD
    if WORLD is None:
        WORLD = make_world()
    z = cam.z
    M = np.float32([[z, 0, cam.sx + (WX - cam.x) * z], [0, z, cam.sy + (WY - cam.y) * z]])
    cv2.warpAffine(WORLD, M, (W, H), dst=img, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

    def seen(x0, y0, x1, y1):
        a, b = cam.pt(x0, y0), cam.pt(x1, y1)
        return b[0] > 0 and a[0] < W and b[1] > 0 and a[1] < H
    if seen(0, -330, 400, 230):
        k = Clay(cam)
        k.add(window_, 9)
        k.onto(img)
        with Flat(img, cam) as c:
            sky(c)
    if seen(600, -220, 1000, 250):
        k = Clay(cam)
        k.add(lamp, 14)
        k.onto(img)
        with Flat(img, cam) as c:
            bulb(c)
    if seen(700, 1430, 1080, 1850):
        k = Clay(cam)
        k.add(pot, 7)
        k.add(pot2, 20)
        k.onto(img)


def front_shelf(img, cam):
    if cam.pt(0, 1840)[1] < H:
        k = Clay(cam)
        k.add(shelf, 14, 0.7)
        k.add(shelf_top, 14)
        k.onto(img, shadow=0.35, off=(0, 26))


def lens(img, u, press, t):
    """The magnifying glass on one toe: a forest of tiny hairs that press on to the wall."""
    if u < 0.02:
        return
    R, x, y = 315 * pop(u), 540, 960
    with Flat(img) as c:
        blob(c, x, y, R + 24, R + 24)
        fill(c, '#ffd23f')
        blob(c, x, y, R + 7, R + 7)
        fill(c, '#1b1036')
        blob(c, x, y, R, R)
        c.clip()
        c.set_source_rgb(*rgb('#24386f')[:3])
        c.paint()
        dy = 62 * press
        wall_y = y + 205                                             # the wall, seen from the side
        c.rectangle(x - 400, wall_y, 800, 300)
        fill(c, '#7f9fd8')
        c.rectangle(x - 400, wall_y, 800, 12)
        fill(c, '#a9c3f0')
        top = y - 120 + dy
        q = random.Random(3)
        for layer, (n, col, w) in enumerate(((21, '#6fae5a', 10), (19, '#a5dc84', 12), (17, '#d3f3b4', 13))):
            for i in range(n):
                hx = x - 350 + 700 * (i + 0.5 * (layer % 2)) / n + q.uniform(-6, 6)
                L = 250 + q.uniform(-10, 14)
                sway = 14 * math.sin(t * 2.4 + i * 0.7 + layer) * (1 - press) + 46 * press
                ty = min(top + 20 + L, wall_y - 2)
                stroke(c, [(hx, top + 10), (hx + sway * 0.2, (top + ty) / 2), (hx + sway, ty - 26)], w, col, curve=True)
                for s in (-1, 0, 1):                                 # each hair splits at its tip
                    stroke(c, [(hx + sway, ty - 28), (hx + sway + s * 12 + 6 * press, ty)], w * 0.42, col)
        rrect(c, x - 420, top - 400, 840, 430, 60)
        g = cairo.LinearGradient(0, top - 200, 0, top + 30)
        g.add_color_stop_rgb(0, *mix('#c5ec9f', '#ffffff', 0.2))
        g.add_color_stop_rgb(1, *mix('#79c95a', '#79c95a', 0))
        c.set_source(g)
        c.fill()
        blob(c, x - 130, y - 235, 90, 34, -0.5)
        fill(c, '#ffffff', 0.16)


# ------------------------------------------------------------------ the story
HOME = (540, 1010)
UPX, UPY = 560, 770               # where he runs to when his tail pops off
NEAR = (620, 520)                 # below the lamp


def colour(t):
    """What is already built."""
    return dict(pads=pop((t - A('f3') - 0.35) / 0.55) if t > A('f3') + 0.35 else 0.0, c_leg=ramp(t, A('f3') + 0.3, 0.6),
                eyes=pop((t - A('e2') - 0.55) / 0.6) if t > A('e2') + 0.55 else 0.0, c_head=ramp(t, A('e2') + 0.5, 0.6),
                c_tail=ramp(t, A('k2') + 0.2, 0.5), c_body=ramp(t, A('r2') - 0.1, 0.7), spots=pop((t - A('r2') - 0.35) / 0.6) if t > A('r2') + 0.35 else 0.0)


def moth_at(t, wide=1.0):
    return (LAMP[0] - 10 + 135 * wide * math.sin(t * 1.5), LAMP[1] + 95 + 55 * math.sin(t * 2.7 + 1))


def frame(t):
    img = np.empty((H, W, 3), np.uint8)
    g = dict(t=t, x=HOME[0], y=HOME[1], **colour(t))
    cam = Cam(540, 960, 1.0)
    dark, holes, m_on, extra = 0.0, [], True, []
    cat_kw = None
    top = []                      # things drawn over everything but the captions
    mx, my = moth_at(t)

    if t < B['intro']['start']:                                      # ---- cold open and cliffhanger
        c1, c2, c3 = A('c1'), A('c2'), A('cliffhanger')
        z = keys(t, [(0, 0.8), (c2 - 0.2, 0.8), (c2 + 1.6, 0.92), (c3 - 0.3, 0.92), (c3 + 1.2, 1.32)])
        again = A('c1', 1)
        slide1, slide2 = ramp(t, c1 - 0.5, again - c1 - 0.1), ramp(t, again + 0.1, 0.9)
        y = 560 + 330 * slide1 - 110 * ramp(t, again - 0.35, 0.4) + 330 * slide2
        y -= 60 * ramp(t, c2 + 1.5, 0.6) - 60 * ramp(t, c2 + 2.75, 0.5)
        sliding = max(math.sin(math.pi * slide1), math.sin(math.pi * slide2))
        cx, cy = keys(t, [(0, (540, 440)), (c2 - 0.2, (540, 440)), (c2 + 1.6, (600, 455)), (c3 - 0.3, (600, 455)), (c3 + 1.2, (560, 985))])
        cam = Cam(cx, cy, z, 540, 960)
        g.update(y=y, x=560, slip=sliding, worry=0.9, smile=lerp(-0.7, -0.5, slide2), open=0.75 * sliding, wig=0.1 + 0.3 * sliding,
                 look=(0.5, -0.8), ang=0.05 * math.sin(t * 9) * sliding, hop=0)
        extra.append(('streaks', y, sliding))
    elif t < S('f1'):                                                # ---- title
        u = t - A('t1')
        cam = Cam(540, 1010, lerp(0.86, 0.96, ramp(t, S('t1') + 0.3, S('f1') - S('t1') - 0.3)), 540, 1090)
        g.update(squash=0.8 * math.sin(max(0, u) * 9) * math.exp(-max(0, u) * 3), smile=0.8, wave=ramp(t, A('t1') + 0.6, 0.3) * (1 - ramp(t, S('f1') - 0.45, 0.35)))
        if u > -0.15:
            top.append(lambda: big_words(img, SC.TITLE, u + 0.15, 345, [70, 128], ['#ffffff', '#ffd23f']))
        m_on = False
    elif t < S('f3'):                                                # ---- smooth feet, glue
        q, gl = A('f1', 1), A('f2')
        cy, z, sy = keys(t, [(S('f1'), (1010, 0.96, 1090)), (S('f1') + 1.2, (1000, 1.1, 1000))])
        cam = Cam(540, cy, z, 540, sy)
        slip = (1 - ramp(t, q - 0.2, 0.5)) * ramp(t, S('f1'), 0.4)
        stuck = ramp(t, gl + 0.75, 0.3) * (1 - ramp(t, S('f3') - 0.25, 0.25))
        tug = math.sin(t * 13) * ramp(t, A('f2', 2) - 0.2, 0.3)
        g.update(slip=slip, y=HOME[1] + 24 * slip * abs(math.sin(t * 5)), worry=max(0.7 * slip, stuck), smile=0.4 - 0.9 * max(slip, stuck),
                 open=0.6 * stuck, look=(0, 1), pull=0, ang=0.05 * tug * stuck, squash=0.5 * tug * stuck)
        extra.append(('goo', stuck, tug))
        top.append(lambda: qmark(img, cam, 540, 640, t - q))
        bu = ramp(t, gl - 0.25, 0.35) * (1 - ramp(t, gl + 1.0, 0.35))
        if bu > 0.02:
            def bottle():
                k = Clay(cam)
                sq = math.sin(max(0, t - gl - 0.2) * 14) * 0.06
                glue_bottle(k, 850 + 420 * (1 - bu), 690, 0.75 + sq, 1.15)
                k.onto(img)
            top.append(bottle)
        m_on = False
    elif t < S('e1'):                                                # ---- toe pads and tiny hairs
        f3, f3b, f4, f5 = A('f3'), A('f3', 1), A('f4', 1), A('f5')
        foot = (708, 860)
        cx, cy, z = keys(t, [(S('f3'), (540, 1000, 1.1)), (f3 + 0.3, (540, 960, 1.15)), (f3b - 0.55, (560, 940, 1.2)), (f3b + 0.2, (*foot, 2.3)),
                             (E_('f4', 1) + 0.1, (*foot, 2.3)), (f5 + 0.5, (540, 900, 1.3)), (S('e1'), (540, 900, 1.3))])
        cam = Cam(cx, cy, z, 540, 1000)
        step = [0, 0, 0, 0]
        if t > f5:
            step[1] = ramp(t, A('f5', 1) + 0.5, 0.35) * (1 - ramp(t, E_('f5', 1) + 0.0, 0.2))
            for i in (0, 1):                                         # peel, and stick
                a, e = A('f6', i), E_('f6', i)
                mid = a + (e - a) * 0.55
                v = ramp(t, a, 0.3) * (1 - ramp(t, mid, 0.18))
                step[1 - i] = max(step[1 - i], v)
            for a in (A('f6', 2) + 0.9, E_('f6', 2) + 0.5):          # and with the child: both hands
                v = ramp(t, a, 0.3) * (1 - ramp(t, a + 0.5, 0.18))
                step[0], step[1] = max(step[0], v), max(step[1], v)
        g.update(curl=tuple(step), smile=0.8, look=(0.8 * step[1] - 0.8 * step[0], -0.4), open=0.0, wig=0.15)
        lu = ramp(t, f3b + 0.1, 0.5) * (1 - ramp(t, E_('f4', 1) + 0.15, 0.35))
        press = ramp(t, f4 + 0.1, 0.5)
        if lu > 0.02:
            top.append(lambda: lens(img, lu, press, t))
            top.append(lambda: chip(img, 'glue: 0', 540, 1370, ramp(t, E_('f4', 1) - 1.2, 0.4) * lu))
        for i in (0, 1):
            a, e = A('f6', i), E_('f6', i)
            mid = a + (e - a) * 0.55 + 0.16
            fx, fy = HOME[0] + (118 if i == 0 else -118) * 1.35, HOME[1] - 145
            top.append(lambda u=(t - mid) / 0.5, fx=fx, fy=fy, i=i: burst(img, cam, fx, fy, u, 8, 95, i))
        extra.append(('lifts', step))
        m_on = False
    elif t < S('d1'):                                                # ---- dark, big eyes
        e1, e2 = A('e1'), A('e2')
        open_ = ramp(t, e2 + 0.55, 0.6)
        cx, cy, z = keys(t, [(S('e1'), (540, 900, 1.3)), (e1 + 0.8, (560, 860, 1.1)), (e2 - 0.1, (550, 850, 1.15)), (e2 + 0.6, (540, 830, 1.55)), (S('d1'), (540, 830, 1.6))])
        cam = Cam(cx, cy, z, 540, 1000)
        dark = ramp(t, e1 + 0.3, 0.5) * lerp(0.92, 0.38, ramp(t, A('e2', 1), 1.0))
        hx, hy = cam.pt(540, 790)
        holes = [(hx, hy, 210 * cam.z)]
        lk = (math.sin(t * 2.6), -0.2)
        g.update(look=lk if open_ < 1 else (0.6 * math.sin(t * 1.6), -0.5 * abs(math.sin(t * 1.6))), worry=0.9 * ramp(t, e1 + 0.4, 0.4) * (1 - open_), smile=lerp(-0.3, 0.9, open_),
                 pupil=lerp(0.3, 1.0, ramp(t, A('e2', 1) + 0.1, 0.8)), open=0.5 * open_ * (1 - ramp(t, e2 + 1.6, 0.4)))
        if t < e1 + 1.2:
            g['smile'] = 0.3 * (1 - ramp(t, e1, 0.5))
        m_on = False
        for s, dl in ((-1, 0), (1, 0.1)):
            top.append(lambda s=s, dl=dl: burst(img, cam, 540 + s * 80, 772, (t - e2 - 0.6 - dl) / 0.6, 9, 120, 3 + s))
        a = A('e2', 1) + 0.5                                         # and there is the moth
        if t > a:
            v = (t - a) / (S('d1') - a)                              # it flutters in, and out again
            extra.append(('moth', 970 - 250 * math.sin(math.pi * v), 640 - 60 * v + 16 * math.sin(t * 4), 0.6))
    elif t < S('k1'):                                                # ---- dust, no eyelids, lick
        d1, d1b, d2, d3 = A('d1'), A('d1', 1), A('d2'), A('d3')
        cam = Cam(540, 830, 1.6, 540, 1000)
        dark = 0.38 * (1 - ramp(t, S('d1'), 0.8))
        hx, hy = cam.pt(540, 790)
        holes = [(hx, hy, 210 * cam.z)]
        land = d1 + 1.0
        lick = ramp(t, d3 - 0.05, 0.45) * (1 - ramp(t, E_('d3', 1) + 0.15, 0.35))
        wipe = math.sin((t - d3 - 0.4) * 8) * ramp(t, d3 + 0.4, 0.15) if t > d3 else 0
        dust = ramp(t, land - 0.1, 0.25) * (1 - ramp(t, d3 + 0.55, 0.9))
        strain = ramp(t, d1b + 0.2, 0.4) * (1 - ramp(t, d3 - 0.1, 0.3))
        done = ramp(t, E_('d3', 1) + 0.2, 0.4)
        g.update(dust=dust, lick=lick, wipe=wipe, worry=0.9 * strain, smile=lerp(lerp(0.8, -0.6, strain), 1.0, max(lick, done)), pupil=lerp(0.85, 0.5, strain),
                 look=(0.4 * math.sin(t * 7) * strain, 0.3 * strain), squash=0.25 * math.sin(t * 17) * strain * (1 - ramp(t, d2, 0.3)), open=0.5 * done * (1 - ramp(t, S('k1') - 0.3, 0.3)))
        extra.append(('dust', d1 - 0.3, land))
        top.append(lambda: qmark(img, cam, 540, 1085, t - d2))
        top.append(lambda: burst(img, cam, 618, 770, (t - E_('d3', 1) - 0.3) / 0.7, 10, 120, 7, ('#ffffff', '#ffe37a', '#bfe8ff')))
        m_on = False
    elif t < S('w1'):                                                # ---- the cat and the tail
        k1, k1b, k2, k3, k4 = A('k1'), A('k1', 1), A('k2'), A('k3'), A('k4')
        off = E_('k2') - 0.75                                              # the pop
        up = ramp(t, k1 - 0.1, 0.8) * (1 - ramp(t, A('k3', 2) + 0.2, 0.9))
        grab = ramp(t, k1b + 0.55, 0.45)
        run = ramp(t, off + 0.05, 0.9)
        cx, cy, z = keys(t, [(S('k1'), (540, 836.25, 1.6)), (k1 + 0.3, (520, 1130, 0.92)), (off - 0.1, (520, 1130, 0.92)), (off + 0.8, (520, 990, 0.92)),
                             (A('k3', 1) + 1.0, (520, 990, 0.92)), (A('k3', 2) + 0.9, (UPX, UPY + 25, 1.35)), (S('w1'), (UPX, UPY + 10, 1.3))])
        cam = Cam(cx, cy, z, 540, 1010)
        tug = math.sin(t * 12) * grab * (1 - ramp(t, off - 0.1, 0.1))
        tip = (HOME[0] - 27, HOME[1] + 420)
        gy = HOME[1] - 10 * abs(tug) - (HOME[1] - UPY) * run
        grow = pop((t - A('k4', 1) - 0.2) / 0.9) * 0.82 if t > A('k4', 1) + 0.2 else 0.0
        g.update(x=lerp(HOME[0], UPX, run), y=gy, dist=(HOME[1] - gy) if run else 0, gait=math.sin(math.pi * clamp(run * 1.02)) if 0 < run < 1 else 0,
                 worry=grab * (1 - run), smile=lerp(0.6, -0.7, grab) if t < off else lerp(-0.2, 1.0, run), open=0.7 * grab * (1 - ramp(t, off + 0.8, 0.4)), pupil=lerp(0.5, 0.85, grab * (1 - run)),
                 look=(-0.3 * grab, 0.9 * grab * (1 - run)), wig=0.12 * (1 - grab) + 0.05, tail=1.0 if t < off else max(0.07, grow), squash=0.35 * tug)
        fall = ramp(t, off + 0.05, 0.6)
        eye = (0.9, -0.5) if t < off else (0.75 + 0.2 * math.sin(t * 6.5), lerp(-0.2, 0.55, fall))
        reach = (tip[0], tip[1] - 14 + 6 * tug) if grab > 0.05 and t < off + 0.08 else None
        if reach and grab < 1:
            reach = (lerp(400, reach[0], grab), lerp(1700, reach[1], grab))
        cat_kw = dict(x=235, y=1440, look=eye if grab > 0.2 or t >= off else (0.9, -0.9), reach=reach, up=up, glee=grab if t < off else 0.3, paw2=0.6 + 0.4 * math.sin(t * 5) if t > off + 0.5 else 0)
        if t >= off:
            extra.append(('loose_tail', lerp(tip[0] + 10, 600, fall), lerp(1100, 1560, fall) - 150 * math.sin(math.pi * fall), t))
        top.append(lambda: burst(img, cam, HOME[0], HOME[1] + 130, (t - off) / 0.6, 12, 190, 9))
        top.append(lambda: burst(img, cam, UPX, UPY + 220, (t - A('k4', 1) - 0.5) / 0.8, 10, 140, 4, ('#c5ec9f', '#ffffff', '#ffd23f')))
        m_on = t > k3
    elif t < S('r1'):                                                # ---- up, up, up, snap
        w = [A('w1', i) for i in range(3)]
        snap = A('w2') + 0.12
        p = sum(ramp(t, a, 0.62) for a in w) / 3
        x, y = lerp(UPX, NEAR[0], p), lerp(UPY, NEAR[1], p)
        d = math.hypot(NEAR[0] - UPX, NEAR[1] - UPY) * p
        lunge = ramp(t, snap - 0.12, 0.12) * (1 - ramp(t, snap + 0.25, 0.5))
        moving = max(math.sin(math.pi * clamp((t - a) / 0.62)) for a in w)
        cam = Cam(*keys(t, [(S('w1'), (UPX, UPY + 10, 1.3)), (w[2] + 0.6, (690, 390, 1.25)), (snap - 0.1, (690, 380, 1.32)), (S('r1'), (680, 390, 1.38))]), 540, 1010)
        ate = t >= snap
        g.update(x=x, y=y - 85 * lunge, dist=d * 1.6, gait=moving, tail=0.82, wig=0.12, pupil=0.8, look=(0.5, -0.9) if not ate else (0, 0), ang=0.32 * p, smile=0.5 if not ate else 1.0,
                 open=0.95 * lunge if t < snap + 0.02 else 0, cheeks=ramp(t, snap, 0.1) * (0.75 + 0.25 * math.sin(t * 16)) * (1 - ramp(t, snap + 1.6, 0.4)))
        mx, my = lerp(moth_at(t, 0.8)[0], 757, ramp(t, w[2], 0.8)), lerp(moth_at(t, 0.8)[1], 112, ramp(t, w[2], 0.8))
        m_on = not ate
        top.append(lambda: burst(img, cam, 757, 120, (t - snap) / 0.6, 12, 170, 2, ('#fff0cf', '#ffd23f', '#ffffff')))
    elif t < S('h1'):                                                # ---- everything he has now
        r = [A('r1', i) for i in range(4)]
        r2 = A('r2')
        hit = lambda a: math.sin(clamp((t - a) / 0.5) * math.pi) if t > a else 0
        cam = Cam(540, 1010, lerp(1.0, 1.08, ramp(t, S('r1'), 6)), 540, 1030)
        g.update(tail=0.86, wig=0.12 + 0.5 * hit(r[3]) + 0.25 * hit(r[3] + 0.6), curl=(0.9 * hit(r[0]), 0.9 * hit(r[0] + 0.12), 0.9 * hit(r[0] + 0.05), 0.9 * hit(r[0] + 0.17)),
                 pupil=lerp(0.4, 1.0, hit(r[1])), smile=0.9, open=0.55 * ramp(t, r2, 0.2), look=(0, 0),
                 lick=ramp(t, r[2] + 0.05, 0.35) * (1 - ramp(t, r[2] + 1.15, 0.3)), wipe=math.sin(t * 9), squash=0.9 * math.sin(max(0, t - r2) * 9) * math.exp(-max(0, t - r2) * 2.4) if t > r2 else 0,
                 wave=ramp(t, r2 + 0.7, 0.3))
        if t > r2 - 0.1:
            extra.append(('rays', ramp(t, r2 - 0.1, 0.5) * (1 - ramp(t, S('h1') - 0.4, 0.4))))
        for i, (sx, sy) in enumerate(((-160, -145), (160, -145), (-160, 160), (160, 160))):
            top.append(lambda sx=sx, sy=sy, i=i: burst(img, cam, 540 + sx, 1010 + sy, (t - r[0] - 0.1) / 0.6, 7, 85, i))
        for s in (-1, 1):
            top.append(lambda s=s: burst(img, cam, 540 + s * 80, 770, (t - r[1] - 0.05) / 0.6, 9, 115, 12 + s))
        top.append(lambda: burst(img, cam, 535, 1330, (t - r[3] - 0.1) / 0.6, 9, 130, 21))
        if t > r2:
            def confetti():
                q = random.Random(33)
                v = t - r2
                with Flat(img) as c:
                    for i in range(80):
                        x0, sp, ph = q.uniform(0, W), q.uniform(420, 760), q.uniform(0, 6)
                        yy = -80 - q.uniform(0, 700) + sp * v
                        c.save()
                        c.translate(x0 + 40 * math.sin(v * 3 + ph), yy)
                        c.rotate(v * 4 + ph)
                        c.scale(1, 0.35 + 0.65 * abs(math.sin(v * 6 + ph)))
                        rrect(c, -11, -15, 22, 30, 5)
                        fill(c, q.choice(['#ffd23f', '#ff7d95', '#79c95a', '#5ab8ff', '#ffffff']), 1 - ramp(t, S('h1') - 0.3, 0.5))
                        c.restore()
            top.append(confetti)
        m_on = False
    else:                                                            # ---- heart to heart
        h1, h2, h2b = A('h1'), A('h2'), A('h2', 1)
        cx, cy, z = keys(t, [(S('h1'), (540, 990, 1.08)), (h1 + 3.5, (500, 660, 0.8)), (h2 + 0.5, (500, 640, 0.8)), (TOTAL - 2.0, (560, 730, 1.45))])
        cam = Cam(cx, cy, z, 540, 1010)
        climb = ramp(t, h1 + 0.6, 3.0)
        y = lerp(HOME[1], 760, climb)
        w = ramp(t, h2b + 0.5, 0.4) * (1 - ramp(t, TOTAL - 1.6, 0.4))
        g.update(y=y, x=lerp(540, 560, climb), dist=HOME[1] - y, gait=math.sin(math.pi * climb) ** 0.5 if 0 < climb < 1 else 0, tail=0.88, wig=0.14, pupil=0.75, smile=0.95,
                 look=(0.1 * math.sin(t), -0.5 * math.sin(math.pi * climb)), wave=w)
        m_on = False                                                 # he ate it
        dark = 0.22 * ramp(t, h1, 2.0)
        hx, hy = cam.pt(560, 700)
        holes = [(hx, hy, 380 * cam.z), (*cam.pt(*LAMP), 330 * cam.z)]

    wall(img, cam)
    for e in extra:
        if e[0] == 'rays' and e[1] > 0.01:
            with Flat(img) as c:
                for i in range(14):
                    a = i * math.pi / 7 + t * 0.25
                    c.move_to(540, 1010)
                    c.line_to(540 + 1500 * math.cos(a), 1010 + 1500 * math.sin(a))
                    c.line_to(540 + 1500 * math.cos(a + 0.22), 1010 + 1500 * math.sin(a + 0.22))
                    c.close_path()
                fill(c, '#ffe9a0', 0.26 * e[1])
        if e[0] == 'streaks' and e[2] > 0.05:
            with Flat(img, cam) as c:
                for s in (-1, 1):
                    for d in (-12, 12):
                        stroke(c, [(560 + s * 159 + d, e[1] - 200 - 190 * e[2]), (560 + s * 159 + d, e[1] - 180)], 7, '#ffffff', 0.34 * e[2])
        if e[0] == 'goo' and e[1] > 0.02:
            k = Clay(cam)

            def goo(c, u=e[1], tug=e[2]):
                for fx, fy in ((-118, -106), (118, -106), (-118, 120), (118, 120)):
                    x, y = HOME[0] + fx * 1.35, HOME[1] + fy * 1.35
                    for i in range(7):
                        a = i * 0.9
                        blob(c, x + math.cos(a) * 38 * u, y + math.sin(a) * 31 * u + 8, 27 * u, 23 * u)
                    blob(c, x, y + 58 * u, 13 * u, 34 * u)
                    fill(c, '#fff3b0')
            k.add(goo, 9)
            k.onto(img, 0.3)
    if m_on:
        k = Clay(cam)
        moth(k, mx, my, t, 1.0)
        k.onto(img)
    if cat_kw:
        k = Clay(cam)
        cat(k, t=t, **cat_kw)
        k.onto(img)
    k = Clay(cam)
    gecko(k, **g)
    k.onto(img)
    if cat_kw and cat_kw.get('reach'):       # her paw is round the tail, in front of it
        k = Clay(cam)
        paw(k, *cat_kw['reach'])
        k.onto(img, 0.3)
    for e in extra:
        if e[0] == 'loose_tail':
            k = Clay(cam)
            k.add(lambda c: (c.translate(e[1], e[2]), c.scale(1.35, 1.35), draw_tail(c, 0, 0, e[3] * 1.9, 0.75, 1.0, mix(GREEN, GREEN, 0))), 13)
            k.onto(img)
        if e[0] == 'moth':
            k = Clay(cam)
            moth(k, e[1], e[2], t, e[3])
            k.onto(img)
        if e[0] == 'dust':
            with Flat(img, cam) as c:
                q = random.Random(6)
                for i in range(26):
                    a = e[1] + q.uniform(-0.2, 0.7)
                    v = (t - a) / (e[2] - e[1])
                    sx, sy = q.uniform(820, 960), q.uniform(520, 760)
                    ox, oy = 618 + q.uniform(-26, 26), 775 + q.uniform(-26, 26)
                    if 0 < v < 1:
                        blob(c, lerp(sx, ox, ease(v)), lerp(sy, oy, ease(v)) + 26 * math.sin(v * 6 + i), q.uniform(4, 9), q.uniform(4, 8))
                        fill(c, '#c9b59b', 0.9)
    front_shelf(img, cam)
    if t >= S('h1'):                                                 # quiet night: a few floating lights
        with Flat(img, cam) as c:
            q = random.Random(9)
            for i in range(22):
                a = 0.5 + 0.5 * math.sin(t * q.uniform(0.8, 2) + i)
                star(c, q.uniform(-150, 1200), q.uniform(-200, 1500) - 14 * (t - S('h1')), q.uniform(7, 15), '#fff0c0', 0.55 * a * ramp(t, S('h1') + 0.5, 2), i)
    night(img, dark, holes)
    for f in top:
        f()
    kit.iris(img, t, S('r1'))
    return img


# ------------------------------------------------------------------ sound
def cues():
    return (('twist', 0.1, S('intro') - 0.1), ('playful', S('t1') + 0.3, A('f2', 1)), ('discovery', A('f3', 1) - 0.2, S('e1')),
                       ('reveal', S('k1'), A('k3', 2) + 0.5), ('triumph', A('r2'), S('h1')), ('wise', S('h1') + 0.1, TOTAL))              # each once, at a mood change, then silence


def fx():
    out = [(A('c1') - 0.4, 'slide_down'), (A('c1', 1) - 0.1, 'slide_down'), (E_('c2', 1), 'thud'), (E_('cliffhanger', 1) + 0.15, 'gulp'), (A('t1') - 0.1, 'pop'),
          (A('f1', 1) + 1.5, 'tiptoe'), (A('f2') + 0.55, 'splash'), (A('f2', 2) + 1.35, 'boing'), (A('f3') + 0.35, 'pop'), (A('f3') + 0.5, 'pop'), (A('f3', 1) + 0.1, 'whoosh'),
          (E_('f4', 1) + 0.1, 'ding'), (A('e1') + 0.3, 'click'), (A('e2') + 0.6, 'pop'), (A('e2') + 0.75, 'pop'), (E_('e2', 1), 'sparkle'), (E_('d2') + 0.15, 'tiptoe'),
          (E_('d3', 1) + 0.25, 'ting'), (E_('k1') + 0.02, 'meow'), (E_('k2') - 0.75, 'pop'), (E_('k2') - 0.7, 'boing'), (E_('k4', 1) - 0.4, 'sparkle'), (A('w2') + 0.1, 'clap'),
          (E_('w2', 1) + 0.1, 'gulp'), (A('r1', 3) + 0.2, 'boing'), (A('r2') + 0.1, 'sparkle')]
    for i in (0, 1):
        a, e = A('f6', i), E_('f6', i)
        out += [(a + (e - a) * 0.55 + 0.14, 'pop')]
    return out
