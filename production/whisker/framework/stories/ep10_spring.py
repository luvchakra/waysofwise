"""Episode 10: Spring Comes, and the Grass Grows by Itself (patience / growing). Remade 2026-12-22 like ep01/ep02:
Tiger hurts the little tree by helping too much, Whisker holds him first, and a year later Tiger sits with Mithu.
Voices: ElevenLabs (tts='eleven').
Episode-only props live here (mango pot, mango tree, underground cutaway, low brick wall) and are
registered into PROPS under ep10_* names, so nothing in the shared framework changes."""
import random
from whisker.engine import *
from whisker.remake import *

S = SPOTS


# ------------------------------------------------------------------ small helpers
def _c(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def cmix(a, b, t):
    a, b = _c(a), _c(b)
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def clamp(v, a=0.0, b=1.0):
    return min(max(v, a), b)


def fr(a, b, f0=0.0, f1=1.0):
    """Eased a -> b between fractions f0..f1 of the shot."""
    return lambda tl, d: lerp(a, b, smooth(clamp((tl / d - f0) / max(f1 - f0, 1e-6))))


def leaf(ctx, x, y, L, ang, w, col, lw=2.5, rib=True):
    if L <= 0.5:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.move_to(0, 0)
    ctx.curve_to(L * 0.3, -w, L * 0.75, -w * 0.8, L, 0)
    ctx.curve_to(L * 0.75, w * 0.8, L * 0.3, w, 0, 0)
    ctx.set_source_rgb(*col)
    ctx.fill_preserve()
    ctx.set_source_rgb(*[c * 0.42 for c in col])
    ctx.set_line_width(lw)
    ctx.stroke()
    if rib:
        ctx.move_to(L * 0.1, 0)
        ctx.line_to(L * 0.88, 0)
        ctx.set_source_rgba(1, 1, 1, 0.3)
        ctx.set_line_width(lw * 0.6)
        ctx.stroke()
    ctx.restore()


def _stroke2(ctx, col, w, dark=(0.2, 0.13, 0.08), edge=2.5):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgb(*dark)
    ctx.set_line_width(w + edge * 2)
    ctx.stroke_preserve()
    ctx.set_source_rgb(*col)
    ctx.set_line_width(w)
    ctx.stroke()


# ------------------------------------------------------------------ clay pot
POT_W, POT_B, POT_H = 62, 42, 70


def pot_body(ctx, x, y, s, wet=0.0, split=0.0):
    wt, wb, h = POT_W * s, POT_B * s, POT_H * s
    ellipse(ctx, x, y + 2 * s, wt * 1.15, 11 * s)
    ctx.set_source_rgba(0.1, 0.05, 0.05, 0.28)
    ctx.fill()
    poly(ctx, [(x - wt, y - h), (x + wt, y - h), (x + wb, y), (x - wb, y)])
    ctx.set_source(lin_grad(x - wt, 0, x + wt, 0, [(0, '#b5552f'), (0.42, '#de8152'), (1, '#8f3f22')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    # old crack and a chip
    ctx.move_to(x + 22 * s, y - h)
    for dx, dy in ((14, -52), (24, -38), (17, -20), (26, -4)):
        ctx.line_to(x + dx * s, y + dy * s)
    ctx.set_source_rgba(0.2, 0.08, 0.04, 0.85)
    ctx.set_line_width(2.2 + split * 5)
    ctx.stroke()
    ctx.move_to(x - 30 * s, y - h)
    for dx, dy in ((-24, -48), (-33, -30), (-27, -14)):
        ctx.line_to(x + dx * s, y + dy * s)
    ctx.set_line_width(1.6 + split * 6)
    ctx.stroke()
    # soil, then rim
    ys = y - h - 6 * s
    ellipse(ctx, x, ys, wt * 0.96, 9 * s)
    ctx.set_source_rgb(*cmix('#5a3a22', '#2f1c0e', wet))
    ctx.fill()
    ctx.rectangle(x - wt - 6 * s, y - h - 6 * s, (wt + 6 * s) * 2, 15 * s)
    ctx.set_source(lin_grad(x - wt, 0, x + wt, 0, [(0, '#c2603a'), (0.42, '#eb9263'), (1, '#9c4827')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    return ys


def mango_pot(ctx, x, y, s=1.0, t=0.0, sprout=1.0, leaves=0.0, droop=0.0, pale=0.0, lift=0.0, dug=0.0, red=0.0,
              wet=0.0):
    ys = pot_body(ctx, x, y, s, wet)
    wt = POT_W * s
    if dug > 0.02:   # soil thrown out by small paws
        for dx, dy, r in ((-wt - 22 * s, 0, 24), (wt + 20 * s, 2 * s, 20), (-wt - 2 * s, -POT_H * s - 2 * s, 13),
                          (wt * 0.6, -POT_H * s - 4 * s, 12)):
            ellipse(ctx, x + dx, y + dy, r * s * dug, r * 0.42 * s * dug)
            ctx.set_source_rgb(*_c('#4a2e1a'))
            ctx.fill_preserve()
            ctx.set_source_rgba(0.15, 0.08, 0.04, 0.8)
            ctx.set_line_width(2)
            ctx.stroke()
        rnd = random.Random(4)
        for _ in range(14):
            ellipse(ctx, x + rnd.uniform(-1.9, 1.9) * wt, y + rnd.uniform(-4, 10) * s, 2.6 * s * dug, 1.8 * s * dug)
            ctx.set_source_rgb(*_c('#3d2514'))
            ctx.fill()
    if sprout <= 0.01:
        return
    green = cmix('#66bb46', '#c9c88a', pale)
    H = (17 + 27 * leaves + 9 * red) * s * sprout
    by = ys - lift * 9 * s
    sway = math.sin(t * 1.3) * 1.3 * s * (1 - droop)
    tx = x + droop * H * 0.5 + lift * 5 * s + sway
    ty = by - H * (1 - 0.42 * droop)
    if lift > 0.02:   # thread-thin roots showing where the shoot was tugged
        for dx in (-5, 1, 6):
            ctx.move_to(x + dx * 0.3 * s, by)
            ctx.line_to(x + dx * s, by + lift * 9 * s)
            ctx.set_source_rgb(0.97, 0.94, 0.85)
            ctx.set_line_width(1.6 * s)
            ctx.stroke()
    ctx.move_to(x, by)
    ctx.curve_to(x, by - H * 0.45, x + (tx - x) * 0.5, ty + H * 0.12, tx, ty)
    _stroke2(ctx, cmix('#4f9a3a', '#b3b47a', pale), 3.6 * s, edge=1.4)
    hook = clamp(1 - leaves * 2.2)
    if hook > 0.02:   # the first curl, like a question mark
        r = 6.5 * s * sprout
        ctx.new_sub_path()
        ctx.arc(tx + r, ty, r, math.pi, math.pi * (1 + 1.55 * hook))
        _stroke2(ctx, green, 3.4 * s, edge=1.4)
    L = 31 * s * leaves * sprout
    leaf(ctx, tx, ty, L, -(math.pi - 0.5) - droop * 1.25 + math.sin(t * 1.7) * 0.04, L * 0.3, green, 2.2)
    leaf(ctx, tx, ty, L, -0.5 + droop * 1.25 + math.sin(t * 1.5 + 1) * 0.04, L * 0.3, green, 2.2)
    if red > 0.02:
        leaf(ctx, tx, ty, 23 * s * red, -math.pi / 2 - 0.18 + math.sin(t * 1.9) * 0.05, 7 * s * red,
             cmix('#d9623c', '#e88a5a', 0.3), 2.0)


# ------------------------------------------------------------------ young mango tree
LEAF_COLS = ['#2e7a3b', '#3f9144', '#59a94c', '#2a6e3a', '#74bb58']


def cluster(ctx, cx, cy, R, t, seed, young=0.0):
    rnd = random.Random(seed)
    n = 11
    order = sorted(range(n), key=lambda i: -abs(i - (n - 1) / 2))   # outer leaves first, centre last
    for i in order:
        u = i / (n - 1)
        ang = -math.pi - 0.75 + u * (math.pi + 1.5) + math.sin(t * 1.4 + seed + i) * 0.05
        L = R * rnd.uniform(0.85, 1.15)
        col = _c(LEAF_COLS[(i + seed) % len(LEAF_COLS)])
        if young and abs(u - 0.5) < 0.16:
            col = cmix('#c9603a', '#8aa84a', 1 - young)
        leaf(ctx, cx, cy, L, ang, L * 0.17, col, 2.2)


def _trunk_pt(x, ys, H, lean, f):
    return (x + lean * f * f + math.sin(f * 3.0) * H * 0.035, ys - H * f)


def mango_tree(ctx, x, y, s=1.0, t=0.0, grow=1.0):
    brk = smooth((grow - 0.5) / 0.4)
    wt, wb, h = POT_W * s, POT_B * s, POT_H * s
    if brk > 0.02:   # roots that crack right through the old pot
        for sx, y0, ex, w in ((-1, -30, 46, 8), (1, -24, 52, 9), (-1, -8, 30, 6), (1, -6, 30, 6)):
            x0 = x + sx * (wb + 6 * s)
            ctx.move_to(x0 - sx * 10 * s, y + y0 * s)
            ctx.curve_to(x0 + sx * 12 * s * brk, y + (y0 - 6) * s, x0 + sx * ex * 0.6 * s * brk, y - 2 * s,
                         x0 + sx * ex * s * brk, y + 5 * s)
            _stroke2(ctx, _c('#8a5f38'), w * s * brk, edge=1.6)
    ys = pot_body(ctx, x, y, s, wet=0.3, split=brk)
    if brk > 0.3:    # a fallen shard
        k = (brk - 0.3) / 0.7
        poly(ctx, [(x + wt + 14 * s, y + 6 * s), (x + wt + 34 * s * k + 6 * s, y - 6 * s), (x + wt + 40 * s, y + 8 * s)])
        fill_stroke(ctx, '#c96a3f', 2.5)
    H = lerp(52, 330, grow) * s
    lean = 14 * s * grow
    bw = lerp(3.5, 15, grow) * s
    N = 16
    L_, R_ = [], []
    for i in range(N + 1):
        f = i / N
        px, py = _trunk_pt(x, ys, H, lean, f)
        w = bw * (1 - 0.72 * f)
        L_.append((px - w, py))
        R_.append((px + w, py))
    branches = [(0.42, -1, 0.40, 0.30, 3), (0.52, 1, 0.44, 0.24, 5), (0.66, -1, 0.34, 0.45, 7),
                (0.76, 1, 0.33, 0.52, 9), (0.88, -1, 0.22, 0.7, 11)]
    Rc = lerp(27, 80, grow) * s
    ends = []
    for f, side, ln, thr, seed in branches:
        if grow <= thr:
            continue
        k = smooth((grow - thr) / 0.3)
        px, py = _trunk_pt(x, ys, H, lean, f)
        ex, ey = px + side * ln * H * 0.95 * k, py - ln * H * 0.5 * k
        ctx.move_to(px, py)
        ctx.curve_to(px + side * ln * H * 0.4 * k, py - 4 * s, ex - side * 10 * s * k, ey + 12 * s * k, ex, ey)
        _stroke2(ctx, _c('#7b5433'), bw * 0.5 * (1 - 0.5 * f) + 1.5, edge=1.5)
        ends.append((ex, ey, k, seed))
    poly(ctx, L_ + R_[::-1])
    ctx.set_source(lin_grad(x - bw, 0, x + bw + lean, 0, [(0, '#6a452a'), (0.5, '#96683f'), (1, '#5d3b22')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    for ex, ey, k, seed in ends:
        cluster(ctx, ex, ey, Rc * (0.55 + 0.4 * k), t, seed, young=0.5)
    tx, ty = _trunk_pt(x, ys, H, lean, 1.0)
    cluster(ctx, tx, ty, Rc, t, 1, young=1.0 if grow < 0.95 else 0.7)


# ------------------------------------------------------------------ underground cutaway (full frame, use cam WIDE)
def veil(ctx, x, y, s=1.0, t=0.0, a=0.6):
    ctx.rectangle(-200, -200, 1500, 2400)
    ctx.set_source_rgba(0.99, 0.93, 0.80, a)
    ctx.fill()


def _root(ctx, pts, w, col=(0.99, 0.96, 0.87)):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for ww, a in ((w + 14, 0.10), (w + 6, 0.16)):
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.set_source_rgba(1, 0.97, 0.85, a)
        ctx.set_line_width(ww)
        ctx.stroke()
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.set_source_rgb(*col)
    ctx.set_line_width(w)
    ctx.stroke()


def _tap(u):
    return (540 + 34 * math.sin(u * 5.2 + 0.4) * u, 1095 + u * 590)


LATERALS = [(0.06, -1, 190, 1), (0.12, 1, 210, 2), (0.24, -1, 240, 3), (0.33, 1, 200, 4), (0.45, -1, 190, 5),
            (0.55, 1, 220, 6), (0.68, -1, 150, 7), (0.78, 1, 150, 8), (0.9, -1, 90, 9)]


def under(ctx, x, y, s=1.0, t=0.0, g=0.5, big=0.0):
    top = 962
    outer = [(170, 950), (910, 950), (792, 1810), (288, 1810)]
    inner = [(218, top), (862, top), (752, 1766), (328, 1766)]
    poly(ctx, [(120, 1830), (960, 1830), (1000, 1920), (80, 1920)])
    ctx.set_source_rgba(0.12, 0.07, 0.06, 0.35)
    ctx.fill()
    poly(ctx, outer)
    ctx.set_source(lin_grad(170, 0, 910, 0, [(0, '#b5552f'), (0.45, '#de8152'), (1, '#8f3f22')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()
    poly(ctx, inner)
    ctx.set_source(lin_grad(0, top, 0, 1766, [(0, '#74492a'), (0.5, '#553319'), (1, '#33200f')]))
    ctx.fill_preserve()
    ctx.set_source_rgba(0.15, 0.07, 0.03, 0.9)
    ctx.set_line_width(4)
    ctx.stroke()

    def inx(yy, u):   # x inside the soil at height yy, u in 0..1
        k = (yy - top) / (1766 - top)
        return lerp(lerp(218, 328, k) + 14, lerp(862, 752, k) - 14, u)

    rnd = random.Random(7)
    for _ in range(330):   # soil grain
        yy = rnd.uniform(top + 10, 1756)
        xx = inx(yy, rnd.random())
        r = rnd.uniform(2, 6)
        ellipse(ctx, xx, yy, r, r * 0.7)
        if rnd.random() < 0.5:
            ctx.set_source_rgba(0.95, 0.8, 0.6, rnd.uniform(0.05, 0.16))
        else:
            ctx.set_source_rgba(0.1, 0.05, 0.02, rnd.uniform(0.1, 0.3))
        ctx.fill()
    for _ in range(11):    # pebbles
        yy = rnd.uniform(1250, 1740)
        xx = inx(yy, rnd.random())
        ellipse(ctx, xx, yy, rnd.uniform(12, 26), rnd.uniform(9, 16))
        ctx.set_source_rgb(*cmix('#8a7a6a', '#5f5348', rnd.random()))
        ctx.fill_preserve()
        ctx.set_source_rgba(0.12, 0.08, 0.06, 0.8)
        ctx.set_line_width(3)
        ctx.stroke()
    # a sleepy earthworm
    ctx.move_to(700, 1600)
    for i in range(1, 13):
        ctx.line_to(700 + i * 7, 1600 + math.sin(i * 0.9 + t * 2.2) * 9)
    _stroke2(ctx, _c('#e59a8c'), 11, dark=(0.35, 0.15, 0.12), edge=2)

    gg = clamp(g)
    # fine white roots
    n = 40
    pts = [_tap(i / n * gg) for i in range(n + 1)]
    for u0, side, ln, seed in LATERALS:
        if gg <= u0:
            continue
        k = smooth((gg - u0) / 0.38)
        x0, y0 = _tap(u0)
        lp = []
        for j in range(13):
            v = j / 12 * k
            lp.append((x0 + side * ln * v + math.sin(v * 7 + seed) * 9, y0 + ln * 0.42 * v * v + math.sin(v * 5 + seed * 2) * 7))
        _root(ctx, lp, 5.5)
        for j in (4, 7, 10):   # root hairs
            if j / 12 <= k:
                hx, hy = lp[j]
                _root(ctx, [(hx, hy), (hx + side * 14, hy + 26), (hx + side * 10, hy + 50 * k)], 2.5)
    _root(ctx, pts, 9)
    if big > 0.02:
        # a year later: roots as thick as tails, pushing through the clay
        for sx, y1, ex, ey, w in ((-1, 1250, 150, 1520, 30), (1, 1200, 950, 1440, 32), (-1, 1500, 250, 1850, 26),
                                  (1, 1560, 830, 1856, 26), (-1, 1100, 300, 1180, 20), (1, 1090, 780, 1160, 20)):
            x0, y0, x1, y1e = 540 + sx * 20, 985, lerp(540 + sx * 60, ex, big), lerp(1100, ey, big)
            ctx.move_to(x0, y0)
            for j in range(1, 25):
                v = j / 24
                bow = math.sin(v * math.pi) * sx * 70 + math.sin(v * 9 + w) * 16 * v
                ctx.line_to(lerp(x0, x1, v ** 1.5) + bow, lerp(y0, y1e, v ** 0.8))
            _stroke2(ctx, _c('#8f633b'), w * big, dark=(0.17, 0.1, 0.06), edge=3.5)
        ctx.set_source_rgba(0.15, 0.06, 0.03, 0.9)   # cracks in the wall where they come out
        ctx.set_line_width(7)
        for cx, cy in ((196, 1470), (884, 1400), (270, 1790), (806, 1796)):
            ctx.move_to(cx - 26, cy - 70)
            ctx.line_to(cx + 8, cy - 30)
            ctx.line_to(cx - 12, cy + 4)
            ctx.line_to(cx + 16, cy + 44)
            ctx.stroke()
    else:
        # the mango stone the shoot came from
        ctx.save()
        ctx.translate(540, 1062)
        ctx.rotate(-0.18)
        ellipse(ctx, 0, 0, 74, 38)
        ctx.set_source(lin_grad(0, -38, 0, 38, [(0, '#ecd29a'), (1, '#b98f52')]))
        ctx.fill_preserve()
        ctx.set_source_rgba(0.2, 0.12, 0.06, 1)
        ctx.set_line_width(4)
        ctx.stroke()
        for k in (-0.5, 0, 0.5):
            ctx.move_to(-56, k * 28)
            ctx.curve_to(-20, k * 44, 20, k * 44, 56, k * 28)
            ctx.set_source_rgba(0.35, 0.22, 0.1, 0.5)
            ctx.set_line_width(2.5)
            ctx.stroke()
        ctx.restore()
    # above the soil
    if big > 0.02:
        poly(ctx, [(540 - 62, 975), (540 - 46, 500), (540 - 40, -40), (540 + 52, -40), (540 + 50, 500), (540 + 66, 975)])
        ctx.set_source(lin_grad(480, 0, 610, 0, [(0, '#6a452a'), (0.5, '#9a6c42'), (1, '#5d3b22')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(6)
        ctx.stroke()
        for bx, b0, b1 in ((-18, 900, 700), (14, 820, 560), (-4, 620, 380), (24, 480, 250)):
            ctx.move_to(540 + bx, b0)
            ctx.curve_to(540 + bx + 8, (b0 + b1) / 2, 540 + bx - 8, (b0 + b1) / 2, 540 + bx + 3, b1)
            ctx.set_source_rgba(0.2, 0.12, 0.06, 0.45)
            ctx.set_line_width(4)
            ctx.stroke()
    else:
        sw = math.sin(t * 1.2) * 6
        ctx.move_to(540, 975)
        ctx.curve_to(540, 900, 536 + sw, 850, 540 + sw, 796)
        _stroke2(ctx, _c('#4f9a3a'), 15, edge=3)
        leaf(ctx, 540 + sw, 800, 168, -(math.pi - 0.5) + math.sin(t * 1.6) * 0.03, 50, _c('#66bb46'), 5)
        leaf(ctx, 540 + sw, 800, 168, -0.5 + math.sin(t * 1.4 + 1) * 0.03, 50, _c('#66bb46'), 5)
    # rim across the front
    ctx.rectangle(146, 900, 788, 66)
    ctx.set_source(lin_grad(146, 0, 934, 0, [(0, '#c2603a'), (0.45, '#eb9263'), (1, '#9c4827')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()


# ------------------------------------------------------------------ other small props
def drops(ctx, x, y, s=1.0, t=0.0):
    for i in range(3):
        ph = (t * 1.3 + i * 0.37) % 1.0
        dx, dy = (i - 1) * 9 * s, -46 * s + ph * 44 * s
        ctx.move_to(x + dx, y + dy - 9 * s)
        ctx.curve_to(x + dx + 6 * s, y + dy, x + dx + 4 * s, y + dy + 6 * s, x + dx, y + dy + 6 * s)
        ctx.curve_to(x + dx - 4 * s, y + dy + 6 * s, x + dx - 6 * s, y + dy, x + dx, y + dy - 9 * s)
        ctx.set_source_rgba(0.55, 0.82, 0.98, 0.95 * (1 - ph * 0.5))
        ctx.fill_preserve()
        ctx.set_source_rgba(0.15, 0.3, 0.5, 0.9)
        ctx.set_line_width(1.6)
        ctx.stroke()


def brick_wall(ctx, x, y, s=1.0, t=0.0):
    """Low broken boundary wall. (x, y) = bottom-left; about 250 wide and 150 tall at s=1."""
    w, h = 250 * s, 150 * s
    ctx.rectangle(x - 6 * s, y - 4 * s, w + 22 * s, 14 * s)
    ctx.set_source_rgba(0.1, 0.05, 0.05, 0.25)
    ctx.fill()
    rows, bh = 6, h / 6
    rnd = random.Random(11)
    for r in range(rows):
        off = (r % 2) * 26 * s
        xx = x - off
        while xx < x + w:
            x0, x1 = max(xx, x), min(xx + 52 * s, x + w)
            if x1 - x0 > 3 and not (r == rows - 1 and x0 > x + w * 0.72):   # top-right corner broken off
                ctx.rectangle(x0, y - (r + 1) * bh, x1 - x0, bh)
                ctx.set_source_rgb(*cmix('#b4563a', '#8f4530', rnd.random()))
                ctx.fill_preserve()
                ctx.set_source_rgba(0.25, 0.12, 0.08, 0.9)
                ctx.set_line_width(2.5)
                ctx.stroke()
            xx += 52 * s
    ctx.rectangle(x - 5 * s, y - h - 9 * s, w * 0.74 + 5 * s, 11 * s)
    fill_stroke(ctx, '#c9b8a0', 2.5)
    # moss
    for mx in (0.12, 0.4, 0.58):
        ellipse(ctx, x + w * mx, y - h - 9 * s, 16 * s, 5 * s)
        ctx.set_source_rgba(0.35, 0.6, 0.3, 0.85)
        ctx.fill()


PROPS.update(ep10_pot=mango_pot, ep10_tree=mango_tree, ep10_under=under, ep10_veil=veil, ep10_drops=drops,
             ep10_wall=brick_wall)


class Path(Actor):
    """Actor whose position follows fn(tl, d) -> (x, y)."""

    def __init__(self, char, pose, fn, **kw):
        super().__init__(char, pose, **kw)
        self.fn = fn

    def draw(self, ctx, tl, tg, d, ep):
        self.at = self.fn(tl, d)
        super().draw(ctx, tl, tg, d, ep)

# ------------------------------------------------------------------ story
EP = Episode(
    id='ep10', title='Spring Comes, and the Grass Grows by Itself',
    nugget='Growth happens underground before it shows above.',
    nugget_sub='You are growing too. And we are in no hurry.',
    source='Zen poem and Tao Te Ching, chapter 64', tod='morning', rain=False, seed=10, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[warmly] Are you good at waiting? [amused] Tiger is not good at waiting. Not one little bit.'),
    ('co2', 'tiger', '[impatient] Grow! Come on! Grow, grow, grow!'),
    ('co3', 'tiger', '[whispers] Maybe if I just pull it a little...'),
    ('co4', 'narrator', "[gasps] Oh no. Tiger, don't! [whispers] But it was too late."),
    ('n1', 'narrator', '[warmly] Behind the tea stall, in an old cracked pot, somebody had dropped a mango seed. And one morning, up came a tiny green shoot, curled like a question mark.'),
    ('t1', 'tiger', "[excited] Whisker! There's somebody in the pot!"),
    ('w1', 'whisker', "[chuckles] Hello, somebody. [in awe] Tiger, that's a mango tree."),
    ('t2', 'tiger', '[excited] A TREE? With mangoes? Is it ready tomorrow?'),
    ('w2', 'whisker', '[amused] Not quite tomorrow.'),
    ('n2', 'narrator', '[warmly] Every morning, Tiger ran to look. Two little leaves opened. [softly] And then... nothing. Nothing on Monday. Nothing on Tuesday. Nothing at all.'),
    ('t3', 'tiger', "[worried] It's stopped. Maybe it doesn't like me."),
    ('w3', 'whisker', "[softly] Or maybe it's busy, down where we can't see."),
    ('n3', 'narrator', "[softly] But Tiger couldn't bear it. So while Whisker was asleep, he dug around the roots, and he pulled. Just a little. To help."),
    ('n4', 'narrator', '[sad] By the afternoon, the two little leaves were hanging down.'),
    ('t4', 'tiger', "[crying] Whisker! I broke it! I only wanted to help! [voice breaking] I've killed it."),
    ('w4', 'whisker', "[gently] Oh, come here. Come here. You're shaking."),
    ('t5', 'tiger', '[sad] Are you cross with me?'),
    ('w5', 'whisker', "[softly] No. I'm sad for the little tree. And I'm sad for you. [warmly] I'm not cross."),
    ('w6', 'whisker', "[softly] When you were small, you couldn't jump onto the drum. Do you remember? Every day, you fell off. And every day, I wanted to pick you up and put you there."),
    ('t6', 'tiger', "[softly] Why didn't you?"),
    ('w7', 'whisker', '[warmly] Because you were growing. [chuckles] It nearly killed me, sitting still.'),
    ('t7', 'tiger', '[thoughtful] So... I put the soil back. And I give it some water. [softly] And then I sit still?'),
    ('w8', 'whisker', "[warmly] We sit still. I'll keep you company."),
    ('n5', 'narrator', '[softly] It was so hard. He wanted to dig. He wanted to check. So he sat on his paws.'),
    ('t8', 'tiger', "[whispers] My paws are so wiggly. [curious] What's the longest you've ever waited for something?"),
    ('n6', 'narrator', "[whispers] On the fourth day, the leaves lifted up their heads. [in awe] And on the tenth day, there was a new one. Red, and soft as a kitten's ear."),
    ('t9', 'tiger', '[whispers] Hello. [voice breaking] You stayed.'),
    ('n7', 'narrator', '[warmly] The rains came, and the rains went. Winter came, and winter went. Tiger grew a little bit bigger. And so did the tree.'),
    ('mi1', 'mithu', "[frustrated] I can't jump on the wall! I've tried all WEEK! [sad] I'm never going to get big."),
    ('t10', 'tiger', '[gently] Come with me. I want to show you my friend.'),
    ('t11', 'tiger', "[softly] I was in such a hurry, I nearly lost it. [warmly] And it was growing the whole time. Down where I couldn't see."),
    ('mi2', 'mithu', "[in awe] Am I growing, down where I can't see?"),
    ('t12', 'tiger', "[warmly] I think you are. [chuckles] I'll sit with you while you do it."),
    ('mi3', 'mithu', '[excited] Tiger! I DID it!'),
    ('w9', 'whisker', "[warmly] You're growing too, little one. Right now. Even when you can't see it. [softly] And we're in no hurry at all."),
])

POT, PS = (690, 1412), 1.15
TP, WP = (552, 1446), (340, 1462)                      # Tiger and Whisker beside the pot
WALLXY = (770, 1650)
WALL = ('ep10_wall', WALLXY[0], WALLXY[1], 1.0)
NOPUD = dict(puddle_on=False)
CLOSE = (650, 1352, 3.0)
EVE = dict(tod='sunset', **NOPUD)


def pot(**k):
    return ('ep10_pot', POT[0], POT[1], PS, k)


def tree(grow):
    return ('ep10_tree', POT[0], POT[1], PS, dict(grow=grow))


BIG = lambda y: depth_scale(y) * 1.22                  # Tiger, a year older
T = lambda **k: Actor('tiger', 'sit', at=TP, **k)
WH = lambda **k: Actor('whisker', 'sit', at=WP, **k)
ct = lambda k0=1.8, k1=2.2, **k: close('tiger', TP, k0, k1, **k)
cw = lambda k0=1.8, k1=2.2: close('whisker', WP, k0, k1)
two = lambda z0=2.2, z1=2.4: move((470, 1330, z0), (470, 1330, z1))
BROKEN = dict(leaves=1, dug=1, lift=1, droop=1, pale=1)

# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.2, **NOPUD, music='calm', rays=0.3, cam=move((600, 1320, 2.1), (620, 1335, 2.6)), props_back=[pot(leaves=1)],
        actors=[T(look=(0.9, 0.3), eye=1.1, brows=0.3, smile=-0.3, head_dx=6, tilt=giggle(0.05, 6))])
EP.shot('cold2', lines=['co2', 'co3'], pre=0.1, gap=0.5, post=0.2, **NOPUD, cam=ct(1.8, 2.2, dx=40), props_back=[pot(leaves=1)],
        actors=[T(look=ease_look((0.9, 0.3), (0.9, 0.6), 3, 3.6), brows=lambda tl, d: 1.0 if tl < 3.3 else -0.2, mood='alert', smile=-0.6, head_dx=shaky(2),
                  paw_raise=ease(0, 0.7, 3.8, 4.8))])
EP.shot('cliffhanger', lines=['co4'], pre=0.2, post=0.9, **NOPUD, sfx=[(0.2, 'slide_up')], cam=move(CLOSE, (670, 1350, 3.4)), props_back=[pot(leaves=1, dug=0.7, lift=ease(0, 1, 0.3, 1.6))],
        actors=[T(look=(0.9, 0.4), eye=1.1, head_dx=8, paw_raise=0.7)])
intro_slot(EP, **NOPUD)
EP.shot('title', dur=4.2, cam=move((540, 760, 1.02), (560, 1000, 1.12)), music='intro', **NOPUD, rays=0.35, props_back=[pot(sprout=0.9), WALL], actors=[Actor('whisker', 'curl', at=S['CARD'])])

# ---- somebody in the pot
EP.shot('seed', lines=['n1'], pre=0.3, post=0.4, **NOPUD, rays=0.3, fade=True, music='morning', cam=move((740, 1290, 1.7), (690, 1345, 3.0)), props_back=[pot(sprout=fr(0.0, 1.0, 0.5, 0.8))])
EP.shot('found', lines=['t1', 'w1'], pre=0.3, gap=0.4, post=0.2, music='playful', **NOPUD, cam=move((510, 1330, 2.0), (510, 1330, 2.15)), props_back=[pot()],
        actors=[Actor('whisker', 'walk', at=(150, 1475), to=WP, move=(0.6, 2.4), then='sit', look=(0.8, 0.3), eye=0.9, smile=1), T(look=ease_look((0.9, 0.4), (-0.8, 0), 0.6, 1.2), smile=1.2, tilt=giggle(0.08, 6))])
EP.shot('mangoes', lines=['t2', 'w2'], pre=0.1, gap=0.4, post=0.5, **NOPUD, cam=move((500, 1330, 2.1), (490, 1330, 2.25)), props_back=[pot()],
        actors=[WH(look=TO_R, eye=0.8, smile=1.1), T(look=TO_L, eye=1.15, smile=1.3, paw_raise=lambda tl, d: 0.5 + 0.4 * math.sin(tl * 7))])
EP.shot('checks', lines=['n2'], pre=0.6, post=0.4, card='Every morning', music='calm', **NOPUD, sfx=[(8.4, 'wahwah')], cam=move((620, 1345, 2.6), (640, 1350, 3.0)), props_back=[pot(leaves=fr(0, 1, 0.18, 0.4))],
        actors=[T(look=(0.9, 0.35), head_dx=6, brows=fr(-0.2, 0.7, 0.5, 0.8), smile=fr(1, -0.8, 0.45, 0.8))])
EP.shot('stopped', lines=['t3'], pre=0.2, post=0.3, **NOPUD, cam=ct(1.9, 2.3), props_back=[pot(leaves=1)], actors=[T(look=ease_look((0.8, 0.3), (-0.6, 0.3), 1.4, 2.2), eye=0.9, **SAD)])
EP.shot('under', lines=['w3'], pre=0.6, post=1.2, music='reveal', cam=fixed(*WIDE), **NOPUD, fade=True, props_back=[('ep10_veil', 0, 0, 1)], props_front=[('ep10_under', 0, 0, 1, dict(g=fr(0.16, 0.8)))],
        actors=[Actor('tiger', 'sit', at=(292, 1120), scale=2.0, look=(0.8, 0.5), brows=-0.3, eye=1.1)])
EP.shot('digs', lines=['n3'], pre=0.5, post=0.5, card='Day five', music='tension', fade=True, **NOPUD, sfx=[(7.0, 'slide_up')], cam=move((590, 1335, 2.2), (630, 1350, 2.7)),
        props_back=[pot(leaves=1, dug=fr(0, 1, 0.4, 0.6), lift=fr(0, 1, 0.72, 0.86))],
        actors=[T(look=ease_look((-0.7, 0.1), (0.9, 0.5), 1.6, 2.6), head_dx=8, head_dy=6, brows=0.4,
                  paw_raise=lambda tl, d: (0.35 + 0.65 * abs(math.sin(tl * 6.5))) if 0.4 < tl / d < 0.86 else 0.0)])
EP.shot('droop', lines=['n4'], pre=0.3, post=0.5, music='sad', **EVE, cam=move((640, 1352, 2.7), (650, 1350, 3.0)), props_back=[pot(leaves=1, dug=1, lift=1, droop=fr(0, 1, 0.1, 0.6), pale=fr(0, 1, 0.2, 0.8))],
        actors=[T(look=(0.9, 0.3), eye=1.0, head_dy=5, **SAD)])

# ---- I'm not cross
EP.shot('broke_it', lines=['t4'], pre=0.2, post=0.4, **EVE, cam=ct(1.9, 2.4), props_back=[pot(**BROKEN)], props_front=[tear('tiger', TP), tear('tiger', TP, side=-1, a=ease(0, 1, 4, 5))],
        actors=[T(look=ease_look((-0.8, -0.1), (0.3, 0.7), 4.0, 5.0), head_dx=shaky(1.5), **SAD)])
EP.shot('come_here', lines=['w4', 't5'], pre=0.2, gap=0.5, post=0.3, **EVE, cam=two(2.1, 2.3), props_back=[pot(**BROKEN)], props_front=[tear('tiger', TP)],
        actors=[WH(look=TO_R, eye=0.9, brows=-0.8, smile=0.3, head_dx=ease(0, 14, 0.5, 2)), T(look=ease_look((0, 0.8), (-0.8, 0), 3.6, 4.4), eye=0.9, **SAD)])
EP.shot('not_cross', lines=['w5'], pre=0.3, post=0.4, **EVE, cam=cw(1.8, 2.2), props_back=[pot(**BROKEN)], actors=[WH(look=TO_R, eye=0.85, brows=-0.7, smile=ease(0, 0.8, 5, 7), tilt=0.08)])
EP.shot('when_small', lines=['w6'], pre=0.3, post=0.3, music='wise', **EVE, cam=two(2.15, 2.35), props_back=[pot(**BROKEN)],
        actors=[WH(look=ease_look((0.8, 0), (-0.2, -0.5), 2.5, 3.5), eye=0.8, smile=0.7), T(look=TO_L, eye=1, brows=-0.7, smile=ease(-1, 0.3, 5, 8))])
EP.shot('sitting_still', lines=['t6', 'w7'], pre=0.1, gap=0.4, post=0.4, **EVE, cam=cw(1.8, 2.1), props_back=[pot(**BROKEN)], actors=[WH(look=TO_R, eye=0.8, brows=-0.3, smile=1)])
EP.shot('soil_back', lines=['t7', 'w8'], pre=0.3, gap=0.4, post=0.6, music='calm', **EVE, cam=move((520, 1330, 2.0), (520, 1330, 2.15)),
        props_back=[pot(leaves=1, droop=1, pale=1, dug=ease(1, 0, 1.0, 2.6), lift=ease(1, 0, 0.8, 2.2), wet=ease(0, 1, 4.0, 5.4))],
        props_front=[('ep10_drops', POT[0] + 22, POT[1] - 92, 1.2, dict(show=lambda tl, d: 1 if 3.4 < tl < 5.4 else 0))],
        actors=[WH(look=TO_R, eye=0.8, smile=0.9), T(look=ease_look((0.9, 0.4), (-0.8, 0), 5.2, 6), brows=-0.4, smile=ease(-0.5, 0.6, 5, 7), paw_raise=lambda tl, d: 0.5 + 0.12 * math.sin(tl * 20) if tl < 2.6 else 0)])
EP.shot('on_his_paws', lines=['n5'], pre=0.4, post=0.4, music='playful', **NOPUD, rays=0.3, fade=True, cam=move((500, 1330, 2.0), (510, 1335, 2.2)), props_back=[pot(leaves=1, droop=1, pale=0.9, wet=0.6)],
        actors=[WH(look=(0.8, 0.2), eye=0.7, smile=0.8), T(look=lambda tl, d: (0.9, 0.3) if int(tl * 1.2) % 2 else (-0.4, -0.3), brows=0.4, tilt=giggle(0.05, 10), head_dx=shaky(1.2))])
EP.shot('tiger_asks', lines=['t8'], pre=0.2, post=2.0, **NOPUD, rays=0.3, cam=ct(1.8, 2.3), props_back=[pot(leaves=1, droop=1, pale=0.9, wet=0.6)],
        actors=[T(look=ease_look((0.2, 0.9), EYES, 2.0, 2.8), brows=-0.4, smile=0.6, tilt=ease(0, 0.14, 2.6, 4))])
EP.shot('lifted', lines=['n6'], pre=0.6, post=0.6, card='Day four', music='reveal', **NOPUD, rays=0.35, cam=move((630, 1350, 2.7), (650, 1350, 3.1)), sfx=[(7.4, 'sparkle')],
        props_back=[pot(leaves=1, droop=fr(1, 0.05, 0.12, 0.4), pale=fr(0.9, 0.0, 0.12, 0.5), wet=0.4, red=fr(0, 1, 0.52, 0.72))], actors=[T(look=(0.9, 0.2), eye=1.1, brows=-0.5, smile=fr(-0.4, 1.1, 0.4, 0.8), head_dx=6)])
EP.shot('you_stayed', lines=['t9'], pre=0.3, post=0.9, **NOPUD, rays=0.4, cam=ct(1.9, 2.3, dx=30), props_back=[pot(leaves=1, droop=0.05, red=1, wet=0.3)], props_front=[tear('tiger', TP, a=ease(0, 1, 1.5, 2.3))],
        actors=[T(look=(0.9, 0.2), eye=0.9, brows=-0.7, smile=1, head_dx=ease(0, 12, 0.5, 2))])

# ---- a year
TL_CAM = (600, 1270, 2.0)
EP.shot('seasons', lines=['n7'], pre=0.6, post=0.7, fade=True, music='calm', **EVE, rays=0.35, cam=move(TL_CAM, (610, 1240, 1.8)), props_back=[tree(fr(0.08, 1.0, 0.05, 0.9))],
        actors=[Actor('tiger', 'sit', at=(530, 1450), scale=fr(depth_scale(1450), BIG(1450), 0.2, 0.9), look=(0.7, -0.6), smile=0.9)])
MW, MSCALE = (770, 1722), depth_scale(1716) * 0.92


def hops(tl, d):
    ph = tl % 1.7
    h = math.sin(math.pi * ph / 0.75) * 92 if ph < 0.75 else 0
    return (MW[0], MW[1] - h)

T_WALL = (520, 1735)
EP.shot('mithu', lines=['mi1'], pre=1.7, post=0.3, card='One year later', music='playful', fade=True, **NOPUD, cam=move((690, 1530, 1.8), (700, 1540, 2.0)), props_back=[WALL, tree(1.0)],
        actors=[Actor('tiger', 'sit', at=T_WALL, scale=BIG(1735), look=(0.8, 0), smile=0.3, brows=-0.4),
                Path('mithu', 'sit', lambda tl, d: hops(tl, d) if tl < 1.7 else MW, scale=MSCALE, look=lambda tl, d: (0, -0.8) if tl < 1.7 else (-0.7, 0), brows=lambda tl, d: 0.8 if tl < 5 else -1.0, smile=-1.5, eye=0.95)])
EP.shot('with_me', lines=['t10'], pre=0.2, post=0.4, **NOPUD, cam=close('tiger', T_WALL, 1.8, 2.1, BIG(1735)), props_back=[WALL, tree(1.0)],
        actors=[Actor('tiger', 'sit', at=T_WALL, scale=BIG(1735), look=TO_R, eye=0.9, brows=-0.4, smile=0.9, tilt=0.1)])
MT, TT = (400, 1462), (560, 1452)
EP.shot('nearly_lost', lines=['t11'], pre=0.5, post=0.4, music='wise', fade=True, **NOPUD, rays=0.4, cam=move((560, 1260, 1.9), (490, 1320, 2.2)), props_back=[tree(1.0)],
        actors=[Actor('mithu', 'sit', at=MT, look=ease_look((0.6, -0.9), (0.8, -0.1), 3, 4), eye=1.1), Actor('tiger', 'sit', at=TT, scale=BIG(1452), look=ease_look((0.6, -0.7), (-0.7, 0.2), 2, 3), smile=0.6, brows=-0.4)])
EP.shot('under2', lines=['mi2'], pre=0.5, post=1.0, music='reveal', cam=fixed(*WIDE), fade=True, **NOPUD, props_back=[('ep10_veil', 0, 0, 1)], props_front=[('ep10_under', 0, 0, 1, dict(g=1.0, big=fr(0.25, 1.0, 0.0, 0.7)))],
        actors=[Actor('tiger', 'sit', at=(290, 1130), scale=2.1, look=(0.8, 0.5), smile=0.8), Actor('mithu', 'sit', at=(695, 1110), scale=1.9, look=(-0.8, 0.6), eye=1.1, smile=0.4)])
EP.shot('sit_with_you', lines=['t12'], pre=0.3, post=0.8, music='home', fade=True, **NOPUD, rays=0.45, cam=move((480, 1320, 2.1), (490, 1310, 2.3)), props_back=[tree(1.0)],
        actors=[Actor('mithu', 'sit', at=MT, look=TO_R, eye=1, smile=ease(0, 1.1, 1, 3), tilt=0.1), Actor('tiger', 'sit', at=TT, scale=BIG(1452), look=TO_L, eye=0.8, smile=1)])


def last_jump(tl, d):
    k = clamp((tl - 0.9) / 0.9)
    top = (WALLXY[0] + 80, WALLXY[1] - 158)
    return (lerp(MW[0], top[0], k), lerp(MW[1], top[1], k) - math.sin(math.pi * k) * 70)


EP.shot('did_it', lines=['mi3'], pre=2.0, post=4.2, card='And one day...', fade=True, **NOPUD, rays=0.4, sfx=[(1.8, 'tada')], cam=move((690, 1510, 1.7), (690, 1480, 1.5), 3, 7), props_back=[WALL, tree(1.0)],
        actors=[Actor('tiger', 'sit', at=T_WALL, scale=BIG(1735), look=(0.8, -0.4), smile=ease(0.3, 1.4, 1.8, 2.3), tilt=lambda tl, d: 0.07 * math.sin(tl * 7) if tl > 2 else 0),
                Path('mithu', 'sit', last_jump, scale=MSCALE, look=ease_look((0, -0.6), (-0.7, 0.2), 1.9, 2.3), smile=ease(0, 1.4, 1.8, 2.2), paw_raise=lambda tl, d: 0.6 + 0.3 * math.sin(tl * 8) if tl > 2 else 0)])
story_end(EP, 'mi3')
EP.shot('end', lines=['w9'], pre=0.8, post=3.5, **EVE, music='wise', cam=move((540, 1240, 1.6), (540, 1225, 1.72)), props_back=[tree(1.0)],
        actors=[Actor('whisker', 'sit', at=WP, look=EYES, eye=0.8, smile=0.9), Actor('tiger', 'curl', at=(545, 1466), scale=BIG(1452), eye=0.0, smile=0.8)])

# time passes or the place changes here: dip to black instead of a hard cut
soften(EP, 'found')

# the 2:59 download copy: fewer waiting days; the pulled shoot and the heart talk stay
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('mangoes', 'stopped', 'under', 'droop', 'tiger_asks'),
               hold={'did_it': 2.5, 'end': 2.0})
