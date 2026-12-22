"""The Ways of Superstitions, Season 3, Episode 22: Milk for the Snake (Nag Panchami milk offerings; snakes are carnivores,
snake charming is cruel and illegal, snakes are farmers' rat control).

Everything new for this episode (Raja the cobra, the snake charmer, the forest officer, the basket, the been, the
steel glass of milk, the nag rangoli, the forest set, three Lab boards, the been and hiss SFX and the new Hindi words)
is registered from this file into the framework's tables at import time, so the shared framework code is untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, voices, hindi, people, score
from wos.scisets import ctext, chalk_line, _rng, CHALK
from wos.people import body_metrics

# ------------------------------------------------------------------ new Hindi words
hindi.WORDS.update({'naag': 'नाग', 'devta': 'देवता', 'doodh': 'दूध', 'piyo': 'पियो', 'do': 'दो', 'raja': 'राजा',
                    'been': 'बीन', 'panchami': 'पंचमी'})
hindi.EDGE.update({'raja': 'Rah-jah'})

# ------------------------------------------------------------------ guests: the snake charmer and the forest officer
people.PEOPLE['charmer'] = dict(people.PAPPU, name='charmer', height=840, head=110, shoulder=100, hip=88, belly=0.2,
                                skin='#9a6238', skin_shade='#77492a', skin_light='#ba8052', blush='#b0604a',
                                hair='#1a1410', hair_light='#3a3028', style='bald', mustache=True,
                                top='#f1ead8', top_shade='#d6cbb2', top_print='#d6cbb2', check=False, top_len=0.7,
                                bottom='#e6dcc4', bottom_shade='#c9bda2', shoe='#5a3a20', shoe2='#5a3a20', pen=False,
                                iris='#2a1a10', eye_size=1.0, brow='#120c08', nose_big=False)
people.PEOPLE['officer'] = dict(people.PAPPU, name='officer', height=860, head=106, shoulder=104, hip=86, belly=0.0,
                                skin='#c08a5c', skin_shade='#9a6a42', skin_light='#dba878', blush='#c8705a',
                                hair='#1a1410', hair_light='#3a3028', style='bald', mustache=False,
                                top='#8a8a5a', top_shade='#6c6c42', top_print='#6c6c42', check=False, top_len=0.5,
                                bottom='#6e6e48', bottom_shade='#555536', shoe='#2b2018', shoe2='#2b2018', pen=True,
                                iris='#2a1a10', eye_size=1.0, brow='#1a1410', nose_big=False)
for _k in ('charmer', 'officer'):
    PEOPLE[_k] = people.PEOPLE[_k]
    CAST[_k] = dict(pal=None, kind='human', voice='pappu', size=1.22, sub='#f0d8a0')


def headgear(who, x, y, scale):
    """Turban for the charmer, green forest beret for the officer (fx draws after actors)."""
    def f(ctx, tl, tg, d):
        P = PEOPLE[who]
        s = scale * CAST[who]['size']
        m = body_metrics(P, V(x, tl, d), y, s, tg + (sum(map(ord, who)) % 10) * 0.7)
        hr, hy, hx = m['hr'], m['head_y'], V(x, tl, d)
        ctx.save()
        if who == 'charmer':
            for k, col in enumerate(('#e0532b', '#f2a02c', '#e0532b', '#c63f22')):
                yy = hy - hr * (0.55 + k * 0.17)
                ellipse(ctx, hx, yy, hr * (1.08 - k * 0.1), hr * 0.3)
                fill_stroke(ctx, col, 3.5 * s, LINE)
            ellipse(ctx, hx + hr * 0.15, hy - hr * 1.15, hr * 0.28, hr * 0.2)
            fill_stroke(ctx, '#f2a02c', 3 * s, LINE)
            for side in (-1, 1):   # a little beard frame
                ctx.move_to(hx + side * hr * 0.75, hy + hr * 0.1)
                ctx.curve_to(hx + side * hr * 0.7, hy + hr * 0.9, hx + side * hr * 0.2, hy + hr * 1.05, hx, hy + hr * 1.05)
            setc(ctx, '#2a1d16')
            ctx.set_line_width(9 * s)
            ctx.stroke()
        else:
            ctx.move_to(hx - hr * 1.0, hy - hr * 0.45)
            ctx.curve_to(hx - hr * 1.0, hy - hr * 1.35, hx + hr * 1.3, hy - hr * 1.3, hx + hr * 1.15, hy - hr * 0.55)
            ctx.close_path()
            fill_stroke(ctx, '#3f6a3a', 4 * s, LINE)
            ellipse(ctx, hx - hr * 0.45, hy - hr * 0.72, hr * 0.14, hr * 0.14)
            fill_stroke(ctx, '#e8c24a', 2 * s, LINE)
        ctx.restore()
    return f


# ------------------------------------------------------------------ SFX: the been (two-reed drone + melody) and a soft hiss
_sfx0 = score.Mix.sfx_at


def _sfx(self, t, name):
    if name.startswith('been'):
        dur = 4.5 if name == 'been' else 2.2
        m = int(dur * score.SR)
        tm = np.arange(m) / score.SR
        notes = [523, 587, 622, 587, 523, 466, 523, 622, 698, 622, 587, 523]
        f = np.array([notes[min(int(x / 0.36), len(notes) - 1)] for x in tm], float)
        f = score.lp(f, 18) * (1 + 0.006 * np.sin(2 * np.pi * 5.5 * tm))
        ph = 2 * np.pi * np.cumsum(f) / score.SR
        mel = sum(np.sin(ph * h) / h ** 0.8 for h in range(1, 9))
        dr = sum(np.sin(2 * np.pi * 261.6 * h * tm) / h for h in range(1, 7))
        env = np.clip(tm / 0.15, 0, 1) * np.clip((dur - tm) / 0.4, 0, 1)
        self.add(self.sfx, t, (mel * 0.6 + dr * 0.35) * env, 0.045)
    elif name == 'hiss':
        m = int(0.9 * score.SR)
        tm = np.arange(m) / score.SR
        n = self.rng.standard_normal(m)
        self.add(self.sfx, t, (score.lp(n, 7000) - score.lp(n, 2500)) * np.sin(np.pi * tm / 0.9) ** 0.7, 0.05)
    else:
        _sfx0(self, t, name)


score.Mix.sfx_at = _sfx

# ------------------------------------------------------------------ Raja, the cobra (round, sleepy, friendly)
SK, SK_D, SK_B = '#b8843e', '#8a5a26', '#f3dfae'


def cobra(ctx, x, y, s, t, rise=1.0, sway=0.0, hood=1.0, eye=1.0, look=(0, 0), tongue=0.0, sad=0.0, thin=0.0, smile=0.4):
    """(x, y) = where the body leaves the basket/ground. rise 0..1 = how far up he stands; sway = side offset."""
    ctx.save()
    w = (34 - 10 * thin) * s
    H_ = 330 * rise * s
    hx = x + sway * 60 * s
    hy = y - H_
    pts = [(x + sway * 60 * s * (k / 12) ** 1.6 + math.sin(k * 0.9 + t * 2) * 6 * s * (1 - k / 12), y - H_ * k / 12)
           for k in range(13)]
    # body
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    setc(ctx, LINE)
    ctx.set_line_width(w * 2 + 7 * s)
    ctx.set_line_cap(1)
    ctx.stroke_preserve()
    ctx.set_source(lin_grad(x - w, 0, x + w, 0, [(0, SK_D), (0.4, SK), (1, SK_D)]))
    ctx.set_line_width(w * 2)
    ctx.stroke_preserve()
    setc(ctx, SK_B)
    ctx.set_line_width(w * 0.9)
    ctx.stroke()
    for k in range(2, 12, 2):   # belly scales
        px, py = pts[k]
        ctx.move_to(px - w * 0.4, py)
        ctx.line_to(px + w * 0.4, py)
        setc(ctx, (0.6, 0.45, 0.25, 0.5))
        ctx.set_line_width(2 * s)
        ctx.stroke()
    # hood
    hw = (120 - 30 * thin) * s * (0.55 + 0.45 * hood)
    ctx.move_to(hx, hy - 70 * s)
    ctx.curve_to(hx - hw * 1.1, hy - 60 * s, hx - hw, hy + 60 * s, hx - w * 0.9, hy + 110 * s)
    ctx.line_to(hx + w * 0.9, hy + 110 * s)
    ctx.curve_to(hx + hw, hy + 60 * s, hx + hw * 1.1, hy - 60 * s, hx, hy - 70 * s)
    ctx.close_path()
    ctx.set_source(rad_grad(hx, hy, 10 * s, hw * 1.2, [(0, SK_B), (0.45, SK), (1, SK_D)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    for side in (-1, 1):   # soft spectacle mark on the hood
        ellipse(ctx, hx + side * hw * 0.45, hy + 35 * s, 14 * s, 10 * s)
        setc(ctx, (0.45, 0.28, 0.12, 0.45))
        ctx.set_line_width(4 * s)
        ctx.stroke()
    # head
    gx, gy = hx + look[0] * 6 * s, hy - 60 * s + sad * 10 * s
    ellipse(ctx, gx, gy, 52 * s, 40 * s)
    ctx.set_source(rad_grad(gx - 12 * s, gy - 14 * s, 4 * s, 60 * s, [(0, '#dcae62'), (1, SK)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    for side in (-1, 1):
        ex, ey = gx + side * 22 * s, gy - 8 * s
        op = max(eye, 0.08) * (1 - 0.35 * sad)
        ellipse(ctx, ex, ey, 13 * s, 15 * s * op)
        setc(ctx, '#ffffff')
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(2.5 * s)
        ctx.stroke()
        if op > 0.3:
            ellipse(ctx, ex + look[0] * 4 * s, ey + look[1] * 4 * s + 2 * s, 8 * s, 10 * s * op)
            setc(ctx, '#2a1a10')
            ctx.fill()
            ellipse(ctx, ex + look[0] * 4 * s - 3 * s, ey - 4 * s, 3 * s, 3 * s)
            setc(ctx, (1, 1, 1, 0.95))
            ctx.fill()
        # sleepy/sad lid
        ctx.move_to(ex - 14 * s, ey - 9 * s + (1 - eye) * 8 * s)
        ctx.line_to(ex + 14 * s, ey - 9 * s - side * sad * 6 * s + (1 - eye) * 8 * s)
        setc(ctx, SK_D)
        ctx.set_line_width(4 * s)
        ctx.stroke()
    ctx.arc(gx, gy + 12 * s, 14 * s, 0.2 * math.pi, 0.8 * math.pi) if smile > 0 and sad < 0.5 else \
        ctx.arc_negative(gx, gy + 28 * s, 12 * s, -0.2 * math.pi, -0.8 * math.pi)
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    if tongue > 0.05:
        fl = tongue * (0.6 + 0.4 * abs(math.sin(t * 14)))
        ctx.move_to(gx, gy + 30 * s)
        ctx.line_to(gx, gy + 30 * s + 30 * s * fl)
        ctx.line_to(gx - 8 * s, gy + 38 * s + 30 * s * fl)
        ctx.move_to(gx, gy + 30 * s + 30 * s * fl)
        ctx.line_to(gx + 8 * s, gy + 38 * s + 30 * s * fl)
        setc(ctx, '#d0304a')
        ctx.set_line_width(3.5 * s)
        ctx.stroke()
    ctx.restore()


def slither(ctx, x, y, s, t):
    """Raja gliding away along the ground to the right."""
    pts = [(x - i * 22 * s, y + math.sin(i * 0.55 - t * 6) * 18 * s) for i in range(16)]
    ctx.move_to(*pts[-1])
    for p in reversed(pts[:-1]):
        ctx.line_to(*p)
    setc(ctx, LINE)
    ctx.set_line_cap(1)
    ctx.set_line_width(44 * s)
    ctx.stroke_preserve()
    setc(ctx, SK)
    ctx.set_line_width(36 * s)
    ctx.stroke()
    hx, hy = pts[0]
    ellipse(ctx, hx + 20 * s, hy - 6 * s, 40 * s, 28 * s)
    fill_stroke(ctx, '#dcae62', 4 * s, LINE)
    ellipse(ctx, hx + 32 * s, hy - 14 * s, 8 * s, 9 * s)
    fill_stroke(ctx, '#ffffff', 2 * s, LINE)
    ellipse(ctx, hx + 34 * s, hy - 13 * s, 4.5 * s, 6 * s)
    setc(ctx, '#2a1a10')
    ctx.fill()
    fl = abs(math.sin(t * 14))
    ctx.move_to(hx + 58 * s, hy - 2 * s)
    ctx.line_to(hx + 58 * s + 22 * s * fl, hy - 2 * s)
    setc(ctx, '#d0304a')
    ctx.set_line_width(3 * s)
    ctx.stroke()


def basket(ctx, x, y, sc, t=0.0, lid=0.0, snake=0.0, sway=0.0, look=(0, 0), sad=0.0, thin=0.0, tongue=0.0, eye=1.0, front=1):
    """Round wicker basket; lid 0 on .. 1 off; snake = rise of Raja out of it."""
    if snake > 0.01:
        cobra(ctx, x, y - 170 * sc, 1.35 * sc, t, rise=snake, sway=sway, look=look, sad=sad, thin=thin, tongue=tongue, eye=eye)
    ctx.move_to(x - 190 * sc, y - 170 * sc)
    ctx.curve_to(x - 210 * sc, y - 40 * sc, x - 170 * sc, y, x, y)
    ctx.curve_to(x + 170 * sc, y, x + 210 * sc, y - 40 * sc, x + 190 * sc, y - 170 * sc)
    ctx.close_path()
    ctx.set_source(lin_grad(x - 200 * sc, 0, x + 200 * sc, 0, [(0, '#a8742c'), (0.45, '#d9a54e'), (1, '#94621f')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5 * sc)
    ctx.stroke()
    for k in range(1, 5):   # weave
        yy = y - 170 * sc + k * 34 * sc
        ctx.move_to(x - 195 * sc, yy)
        ctx.curve_to(x - 100 * sc, yy + 14 * sc, x + 100 * sc, yy + 14 * sc, x + 195 * sc, yy)
        setc(ctx, (0.45, 0.28, 0.08, 0.55))
        ctx.set_line_width(3 * sc)
        ctx.stroke()
    ellipse(ctx, x, y - 170 * sc, 190 * sc, 30 * sc)
    fill_stroke(ctx, '#c08b3c', 4 * sc, LINE)
    if lid < 0.98:   # the lid slides off to the right
        lx, ly = x + lid * 330 * sc, y - 185 * sc + lid * 150 * sc
        ellipse(ctx, lx, ly, 200 * sc, 48 * sc)
        ctx.set_source(lin_grad(lx - 200 * sc, 0, lx + 200 * sc, 0, [(0, '#b47c32'), (1, '#e0ac58')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(5 * sc)
        ctx.stroke()
        ellipse(ctx, lx, ly - 30 * sc, 26 * sc, 18 * sc)
        fill_stroke(ctx, '#94621f', 3 * sc, LINE)


def milk_glass(ctx, x, y, sc, t=0.0, level=1.0):
    """Steel glass of milk, (x, y) = bottom centre."""
    h, wt, wb = 120 * sc, 46 * sc, 36 * sc
    poly(ctx, [(x - wb, y), (x + wb, y), (x + wt, y - h), (x - wt, y - h)])
    ctx.set_source(lin_grad(x - wt, 0, x + wt, 0, [(0, '#8d97a0'), (0.3, '#eef2f5'), (0.55, '#b7c0c8'), (1, '#7a848c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5 * sc)
    ctx.stroke()
    if level > 0.02:
        ellipse(ctx, x, y - h + 10 * sc + (1 - level) * 80 * sc, wt * 0.9, 9 * sc)
        setc(ctx, '#fbf8ef')
        ctx.fill()
    ellipse(ctx, x, y - h, wt, 9 * sc)
    setc(ctx, LINE)
    ctx.set_line_width(3 * sc)
    ctx.stroke()


def glass_prop(level=lambda tl, d: 1.0, up=lambda tl, d: 0.0):
    """Actor prop=: Pappu holds the glass of milk in both hands (up 0..1 = raised to his lips)."""
    def make(tl, d):
        lv, u = level(tl, d), up(tl, d)

        def p(ctx, hands, s, lw, t):
            hx = (hands[0][0] + hands[1][0]) / 2
            hy = (hands[0][1] + hands[1][1]) / 2
            milk_glass(ctx, hx, hy + 50 * s - u * 120 * s, s * 1.1, t, lv)
        return p
    return make


def been_prop(tl, d):
    def p(ctx, hands, s, lw, t):
        hx, hy = hands[1]
        a = 0.5 + 0.12 * math.sin(t * 2.2)
        ex, ey = hx + math.cos(a) * 190 * s, hy + math.sin(a) * 190 * s
        ellipse(ctx, hx - 10 * s, hy - 20 * s, 48 * s, 36 * s)   # gourd
        ctx.set_source(rad_grad(hx - 20 * s, hy - 30 * s, 4 * s, 55 * s, [(0, '#e9c07a'), (1, '#a06a2a')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(3.5 * s)
        ctx.stroke()
        for dd in (-9, 9):   # the two reed pipes
            ctx.move_to(hx + 20 * s, hy + dd * s * 0.6)
            ctx.line_to(ex, ey + dd * s)
            setc(ctx, LINE)
            ctx.set_line_width(14 * s)
            ctx.stroke_preserve()
            setc(ctx, '#d8b070')
            ctx.set_line_width(9 * s)
            ctx.stroke()
    return p


def rangoli(ctx, x, y, sc, t=0.0, k=1.0):
    """Nag rangoli in rice flour on the courtyard floor (seen in perspective); k = how much is drawn."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, 0.42)
    ctx.arc(0, 0, 330 * sc, 0, 2 * math.pi)
    setc(ctx, (0.95, 0.42, 0.25, 0.35))
    ctx.fill()
    n = int(60 * k)
    pts = []
    for i in range(n + 1):   # a coiled snake spiral
        u = i / 60
        r = (60 + 230 * u) * sc
        a = u * 4.2 * math.pi
        pts.append((r * math.cos(a), r * math.sin(a)))
    if len(pts) > 1:
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        setc(ctx, (1, 1, 0.97, 0.95))
        ctx.set_line_width(22 * sc)
        ctx.set_line_cap(1)
        ctx.stroke()
        hx, hy = pts[-1]
        if k > 0.95:
            ellipse(ctx, hx, hy, 40 * sc, 30 * sc)
            setc(ctx, (1, 1, 0.97, 0.95))
            ctx.fill()
    for j in range(12):
        a = j / 12 * 2 * math.pi
        ellipse(ctx, 360 * sc * math.cos(a), 360 * sc * math.sin(a), 16 * sc, 16 * sc)
        setc(ctx, (1, 0.8, 0.2, 0.9 * k))
        ctx.fill()
    ctx.restore()


def marigolds(ctx, x, y, sc, t=0.0):
    """A string of marigolds (festival morning)."""
    for k in range(16):
        xx = x + k * 72 * sc
        yy = y + 50 * sc * math.sin(math.pi * k / 15)
        ellipse(ctx, xx, yy, 22 * sc, 22 * sc)
        fill_stroke(ctx, '#f39a1e' if k % 2 else '#f6c222', 2.5 * sc, LINE)


def rat_grain(ctx, x, y, sc, t=0.0):
    """Sacks of grain with a rat sneaking up (for Dadi's story)."""
    for k, dx in enumerate((-120, 60)):
        ellipse(ctx, x + dx * sc, y - 90 * sc, 95 * sc, 110 * sc)
        fill_stroke(ctx, '#d8c08a', 4 * sc, LINE)
        ellipse(ctx, x + dx * sc, y - 190 * sc, 60 * sc, 18 * sc)
        fill_stroke(ctx, '#f0d070', 3 * sc, LINE)


PROPS.update(basket=basket, milk=milk_glass, rangoli=rangoli, marigolds=marigolds, grain=rat_grain,
             cobra=lambda ctx, x, y, sc, t=0.0, **kw: cobra(ctx, x, y, sc, t, **kw))


# ------------------------------------------------------------------ the forest edge (the serious part): soft, green
def forest(ctx, t, **kw):
    ctx.rectangle(-400, -600, W + 800, H + 1200)
    ctx.set_source(lin_grad(0, -200, 0, 1300, [(0, '#bcd8c8'), (1, '#e6ecc8')]))
    ctx.fill()
    r = _rng(22)
    for layer, (col, y0, sz) in enumerate((('#8fb39a', 900, 1.3), ('#6f9a78', 1050, 1.0), ('#4f7d5a', 1200, 0.8))):
        for k in range(9):
            x = -150 + k * 160 + r.uniform(-40, 40)
            ctx.rectangle(x - 14 * sz, y0 - 200 * sz, 28 * sz, 500)
            setc(ctx, mix(col, '#5a3a24', 0.5))
            ctx.fill()
            for j in range(3):
                ellipse(ctx, x + r.uniform(-50, 50) * sz, y0 - (260 + j * 90) * sz, 130 * sz, 110 * sz)
                setc(ctx, mix(col, '#ffffff', 0.05 * j))
                ctx.fill()
    ctx.rectangle(-400, 1350, W + 800, H)
    ctx.set_source(lin_grad(0, 1350, 0, H, [(0, '#7fa45a'), (1, '#5d8a40')]))
    ctx.fill()
    for k in range(90):   # grass tufts
        x, y = r.uniform(-200, W + 200), r.uniform(1380, H + 100)
        sw = math.sin(t * 1.5 + x * 0.01) * 6
        for dd in (-10, 0, 10):
            ctx.move_to(x + dd, y)
            ctx.line_to(x + dd * 1.6 + sw, y - 40 - (y - 1380) * 0.04)
        setc(ctx, '#3f6e2c')
        ctx.set_line_width(4)
        ctx.stroke()
    for k in range(6):   # light shafts
        ctx.move_to(100 + k * 180, -100)
        ctx.line_to(220 + k * 180, -100)
        ctx.line_to(400 + k * 180, 1500)
        ctx.line_to(260 + k * 180, 1500)
        ctx.close_path()
        setc(ctx, (1, 1, 0.85, 0.07))
        ctx.fill()


scisets.SETS['forest'] = (forest, None)

# ------------------------------------------------------------------ Kaalu's Lab boards
YEL, BLU, PNK, GRN = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.6, 0.6), (0.6, 0.95, 0.6)


def _chalk_snake(ctx, x, y, sz, a, col=CHALK):
    pts = [(x + i * 9 * sz, y + math.sin(i * 0.5) * 16 * sz) for i in range(20)]
    chalk_line(ctx, pts, a, 7, col)
    ellipse(ctx, x + 190 * sz, y + math.sin(9.5) * 16 * sz, 22 * sz, 15 * sz)
    setc(ctx, col + (0.9 * a,))
    ctx.set_line_width(5)
    ctx.stroke()
    chalk_line(ctx, [(x + 212 * sz, y - 2 * sz), (x + 236 * sz, y - 2 * sz)], a, 3, PNK)


def _chalk_rat(ctx, x, y, a):
    ellipse(ctx, x, y, 44, 26)
    ellipse(ctx, x - 40, y - 18, 16, 14)
    setc(ctx, CHALK + (0.9 * a,))
    ctx.set_line_width(5)
    ctx.stroke()
    chalk_line(ctx, [(x + 42, y + 4), (x + 90, y - 16), (x + 120, y + 6)], a, 4)


def _chalk_glass(ctx, x, y, a):
    chalk_line(ctx, [(x - 40, y - 110), (x - 30, y), (x + 30, y), (x + 40, y - 110)], a, 6)
    chalk_line(ctx, [(x - 34, y - 80), (x + 34, y - 80)], a, 5, (1, 1, 1))
    ctext(ctx, 'MILK', x, y - 30, 30, a)


def _cross(ctx, x, y, r, a):
    chalk_line(ctx, [(x - r, y - r), (x + r, y + r)], a, 10, PNK)
    chalk_line(ctx, [(x - r, y + r), (x + r, y - r)], a, 10, PNK)


def _tick(ctx, x, y, r, a):
    chalk_line(ctx, [(x - r, y), (x - r * 0.3, y + r * 0.7), (x + r, y - r * 0.8)], a, 10, GRN)


def board_menu(ctx, t, k):
    ctext(ctx, "RAJA'S MENU", 540, 420, 60, smooth(k * 6))
    a = smooth(k * 6 - 0.5)
    ctext(ctx, 'grain', 180, 640, 46, a, col=YEL)
    chalk_line(ctx, [(260, 630), (360, 630)], a, 5)
    _chalk_rat(ctx, 470, 630, a)
    chalk_line(ctx, [(590, 630), (680, 630)], a, 5)
    _chalk_snake(ctx, 700, 640, 0.9, a, YEL)
    ctext(ctx, 'FOOD CHAIN', 540, 760, 40, a, col=BLU)
    b = smooth(k * 6 - 1.6)
    _chalk_rat(ctx, 220, 980, b)
    ctext(ctx, 'rats', 220, 1060, 40, b)
    ellipse(ctx, 470, 975, 46, 34)   # frog
    setc(ctx, GRN + (0.9 * b,))
    ctx.set_line_width(5)
    ctx.stroke()
    for sx in (-1, 1):
        ellipse(ctx, 470 + sx * 22, 940, 10, 10)
        ctx.stroke()
    ctext(ctx, 'frogs', 470, 1060, 40, b)
    ellipse(ctx, 700, 980, 30, 40)
    setc(ctx, CHALK + (0.9 * b,))
    ctx.stroke()
    ctext(ctx, 'eggs', 700, 1060, 40, b)
    _tick(ctx, 900, 980, 50, smooth(k * 6 - 2.4))
    c = smooth(k * 6 - 3.2)
    _chalk_glass(ctx, 470, 1360, c)
    _cross(ctx, 470, 1300, 90, smooth(k * 6 - 3.7))
    ctext(ctx, "can't digest it well", 760, 1300, 40, c, col=PNK)
    ctext(ctx, 'Snakes are carnivores', 540, 1540, 56, smooth(k * 6 - 4.3), col=GRN)


def board_thirsty(ctx, t, k):
    ctext(ctx, 'WHY SOME SIP', 540, 420, 60, smooth(k * 6))
    a = smooth(k * 6 - 0.5)
    # basket and a droopy snake
    chalk_line(ctx, [(330, 900), (350, 1130), (730, 1130), (750, 900)], a, 7)
    chalk_line(ctx, [(320, 900), (760, 900)], a, 7)
    pts = [(540 + math.sin(i * 0.4) * 30, 900 - i * 16) for i in range(14)]
    chalk_line(ctx, pts, a, 8, YEL)
    ellipse(ctx, pts[-1][0] + 20, pts[-1][1] - 6, 34, 24)
    setc(ctx, YEL + (0.9 * a,))
    ctx.set_line_width(5)
    ctx.stroke()
    b = smooth(k * 6 - 1.5)
    for d in range(3):   # days ticking by
        ctext(ctx, f'day {d + 1}', 220 + d * 320, 1240, 44, smooth(k * 6 - 1.5 - d * 0.4), col=BLU)
    ctext(ctx, 'no water', 540, 1320, 44, b, col=PNK)
    c = smooth(k * 6 - 3.0)
    for j in range(3):   # drops crossed out
        x = 300 + j * 240
        ctx.move_to(x, 600)
        ctx.curve_to(x - 30, 660, x - 30, 700, x, 700)
        ctx.curve_to(x + 30, 700, x + 30, 660, x, 600)
        setc(ctx, BLU + (0.9 * c,))
        ctx.set_line_width(5)
        ctx.stroke()
    _cross(ctx, 540, 660, 160, smooth(k * 6 - 3.4))
    ctext(ctx, 'kept thirsty', 540, 1500, 64, smooth(k * 6 - 4.0), col=YEL)


def board_hear(ctx, t, k):
    ctext(ctx, 'THE DANCE?', 540, 420, 60, smooth(k * 6))
    a = smooth(k * 6 - 0.5)
    sw = math.sin(t * 2.2)
    px = 540 + sw * 200   # the been moves side to side
    chalk_line(ctx, [(px - 40, 560), (px, 640), (px + 40, 560)], a, 7, YEL)
    ellipse(ctx, px, 540, 40, 30)
    setc(ctx, YEL + (0.9 * a,))
    ctx.set_line_width(5)
    ctx.stroke()
    ctext(ctx, 'moving pipe', px, 470, 38, a, col=YEL)
    b = smooth(k * 6 - 1.2)
    hx = 540 + sw * 150   # the snake's head follows it
    pts = [(540 + (hx - 540) * (i / 14) ** 1.5, 1260 - i * 30) for i in range(15)]
    chalk_line(ctx, pts, b, 9)
    ellipse(ctx, hx, 830, 60, 44)
    setc(ctx, CHALK + (0.9 * b,))
    ctx.set_line_width(6)
    ctx.stroke()
    for side in (-1, 1):
        chalk_line(ctx, [(hx + side * 80, 900), (hx + side * 110, 1050)], b, 6)
    c = smooth(k * 6 - 2.2)
    for j in range(3):   # music notes bounce off: no ear opening
        ctext(ctx, '♪', 170 + j * 50, 1000 - j * 60, 60, c, col=BLU)
    _cross(ctx, 230, 900, 70, smooth(k * 6 - 2.6))
    ctext(ctx, "can't hear it well", 250, 1120, 38, c, col=PNK)
    d = smooth(k * 6 - 3.3)
    ctext(ctx, 'follows the movement', 760, 1170, 38, d, col=GRN)
    ctext(ctx, 'Not dancing. On guard.', 540, 1500, 60, smooth(k * 6 - 4.2), col=GRN)


scisets.BOARDS.update(menu=board_menu, thirsty=board_thirsty, hear=board_hear)


# ------------------------------------------------------------------ fx helpers
def both(*fs):
    def f(ctx, tl, tg, d):
        for g in fs:
            g(ctx, tl, tg, d)
    return f


def phone_card(t0, t1=None):
    def f(ctx, tl, tg, d):
        a = smooth((tl - t0) / 0.6) * (1 - smooth((tl - (t1 if t1 is not None else 1e9)) / 0.5))
        if a < 0.01:
            return
        ctx.save()
        ctx.identity_matrix()
        x, y, w, h = 300, 520 + (1 - a) * 200, 480, 780
        ctx.new_path()
        rr = 50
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
        ctx.set_source(lin_grad(0, y + 80, 0, y + h - 80, [(0, (0.12, 0.35, 0.22, a)), (1, (0.08, 0.22, 0.15, a))]))
        ctx.fill()
        cobra(ctx, x + w / 2, y + 400, 0.55, tg, rise=0.9)
        for txt, yy, sz, col in (('SNAKE IN TROUBLE?', y + 470, 40, '#ffffff'), ('Call the', y + 560, 34, '#cfe8d6'),
                                 ('Forest Department', y + 610, 40, '#ffe08a'), ('or a trained', y + 670, 32, '#cfe8d6'),
                                 ('snake rescuer', y + 710, 32, '#cfe8d6')):
            scisets._text(ctx, txt, x + w / 2, yy, sz, col, font='Inter', alpha=a, weight=1)
        ctx.restore()
    return f


def kaalu_milk_look(t0):
    """A tiny thought bubble with a glass of milk over Kaalu, crossed out."""
    def f(ctx, tl, tg, d):
        a = smooth((tl - t0) / 0.4)
        if a < 0.01:
            return
        x, y = 930, 1330
        for r, (dx, dy) in ((14, (-70, 140)), (22, (-40, 90))):
            ellipse(ctx, x + dx, y + dy, r, r)
            setc(ctx, (1, 1, 1, 0.9 * a))
            ctx.fill()
        ellipse(ctx, x, y, 90, 80)
        setc(ctx, (1, 1, 1, 0.92 * a))
        ctx.fill()
        milk_glass(ctx, x, y + 45, 0.6, tg)
        if tl > t0 + 1.2:
            ctx.move_to(x - 50, y - 50)
            ctx.line_to(x + 50, y + 50)
            setc(ctx, (0.85, 0.2, 0.2, a))
            ctx.set_line_width(9)
            ctx.stroke()
    return f


# ------------------------------------------------------------------ the episode
EP = Episode(
    id='wos22', title='Milk for the Snake', subtitle='The Ways of Superstitions · Episode 22',
    nugget="Milk? No, thank you! Hisss... just let me go home.",
    nugget_sub="Kaalu's Rule #22. Snakes need freedom, not milk.",
    source='', tod='morning', rain=False, seed=22,
    quotes=[("Snakes are carnivores: they eat rats, frogs and eggs, and can't digest milk well.", "Herpetology basics; Wildlife SOS"),
            ("Catching snakes for shows is illegal under the Wildlife (Protection) Act, 1972.", "Wildlife (Protection) Act, 1972, India")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu', "[joy]Naag Devta! Doodh piyo, blessings do!"),
    ('k1', 'kaalu', "[sarcastic]He's about to give dairy... to a carnivore."),
    ('p2', 'pappu', "[sure]Snakes love milk! Everyone knows!"),
    ('t1', 'tara', "[curious]Then why isn't he drinking? [question]How do we know?"),
    ('k2', 'kaalu', "Snakes are reptiles. Their menu is rats, frogs and eggs. [sure]No mammal in the wild gives them milk, and their bodies can't digest it well."),
    ('k3', 'kaalu', "[sad]When a snake in a basket does sip milk... it's often because it was kept thirsty for days."),
    ('k4', 'kaalu', "[surprised]And the swaying to music? Snakes can't hear the been well. [sure]They're following the moving pipe, ready to defend themselves."),
    ('k5', 'kaalu', "[disappointed]Here's the hard truth. [sad]Many captured snakes have their fangs pulled out, or their mouths stitched. They're starved and kept thirsty."),
    ('k6', 'kaalu', "[sure]Under India's Wildlife Protection Act, catching and keeping them for shows is illegal. [kind]The kindest offering is to let them go."),
    ('d1', 'dadi', "[kind]Beta, farmers honoured snakes because snakes protect the grain from rats. The milk was a gift of thanks."),
    ('k7', 'kaalu', "The thank-you was right. [sarcastic]The gift was wrong. [sure]Rats ate the grain, snakes ate the rats. Snakes are farmers' friends."),
    ('t2', 'tara', "[joy]Bye, Raja! Be free!"),
    ('p3', 'pappu', "[disappointed]Fine. [joy]Milk for me, freedom for him."),
    ('k8', 'kaalu', "[sarcastic]Don't look at me, Chacha. Most grown-up cats can't digest milk either."),
    ('k9', 'kaalu', "Kaalu's Rule number twenty-two. Real kindness asks what the other one needs."),
    ('k10', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0), tod='dusk')
FEST = [('marigolds', -40, 420, 1.0)]
SWAY = lambda tl, d: 0.6 * math.sin(tl * 2.2)
BASKET = (560, 1820)

# ---- title: festival lane, the been plays, the lid lifts and Raja rises sleepily
EP.shot('title', dur=7.2, set='lane', music='intro', cam=move((540, 1200, 0.95), (560, 1300, 1.1)),
        props_back=FEST, sfx=[(0.6, 'been')],
        props_front=[('basket', *BASKET, 1.0, {'lid': ease(0, 1, 2.5, 3.6), 'snake': ease(0, 1, 3.6, 5.6), 'sway': SWAY,
                                               'eye': ease(0.3, 0.75, 4.0, 6.0)})],
        fx=headgear('charmer', 260, 1850, 1.0),
        actors=[Actor('charmer', 'sit', at=(260, 1850), scale=1.0, arms='grip', prop=been_prop, expr='happy', look=(0.6, 0.1)),
                Actor('kaalu', 'sit', at=(900, 1860), scale=0.8, eye=0.7, smile=0.3, look=(-0.5, -0.2))])

# ---- cold open: Pappu runs up with the steel glass of milk
EP.shot('milk', lines=['p1', 'k1'], pre=1.2, post=0.6, set='lane', music='playful', props_back=FEST,
        cam=move((560, 1300, 1.0), (600, 1320, 1.05)), sfx=[(0.2, 'footsteps'), (0.0, 'been_short')],
        props_front=[('basket', *BASKET, 1.0, {'lid': 1.0, 'snake': 1.0, 'sway': SWAY, 'eye': 0.75})],
        fx=headgear('charmer', 200, 1850, 1.0),
        actors=[Actor('charmer', 'sit', at=(200, 1850), scale=1.0, arms='grip', prop=been_prop, expr='happy', look=(0.6, 0.1)),
                Actor('pappu', 'walk', at=(1250, 1900), to=(880, 1900), move=(0.0, 1.2), scale=1.0, arms='book',
                      prop=glass_prop(), expr='joy', look=(-0.6, -0.1), turn=-0.2),
                Actor('kaalu', 'sit', at=(1000, 1720), scale=0.7, eye=0.8, smile=0.4, look=(-0.5, -0.2))])

# ---- the belief: Raja ignores the milk; Tara crouches with her LAB BOOK
EP.shot('ignore', lines=['p2', 't1'], pre=0.4, post=0.8, set='lane', music='playful', props_back=FEST,
        cam=move((600, 1380, 1.1), (580, 1400, 1.18)), sfx=[(0.6, 'hiss')],
        props_front=[('basket', *BASKET, 1.0, {'lid': 1.0, 'snake': 1.0, 'sway': lambda tl, d: -0.5 + 0.15 * math.sin(tl * 2),
                                               'look': (-1, 0), 'eye': 0.7, 'tongue': lambda tl, d: 1.0 if 0.5 < tl < 1.4 else 0})],
        actors=[Actor('pappu', 'stand', at=(860, 1900), scale=1.0, arms='book', prop=glass_prop(), expr='happy',
                      look=(-0.6, 0.2), turn=-0.2, lean=0.06),
                Actor('tara', 'sit', at=(300, 1980), scale=0.95, arms='book', book=True,
                      expr=lambda tl, d: 'happy' if tl < 2.0 else 'curious', look=(0.5, -0.2), turn=0.2)])

# ---- Kaalu's Lab
EP.shot('lab_menu', lines=['k2'], pre=1.0, post=1.2, board='menu', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_thirsty', lines=['k3'], pre=0.4, post=1.0, board='thirsty', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_hear', lines=['k4'], pre=0.4, post=1.2, board='hear', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- the serious part: the thin, tired snake; the law; a hand frees him in the forest
EP.shot('truth', lines=['k5'], pre=0.8, post=0.6, set='lane', tint=(0.8, 0.8, 0.88), music='sad', fade=True,
        cam=move((560, 1560, 1.35), (560, 1580, 1.5)),
        props_front=[('basket', *BASKET, 1.0, {'lid': 1.0, 'snake': 0.55, 'sad': 1.0, 'thin': 1.0, 'eye': 0.5, 'look': (0, 0.6)})])
EP.shot('law', lines=['k6'], pre=0.4, post=3.4, set='forest', music='reveal', fade=True,
        card='Snake charming is illegal · Wildlife (Protection) Act, 1972', sfx=[(0.4, 'stamp')],
        cam=fixed(540, 1250, 1.0),
        props_front=[('basket', 560, 1760, 0.9, {'lid': ease(0, 1, 1.0, 2.0), 'snake': lambda tl, d: 0.0 if tl > d - 3.2 else 0.5 * smooth((tl - 2.0) / 0.8)})],
        fx=both(lambda ctx, tl, tg, d: slither(ctx, lerp(700, 1500, (tl - (d - 3.2)) / 2.8), 1830, 1.0, tg) if tl >= d - 3.2 else None,
                phone_card(3.4, 8.6)))

# ---- why did people believe it? Dadi draws the nag rangoli
EP.shot('rangoli', lines=['d1', 'k7'], pre=0.6, post=0.8, set='courtyard', tod='morning', music='calm', fade=True,
        cam=move((520, 1350, 1.0), (520, 1380, 1.08)),
        card='Snakes = free rat control',
        props_front=[('rangoli', 520, 1830, 1.0, {'k': ease(0.3, 1.0, 0.0, 4.0)}), ('grain', 980, 1700, 0.8)],
        actors=[Actor('dadi', 'sit', at=(260, 1920), scale=0.97, arms='give', expr='kind', look=(0.5, 0.4), turn=0.25),
                Actor('tara', 'stand', at=(800, 1960), scale=0.92, arms='book', book=True, expr='happy', look=(-0.6, 0.2), turn=-0.3),
                Actor('kaalu', 'sit', at=(640, 1720), scale=0.7, eye=0.8, smile=0.45, look=(-0.4, 0.3))])

# ---- punchline: the charmer hands Raja to the forest officer; Pappu drinks the milk himself
EP.shot('handover', lines=['t2', 'p3'], pre=0.8, post=0.4, set='lane', music='finale', props_back=FEST,
        cam=move((540, 1300, 0.95), (540, 1300, 0.98)),
        props_front=[('basket', 520, 1800, 0.8, {'lid': 0.0})],
        fx=both(headgear('charmer', 300, 1880, 0.95), headgear('officer', 740, 1880, 0.95)),
        actors=[Actor('charmer', 'stand', at=(300, 1880), scale=0.95, arms='give', expr='worried', look=(0.6, 0.0), turn=0.2),
                Actor('officer', 'stand', at=(740, 1880), scale=0.95, arms='hips', expr='kind', look=(-0.6, 0.0), turn=-0.2),
                Actor('tara', 'stand', at=(140, 1960), scale=0.9, arms='wave', wave=1.0, expr='joy', look=(0.6, 0.0)),
                Actor('pappu', 'stand', at=(950, 1920), scale=0.95, arms='book',
                      prop=glass_prop(level=lambda tl, d: 1 - smooth((tl - (d - 2.5)) / 2.0),
                                      up=lambda tl, d: smooth((tl - (d - 2.8)) / 0.4)),
                      expr=lambda tl, d: 'joy' if tl > d - 2.6 else 'neutral', look=(-0.4, -0.1), turn=-0.2)])
EP.shot('catmilk', lines=['k8'], pre=0.3, post=0.6, set='lane', music='playful', props_back=FEST, sfx=[(0.2, 'boing')],
        cam=move((620, 1500, 1.2), (640, 1500, 1.24)), fx=kaalu_milk_look(0.2),
        actors=[Actor('pappu', 'stand', at=(620, 1920), scale=0.95, arms='book', prop=glass_prop(level=lambda tl, d: 0.0),
                      expr='smug', look=(0.6, 0.3), turn=0.2),
                Actor('kaalu', 'sit', at=(930, 1820), scale=0.85, eye=0.75, smile=0.35, look=(-0.6, -0.3))])

# ---- Kaalu's Rule
EP.shot('end', lines=['k9', 'k10'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
