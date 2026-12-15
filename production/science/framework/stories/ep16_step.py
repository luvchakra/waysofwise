"""The Ways of Superstitions, Season 2, Episode 6 (episode 16): Don't Step Over Me! (stepping over a child stops their growth).

Everything new for this episode (lying-down Tara, the rice sack and spill, the doorframe height chart, the tape measure,
the dal-rice plate, the one-room flashback set, three Lab boards, the rice/zip SFX and new Hindi words) is registered
from this file at import time, so the shared wos/ framework stays untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, hindi, people, score
from wos.scisets import ctext, chalk_line, _rng, CHALK, _text, _plaster
from wos.sets import PROPS

# ------------------------------------------------------------------ new Hindi words
hindi.WORDS.update({'jaldi': 'जल्दी', 'neend': 'नींद', 'khana': 'खाना', 'dal': 'दाल', 'beta': 'बेटा'})
hindi.EDGE.update({'diwali': 'Dee-vaa-lee'})

EP = Episode(
    id='wos16', title="Don't Step Over Me!", subtitle='The Ways of Superstitions · Season 2 · Episode 6',
    nugget="Ask what could actually change the result.",
    nugget_sub="Kaalu's Rule #16. Height listens to genes, food and sleep, not to who walked past.",
    source='', tod='morning', rain=False, seed=16,
    quotes=[("Around 80% of the differences in adult height between people are explained by genes.",
             "Visscher et al., PLoS Genetics 2006; Jelenkovic et al., eLife 2016 (twin studies)"),
            ("Most growth hormone is released in pulses during deep (slow-wave) sleep.",
             "Van Cauter & Plat, Journal of Pediatrics 1996"),
            ("Bones grow longer at growth plates, which close after puberty.",
             "Endocrine Society / Hormone Health Network: growth plates")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('d1', 'dadi', "[shock]Pappu! [angry]Back! Step back over her, jaldi!"),
    ('p1', 'pappu', "[scared]Sorry, sorry, sorry!"),
    ('k1', 'kaalu', "[sarcastic]And that... was the rice."),
    ('p2', 'pappu', "[scared]If you cross over a child, they stop growing! [sure]Then you must step back to reverse it!"),
    ('t1', 'tara', "[curious]Like undo? [question]Chacha, how do we know?"),
    ('k2', 'kaalu', "[sarcastic]She's getting the measuring tape. [scared]Everybody hide."),
    ('k3', 'kaalu', "What actually decides height? [sure]Mostly genes. About eighty percent comes from the family."),
    ('k4', 'kaalu', "The rest? Good food, staying healthy... [kind]and sleep. Your body releases most of its growth hormone in deep sleep."),
    ('k5', 'kaalu', "Growth happens at the ends of the long bones, in growth plates. [surprised]After your teens, they close. [sure]Done."),
    ('t2', 'tara', "[excited]Look at the chart, Chacha! [sure]A new line every Diwali."),
    ('k6', 'kaalu', "[sarcastic]Tara's been stepped over loads of times. [sure]Still growing, right on schedule."),
    ('p3', 'pappu', "[surprised]Arre... she's taller than me sitting down!"),
    ('d2', 'dadi', "[kind]When I was small, we all slept on the floor. One room, many children."),
    ('d3', 'dadi', "[sad]Grown-ups walked over us carrying hot food, water, lamps. [scared]One slip and..."),
    ('k7', 'kaalu', "So 'don't step over children' kept little ones safe from accidents."),
    ('k8', 'kaalu', "[kind]And respect too. Stepping over someone feels rude. [sure]The growth part was just the scary label."),
    ('p4', 'pappu', "[joy]Khana, neend, done! [excited]Grow, beta, grow!"),
    ('k9', 'kaalu', "One month later."),
    ('t3', 'tara', "[joy]One whole centimetre!"),
    ('k10', 'kaalu', "[sure]My turn. [disappointed]Hmm. [sarcastic]Genes."),
    ('k11', 'kaalu', "Kaalu's Rule number sixteen. Ask what could actually change the result."),
    ('k12', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

GOLD = (0.98, 0.86, 0.45)
GREEN = (0.6, 0.95, 0.6)
BLUE = (0.6, 0.85, 0.95)
RED = (1, 0.6, 0.5)
PINK = (1, 0.75, 0.85)
LILAC = (0.85, 0.75, 1.0)


def sa(k, a, b=None):
    return smooth(k * 6 - a) if b is None else smooth(k * b - a)


# ------------------------------------------------------------------ SFX: rice pouring, tape-measure zip
_sfx0 = score.Mix.sfx_at


def _sfx(self, t, name):
    SR = score.SR
    if name == 'rice':        # a sack hits the floor and grains skitter
        m = int(0.45 * SR); tm = np.arange(m) / SR
        self.add(self.sfx, t, np.sin(2 * np.pi * (70 + 30 * np.exp(-tm * 20)) * tm) * np.exp(-tm * 9), 0.28)
        m = int(1.6 * SR); tm = np.arange(m) / SR
        n = self.rng.standard_normal(m)
        grains = (self.rng.random(m) < 0.004) * n * 4
        s = (score.lp(n, 7000) - score.lp(n, 2500)) * 0.25 + grains
        self.add(self.sfx, t + 0.05, s * np.exp(-tm * 2.2), 0.06)
    elif name == 'zip':       # tape measure pulled out
        m = int(0.6 * SR); tm = np.arange(m) / SR
        n = self.rng.standard_normal(m)
        click = (np.sin(2 * np.pi * 38 * tm) > 0.6) * 1.0
        s = (score.lp(n, 6000) - score.lp(n, 1500)) * (0.4 + 0.6 * click)
        self.add(self.sfx, t, s * np.sin(np.pi * tm / 0.6), 0.07)
    elif name == 'pencil':
        m = int(0.7 * SR); tm = np.arange(m) / SR
        n = self.rng.standard_normal(m)
        self.add(self.sfx, t, (score.lp(n, 5000) - score.lp(n, 1200)) * np.sin(np.pi * tm / 0.7) ** 2, 0.06)
    else:
        _sfx0(self, t, name)


score.Mix.sfx_at = _sfx


# ------------------------------------------------------------------ actors on a path (walk there and back)
class Path(Actor):
    """An Actor whose spot is path(tl, d) -> (x, y)."""

    def __init__(self, char, path, pose='stand', **kw):
        super().__init__(char, pose, at=(0, 0), **kw)
        self.path = path

    def draw(self, ctx, tl, tg, d, ep):
        self.at = self.path(tl, d)
        super().draw(ctx, tl, tg, d, ep)


def keys(*pts):
    """Piecewise-smooth path through (t, x, y) keys."""
    def f(tl, d):
        if tl <= pts[0][0]:
            return pts[0][1:]
        for (t0, x0, y0), (t1, x1, y1) in zip(pts, pts[1:]):
            if tl <= t1:
                k = (tl - t0) / max(t1 - t0, 1e-6)
                return lerp(x0, x1, k), lerp(y0, y1, k)
        return pts[-1][1:]
    return f


def moving(*spans):
    return lambda tl, d: 1.0 if any(a <= tl <= b for a, b in spans) else 0.0


# ------------------------------------------------------------------ props
def sack(ctx, x, y, s, lw):
    """A jute rice sack, centred at x, y."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-95, -110); ctx.curve_to(-120, -20, -125, 60, -100, 110); ctx.line_to(100, 110)
    ctx.curve_to(125, 60, 120, -20, 95, -110); ctx.curve_to(40, -95, -40, -95, -95, -110); ctx.close_path()
    ctx.set_source(lin_grad(-110, 0, 110, 0, [(0, '#b89660'), (0.5, '#d8bb84'), (1, '#9c7a48')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    for k in range(5):   # weave
        ctx.move_to(-100, -60 + k * 38); ctx.line_to(100, -60 + k * 38)
    setc(ctx, (0.45, 0.32, 0.15, 0.25)); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-95, -110); ctx.curve_to(-60, -150, 60, -150, 95, -110)
    setc(ctx, '#7a5a30'); ctx.set_line_width(7); ctx.stroke()
    _text(ctx, 'RICE', 0, 25, 46, '#7a2a1a')
    _text(ctx, '25 kg', 0, 75, 28, '#7a2a1a')
    ctx.restore()


def sack_prop(ctx, hands, s, lw, t):
    sack(ctx, (hands[0][0] + hands[1][0]) / 2, (hands[0][1] + hands[1][1]) / 2 - 40 * s, s * 0.85, lw)


def rice_spill(cx, cy, t0):
    """Grains bursting out from where the sack lands, then lying on the floor."""
    r = _rng(77)
    grains = [(r.uniform(-1, 1), r.uniform(0.15, 1), r.uniform(0, 6.28)) for _ in range(160)]

    def fx(ctx, tl, tg, d):
        if tl < t0:
            return
        k = smooth((tl - t0) / 0.6)
        for gx, gr, ga in grains:
            x = cx + gx * 360 * gr * k
            y = cy + (abs(gx) * 40 + gr * 60) * k * (1 if ga > 3.14 else -0.6)
            ellipse(ctx, x, y, 7, 3.5)
            setc(ctx, (0.98, 0.97, 0.92)); ctx.fill()
    return fx


def tara_lying(ctx, x, y, sc, t=0.0, eye=1.0, expr='happy'):
    """Tara on her tummy-side, reading, drawn rotated: feet at x, y; head to the left."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(-math.pi / 2 + 0.04); ctx.translate(-x, -y)
    people.person(ctx, PEOPLE['tara'], x, y, sc * 1.26, t, eye_open=eye, expr=expr, arms='book', book=True,
                  look=(0.3, -0.8))
    ctx.restore()


PROPS['tara_lying'] = tara_lying


def plate(ctx, x, y, s):
    """Dal-rice on a steel thali."""
    ellipse(ctx, x, y, 110 * s, 34 * s)
    ctx.set_source(lin_grad(x - 110 * s, 0, x + 110 * s, 0, [(0, '#9aa3ab'), (0.5, '#e8eef2'), (1, '#8a939b')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
    ellipse(ctx, x - 30 * s, y - 14 * s, 55 * s, 26 * s); fill_stroke(ctx, '#fbf8ee', 3 * s, LINE)   # rice mound
    ellipse(ctx, x + 50 * s, y - 6 * s, 36 * s, 14 * s); fill_stroke(ctx, '#e7b030', 3 * s, LINE)    # dal katori
    for k in range(3):   # steam
        ph = (t_now[0] * 0.8 + k / 3) % 1
        ctx.move_to(x - 40 * s + k * 35 * s, y - 40 * s - ph * 80 * s)
        ctx.curve_to(x - 25 * s + k * 35 * s, y - 60 * s - ph * 80 * s, x - 55 * s + k * 35 * s, y - 80 * s - ph * 80 * s,
                     x - 40 * s + k * 35 * s, y - 100 * s - ph * 80 * s)
        setc(ctx, (1, 1, 1, 0.5 * math.sin(ph * math.pi))); ctx.set_line_width(5 * s); ctx.stroke()


t_now = [0.0]


def plate_prop(ctx, hands, s, lw, t):
    t_now[0] = t
    plate(ctx, hands[1][0] - 20 * s, hands[1][1] - 10 * s, s * 0.9)


def tape_prop(ctx, hands, s, lw, t):
    """A yellow tape measure stretched between Tara's hands."""
    (x0, y0), (x1, y1) = hands
    ctx.move_to(x0, y0); ctx.line_to(x1, y1)
    setc(ctx, LINE); ctx.set_line_width(22 * s); ctx.stroke()
    ctx.move_to(x0, y0); ctx.line_to(x1, y1)
    setc(ctx, '#f6cf2e'); ctx.set_line_width(15 * s); ctx.stroke()
    L = math.hypot(x1 - x0, y1 - y0)
    for k in range(1, int(L / (12 * s))):
        f = k * 12 * s / L
        px, py = lerp(x0, x1, f), lerp(y0, y1, f)
        ctx.move_to(px, py - 7 * s); ctx.line_to(px, py - (2 if k % 5 else -2) * s)
    setc(ctx, LINE); ctx.set_line_width(2 * s); ctx.stroke()
    ctx.rectangle(x0 - 34 * s, y0 - 30 * s, 60 * s, 60 * s)   # the case in her right hand
    fill_stroke(ctx, '#d6312f', 4 * s, LINE)
    ellipse(ctx, x0 - 4 * s, y0, 14 * s, 14 * s); fill_stroke(ctx, '#f6cf2e', 3 * s, LINE)


# ------------------------------------------------------------------ the doorframe height chart
CH_X, CH_FLOOR, PX_CM = 600, 1880, 5.07   # wall strip left of the door; Tara (139 cm) drawn at scale 0.80 is ~705 px
MARKS = [(2016, 50), (2017, 74), (2018, 86), (2019, 95), (2020, 102), (2021, 109), (2022, 115), (2023, 121),
         (2024, 127), (2025, 133), (2026, 139)]


def height_chart(ctx, x, y, sc, t=0.0, new=0.0, kaalu=0.0, year_k=1.0):
    """Painted doorframe edge with pencil lines and years. new: next month's mark (+1 cm); kaalu: Kaalu's mark."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.rectangle(-46, -1000, 92, 1000)
    ctx.set_source(lin_grad(-46, 0, 46, 0, [(0, '#2a5e88'), (0.45, '#4a8fc4'), (1, '#2a5e88')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(-36, -980, 72, 980); setc(ctx, (1, 1, 1, 0.12)); ctx.fill()
    n = int(len(MARKS) * year_k + 0.999)
    for i, (yr, cm) in enumerate(MARKS[:n]):
        yy = -cm * PX_CM
        ctx.move_to(-40, yy); ctx.line_to(40, yy)
        setc(ctx, (0.12, 0.1, 0.1, 0.9)); ctx.set_line_width(4); ctx.stroke()
        _text(ctx, str(yr), -58, yy + 9, 26, '#2a2420', anchor='r', font='Kalam')
    if new > 0:
        yy = -(MARKS[-1][1] + 1) * PX_CM
        ctx.move_to(-40, yy); ctx.line_to(-40 + 80 * min(1, new * 1.5), yy)
        setc(ctx, '#d6312f'); ctx.set_line_width(5); ctx.stroke()
        _text(ctx, 'Jan +1 cm!', 58, yy + 8, 30, '#d6312f', anchor='l', font='Kalam', alpha=smooth(new * 2 - 0.6))
    if kaalu > 0:
        yy = -KAALU_CM * PX_CM
        ctx.move_to(-40, yy); ctx.line_to(-40 + 80 * min(1, kaalu * 1.5), yy)
        setc(ctx, '#1d1612'); ctx.set_line_width(5); ctx.stroke()
        _text(ctx, 'KAALU', 58, yy + 8, 30, '#1d1612', anchor='l', font='Kalam', alpha=smooth(kaalu * 2 - 0.6))
        # a little paw print
        for (dx, dy, r) in ((0, 0, 9), (-11, -12, 4), (0, -16, 4), (11, -12, 4)):
            ellipse(ctx, 175 + dx, yy + 6 + dy, r, r); setc(ctx, (0.1, 0.08, 0.08, smooth(kaalu * 2 - 0.6))); ctx.fill()
    ctx.restore()


KAALU_CM = 52
PROPS['hchart'] = height_chart


# ------------------------------------------------------------------ Lab boards
def _kid(ctx, cx, foot, h, a, col=CHALK, w=6):
    """Chalk child silhouette of height h standing at (cx, foot)."""
    hr = h * 0.12
    ctx.arc(cx, foot - h + hr, hr, 0, 2 * math.pi)
    setc(ctx, col + (0.9 * a,)); ctx.set_line_width(w); ctx.stroke()
    neck = foot - h + 2 * hr
    chalk_line(ctx, [(cx, neck), (cx, foot - h * 0.42)], a, w, col)
    chalk_line(ctx, [(cx - h * 0.17, neck + h * 0.25), (cx, neck + h * 0.06), (cx + h * 0.17, neck + h * 0.25)], a, w, col)
    chalk_line(ctx, [(cx - h * 0.1, foot), (cx, foot - h * 0.42), (cx + h * 0.1, foot)], a, w, col)


def _dna(ctx, cx, cy, h, a, t):
    for side in (0, 1):
        pts = [(cx + math.sin(j * 0.5 + t * 1.5 + side * math.pi) * 38, cy - h / 2 + j * h / 16) for j in range(17)]
        chalk_line(ctx, pts, a, 6, BLUE if side else PINK)
    for j in range(1, 16, 2):
        y = cy - h / 2 + j * h / 16
        x0 = cx + math.sin(j * 0.5 + t * 1.5) * 38
        x1 = cx + math.sin(j * 0.5 + t * 1.5 + math.pi) * 38
        chalk_line(ctx, [(x0, y), (x1, y)], a, 3)


def board_height(ctx, t, k):
    """What decides height: genes (~80%) big, then food, health, sleep."""
    ctext(ctx, 'WHAT DECIDES HEIGHT?', 540, 410, 60, sa(k, 0))
    a = sa(k, 0.3)
    grow = 0.85 + 0.15 * math.sin(t * 1.2)
    _kid(ctx, 300, 1180, 520 * grow, a, GOLD, 7)
    chalk_line(ctx, [(170, 1180), (430, 1180)], a, 5)
    # DNA, big
    b = sa(k, 0.9)
    _dna(ctx, 680, 760, 330, b, t)
    ctext(ctx, 'GENES ~80%', 690, 1000, 64, b, col=BLUE)
    ctext(ctx, '(from the family)', 690, 1050, 40, b, col=BLUE)
    # three small icons: food, health, sleep
    c1, c2, c3 = sa(k, 2.0), sa(k, 2.6), sa(k, 3.2)
    ellipse(ctx, 230, 1330, 80, 26); setc(ctx, CHALK + (0.9 * c1,)); ctx.set_line_width(5); ctx.stroke()
    ellipse(ctx, 210, 1318, 34, 14); setc(ctx, (1, 1, 1, 0.6 * c1)); ctx.fill()
    ellipse(ctx, 260, 1320, 24, 10); setc(ctx, GOLD + (0.8 * c1,)); ctx.fill()
    ctext(ctx, 'food', 230, 1420, 44, c1, col=GOLD)
    # health: a red cross + stethoscope loop
    chalk_line(ctx, [(540, 1280), (540, 1370)], c2, 12, RED)
    chalk_line(ctx, [(495, 1325), (585, 1325)], c2, 12, RED)
    ctext(ctx, 'health', 540, 1420, 44, c2, col=RED)
    # sleep: moon + Zzz
    ctx.arc(840, 1320, 46, 0.6, 2 * math.pi - 0.6)
    ctx.arc_negative(870, 1305, 36, 2 * math.pi - 0.9, 0.9)
    setc(ctx, LILAC + (0.9 * c3,)); ctx.set_line_width(6); ctx.stroke()
    for j in range(3):
        bob = math.sin(t * 2 + j) * 6
        ctext(ctx, 'z', 910 + j * 28, 1280 - j * 34 + bob, 36 + j * 8, c3, col=LILAC)
    ctext(ctx, 'sleep', 850, 1420, 44, c3, col=LILAC)
    ctext(ctx, '+', 385, 1335, 60, c1); ctext(ctx, '+', 690, 1335, 60, c2)
    d = sa(k, 4.2)
    ctext(ctx, 'growth hormone: mostly', 540, 1540, 48, d, col=LILAC)
    ctext(ctx, 'in DEEP SLEEP', 540, 1600, 58, d, col=LILAC)


def _bone(ctx, cx, top, bot, a, plate_open, col=CHALK):
    """A long leg bone (femur end down to knee): plate_open=1 shows the gap of a growth plate."""
    w = 46
    chalk_line(ctx, [(cx - w, top), (cx - w, bot - 90), (cx - w - 34, bot - 40), (cx - w - 20, bot), (cx + w + 20, bot),
                     (cx + w + 34, bot - 40), (cx + w, bot - 90), (cx + w, top)], a, 6, col)
    py = bot - 70
    if plate_open > 0:
        ctx.rectangle(cx - w - 22, py - 9, 2 * w + 44, 18)
        setc(ctx, (0.6, 0.95, 0.6, 0.55 * a * plate_open)); ctx.fill()
        chalk_line(ctx, [(cx - w - 22, py - 9), (cx + w + 22, py - 9)], a * plate_open, 4, GREEN)
        chalk_line(ctx, [(cx - w - 22, py + 9), (cx + w + 22, py + 9)], a * plate_open, 4, GREEN)
    else:
        chalk_line(ctx, [(cx - w - 22, py), (cx + w + 22, py)], a * 0.5, 3, (0.8, 0.8, 0.8))


def board_plates(ctx, t, k):
    """Growth plates at the ends of long bones: open in a child, closed in an adult."""
    ctext(ctx, 'GROWTH PLATES', 540, 410, 64, sa(k, 0))
    a = sa(k, 0.5)
    stretch = 30 * (0.5 + 0.5 * math.sin(t * 1.6)) * sa(k, 1.5)
    _bone(ctx, 300, 560 - stretch, 1150, a, 1.0)
    for dy in (-1, 1):   # arrows: the bone lengthens here
        chalk_line(ctx, [(420, 1080), (420, 1080 + dy * 60)], sa(k, 1.5), 5, GREEN)
    ctext(ctx, 'CHILD', 300, 1250, 54, a, col=GOLD)
    ctext(ctx, 'open: still growing', 300, 1310, 40, sa(k, 1.5), col=GREEN)
    b = sa(k, 2.6)
    _bone(ctx, 780, 560, 1150, b, 0.0)
    ctext(ctx, 'ADULT', 780, 1250, 54, b, col=GOLD)
    ctext(ctx, 'closed after the teens', 780, 1310, 40, b, col=(0.85, 0.85, 0.8))
    c = sa(k, 3.8)
    ctext(ctx, 'stepping over: no switch here', 540, 1480, 50, c, col=RED)
    chalk_line(ctx, [(240, 1500), (840, 1500)], sa(k, 4.4), 4, RED)
    ctext(ctx, 'Height: genes (~80%) + food + sleep', 540, 1600, 50, sa(k, 4.6), col=GREEN)


def board_reasons(ctx, t, k):
    """Why the rule existed: safety and respect. The growth part was the scary label."""
    ctext(ctx, 'THE REAL REASONS', 540, 410, 64, sa(k, 0))
    a = sa(k, 0.5)
    # a pot with steam above a sleeping child
    _pot = [(250, 640), (230, 720), (270, 760), (390, 760), (430, 720), (410, 640)]
    chalk_line(ctx, _pot + [(250, 640)], a, 6, GOLD)
    for j in range(3):
        ph = (t * 0.7 + j / 3) % 1
        chalk_line(ctx, [(290 + j * 40, 620 - ph * 60), (300 + j * 40, 590 - ph * 60), (285 + j * 40, 560 - ph * 60)],
                   a * math.sin(ph * math.pi), 4)
    chalk_line(ctx, [(180, 900), (480, 900)], a, 5)
    ellipse(ctx, 220, 870, 26, 26); setc(ctx, CHALK + (0.9 * a,)); ctx.set_line_width(5); ctx.stroke()
    chalk_line(ctx, [(250, 880), (460, 880)], a, 5, PINK)
    ctext(ctx, 'SAFETY', 330, 1000, 60, a, col=GREEN)
    ctext(ctx, 'hot food, lamps, water', 330, 1060, 40, a, col=GREEN)
    b = sa(k, 1.8)
    # two stick people: one bowing
    _kid(ctx, 700, 900, 260, b, CHALK, 5)
    ctext(ctx, '"Excuse me"', 820, 640, 42, b, col=GOLD)
    ctext(ctx, 'RESPECT', 760, 1000, 60, b, col=GREEN)
    ctext(ctx, "don't step over people", 760, 1060, 40, b, col=GREEN)
    c = sa(k, 3.4)
    ctext(ctx, '"you\'ll stop growing!"', 540, 1300, 56, c, col=RED)
    chalk_line(ctx, [(220, 1290), (860, 1290)], sa(k, 4.0), 6, RED)
    ctext(ctx, '= just the scary label', 540, 1400, 52, sa(k, 4.0), col=RED)
    ctext(ctx, 'Real reason: safety, and respect', 540, 1560, 54, sa(k, 4.8), col=GREEN)


scisets.BOARDS.update(height=board_height, plates=board_plates, reasons=board_reasons)


# ------------------------------------------------------------------ flashback set: one room at night, lamp light
def oneroom(ctx, t, tint=None, **kw):
    _plaster(ctx, -300, -400, W + 300, 1350, '#6b5640', seed=11, blot=0.08)
    # a little window with the moon
    ctx.rectangle(700, 450, 220, 260); setc(ctx, '#141a33'); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(6); ctx.stroke()
    ellipse(ctx, 800, 540, 34, 34); setc(ctx, (1, 0.97, 0.85, 0.9)); ctx.fill()
    for j in range(4):
        ctx.move_to(722 + j * 55, 450); ctx.line_to(722 + j * 55, 710)
    setc(ctx, '#2a2420'); ctx.set_line_width(6); ctx.stroke()
    # wall shelf with brass pots
    ctx.rectangle(100, 700, 380, 18); fill_stroke(ctx, '#5a3e26', 4, LINE)
    for j, c in enumerate(('#c9963a', '#b98432', '#d8a84a')):
        ellipse(ctx, 160 + j * 120, 660, 40, 40); fill_stroke(ctx, c, 4, LINE)
    # floor
    ctx.rectangle(-300, 1350, W + 600, H)
    ctx.set_source(lin_grad(0, 1350, 0, H, [(0, '#5a4030'), (1, '#6e4e38')])); ctx.fill()
    # mats with sleeping children (blanket humps + heads)
    for i, (mx, my, col) in enumerate(((300, 1560, '#b0383a'), (720, 1600, '#2f6f9a'), (360, 1860, '#7a8f2a'),
                                         (780, 1900, '#a0602a'))):
        ctx.rectangle(mx - 220, my - 40, 440, 90)
        fill_stroke(ctx, '#c9a96a', 4, LINE)
        for j in range(10):
            ctx.move_to(mx - 210 + j * 44, my - 38); ctx.line_to(mx - 210 + j * 44, my + 48)
        setc(ctx, (0.4, 0.3, 0.15, 0.3)); ctx.set_line_width(3); ctx.stroke()
        br = 1 + 0.03 * math.sin(t * 1.5 + i * 1.7)
        ctx.save(); ctx.translate(mx + 20, my - 10); ctx.scale(1, br)
        ctx.move_to(-130, 30); ctx.curve_to(-120, -60, 120, -70, 150, 30); ctx.close_path()
        ctx.restore()
        fill_stroke(ctx, col, 4, LINE)
        ellipse(ctx, mx - 150, my - 12, 38, 34); fill_stroke(ctx, '#b97a4c', 4, LINE)
        ctx.arc(mx - 150, my - 22, 38, math.pi, 2 * math.pi); setc(ctx, '#1d1612'); ctx.fill()
        for z in range(2):   # zzz
            ph = (t * 0.5 + i * 0.3 + z * 0.5) % 1
            _text(ctx, 'z', mx - 120 + ph * 40, my - 70 - ph * 90, 28 + 10 * z, '#e8e0ff', font='Kalam',
                  alpha=math.sin(ph * math.pi) * 0.8)
    # warm diya glow
    ctx.set_source(rad_grad(540, 1250, 20, 900, [(0, (1, 0.75, 0.35, 0.35)), (1, (1, 0.75, 0.35, 0))])); ctx.paint()


def grownup_legs(x, y, sc, t0, t1, x0, x1):
    """Fx: a grown-up's legs and a steaming pot of dal stepping over the sleeping kids, lamp light swinging."""
    def fx(ctx, tl, tg, d):
        k = min(max((tl - t0) / (t1 - t0), 0), 1)
        cx = lerp(x0, x1, k)
        ph = tl * 5
        ctx.save(); ctx.translate(cx, y); ctx.scale(sc, sc)
        for side, off in ((-1, 0), (1, math.pi)):
            sw = math.sin(ph + off) * 0.2
            lift = max(0, math.sin(ph + off)) * 50
            ctx.save(); ctx.translate(side * 34, -820); ctx.rotate(sw)
            ctx.rectangle(-36, 0, 72, 770 - lift); fill_stroke(ctx, '#3a2c24', 5, LINE)   # backlit pyjama legs
            ellipse(ctx, 22, 770 - lift, 50, 20); fill_stroke(ctx, '#21170f', 4, LINE)     # foot
            ctx.restore()
        # arms carrying the pot at the top of the frame
        ctx.rectangle(-80, -900, 160, 110); fill_stroke(ctx, '#4a3a30', 5, LINE)     # hips of the kurta
        ctx.rectangle(-170, -980, 340, 40); fill_stroke(ctx, '#3a2c24', 5, LINE)
        ellipse(ctx, 0, -1010, 150, 70); fill_stroke(ctx, '#b8862e', 5, LINE)
        ellipse(ctx, 0, -1060, 150, 26); fill_stroke(ctx, '#8a5a14', 4, LINE)
        for j in range(4):
            q = (tl * 0.9 + j / 4) % 1
            ctx.move_to(-60 + j * 40, -1080 - q * 160)
            ctx.curve_to(-40 + j * 40, -1120 - q * 160, -80 + j * 40, -1160 - q * 160, -60 + j * 40, -1200 - q * 160)
            setc(ctx, (1, 1, 1, 0.55 * math.sin(q * math.pi))); ctx.set_line_width(8); ctx.stroke()
        ctx.restore()
        # one wobbling drop of hot dal
        if 0.45 < k < 0.75:
            q = (k - 0.45) / 0.3
            ellipse(ctx, cx + 60, y - 1010 * sc + q * 600, 10, 14)
            setc(ctx, (0.95, 0.7, 0.2, 1 - q)); ctx.fill()
    return fx


scisets.SETS['oneroom'] = (oneroom, None)


def both(*fns):
    def fx(ctx, tl, tg, d):
        for f in fns:
            if f:
                f(ctx, tl, tg, d)
    return fx


FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
SACK = lambda tl, d: sack_prop

# ---- title: the courtyard, Tara reading on the floor
EP.shot('title', dur=6.4, set='courtyard', cam=move((540, 1250, 1.0), (540, 1320, 1.08)), music='intro',
        sfx=[(0.3, 'birds')],
        props_front=[('tara_lying', 820, 1830, 0.8)],
        actors=[Actor('kaalu', 'sit', at=(930, 1560), scale=0.7, eye=0.6, smile=0.3, look=(-0.4, 0.3))])

# ---- cold open: Pappu walks over Tara with the rice sack; Dadi makes him step back; the rice goes everywhere
# timeline: walk in 0-2.2 (hop over her at ~1.3), freeze, Dadi yells from 2.6, Pappu steps back over, drops the sack
STEP_PRE = 2.6
P_PATH = keys((0.0, 1180, 1760), (2.2, 430, 1760), (99, 430, 1760))
EP.shot('step', lines=['d1'], pre=STEP_PRE, post=0.4, set='courtyard', music='playful',
        cam=fixed(560, 1300, 1.0), sfx=[(0.2, 'footsteps'), (1.2, 'boing')],
        props_front=[('tara_lying', 820, 1850, 0.8)],
        actors=[Actor('dadi', 'stand', at=(120, 1720), scale=0.9, look=(0.8, 0.0), turn=0.3,
                      arms=lambda tl, d: 'down' if tl < 2.4 else 'point_r',
                      expr=lambda tl, d: 'neutral' if tl < 2.2 else ('shock' if tl < 3.6 else 'angry'),
                      jump=lambda tl, d: 0.25 if 2.3 < tl < 2.6 else 0),
                Path('pappu', P_PATH, scale=0.95, walk=moving((0, 2.2)), arms='grip', prop=SACK, turn=-0.3,
                     look=lambda tl, d: (-0.8, 0) if tl < 2.4 else (-0.9, 0.1),
                     expr=lambda tl, d: 'happy' if tl < 2.4 else 'shock',
                     jump=lambda tl, d: 0.55 * math.sin(min(max((tl - 0.9) / 0.8, 0), 1) * math.pi))])

# the step back (its own shot so the timing follows the "sorry" line), then the drop
EP.shot('back', lines=['p1', 'k1'], pre=0.3, post=0.6, set='courtyard', music='playful',
        cam=move((560, 1300, 1.0), (620, 1420, 1.15)),
        sfx=[(0.0, 'reverse'), (0.6, 'boing'), (1.7, 'rice')],
        props_front=[('tara_lying', 820, 1850, 0.8)],
        fx=both(rice_spill(1000, 1800, 1.75),
                lambda ctx, tl, tg, d: sack(ctx, 1010, 1760, 0.8, 4) if tl > 1.7 else None),
        actors=[Actor('dadi', 'stand', at=(120, 1720), scale=0.9, look=(0.8, 0.0), turn=0.3, arms='hips', expr='proud'),
                Path('pappu', keys((0.0, 430, 1760), (1.5, 1000, 1760), (99, 1000, 1760)), scale=0.95,
                     walk=moving((0, 1.5)), arms=lambda tl, d: 'grip' if tl < 1.7 else 'up',
                     prop=lambda tl, d: sack_prop if tl < 1.7 else None, turn=0.3,
                     look=(-0.6, 0.2), expr=lambda tl, d: 'worried' if tl < 1.7 else 'shock', sweat=1.0,
                     jump=lambda tl, d: 0.55 * math.sin(min(max((tl - 0.3) / 0.8, 0), 1) * math.pi))])

# ---- the belief: rice everywhere, Pappu sweating, Tara asks; Kaalu warns about the tape
EP.shot('belief', lines=['p2', 't1'], pre=0.4, post=0.4, set='courtyard', music='tension', card='Ctrl+Z for height?',
        cam=move((540, 1330, 1.05), (540, 1350, 1.12)),
        fx=rice_spill(820, 1880, -1),
        actors=[Actor('pappu', 'stand', at=(330, 1760), scale=0.95, arms=lambda tl, d: 'up' if tl < 3.0 else 'shrug',
                      expr='worried', sweat=1.0, look=(0.7, 0.1), turn=0.3),
                Actor('tara', 'stand', at=(780, 1900), scale=1.0, arms='book_point', book=True,
                      expr=lambda tl, d: 'curious', look=(-0.8, -0.3), turn=-0.3, tilt=0.06),
                Actor('kaalu', 'sit', at=(980, 1560), scale=0.65, eye=0.7, smile=0.3, look=(-0.6, 0.2))])
EP.shot('tape', lines=['k2'], pre=0.3, post=0.8, set='courtyard', music='playful',
        cam=move((700, 1400, 1.2), (720, 1420, 1.35)), sfx=[(0.5, 'zip')],
        fx=rice_spill(820, 1880, -1),
        actors=[Actor('tara', 'stand', at=(700, 1900), scale=1.0,
                      arms=lambda tl, d: 'book' if tl < 0.5 else ((1.0 + 0.3 * smooth((tl - 0.5) / 0.6), -0.5),
                                                                   (1.0 + 0.3 * smooth((tl - 0.5) / 0.6), -0.5)),
                      prop=lambda tl, d: tape_prop if tl > 0.5 else None, book=lambda tl, d: tl < 0.5,
                      expr='smug', look=(0, -0.2)),
                Path('kaalu', keys((0.0, 1000, 1640), (0.6, 1000, 1640), (1.4, 1250, 1640)), pose='walk', scale=0.6,
                     eye=1.2, look=(0.6, 0))])

# ---- Kaalu's Lab
EP.shot('lab_height', lines=['k3', 'k4'], pre=1.0, post=1.2, board='height', k=FILL, flash=0.35, music='playful',
        card='Height: genes (~80%) + food + sleep',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_plates', lines=['k5'], pre=0.4, post=1.4, board='plates', k=FILL, sfx=[(0.5, 'chalk'), (2.0, 'ting')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- the height chart on the doorframe
EP.shot('chart', lines=['t2', 'k6', 'p3'], pre=0.5, post=0.8, set='courtyard', music='reveal',
        cam=move((560, 1250, 1.0), (560, 1280, 1.08)), sfx=[(0.3, 'pop')],
        props_back=[('hchart', CH_X, CH_FLOOR, 1.0, {'year_k': lambda tl, d: smooth(tl / 2.5)})],
        fx=rice_spill(400, 1930, -1),
        actors=[Actor('tara', 'stand', at=(CH_X + 130, CH_FLOOR), scale=0.80, arms='point_l', expr='proud',
                      look=(-0.6, -0.3), turn=-0.3),
                Actor('pappu', 'stand', at=(150, 1900), scale=0.95, front=True, arms=lambda tl, d: 'chin' if tl < 7 else 'up',
                      expr=lambda tl, d: 'curious' if tl < 7 else 'shock', look=(0.7, -0.2), turn=0.3),
                Actor('kaalu', 'sit', at=(960, 1900), scale=0.75, eye=0.6, smile=0.4, look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi remembers
EP.shot('dadi', lines=['d2'], pre=0.6, post=0.4, set='courtyard', music='calm', fade=True,
        cam=move((440, 1250, 1.1), (420, 1230, 1.25)),
        props_front=[('charpai', 400, 1500, 1.0)],
        actors=[Actor('dadi', 'sit', at=(400, 1816), scale=1.0, arms='grip', expr='kind', look=(0.5, -0.1), turn=0.25),
                Actor('tara', 'stand', at=(800, 1880), scale=0.95, arms='book', book=True, expr='curious', look=(-0.8, -0.3), turn=-0.3)])
EP.shot('memory', lines=['d3'], pre=0.5, post=0.8, set='oneroom', music='calm', fade=True, card='Long ago...',
        cam=move((540, 1300, 1.0), (540, 1340, 1.06)),
        fx=grownup_legs(0, 1960, 0.8, 0.3, 8.0, -250, 1300))
EP.shot('lab_reasons', lines=['k7', 'k8'], pre=0.5, post=1.2, board='reasons', k=FILL, flash=0.3, music='playful',
        card='Real reason: safety, and respect',
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- punchline: dal-rice, early bed, next month's mark
EP.shot('dinner', lines=['p4'], pre=0.4, post=0.6, set='courtyard', tod='dusk', music='finale',
        cam=move((540, 1300, 1.05), (540, 1330, 1.12)), sfx=[(0.3, 'pop')],
        actors=[Actor('pappu', 'stand', at=(380, 1820), scale=1.0, arms='give', prop=lambda tl, d: plate_prop,
                      expr='joy', look=(0.6, 0.1), turn=0.3, jump=lambda tl, d: 0.2 * abs(math.sin(tl * 4)) if tl > 1.5 else 0),
                Actor('tara', 'stand', at=(800, 1880), scale=0.95, arms='book', book=True, expr='happy', look=(-0.7, -0.3), turn=-0.3)])
EP.shot('month', lines=['k9', 't3'], pre=0.4, post=0.6, set='courtyard', card='One month later...', fade=True,
        music='reveal', cam=move((560, 1200, 1.05), (560, 1150, 1.25)), sfx=[(1.4, 'pencil'), (3.0, 'ting')],
        props_back=[('hchart', CH_X, CH_FLOOR, 1.0, {'new': lambda tl, d: smooth((tl - 1.4) / 1.0)})],
        actors=[Actor('tara', 'stand', at=(CH_X + 130, CH_FLOOR), scale=0.81, arms=lambda tl, d: 'down' if tl < 2.5 else 'cheer',
                      expr=lambda tl, d: 'happy' if tl < 2.5 else 'joy', look=(-0.4, -0.4), turn=-0.3,
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 4)) if tl > 2.6 else 0),
                Actor('pappu', 'stand', at=(150, 1900), scale=0.95, front=True, arms=lambda tl, d: 'down' if tl < 2.5 else 'cheer',
                      expr='joy', look=(0.7, -0.2), turn=0.3)])
EP.shot('kaalu_mark', lines=['k10'], pre=0.4, post=1.0, set='courtyard', music='playful',
        cam=move((560, 1600, 1.4), (580, 1640, 1.6)), sfx=[(1.0, 'pencil'), (2.6, 'boing')],
        props_back=[('hchart', CH_X, CH_FLOOR, 1.0, {'new': 1.0, 'kaalu': lambda tl, d: smooth((tl - 1.0) / 1.0)})],
        actors=[Actor('kaalu', 'sit', at=(CH_X - 150, CH_FLOOR), scale=0.85, eye=lambda tl, d: 1.0 if tl < 2.4 else 0.6,
                      smile=lambda tl, d: 0.4 if tl < 2.4 else -0.2, look=(0.6, -0.5))])

# ---- Kaalu's Rule
EP.shot('end', lines=['k11', 'k12'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
