"""The Ways of Superstitions, Season 3, Episode 24: When the Earth Shook (the serpent under the Earth vs plate tectonics).

Self-contained: new boards (plates, india, slip, seismo), sets ('biscuit' close-up, 'myths' parchment), props (table,
steel plate rack, hanging fan, incense), SFX (rumble, rattle, crack, needle), two non-speaking kids and the new Hindi
words are all registered from this file, so the shared wos/ framework stays untouched.
The script lines live in ep24_lines.py next to this file.
"""
import os, math, importlib.util
import numpy as np
import cairo
from wos.engine import *
from wos import hindi, people, scisets, score
from wos.art import setc, mix, ellipse, fill_stroke, rad_grad, lin_grad, poly, LINE
from wos.scisets import chalk_line, ctext, _text, _rng, _plaster, CHALK
from wos.sets import PROPS, smooth

hindi.WORDS.update({'bhookamp': 'भूकंप', 'puranas': 'पुराणों'})

_here = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('ep24_lines', os.path.join(_here, 'ep24_lines.py'))
_m = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_m)

# ---------------------------------------------------------------- two gully kids for the drill (non-speaking)
people.PEOPLE['kid_a'] = dict(people.TARA, top='#5fae6a', top_shade='#3f8a4a', top_print='#f4efe6', bottom='#6a3a8a',
                              bottom_shade='#4f2a68', ribbon='#f4b400', height=600)
people.PEOPLE['kid_b'] = dict(people.TARA, top='#e07a4a', top_shade='#b85a30', top_print='#e07a4a', bottom='#3a4a6a',
                              bottom_shade='#2a3650', ribbon='#2e86de', height=580)
for _k in ('kid_a', 'kid_b'):
    CAST[_k] = dict(pal=None, kind='human', voice='tara', size=1.26, sub='#ffffff')

# ---------------------------------------------------------------- SFX
_sfx0 = score.Mix.sfx_at


def _sfx(self, t, name):
    r = self.rng
    SR = score.SR
    if name == 'rumble':      # deep ground rumble, about 3 s
        m = int(3.2 * SR); tm = np.arange(m) / SR
        env = np.minimum(1, tm / 0.5) * np.minimum(1, (3.2 - tm) / 1.4) ** 1.5
        s = score.lp(r.standard_normal(m), 90) * 6 + np.sin(2 * np.pi * 38 * tm) * 0.25 * env
        s = s * env * (0.7 + 0.3 * np.sin(2 * np.pi * 6 * tm))
        self.add(self.sfx, t, s, 0.5)
    elif name == 'rattle':    # steel plates and jars clinking
        for k in range(16):
            m = int(0.18 * SR); tm = np.arange(m) / SR
            f = r.uniform(1800, 3600)
            s = (np.sin(2 * np.pi * f * tm) + 0.5 * np.sin(2 * np.pi * f * 2.7 * tm)) * np.exp(-tm * 30)
            self.add(self.sfx, t + k * 0.16 + r.uniform(0, 0.06), s, 0.05 * (1 - k / 22))
    elif name == 'crack':     # a biscuit snapping
        m = int(0.12 * SR); tm = np.arange(m) / SR
        s = r.standard_normal(m) * np.exp(-tm * 45)
        self.add(self.sfx, t, s, 0.22)
    elif name == 'needle':    # pen scratching on a paper drum
        m = int(2.4 * SR); tm = np.arange(m) / SR
        s = score.lp(r.standard_normal(m), 3000) * (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 7 * tm)))
        self.add(self.sfx, t, s * np.minimum(1, (2.4 - tm) / 0.3), 0.04)
    else:
        _sfx0(self, t, name)


score.Mix.sfx_at = _sfx

# ---------------------------------------------------------------- episode
EP = Episode(
    id='wos24', title="Who's Shaking the Plates?", subtitle='The Ways of Superstitions · Episode 24',
    nugget="Rumble, rumble! Under the table, quick!",
    nugget_sub="Kaalu's Rule #24. Earthquake? Drop, Cover, Hold On.",
    source='', tod='morning', rain=False, seed=24,
    quotes=[("The Indian plate moves north into the Eurasian plate at about 4 to 5 cm a year. "
             "That collision built the Himalayas, and it still shakes the region.", "USGS · plate tectonics and the Himalaya"),
            ("During an earthquake: Drop, Cover and Hold On. Stay away from windows and heavy hanging things.",
             "NDMA India · earthquake safety guidelines")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'
EP.lines(_m.LINES)

YEL, BLU, RED, GRN, ORA = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.6, 0.5), (0.6, 0.95, 0.6), (1, 0.75, 0.45)


# ================================================================ props
def table(ctx, x, y, sc, t=0.0, **kw):
    """A sturdy wooden table seen from the front: (x, y) = middle of the floor line."""
    w, h = 400 * sc, 330 * sc
    for dx in (-w / 2 + 14 * sc, w / 2 - 44 * sc):
        ctx.rectangle(x + dx, y - h, 30 * sc, h)
        ctx.set_source(lin_grad(x + dx, 0, x + dx + 30 * sc, 0, [(0, '#8c5a2e'), (1, '#5e3a1e')]))
        ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(4 * sc); ctx.stroke()
    ctx.rectangle(x - w / 2 - 20 * sc, y - h - 40 * sc, w + 40 * sc, 44 * sc)
    ctx.set_source(lin_grad(0, y - h - 40 * sc, 0, y - h, [(0, '#b07a44'), (1, '#7a4e28')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5 * sc); ctx.stroke()
    ctx.rectangle(x - w / 2 + 10 * sc, y - h + 4 * sc, w - 20 * sc, 22 * sc)
    fill_stroke(ctx, '#6e4524', 3 * sc, LINE)


def incense(ctx, x, y, sc, t=0.0, **kw):
    """Agarbatti in a little brass holder with a curl of smoke."""
    ellipse(ctx, x, y, 34 * sc, 12 * sc); fill_stroke(ctx, '#d9a63a', 3, LINE)
    ctx.move_to(x, y - 4); ctx.line_to(x + 18 * sc, y - 170 * sc)
    setc(ctx, '#5a3a24'); ctx.set_line_width(5 * sc); ctx.stroke()
    ellipse(ctx, x + 18 * sc, y - 172 * sc, 5 * sc, 5 * sc); setc(ctx, (1, 0.45, 0.15)); ctx.fill()
    for k in range(3):
        ph = (t * 0.35 + k / 3) % 1
        ctx.move_to(x + 18 * sc, y - 175 * sc)
        pts = [(x + 18 * sc + 30 * sc * math.sin(u * 2.5 + t * 1.5 + k), y - 175 * sc - u * 260 * sc) for u in np.linspace(0, 1, 12)]
        for px, py in pts:
            ctx.line_to(px, py)
        setc(ctx, (0.9, 0.9, 0.92, 0.35 * (1 - ph))); ctx.set_line_width(6 * sc); ctx.stroke()


PROPS['table'] = table
PROPS['incense'] = incense


def quake_fx(Q):
    """fx for the store: a hanging fan swinging and a rack of steel plates jiggling, by quake strength Q(tl, d)."""
    def fx(ctx, tl, tg, d):
        q = V(Q, tl, d)
        # hanging ceiling fan (pendulum swing)
        ang = 0.22 * q * math.sin(tg * 5.2)
        ctx.save(); ctx.translate(860, 330); ctx.rotate(ang)
        ctx.rectangle(-5, 0, 10, 150); fill_stroke(ctx, '#8a8a8a', 3, LINE)
        ellipse(ctx, 0, 160, 34, 16); fill_stroke(ctx, '#9a9184', 3, LINE)
        for sgn in (-1, 1):
            poly(ctx, [(sgn * 20, 150), (sgn * 170, 140), (sgn * 175, 168), (sgn * 20, 172)])
            fill_stroke(ctx, '#c9c2b4', 3, LINE)
        ctx.restore()
        # steel plates standing in a rack on the counter
        for i in range(5):
            jx = q * 7 * math.sin(tg * 41 + i * 1.7)
            jr = q * 0.12 * math.sin(tg * 33 + i * 2.3)
            ctx.save(); ctx.translate(690 + i * 26 + jx, 1250); ctx.rotate(-0.25 + jr)
            ellipse(ctx, 0, 0, 16, 62)
            ctx.set_source(lin_grad(-16, 0, 16, 0, [(0, '#f4f6f8'), (0.5, '#b8c0c8'), (1, '#e8ecef')]))
            ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(3); ctx.stroke()
            ctx.restore()
        ctx.rectangle(670, 1290, 150, 32); fill_stroke(ctx, '#6e4524', 3, LINE)
        if q > 0.3:   # little motion lines on the jars
            for x in (150, 220, 290, 360):
                for sgn in (-1, 1):
                    ctx.move_to(x + sgn * 44, 1230); ctx.line_to(x + sgn * 56, 1270)
            setc(ctx, (0.2, 0.1, 0.05, 0.6 * q)); ctx.set_line_width(4); ctx.stroke()
    return fx


class Dyn(Actor):
    """An actor whose spot can move with a lambda (tl, d) -> (x, y)."""

    def __init__(self, char, pose, at_fn, **kw):
        super().__init__(char, pose, at=(0, 0), **kw)
        self.at_fn = at_fn

    def draw(self, ctx, tl, tg, d, ep):
        self.at = self.at_fn(tl, d)
        super().draw(ctx, tl, tg, d, ep)


# ================================================================ Lab boards
def _circle(ctx, x, y, r, a, col=CHALK, w=6, a0=0.0):
    if a <= 0.01:
        return
    ctx.new_sub_path()
    ctx.arc(x, y, r, a0, a0 + 2 * math.pi * min(a, 1))
    setc(ctx, col[:3] + (0.9 * min(a, 1),)); ctx.set_line_width(w); ctx.stroke()


def board_plates(ctx, t, k):
    ctext(ctx, "EARTH'S CRACKED SHELL", 540, 420, 60, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    cx, cy, R = 540, 820, 270
    _circle(ctx, cx, cy, R, a, BLU, 8)
    b = smooth(k * 5 - 1.0)
    cracks = [[(cx - R, cy - 40), (cx - 160, cy - 80), (cx - 60, cy - 30), (cx + 40, cy - 110), (cx + 150, cy - 60), (cx + R, cy - 90)],
              [(cx - 60, cy - 30), (cx - 90, cy + 90), (cx - 30, cy + 180), (cx - 70, cy + R)],
              [(cx + 150, cy - 60), (cx + 120, cy + 60), (cx + 200, cy + 160), (cx + 180, cy + 200)],
              [(cx + 40, cy - 110), (cx + 20, cy - 200), (cx + 60, cy - R + 4)],
              [(cx - 90, cy + 90), (cx + 120, cy + 60)]]
    for c in cracks:
        chalk_line(ctx, c, b, 7, RED)
    for (lx, ly, lab) in ((cx - 150, cy - 160, 'plate'), (cx + 150, cy - 160, 'plate'), (cx - 170, cy + 60, 'plate'),
                          (cx + 40, cy + 150, 'plate'), (cx + 200, cy + 40, 'plate')):
        ctext(ctx, lab, lx, ly, 30, b, col=YEL)
    # cross-section: plates riding on slowly churning hot rock
    c = smooth(k * 5 - 2.4)
    y0 = 1300
    chalk_line(ctx, [(140, y0), (520, y0)], c, 26, CHALK, 0.8)
    chalk_line(ctx, [(560, y0), (940, y0)], c, 26, CHALK, 0.8)
    ctext(ctx, 'plates', 540, y0 - 40, 40, c)
    for cxx, sgn in ((330, 1), (750, -1)):
        pts = [(cxx + 150 * math.cos(u), y0 + 140 + 80 * math.sin(u)) for u in np.linspace(0, 2 * math.pi * c, 30)]
        chalk_line(ctx, pts, c, 5, ORA, 0.8)
        u = t * 0.8 * sgn
        ax, ay = cxx + 150 * math.cos(u), y0 + 140 + 80 * math.sin(u)
        ellipse(ctx, ax, ay, 9, 9); setc(ctx, ORA + (0.9 * c,)); ctx.fill()
    ctext(ctx, 'hot rock below', 540, y0 + 290, 46, c, col=ORA)
    ctext(ctx, 'moving very, very slowly', 540, y0 + 360, 42, smooth(k * 5 - 3.6), col=YEL)


ASIA = [(60, 560), (1020, 560), (1020, 860), (860, 880), (780, 860), (700, 900), (560, 880), (430, 890), (330, 860),
        (220, 900), (60, 880)]
INDIA = [(-150, -110), (-40, -130), (60, -120), (150, -90), (120, -20), (60, 80), (20, 170), (0, 230), (-30, 170),
         (-80, 60), (-140, -20)]


def board_india(ctx, t, k):
    ctext(ctx, 'INDIA IS ON THE MOVE', 540, 420, 62, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    chalk_line(ctx, ASIA, a, 6, BLU)
    ctext(ctx, 'ASIA', 300, 700, 56, a, col=BLU)
    # north arrow
    chalk_line(ctx, [(940, 1330), (940, 1150)], a, 6); chalk_line(ctx, [(910, 1185), (940, 1150), (970, 1185)], a, 6)
    ctext(ctx, 'N', 940, 1120, 46, a, col=RED)
    # India slides up until it pushes into Asia
    b = smooth(k * 5 - 0.8)
    p = smooth(min(1, max(0, (k - 0.15) / 0.5)))
    ix, iy = 520, lerp(1260, 1015, p)
    chalk_line(ctx, [(ix + x, iy + y) for x, y in INDIA] + [(ix + INDIA[0][0], iy + INDIA[0][1])], b, 7, GRN)
    ctext(ctx, 'INDIA', ix - 10, iy + 30, 46, b, col=GRN)
    if p < 0.98:
        for dx in (-60, 60):
            chalk_line(ctx, [(ix + dx, iy + 280), (ix + dx, iy + 200)], b, 5, YEL)
            chalk_line(ctx, [(ix + dx - 18, iy + 222), (ix + dx, iy + 200), (ix + dx + 18, iy + 222)], b, 5, YEL)
    # the crumple: mountains fold up along the join
    m = smooth((k - 0.55) / 0.3)
    if m > 0.01:
        for i in range(8):
            mx = 360 + i * 45
            hh = (60 + 40 * math.sin(i * 1.7) ** 2) * m
            chalk_line(ctx, [(mx - 30, 880), (mx, 880 - hh), (mx + 30, 880)], 1, 6, CHALK)
            if hh > 50:
                chalk_line(ctx, [(mx - 9, 880 - hh + 18), (mx, 880 - hh), (mx + 9, 880 - hh + 18)], 1, 5, (1, 1, 1))
        ctext(ctx, 'HIMALAYAS', 540, 760 - 40 * m, 52, m, col=YEL)
    # speed: about a fingernail a year
    c = smooth(k * 5 - 1.8)
    fx, fy = 220, 1420
    chalk_line(ctx, [(fx - 30, fy + 60), (fx - 30, fy - 30), (fx - 10, fy - 60), (fx + 10, fy - 60), (fx + 30, fy - 30),
                     (fx + 30, fy + 60)], c, 6, CHALK)
    chalk_line(ctx, [(fx - 22, fy - 20), (fx + 22, fy - 20), (fx + 22, fy - 48), (fx - 22, fy - 48), (fx - 22, fy - 20)], c, 4, (1, 0.8, 0.85))
    ctext(ctx, '~5 cm a year', 560, 1400, 52, c, col=YEL)
    ctext(ctx, '= fingernail speed', 560, 1465, 44, c)
    d = smooth((k - 0.62) / 0.15)
    ctext(ctx, 'Indian plate: north ~5 cm a year', 540, 1600, 44, d, col=GRN)
    ctext(ctx, 'Built the Himalayas', 540, 1665, 50, smooth((k - 0.7) / 0.15), col=YEL)


def board_slip(ctx, t, k):
    ctext(ctx, 'STRESS... THEN SLIP', 540, 420, 62, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    slip = smooth((k - 0.55) / 0.06)
    after = max(0.0, (k - 0.55) / 0.45)
    shake = 10 * math.sin(t * 40) * math.exp(-after * 9) if k > 0.55 else 0
    off = 70 * slip
    fault = [(540, 600), (520, 680), (560, 760), (525, 840), (555, 920), (530, 1000), (545, 1080)]
    left = [(140, 600)] + fault + [(140, 1080), (140, 600)]
    right = [(940, 600 + off)] + [(x, y + off) for x, y in fault] + [(940, 1080 + off), (940, 600 + off)]
    ctx.save(); ctx.translate(shake, 0)
    chalk_line(ctx, left, a, 7, CHALK)
    chalk_line(ctx, right, a, 7, BLU)
    for i in range(4):   # rock texture
        chalk_line(ctx, [(200, 680 + i * 100), (420, 700 + i * 100)], a, 3, CHALK, 0.4)
        chalk_line(ctx, [(640, 690 + i * 100 + off), (880, 670 + i * 100 + off)], a, 3, BLU, 0.4)
    ctx.restore()
    # push arrows
    b = smooth(k * 6 - 1.0)
    chalk_line(ctx, [(330, 1180), (330, 1110)], b, 6, YEL); chalk_line(ctx, [(305, 1135), (330, 1110), (355, 1135)], b, 6, YEL)
    chalk_line(ctx, [(750, 520), (750, 590)], b, 6, YEL); chalk_line(ctx, [(725, 565), (750, 590), (775, 565)], b, 6, YEL)
    # stress meter fills up, then drops on the slip
    st = min(1.0, k / 0.55) if k < 0.55 else max(0.0, 1 - after * 4)
    mx0, my = 180, 1300
    chalk_line(ctx, [(mx0, my), (mx0 + 720, my), (mx0 + 720, my + 60), (mx0, my + 60), (mx0, my)], b, 5)
    if st > 0.01 and b > 0.01:
        ctx.rectangle(mx0 + 6, my + 6, 708 * st, 48)
        setc(ctx, (0.6 + 0.4 * st, 0.95 - 0.55 * st, 0.6 - 0.25 * st, 0.75 * b)); ctx.fill()
    ctext(ctx, 'stress', 540, my - 24, 40, b, col=YEL)
    if slip > 0.01:
        ctext(ctx, 'SNAP!', 760, 560, 80, slip * math.exp(-after * 2) + 0.01, col=RED)
        for i in range(3):   # shake waves
            r_ = 60 + i * 70 + after * 200
            _circle(ctx, 540, 840, r_, slip * max(0, 1 - after * 1.5), RED, 4)
    ctext(ctx, 'that slip = an EARTHQUAKE', 540, 1500, 54, smooth((k - 0.62) / 0.12), col=RED)


def board_seismo(ctx, t, k):
    ctext(ctx, 'THE SEISMOGRAPH', 540, 420, 62, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    # paper strip with a trace drawn by a needle
    y0, x0, x1 = 760, 120, 900
    chalk_line(ctx, [(x0, y0 - 150), (x1, y0 - 150)], a, 4, CHALK, 0.5)
    chalk_line(ctx, [(x0, y0 + 150), (x1, y0 + 150)], a, 4, CHALK, 0.5)
    pr = smooth(k / 0.6)
    n = int(120 * pr)
    pts = []
    for i in range(n):
        u = i / 120
        amp = 6 + 120 * math.exp(-((u - 0.55) / 0.08) ** 2) + 30 * math.exp(-((u - 0.68) / 0.06) ** 2)
        pts.append((x0 + (x1 - x0) * u, y0 + amp * math.sin(i * 2.1) * (1 if i % 2 else -1) * 0.8))
    if len(pts) > 1:
        chalk_line(ctx, pts, 1, 4, RED)
        nx, ny = pts[-1]
        chalk_line(ctx, [(nx, ny), (nx + 60, ny - 200)], a, 6, YEL)
        ellipse(ctx, nx + 60, ny - 200, 14, 14); setc(ctx, YEL + (0.9 * a,)); ctx.fill()
    ctext(ctx, 'magnitude 3.4', 700, 560, 40, smooth((k - 0.4) / 0.1), col=YEL)
    # a network of stations around the globe
    b = smooth((k - 0.45) / 0.15)
    gx, gy, R = 540, 1260, 230
    _circle(ctx, gx, gy, R, b, BLU, 6)
    chalk_line(ctx, [(gx - R, gy), (gx + R, gy)], b, 3, BLU, 0.5)
    for f in (-0.6, 0.6):
        pts = [(gx + R * f * math.cos(u), gy + R * math.sin(u)) for u in np.linspace(-math.pi / 2, math.pi / 2, 20)]
        chalk_line(ctx, pts, b, 3, BLU, 0.5)
    r = _rng(24)
    for i in range(26):
        u, v = r.uniform(0, 2 * math.pi), r.uniform(0.1, 0.95)
        sx, sy = gx + R * v * math.cos(u), gy + R * v * math.sin(u)
        bb = smooth((k - 0.5 - i * 0.01) / 0.08)
        if bb > 0.01:
            poly(ctx, [(sx, sy - 14), (sx - 11, sy + 8), (sx + 11, sy + 8)])
            setc(ctx, GRN + (0.9 * bb,)); ctx.fill()
    ctext(ctx, 'stations all over the world', 540, 1580, 48, smooth((k - 0.6) / 0.12), col=GRN)
    ctext(ctx, 'every quake measured', 540, 1650, 48, smooth((k - 0.7) / 0.12), col=YEL)


scisets.BOARDS.update(plates=board_plates, india=board_india, slip=board_slip, seismo=board_seismo)


# ================================================================ the biscuit close-up (top-down on a steel plate)
def biscuit_set(ctx, t, k=1.0, **kw):
    ctx.rectangle(-500, -800, W + 1000, H + 1600)   # the wooden counter top
    ctx.set_source(lin_grad(0, 0, W, H, [(0, '#c98e52'), (1, '#8a5a30')]))
    ctx.fill()
    setc(ctx, (0, 0, 0, 0.08)); ctx.set_line_width(4)
    for i in range(-10, 30):
        ctx.move_to(-500, i * 90); ctx.curve_to(200, i * 90 + 30, 700, i * 90 - 30, W + 500, i * 90 + 10)
    ctx.stroke()
    # steel thali
    cx, cy = 540, 1150
    ellipse(ctx, cx + 12, cy + 18, 440, 440); setc(ctx, (0, 0, 0, 0.18)); ctx.fill()
    ellipse(ctx, cx, cy, 440, 440)
    ctx.set_source(rad_grad(cx - 120, cy - 160, 40, 520, [(0, '#ffffff'), (0.6, '#c9d0d6'), (1, '#9aa3ab')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(6); ctx.stroke()
    ellipse(ctx, cx, cy, 380, 380); setc(ctx, (0.4, 0.45, 0.5, 0.4)); ctx.set_line_width(4); ctx.stroke()


def _bisc(ctx, x, y, w, h, ang=0.0, lift=0.0, half=None):
    ctx.save(); ctx.translate(x, y - lift); ctx.rotate(ang)
    if lift > 1:
        ctx.save(); ctx.translate(14 + lift * 0.3, 18 + lift * 0.6)
        ctx.rectangle(-w / 2, -h / 2, w, h); setc(ctx, (0, 0, 0, 0.18)); ctx.fill(); ctx.restore()
    if half is None:
        ctx.rectangle(-w / 2, -h / 2, w, h)
    else:   # jagged broken edge on one side
        e = w / 2 * half
        ctx.move_to(-w / 2, -h / 2); ctx.line_to(e, -h / 2)
        for i in range(1, 8):
            ctx.line_to(e + (14 if i % 2 else -8) * half, -h / 2 + h * i / 8)
        ctx.line_to(e, h / 2); ctx.line_to(-w / 2, h / 2); ctx.close_path()
    ctx.set_source(lin_grad(0, -h / 2, 0, h / 2, [(0, '#f2c26b'), (1, '#d79a3e')]))
    ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    for i in range(3):
        for j in range(2):
            ellipse(ctx, -w / 3 + i * w / 3, -h / 4 + j * h / 2, 7, 7); setc(ctx, (0.55, 0.32, 0.12, 0.7)); ctx.fill()
    ctx.restore()


def biscuit_fx(ctx, tl, tg, d):
    """Tara's fingers push two biscuits together: the right one cracks and rides up over the left."""
    p = smooth(min(1, tl / (d * 0.45)))
    crack = smooth((tl - d * 0.45) / 0.35)
    gap = lerp(150, 0, p)
    lx, rx, y = 540 - 170 - gap / 2, 540 + 170 + gap / 2, 1150
    _bisc(ctx, lx, y, 320, 180)
    if crack < 0.01:
        _bisc(ctx, rx, y, 320, 180)
    else:   # left half of the right biscuit rides up and tilts
        _bisc(ctx, rx + 80, y, 160, 180, half=-1)
        _bisc(ctx, rx - 80 - 40 * crack, y, 160, 180, ang=-0.25 * crack, lift=50 * crack, half=1)
        if crack < 0.9:
            for i in range(6):
                a = i / 6 * 2 * math.pi
                ctx.move_to(rx + 30 * math.cos(a), y - 40 + 30 * math.sin(a))
                ctx.line_to(rx + (60 + 60 * crack) * math.cos(a), y - 40 + (60 + 60 * crack) * math.sin(a))
            setc(ctx, (1, 1, 0.8, 0.9 * (1 - crack))); ctx.set_line_width(6); ctx.stroke()
    # Tara's two index fingers pushing in from the sides
    for side, tip in ((-1, lx - 165), (1, rx + 165 if crack < 0.01 else rx + 165)):
        far = tip + side * 400
        ctx.move_to(far, y - 38); ctx.line_to(tip + side * 30, y - 38)
        ctx.curve_to(tip - side * 10, y - 38, tip - side * 10, y + 38, tip + side * 30, y + 38)
        ctx.line_to(far, y + 38); ctx.close_path()
        ctx.set_source(lin_grad(0, y - 40, 0, y + 40, [(0, '#e7b48a'), (1, '#c48a60')]))
        ctx.fill_preserve(); setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
        ellipse(ctx, tip + side * 26, y - 4, 16, 22); setc(ctx, (1, 0.88, 0.85, 0.8)); ctx.fill()
    # labels
    a = smooth((tl - 0.6) / 0.4)
    _text(ctx, 'INDIA', lx, y + 150, 50, (0.15, 0.35, 0.15), font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
    _text(ctx, 'ASIA', rx, y + 150, 50, (0.12, 0.25, 0.5), font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a)
    if crack > 0.3:
        _text(ctx, 'up go the mountains!', 540, 760, 60, (0.6, 0.15, 0.1), font='Kalam', weight=cairo.FONT_WEIGHT_BOLD,
              alpha=smooth((crack - 0.3) / 0.4))


scisets.SETS['biscuit'] = (biscuit_set, None)


# ================================================================ the myths parchment (sepia storybook)
SEPIA, INK = '#efe0bf', (0.36, 0.22, 0.12)


def _ink(ctx, pts, a, w=5, col=INK):
    chalk_line(ctx, pts, a, w, col, 0.9)


def _disc_earth(ctx, x, y, r, a):
    ellipse(ctx, x, y, r, r * 0.32); setc(ctx, (0.55, 0.7, 0.45, 0.6 * a)); ctx.fill()
    ellipse(ctx, x, y, r, r * 0.32); setc(ctx, INK + (0.9 * a,)); ctx.set_line_width(5); ctx.stroke()
    for i in range(5):   # little hills and huts
        hx = x - r * 0.6 + i * r * 0.3
        _ink(ctx, [(hx - 22, y - 4), (hx, y - 36 - 10 * (i % 2)), (hx + 22, y - 4)], a, 4)


def myths_set(ctx, t, k=1.0, **kw):
    ctx.rectangle(-500, -800, W + 1000, H + 1600)
    ctx.set_source(rad_grad(540, 1100, 100, 1300, [(0, '#f6ead0'), (0.8, '#e2c99a'), (1, '#b8955e')]))
    ctx.fill()
    r = _rng(31)
    for _ in range(50):
        x, y = r.uniform(-100, W + 100), r.uniform(200, H)
        ctx.set_source(rad_grad(x, y, 1, r.uniform(40, 160), [(0, (0.45, 0.3, 0.1, 0.05)), (1, (0.45, 0.3, 0.1, 0))]))
        ctx.paint()
    panels = [(650, 'Japan: giant catfish', 0.05), (1000, 'a giant tortoise', 0.22), (1350, 'India: serpent', 0.38)]
    for i, (py, label, t0) in enumerate(panels):
        a = smooth((k - t0) / 0.12)
        if a <= 0.01:
            continue
        ctx.save(); ctx.translate(0, 20 * (1 - a))
        ctx.rectangle(130, py, 820, 320)
        setc(ctx, (1, 0.97, 0.88, 0.6 * a)); ctx.fill_preserve(); setc(ctx, INK + (0.8 * a,)); ctx.set_line_width(5); ctx.stroke()
        cx, cy = 400, py + 170
        if i == 0:   # catfish under the islands
            _disc_earth(ctx, cx, cy - 70, 180, a)
            bend = 10 * math.sin(t * 3)
            ctx.move_to(cx - 200, cy + 60)
            ctx.curve_to(cx - 100, cy + 10 + bend, cx + 100, cy + 10 - bend, cx + 170, cy + 70)
            ctx.curve_to(cx + 100, cy + 130, cx - 100, cy + 120, cx - 200, cy + 60)
            setc(ctx, (0.5, 0.45, 0.4, 0.5 * a)); ctx.fill_preserve(); setc(ctx, INK + (0.9 * a,)); ctx.set_line_width(5); ctx.stroke()
            _ink(ctx, [(cx - 200, cy + 60), (cx - 260, cy + 20), (cx - 250, cy + 100), (cx - 200, cy + 60)], a, 5)
            _ink(ctx, [(cx + 160, cy + 70), (cx + 240, cy + 40 + bend)], a, 3)
            _ink(ctx, [(cx + 160, cy + 76), (cx + 240, cy + 100 - bend)], a, 3)
            ellipse(ctx, cx + 120, cy + 60, 7, 7); setc(ctx, INK + (a,)); ctx.fill()
        elif i == 1:   # tortoise carrying the world
            ellipse(ctx, cx, cy + 50, 190, 80); setc(ctx, (0.45, 0.55, 0.35, 0.5 * a)); ctx.fill_preserve()
            setc(ctx, INK + (0.9 * a,)); ctx.set_line_width(5); ctx.stroke()
            for j in range(4):
                _ink(ctx, [(cx - 120 + j * 80, cy + 10), (cx - 90 + j * 80, cy + 90)], a, 3)
            ellipse(ctx, cx + 230, cy + 60, 45, 32); setc(ctx, (0.45, 0.55, 0.35, 0.5 * a)); ctx.fill_preserve()
            setc(ctx, INK + (0.9 * a,)); ctx.stroke()
            for lx in (-120, 110):
                _ink(ctx, [(cx + lx, cy + 110), (cx + lx, cy + 150)], a, 12)
            _disc_earth(ctx, cx, cy - 70, 170, a)
        else:   # serpent coils beneath the world
            _disc_earth(ctx, cx, cy - 80, 170, a)
            pts = [(cx - 230 + u * 460, cy + 40 + 40 * math.sin(u * 4 * math.pi + t * 2)) for u in np.linspace(0, 1, 40)]
            _ink(ctx, pts, a, 22, (0.35, 0.5, 0.45))
            _ink(ctx, pts, a, 4)
            hx, hy = pts[-1]
            ellipse(ctx, hx + 20, hy - 10, 34, 24); setc(ctx, (0.35, 0.5, 0.45, 0.8 * a)); ctx.fill_preserve()
            setc(ctx, INK + (0.9 * a,)); ctx.set_line_width(4); ctx.stroke()
            ellipse(ctx, hx + 30, hy - 16, 5, 5); setc(ctx, INK + (a,)); ctx.fill()
        _text(ctx, label, 790, py + 185, 40, INK, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD, alpha=a, anchor='c')
        ctx.restore()
    # the science answer
    s = smooth((k - 0.62) / 0.12)
    if s > 0.01:
        ctx.rectangle(130, 1700, 820, 120)
        setc(ctx, (0.85, 0.95, 0.85, 0.85 * s)); ctx.fill_preserve(); setc(ctx, (0.15, 0.4, 0.2, s)); ctx.set_line_width(6); ctx.stroke()
        _text(ctx, 'Science: tectonic plates', 540, 1778, 56, (0.12, 0.38, 0.18), font='Kalam',
              weight=cairo.FONT_WEIGHT_BOLD, alpha=s)


scisets.SETS['myths'] = (myths_set, None)

# ================================================================ shots
FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0))
SHOP = (560, 1700)
TABLE_X = 800

# quake strength in the cold open: builds, holds, fades
Q_OPEN = lambda tl, d: smooth((tl - 0.5) / 0.4) * (1 - smooth((tl - 3.6) / 1.6))


def pappu_duck(tl, d):
    down = smooth((tl - 0.75) / 0.25)
    up = smooth((tl - 1.85) / 0.25)
    return (SHOP[0], SHOP[1] + 780 * down * (1 - up))


# ---- title: a calm lunchtime at the store
EP.shot('title', dur=6.6, set='store', cam=move((540, 1080, 1.0), (540, 1000, 1.1)), music='intro',
        sfx=[(0.3, 'birds')], fx=quake_fx(0.0),
        props_front=[('table', TABLE_X, 1915, 0.85)],
        actors=[Actor('pappu', 'stand', at=SHOP, scale=1.0, arms='relax', expr='happy', look=(0.2, -0.2)),
                Actor('kaalu', 'sit', at=(TABLE_X, 1900), scale=0.55, front=True, eye=0.4, smile=0.3, look=(-0.5, -0.2))])

# ---- cold open: the tremor
EP.shot('quake', lines=['p1', 'k1'], pre=1.7, post=0.8, set='store', music='tension', card='Magnitude 3.4 · No damage',
        cam=FnCam(lambda tl, d: (lerp(540, 690, smooth((tl - (d - 4.0)) / 1.0)), lerp(1080, 1500, smooth((tl - (d - 4.0)) / 1.0)),
                             lerp(1.0, 1.45, smooth((tl - (d - 4.0)) / 1.0))), shake=lambda tl, d: 2.6 * Q_OPEN(tl, d)),
        sfx=[(0.4, 'rumble'), (0.6, 'rattle'), (1.9, 'boing')], fx=quake_fx(Q_OPEN),
        props_front=[('table', TABLE_X, 1915, 0.85)],
        actors=[Dyn('pappu', 'stand', pappu_duck, scale=1.0,
                    arms=lambda tl, d: 'up' if tl < 3.6 else 'shrug',
                    expr=lambda tl, d: 'shock' if tl < 3.8 else 'worried', sweat=1.0, look=(0.2, -0.3),
                    jump=lambda tl, d: 0.25 if 1.9 < tl < 2.3 else 0),
                Actor('kaalu', 'sit', at=(TABLE_X, 1900), scale=0.55, front=True, eye=0.75, smile=0.35, look=(-0.6, -0.3))])

# ---- the belief: incense, Dadi, Tara
EP.shot('serpent', lines=['p2', 'd1', 't1'], pre=0.5, post=0.8, set='store', music='playful',
        cam=move((540, 1250, 1.05), (520, 1290, 1.12)), fx=quake_fx(0.0),
        props_back=[('incense', 470, 1318, 1.0)],
        actors=[Actor('pappu', 'stand', at=SHOP, scale=1.0,
                      arms=lambda tl, d: 'pray' if tl < 2.6 else ('up' if tl < 5.0 else 'hips'),
                      expr=lambda tl, d: 'proud' if tl < 2.6 else ('shock' if tl < 5.0 else 'worried'),
                      eye=lambda tl, d: 0.2 if tl < 1.5 else 1.0, look=(0.0, -0.3)),
                Actor('dadi', 'stand', at=(250, 1930), scale=0.95, front=True, arms='shell', expr='kind', look=(0.6, -0.3), turn=0.3),
                Actor('tara', 'stand', at=(860, 1960), scale=1.0, front=True, arms='book', book=True, expr='curious',
                      look=(-0.7, -0.3), turn=-0.35, tilt=0.06)])

# ---- Kaalu's Lab
EP.shot('lab_plates', lines=['k2'], pre=1.0, post=1.2, board='plates', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_india', lines=['k3', 'k4'], pre=0.4, post=1.6, board='india', k=FILL, sfx=[(0.5, 'chalk'), (6.5, 'rumble')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('biscuit', lines=['t2'], pre=0.6, post=1.0, set='biscuit', music='reveal',
        cam=move((540, 1100, 1.0), (540, 1080, 1.08)), fx=biscuit_fx, sfx=[(2.1, 'crack')])
EP.shot('lab_slip', lines=['k5'], pre=0.6, post=1.2, board='slip', k=FILL, music='playful',
        sfx=[(0.3, 'chalk')], **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_seismo', lines=['k6'], pre=0.4, post=1.4, board='seismo', k=FILL, sfx=[(0.4, 'needle')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi tells it like a bedtime story
EP.shot('dadi', lines=['d2'], pre=0.6, post=0.6, set='courtyard', music='calm', fade=True, tint=(1.02, 0.92, 0.82),
        cam=move((440, 1250, 1.1), (420, 1230, 1.25)),
        props_front=[('charpai', 400, 1500, 1.0)],
        actors=[Actor('dadi', 'sit', at=(400, 1816), scale=1.0, arms='fan', wave=0.5, expr='kind', look=(0.5, -0.1), turn=0.25),
                Actor('tara', 'stand', at=(800, 1880), scale=0.95, arms='chin', expr='curious', look=(-0.8, -0.3), turn=-0.3)])
EP.shot('myths', lines=['k7', 'k8'], pre=0.6, post=1.4, set='myths', k=FILL, music='wise', fade=True,
        cam=move((540, 1150, 1.0), (540, 1130, 1.05)))

# ---- punchline: the drill in the gully
KIDS = [Actor('kid_a', 'sit', at=(420, 1930), scale=0.62, front=True, expr='tense', arms='cover_eyes', look=(0.2, 0.2)),
        Actor('kid_b', 'sit', at=(550, 1935), scale=0.6, front=True, expr='joy', arms='grip', look=(-0.2, 0.1))]
EP.shot('drill', lines=['t3', 'p3', 't4', 'k9'], pre=0.5, post=0.8, set='lane', music='finale', card='Earthquake? Drop · Cover · Hold On',
        cam=move((560, 1380, 1.05), (560, 1420, 1.15)), sfx=[(0.2, 'birds')],
        props_front=[('table', 540, 1960, 1.05)],
        actors=[Actor('tara', 'stand', at=(190, 1760), scale=0.95, arms=lambda tl, d: 'cheer' if tl < 3.0 else 'hips', wave=1.0,
                      expr='joy', look=(0.7, 0.1), turn=0.3),
                Actor('pappu', 'stand', at=(850, 1990), scale=0.92, front=True, arms=lambda tl, d: 'pray' if tl < 4.6 else 'grip',
                      lean=-0.35, expr=lambda tl, d: 'worried' if tl < 4.6 else 'tense', sweat=1.0, look=(-0.6, 0.0), turn=-0.3),
                Actor('kaalu', 'sit', at=(680, 1950), scale=0.55, front=True, eye=0.7, smile=0.5, look=(0.2, -0.2))] + KIDS)

# ---- Kaalu's Rule
EP.shot('end', lines=['k10', 'k11'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
