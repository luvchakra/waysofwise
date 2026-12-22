"""The Ways of Superstitions, Season 3, Episode 21: The Peepal Tree at Midnight (ghosts in the peepal, and the forwarded
"peepal gives oxygen all night" claim).

Everything new for this episode (the peepal set by night and by day, Lallan the neighbour, the cricket ball, torch,
fruit bat, Lallan's phone forward, two Lab boards, rustle/flap/cricket SFX and the new Hindi words) is registered from
this file into the framework's tables at import time, so the shared framework code is untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, voices, hindi, people, score
from wos.scisets import ctext, chalk_line, _rng, CHALK
from wos.sets import sky
from wos.people import body_metrics

# ------------------------------------------------------------------ new Hindi words (said the everyday way)
hindi.WORDS.update({'peepal': 'पीपल', 'chudail': 'चुड़ैल', 'neeche': 'नीचे', 'raat': 'रात', 'ko': 'को', 'ke': 'के',
                    'bhoot': 'भूत', 'lallan': 'लल्लन', 'diya': 'दीया', 'gully': 'गली'})
hindi.EDGE.update({'peepal': 'Pee-pul', 'chudail': 'Chu-dale', 'lallan': 'Lull-un'})

# ------------------------------------------------------------------ Lallan, the neighbour (same look/voice as episode 9)
voices.VOICES['lallan'] = dict(voice='hm_omega', accent='in', speed=1.0, pitch=0.94, formant='shifted',
                               eq='highpass=f=80,equalizer=f=2500:t=q:w=1.2:g=2', gain_db=1.5)
people.PEOPLE['lallan'] = dict(people.PAPPU, name='lallan', height=860, head=108, shoulder=96, hip=84, belly=0.0,
                               skin='#a36a40', skin_shade='#7f4e2c', skin_light='#c58a5c', blush='#b9644a',
                               hair='#1a1410', hair_light='#3a3028', style=None, mustache=True,
                               top='#5d6b45', top_shade='#46532f', top_print='#46532f', check=False, top_len=0.55,
                               bottom='#3b3a44', bottom_shade='#2a2930', shoe='#2b2018', shoe2='#2b2018', pen=False,
                               iris='#2a1a10', eye_size=0.92, brow='#120c08')
PEOPLE['lallan'] = people.PEOPLE['lallan']
CAST['lallan'] = dict(pal=None, kind='human', voice='lallan', size=1.26, sub='#c9e6a0')

# ------------------------------------------------------------------ SFX: leaf rustle, bat flaps, night crickets, ball roll
_sfx0 = score.Mix.sfx_at


def _sfx(self, t, name):
    SR = score.SR
    if name == 'rustle':          # dry peepal leaves whispering, 2.2 s
        m = int(2.2 * SR); tm = np.arange(m) / SR
        n = self.rng.standard_normal(m)
        band = score.lp(n, 6500) - score.lp(n, 1500)
        flick = 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 7.3 * tm) * np.sin(2 * np.pi * 2.1 * tm + 1))
        env = np.sin(np.pi * np.clip(tm / 2.2, 0, 1)) ** 0.8
        self.add(self.sfx, t, band * flick * env, 0.10)
    elif name == 'flap':          # leathery wing beats, 1.2 s
        for k in range(6):
            mm = int(0.11 * SR); tm = np.arange(mm) / SR
            b = score.lp(self.rng.standard_normal(mm), 900) * np.sin(np.pi * tm / 0.11) ** 2
            self.add(self.sfx, t + k * 0.17, b * (1 - k * 0.12), 0.5)
    elif name == 'crickets':      # night ambience, 6 s
        m = int(6 * SR); tm = np.arange(m) / SR
        chirp = np.sin(2 * np.pi * 4300 * tm) * (np.sin(2 * np.pi * 28 * tm) > 0.3) * (np.sin(2 * np.pi * 0.9 * tm) > 0)
        env = np.minimum(1, np.minimum(tm / 0.8, (6 - tm) / 1.2))
        self.add(self.sfx, t, chirp * env, 0.025)
    elif name == 'roll':          # leather ball rolling on dirt, 1.4 s
        m = int(1.4 * SR); tm = np.arange(m) / SR
        r = score.lp(self.rng.standard_normal(m), 500) * (0.6 + 0.4 * np.sin(2 * np.pi * 11 * tm)) * np.exp(-tm * 1.8)
        self.add(self.sfx, t, r, 0.6)
    else:
        _sfx0(self, t, name)


score.Mix.sfx_at = _sfx

# ------------------------------------------------------------------ the peepal tree
_LEAVES = None


def _leaf_layout():
    global _LEAVES
    if _LEAVES is None:
        r = _rng(21)
        L = []
        # canopy lobes: (cx, cy, rx, ry)
        lobes = [(540, 380, 620, 330), (180, 560, 330, 230), (900, 540, 330, 240), (540, 100, 520, 260),
                 (60, 250, 260, 220), (1040, 260, 260, 220)]
        for (cx, cy, rx, ry) in lobes:
            for _ in range(95):
                a = r.uniform(0, 2 * math.pi)
                d = math.sqrt(r.uniform(0, 1))
                L.append((cx + math.cos(a) * rx * d, cy + math.sin(a) * ry * d, r.uniform(0.75, 1.2),
                          r.uniform(-0.6, 0.6) + math.pi / 2, r.uniform(0, 9), r.uniform(0, 1)))
        L.sort(key=lambda q: q[1])
        _LEAVES = L
    return _LEAVES


def peepal_leaf(ctx, x, y, s, ang):
    """Heart-shaped peepal leaf with its long dripping tip; (x, y) = where the stalk meets the leaf."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang - math.pi / 2)
    ctx.move_to(0, 0)
    ctx.curve_to(-22 * s, -10 * s, -30 * s, 22 * s, -14 * s, 40 * s)
    ctx.curve_to(-6 * s, 50 * s, -2 * s, 58 * s, 0, 80 * s)      # the long tip
    ctx.curve_to(2 * s, 58 * s, 6 * s, 50 * s, 14 * s, 40 * s)
    ctx.curve_to(30 * s, 22 * s, 22 * s, -10 * s, 0, 0)
    ctx.close_path()
    ctx.restore()


def peepal(ctx, t, night=True, lamp=1.0, breeze=1.0, dark=0.0):
    """The big old peepal: buttress trunk on a stone chabutra, red threads, canopy of fluttering leaves."""
    leaf_hi = ('#b9d6b0' if night else '#9fd06a')
    leaf_lo = ('#2c4a3c' if night else '#3f7a2e')
    mass = ('#16261f' if night else '#2f5a22')
    if dark > 0.5:
        leaf_hi, leaf_lo, mass = '#1a1d26', '#0d0f15', '#07080c'
    # dark canopy masses behind the leaves (sway together)
    sw = math.sin(t * 0.9) * 10 * breeze
    for (cx, cy, rx, ry) in ((540, 380, 640, 340), (170, 580, 340, 230), (910, 560, 340, 240), (540, 90, 540, 260)):
        ellipse(ctx, cx + sw, cy, rx, ry)
        setc(ctx, mass)
        ctx.fill()
    # trunk with buttress roots
    ctx.move_to(330, 1470)
    ctx.curve_to(420, 1420, 450, 1300, 460, 1100)
    ctx.curve_to(470, 900, 430, 760, 360, 640)      # left branch
    ctx.line_to(420, 620)
    ctx.curve_to(500, 720, 530, 760, 545, 780)
    ctx.curve_to(560, 700, 600, 620, 700, 560)      # right branch
    ctx.line_to(740, 600)
    ctx.curve_to(660, 700, 640, 900, 650, 1100)
    ctx.curve_to(660, 1300, 690, 1420, 790, 1470)
    ctx.close_path()
    if dark > 0.5:
        setc(ctx, '#050608')
        ctx.fill()
    else:
        ctx.set_source(lin_grad(400, 0, 720, 0, [(0, '#3a2e2a' if night else '#6a5444'), (0.45, '#6a5a52' if night else '#a08a74'),
                                                 (1, '#2a2220' if night else '#5a4636')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(5)
        ctx.stroke()
        for k in range(7):   # bark ridges
            xx = 470 + k * 26
            ctx.move_to(xx, 1440)
            ctx.curve_to(xx - 10, 1250, xx + 12, 1050, xx - 4, 820 + abs(k - 3) * 30)
            setc(ctx, (0, 0, 0, 0.22))
            ctx.set_line_width(4)
            ctx.stroke()
        for j in range(3):   # red and yellow sacred threads around the trunk
            yy = 1180 + j * 22
            ctx.move_to(452, yy)
            ctx.curve_to(500, yy + 26, 610, yy + 26, 652, yy)
            setc(ctx, ('#d0302c', '#f0c040', '#d0302c')[j])
            ctx.set_line_width(6)
            ctx.stroke()
    # stone chabutra platform
    ellipse(ctx, 560, 1470, 420, 70)
    fill_stroke(ctx, '#5a5a66' if night else '#b8a890', 5, LINE)
    ctx.rectangle(140, 1470, 840, 60)
    ctx.set_source(lin_grad(0, 1470, 0, 1530, [(0, '#4a4a56' if night else '#a89880'), (1, '#33333c' if night else '#8a7a66')]))
    ctx.fill()
    ellipse(ctx, 560, 1530, 420, 70)
    setc(ctx, '#2e2e36' if night else '#8a7a66')
    ctx.fill()
    ellipse(ctx, 560, 1470, 420, 70)
    setc(ctx, '#6a6a78' if night else '#c8b89e')
    ctx.fill()
    # fluttering leaves: each one trembles on its own flexible stalk
    for (x, y, s, a0, ph, sh) in _leaf_layout():
        a = a0 + breeze * (0.28 * math.sin(t * (5 + ph * 0.6) + ph) + 0.12 * math.sin(t * 13 + ph * 3))
        peepal_leaf(ctx, x + sw * (1 - y / 1000), y, 0.62 * s, a)
        lit = sh
        if night and lamp > 0:
            lit = sh * 0.5 + 0.5 * lamp * max(0, 1 - math.hypot(x - 100, y - 700) / 900)
        lit = lit * (0.6 + 0.4 * (0.5 + 0.5 * math.sin(t * 6 + ph)))
        setc(ctx, mix(leaf_lo, leaf_hi, lit))
        ctx.fill()


def _ground(ctx, night):
    ctx.rectangle(-400, 1150, W + 800, 260)   # far compound wall at the end of the gully
    ctx.set_source(lin_grad(0, 1150, 0, 1410, [(0, '#2c2838' if night else '#d8b48c'), (1, '#24202e' if night else '#c49e78')]))
    ctx.fill()
    ctx.rectangle(-400, 1140, W + 800, 22)
    setc(ctx, '#3a3446' if night else '#e6c8a0')
    ctx.fill()
    ctx.rectangle(-400, 1400, W + 800, H + 600)
    ctx.set_source(lin_grad(0, 1400, 0, H, [(0, '#3a3440' if night else '#c9b08e'), (1, '#1e1b22' if night else '#9e8466')]))
    ctx.fill()
    r = _rng(5)
    for _ in range(40):
        ellipse(ctx, r.uniform(-100, 1180), r.uniform(1560, 2000), r.uniform(6, 14), r.uniform(3, 6))
        setc(ctx, (0, 0, 0, 0.18))
        ctx.fill()


def _houses(ctx, night):
    """Low gully houses on both sides, behind the tree."""
    for (x0, w, h, col) in ((-300, 380, 760, '#4a3a5a'), (820, 560, 700, '#3e3650')):
        c = col if night else mix(col, '#e7b98a', 0.75)
        ctx.rectangle(x0, 1450 - h, w, h)
        setc(ctx, c)
        ctx.fill()
        for k in range(3):
            wx = x0 + 60 + k * 130
            if wx > x0 + w - 60:
                continue
            ctx.rectangle(wx, 1450 - h + 120, 70, 90)
            setc(ctx, (1, 0.82, 0.45, 0.75) if night and k != 1 else (0.15, 0.12, 0.2, 0.7))
            ctx.fill()


def _lamp(ctx, t, on):
    x, y = 110, 640
    ctx.rectangle(x - 10, y, 20, 1000)
    setc(ctx, '#2a2a30')
    ctx.fill()
    ctx.move_to(x, y)
    ctx.line_to(x + 90, y - 20)
    setc(ctx, '#2a2a30')
    ctx.set_line_width(12)
    ctx.stroke()
    if on > 0:
        fl = 0.92 + 0.08 * math.sin(t * 31) * (math.sin(t * 2.3) > 0.85)
        ctx.set_source(rad_grad(x + 100, y, 10, 700, [(0, (1, 0.95, 0.75, 0.45 * on * fl)), (1, (1, 0.9, 0.6, 0))]))
        ctx.arc(x + 100, y, 700, 0, 2 * math.pi)
        ctx.fill()
        poly(ctx, [(x + 80, y + 10), (x + 120, y + 10), (x + 560, 1750), (x - 200, 1750)])
        ctx.set_source(lin_grad(0, y, 0, 1750, [(0, (1, 0.95, 0.75, 0.22 * on * fl)), (1, (1, 0.9, 0.6, 0))]))
        ctx.fill()
    ellipse(ctx, x + 100, y + 6, 26, 12)
    setc(ctx, '#fff6d0' if on else '#888')
    ctx.fill()


def peepal_night(ctx, t, lamp=1.0, breeze=1.0, dark=0.0, **kw):
    sky(ctx, t, 'night')
    _ground(ctx, True)
    if dark < 0.5:
        _houses(ctx, True)
    if dark < 0.5:
        _lamp(ctx, t, lamp)
    peepal(ctx, t, night=True, lamp=lamp if dark < 0.5 else 0, breeze=breeze, dark=dark)


def peepal_day(ctx, t, breeze=0.6, **kw):
    sky(ctx, t, 'morning')
    _ground(ctx, False)
    _houses(ctx, False)
    peepal(ctx, t, night=False, lamp=0, breeze=breeze)


scisets.SETS['peepalnight'] = (peepal_night, None)
scisets.SETS['peepalday'] = (peepal_day, None)


# ------------------------------------------------------------------ props
def cricket_ball(ctx, x, y, sc, t=0.0, spin=0.0):
    ellipse(ctx, x, y - 22 * sc, 22 * sc, 22 * sc)
    ctx.set_source(rad_grad(x - 8 * sc, y - 30 * sc, 2, 26 * sc, [(0, '#ff6a5a'), (1, '#9a1a16')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3 * sc)
    ctx.stroke()
    a = spin
    ctx.save()
    ctx.translate(x, y - 22 * sc)
    ctx.rotate(a)
    ctx.move_to(-18 * sc, -8 * sc)
    ctx.curve_to(-6 * sc, -2 * sc, 6 * sc, -2 * sc, 18 * sc, -8 * sc)
    setc(ctx, '#f6e6c8')
    ctx.set_line_width(2.5 * sc)
    ctx.stroke()
    ctx.restore()


def diya(ctx, x, y, sc, t=0.0):
    ctx.set_source(rad_grad(x, y - 30 * sc, 2, 90 * sc, [(0, (1, 0.8, 0.4, 0.55)), (1, (1, 0.6, 0.2, 0))]))
    ctx.arc(x, y - 30 * sc, 90 * sc, 0, 2 * math.pi)
    ctx.fill()
    ctx.move_to(x - 30 * sc, y - 12 * sc)
    ctx.curve_to(x - 26 * sc, y + 10 * sc, x + 26 * sc, y + 10 * sc, x + 30 * sc, y - 12 * sc)
    ctx.close_path()
    fill_stroke(ctx, '#c0602c', 3 * sc, LINE)
    fl = 1 + 0.15 * math.sin(t * 13 + x)
    ctx.move_to(x, y - 14 * sc)
    ctx.curve_to(x - 9 * sc, y - 24 * sc, x - 3 * sc, y - 40 * sc * fl, x, y - 48 * sc * fl)
    ctx.curve_to(x + 3 * sc, y - 40 * sc * fl, x + 9 * sc, y - 24 * sc, x, y - 14 * sc)
    setc(ctx, '#ffd35a')
    ctx.fill()


def villagers(ctx, x, y, sc, t=0.0):
    """Sepia silhouettes sitting in a circle under the tree (flashback)."""
    r = _rng(4)
    for k in range(9):
        px = x + (k - 4) * 95 * sc
        py = y + abs(k - 4) * -8 * sc
        hgt = r.uniform(0.85, 1.1)
        setc(ctx, (0.22, 0.15, 0.1, 0.85))
        ellipse(ctx, px, py - 150 * sc * hgt, 30 * sc, 34 * sc)
        ctx.fill()
        poly(ctx, [(px - 52 * sc, py), (px + 52 * sc, py), (px + 36 * sc, py - 118 * sc * hgt), (px - 36 * sc, py - 118 * sc * hgt)])
        ctx.fill()


PROPS.update(ball=cricket_ball, diya21=diya, villagers=villagers)


def fruit_bat(ctx, x, y, s, t, flap=1.0, hang=0.0):
    """A small fruit bat; hang=1 folded upside down, flap=1 wings beating."""
    ctx.save()
    ctx.translate(x, y)
    if hang > 0.5:
        ctx.rotate(math.pi)
    beat = math.sin(t * 14) if flap > 0 else -0.6
    for side in (-1, 1):
        ctx.save()
        ctx.scale(side, 1)
        spread = 1.0 if flap > 0 else 0.35
        tipy = -60 * s * beat
        ctx.move_to(10 * s, -6 * s)
        ctx.curve_to(60 * s * spread, -40 * s + tipy * 0.5, 110 * s * spread, -30 * s + tipy, 130 * s * spread, tipy)
        ctx.line_to(105 * s * spread, 20 * s + tipy * 0.4)
        ctx.line_to(80 * s * spread, 10 * s + tipy * 0.3)
        ctx.line_to(55 * s * spread, 26 * s + tipy * 0.2)
        ctx.line_to(30 * s * spread, 16 * s)
        ctx.line_to(10 * s, 20 * s)
        ctx.close_path()
        fill_stroke(ctx, '#3a2a2a', 3 * s, LINE)
        ctx.restore()
    ellipse(ctx, 0, 6 * s, 20 * s, 30 * s)
    fill_stroke(ctx, '#6a4a34', 3 * s, LINE)
    ellipse(ctx, 0, -28 * s, 18 * s, 16 * s)
    fill_stroke(ctx, '#7a5a40', 3 * s, LINE)
    for side in (-1, 1):
        poly(ctx, [(side * 8 * s, -40 * s), (side * 16 * s, -58 * s), (side * 18 * s, -38 * s)])
        fill_stroke(ctx, '#6a4a34', 2 * s, LINE)
        ellipse(ctx, side * 7 * s, -30 * s, 4 * s, 4 * s)
        setc(ctx, '#111')
        ctx.fill()
        ellipse(ctx, side * 7 * s - 1.5 * s, -31.5 * s, 1.5 * s, 1.5 * s)
        setc(ctx, (1, 1, 1, 0.9))
        ctx.fill()
    ctx.restore()


# ------------------------------------------------------------------ Kaalu's Lab boards
YEL, BLU, PNK, GRN = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.6, 0.6), (0.6, 0.95, 0.6)


def _chalk_leaf(ctx, cx, cy, s, a, col=CHALK, ang=0.0, w=6):
    pts = []
    for i in range(61):
        u = i / 60 * 2 * math.pi
        # heart with a long tip: polar-ish outline
        hx = 16 * math.sin(u) ** 3
        hy = -(13 * math.cos(u) - 5 * math.cos(2 * u) - 2 * math.cos(3 * u) - math.cos(4 * u))
        tip = max(0, hy) ** 2 * 0.06
        x, y = hx * s, (hy + tip) * s
        ca, sa = math.cos(ang), math.sin(ang)
        pts.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
    chalk_line(ctx, pts, a, w, col)
    ca, sa = math.cos(ang), math.sin(ang)
    chalk_line(ctx, [(cx + 13 * s * sa, cy - 13 * s * ca), (cx - 24 * s * sa, cy + 24 * s * ca)], a, 4, col)


def _arrow(ctx, x0, y0, x1, y1, a, col):
    chalk_line(ctx, [(x0, y0), (x1, y1)], a, 6, col)
    ang = math.atan2(y1 - y0, x1 - x0)
    for d in (2.6, -2.6):
        chalk_line(ctx, [(x1, y1), (x1 + 30 * math.cos(ang + d), y1 + 30 * math.sin(ang + d))], a, 6, col)


def board_breathe(ctx, t, k):
    """Day: CO2 in, O2 out (photosynthesis). Night: O2 in, CO2 out (respiration)."""
    ctext(ctx, 'WHAT A LEAF DOES', 540, 420, 58, smooth(k * 6))
    chalk_line(ctx, [(540, 500), (540, 1450)], smooth(k * 6 - 0.3), 4)
    for side, label, col in ((-1, 'DAY', YEL), (1, 'NIGHT', BLU)):
        a = smooth(k * 6 - (0.5 if side < 0 else 2.6))
        cx = 540 + side * 260
        ctext(ctx, label, cx, 540, 54, a, col=col)
        if side < 0:   # sun
            ellipse(ctx, cx, 680, 50, 50)
            setc(ctx, YEL + (0.9 * a,))
            ctx.set_line_width(6)
            ctx.stroke()
            for j in range(8):
                u = j / 8 * 2 * math.pi + t * 0.5
                chalk_line(ctx, [(cx + 66 * math.cos(u), 680 + 66 * math.sin(u)), (cx + 92 * math.cos(u), 680 + 92 * math.sin(u))], a, 5, YEL)
        else:          # moon
            ctx.arc(cx, 680, 50, 0.6 * math.pi, 1.6 * math.pi)
            ctx.arc_negative(cx + 22, 670, 40, 1.45 * math.pi, 0.72 * math.pi)
            setc(ctx, BLU + (0.9 * a,))
            ctx.set_line_width(6)
            ctx.stroke()
        _chalk_leaf(ctx, cx, 980, 9, a, GRN)
        b = smooth(k * 6 - (1.2 if side < 0 else 3.3))
        inn, out = ('CO2', 'O2') if side < 0 else ('O2', 'CO2')
        _arrow(ctx, cx - 200, 1210, cx - 70, 1080, b, PNK)
        ctext(ctx, inn + ' in', cx - 120, 1290, 44, b, col=PNK)
        _arrow(ctx, cx + 70, 1080, cx + 200, 1210, b, GRN)
        ctext(ctx, out + ' out', cx + 110, 1290, 44, b, col=GRN)
        ctext(ctx, 'makes food' if side < 0 else 'breathes', cx, 1380, 44, b, col=col)
    c = smooth(k * 6 - 4.4)
    ctext(ctx, 'Every plant. Not dangerous.', 540, 1540, 50, c, col=YEL)


def board_flutter(ctx, t, k):
    """A peepal leaf on a flexible stalk trembling in a tiny breeze; then a bat and an owl in the branches."""
    ctext(ctx, 'WHY IT WHISPERS', 540, 420, 58, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    wob = 0.25 * math.sin(t * 9) + 0.1 * math.sin(t * 23)
    px, py = 300, 620                       # twig
    chalk_line(ctx, [(120, 600), (480, 640)], a, 8)
    sx, sy = px + 170 * math.sin(wob), py + 170 * math.cos(wob)   # long flexible stalk
    chalk_line(ctx, [(px, py), ((px + sx) / 2 + 20 * wob, (py + sy) / 2), (sx, sy)], a, 4, GRN)
    _chalk_leaf(ctx, sx, sy + 150, 10, a, GRN, ang=-wob)
    ctext(ctx, 'long tip', 520, 1090, 42, a, col=GRN)
    ctext(ctx, 'bendy stalk', 560, 760, 42, a, col=YEL)
    b = smooth(k * 6 - 1.6)
    for j in range(4):                      # tiny breeze lines
        x0 = 60 + ((t * 140 + j * 90) % 260)
        chalk_line(ctx, [(x0, 820 + j * 50), (x0 + 90, 815 + j * 50)], b * 0.8, 4, BLU)
    ctext(ctx, 'a tiny breeze...', 220, 1060, 40, b, col=BLU)
    shh = b * (0.5 + 0.5 * abs(math.sin(t * 7)))
    ctext(ctx, 'sss... shhh...', 800, 900, 50, shh, col=YEL)
    c = smooth(k * 6 - 3.2)
    chalk_line(ctx, [(100, 1300), (980, 1330)], c, 9)   # branch with residents
    # bat hanging
    bx, by = 330, 1400
    chalk_line(ctx, [(bx, 1310), (bx, 1340)], c, 4)
    ellipse(ctx, bx, by, 26, 56)
    setc(ctx, CHALK + (0.9 * c,))
    ctx.set_line_width(5)
    ctx.stroke()
    ctext(ctx, 'bats', bx, 1520, 44, c, col=PNK)
    # owl sitting
    ox, oy = 740, 1240
    ellipse(ctx, ox, oy, 54, 64)
    ctx.stroke()
    for sd in (-1, 1):
        ellipse(ctx, ox + sd * 20, oy - 22, 12, 12)
        setc(ctx, YEL + (0.9 * c,))
        ctx.fill()
    ctext(ctx, 'owls', ox, 1400, 44, c, col=PNK)
    d = smooth(k * 6 - 4.4)
    ctext(ctx, 'Spooky sounds, normal causes', 540, 1600, 46, d, col=GRN)


scisets.BOARDS.update(breathe=board_breathe, flutter=board_flutter)


# ------------------------------------------------------------------ fx helpers
def lallan_cap(x, y, scale):
    """Lallan's dark skullcap and night shades, drawn over his head (fx runs after actors)."""
    def f(ctx, tl, tg, d):
        P = PEOPLE['lallan']
        s = scale * CAST['lallan']['size']
        m = body_metrics(P, x, y, s, tg + (sum(map(ord, 'lallan')) % 10) * 0.7)
        hr, hy = m['hr'], m['head_y']
        ctx.save()
        ctx.arc(x, hy - hr * 0.1, hr * 1.02, math.pi * 1.05, math.pi * 1.95)
        ctx.close_path()
        fill_stroke(ctx, '#2b2b30', 4 * s, LINE)
        ctx.restore()
    return f


def phone_prop(tl, d):
    def p(ctx, hands, s, lw, t):
        hx, hy = hands[1]
        ctx.rectangle(hx - 26 * s, hy - 90 * s, 52 * s, 92 * s)
        fill_stroke(ctx, '#18181c', 3 * s, LINE)
        ctx.rectangle(hx - 20 * s, hy - 82 * s, 40 * s, 74 * s)
        setc(ctx, (0.55, 0.85, 0.7, 0.9))
        ctx.fill()
    return p


def torch_prop(tl, d, aim=(-0.9, -0.5)):
    def p(ctx, hands, s, lw, t):
        hx, hy = hands[1]
        dx, dy = aim
        n = math.hypot(dx, dy)
        dx, dy = dx / n, dy / n
        px, py = -dy, dx
        L, wdt = 900 * s, 260 * s
        poly(ctx, [(hx, hy), (hx + dx * L + px * wdt, hy + dy * L + py * wdt), (hx + dx * L - px * wdt, hy + dy * L - py * wdt)])
        ctx.set_source(lin_grad(hx, hy, hx + dx * L, hy + dy * L, [(0, (1, 0.97, 0.8, 0.5)), (1, (1, 0.95, 0.75, 0))]))
        ctx.fill()
        ctx.save()
        ctx.translate(hx, hy)
        ctx.rotate(math.atan2(dy, dx))
        ctx.rectangle(-50 * s, -14 * s, 70 * s, 28 * s)
        fill_stroke(ctx, '#d84a3a', 3 * s, LINE)
        ellipse(ctx, 22 * s, 0, 8 * s, 18 * s)
        setc(ctx, '#fff6c0')
        ctx.fill()
        ctx.restore()
    return p


def forward_card(t0):
    """Lallan's forwarded message pops up on screen."""
    def f(ctx, tl, tg, d):
        a = smooth((tl - t0) / 0.5) * (1 - smooth((tl - t0 - 4.2) / 0.5))
        if a < 0.01:
            return
        ctx.save()
        ctx.identity_matrix()
        x, y, w, h = 70, 820 + (1 - a) * 120, 440, 520
        rr = 40
        ctx.new_path()
        ctx.arc(x + rr, y + rr, rr, math.pi, 1.5 * math.pi)
        ctx.arc(x + w - rr, y + rr, rr, 1.5 * math.pi, 0)
        ctx.arc(x + w - rr, y + h - rr, rr, 0, 0.5 * math.pi)
        ctx.arc(x + rr, y + h - rr, rr, 0.5 * math.pi, math.pi)
        ctx.close_path()
        setc(ctx, (0.08, 0.08, 0.1, a))
        ctx.fill_preserve()
        setc(ctx, (0.3, 0.3, 0.35, a))
        ctx.set_line_width(6)
        ctx.stroke()
        ctx.rectangle(x + 24, y + 60, w - 48, h - 110)
        setc(ctx, (0.92, 0.96, 0.9, a))
        ctx.fill()
        ctx.rectangle(x + 44, y + 90, w - 88, 300)
        setc(ctx, (0.85, 0.97, 0.8, a))
        ctx.fill()
        for txt, yy, sz, col in (('↪ Forwarded many times', y + 125, 26, '#6a7a6a'), ('PEEPAL GIVES', y + 195, 40, '#1a3a1a'),
                                 ('OXYGEN 24 HOURS!!', y + 245, 40, '#1a3a1a'), ('Air too strong', y + 310, 30, '#3a4a3a'),
                                 ('at night!!!', y + 350, 30, '#3a4a3a'), ('Share with 10 people', y + 430, 26, '#a03030')):
            scisets._text(ctx, txt, x + w / 2, yy, sz, col, font='Inter', alpha=a, weight=1)
        ctx.restore()
    return f


def bat_fly(t0, x0, y0):
    """The bat bursts out of the leaves at t0 and flaps off over the camera."""
    def f(ctx, tl, tg, d):
        if tl < t0:
            return
        k = (tl - t0) / 1.6
        if k > 1.2:
            return
        x = lerp(x0, x0 - 700, k) + 60 * math.sin(k * 9)
        y = lerp(y0, y0 - 350, k) + 40 * math.sin(k * 13)
        fruit_bat(ctx, x, y, 1.6 + 2.2 * k, tg, flap=1.0)
    return f


def both(*fs):
    def f(ctx, tl, tg, d):
        for g in fs:
            g(ctx, tl, tg, d)
    return f


# ------------------------------------------------------------------ the episode
EP = Episode(
    id='wos21', title='The Peepal Tree at Midnight', subtitle='The Ways of Superstitions · Episode 21',
    nugget="Whooo's there? Only a tree, saying goodnight.",
    nugget_sub="Kaalu's Rule #21. Love the tree for true reasons.",
    source='', tod='night', rain=False, seed=21,
    quotes=[("Plants make oxygen only in light (photosynthesis); day and night they also respire, taking in oxygen and giving out carbon dioxide.", "Plant physiology, any school biology text"),
            ("Peepal (Ficus religiosa) leaves have long drip tips on long, flexible stalks, so they flutter in the faintest breeze.", "Botany of Ficus religiosa")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu', "[shock]Nahi! Peepal ke neeche, raat ko? [scared]Never! Chudail lives there!"),
    ('k1', 'kaalu', "[sarcastic]She also never returns cricket balls, apparently."),
    ('l1', 'lallan', "[sarcastic]Ghosts? Arre, backward thinking, Pappu-ji!"),
    ('l2', 'lallan', "[sure]Science says peepal gives oxygen at night. So its air is too strong to stand under!"),
    ('t1', 'tara', "[curious]Hmm. Two different reasons. [question]How do we know either one?"),
    ('k2', 'kaalu', "Myth B first, because it sounds like science. Plants make oxygen using sunlight."),
    ('k3', 'kaalu', "[sure]No sunlight, no photosynthesis. At night, the peepal does what all plants do."),
    ('k4', 'kaalu', "It breathes, like us. A little oxygen in, a little carbon dioxide out. [kind]Not dangerous. Just normal."),
    ('k5', 'kaalu', "Now Myth A. Peepal leaves have long tips, on very flexible stalks. [wonder]Even a breath of wind makes them flutter and whisper."),
    ('k6', 'kaalu', "Add bats and owls living in an old tree... [sarcastic]and you get the spookiest sound design in the whole gully."),
    ('d1', 'dadi', "[kind]The peepal is sacred, beta. We sit under it. We pray under it."),
    ('d2', 'dadi', "Big old trees were the heart of a village. [sad]At night, with no lights... they were also the darkest place around."),
    ('k7', 'kaalu', "Respect for a tree, and fear of the dark, turned into ghost stories."),
    ('k8', 'kaalu', "[sarcastic]Then someone added oxygen, to make the respect sound scientific. [kind]Love the tree. Just love it for true reasons."),
    ('t2', 'tara', "[joy]Found it! And one bat."),
    ('l3', 'lallan', "[scared]Aaah! Bhoot!"),
    ('t3', 'tara', "[kind]Hi, bat."),
    ('p2', 'pappu', "[scared]That... [question]that was the chudail?"),
    ('k9', 'kaalu', "Kaalu's Rule number twenty-one. Don't swap one myth for another."),
    ('k10', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0), tod='dusk')
NIGHT = (0.88, 0.92, 1.08)
SEPIA = (1.08, 0.9, 0.66)

# ---- title: the giant peepal at night, leaves shivering silver in the streetlight
EP.shot('title', dur=7.0, set='peepalnight', tint=NIGHT, cam=move((540, 700, 0.85), (540, 900, 1.0)), music='intro',
        sfx=[(0.3, 'crickets'), (2.5, 'rustle')],
        actors=[Actor('kaalu', 'sit', at=(900, 1800), scale=0.8, eye=0.6, smile=0.3, look=(-0.4, -0.6))])

# ---- cold open: the ball rolls under the tree; Pappu stops dead
BALL_X = lambda tl, d: lerp(1000, 560, smooth(tl / 1.4))
EP.shot('ball', lines=['p1', 'k1'], pre=1.6, post=0.6, set='peepalnight', tint=NIGHT, music='playful',
        cam=move((560, 1250, 0.95), (540, 1300, 1.02), shake=lambda tl, d: 0.5 if 1.6 < tl < 2.2 else 0),
        sfx=[(0.1, 'roll'), (1.6, 'rustle'), (1.7, 'boing')],
        props_front=[('ball', BALL_X, 1600, 1.1, {'spin': lambda tl, d: -smooth(tl / 1.4) * 9})],
        actors=[Actor('pappu', 'stand', at=(330, 1900), scale=1.0, arms='grip', expr='shock', sweat=1.0,
                      jump=lambda tl, d: 0.4 if 1.6 < tl < 2.0 else 0, shake=lambda tl, d: 0.4 if tl > 1.6 else 0,
                      look=(0.4, -0.5), turn=0.2),
                Actor('tara', 'stand', at=(780, 1960), scale=0.95, arms='hips', expr=lambda tl, d: 'neutral' if tl < d - 2.4 else 'smug',
                      look=(-0.5, -0.2), turn=-0.2),
                Actor('kaalu', 'sit', at=(930, 1800), scale=0.8, eye=0.7, smile=0.4, look=(-0.6, -0.2))])

# ---- the belief, times two: Lallan with his phone
EP.shot('lallan', lines=['l1', 'l2', 't1'], pre=0.4, post=0.8, set='peepalnight', tint=NIGHT, music='tension',
        cam=move((560, 1100, 0.98), (560, 1120, 1.03)), card="Myth A: ghosts · Myth B: 'night oxygen'",
        fx=forward_card(3.2),
        actors=[Actor('pappu', 'stand', at=(260, 1900), scale=1.0, arms='grip', expr='worried', sweat=0.6, look=(0.5, -0.3), turn=0.2),
                Actor('tara', 'stand', at=(520, 1960), scale=0.95, arms='book', book=True,
                      expr=lambda tl, d: 'neutral' if tl < d - 4.0 else 'curious', look=(0.6, -0.3), turn=0.2),
                Actor('lallan', 'walk', at=(1250, 1890), to=(820, 1890), move=(0.0, 1.4), scale=0.95, arms='give',
                      prop=phone_prop, expr='smug', look=(-0.7, 0.0))])

# ---- Kaalu's Lab
EP.shot('lab_breathe', lines=['k2', 'k3', 'k4'], pre=1.0, post=1.2, board='breathe', k=FILL, flash=0.35, music='playful',
        card='Day: makes O2 · Night: breathes like us', sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB,
        actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_flutter', lines=['k5', 'k6'], pre=0.4, post=1.2, board='flutter', k=FILL, sfx=[(0.5, 'chalk'), (3.0, 'rustle')],
        card='Leaves flutter in tiny breezes', **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi under the tree by day with a diya; sepia village; the black tree at night
EP.shot('dadi', lines=['d1'], pre=0.6, post=0.4, set='peepalday', music='calm', fade=True,
        cam=move((560, 1300, 1.0), (560, 1320, 1.08)), sfx=[(0.2, 'birds')],
        props_front=[('diya21', 560, 1480, 1.1)],
        actors=[Actor('dadi', 'stand', at=(340, 1880), scale=0.97, arms='pray', expr='kind', look=(0.5, -0.3), turn=0.2),
                Actor('tara', 'stand', at=(800, 1940), scale=0.95, arms='book', book=True, expr='happy', look=(-0.6, -0.2), turn=-0.2)])
EP.shot('village', lines=['d2'], pre=0.4, post=0.4, set='peepalday', tint=SEPIA, music='sad', fade=True,
        cam=move((560, 1200, 0.95), (560, 1250, 1.02)),
        props_front=[('villagers', 560, 1640, 1.1)])
EP.shot('darktree', lines=['k7'], pre=0.4, post=0.6, set='peepalnight', dark=1.0, breeze=2.2, tint=(0.75, 0.78, 0.95),
        cam=move((540, 900, 0.9), (540, 1000, 1.05)), sfx=[(0.3, 'rustle'), (2.0, 'rustle')],
        card='Sacred tree + no streetlights = stories')
EP.shot('truereasons', lines=['k8'], pre=0.3, post=0.6, set='peepalday', music='calm', fade=True,
        cam=move((560, 1250, 1.0), (560, 1200, 0.95)), sfx=[(0.3, 'birds')],
        props_front=[('diya21', 560, 1480, 1.1)],
        actors=[Actor('kaalu', 'sit', at=(820, 1820), scale=0.85, eye=0.7, smile=0.5, look=(-0.5, -0.4))])

# ---- punchline: Tara walks to the tree with a torch; a fruit bat flaps out; Lallan and Pappu scream and hug
BAT_T = 3.2
EP.shot('torch', lines=['t2', 'l3', 't3', 'p2'], pre=3.4, gap=0.3, post=1.0, set='peepalnight', tint=NIGHT, music='finale',
        cam=move((560, 1320, 1.0), (560, 1260, 1.04), shake=lambda tl, d: 0.7 if BAT_T < tl < BAT_T + 0.8 else 0),
        sfx=[(0.3, 'footsteps'), (BAT_T - 0.4, 'rustle'), (BAT_T, 'flap'), (BAT_T + 0.2, 'boing')],
        props_front=[('ball', 600, 1600, 1.1, {'show': lambda tl, d: 1 if tl < 2.6 else 0})],
        fx=bat_fly(BAT_T, 640, 1050),
        actors=[Actor('tara', 'walk', at=(980, 1960), to=(780, 1950), move=(0.2, 2.4), scale=0.95,
                      arms=lambda tl, d: 'point_up' if tl < 2.6 else 'cheer', expr=lambda tl, d: 'curious' if tl < BAT_T else 'joy',
                      prop=lambda tl, d: torch_prop(tl, d) if tl < 2.6 else None, look=(-0.3, -0.6)),
                Actor('lallan', 'stand', at=(150, 1890), scale=0.95, arms=lambda tl, d: 'down' if tl < BAT_T else 'up',
                      expr=lambda tl, d: 'worried' if tl < BAT_T else 'shock', look=(0.6, -0.4), turn=0.3,
                      jump=lambda tl, d: 0.5 if BAT_T < tl < BAT_T + 0.4 else 0, shake=lambda tl, d: 0.5 if tl > BAT_T else 0),
                Actor('pappu', 'stand', at=(420, 1910), scale=1.0, arms=lambda tl, d: 'grip' if tl < BAT_T else 'cover_eyes',
                      expr=lambda tl, d: 'worried' if tl < BAT_T else 'shock', sweat=1.0, look=(0.5, -0.4), turn=0.2,
                      jump=lambda tl, d: 0.5 if BAT_T < tl < BAT_T + 0.4 else 0, shake=lambda tl, d: 0.5 if tl > BAT_T else 0)])

# ---- Kaalu's Rule
EP.shot('end', lines=['k9', 'k10'], pre=0.8, post=3.0, set='peepalnight', tint=(0.86, 0.9, 1.02), music='wise',
        cam=move((540, 1150, 1.0), (540, 1100, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(820, 1800), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
