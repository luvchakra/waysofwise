"""Episode 10 additions (The Miracle Baba of Gully No. 7), kept out of the shared framework files so episode threads
running in parallel don't collide. Importing this module registers everything:

- Character `baba` (Chamatkari Baba): saffron robe, black top-knot, big beard, sparkly sunglasses, tilak.
  Drawn by people.person with an extra pass over the head (beard, shades, tilak) when spec['baba'] is set.
- Voice `baba`: Kokoro hm_omega with Indian-English accent, deep and showy.
- Sets: `tent` (the Baba's flashy tent in the gully at night; gone=True = the empty lot after he left),
  `mela` (the gully at sunset for Tara's Science Mela).
- Props: coals, mela_banner, mela_table (lemon turns red with red=0..1), crowd (front silhouettes).
- Held props (person(prop=...)): tin(), lemon(red), phone().
- Lab boards: turmeric, firewalk, temper, rules.
- SFX: gasp, laugh, sizzle, chop, cheer.
- Hindi words: chamatkari, chuna, paan, haldi, mela, gulak, dekho... (WORDS / EDGE).
"""
import math
import cairo
import numpy as np
from . import people, scisets, voices, hindi, score, engine
from .art import setc, mix, ellipse, fill_stroke, rad_grad, lin_grad, hexc
from .scisets import _text, _rng, ctext, chalk_line, CHALK, BOARDS, SETS
from .people import LINE

W, H = 1080, 1920


def _sm(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


# ---------------------------------------------------------------- the Baba
BABA = dict(name='baba', height=860, head=112, shoulder=112, hip=104, leg=240, belly=0.7,
            skin='#b47a4e', skin_shade='#8e5a34', skin_light='#d49a6c', blush='#c86a4e',
            hair='#17110e', hair_light='#3e322a', style='bun', baba=True, mustache=True,
            top='#f08a1c', top_shade='#c9650a', top_print='#ffd24a', top_len=0.85, sleeve='elbow',
            bottom='#e9761a', bottom_shade='#c25c0c', shoe='#b47a4e', shoe2='#b47a4e',
            iris='#2a1a10', lashes=False, eye_size=1.0, brow='#17110e', nose_big=True)
people.PEOPLE['baba'] = BABA
engine.CAST['baba'] = dict(pal=None, kind='human', voice='baba', size=1.26, sub='#ffb35c')

_head0 = people.head


def _baba_head(ctx, P, hx, hy, hr, s, t, eye_open, mouth, look, br, ba, sm, pup, turn, tilt, lw, glasses_k=1.0,
               sweat=0.0, cheeks=None):
    if not P.get('baba'):
        return _head0(ctx, P, hx, hy, hr, s, t, eye_open, mouth, look, br, ba, sm, pup, turn, tilt, lw, glasses_k, sweat, cheeks)
    # head with the shades drawn as eyes closed underneath (keeps the face clean)
    _head0(ctx, P, hx, hy, hr, s, t, eye_open, mouth, look, br, ba, sm, pup, turn, tilt, lw, glasses_k, sweat, cheeks)
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(tilt + 0.035 * 0)
    ctx.translate(-hx, -hy)
    fx = turn * hr * 0.22
    cx = hx + fx
    # big beard around the chin, with a hole for the mouth
    mb = mouth * hr * 0.12
    ctx.new_path()
    ctx.move_to(hx - hr * 0.95, hy + hr * 0.05)
    ctx.curve_to(hx - hr * 1.0, hy + hr * 0.9, hx - hr * 0.6, hy + hr * 1.75, cx, hy + hr * 1.95 + mb)
    ctx.curve_to(hx + hr * 0.6, hy + hr * 1.75, hx + hr * 1.0, hy + hr * 0.9, hx + hr * 0.95, hy + hr * 0.05)
    ctx.curve_to(hx + hr * 0.8, hy + hr * 0.5, hx + hr * 0.5, hy + hr * 0.5, cx + hr * 0.3, hy + hr * 0.52)
    ctx.curve_to(cx + hr * 0.1, hy + hr * 0.82 + mb, cx - hr * 0.1, hy + hr * 0.82 + mb, cx - hr * 0.3, hy + hr * 0.52)
    ctx.curve_to(hx - hr * 0.5, hy + hr * 0.5, hx - hr * 0.8, hy + hr * 0.5, hx - hr * 0.95, hy + hr * 0.05)
    ctx.close_path()
    ctx.set_source(rad_grad(cx - hr * 0.2, hy + hr * 0.9, 1, hr * 1.3, [(0, P['hair_light']), (1, P['hair'])]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    setc(ctx, (1, 1, 1, 0.16))
    ctx.set_line_width(2.2 * s)
    for k in (-0.5, -0.25, 0.0, 0.25, 0.5):
        ctx.move_to(cx + k * hr, hy + hr * 0.95)
        ctx.curve_to(cx + k * hr * 1.05, hy + hr * 1.3, cx + k * hr * 0.9, hy + hr * 1.5, cx + k * hr * 0.7, hy + hr * 1.7)
        ctx.stroke()
    # sparkly sunglasses
    ey = hy + hr * 0.05
    for side in (-1, 1):
        ex = cx + side * hr * 0.38
        ctx.new_path()
        ctx.move_to(ex - hr * 0.3, ey - hr * 0.2)
        ctx.line_to(ex + hr * 0.3, ey - hr * 0.2)
        ctx.curve_to(ex + hr * 0.32, ey + hr * 0.12, ex + hr * 0.2, ey + hr * 0.26, ex, ey + hr * 0.26)
        ctx.curve_to(ex - hr * 0.2, ey + hr * 0.26, ex - hr * 0.32, ey + hr * 0.12, ex - hr * 0.3, ey - hr * 0.2)
        ctx.close_path()
        ctx.set_source(lin_grad(ex, ey - hr * 0.2, ex, ey + hr * 0.26, [(0, '#2a1840'), (1, '#7a2f8a')]))
        ctx.fill_preserve()
        setc(ctx, '#f4c430')
        ctx.set_line_width(lw * 1.1)
        ctx.stroke()
        setc(ctx, (1, 1, 1, 0.55))
        ctx.set_line_width(lw * 0.8)
        ctx.move_to(ex - hr * 0.18, ey - hr * 0.08)
        ctx.line_to(ex - hr * 0.02, ey - hr * 0.14)
        ctx.stroke()
    ctx.move_to(cx - hr * 0.08, ey - hr * 0.15)
    ctx.line_to(cx + hr * 0.08, ey - hr * 0.15)
    setc(ctx, '#f4c430')
    ctx.set_line_width(lw)
    ctx.stroke()
    # twinkles on the frames
    for j, (ox, oy) in enumerate(((-0.62, -0.2), (0.66, -0.18), (0.05, -0.16))):
        k = 0.5 + 0.5 * math.sin(t * 6 + j * 2.1)
        _sparkle(ctx, cx + ox * hr, ey + oy * hr, hr * 0.12 * k, k)
    # tilak: three ash lines and a red dot
    for j in range(3):
        ctx.move_to(cx - hr * 0.32, hy - hr * (0.62 - j * 0.08))
        ctx.line_to(cx + hr * 0.32, hy - hr * (0.62 - j * 0.08))
    setc(ctx, (0.95, 0.93, 0.88, 0.9))
    ctx.set_line_width(hr * 0.04)
    ctx.stroke()
    ellipse(ctx, cx, hy - hr * 0.54, hr * 0.06, hr * 0.06)
    setc(ctx, '#c8102e')
    ctx.fill()
    ctx.restore()


people.head = _baba_head

_torso0 = people._torso


def _baba_torso(ctx, P, x, sh_y, hip_y, swp, hpw, s, lw):
    _torso0(ctx, P, x, sh_y, hip_y, swp, hpw, s, lw)
    if not P.get('baba'):
        return
    # rudraksha mala and a marigold garland over the robe
    for j in range(15):
        a = math.pi * (0.1 + 0.8 * j / 14)
        bx, by = x + math.cos(a) * swp * 0.75, sh_y + 10 * s + math.sin(a) * swp * 1.1
        ellipse(ctx, bx, by, 9 * s, 9 * s)
        fill_stroke(ctx, '#5a2a14', lw * 0.5, LINE)
    for j in range(17):
        a = math.pi * (0.05 + 0.9 * j / 16)
        bx, by = x + math.cos(a) * swp * 0.95, sh_y - 5 * s + math.sin(a) * swp * 1.55
        ellipse(ctx, bx, by, 16 * s, 14 * s)
        fill_stroke(ctx, '#ffb000' if j % 2 else '#ff7a00', lw * 0.5, LINE)


people._torso = _baba_torso


def _sparkle(ctx, x, y, r, a=1.0):
    if r < 0.5:
        return
    ctx.move_to(x, y - r)
    ctx.line_to(x + r * 0.22, y - r * 0.22)
    ctx.line_to(x + r, y)
    ctx.line_to(x + r * 0.22, y + r * 0.22)
    ctx.line_to(x, y + r)
    ctx.line_to(x - r * 0.22, y + r * 0.22)
    ctx.line_to(x - r, y)
    ctx.line_to(x - r * 0.22, y - r * 0.22)
    ctx.close_path()
    setc(ctx, (1, 0.97, 0.75, a))
    ctx.fill()


# ---------------------------------------------------------------- held props (person(prop=...))
def tin(label='SAVINGS'):
    """Pappu's round steel savings tin, held in both hands."""
    def f(ctx, hands, s, lw, t):
        x = (hands[0][0] + hands[1][0]) / 2
        y = (hands[0][1] + hands[1][1]) / 2 - 20 * s
        ctx.rectangle(x - 70 * s, y - 60 * s, 140 * s, 120 * s)
        ctx.set_source(lin_grad(x - 70 * s, 0, x + 70 * s, 0, [(0, '#8d949c'), (0.4, '#e9edf1'), (1, '#7c838b')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
        ellipse(ctx, x, y - 60 * s, 70 * s, 16 * s)
        fill_stroke(ctx, '#d4d9de', lw, LINE)
        ctx.rectangle(x - 26 * s, y - 64 * s, 52 * s, 8 * s)
        setc(ctx, '#3a3a3a')
        ctx.fill()
        _text(ctx, label, x, y + 14 * s, 26 * s, '#7a1f1f', font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    return f


def _lemon_half(ctx, x, y, r, red, lw, t=0.0, drip=0.0):
    yel = '#f4dc3a'
    col = mix(yel, '#c0101a', red)
    ellipse(ctx, x, y, r, r)
    fill_stroke(ctx, mix('#e9c21c', '#8a0a12', red * 0.8), lw, LINE)
    ellipse(ctx, x, y, r * 0.84, r * 0.84)
    setc(ctx, mix('#fff3a0', '#e02a2a', red))
    ctx.fill()
    for j in range(8):   # segments
        a = j / 8 * 2 * math.pi
        ctx.move_to(x, y)
        ctx.line_to(x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8)
    setc(ctx, mix('#fffbe0', '#ffb0a0', red), 0.9)
    ctx.set_line_width(max(lw * 0.5, 1))
    ctx.stroke()
    ellipse(ctx, x, y, r * 0.12, r * 0.12)
    setc(ctx, mix('#fffbe0', '#ffd0c0', red))
    ctx.fill()
    if drip > 0.01:   # red drops running down
        for j, ox in enumerate((-0.4, 0.1, 0.45)):
            L = r * (0.4 + 0.9 * drip) * (0.7 + 0.3 * j)
            dx = x + ox * r
            ctx.move_to(dx - r * 0.07, y + r * 0.6)
            ctx.line_to(dx - r * 0.05, y + r * 0.6 + L)
            ctx.arc(dx, y + r * 0.6 + L, r * 0.07, math.pi, 0)
            ctx.line_to(dx + r * 0.07, y + r * 0.6)
            ctx.close_path()
            setc(ctx, (0.75, 0.02, 0.06, 0.95 * min(drip * 2, 1)))
            ctx.fill()
    _ = col


def lemon(red=0.0, drip=0.0, knife=0.0):
    """A cut lemon in the right hand; red 0..1 turns it blood-red. knife 0..1 shows a knife in the left hand."""
    def f(ctx, hands, s, lw, t):
        hx, hy = hands[1]
        _lemon_half(ctx, hx + 6 * s, hy - 46 * s, 46 * s, red, lw, t, drip)
        if knife > 0.01:
            kx, ky = hands[0]
            ctx.save()
            ctx.translate(kx, ky)
            ctx.rotate(-0.9)
            ctx.rectangle(-12 * s, -10 * s, 24 * s, 60 * s)
            fill_stroke(ctx, '#5a3a22', lw * 0.7, LINE)
            ctx.move_to(-10 * s, -10 * s)
            ctx.line_to(-12 * s, -120 * s)
            ctx.curve_to(4 * s, -110 * s, 14 * s, -60 * s, 10 * s, -10 * s)
            ctx.close_path()
            fill_stroke(ctx, '#e6eaee', lw * 0.7, LINE)
            ctx.restore()
    return f


def phone():
    """A phone in the right hand, screen lit."""
    def f(ctx, hands, s, lw, t):
        hx, hy = hands[1]
        ctx.save()
        ctx.translate(hx, hy - 40 * s)
        ctx.rotate(-0.15)
        ctx.rectangle(-36 * s, -64 * s, 72 * s, 128 * s)
        fill_stroke(ctx, '#222428', lw * 0.8, LINE)
        ctx.rectangle(-30 * s, -56 * s, 60 * s, 108 * s)
        setc(ctx, '#bfe8c8')
        ctx.fill()
        ctx.restore()
        ctx.save()
        ctx.set_source(rad_grad(hx, hy - 40 * s, 1, 160 * s, [(0, (0.7, 1, 0.8, 0.22)), (1, (0.7, 1, 0.8, 0))]))
        ctx.paint()
        ctx.restore()
    return f


# ---------------------------------------------------------------- set props
def coals(ctx, x, y, sc=1.0, t=0.0, heat=1.0, steps=0.0):
    """A long bed of glowing coals in perspective, centred at (x, y)."""
    w, h = 760 * sc, 120 * sc
    ctx.save()
    ctx.translate(x, y)
    # stone border
    ellipse(ctx, 0, 0, w / 2 + 30 * sc, h / 2 + 22 * sc)
    fill_stroke(ctx, '#6b6660', 4, LINE)
    ellipse(ctx, 0, 0, w / 2, h / 2)
    ctx.set_source(rad_grad(0, 0, 10, w / 2, [(0, '#ff9a2a'), (0.6, '#e2541a'), (1, '#7a2410')]))
    ctx.fill()
    r = _rng(31)
    for i in range(90):
        a, rr = r.uniform(0, 2 * math.pi), math.sqrt(r.random())
        cx, cy = math.cos(a) * rr * w * 0.46, math.sin(a) * rr * h * 0.42
        fl = 0.6 + 0.4 * math.sin(t * r.uniform(3, 7) + i)
        ellipse(ctx, cx, cy, r.uniform(12, 26) * sc, r.uniform(7, 13) * sc)
        if r.random() < 0.45:
            setc(ctx, (0.55, 0.52, 0.5, 0.85))   # grey ash
        else:
            setc(ctx, mix('#5a1a0a', '#ffd040', fl * heat))
        ctx.fill()
    # heat shimmer and sparks
    ctx.set_source(rad_grad(0, -h, 10, w * 0.6, [(0, (1, 0.6, 0.2, 0.25 * heat)), (1, (1, 0.5, 0.2, 0))]))
    ctx.paint()
    for i in range(14):
        u = (t * 0.6 + i / 14) % 1.0
        sx = (r.uniform(-0.45, 0.45)) * w
        ellipse(ctx, sx + 10 * math.sin(t * 3 + i), -u * 320 * sc, 4 * sc, 4 * sc)
        setc(ctx, (1, 0.85, 0.4, (1 - u) * heat))
        ctx.fill()
    ctx.restore()


def mela_banner(ctx, x, y, sc=1.0, t=0.0):
    """Tara's banner on two bamboo poles: SCIENCE MELA, Free Miracles."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(sc, sc)
    for px in (-420, 420):
        ctx.rectangle(px - 10, -40, 20, 780)
        fill_stroke(ctx, '#c9a066', 4, LINE)
    sway = math.sin(t * 1.3) * 6
    ctx.move_to(-410, 0)
    ctx.curve_to(-140, 14 + sway, 140, 14 - sway, 410, 0)
    ctx.line_to(410, 200)
    ctx.curve_to(140, 214 - sway, -140, 214 + sway, -410, 200)
    ctx.close_path()
    fill_stroke(ctx, '#1f6f8b', 5, LINE)
    _text(ctx, 'SCIENCE MELA', 0, 100, 92, '#ffe27a', font='Yatra One', outline=LINE)
    _text(ctx, 'Free Miracles!', 0, 175, 50, '#ffffff', font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    # bunting
    for j in range(12):
        bx = -400 + j * 72
        ctx.move_to(bx, -40)
        ctx.line_to(bx + 72, -40)
        ctx.line_to(bx + 36, 10)
        ctx.close_path()
        fill_stroke(ctx, ('#e0393e', '#f2b630', '#2fa36b', '#3a7bd5')[j % 4], 3, LINE)
    ctx.restore()


def mela_table(ctx, x, y, sc=1.0, t=0.0, red=0.0, drip=0.0):
    """Tara's stall table: turmeric bowl, chuna pot, lemons; the big lemon on the plate turns red with red=."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(sc, sc)
    ctx.rectangle(-380, -10, 760, 330)
    ctx.set_source(lin_grad(0, -10, 0, 320, [(0, '#f6efe2'), (1, '#d9cdb6')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    for j in range(9):   # cloth scallops
        ctx.arc(-380 + 42 + j * 84.5, 320, 42, 0, math.pi)
    setc(ctx, '#e0393e')
    ctx.set_line_width(8)
    ctx.stroke()
    _text(ctx, 'How do we know?', 0, 180, 54, '#1f6f8b', font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    # table top items
    ellipse(ctx, -250, -20, 90, 26)          # turmeric bowl
    fill_stroke(ctx, '#c9ced6', 4, LINE)
    ellipse(ctx, -250, -28, 76, 16)
    setc(ctx, '#f2b31a')
    ctx.fill()
    _text(ctx, 'HALDI', -250, 40, 30, '#8a5a00', font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    ctx.rectangle(180, -90, 120, 80)          # chuna pot
    fill_stroke(ctx, '#e8e4dc', 4, LINE)
    ellipse(ctx, 240, -90, 60, 14)
    fill_stroke(ctx, '#ffffff', 4, LINE)
    _text(ctx, 'CHUNA', 240, 40, 30, '#555555', font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    for j, lx in enumerate((-110, -60)):      # whole lemons
        ellipse(ctx, lx, -36, 34, 28)
        fill_stroke(ctx, '#f4dc3a', 4, LINE)
    ellipse(ctx, 60, -16, 100, 22)            # plate
    fill_stroke(ctx, '#dfe3e8', 4, LINE)
    _lemon_half(ctx, 60, -62, 56, red, 4, t, drip)
    ctx.restore()


def crowd(ctx, x, y, sc=1.0, t=0.0, n=7, seed=5, jump=0.0):
    """Back-of-head silhouettes along the bottom of the frame (an audience)."""
    r = _rng(seed)
    cols = ['#2b2030', '#3a2a24', '#22303a', '#3d2b3a', '#2f2a22']
    for i in range(n):
        cx = x + (i - (n - 1) / 2) * 170 * sc + r.uniform(-30, 30)
        hy = y - r.uniform(0, 60) * sc - jump * abs(math.sin(t * 8 + i)) * 30 * sc
        hr = r.uniform(62, 80) * sc
        ellipse(ctx, cx, hy + hr * 2.4, hr * 1.9, hr * 1.4)
        setc(ctx, cols[i % len(cols)])
        ctx.fill()
        ellipse(ctx, cx, hy, hr, hr * 1.08)
        setc(ctx, mix(cols[(i + 2) % len(cols)], '#000000', 0.2))
        ctx.fill()
        if r.random() < 0.4:   # a dupatta or cap
            ellipse(ctx, cx, hy - hr * 0.5, hr * 0.95, hr * 0.5)
            setc(ctx, ('#7a2040', '#2a5a3a', '#5a4a20')[i % 3], 0.9)
            ctx.fill()


from .sets import PROPS
PROPS['coals'] = coals
PROPS['mela_banner'] = mela_banner
PROPS['mela_table'] = mela_table
PROPS['crowd'] = crowd


# ---------------------------------------------------------------- sets
def _garland(ctx, x0, y0, x1, y1, sag, t, n=22, seed=0):
    for j in range(n + 1):
        u = j / n
        x = x0 + (x1 - x0) * u
        y = y0 + (y1 - y0) * u + math.sin(u * math.pi) * sag + math.sin(t * 1.5 + j) * 2
        ellipse(ctx, x, y, 15, 15)
        fill_stroke(ctx, '#ff8c00' if (j + seed) % 2 else '#ffc400', 2.5, LINE)


def tent(ctx, t, gone=False, **kw):
    from .sets import alley
    alley(ctx, t, tod='night', rain=False, puddle_on=False, wet=0.0)
    if gone:   # the empty lot: a few marigold petals, a lost lemon, a sign
        r = _rng(9)
        for i in range(30):
            ellipse(ctx, r.uniform(120, 960), r.uniform(1640, 1880), 10, 6)
            setc(ctx, ('#ff8c00', '#ffc400')[i % 2], 0.9)
            ctx.fill()
        ctx.rectangle(640, 1380, 16, 300)
        fill_stroke(ctx, '#8a6a44', 3, LINE)
        ctx.save()
        ctx.translate(648, 1400)
        ctx.rotate(0.12)
        ctx.rectangle(-150, -70, 300, 120)
        fill_stroke(ctx, '#f3ead8', 4, LINE)
        _text(ctx, 'BABA LEFT', 0, -12, 46, '#8a1f1f', font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
        _text(ctx, '(no refunds)', 0, 32, 34, '#444444', font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
        ctx.restore()
        return
    # warm glow of the tent
    ctx.set_source(rad_grad(540, 1100, 50, 900, [(0, (1, 0.7, 0.3, 0.35)), (1, (1, 0.5, 0.2, 0))]))
    ctx.paint()
    # back wall of the tent: saffron and red stripes
    top, bot = 560, 1720
    for j in range(10):
        x0 = 60 + j * 96
        ctx.rectangle(x0, top + 120, 96, bot - top - 120)
        setc(ctx, '#e8641c' if j % 2 else '#c0262a')
        ctx.fill()
    ctx.rectangle(60, top + 120, 960, bot - top - 120)
    setc(ctx, (0, 0, 0, 0.12))
    ctx.fill()
    # canopy with a scalloped edge
    ctx.move_to(20, top + 140)
    ctx.line_to(540, top - 120)
    ctx.line_to(1060, top + 140)
    ctx.close_path()
    ctx.set_source(lin_grad(0, top - 120, 0, top + 140, [(0, '#ffb000'), (1, '#e8641c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    for j in range(13):
        ctx.arc(20 + 40 + j * 80, top + 140, 40, 0, math.pi)
        fill_stroke(ctx, '#c0262a' if j % 2 else '#ffd24a', 3, LINE)
    # string lights
    for j in range(24):
        u = j / 23
        lx, ly = 40 + u * 1000, top + 200 + math.sin(u * math.pi) * 60
        on = 0.5 + 0.5 * math.sin(t * 5 + j * 1.7)
        ctx.set_source(rad_grad(lx, ly, 1, 26, [(0, (1, 0.9, 0.5, 0.9 * on)), (1, (1, 0.8, 0.4, 0))]))
        ctx.paint()
        ellipse(ctx, lx, ly, 7, 7)
        setc(ctx, mix('#a06020', '#fff3a0', on))
        ctx.fill()
    _garland(ctx, 70, top + 300, 1010, top + 300, 90, t, seed=1)
    # the banner
    ctx.rectangle(150, top + 380, 780, 260)
    fill_stroke(ctx, '#6a0f2a', 5, LINE)
    ctx.rectangle(162, top + 392, 756, 236)
    setc(ctx, '#f4c430')
    ctx.set_line_width(4)
    ctx.stroke()
    _text(ctx, 'CHAMATKARI BABA', 540, top + 475, 70, '#ffd24a', font='Yatra One', outline=LINE)
    _text(ctx, '₹5,100 · Bad luck removal', 540, top + 550, 46, '#ffffff', font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    _text(ctx, '(cat included)', 540, top + 605, 38, '#ffb0a0', font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    # loudspeaker horn on a pole, right side
    ctx.rectangle(930, top - 40, 14, 900)
    fill_stroke(ctx, '#7a7f86', 3, LINE)
    ctx.move_to(940, top - 30)
    ctx.line_to(1060, top - 110)
    ctx.line_to(1060, top + 50)
    ctx.close_path()
    fill_stroke(ctx, '#c9ced6', 4, LINE)
    # a low stage (takht)
    ctx.rectangle(160, 1640, 760, 80)
    ctx.set_source(lin_grad(0, 1640, 0, 1720, [(0, '#8a4a22'), (1, '#5a2e14')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(150, 1625, 780, 22)
    fill_stroke(ctx, '#b0262a', 3, LINE)


def tent_front(ctx, t, gone=False, **kw):
    if gone:
        return


def mela(ctx, t, **kw):
    from .sets import alley
    alley(ctx, t, tod='sunset', rain=False, puddle_on=False, wet=0.0)


SETS['tent'] = (tent, tent_front)
SETS['mela'] = (mela, None)


# ---------------------------------------------------------------- Kaalu's Lab boards
Y, B, G, R_ = (0.98, 0.86, 0.45), (0.6, 0.85, 0.95), (0.6, 0.95, 0.6), (1, 0.55, 0.45)


def _ccircle(ctx, x, y, r, a, col, fill=None, w=6):
    if a <= 0.01:
        return
    if fill:
        ctx.arc(x, y, r, 0, 2 * math.pi)
        setc(ctx, fill[:3] + (0.85 * a,))
        ctx.fill()
    ctx.arc(x, y, r, 0, 2 * math.pi * min(a * 1.2, 1))
    setc(ctx, col[:3] + (0.92 * a,))
    ctx.set_line_width(w)
    ctx.stroke()


def board_turmeric(ctx, t, k):
    """Curcumin is a natural pH indicator: yellow in acid, red in base (chuna)."""
    ctext(ctx, 'MIRACLE #1: THE BLEEDING LEMON', 540, 420, 50, _sm(k * 6))
    a = _sm(k * 6 - 0.4)
    ctext(ctx, 'HALDI has CURCUMIN', 540, 530, 56, a, col=Y)
    ctext(ctx, 'a natural colour-changer', 540, 595, 40, a)
    # two lemons
    b = _sm(k * 6 - 1.4)
    _ccircle(ctx, 300, 820, 120, b, CHALK, fill=(0.97, 0.85, 0.25))
    ctext(ctx, '+ ACID', 300, 1000, 48, b, col=Y)
    ctext(ctx, '(lemon juice)', 300, 1050, 36, b)
    ctext(ctx, 'stays YELLOW', 300, 1120, 46, b, col=Y)
    c = _sm(k * 6 - 2.4)
    red = _sm(k * 6 - 2.8)
    _ccircle(ctx, 780, 820, 120, c, CHALK, fill=mix((0.97, 0.85, 0.25, 1), (0.85, 0.08, 0.1, 1), red)[:3])
    ctext(ctx, '+ BASE', 780, 1000, 48, c, col=R_)
    ctext(ctx, '(chuna, lime paste)', 780, 1050, 36, c)
    ctext(ctx, 'turns RED!', 780, 1120, 50, red, col=R_)
    chalk_line(ctx, [(440, 820), (630, 820)], c, 6)
    chalk_line(ctx, [(600, 795), (632, 820), (600, 845)], c, 6)
    d = _sm(k * 6 - 4.0)
    ctext(ctx, 'Curcumin: yellow in acid, red in base', 540, 1330, 46, d, col=G)
    ctext(ctx, 'Not blood. Kitchen chemistry.', 540, 1430, 54, _sm(k * 6 - 4.8), col=Y)


def _foot(ctx, x, y, s, a):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-70, 0)
    ctx.curve_to(-80, -60, -40, -90, 20, -80)
    ctx.curve_to(80, -70, 120, -40, 130, -10)
    ctx.line_to(-70, 0)
    ctx.restore()
    setc(ctx, CHALK + (0.92 * a,))
    ctx.set_line_width(6)
    ctx.stroke()
    for j in range(5):
        ellipse(ctx, x + (95 + j * 9) * s, y + (-62 + j * 12) * s, 10 * s, 9 * s)
        setc(ctx, CHALK + (0.8 * a,))
        ctx.fill()


def board_firewalk(ctx, t, k):
    """Fire walking physics: ash and embers pass heat slowly; short contact; a metal pan would burn."""
    ctext(ctx, 'MIRACLE #2: WALKING ON FIRE', 540, 420, 52, _sm(k * 6))
    a = _sm(k * 6 - 0.4)
    # left: foot on ash over embers
    _foot(ctx, 300, 700, 1.1, a)
    ctx.rectangle(150, 712, 320, 26)
    setc(ctx, (0.75, 0.75, 0.72, 0.85 * a))
    ctx.fill()
    ctext(ctx, 'ash', 520, 740, 38, a)
    r = _rng(4)
    for i in range(16):
        ellipse(ctx, 170 + i * 19, 770 + r.uniform(-6, 6), 16, 12)
        setc(ctx, (1, 0.5 + 0.2 * math.sin(t * 4 + i), 0.25, 0.85 * a))
        ctx.fill()
    ctext(ctx, 'embers', 540, 800, 38, a, col=R_)
    ctext(ctx, 'heat flows SLOWLY', 310, 880, 44, _sm(k * 6 - 1.2), col=G)
    # right: metal pan with a red X
    b = _sm(k * 6 - 2.0)
    ellipse(ctx, 800, 760, 130, 34)
    setc(ctx, CHALK + (0.9 * b,))
    ctx.set_line_width(6)
    ctx.stroke()
    chalk_line(ctx, [(930, 760), (1030, 740)], b, 8)
    ctext(ctx, 'metal pan', 800, 860, 40, b)
    ctext(ctx, 'same heat = OUCH', 800, 910, 40, b, col=R_)
    x = _sm(k * 6 - 2.6)
    chalk_line(ctx, [(700, 680), (900, 840)], x, 9, (1, 0.35, 0.3))
    chalk_line(ctx, [(900, 680), (700, 840)], x, 9, (1, 0.35, 0.3))
    # stopwatch and quick steps
    c = _sm(k * 6 - 3.2)
    _ccircle(ctx, 300, 1130, 90, c, CHALK)
    ang = -math.pi / 2 + 2 * math.pi * ((t * 0.8) % 1.0) * c
    chalk_line(ctx, [(300, 1130), (300 + math.cos(ang) * 70, 1130 + math.sin(ang) * 70)], c, 6, Y)
    chalk_line(ctx, [(285, 1030), (315, 1030)], c, 8)
    ctext(ctx, 'each step: under 1 second', 700, 1110, 44, c, col=Y)
    for j in range(4):
        ellipse(ctx, 520 + j * 110, 1180 + (j % 2) * 30, 22, 12)
        setc(ctx, CHALK + (0.8 * _sm(k * 6 - 3.4 - j * 0.2),))
        ctx.fill()
    d = _sm(k * 6 - 4.2)
    ctext(ctx, 'Physics, not power.', 540, 1350, 60, d, col=G)
    e = _sm(k * 6 - 4.8)
    chalk_line(ctx, [(170, 1490), (210, 1420), (250, 1490), (170, 1490)], e, 6, (1, 0.35, 0.3))
    ctext(ctx, '!', 210, 1482, 44, e, col=(1, 0.35, 0.3))
    ctext(ctx, "Still dangerous. DON'T try this!", 570, 1475, 48, e, col=(1, 0.45, 0.4))


def _cbook(ctx, x, y, w, h, a, col=CHALK):
    ctx.rectangle(x - w / 2, y - h / 2, w, h)
    setc(ctx, col[:3] + (0.9 * a,))
    ctx.set_line_width(6)
    ctx.stroke()
    chalk_line(ctx, [(x - w / 2 + 22, y - h / 2), (x - w / 2 + 22, y + h / 2)], a, 5)


def board_temper(ctx, t, k):
    """Nehru's 'scientific temper' and Article 51A(h) of the Constitution of India."""
    ctext(ctx, 'THE BIG IDEA', 540, 420, 60, _sm(k * 6))
    a = _sm(k * 6 - 0.5)
    _cbook(ctx, 540, 640, 640, 250, a)
    ctext(ctx, 'The Discovery of India', 560, 600, 50, a, col=Y)
    ctext(ctx, 'Jawaharlal Nehru · 1946', 560, 660, 40, a)
    g = _sm(k * 6 - 1.3)
    ctx.set_source(rad_grad(560, 730, 5, 300, [(0, (1, 0.95, 0.6, 0.25 * g)), (1, (1, 0.95, 0.6, 0))]))
    ctx.paint()
    ctext(ctx, '"scientific temper"', 560, 735, 52, g, col=G)
    b = _sm(k * 6 - 2.4)
    _cbook(ctx, 540, 1080, 700, 380, b)
    ctext(ctx, 'CONSTITUTION OF INDIA', 560, 950, 46, b, col=B)
    ctext(ctx, 'Fundamental Duties', 560, 1005, 38, b)
    c = _sm(k * 6 - 3.2)
    ctx.rectangle(240, 1040, 640, 70)
    setc(ctx, (0.98, 0.86, 0.45, 0.25 * c))
    ctx.fill()
    ctext(ctx, 'Article 51A(h)', 560, 1090, 54, c, col=Y)
    d = _sm(k * 6 - 3.9)
    ctext(ctx, 'to develop the scientific temper,', 560, 1160, 38, d)
    ctext(ctx, 'humanism and the spirit of inquiry', 560, 1205, 38, d)
    ctext(ctx, 'and reform', 560, 1250, 38, d)
    ctext(ctx, 'A duty of every citizen.', 540, 1420, 58, _sm(k * 6 - 4.8), col=G)


RULES = ['Coincidence is not cause.', "Your nose cleans, it doesn't predict.", "Feeling safe isn't being safe.",
         'Reason gone? Retire the rule.', 'Skin talks weather, not wealth.', "Science-y words aren't science.",
         'Enough chances = coincidences.', 'Fear the real risk.', "Harmless? Not if others pay.",
         'Ask "How do we know?"']


def board_rules(ctx, t, k):
    """Season recap: all ten of Kaalu's Rules."""
    ctext(ctx, "KAALU'S RULES · SEASON 1", 540, 410, 54, _sm(k * 8))
    for i, rule in enumerate(RULES):
        a = _sm(k * 13 - 1.0 - i * 0.9)
        y = 520 + i * 102
        last = i == len(RULES) - 1
        ctext(ctx, f'{i + 1}.', 120, y, 44, a, col=Y if not last else G, anchor='l')
        ctext(ctx, rule, 200, y, 44 if not last else 52, a, col=CHALK if not last else G, anchor='l')
    _ = t


BOARDS.update(turmeric=board_turmeric, firewalk=board_firewalk, temper=board_temper, rules=board_rules)


# ---------------------------------------------------------------- voice, Hindi words
voices.VOICES['baba'] = dict(voice='hm_omega', accent='in', speed=0.98, pitch=0.9, formant='shifted',
                             eq='highpass=f=70,equalizer=f=180:t=q:w=1:g=3,equalizer=f=1800:t=q:w=1.2:g=2.5',
                             gain_db=2.5)
hindi.WORDS.update({'chamatkari': 'चमत्कारी', 'chamatkar': 'चमत्कार', 'chuna': 'चूना', 'paan': 'पान',
                    'haldi': 'हल्दी', 'mela': 'मेला', 'gulak': 'गुल्लक', 'jai': 'जय', 'ho': 'हो',
                    'babaji': 'बाबाजी', 'shanti': 'शांति'})
hindi.EDGE.update({'chuna': 'Choo-naa', 'haldi': 'Hul-dee', 'mela': 'May-laa', 'baba': 'Baa-baa'})


# ---------------------------------------------------------------- SFX
_sfx0 = score.Mix.sfx_at


def _sfx(self, t, name):
    SR, r = score.SR, self.rng
    lp = score.lp
    if name == 'gasp':        # a crowd breathing in, "ooh!"
        for j in range(9):
            m = int(r.uniform(0.5, 0.8) * SR)
            tm = np.arange(m) / SR
            n = r.standard_normal(m)
            n = lp(n, 2600) - lp(n, 500)
            env = np.minimum(tm / 0.12, 1) * np.exp(-np.maximum(tm - 0.2, 0) * 6)
            f0 = r.uniform(170, 300)
            v = np.sin(2 * np.pi * np.cumsum(f0 * (1 + 0.3 * tm)) / SR) * 0.35
            self.add(self.sfx, t + r.uniform(0, 0.15), (n * 0.8 + v) * env, 0.05)
    elif name == 'laugh':     # a few people laughing, "ha-ha-ha"
        for j in range(6):
            t0 = t + r.uniform(0, 0.4)
            f0 = r.uniform(160, 320)
            for b in range(int(r.uniform(4, 7))):
                m = int(0.13 * SR)
                tm = np.arange(m) / SR
                env = np.sin(np.pi * tm / 0.13) ** 2 * (1 - b * 0.1)
                ph = 2 * np.pi * np.cumsum(f0 * (1 - 0.15 * tm / 0.13)) / SR
                v = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * 0.5 + lp(r.standard_normal(m), 3000) * 0.4
                self.add(self.sfx, t0 + b * 0.19, v * env, 0.035)
    elif name == 'sizzle':    # coals crackling
        m = int(2.4 * SR)
        tm = np.arange(m) / SR
        n = r.standard_normal(m)
        hiss = (n - lp(n, 3000)) * 0.4
        cr = np.zeros(m)
        for _ in range(60):
            p = int(r.uniform(0, m - 400))
            cr[p:p + 200] += r.standard_normal(200) * np.exp(-np.arange(200) / 30)
        self.add(self.sfx, t, (hiss + cr * 0.6) * np.sin(np.pi * tm / 2.4) ** 0.5, 0.1)
    elif name == 'chop':      # knife through a lemon
        m = int(0.25 * SR)
        tm = np.arange(m) / SR
        s = lp(r.standard_normal(m), 4000) * np.exp(-tm * 40) + np.sin(2 * np.pi * 180 * tm) * np.exp(-tm * 30) * 0.6
        self.add(self.sfx, t, s, 0.25)
    elif name == 'cheer':     # applause and cheers
        m = int(2.2 * SR)
        tm = np.arange(m) / SR
        cl = np.zeros(m)
        for _ in range(240):
            p = int(r.uniform(0, m - 600))
            cl[p:p + 500] += lp(r.standard_normal(500), 3500) * np.exp(-np.arange(500) / 60)
        self.add(self.sfx, t, cl * np.sin(np.pi * tm / 2.2) ** 0.6, 0.09)
        self.sfx_at(t + 0.1, 'laugh')
    else:
        _sfx0(self, t, name)


score.Mix.sfx_at = _sfx
