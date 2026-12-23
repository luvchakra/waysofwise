"""Money pictures for Intermediate and Advanced (mon11 on): bills, bars, money going round, a hundred coins shared out...

The 'board' set (mon/lesson.py teach()) draws one of FIGS inside x 170..854, y 490..960 on Chavanni's glow, with one line
of working under it. fig(ctx, k, t, **params): k 0..1 is how far the picture has been drawn. More icons are added to
kamal_s1.ICONS here, so the old picture board can use them too. Words stay inside production/safe-zones.json."""
import math
import cairo
from .art import setc, mix, ellipse, fill_stroke, lin_grad, rad_grad, poly
from .sets import smooth, lerp
from . import scisets, people, kamal_s1 as K
from .people import LINE
from .kirana import _text, _rr, _star

X0, X1, Y0, Y1 = 170, 854, 490, 960
CX, CY = 512, 725
CREAM, GOLD, GREEN, BLUE, PINK, ORANGE = '#fff3d6', '#ffd34a', '#9cf08a', '#7fd0ff', '#ff9fb0', '#ffab5e'
COLS = (ORANGE, BLUE, GREEN, PINK, GOLD, '#c7a6ff')


def fit(ctx, txt, size, maxw, font='Kalam', bold=True, least=26):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    while ctx.text_extents(txt).x_advance > maxw and size > least:
        size -= 1
        ctx.set_font_size(size)
    return size


def label(ctx, txt, x, y, size=40, col=CREAM, a=1.0, anchor='c', maxw=None):
    if maxw:
        size = fit(ctx, txt, size, maxw)
    _text(ctx, txt, x, y, size, col, a, font='Kalam', bold=True, anchor=anchor, outline='#12203a', ow=max(5, size * 0.14))


def _seq(k, i, n, soft=0.6):
    """How far step i of n is, when k runs 0..1 over all of them."""
    return smooth(min(1.0, max(0.0, (k * (n + soft) - i) / (1 + soft))))


# ---------------------------------------------------------------- more icons (same signature as kamal_s1.ICONS)
def card(ctx, x, y, s=1.0, text='DEBIT', col='#2f8fdc'):
    """A bank card. (x, y) = its middle."""
    _rr(ctx, x - 120 * s, y - 75 * s, 240 * s, 150 * s, 16 * s)
    ctx.set_source(lin_grad(x - 120 * s, y - 75 * s, x + 120 * s, y + 75 * s, [(0, mix(col, '#ffffff', 0.25)), (1, mix(col, '#000000', 0.2))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    _rr(ctx, x - 96 * s, y - 22 * s, 44 * s, 34 * s, 6 * s)
    fill_stroke(ctx, '#f2c96a', 2.5 * s, LINE)
    _text(ctx, text, x + 10 * s, y - 46 * s, 30 * s, '#ffffff', font='Inter', bold=True)
    _text(ctx, '•••• 2525', x + 20 * s, y + 46 * s, 26 * s, '#ffffff', font='Inter', bold=True)


def bill(ctx, x, y, s=1.0, rows=('PEN  20', 'BOOK  80'), head='BILL'):
    """A shop bill with a torn bottom edge. (x, y) = its middle."""
    pts = [(x - 100 * s, y - 130 * s), (x + 100 * s, y - 130 * s), (x + 100 * s, y + 120 * s)]
    pts += [(x + (100 - 20 * i) * s, y + (136 if i % 2 else 120) * s) for i in range(1, 11)]
    poly(ctx, pts)
    fill_stroke(ctx, '#fffdf6', 3.5 * s, LINE)
    _text(ctx, head, x, y - 98 * s, 32 * s, '#c0392b', font='Inter', bold=True)
    for i, r in enumerate(rows):
        _text(ctx, r, x, y + (-46 + i * 42) * s, 27 * s, '#25324a', font='Kalam', bold=True)


def building(ctx, x, y, s=1.0, text='SCHOOL', col='#f3c88c', roof='#c0533a', flag=False, cross=False):
    """A small public building. (x, y) = the middle of its base."""
    ctx.rectangle(x - 130 * s, y - 150 * s, 260 * s, 150 * s)
    fill_stroke(ctx, col, 4 * s, LINE)
    poly(ctx, [(x - 150 * s, y - 150 * s), (x + 150 * s, y - 150 * s), (x + 110 * s, y - 205 * s), (x - 110 * s, y - 205 * s)])
    fill_stroke(ctx, roof, 4 * s, LINE)
    _text(ctx, text, x, y - 176 * s, 34 * s, '#fff8e6', font='Inter', bold=True)
    for wx in (-85, 85):
        ctx.rectangle(x + (wx - 28) * s, y - 112 * s, 56 * s, 52 * s)
        fill_stroke(ctx, '#9fd4ee', 3 * s, LINE)
    ctx.rectangle(x - 26 * s, y - 88 * s, 52 * s, 88 * s)
    fill_stroke(ctx, '#7a4f30', 3 * s, LINE)
    if cross:
        for w, h in ((14, 44), (44, 14)):
            ctx.rectangle(x - w / 2 * s, y - 122 * s - h / 2 * s, w * s, h * s)
            setc(ctx, '#e0393e')
            ctx.fill()
    if flag:
        ctx.rectangle(x - 3 * s, y - 330 * s, 6 * s, 125 * s)
        fill_stroke(ctx, '#d9d9d9', 2 * s, LINE)
        for i, c in enumerate(('#ff9933', '#ffffff', '#138808')):
            ctx.rectangle(x + 3 * s, y + (-328 + i * 20) * s, 90 * s, 20 * s)
            setc(ctx, c)
            ctx.fill()
        ellipse(ctx, x + 48 * s, y - 298 * s, 7 * s, 7 * s)
        setc(ctx, '#000080')
        ctx.set_line_width(2 * s)
        ctx.stroke()


def road_icon(ctx, x, y, s=1.0):
    poly(ctx, [(x - 50 * s, y - 170 * s), (x + 50 * s, y - 170 * s), (x + 130 * s, y), (x - 130 * s, y)])
    fill_stroke(ctx, '#5b6270', 4 * s, LINE)
    for a, b in ((0.08, 0.28), (0.42, 0.64), (0.78, 0.98)):
        ya, yb = y - 170 * s * (1 - a), y - 170 * s * (1 - b)
        wa, wb = (3 + 6 * a) * s, (3 + 6 * b) * s
        poly(ctx, [(x - wa, ya), (x + wa, ya), (x + wb, yb), (x - wb, yb)])
        setc(ctx, '#ffe9a0')
        ctx.fill()


def lamp(ctx, x, y, s=1.0, on=True):
    """A street light. (x, y) = its foot."""
    ctx.rectangle(x - 7 * s, y - 250 * s, 14 * s, 250 * s)
    fill_stroke(ctx, '#66707c', 3 * s, LINE)
    ctx.move_to(x, y - 245 * s)
    ctx.curve_to(x, y - 290 * s, x + 50 * s, y - 295 * s, x + 80 * s, y - 280 * s)
    setc(ctx, LINE)
    ctx.set_line_width(13 * s)
    ctx.stroke()
    if on:
        poly(ctx, [(x + 58 * s, y - 268 * s), (x + 112 * s, y - 268 * s), (x + 150 * s, y - 110 * s), (x + 20 * s, y - 110 * s)])
        setc(ctx, (1, 0.93, 0.55, 0.35))
        ctx.fill()
    ellipse(ctx, x + 85 * s, y - 272 * s, 32 * s, 13 * s)
    fill_stroke(ctx, '#ffe27a' if on else '#8b93a0', 3 * s, LINE)


def samosa(ctx, x, y, s=1.0):
    """A samosa. (x, y) = the middle of its base."""
    ctx.move_to(x, y - 96 * s)
    ctx.curve_to(x + 20 * s, y - 70 * s, x + 62 * s, y - 30 * s, x + 66 * s, y - 6 * s)
    ctx.curve_to(x + 40 * s, y + 8 * s, x - 40 * s, y + 8 * s, x - 66 * s, y - 6 * s)
    ctx.curve_to(x - 62 * s, y - 30 * s, x - 20 * s, y - 70 * s, x, y - 96 * s)
    ctx.close_path()
    ctx.set_source(lin_grad(x - 40 * s, y - 90 * s, x + 40 * s, y, [(0, '#f7c46a'), (1, '#c97f2a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    ctx.move_to(x - 2 * s, y - 80 * s)
    ctx.curve_to(x + 6 * s, y - 50 * s, x - 14 * s, y - 25 * s, x - 34 * s, y - 8 * s)
    setc(ctx, '#9a5a1c')
    ctx.set_line_width(3 * s)
    ctx.stroke()


def potato(ctx, x, y, s=1.0):
    for dx, dy, r in ((-40, 0, 40), (36, -4, 44), (0, -46, 40)):
        ellipse(ctx, x + dx * s, y + (dy - 32) * s, r * s, r * 0.76 * s)
        fill_stroke(ctx, '#c9a06a', 3.5 * s, LINE)
        for ex, ey in ((-12, -4), (10, 8)):
            ellipse(ctx, x + (dx + ex) * s, y + (dy - 32 + ey) * s, 3 * s, 2.5 * s)
            setc(ctx, '#7d5a30')
            ctx.fill()


def plant(ctx, x, y, s=1.0, grow=1.0):
    """A seedling that grows into a small tree with coins for fruit (grow 0..1)."""
    h = (50 + 150 * grow) * s
    ctx.move_to(x, y)
    ctx.line_to(x, y - h)
    setc(ctx, '#7a5230')
    ctx.set_line_width((6 + 10 * grow) * s)
    ctx.stroke()
    n = 2 + int(7 * grow)
    for i in range(n):
        a = -math.pi * (i + 0.5) / n
        r = (26 + 46 * grow) * s
        ellipse(ctx, x + math.cos(a) * r, y - h + math.sin(a) * r * 0.7, (22 + 22 * grow) * s, (15 + 20 * grow) * s)
        fill_stroke(ctx, '#5fb04a', 3 * s, LINE)
    if grow > 0.6:
        for dx, dy in ((-40, -10), (36, -20), (0, -52)):
            K.rupee_coin(ctx, x + dx * s, y - h + dy * s, 0.62 * s, '10')


def clock(ctx, x, y, s=1.0, frac=0.8):
    ellipse(ctx, x, y, 78 * s, 78 * s)
    fill_stroke(ctx, '#fffaf0', 7 * s, LINE)
    for i in range(12):
        a = i * math.pi / 6
        ellipse(ctx, x + math.sin(a) * 62 * s, y - math.cos(a) * 62 * s, 4 * s, 4 * s)
        setc(ctx, LINE)
        ctx.fill()
    for a, r, w in ((frac * 2 * math.pi, 52, 6), (frac * 24 * math.pi, 34, 8)):
        ctx.move_to(x, y)
        ctx.line_to(x + math.sin(a) * r * s, y - math.cos(a) * r * s)
        setc(ctx, '#c0392b')
        ctx.set_line_width(w * s)
        ctx.stroke()


def press(ctx, x, y, s=1.0):
    """A note press with notes coming out. (x, y) = its base middle."""
    _rr(ctx, x - 130 * s, y - 170 * s, 260 * s, 170 * s, 16 * s)
    fill_stroke(ctx, '#6d7f96', 4 * s, LINE)
    for r, cx in ((40, -60), (40, 60)):
        ellipse(ctx, x + cx * s, y - 170 * s, r * s, r * s)
        fill_stroke(ctx, '#aab7c6', 4 * s, LINE)
        ellipse(ctx, x + cx * s, y - 170 * s, 10 * s, 10 * s)
        setc(ctx, LINE)
        ctx.fill()
    ctx.rectangle(x - 96 * s, y - 80 * s, 192 * s, 14 * s)
    setc(ctx, LINE)
    ctx.fill()
    for i in range(3):
        K.money_note(ctx, x + (i - 1) * 16 * s, y + (-46 + i * 20) * s, 0.8 * s, '100', ang=(i - 1) * 0.06)


def sewing(ctx, x, y, s=1.0):
    """A hand sewing machine. (x, y) = its base middle."""
    _rr(ctx, x - 130 * s, y - 26 * s, 260 * s, 26 * s, 6 * s)
    fill_stroke(ctx, '#a8784a', 4 * s, LINE)
    ctx.move_to(x + 70 * s, y - 26 * s)
    ctx.line_to(x + 70 * s, y - 130 * s)
    ctx.line_to(x - 84 * s, y - 130 * s)
    ctx.line_to(x - 84 * s, y - 60 * s)
    ctx.line_to(x - 56 * s, y - 60 * s)
    ctx.line_to(x - 50 * s, y - 92 * s)
    ctx.line_to(x + 24 * s, y - 86 * s)
    ctx.line_to(x + 24 * s, y - 26 * s)
    ctx.close_path()
    fill_stroke(ctx, '#2c3340', 4 * s, LINE)
    ellipse(ctx, x + 96 * s, y - 100 * s, 34 * s, 34 * s)
    setc(ctx, '#d9b44a')
    ctx.set_line_width(9 * s)
    ctx.stroke()
    ctx.rectangle(x - 72 * s, y - 60 * s, 4 * s, 32 * s)
    fill_stroke(ctx, '#e6e6e6', 2 * s, LINE)
    _rr(ctx, x - 125 * s, y - 38 * s, 100 * s, 12 * s, 4 * s)
    fill_stroke(ctx, '#e0393e', 3 * s, LINE)


def helmet_torch(ctx, x, y, s=1.0, broken=False):
    """A toy torch. (x, y) = its middle."""
    if not broken:
        poly(ctx, [(x + 60 * s, y - 34 * s), (x + 60 * s, y + 34 * s), (x + 180 * s, y + 80 * s), (x + 180 * s, y - 80 * s)])
        setc(ctx, (1, 0.93, 0.5, 0.45))
        ctx.fill()
    _rr(ctx, x - 100 * s, y - 24 * s, 120 * s, 48 * s, 10 * s)
    fill_stroke(ctx, '#e0393e', 4 * s, LINE)
    poly(ctx, [(x + 20 * s, y - 24 * s), (x + 62 * s, y - 42 * s), (x + 62 * s, y + 42 * s), (x + 20 * s, y + 24 * s)])
    fill_stroke(ctx, '#f2c12e', 4 * s, LINE)
    _rr(ctx, x - 50 * s, y - 34 * s, 30 * s, 12 * s, 4 * s)
    fill_stroke(ctx, '#2c3340', 3 * s, LINE)


def bicycle(ctx, x, y, s=1.0):
    """A red bicycle. (x, y) = the ground between its wheels."""
    for wx in (-90, 90):
        ellipse(ctx, x + wx * s, y - 58 * s, 56 * s, 56 * s)
        setc(ctx, LINE)
        ctx.set_line_width(9 * s)
        ctx.stroke()
        for i in range(4):
            a = i * math.pi / 4
            ctx.move_to(x + wx * s - math.cos(a) * 52 * s, y - 58 * s - math.sin(a) * 52 * s)
            ctx.line_to(x + wx * s + math.cos(a) * 52 * s, y - 58 * s + math.sin(a) * 52 * s)
        setc(ctx, '#9aa5b1')
        ctx.set_line_width(2 * s)
        ctx.stroke()
    P = dict(a=(-90, -58), b=(-10, -58), c=(-40, -140), d=(60, -140), e=(90, -58), f=(-46, -160), g=(52, -176))
    for col, w in ((LINE, 16), ('#e0393e', 9)):
        for p, q in ('ab', 'ac', 'bc', 'cd', 'bd', 'de', 'cf', 'dg'):
            ctx.move_to(x + P[p][0] * s, y + P[p][1] * s)
            ctx.line_to(x + P[q][0] * s, y + P[q][1] * s)
        setc(ctx, col)
        ctx.set_line_width(w * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    _rr(ctx, x - 78 * s, y - 172 * s, 62 * s, 16 * s, 8 * s)
    fill_stroke(ctx, '#2c3340', 3 * s, LINE)
    ctx.move_to(x + 30 * s, y - 182 * s)
    ctx.line_to(x + 84 * s, y - 182 * s)
    setc(ctx, LINE)
    ctx.set_line_width(10 * s)
    ctx.stroke()


def laddoos(ctx, x, y, s=1.0, n=5):
    ellipse(ctx, x, y, 130 * s, 22 * s)
    fill_stroke(ctx, '#dfe5eb', 4 * s, LINE)
    for i in range(n):
        dx, dy = ((-72, 0), (0, 0), (72, 0), (-36, -50), (36, -50))[i % 5]
        ellipse(ctx, x + dx * s, y + (dy - 30) * s, 37 * s, 37 * s)
        fill_stroke(ctx, '#f0a83a', 4 * s, LINE)
        for ax, ay in ((-12, -8), (8, -14), (4, 10), (-8, 14)):
            ellipse(ctx, x + (dx + ax) * s, y + (dy - 30 + ay) * s, 4 * s, 4 * s)
            setc(ctx, '#c47a18')
            ctx.fill()


def face(ctx, x, y, s, t, name):
    """A person from the cast, as an icon. (x, y) = their feet."""
    people.person(ctx, people.PEOPLE[name], x, y, 0.32 * s, t, expr='happy')


def cart(ctx, x, y, s=1.0, t=0.0):
    from .kamal import fruit_cart
    fruit_cart(ctx, x, y, s, t)


def words_icon(ctx, x, y, s=1.0, txt='', col=GOLD, size=60):
    _text(ctx, txt, x, y, size * s, col, font='Inter', bold=True, outline='#12203a', ow=7 * s)


K.ICONS.update(
    card=lambda c, x, y, s, t, a, it: card(c, x, y, s, it.get('text', 'DEBIT'), it.get('col', '#2f8fdc')),
    bill=lambda c, x, y, s, t, a, it: bill(c, x, y, s, it.get('rows', ('PEN  20', 'BOOK  80')), it.get('head', 'BILL')),
    school=lambda c, x, y, s, t, a, it: building(c, x, y, s, 'SCHOOL', flag=False),
    clinic=lambda c, x, y, s, t, a, it: building(c, x, y, s, 'CLINIC', '#eef3f6', '#3aa08a', cross=True),
    sarkar=lambda c, x, y, s, t, a, it: building(c, x, y, s, it.get('text', 'SARKAR'), '#efe0c2', '#9a5a3a', flag=True),
    shop=lambda c, x, y, s, t, a, it: building(c, x, y, s, it.get('text', 'SHOP'), '#ffe3b0', it.get('col', '#d9467a')),
    road=lambda c, x, y, s, t, a, it: road_icon(c, x, y, s),
    lamp=lambda c, x, y, s, t, a, it: lamp(c, x, y, s, it.get('on', True)),
    samosa=lambda c, x, y, s, t, a, it: samosa(c, x, y, s),
    potato=lambda c, x, y, s, t, a, it: potato(c, x, y, s),
    plant=lambda c, x, y, s, t, a, it: plant(c, x, y, s, it.get('grow', 1.0)),
    clock=lambda c, x, y, s, t, a, it: clock(c, x, y, s, it.get('frac', 0.8)),
    press=lambda c, x, y, s, t, a, it: press(c, x, y, s),
    sewing=lambda c, x, y, s, t, a, it: sewing(c, x, y, s),
    torch=lambda c, x, y, s, t, a, it: helmet_torch(c, x, y, s, it.get('broken', False)),
    bicycle=lambda c, x, y, s, t, a, it: bicycle(c, x, y, s),
    laddoos=lambda c, x, y, s, t, a, it: laddoos(c, x, y, s, it.get('n', 5)),
    face=lambda c, x, y, s, t, a, it: face(c, x, y, s, t, it['name']),
    cart=lambda c, x, y, s, t, a, it: cart(c, x, y, s, t),
    big=lambda c, x, y, s, t, a, it: words_icon(c, x, y, s, it.get('txt', ''), it.get('col', GOLD), it.get('size', 60)),
    snail=lambda c, x, y, s, t, a, it: K.kamal.snail(c, x, y, s, t, smile=0.8),
    old25=lambda c, x, y, s, t, a, it: K.kamal.small_coin(c, x, y, s, '25'),
)
_BOX = {}


def pic(ctx, spec, x, y, w, h, t=0.0, k=1.0):
    """An icon by name ('bank') or with its fields (('note', dict(val='500'))), fitted into a w x h box around (x, y)."""
    kind, it = (spec, {}) if isinstance(spec, str) else spec
    key = kind + repr(sorted(it.items()))
    if key not in _BOX:
        rec = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, cairo.Rectangle(-900, -900, 1800, 1800))
        K.icon(cairo.Context(rec), kind, 0, 0, 1.0, 0.0, **it)
        _BOX[key] = rec.ink_extents()
    bx, by, bw, bh = _BOX[key]
    s = min(w / bw, h / bh) * k * (1 + 0.18 * math.sin(min(1, k) * math.pi) if k < 1 else 1)
    if s <= 0.01:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.translate(-bx - bw / 2, -by - bh / 2)
    K.icon(ctx, kind, 0, 0, 1.0, t, **it)
    ctx.restore()


# ---------------------------------------------------------------- the pictures
def arrow(ctx, p, q, k=1.0, col=GOLD, w=9):
    if k <= 0.02:
        return
    x, y = lerp(p[0], q[0], k), lerp(p[1], q[1], k)
    a = math.atan2(q[1] - p[1], q[0] - p[0])
    ctx.move_to(*p)
    ctx.line_to(x - math.cos(a) * 14, y - math.sin(a) * 14)
    setc(ctx, col)
    ctx.set_line_width(w)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    poly(ctx, [(x + math.cos(a + d) * r, y + math.sin(a + d) * r) for d, r in ((0, 14), (2.5, 24), (-2.5, 24))])
    ctx.fill()


def row(ctx, k, t, items=(), op='', shown=None):
    """Up to 5 pictures in a row with a word under each, coming one by one. items: (icon, word). op: what stands between
    them ('+', '→' ...), or a list. shown: how many were there already (only the later ones pop in)."""
    n = len(items)
    ops = [op] * (n - 1) if isinstance(op, str) else list(op)
    gap = 46 if any(ops) else 16
    w = min(300, (X1 - X0 - gap * (n - 1)) / n)
    x = CX - (w * n + gap * (n - 1)) / 2 + w / 2
    done = shown or 0
    for i, (ic, word) in enumerate(items):
        kk = 1.0 if i < done else _seq(k, i - done, n - done)
        if kk > 0.01:
            pic(ctx, ic, x, CY - 30, w * 0.94, 250, t, kk)
            if word:
                parts = word.split('|')
                for j, p in enumerate(parts):
                    label(ctx, p, x, CY + 140 + j * 46, 40, CREAM, kk, maxw=w + gap * 0.6)
            if i and ops[i - 1] == '→':   # Kalam has no arrow
                arrow(ctx, (x - w / 2 - gap / 2 - 20, CY - 30), (x - w / 2 - gap / 2 + 14, CY - 30), kk)
            elif i and ops[i - 1]:
                label(ctx, ops[i - 1], x - w / 2 - gap / 2, CY - 30, 62, GOLD, kk)
        x += w + gap


def bill_(ctx, k, t, title='', rows=(), total=None, shown=0, col='#1f7a4a'):
    """A big paper with names and amounts, then a total. rows: (name, amount[, colour])."""
    n = len(rows) + (1 if total else 0)
    h = min(66, 330 / max(1, n))
    top = CY - (n * h + 110) / 2
    _rr(ctx, X0 + 20, top, X1 - X0 - 40, n * h + 116, 18)
    fill_stroke(ctx, '#fffdf4', 5, LINE)
    s = fit(ctx, title, 46, 560)
    _text(ctx, title, CX, top + 46, s, '#c0392b', font='Kalam', bold=True)
    for i, r in enumerate(list(rows) + ([total] if total else [])):
        kk = 1.0 if i < shown else _seq(k, i - shown, n - shown)
        y = top + 88 + h * (i + 0.5)
        last = total and i == n - 1
        c = r[2] if len(r) > 2 else (col if last else '#25324a')
        if last:
            ctx.move_to(X0 + 50, y - h / 2)
            ctx.line_to(X1 - 50, y - h / 2)
            setc(ctx, '#25324a', kk)
            ctx.set_line_width(4)
            ctx.stroke()
        sz = min(46 if last else 42, h * 0.8)
        _text(ctx, r[0], X0 + 56, y, fit(ctx, r[0], sz, 400), c, kk, font='Kalam', bold=True, anchor='l')
        _text(ctx, r[1], X1 - 56, y, fit(ctx, r[1], sz, 220), c, kk, font='Kalam', bold=True, anchor='r')


def bars(ctx, k, t, vals=(), names=(), over=None, cols=None, top=None, pre='₹', shown=0, note=None):
    """Bars with their amounts, rising one after another. over: a second part on top of each bar (the interest)."""
    n = len(vals)
    over = over or [0] * n
    top = top or max(v + o for v, o in zip(vals, over))
    gap = (X1 - X0) / n
    w = min(140, gap * 0.66)
    base, H_ = 910, 320
    for i, (v, o) in enumerate(zip(vals, over)):
        kk = 1.0 if i < shown else _seq(k, i - shown, n - shown)
        x = X0 + gap * (i + 0.5)
        h, ho = H_ * v / top * kk, H_ * o / top * kk
        if h > 1:
            ctx.rectangle(x - w / 2, base - h, w, h)
            fill_stroke(ctx, cols[i] if cols else COLS[i % 6], 4, LINE)
        if ho > 1:
            ctx.rectangle(x - w / 2, base - h - ho, w, ho)
            fill_stroke(ctx, GOLD, 4, LINE)
        label(ctx, f'{pre}{v + o:,}', x, base - h - ho - 32, 42, CREAM, kk, maxw=gap)
        if names:
            label(ctx, names[i], x, base + 34, 36, CREAM, 1, maxw=gap - 6)
    ctx.move_to(X0, base)
    ctx.line_to(X1, base)
    setc(ctx, CREAM)
    ctx.set_line_width(6)
    ctx.stroke()
    if note:
        label(ctx, note, CX, 512, 40, GOLD, smooth(k * 1.5), maxw=640)


def flow(ctx, k, t, nodes=(), loop=True, col=GOLD, coin=True):
    """Money going round: 3 to 6 pictures on a ring with arrows between them and a note travelling along.
    nodes: (icon, word)."""
    n = len(nodes)
    P = [(CX + math.sin(2 * math.pi * i / n) * 250, CY - 5 - math.cos(2 * math.pi * i / n) * 160) for i in range(n)]
    m = n if loop else n - 1
    for i in range(m):
        kk = _seq(k, i + 0.6, n)
        (x0, y0), (x1, y1) = P[i], P[(i + 1) % n]
        d = math.dist(P[i], P[(i + 1) % n])
        f = min(0.36, 108 / d)
        arrow(ctx, (lerp(x0, x1, f), lerp(y0, y1, f)), (lerp(x0, x1, 1 - f), lerp(y0, y1, 1 - f)), kk, col)
    for i, (ic, word) in enumerate(nodes):
        kk = 1.0 if i == 0 else _seq(k, i, n)
        if kk > 0.01:
            pic(ctx, ic, P[i][0], P[i][1] - 12, 168, 146, t, kk)
            label(ctx, word, P[i][0], P[i][1] + 82, 38, CREAM, kk, maxw=240)
    if coin and k >= 0.98 and loop:
        u = (t * 0.45) % n
        i, f = int(u), u % 1
        a, b = P[i], P[(i + 1) % n]
        f = smooth(f)
        K.money_note(ctx, lerp(a[0], b[0], f), lerp(a[1], b[1], f) - 20, 0.6, '100', ang=0.1 * math.sin(t * 5))


def versus(ctx, k, t, left=('', None, ()), right=('', None, ()), cols=('#2f8fdc', '#d9467a')):
    """Two cards side by side: (heading, picture, short lines)."""
    w = (X1 - X0 - 24) / 2
    n = 2 + max(len(left[2]), len(right[2]))
    for j, (head, ic, ls) in enumerate((left, right)):
        x = X0 + j * (w + 24)
        kk = 1.0 if j == 0 else _seq(k, 0.6, n)
        ctx.push_group()
        _rr(ctx, x, Y0 + 4, w, Y1 - Y0 - 14, 22)
        fill_stroke(ctx, '#fffaf0', 5, LINE)
        _rr(ctx, x + 10, Y0 + 14, w - 20, 66, 16)
        setc(ctx, cols[j])
        ctx.fill()
        _text(ctx, head, x + w / 2, Y0 + 47, fit(ctx, head, 40, w - 40), '#ffffff', font='Kalam', bold=True)
        if ic:
            pic(ctx, ic, x + w / 2, Y0 + 168, w * 0.62, 150, t)
        y = Y0 + (278 if ic else 130)
        for i, ln in enumerate(ls):
            _text(ctx, ln, x + w / 2, y + i * 54, fit(ctx, ln, 37, w - 30), '#25324a', _seq(k, 1 + i, n), font='Kalam', bold=True)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(kk)


def hundred(ctx, k, t, parts=(), total=100):
    """A hundred coins in ten rows of ten, shared out by colour. parts: (name, how many[, colour])."""
    seen = 0
    n = len(parts)
    c, r0 = 38, 15
    x0, y0 = X0 + 22, Y0 + 52
    cells = []
    for i, p in enumerate(parts):
        cells += [(i, p[2] if len(p) > 2 else COLS[i % 6])] * p[1]
    for q in range(total):
        i, col = cells[q] if q < len(cells) else (n, '#66707c')
        kk = _seq(k, i, n) if i < n else 1.0
        x, y = x0 + (q % 10) * c, y0 + (q // 10) * c
        ellipse(ctx, x, y, r0, r0)
        fill_stroke(ctx, mix('#66707c', col, kk), 3, LINE)
    for i, p in enumerate(parts):
        kk = _seq(k, i, n)
        y = Y0 + 60 + i * min(74, 380 / n)
        col = p[2] if len(p) > 2 else COLS[i % 6]
        ellipse(ctx, X0 + 430, y, 15, 15)
        fill_stroke(ctx, col, 3, LINE)
        label(ctx, f'{p[0]} {p[1]}', X0 + 456, y, 38, col, kk, anchor='l', maxw=X1 - X0 - 456)


def words(ctx, k, t, rows=(), cols=None, size=62, shown=0):
    """Lines of working, one under another, coming one by one."""
    n = len(rows)
    h = min(112, 440 / max(1, n))
    for i, r in enumerate(rows):
        a = 1.0 if i < shown else _seq(k, i - shown, n - shown)
        label(ctx, r, CX, CY + (i - (n - 1) / 2) * h, size, (cols or (CREAM,) * n)[i], a, maxw=X1 - X0)


def many(ctx, k, t, icon='samosa', n=5, cross=0, per=5, cap=None):
    """n of the same picture; the last `cross` of them fade to empty places."""
    rows_ = -(-n // per)
    w = min(150, (X1 - X0) / min(n, per))
    for i in range(n):
        r, c = divmod(i, per)
        m = min(per, n - r * per)
        x = CX + (c - (m - 1) / 2) * w
        y = CY - 20 + (r - (rows_ - 1) / 2) * min(150, 400 / rows_)
        gone = i >= n - cross
        ctx.push_group()
        pic(ctx, icon, x, y, w * 0.86, min(130, 380 / rows_ * 0.9), t, 1.0 if gone else _seq(k * 2, i, n))
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(1 - 0.82 * smooth(k * 2 - 0.6) if gone else 1)
    if cap:
        label(ctx, cap, CX, 512, 42, GOLD, smooth(k * 1.5), maxw=640)


FIGS = dict(row=row, bill=bill_, bars=bars, flow=flow, versus=versus, hundred=hundred, words=words, many=many)


def board(ctx, t, fig=None, fig_k=1.0, fig_a=1.0, number='', number_k=1.0, number_y=1040, number_size=74, **kw):
    """Chavanni's glow with one big money picture and a line of working under it (mon/lesson.py teach())."""
    K._glow_back(ctx, t)
    ctx.set_source(rad_grad(CX, CY + 40, 40, 620, [(0, (0.45, 0.68, 0.9, 0.42)), (1, (0.3, 0.5, 0.8, 0.0))]))
    ctx.rectangle(-400, -200, 1880, 2300)
    ctx.fill()
    if fig:
        ctx.push_group()
        FIGS[fig[0]](ctx, max(0.0, min(1.0, fig_k)), t, **fig[1])
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(max(0.0, min(1.0, fig_a)))
    if number and number_k > 0.01:
        s = fit(ctx, number, number_size, 680, 'Yatra One', False, 40)
        _text(ctx, number, CX, number_y, s, '#fff4c4', smooth(min(1, number_k)), font='Yatra One', outline='#12203a', ow=10)


scisets.SETS.update(board=(board, None))
