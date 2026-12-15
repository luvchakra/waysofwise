"""The Ways of Superstitions, Season 3, Episode 27 (S3E7): Crack! Pop! Arthritis?

Self-contained: Pappu's vest/old/flashback looks, grown-up Tara, the clothesline birds, the LAB BOOK close-up,
the future calendar, four Lab boards, new SFX (crack, flap, flip) and new Hindi words are registered from this
file, so the shared framework stays untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, hindi, score
from wos.scisets import chalk_line, ctext, CHALK, _rng, _text
from wos.people import PEOPLE, PAPPU, TARA

# ---------------------------------------------------------------- new Hindi words (everyday pronunciation)
hindi.WORDS.update({'gathiya': 'गठिया'})

# ---------------------------------------------------------------- looks
PEOPLE['pappu_vest'] = dict(PAPPU, top='#f3f0e6', top_shade='#d8d2c2', top_print='#d8d2c2', check=False, pen=False,
                            bottom='#5b6f9a', bottom_shade='#44557a')
PEOPLE['pappu_old'] = dict(PEOPLE['pappu_vest'], hair='#d9d5cf', hair_light='#f6f4f0', brow='#d0cac2', glasses=True,
                           wrinkles=True, hunch=0.09, skin='#b0764c')
PEOPLE['oldman'] = dict(PEOPLE['pappu_old'], top='#efe6d2', top_shade='#d3c6aa', top_print='#d3c6aa', belly=0.5,
                        bottom='#e6dcc6', bottom_shade='#c9bc9e', mustache=True)
PEOPLE['tara_grown'] = dict(TARA, height=800, head=104, shoulder=86, hip=76, leg=300, kid=False,
                            top='#f4f4f0', top_shade='#d6d6d0', top_print='#9cc9e8', top_len=0.85, sleeve='full',
                            bottom='#2c4a7a', bottom_shade='#203860', eye_size=1.05, glasses=True)
for _k, _v in (('pappu_vest', 'pappu'), ('pappu_old', 'pappu'), ('oldman', 'pappu'), ('tara_grown', 'tara')):
    CAST[_k] = dict(CAST[_v])

# ---------------------------------------------------------------- new SFX
_sfx_orig = score.Mix.sfx_at


def _sfx(self, t, name):
    r = self.rng
    SR = score.SR
    if name == 'crack':       # a knuckle pop: sharp click + short woody knock
        m = int(0.09 * SR); tm = np.arange(m) / SR
        n = r.standard_normal(m)
        s = (n - score.lp(n, 1800)) * np.exp(-tm * 220)
        s += np.sin(2 * np.pi * r.uniform(1300, 1900) * tm) * np.exp(-tm * 120) * 0.6
        s += np.sin(2 * np.pi * 320 * tm) * np.exp(-tm * 70) * 0.5
        self.add(self.sfx, t, s, 0.30)
    elif name == 'bigcrack':  # the comic big one
        m = int(0.25 * SR); tm = np.arange(m) / SR
        n = r.standard_normal(m)
        s = (n - score.lp(n, 1200)) * np.exp(-tm * 90)
        s += np.sin(2 * np.pi * (180 + 300 * np.exp(-tm * 30)) * tm) * np.exp(-tm * 22)
        self.add(self.sfx, t, s, 0.40)
    elif name == 'flap':      # a flock of birds taking off
        for k in range(16):
            m = int(0.07 * SR); tm = np.arange(m) / SR
            s = score.lp(r.standard_normal(m), 1400) * np.sin(np.pi * tm / 0.07)
            self.add(self.sfx, t + k * 0.075 + r.uniform(0, 0.03), s, 0.10 * (1 - k / 20))
    elif name == 'flip':      # calendar pages flicking past, 2.4 s
        for k in range(22):
            m = int(0.05 * SR); tm = np.arange(m) / SR
            n = r.standard_normal(m)
            s = (n - score.lp(n, 2500)) * np.sin(np.pi * tm / 0.05)
            self.add(self.sfx, t + k * 0.11, s, 0.07)
    else:
        _sfx_orig(self, t, name)


score.Mix.sfx_at = _sfx

# ---------------------------------------------------------------- episode
EP = Episode(
    id='wos27', title='Crack! Pop! Arthritis?', subtitle='The Ways of Superstitions · Episode 27',
    nugget='A fair test changes one thing and compares.',
    nugget_sub="Kaalu's Rule #27. Same person, one change.",
    source='', tod='morning', rain=False, seed=27,
    quotes=[("The knuckle 'crack' is a gas cavity forming inside the joint fluid, filmed with real-time MRI.",
             'G. Kawchuk et al., PLOS ONE 2015'),
            ("One doctor cracked only his left hand's knuckles for 60 years. Neither hand got arthritis.",
             'D. Unger, Arthritis & Rheumatism 1998 (Ig Nobel Prize 2009)'),
            ('Habitual knuckle crackers were no more likely to have hand osteoarthritis.',
             'K. deWeber et al., J Am Board Fam Med 2011')])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu_vest', "[joy]Aaah! Freshness!"),
    ('d1', 'dadi', "[upset]Pappu! Keep doing that... [sure]and your fingers will become bananas!"),
    ('p2', 'pappu_vest', "[scared]Bananas? Hey Bhagwan..."),
    ('d2', 'dadi', "[sure]Cracking knuckles gives you gathiya. [upset]Arthritis!"),
    ('t1', 'tara', "[curious]That's a real question. [question]How do we know?"),
    ('k1', 'kaalu', "Your joints are wrapped in a little bag of fluid."),
    ('k2', 'kaalu', "Pull the joint, the pressure drops... [surprised]and a gas bubble forms in the fluid. [excited]Pop!"),
    ('k3', 'kaalu', "[sure]Scientists have filmed it happening, inside an MRI scanner."),
    ('k4', 'kaalu', "[curious]Now, does it cause arthritis? [neutral]One doctor in America decided to find out."),
    ('k5', 'kaalu', "For sixty years, he cracked the knuckles of his left hand... [sure]but never his right."),
    ('k6', 'kaalu', "[surprised]At the end? [sure]No arthritis in either hand."),
    ('k7', 'kaalu', "One man, but a smart test. Same person, same food, same life. [sure]Only one thing changed."),
    ('k8', 'kaalu', "[sure]Bigger studies agree. No link."),
    ('d3', 'dadi', "[kind]Old people crack their joints... and old people get stiff joints. [sad]So we put them together."),
    ('k9', 'kaalu', "Two things that happen to the same people... [sure]aren't the same as one causing the other."),
    ('k10', 'kaalu', "And that loud crack sounds like something breaking. [sure]It isn't."),
    ('k11', 'kaalu', "[kind]But if a joint hurts or swells, see a doctor. [sure]Pain is a real signal."),
    ('p3', 'pappu_vest', "[joy]Theek hai! For science... only my left hand!"),
    ('t2', 'tara', "[excited]Only the left hand... [sure]for sixty years."),
    ('p4', 'pappu_vest', "[shock]Sixty YEARS?"),
    ('k12', 'kaalu', "[sarcastic]Four seconds. Experiment over."),
    ('k13', 'kaalu', "Kaalu's Rule number twenty-seven. A fair test changes one thing... [sure]and compares."),
    ('k14', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

# ---------------------------------------------------------------- timing helpers: tie drawings and SFX to the voice
POST = []


def tl_of(sh, lid, frac=0.0):
    """Local time (in shot sh) at a fraction of line lid. Valid after build."""
    L = EP.L[lid]
    return L['at'] - sh.start + frac * L['dur']


def keyed(sh, pts):
    """k(tl): piecewise-linear through [(line_id, frac, k) or (seconds, k)] points."""
    def f(tl, d):
        xs, ys = [0.0], [0.0]
        for p in pts:
            if len(p) == 3:
                xs.append(tl_of(sh, p[0], p[1])); ys.append(p[2])
            else:
                xs.append(p[0] if p[0] >= 0 else d + p[0]); ys.append(p[1])
        xs.append(d); ys.append(1.0)
        return float(np.interp(tl, xs, ys))
    return f


def sfx_line(sh, lid, frac, name):
    POST.append(lambda: sh.sfx.append((tl_of(sh, lid, frac), name)))


_build = EP.build


def _build_post():
    ep = _build()
    for fn in POST:
        fn()
    return ep


EP.build = _build_post

# ---------------------------------------------------------------- drawing helpers
YEL, BLU, RED, GRN = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.6, 0.5), (0.6, 0.95, 0.6)
SEPIA = (1.1, 0.88, 0.64)


def _circle(ctx, x, y, r, a, col=CHALK, w=6):
    if a <= 0.01:
        return
    ctx.new_sub_path()
    ctx.arc(x, y, r, 0, 2 * math.pi * min(a, 1))
    setc(ctx, col[:3] + (0.9 * min(a, 1),)); ctx.set_line_width(w); ctx.stroke()


def _rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def pow_text(ctx, txt, x, y, size, a, rot=0.0, col=(1.0, 0.86, 0.2)):
    """Comic sound word that pops in (scale overshoot)."""
    if a <= 0.01:
        return
    sc = 0.4 + 0.6 * min(1, a * 1.6) + 0.15 * math.sin(min(a, 1) * math.pi)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    # starburst
    pts = []
    for i in range(16):
        ang = i / 16 * 2 * math.pi
        rr = size * (1.35 if i % 2 == 0 else 0.95)
        pts.append((math.cos(ang) * rr * 1.5, math.sin(ang) * rr * 0.85 - size * 0.3))
    poly(ctx, pts)
    setc(ctx, (1, 1, 1, 0.9 * min(a, 1))); ctx.fill_preserve()
    setc(ctx, (0.1, 0.05, 0.05, 0.9 * min(a, 1))); ctx.set_line_width(4); ctx.stroke()
    _text(ctx, txt, 0, 0, size, col, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, outline=(0.15, 0.05, 0.05),
          alpha=min(a, 1))
    ctx.restore()


def burst(tl, t0, life=0.55):
    """0 before t0, pops to 1, fades out after life seconds."""
    dt = tl - t0
    if dt < 0 or dt > life:
        return 0.0
    return min(1.0, dt / 0.08) * (1 - smooth(max(0, dt - life * 0.6) / (life * 0.4)))


# ---- the clothesline with birds across the top of the courtyard
BIRDS = [(120, 0.0), (260, 0.4), (430, 0.1), (610, 0.7), (790, 0.2), (960, 0.5)]


def wire_y(x):
    return 330 + 60 * math.sin(math.pi * (x + 100) / 1300)


def clothesline(ctx, tl, tg, fly_at=None):
    ctx.move_to(-120, wire_y(-120))
    for i in range(1, 41):
        x = -120 + i * 34
        ctx.line_to(x, wire_y(x))
    setc(ctx, (0.15, 0.13, 0.12)); ctx.set_line_width(4); ctx.stroke()
    for i, (bx, ph) in enumerate(BIRDS):
        k = 0.0 if fly_at is None else max(0.0, tl - fly_at - ph * 0.25)
        x = bx - k * (260 + 60 * i) * (1 if i % 2 else 0.7) * (-1 if i % 3 == 0 else 1)
        y = wire_y(bx) - 22 - k * (420 + 40 * i) - 80 * k * k
        if y < -200:
            continue
        flap = math.sin(tg * 26 + i) if k > 0 else 0
        ellipse(ctx, x, y, 22, 16); fill_stroke(ctx, '#4a4440', 3, LINE)
        ellipse(ctx, x + 18, y - 10, 11, 11); fill_stroke(ctx, '#4a4440', 3, LINE)
        poly(ctx, [(x + 27, y - 12), (x + 38, y - 8), (x + 27, y - 5)]); setc(ctx, '#e0a03a'); ctx.fill()
        if k > 0:
            for sd in (-1, 1):
                poly(ctx, [(x - 6, y - 4), (x + sd * 26, y - 10 - 26 * flap), (x + 10, y - 2)])
                fill_stroke(ctx, '#5a534e', 2.5, LINE)
        else:
            ctx.move_to(x - 4, y + 14); ctx.line_to(x - 4, y + 22); ctx.move_to(x + 6, y + 14); ctx.line_to(x + 6, y + 22)
            setc(ctx, LINE); ctx.set_line_width(2.5); ctx.stroke()


def banana_hand(ctx, x, y, sc, a=1.0):
    """A cartoon hand whose fingers are bananas (Dadi's warning)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ellipse(ctx, 0, 40, 90, 80)
    fill_stroke(ctx, PAPPU['skin'], 5, LINE)
    for i, ang in enumerate((-0.55, -0.2, 0.15, 0.5)):
        ctx.save(); ctx.translate(-60 + i * 40, -10); ctx.rotate(ang * 0.6)
        ctx.move_to(-18, 0)
        ctx.curve_to(-30, -80, -10, -150, 22, -175)
        ctx.curve_to(14, -140, 12, -80, 18, 0)
        ctx.close_path()
        ctx.set_source(lin_grad(-20, 0, 20, 0, [(0, '#f8dc4a'), (1, '#d9b222')]))
        ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
        ellipse(ctx, 22, -175, 6, 6); setc(ctx, '#5a3a1a'); ctx.fill()
        ctx.restore()
    ctx.save(); ctx.translate(85, 40); ctx.rotate(0.9)   # thumb banana
    ctx.move_to(-16, 0); ctx.curve_to(-24, -60, -6, -100, 18, -110); ctx.curve_to(12, -80, 10, -40, 16, 0); ctx.close_path()
    ctx.set_source(lin_grad(-20, 0, 20, 0, [(0, '#f8dc4a'), (1, '#d9b222')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    ctx.restore()


def thought_bubble(ctx, x, y, w, h, a, tail=(0, 0)):
    if a <= 0.01:
        return
    for i, rr in enumerate((14, 22, 32)):
        tx = lerp(tail[0], x, 0.2 + 0.2 * i); ty = lerp(tail[1], y + h * 0.5, 0.2 + 0.2 * i)
        ellipse(ctx, tx, ty, rr, rr)
        setc(ctx, (1, 1, 1, 0.95 * a)); ctx.fill_preserve(); setc(ctx, (0.1, 0.1, 0.1, a)); ctx.set_line_width(4); ctx.stroke()
    for j in range(10):
        ang = j / 10 * 2 * math.pi
        ellipse(ctx, x + math.cos(ang) * w * 0.42, y + math.sin(ang) * h * 0.4, w * 0.22, h * 0.22)
        setc(ctx, (0.1, 0.1, 0.1, a)); ctx.set_line_width(8); ctx.stroke_preserve()
        setc(ctx, (1, 1, 1, 0.97 * a)); ctx.fill()
    ellipse(ctx, x, y, w * 0.45, h * 0.42); setc(ctx, (1, 1, 1, 0.97 * a)); ctx.fill()


# ---- props held in hands (wrapped: Actor kwargs that are callables are evaluated per frame)
def rolling_pin(ctx, hands, s, lw, t):
    hx, hy = min(hands, key=lambda h: h[1])
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-0.9 + 0.25 * math.sin(t * 6))
    ctx.rectangle(-16 * s, -150 * s, 32 * s, 230 * s)
    ctx.set_source(lin_grad(-16 * s, 0, 16 * s, 0, [(0, '#e2b47a'), (1, '#a8743e')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(lw); ctx.stroke()
    for yy in (-190, 80):
        ctx.rectangle(-8 * s, yy * s, 16 * s, 40 * s); fill_stroke(ctx, '#8c5a2e', lw * 0.8, LINE)
    ctx.restore()


def clipboard(ctx, hands, s, lw, t):
    x, y = (hands[0][0] + hands[1][0]) / 2, (hands[0][1] + hands[1][1]) / 2 - 30 * s
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.08)
    ctx.rectangle(-70 * s, -95 * s, 140 * s, 190 * s); fill_stroke(ctx, '#a8743e', lw, LINE)
    ctx.rectangle(-58 * s, -80 * s, 116 * s, 165 * s); fill_stroke(ctx, '#fbf8ee', lw * 0.6, LINE)
    ctx.rectangle(-28 * s, -105 * s, 56 * s, 24 * s); fill_stroke(ctx, '#9a9a9a', lw * 0.8, LINE)
    setc(ctx, (0.3, 0.4, 0.7)); ctx.set_line_width(3 * s)
    for i in range(5):
        ctx.move_to(-45 * s, (-50 + i * 28) * s); ctx.line_to(40 * s, (-50 + i * 28) * s)
    ctx.stroke()
    ctx.restore()


ROLLPIN = lambda tl, d: rolling_pin
CLIP = lambda tl, d: clipboard

# ================================================================ sets
def yard(ctx, t, **kw):
    scisets.courtyard(ctx, t)


scisets.SETS['yard'] = (yard, None)


def desk(ctx, t, write=1.0, **kw):
    """Close-up of Tara's LAB BOOK on a wooden desk; the plan writes itself in as write goes 0..1."""
    ctx.rectangle(-600, -800, W + 1200, H + 1600)
    ctx.set_source(lin_grad(0, 0, 0, H, [(0, '#9a6436'), (1, '#6e4524')])); ctx.fill()
    setc(ctx, (0, 0, 0, 0.08)); ctx.set_line_width(3)
    for k in range(30):
        y = -200 + k * 80
        ctx.move_to(-300, y); ctx.curve_to(300, y + 20, 700, y - 20, W + 300, y + 10)
    ctx.stroke()
    # open notebook
    ctx.save(); ctx.translate(540, 1200); ctx.rotate(-0.03); ctx.scale(0.92, 0.92)
    _rrect(ctx, -470, -640, 940, 1280, 20); setc(ctx, (0, 0, 0, 0.25)); ctx.fill()
    _rrect(ctx, -460, -650, 920, 1270, 18); fill_stroke(ctx, '#fdfbf2', 5, LINE)
    setc(ctx, (0.6, 0.75, 0.95, 0.6)); ctx.set_line_width(2)
    for i in range(22):
        y = -540 + i * 54
        ctx.move_to(-440, y); ctx.line_to(440, y)
    ctx.stroke()
    ctx.move_to(-360, -650); ctx.line_to(-360, 620); setc(ctx, (0.9, 0.4, 0.4, 0.7)); ctx.set_line_width(3); ctx.stroke()
    INK = (0.12, 0.2, 0.55)
    rows = [('EXPERIMENT #27', -470, 58, RED[:3] and (0.75, 0.15, 0.15), 0.00, 'c', 0),
            ("Chacha's knuckles", -400, 50, INK, 0.08, 'c', 0)]
    for txt, y, sz, col, t0, an, x in rows:
        a = smooth((write - t0) / 0.08)
        if a > 0.01:
            _text(ctx, txt, x, y, sz, col, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
    # two columns
    a = smooth((write - 0.18) / 0.08)
    if a > 0.01:
        ctx.move_to(0, -330); ctx.line_to(0, 330); ctx.move_to(-400, -250); ctx.line_to(400, -250)
        setc(ctx, INK, a); ctx.set_line_width(4); ctx.stroke()
        _text(ctx, 'LEFT hand', -200, -280, 52, INK, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
        _text(ctx, 'RIGHT hand', 200, -280, 52, INK, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
    cells = [('crack', 'NO crack', -150, 0.30), ('same Chacha', 'same Chacha', -40, 0.44), ('same food', 'same food', 70, 0.54),
             ('same life', 'same life', 180, 0.64)]
    for l, r_, y, t0 in cells:
        a = smooth((write - t0) / 0.08)
        if a > 0.01:
            cl = (0.75, 0.15, 0.15) if y == -150 else INK
            _text(ctx, l, -200, y, 48, cl, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
            _text(ctx, r_, 200, y, 48, cl, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
    a = smooth((write - 0.80) / 0.08)
    if a > 0.01:
        _text(ctx, 'Time: 60 years', 0, 430, 64, (0.75, 0.15, 0.15), font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
        ctx.move_to(-200, 455); ctx.curve_to(-60, 470, 60, 445, 210, 462)
        setc(ctx, (0.75, 0.15, 0.15), a); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()
    # Tara's pencil travelling across the page
    w = min(write, 0.95)
    px = 540 + 330 * math.sin(w * 40) * (1 - w * 0.3)
    py = 1200 - 430 + w * 870
    ctx.save(); ctx.translate(px, py); ctx.rotate(0.55)
    ctx.rectangle(-14, -260, 28, 240)
    ctx.set_source(lin_grad(-14, 0, 14, 0, [(0, '#f6c23a'), (1, '#d99a1a')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    poly(ctx, [(-14, -20), (14, -20), (0, 20)]); fill_stroke(ctx, '#f1d7b0', 3, LINE)
    poly(ctx, [(-4, 8), (4, 8), (0, 20)]); setc(ctx, '#333'); ctx.fill()
    ctx.rectangle(-14, -290, 28, 30); fill_stroke(ctx, '#e88aa0', 3, LINE)
    ctx.restore()
    # Tara's fingers holding it (a hint)
    ellipse(ctx, px + 130, py - 150, 70, 52); fill_stroke(ctx, TARA['skin'], 5, LINE)


scisets.SETS['desk'] = (desk, None)


def calendar_fx(ctx, tl, d, t0=0.0, t1=2.6):
    """Full-screen wall calendar flipping from 2026 to 2086, then fading away."""
    k = (tl - t0) / (t1 - t0)
    a = 1.0 - smooth((tl - t1) / 0.6)
    if a <= 0.01:
        return
    ctx.save()
    ctx.rectangle(-600, -800, W + 1200, H + 1600); setc(ctx, (0.93, 0.88, 0.78, a)); ctx.fill()
    year = int(round(lerp(2026, 2086, smooth(min(max(k, 0), 1)))))
    cx, cy = 540, 1000
    _rrect(ctx, cx - 340, cy - 420, 680, 820, 26); setc(ctx, (0.98, 0.97, 0.93, a)); ctx.fill_preserve()
    setc(ctx, (0.1, 0.05, 0.05, a)); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(cx - 340, cy - 420, 680, 200); setc(ctx, (0.85, 0.3, 0.22, a)); ctx.fill()
    _text(ctx, 'YEAR', cx, cy - 300, 60, (1, 1, 1), font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
    _text(ctx, str(year), cx, cy + 120, 230, (0.15, 0.1, 0.1), font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
    _text(ctx, 'Experiment: still going...', cx, cy + 300, 50, (0.4, 0.3, 0.3), font='Kalam', alpha=a)
    for i in range(2):   # pages flying off
        ph = (tl * 8 + i * 0.5) % 1
        if 0 < k < 1:
            ctx.save(); ctx.translate(cx + ph * 600, cy - 300 - ph * 500); ctx.rotate(ph * 2.5)
            ctx.rectangle(-300, -200, 600, 400); setc(ctx, (0.98, 0.97, 0.93, a * (1 - ph))); ctx.fill_preserve()
            setc(ctx, (0.1, 0.05, 0.05, a * (1 - ph))); ctx.set_line_width(4); ctx.stroke()
            ctx.restore()
    for (sx, sy) in ((cx - 200, cy - 430), (cx + 200, cy - 430)):   # rings
        ellipse(ctx, sx, sy, 18, 30); setc(ctx, (0.3, 0.3, 0.3, a)); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


# ================================================================ Kaalu's Lab boards
def chalk_hand(ctx, cx, cy, sc, a, col=CHALK, mirror=1):
    """Open hand outline in chalk, fingers up. mirror=-1 flips the thumb side."""
    if a <= 0.01:
        return
    pts = []
    # palm
    palm = [(-70, 0), (-75, 110), (-40, 160), (40, 160), (75, 110), (70, 0)]
    chalk_line(ctx, [(cx + mirror * x * sc, cy + y * sc) for x, y in palm], a, 7, col)
    for i, (fx, L) in enumerate(((-55, 130), (-18, 160), (18, 150), (55, 115))):
        chalk_line(ctx, [(cx + mirror * (fx - 14) * sc, cy), (cx + mirror * (fx - 14) * sc, cy - L * sc),
                         (cx + mirror * fx * sc, cy - (L + 16) * sc), (cx + mirror * (fx + 14) * sc, cy - L * sc),
                         (cx + mirror * (fx + 14) * sc, cy)], a, 6, col)
        # knuckle marks
        chalk_line(ctx, [(cx + mirror * (fx - 8) * sc, cy - L * 0.45 * sc), (cx + mirror * (fx + 8) * sc, cy - L * 0.45 * sc)],
                   a, 4, col, 0.6)
    chalk_line(ctx, [(cx + mirror * 72 * sc, cy + 60 * sc), (cx + mirror * 140 * sc, cy - 10 * sc),
                     (cx + mirror * 150 * sc, cy - 40 * sc), (cx + mirror * 120 * sc, cy - 40 * sc),
                     (cx + mirror * 72 * sc, cy + 10 * sc)], a, 6, col)


def tick(ctx, x, y, a, sc=1.0):
    chalk_line(ctx, [(x - 40 * sc, y), (x - 10 * sc, y + 34 * sc), (x + 50 * sc, y - 40 * sc)], a, 12, GRN)


def board_joint(ctx, t, k):
    ctext(ctx, 'INSIDE A KNUCKLE', 540, 420, 64, smooth(k * 8))
    a = smooth(k * 6 - 0.3)
    pull = smooth((k - 0.42) / 0.16) * 55          # bones pulled apart
    bub = smooth((k - 0.50) / 0.10)                 # bubble grows
    pop = k > 0.60
    cy = 860
    # bones
    for side in (-1, 1):
        x0 = 540 + side * (40 + pull)
        x1 = 540 + side * 420
        chalk_line(ctx, [(x1, cy - 60), (x0 + side * 30, cy - 60), (x0, cy - 85), (x0 - side * 0, cy + 85),
                         (x0 + side * 30, cy + 60), (x1, cy + 60)], a, 8, CHALK)
        ctext(ctx, 'bone', 540 + side * 280, cy + 8, 46, a)
    # capsule bag of fluid
    b = smooth(k * 6 - 1.0)
    ctx.save(); ctx.translate(540, cy); ctx.scale(1 + pull / 220, 1)
    ctx.new_sub_path(); ctx.arc(0, 0, 160, 0, 2 * math.pi * b); ctx.restore()
    setc(ctx, BLU + (0.85 * b,)); ctx.set_line_width(7); ctx.stroke()
    r = _rng(5)
    for i in range(18):   # fluid dots
        ang, rr = r.uniform(0, 6.28), r.uniform(20, 120)
        ellipse(ctx, 540 + math.cos(ang) * rr * 0.35 * (1 + pull / 60), cy + math.sin(ang) * rr, 5, 5)
        setc(ctx, BLU + (0.6 * b,)); ctx.fill()
    ctext(ctx, 'joint fluid', 540, cy - 200, 46, b, col=BLU)
    # pull arrows
    c = smooth((k - 0.40) / 0.06) * (1 - smooth((k - 0.75) / 0.1))
    for side in (-1, 1):
        chalk_line(ctx, [(540 + side * 240, cy - 150), (540 + side * 380, cy - 150)], c, 7, YEL)
        chalk_line(ctx, [(540 + side * 350, cy - 175), (540 + side * 385, cy - 150), (540 + side * 350, cy - 125)], c, 7, YEL)
    ctext(ctx, 'pull!', 540, cy - 260, 50, c, col=YEL)
    ctext(ctx, 'pressure drops', 540, cy + 260, 50, smooth((k - 0.44) / 0.06), col=YEL)
    # the gas bubble
    if bub > 0.01:
        rr = 48 * bub * (1.15 if pop and k < 0.64 else 1.0)
        _circle(ctx, 540, cy, rr, 1.0, (1, 1, 1), 6)
        ellipse(ctx, 540 - rr * 0.35, cy - rr * 0.35, rr * 0.18, rr * 0.18); setc(ctx, (1, 1, 1, 0.8)); ctx.fill()
        ctext(ctx, 'gas bubble', 540, cy + 340, 52, bub, col=(1, 1, 1))
    if pop:
        pow_text(ctx, 'POP!', 820, cy - 300, 70, burst(k * 20, 0.60 * 20, 3.0), rot=0.15)
    ctext(ctx, 'the bubble = the CRACK sound', 540, 1350, 52, smooth((k - 0.64) / 0.06), col=GRN)
    d = smooth((k - 0.74) / 0.06)
    if d > 0.01:   # a little MRI ring + 'filmed in 2015'
        _circle(ctx, 300, 1520, 70, d, CHALK, 7); _circle(ctx, 300, 1520, 30, d, BLU, 5)
        ctext(ctx, 'filmed in an MRI', 620, 1515, 50, d, col=BLU)
        ctext(ctx, '(2015)', 620, 1575, 40, d)


def board_unger(ctx, t, k):
    ctext(ctx, 'ONE DOCTOR · 60 YEARS', 540, 420, 62, smooth(k * 8))
    a = smooth((k - 0.05) / 0.12)
    # chalk portrait of an old doctor (a fictional likeness)
    cx, cy = 540, 700
    _circle(ctx, cx, cy, 105, a, CHALK, 7)
    for sd in (-1, 1):
        _circle(ctx, cx + sd * 42, cy - 5, 26, a, CHALK, 5)                          # glasses
        chalk_line(ctx, [(cx + sd * 100, cy - 40), (cx + sd * 112, cy - 5), (cx + sd * 98, cy + 30)], a, 8, CHALK, 0.7)  # side hair
    chalk_line(ctx, [(cx - 16, cy - 5), (cx + 16, cy - 5)], a, 4)
    chalk_line(ctx, [(cx - 30, cy + 50), (cx, cy + 62), (cx + 30, cy + 50)], a, 5)   # smile
    chalk_line(ctx, [(cx - 170, cy + 260), (cx - 120, cy + 140), (cx - 40, cy + 110), (cx + 40, cy + 110),
                     (cx + 120, cy + 140), (cx + 170, cy + 260)], a, 7, CHALK)          # shoulders / white coat
    chalk_line(ctx, [(cx - 30, cy + 115), (cx, cy + 190), (cx + 30, cy + 115)], a, 5, BLU)
    ctext(ctx, 'Dr Donald Unger', cx, cy + 310, 46, smooth((k - 0.12) / 0.1), col=YEL)
    # the two hands
    h = smooth((k - 0.35) / 0.12)
    chalk_hand(ctx, 290, 1230, 0.85, h, CHALK, 1)
    chalk_hand(ctx, 790, 1230, 0.85, smooth((k - 0.45) / 0.12), CHALK, -1)
    ctext(ctx, 'LEFT', 290, 1430, 52, h, col=RED)
    ctext(ctx, 'cracked 60 years', 290, 1488, 40, h, col=RED)
    ctext(ctx, 'RIGHT', 790, 1430, 52, smooth((k - 0.45) / 0.12), col=BLU)
    ctext(ctx, 'never cracked', 790, 1488, 40, smooth((k - 0.45) / 0.12), col=BLU)
    # little crack marks flicker on the left hand while the years count up
    cnt = smooth((k - 0.40) / 0.25)
    if 0.01 < cnt < 0.99:
        for i in range(3):
            ph = (t * 2.5 + i / 3) % 1
            ctext(ctx, 'crack', 200 + i * 80, 1090 - ph * 50, 30, 1 - ph, col=YEL)
    ctext(ctx, f'year {int(cnt * 60)}', 540, 1120, 46, h * (1 - smooth((k - 0.78) / 0.05)))
    # the result
    r_ = smooth((k - 0.72) / 0.08)
    tick(ctx, 290, 1050, r_)
    tick(ctx, 790, 1050, smooth((k - 0.76) / 0.08))
    ctext(ctx, 'arthritis in NEITHER hand', 540, 1610, 56, smooth((k - 0.80) / 0.08), col=GRN)


def board_fair(ctx, t, k):
    ctext(ctx, 'A FAIR TEST', 540, 420, 70, smooth(k * 8))
    a = smooth((k - 0.04) / 0.1)
    chalk_line(ctx, [(540, 520), (540, 1200)], a, 6)
    chalk_line(ctx, [(140, 600), (940, 600)], a, 6)
    ctext(ctx, 'LEFT hand', 330, 570, 50, a, col=RED)
    ctext(ctx, 'RIGHT hand', 750, 570, 50, a, col=BLU)
    rows = [('same person', 0.12), ('same food', 0.20), ('same life', 0.28)]
    for i, (txt, t0) in enumerate(rows):
        b = smooth((k - t0) / 0.08)
        y = 700 + i * 120
        ctext(ctx, txt, 330, y, 46, b); ctext(ctx, txt, 750, y, 46, b)
    c = smooth((k - 0.40) / 0.08)
    y = 1080
    ctext(ctx, 'CRACKED', 330, y, 56, c, col=RED)
    ctext(ctx, 'NOT cracked', 750, y, 56, c, col=BLU)
    if c > 0.01:
        ctx.save(); ctx.translate(540, y - 18); ctx.scale(1, 0.32)
        ctx.new_sub_path(); ctx.arc(0, 0, 420, 0, 2 * math.pi * c); ctx.restore()
        setc(ctx, YEL + (0.9 * c,)); ctx.set_line_width(6); ctx.stroke()
    ctext(ctx, '<- the ONE change ->', 540, 1220, 50, smooth((k - 0.48) / 0.08), col=YEL)
    d = smooth((k - 0.66) / 0.08)
    if d > 0.01:   # stamp: bigger studies
        ctx.save(); ctx.translate(540, 1450); ctx.rotate(-0.06)
        sc = 1.5 - 0.5 * d; ctx.scale(sc, sc)
        _rrect(ctx, -380, -90, 760, 180, 20)
        setc(ctx, GRN + (0.9 * d,)); ctx.set_line_width(8); ctx.stroke()
        ctext(ctx, 'Bigger studies:', 0, -15, 50, d, col=GRN)
        ctext(ctx, 'NO LINK to arthritis', 0, 55, 56, d, col=GRN)
        ctx.restore()


def board_loud(ctx, t, k):
    ctext(ctx, 'LOUD  ≠  HARMFUL', 540, 420, 66, smooth(k * 8))
    a = smooth((k - 0.05) / 0.1)
    # loud speaker-ish sound waves from a knuckle
    chalk_hand(ctx, 280, 820, 0.7, a, CHALK, 1)
    for i in range(3):
        rr = 60 + i * 45
        pts = [(380 + math.cos(u) * rr, 700 + math.sin(u) * rr) for u in np.linspace(-0.7, 0.7, 12)]
        chalk_line(ctx, pts, smooth((k - 0.1 - i * 0.04) / 0.06), 6, YEL)
    ctext(ctx, 'CRACK!', 690, 680, 70, smooth((k - 0.18) / 0.06), col=YEL)
    ctext(ctx, '= a bubble, not a break', 540, 960, 50, smooth((k - 0.30) / 0.08), col=GRN)
    # pain signal: swollen joint with red zigzags + a doctor cross
    b = smooth((k - 0.50) / 0.08)
    if b > 0.01:
        ellipse(ctx, 330, 1220, 110, 90); setc(ctx, RED + (0.85 * b,)); ctx.set_line_width(7); ctx.stroke()
        for sd in (-1, 1):
            chalk_line(ctx, [(330 + sd * 130, 1140), (330 + sd * 160, 1170), (330 + sd * 140, 1200), (330 + sd * 175, 1230)],
                       b, 6, RED)
        ctext(ctx, 'hurts or swells?', 330, 1380, 46, b, col=RED)
    c = smooth((k - 0.62) / 0.08)
    if c > 0.01:
        ctx.rectangle(730 - 30, 1220 - 100, 60, 200); ctx.rectangle(730 - 100, 1220 - 30, 200, 60)
        setc(ctx, (1, 1, 1, 0.9 * c)); ctx.fill()
        ctext(ctx, 'see a doctor', 730, 1380, 50, c, col=(1, 1, 1))
    ctext(ctx, 'Pain is a real signal', 540, 1560, 60, smooth((k - 0.80) / 0.08), col=YEL)


scisets.BOARDS.update(joint=board_joint, unger=board_unger, fair=board_fair, loud=board_loud)

# ================================================================ shots
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
KAALU_YARD = (900, 1905)

# ---- title: morning courtyard, Pappu stretching, birds on the line
title_fx = lambda ctx, tl, tg, d: clothesline(ctx, tl, tg)
EP.shot('title', dur=6.6, set='yard', cam=move((540, 1150, 1.0), (540, 1200, 1.08)), music='intro', fx=title_fx,
        sfx=[(0.5, 'birds')],
        actors=[Actor('pappu_vest', 'stand', at=(430, 1880), scale=1.0, arms='up', expr='happy', eye=0.4,
                      lean=lambda tl, d: 0.06 * math.sin(tl * 1.3)),
                Actor('kaalu', 'curl', at=KAALU_YARD, scale=0.55)])

# ---- cold open: the drum solo of cracks; the birds leave; Kaalu covers his ears
CRACKS = [0.35, 0.95, 1.45, 1.70, 1.95, 2.20, 2.45, 2.70, 2.95, 3.20, 3.55]   # neck, back, ten fingers


def _crack_arms(tl, d):
    if tl < 0.6:
        return 'relax'
    if tl < 1.2:
        return 'hips'
    if tl < 3.8:
        i = int((tl - 1.2) / 0.25)
        return 'fist' if i % 2 else 'grip'
    if tl < 5.5:
        return 'cheer'
    return 'shell'


def crack_fx(ctx, tl, tg, d):
    clothesline(ctx, tl, tg, fly_at=1.5)
    words = ['CRACK!', 'KRRK!', 'POP!', 'CRACK!', 'TIK!', 'POP!', 'CRACK!', 'TIK!', 'POP!', 'CRACK!', 'KADAK!']
    spots = [(460, 1020), (300, 1250), (620, 1300), (240, 1380), (660, 1180), (280, 1150), (640, 1400), (220, 1300),
             (600, 1250), (300, 1420), (470, 960)]
    for i, t0 in enumerate(CRACKS):
        x, y = spots[i]
        pow_text(ctx, words[i], x, y, 54 if i < 10 else 72, burst(tl, t0, 0.5), rot=(-0.2 if i % 2 else 0.18))
    # Dadi's warning comes true (in Pappu's head)
    s = sh_crack
    try:
        b0, b1 = tl_of(s, 'd1', 0.55), tl_of(s, 'p2', 1.0) + 0.4
    except KeyError:
        return
    a = smooth((tl - b0) / 0.3) * (1 - smooth((tl - b1) / 0.3))
    thought_bubble(ctx, 700, 830, 420, 380, a, tail=(470, 1050))
    if a > 0.01:
        ctx.save(); ctx.translate(700, 870); ctx.scale(a, a)
        banana_hand(ctx, 0, 0, 0.9 + 0.05 * math.sin(tg * 4))
        ctx.restore()


sh_crack = EP.shot('crack', lines=['p1', 'd1', 'p2'], pre=3.9, post=0.6, set='yard', music='playful',
                   cam=move((540, 1180, 1.02), (520, 1240, 1.12),
                            shake=lambda tl, d: 0.4 if any(0 <= tl - c < 0.12 for c in CRACKS) else 0),
                   sfx=[(c, 'crack' if i < 10 else 'bigcrack') for i, c in enumerate(CRACKS)] + [(1.5, 'flap')],
                   fx=crack_fx,
                   actors=[Actor('pappu_vest', 'stand', at=(430, 1880), scale=1.0, arms=_crack_arms,
                                 expr=lambda tl, d: 'proud' if tl < 5.5 else 'worried',
                                 tilt=lambda tl, d: 0.18 if 0.35 < tl < 0.7 else 0.0,
                                 lean=lambda tl, d: -0.14 if 0.95 < tl < 1.3 else 0.0,
                                 jump=lambda tl, d: 0.06 if any(0 <= tl - c < 0.1 for c in CRACKS[2:]) else 0.0,
                                 sweat=lambda tl, d: 1.0 if tl > 5.5 else 0.0,
                                 look=lambda tl, d: (0.6, -0.2) if tl > 4.6 else (0, 0)),
                           Actor('kaalu', 'sit', at=KAALU_YARD, scale=0.55,
                                 eye=lambda tl, d: 0.15 if 0.3 < tl < 3.9 else 1.0,
                                 paw_raise=lambda tl, d: 1.0 if 0.3 < tl < 3.9 else 0.0,
                                 fur_spiky=lambda tl, d: 0.8 if 0.3 < tl < 1.2 else 0.0,
                                 look=(-0.6, -0.2))])

# ---- the belief: Dadi with the rolling pin; Pappu hides his hands; Tara asks
EP.shot('belief', lines=['d2', 't1'], pre=0.5, post=0.6, set='yard', music='tension',
        cam=move((540, 1260, 1.05), (560, 1280, 1.12)),
        actors=[Actor('pappu_vest', 'stand', at=(250, 1890), scale=1.0, arms='shell', expr='worried', lean=-0.08,
                      sweat=1.0, look=(0.7, -0.1), turn=0.3),
                Actor('dadi', 'stand', at=(580, 1890), scale=1.0, prop=ROLLPIN,
                      arms=lambda tl, d: 'point_l' if int(tl * 2.2) % 2 else 'relax',
                      expr=lambda tl, d: 'angry' if tl < tl_of(sh_belief, 't1') else 'curious', look=(-0.8, 0), turn=-0.3),
                Actor('tara', 'stand', at=(890, 1910), scale=0.95, arms='book', book=True, expr='curious',
                      look=(-0.8, -0.2), turn=-0.35, tilt=0.06),
                Actor('kaalu', 'sit', at=(760, 1930), scale=0.5, smile=0.3, look=(-0.4, -0.3))])
sh_belief = EP.shots[-1]

# ---- Kaalu's Lab
sh_joint = EP.shot('lab_joint', lines=['k1', 'k2', 'k3'], pre=1.0, post=1.2, board='joint', flash=0.35, music='playful',
                   sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6), look=(-0.6, -0.4))])
sh_joint.setkw['k'] = keyed(sh_joint, [('k1', 0.0, 0.05), ('k1', 1.0, 0.40), ('k2', 0.0, 0.41), ('k2', 0.55, 0.52),
                                        ('k2', 0.92, 0.60), ('k3', 0.0, 0.70), ('k3', 0.5, 0.80), (-0.4, 1.0)])
sfx_line(sh_joint, 'k2', 0.92, 'pop')

sh_unger = EP.shot('lab_unger', lines=['k4', 'k5', 'k6'], pre=0.4, post=1.4, board='unger', sfx=[(0.5, 'chalk')],
                   **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
sh_unger.setkw['k'] = keyed(sh_unger, [('k4', 0.45, 0.06), ('k4', 1.0, 0.25), ('k5', 0.0, 0.35), ('k5', 0.6, 0.45),
                                        ('k6', 0.0, 0.66), ('k6', 0.5, 0.74), ('k6', 0.9, 0.84), (-0.3, 1.0)])

sh_fair = EP.shot('lab_fair', lines=['k7', 'k8'], pre=0.4, post=1.4, board='fair', sfx=[(0.5, 'chalk')],
                  **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
sh_fair.setkw['k'] = keyed(sh_fair, [('k7', 0.25, 0.12), ('k7', 0.70, 0.36), ('k7', 0.85, 0.42), ('k8', 0.0, 0.62),
                                      ('k8', 0.5, 0.74), (-0.3, 1.0)])
sfx_line(sh_fair, 'k8', 0.25, 'stamp')

# ---- why did people believe it? Dadi looks at her own hands; then an old memory (sepia)
EP.shot('dadi', lines=['d3'], pre=0.6, post=0.5, set='yard', music='calm', fade=True,
        cam=move((440, 1250, 1.1), (420, 1260, 1.3)), sfx=[(0.2, 'birds')],
        props_front=[('charpai', 400, 1500, 1.0)],
        actors=[Actor('dadi', 'sit', at=(400, 1816), scale=1.0, arms='pray', expr='kind', look=(0.0, 0.6), tilt=0.08),
                Actor('tara', 'stand', at=(800, 1880), scale=0.95, arms='book', book=True, expr='kind', look=(-0.8, -0.3),
                      turn=-0.3)])


def old_fx(ctx, tl, tg, d):
    for i, t0 in enumerate((0.5, 1.4, 2.3)):
        pow_text(ctx, 'crack', 300 + i * 120, 1150 - i * 40, 40, burst(tl, t0, 0.5), rot=0.1 * (i - 1),
                 col=(0.95, 0.9, 0.8))


sh_old = EP.shot('old', lines=['k9'], pre=1.2, post=0.6, set='yard', tint=SEPIA, music='calm',
                 cam=move((440, 1300, 1.15), (440, 1300, 1.25)), card='Together  ≠  the cause',
                 sfx=[(0.5, 'crack'), (1.4, 'crack'), (2.3, 'crack')], fx=old_fx,
                 props_front=[('charpai', 420, 1500, 1.0)],
                 actors=[Actor('oldman', 'sit', at=(420, 1816), scale=1.0, arms=lambda tl, d: 'grip' if int(tl * 1.1) % 2 else 'pray',
                               expr='thinking', look=(0, 0.5))])

sh_loud = EP.shot('lab_loud', lines=['k10', 'k11'], pre=0.5, post=1.4, board='loud', flash=0.3, music='playful',
                  sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
sh_loud.setkw['k'] = keyed(sh_loud, [('k10', 0.3, 0.2), ('k10', 0.85, 0.34), ('k11', 0.0, 0.48), ('k11', 0.45, 0.66),
                                      ('k11', 0.7, 0.80), (-0.3, 1.0)])
sfx_line(sh_loud, 'k10', 0.3, 'crack')

# ---- punchline: the deal, the LAB BOOK, sixty years flash by, and four seconds
sh_deal = EP.shot('deal', lines=['p3'], pre=0.4, post=0.3, set='yard', music='playful',
                  cam=move((540, 1260, 1.05), (520, 1250, 1.1)),
                  actors=[Actor('pappu_vest', 'stand', at=(330, 1890), scale=1.0,
                                arms=lambda tl, d: 'point_up' if tl < d * 0.45 else ((2.6, 0.2), (0.12, 0.08)),
                                expr='proud', look=(0.6, -0.2), turn=0.25),
                          Actor('tara', 'stand', at=(820, 1910), scale=0.95, arms='book', book=True, expr='happy',
                                look=(-0.8, -0.2), turn=-0.3),
                          Actor('kaalu', 'sit', at=(620, 1935), scale=0.5, smile=0.5, look=(-0.4, -0.3))])

sh_book = EP.shot('book', lines=['t2'], pre=1.2, post=0.6, set='desk', music='playful',
                  cam=move((540, 1080, 1.0), (540, 1100, 1.08)), sfx=[(0.3, 'chalk'), (1.8, 'chalk')])
sh_book.setkw['write'] = lambda tl, d: min(1.0, tl / (d * 0.85))


def future_fx(ctx, tl, tg, d):
    for i, t0 in enumerate((3.4, 4.3, 5.2)):
        pow_text(ctx, 'crack', 230, 1240 - i * 30, 40, burst(tl, t0, 0.5), rot=-0.1)
    calendar_fx(ctx, tl, d, 0.0, 2.6)


EP.shot('future', dur=6.4, set='yard', music='finale', card=None, fx=future_fx,
        cam=move((540, 1240, 1.05), (540, 1260, 1.12)), sfx=[(0.1, 'flip'), (3.4, 'crack'), (4.3, 'crack'), (5.2, 'crack')],
        actors=[Actor('pappu_old', 'stand', at=(330, 1890), scale=1.0, arms=lambda tl, d: 'grip' if int(tl * 1.1) % 2 else 'relax',
                      expr='proud', look=(0.6, -0.2), turn=0.25, lean=0.05),
                Actor('tara_grown', 'stand', at=(800, 1900), scale=1.0, arms='book', prop=CLIP, expr='smug',
                      look=(-0.8, 0.2), turn=-0.3),
                Actor('kaalu', 'sit', at=(600, 1935), scale=0.5, smile=0.4, look=(-0.4, -0.3))])

sh_now = EP.shot('now', lines=['p4', 'k12'], pre=2.0, post=0.6, set='yard', music='playful', card='4 seconds later',
                 cam=move((540, 1240, 1.05), (520, 1260, 1.12),
                          shake=lambda tl, d: 0.6 if 0 <= tl - tl_of(sh_now, 'p4', 1.0) - 0.25 < 0.2 else 0),
                 actors=[Actor('pappu_vest', 'stand', at=(330, 1890), scale=1.0,
                               arms=lambda tl, d: 'grip' if tl > tl_of(sh_now, 'p4', 1.0) + 0.1 else ((2.6, 0.2), (0.12, 0.08)),
                               expr=lambda tl, d: 'tense' if tl < tl_of(sh_now, 'p4', 0.0) else (
                                   'shock' if tl < tl_of(sh_now, 'p4', 1.0) + 0.2 else 'joy'),
                               sweat=1.0, shake=lambda tl, d: 0.6 if tl < tl_of(sh_now, 'p4', 0.0) else 0.0,
                               look=(0.6, -0.2), turn=0.25),
                         Actor('tara', 'stand', at=(820, 1910), scale=0.95,
                               arms=lambda tl, d: 'book' if tl < tl_of(sh_now, 'p4', 1.0) + 0.5 else 'cover_eyes',
                               book=lambda tl, d: tl < tl_of(sh_now, 'p4', 1.0) + 0.5, expr='curious', look=(-0.8, -0.2),
                               turn=-0.3),
                         Actor('kaalu', 'sit', at=(620, 1935), scale=0.5, smile=0.5, look=(-0.4, -0.3))])
sfx_line(sh_now, 'p4', 1.0, 'bigcrack')
POST.append(lambda: sh_now.sfx.append((tl_of(sh_now, 'p4', 1.0) + 0.25, 'boing')))


def now_fx(ctx, tl, tg, d):
    try:
        t0 = tl_of(sh_now, 'p4', 1.0) + 0.25
    except KeyError:
        return
    pow_text(ctx, 'KADAK!!', 560, 1150, 90, burst(tl, t0, 1.4), rot=-0.12, col=(1.0, 0.45, 0.25))
    # a tiny clock ticking the four seconds
    a = 1 - smooth((tl - 2.0) / 0.3)
    if a > 0.01:
        ellipse(ctx, 540, 760, 90, 90); setc(ctx, (1, 1, 1, 0.9 * a)); ctx.fill_preserve()
        setc(ctx, (0.1, 0.1, 0.1, a)); ctx.set_line_width(6); ctx.stroke()
        ang = tl / 2.0 * 2 * math.pi
        ctx.move_to(540, 760); ctx.line_to(540 + math.sin(ang) * 70, 760 - math.cos(ang) * 70)
        setc(ctx, (0.8, 0.1, 0.1, a)); ctx.set_line_width(6); ctx.stroke()


sh_now.setkw['fx'] = now_fx

# ---- Kaalu's Rule
EP.shot('end', lines=['k13', 'k14'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
