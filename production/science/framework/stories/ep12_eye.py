"""The Ways of Superstitions, Season 2, Episode 12: The Left Eye Alert (a twitching left eye means bad news).

Self-contained like the Season 1 parallel episodes: new boards, props and Hindi words are registered from this file
at import, and the one-eye twitch / sleep mask is a small wrapper around people._eye, so the shared wos/ stays untouched.
"""
import math
import cairo
from wos.engine import *
from wos import scisets, hindi, people
from wos.scisets import ctext, chalk_line, _rng, CHALK, _text
from wos.sets import PROPS

# New Hindi words for this episode (merge into wos/hindi.py WORDS when the shared framework is updated)
hindi.WORDS.update({'amma': 'अम्मा'})
hindi.EDGE.update({'amma': 'Um-maa'})

EP = Episode(
    id='wos12', title='The Left Eye Alert', subtitle='The Ways of Superstitions · Episode 12',
    nugget="Twitch, twitch. How many cups of chai was that?",
    nugget_sub="Kaalu's Rule #12. A twitching eyelid is a tired muscle, not a fortune teller.",
    source='', tod='morning', rain=False, seed=22,
    quotes=[("Eyelid myokymia is a common, harmless twitch of the muscle around the eye. Tiredness, stress, "
             "caffeine and eye strain set it off, and it usually goes away on its own.",
             "Cleveland Clinic: eyelid twitch (myokymia)"),
            ("See a doctor if the twitch lasts more than a few weeks, closes the eyelid fully, "
             "or spreads to other parts of the face.",
             "American Academy of Ophthalmology: eyelid twitching")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu', "[shock]Cancel the order! Cancel! [scared]Arre baap re, my left eye is jumping!"),
    ('k1', 'kaalu', "[sarcastic]Eleven at night. Chai glass number nine."),
    ('p2', 'pappu', "[upset]Left eye means trouble, Amma! [sure]Right eye means good news. Everyone knows!"),
    ('d1', 'dadi', "[sure]For women, it's the opposite."),
    ('t1', 'tara', "[curious]So the eye checks if you're a man or a woman... [surprised]and THEN decides the future? [question]How do we know?"),
    ('k2', 'kaalu', "[sarcastic]Very clever eye. It should open its own shop."),
    ('k3', 'kaalu', "That flicker is a tiny ring of muscle around the eyelid, firing on its own. [sure]Doctors call it myokymia."),
    ('k4', 'kaalu', "Its favourite causes are boring. Too little sleep. Too much stress. Too much caffeine. [sarcastic]Too much phone."),
    ('k4b', 'kaalu', "[sure]Tara counted. Every twitch day... four hours of sleep. [sarcastic]And nine chais."),
    ('k5', 'kaalu', "[sure]Chacha, your eye isn't predicting the future. [sarcastic]It's filing a complaint."),
    ('d2', 'dadi', "[kind]A twitch you can feel, but can't control... [sure]feels like the body is trying to say something."),
    ('k6', 'kaalu', "And then something happens that day... [sarcastic]because something happens every day. [sure]The brain glues the two together."),
    ('k7', 'kaalu', "Now the useful part. [sure]If a twitch lasts for weeks, or spreads across the face, see a doctor."),
    ('k8', 'kaalu', "That night. One chai. Phone away. Bed at ten."),
    ('p3', 'pappu', "[joy]Eight hours sleep... and the eye is quiet! [excited]Hey Bhagwan, it's a miracle!"),
    ('k9', 'kaalu', "[sarcastic]It's called sleep."),
    ('p4', 'pappu', "[joy]And the order came anyway! [excited]Arre wah! Boring explanation, good business!"),
    ('k10', 'kaalu', "Kaalu's Rule number twelve. Check the boring explanation first."),
    ('k11', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

GOLD = (0.98, 0.86, 0.45)
GREEN = (0.6, 0.95, 0.6)
BLUE = (0.6, 0.85, 0.95)
RED = (1, 0.6, 0.5)
PINK = (1.0, 0.72, 0.8)


def sa(k, a, b=None):
    return smooth(k * 6 - a) if b is None else smooth(k * b - a)


# ---------------------------------------------------------------- one-eye twitch and sleep mask
# TActor sets TW while it draws; the wrapped _eye flickers the character's LEFT eye (screen right, side=+1)
# and draws a sleep mask over both eyes. Other actors drawn in the same frame are unaffected.
TW = {'amt': 0.0, 'mask': 0.0}
_eye0 = people._eye


def _eye12(ctx, P, ex, ey, rx, ry, openness, look, side, worried, pup, lw):
    if TW['mask'] > 0.01:
        ctx.save()
        ellipse(ctx, ex, ey + ry * 0.05, rx * 1.45, ry * 1.05)
        ctx.set_source(lin_grad(0, ey - ry, 0, ey + ry, [(0, '#5a5fc8'), (1, '#33378a')]))
        ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(lw); ctx.stroke()
        ctx.move_to(ex - rx * 0.7, ey + ry * 0.1)   # sleepy stitched eye
        ctx.curve_to(ex - rx * 0.3, ey + ry * 0.5, ex + rx * 0.3, ey + ry * 0.5, ex + rx * 0.7, ey + ry * 0.1)
        setc(ctx, (1, 1, 1, 0.85)); ctx.set_line_width(lw * 0.8); ctx.stroke()
        if side < 0:   # strap/bridge between the two eye patches
            ctx.rectangle(ex + rx * 1.3, ey - ry * 0.35, rx * 1.2, ry * 0.6)
            setc(ctx, '#33378a'); ctx.fill()
        ctx.restore()
        return
    amt = TW['amt'] if side > 0 else 0.0
    _eye0(ctx, P, ex, ey, rx, ry, openness * (1 - 0.7 * amt), look, side, worried, pup, lw)
    if amt > 0.01:   # little red flicker marks beside the eye
        for j, ang in enumerate((-0.6, 0.0, 0.6)):
            r0, r1 = rx * 1.45, rx * 1.45 + ry * 0.7
            ctx.move_to(ex + math.cos(ang) * r0, ey + math.sin(ang) * r0)
            ctx.line_to(ex + math.cos(ang) * r1, ey + math.sin(ang) * r1)
            setc(ctx, (0.92, 0.2, 0.2, 0.95 * amt)); ctx.set_line_width(lw * 1.2); ctx.stroke()


people._eye = _eye12


class TActor(Actor):
    def __init__(self, *a, twitch=None, mask=None, **k):
        super().__init__(*a, **k)
        self.twitch, self.mask = twitch, mask

    def draw(self, ctx, tl, tg, d, ep):
        TW['amt'] = V(self.twitch, tl, d) if self.twitch is not None else 0.0
        TW['mask'] = V(self.mask, tl, d) if self.mask is not None else 0.0
        try:
            super().draw(ctx, tl, tg, d, ep)
        finally:
            TW['amt'] = TW['mask'] = 0.0


def twitch(*bursts, rate=13.0):
    """Eyelid flicker during (t0, t1) bursts: fast on/off pulses."""
    def f(tl, d):
        for t0, t1 in bursts:
            if t0 <= tl <= t1:
                return 1.0 if ((tl - t0) * rate) % 1 < 0.5 else 0.15
        return 0.0
    return f


# ---------------------------------------------------------------- chalk boards for this episode
def _face(ctx, cx, cy, r, a, col=CHALK):
    pts = [(cx + math.cos(i / 40 * 2 * math.pi) * r * 0.82, cy + math.sin(i / 40 * 2 * math.pi) * r) for i in range(41)]
    chalk_line(ctx, pts, a, 7, col)


def _chalk_eye(ctx, x, y, w, a, open_=1.0, col=CHALK):
    top = [(x + w * math.cos(math.pi + i / 12 * math.pi), y + w * 0.5 * open_ * math.sin(math.pi + i / 12 * math.pi)) for i in range(13)]
    bot = [(x + w * math.cos(i / 12 * math.pi), y + w * 0.4 * math.sin(i / 12 * math.pi)) for i in range(13)]
    chalk_line(ctx, top, a, 6, col)
    chalk_line(ctx, bot, a, 5, col)
    if open_ > 0.3:
        ellipse(ctx, x, y + 2, w * 0.3, w * 0.3 * min(1, open_))
        setc(ctx, col + (0.85 * a,)); ctx.fill()


def board_muscle(ctx, t, k):
    """The ring muscle around the eye fires on its own: myokymia. Then its boring causes."""
    ctext(ctx, 'EYE TWITCH = MYOKYMIA', 540, 420, 64, sa(k, 0))
    a = sa(k, 0.4)
    cx, cy = 540, 820
    _face(ctx, cx, cy, 300, a)
    fl = 1.0 if (t * 12) % 1 < 0.5 else 0.2
    b = sa(k, 1.0)
    _chalk_eye(ctx, cx - 120, cy - 40, 70, a)
    _chalk_eye(ctx, cx + 120, cy - 40, 70, a, 1 - 0.7 * fl * b)
    # the ring muscle (orbicularis oculi) glows around the left eye (screen right)
    glow = b * (0.55 + 0.45 * fl)
    ctx.set_source(rad_grad(cx + 120, cy - 40, 40, 170, [(0, GOLD + (0.0,)), (0.6, GOLD + (0.35 * glow,)), (1, GOLD + (0,))]))
    ctx.paint()
    ring = [(cx + 120 + math.cos(i / 30 * 2 * math.pi) * 118, cy - 40 + math.sin(i / 30 * 2 * math.pi) * 88) for i in range(31)]
    chalk_line(ctx, ring, b, 9, GOLD)
    chalk_line(ctx, [(cx - 40, cy + 110), (cx, cy + 130), (cx + 40, cy + 110)], a, 6)
    ctext(ctx, 'a tiny ring muscle, firing on its own', 540, 1175, 44, b, col=GOLD)
    # boring causes, one by one
    causes = [('too little sleep', BLUE), ('stress', RED), ('caffeine (chai!)', GOLD), ('too much phone', PINK)]
    for i, (txt, col) in enumerate(causes):
        c = sa(k, 2.6 + i * 0.6)
        y = 1260 + i * 62
        ctext(ctx, '•  ' + txt, 300, y, 50, c, col=col, anchor='l') if False else ctext(ctx, txt, 540, y, 52, c, col=col)
    ctext(ctx, 'Causes: sleep, stress, caffeine, screens', 540, 1530, 44, sa(k, 5.2), col=GREEN)


DATA = [('Mon', 7, 3, 2, False), ('Tue', 4, 9, 6, True), ('Wed', 7, 4, 3, False), ('Thu', 4, 9, 7, True),
        ('Fri', 8, 2, 1, False), ('Sat', 6, 5, 4, False), ('Sun', 4, 9, 6, True)]


def board_week(ctx, t, k):
    """Tara's tally of Pappu's week: twitch days line up with 4 hours sleep and 9 chais."""
    ctext(ctx, "TARA'S DATA: CHACHA'S WEEK", 540, 420, 56, sa(k, 0))
    a = sa(k, 0.3)
    cols = [(170, 'day'), (360, 'sleep'), (540, 'chai'), (720, 'phone'), (900, 'twitch')]
    for x, h in cols:
        ctext(ctx, h, x, 540, 44, a, col=GOLD)
    chalk_line(ctx, [(90, 570), (990, 570)], a, 5)
    for i, (day, sl, ch, ph, tw) in enumerate(DATA):
        b = sa(k, 0.6 + i * 0.35)
        y = 650 + i * 105
        col = RED if tw else CHALK
        ctext(ctx, day, 170, y, 46, b)
        ctext(ctx, f'{sl} h', 360, y, 46, b, col=BLUE if not tw else RED)
        ctext(ctx, str(ch), 540, y, 46, b, col=GOLD if not tw else RED)
        ctext(ctx, f'{ph} h', 720, y, 46, b, col=col)
        ctext(ctx, 'YES' if tw else '-', 900, y, 46, b, col=col)
        if tw:   # circle the twitch rows once all rows are in
            c = sa(k, 3.4)
            pts = [(540 + math.cos(j / 30 * 2 * math.pi) * 450, y - 14 + math.sin(j / 30 * 2 * math.pi) * 48) for j in range(int(31 * c))]
            if len(pts) > 1:
                chalk_line(ctx, pts, 1.0, 5, RED)
    d = sa(k, 4.4)
    ctext(ctx, '4 hours sleep + 9 chais', 540, 1430, 58, d, col=RED)
    ctext(ctx, '= TWITCH', 540, 1510, 66, sa(k, 4.9), col=GREEN)


def _envelope(ctx, x, y, a, col=CHALK):
    chalk_line(ctx, [(x - 70, y - 45), (x + 70, y - 45), (x + 70, y + 45), (x - 70, y + 45), (x - 70, y - 45)], a, 6, col)
    chalk_line(ctx, [(x - 70, y - 45), (x, y + 5), (x + 70, y - 45)], a, 5, col)


def _door(ctx, x, y, a, col=CHALK):
    chalk_line(ctx, [(x - 50, y + 70), (x - 50, y - 80), (x + 50, y - 80), (x + 50, y + 70)], a, 6, col)
    ellipse(ctx, x + 30, y, 7, 7); setc(ctx, col + (0.9 * a,)); ctx.fill()
    _face(ctx, x + 95, y - 20, 34, a, col)   # a guest peeking in


def board_glue(ctx, t, k):
    """Twitch, then something happens, because something happens every day; the brain glues them."""
    ctext(ctx, "THE BRAIN'S GLUE", 540, 420, 64, sa(k, 0))
    rows = [(640, _envelope, 'a letter'), (900, _door, 'a guest')]
    for i, (y, icon, lab) in enumerate(rows):
        a = sa(k, 0.5 + i * 1.0)
        fl = 1.0 if (t * 12 + i) % 1 < 0.5 else 0.2
        _chalk_eye(ctx, 240, y, 70, a, 1 - 0.6 * fl)
        for ang in (-0.6, 0, 0.6):
            chalk_line(ctx, [(240 + math.cos(ang) * 95, y + math.sin(ang) * 60), (240 + math.cos(ang) * 125, y + math.sin(ang) * 80)], a * fl, 5, RED)
        ctext(ctx, 'twitch', 240, y + 100, 40, a, col=RED)
        chalk_line(ctx, [(380, y), (600, y), (570, y - 20), (600, y), (570, y + 20)], a, 6)
        icon(ctx, 760, y, a)
        ctext(ctx, lab, 760, y + 110, 40, a)
        g = sa(k, 2.4 + i * 0.4)   # the glue blob
        ellipse(ctx, 490, y, 60 * g + 1, 34 * g + 1)
        setc(ctx, (0.85, 0.95, 0.7, 0.55 * g)); ctx.fill()
        if g > 0.5:
            ctext(ctx, 'GLUE', 490, y + 12, 34, g, col=(0.3, 0.45, 0.2))
    c = sa(k, 3.6)
    ctext(ctx, 'Something happens', 540, 1200, 60, c, col=GOLD)
    ctext(ctx, 'EVERY day', 540, 1280, 68, c, col=GOLD)
    r = _rng(12)
    for j in range(14):   # lots of ordinary days with no twitch at all
        dd = sa(k, 4.0 + j * 0.08)
        x, y = 150 + (j % 7) * 130, 1390 + (j // 7) * 90
        chalk_line(ctx, [(x - 40, y - 30), (x + 40, y - 30), (x + 40, y + 30), (x - 40, y + 30), (x - 40, y - 30)], dd, 4,
                   (0.85, 0.85, 0.8))
        ctext(ctx, r.choice(['post', 'guest', 'rain', 'call', 'sale']), x, y + 12, 26, dd, col=(0.85, 0.85, 0.8))


def board_doctor(ctx, t, k):
    """The useful part: when a twitch needs a doctor."""
    ctext(ctx, 'THE USEFUL PART', 540, 420, 66, sa(k, 0))
    a = sa(k, 0.6)
    ctext(ctx, 'Twitch lasts for WEEKS?', 540, 620, 56, a, col=GOLD)
    b = sa(k, 1.4)
    ctext(ctx, 'Spreads across the FACE?', 540, 740, 56, b, col=GOLD)
    c = sa(k, 2.4)
    chalk_line(ctx, [(540, 800), (540, 900), (510, 870), (540, 900), (570, 870)], c, 6)
    # a big chalk plus sign: the doctor
    x, y = 540, 1080
    ctx.rectangle(x - 40, y - 120, 80, 240); ctx.rectangle(x - 120, y - 40, 240, 80)
    setc(ctx, RED + (0.9 * c,)); ctx.fill()
    ctext(ctx, 'SEE A DOCTOR', 540, 1290, 72, c, col=RED)
    d = sa(k, 3.6)
    ctext(ctx, 'Usually? Sleep more, less chai,', 540, 1430, 46, d, col=GREEN)
    ctext(ctx, 'and it goes away on its own.', 540, 1490, 46, d, col=GREEN)


scisets.BOARDS.update(muscle=board_muscle, week=board_week, glue=board_glue, doctor=board_doctor)


# ---------------------------------------------------------------- props for this episode
def _glass(ctx, x, y, w, h, tea=0.12):
    ctx.move_to(x - w / 2, y - h); ctx.line_to(x + w / 2, y - h); ctx.line_to(x + w * 0.38, y); ctx.line_to(x - w * 0.38, y)
    ctx.close_path()
    setc(ctx, (0.88, 0.95, 0.98, 0.55)); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(2.5); ctx.stroke()
    if tea > 0:
        ctx.move_to(x - w * 0.42, y - h * tea); ctx.line_to(x + w * 0.42, y - h * tea); ctx.line_to(x + w * 0.38, y)
        ctx.line_to(x - w * 0.38, y); ctx.close_path()
        setc(ctx, (0.72, 0.45, 0.22, 0.9)); ctx.fill()
    for j in range(3):   # cutting-chai glass ridges
        ctx.move_to(x - w * 0.3 + j * w * 0.3, y - h * 0.85); ctx.line_to(x - w * 0.26 + j * w * 0.26, y - h * 0.15)
        setc(ctx, (1, 1, 1, 0.5)); ctx.set_line_width(2); ctx.stroke()


def chai_tower(ctx, x, y, sc=1.0, t=0.0, n=9):
    """A wobbly pyramid of empty cutting-chai glasses (4-3-2 = 9)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    w, h = 54, 70
    k = 0
    for row, cnt in enumerate((4, 3, 2)):
        for i in range(cnt):
            if k >= n:
                break
            wob = math.sin(t * 3 + k) * 1.5 * row
            _glass(ctx, (i - (cnt - 1) / 2) * (w + 6) + wob, -row * (h + 4), w, h)
            k += 1
    ctx.restore()


def chai_one(ctx, x, y, sc=1.0, t=0.0, full=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    _glass(ctx, 0, 0, 58, 76, tea=0.15 + 0.6 * full)
    for j in range(2):   # steam
        ph = (t * 0.5 + j * 0.5) % 1
        ctx.move_to(-8 + j * 16, -86 - ph * 60)
        ctx.curve_to(-20 + j * 16, -100 - ph * 60, 4 + j * 16, -112 - ph * 60, -8 + j * 16, -126 - ph * 60)
        setc(ctx, (1, 1, 1, 0.55 * math.sin(ph * math.pi) * full)); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def boxes(ctx, x, y, sc=1.0, t=0.0):
    """A stack of delivery boxes: the order that came after all."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    for (bx, by, bw, bh) in ((-170, -170, 200, 170), (30, -150, 170, 150), (-110, -330, 220, 160)):
        ctx.rectangle(bx, by, bw, bh)
        ctx.set_source(lin_grad(bx, 0, bx + bw, 0, [(0, '#d9a565'), (1, '#b98444')])); ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
        ctx.rectangle(bx + bw / 2 - 14, by, 28, bh); setc(ctx, (0.85, 0.75, 0.55, 0.8)); ctx.fill()
    _text(ctx, 'ORDER', -10, -240, 34, '#7a3e12')
    _text(ctx, 'FRAGILE', -70, -70, 26, '#c0392b')
    ctx.restore()


def bulb(ctx, x, y, sc=1.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.set_source(rad_grad(0, 0, 10, 420, [(0, (1, 0.9, 0.6, 0.55)), (1, (1, 0.9, 0.6, 0))])); ctx.paint()
    ctx.move_to(0, -400); ctx.line_to(0, -30); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    ellipse(ctx, 0, 0, 30, 38); fill_stroke(ctx, '#fff3c0', 4, LINE)
    ctx.restore()


def clock(ctx, x, y, sc=1.0, t=0.0, h=10, m=0):
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.arc(0, 0, 70, 0, 2 * math.pi); fill_stroke(ctx, '#fffaf0', 6, LINE)
    for i in range(12):
        a = i / 12 * 2 * math.pi
        ctx.move_to(math.sin(a) * 56, -math.cos(a) * 56); ctx.line_to(math.sin(a) * 64, -math.cos(a) * 64)
        setc(ctx, LINE); ctx.set_line_width(3); ctx.stroke()
    for ang, L, w in (((h % 12 + m / 60) / 12 * 2 * math.pi, 36, 7), (m / 60 * 2 * math.pi, 52, 4)):
        ctx.move_to(0, 0); ctx.line_to(math.sin(ang) * L, -math.cos(ang) * L)
        setc(ctx, LINE); ctx.set_line_width(w); ctx.stroke()
    ctx.restore()


PROPS.update(chaitower=chai_tower, chai1=chai_one, boxes=boxes, bulb=bulb, clock=clock)


# hand props (prop= callables are evaluated per frame, so wrap them)
def PROP(f):
    return lambda tl, d: f


def phone_at_ear(ctx, hands, s, lw, t):
    x, y = hands[1][0], hands[1][1]
    ctx.save(); ctx.translate(x + 6 * s, y - 50 * s); ctx.rotate(0.25); ctx.scale(s, s)
    ctx.rectangle(-22, -55, 44, 110); fill_stroke(ctx, '#2b2f3a', 4, LINE)
    ctx.rectangle(-16, -45, 32, 84); setc(ctx, '#7fc8ff'); ctx.fill()
    ctx.restore()


def magnifier(ctx, hands, s, lw, t):
    x, y = hands[1][0], hands[1][1]
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(30, -70); setc(ctx, '#6b3e1e'); ctx.set_line_width(16); ctx.stroke()
    ctx.arc(48, -120, 52, 0, 2 * math.pi)
    setc(ctx, (0.8, 0.93, 1.0, 0.35)); ctx.fill_preserve()
    setc(ctx, '#3a3a3a'); ctx.set_line_width(9); ctx.stroke()
    ellipse(ctx, 30, -138, 14, 8); setc(ctx, (1, 1, 1, 0.7)); ctx.fill()
    ctx.restore()


def night(cx=540, cy=600, dark=0.72):
    """Night-time vignette around a light source (world space, drawn after the actors)."""
    def fx(ctx, tl, tg, d):
        ctx.set_source(rad_grad(cx, cy, 120, 1300, [(0, (0.04, 0.05, 0.16, 0.0)), (0.45, (0.04, 0.05, 0.16, 0.3 * dark / 0.72)),
                                                    (1, (0.02, 0.03, 0.1, dark))]))
        ctx.paint()
    return fx


def both(*fns):
    def fx(ctx, tl, tg, d):
        for f in fns:
            if f:
                f(ctx, tl, tg, d)
    return fx


def zzz(x, y):
    def fx(ctx, tl, tg, d):
        for j in range(3):
            ph = (tl * 0.45 + j / 3) % 1
            _text(ctx, 'z', x + ph * 90 + j * 6, y - ph * 160, 40 + 40 * ph, '#ffffff', outline='#33378a',
                  alpha=math.sin(ph * math.pi))
    return fx


FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
PAPPU_SHOP = (560, 1700)
K_COUNTER = lambda **k: Actor('kaalu', 'sit', at=(880, 1330), scale=0.75, **k)
NIGHT_STORE = dict(set='store', tod='night', shutter=0.12)

# ---- title: the store at night, a tower of chai glasses on the counter
EP.shot('title', dur=6.6, **NIGHT_STORE, cam=move((540, 1100, 1.0), (560, 1150, 1.1)), music='intro',
        props_back=[('bulb', 540, 520, 1.0)], props_front=[('chaitower', 300, 1330, 1.0)], fx=night(540, 520),
        actors=[K_COUNTER(eye=0.35, smile=0.1, look=(-0.4, -0.2))])

# ---- cold open: on the phone at night, the left eye jumps
TW_P1 = twitch((2.6, 3.4), (4.3, 5.0))
EP.shot('cancel', lines=['p1', 'k1'], pre=0.4, post=0.8, **NIGHT_STORE, music='tension',
        cam=move((560, 1150, 1.15), (590, 980, 1.6), 1.5, 2.6), sfx=[(2.6, 'boing'), (4.3, 'boing')],
        props_back=[('bulb', 540, 520, 1.0)], props_front=[('chaitower', 300, 1330, 1.0)], fx=night(540, 520, 0.6),
        actors=[TActor('pappu', 'stand', at=PAPPU_SHOP, scale=1.0, arms='chin', prop=PROP(phone_at_ear), twitch=TW_P1,
                       expr=lambda tl, d: 'tense' if tl < 2.5 else 'shock', sweat=1.0, look=(0.2, 0.0),
                       shake=lambda tl, d: 0.6 if 2.6 < tl < 3.4 else 0),
                K_COUNTER(eye=0.45, smile=0.3, look=(-0.8, 0))])

# ---- next morning: Dadi checks the eye with a magnifying glass
EP.shot('belief', lines=['p2', 'd1'], pre=0.5, post=0.6, set='courtyard', card='Right = good? Left = bad?', fade=True,
        music='playful', cam=move((540, 1250, 1.05), (560, 1200, 1.15)), sfx=[(0.3, 'birds'), (0.9, 'boing')],
        actors=[TActor('pappu', 'stand', at=(380, 1880), scale=1.0, arms=lambda tl, d: 'point_up' if tl < 3.0 else 'shrug',
                       twitch=twitch((0.9, 1.6)), expr=lambda tl, d: 'worried' if tl < 3.0 else 'curious',
                       look=(0.6, -0.1), turn=0.3),
                Actor('dadi', 'stand', at=(780, 1880), scale=0.97, arms='give', prop=PROP(magnifier), expr='curious',
                      look=(-0.7, -0.2), turn=-0.35, tilt=-0.05)])
EP.shot('tara_asks', lines=['t1', 'k2'], pre=0.4, post=0.8, set='courtyard', card='Depends who you ask...', music='reveal',
        cam=move((460, 1250, 1.05), (420, 1270, 1.15)), sfx=[(0.2, 'pop')],
        actors=[TActor('pappu', 'stand', at=(560, 1880), scale=1.0, arms='hips', expr=lambda tl, d: 'tense' if tl < 5 else 'curious',
                       look=(-0.7, 0.1), turn=-0.3),
                Actor('dadi', 'stand', at=(880, 1880), scale=0.97, arms='grip', expr='smug', look=(-0.7, 0), turn=-0.35),
                Actor('tara', 'stand', at=(220, 1950), scale=1.0, front=True, arms='book_point', book=True, expr='curious',
                      look=(0.6, -0.5), turn=0.3, tilt=0.06),
                Actor('kaalu', 'sit', at=(960, 1980), scale=0.65, eye=0.6, smile=0.4, look=(-0.6, -0.4))])

# ---- Kaalu's Lab
EP.shot('lab_muscle', lines=['k3', 'k4'], pre=1.0, post=1.2, board='muscle', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_week', lines=['k4b', 'k5'], pre=0.4, post=1.2, board='week', k=FILL, sfx=[(0.5, 'chalk'), (4.5, 'ting')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi on the charpai
EP.shot('dadi', lines=['d2'], pre=0.6, post=0.6, set='courtyard', music='calm', fade=True,
        cam=move((440, 1250, 1.1), (400, 1230, 1.3)),
        props_front=[('charpai', 400, 1500, 1.0)],
        actors=[Actor('dadi', 'sit', at=(400, 1816), scale=1.0, arms='grip', expr='kind', look=(0.5, -0.1), turn=0.25),
                Actor('tara', 'stand', at=(800, 1880), scale=0.95, arms='book', book=True, expr='curious', look=(-0.8, -0.3), turn=-0.3)])
EP.shot('lab_glue', lines=['k6'], pre=0.5, post=1.0, board='glue', k=FILL, flash=0.3, music='playful',
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_doctor', lines=['k7'], pre=0.4, post=1.4, board='doctor', k=FILL, card='Lasts weeks or spreads? See a doctor.',
        sfx=[(0.3, 'chalk'), (2.6, 'stamp')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- punchline: bed at ten with an eye mask, one chai, phone away
EP.shot('sleep', lines=['k8'], pre=0.6, post=1.4, set='courtyard', tod='night', card='10 pm. One chai only.', fade=True,
        music='calm', cam=move((480, 1250, 1.05), (460, 1280, 1.2)),
        props_back=[('clock', 820, 560, 1.0)],
        props_front=[('charpai', 420, 1500, 1.0), ('chai1', 820, 1560, 1.0, dict(full=0.0))],
        fx=both(night(820, 560, 0.55), zzz(560, 900)),
        actors=[TActor('pappu', 'sit', at=(420, 1830), scale=1.0, mask=1.0, arms='grip', expr='happy', tilt=0.12,
                       blink=False, talk=False),
                Actor('kaalu', 'curl', at=(860, 1880), scale=0.6)])
EP.shot('morning', lines=['p3', 'k9'], pre=0.4, post=0.8, set='courtyard', card='Next morning...', music='finale',
        cam=move((540, 1250, 1.1), (520, 1150, 1.3)), sfx=[(0.3, 'birds')],
        actors=[TActor('pappu', 'stand', at=(460, 1880), scale=1.0, arms=lambda tl, d: 'up' if tl < 2.2 else 'pray',
                       expr='joy', look=(0, -0.2), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 4)) if tl < 2.2 else 0),
                Actor('kaalu', 'sit', at=(880, 1950), scale=0.7, eye=0.45, smile=0.3, look=(-0.5, -0.3))])
K_BOX = Actor('kaalu', 'curl', at=(810, 1562), scale=0.62)
EP.shot('order', lines=['p4'], pre=0.4, post=1.0, set='store', music='finale',
        cam=move((540, 1260, 1.0), (540, 1280, 1.06)), sfx=[(0.2, 'pop')],
        fx=lambda ctx, tl, tg, d: (boxes(ctx, 820, 1890, 1.0, tg), K_BOX.draw(ctx, tl, tg, d, EP)),
        actors=[Actor('pappu', 'stand', at=PAPPU_SHOP, scale=1.0, arms=lambda tl, d: 'down' if tl < 2.2 else 'cheer',
                      expr='joy', look=(0.4, 0.2), jump=lambda tl, d: 0.25 * abs(math.sin(tl * 4)) if tl > 2.4 else 0),
                Actor('tara', 'stand', at=(230, 1960), scale=1.0, front=True, arms='book', book=True, expr='joy',
                      look=(0.6, -0.4), turn=0.3),
                ])

# ---- Kaalu's Rule
EP.shot('end', lines=['k10', 'k11'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
