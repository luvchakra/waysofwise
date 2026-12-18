"""The Ways of Science, Season 1 episodes 2-10 (2026-12-18): shared props, sets and screen pictures.

Importing this module (sci.engine does) registers:
  sets   'table'    close-up of the kitchen counter, things placed on it with props_back / props_front
         'garden'   Gulmohar Society's garden: gulmohar tree, gudhal shrub, grass, a dhaniya pot
         'nightsky' the sky over the terrace at night: stars, the Saptarishi, the Pole Star, the Moon
         (the terrace itself does night with tod='night', board=0)
  props  thali, paper, chips, magnet, barmagnets, hang_magnet, needle_bowl, pin, clip, key, eraser,
         tape_wall, thread, puddle, boat, glass, ice_tray, clothesline, cloud, bowls3, thermo, dal_plate,
         chhalni, soop, muddy, strainer, salt_plate, swatches, raincoat, rain, leaf, roots, moon, torch_beam,
         water_tank, plate_laddoo
  holds  magnet, chip, guava, ice, soop, chhalni, torch, leaf_net, leaf_grass, thermo
  diary doodles (diary(..., doodle='plate'|'magnet'|'span'|'puddle'|'bowls'|'dal'|'umbrella'|'leaf'|'moon'))
  Dabba's screen modes 'checks' (a test table), 'big' (one big reading) and 'words' with the episode's own words.
"""
import math, random
import cairo
from .art import setc, mix, ellipse, fill_stroke, rad_grad, lin_grad, poly, hexc
from .sets import smooth, lerp, sky, PROPS
from . import people, scisets, joshi
from .people import LINE

W, H = 1080, 1920
CYAN = joshi.CYAN
_stext = joshi._stext


def _r(seed):
    return random.Random(seed)


def _steel(x0, x1):
    return lin_grad(x0, 0, x1, 0, [(0, '#8e98a4'), (0.3, '#f2f5f8'), (0.6, '#b8c1cb'), (1, '#6f7a87')])


def _round_rect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


# ================================================================ sets
def table(ctx, t, tod='morning', light=1.0, wall='#cfe3cf', **kw):
    """Close-up of the kitchen counter. Things stand on the counter top at y ~ 1200."""
    scisets._plaster(ctx, -400, -700, W + 400, 760, wall, seed=7, blot=0.05)
    joshi._tiles(ctx, -400, 560, W + 400, 1180, 90, '#f3f1ea', (0.7, 0.72, 0.7, 0.6))
    joshi.tube_light(ctx, 820, 120, 360, light, t)
    ctx.rectangle(-400, 1180, W + 800, 46)
    ctx.set_source(lin_grad(0, 1180, 0, 1226, [(0, '#5a606a'), (1, '#2c3038')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(-400, 1226, W + 800, H)
    setc(ctx, '#e7dcc6')
    ctx.fill()
    for k in range(4):
        ctx.rectangle(-360 + k * 460, 1260, 420, 700)
        fill_stroke(ctx, '#d9c9a6', 4, LINE)
        ellipse(ctx, -360 + k * 460 + 380, 1420, 10, 10)
        fill_stroke(ctx, '#8a8f98', 2, LINE)


def table_front(ctx, t, light=1.0, **kw):
    joshi.kitchen_front(ctx, t, light)


def garden(ctx, t, tod='morning', **kw):
    """Gulmohar Society's garden: the building behind, a gulmohar tree (right), a gudhal shrub (left), grass
    and a dhaniya pot in front. Ground line y ~ 1500."""
    sky(ctx, t, tod)
    ctx.rectangle(-400, 180, W + 800, 1400)   # the society building
    setc(ctx, '#e9d7bd')
    ctx.fill()
    for i in range(-2, 9):
        for j in range(4):
            ctx.rectangle(i * 170 + 20, 260 + j * 240, 100, 130)
            fill_stroke(ctx, '#7c9cb0', 4, LINE)
            ctx.rectangle(i * 170 + 10, 395 + j * 240, 120, 16)
            fill_stroke(ctx, '#d2bfa2', 3, LINE)
    _stext(ctx, 'GULMOHAR SOCIETY', 300, 225, 46, (0.55, 0.25, 0.18), 0.9, font='Yatra One', bold=False)
    ctx.rectangle(-400, 1180, W + 800, 60)   # compound wall
    fill_stroke(ctx, '#d6c3a8', 4, LINE)
    # lawn
    ctx.rectangle(-400, 1240, W + 800, H)
    ctx.set_source(lin_grad(0, 1240, 0, H, [(0, '#8cc265'), (1, '#5f9a45')]))
    ctx.fill()
    r = _r(3)
    setc(ctx, (0.25, 0.45, 0.2, 0.5))
    ctx.set_line_width(3)
    for _ in range(260):
        x, y = r.uniform(-300, W + 300), r.uniform(1250, H)
        ctx.move_to(x, y); ctx.line_to(x + r.uniform(-5, 5), y - r.uniform(10, 22))
    ctx.stroke()
    # gulmohar tree (right): thick woody trunk, branches high up
    ctx.move_to(800, 1520); ctx.curve_to(830, 1200, 790, 900, 820, 640)
    ctx.line_to(900, 640); ctx.curve_to(880, 900, 930, 1200, 960, 1520); ctx.close_path()
    ctx.set_source(lin_grad(800, 0, 960, 0, [(0, '#7a5232'), (0.5, '#9a6a42'), (1, '#5f3e24')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    for (ax, ay, bx, by) in ((840, 760, 640, 520), (880, 720, 1100, 480), (860, 700, 860, 380)):
        ctx.move_to(ax, ay); ctx.curve_to(ax, ay - 80, bx, by + 80, bx, by)
        setc(ctx, '#7a5232'); ctx.set_line_width(34); ctx.stroke()
    for k in range(26):
        x, y = r.uniform(560, 1200), r.uniform(240, 700)
        ellipse(ctx, x, y, r.uniform(70, 130), r.uniform(45, 80))
        setc(ctx, '#e0482e' if k % 3 == 0 else mix('#3f8a3a', '#5aa04a', r.random()))
        ctx.fill()
    for k in range(30):   # red flowers
        ellipse(ctx, r.uniform(580, 1180), r.uniform(260, 700), 16, 13)
        setc(ctx, '#f0502e')
        ctx.fill()
    # gudhal (hibiscus) shrub, left: many woody stems from near the ground
    for k in range(7):
        a = -0.7 + k * 0.23
        ctx.move_to(200, 1530)
        ctx.line_to(200 + math.sin(a) * 260, 1530 - math.cos(a) * 330)
    setc(ctx, '#6b4a2e'); ctx.set_line_width(10); ctx.stroke()
    for k in range(34):
        x, y = 200 + r.uniform(-230, 230), r.uniform(1150, 1460)
        ellipse(ctx, x, y, 40, 26)
        setc(ctx, mix('#2f7a35', '#4c9a40', r.random()))
        ctx.fill()
    for k in range(6):
        hibiscus(ctx, 200 + r.uniform(-190, 190), r.uniform(1180, 1420), 0.9)
    # dhaniya pot, front middle
    x, y = 520, 1640
    poly(ctx, [(x - 80, y - 110), (x + 80, y - 110), (x + 62, y), (x - 62, y)])
    fill_stroke(ctx, '#c4623a', 4, LINE)
    herb(ctx, x, y - 110, 1.0, t)
    # grass tufts front
    for gx in (130, 330, 760, 960):
        grass_tuft(ctx, gx, 1760, 1.2, t)


def hibiscus(ctx, x, y, s):
    for k in range(5):
        a = k * 1.2566
        ellipse(ctx, x + math.cos(a) * 18 * s, y + math.sin(a) * 18 * s, 20 * s, 16 * s)
        setc(ctx, '#e4252f')
        ctx.fill()
    ctx.move_to(x, y); ctx.line_to(x + 24 * s, y - 26 * s)
    setc(ctx, '#ffd23a'); ctx.set_line_width(4 * s); ctx.stroke()


def herb(ctx, x, y, s, t=0.0):
    """Dhaniya: soft thin green stems, small frilly leaves."""
    r = _r(9)
    for k in range(9):
        a = -0.6 + k * 0.15 + math.sin(t * 1.5 + k) * 0.03
        tx, ty = x + math.sin(a) * 120 * s, y - math.cos(a) * 140 * s
        ctx.move_to(x + (k - 4) * 4 * s, y); ctx.line_to(tx, ty)
        setc(ctx, '#5aa040'); ctx.set_line_width(4 * s); ctx.stroke()
        for j in range(3):
            ellipse(ctx, tx + r.uniform(-14, 14) * s, ty + r.uniform(-10, 10) * s, 13 * s, 10 * s)
            setc(ctx, '#4f9a3a' if j % 2 else '#68b04a'); ctx.fill()


def grass_tuft(ctx, x, y, s, t=0.0):
    for k in range(11):
        a = -0.5 + k * 0.1 + math.sin(t * 2 + k) * 0.04
        ctx.move_to(x + (k - 5) * 5 * s, y)
        ctx.curve_to(x + (k - 5) * 6 * s, y - 50 * s, x + math.sin(a) * 90 * s, y - 80 * s, x + math.sin(a) * 110 * s, y - 120 * s)
    setc(ctx, '#3f7d2c'); ctx.set_line_width(5 * s); ctx.stroke()


def star(ctx, x, y, r, a=1.0, t=0.0, seed=0):
    tw = 0.75 + 0.25 * math.sin(t * 3 + seed)
    ctx.set_source(rad_grad(x, y, 0.5, r * 3, [(0, (1, 1, 0.95, a * tw)), (0.35, (1, 0.97, 0.8, 0.35 * a * tw)), (1, (1, 1, 1, 0))]))
    ctx.arc(x, y, r * 3, 0, 6.29)
    ctx.fill()


DIPPER = [(250, 520), (360, 560), (450, 620), (560, 650), (590, 770), (740, 790), (760, 660)]
POLE = (830, 170)


def nightsky(ctx, t, moon=None, moon_xy=(760, 1150), moon_r=120, stars=1.0, dipper=0.0, pole=0.0, roofs=1.0, **kw):
    """The night sky over Gulmohar Society. moon: phase 0 new .. 0.5 full .. 1 new (None: no Moon).
    dipper (0..1) draws the lines of the Saptarishi; pole (0..1) the pointer line to the Pole Star."""
    ctx.save()
    ctx.identity_matrix()   # the whole frame, whatever the camera does (no built-in moon: the story places its own)
    ctx.rectangle(0, 0, W, H)
    ctx.set_source(lin_grad(0, 0, 0, H, [(0, '#0b1230'), (0.55, '#1f2a5a'), (1, '#3b3f72')]))
    ctx.fill()
    ctx.restore()
    r = _r(21)
    for i in range(140):
        star(ctx, r.uniform(-300, W + 300), r.uniform(-500, 1500), r.uniform(1.5, 3.5), 0.8 * stars, t, i)
    for i, (x, y) in enumerate(DIPPER):
        star(ctx, x, y, 7, stars, t, i)
    star(ctx, *POLE, 9, stars, t, 99)
    if dipper > 0.01:
        setc(ctx, (0.75, 0.85, 1.0, 0.7 * dipper))
        ctx.set_line_width(4)
        ctx.set_dash([12, 10])
        ctx.move_to(*DIPPER[0])
        for p in DIPPER[1:]:
            ctx.line_to(*p)
        ctx.line_to(*DIPPER[3])
        ctx.stroke()
        ctx.set_dash([])
        _stext(ctx, 'SAPTARISHI', 500, 880, 40, (0.8, 0.9, 1.0), dipper, font='Kalam', bold=True)
    if pole > 0.01:   # the two stars at the end of the pot point up to the Pole Star
        x0, y0 = DIPPER[5]
        x1, y1 = DIPPER[6]
        k = pole
        ctx.move_to(x0, y0)
        ctx.line_to(lerp(x0, POLE[0], k), lerp(y0, POLE[1], k))
        setc(ctx, (1.0, 0.85, 0.4, 0.85))
        ctx.set_line_width(5)
        ctx.set_dash([14, 10])
        ctx.stroke()
        ctx.set_dash([])
        _stext(ctx, 'DHRUV TARA', POLE[0] - 10, POLE[1] + 70, 40, (1, 0.88, 0.5), smooth((k - 0.7) / 0.3), font='Kalam')
    if moon is not None:
        moon_draw(ctx, moon_xy[0], moon_xy[1], moon_r, moon)
    # rooftop silhouettes along the bottom
    x = -300
    while roofs and x < W + 300:
        w = r.uniform(140, 260)
        h = r.uniform(120, 300)
        ctx.rectangle(x, 1700 - h, w, h + 600)
        setc(ctx, '#121a33')
        ctx.fill()
        for k in range(3):
            ctx.rectangle(x + 20 + k * 44, 1700 - h + 40, 22, 30)
            setc(ctx, (1, 0.85, 0.5, 0.5 if r.random() < 0.4 else 0.0))
            ctx.fill()
        x += w + 8


def moon_draw(ctx, x, y, R, phase):
    """phase 0 = new, 0.25 = first quarter (right side lit), 0.5 = full, 0.75 = last quarter."""
    ctx.set_source(rad_grad(x, y, R * 0.8, R * 2.2, [(0, (1, 1, 0.9, 0.18 * math.sin(math.pi * phase) ** 2)), (1, (1, 1, 1, 0))]))
    ctx.arc(x, y, R * 2.2, 0, 6.29)
    ctx.fill()
    ellipse(ctx, x, y, R, R)   # dark disc
    setc(ctx, (0.18, 0.2, 0.3, 0.9))
    ctx.fill()
    # lit part: one half-disc plus/minus an ellipse of width |cos|
    c = math.cos(2 * math.pi * phase)
    right = phase < 0.5
    ctx.save()
    ctx.translate(x, y)
    if not right:
        ctx.scale(-1, 1)
    ctx.move_to(0, -R)
    ctx.arc(0, 0, R, -math.pi / 2, math.pi / 2)   # right half
    ctx.save()
    ctx.scale(max(abs(c), 0.001), 1)
    if c > 0:   # crescent: the terminator bulges toward the lit side
        ctx.arc_negative(0, 0, R, math.pi / 2, -math.pi / 2)
    else:       # gibbous: it bulges into the dark side
        ctx.arc(0, 0, R, math.pi / 2, -math.pi / 2)
    ctx.restore()
    ctx.close_path()
    ctx.set_source(rad_grad(-R * 0.3, -R * 0.3, R * 0.1, R * 1.3, [(0, '#fffdf0'), (1, '#e8e2c4')]))
    ctx.fill()
    ctx.restore()
    for (dx, dy, rr) in ((-0.3, -0.2, 0.18), (0.25, 0.3, 0.12), (0.1, -0.45, 0.1), (-0.15, 0.4, 0.09)):
        ellipse(ctx, x + dx * R, y + dy * R, rr * R, rr * R)
        setc(ctx, (0.6, 0.6, 0.55, 0.18))
        ctx.fill()


scisets.SETS.update(table=(table, table_front), garden=(garden, None), nightsky=(nightsky, None))


# ================================================================ Dabba's screen: tables, readings and the episode's words
def checks(ctx, x0, y0, w, h, t, c, a):
    """c: dict(title, rows=[(label, mark)], k rows shown, focus). mark: 1 tick, 0 cross, 0.5 half, None blank,
    or a short string shown in yellow."""
    rows = c.get('rows', [])
    k = c.get('k', len(rows))
    _stext(ctx, c.get('title', ''), x0 + w / 2, y0 + h * 0.15, h * 0.09, CYAN, a, font='Yatra One', bold=False)
    n = max(len(rows), 1)
    rh = min(h * 0.15, h * 0.62 / n)
    for i, (label, mark) in enumerate(rows):
        ai = a * smooth((k - i) * 2)
        if ai <= 0.01:
            continue
        y = y0 + h * 0.27 + i * rh + rh / 2
        foc = c.get('focus') == i
        size = rh * 0.5
        ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(size)
        if isinstance(mark, str):
            room = w * 0.8 - ctx.text_extents(mark).x_advance - w * 0.04
        else:
            room = w * 0.72
        size *= min(1.0, room / max(ctx.text_extents(label).x_advance, 1))
        _stext(ctx, label, x0 + w * 0.08, y, size, (1, 0.95, 0.5) if foc else (0.88, 0.97, 1.0), ai, anchor='l')
        if isinstance(mark, str):
            _stext(ctx, mark, x0 + w * 0.9, y, rh * 0.5, (1, 0.82, 0.3), ai, anchor='r')
        elif mark is not None:
            joshi._mark(ctx, mark, x0 + w * 0.85, y, rh * 0.42, ai)


def big(ctx, x0, y0, w, h, t, b, a):
    """b: (heading, value, small line)."""
    head, val, sub = (tuple(b) + ('', '', ''))[:3]
    _stext(ctx, head, x0 + w / 2, y0 + h * 0.18, h * 0.09, CYAN, a, font='Yatra One', bold=False)
    size = h * 0.24
    ctx.select_font_face('Yatra One', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    size *= min(1.0, w * 0.88 / max(ctx.text_extents(val).x_advance, 1))
    _stext(ctx, val, x0 + w / 2, y0 + h * 0.5, size, (1, 0.82, 0.3), a, font='Yatra One', bold=False)
    _stext(ctx, sub, x0 + w / 2, y0 + h * 0.8, h * 0.075, (0.9, 0.97, 1.0), a, bold=False)


def words(ctx, x0, y0, w, h, t, k, a, items):
    """Wonder Words with the episode's own words (up to 4)."""
    _stext(ctx, 'WONDER WORDS', x0 + w / 2, y0 + h * 0.14, h * 0.085, (1, 0.82, 0.3), a, font='Yatra One', bold=False)
    n = len(items)
    step = 0.78 / max(n, 1)
    for i, (word, mean) in enumerate(items):
        ai = a * smooth((k - i) * 2)
        if ai <= 0.01:
            continue
        y = y0 + h * (0.29 + i * step * 0.94)
        _stext(ctx, word, x0 + w * 0.06, y, h * (0.075 if n < 4 else 0.064), CYAN, ai, anchor='l')
        ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        size = h * (0.048 if n < 4 else 0.042)
        ctx.set_font_size(size)
        lines, cur = [], ''
        for wd in mean.split():
            tt = (cur + ' ' + wd).strip()
            if ctx.text_extents(tt).x_advance > w * 0.88 and cur:
                lines.append(cur)
                cur = wd
            else:
                cur = tt
        lines.append(cur)
        for j, ln in enumerate(lines[:2]):
            _stext(ctx, ln, x0 + w * 0.06, y + h * 0.065 + j * size * 1.15, size, (0.92, 0.97, 1.0), ai, anchor='l', bold=False)


# ================================================================ props on the counter, terrace and garden
def thali(ctx, x, y, s=1.0, t=0.0, items=('laddoo', 'laddoo', 'laddoo'), k=None):
    """A steel thali with up to six things on it. k: how many are shown (for building the plate)."""
    lw = 3.5 * s
    ellipse(ctx, x, y, 230 * s, 70 * s)
    ctx.set_source(_steel(x - 230 * s, x + 230 * s))
    ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(lw); ctx.stroke()
    ellipse(ctx, x, y - 4 * s, 196 * s, 56 * s)
    setc(ctx, '#e2e7ec'); ctx.fill()
    spots = [(-120, -10), (0, -26), (120, -10), (-60, 22), (60, 22), (0, 6)]
    n = len(items) if k is None else int(k + 0.999)
    for i, it in enumerate(items[:6]):
        if i >= n:
            break
        a = 1.0 if k is None else min(1.0, max(0.0, k - i + 1))
        dx, dy = spots[i]
        food(ctx, it, x + dx * s, y + dy * s - (1 - a) * 60 * s, s * (0.6 + 0.4 * a))


def katori(ctx, x, y, s, col, col2=None):
    ellipse(ctx, x, y, 52 * s, 20 * s)
    ctx.set_source(_steel(x - 52 * s, x + 52 * s)); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(3 * s); ctx.stroke()
    ellipse(ctx, x, y - 4 * s, 44 * s, 13 * s)
    setc(ctx, col); ctx.fill()
    if col2:
        r = _r(int(x))
        for _ in range(6):
            ellipse(ctx, x + r.uniform(-30, 30) * s, y - 4 * s + r.uniform(-6, 6) * s, 7 * s, 5 * s)
            setc(ctx, col2); ctx.fill()


def food(ctx, it, x, y, s):
    if it == 'laddoo':
        joshi.laddoo(ctx, x, y - 16 * s, s * 1.1)
    elif it == 'roti':
        ellipse(ctx, x, y - 6 * s, 62 * s, 22 * s)
        ctx.set_source(rad_grad(x, y - 6 * s, 4, 62 * s, [(0, '#f0d29a'), (1, '#d2a25e')])); ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(3 * s); ctx.stroke()
        for (dx, dy) in ((-20, -10), (18, 0), (-4, 6)):
            ellipse(ctx, x + dx * s, y - 6 * s + dy * s, 7 * s, 3 * s); setc(ctx, (0.55, 0.35, 0.15, 0.6)); ctx.fill()
    elif it == 'rice':
        ellipse(ctx, x, y - 14 * s, 48 * s, 26 * s); setc(ctx, '#fbf8ee'); ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(3 * s); ctx.stroke()
    elif it == 'dal':
        katori(ctx, x, y, s, '#f2b630')
    elif it == 'sabzi':
        katori(ctx, x, y, s, '#6aa83a', '#f08a2a')
    elif it == 'dahi':
        katori(ctx, x, y, s, '#fbfaf4')
    elif it == 'guava':
        guava(ctx, x, y - 22 * s, s)
    elif it == 'chips':
        for k in range(5):
            ellipse(ctx, x + (k - 2) * 16 * s, y - 10 * s - (k % 2) * 8 * s, 22 * s, 13 * s)
            setc(ctx, '#f5c542'); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(2 * s); ctx.stroke()


def guava(ctx, x, y, s):
    ellipse(ctx, x, y, 30 * s, 34 * s)
    ctx.set_source(rad_grad(x - 10 * s, y - 10 * s, 2, 40 * s, [(0, '#c9e07a'), (1, '#6f9a2e')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(3 * s); ctx.stroke()
    ellipse(ctx, x + 6 * s, y - 36 * s, 14 * s, 6 * s); setc(ctx, '#4f7a2a'); ctx.fill()


def paper(ctx, x, y, s=1.0, t=0.0, grease=0.0, lit=0.0, wet=0.0):
    """A sheet of white paper standing up, (x, y) = its bottom middle. grease 0..1: the oily see-through patch;
    lit 0..1: held to the light (the patch glows)."""
    w, h = 300 * s, 380 * s
    if lit > 0.01:
        ctx.set_source(rad_grad(x, y - h / 2, 10, 500 * s, [(0, (1, 0.98, 0.8, 0.5 * lit)), (1, (1, 1, 1, 0))]))
        ctx.arc(x, y - h / 2, 500 * s, 0, 6.29); ctx.fill()
    ctx.rectangle(x - w / 2, y - h, w, h)
    setc(ctx, mix('#fbfaf6', '#e9e4d6', lit * 0.5)); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(3 * s); ctx.stroke()
    if grease > 0.01:
        ellipse(ctx, x + 20 * s, y - h * 0.55, 70 * s * grease, 50 * s * grease)
        setc(ctx, (1.0, 0.93, 0.55, 0.45 + 0.5 * lit)); ctx.fill()
    if wet > 0.01:
        ellipse(ctx, x - 30 * s, y - h * 0.4, 80 * s * wet, 60 * s * wet)
        setc(ctx, (0.6, 0.62, 0.66, 0.35)); ctx.fill()


def chips(ctx, x, y, s=1.0, t=0.0):
    poly(ctx, [(x - 80 * s, y), (x + 80 * s, y), (x + 70 * s, y - 220 * s), (x - 70 * s, y - 220 * s)])
    ctx.set_source(lin_grad(x - 80 * s, 0, x + 80 * s, 0, [(0, '#c8202a'), (0.4, '#ff4a4a'), (1, '#a01a20')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(3.5 * s); ctx.stroke()
    _stext(ctx, 'CRUNCH', x, y - 140 * s, 30 * s, (1, 0.9, 0.3), 1.0, font='Yatra One', bold=False)
    food(ctx, 'chips', x, y - 60 * s, s * 1.1)


# ---- magnets
def magnet_u(ctx, x, y, s=1.0, ang=0.0, t=0.0):
    """Horseshoe magnet, (x, y) its bend, legs pointing along ang (0 = down)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    for col, wd in ((LINE, 62 * s), ('#d8262e', 54 * s)):
        ctx.move_to(-50 * s, 90 * s); ctx.line_to(-50 * s, 0)
        ctx.arc_negative(0, 0, 50 * s, math.pi, 0)
        ctx.line_to(50 * s, 90 * s)
        setc(ctx, col); ctx.set_line_width(wd); ctx.stroke()
    for sx in (-1, 1):
        ctx.rectangle(sx * 50 * s - 27 * s, 70 * s, 54 * s, 40 * s)
        fill_stroke(ctx, '#d6dbe0', 3 * s, LINE)
    _stext(ctx, 'N', -50 * s, 90 * s, 26 * s, (0.2, 0.2, 0.25), 1.0)
    _stext(ctx, 'S', 50 * s, 90 * s, 26 * s, (0.2, 0.2, 0.25), 1.0)
    ctx.restore()


def bar_magnet(ctx, x, y, s=1.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    for sx, col, lab in ((-1, '#d8262e', 'N'), (1, '#2f6fd0', 'S')):
        ctx.rectangle(-110 * s if sx < 0 else 0, -28 * s, 110 * s, 56 * s)
        fill_stroke(ctx, col, 3.5 * s, LINE)
        _stext(ctx, lab, sx * 60 * s, 0, 34 * s, (1, 1, 1), 1.0)
    ctx.restore()


def barmagnets(ctx, x, y, s=1.0, t=0.0, gap=0.3, flip=0.0):
    """Two bar magnets on the counter. gap 0..1 how far apart; flip 1 turns the right one round (N to N)."""
    d = lerp(240, 420, gap) * s
    bar_magnet(ctx, x - d / 2 - 110 * s, y, s)
    bar_magnet(ctx, x + d / 2 + 110 * s, y, s, math.pi * flip)


def hang_magnet(ctx, x, y, s=1.0, t=0.0, ang=0.0, swing=0.0):
    """A bar magnet hanging from a thread tied at (x, y). ang: where it settles; swing: how much it still turns."""
    a = ang + swing * math.sin(t * 4.0) * 1.2
    ctx.rectangle(x - 160 * s, y - 16 * s, 320 * s, 18 * s)   # a wooden ruler across two stacks of books
    fill_stroke(ctx, '#c9a26a', 3 * s, LINE)
    for sx in (-1, 1):
        for k in range(4):
            ctx.rectangle(x + sx * 150 * s - 40 * s, y + 2 * s + k * 50 * s, 80 * s, 50 * s)
            fill_stroke(ctx, ('#d8262e', '#3e8fd6', '#f4c430', '#4f9a3a')[(k + (sx > 0)) % 4], 3 * s, LINE)
    ctx.move_to(x, y); ctx.line_to(x, y + 260 * s)
    setc(ctx, (0.3, 0.3, 0.3)); ctx.set_line_width(2.5 * s); ctx.stroke()
    ctx.save(); ctx.translate(x, y + 260 * s); ctx.scale(1, 0.5)
    bar_magnet(ctx, 0, 0, s, a)
    ctx.restore()


def needle_bowl(ctx, x, y, s=1.0, t=0.0, ang=0.0, swing=0.0):
    joshi.chana_bowl(ctx, x, y, s, t, n=0)
    a = ang + swing * math.sin(t * 3) * 0.8
    cx, cy = x, y - 92 * s
    ellipse(ctx, cx, cy, 70 * s, 18 * s); setc(ctx, '#4f9a3a'); ctx.fill()
    ctx.move_to(cx - math.cos(a) * 80 * s, cy - math.sin(a) * 20 * s)
    ctx.line_to(cx + math.cos(a) * 80 * s, cy + math.sin(a) * 20 * s)
    setc(ctx, '#3a3f48'); ctx.set_line_width(5 * s); ctx.stroke()


def pin(ctx, x, y, s=1.0, t=0.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.move_to(-40 * s, 0); ctx.line_to(40 * s, 0); ctx.arc(40 * s, -8 * s, 8 * s, math.pi / 2, -math.pi / 2)
    ctx.line_to(-30 * s, -16 * s)
    setc(ctx, '#9aa4ae'); ctx.set_line_width(4 * s); ctx.stroke()
    ctx.rectangle(-48 * s, -20 * s, 18 * s, 24 * s); fill_stroke(ctx, '#c8ced4', 2 * s, LINE)
    ctx.restore()


def clip(ctx, x, y, s=1.0, t=0.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.move_to(-30 * s, 10 * s); ctx.line_to(30 * s, 10 * s); ctx.arc(30 * s, 0, 10 * s, math.pi / 2, -math.pi / 2)
    ctx.line_to(-24 * s, -10 * s); ctx.arc_negative(-24 * s, -2 * s, 8 * s, -math.pi / 2, math.pi / 2); ctx.line_to(20 * s, 6 * s)
    setc(ctx, '#7f8a96'); ctx.set_line_width(4 * s); ctx.stroke()
    ctx.restore()


def key(ctx, x, y, s=1.0, t=0.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ellipse(ctx, -40 * s, 0, 26 * s, 26 * s); setc(ctx, '#d6a93a'); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(3 * s); ctx.stroke()
    ellipse(ctx, -40 * s, 0, 9 * s, 9 * s); setc(ctx, '#3a3f48'); ctx.fill()
    poly(ctx, [(-16 * s, -7 * s), (60 * s, -7 * s), (60 * s, 18 * s), (48 * s, 18 * s), (48 * s, 7 * s), (36 * s, 7 * s), (36 * s, 14 * s), (24 * s, 14 * s), (24 * s, 7 * s), (-16 * s, 7 * s)])
    fill_stroke(ctx, '#d6a93a', 3 * s, LINE)
    ctx.restore()


def eraser(ctx, x, y, s=1.0, t=0.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.rectangle(-40 * s, -18 * s, 80 * s, 36 * s); fill_stroke(ctx, '#f28da0', 3 * s, LINE)
    ctx.rectangle(0, -18 * s, 40 * s, 36 * s); fill_stroke(ctx, '#5a8ad6', 3 * s, LINE)
    ctx.restore()


# ---- measuring
def tape_wall(ctx, x, y, s=1.0, t=0.0, h_cm=130, mark=None, old=None, k=1.0):
    """A cloth measuring tape stuck up the wall from the floor at (x, y), 1 cm = 6 px * s. mark: a pencil line at
    that height (cm), old: last year's line. k (0..1) unrolls it."""
    px = 6 * s
    top = y - h_cm * px * k
    ctx.rectangle(x - 22 * s, top, 44 * s, y - top)
    fill_stroke(ctx, '#f7e27a', 2.5 * s, LINE)
    setc(ctx, (0.2, 0.2, 0.2))
    ctx.set_line_width(1.6 * s)
    for c in range(0, int(h_cm * k) + 1):
        yy = y - c * px
        ln = 18 if c % 10 == 0 else (12 if c % 5 == 0 else 6)
        ctx.move_to(x - 22 * s, yy); ctx.line_to(x - 22 * s + ln * s, yy)
    ctx.stroke()
    for c in range(10, int(h_cm * k) + 1, 10):
        _stext(ctx, str(c), x + 6 * s, y - c * px, 14 * s, (0.15, 0.15, 0.2), 1.0, anchor='c')
    for v, col, lab in ((old, (0.5, 0.5, 0.55), 'last Diwali'), (mark, (0.85, 0.2, 0.2), None)):
        if v is not None:
            yy = y - v * px
            ctx.move_to(x - 120 * s, yy); ctx.line_to(x + 120 * s, yy)
            setc(ctx, col); ctx.set_line_width(4 * s); ctx.stroke()
            _stext(ctx, lab or f'{v} cm', x + 130 * s, yy, 30 * s, col, 1.0, font='Kalam', anchor='l')


def span_marks(ctx, x, y, s=1.0, t=0.0, n=4.0, span=150, col='#e9a66a'):
    """Handspans stamped up the wall from (x, y): n of them (float: the last one fades in)."""
    for i in range(int(math.ceil(n))):
        a = min(1.0, n - i)
        yy = y - i * span * s
        ctx.move_to(x, yy); ctx.line_to(x, yy - span * s)
        setc(ctx, hexc(col, a)); ctx.set_line_width(10 * s); ctx.stroke()
        ctx.move_to(x - 30 * s, yy); ctx.line_to(x + 30 * s, yy)
        ctx.move_to(x - 30 * s, yy - span * s); ctx.line_to(x + 30 * s, yy - span * s)
        setc(ctx, (0.3, 0.2, 0.15, a)); ctx.set_line_width(4 * s); ctx.stroke()
        _stext(ctx, str(i + 1), x + 50 * s, yy - span * s / 2, 44 * s, (0.3, 0.2, 0.15), a, font='Kalam', anchor='l')


def thread(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """A red thread laid along Chipku's back and tail (a gecko drawn at (x, y), scale s; k=0) and pulled straight
    along a ruler below him (k=1)."""
    def bez(p0, p1, p2, p3, u):
        a = (1 - u) ** 3; b = 3 * (1 - u) ** 2 * u; c = 3 * (1 - u) * u * u; e = u ** 3
        return (a * p0[0] + b * p1[0] + c * p2[0] + e * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + e * p3[1])
    n = 48
    body = [(0, -150 * s), (0, 70 * s)]
    tail = ((0, 70 * s), (0, 150 * s), (60 * s, 200 * s), (-50 * s, 300 * s))
    curve = []
    for i in range(n + 1):
        u = i / n
        if u < 0.45:
            v = u / 0.45
            curve.append((x, y + lerp(body[0][1], body[1][1], v)))
        else:
            px, py = bez(*tail, (u - 0.45) / 0.55)
            curve.append((x + px, y + py))
    L = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(curve, curve[1:]))
    x0, yl = x - L / 2, y + 420 * s
    pts, run = [], 0.0
    for i, p in enumerate(curve):
        if i:
            run += math.hypot(p[0] - curve[i - 1][0], p[1] - curve[i - 1][1])
        pts.append((lerp(p[0], x0 + run, k), lerp(p[1], yl, k)))
    if k > 0.6:   # the ruler under it: 11 cm = the thread
        a = smooth((k - 0.6) / 0.3)
        cm = L / 11
        ctx.rectangle(x0 - 20 * s, yl + 10 * s, L + 40 * s, 60 * s)
        setc(ctx, (0.98, 0.9, 0.55, a)); ctx.fill_preserve()
        setc(ctx, (0.1, 0.1, 0.1, a)); ctx.set_line_width(3 * s); ctx.stroke()
        for c in range(0, 12):
            xx = x0 + c * cm
            ctx.move_to(xx, yl + 10 * s); ctx.line_to(xx, yl + 34 * s)
            setc(ctx, (0.1, 0.1, 0.1, a)); ctx.set_line_width(2.5 * s); ctx.stroke()
            _stext(ctx, str(c), xx, yl + 50 * s, 18 * s, (0.1, 0.1, 0.1), a)
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    setc(ctx, '#d8262e'); ctx.set_line_width(6 * s); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()


# ---- water
def puddle(ctx, x, y, s=1.0, t=0.0, k=1.0):
    if k <= 0.01:
        ellipse(ctx, x, y, 200 * s, 40 * s)
        setc(ctx, (0.45, 0.35, 0.3, 0.12)); ctx.fill()
        return
    ellipse(ctx, x, y, 260 * s * (0.3 + 0.7 * k), 58 * s * (0.3 + 0.7 * k))
    ctx.set_source(rad_grad(x - 40 * s, y - 10 * s, 4, 260 * s, [(0, (0.75, 0.85, 0.95, 0.9)), (1, (0.45, 0.6, 0.75, 0.85))]))
    ctx.fill_preserve()
    setc(ctx, (0.3, 0.4, 0.5, 0.6)); ctx.set_line_width(3 * s); ctx.stroke()
    for i in range(2):
        rr = ((t * 0.6 + i * 0.5) % 1)
        ellipse(ctx, x + 40 * s, y, 120 * s * rr * k, 24 * s * rr * k)
        setc(ctx, (1, 1, 1, 0.35 * (1 - rr))); ctx.set_line_width(2 * s); ctx.stroke()


def boat(ctx, x, y, s=1.0, t=0.0):
    b = math.sin(t * 2.5) * 4 * s
    poly(ctx, [(x - 70 * s, y - 20 * s + b), (x + 70 * s, y - 20 * s + b), (x + 45 * s, y + b), (x - 45 * s, y + b)])
    fill_stroke(ctx, '#fbfaf2', 3 * s, LINE)
    poly(ctx, [(x - 35 * s, y - 20 * s + b), (x, y - 80 * s + b), (x + 35 * s, y - 20 * s + b)])
    fill_stroke(ctx, '#f2efe2', 3 * s, LINE)


def glass(ctx, x, y, s=1.0, t=0.0, drops=0.0, fill='#f5f0a0', level=0.75, ice=0.0):
    """A glass of nimbu paani; drops 0..1: condensation on the outside (and a trickle)."""
    w0, w1, h = 70 * s, 56 * s, 210 * s
    poly(ctx, [(x - w0, y - h), (x + w0, y - h), (x + w1, y), (x - w1, y)])
    setc(ctx, (0.9, 0.96, 1.0, 0.35)); ctx.fill()
    lv = y - h * level
    poly(ctx, [(x - lerp(w1, w0, level), lv), (x + lerp(w1, w0, level), lv), (x + w1, y), (x - w1, y)])
    setc(ctx, hexc(fill, 0.85)); ctx.fill()
    for i in range(int(3 * ice)):
        ctx.rectangle(x - 40 * s + i * 30 * s, lv - 8 * s + (i % 2) * 14 * s, 34 * s, 30 * s)
        setc(ctx, (0.92, 0.97, 1.0, 0.85)); ctx.fill_preserve(); setc(ctx, (0.5, 0.6, 0.7, 0.7)); ctx.set_line_width(2 * s); ctx.stroke()
    poly(ctx, [(x - w0, y - h), (x + w0, y - h), (x + w1, y), (x - w1, y)])
    setc(ctx, LINE); ctx.set_line_width(3.5 * s); ctx.stroke()
    ctx.move_to(x - w0 + 14 * s, y - h + 20 * s); ctx.line_to(x - w1 + 12 * s, y - 20 * s)
    setc(ctx, (1, 1, 1, 0.6)); ctx.set_line_width(6 * s); ctx.stroke()
    if drops > 0.01:
        r = _r(5)
        for i in range(int(46 * drops)):
            u, v = r.uniform(-0.9, 0.9), r.uniform(0.05, 0.95)
            dx = x + u * lerp(w0, w1, v)
            dy = y - h + v * h
            rr = r.uniform(3, 7) * s
            ellipse(ctx, dx, dy, rr, rr * 1.2)
            setc(ctx, (0.85, 0.95, 1.0, 0.85)); ctx.fill_preserve()
            setc(ctx, (0.3, 0.45, 0.6, 0.6)); ctx.set_line_width(1.2 * s); ctx.stroke()
        if drops > 0.7:   # a little ring of water on the counter
            ellipse(ctx, x, y + 2 * s, w1 + 18 * s, 10 * s)
            setc(ctx, (0.6, 0.8, 0.95, 0.5 * (drops - 0.7) / 0.3)); ctx.fill()


def ice_tray(ctx, x, y, s=1.0, t=0.0, melt=0.0):
    ctx.rectangle(x - 160 * s, y - 50 * s, 320 * s, 50 * s); fill_stroke(ctx, '#8fd0f0', 3 * s, LINE)
    for i in range(4):
        cx = x - 120 * s + i * 80 * s
        sz = (1 - melt) * 30 * s
        if sz > 1:
            ctx.rectangle(cx - sz, y - 50 * s - sz * 1.1, 2 * sz, sz * 1.3)
            setc(ctx, (0.93, 0.98, 1.0, 0.95)); ctx.fill_preserve(); setc(ctx, (0.4, 0.55, 0.7)); ctx.set_line_width(2 * s); ctx.stroke()
    if melt > 0.05:
        ellipse(ctx, x, y - 50 * s, 150 * s, 10 * s * melt); setc(ctx, (0.6, 0.85, 1.0, 0.8)); ctx.fill()


def clothesline(ctx, x, y, s=1.0, t=0.0, wet_a=1.0, wet_b=1.0):
    """Two hankies on a line: a folded one (left) and a spread one (right). wet 1 = dark and dripping."""
    ctx.move_to(x - 420 * s, y); ctx.line_to(x + 420 * s, y)
    setc(ctx, (0.3, 0.3, 0.3)); ctx.set_line_width(3 * s); ctx.stroke()
    for (cx, w, h, wet) in ((x - 200 * s, 90 * s, 70 * s, wet_a), (x + 200 * s, 220 * s, 200 * s, wet_b)):
        sway = math.sin(t * 2 + cx) * 4 * s
        poly(ctx, [(cx - w / 2, y), (cx + w / 2, y), (cx + w / 2 + sway, y + h), (cx - w / 2 + sway, y + h)])
        fill_stroke(ctx, mix('#f2d6e6', '#b68aa6', wet), 3 * s, LINE)
        for k in (-1, 1):
            ctx.rectangle(cx + k * w * 0.35 - 6 * s, y - 14 * s, 12 * s, 26 * s); fill_stroke(ctx, '#3e8fd6', 2 * s, LINE)
        if wet > 0.3:
            dy = (t * 120) % 80
            ellipse(ctx, cx, y + h + 10 * s + dy * s, 5 * s, 7 * s); setc(ctx, (0.5, 0.7, 0.95, wet)); ctx.fill()


def cloud(ctx, x, y, s=1.0, t=0.0, dark=0.0):
    for (dx, dy, r) in ((-110, 10, 70), (-40, -30, 90), (50, -20, 80), (120, 15, 60), (0, 25, 80)):
        ellipse(ctx, x + dx * s + math.sin(t * 0.4) * 6 * s, y + dy * s, r * s, r * 0.8 * s)
        setc(ctx, mix('#ffffff', '#7a8494', dark)); ctx.fill()


def sun(ctx, x, y, s=1.0, t=0.0):
    ctx.set_source(rad_grad(x, y, 10 * s, 220 * s, [(0, (1, 0.95, 0.6, 0.9)), (1, (1, 0.9, 0.5, 0))]))
    ctx.arc(x, y, 220 * s, 0, 6.29); ctx.fill()
    ellipse(ctx, x, y, 70 * s, 70 * s); setc(ctx, '#ffd84a'); ctx.fill()


def vapour(ctx, x, y, s=1.0, t=0.0, k=1.0):
    """Wavy lines of water vapour rising (from the puddle, a cup)."""
    for i in range(5):
        ph = (t * 0.5 + i * 0.2) % 1
        xx = x + (i - 2) * 50 * s
        ctx.move_to(xx, y - ph * 300 * s)
        for j in range(8):
            ctx.line_to(xx + math.sin(j * 1.2 + t * 3 + i) * 12 * s, y - ph * 300 * s - j * 14 * s)
        setc(ctx, (1, 1, 1, 0.6 * k * (1 - ph))); ctx.set_line_width(4 * s); ctx.stroke()


# ---- temperature
def bowls3(ctx, x, y, s=1.0, t=0.0, labels=True):
    """Three bowls: warm (steam), tap water, ice water."""
    for i, (lab, col, steam, ice) in enumerate((('WARM', '#f6c9a0', 1, 0), ('TAP', '#cfe6f5', 0, 0), ('ICE', '#bfe6ff', 0, 1))):
        bx = x + (i - 1) * 300 * s
        joshi.chana_bowl(ctx, bx, y, s * 0.85, t, n=0)
        ellipse(ctx, bx, y - 76 * s, 108 * s, 15 * s); setc(ctx, hexc(col, 0.9)); ctx.fill()
        if steam:
            vapour(ctx, bx, y - 90 * s, s * 0.6, t, 0.8)
        if ice:
            for k in range(3):
                ctx.rectangle(bx - 60 * s + k * 42 * s, y - 92 * s + (k % 2) * 6 * s, 30 * s, 22 * s)
                setc(ctx, (0.95, 0.99, 1.0)); ctx.fill_preserve(); setc(ctx, (0.4, 0.55, 0.7)); ctx.set_line_width(2 * s); ctx.stroke()
        if labels:
            _stext(ctx, lab, bx, y + 40 * s, 34 * s, (0.25, 0.25, 0.3), 1.0, font='Kalam')


def thermo(ctx, x, y, s=1.0, t=0.0, reading=37.0, lo=0, hi=110, kind='lab', show=True):
    """A thermometer standing up, (x, y) its bulb. kind 'lab': glass tube, 'digital': a clinical one with a display."""
    if kind == 'digital':
        _round_rect(ctx, x - 34 * s, y - 330 * s, 68 * s, 330 * s, 30 * s); fill_stroke(ctx, '#e9eef4', 3.5 * s, LINE)
        ctx.rectangle(x - 26 * s, y - 250 * s, 52 * s, 110 * s); fill_stroke(ctx, '#bfe0c8', 3 * s, LINE)
        ctx.save(); ctx.translate(x, y - 195 * s); ctx.rotate(-math.pi / 2)
        _stext(ctx, f'{reading:.1f}°C', 0, 0, 30 * s, (0.1, 0.2, 0.15), 1.0)
        ctx.restore()
        ctx.rectangle(x - 8 * s, y, 16 * s, 70 * s); fill_stroke(ctx, '#b8c1cb', 3 * s, LINE)
        return
    hgt = 560 * s
    _round_rect(ctx, x - 26 * s, y - hgt, 52 * s, hgt, 26 * s); fill_stroke(ctx, '#f4f8fb', 3.5 * s, LINE)
    ellipse(ctx, x, y, 36 * s, 36 * s); setc(ctx, '#d8262e'); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(3.5 * s); ctx.stroke()
    top = y - 40 * s - (hgt - 80 * s) * (reading - lo) / (hi - lo)
    ctx.rectangle(x - 7 * s, top, 14 * s, y - top); setc(ctx, '#d8262e'); ctx.fill()
    for c in range(lo, hi + 1, 10):
        yy = y - 40 * s - (hgt - 80 * s) * (c - lo) / (hi - lo)
        ctx.move_to(x + 12 * s, yy); ctx.line_to(x + 26 * s, yy)
        setc(ctx, (0.2, 0.2, 0.25)); ctx.set_line_width(2 * s); ctx.stroke()
        if c % 20 == 0 or c == 100:
            _stext(ctx, str(c), x + 34 * s, yy, 22 * s, (0.2, 0.2, 0.25), 1.0, anchor='l')


# ---- separating
def dal_plate(ctx, x, y, s=1.0, t=0.0, stones=4, picked=0.0):
    ellipse(ctx, x, y, 230 * s, 70 * s)
    ctx.set_source(_steel(x - 230 * s, x + 230 * s)); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(3.5 * s); ctx.stroke()
    r = _r(12)
    for _ in range(170):
        ellipse(ctx, x + r.uniform(-170, 170) * s, y + r.uniform(-40, 40) * s, 8 * s, 6 * s)
        setc(ctx, mix('#f2b630', '#e39a20', r.random())); ctx.fill()
    left = stones - int(picked * stones + 1e-6)
    for i in range(left):
        sx, sy = x + (-120 + i * 70) * s, y + (-10 + (i % 2) * 22) * s
        poly(ctx, [(sx - 12 * s, sy), (sx - 4 * s, sy - 12 * s), (sx + 12 * s, sy - 8 * s), (sx + 10 * s, sy + 8 * s), (sx - 6 * s, sy + 9 * s)])
        fill_stroke(ctx, '#6a625c', 2 * s, LINE)


def chhalni(ctx, x, y, s=1.0, t=0.0, k=0.0, shake=1.0):
    """A round sieve held over a bowl; flour falls through (k 0..1), bran stays on top."""
    dx = math.sin(t * 14) * 10 * s * shake
    joshi.chana_bowl(ctx, x, y + 260 * s, s, t, n=0)
    ellipse(ctx, x, y + 170 * s, 130 * s * min(1, k + 0.1), 16 * s)
    setc(ctx, '#f5efe2'); ctx.fill()
    if 0.02 < k < 0.98:
        r = _r(int(t * 24))
        for _ in range(40):
            ellipse(ctx, x + dx + r.uniform(-100, 100) * s, y + r.uniform(20, 160) * s, 3 * s, 3 * s)
            setc(ctx, (0.97, 0.94, 0.86)); ctx.fill()
    ellipse(ctx, x + dx, y, 170 * s, 40 * s); fill_stroke(ctx, '#c9a26a', 5 * s, LINE)
    ellipse(ctx, x + dx, y, 150 * s, 32 * s); setc(ctx, '#7d6a52'); ctx.fill()
    ctx.save(); ellipse(ctx, x + dx, y, 150 * s, 32 * s); ctx.clip()
    setc(ctx, (0.85, 0.8, 0.7, 0.6)); ctx.set_line_width(1.5 * s)
    for i in range(-20, 21):
        ctx.move_to(x + dx + i * 8 * s, y - 40 * s); ctx.line_to(x + dx + i * 8 * s, y + 40 * s)
        ctx.move_to(x + dx - 160 * s, y + i * 4 * s); ctx.line_to(x + dx + 160 * s, y + i * 4 * s)
    ctx.stroke()
    ellipse(ctx, x + dx, y, 120 * s * (1 - k * 0.7), 22 * s * (1 - k * 0.6)); setc(ctx, (0.96, 0.93, 0.85, 1 - k * 0.6)); ctx.fill()
    r = _r(4)
    for _ in range(14):   # bran
        ellipse(ctx, x + dx + r.uniform(-90, 90) * s, y + r.uniform(-16, 16) * s, 7 * s, 4 * s); setc(ctx, '#a8743a'); ctx.fill()
    ctx.restore()


def soop(ctx, x, y, s=1.0, t=0.0, k=0.0, toss=1.0):
    """A winnowing soop held at (x, y) (its front edge). k 0..1: husk blowing away to the right, grain falling down."""
    lift = abs(math.sin(t * 5)) * 30 * s * toss
    poly(ctx, [(x - 180 * s, y - 40 * s - lift), (x + 120 * s, y - lift), (x + 120 * s, y + 40 * s - lift), (x - 160 * s, y + 70 * s - lift)])
    fill_stroke(ctx, '#d9b56a', 4 * s, LINE)
    setc(ctx, (0.6, 0.45, 0.2, 0.5)); ctx.set_line_width(2 * s)
    for i in range(8):
        ctx.move_to(x - 170 * s + i * 36 * s, y - 36 * s - lift + i * 5 * s); ctx.line_to(x - 150 * s + i * 34 * s, y + 66 * s - lift - i * 3 * s)
    ctx.stroke()
    if toss > 0.01:
        r = _r(int(t * 12) % 30)
        for i in range(40):   # husk flying with the wind
            u = (t * 0.7 + i / 40.0) % 1
            hx = x + 120 * s + u * 600 * s
            hy = y - 40 * s - math.sin(u * 3) * 80 * s + r.uniform(-30, 30) * s
            ellipse(ctx, hx, hy, 9 * s, 4 * s); setc(ctx, (0.85, 0.72, 0.45, 0.9 * (1 - u))); ctx.fill()
        for i in range(30):   # grain falling straight down
            u = (t * 1.3 + i / 30.0) % 1
            ellipse(ctx, x + 100 * s + r.uniform(-10, 30) * s, y + 40 * s + u * 300 * s, 5 * s, 4 * s); setc(ctx, (0.95, 0.93, 0.85)); ctx.fill()
    ellipse(ctx, x + 140 * s, y + 380 * s, 120 * s * (0.4 + 0.6 * k), 26 * s * (0.4 + 0.6 * k)); setc(ctx, '#f4efe0'); ctx.fill()


def muddy(ctx, x, y, s=1.0, t=0.0, settle=0.0, pour=0.0):
    """A glass of muddy water. settle 0..1: the mud sinks to a layer at the bottom."""
    w, h = 80 * s, 300 * s
    ctx.rectangle(x - w, y - h, 2 * w, h); setc(ctx, (0.9, 0.96, 1.0, 0.3)); ctx.fill()
    lv = y - h * (0.85 - 0.3 * pour)
    ctx.rectangle(x - w, lv, 2 * w, y - lv)
    setc(ctx, mix('#9a7650', '#cfe4f0', smooth(settle))); ctx.fill()
    mh = 40 * s * smooth(settle)
    ctx.rectangle(x - w, y - mh, 2 * w, mh); setc(ctx, '#6e5236'); ctx.fill()
    r = _r(8)
    for _ in range(int(30 * (1 - settle))):
        ellipse(ctx, x + r.uniform(-70, 70) * s, lv + r.uniform(10, y - lv - 10), 4 * s, 4 * s); setc(ctx, '#5e4430'); ctx.fill()
    ctx.rectangle(x - w, y - h, 2 * w, h); setc(ctx, LINE); ctx.set_line_width(3.5 * s); ctx.stroke()
    ctx.move_to(x - w + 14 * s, y - h + 20 * s); ctx.line_to(x - w + 14 * s, y - 20 * s)
    setc(ctx, (1, 1, 1, 0.6)); ctx.set_line_width(6 * s); ctx.stroke()


def strainer(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """Chai being poured through a strainer into a cup. k 0..1: how full the cup is."""
    ctx.rectangle(x - 70 * s, y - 130 * s, 140 * s, 130 * s)
    fill_stroke(ctx, '#fbfaf4', 3.5 * s, LINE)
    ctx.rectangle(x - 66 * s, y - 126 * s * k, 132 * s, 126 * s * k); setc(ctx, '#c88a50'); ctx.fill()
    ctx.arc(x + 70 * s, y - 70 * s, 30 * s, -1.4, 1.4); setc(ctx, LINE); ctx.set_line_width(8 * s); ctx.stroke()
    sy = y - 190 * s
    ellipse(ctx, x, sy, 80 * s, 22 * s); fill_stroke(ctx, '#b8c1cb', 3 * s, LINE)
    ctx.move_to(x + 80 * s, sy); ctx.line_to(x + 230 * s, sy - 20 * s); setc(ctx, '#3a3f48'); ctx.set_line_width(10 * s); ctx.stroke()
    r = _r(6)
    for _ in range(int(10 + 30 * k)):   # leaves caught in the strainer
        ellipse(ctx, x + r.uniform(-60, 60) * s, sy + r.uniform(-10, 10) * s, 6 * s, 4 * s); setc(ctx, '#4a2e1a'); ctx.fill()
    if 0.02 < k < 0.98:
        ctx.move_to(x - 10 * s, sy - 200 * s); ctx.line_to(x, sy - 10 * s)
        ctx.move_to(x, sy + 14 * s); ctx.line_to(x, y - 126 * s * k)
        setc(ctx, '#c88a50'); ctx.set_line_width(10 * s); ctx.stroke()


def salt_plate(ctx, x, y, s=1.0, t=0.0, dry=0.0):
    ellipse(ctx, x, y, 200 * s, 56 * s)
    ctx.set_source(_steel(x - 200 * s, x + 200 * s)); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(3.5 * s); ctx.stroke()
    ellipse(ctx, x, y - 4 * s, 170 * s * (1 - dry * 0.3), 42 * s * (1 - dry * 0.3)); setc(ctx, (0.7, 0.85, 0.95, 0.8 * (1 - dry))); ctx.fill()
    r = _r(2)
    for _ in range(int(60 * dry)):
        cx, cy = x + r.uniform(-150, 150) * s, y + r.uniform(-34, 30) * s
        ctx.rectangle(cx, cy, 7 * s, 7 * s); setc(ctx, (1, 1, 1)); ctx.fill_preserve(); setc(ctx, (0.6, 0.65, 0.7)); ctx.set_line_width(1 * s); ctx.stroke()


# ---- materials
SWATCH = dict(newspaper=('#ece6d6', 'NEWSPAPER'), cloth=('#e8b04a', 'CLOTH'), plastic=('#d6eefa', 'PLASTIC'),
              foil=('#c9d0d8', 'FOIL'))


def swatches(ctx, x, y, s=1.0, t=0.0, drops=0.0, soak=0.0, lit=0.0, names=True):
    """Four squares of material in a row on the counter. drops 0..1 water poured; soak 0..1 newspaper and cloth
    drink it, the beads stay on plastic and foil; lit 0..1 light behind (plastic glows, foil blocks)."""
    for i, kname in enumerate(('newspaper', 'cloth', 'plastic', 'foil')):
        col, lab = SWATCH[kname]
        cx = x + (i - 1.5) * 230 * s
        w = 190 * s
        if lit > 0.01 and kname == 'plastic':
            ctx.set_source(rad_grad(cx, y - w / 2, 4, 200 * s, [(0, (1, 1, 0.85, 0.9 * lit)), (1, (1, 1, 0.9, 0))]))
            ctx.arc(cx, y - w / 2, 200 * s, 0, 6.29); ctx.fill()
        ctx.rectangle(cx - w / 2, y - w, w, w)
        a = 0.45 if kname == 'plastic' else 1.0
        dark = lit * (0.7 if kname in ('foil',) else 0.35 if kname in ('newspaper', 'cloth') else 0)
        setc(ctx, tuple(mix(col, '#2a2a30', dark))[:3] + (a,)); ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(3 * s); ctx.stroke()
        if kname == 'newspaper':
            setc(ctx, (0.3, 0.3, 0.3, 0.5)); ctx.set_line_width(3 * s)
            for j in range(8):
                ctx.move_to(cx - w * 0.4, y - w * 0.85 + j * 20 * s); ctx.line_to(cx + w * 0.4, y - w * 0.85 + j * 20 * s)
            ctx.stroke()
        if kname == 'foil':
            ctx.move_to(cx - w * 0.4, y - w * 0.2); ctx.line_to(cx + w * 0.2, y - w * 0.8)
            setc(ctx, (1, 1, 1, 0.7)); ctx.set_line_width(8 * s); ctx.stroke()
        if drops > 0.01:
            absorbs = kname in ('newspaper', 'cloth')
            if absorbs:
                ellipse(ctx, cx, y - w / 2, 60 * s * soak, 50 * s * soak); setc(ctx, (0.3, 0.3, 0.35, 0.35 * soak)); ctx.fill()
                bead = drops * (1 - soak)
            else:
                bead = drops
            for (dx, dy) in ((-30, -20), (25, 10), (0, 35)):
                if bead > 0.05:
                    ellipse(ctx, cx + dx * s, y - w / 2 + dy * s, 14 * s * bead, 12 * s * bead)
                    setc(ctx, (0.75, 0.9, 1.0, 0.9)); ctx.fill_preserve(); setc(ctx, (0.3, 0.45, 0.6)); ctx.set_line_width(1.5 * s); ctx.stroke()
        if names:
            _stext(ctx, lab, cx, y + 40 * s, 26 * s, (0.25, 0.25, 0.3), 1.0)


def raincoat(ctx, x, y, s=1.0, t=0.0, k=1.0):
    """A clear plastic sheet over Dabba (x, y = the ground under him, s = his scale)."""
    if k <= 0.01:
        return
    top = y - 560 * s - (1 - k) * 400 * s
    poly(ctx, [(x - 60 * s, top), (x + 60 * s, top), (x + 230 * s, y - 80 * s), (x - 230 * s, y - 80 * s)])
    setc(ctx, (0.8, 0.92, 1.0, 0.28 * k)); ctx.fill_preserve()
    setc(ctx, (0.4, 0.6, 0.8, 0.8 * k)); ctx.set_line_width(4 * s); ctx.stroke()
    ctx.move_to(x - 40 * s, top + 30 * s); ctx.line_to(x - 180 * s, y - 120 * s)
    setc(ctx, (1, 1, 1, 0.5 * k)); ctx.set_line_width(8 * s); ctx.stroke()


def rain(ctx, x, y, s=1.0, t=0.0, k=1.0):
    """Rain streaks over the whole picture (draw as a front prop; x, y unused)."""
    if k <= 0.01:
        return
    ctx.save()
    r = _r(31)
    setc(ctx, (0.8, 0.88, 1.0, 0.55 * k)); ctx.set_line_width(3)
    for i in range(int(160 * k)):
        x0 = r.uniform(-400, W + 400)
        y0 = (r.uniform(-700, H + 400) + t * 1400) % (H + 1400) - 700
        ctx.move_to(x0, y0); ctx.line_to(x0 - 10, y0 + 46)
    ctx.stroke()
    ctx.restore()


# ---- plants
def leaf(ctx, x, y, s=1.0, t=0.0, kind='net', lit=0.0, ang=0.0):
    """A big leaf seen close: kind 'net' (gudhal: reticulate veins) or 'grass' (parallel veins)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    if lit > 0.01:
        ctx.set_source(rad_grad(0, 0, 10, 420 * s, [(0, (1, 1, 0.8, 0.6 * lit)), (1, (1, 1, 0.8, 0))]))
        ctx.arc(0, 0, 420 * s, 0, 6.29); ctx.fill()
    if kind == 'net':
        ctx.move_to(0, 300 * s)
        ctx.curve_to(-260 * s, 150 * s, -230 * s, -200 * s, 0, -330 * s)
        ctx.curve_to(230 * s, -200 * s, 260 * s, 150 * s, 0, 300 * s)
        ctx.close_path()
        ctx.set_source(rad_grad(-40 * s, -60 * s, 10, 330 * s, [(0, mix('#6ab84a', '#d8f09a', lit * 0.6)), (1, '#2f7a35')])); ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
        vc = (0.9, 1.0, 0.75, 0.85)
        ctx.move_to(0, 380 * s); ctx.line_to(0, -320 * s); setc(ctx, vc); ctx.set_line_width(7 * s); ctx.stroke()
        for i in range(6):
            yy = 220 * s - i * 90 * s
            for sx in (-1, 1):
                ctx.move_to(0, yy); ctx.curve_to(sx * 60 * s, yy - 30 * s, sx * 120 * s, yy - 70 * s, sx * 170 * s * (1 - abs(i - 2.5) * 0.12), yy - 120 * s)
        setc(ctx, vc); ctx.set_line_width(4 * s); ctx.stroke()
        r = _r(3)   # the little net between
        ctx.set_line_width(2 * s); setc(ctx, (0.9, 1.0, 0.75, 0.55))
        for _ in range(70):
            px, py = r.uniform(-170, 170) * s, r.uniform(-250, 230) * s
            if abs(px) / (190 * s) + abs(py) / (330 * s) < 0.9:
                ctx.move_to(px, py); ctx.line_to(px + r.uniform(-30, 30) * s, py + r.uniform(-30, 30) * s)
        ctx.stroke()
    else:
        ctx.move_to(-50 * s, 380 * s); ctx.curve_to(-70 * s, 0, -40 * s, -260 * s, 0, -380 * s)
        ctx.curve_to(40 * s, -260 * s, 70 * s, 0, 50 * s, 380 * s); ctx.close_path()
        ctx.set_source(lin_grad(-60 * s, 0, 60 * s, 0, [(0, '#3f8a30'), (0.5, mix('#7ac24f', '#d8f09a', lit * 0.6)), (1, '#3f8a30')])); ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
        setc(ctx, (0.9, 1.0, 0.75, 0.85)); ctx.set_line_width(3 * s)
        for i in range(-3, 4):
            ctx.move_to(i * 12 * s, 370 * s); ctx.curve_to(i * 15 * s, 0, i * 9 * s, -240 * s, i * 2 * s, -360 * s)
        ctx.stroke()
    ctx.restore()


def roots(ctx, x, y, s=1.0, t=0.0, kind='tap', k=1.0):
    """A small plant held up so its roots show. (x, y) = where the stem meets the roots. k 0..1 reveal (soil falls)."""
    if kind == 'tap':
        herb(ctx, x, y, s * 0.9, t)
        ctx.move_to(x, y); ctx.curve_to(x + 6 * s, y + 120 * s, x - 6 * s, y + 220 * s, x, y + 300 * s * k)
        setc(ctx, LINE); ctx.set_line_width(20 * s); ctx.stroke_preserve()
        setc(ctx, '#d9b27a'); ctx.set_line_width(14 * s); ctx.stroke()
        setc(ctx, '#a8784a'); ctx.set_line_width(4 * s)
        for i in range(7):
            yy = y + 40 * s + i * 36 * s * k
            for sx in (-1, 1):
                ctx.move_to(x, yy); ctx.line_to(x + sx * (50 - i * 5) * s, yy + 30 * s)
        ctx.stroke()
    else:
        grass_tuft(ctx, x, y, s * 1.2, t)
        r = _r(5)
        setc(ctx, '#a8784a'); ctx.set_line_width(4.5 * s)
        for i in range(22):
            a = r.uniform(-0.9, 0.9)
            L = r.uniform(140, 200) * s * k
            ctx.move_to(x + r.uniform(-12, 12) * s, y)
            ctx.curve_to(x + math.sin(a) * L * 0.3, y + L * 0.4, x + math.sin(a) * L * 0.8, y + L * 0.7, x + math.sin(a) * L, y + L)
        ctx.stroke()
    if k < 0.99:   # soil still stuck on
        ellipse(ctx, x, y + 80 * s, 90 * s * (1 - k), 70 * s * (1 - k)); setc(ctx, '#6b4a2e'); ctx.fill()


# ---- the night terrace
def torch_beam(ctx, x, y, s=1.0, t=0.0, ang=0.0, length=900, k=1.0):
    if k <= 0.01:
        return
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.move_to(0, -18 * s); ctx.line_to(length * s, -160 * s); ctx.line_to(length * s, 160 * s); ctx.line_to(0, 18 * s); ctx.close_path()
    ctx.set_source(lin_grad(0, 0, length * s, 0, [(0, (1, 0.97, 0.8, 0.55 * k)), (1, (1, 0.97, 0.8, 0.0))]))
    ctx.fill()
    ctx.restore()


def lit_ball(ctx, x, y, s=1.0, t=0.0, light_from=0.0):
    """A laddoo used as the Moon: the half facing the light (angle light_from, radians, 0 = from the right) is
    bright, the other half dark."""
    R = 40 * s
    ellipse(ctx, x, y, R, R)
    ctx.set_source(rad_grad(x - 10 * s, y - 10 * s, 2, R * 1.2, [(0, '#ffd36a'), (1, '#c97d17')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(3 * s); ctx.stroke()
    ctx.save(); ctx.translate(x, y); ctx.rotate(light_from + math.pi)
    ctx.arc(0, 0, R, -math.pi / 2, math.pi / 2); ctx.close_path()
    setc(ctx, (0.05, 0.05, 0.15, 0.6)); ctx.fill()
    ctx.restore()


def water_tank(ctx, x, y, s=1.0, t=0.0):
    ctx.rectangle(x - 110 * s, y - 300 * s, 220 * s, 300 * s)
    ctx.set_source(lin_grad(x - 110 * s, 0, x + 110 * s, 0, [(0, '#2a2a2e'), (0.4, '#55555c'), (1, '#1d1d22')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
    for k in range(4):
        ctx.move_to(x - 110 * s, y - 60 * s - k * 70 * s); ctx.line_to(x + 110 * s, y - 60 * s - k * 70 * s)
    setc(ctx, (0, 0, 0, 0.4)); ctx.stroke()
    ellipse(ctx, x, y - 300 * s, 110 * s, 20 * s); fill_stroke(ctx, '#3a3a40', 3 * s, LINE)


def moon_prop(ctx, x, y, s=1.0, t=0.0, phase=0.5):
    moon_draw(ctx, x, y, 90 * s, phase)


def stars_prop(ctx, x, y, s=1.0, t=0.0, k=1.0):
    r = _r(44)
    for i in range(90):
        star(ctx, r.uniform(-300, W + 300), r.uniform(-500, 760), r.uniform(1.5, 3.5), 0.85 * k, t, i)


PROPS.update(thali=thali, paper=paper, chips=chips, magnet=lambda ctx, x, y, sc, t=0.0, ang=0.0: magnet_u(ctx, x, y, sc, ang, t),
             barmagnets=barmagnets, hang_magnet=hang_magnet, needle_bowl=needle_bowl, pin=pin, clip=clip, key=key,
             eraser=eraser, tape_wall=tape_wall, span_marks=span_marks, thread=thread, puddle=puddle, boat=boat,
             glass=glass, ice_tray=ice_tray, clothesline=clothesline, cloud=cloud, sun=sun, vapour=vapour,
             bowls3=bowls3, thermo=thermo, dal_plate=dal_plate, chhalni=chhalni, soop=soop, muddy=muddy,
             strainer=strainer, salt_plate=salt_plate, swatches=swatches, raincoat=raincoat, rain=rain, leaf=leaf,
             roots=roots, torch_beam=torch_beam, lit_ball=lit_ball, water_tank=water_tank, moon=moon_prop,
             stars=stars_prop, guava=lambda ctx, x, y, sc, t=0.0: guava(ctx, x, y, sc),
             food=lambda ctx, x, y, sc, t=0.0, it='roti': food(ctx, it, x, y, sc),
             herb=herb, grass=grass_tuft, hibiscus=lambda ctx, x, y, sc, t=0.0: hibiscus(ctx, x, y, sc))


def bucket(ctx, x, y, s=1.0, t=0.0, steam=1.0):
    """A steel bath bucket of warm water, (x, y) its bottom."""
    poly(ctx, [(x - 130 * s, y - 260 * s), (x + 130 * s, y - 260 * s), (x + 100 * s, y), (x - 100 * s, y)])
    ctx.set_source(_steel(x - 130 * s, x + 130 * s)); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
    ellipse(ctx, x, y - 260 * s, 130 * s, 26 * s); fill_stroke(ctx, '#d9dfe6', 4 * s, LINE)
    ellipse(ctx, x, y - 256 * s, 116 * s, 20 * s); setc(ctx, (0.65, 0.82, 0.92)); ctx.fill()
    ctx.move_to(x - 120 * s, y - 250 * s); ctx.curve_to(x - 120 * s, y - 380 * s, x + 120 * s, y - 380 * s, x + 120 * s, y - 250 * s)
    setc(ctx, (0.35, 0.38, 0.42)); ctx.set_line_width(6 * s); ctx.stroke()
    if steam > 0.01:
        vapour(ctx, x, y - 270 * s, s * 0.8, t, 0.7 * steam)


PROPS['bucket'] = bucket


# ================================================================ things in hands
def _h(fn):
    return fn


def _hold_magnet(ctx, hands, s, lw, t):
    magnet_u(ctx, hands[1][0], hands[1][1] - 10 * s, s * 0.55, 0.0, t)


def _hold_chip(ctx, hands, s, lw, t):
    x, y = hands[1][0] + 6 * s, hands[1][1] - 20 * s
    ellipse(ctx, x, y, 26 * s, 16 * s); setc(ctx, '#f5c542'); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(lw * 0.7); ctx.stroke()


def _hold_guava(ctx, hands, s, lw, t):
    guava(ctx, hands[1][0] + 4 * s, hands[1][1] - 26 * s, s * 0.9)


def _hold_ice(ctx, hands, s, lw, t):
    x, y = hands[1][0], hands[1][1] - 20 * s
    ctx.rectangle(x - 20 * s, y - 20 * s, 40 * s, 36 * s)
    setc(ctx, (0.92, 0.98, 1.0, 0.95)); ctx.fill_preserve(); setc(ctx, (0.4, 0.55, 0.7)); ctx.set_line_width(lw * 0.6); ctx.stroke()


def _hold_torch(ctx, hands, s, lw, t):
    x, y = hands[1][0], hands[1][1] - 10 * s
    ctx.rectangle(x - 14 * s, y - 50 * s, 28 * s, 80 * s); fill_stroke(ctx, '#3e8fd6', lw * 0.7, LINE)
    ellipse(ctx, x, y - 52 * s, 20 * s, 8 * s); fill_stroke(ctx, '#fff6c0', lw * 0.6, LINE)


def _hold_leaf_net(ctx, hands, s, lw, t):
    leaf(ctx, hands[1][0], hands[1][1] - 70 * s, s * 0.2, t, 'net')


def _hold_leaf_grass(ctx, hands, s, lw, t):
    leaf(ctx, hands[1][0], hands[1][1] - 70 * s, s * 0.18, t, 'grass')


def _hold_thermo(ctx, hands, s, lw, t):
    thermo(ctx, hands[1][0], hands[1][1] + 10 * s, s * 0.35, t, 37.0, kind='digital')


def _hold_moon_laddoo(ctx, hands, s, lw, t):
    joshi.laddoo(ctx, hands[1][0] + 4 * s, hands[1][1] - 30 * s, s * 1.3)


def _hold_soop(ctx, hands, s, lw, t):
    soop(ctx, hands[1][0] + 40 * s, hands[1][1], s * 0.6, t, 0.0, toss=0.0)


def _hold_paper(ctx, hands, s, lw, t):
    paper(ctx, hands[1][0], hands[1][1] + 10 * s, s * 0.45, t, grease=1.0)


people.HOLDS.update(magnet=_hold_magnet, chip=_hold_chip, guava=_hold_guava, ice=_hold_ice, torch=_hold_torch,
                    leaf_net=_hold_leaf_net, leaf_grass=_hold_leaf_grass, thermo=_hold_thermo,
                    moon_laddoo=_hold_moon_laddoo, soop=_hold_soop, paper=_hold_paper)


# ================================================================ Kyun Diary doodles (pencil, on the page; origin = page centre)
def _pen(ctx, a, w=6):
    ctx.new_path()
    setc(ctx, (0.2, 0.2, 0.25, 0.85 * a)); ctx.set_line_width(w)


def _d_plate(ctx, a):
    _pen(ctx, a)
    ctx.new_sub_path(); ctx.save(); ctx.scale(1, 0.35); ctx.arc(-120, 300 / 0.35, 120, 0, 6.29); ctx.restore(); ctx.stroke()
    for dx in (-160, -120, -80):
        ctx.new_sub_path(); ctx.arc(dx, 280, 26, 0, 6.29); ctx.stroke()
    ctx.new_sub_path(); ctx.save(); ctx.scale(1, 0.35); ctx.arc(220, 300 / 0.35, 120, 0, 6.29); ctx.restore(); ctx.stroke()
    for (dx, col) in ((170, (0.95, 0.7, 0.2)), (220, (0.4, 0.7, 0.3)), (270, (0.9, 0.3, 0.3))):
        ctx.new_sub_path(); ctx.arc(dx, 285, 26, 0, 6.29); setc(ctx, col + (0.8 * a,)); ctx.fill()
    _stext(ctx, 'only laddoo?', -120, 420, 46, (0.75, 0.2, 0.2), a, font='Kalam')
    _stext(ctx, 'rainbow?', 220, 420, 46, (0.15, 0.55, 0.25), a, font='Kalam')


def _d_magnet(ctx, a):
    _pen(ctx, a, 10)
    ctx.move_to(-170, 380); ctx.line_to(-170, 270); ctx.arc_negative(-110, 270, 60, math.pi, 0); ctx.line_to(-50, 380); ctx.stroke()
    _pen(ctx, a)
    ctx.rectangle(110, 300, 120, 80); ctx.stroke()
    _stext(ctx, 'fridge: yes', -110, 440, 44, (0.15, 0.55, 0.25), a, font='Kalam')
    _stext(ctx, 'Dabba: NO?', 170, 440, 44, (0.75, 0.2, 0.2), a, font='Kalam')


def _d_span(ctx, a):
    _pen(ctx, a)
    for i in range(4):
        ctx.move_to(-200 + i * 20, 420 - i * 60); ctx.line_to(-120 + i * 20, 400 - i * 60)
    ctx.stroke()
    _stext(ctx, '5 spans?', -120, 160, 44, (0.2, 0.3, 0.7), a, font='Kalam')
    _stext(ctx, '4 spans?', 200, 160, 44, (0.75, 0.2, 0.2), a, font='Kalam')
    _stext(ctx, 'same Gappu!', 60, 420, 50, (0.85, 0.3, 0.26), a, font='Kalam')


def _d_puddle(ctx, a):
    _pen(ctx, a)
    ctx.new_sub_path(); ctx.save(); ctx.scale(1, 0.3); ctx.arc(-120, 340 / 0.3, 130, 0, 6.29); ctx.restore(); ctx.stroke()
    ctx.new_sub_path(); ctx.save(); ctx.scale(1, 0.3); ctx.arc(220, 340 / 0.3, 40, 0, 6.29); ctx.restore(); ctx.stroke()
    _stext(ctx, 'morning', -120, 430, 44, (0.2, 0.3, 0.7), a, font='Kalam')
    _stext(ctx, 'afternoon', 220, 430, 44, (0.75, 0.2, 0.2), a, font='Kalam')
    _stext(ctx, 'where did it go?', 60, 230, 50, (0.85, 0.3, 0.26), a, font='Kalam')


def _d_bowls(ctx, a):
    _pen(ctx, a)
    for i, lab in enumerate(('warm', 'tap', 'ice')):
        cx = -200 + i * 200
        ctx.move_to(cx - 70, 300); ctx.curve_to(cx - 60, 380, cx + 60, 380, cx + 70, 300); ctx.close_path(); ctx.stroke()
        _stext(ctx, lab, cx, 420, 44, (0.2, 0.3, 0.7), a, font='Kalam')
    _stext(ctx, 'hot? cold?', 0, 230, 50, (0.85, 0.3, 0.26), a, font='Kalam')


def _d_dal(ctx, a):
    _pen(ctx, a)
    ctx.new_sub_path(); ctx.save(); ctx.scale(1, 0.35); ctx.arc(0, 330 / 0.35, 200, 0, 6.29); ctx.restore(); ctx.stroke()
    for dx in (-80, 30, 110):
        poly(ctx, [(dx - 14, 330), (dx, 314), (dx + 16, 326), (dx + 6, 342)]); setc(ctx, (0.3, 0.3, 0.3, 0.9 * a)); ctx.fill()
    _stext(ctx, 'how do we get the stones out?', 0, 440, 40, (0.85, 0.3, 0.26), a, font='Kalam')


def _d_umbrella(ctx, a):
    _pen(ctx, a)
    ctx.rectangle(-60, 260, 120, 140); ctx.stroke()
    for i in range(6):
        ctx.move_to(-160 + i * 60, 160); ctx.line_to(-170 + i * 60, 200)
    ctx.stroke()
    _stext(ctx, 'raincoat = ?', 210, 330, 46, (0.85, 0.3, 0.26), a, font='Kalam')


def _d_leaf(ctx, a):
    _pen(ctx, a)
    ctx.move_to(-150, 420); ctx.curve_to(-260, 330, -230, 200, -150, 170); ctx.curve_to(-70, 200, -40, 330, -150, 420); ctx.stroke()
    ctx.move_to(-150, 420); ctx.line_to(-150, 180); ctx.stroke()
    for i in range(-2, 3):
        ctx.move_to(170 + i * 14, 420); ctx.line_to(170 + i * 8, 170)
    ctx.stroke()
    _stext(ctx, 'herb? shrub? tree?', 20, 470, 40, (0.85, 0.3, 0.26), a, font='Kalam')


def _d_moon(ctx, a):
    for i, ph in enumerate((0.1, 0.25, 0.5, 0.75)):
        moon_draw(ctx, -240 + i * 160, 320, 55, ph)
    _stext(ctx, 'following us?', 0, 440, 50, (0.85, 0.3, 0.26), a, font='Kalam')


DOODLES = dict(plate=_d_plate, magnet=_d_magnet, span=_d_span, puddle=_d_puddle, bowls=_d_bowls, dal=_d_dal,
               umbrella=_d_umbrella, leaf=_d_leaf, moon=_d_moon)
