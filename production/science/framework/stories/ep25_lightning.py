"""The Ways of Superstitions, Season 3, Episode 5 (episode 25): Lightning Never Strikes Twice.

Lightning myths: shelter under a big tree; lightning never strikes the same place twice; cover the mirrors.
The most important safety episode of the series.

Everything new for this episode (the storm-field set, Lallan's shop, the lone tree, lightning bolts, rain, mirrors with
dupattas, the farmer, five Lab boards, the Damini phone alert, thunder/rain/ping SFX, Lallan's voice and the new Hindi
words) is registered from this file into the framework's tables at import time, so the shared framework is untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, voices, hindi, people, score
from wos.scisets import ctext, chalk_line, _rng, CHALK

# ------------------------------------------------------------------ new Hindi words
hindi.WORDS.update({'damini': 'दामिनी', 'dupatta': 'दुपट्टा', 'lallan': 'लल्लन', 'jaldi': 'जल्दी'})

# ------------------------------------------------------------------ Lallan (returning neighbour, now at his shop) and a farmer
if 'lallan' not in voices.VOICES:
    voices.VOICES['lallan'] = dict(voice='hm_omega', accent='in', speed=1.0, pitch=0.94, formant='shifted',
                                   eq='highpass=f=80,equalizer=f=2500:t=q:w=1.2:g=2', gain_db=1.5)
people.PEOPLE['lallan'] = dict(people.PAPPU, name='lallan', height=860, head=108, shoulder=96, hip=84, belly=0.0,
                               skin='#a36a40', skin_shade='#7f4e2c', skin_light='#c58a5c', blush='#b9644a',
                               hair='#1a1410', hair_light='#3a3028', style=None, mustache=True,
                               top='#5d6b45', top_shade='#46532f', top_print='#46532f', check=False, top_len=0.55,
                               bottom='#3b3a44', bottom_shade='#2a2930', shoe='#2b2018', shoe2='#2b2018', pen=False,
                               iris='#2a1a10', eye_size=0.92, brow='#120c08')
people.PEOPLE['kisan'] = dict(people.PAPPU, name='kisan', height=840, head=106, shoulder=92, hip=80, belly=0.0,
                              skin='#8f5a34', skin_shade='#6e4224', skin_light='#b07448', blush='#a5583e',
                              hair='#2a2420', hair_light='#4a4038', style=None, mustache=True,
                              top='#f1ece0', top_shade='#d3cab6', top_print='#d3cab6', check=False, top_len=0.7,
                              bottom='#e8e1d0', bottom_shade='#c9bfa8', shoe='#5a3a22', shoe2='#5a3a22', pen=False,
                              iris='#2a1a10', eye_size=0.95, brow='#2a2420', nose_big=False)
PEOPLE['lallan'], PEOPLE['kisan'] = people.PEOPLE['lallan'], people.PEOPLE['kisan']
CAST['lallan'] = dict(pal=None, kind='human', voice='lallan', size=1.26, sub='#c9e6a0')
CAST['kisan'] = dict(pal=None, kind='human', voice='pappu', size=1.26, sub='#ffffff')

# ------------------------------------------------------------------ SFX: thunder crack + rumble, rain, phone alert
_sfx0 = score.Mix.sfx_at
SR = score.SR


def _sfx(self, t, name):
    r = self.rng
    if name in ('thunder', 'rumble'):
        crack = name == 'thunder'
        m = int((3.6 if crack else 3.0) * SR)
        tm = np.arange(m) / SR
        n = r.standard_normal(m)
        rum = score.lp(n, 140) * 6.0 * (1 - np.exp(-tm * 8)) * np.exp(-tm * 1.0) * (1 + 0.5 * np.sin(2 * np.pi * 1.7 * tm))
        sig = rum
        if crack:
            c = n * np.exp(-tm * 22) * 0.9 + score.lp(n, 1600) * np.exp(-tm * 6) * 1.2
            sig = sig + c
        sig = sig / (np.max(np.abs(sig)) + 1e-9)
        self.add(self.sfx, t, sig, 0.55 if crack else 0.32)
    elif name.startswith('rain'):
        dur = float(name[4:] or 4)
        m = int(dur * SR)
        tm = np.arange(m) / SR
        n = r.standard_normal(m)
        hiss = score.lp(n, 6000) - score.lp(n, 900)
        env = np.minimum(1, tm / 0.6) * np.minimum(1, (dur - tm) / 0.6)
        self.add(self.sfx, t, hiss * env, 0.05)
    elif name == 'ping':      # phone alert: two bright beeps
        for k, f0 in enumerate((1320, 1760)):
            mm = int(0.16 * SR)
            tm = np.arange(mm) / SR
            self.add(self.sfx, t + k * 0.2, np.sin(2 * np.pi * f0 * tm) * np.exp(-tm * 10), 0.16)
    else:
        _sfx0(self, t, name)


score.Mix.sfx_at = _sfx

# ------------------------------------------------------------------ drawing helpers
SKY_TOP, SKY_MID = '#1e2233', '#3b3f55'


def bolt_path(x0, y0, x1, y1, seed, n=11, jag=60):
    r = _rng(seed)
    pts = [(x0, y0)]
    for i in range(1, n):
        u = i / n
        pts.append((lerp(x0, x1, u) + r.uniform(-jag, jag), lerp(y0, y1, u) + r.uniform(-12, 12)))
    pts.append((x1, y1))
    return pts


def draw_bolt(ctx, pts, a, w=1.0, seed=0):
    if a <= 0.01:
        return
    r = _rng(seed + 7)
    branches = []
    for i in [j for j in (3, 6) if j < len(pts) - 1]:   # two side forks
        bx, by = pts[i]
        branches.append([(bx, by), (bx + r.uniform(60, 140) * (-1) ** i, by + r.uniform(80, 140)),
                         (bx + r.uniform(100, 220) * (-1) ** i, by + r.uniform(180, 260))])
    for width, col in ((44 * w, (0.6, 0.7, 1, 0.18 * a)), (18 * w, (0.8, 0.85, 1, 0.45 * a)), (6 * w, (1, 1, 1, a))):
        for path, ws in [(pts, 1.0)] + [(b, 0.5) for b in branches]:
            ctx.move_to(*path[0])
            for p in path[1:]:
                ctx.line_to(*p)
            setc(ctx, col)
            ctx.set_line_width(width * ws)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.stroke()


def strike(*times, hold=0.35):
    """Intensity 0..1 of lightning, flickering, at each time in times (shot-local seconds)."""
    def f(tl, d):
        v = 0.0
        for t0 in times:
            dt = tl - t0
            if 0 <= dt < hold:
                v = max(v, (1 - dt / hold) * (0.7 + 0.3 * math.sin(dt * 90)))
        return v
    return f


def lone_tree(ctx, x, y, s, t=0.0, storm=1.0, hit=0.0):
    """A big lone neem-like tree, (x, y) = base of the trunk."""
    sway = math.sin(t * 1.7) * 10 * s * storm
    ctx.move_to(x - 40 * s, y)
    ctx.curve_to(x - 30 * s, y - 200 * s, x - 34 * s + sway * 0.3, y - 360 * s, x - 22 * s + sway * 0.5, y - 520 * s)
    ctx.line_to(x + 22 * s + sway * 0.5, y - 520 * s)
    ctx.curve_to(x + 34 * s + sway * 0.3, y - 360 * s, x + 30 * s, y - 200 * s, x + 46 * s, y)
    ctx.close_path()
    ctx.set_source(lin_grad(x - 40 * s, 0, x + 46 * s, 0, [(0, '#4a3020'), (1, '#2e1c12')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    for side in (-1, 1):   # two big branches
        ctx.move_to(x + sway * 0.4, y - 380 * s)
        ctx.curve_to(x + side * 80 * s, y - 440 * s, x + side * 150 * s + sway, y - 520 * s, x + side * 200 * s + sway, y - 600 * s)
        setc(ctx, '#3a2618')
        ctx.set_line_width(26 * s)
        ctx.stroke()
    blobs = [(-200, -620, 170), (190, -630, 170), (0, -760, 210), (-110, -820, 160), (120, -840, 160), (0, -560, 160),
             (-260, -520, 110), (260, -530, 110)]
    for k, (dx, dy, rr) in enumerate(blobs):
        bx, by = x + dx * s + sway * (1.2 + k * 0.05), y + dy * s
        ellipse(ctx, bx, by, rr * s, rr * 0.82 * s)
        ctx.set_source(rad_grad(bx - rr * 0.3 * s, by - rr * 0.3 * s, 5, rr * 1.2 * s,
                                [(0, '#3f6b3a'), (1, '#1f3b22')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(3.5 * s)
        ctx.stroke()
    if hit > 0.01:   # glowing trunk and sparks when struck
        ctx.set_source(rad_grad(x, y - 400 * s, 5, 420 * s, [(0, (1, 1, 0.85, 0.8 * hit)), (1, (1, 0.9, 0.6, 0))]))
        ctx.arc(x, y - 400 * s, 420 * s, 0, 2 * math.pi)
        ctx.fill()


def hut(ctx, x, y, s, t=0.0):
    """A small brick shelter with a tin roof, (x, y) = ground centre."""
    ctx.rectangle(x - 150 * s, y - 220 * s, 300 * s, 220 * s)
    ctx.set_source(lin_grad(0, y - 220 * s, 0, y, [(0, '#b5654a'), (1, '#8c4a36')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    ctx.rectangle(x - 40 * s, y - 150 * s, 80 * s, 150 * s)
    fill_stroke(ctx, '#3a2a22', 3 * s, LINE)
    poly(ctx, [(x - 190 * s, y - 210 * s), (x + 190 * s, y - 210 * s), (x + 140 * s, y - 300 * s), (x - 140 * s, y - 300 * s)])
    fill_stroke(ctx, '#8a9aa6', 4 * s, LINE)


def fields(ctx, t, storm=1.0, tree=(820, 1230, 0.55), bolt=0.0, bolt_to=None, seed=3, road=True, hut_at=None, sepia=0.0, **kw):
    """Open fields outside town at dusk under storm clouds. bolt 0..1 = a lightning stroke to bolt_to (default: tree top)."""
    hy = 1180
    top = mix('#6f8fb0', SKY_TOP, storm)
    mid = mix('#e8b48a', SKY_MID, storm * 0.85)
    ctx.rectangle(-500, -700, W + 1000, hy + 700)
    ctx.set_source(lin_grad(0, -300, 0, hy, [(0, top), (0.75, mid), (1, mix('#f0c890', '#7a6a6a', storm * 0.7))]))
    ctx.fill()
    if bolt > 0.01:   # the whole sky lights up
        ctx.rectangle(-500, -700, W + 1000, hy + 700)
        setc(ctx, (0.75, 0.8, 1.0, 0.35 * bolt))
        ctx.fill()
    r = _rng(31)
    for k in range(14):   # heavy storm clouds rolling in
        cx = (r.uniform(-300, 1400) + t * r.uniform(6, 16)) % 1800 - 360
        cy = r.uniform(-150, 640)
        for j in range(5):
            ellipse(ctx, cx + j * 70 - 140, cy + r.uniform(-30, 30), r.uniform(110, 190), r.uniform(50, 90))
            c = mix('#9aa3b8', '#2a2e40', storm * r.uniform(0.6, 1.0))
            setc(ctx, c, 0.55 + 0.35 * storm)
            ctx.fill()
    # distant tree line and horizon
    for k in range(40):
        x = -400 + k * 50
        ellipse(ctx, x, hy - 10, 40, 22 + 10 * math.sin(k * 1.7))
        setc(ctx, mix('#4c6b4a', '#232c2a', storm))
        ctx.fill()
    ctx.rectangle(-500, hy, W + 1000, H + 900)
    ctx.set_source(lin_grad(0, hy, 0, H + 200, [(0, mix('#8aa05a', '#3c4a2e', storm)), (1, mix('#b7a35e', '#5a5a34', storm))]))
    ctx.fill()
    for k in range(16):   # crop rows converging to the horizon
        u = (k - 7.5) / 7.5
        ctx.move_to(540 + u * 120, hy)
        ctx.line_to(540 + u * 2400, H + 400)
        setc(ctx, (0, 0, 0, 0.10))
        ctx.set_line_width(5)
        ctx.stroke()
    if road:   # dirt road to town
        poly(ctx, [(500, hy), (580, hy), (900, H + 400), (180, H + 400)])
        ctx.set_source(lin_grad(0, hy, 0, H, [(0, mix('#b09070', '#5c4c40', storm)), (1, mix('#c8a47a', '#7a6450', storm))]))
        ctx.fill()
        for k in range(5):   # a few electric poles along the road
            u = 0.12 + k * 0.2
            px, py = lerp(560, 1120, u), lerp(hy, H + 200, u)
            ph = 380 * (0.25 + u)
            ctx.move_to(px, py)
            ctx.line_to(px, py - ph)
            setc(ctx, (0.15, 0.13, 0.12, 0.85))
            ctx.set_line_width(4 + 8 * u)
            ctx.stroke()
    if hut_at:
        hut(ctx, *hut_at, t)
    if tree:
        tx, ty, ts = tree
        lone_tree(ctx, tx, ty, ts, t, storm, hit=bolt)
        if bolt > 0.01:
            to = bolt_to or (tx, ty - 820 * ts)
            draw_bolt(ctx, bolt_path(to[0] - 160, -500, to[0], to[1], seed), bolt, 1.6 + 1.0 * ts, seed)


def rain_fx(density=1.0, ang=0.18):
    """Rain streaks over the whole frame (screen space)."""
    def f(ctx, tl, tg, d):
        dens = V(density, tl, d)
        if dens <= 0.01:
            return
        ctx.save()
        ctx.identity_matrix()
        r = _rng(77)
        n = int(220 * dens)
        for i in range(n):
            x0, sp, ln = r.uniform(-200, W + 200), r.uniform(1800, 2600), r.uniform(40, 90)
            y = (r.uniform(0, H + 200) + tg * sp) % (H + 200) - 100
            x = x0 + y * ang
            ctx.move_to(x, y)
            ctx.line_to(x + ln * ang, y + ln)
            setc(ctx, (0.85, 0.9, 1.0, 0.35))
            ctx.set_line_width(2.4)
            ctx.stroke()
        ctx.restore()
    return f


def flash_fx(fn, a=0.6):
    """Screen-wide white flash following strike(...)."""
    def f(ctx, tl, tg, d):
        v = fn(tl, d)
        if v > 0.01:
            ctx.save()
            ctx.identity_matrix()
            ctx.rectangle(0, 0, W, H)
            setc(ctx, (0.92, 0.95, 1.0, a * v))
            ctx.fill()
            ctx.restore()
    return f


def both(*fs):
    def f(ctx, tl, tg, d):
        for g in fs:
            if g:
                g(ctx, tl, tg, d)
    return f


def mirror(ctx, x, y, sc, t=0.0, cover=0.0, kind='round', col='#d8336a'):
    """A wall mirror; cover 0..1 = a dupatta draped down over it."""
    if kind == 'round':
        ellipse(ctx, x, y, 120 * sc, 120 * sc)
        fill_stroke(ctx, '#8a5a2c', 6, LINE)
        ellipse(ctx, x, y, 98 * sc, 98 * sc)
    else:   # tall dressing mirror
        ctx.rectangle(x - 110 * sc, y - 190 * sc, 220 * sc, 380 * sc)
        fill_stroke(ctx, '#8a5a2c', 6, LINE)
        ctx.rectangle(x - 88 * sc, y - 168 * sc, 176 * sc, 336 * sc)
    ctx.set_source(lin_grad(x - 100 * sc, y - 100 * sc, x + 100 * sc, y + 100 * sc,
                            [(0, '#e8f3f8'), (0.5, '#a9c7d6'), (1, '#d9ecf3')]))
    ctx.fill()
    ctx.move_to(x - 50 * sc, y - 60 * sc)
    ctx.line_to(x + 10 * sc, y - 90 * sc)
    setc(ctx, (1, 1, 1, 0.8))
    ctx.set_line_width(10 * sc)
    ctx.stroke()
    if cover > 0.01:
        h = (300 if kind == 'round' else 440) * sc * cover
        top = y - (150 if kind == 'round' else 220) * sc
        ctx.move_to(x - 150 * sc, top)
        ctx.line_to(x + 150 * sc, top)
        ctx.line_to(x + 160 * sc, top + h)
        for i in range(9):
            u = 1 - i / 8
            ctx.line_to(x - 160 * sc + 320 * sc * u, top + h + (14 if i % 2 else -6) * sc)
        ctx.close_path()
        ctx.set_source(lin_grad(x - 150 * sc, 0, x + 150 * sc, 0, [(0, col), (0.5, mix(col, '#ffffff', 0.25)), (1, col)]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(4)
        ctx.stroke()
        ctx.move_to(x - 156 * sc, top + h - 18 * sc)
        ctx.line_to(x + 156 * sc, top + h - 18 * sc)
        setc(ctx, '#f2c14e')
        ctx.set_line_width(7 * sc)
        ctx.stroke()


PROPS.update(mirror=mirror, tree=lambda ctx, x, y, sc, t=0.0, hit=0.0: lone_tree(ctx, x, y, sc, t, 0.5, hit), hut=hut)

scisets.SETS['fields'] = (fields, None)


def lshop(ctx, t, **kw):
    scisets.store(ctx, t, **kw)
    ctx.rectangle(76, 136, 928, 158)   # Lallan's sign over the store's
    ctx.set_source(lin_grad(0, 136, 0, 294, [(0, '#c0392b'), (1, '#8e2a20')]))
    ctx.fill()
    scisets._text(ctx, 'LALLAN KIRANA', 540, 240, 86, '#ffe9a8')


scisets.SETS['lshop'] = (lshop, scisets.store_front)

# ------------------------------------------------------------------ Kaalu's Lab boards
YEL, BLU, PNK, GRN = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.6, 0.6), (0.6, 0.95, 0.6)


def _cloud(ctx, cx, cy, s, a):
    pts = []
    for i in range(61):
        u = i / 60 * 2 * math.pi
        rr = 1 + 0.18 * math.sin(u * 5)
        pts.append((cx + 210 * s * rr * math.cos(u), cy + 70 * s * rr * math.sin(u)))
    chalk_line(ctx, pts, a, 6)


def _zig(ctx, x0, y0, x1, y1, a, col=YEL, w=8, seed=1):
    chalk_line(ctx, bolt_path(x0, y0, x1, y1, seed, n=6, jag=40), a, w, col)


def _tree(ctx, x, y, s, a, col=GRN):
    chalk_line(ctx, [(x - 14 * s, y), (x - 10 * s, y - 160 * s)], a, 6)
    chalk_line(ctx, [(x + 14 * s, y), (x + 10 * s, y - 160 * s)], a, 6)
    pts = []
    for i in range(41):
        u = i / 40 * 2 * math.pi
        pts.append((x + 120 * s * math.cos(u) * (1 + 0.1 * math.sin(u * 7)), y - 250 * s + 110 * s * math.sin(u)))
    chalk_line(ctx, pts, a, 6, col)


def _stick(ctx, x, y, s, a, col=CHALK, crouch=False):
    if crouch:
        ellipse(ctx, x + 10 * s, y - 120 * s, 22 * s, 22 * s)
        setc(ctx, col + (0.9 * a,) if isinstance(col, tuple) else col)
        ctx.set_line_width(5)
        ctx.stroke()
        chalk_line(ctx, [(x - 10 * s, y - 100 * s), (x - 30 * s, y - 50 * s), (x, y)], a, 5, col)
        chalk_line(ctx, [(x - 30 * s, y - 50 * s), (x + 20 * s, y - 40 * s), (x + 8 * s, y)], a, 5, col)
        chalk_line(ctx, [(x - 15 * s, y - 85 * s), (x + 16 * s, y - 105 * s)], a, 5, col)   # arms over the head
        return
    ellipse(ctx, x, y - 150 * s, 24 * s, 24 * s)
    setc(ctx, (1, 1, 1, 0.9 * a))
    ctx.set_line_width(5)
    ctx.stroke()
    chalk_line(ctx, [(x, y - 126 * s), (x, y - 60 * s)], a, 5, col)
    chalk_line(ctx, [(x - 25 * s, y), (x, y - 60 * s), (x + 25 * s, y)], a, 5, col)
    chalk_line(ctx, [(x - 32 * s, y - 85 * s), (x, y - 108 * s), (x + 32 * s, y - 85 * s)], a, 5, col)


def _cross(ctx, x, y, r, a):
    chalk_line(ctx, [(x - r, y - r), (x + r, y + r)], a, 10, PNK)
    chalk_line(ctx, [(x + r, y - r), (x - r, y + r)], a, 10, PNK)


def _tick(ctx, x, y, r, a):
    chalk_line(ctx, [(x - r, y), (x - r * 0.3, y + r * 0.7), (x + r, y - r * 0.8)], a, 10, GRN)


def board_tree(ctx, t, k):
    ctext(ctx, 'LIGHTNING TAKES THE TALLEST PATH', 540, 400, 46, smooth(k * 6))
    a = smooth(k * 6 - 0.3)
    _cloud(ctx, 540, 560, 1.4, a)
    chalk_line(ctx, [(60, 1320), (1020, 1320)], a, 6)   # flat field
    _tree(ctx, 600, 1320, 1.3, a)
    b = smooth(k * 6 - 1.0)
    fl = 0.6 + 0.4 * abs(math.sin(t * 7))
    _zig(ctx, 560, 620, 600, 930, b * fl, seed=4)
    ctext(ctx, 'ZAP!', 820, 800, 60, b, col=YEL)
    c = smooth(k * 6 - 2.2)
    _stick(ctx, 390, 1320, 1.1, c)
    ctext(ctx, 'you?', 330, 1080, 40, c)
    d = smooth(k * 6 - 3.0)
    for j in range(4):   # current spreading through the ground
        rr = ((t * 140 + j * 70) % 280) + 20
        ctx.save()
        ctx.translate(600, 1320)
        ctx.scale(1, 0.25)
        ctx.arc(0, 0, rr, 0, math.pi)
        ctx.restore()
        setc(ctx, YEL + (0.8 * d * (1 - rr / 320),))
        ctx.set_line_width(5)
        ctx.stroke()
    ctext(ctx, 'current spreads through the ground', 540, 1430, 40, d, col=YEL)
    e = smooth(k * 6 - 4.2)
    _cross(ctx, 390, 1240, 70, e)
    ctext(ctx, 'WORST PLACE TO BE', 540, 1540, 58, e, col=PNK)


def board_tower(ctx, t, k):
    ctext(ctx, '"NEVER STRIKES TWICE"?', 540, 400, 56, smooth(k * 6))
    a = smooth(k * 6 - 0.3)
    x, base, top = 360, 1480, 620
    chalk_line(ctx, [(x - 90, base), (x, top)], a, 6)
    chalk_line(ctx, [(x + 90, base), (x, top)], a, 6)
    for j in range(6):
        u = j / 6
        yy = lerp(base, top, u)
        w = 90 * (1 - u)
        chalk_line(ctx, [(x - w, yy), (x + w * 0.9, yy - 60)], a, 4)
    chalk_line(ctx, [(x, top), (x, top - 80)], a, 6)
    chalk_line(ctx, [(40, base), (1040, base)], a, 6)
    hits = int(14 * smooth((k - 0.15) / 0.55))
    per = 0.55
    if hits and (t % per) < 0.18:
        _zig(ctx, x - 120, 380, x, top - 80, 1.0, seed=int(t / per))
    for i in range(hits):   # tally marks, in fives
        g, m = divmod(i, 5)
        bx = 600 + g * 140
        if m < 4:
            chalk_line(ctx, [(bx + m * 24, 760), (bx + m * 24, 880)], 1, 6, YEL)
        else:
            chalk_line(ctx, [(bx - 10, 850), (bx + 90, 790)], 1, 6, YEL)
    b = smooth(k * 6 - 3.6)
    ctext(ctx, 'Tall towers get hit', 760, 1020, 46, b, col=YEL)
    ctext(ctx, 'MANY times a year', 760, 1090, 50, b, col=YEL)
    c = smooth(k * 6 - 4.6)
    ctext(ctx, 'Lightning DOES strike twice', 540, 1580, 56, c, col=PNK)


def board_safe(ctx, t, k):
    ctext(ctx, 'WHAT ACTUALLY WORKS', 540, 400, 56, smooth(k * 6))
    a = smooth(k * 6 - 0.3)   # mirror with a question mark and a shrug
    ellipse(ctx, 230, 640, 100, 120)
    setc(ctx, CHALK + (0.9 * a,))
    ctx.set_line_width(6)
    ctx.stroke()
    ctext(ctx, '?', 230, 680, 120, a, col=BLU)
    ctext(ctx, 'mirrors: no effect', 640, 620, 44, a, col=BLU)
    ctext(ctx, "lightning doesn't care", 640, 680, 40, a)
    b = smooth(k * 6 - 1.6)   # a house
    hx, hy = 300, 1250
    chalk_line(ctx, [(hx - 170, hy), (hx - 170, hy - 220), (hx, hy - 360), (hx + 170, hy - 220), (hx + 170, hy), (hx - 170, hy)], b, 7)
    chalk_line(ctx, [(hx - 40, hy), (hx - 40, hy - 120), (hx + 40, hy - 120), (hx + 40, hy)], b, 5)
    ctext(ctx, 'proper building', hx, hy + 80, 40, b, col=GRN)
    c = smooth(k * 6 - 2.6)   # a closed car
    cx, cy = 770, 1250
    chalk_line(ctx, [(cx - 200, cy - 30), (cx - 200, cy - 110), (cx - 120, cy - 120), (cx - 70, cy - 210), (cx + 80, cy - 210),
                     (cx + 140, cy - 120), (cx + 200, cy - 110), (cx + 200, cy - 30), (cx - 200, cy - 30)], c, 7)
    for wx in (cx - 110, cx + 110):
        ellipse(ctx, wx, cy - 30, 42, 42)
        setc(ctx, CHALK + (0.9 * c,))
        ctx.set_line_width(6)
        ctx.stroke()
    ctext(ctx, 'closed car', cx, cy + 80, 40, c, col=GRN)
    d = smooth(k * 6 - 3.4)
    _tick(ctx, hx + 150, hy - 380, 50, d)
    _tick(ctx, cx + 170, cy - 250, 50, d)
    e = smooth(k * 6 - 4.4)
    ctext(ctx, 'GET INDOORS', 540, 1540, 70, e, col=GRN)


def board_thunder(ctx, t, k):
    ctext(ctx, 'HEAR THUNDER?', 540, 400, 62, smooth(k * 6))
    a = smooth(k * 6 - 0.3)
    # an ear with sound waves arriving
    ex, ey = 260, 760
    pts = [(ex + 60 * math.cos(u) * (1.0 if u < math.pi else 0.8), ey + 100 * math.sin(u))
           for u in [i / 30 * 2 * math.pi * 0.85 - 1.2 for i in range(31)]]
    chalk_line(ctx, pts, a, 7)
    for j in range(3):
        rr = ((t * 120 + j * 60) % 180) + 30
        ctx.arc(ex - 40, ey, rr + 80, -0.5, 0.5)
        setc(ctx, YEL + (0.7 * a * (1 - rr / 210),))
        ctx.set_line_width(5)
        ctx.stroke()
    ctext(ctx, "You're close enough", 680, 720, 46, a, col=YEL)
    ctext(ctx, 'to be struck.', 680, 790, 46, a, col=YEL)
    b = smooth(k * 6 - 2.6)
    # a phone with the Damini alert
    px, py, pw, ph = 380, 960, 320, 520
    chalk_line(ctx, [(px, py), (px + pw, py), (px + pw, py + ph), (px, py + ph), (px, py)], b, 7)
    _zig(ctx, px + pw / 2 - 30, py + 80, px + pw / 2 + 20, py + 260, b, YEL, 9, seed=9)
    ctext(ctx, 'DAMINI', px + pw / 2, py + 340, 56, b, col=YEL)
    ctext(ctx, 'lightning alert', px + pw / 2, py + 410, 36, b)
    ring = b * (0.5 + 0.5 * abs(math.sin(t * 6)))
    for side in (-1, 1):
        chalk_line(ctx, [(px + pw / 2 + side * 200, py + 120), (px + pw / 2 + side * 240, py + 80)], ring, 5, YEL)
    c = smooth(k * 6 - 4.2)
    ctext(ctx, 'Free app · Govt. of India', 540, 1580, 48, c, col=GRN)


def board_crouch(ctx, t, k):
    ctext(ctx, 'CAUGHT OUTSIDE?', 540, 400, 60, smooth(k * 6))
    a = smooth(k * 6 - 0.3)
    items = [(220, 'tree'), (540, 'pole'), (860, 'water')]
    for x, lab in items:
        if lab == 'tree':
            _tree(ctx, x, 900, 0.8, a)
        elif lab == 'pole':
            chalk_line(ctx, [(x, 900), (x, 620)], a, 8)
            chalk_line(ctx, [(x - 60, 650), (x + 60, 650)], a, 6)
        else:
            for j in range(3):
                pts = [(x - 110 + i * 22, 820 + j * 34 + 10 * math.sin(i + t * 3)) for i in range(11)]
                chalk_line(ctx, pts, a, 5, BLU)
        ctext(ctx, lab, x, 960, 40, a)
        _cross(ctx, x, 780, 70, smooth(k * 6 - 1.2))
    ctext(ctx, 'stay away', 540, 1040, 46, smooth(k * 6 - 1.2), col=PNK)
    b = smooth(k * 6 - 2.6)
    bob = 4 * math.sin(t * 3)
    _stick(ctx, 540, 1400 + bob * 0, 2.0, b, YEL, crouch=True)
    chalk_line(ctx, [(300, 1400), (780, 1400)], b, 5)
    ctext(ctx, 'crouch low', 540, 1470, 48, b, col=YEL)
    c = smooth(k * 6 - 3.8)
    ctext(ctx, 'feet together · head down', 540, 1545, 46, c, col=GRN)


scisets.BOARDS.update(ltree=board_tree, tower=board_tower, safe=board_safe, thunder=board_thunder, crouch=board_crouch)


# ------------------------------------------------------------------ phone alert overlay
def damini_card(t0, x=300, y=560, sc=1.0):
    def f(ctx, tl, tg, d):
        a = smooth((tl - t0) / 0.5)
        if a < 0.01:
            return
        ctx.save()
        ctx.identity_matrix()
        ctx.translate(x, y + (1 - a) * 160)
        ctx.scale(sc, sc)
        w, h, rr = 480, 700, 50
        ctx.new_path()
        ctx.arc(rr, rr, rr, math.pi, 1.5 * math.pi)
        ctx.arc(w - rr, rr, rr, 1.5 * math.pi, 0)
        ctx.arc(w - rr, h - rr, rr, 0, 0.5 * math.pi)
        ctx.arc(rr, h - rr, rr, 0.5 * math.pi, math.pi)
        ctx.close_path()
        setc(ctx, (0.08, 0.08, 0.1, a))
        ctx.fill_preserve()
        setc(ctx, (0.3, 0.3, 0.35, a))
        ctx.set_line_width(6)
        ctx.stroke()
        ctx.rectangle(24, 80, w - 48, h - 160)
        ctx.set_source(lin_grad(0, 80, 0, h - 80, [(0, (0.45, 0.12, 0.1, a)), (1, (0.25, 0.06, 0.06, a))]))
        ctx.fill()
        pulse = 0.7 + 0.3 * abs(math.sin(tg * 5))
        draw_bolt(ctx, [(w / 2 + 30, 120), (w / 2 - 30, 230), (w / 2 + 20, 240), (w / 2 - 40, 360)], a * pulse, 0.6, 3)
        for txt, yy, sz, col in (('DAMINI', 430, 64, '#ffe08a'), ('LIGHTNING ALERT', 490, 38, '#ffffff'),
                                 ('Strikes expected nearby', 555, 30, '#f5d0c8'), ('Go indoors now', 605, 36, '#ffffff')):
            scisets._text(ctx, txt, w / 2, yy, sz, col, font='Inter', alpha=a, weight=1)
        ctx.restore()
    return f


def phone_prop(tl, d):
    def p(ctx, hands, s, lw, t):
        hx, hy = hands[1]
        ctx.save()
        ctx.translate(hx, hy - 20 * s)
        ctx.rotate(-0.25)
        ctx.rectangle(-22 * s, -40 * s, 44 * s, 80 * s)
        fill_stroke(ctx, '#1b1d24', 3 * s, LINE)
        ctx.rectangle(-17 * s, -33 * s, 34 * s, 62 * s)
        setc(ctx, '#7fb8ff')
        ctx.fill()
        ctx.restore()
    return p


def dupatta_prop(tl, d):
    def p(ctx, hands, s, lw, t):
        (x0, y0), (x1, y1) = hands
        mx, my = (x0 + x1) / 2, max(y0, y1)
        ctx.rectangle(mx - 60 * s, my - 10 * s, 120 * s, 50 * s)
        fill_stroke(ctx, '#d8336a', lw, LINE)
        ctx.move_to(mx - 60 * s, my + 30 * s)
        ctx.line_to(mx + 60 * s, my + 30 * s)
        setc(ctx, '#f2c14e')
        ctx.set_line_width(6 * s)
        ctx.stroke()
    return p


def drips(x, y, w=160):
    """Water dripping off soaked Pappu."""
    def f(ctx, tl, tg, d):
        r = _rng(5)
        for i in range(10):
            dx, sp, ph = r.uniform(-w, w), r.uniform(300, 500), r.uniform(0, 1)
            yy = ((tg * sp / 400 + ph) % 1.0) * 400
            ellipse(ctx, V(x, tl, d) + dx, V(y, tl, d) + yy, 5, 9)
            setc(ctx, (0.7, 0.85, 1.0, 0.75 * (1 - yy / 400)))
            ctx.fill()
    return f


# ------------------------------------------------------------------ the episode
EP = Episode(
    id='wos25', title='Lightning Never Strikes Twice', subtitle='The Ways of Superstitions · Episode 25',
    nugget='When safety is at stake, follow the tested advice.',
    nugget_sub="Kaalu's Rule #25. When thunder roars, go indoors.",
    source='', tod='dusk', rain=False, seed=25,
    quotes=[("Lightning kills thousands of people in India every year, many of them working in open fields.",
             "NCRB, Accidental Deaths & Suicides in India"),
            ("Damini lightning-alert app: IITM Pune, Ministry of Earth Sciences.",
             "Tall structures are struck many times a year; see NOAA / IMD lightning safety")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu', "[shock]Arre baap re! [scared]Tree! Big tree! Safe!"),
    ('k1', 'kaalu', "[shock]No no no no no!"),
    ('p2', 'pappu', "[sure]Big tree is the safest place! [sure]And lightning never strikes the same place twice!"),
    ('d1', 'dadi', "[upset]And cover the mirrors! Jaldi! Lightning comes for the mirrors!"),
    ('t1', 'tara', "[curious]Three rules. [question]How do we know any of them?"),
    ('k2', 'kaalu', "Lightning loves the tallest thing around. [sure]A lone tree in an open field is a target."),
    ('k3', 'kaalu', "And its current spreads through the ground, to anyone standing underneath. [disappointed]Worst place to be."),
    ('k4', 'kaalu', "[sarcastic]Never strikes twice? [sure]Tall towers get hit many times every year."),
    ('k5', 'kaalu', "[sarcastic]Mirrors? Lightning doesn't care about reflections."),
    ('k6', 'kaalu', "[sure]What actually works: get inside a proper building, or a closed car."),
    ('k7', 'kaalu', "If you can hear thunder, you're close enough to be struck. [sure]And India has a free app, Damini, that warns you when lightning is near."),
    ('k8', 'kaalu', "[sad]Lightning kills thousands of people in India every year. Many of them are farmers, working in open fields."),
    ('k9', 'kaalu', "If you're caught outside, with no building near... stay away from trees, poles and water."),
    ('k10', 'kaalu', "[sure]Crouch low on the balls of your feet, feet together, and keep your head down."),
    ('d2', 'dadi', "[kind]In ordinary rain, a tree keeps you dry. We learned that as children."),
    ('k11', 'kaalu', "Exactly. [sure]Good advice for rain. Deadly advice for lightning."),
    ('k12', 'kaalu', "Lightning is rare in any one spot, so never twice felt true. And shiny mirrors seemed like they'd attract the flash. [kind]Guesses that felt right."),
    ('l1', 'lallan', "[surprised]Arre, Pappu-ji! Come in, come in!"),
    ('p3', 'pappu', "[joy]Damini ji, thank you!"),
    ('k13', 'kaalu', "Kaalu's Rule number twenty-five. When safety is at stake, follow the tested advice."),
    ('k14', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0), tod='dusk')
SEPIA = (1.08, 0.92, 0.7)

# ---- title: storm over the fields, the lone tree, distant flashes
T_FL = strike(2.2, 5.0)
EP.shot('title', dur=7.4, set='fields', storm=1.0, tree=(820, 1230, 0.55), bolt=T_FL, bolt_to=(300, 1180), music='intro',
        cam=move((540, 960, 1.0), (560, 1000, 1.06)), sfx=[(0.0, 'rain7'), (2.2, 'thunder'), (5.0, 'rumble')],
        fx=both(rain_fx(0.6), flash_fx(T_FL, 0.35)))

# ---- cold open: Pappu on his scooter, CRACK, he runs for the lone tree; Kaalu clings on
S1 = strike(1.0, hold=0.45)
EP.shot('scooter', lines=['p1'], pre=1.5, post=0.2, set='fields', storm=1.0, tree=(860, 1240, 0.6), bolt=S1, bolt_to=(160, 1190),
        music='tension', cam=move((540, 1150, 0.95), (540, 1250, 1.05), shake=lambda tl, d: 0.8 if 1.0 < tl < 1.6 else 0),
        sfx=[(0.0, 'scooter'), (1.0, 'thunder'), (1.4, 'screech'), (0.0, 'rain6')],
        fx=both(rain_fx(1.0), flash_fx(S1, 0.55)),
        actors=[Actor('pappu', 'scooter', at=(520, 1500), to=(520, 1700), move=(0, 1.3), moving=lambda tl, d: 1.0 if tl < 1.3 else 0.0,
                      light=0.7, arms='grip', expr=lambda tl, d: 'neutral' if tl < 1.0 else 'shock', sweat=1.0,
                      jump=lambda tl, d: 0.3 if 1.0 < tl < 1.4 else 0, look=(0.5, -0.3)),
                Actor('kaalu', 'sit', at=(520, 1330), to=(520, 1530), move=(0, 1.3), then=None, scale=0.5, eye=1.0, fur_spiky=lambda tl, d: 1.0 if tl > 1.0 else 0.0,
                      mood='alert', look=(0.3, -0.5))])
EP.shot('run', lines=['k1'], pre=0.3, post=0.6, set='fields', storm=1.0, tree=(800, 1330, 0.95),
        cam=fixed(540, 1100, 0.95), sfx=[(0.0, 'footsteps'), (0.0, 'rain4')],
        fx=rain_fx(1.0),
        actors=[Actor('pappu', 'walk', at=(240, 1900), to=(700, 1420), move=(0.0, 2.2), scale=ease(1.0, 0.62, 0.0, 2.2),
                      arms='up', expr='happy', sweat=1.0, look=(0.6, -0.2)),
                Actor('kaalu', 'sit', at=(160, 1800), scale=0.8, eye=1.0, fur_spiky=1.0, mood='alert', look=(0.8, -0.3),
                      paw_raise=0.8)])

# ---- home: Dadi covers the mirrors, Tara worried on the phone, Pappu bursts in soaked
MIRRORS = lambda c1, c2: [('mirror', 220, 900, 1.0, {'cover': c1}), ('mirror', 470, 980, 0.9, {'kind': 'tall', 'cover': c2, 'col': '#2f8f6a'})]
EP.shot('home', lines=['p2'], pre=2.2, post=0.4, set='courtyard', tod='dusk', music='playful', fade=True,
        cam=move((540, 1260, 0.9), (560, 1260, 0.95)), sfx=[(1.6, 'thud'), (0.8, 'rumble')],
        props_back=MIRRORS(ease(0, 1, 0.2, 1.4), 0.0),
        fx=drips(lambda tl, d: lerp(1300, 820, smooth((tl - 1.4) / 0.9)), 1150),
        actors=[Actor('dadi', 'stand', at=(300, 1900), scale=0.97, arms=lambda tl, d: 'up' if tl < 1.4 else 'hips',
                      expr='worried', look=(-0.4, -0.5), turn=-0.2),
                Actor('tara', 'stand', at=(560, 1960), scale=0.95, arms=lambda tl, d: 'chin' if tl < 1.6 else 'cheer',
                      prop=phone_prop, expr=lambda tl, d: 'worried' if tl < 1.6 else 'joy', look=(0.5, 0.0)),
                Actor('pappu', 'walk', at=(1300, 1900), to=(820, 1900), move=(1.4, 2.3), scale=1.0, sweat=1.0,
                      arms=lambda tl, d: 'up' if tl < 2.4 else 'point_up', expr=lambda tl, d: 'shock' if tl < 2.4 else 'proud',
                      look=(-0.4, 0.0), turn=-0.2)])
EP.shot('rules', lines=['d1', 't1'], pre=0.3, post=0.8, set='courtyard', tod='dusk',
        cam=move((480, 1280, 1.0), (500, 1300, 1.05)),
        props_back=MIRRORS(1.0, ease(0, 1, 0.3, 1.6)),
        actors=[Actor('dadi', 'stand', at=(330, 1900), scale=0.97, arms=lambda tl, d: 'up' if tl < 2.0 else 'point_up',
                      expr='tense', look=(0.4, -0.2), turn=0.1),
                Actor('pappu', 'stand', at=(900, 1900), scale=1.0, sweat=0.8, arms='hips', expr='smug', look=(-0.5, 0)),
                Actor('tara', 'stand', at=(620, 1960), scale=0.95, arms='book', book=True,
                      expr=lambda tl, d: 'thinking' if tl < d - 3.0 else 'curious', look=(-0.3, -0.3))])

# ---- Kaalu's Lab
EP.shot('lab_tree', lines=['k2', 'k3'], pre=1.0, post=1.2, board='ltree', k=FILL, flash=0.35, music='playful',
        card='Never shelter under a lone tree', sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_tower', lines=['k4'], pre=0.4, post=1.4, board='tower', k=FILL, card='Lightning DOES strike twice',
        sfx=[(0.5, 'chalk'), (1.5, 'rumble')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_safe', lines=['k5', 'k6'], pre=0.4, post=1.2, board='safe', k=FILL, card='Get indoors',
        sfx=[(0.5, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_thunder', lines=['k7'], pre=0.4, post=1.2, board='thunder', k=FILL, sfx=[(0.5, 'chalk'), (0.2, 'rumble')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- the serious part: a farmer in the field, a Damini alert, he walks to shelter; then what to do with no shelter
EP.shot('farmer', lines=['k8'], pre=0.8, post=2.6, set='fields', storm=0.7, tree=(180, 1260, 0.7), hut_at=(900, 1300, 0.8),
        road=False, tint=(0.9, 0.92, 1.0), music='sad', fade=True, cam=move((540, 1250, 1.0), (560, 1260, 1.06)),
        sfx=[(0.4, 'rumble'), (5.4, 'ping')],
        fx=both(rain_fx(0.3), damini_card(5.4, 50, 1180, 0.55)),
        actors=[Actor('kisan', 'walk', at=(480, 1800), to=(840, 1420), move=(6.0, 9.0), scale=ease(1.0, 0.62, 6.0, 9.0),
                      expr=lambda tl, d: 'worried' if tl < 5.4 else 'tense', arms=lambda tl, d: 'down' if tl < 5.4 else 'give',
                      prop=lambda tl, d: (phone_prop(tl, d) if tl > 5.2 else None), look=lambda tl, d: (0.2, -0.9) if tl < 5.4 else (0.3, 0.3))])
EP.shot('crouch', lines=['k9', 'k10'], pre=0.4, post=1.4, board='crouch', k=FILL, tint=(0.92, 0.94, 1.0),
        card='No shelter? Crouch low, feet together, away from trees · Damini app', sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi folds a dupatta; sepia: dry under a tree in light rain
EP.shot('dadi', lines=['d2'], pre=0.6, post=0.4, set='courtyard', tod='dusk', music='calm', fade=True,
        cam=move((420, 1300, 1.05), (420, 1300, 1.12)), props_back=MIRRORS(1.0, 1.0),
        actors=[Actor('dadi', 'stand', at=(640, 1900), scale=0.97, arms='pray', prop=dupatta_prop, expr='kind', look=(-0.3, 0.2)),
                Actor('kaalu', 'sit', at=(180, 1780), scale=0.75, smile=0.4, look=(0.5, -0.3))])
EP.shot('sepia', lines=['k11'], pre=0.5, post=0.6, set='fields', storm=0.2, tree=(560, 1700, 1.25), road=False, tint=SEPIA,
        cam=fixed(540, 1150, 0.95), fx=rain_fx(0.35, 0.05), sfx=[(0.0, 'rain5')],
        actors=[Actor('tara', 'stand', at=(420, 1900), scale=0.8, arms='cheer', expr='joy', look=(0.3, -0.5)),
                Actor('dadi', 'stand', at=(700, 1880), scale=0.8, arms='relax', expr='happy', look=(-0.3, -0.3))])
EP.shot('uncover', lines=['k12'], pre=0.4, post=0.8, set='courtyard', tod='dusk',
        cam=move((420, 1300, 1.0), (440, 1280, 1.05)), props_back=MIRRORS(ease(1, 0, 1.0, 2.5), ease(1, 0, 3.5, 5.0)),
        actors=[Actor('dadi', 'stand', at=(640, 1900), scale=0.97, arms='up', expr='happy', look=(-0.3, -0.5)),
                Actor('kaalu', 'sit', at=(820, 1780), scale=0.8, smile=0.5, glasses=1.0, look=(-0.6, -0.2))])

# ---- punchline: next storm, Damini pings, Pappu ducks into Lallan's shop; lightning hits the lone tree
EP.shot('alert', dur=4.4, set='fields', storm=1.0, tree=(860, 1240, 0.6), music='finale', fade=True,
        cam=fixed(540, 1250, 1.0), sfx=[(0.0, 'scooter'), (0.9, 'ping'), (1.4, 'screech'), (0.0, 'rain5')],
        fx=both(rain_fx(0.9), damini_card(1.0, 600, 520, 0.8)),
        actors=[Actor('pappu', 'scooter', at=(330, 1500), to=(330, 1700), move=(0, 1.4), moving=lambda tl, d: 1.0 if tl < 1.4 else 0.0,
                      light=0.7, arms='grip', expr=lambda tl, d: 'neutral' if tl < 1.0 else 'shock', look=(0.0, 0.4))])
EP.shot('shop', lines=['l1', 'p3'], pre=1.4, post=0.4, set='lshop', cam=fixed(540, 1150, 0.95),
        sfx=[(0.0, 'footsteps')], fx=both(rain_fx(0.4), drips(lambda tl, d: lerp(-100, 420, smooth(tl / 1.4)), 1150)),
        actors=[Actor('lallan', 'sit', at=(720, 1500), scale=0.9, arms='wave', wave=1.0, expr='happy', look=(-0.5, 0)),
                Actor('pappu', 'walk', at=(-100, 1900), to=(420, 1900), move=(0.0, 1.4), scale=1.0, front=True, sweat=1.0,
                      arms=lambda tl, d: 'pray' if tl > d - 2.4 else 'up', expr=lambda tl, d: 'joy' if tl > d - 2.4 else 'shock',
                      look=(0.0, -0.6), turn=0.1)])
S2 = strike(0.7, 1.15, hold=0.5)
EP.shot('strike', dur=3.2, set='fields', storm=1.0, tree=(560, 1300, 0.85), road=False, bolt=S2,
        cam=move((540, 1050, 0.92), (540, 1050, 0.98), shake=lambda tl, d: 1.0 if 0.7 < tl < 1.5 else 0),
        sfx=[(0.7, 'thunder'), (0.0, 'rain3')], fx=both(rain_fx(1.0), flash_fx(S2, 0.45)))

# ---- Kaalu's Rule: back in the shop, Pappu looks at Kaalu, Kaalu looks at us
EP.shot('end', lines=['k13', 'k14'], pre=1.2, post=3.0, set='lshop', music='wise',
        cam=move((540, 1300, 1.0), (620, 1320, 1.08)), sfx=[(0.4, 'ting'), (0.2, 'rumble')], fx=rain_fx(0.3),
        actors=[Actor('lallan', 'sit', at=(600, 1500), scale=0.9, arms='relax', expr='happy', look=(0.3, 0)),
                Actor('pappu', 'stand', at=(330, 1900), scale=1.0, front=True, arms='hips', expr='sheepish' if False else 'happy',
                      look=(0.8, 0.1), turn=0.2, sweat=0.5),
                Actor('kaalu', 'sit', at=(850, 1640), scale=0.9, front=True, glasses=ease(0, 1, 0.3, 0.8), smile=0.5,
                      look=lambda tl, d: (-0.6, 0.0) if tl < 1.0 else (0.0, 0.0))])
