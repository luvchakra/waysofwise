"""The owl: scenes and sound. Words are in script_owl.py, the characters in owl_cast.py."""
import math
import random
import cairo
import cv2
import numpy as np
import kit
from kit import (A, E_, S, B, SC, TOTAL, W, H, Cam, Clay, Flat, blob, fill, stroke, rrect, lerp, clamp, pop, ramp, keys,
                 big_words, star, burst, night, chip, qmark)
from cast_kit import vgrad
from owl_cast import owl, mouse, face_at

PX, PY = 540, 1240                         # her place on the branch
GY = 2080                                  # the forest floor
LX = 800                                   # the heap of leaves
HX = 300                                   # the mouse hole, in the big root
MOON = (800, 330)
WX, WY, WW, WH = -1000, -1000, 3200, 4200


def make_world():
    buf = np.zeros((WH, WW, 4), np.uint8)
    s = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, WW, WH)
    c = cairo.Context(s)
    c.translate(-WX, -WY)
    vgrad(c, WY, GY, (0, '#141c4e'), (0.45, '#26418a'), (0.8, '#3f7f9f'), (1, '#4c9a93'))
    c.paint()
    g = cairo.RadialGradient(*MOON, 90, *MOON, 1000)
    g.add_color_stop_rgba(0, 0.85, 0.9, 1, 0.55)
    g.add_color_stop_rgba(1, 0.6, 0.75, 1, 0)
    c.set_source(g)
    c.paint()
    r = random.Random(4)
    for _ in range(170):
        q = r.uniform(2, 5.5)
        blob(c, r.uniform(WX, WX + WW), r.uniform(WY, 1100), q, q)
        fill(c, '#fff6df', r.uniform(0.4, 0.95))
    for layer, (col, n, w0) in enumerate((('#2f6680', 12, 46), ('#24536d', 9, 70))):      # far trees
        for i in range(n):
            x = WX + (i + 0.5) * WW / n + r.uniform(-60, 60)
            if abs(x - MOON[0]) < 170:
                continue
            w = w0 * r.uniform(0.8, 1.2)
            c.move_to(x - w * 0.5, WY)
            c.curve_to(x - w * 0.4, 600, x - w * 0.5, 1500, x - w, GY)
            c.line_to(x + w, GY)
            c.curve_to(x + w * 0.5, 1500, x + w * 0.4, 600, x + w * 0.5, WY)
            c.close_path()
            fill(c, col, 0.8)
    for i in range(26):                                             # bushes along the back
        x, q = WX + i * 130 + r.uniform(-30, 30), r.uniform(80, 150)
        for d in (-0.6, 0, 0.6):
            blob(c, x + d * q, GY - 30 - (24 if d == 0 else 0), q * 0.6, q * 0.62)
            fill(c, '#256456')
    c.rectangle(WX, GY - 30, WW, WY + WH - GY + 30)
    vgrad(c, GY - 30, GY + 620, (0, '#4e8a5a'), (0.4, '#3a6f4c'), (1, '#1f4636'))
    c.fill()
    for i in range(420):
        y = GY + 700 * r.random() ** 1.5
        x, q = r.uniform(WX, WX + WW), 0.8 + (y - GY) / 500
        for d in (-9, 0, 9):
            stroke(c, [(x + d * 0.4 * q, y), (x + d * q, y - 24 * q)], 4.5 * q, r.choice(['#6aa869', '#316247', '#7dba74']), 0.7)
    s.flush()
    return buf[:, :, :3].copy()


WORLD = None


def forest(img, cam, t):
    global WORLD
    if WORLD is None:
        WORLD = make_world()
    z = cam.z
    M = np.float32([[z, 0, cam.sx + (WX - cam.x) * z], [0, z, cam.sy + (WY - cam.y) * z]])
    cv2.warpAffine(WORLD, M, (W, H), dst=img, flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    k = Clay(cam)
    k.add(lambda c: (blob(c, *MOON, 96, 96), fill(c, '#fff3cf')), 26, 0.6)
    k.add(lambda c: [(blob(c, MOON[0] + dx, MOON[1] + dy, q, q), fill(c, '#eadcae')) for dx, dy, q in ((-30, -20, 17), (26, 30, 22), (34, -36, 11))], 4, 0.4)
    k.onto(img, 0)
    k = Clay(cam)                                                   # her tree
    bark = '#7a5a4c'

    def trunk(c):
        c.move_to(-190, -1000)
        c.curve_to(-120, 200, -150, 1300, -210, 1760)
        c.curve_to(-250, 1980, -420, GY + 40, -520, GY + 70)
        c.line_to(470, GY + 70)
        c.curve_to(420, GY + 10, 230, 2040, 170, 1800)
        c.curve_to(110, 1300, 140, 200, 90, -1000)
        c.close_path()
        fill(c, bark)
    k.add(trunk, 46)
    k.add(lambda c: (stroke(c, [(60, PY + 130), (330, PY + 40), (640, PY + 60), (980, PY + 6)], 74, bark, curve=True),
                     stroke(c, [(730, PY + 34), (820, PY - 40), (900, PY - 70)], 26, bark, curve=True)), 20)
    k.add(lambda c: [stroke(c, [(x, y), (x + 14, y + 70), (x - 6, y + 150)], 9, '#5f4439', 0.7, curve=True) for x, y in ((-60, 300), (30, 620), (-90, 900), (20, 1000), (-40, 1450), (60, 1640), (-120, 1650))])

    def leaves(c):
        for x, y, a in ((905, PY - 84, -0.5), (940, PY - 60, 0.4), (985, PY - 12, -0.2), (1000, PY + 22, 0.7), (870, PY - 96, -1.2), (700, PY + 90, 1.2)):
            blob(c, x, y + 3 * math.sin(t * 1.5 + x), 38, 18, a)
            fill(c, '#5fae6c')
    k.add(leaves, 6)
    k.onto(img, 0.3)


def hole(img, cam):
    """The mouse hole in the root."""
    with Flat(img, cam) as c:
        blob(c, HX, GY + 14, 92, 108)
        fill(c, '#54392f')
        blob(c, HX + 5, GY + 20, 78, 94)
        fill(c, '#1f1420')


def ground_lip(img, cam):
    """Grass in front of the hole, so the mouse can duck behind it."""
    k = Clay(cam)
    k.add(lambda c: (blob(c, HX, GY + 142, 200, 66), fill(c, '#3f7750')), 14, 0.6)
    k.onto(img, 0)


def leaf_heap(cl, t, shake=0.0, burst_=0.0):
    r = random.Random(7)
    L = []
    for i in range(34):
        q = r.random()
        x, y = r.uniform(-215, 215) * (1 - 0.62 * q), -150 * q + 22
        L.append((x, y, r.uniform(-1.5, 1.5), r.choice(['#e58a3c', '#d9603c', '#f0b445', '#c98a3a', '#b5532f']), r.uniform(-1, 1), r.uniform(0.6, 1.3)))
    for k in range(0, 34, 6):
        def d(c, k=k):
            for x, y, a, col, vx, vy in L[k:k + 6]:
                b = burst_
                px = LX + x + 6 * shake * math.sin(t * 26 + x) + vx * 330 * b
                py = GY + 34 + y + 4 * shake * math.sin(t * 31 + y) - 560 * vy * b * (1 - b) + 34 * b * (1 + abs(vx))
                blob(c, px, py, 58, 28, a + vx * 5 * b)
                fill(c, col)
        cl.add(d, 7)


def waves(img, cam, x0, y0, x1, y1, t, times, col='#fff1b8', w=9):
    """Sound rings that travel from (x0, y0) to (x1, y1)."""
    with Flat(img, cam) as c:
        an = math.atan2(y1 - y0, x1 - x0)
        D = math.hypot(x1 - x0, y1 - y0)
        for a in times:
            v = (t - a) / 0.9
            if 0 < v < 1:
                for k in range(3):
                    q = v - k * 0.1
                    if q > 0:
                        c.new_sub_path()
                        c.arc(x0, y0, 60 + (D - 60) * q, an - 0.42 * (1 - 0.6 * q), an + 0.42 * (1 - 0.6 * q))
                        c.set_line_width(w)
                        c.set_line_cap(cairo.LINE_CAP_ROUND)
                        c.set_source_rgba(*kit.rgb(col, 0.85 * math.sin(math.pi * min(1, v)) * (1 - 0.25 * k)))
                        c.stroke()


def torch(cl, x, y, ang, u):
    def pl(f):
        return lambda c: (c.translate(x, y), c.rotate(ang), c.scale(u, u), f(c))
    cl.add(pl(lambda c: (rrect(c, -20, -24, 120, 48, 14), fill(c, '#ff5d73'), c.move_to(94, -26), c.line_to(142, -46), c.line_to(142, 46), c.line_to(94, 26), c.close_path(), fill(c, '#ffd23f'))), 10)
    cl.add(pl(lambda c: (blob(c, 142, 0, 11, 43), fill(c, '#fffbe6'))), 3)


SLEEPY = ((180, 820, 26), (930, 760, 30), (1010, 1010, 22), (300, 1530, 28), (860, 1500, 32), (610, 1660, 25), (120, 1130, 20), (980, 1700, 24), (420, 640, 20))


def eyes_in_dark(img, cam, t, a, off=1.0):
    """Everybody the torch has woken up."""
    with Flat(img, cam) as c:
        for i, (x, y, r) in enumerate(SLEEPY):
            u = pop((t - a - i * 0.09) / 0.3) * off
            if u < 0.05:
                continue
            bl = 1.0 if (t * 0.9 + i * 0.37) % 1.9 < 0.1 else 0.0
            for s in (-1, 1):
                blob(c, x + s * r * 1.15, y, r * u, r * u * (1 - 0.9 * bl))
                fill(c, '#fff6c9')
                blob(c, x + s * r * 1.15, y + r * 0.1, r * 0.45 * u, r * 0.5 * u * (1 - 0.9 * bl))
                fill(c, '#1b1036')
                stroke(c, [(x + s * r * 0.3, y - r * 0.75), (x + s * r * 1.9, y - r * 1.35)], 8, '#1b1036', u)


def hit(t, a, d=0.5):
    return math.sin(clamp((t - a) / d) * math.pi) if t > a else 0.0


def after(t, a, d):
    return pop((t - a) / d) if t > a else 0.0


def built(t):
    f3, e2, q2, n3, r2 = A('f3'), A('e2'), A('q2'), A('n3'), A('r2')
    return dict(eyes=after(t, f3 + 0.7, 0.7), c_head=ramp(t, n3 + 0.2, 0.8), dish=after(t, e2 + 0.7, 0.7), fluff=after(t, q2 + 0.6, 0.8), c_wing=ramp(t, q2 + 0.5, 0.7), c_body=ramp(t, r2 - 0.1, 0.7))


def dark_at(t):
    """How dark the forest looks to her."""
    a = A('f3', 1)
    return lerp(0.8, 0.0, ramp(t, a + 0.1, 1.6))


def frame(t):
    img = np.empty((H, W, 3), np.uint8)
    g = dict(t=t, x=PX, y=PY, **built(t))
    cam = Cam(540, 1010, 1.0)
    top, over_dark, rayu, dark = [], [], 0.0, dark_at(t)
    ms = None                                                        # the mouse: (x, y, peek, scare, wave, look, in the hole)
    heap, shake, spill = t >= S('e1') and t < S('r1'), 0.0, 0.0
    beam = 0.0
    if t < B['intro']['start']:                                      # ---- cold open and cliffhanger
        c1, c1b, c2, c3 = A('c1'), A('c1', 1), A('c2'), A('cliffhanger')
        b1, b2 = c1 + 0.75, c1b + 0.45                               # the two bumps
        x = keys(t, [(0, 1500), (b1, 940), (b1 + 0.7, 1130), (b2 - 0.45, 1130), (b2, 940), (b2 + 0.9, 600), (b2 + 1.3, 540)])
        y = keys(t, [(0, 900), (b1, 1290), (b1 + 0.7, 1160), (b2 - 0.45, 1150), (b2, 1300), (b2 + 0.9, 1180), (b2 + 1.3, PY)])
        x -= 0
        sit = ramp(t, b2 + 0.95, 0.35)
        ouch = max(hit(t, b1, 0.6), hit(t, b2, 0.7))
        cx, cy, z = keys(t, [(0, (700, 1060, 0.9)), (b2 + 0.4, (700, 1060, 0.9)), (b2 + 1.6, (560, 1020, 0.95)), (c3 - 0.3, (560, 1020, 0.95)), (c3 + 1.3, (540, 960, 1.45))])
        cam = Cam(cx, cy, z, 540, 1010)
        g.update(x=x, y=y, fly=1 - sit, flap=math.sin(t * 13), ang=0.5 * ouch, squash=0.9 * ouch, worry=max(0.5, ouch), blink=1.0 if ouch > 0.25 else 0.0, bump=ouch, star=after(t, b2 + 0.5, 0.4), open=0.6 * ouch,
                 tilt=0.35 * math.sin(t * 1.7) * sit, s=1.15)
        for i, a in enumerate((b1, b2)):
            over_dark.append(lambda a=a, i=i: burst(img, cam, 870, 1130, (t - a) / 0.7, 10, 210, 3 + i))
        dark = lerp(0.62, 0.72, ramp(t, c2, 1.0))
    elif t < S('f1'):                                                # ---- title
        u = t - A('t1')
        cam = Cam(540, 1010, lerp(0.95, 1.06, ramp(t, S('t1') + 0.3, S('f1') - S('t1') - 0.3)), 540, 1090)
        g.update(squash=0.8 * math.sin(max(0, u) * 9) * math.exp(-max(0, u) * 3), wing=(0, 0.75 * ramp(t, A('t1') + 0.6, 0.3) * (1 - ramp(t, S('f1') - 0.45, 0.35)) * (1 + 0.15 * math.sin(t * 11))))
        dark = 0.4
        if u > -0.15:
            top.append(lambda: big_words(img, SC.TITLE, u + 0.15, 345, [70, 128], ['#ffffff', '#ffd23f']))
    elif t < S('f3'):                                                # ---- tiny eyes, a torch
        q, f2, f2b = A('f1', 1), A('f2'), A('f2', 1)
        cx, cy, z = keys(t, [(S('f1'), (540, 960, 1.06)), (S('f1') + 1.2, (540, 900, 1.6)), (q - 0.1, (540, 900, 1.6)), (f2 - 0.2, (540, 930, 1.3)), (f2b - 0.2, (560, 1060, 0.98)), (S('f3'), (560, 1060, 0.98))])
        cam = Cam(cx, cy, z, 540, 1010)
        dark = lerp(0.55, 0.8, ramp(t, f2 - 0.6, 0.6))
        on = ramp(t, f2 - 0.1, 0.3) * (1 - ramp(t, S('f3') - 0.35, 0.3))
        beam = on * (1 if t > f2 + 0.35 else 0)
        g.update(blink=1.0 if hit(t, q - 1.0, 0.2) > 0.3 or hit(t, q + 0.6, 0.2) > 0.3 else 0, worry=0.5 * (1 - on) + 0.9 * ramp(t, f2b, 0.3), wing=(0, 1.0 * on), open=0.6 * hit(t, f2b, 1.2), tilt=0.3 * math.sin(t * 1.5) * (1 - on))
        over_dark.append(lambda: qmark(img, cam, 540, 1130, t - q))
        if on > 0.05:
            sw = 0.16 * math.sin(t * 2.6)
            tx, ty = PX + 215, PY - 290

            def light():
                if beam:
                    with Flat(img, cam) as c:
                        c.translate(tx, ty)
                        c.rotate(-0.35 + sw)
                        gr = cairo.RadialGradient(140, 0, 20, 140, 0, 1100)
                        gr.add_color_stop_rgba(0, 1, 0.97, 0.7, 0.75)
                        gr.add_color_stop_rgba(1, 1, 0.95, 0.6, 0)
                        c.move_to(140, -40)
                        c.line_to(1300, -420)
                        c.line_to(1300, 420)
                        c.line_to(140, 40)
                        c.close_path()
                        c.set_source(gr)
                        c.fill()
                k = Clay(cam)
                torch(k, tx, ty, -0.35 + sw, pop(on))
                k.onto(img, 0.2)
            over_dark.append(light)
            over_dark.append(lambda: eyes_in_dark(img, cam, t, f2b - 0.15, on))
    elif t < S('n1'):                                                # ---- big eyes, moonlight
        f3, f3b = A('f3'), A('f3', 1)
        cx, cy, z = keys(t, [(S('f3'), (560, 1060, 0.98)), (f3 + 0.6, (540, 870, 1.55)), (f3b + 0.3, (540, 870, 1.55)), (S('n1'), (560, 960, 1.05))])
        cam = Cam(cx, cy, z, 540, 1010)
        g.update(look=(0, 0), blink=0.0, open=0.35 * hit(t, f3 + 1.0, 1.5), tilt=0.2 * math.sin(t * 1.6))
        for s in (-1, 1):
            over_dark.append(lambda s=s: burst(img, cam, PX + s * 60, PY - 400, (t - f3 - 0.8) / 0.7, 11, 170, 5 + s))
        if t > f3b:
            def drink():                                             # moonlight streams into her eyes
                with Flat(img, cam) as c:
                    r = random.Random(3)
                    for i in range(40):
                        a = f3b + r.uniform(-0.1, 2.2)
                        v = (t - a) / 1.1
                        if 0 < v < 1:
                            s = r.choice((-1, 1))
                            x1, y1 = PX + s * 58, PY - 402
                            star(c, lerp(MOON[0] + r.uniform(-70, 70), x1, v * v), lerp(MOON[1] + r.uniform(-60, 90), y1, v * v), r.uniform(9, 19), '#fff6cf', math.sin(math.pi * v), i)
            over_dark.append(drink)
    elif t < S('e1'):                                                # ---- the eyes are stuck; the neck turns
        n1, n1b, n2, n3, n3b, n3c, n4 = A('n1'), A('n1', 1), A('n2'), A('n3'), A('n3', 1), A('n3', 2), A('n4')
        cx, cy, z = keys(t, [(S('n1'), (560, 960, 1.05)), (n1 + 0.9, (540, 900, 1.45)), (n3 - 0.2, (540, 900, 1.45)), (n3 + 0.8, (540, 960, 1.2)), (S('e1'), (540, 980, 1.1))])
        cam = Cam(cx, cy, z, 540, 1010)
        strain = ramp(t, n1b - 0.1, 0.3) * (1 - ramp(t, n3 - 0.1, 0.3))
        e3 = E_('n3', 2)
        turn = keys(t, [(n3 + 0.9, 0), (n3 + 1.4, 40), (n3 + 1.8, 0), (n3b, 0), (n3b + 0.8, 120), (n3c, 150), (e3 - 0.2, 268), (e3 + 0.25, 268), (e3 + 0.75, 0), (n4 + 0.5, 0), (n4 + 1.4, 180), (n4 + 2.3, 180), (n4 + 3.0, 0)])
        g.update(turn=turn, shake=strain * (0.6 + 0.4 * math.sin(t * 3)), worry=0.9 * strain, blink=1.0 if hit(t, n2 + 0.7, 0.2) > 0.3 else 0, open=0.5 * hit(t, e3 + 0.7, 0.9), squash=0.2 * hit(t, n3 + 0.4, 0.4))
        ff = ramp(t, n1b - 0.6, 0.4) * (1 - ramp(t, n3 - 0.3, 0.3))
        if ff > 0.02:                                                # a firefly she cannot follow
            def fly():
                x, y = PX + 330 * math.sin((t - n1b) * 1.9), PY - 420 + 40 * math.sin(t * 5)
                with Flat(img, cam) as c:
                    gr = cairo.RadialGradient(x, y, 4, x, y, 62)
                    gr.add_color_stop_rgba(0, 1, 0.95, 0.5, 0.95 * ff)
                    gr.add_color_stop_rgba(1, 1, 0.9, 0.3, 0)
                    c.set_source(gr)
                    c.arc(x, y, 62, 0, 7)
                    c.fill()
                    blob(c, x, y, 11, 11)
                    fill(c, '#fffbe0', ff)
            top.append(fly)
        top.append(lambda: qmark(img, cam, PX, 1160, t - n2))
        for a, b, s in ((n3b, n3b + 0.8, 1), (n3c + 0.1, e3 - 0.2, 1)):
            if a < t < b + 0.3:
                def arrow(a=a, b=b):
                    v = ramp(t, a, b - a)
                    with Flat(img, cam) as c:
                        c.save()
                        c.translate(PX, PY - 560)
                        c.scale(1, 0.3)
                        c.arc(0, 0, 215, math.pi * 0.5, math.pi * 0.5 + 0.1 + 5.0 * v)
                        c.restore()
                        c.set_line_width(17)
                        c.set_line_cap(cairo.LINE_CAP_ROUND)
                        c.set_source_rgba(*kit.rgb('#ffd23f', 0.95 * (1 - ramp(t, b, 0.3))))
                        c.stroke()
                top.append(arrow)
        top.append(lambda: burst(img, cam, PX, PY - 400, (t - e3 - 0.75) / 0.7, 12, 230, 8))
    elif t < S('q1'):                                                # ---- the leaves, the dish, the mouse
        e1, e1b, e2, e2b, e3, e3b = A('e1'), A('e1', 1), A('e2'), A('e2', 1), A('e3'), A('e3', 1)
        cx, cy, z = keys(t, [(S('e1'), (540, 980, 1.1)), (e1 + 1.4, (660, 2010, 1.2)), (e1b - 0.4, (660, 2010, 1.2)), (e1b + 1.0, (600, 1305, 0.82)), (e2 - 0.1, (600, 1305, 0.82)), (e2 + 0.8, (540, 900, 1.45)),
                             (e2b + 0.1, (540, 900, 1.45)), (e2b + 1.1, (620, 1305, 0.82)), (e3b - 0.4, (620, 1305, 0.82)), (e3b + 0.5, (LX - 70, GY - 180, 1.45)), (S('q1'), (LX - 70, GY - 180, 1.45))])
        cam = Cam(cx, cy, z, 540, 1040)
        d = E_('e3') - e3
        taps = [e3 + d * k for k in (0.02, 0.27, 0.52, 0.77)]
        shake = max(hit(t, e1 + 0.8, 0.7), hit(t, e1 + 1.9, 0.6), *(hit(t, a, 0.25) for a in taps), hit(t, e2b + 0.6, 0.6), 0.5 * ramp(t, e3b - 0.2, 0.2) * (1 - ramp(t, e3b + 0.6, 0.3)))
        pk = after(t, e3b + 0.1, 0.5)
        ms = (LX, GY - 96, pk, 0.0, 0.0, (-0.4, -0.3 + 0.5 * math.sin(t * 2)), False) if t > e3b else None
        g.update(look=(0.35, 0.8) if t < e2 or t > e2b + 0.4 else (0, 0), tilt=0.7 * math.sin(t * 1.9) * ramp(t, e1b, 0.5) * (1 - ramp(t, e2 - 0.1, 0.3)) + 0.45 * ramp(t, e2b + 0.4, 0.5), worry=0.6 * ramp(t, e1b, 0.4) * (1 - ramp(t, e2, 0.4)),
                 open=0.4 * hit(t, e2 + 1.0, 1.0), blink=1.0 if hit(t, e1b + 1.2, 0.2) > 0.3 else 0)
        top.append(lambda: burst(img, cam, PX, PY - 400, (t - e2 - 0.8) / 0.7, 14, 260, 4))
        top.append(lambda: waves(img, cam, LX, GY - 80, PX, PY - 380, t, [e2b + 0.6, e2b + 1.3] + taps))
        top.append(lambda: burst(img, cam, LX, GY - 180, (t - e3b - 0.15) / 0.6, 10, 200, 6))
    elif t < S('r1'):                                                # ---- loud wings, soft feathers, the swoop
        q1, q1b, q2, q2b, q3, w1, w1b, w1c = A('q1'), A('q1', 1), A('q2'), A('q2', 1), A('q3'), A('w1'), A('w1', 1), A('w1', 2)
        cx, cy, z = keys(t, [(S('q1'), (LX - 70, GY - 180, 1.45)), (q1 + 0.3, (590, 1262, 0.8)), (q2 - 0.1, (590, 1262, 0.8)), (q2 + 0.8, (540, 1000, 1.12)), (q2b + 0.1, (540, 1000, 1.12)), (q2b + 1.0, (590, 1262, 0.8)),
                             (w1 - 0.1, (590, 1262, 0.8)), (w1 + 0.7, (560, 1780, 0.95)), (w1b + 0.7, (590, 1840, 1.02)), (w1c + 0.6, (575, 1880, 1.06)), (S('r1'), (575, 1880, 1.06))])
        cam = Cam(cx, cy, z, 540, 1040)
        # she tries, and goes back to her branch
        fly1 = ramp(t, q1 - 0.1, 0.25) * (1 - ramp(t, q2 - 0.75, 0.3))
        off1 = ramp(t, q1, 1.6) * (1 - ramp(t, q1b + 1.7, 1.0))
        glide = ramp(t, q2b + 1.0, 0.4)
        sw = ramp(t, w1 - 0.1, 0.55)
        gl = clamp((t - q2b - 1.0) / (w1 - q2b - 1.1))
        x = PX + 60 * off1
        y = PY - 70 * off1
        if glide > 0 and t > q2b:
            x = lerp(PX, PX + 300, 0.5 - 0.5 * math.cos(gl * math.pi)) if t < w1 - 0.1 else lerp(PX + 300, LX - 10, sw)
            y = lerp(PY, PY + 40, gl) + 24 * math.sin(gl * 7) if t < w1 - 0.1 else lerp(PY + 40 + 24 * math.sin(7), GY + 26, sw)
        land = ramp(t, w1 + 0.4, 0.3)
        fl = max(fly1, glide * (1 - land))
        g.update(x=x, y=y, fly=fl, flap=math.sin(t * 17) if t < q2 else 0.25 + 0.22 * math.sin(t * 1.7) + 0.7 * hit(t, w1 - 0.15, 0.5), look=(0.35, 0.8) if t < q2 or q2b < t < w1b else (0, 0) if t < q2b else (-0.9, 0.5), s=1.25,
                 ang=0.22 * hit(t, w1 - 0.1, 0.6), tilt=0.5 * ramp(t, w1c - 0.2, 0.4), worry=0.8 * ramp(t, q1b + 0.2, 0.3) * (1 - ramp(t, q2, 0.4)), blink=1.0 if hit(t, w1b + 0.9, 0.2) > 0.3 or hit(t, w1c + 0.8, 0.2) > 0.3 else 0.0,
                 turn=-32 * ramp(t, w1b + 0.4, 0.4), squash=0.7 * hit(t, w1 + 0.42, 0.4))
        if t < q2:
            d = E_('q1') - q1
            beats = [q1 + d * k for k in (0.42, 0.6, 0.78)] + [q1b + 0.2, q1b + 0.6]
            for s in (-1, 1):
                top.append(lambda s=s: waves(img, cam, g['x'] + s * 220, g['y'] - 180, LX + s * 40, GY - 130, t, beats, '#ff9ab0', 12))
        scare = ramp(t, q1b + 0.5, 0.25) * (1 - ramp(t, q2 - 0.2, 0.5))
        run = ramp(t, w1 + 0.05, 0.5)
        if t < w1 + 0.55:
            ms = (lerp(LX, HX, run), GY - 96 + 100 * run - 110 * math.sin(math.pi * run), 1.0, max(scare, ramp(t, w1 - 0.05, 0.1)), 0.0, (-0.5, -0.9) if scare > 0.3 else (0.5 * math.sin(t * 1.3), 0.1), run > 0.9)
        else:
            pk = 0.0 + 0.86 * after(t, w1b + 0.5, 0.5)
            ms = (HX, GY + 120, pk, 0.0, ramp(t, w1c, 0.3), (0.7, -0.4), True)
        spill = ramp(t, w1 + 0.35, 0.9)
        top.append(lambda: burst(img, cam, PX, PY - 180, (t - q2 - 0.7) / 0.8, 14, 330, 4, ('#f7e3bf', '#ffffff', '#ffd23f')))
        top.append(lambda: chip(img, 'noise: 0', 290, 1290, after(t, q3 + 0.1, 0.4) * (1 - ramp(t, w1 - 0.4, 0.25))))
        top.append(lambda: burst(img, cam, HX, GY + 20, (t - w1 - 0.55) / 0.6, 10, 190, 9))
    elif t < S('h1'):                                                # ---- everything she has now
        r = [A('r1', i) for i in range(4)]
        r2 = A('r2')
        cam = Cam(540, 1010, lerp(1.0, 1.08, ramp(t, S('r1'), 6)), 540, 1050)
        sp = max(hit(t, r[3] + 0.1, 1.7), ramp(t, r2 + 0.1, 0.3) * (1 - ramp(t, r2 + 2.4, 0.4)))
        g.update(turn=keys(t, [(r[1], 0), (r[1] + 0.45, 180), (r[1] + 0.7, 200), (r[2] - 0.1, 0)]), eyes=1 + 0.12 * hit(t, r[0], 0.4), dish=1 + 0.14 * hit(t, r[2], 0.45), fly=clamp(sp), flap=0.35 + 0.3 * math.sin(t * (4 if t < r2 else 13)), wide=0.86,
                 open=0.6 * ramp(t, r2, 0.2) * (1 - ramp(t, r2 + 2.4, 0.4)), squash=0.9 * math.sin((t - r2) * 9) * math.exp(-(t - r2) * 2.4) if t > r2 else 0, hop=-50 * abs(math.sin((t - r2 - 0.3) * 6)) * (1 - ramp(t, r2 + 1.8, 0.4)) if t > r2 + 0.3 else 0)
        rayu = ramp(t, r2 - 0.1, 0.5) * (1 - ramp(t, S('h1') - 0.4, 0.4))
        for s in (-1, 1):
            top.append(lambda s=s: burst(img, cam, PX + s * 60, PY - 400, (t - r[0] - 0.05) / 0.6, 9, 140, 12 + s))
            top.append(lambda s=s: burst(img, cam, PX + s * 260, PY - 220, (t - r[3] - 0.3) / 0.7, 9, 150, 15 + s, ('#f7e3bf', '#ffffff', '#ffd23f')))
        top.append(lambda: burst(img, cam, PX, PY - 400, (t - r[2] - 0.1) / 0.6, 12, 240, 14))
        top.append(lambda: kit.confetti(img, t - r2, ramp(t, S('h1') - 0.3, 0.5)))
    else:                                                            # ---- heart to heart, and a soft flight past the moon
        h1, h2, h2b = A('h1'), A('h2'), A('h2', 1)
        go = clamp((t - h2b - 0.3) / (TOTAL - 1.2 - h2b - 0.3))
        cx, cy, z = keys(t, [(S('h1'), (540, 1010, 1.08)), (h1 + 3.5, (560, 900, 0.9)), (h2 + 0.4, (560, 900, 0.9)), (h2b + 1.8, (640, 660, 0.95)), (TOTAL, (680, 560, 1.05))])
        cam = Cam(cx, cy, z, 540, 1030)
        u = go * go * (3 - 2 * go)
        fl = ramp(t, h2b + 0.1, 0.5)
        x = lerp(PX, 900, u) - 190 * math.sin(math.pi * u)
        y = PY - 560 * math.sin(u * math.pi * 0.62) if fl else PY
        g.update(x=x, y=y, s=lerp(1.25, 0.72, u), fly=fl, flap=0.3 + 0.35 * math.sin(t * 2.6), ang=0.1 * math.sin(math.pi * u), look=(0, 0.1), tilt=0.35 * math.sin(t * 1.1),
                 blink=1.0 if any(hit(t, a, 0.24) > 0.3 for a in (h1 + 1.4, h1 + 4.0, TOTAL - 2.6)) else 0.62 * hit(t, h2 + 0.5, 1.6))
        dark = 0.12

    forest(img, cam, t)
    kit.rays(img, 540, 900, t, rayu, '#fff3b0')
    floor = cam.pt(0, GY - 260)[1] < H
    if floor:
        hole(img, cam)
    if ms and not ms[6] and heap:
        k = Clay(cam)
        mouse(k, ms[0], ms[1], 1.0, t, ms[5], ms[3], ms[4], ms[2], -1 if t > S('q1') and t > A('w1') else 1)
        k.onto(img, 0.3)
    if ms and ms[6]:
        k = Clay(cam)
        mouse(k, ms[0], ms[1], 0.8, t, ms[5], ms[3], ms[4], ms[2])
        k.onto(img, 0)
    if floor:
        ground_lip(img, cam)
    if heap and floor:
        k = Clay(cam)
        leaf_heap(k, t, shake, spill)
        k.onto(img, 0.3)
    k = Clay(cam)
    owl(k, **g)
    k.onto(img, 0.25)
    if dark:
        fx_, fy_ = cam.pt(*face_at(g))
        night(img, dark, [(fx_, fy_ + 60, 330 * cam.z), (*cam.pt(*MOON), 200 * cam.z)])
    for f in over_dark:
        f()
    if t >= S('h1'):
        kit.lights(img, cam, t, S('h1'))
    for f in top:
        f()
    kit.iris(img, t, S('r1'))
    return img


# ------------------------------------------------------------------ sound
def cues():
    return (('twist', 0.1, S('intro') - 0.1), ('playful', S('t1') + 0.3, A('f2', 1)), ('discovery', A('f3', 1) - 0.2, S('n1')),
            ('reveal', S('q1') - 0.1, A('q2', 1) - 0.2), ('triumph', A('r2'), S('h1')), ('wise', S('h1') + 0.1, TOTAL))      # each once, then silence


def fx():
    d, q = E_('e3') - A('e3'), E_('q1') - A('q1')
    out = [(A('c1') + 0.75, 'thud'), (A('c1', 1) + 0.45, 'thud'), (E_('cliffhanger', 1) + 0.1, 'gulp'), (A('t1') - 0.1, 'pop'), (A('f2') + 0.35, 'click'), (A('f2', 1) - 0.1, 'pop'),
           (A('f3') + 0.75, 'pop'), (E_('f3', 1) - 0.2, 'sparkle'), (A('n3', 1), 'whoosh'), (A('n3', 2) + 0.2, 'whoosh'), (E_('n3', 2) + 0.7, 'ding'), (A('e1') + 0.8, 'tiptoe'), (A('e2') + 0.75, 'pop'), (E_('e2', 1) - 0.1, 'ting'),
           (A('e3', 1) + 0.1, 'boing'), (A('q2') + 0.65, 'pop'), (A('w1') + 0.35, 'splash'), (A('w1') + 0.6, 'pop'), (A('w1', 1) + 0.55, 'pop'), (A('r1', 1) + 0.1, 'whoosh'), (A('r2') + 0.1, 'sparkle')]
    out += [(A('e3') + d * k, 'click') for k in (0.02, 0.27, 0.52, 0.77)]
    return out + [(A('q1') + q * k, 'whoosh') for k in (0.42, 0.6, 0.78)]
