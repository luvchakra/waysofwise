"""The Ways of Superstitions, Season 2, Episode 19: The Lucky Sofa Cushion (cricket fan superstitions, streaks and the
illusion of control).

Self-contained: the living room with the TV, the TV close-up, the gully neighbours, Pappu's lucky (unwashed) shirt,
five Lab boards, the cricket SFX and the new Hindi words are registered from this file, so the shared framework
stays untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, hindi, score, people, voices
from wos.scisets import chalk_line, ctext, CHALK, _rng, _text
from wos.people import PEOPLE, PAPPU, person, body_metrics
from wos.sets import PROPS

# ---------------------------------------------------------------- new Hindi words (everyday pronunciation)
hindi.WORDS.update({'chhakka': 'छक्का', 'jeet': 'जीत', 'gaye': 'गए', 'hum': 'हम', 'out': None})
hindi.WORDS = {k: v for k, v in hindi.WORDS.items() if v}

# ---------------------------------------------------------------- Pappu's lucky shirt: faded white with a tricolour band
PEOPLE['pappu_fan'] = dict(PAPPU, top='#e4dccb', top_shade='#c4b9a2', top_print='#e39a4c', check=False, pen=False)
CAST['pappu_fan'] = dict(CAST['pappu'])
# ... and the same shirt freshly washed (bright, crisp)
PEOPLE['pappu_clean'] = dict(PAPPU, top='#fbfbf7', top_shade='#dfe3ea', top_print='#ff8a1e', check=False, pen=False)
CAST['pappu_clean'] = dict(CAST['pappu'])

# ---------------------------------------------------------------- the gully neighbours (silent crowd)
people.PEOPLE['lallan'] = dict(PAPPU, name='lallan', height=860, head=108, shoulder=96, hip=84, belly=0.0,
                               skin='#a36a40', skin_shade='#7f4e2c', skin_light='#c58a5c', blush='#b9644a',
                               hair='#1a1410', hair_light='#3a3028', style=None, mustache=True,
                               top='#5d6b45', top_shade='#46532f', top_print='#46532f', check=False, top_len=0.55,
                               bottom='#3b3a44', bottom_shade='#2a2930', shoe='#2b2018', shoe2='#2b2018', pen=False,
                               iris='#2a1a10', eye_size=0.92, brow='#120c08')
people.PEOPLE['aunty'] = dict(people.DADI, name='aunty', hair='#2a1c16', hair_light='#4c382c', glasses=False,
                              wrinkles=False, hunch=0.0, top='#2f7d6d', top_shade='#215b4f', top_print='#2f7d6d',
                              saree_col='#e8a33c', saree_shade='#c98424', border='#2f7d6d', border2='#f6e3a0',
                              skin='#c08458', skin_shade='#9a6440', skin_light='#dca176', brow='#2a1c16', eye_size=1.0)
people.PEOPLE['munna'] = dict(people.TARA, name='munna', height=640, style='bald', ribbon=None, lashes=False,
                              hair='#1d1410', top='#3a6fd0', top_shade='#2a52a0', top_print='#f6c445',
                              bottom='#4a4a52', bottom_shade='#333338', shoe='#e0e0e0', shoe2='#3a6fd0')
for _k, _c in (('lallan', '#c9e6a0'), ('aunty', '#ffd0a0'), ('munna', '#a0d0ff')):
    PEOPLE[_k] = people.PEOPLE[_k]
    CAST[_k] = dict(pal=None, kind='human', voice='pappu', size=1.26, sub=_c)

# ---------------------------------------------------------------- episode
EP = Episode(
    id='wos19', title='The Lucky Sofa Cushion', subtitle='The Ways of Superstitions · Episode 19',
    nugget="Can a cushion hit a six? Let's find out!",
    nugget_sub="Kaalu's Rule #19. Check with bigger numbers.",
    source='', tod='night', rain=False, seed=19,
    quotes=[("In a run of 100 fair coin flips, a streak of at least five heads or tails in a row turns up about "
             "97 times in 100.", "Mark F. Schilling, 'The Longest Run of Heads', College Mathematics Journal, 1990"),
            ("People act as if they can steer pure chance, especially when they are involved and the stakes feel "
             "personal: the illusion of control.", "Ellen J. Langer, Journal of Personality and Social Psychology, 1975")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu_fan', "[shock]Arre baap re! [angry]Kaalu! You sat on the lucky cushion!"),
    ('k1', 'kaalu', "[sarcastic]Here we go again."),
    ('p2', 'pappu_fan', "[sure]Same shirt. Same cushion. [excited]Three matches, three wins! [sure]It's a system!"),
    ('d0', 'dadi', "[sarcastic]Hey Bhagwan... that shirt has its own system."),
    ('t1', 'tara', "[curious]Chacha... three is a small number. [question]How do we know?"),
    ('k2', 'kaalu', "Flip a coin a few times. [surprised]Look! Four heads in a row! [sarcastic]Is the coin wearing a lucky shirt?"),
    ('k3', 'kaalu', "Flip it a hundred times and you'll almost always see streaks. Four, five, even six in a row. "
                    "[sure]Random things come in clumps."),
    ('k4', 'kaalu', "[sarcastic]Three wins in one shirt? That's a clump."),
    ('k5', 'kaalu', "So Tara checked all of last season. Lucky-cushion matches: India won about half. "
                    "[surprised]Not-lucky matches? [sure]Also about half."),
    ('k6', 'kaalu', "And look at the arrow. Signals go from the stadium... to the TV. "
                    "[sarcastic]Nothing goes back from the sofa to the bowler."),
    ('d1', 'dadi', "[kind]When you love something and can't control it... you want to help somehow."),
    ('k7', 'kaalu', "That's the illusion of control. [surprised]Even top players have lucky rituals. "
                    "[sure]They calm nerves, and that can help the player who's actually on the field."),
    ('k8', 'kaalu', "[sarcastic]But from the sofa? You're a fan, not a fielder."),
    ('k9', 'kaalu', "Last ball. Six to win. Pappu, kicked off the cushion... [sarcastic]and into a washed shirt."),
    ('p3', 'pappu_clean', "[joy]Chhakka! Six! We won! [excited]Without the cushion!"),
    ('k10', 'kaalu', "[sarcastic]And the shirt finally got washed."),
    ('k11', 'kaalu', "Kaalu's Rule number nineteen. Streaks happen by chance. [sure]Check with bigger numbers."),
    ('k12', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

# ================================================================ SFX: stumps clatter, bat crack, crowd groan and roar
_sfx0 = score.Mix.sfx_at


def _sfx(self, t, name):
    SR, r, lp = score.SR, self.rng, score.lp
    if name == 'stumps':      # ball hits wood, bails and stumps clatter
        for j, dt in enumerate((0.0, 0.07, 0.16, 0.3)):
            m = int(0.22 * SR); tm = np.arange(m) / SR
            f = r.uniform(500, 900)
            s = np.sin(2 * np.pi * f * tm) * np.exp(-tm * 35) + lp(r.standard_normal(m), 3000) * np.exp(-tm * 50) * 0.6
            self.add(self.sfx, t + dt, s, 0.16 if j == 0 else 0.09)
    elif name == 'bat':       # willow crack
        m = int(0.3 * SR); tm = np.arange(m) / SR
        s = (lp(r.standard_normal(m), 5000) * np.exp(-tm * 60) + np.sin(2 * np.pi * 1150 * tm) * np.exp(-tm * 28) * 0.8
             + np.sin(2 * np.pi * 420 * tm) * np.exp(-tm * 20) * 0.5)
        self.add(self.sfx, t, s, 0.3)
    elif name in ('groan', 'roar'):   # a roomful of people: "ohhh!" falling, or "yaaay!" rising
        up = name == 'roar'
        for j in range(12):
            m = int(r.uniform(0.9, 1.5) * SR); tm = np.arange(m) / SR
            f0 = r.uniform(150, 330)
            glide = (1 + 0.35 * np.minimum(tm / 0.4, 1)) if up else (1.15 - 0.3 * tm / tm[-1])
            ph = 2 * np.pi * np.cumsum(f0 * glide) / SR
            v = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)) * 0.4
            n = r.standard_normal(m); n = lp(n, 2400) - lp(n, 400)
            env = np.minimum(tm / 0.08, 1) * np.exp(-np.maximum(tm - 0.5, 0) * 2.5)
            self.add(self.sfx, t + r.uniform(0, 0.2), (v + n * 0.5) * env, 0.05)
        if up:   # applause under it
            m = int(2.4 * SR); tm = np.arange(m) / SR
            cl = np.zeros(m)
            for _ in range(260):
                p = int(r.uniform(0, m - 600))
                cl[p:p + 500] += lp(r.standard_normal(500), 3500) * np.exp(-np.arange(500) / 60)
            self.add(self.sfx, t + 0.15, cl * np.sin(np.pi * tm / 2.4) ** 0.6, 0.08)
    else:
        _sfx0(self, t, name)


score.Mix.sfx_at = _sfx


# ================================================================ helpers
def _rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


BOLD = cairo.FONT_WEIGHT_BOLD
KPAL = CAST['kaalu']['pal']


def broadcast(ctx, x0, y0, w, h, t, ev=None, k=0.0, score_txt='IND 171/6', need='Need 30 off 12', big=False):
    """A cricket broadcast inside the rectangle: view down the pitch from behind the bowler.
    ev: None, 'wicket' or 'six'; k = seconds since the ball was bowled."""
    ctx.save()
    ctx.rectangle(x0, y0, w, h); ctx.clip()
    sx, sy = w / 1000, h / 640
    ctx.translate(x0, y0); ctx.scale(sx, sy)
    # stands and sky
    ctx.rectangle(0, 0, 1000, 640)
    ctx.set_source(lin_grad(0, 0, 0, 260, [(0, '#0d1838'), (1, '#24305a')])); ctx.fill()
    r = _rng(5)
    for i in range(160):   # crowd dots
        x, y = r.uniform(0, 1000), r.uniform(70, 250)
        ellipse(ctx, x, y, 7, 7)
        setc(ctx, r.choice([(0.95, 0.55, 0.2), (1, 1, 1), (0.2, 0.6, 0.3), (0.3, 0.45, 0.85)]), 0.55 + 0.3 * math.sin(t * 6 + i))
        ctx.fill()
    for fx_ in (120, 880):   # floodlights
        ctx.set_source(rad_grad(fx_, 40, 2, 160, [(0, (1, 1, 0.9, 0.9)), (1, (1, 1, 0.9, 0))])); ctx.paint()
    # outfield
    ctx.rectangle(0, 250, 1000, 390)
    ctx.set_source(lin_grad(0, 250, 0, 640, [(0, '#2f8a3e'), (1, '#3fae4e')])); ctx.fill()
    for i in range(8):
        poly(ctx, [(i * 140 - 40, 250), (i * 140 + 30, 250), (i * 220 - 300, 640), (i * 220 - 400, 640)])
        setc(ctx, (1, 1, 1, 0.05)); ctx.fill()
    # pitch strip in perspective
    poly(ctx, [(455, 270), (545, 270), (650, 640), (350, 640)])
    setc(ctx, '#d2b47a'); ctx.fill()
    setc(ctx, (1, 1, 1, 0.8)); ctx.set_line_width(4)
    ctx.move_to(440, 300); ctx.line_to(560, 300); ctx.stroke()
    # far stumps and the batter
    fly = smooth((k - 0.75) / 0.25) if ev == 'wicket' else 0.0
    for i, dx in enumerate((-12, 0, 12)):
        ctx.save(); ctx.translate(500 + dx + fly * (i - 1) * 60, 300 - fly * (40 + 30 * i))
        ctx.rotate(fly * (i - 1) * 1.2)
        ctx.rectangle(-3, -48, 6, 48); setc(ctx, '#f4ead0'); ctx.fill()
        ctx.restore()
    swing = 0.0
    if ev == 'six':
        swing = smooth((k - 0.55) / 0.2)
    bx, by = 530, 300
    ctx.save(); ctx.translate(bx, by)
    poly(ctx, [(-14, 0), (14, 0), (12, -70), (-12, -70)]); setc(ctx, '#2a5ab8'); ctx.fill()   # batter in blue
    ellipse(ctx, 0, -84, 14, 15); setc(ctx, '#1a3c80'); ctx.fill()
    ctx.rotate(-1.2 + 2.6 * swing)
    ctx.rectangle(-4, -10, 8, 60); setc(ctx, '#e8d29a'); ctx.fill()
    ctx.restore()
    # the bowler running in (back view, close to us)
    run = min(max(k / 0.45, 0), 1) if ev else 0.0
    bwx, bwy = 560 - 30 * run, 640 - 60 * run
    bs = 1.0 - 0.25 * run
    ctx.save(); ctx.translate(bwx, bwy); ctx.scale(bs, bs)
    leg = math.sin(t * 14) * 18 if ev and k < 0.45 else 0
    for s_ in (-1, 1):
        ctx.move_to(s_ * 16, -120); ctx.line_to(s_ * 16 + s_ * leg, 0)
        setc(ctx, '#e9eef5'); ctx.set_line_width(22); ctx.stroke()
    poly(ctx, [(-40, -120), (40, -120), (34, -250), (-34, -250)]); setc(ctx, '#e9eef5'); ctx.fill()
    ellipse(ctx, 0, -280, 30, 32); setc(ctx, '#2a1a12'); ctx.fill()
    arm = -0.4 + 3.6 * smooth((k - 0.3) / 0.2) if ev else -0.4
    ctx.save(); ctx.translate(30, -240); ctx.rotate(-arm)
    ctx.rectangle(-8, 0, 16, 90); setc(ctx, '#e9eef5'); ctx.fill(); ctx.restore()
    ctx.restore()
    # the ball
    if ev and 0.45 < k:
        if ev == 'wicket':
            u = min((k - 0.45) / 0.32, 1)
            x, y = lerp(560, 502, u), lerp(400, 280, u) - math.sin(u * math.pi) * 30
            rr = lerp(12, 5, u)
        else:
            u = min((k - 0.45) / 0.1, 1)
            x, y, rr = lerp(560, 528, u), lerp(400, 290, u), lerp(12, 5, u)
            if k > 0.55:
                v = min((k - 0.55) / 1.2, 1)
                x, y, rr = lerp(528, 760, v), 290 - math.sin(v * math.pi * 0.9) * 260 - v * 60, lerp(5, 3, v) + 10 * math.sin(v * math.pi)
        ellipse(ctx, x, y, rr, rr); setc(ctx, '#fafafa'); ctx.fill()
    # score bar
    ctx.rectangle(0, 560, 1000, 80); setc(ctx, (0.05, 0.08, 0.2, 0.92)); ctx.fill()
    ctx.rectangle(0, 560, 220, 80); setc(ctx, '#ff7a1a'); ctx.fill()
    _text(ctx, score_txt, 110, 615, 40, (1, 1, 1), font='Kalam', weight=BOLD)
    _text(ctx, need, 610, 615, 44, (1, 0.9, 0.4), font='Kalam', weight=BOLD)
    # big graphics
    if ev == 'wicket' and k > 0.9:
        a = smooth((k - 0.9) / 0.2)
        ctx.save(); ctx.translate(500, 180); sc = 1.5 - 0.5 * a; ctx.scale(sc, sc)
        _rrect(ctx, -170, -70, 340, 120, 20); setc(ctx, (0.85, 0.1, 0.1, 0.9 * a)); ctx.fill()
        _text(ctx, 'OUT!', 0, 30, 100, (1, 1, 1), font='Yatra One', alpha=a)
        ctx.restore()
    if ev == 'six' and k > 1.4:
        a = smooth((k - 1.4) / 0.2)
        ctx.save(); ctx.translate(500, 180); sc = 1.6 - 0.6 * a; ctx.scale(sc, sc)
        _rrect(ctx, -170, -70, 340, 120, 20); setc(ctx, (1, 0.55, 0.05, 0.92 * a)); ctx.fill()
        _text(ctx, 'SIX!', 0, 30, 100, (1, 1, 1), font='Yatra One', alpha=a)
        ctx.restore()
    ctx.restore()


# ================================================================ the living room at night, TV on
TVR = (30, 690, 380, 260)     # TV screen rectangle (left wall)
SOFA = dict(x0=330, x1=1050, back=1150, seat=1470, bottom=1690)
CUSH = (500, 690, 880)        # seat cushion centres; the middle one is the lucky one


def livingroom(ctx, t, ev=None, ev_k=0.0, score_txt='IND 171/6', need='Need 30 off 12', glow=1.0, **kw):
    ctx.rectangle(-400, -600, W + 800, 2200)
    ctx.set_source(lin_grad(0, 0, 0, 1500, [(0, '#4a4a6e'), (1, '#5d5876')])); ctx.fill()
    r = _rng(19)
    for _ in range(30):
        x, y = r.uniform(-200, W + 200), r.uniform(-100, 1450)
        ctx.set_source(rad_grad(x, y, 1, r.uniform(40, 140), [(0, (0, 0, 0, 0.04)), (1, (0, 0, 0, 0))])); ctx.paint()
    # floor
    ctx.rectangle(-400, 1480, W + 800, 30); setc(ctx, '#3d3550'); ctx.fill()
    ctx.rectangle(-400, 1510, W + 800, 1000)
    ctx.set_source(lin_grad(0, 1510, 0, 2000, [(0, '#5a4f63'), (1, '#3e364c')])); ctx.fill()
    setc(ctx, (0, 0, 0, 0.12)); ctx.set_line_width(3)
    for y in (1580, 1680, 1810, 1980):
        ctx.move_to(-400, y); ctx.line_to(W + 400, y)
    ctx.stroke()
    # tubelight
    ctx.rectangle(380, 300, 420, 22); fill_stroke(ctx, '#eef4ff', 3, LINE)
    ctx.set_source(rad_grad(590, 310, 10, 520, [(0, (0.9, 0.95, 1, 0.18)), (1, (0.9, 0.95, 1, 0))])); ctx.paint()
    # pennant + framed photo
    poly(ctx, [(760, 520), (1010, 560), (760, 600)]); fill_stroke(ctx, '#2a5ab8', 3, LINE)
    _text(ctx, 'INDIA', 850, 572, 34, (1, 0.85, 0.3), font='Kalam', weight=BOLD)
    ctx.rectangle(460, 470, 190, 230); fill_stroke(ctx, '#8a5a2e', 5, LINE)
    ctx.rectangle(478, 488, 154, 194); setc(ctx, '#c9b48a'); ctx.fill()
    ellipse(ctx, 555, 560, 34, 38); setc(ctx, '#7a5a40'); ctx.fill()   # a framed old photo
    poly(ctx, [(500, 682), (610, 682), (590, 610), (520, 610)]); setc(ctx, '#6a5a4a'); ctx.fill()
    # TV cabinet + TV
    x0, y0, w, h = TVR
    ctx.rectangle(x0 - 20, y0 + h + 70, w + 40, 380); fill_stroke(ctx, '#6e4524', 5, LINE)
    ctx.rectangle(x0 - 20, y0 + h + 70, w + 40, 26); fill_stroke(ctx, '#8c5a2e', 4, LINE)
    ctx.rectangle(x0 + w / 2 - 20, y0 + h + 10, 40, 60); fill_stroke(ctx, '#222', 3, LINE)
    _rrect(ctx, x0 - 16, y0 - 16, w + 32, h + 32, 10); fill_stroke(ctx, '#141418', 5, LINE)
    broadcast(ctx, x0, y0, w, h, t, ev=ev, k=ev_k if ev else 0.0, score_txt=score_txt, need=need)
    # the TV's flickering blue glow over the room
    fl = glow * (0.22 + 0.05 * math.sin(t * 9) + 0.03 * math.sin(t * 23))
    ctx.set_source(rad_grad(x0 + w / 2, y0 + h / 2, 20, 1100, [(0, (0.55, 0.75, 1, fl)), (1, (0.55, 0.75, 1, 0))])); ctx.paint()


def sofa_back(ctx):
    S = SOFA
    _rrect(ctx, S['x0'] + 20, S['back'], S['x1'] - S['x0'] - 40, S['seat'] - S['back'] + 40, 50)
    ctx.set_source(lin_grad(0, S['back'], 0, S['seat'], [(0, '#9b3b3b'), (1, '#6e2626')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    for cx in CUSH:   # back cushions
        _rrect(ctx, cx - 92, S['back'] + 40, 184, 230, 40)
        fill_stroke(ctx, '#b24a48', 4, LINE)
    # seat
    ctx.rectangle(S['x0'] + 50, S['seat'] - 40, S['x1'] - S['x0'] - 100, 70)
    fill_stroke(ctx, '#8e3434', 4, LINE)


def seat_cushion(ctx, cx, lucky=False, t=0.0):
    S = SOFA
    _rrect(ctx, cx - 96, S['seat'] - 58, 192, 64, 22)
    if lucky:
        ctx.set_source(lin_grad(0, S['seat'] - 58, 0, S['seat'] + 6, [(0, '#ff9a3c'), (1, '#e0701e')]))
        ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
        _text(ctx, '★', cx, S['seat'] - 12, 40, (1, 0.95, 0.6), font='DejaVu Sans')
        # the faint glow of "luck"
        ctx.set_source(rad_grad(cx, S['seat'] - 30, 10, 140, [(0, (1, 0.8, 0.3, 0.12 + 0.05 * math.sin(t * 3))), (1, (1, 0.8, 0.3, 0))]))
        ctx.paint()
    else:
        fill_stroke(ctx, '#c25a52', 4, LINE)


def sofa_front(ctx):
    S = SOFA
    ctx.rectangle(S['x0'] + 40, S['seat'], S['x1'] - S['x0'] - 80, S['bottom'] - S['seat'] - 30)
    ctx.set_source(lin_grad(0, S['seat'], 0, S['bottom'], [(0, '#8a3030'), (1, '#5e2020')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    for ax in (S['x0'], S['x1'] - 90):   # arms
        _rrect(ctx, ax, S['seat'] - 110, 90, S['bottom'] - S['seat'] + 80, 36)
        ctx.set_source(lin_grad(ax, 0, ax + 90, 0, [(0, '#a24242'), (1, '#7a2c2c')]))
        ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    for lx in (S['x0'] + 70, S['x1'] - 70):
        ctx.rectangle(lx - 14, S['bottom'] - 30, 28, 40); fill_stroke(ctx, '#3a2418', 3, LINE)


def livingroom_front(ctx, t, sitters=None, lucky_free=True, **kw):
    sofa_back(ctx)
    for i, cx in enumerate(CUSH):
        seat_cushion(ctx, cx, lucky=(i == 1), t=t)
    if sitters:
        sitters(ctx, t)
    sofa_front(ctx)


scisets.SETS['livingroom'] = (livingroom, livingroom_front)


def tvclose(ctx, t, ev=None, ev_k=0.0, score_txt='IND 171/6', need='Need 30 off 12', **kw):
    ctx.rectangle(-600, -800, W + 1200, H + 1600); setc(ctx, '#0b0b12'); ctx.fill()
    x0, y0, w, h = 30, 560, 1020, 653
    _rrect(ctx, x0 - 24, y0 - 24, w + 48, h + 48, 18); fill_stroke(ctx, '#18181e', 6, LINE)
    broadcast(ctx, x0, y0, w, h, t, ev=ev, k=ev_k if ev else 0.0, score_txt=score_txt, need=need, big=True)
    ctx.set_source(rad_grad(540, 880, 100, 1100, [(0, (0.5, 0.7, 1, 0.12)), (1, (0.5, 0.7, 1, 0))])); ctx.paint()
    # the silhouettes of heads in front of the TV
    for (hx, hy, hr) in ((150, 1560, 120), (420, 1610, 140), (700, 1580, 125), (960, 1620, 135)):
        ellipse(ctx, hx, hy, hr, hr * 1.1); setc(ctx, '#050508'); ctx.fill()
        ellipse(ctx, hx, hy + hr * 2.2, hr * 2, hr * 1.4); ctx.fill()


scisets.SETS['tvclose'] = (tvclose, None)


# ---------------------------------------------------------------- sitters: drawn between the seat and the sofa's front
SIT = lambda f: (lambda tl, d: (lambda ctx, tg: f(ctx, tl, tg, d)))   # set options are evaluated per frame


def seated(key, x, **kw):
    """Person sitting on the sofa at x (no legs; the sofa front hides the lap)."""
    def f(ctx, tl, tg, d):
        k2 = {a: V(b, tl, d) for a, b in kw.items()}
        s = k2.pop('scale', 0.74) * CAST[key]['size']
        eye = k2.pop('eye', 1.0) * blink(tg, 0.4)
        person(ctx, PEOPLE[key], x, SOFA['seat'] - 20 + PEOPLE[key]['leg'] * s, s, tg, eye_open=eye, mouth=EP.mouth(key, tg), legs=False, **k2)
    return f


def kaalu_at(x, y, sc=0.55, **kw):
    def f(ctx, tl, tg, d):
        k2 = {a: V(b, tl, d) for a, b in kw.items()}
        xx, yy = V(x, tl, d), V(y, tl, d)
        cat_sit(ctx, KPAL, xx, yy, V(sc, tl, d) * CAST['kaalu']['size'], tg, eye_open=k2.pop('eye', 1.0) * blink(tg, 1.3),
                mouth=EP.mouth('kaalu', tg), **k2)
    return f


def both(*fs):
    def f(ctx, tl, tg, d):
        for g in fs:
            g(ctx, tl, tg, d)
    return f


def stink(x, y, a=1.0):
    """Wavy green stink lines and two buzzing flies over the lucky shirt."""
    def fx(ctx, tl, tg, d):
        aa = V(a, tl, d)
        if aa < 0.01:
            return
        for i, dx in enumerate((-70, 0, 70)):
            pts = [(x + dx + 16 * math.sin(tg * 4 + j * 0.8 + i), y - j * 22 - (tg * 40 % 22)) for j in range(9)]
            ctx.move_to(*pts[0])
            for p in pts[1:]:
                ctx.line_to(*p)
            setc(ctx, (0.55, 0.8, 0.3, 0.6 * aa)); ctx.set_line_width(7); ctx.stroke()
        for i in range(2):
            fx_ = x + 110 * math.sin(tg * 3.1 + i * 2.5); fy = y - 120 + 50 * math.sin(tg * 5.3 + i)
            ellipse(ctx, fx_, fy, 7, 6); setc(ctx, (0.1, 0.1, 0.1, aa)); ctx.fill()
            for s_ in (-1, 1):
                ellipse(ctx, fx_ + s_ * 7, fy - 7, 6, 4); setc(ctx, (0.9, 0.95, 1, 0.6 * aa * (0.5 + 0.5 * math.sin(tg * 60)))); ctx.fill()
    return fx


def confetti(t0=0.0):
    def fx(ctx, tl, tg, d):
        if tl < t0:
            return
        r = _rng(7)
        for i in range(90):
            x = r.uniform(-50, 1130); sp = r.uniform(160, 380)
            y = (r.uniform(-900, 0) + (tl - t0) * sp) % 2100 - 100
            ctx.save(); ctx.translate(x + 20 * math.sin(tg * 3 + i), y); ctx.rotate(tg * r.uniform(-6, 6))
            ctx.rectangle(-9, -5, 18, 10)
            setc(ctx, r.choice([(1, 0.55, 0.1), (1, 1, 1), (0.1, 0.6, 0.25), (0.25, 0.45, 0.9)]), 0.9); ctx.fill()
            ctx.restore()
    return fx


# ================================================================ Kaalu's Lab boards
YEL, BLU, RED, GRN = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.6, 0.5), (0.6, 0.95, 0.6)


def _coin(ctx, x, y, r, face, a, col=CHALK):
    if a <= 0.01:
        return
    ctx.new_sub_path(); ctx.arc(x, y, r, 0, 2 * math.pi)
    setc(ctx, col[:3] + (0.9 * a,)); ctx.set_line_width(5); ctx.stroke()
    ctext(ctx, face, x, y + r * 0.42, r * 1.1, a, col=col)


def _ring(ctx, x0, x1, y, h, a, col=YEL):
    if a <= 0.01:
        return
    ctx.save(); ctx.translate((x0 + x1) / 2, y); ctx.scale((x1 - x0) / 2, h / 2)
    ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2 * math.pi * min(a, 1)); ctx.restore()
    setc(ctx, col[:3] + (0.9 * min(a, 1),)); ctx.set_line_width(6); ctx.stroke()


def board_flips(ctx, t, k):
    ctext(ctx, 'FLIP A COIN...', 540, 420, 66, smooth(k * 6))
    seq = 'HHHTHHHH'
    for i, f in enumerate(seq):
        row, col = divmod(i, 4)
        x, y = 200 + col * 230, 700 + row * 250
        _coin(ctx, x, y, 80, f, smooth(k * 8 - 0.6 - i * 0.35), YEL if f == 'H' else BLU)
    _ring(ctx, 90, 990, 950, 230, smooth(k * 4 - 2.2), RED)
    ctext(ctx, 'FOUR in a row!', 540, 1180, 62, smooth(k * 4 - 2.6), col=RED)
    ctext(ctx, 'lucky coin? no.', 540, 1300, 52, smooth(k * 4 - 3.2))


_SEQ = None


def _hundred():
    global _SEQ
    if _SEQ is None:
        for seed in range(200):
            r = _rng(seed)
            s = ''.join(r.choice('HT') for _ in range(100))
            runs, i = [], 0
            while i < 100:
                j = i
                while j < 100 and s[j] == s[i]:
                    j += 1
                if j - i >= 4:
                    runs.append((i, j))
                i = j
            if max(b - a for a, b in runs) >= 6 and 4 <= len(runs) <= 7:
                _SEQ = (s, runs)
                break
    return _SEQ


def board_strip(ctx, t, k):
    ctext(ctx, '100 FLIPS', 540, 420, 66, smooth(k * 6))
    s, runs = _hundred()
    inrun = set()
    for a_, b_ in runs:
        inrun.update(range(a_, b_))
    for i, f in enumerate(s):
        row, col = divmod(i, 10)
        x, y = 135 + col * 90, 560 + row * 92
        a = smooth(k * 7 - 0.5 - i * 0.025)
        ctext(ctx, f, x, y + 18, 50, a, col=(YEL if f == 'H' else BLU) if i in inrun and k > 0.55 else CHALK)
    for n, (a_, b_) in enumerate(runs):   # circle every streak, row by row
        g = smooth(k * 6 - 3.4 - n * 0.25)
        i = a_
        while i < b_:
            row = i // 10
            j = min(b_, (row + 1) * 10)
            _ring(ctx, 135 + (i % 10) * 90 - 40, 135 + ((j - 1) % 10) * 90 + 40, 560 + row * 92, 84, g, RED)
            i = j
    ctext(ctx, 'streaks are NORMAL', 540, 1520, 60, smooth(k * 5 - 4.0), col=GRN)


def board_season(ctx, t, k):
    ctext(ctx, "TARA'S CHECK: LAST SEASON", 540, 420, 52, smooth(k * 6))
    base = 1240
    groups = [('lucky cushion', 330, 0.6, YEL), ('not lucky', 750, 2.4, BLU)]
    for name, x, t0, col in groups:
        g = smooth(k * 6 - t0)
        if g <= 0.01:
            continue
        for j, (lab, h, c2) in enumerate((('won', 300, GRN), ('lost', 290, RED))):
            bx = x - 85 + j * 170
            top = base - h * smooth(k * 6 - t0 - 0.3)
            chalk_line(ctx, [(bx - 60, base), (bx - 60, top), (bx + 60, top), (bx + 60, base)], g, 7, c2)
            for q in range(int((base - top) / 28)):
                chalk_line(ctx, [(bx - 56, base - 14 - q * 28), (bx + 56, base - 30 - q * 28)], g, 3, c2, 0.5)
            ctext(ctx, lab, bx, base + 55, 40, g, col=c2)
        ctext(ctx, name, x, base + 130, 46, g, col=col)
        ctext(ctx, 'about half', x, base - 360, 44, smooth(k * 6 - t0 - 1.0))
    chalk_line(ctx, [(120, base), (960, base)], smooth(k * 6 - 0.3), 6)
    ctext(ctx, 'cushion makes no difference', 540, 1560, 52, smooth(k * 6 - 4.6), col=GRN)


def board_arrow(ctx, t, k):
    ctext(ctx, 'WHICH WAY DOES IT GO?', 540, 420, 58, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    # stadium
    sx, sy = 230, 760
    chalk_line(ctx, [(sx - 140 + i * 9.33, sy + 60 * math.sin(i / 30 * math.pi)) for i in range(31)], a, 6, GRN)
    chalk_line(ctx, [(sx - 140, sy), (sx - 140, sy - 90), (sx + 140, sy - 90), (sx + 140, sy)], a, 6, GRN)
    for fx_ in (sx - 120, sx + 120):
        chalk_line(ctx, [(fx_, sy - 90), (fx_, sy - 190)], a, 5)
        ctext(ctx, '*', fx_, sy - 190, 50, a, col=YEL)
    ctext(ctx, 'stadium', sx, sy + 130, 44, a)
    # TV
    b = smooth(k * 6 - 1.4)
    tx, ty = 820, 760
    chalk_line(ctx, [(tx - 120, ty - 80), (tx + 120, ty - 80), (tx + 120, ty + 70), (tx - 120, ty + 70), (tx - 120, ty - 80)], b, 6, BLU)
    chalk_line(ctx, [(tx - 40, ty + 70), (tx - 60, ty + 110)], b, 5, BLU)
    chalk_line(ctx, [(tx + 40, ty + 70), (tx + 60, ty + 110)], b, 5, BLU)
    ctext(ctx, 'TV', tx, ty + 20, 60, b, col=BLU)
    c = smooth(k * 5 - 1.6)
    chalk_line(ctx, [(390, 720), (lerp(390, 680, c), 720)], c, 9, YEL)
    if c > 0.95:
        chalk_line(ctx, [(650, 695), (690, 720), (650, 745)], 1, 9, YEL)
    ctext(ctx, 'signal', 535, 680, 40, c, col=YEL)
    # sofa
    d = smooth(k * 6 - 2.6)
    fx_, fy = 820, 1220
    chalk_line(ctx, [(fx_ - 150, fy), (fx_ - 150, fy - 110), (fx_ + 150, fy - 110), (fx_ + 150, fy)], d, 7, RED)
    chalk_line(ctx, [(fx_ - 150, fy - 40), (fx_ + 150, fy - 40)], d, 6, RED)
    ctext(ctx, 'sofa', fx_, fy + 70, 44, d, col=RED)
    chalk_line(ctx, [(tx, ty + 130), (fx_, fy - 140)], smooth(k * 5 - 2.6), 7, YEL)
    # nothing goes back: dotted arrow from sofa to stadium, crossed out
    e = smooth(k * 5 - 3.4)
    for q in range(8):
        u0, u1 = q / 8, q / 8 + 0.06
        chalk_line(ctx, [(lerp(660, 300, u0), lerp(1180, 860, u0)), (lerp(660, 300, u1), lerp(1180, 860, u1))], e, 6, CHALK)
    f = smooth(k * 5 - 4.0)
    chalk_line(ctx, [(410, 930), (550, 1090)], f, 12, RED)
    chalk_line(ctx, [(550, 930), (410, 1090)], f, 12, RED)
    ctext(ctx, 'sofa -> bowler: NOTHING', 540, 1480, 54, smooth(k * 5 - 4.3), col=RED)


def board_control(ctx, t, k):
    ctext(ctx, 'ILLUSION OF CONTROL', 540, 420, 62, smooth(k * 6))
    a = smooth(k * 6 - 0.5)
    # a player on the field touching his lucky thread: calm
    px, py = 280, 900
    chalk_line(ctx, [(px, py - 120), (px, py + 60)], a, 8, BLU)
    ctx.new_sub_path(); ctx.arc(px, py - 160, 40, 0, 2 * math.pi); setc(ctx, BLU + (0.9 * a,)); ctx.set_line_width(7); ctx.stroke()
    chalk_line(ctx, [(px - 70, py + 180), (px, py + 60), (px + 70, py + 180)], a, 8, BLU)
    chalk_line(ctx, [(px, py - 80), (px + 90, py - 30), (px + 110, py + 120)], a, 8, BLU)   # holds a bat
    chalk_line(ctx, [(px + 110, py + 120), (px + 130, py + 260)], a, 14, YEL)
    ctext(ctx, 'player', px, py + 270, 44, a, col=BLU)
    ctext(ctx, 'ritual -> calm nerves', px + 10, py + 340, 40, smooth(k * 6 - 1.4), col=GRN)
    ctext(ctx, 'can help', px, py + 400, 40, smooth(k * 6 - 1.6), col=GRN)
    # a fan on the sofa crossing fingers: no effect on the match
    b = smooth(k * 6 - 2.4)
    fx_, fy = 800, 900
    ctx.new_sub_path(); ctx.arc(fx_, fy - 160, 40, 0, 2 * math.pi); setc(ctx, RED + (0.9 * b,)); ctx.set_line_width(7); ctx.stroke()
    chalk_line(ctx, [(fx_, fy - 120), (fx_, fy + 40)], b, 8, RED)
    chalk_line(ctx, [(fx_ - 130, fy + 40), (fx_ + 130, fy + 40), (fx_ + 130, fy + 130), (fx_ - 130, fy + 130), (fx_ - 130, fy + 40)], b, 6, RED)
    chalk_line(ctx, [(fx_, fy - 90), (fx_ - 50, fy - 180)], b, 7, RED)
    chalk_line(ctx, [(fx_ - 62, fy - 170), (fx_ - 38, fy - 205)], b, 5, RED)
    chalk_line(ctx, [(fx_ - 38, fy - 170), (fx_ - 62, fy - 205)], b, 5, RED)
    ctext(ctx, 'fan', fx_, fy + 210, 44, b, col=RED)
    ctext(ctx, 'feels in control', fx_, fy + 270, 40, smooth(k * 6 - 3.2))
    ctext(ctx, 'FAN, NOT FIELDER', 540, 1560, 64, smooth(k * 6 - 4.4), col=YEL)


scisets.BOARDS.update(flips=board_flips, strip=board_strip, season=board_season, arrow=board_arrow, control=board_control)

# ================================================================ shots
FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
TINT = (0.88, 0.9, 1.0)
ROOM = dict(set='livingroom', tint=TINT)
ARM_L = (375, 1362)                    # Kaalu on the sofa's left arm
CUSHION = (CUSH[1], SOFA['seat'] - 52)  # Kaalu on the lucky cushion
LOOK_TV = (-0.9, -0.1)


def crowd(expr='tense', arms=None, look=LOOK_TV, jump=0.0, turn=-0.3):
    """Lallan, Munna and Aunty standing behind the sofa."""
    arms = arms or {}
    return [Actor('lallan', 'stand', at=(470, 1640), scale=0.68, expr=expr, arms=arms.get('lallan', 'fist'), look=look,
                  turn=turn, jump=jump),
            Actor('munna', 'stand', at=(1010, 1560), scale=0.68, expr=expr, arms=arms.get('munna', 'pray'), look=look,
                  turn=turn, jump=jump),
            Actor('aunty', 'stand', at=(880, 1640), scale=0.68, expr=expr, arms=arms.get('aunty', 'cover_eyes'), look=look,
                  turn=turn, jump=jump)]


# ---- title: the gully crammed round the TV, Pappu frozen on the lucky cushion
EP.shot('title', dur=6.6, **ROOM, cam=move((540, 1180, 1.0), (540, 1220, 1.06)), music='intro',
        sitters=SIT(both(seated('pappu_fan', CUSH[1], expr='tense', arms='grip', look=LOOK_TV, turn=-0.25),
                         kaalu_at(*ARM_L, look=(0.6, 0.2), smile=0.2))),
        actors=crowd())

# ---- cold open: Pappu leaps up to shout at the TV, Kaalu hops onto the warm cushion
HOP = lambda tl, d: smooth(min(max((tl - 1.3) / 0.5, 0), 1))
EP.shot('hop', dur=3.0, **ROOM, cam=move((540, 1200, 1.0), (560, 1240, 1.1)), music='tension',
        card='India need 30 off 12', sfx=[(1.3, 'whoosh')],
        sitters=SIT(kaalu_at(lambda tl, d: lerp(ARM_L[0], CUSHION[0], HOP(tl, d)),
                             lambda tl, d: lerp(ARM_L[1], CUSHION[1], HOP(tl, d)) - math.sin(HOP(tl, d) * math.pi) * 140,
                             smile=lambda tl, d: 0.5 * HOP(tl, d), look=(-0.3, 0.1))),
        actors=crowd() + [Actor('pappu_fan', 'stand', at=(560, 1900), scale=0.78, front=True, arms='fist', expr='tense',
                                lean=-0.2, look=LOOK_TV, turn=-0.4,
                                jump=lambda tl, d: 0.25 * smooth(min(tl / 0.4, 1)) * (1 - smooth((tl - 0.4) / 0.4)))])

# ---- on TV: bowled!
EP.shot('wicket', dur=2.8, set='tvclose', ev='wicket', ev_k=lambda tl, d: tl - 0.2, music='none',
        cam=move((540, 900, 1.0), (540, 880, 1.06)), sfx=[(0.95, 'stumps'), (1.15, 'groan')],
        score_txt=lambda tl, d: 'IND 171/6' if tl < 1.1 else 'IND 171/7')

# ---- the blame
EP.shot('blame', lines=['p1', 'k1'], pre=0.2, post=0.6, **ROOM, music='playful', score_txt='IND 171/7',
        cam=move((560, 1240, 1.08), (580, 1250, 1.14)), sfx=[(0.1, 'gasp')],
        sitters=SIT(kaalu_at(*CUSHION, smile=lambda tl, d: 0.0 if tl < d - 1.8 else 0.2, look=(-0.4, 0.0),
                             brows=lambda tl, d: 0.0 if tl < d - 1.8 else -0.4)),
        actors=crowd(expr='shock', look=(0.4, 0.3), turn=0.0, arms={'aunty': 'shrug', 'munna': 'down'}) +
               [Actor('pappu_fan', 'stand', at=(430, 1900), scale=0.78, front=True, arms='point_r', expr='angry',
                      look=(0.9, 0.2), turn=0.35, shake=lambda tl, d: 0.6 if tl < 2.0 else 0)])

# ---- the system (and the shirt)
EP.shot('shirt', lines=['p2', 'd0', 't1'], pre=0.3, post=0.8, **ROOM, music='playful', score_txt='IND 171/7',
        cam=move((540, 1260, 1.02), (540, 1280, 1.1)), card='Shirt unwashed since: 3 matches',
        sitters=SIT(kaalu_at(*CUSHION, smile=0.4, look=(-0.2, 0.2))),
        fx=stink(560, 1330),
        actors=crowd(expr='worried', look=(0.0, 0.2), turn=0.0, arms={'aunty': 'down', 'munna': 'down', 'lallan': 'down'}) +
               [Actor('pappu_fan', 'stand', at=(560, 1900), scale=0.78, front=True,
                      arms=lambda tl, d: 'up' if tl < 3.0 else ('shrug' if tl < 6.5 else 'hips'),
                      expr=lambda tl, d: 'proud' if tl < 6.5 else 'worried', look=(0.0, -0.1)),
                Actor('dadi', 'stand', at=(900, 1930), scale=0.78, front=True, arms='chin', expr='angry',
                      look=(-0.8, -0.2), turn=-0.3, eye=0.6),
                Actor('tara', 'stand', at=(190, 1950), scale=0.74, front=True, arms='book', book=True, expr='curious',
                      look=(0.8, -0.2), turn=0.3)])

# ---- Kaalu's Lab
EP.shot('lab_flips', lines=['k2'], pre=1.0, post=1.0, board='flips', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.0, 'chalk'), (3.0, 'boing')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_strip', lines=['k3', 'k4'], pre=0.4, post=1.2, board='strip', k=FILL, sfx=[(0.5, 'chalk'), (4.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_season', lines=['k5'], pre=0.4, post=1.2, board='season', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_arrow', lines=['k6'], pre=0.4, post=1.2, board='arrow', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi watches the nervous faces
EP.shot('dadi', lines=['d1'], pre=0.6, post=0.6, **ROOM, music='calm', fade=True, score_txt='IND 176/7',
        need='Need 25 off 9', cam=move((560, 1250, 1.05), (580, 1250, 1.12)),
        sitters=SIT(kaalu_at(*CUSHION, smile=0.2, look=(-0.6, 0.0))),
        actors=crowd(expr='worried') +
               [Actor('dadi', 'stand', at=(930, 1930), scale=0.78, front=True, arms='fan', wave=0.3, expr='kind',
                      look=(-0.7, -0.2), turn=-0.3)])
EP.shot('lab_control', lines=['k7', 'k8'], pre=0.5, post=1.2, board='control', k=FILL, flash=0.3, music='playful',
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- punchline: last ball, Pappu banished to the doorway in a washed shirt
EP.shot('lastball', lines=['k9'], pre=0.4, post=0.3, **ROOM, music='tension', score_txt='IND 195/8',
        need='Need 6 off 1', cam=move((560, 1220, 1.04), (560, 1240, 1.1)),
        sitters=SIT(kaalu_at(*CUSHION, smile=0.3, look=(-0.6, 0.0))),
        actors=crowd(expr='tense') +
               [Actor('pappu_clean', 'stand', at=(940, 1930), scale=0.78, front=True, arms='pray', expr='tense',
                      look=LOOK_TV, turn=-0.3, sweat=1.0, shake=0.3)])
EP.shot('six', dur=3.2, set='tvclose', ev='six', ev_k=lambda tl, d: tl - 0.2, music='none', score_txt='IND 195/8', need='Need 6 off 1',
        cam=move((540, 900, 1.0), (540, 860, 1.08)), sfx=[(0.75, 'bat'), (1.4, 'roar')])
JUMP = lambda tl, d: 0.25 * abs(math.sin(tl * 5))
EP.shot('win', lines=['p3', 'k10'], pre=0.2, post=0.8, **ROOM, music='finale', score_txt='IND 201/8', need='INDIA WIN!',
        cam=move((560, 1220, 1.05), (560, 1240, 1.12)), sfx=[(0.1, 'roar')],
        fx=both(confetti(0.0), kaalu_at(560, 1500, 0.4, smile=lambda tl, d: 0.0 if tl < d - 2.2 else 0.4, look=(0.2, 0.1),
                                        eye=lambda tl, d: 1.0 if tl < d - 2.2 else 0.55)),
        actors=crowd(expr='joy', arms={'lallan': 'up', 'munna': 'cheer', 'aunty': 'up'}, jump=JUMP, look=(0, 0), turn=0) +
               [Actor('pappu_clean', 'stand', at=(560, 1900), scale=0.78, front=True, arms='grip', expr='joy',
                      jump=lambda tl, d: 0.18 * abs(math.sin(tl * 4)) if tl < d - 2.4 else 0, look=(0.0, 0.1))])

# ---- Kaalu's Rule
EP.shot('end', lines=['k11', 'k12'], pre=0.8, post=3.0, set='rooftop', tod='night', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
