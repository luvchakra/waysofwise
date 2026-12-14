"""The Ways of Superstitions, Season 2, Episode 11: Seven Years for One Mirror (a broken mirror brings seven years of bad luck).

Self-contained: the mirror props, broom/diary/bat/helmet, the sepia flashback set, three Lab boards, new SFX and the
new Hindi words are registered from this file, so the shared framework stays untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, hindi, score
from wos.scisets import chalk_line, ctext, CHALK, _rng, _text
from wos.sets import PROPS
from wos.people import PEOPLE, PAPPU, DADI, person

hindi.WORDS.update({'saat': 'सात', 'saal': 'साल'})

GOLD = (0.98, 0.86, 0.45)
GREEN = (0.6, 0.95, 0.6)
BLUE = (0.6, 0.85, 0.95)
RED = (1, 0.55, 0.5)
SILVER = (0.85, 0.88, 0.95)

# ---------------------------------------------------------------- new SFX: glass crash, bat crack, sweeping
_sfx_orig = score.Mix.sfx_at


def _sfx(self, t, name):
    r = self.rng
    SR = score.SR
    if name == 'crash':      # a mirror hitting a tiled floor: a hard noise hit, then glassy tinkles
        m = int(0.5 * SR); tm = np.arange(m) / SR
        hit = score.lp(r.standard_normal(m), 6000) * np.exp(-tm * 9)
        self.add(self.sfx, t, hit, 0.5)
        for k in range(26):
            f = r.uniform(2500, 7000)
            n = int(0.25 * SR); tn = np.arange(n) / SR
            s = np.sin(2 * np.pi * f * tn) * np.exp(-tn * r.uniform(14, 30))
            self.add(self.sfx, t + 0.03 + r.uniform(0, 1.1) ** 1.6, s, r.uniform(0.05, 0.14))
    elif name == 'crack':    # bat on ball
        m = int(0.18 * SR); tm = np.arange(m) / SR
        s = score.lp(r.standard_normal(m), 3500) * np.exp(-tm * 40) + np.sin(2 * np.pi * 900 * tm) * np.exp(-tm * 30) * 0.6
        self.add(self.sfx, t, s, 0.45)
    elif name == 'sweep':    # three soft broom strokes
        for k in range(3):
            m = int(0.4 * SR); tm = np.arange(m) / SR
            s = score.lp(r.standard_normal(m), 2500) * np.sin(np.pi * tm / 0.4) ** 2
            self.add(self.sfx, t + k * 0.55, s, 0.07)
    else:
        _sfx_orig(self, t, name)


score.Mix.sfx_at = _sfx

# ---------------------------------------------------------------- episode
EP = Episode(
    id='wos11', title='Seven Years for One Mirror', subtitle='The Ways of Superstitions · Episode 11',
    nugget="Keep the useful advice. Drop the scary story.",
    nugget_sub="Kaalu's Rule #11. Broken glass is a safety problem, not a luck problem.",
    source='', tod='morning', rain=False, seed=21,
    quotes=[("A mirror is a sheet of glass with a thin metal coating (silver or aluminium) on the back. "
             "The metal reflects the light.", "How mirrors are made: silvered glass (Justus von Liebig's process, 1835)"),
            ("The seven-years idea is usually traced to the ancient Romans, who linked reflections with the soul "
             "and believed life renewed itself every seven years.", "Folklore of the mirror; Roman glass and bronze mirrors")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('k0', 'kaalu', "[sarcastic]Wedding season. Pappu Chacha was practising his dance... with a broom."),
    ('p1', 'pappu', "[shock]Arre baap re! [scared]Saat saal! Seven years!"),
    ('p2', 'pappu', "[upset]Broken mirror means seven years of bad luck! [sure]I'm not leaving the house till 2033!"),
    ('t1', 'tara', "[curious]Chacha... [question]how do we know?"),
    ('k1', 'kaalu', "[sarcastic]Also, why seven? Why not six? [question]Who did the maths?"),
    ('k2', 'kaalu', "A mirror is just glass... with a thin coat of metal behind it."),
    ('k3', 'kaalu', "Light hits the metal and bounces back. [sure]That's it. [sarcastic]No soul inside. No luck meter."),
    ('k4', 'kaalu', "Breaking it changes exactly one thing. [surprised]Now there's sharp glass on the floor. "
                    "[sure]That's the real danger."),
    ('k5', 'kaalu', "Shoes on. Sweep it. Then wipe with a damp cloth... [sure]to catch the tiny pieces."),
    ('d1', 'dadi', "[kind]In my mother's time, a big mirror cost more than a cow! "
                   "[sure]If a child broke it, you needed a story big enough to scare them."),
    ('k6', 'kaalu', "And the ancient Romans thought your reflection held part of your soul... "
                    "and that life renewed itself every seven years."),
    ('k7', 'kaalu', "[sarcastic]Break the reflection, hurt the soul, for seven years. "
                    "[sure]A scary story... to protect an expensive thing."),
    ('k8', 'kaalu', "[sarcastic]Next morning. Day one of seven years."),
    ('p3', 'pappu', "[curious]Gully number seven... cricket match? [excited]Arre, chalo!"),
    ('p4', 'pappu', "[joy]Six! [excited]In my bad-luck year!"),
    ('t2', 'tara', "[joy]Writing it down, Chacha!"),
    ('k9', 'kaalu', "[sarcastic]And the new mirror? [sure]Very lucky. It has me in it."),
    ('k10', 'kaalu', "Kaalu's Rule number eleven. Keep the useful advice. [sure]Drop the scary story."),
    ('k11', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])


def sa(k, a, b=6):
    return smooth(k * b - a)


# ================================================================ props
def _mirror_face(ctx, x, y, r, t, ry=None):
    ry = ry or r
    ellipse(ctx, x, y, r, ry)
    ctx.set_source(lin_grad(x - r, y - ry, x + r, y + ry, [(0, '#e9f3fa'), (0.45, '#a9c4d8'), (0.55, '#cfe2ee'), (1, '#86a6be')]))
    ctx.fill()
    ctx.save(); ellipse(ctx, x, y, r, ry); ctx.clip()
    for k in range(2):   # moving sheen
        sx = x - r + ((t * 0.25 + k * 0.5) % 1) * 3 * r - r
        poly(ctx, [(sx, y - ry), (sx + 30, y - ry), (sx - 50, y + ry), (sx - 80, y + ry)])
        setc(ctx, (1, 1, 1, 0.35)); ctx.fill()
    ctx.restore()


def mirror(ctx, x, y, sc=1.0, t=0.0, k=0.0, new=0):
    """Dadi's old round mirror. k=0 on the wall, 0..1 falling to the floor (lands at y+940), k>=1 shards."""
    r = 95 * sc
    if k <= 0:
        ctx.move_to(x - 40 * sc, y - r - 2); ctx.line_to(x, y - r - 60 * sc); ctx.line_to(x + 40 * sc, y - r - 2)
        setc(ctx, LINE); ctx.set_line_width(3); ctx.stroke()
        ellipse(ctx, x, y - r - 60 * sc, 7 * sc, 7 * sc); fill_stroke(ctx, '#8a8a8a', 2, LINE)
        ellipse(ctx, x, y, r + 16 * sc, r + 16 * sc)
        ctx.set_source(lin_grad(x - r, y - r, x + r, y + r, [(0, '#d9a74a') if not new else (0, '#c46b3a'),
                                                              (1, '#8a5a1e') if not new else (1, '#7a3a1a')]))
        ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
        _mirror_face(ctx, x, y, r, t)
        ellipse(ctx, x, y, r, r); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
        return
    if k < 1:
        kk = k * k
        cx, cy = x + 60 * k, y + 940 * kk
        ctx.save(); ctx.translate(cx, cy); ctx.rotate(k * 2.4)
        ellipse(ctx, 0, 0, r + 16 * sc, (r + 16 * sc) * (1 - 0.5 * k))
        fill_stroke(ctx, '#b88434', 5, LINE)
        _mirror_face(ctx, 0, 0, r, t, r * (1 - 0.5 * k))
        ctx.restore()
        return
    shards(ctx, x + 60, y + 960, sc, t)


def shards(ctx, x, y, sc=1.0, t=0.0, a=1.0):
    r = _rng(111)
    ellipse(ctx, x, y, 115 * sc, 30 * sc)   # the empty frame lying flat
    setc(ctx, (0.55, 0.38, 0.14, a)); ctx.set_line_width(12 * sc); ctx.stroke()
    for i in range(22):
        sx, sy = x + r.uniform(-260, 260) * sc, y + r.uniform(-50, 70) * sc
        s = r.uniform(12, 34) * sc
        ang = r.uniform(0, 6.3)
        pts = [(sx + math.cos(ang + j * 2.1 + r.uniform(-0.4, 0.4)) * s, sy + math.sin(ang + j * 2.1) * s * 0.5) for j in range(3)]
        poly(ctx, pts)
        setc(ctx, (0.75, 0.86, 0.94, 0.95 * a)); ctx.fill_preserve()
        setc(ctx, (0.2, 0.25, 0.3, 0.8 * a)); ctx.set_line_width(2); ctx.stroke()
        gl = max(0, math.sin(t * 3 + i * 1.7)) ** 8
        if gl > 0.05:
            for dx, dy in ((1, 0), (0, 1)):
                ctx.move_to(sx - dx * 16 * gl, sy - dy * 16 * gl); ctx.line_to(sx + dx * 16 * gl, sy + dy * 16 * gl)
            setc(ctx, (1, 1, 1, gl * a)); ctx.set_line_width(3); ctx.stroke()


def big_mirror(ctx, x, y, sc=1.0, t=0.0):
    """The new tall mirror leaning on the wall; (x, y) = bottom centre."""
    w, h = 300 * sc, 560 * sc
    rr = 30 * sc
    ctx.rectangle(x - w / 2 - 22, y - h - 22, w + 44, h + 30)
    ctx.set_source(lin_grad(x - w / 2, 0, x + w / 2, 0, [(0, '#c46b3a'), (1, '#7a3a1a')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(x - w / 2, y - h, w, h - 8)
    ctx.set_source(lin_grad(x - w / 2, y - h, x + w / 2, y, [(0, '#eef6fb'), (0.5, '#b8cfdf'), (1, '#93b0c6')]))
    ctx.fill()


PROPS['mirror'] = mirror
PROPS['shards'] = lambda ctx, x, y, sc, t=0.0, a=1.0: shards(ctx, x, y, sc, t, a)
PROPS['bigmirror'] = big_mirror


def flyer(ctx, x, y, sc=1.0, t=0.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(sc, sc)
    ctx.rectangle(-150, -110, 300, 220)
    fill_stroke(ctx, '#fff3c4', 4, LINE)
    ctx.rectangle(-150, -110, 300, 56); setc(ctx, '#2e8b57'); ctx.fill()
    _text(ctx, 'GULLY No. 7', 0, -68, 36, '#ffffff')
    _text(ctx, 'CRICKET', 0, 0, 54, '#a8261e')
    _text(ctx, 'MATCH TODAY!', 0, 60, 36, '#3a2a22')
    ctx.restore()


PROPS['flyer'] = flyer


# ---------------------------------------------------------------- things held in the hands (Actor prop=)
def broom_prop(ctx, hands, s, lw, t, mic=False):
    """A phool jhadu. mic=True: held up like a microphone (bristles on top)."""
    if mic:
        hx, hy = hands[1]
        top, bot = (hx - 30 * s, hy - 210 * s), (hx + 20 * s, hy + 110 * s)
    else:
        hx, hy = hands[0]
        top, bot = (hx + 30 * s, hy - 120 * s), (hx - 110 * s, hy + 280 * s)
    ctx.move_to(*top); ctx.line_to(*bot)
    setc(ctx, '#7a5a2e'); ctx.set_line_width(14 * s); ctx.stroke()
    tip = top if mic else bot
    ang = math.atan2(tip[1] - (bot if mic else top)[1], tip[0] - (bot if mic else top)[0])
    for j in range(14):
        a = ang + (j - 6.5) * 0.06
        L = 140 * s
        ctx.move_to(*tip); ctx.line_to(tip[0] + math.cos(a) * L, tip[1] + math.sin(a) * L)
    setc(ctx, '#d8b765'); ctx.set_line_width(6 * s); ctx.stroke()


def bat_prop(ctx, hands, s, lw, t, swing=0.0):
    hx, hy = hands[1]
    a = -2.2 + swing * 3.0
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(a)
    ctx.rectangle(-8 * s, -10 * s, 16 * s, 70 * s); fill_stroke(ctx, '#5a3a1e', lw, LINE)
    ctx.rectangle(-26 * s, 60 * s, 52 * s, 230 * s); fill_stroke(ctx, '#e8c98a', lw, LINE)
    ctx.restore()


def diary_prop(ctx, hands, s, lw, t):
    hx, hy = hands[0]
    ctx.rectangle(hx - 40 * s, hy - 70 * s, 150 * s, 100 * s)
    fill_stroke(ctx, '#f8f2e2', lw, LINE)
    ctx.move_to(hx + 35 * s, hy - 70 * s); ctx.line_to(hx + 35 * s, hy + 30 * s)
    setc(ctx, LINE); ctx.set_line_width(lw * 0.6); ctx.stroke()


def helmet(ctx, x, y, s, a=1.0):
    """Scooter helmet on a head centred at (x, y), head radius ~116*s."""
    hr = 116 * s
    y = y - hr * 0.55
    ctx.save()
    ctx.move_to(x - hr * 1.12, y - hr * 0.05)
    ctx.curve_to(x - hr * 1.15, y - hr * 1.45, x + hr * 1.15, y - hr * 1.45, x + hr * 1.12, y - hr * 0.05)
    ctx.close_path()
    ctx.set_source(lin_grad(x - hr, y - hr, x + hr, y, [(0, '#e0463a'), (1, '#9a2018')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5 * s); ctx.stroke()
    ctx.move_to(x - hr * 0.2, y - hr * 1.07); ctx.curve_to(x + hr * 0.4, y - hr * 1.0, x + hr * 0.8, y - hr * 0.6, x + hr * 0.9, y - hr * 0.3)
    setc(ctx, (1, 1, 1, 0.45)); ctx.set_line_width(10 * s); ctx.stroke()
    ctx.rectangle(x - hr * 1.18, y - hr * 0.12, hr * 2.36, hr * 0.16)
    fill_stroke(ctx, '#3a3a3a', 3 * s, LINE)
    ctx.restore()


def head_of(x, y, scale, key='pappu', jump=0.0):
    P = PEOPLE[key]
    s = scale * CAST[key]['size']
    return x, y - P['height'] * s + P['head'] * s - jump * 120 * s, s


# ================================================================ sepia flashback set
SEP_BG, SEP_D, SEP_L = '#d9b98a', '#7a5432', '#f2dfb8'


def sepia(ctx, t, scene='rome', cart=0.0, **kw):
    ctx.rectangle(-400, -600, W + 800, 2700)
    ctx.set_source(lin_grad(0, 0, 0, 1900, [(0, '#e9d3a8'), (1, '#c9a26e')])); ctx.fill()
    ctx.set_source(rad_grad(540, 960, 300, 1300, [(0, (0, 0, 0, 0)), (1, (0.25, 0.15, 0.05, 0.55))])); ctx.paint()
    if scene == 'rome':
        # floor, columns, arch
        ctx.rectangle(-400, 1500, W + 800, 800); setc(ctx, '#b89062'); ctx.fill()
        setc(ctx, (0, 0, 0, 0.1)); ctx.set_line_width(3)
        for k in range(-8, 12):
            ctx.move_to(540 + k * 90, 1500); ctx.line_to(540 + k * 260, 2100)
        ctx.stroke()
        for cx in (90, 990):
            ctx.rectangle(cx - 60, 380, 120, 1120)
            ctx.set_source(lin_grad(cx - 60, 0, cx + 60, 0, [(0, SEP_L), (1, '#c8a676')])); ctx.fill_preserve()
            setc(ctx, SEP_D); ctx.set_line_width(5); ctx.stroke()
            for j in range(4):
                ctx.move_to(cx - 40 + j * 27, 400); ctx.line_to(cx - 40 + j * 27, 1480)
            setc(ctx, (0.45, 0.3, 0.15, 0.3)); ctx.set_line_width(3); ctx.stroke()
            ctx.rectangle(cx - 85, 340, 170, 50); fill_stroke(ctx, SEP_L, 5, SEP_D)
            ctx.rectangle(cx - 85, 1480, 170, 40); fill_stroke(ctx, SEP_L, 5, SEP_D)
        ctx.arc(540, 520, 400, math.pi, 2 * math.pi); setc(ctx, SEP_D); ctx.set_line_width(14); ctx.stroke()
        _text(ctx, 'ROME · ABOUT 2000 YEARS AGO', 540, 290, 46, '#5a3a1e', font='Kalam')
    else:
        # haveli: big arched gateway, jharokha windows, a dusty road
        ctx.rectangle(-400, 1450, W + 800, 800); setc(ctx, '#c49a62'); ctx.fill()
        ctx.rectangle(-100, 300, W + 200, 1150); setc(ctx, '#e4c48e'); ctx.fill()
        for wx in (170, 910):
            ctx.rectangle(wx - 90, 520, 180, 240); fill_stroke(ctx, '#a07440', 5, SEP_D)
            ctx.arc(wx, 520, 90, math.pi, 2 * math.pi); fill_stroke(ctx, '#a07440', 5, SEP_D)
            for j in range(3):
                ctx.move_to(wx - 60 + j * 60, 450); ctx.line_to(wx - 60 + j * 60, 760)
            setc(ctx, SEP_D); ctx.set_line_width(4); ctx.stroke()
        ctx.rectangle(390, 700, 300, 750); setc(ctx, '#6a4424'); ctx.fill()
        ctx.arc(540, 700, 150, math.pi, 2 * math.pi); ctx.fill()
        _text(ctx, "DADI'S MOTHER'S TIME", 540, 290, 46, '#5a3a1e', font='Kalam')


def sep_bronze(ctx, x, y, sc=1.0, t=0.0):
    """Polished bronze hand mirror held up (drawn in fx, over the hand)."""
    ctx.move_to(x, y); ctx.line_to(x, y + 120 * sc)
    setc(ctx, '#6a4424'); ctx.set_line_width(16 * sc); ctx.stroke()
    ellipse(ctx, x, y - 60 * sc, 70 * sc, 80 * sc)
    ctx.set_source(lin_grad(x - 70, y - 140, x + 70, y, [(0, '#f6dc9a'), (0.5, '#c8963e'), (1, '#8a5a1e')]))
    ctx.fill_preserve(); setc(ctx, SEP_D); ctx.set_line_width(5); ctx.stroke()
    ellipse(ctx, x - 15 * sc, y - 80 * sc, 22 * sc, 30 * sc); setc(ctx, (1, 0.95, 0.8, 0.5)); ctx.fill()


def bullock_cart(ctx, x, y, sc=1.0, t=0.0):
    """A bullock cart carrying a huge framed mirror like treasure. (x, y) = road centre under the cart."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    bob = math.sin(t * 5) * 4
    # bullock (simple)
    ctx.save(); ctx.translate(-420, -170 + bob)
    ellipse(ctx, 0, 0, 160, 90); fill_stroke(ctx, '#f0e2c8', 5, SEP_D)
    ellipse(ctx, -150, -40, 60, 50); fill_stroke(ctx, '#f0e2c8', 5, SEP_D)
    for hx in (-175, -125):
        ctx.move_to(hx, -80); ctx.curve_to(hx - 10, -130, hx + 20, -140, hx + 10, -150)
        setc(ctx, SEP_D); ctx.set_line_width(8); ctx.stroke()
    ctx.move_to(40, -90); ctx.curve_to(50, -140, 100, -140, 90, -80); fill_stroke(ctx, '#e6d2ae', 5, SEP_D)  # hump
    for lx in (-100, -50, 60, 110):
        ph = math.sin(t * 6 + lx) * 10
        ctx.rectangle(lx - 12 + ph, 60, 24, 110); fill_stroke(ctx, '#f0e2c8', 4, SEP_D)
    ctx.restore()
    # yoke + cart bed
    ctx.move_to(-300, -200); ctx.line_to(-60, -230); setc(ctx, SEP_D); ctx.set_line_width(12); ctx.stroke()
    ctx.rectangle(-80, -260, 420, 60); fill_stroke(ctx, '#a07440', 5, SEP_D)
    for wx in (20, 260):
        ctx.arc(wx, -150, 100, 0, 2 * math.pi); setc(ctx, SEP_D); ctx.set_line_width(10); ctx.stroke()
        for j in range(8):
            a = j * math.pi / 4 + t * 2
            ctx.move_to(wx, -150); ctx.line_to(wx + math.cos(a) * 100, -150 + math.sin(a) * 100)
        ctx.set_line_width(5); ctx.stroke()
    # the mirror, wrapped in a shawl at the bottom, shining
    ctx.rectangle(-10, -760, 300, 500)
    ctx.set_source(lin_grad(-10, 0, 290, 0, [(0, '#e8c070'), (1, '#9a6a2a')])); ctx.fill_preserve()
    setc(ctx, SEP_D); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(20, -730, 240, 440)
    ctx.set_source(lin_grad(20, -730, 260, -290, [(0, '#fbf2dc'), (0.5, '#d8c4a0'), (1, '#c0a67a')])); ctx.fill()
    g = 0.5 + 0.5 * math.sin(t * 4)
    for j in range(6):
        a = j * math.pi / 3 + 0.3
        ctx.move_to(140 + math.cos(a) * 270, -510 + math.sin(a) * 300)
        ctx.line_to(140 + math.cos(a) * (330 + 30 * g), -510 + math.sin(a) * (360 + 30 * g))
    setc(ctx, (1, 0.95, 0.75, 0.8)); ctx.set_line_width(8); ctx.stroke()
    poly(ctx, [(-30, -330), (310, -330), (330, -250), (-50, -250)]); fill_stroke(ctx, '#b0503a', 4, SEP_D)
    ctx.restore()


scisets.SETS['sepia'] = (sepia, None)
PROPS['cart'] = bullock_cart
PEOPLE['roman'] = dict(PAPPU, name='roman', belly=0.3, top='#f4e8cc', top_shade='#d8c8a4', top_print='#d8c8a4',
                       check=False, pen=False, bottom='#e8dcc0', bottom_shade='#c8b894', skin='#e8c49a')
CAST['roman'] = dict(CAST['pappu'])


# ================================================================ Lab boards
def board_glass(ctx, t, k):
    """Mirror = glass + thin metal coat; light bounces; no soul, no luck meter."""
    ctext(ctx, 'WHAT IS A MIRROR?', 540, 420, 64, sa(k, 0))
    a = sa(k, 0.5)
    # cross-section: thick glass sheet, thin silver coat behind
    chalk_line(ctx, [(560, 560), (660, 560), (660, 1180), (560, 1180), (560, 560)], a, 6, BLUE)
    ctext(ctx, 'glass', 610, 1240, 44, a, col=BLUE)
    b = sa(k, 1.1)
    chalk_line(ctx, [(668, 560), (668, 1180)], b, 12, SILVER)
    ctext(ctx, 'thin metal coat', 840, 600, 42, b, col=SILVER)
    ctext(ctx, '(silver / aluminium)', 840, 650, 36, b, col=SILVER)
    # ray in, bounce out
    c = sa(k, 1.8)
    p = min(1, max(0, k * 6 - 1.8))
    chalk_line(ctx, [(150, 640), (150 + 518 * min(1, p * 2), 640 + 230 * min(1, p * 2))], c, 7, GOLD)
    if p > 0.5:
        q = (p - 0.5) * 2
        chalk_line(ctx, [(668, 870), (668 - 518 * q, 870 + 230 * q)], c, 7, GOLD)
    ctext(ctx, 'light in', 230, 600, 44, c, col=GOLD)
    ctext(ctx, 'bounces back', 260, 1160, 44, sa(k, 2.6), col=GOLD)
    d = sa(k, 3.6)
    for j, txt in enumerate(('soul inside?', 'luck meter?')):
        y = 1360 + j * 90
        ctext(ctx, txt, 470, y, 54, d)
        chalk_line(ctx, [(700, y - 30), (760, y + 20)], d, 8, RED); chalk_line(ctx, [(760, y - 30), (700, y + 20)], d, 8, RED)
    ctext(ctx, 'just glass + metal', 540, 1570, 60, sa(k, 4.6), col=GREEN)


def _foot(ctx, x, y, a, col=CHALK):
    chalk_line(ctx, [(x - 60, y), (x - 70, y - 120), (x - 40, y - 230), (x + 20, y - 230), (x + 50, y - 120),
                     (x + 140, y - 60), (x + 150, y), (x - 60, y)], a, 6, col)


def board_safety(ctx, t, k):
    """Real risk: glass shards. Real fix: shoes, broom, damp cloth."""
    ctext(ctx, 'THE ONLY REAL CHANGE', 540, 420, 62, sa(k, 0))
    a = sa(k, 0.5)
    _foot(ctx, 300, 820, a)
    chalk_line(ctx, [(300, 870), (340, 800), (380, 870), (300, 870)], a, 6, BLUE)
    b = sa(k, 1.2)
    chalk_line(ctx, [(170, 600), (470, 900)], b, 12, RED); chalk_line(ctx, [(470, 600), (170, 900)], b, 12, RED)
    ctext(ctx, 'bare feet + shards', 320, 980, 44, b, col=RED)
    # shoe
    c = sa(k, 2.4)
    chalk_line(ctx, [(640, 820), (650, 700), (760, 690), (820, 760), (900, 790), (910, 830), (640, 830)], c, 7, GOLD)
    ctext(ctx, 'shoes on', 780, 900, 46, c, col=GOLD)
    # broom + dustpan
    d = sa(k, 3.2)
    chalk_line(ctx, [(240, 1100), (330, 1320)], d, 8, GOLD)
    for j in range(7):
        chalk_line(ctx, [(330, 1320), (290 + j * 15, 1400)], d, 4, GOLD)
    chalk_line(ctx, [(380, 1400), (520, 1400), (500, 1330), (400, 1330), (380, 1400)], d, 6, GOLD)
    ctext(ctx, 'sweep', 370, 1470, 46, d, col=GOLD)
    # damp cloth with drops
    e = sa(k, 4.0)
    chalk_line(ctx, [(660, 1300), (860, 1290), (880, 1380), (650, 1390), (660, 1300)], e, 6, BLUE)
    for j in range(3):
        yy = 1410 + ((t * 0.8 + j / 3) % 1) * 50
        ellipse(ctx, 700 + j * 60, yy, 7, 10); setc(ctx, BLUE + (0.8 * e,)); ctx.fill()
    ctext(ctx, 'damp cloth', 770, 1250, 46, e, col=BLUE)
    ctext(ctx, '(catches tiny bits)', 770, 1520, 38, e, col=BLUE)
    for (x, y, kk) in ((860, 860, 2.8), (520, 1450, 3.6), (930, 1450, 4.4)):
        f = sa(k, kk)
        chalk_line(ctx, [(x - 25, y - 30), (x - 5, y - 5), (x + 35, y - 60)], f, 9, GREEN)


def board_seven(ctx, t, k):
    """Why seven? Roman soul-in-the-reflection + life renews every 7 years."""
    ctext(ctx, 'WHY SEVEN?', 540, 420, 70, sa(k, 0))
    a = sa(k, 0.5)
    # a face and its reflection, with a little soul-wisp in the reflection
    for cx, col in ((320, CHALK), (760, SILVER)):
        chalk_line(ctx, [(cx + 90 * math.cos(i / 20 * 2 * math.pi), 760 + 110 * math.sin(i / 20 * 2 * math.pi)) for i in range(21)], a, 6, col)
        ellipse(ctx, cx - 30, 740, 8, 8); ellipse(ctx, cx + 30, 740, 8, 8); setc(ctx, col + (a,)); ctx.fill()
    chalk_line(ctx, [(540, 600), (540, 920)], a, 5, SILVER)
    b = sa(k, 1.3)
    wob = math.sin(t * 3) * 8
    chalk_line(ctx, [(760, 660), (740 + wob, 610), (780 - wob, 560), (760, 520)], b, 6, GOLD)
    ctext(ctx, '"part of your soul"', 760, 960, 44, b, col=GOLD)
    c = sa(k, 2.2)
    # seven-year cycle: 7 dots around a circle
    for i in range(7):
        ang = -math.pi / 2 + i / 7 * 2 * math.pi
        ci = sa(k, 2.2 + i * 0.15)
        ellipse(ctx, 540 + 150 * math.cos(ang), 1220 + 150 * math.sin(ang), 18, 18); setc(ctx, GREEN + (ci,)); ctx.fill()
    ctext(ctx, '7', 540, 1250, 90, c, col=GREEN)
    ctext(ctx, 'life "renews" every 7 years', 540, 1440, 48, sa(k, 3.4), col=GREEN)
    ctext(ctx, '(an old Roman idea)', 540, 1500, 40, sa(k, 3.4))
    ctext(ctx, 'scary story -> protects an expensive thing', 540, 1610, 40, sa(k, 4.6), col=GOLD)


scisets.BOARDS.update(glass=board_glass, safety=board_safety, seven=board_seven)


# ================================================================ helpers
def both(*fns):
    def fx(ctx, tl, tg, d):
        for f in fns:
            if f:
                f(ctx, tl, tg, d)
    return fx


def diary_page(t0=0.0):
    """Close-up insert of Pappu's diary: the years fill in one by one."""
    def fx(ctx, tl, tg, d):
        a = smooth((tl - t0) / 0.5)
        if a <= 0:
            return
        ctx.save(); ctx.translate(800, 500); ctx.rotate(0.05); ctx.scale(0.8, 0.8)
        ctx.rectangle(-210, -230, 420, 470)
        setc(ctx, (0.98, 0.96, 0.88, a)); ctx.fill_preserve(); setc(ctx, (0.2, 0.15, 0.1, a)); ctx.set_line_width(5); ctx.stroke()
        for j in range(8):
            ctx.move_to(-190, -160 + j * 52); ctx.line_to(190, -160 + j * 52)
        setc(ctx, (0.5, 0.65, 0.85, 0.5 * a)); ctx.set_line_width(2); ctx.stroke()
        _text(ctx, "PAPPU'S CALENDAR", 0, -185, 34, (0.6, 0.1, 0.1), font='Kalam', alpha=a)
        for i, yr in enumerate(range(2027, 2034)):
            b = a * smooth((tl - t0 - 0.4 - i * 0.45) / 0.3)
            _text(ctx, f'{yr}: bad luck', 0, -120 + i * 52, 34, (0.15, 0.15, 0.4), font='Kalam', alpha=b)
        ctx.restore()
    return fx


FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
MIR = (520, 880)       # the old mirror on the courtyard wall
CRASH_T = 2.6          # when Pappu's broom-mic arm knocks it
DANCE = dict(scale=1.0)


def fall_k(tl, d):
    return 0.0 if tl < CRASH_T else min(1.0, (tl - CRASH_T) / 0.45) if tl < CRASH_T + 0.45 else 1.0


def pappu_helmet(x, y, scale, jump=None, t0=-1, t1=999):
    def fx(ctx, tl, tg, d):
        if not (t0 <= tl <= t1):
            return
        j = jump(tl, d) if jump else 0.0
        hx, hy, s = head_of(x, y, scale, 'pappu', j)
        helmet(ctx, hx, hy, s)
    return fx


# ================================================================ shots
# ---- title: the courtyard, Dadi's old mirror on the wall
EP.shot('title', dur=6.6, set='courtyard', cam=move((540, 1100, 1.0), (540, 1060, 1.08)), music='intro',
        sfx=[(0.3, 'birds')], props_back=[('mirror', MIR[0], MIR[1], 1.0)],
        actors=[Actor('kaalu', 'sit', at=(860, 1820), scale=0.8, eye=0.6, smile=0.3, look=(-0.5, -0.3))])

# ---- cold open: the broom dance and the crash
EP.shot('dance', lines=['k0'], pre=0.3, post=0.2, set='courtyard', music='playful',
        cam=move((540, 1150, 1.05), (500, 1100, 1.15)),
        props_back=[('mirror', MIR[0], MIR[1], 1.0)],
        actors=[Actor('pappu', 'stand', at=(300, 1840), scale=1.0, arms=lambda tl, d: ((0.4 + 0.3 * math.sin(tl * 4), -0.5), (2.3, 0.6)),
                      prop=lambda tl, d: (lambda c, h, s, lw, t: broom_prop(c, h, s, lw, t, mic=True)),
                      expr='joy', eye=0.6, turn=lambda tl, d: 0.6 * math.sin(tl * 3), jump=lambda tl, d: 0.12 * abs(math.sin(tl * 5)),
                      talk=False),
                Actor('tara', 'stand', at=(820, 1930), scale=0.95, front=True, expr='happy', arms='down', look=(-0.8, -0.3), turn=-0.3),
                Actor('kaalu', 'sit', at=(1000, 1800), scale=0.7, eye=0.5, smile=0.3, look=(-0.6, -0.3))])

EP.shot('crash', lines=['p1'], pre=3.4, post=0.8, set='courtyard', music='tension',
        cam=move((520, 1150, 1.1), (520, 1250, 1.25), 2.4, 3.2, shake=lambda tl, d: 0.6 if CRASH_T + 0.4 < tl < CRASH_T + 0.9 else 0),
        sfx=[(CRASH_T + 0.45, 'crash')],
        props_back=[('mirror', MIR[0], MIR[1], 1.0, {'k': fall_k})],
        actors=[Actor('pappu', 'stand', at=(380, 1840), scale=1.0,
                      arms=lambda tl, d: ((0.4, -0.5), (2.6, 0.2)) if tl < CRASH_T + 0.5 else 'cover_eyes' if tl < CRASH_T + 1.8 else 'up',
                      prop=lambda tl, d: (lambda c, h, s, lw, t: broom_prop(c, h, s, lw, t, mic=True)) if tl < CRASH_T + 0.5 else None,
                      expr=lambda tl, d: 'joy' if tl < CRASH_T + 0.4 else 'shock',
                      turn=lambda tl, d: 0.6 * math.sin(tl * 3) if tl < CRASH_T else 0.2,
                      jump=lambda tl, d: 0.12 * abs(math.sin(tl * 5)) if tl < CRASH_T else (0.4 if CRASH_T + 0.5 < tl < CRASH_T + 0.9 else 0),
                      sweat=lambda tl, d: 1.0 if tl > CRASH_T + 1 else 0, look=(0.3, 0.6)),
                Actor('tara', 'stand', at=(820, 1930), scale=0.95, front=True, arms=lambda tl, d: 'down' if tl < CRASH_T + 0.4 else 'cover_eyes',
                      expr=lambda tl, d: 'happy' if tl < CRASH_T + 0.4 else 'shock', look=(-0.8, 0.3), turn=-0.3),
                Actor('kaalu', 'sit', at=(1000, 1800), scale=0.7, eye=lambda tl, d: 0.5 if tl < CRASH_T + 0.4 else 1.2,
                      fur_spiky=lambda tl, d: 1.0 if CRASH_T + 0.4 < tl < CRASH_T + 1.6 else 0, look=(-0.6, 0.2),
                      hop=lambda tl, d: 0.6 if CRASH_T + 0.45 < tl < CRASH_T + 0.8 else 0)])

# ---- the diary: bad luck booked till 2033
EP.shot('diary', lines=['p2', 't1', 'k1'], pre=0.4, post=0.8, set='store', music='reveal',
        card="Pappu's calendar: cancelled until 2033",
        cam=move((480, 1150, 1.05), (480, 1150, 1.1)),
        fx=diary_page(0.4),
        actors=[Actor('pappu', 'stand', at=(560, 1700), scale=1.0, arms='book', prop=lambda tl, d: diary_prop,
                      expr=lambda tl, d: 'worried', look=(0, 0.4), turn=-0.2, sweat=0.6),
                Actor('kaalu', 'sit', at=(880, 1330), scale=0.75, eye=0.55, smile=0.4, look=(-0.8, 0)),
                Actor('tara', 'stand', at=(230, 1960), scale=1.05, front=True, arms='book_point', book=True, expr='curious',
                      look=(0.3, -0.7), turn=0.35, tilt=0.06)])

# ---- Kaalu's Lab
EP.shot('lab_glass', lines=['k2', 'k3'], pre=1.0, post=1.0, board='glass', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_safety', lines=['k4', 'k5'], pre=0.4, post=1.2, board='safety', k=FILL, sfx=[(0.5, 'chalk'), (2.0, 'ting')],
        card='Real risk: glass shards · Real fix: shoes, broom, damp cloth', **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi sweeps carefully, then the sepia flashbacks
EP.shot('sweep', dur=3.0, set='courtyard', music='calm', fade=True, sfx=[(0.3, 'sweep'), (1.9, 'sweep')],
        cam=move((480, 1350, 1.15), (500, 1380, 1.25)),
        props_back=[('shards', MIR[0] + 60, MIR[1] + 960, 1.0, {'a': ease(1, 0.15, 0.3, 2.8)})],
        actors=[Actor('dadi', 'stand', at=(800, 1880), scale=0.97, arms=lambda tl, d: ((0.6 + 0.25 * math.sin(tl * 4), -0.3), (0.12, 0.08)),
                      prop=lambda tl, d: broom_prop, expr='kind', look=(-0.4, 0.7), turn=-0.3, lean=lambda tl, d: -0.08)])
EP.shot('haveli', lines=['d1'], pre=0.5, post=0.6, set='sepia', scene='haveli', music='calm', tint=(1.06, 0.95, 0.78),
        cam=move((520, 1200, 1.0), (560, 1180, 1.06)), sfx=[(0.2, 'bell')],
        props_front=[('cart', ease(-100, 760), 1860, 0.95)])


def rome_fx(ctx, tl, tg, d):
    sep_bronze(ctx, 700, 1080 + math.sin(tg * 1.5) * 6, 1.0, tg)


EP.shot('rome', lines=['k6', 'k7'], pre=0.4, post=0.8, set='sepia', scene='rome', music='wise', tint=(1.06, 0.95, 0.78),
        card='Old mirrors = very expensive · Seven years = an old Roman idea',
        cam=move((540, 1150, 1.0), (560, 1150, 1.1)), fx=rome_fx,
        actors=[Actor('roman', 'stand', at=(480, 1820), scale=1.0, arms=((0.12, 0.08), (1.7, -1.4)), expr='smug',
                      look=(0.8, -0.3), turn=0.4, eye=0.8)])
EP.shot('lab_seven', dur=4.0, board='seven', k=lambda tl, d: min(1, tl / 3.2), flash=0.3, sfx=[(0.05, 'ting'), (0.4, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- punchline: helmet at the door, the flyer, the six
DOOR_P = (790, 1800)


def door_fx(ctx, tl, tg, d):
    # flyer floating down from the wall top, landing at Pappu's feet
    k = smooth((tl - 2.6) / 1.6)
    if tl > 2.4:
        flyer(ctx, 560 + 80 * math.sin(tl * 3) * (1 - k), lerp(700, 1720, k), 0.8, tg, rot=0.3 * math.sin(tl * 2.5) * (1 - k))
    pappu_helmet(DOOR_P[0], DOOR_P[1], 1.0)(ctx, tl, tg, d)


def open_door(ctx, x, y, sc=1.0, t=0.0):
    ctx.rectangle(640, 380, 300, 900); setc(ctx, '#2a2420'); ctx.fill()
    poly(ctx, [(640, 380), (700, 340), (700, 1320), (640, 1280)])
    fill_stroke(ctx, '#3d7fb0', 5, LINE)


PROPS['opendoor'] = open_door

EP.shot('door', lines=['k8', 'p3'], pre=0.4, post=0.6, set='courtyard', music='playful', card='Next morning...', fade=True,
        cam=move((640, 1250, 1.1), (680, 1300, 1.2)), sfx=[(2.5, 'whoosh')],
        props_back=[('opendoor', 0, 0, 1.0)], fx=door_fx,
        actors=[Actor('pappu', 'stand', at=DOOR_P, scale=1.0, arms=lambda tl, d: 'grip' if tl < 4.5 else 'cheer',
                      expr=lambda tl, d: 'worried' if tl < 2.6 else ('curious' if tl < 4.5 else 'joy'), look=lambda tl, d: (-0.6, 0) if tl < 2.6 else (-0.4, 0.8),
                      turn=-0.3, sweat=lambda tl, d: 1.0 if tl < 3 else 0),
                Actor('kaalu', 'sit', at=(380, 1750), scale=0.75, eye=0.6, smile=0.5, look=(0.7, -0.4))])

SWING_T = 0.8
BAT_P = (420, 1830)


def ball_fx(ctx, tl, tg, d):
    if tl < SWING_T:
        x, y = lerp(1100, 560, tl / SWING_T), 1500 + 40 * math.sin(tl / SWING_T * math.pi)
    else:
        k = (tl - SWING_T) / 1.6
        if k > 1:
            x = y = None
        else:
            x, y = 560 + 700 * k, 1500 - 1500 * k + 500 * k * k
    if x is not None:
        ellipse(ctx, x, y, 22, 22); fill_stroke(ctx, '#c8302a', 3, LINE)
    pappu_helmet(BAT_P[0], BAT_P[1], 1.0, jump=lambda tl, d: 0.3 * abs(math.sin(tl * 4)) if tl > 2.2 else 0)(ctx, tl, tg, d)


EP.shot('six', lines=['p4', 't2'], pre=2.2, post=0.8, set='lane', music='finale',
        cam=move((560, 1350, 1.05), (560, 1250, 1.1)), sfx=[(SWING_T, 'crack'), (1.4, 'boing')], fx=ball_fx,
        actors=[Actor('pappu', 'stand', at=BAT_P, scale=1.0,
                      arms=lambda tl, d: ((0.4, -0.6), (0.9 + 1.6 * smooth((tl - SWING_T + 0.15) / 0.3), -0.4)) if tl < 2.2 else 'cheer',
                      prop=lambda tl, d: (lambda c, h, s, lw, t: bat_prop(c, h, s, lw, t, swing=smooth((tl - SWING_T + 0.15) / 0.3))) if tl < 2.2 else None,
                      expr=lambda tl, d: 'tense' if tl < SWING_T + 0.2 else 'joy', look=(0.8, -0.4), turn=0.3,
                      jump=lambda tl, d: 0.3 * abs(math.sin(tl * 4)) if tl > 2.2 else 0),
                Actor('tara', 'stand', at=(820, 1930), scale=0.95, front=True, book=True,
                      arms=lambda tl, d: 'book' if tl < 3.5 else 'book', expr='joy', look=(-0.7, -0.4), turn=-0.3,
                      jump=lambda tl, d: 0.2 * abs(math.sin(tl * 5)) if 1.0 < tl < 2.5 else 0),
                Actor('kaalu', 'sit', at=(150, 1760), scale=0.7, eye=0.6, smile=0.5, look=(0.6, -0.5))])


# ---- the new mirror: Kaalu admires himself
def reflection(ctx, tl, tg, d):
    w, h, x, y = 300, 552, 640, 1600
    ctx.save()
    ctx.rectangle(x - w / 2, y - h, w, h); ctx.clip()
    ctx.translate(2 * x - 40, 0); ctx.scale(-1, 1)
    cat_sit(ctx, CAST['kaalu']['pal'], 460, 1640, 0.95 * 0.95, tg, eye_open=0.6, look=(0.5, -0.2), smile=0.8,
            mouth=ep_mouth(tg), tilt=0.08)
    setc(ctx, (0.85, 0.92, 1.0, 0.25)); ctx.paint()
    ctx.restore()


def ep_mouth(tg):
    return EP.mouth('kaalu', tg)


EP.shot('newmirror', lines=['k9'], pre=0.5, post=1.0, set='courtyard', music='playful',
        cam=move((560, 1350, 1.2), (580, 1400, 1.35)), sfx=[(0.3, 'ting')],
        props_back=[('bigmirror', 640, 1600, 1.0)], fx=reflection,
        actors=[Actor('kaalu', 'sit', at=(420, 1840), scale=0.95, eye=0.6, smile=0.8, look=(0.8, -0.2), tilt=-0.08)])

# ---- Kaalu's Rule
EP.shot('end', lines=['k10', 'k11'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
