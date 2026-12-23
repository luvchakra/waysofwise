"""The Ways of English (2026-12-14): Shabdpur Junction, a little hill railway station.

Cast: Rumi (10), Bittu (6), Nanu the station master, Suitcase Aunty (people, drawn by people.py);
Myna Ma'am (a hill myna who lives in the clock tower), Chompu (a small white goat who eats paper),
Flippy (the split-flap arrivals board, no voice, only clacks and moods).
Sets: 'platform' (the whole station on a misty hill morning) and 'endcard' (Flippy close, warm light).
Series bible: /mnt/project-files/waysofwise-english/00-series-bible.md
"""
import math, random
import cairo
from .art import setc, mix, ellipse, fill_stroke, rad_grad, lin_grad, hexc, poly
from .people import PEOPLE, HATS, HAIR_BACK, HAIR_FRONT, HOLDS, LINE
from .sets import sky, smooth, lerp, PROPS
from . import scisets

# ---------------------------------------------------------------- people
RUMI = dict(name='rumi', height=690, head=118, shoulder=72, hip=58, leg=245, kid=True,
            skin='#c08458', skin_shade='#9c6538', skin_light='#dea477', blush='#e06d5a',
            hair='#22150f', hair_light='#55382a', style='bob', clip='#e0393e',
            top='#4f7fbf', top_shade='#365f98', top_print='#f4efe4', top_len=0.6, sleeve='half',
            bottom='#f0c64a', bottom_shade='#c9a032', shoe='#f4efe6', shoe2='#e0393e',
            iris='#4a2a16', lashes=True, eye_size=1.18, brow='#22150f')
BITTU = dict(name='bittu', height=540, head=114, shoulder=58, hip=52, leg=170, kid=True, belly=0.35,
             skin='#b97c4d', skin_shade='#94592f', skin_light='#d89c6c', blush='#da6a52',
             hair='#1c120d', hair_light='#4a3226', style='short', cap='big',
             top='#ef7b3a', top_shade='#c95a22', top_print='#ffd27a', top_len=0.0, sleeve='half', stripes=True,
             bottom='#3e5e7e', bottom_shade='#2c4560', shoe='#3a2a22', shoe2='#f2c14e',
             iris='#3e2412', lashes=False, eye_size=1.22, brow='#1c120d')
NANU = dict(name='nanu', height=800, head=104, shoulder=90, hip=86, leg=240, belly=0.6,
            skin='#b17a50', skin_shade='#8c5a34', skin_light='#d09a6e', blush='#c9715c',
            hair='#efebe4', hair_light='#ffffff', style='bald', mustache=True, cap='station', glasses=False,
            top='#f3efe6', top_shade='#d6cfc0', top_print='#c9a24a', top_len=0.0, sleeve='half', buttons=True,
            bottom='#f0ebe0', bottom_shade='#cfc6b4', shoe='#2b211b', shoe2='#2b211b',
            iris='#3a2414', lashes=False, eye_size=0.98, brow='#e8e3da', wrinkles=True)
AUNTY = dict(name='aunty', height=770, head=106, shoulder=90, hip=104, leg=0, saree=True,
             skin='#c58b5e', skin_shade='#9f663b', skin_light='#e2a87a', blush='#d86d5c',
             hair='#1f1410', hair_light='#4c3328', style='bun', bindi=True, glasses=True,
             top='#2f8f6b', top_shade='#1f6c50', top_print='#2f8f6b', sleeve='elbow',
             saree_col='#e0548a', saree_shade='#b93a6c', border='#f3c33c', border2='#2f8f6b',
             iris='#3a2414', lashes=True, eye_size=1.05, brow='#1f1410')
PEOPLE.update(rumi=RUMI, bittu=BITTU, nanu=NANU, aunty=AUNTY)


def _hairfill(ctx, P, hx, hy, hr, lw):
    ctx.set_source(rad_grad(hx - hr * 0.3, hy - hr * 0.95, 1, hr * 1.3, [(0, P['hair_light']), (0.55, P['hair']), (1, P['hair'])]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()


def _bob_back(ctx, P, hx, hy, hr, s, lw, t):
    """Rumi: a short, swingy bob that ends at the jaw."""
    sw = math.sin(t * 2.2) * 3 * s
    ctx.move_to(hx, hy - hr * 1.1)
    ctx.curve_to(hx + hr * 0.8, hy - hr * 1.12, hx + hr * 1.22, hy - hr * 0.6, hx + hr * 1.18 + sw, hy + hr * 0.35)
    ctx.curve_to(hx + hr * 1.16 + sw, hy + hr * 0.6, hx + hr * 1.02 + sw, hy + hr * 0.72, hx + hr * 0.84 + sw, hy + hr * 0.66)
    ctx.line_to(hx - hr * 0.84 + sw, hy + hr * 0.66)
    ctx.curve_to(hx - hr * 1.02 + sw, hy + hr * 0.72, hx - hr * 1.16 + sw, hy + hr * 0.6, hx - hr * 1.18 + sw, hy + hr * 0.35)
    ctx.curve_to(hx - hr * 1.22, hy - hr * 0.6, hx - hr * 0.8, hy - hr * 1.12, hx, hy - hr * 1.1)
    ctx.close_path()
    _hairfill(ctx, P, hx, hy, hr, lw)


def _bob_front(ctx, P, hx, hy, hr, s, lw, t):
    # side-swept fringe, heavier on the screen-right side
    ctx.move_to(hx - hr * 1.0, hy - hr * 0.05)
    ctx.curve_to(hx - hr * 1.02, hy - hr * 0.8, hx - hr * 0.5, hy - hr * 1.12, hx + hr * 0.1, hy - hr * 1.1)
    ctx.curve_to(hx + hr * 0.7, hy - hr * 1.08, hx + hr * 1.04, hy - hr * 0.7, hx + hr * 1.0, hy - hr * 0.02)
    ctx.curve_to(hx + hr * 0.9, hy - hr * 0.35, hx + hr * 0.7, hy - hr * 0.45, hx + hr * 0.45, hy - hr * 0.44)
    ctx.curve_to(hx + hr * 0.1, hy - hr * 0.44, hx - hr * 0.3, hy - hr * 0.62, hx - hr * 0.55, hy - hr * 0.6)
    ctx.curve_to(hx - hr * 0.8, hy - hr * 0.55, hx - hr * 0.95, hy - hr * 0.3, hx - hr * 1.0, hy - hr * 0.05)
    ctx.close_path()
    _hairfill(ctx, P, hx, hy, hr, lw)
    setc(ctx, (1, 1, 1, 0.22))
    ctx.set_line_width(hr * 0.06)
    ctx.arc(hx - hr * 0.05, hy - hr * 0.25, hr * 0.72, math.pi * 1.22, math.pi * 1.48)
    ctx.stroke()
    # the red hair clip, screen-left
    ctx.save()
    ctx.translate(hx - hr * 0.62, hy - hr * 0.72)
    ctx.rotate(-0.55)
    ctx.rectangle(-hr * 0.24, -hr * 0.07, hr * 0.48, hr * 0.14)
    fill_stroke(ctx, P.get('clip', '#e0393e'), lw * 0.7, LINE)
    setc(ctx, (1, 1, 1, 0.5))
    ctx.rectangle(-hr * 0.18, -hr * 0.045, hr * 0.2, hr * 0.03)
    ctx.fill()
    ctx.restore()


HAIR_BACK['bob'] = _bob_back
HAIR_FRONT['bob'] = _bob_front


def _cap(ctx, hx, hy, hr, s, lw, crown_w, crown_h, brim_y, col, band, tilt=0.0, badge='#f2c14e', brim='#1a1a22'):
    ctx.save()
    ctx.translate(hx, brim_y)
    ctx.rotate(tilt)
    # crown: wider at the top like a peaked uniform cap
    ctx.move_to(-crown_w * 0.78, 0)
    ctx.curve_to(-crown_w * 0.9, -crown_h * 0.5, -crown_w * 1.08, -crown_h * 0.92, -crown_w * 0.95, -crown_h)
    ctx.curve_to(-crown_w * 0.4, -crown_h * 1.16, crown_w * 0.4, -crown_h * 1.16, crown_w * 0.95, -crown_h)
    ctx.curve_to(crown_w * 1.08, -crown_h * 0.92, crown_w * 0.9, -crown_h * 0.5, crown_w * 0.78, 0)
    ctx.close_path()
    ctx.set_source(lin_grad(-crown_w, 0, crown_w, 0, [(0, mix(col, '#ffffff', 0.18)), (0.6, col), (1, mix(col, '#000000', 0.3))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # band
    ctx.rectangle(-crown_w * 0.8, -crown_h * 0.36, crown_w * 1.6, crown_h * 0.3)
    fill_stroke(ctx, band, lw * 0.7, LINE)
    # badge
    ellipse(ctx, 0, -crown_h * 0.62, crown_h * 0.17, crown_h * 0.17)
    fill_stroke(ctx, badge, lw * 0.6, LINE)
    setc(ctx, mix(badge, '#000000', 0.35))
    ellipse(ctx, 0, -crown_h * 0.62, crown_h * 0.07, crown_h * 0.07)
    ctx.fill()
    # peak
    ctx.move_to(-crown_w * 0.78, -2 * s)
    ctx.curve_to(-crown_w * 0.5, crown_h * 0.34, crown_w * 0.5, crown_h * 0.34, crown_w * 0.78, -2 * s)
    ctx.curve_to(crown_w * 0.4, crown_h * 0.1, -crown_w * 0.4, crown_h * 0.1, -crown_w * 0.78, -2 * s)
    ctx.close_path()
    fill_stroke(ctx, brim, lw * 0.8, LINE)
    setc(ctx, (1, 1, 1, 0.25))
    ctx.set_line_width(2.5 * s)
    ctx.move_to(-crown_w * 0.4, crown_h * 0.16)
    ctx.curve_to(-crown_w * 0.2, crown_h * 0.22, crown_w * 0.1, crown_h * 0.22, crown_w * 0.3, crown_h * 0.17)
    ctx.stroke()
    ctx.restore()


def _hat_station(ctx, P, hx, hy, hr, s, lw, t):
    """Nanu: the station master's navy cap with a gold band."""
    _cap(ctx, hx, hy, hr, s, lw, hr * 0.98, hr * 0.62, hy - hr * 0.62, '#22305a', '#c9a24a')


def _hat_big(ctx, P, hx, hy, hr, s, lw, t):
    """Bittu: a railway cap three sizes too big, sliding down over his eyebrows."""
    wob = math.sin(t * 1.7) * 0.05
    _cap(ctx, hx, hy, hr, s, lw, hr * 1.24, hr * 0.78, hy - hr * 0.3, '#28407a', '#b8312f', tilt=0.08 + wob)


HATS['station'] = _hat_station
HATS['big'] = _hat_big


# ---- things held in a hand. hands = [(x, y), (x, y)] for screen-left and screen-right hands.
def toy_whistle(ctx, x, y, s, lw, ang=-0.3):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.rectangle(-8 * s, -14 * s, 58 * s, 28 * s)
    ctx.set_source(lin_grad(0, -14 * s, 0, 14 * s, [(0, '#ffe680'), (1, '#e0a91c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw * 0.7)
    ctx.stroke()
    ellipse(ctx, 48 * s, 0, 20 * s, 20 * s)
    ctx.set_source(rad_grad(42 * s, -6 * s, 1, 22 * s, [(0, '#fff0a0'), (1, '#e0a91c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.stroke()
    ctx.rectangle(4 * s, -14 * s, 10 * s, 10 * s)
    setc(ctx, LINE)
    ctx.fill()
    ctx.restore()


def flag(ctx, x, y, s, lw, col='#2f9a4a', wave_t=0.0):
    ctx.move_to(x, y + 30 * s)
    ctx.line_to(x, y - 150 * s)
    setc(ctx, '#7a5532')
    ctx.set_line_width(7 * s)
    ctx.stroke()
    w = math.sin(wave_t * 6) * 8 * s
    ctx.move_to(x, y - 150 * s)
    ctx.curve_to(x + 30 * s, y - 160 * s + w, x + 60 * s, y - 140 * s - w, x + 90 * s, y - 150 * s + w)
    ctx.line_to(x + 90 * s, y - 92 * s + w)
    ctx.curve_to(x + 60 * s, y - 82 * s - w, x + 30 * s, y - 102 * s + w, x, y - 92 * s)
    ctx.close_path()
    fill_stroke(ctx, col, lw * 0.7, LINE)


def word_wallet(ctx, x, y, s, lw):
    """Rumi's Word Wallet: a little brown leather pouch with ticket stubs peeking out."""
    for k, c in enumerate(('#f6e7b8', '#cfe9f5', '#f8cfd8')):
        ctx.save()
        ctx.translate(x - 22 * s + k * 18 * s, y - 34 * s)
        ctx.rotate(-0.15 + k * 0.15)
        ctx.rectangle(-12 * s, -26 * s, 24 * s, 36 * s)
        fill_stroke(ctx, c, lw * 0.5, LINE)
        ctx.restore()
    ctx.move_to(x - 46 * s, y - 30 * s)
    ctx.line_to(x + 46 * s, y - 30 * s)
    ctx.curve_to(x + 52 * s, y + 10 * s, x + 44 * s, y + 34 * s, x, y + 36 * s)
    ctx.curve_to(x - 44 * s, y + 34 * s, x - 52 * s, y + 10 * s, x - 46 * s, y - 30 * s)
    ctx.close_path()
    ctx.set_source(lin_grad(x - 46 * s, 0, x + 46 * s, 0, [(0, '#c07a3c'), (1, '#8a4f22')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw * 0.7)
    ctx.stroke()
    ellipse(ctx, x, y - 6 * s, 9 * s, 9 * s)
    fill_stroke(ctx, '#f2c14e', lw * 0.5, LINE)


def suitcase(ctx, x, y, s, t=0.0, lw=None):
    """Suitcase Aunty's enormous suitcase, (x, y) = bottom centre."""
    lw = lw or 4.2 * s
    w, h = 330 * s, 260 * s
    ctx.move_to(x - 60 * s, y - h)
    ctx.curve_to(x - 60 * s, y - h - 60 * s, x + 60 * s, y - h - 60 * s, x + 60 * s, y - h)
    setc(ctx, '#3a2a22')
    ctx.set_line_width(14 * s)
    ctx.stroke()
    r = 22 * s
    x0, y0 = x - w / 2, y - h
    ctx.new_sub_path()
    ctx.arc(x0 + w - r, y0 + r, r, -math.pi / 2, 0)
    ctx.arc(x0 + w - r, y0 + h - r, r, 0, math.pi / 2)
    ctx.arc(x0 + r, y0 + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()
    ctx.set_source(lin_grad(x0, 0, x0 + w, 0, [(0, '#e7a13a'), (0.6, '#d0851f'), (1, '#a8641a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    for fx in (0.3, 0.7):
        ctx.rectangle(x0 + w * fx - 12 * s, y0, 24 * s, h)
        fill_stroke(ctx, '#7a4a22', lw * 0.6, LINE)
    # stickers
    for (cx, cy, c, txt) in ((0.2, 0.3, '#e0393e', 'GOA'), (0.55, 0.62, '#2f8fd0', 'OOTY'), (0.85, 0.28, '#3fa55a', 'PURI')):
        ellipse(ctx, x0 + w * cx, y0 + h * cy, 38 * s, 26 * s)
        fill_stroke(ctx, c, lw * 0.5, LINE)
        scisets._text(ctx, txt, x0 + w * cx, y0 + h * cy + 8 * s, 20 * s, '#ffffff', font='Inter', weight=cairo.FONT_WEIGHT_BOLD)
    for side in (-1, 1):
        ellipse(ctx, x + side * w * 0.38, y + 4 * s, 18 * s, 10 * s)
        setc(ctx, '#2a2a2a')
        ctx.fill()


def _hold_whistle(ctx, hands, s, lw, t):
    toy_whistle(ctx, hands[1][0] - 8 * s, hands[1][1] - 6 * s, s, lw)


def _hold_flag_green(ctx, hands, s, lw, t):
    flag(ctx, hands[1][0], hands[1][1], s, lw, '#2f9a4a', t)


def _hold_flag_red(ctx, hands, s, lw, t):
    flag(ctx, hands[1][0], hands[1][1], s, lw, '#d23a32', t)


def _hold_wallet(ctx, hands, s, lw, t):
    word_wallet(ctx, hands[1][0] + 6 * s, hands[1][1] + 10 * s, s * 0.9, lw)


def _hold_notice(ctx, hands, s, lw, t):
    x, y = (hands[0][0] + hands[1][0]) / 2, (hands[0][1] + hands[1][1]) / 2 - 70 * s
    ctx.rectangle(x - 95 * s, y - 60 * s, 190 * s, 140 * s)
    fill_stroke(ctx, '#fbf6e6', lw * 0.7, LINE)
    setc(ctx, '#55606e', 0.8)
    for k in range(5):
        ctx.rectangle(x - 75 * s, y - 38 * s + k * 24 * s, (150 - (k == 4) * 60) * s, 7 * s)
    ctx.fill()


HOLDS.update(whistle=_hold_whistle, flag_green=_hold_flag_green, flag_red=_hold_flag_red, wallet=_hold_wallet,
             notice=_hold_notice)


# ---------------------------------------------------------------- Myna Ma'am
MYNA = dict(body='#1b1a22', sheen='#3b4a7a', light='#4a4f62', wattle='#f6c428', beak='#f39a1c', leg='#f2b632',
            patch='#f4f2ec')


def myna(ctx, x, y, s, t=0.0, mouth=0.0, eye_open=1.0, look=(0, 0), flap=0.0, hop=0.0, face=-1, wing_up=0.0,
         bow=0.0, specs=0.0, **kw):
    """A glossy hill myna standing on a perch at (x, y) (feet). face -1 looks screen-left, 1 screen-right.
    flap 0..1 flutters the wings; wing_up raises one wing like a pointing teacher; bow tips the head down."""
    P = MYNA
    lw = 4.0 * s
    y = y - abs(math.sin(hop * math.pi)) * 40 * s
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-face, 1)   # drawn facing screen-left (face=-1), mirrored for face=1
    ctx.scale(s, s)
    # legs
    setc(ctx, P['leg'])
    ctx.set_line_width(9)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-14, 14):
        ctx.move_to(dx, -48)
        ctx.line_to(dx + 2, -4)
        ctx.stroke()
        for a in (-0.6, 0, 0.6):
            ctx.move_to(dx + 2, -4)
            ctx.line_to(dx + 2 + math.sin(a) * 18 - 6, 2)
            ctx.stroke()
    # tail
    ctx.move_to(40, -90)
    ctx.line_to(118, -36)
    ctx.line_to(104, -20)
    ctx.line_to(30, -60)
    ctx.close_path()
    fill_stroke(ctx, P['body'], 4, LINE)
    # body (teardrop)
    breathe = 1 + 0.02 * math.sin(t * 2.4)
    ctx.save()
    ctx.translate(0, -120)
    ctx.scale(breathe, breathe)
    ctx.move_to(-62, -40)
    ctx.curve_to(-70, 30, -30, 80, 10, 78)
    ctx.curve_to(56, 76, 82, 20, 72, -30)
    ctx.curve_to(62, -80, -50, -96, -62, -40)
    ctx.close_path()
    ctx.set_source(rad_grad(-20, -40, 5, 120, [(0, P['light']), (0.5, P['body']), (1, mix(P['body'], '#000000', 0.4))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    setc(ctx, P['sheen'], 0.55)   # purple-blue gloss
    ellipse(ctx, -24, -38, 30, 14)
    ctx.fill()
    # wing
    fl = math.sin(t * 28) * flap
    ctx.save()
    ctx.translate(30, -30)
    ctx.rotate(-0.25 - fl * 0.9 - wing_up * 1.4)
    ctx.move_to(-10, -10)
    ctx.curve_to(40, -30, 90, -10, 96, 30)
    ctx.curve_to(60, 40, 10, 40, -14, 18)
    ctx.close_path()
    ctx.set_source(lin_grad(-10, 0, 96, 0, [(0, P['light']), (1, P['body'])]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.stroke()
    ctx.rectangle(44, 6, 26, 16)   # white wing patch
    setc(ctx, P['patch'])
    ctx.fill()
    ctx.restore()
    ctx.restore()
    # head
    hx, hy = -40, -232 + bow * 30
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(-bow * 0.4 + 0.04 * mouth * math.sin(t * 6))
    ellipse(ctx, 0, 0, 58, 54)
    ctx.set_source(rad_grad(-16, -20, 4, 70, [(0, P['light']), (0.55, P['body']), (1, mix(P['body'], '#000000', 0.4))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.stroke()
    # little tuft on the crown
    ctx.move_to(-6, -50)
    ctx.curve_to(-14, -76, 6, -84, 12, -66)
    ctx.curve_to(18, -80, 34, -70, 24, -48)
    fill_stroke(ctx, P['body'], 3, LINE)
    # yellow wattle behind and under the eye
    ctx.move_to(6, -6)
    ctx.curve_to(34, -24, 52, 4, 40, 26)
    ctx.curve_to(30, 44, 10, 40, 4, 22)
    ctx.close_path()
    fill_stroke(ctx, P['wattle'], 3, LINE)
    # beak (opens with mouth)
    op = min(max(mouth, 0), 1) * 0.42
    for sgn, ang in ((-1, -op), (1, op)):
        ctx.save()
        ctx.translate(-44, 6)
        ctx.rotate(ang * 0.6 * sgn * -1)
        ctx.move_to(0, -14 if sgn < 0 else 0)
        ctx.curve_to(-30, -14 if sgn < 0 else 0, -56, -6 if sgn < 0 else 2, -66, 2)
        ctx.curve_to(-50, 6 if sgn < 0 else 12, -24, 8 if sgn < 0 else 16, 0, 0 if sgn < 0 else 14)
        ctx.close_path()
        ctx.set_source(lin_grad(-66, -10, 0, 10, [(0, '#ffd06a'), (1, P['beak'])]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.restore()
    # eye
    ex, ey = -12, -10
    if eye_open < 0.15:
        ctx.move_to(ex - 14, ey)
        ctx.curve_to(ex - 6, ey + 7, ex + 6, ey + 7, ex + 14, ey)
        setc(ctx, '#f4f2ec')
        ctx.set_line_width(4)
        ctx.stroke()
    else:
        ellipse(ctx, ex, ey, 16, 17 * eye_open)
        fill_stroke(ctx, '#fbf8ef', 3, LINE)
        lx, ly = look
        ellipse(ctx, ex - 4 + lx * 5 * -face, ey + ly * 4, 10, 11 * eye_open)
        setc(ctx, '#3a2416')
        ctx.fill()
        ellipse(ctx, ex - 4 + lx * 5 * -face, ey + ly * 4, 5.5, 6 * eye_open)
        setc(ctx, '#0b0b0d')
        ctx.fill()
        ellipse(ctx, ex - 1 + lx * 5 * -face, ey - 4, 3.5, 3.5)
        setc(ctx, (1, 1, 1, 0.95))
        ctx.fill()
    if specs > 0.01:   # tiny half-moon reading glasses for her grammar moments
        ctx.save()
        ctx.translate(ex - 2, ey + 6)
        setc(ctx, '#c9a24a', specs)
        ctx.set_line_width(3)
        ctx.arc(0, 0, 18, 0.1, math.pi - 0.1)
        ctx.stroke()
        ctx.move_to(18, 0)
        ctx.line_to(46, -10)
        ctx.stroke()
        ctx.restore()
    ctx.restore()
    ctx.restore()


# ---------------------------------------------------------------- Chompu the goat
def goat(ctx, x, y, s, t=0.0, mouth=0.0, eye_open=1.0, chew=0.0, walk=0.0, face=1, paper=0.0, look=(0, 0),
         head_down=0.0, tail=1.0, bleat=0.0, **kw):
    """Chompu: a small white goat with one brown ear, side view, standing on (x, y). face 1 looks screen-right.
    chew 0..1 animates the jaw; paper > 0 shows a scrap of paper in the mouth; bleat opens the mouth wide."""
    lw = 4.0
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(face * s, s)
    # shadow
    ctx.save()
    ctx.scale(1, 0.2)
    ellipse(ctx, 0, 10, 120, 40)
    ctx.restore()
    setc(ctx, (0, 0, 0, 0.2))
    ctx.fill()
    # legs
    for k, lx in enumerate((-70, -40, 44, 74)):
        ph = math.sin(t * 9 + k * math.pi / 2) * walk
        ctx.move_to(lx, -110)
        ctx.line_to(lx + ph * 16, -12 + max(ph, 0) * -10)
        setc(ctx, LINE)
        ctx.set_line_width(26)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        ctx.move_to(lx, -110)
        ctx.line_to(lx + ph * 16, -12 + max(ph, 0) * -10)
        setc(ctx, '#f3efe6' if k % 2 else '#e6e0d4')
        ctx.set_line_width(18)
        ctx.stroke()
        ellipse(ctx, lx + ph * 16, -8 + max(ph, 0) * -10, 12, 8)   # hoof
        setc(ctx, '#4a3a32')
        ctx.fill()
    # tail
    tw = math.sin(t * 14) * 0.5 * tail
    ctx.save()
    ctx.translate(-100, -150)
    ctx.rotate(-0.9 + tw)
    ellipse(ctx, 0, -22, 12, 24)
    fill_stroke(ctx, '#f7f3ea', lw, LINE)
    ctx.restore()
    # body
    bob = math.sin(t * 9) * 3 * walk
    ctx.move_to(-110, -150 + bob)
    ctx.curve_to(-120, -210 + bob, -60, -224 + bob, 10, -218 + bob)
    ctx.curve_to(70, -214 + bob, 112, -200 + bob, 108, -150 + bob)
    ctx.curve_to(104, -100 + bob, 60, -92 + bob, 0, -94 + bob)
    ctx.curve_to(-60, -94 + bob, -104, -100 + bob, -110, -150 + bob)
    ctx.close_path()
    ctx.set_source(rad_grad(-20, -190, 10, 150, [(0, '#ffffff'), (0.6, '#f3efe6'), (1, '#d9d2c4')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # head
    hx, hy = 112, -236 + bob + head_down * 80
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(0.25 + head_down * 0.5 - bleat * 0.25)
    # neck
    ctx.move_to(-40, 20)
    ctx.line_to(-60, 80)
    ctx.line_to(-6, 88)
    ctx.line_to(10, 30)
    fill_stroke(ctx, '#efe9dd', lw, LINE)
    # horns (little nubs)
    for dx in (-14, 4):
        ctx.move_to(dx - 6, -40)
        ctx.curve_to(dx - 12, -66, dx - 26, -74, dx - 34, -70)
        ctx.curve_to(dx - 22, -60, dx - 10, -50, dx + 4, -40)
        fill_stroke(ctx, '#bfb39a', 3, LINE)
    # ears: brown one at the back, white one at the front
    for (ex, col, ang) in ((-36, '#8b5a32', 0.5), (14, '#f7f3ea', 0.2)):
        ctx.save()
        ctx.translate(ex, -22)
        ctx.rotate(ang + math.sin(t * 3 + ex) * 0.08)
        ellipse(ctx, -34, 0, 34, 13)
        fill_stroke(ctx, col, 3.5, LINE)
        ctx.restore()
    # skull and muzzle
    ctx.move_to(-30, -44)
    ctx.curve_to(10, -58, 40, -30, 70, 10)
    ctx.curve_to(80, 26, 70, 46, 50, 48)
    ctx.curve_to(20, 50, -20, 40, -36, 16)
    ctx.curve_to(-46, -6, -44, -36, -30, -44)
    ctx.close_path()
    ctx.set_source(rad_grad(-6, -30, 5, 90, [(0, '#ffffff'), (1, '#e7e1d4')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # nose
    ellipse(ctx, 66, 16, 9, 6)
    setc(ctx, '#d79a9a')
    ctx.fill()
    # mouth / jaw
    jaw = max(mouth, bleat, abs(math.sin(t * 8)) * chew * 0.6)
    ctx.move_to(40, 36)
    ctx.curve_to(52, 40 + jaw * 16, 64, 40 + jaw * 16, 72, 32)
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    if jaw > 0.3:
        ellipse(ctx, 58, 40 + jaw * 6, 10, 4 + jaw * 8)
        setc(ctx, '#6a2a2a')
        ctx.fill()
    # beard
    ctx.move_to(26, 44)
    ctx.curve_to(22, 70, 30, 84, 34, 92)
    ctx.curve_to(40, 80, 44, 64, 42, 44)
    fill_stroke(ctx, '#f7f3ea', 3, LINE)
    # paper scrap in mouth
    if paper > 0.01:
        ctx.save()
        ctx.translate(72, 38 + jaw * 8)
        ctx.rotate(0.3 + math.sin(t * 8) * 0.1 * chew)
        ctx.rectangle(-6, -14, 46 * paper, 30)
        fill_stroke(ctx, '#fbf6e6', 3, LINE)
        setc(ctx, '#55606e', 0.7)
        ctx.rectangle(4, -6, 30 * paper, 4)
        ctx.rectangle(4, 4, 24 * paper, 4)
        ctx.fill()
        ctx.restore()
    # eye (sleepy, mischievous, horizontal pupil)
    ex, ey = 6, -12
    ellipse(ctx, ex, ey, 15, 13 * max(eye_open, 0.12))
    fill_stroke(ctx, '#f3e3a8', 3, LINE)
    if eye_open > 0.2:
        ctx.rectangle(ex - 9 + look[0] * 3, ey - 3, 18, 6)
        setc(ctx, '#1a1410')
        ctx.fill()
        ellipse(ctx, ex + 5, ey - 5, 3, 3)
        setc(ctx, (1, 1, 1, 0.9))
        ctx.fill()
    ctx.move_to(ex - 16, ey - 12)   # heavy lid, a bit smug
    ctx.curve_to(ex - 4, ey - 16, ex + 8, ey - 15, ex + 16, ey - 9)
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    ctx.restore()
    ctx.restore()


# ---------------------------------------------------------------- Flippy, the split-flap arrivals board
FLAPS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:.!?'
MOOD_COL = {'on_time': '#5fe07a', 'delayed': '#ffb43a', 'cancelled': '#ff5148', 'off': '#555555', 'happy': '#5fe07a'}


def flippy(ctx, x0, y0, w, h, t=0.0, rows=('', '', ''), k=1.0, mood='on_time', eye_open=1.0, look=(0, 0),
           wobble=0.0, head='ARRIVALS', chars=16, glow=1.0, cols=None):
    """Draw Flippy at top-left (x0, y0), w x h. rows: up to 4 lines of text (upper-cased).
    k 0..1: how far the flaps have settled on the new text (each character settles in turn, flipping before).
    mood lamp colours the two round 'eye' lamps on top; wobble shakes the board (a sulk or a giggle)."""
    rnd = random.Random(int(t * 24) * 7 + 3)
    ctx.save()
    ctx.translate(x0 + w / 2, y0)
    ctx.rotate(math.sin(t * 9) * 0.02 * wobble)
    ctx.translate(-(x0 + w / 2), -y0)
    lw = max(3.0, w / 220)
    # hanging chains
    setc(ctx, '#3a3a40')
    ctx.set_line_width(lw)
    for fx in (0.15, 0.85):
        ctx.move_to(x0 + w * fx, y0 - h * 0.5)
        ctx.line_to(x0 + w * fx, y0)
        ctx.stroke()
    # eye lamps on top
    col = MOOD_COL.get(mood, '#5fe07a')
    for fx in (0.36, 0.64):
        cx, cy = x0 + w * fx, y0 - h * 0.02
        ellipse(ctx, cx, cy, w * 0.06, w * 0.06)
        fill_stroke(ctx, '#2a2a30', lw, LINE)
        eo = max(eye_open, 0.08)
        ctx.save()
        ctx.translate(cx + look[0] * w * 0.012, cy + look[1] * w * 0.012)
        ctx.scale(1, eo)
        ellipse(ctx, 0, 0, w * 0.042, w * 0.042)
        ctx.restore()
        ctx.set_source(rad_grad(cx - w * 0.01, cy - w * 0.012, 1, w * 0.05, [(0, mix(col, '#ffffff', 0.6)), (1, col)]))
        ctx.fill()
        if glow:
            ctx.set_source(rad_grad(cx, cy, 1, w * 0.14, [(0, hexc(col, 0.35 * glow)), (1, hexc(col, 0))]))
            ellipse(ctx, cx, cy, w * 0.14, w * 0.14)
            ctx.fill()
    # frame
    r = h * 0.06
    ctx.new_sub_path()
    ctx.arc(x0 + w - r, y0 + r, r, -math.pi / 2, 0)
    ctx.arc(x0 + w - r, y0 + h - r, r, 0, math.pi / 2)
    ctx.arc(x0 + r, y0 + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()
    ctx.set_source(lin_grad(0, y0, 0, y0 + h, [(0, '#2c3a52'), (1, '#1a2333')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw * 1.4)
    ctx.stroke()
    # header strip
    hh = h * 0.16
    scisets._text(ctx, head, x0 + w / 2, y0 + hh * 0.78, hh * 0.62, '#f2c14e', font='Inter', weight=cairo.FONT_WEIGHT_BOLD)
    # flap grid
    rows = [str(r_).upper() for r_ in rows][:4]
    nrows = max(len(rows), 3)
    pad = w * 0.035
    gx0, gy0 = x0 + pad, y0 + hh + pad * 0.4
    gw, gh = w - 2 * pad, h - hh - pad * 1.2
    n = cols or chars
    cw = gw / n
    ch = gh / nrows
    total = sum(len(r_) for r_ in rows) or 1
    idx = 0
    for ri in range(nrows):
        txt = rows[ri] if ri < len(rows) else ''
        txt = txt[:n]
        off = (n - len(txt)) // 2
        for ci in range(n):
            cx = gx0 + ci * cw
            cy = gy0 + ri * ch
            ctx.rectangle(cx + cw * 0.06, cy + ch * 0.06, cw * 0.88, ch * 0.88)
            setc(ctx, '#101218')
            ctx.fill()
            j = ci - off
            letter = txt[j] if 0 <= j < len(txt) else ' '
            if letter != ' ':
                settle = (idx + 0.5) / total
                idx += 1
                if k < settle:
                    if k <= 0.0:
                        continue
                    letter = rnd.choice(FLAPS)
                    flipping = True
                else:
                    flipping = False
                if letter != ' ':
                    size = min(ch * 0.66, cw * 1.05)
                    scisets._text(ctx, letter, cx + cw / 2, cy + ch * 0.5 + size * 0.36, size,
                                  '#f6f1e2' if not flipping else '#c9c3b0', font='Inter', weight=cairo.FONT_WEIGHT_BOLD)
            # split line across each flap
            ctx.move_to(cx + cw * 0.06, cy + ch * 0.5)
            ctx.line_to(cx + cw * 0.94, cy + ch * 0.5)
            setc(ctx, (0, 0, 0, 0.8))
            ctx.set_line_width(max(1.5, ch * 0.025))
            ctx.stroke()
    ctx.restore()


# ---------------------------------------------------------------- trains
def _rounded(ctx, x0, y0, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x0 + w - r, y0 + r, r, -math.pi / 2, 0)
    ctx.arc(x0 + w - r, y0 + h - r, r, 0, math.pi / 2)
    ctx.arc(x0 + r, y0 + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2)
    ctx.close_path()


def _wheel(ctx, x, y, r, roll, col='#3a2a22', lw=4):
    ellipse(ctx, x, y, r, r)
    fill_stroke(ctx, col, lw, LINE)
    setc(ctx, mix(col, '#ffffff', 0.4))
    ctx.set_line_width(lw * 0.6)
    for k in range(3):
        a = roll + k * math.pi / 3
        ctx.move_to(x - math.cos(a) * r * 0.8, y - math.sin(a) * r * 0.8)
        ctx.line_to(x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8)
        ctx.stroke()
    ellipse(ctx, x, y, r * 0.22, r * 0.22)
    setc(ctx, '#f2c14e')
    ctx.fill()


def card(ctx, x, y, s, word, col='#fbf6e6', ink='#22304a', ang=0.0, a=1.0, big=False):
    """A word card standing on a toy coach: (x, y) bottom centre."""
    if a <= 0.01 or not word:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.push_group()
    size = (52 if big else 44) * s
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    tw = max(ctx.text_extents(word).x_advance, 30 * s)
    w, h = tw + 40 * s, size * 1.5
    _rounded(ctx, -w / 2, -h, w, h, 10 * s)
    fill_stroke(ctx, col, 3.5 * s, LINE)
    scisets._text(ctx, word, 0, -h * 0.3, size, ink, font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


TOY = dict(engine='#d23a32', coach=('#2f8fd0', '#3fa55a', '#f2a93b', '#8a5cc2', '#e0548a'), van='#7a4a2a', wood='#c9965a')


def toy_train(ctx, x, y, s, t=0.0, words=(), shown=None, van=True, engine=True, van_dot=True, gap=None, moving=0.0,
              engine_word=None, van_word=None, coaches=3, bounce=0.0, dot_bitten=0.0, mark='.'):
    """Bittu's wooden toy train, engine on the screen-left, running along y (rails' top). words: one card per coach.
    shown: list of 0..1 alphas per card. engine_word puts a capital-letter card on the engine; van_word a full
    stop on the guard's van. dot_bitten 0..1 shows Chompu's bite out of the van's dot."""
    lw = 3.6 * s
    roll = t * 6 * moving
    n = max(coaches, len(words))
    cw = 170 * s
    g = 26 * s if gap is None else gap * s
    px = x
    # track
    ctx.rectangle(x - 40 * s, y + 30 * s, (n + 2) * (cw + g) + 120 * s, 10 * s)
    setc(ctx, '#8a6a4a')
    ctx.fill()
    for k in range(int(((n + 2) * (cw + g) + 120 * s) / (40 * s))):
        ctx.rectangle(x - 40 * s + k * 40 * s, y + 26 * s, 12 * s, 18 * s)
        setc(ctx, '#6a4a2a')
        ctx.fill()
    jig = lambda i: math.sin(t * 14 + i) * 3 * s * (moving + bounce)
    # engine
    if engine:
        ex = px
        j = jig(0)
        _rounded(ctx, ex, y - 110 * s + j, 150 * s, 110 * s, 14 * s)
        ctx.set_source(lin_grad(0, y - 110 * s, 0, y, [(0, mix(TOY['engine'], '#ffffff', 0.15)), (1, TOY['engine'])]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
        ctx.rectangle(ex + 90 * s, y - 180 * s + j, 60 * s, 74 * s)   # cab
        fill_stroke(ctx, TOY['engine'], lw, LINE)
        ctx.rectangle(ex + 100 * s, y - 166 * s + j, 40 * s, 30 * s)
        fill_stroke(ctx, '#cfe9f5', lw * 0.7, LINE)
        ctx.rectangle(ex + 18 * s, y - 166 * s + j, 30 * s, 60 * s)   # chimney
        fill_stroke(ctx, '#2a2a2a', lw, LINE)
        ellipse(ctx, ex, y - 60 * s + j, 14 * s, 14 * s)   # headlamp
        fill_stroke(ctx, '#ffe680', lw * 0.7, LINE)
        for wx in (ex + 34 * s, ex + 112 * s):
            _wheel(ctx, wx, y + 6 * s, 26 * s, roll, '#2a2a2a', lw)
        if engine_word:
            card(ctx, ex + 50 * s, y - 112 * s + j, s, engine_word[0], col='#fff3c2', ink='#b8312f',
                 a=engine_word[1] if isinstance(engine_word, tuple) else 1.0, big=True)
        px = ex + 150 * s + g
    # coaches
    for i in range(n):
        j = jig(i + 1)
        c = TOY['coach'][i % len(TOY['coach'])]
        _rounded(ctx, px, y - 96 * s + j, cw, 96 * s, 10 * s)
        ctx.set_source(lin_grad(0, y - 96 * s, 0, y, [(0, mix(c, '#ffffff', 0.15)), (1, c)]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
        for wx in (px + 34 * s, px + cw - 34 * s):
            _wheel(ctx, wx, y + 6 * s, 22 * s, roll, '#3a2a22', lw)
        # coupling
        ctx.rectangle(px - g, y - 30 * s + j, g, 8 * s)
        setc(ctx, '#3a3a3a')
        ctx.fill()
        if i < len(words) and words[i]:
            a = 1.0 if shown is None else (shown[i] if i < len(shown) else 1.0)
            card(ctx, px + cw / 2, y - 98 * s + j, s, words[i], a=a)
        px += cw + g
    # guard's van
    if van:
        j = jig(n + 2)
        _rounded(ctx, px, y - 120 * s + j, 140 * s, 120 * s, 10 * s)
        ctx.set_source(lin_grad(0, y - 120 * s, 0, y, [(0, mix(TOY['van'], '#ffffff', 0.15)), (1, TOY['van'])]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
        ctx.rectangle(px - g, y - 30 * s + j, g, 8 * s)
        setc(ctx, '#3a3a3a')
        ctx.fill()
        ctx.rectangle(px + 104 * s, y - 104 * s + j, 24 * s, 30 * s)   # red tail lamp
        fill_stroke(ctx, '#e0393e', lw * 0.6, LINE)
        for wx in (px + 32 * s, px + 108 * s):
            _wheel(ctx, wx, y + 6 * s, 22 * s, roll, '#3a2a22', lw)
        if van_dot:
            dx, dy = px + 58 * s, y - 60 * s + j
            if mark == '.':
                ellipse(ctx, dx, dy, 26 * s, 26 * s)
                fill_stroke(ctx, '#fbf6e6', lw * 0.8, LINE)
                ctx.save()
                if dot_bitten > 0.01:
                    ctx.arc(dx, dy, 15 * s, 0, 2 * math.pi)
                    ctx.clip()
                    ellipse(ctx, dx + 14 * s, dy - 12 * s, 14 * s * dot_bitten, 14 * s * dot_bitten)
                    ctx.set_operator(cairo.OPERATOR_SOURCE)
                    setc(ctx, '#fbf6e6')
                    ctx.fill()
                    ctx.reset_clip()
                    ctx.set_operator(cairo.OPERATOR_OVER)
                ctx.restore()
                ellipse(ctx, dx, dy, 15 * s, 15 * s)
                setc(ctx, '#1a1a22')
                ctx.fill()
                if dot_bitten > 0.01:
                    ellipse(ctx, dx + 14 * s, dy - 12 * s, 14 * s * dot_bitten, 14 * s * dot_bitten)
                    setc(ctx, '#fbf6e6')
                    ctx.fill()
            else:
                ellipse(ctx, dx, dy, 30 * s, 30 * s)
                fill_stroke(ctx, '#fbf6e6', lw * 0.8, LINE)
                scisets._text(ctx, mark, dx, dy + 18 * s, 54 * s, '#1a1a22', font='Kalam', weight=cairo.FONT_WEIGHT_BOLD)
        if van_word:
            card(ctx, px + 70 * s, y - 122 * s + j, s, van_word)


def blue_train(ctx, x, y, s, t=0.0, moving=0.0, steam=1.0, coaches=3):
    """The little blue narrow-gauge train, engine at screen-left (x = engine front), wheels on y."""
    lw = 4.2 * s
    roll = t * 5 * moving
    j = math.sin(t * 16) * 2 * s * moving
    # engine body
    ex = x
    _rounded(ctx, ex, y - 190 * s + j, 260 * s, 150 * s, 18 * s)
    ctx.set_source(lin_grad(0, y - 190 * s, 0, y - 40 * s, [(0, '#5aa0e6'), (0.6, '#2f6fb8'), (1, '#1f4f8a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    ctx.rectangle(ex + 170 * s, y - 280 * s + j, 100 * s, 100 * s)   # cab
    fill_stroke(ctx, '#2f6fb8', lw, LINE)
    ctx.rectangle(ex + 160 * s, y - 296 * s + j, 120 * s, 22 * s)
    fill_stroke(ctx, '#d23a32', lw, LINE)
    ctx.rectangle(ex + 186 * s, y - 262 * s + j, 66 * s, 46 * s)
    fill_stroke(ctx, '#fff3c2', lw * 0.7, LINE)
    ctx.rectangle(ex + 40 * s, y - 270 * s + j, 46 * s, 84 * s)   # chimney
    fill_stroke(ctx, '#2a2a30', lw, LINE)
    ctx.rectangle(ex + 30 * s, y - 280 * s + j, 66 * s, 16 * s)
    fill_stroke(ctx, '#2a2a30', lw, LINE)
    ellipse(ctx, ex + 6 * s, y - 130 * s + j, 22 * s, 22 * s)   # lamp
    fill_stroke(ctx, '#ffe680', lw * 0.8, LINE)
    ctx.rectangle(ex + 20 * s, y - 120 * s + j, 140 * s, 14 * s)
    setc(ctx, '#f2c14e')
    ctx.fill()
    for wx in (ex + 50 * s, ex + 130 * s, ex + 210 * s):
        _wheel(ctx, wx, y - 30 * s, 32 * s, roll, '#2a2a30', lw)
    # coaches
    px = ex + 280 * s
    for i in range(coaches):
        _rounded(ctx, px, y - 220 * s + j, 300 * s, 170 * s, 14 * s)
        ctx.set_source(lin_grad(0, y - 220 * s, 0, y - 50 * s, [(0, '#6fb0ee'), (1, '#2f6fb8')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
        ctx.rectangle(px - 10 * s, y - 232 * s + j, 320 * s, 20 * s)
        fill_stroke(ctx, '#e7e0cf', lw * 0.8, LINE)
        for k in range(4):
            ctx.rectangle(px + 22 * s + k * 70 * s, y - 196 * s + j, 50 * s, 56 * s)
            fill_stroke(ctx, '#fff3c2', lw * 0.6, LINE)
        ctx.rectangle(px + 10 * s, y - 108 * s + j, 280 * s, 10 * s)
        setc(ctx, '#f2c14e')
        ctx.fill()
        for wx in (px + 60 * s, px + 240 * s):
            _wheel(ctx, wx, y - 30 * s, 26 * s, roll, '#2a2a30', lw)
        px += 310 * s
    # steam puffs from the chimney
    if steam > 0.01:
        rnd = random.Random(5)
        for k in range(7):
            ph = (t * 0.7 + k / 7) % 1
            cx = ex + 63 * s + ph * 160 * s + rnd.uniform(-10, 10) * s
            cy = y - 290 * s - ph * 260 * s
            r = (24 + ph * 60) * s
            ellipse(ctx, cx, cy, r, r * 0.85)
            setc(ctx, (1, 1, 1, 0.75 * (1 - ph) * steam))
            ctx.fill()


# ---------------------------------------------------------------- the notice board (Nanu's handwritten notice)
NOTICE_FULL = ["The 9:15 train is late.", "Please wait in the reading room.", "Tea is free.",
               "Goats are not allowed on the platform.", "Thank you."]


def notice(ctx, x0, y0, w, h, lines=NOTICE_FULL, dots=True, eaten=0.0, t=0.0, hi=None):
    """A paper notice pinned on a wooden board. dots=False drops every full stop and capital letter after
    the first word (Chompu ate them). eaten 0..1 bites a corner. hi: index of a line to highlight."""
    ctx.rectangle(x0 - 16, y0 - 16, w + 32, h + 32)
    ctx.set_source(lin_grad(x0, 0, x0 + w, 0, [(0, '#8a5a32'), (1, '#6a4224')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.move_to(x0, y0)
    ctx.line_to(x0 + w, y0)
    if eaten > 0.01:
        ctx.line_to(x0 + w, y0 + h - 90 * eaten)
        for k in range(5):
            ctx.line_to(x0 + w - (k + 0.5) * 24 * eaten, y0 + h - (30 if k % 2 else 70) * eaten)
        ctx.line_to(x0 + w - 130 * eaten, y0 + h)
    else:
        ctx.line_to(x0 + w, y0 + h)
    ctx.line_to(x0, y0 + h)
    ctx.close_path()
    fill_stroke(ctx, '#fbf6e6', 3, LINE)
    for px_ in (x0 + 20, x0 + w - 20):
        ellipse(ctx, px_, y0 + 18, 8, 8)
        fill_stroke(ctx, '#d23a32', 2, LINE)
    if dots:
        txt = lines
    else:
        flat = ' '.join(lines).replace('.', '')
        ws = flat.split()
        flat = ' '.join([ws[0]] + [w_.lower() if w_ not in ('9:15',) else w_ for w_ in ws[1:]])
        # re-wrap into the same number of lines
        txt, cur = [], ''
        ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(h / 9.5)
        for w_ in flat.split():
            tt = (cur + ' ' + w_).strip()
            if ctx.text_extents(tt).x_advance > w - 50 and cur:
                txt.append(cur)
                cur = w_
            else:
                cur = tt
        txt.append(cur)
    size = h / 9.5
    y = y0 + 40 + size
    for i, ln in enumerate(txt):
        if hi is not None and i == hi:
            ctx.rectangle(x0 + 14, y - size * 0.9, w - 28, size * 1.2)
            setc(ctx, '#ffe680', 0.8)
            ctx.fill()
        scisets._text(ctx, ln, x0 + 25, y, size, '#22304a', font='Kalam', anchor='l', weight=cairo.FONT_WEIGHT_BOLD)
        y += size * 1.45


# ---------------------------------------------------------------- Shabdpur Junction
def _hills(ctx, t, tod='morning'):
    warm = tod == 'sunset'
    layers = [(560, '#9fb7c9', '#c9d6de', 0.9, 2), (700, '#7f9fb3', '#a9bfcc', 0.8, 5),
              (840, '#5f8a74', '#7fa58c', 1.0, 9), (980, '#4d7a5c', '#6a9470', 1.0, 13)]
    if warm:
        layers = [(560, '#b88a9a', '#e0b0a8', 0.9, 2), (700, '#9a7a90', '#c09aa0', 0.8, 5),
                  (840, '#6a7a62', '#8a9470', 1.0, 9), (980, '#4d6a4c', '#6a8460', 1.0, 13)]
    if tod == 'night':
        layers = [(560, '#4a5680', '#6a76a0', 0.9, 2), (700, '#3a4668', '#56628a', 0.8, 5),
                  (840, '#2a3a4e', '#40526a', 1.0, 9), (980, '#223244', '#34485c', 1.0, 13)]
    for (base, c0, c1, a, seed) in layers:
        rnd = random.Random(seed)
        ph = [rnd.uniform(0, 6) for _ in range(4)]
        ctx.move_to(-300, 1400)
        for xx in range(-300, 1400, 20):
            yy = base - 110 * (0.5 + 0.5 * math.sin(xx / 260 + ph[0])) - 50 * math.sin(xx / 97 + ph[1]) \
                 - 25 * math.sin(xx / 41 + ph[2])
            ctx.line_to(xx, yy)
        ctx.line_to(1400, 1400)
        ctx.close_path()
        ctx.set_source(lin_grad(0, base - 200, 0, base + 300, [(0, hexc(c1, a)), (1, hexc(c0, a))]))
        ctx.fill()
        # pine trees on the nearer ridges
        if seed >= 9:
            for k in range(26):
                xx = rnd.uniform(-200, 1300)
                yy = base - 110 * (0.5 + 0.5 * math.sin(xx / 260 + ph[0])) - 50 * math.sin(xx / 97 + ph[1]) \
                     - 25 * math.sin(xx / 41 + ph[2]) + rnd.uniform(10, 60)
                hh = rnd.uniform(50, 110) * (1.3 if seed == 13 else 1.0)
                ctx.move_to(xx, yy - hh)
                ctx.line_to(xx + hh * 0.28, yy)
                ctx.line_to(xx - hh * 0.28, yy)
                ctx.close_path()
                setc(ctx, mix(c0, '#20402c', 0.45))
                ctx.fill()
        # drifting mist band in front of each layer
        for m in range(3):
            mx = (m * 520 + t * (8 + seed)) % 1700 - 400
            ctx.set_source(rad_grad(mx, base + 10, 10, 360, [(0, (1, 1, 1, 0.12 if tod == 'night' else 0.38)), (1, (1, 1, 1, 0))]))
            ctx.save()
            ctx.translate(mx, base + 10)
            ctx.scale(1, 0.22)
            ellipse(ctx, 0, 0, 360, 360)
            ctx.restore()
            ctx.fill()


def _clock_tower(ctx, t, x=200, top=300, bottom=760, clock=(9, 12)):
    w = 220
    # tower body
    ctx.rectangle(x - w / 2, top + 90, w, bottom - top - 90)
    ctx.set_source(lin_grad(x - w / 2, 0, x + w / 2, 0, [(0, '#f1e4c8'), (1, '#d8c49c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    # roof
    poly(ctx, [(x - w / 2 - 26, top + 96), (x, top - 40), (x + w / 2 + 26, top + 96)])
    ctx.set_source(lin_grad(0, top - 40, 0, top + 96, [(0, '#c0453a'), (1, '#8e2b24')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.stroke()
    # clock
    cx, cy = x, top + 200
    ellipse(ctx, cx, cy, 78, 78)
    fill_stroke(ctx, '#8e2b24', 4, LINE)
    ellipse(ctx, cx, cy, 64, 64)
    fill_stroke(ctx, '#fbf6e6', 3, LINE)
    setc(ctx, LINE)
    for k in range(12):
        a = k * math.pi / 6
        ctx.move_to(cx + math.sin(a) * 52, cy - math.cos(a) * 52)
        ctx.line_to(cx + math.sin(a) * 60, cy - math.cos(a) * 60)
        ctx.set_line_width(4 if k % 3 == 0 else 2)
        ctx.stroke()
    hh, mm = clock
    for ang, ln, wd in ((math.pi * 2 * ((hh % 12) + mm / 60) / 12, 34, 7), (math.pi * 2 * mm / 60, 50, 4)):
        ctx.move_to(cx, cy)
        ctx.line_to(cx + math.sin(ang) * ln, cy - math.cos(ang) * ln)
        ctx.set_line_width(wd)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    # Myna Ma'am's ledge and her little round window
    ctx.rectangle(x - w / 2 - 20, top + 330, w + 40, 18)
    fill_stroke(ctx, '#8e2b24', 4, LINE)
    ellipse(ctx, x, top + 410, 34, 40)
    fill_stroke(ctx, '#3a2a30', 3, LINE)


SPOT = dict(myna=(240, 618), flippy=(560, 520, 480, 300), bench=(820, 1690), notice=(600, 1240), post=(980, 1620))


def platform(ctx, t, tod='morning', clock=(9, 12), flip=('', '', ''), flip_k=1.0, flip_mood='on_time', flip_eye=1.0,
             flip_look=(0, 0), flip_wobble=0.0, flip_head='ARRIVALS', notice_on=True, notice_dots=True,
             notice_eaten=0.0, notice_hi=None, train_x=None, train_moving=0.0, bench=True, letterbox=True, **kw):
    """Shabdpur Junction: misty hills, the track behind the platform, the station building with its clock tower
    on the left, Flippy hanging from the canopy bracket, the bench and the red post box on the right."""
    sky(ctx, t, tod)
    _hills(ctx, t, tod)
    # track bed behind the platform
    ctx.rectangle(-300, 1150, 1700, 200)
    setc(ctx, '#7d7466')
    ctx.fill()
    rnd = random.Random(11)
    for k in range(-10, 60):
        ctx.rectangle(k * 34, 1272, 18, 40)
        setc(ctx, '#5a4636')
        ctx.fill()
    for ry in (1268, 1300):
        ctx.rectangle(-300, ry, 1700, 9)
        setc(ctx, '#b8bcc4')
        ctx.fill()
        ctx.rectangle(-300, ry + 9, 1700, 4)
        setc(ctx, '#4a4a52')
        ctx.fill()
    # the blue train, when it is in
    if train_x is not None:
        blue_train(ctx, train_x, 1316, 1.0, t, moving=train_moving)
    # platform floor
    ctx.rectangle(-300, 1330, 1700, 1400)
    ctx.set_source(lin_grad(0, 1330, 0, 2500, [(0, '#c9c0ae'), (1, '#9c9486')]))
    ctx.fill()
    ctx.rectangle(-300, 1330, 1700, 26)
    setc(ctx, '#f2c14e')
    ctx.fill()
    setc(ctx, (0, 0, 0, 0.12))
    ctx.set_line_width(3)
    for k in range(-12, 24):   # stone slabs in soft perspective
        ctx.move_to(540 + k * 120 * 0.55, 1356)
        ctx.line_to(540 + k * 120 * 1.6, 1960)
        ctx.stroke()
    for yy in (1430, 1560, 1730):
        ctx.move_to(-300, yy)
        ctx.line_to(1400, yy)
        ctx.stroke()
    # station building on the left
    ctx.rectangle(-80, 720, 470, 640)
    ctx.set_source(lin_grad(-80, 0, 390, 0, [(0, '#f4e8cc'), (1, '#e2cfa6')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(-80, 1250, 470, 110)   # maroon dado
    fill_stroke(ctx, '#8e2b24', 4, LINE)
    _clock_tower(ctx, t, 200, 250, 740, clock)
    # station name board
    ctx.rectangle(-40, 770, 410, 96)
    fill_stroke(ctx, '#f2c14e', 4, LINE)
    scisets._text(ctx, 'SHABDPUR JN.', 165, 836, 52, '#1a1a22', font='Inter', weight=cairo.FONT_WEIGHT_BOLD)
    # ticket window
    ctx.rectangle(140, 960, 170, 200)
    fill_stroke(ctx, '#6a4224', 5, LINE)
    ctx.rectangle(156, 976, 138, 150)
    ctx.set_source(lin_grad(0, 976, 0, 1126, [(0, '#3a3a48'), (1, '#20202a')]))
    ctx.fill()
    for k in range(5):
        ctx.rectangle(160 + k * 28, 976, 4, 150)
        setc(ctx, '#c9a24a')
        ctx.fill()
    ctx.rectangle(146, 906, 158, 44)
    fill_stroke(ctx, '#2f6fb8', 3, LINE)
    scisets._text(ctx, 'TICKETS', 225, 938, 30, '#ffffff', font='Inter', weight=cairo.FONT_WEIGHT_BOLD)
    # reading room door
    ctx.rectangle(-30, 960, 140, 300)
    fill_stroke(ctx, '#3f7d4a', 4, LINE)
    scisets._text(ctx, 'READING', 40, 940, 24, '#22304a', font='Inter', weight=cairo.FONT_WEIGHT_BOLD)
    # canopy bracket and Flippy
    ctx.move_to(1110, 330)
    ctx.line_to(520, 330)
    setc(ctx, '#3a3a40')
    ctx.set_line_width(14)
    ctx.stroke()
    ctx.move_to(1110, 330)
    ctx.line_to(1000, 460)
    ctx.set_line_width(8)
    ctx.stroke()
    fx, fy, fw, fh = SPOT['flippy']
    flippy(ctx, fx, fy, fw, fh, t, rows=flip, k=flip_k, mood=flip_mood, eye_open=flip_eye, look=flip_look,
           wobble=flip_wobble, head=flip_head)
    # lamp post
    ctx.rectangle(468, 880, 14, 470)
    fill_stroke(ctx, '#2a2a30', 3, LINE)
    ctx.move_to(440, 880)
    ctx.line_to(510, 880)
    ctx.line_to(496, 830)
    ctx.line_to(454, 830)
    ctx.close_path()
    fill_stroke(ctx, '#2a2a30', 3, LINE)
    ellipse(ctx, 475, 866, 18, 12)
    setc(ctx, '#fff1b8')
    ctx.fill()
    # notice board on its stand
    if notice_on:
        nx, ny = SPOT['notice']
        ctx.rectangle(nx + 120, ny + 210, 12, 140)
        ctx.rectangle(nx + 290, ny + 210, 12, 140)
        setc(ctx, '#5a3a22')
        ctx.fill()
        notice(ctx, nx + 40, ny, 340, 220, dots=notice_dots, eaten=notice_eaten, t=t, hi=notice_hi)
    # red post box
    if letterbox:
        px, py = SPOT['post']
        ctx.rectangle(px - 46, py - 210, 92, 210)
        ctx.set_source(lin_grad(px - 46, 0, px + 46, 0, [(0, '#e2483e'), (1, '#a8261f')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(4)
        ctx.stroke()
        ellipse(ctx, px, py - 210, 52, 24)
        fill_stroke(ctx, '#c0352d', 4, LINE)
        ctx.rectangle(px - 30, py - 160, 60, 10)
        setc(ctx, LINE)
        ctx.fill()
    # bench
    if bench:
        bx, by = SPOT['bench']
        for lx in (bx - 150, bx + 150):
            ctx.rectangle(lx - 8, by - 120, 16, 120)
            setc(ctx, '#2a2a30')
            ctx.fill()
        for k in range(3):
            ctx.rectangle(bx - 190, by - 130 - k * 34, 380, 24)
            fill_stroke(ctx, '#3f7d4a', 3, LINE)


def platform_front(ctx, t, **kw):
    # soft morning haze at the very top and a little vignette at the bottom
    ctx.rectangle(-300, 1700, 1700, 1100)
    ctx.set_source(lin_grad(0, 1700, 0, 2400, [(0, (0, 0, 0, 0)), (1, (0.1, 0.08, 0.06, 0.25))]))
    ctx.fill()
    if kw.get('rain') and kw.get('tod'):   # rain in front of everybody (episode 11 on: they pass their own sky)
        rnd = random.Random(21)
        setc(ctx, (0.85, 0.92, 1, 0.42))
        ctx.set_line_width(3)
        for _ in range(130):
            xx = rnd.uniform(-60, 1200)
            yy = (rnd.uniform(0, 1960) + t * rnd.uniform(1300, 1700)) % 1960 - 20
            ctx.move_to(xx, yy)
            ctx.line_to(xx - 12, yy + 46)
        ctx.stroke()


def endcard(ctx, t, tod='morning', **kw):
    platform(ctx, t, tod=tod, **kw)
    ctx.rectangle(-300, -300, 1700, 2600)
    setc(ctx, (0.05, 0.07, 0.12, 0.45))
    ctx.fill()


scisets.SETS['platform'] = (platform, platform_front)
scisets.SETS['endcard'] = (endcard, None)

PROPS['suitcase'] = lambda ctx, x, y, sc, t=0.0: suitcase(ctx, x, y, sc, t)
PROPS['toy_train'] = lambda ctx, x, y, sc, t=0.0, **k: toy_train(ctx, x, y, sc, t, **k)
PROPS['wallet'] = lambda ctx, x, y, sc, t=0.0: word_wallet(ctx, x, y, sc, 4 * sc)
PROPS['card'] = lambda ctx, x, y, sc, t=0.0, word='', a=1.0, col='#fbf6e6', ink='#22304a', big=False: \
    card(ctx, x, y, sc, word, col=col, ink=ink, a=a, big=big)
