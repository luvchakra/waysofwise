"""The Ways of Science, Intermediate (episodes 11-20): props, things on the counter and Why Diary doodles.

Importing this module (sci.engine does) registers every prop below in PROPS and a doodle per episode in extras.DOODLES
(haldi, circuit, tawa, roti, spoon, minute, tummy, plant, shadow, globe). (x, y) is the bottom middle of a thing that
stands on something, or its centre for round things and diagrams. k, melt, on... run 0..1 so a shot can animate them.
"""
import math, random
from .art import setc, mix, ellipse, fill_stroke, rad_grad, lin_grad, poly, hexc
from .sets import smooth, lerp, PROPS
from . import extras, joshi, scisets
from .people import LINE
from .extras import _round_rect, _steel, glass, vapour, sun

INK = (0.2, 0.2, 0.25)


def _stext(ctx, *a, **k):
    joshi._stext(ctx, *a, **k)
    ctx.new_path()   # show_text leaves a current point, and the next circle would be joined to it by a line


def xray(ctx, t, **kw):
    """Dabba's X-ray board: a calm dark blue grid to look inside things on (set='xray')."""
    ctx.rectangle(-600, -600, 2280, 3120)
    ctx.set_source(rad_grad(540, 860, 100, 1300, [(0, '#2b5f88'), (0.6, '#1a3d60'), (1, '#0f2540')])); ctx.fill()
    for i in range(-10, 30):
        ctx.move_to(i * 72, -600); ctx.line_to(i * 72, 2520)
        ctx.move_to(-600, i * 72 * 1.4); ctx.line_to(1680, i * 72 * 1.4)
    setc(ctx, (0.6, 0.9, 1.0, 0.1)); ctx.set_line_width(2); ctx.stroke()


scisets.SETS['xray'] = (xray, None)


def _line(ctx, pts, col, w, close=False):
    ctx.new_path()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    if close:
        ctx.close_path()
    ctx.set_line_cap(1); ctx.set_line_join(1)
    setc(ctx, col); ctx.set_line_width(w); ctx.stroke()


def _arrow(ctx, x0, y0, x1, y1, col, w=10):
    a = math.atan2(y1 - y0, x1 - x0)
    h = w * 2.6
    _line(ctx, [(x0, y0), (x1 - math.cos(a) * h * 0.7, y1 - math.sin(a) * h * 0.7)], col, w)
    poly(ctx, [(x1, y1), (x1 - math.cos(a - 0.5) * h, y1 - math.sin(a - 0.5) * h),
               (x1 - math.cos(a + 0.5) * h, y1 - math.sin(a + 0.5) * h)])
    setc(ctx, col); ctx.fill()


def _tag(ctx, txt, x, y, size, col=(1, 1, 1), bg=(0.12, 0.1, 0.1, 0.72), a=1.0):
    """A small readable label on a dark plate."""
    if a <= 0.01:
        return
    ctx.select_font_face('Kalam', 0, 1); ctx.set_font_size(size)
    w = ctx.text_extents(txt).x_advance
    _round_rect(ctx, x - w / 2 - size * 0.4, y - size * 0.62, w + size * 0.8, size * 1.24, size * 0.35)
    setc(ctx, bg[:3] + (bg[3] * a,)); ctx.fill()
    _stext(ctx, txt, x, y, size, col, a, font='Kalam')


# ================================================================ 11. haldi: acids and bases
def kurta(ctx, x, y, s=1.0, t=0.0, stain=1.0, red=0.0, lemon=0.0, foam=0.0):
    """Mili's white kurta spread on the counter wall, (x, y) its hem middle. The haldi stain goes red with soap, and back
    to yellow with lemon."""
    p = [(-150, 0), (150, 0), (128, -300), (235, -215), (285, -290), (150, -430), (60, -455), (-60, -455), (-150, -430),
         (-285, -290), (-235, -215), (-128, -300)]
    poly(ctx, [(x + a * s, y + b * s) for a, b in p])
    fill_stroke(ctx, '#fbf8f0', 4 * s, LINE)
    ctx.new_path(); ctx.arc(x, y - 455 * s, 58 * s, 0, math.pi); ctx.close_path()
    fill_stroke(ctx, '#e9e2d2', 3.5 * s, LINE)
    for i in range(3):
        ellipse(ctx, x, y - (375 - i * 34) * s, 5 * s, 5 * s); setc(ctx, '#d2a24a'); ctx.fill()
    if stain > 0.01:
        c = mix(mix('#f2b81c', '#c22f1e', red), '#f2b81c', lemon)
        r = random.Random(2)
        for i in range(12):
            a = i * 0.524
            d = r.uniform(18, 58) * s * stain
            ellipse(ctx, x + 20 * s + math.cos(a) * d, y - 190 * s + math.sin(a) * d * 0.9, r.uniform(26, 44) * s * stain, r.uniform(24, 38) * s * stain)
            setc(ctx, c); ctx.fill()
    if foam > 0.01:
        r = random.Random(4)
        for i in range(16):
            ellipse(ctx, x + r.uniform(-80, 110) * s, y - 190 * s + r.uniform(-70, 60) * s, r.uniform(9, 22) * s, r.uniform(9, 22) * s)
            setc(ctx, (1, 1, 1, 0.75 * foam)); ctx.fill_preserve(); setc(ctx, (0.6, 0.75, 0.9, 0.6 * foam)); ctx.set_line_width(2 * s); ctx.stroke()


STRIP = (('LEMON', '#f2d21c', 0), ('SOAP', '#8fd0f0', 1), ('SALT WATER', '#eef4f8', 0.0), ('BAKING SODA', '#ffffff', 1))


def haldi_strips(ctx, x, y, s=1.0, t=0.0, k=0.0, n=4, names=True):
    """Yellow haldi paper strips; k (0..n) dabs one after another: soap and baking soda turn their strip red."""
    for i, (nm, col, base) in enumerate(STRIP[:n]):
        cx = x + (i - (n - 1) / 2) * 205 * s
        _round_rect(ctx, cx - 62 * s, y - 360 * s, 124 * s, 330 * s, 8 * s)
        fill_stroke(ctx, '#f6c62e', 4 * s, LINE)
        kk = smooth(k - i)
        if kk > 0.01:
            ellipse(ctx, cx, y - 200 * s, 48 * s * kk, 84 * s * kk)
            setc(ctx, mix('#f6c62e', '#b92b1f', base) if base else '#eab92a'); ctx.fill()
        if names:
            for j, w in enumerate(reversed(nm.split())):      # above the strip: below it the dark counter hides them
                _tag(ctx, w, cx, y - (392 + 52 * j) * s, 38 * s)


def ant(ctx, x, y, s=1.0, t=0.0):
    for a in (-1, 0, 1):
        for sd in (-1, 1):
            _line(ctx, [(x + a * 12 * s, y - 14 * s), (x + a * 20 * s + sd * 8 * s, y + 14 * s + math.sin(t * 12 + a) * 3 * s)], '#4a1c12', 3.5 * s)
    for dx, r in ((-32, 19), (0, 13), (26, 15)):
        ellipse(ctx, x + dx * s, y - 16 * s, r * s, r * 0.85 * s); fill_stroke(ctx, '#8c2f1c', 2.5 * s, LINE)
    for d in (8, 20):
        _line(ctx, [(x + 32 * s, y - 26 * s), (x + (32 + d) * s, y - 48 * s)], '#4a1c12', 3 * s)


# ================================================================ 12. circuits
def circuit(ctx, x, y, s=1.0, t=0.0, on=1.0, gap='switch', closed=1.0, flow=1.0, flip=0.0):
    """A cell, a small bulb and wires in a loop, (x, y) its middle. gap: what sits in the gap: 'switch', 'none', 'spoon',
    'eraser', 'pencil'. closed: switch down. on: bulb glow. flow: moving dots along the wire."""
    L, R, T, B = x - 300 * s, x + 300 * s, y - 210 * s, y + 210 * s
    _line(ctx, [(x - 95 * s, B), (L, B), (L, T), (x - 45 * s, T)], '#c8322a', 11 * s)
    _line(ctx, [(x + 45 * s, T), (R, T), (R, B), (x + 95 * s, B)], '#2f5fc0', 11 * s)
    # the cell, bottom
    d = -1 if flip > 0.5 else 1
    _round_rect(ctx, x - 100 * s, B - 42 * s, 200 * s, 84 * s, 12 * s); fill_stroke(ctx, '#2c3038', 4 * s, LINE)
    ctx.rectangle(x + (30 if d > 0 else -92) * s, B - 40 * s, 62 * s, 80 * s); setc(ctx, '#e2872e'); ctx.fill()
    ctx.rectangle(x + (100 if d > 0 else -116) * s, B - 18 * s, 16 * s, 36 * s); fill_stroke(ctx, '#cfd6de', 3 * s, LINE)
    _stext(ctx, '+', x + d * 62 * s, B, 62 * s, (1, 1, 1), 1.0)
    _stext(ctx, '–', x - d * 62 * s, B, 62 * s, (1, 1, 1), 1.0)
    # the bulb, top
    by = T - 90 * s
    if on > 0.01:
        ctx.set_source(rad_grad(x, by, 10 * s, 210 * s, [(0, (1, 0.93, 0.5, 0.95 * on)), (1, (1, 0.9, 0.4, 0))]))
        ctx.arc(x, by, 210 * s, 0, 6.29); ctx.fill()
    ellipse(ctx, x, by, 72 * s, 76 * s); setc(ctx, mix('#dfe8ee', '#fff0a0', on)); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
    _line(ctx, [(x - 24 * s, T - 24 * s), (x - 24 * s, by), (x - 10 * s, by - 20 * s), (x + 2 * s, by + 4 * s), (x + 14 * s, by - 20 * s), (x + 24 * s, by), (x + 24 * s, T - 24 * s)],
          mix('#6a5a4a', '#ff9a1e', on), 5 * s)
    ctx.rectangle(x - 45 * s, T - 26 * s, 90 * s, 52 * s); ctx.set_source(_steel(x - 45 * s, x + 45 * s)); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
    # the gap, on the right-hand wire
    if gap:
        ctx.rectangle(R - 16 * s, y - 62 * s, 32 * s, 124 * s); setc(ctx, '#f7f3ea'); ctx.fill()
        for yy in (-66, 66):
            ellipse(ctx, R, y + yy * s, 14 * s, 14 * s); fill_stroke(ctx, '#e8b33a', 3 * s, LINE)
        if gap == 'switch':
            a = lerp(0.75, 0.0, closed)
            _line(ctx, [(R, y + 66 * s), (R + math.sin(a) * 134 * s, y + 66 * s - math.cos(a) * 134 * s)], '#e8b33a', 13 * s)
        elif gap == 'spoon':
            _line(ctx, [(R, y - 82 * s), (R, y + 70 * s)], '#aeb8c4', 17 * s)
            ellipse(ctx, R, y - 100 * s, 28 * s, 40 * s); fill_stroke(ctx, '#c9d1da', 4 * s, LINE)
        elif gap == 'eraser':
            ctx.rectangle(R - 32 * s, y - 74 * s, 64 * s, 148 * s); fill_stroke(ctx, '#f28fa6', 4 * s, LINE)
        elif gap == 'pencil':
            ctx.rectangle(R - 17 * s, y - 84 * s, 34 * s, 168 * s); fill_stroke(ctx, '#e3a53c', 4 * s, LINE)
    if flow > 0.01 and on > 0.05:
        per = [(x + 95 * s, B), (R, B), (R, T), (L, T), (L, B), (x - 95 * s, B)]
        if d < 0:
            per = per[::-1]
        seg = [math.dist(per[i], per[i + 1]) for i in range(5)]
        tot = sum(seg)
        for i in range(11):
            u = ((t * 0.16 + i / 11) % 1) * tot
            for j, g in enumerate(seg):
                if u <= g:
                    a, b = per[j], per[j + 1]
                    ellipse(ctx, lerp(a[0], b[0], u / g), lerp(a[1], b[1], u / g), 11 * s, 11 * s)
                    setc(ctx, (1, 0.95, 0.4, flow)); ctx.fill(); break
                u -= g


# ================================================================ 13. metals and non-metals
def hammer(ctx, x, y, s=1.0, t=0.0, ang=0.0):
    """(x, y) where the head hits; ang lifts it."""
    ctx.save(); ctx.translate(x + 330 * s, y - 30 * s); ctx.rotate(ang)
    ctx.rectangle(-300 * s, -16 * s, 300 * s, 32 * s); fill_stroke(ctx, '#b07a44', 4 * s, LINE)
    ctx.rectangle(-366 * s, -58 * s, 74 * s, 88 * s); ctx.set_source(_steel(-366 * s, -290 * s)); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
    ctx.restore()


def hit_test(ctx, x, y, s=1.0, t=0.0, kind='metal', k=0.0):
    """Something under the hammer: 'metal' (a bit of aluminium wire) goes flat and wide; 'coal' breaks into bits."""
    ctx.rectangle(x - 230 * s, y - 40 * s, 460 * s, 40 * s); fill_stroke(ctx, '#b98d5a', 4 * s, LINE)
    y0 = y - 40 * s
    if kind == 'metal':
        w, h = lerp(70, 170, k) * s, lerp(34, 9, k) * s
        ellipse(ctx, x, y0 - h, w, h); ctx.set_source(_steel(x - w, x + w)); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
        return
    r = random.Random(3)
    if k < 0.05:
        poly(ctx, [(x - 72 * s, y0), (x - 82 * s, y0 - 45 * s), (x - 30 * s, y0 - 92 * s), (x + 34 * s, y0 - 84 * s), (x + 80 * s, y0 - 38 * s), (x + 66 * s, y0)])
        fill_stroke(ctx, '#2a2a2e', 4 * s, '#111114')
        _line(ctx, [(x - 40 * s, y0 - 50 * s), (x, y0 - 70 * s)], (0.6, 0.6, 0.65, 0.7), 5 * s)
        return
    for i in range(16):
        px = x + (i - 7.5) * 26 * s * k; q = r.uniform(9, 24) * s
        py = y0 - q * 0.6 - max(0, math.sin(min(k, 1) * math.pi)) * r.uniform(10, 90) * s
        poly(ctx, [(px - q, py + q * 0.6), (px - q * 0.4, py - q * 0.6), (px + q * 0.7, py - q * 0.4), (px + q, py + q * 0.6)])
        fill_stroke(ctx, '#2a2a2e', 2.5 * s, '#111114')


def ring_item(ctx, x, y, s=1.0, t=0.0, kind='steel', ring=0.0):
    """A hanging lid (steel) or a block of wood, with sound waves when ring > 0."""
    _line(ctx, [(x, y - 330 * s), (x, y - 180 * s)], '#8a6a4a', 5 * s)
    sw = math.sin(t * 26) * 5 * s * ring
    if kind == 'steel':
        ellipse(ctx, x + sw, y - 100 * s, 100 * s, 100 * s); ctx.set_source(_steel(x - 100 * s, x + 100 * s)); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
        ellipse(ctx, x + sw, y - 100 * s, 66 * s, 66 * s); setc(ctx, (0.3, 0.35, 0.4, 0.45)); ctx.set_line_width(3 * s); ctx.stroke()
    else:
        ctx.rectangle(x - 85 * s, y - 180 * s, 170 * s, 160 * s); fill_stroke(ctx, '#a9743f', 4 * s, LINE)
        for i in range(3):
            _line(ctx, [(x - 70 * s, y - (145 - i * 42) * s), (x + 70 * s, y - (138 - i * 42) * s)], '#8a5a2c', 4 * s)
    for i in range(3):
        ph = (t * 1.4 + i / 3) % 1
        if ring > 0.01:
            for sd in (0, math.pi):
                ctx.new_path(); ctx.arc(x, y - 100 * s, (120 + ph * 130) * s, sd - 0.5, sd + 0.5)
                setc(ctx, (0.95, 0.6, 0.15, ring * (1 - ph))); ctx.set_line_width(9 * s); ctx.stroke()


def nails(ctx, x, y, s=1.0, t=0.0, rust=0.0):
    """Two glasses: a nail in water (goes rusty) and a nail kept dry."""
    for sd, lab in ((-1, 'WET'), (1, 'DRY')):
        cx = x + sd * 190 * s
        glass(ctx, cx, y, s * 1.25, t, fill='#cfe6f5', level=0.55 if sd < 0 else 0.01)
        c = mix('#b8c1cb', '#b4531f', rust) if sd < 0 else '#b8c1cb'
        _line(ctx, [(cx - 22 * s, y - 22 * s), (cx + 30 * s, y - 230 * s)], LINE, 24 * s)
        _line(ctx, [(cx - 22 * s, y - 22 * s), (cx + 30 * s, y - 230 * s)], c, 16 * s)
        _line(ctx, [(cx + 6 * s, y - 238 * s), (cx + 54 * s, y - 226 * s)], c, 16 * s)
        if sd < 0 and rust > 0.1:
            r = random.Random(5)
            for i in range(int(26 * rust)):
                u = r.random()
                ellipse(ctx, cx - 22 * s + 52 * s * u + r.uniform(-10, 10) * s, y - (22 + 200 * u) * s, r.uniform(3, 7) * s, r.uniform(3, 7) * s)
                setc(ctx, '#8a3a12'); ctx.fill()
        _tag(ctx, lab, cx, y + 60 * s, 38 * s)


# ================================================================ 14. changes
def roti_change(ctx, x, y, s=1.0, t=0.0, puff=0.0, burn=0.0, dough=0.0):
    """A roti on a tawa over a small flame. dough 1 = raw, puff 1 = puffed up, burn 1 = black and smoky."""
    for i in range(7):
        fx = x + (i - 3) * 46 * s
        h = (46 + 12 * math.sin(t * 11 + i * 2)) * s
        ctx.move_to(fx - 15 * s, y); ctx.curve_to(fx - 18 * s, y - h * 0.5, fx - 3 * s, y - h * 0.7, fx, y - h)
        ctx.curve_to(fx + 3 * s, y - h * 0.7, fx + 18 * s, y - h * 0.5, fx + 15 * s, y); ctx.close_path()
        setc(ctx, '#4f9be8'); ctx.fill()
    ellipse(ctx, x, y - 76 * s, 240 * s, 40 * s); fill_stroke(ctx, '#2f3238', 5 * s, LINE)
    ctx.rectangle(x + 230 * s, y - 88 * s, 170 * s, 24 * s); fill_stroke(ctx, '#4a4e56', 4 * s, LINE)
    h = lerp(22, 74, puff) * s
    c = mix(mix('#eedfb8', '#e6c07e', 1 - dough), '#1c1614', burn)
    ellipse(ctx, x, y - 84 * s - h * 0.6, 180 * s, h); setc(ctx, c); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
    r = random.Random(7)
    if dough < 0.6:
        for i in range(12):
            a, d = r.uniform(0, 6.28), r.uniform(0.1, 0.8)
            ellipse(ctx, x + math.cos(a) * d * 170 * s, y - 84 * s - h * 0.6 + math.sin(a) * d * h * 0.8, r.uniform(7, 17) * s, r.uniform(4, 8) * s)
            setc(ctx, mix('#a8662a', '#000000', burn)); ctx.fill()
    if burn > 0.05:
        for i in range(5):
            ph = (t * 0.35 + i * 0.2) % 1
            ellipse(ctx, x + (i - 2) * 46 * s + math.sin(t + i) * 24 * s, y - (150 + ph * 330) * s, (28 + 46 * ph) * s, (24 + 38 * ph) * s)
            setc(ctx, (0.3, 0.3, 0.32, 0.5 * burn * (1 - ph))); ctx.fill()


def torn_paper(ctx, x, y, s=1.0, t=0.0, k=0.0):
    for sd in (-1, 1):
        ctx.save(); ctx.translate(x + sd * k * 60 * s, y); ctx.rotate(sd * k * 0.14)
        z = [(0, 0), (16, -60), (-14, -120), (14, -190), (0, -260)]
        poly(ctx, [(a * s, b * s) for a, b in z] + [(sd * 130 * s, -260 * s), (sd * 130 * s, 0)])
        fill_stroke(ctx, '#fbfaf4', 3.5 * s, LINE)
        for i in range(5):
            _line(ctx, [(sd * 34 * s, -(45 + i * 42) * s), (sd * 112 * s, -(45 + i * 42) * s)], (0.45, 0.6, 0.85, 0.7), 3 * s)
        ctx.restore()


def balloon_bottle(ctx, x, y, s=1.0, t=0.0, k=0.0, fizz=0.0):
    """Vinegar in a bottle, baking soda in a balloon on its neck; k blows the balloon up."""
    p = [(-80, 0), (80, 0), (84, -190), (32, -270), (32, -340), (-32, -340), (-32, -270), (-84, -190)]
    poly(ctx, [(x + a * s, y + b * s) for a, b in p]); setc(ctx, (0.85, 0.94, 0.97, 0.75)); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
    ctx.rectangle(x - 76 * s, y - 100 * s, 152 * s, 96 * s); setc(ctx, (0.93, 0.89, 0.72, 0.9)); ctx.fill()
    if fizz > 0.01:
        r = random.Random(9)
        for i in range(34):
            ph = (t * r.uniform(0.6, 1.3) + r.random()) % 1
            ellipse(ctx, x + r.uniform(-64, 64) * s * (1 - ph * 0.5), y - (90 + ph * 150) * s, r.uniform(5, 13) * s, r.uniform(5, 13) * s)
            setc(ctx, (1, 1, 1, 0.85 * fizz)); ctx.fill_preserve(); setc(ctx, (0.5, 0.6, 0.7, 0.5 * fizz)); ctx.set_line_width(1.5 * s); ctx.stroke()
    R = lerp(34, 150, k) * s
    if k < 0.12:
        ctx.save(); ctx.translate(x, y - 345 * s); ctx.rotate(1.9 * (1 - k * 8) if k * 8 < 1 else 0)
        ellipse(ctx, 0, -66 * s, 32 * s, 66 * s); fill_stroke(ctx, '#e8453c', 4 * s, LINE); ctx.restore()
    else:
        ellipse(ctx, x + math.sin(t * 2) * 4 * s, y - 345 * s - R * 1.08, R, R * 1.12)
        ctx.set_source(rad_grad(x - R * 0.35, y - 345 * s - R * 1.5, 4, R * 1.7, [(0, '#ff9a8c'), (1, '#dd3a32')])); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
    ctx.rectangle(x - 38 * s, y - 356 * s, 76 * s, 24 * s); fill_stroke(ctx, '#c42e28', 3 * s, LINE)


# ================================================================ 15. heat
def spoon_cup(ctx, x, y, s=1.0, t=0.0, heat=0.0, dots=0.0, ghee=1.0):
    """A cup of hot chai with a steel spoon and a wooden spoon, a dab of ghee on each; heat climbs the steel one."""
    vapour(ctx, x, y - 270 * s, s * 0.7, t, 0.7)
    for sd in (-1, 1):
        a = (x + sd * 24 * s, y - 60 * s); b = (x + sd * 150 * s, y - 500 * s)
        _line(ctx, [a, b], LINE, 34 * s)
        _line(ctx, [a, b], '#c3ccd6' if sd < 0 else '#b98048', 25 * s)
        if sd < 0 and heat > 0.01:
            e = (lerp(a[0], b[0], heat), lerp(a[1], b[1], heat))
            _line(ctx, [a, e], (0.95, 0.35, 0.15, 0.85), 19 * s)
        m = smooth((heat - 0.8) / 0.2) if sd < 0 else 0
        gx, gy = b[0] - sd * 22 * s, b[1] + 70 * s
        if ghee > 0.5:
            ellipse(ctx, gx - 8 * s * m, gy + 150 * s * m, 21 * s, (19 + 16 * m) * s); fill_stroke(ctx, '#ffe27a', 3 * s, LINE)
        if dots > 0.01 and sd < 0:
            for i in range(9):
                u = (i + 0.5) / 9
                j = math.sin(t * 30 + i * 2) * 9 * s * smooth((heat - u + 0.1) / 0.12)
                ellipse(ctx, lerp(a[0], b[0], u) + j, lerp(a[1], b[1], u), 10 * s, 10 * s)
                setc(ctx, (1, 0.9, 0.3, dots)); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(2 * s); ctx.stroke()
    poly(ctx, [(x - 140 * s, y - 230 * s), (x + 140 * s, y - 230 * s), (x + 104 * s, y), (x - 104 * s, y)]); fill_stroke(ctx, '#e4573d', 4.5 * s, LINE)
    ellipse(ctx, x, y - 230 * s, 140 * s, 28 * s); fill_stroke(ctx, '#a8683a', 4 * s, LINE)
    for sd in (-1, 1):   # the spoons go in through the chai
        _line(ctx, [(x + sd * 68 * s, y - 226 * s), (x + sd * 88 * s, y - 292 * s)], '#c3ccd6' if sd < 0 else '#b98048', 25 * s)
        if sd < 0 and heat > 0.01:
            _line(ctx, [(x + sd * 68 * s, y - 226 * s), (x + sd * 88 * s, y - 292 * s)], (0.95, 0.35, 0.15, 0.85), 19 * s)


def pot_flow(ctx, x, y, s=1.0, t=0.0, k=1.0):
    """A see-through pot on a flame: warm water rises in the middle, cooler water sinks at the sides."""
    for i in range(6):
        fx = x + (i - 2.5) * 44 * s; h = (50 + 12 * math.sin(t * 11 + i * 2)) * s
        ctx.move_to(fx - 15 * s, y); ctx.curve_to(fx - 18 * s, y - h * 0.5, fx - 3 * s, y - h * 0.7, fx, y - h)
        ctx.curve_to(fx + 3 * s, y - h * 0.7, fx + 18 * s, y - h * 0.5, fx + 15 * s, y); ctx.close_path(); setc(ctx, '#ff8a2a'); ctx.fill()
    top, bot = y - 420 * s, y - 60 * s
    _round_rect(ctx, x - 230 * s, top, 460 * s, bot - top, 30 * s); setc(ctx, (0.8, 0.92, 0.98, 0.9)); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(6 * s); ctx.stroke()
    _round_rect(ctx, x - 220 * s, top + 50 * s, 440 * s, bot - top - 60 * s, 24 * s)
    ctx.set_source(lin_grad(0, top, 0, bot, [(0, '#8fc7ea'), (1, mix('#8fc7ea', '#f09a7a', k))])); ctx.fill()
    for sd in (-1, 1):
        for i in range(7):
            a = (t * 0.7 + i / 7 * 6.283) % 6.283
            cx, cy = x + sd * 108 * s, (top + bot) / 2 + 22 * s
            px, py = cx - sd * math.cos(a) * 72 * s, cy - math.sin(a) * 112 * s
            hot = 0.5 + 0.5 * math.cos(a)
            ellipse(ctx, px, py, 13 * s, 13 * s); setc(ctx, mix('#2f6fd0', '#e8402a', hot)); ctx.fill()
    if k > 0.3:
        _arrow(ctx, x, bot - 60 * s, x, top + 90 * s, (0.9, 0.2, 0.1, 0.85), 14 * s)
        for sd in (-1, 1):
            _arrow(ctx, x + sd * 192 * s, top + 100 * s, x + sd * 192 * s, bot - 50 * s, (0.1, 0.3, 0.8, 0.85), 14 * s)


def ice_race(ctx, x, y, s=1.0, t=0.0, melt=0.0):
    """Two ice cubes on plates: one in the open, one wrapped in a woolly sweater. The open one melts first."""
    for sd in (-1, 1):
        cx = x + sd * 190 * s
        ellipse(ctx, cx, y - 14 * s, 160 * s, 32 * s); ctx.set_source(_steel(cx - 160 * s, cx + 160 * s)); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
        m = melt if sd < 0 else melt * 0.18
        ellipse(ctx, cx, y - 18 * s, 130 * s * m, 22 * s * m); setc(ctx, (0.55, 0.78, 0.95, 0.9)); ctx.fill()
        q = (1 - m) * 62 * s
        if q > 3:
            ctx.rectangle(cx - q, y - 22 * s - 1.9 * q, 2 * q, 1.9 * q); setc(ctx, (0.85, 0.95, 1.0, 0.95)); ctx.fill_preserve(); setc(ctx, (0.35, 0.5, 0.7)); ctx.set_line_width(4 * s); ctx.stroke()
        if sd > 0:
            _round_rect(ctx, cx - 112 * s, y - 176 * s, 224 * s, 160 * s, 44 * s); fill_stroke(ctx, '#d8483e', 4 * s, LINE)
            for j in range(4):
                _line(ctx, [(cx + (i * 25 - 88) * s, y - (146 - j * 34 + (12 if i % 2 else 0)) * s) for i in range(8)], '#f7d9b0', 6 * s)
        _tag(ctx, 'NO SWEATER' if sd < 0 else 'SWEATER', cx, y + 60 * s, 36 * s)


# ================================================================ 16. time and motion
def pendulum(ctx, x, y, s=1.0, t=0.0, length=1.0, amp=0.35, bob='small', T=None, t0=0.0, frame=True):
    """A pendulum hung at (x, y). length 1 = 300 px. Its time per swing goes with the square root of its length."""
    L = 320 * s * length
    T = T or 1.9 * math.sqrt(length)
    a = amp * math.cos(2 * math.pi * (t - t0) / T)
    bx, by = x + math.sin(a) * L, y + math.cos(a) * L
    if frame:
        ctx.rectangle(x - 90 * s, y - 24 * s, 180 * s, 24 * s); fill_stroke(ctx, '#a9743f', 4 * s, LINE)
    _line(ctx, [(x, y), (bx, by)], '#4a3a30', 5 * s)
    r = (52 if bob == 'big' else 32) * s
    if bob == 'laddoo':
        joshi.laddoo(ctx, bx, by + 26 * s, s * 1.7)
    else:
        ellipse(ctx, bx, by + r * 0.8, r, r); ctx.set_source(rad_grad(bx - r * 0.3, by + r * 0.4, 2, r * 1.4, [(0, '#fff2c0'), (0.4, '#e8b33a'), (1, '#a8741a')])); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()


def drip_clock(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """A small bowl with a hole, floating in a big bowl of water: it fills slowly and sinks (ghatika yantra)."""
    d = lerp(0, 92, smooth(k)) * s
    top = y - 250 * s
    ellipse(ctx, x, top, 270 * s, 46 * s); setc(ctx, '#8fc7ea'); ctx.fill()
    bx = x
    ctx.save()
    ctx.rectangle(x - 400 * s, top - 260 * s, 800 * s, 260 * s + (22 * s if k < 0.98 else 0)); ctx.clip()
    ctx.move_to(bx - 104 * s, top - 74 * s + d); ctx.curve_to(bx - 96 * s, top + 60 * s + d, bx + 96 * s, top + 60 * s + d, bx + 104 * s, top - 74 * s + d); ctx.close_path()
    ctx.set_source(lin_grad(bx - 104 * s, 0, bx + 104 * s, 0, [(0, '#b0622a'), (0.4, '#f0b070'), (1, '#8a4418')])); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
    ellipse(ctx, bx, top - 74 * s + d, 104 * s, 20 * s); fill_stroke(ctx, '#7a3c14', 4 * s, LINE)
    ellipse(ctx, bx, top - 68 * s + d, 92 * s * k, 15 * s * k); setc(ctx, '#8fc7ea'); ctx.fill()
    ctx.restore()
    ctx.move_to(x - 270 * s, top); ctx.curve_to(x - 250 * s, y + 20 * s, x + 250 * s, y + 20 * s, x + 270 * s, top)
    ctx.curve_to(x + 220 * s, top + 60 * s, x - 220 * s, top + 60 * s, x - 270 * s, top); ctx.close_path()
    ctx.set_source(_steel(x - 270 * s, x + 270 * s)); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5 * s); ctx.stroke()


def race_track(ctx, x, y, s=1.0, t=0.0, metres=6):
    """A chalk track on the terrace floor, a mark every metre, start on the left."""
    x0, x1 = x - 420 * s, x + 420 * s
    for dy in (-70, 0, 70):
        _line(ctx, [(x0, y + dy * s), (x1, y + dy * s)], (1, 1, 0.95, 0.85), 5 * s)
    for i in range(metres + 1):
        px = lerp(x0, x1, i / metres)
        _line(ctx, [(px, y - 70 * s), (px, y + 70 * s)], (1, 1, 0.95, 0.85 if i in (0, metres) else 0.4), (9 if i in (0, metres) else 4) * s)
        _stext(ctx, str(i), px, y + 104 * s, 38 * s, (1, 1, 0.95), 1.0, font='Kalam')


# ================================================================ 17. the food's journey, and breathing
PATH = [(0, -560), (0, -500), (0, -400), (-4, -290), (-34, -210), (-60, -130), (10, -100), (64, -60), (50, -20), (-48, -16), (-56, 22), (48, 28),
        (52, 66), (-46, 70), (-40, 104), (60, 112), (108, 96), (112, -20), (104, -62), (-100, -62), (-116, 0), (-112, 110), (-40, 160), (0, 210)]


def body_map(ctx, x, y, s=1.0, t=0.0, k=0.0, organs=1.0, label=None):
    """Gappu's outline with the food pipe, stomach and intestines inside, (x, y) his middle. k 0..1: how far the laddoo is."""
    sh = (0.98, 0.86, 0.72)
    for sd in (-1, 1):
        _line(ctx, [(x + sd * 165 * s, y - 330 * s), (x + sd * 262 * s, y - 40 * s)], LINE, 84 * s)
        _line(ctx, [(x + sd * 165 * s, y - 330 * s), (x + sd * 262 * s, y - 40 * s)], sh, 74 * s)
    _round_rect(ctx, x - 190 * s, y - 390 * s, 380 * s, 650 * s, 110 * s); fill_stroke(ctx, sh, 5 * s, LINE)
    ctx.rectangle(x - 44 * s, y - 450 * s, 88 * s, 90 * s); setc(ctx, sh); ctx.fill()
    ellipse(ctx, x, y - 590 * s, 160 * s, 150 * s); fill_stroke(ctx, sh, 5 * s, LINE)
    ctx.new_path(); ctx.arc(x, y - 620 * s, 152 * s, math.pi, 0); ctx.curve_to(x + 90 * s, y - 690 * s, x - 90 * s, y - 690 * s, x - 152 * s, y - 620 * s); setc(ctx, '#1a120e'); ctx.fill()
    for sd in (-1, 1):
        ellipse(ctx, x + sd * 58 * s, y - 606 * s, 17 * s, 21 * s); setc(ctx, '#3e2412'); ctx.fill()
    ellipse(ctx, x, y - 535 * s, 40 * s, (12 + 9 * abs(math.sin(t * 6)) * (k < 0.06)) * s); setc(ctx, '#8a2f2a'); ctx.fill()
    P = [(x + a * s, y + b * s) for a, b in PATH]
    if organs > 0.01:
        o = organs
        _line(ctx, P[1:5], (0.93, 0.55, 0.5, o), 34 * s)                         # food pipe
        ctx.save(); ctx.translate(x - 44 * s, y - 165 * s); ctx.rotate(0.35)
        ellipse(ctx, 0, 0, 84 * s, 66 * s); setc(ctx, (0.9, 0.42, 0.4, o)); ctx.fill_preserve(); setc(ctx, (0.45, 0.15, 0.13, o)); ctx.set_line_width(4 * s); ctx.stroke(); ctx.restore()
        _line(ctx, P[15:23], (0.72, 0.36, 0.42, o), 46 * s)                      # large intestine
        _line(ctx, P[6:16], (0.45, 0.15, 0.13, o), 33 * s)
        _line(ctx, P[6:16], (0.98, 0.7, 0.6, o), 25 * s)                         # small intestine
    n = len(P) - 1
    u = min(max(k, 0), 0.999) * n
    i = int(u)
    px, py = lerp(P[i][0], P[i + 1][0], u - i), lerp(P[i][1], P[i + 1][1], u - i)
    if k < 0.99:
        sc = lerp(1.5, 0.75, smooth(k / 0.25)) * s
        joshi.laddoo(ctx, px, py, sc)
    if label:
        _tag(ctx, label, x, y + 330 * s, 62 * s)


def lungs(ctx, x, y, s=1.0, t=0.0, air=0.5, arrows=1.0):
    """Two lungs that fill (air 1) and empty (air 0), with air going in or out of the windpipe."""
    _line(ctx, [(x, y - 330 * s), (x, y - 130 * s)], LINE, 50 * s); _line(ctx, [(x, y - 330 * s), (x, y - 130 * s)], '#f3c9b8', 40 * s)
    g = lerp(0.82, 1.1, air)
    for sd in (-1, 1):
        _line(ctx, [(x, y - 140 * s), (x + sd * 90 * s, y - 70 * s)], '#f3c9b8', 30 * s)
        ctx.save(); ctx.translate(x + sd * 150 * s, y + 20 * s); ctx.scale(sd * g * s, g * s)
        ctx.move_to(-90, -40); ctx.curve_to(-80, -190, 20, -240, 70, -120); ctx.curve_to(130, 20, 130, 170, 60, 190); ctx.curve_to(0, 200, -90, 150, -90, -40); ctx.close_path()
        ctx.set_source(rad_grad(0, 0, 10, 240, [(0, '#ffb3a6'), (1, '#e2705f')])); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
        for q in ((-10, -60), (20, 10), (0, 90)):
            _line(ctx, [(-70, -40), q, (q[0] + 40, q[1] + 34)], (0.7, 0.25, 0.22, 0.55), 7)
        ctx.restore()


# ================================================================ 18. plants
def pot_plant(ctx, x, y, s=1.0, t=0.0, droop=0.0, laddoo=0.0, pale=0.0):
    """A money plant in a clay pot, (x, y) the pot's foot; laddoo 1 puts a laddoo in its soil."""
    top = y - 170 * s
    c = mix('#3f9a44', '#c9c46a', max(pale, droop * 0.5))
    for i in range(7):
        sd = -1 if i % 2 else 1
        yy = top - (40 + i * 52) * s
        xx = x + math.sin(t * 1.2 + i) * 4 * s
        ang = sd * (0.7 + 1.0 * droop)
        ex, ey = xx + math.sin(ang) * 120 * s, yy - math.cos(ang) * 96 * s
        _line(ctx, [(x, yy + 30 * s), (ex, ey)], '#4a7a34', 8 * s)
        ctx.save(); ctx.translate(ex, ey); ctx.rotate(ang)
        ctx.move_to(0, 24 * s); ctx.curve_to(-66 * s, 8 * s, -50 * s, -60 * s, 0, -90 * s); ctx.curve_to(50 * s, -60 * s, 66 * s, 8 * s, 0, 24 * s); ctx.close_path()
        fill_stroke(ctx, c, 4 * s, LINE); _line(ctx, [(0, 20 * s), (0, -70 * s)], (0.9, 1, 0.8, 0.6), 3 * s)
        ctx.restore()
    _line(ctx, [(x, top), (x, top - 370 * s)], '#4a7a34', 12 * s)
    ellipse(ctx, x, top + 6 * s, 104 * s, 20 * s); fill_stroke(ctx, '#5a3a22', 3 * s, LINE)
    if laddoo > 0.01:
        joshi.laddoo(ctx, x + 56 * s, top - 14 * s, 1.5 * s * laddoo)
    poly(ctx, [(x - 116 * s, top + 4 * s), (x + 116 * s, top + 4 * s), (x + 84 * s, y), (x - 84 * s, y)]); fill_stroke(ctx, '#c4623a', 5 * s, LINE)


def leaf_kitchen(ctx, x, y, s=1.0, t=0.0, k=4.0):
    """One big leaf as a kitchen, (x, y) its middle. k shows, one by one: sunlight, water, air (carbon dioxide), food + oxygen."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.12)
    ctx.move_to(-330 * s, 20 * s); ctx.curve_to(-200 * s, -230 * s, 160 * s, -230 * s, 350 * s, -10 * s)
    ctx.curve_to(180 * s, 210 * s, -190 * s, 220 * s, -330 * s, 20 * s); ctx.close_path()
    ctx.set_source(lin_grad(0, -200 * s, 0, 200 * s, [(0, '#7ccb58'), (1, '#3c8f3f')])); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(6 * s); ctx.stroke()
    _line(ctx, [(-460 * s, 40 * s), (320 * s, -6 * s)], '#2f7435', 12 * s)
    for i in range(-3, 4):
        for sd in (-1, 1):
            _line(ctx, [(i * 74 * s, 4 * s), (i * 74 * s + 74 * s, sd * 118 * s)], (0.18, 0.45, 0.2, 0.7), 5 * s)
    ctx.restore()
    if k > 0.02:
        a = smooth(k)
        for i in range(3):
            _arrow(ctx, x + (90 + i * 80) * s, y - 400 * s, x + (10 + i * 80) * s, y - 200 * s, (1, 0.72, 0.1, a), 14 * s)
        _tag(ctx, 'SUNLIGHT', x + 190 * s, y - 430 * s, 46 * s, (1, 0.85, 0.3), a=a)
    if k > 1.02:
        a = smooth(k - 1)
        _arrow(ctx, x - 430 * s, y + 210 * s, x - 270 * s, y + 60 * s, (0.2, 0.5, 0.95, a), 16 * s)
        _tag(ctx, 'WATER', x - 330 * s, y + 262 * s, 46 * s, (0.6, 0.82, 1), a=a)
    if k > 2.02:
        a = smooth(k - 2)
        _arrow(ctx, x - 370 * s, y - 300 * s, x - 190 * s, y - 130 * s, (0.5, 0.5, 0.55, a), 16 * s)
        _tag(ctx, 'CARBON DIOXIDE', x - 235 * s, y - 330 * s, 42 * s, (0.9, 0.9, 0.95), a=a)
    if k > 3.02:
        a = smooth(k - 3)
        _tag(ctx, 'FOOD!', x + 10 * s, y + 4 * s, 72 * s, (1, 0.93, 0.5), a=a)
        _arrow(ctx, x + 220 * s, y + 90 * s, x + 330 * s, y + 230 * s, (0.95, 0.4, 0.4, a), 16 * s)
        _tag(ctx, 'OXYGEN', x + 250 * s, y + 280 * s, 46 * s, (1, 0.75, 0.72), a=a)


def ink_flower(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """A white flower standing in blue water: the colour climbs the stem (k) and paints the petals."""
    gy = y - 230 * s
    glass(ctx, x, y, s * 1.2, t, fill='#2f6fe0', level=0.7)
    fy = y - 560 * s
    _line(ctx, [(x, y - 30 * s), (x, fy)], '#5aa04a', 14 * s)
    e = lerp(y - 30 * s, fy, smooth(k / 0.6))
    _line(ctx, [(x, y - 30 * s), (x, e)], (0.18, 0.43, 0.88, 0.85), 7 * s)
    p = smooth((k - 0.55) / 0.45)
    for i in range(9):
        a = i * 0.698
        ellipse(ctx, x + math.cos(a) * 62 * s, fy + math.sin(a) * 62 * s, 42 * s, 42 * s)
        fill_stroke(ctx, mix('#ffffff', '#7fa8f2', p), 3 * s, LINE)
    ellipse(ctx, x, fy, 38 * s, 38 * s); fill_stroke(ctx, '#f2c12e', 3 * s, LINE)


# ================================================================ 19. light and shadow
def monster(ctx, x, y, s=1.0, t=0.0, a=0.8, flat=0.0):
    """A big shadow on the wall. Its shape is really Chipku standing near the torch."""
    ctx.push_group()   # one flat shadow: its parts must not show through each other
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    wag = math.sin(t * 2.4) * 0.12
    c = (0.06, 0.05, 0.1, 1)
    for sd in (-1, 1):
        for (ax, ay, bx, by) in ((70, -120, 210, -230), (80, 90, 220, 190)):
            wv = math.sin(t * 3 + sd) * 14
            _line(ctx, [(sd * ax, ay), (sd * bx, by - 60 + wv), (sd * (bx + 30), by - 130 + wv)], c, 44)
            for f in (-1, 0, 1):
                _line(ctx, [(sd * (bx + 30), by - 130 + wv), (sd * (bx + 30) + f * 38, by - 190 + wv)], c, 20)
    ellipse(ctx, 0, 0, 104, 200); setc(ctx, c); ctx.fill()
    ellipse(ctx, 0, -240, 150, 118); ctx.fill()
    for sd in (-1, 1):
        ellipse(ctx, sd * 98, -318, 56, 56); ctx.fill()
    ctx.move_to(-60, 160); ctx.curve_to(-30, 340, 120 + wag * 300, 360, 170 + wag * 400, 520); ctx.curve_to(90 + wag * 300, 400, 60, 300, 60, 160); ctx.fill()
    ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(a)


def hand_shadow(ctx, x, y, s=1.0, t=0.0, a=0.75):
    """A bird made by two hands, on the wall."""
    f = math.sin(t * 5) * 0.35
    c = (0.06, 0.05, 0.1, a)
    for sd in (-1, 1):
        ctx.save(); ctx.translate(x + sd * 24 * s, y); ctx.rotate(sd * f)
        ctx.move_to(0, 60 * s)
        ctx.curve_to(sd * 90 * s, -110 * s, sd * 210 * s, -150 * s, sd * 300 * s, -100 * s)
        for i in range(4):
            ctx.line_to(sd * (270 - i * 56) * s, (-24 + i * 20) * s); ctx.line_to(sd * (246 - i * 56) * s, (-62 + i * 24) * s)
        ctx.line_to(0, 60 * s); ctx.close_path(); setc(ctx, c); ctx.fill(); ctx.restore()
    ellipse(ctx, x, y + 10 * s, 34 * s, 70 * s); setc(ctx, c); ctx.fill()


def light_pool(ctx, x, y, s=1.0, t=0.0, k=1.0):
    """A torch's round patch of light on a dark wall."""
    fl = 1 + 0.02 * math.sin(t * 9)
    ctx.set_source(rad_grad(x, y, 60 * s, 430 * s * fl, [(0, (1, 0.95, 0.7, 0.92 * k)), (0.82, (1, 0.9, 0.6, 0.8 * k)), (1, (1, 0.9, 0.6, 0))]))
    ctx.arc(x, y, 430 * s * fl, 0, 6.29); ctx.fill()


def sun_sink(ctx, x, y, s=1.0, t=0.0, roof=520):
    """The Sun going down behind the terrace's skyline (roof: the y of the rooftops it hides behind)."""
    ctx.save(); ctx.rectangle(x - 400, y - 1200, 800, max(0, roof - y + 1200)); ctx.clip()
    extras.sun(ctx, x, y, s, t); ctx.restore()


def pipe_light(ctx, x, y, s=1.0, t=0.0, bent=0.0):
    """A torch shining into a pipe: straight, the light comes out; bent, it is stopped."""
    ax, bx = x - 210 * s, x + 170 * s
    dy = bent * 130 * s
    if bent < 0.5:
        poly(ctx, [(bx, y - 24 * s), (bx + 280 * s, y - 70 * s), (bx + 280 * s, y + 70 * s), (bx, y + 24 * s)]); setc(ctx, (1, 0.93, 0.45, 0.8)); ctx.fill()
    for w, c in ((66, LINE), (54, '#6fb3d8')):
        ctx.move_to(ax, y); ctx.curve_to(x - 40 * s, y, x, y, x + 20 * s, y + dy * 0.5); ctx.curve_to(x + 40 * s, y + dy, x + 60 * s, y + dy, bx, y + dy)
        setc(ctx, c); ctx.set_line_width(w * s); ctx.stroke()
    ctx.move_to(ax, y); ctx.line_to(lerp(bx, x - 6 * s, bent), y); setc(ctx, (1, 0.95, 0.5, 0.9)); ctx.set_line_width(20 * s); ctx.stroke()
    _round_rect(ctx, ax - 190 * s, y - 38 * s, 170 * s, 76 * s, 14 * s); fill_stroke(ctx, '#e2574c', 4 * s, LINE)
    poly(ctx, [(ax - 24 * s, y - 38 * s), (ax + 14 * s, y - 58 * s), (ax + 14 * s, y + 58 * s), (ax - 24 * s, y + 38 * s)]); fill_stroke(ctx, '#fff3b0', 4 * s, LINE)


def mirror_bounce(ctx, x, y, s=1.0, t=0.0, k=1.0, ang=0.0):
    """A mirror standing at the bottom, a ray coming in from the left and bouncing off to the right at the same slant."""
    ctx.rectangle(x - 200 * s, y - 14 * s, 400 * s, 34 * s); ctx.set_source(lin_grad(x - 200 * s, 0, x + 200 * s, 0, [(0, '#bcd6e8'), (0.5, '#f4fbff'), (1, '#9cc0d8')])); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5 * s); ctx.stroke()
    L = 460 * s
    a = 0.85 + ang
    p0 = (x - math.sin(a) * L, y - 16 * s - math.cos(a) * L); p1 = (x, y - 16 * s); p2 = (x + math.sin(a) * L, y - 16 * s - math.cos(a) * L)
    k1, k2 = min(1, k * 2), max(0, k * 2 - 1)
    _line(ctx, [p0, (lerp(p0[0], p1[0], k1), lerp(p0[1], p1[1], k1))], (1, 0.72, 0.05), 17 * s)
    if k2 > 0.02:
        _arrow(ctx, p1[0], p1[1], lerp(p1[0], p2[0], k2), lerp(p1[1], p2[1], k2), (1, 0.42, 0.1), 17 * s)
    ctx.set_dash([14 * s, 12 * s]); _line(ctx, [(x, y - 20 * s), (x, y - 330 * s)], (0.3, 0.35, 0.45, 0.8), 5 * s); ctx.set_dash([])


def ambulance(ctx, x, y, s=1.0, t=0.0, mirror=0.0):
    """The front of an ambulance with its name written backwards; mirror 1: how it looks in a mirror (reads right)."""
    _round_rect(ctx, x - 230 * s, y - 400 * s, 460 * s, 350 * s, 40 * s); fill_stroke(ctx, '#fdfdfb', 5 * s, LINE)
    _round_rect(ctx, x - 185 * s, y - 365 * s, 370 * s, 130 * s, 22 * s); fill_stroke(ctx, '#8fc0dc', 4 * s, LINE)
    fl = 0.5 + 0.5 * math.sin(t * 9)
    for sd in (-1, 1):
        ctx.rectangle(x + (sd * 60 - 50) * s, y - 436 * s, 100 * s, 36 * s); fill_stroke(ctx, mix('#5a1a1a', '#ff3a2a', fl if sd < 0 else 1 - fl), 4 * s, LINE)
        ellipse(ctx, x + sd * 170 * s, y - 92 * s, 32 * s, 26 * s); fill_stroke(ctx, '#ffe58a', 4 * s, LINE)
        ctx.rectangle(x + (sd * 165 - 38) * s, y - 50 * s, 76 * s, 50 * s); fill_stroke(ctx, '#26262a', 4 * s, LINE)
    ctx.save(); ctx.translate(x, y - 180 * s)
    if mirror < 0.5:
        ctx.scale(-1, 1)
    _stext(ctx, 'AMBULANCE', 0, 0, 62 * s, (0.8, 0.12, 0.1), 1.0); ctx.restore()


# ================================================================ 20. Earth, Moon and Sun
def globe(ctx, x, y, s=1.0, t=0.0, spin=None, lit=1.0, tilt=0.41, axis=1.0, pin=True):
    """The Earth, radius 150. Sunlight comes from the left. spin in turns; a red pin marks Gulmohar Society."""
    R = 150 * s
    u = (t * 0.08 if spin is None else spin) % 1
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt)
    if axis > 0.01:
        _line(ctx, [(0, -R * 1.35), (0, R * 1.35)], (0.95, 0.9, 0.8, axis), 7 * s)
    ctx.new_path(); ctx.arc(0, 0, R, 0, 6.2832); ctx.set_source(rad_grad(-R * 0.3, -R * 0.3, R * 0.1, R * 1.3, [(0, '#5ab4ee'), (1, '#1f5fae')])); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.arc(0, 0, R, 0, 6.2832); ctx.clip()
    lands = ((0.0, -0.25, 0.42, 0.36), (0.06, 0.12, 0.17, 0.3), (0.3, 0.3, 0.3, 0.26), (0.52, -0.3, 0.36, 0.3), (0.58, 0.32, 0.22, 0.36), (0.8, -0.1, 0.3, 0.4))
    for (lon, la, rw, rh) in lands:
        a = ((lon + u) % 1) * 2 * math.pi
        c = math.cos(a)
        if c > -0.25:
            ellipse(ctx, math.sin(a) * R * math.cos(la), la * R * 1.2, max(2, R * rw * max(0.12, c)), R * rh); setc(ctx, '#58a84c'); ctx.fill()
    ctx.restore()
    a = ((0.03 + u) % 1) * 2 * math.pi
    show = pin and math.cos(a) > 0.02
    pxy = (math.sin(a) * R * 0.95, -0.12 * R)
    ctx.restore()
    if lit > 0.01:   # the night half
        ctx.new_path(); ctx.arc(x, y, R, -math.pi / 2, math.pi / 2); ctx.curve_to(x - R * 0.12, y + R * 0.5, x - R * 0.12, y - R * 0.5, x, y - R); ctx.close_path()
        setc(ctx, (0.02, 0.03, 0.12, 0.72 * lit)); ctx.fill()
    ctx.new_path(); ctx.arc(x, y, R, 0, 6.2832); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
    if show:
        px, py = x + pxy[0] * math.cos(tilt) - pxy[1] * math.sin(tilt), y + pxy[0] * math.sin(tilt) + pxy[1] * math.cos(tilt)
        _line(ctx, [(px, py), (px, py - 34 * s)], '#ffffff', 5 * s)
        ellipse(ctx, px, py - 40 * s, 15 * s, 15 * s); fill_stroke(ctx, '#ff4a3a', 3 * s, LINE)


def orbit(ctx, x, y, s=1.0, t=0.0, k=0.0, labels=1.0):
    """The Sun with the tilted Earth going round it, k in turns (one turn = one year)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.62); ctx.new_path(); ctx.arc(0, 0, 330 * s, 0, 6.2832); ctx.restore()
    setc(ctx, (1, 1, 1, 0.4)); ctx.set_line_width(5 * s); ctx.set_dash([18 * s, 16 * s]); ctx.stroke(); ctx.set_dash([])
    a = k * 2 * math.pi + math.pi
    ex, ey = x + math.cos(a) * 330 * s, y + math.sin(a) * 205 * s
    if math.sin(a) < 0:
        globe(ctx, ex, ey, s * 0.42, t, lit=0, pin=False)
    sun(ctx, x, y, s * 1.35, t)
    if math.sin(a) >= 0:
        globe(ctx, ex, ey, s * 0.42, t, lit=0, pin=False)


def eclipse(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """The Sun (radius 170) with the Moon sliding across it; k 0.5 = fully covered, with a glowing ring."""
    c = max(0.0, 1 - abs(k - 0.5) * 9)
    ctx.set_source(rad_grad(x, y, 120 * s, 420 * s, [(0, (1, 0.95, 0.75, 0.9)), (0.4, (1, 0.9, 0.6, 0.35)), (1, (1, 0.9, 0.6, 0))])); ctx.arc(x, y, 420 * s, 0, 6.29); ctx.fill()
    ellipse(ctx, x, y, 170 * s, 170 * s); setc(ctx, mix('#ffd23a', '#fff3c8', c)); ctx.fill()
    mx = x + lerp(400, -400, k) * s
    ctx.save(); ctx.new_path(); ctx.arc(x, y, 172 * s, 0, 6.29); ctx.clip()
    ellipse(ctx, mx, y, 172 * s, 172 * s); setc(ctx, '#0b0d1c'); ctx.fill(); ctx.restore()


def sun_moon_earth(ctx, x, y, s=1.0, t=0.0, k=1.0):
    """Sun, Moon and Earth in one line, with the Moon's small shadow falling on the Earth."""
    ex = x + 330 * s
    mx = x + 60 * s
    my = lerp(y - 210 * s, y, smooth(k))
    if k > 0.8:
        poly(ctx, [(mx, my - 46 * s), (ex - 60 * s, y - 14 * s), (ex - 60 * s, y + 14 * s), (mx, my + 46 * s)]); setc(ctx, (0.02, 0.02, 0.08, 0.75 * smooth((k - 0.8) / 0.2))); ctx.fill()
    sun(ctx, x - 300 * s, y, s * 1.7, t)
    globe(ctx, ex, y, s * 0.72, t, spin=0.97, axis=0)
    if k > 0.8:
        ellipse(ctx, ex - 74 * s, y, 13 * s, 21 * s); setc(ctx, (0, 0, 0.05, 0.85)); ctx.fill()
    ellipse(ctx, mx, my, 46 * s, 46 * s); fill_stroke(ctx, '#c9ccd6', 4 * s, LINE)
    for lab, lx in (('SUN', x - 300 * s), ('MOON', mx), ('EARTH', ex)):
        _tag(ctx, lab, lx, y + 190 * s, 44 * s)


PROPS.update(kurta=kurta, haldi_strips=haldi_strips, ant=ant, circuit=circuit, hammer=hammer, hit_test=hit_test, ring_item=ring_item,
             nails=nails, roti_change=roti_change, torn_paper=torn_paper, balloon_bottle=balloon_bottle, spoon_cup=spoon_cup,
             pot_flow=pot_flow, ice_race=ice_race, pendulum=pendulum, drip_clock=drip_clock, race_track=race_track,
             body_map=body_map, lungs=lungs, pot_plant=pot_plant, leaf_kitchen=leaf_kitchen, ink_flower=ink_flower,
             monster=monster, hand_shadow=hand_shadow, sun_sink=sun_sink, light_pool=light_pool, pipe_light=pipe_light, mirror_bounce=mirror_bounce, ambulance=ambulance,
             globe=globe, orbit=orbit, eclipse=eclipse, sun_moon_earth=sun_moon_earth)


# ================================================================ Why Diary doodles: a small picture and a few words
def _doodle(draw, words):
    def f(ctx, a):
        ctx.push_group()
        draw(ctx)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(min(1.0, a))
        _stext(ctx, words, 40, 455, 46, (0.85, 0.3, 0.26), a, font='Kalam')
    return f


extras.DOODLES.update(
    haldi=_doodle(lambda c: kurta(c, 40, 400, 0.6, red=1.0), 'yellow... then RED?'),
    circuit=_doodle(lambda c: circuit(c, 40, 270, 0.5, on=0, closed=0, flow=0), 'who switched him off?'),
    tawa=_doodle(lambda c: (ring_item(c, -100, 400, 0.72, 0.2, 'steel', 1), ring_item(c, 190, 400, 0.72, 0.2, 'wood')), 'ting!  ...thud?'),
    roti=_doodle(lambda c: roti_change(c, 40, 390, 0.75, 1.0, burn=1.0), 'can we go back?'),
    spoon=_doodle(lambda c: spoon_cup(c, 40, 395, 0.5, 1.0, heat=1.0), 'ouch!'),
    minute=_doodle(lambda c: pendulum(c, 40, 130, 0.72, 0.5), 'tick... tock...'),
    tummy=_doodle(lambda c: (c.new_path(), joshi.laddoo(c, 40, 290, 3.0)), 'where did you go?'),
    plant=_doodle(lambda c: pot_plant(c, 40, 405, 0.55, laddoo=1.0), 'lunch?'),
    shadow=_doodle(lambda c: monster(c, 40, 280, 0.33, a=0.6), 'who is that?!'),
    globe=_doodle(lambda c: globe(c, 40, 290, 0.75, spin=0.0), 'who turns off the Sun?'),
)
