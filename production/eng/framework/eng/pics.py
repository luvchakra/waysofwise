"""Pictures for the big panel of The Ways of English, episode 11 on (eng/kit.py, spec dict(pic='name', ...)).

Each picture is drawn in a W x H box (0, 0 at the top left) and clipped to it: pic(ctx, w, h, t, k, **options), where
t is the episode clock and k goes 0..1 as the picture settles in.
"""
import math, random
import cairo
from .art import setc, ellipse, fill_stroke, lin_grad, rad_grad, mix, LINE, cat_sit, TIGER, MITHU, WHISKER, KAALU
from . import scisets, shabd, extras
from .sets import smooth, lerp

PICS = {}
BOLD = cairo.FONT_WEIGHT_BOLD


def pic(fn):
    PICS[fn.__name__] = fn
    return fn


def _t(ctx, txt, x, y, size, col='#22304a', font='Kalam', maxw=None):
    if maxw:
        ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, BOLD)
        ctx.set_font_size(size)
        tw = ctx.text_extents(txt).x_advance
        if tw > maxw:
            size *= maxw / tw
    scisets._text(ctx, txt, x, y, size, col, font=font, weight=BOLD)


def _sky(ctx, w, h, top='#8fc7e8', low='#fdf0d0'):
    ctx.rectangle(0, 0, w, h)
    ctx.set_source(lin_grad(0, 0, 0, h, [(0, top), (1, low)]))
    ctx.fill()


def _hill(ctx, w, h, y, amp, col, ph=0.0):
    ctx.move_to(0, h)
    for x in range(0, int(w) + 12, 12):
        ctx.line_to(x, y + math.sin(x / 70 + ph) * amp + math.sin(x / 31 + ph * 2) * amp * 0.3)
    ctx.line_to(w, h)
    ctx.close_path()
    setc(ctx, col)
    ctx.fill()


def _cap(ctx, x, y, s, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    shabd._cap(ctx, 0, 0, 40 * s, s, 3 * s, 48 * s, 30 * s, 0, '#28407a', '#b8312f')
    ctx.restore()


def _hut(ctx, x, y, s, col='#f4e8cc'):
    ctx.rectangle(x - 70 * s, y - 80 * s, 140 * s, 80 * s)
    fill_stroke(ctx, col, 3 * s, LINE)
    ctx.rectangle(x - 18 * s, y - 52 * s, 36 * s, 52 * s)
    fill_stroke(ctx, '#3f7d4a', 3 * s, LINE)
    ctx.move_to(x - 88 * s, y - 80 * s)
    ctx.line_to(x - 60 * s, y - 118 * s)
    ctx.line_to(x + 60 * s, y - 118 * s)
    ctx.line_to(x + 88 * s, y - 80 * s)
    ctx.close_path()
    fill_stroke(ctx, '#b8432f', 3 * s, LINE)


@pic
def steps(ctx, w, h, t, k, words=(), at=None, title=''):
    """A staircase of words, small to big. at: the step that glows."""
    _sky(ctx, w, h, '#fff3d6', '#ffe0b0')
    n = len(words)
    sw = w / n
    for i, wd in enumerate(words):
        a = smooth(k * n - i * 0.7)
        if a <= 0.01:
            continue
        sh = (h * 0.24 + (h * 0.50) * i / max(1, n - 1)) * a
        ctx.rectangle(i * sw + 4, h - sh, sw - 8, sh)
        on = at is not None and i == at
        fill_stroke(ctx, '#f2a93b' if on else ('#2f8fd0', '#3fa55a', '#8a5cc2', '#e0548a')[i % 4], 3, LINE)
        _t(ctx, wd, i * sw + sw / 2, h - sh - 12, 20 + 12 * i, '#22304a', maxw=sw * 1.12)


@pic
def cap_place(ctx, w, h, t, k, word='on', label=''):
    """Bittu's cap and the signal hut: on, under, beside, behind... the word is written big at the top."""
    _sky(ctx, w, h)
    _hill(ctx, w, h, h * 0.62, 14, '#8fbf8a')
    ctx.rectangle(0, h * 0.86, w, h * 0.14)
    setc(ctx, '#c9c0ae')
    ctx.fill()
    x, y = w * 0.5, h * 0.88
    if word == 'behind':
        _cap(ctx, x + 74, y - 34, 0.95)
    if word == 'under':   # the hut stands on legs
        for lx in (-56, 56):
            ctx.rectangle(x + lx - 5, y - 60, 10, 60)
            fill_stroke(ctx, '#6a4224', 2, LINE)
        _hut(ctx, x, y - 58, 0.95)
        _cap(ctx, x, y - 8, 0.8)
    else:
        _hut(ctx, x, y, 1.15)
    if word == 'on':
        _cap(ctx, x, y - 140, 0.95, math.sin(t * 2) * 0.05)
    if word == 'beside':
        _cap(ctx, x + 150, y - 6, 0.95)
    _t(ctx, label or word.upper(), w * 0.16, h * 0.24, 48, '#c8302a', maxw=w * 0.27)


@pic
def cap_fly(ctx, w, h, t, k, way='over', u=None):
    """The cap's journey: over the bridge, through the tunnel, between two coaches."""
    _sky(ctx, w, h)
    _hill(ctx, w, h, h * 0.55, 16, '#8fbf8a', 1.0)
    f = (t * 0.33) % 1.0
    if way == 'over':
        ctx.rectangle(0, h * 0.84, w, h * 0.16)
        setc(ctx, '#5aa7d6')
        ctx.fill()
        ctx.rectangle(0, h * 0.60, w, 16)
        fill_stroke(ctx, '#a8643a', 3, LINE)
        for i in range(4):
            cx = w * (i + 0.5) / 4
            ctx.move_to(cx - w * 0.11, h * 0.86)
            ctx.curve_to(cx - w * 0.11, h * 0.60, cx + w * 0.11, h * 0.60, cx + w * 0.11, h * 0.86)
            setc(ctx, '#a8643a')
            ctx.set_line_width(12)
            ctx.stroke()
        _cap(ctx, lerp(-40, w + 40, f), h * 0.46 - 50 * math.sin(f * math.pi), 0.9, f * 5)
    elif way == 'through':
        ctx.rectangle(0, h * 0.86, w, h * 0.14)
        setc(ctx, '#7d7466')
        ctx.fill()
        hole = (w * 0.30, w * 0.70)
        x = lerp(-40, w + 40, f)
        _hill(ctx, w, h, h * 0.40, 8, '#6a9470', 2.0)
        ctx.rectangle(0, h * 0.86, w, h * 0.14)
        setc(ctx, '#7d7466')
        ctx.fill()
        for cx in hole:
            ctx.arc(cx, h * 0.86, 62, math.pi, 0)
            ctx.close_path()
            fill_stroke(ctx, '#20202a', 9, '#8a7a68')
        if not hole[0] < x < hole[1]:
            _cap(ctx, x, h * 0.80, 0.85, f * 6)
    else:   # between
        ctx.rectangle(0, h * 0.86, w, h * 0.14)
        setc(ctx, '#7d7466')
        ctx.fill()
        for cx in (w * 0.18, w * 0.82):
            ctx.rectangle(cx - 100, h * 0.42, 200, h * 0.38)
            fill_stroke(ctx, '#2f6fb8', 4, LINE)
            for q in (-60, 0, 60):
                ctx.rectangle(cx + q - 20, h * 0.48, 40, h * 0.13)
                fill_stroke(ctx, '#fff1b8', 3, LINE)
            for q in (-60, 60):
                shabd._wheel(ctx, cx + q, h * 0.83, 20, 0)
        ctx.rectangle(w * 0.18 + 100, h * 0.70, w * 0.64 - 200, 8)
        setc(ctx, '#3a3a40')
        ctx.fill()
        _cap(ctx, w * 0.5, h * 0.66 + math.sin(t * 3) * 6, 0.85, math.sin(t * 3) * 0.1)
    _t(ctx, way.upper(), w * 0.5, h * 0.20, 44, '#c8302a')


@pic
def coaches(ctx, w, h, t, k, words=(), hooks=(), upto=None):
    """Idea coaches joined by hook words: words = the ideas, hooks = the joining words between them."""
    _sky(ctx, w, h, '#bfe0f2', '#fdf3dc')
    n = len(words)
    rh = h / n
    cols = ('#2f8fd0', '#3fa55a', '#e0548a', '#8a5cc2')
    for i, wd in enumerate(words):
        y = i * rh + rh * 0.12
        ctx.rectangle(w * 0.06, y, w * 0.88, rh * 0.52)
        fill_stroke(ctx, cols[i % 4], 3, LINE)
        _t(ctx, wd, w * 0.5, y + rh * 0.38, min(34, rh * 0.34), '#ffffff', maxw=w * 0.8)
    for i, hk in enumerate(hooks[:n - 1]):
        a = smooth(k * (n - 1) * 1.4 - i)
        if a <= 0.01:
            continue
        y = (i + 1) * rh - rh * 0.12
        ctx.save()
        ctx.translate(w * 0.5, y)
        ctx.scale(a, a)
        shabd._rounded(ctx, -86, -20, 172, 42, 20)
        fill_stroke(ctx, '#f2c14e', 3, LINE)
        _t(ctx, hk, 0, 12, 34, '#22304a')
        ctx.restore()


@pic
def fan(ctx, w, h, t, k, on=1.0):
    _sky(ctx, w, h, '#f4e8cc', '#e8d6ae')
    ctx.rectangle(w / 2 - 5, 0, 10, h * 0.42)
    fill_stroke(ctx, '#6c727a', 3, LINE)
    a0 = t * 9 * on
    for i in range(3):
        a = a0 + i * 2 * math.pi / 3
        ctx.save()
        ctx.translate(w / 2, h * 0.46)
        ctx.scale(1, 0.34)
        ctx.rotate(a)
        ctx.rectangle(20, -20, 170, 40)
        fill_stroke(ctx, '#a8643a', 4, LINE)
        ctx.restore()
    ellipse(ctx, w / 2, h * 0.46, 34, 20)
    fill_stroke(ctx, '#c9a24a', 3, LINE)
    if on:
        setc(ctx, (0.3, 0.5, 0.7, 0.45))
        ctx.set_line_width(5)
        for i in range(5):
            x = w * (0.16 + 0.17 * i)
            y = h * 0.66 + ((t * 60 + i * 23) % 50)
            ctx.move_to(x, y)
            ctx.curve_to(x + 14, y + 12, x - 14, y + 24, x, y + 38)
            ctx.stroke()


@pic
def cats_dogs(ctx, w, h, t, k):
    """What Bittu imagines: cats and dogs falling out of a cloud."""
    _sky(ctx, w, h, '#5f7a94', '#a9bfcc')
    pals = (TIGER, MITHU, WHISKER, KAALU, TIGER, WHISKER)
    for i, p in enumerate(pals):
        x = w * (0.10 + 0.16 * i)
        y = ((t * 78 + (i * 5 % 6) * (h + 160) / 6) % (h + 160)) - 20
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(math.sin(t * 2 + i) * 0.4)
        if i % 2:
            _dog(ctx, 0, 0, 0.52)
        else:
            cat_sit(ctx, p, 0, 0, 0.30, t + i, mood='calm')
        ctx.restore()
    for i in range(7):
        ellipse(ctx, w * i / 6, 6 + 10 * (i % 2), 62, 42)
        setc(ctx, '#dfe6ee')
        ctx.fill()


def _dog(ctx, x, y, s):
    """A small brown puppy sitting, feet at x, y."""
    ellipse(ctx, x, y - 44 * s, 40 * s, 46 * s)
    fill_stroke(ctx, '#c98a4a', 4 * s, LINE)
    ellipse(ctx, x, y - 112 * s, 44 * s, 40 * s)
    fill_stroke(ctx, '#d89c5c', 4 * s, LINE)
    for sd in (-1, 1):
        ellipse(ctx, x + sd * 44 * s, y - 104 * s, 14 * s, 34 * s)
        fill_stroke(ctx, '#8a5a32', 4 * s, LINE)
        ellipse(ctx, x + sd * 16 * s, y - 118 * s, 6 * s, 8 * s)
        setc(ctx, '#1a1410')
        ctx.fill()
        ellipse(ctx, x + sd * 22 * s, y - 6 * s, 16 * s, 10 * s)
        fill_stroke(ctx, '#f0d4a8', 4 * s, LINE)
    ellipse(ctx, x, y - 96 * s, 20 * s, 14 * s)
    fill_stroke(ctx, '#f0d4a8', 3 * s, LINE)
    ellipse(ctx, x, y - 102 * s, 8 * s, 6 * s)
    setc(ctx, '#1a1410')
    ctx.fill()


@pic
def cake(ctx, w, h, t, k):
    _sky(ctx, w, h, '#ffe6ee', '#fff6e6')
    ellipse(ctx, w / 2, h * 0.84, 170, 26)
    fill_stroke(ctx, '#ffffff', 4, LINE)
    ctx.move_to(w * 0.30, h * 0.80)
    ctx.line_to(w * 0.30, h * 0.46)
    ctx.line_to(w * 0.70, h * 0.36)
    ctx.line_to(w * 0.70, h * 0.80)
    ctx.close_path()
    fill_stroke(ctx, '#e7a96a', 4, LINE)
    ctx.move_to(w * 0.30, h * 0.60)
    ctx.line_to(w * 0.70, h * 0.56)
    setc(ctx, '#fff6e6')
    ctx.set_line_width(20)
    ctx.stroke()
    ctx.move_to(w * 0.27, h * 0.48)
    ctx.line_to(w * 0.71, h * 0.30)
    ctx.line_to(w * 0.71, h * 0.40)
    ctx.line_to(w * 0.29, h * 0.54)
    ctx.close_path()
    fill_stroke(ctx, '#e0548a', 4, LINE)
    ellipse(ctx, w * 0.56, h * 0.29, 17, 17)
    fill_stroke(ctx, '#d23a32', 3, LINE)
    _t(ctx, 'EASY!', w * 0.5, h * 0.17, 40, '#c8302a')


@pic
def cat_bag(ctx, w, h, t, k):
    _sky(ctx, w, h, '#e6f0d8', '#fff6e0')
    up = smooth(k * 1.6 - 0.4)
    cat_sit(ctx, TIGER, w / 2, h * 0.98 - 90 * up, 0.62, t, look=(0.2, 0))
    ctx.move_to(w * 0.33, h * 0.62)
    ctx.curve_to(w * 0.26, h * 0.9, w * 0.30, h, w * 0.36, h)
    ctx.line_to(w * 0.64, h)
    ctx.curve_to(w * 0.70, h, w * 0.74, h * 0.9, w * 0.67, h * 0.62)
    ctx.curve_to(w * 0.6, h * 0.68, w * 0.4, h * 0.68, w * 0.33, h * 0.62)
    ctx.close_path()
    fill_stroke(ctx, '#b98a5a', 4, LINE)


@pic
def case(ctx, w, h, t, k, wob=0.0):
    """Aunty's suitcase, Raja, on a small stage."""
    _sky(ctx, w, h, '#f6e2ea', '#fff3dc')
    ctx.rectangle(0, h * 0.88, w, h * 0.12)
    setc(ctx, '#c9965a')
    ctx.fill()
    ctx.save()
    ctx.translate(w / 2, h * 0.88)
    ctx.rotate(math.sin(t * 9) * 0.03 * wob)
    shabd.suitcase(ctx, 0, 0, 0.72, t)
    ctx.restore()


@pic
def bell(ctx, w, h, t, k, ring=1.0, goat=False):
    """The station bell with the lost suitcase beside it."""
    _sky(ctx, w, h, '#243352', '#6a6a8e')
    ctx.rectangle(0, h * 0.86, w, h * 0.14)
    setc(ctx, '#8a8276')
    ctx.fill()
    ctx.rectangle(w * 0.20, h * 0.10, 12, h * 0.76)
    fill_stroke(ctx, '#5a3a22', 3, LINE)
    ctx.rectangle(w * 0.20, h * 0.10, 120, 12)
    fill_stroke(ctx, '#5a3a22', 3, LINE)
    ctx.save()
    ctx.translate(w * 0.20 + 100, h * 0.12)
    ctx.rotate(math.sin(t * 6) * 0.22 * ring)
    ctx.move_to(-14, 14)
    ctx.curve_to(-20, 50, -30, 66, -42, 82)
    ctx.line_to(42, 82)
    ctx.curve_to(30, 66, 20, 50, 14, 14)
    ctx.close_path()
    fill_stroke(ctx, '#e0a91c', 4, LINE)
    ellipse(ctx, 0, 90, 10, 10)
    fill_stroke(ctx, '#8a5a14', 3, LINE)
    ctx.restore()
    if goat is not None:
        shabd.suitcase(ctx, w * 0.68, h * 0.90, 0.55, t)
        if goat:
            shabd.goat(ctx, w * 0.68, h * 0.90 - 140, 0.42, t, eye_open=0.1, face=-1, head_down=0.5)


@pic
def storm(ctx, w, h, t, k, light=0.0):
    """Rainy dark hills; light 0..1: the lamp of a train coming."""
    _sky(ctx, w, h, '#1c2540', '#42506e')
    _hill(ctx, w, h, h * 0.52, 22, '#26344a', 0.5)
    _hill(ctx, w, h, h * 0.70, 12, '#1c2a34', 2.2)
    if light:
        x, y = w * 0.62, h * 0.66
        ctx.set_source(rad_grad(x, y, 2, 150, [(0, (1, 0.93, 0.6, 0.95 * light)), (0.15, (1, 0.9, 0.55, 0.6 * light)), (1, (1, 0.9, 0.5, 0))]))
        ctx.rectangle(0, 0, w, h)
        ctx.fill()
    setc(ctx, (0.75, 0.85, 1, 0.45))
    ctx.set_line_width(2.5)
    rnd = random.Random(9)
    for i in range(60):
        x = rnd.uniform(0, w + 60)
        y = (rnd.uniform(0, h) + t * 520) % (h + 40) - 20
        ctx.move_to(x, y)
        ctx.line_to(x - 9, y + 26)
    ctx.stroke()


@pic
def whale(ctx, w, h, t, k):
    """If I were a whale: a whale in the clouds."""
    _sky(ctx, w, h, '#7a8fe0', '#f6c9dc')
    for i in range(5):
        ellipse(ctx, (w * i / 4 + t * 12) % (w + 160) - 80, h * (0.78 + 0.08 * (i % 2)), 92, 40)
        setc(ctx, '#ffffff', 0.85)
        ctx.fill()
    y = h * 0.46 + math.sin(t * 1.6) * 10
    ctx.move_to(w * 0.18, y + 6)
    ctx.curve_to(w * 0.18, y - 92, w * 0.60, y - 96, w * 0.72, y - 6)
    ctx.curve_to(w * 0.78, y - 30, w * 0.78, y - 60, w * 0.74, y - 78)
    ctx.curve_to(w * 0.84, y - 74, w * 0.87, y - 60, w * 0.86, y - 48)
    ctx.curve_to(w * 0.92, y - 58, w * 0.97, y - 54, w, y - 42)
    ctx.curve_to(w * 0.92, y + 4, w * 0.80, y + 74, w * 0.46, y + 72)
    ctx.curve_to(w * 0.28, y + 72, w * 0.18, y + 46, w * 0.18, y + 6)
    ctx.close_path()
    fill_stroke(ctx, '#3f6fb0', 4, LINE)
    ctx.move_to(w * 0.19, y + 22)
    ctx.curve_to(w * 0.30, y + 40, w * 0.48, y + 40, w * 0.58, y + 60)
    ctx.curve_to(w * 0.40, y + 78, w * 0.22, y + 66, w * 0.19, y + 22)
    ctx.close_path()
    fill_stroke(ctx, '#dfeaf6', 3, LINE)
    ellipse(ctx, w * 0.29, y - 4, 7, 9)
    setc(ctx, '#101218')
    ctx.fill()


@pic
def lion(ctx, w, h, t, k):
    """A child's painting of a lion."""
    _sky(ctx, w, h, '#fff0c8', '#ffd98a')
    x, y = w / 2, h * 0.52
    for i in range(16):
        a = i * math.pi / 8 + math.sin(t * 1.5) * 0.04
        ellipse(ctx, x + math.cos(a) * 88, y + math.sin(a) * 88, 32, 32)
        fill_stroke(ctx, '#c8692a', 3, LINE)
    ellipse(ctx, x, y, 86, 82)
    fill_stroke(ctx, '#f8b56a', 4, LINE)
    for sd in (-1, 1):
        ellipse(ctx, x + sd * 32, y - 18, 9, 12)
        setc(ctx, '#1a1410')
        ctx.fill()
        for q in (-6, 6):
            ctx.move_to(x + sd * 26, y + 26 + q)
            ctx.line_to(x + sd * 78, y + 22 + q * 2.4)
            setc(ctx, LINE)
            ctx.set_line_width(3)
            ctx.stroke()
    ctx.move_to(x - 14, y + 8)
    ctx.line_to(x + 14, y + 8)
    ctx.line_to(x, y + 24)
    ctx.close_path()
    fill_stroke(ctx, '#7a3a2a', 3, LINE)
    ctx.move_to(x - 30, y + 36)
    ctx.curve_to(x - 14, y + 54, x + 14, y + 54, x + 30, y + 36)
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()


@pic
def moon(ctx, w, h, t, k, coin=False):
    _sky(ctx, w, h, '#141c3c', '#3a4676')
    rnd = random.Random(2)
    for i in range(34):
        ellipse(ctx, rnd.uniform(0, w), rnd.uniform(0, h * 0.8), 2.4, 2.4)
        setc(ctx, '#fff6d8', 0.5 + 0.5 * math.sin(t * 2 + i))
        ctx.fill()
    x, y = w / 2, h * 0.44
    ctx.set_source(rad_grad(x, y, 60, 190, [(0, (1, 0.97, 0.8, 0.5)), (1, (1, 0.97, 0.8, 0))]))
    ctx.rectangle(0, 0, w, h)
    ctx.fill()
    ellipse(ctx, x, y, 84, 84)
    fill_stroke(ctx, '#e8ecf0' if coin else '#fdf3c8', 4, LINE)
    if coin:
        ellipse(ctx, x, y, 68, 68)
        setc(ctx, '#9aa1aa')
        ctx.set_line_width(4)
        ctx.stroke()
        _t(ctx, '1', x, y + 32, 90, '#7a818b', font='Yatra One')
    else:   # a bite out of it
        for bx, by, r in ((66, -44, 26), (84, -10, 26), (40, -76, 22)):
            ellipse(ctx, x + bx, y + by, r, r)
            setc(ctx, '#202a50')
            ctx.fill()
    _hill(ctx, w, h, h * 0.88, 10, '#1c2a34')


@pic
def roads(ctx, w, h, t, k, glow=None):
    """Two roads diverging in a yellow wood. glow: 0 left, 1 right, None neither."""
    _sky(ctx, w, h, '#fbe3a0', '#fff3cf')
    ctx.rectangle(0, h * 0.44, w, h * 0.56)
    ctx.set_source(lin_grad(0, h * 0.44, 0, h, [(0, '#e0b040'), (1, '#b98426')]))
    ctx.fill()
    for i, (tx, c) in enumerate(((w * 0.16, '#f3dfb4'), (w * 0.84, '#d9c98a'))):
        ctx.move_to(w * 0.42, h)
        ctx.curve_to(w * 0.45, h * 0.72, w * 0.46, h * 0.66, tx - 12, h * 0.45)
        ctx.line_to(tx + 12, h * 0.45)
        ctx.curve_to(w * 0.55, h * 0.66, w * 0.56, h * 0.74, w * 0.58, h)
        ctx.close_path()
        setc(ctx, c if glow != i else '#fff2b8')
        ctx.fill()
    rnd = random.Random(5)
    trees = sorted(((rnd.uniform(0, w), rnd.uniform(h * 0.46, h * 0.86)) for _ in range(34)), key=lambda p: p[1])
    for x, y in trees:
        f = (y - h * 0.44) / (h * 0.56)
        road = abs(x - w * 0.5) < 40 + 60 * f or min(abs(x - lerp(w * 0.16, w * 0.46, f * 1.8)), abs(x - lerp(w * 0.84, w * 0.54, f * 1.8))) < 24
        if road:
            continue
        s = 0.5 + f
        ctx.rectangle(x - 4 * s, y - 60 * s, 8 * s, 60 * s)
        fill_stroke(ctx, '#7a5532', 2, LINE)
        ellipse(ctx, x, y - 78 * s, 30 * s, 36 * s)
        fill_stroke(ctx, rnd.choice(('#f2c14e', '#e8a52e', '#f7d774', '#d98f2a')), 2.5, LINE)
    for i in range(12):   # falling leaves
        x = (rnd.uniform(0, w) + math.sin(t + i) * 20) % w
        y = (rnd.uniform(0, h) + t * 26) % h
        ellipse(ctx, x, y, 6, 4)
        setc(ctx, '#d9772a')
        ctx.fill()


@pic
def tiffin_spill(ctx, w, h, t, k):
    _sky(ctx, w, h, '#ffe9c9', '#fff6e6')
    ctx.rectangle(0, h * 0.80, w, h * 0.20)
    setc(ctx, '#c9c0ae')
    ctx.fill()
    ctx.save()
    ctx.translate(w * 0.34, h * 0.86)
    ctx.rotate(-1.35)
    extras.tiffin(ctx, 0, 40, 0.95, t, tiers=3)
    ctx.restore()
    for x, y in ((0.66, 0.86), (0.75, 0.90), (0.84, 0.85), (0.71, 0.80)):
        ellipse(ctx, w * x, h * y, 19, 19)
        fill_stroke(ctx, '#f2a93b', 3, LINE)
    ctx.set_line_width(5)
    setc(ctx, '#c8302a')
    for a in (-0.9, -0.5, -0.1):
        ctx.move_to(w * 0.62 + math.cos(a) * 30, h * 0.56 + math.sin(a) * 30)
        ctx.line_to(w * 0.62 + math.cos(a) * 62, h * 0.56 + math.sin(a) * 62)
        ctx.stroke()
    _t(ctx, 'CRASH!', w * 0.5, h * 0.24, 56, '#c8302a')


@pic
def eyes(ctx, w, h, t, k, who='aunty'):
    """The same crash through three pairs of eyes: a monster, white lightning, a small goat."""
    _sky(ctx, w, h, '#3a2a5a', '#7a5a8a')
    if who == 'aunty':
        x, y = w / 2, h * 0.60
        ellipse(ctx, x, y, 130, 110)
        fill_stroke(ctx, '#5a8a4a', 5, LINE)
        for sd in (-1, 1):
            ctx.move_to(x + sd * 60, y - 90)
            ctx.line_to(x + sd * 96, y - 150)
            ctx.line_to(x + sd * 100, y - 66)
            ctx.close_path()
            fill_stroke(ctx, '#f0d8a8', 4, LINE)
            ellipse(ctx, x + sd * 44, y - 22, 26, 30)
            fill_stroke(ctx, '#fff1b8', 4, LINE)
            ellipse(ctx, x + sd * 40, y - 16, 10, 12)
            setc(ctx, '#c8302a')
            ctx.fill()
        ctx.move_to(x - 70, y + 30)
        for i in range(8):
            ctx.line_to(x - 70 + 20 * i, y + (52 if i % 2 else 30))
        ctx.line_to(x + 70, y + 30)
        ctx.close_path()
        fill_stroke(ctx, '#ffffff', 4, LINE)
    elif who == 'bittu':
        a = 0.6 + 0.4 * abs(math.sin(t * 7))
        ctx.set_source(rad_grad(w / 2, h / 2, 10, 260, [(0, (1, 1, 1, 0.8 * a)), (1, (1, 1, 1, 0))]))
        ctx.rectangle(0, 0, w, h)
        ctx.fill()
        ctx.move_to(w * 0.56, h * 0.06)
        for x, y in ((0.36, 0.54), (0.49, 0.54), (0.40, 0.95), (0.68, 0.42), (0.53, 0.42), (0.66, 0.06)):
            ctx.line_to(w * x, h * y)
        ctx.close_path()
        fill_stroke(ctx, '#ffffff', 5, LINE)
    else:
        _sky(ctx, w, h, '#ffe9c9', '#fff6e6')
        shabd.goat(ctx, w * 0.46, h * 0.95, 0.80, t, chew=1.0, face=1)


@pic
def tea(ctx, w, h, t, k):
    """Nanu's tea with the SALT tin beside it."""
    _sky(ctx, w, h, '#f0dcc0', '#fff1dc')
    ctx.rectangle(0, h * 0.82, w, h * 0.18)
    setc(ctx, '#a8703c')
    ctx.fill()
    x, y = w * 0.34, h * 0.86
    ctx.move_to(x - 62, y - 110)
    ctx.line_to(x - 46, y)
    ctx.line_to(x + 46, y)
    ctx.line_to(x + 62, y - 110)
    ctx.close_path()
    fill_stroke(ctx, '#dfe9ee', 4, LINE)
    ctx.move_to(x - 58, y - 86)
    ctx.line_to(x - 46, y - 4)
    ctx.line_to(x + 46, y - 4)
    ctx.line_to(x + 58, y - 86)
    ctx.close_path()
    setc(ctx, '#c07a3c')
    ctx.fill()
    setc(ctx, (1, 1, 1, 0.8))
    ctx.set_line_width(7)
    for i in (-1, 0, 1):
        xx = x + i * 26 + math.sin(t * 2 + i) * 5
        ctx.move_to(xx, y - 120)
        ctx.curve_to(xx + 14, y - 142, xx - 14, y - 160, xx, y - 184)
        ctx.stroke()
    ctx.rectangle(w * 0.62, h * 0.38, 116, h * 0.47)
    fill_stroke(ctx, '#2f8fd0', 4, LINE)
    ctx.rectangle(w * 0.62 - 6, h * 0.32, 128, 24)
    fill_stroke(ctx, '#dfe6ee', 4, LINE)
    ctx.rectangle(w * 0.62 + 10, h * 0.52, 96, 52)
    fill_stroke(ctx, '#ffffff', 3, LINE)
    _t(ctx, 'SALT', w * 0.62 + 58, h * 0.52 + 38, 36, '#c8302a')


@pic
def photo(ctx, w, h, t, k):
    """An old photograph: two young men and their engine."""
    ctx.rectangle(0, 0, w, h)
    setc(ctx, '#5a4636')
    ctx.fill()
    ctx.rectangle(24, 18, w - 48, h - 36)
    fill_stroke(ctx, '#f3e6c8', 3, LINE)
    ctx.save()
    ctx.rectangle(42, 34, w - 84, h - 92)
    ctx.clip()
    _sky(ctx, w, h, '#d8c49a', '#efe0ba')
    ctx.rectangle(0, h * 0.68, w, h)
    setc(ctx, '#a89068')
    ctx.fill()
    ctx.rectangle(w * 0.46, h * 0.30, w * 0.5, h * 0.34)
    fill_stroke(ctx, '#7a6444', 4, LINE)
    ctx.rectangle(w * 0.40, h * 0.42, w * 0.1, h * 0.22)
    fill_stroke(ctx, '#8a7450', 4, LINE)
    for wx in (0.48, 0.62, 0.76, 0.90):
        shabd._wheel(ctx, w * wx, h * 0.68, 22, 0, '#5a4a34')
    for x, hh in ((0.20, 128), (0.32, 116)):
        y = h * 0.80
        ctx.rectangle(w * x - 24, y - hh * 0.62, 48, hh * 0.62)
        fill_stroke(ctx, '#efe3c6' if x < 0.3 else '#6a5638', 3, LINE)
        ellipse(ctx, w * x, y - hh * 0.80, 23, 25)
        fill_stroke(ctx, '#b89a6c', 3, LINE)
        ctx.rectangle(w * x - 24, y - hh * 1.02, 48, 13)
        fill_stroke(ctx, '#4a3c28', 3, LINE)
        ctx.arc(w * x, y - hh * 0.76, 10, 0.2, math.pi - 0.2)
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.restore()
    _t(ctx, 'Joseph and me', w / 2, h - 32, 30, '#5a3a22')


@pic
def trunk(ctx, w, h, t, k, words=(), label=''):
    """The old trunk; words float up out of it."""
    _sky(ctx, w, h, '#22305a', '#6a5a8a')
    op = smooth(k * 2) if words else 0
    x, y = w / 2, h * 0.96
    ctx.rectangle(x - 120, y - 96, 240, 96)
    fill_stroke(ctx, '#8a4f22', 4, LINE)
    for q in (-80, 80):
        ctx.rectangle(x + q - 8, y - 96, 16, 96)
        fill_stroke(ctx, '#c9a24a', 3, LINE)
    ctx.save()
    ctx.translate(x - 120, y - 96)
    ctx.rotate(-0.55 * op)
    ctx.rectangle(0, -40, 240, 40)
    fill_stroke(ctx, '#a8642e', 4, LINE)
    ctx.restore()
    if op:
        ctx.set_source(rad_grad(x, y - 100, 5, 210, [(0, (1, 0.93, 0.6, 0.7 * op)), (1, (1, 0.9, 0.5, 0))]))
        ctx.rectangle(0, 0, w, y - 96)
        ctx.fill()
    n = len(words)
    for i, wd in enumerate(words):
        a = smooth(k * (n + 1) - i - 0.4)
        if a <= 0.01:
            continue
        col, row = i % 2, i // 2
        tx = w * (0.27 + 0.46 * col)
        ty = lerp(y - 90, 58 + row * 62, a) + math.sin(t * 2 + i) * 4
        ctx.save()
        ctx.translate(tx, ty)
        ctx.scale(0.5 + 0.5 * a, 0.5 + 0.5 * a)
        shabd._rounded(ctx, -106, -30, 212, 52, 12)
        fill_stroke(ctx, ('#fbf6e6', '#cfe9f5', '#f8cfd8', '#dff0cf')[i % 4], 3, LINE)
        _t(ctx, wd, 0, 8, 34, '#22304a', maxw=190)
        ctx.restore()
    if label:
        ctx.rectangle(x - 150, h * 0.16, 300, 96)
        fill_stroke(ctx, '#f6e3b0', 4, LINE)
        for i, ln in enumerate(label.split('|')):
            _t(ctx, ln, x, h * 0.16 + 38 + i * 40, 32, '#22304a', maxw=280)


@pic
def fair(ctx, w, h, t, k, crowd=0):
    """The Shabdpur fair: bunting, a laddoo stall, and a crowd (or nobody)."""
    _sky(ctx, w, h, '#8fc7e8', '#fff0d0')
    ctx.rectangle(0, h * 0.80, w, h * 0.20)
    setc(ctx, '#c9c0ae')
    ctx.fill()
    for i in range(10):
        x = w * i / 9
        y = 26 + 18 * math.sin(i / 9 * math.pi)
        ctx.move_to(x - 16, y)
        ctx.line_to(x + 16, y)
        ctx.line_to(x, y + 32)
        ctx.close_path()
        fill_stroke(ctx, ('#d23a32', '#f2c14e', '#2f8fd0', '#3fa55a')[i % 4], 2, LINE)
    ctx.rectangle(w * 0.28, h * 0.60, w * 0.44, h * 0.26)
    fill_stroke(ctx, '#e0548a', 4, LINE)
    for i in range(5):
        for j in range(5 - i):
            ellipse(ctx, w * 0.5 + (j - (4 - i) / 2) * 30, h * 0.565 - i * 24, 16, 16)
            fill_stroke(ctx, '#f2a93b', 2.5, LINE)
    rnd = random.Random(3)
    for i in range(int(crowd)):
        x = w * (0.05 + 0.9 * i / max(1, crowd - 1))
        y = h * (0.99 + 0.02 * (i % 2)) - abs(math.sin(t * 5 + i)) * 8
        c = rnd.choice(('#d23a32', '#2f8fd0', '#3fa55a', '#8a5cc2', '#f0c64a'))
        ellipse(ctx, x, y, 24, 34)
        fill_stroke(ctx, c, 3, LINE)
        ellipse(ctx, x, y - 44, 17, 18)
        fill_stroke(ctx, rnd.choice(('#b97c4d', '#c58b5e', '#8c5a34')), 3, LINE)
        ellipse(ctx, x, y - 54, 17, 10)
        setc(ctx, '#22150f')
        ctx.fill()


@pic
def empty(ctx, w, h, t, k):
    """The track after the train has gone: two rails and a puff of smoke far away."""
    _sky(ctx, w, h)
    _hill(ctx, w, h, h * 0.50, 16, '#8fbf8a')
    ctx.rectangle(0, h * 0.62, w, h * 0.38)
    setc(ctx, '#b0a48e')
    ctx.fill()
    for i in range(9):
        f = (i / 9) ** 1.8
        y = h * 0.63 + f * h * 0.37
        ww = 14 + 230 * f
        ctx.rectangle(w / 2 - ww, y, ww * 2, 3 + 10 * f)
        setc(ctx, '#5a4636')
        ctx.fill()
    for sd in (-1, 1):
        ctx.move_to(w / 2 + sd * 6, h * 0.62)
        ctx.line_to(w / 2 + sd * 190, h)
        setc(ctx, '#7a7a84')
        ctx.set_line_width(7)
        ctx.stroke()
    for i in range(3):
        ellipse(ctx, w * 0.52 + i * 26 + math.sin(t + i) * 4, h * 0.50 - i * 26, 14 + 9 * i, 11 + 7 * i)
        setc(ctx, '#ffffff', 0.7 - 0.15 * i)
        ctx.fill()


@pic
def train(ctx, w, h, t, k):
    """The little blue train crossing the hills."""
    _sky(ctx, w, h)
    _hill(ctx, w, h, h * 0.52, 18, '#8fbf8a')
    ctx.rectangle(0, h * 0.84, w, h * 0.16)
    setc(ctx, '#7d7466')
    ctx.fill()
    ctx.save()
    ctx.translate(w * 0.10 - 10 * math.sin(t), h * 0.86)
    ctx.scale(0.42, 0.42)
    shabd.blue_train(ctx, 0, 0, 1.0, t, moving=1.0)
    ctx.restore()


@pic
def rulebook(ctx, w, h, t, k, words=()):
    """Signal lamps with a word on each: red, amber, green, blue."""
    _sky(ctx, w, h, '#eef3f7', '#d8e3ea')
    n = len(words)
    for i, (wd, sub) in enumerate(words):
        a = smooth(k * n * 1.2 - i)
        y = h * (i + 0.5) / n
        col = ('#d23a32', '#f2a93b', '#3fa55a', '#2f8fd0')[i % 4]
        ctx.set_source(rad_grad(62, y, 4, 60, [(0, mix(col, '#ffffff', 0.4)), (0.5, col), (1, (1, 1, 1, 0))]))
        ellipse(ctx, 62, y, 60 * a, 60 * a)
        ctx.fill()
        ellipse(ctx, 62, y, 24, 24)
        fill_stroke(ctx, col if a > 0.4 else '#8a919a', 3, LINE)
        if a > 0.05:
            scisets._text(ctx, wd, 116, y + 14, 42, '#22304a', font='Kalam', anchor='l', weight=BOLD, alpha=a)
            scisets._text(ctx, sub, w * 0.64, y + 12, 32, '#5a6a7a', font='Kalam', anchor='l', weight=BOLD, alpha=a)


@pic
def equation(ctx, w, h, t, k, parts=()):
    """clue + what I know = a good guess, one card per line."""
    _sky(ctx, w, h, '#eaf2e0', '#fff6e0')
    n = len(parts)
    for i, (sign, wd) in enumerate(parts):
        a = smooth(k * n * 1.2 - i)
        if a <= 0.02:
            continue
        y = h * (i + 0.5) / n
        shabd._rounded(ctx, w * 0.20, y - h / n * 0.38, w * 0.74 * a, h / n * 0.76, 14)
        fill_stroke(ctx, ('#cfe9f5', '#f8cfd8', '#ffe680', '#dff0cf')[i % 4], 3, LINE)
        if a > 0.6:
            _t(ctx, wd, w * 0.57, y + 13, 38, '#22304a', maxw=w * 0.68)
        _t(ctx, sign, w * 0.11, y + 20, 60, '#c8302a')
