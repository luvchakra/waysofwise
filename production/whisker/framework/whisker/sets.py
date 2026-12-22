"""Reusable sets: the alley (with time of day) and the top-down puddle."""
import math, random
import numpy as np
import cairo
from PIL import Image, ImageFilter
from .art import *

# named spots in the alley (world coords, frame is 1080x1920 at zoom 1)
SPOTS = dict(
    CARD=(360, 1782), DRUM=(120, 1720), PUDDLE=(690, 1765), WSIT=(468, 1800), TSIT=(905, 1800),
    TSTAND=(590, 1735), TEA=(880, 1330), DUSTBIN=(150, 1360), SCRAP=(612, 1062), BRUNO_SPOT=(560, 1072),
    UNDER_WIN=(250, 1360), MID=(540, 1450), FAR=(540, 1060), ENTRY_LEFT=(40, 1400), ENTRY_RIGHT=(1150, 1560),
    CROW_PERCH=(190, 1172), SULTAN_WIN=(302, 640), COOLER=(870, 1650))


def smooth(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def lerp(a, b, t):
    return a + (b - a) * t


TOD = {
    'dusk': dict(sky=('#4a3f6e', '#e99a78', '#ffd49a', '#fff0c8'), sun=(1, 0.85, 0.55), glow=1.0, lamp=0.0,
                 tint=(1.0, 1.0, 1.0), rays=1.0),
    'sunset': dict(sky=('#5a3050', '#e9785a', '#ffb070', '#ffe0b0'), sun=(1, 0.7, 0.4), glow=1.0, lamp=0.2,
                   tint=(1.04, 0.96, 0.9), rays=1.0),
    'morning': dict(sky=('#7fb2e0', '#bfe0f0', '#fff2d0', '#fffaf0'), sun=(1, 0.97, 0.85), glow=0.0, lamp=0.0,
                    tint=(0.98, 1.0, 1.03), rays=0.7),
    'night': dict(sky=('#0b1230', '#1f2a5a', '#3b3f72', '#5a4d7a'), sun=(0.6, 0.65, 1.0), glow=1.0, lamp=1.0,
                  tint=(0.62, 0.68, 0.92), rays=0.0),
}

# ---------------------------------------------------------------- the alley set
def wall_pt(side, u, v):
    """side -1 left, 1 right; u 0 near..1 far; v 0 ground..1 top."""
    if side < 0:
        x = 400 * u
        top = -50 + 610 * u
        bot = 1560 - 560 * u
    else:
        x = 1080 - 400 * u
        top = -50 + 610 * u
        bot = 1560 - 560 * u
    return (x, bot + (top - bot) * v)


def wall_quad(ctx, side, u0, u1, v0, v1):
    poly(ctx, [wall_pt(side, u0, v0), wall_pt(side, u1, v0), wall_pt(side, u1, v1), wall_pt(side, u0, v1)])


def sky(ctx, t, tod='dusk'):
    P = TOD[tod]
    c = P['sky']
    ctx.rectangle(-400, -600, 1900, 1800)
    ctx.set_source(lin_grad(0, -200, 0, 1000, [(0, c[0]), (0.45, c[1]), (0.8, c[2]), (1, c[3])]))
    ctx.fill()
    r, g, b = P['sun']
    if tod == 'night':
        rnd = random.Random(1)
        for _ in range(60):
            setc(ctx, (1, 1, 0.9, rnd.uniform(0.3, 0.9) * (0.7 + 0.3 * math.sin(t * 2 + rnd.random() * 9))))
            ellipse(ctx, rnd.uniform(0, 1080), rnd.uniform(-100, 700), 2, 2)
            ctx.fill()
        ctx.set_source(rad_grad(700, 260, 5, 90, [(0, (1, 1, 0.92, 1)), (0.45, (1, 1, 0.9, 1)), (0.5, (0.8, 0.85, 1, 0.3)), (1, (0.6, 0.7, 1, 0))]))
        ctx.paint()
        return
    ctx.set_source(rad_grad(560, 820, 10, 520, [(0, (1, 0.96, 0.8, 0.95)), (0.3, (r, g, b, 0.45)), (1, (r, g * 0.8, b * 0.7, 0))]))
    ctx.paint()
    rnd = random.Random(3)
    for k in range(9):
        cx = (rnd.uniform(-100, 1180) + t * rnd.uniform(4, 10)) % 1400 - 160
        cy = rnd.uniform(60, 520)
        for j in range(5):
            setc(ctx, mix('#f7c7a8', '#fff1dc', rnd.random()), 0.35)
            ellipse(ctx, cx + j * 40 - 80, cy + rnd.uniform(-10, 10), rnd.uniform(50, 90), rnd.uniform(16, 26))
            ctx.fill()


def far_city(ctx):
    rnd = random.Random(11)
    x = 380
    while x < 700:
        w = rnd.uniform(40, 80)
        h = rnd.uniform(140, 360)
        ctx.rectangle(x, 1000 - h, w, h)
        setc(ctx, mix('#c88a7a', '#f2c8a2', rnd.uniform(0.2, 0.7)))
        ctx.fill()
        for _ in range(3):
            setc(ctx, '#ffe6a0', 0.8)
            ctx.rectangle(x + rnd.uniform(5, w - 12), 1000 - rnd.uniform(30, h - 20), 6, 9)
            ctx.fill()
        x += w - 6
    # temple shikhara silhouette in the distance
    ctx.move_to(520, 700)
    ctx.curve_to(530, 640, 540, 610, 548, 590)
    ctx.curve_to(556, 610, 566, 640, 576, 700)
    ctx.close_path()
    setc(ctx, '#c4807a', 0.85)
    ctx.fill()
    ctx.move_to(548, 590)
    ctx.line_to(548, 570)
    setc(ctx, '#c4807a')
    ctx.set_line_width(2)
    ctx.stroke()
    poly(ctx, [(548, 570), (564, 575), (548, 580)])
    setc(ctx, '#e8603a')
    ctx.fill()


def walls(ctx, t, window_glow=1.0):
    # left wall (ochre)
    poly(ctx, [wall_pt(-1, 0, 0), wall_pt(-1, 1, 0), wall_pt(-1, 1, 1), wall_pt(-1, 0, 1)])
    ctx.set_source(lin_grad(0, 0, 400, 0, [(0, '#b87a42'), (0.7, '#d9a56a'), (1, '#eccaa0')]))
    ctx.fill()
    # right wall (turquoise)
    poly(ctx, [wall_pt(1, 0, 0), wall_pt(1, 1, 0), wall_pt(1, 1, 1), wall_pt(1, 0, 1)])
    ctx.set_source(lin_grad(1080, 0, 680, 0, [(0, '#3d7f82'), (0.7, '#6aa8a2'), (1, '#a8cfc0')]))
    ctx.fill()
    # peeling plaster patches
    rnd = random.Random(5)
    for side, col in ((-1, '#e8c79a'), (1, '#8cc4b8'), (-1, '#a7683a'), (1, '#2f6a6c')):
        for _ in range(7):
            u, v = rnd.uniform(0.05, 0.85), rnd.uniform(0.05, 0.9)
            du, dv = rnd.uniform(0.04, 0.1), rnd.uniform(0.03, 0.08)
            wall_quad(ctx, side, u, u + du, v, v + dv)
            setc(ctx, col, 0.45)
            ctx.fill()
    # sunlight wash on left wall upper part
    poly(ctx, [wall_pt(-1, 0.3, 0.55), wall_pt(-1, 1, 0.5), wall_pt(-1, 1, 1), wall_pt(-1, 0.1, 1)])
    setc(ctx, '#ffd890', 0.28)
    ctx.fill()
    # windows
    def window(side, u0, u1, v0, v1, lit=0.0, shutter='#6b8a3a'):
        wall_quad(ctx, side, u0 - 0.02, u1 + 0.02, v0 - 0.02, v1 + 0.03)
        setc(ctx, '#f4e7cf' if side < 0 else '#d9efe6', 0.9)
        ctx.fill()
        wall_quad(ctx, side, u0, u1, v0, v1)
        if lit > 0:
            setc(ctx, mix('#3a2a2a', '#ffcf70', lit))
        else:
            setc(ctx, '#2a2a33')
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
        # bars
        for k in range(1, 4):
            uu = u0 + (u1 - u0) * k / 4
            ctx.move_to(*wall_pt(side, uu, v0))
            ctx.line_to(*wall_pt(side, uu, v1))
        setc(ctx, '#3a3a3a')
        ctx.set_line_width(2.5)
        ctx.stroke()
        # shutters
        du = (u1 - u0) * 0.45
        wall_quad(ctx, side, u0 - du, u0 - 0.005, v0, v1)
        fill_stroke(ctx, shutter, 3)
        wall_quad(ctx, side, u1 + 0.005, u1 + du, v0, v1)
        fill_stroke(ctx, shutter, 3)
    window(-1, 0.30, 0.42, 0.60, 0.74, lit=window_glow, shutter='#7a4a8a')   # the auntie's window
    window(-1, 0.62, 0.70, 0.62, 0.74, shutter='#4a7a9a')
    window(-1, 0.75, 0.81, 0.30, 0.42)
    window(1, 0.18, 0.30, 0.66, 0.80, lit=0.5, shutter='#c25a3a')
    window(1, 0.55, 0.63, 0.40, 0.52, shutter='#c99a3a')
    window(1, 0.72, 0.78, 0.68, 0.78)
    # auntie balcony ledge + tulsi pot
    a, b = wall_pt(-1, 0.27, 0.585), wall_pt(-1, 0.45, 0.585)
    poly(ctx, [a, b, (b[0] + 40, b[1] + 6), (a[0] + 70, a[1] + 14)])
    fill_stroke(ctx, '#bfa58a', 3)
    px, py = wall_pt(-1, 0.38, 0.6)
    poly(ctx, [(px - 22, py - 24), (px + 22, py - 24), (px + 15, py + 6), (px - 15, py + 6)])
    fill_stroke(ctx, '#c4623a', 3)
    for k in range(7):
        ang = -math.pi / 2 + (k - 3) * 0.32 + math.sin(t * 1.3 + k) * 0.05
        ctx.move_to(px, py - 24)
        ctx.line_to(px + math.cos(ang) * 40, py - 24 + math.sin(ang) * 40)
        setc(ctx, '#3f7a3a')
        ctx.set_line_width(6)
        ctx.stroke()
    if window_glow > 0.3:
        cx, cy = wall_pt(-1, 0.36, 0.67)
        ctx.set_source(rad_grad(cx, cy, 5, 200, [(0, (1, 0.8, 0.45, 0.35 * window_glow)), (1, (1, 0.7, 0.4, 0))]))
        ctx.paint()
    # door on right wall near
    wall_quad(ctx, 1, 0.06, 0.2, 0.0, 0.33)
    fill_stroke(ctx, '#7a3a2a', 4)
    wall_quad(ctx, 1, 0.08, 0.18, 0.02, 0.3)
    setc(ctx, '#5e2a1e')
    ctx.fill()
    # swastika-free rangoli-ish torans above door: simple marigold string
    for k in range(9):
        uu = 0.06 + k * 0.0175
        x, y = wall_pt(1, uu, 0.345)
        sag = math.sin(k / 8 * math.pi) * 12
        setc(ctx, '#f29a1a' if k % 2 else '#e8c22a')
        ellipse(ctx, x, y + sag, 9, 9)
        ctx.fill()
    # gutter shading where wall meets ground
    for side in (-1, 1):
        ctx.move_to(*wall_pt(side, 0, 0))
        ctx.line_to(*wall_pt(side, 1, 0))
        setc(ctx, (0.1, 0.07, 0.06, 0.5))
        ctx.set_line_width(10)
        ctx.stroke()
    # roof edges dripping
    for side in (-1, 1):
        ctx.move_to(*wall_pt(side, 0, 1))
        ctx.line_to(*wall_pt(side, 1, 1))
        setc(ctx, LINE)
        ctx.set_line_width(6)
        ctx.stroke()


def ground(ctx, t, wet=1.0):
    poly(ctx, [(0, 1560), (400, 1000), (680, 1000), (1080, 1560), (1080, 2400), (0, 2400)])
    ctx.set_source(lin_grad(0, 1000, 0, 1950, [(0, '#b59482'), (0.35, '#7d6658'), (1, '#3a3230')]))
    ctx.fill()
    rnd = random.Random(44)
    for _ in range(420):
        y = 1000 + (rnd.random() ** 1.6) * 950
        f = (y - 1000) / 950
        hw = lerp(140, 700, f)
        x = 540 + rnd.uniform(-hw, hw)
        setc(ctx, mix('#5a4a42', '#a8907e', rnd.random() * (1 - f * 0.6)), 0.55)
        ellipse(ctx, x, y, (10 + 34 * f) * rnd.uniform(0.7, 1.3), (4 + 13 * f) * rnd.uniform(0.7, 1.2))
        ctx.fill()
    # cobble rows
    for k in range(0):
        f = (k / 26) ** 1.8
        y = 1000 + f * 950
        hw = lerp(140, 700, f)
        ctx.move_to(540 - hw, y)
        ctx.curve_to(540 - hw / 3, y + 4, 540 + hw / 3, y + 4, 540 + hw, y)
        setc(ctx, (0.15, 0.1, 0.08, 0.18 + f * 0.15))
        ctx.set_line_width(1 + f * 3)
        ctx.stroke()
    # sky reflections on wet stone
    if wet > 0:
        ctx.save()
        poly(ctx, [(0, 1560), (400, 1000), (680, 1000), (1080, 1560), (1080, 2400), (0, 2400)])
        ctx.clip()
        ctx.set_source(lin_grad(0, 1000, 0, 1900, [(0, (1, 0.88, 0.65, 0.55 * wet)), (1, (1, 0.8, 0.55, 0.0))]))
        poly(ctx, [(440, 1000), (640, 1000), (820, 1920), (260, 1920)])
        ctx.fill()
        rnd = random.Random(21)
        for _ in range(55):
            x = rnd.uniform(200, 880)
            y = rnd.uniform(1060, 1900)
            f = (y - 1000) / 900
            setc(ctx, (1, 0.9, 0.7, rnd.uniform(0.06, 0.16) * wet))
            ellipse(ctx, x, y, rnd.uniform(4, 9) * (1 + f), rnd.uniform(18, 50) * (0.5 + f))
            ctx.fill()
        ctx.restore()


def wires(ctx, t):
    setc(ctx, (0.12, 0.1, 0.12, 0.85))
    for k, (ya, yb, sag) in enumerate(((180, 120, 90), (260, 300, 70), (380, 330, 60), (470, 450, 40))):
        xa = wall_pt(-1, 0.15 + k * 0.1, 0)[0]
        xb = wall_pt(1, 0.15 + k * 0.1, 0)[0]
        ctx.move_to(xa, ya)
        ctx.curve_to(lerp(xa, xb, 0.33), ya + sag, lerp(xa, xb, 0.66), yb + sag, xb, yb)
        ctx.set_line_width(2.5 - k * 0.3)
        ctx.stroke()
    # clothesline with sari and kurta
    xa, ya = wall_pt(-1, 0.5, 0.78)
    xb, yb = wall_pt(1, 0.5, 0.75)
    ctx.move_to(xa, ya)
    ctx.curve_to(lerp(xa, xb, .3), ya + 60, lerp(xa, xb, .7), yb + 60, xb, yb)
    setc(ctx, (0.9, 0.9, 0.85, 0.8))
    ctx.set_line_width(1.6)
    ctx.stroke()
    def cloth(x0, w, h, col, col2=None, k=0):
        yy = ya + 40 + (x0 - xa) * 0.02
        sway = math.sin(t * 1.5 + k) * 4
        poly(ctx, [(x0, yy), (x0 + w, yy + 2), (x0 + w + sway, yy + h), (x0 + sway, yy + h - 4)])
        fill_stroke(ctx, col, 2)
        if col2:
            ctx.rectangle(x0 + sway, yy + h - 12, w, 6)
            setc(ctx, col2)
            ctx.fill()
    cloth(420, 70, 150, '#d6336c', '#f2c94c', 0)
    cloth(500, 40, 60, '#f2efe6', None, 1)
    cloth(550, 52, 90, '#2f80c0', '#f2f2f2', 2)
    cloth(612, 30, 40, '#f2b33a', None, 3)


def drips(ctx, t):
    rnd = random.Random(9)
    for k in range(18):
        side = -1 if k % 2 else 1
        u = rnd.uniform(0.02, 0.9)
        x, y0 = wall_pt(side, u, 1)
        x += side * -6
        per = rnd.uniform(1.2, 2.6)
        f = ((t + rnd.uniform(0, 5)) % per) / per
        y = y0 + f * f * 1400 * (1 - u * 0.6)
        setc(ctx, (0.85, 0.93, 1, 0.55))
        ctx.move_to(x, y)
        ctx.line_to(x, y + 22)
        ctx.set_line_width(2.4)
        ctx.stroke()


def puddle(ctx, t, mud=0.8, ripple=0.0, x=690, y=1765, rx=240, ry=70):
    ctx.save()
    ctx.move_to(x - rx, y)
    ctx.curve_to(x - rx, y - ry * 1.1, x - rx * 0.2, y - ry * 1.2, x + rx * 0.3, y - ry)
    ctx.curve_to(x + rx * 1.05, y - ry * 0.9, x + rx * 1.1, y + ry * 0.6, x + rx * 0.4, y + ry)
    ctx.curve_to(x - rx * 0.3, y + ry * 1.25, x - rx * 1.05, y + ry * 0.8, x - rx, y)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.clip()
    # clear reflection: inverted sky + wall edge
    ctx.set_source(lin_grad(0, y - ry, 0, y + ry, [(0, '#fff0c8'), (0.5, '#f6b27e'), (1, '#6a5480')]))
    ctx.paint()
    poly(ctx, [(x - rx * 1.2, y - ry), (x - rx * 0.6, y - ry), (x - rx * 0.9, y + ry), (x - rx * 1.2, y + ry)])
    setc(ctx, '#c88a50', 0.8)
    ctx.fill()
    # mud
    setc(ctx, mix('#7a5a3a', '#5a4028', 0.5), 0.94 * mud)
    ctx.paint()
    if mud > 0.05:
        rnd = random.Random(31)
        for k in range(10):
            a = t * 0.5 * (1 if k % 2 else -1) + k
            setc(ctx, '#9a7a52' if k % 2 else '#4a3420', 0.35 * mud)
            ellipse(ctx, x + math.cos(a) * rx * 0.5 * rnd.random(), y + math.sin(a) * ry * 0.5 * rnd.random(),
                    rnd.uniform(30, 90), rnd.uniform(8, 20))
            ctx.fill()
    # ripples
    for k in range(3):
        f = ((t * 0.5 + k / 3) % 1)
        setc(ctx, (1, 1, 1, (0.25 + ripple * 0.4) * (1 - f)))
        ellipse(ctx, x + 40, y + 5, 20 + f * rx * 0.8, (6 + f * ry * 0.7))
        ctx.set_line_width(2)
        ctx.stroke()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, (0.18, 0.13, 0.1, 0.6))
    ctx.set_line_width(5)
    ctx.stroke()


def cardboard(ctx):
    x, y = SPOTS['CARD']
    poly(ctx, [(x - 200, y - 40), (x + 150, y - 55), (x + 200, y + 25), (x - 170, y + 40)])
    fill_stroke(ctx, '#c49a62', 4)
    ctx.move_to(x - 20, y - 48)
    ctx.line_to(x + 10, y + 34)
    setc(ctx, '#9a7444')
    ctx.set_line_width(3)
    ctx.stroke()


def street_lamp(ctx, t, on=1.0):
    x, y = wall_pt(1, 0.32, 0.55)
    ctx.move_to(x, y)
    ctx.line_to(x - 60, y - 10)
    setc(ctx, '#2a2a2e')
    ctx.set_line_width(6)
    ctx.stroke()
    poly(ctx, [(x - 80, y - 4), (x - 44, y - 4), (x - 52, y - 26), (x - 72, y - 26)])
    fill_stroke(ctx, '#3a3a40', 3)
    if on > 0:
        flick = 0.92 + 0.08 * math.sin(t * 23) * math.sin(t * 7)
        ctx.set_source(rad_grad(x - 62, y + 2, 4, 420, [(0, (1, 0.9, 0.6, 0.9 * on * flick)), (0.15, (1, 0.8, 0.45, 0.35 * on)), (1, (1, 0.7, 0.4, 0))]))
        ctx.paint()
        poly(ctx, [(x - 78, y), (x - 46, y), (x + 120, y + 900), (x - 260, y + 900)])
        setc(ctx, (1, 0.85, 0.5, 0.07 * on))
        ctx.fill()


def alley(ctx, t, tod='dusk', mud=0.8, glow=None, props=True, wet=1.0, crow_state=None, ripple=0.0, rain=True,
          puddle_on=True, scrap=True):
    P = TOD[tod]
    glow = P['glow'] if glow is None else glow
    sky(ctx, t, tod)
    far_city(ctx)
    ground(ctx, t, wet)
    walls(ctx, t, glow)
    wires(ctx, t)
    street_lamp(ctx, t, P['lamp'])
    if props:
        if scrap:   # off when a head sits right in front of it (the pile then looks like a hat)
            scrap_pile(ctx, 612, 1062, 0.42)
        crate(ctx, 250, 1280, 70, 60)
        crate(ctx, 262, 1222, 54, 50, '#b98a5a')
        dustbin(ctx, 150, 1360, 0.75)
        tea_stall(ctx, 880, 1330, 0.78, t)
        tap_drip(ctx, 880 + 170 * 0.78, 1330 - 126 * 0.78, 0.78, t)
        if crow_state is not None:
            cx, cy, landed = crow_state
            crow(ctx, cx, cy, 0.9, t, landed)
        if puddle_on:
            puddle(ctx, t, mud, ripple)
        cardboard(ctx)
    if rain:
        drips(ctx, t)


def foreground(ctx, t):
    drum(ctx, 120, 1720, 1.05)


def camera(ctx, cx, cy, z, shake=0.0, t=0.0):
    ctx.translate(W / 2 + shake * math.sin(t * 37) * 6, H / 2 + shake * math.cos(t * 29) * 6)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)


def light_rays(ctx, t, strength=0.25):
    ctx.save()
    ctx.identity_matrix()
    for k in range(6):
        a = -0.5 + k * 0.2 + math.sin(t * 0.2 + k) * 0.02
        ctx.move_to(560, 600)
        ctx.line_to(560 + math.sin(a - 0.05) * 2600, 600 + math.cos(a - 0.05) * 2600)
        ctx.line_to(560 + math.sin(a + 0.04) * 2600, 600 + math.cos(a + 0.04) * 2600)
        ctx.close_path()
        ctx.set_source(rad_grad(560, 600, 0, 1800, [(0, (1, 0.9, 0.7, strength * 0.6)), (1, (1, 0.9, 0.7, 0))]))
        ctx.fill()
    ctx.restore()


# ---------------------------------------------------------------- top-down puddle set
_mudtex = None


def mud_texture():
    global _mudtex
    if _mudtex is None:
        rng = np.random.default_rng(4)
        n = rng.random((40, 24))
        img = Image.fromarray((n * 255).astype(np.uint8)).resize((1400, 2400), Image.BICUBIC).filter(ImageFilter.GaussianBlur(30))
        a = np.asarray(img).astype(np.float32) / 255
        a = (a - a.min()) / (a.max() - a.min())
        c1 = np.array([0.30, 0.21, 0.13])
        c2 = np.array([0.58, 0.44, 0.28])
        rgb = c1[None, None] * (1 - a[..., None]) + c2[None, None] * a[..., None]
        arr = np.zeros((2400, 1400, 4), np.uint8)
        arr[..., 2] = (rgb[..., 0] * 255)
        arr[..., 1] = (rgb[..., 1] * 255)
        arr[..., 0] = (rgb[..., 2] * 255)
        arr[..., 3] = 255
        _mudtex = cairo.ImageSurface.create_for_data(bytearray(arr.tobytes()), cairo.FORMAT_ARGB32, 1400, 2400)
    return _mudtex


def topdown(ctx, t, mud=1.0, faces=('tiger',), face_y=0, tiger_mouth=0.0, whisker_mouth=0.0, splash_at=(560, 900),
            splash=0.0, swirl=0.0, warm=0.0, tiger_eyes=1.0, crow_on=True):
    # stone around
    ctx.rectangle(-200, -200, 1500, 2400)
    setc(ctx, '#3d3431')
    ctx.fill()
    rnd = random.Random(2)
    for _ in range(80):
        setc(ctx, mix('#4e4440', '#6b5d55', rnd.random()))
        ellipse(ctx, rnd.uniform(-100, 1180), rnd.uniform(-100, 2020), rnd.uniform(40, 90), rnd.uniform(30, 60))
        ctx.fill()
    # puddle shape
    ctx.save()
    ctx.move_to(540, 140)
    ctx.curve_to(900, 120, 1040, 420, 1010, 900)
    ctx.curve_to(990, 1400, 1060, 1700, 760, 1820)
    ctx.curve_to(460, 1930, 120, 1800, 80, 1400)
    ctx.curve_to(40, 1000, 40, 520, 180, 300)
    ctx.curve_to(280, 160, 420, 145, 540, 140)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.clip()
    # reflection world: sky
    ctx.set_source(lin_grad(0, 0, 0, 1920, [(0, mix('#ffe6b8', '#ffc890', warm)), (0.55, mix('#f3a27c', '#ee8060', warm)), (1, mix('#6e5c90', '#5a3a6a', warm))]))
    ctx.paint()
    ctx.set_source(rad_grad(380, 1500, 10, 600, [(0, (1, 0.95, 0.8, 0.7)), (1, (1, 0.8, 0.6, 0))]))
    ctx.paint()
    # wall edges reflected
    poly(ctx, [(-100, -100), (260, -100), (140, 2000), (-100, 2000)])
    setc(ctx, '#c58a52')
    ctx.fill()
    poly(ctx, [(1180, -100), (900, -100), (1000, 2000), (1180, 2000)])
    setc(ctx, '#4f9690')
    ctx.fill()
    setc(ctx, (0.1, 0.1, 0.12, 0.7))
    ctx.set_line_width(3)
    ctx.move_to(150, 1200)
    ctx.curve_to(400, 1100, 700, 1140, 1000, 1000)
    ctx.stroke()
    ctx.move_to(200, 1500)
    ctx.curve_to(450, 1420, 700, 1450, 980, 1380)
    ctx.stroke()
    if crow_on:
        crow(ctx, 760, 1360, 1.3, t, 1.0)
    # faces looking down into the puddle (seen in the reflection)
    if 'whisker' in faces:
        draw_head(ctx, WHISKER, 300, 520 + face_y, 2.0, eye_open=0.55, mouth=whisker_mouth, tilt=0.2, look=(0.3, 0.3), smile=0.6)
    if 'tiger' in faces:
        draw_head(ctx, TIGER, 650 if 'whisker' in faces else 560, 640 + face_y, 2.6, eye_open=tiger_eyes, mouth=tiger_mouth,
                  tilt=-0.08, look=(0, 0.2))
    # mud layer, swirling
    if mud > 0.001:
        ctx.save()
        ctx.translate(540, 960)
        ctx.rotate(swirl)
        ctx.translate(-700, -1200)
        ctx.set_source_surface(mud_texture(), 0, 0)
        ctx.get_source().set_extend(cairo.EXTEND_REFLECT)   # a turned texture still covers the whole puddle
        ctx.paint_with_alpha(min(1, mud))
        ctx.restore()
        rnd = random.Random(8)
        for k in range(22):
            a = swirl * (1.5 + k * 0.05) + k * 0.7
            r = rnd.uniform(60, 700)
            setc(ctx, '#2e2014' if k % 2 else '#a7875a', 0.4 * mud)
            ellipse(ctx, 540 + math.cos(a) * r, 960 + math.sin(a) * r * 1.2, rnd.uniform(40, 140), rnd.uniform(14, 40))
            ctx.fill()
    # ripples
    for k in range(4):
        f = ((t * 0.35 + k / 4) % 1)
        setc(ctx, (1, 1, 1, 0.18 * (1 - f) * (1 - mud * 0.5)))
        ellipse(ctx, 520, 1100, 40 + f * 700, 40 + f * 700)
        ctx.set_line_width(3)
        ctx.stroke()
    if splash > 0:
        for k in range(3):
            f = min(1, splash * (1 + k * 0.4))
            setc(ctx, (1, 1, 1, 0.5 * (1 - f)))
            ellipse(ctx, *splash_at, 60 + f * 500, 60 + f * 500)
            ctx.set_line_width(8)
            ctx.stroke()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, (0.12, 0.09, 0.08, 0.8))
    ctx.set_line_width(10)
    ctx.stroke()
    # mud droplets flying
    if splash > 0 and splash < 1:
        rnd = random.Random(12)
        for k in range(30):
            a = rnd.uniform(0, 2 * math.pi)
            r = splash * rnd.uniform(200, 800)
            setc(ctx, '#6a4a2a', 0.9 * (1 - splash))
            ellipse(ctx, splash_at[0] + math.cos(a) * r, splash_at[1] + math.sin(a) * r, 10 + 20 * splash, 10 + 20 * splash)
            ctx.fill()


def paw_from_top(ctx, px, py, P=None, ang=0.0):
    """A cat's front leg reaching down into a top-down shot, seen from above: it narrows to the wrist, the stripes come in
    from the sides, and the paw is the same white paw with two toe lines as in cat_sit (the pink pads are underneath, so
    they never show from above). (px, py) = middle of the paw."""
    P = P or TIGER
    sock = P['body'] if P.get('dark_legs') else P['white']
    ctx.save()
    ctx.translate(px, py)
    ctx.rotate(ang)

    def leg():
        ctx.move_to(-104, -1150)
        ctx.curve_to(-100, -700, -66, -420, -60, -20)
        ctx.line_to(60, -20)
        ctx.curve_to(66, -420, 100, -700, 104, -1150)
        ctx.close_path()
    leg()
    fill_stroke(ctx, P['body'], 7, P['line'])
    ctx.save()
    leg()
    ctx.clip()
    if P.get('stripe'):
        setc(ctx, P['stripe'])
        for k in range(6):
            y, side = -290 - k * 125, 1 if k % 2 else -1
            ctx.move_to(side * 125, y - 34)
            ctx.curve_to(side * 60, y - 26, side * 20, y - 6, side * -8, y + 10)
            ctx.curve_to(side * 20, y + 22, side * 70, y + 14, side * 125, y + 16)
            ctx.close_path()
            ctx.fill()
    # the white sock, with a furry edge
    ctx.move_to(-130, 40)
    ctx.line_to(-130, -150)
    for k in range(6):
        ctx.line_to(-75 + k * 30, -190 if k % 2 else -150)
    ctx.line_to(130, -170)
    ctx.line_to(130, 40)
    ctx.close_path()
    setc(ctx, sock)
    ctx.fill()
    ctx.restore()
    leg()
    setc(ctx, P['line'])
    ctx.set_line_width(7)
    ctx.stroke()
    ellipse(ctx, 0, 6, 86, 62)
    fill_stroke(ctx, P['light'] if P.get('dark_legs') else P['white'], 7, P['line'])
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 1):
        ctx.move_to(k * 27, 14)
        ctx.line_to(k * 29, 56)
    setc(ctx, P['line'])
    ctx.set_line_width(6)
    ctx.stroke()
    # wrist hidden behind the paw: no line across the leg
    ctx.save()
    ctx.rectangle(-56, -70, 112, 60)
    setc(ctx, sock)
    ctx.fill()
    ctx.restore()
    ctx.restore()


# ---------------------------------------------------------------- small props (use via props_back / props_front)
def water_cooler(ctx, x, y, s=1.0, t=0.0):
    """Broken office water cooler. (x, y) = ground centre."""
    w, h = 95 * s, 300 * s
    ctx.rectangle(x - w, y - h, 2 * w, h)
    ctx.set_source(lin_grad(x - w, 0, x + w, 0, [(0, '#b9bdb8'), (0.35, '#eef0ea'), (1, '#9aa09a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(x - w * 0.7, y - h * 0.62, w * 1.4, h * 0.22)
    fill_stroke(ctx, '#5a6a72', 3)
    for k in (-1, 1):
        ctx.rectangle(x + k * w * 0.35 - 10 * s, y - h * 0.58, 20 * s, 26 * s)
        fill_stroke(ctx, '#2f6fb0' if k < 0 else '#c43a2a', 2)
    rnd = random.Random(3)
    for _ in range(9):
        setc(ctx, '#9a6a3a', 0.4)
        ellipse(ctx, x + rnd.uniform(-w, w) * 0.9, y - rnd.uniform(0, h * 0.5), rnd.uniform(5, 16) * s, rnd.uniform(4, 10) * s)
        ctx.fill()
    # cracked, tilted empty bottle on top
    ctx.save()
    ctx.translate(x + 10 * s, y - h)
    ctx.rotate(0.35)
    ctx.rectangle(-48 * s, -120 * s, 96 * s, 120 * s)
    setc(ctx, (0.7, 0.85, 0.95, 0.55))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.move_to(-20 * s, -110 * s)
    ctx.line_to(0, -70 * s)
    ctx.line_to(-12 * s, -40 * s)
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.restore()


def steel_bowl(ctx, x, y, s=1.0, t=0.0, water=0.0):
    ellipse(ctx, x, y, 62 * s, 20 * s)
    setc(ctx, (0, 0, 0, 0.25))
    ctx.fill()
    ctx.move_to(x - 60 * s, y - 34 * s)
    ctx.curve_to(x - 56 * s, y + 4 * s, x + 56 * s, y + 4 * s, x + 60 * s, y - 34 * s)
    ctx.close_path()
    ctx.set_source(lin_grad(x - 60 * s, 0, x + 60 * s, 0, [(0, '#8a9096'), (0.3, '#f2f4f6'), (0.55, '#b8bec4'), (1, '#6c7278')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    ellipse(ctx, x, y - 34 * s, 60 * s, 14 * s)
    setc(ctx, '#d8dde2')
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.stroke()
    ellipse(ctx, x, y - 32 * s, 50 * s, 10 * s)
    setc(ctx, '#7f8890' if water < 0.5 else '#8fc6e0')
    ctx.fill()
    # dent
    ctx.arc(x + 30 * s, y - 16 * s, 8 * s, 0.5, 2.6)
    setc(ctx, '#5a6066')
    ctx.set_line_width(2)
    ctx.stroke()


def biscuit(ctx, x, y, s=1.0, t=0.0):
    ctx.move_to(x - 22 * s, y)
    ctx.line_to(x + 22 * s, y)
    ctx.line_to(x + 22 * s, y - 16 * s)
    ctx.line_to(x + 4 * s, y - 16 * s)
    ctx.line_to(x - 4 * s, y - 10 * s)
    ctx.line_to(x - 22 * s, y - 14 * s)
    ctx.close_path()
    fill_stroke(ctx, '#d9a45a', 2.5)
    for k in range(3):
        setc(ctx, '#9a6a2a')
        ellipse(ctx, x - 12 * s + k * 11 * s, y - 7 * s, 2 * s, 2 * s)
        ctx.fill()


def dough(ctx, x, y, s=1.0, t=0.0):
    ctx.move_to(x - 20 * s, y)
    ctx.curve_to(x - 26 * s, y - 20 * s, x + 10 * s, y - 24 * s, x + 22 * s, y - 8 * s)
    ctx.curve_to(x + 26 * s, y, x, y + 4 * s, x - 20 * s, y)
    fill_stroke(ctx, '#e0a040', 2.5)
    setc(ctx, '#b06a20', 0.6)
    ellipse(ctx, x + 2 * s, y - 9 * s, 8 * s, 4 * s)
    ctx.fill()


def feather(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.6 + math.sin(t * 3) * 0.08)
    ctx.move_to(0, 0)
    ctx.curve_to(-18 * s, -30 * s, -10 * s, -70 * s, 0, -90 * s)
    ctx.curve_to(12 * s, -70 * s, 18 * s, -30 * s, 0, 0)
    fill_stroke(ctx, '#f2f2ee', 2)
    ctx.move_to(0, 6 * s)
    ctx.line_to(0, -86 * s)
    setc(ctx, '#9a9a90')
    ctx.set_line_width(1.5)
    ctx.stroke()
    ctx.restore()


def pigeon(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    bob = math.sin(t * 4) * 3
    ellipse(ctx, 0, -28, 34, 22)
    fill_stroke(ctx, '#8a93a4', 2.5)
    ellipse(ctx, 26, -52 + bob, 14, 13)
    fill_stroke(ctx, '#7a8396', 2.5)
    setc(ctx, '#6fa88a', 0.8)
    ellipse(ctx, 18, -38 + bob * 0.5, 10, 8)
    ctx.fill()
    poly(ctx, [(38, -54 + bob), (50, -50 + bob), (38, -47 + bob)])
    setc(ctx, '#3a3a3a')
    ctx.fill()
    setc(ctx, '#e8602a')
    ellipse(ctx, 29, -55 + bob, 3, 3)
    ctx.fill()
    poly(ctx, [(-30, -30), (-56, -22), (-30, -18)])
    setc(ctx, '#5a6274')
    ctx.fill()
    setc(ctx, '#c8604a')
    ctx.set_line_width(3)
    ctx.move_to(-4, -8)
    ctx.line_to(-6, 0)
    ctx.move_to(8, -8)
    ctx.line_to(8, 0)
    ctx.stroke()
    ctx.restore()


def tear(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """One slow tear rolling down a cheek; (x, y) = just under the eye. a = opacity."""
    u = (t * 0.42) % 1
    y = y + u * 34 * s
    ctx.move_to(x, y - 9 * s)
    ctx.curve_to(x + 7 * s, y, x + 6 * s, y + 8 * s, x, y + 8 * s)
    ctx.curve_to(x - 6 * s, y + 8 * s, x - 7 * s, y, x, y - 9 * s)
    setc(ctx, (0.62, 0.84, 1.0, a * min(1, u * 6) * (1 - u) ** 0.5))
    ctx.fill()


PROPS = dict(cooler=water_cooler, tear=tear, fresh_fish=lambda ctx, x, y, s=1.0, t=0.0, **k: fresh_fish(ctx, x, y, s, **k), bowl=steel_bowl, biscuit=biscuit, dough=dough, feather=feather, pigeon=pigeon,
             drum=lambda ctx, x, y, s=1.0, t=0.0: drum(ctx, x, y, s), dustbin=lambda ctx, x, y, s=1.0, t=0.0: dustbin(ctx, x, y, s), fish=lambda ctx, x, y, s=1.0, t=0.0, **k: fish_head(ctx, x, y, s, **k),
             crate=lambda ctx, x, y, s=1.0, t=0.0: crate(ctx, x - 35 * s, y, 70 * s, 60 * s))
