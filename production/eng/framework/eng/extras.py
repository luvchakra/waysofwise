"""Extra props for The Ways of English, Season 1 episodes 2-10 (Shabdpur Junction).

Registered in PROPS, so a story uses them in props_back / props_front like the toy train:
  ('poster', x, y, scale, dict(lines=[...], title='...', holes=..., hi=..., pics=..., eaten=...))
  ('umbrella', x, y, scale, dict(open=0..1, col='#f08a24'))
  ('tiffin', x, y, scale, dict(lid_text=',', open=0..1))
  ('ticket', x, y, scale, dict(word='NOUN', ang=0.0))
x, y is the poster's top-left corner for 'poster' (like the notice), and the bottom centre for the others.
A story that shows its own notice text uses ('poster', ...) at NOTICE_AT with notice_on=False on the set.

Poster lines: '[]' marks a word Chompu bit out (a torn hole), '[word]' a word written back in, in red pencil.
pics: small paintings on the poster ('sheep', 'goat', 'train', 'cat'), drawn in a row under the text;
eaten: how many of them (from the right) have been bitten out.
"""
import math, random
import cairo
from .art import setc, ellipse, fill_stroke, lin_grad, LINE
from . import scisets
from .sets import PROPS

INK = '#22304a'
RED = '#c8302a'
PAPER = '#fbf6e6'
NOTICE_AT = (640, 1240)   # top-left of the notice paper on the platform's notice stand (SPOT['notice'] + 40)


def _hole(ctx, x, y, w, h, seed):
    """A goat-bite hole: a ragged dark gap with a torn paper edge."""
    r = random.Random(seed)
    n = 14
    pts = []
    for k in range(n):
        a = 2 * math.pi * k / n
        rr = 1.0 + r.uniform(-0.18, 0.14)
        pts.append((x + w / 2 + math.cos(a) * w / 2 * rr, y + math.sin(a) * h / 2 * rr))
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    setc(ctx, '#5a3a22')   # the board shows through
    ctx.fill_preserve()
    setc(ctx, '#d8ccb0')
    ctx.set_line_width(max(2.0, h * 0.08))
    ctx.stroke()


def _line(ctx, txt, x, y, size, col=INK, font='Kalam', seed=0):
    """Draw one poster line word by word, so '[]' becomes a hole and '[word]' a red written-in word."""
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    space = ctx.text_extents('a a').x_advance - ctx.text_extents('aa').x_advance
    cx = x
    for i, w in enumerate(txt.split(' ')):
        if not w:
            continue
        lead, trail = '', ''
        core = w
        if w.startswith('[') and ']' in w:
            core, trail = w[1:w.index(']')], w[w.index(']') + 1:]
            if core == '':
                hw = size * 2.2
                _hole(ctx, cx, y - size * 0.32, hw, size * 0.95, seed * 31 + i)
                cx += hw
                if trail:
                    cx += scisets._text(ctx, trail, cx, y, size, col, font=font, anchor='l', weight=cairo.FONT_WEIGHT_BOLD)
                cx += space
                continue
            cx += scisets._text(ctx, core, cx, y, size, RED, font=font, anchor='l', weight=cairo.FONT_WEIGHT_BOLD)
            if trail:
                cx += scisets._text(ctx, trail, cx, y, size, col, font=font, anchor='l', weight=cairo.FONT_WEIGHT_BOLD)
            cx += space
            continue
        cx += scisets._text(ctx, lead + core, cx, y, size, col, font=font, anchor='l', weight=cairo.FONT_WEIGHT_BOLD)
        cx += space
    return cx - x


def _pic(ctx, kind, x, y, s):
    """A child's painting, about 100*s wide, bottom centre at x, y."""
    lw = 3 * s
    if kind == 'sheep':
        for dx, dy in ((-26, -40), (0, -52), (26, -40), (-14, -28), (14, -28)):
            ellipse(ctx, x + dx * s, y + dy * s, 24 * s, 20 * s)
            fill_stroke(ctx, '#ffffff', lw, LINE)
        ellipse(ctx, x + 40 * s, y - 50 * s, 13 * s, 16 * s)
        fill_stroke(ctx, '#2a2a30', lw, LINE)
        for lx in (-18, 16):
            ctx.rectangle(x + lx * s, y - 18 * s, 6 * s, 18 * s)
            setc(ctx, '#2a2a30')
            ctx.fill()
    elif kind == 'goat':
        ellipse(ctx, x, y - 40 * s, 36 * s, 22 * s)
        fill_stroke(ctx, '#ffffff', lw, LINE)
        ellipse(ctx, x + 38 * s, y - 62 * s, 14 * s, 17 * s)
        fill_stroke(ctx, '#ffffff', lw, LINE)
        ellipse(ctx, x + 30 * s, y - 76 * s, 6 * s, 11 * s)
        fill_stroke(ctx, '#8a5a32', lw, LINE)
        for lx in (-22, -8, 10, 22):
            ctx.rectangle(x + lx * s, y - 22 * s, 5 * s, 22 * s)
            setc(ctx, '#2a2a30')
            ctx.fill()
    elif kind == 'train':
        ctx.rectangle(x - 46 * s, y - 50 * s, 40 * s, 36 * s)
        fill_stroke(ctx, '#d23a32', lw, LINE)
        ctx.rectangle(x + 2 * s, y - 46 * s, 44 * s, 32 * s)
        fill_stroke(ctx, '#2f8fd0', lw, LINE)
        for wx in (-36, -16, 12, 36):
            ellipse(ctx, x + wx * s, y - 10 * s, 8 * s, 8 * s)
            fill_stroke(ctx, '#2a2a30', lw, LINE)
    elif kind == 'cat':
        ellipse(ctx, x, y - 30 * s, 28 * s, 26 * s)
        fill_stroke(ctx, '#1e1e26', lw, LINE)
        ellipse(ctx, x, y - 66 * s, 20 * s, 18 * s)
        fill_stroke(ctx, '#1e1e26', lw, LINE)
        for ex in (-8, 8):
            ellipse(ctx, x + ex * s, y - 68 * s, 4 * s, 5 * s)
            setc(ctx, '#f6d84a')
            ctx.fill()


def poster(ctx, x0, y0, sc, t=0.0, lines=(), title='', holes=None, hi=None, pics=(), eaten=0, w=340, h=220,
           paper=PAPER, size=None, title_col=RED, board=True, tilt=0.0, a=1.0):
    """A paper poster (or notice) w x h at top-left x0, y0, scaled by sc about that corner."""
    if a <= 0.01:
        return
    ctx.save()
    ctx.translate(x0, y0)
    ctx.rotate(tilt)
    ctx.scale(sc, sc)
    if a < 0.99:
        ctx.push_group()
    if board:
        ctx.rectangle(-16, -16, w + 32, h + 32)
        ctx.set_source(lin_grad(0, 0, w, 0, [(0, '#8a5a32'), (1, '#6a4224')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(4)
        ctx.stroke()
    ctx.rectangle(0, 0, w, h)
    fill_stroke(ctx, paper, 3, LINE)
    for px_ in (20, w - 20):
        ellipse(ctx, px_, 18, 8, 8)
        fill_stroke(ctx, '#d23a32', 2, LINE)
    n = len(lines) + (1 if title else 0)
    text_h = h - (92 if pics else 0)
    size = size or min((text_h - 30) / max(n * 1.5, 3), 30)
    y = 30 + size
    if title:
        scisets._text(ctx, title, w / 2, y, size * 1.15, title_col, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
        y += size * 1.5
    for i, ln in enumerate(lines):
        if hi is not None and i == hi:
            ctx.rectangle(12, y - size * 0.9, w - 24, size * 1.2)
            setc(ctx, '#ffe680', 0.8)
            ctx.fill()
        _line(ctx, ln, 22, y, size, seed=i)
        y += size * 1.45
    if pics:
        k = len(pics)
        ps = min(0.9, (w - 30) / (k * 110))
        for j, kind in enumerate(pics):
            px = w / 2 + (j - (k - 1) / 2) * 110 * ps
            if j >= k - int(eaten):
                _hole(ctx, px - 50 * ps, h - 52 * ps, 100 * ps, 70 * ps, 77 + j)
            else:
                _pic(ctx, kind, px, h - 18, ps)
    if a < 0.99:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)
    ctx.restore()


def umbrella(ctx, x, y, sc, t=0.0, open=1.0, col='#f08a24', ang=0.0):
    """An old orange umbrella; bottom of the handle at x, y. open 0 = furled, 1 = open."""
    s = sc
    lw = 4 * s
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    # shaft and crook handle
    ctx.move_to(0, 0)
    ctx.line_to(0, -300 * s)
    setc(ctx, '#4a3a2a')
    ctx.set_line_width(7 * s)
    ctx.stroke()
    ctx.arc_negative(-16 * s, 0, 16 * s, 0, math.pi)
    ctx.set_line_width(9 * s)
    setc(ctx, '#6a4224')
    ctx.stroke()
    top = -300 * s
    half = (40 + 190 * open) * s
    drop = (230 - 150 * open) * s
    ctx.move_to(0, top - 14 * s)
    ctx.curve_to(half * 0.6, top - 10 * s, half, top + drop * 0.4, half, top + drop)
    nb = 4
    for k in range(nb, -1, -1):   # scalloped edge
        xa = -half + 2 * half * k / nb
        xb = -half + 2 * half * (k - 1) / nb if k > 0 else -half
        if k > 0:
            ctx.curve_to(xa - half / nb * 0.3, top + drop - 22 * s * open, xb + half / nb * 0.3, top + drop - 22 * s * open, xb, top + drop)
    ctx.curve_to(-half, top + drop * 0.4, -half * 0.6, top - 10 * s, 0, top - 14 * s)
    ctx.close_path()
    ctx.set_source(lin_grad(-half, 0, half, 0, [(0, col), (0.5, '#ffb45a'), (1, col)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    for k in range(1, nb):   # ribs
        xr = -half + 2 * half * k / nb
        ctx.move_to(0, top - 12 * s)
        ctx.curve_to(xr * 0.5, top, xr, top + drop * 0.5, xr, top + drop)
        setc(ctx, (0, 0, 0, 0.25))
        ctx.set_line_width(2.5 * s)
        ctx.stroke()
    ellipse(ctx, 0, top - 22 * s, 8 * s, 10 * s)
    fill_stroke(ctx, '#4a3a2a', 2 * s, LINE)
    ctx.restore()


def tiffin(ctx, x, y, sc, t=0.0, lid_text='', open=0.0, tiers=3):
    """A steel tiffin carrier (three stacked tins and a handle); bottom centre at x, y."""
    s = sc
    lw = 3.5 * s
    w, th = 150 * s, 62 * s
    for k in range(tiers):
        yy = y - (k + 1) * th
        ctx.rectangle(x - w / 2, yy, w, th - 4 * s)
        ctx.set_source(lin_grad(x - w / 2, 0, x + w / 2, 0, [(0, '#8d949e'), (0.35, '#e8ecf0'), (0.7, '#b9c0c8'), (1, '#7a818b')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
    lid_y = y - tiers * th - 18 * s - 60 * s * open
    ellipse(ctx, x, lid_y + 10 * s, w / 2 + 6 * s, 16 * s)
    ctx.set_source(lin_grad(x - w / 2, 0, x + w / 2, 0, [(0, '#9aa1aa'), (0.4, '#f2f4f6'), (1, '#8a919a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # handle
    for side in (-1, 1):
        ctx.move_to(x + side * (w / 2 + 6 * s), y - 20 * s)
        ctx.line_to(x + side * (w / 2 + 6 * s), lid_y - 50 * s)
    ctx.move_to(x - w / 2 - 6 * s, lid_y - 50 * s)
    ctx.line_to(x + w / 2 + 6 * s, lid_y - 50 * s)
    setc(ctx, '#6c727a')
    ctx.set_line_width(6 * s)
    ctx.stroke()
    if lid_text:
        # the lid seen from the front: a big chalk mark painted on the top tin
        scisets._text(ctx, lid_text, x, y - tiers * th + th * 0.62, th * (1.4 if len(lid_text) == 1 else 0.6), RED,
                      font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)


def ticket(ctx, x, y, sc, t=0.0, word='', ang=0.0, col='#f6e3b0', a=1.0):
    """An old card railway ticket with one word printed on it; centre at x, y."""
    if a <= 0.01:
        return
    s = sc
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    w, h = 300 * s, 120 * s
    ctx.rectangle(-w / 2, -h / 2, w, h)
    fill_stroke(ctx, col, 3 * s, LINE)
    ctx.rectangle(-w / 2 + 10 * s, -h / 2 + 10 * s, w - 20 * s, h - 20 * s)
    setc(ctx, (0.6, 0.3, 0.1, 0.5))
    ctx.set_line_width(2 * s)
    ctx.stroke()
    scisets._text(ctx, 'SHABDPUR JN.', 0, -h / 2 + 30 * s, 16 * s, '#8a4a22', font='Inter', weight=cairo.FONT_WEIGHT_BOLD)
    scisets._text(ctx, word, 0, h * 0.28, min(44 * s, w * 1.6 / max(len(word), 1)), INK, font='Kalam',
                  weight=cairo.FONT_WEIGHT_BOLD)
    ellipse(ctx, w / 2 - 26 * s, h / 2 - 26 * s, 9 * s, 9 * s)   # the punch hole
    setc(ctx, '#3a2a22')
    ctx.fill()
    ctx.restore()


PROPS['poster'] = lambda ctx, x, y, sc, t=0.0, **k: poster(ctx, x, y, sc, t, **k)
PROPS['umbrella'] = lambda ctx, x, y, sc, t=0.0, **k: umbrella(ctx, x, y, sc, t, **k)
PROPS['tiffin'] = lambda ctx, x, y, sc, t=0.0, **k: tiffin(ctx, x, y, sc, t, **k)
PROPS['ticket'] = lambda ctx, x, y, sc, t=0.0, **k: ticket(ctx, x, y, sc, t, **k)
