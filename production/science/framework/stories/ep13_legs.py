"""The Ways of Superstitions, Season 2, Episode 13: Pair Mat Hilao (shaking your legs drives away Lakshmi / money).

Self-contained: the under-the-counter set, the sepia floor-feast set, the cash box prop, three Lab boards, a coin
rattle SFX, two flashback people and the new Hindi words are registered from this file, so the shared framework
stays untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, hindi, score, people
from wos.scisets import chalk_line, ctext, CHALK, _rng, _text, _plaster
from wos.sets import PROPS
from wos.people import PEOPLE, _stroke_limb

# ---------------------------------------------------------------- new Hindi words (everyday pronunciation)
hindi.WORDS.update({'ruko': 'रुको', 'lakshmi': 'लक्ष्मी', 'hilao': 'हिलाओ', 'pair': 'पैर', 'mat': 'मत',
                    'galla': 'गल्ला', 'dal': 'दाल', 'beta': 'बेटा'})

# ---------------------------------------------------------------- flashback people (non-speaking)
PEOPLE['elder'] = dict(people.PAPPU, name='elder', top='#f3ead8', top_shade='#d9cbb0', top_print='#f3ead8', check=False,
                       pen=False, bottom='#f3ead8', bottom_shade='#d9cbb0', belly=0.4, hair='#d8d4ce', hair_light='#f4f2ee',
                       brow='#cfcac4', wrinkles=True)
PEOPLE['boy'] = dict(people.TARA, name='boy', style='short', ribbon='#2a1a14', lashes=False, height=620,
                     top='#5f8fd0', top_shade='#3f6fae', top_print='#5f8fd0', bottom='#6b4a32', bottom_shade='#4f3523')
for _k in ('elder', 'boy'):
    CAST[_k] = dict(pal=None, kind='human', voice='pappu', size=1.26, sub='#ffffff')

# ---------------------------------------------------------------- new SFX: coins rattling in a steel cash box
_sfx_orig = score.Mix.sfx_at


def _sfx(self, t, name):
    r = self.rng
    SR = score.SR
    if name.startswith('rattle'):      # 'rattle' = 1.6 s, 'rattle3' = 3 s of jingling coins in time with a bouncing leg
        secs = 3.0 if name == 'rattle3' else 1.6
        n = int(secs / 0.11)
        for k in range(n):
            m = int(0.09 * SR); tm = np.arange(m) / SR
            f0 = r.uniform(3200, 5200)
            s = (np.sin(2 * np.pi * f0 * tm) + 0.6 * np.sin(2 * np.pi * f0 * 1.47 * tm)) * np.exp(-tm * 55)
            s += score.lp(r.standard_normal(m), 6000) * np.exp(-tm * 90) * 0.4
            self.add(self.sfx, t + k * 0.11 + r.uniform(0, 0.02), s, 0.05)
    else:
        _sfx_orig(self, t, name)


score.Mix.sfx_at = _sfx

# ---------------------------------------------------------------- episode
EP = Episode(
    id='wos13', title='Pair Mat Hilao', subtitle='The Ways of Superstitions · Episode 13',
    nugget="Jiggle, jiggle! Look, the money is still here.",
    nugget_sub="Kaalu's Rule #13. Sit still to be polite, not to stay rich.",
    source='', tod='morning', rain=False, seed=23,
    quotes=[("Fidgeting and other everyday movement (non-exercise activity thermogenesis, NEAT) can burn a few hundred "
             "extra calories a day.", "J. A. Levine et al., Science 1999 / Mayo Clinic: NEAT"),
            ("Restless legs syndrome, an urge to move the legs that is worse at night, is often linked to low iron.",
             "NHS / National Institute of Neurological Disorders and Stroke: restless legs syndrome")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('k0', 'kaalu', "[sarcastic]Tara was doing maths homework. [joy]Her legs were doing a drum solo."),
    ('p1', 'pappu', "[shock]Ruko! Ruko! Stop! [scared]Lakshmi-ji is leaving!"),
    ('p2', 'pappu', "[sure]Pair mat hilao! Shaking legs means money runs away! [proud]Tested over generations!"),
    ('t1', 'tara', "[curious]Okay, Chacha. [question]How do we know?"),
    ('k1', 'kaalu', "[sarcastic]Uh-oh. She's going to make him count money. [joy]His favourite experiment."),
    ('k2', 'kaalu', "Two weeks. One week of non-stop leg shaking... [sarcastic]one week of statue mode."),
    ('k3', 'kaalu', "[surprised]Shop money? Basically the same. [sarcastic]Lakshmi-ji didn't even notice."),
    ('k4', 'kaalu', "What leg shaking really does: it burns a few extra calories. [sure]Scientists call fidgeting NEAT."),
    ('k5', 'kaalu', "[kind]And if legs feel crawly and won't stop, especially at night, doctors check for low iron. "
                    "[sure]That's restless legs syndrome."),
    ('d1', 'dadi', "[kind]Arre beta, in our time, everyone ate sitting on the floor. [sure]One jiggling leg shakes every plate."),
    ('d2', 'dadi', "[disappointed]It looked restless, rude, nervous. [sure]So the elders wanted it stopped."),
    ('k6', 'kaalu', "'Please sit still' doesn't scare a child. [shock]'Your family will go broke!' does."),
    ('k7', 'kaalu', "[sure]So the manners lesson got a money threat attached."),
    ('t2', 'tara', "[joy]Full marks! [sure]Shaking legs."),
    ('k8', 'kaalu', "[sarcastic]And Pappu Chacha, counting a full cash box..."),
    ('p3', 'pappu', "[disappointed]Hmm... [sure]Fine. But not at the dinner table!"),
    ('k9', 'kaalu', "[sure]Fair. Kaalu's Rule number thirteen. Good manners don't need scary stories."),
    ('k10', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

GOLD = (0.98, 0.86, 0.45)
GREEN = (0.6, 0.95, 0.6)
BLUE = (0.6, 0.85, 0.95)
RED = (1, 0.6, 0.5)
SEPIA = (1.1, 0.88, 0.64)


def sa(k, a, b=None):
    return smooth(k * 6 - a) if b is None else smooth(k * b - a)


def bounce(t, rate=13.0):
    """0..1 jiggle of a bouncing knee."""
    return abs(math.sin(t * rate))


# ---------------------------------------------------------------- prop: Pappu's steel cash box (galla)
def galla(ctx, x, y, sc=1.0, t=0.0, shake=0.0, full=0.5):
    """Open steel cash box sitting on the counter; coins hop when shake > 0, full = how many notes and coins."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    hop = shake * bounce(t) * 10
    ctx.translate(shake * math.sin(t * 40) * 3, -hop * 0.3)
    # lid, open and tipped back
    ctx.move_to(-120, -70); ctx.line_to(120, -70); ctx.line_to(105, -170); ctx.line_to(-105, -170); ctx.close_path()
    ctx.set_source(lin_grad(0, -170, 0, -70, [(0, '#3d6b55'), (1, '#2b5040')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    # box body
    ctx.rectangle(-130, -70, 260, 90)
    ctx.set_source(lin_grad(0, -70, 0, 20, [(0, '#4f8a6e'), (1, '#2f5c48')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(-20, -40, 40, 22); fill_stroke(ctx, '#d9c27a', 3, LINE)
    # notes and coins peeking over the rim
    r = _rng(31)
    for i in range(int(3 + 7 * full)):
        nx = -100 + i * 26 + r.uniform(-6, 6)
        ctx.save(); ctx.translate(nx, -72 - r.uniform(0, 18) * full); ctx.rotate(r.uniform(-0.3, 0.3))
        ctx.rectangle(-22, -14, 44, 26); fill_stroke(ctx, ['#9fd18a', '#f2b6c6', '#c8b6f2'][i % 3], 2.5, LINE)
        ctx.restore()
    for i in range(int(4 + 8 * full)):
        cx = -105 + i * 19 + r.uniform(-4, 4)
        jump = shake * abs(math.sin(t * 13 + i * 1.7)) * 26
        ellipse(ctx, cx, -78 - jump - r.uniform(0, 8), 13, 13)
        fill_stroke(ctx, '#f1c84a', 2.5, (0.45, 0.3, 0.05))
    ctx.restore()


PROPS['galla'] = galla


def jiggle_lines(x, y, t0=0.0, t1=99.0, sc=1.0):
    """Little comic motion marks next to a bouncing leg."""
    def fx(ctx, tl, tg, d):
        if not (t0 < tl < t1):
            return
        a = smooth((tl - t0) / 0.2) * (1 - smooth((tl - t1 + 0.2) / 0.2))
        for side in (-1, 1):
            for j in range(3):
                yy = y - 30 * sc + j * 28 * sc + (bounce(tg) - 0.5) * 12 * sc
                ctx.move_to(x + side * (70 + j * 6) * sc, yy)
                ctx.line_to(x + side * (110 + j * 6) * sc, yy - 6 * sc)
                setc(ctx, (0.2, 0.12, 0.08, 0.75 * a)); ctx.set_line_width(6 * sc); ctx.stroke()
    return fx


def both(*fns):
    def fx(ctx, tl, tg, d):
        for f in fns:
            f(ctx, tl, tg, d)
    return fx


# ---------------------------------------------------------------- set: under the counter (legs close-up)
def under(ctx, t, who='tara', amp=1.0, paw=0.0, **kw):
    """Low view under the shop counter: a stool and a pair of legs bouncing. amp 0 = statue mode."""
    ctx.rectangle(-400, -600, W + 800, H + 1200)
    ctx.set_source(lin_grad(0, 0, 0, H, [(0, '#3a2a22'), (0.75, '#5a4434'), (1, '#7a6250')])); ctx.paint()
    # back panel planks
    for i in range(7):
        ctx.rectangle(-40 + i * 170, 200, 6, 1250); setc(ctx, (0, 0, 0, 0.18)); ctx.fill()
    # floor tiles
    ctx.rectangle(-400, 1450, W + 800, 900)
    ctx.set_source(lin_grad(0, 1450, 0, 1920, [(0, '#b9a58a'), (1, '#d8c7a8')])); ctx.fill()
    for i in range(-3, 10):
        ctx.move_to(540 + (i - 3) * 60, 1450); ctx.line_to(540 + (i - 3) * 260, 1920)
        setc(ctx, (0, 0, 0, 0.12)); ctx.set_line_width(3); ctx.stroke()
    # counter top underside across the top
    ctx.rectangle(-400, -600, W + 800, 860)
    ctx.set_source(lin_grad(0, 0, 0, 260, [(0, '#c98e52'), (1, '#8a5a30')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(6); ctx.stroke()
    P = PEOPLE[who]
    kid = P.get('kid')
    cx = 540
    b = amp * bounce(t, 13.0 if kid else 10.5)
    # stool (wooden, round seat) or crate for Pappu
    if kid:
        for dx in (-150, 150):
            ctx.move_to(cx + dx * 0.7, 820); ctx.line_to(cx + dx, 1470)
            setc(ctx, '#7a4e28'); ctx.set_line_width(26); ctx.stroke()
        ellipse(ctx, cx, 800, 230, 50); fill_stroke(ctx, '#c98e52', 6, LINE)
    else:
        ctx.rectangle(cx - 260, 860, 520, 600); fill_stroke(ctx, '#a8783e', 6, LINE)
        for j in range(4):
            ctx.rectangle(cx - 260, 900 + j * 140, 520, 16); setc(ctx, (0, 0, 0, 0.18)); ctx.fill()
        _text(ctx, 'SUGAR 50 KG', cx, 1200, 54, '#5a3a1a')
    # clothes over the thighs (tunic hem for Tara, trouser for Pappu)
    top_y = 700 if kid else 760
    w = 120 if kid else 170
    for side in (-1, 1):
        hx = cx + side * (95 if kid else 130)
        knee = (hx + side * 6, top_y + 170 - b * 40)
        foot = (hx + side * 14, 1430 - b * 18)
        lw = 7
        _stroke_limb(ctx, [(hx, top_y), ((hx + knee[0]) / 2, (top_y + knee[1]) / 2), knee], w, P['bottom'], lw)
        _stroke_limb(ctx, [knee, ((knee[0] + foot[0]) / 2, (knee[1] + foot[1]) / 2), foot], w * 0.86, P['bottom'], lw)
        if kid:   # bare ankles
            ctx.rectangle(foot[0] - w * 0.3, foot[1] - 70, w * 0.6, 60); fill_stroke(ctx, P['skin'], 4, LINE)
        # shoe: heel lifts with the bounce (toe pivot)
        ctx.save(); ctx.translate(foot[0] + side * 12, foot[1] + 10); ctx.rotate(-side * 0.04 - b * 0.12 * side)
        ellipse(ctx, 0, 0, w * 0.95, w * 0.42); fill_stroke(ctx, P['shoe'], 6, LINE)
        if P.get('shoe2') != P['shoe']:
            ellipse(ctx, 0, 14, w * 0.9, w * 0.14); setc(ctx, P['shoe2']); ctx.fill()
        ctx.restore()
        # floor shadow
        ellipse(ctx, foot[0] + side * 12, 1480, w * 1.1, 18); setc(ctx, (0, 0, 0, 0.18 * (1 - b * 0.4))); ctx.fill()
    if kid:   # tunic hem over the top of the thighs
        ctx.move_to(cx - 270, 520); ctx.line_to(cx + 270, 520); ctx.line_to(cx + 290, 740)
        ctx.curve_to(cx + 100, 770 - b * 20, cx - 100, 770 - b * 20, cx - 290, 740); ctx.close_path()
        ctx.set_source(lin_grad(0, 520, 0, 760, [(0, P['top']), (1, P['top_shade'])])); ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(6); ctx.stroke()
        for i in range(6):
            ellipse(ctx, cx - 220 + i * 88, 690, 14, 14); setc(ctx, P['top_print']); ctx.fill()
    else:
        ctx.rectangle(cx - 300, 560, 600, 210)
        ctx.set_source(lin_grad(0, 560, 0, 770, [(0, P['bottom']), (1, P['bottom_shade'])])); ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(6); ctx.stroke()
    # motion marks
    if amp > 0.05:
        for side in (-1, 1):
            for j in range(3):
                yy = 1000 + j * 60 - b * 20
                x0 = cx + side * (260 if kid else 330)
                ctx.move_to(x0, yy); ctx.line_to(x0 + side * 70, yy - 10)
                setc(ctx, (1, 0.95, 0.8, 0.8 * amp)); ctx.set_line_width(8); ctx.stroke()
    # Kaalu's paw tapping in rhythm (punchline)
    if paw > 0:
        px = 930; py = 1440 - bounce(t, 10.5) * 40 * paw
        ellipse(ctx, px, py, 60, 34); fill_stroke(ctx, '#1d1b22', 6, LINE)
        for j in (-1, 0, 1):
            ellipse(ctx, px + j * 26, py + 14, 10, 7); setc(ctx, '#e7a3b0'); ctx.fill()
        ctx.rectangle(px - 46, py - 400, 92, 400); setc(ctx, '#1d1b22'); ctx.fill()
        ctx.move_to(px - 46, py - 400); ctx.line_to(px - 46, py); ctx.move_to(px + 46, py - 400); ctx.line_to(px + 46, py)
        setc(ctx, LINE); ctx.set_line_width(6); ctx.stroke()


# ---------------------------------------------------------------- set: the old floor feast (sepia flashback)
def feast(ctx, t, **kw):
    _plaster(ctx, -300, -400, W + 300, 1250, '#e2c79a', seed=13, blot=0.06)
    # wooden doorway and a lamp niche
    ctx.rectangle(700, 380, 280, 870); fill_stroke(ctx, '#7a4e28', 6, LINE)
    ctx.rectangle(730, 410, 220, 840); setc(ctx, '#3a2a22'); ctx.fill()
    ctx.move_to(120, 700); ctx.line_to(120, 560); ctx.curve_to(120, 480, 280, 480, 280, 560); ctx.line_to(280, 700)
    ctx.close_path(); setc(ctx, '#a88456'); ctx.fill()
    ellipse(ctx, 200, 680, 34, 10); setc(ctx, '#b0703a'); ctx.fill()
    fl = 1 + 0.12 * math.sin(t * 9)
    ellipse(ctx, 200, 650 - 6 * fl, 10, 20 * fl); setc(ctx, '#ffd27a'); ctx.fill()
    # floor and the long durrie
    ctx.rectangle(-300, 1250, W + 600, 1200)
    ctx.set_source(lin_grad(0, 1250, 0, 1920, [(0, '#b48a5a'), (1, '#d0aa78')])); ctx.fill()
    ctx.rectangle(-100, 1450, W + 200, 300); setc(ctx, '#a83a32'); ctx.fill()
    for j in range(5):
        ctx.rectangle(-100, 1470 + j * 60, W + 200, 14); setc(ctx, '#e0b040' if j % 2 else '#2e5f9a'); ctx.fill()


def feast_front(ctx, t, spill=0.0, rattle=1.0, **kw):
    """Low wooden table (chowki) with thalis in front of the diners; the plates rattle, and dal spills at spill=1."""
    for x0 in (60, 560):
        ctx.rectangle(x0, 1560, 460, 70); fill_stroke(ctx, '#8a5a30', 6, LINE)
        for dx in (20, 410):
            ctx.rectangle(x0 + dx, 1630, 30, 90); fill_stroke(ctx, '#6a4224', 5, LINE)
    for i, (px, ph) in enumerate(((290, 0.0), (790, 1.3))):
        jig = rattle * abs(math.sin(t * 13 + ph))
        y = 1540 - jig * (14 if i == 1 else 6)
        ellipse(ctx, px, y, 170, 40); fill_stroke(ctx, '#d6d9dd', 5, LINE)
        ellipse(ctx, px, y - 4, 140, 30); setc(ctx, '#c4c8ce'); ctx.fill()
        # roti, rice and a katori of dal
        ellipse(ctx, px - 70, y - 10, 50, 18); fill_stroke(ctx, '#e8c27a', 3, LINE)
        ellipse(ctx, px + 10, y - 10, 40, 16); setc(ctx, '#f6f2e8'); ctx.fill()
        tip = spill * (0.5 if i == 1 else 0)
        ctx.save(); ctx.translate(px + 85, y - 18); ctx.rotate(tip)
        ctx.rectangle(-36, -26, 72, 34); fill_stroke(ctx, '#b8bcc2', 4, LINE)
        ellipse(ctx, 0, -26, 36, 10); setc(ctx, '#e3a83a'); ctx.fill()
        ctx.restore()
        if i == 1 and spill > 0:
            ellipse(ctx, px + 130 + 40 * spill, 1560 + 20 * spill, 30 + 90 * spill, 10 + 20 * spill)
            setc(ctx, (0.89, 0.66, 0.23, 0.95)); ctx.fill()
        if rattle > 0.1:   # motion ticks
            for side in (-1, 1):
                ctx.move_to(px + side * 190, y - 20); ctx.line_to(px + side * 220, y - 34)
                setc(ctx, (0.2, 0.12, 0.08, 0.6 * rattle)); ctx.set_line_width(5); ctx.stroke()


scisets.SETS.update(under=(under, None), feast=(feast, feast_front))


# ---------------------------------------------------------------- Kaalu's Lab boards
def _leg_icon(ctx, x, y, sc, a, col=CHALK, wob=0.0):
    chalk_line(ctx, [(x - 30 * sc, y - 60 * sc), (x - 30 * sc, y), (x + 20 * sc, y + 10 * sc - wob),
                     (x + 20 * sc, y + 90 * sc - wob), (x + 45 * sc, y + 90 * sc - wob)], a, 6, col)


def board_weeks(ctx, t, k):
    """Two weeks of shop takings: shaking week vs statue week, bars nearly identical."""
    ctext(ctx, 'THE 2-WEEK TEST', 540, 420, 64, sa(k, 0))
    a = sa(k, 0.5)
    chalk_line(ctx, [(140, 1250), (940, 1250)], a, 6)
    # week A
    b = sa(k, 0.8)
    ctext(ctx, 'WEEK A', 330, 560, 50, b, col=GOLD)
    _leg_icon(ctx, 330, 640, 1.0, b, GOLD, wob=bounce(t) * 18)
    ctext(ctx, 'legs: SHAKING', 330, 820, 40, b, col=GOLD)
    ha = 360 * sa(k, 2.0)
    ctx.rectangle(240, 1250 - ha, 180, ha); setc(ctx, GOLD + (0.35 * b,)); ctx.fill()
    chalk_line(ctx, [(240, 1250), (240, 1250 - ha), (420, 1250 - ha), (420, 1250)], b, 6, GOLD)
    ctext(ctx, '₹ 8,420', 330, 1320, 50, sa(k, 2.6), col=GOLD)
    # week B
    c = sa(k, 1.4)
    ctext(ctx, 'WEEK B', 750, 560, 50, c, col=BLUE)
    _leg_icon(ctx, 750, 640, 1.0, c, BLUE)
    ctext(ctx, 'legs: STATUE', 750, 820, 40, c, col=BLUE)
    hb = 356 * sa(k, 3.0)
    ctx.rectangle(660, 1250 - hb, 180, hb); setc(ctx, BLUE + (0.35 * c,)); ctx.fill()
    chalk_line(ctx, [(660, 1250), (660, 1250 - hb), (840, 1250 - hb), (840, 1250)], c, 6, BLUE)
    ctext(ctx, '₹ 8,390', 750, 1320, 50, sa(k, 3.4), col=BLUE)
    ctext(ctx, 'WEEK A ≈ WEEK B', 540, 1460, 70, sa(k, 4.2), col=GREEN)
    ctext(ctx, '(Lakshmi-ji didn\'t notice)', 540, 1540, 42, sa(k, 4.9))


def board_neat(ctx, t, k):
    """Fidgeting burns energy (NEAT); crawly legs at night -> check iron."""
    ctext(ctx, 'WHAT SHAKING REALLY DOES', 540, 420, 56, sa(k, 0))
    a = sa(k, 0.4)
    wob = bounce(t) * 30
    chalk_line(ctx, [(220, 560), (220, 760), (330, 790 - wob), (330, 1000 - wob), (400, 1000 - wob)], a, 9, CHALK)
    # little flames along the leg
    f = sa(k, 1.2)
    for j, (fx_, fy) in enumerate(((180, 640), (270, 760), (370, 880))):
        h = 40 + 14 * math.sin(t * 10 + j)
        ctx.move_to(fx_ - 18, fy); ctx.curve_to(fx_ - 20, fy - h * 0.6, fx_, fy - h * 0.7, fx_, fy - h)
        ctx.curve_to(fx_, fy - h * 0.7, fx_ + 20, fy - h * 0.6, fx_ + 18, fy); ctx.close_path()
        setc(ctx, (1, 0.6, 0.3, 0.85 * f)); ctx.fill()
    ctext(ctx, 'fidget = calories', 700, 680, 54, sa(k, 1.6), col=GOLD)
    ctext(ctx, 'scientists call it', 700, 780, 42, sa(k, 2.0))
    ctext(ctx, 'NEAT', 700, 880, 90, sa(k, 2.2), col=GREEN)
    # iron box
    b = sa(k, 3.2)
    chalk_line(ctx, [(140, 1110), (940, 1110), (940, 1520), (140, 1520), (140, 1110)], b, 6, RED)
    ctext(ctx, 'Legs crawly? Worse at night?', 540, 1200, 48, b, col=RED)
    ctext(ctx, 'Restless legs syndrome', 540, 1290, 50, sa(k, 3.8))
    ctext(ctx, 'Doctor checks IRON (Fe)', 540, 1420, 58, sa(k, 4.4), col=GOLD)


def board_threat(ctx, t, k):
    """'Please sit still' (tiny) vs 'Your family will go broke!' (huge)."""
    ctext(ctx, 'WHICH ONE SCARES A CHILD?', 540, 420, 54, sa(k, 0))
    a = sa(k, 0.5)
    ctext(ctx, '"Please sit still."', 540, 600, 44, a, col=BLUE)
    ctext(ctx, 'child: "Meh."', 540, 680, 40, sa(k, 1.0))
    b = sa(k, 1.6)
    sh = math.sin(t * 30) * 4 * b
    ctext(ctx, '"YOUR FAMILY', 540 + sh, 880, 76, b, col=RED)
    ctext(ctx, 'WILL GO BROKE!"', 540 - sh, 975, 76, b, col=RED)
    ctext(ctx, 'child: "!!!"', 540, 1060, 46, sa(k, 2.2))
    c = sa(k, 3.0)
    chalk_line(ctx, [(240, 1200), (840, 1200)], c, 5)
    ctext(ctx, 'manners lesson', 540, 1290, 52, c, col=GREEN)
    ctext(ctx, '+ money threat', 540, 1370, 52, sa(k, 3.6), col=GOLD)
    ctext(ctx, '= superstition', 540, 1470, 64, sa(k, 4.4), col=RED)


scisets.BOARDS.update(weeks=board_weeks, neat=board_neat, threat=board_threat)


# ---------------------------------------------------------------- props drawn in shots
def report(ctx, x, y, a=1.0, rot=-0.08):
    """Tara's homework sheet with a big 10/10."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.rectangle(-120, -150, 240, 300); fill_stroke(ctx, '#fffaf0', 5, LINE)
    for j in range(6):
        ctx.move_to(-95, -90 + j * 34); ctx.line_to(60, -90 + j * 34)
        setc(ctx, (0.3, 0.4, 0.7, 0.5)); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(40, 60, 70, 0, 2 * math.pi); setc(ctx, (0.85, 0.15, 0.12, 0.9 * a)); ctx.set_line_width(6); ctx.stroke()
    _text(ctx, '10/10', 40, 80, 50, '#d42a20', alpha=a)
    ctx.restore()


FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
K_COUNTER = lambda at=(900, 1330), **k: Actor('kaalu', 'sit', at=at, scale=0.72, **k)
TARA_SIT = (330, 1730)      # Tara sitting behind the counter on her stool (lower body hidden by the counter)
JIG = lambda amp: (lambda tl, d: amp * 0.035 * bounce(tl))


def tara_sit(amp=1.0, **kw):
    kw.setdefault('arms', 'book')
    kw.setdefault('book', True)
    return Actor('tara', 'sit', at=TARA_SIT, scale=1.0, jump=JIG(amp) if amp else 0.0, **kw)


# ---- title: the store, Tara at the counter with her homework, legs already bouncing
EP.shot('title', dur=6.6, set='store', cam=move((540, 1100, 1.0), (520, 1160, 1.1)), music='intro',
        sfx=[(0.3, 'birds'), (2.0, 'rattle3')],
        props_front=[('galla', 700, 1330, 0.9, {'shake': 1.0})],
        actors=[tara_sit(expr='thinking', look=(0.2, 0.6)), K_COUNTER(eye=0.6, smile=0.3, look=(-0.6, 0))])

# ---- under the counter: the drum solo
EP.shot('legs', lines=['k0'], pre=0.3, post=0.4, set='under', cam=fixed(540, 960, 1.0), music='playful',
        sfx=[(0.1, 'rattle3'), (2.8, 'rattle3')])

# ---- Pappu dives across the counter
EP.shot('dive', lines=['p1'], pre=0.5, post=0.7, set='store', music='tension',
        cam=move((480, 1120, 1.15), (440, 1140, 1.35), shake=lambda tl, d: 0.5 if 0.5 < tl < 1.1 else 0),
        sfx=[(0.0, 'rattle'), (0.5, 'boing')],
        props_front=[('galla', 700, 1330, 0.9, {'shake': lambda tl, d: 1.0 if tl < 0.6 else 0.0})],
        fx=jiggle_lines(330, 1300, 0.0, 0.6),
        actors=[Actor('pappu', 'stand', at=(640, 1700),
                      scale=1.0, lean=lambda tl, d: -0.32 * smooth((tl - 0.2) / 0.4), arms=lambda tl, d: 'up' if tl < 0.4 else 'give',
                      expr='shock', sweat=1.0, look=(-0.8, 0.4), jump=lambda tl, d: 0.25 if 0.2 < tl < 0.6 else 0),
                tara_sit(amp=0, expr='shock', look=(0.6, -0.2), arms='book'),
                K_COUNTER(eye=0.7, smile=0.2, look=(-0.8, 0))])

# ---- the belief: Pappu hugs the cash box, Tara raises an eyebrow
EP.shot('belief', lines=['p2', 't1', 'k1'], pre=0.4, post=0.8, set='store', music='reveal',
        cam=move((520, 1150, 1.08), (500, 1180, 1.2)), sfx=[(0.3, 'pop')],
        props_front=[('galla', 640, 1330, 0.9, {'shake': 0.0})],
        actors=[Actor('pappu', 'stand', at=(660, 1700), scale=1.0, arms='grip', look=(-0.6, 0.3), turn=-0.3,
                      expr=lambda tl, d: 'worried' if tl < 2.2 else 'proud'),
                tara_sit(amp=0, expr='curious', look=(0.7, -0.2), tilt=0.06, arms='book_point'),
                K_COUNTER(at=(940, 1330), eye=0.75, smile=0.55, look=(-0.6, 0.2))])

# ---- Kaalu's Lab
EP.shot('lab_weeks', lines=['k2', 'k3'], pre=1.0, post=1.2, board='weeks', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_neat', lines=['k4', 'k5'], pre=0.4, post=1.2, board='neat', k=FILL, sfx=[(0.5, 'chalk'), (3.0, 'ting')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi, then the sepia floor feast
EP.shot('dadi', lines=['d1'], pre=0.6, post=0.4, set='courtyard', music='calm', fade=True,
        cam=move((440, 1250, 1.1), (420, 1230, 1.25)),
        props_front=[('charpai', 400, 1500, 1.0)],
        actors=[Actor('dadi', 'sit', at=(400, 1816), scale=1.0, arms='grip', expr='kind', look=(0.5, -0.1), turn=0.25),
                Actor('tara', 'stand', at=(800, 1880), scale=0.95, arms='book', book=True, expr='curious', look=(-0.8, -0.3),
                      turn=-0.3)])
EP.shot('feast', lines=['d2'], pre=0.6, post=0.8, set='feast', tint=SEPIA, card='Long ago...', music='tension',
        cam=move((540, 1250, 1.05), (560, 1300, 1.15)), sfx=[(0.2, 'rattle3'), (2.6, 'boing')],
        spill=lambda tl, d: smooth((tl - 2.4) / 0.5), rattle=lambda tl, d: 1.0 if tl < 2.8 else 0.0,
        actors=[Actor('elder', 'sit', at=(290, 1900), scale=1.0, arms='grip', look=(0.8, 0.0), turn=0.3,
                      expr=lambda tl, d: 'tense' if tl < 2.6 else 'angry', talk=False),
                Actor('boy', 'sit', at=(790, 1860), scale=0.95, arms='grip', look=(0.0, 0.4), talk=False,
                      jump=lambda tl, d: 0.03 * bounce(tl) if tl < 2.8 else 0.0,
                      expr=lambda tl, d: 'happy' if tl < 2.6 else 'shock')])
EP.shot('lab_threat', lines=['k6', 'k7'], pre=0.5, post=1.2, board='threat', k=FILL, flash=0.3, music='playful',
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- punchline: full marks, then Pappu's own leg starts jiggling over a full cash box
EP.shot('marks', lines=['t2'], pre=0.4, post=0.6, set='store', music='finale',
        cam=move((420, 1180, 1.15), (400, 1160, 1.28)), sfx=[(0.2, 'stamp'), (0.6, 'rattle')],
        fx=both(lambda ctx, tl, tg, d: report(ctx, 590, 1160, smooth((tl - 0.2) / 0.3)), jiggle_lines(330, 1300)),
        actors=[tara_sit(expr='joy', arms='cheer', book=False, look=(0.3, -0.2)),
                K_COUNTER(eye=0.7, smile=0.6, look=(-0.8, -0.2))])
EP.shot('count', lines=['k8'], pre=0.3, post=0.4, set='store', music='finale',
        cam=move((620, 1180, 1.15), (640, 1200, 1.3)), sfx=[(0.6, 'rattle3')],
        props_front=[('galla', 640, 1330, 0.9, {'shake': lambda tl, d: smooth((tl - 0.6) / 0.4), 'full': 1.0})],
        actors=[Actor('pappu', 'stand', at=(660, 1700), scale=1.0, hold='files', arms=((0.12, 0.08), (0.9, -0.9)),
                      expr='thinking', look=(-0.2, 0.6), shake=lambda tl, d: 0.25 * smooth((tl - 0.6) / 0.4)),
                K_COUNTER(at=(940, 1330), eye=0.8, smile=0.6, look=(-0.7, 0.2))])
EP.shot('legs2', lines=['p3'], pre=0.3, post=0.6, set='under', who='pappu', paw=1.0,
        cam=fixed(540, 960, 1.0), music='finale', sfx=[(0.0, 'rattle3'), (2.8, 'rattle')])

# ---- Kaalu's Rule
EP.shot('end', lines=['k9', 'k10'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
