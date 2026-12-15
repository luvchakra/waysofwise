"""The Ways of Superstitions, Season 2, Episode 15: Who's Remembering Pappu? (hiccups mean someone remembers you)."""
import math
import numpy as np
from wos.engine import *
from wos import scisets, hindi, score
from wos.scisets import ctext, chalk_line, _rng, CHALK, _text
from wos.sets import PROPS

# New Hindi words for this episode (kept here so the shared framework stays untouched)
hindi.WORDS.update({'hichki': 'हिचकी', 'mausi': 'मौसी', 'bua': 'बुआ', 'mama': 'मामा', 'paani': 'पानी',
                    'dheere': 'धीरे', 'achha': 'अच्छा', 'masterji': 'मास्टरजी'})
hindi.EDGE.update({'chacha': 'Chah-chah'})

EP = Episode(
    id='wos15', title="Who's Remembering Pappu?", subtitle='The Ways of Superstitions · Episode 15',
    nugget="If a claim can't be checked, it can't be trusted.",
    nugget_sub="Kaalu's Rule #15. A claim that can never be wrong can never be tested.",
    source='', tod='morning', rain=False, seed=25,
    quotes=[("A hiccup is a sudden spasm of the diaphragm, followed at once by the vocal cords snapping shut: that's the 'hic'.",
             "NHS: Hiccups; Kahrilas & Shi, Gut 1997"),
            ("A claim is scientific only if some observation could show it to be false.",
             "Karl Popper, The Logic of Scientific Discovery (1959)")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu', "[joy]Aaah! Ice cold! [surprised]Hic! [shock]Arre! [surprised]Hic! [excited]Somebody... is missing me!"),
    ('k1', 'kaalu', "[sarcastic]One whole bottle. One single breath. [sure]And then... the hiccups arrived."),
    ('p2', 'pappu', "[excited]Hichki means someone is remembering me! [sure]Arre, it's tested over generations!"),
    ('p3', 'pappu', "[question]Hello, Mausi? [surprised]Hic! [question]Were you thinking of me? [disappointed]No? Achha..."),
    ('k2', 'kaalu', "[sarcastic]Mausi. Bua. Mama. The milkman. His old Masterji. [sure]Fourteen calls."),
    ('t1', 'tara', "[curious]Chacha? [question]How do we know?"),
    ('k3', 'kaalu', "Under your lungs there's a muscle dome called the diaphragm. It pulls air in every time you breathe."),
    ('k4', 'kaalu', "Sometimes it twitches, suddenly. Air rushes in... [surprised]and your vocal cords snap shut. Hic!"),
    ('k5', 'kaalu', "Fizzy drinks, eating fast, gulping air, even laughing hard. [sure]Classic triggers."),
    ('k6', 'kaalu', "[sarcastic]Chacha's bottle was fizzy, freezing, and gone in one gulp. Three out of three."),
    ('k7', 'kaalu', "Now, Tara's test. She asked all fourteen relatives. [disappointed]Nobody was thinking of him."),
    ('k8', 'kaalu', "Then she spent one whole hour thinking about Chacha. On purpose. [sarcastic]Zero hiccups."),
    ('t2', 'tara', "[joy]Writing it down, Chacha!"),
    ('d1', 'dadi', "[kind]When families lived far apart, with no phones, a hichki was a sweet way to feel close."),
    ('d2', 'dadi', "[kind]Someone, somewhere, is thinking of you."),
    ('k9', 'kaalu', "It's a lovely idea. [thinking]But look how it's built. It can never be wrong. Somebody always might be thinking of you."),
    ('k10', 'kaalu', "[sure]And a claim that can never be wrong... can never be checked."),
    ('d3', 'dadi', "[kind]Paani, beta. Dheere dheere. Small sips."),
    ('p4', 'pappu', "[surprised]Arre... they stopped!"),
    ('p5', 'pappu', "[question]Hello? Mausi? [shock]You were thinking of me? Just now?"),
    ('p6', 'pappu', "[shock]She remembered me... [surprised]and NO hiccup!"),
    ('k11', 'kaalu', "Kaalu's Rule number fifteen. If a claim can't be checked, it can't be trusted."),
    ('k12', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

GOLD = (0.98, 0.86, 0.45)
GREEN = (0.6, 0.95, 0.6)
BLUE = (0.6, 0.85, 0.95)
RED = (1, 0.6, 0.5)
PINK = (0.98, 0.7, 0.8)


def sa(k, a, b=None):
    return smooth(k * 6 - a) if b is None else smooth(k * b - a)


# ---------------------------------------------------------------- SFX for this episode
_sfx0 = score.Mix.sfx_at


def _sfx(self, t, name):
    SR = score.SR
    if name == 'hic':          # a little comic throat click: noise tick + short rising chirp
        m = int(0.16 * SR); tm = np.arange(m) / SR
        tick = score.lp(self.rng.standard_normal(m), 2500) * np.exp(-tm * 90)
        chirp = np.sin(2 * np.pi * np.cumsum(260 + 900 * tm) / SR) * np.exp(-tm * 30)
        self.add(self.sfx, t, tick * 0.8 + chirp * 0.6, 0.12)
    elif name == 'fizz':       # bottle cap off: psshh
        m = int(0.9 * SR); tm = np.arange(m) / SR
        n = self.rng.standard_normal(m)
        self.add(self.sfx, t, (score.lp(n, 7000) - score.lp(n, 2500)) * np.exp(-tm * 4) * (tm > 0.02), 0.10)
    elif name == 'glug':       # gulp gulp gulp
        for k in range(5):
            mm = int(0.22 * SR); tm = np.arange(mm) / SR
            self.add(self.sfx, t + k * 0.3, np.sin(2 * np.pi * np.cumsum(330 - 200 * tm / 0.22) / SR) * np.sin(np.pi * tm / 0.22), 0.08)
    elif name == 'ring':       # old phone ring: two trills
        for c in (0.0, 1.2):
            mm = int(0.8 * SR); tm = np.arange(mm) / SR
            s = (np.sin(2 * np.pi * 1300 * tm) + np.sin(2 * np.pi * 1650 * tm)) * (np.sin(2 * np.pi * 20 * tm) > 0)
            self.add(self.sfx, t + c, score.lp(s, 4000) * adsr_(mm), 0.035)
    elif name == 'dial':       # phone keypad beeps
        for k in range(6):
            mm = int(0.09 * SR); tm = np.arange(mm) / SR
            f = 700 + 150 * (k % 3)
            self.add(self.sfx, t + k * 0.13, (np.sin(2 * np.pi * f * tm) + np.sin(2 * np.pi * (f * 1.7) * tm)) * 0.5, 0.03)
    else:
        _sfx0(self, t, name)


def adsr_(m):
    e = np.ones(m)
    a = int(m * 0.05)
    e[:a] = np.linspace(0, 1, a)
    e[-a:] = np.linspace(1, 0, a)
    return e


score.Mix.sfx_at = _sfx


# ---------------------------------------------------------------- hiccup helpers
def bump(tl, times, w=0.28):
    """1 just after each hiccup time, decaying fast."""
    v = 0.0
    for h in times:
        if 0 <= tl - h < w:
            v = max(v, 1 - (tl - h) / w)
    return v


def hic_jump(times, amt=0.32):
    return lambda tl, d: amt * bump(tl, times)


def hic_pops(times, x, y, size=78):
    """'HIC!' bursts beside a head at each hiccup."""
    def fx(ctx, tl, tg, d):
        for j, h in enumerate(times):
            u = tl - h
            if not (0 <= u < 0.75):
                continue
            a = math.sin(min(u / 0.75, 1) * math.pi) ** 0.6
            sc = 0.7 + 0.5 * smooth(u / 0.18)
            dx = 70 if j % 2 == 0 else -70
            ctx.save(); ctx.translate(x + dx, y - 60 * u); ctx.rotate(0.18 if dx > 0 else -0.18)
            for r in (1.0, 1.35):   # two little shock rings
                ctx.arc(0, -size * 0.3, size * 0.9 * r * sc, -2.4, -0.7)
                setc(ctx, (1, 1, 1, 0.5 * a * (1.6 - r))); ctx.set_line_width(5); ctx.stroke()
            _text(ctx, 'HIC!', 0, 0, size * sc, '#ffe066', outline='#3a2a10', alpha=a)
            ctx.restore()
    return fx


def both(*fns):
    def fx(ctx, tl, tg, d):
        for f in fns:
            if f:
                f(ctx, tl, tg, d)
    return fx


# ---------------------------------------------------------------- props
def _bottle(ctx, x, y, s, rot=0.0, level=1.0, fizz=0.0, t=0.0):
    """Glass cold-drink bottle; (x, y) is the grip point; rot tips it (negative = toward the mouth on the left)."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.translate(0, -40)
    body = [(-24, 60), (-24, -40), (-14, -70), (-10, -110), (10, -110), (14, -70), (24, -40), (24, 60)]
    ctx.move_to(*body[0])
    for p in body[1:]:
        ctx.line_to(*p)
    ctx.close_path()
    ctx.set_source(lin_grad(-24, 0, 24, 0, [(0, '#3a2414'), (0.45, '#6b4128'), (1, '#2a180c')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    if level < 1:   # empty part of the glass
        top = -110 + 170 * (1 - level) if level > 0 else 60
        ctx.rectangle(-23, -109, 46, top + 109)
        setc(ctx, (0.55, 0.78, 0.62, 0.85)); ctx.fill()
    ctx.rectangle(-24, -20, 48, 36); setc(ctx, '#e03b2e'); ctx.fill()
    _text(ctx, 'FIZZ', 0, 8, 20, '#ffffff')
    ctx.rectangle(-12, -118, 24, 10); setc(ctx, '#c9a227'); ctx.fill()
    ctx.move_to(-14, 40); ctx.line_to(-14, -30); setc(ctx, (1, 1, 1, 0.35)); ctx.set_line_width(5); ctx.stroke()
    if fizz > 0:
        for i in range(8):
            ph = (t * 1.4 + i / 8) % 1
            ellipse(ctx, -8 + (i % 3) * 8 + math.sin(t * 6 + i) * 3, -110 - ph * 70, 4, 4)
            setc(ctx, (1, 1, 1, 0.7 * fizz * (1 - ph))); ctx.fill()
    ctx.restore()


def bottle_prop(rot=0.0, level=1.0, fizz=0.0):
    """Actor prop: bottle in the right hand. rot/level/fizz may be functions of (tl, d)."""
    def outer(tl, d):
        r, lv, fz = V(rot, tl, d), V(level, tl, d), V(fizz, tl, d)

        def p(ctx, hands, s, lw, t):
            _bottle(ctx, hands[1][0], hands[1][1], s * 1.3, r, lv, fz, t)
        return p
    return outer


def _phone(ctx, x, y, s, ring=0.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.25 + ring * 0.12 * math.sin(t * 60)); ctx.scale(s, s)
    ctx.new_path()
    rr = 10
    ctx.arc(-22 + rr, -50 + rr, rr, math.pi, 1.5 * math.pi); ctx.arc(22 - rr, -50 + rr, rr, 1.5 * math.pi, 0)
    ctx.arc(22 - rr, 50 - rr, rr, 0, 0.5 * math.pi); ctx.arc(-22 + rr, 50 - rr, rr, 0.5 * math.pi, math.pi)
    ctx.close_path()
    fill_stroke(ctx, '#2b2b33', 4, LINE)
    ctx.rectangle(-16, -40, 32, 70); setc(ctx, '#7fd3ff' if ring else '#4a90b8'); ctx.fill()
    ctx.restore()


def phone_prop(ring=0.0):
    def outer(tl, d):
        rg = V(ring, tl, d)

        def p(ctx, hands, s, lw, t):
            _phone(ctx, hands[1][0] + 25 * s, hands[1][1] - 110 * s, s * 0.95, rg, t)
        return p
    return outer


def glass_prop(ctx, hands, s, lw, t):
    """Steel tumbler of water in the right hand."""
    x, y = hands[1][0], hands[1][1] - 30 * s
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-26, -40); ctx.line_to(26, -40); ctx.line_to(20, 40); ctx.line_to(-20, 40); ctx.close_path()
    ctx.set_source(lin_grad(-26, 0, 26, 0, [(0, '#9aa3ad'), (0.4, '#eef2f5'), (0.6, '#c9d0d8'), (1, '#7d8792')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ellipse(ctx, 0, -40, 26, 7); setc(ctx, '#8fd0ff'); ctx.fill()
    ctx.restore()


NAMES = ['Mausi', 'Bua', 'Mama', 'Chachi', 'Milkman', 'Masterji', 'Pinky', 'Golu',
         'Tailor', 'Dr. Gupta', 'Bablu', 'Sharma ji', 'Cousin Raju', 'Neighbour']


def call_list(x0, y0, t0, per):
    """Pappu's notepad: 14 names, each crossed out in red as the calls fail."""
    def fx(ctx, tl, tg, d):
        a = smooth((tl - t0 + 0.6) / 0.5)
        if a < 0.01:
            return
        ctx.save(); ctx.translate(x0, y0); ctx.rotate(-0.04)
        ctx.rectangle(0, 0, 380, 640)
        ctx.set_source(lin_grad(0, 0, 0, 640, [(0, (1, 0.98, 0.88, a)), (1, (0.96, 0.92, 0.78, a))])); ctx.fill_preserve()
        setc(ctx, (0.25, 0.18, 0.12, a)); ctx.set_line_width(4); ctx.stroke()
        _text(ctx, 'WHO REMEMBERS ME?', 190, 50, 30, '#a8261e', alpha=a)
        for i, n in enumerate(NAMES):
            yy = 100 + i * 38
            _text(ctx, f'{i + 1}. {n}', 30, yy + 12, 26, '#2a2a40', font='Kalam', anchor='l', alpha=a)
            c = smooth((tl - t0 - i * per) / 0.2)
            if c > 0:
                ctx.move_to(24, yy + 2); ctx.line_to(24 + 300 * c, yy + 4)
                setc(ctx, (0.85, 0.15, 0.12, 0.9 * a)); ctx.set_line_width(4); ctx.stroke()
                _text(ctx, 'NO', 345, yy + 12, 24, '#d0281e', font='Kalam', alpha=a * c)
        ctx.restore()
    return fx


def family_photo(x, y, sc=1.0):
    """Old sepia family photo in a wooden frame, with a little marigold garland."""
    def fx(ctx, tl, tg, d):
        ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
        ctx.rectangle(-150, -110, 300, 220); fill_stroke(ctx, '#6e4524', 5, LINE)
        ctx.rectangle(-126, -88, 252, 176)
        ctx.set_source(lin_grad(0, -88, 0, 88, [(0, '#e9d5a8'), (1, '#c9a978')])); ctx.fill()
        for i, (px, h) in enumerate(((-80, 70), (-30, 90), (25, 84), (80, 62))):   # four sepia figures
            ellipse(ctx, px, 40 - h, 17, 19); setc(ctx, '#7a5a3a'); ctx.fill()
            ctx.move_to(px - 26, 88); ctx.curve_to(px - 26, 30 - h * 0.3, px + 26, 30 - h * 0.3, px + 26, 88)
            setc(ctx, '#8d6c48'); ctx.fill()
        for i in range(11):   # garland
            gx = -140 + i * 28
            gy = -110 + 30 * math.sin(i / 10 * math.pi)
            ellipse(ctx, gx, gy, 13, 13); setc(ctx, '#f29b1d' if i % 2 else '#f6c33a'); ctx.fill()
        ctx.restore()
    return fx


def heart_float(x, y, t0):
    """Little warm hearts drifting up (the sweet side of the belief)."""
    def fx(ctx, tl, tg, d):
        for i in range(6):
            ph = ((tl - t0) * 0.35 + i / 6) % 1
            if tl < t0:
                return
            a = math.sin(ph * math.pi) * 0.8 * smooth((tl - t0) / 0.8)
            hx, hy, r = x + math.sin(ph * 6 + i) * 60 + (i - 2.5) * 30, y - ph * 320, 14 + 6 * (i % 2)
            ctx.move_to(hx, hy + r)
            ctx.curve_to(hx - r * 2, hy - r * 0.2, hx - r, hy - r * 1.6, hx, hy - r * 0.6)
            ctx.curve_to(hx + r, hy - r * 1.6, hx + r * 2, hy - r * 0.2, hx, hy + r)
            setc(ctx, (0.95, 0.4, 0.5, a)); ctx.fill()
    return fx


# ---------------------------------------------------------------- chalk boards
def board_diaphragm(ctx, t, k):
    """Lungs, the diaphragm dome under them, the vocal-cord door at the throat: twitch, slam, HIC."""
    ctext(ctx, 'THE HICCUP MACHINE', 540, 400, 62, sa(k, 0))
    a = sa(k, 0.4)
    # head, neck, torso outline
    ctx.arc(540, 560, 80, 0, 2 * math.pi); setc(ctx, CHALK + (0.85 * a,)); ctx.set_line_width(6); ctx.stroke()
    chalk_line(ctx, [(505, 635), (505, 720), (330, 780), (300, 1300)], a, 6)
    chalk_line(ctx, [(575, 635), (575, 720), (750, 780), (780, 1300)], a, 6)
    # windpipe
    b = sa(k, 0.9)
    chalk_line(ctx, [(530, 660), (530, 860)], b, 5, BLUE); chalk_line(ctx, [(550, 660), (550, 860)], b, 5, BLUE)
    # lungs
    for sx in (-1, 1):
        pts = [(540 + sx * 20, 860)] + [(540 + sx * (40 + 130 * math.sin(u / 12 * math.pi) ** 0.7),
                                         850 + 250 * u / 12) for u in range(13)] + [(540 + sx * 30, 1100)]
        chalk_line(ctx, pts, b, 6, PINK)
    ctext(ctx, 'lungs', 360, 900, 42, b, col=PINK)
    # twitch cycle (once the twitch stage starts)
    on = sa(k, 2.4)
    ph = (t / 1.7) % 1
    jerk = on * math.exp(-ph * 14)
    # diaphragm dome
    c = sa(k, 1.6)
    dy = 70 * jerk
    pts = [(300 + i * 24, 1150 + dy * math.sin(i / 20 * math.pi) - 90 * math.sin(i / 20 * math.pi)) for i in range(21)]
    chalk_line(ctx, pts, c, 10, GOLD)
    ctext(ctx, 'diaphragm', 540, 1230 + dy * 0.5, 50, c, col=GOLD)
    ctext(ctx, '(a muscle dome)', 540, 1280 + dy * 0.5, 36, c, col=GOLD)
    # air rushing in down the windpipe
    if jerk > 0.05:
        for j in range(3):
            yy = 600 + 200 * (1 - jerk) + j * 40
            chalk_line(ctx, [(540, yy), (540, yy + 30)], jerk, 5, BLUE)
    # vocal cords: two flaps at the throat that slam shut just after the twitch
    d = sa(k, 3.0)
    shut = d * min(1, jerk * 3) if on > 0 else 0
    gap = 26 * (1 - shut)
    chalk_line(ctx, [(490, 690), (540 - gap, 700)], d, 7, RED)
    chalk_line(ctx, [(590, 690), (540 + gap, 700)], d, 7, RED)
    ctext(ctx, 'vocal cords', 800, 700, 42, d, col=RED)
    chalk_line(ctx, [(700, 690), (600, 695)], d, 4, RED)
    if on > 0 and jerk > 0.25:
        ctext(ctx, 'HIC!', 330, 640, 80 + 30 * jerk, jerk, col=(1, 0.95, 0.5))
    ctext(ctx, 'twitch + cords snap shut = HIC', 540, 1430, 54, sa(k, 4.6), col=GREEN)


def _fizzy(ctx, x, y, a, t):
    chalk_line(ctx, [(x - 30, y + 90), (x - 30, y - 20), (x - 14, y - 60), (x - 14, y - 90), (x + 14, y - 90),
                     (x + 14, y - 60), (x + 30, y - 20), (x + 30, y + 90), (x - 30, y + 90)], a, 6, CHALK)
    for i in range(6):
        ph = (t * 1.2 + i / 6) % 1
        ellipse(ctx, x - 12 + (i % 3) * 12, y - 95 - ph * 80, 6, 6)
        setc(ctx, BLUE + (0.8 * a * (1 - ph),)); ctx.set_line_width(3); ctx.stroke()


def board_triggers(ctx, t, k):
    """Classic hiccup triggers, then Pappu's bottle ticks all three boxes."""
    ctext(ctx, 'CLASSIC TRIGGERS', 540, 400, 62, sa(k, 0))
    # fizzy drink
    a = sa(k, 0.5)
    _fizzy(ctx, 300, 640, a, t)
    ctext(ctx, 'fizzy drinks', 300, 790, 44, a, col=BLUE)
    # eating fast: plate + speed lines
    b = sa(k, 1.1)
    ellipse(ctx, 780, 650, 110, 40); setc(ctx, CHALK + (0.85 * b,)); ctx.set_line_width(6); ctx.stroke()
    for j in range(3):
        chalk_line(ctx, [(620, 600 + j * 30), (660 - 10 * j, 600 + j * 30)], b, 5, GOLD)
    sp = math.sin(t * 14) * 10
    ellipse(ctx, 780 + sp, 630, 40, 16); setc(ctx, GOLD + (0.7 * b,)); ctx.fill()
    ctext(ctx, 'eating fast', 780, 790, 44, b, col=GOLD)
    # gulping air
    c = sa(k, 1.7)
    for j in range(4):
        ph = (t * 0.8 + j / 4) % 1
        chalk_line(ctx, [(200 + ph * 200, 980 + j * 30), (240 + ph * 200, 980 + j * 30)], c * (1 - ph), 5, BLUE)
    ctext(ctx, 'gulping air', 300, 1120, 44, c, col=BLUE)
    # laughing hard
    d = sa(k, 2.2)
    ctx.arc(780, 1000, 70, 0, 2 * math.pi); setc(ctx, CHALK + (0.85 * d,)); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(780, 1010, 40, 0.1, math.pi - 0.1); setc(ctx, CHALK + (0.85 * d,)); ctx.stroke()
    ctext(ctx, 'HA HA', 900 + math.sin(t * 9) * 6, 930, 40, d, col=PINK)
    ctext(ctx, 'laughing hard', 780, 1120, 44, d, col=PINK)
    # Pappu's bottle: three ticks
    e = sa(k, 3.2, 6)
    chalk_line(ctx, [(160, 1200), (920, 1200)], e, 4)
    ctext(ctx, "Chacha's bottle:", 540, 1270, 50, e, col=GOLD)
    for i, (word, col) in enumerate((('fizzy', BLUE), ('freezing', CHALK), ('one gulp', PINK))):
        x = 230 + i * 310
        f = sa(k, 3.6 + i * 0.4)
        ctext(ctx, word, x, 1360, 46, f, col=col)
        chalk_line(ctx, [(x - 40, 1410), (x - 10, 1440), (x + 50, 1380)], f, 8, GREEN)
    ctext(ctx, '3 out of 3!', 540, 1520, 60, sa(k, 5.0), col=GREEN)


def _phone_icon(ctx, x, y, a, col=CHALK):
    chalk_line(ctx, [(x - 16, y - 28), (x + 16, y - 28), (x + 16, y + 28), (x - 16, y + 28), (x - 16, y - 28)], a, 4, col)


def board_test(ctx, t, k):
    """Tara's test: 14 relatives, nobody remembering; one hour of remembering, zero hiccups."""
    ctext(ctx, "TARA'S TEST", 540, 400, 66, sa(k, 0))
    ctext(ctx, 'Test 1: who was thinking of him?', 540, 500, 44, sa(k, 0.3), col=GOLD)
    for i in range(14):
        a = sa(k, 0.5 + i * 0.1)
        x, y = 200 + (i % 7) * 113, 600 + (i // 7) * 110
        _phone_icon(ctx, x, y, a)
        x_ = sa(k, 1.0 + i * 0.1)
        chalk_line(ctx, [(x - 22, y - 22), (x + 22, y + 22)], x_, 5, RED)
        chalk_line(ctx, [(x + 22, y - 22), (x - 22, y + 22)], x_, 5, RED)
    ctext(ctx, 'rememberers: 0 / 14', 540, 830, 52, sa(k, 2.6), col=RED)
    b = sa(k, 3.0)
    chalk_line(ctx, [(160, 890), (920, 890)], b, 4)
    ctext(ctx, 'Test 2: one hour thinking of Chacha', 540, 960, 44, b, col=GOLD)
    # clock with sweeping hand
    c = sa(k, 3.3)
    ctx.arc(330, 1150, 110, 0, 2 * math.pi); setc(ctx, CHALK + (0.85 * c,)); ctx.set_line_width(6); ctx.stroke()
    sweep = 2 * math.pi * min(1, max(0, (k - 0.55) / 0.3))
    ctx.move_to(330, 1150); ctx.arc(330, 1150, 100, -math.pi / 2, -math.pi / 2 + sweep); ctx.close_path()
    setc(ctx, GOLD + (0.25 * c,)); ctx.fill()
    chalk_line(ctx, [(330, 1150), (330 + 90 * math.sin(sweep), 1150 - 90 * math.cos(sweep))], c, 6, GOLD)
    ctext(ctx, '1 hour', 330, 1320, 44, c, col=GOLD)
    d = sa(k, 4.2)
    ctext(ctx, 'hiccups:', 740, 1120, 50, d)
    ctext(ctx, '0', 740, 1250, 130, d, col=GREEN)
    ctext(ctx, 'Remembering does NOT cause hiccups', 540, 1450, 46, sa(k, 5.0), col=GREEN)


def board_never(ctx, t, k):
    """A claim that can't ever be wrong can't ever be checked."""
    ctext(ctx, 'CAN IT BE WRONG?', 540, 400, 66, sa(k, 0))
    a = sa(k, 0.5)
    chalk_line(ctx, [(540, 480), (540, 1250)], a, 4)
    ctext(ctx, '"Someone MIGHT be', 300, 540, 42, a, col=PINK)
    ctext(ctx, 'thinking of you"', 300, 590, 42, a, col=PINK)
    ctext(ctx, '"Fizzy gulps', 780, 540, 42, a, col=BLUE)
    ctext(ctx, 'cause hiccups"', 780, 590, 42, a, col=BLUE)
    # left: every outcome says "yes" — a cloud of question marks
    b = sa(k, 1.2)
    r = _rng(15)
    for i in range(9):
        ctext(ctx, '?', 180 + r.uniform(0, 240), 700 + r.uniform(0, 260) + math.sin(t * 2 + i) * 8, 50 + r.uniform(0, 30), b,
              col=PINK)
    ctext(ctx, 'hiccup? "yes!"', 300, 1030, 40, sa(k, 1.8), col=CHALK)
    ctext(ctx, 'no hiccup? "maybe!"', 300, 1080, 40, sa(k, 2.1), col=CHALK)
    ctext(ctx, "can't be checked", 300, 1190, 46, sa(k, 2.6), col=RED)
    # right: gulp vs sip test with a result
    c = sa(k, 3.0)
    _fizzy(ctx, 690, 800, c, t)
    ctext(ctx, 'gulp', 690, 930, 40, c, col=BLUE)
    chalk_line(ctx, [(860, 720), (850, 890), (920, 890), (910, 720)], c, 6, BLUE)
    ctext(ctx, 'sip', 885, 930, 40, c, col=BLUE)
    ctext(ctx, 'count the hics!', 780, 1040, 40, sa(k, 3.5))
    ctext(ctx, 'CAN be tested', 780, 1190, 46, sa(k, 3.9), col=GREEN)
    ctext(ctx, "Can't be wrong = can't be tested", 540, 1420, 50, sa(k, 4.8), col=GOLD)


scisets.BOARDS.update(hic_machine=board_diaphragm, hic_triggers=board_triggers, hic_test=board_test, hic_never=board_never)

# ---------------------------------------------------------------- shots
FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
PAPPU_SHOP = (560, 1700)
K_COUNTER = lambda **k: Actor('kaalu', 'sit', at=(880, 1330), scale=0.75, **k)
DRINK = ((0.12, 0.08), (0.35, -2.85))      # right hand up at the mouth
PHONE = ((0.12, 0.08), (0.2, -2.95))       # right hand at the ear

# hiccup moments (seconds into each line, read from the voice files)
P1_HICS = [1.4, 2.25]
P3_HICS = [1.5]

# ---- title: the store on a hot afternoon, Kaalu on the counter
EP.shot('title', dur=6.6, set='store', cam=move((540, 1100, 1.0), (560, 1150, 1.1)), music='intro',
        sfx=[(0.3, 'birds'), (0.6, 'shutter')],
        actors=[K_COUNTER(eye=0.6, smile=0.3, look=(-0.4, -0.2))])

# ---- cold open: the whole bottle in one go, then HIC
GULP_END = 2.4
MOUTH = (558, 935)


def bottle_at_mouth(ctx, rot, level, t):
    L = 195
    _bottle(ctx, MOUTH[0] - L * math.sin(rot), MOUTH[1] + L * math.cos(rot), 1.3, rot, level, 1.0, t)
EP.shot('gulp', dur=GULP_END + 0.4, set='store', music='playful', cam=move((560, 1150, 1.15), (560, 1130, 1.3)),
        sfx=[(0.2, 'fizz'), (0.7, 'glug')],
        fx=lambda ctx, tl, tg, d: bottle_at_mouth(ctx, -2.15 + 0.12 * smooth(tl / 0.5),
                                                  max(0.0, 1 - max(0.0, tl - 0.5) / 1.7), tg),
        actors=[Actor('pappu', 'stand', at=PAPPU_SHOP, scale=1.0, arms=DRINK, expr='happy', look=(0, -0.6), tilt=-0.1),
                K_COUNTER(eye=1.0, smile=0.0, look=(-0.8, -0.3))])
EP.shot('hic', lines=['p1'], pre=0.2, post=0.6, set='store', music='playful',
        cam=move((560, 1150, 1.3), (570, 1120, 1.4)),
        sfx=[(0.2 + h, 'boing') for h in P1_HICS[:1]],
        fx=hic_pops([0.2 + h for h in P1_HICS], 560, 900),
        actors=[Actor('pappu', 'stand', at=PAPPU_SHOP, scale=1.0,
                      arms=lambda tl, d: 'relax' if tl < 0.2 + P1_HICS[0] else ('cheer' if tl > 3.0 else 'shrug'),
                      prop=bottle_prop(rot=0.15, level=0.0),
                      expr=lambda tl, d: 'joy' if tl < 1.5 else ('shock' if tl < 3.0 else 'joy'), look=(0, 0.2),
                      jump=hic_jump([0.2 + h for h in P1_HICS], 0.4)),
                K_COUNTER(eye=lambda tl, d: 0.4 if bump(tl, [0.2 + h for h in P1_HICS], 0.5) else 0.7, smile=0.1,
                          look=(-0.8, 0))])

# ---- the belief: hichki means someone remembers you
EP.shot('belief', lines=['k1', 'p2'], pre=0.3, post=0.6, set='store', music='playful',
        cam=move((560, 1150, 1.1), (560, 1170, 1.2)), sfx=[(1.0, 'hic'), (3.6, 'hic')],
        fx=hic_pops([1.0, 3.6], 560, 900, 64),
        actors=[Actor('pappu', 'stand', at=PAPPU_SHOP, scale=1.0, look=(0.3, 0.2),
                      arms=lambda tl, d: 'down' if tl < 5.0 else 'point_up',
                      expr=lambda tl, d: 'worried' if tl < 5.0 else 'proud',
                      jump=hic_jump([1.0, 3.6], 0.3)),
                K_COUNTER(eye=0.5, smile=0.4, look=(-0.8, 0))])

# ---- fourteen phone calls
EP.shot('calls', lines=['p3', 'k2'], pre=0.4, post=0.8, set='store', music='tension',
        card='Calls made: 14 · Confirmed rememberers: 0',
        cam=fixed(540, 1150, 1.05), sfx=[(0.0, 'dial'), (0.4 + P3_HICS[0], 'boing'), (7.0, 'hic')],
        fx=both(call_list(60, 820, 1.0, 0.62), hic_pops([0.4 + P3_HICS[0], 7.0], 700, 960, 60)),
        actors=[Actor('pappu', 'stand', at=(720, 1700), scale=1.0, arms=PHONE, prop=phone_prop(),
                      expr=lambda tl, d: 'curious' if tl < 4.0 else 'worried', look=(-0.3, 0), turn=-0.2,
                      sweat=lambda tl, d: min(1, tl / 8), jump=hic_jump([0.4 + P3_HICS[0], 7.0], 0.3)),
                Actor('kaalu', 'sit', at=(960, 1330), scale=0.7, eye=0.5, smile=0.4, look=(-0.8, -0.2))])

# ---- Tara asks
EP.shot('tara_asks', lines=['t1'], pre=0.4, post=0.8, set='store', music='reveal',
        cam=move((420, 1150, 1.05), (380, 1200, 1.15)), sfx=[(0.2, 'pop'), (1.9, 'hic')],
        fx=hic_pops([1.9], 560, 920, 60),
        actors=[Actor('pappu', 'stand', at=PAPPU_SHOP, scale=1.0, arms=PHONE, prop=phone_prop(), expr='worried',
                      look=(-0.8, 0.3), turn=-0.4, jump=hic_jump([1.9], 0.3)),
                K_COUNTER(eye=0.8, smile=0.5, look=(-0.8, 0.2)),
                Actor('tara', 'stand', at=(250, 1960), scale=1.05, front=True, arms='book_point', book=True, expr='curious',
                      look=(-0.2, -0.7), turn=0.35, tilt=0.06)])

# ---- Kaalu's Lab
EP.shot('lab_machine', lines=['k3', 'k4'], pre=1.0, post=1.2, board='hic_machine', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_triggers', lines=['k5', 'k6'], pre=0.4, post=1.2, board='hic_triggers', k=FILL,
        sfx=[(0.5, 'chalk'), (6.5, 'ting')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_test', lines=['k7', 'k8'], pre=0.4, post=0.8, board='hic_test', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('tara_writes', lines=['t2'], pre=0.3, post=0.7, set='courtyard', music='playful',
        cam=fixed(540, 1300, 1.15), sfx=[(0.2, 'pop')],
        actors=[Actor('tara', 'stand', at=(540, 1900), scale=1.05, arms='book', book=True, expr='joy', look=(0, -0.2),
                      jump=lambda tl, d: 0.2 * abs(math.sin(tl * 4)) if tl < 1.2 else 0),
                Actor('kaalu', 'sit', at=(860, 1800), scale=0.7, eye=0.6, smile=0.5, look=(-0.6, -0.3))])

# ---- why did people believe it? Dadi and the old family photo
EP.shot('dadi', lines=['d1', 'd2'], pre=0.6, post=0.6, set='courtyard', music='calm', fade=True,
        card='Far away family, no phones',
        cam=move((440, 1250, 1.1), (420, 1230, 1.25)),
        props_front=[('charpai', 400, 1500, 1.0)], fx=both(family_photo(760, 1000, 0.8), heart_float(760, 960, 8.0)),
        actors=[Actor('dadi', 'sit', at=(400, 1816), scale=1.0, arms='grip', expr='kind', look=(0.7, -0.6), turn=0.2),
                Actor('tara', 'stand', at=(860, 1900), scale=0.95, arms='book', book=True, expr='happy', look=(-0.8, -0.3), turn=-0.3)])
EP.shot('lab_never', lines=['k9', 'k10'], pre=0.5, post=1.2, board='hic_never', k=FILL, flash=0.3, music='playful',
        card="Can it be wrong? If not, it can't be tested.",
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- punchline: slow sips stop the hiccups; then Mausi calls
EP.shot('sips', lines=['d3', 'p4'], pre=0.4, post=0.6, set='store', music='calm', fade=True,
        cam=move((540, 1150, 1.05), (560, 1150, 1.15)), sfx=[(0.6, 'hic'), (2.6, 'gulp'), (3.4, 'gulp')],
        fx=hic_pops([0.6], 700, 920, 60),
        actors=[Actor('dadi', 'stand', at=(280, 1880), scale=0.97, front=True, arms='give', expr='kind', look=(0.6, -0.4),
                      turn=0.3),
                Actor('pappu', 'stand', at=(680, 1700), scale=1.0, look=(-0.4, 0.1), turn=-0.2,
                      arms=lambda tl, d: DRINK if 2.0 < tl < 4.2 else 'give', prop=lambda tl, d: glass_prop,
                      expr=lambda tl, d: 'worried' if tl < 2.0 else ('thinking' if tl < 4.4 else 'shock'),
                      jump=hic_jump([0.6], 0.3)),
                Actor('kaalu', 'sit', at=(960, 1330), scale=0.7, eye=0.6, smile=0.4, look=(-0.6, -0.2))])
EP.shot('mausi', lines=['p5', 'p6'], pre=1.8, post=1.0, set='store', music='reveal',
        card='No hiccup.',
        cam=move((560, 1150, 1.15), (560, 1130, 1.35)), sfx=[(0.1, 'ring')],
        actors=[Actor('pappu', 'stand', at=PAPPU_SHOP, scale=1.0, arms=lambda tl, d: 'give' if tl < 1.4 else PHONE,
                      prop=phone_prop(ring=lambda tl, d: 1.0 if tl < 1.4 else 0.0),
                      expr=lambda tl, d: 'curious' if tl < 3.0 else ('shock' if tl < 5.6 else 'thinking'),
                      look=(0, 0.1), squash=lambda tl, d: 0.2 if tl > 5.6 else 0),
                K_COUNTER(eye=0.6, smile=0.6, look=(-0.8, -0.1))])

# ---- Kaalu's Rule
EP.shot('end', lines=['k11', 'k12'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
