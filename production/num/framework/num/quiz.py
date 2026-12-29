"""The Ways of Numbers: sums for the children to solve (the founder, 2026-12-19).

"give contextual sums for students to solve, wait for 10 secs for them to respond then move on as usual. at the time
of reel download it should appear as waiting for an answer. on website, as soon as child clicks on an option video can
move on telling if answer is right or not, applaud if right with confetti."

One sum in an episode is four shots, made by quiz(EP, ...):
  q<n>       the sum card slides in over Shunya's glow; the narrator reads the sum and the three choices pop in
  q<n>_wait  10 seconds, "Waiting for your answer..." with a ring counting down and a soft tick each second
  q<n>_show  the right choice turns green with a tick (a short "tada")
  then the story's own shot where a character works the sum out loud (written by the story, after quiz()).

The card's text is part of the picture (the same in the captioned and the clean copy), so a downloaded Reel shows
the sum and the countdown on its own. On the website, season.html + quiz.js put tappable buttons exactly over the
three choices (OPT_BOX below, as fractions of the frame; quiz.js has the same numbers): a tap jumps to q<n>_show,
says right or wrong, and a right answer gets applause and confetti. make.py writes each episode's sum times to
out/<id>/quiz.json; they go into num.json as "quiz": [...].

Layout (1080x1920): everything with words sits in the Reels text area and left of the web player's buttons
(x 160..864, y 290..1110: production/safe-zones.json), so captions are switched off in q<n> and q<n>_wait (nocap).
"""
import math
import cairo
from .art import setc, ellipse, fill_stroke, rad_grad, lin_grad, poly
from .sets import smooth, lerp, PROPS
from . import scisets
from .kirana import _text, _rr, peanut, toffee, toffee_packet, glow, TOFFEE_COLS, LINE

W, H = 1080, 1920
X0, X1 = 160, 864                    # words stay inside this (safezone.TEXT_X)
CARD = (130, 282, 894, 1112)         # the card behind the words (x0, y0, x1, y1)
Q_Y = 330                            # first line of the question
PIC_Y = 560                          # the picture row
OPT_Y = (690, 812, 934)              # centres of choices A, B, C
OPT_H = 104
TIMER_Y = 1052
LETTERS = 'ABC'
WAIT = 10.0                          # seconds the children get to answer
# OPT_BOX[i] = (x0, y0, x1, y1) of choice i as fractions of the frame (quiz.js QUIZ_BOX must match)
OPT_BOX = [(X0 / W, (y - OPT_H / 2) / H, X1 / W, (y + OPT_H / 2) / H) for y in OPT_Y]
GREEN, RED = '#46c36a', '#e8574a'


# ---------------------------------------------------------------- little pictures for the sum
def coin(ctx, x, y, s=1.0, label='1'):
    ellipse(ctx, x, y, 34 * s, 34 * s)
    ctx.set_source(rad_grad(x - 10 * s, y - 10 * s, 2, 40 * s, [(0, '#fff1a8'), (1, '#d9a92e')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ellipse(ctx, x, y, 26 * s, 26 * s)
    setc(ctx, (0.55, 0.36, 0.05, 0.5))
    ctx.set_line_width(2 * s)
    ctx.stroke()
    _text(ctx, '₹' + label, x, y + 1 * s, (26 if len(label) < 2 else 21) * s, '#7a4a08', font='Inter', bold=True)


def note(ctx, x, y, s=1.0, label='10'):
    col = {'10': '#c98a5c', '20': '#b9d36a', '50': '#5ec4c9', '100': '#a58bd8', '200': '#f2b04a', '500': '#b8b0a0'}.get(label, '#9fd38a')
    _rr(ctx, x - 62 * s, y - 32 * s, 124 * s, 64 * s, 8 * s)
    setc(ctx, col)
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ellipse(ctx, x + 30 * s, y, 18 * s, 22 * s)
    setc(ctx, (1, 1, 1, 0.35))
    ctx.fill()
    _text(ctx, '₹' + label, x - 14 * s, y + 1 * s, 30 * s, '#2a1a10', font='Inter', bold=True)


def laddoo(ctx, x, y, s=1.0):
    ellipse(ctx, x, y, 30 * s, 30 * s)
    ctx.set_source(rad_grad(x - 10 * s, y - 12 * s, 2, 36 * s, [(0, '#ffd27a'), (1, '#e58a1f')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    for dx, dy in ((-10, -6), (8, -12), (12, 6), (-4, 12), (-14, 6), (2, -1)):
        ellipse(ctx, x + dx * s, y + dy * s, 2.6 * s, 2.6 * s)
        setc(ctx, '#b65f10')
        ctx.fill()


def pencil(ctx, x, y, s=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.5)
    ctx.rectangle(-48 * s, -10 * s, 78 * s, 20 * s)
    fill_stroke(ctx, '#f2c230', 3 * s, LINE)
    poly(ctx, [(30 * s, -10 * s), (52 * s, 0), (30 * s, 10 * s)])
    fill_stroke(ctx, '#f3d9b0', 3 * s, LINE)
    ctx.rectangle(-60 * s, -10 * s, 12 * s, 20 * s)
    fill_stroke(ctx, '#e88a9a', 3 * s, LINE)
    ctx.restore()


def weight(ctx, x, y, s=1.0, label='1 kg'):
    poly(ctx, [(x - 44 * s, y + 34 * s), (x - 30 * s, y - 22 * s), (x + 30 * s, y - 22 * s), (x + 44 * s, y + 34 * s)])
    ctx.set_source(lin_grad(x - 44 * s, 0, x + 44 * s, 0, [(0, '#7d8690'), (0.5, '#c4ccd4'), (1, '#6c747d')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ctx.arc(x, y - 30 * s, 12 * s, math.pi, 2 * math.pi)
    ctx.stroke()
    _text(ctx, label, x, y + 8 * s, (24 if len(label) < 5 else 19) * s, '#1d2228', font='Inter', bold=True)


def roti(ctx, x, y, s=1.0, parts=1, shade=0):
    """A round roti cut into equal parts, `shade` of them coloured in."""
    r = 40 * s
    ellipse(ctx, x, y, r, r)
    ctx.set_source(rad_grad(x, y, 2, r, [(0, '#f6dfa8'), (1, '#d9ab62')]))
    ctx.fill()
    for i in range(shade):
        ctx.move_to(x, y)
        ctx.arc(x, y, r, -math.pi / 2 + i * 2 * math.pi / parts, -math.pi / 2 + (i + 1) * 2 * math.pi / parts)
        ctx.close_path()
        setc(ctx, (0.9, 0.45, 0.2, 0.75))
        ctx.fill()
    ellipse(ctx, x, y, r, r)
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    if parts > 1:
        for i in range(parts):
            a = -math.pi / 2 + i * 2 * math.pi / parts
            ctx.move_to(x, y)
            ctx.line_to(x + r * math.cos(a), y + r * math.sin(a))
        ctx.stroke()


def roti_split(ctx, x, y, s=1.0):
    """A roti torn into a big piece and a small piece: two parts, but not halves."""
    r = 40 * s
    for (a0, a1, dx) in ((-math.pi / 2 + 0.75, -math.pi / 2 + 2 * math.pi, -8), (-math.pi / 2, -math.pi / 2 + 0.75, 14)):
        ctx.move_to(x + dx * s, y)
        ctx.arc(x + dx * s, y, r, a0, a1)
        ctx.close_path()
        ctx.set_source(rad_grad(x, y, 2, r, [(0, '#f6dfa8'), (1, '#d9ab62')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(3 * s)
        ctx.stroke()


def bag(ctx, x, y, s=1.0, label=''):
    poly(ctx, [(x - 38 * s, y - 30 * s), (x + 38 * s, y - 30 * s), (x + 46 * s, y + 38 * s), (x - 46 * s, y + 38 * s)])
    fill_stroke(ctx, '#e2d3ad', 3 * s, LINE)
    poly(ctx, [(x - 38 * s, y - 30 * s), (x - 26 * s, y - 46 * s), (x + 26 * s, y - 46 * s), (x + 38 * s, y - 30 * s)])
    fill_stroke(ctx, '#d1bf92', 3 * s, LINE)
    if label:
        _text(ctx, label, x, y + 6 * s, (24 if len(label) < 6 else 18) * s, '#5a3a1a', font='Inter', bold=True)


# ---- Season 1, episodes 6-10 (shapes, length, time, patterns, data), 2026-12-20
SHAPE_COLS = {'triangle': '#f2a33a', 'square': '#5ec4c9', 'rectangle': '#a58bd8', 'circle': '#e8574a'}


def shape(ctx, x, y, s=1.0, kind='triangle', dots=False):
    """A flat coloured shape; dots=True marks its corners (counting corners)."""
    col = SHAPE_COLS.get(kind, '#9fd38a')
    if kind == 'circle':
        ellipse(ctx, x, y, 34 * s, 34 * s)
        pts = []
    elif kind == 'square':
        pts = [(x - 32 * s, y - 32 * s), (x + 32 * s, y - 32 * s), (x + 32 * s, y + 32 * s), (x - 32 * s, y + 32 * s)]
    elif kind == 'rectangle':
        pts = [(x - 42 * s, y - 26 * s), (x + 42 * s, y - 26 * s), (x + 42 * s, y + 26 * s), (x - 42 * s, y + 26 * s)]
    else:
        pts = [(x, y - 36 * s), (x + 38 * s, y + 30 * s), (x - 38 * s, y + 30 * s)]
    if pts:
        poly(ctx, pts)
    ctx.set_source(lin_grad(x, y - 36 * s, x, y + 36 * s, [(0, mix_hex(col, 0.35)), (1, col)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5 * s)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    if dots:
        for px, py in pts:
            ellipse(ctx, px, py, 7 * s, 7 * s)
            setc(ctx, '#ffffff')
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(2.5 * s)
            ctx.stroke()


def mix_hex(col, k):
    c = col.lstrip('#')
    r, g, b = (int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return (r + (1 - r) * k, g + (1 - g) * k, b + (1 - b) * k, 1.0)


def samosa(ctx, x, y, s=1.0):
    """A golden samosa: a puffy triangle with three corners."""
    pts = [(x, y - 36 * s), (x + 42 * s, y + 30 * s), (x - 42 * s, y + 30 * s)]
    ctx.move_to(*pts[0])
    ctx.curve_to(x + 18 * s, y - 10 * s, x + 30 * s, y + 8 * s, *pts[1])
    ctx.curve_to(x + 14 * s, y + 34 * s, x - 14 * s, y + 34 * s, *pts[2])
    ctx.curve_to(x - 30 * s, y + 8 * s, x - 18 * s, y - 10 * s, *pts[0])
    ctx.close_path()
    ctx.set_source(rad_grad(x - 8 * s, y - 6 * s, 2, 46 * s, [(0, '#ffd98a'), (1, '#d8901f')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.2 * s)
    ctx.stroke()
    setc(ctx, (0.6, 0.35, 0.05, 0.55))   # a crimped fold down the middle
    ctx.set_line_width(2.2 * s)
    ctx.move_to(x, y - 30 * s)
    ctx.line_to(x - 4 * s, y + 26 * s)
    ctx.stroke()


def ruler(ctx, x, y, s=1.0, label='1 m'):
    """A wooden measuring scale with ticks and its length written on it."""
    w, h = 172 * s, 40 * s
    _rr(ctx, x - w / 2, y - h / 2, w, h, 6 * s)
    ctx.set_source(lin_grad(0, y - h / 2, 0, y + h / 2, [(0, '#ffe08a'), (1, '#e0b04a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ctx.set_line_width(2 * s)
    for i in range(11):
        tx = x - w / 2 + 8 * s + i * (w - 16 * s) / 10
        ctx.move_to(tx, y - h / 2)
        ctx.line_to(tx, y - h / 2 + (14 if i % 5 == 0 else 8) * s)
    ctx.stroke()
    _text(ctx, label, x, y + 8 * s, 22 * s, '#5a3a10', font='Inter', bold=True)


def foot(ctx, x, y, s=1.0):
    """A footprint: one step."""
    ellipse(ctx, x, y + 6 * s, 16 * s, 26 * s)
    setc(ctx, '#c98a5c')
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(2.5 * s)
    ctx.stroke()
    for i, (dx, dy, r) in enumerate(((-10, -26, 5.5), (-1, -30, 5), (7, -28, 4.5), (13, -23, 4), (17, -16, 3.5))):
        ellipse(ctx, x + dx * s, y + dy * s, r * s, r * s)
        setc(ctx, '#c98a5c')
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.stroke()


def clock(ctx, x, y, s=1.0, hm='3:00'):
    """A round wall clock showing hm ('H:MM'): short hour hand, long minute hand."""
    h, m = (int(v) for v in hm.split(':'))
    r = 40 * s
    ellipse(ctx, x, y, r, r)
    setc(ctx, '#fff6e0')
    ctx.fill_preserve()
    setc(ctx, '#c0392b')
    ctx.set_line_width(6 * s)
    ctx.stroke()
    setc(ctx, LINE)
    for i in range(12):
        a = i * math.pi / 6
        ctx.move_to(x + math.sin(a) * r * 0.78, y - math.cos(a) * r * 0.78)
        ctx.line_to(x + math.sin(a) * r * 0.9, y - math.cos(a) * r * 0.9)
        ctx.set_line_width((3 if i % 3 == 0 else 1.6) * s)
        ctx.stroke()
    for n, a in ((12, 0), (3, math.pi / 2), (6, math.pi), (9, 3 * math.pi / 2)):
        _text(ctx, str(n), x + math.sin(a) * r * 0.58, y - math.cos(a) * r * 0.58 + 1 * s, 13 * s, '#2a1a10', font='Inter', bold=True)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    am = m / 60 * 2 * math.pi
    ah = ((h % 12) + m / 60) / 12 * 2 * math.pi
    for a, ln, lw in ((ah, 0.48, 5.5), (am, 0.74, 3.5)):
        ctx.move_to(x, y)
        ctx.line_to(x + math.sin(a) * r * ln, y - math.cos(a) * r * ln)
        setc(ctx, LINE)
        ctx.set_line_width(lw * s)
        ctx.stroke()
    ellipse(ctx, x, y, 4 * s, 4 * s)
    setc(ctx, '#c0392b')
    ctx.fill()


FLOWER_COLS = {'r': '#e8574a', 'y': '#f2c230', 'b': '#3a9ad9', 'g': '#4fb35a', 'p': '#c95bc2', 'o': '#f08a2a',
               'w': '#f6f1e6'}


def flower(ctx, x, y, s=1.0, col='r'):
    """A rangoli flower: five round petals around a centre, in one colour."""
    c = FLOWER_COLS.get(col, col)
    for i in range(5):
        a = i * 2 * math.pi / 5 - math.pi / 2
        ellipse(ctx, x + math.cos(a) * 15 * s, y + math.sin(a) * 15 * s, 13 * s, 13 * s)
        setc(ctx, c)
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(2.4 * s)
        ctx.stroke()
    ellipse(ctx, x, y, 9 * s, 9 * s)
    setc(ctx, '#fff3c0' if col != 'y' else '#e8574a')
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.stroke()


def diya(ctx, x, y, s=1.0):
    """A small clay lamp with its flame."""
    ctx.move_to(x - 34 * s, y)
    ctx.curve_to(x - 24 * s, y + 26 * s, x + 24 * s, y + 26 * s, x + 34 * s, y)
    ctx.close_path()
    ctx.set_source(lin_grad(0, y, 0, y + 22 * s, [(0, '#e07a3a'), (1, '#a0461a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ctx.move_to(x, y - 30 * s)
    ctx.curve_to(x + 12 * s, y - 14 * s, x + 8 * s, y - 2 * s, x, y - 2 * s)
    ctx.curve_to(x - 8 * s, y - 2 * s, x - 12 * s, y - 14 * s, x, y - 30 * s)
    ctx.set_source(rad_grad(x, y - 8 * s, 1, 22 * s, [(0, '#fff6b0'), (1, '#f5a623')]))
    ctx.fill()


def tally(ctx, x, y, s=1.0, n=5):
    """Tally marks for n (1..5): four strokes and a fifth across them, like a little gate."""
    n = max(1, min(5, int(n)))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(min(n, 4)):
        tx = x - 27 * s + i * 18 * s
        ctx.move_to(tx, y - 30 * s)
        ctx.line_to(tx, y + 30 * s)
    if n == 5:
        ctx.move_to(x - 38 * s, y + 22 * s)
        ctx.line_to(x + 38 * s, y - 22 * s)
    setc(ctx, '#fff3d6')
    ctx.set_line_width(7 * s)
    ctx.stroke()


PICS = {
    'shape': lambda c, x, y, s, a: shape(c, x, y, s, (a or 'triangle').split('.')[0], a is not None and a.endswith('.dots')),
    'samosa': lambda c, x, y, s, a: samosa(c, x, y, s),
    'ruler': lambda c, x, y, s, a: ruler(c, x, y, s, a or '1 m'),
    'foot': lambda c, x, y, s, a: foot(c, x, y, s),
    'clock': lambda c, x, y, s, a: clock(c, x, y, s, a or '3:00'),
    'flower': lambda c, x, y, s, a: flower(c, x, y, s, a or 'r'),
    'diya': lambda c, x, y, s, a: diya(c, x, y, s),
    'tally': lambda c, x, y, s, a: tally(c, x, y, s, int(a or 5)),
    'coin': lambda c, x, y, s, a: coin(c, x, y, s, a or '1'),
    'note': lambda c, x, y, s, a: note(c, x, y, s, a or '10'),
    'laddoo': lambda c, x, y, s, a: laddoo(c, x, y, s),
    'pencil': lambda c, x, y, s, a: pencil(c, x, y, s),
    'weight': lambda c, x, y, s, a: weight(c, x, y, s, a or '1 kg'),
    'bag': lambda c, x, y, s, a: bag(c, x, y, s, a or ''),
    'peanut': lambda c, x, y, s, a: peanut(c, x, y, s * 1.1),
    'toffee': lambda c, x, y, s, a: toffee(c, x, y, s * 0.95, TOFFEE_COLS[hash(str(x)) % 5]),
    'packet': lambda c, x, y, s, a: toffee_packet(c, x, y + 6 * s, s * 0.75, label=a or '10'),
    'roti_split': lambda c, x, y, s, a: roti_split(c, x, y, s),
    'roti': lambda c, x, y, s, a: roti(c, x, y, s, *(int(v) for v in (a or '1/0').split('/'))),
}
PIC_W = {'note': 132, 'packet': 84, 'pencil': 96, 'weight': 96, 'bag': 100, 'ruler': 184, 'clock': 100, 'foot': 52,
         'flower': 72, 'tally': 92, 'shape': 90, 'samosa': 92, 'diya': 80}


def picture_row(ctx, items, y, a, maxw=X1 - X0 - 20):
    """items: e.g. [('laddoo', 3), '+', ('laddoo', 2)] or [('note', 1, '20'), '−', ('coin', 1, '5')]; a string is a
    sign (+ − × ÷ = ?). Drawn centred on y, shrunk to fit inside X0..X1."""
    if not items or a <= 0.01:
        return
    flat = []
    for it in items:
        if isinstance(it, str):
            flat.append(('sign', it))
        else:
            kind, n = it[0], it[1]
            arg = it[2] if len(it) > 2 else None
            flat += [(kind, arg)] * n
    widths = [(54 if len(a) < 2 else 30 + 30 * len(a)) if k == 'sign' else PIC_W.get(k, 76) for k, a in flat]
    s = min(1.0, maxw / max(1, sum(widths)))
    x = 512 - sum(widths) * s / 2
    ctx.push_group()
    for (k, arg), w in zip(flat, widths):
        cx = x + w * s / 2
        if k == 'sign':
            _text(ctx, arg, cx, y, (58 if len(arg) < 2 else 50) * s, '#ffe9a0', font='Yatra One', outline='#5a3010', ow=6 * s)
        else:
            PICS[k](ctx, cx, y, s, arg)
        x += w * s
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


def _wrap(ctx, text, size, maxw, font='Kalam'):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    lines, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if ctx.text_extents(t).x_advance > maxw and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def quiz_set(ctx, t, q='', opts=('', '', ''), pic=(), cardk=1.0, opt_k=(1, 1, 1), wait=None, reveal=0.0, ans=0, n=1,
             **kw):
    """Shunya's glow with the sum card. card 0..1 slides it in; opt_k per choice 0..1 pops it in; wait = seconds left
    on the countdown (None: no countdown); reveal 0..1 turns the right choice (ans) green and fades the others."""
    glow(ctx, t, houses=0.0)
    if cardk <= 0.01:
        return
    k = smooth(cardk)
    ctx.save()
    ctx.translate(0, (1 - k) * 60)
    ctx.push_group()
    x0, y0, x1, y1 = CARD
    _rr(ctx, x0, y0, x1 - x0, y1 - y0, 34)
    ctx.set_source(lin_grad(0, y0, 0, y1, [(0, (0.17, 0.11, 0.07, 0.92)), (1, (0.12, 0.08, 0.05, 0.92))]))
    ctx.fill_preserve()
    setc(ctx, (1, 0.83, 0.38, 0.9))
    ctx.set_line_width(5)
    ctx.stroke()
    # "SUM TIME" tab
    _rr(ctx, 400, y0 - 34, 280, 64, 30)
    setc(ctx, '#f0a91c')
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    _text(ctx, f'SUM TIME  {n}', 540, y0 - 2, 34, '#3a2008', font='Inter', bold=True)
    # the question
    size = 50
    lines = _wrap(ctx, q, size, X1 - X0 - 20)
    while len(lines) > 3 and size > 38:
        size -= 3
        lines = _wrap(ctx, q, size, X1 - X0 - 20)
    for i, ln in enumerate(lines):
        _text(ctx, ln, 512, Q_Y + 18 + i * size * 1.2, size, '#fff3d6', font='Kalam', bold=True)
    picture_row(ctx, pic, PIC_Y + 14 if len(lines) < 3 else PIC_Y + 22, smooth(min(1, cardk * 1.5 - 0.3)))
    # the choices
    for i, (o, y) in enumerate(zip(opts, OPT_Y)):
        a = smooth(min(1, max(0, opt_k[i] if i < len(opt_k) else 1)))
        if a <= 0.01:
            continue
        right = i == ans
        rv = smooth(reveal)
        fade = 1 - 0.55 * rv if not right else 1
        pop = 1 + 0.08 * math.sin(min(1, a) * math.pi) + (0.04 * math.sin(rv * math.pi) if right else 0)
        ctx.save()
        ctx.translate(512, y)
        ctx.scale(pop, pop)
        ctx.push_group()
        _rr(ctx, X0 - 512, -OPT_H / 2, X1 - X0, OPT_H, OPT_H / 2)
        base = (1, 0.96, 0.86)
        if right and rv > 0:
            g = (0.27, 0.76, 0.42)
            base = tuple(lerp(b, c, rv) for b, c in zip(base, g))
        setc(ctx, base)
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(5)
        ctx.stroke()
        ellipse(ctx, X0 - 512 + 52, 0, 36, 36)
        setc(ctx, '#f0a91c' if not (right and rv > 0.5) else '#ffffff')
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(4)
        ctx.stroke()
        _text(ctx, LETTERS[i], X0 - 512 + 52, 1, 42, '#3a2008' if not (right and rv > 0.5) else '#2a8a48', font='Inter', bold=True)
        tcol = '#2a1a10' if not (right and rv > 0.5) else '#ffffff'
        ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        fs = 52
        ctx.set_font_size(fs)
        while ctx.text_extents(o).x_advance > X1 - X0 - 190 and fs > 34:
            fs -= 2
            ctx.set_font_size(fs)
        _text(ctx, o, X0 - 512 + 110, 2, fs, tcol, font='Kalam', bold=True, anchor='l')
        if right and rv > 0.3:   # a tick on the right choice
            q_ = smooth((rv - 0.3) / 0.5)
            ctx.move_to(X1 - 512 - 92, 0)
            ctx.line_to(X1 - 512 - 92 + 20 * min(1, q_ * 2), 22 * min(1, q_ * 2))
            if q_ > 0.5:
                ctx.line_to(X1 - 512 - 72 + 40 * (q_ - 0.5) * 2, 22 - 52 * (q_ - 0.5) * 2)
            setc(ctx, '#ffffff')
            ctx.set_line_width(12)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.stroke()
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a * fade)
        ctx.restore()
    # the countdown: what a downloaded Reel shows while the children think
    if wait is not None:
        left = max(0.0, wait)
        cx, cy, r = 232, TIMER_Y, 40
        ellipse(ctx, cx, cy, r, r)
        setc(ctx, (1, 1, 1, 0.12))
        ctx.fill()
        ctx.new_sub_path()
        ctx.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * left / WAIT)
        setc(ctx, '#ffd34a')
        ctx.set_line_width(9)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        _text(ctx, str(int(math.ceil(left - 1e-6))) if left > 0 else '0', cx, cy + 1, 40, '#fff3d6', font='Inter', bold=True)
        dots = '.' * (1 + int(t * 2) % 3)
        _text(ctx, 'Waiting for your answer' + dots, 300, TIMER_Y, 44, '#ffe9a0', font='Kalam', bold=True, anchor='l')
    elif reveal > 0.01:
        _text(ctx, f'Answer: {LETTERS[ans]}', 512, TIMER_Y, 52, '#9cf08a', smooth(reveal), font='Yatra One',
              outline='#123a1c', ow=8)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(k)
    ctx.restore()


def sums_set(ctx, t, rows=(), row_k=None, row_y=(560, 760, 960), row_s=1.6, number='', number_k=1.0, number_y=1180,
             number_size=130, number_col='#fff4c4', **kw):
    """Shunya's glow with things laid out in rows (equal groups, weights, rotis) and a big number or sum under them.
    rows: picture rows as in picture_row (a row may be None for an empty line); row_k: per row 0..1 how far it has
    popped in (default all shown)."""
    glow(ctx, t, houses=0.0)
    for i, items in enumerate(rows):
        if not items:
            continue
        a = 1.0 if row_k is None else (row_k[i] if i < len(row_k) else 1.0)
        if a <= 0.01:
            continue
        y = row_y[i] if i < len(row_y) else row_y[-1] + 200 * (i - len(row_y) + 1)
        ctx.save()
        ctx.translate(512, y)
        sc = row_s * (0.85 + 0.15 * smooth(a))
        ctx.scale(sc, sc)
        ctx.translate(-512, -y)
        picture_row(ctx, items, y, smooth(a), maxw=(X1 - X0 - 20) / row_s)
        ctx.restore()
    if number and number_k > 0.01:
        _text(ctx, number, 512, number_y, number_size, number_col, smooth(min(1, number_k)), font='Yatra One', outline='#5a3010', ow=10)


scisets.SETS.update(quiz=(quiz_set, None), sums=(sums_set, None))


def quiz(EP, n, line, q, opts, ans, pic=(), actors=(), at=(0.30, 0.62, 0.80, 0.95), cam=None, reel_line=None,
         choices=None):
    """Adds the three shots of sum n (q<n>, q<n>_wait, q<n>_show). line: id of the narrator line that reads the sum
    and its choices (already in EP.lines). at: fractions of that line when the card's picture row and choices
    A, B, C pop in, matching when the narrator says them. reel_line: a shorter reading (the sum without the choices
    read out) used in the 2:59 Reel copy instead; its choices pop in one after another near its end. choices: id of a
    second line said after it ("Is it A, B, or C?", num/lesson.py): the choices pop in with its three letters, and `at`
    and reel_line are not needed. Returns the shots."""
    from .engine import fixed, REEL
    if REEL and reel_line and not choices:
        line, at = reel_line, (0.05, 0.80, 0.88, 0.96)
    cam = cam or fixed(540, 960, 1.0)
    base = dict(tod='morning', set='quiz', q=q, opts=tuple(opts), pic=tuple(pic), ans=ans, n=n, nocap=True)

    ref = choices or line   # the line whose words the choices pop in with
    if choices:
        at = (0.0, 0.25, 0.50, 0.75)

    def T(dt=0.0, end=False):
        s = next(s for s in EP.shots if s.name == f'q{n}')
        l = EP.L[ref]
        return l['at'] - s.start + dt + (l['dur'] if end else 0)

    def F(f):
        return T() + EP.L[ref]['dur'] * f

    def opt_k(tl, d):
        return tuple(smooth((tl - F(f)) / 0.35) for f in at[1:])

    s1 = EP.shot(f'q{n}', lines=[line] + ([choices] if choices else []), pre=1.0, post=0.4, music='calm', **base,
                 cardk=lambda tl, d: smooth(tl / 0.7), opt_k=opt_k, cam=cam,
                 sfx=[(0.1, 'whoosh'), (lambda: F(at[1]), 'pop'), (lambda: F(at[2]), 'pop'), (lambda: F(at[3]), 'pop')],
                 actors=list(actors))
    s1.quiz = dict(n=n, ans=ans, opts=list(opts), q=q, opts_at=lambda: F(at[3]) + 0.35)
    s2 = EP.shot(f'q{n}_wait', dur=WAIT, music='none', **base, cardk=1.0, wait=lambda tl, d: WAIT - tl, cam=cam,
                 sfx=[(float(i), 'tick') for i in range(10)], actors=list(actors))
    s3 = EP.shot(f'q{n}_show', dur=2.0, **base, cardk=1.0, reveal=lambda tl, d: smooth(tl / 0.6), cam=cam,
                 sfx=[(0.05, 'tada')], actors=list(actors))
    return s1, s2, s3


def timings(ep):
    """After ep.build(): the sums' times for num.json "quiz" (the website's tappable choices).
    t0: the choices are all on screen; t1: q<n>_show starts (where a tap jumps to); ans: index of the right choice."""
    out = []
    for s in ep.shots:
        qz = getattr(s, 'quiz', None)
        if not qz:
            continue
        show = next(x for x in ep.shots if x.name == f'q{qz["n"]}_show')
        out.append(dict(t0=round(s.start + qz['opts_at'](), 2), t1=round(show.start, 2), ans=qz['ans'],
                        q=qz['q'], opts=qz['opts']))
    return out


# ---- things a character holds up (episodes 6-10): people.HOLDS, drawn at the right hand
def _hold_pic(fn, dy=34, k=0.9):
    def draw(ctx, hands, s, lw, t):
        fn(ctx, hands[1][0] + 4 * s, hands[1][1] - dy * s, s * k)
    return draw


from . import people as _people   # noqa: E402
_people.HOLDS.update(laddoo=_hold_pic(laddoo, 34, 1.3), samosa=_hold_pic(samosa, 38, 1.2),
                     ruler=_hold_pic(lambda c, x, y, s: ruler(c, x, y, s, '1 m'), 26, 0.8),
                     clock=_hold_pic(lambda c, x, y, s: clock(c, x, y, s, '2:20'), 44, 1.0),
                     flower=_hold_pic(lambda c, x, y, s: flower(c, x, y, s, 'y'), 26, 0.9),
                     diya=_hold_pic(diya, 18, 0.9))
# a wall clock as a set prop (props_back=[('clock', x, y, scale, {'hm': '2:20'})])
from .sets import PROPS as _PROPS   # noqa: E402
_PROPS['clock'] = lambda ctx, x, y, sc, t=0.0, hm='3:00': clock(ctx, x, y, sc, hm)
_PROPS['diya'] = lambda ctx, x, y, sc, t=0.0: diya(ctx, x, y, sc)
_PROPS['flower'] = lambda ctx, x, y, sc, t=0.0, col='r': flower(ctx, x, y, sc, col)
