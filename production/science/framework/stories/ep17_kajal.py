"""The Ways of Science, Season 2, Episode 17: The Kajal Shield (kajal/surma in a newborn's eyes against nazar;
some traditional surma contains lead).

Everything new for this episode (Lallan's baby, the gully aunty and the young mother, the surma pot and kajal pencil,
the night-room flashback set, three Lab boards, Lallan's and the aunty's voices and the new Hindi words) is registered
from this file into the framework's tables at import time, so the shared framework code is untouched.
"""
import math
from wos.engine import *
from wos import scisets, voices, hindi, people
from wos.scisets import ctext, chalk_line, _rng, CHALK

# ------------------------------------------------------------------ new Hindi words
hindi.WORDS.update({'surma': 'सुरमा', 'lagegi': 'लगेगी', 'kajal': 'काजल', 'lallan': 'लल्लन', 'bas': 'बस',
                    'munna': 'मुन्ना', 'chhota': 'छोटा', 'sa': 'सा'})
hindi.EDGE.update({'surma': 'Soor-maa', 'kajal': 'Kaa-jul'})

# ------------------------------------------------------------------ cast: Lallan (from ep 9), the gully aunty, the young mother
voices.VOICES['lallan'] = dict(voice='hm_omega', accent='in', speed=1.0, pitch=0.94, formant='shifted',
                               eq='highpass=f=80,equalizer=f=2500:t=q:w=1.2:g=2', gain_db=1.5)
voices.VOICES['aunty'] = dict(voice='hf_alpha', accent='in', speed=1.06, pitch=0.98, formant='shifted',
                              eq='highpass=f=90,equalizer=f=2800:t=q:w=1.2:g=2.5', gain_db=1.5)
people.PEOPLE['lallan'] = dict(people.PAPPU, name='lallan', height=860, head=108, shoulder=96, hip=84, belly=0.0,
                               skin='#a36a40', skin_shade='#7f4e2c', skin_light='#c58a5c', blush='#b9644a',
                               hair='#1a1410', hair_light='#3a3028', style=None, mustache=True,
                               top='#e9e2d0', top_shade='#c9c0aa', top_print='#c9c0aa', check=False, top_len=0.55,
                               bottom='#3b3a44', bottom_shade='#2a2930', shoe='#2b2018', shoe2='#2b2018', pen=False,
                               iris='#2a1a10', eye_size=0.92, brow='#120c08')
people.PEOPLE['aunty'] = dict(people.DADI, name='aunty', height=760, head=108, shoulder=96, hip=110,
                              skin='#c28a5e', skin_shade='#9c6640', skin_light='#dca77a', blush='#d0705a',
                              hair='#1c1410', hair_light='#4a3428', style='bun', glasses=False, bindi=True,
                              top='#2e7d4f', top_shade='#1f5c39', top_print='#2e7d4f',
                              saree_col='#e85d8a', saree_shade='#c2416c', border='#f2c94c', border2='#2e7d4f',
                              iris='#2a1a10', eye_size=1.0, brow='#1c1410', wrinkles=False, hunch=0.0)
people.PEOPLE['maa'] = dict(people.DADI, name='maa', height=740, head=106, shoulder=84, hip=88,
                            skin='#b9805a', skin_shade='#946040', skin_light='#d6a07a', blush='#d0705a',
                            hair='#16100c', hair_light='#3a2a20', style='bun', glasses=False, bindi=True,
                            top='#d9a03a', top_shade='#b07c20', top_print='#d9a03a',
                            saree_col='#f0d8a0', saree_shade='#d0b478', border='#b0263a', border2='#d9a03a',
                            iris='#2a1a10', eye_size=1.05, brow='#16100c', wrinkles=False, hunch=0.04)
for _k, _v, _c in (('lallan', 'lallan', '#c9e6a0'), ('aunty', 'aunty', '#ffb3d0'), ('maa', 'aunty', '#ffd9a8')):
    PEOPLE[_k] = people.PEOPLE[_k]
    CAST[_k] = dict(pal=None, kind='human', voice=_v, size=1.26, sub=_c)


# ------------------------------------------------------------------ the baby
def baby(ctx, x, y, s, t=0.0, eyes=1.0, smile=0.6, dot=0.0, reach=0.0, kick=1.0):
    """Swaddled newborn lying across the arms; (x, y) = centre of the bundle. reach 0..1 lifts a tiny arm up-right."""
    ctx.save()
    wig = math.sin(t * 5) * 0.05 * kick
    ctx.translate(x, y)
    ctx.rotate(-0.12 + wig)
    # swaddle
    ellipse(ctx, 18 * s, 6 * s, 92 * s, 52 * s)
    ctx.set_source(rad_grad(0, -20 * s, 5 * s, 110 * s, [(0, '#fff6d8'), (1, '#f2c66a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    for k in range(3):   # swaddle folds
        ctx.move_to(-20 * s + k * 34 * s, -38 * s)
        ctx.curve_to(0 + k * 34 * s, 0, -10 * s + k * 34 * s, 30 * s, 10 * s + k * 34 * s, 50 * s)
        setc(ctx, (0.75, 0.55, 0.25, 0.5))
        ctx.set_line_width(3 * s)
        ctx.stroke()
    # head
    hx, hy = -66 * s, -18 * s
    ellipse(ctx, hx, hy, 44 * s, 42 * s)
    ctx.set_source(rad_grad(hx - 10 * s, hy - 14 * s, 4 * s, 50 * s, [(0, '#e7ad7c'), (1, '#b97a4c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    # wisp of hair
    ctx.move_to(hx - 6 * s, hy - 40 * s)
    ctx.curve_to(hx + 6 * s, hy - 58 * s, hx + 18 * s, hy - 44 * s, hx + 8 * s, hy - 36 * s)
    setc(ctx, '#2a1a14')
    ctx.set_line_width(4 * s)
    ctx.stroke()
    # ear and the black dot behind it
    ellipse(ctx, hx + 34 * s, hy + 4 * s, 9 * s, 12 * s)
    fill_stroke(ctx, '#c98a5c', 3 * s, LINE)
    if dot > 0.01:
        ellipse(ctx, hx + 44 * s, hy - 10 * s, 6 * s * dot, 6 * s * dot)
        setc(ctx, '#0b0b0b')
        ctx.fill()
    # cheeks
    for dx in (-22, 14):
        ellipse(ctx, hx + dx * s, hy + 12 * s, 9 * s, 6 * s)
        setc(ctx, (0.9, 0.45, 0.4, 0.35))
        ctx.fill()
    # eyes
    for dx in (-18, 8):
        ex, ey = hx + dx * s, hy - 2 * s
        if eyes > 0.4:
            ellipse(ctx, ex, ey, 6 * s, 7 * s * eyes)
            setc(ctx, '#1a1210')
            ctx.fill()
            ellipse(ctx, ex - 2 * s, ey - 3 * s, 2 * s, 2 * s)
            setc(ctx, (1, 1, 1, 0.95))
            ctx.fill()
        else:
            ctx.arc(ex, ey - 2 * s, 6 * s, 0.15 * math.pi, 0.85 * math.pi)
            setc(ctx, LINE)
            ctx.set_line_width(2.5 * s)
            ctx.stroke()
    # mouth
    if smile > 0.3:
        ctx.arc(hx - 5 * s, hy + 16 * s, 8 * s, 0.15 * math.pi, 0.85 * math.pi)
    else:
        ellipse(ctx, hx - 5 * s, hy + 20 * s, 4 * s, 3 * s)
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    # tiny arm (reaching)
    if reach > 0.01:
        ax, ay = hx + 40 * s, hy + 34 * s
        bx, by = ax + 60 * s * reach, ay - 70 * s * reach
        ctx.move_to(ax, ay)
        ctx.line_to(bx, by)
        setc(ctx, LINE)
        ctx.set_line_width(16 * s)
        ctx.stroke_preserve()
        setc(ctx, '#d39a6a')
        ctx.set_line_width(10 * s)
        ctx.stroke()
        ellipse(ctx, bx, by, 10 * s, 10 * s)
        fill_stroke(ctx, '#d39a6a', 3 * s, LINE)
    ctx.restore()


def baby_prop(**kw):
    """Actor prop: the baby held across both hands (people pass hands=[left, right])."""
    def wrap(tl, d):
        vals = {k: V(v, tl, d) for k, v in kw.items()}

        def p(ctx, hands, s, lw, t):
            x = (hands[0][0] + hands[1][0]) / 2
            y = (hands[0][1] + hands[1][1]) / 2 - 22 * s
            baby(ctx, x, y, s * 0.95, t, **vals)
        return p
    return wrap


def surma_pot(ctx, x, y, s, open_=1.0):
    """Little silver surma pot (surmedani) with its stick."""
    ellipse(ctx, x, y, 26 * s, 34 * s)
    ctx.set_source(rad_grad(x - 8 * s, y - 12 * s, 2 * s, 36 * s, [(0, '#ffffff'), (0.5, '#c9ccd4'), (1, '#7f8490')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ctx.rectangle(x - 7 * s, y - 50 * s, 14 * s, 18 * s)   # neck
    fill_stroke(ctx, '#aab0ba', 2.5 * s, LINE)
    for k in range(3):   # engraved rings
        ctx.arc(x, y + (k - 1) * 12 * s, 20 * s, 0.1 * math.pi, 0.9 * math.pi)
        setc(ctx, (0.4, 0.42, 0.48, 0.5))
        ctx.set_line_width(1.5 * s)
        ctx.stroke()


def surma_prop(tl, d):
    def p(ctx, hands, s, lw, t):
        lx, ly = hands[0]
        surma_pot(ctx, lx, ly - 20 * s, s)
        rx, ry = hands[1]   # the stick, black tip up
        ctx.move_to(rx, ry + 10 * s)
        ctx.line_to(rx + 10 * s, ry - 80 * s)
        setc(ctx, '#d8dbe2')
        ctx.set_line_width(5 * s)
        ctx.stroke()
        ellipse(ctx, rx + 10 * s, ry - 82 * s, 4 * s, 7 * s)
        setc(ctx, '#111111')
        ctx.fill()
    return p


def pencil_prop(tl, d):
    def p(ctx, hands, s, lw, t):
        rx, ry = hands[1]
        ctx.save()
        ctx.translate(rx, ry)
        ctx.rotate(-0.6)
        ctx.rectangle(-8 * s, -110 * s, 16 * s, 110 * s)
        fill_stroke(ctx, '#2b2b2b', 3 * s, LINE)
        ctx.rectangle(-8 * s, -110 * s, 16 * s, 18 * s)
        fill_stroke(ctx, '#d4af37', 2.5 * s, LINE)
        poly(ctx, [(-8 * s, -110 * s), (8 * s, -110 * s), (0, -134 * s)])
        fill_stroke(ctx, '#0b0b0b', 2 * s, LINE)
        ctx.restore()
    return p


def sweet_prop(tl, d):
    """A small box of laddoos held out in the right hand."""
    def p(ctx, hands, s, lw, t):
        rx, ry = hands[1]
        ctx.rectangle(rx - 50 * s, ry - 30 * s, 100 * s, 40 * s)
        fill_stroke(ctx, '#e04a3a', 3 * s, LINE)
        for k in range(3):
            ellipse(ctx, rx - 30 * s + k * 30 * s, ry - 38 * s, 15 * s, 15 * s)
            ctx.set_source(rad_grad(rx - 34 * s + k * 30 * s, ry - 44 * s, 2 * s, 16 * s, [(0, '#ffd27a'), (1, '#e89a2a')]))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(2.5 * s)
            ctx.stroke()
    return p


def oil_lamp(ctx, x, y, sc, t=0.0):
    ctx.set_source(rad_grad(x, y - 40 * sc, 4, 420 * sc, [(0, (1, 0.8, 0.45, 0.5)), (1, (1, 0.6, 0.2, 0))]))
    ctx.arc(x, y - 40 * sc, 420 * sc, 0, 2 * math.pi)
    ctx.fill()
    ctx.move_to(x - 40 * sc, y - 16 * sc)
    ctx.curve_to(x - 34 * sc, y + 14 * sc, x + 34 * sc, y + 14 * sc, x + 40 * sc, y - 16 * sc)
    ctx.close_path()
    fill_stroke(ctx, '#b0602c', 3 * sc, LINE)
    fl = 1 + 0.15 * math.sin(t * 13 + x)
    ctx.move_to(x, y - 18 * sc)
    ctx.curve_to(x - 11 * sc, y - 30 * sc, x - 4 * sc, y - 50 * sc * fl, x, y - 60 * sc * fl)
    ctx.curve_to(x + 4 * sc, y - 50 * sc * fl, x + 11 * sc, y - 30 * sc, x, y - 18 * sc)
    setc(ctx, '#ffd35a')
    ctx.fill()


def gully_wall(ctx, x, y, sc, t=0.0):
    """A low brick boundary wall Kaalu leaps onto."""
    ctx.rectangle(x, y, 420 * sc, 600 * sc)
    ctx.set_source(lin_grad(0, y, 0, y + 600 * sc, [(0, '#c4805e'), (1, '#9a5e44')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    for r in range(8):
        yy = y + r * 60 * sc
        ctx.move_to(x, yy)
        ctx.line_to(x + 420 * sc, yy)
        for c in range(5):
            xx = x + (c * 100 + (50 if r % 2 else 0)) * sc
            ctx.move_to(xx, yy)
            ctx.line_to(xx, yy + 60 * sc)
        setc(ctx, (0.3, 0.15, 0.1, 0.35))
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.rectangle(x - 10, y - 26 * sc, 440 * sc, 30 * sc)
    fill_stroke(ctx, '#d8a07e', 4, LINE)


PROPS.update(lamp=oil_lamp, gwall=gully_wall)


# ------------------------------------------------------------------ the night room (Dadi's flashback): old times, worried mother
def night_room(ctx, t, **kw):
    ctx.rectangle(-400, -600, W + 800, H + 1200)
    ctx.set_source(lin_grad(0, 0, 0, 1500, [(0, '#2b2540'), (1, '#4a3a4e')]))
    ctx.fill()
    # window with moon and stars
    ctx.rectangle(640, 420, 300, 380)
    ctx.set_source(lin_grad(0, 420, 0, 800, [(0, '#16183a'), (1, '#2a2f5a')]))
    ctx.fill_preserve()
    setc(ctx, '#6a4a34')
    ctx.set_line_width(18)
    ctx.stroke()
    ctx.move_to(790, 420)
    ctx.line_to(790, 800)
    ctx.move_to(640, 610)
    ctx.line_to(940, 610)
    ctx.set_line_width(10)
    ctx.stroke()
    ellipse(ctx, 870, 500, 38, 38)
    setc(ctx, '#f4ecc8')
    ctx.fill()
    r = _rng(17)
    for _ in range(10):
        ellipse(ctx, r.uniform(660, 920), r.uniform(440, 780), 3, 3)
        setc(ctx, (1, 1, 0.9, 0.5 + 0.4 * math.sin(t * 2 + _)))
        ctx.fill()
    # mud floor
    ctx.rectangle(-400, 1500, W + 800, H)
    ctx.set_source(lin_grad(0, 1500, 0, 2000, [(0, '#5a4034'), (1, '#3a2820')]))
    ctx.fill()
    # a shelf with pots
    ctx.rectangle(80, 860, 380, 20)
    fill_stroke(ctx, '#6a4a34', 3, LINE)
    for k, col in enumerate(('#a0522d', '#8a6a3a', '#b07040')):
        ellipse(ctx, 140 + k * 120, 820, 40, 42)
        fill_stroke(ctx, col, 3, LINE)


scisets.SETS['nightroom'] = (night_room, None)

# ------------------------------------------------------------------ Kaalu's Lab boards
YEL, BLU, PNK, GRN, RED = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (1, 0.6, 0.6), (0.6, 0.95, 0.6), (1, 0.4, 0.35)


def board_surma(ctx, t, k):
    ctext(ctx, "WHAT'S IN THE SURMA?", 540, 420, 58, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    # chalk pot on the left
    cx, cy = 260, 800
    pts = [(cx + 90 * math.sin(i / 40 * 2 * math.pi), cy + 110 * math.cos(i / 40 * 2 * math.pi)) for i in range(41)]
    chalk_line(ctx, pts, a, 7)
    chalk_line(ctx, [(cx - 22, cy - 108), (cx - 22, cy - 160), (cx + 22, cy - 160), (cx + 22, cy - 108)], a, 6)
    chalk_line(ctx, [(cx + 10, cy - 160), (cx + 40, cy - 290)], a, 5)
    ctext(ctx, 'surma', cx, cy + 180, 44, a)
    # zoom lens to the crystals
    b = smooth(k * 6 - 1.2)
    lx, ly, lr = 720, 800, 210
    chalk_line(ctx, [(cx + 90, cy - 40), (lx - lr * 0.9, ly - lr * 0.45)], b, 3, CHALK, 0.5)
    chalk_line(ctx, [(cx + 90, cy + 40), (lx - lr * 0.9, ly + lr * 0.45)], b, 3, CHALK, 0.5)
    pts = [(lx + lr * math.sin(i / 50 * 2 * math.pi), ly + lr * math.cos(i / 50 * 2 * math.pi)) for i in range(51)]
    chalk_line(ctx, pts, b, 7)
    r = _rng(4)
    for i in range(14):   # grey cubic crystals (galena)
        x, y = lx + r.uniform(-140, 120), ly + r.uniform(-140, 110)
        sz = r.uniform(26, 44)
        poly(ctx, [(x, y), (x + sz, y), (x + sz, y + sz), (x, y + sz)])
        setc(ctx, (0.72, 0.74, 0.78, 0.85 * b))
        ctx.fill_preserve()
        setc(ctx, (1, 1, 1, 0.8 * b))
        ctx.set_line_width(2.5)
        ctx.stroke()
        chalk_line(ctx, [(x, y), (x + sz * 0.35, y - sz * 0.35), (x + sz * 1.35, y - sz * 0.35), (x + sz, y)], b, 2)
    c = smooth(k * 6 - 2.4)
    pul = 1 + 0.05 * math.sin(t * 6)
    ctext(ctx, 'Pb', lx, ly + 330, int(150 * pul), c, col=RED)
    ctext(ctx, '= LEAD', lx, ly + 430, 56, c, col=RED)
    d = smooth(k * 6 - 3.4)
    ctext(ctx, 'galena = lead sulphide', 540, 1290, 48, d, col=YEL)
    ctext(ctx, 'Some surma contains lead', 540, 1390, 60, smooth(k * 6 - 4.2), col=PNK)


def board_leadbrain(ctx, t, k):
    ctext(ctx, "A CHILD'S GROWING BRAIN", 540, 420, 56, smooth(k * 6))
    a = smooth(k * 6 - 0.4)
    cx, cy = 540, 860
    # child's head outline (profile) and brain inside
    head = [(cx + 260 * math.cos(u) * (1 + 0.1 * math.sin(u)), cy + 250 * math.sin(u)) for u in
            [math.pi * (0.75 + 1.6 * i / 60) for i in range(61)]]
    chalk_line(ctx, head, a, 7)
    b = smooth(k * 6 - 1.0)
    glow = b * smooth(k * 6 - 2.0) * (0.55 + 0.35 * math.sin(t * 5))
    if glow > 0.01:
        ctx.set_source(rad_grad(cx, cy - 40, 10, 260, [(0, (1, 0.2, 0.15, 0.55 * glow)), (1, (1, 0.2, 0.15, 0))]))
        ctx.arc(cx, cy - 40, 260, 0, 2 * math.pi)
        ctx.fill()
    br = []
    for i in range(80):
        ang = i / 79 * 2 * math.pi
        rr = 150 + 12 * math.sin(ang * 9)
        br.append((cx + math.cos(ang) * rr * 1.15, cy - 40 + math.sin(ang) * rr * 0.8))
    chalk_line(ctx, br, b, 6, PNK)
    for j in range(3):
        sp = [(cx - 110 + j * 90 + 20 * math.sin(i * 0.8), cy - 130 + i * 20) for i in range(10)]
        chalk_line(ctx, sp, b, 4, PNK, 0.6)
    c = smooth(k * 6 - 2.0)
    ctext(ctx, 'Pb', cx + 290, cy - 230, 90, c, col=RED)
    chalk_line(ctx, [(cx + 250, cy - 190), (cx + 120, cy - 100)], c, 5, RED)
    d = smooth(k * 6 - 3.0)
    ctext(ctx, 'NO SAFE LEVEL', 540, 1330, 84, d, col=RED)
    ctext(ctx, 'for children (WHO)', 540, 1430, 54, d, col=YEL)


def board_babyeye(ctx, t, k):
    ctext(ctx, "A BABY'S EYE", 540, 420, 60, smooth(k * 4))
    a = smooth(k * 5 - 0.3)
    cx, cy = 540, 760
    top = [(cx - 300 + 600 * i / 40, cy - 150 * math.sin(math.pi * i / 40)) for i in range(41)]
    bot = [(cx - 300 + 600 * i / 40, cy + 120 * math.sin(math.pi * i / 40)) for i in range(41)]
    chalk_line(ctx, top, a, 7)
    chalk_line(ctx, bot, a, 7)
    ellipse(ctx, cx, cy - 10, 100, 100)
    setc(ctx, BLU + (0.5 * a,))
    ctx.fill()
    ellipse(ctx, cx, cy - 10, 44, 44)
    setc(ctx, (0.1, 0.1, 0.1, 0.9 * a))
    ctx.fill()
    for i in range(6):   # lashes
        u = 0.15 + 0.7 * i / 5
        x0, y0 = cx - 300 + 600 * u, cy - 150 * math.sin(math.pi * u)
        chalk_line(ctx, [(x0, y0), (x0 + (u - 0.5) * 50, y0 - 50)], a, 4)
    # germ wiggling in from the stick
    b = smooth(k * 5 - 1.2)
    gx = lerp(980, cx + 200, b) + 8 * math.sin(t * 7)
    gy = cy + 70 + 6 * math.cos(t * 9)
    ellipse(ctx, gx, gy, 44 * b + 1, 38 * b + 1)
    setc(ctx, GRN + (0.85 * b,))
    ctx.fill()
    for j in range(8):
        ang = j / 8 * 2 * math.pi + t
        chalk_line(ctx, [(gx + 44 * math.cos(ang), gy + 38 * math.sin(ang)), (gx + 64 * math.cos(ang), gy + 58 * math.sin(ang))], b, 4, GRN)
    for dx in (-14, 14):
        ellipse(ctx, gx + dx, gy - 8, 7, 9)
        setc(ctx, (0.1, 0.1, 0.1, b))
        ctx.fill()
    ctext(ctx, 'INFECTION!', cx + 160, cy + 260, 60, smooth(k * 5 - 1.8), col=RED)
    # eye size: growth, not makeup
    c = smooth(k * 5 - 2.8)
    ctext(ctx, 'Eye size?', 540, 1180, 60, c, col=YEL)
    for side, lab in ((-1, 'with kajal'), (1, 'without')):
        ex = 540 + side * 220
        ellipse(ctx, ex, 1330, 90, 50)
        setc(ctx, CHALK + (0.9 * c,))
        ctx.set_line_width(6)
        ctx.stroke()
        ellipse(ctx, ex, 1330, 30, 30)
        setc(ctx, (0.1, 0.1, 0.1, 0.9 * c))
        ctx.fill()
        if side < 0:
            ellipse(ctx, ex, 1330, 96, 56)
            setc(ctx, (0.05, 0.05, 0.05, 0.8 * c))
            ctx.set_line_width(5)
            ctx.stroke()
        ctext(ctx, lab, ex, 1430, 40, c)
    ctext(ctx, '=', 540, 1345, 80, c, col=YEL)
    ctext(ctx, 'Decided by growth, not makeup', 540, 1540, 50, smooth(k * 5 - 3.8), col=GRN)


scisets.BOARDS.update(surma=board_surma, leadbrain=board_leadbrain, babyeye=board_babyeye)


def both(*fs):
    def f(ctx, tl, tg, d):
        for g in fs:
            g(ctx, tl, tg, d)
    return f


TAIL_XY = (330, 1365)


def baby_tail(t0):
    """The baby's tiny hand closing on Kaalu's tail (drawn over the scene)."""
    def f(ctx, tl, tg, d):
        k = smooth((tl - t0) / 0.5)
        if k < 0.01:
            return
        x, y = lerp(380, TAIL_XY[0], k), lerp(1320, TAIL_XY[1], k)
        ctx.move_to(400, 1305)
        ctx.line_to(x, y)
        setc(ctx, LINE)
        ctx.set_line_width(20)
        ctx.stroke_preserve()
        setc(ctx, '#d39a6a')
        ctx.set_line_width(13)
        ctx.stroke()
        ellipse(ctx, x, y, 15, 14)
        fill_stroke(ctx, '#d39a6a', 3, LINE)
    return f


# ------------------------------------------------------------------ the episode
EP = Episode(
    id='wos17', title='The Kajal Shield', subtitle='The Ways of Science · Episode 17',
    nugget="Old isn't automatically safe. Check what's inside.",
    nugget_sub="Kaalu's Rule #17. Nothing goes in a baby's eyes. A dot behind the ear keeps the tradition.",
    source='', tod='morning', rain=False, seed=17,
    quotes=[("Some traditional kohl and surma products have been found to contain high levels of lead.",
             "US FDA and CDC warnings on kohl, kajal and surma"),
            ("There is no level of exposure to lead that is known to be without harmful effects.",
             "World Health Organization, Lead poisoning fact sheet")])
EP.source_head = 'The science behind it'
EP.season_thanks = 'Thank you for asking "How do we know?" with Kaalu and Tara.'

EP.lines([
    ('l1', 'lallan', "[joy]Arre, Pappu-ji! Look! [excited]My little munna!"),
    ('a1', 'aunty', "[excited]Hai, so cute! Bas, little bit of surma... [sure]nazar nahi lagegi!"),
    ('k1', 'kaalu', "[shock]Wait! [sad]This one's not funny yet."),
    ('p1', 'pappu', "[excited]Kajal makes the eyes big, and protects from nazar! [sure]Everyone did it!"),
    ('t1', 'tara', "[curious]Wait, Aunty. [question]What's inside it?"),
    ('k1b', 'kaalu', "[sure]Good question, Tara. [neutral]Let's check what's inside."),
    ('k2', 'kaalu', "Some traditional surma is made from a grey rock called galena. [sure]That's lead."),
    ('k3', 'kaalu', "Tests have found high levels of lead in some surma sold in markets."),
    ('k4', 'kaalu', "[sad]In a small child's body, lead harms the growing brain. [sure]And doctors say there is no safe level."),
    ('k5', 'kaalu', "Also, a baby's eyes are delicate. [sure]Rubbing anything in can cause infections."),
    ('k6', 'kaalu', "[sarcastic]And no, kajal doesn't make eyes bigger. [sure]Eye size is decided by growth, not makeup."),
    ('d1', 'dadi', "[kind]Beta, when so many babies got sick, and nobody knew why..."),
    ('d2', 'dadi', "mothers did anything they could to protect them. [sad]That fear came from love."),
    ('k7', 'kaalu', "Exactly. [kind]The care is right. [sure]The ingredient is the problem."),
    ('k8', 'kaalu', "Here's a version everyone can agree on."),
    ('a2', 'aunty', "[joy]Dot behind the ear! Nazar-proof, eye-safe!"),
    ('l2', 'lallan', "[joy]Arre wah! Pappu-ji, laddoo!"),
    ('k9', 'kaalu', "[sarcastic]Nazar-proof... unconfirmed. [sure]Eye-safe... confirmed."),
    ('k10', 'kaalu', "[surprised]Hey! [joy]He's got my tail!"),
    ('k11', 'kaalu', "Kaalu's Rule number seventeen. Old isn't automatically safe. Check what's inside."),
    ('k12', 'kaalu', "Don't just believe. Don't just disbelieve. [sure]Test. [neutral]This was The Ways of Science."),
])

FILL = lambda tl, d: min(1.0, max(0.0, (tl - 0.4) / max(d * 0.82 - 0.4, 0.5)))
K_LAB = lambda **k: Actor('kaalu', 'sit', at=(940, 1905), scale=0.95, glasses=k.pop('glasses', 1.0), smile=0.3, **k)
LAB = dict(set='lab', cam=fixed(540, 960, 1.0), tod='dusk')

# ---- title: the gully in the morning, Lallan walks in proudly with the bundle
EP.shot('title', dur=6.0, set='lane', music='intro', cam=move((540, 1000, 0.95), (540, 1020, 1.02)),
        actors=[Actor('lallan', 'walk', at=(150, 1880), to=(540, 1880), move=(0.5, 5.0), scale=0.95, arms='book',
                      expr='proud', prop=baby_prop(eyes=0.0, smile=0.5), look=(0.2, -0.2))])

# ---- cold open: Lallan shows the baby; the aunty whips out the surma; Kaalu leaps onto the wall, fur up
EP.shot('open', lines=['l1', 'a1', 'k1'], pre=0.4, post=0.6, set='lane', music='playful',
        cam=move((560, 1260, 1.0), (600, 1280, 1.08)),
        props_front=[('gwall', 780, 1640, 1.0)],
        sfx=[(3.4, 'pop')],
        actors=[Actor('pappu', 'stand', at=(170, 1900), scale=0.95, arms='hips', expr='happy', look=(0.5, -0.2), turn=0.2),
                Actor('lallan', 'stand', at=(420, 1880), scale=0.95, arms='book', expr='proud',
                      prop=baby_prop(eyes=1.0, smile=0.8), look=(0.4, -0.2), turn=0.15),
                Actor('aunty', 'stand', at=(680, 1900), scale=0.95,
                      arms=lambda tl, d: 'pray' if tl < 3.0 else 'grip',
                      prop=lambda tl, d: surma_prop(tl, d) if tl >= 3.0 else None,
                      expr=lambda tl, d: 'joy' if tl < 3.0 else 'smug', look=(-0.6, 0.1), turn=-0.25,
                      lean=lambda tl, d: -0.06 if tl > 3.2 else 0.0),
                Actor('kaalu', 'sit', at=(960, 1615), scale=0.72,
                      hop=lambda tl, d: max(0.0, 1 - abs(tl - (d - 3.0)) / 0.35),
                      fur_spiky=lambda tl, d: 1.0 if tl > d - 3.2 else 0.0, eye=1.2, look=(-0.7, 0.1))])

# ---- the belief: Pappu nods, Dadi pauses, Tara steps in with the LAB BOOK
EP.shot('belief', lines=['p1', 't1', 'k1b'], pre=0.3, post=0.6, set='lane', music='tension',
        cam=move((540, 1300, 1.0), (540, 1320, 1.06)),
        actors=[Actor('pappu', 'stand', at=(200, 1900), scale=0.95, arms='point_up', expr='proud',
                      tilt=lambda tl, d: 0.08 * math.sin(tl * 6) if tl < 3.5 else 0, look=(0.4, -0.2), turn=0.2),
                Actor('dadi', 'stand', at=(430, 1910), scale=0.93, arms='chin',
                      expr=lambda tl, d: 'neutral' if tl < 3.0 else 'thinking', look=(0.5, -0.2), turn=0.15),
                Actor('aunty', 'stand', at=(880, 1900), scale=0.95, arms='grip', prop=surma_prop,
                      expr=lambda tl, d: 'smug' if tl < 3.5 else 'shock', look=(-0.6, 0.1), turn=-0.25),
                Actor('tara', 'walk', at=(1180, 1960), to=(650, 1960), move=(3.0, 4.6), scale=0.92, arms='book', book=True,
                      expr='curious', look=(0.6, -0.4), turn=0.1)])

# ---- Kaalu's Lab
EP.shot('lab_surma', lines=['k2', 'k3'], pre=1.0, post=1.0, board='surma', k=FILL, flash=0.35, music='playful',
        sfx=[(0.05, 'ting'), (1.2, 'chalk')], **LAB, actors=[K_LAB(glasses=ease(0, 1, 0.1, 0.6))])
EP.shot('lab_brain', lines=['k4'], pre=0.4, post=1.2, board='leadbrain', k=FILL, sfx=[(0.5, 'chalk')], music='sad',
        card='Some surma contains lead · No safe level for children (WHO)',
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])
EP.shot('lab_eye', lines=['k5', 'k6'], pre=0.4, post=1.2, board='babyeye', k=FILL, sfx=[(0.5, 'chalk')], music='playful',
        **LAB, actors=[K_LAB(look=(-0.6, -0.4))])

# ---- why did people believe it? A mother in the old days, holding her baby close at night
EP.shot('mother', lines=['d1', 'd2'], pre=0.8, post=0.8, set='nightroom', music='sad', fade=True,
        tint=(0.95, 0.9, 1.05), cam=move((520, 1280, 1.0), (500, 1320, 1.12)),
        props_front=[('lamp', 860, 1660, 2.2)],
        actors=[Actor('maa', 'sit', at=(470, 1800), scale=1.05, arms='book', expr='worried',
                      prop=baby_prop(eyes=0.0, smile=0.2, kick=0.3), look=(-0.2, 0.5), turn=0.1,
                      lean=lambda tl, d: 0.05 * math.sin(tl * 1.6))])
EP.shot('care', lines=['k7', 'k8'], pre=0.4, post=0.6, set='lane', music='calm', fade=True,
        cam=move((540, 1250, 1.0), (540, 1250, 1.04)),
        actors=[Actor('dadi', 'stand', at=(330, 1910), scale=0.93, arms='give', expr='kind', look=(0.5, -0.2), turn=0.2),
                Actor('aunty', 'stand', at=(720, 1900), scale=0.95, arms='relax',
                      expr=lambda tl, d: 'worried' if tl < 2.5 else 'happy', look=(-0.5, 0.0), turn=-0.2),
                Actor('kaalu', 'sit', at=(560, 1960), scale=0.8, smile=0.5, look=(0.2, -0.6))])

# ---- punchline: the dot behind the ear; Lallan hands out laddoos; the baby grabs Kaalu's tail
EP.shot('dot', lines=['a2', 'l2'], pre=1.6, post=0.4, set='lane', music='finale',
        cam=move((520, 1300, 1.15), (540, 1300, 1.0)), sfx=[(0.9, 'pop')],
        actors=[Actor('lallan', 'stand', at=(440, 1880), scale=0.95,
                      arms=lambda tl, d: 'book' if tl < d - 1.6 else 'give',
                      prop=lambda tl, d: baby_prop(eyes=1.0, smile=1.0, dot=ease(0, 1, 0.8, 1.2))(tl, d) if tl < d - 1.6
                      else sweet_prop(tl, d),
                      expr='joy', look=(0.3, -0.1), turn=0.1),
                Actor('aunty', 'stand', at=(720, 1900), scale=0.95, arms='give', prop=pencil_prop, expr='proud',
                      look=(-0.6, 0.2), turn=-0.25, lean=lambda tl, d: -0.05 if tl < 1.4 else 0.0),
                Actor('pappu', 'stand', at=(150, 1900), scale=0.95, arms=lambda tl, d: 'cheer' if tl > d - 1.4 else 'hips',
                      expr='joy', look=(0.5, -0.2), turn=0.2)])
TAIL_T = 6.1
EP.shot('tail', lines=['k9', 'k10'], pre=0.3, post=0.8, set='lane', music='playful',
        cam=move((470, 1400, 1.2), (470, 1400, 1.3), shake=lambda tl, d: 0.6 if TAIL_T < tl < TAIL_T + 0.5 else 0),
        sfx=[(TAIL_T, 'boing')],
        props_back=[('gwall', 40, 1420, 1.0)],
        fx=baby_tail(TAIL_T - 0.5),
        actors=[Actor('lallan', 'stand', at=(440, 1880), scale=0.95, arms='book', expr='happy',
                      prop=baby_prop(eyes=1.0, smile=1.0, dot=1.0), look=(0.4, 0.2), turn=0.1),
                Actor('kaalu', 'sit', at=(230, 1400), scale=0.7, smile=lambda tl, d: 0.6 if tl < TAIL_T else 0.2,
                      hop=lambda tl, d: max(0.0, 1 - abs(tl - TAIL_T) / 0.3),
                      fur_spiky=lambda tl, d: 1.0 if TAIL_T - 0.1 < tl < TAIL_T + 1.0 else 0.0,
                      eye=lambda tl, d: 1.25 if tl > TAIL_T - 0.1 else 0.8, look=(-0.6, -0.2))])

# ---- Kaalu's Rule
EP.shot('end', lines=['k11', 'k12'], pre=0.8, post=3.0, set='rooftop', tod='sunset', music='wise',
        cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
        actors=[Actor('kaalu', 'sit', at=(930, 1760), scale=0.95, glasses=1.0, smile=0.5, look=(-0.4, -0.2))])
