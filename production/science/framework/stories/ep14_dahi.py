"""The Ways of Superstitions, Season 2, Episode 14: Dahi-Cheeni Before the Exam (curd and sugar for exam luck).

Self-contained: the study-room set, curd pots, the school-cap flashback, three Lab boards, SFX and new Hindi words
are registered from this file, so the shared framework stays untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, hindi, score
from wos.scisets import chalk_line, ctext, CHALK, _rng, _text
from wos.sets import PROPS
from wos.people import PEOPLE, PAPPU, TARA

hindi.WORDS.update({'cheeni': 'चीनी', 'amma': 'अम्मा', 'kilo': 'किलो', 'shagun': 'शगुन', 'beta': 'बेटा'})
hindi.EDGE.update({'dahi': 'Duh-hee', 'cheeni': 'Chee-nee'})

EP = Episode(
    id='wos14', title='Dahi-Cheeni Before the Exam', subtitle='The Ways of Superstitions · Episode 14',
    nugget="A ritual can calm you. Only practice can teach you.",
    nugget_sub="Kaalu's Rule #14. Keep the spoon, keep the practice papers.",
    source='', tod='morning', rain=False, seed=24,
    quotes=[("A short ritual before a stressful task lowered anxiety and improved performance in experiments.",
             "Brooks et al., Organizational Behavior and Human Decision Processes, 2016"),
            ("Students who tested themselves remembered far more a week later than students who only re-read.",
             "Roediger & Karpicke, Psychological Science, 2006: the testing effect")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('k0', 'kaalu', "[sarcastic]The night before Tara's maths olympiad. [neutral]Pappu Chacha went shopping."),
    ('p1', 'pappu', "[excited]Five kilo dahi! [joy]Our Tara will top the whole country!"),
    ('k1', 'kaalu', "[small]Help."),
    ('p2', 'pappu', "[sure]Dahi-cheeni before the exam... guaranteed success! [joy]I passed tenth class like that!"),
    ('d1', 'dadi', "[sarcastic]Third division."),
    ('p3', 'pappu', "[upset]Arre, Amma!"),
    ('t1', 'tara', "[curious]Chacha... the dahi, the cheeni, or the studying? [question]How do we know which part works?"),
    ('k2', 'kaalu', "[excited]Let's split the ritual into three."),
    ('k3', 'kaalu', "Cheeni. Sugar gives the brain quick fuel. [sarcastic]Nice. But a normal breakfast does that too."),
    ('k4', 'kaalu', "Dahi. Light and cooling. [kind]Kind to a nervous stomach."),
    ('k5', 'kaalu', "And the ritual itself? [surprised]Studies show a small routine before a big moment can calm your nerves. "
                    "[sure]So yes, it can help you feel ready."),
    ('k6', 'kaalu', "But the marks come from here. Practice papers... sleep... and testing yourself."),
    ('k7', 'kaalu', "[sarcastic]Dahi can't learn algebra for you."),
    ('d2', 'dadi', "[kind]Sweet things are for good beginnings, beta. [sure]When I gave it, it really meant... I'm with you. Go well."),
    ('k8', 'kaalu', "Every culture has its luck-snacks. Some eat noodles, some a sweet... [sarcastic]some don't change their socks."),
    ('k9', 'kaalu', "[kind]The love is real. [sure]The magic is the student."),
    ('t2', 'tara', "[joy]Just one spoon, Dadi! [excited]Bye!"),
    ('k10', 'kaalu', "[sarcastic]Result day."),
    ('t3', 'tara', "[excited]Gold medal! [joy]Thank you, practice papers!"),
    ('p4', 'pappu', "[upset]And dahi!"),
    ('k11', 'kaalu', "[sarcastic]Four and a half kilos to go."),
    ('k12', 'kaalu', "Kaalu's Rule number fourteen. A ritual can calm you. [sure]Only practice can teach you."),
    ('k13', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

WARM = (1.03, 0.97, 0.88)          # study room under the desk lamp at night
SEPIA = (1.1, 0.88, 0.64)          # Dadi's memory
GOLD = (0.98, 0.86, 0.45)
GREEN = (0.6, 0.95, 0.6)
BLUE = (0.6, 0.85, 0.95)
RED = (1, 0.6, 0.5)
PINK = (1.0, 0.72, 0.82)

# ---------------------------------------------------------------- young Pappu (school uniform) for the flashback
PEOPLE['pappu_kid'] = dict(TARA, name='pappu_kid', style='bald', ribbon=None, lashes=False, mustache=False,
                           skin=PAPPU['skin'], skin_shade=PAPPU['skin_shade'], skin_light=PAPPU['skin_light'],
                           blush=PAPPU['blush'], iris=PAPPU['iris'], brow=PAPPU['brow'], eye_size=1.15,
                           top='#f4f4ee', top_shade='#d6d6cc', top_print='#d6d6cc', top_len=0.45,
                           bottom='#2c3e6e', bottom_shade='#1f2d52', shoe='#2a1a12', shoe2='#2a1a12')
CAST['pappu_kid'] = dict(CAST['tara'], voice='pappu', sub=CAST['pappu']['sub'])

# ---------------------------------------------------------------- new SFX: clay pots clattering, a soft spoon clink
_sfx_orig = score.Mix.sfx_at


def _sfx(self, t, name):
    r = self.rng
    SR = score.SR
    if name == 'pots':       # a tower of clay pots toppling: a run of hollow knocks
        for k in range(7):
            m = int(0.22 * SR); tm = np.arange(m) / SR
            f = r.uniform(240, 420)
            s = np.sin(2 * np.pi * f * tm) * np.exp(-tm * 28) + 0.5 * score.lp(r.standard_normal(m), 1800) * np.exp(-tm * 45)
            self.add(self.sfx, t + k * 0.09 + r.uniform(0, 0.04), s, 0.3)
    elif name == 'clink':    # steel spoon on a bowl
        m = int(0.6 * SR); tm = np.arange(m) / SR
        s = (np.sin(2 * np.pi * 2350 * tm) + 0.6 * np.sin(2 * np.pi * 3710 * tm)) * np.exp(-tm * 9)
        self.add(self.sfx, t, s, 0.07)
    else:
        _sfx_orig(self, t, name)


score.Mix.sfx_at = _sfx


# ================================================================ props
def dahi_pot(ctx, x, y, s=1.0, t=0.0, rot=0.0):
    """A clay kulhad of set curd; (x, y) = bottom centre."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-46, -80); ctx.curve_to(-58, -40, -40, 0, -30, 0); ctx.line_to(30, 0); ctx.curve_to(40, 0, 58, -40, 46, -80)
    ctx.close_path()
    ctx.set_source(lin_grad(-50, 0, 50, 0, [(0, '#8e3f1e'), (0.35, '#c8673a'), (1, '#7a3317')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ellipse(ctx, 0, -80, 48, 13)
    fill_stroke(ctx, '#fbf7ee', 4, LINE)
    ellipse(ctx, -12, -83, 14, 4); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()
    ctx.move_to(-44, -60); ctx.curve_to(-20, -52, 20, -52, 44, -60)
    setc(ctx, (0.45, 0.18, 0.08, 0.6)); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()


def dahi_bowl(ctx, x, y, s=1.0, t=0.0, spoon=1.0):
    """A small steel katori of dahi-cheeni with a spoon; sugar crystals sparkle."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-55, -34); ctx.curve_to(-50, 4, 50, 4, 55, -34); ctx.close_path()
    ctx.set_source(lin_grad(-55, 0, 55, 0, [(0, '#8a9096'), (0.3, '#f2f4f6'), (0.55, '#b8bec4'), (1, '#6c7278')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(3.5); ctx.stroke()
    ellipse(ctx, 0, -34, 55, 13); fill_stroke(ctx, '#fbf8f0', 3.5, LINE)
    for i in range(9):
        a = 0.5 + 0.5 * math.sin(t * 5 + i * 1.7)
        ctx.rectangle(-34 + i * 8, -38 + (i % 3) * 3, 4, 4); setc(ctx, (1, 1, 1, 0.5 + 0.5 * a)); ctx.fill()
    if spoon > 0.5:
        ctx.move_to(15, -40); ctx.line_to(70, -110)
        setc(ctx, '#c9ced4'); ctx.set_line_width(9); ctx.stroke()
        ctx.move_to(15, -40); ctx.line_to(70, -110)
        setc(ctx, LINE); ctx.set_line_width(2); ctx.stroke()
    ctx.restore()


def certificate(ctx, x, y, s=1.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.04)
    ctx.rectangle(-150, -105, 300, 210)
    fill_stroke(ctx, '#fff8e2', 5, LINE)
    ctx.rectangle(-136, -91, 272, 182); setc(ctx, '#c9a032'); ctx.set_line_width(4); ctx.stroke()
    _text(ctx, 'MATHS', 0, -45, 34, '#7a2a1a')
    _text(ctx, 'OLYMPIAD', 0, -8, 34, '#7a2a1a')
    _text(ctx, 'FIRST', 0, 40, 30, '#2a5e88')
    for dx in (-110, 110):
        ctx.arc(dx, 62, 18, 0, 2 * math.pi); fill_stroke(ctx, '#d64535', 3, LINE)
    ctx.restore()


def medal(ctx, x, y, s=1.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    poly(ctx, [(-28, -120), (-6, -120), (10, -20), (-12, -20)]); fill_stroke(ctx, '#d64535', 3, LINE)
    poly(ctx, [(28, -120), (6, -120), (-10, -20), (12, -20)]); fill_stroke(ctx, '#2a5e88', 3, LINE)
    ctx.set_source(rad_grad(-10, -10, 4, 50, [(0, '#fff3a8'), (0.6, '#f0c040'), (1, '#b9861c')]))
    ctx.arc(0, 10, 42, 0, 2 * math.pi); ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    _text(ctx, '1', 0, 24, 40, '#8a5a10')
    g = 0.5 + 0.5 * math.sin(t * 6)
    ctx.set_source(rad_grad(0, 10, 10, 120, [(0, (1, 0.95, 0.6, 0.35 * g)), (1, (1, 0.9, 0.5, 0))]))
    ctx.arc(0, 10, 120, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


PROPS['dahi'] = lambda ctx, x, y, s=1.0, t=0.0, rot=0.0: dahi_pot(ctx, x, y, s, t, rot)
PROPS['katori'] = lambda ctx, x, y, s=1.0, t=0.0, spoon=1.0: dahi_bowl(ctx, x, y, s, t, spoon)
PROPS['cert'] = certificate
PROPS['medal'] = medal


# ================================================================ set: Tara's study room (night, lamp on)
def study(ctx, t, night=1.0, lamp=1.0, **kw):
    n = night
    ctx.rectangle(-400, -600, W + 800, 2100)
    ctx.set_source(lin_grad(0, 0, 0, 1500, [(0, mix('#f1e4c6', '#4a4766', n)), (1, mix('#e5d0a6', '#5a5070', n))]))
    ctx.fill()
    r = _rng(114)
    for _ in range(40):
        x, y = r.uniform(-200, W + 200), r.uniform(-100, 1450)
        ctx.set_source(rad_grad(x, y, 1, r.uniform(40, 140), [(0, (0, 0, 0, 0.035)), (1, (0, 0, 0, 0))]))
        ctx.paint()
    ctx.rectangle(-400, 1480, W + 800, 30); setc(ctx, mix('#b08660', '#4a3a50', n)); ctx.fill()
    ctx.rectangle(-400, 1510, W + 800, 1000)
    ctx.set_source(lin_grad(0, 1510, 0, 2000, [(0, mix('#d9c3a0', '#4e4660', n)), (1, mix('#c8ad86', '#3a344e', n))]))
    ctx.fill()
    setc(ctx, (0, 0, 0, 0.12)); ctx.set_line_width(3)
    for k in range(-6, 14):
        ctx.move_to(540 + k * 120 - 300, 1510); ctx.line_to(540 + (k - 4.5) * 300, 2100)
    for y in (1570, 1660, 1780, 1940):
        ctx.move_to(-400, y); ctx.line_to(W + 400, y)
    ctx.stroke()
    # window (right) with night sky and a grille
    wx0, wy0, wx1, wy1 = 700, 470, 980, 820
    ctx.rectangle(wx0, wy0, wx1 - wx0, wy1 - wy0)
    ctx.set_source(lin_grad(0, wy0, 0, wy1, [(0, mix('#8cc3ec', '#0b1230', n)), (1, mix('#fff1cf', '#2a3266', n))]))
    ctx.fill()
    if n > 0.5:
        for k in range(10):
            ellipse(ctx, wx0 + 20 + (k * 53) % 250, wy0 + 20 + (k * 89) % 300, 2.5, 2.5)
            setc(ctx, (1, 1, 0.9, 0.5 + 0.4 * math.sin(t * 3 + k))); ctx.fill()
    setc(ctx, LINE); ctx.set_line_width(5)
    for k in range(1, 4):
        ctx.move_to(wx0 + k * (wx1 - wx0) / 4, wy0); ctx.line_to(wx0 + k * (wx1 - wx0) / 4, wy1)
    ctx.move_to(wx0, (wy0 + wy1) / 2); ctx.line_to(wx1, (wy0 + wy1) / 2); ctx.stroke()
    ctx.rectangle(wx0, wy0, wx1 - wx0, wy1 - wy0); setc(ctx, mix('#8a5a2e', '#3a2a3a', n * 0.6)); ctx.set_line_width(18); ctx.stroke()
    # poster: OLYMPIAD TOMORROW, and a wall calendar with a red circle
    ctx.save(); ctx.translate(330, 620); ctx.rotate(-0.04)
    ctx.rectangle(-190, -110, 380, 220); fill_stroke(ctx, mix('#fbf6e8', '#b0aac0', n * 0.5), 3, LINE)
    _text(ctx, 'MATHS', 0, -40, 52, (0.75, 0.12, 0.12), font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    _text(ctx, 'OLYMPIAD', 0, 15, 52, (0.75, 0.12, 0.12), font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    _text(ctx, 'TOMORROW!', 0, 75, 44, (0.15, 0.3, 0.6), font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    for dx in (-180, 180):
        ctx.rectangle(dx - 18, -120, 36, 16); setc(ctx, (0.9, 0.85, 0.6, 0.8)); ctx.fill()
    ctx.restore()
    # bookshelf (left, high)
    ctx.rectangle(80, 880, 380, 24); fill_stroke(ctx, mix('#a26a36', '#5a3a48', n * 0.6), 4, LINE)
    cols = ['#d64535', '#2a5e88', '#f0b030', '#3f8f5a', '#8a4ab0', '#e07030', '#2a8f8a']
    x = 100
    for i in range(10):
        w = 26 + (i * 7) % 14
        h = 120 + (i * 37) % 50
        ctx.rectangle(x, 880 - h, w, h); fill_stroke(ctx, mix(cols[i % 7], '#3a3450', n * 0.35), 3, LINE)
        x += w + 4
    # desk lamp glow
    if lamp > 0.01:
        ctx.set_source(rad_grad(620, 1180, 10, 900, [(0, (1, 0.85, 0.5, 0.42 * lamp * n)), (1, (1, 0.8, 0.4, 0))]))
        ctx.paint()


def study_front(ctx, t, night=1.0, lamp=1.0, **kw):
    """Tara's desk in front of her chair: books, practice papers, the lamp."""
    n = night
    ctx.rectangle(330, 1330, 640, 34)
    ctx.set_source(lin_grad(0, 1330, 0, 1364, [(0, mix('#c08a50', '#7a5a50', n * 0.5)), (1, mix('#8a5a2e', '#5a3a38', n * 0.5))]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(350, 1364, 600, 200)
    ctx.set_source(lin_grad(0, 1364, 0, 1564, [(0, mix('#a26a36', '#6a4a48', n * 0.5)), (1, mix('#6e4524', '#3a2a30', n * 0.5))]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(560, 1400, 180, 60); fill_stroke(ctx, mix('#b07a44', '#6a4a48', n * 0.5), 4, LINE)
    ellipse(ctx, 650, 1430, 10, 10); setc(ctx, '#e8c070'); ctx.fill()
    for lx in (370, 910):
        ctx.rectangle(lx, 1564, 26, 200); fill_stroke(ctx, mix('#6e4524', '#3a2a30', n * 0.5), 4, LINE)
    # books stack and practice papers
    for i, c in enumerate(('#2a5e88', '#d64535', '#3f8f5a', '#f0b030')):
        ctx.rectangle(800 - i * 6, 1330 - 34 * (i + 1), 150, 30); fill_stroke(ctx, c, 3, LINE)
    for i in range(3):
        ctx.save(); ctx.translate(560 + i * 40, 1318); ctx.rotate(-0.12 + i * 0.1)
        ctx.rectangle(-70, -12, 140, 16); fill_stroke(ctx, '#fbf8f0', 2.5, LINE)
        ctx.restore()
    # lamp
    ctx.rectangle(395, 1316, 80, 16); fill_stroke(ctx, '#3a5a7a', 3, LINE)
    chalk_line(ctx, [(435, 1316), (420, 1200), (470, 1130)], 1, 9, (0.23, 0.35, 0.48))
    poly(ctx, [(440, 1150), (520, 1110), (540, 1170), (480, 1195)])
    fill_stroke(ctx, '#f3d58a' if lamp > 0.5 else '#3a5a7a', 4, LINE)


scisets.SETS['study'] = (study, study_front)


# ================================================================ Lab boards
def sa(k, a, b=6):
    return smooth(k * b - a)


def _brain(ctx, cx, cy, sc, a, col=PINK):
    pts = [(-90, 20), (-100, -30), (-70, -70), (-20, -85), (30, -80), (80, -55), (100, -10), (85, 35), (40, 50),
           (-10, 45), (-50, 50), (-90, 20)]
    chalk_line(ctx, [(cx + x * sc, cy + y * sc) for x, y in pts], a, 6, col)
    for dx in (-40, 10, 55):
        chalk_line(ctx, [(cx + dx * sc, cy - 70 * sc), (cx + (dx + 15) * sc, cy - 30 * sc), (cx + dx * sc, cy + 10 * sc)], a, 4, col)


def _bowl(ctx, cx, cy, sc, a, col=CHALK):
    chalk_line(ctx, [(cx - 90 * sc, cy), (cx - 70 * sc, cy + 60 * sc), (cx + 70 * sc, cy + 60 * sc), (cx + 90 * sc, cy)], a, 6, col)
    chalk_line(ctx, [(cx - 90 * sc, cy), (cx + 90 * sc, cy)], a, 6, col)
    for i in range(5):
        chalk_line(ctx, [(cx - 60 * sc + i * 30 * sc, cy - 10 * sc), (cx - 50 * sc + i * 30 * sc, cy - 22 * sc)], a, 4, col)


def board_three(ctx, t, k):
    """Split the ritual: cheeni = quick fuel, dahi = calm stomach, ritual = calm nerves, practice = marks."""
    ctext(ctx, 'SPLIT THE RITUAL', 540, 400, 64, sa(k, 0.0, 8))
    a = sa(k, 0.3, 8)
    for x in (360, 720):
        chalk_line(ctx, [(x, 480), (x, 1500)], a, 4, (1, 1, 1))
    # column 1: CHEENI -> brain battery
    c1 = sa(k, 0.7, 8)
    ctext(ctx, 'CHEENI', 190, 520, 50, c1, col=BLUE)
    chalk_line(ctx, [(130, 640), (250, 580)], c1, 9, (0.85, 0.85, 0.85))
    for i in range(5):
        ctx.rectangle(110 + i * 14, 646 - i * 5, 7, 7); setc(ctx, (1, 1, 1, 0.8 * c1)); ctx.fill()
    _brain(ctx, 190, 820, 0.9, sa(k, 1.0, 8))
    b = sa(k, 1.2, 8)
    chalk_line(ctx, [(120, 960), (250, 960), (250, 1030), (120, 1030), (120, 960)], b, 5, GREEN)
    chalk_line(ctx, [(250, 980), (262, 980), (262, 1010), (250, 1010)], b, 5, GREEN)
    fill = min(1, max(0, k * 8 - 1.3)) * 0.85
    ctx.rectangle(126, 966, 118 * fill, 58); setc(ctx, GREEN + (0.6 * b,)); ctx.fill()
    ctext(ctx, 'quick fuel', 190, 1110, 42, b, col=GREEN)
    ctext(ctx, '= any breakfast', 190, 1170, 38, sa(k, 1.6, 8), col=(0.85, 0.85, 0.8))
    # column 2: DAHI -> calm stomach; then ritual -> calm heart line
    c2 = sa(k, 2.1, 8)
    ctext(ctx, 'DAHI', 540, 520, 50, c2, col=BLUE)
    _bowl(ctx, 540, 620, 1.0, c2)
    ctext(ctx, 'light, cooling', 540, 760, 40, c2)
    c3 = sa(k, 2.9, 8)
    ctext(ctx, '+ RITUAL', 540, 880, 46, c3, col=GOLD)
    jag = max(0.0, 1 - max(0, k * 8 - 3.4))      # the heart line calms down
    pts = []
    for i in range(40):
        x = 400 + i * 7
        y = 1030 + math.sin(i * 1.9 + t * 6) * (40 * jag + 10) * (1 if i % 2 else -1) * 0.7
        pts.append((x, y))
    chalk_line(ctx, pts, c3, 5, RED)
    ctext(ctx, 'calmer nerves', 540, 1130, 42, sa(k, 3.5, 8), col=RED)
    # column 3: PRACTICE -> rising graph
    c4 = sa(k, 4.3, 8)
    ctext(ctx, 'PRACTICE', 890, 520, 46, c4, col=BLUE)
    for i in range(4):
        x0, y0 = 830 + i * 12, 580 + i * 12
        chalk_line(ctx, [(x0, y0), (x0 + 110, y0), (x0 + 110, y0 + 140), (x0, y0 + 140), (x0, y0)], c4, 4)
    for j in range(4):
        chalk_line(ctx, [(880, 640 + j * 22 + 36), (950, 640 + j * 22 + 36)], c4, 3)
    g = sa(k, 4.8, 8)
    chalk_line(ctx, [(780, 1170), (780, 900)], g, 5)
    chalk_line(ctx, [(780, 1170), (1000, 1170)], g, 5)
    gk = min(1, max(0, k * 8 - 4.9) / 1.4)
    pts = [(780 + 210 * u, 1160 - 230 * (u ** 1.6)) for u in [i / 20 * gk for i in range(21)]]
    chalk_line(ctx, pts, g, 9, GREEN)
    ctext(ctx, 'MARKS', 890, 1240, 48, g, col=GREEN)
    ctext(ctx, 'sleep + test yourself', 890, 1300, 34, g, col=GREEN)
    # summary
    s = sa(k, 6.4, 8)
    ctext(ctx, 'Ritual = calm  ·  Breakfast = fuel', 540, 1420, 50, s, col=GOLD)
    ctext(ctx, 'Practice = MARKS', 540, 1500, 66, s, col=GREEN)


def board_snacks(ctx, t, k):
    """Luck-snacks around the world; the love is real, the magic is the student."""
    ctext(ctx, 'LUCK-SNACKS', 540, 400, 66, sa(k, 0.0))
    a = sa(k, 0.5)
    ctx.arc(540, 860, 230, 0, 2 * math.pi); setc(ctx, CHALK + (0.85 * a,)); ctx.set_line_width(6); ctx.stroke()
    chalk_line(ctx, [(330, 800), (420, 780), (480, 840), (560, 820), (640, 760), (750, 800)], a, 4, GREEN)
    chalk_line(ctx, [(360, 960), (460, 930), (540, 990), (660, 940), (730, 980)], a, 4, GREEN)
    items = [('noodles', 220, 640, BLUE), ('a sweet', 860, 640, GOLD), ('dahi-cheeni', 220, 1120, (1, 1, 1)),
             ('lucky socks', 860, 1120, RED)]
    for i, (txt, x, y, col) in enumerate(items):
        b = sa(k, 1.0 + i * 0.5)
        ellipse(ctx, x, y, 110, 70)
        setc(ctx, col + (0.8 * b,)); ctx.set_line_width(5); ctx.stroke()
        ctext(ctx, txt, x, y + 14, 40, b, col=col)
    # a sock with holes
    c = sa(k, 2.6)
    chalk_line(ctx, [(820, 1230), (820, 1330), (900, 1360), (930, 1330), (860, 1300), (860, 1230)], c, 5, RED)
    for i in range(3):
        ellipse(ctx, 838 + i * 10, 1270 + i * 25, 6, 6); setc(ctx, RED + (0.7 * c,)); ctx.fill()
    d = sa(k, 3.6)
    # a heart
    hx, hy = 540, 1300
    ctx.move_to(hx, hy + 60)
    ctx.curve_to(hx - 110, hy - 10, hx - 60, hy - 90, hx, hy - 40)
    ctx.curve_to(hx + 60, hy - 90, hx + 110, hy - 10, hx, hy + 60)
    setc(ctx, RED + (0.9 * d,)); ctx.set_line_width(7); ctx.stroke()
    ctext(ctx, 'The love is real.', 540, 1450, 54, d, col=RED)
    ctext(ctx, 'The magic is the student.', 540, 1530, 58, sa(k, 4.6), col=GREEN)


scisets.BOARDS.update(three=board_three, snacks=board_snacks)


# ================================================================ effects
def tower_fx(x_of, y_of, fall_t, n=6):
    """A wobbling tower of dahi pots carried at (x_of(tl), y_of(tl)); from fall_t it topples right onto Kaalu."""
    def fx(ctx, tl, tg, d):
        x, y = x_of(tl), y_of(tl)
        u = (tl - fall_t) / 0.6
        for i in range(n):
            if u < 0:
                wob = math.sin(tl * 5 + i * 0.6) * 0.04 * i
                px, py, rot = x + math.sin(wob) * 90 * i, y - i * 78, wob
            else:
                v = min(1.0, u * (0.8 + 0.08 * i))
                tx, ty = PILE[i % len(PILE)]
                px = lerp(x + i * 20, tx, v)
                py = lerp(y - i * 78, ty, v) - math.sin(v * math.pi) * (120 + 40 * i)
                rot = lerp(0, PILE_ROT[i % len(PILE_ROT)], v)
            dahi_pot(ctx, px, py, 0.85, tg, rot)
    return fx


PILE = [(760, 1790), (850, 1800), (805, 1730), (700, 1810), (900, 1745), (820, 1665)]
PILE_ROT = [0.2, -0.3, 0.05, 1.4, -0.9, 0.15]


def pile_fx(ctx, tl, tg, d):
    """Kaalu under the pots: only the tail and two eyes peek out; the tail waves on 'Help'."""
    sw = math.sin(tl * 4) * 0.4
    ctx.move_to(920, 1800)
    ctx.curve_to(980, 1780, 1000 + 30 * sw, 1700, 980 + 40 * sw, 1640)
    setc(ctx, '#1f1b24'); ctx.set_line_width(22); ctx.stroke()
    for i, (tx, ty) in enumerate(PILE):
        dahi_pot(ctx, tx, ty, 0.85, tg, PILE_ROT[i])
    for ex in (780, 818):
        ellipse(ctx, ex, 1770, 11, 13); setc(ctx, '#f6e27a'); ctx.fill()
        ellipse(ctx, ex + 2, 1772, 4, 9); setc(ctx, '#111111'); ctx.fill()


def both(*fs):
    def fx(ctx, tl, tg, d):
        for f in fs:
            f(ctx, tl, tg, d)
    return fx


def at_t(t0, f):
    def fx(ctx, tl, tg, d):
        if tl >= t0:
            f(ctx, tl, tg, d)
    return fx


def kid_gear(hx, hy):
    """School cap on young Pappu's head (drawn after the actor) and a satchel strap."""
    def fx(ctx, tl, tg, d):
        bob = math.sin(tg * 2.2) * 3
        ctx.save(); ctx.translate(hx, hy + bob)
        ctx.move_to(-82, 0); ctx.curve_to(-80, -80, 80, -80, 82, 0); ctx.close_path()
        fill_stroke(ctx, '#2c3e6e', 5, LINE)
        ctx.move_to(-10, -2); ctx.curve_to(40, -8, 110, 0, 120, 18); ctx.line_to(-6, 16); ctx.close_path()
        fill_stroke(ctx, '#1f2d52', 5, LINE)
        ellipse(ctx, 0, -58, 9, 6); setc(ctx, '#d64535'); ctx.fill()
        ctx.restore()
    return fx


def sparkle(cx, cy, t0=0.0, n=8, col='#ffd34a'):
    def fx(ctx, tl, tg, d):
        if tl < t0:
            return
        for i in range(n):
            ph = ((tl - t0) * 0.8 + i / n) % 1
            ang = i / n * 2 * math.pi
            r = 80 + 140 * ph
            a = math.sin(ph * math.pi)
            _text(ctx, '✦', cx + math.cos(ang) * r, cy + math.sin(ang) * r * 0.8, 40 + 20 * ph, col, outline='#7a4e10', alpha=a)
    return fx


FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.85 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
NIGHT = dict(set='study', tint=WARM, night=1.0)

# ---- title: Tara's study room at night, Kaalu on the floor by the desk
EP.shot('title', dur=6.4, **NIGHT, cam=move((560, 1250, 1.0), (580, 1300, 1.08)), music='intro',
        sfx=[(0.6, 'pop')],
        actors=[Actor('tara', 'sit', at=(650, 1700), scale=0.95, arms='book', book=True, expr='thinking', look=(0.1, 0.6)),
                Actor('kaalu', 'sit', at=(180, 1850), scale=0.8, eye=0.6, smile=0.3, look=(0.6, -0.3))])

# ---- cold open: Pappu staggers in with a tower of pots; it topples onto Kaalu
P_X = lambda tl: lerp(-200, 420, smooth(min(1, tl / 3.6)))
EP.shot('pots', lines=['k0', 'p1'], pre=0.4, post=0.4, **NIGHT, music='playful',
        cam=move((540, 1250, 1.0), (580, 1300, 1.05)), sfx=[(9.4, 'pots')],
        fx=tower_fx(lambda tl: P_X(tl) + 10, lambda tl: 1420, fall_t=9.4),
        actors=[Actor('tara', 'sit', at=(650, 1700), scale=0.95, arms='book', book=True,
                      expr=lambda tl, d: 'thinking' if tl < 4 else 'shock', look=(-0.6, 0.0), turn=-0.2),
                Actor('kaalu', 'sit', at=(800, 1850), scale=0.8, eye=1.0, smile=lambda tl, d: 0.3 if tl < 8 else -0.3,
                      look=(-0.8, -0.3)),
                Actor('pappu', 'walk', at=(-200, 1880), to=(420, 1880), move=(0.0, 3.6), scale=1.0, front=True, arms='book',
                      expr=lambda tl, d: 'joy' if tl < 9.2 else 'shock', look=(0.6, -0.4),
                      jump=lambda tl, d: 0.2 * abs(math.sin(tl * 4)) if 4 < tl < 9 else 0,
                      sweat=lambda tl, d: 1.0 if tl > 9.2 else 0)])
EP.shot('help', lines=['k1'], pre=0.5, post=0.9, **NIGHT, music='playful',
        cam=fixed(800, 1600, 1.6), fx=pile_fx,
        actors=[])

# ---- the belief: Pappu's guarantee, Dadi's one-liner, Tara's question
EP.shot('belief', lines=['p2', 'd1', 'p3'], pre=0.3, post=0.5, **NIGHT, music='playful', card='Exam: tomorrow, 9 a.m.',
        cam=move((540, 1250, 1.0), (540, 1270, 1.06)), sfx=[(5.2, 'boing')],
        props_back=[('dahi', 120, 1700, 0.8), ('dahi', 200, 1720, 0.8), ('dahi', 160, 1640, 0.8)],
        actors=[Actor('tara', 'sit', at=(650, 1700), scale=0.95, arms='book', book=True, expr='curious', look=(-0.6, 0.0), turn=-0.2),
                Actor('pappu', 'stand', at=(300, 1890), scale=1.0, front=True, arms=lambda tl, d: 'point_up' if tl < 4.8 else 'shrug',
                      expr=lambda tl, d: 'proud' if tl < 4.8 else 'shock', look=(0.6, -0.2), turn=0.3),
                Actor('dadi', 'walk', at=(1250, 1900), to=(930, 1900), move=(0.5, 3.0), scale=0.97, front=True, arms='pray',
                      expr=lambda tl, d: 'kind' if tl < 4.2 else 'smug', look=(-0.7, -0.1), turn=-0.3)])
EP.shot('tara_asks', lines=['t1'], pre=0.4, post=0.8, **NIGHT, music='reveal',
        cam=move((620, 1350, 1.25), (640, 1380, 1.4)), sfx=[(0.2, 'pop')],
        actors=[Actor('tara', 'sit', at=(650, 1700), scale=0.95, arms='book_point', book=True, expr='curious',
                      look=(-0.5, -0.3), turn=-0.2, tilt=0.06)])

# ---- Kaalu's Lab: split the ritual into three
EP.shot('lab_three', lines=['k2', 'k3', 'k4', 'k5', 'k6', 'k7'], pre=1.0, post=1.4, board='three', k=FILL, flash=0.35,
        music='playful', sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])

# ---- why did people believe it? Dadi's send-off (sepia flashback)
EP.shot('flashback', lines=['d2'], pre=0.9, post=0.8, set='courtyard', tint=SEPIA, fade=True, music='calm',
        card='Shagun = a send-off with love', cam=move((540, 1300, 1.05), (540, 1320, 1.15)), sfx=[(1.0, 'clink')],
        fx=kid_gear(700, 1090),
        actors=[Actor('dadi', 'stand', at=(360, 1880), scale=0.97, arms='give', expr='kind', look=(0.6, -0.1), turn=0.3),
                Actor('pappu_kid', 'stand', at=(720, 1890), scale=0.95, arms='book', expr='happy', look=(-0.6, -0.2), turn=-0.3,
                      jump=lambda tl, d: 0.12 if d - 2.0 < tl < d - 1.6 else 0)])
EP.shot('lab_snacks', lines=['k8', 'k9'], pre=0.5, post=1.2, board='snacks', k=FILL, flash=0.3, music='playful',
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- exam morning: one spoon, and she's off
EP.shot('morning', lines=['t2'], pre=0.6, post=1.6, set='courtyard', card='Exam morning', fade=True, music='finale',
        cam=fixed(540, 1300, 1.05), sfx=[(0.5, 'clink'), (1.2, 'birds')],
        props_front=[('katori', lambda tl, d: 470 if tl < 1.0 else 560, lambda tl, d: 1450 if tl < 1.0 else 1400, 1.0)],
        actors=[Actor('dadi', 'stand', at=(360, 1880), scale=0.97, arms='give', expr='happy', look=(0.6, -0.1), turn=0.3),
                Actor('tara', 'walk', at=(700, 1900), to=(1350, 1900), move=(2.6, 4.2), scale=1.0, book=True,
                      arms=lambda tl, d: 'chin' if tl < 2.4 else 'wave', expr=lambda tl, d: 'happy' if tl < 1.6 else 'joy',
                      look=(-0.6, -0.1), turn=-0.3),
                Actor('kaalu', 'sit', at=(960, 1760), scale=0.7, eye=0.7, smile=0.4, look=(-0.5, -0.3))])

# ---- result day: gold medal; the family still eating curd
EP.shot('result', lines=['k10', 't3', 'p4'], pre=0.4, post=0.6, set='courtyard', card='Result day', fade=True, music='finale',
        cam=move((540, 1300, 1.05), (540, 1300, 1.1)), sfx=[(1.4, 'pop'), (1.6, 'ting')],
        fx=at_t(1.3, both(lambda ctx, tl, tg, d: medal(ctx, 540, 1470, 0.65, tg), sparkle(540, 1250, 1.3))),
        props_front=[('cert', 250, 1330, 0.6, {'show': lambda tl, d: 1 if tl > 1.3 else 0})],
        actors=[Actor('tara', 'stand', at=(540, 1960), scale=1.05, front=True, arms=lambda tl, d: 'cheer' if tl > 1.3 else 'down',
                      expr='joy', look=(0, -0.2), jump=lambda tl, d: 0.3 * abs(math.sin(tl * 4)) if 1.3 < tl < 3.5 else 0),
                Actor('pappu', 'stand', at=(200, 1900), scale=1.0, arms='book', expr=lambda tl, d: 'joy' if tl < 4.0 else 'proud',
                      look=(0.6, -0.1), turn=0.3),
                Actor('dadi', 'stand', at=(880, 1890), scale=0.97, arms='pray', expr='happy', look=(-0.6, -0.1), turn=-0.3)])
EP.shot('leftovers', lines=['k11'], pre=0.4, post=1.0, set='courtyard', music='playful',
        cam=move((540, 1420, 1.05), (540, 1440, 1.12)), sfx=[(0.3, 'clink'), (1.0, 'clink')],
        props_front=[('charpai', 540, 1500, 1.0), ('katori', 470, 1530, 0.8), ('katori', 620, 1530, 0.8, {'spoon': 0}),
                     ('dahi', 250, 1880, 0.9), ('dahi', 340, 1900, 0.9), ('dahi', 700, 1895, 0.9), ('dahi', 790, 1880, 0.9)],
        actors=[Actor('pappu', 'sit', at=(370, 1816), scale=1.0, arms='chin', expr='happy', eye=0.6, look=(0.3, 0.3), turn=0.2),
                Actor('dadi', 'sit', at=(710, 1816), scale=0.97, arms='chin', expr='happy', eye=0.7, look=(-0.3, 0.3), turn=-0.2),
                Actor('kaalu', 'eat', at=(950, 1930), scale=0.8)])

# ---- Kaalu's Rule
EP.shot('end', lines=['k12', 'k13'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
