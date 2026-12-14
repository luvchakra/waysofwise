"""The Ways of Superstitions, Season 3, Episode 23: The Frog Wedding (a frog wedding brings the rain).

Self-contained: the hot/rainy/flooded gully set, frogs, mandap, bucket, dhol, the farm flashback, four Lab boards,
new SFX (thunder, dhol band, croak), Pappu's wedding turban and the new Hindi words are all registered from this
file, so the shared wos/ framework stays untouched.
"""
import math
import random
import numpy as np
from wos.engine import *
from wos import scisets, hindi, score, people, sets as wsets
from wos.scisets import ctext, chalk_line, _rng, CHALK, _text
from wos.sets import PROPS
from wos.people import PEOPLE, PAPPU_WED, PAPPU, body_metrics

# ---------------------------------------------------------------- new Hindi words
hindi.WORDS.update({'beti': 'बेटी', 'ki': 'की', 'barso': 'बरसो', 'megha': 'मेघा', 'baarish': 'बारिश',
                    'talaak': 'तलाक़'})

# ---------------------------------------------------------------- Pappu in a wedding turban; a farmer for the flashback
PEOPLE['pappu_tb'] = dict(PAPPU_WED, turban=('#e8541e', '#f6c445'))
CAST['pappu_tb'] = dict(CAST['pappu'])
PEOPLE['farmer'] = dict(PAPPU, top='#efe9da', top_shade='#cfc6b0', top_print='#efe9da', check=False, pen=False,
                        bottom='#efe9da', bottom_shade='#cfc6b0', turban=('#f2f0e8', '#d9d2c0'))
CAST['farmer'] = dict(CAST['pappu'])

_head_orig = people.head


def _head(ctx, P, hx, hy, hr, s, t, *a, **k):
    _head_orig(ctx, P, hx, hy, hr, s, t, *a, **k)
    tb = P.get('turban')
    if not tb:
        return
    turn = a[7] if len(a) > 7 else k.get('turn', 0.0)
    tilt = a[8] if len(a) > 8 else k.get('tilt', 0.0)
    lw = 4.2 * s
    ctx.save()
    ctx.translate(hx, hy); ctx.rotate(tilt); ctx.translate(turn * hr * 0.08, 0)
    # pagdi: a wrapped dome sitting on the top of the head, with a fan crest
    ctx.move_to(-hr * 1.02, -hr * 0.38)
    ctx.curve_to(-hr * 1.1, -hr * 1.25, hr * 1.1, -hr * 1.25, hr * 1.02, -hr * 0.38)
    ctx.curve_to(hr * 0.5, -hr * 0.5, -hr * 0.5, -hr * 0.5, -hr * 1.02, -hr * 0.38)
    ctx.close_path()
    ctx.set_source(lin_grad(0, -hr * 1.2, 0, -hr * 0.4, [(0, tb[0]), (1, mix(tb[0], '#000000', 0.18))]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(lw); ctx.stroke()
    for j in range(3):   # wraps
        y0 = -hr * (0.55 + j * 0.2)
        ctx.move_to(-hr * (0.98 - j * 0.08), y0 + hr * 0.05)
        ctx.curve_to(-hr * 0.3, y0 - hr * 0.22, hr * 0.4, y0 - hr * 0.05, hr * (0.96 - j * 0.1), y0 - hr * 0.18)
        setc(ctx, tb[1]); ctx.set_line_width(lw * 1.4); ctx.stroke()
    if P is PEOPLE.get('pappu_tb') or tb[0] == '#e8541e':   # groom-style jewel and crest
        ellipse(ctx, 0, -hr * 0.78, hr * 0.12, hr * 0.14); fill_stroke(ctx, '#d4243a', lw * 0.7, LINE)
        ctx.move_to(0, -hr * 0.9); ctx.curve_to(hr * 0.1, -hr * 1.3, hr * 0.45, -hr * 1.45, hr * 0.3, -hr * 1.1)
        setc(ctx, '#f6c445'); ctx.set_line_width(lw * 1.6); ctx.stroke()
    ctx.restore()


people.head = _head

# ---------------------------------------------------------------- new SFX: thunder, dhol band, frog croaks
_sfx_orig = score.Mix.sfx_at


def _sfx(self, t, name):
    r = self.rng
    SR = score.SR
    if name == 'thunder':     # crack then a long low rumble, about 3 s
        m = int(3.2 * SR); tm = np.arange(m) / SR
        crack = score.lp(r.standard_normal(m), 4000) * np.exp(-tm * 9)
        rumble = score.lp(score.lp(r.standard_normal(m), 160), 220) * 6 * (1 - np.exp(-tm * 6)) * np.exp(-tm * 1.1) \
            * (0.7 + 0.3 * np.sin(2 * np.pi * 3.1 * tm))
        self.add(self.sfx, t, crack * 0.6 + rumble, 0.30)
    elif name == 'band':      # wedding band: dhol beats and a bright brassy tune, about 4.5 s
        pat = [1, 0, 1, 1, 0, 1, 0, 1] * 4
        for k, hit in enumerate(pat):
            m = int(0.22 * SR); tm = np.arange(m) / SR
            if hit:
                d = np.sin(2 * np.pi * (85 + 60 * np.exp(-tm * 30)) * tm) * np.exp(-tm * 14)
            else:
                d = score.lp(r.standard_normal(m), 3000) * np.exp(-tm * 40) * 0.5
            self.add(self.sfx, t + k * 0.14, d, 0.20)
        notes = [784, 880, 988, 880, 784, 659, 784, 880, 784, 659, 587, 659]
        for k, f in enumerate(notes):
            m = int(0.3 * SR); tm = np.arange(m) / SR
            ph = 2 * np.pi * np.cumsum(f * (1 + 0.006 * np.sin(2 * np.pi * 6 * tm))) / SR
            s = (np.sign(np.sin(ph)) * 0.5 + np.sin(2 * ph) * 0.3) * score.adsr(m, 0.02, 0.1, 0.8, 0.06)
            self.add(self.sfx, t + 0.1 + k * 0.35, score.lp(s, 2600), 0.035)
    elif name == 'croak':     # two frogs: ribbit-ribbit
        for c, f0 in ((0.0, 320), (0.32, 280), (0.9, 360), (1.2, 300)):
            m = int(0.22 * SR); tm = np.arange(m) / SR
            puls = (np.sin(2 * np.pi * 34 * tm) > 0).astype(float)
            ph = 2 * np.pi * np.cumsum(f0 * (1 - 0.2 * tm / 0.22)) / SR
            s = score.lp((2 * ((ph / 6.283) % 1) - 1) * puls, 1500) * np.sin(np.pi * tm / 0.22)
            self.add(self.sfx, t + c, s, 0.10)
    elif name == 'splosh':    # feet in ankle-deep water
        for k in range(4):
            m = int(0.25 * SR); tm = np.arange(m) / SR
            self.add(self.sfx, t + k * 0.4, score.lp(r.standard_normal(m), 1800) * np.exp(-tm * 14), 0.12)
    else:
        _sfx_orig(self, t, name)


score.Mix.sfx_at = _sfx

# ---------------------------------------------------------------- episode
EP = Episode(
    id='wos23', title='The Frog Wedding', subtitle='The Ways of Superstitions · Episode 23',
    nugget="If it would have happened anyway, you didn't cause it.",
    nugget_sub="Kaalu's Rule #23. Check what was coming before you take the credit.",
    source='', tod='morning', rain=False, seed=23,
    quotes=[("The monsoon is driven by the contrast between the hot Indian landmass and the cooler ocean, which draws "
             "in moist south-west winds.", "India Meteorological Department: the southwest monsoon"),
            ("Many Indian frogs breed in fresh pools after the first monsoon rains, when the males call loudly to "
             "attract mates.", "Indian bullfrog (Hoplobatrachus tigerinus), IUCN Red List account")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu_tb', "[joy]Meri beti ki shaadi! [excited]Barso re megha, barso!"),
    ('k1', 'kaalu', "[sarcastic]I've been to many weddings. This is the first one with the guests on the menu."),
    ('k2', 'kaalu', "[sure]I'm not eating anyone. [sarcastic]Today."),
    ('p2', 'pappu_tb', "[excited]Arre wah! Baarish! [joy]See! The frog wedding worked!"),
    ('t1', 'tara', "[curious]Wait. [question]When did they say the rain would come? [curious]How do we know?"),
    ('k4', 'kaalu', "The monsoon is a giant physics machine."),
    ('k5', 'kaalu', "The land heats up. The sea stays cooler. [surprised]And moist winds rush in from the ocean."),
    ('k6', 'kaalu', "Weather scientists track it with satellites, and announce it days in advance."),
    ('k7', 'kaalu', "[curious]Look at the date on this. [sure]The rain was forecast before the band even arrived."),
    ('k8', 'kaalu', "[sure]The frogs didn't bring the rain. The rain brings the frogs."),
    ('k9', 'kaalu', "Wet ground and puddles start their breeding season. [joy]That's when they croak."),
    ('d1', 'dadi', "[kind]Farmers noticed... when the frogs start singing, the rains are near. [sure]Frogs feel the damp air before we do."),
    ('k10', 'kaalu', "That part is real. A loud frog chorus often means humid, rainy weather."),
    ('k11', 'kaalu', "[sarcastic]But people flipped it around. If frogs mean rain... then a frog party must MAKE rain."),
    ('k12', 'kaalu', "Signal became cause. [kind]And when you're desperate, any hope helps."),
    ('p3', 'pappu_tb', "[sure]Enough rain! [shock]Divorce! To stop the flood!"),
    ('t2', 'tara', "[sarcastic]App says it stops in two days anyway, Chacha."),
    ('k14', 'kaalu', "Kaalu's Rule number twenty-three. If it would have happened anyway, you didn't cause it."),
    ('k15', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

GOLD = (0.98, 0.86, 0.45)
GREEN = (0.6, 0.95, 0.6)
BLUE = (0.6, 0.85, 0.95)
RED = (1, 0.6, 0.5)
ORANGE = (1.0, 0.7, 0.4)
FROG = '#5fae3e'
FROG_D = '#3d7f2a'


def sa(k, a, b=None):
    return smooth(k * 6 - a) if b is None else smooth(k * b - a)


# ---------------------------------------------------------------- the frogs (Mr. and Mrs. Tarr)
def frog(ctx, x, y, s=1.0, t=0.0, bride=False, croak=0.0, hop=0.0, garland=True, nervous=1.0, look=0.0, face=1):
    """A small round frog sitting, centred at its belly-bottom (x, y). hop lifts it in an arc."""
    ctx.save()
    jit = nervous * 1.5 * math.sin(t * 31 + x)
    ctx.translate(x + jit * s, y - hop * 90 * s)
    ctx.scale(s * face, s)
    lw = 4.0
    # back legs
    for sd in (-1, 1):
        ellipse(ctx, sd * 46, -18, 34, 22); fill_stroke(ctx, FROG_D, lw, LINE)
        ellipse(ctx, sd * 62, -2, 24, 9); fill_stroke(ctx, FROG_D, lw, LINE)
    # body
    ellipse(ctx, 0, -42, 62, 46)
    ctx.set_source(lin_grad(0, -88, 0, 0, [(0, '#7cc853'), (1, FROG_D)])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(lw); ctx.stroke()
    ellipse(ctx, 0, -26, 38, 22); setc(ctx, '#e8f0b8'); ctx.fill()
    # throat sac
    if croak > 0.02:
        ellipse(ctx, 0, -40 + 6 * croak, 26 * (0.5 + croak), 20 * (0.5 + croak))
        fill_stroke(ctx, '#f4f0c0', lw * 0.8, LINE)
    # front legs
    for sd in (-1, 1):
        chalk_line(ctx, [(sd * 26, -30), (sd * 30, -4)], 1, 9, (0.24, 0.5, 0.16), 1)
        ellipse(ctx, sd * 32, -3, 12, 5); fill_stroke(ctx, FROG, 2.5, LINE)
    # eyes on top
    for sd in (-1, 1):
        ellipse(ctx, sd * 26, -86, 20, 19); fill_stroke(ctx, '#7cc853', lw, LINE)
        ellipse(ctx, sd * 26, -88, 13, 13); fill_stroke(ctx, '#ffffff', 2.5, LINE)
        ellipse(ctx, sd * 26 + 3 + look * 4, -87, 6.5, 8); setc(ctx, '#1a1a1a'); ctx.fill()
        ellipse(ctx, sd * 26 + 5 + look * 4, -91, 2.2, 2.2); setc(ctx, '#ffffff'); ctx.fill()
        if nervous > 0.5:   # worried brows
            ctx.move_to(sd * 36, -110); ctx.line_to(sd * 16, -104 + 0 * sd)
            setc(ctx, LINE); ctx.set_line_width(3); ctx.stroke()
    # mouth
    ctx.move_to(-30, -58); ctx.curve_to(-10, -50 + 4 * nervous, 10, -50 + 4 * nervous, 30, -58)
    setc(ctx, LINE); ctx.set_line_width(3); ctx.stroke()
    if bride:   # red chunri over the head and a bindi
        ctx.move_to(-56, -70); ctx.curve_to(-50, -130, 50, -130, 56, -70)
        ctx.curve_to(40, -95, -40, -95, -56, -70); ctx.close_path()
        fill_stroke(ctx, '#d6264a', 3, LINE)
        for j in range(5):
            ellipse(ctx, -40 + j * 20, -101 + abs(j - 2) * 4, 3, 3); setc(ctx, '#f6c445'); ctx.fill()
        ellipse(ctx, 0, -78, 4, 4); setc(ctx, '#d6264a'); ctx.fill()
    elif bride is False:       # a tiny saffron pagdi
        ellipse(ctx, 0, -108, 30, 13); fill_stroke(ctx, '#e8541e', 3, LINE)
        ctx.move_to(8, -118); ctx.curve_to(14, -136, 26, -138, 22, -122); setc(ctx, '#f6c445'); ctx.set_line_width(4); ctx.stroke()
    if garland:
        for j in range(9):
            a = math.pi * (0.15 + 0.7 * j / 8)
            ellipse(ctx, math.cos(a) * 44, -50 + math.sin(a) * 30, 8, 8)
            fill_stroke(ctx, '#f39a1e' if j % 2 else '#f6d23a', 1.8, LINE)
    ctx.restore()


def frog_pair(ctx, x, y, s=1.0, t=0.0, croak=0.0, hop=0.0, nervous=1.0, garland=True, plate=True):
    if plate:   # steel plate (thali)
        ellipse(ctx, x, y + 6 * s, 170 * s, 34 * s)
        ctx.set_source(lin_grad(x - 170 * s, 0, x + 170 * s, 0, [(0, '#9aa3ad'), (0.4, '#e8edf2'), (1, '#8a939d')]))
        ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4 * s); ctx.stroke()
        ellipse(ctx, x, y + 6 * s, 130 * s, 22 * s); setc(ctx, (1, 1, 1, 0.35)); ctx.set_line_width(3 * s); ctx.stroke()
    frog(ctx, x - 60 * s, y, 0.9 * s, t, bride=False, croak=croak, hop=hop, garland=garland, nervous=nervous, look=0.6)
    frog(ctx, x + 60 * s, y, 0.85 * s, t + 0.7, bride=True, croak=croak * 0.6, hop=hop, garland=garland,
         nervous=nervous, look=-0.6)


# ---------------------------------------------------------------- props: mandap, bucket, dhol, banner
def mandap(ctx, x, y, sc=1.0, t=0.0):
    """A tiny wedding canopy on four bamboo poles with marigolds, a little table and the frog plate."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    W2, Hh = 230, 470
    for px in (-W2, W2):   # poles wrapped in marigolds
        ctx.rectangle(px - 9, -Hh, 18, Hh); fill_stroke(ctx, '#c79b52', 4, LINE)
        for j in range(12):
            ellipse(ctx, px, -Hh + 20 + j * 38, 14, 14); fill_stroke(ctx, '#f39a1e' if j % 2 else '#f6d23a', 2, LINE)
    # canopy cloth with scallops
    ctx.move_to(-W2 - 40, -Hh); ctx.line_to(0, -Hh - 140); ctx.line_to(W2 + 40, -Hh); ctx.close_path()
    ctx.set_source(lin_grad(0, -Hh - 140, 0, -Hh, [(0, '#f6c445'), (1, '#e0463a')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    for j in range(8):
        cx = -W2 - 40 + (j + 0.5) * (2 * W2 + 80) / 8
        ctx.arc(cx, -Hh, (2 * W2 + 80) / 16, 0, math.pi); fill_stroke(ctx, '#d6264a', 4, LINE)
    # hanging garland strings (swaying)
    for j in range(7):
        gx = -W2 + 30 + j * (2 * W2 - 60) / 6
        sw = math.sin(t * 1.5 + j) * 4
        for i in range(5):
            ellipse(ctx, gx + sw * i / 4, -Hh + 70 + i * 24, 9, 9)
            fill_stroke(ctx, '#f39a1e' if (i + j) % 2 else '#f6d23a', 1.5, LINE)
    _text(ctx, 'Shubh Vivah', 0, -Hh - 40, 40, '#7a1020')
    # little table with the plate
    ctx.rectangle(-150, -150, 300, 24); fill_stroke(ctx, '#a5774a', 4, LINE)
    for px in (-130, 130):
        ctx.rectangle(px - 8, -126, 16, 126); fill_stroke(ctx, '#7a5634', 3, LINE)
    ctx.restore()


def bucket(ctx, x, y, sc=1.0, t=0.0, frogs=1.0, croak=0.0):
    """A steel balti with water and two frogs peeking over the rim."""
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    if frogs > 0.5:
        frog(ctx, -32, -120, 0.62, t, bride=False, croak=croak, garland=True, nervous=0.3, look=0.5)
        frog(ctx, 36, -118, 0.6, t + 0.8, bride=True, croak=croak * 0.6, garland=True, nervous=0.3, look=-0.5)
    ctx.move_to(-95, -150); ctx.line_to(95, -150); ctx.line_to(72, 0); ctx.line_to(-72, 0); ctx.close_path()
    ctx.set_source(lin_grad(-95, 0, 95, 0, [(0, '#8d97a1'), (0.35, '#e9eef3'), (0.6, '#b8c1ca'), (1, '#7f8892')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    ellipse(ctx, 0, -150, 95, 18); fill_stroke(ctx, '#5f8fb8', 4, LINE)
    for yy in (-110, -40):
        ctx.move_to(-90 + (yy + 150) * 0.15, yy); ctx.line_to(90 - (yy + 150) * 0.15, yy)
        setc(ctx, (0.3, 0.33, 0.36, 0.6)); ctx.set_line_width(3); ctx.stroke()
    ctx.arc(0, -150, 100, math.pi * 1.05, math.pi * 1.95); setc(ctx, '#5a636c'); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def dhol(ctx, x, y, sc=1.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    bump = 1 + 0.04 * max(0, math.sin(t * 14))
    ctx.scale(bump, 1)
    ctx.rectangle(-90, -150, 180, 120)
    ctx.set_source(lin_grad(0, -150, 0, -30, [(0, '#e0463a'), (1, '#9a2018')])); ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    for j in range(7):
        ctx.move_to(-90 + j * 30, -150); ctx.line_to(-75 + j * 30, -30)
        setc(ctx, '#f6c445'); ctx.set_line_width(3); ctx.stroke()
    for sd in (-1, 1):
        ellipse(ctx, sd * 90, -90, 22, 62); fill_stroke(ctx, '#f3e2b8', 4, LINE)
    ctx.rectangle(-70, -30, 12, 30); setc(ctx, '#6b4a2a'); ctx.fill()
    ctx.rectangle(58, -30, 12, 30); ctx.fill()
    ctx.restore()


def speaker(ctx, x, y, sc=1.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc)
    ctx.rectangle(-70, -230, 140, 230); fill_stroke(ctx, '#2c2c34', 5, LINE)
    p = 1 + 0.06 * max(0, math.sin(t * 14))
    for cy, r in ((-160, 42), (-65, 52)):
        ellipse(ctx, 0, cy, r * p, r * p); fill_stroke(ctx, '#4a4a56', 4, '#111')
        ellipse(ctx, 0, cy, r * 0.35, r * 0.35); setc(ctx, '#777'); ctx.fill()
    _text(ctx, 'DJ', 0, -205, 26, '#f6c445')
    ctx.restore()


PROPS['mandap'] = mandap
PROPS['bucket'] = lambda ctx, x, y, sc, t=0.0, frogs=1.0, croak=0.0: bucket(ctx, x, y, sc, t, frogs, croak)
PROPS['dhol'] = dhol
PROPS['speaker'] = speaker


# ---------------------------------------------------------------- the gully: heat, rain, flood
wsets.TOD['heat'] = dict(sky=('#f5b35a', '#ffd08a', '#fff0c0', '#fffbe8'), sun=(1, 0.9, 0.55), glow=0.0, lamp=0.0,
                         tint=(1.08, 0.98, 0.86), rays=1.0)
wsets.TOD['storm'] = dict(sky=('#3d4656', '#5c6878', '#7f8b98', '#a3adb6'), sun=(0.7, 0.75, 0.85), glow=0.6, lamp=0.6,
                          tint=(0.86, 0.92, 1.02), rays=0.0)


def _storm_clouds(ctx, t, dark=1.0):
    rnd = random.Random(7)
    for k in range(14):
        cx = (rnd.uniform(-100, 1180) + t * rnd.uniform(6, 14)) % 1400 - 160
        cy = rnd.uniform(-60, 560)
        for j in range(6):
            setc(ctx, mix('#4a5262', '#7c8796', rnd.random()), 0.75 * dark)
            ellipse(ctx, cx + j * 50 - 120, cy + rnd.uniform(-20, 20), rnd.uniform(80, 140), rnd.uniform(30, 55))
            ctx.fill()


def gully(ctx, t, weather='heat', flash_at=(), **kw):
    """The alley with weather: heat (cracked, shimmering), rain (storm sky), flood (rain plus standing water)."""
    tod = 'heat' if weather == 'heat' else 'storm'
    wsets.sky(ctx, t, tod)
    if weather == 'heat':   # a white-hot sun
        ctx.set_source(rad_grad(540, 300, 30, 420, [(0, (1, 1, 0.92, 1)), (0.18, (1, 0.97, 0.75, 0.9)),
                                                    (0.5, (1, 0.8, 0.4, 0.35)), (1, (1, 0.7, 0.3, 0))]))
        ctx.paint()
    else:
        _storm_clouds(ctx, t)
    wsets.far_city(ctx)
    wsets.ground(ctx, t, 0.0 if weather == 'heat' else 1.0)
    wsets.walls(ctx, t, 0.0 if weather == 'heat' else 0.5)
    wsets.wires(ctx, t)
    wsets.street_lamp(ctx, t, 0.0)
    crate(ctx, 250, 1280, 70, 60)
    crate(ctx, 262, 1222, 54, 50, '#b98a5a')
    dustbin(ctx, 150, 1360, 0.75)
    tea_stall(ctx, 880, 1330, 0.78, t)
    if weather == 'heat':   # cracked dry earth over the cobbles
        rnd = random.Random(12)
        for _ in range(34):
            x, y = rnd.uniform(60, 1020), 1050 + rnd.random() ** 1.3 * 850
            f = (y - 1000) / 900
            pts = [(x, y)]
            for _ in range(4):
                x += rnd.uniform(-40, 40) * (0.5 + f); y += rnd.uniform(-12, 12) * (0.5 + f)
                pts.append((x, y))
            ctx.move_to(*pts[0])
            for p in pts[1:]:
                ctx.line_to(*p)
            setc(ctx, (0.3, 0.2, 0.15, 0.55)); ctx.set_line_width(2 + 3 * f); ctx.stroke()
    else:
        wsets.drips(ctx, t)


def gully_front(ctx, t, weather='heat', **kw):
    pass


def rain_fx(strength=1.0, t0=0.0, flash_at=()):
    """Falling rain streaks over everything, plus lightning flashes at flash_at (local seconds)."""
    def fx(ctx, tl, tg, d):
        k = V(strength, tl, d) * smooth((tl - t0) / 0.6)
        if k > 0:
            rnd = random.Random(5)
            for i in range(170):
                x0, y0 = rnd.uniform(-200, 1300), rnd.uniform(0, 2400)
                sp = rnd.uniform(1500, 2100)
                y = (y0 + tg * sp) % 2500 - 300
                x = x0 - (y + 300) * 0.18
                ctx.move_to(x, y); ctx.line_to(x - 9, y + 50)
                setc(ctx, (0.85, 0.9, 1.0, 0.35 * k)); ctx.set_line_width(2.4); ctx.stroke()
        for fa in flash_at:
            dt = tl - fa
            if 0 <= dt < 0.5:
                a = (1 - dt / 0.5) * (0.85 if dt < 0.08 or 0.16 < dt < 0.22 else 0.4)
                ctx.save(); ctx.identity_matrix()
                ctx.rectangle(0, 0, W, H); setc(ctx, (1, 1, 1, a * 0.6)); ctx.fill()
                ctx.restore()
    return fx


def heat_fx(ctx, tl, tg, d):
    """Heat shimmer waves rising off the ground."""
    for j in range(6):
        y = 1500 - ((tg * 60 + j * 90) % 520)
        a = math.sin(((tg * 60 + j * 90) % 520) / 520 * math.pi) * 0.18
        ctx.move_to(-100, y)
        for x in range(-100, 1200, 40):
            ctx.line_to(x, y + math.sin(x * 0.03 + tg * 4 + j) * 8)
        setc(ctx, (1, 1, 0.9, a)); ctx.set_line_width(5); ctx.stroke()


def flood_fx(level=1.0):
    """Ankle-deep brown-grey water over the gully floor, with ripples."""
    def fx(ctx, tl, tg, d):
        lv = V(level, tl, d)
        if lv <= 0:
            return
        ctx.move_to(-300, 1620); ctx.line_to(1380, 1620); ctx.line_to(1380, 2600); ctx.line_to(-300, 2600); ctx.close_path()
        ctx.set_source(lin_grad(0, 1620, 0, 2100, [(0, (0.45, 0.55, 0.62, 0.55 * lv)), (1, (0.35, 0.42, 0.48, 0.7 * lv))]))
        ctx.fill()
        rnd = random.Random(9)
        for i in range(14):
            x, y = rnd.uniform(0, 1080), rnd.uniform(1650, 2050)
            ph = (tg * 0.8 + rnd.random()) % 1
            ellipse(ctx, x, y, 20 + 70 * ph, (20 + 70 * ph) * 0.22)
            setc(ctx, (0.9, 0.95, 1, 0.45 * (1 - ph) * lv)); ctx.set_line_width(3); ctx.stroke()
    return fx


scisets.SETS['gully'] = (gully, gully_front)


# ---------------------------------------------------------------- the farm flashback (sepia via shot tint)
def farm(ctx, t, rain=0.0, **kw):
    ctx.rectangle(-400, -600, W + 800, 1700)
    ctx.set_source(lin_grad(0, -200, 0, 1100, [(0, '#9cc4e0'), (0.7, '#e8eef0'), (1, '#f6f0e0')]))
    ctx.fill()
    ctx.set_source(rad_grad(800, 300, 20, 300, [(0, (1, 1, 0.9, 0.9)), (1, (1, 0.95, 0.7, 0))])); ctx.paint()
    if rain > 0:
        rk = smooth(rain)
        rnd = random.Random(4)
        for k in range(10):
            cx, cy = rnd.uniform(-100, 1180), rnd.uniform(0, 500)
            for j in range(6):
                setc(ctx, mix('#59606c', '#8a929c', rnd.random()), 0.85 * rk)
                ellipse(ctx, cx + j * 55 - 140, cy + rnd.uniform(-20, 20), rnd.uniform(90, 140), rnd.uniform(35, 55)); ctx.fill()
    # distant hills and field
    poly(ctx, [(-300, 1100), (100, 950), (400, 1040), (700, 930), (1100, 1050), (1400, 1100), (1400, 1200), (-300, 1200)])
    setc(ctx, '#9aa86a'); ctx.fill()
    ctx.rectangle(-400, 1100, W + 800, 1400)
    ctx.set_source(lin_grad(0, 1100, 0, 2000, [(0, '#c9a46a'), (1, '#8a6a40')])); ctx.fill()
    rnd = random.Random(31)
    for i in range(16):   # dry furrows
        y = 1140 + i ** 1.5 * 14
        ctx.move_to(-300, y); ctx.curve_to(300, y - 10, 700, y + 10, 1400, y)
        setc(ctx, (0.42, 0.3, 0.18, 0.5)); ctx.set_line_width(2 + i * 0.4); ctx.stroke()
    # a small pond edge with reeds, bottom left
    ellipse(ctx, 220, 1720, 260, 70); setc(ctx, '#6a8aa0'); ctx.fill()
    for j in range(9):
        x = 40 + j * 40
        ctx.move_to(x, 1700); ctx.curve_to(x + 5, 1620, x - 5, 1580, x + 8, 1540 + (j % 3) * 20)
        setc(ctx, '#4f7a3a'); ctx.set_line_width(5); ctx.stroke()


scisets.SETS['farm'] = (farm, None)


# ---------------------------------------------------------------- chalk boards for this episode
def _arrow(ctx, pts, a, col=CHALK, w=7, head=26):
    chalk_line(ctx, pts, a, w, col)
    if a > 0.95:
        (x0, y0), (x1, y1) = pts[-2], pts[-1]
        ang = math.atan2(y1 - y0, x1 - x0)
        for da in (2.6, -2.6):
            chalk_line(ctx, [(x1, y1), (x1 + math.cos(ang + da) * head, y1 + math.sin(ang + da) * head)], 1, w, col)


def _chalk_frog(ctx, x, y, s, a, col=GREEN, notes=0.0, t=0.0):
    chalk_line(ctx, [(x + math.cos(u) * 60 * s, y + math.sin(u) * 40 * s) for u in np.linspace(math.pi, 2 * math.pi + math.pi, 30)], a, 6, col)
    for sd in (-1, 1):
        ctx.arc(x + sd * 28 * s, y - 42 * s, 16 * s, 0, 2 * math.pi)
        setc(ctx, col + (0.9 * a,)); ctx.set_line_width(5); ctx.stroke()
        ctx.arc(x + sd * 28 * s, y - 42 * s, 5 * s, 0, 2 * math.pi); ctx.fill()
        chalk_line(ctx, [(x + sd * 40 * s, y + 20 * s), (x + sd * 80 * s, y + 40 * s), (x + sd * 50 * s, y + 42 * s)], a, 5, col)
    chalk_line(ctx, [(x - 25 * s, y - 8 * s), (x, y), (x + 25 * s, y - 8 * s)], a, 4, col)
    if notes > 0:
        for j in range(3):
            ph = (t * 0.6 + j / 3) % 1
            _text(ctx, '♪' if j % 2 else '♫', x + 80 * s + j * 40 * s, y - 60 * s - ph * 120 * s, 54 * s, '#f7d774',
                  font='DejaVu Sans', alpha=notes * math.sin(ph * math.pi))


def _cloud(ctx, x, y, s, a, col=CHALK):
    for dx, dy, r in ((-60, 10, 45), (-15, -20, 60), (45, -5, 50), (85, 15, 38)):
        ctx.arc(x + dx * s, y + dy * s, r * s, math.pi * 0.95, math.pi * 2.05)
        setc(ctx, col + (0.9 * a,)); ctx.set_line_width(6); ctx.stroke()
    chalk_line(ctx, [(x - 105 * s, y + 25 * s), (x + 120 * s, y + 25 * s)], a, 6, col)


INDIA = [(520, 520), (600, 560), (630, 640), (700, 700), (790, 720), (870, 740), (920, 780), (880, 830), (800, 810),
         (760, 830), (740, 900), (690, 990), (630, 1090), (590, 1180), (545, 1290), (515, 1270), (480, 1170),
         (450, 1070), (420, 960), (360, 930), (320, 880), (370, 850), (410, 800), (430, 730), (470, 650), (480, 580), (520, 520)]


def board_monsoon(ctx, t, k):
    """Hot land, cooler sea, moist south-west winds."""
    ctext(ctx, 'THE MONSOON MACHINE', 540, 420, 62, sa(k, 0))
    a = sa(k, 0.4)
    chalk_line(ctx, INDIA[:max(2, int(len(INDIA) * min(1, k * 4)))], a, 7)
    b = sa(k, 1.2)
    if b > 0:   # the land glows hot
        ctx.set_source(rad_grad(560, 820, 10, 260, [(0, ORANGE + (0.35 * b,)), (1, ORANGE + (0,))])); ctx.paint()
    ctext(ctx, 'HOT LAND', 560, 820, 52, b, col=ORANGE)
    ctext(ctx, '45°C', 560, 880, 46, b, col=ORANGE)
    c = sa(k, 2.0)
    ctext(ctx, 'cooler sea', 820, 1250, 50, c, col=BLUE)
    ctext(ctx, '28°C', 820, 1310, 46, c, col=BLUE)
    for j in range(4):   # waves
        y = 1370 + j * 30
        chalk_line(ctx, [(680 + i * 20, y + math.sin(i * 1.2 + t * 2 + j) * 8) for i in range(16)], c * 0.8, 4, BLUE)
    d = sa(k, 3.0)
    for j in range(3):   # moist south-west winds sweeping in
        ph = (t * 0.5 + j / 3) % 1
        x0, y0 = 110 + j * 80, 1450 - j * 40
        pts = [(x0 + u * 250, y0 - u * 330 - math.sin(u * math.pi) * 50) for u in np.linspace(0, 1, 12)]
        _arrow(ctx, pts, d, GREEN, 7)
        ellipse(ctx, pts[int(ph * 11)][0], pts[int(ph * 11)][1], 9, 12); setc(ctx, BLUE + (0.9 * d,)); ctx.fill()
    ctext(ctx, 'moist winds', 190, 1000, 44, d, col=GREEN)
    ctext(ctx, 'from the ocean', 190, 1050, 40, d, col=GREEN)
    ctext(ctx, 'Hot land + cool sea = monsoon winds', 540, 1520, 50, sa(k, 4.6), col=GOLD)


def board_forecast(ctx, t, k):
    """Satellite + the newspaper clipping dated BEFORE the wedding + a timeline."""
    ctext(ctx, 'HOW DO WE KNOW?', 540, 420, 62, sa(k, 0))
    a = sa(k, 0.5)
    # satellite top-left
    sx, sy = 230, 600
    chalk_line(ctx, [(sx - 40, sy - 30), (sx + 40, sy - 30), (sx + 40, sy + 30), (sx - 40, sy + 30), (sx - 40, sy - 30)], a, 6)
    for sd in (-1, 1):
        chalk_line(ctx, [(sx + sd * 40, sy), (sx + sd * 70, sy)], a, 5)
        chalk_line(ctx, [(sx + sd * 70, sy - 40), (sx + sd * 150, sy - 40), (sx + sd * 150, sy + 40), (sx + sd * 70, sy + 40),
                         (sx + sd * 70, sy - 40)], a, 5, BLUE)
    for j in range(3):
        ph = (t * 0.8 + j / 3) % 1
        ctx.arc(sx, sy + 60, 40 + ph * 120, math.pi * 0.3, math.pi * 0.7)
        setc(ctx, CHALK + (0.6 * a * (1 - ph),)); ctx.set_line_width(4); ctx.stroke()
    ctext(ctx, 'satellites watch', 640, 590, 46, a)
    ctext(ctx, 'the clouds', 640, 645, 46, a)
    # newspaper clipping
    b = sa(k, 1.4)
    if b > 0:
        ctx.save(); ctx.translate(540, 940); ctx.rotate(-0.04)
        ctx.rectangle(-330, -170, 660, 340)
        setc(ctx, (0.96, 0.93, 0.84, 0.95 * b)); ctx.fill()
        _text(ctx, 'THE GULLY TIMES', 0, -120, 40, '#3a2a22', font='Cormorant Garamond', alpha=b)
        _text(ctx, '14 June', 230, -120, 30, '#b0263a', alpha=b)
        chalk_line(ctx, [(-300, -95), (300, -95)], b, 3, (0.3, 0.25, 0.2))
        _text(ctx, 'IMD: Monsoon to reach', 0, -30, 50, '#1e1a18', alpha=b)
        _text(ctx, 'the region in 3-4 days', 0, 30, 50, '#1e1a18', alpha=b)
        for j in range(3):
            ctx.rectangle(-290, 75 + j * 24, 580 - j * 120, 10); setc(ctx, (0.3, 0.25, 0.2, 0.35 * b)); ctx.fill()
        ctx.restore()
    # timeline
    c = sa(k, 2.6)
    chalk_line(ctx, [(140, 1260), (940, 1260)], c, 6)
    for x, lab, col, st in ((200, '14 June', GOLD, 2.8), (500, '15 June', GREEN, 3.4), (820, '17 June', BLUE, 4.0)):
        e = sa(k, st)
        chalk_line(ctx, [(x, 1240), (x, 1280)], e, 6, col)
        ctext(ctx, lab, x, 1335, 40, e, col=col)
    ctext(ctx, 'forecast', 200, 1200, 42, sa(k, 2.8), col=GOLD)
    _chalk_frog(ctx, 500, 1185, 0.6, sa(k, 3.4))
    _cloud(ctx, 820, 1170, 0.7, sa(k, 4.0), BLUE)
    for j in range(5):
        chalk_line(ctx, [(780 + j * 20, 1200), (772 + j * 20, 1225)], sa(k, 4.0), 4, BLUE)
    ctext(ctx, 'Forecast came BEFORE the wedding', 540, 1480, 52, sa(k, 4.7), col=GOLD)


def board_frogs(ctx, t, k):
    """Rain → puddles → breeding season → croak. Not the other way round."""
    ctext(ctx, 'THE RAIN BRINGS THE FROGS', 540, 420, 58, sa(k, 0))
    a = sa(k, 0.5)
    _cloud(ctx, 540, 640, 1.2, a, BLUE)
    for j in range(8):
        ph = (t * 1.2 + j * 0.37) % 1
        x = 430 + j * 30
        chalk_line(ctx, [(x, 700 + ph * 160), (x - 6, 730 + ph * 160)], a * (1 - ph), 4, BLUE)
    ctext(ctx, 'RAIN', 820, 640, 50, a, col=BLUE)
    b = sa(k, 1.6)
    ellipse(ctx, 540, 1120, 300 * b + 1, 60 * b + 1)
    setc(ctx, BLUE + (0.8 * b,)); ctx.set_line_width(6); ctx.stroke()
    ctext(ctx, 'wet ground + puddles', 540, 1240, 46, b, col=BLUE)
    c = sa(k, 2.6)
    _chalk_frog(ctx, 540, 1080, 1.0, c, GREEN, notes=sa(k, 3.4), t=t)
    ctext(ctx, 'breeding season', 260, 980, 42, c, col=GREEN)
    ctext(ctx, 'CROAK!', 850, 960, 54, sa(k, 3.4), col=GOLD)
    d = sa(k, 4.2)
    ctext(ctx, 'frogs bring rain?', 540, 1400, 56, d, col=RED)
    chalk_line(ctx, [(370, 1360), (710, 1420)], d, 8, RED)
    chalk_line(ctx, [(370, 1420), (710, 1360)], d, 8, RED)
    ctext(ctx, 'rain brings frogs', 520, 1500, 60, sa(k, 4.8), col=GREEN)
    ctext(ctx, '✓', 820, 1500, 64, sa(k, 4.8), col=GREEN, font='DejaVu Sans')


def board_flip(ctx, t, k):
    """Signal became cause."""
    ctext(ctx, 'SIGNAL ≠ CAUSE', 540, 420, 66, sa(k, 0))
    a = sa(k, 0.5)
    ctext(ctx, 'frogs sing', 300, 620, 52, a, col=GREEN)
    _arrow(ctx, [(460, 610), (620, 610)], a, CHALK, 6)
    ctext(ctx, 'rain is near', 800, 620, 52, a, col=BLUE)
    ctext(ctx, 'a useful signal', 560, 720, 48, sa(k, 1.0), col=GREEN)
    ctext(ctx, '✓', 370, 720, 52, sa(k, 1.0), col=GREEN, font='DejaVu Sans')
    b = sa(k, 2.0)
    # the flip: a big curved arrow turning round
    pts = [(540 + math.cos(u) * 150, 920 + math.sin(u) * 90) for u in np.linspace(-0.3, math.pi * 1.6, 30)]
    _arrow(ctx, pts, b, GOLD, 7)
    ctext(ctx, 'flipped!', 540, 935, 46, b, col=GOLD)
    c = sa(k, 3.0)
    ctext(ctx, 'frog party', 300, 1150, 52, c, col=GREEN)
    _arrow(ctx, [(460, 1140), (620, 1140)], c, CHALK, 6)
    ctext(ctx, 'MAKES rain?', 800, 1150, 52, c, col=BLUE)
    d = sa(k, 3.6)
    chalk_line(ctx, [(160, 1110), (940, 1190)], d, 8, RED)
    ctext(ctx, 'NO', 540, 1250, 56, d, col=RED)
    ctext(ctx, 'Frogs follow the rain,', 540, 1420, 54, sa(k, 4.6), col=GOLD)
    ctext(ctx, 'not the other way round', 540, 1490, 54, sa(k, 4.6), col=GOLD)


scisets.BOARDS.update(monsoon=board_monsoon, forecast=board_forecast, frogs=board_frogs, flip=board_flip)


# ---------------------------------------------------------------- helpers
def both(*fns):
    def fx(ctx, tl, tg, d):
        for f in fns:
            if f:
                f(ctx, tl, tg, d)
    return fx


def temp_badge(ctx, tl, tg, d):
    a = smooth(tl / 0.5)
    ctx.save(); ctx.identity_matrix()
    ctx.translate(820, 640)
    ctx.rectangle(-160, -60, 320, 120)
    setc(ctx, (0.75, 0.12, 0.08, 0.85 * a)); ctx.fill()
    _text(ctx, '46°C', 0, 25, 70, '#fff2dc', alpha=a)
    _text(ctx, 'Temperature', 0, -32, 28, '#ffd8a8', alpha=a)
    ctx.restore()


def tears(actor_x, actor_y, scale, char='pappu_tb', t0=0.0, t1=99.0):
    """Tears of joy streaming from both eyes (world space, after actors)."""
    P = PEOPLE[char]
    s = scale * CAST[char]['size']

    def fx(ctx, tl, tg, d):
        if not (t0 < tl < t1):
            return
        m = body_metrics(P, actor_x, actor_y, s, tg)
        hy, hr = m['head_y'], m['hr']
        for sd in (-1, 1):
            for j in range(3):
                ph = (tl * 1.4 + j / 3) % 1
                x = actor_x + sd * hr * (0.42 + 0.25 * ph)
                y = hy + hr * 0.15 + ph * hr * 0.9
                ellipse(ctx, x, y, 7 * s, 11 * s)
                setc(ctx, (0.6, 0.85, 1.0, 0.85 * (1 - ph))); ctx.fill()
    return fx


def phone(ctx, tl, tg, d):
    """Tara's phone, close-up in the top corner: the weather app."""
    a = smooth((tl - 0.8) / 0.5)
    if a <= 0:
        return
    ctx.save(); ctx.identity_matrix()
    ctx.translate(660, 640); ctx.rotate(0.05); ctx.scale(0.62, 0.62)
    ctx.rectangle(-170, -290, 340, 580)
    fill_stroke(ctx, '#1c1c22', 8, LINE)
    ctx.rectangle(-150, -260, 300, 520)
    ctx.set_source(lin_grad(0, -260, 0, 260, [(0, '#2d6fb0'), (1, '#173f6e')])); ctx.fill()
    _text(ctx, 'Weather · IMD', 0, -210, 30, '#ffffff', font='Inter', alpha=a)
    for j in range(3):
        _cloud(ctx, -70 + j * 70, -110, 0.35, a, (0.9, 0.95, 1))
    _text(ctx, 'Rain easing', 0, 20, 44, '#f6c445', alpha=a)
    _text(ctx, 'in 2 days', 0, 80, 44, '#f6c445', alpha=a)
    for j, (dd, ic) in enumerate((('Sun', 'R'), ('Mon', 'R'), ('Tue', 'S'))):
        x = -95 + j * 95
        _text(ctx, dd, x, 170, 26, '#ffffff', font='Inter', alpha=a)
        ellipse(ctx, x, 215, 18, 18)
        setc(ctx, ((0.6, 0.85, 1.0) if ic == 'R' else (1, 0.85, 0.3)) + (a,)); ctx.fill()
    ctx.restore()


def hop_away(x0, y0, t0, scale=0.7):
    """The frogs leave the bucket and hop off together, happily (no garlands now)."""
    def fx(ctx, tl, tg, d):
        if tl < t0:
            return
        u = tl - t0
        for i, (dx, bride) in enumerate(((-40, False), (40, True))):
            x = x0 + dx + u * 170
            ph = (u * 1.6 + i * 0.15) % 1
            hop = math.sin(ph * math.pi)
            frog(ctx, x, y0, scale, tg + i, bride=bride, hop=hop, garland=False, nervous=0.0, look=0.8)
        for j in range(3):   # little hearts
            ph = (u * 0.5 + j / 3) % 1
            _text(ctx, '♥', x0 + u * 170 + j * 30 - 30, y0 - 140 - ph * 120, 36, '#e94a6a', font='DejaVu Sans',
                  alpha=math.sin(ph * math.pi) * smooth(u / 0.5))
    return fx


FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
HEAT = dict(set='gully', weather='heat', tint=(1.08, 0.98, 0.86))
STORM = dict(set='gully', weather='rain', rain=True, tint=(0.88, 0.93, 1.03))
PLATE = (560, 1560)

# ---- title: the scorching gully, the tiny mandap
EP.shot('title', dur=6.6, cam=move((540, 1150, 1.0), (540, 1200, 1.08)), music='intro', **HEAT,
        sfx=[(0.6, 'band')], fx=heat_fx,
        props_back=[('mandap', 560, 1600, 1.0), ('dhol', 230, 1700, 0.9), ('speaker', 900, 1700, 0.8)],
        actors=[Actor('kaalu', 'sit', at=(820, 1760), scale=0.75, eye=0.6, smile=0.2, look=(-0.6, -0.2))])

# ---- cold open: the wedding, Pappu crying with joy; Kaalu eyeing the guests
PAPPU_AT = (300, 1840)
EP.shot('wedding', lines=['p1', 'k1', 'k2'], pre=0.4, post=0.6, music='playful', **HEAT,
        cam=move((540, 1280, 1.12), (520, 1300, 1.22)), sfx=[(0.2, 'band'), (4.6, 'croak')],
        props_back=[('mandap', 560, 1600, 1.0), ('dhol', 120, 1640, 0.8)],
        fx=both(heat_fx, lambda ctx, tl, tg, d: frog_pair(ctx, 560, 1440, 0.9, tg, croak=max(0, math.sin(tg * 9)) if 4.6 < tl < 6 else 0),
                tears(PAPPU_AT[0], PAPPU_AT[1], 1.0, t1=4.5), temp_badge),
        actors=[Actor('pappu_tb', 'stand', at=PAPPU_AT, scale=1.0, arms=lambda tl, d: 'cheer' if tl < 4.5 else 'pray',
                      expr='joy', look=(0.5, -0.2), turn=0.2,
                      jump=lambda tl, d: 0.25 * abs(math.sin(tl * 4)) if tl < 3.5 else 0),
                Actor('tara_wed', 'stand', at=(130, 1960), scale=0.92, front=True, arms='cover_eyes', expr='happy',
                      look=(0.6, -0.2), turn=0.3),
                Actor('kaalu', 'sit', at=(860, 1700), scale=0.8, eye=lambda tl, d: 0.55 if tl < 6 else 1.0,
                      smile=lambda tl, d: 0.5 if tl < 9 else 0.2, look=(-0.9, 0.2))])

# ---- two days later: thunder, rain, Pappu dances
EP.shot('rain', lines=['p2'], pre=1.4, post=0.6, card='Two days later...', music='playful', **STORM,
        cam=move((540, 1260, 1.05), (540, 1280, 1.15)), sfx=[(0.3, 'thunder'), (1.6, 'croak')],
        props_back=[('bucket', 760, 1750, 0.9, {'croak': lambda tl, d: max(0, math.sin(tl * 9)) if 1.6 < tl < 3 else 0})],
        fx=rain_fx(1.0, flash_at=(0.3,)),
        actors=[Actor('pappu_tb', 'stand', at=(400, 1840), scale=1.0, arms=lambda tl, d: 'cheer' if tl < 3.2 else 'point_r',
                      expr='joy', look=(0.6, -0.3), turn=lambda tl, d: 0.3 * math.sin(tl * 3),
                      jump=lambda tl, d: 0.35 * abs(math.sin(tl * 5)) if tl < 3.2 else 0)])

# ---- Tara asks
EP.shot('tara_asks', lines=['t1'], pre=0.4, post=0.8, music='reveal', **STORM,
        cam=move((420, 1300, 1.12), (380, 1330, 1.22)), sfx=[(0.2, 'pop')],
        props_back=[('bucket', 800, 1740, 0.85)], fx=rain_fx(1.0),
        actors=[Actor('pappu_tb', 'stand', at=(620, 1820), scale=1.0, arms='hips', expr='proud', look=(-0.8, 0.3), turn=-0.3),
                Actor('tara', 'stand', at=(250, 1950), scale=1.05, front=True, arms='book_point', book=True, expr='curious',
                      look=(0.2, -0.7), turn=0.35, tilt=0.06),
                Actor('kaalu', 'sit', at=(960, 1880), scale=0.7, eye=0.8, smile=0.5, look=(-0.8, -0.2))])

# ---- Kaalu's Lab
EP.shot('lab_monsoon', lines=['k4', 'k5'], pre=1.0, post=1.2, board='monsoon', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_forecast', lines=['k6', 'k7'], pre=0.4, post=1.2, board='forecast', k=FILL, sfx=[(0.5, 'chalk'), (3.5, 'ting')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_frogs', lines=['k8', 'k9'], pre=0.4, post=1.2, board='frogs', k=FILL, sfx=[(0.4, 'chalk'), (4.0, 'croak')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])


# ---- why did people believe it? Dadi in the rain with chai
def tumbler(ctx, hands, s, lw, t):
    x, y = hands[1]
    ctx.move_to(x - 22 * s, y - 50 * s); ctx.line_to(x + 22 * s, y - 50 * s); ctx.line_to(x + 17 * s, y + 10 * s)
    ctx.line_to(x - 17 * s, y + 10 * s); ctx.close_path()
    ctx.set_source(lin_grad(x - 22 * s, 0, x + 22 * s, 0, [(0, '#9aa3ad'), (0.4, '#eef2f5'), (1, '#8a939d')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(lw * 0.8); ctx.stroke()
    for j in range(2):
        ph = (t * 0.5 + j / 2) % 1
        ctx.move_to(x - 6 * s + j * 12 * s, y - 60 * s - ph * 60 * s)
        ctx.curve_to(x + 8 * s, y - 75 * s - ph * 60 * s, x - 10 * s, y - 90 * s - ph * 60 * s, x + 4 * s, y - 105 * s - ph * 60 * s)
        setc(ctx, (1, 1, 1, 0.5 * math.sin(ph * math.pi))); ctx.set_line_width(4 * s); ctx.stroke()


def courtyard_rain(ctx, tl, tg, d):
    rain_fx(0.7)(ctx, tl, tg, d)


EP.shot('dadi', lines=['d1'], pre=0.6, post=0.5, set='courtyard', music='calm', fade=True, rain=True,
        cam=move((480, 1250, 1.1), (450, 1230, 1.25)), fx=courtyard_rain,
        actors=[Actor('dadi', 'stand', at=(420, 1880), scale=0.97, arms=((0.25, 0.1), (0.5, -1.9)), prop=lambda tl, d: tumbler,
                      expr='kind', look=(0.5, -0.1), turn=0.25),
                Actor('tara', 'stand', at=(820, 1930), scale=0.92, arms='book', book=True, expr='curious', look=(-0.8, -0.3), turn=-0.3),
                Actor('kaalu', 'sit', at=(640, 1900), scale=0.65, eye=0.7, smile=0.4, look=(-0.5, -0.3))])


# ---- sepia flashback: dry sky, then frogs croak, then the clouds and rain arrive
def farm_fx(ctx, tl, tg, d):
    c = smooth((tl - 1.2) / 0.5)
    for i, (x, y) in enumerate(((150, 1690), (300, 1700))):
        cr = max(0, math.sin(tg * 9 + i)) * c
        frog(ctx, x, y, 0.55 - 0.05 * i, tg + i, bride=None, croak=cr, garland=False, nervous=0.0, look=0.6 - i)
    for j in range(3):
        ph = (tg * 0.6 + j / 3) % 1
        _text(ctx, '♪', 230 + j * 50, 1560 - ph * 140, 50, '#3a2a22', font='DejaVu Sans', alpha=c * math.sin(ph * math.pi))
    rain_fx(lambda tl_, d_: smooth((tl_ - d * 0.62) / 0.6), t0=0.0)(ctx, tl, tg, d)


EP.shot('farm', lines=['k10'], pre=0.8, post=1.4, set='farm', tint=(1.12, 0.98, 0.78), fade=True, music='calm',
        rain=lambda tl, d: tl / max(d, 1e-6), sfx=[(1.2, 'croak'), (2.6, 'croak')],
        cam=move((560, 1350, 1.1), (560, 1300, 1.15)), fx=farm_fx,
        actors=[Actor('farmer', 'stand', at=(700, 1830), scale=1.0, arms=lambda tl, d: 'chin' if tl < d * 0.6 else 'cheer',
                      expr=lambda tl, d: 'thinking' if tl < 1.2 else ('curious' if tl < d * 0.6 else 'joy'),
                      look=lambda tl, d: (-0.2, -0.9) if tl < 1.2 else ((-0.8, 0.4) if tl < d * 0.6 else (0, -0.9)),
                      turn=-0.2)])
EP.shot('lab_flip', lines=['k11', 'k12'], pre=0.5, post=1.2, board='flip', k=FILL, flash=0.3, music='playful',
        sfx=[(0.05, 'ting'), (0.4, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- punchline: a week of rain, the gully floods; the frogs' "divorce"; the app
EP.shot('flood', lines=['p3', 't2'], pre=1.2, post=2.6, card='One week of nonstop rain later...', fade=True, music='tension',
        **STORM, cam=move((540, 1300, 1.05), (540, 1320, 1.12)), sfx=[(0.4, 'thunder'), (1.0, 'splosh')],
        fx=lambda ctx, tl, tg, d: None,
        actors=[])
_flood = EP.shots[-1]


def _flood_fx(ctx, tl, tg, d):
    t2_start = d - 2.6 - 0.5
    rain_fx(lambda tl_, d_: 1.0 if tl_ < d_ - 2.4 else 0.4)(ctx, tl, tg, d)
    flood_fx(1.0)(ctx, tl, tg, d)
    hop_away(560, 1700, d - 2.4)(ctx, tl, tg, d)
    if tl > t2_start - 1.5:
        phone(ctx, tl - (t2_start - 1.5), tg, d)


_flood.setkw['fx'] = _flood_fx
_flood.actors = [
    Actor('pappu_tb', 'stand', at=(330, 1860), scale=1.0, arms=lambda tl, d: 'give' if tl < d - 2.4 else 'shrug',
          expr=lambda tl, d: 'proud' if tl < 2.6 else ('shock' if tl < d - 4.5 else 'worried'), look=(0.4, -0.1), turn=0.2,
          prop=lambda tl, d: (lambda ctx, hands, s, lw, t: bucket(ctx, (hands[0][0] + hands[1][0]) / 2,
                                                                  (hands[0][1] + hands[1][1]) / 2 + 60 * s, 0.75 * s / 1.26, t))
          if tl < d - 2.4 else None),
    Actor('tara', 'stand', at=(820, 1960), scale=0.95, front=True, arms='give', expr=lambda tl, d: 'smug', look=(-0.6, -0.2),
          turn=-0.3),
    Actor('kaalu', 'sit', at=(560, 1420), scale=0.6, eye=0.6, smile=0.4, look=(-0.6, 0.1))]

# ---- Kaalu's Rule
EP.shot('end', lines=['k14', 'k15'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
