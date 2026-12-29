"""The Ways of Superstitions, Season 1, Episode 9: Don't Call Him Ullu (owls as fools and bad omens; the illegal owl trade
around Diwali).

Everything new for this episode (Ustad the barn owl, Lallan the neighbour, the market cage, the owl box, Lakshmi's
idol, four Lab boards, the owl screech SFX, Lallan's voice and the new Hindi words) is registered from this file into
the framework's tables at import time, so the shared framework code is untouched.
"""
import math
import numpy as np
from wos.engine import *
from wos import scisets, voices, hindi, people, score
from wos.scisets import ctext, chalk_line, _rng, rooftop, CHALK
from wos.people import body_metrics

# ------------------------------------------------------------------ new Hindi words (the founder: say them the everyday way)
hindi.WORDS.update({'ustad': 'उस्ताद', 'ullu': 'उल्लू', 'lakshmi': 'लक्ष्मी', 'maa': 'माँ', 'vahana': 'वाहन',
                    'diwali': 'दिवाली', 'jaao': 'जाओ', 'lallan': 'लल्लन', 'babas': 'बाबा', 'psst': None})
hindi.WORDS = {k: v for k, v in hindi.WORDS.items() if v}
hindi.EDGE.update({'ustad': 'Oos-taad', 'ullu': 'Ool-loo', 'diwali': 'Dee-vaa-lee'})

# ------------------------------------------------------------------ Lallan: the shady neighbour with a net and a sack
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

# ------------------------------------------------------------------ owl screech (barn owls screech, they don't hoot)
_sfx0 = score.Mix.sfx_at


def _sfx(self, t, name):
    if name == 'screech_owl':
        m = int(1.1 * score.SR)
        tm = np.arange(m) / score.SR
        n = self.rng.standard_normal(m)
        hiss = score.lp(n, 5200) - score.lp(n, 1800)
        tone = np.sin(2 * np.pi * np.cumsum(2300 + 400 * np.sin(np.pi * tm / 1.1)) / score.SR) * 0.35
        env = np.sin(np.pi * np.clip(tm / 1.1, 0, 1)) ** 0.6 * (1 + 0.3 * np.sin(2 * np.pi * 9 * tm))
        self.add(self.sfx, t, (hiss + tone) * env, 0.05)
    elif name == 'knock':
        for k in range(3):
            mm = int(0.09 * score.SR); tm = np.arange(mm) / score.SR
            self.add(self.sfx, t + k * 0.32, np.sin(2 * np.pi * 180 * tm) * np.exp(-tm * 45) +
                     score.lp(self.rng.standard_normal(mm), 2000) * np.exp(-tm * 60) * 0.5, 0.22)
    else:
        _sfx0(self, t, name)


score.Mix.sfx_at = _sfx

# ------------------------------------------------------------------ Ustad, the barn owl
GOLD, GOLD_D, CREAM, RIM = '#d9a65a', '#a97a3c', '#f7f0e2', '#c58a46'


def barn_owl(ctx, x, y, s, t, turn=0.0, eye=1.0, wings=0.0, sad=0.0, look=(0, 0)):
    """Barn owl standing, (x, y) = feet. turn -1..1 turns the face; wings 0 folded .. 1 spread and flapping."""
    ctx.save()
    hy = y - 235 * s
    # spread wings (behind the body)
    if wings > 0.01:
        fl = math.sin(t * 9) * 0.5 + 0.5
        for side in (-1, 1):
            ctx.save()
            ctx.translate(x + side * 40 * s, y - 150 * s)
            ctx.rotate(side * (-0.35 - 0.9 * wings * fl))
            ctx.scale(side, 1)
            ctx.move_to(0, 0)
            ctx.curve_to(80 * s, -90 * s, 220 * s * wings, -60 * s, 260 * s * wings, 20 * s)
            for k in range(5):   # feather tips
                ctx.line_to(260 * s * wings - k * 45 * s * wings, 40 * s + k * 14 * s)
                ctx.line_to(240 * s * wings - k * 45 * s * wings, 20 * s + k * 14 * s)
            ctx.curve_to(80 * s, 90 * s, 20 * s, 60 * s, 0, 30 * s)
            ctx.close_path()
            ctx.restore()
            ctx.set_source(lin_grad(x, y - 260 * s, x, y, [(0, GOLD), (1, '#e9cf9e')]))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(3.5 * s)
            ctx.stroke()
    # body
    ellipse(ctx, x, y - 105 * s, 80 * s, 112 * s)
    ctx.set_source(rad_grad(x - 20 * s, y - 150 * s, 10 * s, 130 * s, [(0, '#e8bd74'), (1, GOLD_D)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    ellipse(ctx, x, y - 92 * s, 60 * s, 88 * s)   # white chest
    ctx.set_source(rad_grad(x - 10 * s, y - 120 * s, 5 * s, 90 * s, [(0, '#fffaf0'), (1, '#efe3cc')]))
    ctx.fill()
    r = _rng(9)
    for _ in range(14):
        ellipse(ctx, x + r.uniform(-40, 40) * s, y - r.uniform(40, 160) * s, 2.6 * s, 2.6 * s)
        setc(ctx, (0.35, 0.25, 0.15, 0.6))
        ctx.fill()
    # folded wings with grey mottling
    if wings < 0.5:
        for side in (-1, 1):
            ellipse(ctx, x + side * 64 * s, y - 108 * s, 30 * s, 92 * s)
            ctx.set_source(lin_grad(0, y - 200 * s, 0, y - 20 * s, [(0, GOLD), (1, '#b89466')]))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(3.5 * s)
            ctx.stroke()
            for k in range(4):
                ellipse(ctx, x + side * 64 * s, y - (170 - k * 34) * s, 6 * s, 3 * s)
                setc(ctx, (0.55, 0.55, 0.58, 0.7))
                ctx.fill()
    # feet
    for side in (-1, 1):
        for k in (-1, 0, 1):
            ellipse(ctx, x + side * 26 * s + k * 9 * s, y - 4 * s, 6 * s, 9 * s)
            fill_stroke(ctx, '#d8c3a5', 2 * s, LINE)
    # head
    ctx.translate(0, sad * 18 * s)
    ellipse(ctx, x, hy, 86 * s, 76 * s)
    ctx.set_source(rad_grad(x - 20 * s, hy - 30 * s, 10 * s, 100 * s, [(0, '#e8bd74'), (1, GOLD_D)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    # heart-shaped face disc, slides and narrows as the head turns
    fx = x + turn * 38 * s
    w = 1 - 0.35 * abs(turn)
    ctx.move_to(fx, hy - 48 * s)
    ctx.curve_to(fx - 40 * w * s, hy - 80 * s, fx - 84 * w * s, hy - 50 * s, fx - 72 * w * s, hy + 4 * s)
    ctx.curve_to(fx - 60 * w * s, hy + 44 * s, fx - 20 * w * s, hy + 62 * s, fx, hy + 74 * s)
    ctx.curve_to(fx + 20 * w * s, hy + 62 * s, fx + 60 * w * s, hy + 44 * s, fx + 72 * w * s, hy + 4 * s)
    ctx.curve_to(fx + 84 * w * s, hy - 50 * s, fx + 40 * w * s, hy - 80 * s, fx, hy - 48 * s)
    ctx.close_path()
    ctx.set_source(rad_grad(fx, hy, 5 * s, 80 * s, [(0, '#ffffff'), (0.8, CREAM), (1, '#ead8bb')]))
    ctx.fill_preserve()
    setc(ctx, RIM)
    ctx.set_line_width(6 * s)
    ctx.stroke()
    # eyes: big, dark, kind
    for side in (-1, 1):
        ex, ey = fx + side * 30 * w * s, hy - 4 * s
        op = max(eye, 0.08) * (1 - 0.45 * sad)
        ellipse(ctx, ex, ey, 15 * s * w, 16 * s * op)
        setc(ctx, '#1a1210')
        ctx.fill()
        if op > 0.3:
            ellipse(ctx, ex - 4 * s + look[0] * 3 * s, ey - 6 * s + look[1] * 3 * s, 4.5 * s, 4.5 * s)
            setc(ctx, (1, 1, 1, 0.95))
            ctx.fill()
            ellipse(ctx, ex + 5 * s, ey + 5 * s, 2 * s, 2 * s)
            ctx.fill()
        if sad > 0.2:   # droopy lids
            ctx.move_to(ex - 16 * s, ey - 10 * s)
            ctx.line_to(ex + 16 * s, ey - 14 * s * (1 - 0.4 * side))
            setc(ctx, RIM)
            ctx.set_line_width(4 * s)
            ctx.stroke()
    # beak
    poly(ctx, [(fx - 7 * s, hy + 12 * s), (fx + 7 * s, hy + 12 * s), (fx, hy + 34 * s)])
    fill_stroke(ctx, '#e8c9b0', 2.5 * s, LINE)
    ctx.restore()


def owl_at(path, **kw):
    """fx helper: an owl whose position/turn/eye/wings can be animated with (tl, d) functions."""
    def f(ctx, tl, tg, d):
        x, y, s = path(tl, d)
        barn_owl(ctx, x, y, s, tg, **{k: V(v, tl, d) for k, v in kw.items()})
    return f


def owl_box(ctx, x, y, s, t=0.0, owl=0.0, blink_t=None):
    """Wooden owl nest box nailed to the tank; owl 0..1 = Ustad's face appears in the hole."""
    poly(ctx, [(x - 120 * s, y - 230 * s), (x, y - 300 * s), (x + 120 * s, y - 230 * s)])   # roof
    fill_stroke(ctx, '#7a4a28', 4 * s, LINE)
    ctx.rectangle(x - 100 * s, y - 230 * s, 200 * s, 230 * s)
    ctx.set_source(lin_grad(x - 100 * s, 0, x + 100 * s, 0, [(0, '#c98d55'), (1, '#9a6234')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    for k in range(3):
        ctx.move_to(x - 100 * s, y - 170 * s + k * 60 * s)
        ctx.line_to(x + 100 * s, y - 170 * s + k * 60 * s)
        setc(ctx, (0.3, 0.15, 0.05, 0.4))
        ctx.set_line_width(2 * s)
        ctx.stroke()
    ellipse(ctx, x, y - 150 * s, 46 * s, 46 * s)
    setc(ctx, '#1a0f08')
    ctx.fill()
    if owl > 0.01:
        ctx.save()
        ellipse(ctx, x, y - 150 * s, 46 * s, 46 * s)
        ctx.clip()
        bl = 0.1 if (blink_t is not None and abs(t - blink_t) < 0.15) or (t % 4.3) < 0.12 else 1.0
        barn_owl(ctx, x, y - 150 * s + 235 * 0.42 * s + (1 - owl) * 80 * s, 0.42 * s, t, eye=bl)
        ctx.restore()


# ------------------------------------------------------------------ props
def moon_clouds(ctx, x, y, sc, t=0.0):
    for k in range(3):
        cx = (x + k * 420 + t * 8) % 1500 - 200
        for j in range(4):
            ellipse(ctx, cx + j * 60, y + k * 140 + (j % 2) * 18, 90, 34)
            setc(ctx, (0.55, 0.6, 0.8, 0.18))
            ctx.fill()


def diya(ctx, x, y, sc, t=0.0):
    ctx.set_source(rad_grad(x, y - 30 * sc, 2, 80 * sc, [(0, (1, 0.8, 0.4, 0.55)), (1, (1, 0.6, 0.2, 0))]))
    ctx.arc(x, y - 30 * sc, 80 * sc, 0, 2 * math.pi)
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


def neighbour_wall(ctx, x, y, sc, t=0.0):
    """The neighbour's parapet Lallan peeks over (drawn in front of him)."""
    ctx.rectangle(x, y, 700 * sc, 700 * sc)
    ctx.set_source(lin_grad(0, y, 0, y + 600 * sc, [(0, '#b88a6c'), (1, '#8a624c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.rectangle(x - 10, y - 30 * sc, 720 * sc, 40 * sc)
    fill_stroke(ctx, '#c99c7c', 4, LINE)
    for k in range(6):
        ctx.move_to(x, y + 60 * sc + k * 70 * sc)
        ctx.line_to(x + 700 * sc, y + 60 * sc + k * 70 * sc)
        setc(ctx, (0, 0, 0, 0.12))
        ctx.set_line_width(3)
        ctx.stroke()


def lakshmi(ctx, x, y, sc, t=0.0):
    """A small brass idol on a stool: Goddess Lakshmi on a lotus with her owl (vahana) beside her."""
    ctx.rectangle(x - 150 * sc, y - 20 * sc, 300 * sc, 40 * sc)    # stool top + legs
    fill_stroke(ctx, '#8a5a34', 4, LINE)
    for dx in (-130, 110):
        ctx.rectangle(x + dx * sc, y + 20 * sc, 20 * sc, 160 * sc)
        fill_stroke(ctx, '#6e4526', 3, LINE)
    ctx.set_source(rad_grad(x, y - 210 * sc, 10, 230 * sc, [(0, (1, 0.85, 0.45, 0.5)), (1, (1, 0.8, 0.4, 0))]))
    ctx.arc(x, y - 210 * sc, 230 * sc, 0, 2 * math.pi)
    ctx.fill()
    ellipse(ctx, x - 20 * sc, y - 300 * sc, 80 * sc, 80 * sc)   # halo
    fill_stroke(ctx, (0.98, 0.8, 0.35, 0.8), 3, LINE)
    for k in range(7):   # lotus
        a = math.pi * (0.1 + 0.8 * k / 6)
        px, py = x - 20 * sc - math.cos(a) * 70 * sc, y - 30 * sc - math.sin(a) * 34 * sc
        ellipse(ctx, px, py, 26 * sc, 34 * sc)
        fill_stroke(ctx, '#f08aa8', 3, LINE)
    poly(ctx, [(x - 75 * sc, y - 60 * sc), (x + 35 * sc, y - 60 * sc), (x + 10 * sc, y - 250 * sc), (x - 50 * sc, y - 250 * sc)])
    ctx.set_source(lin_grad(x - 75 * sc, 0, x + 35 * sc, 0, [(0, '#c0303a'), (1, '#8c1f2a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.move_to(x - 62 * sc, y - 110 * sc)
    ctx.line_to(x + 22 * sc, y - 110 * sc)
    setc(ctx, '#f0c040')
    ctx.set_line_width(8 * sc)
    ctx.stroke()
    ellipse(ctx, x - 20 * sc, y - 290 * sc, 40 * sc, 44 * sc)   # head
    fill_stroke(ctx, '#e0a85a', 3, LINE)
    for side in (-1, 1):   # calm closed eyes and a gentle smile
        ctx.arc(x - 20 * sc + side * 14 * sc, y - 292 * sc, 7 * sc, 0.1 * math.pi, 0.9 * math.pi)
        setc(ctx, LINE)
        ctx.set_line_width(2.5 * sc)
        ctx.stroke()
    ctx.arc(x - 20 * sc, y - 278 * sc, 10 * sc, 0.2 * math.pi, 0.8 * math.pi)
    ctx.stroke()
    poly(ctx, [(x - 50 * sc, y - 320 * sc), (x - 20 * sc, y - 380 * sc), (x + 10 * sc, y - 320 * sc)])   # crown
    fill_stroke(ctx, '#f2c94c', 3, LINE)
    ellipse(ctx, x - 20 * sc, y - 286 * sc, 4 * sc, 4 * sc)
    setc(ctx, '#c0303a')
    ctx.fill()
    barn_owl(ctx, x + 95 * sc, y - 20 * sc, 0.42 * sc, t, look=(-0.5, 0))   # the vahana


def cage(ctx, x, y, sc, t=0.0, door=0.0, owl=1.0, sad=1.0):
    """Small bamboo cage on a market table. door 0 shut .. 1 open."""
    if owl > 0.01:
        barn_owl(ctx, x, y - 12 * sc, 0.5 * sc, t, sad=sad, eye=0.8)
    for k in range(9):
        xx = x - 150 * sc + k * 37.5 * sc
        if door > 0.05 and 2 <= k <= 6:
            continue
        ctx.move_to(xx, y)
        ctx.line_to(xx, y - 330 * sc)
        setc(ctx, '#b8935a')
        ctx.set_line_width(7 * sc)
        ctx.stroke()
    for yy in (0, -330):
        ctx.rectangle(x - 160 * sc, y + yy * sc - 8 * sc, 320 * sc, 16 * sc)
        fill_stroke(ctx, '#8a6a3a', 3, LINE)
    if door > 0.05:   # the front door swings open to the right
        w = 150 * sc * (1 - door * 0.85)
        x0 = x - 75 * sc + 150 * sc
        for k in range(5):
            ctx.move_to(x0 + (k / 4) * w, y - 20 * sc)
            ctx.line_to(x0 + (k / 4) * w, y - 310 * sc)
            setc(ctx, '#c9a56a')
            ctx.set_line_width(6 * sc)
            ctx.stroke()
    ctx.move_to(x, y - 330 * sc)
    ctx.curve_to(x - 30 * sc, y - 400 * sc, x + 30 * sc, y - 400 * sc, x, y - 330 * sc)
    setc(ctx, '#8a6a3a')
    ctx.set_line_width(5 * sc)
    ctx.stroke()


PROPS.update(moonclouds=moon_clouds, diya=diya, nwall=neighbour_wall, lakshmi=lakshmi, cage=cage,
             owlbox=lambda ctx, x, y, sc, t=0.0, owl=0.0: owl_box(ctx, x, y, sc, t, owl))


# ------------------------------------------------------------------ the market (the serious part): muted, dusky
def market(ctx, t, **kw):
    ctx.rectangle(-400, -600, W + 800, H + 1200)
    ctx.set_source(lin_grad(0, -200, 0, 1300, [(0, '#2a2840'), (1, '#5a4a58')]))
    ctx.fill()
    for k in range(18):   # strings of Diwali lights, dim
        xx = -100 + k * 75
        yy = 330 + 40 * math.sin(k * 0.6)
        ellipse(ctx, xx, yy, 9, 9)
        setc(ctx, (1, 0.8, 0.4, 0.35 + 0.25 * math.sin(t * 2 + k)))
        ctx.fill()
    ctx.move_to(-100, 330)
    for k in range(18):
        ctx.line_to(-100 + k * 75, 330 + 40 * math.sin(k * 0.6))
    setc(ctx, (0.1, 0.1, 0.12, 0.6))
    ctx.set_line_width(3)
    ctx.stroke()
    for (x0, w, col) in ((-200, 420, '#4a3a48'), (260, 520, '#544050'), (820, 500, '#463844')):   # stall backs
        ctx.rectangle(x0, 520, w, 900)
        setc(ctx, col)
        ctx.fill()
        poly(ctx, [(x0 - 20, 520), (x0 + w + 20, 520), (x0 + w - 20, 440), (x0 + 20, 440)])   # awning
        setc(ctx, mix(col, '#9a6a5a', 0.4))
        ctx.fill()
    ctx.rectangle(-300, 1420, W + 600, 140)   # table
    ctx.set_source(lin_grad(0, 1420, 0, 1560, [(0, '#7a5a40'), (1, '#4a3424')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.rectangle(-300, 1560, W + 600, H)
    setc(ctx, '#2a2024')
    ctx.fill()


scisets.SETS['market'] = (market, None)
scisets.SETS['roofnight'] = (lambda ctx, t, **kw: rooftop(ctx, t, tod='night', **kw), None)

# ------------------------------------------------------------------ Kaalu's Lab boards
YEL, BLU, PNK, GRN = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.6, 0.6), (0.6, 0.95, 0.6)


def _chalk_owl_face(ctx, cx, cy, r, a):
    pts = []
    for i in range(41):
        u = i / 40 * 2 * math.pi
        pts.append((cx + r * math.sin(u), cy - r * 0.92 * math.cos(u)))
    chalk_line(ctx, pts, a, 7)
    heart = [(cx, cy - r * 0.55), (cx - r * 0.5, cy - r * 0.8), (cx - r * 0.85, cy - r * 0.4), (cx - r * 0.75, cy + r * 0.2),
             (cx - r * 0.35, cy + r * 0.65), (cx, cy + r * 0.85), (cx + r * 0.35, cy + r * 0.65), (cx + r * 0.75, cy + r * 0.2),
             (cx + r * 0.85, cy - r * 0.4), (cx + r * 0.5, cy - r * 0.8), (cx, cy - r * 0.55)]
    chalk_line(ctx, heart, a, 6, YEL)
    for side in (-1, 1):
        ellipse(ctx, cx + side * r * 0.35, cy - r * 0.05, r * 0.13, r * 0.14)
        setc(ctx, CHALK + (0.9 * a,))
        ctx.fill()
    chalk_line(ctx, [(cx - r * 0.08, cy + r * 0.15), (cx, cy + r * 0.38), (cx + r * 0.08, cy + r * 0.15)], a, 5)


def board_ears(ctx, t, k):
    ctext(ctx, 'HOW USTAD HEARS IN THE DARK', 540, 420, 54, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    cx, cy, r = 470, 800, 230
    _chalk_owl_face(ctx, cx, cy, r, a)
    b = smooth(k * 6 - 1.3)
    ehi, elo = (cx - r * 0.95, cy - r * 0.45), (cx + r * 0.95, cy + r * 0.25)
    for (ex, ey), col in ((ehi, YEL), (elo, BLU)):
        ellipse(ctx, ex, ey, 26, 34)
        setc(ctx, col + (0.95 * b,))
        ctx.fill()
    ctext(ctx, 'ear HIGH', ehi[0] + 10, ehi[1] - 60, 42, b, col=YEL)
    ctext(ctx, 'ear LOW', elo[0] + 20, elo[1] + 80, 42, b, col=BLU)
    # a mouse at the bottom right, squeaking; sound rings spread out
    c = smooth(k * 6 - 2.4)
    mx, my = 860, 1330
    ellipse(ctx, mx, my, 44, 26)
    ellipse(ctx, mx - 34, my - 22, 14, 14)
    setc(ctx, CHALK + (0.9 * c,))
    ctx.set_line_width(5)
    ctx.stroke()
    chalk_line(ctx, [(mx + 42, my), (mx + 90, my - 20), (mx + 120, my + 10)], c, 4)
    for j in range(4):
        rr = ((t * 160 + j * 110) % 440) + 40
        ctx.arc(mx, my, rr, math.pi * 1.0, math.pi * 1.5)
        setc(ctx, (1, 1, 1, 0.5 * c * (1 - rr / 480)))
        ctx.set_line_width(5)
        ctx.stroke()
    d = smooth(k * 6 - 3.3)
    chalk_line(ctx, [(mx - 40, my - 30), elo], d, 5, BLU)
    chalk_line(ctx, [(mx - 40, my - 30), ehi], d, 5, YEL)
    ctext(ctx, 'arrives first', 760, 1120, 38, d, col=BLU)
    ctext(ctx, 'a tiny bit later', 250, 1180, 38, d, col=YEL)
    e = smooth(k * 6 - 4.3)
    ctext(ctx, 'Finds a mouse in total darkness!', 540, 1500, 50, e, col=GRN)


def board_feather(ctx, t, k):
    ctext(ctx, 'SILENT WINGS', 540, 420, 60, smooth(k * 6))
    for side, col, lab, comb in ((-1, YEL, 'OWL', True), (1, PNK, 'PIGEON', False)):
        a = smooth(k * 6 - 0.6 - (side + 1) * 0.9)
        x = 540 + side * 230
        spine = [(x, 1250), (x + 10, 1000), (x + 30, 760), (x + 60, 560)]
        chalk_line(ctx, spine, a, 6)
        for i in range(14):
            u = i / 13
            sx, sy = x + 10 + 50 * u, 1180 - 600 * u
            L = 120 * math.sin(math.pi * (0.15 + 0.8 * u))
            for dd in (-1, 1):
                ex = sx + dd * L
                chalk_line(ctx, [(sx, sy), (ex, sy - 50)], a, 4, col)
                if comb and dd == -1:   # the comb-like fringe on the leading edge
                    for f in range(3):
                        chalk_line(ctx, [(ex + f * 10, sy - 50 + f * 4), (ex + f * 10 - 22, sy - 70 + f * 4)], a, 3, col)
        ctext(ctx, lab, x, 1340, 52, a, col=col)
    b = smooth(k * 6 - 3.4)
    ctext(ctx, 'comb-like edges', 300, 520, 40, b, col=YEL)
    ctext(ctx, 'shhh...', 300, 1440, 56, b, col=YEL)
    flap = b * (0.6 + 0.4 * abs(math.sin(t * 6)))
    ctext(ctx, 'FLAP! FLAP!', 780, 1440, 56, flap, col=PNK)


def board_turn(ctx, t, k):
    ctext(ctx, 'HEAD TURN', 540, 420, 60, smooth(k * 6))
    for (cx, cy, deg, col, lab, rr) in ((540, 860, 270, YEL, 'USTAD: about 270°', 260), (540, 1350, 180, BLU, 'YOU: about 180°', 120)):
        a = smooth(k * 5 - (0.5 if deg == 270 else 2.2))
        ellipse(ctx, cx, cy, rr * 0.45, rr * 0.45)
        setc(ctx, CHALK + (0.9 * a,))
        ctx.set_line_width(6)
        ctx.stroke()
        chalk_line(ctx, [(cx, cy - rr * 0.45), (cx, cy - rr * 0.62)], a, 6)   # nose/beak points up
        sweep = math.radians(deg) * smooth(k * 5 - (1.0 if deg == 270 else 2.6))
        pts = [(cx + rr * math.sin(-sweep / 2 + sweep * i / 40), cy - rr * math.cos(-sweep / 2 + sweep * i / 40)) for i in range(41)]
        chalk_line(ctx, pts, a, 6, col)
        ctext(ctx, lab, cx, cy + rr + 70, 46, a, col=col)
    c = smooth(k * 5 - 3.6)
    ctext(ctx, "(don't try it)", 830, 1560, 40, c, col=PNK)


def board_rats(ctx, t, k):
    ctext(ctx, 'FREE PEST CONTROL', 540, 420, 58, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    _chalk_owl_face(ctx, 220, 640, 110, a)
    n = int(1000 * smooth((k - 0.12) / 0.6))
    ctext(ctx, f'{n:,}', 640, 640, 120, a, col=YEL)
    ctext(ctx, 'rats & mice a year', 640, 730, 44, a, col=YEL)
    shown = int(60 * smooth((k - 0.12) / 0.6))
    for i in range(60):   # each chalk mouse = about 17 of them
        if i >= shown:
            break
        x, y = 190 + (i % 10) * 78, 860 + (i // 10) * 78
        ellipse(ctx, x, y, 24, 14)
        setc(ctx, CHALK + (0.85,))
        ctx.set_line_width(4)
        ctx.stroke()
        chalk_line(ctx, [(x + 22, y), (x + 40, y - 12)], 1, 3)
    b = smooth(k * 6 - 4.0)
    for j in range(5):   # wheat that stays safe
        x = 240 + j * 150
        chalk_line(ctx, [(x, 1460), (x, 1320)], b, 5, YEL)
        for g in range(4):
            ellipse(ctx, x + (-1) ** g * 14, 1330 + g * 22, 10, 16)
            setc(ctx, YEL + (0.9 * b,))
            ctx.fill()
    ctext(ctx, "Farmers' best friend", 540, 1540, 56, b, col=GRN)


scisets.BOARDS.update(ears=board_ears, feather=board_feather, turn=board_turn, rats=board_rats)


# ------------------------------------------------------------------ fx helpers
def lallan_cap(x, y, scale, lean=0.0):
    """Lallan's dark skullcap and shades, drawn over his head (fx runs after actors)."""
    def f(ctx, tl, tg, d):
        P = PEOPLE['lallan']
        s = scale * CAST['lallan']['size']
        m = body_metrics(P, x, y, s, tg + (sum(map(ord, 'lallan')) % 10) * 0.7)
        hr, hy = m['hr'], m['head_y']
        ctx.save()
        ctx.arc(x, hy - hr * 0.1, hr * 1.02, math.pi * 1.05, math.pi * 1.95)
        ctx.close_path()
        fill_stroke(ctx, '#2b2b30', 4 * s, LINE)
        for side in (-1, 1):   # shades, at night (that's how you know)
            ellipse(ctx, x + side * hr * 0.38, hy + hr * 0.05, hr * 0.3, hr * 0.2)
            fill_stroke(ctx, '#121216', 3 * s, LINE)
        ctx.move_to(x - hr * 0.1, hy + hr * 0.02)
        ctx.line_to(x + hr * 0.1, hy + hr * 0.02)
        setc(ctx, '#121216')
        ctx.set_line_width(4 * s)
        ctx.stroke()
        ctx.restore()
    return f


def net_prop(tl, d):
    def p(ctx, hands, s, lw, t):
        hx, hy = hands[1]
        tip = (hx + 60 * s, hy - 300 * s)
        ctx.move_to(hx, hy)
        ctx.line_to(*tip)
        setc(ctx, '#7a5a3a')
        ctx.set_line_width(10 * s)
        ctx.stroke()
        ellipse(ctx, tip[0] + 10 * s, tip[1] - 70 * s, 70 * s, 80 * s)
        setc(ctx, (0.9, 0.9, 0.9, 0.7))
        ctx.set_line_width(4 * s)
        ctx.stroke()
        for k in range(-3, 4):
            ctx.move_to(tip[0] + 10 * s + k * 18 * s, tip[1] - 140 * s)
            ctx.line_to(tip[0] + 10 * s + k * 18 * s, tip[1])
        setc(ctx, (0.9, 0.9, 0.9, 0.35))
        ctx.set_line_width(2 * s)
        ctx.stroke()
        sx, sy = hands[0]   # the sack
        ellipse(ctx, sx, sy + 70 * s, 60 * s, 80 * s)
        fill_stroke(ctx, '#b49a6a', lw, LINE)
        ctx.move_to(sx - 20 * s, sy)
        ctx.line_to(sx + 20 * s, sy)
        setc(ctx, LINE)
        ctx.stroke()
    return p


def broom_prop(tl, d):
    def p(ctx, hands, s, lw, t):
        hx, hy = hands[1]
        a = -1.0 + 0.35 * math.sin(t * 9)
        ex, ey = hx + math.cos(a) * 200 * s, hy + math.sin(a) * 200 * s
        ctx.move_to(hx - math.cos(a) * 40 * s, hy - math.sin(a) * 40 * s + 20 * s)
        ctx.line_to(ex, ey)
        setc(ctx, LINE)
        ctx.set_line_width(14 * s)
        ctx.stroke_preserve()
        setc(ctx, '#e8c070')
        ctx.set_line_width(8 * s)
        ctx.stroke()
        for j in range(-5, 6):   # jhaadu bristles fan out
            ctx.move_to(ex, ey)
            ctx.line_to(ex + math.cos(a + j * 0.07) * 150 * s, ey + math.sin(a + j * 0.07) * 150 * s)
        setc(ctx, '#f0d080')
        ctx.set_line_width(6 * s)
        ctx.stroke()
    return p


def hand_open(t0, t1):
    """A hand reaching in from the right to open the cage door."""
    def f(ctx, tl, tg, d):
        k = smooth((tl - t0) / max(t1 - t0, 0.1))
        back = smooth((tl - t1 - 0.6) / 0.8)
        x = lerp(1300, 760, k) + back * 500
        y = 1270
        ctx.rectangle(x + 40, y - 46, 700, 92)
        fill_stroke(ctx, '#3d6fa0', 4, LINE)   # sleeve
        ellipse(ctx, x, y, 70, 46)
        fill_stroke(ctx, '#c08a5c', 4, LINE)
        for j in range(4):
            ellipse(ctx, x - 62, y - 30 + j * 20, 22, 10)
            fill_stroke(ctx, '#c08a5c', 3, LINE)
    return f


def phone_card(t0):
    def f(ctx, tl, tg, d):
        a = smooth((tl - t0) / 0.6)
        if a < 0.01:
            return
        ctx.save()
        ctx.identity_matrix()
        x, y, w, h = 300, 560 + (1 - a) * 200, 480, 780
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
        barn_owl(ctx, x + w / 2, y + 400, 0.62, tg)
        for txt, yy, sz, col in (('SEEN AN OWL', y + 450, 46, '#ffffff'), ('BEING SOLD?', y + 505, 46, '#ffffff'),
                                 ('Report it to the', y + 590, 34, '#cfe8d6'), ('Forest Department', y + 635, 40, '#ffe08a'),
                                 ('or Wildlife Crime', y + 690, 32, '#cfe8d6'), ('Control Bureau', y + 728, 32, '#cfe8d6')):
            scisets._text(ctx, txt, x + w / 2, yy, sz, col, font='Inter', alpha=a, weight=1)
        ctx.restore()
    return f


def both(*fs):
    def f(ctx, tl, tg, d):
        for g in fs:
            g(ctx, tl, tg, d)
    return f


# ------------------------------------------------------------------ the episode
EP = Episode(
    id='wos09', title="Don't Call Him Ullu", subtitle='The Ways of Superstitions · Episode 9',
    nugget="Hoo-hoo! Who is the smartest one on this roof?",
    nugget_sub="Kaalu's Rule #9. Every owl in India is protected by law.",
    source='', tod='night', rain=False, seed=19,
    quotes=[("One barn owl can eat around 1,000 rats and mice a year.", "Barn owl diet studies; Audubon"),
            ("All Indian owl species are protected under the Wildlife (Protection) Act, 1972.", "TRAFFIC India, owl trade advisories")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('p1', 'pappu', "[shock]Arre baap re! Ullu! On our roof! [scared]Bad omen! Bad omen!"),
    ('k1', 'kaalu', "[sarcastic]Relax, Chacha. [neutral]That's Ustad. My night-shift colleague."),
    ('p2', 'pappu', "[upset]Owls are unlucky! [sure]And everybody knows, ullu means fool!"),
    ('l1', 'lallan', "[thinking]Pappu-ji... Diwali is coming. [sure]Catch it. Some babas say owls bring wealth."),
    ('t1', 'tara', "[curious]Hmm... wait. [question]How do we know any of that?"),
    ('k2', 'kaalu', "Ustad's ears are at different heights. [surprised]One is higher than the other!"),
    ('k3', 'kaalu', "So a squeak reaches each ear at a slightly different moment. [sure]He can find a mouse in total darkness... just by listening."),
    ('k4', 'kaalu', "His feathers have soft, comb-like edges. [wonder]So he flies almost silently."),
    ('k5', 'kaalu', "[surprised]And he can turn his head way further than you can. [sarcastic]Don't try it, Chacha."),
    ('k6', 'kaalu', "One barn owl can eat around a thousand rats and mice a year. [sure]Free pest control for farmers."),
    ('k7', 'kaalu', "[sarcastic]Fool? [sure]He's the smartest one on this roof. [sarcastic]Present company included."),
    ('d1', 'dadi', "[kind]Arre beta, owls come out at night. They screech. They stare."),
    ('d2', 'dadi', "People feared the dark... [sad]so they feared the owl."),
    ('d3', 'dadi', "[joy]But look! The owl is the vahana of Lakshmi Maa!"),
    ('k8', 'kaalu', "Exactly. [sarcastic]Calling a genius ullu... is the most ullu thing you can do."),
    ('k9', 'kaalu', "[disappointed]But here's where a superstition stops being funny."),
    ('k10', 'kaalu', "Every year around Diwali, owls are caught and sold for so-called luck rituals. [sad]Caged. Hurt. Many die."),
    ('k11', 'kaalu', "[sure]In India, every owl species is protected by law. Catching or selling one is a crime."),
    ('k12', 'kaalu', "If you see it, don't stay quiet. [sure]Report it to the forest department."),
    ('p3', 'pappu', "[angry]Lallan! Out! Jaao! [upset]And take your net with you!"),
    ('l2', 'lallan', "[scared]Arre, arre... going, going!"),
    ('t2', 'tara', "[joy]Welcome home, Ustad!"),
    ('p4', 'pappu', "[scared]Goodnight... [kind]Ustad-ji."),
    ('k13', 'kaalu', "Kaalu's Rule number nine. A superstition isn't harmless if someone else pays the price."),
    ('k14', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Superstitions."),
])

FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0), tod='dusk')
NIGHT = (0.86, 0.9, 1.08)
SKY = [('moonclouds', 0, 180, 1.0)]
OWL_PERCH = (540, 585, 1.0)


def land(t0, t1):
    def path(tl, d):
        k = smooth((tl - t0) / (t1 - t0))
        return lerp(1250, 540, k), lerp(150, 585, k) - math.sin(k * math.pi) * 120, 1.0
    return path


# ---- title: night roof, Ustad glides in silently and lands on the tank
EP.shot('title', dur=7.4, set='roofnight', tod='night', tint=NIGHT, cam=move((540, 900, 0.95), (540, 860, 1.05)), music='intro',
        props_back=SKY,
        fx=owl_at(land(4.2, 6.6), wings=lambda tl, d: 1.0 if tl < 6.3 else max(0.0, 1 - (tl - 6.3) / 0.4),
                  turn=lambda tl, d: 0.0),
        actors=[Actor('kaalu', 'sit', at=(880, 1760), scale=0.8, eye=0.6, smile=0.3, look=(-0.4, -0.6))])

# ---- cold open: the owl slowly turns its head to Pappu; Pappu screams and hides behind Dadi
EP.shot('roof', lines=['p1', 'k1'], pre=1.6, post=0.6, set='roofnight', tod='night', tint=NIGHT, music='playful',
        sub='lower_mid',   # captions on the tank, under the owl they talk about
        props_back=SKY, card='USTAD · Barn owl · Night shift',
        cam=move((540, 980, 0.92), (520, 1040, 1.0), shake=lambda tl, d: 0.6 if 1.5 < tl < 2.3 else 0),
        sfx=[(0.6, 'screech_owl'), (1.5, 'boing')],
        fx=owl_at(lambda tl, d: OWL_PERCH, turn=lambda tl, d: -smooth(tl / 1.4) * 0.9, look=(-0.6, 0.3)),
        actors=[Actor('pappu', 'stand', at=(640, 1880), scale=0.85, arms='cover_eyes', expr='shock', sweat=1.0,
                      jump=lambda tl, d: 0.4 if 1.5 < tl < 1.9 else 0, shake=lambda tl, d: 0.4 if tl < d - 2 else 0,
                      look=(-0.3, -0.6), turn=-0.2),
                Actor('dadi', 'stand', at=(440, 1900), scale=0.83, arms='hips', expr=lambda tl, d: 'smug' if tl > 2.5 else 'neutral',
                      look=(0.3, -0.6), turn=0.2),
                Actor('kaalu', 'sit', at=(890, 1760), scale=0.8, eye=0.7, smile=0.4, look=(-0.6, -0.2))])

# ---- the belief, and the danger: Lallan peeks over the neighbour's wall with a net and a sack
EP.shot('lallan', lines=['p2', 'l1', 't1'], pre=0.4, post=0.6, set='roofnight', tod='night', tint=NIGHT, music='tension',
        props_back=SKY,
        cam=move((620, 1250, 1.0), (660, 1300, 1.08)),
        fx=both(owl_at(lambda tl, d: OWL_PERCH, turn=0.6, look=(0.6, 0.3)),
                lambda ctx, tl, tg, d: (neighbour_wall(ctx, 700, 1560, 1.0, tg), diya(ctx, 760, 1528, 0.9, tg), diya(ctx, 1180, 1528, 0.9, tg)),
                lallan_cap(930, 1880, 0.95)),
        actors=[Actor('pappu', 'stand', at=(300, 1900), scale=1.0, arms=lambda tl, d: 'point_up' if tl < 3.0 else 'chin',
                      expr=lambda tl, d: 'angry' if tl < 3.0 else 'thinking', look=(0.4, -0.3), turn=0.2),
                Actor('tara', 'stand', at=(560, 1960), scale=0.95, arms='book', book=True,
                      expr=lambda tl, d: 'worried' if tl < d - 3.5 else 'curious', look=(0.6, -0.3), turn=0.2),
                Actor('lallan', 'stand', at=(930, 1880), scale=0.95, arms='grip', expr='smug', prop=net_prop,
                      look=(-0.7, 0.0), turn=-0.3, lean=lambda tl, d: -0.05 + 0.03 * math.sin(tl * 2))])

# ---- Kaalu's Lab
EP.shot('lab_ears', lines=['k2', 'k3'], pre=1.0, post=1.2, board='ears', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_feather', lines=['k4'], pre=0.4, post=1.0, board='feather', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_turn', lines=['k5'], pre=0.4, post=1.0, board='turn', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_rats', lines=['k6', 'k7'], pre=0.4, post=1.2, board='rats', k=FILL, sfx=[(0.5, 'chalk')],
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? Dadi, a spooky night tree, and Lakshmi's owl
EP.shot('spooky', lines=['d1', 'd2'], pre=0.6, post=0.6, set='flash', traveller=0.0, eyes=1.0, tint=(0.8, 0.8, 1.0),
        music='sad', fade=True, cam=move((560, 1100, 1.0), (700, 1250, 1.18)), sfx=[(1.0, 'screech_owl')])
EP.shot('vahana', lines=['d3', 'k8'], pre=0.5, post=0.8, set='courtyard', tod='dusk', music='calm', fade=True,
        cam=move((480, 1300, 1.05), (460, 1300, 1.15)),
        props_front=[('lakshmi', 330, 1560, 1.0)],
        actors=[Actor('dadi', 'stand', at=(620, 1880), scale=0.97, arms='give', expr='kind', look=(-0.6, 0.1), turn=-0.25),
                Actor('tara', 'stand', at=(880, 1940), scale=0.95, arms='book', book=True, expr='happy', look=(-0.8, -0.2), turn=-0.3),
                Actor('kaalu', 'sit', at=(120, 1760), scale=0.75, eye=0.6, smile=0.45, look=(0.5, -0.3))])

# ---- the serious part: caged owls at a market, the law, a hand opening the cage
EP.shot('cage', lines=['k9', 'k10'], pre=0.8, post=0.8, set='market', tod='dusk', tint=(0.82, 0.82, 0.9), music='sad', fade=True,
        cam=move((540, 1250, 1.15), (540, 1270, 1.28)),
        props_front=[('cage', 320, 1430, 1.0), ('cage', 760, 1430, 1.0)])
EP.shot('law', lines=['k11'], pre=0.4, post=1.0, set='market', tod='dusk', tint=(0.82, 0.82, 0.9),
        card='All Indian owls are protected · Wildlife (Protection) Act, 1972', sfx=[(0.4, 'stamp')],
        cam=fixed(540, 1270, 1.28), props_front=[('cage', 320, 1430, 1.0), ('cage', 760, 1430, 1.0)])
EP.shot('free', lines=['k12'], pre=0.6, post=1.6, set='market', tod='dusk', tint=(0.9, 0.9, 0.95), music='reveal',
        cam=fixed(540, 1180, 1.0),
        props_front=[('cage', 540, 1430, 1.2, {'door': ease(0, 1, 1.0, 1.8), 'owl': lambda tl, d: 1.0 if tl < 2.0 else 0.0,
                                               'sad': ease(1, 0, 0.6, 1.8)})],
        fx=both(hand_open(0.2, 1.4),
                owl_at(lambda tl, d: (lerp(540, 300, smooth((tl - 2.0) / 2.0)), lerp(1418, 300, smooth((tl - 2.0) / 2.0)),
                                      0.6), wings=lambda tl, d: 1.0 if tl > 2.0 else 0.0),
                phone_card(4.2)))

# ---- punchline: Pappu shoos Lallan away; Tara and Pappu nail an owl box to the tank; Ustad moves in
EP.shot('shoo', lines=['p3', 'l2'], pre=0.4, post=0.6, set='roofnight', tod='night', tint=NIGHT, music='finale',
        props_back=SKY, cam=move((620, 1260, 0.95), (700, 1260, 0.95)),
        fx=both(lambda ctx, tl, tg, d: neighbour_wall(ctx, 760, 1560, 1.0, tg), lallan_cap(980, 1880, 0.95)),
        sfx=[(0.3, 'footsteps')],
        actors=[Actor('lallan', 'sit', at=(980, 1880), scale=0.95, arms='up', expr='shock', look=(-0.6, -0.2), turn=-0.3,
                      shake=lambda tl, d: 0.6 if tl > d - 2.5 else 0),
                Actor('pappu', 'walk', at=(250, 1900), to=(620, 1900), move=(0.2, 2.4), scale=1.0, arms='point_r', prop=broom_prop,
                      expr='angry', look=(0.6, 0.0))])
EP.shot('box', lines=['t2', 'p4'], pre=1.6, post=1.0, set='roofnight', tod='night', tint=NIGHT, music='calm',
        props_back=SKY, cam=move((540, 1250, 0.95), (540, 1220, 1.02)), sfx=[(0.2, 'knock')],
        props_front=[('owlbox', 540, 1250, 1.0, {'owl': ease(0, 1, 1.2, 1.8)})],
        actors=[Actor('tara', 'stand', at=(330, 1940), scale=0.95, arms='cheer', expr='joy', look=(0.3, -0.6), turn=0.2),
                Actor('pappu', 'stand', at=(760, 1900), scale=1.0, arms='wave', wave=1.0, expr=lambda tl, d: 'worried' if tl < d - 1.6 else 'happy',
                      look=(-0.2, -0.7), turn=-0.2, sweat=0.6)])

# ---- Kaalu's Rule
EP.shot('end', lines=['k13', 'k14'], pre=0.8, post=3.0, set='roofnight', tod='night', tint=(0.85, 0.88, 1.0), music='wise',
        props_back=SKY, props_front=[('owlbox', 540, 1250, 1.0, {'owl': 1.0})],
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
