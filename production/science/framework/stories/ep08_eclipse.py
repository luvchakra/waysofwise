"""The Ways of Superstitions, Season 1, Episode 8: The Great Eclipse Lockdown (eating during a solar eclipse)."""
import math
from wos.engine import *
from wos import hindi

# new Hindi words this episode (kept here so the shared framework stays untouched while episodes render in parallel)
hindi.WORDS.update({'rahu': 'राहु', 'ketu': 'केतु', 'aryabhata': 'आर्यभट', 'achaar': 'अचार', 'dahi': 'दही',
                    'tulsi': 'तुलसी', 'chhalni': 'छलनी', 'khana': 'खाना', 'bandh': 'बंद', 'karo': 'करो'})

EP = Episode(
    id='wos08', title='The Great Eclipse Lockdown', subtitle='The Ways of Superstitions · Episode 8',
    nugget="Special glasses on your eyes. Pickles are fine!",
    nugget_sub="Kaalu's Rule #8. Protect your eyes. Your lunch is fine.",
    source='', tod='morning', rain=False, seed=18,
    quotes=[("Eclipses are shadows: the Moon covers the Sun, and the Earth's shadow covers the Moon.", "Aryabhata, Aryabhatiya, 499 CE"),
            ("Never look straight at the Sun. Use certified ISO 12312-2 eclipse glasses, or a pinhole.", "Safe solar viewing guidance, NASA and the Astronomical Society of India")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu', "[shock]Grahan! Grahan! [upset]Windows bandh karo! Cover the achaar! [shock]Nobody eats! Nobody cooks! Nobody breathes too much!"),
    ('k1', 'kaalu', "[sarcastic]Pappu Chacha takes eclipses... very seriously."),
    ('p2', 'pappu', "[sure]During grahan, khana becomes impure! Tulsi on the milk, tulsi on the dahi! [sure]Tested over generations!"),
    ('t1', 'tara', "[question]How do we know?"),
    ('p3', 'pappu', "[shock]Arre! Tara! Where are you going with my chhalni?"),
    ('k2', 'kaalu', "A solar eclipse is just the Moon walking in front of the Sun... [sure]and dropping its shadow on us."),
    ('k3', 'kaalu', "[sarcastic]That's it. Shadow."),
    ('k4', 'kaalu', "Your food sits in shadow every night, and every cloudy day. [sure]Nothing happens to it."),
    ('k5', 'kaalu', "[surprised]Same samosa. Same crunch. [sure]You can eat. You can cook. Some planetariums even hold eclipse picnics!"),
    ('k6', 'kaalu', "[scared]But there is one real danger. [sure]Looking straight at the Sun, eclipse or not, can burn your retina."),
    ('k7', 'kaalu', "Sunglasses are not enough. [sure]Use proper, certified eclipse glasses."),
    ('k8', 'kaalu', "[excited]Or do this. Hold a colander, and look at the ground. Every hole is a tiny camera..."),
    ('t2', 'tara', "[joy]Whoa! Hundreds of little crescent Suns!"),
    ('d1', 'dadi', "[kind]Arre beta, when the Sun vanishes at noon... of course people got scared."),
    ('d1b', 'dadi', "[sure]So came the story of Rahu, swallowing the Sun."),
    ('d2', 'dadi', "[sure]But fifteen hundred years ago, Aryabhata wrote that eclipses are just shadows. Of the Earth, and the Moon."),
    ('d3', 'dadi', "And our astronomers used Rahu and Ketu as names for the two points where the Moon's path crosses the Sun's."),
    ('t3', 'tara', "[surprised]Dadi! You knew all along?"),
    ('d4', 'dadi', "[sarcastic]Beta... who do you think bought the eclipse glasses?"),
    ('p4', 'pappu', "[curious]Hmm? What is all this... [joy]Arre wah! Little Suns everywhere!"),
    ('k9', 'kaalu', "[sarcastic]And that... is a samosa. During the eclipse."),
    ('p5', 'pappu', "[thinking]Hmm... [joy]Tasty only."),
    ('k10', 'kaalu', "Our ancestors had the story, and the science. [sure]We get to choose."),
    ('k11', 'kaalu', "Kaalu's Rule number eight. Fear the real risk, not the imaginary one."),
    ('k12', 'kaalu', "Protect your eyes. [sarcastic]Your lunch is fine. [neutral]This was The Ways of Superstitions."),
])


# ================================================================ drawing for this episode
import cairo
from wos import scisets, sets as _sets
from wos.scisets import ctext, chalk_line, _text, _rng, CHALK
from wos.sets import PROPS

YEL, BLU, RED, GRN, GRY = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.55, 0.45), (0.6, 0.95, 0.6), (0.85, 0.85, 0.8)

# eclipse daylight: a dim, bluish noon
_sets.TOD['eclipse'] = dict(sky=('#1f2a46', '#465a82', '#8f98b2', '#c4bcb6'), sun=(0.75, 0.72, 0.7), glow=0.4, lamp=0.3,
                           tint=(0.86, 0.88, 0.98), rays=0.0)


def crescent(ctx, x, y, r, cut=0.55, ang=-0.6, col=(1, 0.95, 0.75), a=1.0, sy=1.0):
    """A bright disc with the Moon (an offset disc) cut out of it."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, sy)
    ctx.push_group()
    ctx.arc(0, 0, r, 0, 2 * math.pi)
    setc(ctx, col + (a,))
    ctx.fill()
    ctx.set_operator(cairo.OPERATOR_CLEAR)
    ctx.arc(math.cos(ang) * r * 2 * (1 - cut), math.sin(ang) * r * 2 * (1 - cut), r * 1.02, 0, 2 * math.pi)
    ctx.fill()
    ctx.pop_group_to_source()
    ctx.paint()
    ctx.restore()


def eclipse_sun(ctx, x, y, r, cut, t):
    for k in range(4):   # soft glow
        ctx.set_source(rad_grad(x, y, r * 0.8, r * (2.2 + k), [(0, (1, 0.9, 0.7, 0.22)), (1, (1, 0.9, 0.7, 0))]))
        ctx.paint()
    crescent(ctx, x, y, r, cut, -0.7)


def roof(ctx, t, tod='eclipse', cut=0.62, pool=0.0, pool_at=(560, 1780), **kw):
    """The rooftop during the eclipse: crescent Sun, small water tank to the right; pool = crescent images on the floor."""
    sky(ctx, t, tod)
    eclipse_sun(ctx, 300, 330, 78, cut, t)
    r = _rng(8)
    x = -300
    while x < W + 300:
        w = r.uniform(120, 260)
        h = r.uniform(200, 480)
        ctx.rectangle(x, 1250 - h, w, h + 400)
        setc(ctx, mix('#3e3a5a', '#8a7a8a', r.uniform(0.0, 0.35)))
        ctx.fill()
        for k in range(3):
            ctx.rectangle(x + 20 + k * 40, 1250 - h + 40, 22, 30)
            setc(ctx, (1, 0.85, 0.5, 0.55 if r.random() < 0.4 else 0.08))
            ctx.fill()
        x += w + 10
    ctx.rectangle(-300, 1250, W + 600, 160)
    ctx.set_source(lin_grad(0, 1250, 0, 1410, [(0, '#b48c74'), (1, '#8c6a58')]))
    ctx.fill()
    ctx.rectangle(-300, 1410, W + 600, H)
    ctx.set_source(lin_grad(0, 1410, 0, H, [(0, '#7c6458'), (1, '#a4826c')]))
    ctx.fill()
    # small blue water tank, right
    cx, top, bot, rw = 960, 1020, 1520, 170
    ctx.rectangle(cx - rw, top, 2 * rw, bot - top)
    ctx.set_source(lin_grad(cx - rw, 0, cx + rw, 0, [(0, '#163f6e'), (0.4, '#2864a3'), (1, '#12355c')]))
    ctx.fill()
    ellipse(ctx, cx, top, rw, 34)
    fill_stroke(ctx, '#2f73b8', 5, LINE)
    ctx.move_to(cx - rw, top); ctx.line_to(cx - rw, bot); ctx.line_to(cx + rw, bot); ctx.line_to(cx + rw, top)
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    # a clothes line and a potted tulsi, left
    ctx.move_to(-50, 1120); ctx.curve_to(200, 1180, 400, 1180, 640, 1110)
    setc(ctx, (0.2, 0.2, 0.25)); ctx.set_line_width(3); ctx.stroke()
    for i, c in enumerate(('#c0504d', '#e0b84a', '#4f81bd')):
        ctx.rectangle(80 + i * 170, 1150 + (i % 2) * 6, 90, 120)
        fill_stroke(ctx, mix(c, '#202840', 0.35), 3, LINE)
    if pool > 0:
        crescent_pool(ctx, *pool_at, pool, t)


def crescent_pool(ctx, x, y, k, t):
    """The colander's shadow on the floor, full of tiny crescent Suns (pinhole images)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.32)
    ctx.arc(0, 0, 300, 0, 2 * math.pi); ctx.restore()
    setc(ctx, (0.05, 0.05, 0.12, 0.35 * k)); ctx.fill()
    r = _rng(5)
    for i in range(70):
        a_, d_ = r.uniform(0, 2 * math.pi), math.sqrt(r.random())
        px, py = x + math.cos(a_) * 270 * d_, y + math.sin(a_) * 84 * d_
        kk = smooth(k * 3 - r.random() * 2)
        if kk > 0:
            crescent(ctx, px, py, 15, 0.62, -0.7 + math.pi, (1, 0.93, 0.7), 0.95 * kk, sy=0.5)


def roof_front(ctx, t, **kw):
    pass


scisets.SETS['roof'] = (roof, None)


# ---------------------------------------------------------------- props held by people: prop(ctx, hands, s, lw, t)
def colander_at(ctx, x, y, s, lw, t, holes=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-110, -10); ctx.curve_to(-100, 70, 100, 70, 110, -10); ctx.close_path()
    ctx.set_source(lin_grad(-110, 0, 110, 0, [(0, '#8d949c'), (0.4, '#eef1f4'), (1, '#7a828a')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ellipse(ctx, 0, -10, 110, 20); fill_stroke(ctx, '#cfd5db', 4, LINE)
    for side in (-1, 1):   # handles
        ellipse(ctx, side * 128, -8, 20, 9); fill_stroke(ctx, '#aab1b8', 3, LINE)
    if holes:
        for row, n in ((12, 9), (30, 7), (46, 5)):
            for j in range(n):
                ellipse(ctx, (j - (n - 1) / 2) * 20, row, 3.2, 2.4); setc(ctx, (0.2, 0.22, 0.25)); ctx.fill()
    ctx.restore()


def hold_colander_up(ctx, hands, s, lw, t):
    x = (hands[0][0] + hands[1][0]) / 2
    y = min(hands[0][1], hands[1][1]) - 95 * s
    colander_at(ctx, x, y, s * 0.95, lw, t)


def hold_colander_side(ctx, hands, s, lw, t):
    colander_at(ctx, hands[1][0] + 30 * s, hands[1][1] - 10 * s, s * 0.7, lw, t)


def eclipse_glasses(ctx, hands, s, lw, t):
    """Cardboard eclipse glasses held to the eyes (use with arms='cover_eyes')."""
    x = (hands[0][0] + hands[1][0]) / 2
    y = (hands[0][1] + hands[1][1]) / 2 + 6 * s
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-120, -32, 240, 64); fill_stroke(ctx, '#f2f2f2', 4, LINE)
    for side in (-1, 1):
        ellipse(ctx, side * 52, 0, 40, 25); fill_stroke(ctx, '#151518', 3, LINE)
        ellipse(ctx, side * 52 - 14, -9, 10, 5); setc(ctx, (1, 1, 1, 0.35)); ctx.fill()
    _text(ctx, 'ISO 12312-2', 0, 29, 12, '#c0392b', font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    ctx.restore()


def glasses_in_hand(ctx, hands, s, lw, t):
    x, y = hands[1][0] + 10 * s, hands[1][1] - 30 * s
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.2); ctx.scale(s * 0.7, s * 0.7)
    ctx.rectangle(-120, -32, 240, 64); fill_stroke(ctx, '#f2f2f2', 4, LINE)
    for side in (-1, 1):
        ellipse(ctx, side * 52, 0, 40, 25); fill_stroke(ctx, '#151518', 3, LINE)
    ctx.restore()


def samosa_at(ctx, x, y, s, bitten=0.0, ang=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(0, -60); ctx.curve_to(30, -30, 55, 10, 60, 40); ctx.curve_to(20, 52, -20, 52, -60, 40)
    ctx.curve_to(-55, 10, -30, -30, 0, -60); ctx.close_path()
    ctx.set_source(lin_grad(-60, -60, 60, 50, [(0, '#f2c46a'), (1, '#c98a32')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    for i in range(6):
        ellipse(ctx, -30 + i * 12, 10 + (i % 2) * 14, 3, 2); setc(ctx, (0.6, 0.35, 0.1, 0.6)); ctx.fill()
    if bitten > 0:   # bite marks out of the top
        ctx.set_operator(cairo.OPERATOR_CLEAR)
        for j in range(3):
            ellipse(ctx, -12 + j * 14, -56 + 10 * (1 - bitten), 14 * bitten, 14 * bitten); ctx.fill()
    ctx.restore()


def samosa_hand(bite_t=None):
    def p(ctx, hands, s, lw, t):
        samosa_at(ctx, hands[1][0] + 4 * s, hands[1][1] - 34 * s, s * 0.75, 0.0, 0.3)
    return p


def pickle_jar(ctx, x, y, s, cover=0.0, col='#c8641e'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-55, -150, 110, 150)
    ctx.set_source(lin_grad(-55, 0, 55, 0, [(0, (0.9, 0.95, 1, 0.55)), (0.4, (1, 1, 1, 0.8)), (1, (0.8, 0.85, 0.9, 0.55))]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(-48, -110, 96, 104); setc(ctx, col); ctx.fill()
    ctx.rectangle(-48, -170, 96, 24); fill_stroke(ctx, '#d23c2c', 4, LINE)
    if cover > 0:   # a cloth dropping over the jar
        h = 190 * cover
        ctx.move_to(-75, -190); ctx.line_to(75, -190); ctx.line_to(78, -190 + h); ctx.curve_to(30, -170 + h, -30, -200 + h, -78, -190 + h)
        ctx.close_path(); fill_stroke(ctx, '#e7d3a6', 4, LINE)
        for j in range(4):
            chalk_line(ctx, [(-60 + j * 40, -190), (-62 + j * 40, -195 + h)], 1, 3, (0.75, 0.55, 0.4), 0.6)
    ctx.restore()


# ---------------------------------------------------------------- Kaalu's Lab boards
def board_eclipse(ctx, t, k):
    ctext(ctx, 'WHAT IS A SOLAR ECLIPSE?', 540, 420, 58, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    sx, sy, sr = 170, 820, 120
    ctx.arc(sx, sy, sr, 0, 2 * math.pi); setc(ctx, YEL + (0.35 * a,)); ctx.fill()
    ctx.arc(sx, sy, sr, 0, 2 * math.pi); setc(ctx, YEL + (0.95 * a,)); ctx.set_line_width(7); ctx.stroke()
    ctext(ctx, 'SUN', sx, sy + 190, 44, a, col=YEL)
    ex, ey, er = 910, 820, 110
    b = smooth(k * 6 - 1.0)
    ctx.arc(ex, ey, er, 0, 2 * math.pi); setc(ctx, BLU + (0.25 * b,)); ctx.fill()
    ctx.arc(ex, ey, er, 0, 2 * math.pi); setc(ctx, BLU + (0.95 * b,)); ctx.set_line_width(7); ctx.stroke()
    chalk_line(ctx, [(870, 760), (900, 800), (930, 790), (920, 850), (900, 880)], b, 5, GRN)
    ctext(ctx, 'EARTH', ex, ey + 180, 44, b, col=BLU)
    # the Moon walks in from above to the line
    c = smooth(k * 5 - 1.6)
    mx, my = 560, lerp(560, 820, c)
    ctx.arc(mx, my, 38, 0, 2 * math.pi); setc(ctx, GRY + (0.9 * b,)); ctx.fill()
    ctext(ctx, 'MOON', mx, my - 60, 40, b)
    d = smooth(k * 5 - 2.6)
    if d > 0:   # the shadow cone onto the Earth
        ctx.move_to(mx, my - 38); ctx.line_to(ex - er * 0.9, ey - 28); ctx.line_to(ex - er * 0.9, ey + 28); ctx.line_to(mx, my + 38)
        ctx.close_path(); setc(ctx, (0.05, 0.08, 0.1, 0.55 * d)); ctx.fill()
        for yy in (-38, 38):
            chalk_line(ctx, [(sx + sr * 0.3, sy + yy * 3), (mx, my + yy), (ex - er * 0.95, ey + yy * 0.7)], d, 3, CHALK, 0.5)
        ellipse(ctx, ex - 60, ey, 30, 26); setc(ctx, (0.05, 0.05, 0.1, 0.8 * d)); ctx.fill()
        ctext(ctx, 'shadow!', 740, 1000, 46, d, col=RED)
    e = smooth(k * 5 - 3.6)
    ctext(ctx, 'ECLIPSE = MOON\'S SHADOW', 540, 1300, 66, e, col=YEL)
    ctext(ctx, 'that\'s it.', 540, 1420, 52, smooth(k * 5 - 4.2))


def board_samosa(ctx, t, k):
    ctext(ctx, 'FOOD GETS SHADOW ALL THE TIME', 540, 420, 52, smooth(k * 6))
    items = [('night', 'moon'), ('clouds', 'cloud'), ('eclipse', 'ecl')]
    for i, (w, kind) in enumerate(items):
        a = smooth(k * 7 - 0.6 - i * 0.6)
        x, y = 220 + i * 320, 620
        if kind == 'moon':
            crescent(ctx, x, y, 60, 0.45, 0.6, CHALK, 0.9 * a)
        elif kind == 'cloud':
            for dx, dy, r in ((-40, 10, 40), (0, -12, 50), (45, 10, 38)):
                ctx.arc(x + dx, y + dy, r, 0, 2 * math.pi); setc(ctx, CHALK + (0.55 * a,)); ctx.fill()
        else:
            crescent(ctx, x, y, 60, 0.62, -0.7, YEL, 0.9 * a)
        ctext(ctx, w, x, y + 120, 44, a)
    b = smooth(k * 6 - 2.6)
    samosa_at(ctx, 470, 1070, 1.9 * max(b, 0.01)) if b > 0.02 else None
    # magnifying glass
    c = smooth(k * 6 - 3.0)
    ctx.arc(560, 1020, 170, 0, 2 * math.pi); setc(ctx, CHALK + (0.9 * c,)); ctx.set_line_width(9); ctx.stroke()
    chalk_line(ctx, [(680, 1140), (820, 1290)], c, 18)
    d = smooth(k * 6 - 4.0)
    ctext(ctx, 'NO CHANGE.', 540, 1400, 72, d, col=GRN)
    ctext(ctx, 'eclipse picnic, anyone?', 540, 1520, 48, smooth(k * 6 - 4.6), col=YEL)


def _eye(ctx, x, y, s, a):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-170, 0); ctx.curve_to(-80, -110, 80, -110, 170, 0); ctx.curve_to(80, 110, -80, 110, -170, 0)
    ctx.restore(); setc(ctx, CHALK + (0.9 * a,)); ctx.set_line_width(7); ctx.stroke()
    ctx.arc(x, y, 62 * s, 0, 2 * math.pi); setc(ctx, BLU + (0.6 * a,)); ctx.fill()
    ctx.arc(x, y, 28 * s, 0, 2 * math.pi); setc(ctx, (0.05, 0.05, 0.08, a)); ctx.fill()


def _x(ctx, x, y, r, a):
    chalk_line(ctx, [(x - r, y - r), (x + r, y + r)], a, 10, RED)
    chalk_line(ctx, [(x + r, y - r), (x - r, y + r)], a, 10, RED)


def _tick(ctx, x, y, r, a):
    chalk_line(ctx, [(x - r, y), (x - r * 0.3, y + r * 0.7), (x + r, y - r * 0.8)], a, 10, GRN)


def board_eye(ctx, t, k):
    ctext(ctx, 'THE REAL DANGER', 540, 420, 64, smooth(k * 6), col=RED)
    a = smooth(k * 6 - 0.5)
    # sun rays into an eye
    chalk_line(ctx, [(150, 560), (380, 700)], a, 6, YEL)
    chalk_line(ctx, [(130, 640), (380, 730)], a, 6, YEL)
    ctx.arc(110, 560, 60, 0, 2 * math.pi); setc(ctx, YEL + (0.6 * a,)); ctx.fill()
    _eye(ctx, 560, 720, 1.0, a)
    b = smooth(k * 6 - 1.2)
    if b > 0:   # warning triangle, pulsing
        p = 1 + 0.05 * math.sin(t * 8)
        ctx.save(); ctx.translate(850, 640); ctx.scale(p, p)
        ctx.move_to(0, -80); ctx.line_to(80, 60); ctx.line_to(-80, 60); ctx.close_path(); ctx.restore()
        setc(ctx, (0.9, 0.2, 0.15, 0.85 * b)); ctx.fill()
        ctext(ctx, '!', 850, 690, 90, b)
    ctext(ctx, 'can burn your retina', 540, 920, 54, b, col=RED)
    c = smooth(k * 6 - 2.4)
    # sunglasses: not enough
    for side in (-1, 1):
        ellipse(ctx, 280 + side * 70, 1120, 60, 40); setc(ctx, (0.1, 0.1, 0.12, 0.9 * c)); ctx.fill()
    chalk_line(ctx, [(220, 1110), (340, 1110)], c, 5)
    ctext(ctx, 'sunglasses', 280, 1230, 42, c)
    _x(ctx, 280, 1120, 90, smooth(k * 6 - 2.9))
    d = smooth(k * 6 - 3.4)
    ctx.rectangle(680, 1070, 240, 100); setc(ctx, CHALK + (0.9 * d,)); ctx.set_line_width(6); ctx.stroke()
    for side in (-1, 1):
        ellipse(ctx, 800 + side * 55, 1120, 40, 26); setc(ctx, (0.05, 0.05, 0.06, 0.95 * d)); ctx.fill()
    ctext(ctx, 'eclipse glasses', 800, 1230, 42, d)
    ctext(ctx, 'ISO 12312-2', 800, 1285, 36, d, col=YEL)
    _tick(ctx, 950, 1040, 50, smooth(k * 6 - 3.9))
    ctext(ctx, 'NEVER LOOK AT THE SUN DIRECTLY', 540, 1460, 50, smooth(k * 6 - 4.4), col=YEL)


scisets.BOARDS.update(eclipse=board_eclipse, samosa=board_samosa, eye=board_eye)


# ---------------------------------------------------------------- Dadi's painted-scroll flashback
INK, OCH, VER, IND = '#3a2414', '#d9902a', '#b5361e', '#2c3e70'


def _parchment(ctx):
    ctx.rectangle(-400, -600, W + 800, H + 1200)
    ctx.set_source(rad_grad(540, 960, 100, 1300, [(0, '#f3dfb0'), (0.75, '#e2c48a'), (1, '#b88e50')]))
    ctx.fill()
    r = _rng(31)
    for _ in range(80):
        x, y = r.uniform(-100, W + 100), r.uniform(-100, H + 100)
        ctx.set_source(rad_grad(x, y, 1, r.uniform(30, 120), [(0, (0.55, 0.35, 0.15, 0.05)), (1, (0.55, 0.35, 0.15, 0))]))
        ctx.paint()
    for y0 in (300, 1640):   # painted border bands
        ctx.rectangle(40, y0, 1000, 26); setc(ctx, VER); ctx.fill()
        for i in range(25):
            ellipse(ctx, 60 + i * 40, y0 + 13, 7, 7); setc(ctx, OCH); ctx.fill()


def _villager(ctx, x, y, s, arms_up, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-40, 0); ctx.line_to(-28, -170); ctx.line_to(28, -170); ctx.line_to(40, 0); ctx.close_path()
    fill_stroke(ctx, col, 4, INK)
    ctx.arc(0, -205, 34, 0, 2 * math.pi); fill_stroke(ctx, '#a8693a', 4, INK)
    ellipse(ctx, -10, -210, 5, 7); setc(ctx, '#fff'); ctx.fill()
    for side in (-1, 1):
        if arms_up:
            chalk_line(ctx, [(side * 26, -160), (side * 60, -230), (side * 64, -290)], 1, 14, (0.66, 0.41, 0.23), 1)
        else:
            chalk_line(ctx, [(side * 26, -160), (side * 40, -100)], 1, 14, (0.66, 0.41, 0.23), 1)
    ctx.restore()


def scroll(ctx, t, part='rahu', k=1.0, **kw):
    _parchment(ctx)
    if part == 'rahu':
        # a dark noon sky panel
        ctx.rectangle(90, 380, 900, 820); setc(ctx, mix(IND, '#0a0f24', 0.4 * k)); ctx.fill()
        ctx.rectangle(90, 380, 900, 820); setc(ctx, INK); ctx.set_line_width(6); ctx.stroke()
        r = _rng(4)
        for _ in range(30):
            ellipse(ctx, r.uniform(110, 970), r.uniform(400, 1180), 3, 3); setc(ctx, (1, 0.95, 0.7, 0.6 * k)); ctx.fill()
        # the Sun being swallowed
        sx, sy = 640, 700
        for i in range(16):
            ang = i / 16 * 2 * math.pi + t * 0.3
            chalk_line(ctx, [(sx + math.cos(ang) * 120, sy + math.sin(ang) * 120), (sx + math.cos(ang) * 165, sy + math.sin(ang) * 165)], 1, 10, (0.95, 0.6, 0.15), 1)
        crescent(ctx, sx, sy, 105, lerp(0.15, 0.7, k), math.pi, (0.98, 0.72, 0.2))
        # Rahu: a great serpent-demon head with open jaws, coming from the left
        hx = lerp(240, 470, k)
        ctx.save(); ctx.translate(hx, 720)
        ctx.move_to(-400, 140); ctx.curve_to(-250, 80, -120, 120, -40, 60)   # neck
        ctx.curve_to(40, 0, 140, -80, 200, -120)   # upper jaw
        ctx.curve_to(120, -150, 0, -200, -80, -150)
        ctx.curve_to(-160, -120, -260, -60, -400, -40); ctx.close_path()
        fill_stroke(ctx, '#2a6b5a', 6, INK)
        ctx.move_to(-40, 60); ctx.curve_to(40, 90, 140, 130, 190, 150); ctx.curve_to(100, 180, -20, 160, -100, 110); ctx.close_path()
        fill_stroke(ctx, '#2a6b5a', 6, INK)
        for i in range(5):   # teeth
            ctx.move_to(40 + i * 30, -50 - i * 14); ctx.line_to(52 + i * 30, -20 - i * 14); ctx.line_to(64 + i * 30, -58 - i * 14)
            fill_stroke(ctx, '#f6efe0', 3, INK)
        ellipse(ctx, -60, -110, 26, 18); fill_stroke(ctx, '#f2d04a', 4, INK)
        ellipse(ctx, -56, -110, 8, 14); setc(ctx, INK); ctx.fill()
        for i in range(4):   # crown spikes
            ctx.move_to(-150 + i * 40, -150 + i * 4); ctx.line_to(-130 + i * 40, -220); ctx.line_to(-110 + i * 40, -150)
            fill_stroke(ctx, OCH, 4, INK)
        ctx.restore()
        # scared villagers
        for i, (x, col) in enumerate(((200, VER), (420, OCH), (650, '#6a4a8a'), (880, '#2a6b5a'))):
            jump = 12 * abs(math.sin(t * 6 + i))
            _villager(ctx, x, 1560 - jump, 0.95, i % 2 == 0, col)
        _text(ctx, 'Rahu swallows the Sun?', 540, 1300, 64, INK, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    elif part == 'arya':
        # an oil lamp, palm-leaf manuscript and the astronomer
        a = smooth(k * 3)
        for i in range(5):
            y = 1180 + i * 46
            ctx.rectangle(400, y, 560, 34); fill_stroke(ctx, mix('#d8b470', '#b8904c', i * 0.15), 3, INK)
            ctx.arc(680, y + 17, 6, 0, 2 * math.pi); setc(ctx, INK); ctx.fill()
            for j in range(8):
                chalk_line(ctx, [(430 + j * 30, y + 17), (450 + j * 30, y + 17)], 1, 3, (0.3, 0.18, 0.08), 0.8)
        # little shadow diagram written on the top leaf
        ctx.arc(470, 1100, 32, 0, 2 * math.pi); setc(ctx, (0.95, 0.65, 0.15)); ctx.fill()
        ctx.arc(640, 1100, 14, 0, 2 * math.pi); setc(ctx, '#666'); ctx.fill()
        ctx.arc(860, 1100, 40, 0, 2 * math.pi); setc(ctx, IND); ctx.fill()
        ctx.move_to(640, 1086); ctx.line_to(822, 1092); ctx.line_to(822, 1108); ctx.line_to(640, 1114); ctx.close_path()
        setc(ctx, (0.1, 0.05, 0.0, 0.5)); ctx.fill()
        # scholar, seated, side view (painted style)
        x0, y0 = 250, 1500
        ctx.move_to(x0 - 150, y0); ctx.curve_to(x0 - 150, y0 - 260, x0 + 120, y0 - 260, x0 + 150, y0); ctx.close_path()
        fill_stroke(ctx, OCH, 5, INK)
        ctx.move_to(x0 + 20, y0 - 200); ctx.curve_to(x0 + 120, y0 - 160, x0 + 180, y0 - 120, x0 + 170, y0 - 110)
        setc(ctx, (0.66, 0.41, 0.23)); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.arc(x0, y0 - 300, 62, 0, 2 * math.pi); fill_stroke(ctx, '#a8693a', 5, INK)
        ellipse(ctx, x0 - 20, y0 - 365, 34, 26); fill_stroke(ctx, INK, 3, INK)   # top-knot
        ellipse(ctx, x0 + 28, y0 - 306, 6, 8); setc(ctx, INK); ctx.fill()
        chalk_line(ctx, [(x0 + 4, y0 - 260), (x0 - 10, y0 - 235), (x0 - 30, y0 - 240)], 1, 5, (0.95, 0.95, 0.95), 1)
        for i in range(3):   # tilak
            chalk_line(ctx, [(x0 + 18 + i * 6, y0 - 340), (x0 + 18 + i * 6, y0 - 322)], 1, 3, (1, 1, 1), 1)
        # lamp
        lx, ly = 900, 1050
        ctx.set_source(rad_grad(lx, ly - 60, 5, 260, [(0, (1, 0.85, 0.4, 0.45 + 0.1 * math.sin(t * 9))), (1, (1, 0.8, 0.3, 0))])); ctx.paint()
        ellipse(ctx, lx, ly, 50, 18); fill_stroke(ctx, '#b06a2a', 4, INK)
        ctx.move_to(lx - 8, ly - 10); ctx.curve_to(lx - 14, ly - 50, lx + 4 * math.sin(t * 9), ly - 80, lx + 4, ly - 10)
        setc(ctx, (1, 0.7, 0.15)); ctx.fill()
        _text(ctx, 'Aryabhata, 499 CE', 540, 820, 78, VER, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
        _text(ctx, 'eclipses are shadows', 540, 920, 62, INK, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=smooth(k * 3 - 1))
        _text(ctx, 'of the Earth and the Moon', 540, 995, 52, INK, font='Kalam', alpha=smooth(k * 3 - 1.4))
    else:   # nodes: the Moon's path crosses the Sun's at two points, Rahu and Ketu
        a = smooth(k * 4)
        cx, cy = 540, 960
        ctx.save(); ctx.translate(cx, cy); ctx.scale(1, 0.38); ctx.arc(0, 0, 420, 0, 2 * math.pi); ctx.restore()
        setc(ctx, (0.85, 0.5, 0.1, a)); ctx.set_line_width(8); ctx.stroke()
        b = smooth(k * 4 - 0.8)
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(-0.22); ctx.scale(1, 0.38); ctx.arc(0, 0, 420, 0, 2 * math.pi); ctx.restore()
        setc(ctx, (0.17, 0.24, 0.44, b)); ctx.set_line_width(8); ctx.stroke()
        ctx.arc(cx, cy, 60, 0, 2 * math.pi); fill_stroke(ctx, IND, 4, INK)
        _text(ctx, "Sun's path", 860, 1170, 42, '#a8640c', font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
        _text(ctx, "Moon's path", 250, 760, 42, IND, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=b)
        c = smooth(k * 4 - 1.8)
        for (px, name) in ((cx - 418, 'RAHU'), (cx + 418, 'KETU')):
            ctx.arc(px, cy, 22 + 4 * math.sin(t * 6), 0, 2 * math.pi); setc(ctx, (0.71, 0.21, 0.12, c)); ctx.fill()
            _text(ctx, name, px, cy + 90, 58, VER, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=c)
        _text(ctx, 'Rahu and Ketu:', 540, 1330, 62, INK, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=smooth(k * 4 - 2.4))
        _text(ctx, 'the two crossing points', 540, 1410, 56, INK, font='Kalam', alpha=smooth(k * 4 - 2.6))
        _text(ctx, 'Eclipses happen only near them', 540, 1530, 48, INK, font='Kalam', alpha=smooth(k * 4 - 3.0))


scisets.SETS['scroll'] = (scroll, None)


def store_fx(ctx, tl, tg, d):
    """Cold open: cloths drop over the pickle jars, then the lights go out."""
    for i, (x, col) in enumerate(((150, '#c8641e'), (280, '#d9a21a'), (860, '#8a2a1a'))):
        pickle_jar(ctx, x, 1335, 0.8, smooth((tl - 1.2 - i * 0.6) / 0.5), col)
    dark = smooth((tl - 3.2) / 0.4) * 0.38
    if dark > 0:
        ctx.rectangle(-400, -600, W + 800, H + 1200); setc(ctx, (0.02, 0.03, 0.1, dark)); ctx.fill()


# ================================================================ shots
PROP = lambda fn: (lambda tl, d: fn)   # engine evaluates callables per frame; wrap the drawing function

FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
ROOF = dict(set='roof', tod='eclipse')

# ---- title: the eclipse begins over Gully No. 7
EP.shot('title', dur=6.6, cam=move((540, 900, 1.0), (520, 1000, 1.08)), music='intro', sfx=[(0.3, 'birds')],
        cut=ease(0.3, 0.62), **ROOF,
        actors=[Actor('kaalu', 'sit', at=(820, 1720), scale=0.85, eye=0.7, smile=0.3, look=(-0.6, -0.8))])

# ---- cold open: lockdown mode at the store
FLAIL = lambda tl, d: 'up' if (tl % 1.0) < 0.5 else 'fan'
EP.shot('lockdown', lines=['p1', 'k1'], pre=0.4, post=0.6, set='store', card='Solar eclipse · Lockdown mode', music='playful',
        shutter=ease(0.0, 0.55, 0.3, 3.0), fx=store_fx, tint=(0.95, 0.95, 1.02),
        cam=move((540, 1150, 1.05), (540, 1200, 1.18), shake=lambda tl, d: 0.4 if tl < 1.0 else 0),
        sfx=[(0.3, 'shutter'), (3.3, 'pop')],
        actors=[Actor('pappu', 'stand', at=(540, 1800), scale=1.0, arms=FLAIL, expr='shock',
                      jump=lambda tl, d: 0.25 * max(0.0, math.sin(tl * 6)) if tl < 4.5 else 0, sweat=1.0,
                      look=lambda tl, d: (math.sin(tl * 3) * 0.7, 0.0)),
                Actor('kaalu', 'sit', at=(960, 1860), scale=0.75, front=True, eye=0.6, smile=0.25, look=(-0.6, -0.4))])

# ---- the belief, and Tara sneaking up to the roof with the colander
EP.shot('belief', lines=['p2', 't1', 'p3'], pre=0.4, post=0.6, set='courtyard', music='tension', tint=(0.86, 0.88, 0.98),
        cam=move((540, 1300, 1.05), (600, 1320, 1.15)), sfx=[],
        actors=[Actor('pappu', 'stand', at=(380, 1880), scale=1.0, arms=lambda tl, d: 'point_up' if tl < d - 2.6 else 'up',
                      expr=lambda tl, d: 'proud' if tl < d - 2.6 else 'shock', look=lambda tl, d: (0.2, -0.3) if tl < d - 3.0 else (0.9, 0.0),
                      jump=lambda tl, d: 0.3 if d - 2.6 < tl < d - 2.2 else 0, turn=0.2),
                Actor('tara', 'walk', at=(560, 1950), to=(1250, 1950), move=None,
                      scale=0.95, front=True, arms='give', prop=PROP(hold_colander_side), expr='curious', look=(-0.7, -0.2)),
                Actor('kaalu', 'walk', at=(380, 1990), to=(1300, 1990), scale=0.75)])

# ---- Kaalu's Lab
EP.shot('lab_shadow', lines=['k2', 'k3'], pre=1.0, post=1.0, board='eclipse', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_samosa', lines=['k4', 'k5'], pre=0.4, post=1.0, board='samosa', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_eye', lines=['k6'], pre=0.4, post=1.4, board='eye', k=FILL, sfx=[(0.5, 'chalk')], music='tension',
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- on the roof: eclipse glasses, then the colander trick
EP.shot('roof_glasses', lines=['k7'], pre=0.5, post=0.6, card='Certified eclipse glasses only', music='calm',
        cam=move((420, 1150, 1.15), (400, 1100, 1.3)), cut=0.62, **ROOF,
        actors=[Actor('tara', 'stand', at=(420, 1850), scale=0.95, arms='cover_eyes', prop=PROP(eclipse_glasses), expr='happy',
                      tilt=-0.08, look=(-0.3, -0.8)),
                Actor('kaalu', 'sit', at=(760, 1800), scale=0.8, glasses=1.0, smile=0.3, look=(-0.6, -0.3))])
EP.shot('roof_colander', lines=['k8', 't2'], pre=0.4, post=0.8, music='playful', sfx=[(0.3, 'pop')],
        cam=move((540, 1250, 1.0), (560, 1420, 1.2), 0.5, None), cut=0.62, pool=lambda tl, d: smooth((tl - 1.5) / 3.0),
        pool_at=(600, 1780), fx=lambda ctx, tl, tg, d: colander_at(ctx, 380, 870 - 120 * (0.3 * max(0.0, math.sin((tl - d + 3.2) * 7)) if tl > d - 3.2 else 0), 1.5, 4, tg), **ROOF,
        actors=[Actor('tara', 'stand', at=(380, 1760), scale=0.95, arms='up',
                      expr=lambda tl, d: 'curious' if tl < d - 3.2 else 'joy',
                      jump=lambda tl, d: 0.3 * max(0.0, math.sin((tl - d + 3.2) * 7)) if tl > d - 3.2 else 0, look=(0.6, 0.9)),
                Actor('kaalu', 'sit', at=(900, 1820), scale=0.8, glasses=1.0, smile=0.4, look=(-0.6, 0.4))])

# ---- why did people believe it? Dadi, and the painted-scroll flashback
EP.shot('dadi_up', lines=['d1'], pre=0.4, post=0.4, music='calm', fade=True, cut=0.62, **ROOF,
        cam=move((480, 1250, 1.1), (460, 1230, 1.22)),
        actors=[Actor('dadi', 'walk', at=(-150, 1860), to=(300, 1860), move=(0.0, 2.4), scale=0.97, arms='give', prop=PROP(glasses_in_hand),
                      expr='kind', look=(0.6, -0.2), turn=0.25),
                Actor('tara', 'stand', at=(720, 1880), scale=0.95, arms='down', expr='shock', look=(-0.8, -0.2), turn=-0.3)])
EP.shot('scroll_rahu', lines=['d1b'], pre=0.3, post=0.8, set='scroll', part='rahu', k=ease(0, 1, 0.3, None),
        cam=move((540, 960, 1.0), (540, 980, 1.06)), sfx=[(0.4, 'reverse')])
EP.shot('scroll_arya', lines=['d2'], pre=0.4, post=0.8, set='scroll', part='arya', k=ease(0, 1, 0.2, None),
        cam=move((540, 1000, 1.0), (540, 1020, 1.05)), sfx=[(0.3, 'ting')])
EP.shot('scroll_nodes', lines=['d3'], pre=0.3, post=1.0, set='scroll', part='nodes', k=ease(0, 1, 0.3, None),
        cam=fixed(540, 960, 1.0))
EP.shot('dadi_glasses', lines=['t3', 'd4'], pre=0.3, post=0.6, cut=0.62, **ROOF, music='playful',
        cam=move((500, 1300, 1.15), (500, 1300, 1.25)),
        actors=[Actor('dadi', 'stand', at=(330, 1860), scale=0.97, arms=lambda tl, d: 'give' if tl < 1.6 else 'cover_eyes',
                      prop=lambda tl, d: glasses_in_hand if tl < 1.6 else eclipse_glasses, expr='smug', look=(0.6, -0.2), turn=0.25),
                Actor('tara', 'stand', at=(720, 1880), scale=0.95, arms='book', book=True, expr=lambda tl, d: 'shock' if tl < 1.8 else 'joy',
                      look=(-0.8, -0.2), turn=-0.3)])

# ---- punchline: Pappu peeks out, sees the little Suns, eats a samosa during the eclipse
EP.shot('punch', lines=['p4', 'k9', 'p5'], pre=0.4, post=1.0, cut=0.62, pool=1.0, pool_at=(560, 1800), **ROOF, music='finale',
        cam=move((540, 1250, 1.02), (540, 1300, 1.12)), sfx=[],
        actors=[Actor('tara', 'stand', at=(130, 1840), scale=0.9, arms='down', expr=lambda tl, d: 'joy' if tl < 3.5 else 'shock',
                      look=(0.8, 0.0), turn=0.3),
                Actor('dadi', 'stand', at=(420, 1790), scale=0.88, arms='pray', expr=lambda tl, d: 'kind' if tl < 3.5 else 'shock',
                      look=(0.8, 0.0), turn=0.3),
                Actor('pappu', 'walk', at=(1250, 1860), to=(780, 1860), move=(0.0, 2.0), scale=1.0,
                      arms=lambda tl, d: 'up' if tl < 3.4 else ('chin' if tl < d - 2.6 else ('shrug' if tl < d - 1.6 else 'chin')),
                      prop=PROP(samosa_hand()), expr=lambda tl, d: 'curious' if tl < 1.8 else ('joy' if tl < d - 2.0 else 'happy'),
                      look=lambda tl, d: (-0.5, 0.8) if tl < 3.4 else ((0, 0.6) if tl < d - 2.6 else (-0.6, 0.0)), turn=-0.2),
                Actor('kaalu', 'sit', at=(960, 1640), scale=0.7, eye=0.6, smile=0.3, look=(-0.5, 0.2))])

# ---- Kaalu's Rule
EP.shot('end', lines=['k10', 'k11', 'k12'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
