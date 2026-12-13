"""Episode 10: Spring Comes, and the Grass Grows by Itself (patience / growing).
Episode-only props live here (mango pot, mango tree, underground cutaway, low brick wall) and are
registered into PROPS under ep10_* names, so nothing in the shared framework changes."""
import random
from whisker.engine import *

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
    nugget_sub="You can't pull something into growing faster. Keep the soil, give it water, and trust the roots.",
    source='Zen poem and Tao Te Ching, chapter 64', tod='morning', rain=False, seed=10)

EP.lines([
    ('n1', 'narrator', 'Behind the tea stall, in a cracked clay pot, someone had spat out a mango seed.'),
    ('n1b', 'narrator', 'One morning, Tiger found a tiny green shoot, curled like a question mark.'),
    ('t1', 'tiger', "Whisker! Something's growing in the pot!"),
    ('w1', 'whisker', 'A mango tree.'),
    ('t2', 'tiger', 'A tree? With mangoes on it? When?'),
    ('w2', 'whisker', 'Oh... some time.'),
    ('n2', 'narrator', 'Every morning, Tiger checked the pot. Two small leaves opened. And then, nothing at all.'),
    ('t3', 'tiger', "It's stopped. It's broken. It's not growing anymore."),
    ('w3', 'whisker', 'It is growing. Just not where you can see.'),
    ('n3', 'narrator', 'On the fifth day, while Whisker napped, Tiger dug around the roots...'),
    ('n3b', 'narrator', 'and pulled the shoot up. Just a little. To help it grow faster.'),
    ('n4', 'narrator', 'By afternoon, the two little leaves had drooped, and gone pale.'),
    ('t4', 'tiger', 'I killed it! I was only trying to help it hurry!'),
    ('w4', 'whisker', 'Push the soil back. Gently. Give it water. Then, do the hardest thing.'),
    ('t5', 'tiger', "What's the hardest thing?"),
    ('w5', 'whisker', 'Nothing.'),
    ('n5', 'narrator', 'Megh carried water from the dripping tap. Then, they left it alone.'),
    ('n6', 'narrator', 'Every day, Tiger wanted to dig, to check, to help. Every day, Tiger sat on paws instead.'),
    ('n6b', 'narrator', 'On the fourth day, the leaves lifted.'),
    ('n6c', 'narrator', "On the tenth, a new leaf appeared. Red, and soft as a kitten's ear."),
    ('n7', 'narrator', 'The rains came and went.'),
    ('n7b', 'narrator', 'Winter came and went.'),
    ('n7c', 'narrator', 'Tiger grew a little bigger. And so, without anyone pulling it, did the tree.'),
    ('m1', 'mithu', "I've practised jumping onto the wall all week, and I still can't do it!"),
    ('n8', 'narrator', 'Tiger said nothing. Tiger just walked Mithu to the tea stall.'),
    ('t6', 'tiger', 'I almost killed this, because I wanted it to hurry.'),
    ('t6b', 'tiger', "It was growing the whole time. Just underneath, where I couldn't see."),
    ('n9', 'narrator', 'Mithu looked at the tree for a long while.'),
    ('n9b', 'narrator', 'Then went back, and jumped at the wall again.'),
    ('w6', 'whisker', 'Sitting quietly, doing nothing, spring comes, and the grass grows by itself.'),
])

POT = (680, 1412)
PS = 1.15
TP, WP, MP = (552, 1446), (418, 1458), (812, 1462)     # Tiger, Whisker, Megh beside the pot
WALLXY = (800, 1650)
WALL = ('ep10_wall', WALLXY[0], WALLXY[1], 1.0)
NOPUD = dict(puddle_on=False)
GROUP = (600, 1330, 2.25)
CLOSE = (650, 1352, 3.1)


def pot(**k):
    return ('ep10_pot', POT[0], POT[1], PS, k)


def tree(grow):
    return ('ep10_tree', POT[0], POT[1], PS, dict(grow=grow))


BIG = lambda y: depth_scale(y) * 1.22      # Tiger, a year older

EP.shot('title', dur=6.2, cam=move((540, 760, 1.02), (560, 1000, 1.12)), music='intro', **NOPUD, rays=0.35,
        props_back=[pot(sprout=0.9), WALL], actors=[Actor('whisker', 'curl', at=S['CARD'])])

EP.shot('seed', lines=['n1', 'n1b'], pre=0.1, gap=0.4, post=0.4, **NOPUD, rays=0.3,
        cam=move((760, 1290, 1.7), CLOSE),
        props_back=[pot(sprout=fr(0.0, 1.0, 0.25, 0.6))],
        actors=[Actor('tiger', 'walk', at=(250, 1470), to=TP, move=(5.4, 8.2), look=(0.9, 0.3), mood='alert')],
        sfx=[(5.5, 'footsteps')])

EP.shot('found', lines=['t1', 'w1', 't2', 'w2'], pre=0.2, gap=0.45, post=0.6, music='playful', **NOPUD, cam=move(GROUP, (590, 1335, 2.4)),
        props_back=[pot()],
        actors=[Actor('whisker', 'walk', at=(150, 1475), to=WP, move=(1.2, 3.6), look=(0.7, 0.3), eye=0.6, smile=0.4),
                Actor('tiger', 'sit', at=TP, look=lambda tl, d: (-0.8, 0) if tl < 2.2 or tl > 5 else (0.9, 0.4),
                      smile=0.9, brows=0.3, mood='alert', tilt=lambda tl, d: 0.1 * math.sin(tl * 2.2))])

EP.shot('checks', lines=['n2'], pre=0.4, post=0.5, card='Every morning', music='calm', **NOPUD, cam=move(CLOSE, (655, 1350, 3.3)),
        props_back=[pot(leaves=fr(0, 1, 0.3, 0.62))],
        actors=[Actor('tiger', 'sit', at=TP, look=(0.9, 0.35), mood='alert', head_dx=6, blink=False,
                      brows=fr(0, 0.8, 0.7, 1.0))])

EP.shot('stopped', lines=['t3'], pre=0.1, post=0.2, **NOPUD, cam=move(GROUP, (585, 1335, 2.45)),
        props_back=[pot(leaves=1)],
        actors=[Actor('whisker', 'sit', at=WP, look=(0.7, 0.2), eye=0.5, smile=0.4),
                Actor('tiger', 'sit', at=TP, look=(-0.8, 0), brows=1.0, mood='alert', fur_spiky=0.5)])

EP.shot('under', lines=['w3'], pre=0.7, post=1.4, music='reveal', cam=fixed(*WIDE), **NOPUD, fade=True,
        props_back=[('ep10_veil', 0, 0, 1)], props_front=[('ep10_under', 0, 0, 1, dict(g=fr(0.16, 0.8)))],
        actors=[Actor('tiger', 'sit', at=(292, 1120), scale=2.0, look=(0.8, 0.5), brows=0.6, mood='alert')])

EP.shot('digs', lines=['n3', 'n3b'], pre=0.4, gap=0.3, post=0.6, card='Day five', music='tension', fade=True, **NOPUD,
        cam=move((600, 1340, 2.3), (640, 1352, 2.9)),
        props_back=[pot(leaves=1, dug=fr(0, 1, 0.3, 0.6), lift=fr(0, 1, 0.68, 0.84))],
        actors=[Actor('whisker', 'curl', at=(400, 1470)),
                Actor('tiger', 'sit', at=(575, 1444), look=(0.9, 0.5), mood='alert', head_dx=8, head_dy=6, brows=0.5,
                      paw_raise=lambda tl, d: (0.35 + 0.65 * abs(math.sin(tl * 6.5))) if 0.28 < tl / d < 0.9 else 0.0)],
        sfx=[(3.4, 'tap'), (4.1, 'tap'), (4.8, 'tap'), (5.5, 'tap')])

EP.shot('droop', lines=['n4'], pre=0.4, post=0.6, music='sad', tod='sunset', **NOPUD, cam=move((650, 1352, 2.9), (655, 1350, 3.3)),
        props_back=[pot(leaves=1, dug=1, lift=1, droop=fr(0, 1, 0.1, 0.6), pale=fr(0, 1, 0.2, 0.8))],
        actors=[Actor('tiger', 'sit', at=TP, look=(0.9, 0.3), mood='alert', brows=-0.6, head_dy=5,
                      eye=1.0, blink=False)])

EP.shot('panic', lines=['t4'], pre=0.2, post=0.5, tod='sunset', **NOPUD, sfx=[(0.1, 'footsteps')],
        cam=move((500, 1640, 1.6), (460, 1650, 1.85)),
        actors=[Actor('whisker', 'curl', at=S['CARD'], eye=fr(0.0, 0.6, 0.1, 0.4), head_lift=fr(0, 0.4, 0.1, 0.4)),
                Actor('tiger', 'run', at=(820, 1560), to=(620, 1775), move=(0, 1.3), look=(-0.8, 0), mood='alert',
                      brows=-0.7, fur_spiky=1)])

EP.shot('hardest', lines=['w4', 't5'], pre=0.4, gap=0.6, post=0.2, music='wise', tod='sunset', **NOPUD,
        cam=move(GROUP, (590, 1335, 2.45)),
        props_back=[pot(leaves=1, dug=1, lift=1, droop=1, pale=1)],
        actors=[Actor('whisker', 'sit', at=WP, look=(0.8, 0.4), eye=0.55, smile=0.2),
                Actor('tiger', 'sit', at=TP, look=(-0.8, 0.1), brows=-0.6, tilt=0.15, head_dy=6)])

EP.shot('nothing', lines=['w5'], pre=0.9, post=1.1, tod='sunset', **NOPUD,
        cam=move(frame_on(WP, 'whisker', zoom=3.0), frame_on(WP, 'whisker', zoom=3.4)),
        props_back=[pot(leaves=1, dug=1, lift=1, droop=1, pale=1)],
        actors=[Actor('whisker', 'sit', at=WP, look=(0.6, 0), eye=0.5, smile=0.6)])

EP.shot('water', lines=['n5'], pre=0.4, post=0.7, music='calm', tod='sunset', **NOPUD,
        cam=move((640, 1345, 2.5), (670, 1345, 2.7)),
        props_back=[pot(leaves=1, droop=1, pale=1, dug=fr(1, 0, 0.05, 0.3), lift=fr(1, 0, 0.05, 0.3), wet=fr(0, 1, 0.55, 0.8))],
        props_front=[('ep10_drops', POT[0] + 22, POT[1] - 92, 1.2, dict(show=lambda tl, d: 1 if 0.45 < tl / d < 0.75 else 0))],
        actors=[Actor('tiger', 'sit', at=(575, 1444), look=(0.9, 0.5), brows=-0.4, head_dx=6, head_dy=5,
                      paw_raise=lambda tl, d: (0.5 + 0.12 * math.sin(tl * 22)) if tl / d < 0.3 else 0.0),
                Actor('megh', 'walk', at=(1000, 1480), to=(795, 1456), move=(0.8, 2.8), then='sit', look=(-0.8, 0.4),
                      eye=0.85)],
        sfx=[(3.2, 'drips')])

EP.shot('sat', lines=['n6'], pre=0.4, post=0.5, **NOPUD, rays=0.3, fade=True, cam=move((600, 1350, 2.5), (590, 1350, 2.3)),
        props_back=[pot(leaves=1, droop=1, pale=0.9, wet=0.6)],
        actors=[Actor('tiger', 'curl', at=(520, 1452), eye=0.9, head_lift=0.35, look=(0.8, 0), face=-1)])

EP.shot('lifted', lines=['n6b'], pre=0.4, post=0.6, card='Day four', music='reveal', **NOPUD, rays=0.35,
        cam=move(CLOSE, (655, 1350, 3.3)),
        props_back=[pot(leaves=1, droop=fr(1, 0.3, 0.2, 0.8), pale=fr(0.9, 0.3, 0.2, 0.9), wet=0.5)],
        actors=[Actor('tiger', 'curl', at=(520, 1452), eye=1.0, head_lift=fr(0.3, 0.7, 0.3, 0.7))])

EP.shot('redleaf', lines=['n6c'], pre=0.4, post=0.9, card='Day ten', **NOPUD, rays=0.4, cam=move((655, 1350, 3.3), (660, 1340, 3.5)),
        props_back=[pot(leaves=1, droop=0.05, pale=0, wet=0.3, red=fr(0, 1, 0.2, 0.7))],
        actors=[Actor('tiger', 'sit', at=TP, look=(0.9, 0.2), smile=fr(0, 1, 0.4, 0.8), mood='alert')])

TL_CAM = (600, 1270, 2.0)
EP.shot('rains', lines=['n7'], pre=0.5, post=0.5, music='calm', tod='dusk', rain=True, wet=1.0, fade=True, **NOPUD,
        cam=fixed(*TL_CAM), props_back=[tree(fr(0.08, 0.36))],
        actors=[Actor('tiger', 'curl', at=(520, 1452), eye=0.8, head_lift=0.3)])
EP.shot('winter', lines=['n7b'], pre=0.5, post=0.5, tod='sunset', fade=True, **NOPUD, rays=0.2,
        cam=fixed(*TL_CAM), props_back=[tree(fr(0.36, 0.64))],
        actors=[Actor('tiger', 'curl', at=(520, 1452), scale=depth_scale(1452) * 1.1),
                Actor('megh', 'curl', at=(400, 1462))])
EP.shot('grew', lines=['n7c'], pre=0.5, post=1.0, music='reveal', fade=True, **NOPUD, rays=0.45,
        cam=move(TL_CAM, (610, 1240, 1.85)), props_back=[tree(fr(0.64, 1.0, 0.0, 0.85))],
        actors=[Actor('tiger', 'sit', at=(530, 1450), scale=BIG(1450), look=(0.7, -0.7), smile=0.8)])

MW = (832, 1716)       # Mithu at the foot of the wall
MSCALE = depth_scale(1716)


def hops(tl, d):
    ph = tl % 1.7
    h = math.sin(math.pi * ph / 0.75) * 92 if ph < 0.75 else 0
    return (MW[0], MW[1] - h)


EP.shot('mithu', lines=['m1'], pre=1.5, post=0.3, card='One year later', music='playful', fade=True, **NOPUD,
        cam=move((820, 1500, 2.0), (810, 1500, 2.15)), props_back=[WALL, tree(1.0)],
        actors=[Actor('tiger', 'walk', at=(380, 1740), to=(640, 1730), move=(0.6, 2.8), scale=BIG(1730),
                      look=(0.8, 0), smile=0.3),
                Path('mithu', 'sit', lambda tl, d: hops(tl, d) if tl < 1.7 else MW, scale=MSCALE,
                     look=lambda tl, d: (0, -0.8) if tl < 1.7 else (-0.7, 0), brows=-0.7, mood='alert',
                     paw_raise=lambda tl, d: 0.8 if tl < 1.7 and (tl % 1.7) < 0.75 else 0)],
        sfx=[(0.75, 'thud')])

EP.shot('walks', lines=['n8'], pre=0.3, post=0.6, music='calm', **NOPUD, rays=0.4,
        cam=move((720, 1500, 1.6), (610, 1250, 1.95), 0.8, 6.0), props_back=[WALL, tree(1.0)],
        actors=[Actor('tiger', 'walk', at=(640, 1730), to=(545, 1452), move=(0.8, 5.2), scale=BIG(1452),
                      look=(0.7, -0.6), smile=0.4),
                Actor('mithu', 'walk', at=(832, 1716), to=(440, 1462), move=(1.2, 6.0), look=(0.7, -0.8), mood='alert')])

EP.shot('almost', lines=['t6'], pre=0.3, post=0.3, music='wise', **NOPUD, rays=0.4, cam=move((560, 1300, 2.2), (550, 1310, 2.4)),
        props_back=[tree(1.0)],
        actors=[Actor('mithu', 'sit', at=(440, 1462), look=(0.7, -0.5), mood='alert'),
                Actor('tiger', 'sit', at=(545, 1452), scale=BIG(1452), look=(-0.7, 0.1), smile=0.4, brows=-0.2)])

EP.shot('under2', lines=['t6b'], pre=0.6, post=1.2, music='reveal', cam=fixed(*WIDE), fade=True, **NOPUD,
        props_back=[('ep10_veil', 0, 0, 1)], props_front=[('ep10_under', 0, 0, 1, dict(g=1.0, big=fr(0.25, 1.0, 0.0, 0.7)))],
        actors=[Actor('tiger', 'sit', at=(275, 1130), scale=2.25, look=(0.8, 0.5), smile=0.6),
                Actor('mithu', 'sit', at=(820, 1110), scale=1.9, look=(-0.8, 0.6), mood='alert')])

EP.shot('looks', lines=['n9'], pre=0.4, post=1.0, music='calm', fade=True, **NOPUD, rays=0.45,
        cam=move((560, 1280, 2.1), (590, 1230, 2.0)), props_back=[tree(1.0)],
        actors=[Actor('mithu', 'sit', at=(440, 1462), look=(0.6, -0.9), mood='alert', tilt=0.12, blink=False),
                Actor('tiger', 'sit', at=(545, 1452), scale=BIG(1452), look=(-0.7, 0.1), eye=0.7, smile=0.6)])


def last_jump(tl, d):
    if tl < 3.4:
        return hops(tl, d)
    k = clamp((tl - 3.4) / 0.9)
    top = (WALLXY[0] + 80, WALLXY[1] - 158)
    return (lerp(MW[0], top[0], k), lerp(MW[1], top[1], k) - math.sin(math.pi * k) * 70)


EP.shot('again', lines=['n9b'], pre=0.4, post=1.3, music='playful', **NOPUD, cam=move((820, 1500, 2.0), (830, 1480, 2.2)),
        props_back=[WALL, tree(1.0)],
        actors=[Path('mithu', 'sit', last_jump, scale=MSCALE, look=(0, -0.6), mood='alert',
                     smile=lambda tl, d: 1.0 if tl > 4.3 else 0.0,
                     paw_raise=lambda tl, d: 0.8 if (tl < 3.4 and (tl % 1.7) < 0.75) or 3.4 <= tl < 4.2 else 0)],
        sfx=[(0.75, 'thud'), (2.45, 'thud'), (4.3, 'bell')])

EP.shot('end', lines=['w6'], pre=1.0, post=3.5, tod='sunset', music='finale', **NOPUD, cam=move((570, 1270, 1.7), (575, 1250, 1.82)),
        props_back=[tree(1.0)],
        actors=[Actor('megh', 'curl', at=(790, 1472), eye=0.0),
                Actor('tiger', 'sit', at=(565, 1452), scale=BIG(1452), look=(0.5, -0.8), eye=0.8, smile=0.7),
                Actor('mithu', 'sit', at=(468, 1466), look=(0.6, -0.8), smile=0.7),
                Actor('whisker', 'curl', at=(350, 1496), eye=0.45, eye_open_r=0.45, smile=0.8, head_lift=0.2)])
