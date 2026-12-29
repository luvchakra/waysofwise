"""Maths pictures for the older levels (Intermediate and Advanced, num11 on): number lines, graphs, triangles, bars,
balances, wheels... plus a few story props (van, kite, mystery box, sale sign, freezer).

Two ways to use them:
  1. Big, in the middle of the glow: the 'maths' set (num/lesson.py teach()) draws one of FIGS inside
     x 160..864, y 430..960. fig(ctx, k, **params): k 0..1 is how far the newest part has been drawn.
  2. Small, in a sum card's picture row (num/quiz.py picture_row): ('tri', 1, '3 m,4 m,?') and friends, added to PICS.
Everything with words stays inside the Reels text area (production/safe-zones.json)."""
import math
import cairo
from .art import setc, ellipse, fill_stroke, rad_grad, lin_grad, poly
from .sets import smooth, lerp, PROPS
from . import scisets, quiz as Q
from .kirana import _text, _rr, peanut, glow, LINE

X0, X1, Y0, Y1 = 170, 854, 440, 950
CX, CY = 512, 695
CREAM, GOLD, GREEN, BLUE, PINK, ORANGE = '#fff3d6', '#ffd34a', '#9cf08a', '#7fd0ff', '#ff9fb0', '#ffab5e'


def label(ctx, txt, x, y, size=42, col=CREAM, a=1.0, anchor='c'):
    _text(ctx, txt, x, y, size, col, a, font='Kalam', bold=True, anchor=anchor, outline='#2a1608', ow=max(5, size * 0.14))


def line(ctx, pts, col=CREAM, w=6, k=1.0, dash=None, a=1.0):
    """A polyline drawn up to share k of its length."""
    if k <= 0.001 or len(pts) < 2:
        return
    seg = [math.dist(p, q) for p, q in zip(pts, pts[1:])]
    left = sum(seg) * min(1, k)
    ctx.move_to(*pts[0])
    for (p, q), s in zip(zip(pts, pts[1:]), seg):
        if left <= 0:
            break
        f = min(1, left / max(s, 1e-6))
        ctx.line_to(p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)
        left -= s
    setc(ctx, col, a)
    ctx.set_line_width(w)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_dash(dash or [])
    ctx.stroke()
    ctx.set_dash([])


def dot(ctx, x, y, r=13, col=GOLD):
    ellipse(ctx, x, y, max(0.1, r), max(0.1, r))
    fill_stroke(ctx, col, 4, LINE)


def arrow_head(ctx, x, y, ang, s=18, col=CREAM):
    poly(ctx, [(x + math.cos(ang) * s, y + math.sin(ang) * s), (x + math.cos(ang + 2.4) * s, y + math.sin(ang + 2.4) * s),
               (x + math.cos(ang - 2.4) * s, y + math.sin(ang - 2.4) * s)])
    setc(ctx, col)
    ctx.fill()


# ---------------------------------------------------------------- number line
def numline(ctx, k, lo=-5, hi=5, hops=(), marks=(), step=1, names=None, inf=False):
    """A number line lo..hi. hops: [(a, b), ...] arcs drawn in turn (the last one with k); marks: [(value, text)]."""
    y = 760
    xs = lambda v: X0 + 30 + (v - lo) / (hi - lo) * (X1 - X0 - 60)
    line(ctx, [(X0, y), (X1, y)], CREAM, 7)
    arrow_head(ctx, X1, y, 0)
    if not inf:
        arrow_head(ctx, X0, y, math.pi)
    n = int(round((hi - lo) / step))
    for i in range(n + 1):
        v = lo + i * step
        x = xs(v)
        big = abs(v) < 1e-9
        line(ctx, [(x, y - (22 if big else 14)), (x, y + (22 if big else 14))], GOLD if big else CREAM, 6 if big else 5)
        t = (names or {}).get(v, str(int(v)) if float(v).is_integer() else str(v))
        label(ctx, t.replace('-', '−'), x, y + 56, 40 if n <= 12 else 32, GOLD if big else (BLUE if v < 0 else CREAM))
    if inf:
        label(ctx, '∞', X1 - 6, y - 60, 80, GOLD)
    for i, (a, b) in enumerate(hops):
        kk = k if i == len(hops) - 1 else 1
        xa, xb = xs(a), xs(b)
        h = min(190, 60 + abs(xb - xa) * 0.4)
        pts = [(lerp(xa, xb, u / 24), y - 22 - math.sin(u / 24 * math.pi) * h) for u in range(25)]
        line(ctx, pts, ORANGE if b < a else GREEN, 8, kk)
        if kk > 0.95:
            arrow_head(ctx, xb, y - 30, math.pi / 2, 17, ORANGE if b < a else GREEN)
    for v, t in marks:
        x = xs(v)
        dot(ctx, x, y, 15 * smooth(k * 1.4), PINK)
        if t:
            label(ctx, t, min(max(x, X0 + 60), X1 - 60), y - 84 - 0 * len(t), 46, PINK, smooth(k * 1.4))


def tracks(ctx, k, a=4, b=6, upto=12, la='samosa van', lb='kulfi van', meet=None):
    """Two rows of days 1..upto: every a-th day marked on the top row, every b-th on the bottom one."""
    n = upto
    w = (X1 - X0) / n
    for r, (step, name, col, y) in enumerate(((a, la, ORANGE, 590), (b, lb, BLUE, 800))):
        label(ctx, name, CX, y - 84, 44, col)
        for i in range(1, n + 1):
            x = X0 + (i - 0.5) * w
            on = i % step == 0 and i <= k * n + 0.01
            _rr(ctx, x - w * 0.44, y - 38, w * 0.88, 76, 10)
            setc(ctx, col if on else (1, 1, 1, 0.12))
            ctx.fill_preserve()
            both = meet == i and k > 0.95
            setc(ctx, GOLD if both else (0, 0, 0, 0.5))
            ctx.set_line_width(9 if both else 3)
            ctx.stroke()
            _text(ctx, str(i), x, y, min(36, w * 0.6), '#2a1608' if on else CREAM, 1.0, font='Inter', bold=True)


# ---------------------------------------------------------------- things in rows
def grid(ctx, k, rows=3, cols=4, extra=0, kind='peanut'):
    """rows x cols things in neat rows; extra: leftovers in one more row, in pink rings (they don't fit)."""
    n = max(cols, extra)
    s = min(120, (X1 - X0) / n, (Y1 - Y0) / (rows + (1 if extra else 0)))
    tot = rows + (1 if extra else 0)
    y0 = CY - (tot - 1) * s / 2
    cnt, show = 0, k * (rows * cols + extra) + 0.01
    for r in range(tot):
        for c in range(cols if r < rows else extra):
            cnt += 1
            if cnt > show:
                return
            x, y = CX + (c - (cols - 1) / 2) * s, y0 + r * s
            if r == rows:
                ellipse(ctx, x, y, s * 0.44, s * 0.44)
                setc(ctx, PINK)
                ctx.set_line_width(5)
                ctx.stroke()
            if kind == 'dot':
                dot(ctx, x, y, s * 0.3)
            else:
                Q.PICS[kind](ctx, x, y, s / 90, None)


def cups(ctx, k, rows=((2, 1),), names=('milk', 'water')):
    """Mixing by ratio: each row is (cups of the first, cups of the second)."""
    h = min(170, (Y1 - Y0) / len(rows))
    y0 = CY + 40 - (len(rows) - 1) * h / 2
    for r, (a, b) in enumerate(rows):
        kk = smooth(k * 1.3) if r == len(rows) - 1 else 1
        n = a + b
        s = min(1.25, (X1 - X0) / (n * 86 + 60), h / 150)
        x = CX - (n * 86 + 40) * s / 2 + 43 * s
        for i in range(n):
            if i == a:
                x += 40 * s
            cup(ctx, x, y0 + r * h, s * kk, '#fffaf0' if i < a else '#6fc3ee')
            x += 86 * s
    label(ctx, names[0], CX - 130, Y0 + 60, 44, CREAM)
    label(ctx, names[1], CX + 130, Y0 + 60, 44, BLUE)


def cup(ctx, x, y, s=1.0, fill='#fffaf0'):
    if s < 0.02:
        return
    poly(ctx, [(x - 32 * s, y - 34 * s), (x + 32 * s, y - 34 * s), (x + 23 * s, y + 38 * s), (x - 23 * s, y + 38 * s)])
    setc(ctx, (1, 1, 1, 0.22))
    ctx.fill()
    poly(ctx, [(x - 30 * s, y - 20 * s), (x + 30 * s, y - 20 * s), (x + 23 * s, y + 38 * s), (x - 23 * s, y + 38 * s)])
    setc(ctx, fill)
    ctx.fill()
    poly(ctx, [(x - 32 * s, y - 34 * s), (x + 32 * s, y - 34 * s), (x + 23 * s, y + 38 * s), (x - 23 * s, y + 38 * s)])
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()


def strips(ctx, k, rows=()):
    """Price bars for percentages: rows [(share kept 0..1, text on it, text beside)], one under another."""
    h = 120
    y0 = CY - (len(rows) - 1) * (h + 40) / 2
    for r, (share, inside, right) in enumerate(rows):
        kk = smooth(k) if r == len(rows) - 1 else 1
        y = y0 + r * (h + 40)
        W = X1 - X0
        _rr(ctx, X0, y - h / 2, W, h, 16)
        setc(ctx, (1, 1, 1, 0.12))
        ctx.fill_preserve()
        setc(ctx, (1, 1, 1, 0.5))
        ctx.set_line_width(4)
        ctx.set_dash([14, 10])
        ctx.stroke()
        ctx.set_dash([])
        w = W * lerp(1, share, kk)
        _rr(ctx, X0, y - h / 2, w, h, 16)
        fill_stroke(ctx, (GREEN, GOLD, ORANGE, PINK)[r % 4], 5, LINE)
        _text(ctx, inside, X0 + w / 2, y, 46 if w > 200 else 36, '#2a1608', 1.0, font='Kalam', bold=True)
        if right and kk > 0.6 and share < 0.8:
            label(ctx, right, (X0 + w + X1) / 2, y, 42, CREAM)


def bars(ctx, k, vals=(), names=(), avg=None, cols=None, level=0.0, top=None):
    """Bars with their values; avg draws a dashed line; level 0..1 pours the tall bars into the short ones."""
    n = len(vals)
    top = top or max(vals)
    w = min(130, (X1 - X0) / n * 0.72)
    gap = (X1 - X0) / n
    H_ = 400
    base = 910
    for i, v in enumerate(vals):
        x = X0 + gap * (i + 0.5)
        vv = lerp(v, avg if avg is not None else v, smooth(level * k) if level else 0)
        h = H_ * vv / top * (smooth(k * 1.2) if not level and avg is None else 1)
        if h > 1:
            ctx.rectangle(x - w / 2, base - h, w, h)
            fill_stroke(ctx, cols[i] if cols else (ORANGE, BLUE, GREEN, PINK, GOLD)[i % 5], 4, LINE)
        label(ctx, f'{vv:.0f}', x, base - h - 32, 44)
        if names:
            label(ctx, names[i], x, base + 36, 36)
    line(ctx, [(X0, base), (X1, base)], CREAM, 6)
    if avg is not None:
        y = base - H_ * avg / top
        line(ctx, [(X0, y), (X1, y)], GOLD, 6, k, dash=[18, 12])


def stairs(ctx, k, vals=(), flip=False):
    """Growing steps: one column of blocks per day. flip: the same stairs upside down on top (first + last pairs)."""
    n = len(vals)
    tot = vals[0] + vals[-1] if flip else max(vals)
    w = (X1 - X0) / n
    u = 440 / tot
    base = 920
    for i, v in enumerate(vals):
        x = X0 + i * w
        kk = 1 if flip else smooth(min(1, max(0, k * n - i)))
        ctx.rectangle(x + 2, base - v * u * kk, w - 4, v * u * kk)
        if kk > 0.01:
            fill_stroke(ctx, ORANGE, 3, LINE)
            if v * u > 30 and kk > 0.9:
                _text(ctx, str(v), x + w / 2, base - v * u / 2, min(40, w * 0.55), '#2a1608', font='Inter', bold=True)
        if flip:
            v2, off = vals[n - 1 - i], (1 - smooth(k)) * -140
            y2 = base - v * u - v2 * u + off
            ctx.rectangle(x + 2, y2, w - 4, v2 * u)
            setc(ctx, BLUE, smooth(k * 1.5))
            ctx.fill()
            if v2 * u > 30 and k > 0.5:
                _text(ctx, str(v2), x + w / 2, y2 + v2 * u / 2, min(40, w * 0.55), '#10283a', font='Inter', bold=True)


# ---------------------------------------------------------------- shapes
def garden(ctx, k, w=5, h=3, unit='m', cells=False, fence=True):
    """A w x h garden: the fence is drawn round it by k; cells: the squares inside are counted out by k."""
    u = min(500 / w, 380 / h)
    x, y = CX - w * u / 2, CY - h * u / 2 - 6
    ctx.rectangle(x, y, w * u, h * u)
    setc(ctx, '#5b8f3c')
    ctx.fill()
    if cells:
        for i in range(int(w * h * min(1, k * 1.1) + 0.01)):
            r, c = divmod(i, w)
            ctx.rectangle(x + c * u + 4, y + r * u + 4, u - 8, u - 8)
            setc(ctx, '#a5e06a' if (r + c) % 2 else '#86cb52')
            ctx.fill()
            _text(ctx, str(i + 1), x + (c + 0.5) * u, y + (r + 0.5) * u, u * 0.4, '#1c3a10', font='Inter', bold=True)
    line(ctx, [(x, y), (x + w * u, y), (x + w * u, y + h * u), (x, y + h * u), (x, y)], '#e0a45a', 14,
         (k if fence and not cells else 1))
    label(ctx, f'{w} {unit}', CX, y - 40, 46)
    label(ctx, f'{w} {unit}', CX, y + h * u + 42, 46)
    label(ctx, f'{h} {unit}', x - 56, CY, 46)
    label(ctx, f'{h} {unit}', x + w * u + 56, CY, 46)


def angle(ctx, k, deg=60, rest=None, text=None, rest_text=None, right=False):
    """An angle at the middle of a straight line; rest: also mark what is left of the 180 degrees."""
    ox, oy, r = CX, 860, 330
    line(ctx, [(X0, oy), (X1, oy)], CREAM, 9)
    a = math.radians(deg) * smooth(k * 1.2)
    ex, ey = ox + math.cos(a) * r, oy - math.sin(a) * r
    if rest:
        ctx.move_to(ox, oy)
        ctx.arc(ox, oy, 150, math.pi, 2 * math.pi - a)
        ctx.close_path()
        setc(ctx, BLUE, 0.55)
        ctx.fill()
        label(ctx, rest_text or f'{180 - deg}°', ox + math.cos(math.radians(deg) + (math.pi - math.radians(deg)) / 2) * 215,
              oy - math.sin(math.radians(deg) + (math.pi - math.radians(deg)) / 2) * 215, 56, BLUE)
    if right:
        ctx.rectangle(ox, oy - 90, 90, 90)
        setc(ctx, ORANGE, 0.7)
        ctx.fill()
    else:
        ctx.move_to(ox, oy)
        ctx.arc_negative(ox, oy, 150, 0, -a)
        ctx.close_path()
        setc(ctx, ORANGE, 0.7)
        ctx.fill()
    line(ctx, [(ox, oy), (ex, ey)], CREAM, 9)
    dot(ctx, ox, oy, 14)
    label(ctx, text or f'{deg}°', ox + math.cos(math.radians(deg) / 2) * 225, oy - math.sin(math.radians(deg) / 2) * 200, 58, ORANGE)


def triangle(ctx, k, angles=('90°', '60°', '?'), tear=0.0):
    """A triangle with its three angles. tear 0..1 (times k): the corners slide down into one straight line."""
    A, B, C = (260, 900 - 90 * bool(tear)), (770, 900 - 90 * bool(tear)), (260, 500)
    P = [A, B, C]
    cols = (ORANGE, BLUE, GREEN)
    t = smooth(tear * k)
    poly(ctx, P)
    setc(ctx, (1, 1, 1, 0.12))
    ctx.fill()
    # each corner's wedge, and where it goes when the corners are lined up
    ang = []
    for i in range(3):
        p, q, r = P[i], P[(i + 1) % 3], P[(i + 2) % 3]
        a1, a2 = math.atan2(q[1] - p[1], q[0] - p[0]), math.atan2(r[1] - p[1], r[0] - p[0])
        d = (a2 - a1) % (2 * math.pi)
        if d > math.pi:
            a1, d = a2, 2 * math.pi - d
        ang.append((a1, d))
    acc = math.pi
    for i in range(3):
        a1, d = ang[i]
        x, y = lerp(P[i][0], CX, t), lerp(P[i][1], 945, t)
        s = lerp(a1, acc, t)
        ctx.move_to(x, y)
        ctx.arc(x, y, 118, s, s + d)
        ctx.close_path()
        setc(ctx, cols[i], 0.9)
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(4)
        ctx.stroke()
        acc += d
    line(ctx, P + [P[0]], CREAM, 8)
    if t < 0.05:
        for (x, y), s, c in zip(((410, 850), (590, 852), (345, 660)), angles, cols):
            label(ctx, s, x, y, 52, c)


def right_tri(ctx, k, a=3, b=4, c='5', squares=True, unit='', la=None, lb=None):
    """A right-angled triangle with legs a (up) and b (along). squares: a square on each leg, then on the long side."""
    f = 11.6 if squares else 8.2
    u = min(460 / ((a + b + a) if squares else b * 1.6), 500 / ((a + b) if squares else a * 1.35))
    if squares:   # legs' squares hang left and below; the long side's square leans out to the upper right
        x, y = CX - (a + b + a) * u / 2 + a * u, Y0 + (a + a * 0 + b) * u * 0 + 60 + (b) * u
        y = min(y, Y1 - b * u + 40) + 25
    else:
        x, y = CX - b * u / 2, CY + a * u / 2
    A, B, C = (x, y), (x + b * u, y), (x, y - a * u)
    if squares:
        for pts, col, kk, t, n in (
                ([C, A, (A[0] - a * u, A[1]), (C[0] - a * u, C[1])], ORANGE, smooth(k * 3), f'{a * a}', a),
                ([A, B, (B[0], B[1] + b * u), (A[0], A[1] + b * u)], BLUE, smooth(k * 3 - 1), f'{b * b}', b),
                ([B, C, (C[0] + a * u, C[1] - b * u), (B[0] + a * u, B[1] - b * u)], GREEN, smooth(k * 3 - 2), f'{a * a + b * b}', 5)):
            if kk <= 0.01:
                continue
            poly(ctx, pts)
            setc(ctx, col, 0.8 * kk)
            ctx.fill_preserve()
            setc(ctx, LINE, kk)
            ctx.set_line_width(4)
            ctx.stroke()
            label(ctx, t, sum(p[0] for p in pts) / 4, sum(p[1] for p in pts) / 4, 56, CREAM, kk)
    poly(ctx, [A, B, C])
    fill_stroke(ctx, '#fff3d6', 7, LINE)
    ctx.rectangle(A[0], A[1] - 26, 26, 26)
    setc(ctx, '#c0392b')
    ctx.set_line_width(4)
    ctx.stroke()
    if not squares:
        label(ctx, la or f'{a}{unit}', x - 66, y - a * u / 2, 52, ORANGE)
        label(ctx, lb or f'{b}{unit}', x + b * u / 2, y + 48, 52, BLUE)
        label(ctx, c, x + b * u / 2 + 60, y - a * u / 2 - 46, 60, GREEN, smooth(k * 1.4))


def square(ctx, k, side='1 m', diag=None, area=None):
    """A square with its side, area or corner-to-corner line."""
    s = 380
    x, y = CX - s / 2, CY - s / 2
    ctx.rectangle(x, y, s, s)
    ctx.set_source(lin_grad(x, y, x, y + s, [(0, '#6a4a9a'), (1, '#4a3478')]))
    ctx.fill_preserve()
    setc(ctx, CREAM)
    ctx.set_line_width(8)
    ctx.stroke()
    label(ctx, side, CX, y + s + 44, 50)
    label(ctx, side, x - 74, CY, 50)
    if diag:
        line(ctx, [(x, y + s), (x + s, y)], GOLD, 12, smooth(k * 1.2))
        label(ctx, diag, CX + 74, CY + 66, 60, GOLD, smooth(k * 1.5))
    if area:
        label(ctx, area, CX, CY, 64, GREEN, smooth(k * 1.5))


def halves(ctx, k, n=1):
    """A square filled by halves: 1/2, then 1/4, 1/8... n pieces, the last one filling with k."""
    s = 470
    x, y, w, h = CX - s / 2, CY - s / 2, s, s
    ctx.rectangle(x, y, s, s)
    setc(ctx, (1, 1, 1, 0.12))
    ctx.fill_preserve()
    setc(ctx, CREAM)
    ctx.set_line_width(7)
    ctx.stroke()
    for i in range(n):
        kk = smooth(k) if i == n - 1 else 1
        if i % 2 == 0:
            px, py, pw, ph = x, y, w / 2, h
            x, w = x + w / 2, w / 2
        else:
            px, py, pw, ph = x, y, w, h / 2
            y, h = y + h / 2, h / 2
        ctx.rectangle(px, py, pw, ph)
        setc(ctx, (ORANGE, BLUE, GREEN, PINK, GOLD)[i % 5], kk)
        ctx.fill_preserve()
        setc(ctx, LINE, kk)
        ctx.set_line_width(4)
        ctx.stroke()
        if i < 5:
            _text(ctx, f'1/{2 ** (i + 1)}', px + pw / 2, py + ph / 2, max(24, 74 - i * 13), '#2a1608', kk, font='Kalam', bold=True)


def chess(ctx, k, n=8, counts=True):
    """The first n squares of a chessboard (8 a row), each with its grains: 1, 2, 4, 8..."""
    u = (X1 - X0) / 8
    for i in range(64):
        r, c = divmod(i, 8)
        if r > 5:
            break
        ctx.rectangle(X0 + c * u, Y0 + r * u, u, u)
        setc(ctx, '#e9cf9a' if (r + c) % 2 == 0 else '#8a5a32')
        ctx.fill()
        if i + 1 <= n * k + 0.01:
            v = 2 ** i
            t = str(v) if v < 10000 else (f'{v // 1000}K' if v < 10 ** 6 else f'{v // 10 ** 6}M' if v < 10 ** 9 else '…')
            _text(ctx, t, X0 + (c + 0.5) * u, Y0 + (r + 0.5) * u, 38 if len(t) < 3 else 31 if len(t) < 5 else 25,
                  '#2a1608' if (r + c) % 2 == 0 else '#fff3d6', font='Inter', bold=True)


# ---------------------------------------------------------------- balance, coins
def mystery(ctx, x, y, s=1.0, text='x'):
    _rr(ctx, x - 42 * s, y - 42 * s, 84 * s, 84 * s, 8 * s)
    ctx.set_source(lin_grad(x, y - 42 * s, x, y + 42 * s, [(0, '#a46be0'), (1, '#6a35a8')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    ctx.rectangle(x - 8 * s, y - 42 * s, 16 * s, 84 * s)
    setc(ctx, '#ffd34a', 0.45)
    ctx.fill()
    _text(ctx, text, x, y, 62 * s, '#ffffff', font='Yatra One', outline='#3a1560', ow=6 * s)


def balance(ctx, k, left=('x', '2'), right=('7',), tilt=0.0):
    """A balance: 'x' is a mystery box, a number is a weight in kg. tilt > 0: the left side is heavier."""
    a = tilt * smooth(k)
    px, py = CX, 560
    line(ctx, [(CX, 560), (CX, 900)], '#c8915a', 20)
    ctx.rectangle(CX - 130, 890, 260, 34)
    fill_stroke(ctx, '#8a5a32', 5, LINE)
    L, R = (px - 215, py + 60 * a), (px + 215, py - 60 * a)
    line(ctx, [L, R], '#e0b04a', 18)
    dot(ctx, px, py, 20)
    for (x, y), items in ((L, left), (R, right)):
        line(ctx, [(x, y), (x - 105, y + 210)], CREAM, 4)
        line(ctx, [(x, y), (x + 105, y + 210)], CREAM, 4)
        n = len(items)
        s = min(1.0, 220 / (max(1, n) * 92))
        for i, it in enumerate(items):
            ix = x + (i - (n - 1) / 2) * 92 * s
            if it == 'x':
                mystery(ctx, ix, y + 210 - 42 * s, s)
            else:
                Q.weight(ctx, ix, y + 210 - 34 * s, s, f'{it} kg')
        ctx.move_to(x - 125, y + 212)
        ctx.curve_to(x - 80, y + 262, x + 80, y + 262, x + 125, y + 212)
        ctx.close_path()
        fill_stroke(ctx, '#e0b04a', 5, LINE)


def ht(ctx, x, y, s=1.0, side='H'):
    ellipse(ctx, x, y, 44 * s, 44 * s)
    ctx.set_source(rad_grad(x - 12 * s, y - 12 * s, 2, 52 * s, [(0, '#fff1a8'), (1, '#d9a92e')] if side == 'H' else
                            [(0, '#f4f6f8'), (1, '#9aa6b2')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    _text(ctx, side, x, y + 1 * s, 48 * s, '#3a2408', font='Inter', bold=True)


def coins(ctx, k, rows=('HT',), win=None):
    """Rows of coin tosses, e.g. ('HH', 'HT', 'TH', 'TT'); win: the row index to ring in green."""
    n = len(rows)
    h = min(130, 480 / n)
    y0 = CY - (n - 1) * h / 2
    for r, row in enumerate(rows):
        kk = smooth(min(1, max(0, k * n - r)))
        m = len(row)
        for i, c in enumerate(row):
            if kk > 0.02:
                x = CX + (i - (m - 1) / 2) * 120
                if c == '?':
                    label(ctx, '?', x, y0 + r * h, 90, GOLD, kk)
                else:
                    ht(ctx, x, y0 + r * h, h / 118 * kk, c)
        if win == r and k > 0.95:
            _rr(ctx, CX - m * 60 - 14, y0 + r * h - h * 0.47, m * 120 + 28, h * 0.94, 30)
            setc(ctx, GREEN)
            ctx.set_line_width(8)
            ctx.stroke()


# ---------------------------------------------------------------- graphs
def plane(ctx, k, xr=(0, 7), yr=(0, 100), ystep=20, xname='', yname='', fn=None, pts=(), drop=None, chord=None,
          ball=None, xstep=1):
    """A graph. fn: 'a*x+b' as a python function, drawn by k; pts: [(x, y)]; drop: a point with dotted lines to both
    axes; chord: (x1, x2) a straight line through two points of the curve; ball: x where a cricket ball sits."""
    ox, oy, gw, gh = X0 + 74, 890, X1 - X0 - 100, 385
    sx = lambda v: ox + (v - xr[0]) / (xr[1] - xr[0]) * gw
    sy = lambda v: oy - (v - yr[0]) / (yr[1] - yr[0]) * gh
    v = xr[0]
    while v <= xr[1] + 1e-9:
        line(ctx, [(sx(v), oy), (sx(v), oy - gh)], CREAM, 2, a=0.18)
        label(ctx, f'{v:g}', sx(v), oy + 34, 34)
        v += xstep
    v = yr[0] + ystep
    while v <= yr[1] + 1e-9:
        line(ctx, [(ox, sy(v)), (ox + gw, sy(v))], CREAM, 2, a=0.18)
        label(ctx, f'{v:g}', ox - 14, sy(v), 34, anchor='r')
        v += ystep
    line(ctx, [(ox, oy - gh - 20), (ox, oy), (ox + gw + 20, oy)], CREAM, 6)
    label(ctx, yname, ox + 20, oy - gh - 38, 36, BLUE, anchor='l')
    label(ctx, xname, ox + gw / 2, oy + 74, 36, BLUE)
    if fn:
        cur = [(xr[0] + (xr[1] - xr[0]) * i / 60, 0) for i in range(61)]
        cur = [(x, fn(x)) for x, _ in cur if yr[0] - 1e-6 <= fn(x) <= yr[1] + 1e-6]
        line(ctx, [(sx(x), sy(y)) for x, y in cur], GOLD, 9, k if not (chord or drop or ball is not None) else 1)
    if chord:
        a, b = chord
        m = (fn(b) - fn(a)) / (b - a)
        lo, hi = max(xr[0], a - 1.2), min(xr[1], b + 0.9)
        P = [(x, fn(a) + m * (x - a)) for x in (lo, hi)]
        line(ctx, [(sx(x), sy(max(yr[0], min(yr[1] * 1.04, y)))) for x, y in P], PINK, 8, k)
        for x in chord:
            dot(ctx, sx(x), sy(fn(x)), 13, PINK)
    if drop:
        x, y = drop
        line(ctx, [(sx(x), oy), (sx(x), sy(y)), (ox, sy(y))], GREEN, 6, k, dash=[14, 11])
        dot(ctx, sx(x), sy(y), 15, GREEN)
    for x, y in pts:
        dot(ctx, sx(x), sy(y), 14)
    if ball is not None:
        x = lerp(ball[0], ball[1], smooth(k)) if isinstance(ball, tuple) else ball
        cricket_ball(ctx, sx(x), sy(fn(x)), 1.0)


def cricket_ball(ctx, x, y, s=1.0):
    ellipse(ctx, x, y, 26 * s, 26 * s)
    ctx.set_source(rad_grad(x - 8 * s, y - 8 * s, 2, 30 * s, [(0, '#ff6a5a'), (1, '#a81e1a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    ctx.move_to(x - 5 * s, y - 25 * s)
    ctx.curve_to(x + 8 * s, y - 8 * s, x + 8 * s, y + 8 * s, x - 5 * s, y + 25 * s)
    setc(ctx, '#ffffff')
    ctx.set_line_width(3 * s)
    ctx.stroke()


def sight(ctx, k, deg=45, base='8 m', height='?', shadow=False, tower=False):
    """Looking up at the top of the neem tree: the angle, how far away, how tall. shadow: a stick's shadow beside it."""
    oy = 890
    if shadow:   # a stick and a tree, each with its shadow; base = (stick shadow, tree shadow), height = (stick, tree)
        for x, w, h, tb, th, tree in ((250, 110, 60, base[0], height[0], False), (700, 330, 290, base[1], height[1], True)):
            line(ctx, [(x, oy), (x - w * (0.75 if not tree else 1), oy)], '#7a5a90', 16)
            if tree:
                neem(ctx, x, oy, h)
            else:
                line(ctx, [(x, oy), (x, oy - h)], '#e0a45a', 14)
            line(ctx, [(x - w * (0.75 if not tree else 1), oy), (x, oy - h)], GOLD, 4, k, dash=[12, 9])
            label(ctx, tb, x - w * 0.42, oy + 44, 42, BLUE)
            label(ctx, th, x + (86 if tree else 58), oy - h / 2 - (0 if tree else 30), 46, ORANGE)
        line(ctx, [(X0, oy), (X1, oy)], CREAM, 6)
        return
    b = 430 if deg <= 45 else 250
    h = b * math.tan(math.radians(deg))
    x1 = 690 if tower else 740
    x0 = x1 - b
    line(ctx, [(X0, oy), (X1, oy)], CREAM, 7)
    (temple if tower else neem)(ctx, x1, oy, h)
    ctx.move_to(x0, oy)
    ctx.arc_negative(x0, oy, 90, 0, -math.radians(deg))
    ctx.close_path()
    setc(ctx, ORANGE, 0.8)
    ctx.fill()
    line(ctx, [(x0, oy), (x1, oy - h)], GOLD, 6, smooth(k * 1.2), dash=[16, 10])
    dot(ctx, x0, oy, 13)
    label(ctx, f'{deg}°', x0 + 140, oy - 42 - (deg > 45) * 26, 50, ORANGE)
    label(ctx, base, (x0 + x1) / 2, oy + 44, 50, BLUE)
    label(ctx, height, x1 + (112 if tower else 76), oy - h * 0.42, 54, GREEN)


def temple(ctx, x, y, h):
    """A temple tower, h tall, with a flag."""
    poly(ctx, [(x - 60, y), (x - 60, y - h * 0.3), (x - 44, y - h * 0.62), (x, y - h * 0.92), (x + 44, y - h * 0.62), (x + 60, y - h * 0.3), (x + 60, y)])
    fill_stroke(ctx, '#e8a25a', 5, LINE)
    for f, w in ((0.3, 58), (0.46, 51), (0.62, 43), (0.76, 24)):
        line(ctx, [(x - w, y - h * f), (x + w, y - h * f)], '#a8622a', 5)
    ctx.rectangle(x - 20, y - 74, 40, 74)
    fill_stroke(ctx, '#4a2a18', 4, LINE)
    line(ctx, [(x, y - h * 0.9), (x, y - h)], LINE, 5)
    poly(ctx, [(x, y - h), (x + 34, y - h + 11), (x, y - h + 22)])
    fill_stroke(ctx, '#ff7a2a', 3, LINE)


def neem(ctx, x, y, h):
    line(ctx, [(x, y), (x, y - h * 0.7)], '#7a4a2a', 24)
    for dx, dy, r in ((0, 0.8, 0.2), (-0.16, 0.66, 0.15), (0.16, 0.66, 0.15), (0, 0.62, 0.17)):
        ellipse(ctx, x + dx * h, y - dy * h, r * h, r * h)
        fill_stroke(ctx, '#57a63d', 4, '#2c5a1e')


def wheel(ctx, k, deg=90, frm=0, R='10 m', height=None, wave=False, slow=1.0):
    """A mela wheel: one seat goes from frm to deg degrees; height: its height above the centre line is labelled.
    wave: its height is drawn out beside the wheel as the wave it makes (slow: times longer to turn, see teach())."""
    r = 165 if wave else 215
    cx, cy = (X0 + r + 20, CY) if wave else (CX, CY)
    a = math.radians(lerp(frm, deg, smooth(k)))
    line(ctx, [(X0, cy), (X1, cy)], CREAM, 3, dash=[10, 10], a=0.6)
    ellipse(ctx, cx, cy, r, r)
    setc(ctx, '#e8574a')
    ctx.set_line_width(12)
    ctx.stroke()
    for i in range(8):
        b = i * math.pi / 4 + a
        line(ctx, [(cx, cy), (cx + math.cos(b) * r, cy - math.sin(b) * r)], CREAM, 4, a=0.45)
    x, y = cx + math.cos(a) * r, cy - math.sin(a) * r
    line(ctx, [(cx, cy), (x, y)], GOLD, 9)
    if abs(y - cy) > 4:
        line(ctx, [(x, y), (x, cy)], GREEN, 9)
    dot(ctx, cx, cy, 14)
    dot(ctx, x, y, 24, BLUE)
    if height:
        label(ctx, height, min(X1 - 70, max(x, cx) + 84), (y + cy) / 2, 52, GREEN)
    if R and not wave:
        label(ctx, R, cx + math.cos(a) * r * 0.5 - 66, cy - math.sin(a) * r * 0.5 - 26, 46, GOLD)
    if wave:
        x0 = cx + r + 30
        span = X1 - x0
        n = max(2, int(60 * abs(math.degrees(a) - frm) / 360))
        pts = [(x0 + span * i / 60, cy - math.sin(math.radians(frm + 6 * i)) * r) for i in range(min(n, 60) + 1)]
        line(ctx, pts, BLUE, 9)
        if pts:
            line(ctx, [(x, y), pts[-1]], CREAM, 3, dash=[8, 8], a=0.7)
            dot(ctx, *pts[-1], 14, BLUE)


def words(ctx, k, rows=(), size=64, cols=None):
    """Lines of working, one under another, the last one arriving with k."""
    n = len(rows)
    h = min(120, 500 / max(1, n))
    for i, t in enumerate(rows):
        a = smooth(k * 1.6) if i == n - 1 else 1
        s = size
        ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(s)
        while ctx.text_extents(t).x_advance > X1 - X0 and s > 34:
            s -= 2
            ctx.set_font_size(s)
        label(ctx, t, CX, CY + (i - (n - 1) / 2) * h, s, (cols or (CREAM,) * n)[i], a)


def magic(ctx, k, cells='', hide='', ring=(), total=None, size=None):
    """A 3 x 3 number square. cells: nine digits, row by row ('0' = an empty place). hide: digits shown as '?'.
    ring: the places (0..8) of the line being added up, lit one after another by k; total: written beside the square."""
    s = size or 150
    x0, y0 = CX - s * 1.5 - (55 if total else 0), CY - s * 1.5
    _rr(ctx, x0 - 20, y0 - 20, 3 * s + 40, 3 * s + 40, 24)
    fill_stroke(ctx, '#8a5a32', 7, LINE)
    for i, c in enumerate(cells):
        x, y = x0 + (i % 3 + 0.5) * s, y0 + (i // 3 + 0.5) * s
        lit = i in ring and k * len(ring) * 1.2 > list(ring).index(i)
        _rr(ctx, x - s / 2 + 7, y - s / 2 + 7, s - 14, s - 14, 16)
        fill_stroke(ctx, ('#c08a35' if lit else '#5b3a1f') if c == '0' else ('#ffd34a' if lit else '#fff3d6'), 5, LINE)
        if c != '0':
            _text(ctx, '?' if c in hide else c, x, y, s * 0.56, '#c0392b' if c in hide else '#4a2a12', 1, font='Kalam', bold=True)
    if total:
        label(ctx, total, x0 + 3 * s + 88, CY, 76, GOLD, smooth(k * 2 - 1))


FIGS = dict(numline=numline, magic=magic, tracks=tracks, grid=grid, cups=cups, strips=strips, bars=bars, stairs=stairs, garden=garden,
            angle=angle, triangle=triangle, right_tri=right_tri, square=square, halves=halves, chess=chess,
            balance=balance, coins=coins, plane=plane, sight=sight, wheel=wheel, words=words)


def maths_set(ctx, t, fig=None, fig_k=1.0, fig_a=1.0, number='', number_k=1.0, number_y=1062, number_size=78, **kw):
    """Shunya's glow with one big maths picture and a line of working under it (num/lesson.py teach())."""
    glow(ctx, t, houses=0.0)
    if fig:
        ctx.push_group()
        FIGS[fig[0]](ctx, max(0.0, min(1.0, fig_k)), **fig[1])
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(max(0.0, min(1.0, fig_a)))
    if number and number_k > 0.01:
        s = number_size
        ctx.select_font_face('Yatra One', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(s)
        while ctx.text_extents(number).x_advance > 690 and s > 40:
            s -= 2
            ctx.set_font_size(s)
        _text(ctx, number, CX, number_y, s, '#fff4c4', smooth(min(1, number_k)), font='Yatra One', outline='#5a3010', ow=10)


scisets.SETS.update(maths=(maths_set, None))


# ---------------------------------------------------------------- small pictures for the sum card
def _args(a, n):
    p = [v.strip() for v in (a or '').split(',')]
    return p + [''] * (n - len(p))


def p_tri(ctx, x, y, s, a):
    la, lb, lc = _args(a, 3)
    P = [(x - 50 * s, y + 12 * s), (x + 50 * s, y + 12 * s), (x - 50 * s, y - 52 * s)]
    poly(ctx, P)
    fill_stroke(ctx, '#f2a33a', 4 * s, LINE)
    label(ctx, la, x - 92 * s, y - 20 * s, 32 * s)
    label(ctx, lb, x + 2 * s, y + 33 * s, 30 * s)
    label(ctx, lc, x + 48 * s, y - 38 * s, 34 * s, GREEN)


def p_rect(ctx, x, y, s, a):
    lw, lh = _args(a, 2)
    ctx.rectangle(x - 62 * s, y - 50 * s, 124 * s, 60 * s)
    fill_stroke(ctx, '#86cb52', 5 * s, '#8a5a32')
    label(ctx, lw, x, y + 32 * s, 30 * s)
    label(ctx, lh, x + 100 * s, y - 20 * s, 32 * s)


def p_angle(ctx, x, y, s, a):
    d, t1, t2 = _args(a, 3)
    r = math.radians(float(d))
    oy = y + 40 * s
    for a0, a1, col in ((0, -r, ORANGE), (-r, -math.pi, BLUE)):
        if col == BLUE and not t2:
            continue
        ctx.move_to(x, oy)
        ctx.arc_negative(x, oy, 40 * s, a0, a1)
        ctx.close_path()
        setc(ctx, col, 0.8)
        ctx.fill()
    line(ctx, [(x - 110 * s, oy), (x + 110 * s, oy)], CREAM, 6 * s)
    line(ctx, [(x, oy), (x + math.cos(r) * 100 * s, oy - math.sin(r) * 100 * s)], CREAM, 6 * s)
    label(ctx, t1, x + 88 * s, oy - 32 * s, 34 * s, ORANGE)
    if t2:
        label(ctx, t2, x - 66 * s, oy - 44 * s, 38 * s, BLUE)


Q.PICS.update(tri=p_tri, rect=p_rect, angle=p_angle,
              box=lambda c, x, y, s, a: mystery(c, x, y, s * 0.9, a or 'x'),
              ht=lambda c, x, y, s, a: ht(c, x, y, s, a or 'H'),
              cup=lambda c, x, y, s, a: cup(c, x, y, s, {'w': '#6fc3ee', 'c': '#c98a5c'}.get(a, '#fffaf0')),
              ball=lambda c, x, y, s, a: cricket_ball(c, x, y, s * 1.3))
Q.PIC_W.update(tri=230, rect=250, angle=250, box=92, ht=100, cup=80, ball=80)


# ---------------------------------------------------------------- story props
def van(ctx, x, y, s=1.0, t=0.0, col='#f08a2a', text='SAMOSA'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    _rr(ctx, -210, -250, 420, 200, 30)
    fill_stroke(ctx, col, 6, LINE)
    _rr(ctx, -190, -230, 270, 80, 12)
    fill_stroke(ctx, '#fff3d6', 4, LINE)
    _text(ctx, text, -55, -190, 50, '#7a2a12', font='Yatra One')
    _rr(ctx, 105, -230, 85, 86, 14)
    fill_stroke(ctx, '#bfe6f5', 5, LINE)
    for wx in (-120, 125):
        ellipse(ctx, wx, -46, 46, 46)
        fill_stroke(ctx, '#333333', 5, LINE)
        ellipse(ctx, wx, -46, 18, 18)
        fill_stroke(ctx, '#d0d0d0', 3, LINE)
    ellipse(ctx, 200, -90, 12, 14)
    fill_stroke(ctx, '#ffe08a', 3, LINE)
    ctx.restore()


def kite(ctx, x, y, s=1.0, t=0.0, ang=0.0, col='#e8574a', string=None):
    if string:
        ctx.move_to(x, y)
        ctx.curve_to(x + (string[0] - x) * 0.3, y + 200, string[0] - 40, string[1] - 160, *string)
        setc(ctx, '#ffffff', 0.8)
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.save()
    ctx.translate(x, y + math.sin(t * 1.7) * 8)
    ctx.rotate(ang + math.sin(t * 1.3) * 0.05)
    ctx.scale(s, s)
    poly(ctx, [(0, -110), (100, 0), (0, 110), (-100, 0)])
    fill_stroke(ctx, col, 5, LINE)
    poly(ctx, [(0, -110), (100, 0), (0, 0)])
    setc(ctx, '#ffd34a')
    ctx.fill()
    line(ctx, [(0, -110), (0, 110)], '#6e4524', 6)
    line(ctx, [(-100, 0), (100, 0)], '#6e4524', 6)
    poly(ctx, [(0, 104), (34, 150), (-34, 150)])
    fill_stroke(ctx, '#3a9ad9', 4, LINE)
    ctx.restore()


def sale(ctx, x, y, s=1.0, t=0.0, lines=('50% OFF', '+ 50% OFF!')):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.05)
    ctx.scale(s, s)
    for k in (-1, 1):
        line(ctx, [(k * 120, 0), (k * 120, 170)], '#8a5a32', 14)
    _rr(ctx, -190, -110, 380, 200, 18)
    fill_stroke(ctx, '#ffd34a', 7, '#c0392b')
    for i, l in enumerate(lines):
        _text(ctx, l, 0, -52 + i * 86, 66 if len(l) < 9 else 54, '#c0392b', font='Yatra One')
    ctx.restore()


def freezer(ctx, x, y, s=1.0, t=0.0, temp='2', text='KULFI'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    _rr(ctx, -150, -330, 300, 330, 20)
    fill_stroke(ctx, '#dff1f8', 6, LINE)
    _rr(ctx, -160, -352, 320, 44, 14)
    fill_stroke(ctx, '#7fc4e0', 5, LINE)
    _text(ctx, text, 0, -92, 66, '#2a78a0', font='Yatra One')
    _rr(ctx, -106, -280, 212, 120, 14)
    fill_stroke(ctx, '#12242c', 5, LINE)
    _text(ctx, temp.replace('-', '−') + '°', 4, -218, 88, '#7df0ff', font='Inter', bold=True)
    ctx.restore()


def bigbox(ctx, x, y, s=1.0, t=0.0, text='x'):
    mystery(ctx, x, y - 42 * s, s, text)


def rice(ctx, x, y, s=1.0, t=0.0):
    """A heap of rice."""
    ctx.move_to(x - 200 * s, y)
    ctx.curve_to(x - 120 * s, y - 60 * s, x - 60 * s, y - 230 * s, x, y - 230 * s)
    ctx.curve_to(x + 60 * s, y - 230 * s, x + 120 * s, y - 60 * s, x + 200 * s, y)
    ctx.close_path()
    fill_stroke(ctx, '#fbf4e2', 5, LINE)
    for i in range(60):
        u, v = (i * 0.618) % 1, (i * 0.377) % 1
        yy = y - v * 200 * s
        xx = x + (u - 0.5) * 300 * s * (1 - v * 0.8)
        ellipse(ctx, xx, yy, 8 * s, 4 * s)
        setc(ctx, '#d8c79a')
        ctx.fill()


def bigwheel(ctx, x, y, s=1.0, t=0.0):
    """The mela's giant wheel, turning."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in (-1, 1):
        line(ctx, [(0, 0), (k * 150, 330)], '#8a5a32', 18)
    for r in (250, 225):
        ellipse(ctx, 0, 0, r, r)
        setc(ctx, '#e8574a')
        ctx.set_line_width(10)
        ctx.stroke()
    for i in range(8):
        a = i * math.pi / 4 + (0 if s >= 1.2 else t * 0.3)   # (the big one in num28 is stuck)
        px, py = math.cos(a) * 238, math.sin(a) * 238
        line(ctx, [(0, 0), (px, py)], '#ffd34a', 7)
        _rr(ctx, px - 28, py, 56, 42, 10)
        fill_stroke(ctx, ('#3a9ad9', '#4fb35a', '#f2c230', '#c95bc2')[i % 4], 4, LINE)
    dot(ctx, 0, 0, 24)
    ctx.restore()


def ananta(ctx, x, y, s=1.0, t=0.0, mouth=0.0, smile=0.8, eye_open=1.0):
    """Ananta: the endless loop, Shunya's big sister, with a face in each half of her twist."""
    ctx.save()
    ctx.translate(x, y + math.sin(t * 1.4) * 10)
    ctx.scale(s, s)
    ctx.set_source(rad_grad(0, 0, 20, 330, [(0, (0.75, 0.9, 1, 0.5)), (1, (0.5, 0.7, 1, 0))]))
    ctx.arc(0, 0, 330, 0, 6.3)
    ctx.fill()
    pts = [(190 * math.cos(a) / (1 + math.sin(a) ** 2) * 1.15, 235 * math.sin(a) * math.cos(a) / (1 + math.sin(a) ** 2) * 1.15)
           for a in (i * math.pi / 60 for i in range(121))]
    for w, col in ((74, LINE), (62, '#5aa8f0'), (26, '#bfe4ff')):
        line(ctx, pts, col, w)
    for k in range(3):   # sparks running along the loop for ever
        p = pts[int((t * 26 + k * 40) % 120)]
        ellipse(ctx, p[0], p[1], 9, 9)
        setc(ctx, '#ffffff')
        ctx.fill()
    blink = max(0.12, eye_open)
    for k in (-1, 1):
        ellipse(ctx, k * 118, -8, 21, 26 * blink)
        fill_stroke(ctx, '#ffffff', 4, LINE)
        if blink > 0.5:
            ellipse(ctx, k * 118, -4, 11, 14)
            setc(ctx, '#2a1a10')
            ctx.fill()
    m = 4 + 26 * mouth
    ellipse(ctx, 0, 12, 24, m) if mouth > 0.08 else ctx.arc(0, -4, 24, 0.3, math.pi - 0.3)
    if mouth > 0.08:
        fill_stroke(ctx, '#7a2030', 4, LINE)
    else:
        setc(ctx, LINE)
        ctx.set_line_width(6)
        ctx.stroke()
    ctx.restore()


def patch(ctx, x, y, s=1.0, t=0.0, closed=0.0):
    """Gilli's little garden with its fence: only two sides fenced, or (closed) all four."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    P = [(-200, 0), (170, 0), (240, 130), (-250, 130)]
    poly(ctx, P)
    fill_stroke(ctx, '#7a4a2a', 5, LINE)
    for r in range(3):
        for c in range(5):
            px, py = -170 + c * 80 - r * 12, 30 + r * 38
            for k in (-1, 0, 1):
                ellipse(ctx, px + k * 10, py - 16 - (k == 0) * 8, 9, 13)
                fill_stroke(ctx, '#57b63d', 2.5, '#2c5a1e')
    sides = [(P[0], P[1]), (P[1], P[2])] + ([(P[2], P[3]), (P[3], P[0])] if closed > 0.5 else [])
    for a, b in sides:
        n = max(3, int(math.dist(a, b) / 42))
        for h in (-34, -14):
            line(ctx, [(a[0], a[1] + h), (b[0], b[1] + h)], '#e0a45a', 8)
        for i in range(n + 1):
            u = i / n
            fx, fy = lerp(a[0], b[0], u), lerp(a[1], b[1], u)
            ctx.rectangle(fx - 6, fy - 52, 12, 56)
            fill_stroke(ctx, '#e9bd7a', 2.5, LINE)
    ctx.restore()


def goat(ctx, x, y, s=1.0, t=0.0):
    """A hungry goat, facing left, chewing."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for lx in (-70, -40, 50, 80):   # legs, joined to the body
        ctx.rectangle(lx - 9, -90, 18, 90)
        fill_stroke(ctx, '#e9e2d4', 4, LINE)
        ctx.rectangle(lx - 9, -14, 18, 14)
        setc(ctx, '#4a3a2e')
        ctx.fill()
    ctx.move_to(100, -150)   # tail
    ctx.curve_to(130, -190, 140, -170, 118, -140)
    ctx.close_path()
    fill_stroke(ctx, '#e9e2d4', 4, LINE)
    ellipse(ctx, 5, -130, 112, 62)
    fill_stroke(ctx, '#f6f1e6', 5, LINE)
    ellipse(ctx, 40, -145, 36, 24)
    setc(ctx, '#b98a5a')
    ctx.fill()
    poly(ctx, [(-100, -170), (-62, -120), (-96, -232), (-140, -214)])
    fill_stroke(ctx, '#f6f1e6', 4, LINE)
    for k in (0, 1):   # horns
        ctx.move_to(-104 + k * 16, -262)
        ctx.curve_to(-96 + k * 16, -300, -70 + k * 16, -310, -58 + k * 16, -296)
        setc(ctx, LINE)
        ctx.set_line_width(13)
        ctx.stroke_preserve()
        setc(ctx, '#a89880')
        ctx.set_line_width(7)
        ctx.stroke()
    ellipse(ctx, -126, -232, 48, 38)
    fill_stroke(ctx, '#f6f1e6', 5, LINE)
    ellipse(ctx, -160, -216 + 3 * math.sin(t * 9), 26, 20)
    fill_stroke(ctx, '#f0dcd0', 4, LINE)
    ellipse(ctx, -76, -236, 26, 11)   # ear
    fill_stroke(ctx, '#e0cdb8', 4, LINE)
    ellipse(ctx, -132, -244, 9, 11)
    fill_stroke(ctx, '#ffffff', 3, LINE)
    ellipse(ctx, -134, -243, 4.5, 6)
    setc(ctx, LINE)
    ctx.fill()
    ctx.move_to(-150, -198)   # beard
    ctx.curve_to(-152, -176, -146, -166, -140, -160)
    ctx.curve_to(-134, -172, -134, -186, -136, -198)
    ctx.close_path()
    fill_stroke(ctx, '#e9e2d4', 3, LINE)
    ctx.restore()


def window(ctx, x, y, s=1.0, t=0.0):
    """Noor's square window, on the lane's wall. (x, y) = its middle."""
    a = 170 * s
    ctx.rectangle(x - a - 16, y - a - 16, 2 * a + 32, 2 * a + 32)
    fill_stroke(ctx, '#8a5a32', 6, LINE)
    ctx.rectangle(x - a, y - a, 2 * a, 2 * a)
    fill_stroke(ctx, '#35507a', 5, LINE)
    line(ctx, [(x - a, y), (x + a, y)], '#8a5a32', 12)
    line(ctx, [(x, y - a), (x, y + a)], '#8a5a32', 12)
    line(ctx, [(x - a, y + a), (x + a, y - a)], '#2a2a2a', 4)
    for i in range(9):   # the string of lights she wants, corner to corner
        u = (i + 0.5) / 9
        ellipse(ctx, x - a + 2 * a * u, y + a - 2 * a * u + 8, 11, 13)
        fill_stroke(ctx, ('#ffd34a', '#ff7a6a', '#9cf08a', '#7fd0ff')[(i + int(t * 2)) % 4], 3, LINE)


def auto(ctx, x, y, s=1.0, t=0.0):
    """An auto rickshaw, black and yellow, facing left. (x, y) = the ground under it."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-150, -50)   # body
    ctx.curve_to(-170, -120, -140, -150, -110, -160)
    ctx.line_to(-70, -290)
    ctx.line_to(120, -290)
    ctx.curve_to(170, -285, 180, -200, 178, -50)
    ctx.close_path()
    fill_stroke(ctx, '#f2c230', 6, LINE)
    ctx.move_to(-78, -270)   # the black hood
    ctx.curve_to(-60, -330, 130, -330, 170, -270)
    ctx.line_to(176, -240)
    ctx.line_to(-88, -240)
    ctx.close_path()
    fill_stroke(ctx, '#2b2b2b', 5, LINE)
    poly(ctx, [(-104, -160), (-82, -232), (-20, -232), (-20, -160)])
    fill_stroke(ctx, '#bfe6f5', 4, LINE)
    _rr(ctx, 4, -230, 130, 130, 14)
    fill_stroke(ctx, '#4a3426', 4, LINE)
    _rr(ctx, 14, -140, 110, 44, 10)
    fill_stroke(ctx, '#c0392b', 4, LINE)
    ellipse(ctx, -148, -108, 15, 18)
    fill_stroke(ctx, '#fff6c0', 4, LINE)
    for wx in (-112, 118):
        ellipse(ctx, wx, -40, 40, 40)
        fill_stroke(ctx, '#2b2b2b', 5, LINE)
        ellipse(ctx, wx, -40, 16, 16)
        fill_stroke(ctx, '#d0d0d0', 3, LINE)
    ctx.restore()


def pickles(ctx, x, y, s=1.0, t=0.0):
    """Dadi's three pickle jars, drying in the sun on a low table. (x, y) = the ground under it."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in (-120, 104):
        ctx.rectangle(k, -80, 18, 80)
        fill_stroke(ctx, '#8a5a32', 4, LINE)
    ctx.rectangle(-160, -100, 320, 26)
    fill_stroke(ctx, '#b07a4a', 5, LINE)
    for k, col in ((-100, '#c9601e'), (0, '#a8b02a'), (100, '#c0392b')):
        _rr(ctx, k - 40, -200, 80, 100, 16)
        fill_stroke(ctx, '#e9f4f0', 4, LINE)
        _rr(ctx, k - 34, -166, 68, 60, 12)
        setc(ctx, col)
        ctx.fill()
        _rr(ctx, k - 36, -222, 72, 26, 8)
        fill_stroke(ctx, '#f6f1e6', 4, LINE)
    ctx.restore()


def tilebox(ctx, x, y, s=1.0, t=0.0, cells='000000000', lid=0.0):
    """Dadi's old wooden box on a stool: nine places for number tiles on its front. lid 0..1 opens it, and light comes out.
    (x, y) = the ground under the stool."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for sx in (-120, 104):   # the stool
        ctx.rectangle(sx, -150, 18, 150)
        fill_stroke(ctx, '#6e4526', 5, LINE)
    _rr(ctx, -165, -175, 330, 32, 10)
    fill_stroke(ctx, '#8a5a32', 5, LINE)
    if lid > 0.01:
        ctx.set_source(rad_grad(0, -470, 10, 260, [(0, (1, 0.91, 0.63, 0.85 * lid)), (1, (1, 0.91, 0.63, 0))]))
        ctx.rectangle(-270, -740, 540, 540)
        ctx.fill()
    ctx.save()   # the lid turns up on its back edge
    ctx.translate(0, -465 - 46 * lid)
    _rr(ctx, -150, -34 - 30 * lid, 300, 40 + 34 * lid, 14)
    fill_stroke(ctx, '#a86c3a', 6, LINE)
    ctx.restore()
    _rr(ctx, -140, -465, 280, 292, 14)
    fill_stroke(ctx, '#8a5a32', 6, LINE)
    for i, c in enumerate(cells):
        cx, cy = -82 + (i % 3) * 82, -402 + (i // 3) * 84
        _rr(ctx, cx - 36, cy - 37, 72, 74, 9)
        fill_stroke(ctx, '#4a2d18' if c == '0' else '#fff3d6', 4, LINE)
        if c != '0':
            _text(ctx, c, cx, cy, 48, '#4a2a12', 1, font='Kalam', bold=True)
    ctx.restore()


def _prop(fn):
    return lambda ctx, x, y, sc, t=0.0, **kw: fn(ctx, x, y, sc, t, **kw)


PROPS.update(tilebox=_prop(tilebox), van=_prop(van), kite=_prop(kite), sale=_prop(sale), freezer=_prop(freezer), mysterybox=_prop(bigbox),
             riceheap=_prop(rice), patch=_prop(patch), goat=_prop(goat), window=_prop(window), auto=_prop(auto), pickles=_prop(pickles), bigwheel=_prop(bigwheel),
             cricketball=lambda ctx, x, y, sc, t=0.0: cricket_ball(ctx, x, y, sc))


def rope(ctx, x, y, s=1.0):
    """Dadi's old rope, coiled, with a knot at every equal part."""
    for k in range(3):
        for w, col in ((17, LINE), (11, '#d9b06a')):
            ellipse(ctx, x, y + (k * 9 - 9) * s, 58 * s, 40 * s)
            setc(ctx, col)
            ctx.set_line_width(w * s)
            ctx.stroke()
    for i in range(7):
        a = i * math.tau / 7
        ellipse(ctx, x + math.cos(a) * 58 * s, y + 9 * s + math.sin(a) * 40 * s, 9 * s, 9 * s)
        fill_stroke(ctx, '#c0392b', 3 * s, LINE)


Q._people.HOLDS.update(rope=Q._hold_pic(rope, 34, 1.1), cball=Q._hold_pic(cricket_ball, 22, 0.9),
                       cup=Q._hold_pic(lambda c, x, y, s: cup(c, x, y, s, '#c98a5c'), 30, 0.9),
                       xbox=Q._hold_pic(lambda c, x, y, s: mystery(c, x, y, s), 44, 1.1))
