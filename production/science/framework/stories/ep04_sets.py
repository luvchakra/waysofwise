"""Episode 4 (Nails After Dark) sets, chalkboards, props and sound effects.

Kept next to the story instead of in wos/ so parallel episode threads never edit the same framework file.
Importing this module registers everything into the framework tables:
  sets   home (living room at night: sofa, cabinet with a lockable drawer, ceiling bulb)
         village (sepia flashback: mud-walled room lit by one lantern)
  boards stamp (SAFETY RULE + FEAR = SUPERSTITION), nail (keratin cross-section), bulb (lantern vs LED + catcher clipper)
  props  tray (chai tray, can fly and spill), thali (plate of rice), clipper (on the floor/sofa)
  sfx    clip (nail clipper click), clang (steel tray crash), lock (drawer key), crickets (night ambience)
"""
import math
from wos import scisets, score
from wos.scisets import _plaster, _rng, chalk_line, ctext, CHALK, W, H, _text
from wos.art import setc, mix, ellipse, fill_stroke, rad_grad, lin_grad, poly, LINE
from wos.sets import smooth, lerp, PROPS
import numpy as np


# ---------------------------------------------------------------- small drawings
def clipper(ctx, x, y, s=1.0, ang=0.0, catcher=False, open_=0.0):
    """A steel nail clipper; (x, y) = its middle. catcher=True adds the little clear clippings catcher."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    if catcher:
        ctx.rectangle(-50, -14, 70, 28)
        setc(ctx, (0.7, 0.9, 1.0, 0.45)); ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(2.5); ctx.stroke()
    # lower jaw
    poly(ctx, [(-60, 4), (50, 10), (54, 18), (-60, 16)])
    ctx.set_source(lin_grad(0, 0, 0, 20, [(0, '#eef1f4'), (1, '#9aa2ab')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(3); ctx.stroke()
    # lever
    ctx.save(); ctx.translate(-48, 2); ctx.rotate(-0.12 - 0.25 * open_)
    poly(ctx, [(0, -6), (110, -14), (114, -4), (0, 2)])
    ctx.set_source(lin_grad(0, -14, 0, 2, [(0, '#f6f8fa'), (1, '#b4bcc4')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()
    ellipse(ctx, -48, 6, 6, 6); fill_stroke(ctx, '#d0d6dc', 2.5, LINE)
    ctx.restore()


def lantern(ctx, x, y, s=1.0, t=0.0, glow=1.0, warm=1.0):
    """Hurricane lantern; (x, y) = base centre. Flickers."""
    fl = 0.85 + 0.15 * math.sin(t * 13) * math.sin(t * 7.3 + 1)
    if glow > 0:
        ctx.set_source(rad_grad(x, y - 70 * s, 10 * s, 520 * s * glow,
                                [(0, (1, 0.8, 0.45, 0.55 * fl * glow)), (0.4, (1, 0.7, 0.35, 0.18 * fl * glow)), (1, (1, 0.6, 0.3, 0))]))
        ctx.arc(x, y - 70 * s, 520 * s * glow, 0, 2 * math.pi); ctx.fill()
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 46, 12); fill_stroke(ctx, '#7a4a28', 3, LINE)
    ctx.rectangle(-42, -30, 84, 30); fill_stroke(ctx, '#9b6634', 3, LINE)
    ellipse(ctx, 0, -80, 34, 52)
    setc(ctx, (1, 0.93, 0.7, 0.55)); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(3); ctx.stroke()
    # flame
    ctx.move_to(-8, -66); ctx.curve_to(-10, -90, 0, -104 - 6 * fl, 0, -110 - 6 * fl); ctx.curve_to(2, -100, 10, -88, 8, -66)
    ctx.close_path(); setc(ctx, (1, 0.75, 0.25)); ctx.fill()
    for sx in (-1, 1):
        ctx.move_to(sx * 44, -28); ctx.curve_to(sx * 56, -80, sx * 56, -110, sx * 20, -136)
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(-26, -146, 52, 16); fill_stroke(ctx, '#9b6634', 3, LINE)
    ctx.arc(0, -150, 30, math.pi, 2 * math.pi); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def tray(ctx, x, y, s=1.0, t=0.0, ang=0.0, cups=1.0, spill=0.0):
    """Steel chai tray with three glasses. cups 0..1 = how attached the glasses are (0 = flown off)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    if cups > 0.5:
        for i, cx in enumerate((-70, 0, 70)):
            ctx.rectangle(cx - 22, -78, 44, 74)
            ctx.set_source(lin_grad(cx - 22, 0, cx + 22, 0, [(0, (0.85, 0.9, 0.95, 0.85)), (0.5, (1, 1, 1, 0.9)), (1, (0.75, 0.8, 0.86, 0.85))]))
            ctx.fill()
            ctx.rectangle(cx - 20, -58, 40, 52); setc(ctx, '#b8743a'); ctx.fill()
            ctx.rectangle(cx - 22, -78, 44, 74); setc(ctx, LINE); ctx.set_line_width(3); ctx.stroke()
            for j in range(2):   # steam
                ph = t * 1.5 + i + j * 0.5
                ctx.move_to(cx - 8 + j * 14, -86)
                ctx.curve_to(cx - 20 + j * 14, -110, cx + 6 + j * 14, -130, cx - 6 + j * 14 + 6 * math.sin(ph), -160)
                setc(ctx, (1, 1, 1, 0.35)); ctx.set_line_width(4); ctx.stroke()
    ellipse(ctx, 0, 0, 140, 22)
    ctx.set_source(lin_grad(-140, 0, 140, 0, [(0, '#c9ced6'), (0.45, '#f6f8fa'), (1, '#9aa2ab')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def flying_cups(ctx, x, y, k, t):
    """Glasses and chai flying off a dropped tray; k 0..1 = progress of the fall (slow motion)."""
    if k <= 0:
        return
    for i, (vx, vy, sp) in enumerate(((-260, -320, 2.6), (40, -420, -1.8), (300, -300, 3.2))):
        tt = k * 1.4
        px, py = x + vx * tt, y + vy * tt + 560 * tt * tt
        ctx.save(); ctx.translate(px, py); ctx.rotate(sp * tt)
        ctx.rectangle(-22, -38, 44, 74)
        setc(ctx, (0.92, 0.95, 1.0, 0.9)); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(3); ctx.stroke()
        ctx.restore()
        for j in range(6):   # chai droplets trailing
            q = max(tt - 0.04 * j, 0)
            dx, dy = x + vx * q + 18 * math.sin(j * 2.1 + i), y + vy * q + 560 * q * q - 30
            ellipse(ctx, dx, dy, 9 - j, 9 - j); setc(ctx, (0.72, 0.45, 0.22, 0.85)); ctx.fill()


def puddle(ctx, x, y, k):
    if k <= 0:
        return
    ellipse(ctx, x, y, 260 * k, 40 * k)
    setc(ctx, (0.72, 0.45, 0.22, 0.8)); ctx.fill()
    ellipse(ctx, x - 40, y - 6, 120 * k, 14 * k)
    setc(ctx, (1, 0.9, 0.7, 0.3)); ctx.fill()


def thali(ctx, x, y, s=1.0, t=0.0, bits=0.0):
    """Brass plate with rice; bits 0..1 = nail clippings landed in it."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ellipse(ctx, 0, 0, 150, 36)
    ctx.set_source(lin_grad(-150, 0, 150, 0, [(0, '#b08530'), (0.5, '#f0cf70'), (1, '#9a7428')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ellipse(ctx, 0, -10, 90, 24); fill_stroke(ctx, '#f6f2e6', 3, LINE)
    r = _rng(5)
    for _ in range(30):
        ellipse(ctx, r.uniform(-75, 75), r.uniform(-24, 2), 6, 3); setc(ctx, '#ffffff'); ctx.fill()
    for i in range(int(bits * 5)):
        ctx.arc(-40 + i * 20, -16 + (i % 2) * 8, 7, 0.2, math.pi - 0.2)
        setc(ctx, (0.35, 0.25, 0.15)); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def clipping(ctx, x, y, s=1.0, a=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(a)
    ctx.arc(0, 0, 9 * s, 0.25, math.pi - 0.25)
    setc(ctx, (1, 0.95, 0.85)); ctx.set_line_width(4 * s); ctx.stroke()
    ctx.restore()


# ---------------------------------------------------------------- the living room at night
def home(ctx, t, locked=0.0, drawer=0.0, bulb=1.0, clock=(8, 30), **kw):
    _plaster(ctx, -300, -400, W + 300, 1500, '#e6cfa6', seed=17, blot=0.05)
    # skirting + floor (grey mosaic)
    ctx.rectangle(-300, 1500, W + 600, H)
    ctx.set_source(lin_grad(0, 1500, 0, H, [(0, '#8e8a84'), (1, '#b7b0a6')])); ctx.fill()
    r = _rng(31)
    for _ in range(260):
        x, y = r.uniform(-250, W + 250), r.uniform(1505, H + 200)
        ellipse(ctx, x, y, r.uniform(4, 10), r.uniform(2, 5))
        setc(ctx, mix('#9a958d', r.choice(['#ffffff', '#5a5650', '#c9a77a']), 0.5)[:3] + (0.6,)); ctx.fill()
    ctx.rectangle(-300, 1488, W + 600, 22); fill_stroke(ctx, '#7c6a58', 3, LINE)
    # window, night outside
    wx, wy, ww, wh = 90, 360, 330, 440
    ctx.rectangle(wx, wy, ww, wh)
    ctx.set_source(lin_grad(0, wy, 0, wy + wh, [(0, '#0c1433'), (1, '#2c2d5c')])); ctx.fill()
    ellipse(ctx, wx + 230, wy + 110, 40, 40); setc(ctx, '#fff4d2'); ctx.fill()
    ellipse(ctx, wx + 214, wy + 100, 36, 36); setc(ctx, '#162046'); ctx.fill()   # crescent
    rr = _rng(4)
    for _ in range(14):
        ellipse(ctx, wx + rr.uniform(10, ww - 10), wy + rr.uniform(10, wh * 0.6), 2.5, 2.5)
        setc(ctx, (1, 1, 0.9, 0.5 + 0.5 * abs(math.sin(t * 2 + _)))); ctx.fill()
    for k in range(1, 3):   # bars
        ctx.move_to(wx + k * ww / 3, wy); ctx.line_to(wx + k * ww / 3, wy + wh)
    ctx.move_to(wx, wy + wh / 2); ctx.line_to(wx + ww, wy + wh / 2)
    setc(ctx, '#3a3a3a'); ctx.set_line_width(7); ctx.stroke()
    ctx.rectangle(wx, wy, ww, wh); setc(ctx, LINE); ctx.set_line_width(8); ctx.stroke()
    for side in (0, 1):   # curtains
        x0 = wx - 60 if side == 0 else wx + ww - 30
        ctx.move_to(x0, wy - 40)
        ctx.curve_to(x0 + 20, wy + 200, x0 - 10, wy + 380, x0 + 10, wy + wh + 60)
        ctx.line_to(x0 + 90, wy + wh + 60)
        ctx.curve_to(x0 + 70, wy + 360, x0 + 100, wy + 180, x0 + 90, wy - 40)
        ctx.close_path()
        ctx.set_source(lin_grad(x0, 0, x0 + 90, 0, [(0, '#a8324a'), (0.5, '#d65a6e'), (1, '#9a2c42')])); ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(wx - 90, wy - 52, ww + 180, 16); fill_stroke(ctx, '#7a5a3a', 3, LINE)
    # wall clock (it's after sunset)
    cx, cy = 790, 330
    ellipse(ctx, cx, cy, 70, 70); fill_stroke(ctx, '#fffaf0', 6, LINE)
    for k in range(12):
        a = k * math.pi / 6
        ctx.move_to(cx + 54 * math.sin(a), cy - 54 * math.cos(a)); ctx.line_to(cx + 62 * math.sin(a), cy - 62 * math.cos(a))
    setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    h, m = clock
    for ang, L, w in (((h % 12 + m / 60) * math.pi / 6, 34, 7), (m * math.pi / 30, 52, 5)):
        ctx.move_to(cx, cy); ctx.line_to(cx + L * math.sin(ang), cy - L * math.cos(ang))
        setc(ctx, LINE); ctx.set_line_width(w); ctx.set_line_cap(1); ctx.stroke()
    # framed photo
    ctx.rectangle(700, 520, 180, 140); fill_stroke(ctx, '#c9a06a', 6, LINE)
    ctx.rectangle(718, 538, 144, 104); setc(ctx, '#9fc3d6'); ctx.fill()
    ctx.move_to(718, 642); ctx.line_to(770, 580); ctx.line_to(810, 620); ctx.line_to(840, 595); ctx.line_to(862, 642)
    ctx.close_path(); setc(ctx, '#5b8a4a'); ctx.fill()
    # cabinet with the drawer (left)
    x0, y0, x1, y1 = 40, 1080, 380, 1500
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    ctx.set_source(lin_grad(x0, 0, x1, 0, [(0, '#8a5a32'), (0.5, '#a26c3c'), (1, '#7a4c28')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(x0 - 14, y0 - 24, x1 - x0 + 28, 26); fill_stroke(ctx, '#6e4524', 4, LINE)
    ctx.rectangle(x0 + 20, 1260, x1 - x0 - 40, 220); fill_stroke(ctx, '#94643a', 4, LINE)   # lower door
    # the drawer slides out by `drawer`
    dx = 0
    dy = 1120 + 0
    ctx.rectangle(x0 + 20, dy - 6 * drawer, x1 - x0 - 40, 110 + 12 * drawer)
    setc(ctx, (0, 0, 0, 0.35)); ctx.fill()
    ox = 60 * drawer
    ctx.rectangle(x0 + 20 + ox * 0.3, dy - 14 * drawer, x1 - x0 - 40, 110 + 26 * drawer)
    ctx.set_source(lin_grad(0, dy, 0, dy + 110, [(0, '#b07a44'), (1, '#8a5a32')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    hx, hy = (x0 + x1) / 2 + ox * 0.3, dy + 50 + 6 * drawer
    ctx.rectangle(hx - 40, hy - 8, 80, 16); fill_stroke(ctx, '#d9b24a', 3, LINE)
    ellipse(ctx, hx, hy + 30, 7, 9); setc(ctx, LINE); ctx.fill()   # keyhole
    if locked > 0.01:   # a big brass padlock, comically oversized
        ly = hy + 70 - 40 * (1 - smooth(locked))
        ctx.save(); ctx.translate(hx, ly)
        ctx.arc(0, -18, 26, math.pi, 2 * math.pi); setc(ctx, '#8a8f96', min(1, locked * 2)); ctx.set_line_width(10); ctx.stroke()
        ctx.rectangle(-36, -18, 72, 60); setc(ctx, '#e0b23a', min(1, locked * 2)); ctx.fill_preserve()
        setc(ctx, LINE, min(1, locked * 2)); ctx.set_line_width(4); ctx.stroke()
        ellipse(ctx, 0, 10, 7, 10); setc(ctx, LINE, min(1, locked * 2)); ctx.fill()
        ctx.restore()
    # steel tumbler + radio on top
    ctx.rectangle(110, 970, 150, 86); fill_stroke(ctx, '#3f5f7a', 4, LINE)
    ellipse(ctx, 150, 1013, 26, 26); fill_stroke(ctx, '#d0c8b8', 3, LINE)
    ctx.rectangle(190, 990, 52, 10); setc(ctx, '#d0c8b8'); ctx.fill()
    # sofa (back part; seat front is drawn by home_front so sitters sink into it)
    sx0, sx1 = 430, 1060
    ctx.move_to(sx0, 1560); ctx.line_to(sx0, 1230); ctx.curve_to(sx0, 1190, sx0 + 30, 1170, sx0 + 70, 1170)
    ctx.line_to(sx1 - 70, 1170); ctx.curve_to(sx1 - 30, 1170, sx1, 1190, sx1, 1230); ctx.line_to(sx1, 1560); ctx.close_path()
    ctx.set_source(lin_grad(0, 1170, 0, 1560, [(0, '#3f7a6a'), (1, '#2c5a4e')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    for k in range(1, 3):
        ctx.move_to(sx0 + k * (sx1 - sx0) / 3, 1200); ctx.line_to(sx0 + k * (sx1 - sx0) / 3, 1540)
    setc(ctx, (0, 0, 0, 0.2)); ctx.set_line_width(4); ctx.stroke()
    ellipse(ctx, 1000, 1330, 50, 60); fill_stroke(ctx, '#f1c40f', 4, LINE)   # cushion
    # ceiling bulb on a flex, glowing
    ctx.move_to(540, -400); ctx.line_to(540, 120); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ctx.set_source(rad_grad(540, 170, 10, 900, [(0, (1, 0.95, 0.8, 0.45 * bulb)), (0.35, (1, 0.9, 0.7, 0.12 * bulb)), (1, (1, 0.9, 0.7, 0))]))
    ctx.paint()
    ellipse(ctx, 540, 170, 34, 44); fill_stroke(ctx, mix('#c8c0a8', '#fffbe8', bulb), 4, LINE)
    ctx.rectangle(524, 112, 32, 22); fill_stroke(ctx, '#8a8f96', 3, LINE)


def home_front(ctx, t, **kw):
    """Sofa seat and arms, drawn over anyone sitting on it."""
    sx0, sx1 = 430, 1060
    ctx.rectangle(sx0 + 40, 1560, sx1 - sx0 - 80, 210)
    ctx.set_source(lin_grad(0, 1560, 0, 1770, [(0, '#4f9482'), (1, '#33665a')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(sx0 + 50, 1600); ctx.line_to(sx1 - 50, 1600); setc(ctx, (1, 1, 1, 0.12)); ctx.set_line_width(8); ctx.stroke()
    for ax in (sx0 - 10, sx1 - 90):
        ctx.rectangle(ax, 1420, 100, 350)
        ctx.set_source(lin_grad(ax, 0, ax + 100, 0, [(0, '#3f7a6a'), (0.5, '#55a08c'), (1, '#2c5a4e')])); ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
        ellipse(ctx, ax + 50, 1420, 50, 22); fill_stroke(ctx, '#55a08c', 5, LINE)
    for lx in (sx0 + 20, sx1 - 40):
        ctx.rectangle(lx, 1770, 24, 50); fill_stroke(ctx, '#5a3a22', 3, LINE)


# ---------------------------------------------------------------- the village flashback (shot tint makes it sepia)
def village(ctx, t, glow=1.0, **kw):
    _plaster(ctx, -300, -400, W + 300, 1450, '#a8784e', seed=23, blot=0.09)
    r = _rng(8)
    for _ in range(30):   # mud-plaster swirls
        x, y = r.uniform(-100, W + 100), r.uniform(-100, 1400)
        ctx.arc(x, y, r.uniform(30, 80), r.uniform(0, 3), r.uniform(3, 6))
        setc(ctx, (0.4, 0.25, 0.15, 0.12)); ctx.set_line_width(5); ctx.stroke()
    # floor: plastered earth
    ctx.rectangle(-300, 1450, W + 600, H)
    ctx.set_source(lin_grad(0, 1450, 0, H, [(0, '#6e4c32'), (1, '#8a6444')])); ctx.fill()
    # a wall niche (aala) with the lantern
    nx, ny = 760, 700
    ctx.move_to(nx - 110, ny + 260); ctx.line_to(nx - 110, ny + 20); ctx.curve_to(nx - 110, ny - 80, nx + 110, ny - 80, nx + 110, ny + 20)
    ctx.line_to(nx + 110, ny + 260); ctx.close_path()
    setc(ctx, '#3a2516'); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(6); ctx.stroke()
    lantern(ctx, nx, ny + 250, 1.1, t, glow=1.4 * glow)
    # hanging clothes line and a matka
    ctx.move_to(-100, 520); ctx.curve_to(300, 600, 500, 600, 600, 540); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    for (x, c) in ((120, '#c06040'), (300, '#d8b060')):
        poly(ctx, [(x - 60, 560), (x + 60, 575), (x + 50, 760), (x - 50, 750)]); fill_stroke(ctx, c, 4, LINE)
    ellipse(ctx, 980, 1400, 110, 120); fill_stroke(ctx, '#a0522d', 5, LINE)
    ellipse(ctx, 980, 1290, 50, 16); fill_stroke(ctx, '#7a3a1e', 4, LINE)
    # darkness everywhere the lantern doesn't reach
    ctx.set_source(rad_grad(nx, ny + 180, 200, 1300, [(0, (0, 0, 0, 0)), (0.5, (0.05, 0.02, 0.0, 0.45)), (1, (0.02, 0.0, 0.0, 0.85))]))
    ctx.rectangle(-400, -600, W + 800, H + 1200); ctx.fill()


def village_front(ctx, t, **kw):
    pass


# ---------------------------------------------------------------- chalkboards
def board_stamp(ctx, t, k):
    """Safety rule + fear = superstition. A red stamp lands on Dadi's lantern memory."""
    ctext(ctx, "DADI'S VILLAGE, LONG AGO", 540, 420, 52, smooth(k * 6))
    a = smooth(k * 6 - 0.3)
    # a chalk picture frame with a lantern, a blade and a finger
    chalk_line(ctx, [(220, 520), (860, 520), (860, 1000), (220, 1000), (220, 520)], a, 7)
    if a > 0.3:
        ctx.save(); ctx.translate(380, 900); ctx.scale(0.9, 0.9)
        chalk_line(ctx, [(-40, 0), (40, 0), (34, -40), (30, -120), (-30, -120), (-34, -40), (-40, 0)], a, 6)
        chalk_line(ctx, [(-6, -60), (0, -100), (6, -60)], a, 5, (1, 0.86, 0.4))
        ctx.restore()
        ctext(ctx, 'one lantern', 380, 980, 36, a)
        chalk_line(ctx, [(600, 820), (780, 760), (790, 790), (620, 840)], a, 6)   # blade
        ctext(ctx, 'sharp blade', 700, 900, 36, a)
        ctext(ctx, 'dark!', 540, 600, 44, a, col=(0.6, 0.75, 1.0))
    # STAMP
    s = smooth((k - 0.18) * 9)
    if s > 0:
        ctx.save(); ctx.translate(540, 760); ctx.rotate(-0.16)
        sc = 1 + 1.6 * (1 - s)
        ctx.scale(sc, sc)
        ctx.rectangle(-300, -70, 600, 140)
        setc(ctx, (0.9, 0.2, 0.2, 0.9 * s)); ctx.set_line_width(12); ctx.stroke()
        _text(ctx, 'SAFETY RULE', 0, 34, 96, (0.92, 0.22, 0.2), font='Kalam', alpha=0.95 * s)
        ctx.restore()
    # the equation
    e1, e2, e3 = (smooth(k * 7 - 3.0 - i * 0.6) for i in range(3))
    ctext(ctx, 'safety rule', 540, 1150, 64, e1, col=(0.6, 0.95, 0.6))
    ctext(ctx, '+ FEAR', 540, 1250, 70, e2, col=(1, 0.6, 0.5))
    ctext(ctx, '("Lakshmi will leave!")', 540, 1320, 40, e2, col=(0.85, 0.85, 0.8))
    chalk_line(ctx, [(300, 1360), (780, 1360)], e3, 6)
    ctext(ctx, '= SUPERSTITION', 540, 1460, 76, e3, col=(1, 0.86, 0.4))


def board_nail(ctx, t, k):
    """Your nail is keratin: dead cells, no nerves."""
    ctext(ctx, 'INSIDE YOUR FINGERTIP', 540, 420, 56, smooth(k * 6))
    a = smooth(k * 5 - 0.3)
    # fingertip in profile
    chalk_line(ctx, [(150, 1000), (560, 1000), (720, 990), (820, 940), (850, 860), (820, 790), (760, 760), (560, 740), (150, 740)], a, 8)
    # nail plate on top
    b = smooth(k * 5 - 1.0)
    chalk_line(ctx, [(470, 730), (600, 712), (740, 716), (850, 760), (880, 810)], b, 16, (0.98, 0.9, 0.6))
    ctext(ctx, 'NAIL = KERATIN', 690, 650, 52, b, col=(0.98, 0.9, 0.6))
    ctext(ctx, 'dead cells', 690, 700, 38, b)
    # nerves in the finger stop before the nail
    c = smooth(k * 5 - 2.0)
    for j, yy in enumerate((880, 920, 960)):
        chalk_line(ctx, [(170, yy), (330, yy - 10), (480, yy - 30 - j * 6), (620, yy - 60 - j * 6)], c, 5, (1, 0.6, 0.5))
    ctext(ctx, 'nerves live here', 330, 1070, 40, c, col=(1, 0.6, 0.5))
    ctext(ctx, 'NO NERVES', 870, 900, 46, c, col=(0.6, 0.95, 0.6))
    # same stuff as hair and claws
    d = smooth(k * 5 - 2.7)
    ctext(ctx, 'same stuff as...', 540, 1190, 48, d)
    chalk_line(ctx, [(260, 1260), (240, 1330), (270, 1400), (250, 1460)], d, 5)
    chalk_line(ctx, [(290, 1260), (275, 1330), (300, 1400), (285, 1460)], d, 5)
    ctext(ctx, 'hair', 270, 1520, 44, d)
    chalk_line(ctx, [(760, 1440), (780, 1340), (830, 1290), (860, 1300), (830, 1360), (820, 1440)], d, 6)
    ctext(ctx, "Kaalu's claws", 790, 1520, 44, d)
    # no opinion about the time
    e = smooth(k * 5 - 3.7)
    if e > 0:
        ctx.arc(540, 1380, 70, 0, 2 * math.pi * e); setc(ctx, CHALK + (0.9,)); ctx.set_line_width(6); ctx.stroke()
        chalk_line(ctx, [(540, 1380), (540, 1330)], e, 6); chalk_line(ctx, [(540, 1380), (580, 1395)], e, 6)
        chalk_line(ctx, [(460, 1300), (620, 1460)], smooth(e * 2 - 1), 9, (1, 0.5, 0.45))


def board_bulb(ctx, t, k):
    """Then: one lantern + blade. Now: LED bulb + clipper with a catcher."""
    ctext(ctx, 'THEN', 290, 440, 60, smooth(k * 6), col=(1, 0.75, 0.5))
    ctext(ctx, 'NOW', 790, 440, 60, smooth(k * 6 - 1.5), col=(0.6, 0.95, 0.6))
    chalk_line(ctx, [(540, 400), (540, 1100)], smooth(k * 6 - 0.5), 4)
    a = smooth(k * 6 - 0.4)
    if a > 0:   # lantern, dim
        ctx.save(); ctx.translate(290, 760)
        chalk_line(ctx, [(-50, 0), (50, 0), (42, -50), (38, -150), (-38, -150), (-42, -50), (-50, 0)], a, 6)
        chalk_line(ctx, [(-8, -70), (0, -120), (8, -70)], a, 5, (1, 0.86, 0.4))
        ctx.restore()
        ctx.set_source(rad_grad(290, 680, 5, 140, [(0, (1, 0.8, 0.4, 0.25 * a)), (1, (1, 0.8, 0.4, 0))])); ctx.paint()
        ctext(ctx, 'dim, flickers', 290, 840, 40, a)
        chalk_line(ctx, [(200, 960), (360, 910), (370, 935), (210, 985)], a, 6)
        ctext(ctx, 'blade', 290, 1060, 40, a)
    b = smooth(k * 6 - 1.8)
    if b > 0:   # LED bulb, bright, with rays
        ctx.save(); ctx.translate(790, 680)
        ctx.set_source(rad_grad(0, 0, 10, 260, [(0, (1, 1, 0.85, 0.5 * b)), (1, (1, 1, 0.85, 0))])); ctx.paint()
        ctx.arc(0, -10, 70, math.pi * 0.8, math.pi * 2.2)
        setc(ctx, CHALK + (0.92 * b,)); ctx.set_line_width(7); ctx.stroke()
        chalk_line(ctx, [(-40, 40), (-34, 90), (34, 90), (40, 40)], b, 6)
        for j in range(10):
            an = j * math.pi / 5 + t * 0.4
            chalk_line(ctx, [(110 * math.cos(an), -10 + 110 * math.sin(an)), (150 * math.cos(an), -10 + 150 * math.sin(an))], b, 5, (1, 0.95, 0.6))
        ctx.restore()
        ctext(ctx, 'LED bulb: bright', 790, 840, 40, b)
    c = smooth(k * 6 - 2.8)
    if c > 0:
        ctx.save(); ctx.translate(790, 960); ctx.scale(1.5, 1.5)
        chalk_line(ctx, [(-60, 6), (50, 12), (54, 20), (-60, 18)], c, 4)
        chalk_line(ctx, [(-48, 2), (62, -10)], c, 4)
        chalk_line(ctx, [(-50, -14), (20, -14), (20, 14), (-50, 14), (-50, -14)], c, 3, (0.6, 0.85, 1.0))
        ctx.restore()
        ctext(ctx, 'clipper + catcher', 790, 1060, 40, c, col=(0.6, 0.85, 1.0))
    d = smooth(k * 6 - 3.9)
    ctext(ctx, 'LED bulb + clipper', 540, 1250, 70, d, col=(1, 0.86, 0.4))
    ctext(ctx, '= risk solved', 540, 1350, 70, d, col=(0.6, 0.95, 0.6))
    e = smooth(k * 6 - 4.6)
    ctext(ctx, 'the reason is gone', 540, 1470, 52, e)


# ---------------------------------------------------------------- sound effects
_orig_sfx = score.Mix.sfx_at


def _sfx_at(self, t, name):
    SR = score.SR
    r = self.rng
    if name == 'clip':      # nail clipper: a sharp metal click
        m = int(0.12 * SR); tm = np.arange(m) / SR
        s = (np.sin(2 * np.pi * 4200 * tm) * 0.6 + r.standard_normal(m) * 0.5) * np.exp(-tm * 90)
        self.add(self.sfx, t, s, 0.16)
    elif name == 'clang':   # steel tray and glasses hitting the floor
        m = int(1.6 * SR); tm = np.arange(m) / SR
        s = sum(np.sin(2 * np.pi * f * tm) * np.exp(-tm * d) / (i + 1)
                for i, (f, d) in enumerate(((523, 3.0), (1187, 4.0), (1730, 5.5), (2870, 7.0), (3950, 9.0))))
        s = s * (1 + 0.5 * np.sin(2 * np.pi * 7 * tm)) + score.lp(r.standard_normal(m), 3000) * np.exp(-tm * 18) * 0.8
        self.add(self.sfx, t, s, 0.14)
        for k in range(5):   # glasses tinkling
            mm = int(0.25 * SR); tt = np.arange(mm) / SR
            self.add(self.sfx, t + 0.15 + k * r.uniform(0.08, 0.2), np.sin(2 * np.pi * r.uniform(2500, 4200) * tt) * np.exp(-tt * 25), 0.06)
    elif name == 'lock':    # padlock snapping shut
        for k, f in enumerate((1800, 900)):
            m = int(0.09 * SR); tm = np.arange(m) / SR
            self.add(self.sfx, t + k * 0.12, (np.sin(2 * np.pi * f * tm) + r.standard_normal(m) * 0.6) * np.exp(-tm * 70), 0.15)
    elif name == 'crickets':   # 6 s of night crickets
        m = int(6 * SR); tm = np.arange(m) / SR
        s = np.sin(2 * np.pi * 4400 * tm) * (np.sin(2 * np.pi * 30 * tm) > 0.3) * (np.sin(2 * np.pi * 1.6 * tm) > 0.1)
        self.add(self.sfx, t, s * np.minimum(1, np.minimum(tm, 6 - tm)), 0.012)
    else:
        _orig_sfx(self, t, name)


score.Mix.sfx_at = _sfx_at


# ---------------------------------------------------------------- register
scisets.SETS['home'] = (home, home_front)
scisets.SETS['village'] = (village, None)
scisets.BOARDS.update(stamp=board_stamp, nail=board_nail, bulb=board_bulb)
PROPS['tray'] = lambda ctx, x, y, sc, t=0.0, **k: tray(ctx, x, y, sc, t, **k)
PROPS['thali'] = lambda ctx, x, y, sc, t=0.0, **k: thali(ctx, x, y, sc, t, **k)
PROPS['clipper'] = lambda ctx, x, y, sc, t=0.0, **k: clipper(ctx, x, y, sc, **k)
PROPS['puddle'] = lambda ctx, x, y, sc, t=0.0, **k: puddle(ctx, x, y, sc)
