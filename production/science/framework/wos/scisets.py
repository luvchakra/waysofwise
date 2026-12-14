"""Sets for The Ways of Superstitions (Gully No. 7). Each set is (back(ctx, t, **kw), front(ctx, t, **kw) or None).
World frame is 1080x1920 at zoom 1, like the alley.
"""
import math, random
import cairo
from .art import setc, mix, ellipse, fill_stroke, rad_grad, lin_grad, poly, hexc, LINE, cat_sit, KAALU
from .sets import smooth, lerp, sky, TOD
from .people import fish

W, H = 1080, 1920
CHALK = (0.96, 0.95, 0.9)


def _rng(seed):
    return random.Random(seed)


def _plaster(ctx, x0, y0, x1, y1, base, seed=3, blot=0.06):
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    ctx.set_source(lin_grad(0, y0, 0, y1, [(0, mix(base, '#ffffff', 0.08)), (1, mix(base, '#000000', 0.12))]))
    ctx.fill()
    r = _rng(seed)
    for _ in range(40):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        ctx.set_source(rad_grad(x, y, 1, r.uniform(30, 120), [(0, mix(base, '#000000', 0.25)[:3] + (blot,)), (1, (0, 0, 0, 0))]))
        ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
        ctx.fill()


def _text(ctx, txt, x, y, size, col, font='Yatra One', anchor='c', weight=cairo.FONT_WEIGHT_NORMAL, outline=None, alpha=1.0):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, weight)
    ctx.set_font_size(size)
    e = ctx.text_extents(txt)
    dx = {'c': -e.x_advance / 2, 'l': 0, 'r': -e.x_advance}[anchor]
    ctx.move_to(x + dx, y)
    ctx.text_path(txt)
    if outline:
        setc(ctx, outline, alpha)
        ctx.set_line_width(size * 0.12)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke_preserve()
    setc(ctx, col, alpha)
    ctx.fill()
    return e.x_advance


def _street(ctx, y0, col='#9a8a78'):
    ctx.rectangle(-300, y0, W + 600, H + 400 - y0)
    ctx.set_source(lin_grad(0, y0, 0, H, [(0, mix(col, '#000000', 0.1)), (1, mix(col, '#ffffff', 0.08))]))
    ctx.fill()
    r = _rng(9)
    for _ in range(70):
        x, y = r.uniform(-200, W + 200), r.uniform(y0 + 10, H + 300)
        k = (y - y0) / (H - y0 + 1)
        ellipse(ctx, x, y, 20 + 30 * k, 6 + 10 * k)
        setc(ctx, mix(col, '#000000', 0.18)[:3] + (0.5,))
        ctx.fill()


def nimbu_mirchi(ctx, x, y, s, t):
    sw = math.sin(t * 1.7) * 0.06
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(sw)
    ctx.move_to(0, 0)
    ctx.line_to(0, 150 * s)
    setc(ctx, '#3a2a20')
    ctx.set_line_width(2 * s)
    ctx.stroke()
    ellipse(ctx, 0, 40 * s, 26 * s, 22 * s)
    ctx.set_source(rad_grad(-8 * s, 32 * s, 2, 28 * s, [(0, '#fff7a0'), (1, '#e3c51a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    for k in range(7):
        yy = 72 * s + k * 13 * s
        ctx.move_to(-4 * s, yy)
        ctx.curve_to(-18 * s, yy + 4 * s, -22 * s, yy + 10 * s, -30 * s, yy + 14 * s)
        ctx.curve_to(-18 * s, yy + 12 * s, -8 * s, yy + 10 * s, 4 * s, yy + 6 * s)
        ctx.close_path()
        fill_stroke(ctx, '#3a9a3a', 2 * s, LINE)
    ctx.restore()


# ---------------------------------------------------------------- Pappu General Store (front view)
def store(ctx, t, shutter=0.0, sign=True, **kw):
    _plaster(ctx, -300, -400, W + 300, 1720, '#e8b66a', seed=4)
    # roof slab + rolled shutter
    ctx.rectangle(-300, 300, W + 600, 40)
    setc(ctx, '#b88a4a')
    ctx.fill()
    if sign:
        ctx.rectangle(60, 120, 960, 190)
        ctx.set_source(lin_grad(0, 120, 0, 310, [(0, '#2f6fb0'), (1, '#1f4f86')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(6)
        ctx.stroke()
        ctx.rectangle(76, 136, 928, 158)
        setc(ctx, '#f4d35e')
        ctx.set_line_width(4)
        ctx.stroke()
        _text(ctx, 'PAPPU GENERAL STORE', 540, 222, 76, '#fff4d0', outline='#13345c')
        _text(ctx, 'पप्पू जनरल स्टोर', 540, 282, 44, '#f4d35e', outline='#13345c')
    # opening
    ox0, ox1, oy0, oy1 = 110, 970, 380, 1500
    ctx.rectangle(ox0 - 20, oy0 - 20, ox1 - ox0 + 40, oy1 - oy0 + 20)
    setc(ctx, '#7a5432')
    ctx.fill()
    ctx.rectangle(ox0, oy0, ox1 - ox0, oy1 - oy0)
    ctx.set_source(lin_grad(0, oy0, 0, oy1, [(0, '#3a2a22'), (1, '#5a4434')]))
    ctx.fill()
    # shelves full of colour
    r = _rng(11)
    pal = ['#e94b3c', '#f4b400', '#2e86de', '#27ae60', '#8e44ad', '#ff7f50', '#f8f1e5', '#16a085', '#d35400']
    for row in range(4):
        sy = oy0 + 220 + row * 240
        ctx.rectangle(ox0, sy, ox1 - ox0, 18)
        setc(ctx, '#a0703e')
        ctx.fill()
        x = ox0 + 12
        while x < ox1 - 60:
            w = r.uniform(40, 90)
            h = r.uniform(80, 180)
            c = r.choice(pal)
            if r.random() < 0.35:   # glass jar with lid
                ctx.rectangle(x, sy - h, w, h)
                setc(ctx, (0.85, 0.92, 0.95, 0.35))
                ctx.fill_preserve()
                setc(ctx, LINE)
                ctx.set_line_width(2.5)
                ctx.stroke()
                for k in range(int(h / 22)):
                    ellipse(ctx, x + r.uniform(10, w - 10), sy - 10 - k * 20, 9, 8)
                    setc(ctx, c)
                    ctx.fill()
                ctx.rectangle(x - 3, sy - h - 14, w + 6, 16)
                fill_stroke(ctx, '#d64535', 2.5, LINE)
            else:
                ctx.rectangle(x, sy - h, w, h)
                ctx.set_source(lin_grad(x, 0, x + w, 0, [(0, mix(c, '#ffffff', 0.2)), (1, mix(c, '#000000', 0.2))]))
                ctx.fill_preserve()
                setc(ctx, LINE)
                ctx.set_line_width(2.5)
                ctx.stroke()
                ctx.rectangle(x + 8, sy - h * 0.65, w - 16, h * 0.25)
                setc(ctx, (1, 1, 1, 0.75))
                ctx.fill()
            x += w + r.uniform(4, 12)
    # hanging chip strips on both sides
    for side_x in (ox0 + 40, ox1 - 90):
        for k in range(6):
            y = oy0 + 30 + k * 70
            ctx.rectangle(side_x, y, 50, 62)
            fill_stroke(ctx, pal[(k * 3 + (side_x > 500)) % len(pal)], 2.5, LINE)
    # rolled shutter
    ctx.rectangle(ox0 - 30, oy0 - 50, ox1 - ox0 + 60, 60 + shutter * (oy1 - oy0))
    ctx.set_source(lin_grad(0, oy0 - 50, 0, oy0 + 10, [(0, '#9aa2a8'), (0.5, '#d0d6da'), (1, '#7d858c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    nimbu_mirchi(ctx, 540, oy0 + 10, 1.2, t)
    _street(ctx, 1700, '#a39280')


def store_front(ctx, t, counter=True, **kw):
    if not counter:
        return
    # wooden counter across the front with sweet jars
    ctx.rectangle(60, 1340, 960, 380)
    ctx.set_source(lin_grad(0, 1340, 0, 1720, [(0, '#b07a44'), (1, '#7a4e28')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()
    ctx.rectangle(40, 1320, 1000, 40)
    fill_stroke(ctx, '#c98e52', 5, LINE)
    for k in range(5):
        ctx.rectangle(100 + k * 180, 1400, 150, 260)
        setc(ctx, (0, 0, 0, 0.12))
        ctx.fill()
    cols = ['#f06292', '#ffca28', '#81c784', '#4fc3f7']
    for k, c in enumerate(cols):
        x = 140 + k * 70
        ctx.rectangle(x, 1220, 56, 100)
        setc(ctx, (0.85, 0.92, 0.95, 0.4))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
        r = _rng(k)
        for j in range(7):
            ellipse(ctx, x + r.uniform(12, 44), 1300 - j * 11, 9, 8)
            setc(ctx, c)
            ctx.fill()
        ctx.rectangle(x - 4, 1206, 64, 18)
        fill_stroke(ctx, '#d64535', 3, LINE)
    # old steel scale on the right
    ctx.rectangle(780, 1270, 160, 50)
    fill_stroke(ctx, '#c9ced6', 4, LINE)
    ellipse(ctx, 860, 1250, 70, 18)
    fill_stroke(ctx, '#dfe3e8', 4, LINE)


# ---------------------------------------------------------------- Kaalu's Lab: rooftop chalkboard world
def lab(ctx, t, board=None, k=1.0, **kw):
    ctx.rectangle(-400, -600, W + 800, H + 1200)
    ctx.set_source(rad_grad(540, 860, 100, 1300, [(0, '#2f5a4c'), (0.7, '#203f36'), (1, '#142a24')]))
    ctx.fill()
    r = _rng(21)
    for _ in range(60):   # chalk smudges
        x, y = r.uniform(-100, W + 100), r.uniform(-100, H)
        ctx.set_source(rad_grad(x, y, 1, r.uniform(40, 160), [(0, (1, 1, 1, 0.035)), (1, (1, 1, 1, 0))]))
        ctx.paint()
    # wooden frame and chalk ledge
    for (x0, y0, w, h) in ((-400, -600, W + 800, 640), (-400, 1720, W + 800, 900)):
        pass
    ctx.rectangle(-400, 1700, W + 800, 60)
    ctx.set_source(lin_grad(0, 1700, 0, 1760, [(0, '#b07a44'), (1, '#6e4524')]))
    ctx.fill()
    ctx.rectangle(-400, 1760, W + 800, 600)
    setc(ctx, '#3a2a22')
    ctx.fill()
    for k_, c in enumerate(('#ffffff', '#f7d774', '#f48fb1')):
        ctx.rectangle(720 + k_ * 70, 1686, 50, 16)
        fill_stroke(ctx, c, 2, LINE)
    if board and board in BOARDS:
        ctx.save()   # board content sits between the captions (top) and the ledge (bottom)
        ctx.translate(540, 1130)
        ctx.scale(0.88, 0.88)
        ctx.translate(-540, -960)
        BOARDS[board](ctx, t, k)
        ctx.restore()


def chalk_line(ctx, pts, k=1.0, w=6, col=CHALK, a=0.92):
    """Draw a polyline up to fraction k of its length, a bit wobbly, like chalk."""
    if k <= 0:
        return
    L = [0.0]
    for i in range(1, len(pts)):
        L.append(L[-1] + math.dist(pts[i - 1], pts[i]))
    tot = L[-1] * min(k, 1)
    ctx.move_to(*pts[0])
    for i in range(1, len(pts)):
        if L[i] <= tot:
            ctx.line_to(*pts[i])
        else:
            f = (tot - L[i - 1]) / max(L[i] - L[i - 1], 1e-6)
            ctx.line_to(lerp(pts[i - 1][0], pts[i][0], f), lerp(pts[i - 1][1], pts[i][1], f))
            break
    setc(ctx, col[:3] + (a,) if len(col) == 3 else col)
    ctx.set_line_width(w)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()


def ctext(ctx, txt, x, y, size, a=1.0, col=CHALK, anchor='c', font='Kalam'):
    if a <= 0.01:
        return
    _text(ctx, txt, x, y, size, col, font=font, anchor=anchor, weight=cairo.FONT_WEIGHT_BOLD, alpha=a)


def _cat_icon(ctx, x, y, s, a=1.0, col=CHALK):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ellipse(ctx, 0, 10, 26, 22)
    ctx.move_to(-22, -4); ctx.line_to(-18, -30); ctx.line_to(-6, -16)
    ctx.move_to(22, -4); ctx.line_to(18, -30); ctx.line_to(6, -16)
    ctx.restore()
    setc(ctx, col[:3] + (a,))
    ctx.set_line_width(5)
    ctx.stroke()


def board_tally(ctx, t, k):
    days = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN']
    cat_days = {0, 2, 4, 5}
    bad = {0: 1, 1: 1, 2: 0, 3: 1, 4: 1, 5: 0, 6: 0}    # bad things per day, roughly equal on cat / no-cat days
    ctext(ctx, "TARA'S LAB BOOK: ONE WEEK", 540, 420, 58, smooth(k * 6))
    ctext(ctx, 'Kaalu crossed', 420, 540, 44, smooth(k * 6 - 0.5), col=(0.98, 0.86, 0.45))
    ctext(ctx, 'No Kaalu', 790, 540, 44, smooth(k * 6 - 0.5), col=(0.6, 0.85, 0.95))
    chalk_line(ctx, [(300, 570), (960, 570)], smooth(k * 5 - 0.5))
    chalk_line(ctx, [(610, 480), (610, 1330)], smooth(k * 5 - 0.6))
    for i, d in enumerate(days):
        ki = k * 9 - 1.2 - i * 0.55
        y = 640 + i * 96
        ctext(ctx, d, 200, y + 14, 40, smooth(ki), anchor='c')
        col_x = 420 if i in cat_days else 790
        _cat_icon(ctx, col_x - 60, y, 0.8, smooth(ki)) if i in cat_days else None
        if bad[i]:
            a = smooth(ki - 0.4)
            # a chalk lightning bolt = something went wrong
            bx = col_x + 30
            chalk_line(ctx, [(bx, y - 30), (bx - 16, y + 2), (bx + 4, y + 2), (bx - 12, y + 34)], a, 6, (1.0, 0.55, 0.45))
    # Tuesday flat tyre circled
    tue = smooth(k * 9 - 6.3)
    if tue > 0:
        ctx.save()
        ctx.translate(800, 736)
        ctx.scale(150, 52)
        ctx.arc(0, 0, 1, -0.5, -0.5 + 2 * math.pi * tue)
        ctx.restore()
        setc(ctx, (1, 0.86, 0.4, 0.95))
        ctx.set_line_width(5)
        ctx.stroke()
        ctext(ctx, 'flat tyre!', 870, 700, 36, tue, col=(1, 0.86, 0.4))
    tot = smooth(k * 9 - 7.2)
    chalk_line(ctx, [(300, 1340), (960, 1340)], tot)
    ctext(ctx, '3 bad days', 420, 1420, 52, tot, col=(0.98, 0.86, 0.45))
    ctext(ctx, '3 bad days', 790, 1420, 52, tot, col=(0.6, 0.85, 0.95))
    ctext(ctx, 'SAME!', 610, 1530, 78, smooth(k * 9 - 7.8), col=(1, 0.6, 0.5))


def board_brain(ctx, t, k):
    # a chalk brain with one bright memory and ninety-nine faded ones
    a = smooth(k * 5)
    cx, cy = 540, 760
    pts = []
    for i in range(80):
        ang = i / 79 * 2 * math.pi
        rr = 230 + 18 * math.sin(ang * 9)
        pts.append((cx + math.cos(ang) * rr * 1.15, cy + math.sin(ang) * rr * 0.85))
    chalk_line(ctx, pts, a, 7)
    for j in range(3):
        sp = [(cx - 160 + j * 110 + 30 * math.sin(i * 0.8), cy - 130 + i * 30) for i in range(10)]
        chalk_line(ctx, sp, smooth(k * 5 - 0.4 - j * 0.2), 5, (0.9, 0.9, 0.86), 0.5)
    ctext(ctx, 'PATTERN MACHINE', 540, 450, 60, smooth(k * 5 - 0.3), col=(0.98, 0.86, 0.45))
    # the 1 remembered
    b = smooth(k * 5 - 1.2)
    _cat_icon(ctx, 470, 760, 1.6, b, (1, 0.86, 0.4))
    chalk_line(ctx, [(560, 720), (540, 760), (566, 760), (546, 800)], b, 7, (1, 0.55, 0.45))
    ctext(ctx, '1 time: REMEMBERED', 540, 1110, 52, b, col=(1, 0.86, 0.4))
    # the 99 forgotten (faint dots that fade)
    c = smooth(k * 5 - 2.2)
    r = _rng(5)
    for i in range(99):
        x, y = r.uniform(170, 910), r.uniform(1160, 1380)
        ellipse(ctx, x, y, 7, 7)
        setc(ctx, (1, 1, 1, 0.45 * c * (1 - 0.6 * smooth(k * 5 - 3.2))))
        ctx.fill()
    ctext(ctx, '99 times: forgotten', 540, 1450, 48, c * (1 - 0.5 * smooth(k * 5 - 3.2)), col=(0.75, 0.75, 0.72))
    ctext(ctx, 'CONFIRMATION BIAS', 540, 1590, 70, smooth(k * 5 - 3.6), col=(1, 0.6, 0.5))


def board_map(ctx, t, k):
    ctext(ctx, 'WHAT REALLY MADE HIM LATE?', 540, 420, 54, smooth(k * 6))
    home, bank = (220, 1300), (860, 700)
    ctext(ctx, 'HOME', home[0], home[1] + 90, 44, smooth(k * 6 - 0.3))
    ctext(ctx, 'BANK', bank[0], bank[1] - 70, 44, smooth(k * 6 - 0.3))
    chalk_line(ctx, [(home[0] - 50, home[1] + 40), (home[0] - 50, home[1] - 20), (home[0], home[1] - 60), (home[0] + 50, home[1] - 20),
                     (home[0] + 50, home[1] + 40), (home[0] - 50, home[1] + 40)], smooth(k * 6 - 0.2))
    chalk_line(ctx, [(bank[0] - 60, bank[1] + 50), (bank[0] - 60, bank[1] - 20), (bank[0] + 60, bank[1] - 20), (bank[0] + 60, bank[1] + 50),
                     (bank[0] - 60, bank[1] + 50)], smooth(k * 6 - 0.2))
    # the short road, with a cat on it
    chalk_line(ctx, [(home[0] + 60, home[1] - 40), (bank[0] - 70, bank[1] + 40)], smooth(k * 6 - 1.0), 6)
    _cat_icon(ctx, 540, 1000, 1.3, smooth(k * 6 - 1.5), (1, 0.86, 0.4))
    ctext(ctx, '1 km', 470, 1080, 40, smooth(k * 6 - 1.5))
    # the long detour
    pts = []
    for i in range(60):
        u = i / 59
        pts.append((lerp(home[0], bank[0], u) - 260 * math.sin(u * math.pi) - 40, lerp(home[1], bank[1], u) + 340 * math.sin(u * math.pi * 0.9)))
    chalk_line(ctx, pts, smooth(k * 4 - 1.6), 6, (1, 0.6, 0.5))
    ctext(ctx, '3 km detour', 260, 1600, 48, smooth(k * 4 - 2.2), col=(1, 0.6, 0.5))
    # a clock that spins
    cx, cy = 820, 1400
    a = smooth(k * 4 - 2.0)
    if a > 0:
        ctx.arc(cx, cy, 110, 0, 2 * math.pi)
        setc(ctx, CHALK + (0.9 * a,))
        ctx.set_line_width(6)
        ctx.stroke()
        hand = -math.pi / 2 + k * 18
        chalk_line(ctx, [(cx, cy), (cx + math.cos(hand) * 85, cy + math.sin(hand) * 85)], a, 6)
        chalk_line(ctx, [(cx, cy), (cx + math.cos(hand / 12) * 55, cy + math.sin(hand / 12) * 55)], a, 8)


def board_world(ctx, t, k):
    ctext(ctx, 'SAME CAT, DIFFERENT PR TEAM', 540, 420, 54, smooth(k * 6))
    # Europe (left) and Japan (right)
    for x, lab_, verdict, col, d in ((300, 'Old Europe', 'UNLUCKY', (1, 0.55, 0.45), 0.6), (780, 'Japan', 'LUCKY!', (0.6, 0.95, 0.6), 1.8)):
        a = smooth(k * 5 - d)
        ctx.arc(x, 820, 190, 0, 2 * math.pi)
        setc(ctx, CHALK + (0.8 * a,))
        ctx.set_line_width(6)
        ctx.stroke()
        _cat_icon(ctx, x, 830, 2.4, a)
        ctext(ctx, lab_, x, 1100, 52, a)
        ctext(ctx, verdict, x, 1200, 66, smooth(k * 5 - d - 0.5), col=col)
    ctext(ctx, 'Kaalu: just hungry', 540, 1430, 56, smooth(k * 5 - 3.2), col=(0.98, 0.86, 0.45))


def board_nose(ctx, t, k):
    """Episode 2: a sneeze is the nose's emergency cleaning system."""
    ctext(ctx, "YOUR NOSE'S ALARM SYSTEM", 540, 420, 56, smooth(k * 6))
    a = smooth(k * 6 - 0.3)
    # a big chalk nose in profile
    chalk_line(ctx, [(330, 560), (380, 760), (470, 980), (520, 1060), (470, 1090), (380, 1080), (330, 1070)], a, 8)
    # dust, pollen, pepper, cold air drifting in
    items = [('dust', (0.85, 0.85, 0.8)), ('pollen', (0.98, 0.86, 0.45)), ('pepper', (1, 0.6, 0.5)), ('cold air', (0.6, 0.85, 0.95))]
    for i, (w, col) in enumerate(items):
        b = smooth(k * 7 - 1.0 - i * 0.45)
        x = 900 - 300 * b
        y = 620 + i * 120
        r = _rng(40 + i)
        for _ in range(7):
            ellipse(ctx, x + r.uniform(-40, 40), y + r.uniform(-18, 18), 6, 6)
            setc(ctx, col + (0.9 * b,))
            ctx.fill()
        ctext(ctx, w, 880, y + 12, 40, b, col=col)
    # the nerve alarm to the brain
    c = smooth(k * 6 - 3.2)
    chalk_line(ctx, [(420, 900), (360, 760), (300, 620), (260, 520)], c, 6, (1, 0.86, 0.4))
    ctext(ctx, 'ALARM!', 250, 480, 50, c, col=(1, 0.86, 0.4))
    # WHOOSH out
    d = smooth(k * 6 - 4.2)
    for j in range(5):
        chalk_line(ctx, [(520, 1070 + j * 18), (520 + 380 * d, 1120 + j * 60)], d, 6, (0.9, 0.95, 1.0), 0.8)
    ctext(ctx, 'WHOOSH!', 760, 1420, 72, d, col=(0.6, 0.95, 0.6))


def board_sun(ctx, t, k):
    """Episode 2: the photic sneeze reflex, crossed wires between eye and nose."""
    ctext(ctx, 'PHOTIC SNEEZE REFLEX', 540, 420, 58, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    cx, cy = 260, 720   # sun
    ctx.arc(cx, cy, 90, 0, 2 * math.pi)
    setc(ctx, (1, 0.86, 0.4, 0.9 * a))
    ctx.set_line_width(7)
    ctx.stroke()
    for i in range(10):
        ang = i / 10 * 2 * math.pi
        chalk_line(ctx, [(cx + math.cos(ang) * 115, cy + math.sin(ang) * 115), (cx + math.cos(ang) * 160, cy + math.sin(ang) * 160)], a, 6, (1, 0.86, 0.4))
    # eye and nose with two wires that cross
    b = smooth(k * 6 - 1.4)
    ex, ey = 700, 700
    ctx.save(); ctx.translate(ex, ey); ctx.scale(130, 70); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
    setc(ctx, CHALK + (0.9 * b,)); ctx.set_line_width(6); ctx.stroke()
    ellipse(ctx, ex, ey, 38, 38); setc(ctx, CHALK + (0.8 * b,)); ctx.fill()
    ctext(ctx, 'EYE', ex, ey - 110, 44, b)
    chalk_line(ctx, [(640, 1000), (690, 1140), (740, 1200), (690, 1220), (640, 1210)], b, 7)
    ctext(ctx, 'NOSE', 820, 1160, 44, b)
    c = smooth(k * 6 - 2.4)
    chalk_line(ctx, [(560, 780), (520, 960), (600, 1130)], c, 6, (0.6, 0.85, 0.95))
    chalk_line(ctx, [(600, 790), (470, 980), (560, 1150)], c, 6, (1, 0.6, 0.5))
    ctext(ctx, 'crossed wires!', 330, 1000, 46, c, col=(1, 0.6, 0.5))
    ctext(ctx, 'about 1 in 4 people', 540, 1430, 60, smooth(k * 6 - 3.4), col=(0.98, 0.86, 0.45))
    ctext(ctx, 'not cursed. WIRED.', 540, 1560, 66, smooth(k * 6 - 4.2), col=(0.6, 0.95, 0.6))


def board_cloud(ctx, t, k):
    """Episode 2: the real risk, a sneeze cloud travels metres; cover it with your elbow."""
    ctext(ctx, 'THE REAL RISK', 540, 420, 62, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    # a stick person sneezing to the right
    hx, hy = 200, 760
    ctx.arc(hx, hy, 60, 0, 2 * math.pi); setc(ctx, CHALK + (0.9 * a,)); ctx.set_line_width(6); ctx.stroke()
    chalk_line(ctx, [(hx, hy + 60), (hx, hy + 330)], a, 6)
    chalk_line(ctx, [(hx - 80, hy + 160), (hx + 80, hy + 160)], a, 6)
    chalk_line(ctx, [(hx, hy + 330), (hx - 60, hy + 470)], a, 6)
    chalk_line(ctx, [(hx, hy + 330), (hx + 60, hy + 470)], a, 6)
    # the droplet cloud spreading out
    b = smooth(k * 5 - 1.0)
    r = _rng(77)
    for i in range(160):
        u = r.random()
        if u > b:
            continue
        x = hx + 80 + u * 720 + r.uniform(-30, 30)
        y = hy + r.uniform(-1, 1) * (40 + 220 * u)
        ellipse(ctx, x, y, 5 + 4 * (1 - u), 5 + 4 * (1 - u)); setc(ctx, (0.6, 0.85, 0.95, 0.85 * (1 - 0.5 * u))); ctx.fill()
    c = smooth(k * 5 - 2.4)
    chalk_line(ctx, [(hx + 80, hy + 340), (900, hy + 340)], c, 5, (0.98, 0.86, 0.45))
    ctext(ctx, 'up to ~8 metres', 560, hy + 410, 52, c, col=(0.98, 0.86, 0.45))
    # laddoos in the line of fire
    for j in range(3):
        ellipse(ctx, 760 + j * 60, 860, 26, 26); setc(ctx, (1, 0.72, 0.3, 0.9 * c)); ctx.fill()
    d = smooth(k * 5 - 3.4)
    ctext(ctx, 'COVER IT. USE YOUR ELBOW!', 540, 1480, 62, d, col=(0.6, 0.95, 0.6))


def board_bless(ctx, t, k):
    """Episode 2: sneeze beliefs around the world (soul slipping out -> bless you)."""
    ctext(ctx, 'SNEEZE BELIEFS AROUND THE WORLD', 540, 420, 50, smooth(k * 6))
    words = [('"Bless you!"', 'English', (0.98, 0.86, 0.45)), ('"Gesundheit!"', 'German: health!', (0.6, 0.85, 0.95)),
             ('"Salud!"', 'Spanish: health!', (1, 0.6, 0.5)), ('"Jeete raho!"', 'Hindi: live long!', (0.6, 0.95, 0.6))]
    for i, (w, sub, col) in enumerate(words):
        a = smooth(k * 7 - 0.6 - i * 0.8)
        ctext(ctx, w, 540, 600 + i * 230, 76, a, col=col)
        ctext(ctx, sub, 540, 670 + i * 230, 40, a)
    ctext(ctx, 'old fear: your soul slips out!', 540, 1560, 48, smooth(k * 7 - 4.4), col=(0.85, 0.85, 0.8))


def stove(ctx, x, y, s=1.0, t=0.0, smoke=1.0):
    """A two-burner gas stove with a kadhai, red chillies spitting in hot oil (Dadi's tadka)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-230, -40, 460, 90); fill_stroke(ctx, '#3b3f44', 5, LINE)
    for bx in (-110, 110):
        ellipse(ctx, bx, -40, 70, 14); fill_stroke(ctx, '#202326', 4, LINE)
    # blue flame
    for j in range(7):
        fx = -150 + j * 13
        ctx.move_to(fx, -42); ctx.line_to(fx + 6, -70 - 8 * math.sin(t * 20 + j)); ctx.line_to(fx + 12, -42)
        setc(ctx, (0.35, 0.6, 1.0, 0.85)); ctx.fill()
    # kadhai
    ctx.save(); ctx.translate(-110, -78); ctx.scale(1, 0.55); ctx.arc(0, 0, 120, 0, math.pi); ctx.restore()
    fill_stroke(ctx, '#55504a', 5, LINE)
    ellipse(ctx, -110, -78, 120, 22); fill_stroke(ctx, '#c79a3a', 4, LINE)
    for j, (cx, cy) in enumerate(((-150, -82), (-100, -76), (-70, -84))):
        ctx.save(); ctx.translate(cx, cy + 3 * math.sin(t * 25 + j)); ctx.rotate(0.4 * j - 0.4)
        ellipse(ctx, 0, 0, 26, 8); fill_stroke(ctx, '#d0301e', 3, LINE); ctx.restore()
    # spitting oil and chilli fumes
    r = _rng(int(t * 12) % 50)
    for _ in range(10):
        px, py = -110 + r.uniform(-90, 90), -100 - r.uniform(0, 80)
        ellipse(ctx, px, py, 4, 4); setc(ctx, (1, 0.9, 0.5, 0.8)); ctx.fill()
    for j in range(4):
        u = ((t * 0.5 + j * 0.25) % 1.0)
        ctx.set_source(rad_grad(-110 + 40 * math.sin(j + t), -140 - 300 * u, 5, 90 + 80 * u,
                                [(0, (0.95, 0.5, 0.35, 0.28 * smoke * (1 - u))), (1, (0.95, 0.5, 0.35, 0))]))
        ctx.paint()
    ctx.restore()


BOARDS = dict(tally=board_tally, brain=board_brain, map=board_map, world=board_world,
              nose=board_nose, sun=board_sun, cloud=board_cloud, bless=board_bless)


# ---------------------------------------------------------------- Dadi's courtyard
def courtyard(ctx, t, **kw):
    _plaster(ctx, -300, -400, W + 300, 1300, '#bcd7e0', seed=7, blot=0.05)
    # blue wooden door and a window with bars
    ctx.rectangle(640, 380, 300, 900)
    ctx.set_source(lin_grad(640, 0, 940, 0, [(0, '#3d7fb0'), (1, '#2a5e88')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()
    for (x0, y0) in ((665, 410), (800, 410), (665, 860), (800, 860)):
        ctx.rectangle(x0, y0, 115, 390)
        setc(ctx, (0, 0, 0, 0.12))
        ctx.fill()
    ellipse(ctx, 790, 860, 12, 12)
    fill_stroke(ctx, '#d9b24a', 3, LINE)
    ctx.rectangle(120, 420, 300, 330)
    setc(ctx, '#2a3a40')
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()
    for k in range(6):
        ctx.move_to(150 + k * 48, 420)
        ctx.line_to(150 + k * 48, 750)
    setc(ctx, '#3a3a3a')
    ctx.set_line_width(7)
    ctx.stroke()
    # sun patch on the wall
    ctx.set_source(rad_grad(380, 900, 50, 600, [(0, (1, 0.93, 0.7, 0.35)), (1, (1, 0.93, 0.7, 0))]))
    ctx.paint()
    # floor: red-oxide with tiles
    ctx.rectangle(-300, 1300, W + 600, H)
    ctx.set_source(lin_grad(0, 1300, 0, H, [(0, '#9c4a36'), (1, '#b85a40')]))
    ctx.fill()
    setc(ctx, (0, 0, 0, 0.12))
    ctx.set_line_width(3)
    for k in range(10):
        y = 1300 + k * k * 9
        ctx.move_to(-300, y)
        ctx.line_to(W + 300, y)
    for k in range(-12, 13):
        ctx.move_to(540 + k * 60, 1300)
        ctx.line_to(540 + k * 220, H + 200)
    ctx.stroke()
    # tulsi planter
    x, y = 150, 1560
    ctx.rectangle(x - 90, y - 220, 180, 220)
    ctx.set_source(lin_grad(x - 90, 0, x + 90, 0, [(0, '#f1e6d0'), (1, '#cdbb98')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.rectangle(x - 104, y - 240, 208, 26)
    fill_stroke(ctx, '#e0d2b4', 5, LINE)
    ellipse(ctx, x, y - 110, 30, 30)
    fill_stroke(ctx, '#d64535', 4, LINE)
    r = _rng(3)
    for k in range(22):
        a = r.uniform(-1.2, 1.2)
        L = r.uniform(80, 170)
        bx, by = x + r.uniform(-30, 30), y - 240
        tx, ty = bx + math.sin(a) * L, by - math.cos(a) * L
        ctx.move_to(bx, by)
        ctx.line_to(tx, ty)
        setc(ctx, '#3c6e2f')
        ctx.set_line_width(4)
        ctx.stroke()
        ellipse(ctx, tx, ty, 16, 10)
        fill_stroke(ctx, '#4f9a3a', 2.5, LINE)


def charpai(ctx, x, y, w=520, h=200):
    """Woven cot seen from the front with a striped dhurrie hanging over the side; (x, y) = top edge centre."""
    cols = ['#c0392b', '#f1c40f', '#1f6fa8', '#f4ecd8', '#c0392b', '#2e8b57']
    ctx.save()
    ctx.rectangle(x - w / 2 + 10, y + 20, w - 20, h * 0.86)
    ctx.clip()
    for k in range(14):
        ctx.rectangle(x - w / 2, y + 20 + k * h * 0.07, w, h * 0.07)
        setc(ctx, cols[k % len(cols)])
        ctx.fill()
    ctx.restore()
    ctx.rectangle(x - w / 2 + 10, y + 20, w - 20, h * 0.86)
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    setc(ctx, '#f4ecd8')
    ctx.set_line_width(3)
    for k in range(int((w - 20) / 16)):
        ctx.move_to(x - w / 2 + 16 + k * 16, y + 20 + h * 0.86)
        ctx.line_to(x - w / 2 + 16 + k * 16, y + 34 + h * 0.86)
    ctx.stroke()
    ctx.rectangle(x - w / 2, y, w, 40)
    fill_stroke(ctx, '#8a5a2e', 5, LINE)
    for side in (-1, 1):
        ctx.rectangle(x + side * w / 2 - 22 - side * 0, y + 30, 44, h)
        ctx.set_source(lin_grad(0, y, 0, y + h, [(0, '#a26a36'), (1, '#6e4524')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(5)
        ctx.stroke()
    ctx.save()
    ctx.rectangle(x - w / 2 + 6, y + 6, w - 12, 30)
    ctx.clip()
    setc(ctx, '#e8d3a0')
    ctx.set_line_width(4)
    for k in range(-20, 40):
        ctx.move_to(x - w / 2 + k * 18, y)
        ctx.line_to(x - w / 2 + k * 18 + 40, y + 40)
    ctx.stroke()
    ctx.restore()


def pea_bowl(ctx, x, y, s=1.0, t=0.0):
    ellipse(ctx, x, y, 80 * s, 26 * s)
    ctx.set_source(lin_grad(x - 80 * s, 0, x + 80 * s, 0, [(0, '#f4f6f8'), (0.5, '#b8c0c8'), (1, '#e6eaee')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    for k in range(14):
        ellipse(ctx, x - 55 * s + (k % 7) * 18 * s, y - 6 * s - (k // 7) * 9 * s, 9 * s, 9 * s)
        fill_stroke(ctx, '#7cc242', 2 * s, LINE)


# ---------------------------------------------------------------- night flashback (sepia via shot tint)
def flash_night(ctx, t, eyes=1.0, traveller=1.0, **kw):
    ctx.rectangle(-300, -500, W + 600, H + 800)
    ctx.set_source(lin_grad(0, -200, 0, 1100, [(0, '#0d1226'), (1, '#2b2a4a')]))
    ctx.fill()
    r = _rng(2)
    for _ in range(90):
        ellipse(ctx, r.uniform(-200, W + 200), r.uniform(-300, 800), 2, 2)
        setc(ctx, (1, 1, 0.9, r.uniform(0.3, 0.9) * (0.7 + 0.3 * math.sin(t * 3 + _))))
        ctx.fill()
    ctx.set_source(rad_grad(820, 260, 30, 260, [(0, (1, 0.98, 0.85, 0.9)), (0.25, (1, 0.95, 0.8, 0.25)), (1, (1, 0.95, 0.8, 0))]))
    ctx.paint()
    ellipse(ctx, 820, 260, 60, 60)
    setc(ctx, '#fff6d8')
    ctx.fill()
    # hills and the dirt path
    ctx.move_to(-300, 1000)
    for i in range(14):
        ctx.line_to(-300 + i * 120, 980 - 60 * math.sin(i * 0.9))
    ctx.line_to(W + 300, H + 300)
    ctx.line_to(-300, H + 300)
    ctx.close_path()
    setc(ctx, '#151a22')
    ctx.fill()
    poly(ctx, [(500, 1000), (580, 1000), (1100, H + 300), (-60, H + 300)])
    ctx.set_source(lin_grad(0, 1000, 0, H, [(0, '#3a3530'), (1, '#6a5a48')]))
    ctx.fill()
    # trees + bushes
    for (x, y, s) in ((120, 1150, 1.4), (950, 1100, 1.1), (300, 1040, 0.6), (780, 1030, 0.5)):
        ctx.rectangle(x - 14 * s, y - 40 * s, 28 * s, 300 * s)
        setc(ctx, '#0c0f14')
        ctx.fill()
        for k in range(6):
            ellipse(ctx, x + (k - 2.5) * 50 * s, y - 120 * s - (k % 2) * 60 * s, 110 * s, 90 * s)
            ctx.fill()
    for (x, y) in ((140, 1480), (960, 1450)):
        for k in range(5):
            ellipse(ctx, x + (k - 2) * 70, y - (k % 2) * 40, 110, 90)
            setc(ctx, '#0a0d12')
            ctx.fill()
    # the glowing eyes in the bush
    if eyes > 0.01:
        bl = 0.15 if (t % 3.1) < 0.12 else 1.0
        for dx in (-34, 34):
            ctx.set_source(rad_grad(930 + dx, 1430, 2, 40, [(0, (1, 0.95, 0.5, 0.95 * eyes)), (1, (1, 0.8, 0.2, 0))]))
            ctx.arc(930 + dx, 1430, 40, 0, 2 * math.pi)
            ctx.fill()
            ellipse(ctx, 930 + dx, 1430, 13, 11 * bl)
            setc(ctx, (1, 0.97, 0.7, eyes))
            ctx.fill()
    # the traveller with a lantern (silhouette)
    if traveller > 0.01:
        x, y = 380, 1600
        ctx.save()
        setc(ctx, (0.04, 0.04, 0.05, traveller))
        ellipse(ctx, x, y - 420, 46, 50)
        ctx.fill()
        poly(ctx, [(x - 70, y - 370), (x + 70, y - 370), (x + 90, y - 120), (x - 90, y - 120)])
        ctx.fill()
        ctx.rectangle(x - 60, y - 140, 40, 140)
        ctx.rectangle(x + 20, y - 140, 40, 140)
        ctx.fill()
        ctx.move_to(x + 70, y - 330)
        ctx.line_to(x + 150, y - 240)
        ctx.set_line_width(30)
        ctx.stroke()
        lx, ly = x + 160, y - 200
        ctx.set_source(rad_grad(lx, ly, 4, 260, [(0, (1, 0.8, 0.4, 0.55 * traveller)), (1, (1, 0.7, 0.3, 0))]))
        ctx.arc(lx, ly, 260, 0, 2 * math.pi)
        ctx.fill()
        ctx.rectangle(lx - 18, ly - 26, 36, 52)
        setc(ctx, (1, 0.86, 0.5, traveller))
        ctx.fill()
        ctx.restore()


# ---------------------------------------------------------------- the bank
def bank(ctx, t, is_open=False, clock=(4, 10), **kw):
    sky(ctx, t, 'morning')
    _plaster(ctx, -300, 160, W + 300, 1640, '#e9e1cf', seed=12, blot=0.04)
    ctx.rectangle(-300, 160, W + 600, 70)
    fill_stroke(ctx, '#c9bfa8', 5, LINE)
    ctx.rectangle(80, 280, 920, 170)
    ctx.set_source(lin_grad(0, 280, 0, 450, [(0, '#1f7a5a'), (1, '#145a42')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()
    _text(ctx, 'GULLY CO-OPERATIVE BANK', 540, 365, 60, '#fff4d0', outline='#0c3a2a')
    _text(ctx, 'गली सहकारी बैंक', 540, 425, 42, '#f4d35e', outline='#0c3a2a')
    # clock
    cx, cy = 540, 560
    ctx.arc(cx, cy, 70, 0, 2 * math.pi)
    fill_stroke(ctx, '#fffaf0', 6, LINE)
    hh, mm = clock
    for ang, L, w in ((((hh % 12) + mm / 60) / 12 * 2 * math.pi, 38, 8), (mm / 60 * 2 * math.pi, 56, 5)):
        ctx.move_to(cx, cy)
        ctx.line_to(cx + math.sin(ang) * L, cy - math.cos(ang) * L)
        setc(ctx, LINE)
        ctx.set_line_width(w)
        ctx.stroke()
    # pillars and doorway
    for x in (120, 900):
        ctx.rectangle(x, 660, 80, 980)
        ctx.set_source(lin_grad(x, 0, x + 80, 0, [(0, '#f6f1e6'), (1, '#cfc6b0')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(5)
        ctx.stroke()
    ctx.rectangle(260, 700, 560, 940)
    setc(ctx, '#3a3a40')
    ctx.fill()
    if is_open:
        ctx.rectangle(280, 720, 520, 920)
        ctx.set_source(lin_grad(280, 720, 800, 1640, [(0, '#bfe0ee'), (1, '#88b8cc')]))
        ctx.fill()
        setc(ctx, (1, 1, 1, 0.35))
        poly(ctx, [(320, 760), (420, 760), (300, 1200)])
        ctx.fill()
        ctx.rectangle(430, 900, 220, 90)
        fill_stroke(ctx, '#2a9a4a', 5, LINE)
        _text(ctx, 'OPEN', 540, 965, 60, '#ffffff', font='Inter', weight=cairo.FONT_WEIGHT_BOLD)
    else:
        ctx.rectangle(270, 710, 540, 930)
        ctx.set_source(lin_grad(0, 710, 0, 1640, [(0, '#a8b0b6'), (1, '#7d858c')]))
        ctx.fill()
        setc(ctx, (0, 0, 0, 0.25))
        for k in range(40):
            ctx.rectangle(270, 720 + k * 23, 540, 4)
        ctx.fill()
        ctx.save()
        ctx.translate(540, 1020)
        ctx.rotate(-0.06)
        ctx.rectangle(-150, -60, 300, 120)
        fill_stroke(ctx, '#c62828', 6, LINE)
        _text(ctx, 'CLOSED', 0, 22, 66, '#ffffff', font='Inter', weight=cairo.FONT_WEIGHT_BOLD)
        ctx.restore()
    # steps
    for k in range(3):
        ctx.rectangle(160 - k * 60, 1640 + k * 40, 760 + k * 120, 40)
        fill_stroke(ctx, mix('#d8d0bc', '#000000', 0.05 * k), 4, LINE)
    _street(ctx, 1760, '#a39280')


# ---------------------------------------------------------------- the rooftop with the water tank
def rooftop(ctx, t, tod='sunset', **kw):
    sky(ctx, t, tod)
    # far rooftops
    r = _rng(8)
    x = -300
    while x < W + 300:
        w = r.uniform(120, 260)
        h = r.uniform(200, 480)
        ctx.rectangle(x, 1250 - h, w, h + 400)
        setc(ctx, mix('#6a4a6a', '#e99a78', r.uniform(0.0, 0.35)))
        ctx.fill()
        for k in range(3):
            ctx.rectangle(x + 20 + k * 40, 1250 - h + 40, 22, 30)
            setc(ctx, (1, 0.85, 0.5, 0.6 if r.random() < 0.5 else 0.1))
            ctx.fill()
        x += w + 10
    # parapet + terrace floor
    ctx.rectangle(-300, 1250, W + 600, 160)
    ctx.set_source(lin_grad(0, 1250, 0, 1410, [(0, '#d9a47c'), (1, '#b07a58')]))
    ctx.fill()
    ctx.rectangle(-300, 1410, W + 600, H)
    ctx.set_source(lin_grad(0, 1410, 0, H, [(0, '#9c7a66'), (1, '#c49a7a')]))
    ctx.fill()
    # the blue water tank (chalk board of the end card)
    cx, top, bot, rw = 540, 560, 1560, 400
    ctx.rectangle(cx - rw, top, 2 * rw, bot - top)
    ctx.set_source(lin_grad(cx - rw, 0, cx + rw, 0, [(0, '#1b4f8a'), (0.35, '#2f73b8'), (0.7, '#2864a3'), (1, '#173f6e')]))
    ctx.fill()
    for k in range(6):
        ctx.move_to(cx - rw, top + 140 + k * 150)
        ctx.curve_to(cx - rw * 0.5, top + 170 + k * 150, cx + rw * 0.5, top + 170 + k * 150, cx + rw, top + 140 + k * 150)
        setc(ctx, (0, 0, 0, 0.18))
        ctx.set_line_width(8)
        ctx.stroke()
    ellipse(ctx, cx, top, rw, 70)
    fill_stroke(ctx, '#3a85cc', 6, LINE)
    ellipse(ctx, cx, top - 8, rw * 0.35, 24)
    fill_stroke(ctx, '#2a6aa8', 5, LINE)
    ctx.move_to(cx - rw, top)
    ctx.line_to(cx - rw, bot)
    ctx.curve_to(cx - rw * 0.5, bot + 60, cx + rw * 0.5, bot + 60, cx + rw, bot)
    ctx.line_to(cx + rw, top)
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()


def lane_morning(ctx, t, **kw):
    from .sets import alley
    alley(ctx, t, tod='morning', rain=False, puddle_on=False, wet=0.2, glow=0.0)


SETS = dict(store=(store, store_front), lab=(lab, None), courtyard=(courtyard, None), flash=(flash_night, None),
            bank=(bank, None), rooftop=(rooftop, None))


def _register_props():
    from .sets import PROPS
    PROPS['charpai'] = lambda ctx, x, y, sc, t=0.0: charpai(ctx, x, y, 560 * sc, 420 * sc)
    PROPS['peas'] = lambda ctx, x, y, sc, t=0.0: pea_bowl(ctx, x, y, sc, t)
    PROPS['nimbu'] = lambda ctx, x, y, sc, t=0.0: nimbu_mirchi(ctx, x, y, sc, t)
    PROPS['stove'] = lambda ctx, x, y, sc, t=0.0: stove(ctx, x, y, sc, t)


_register_props()
