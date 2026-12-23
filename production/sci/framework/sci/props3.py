"""Things on the counter and pictures for the Advanced stories (episodes 21-30), Class 8 Curiosity, and their Why Diary
doodles. (x, y) is the bottom middle of a thing that stands on the counter, and the middle of a picture on the X-ray
board. Rules as in props2.py: outline LINE, light from the left, everything readable at phone size."""
import math, random
from .art import setc, ellipse, fill_stroke, rad_grad, lin_grad, poly
from .sets import smooth, lerp, PROPS
from . import extras, joshi
from .people import LINE
from .extras import _round_rect
from .props2 import _line, _arrow, _tag, _stext, _doodle, globe

FACE = (0.75, 0.5, 0.33)


# ================================================================ 21. microbes and dahi
def dahi(ctx, x, y, s=1.0, t=0.0, k=0.0, spoon=1.0):
    """A clay pot of milk (k=0) that sets into dahi (k=1): the spoon falls over in milk and stands up in dahi."""
    a = lerp(1.05, 0.12, smooth(k))
    if spoon > 0.01:
        cx, cy = x + 20 * s, y - 175 * s
        _line(ctx, [(cx, cy), (cx + math.sin(a) * 240 * s, cy - math.cos(a) * 240 * s)], LINE, 24 * s)
        _line(ctx, [(cx, cy), (cx + math.sin(a) * 240 * s, cy - math.cos(a) * 240 * s)], '#cfd6dd', 15 * s)
    ctx.new_path(); ctx.move_to(x - 170 * s, y - 190 * s)
    ctx.curve_to(x - 250 * s, y - 60 * s, x - 140 * s, y, x, y); ctx.curve_to(x + 140 * s, y, x + 250 * s, y - 60 * s, x + 170 * s, y - 190 * s); ctx.close_path()
    fill_stroke(ctx, '#c96f45', 5 * s, LINE)
    ellipse(ctx, x, y - 190 * s, 185 * s, 42 * s); fill_stroke(ctx, '#a9552f', 5 * s, LINE)
    ellipse(ctx, x, y - 186 * s, 160 * s, 32 * s); setc(ctx, '#fffdf4'); ctx.fill()
    if k > 0.5:   # thick wrinkles on top
        for i in range(3):
            _line(ctx, [(x - (90 - 40 * i) * s, y - (196 - 9 * i) * s), (x - (20 - 40 * i) * s, y - (192 - 9 * i) * s)], (0.8, 0.76, 0.66, 0.9), 5 * s)


def microscope(ctx, x, y, s=1.0, t=0.0, k=0.3, kind='rod', smile=1.0):
    """The round view down a microscope, radius 330, k 0..1 how crowded. kind: 'rod' (dahi's bacteria), 'yeast', 'germ'."""
    R = 330 * s
    ctx.new_path(); ctx.arc(x, y, R, 0, 6.2832); ctx.set_source(rad_grad(x, y, 20, R, [(0, '#fdfbe8'), (1, '#e6dfb4')])); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.arc(x, y, R - 6 * s, 0, 6.2832); ctx.clip()
    rng = random.Random(4)
    spots = []
    while len(spots) < 26:   # spread out, never on top of each other
        a, r = rng.random() * 6.28, math.sqrt(rng.random()) * R * 0.86
        p = (math.cos(a) * r, math.sin(a) * r)
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > 92 * s for q in spots) or rng.random() < 0.002:
            spots.append(p)
    col = {'rod': '#7cc6a4', 'yeast': '#e8b25c', 'germ': '#d56a78'}[kind]
    n = 3 + (len(spots) - 3) * max(0, min(1, k))
    for i, (px, py) in enumerate(spots):
        g = max(0.0, min(1.0, n - i))
        if g <= 0.02:
            continue
        ctx.save(); ctx.translate(x + px + 8 * s * math.sin(t * 2 + i), y + py + 7 * s * math.cos(t * 1.7 + i * 2)); ctx.scale(g, g)
        ctx.rotate(0.35 * math.sin(i * 2.4 + t))
        if kind == 'rod':
            _round_rect(ctx, -44 * s, -21 * s, 88 * s, 42 * s, 21 * s)
        elif kind == 'yeast':
            ellipse(ctx, 0, 0, 36 * s, 31 * s)
        else:
            for j in range(9):
                b = j * 0.698
                _line(ctx, [(math.cos(b) * 26 * s, math.sin(b) * 26 * s), (math.cos(b) * 42 * s, math.sin(b) * 42 * s)], LINE, 7 * s)
            ellipse(ctx, 0, 0, 32 * s, 32 * s)
        fill_stroke(ctx, col, 4 * s, LINE)
        for sd in (-1, 1):
            ellipse(ctx, sd * 11 * s, -4 * s, 4.5 * s, 5.5 * s); setc(ctx, LINE); ctx.fill()
        ctx.new_path(); ctx.arc(0, 4 * s if smile else 14 * s, 7 * s, *((0.2, 2.94) if smile else (3.4, 6.0))); setc(ctx, LINE); ctx.set_line_width(3 * s); ctx.stroke()
        ctx.restore()
    ctx.restore()
    ctx.new_path(); ctx.arc(x, y, R, 0, 6.2832); setc(ctx, '#20242c'); ctx.set_line_width(26 * s); ctx.stroke()


def dough_bowl(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """Bhatura dough in a steel bowl; k 0..1 it puffs up over the rim."""
    h = lerp(40, 190, smooth(k)) * s
    ctx.new_path(); ctx.move_to(x - 160 * s, y - 150 * s); ctx.curve_to(x - 150 * s, y - 150 * s - h * 1.3, x + 150 * s, y - 150 * s - h * 1.3, x + 160 * s, y - 150 * s); ctx.close_path()
    fill_stroke(ctx, '#f6e6c4', 5 * s, LINE)
    if k > 0.3:
        for i in range(5):
            ellipse(ctx, x + (-90 + 45 * i) * s, y - 165 * s - h * (0.25 + 0.3 * (i % 2)), 13 * s * k, 10 * s * k); setc(ctx, (0.86, 0.76, 0.55)); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 190 * s, y - 160 * s); ctx.curve_to(x - 170 * s, y, x - 80 * s, y, x, y); ctx.curve_to(x + 80 * s, y, x + 170 * s, y, x + 190 * s, y - 160 * s); ctx.close_path()
    ctx.set_source(lin_grad(x - 190 * s, 0, x + 190 * s, 0, [(0, '#f2f5f8'), (0.5, '#c2cad3'), (1, '#8f99a5')])); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5 * s); ctx.stroke()


# ================================================================ 22. vaccines
def syringe(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """A friendly doctor's syringe lying on the board, (x, y) its middle; k 0..1 the plunger goes in."""
    _line(ctx, [(x + 150 * s, y), (x + 300 * s, y)], '#dfe6ec', 7 * s)
    _line(ctx, [(x - (330 - 120 * k) * s, y), (x - 100 * s, y)], LINE, 26 * s); _line(ctx, [(x - (330 - 120 * k) * s, y), (x - 100 * s, y)], '#e8edf2', 17 * s)
    _line(ctx, [(x - (330 - 120 * k) * s, y - 50 * s), (x - (330 - 120 * k) * s, y + 50 * s)], LINE, 24 * s)
    _round_rect(ctx, x - 170 * s, y - 52 * s, 320 * s, 104 * s, 18 * s); fill_stroke(ctx, (0.92, 0.97, 1.0), 5 * s, LINE)
    w = lerp(290, 150, k)
    _round_rect(ctx, x + (140 - w) * s, y - 40 * s, w * s, 80 * s, 12 * s); setc(ctx, '#7fd0c8'); ctx.fill()
    for i in range(6):
        _line(ctx, [(x + (-120 + 44 * i) * s, y - 50 * s), (x + (-120 + 44 * i) * s, y - 24 * s)], LINE, 4 * s)


def _guard(ctx, x, y, s, t, badge=0.0, look=1):
    """One of the body's guards (a white blood cell) with a helmet. badge 0..1: it has seen this germ's picture."""
    y += 6 * s * math.sin(t * 3 + x)
    ellipse(ctx, x, y, 62 * s, 58 * s); fill_stroke(ctx, '#ffffff', 5 * s, LINE)
    ctx.new_path(); ctx.arc(x, y - 14 * s, 60 * s, math.pi, 0); ctx.close_path(); fill_stroke(ctx, '#4c8fe0', 5 * s, LINE)
    for sd in (-1, 1):
        ellipse(ctx, x + (sd * 20 + 6 * look) * s, y + 6 * s, 7 * s, 9 * s); setc(ctx, LINE); ctx.fill()
    ctx.new_path(); ctx.arc(x + 4 * look * s, y + 22 * s, 13 * s, 0.2, 2.94); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
    if badge > 0.01:
        ellipse(ctx, x + 46 * s, y + 42 * s, 26 * s * badge, 26 * s * badge); fill_stroke(ctx, '#ffd84a', 4 * s, LINE)
        ellipse(ctx, x + 46 * s, y + 42 * s, 11 * s * badge, 11 * s * badge); setc(ctx, '#d56a78'); ctx.fill()


def _germ(ctx, x, y, s, t, weak=0.0):
    x += 7 * s * math.sin(t * 4 + y)
    col = '#d56a78' if weak < 0.5 else '#b9a5a8'
    for j in range(10):
        b = j * 0.6283 + t * 0.3
        _line(ctx, [(x + math.cos(b) * 40 * s, y + math.sin(b) * 40 * s), (x + math.cos(b) * 66 * s, y + math.sin(b) * 66 * s)], LINE, 9 * s)
    ellipse(ctx, x, y, 48 * s, 48 * s); fill_stroke(ctx, col, 5 * s, LINE)
    for sd in (-1, 1):
        if weak < 0.5:
            _line(ctx, [(x + sd * 26 * s, y - 22 * s), (x + sd * 8 * s, y - 12 * s)], LINE, 6 * s)
        ellipse(ctx, x + sd * 16 * s, y - 2 * s, 6 * s, 8 * s); setc(ctx, LINE); ctx.fill()
    ctx.new_path(); ctx.arc(x, y + 26 * s, 12 * s, 3.4, 6.0); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()


def guards(ctx, x, y, s=1.0, t=0.0, k=0.0, badge=0.0, weak=0.0, germs=3):
    """The guards on the left, the germs on the right. k 0..1: the guards rush in and the germs are chased off."""
    dx = lerp(0, 300, smooth(k))
    for i in range(germs):
        a = 1 - smooth(k * 1.4 - 0.4)
        if a > 0.02:
            _germ(ctx, x + (230 + 70 * (i % 2)) * s + dx * 0.5 * s, y + (-190 + 190 * i) * s, s * a, t, weak)
    for i in range(4):
        _guard(ctx, x - (260 - 130 * (i % 2)) * s + dx * s, y + (-240 + 160 * i) * s, s, t, badge)


# ================================================================ 23. electromagnet and heating
def nail_magnet(ctx, x, y, s=1.0, t=0.0, on=0.0, clips=5):
    """An iron nail wrapped in wire, joined to a cell, held over paper clips. on 0..1: current flows, the clips jump up."""
    ny = y - 330 * s
    for i in range(clips):
        px = x + (lerp(-190, -150, smooth(on)) + lerp(78, 34, smooth(on)) * i) * s
        g = smooth(on * 1.6 - 0.12 * i)
        py = lerp(y - 26 * s, ny + (66 + 30 * (i % 2)) * s, g)
        PROPS['clip'](ctx, px, py, 1.25 * s, t, ang=lerp(0.5 * (i % 3 - 1), 1.45 + 0.1 * (i - 2), g))
    _line(ctx, [(x - 190 * s, ny), (x + 190 * s, ny)], LINE, 40 * s); _line(ctx, [(x - 190 * s, ny), (x + 190 * s, ny)], '#9aa3ad', 30 * s)
    _line(ctx, [(x + 205 * s, ny - 38 * s), (x + 205 * s, ny + 38 * s)], LINE, 26 * s)
    for i in range(9):   # the coil
        cx = x + (-70 + 26 * i) * s
        _line(ctx, [(cx, ny - 30 * s), (cx + 12 * s, ny + 30 * s)], LINE, 17 * s); _line(ctx, [(cx, ny - 30 * s), (cx + 12 * s, ny + 30 * s)], '#e0813a', 11 * s)
    bx, by = x + 60 * s, ny - 185 * s   # the cell above, two wires down to the coil
    col = '#ffcf4a' if on > 0.5 else '#e0813a'
    _line(ctx, [(x - 70 * s, ny - 30 * s), (x - 130 * s, by + 40 * s), (bx - 130 * s, by)], col, 9 * s)
    if on > 0.5:
        _line(ctx, [(x + 138 * s, ny - 30 * s), (x + 250 * s, by + 60 * s), (bx + 142 * s, by)], col, 9 * s)
    else:         # one end off
        _line(ctx, [(x + 138 * s, ny - 30 * s), (x + 270 * s, by + 120 * s)], col, 9 * s)
    _round_rect(ctx, bx - 120 * s, by - 44 * s, 240 * s, 88 * s, 14 * s); fill_stroke(ctx, '#3f7f5a', 5 * s, LINE)
    _round_rect(ctx, bx + 60 * s, by - 44 * s, 60 * s, 88 * s, 10 * s); fill_stroke(ctx, '#e0b13a', 5 * s, LINE)
    _round_rect(ctx, bx + 120 * s, by - 18 * s, 18 * s, 36 * s, 4 * s); fill_stroke(ctx, '#d8dde2', 4 * s, LINE)
    _stext(ctx, 'CELL', bx - 40 * s, by, 40 * s, (1, 1, 1), 1.0, font='Kalam')


def bare_nail(ctx, x, y, s=1.0, t=0.0, glow=0.0):
    """One plain iron nail lying down, (x, y) its middle; glow: a hint that something sleeps in it."""
    if glow > 0.01:
        ctx.set_source(rad_grad(x, y, 20 * s, 330 * s, [(0, (1, 0.85, 0.4, 0.55 * glow)), (1, (1, 0.85, 0.4, 0))])); ctx.new_path(); ctx.arc(x, y, 330 * s, 0, 6.29); ctx.fill()
    _line(ctx, [(x - 220 * s, y), (x - 170 * s, y)], LINE, 26 * s)
    _line(ctx, [(x - 175 * s, y), (x + 190 * s, y)], LINE, 44 * s); _line(ctx, [(x - 175 * s, y), (x + 190 * s, y)], '#9aa3ad', 32 * s)
    _line(ctx, [(x - 160 * s, y - 7 * s), (x + 180 * s, y - 7 * s)], (1, 1, 1, 0.5), 6 * s)
    _line(ctx, [(x + 205 * s, y - 42 * s), (x + 205 * s, y + 42 * s)], LINE, 28 * s)


def compass_wire(ctx, x, y, s=1.0, t=0.0, on=0.0):
    """A compass under a wire: when current flows (on) its needle swings away."""
    ellipse(ctx, x, y, 170 * s, 170 * s); fill_stroke(ctx, '#f4efe0', 12 * s, '#8a6a3a')
    for a, w in ((0, 'N'), (1, 'E'), (2, 'S'), (3, 'W')):
        b = a * math.pi / 2 - math.pi / 2
        _stext(ctx, w, x + math.cos(b) * 135 * s, y + math.sin(b) * 135 * s, 40 * s, (0.2, 0.2, 0.25), 1.0, font='Kalam')
    a = 1.15 * smooth(on) + 0.05 * math.sin(t * 5) * (1 + on)
    for sd, col in ((1, '#e2483a'), (-1, '#4a5a70')):
        tip = (x + math.sin(a) * 100 * s * sd, y - math.cos(a) * 100 * s * sd)
        poly(ctx, [tip, (x + math.cos(a) * 18 * s, y + math.sin(a) * 18 * s), (x - math.cos(a) * 18 * s, y - math.sin(a) * 18 * s)]); fill_stroke(ctx, col, 4 * s, LINE)
    _line(ctx, [(x, y - 330 * s), (x, y - 180 * s)], '#e0813a', 13 * s); _line(ctx, [(x, y + 180 * s), (x, y + 330 * s)], '#e0813a', 13 * s)
    _line(ctx, [(x, y - 180 * s), (x, y + 180 * s)], (0.88, 0.5, 0.23, 0.55), 13 * s)
    if on > 0.05:
        for i in range(6):
            yy = y - 330 * s + ((t * 260 + i * 110) % 660) * s
            ellipse(ctx, x, yy, 11 * s, 11 * s); setc(ctx, (1, 0.92, 0.4, on)); ctx.fill()


# ================================================================ 24. forces and friction
def friction_zoom(ctx, x, y, s=1.0, t=0.0, slide=0.0, soap=0.0):
    """Two surfaces, very close up: bumps catch on bumps. soap 0..1 fills the gap, and the top one glides."""
    def edge(x0, base, up, ph):
        pts = []
        for i in range(0, 41):
            u = i / 40
            pts.append((x0 + u * 800 * s, base + up * (22 * math.sin(i * 1.3 + ph) + 14 * math.sin(i * 2.9 + ph)) * s))
        return pts
    gap = lerp(20, 74, soap) * s
    top = edge(x - 400 * s + slide * 60 * s, y - gap, 1, 0.3 + slide * 3)
    poly(ctx, top + [(x + 400 * s, y - 300 * s), (x - 400 * s, y - 300 * s)]); fill_stroke(ctx, '#d96b4a', 5 * s, LINE)
    if soap > 0.02:
        ctx.rectangle(x - 400 * s, y - gap, 800 * s, gap * 1.5); setc(ctx, (0.75, 0.92, 1.0, 0.75 * soap)); ctx.fill()
        for i in range(9):
            ellipse(ctx, x + (-360 + 90 * i + 40 * math.sin(t + i)) * s, y - gap * 0.35, 16 * s, 16 * s); setc(ctx, (1, 1, 1, 0.7 * soap)); ctx.fill()
    bot = edge(x - 400 * s, y + gap * 0.5, 1, 2.2)
    poly(ctx, bot + [(x + 400 * s, y + 300 * s), (x - 400 * s, y + 300 * s)]); fill_stroke(ctx, '#8fa3b5', 5 * s, LINE)
    _tag(ctx, 'SOCK', x, y - 200 * s, 52 * s); _tag(ctx, 'FLOOR', x, y + 200 * s, 52 * s)


def toy_car(ctx, x, y, s=1.0, t=0.0, floor='tile', k=0.0):
    """A little ramp and a toy car; k 0..1 it rolls away. floor: 'tile' (goes far) or 'towel' (stops soon)."""
    far = 560 if floor == 'tile' else 230
    poly(ctx, [(x - 400 * s, y), (x - 400 * s, y - 190 * s), (x - 170 * s, y)]); fill_stroke(ctx, '#d9a45c', 5 * s, LINE)
    if floor == 'towel':
        _round_rect(ctx, x - 170 * s, y - 14 * s, 570 * s, 20 * s, 8 * s); fill_stroke(ctx, '#7fb7d8', 4 * s, LINE)
        for i in range(28):
            _line(ctx, [(x + (-160 + 20 * i) * s, y - 14 * s), (x + (-156 + 20 * i) * s, y - 26 * s)], '#a9d4ec', 5 * s)
    u = max(0, min(1, k))
    if u < 0.3:
        v = (u / 0.3) ** 2; cx, cy, a = lerp(x - 370 * s, x - 170 * s, v), lerp(y - 205 * s, y - 34 * s, v), 0.69
    else:
        v = 1 - (1 - (u - 0.3) / 0.7) ** 2; cx, cy, a = x + (-170 + far * v) * s, y - (34 if floor == 'tile' else 44) * s, 0.0
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(a)
    _round_rect(ctx, -52 * s, -44 * s, 104 * s, 44 * s, 14 * s); fill_stroke(ctx, '#e2483a', 5 * s, LINE)
    _round_rect(ctx, -28 * s, -76 * s, 56 * s, 38 * s, 12 * s); fill_stroke(ctx, '#bfe3f5', 5 * s, LINE)
    for sd in (-30, 30):
        ellipse(ctx, sd * s, 6 * s, 18 * s, 18 * s); fill_stroke(ctx, '#33363f', 4 * s, LINE)
    ctx.restore()


# ================================================================ 25. air pressure and wind
def umbrella(ctx, x, y, s=1.0, t=0.0, flip=0.0, wind=0.0):
    """A red umbrella, (x, y) the end of its handle. flip 0..1: the wind turns it inside out."""
    sh = 10 * s * math.sin(t * 14) * wind
    tx, ty = x + sh, y - 430 * s
    _line(ctx, [(x, y), (tx, ty)], LINE, 16 * s); _line(ctx, [(x, y), (tx, ty)], '#8a5a34', 9 * s)
    ctx.new_path(); ctx.arc(x - 28 * s, y, 28 * s, 0, math.pi); setc(ctx, LINE); ctx.set_line_width(16 * s); ctx.stroke()
    e = lerp(130, -150, smooth(flip)) * s     # how far the rim hangs below the tip
    pts = [(tx + (-250 + 125 * i) * s, ty + e + (0 if i % 2 == 0 else 0)) for i in range(5)]
    ctx.new_path(); ctx.move_to(*pts[0]); ctx.curve_to(tx - 225 * s, ty + e * 0.2, tx - 110 * s, ty, tx, ty); ctx.curve_to(tx + 110 * s, ty, tx + 225 * s, ty + e * 0.2, *pts[4])
    for i in range(3, -1, -1):
        mx = (pts[i][0] + pts[i + 1][0]) / 2
        ctx.curve_to(mx + 30 * s, ty + e * 0.72, mx - 30 * s, ty + e * 0.72, *pts[i])
    ctx.close_path(); fill_stroke(ctx, '#e2483a', 6 * s, LINE)
    for i in (1, 2, 3):
        _line(ctx, [(tx, ty), pts[i]], (0.5, 0.1, 0.1, 0.6), 5 * s)


def wind(ctx, x, y, s=1.0, t=0.0, k=1.0, n=5):
    """Curly wind lines blowing to the right across the picture."""
    for i in range(n):
        yy = y + (-300 + 600 * i / max(1, n - 1)) * s
        xx = x - 600 * s + ((t * 520 + i * 370) % 1200) * s
        ctx.new_path(); ctx.move_to(xx - 230 * s, yy); ctx.curve_to(xx - 100 * s, yy - 26 * s, xx - 40 * s, yy + 26 * s, xx + 60 * s, yy)
        ctx.curve_to(xx + 130 * s, yy - 26 * s, xx + 120 * s, yy - 80 * s, xx + 72 * s, yy - 60 * s)
        ctx.set_line_cap(1); setc(ctx, (1, 1, 1, 0.75 * k)); ctx.set_line_width(9 * s); ctx.stroke()


def paper_blow(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """Two paper strips hanging side by side. k 0..1: blow between them, and they swing TOGETHER."""
    _line(ctx, [(x - 260 * s, y - 520 * s), (x + 260 * s, y - 520 * s)], LINE, 26 * s); _line(ctx, [(x - 260 * s, y - 520 * s), (x + 260 * s, y - 520 * s)], '#a87444', 17 * s)
    for sd in (-1, 1):
        x0 = x + sd * 110 * s; dx = -sd * (92 * smooth(k) + 5 * math.sin(t * 11) * k) * s
        ctx.new_path(); ctx.move_to(x0 - 9 * s, y - 520 * s); ctx.curve_to(x0 - 9 * s, y - 350 * s, x0 + dx - 9 * s, y - 220 * s, x0 + dx - 9 * s, y - 90 * s)
        ctx.line_to(x0 + dx + 9 * s, y - 90 * s); ctx.curve_to(x0 + dx + 9 * s, y - 220 * s, x0 + 9 * s, y - 350 * s, x0 + 9 * s, y - 520 * s); ctx.close_path()
        fill_stroke(ctx, '#fdf6e0', 5 * s, LINE)
    if k > 0.05:
        for i in range(3):
            yy = y - 480 * s + ((t * 300 + i * 130) % 390) * s
            _line(ctx, [(x, yy), (x, yy + 60 * s)], (0.45, 0.75, 0.95, 0.9 * k), 9 * s)
        for sd in (-1, 1):
            _arrow(ctx, x + sd * 300 * s, y - 230 * s, x + sd * 180 * s, y - 230 * s, '#e2633a', 14 * s)


def cyclone(ctx, x, y, s=1.0, t=0.0, k=1.0):
    """A cyclone from above: spiral arms around a calm eye."""
    for arm in range(5):
        for i in range(46):
            r = (52 + i * 7.2) * s * lerp(0.5, 1.0, k); a = arm * 1.2566 - t * 0.9 + i * 0.105
            ellipse(ctx, x + math.cos(a) * r, y + math.sin(a) * r, (18 + i * 0.75) * s, (18 + i * 0.75) * s)
            setc(ctx, (0.93, 0.96, 1.0, 0.5 * (1 - i / 60))); ctx.fill()
    ellipse(ctx, x, y, 44 * s, 44 * s); setc(ctx, '#1f5fae'); ctx.fill()


# ================================================================ 26. particles
def particles(ctx, x, y, s=1.0, t=0.0, state='solid', heat=0.0):
    """A box of tiny particles, 560 wide: 'solid' stands in rows and shivers, 'liquid' slides, 'gas' flies about."""
    w, h = 560 * s, 480 * s
    _round_rect(ctx, x - w / 2, y - h / 2, w, h, 26 * s); setc(ctx, (1, 1, 1, 0.08)); ctx.fill_preserve(); setc(ctx, (0.8, 0.95, 1.0, 0.9)); ctx.set_line_width(7 * s); ctx.stroke()
    n = 12 if state == 'gas' else 30
    col = {'solid': '#8fd0f0', 'liquid': '#5aa9ee', 'gas': '#ffd27a'}[state]
    for i in range(n):
        if state == 'solid':
            j = 3 + 9 * heat
            px = (-200 + 80 * (i % 6)) * s + j * s * math.sin(t * 17 + i * 1.9); py = h / 2 - (46 + 80 * (i // 6)) * s + j * s * math.cos(t * 15 + i * 2.3)
        elif state == 'liquid':
            u = i % 10; row = i // 10
            px = (-225 + 50 * u) * s + 20 * s * math.sin(t * 1.8 + i * 1.7); py = h / 2 - (44 + 66 * row) * s + 13 * s * math.sin(t * 2.3 + i)
        else:
            tri = lambda v: 2 * abs((v % 2) - 1) - 1
            px = tri(t * (0.5 + 0.07 * (i % 5)) + i * 0.37) * (w / 2 - 44 * s); py = tri(t * (0.42 + 0.09 * (i % 4)) + i * 0.61) * (h / 2 - 44 * s)
        ellipse(ctx, x + px, y + py, 32 * s, 32 * s); fill_stroke(ctx, col, 4 * s, LINE)
        for sd in (-1, 1):
            ellipse(ctx, x + px + sd * 10 * s, y + py - 3 * s, 4 * s, 5 * s); setc(ctx, LINE); ctx.fill()


def smell_trail(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """Tiny smell particles leaving a hot plate at (x, y) and spreading all over the picture. k 0..1 how far."""
    rng = random.Random(9)
    for i in range(46):
        a, d = rng.uniform(-3.0, -0.15), rng.uniform(0.25, 1.0)
        r = d * 900 * s * k
        px, py = x + math.cos(a) * r + 22 * s * math.sin(t * 2 + i), y + math.sin(a) * r * 0.85 + 18 * s * math.cos(t * 2.4 + i)
        ellipse(ctx, px, py, 13 * s, 13 * s); setc(ctx, (1.0, 0.72, 0.25, 0.85 * min(1, k * 4))); ctx.fill()


def jalebi_plate(ctx, x, y, s=1.0, t=0.0):
    """Three hot jalebis on a steel plate."""
    ellipse(ctx, x, y - 30 * s, 270 * s, 46 * s); ctx.set_source(lin_grad(x - 270 * s, 0, x + 270 * s, 0, [(0, '#f2f5f8'), (0.5, '#c2cad3'), (1, '#8f99a5')])); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5 * s); ctx.stroke()
    for dx, dy in ((-120, -62), (120, -62), (0, -96)):
        for col, w in ((LINE, 32), ('#f08a1e', 22), ('#ffc25a', 7)):
            ctx.new_path()
            for i in range(70):
                a = i * 0.27; r = (10 + i * 1.32) * s
                ctx.line_to(x + dx * s + math.cos(a) * r, y + dy * s + math.sin(a) * r * 0.55)
            ctx.set_line_cap(1); ctx.set_line_join(1); setc(ctx, col); ctx.set_line_width(w * s * 0.8); ctx.stroke()


def ink_glasses(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """A cold and a hot glass of water, a drop of ink in each; k 0..1: the hot one goes blue long before the cold one."""
    for dx, name, sp in ((-200, 'COLD', 0.3), (200, 'HOT', 1.0)):
        cx, w, h = x + dx * s, 135 * s, 330 * s
        u = min(1.0, k * sp)
        ctx.save(); poly(ctx, [(cx - w * 0.95, y - h * 0.85), (cx + w * 0.95, y - h * 0.85), (cx + w * 0.8, y - 6 * s), (cx - w * 0.8, y - 6 * s)]); setc(ctx, (0.8, 0.92, 0.98, 0.8)); ctx.fill_preserve(); ctx.clip()
        if k > 0.01:
            r = (40 + 330 * u) * s
            ctx.set_source(rad_grad(cx, y - h * 0.72, 4 * s, r, [(0, (0.12, 0.25, 0.75, 0.9 - 0.25 * u)), (0.65, (0.2, 0.35, 0.85, 0.65 * (0.5 + 0.5 * u))), (1, (0.3, 0.45, 0.9, 0.55 * smooth(u * 1.3 - 0.3)))])); ctx.paint()
        ctx.restore(); ctx.new_path()
        ctx.move_to(cx - w, y - h); ctx.line_to(cx - w * 0.82, y); ctx.line_to(cx + w * 0.82, y); ctx.line_to(cx + w, y - h); setc(ctx, (0.35, 0.45, 0.55)); ctx.set_line_width(8 * s); ctx.set_line_join(1); ctx.stroke()
        if name == 'HOT':
            extras.vapour(ctx, cx, y - h, 0.4 * s, t, 0.9)
        _tag(ctx, name, cx, y - 40 * s, 44 * s)


# ================================================================ 27. solutions
def sugar_glass(ctx, x, y, s=1.0, t=0.0, k=0.0, extra=0.0, zoom=0.0, col=(0.78, 0.91, 0.98, 0.75)):
    """A big glass of water. k 0..1: a spoon of sugar at the bottom melts away into it; extra 0..1: sugar that can't fit."""
    w, h = 210 * s, 420 * s
    top = y - h
    ctx.new_path(); ctx.move_to(x - w * 0.88, y - h * 0.8); ctx.line_to(x + w * 0.88, y - h * 0.8); ctx.line_to(x + w * 0.74, y - 8 * s); ctx.line_to(x - w * 0.74, y - 8 * s); ctx.close_path(); setc(ctx, col); ctx.fill()
    rng = random.Random(3)
    for i in range(34):
        px, py = rng.uniform(-0.66, 0.66) * w, rng.uniform(0.08, 0.74) * h
        a = min(1, k * 1.4 - i / 80)
        if a > 0.02:   # the sugar bits, now everywhere
            u = smooth(min(1, max(0, a)))
            ellipse(ctx, x + px * u + 5 * s * math.sin(t * 2 + i), y - lerp(26 * s, py, u) + 5 * s * math.cos(t * 1.8 + i), 8 * s, 8 * s); setc(ctx, (1, 1, 1, 0.95)); ctx.fill_preserve(); setc(ctx, (0.5, 0.62, 0.72, 0.8)); ctx.set_line_width(2 * s); ctx.stroke()
    pile = max(1 - k * 1.2, extra)
    if pile > 0.02:
        ctx.new_path(); ctx.move_to(x - w * 0.62, y - 12 * s); ctx.curve_to(x - w * 0.3, y - (12 + 95 * pile) * s, x + w * 0.3, y - (12 + 95 * pile) * s, x + w * 0.62, y - 12 * s); ctx.close_path()
        fill_stroke(ctx, '#ffffff', 4 * s, (0.6, 0.66, 0.72))
    ctx.new_path(); ctx.move_to(x - w, top); ctx.line_to(x - w * 0.78, y); ctx.line_to(x + w * 0.78, y); ctx.line_to(x + w, top)
    setc(ctx, (0.35, 0.45, 0.55)); ctx.set_line_width(8 * s); ctx.set_line_join(1); ctx.stroke()
    ellipse(ctx, x, top, w, 20 * s); setc(ctx, (0.35, 0.45, 0.55)); ctx.set_line_width(6 * s); ctx.stroke()


def crystal_plate(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """A plate of sugar water in the sun; k 0..1 the water leaves and the crystals stay."""
    ellipse(ctx, x, y - 34 * s, 300 * s, 58 * s); fill_stroke(ctx, '#eef1f5', 6 * s, LINE)
    if k < 0.98:
        ellipse(ctx, x, y - 38 * s, 235 * s * (1 - 0.6 * k), 38 * s * (1 - 0.6 * k)); setc(ctx, (0.6, 0.82, 0.95, 0.85)); ctx.fill()
    rng = random.Random(6)
    for i in range(22):
        g = max(0, min(1, k * 2 - i / 22))
        if g > 0.02:
            px, py, r = x + rng.uniform(-200, 200) * s, y - (38 + rng.uniform(-24, 24)) * s, 17 * s * g
            poly(ctx, [(px, py - r), (px + r, py), (px, py + r), (px - r, py)]); fill_stroke(ctx, '#ffffff', 3 * s, (0.45, 0.6, 0.75))
    if 0.05 < k < 0.95:
        extras.vapour(ctx, x, y - 70 * s, 0.7 * s, t, 0.8)


# ================================================================ 28. curved mirrors and lenses
def _boy(ctx, x, y, s, up=1):
    """Gappu's face, for a reflection; up=-1 is upside down."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s * up)
    ellipse(ctx, 0, 0, 70, 66); fill_stroke(ctx, FACE, 5, LINE)
    ctx.new_path(); ctx.arc(0, -8, 70, math.pi, 0); ctx.curve_to(40, -34, -40, -34, -70, -8); ctx.close_path(); fill_stroke(ctx, '#33201a', 5, LINE)
    for sd in (-1, 1):
        ellipse(ctx, sd * 25, 6, 13, 15); fill_stroke(ctx, '#ffffff', 3, LINE)
        ellipse(ctx, sd * 25, 7, 6, 8); setc(ctx, LINE); ctx.fill()
    ctx.new_path(); ctx.arc(0, 30, 18, 0.2, 2.94); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def big_spoon(ctx, x, y, s=1.0, t=0.0, side='in', k=1.0, finger=0.0):
    """A giant steel spoon standing up, (x, y) the middle of its bowl. side 'in': curved in, Gappu upside down;
    'out': curved out, right way up and small. finger 0..1: a fingertip held very close, big and the right way up."""
    _line(ctx, [(x, y + 230 * s), (x, y + 640 * s)], LINE, 62 * s); _line(ctx, [(x, y + 230 * s), (x, y + 640 * s)], '#c3cbd4', 48 * s)
    ellipse(ctx, x, y, 205 * s, 260 * s)
    ctx.set_source(rad_grad(x - 60 * s, y - 80 * s, 20 * s, 300 * s, [(0, '#f7fafc'), (0.6, '#c6ced7'), (1, '#8e98a4')] if side == 'out' else [(0, '#aab4bf'), (0.7, '#d9e0e6'), (1, '#f7fafc')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(7 * s); ctx.stroke()
    if k > 0.02:
        _boy(ctx, x, y + (6 if side == 'out' else 0) * s, (1.05 if side == 'out' else 1.35) * s * k, 1 if side == 'out' else -1)
    if finger > 0.02:
        ctx.save(); ellipse(ctx, x, y, 200 * s, 255 * s); ctx.clip()
        w, top = 92 * s, y + lerp(280, -150, smooth(finger)) * s
        ctx.new_path(); ctx.move_to(x - w, y + 300 * s); ctx.line_to(x - w, top + w); ctx.arc(x, top + w, w, math.pi, 2 * math.pi)
        ctx.line_to(x + w, y + 300 * s); ctx.close_path(); fill_stroke(ctx, '#b9774f', 7 * s, LINE)
        ellipse(ctx, x, top + 88 * s, 54 * s, 62 * s); fill_stroke(ctx, '#f0c4a8', 5 * s, LINE)
        for dy in (235, 262):
            _line(ctx, [(x - 46 * s, top + dy * s), (x + 46 * s, top + dy * s)], '#8f5636', 6 * s)
        ctx.restore(); ctx.new_path()


def curved_rays(ctx, x, y, s=1.0, t=0.0, side='in', k=1.0):
    """Three light rays meeting a curved mirror: 'in' (concave) they cross at a point, 'out' (convex) they spread."""
    sg = 1 if side == 'in' else -1
    ctx.new_path()
    for i in range(41):
        v = (i / 40 - 0.5) * 2
        ctx.line_to(x + (260 - sg * 90 * v * v) * s, y + v * 300 * s)
    setc(ctx, '#e9f2f8'); ctx.set_line_width(22 * s); ctx.set_line_cap(1); ctx.stroke()
    for v in (-0.6, 0.0, 0.6):
        hx, hy = x + (260 - sg * 90 * v * v - 10) * s, y + v * 300 * s
        u = min(1, k * 2)
        if u > 0.02:
            _arrow(ctx, x - 400 * s, hy, lerp(x - 380 * s, hx, u), hy, '#ffd34a', 11 * s)
        w = max(0, k * 2 - 1)
        if w > 0.02:
            ex, ey = (x - 200 * s, y - v * 300 * s * 0.85) if side == 'in' else (x - 260 * s, y + v * 300 * s * 1.75)
            _arrow(ctx, hx, hy, lerp(hx, ex, w), lerp(hy, ey, w), '#ff9a4a', 11 * s)


def lens(ctx, x, y, s=1.0, t=0.0, k=1.0):
    """A magnifying glass over an ant on a leaf: the ant in the glass is huge."""
    ctx.save(); ctx.translate(x, y)
    _line(ctx, [(135 * s, 135 * s), (290 * s, 290 * s)], LINE, 58 * s); _line(ctx, [(135 * s, 135 * s), (290 * s, 290 * s)], '#a5633a', 44 * s)
    ellipse(ctx, 0, 0, 200 * s, 200 * s); setc(ctx, (0.86, 0.96, 0.86, 1)); ctx.fill()
    ctx.restore()
    ctx.save(); ctx.new_path(); ctx.arc(x, y, 190 * s, 0, 6.2832); ctx.clip()
    PROPS['ant'](ctx, x, y + 50 * s, lerp(0.8, 2.6, smooth(k)) * s, t); ctx.restore(); ctx.new_path()
    ellipse(ctx, x, y, 200 * s, 200 * s); setc(ctx, LINE); ctx.set_line_width(30 * s); ctx.stroke_preserve(); setc(ctx, '#d8b04a'); ctx.set_line_width(20 * s); ctx.stroke()


# ================================================================ 29. the Moon's calendar
def moon_row(ctx, x, y, s=1.0, t=0.0, k=8.0):
    """The Moon through one month: new Moon to full Moon and back, popping in one by one (k 0..8)."""
    for i in range(8):
        a = max(0, min(1, k - i))
        if a > 0.02:
            px, py = x + (-300 + 200 * (i % 4)) * s, y + (-110 if i < 4 else 130) * s
            PROPS['moon'](ctx, px, py, 0.8 * s * a, t, phase=i / 8)
    if k > 0.9:
        _tag(ctx, 'NEW MOON', x - 300 * s, y - 225 * s, 38 * s)
    if k > 4.9:
        _tag(ctx, 'FULL MOON', x - 300 * s, y + 245 * s, 38 * s)


def year_bars(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """The Sun's year (365 days) and twelve Moon months (354): 11 days short. k 0..1 draws, 1..2 shows the gap."""
    for j, (n, w, col) in enumerate((('SUN YEAR', 365, '#ffcf4a'), ('MOON YEAR', 354, '#cfd8ee'))):
        yy, g = y + (-130 + 250 * j) * s, smooth(min(1, k * 1.5 - 0.5 * j))
        full = 760 * s * (w / 365 if j == 0 else 0.86)      # the gap is drawn bigger than life so it can be seen
        if g > 0.01:
            _round_rect(ctx, x - 380 * s, yy, max(40 * s, full * g), 96 * s, 22 * s); fill_stroke(ctx, col, 5 * s, LINE)
            _tag(ctx, f'{n}  {w} days', x - 120 * s, yy - 42 * s, 44 * s, a=g)
    if k > 1:
        a = smooth(k - 1)
        _round_rect(ctx, x + (760 * 0.86 - 372) * s, y + 120 * s, 100 * s, 96 * s, 22 * s); setc(ctx, (1, 0.4, 0.3, 0.55 * a)); ctx.fill()
        _tag(ctx, '11 days short', x + 250 * s, y + 280 * s, 44 * s, col=(1, 0.8, 0.6), a=a)


def diya(ctx, x, y, s=1.0, t=0.0, lit=1.0):
    """A clay diya with its small flame."""
    if lit > 0.02:
        fl = 1 + 0.08 * math.sin(t * 13 + x)
        ctx.set_source(rad_grad(x + 58 * s, y - 110 * s, 5 * s, 170 * s, [(0, (1, 0.8, 0.35, 0.6 * lit)), (1, (1, 0.7, 0.2, 0))])); ctx.new_path(); ctx.arc(x + 58 * s, y - 110 * s, 170 * s, 0, 6.29); ctx.fill()
        for c, m in (('#ff9a2a', 1.0), ('#ffe27a', 0.55)):
            ctx.new_path(); ctx.move_to(x + 58 * s, y - (70 + 100 * m * fl) * s); ctx.curve_to(x + (58 + 36 * m) * s, y - 110 * s, x + (58 + 26 * m) * s, y - 66 * s, x + 58 * s, y - 66 * s)
            ctx.curve_to(x + (58 - 26 * m) * s, y - 66 * s, x + (58 - 36 * m) * s, y - 110 * s, x + 58 * s, y - (70 + 100 * m * fl) * s); setc(ctx, c); ctx.fill()
    ctx.new_path(); ctx.move_to(x - 105 * s, y - 72 * s); ctx.curve_to(x - 90 * s, y, x + 40 * s, y, x + 92 * s, y - 72 * s); ctx.curve_to(x + 40 * s, y - 52 * s, x - 60 * s, y - 52 * s, x - 105 * s, y - 72 * s); ctx.close_path()
    fill_stroke(ctx, '#c4623a', 5 * s, LINE)


# ================================================================ 30. living together, and the Earth
def bee(ctx, x, y, s=1.0, t=0.0, fly=1.0):
    y += 12 * s * math.sin(t * 6) * fly
    for sd in (-1, 1):
        ctx.save(); ctx.translate(x - 4 * s, y - 34 * s); ctx.rotate(sd * 0.5 + 0.35 * math.sin(t * 40) * fly); ellipse(ctx, 0, -34 * s, 20 * s, 40 * s); setc(ctx, (0.9, 0.96, 1, 0.8)); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(3.5 * s); ctx.stroke(); ctx.restore()
    ellipse(ctx, x, y, 62 * s, 42 * s); setc(ctx, '#ffc93a'); ctx.fill()
    ctx.save(); ellipse(ctx, x, y, 62 * s, 42 * s); ctx.clip()
    for i in (-1, 1):
        ctx.rectangle(x + (i * 22 - 9) * s, y - 50 * s, 18 * s, 100 * s); setc(ctx, '#3a2a1c'); ctx.fill()
    ctx.restore()
    ellipse(ctx, x, y, 62 * s, 42 * s); setc(ctx, LINE); ctx.set_line_width(5 * s); ctx.stroke()
    ellipse(ctx, x + 62 * s, y - 4 * s, 30 * s, 28 * s); fill_stroke(ctx, '#ffc93a', 5 * s, LINE)
    ellipse(ctx, x + 70 * s, y - 8 * s, 6 * s, 8 * s); setc(ctx, LINE); ctx.fill()


def _flower(ctx, x, y, s, col='#f27aa8', k=1.0):
    _line(ctx, [(x, y), (x, y - 150 * s)], '#4f9a45', 13 * s)
    c = col if k > 0.5 else '#c9b9a2'
    for i in range(6):
        a = i * 1.047
        ellipse(ctx, x + math.cos(a) * 38 * s, y - 180 * s + math.sin(a) * 38 * s, 30 * s, 30 * s); fill_stroke(ctx, c, 4 * s, LINE)
    ellipse(ctx, x, y - 180 * s, 24 * s, 24 * s); fill_stroke(ctx, '#ffd84a', 4 * s, LINE)


def life_ring(ctx, x, y, s=1.0, t=0.0, k=4.0, gone=0.0):
    """Flower -> bee -> fruit -> bird and seeds -> flower, in a ring (k 0..4 they arrive). gone 0..1: the bee leaves,
    and one by one the others fade."""
    P = [(0, -300), (290, 0), (0, 290), (-290, 0)]
    N = ('FLOWER', 'BEE', 'FRUIT', 'BIRD')
    for i in range(4):
        u = max(0, min(1, k - i - 0.5))
        if u > 0.02 and gone < 0.3:
            a0 = -math.pi / 2 + i * math.pi / 2 + 0.42; a1 = a0 + (math.pi / 2 - 0.84) * u
            pts = [(x + math.cos(lerp(a0, a1, j / 12)) * 300 * s, y + math.sin(lerp(a0, a1, j / 12)) * 300 * s) for j in range(13)]
            _line(ctx, pts[:-2], '#ffe08a', 11 * s); _arrow(ctx, *pts[-4], *pts[-1], '#ffe08a', 11 * s)
    for i, (px, py) in enumerate(P):
        a = max(0, min(1, k - i)) * (1 - 0.88 * smooth(gone * 4 - [1.2, 0, 2.0, 2.8][i]))
        if a <= 0.02:
            continue
        ctx.push_group()
        cx, cy = x + px * s, y + py * s
        if i == 0: _flower(ctx, cx, cy + 90 * s, s * 0.8)
        elif i == 1: bee(ctx, cx, cy, s * 1.15, t)
        elif i == 2: PROPS['guava'](ctx, cx, cy, s * 2.6, t)
        else: PROPS['pigeon'](ctx, cx, cy + 50 * s, s * 1.2, t)
        _tag(ctx, N[i], cx, cy + 126 * s, 40 * s)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a)


def flower_bed(ctx, x, y, s=1.0, t=0.0, k=1.0):
    """Three flowers in a row, for a bee to visit."""
    for i, c in enumerate(('#f27aa8', '#ff9a4a', '#b98af0')):
        _flower(ctx, x + (-230 + 230 * i) * s, y, s * (1.15 if i == 1 else 1.0), c, k)


def blanket(ctx, x, y, s=1.0, t=0.0, k=1.0):
    """The Earth wrapped in its thin blanket of air."""
    for i in range(4):
        ctx.new_path(); ctx.arc(x, y, (232 + 13 * i) * s, 0, 6.2832); setc(ctx, (0.6, 0.88, 1.0, (0.42 - 0.09 * i) * k)); ctx.set_line_width(15 * s); ctx.stroke()
    globe(ctx, x, y, 1.45 * s, t, spin=t * 0.03, lit=0.0, axis=0.0, pin=False)


PROPS.update(dahi=dahi, microscope=microscope, dough_bowl=dough_bowl, syringe=syringe, guards=guards, nail_magnet=nail_magnet, bare_nail=bare_nail,
             compass_wire=compass_wire, friction_zoom=friction_zoom, toy_car=toy_car, umbrella=umbrella, wind=wind,
             paper_blow=paper_blow, cyclone=cyclone, particles=particles, smell_trail=smell_trail, jalebi_plate=jalebi_plate, ink_glasses=ink_glasses, sugar_glass=sugar_glass,
             crystal_plate=crystal_plate, big_spoon=big_spoon, curved_rays=curved_rays, lens=lens, moon_row=moon_row,
             year_bars=year_bars, diya=diya, bee=bee, life_ring=life_ring, flower_bed=flower_bed, blanket=blanket)

extras.DOODLES.update(
    dahi=_doodle(lambda c: dahi(c, 40, 400, 0.8, k=1.0), 'who lives in there?'),
    vaccine=_doodle(lambda c: syringe(c, 40, 290, 0.6), 'ouch... why?'),
    emagnet=_doodle(lambda c: nail_magnet(c, 40, 400, 0.52, 0.5, on=1.0), 'magnet? nail? both?'),
    slide=_doodle(lambda c: toy_car(c, 40, 390, 0.5, k=0.7), 'wheeee... stop?'),
    umbrella=_doodle(lambda c: umbrella(c, 40, 400, 0.42, flip=1.0), 'who did that?!'),
    smell=_doodle(lambda c: (c.new_path(), jalebi_plate(c, 40, 390, 0.7), smell_trail(c, 40, 310, 0.27, 1.0, 1.0)), 'sniff sniff!'),
    sugar=_doodle(lambda c: sugar_glass(c, 40, 405, 0.62, 1.0, k=1.0), 'where did it hide?'),
    updown=_doodle(lambda c: big_spoon(c, 40, 170, 0.36, side='in'), 'why upside down?'),
    diwali=_doodle(lambda c: diya(c, 30, 390, 1.1, 0.3), 'every year, a new date!'),
    bees=_doodle(lambda c: (c.new_path(), bee(c, 40, 290, 1.7, 0.2, 0)), 'on holiday?'),
)
