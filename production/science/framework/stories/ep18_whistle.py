"""The Ways of Superstitions, Season 2, Episode 18: Whistle and the Snakes Will Come (whistling at night calls snakes).

Everything new for this episode (the night roof, three Lab boards, the snake, Pappu's torch and stick, the village
flashback, the nature-documentary phone, the whistle SFX and the new Hindi words) is registered from this file into
the framework's tables at import time, so the shared framework code is untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, voices, hindi, people, score
from wos.scisets import ctext, chalk_line, _rng, rooftop, flash_night, CHALK

# ------------------------------------------------------------------ new Hindi words (said the everyday way)
hindi.WORDS.update({'band': 'बंद', 'raat': 'रात', 'seeti': 'सीटी', 'ko': 'को', 'saanp': 'साँप'})
hindi.EDGE.update({'saanp': 'Saanp'})

# ------------------------------------------------------------------ SFX: Tara's whistle tune, one note, Kaalu's bad whistle
_sfx0 = score.Mix.sfx_at


def _tone(freqs, durs, vib=5.5, depth=0.012, breath=0.05, rng=None):
    out = []
    for f0, du in zip(freqs, durs):
        m = int(du * score.SR)
        tm = np.arange(m) / score.SR
        f = f0 * (1 + depth * np.sin(2 * np.pi * vib * tm))
        s = np.sin(2 * np.pi * np.cumsum(f) / score.SR)
        env = np.minimum(1, tm / 0.03) * np.minimum(1, (du - tm) / 0.05).clip(0)
        if rng is not None:
            s = s + score.lp(rng.standard_normal(m), 6000) * breath
        out.append(s * env)
    return np.concatenate(out)


def _sfx(self, t, name):
    if name == 'whistle_tune':   # a happy little tune, about 2.4 s
        notes = [1318, 1568, 1760, 1568, 1318, 1175, 1318, 1568, 2093]
        durs = [0.22, 0.22, 0.32, 0.18, 0.22, 0.22, 0.26, 0.22, 0.5]
        self.add(self.sfx, t, _tone(notes, durs, rng=self.rng), 0.10)
    elif name == 'whistle_note':   # one cheeky last note, rising
        m = int(0.7 * score.SR); tm = np.arange(m) / score.SR
        f = 1500 + 700 * (tm / 0.7) ** 0.5
        s = np.sin(2 * np.pi * np.cumsum(f) / score.SR) * np.minimum(1, tm / 0.03) * np.minimum(1, (0.7 - tm) / 0.08)
        self.add(self.sfx, t, s + score.lp(self.rng.standard_normal(m), 6000) * 0.04, 0.10)
    elif name == 'whistle_bad':   # Kaalu tries: breathy, wobbly, off-key, cracks at the end
        notes = [880, 1010, 760, 1240, 620]
        durs = [0.3, 0.25, 0.35, 0.18, 0.5]
        s = _tone(notes, durs, vib=9, depth=0.05, breath=0.45, rng=self.rng)
        self.add(self.sfx, t, s, 0.08)
    elif name == 'stomp':   # deep thumps on the ground
        for k in range(4):
            mm = int(0.25 * score.SR); tm = np.arange(mm) / score.SR
            self.add(self.sfx, t + k * 0.45, np.sin(2 * np.pi * (60 + 20 * np.exp(-tm * 20)) * tm) * np.exp(-tm * 14), 0.35)
    elif name == 'hiss':
        m = int(1.0 * score.SR); tm = np.arange(m) / score.SR
        n = score.lp(self.rng.standard_normal(m), 9000) - score.lp(self.rng.standard_normal(m), 3000)
        self.add(self.sfx, t, n * np.sin(np.pi * tm / 1.0) ** 0.5, 0.06)
    else:
        _sfx0(self, t, name)


score.Mix.sfx_at = _sfx

# ------------------------------------------------------------------ the snake (cartoon, friendly)
SNK, SNK_D, SNK_B = '#6f9a3c', '#4c7026', '#e7d98a'


def snake(ctx, x, y, s, t, length=520, face=1, tongue=True, rise=0.0, wig=1.0):
    """A cartoon snake lying on the ground, head at (x, y), body trailing away from the face direction."""
    pts = []
    for i in range(40):
        u = i / 39
        px = x - face * u * length * s
        py = y - rise * (1 - u) ** 2 * 120 * s + math.sin(u * 9 - t * 4 * wig) * 26 * s * min(1, u * 3)
        pts.append((px, py))
    for w, col in ((48, LINE), (40, SNK)):
        ctx.move_to(*pts[-1])
        for p in reversed(pts[:-1]):
            ctx.line_to(*p)
        setc(ctx, col)
        ctx.set_line_width(w * s)
        ctx.set_line_cap(1)
        ctx.set_line_join(1)
        ctx.stroke()
    for i in range(4, 38, 4):   # diamond pattern
        px, py = pts[i]
        ellipse(ctx, px, py, 9 * s, 7 * s)
        setc(ctx, SNK_D)
        ctx.fill()
    # head
    hx, hy = pts[0][0] + face * 18 * s, pts[0][1] - 6 * s
    ellipse(ctx, hx, hy, 44 * s, 30 * s)
    fill_stroke(ctx, SNK, 4 * s, LINE)
    ellipse(ctx, hx + face * 6 * s, hy + 10 * s, 30 * s, 12 * s)
    setc(ctx, SNK_B)
    ctx.fill()
    ellipse(ctx, hx + face * 10 * s, hy - 12 * s, 9 * s, 10 * s)
    fill_stroke(ctx, '#fffbe8', 2.5 * s, LINE)
    ellipse(ctx, hx + face * 12 * s, hy - 11 * s, 3.5 * s, 7 * s)
    setc(ctx, '#151008')
    ctx.fill()
    if tongue and (t * 1.7) % 1 < 0.4:
        tx = hx + face * 44 * s
        ctx.move_to(tx, hy + 4 * s)
        ctx.line_to(tx + face * 26 * s, hy + 4 * s)
        ctx.line_to(tx + face * 36 * s, hy - 4 * s)
        ctx.move_to(tx + face * 26 * s, hy + 4 * s)
        ctx.line_to(tx + face * 36 * s, hy + 12 * s)
        setc(ctx, '#d23a3a')
        ctx.set_line_width(3.5 * s)
        ctx.stroke()


def notes_fx(x, y, t0, t1, col=(1, 0.95, 0.7)):
    """Little music notes floating up from a whistler's mouth between t0 and t1."""
    def f(ctx, tl, tg, d):
        if not (t0 <= tl <= t1 + 1.2):
            return
        for k in range(6):
            born = t0 + k * (t1 - t0) / 6
            age = tl - born
            if age < 0 or age > 1.4:
                continue
            a = (1 - age / 1.4) * min(1, age / 0.15)
            nx = x + age * 120 + 30 * math.sin(age * 5 + k)
            ny = y - age * 220
            ellipse(ctx, nx, ny, 16, 12)
            setc(ctx, col + (a,))
            ctx.fill()
            ctx.move_to(nx + 14, ny)
            ctx.line_to(nx + 14, ny - 56)
            ctx.line_to(nx + 36, ny - 44)
            ctx.set_line_width(5)
            ctx.stroke()
    return f


def both(*fs):
    def f(ctx, tl, tg, d):
        for g in fs:
            g(ctx, tl, tg, d)
    return f


# ------------------------------------------------------------------ props for Pappu: torch + lathi, and the phone
def torch_prop(angle):
    """Pappu: a long stick in one hand, a torch in the other with a sweeping beam. angle(tl) in radians."""
    def make(tl, d):
        a = angle(tl, d)

        def p(ctx, hands, s, lw, t):
            sx, sy = hands[0]   # the lathi
            ctx.move_to(sx - 20 * s, sy + 160 * s)
            ctx.line_to(sx + 30 * s, sy - 420 * s)
            setc(ctx, LINE)
            ctx.set_line_width(16 * s)
            ctx.stroke_preserve()
            setc(ctx, '#9a6a3a')
            ctx.set_line_width(10 * s)
            ctx.stroke()
            hx, hy = hands[1]   # the torch and its beam
            ex, ey = hx + math.cos(a) * 60 * s, hy + math.sin(a) * 60 * s
            L, wdt = 1100 * s, 0.22
            ctx.move_to(ex, ey)
            ctx.line_to(ex + math.cos(a - wdt) * L, ey + math.sin(a - wdt) * L)
            ctx.line_to(ex + math.cos(a + wdt) * L, ey + math.sin(a + wdt) * L)
            ctx.close_path()
            ctx.set_source(rad_grad(ex, ey, 10, L, [(0, (1, 0.97, 0.7, 0.55)), (1, (1, 0.95, 0.6, 0.0))]))
            ctx.fill()
            ctx.move_to(hx, hy)
            ctx.line_to(ex, ey)
            setc(ctx, LINE)
            ctx.set_line_width(24 * s)
            ctx.stroke_preserve()
            setc(ctx, '#c23a2a')
            ctx.set_line_width(17 * s)
            ctx.stroke()
            ellipse(ctx, ex, ey, 12 * s, 12 * s)
            setc(ctx, '#fff6c8')
            ctx.fill()
        return p
    return make


def phone_prop(tl, d):
    def p(ctx, hands, s, lw, t):
        hx, hy = hands[1]
        ctx.rectangle(hx - 40 * s, hy - 120 * s, 80 * s, 140 * s)
        fill_stroke(ctx, '#1d1f26', 3 * s, LINE)
        ctx.rectangle(hx - 32 * s, hy - 110 * s, 64 * s, 118 * s)
        setc(ctx, (0.5, 0.8, 0.6, 0.9))
        ctx.fill()
    return p


def phone_card(t0, scream_t):
    """Full-screen phone: a nature documentary with a snake gliding across (what made Pappu scream)."""
    def f(ctx, tl, tg, d):
        a = smooth((tl - t0) / 0.5)
        if a < 0.01:
            return
        ctx.save()
        ctx.identity_matrix()
        x, y, w, h = 250, 420 + (1 - a) * 200, 580, 900
        rr = 56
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
        ctx.rectangle(x + 24, y + 80, w - 48, h - 160)
        ctx.save()
        ctx.clip_preserve()
        ctx.set_source(lin_grad(0, y + 80, 0, y + h - 80, [(0, '#3f6a34'), (1, '#24401f')]))
        ctx.fill()
        for k in range(9):   # grass blades
            gx = x + 40 + k * 62
            ctx.move_to(gx, y + h - 80)
            ctx.curve_to(gx + 10, y + h - 200, gx - 20, y + h - 280, gx + 14, y + h - 340 - (k % 3) * 40)
            setc(ctx, (0.45, 0.7, 0.35, a))
            ctx.set_line_width(10)
            ctx.stroke()
        k = smooth((tl - t0 - 0.2) / 2.4)
        snake(ctx, lerp(x + w + 60, x + w * 0.62, k), y + h * 0.56, 1.25, tg, length=560, face=-1, rise=0.6)
        ctx.restore()
        scisets._text(ctx, 'WILD INDIA', x + w / 2, y + 140, 46, '#ffe08a', font='Inter', alpha=a, weight=1)
        scisets._text(ctx, 'Snakes of the night', x + w / 2, y + 190, 32, '#ffffff', font='Inter', alpha=a, weight=1)
        ellipse(ctx, x + w - 70, y + 135, 10, 10)   # REC-style "live" dot, blinking
        setc(ctx, (0.9, 0.2, 0.2, a * (0.4 + 0.6 * ((tg * 2) % 1 < 0.5))))
        ctx.fill()
        if tl > scream_t:   # the scream shakes the phone
            ctx.restore()
            return
        ctx.restore()
    return f


# ------------------------------------------------------------------ sets: the night roof, the village at night
scisets.SETS['roofnight'] = (lambda ctx, t, **kw: rooftop(ctx, t, tod='night', **kw), None)


def hut(ctx, x, y, s, lit=1.0):
    ctx.rectangle(x - 150 * s, y - 220 * s, 300 * s, 220 * s)
    setc(ctx, '#1b1a1e')
    ctx.fill()
    poly(ctx, [(x - 190 * s, y - 200 * s), (x, y - 360 * s), (x + 190 * s, y - 200 * s)])
    setc(ctx, '#121115')
    ctx.fill()
    if lit > 0.01:
        ctx.rectangle(x - 40 * s, y - 150 * s, 70 * s, 60 * s)
        setc(ctx, (1, 0.78, 0.4, 0.9 * lit))
        ctx.fill()
        ctx.set_source(rad_grad(x, y - 120 * s, 5, 220 * s, [(0, (1, 0.75, 0.35, 0.3 * lit)), (1, (1, 0.7, 0.3, 0))]))
        ctx.arc(x, y - 120 * s, 220 * s, 0, 2 * math.pi)
        ctx.fill()


def thief(ctx, x, y, s, hand=0.0):
    setc(ctx, (0.03, 0.03, 0.04, 1))
    ellipse(ctx, x, y - 330 * s, 40 * s, 44 * s)
    ctx.fill()
    poly(ctx, [(x - 60 * s, y - 290 * s), (x + 60 * s, y - 290 * s), (x + 70 * s, y - 100 * s), (x - 70 * s, y - 100 * s)])
    ctx.fill()
    ctx.rectangle(x - 50 * s, y - 110 * s, 34 * s, 110 * s)
    ctx.rectangle(x + 16 * s, y - 110 * s, 34 * s, 110 * s)
    ctx.fill()
    ctx.move_to(x + 50 * s, y - 270 * s)   # hand raised to the mouth: the whistle signal
    ctx.line_to(x + 40 * s * (1 - hand) + 20 * s * hand, y - 200 * s - 120 * s * hand)
    ctx.set_line_width(26 * s)
    ctx.set_line_cap(1)
    ctx.stroke()


def village(ctx, t, sepia=1.0, rats=0.0, **kw):
    flash_night(ctx, t, eyes=0.0, traveller=0.0)
    hut(ctx, 230, 1240, 1.15)
    hut(ctx, 860, 1200, 0.9, lit=0.6)
    hut(ctx, 560, 1110, 0.55, lit=0.8)


scisets.SETS['village'] = (village, None)

# ------------------------------------------------------------------ Kaalu's Lab boards
YEL, BLU, PNK, GRN = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.6, 0.6), (0.6, 0.95, 0.6)


def _chalk_snake_head(ctx, cx, cy, r, a):
    """Side view: rounded snake head facing right, eye, mouth line, jaw."""
    top = [(cx - r * 1.4, cy - r * 0.35), (cx - r * 0.6, cy - r * 0.6), (cx + r * 0.3, cy - r * 0.62),
           (cx + r * 1.0, cy - r * 0.4), (cx + r * 1.3, cy - r * 0.05)]
    bot = [(cx + r * 1.3, cy - r * 0.05), (cx + r * 1.0, cy + r * 0.3), (cx + r * 0.2, cy + r * 0.45),
           (cx - r * 0.6, cy + r * 0.5), (cx - r * 1.4, cy + r * 0.45)]
    chalk_line(ctx, top, a, 7)
    chalk_line(ctx, bot, a, 7)
    chalk_line(ctx, [(cx - r * 0.1, cy + r * 0.08), (cx + r * 1.2, cy + r * 0.02)], a, 5)   # mouth
    ellipse(ctx, cx + r * 0.55, cy - r * 0.28, r * 0.11, r * 0.12)
    setc(ctx, CHALK + (0.9 * a,))
    ctx.fill()
    for i in range(2):   # forked tongue
        chalk_line(ctx, [(cx + r * 1.3, cy), (cx + r * 1.6, cy), (cx + r * 1.75, cy + (-1) ** i * r * 0.12)], a, 4, PNK)


def board_noears(ctx, t, k):
    ctext(ctx, 'WHERE ARE THE EARS?', 540, 420, 58, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    cx, cy, r = 470, 820, 230
    _chalk_snake_head(ctx, cx, cy, r, a)
    b = smooth(k * 6 - 1.2)
    q = 1 + 0.08 * math.sin(t * 6)
    ctext(ctx, '?', cx - r * 0.55, cy - r * 0.95, int(170 * q), b, col=YEL)
    ctext(ctx, 'no outer ears', 540, 1130, 52, b, col=YEL)
    c = smooth(k * 6 - 2.2)
    ctext(ctx, 'no eardrums', 540, 1210, 52, c, col=PNK)
    d = smooth(k * 6 - 3.2)
    # jawbone glows blue, wavy ground lines below
    chalk_line(ctx, [(cx - r * 1.4, cy + r * 0.45), (cx - r * 0.6, cy + r * 0.5), (cx + r * 0.2, cy + r * 0.45)], d, 10, BLU)
    for j in range(3):
        yy = 1330 + j * 50
        pts = [(140 + i * 20, yy + 14 * math.sin(i * 0.5 - t * 5 + j)) for i in range(41)]
        chalk_line(ctx, pts, d * (0.9 - j * 0.2), 5, BLU)
    ctext(ctx, 'jawbone + inner ear', 760, 1090 - 40, 40, d, col=BLU)
    e = smooth(k * 6 - 4.2)
    ctext(ctx, 'Feels vibrations', 540, 1560, 56, e, col=GRN)


def board_waves(ctx, t, k):
    ctext(ctx, 'WHISTLE vs FOOTSTEPS', 540, 420, 56, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    gy = 1300
    chalk_line(ctx, [(80, gy), (1000, gy)], a, 6)   # the ground
    # chalk snake lying on the ground, head on the left
    pts = [(260 + i * 14, gy - 26 - 16 * math.sin(i * 0.35)) for i in range(40)]
    chalk_line(ctx, pts, a, 9, GRN)
    ellipse(ctx, 230, gy - 34, 40, 24)
    setc(ctx, GRN + (0.9 * a,))
    ctx.set_line_width(6)
    ctx.stroke()
    # whistle: tall, spiky, fast wave flying OVER the snake
    b = smooth(k * 6 - 1.3)
    ph = t * 9
    pts = [(1000 - i * 11, 760 + 60 * math.sin(i * 0.9 + ph)) for i in range(int(80 * b) + 1)]
    if len(pts) > 1:
        chalk_line(ctx, pts, b, 5, YEL)
    ctext(ctx, 'WHISTLE: high & thin', 560, 640, 46, b, col=YEL)
    ctext(ctx, 'flies right over', 560, 880, 38, b, col=YEL)
    # footsteps: deep slow wave rolling through the ground, up into the jaw
    c = smooth(k * 6 - 2.6)
    pts = [(1000 - i * 10, gy + 60 + 34 * math.sin(i * 0.12 + t * 3)) for i in range(int(80 * c) + 1)]
    if len(pts) > 1:
        chalk_line(ctx, pts, c, 8, BLU)
    for j in range(3):   # stomp marks
        fx = 860 + j * 40
        ellipse(ctx, fx, gy - 12, 22, 10)
        setc(ctx, BLU + (0.9 * c,))
        ctx.fill()
    ctext(ctx, 'FOOTSTEPS: deep rumble', 560, 1470, 46, c, col=BLU)
    d = smooth(k * 6 - 3.6)
    pulse = 0.5 + 0.5 * math.sin(t * 8)
    chalk_line(ctx, [(230, gy + 50), (230, gy - 10)], d, 8, BLU)
    ellipse(ctx, 230, gy - 34, 54 + 10 * pulse, 34 + 6 * pulse)
    setc(ctx, BLU + (0.5 * d * pulse,))
    ctx.set_line_width(5)
    ctx.stroke()
    ctext(ctx, 'felt!', 230, 1180, 50, d, col=GRN)


def board_freq(ctx, t, k):
    ctext(ctx, 'WHO HEARS WHAT?', 540, 420, 58, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    x0, x1, y = 110, 970, 1000

    def X(hz):   # log scale 20 Hz .. 5000 Hz
        return x0 + (x1 - x0) * (math.log10(hz) - math.log10(20)) / (math.log10(5000) - math.log10(20))
    chalk_line(ctx, [(x0, y), (x1, y)], a, 6)
    for hz, lab in ((20, '20'), (100, '100'), (1000, '1,000'), (5000, '5,000 Hz')):
        chalk_line(ctx, [(X(hz), y - 16), (X(hz), y + 16)], a, 5)
        ctext(ctx, lab, X(hz), y + 70, 36, a)
    ctext(ctx, 'LOW', x0 + 40, y - 300, 40, a)
    ctext(ctx, 'HIGH', x1 - 50, y - 300, 40, a)
    b = smooth(k * 6 - 1.4)
    ctx.rectangle(X(50), y - 140, (X(1000) - X(50)) * b, 90)   # snake band, brightest 80-160 Hz
    setc(ctx, GRN + (0.25 * b,))
    ctx.fill()
    ctx.rectangle(X(80), y - 160, (X(160) - X(80)) * b, 130)
    setc(ctx, GRN + (0.7 * b,))
    ctx.fill()
    ctext(ctx, 'SNAKE hears best', X(120), y - 210, 40, b, col=GRN)
    ctext(ctx, '~80-160 Hz', X(120), 1200, 44, b, col=GRN)
    c = smooth(k * 6 - 2.6)
    ctx.rectangle(X(1000), y - 140, (X(3000) - X(1000)) * c, 90)
    setc(ctx, YEL + (0.7 * c,))
    ctx.fill()
    ctext(ctx, 'WHISTLE', X(1700), y - 210, 42, c, col=YEL)
    ctext(ctx, '~1,000-3,000 Hz', X(1600), 1200, 40, c, col=YEL)
    d = smooth(k * 6 - 3.8)
    ctext(ctx, "Tara's concert", 540, 1380, 52, d, col=PNK)
    ctext(ctx, '≈ silence for a snake', 540, 1460, 52, d, col=PNK)


scisets.BOARDS.update(noears=board_noears, waves=board_waves, freq=board_freq)


# ------------------------------------------------------------------ flashback fx
def village_fx(ctx, tl, tg, d):
    """A thief whistles a signal from behind the near hut; a second one answers from the far field."""
    thief(ctx, 470, 1600, 1.0, hand=smooth((tl - 0.8) / 0.5))
    thief(ctx, 930, 1420, 0.6, hand=smooth((tl - 2.6) / 0.5))
    notes_fx(510, 1270, 1.2, 2.4, col=(1, 0.9, 0.6))(ctx, tl, tg, d)
    notes_fx(950, 1220, 3.0, 4.0, col=(1, 0.9, 0.6))(ctx, tl, tg, d)


def rats_fx(ctx, tl, tg, d):
    """A rat scurries toward the hut's lit door; a snake follows the rat, not the noise."""
    rx = lerp(1100, 330, smooth((tl - 0.3) / 3.0))
    ellipse(ctx, rx, 1560, 34, 18)
    setc(ctx, '#2a2420')
    ctx.fill()
    ellipse(ctx, rx - 30, 1548, 14, 12)
    ctx.fill()
    ctx.move_to(rx + 32, 1560)
    ctx.curve_to(rx + 60, 1540, rx + 80, 1575, rx + 100, 1555)
    ctx.set_line_width(4)
    ctx.stroke()
    sx = lerp(1500, 620, smooth((tl - 1.6) / 3.6))
    snake(ctx, sx, 1640, 1.0, tg, length=500, face=-1)


# ------------------------------------------------------------------ the episode
EP = Episode(
    id='wos18', title='Whistle and the Snakes Will Come', subtitle='The Ways of Superstitions · Episode 18',
    nugget="Wheee! Snakes don't have ears like yours.",
    nugget_sub="Kaalu's Rule #18. Snakes feel the ground, they don't hear your whistle.",
    source='', tod='night', rain=False, seed=18,
    quotes=[("Snakes have no outer ears or eardrums; they sense vibrations through the jaw and inner ear, best at about 80-160 Hz.",
             "Christensen et al., J. Exp. Biol. 2012 (royal python hearing)"),
            ("A human whistle is roughly 1,000-3,000 Hz, far above a snake's best hearing.", "Acoustics of human whistling")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu', "[shock]Arre! Band karo, band karo! [scared]Raat ko seeti? The snakes will come!"),
    ('p2', 'pappu', "[scared]Whistle at night and snakes come! [sure]Even ghosts!"),
    ('k1', 'kaalu', "[sarcastic]Chacha. That's me in your torch. [neutral]Still a cat."),
    ('t1', 'tara', "[curious]Okay, but how do we know? [question]How would a snake even hear it?"),
    ('k2', 'kaalu', "Snakes have no outer ears. [surprised]No eardrums either!"),
    ('k3', 'kaalu', "They pick up deep rumbles and vibrations, through the ground and their jawbone."),
    ('k4', 'kaalu', "A whistle is high and thin. Way above what they hear best."),
    ('k5', 'kaalu', "Footsteps, though? Those they feel. [sure]That's why stomping on a night path helps snakes get out of your way."),
    ('k6', 'kaalu', "[sarcastic]So to a snake, Tara's concert... is mostly silence."),
    ('d1', 'dadi', "[kind]Arre beta, at night a whistle in the dark could be a signal. Thieves calling each other... or someone in trouble."),
    ('d2', 'dadi', "Quiet nights were safer nights."),
    ('k7', 'kaalu', "And snakes really did come into village homes at night... looking for rats."),
    ('k8', 'kaalu', "So night noises and snakes got tied together. [sad]The fear was real. [sure]The link wasn't."),
    ('t2', 'tara', "[joy]See? Nothing came."),
    ('p3', 'pappu', "[scared]Saanp! Snake! Snake!"),
    ('t3', 'tara', "[sarcastic]It's TV, Chacha."),
    ('k9', 'kaalu', "Kaalu's Rule number eighteen. Ask how it would even work."),
    ('k10', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0), tod='dusk')
NIGHT = (0.86, 0.9, 1.08)
SEPIA = (1.08, 0.9, 0.68)
TARA_MOUTH = (330, 1440)

# ---- title: night roof, Tara whistles, very pleased
EP.shot('title', dur=6.6, set='roofnight', tod='night', tint=NIGHT, cam=move((540, 900, 0.95), (540, 860, 1.05)), music='intro',
        actors=[Actor('tara', 'stand', at=(330, 1960), scale=0.95, arms='hips', expr='proud', talk=False, look=(0.3, -0.5), turn=0.2),
                Actor('kaalu', 'sit', at=(880, 1760), scale=0.8, eye=0.6, smile=0.3, look=(-0.5, -0.4))])

# ---- cold open: Tara whistles; Pappu bursts up the stairs with a torch and a lathi
EP.shot('whistle', lines=['p1'], pre=3.0, post=1.4, set='roofnight', tod='night', tint=NIGHT, music='playful',
        cam=move((540, 1160, 0.92), (560, 1220, 1.0), shake=lambda tl, d: 0.6 if 2.7 < tl < 3.3 else 0),
        sfx=[(0.2, 'whistle_tune'), (2.8, 'footsteps'), (2.9, 'boing'), (-1.1, 'whistle_note')],
        fx=notes_fx(*TARA_MOUTH, 0.2, 2.5),
        actors=[Actor('tara', 'stand', at=(330, 1960), scale=0.95, talk=False,
                      arms=lambda tl, d: 'hips' if tl < 2.9 or tl > d - 1.3 else 'shrug',
                      expr=lambda tl, d: 'proud' if tl < 2.9 else ('smug' if tl > d - 1.3 else 'shock'),
                      look=(0.5, -0.3), turn=0.2),
                Actor('pappu', 'walk', at=(1250, 1900), to=(760, 1900), move=(2.6, 3.2), then='stand', scale=1.0,
                      arms='grip', prop=torch_prop(lambda tl, d: math.pi + 0.15 * math.sin(tl * 3)),
                      expr='shock', sweat=1.0, look=(-0.6, -0.1), turn=-0.2),
                Actor('kaalu', 'sit', at=(900, 1760), scale=0.8, eye=0.7, smile=0.4, look=(-0.6, -0.2))])
# the line ends with one more cheeky note (sfx time is relative to shot start; handled below via negative-free schedule)
EP.shots[-1].sfx = [(0.2, 'whistle_tune'), (2.8, 'footsteps'), (2.9, 'boing')]

# ---- the belief: Pappu sweeps the torch into every corner; Kaalu sits in the beam, unimpressed
EP.shot('torch', lines=['p2', 'k1', 't1'], pre=0.9, post=0.8, set='roofnight', tod='night', tint=(0.7, 0.75, 0.95),
        music='tension', cam=move((560, 1240, 1.0), (580, 1260, 1.06)), sfx=[(0.1, 'whistle_note')],
        fx=notes_fx(*TARA_MOUTH, 0.1, 0.6),
        actors=[Actor('pappu', 'stand', at=(720, 1900), scale=1.0, arms='grip',
                      prop=torch_prop(lambda tl, d: math.pi * 0.62 + 0.9 * math.sin(tl * 1.3) if tl < 4.2 else math.pi * 0.08),
                      expr=lambda tl, d: 'worried' if tl < 4.2 else 'tense', sweat=0.8, look=(-0.4, 0.2), turn=-0.15,
                      shake=lambda tl, d: 0.3 if tl < 4.2 else 0),
                Actor('tara', 'stand', at=(330, 1960), scale=0.95, arms=lambda tl, d: 'hips' if tl < d - 4 else 'book',
                      book=lambda tl, d: tl >= d - 4, expr=lambda tl, d: 'smug' if tl < d - 4 else 'curious', look=(0.6, -0.3), turn=0.2),
                Actor('kaalu', 'sit', at=(1000, 1760), scale=0.8, eye=0.55, smile=0.1, look=(-0.7, 0.0))])

# ---- Kaalu's Lab
EP.shot('lab_ears', lines=['k2', 'k3'], pre=1.0, post=1.2, board='noears', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_waves', lines=['k4', 'k5'], pre=0.4, post=1.2, board='waves', k=FILL, sfx=[(0.5, 'chalk'), (0.9, 'whistle_note'), (3.6, 'stomp')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_freq', lines=['k6'], pre=0.4, post=1.4, board='freq', k=FILL, sfx=[(0.5, 'chalk')],
        card='Snakes: no outer ears · Feel vibrations · Whistle ≈ silence to them',
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi on the charpai, then the old village at night
EP.shot('dadi', lines=['d1'], pre=0.6, post=0.4, set='courtyard', tod='night', tint=(0.75, 0.78, 0.98), music='calm', fade=True,
        cam=move((440, 1250, 1.1), (400, 1230, 1.25)),
        props_front=[('charpai', 400, 1500, 1.0)],
        actors=[Actor('dadi', 'sit', at=(400, 1816), scale=1.0, arms='give', expr='kind', look=(0.5, -0.1), turn=0.25),
                Actor('tara', 'stand', at=(800, 1880), scale=0.95, arms='book', book=True, expr='curious', look=(-0.8, -0.3), turn=-0.3)])
EP.shot('thieves', lines=['d2'], pre=0.8, post=2.6, set='village', tint=SEPIA, music='sad', fade=True,
        cam=move((540, 1150, 1.0), (560, 1200, 1.08)), sfx=[(1.2, 'whistle_note'), (3.0, 'whistle_note')], fx=village_fx)
EP.shot('rats', lines=['k7', 'k8'], pre=0.4, post=0.8, set='village', tint=SEPIA,
        card='Real night risks: thieves, rats, and snakes hunting rats',
        cam=move((620, 1250, 1.05), (520, 1300, 1.12)), sfx=[(1.8, 'hiss')], fx=rats_fx)

# ---- punchline: Tara whistles, nothing comes... then a snake on Pappu's phone
EP.shot('nothing', lines=['t2'], pre=2.6, post=0.4, set='roofnight', tod='night', tint=NIGHT, music='playful',
        cam=fixed(540, 1220, 0.95), sfx=[(0.2, 'whistle_tune')], fx=notes_fx(*TARA_MOUTH, 0.2, 2.4),
        actors=[Actor('tara', 'stand', at=(330, 1960), scale=0.95, arms=lambda tl, d: 'hips' if tl < 2.6 else 'shrug',
                      expr='proud', look=(0.4, -0.2), turn=0.2, talk=lambda tl, d: tl > 2.6),
                Actor('pappu', 'stand', at=(780, 1890), scale=1.0, arms='book', prop=phone_prop, expr='curious', look=(0.0, 0.6),
                      turn=-0.15),
                Actor('kaalu', 'sit', at=(980, 1770), scale=0.75, eye=0.6, smile=0.4, look=(-0.6, -0.1))])
EP.shot('tv', lines=['p3', 't3'], pre=0.4, post=0.6, set='roofnight', tod='night', tint=NIGHT, music='finale',
        cam=move((620, 1260, 0.98), (620, 1260, 1.02), shake=lambda tl, d: 0.8 if 2.4 < tl < 3.6 else 0),
        sfx=[(0.5, 'hiss'), (2.4, 'boing')],
        fx=lambda ctx, tl, tg, d: phone_card(0.0, 2.4)(ctx, tl, tg, d) if tl < 2.4 else None,
        actors=[Actor('pappu', 'stand', at=(780, 1890), scale=1.0, arms='up', expr='shock', sweat=1.0,
                      jump=lambda tl, d: 0.5 if 2.4 < tl < 2.9 else 0, look=(-0.2, -0.4), turn=-0.15),
                Actor('tara', 'stand', at=(330, 1960), scale=0.95, arms='hips', expr='smug', look=(0.6, -0.3), turn=0.2),
                Actor('kaalu', 'sit', at=(980, 1770), scale=0.75, eye=0.5, smile=0.5, look=(-0.6, -0.2))])
EP.shot('kwhistle', dur=3.2, set='roofnight', tod='night', tint=NIGHT,
        cam=move((760, 1500, 1.25), (800, 1540, 1.4)), sfx=[(0.4, 'whistle_bad')],
        fx=notes_fx(1010, 1620, 0.4, 1.8, col=(0.8, 0.8, 0.8)),
        actors=[Actor('pappu', 'stand', at=(700, 1890), scale=1.0, arms='cover_eyes', expr='tense', look=(0.6, 0.3)),
                Actor('kaalu', 'sit', at=(980, 1770), scale=0.75, eye=0.4, smile=0.6, look=(0.2, -0.6), tilt=0.15)])

# ---- Kaalu's Rule
EP.shot('end', lines=['k9', 'k10'], pre=0.8, post=3.0, set='roofnight', tod='night', tint=(0.85, 0.88, 1.0), music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
