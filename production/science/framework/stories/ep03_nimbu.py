"""The Ways of Superstitions, Season 1, Episode 3: The Lemon Security Guard (nimbu-mirchi against nazar).

Episode-local additions (kept in this file so the shared framework stays untouched while other episodes render):
- Hindi words: bechara, ek, hazaar, shikanji (merge into wos/hindi.py WORDS later).
- Sets: 'notebook' (Tara's LAB BOOK maths + dustbin of dried lemons), 'bazaar' (old-bazaar flashback).
- Boards: 'sales' (two stalls, sales move together: rain, cricket, price), 'insects' (insects? calm? biscuits?).
- Props: 'stall' (Tara's lemonade stall with a sign); hand props LEMON and GLASS for person(prop=...).
- Extra people for the queue: cust_a, cust_b, cust_c (non-speaking), oldshop/neighbour for the flashback.
"""
import math
import cairo
from wos.engine import *
from wos import hindi, people, scisets
from wos.art import setc, mix, ellipse, fill_stroke, rad_grad, lin_grad, poly, LINE
from wos.scisets import chalk_line, ctext, _text, _rng, _plaster, CHALK, BOARDS, SETS
from wos.sets import PROPS, smooth, sky

hindi.WORDS.update({'bechara': 'बेचारा', 'ek': 'एक', 'hazaar': 'हज़ार', 'shikanji': 'शिकंजी'})
hindi.EDGE.update({'shikanji': 'shi-kun-jee'})

# ---------------------------------------------------------------- extra (non-speaking) people
people.PEOPLE['cust_a'] = dict(people.PAPPU, top='#e07a4a', top_shade='#b85a30', top_print='#e07a4a', check=False, pen=False,
                               bottom='#3a4a6a', bottom_shade='#2a3650', style='short', mustache=False, belly=0.3,
                               skin='#c58b5e', skin_shade='#9f6a42', skin_light='#e0aa7c')
people.PEOPLE['cust_b'] = dict(people.TARA, top='#5fae6a', top_shade='#3f8a4a', top_print='#f4efe6', bottom='#6a3a8a',
                               bottom_shade='#4f2a68', ribbon='#f4b400', height=650)
people.PEOPLE['cust_c'] = dict(people.DADI, saree_col='#cfe3f4', saree_shade='#a8c4dc', border='#2e5f9a', border2='#f0c040',
                               top='#2e5f9a', top_shade='#1f4a7a', hair='#3a2a20', hair_light='#5a4434', wrinkles=False, hunch=0.0,
                               glasses=False)
people.PEOPLE['oldshop'] = dict(people.PAPPU, top='#f3ead8', top_shade='#d9cbb0', top_print='#f3ead8', check=False, pen=False,
                                bottom='#f3ead8', bottom_shade='#d9cbb0', belly=0.6)
people.PEOPLE['neighbour'] = dict(people.PAPPU, top='#9a6a3a', top_shade='#7a4e28', top_print='#9a6a3a', check=False, pen=False,
                                  belly=0.2, style='short', mustache=True, bottom='#f3ead8', bottom_shade='#d9cbb0')
for k, sub in (('cust_a', '#ffffff'), ('cust_b', '#ffffff'), ('cust_c', '#ffffff'), ('oldshop', '#ffffff'), ('neighbour', '#ffffff')):
    CAST[k] = dict(pal=None, kind='human', voice='pappu', size=1.26, sub=sub)


# ---------------------------------------------------------------- hand props
def _lemon(ctx, x, y, r, dry=0.0, lw=3.0):
    ellipse(ctx, x, y, r * 1.18, r)
    c0 = mix('#fff7a0', '#b89a40', dry)
    c1 = mix('#e3c51a', '#7a5a20', dry)
    ctx.set_source(rad_grad(x - r * 0.35, y - r * 0.35, 1, r * 1.3, [(0, c0), (1, c1)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    ellipse(ctx, x + r * 1.15, y, r * 0.18, r * 0.14)   # the little nub
    setc(ctx, c1)
    ctx.fill()
    if dry > 0.3:
        for i in range(3):
            ctx.move_to(x - r * 0.6 + i * r * 0.45, y - r * 0.5)
            ctx.curve_to(x - r * 0.4 + i * r * 0.45, y, x - r * 0.7 + i * r * 0.45, y + r * 0.3, x - r * 0.5 + i * r * 0.45, y + r * 0.6)
            setc(ctx, (0.3, 0.2, 0.1, 0.5))
            ctx.set_line_width(lw * 0.6)
            ctx.stroke()


def _chilli(ctx, x, y, s, ang=0.0, lw=2.5):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.move_to(0, 0)
    ctx.curve_to(-14 * s, 4 * s, -20 * s, 20 * s, -34 * s, 34 * s)
    ctx.curve_to(-14 * s, 28 * s, -4 * s, 16 * s, 6 * s, 4 * s)
    ctx.close_path()
    fill_stroke(ctx, '#3a9a3a', lw, LINE)
    ctx.restore()


def LEMON(ctx, hands, s, lw, t):
    x, y = hands[1]
    _lemon(ctx, x + 6 * s, y - 34 * s, 30 * s, 0.0, lw)
    for i in range(3):
        _chilli(ctx, x - 10 * s + i * 10 * s, y - 4 * s, s * 0.9, 0.5 - i * 0.3, lw * 0.6)


def _glass(ctx, x, y, s, lw, full=1.0, lemon=True):
    """A steel-rimmed glass of shikanji, base at (x, y)."""
    w0, w1, h = 30 * s, 40 * s, 110 * s
    poly(ctx, [(x - w0, y), (x + w0, y), (x + w1, y - h), (x - w1, y - h)])
    setc(ctx, (0.9, 0.95, 1.0, 0.45))
    ctx.fill()
    fh = h * 0.85 * full
    poly(ctx, [(x - w0, y), (x + w0, y), (x + w0 + (w1 - w0) * fh / h, y - fh), (x - w0 - (w1 - w0) * fh / h, y - fh)])
    ctx.set_source(lin_grad(0, y - fh, 0, y, [(0, '#f4ec9a'), (1, '#d8cc5a')]))
    ctx.fill()
    poly(ctx, [(x - w0, y), (x + w0, y), (x + w1, y - h), (x - w1, y - h)])
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    if lemon:
        ctx.arc(x + w1 - 4 * s, y - h, 18 * s, math.pi, 2 * math.pi)
        fill_stroke(ctx, '#f6e04a', lw * 0.7, LINE)
    ellipse(ctx, x - 10 * s, y - h * 0.55, 5 * s, 14 * s)
    setc(ctx, (1, 1, 1, 0.6))
    ctx.fill()


def GLASS(ctx, hands, s, lw, t):
    x, y = hands[1]
    _glass(ctx, x + 6 * s, y + 30 * s, s, lw)


# ---------------------------------------------------------------- Tara's stall
def stall(ctx, x, y, sc, t=0.0, sign='NIMBU PAANI  ₹15', jar=1.0):
    s = sc
    w, h = 420 * s, 300 * s
    # legs and table
    for dx in (-w / 2 + 30 * s, w / 2 - 50 * s):
        ctx.rectangle(x + dx, y - h, 20 * s, h)
        fill_stroke(ctx, '#7a4e28', 3, LINE)
    ctx.rectangle(x - w / 2, y - h, w, 28 * s)
    fill_stroke(ctx, '#b07a44', 4, LINE)
    # yellow cloth with a scalloped edge
    ctx.move_to(x - w / 2, y - h + 20 * s)
    ctx.line_to(x + w / 2, y - h + 20 * s)
    ctx.line_to(x + w / 2, y - h + 150 * s)
    n = 7
    for i in range(n):
        x1 = x + w / 2 - (i + 1) * w / n
        ctx.curve_to(x1 + w / n * 0.7, y - h + 180 * s, x1 + w / n * 0.3, y - h + 180 * s, x1, y - h + 150 * s)
    ctx.close_path()
    ctx.set_source(lin_grad(0, y - h, 0, y - h + 180 * s, [(0, '#ffe066'), (1, '#f2b630')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    for i in range(5):
        _lemon(ctx, x - w / 2 + 60 * s + i * 75 * s, y - h + 88 * s, 22 * s, 0.0, 2.5)
    # big glass jar of nimbu paani
    if jar > 0:
        jx, jy = x - 90 * s, y - h
        ctx.rectangle(jx - 60 * s, jy - 170 * s, 120 * s, 170 * s)
        setc(ctx, (0.9, 0.96, 1.0, 0.4))
        ctx.fill()
        ctx.rectangle(jx - 56 * s, jy - 130 * s, 112 * s, 128 * s)
        ctx.set_source(lin_grad(0, jy - 130 * s, 0, jy, [(0, (0.96, 0.93, 0.55, 0.9)), (1, (0.85, 0.8, 0.3, 0.9))]))
        ctx.fill()
        for i in range(4):
            ctx.arc(jx - 30 * s + i * 22 * s, jy - 100 * s + (i % 2) * 40 * s, 14 * s, 0, 2 * math.pi)
            setc(ctx, (1, 0.95, 0.45, 0.9))
            ctx.fill()
        ctx.rectangle(jx - 60 * s, jy - 170 * s, 120 * s, 170 * s)
        setc(ctx, LINE)
        ctx.set_line_width(4)
        ctx.stroke()
        ctx.rectangle(jx - 66 * s, jy - 186 * s, 132 * s, 20 * s)
        fill_stroke(ctx, '#c9ced6', 3, LINE)
    # a few steel glasses
    for i in range(3):
        _glass(ctx, x + 40 * s + i * 60 * s, y - h, s * 0.6, 2.5, 1.0, lemon=False)
    # the sign on a stick
    sx, sy = x + w / 2 - 20 * s, y - h - 30 * s
    ctx.rectangle(sx - 6 * s, sy - 260 * s, 12 * s, 260 * s)
    fill_stroke(ctx, '#7a4e28', 3, LINE)
    bw = 330 * s
    ctx.save()
    ctx.translate(sx, sy - 300 * s)
    ctx.rotate(-0.05 + 0.02 * math.sin(t * 1.3))
    ctx.rectangle(-bw / 2, -60 * s, bw, 120 * s)
    fill_stroke(ctx, '#2e3a32', 5, '#7a4e28')
    _text(ctx, sign, 0, 16 * s, 38 * s, '#fff4d0', font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    ctx.restore()


PROPS['stall'] = lambda ctx, x, y, sc, t=0.0, **kw: stall(ctx, x, y, sc, t, **kw)
PROPS['glass'] = lambda ctx, x, y, sc, t=0.0, **kw: _glass(ctx, x, y, sc, 4)


# ---------------------------------------------------------------- set: Tara's LAB BOOK page and the dustbin
def notebook(ctx, t, k=1.0, **kw):
    ctx.rectangle(-400, -600, W + 800, H + 1200)
    ctx.set_source(lin_grad(0, -200, 0, H, [(0, '#8a5a34'), (1, '#5e3a20')]))
    ctx.fill()
    r = _rng(31)
    for _ in range(40):   # wood grain
        y = r.uniform(-200, H + 200)
        ctx.move_to(-400, y)
        ctx.curve_to(200, y + r.uniform(-30, 30), 800, y + r.uniform(-30, 30), W + 400, y + r.uniform(-20, 20))
        setc(ctx, (0.25, 0.14, 0.07, 0.25))
        ctx.set_line_width(r.uniform(1, 4))
        ctx.stroke()
    ctx.save()
    ctx.translate(540, 1010)
    ctx.rotate(-0.035)
    pw, ph = 880, 980
    ctx.rectangle(-pw / 2 + 14, -ph / 2 + 18, pw, ph)
    setc(ctx, (0, 0, 0, 0.3))
    ctx.fill()
    ctx.rectangle(-pw / 2, -ph / 2, pw, ph)
    fill_stroke(ctx, '#fbf6e6', 4, LINE)
    for i in range(14):
        yy = -ph / 2 + 150 + i * 62
        ctx.move_to(-pw / 2 + 10, yy)
        ctx.line_to(pw / 2 - 10, yy)
        setc(ctx, (0.45, 0.65, 0.85, 0.5))
        ctx.set_line_width(2)
        ctx.stroke()
    ctx.move_to(-pw / 2 + 110, -ph / 2)
    ctx.line_to(-pw / 2 + 110, ph / 2)
    setc(ctx, (0.85, 0.3, 0.3, 0.6))
    ctx.set_line_width(3)
    ctx.stroke()
    ink, red = '#1f3a7a', '#c62828'
    _text(ctx, 'LAB BOOK  ·  Tara', 30, -ph / 2 + 95, 54, ink, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=1.0)
    rows = [("Guard's salary:", -260, 60, ink, 'l', 0.2), ('₹20 a week', 40, 150, ink, 'l', 0.45),
            ('₹20 × 52 weeks', 0, 300, ink, 'c', 1.0), ('= ₹1,040', 0, 470, red, 'c', 1.9), ('a year!', 0, 560, red, 'c', 2.3)]
    for txt, x, y, col, anc, t0 in rows:
        a = smooth((k * 4.0 - t0) / 0.5)
        if a > 0.01:
            sz = 96 if '1,040' in txt else (78 if '×' in txt else 66)
            _text(ctx, txt, x, -ph / 2 + 150 + y, sz, col, font='Kalam', anchor=anc, weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
    c = smooth((k * 4.0 - 2.6) / 0.6)   # the circle round the total
    if c > 0.01:
        ctx.save()
        ctx.translate(0, -ph / 2 + 150 + 445)
        ctx.scale(300, 120)
        ctx.arc(0, 0, 1, -2.0, -2.0 + 2 * math.pi * 1.08 * c)
        ctx.restore()
        setc(ctx, red)
        ctx.set_line_width(7)
        ctx.stroke()
    ctx.restore()
    # the dustbin, filling up with dried lemons
    bx, by = 800, 1760
    n = int(3 + 22 * smooth(k))
    rr = _rng(9)
    pts = [(bx + rr.uniform(-110, 110), by - 260 - rr.uniform(0, 60) - (i // 6) * 26) for i in range(25)]
    for i, (lx, ly) in enumerate(pts[:n]):
        _lemon(ctx, lx, ly, 26, 0.85, 3)
    poly(ctx, [(bx - 150, by - 280), (bx + 150, by - 280), (bx + 120, by), (bx - 120, by)])
    ctx.set_source(lin_grad(bx - 150, 0, bx + 150, 0, [(0, '#9aa2a8'), (0.4, '#e0e4e8'), (1, '#7d858c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    for i in range(5):
        ctx.move_to(bx - 110 + i * 55, by - 250)
        ctx.line_to(bx - 90 + i * 45, by - 20)
        setc(ctx, (0.3, 0.3, 0.35, 0.4))
        ctx.set_line_width(3)
        ctx.stroke()


# ---------------------------------------------------------------- set: the old bazaar (flashback, tinted sepia)
def bazaar(ctx, t, **kw):
    ctx.rectangle(-400, -600, W + 800, 1400)
    ctx.set_source(lin_grad(0, -200, 0, 900, [(0, '#f6e3b8'), (1, '#e9c98e')]))
    ctx.fill()
    _plaster(ctx, -300, 300, W + 300, 1500, '#d9b27a', seed=5)
    stripes = (('#c0392b', '#f3e2c0'), ('#2e7d6a', '#f3e2c0'), ('#d68910', '#f3e2c0'))
    for i, (c1, c2) in enumerate(stripes):
        x0 = -260 + i * 520
        ctx.rectangle(x0, 460, 480, 940)
        setc(ctx, '#6e4a2a')
        ctx.fill()
        ctx.rectangle(x0 + 20, 480, 440, 900)
        setc(ctx, '#4a3020')
        ctx.fill()
        for j in range(8):   # striped awning
            poly(ctx, [(x0 - 20 + j * 65, 330), (x0 + 45 + j * 65, 330), (x0 + 55 + j * 65, 470), (x0 - 10 + j * 65, 470)])
            fill_stroke(ctx, c1 if j % 2 == 0 else c2, 3, LINE)
        for j in range(4):   # baskets of goods
            bx = x0 + 70 + j * 105
            ellipse(ctx, bx, 1370, 50, 22)
            fill_stroke(ctx, '#a0703e', 3, LINE)
            rr = _rng(i * 7 + j)
            col = ('#e94b3c', '#f4b400', '#27ae60', '#ff7f50')[j]
            for q in range(6):
                ellipse(ctx, bx + rr.uniform(-34, 34), 1350 - rr.uniform(0, 26), 14, 13)
                setc(ctx, col)
                ctx.fill()
        scisets.nimbu_mirchi(ctx, x0 + 400, 470, 1.0, t + i)
    ctx.rectangle(-400, 1400, W + 800, 1200)
    ctx.set_source(lin_grad(0, 1400, 0, H, [(0, '#b89a74'), (1, '#9a7c58')]))
    ctx.fill()


def bazaar_front(ctx, t, **kw):
    # counter planks in front of the shops
    ctx.rectangle(-300, 1400, W + 600, 70)
    fill_stroke(ctx, '#8a5a34', 4, LINE)


SETS['notebook'] = (notebook, None)
SETS['bazaar'] = (bazaar, bazaar_front)


# ---------------------------------------------------------------- boards
def _cloud(ctx, x, y, s, a, col=CHALK):
    for dx, dy, r in ((-40, 0, 36), (0, -20, 46), (44, 0, 36), (0, 10, 40)):
        ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi)
        ctx.new_sub_path()
    setc(ctx, col + (0.85 * a,))
    ctx.set_line_width(5)
    ctx.stroke()
    for i in range(4):
        chalk_line(ctx, [(x - 45 * s + i * 30 * s, y + 55 * s), (x - 55 * s + i * 30 * s, y + 90 * s)], a, 5, (0.6, 0.85, 0.95))


def _tv(ctx, x, y, s, a):
    ctx.rectangle(x - 60 * s, y - 42 * s, 120 * s, 84 * s)
    setc(ctx, CHALK + (0.9 * a,))
    ctx.set_line_width(5)
    ctx.stroke()
    chalk_line(ctx, [(x - 20 * s, y + 42 * s), (x - 34 * s, y + 66 * s)], a, 5)
    chalk_line(ctx, [(x + 20 * s, y + 42 * s), (x + 34 * s, y + 66 * s)], a, 5)
    chalk_line(ctx, [(x - 26 * s, y + 24 * s), (x + 10 * s, y - 26 * s)], a, 6, (0.98, 0.86, 0.45))   # bat
    ctx.arc(x + 28 * s, y + 6 * s, 9 * s, 0, 2 * math.pi)
    setc(ctx, (1, 0.6, 0.5, 0.9 * a))
    ctx.fill()


def board_sales(ctx, t, k):
    """Episode 3: two stalls, one with nimbu-mirchi, one without. Sales move together with rain, cricket and price."""
    ctext(ctx, 'THE EXPERIMENT: 2 STALLS', 540, 400, 58, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    x0, x1, y0, y1 = 150, 960, 560, 1220     # plot box (y1 = baseline)
    chalk_line(ctx, [(x0, y0 - 40), (x0, y1), (x1 + 20, y1)], a, 6)
    ctext(ctx, 'sales', x0 - 10, y0 - 60, 40, a, anchor='l')
    ctext(ctx, 'days', x1 - 40, y1 + 60, 40, a)
    # legend
    chalk_line(ctx, [(x0 + 30, y0 - 115), (x0 + 110, y0 - 115)], a, 8, (0.6, 0.85, 0.95))
    ctext(ctx, 'with guard', x0 + 130, y0 - 102, 38, a, col=(0.6, 0.85, 0.95), anchor='l')
    chalk_line(ctx, [(x0 + 450, y0 - 115), (x0 + 530, y0 - 115)], a, 8, (0.98, 0.86, 0.45))
    ctext(ctx, 'no guard', x0 + 550, y0 - 102, 38, a, col=(0.98, 0.86, 0.45), anchor='l')
    # data: rain on day 3, the India match on day 6, Tara's price cut on day 9
    A = [0.62, 0.66, 0.28, 0.6, 0.64, 0.1, 0.58, 0.62, 0.6, 0.63]
    B = [0.55, 0.6, 0.22, 0.56, 0.58, 0.06, 0.52, 0.56, 0.95, 0.97]
    n = len(A)
    X = [x0 + 40 + i * (x1 - x0 - 60) / (n - 1) for i in range(n)]
    Y = lambda v: y1 - 20 - v * (y1 - y0 - 40)
    b = smooth((k * 6 - 1.0) / 3.6)
    chalk_line(ctx, [(X[i], Y(A[i])) for i in range(n)], b, 8, (0.6, 0.85, 0.95))
    chalk_line(ctx, [(X[i], Y(B[i]) + 8) for i in range(n)], b, 8, (0.98, 0.86, 0.45))
    # icons appear as the lines reach them
    c1 = smooth((b - 0.2) / 0.08)
    _cloud(ctx, X[2], Y(0.0) + 120, 0.8, c1)
    ctext(ctx, 'rain', X[2], Y(0.0) + 220, 40, c1, col=(0.6, 0.85, 0.95))
    c2 = smooth((b - 0.53) / 0.08)
    _tv(ctx, X[5], Y(0.0) + 110, 0.85, c2)
    ctext(ctx, 'India match', X[5], Y(0.0) + 220, 40, c2, col=(1, 0.6, 0.5))
    c3 = smooth((b - 0.86) / 0.08)
    ctext(ctx, '₹15 to ₹10', X[8] - 40, Y(1.0) - 10, 46, c3, col=(0.6, 0.95, 0.6))
    ctext(ctx, 'sold out!', X[8] - 30, Y(0.0) + 150, 46, c3, col=(0.6, 0.95, 0.6))
    d = smooth(k * 6 - 5.0)
    ctext(ctx, 'What moved sales:', 540, 1620, 50, d)
    ctext(ctx, 'rain · cricket · price', 540, 1700, 62, d, col=(0.98, 0.86, 0.45))


def _bug(ctx, x, y, s, a):
    ellipse(ctx, x, y, 22 * s, 14 * s)
    setc(ctx, CHALK + (0.9 * a,))
    ctx.set_line_width(4)
    ctx.stroke()
    for side in (-1, 1):
        ellipse(ctx, x - 6 * s, y - 20 * s * side, 16 * s, 8 * s)
        ctx.stroke()


def _tick(ctx, x, y, a, good=True):
    if good:
        chalk_line(ctx, [(x - 30, y), (x - 6, y + 26), (x + 36, y - 30)], a, 9, (0.6, 0.95, 0.6))
    else:
        chalk_line(ctx, [(x - 28, y - 28), (x + 28, y + 28)], a, 9, (1, 0.5, 0.45))
        chalk_line(ctx, [(x + 28, y - 28), (x - 28, y + 28)], a, 9, (1, 0.5, 0.45))


def board_insects(ctx, t, k):
    """Episode 3: what the charm really does. Keeps insects away? Calms you down? Sells biscuits?"""
    ctext(ctx, 'WHAT DOES THE GUARD DO?', 540, 400, 58, smooth(k * 6))
    rows = [('keeps insects away?', 'little evidence', 0.8, None), ('makes you feel calm?', 'yes, feelings are real', 2.4, True),
            ('sells biscuits?', 'no!', 3.8, False)]
    for i, (q, ans, t0, good) in enumerate(rows):
        a = smooth(k * 6 - t0)
        y = 620 + i * 330
        ctext(ctx, q, 140, y, 56, a, anchor='l')
        ctext(ctx, ans, 220, y + 90, 46, smooth(k * 6 - t0 - 0.6),
              col=(0.98, 0.86, 0.45) if good is None else ((0.6, 0.95, 0.6) if good else (1, 0.6, 0.5)), anchor='l')
        b = smooth(k * 6 - t0 - 0.8)
        if good is None:
            r = _rng(5)
            for j in range(5):
                _bug(ctx, 860 + r.uniform(-60, 60) + 20 * math.sin(t * 3 + j), y + 30 + r.uniform(-50, 50), 0.9, a)
            ctext(ctx, '?', 960, y + 60, 90, b, col=(0.98, 0.86, 0.45))
        elif good:
            ctx.save()   # a chalk heart
            ctx.translate(880, y + 30)
            ctx.move_to(0, 40)
            ctx.curve_to(-70, -10, -40, -70, 0, -30)
            ctx.curve_to(40, -70, 70, -10, 0, 40)
            ctx.restore()
            setc(ctx, (1, 0.6, 0.7, 0.9 * a))
            ctx.set_line_width(6)
            ctx.stroke()
            _tick(ctx, 990, y + 30, b, True)
        else:
            ctx.rectangle(820, y - 20, 110, 70)   # a biscuit packet
            setc(ctx, CHALK + (0.9 * a,))
            ctx.set_line_width(5)
            ctx.stroke()
            ctext(ctx, 'biscuit', 875, y + 26, 30, a)
            _tick(ctx, 990, y + 20, b, False)


BOARDS['sales'] = board_sales
BOARDS['insects'] = board_insects


# ================================================================ the episode
EP = Episode(
    id='wos03', title='The Lemon Security Guard', subtitle='The Ways of Superstitions · Episode 3',
    nugget="Feeling safe and being safe are two different experiments.",
    nugget_sub="Kaalu's Rule #3. For safety, use a lock. For sales, use a good price.",
    source='', tod='morning', rain=False, seed=13,
    quotes=[("Small rituals before a stressful task can lower anxiety.", "A. W. Brooks et al., 2016, rituals and performance"),
            ("Fishermen used magic for the risky open sea, but not for the calm lagoon.",
             "B. Malinowski, Magic, Science and Religion, 1948")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('k1', 'kaalu', "Meet the hardest-working security guard in Gully number seven."),
    ('k2', 'kaalu', "[sarcastic]One lemon. Seven chillies. [sure]Salary: twenty rupees a week."),
    ('p1', 'pappu', "[disappointed]Uff... no customers. Sales are down. [sad]Bechara guard is tired."),
    ('p2', 'pappu', "[sure]Fresh nimbu, fresh mirchi! [excited]Nimbu-mirchi keeps away nazar, the evil eye! [sure]Arre, it's tested over generations!"),
    ('t1', 'tara', "[curious]Hmm... Chacha? [question]How do we know?"),
    ('k3', 'kaalu', "So Tara ran an experiment. Two stalls, same lane. [sure]One with a guard... [sarcastic]one without."),
    ('k4', 'kaalu', "Sales went up and down together. [disappointed]When it rained, both fell."),
    ('k5', 'kaalu', "[shock]During the India match, both crashed! [surprised]And when Tara cut her price... she sold out."),
    ('k6', 'kaalu', "[sure]Sales listen to weather, cricket and price. [sarcastic]Not chillies."),
    ('t2', 'tara', "[sure]Chacha, twenty rupees a week is over a thousand rupees a year! [disappointed]On lemons that go in the bin."),
    ('p3', 'pappu', "[shock]Ek hazaar?! [sad]Hey Bhagwan..."),
    ('d1', 'dadi', "[kind]Arre beta, shopkeepers always worried about jealousy, and bad days."),
    ('d2', 'dadi', "Nazar was a name for that worry. [kind]Hanging a charm was a way to say, I'm scared, out loud... and feel better."),
    ('k7', 'kaalu', "Some say it keeps insects away. [sarcastic]There's little evidence even for that."),
    ('k8', 'kaalu', "But it does make people feel calm. [kind]And feelings are real. [sarcastic]They just don't sell biscuits."),
    ('k9', 'kaalu', "[sarcastic]So the guard got a promotion. From security... [excited]to sales!"),
    ('p4', 'pappu', "[joy]Arre wah! Fresh shikanji! Only ten rupees!"),
    ('t3', 'tara', "[joy]Next customer, please!"),
    ('k10', 'kaalu', "Kaalu's Rule number three. Feeling safe and being safe are two different experiments."),
    ('k11', 'kaalu', "For safety, use a lock. [sure]For sales, use a good price. [neutral]This was The Ways of Superstitions."),
])

FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))   # board draws in step with the lines
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
SHOP = (560, 1700)
K_SHOP = lambda **k: Actor('kaalu', 'sit', at=(880, 1330), scale=0.75, **k)

# ---- title: the store, the guard swinging on duty
EP.shot('title', dur=6.6, set='store', cam=move((540, 1080, 1.0), (540, 1000, 1.1)), music='intro',
        sfx=[(0.3, 'birds'), (0.5, 'shutter')], actors=[K_SHOP(eye=0.6, smile=0.3, look=(-0.6, -0.6))])

# ---- cold open: meet the guard; Kaalu salutes
EP.shot('guard', lines=['k1', 'k2'], pre=0.4, post=0.8, set='store', music='playful', card='SECURITY GUARD · Est. every Saturday',
        cam=move((540, 480, 3.0), (600, 1000, 1.1), 2.8, 5.8), sfx=[(0.3, 'bell'), (6.0, 'ting')],
        actors=[K_SHOP(look=(-0.7, -0.7), smile=0.5, paw_raise=lambda tl, d: smooth((tl - 5.6) / 0.4), eye=0.8)])

# ---- the belief: an empty shop, a tired guard, a fresh lemon
EP.shot('empty', lines=['p1'], pre=0.5, post=0.5, set='store', music='sad',
        cam=move((560, 1150, 1.15), (560, 1150, 1.3)), sfx=[(0.3, 'tap'), (2.0, 'tap')],
        actors=[Actor('pappu', 'stand', at=SHOP, scale=1.0, arms='chin', expr='worried', look=(0.2, -0.8), turn=0.1, lean=0.04),
                K_SHOP(eye=0.5, smile=0.2, look=(-0.8, 0))])
EP.shot('fresh', lines=['p2'], pre=0.3, post=0.5, set='store', music='tension',
        cam=move((600, 1150, 1.3), (600, 1120, 1.5), shake=lambda tl, d: 0.3 if tl > d - 3.0 else 0),
        actors=[Actor('pappu', 'stand', at=SHOP, scale=1.0, prop=lambda tl, d: LEMON, arms=lambda tl, d: 'give' if tl < 2.2 else 'point_up',
                      expr=lambda tl, d: 'proud' if tl < 2.2 else 'angry', look=(0.5, -0.4), turn=0.3,
                      jump=lambda tl, d: 0.15 * abs(math.sin(tl * 6)) if tl > d - 3.0 else 0),
                K_SHOP(eye=0.5, smile=0.2, look=(-0.8, 0))])
EP.shot('tara_asks', lines=['t1'], pre=0.5, post=0.8, set='store', music='reveal',
        cam=move((420, 1250, 1.15), (330, 1300, 1.3)),
        actors=[Actor('pappu', 'stand', at=SHOP, scale=1.0, prop=lambda tl, d: LEMON, arms='give', expr='tense', look=(-0.8, 0.3), turn=-0.4),
                K_SHOP(eye=0.8, smile=0.5, look=(-0.8, 0.2)),
                Actor('tara', 'stand', at=(250, 1960), scale=1.05, front=True, arms='book', book=True, expr='curious',
                      look=(0.7, -0.4), turn=0.35, tilt=0.06)])

# ---- the experiment: Tara's stall, no guard
EP.shot('stall', lines=['k3'], pre=0.5, post=0.5, set='lane', card='Experiment: 2 stalls, 1 guard', music='playful',
        cam=move((560, 1350, 1.15), (560, 1380, 1.25)), sfx=[(0.2, 'birds')],
        props_front=[('stall', 520, 1800, 1.0, {'sign': 'NIMBU PAANI  ₹15'})],
        actors=[Actor('tara', 'stand', at=(440, 1690), scale=0.9, arms='cheer', wave=1.0, expr='joy', look=(0.3, -0.3)),
                Actor('kaalu', 'sit', at=(260, 1760), scale=0.7, eye=0.7, smile=0.4, look=(0.6, -0.3))])

# ---- Kaalu's Lab
EP.shot('lab_sales', lines=['k4', 'k5', 'k6'], pre=1.0, post=1.4, board='sales', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk'), (6.0, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])

# ---- the money maths
EP.shot('notebook', lines=['t2'], pre=0.5, post=0.8, set='notebook', k=FILL, music='reveal',
        cam=move((540, 1000, 1.0), (540, 980, 1.08)), sfx=[(0.6, 'chalk'), (3.2, 'chalk')])
EP.shot('gulp', lines=['p3'], pre=0.2, post=0.6, set='store',
        cam=move((560, 1080, 1.6), (560, 1080, 1.75)), sfx=[(0.2, 'gulp')],
        actors=[Actor('pappu', 'stand', at=SHOP, scale=1.0, arms='chin', expr=lambda tl, d: 'shock' if tl < 1.4 else 'worried',
                      jump=lambda tl, d: 0.3 if 0.1 < tl < 0.45 else 0, sweat=1.0, look=(0, -0.2))])

# ---- why did people believe it? Dadi at the counter
EP.shot('dadi', lines=['d1'], pre=0.6, post=0.5, set='store', music='calm', fade=True,
        cam=move((480, 1300, 1.1), (440, 1320, 1.25)),
        actors=[Actor('pappu', 'stand', at=(680, 1700), scale=1.0, arms='hips', expr='worried', look=(-0.8, 0.3), turn=-0.4),
                Actor('dadi', 'stand', at=(330, 1900), scale=0.97, front=True, arms='shell', expr='kind', look=(0.6, -0.3), turn=0.3)])
EP.shot('flashback', lines=['d2'], pre=0.8, post=1.0, set='bazaar', tint=(1.06, 0.92, 0.72), fade=True, music='tension',
        cam=move((540, 1050, 1.0), (440, 1080, 1.15)),
        actors=[Actor('oldshop', 'stand', at=(300, 1580), scale=0.9, front=True, arms='pray', expr='worried', sweat=1.0, look=(0.8, -0.1), turn=0.3),
                Actor('neighbour', 'stand', at=(800, 1580), scale=0.9, front=True, arms='hips', expr='smug', look=(-0.9, 0.0), turn=-0.4)])

# ---- Lab: what the charm really does
EP.shot('lab_insects', lines=['k7', 'k8'], pre=0.5, post=1.4, board='insects', k=FILL, flash=0.3, music='playful',
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- punchline: the guard's promotion, a queue at the stall
QUEUE = [Actor(c, 'walk', at=(x0, 1770), to=(x1, 1770), move=(t0, t0 + 2.6), scale=0.82, expr='happy',
               look=(0.8, -0.2), turn=0.3)
         for c, x0, x1, t0 in (('cust_a', -150, 500, 0.6), ('cust_b', -300, 380, 1.4))]
EP.shot('promo', lines=['k9', 'p4', 't3'], pre=0.5, post=0.8, set='lane', music='finale',
        cam=move((560, 1330, 1.08), (540, 1360, 1.0)), sfx=[(0.2, 'birds'), (4.5, 'pop')],
        props_front=[('stall', 680, 1800, 1.0, {'sign': 'FRESH SHIKANJI  ₹10'})],
        actors=[Actor('tara', 'stand', at=(720, 1690), scale=0.9, arms=lambda tl, d: 'wave' if tl > d - 2.2 else 'hips', wave=1.0,
                      expr='joy', look=(-0.7, -0.2), turn=-0.3),
                Actor('pappu', 'stand', at=(200, 1850), scale=1.0, front=True, prop=lambda tl, d: GLASS,
                      arms=lambda tl, d: ((0.12, 0.08), (2.2, 1.4)) if tl < 3.0 else 'give',
                      expr=lambda tl, d: 'happy' if tl < 3.0 else 'joy', look=(0.5, -0.3), turn=0.3,
                      jump=lambda tl, d: 0.25 * abs(math.sin(tl * 4.5)) if 3.2 < tl < 4.6 else 0),
                Actor('kaalu', 'sit', at=(990, 1830), scale=0.66, eye=0.6, smile=0.6, look=(-0.6, -0.3))] + QUEUE)

# ---- Kaalu's Rule
EP.shot('end', lines=['k10', 'k11'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
