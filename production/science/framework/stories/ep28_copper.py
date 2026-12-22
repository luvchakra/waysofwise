"""The Ways of Superstitions, Season 3, Episode 28: The Miracle Copper Bracelet (copper/magnet healing bands)."""
import math
import numpy as np
from wos.engine import *
from wos import scisets, voices, hindi, people, score
from wos.scisets import ctext, chalk_line, _rng, CHALK, _text
from wos.sets import PROPS
from wos.people import body_metrics

# ------------------------------------------------------------------ new Hindi words (merge into wos/hindi.py later)
hindi.WORDS.update({'bunty': 'बंटी', 'tamba': 'तांबा', 'bhaiyo': 'भाइयो', 'behno': 'बहनो'})
hindi.EDGE.update({'bunty': 'Bun-tee'})

# ------------------------------------------------------------------ Bunty: Pappu's flashy cousin, gully salesman
voices.VOICES['bunty'] = dict(voice='hm_omega', accent='in', speed=1.1, pitch=1.04, formant='shifted',
                              eq='highpass=f=90,equalizer=f=2800:t=q:w=1.2:g=2.5', gain_db=1.5)
people.PEOPLE['bunty'] = dict(people.PAPPU, name='bunty', height=840, head=110, shoulder=104, hip=88, belly=0.2,
                              skin='#b27448', skin_shade='#8c5531', skin_light='#d2925f', blush='#c86a50',
                              hair='#17110d', hair_light='#3d3129', style=None, mustache=False,
                              top='#e2457a', top_shade='#b72e5e', top_print='#f6c445', check=False, top_len=0.5,
                              bottom='#f1ece0', bottom_shade='#cfc6b4', shoe='#ffffff', shoe2='#e2457a', pen=False,
                              iris='#2a1a10', eye_size=1.05, brow='#17110d')
# two neighbours for the queue (no lines)
people.PEOPLE['aunty'] = dict(people.DADI, name='aunty', hair='#2a1f1a', hair_light='#4a3a30', glasses=False, wrinkles=False,
                              hunch=0.0, top='#2f7d5a', top_shade='#215c41', saree_col='#f0c94a', saree_shade='#d4a92e',
                              border='#2f7d5a', border2='#e2457a', brow='#2a1f1a', skin='#c08a60', skin_light='#ddaa80')
people.PEOPLE['uncle'] = dict(people.PAPPU, name='uncle', height=800, belly=1.3, top='#f2efe6', top_shade='#d6d0c2',
                              top_print='#d6d0c2', check=False, bottom='#4a4a52', bottom_shade='#36363c', skin='#a8693e',
                              skin_shade='#82502c', skin_light='#c98a5c', hair='#8f8a84', hair_light='#c8c3bd', pen=False)
for _k in ('bunty', 'aunty', 'uncle'):
    PEOPLE[_k] = people.PEOPLE[_k]
CAST['bunty'] = dict(pal=None, kind='human', voice='bunty', size=1.26, sub='#f7a8c8')
CAST['aunty'] = dict(pal=None, kind='human', voice='dadi', size=1.2, sub='#ffffff')
CAST['uncle'] = dict(pal=None, kind='human', voice='pappu', size=1.24, sub='#ffffff')

# ------------------------------------------------------------------ SFX: a bracelet click and a cash-register cha-ching
_sfx0 = score.Mix.sfx_at


def _sfx(self, t, name):
    SR = score.SR
    if name == 'click':
        m = int(0.08 * SR); tm = np.arange(m) / SR
        self.add(self.sfx, t, (np.sin(2 * np.pi * 3200 * tm) * 0.6 + score.lp(self.rng.standard_normal(m), 6000) * 0.5)
                 * np.exp(-tm * 70), 0.22)
    elif name == 'kaching':
        m = int(0.9 * SR); tm = np.arange(m) / SR
        bell = sum(np.sin(2 * np.pi * f * tm) * g for f, g in ((2093, 0.5), (2637, 0.35), (3136, 0.25), (4186, 0.12)))
        env = np.exp(-tm * 4.5) * (tm > 0.12)
        m2 = int(0.12 * SR); t2 = np.arange(m2) / SR
        self.add(self.sfx, t, score.lp(self.rng.standard_normal(m2), 2500) * np.exp(-t2 * 30) * 0.7, 0.2)
        self.add(self.sfx, t, bell * env, 0.16)
    else:
        _sfx0(self, t, name)


score.Mix.sfx_at = _sfx

EP = Episode(
    id='wos28', title='The Miracle Copper Bracelet', subtitle='The Ways of Superstitions · Episode 28',
    nugget="Real one, fake one... can your knees tell?",
    nugget_sub="Kaalu's Rule #28. Test it against a fake that looks the same.",
    source='', tod='morning', rain=False, seed=28,
    quotes=[("In a randomised, placebo-controlled trial, copper bracelets and magnetic wrist straps did no better "
             "than placebo for rheumatoid arthritis pain.",
             "Richmond et al., PLOS ONE, 2013"),
            ("Expecting relief can genuinely ease how pain feels for a while. That's why fair tests compare against a "
             "look-alike fake, with nobody knowing who got which.",
             "Placebo effect · double-blind trials")])
EP.source_head = 'The science behind it'

EP.lines([
    ('b1', 'bunty', "[excited]Copper plus magnet, double power! [sure]Knee pain gone in one minute!"),
    ('p1', 'pappu', "[surprised]Arre wah! [joy]My knee feels... twenty!"),
    ('k1', 'kaalu', "[sarcastic]By lunchtime, half the gully had one. [sure]Nine hundred and ninety-nine rupees each."),
    ('d1', 'dadi', "[kind]My knee also feels better, beta."),
    ('t1', 'tara', "I believe you feel better, Dadi. But is it the bracelet? How do we know?"),
    ('k2', 'kaalu', "Tara's trial. Twenty volunteers. [sure]Half get the real bracelet. Half get a fake that looks exactly the same."),
    ('k3', 'kaalu', "Nobody knows which one they have. [surprised]Not even Tara, until the end! [sure]That's called a blind trial."),
    ('k4', 'kaalu', "[sarcastic]I kept the secret list. Nobody argues with a cat."),
    ('k5', 'kaalu', "Two weeks later. [surprised]Both groups felt a bit better... by the same amount!"),
    ('k6', 'kaalu', "[sure]So it's not the copper. It's believing, and paying a thousand rupees, and knee pain that naturally comes and goes."),
    ('k7', 'kaalu', "Real scientists did this exact study, with arthritis patients. [sure]Same result."),
    ('d2', 'dadi', "[thinking]Hmm... we've always trusted copper. Copper pots, copper rings. [kind]It shines like it's doing something."),
    ('k8', 'kaalu', "And the placebo effect is real. Expecting relief can truly ease how pain feels... for a while."),
    ('k9', 'kaalu', "That's why a test needs a comparison group. [surprised]Without the fake bracelet, the real one looks like magic!"),
    ('k10', 'kaalu', "[sure]Feeling better isn't the problem. Paying for the wrong reason is. [disappointed]And skipping real treatment for a bracelet... that's the actual danger."),
    ('b2', 'bunty', "[disappointed]Okay, okay... [sure]fashion only. Ninety-nine."),
    ('k11', 'kaalu', "[sarcastic]Now that's an honest price."),
    ('d3', 'dadi', "[joy]Doctor's exercises, beta! Ten every morning."),
    ('k12', 'kaalu', "Kaalu's Rule number twenty-eight. No comparison group, no conclusion."),
    ('k13', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

GOLD = (0.98, 0.86, 0.45)
GREEN = (0.6, 0.95, 0.6)
BLUE = (0.6, 0.85, 0.95)
RED = (1, 0.6, 0.5)
COPPER = (0.95, 0.6, 0.38)
PINK = (0.97, 0.66, 0.8)


def sa(k, a, b=None):
    return smooth(k * 6 - a) if b is None else smooth(k * b - a)


# ---------------------------------------------------------------- chalk boards
def _box(ctx, x, y, a, label, col=CHALK):
    chalk_line(ctx, [(x - 90, y - 70), (x + 90, y - 70), (x + 90, y + 70), (x - 90, y + 70), (x - 90, y - 70)], a, 6, col)
    chalk_line(ctx, [(x - 90, y - 70), (x - 60, y - 105), (x + 120, y - 105), (x + 90, y - 70)], a, 5, col)
    chalk_line(ctx, [(x + 120, y - 105), (x + 120, y + 35), (x + 90, y + 70)], a, 5, col)
    ctext(ctx, label, x, y + 30, 90, a, col=col)


def _ring(ctx, x, y, r, a, col=COPPER, w=8):
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.45)
    ctx.arc(0, 0, r, 0, 2 * math.pi)
    ctx.restore()
    setc(ctx, col + (0.92 * a,)); ctx.set_line_width(w); ctx.stroke()


def _stick(ctx, x, y, sc, a, col=CHALK):
    ctx.arc(x, y - 52 * sc, 12 * sc, 0, 2 * math.pi)
    setc(ctx, col + (0.9 * a,)); ctx.set_line_width(4); ctx.stroke()
    chalk_line(ctx, [(x, y - 40 * sc), (x, y - 5 * sc)], a, 4, col)
    chalk_line(ctx, [(x - 14 * sc, y + 22 * sc), (x, y - 5 * sc), (x + 14 * sc, y + 22 * sc)], a, 4, col)
    chalk_line(ctx, [(x - 16 * sc, y - 18 * sc), (x, y - 32 * sc), (x + 16 * sc, y - 18 * sc)], a, 4, col)


def board_trial(ctx, t, k):
    """Two look-alike boxes, twenty volunteers split in two, nobody knows who got which."""
    ctext(ctx, "TARA'S BLIND TRIAL", 540, 410, 66, sa(k, 0))
    a = sa(k, 0.5)
    _box(ctx, 300, 640, a, 'A', COPPER)
    _box(ctx, 760, 640, a, 'B', COPPER)
    b = sa(k, 1.0)
    ctext(ctx, 'real copper + magnet', 300, 790, 40, b, col=COPPER)
    ctext(ctx, 'painted steel, no magnet', 760, 790, 40, b, col=COPPER)
    ctext(ctx, '(look exactly the same)', 540, 860, 44, b, col=GOLD)
    c = sa(k, 1.8)
    for i in range(20):
        side = i % 2
        j = i // 2
        x = (130 if side == 0 else 590) + (j % 5) * 80
        y = 1010 + (j // 5) * 140
        ci = sa(k, 1.8 + i * 0.06)
        _stick(ctx, x, y, 1.0, ci)
        q = sa(k, 2.8)
        ctext(ctx, '?', x + 26, y - 50, 40, q, col=GOLD)
    ctext(ctx, '10 people', 300, 1290, 44, c)
    ctext(ctx, '10 people', 760, 1290, 44, c)
    d = sa(k, 3.4)
    ctext(ctx, '2 weeks · rate pain 1 to 10', 540, 1390, 50, d, col=BLUE)
    e = sa(k, 4.3)
    chalk_line(ctx, [(330, 1450), (750, 1450), (750, 1560), (330, 1560), (330, 1450)], e, 5, PINK)
    ctext(ctx, 'SECRET LIST: held by the cat', 540, 1525, 42, e, col=PINK)


def board_result(ctx, t, k):
    """Pain before and after: real and fake drop by the same amount."""
    ctext(ctx, 'RESULTS', 540, 410, 70, sa(k, 0))
    a = sa(k, 0.4)
    base = 1260
    chalk_line(ctx, [(150, 520), (150, base), (950, base)], a, 6)
    ctext(ctx, 'pain', 110, 500, 40, a)
    scale = 70

    def bar(x, v, col, kk):
        h = v * scale * kk
        ctx.rectangle(x - 55, base - h, 110, h)
        setc(ctx, col + (0.25 * kk,)); ctx.fill()
        chalk_line(ctx, [(x - 55, base), (x - 55, base - h), (x + 55, base - h), (x + 55, base)], kk, 5, col)
        if kk > 0.95:
            ctext(ctx, f'{v:.1f}'.rstrip('0').rstrip('.'), x, base - h - 20, 44, kk, col=col)
    b = sa(k, 1.0)
    bar(270, 7.0, CHALK, b)
    bar(410, 5.5, COPPER, sa(k, 1.8))
    bar(690, 7.0, CHALK, b)
    bar(830, 5.5, COPPER, sa(k, 1.8))
    ctext(ctx, 'before', 270, base + 55, 36, b)
    ctext(ctx, 'after', 410, base + 55, 36, b, col=COPPER)
    ctext(ctx, 'before', 690, base + 55, 36, b)
    ctext(ctx, 'after', 830, base + 55, 36, b, col=COPPER)
    ctext(ctx, 'A: REAL', 340, base + 120, 50, b, col=COPPER)
    ctext(ctx, 'B: FAKE', 760, base + 120, 50, b, col=COPPER)
    c = sa(k, 2.8)
    ctext(ctx, 'Real bracelet ≈ fake bracelet', 540, 1520, 58, c, col=GREEN)
    d = sa(k, 4.2)
    ctext(ctx, 'Same as a real study: Richmond et al., 2013', 540, 1600, 38, d, col=BLUE)


def board_placebo(ctx, t, k):
    """Expectation eases pain for a while; pain comes and goes; you need a comparison group."""
    ctext(ctx, 'PLACEBO EFFECT', 540, 410, 66, sa(k, 0))
    a = sa(k, 0.4)
    ctext(ctx, 'expecting relief can ease', 540, 490, 44, a, col=GOLD)
    ctext(ctx, 'how pain feels, for a while', 540, 545, 44, a, col=GOLD)
    # pain that comes and goes
    b = sa(k, 1.2)
    pts = []
    for i in range(61):
        x = 140 + i * 13.3
        y = 820 - 120 * math.sin(i / 60 * 3 * math.pi - 0.6) - 25 * math.sin(i * 0.9)
        pts.append((x, y))
    chalk_line(ctx, pts[:max(2, int(len(pts) * b))], 1 if b > 0 else 0, 6, RED)
    ctext(ctx, 'knee pain comes and goes', 540, 1010, 44, b, col=RED)
    c = sa(k, 2.0)
    px, py = pts[7]
    chalk_line(ctx, [(px, py - 130), (px, py - 25)], c, 5, COPPER)
    ctext(ctx, 'bought on the worst day', px + 150, py - 150, 36, c, col=COPPER)
    # two groups compared
    d = sa(k, 3.0)
    ctext(ctx, 'with a comparison group:', 540, 1140, 48, d)
    _ring(ctx, 330, 1250, 70, d, COPPER)
    ctext(ctx, 'real', 330, 1350, 42, d, col=COPPER)
    ctext(ctx, 'vs', 540, 1265, 52, d)
    _ring(ctx, 750, 1250, 70, d, (0.75, 0.75, 0.75))
    ctext(ctx, 'fake', 750, 1350, 42, d, col=(0.8, 0.8, 0.8))
    e = sa(k, 4.2)
    ctext(ctx, 'same result = NOT the bracelet', 540, 1460, 52, e, col=GREEN)
    f = sa(k, 5.0)
    ctext(ctx, "Don't skip real treatment!", 540, 1560, 52, f, col=RED)


scisets.BOARDS.update(trial=board_trial, result=board_result, placebo=board_placebo)


# ---------------------------------------------------------------- props
def bunty_stall(ctx, x, y, sc=1.0, t=0.0, honest=0.0):
    """Bunty's pop-up table: banner, velvet tray of bracelets, price card (flips to the honest one)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    # poles + banner
    for px in (-230, 230):
        ctx.rectangle(px - 8, -560, 16, 560); fill_stroke(ctx, '#8a6a48', 4, LINE)
    ctx.rectangle(-260, -600, 520, 150)
    ctx.set_source(lin_grad(0, -600, 0, -450, [(0, '#2a2f8f'), (1, '#1a1e66')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    _text(ctx, 'BUNTY', 0, -545, 50, '#ffd34a', outline='#5a3a10')
    _text(ctx, 'BIO-MAGNETIC POWER BAND', 0, -480, 34, '#ffffff')
    for j in range(5):   # sparkles
        ph = (t * 1.3 + j * 0.37) % 1
        sx, sy = -220 + j * 110, -615 + 10 * math.sin(j * 2)
        ss = 10 * math.sin(ph * math.pi)
        ctx.move_to(sx - ss, sy); ctx.line_to(sx + ss, sy); ctx.move_to(sx, sy - ss); ctx.line_to(sx, sy + ss)
        setc(ctx, (1, 0.95, 0.6, 0.9)); ctx.set_line_width(4); ctx.stroke()
    # table
    ctx.rectangle(-250, -230, 500, 40); fill_stroke(ctx, '#c98e52', 4, LINE)
    ctx.rectangle(-240, -190, 480, 190)
    ctx.set_source(lin_grad(0, -190, 0, 0, [(0, '#b0263a'), (1, '#7a1626')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    for j in range(6):   # fringe
        ctx.move_to(-240 + j * 96, -190); ctx.line_to(-192 + j * 96, -150); ctx.line_to(-144 + j * 96, -190)
        setc(ctx, '#f0c040'); ctx.set_line_width(4); ctx.stroke()
    # tray of bracelets on the table top
    ctx.rectangle(-200, -262, 260, 36); fill_stroke(ctx, '#3a1030', 3, LINE)
    for j in range(6):
        _ring(ctx, -175 + j * 42, -250, 18, 1.0, COPPER, 6)
    # price card
    ctx.save(); ctx.translate(165, -300); ctx.rotate(0.06)
    ctx.rectangle(-85, -70, 170, 100)
    fill_stroke(ctx, '#fff6d8', 4, LINE)
    if honest < 0.5:
        _text(ctx, '₹999', 0, -5, 54, '#b0263a')
        _text(ctx, "'Doctor-approved'*", 0, 20, 18, '#3a2a22')
    else:
        _text(ctx, 'FASHION', 0, -30, 24, '#2a2f8f')
        _text(ctx, '₹99', 0, 18, 50, '#1f8f4a')
    ctx.restore()
    ctx.restore()


def tara_table(ctx, x, y, sc=1.0, t=0.0, open_=1.0):
    """Tara's folding table: two identical boxes A and B."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    for px in (-150, 150):
        ctx.move_to(px - 30, 0); ctx.line_to(px + 30, -190)
        ctx.move_to(px + 30, 0); ctx.line_to(px - 30, -190)
        setc(ctx, '#6c7a86'); ctx.set_line_width(9); ctx.stroke()
    ctx.rectangle(-190, -215, 380, 30); fill_stroke(ctx, '#e8e2d2', 4, LINE)
    for j, lab in enumerate(('A', 'B')):
        bx = -85 + j * 170
        ctx.rectangle(bx - 60, -305, 120, 90)
        ctx.set_source(lin_grad(bx - 60, 0, bx + 60, 0, [(0, '#3d7fd6'), (1, '#2a5ea8')])); ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
        _text(ctx, lab, bx, -240, 52, '#ffffff')
    ctx.rectangle(-170, -390, 340, 60); fill_stroke(ctx, '#fff6d8', 3, LINE)
    _text(ctx, "TARA'S TRIAL", 0, -347, 34, '#1f8f8a')
    ctx.restore()


def copper_pots(ctx, x, y, sc=1.0, t=0.0):
    """A shelf of shining copper lotas and a glass, the family's copper."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.rectangle(-230, 0, 460, 26); fill_stroke(ctx, '#8a6a48', 4, LINE)
    for j, (dx, r) in enumerate(((-150, 62), (-20, 74), (120, 56))):
        ctx.save(); ctx.translate(dx, 0)
        ctx.move_to(-r * 0.45, -r * 2.05); ctx.line_to(r * 0.45, -r * 2.05)
        ctx.curve_to(r * 0.4, -r * 1.75, r * 1.05, -r * 1.55, r * 1.0, -r * 0.8)
        ctx.curve_to(r * 0.95, -r * 0.2, r * 0.5, 0, 0, 0)
        ctx.curve_to(-r * 0.5, 0, -r * 0.95, -r * 0.2, -r * 1.0, -r * 0.8)
        ctx.curve_to(-r * 1.05, -r * 1.55, -r * 0.4, -r * 1.75, -r * 0.45, -r * 2.05)
        ctx.close_path()
        ctx.set_source(lin_grad(-r, 0, r, 0, [(0, '#8a4520'), (0.35, '#e08a52'), (0.5, '#ffc89a'), (0.7, '#c46a36'), (1, '#7a3a18')]))
        ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
        ellipse(ctx, 0, -r * 2.05, r * 0.6, r * 0.14); fill_stroke(ctx, '#c46a36', 3, LINE)
        gl = 0.5 + 0.5 * math.sin(t * 2.5 + j * 1.7)   # shine glint
        ellipse(ctx, -r * 0.45, -r * 1.0, r * 0.12, r * 0.3); setc(ctx, (1, 1, 1, 0.35 + 0.4 * gl)); ctx.fill()
        ctx.restore()
    ctx.restore()


PROPS['bstall'] = bunty_stall
PROPS['ttable'] = tara_table
PROPS['copper'] = copper_pots


def wrist_band(side=1, col=COPPER):
    """Actor prop: a copper bracelet on one wrist (hands = [(x, y), (x, y)], 0 = screen-left)."""
    def draw(ctx, hands, s, lw, t):
        hx, hy = hands[0 if side < 0 else 1][:2]
        ctx.save(); ctx.translate(hx, hy - 30 * s)
        ctx.scale(1, 0.5)
        ctx.arc(0, 0, 26 * s, 0, 2 * math.pi)
        ctx.restore()
        setc(ctx, LINE); ctx.set_line_width(14 * s); ctx.stroke_preserve()
        setc(ctx, col); ctx.set_line_width(9 * s); ctx.stroke()
    return lambda tl, d: draw


def both_bands(ctx, hands, s, lw, t):
    for sd in (-1, 1):
        wrist_band(sd)(0, 0)(ctx, hands, s, lw, t)


def quiff(x, y, scale, lean=0.0):
    """Bunty's puffed-up hair and shades pushed up on his head (fx runs after actors)."""
    def f(ctx, tl, tg, d):
        P = PEOPLE['bunty']
        s = scale * CAST['bunty']['size']
        m = body_metrics(P, x, y, s, tg + (sum(map(ord, 'bunty')) % 10) * 0.7)
        hr, hy = m['hr'], m['head_y']
        hx = x
        ctx.save()
        ctx.move_to(hx - hr * 1.0, hy - hr * 0.1)
        ctx.curve_to(hx - hr * 1.1, hy - hr * 1.0, hx - hr * 0.4, hy - hr * 1.5, hx + hr * 0.3, hy - hr * 1.38)
        ctx.curve_to(hx + hr * 0.9, hy - hr * 1.3, hx + hr * 1.15, hy - hr * 0.8, hx + hr * 1.0, hy - hr * 0.1)
        ctx.curve_to(hx + hr * 0.85, hy - hr * 0.6, hx + hr * 0.3, hy - hr * 0.72, hx - hr * 0.2, hy - hr * 0.68)
        ctx.curve_to(hx - hr * 0.7, hy - hr * 0.65, hx - hr * 0.9, hy - hr * 0.5, hx - hr * 1.0, hy - hr * 0.1)
        ctx.close_path()
        ctx.set_source(rad_grad(hx - hr * 0.2, hy - hr * 1.2, 1, hr * 1.2, [(0, P['hair_light']), (1, P['hair'])]))
        ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
        for side in (-1, 1):   # shades up on the hair
            ellipse(ctx, hx + side * hr * 0.36, hy - hr * 0.86, hr * 0.27, hr * 0.15)
            fill_stroke(ctx, '#202a3a', 3 * s, LINE)
            ellipse(ctx, hx + side * hr * 0.42, hy - hr * 0.9, hr * 0.07, hr * 0.04)
            setc(ctx, (1, 1, 1, 0.6)); ctx.fill()
        # gold chain
        ctx.arc(hx, hy + hr * 1.05, hr * 0.42, 0.2 * math.pi, 0.8 * math.pi)
        setc(ctx, '#f0c040'); ctx.set_line_width(5 * s); ctx.stroke()
        ctx.restore()
    return f


def collar(x, y, r=46):
    """Kaalu wearing a copper bracelet as a collar."""
    def f(ctx, tl, tg, d):
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.38)
        ctx.arc(0, 0, r, 0.05 * math.pi, 0.95 * math.pi)
        ctx.restore()
        setc(ctx, LINE); ctx.set_line_width(15); ctx.stroke_preserve()
        setc(ctx, COPPER); ctx.set_line_width(10); ctx.stroke()
        gl = 0.5 + 0.5 * math.sin(tg * 3)
        ellipse(ctx, x - r * 0.4, y + r * 0.3, 6, 4); setc(ctx, (1, 1, 1, 0.5 + 0.4 * gl)); ctx.fill()
    return f


def sparkle(cx, cy, t0=0.0, t1=99.0, n=8, col=(1, 0.85, 0.5)):
    def fx(ctx, tl, tg, d):
        if not (t0 < tl < t1):
            return
        for i in range(n):
            ph = ((tl - t0) * 0.9 + i / n) % 1
            ang = i / n * 2 * math.pi
            r = 60 + 140 * ph
            a = math.sin(ph * math.pi) * smooth((tl - t0) / 0.3)
            x, y = cx + math.cos(ang) * r, cy + math.sin(ang) * r * 0.8
            ss = 14 * a
            ctx.move_to(x - ss, y); ctx.line_to(x + ss, y); ctx.move_to(x, y - ss); ctx.line_to(x, y + ss)
            setc(ctx, col + (0.9 * a,)); ctx.set_line_width(5); ctx.stroke()
    return fx


def both(*fns):
    def fx(ctx, tl, tg, d):
        for f in fns:
            f(ctx, tl, tg, d)
    return fx


FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
GROUND = 1830
STALL = ('bstall', 480, 1650, 1.0)

# ---- title: the gully in the morning, Kaalu watching Bunty's stall
EP.shot('title', dur=6.6, set='lane', cam=move((540, 1100, 1.0), (560, 1150, 1.08)), music='intro',
        sfx=[(0.3, 'birds')], props_back=[STALL],
        actors=[Actor('kaalu', 'sit', at=(180, 1790), scale=0.75, eye=0.6, smile=0.3, look=(0.5, -0.2))])

# ---- cold open: click, sparkle, Pappu's knee feels twenty
EP.shot('open', lines=['b1', 'p1'], pre=0.4, post=0.7, set='lane', music='playful',
        card="₹999 · 'Doctor-approved'*  (*no doctor named)",
        cam=move((540, 1200, 1.0), (540, 1190, 1.06)), sfx=[(0.3, 'click'), (3.8, 'boing')],
        props_back=[STALL],
        fx=both(quiff(930, GROUND, 0.85), sparkle(230, 1300, 3.6, 7.0)),
        actors=[Actor('bunty', 'stand', at=(930, GROUND), scale=0.85, arms=lambda tl, d: 'give' if tl < 3.2 else 'hips',
                      expr=lambda tl, d: 'joy' if tl < 3.2 else 'smug', look=(-0.7, 0), turn=-0.3),
                Actor('pappu', 'stand', at=(230, GROUND + 20), scale=0.9, look=(0.6, 0), turn=0.3,
                      prop=wrist_band(1),
                      arms=lambda tl, d: 'give' if tl < 3.2 else 'cheer',
                      expr=lambda tl, d: 'curious' if tl < 3.4 else 'joy',
                      jump=lambda tl, d: 0.35 * abs(math.sin((tl - 3.4) * 4)) if tl > 3.4 else 0),
                Actor('kaalu', 'sit', at=(560, 1800), scale=0.6, eye=0.55, smile=0.2, look=(0.8, -0.2))])

# ---- the queue: aunties, uncles, Dadi too; Tara sets up her own table
EP.shot('queue', lines=['k1', 'd1', 't1'], pre=0.3, post=0.8, set='lane', card='By lunchtime...', music='playful',
        cam=move((560, 1250, 1.02), (520, 1260, 1.12)), sfx=[(0.6, 'kaching'), (2.6, 'kaching')],
        props_back=[STALL], props_front=[('ttable', 190, 1950, 0.9)],
        fx=quiff(900, GROUND - 30, 0.85),
        actors=[Actor('bunty', 'stand', at=(900, GROUND - 30), scale=0.85, arms='hips', expr='smug', look=(-0.6, 0)),
                Actor('uncle', 'stand', at=(660, GROUND - 10), scale=0.86, arms='down', expr='happy', look=(0.6, 0),
                      turn=0.3, prop=wrist_band(1)),
                Actor('aunty', 'stand', at=(540, GROUND), scale=0.88, arms='grip', expr='happy', look=(0.6, 0), turn=0.3,
                      prop=wrist_band(-1)),
                Actor('dadi', 'stand', at=(410, GROUND + 15), scale=0.9, arms='grip', prop=wrist_band(1),
                      expr=lambda tl, d: 'kind' if tl < 6 else 'curious', look=(-0.6, 0.1), turn=-0.2),
                Actor('tara', 'stand', at=(160, 1990), scale=1.0, front=True, arms='book_point', book=True, expr='curious',
                      look=(0.7, -0.4), turn=0.35, tilt=0.06)])

# ---- Kaalu's Lab: the blind trial, the result
EP.shot('lab_trial', lines=['k2', 'k3', 'k4'], pre=1.0, post=1.0, board='trial', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB,
        actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_result', lines=['k5', 'k6', 'k7'], pre=0.5, post=1.2, board='result', k=FILL, sfx=[(0.5, 'chalk'), (2.4, 'ting')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi and the family copper
EP.shot('dadi', lines=['d2'], pre=0.6, post=0.6, set='courtyard', music='calm', fade=True,
        cam=move((480, 1250, 1.1), (460, 1230, 1.25)),
        props_back=[('copper', 720, 1380, 0.85)],
        actors=[Actor('dadi', 'sit', at=(400, 1816), scale=1.0, arms='grip', expr='kind', look=(0.6, -0.2), turn=0.25),
                Actor('kaalu', 'sit', at=(900, 1800), scale=0.7, eye=0.6, smile=0.3, look=(-0.6, -0.2))])
EP.shot('lab_placebo', lines=['k8', 'k9', 'k10'], pre=0.5, post=1.2, board='placebo', k=FILL, flash=0.3, music='reveal',
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- punchline: Tara shows Bunty the results; the price card flips
EP.shot('honest', lines=['b2', 'k11'], pre=0.6, post=0.8, set='lane', card='Results day', fade=True, music='finale',
        cam=move((540, 1200, 1.0), (540, 1190, 1.06)), sfx=[(2.4, 'pop'), (2.6, 'kaching')],
        props_back=[('bstall', 480, 1650, 1.0, {'honest': lambda tl, d: 1.0 if tl > 2.4 else 0.0})],
        fx=quiff(930, GROUND, 0.85),
        actors=[Actor('bunty', 'stand', at=(930, GROUND), scale=0.85, look=(-0.6, 0.2), turn=-0.3,
                      arms=lambda tl, d: 'shrug' if tl < 2.4 else 'down',
                      expr=lambda tl, d: 'worried' if tl < 2.4 else 'happy'),
                Actor('tara', 'stand', at=(220, 1930), scale=0.95, front=True, hold='files', arms='give', expr='proud',
                      look=(0.7, -0.3), turn=0.3)])

# ---- walk with Dadi: real exercises; Kaalu in his new collar
EP.shot('walk', lines=['d3'], pre=0.4, post=1.0, set='courtyard', music='finale',
        cam=move((540, 1300, 1.05), (540, 1330, 1.12)), fx=collar(905, 1585, 44),
        actors=[Actor('dadi', 'stand', at=(380, 1880), scale=0.97, arms='hips', expr='joy', look=(0.5, -0.1), turn=0.3,
                      squash=lambda tl, d: 0.35 * (0.5 + 0.5 * math.sin(tl * 4))),
                Actor('tara', 'stand', at=(660, 1920), scale=0.95, arms='hips', expr='happy', look=(-0.5, -0.2), turn=-0.3,
                      squash=lambda tl, d: 0.35 * (0.5 + 0.5 * math.sin(tl * 4 + 0.3))),
                Actor('kaalu', 'sit', at=(910, 1760), scale=0.7, eye=0.6, smile=0.5, look=(-0.4, -0.3))])

# ---- Kaalu's Rule
EP.shot('end', lines=['k12', 'k13'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
