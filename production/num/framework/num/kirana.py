"""The Ways of Numbers (2026-12-15): Ek Number Kirana Store, under the neem tree.

People (drawn by people.person): Noor (9), Babloo (7), Dadi (runs the shop).
Drawn here: Shunya the talking zero (a glowing golden ring), Gilli the palm squirrel, the things they hold,
and the sets: the shop with DADI'S RATES, Shunya's glow (the place-value houses and Number Words),
the lane outside with the neem tree and BABLOO'S RUNS slate.

Importing this module registers everything: people in people.PEOPLE, things in hands in people.HOLDS,
sets in scisets.SETS and props in sets.PROPS.
"""
import math, random
import cairo
from .art import setc, mix, ellipse, fill_stroke, rad_grad, lin_grad, poly, hexc
from .sets import smooth, lerp, sky, PROPS
from . import people, scisets
from .people import LINE

W, H = 1080, 1920
CHALK = (0.96, 0.95, 0.9)

# ---------------------------------------------------------------- the people
NOOR = dict(name='noor', height=680, head=118, shoulder=70, hip=60, leg=240, kid=True,
            skin='#a86d45', skin_shade='#85502f', skin_light='#c98d62', blush='#d8685a',
            hair='#1c120e', hair_light='#4a3226', style='braids', ribbon='#f2c230',
            top='#3aa26b', top_shade='#287d50', top_print='#e9f5d0', top_len=0.78, sleeve='half',
            bottom='#f1d9a6', bottom_shade='#d2b67f', shoe='#c9463d', shoe2='#f2c230',
            iris='#3e2412', lashes=True, eye_size=1.2, brow='#1c120e')
BABLOO = dict(name='babloo', height=560, head=116, shoulder=62, hip=54, leg=180, kid=True, belly=0.2,
              skin='#bb7d4d', skin_shade='#956036', skin_light='#dba274', blush='#e06a55',
              hair='#17100c', hair_light='#40302a', style='short',
              top='#1f63c4', top_shade='#164a96', top_print='#1f63c4', top_len=0.0, sleeve='half', jersey='10', jersey_col='#ffd23a',
              bottom='#f2efe6', bottom_shade='#cfc9bb', shoe='#f4f4f4', shoe2='#1f63c4',
              iris='#3a2210', lashes=False, eye_size=1.3, brow='#17100c')
DADI_N = dict(name='dadi_n', height=770, head=104, shoulder=84, hip=94, leg=0, saree=True,
              skin='#b07b52', skin_shade='#8c5d3a', skin_light='#cf9c74', blush='#c46c58',
              hair='#d8d4ce', hair_light='#f6f3ee', style='bun', glasses=True, bindi=True,
              top='#d99a1e', top_shade='#b37a10', top_print='#d99a1e', sleeve='elbow',
              saree_col='#2f7a52', saree_shade='#22603f', border='#d99a1e', border2='#c0392b',
              iris='#3a2414', lashes=True, eye_size=0.95, brow='#a29a90', wrinkles=True, hunch=0.05)
people.PEOPLE.update(noor=NOOR, babloo=BABLOO, dadi_n=DADI_N)
people.ARMS.update({
    'wipe': ((0.12, 0.08), (2.3, -0.6)),
    'write': ((0.12, 0.08), (2.45, -0.35)),
    'offer': ((0.12, 0.08), (1.25, -0.35)),
    'hold_up': ((0.12, 0.08), (2.05, -0.15)),
    'both_up': ((1.8, -0.5), (1.8, -0.5)),
    'clap': ((0.55, -1.45), (0.55, -1.45)),
    'bat': ((0.6, -1.2), (0.75, -1.1)),
})


def _text(ctx, txt, x, y, size, col, a=1.0, font='Kalam', anchor='c', bold=False, outline=None, ow=0):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    e = ctx.text_extents(txt)
    tx = x - e.x_bearing - (e.width / 2 if anchor == 'c' else e.width if anchor == 'r' else 0)
    ty = y - e.y_bearing - e.height / 2
    ctx.move_to(tx, ty)
    ctx.text_path(txt)
    if outline:
        setc(ctx, outline, a)
        ctx.set_line_width(ow)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke_preserve()
    setc(ctx, col, a)
    ctx.fill()
    return e.x_advance


def _rr(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


# ---------------------------------------------------------------- little things
def peanut(ctx, x, y, s=1.0, ang=0.0, lw=None, half=0.0):
    """A peanut in its shell. half (0..1) splits it open."""
    lw = lw or 2.6 * s
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    for k in (-1, 1):
        ctx.save()
        ctx.translate(k * (14 + half * 10) * s, 0)
        ellipse(ctx, 0, 0, 17 * s, 14 * s)
        ctx.set_source(rad_grad(-5 * s, -5 * s, 1, 20 * s, [(0, '#f1d39a'), (1, '#c59a5a')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
        setc(ctx, (0.55, 0.38, 0.18, 0.5))
        ctx.set_line_width(lw * 0.5)
        for j in (-1, 0, 1):
            ctx.move_to(-10 * s, j * 6 * s)
            ctx.line_to(10 * s, j * 6 * s)
        ctx.stroke()
        ctx.restore()
    ctx.restore()


def toffee(ctx, x, y, s=1.0, col='#e2463c', ang=0.0, lw=None):
    lw = lw or 2.6 * s
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    for k in (-1, 1):   # twisted ends
        poly(ctx, [(k * 16 * s, 0), (k * 34 * s, -13 * s), (k * 30 * s, 0), (k * 34 * s, 13 * s)])
        fill_stroke(ctx, mix(col, '#ffffff', 0.25), lw * 0.8, LINE)
    ellipse(ctx, 0, 0, 20 * s, 14 * s)
    ctx.set_source(rad_grad(-6 * s, -5 * s, 1, 22 * s, [(0, mix(col, '#ffffff', 0.55)), (1, col)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    setc(ctx, (1, 1, 1, 0.7))
    ctx.set_line_width(2.5 * s)
    ctx.arc(-4 * s, -2 * s, 9 * s, 3.6, 4.6)
    ctx.stroke()
    ctx.restore()


TOFFEE_COLS = ['#e2463c', '#f2b51c', '#3a9ad9', '#4fb35a', '#c95bc2']


def toffee_packet(ctx, x, y, s=1.0, lw=None, label='10'):
    """A little paper packet of ten toffees (or peanuts), tied with a string."""
    lw = lw or 3 * s
    ctx.save()
    ctx.translate(x, y)
    poly(ctx, [(-44 * s, -40 * s), (44 * s, -40 * s), (50 * s, 44 * s), (-50 * s, 44 * s)])
    ctx.set_source(lin_grad(-50 * s, 0, 50 * s, 0, [(0, '#f6e3b8'), (0.5, '#fff2d2'), (1, '#dcc391')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    poly(ctx, [(-44 * s, -40 * s), (-30 * s, -62 * s), (30 * s, -62 * s), (44 * s, -40 * s)])   # twisted top
    fill_stroke(ctx, '#ecd5a2', lw, LINE)
    setc(ctx, '#c0392b')
    ctx.set_line_width(4 * s)
    ctx.move_to(-38 * s, -46 * s); ctx.line_to(38 * s, -46 * s)
    ctx.stroke()
    _text(ctx, label, 0, 4 * s, 40 * s, '#b0392b', font='Yatra One')
    ctx.restore()


def toffee_box(ctx, x, y, s=1.0, lw=None, label='100'):
    """A big cardboard box of ten packets: a hundred toffees."""
    lw = lw or 3.4 * s
    ctx.save()
    ctx.translate(x, y)
    poly(ctx, [(-90 * s, -60 * s), (-60 * s, -86 * s), (110 * s, -86 * s), (80 * s, -60 * s)])
    fill_stroke(ctx, '#f0a44c', lw, LINE)
    poly(ctx, [(80 * s, -60 * s), (110 * s, -86 * s), (110 * s, 40 * s), (80 * s, 66 * s)])
    fill_stroke(ctx, '#c77a2a', lw, LINE)
    ctx.rectangle(-90 * s, -60 * s, 170 * s, 126 * s)
    ctx.set_source(lin_grad(-90 * s, 0, 80 * s, 0, [(0, '#f8c070'), (1, '#e8963c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    for i, c in enumerate(TOFFEE_COLS[:3]):
        toffee(ctx, -50 * s + i * 50 * s, -18 * s, s * 0.6, c, lw=lw * 0.6)
    _text(ctx, label, -5 * s, 34 * s, 44 * s, '#7a2c10', font='Yatra One')
    ctx.restore()


def khata(ctx, x, y, s=1.0, open_k=0.0, glow=0.0, t=0.0):
    """Dadi's red account book on the counter. open_k 0 closed .. 1 open; glow lights it from inside."""
    lw = 3.2 * s
    ctx.save()
    ctx.translate(x, y)
    if glow > 0.01:
        ctx.set_source(rad_grad(0, -30 * s, 5, 300 * s, [(0, (1, 0.86, 0.4, 0.55 * glow)), (1, (1, 0.8, 0.3, 0))]))
        ctx.arc(0, -30 * s, 300 * s, 0, 6.29)
        ctx.fill()
    if open_k < 0.5:   # closed: the red cover with a white label
        lift = open_k * 2
        poly(ctx, [(-120 * s, 0), (120 * s, 0), (110 * s, -26 * s), (-110 * s, -26 * s)])
        fill_stroke(ctx, '#f3ead6', lw, LINE)
        poly(ctx, [(-125 * s, -26 * s - lift * 30 * s), (125 * s, -26 * s - lift * 30 * s), (112 * s, -54 * s - lift * 50 * s),
                   (-112 * s, -54 * s - lift * 50 * s)])
        ctx.set_source(lin_grad(0, -60 * s, 0, -20 * s, [(0, '#d63b30'), (1, '#9e2219')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
        ellipse(ctx, 0, -40 * s - lift * 40 * s, 40 * s, 9 * s)
        fill_stroke(ctx, '#f6efe0', lw * 0.7, LINE)
    else:   # open: two pages of columns of numbers
        k = (open_k - 0.5) * 2
        for side in (-1, 1):
            poly(ctx, [(0, 0), (side * 150 * s, 8 * s), (side * 140 * s, -34 * s * (0.5 + 0.5 * k)), (0, -40 * s)])
            fill_stroke(ctx, '#c22f25', lw, LINE)
            poly(ctx, [(0, -6 * s), (side * 138 * s, 0), (side * 130 * s, -40 * s * (0.5 + 0.5 * k)), (0, -46 * s)])
            ctx.set_source(lin_grad(0, 0, side * 140 * s, 0, [(0, '#e7dcc0'), (0.2, '#fff8e6'), (1, '#f3e8cc')]))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(lw * 0.8)
            ctx.stroke()
            setc(ctx, (0.25, 0.3, 0.55, 0.5))
            ctx.set_line_width(2 * s)
            for j in range(4):
                yy = -34 * s + j * 8 * s
                ctx.move_to(side * 20 * s, yy)
                ctx.line_to(side * 118 * s, yy + 4 * s)
            ctx.stroke()
    ctx.restore()


def gilli_tin(ctx, x, y, s=1.0, lw=None):
    """Gilli's home: an old blue biscuit tin with the lid off. (x, y) = bottom middle."""
    lw = lw or 3.4 * s
    w, h = 76 * s, 108 * s
    ctx.rectangle(x - w, y - h, 2 * w, h)
    ctx.set_source(lin_grad(x - w, 0, x + w, 0, [(0, '#2a5fa8'), (0.35, '#5c97de'), (1, '#1f4a86')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    ellipse(ctx, x, y - h, w, 14 * s)
    fill_stroke(ctx, '#173a6a', lw, LINE)
    ellipse(ctx, x, y, w, 12 * s)
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    _rr(ctx, x - w * 0.72, y - h * 0.72, w * 1.44, h * 0.46, 8 * s)
    fill_stroke(ctx, '#f4e3b0', lw * 0.7, LINE)
    _text(ctx, 'GILLI', x, y - h * 0.49, 30 * s, '#b0392b', font='Yatra One')
    for k in (-1, 1):   # gold rim stripes
        setc(ctx, '#e9c046')
        ctx.rectangle(x - w, y - h * (0.88 if k < 0 else 0.14), 2 * w, 7 * s)
        ctx.fill()


# ---------------------------------------------------------------- Shunya, the talking zero
GOLD = ('#fff3b0', '#ffd34a', '#f0a91c', '#b8720c')
_HANDS = {   # (left (dx, dy), right (dx, dy)) in ring units, from the middle of the ring
    'down': ((-1.25, 0.55), (1.25, 0.55)),
    'up': ((-1.35, -0.85), (1.35, -0.85)),
    'hips': ((-1.12, 0.1), (1.12, 0.1)),
    'point_r': ((-1.25, 0.55), (1.65, -0.2)),
    'point_l': ((-1.65, -0.2), (1.25, 0.55)),
    'point_up': ((-1.25, 0.55), (1.3, -1.25)),
    'wave': ((-1.25, 0.55), (1.45, -0.9)),
    'shrug': ((-1.5, -0.25), (1.5, -0.25)),
    'present': ((-1.6, 0.1), (1.6, 0.1)),
    'chin': ((-1.25, 0.55), (0.55, 0.95)),
    'cover': ((-0.4, -0.15), (0.4, -0.15)),
}


def _star(ctx, x, y, r, a):
    """A four-point twinkle."""
    ctx.move_to(x, y - r)
    for k in range(4):
        ang = (k + 1) * math.pi / 2
        ex, ey = x + math.sin(ang) * r, y - math.cos(ang) * r
        ctx.curve_to(x, y, x, y, ex, ey)
    ctx.close_path()
    setc(ctx, (1, 0.97, 0.8, a))
    ctx.fill()


def zero(ctx, x, y, s, t=0.0, mouth=0.0, eye_open=1.0, look=(0, 0), smile=0.5, brows=0.0, arms='down', glow=1.0,
         wave=0.0, alpha=1.0, squash=0.0, tilt=0.0, sparkle=1.0, bob=1.0, frown=0.0, hands=True, face=1):
    """Shunya: a glowing golden ring, taller than wide, with his face in the middle. (x, y) = middle of the ring.
    brows: + worried / - cross. frown (0..1) pulls the mouth down into a big frown."""
    if alpha <= 0.01:
        return
    rx, ry = 74 * s * (1 + squash * 0.25), 100 * s * (1 - squash * 0.25)
    band = 28 * s
    lw = 3.8 * s
    y += math.sin(t * 2.1) * 8 * s * bob
    ctx.push_group()
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(tilt + 0.04 * math.sin(t * 1.3) * bob)
    if glow > 0.01:   # halo
        ctx.set_source(rad_grad(0, 0, rx * 0.4, rx * 2.6, [(0, (1, 0.85, 0.35, 0.5 * glow)), (1, (1, 0.8, 0.3, 0))]))
        ctx.arc(0, 0, rx * 2.6, 0, 6.29)
        ctx.fill()
    # the hole: a soft warm glow where his face is
    ellipse(ctx, 0, 0, rx - band, ry - band)
    ctx.set_source(rad_grad(0, -10 * s, 4, ry, [(0, (1, 0.98, 0.86, 0.95)), (1, (1, 0.9, 0.6, 0.8))]))
    ctx.fill()
    # the ring
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    ellipse(ctx, 0, 0, rx, ry)
    ellipse(ctx, 0, 0, rx - band, ry - band)
    ctx.set_source(lin_grad(-rx, -ry, rx, ry, [(0, GOLD[0]), (0.35, GOLD[1]), (0.75, GOLD[2]), (1, GOLD[3])]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    setc(ctx, (1, 1, 1, 0.75))   # shine
    ctx.set_line_width(7 * s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.save()
    ctx.scale(1, ry / rx)
    ctx.arc(0, 0, rx - band * 0.45, 3.55, 4.35)
    ctx.restore()
    ctx.stroke()
    # face
    lx, ly = look
    for side in (-1, 1):
        ex, ey = side * 19 * s, -16 * s
        eo = max(0.06, eye_open)
        ellipse(ctx, ex, ey, 14 * s, 17 * s * eo)
        fill_stroke(ctx, '#ffffff', lw * 0.7, LINE)
        if eo > 0.2:
            ellipse(ctx, ex + lx * 5 * s, ey + ly * 5 * s, 8 * s, 9.5 * s * min(1, eo))
            setc(ctx, '#3a2208')
            ctx.fill()
            ellipse(ctx, ex + lx * 5 * s - 3 * s, ey + ly * 5 * s - 3.5 * s, 2.8 * s, 2.8 * s)
            setc(ctx, '#ffffff')
            ctx.fill()
        # brow
        bx, by = ex, ey - 24 * s - max(0, brows) * 4 * s
        tilt_b = side * (-brows) * 0.35
        ctx.save()
        ctx.translate(bx, by)
        ctx.rotate(tilt_b)
        ctx.move_to(-11 * s, 0)
        ctx.curve_to(-4 * s, -4 * s, 4 * s, -4 * s, 11 * s, 0)
        ctx.restore()
        setc(ctx, '#8a4b06')
        ctx.set_line_width(5 * s)
        ctx.stroke()
    my = 30 * s
    sm = smile * (1 - frown) - frown * 0.9
    if mouth > 0.08:
        ellipse(ctx, 0, my + 2 * s, (10 + 4 * max(sm, 0)) * s, (4 + 13 * mouth) * s)
        fill_stroke(ctx, '#7a2a12', lw * 0.6, LINE)
        ellipse(ctx, 0, my + (5 + 6 * mouth) * s, 6 * s, 3 * s * mouth)
        setc(ctx, '#e36a5a')
        ctx.fill()
    else:
        ctx.move_to(-14 * s, my - sm * 3 * s)
        ctx.curve_to(-6 * s, my + sm * 9 * s, 6 * s, my + sm * 9 * s, 14 * s, my - sm * 3 * s)
        setc(ctx, '#7a2a12')
        ctx.set_line_width(4 * s)
        ctx.stroke()
    # cheeks
    for side in (-1, 1):
        ellipse(ctx, side * 30 * s, 12 * s, 7 * s, 4.5 * s)
        setc(ctx, (1, 0.5, 0.4, 0.35))
        ctx.fill()
    # floating hands
    if hands:
        hp = _HANDS.get(arms, _HANDS['down']) if isinstance(arms, str) else arms
        for k, (dx, dy) in enumerate(hp):
            hx, hy = dx * rx * face if False else dx * rx, dy * ry
            if k == 1 and wave:
                hx += math.sin(t * 9) * 10 * s * wave
                hy += math.cos(t * 9) * 6 * s * wave
            hy += math.sin(t * 2.6 + k) * 4 * s
            ellipse(ctx, hx, hy, 15 * s, 15 * s)
            ctx.set_source(rad_grad(hx - 4 * s, hy - 5 * s, 1, 17 * s, [(0, GOLD[0]), (1, GOLD[2])]))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(lw * 0.8)
            ctx.stroke()
    ctx.restore()
    if sparkle > 0.01:
        for k in range(4):
            a = t * 0.7 + k * 1.57
            r = 1.5 + 0.12 * math.sin(t * 1.7 + k)
            sx, sy = x + math.cos(a) * rx * r, y + math.sin(a) * ry * r * 0.9
            tw = 0.5 + 0.5 * math.sin(t * 4 + k * 2.1)
            _star(ctx, sx, sy, (7 + 7 * tw) * s, 0.85 * tw * sparkle * glow)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(alpha)


# ---------------------------------------------------------------- Gilli, the palm squirrel
SQ = dict(body='#8b7a63', dark='#5d4d3c', light='#b3a18a', belly='#ecdcb9', stripe='#f2e7cb', nose='#e38a8a')


def _fluff(ctx, pts, w0, w1, s, t):
    """A bushy tail along pts: overlapping puffs, dark under-layer then body colour."""
    n = len(pts)
    for layer, col, grow in ((0, SQ['dark'], 1.12), (1, SQ['body'], 1.0), (2, SQ['light'], 0.55)):
        for i, (px, py) in enumerate(pts):
            k = i / max(n - 1, 1)
            r = (w0 + (w1 - w0) * math.sin(k * math.pi * 0.9 + 0.2)) * grow
            if layer == 0:
                ellipse(ctx, px, py, r + 3.2 * s, r + 3.2 * s)
                setc(ctx, LINE)
                ctx.fill()
            ellipse(ctx, px, py, r, r)
            setc(ctx, col)
            ctx.fill()


def _bez(p0, p1, p2, p3, n=18):
    out = []
    for i in range(n):
        u = i / (n - 1)
        a = (1 - u) ** 3
        b = 3 * (1 - u) ** 2 * u
        c = 3 * (1 - u) * u * u
        d = u ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def squirrel(ctx, x, y, s, t=0.0, mouth=0.0, eye_open=1.0, look=(0, 0), smile=0.5, brows=0.0, pose='sit',
             nut=0.0, tail=0.0, jump=0.0, shake=0.0, face=1, paws='chest', cheeks=0.0, scared=0.0):
    """Gilli, an Indian palm squirrel, sitting up. (x, y) = the ground under her (pose 'tin': the bottom of her tin).
    nut (0..1): holding a peanut (1) / showing an empty paw. paws: chest | up | count | out."""
    lw = 3.2 * s
    ctx.save()
    ctx.translate(x + (math.sin(t * 40) * 4 * s * shake), y - jump * 120 * s)
    ctx.scale(face, 1)
    sw = math.sin(t * 2.4) * 0.08 + tail * math.sin(t * 8) * 0.2
    if pose == 'tin':
        ctx.translate(0, -70 * s)
    # tail: from the back of the bottom, up and curling over at the top
    pts = _bez((26 * s, -24 * s), (120 * s, -40 * s), (110 * s + sw * 120 * s, -230 * s), (40 * s + sw * 160 * s, -250 * s), 22)
    _fluff(ctx, pts, 22 * s, 46 * s, s, t)
    setc(ctx, SQ['stripe'], 0.5)   # pale tip
    ex, ey = pts[-1]
    ellipse(ctx, ex, ey, 20 * s, 20 * s)
    ctx.fill()
    # feet
    if pose != 'tin':
        for k in (-1, 1):
            ellipse(ctx, k * 24 * s, -6 * s, 24 * s, 10 * s)
            fill_stroke(ctx, SQ['dark'], lw, LINE)
    # body: a pear sitting up
    ctx.move_to(0, -170 * s)
    ctx.curve_to(46 * s, -170 * s, 64 * s, -60 * s, 52 * s, -20 * s)
    ctx.curve_to(40 * s, 4 * s, -40 * s, 4 * s, -52 * s, -20 * s)
    ctx.curve_to(-64 * s, -60 * s, -46 * s, -170 * s, 0, -170 * s)
    ctx.close_path()
    ctx.set_source(lin_grad(-60 * s, 0, 60 * s, 0, [(0, SQ['light']), (0.5, SQ['body']), (1, SQ['dark'])]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # the three pale stripes down her side
    ctx.save()
    ctx.move_to(0, -170 * s)
    ctx.curve_to(46 * s, -170 * s, 64 * s, -60 * s, 52 * s, -20 * s)
    ctx.curve_to(40 * s, 4 * s, -40 * s, 4 * s, -52 * s, -20 * s)
    ctx.curve_to(-64 * s, -60 * s, -46 * s, -170 * s, 0, -170 * s)
    ctx.clip()
    for k in range(3):
        xo = 26 * s + k * 10 * s
        ctx.move_to(xo - 6 * s, -150 * s)
        ctx.curve_to(xo + 14 * s, -110 * s, xo + 16 * s, -60 * s, xo + 4 * s, -14 * s)
        setc(ctx, SQ['stripe'] if k != 1 else SQ['dark'], 0.95)
        ctx.set_line_width(6 * s if k != 1 else 4 * s)
        ctx.stroke()
    # belly
    ellipse(ctx, -8 * s, -70 * s, 30 * s, 58 * s)
    setc(ctx, SQ['belly'])
    ctx.fill()
    ctx.restore()
    # paws
    pos = {'chest': ((-20, -112), (6, -112)), 'up': ((-50, -190), (40, -190)), 'count': ((-20, -112), (30, -150)),
           'out': ((-40, -100), (52, -110))}.get(paws, ((-20, -112), (6, -112)))
    if nut > 0.5 and paws == 'chest':
        peanut(ctx, -8 * s, -122 * s, s * 0.85, ang=0.2, lw=lw * 0.7)
    for (px, py) in pos:
        ellipse(ctx, px * s, py * s, 11 * s, 9 * s)
        fill_stroke(ctx, SQ['body'], lw * 0.8, LINE)
    if nut > 0.5 and paws != 'chest':
        px, py = pos[1]
        peanut(ctx, px * s, (py - 16) * s, s * 0.85, ang=0.4, lw=lw * 0.7)
    # head
    hx, hy = -4 * s, -196 * s
    for k in (-1, 1):   # ears
        ellipse(ctx, hx + k * 30 * s, hy - 40 * s, 12 * s, 16 * s)
        fill_stroke(ctx, SQ['body'], lw, LINE)
        ellipse(ctx, hx + k * 30 * s, hy - 38 * s, 6 * s, 9 * s)
        setc(ctx, SQ['nose'], 0.7)
        ctx.fill()
    ellipse(ctx, hx, hy, 50 * s, 44 * s)
    ctx.set_source(rad_grad(hx - 14 * s, hy - 16 * s, 2, 56 * s, [(0, SQ['light']), (0.6, SQ['body']), (1, SQ['dark'])]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    ellipse(ctx, hx - 4 * s, hy + 16 * s, 30 * s + cheeks * 8 * s, 22 * s + cheeks * 4 * s)   # muzzle
    setc(ctx, SQ['belly'])
    ctx.fill()
    # eyes: big and dark with a pale ring
    lx, ly = look
    for k in (-1, 1):
        ex, ey = hx + k * 20 * s - 2 * s, hy - 6 * s
        eo = max(0.08, eye_open) * (1 + scared * 0.2)
        ellipse(ctx, ex, ey, 14 * s, 15 * s * eo)
        setc(ctx, SQ['stripe'])
        ctx.fill()
        ellipse(ctx, ex + lx * 2 * s, ey + ly * 2 * s, 10.5 * s, 12 * s * eo)
        setc(ctx, '#1c120b')
        ctx.fill()
        if eo > 0.3:
            ellipse(ctx, ex + lx * 2 * s - 3.5 * s, ey + ly * 2 * s - 4 * s, 3.4 * s, 3.4 * s)
            setc(ctx, '#ffffff')
            ctx.fill()
            ellipse(ctx, ex + lx * 2 * s + 3 * s, ey + ly * 2 * s + 3 * s, 1.6 * s, 1.6 * s)
            ctx.fill()
        bx, by = ex, ey - 20 * s - max(0, brows) * 3 * s
        ctx.save()
        ctx.translate(bx, by)
        ctx.rotate(k * (-brows) * 0.4)
        ctx.move_to(-8 * s, 0)
        ctx.line_to(8 * s, 0)
        ctx.restore()
        setc(ctx, SQ['dark'])
        ctx.set_line_width(3.5 * s)
        ctx.stroke()
    # nose, mouth, teeth, whiskers
    nx, ny = hx - 4 * s, hy + 10 * s
    ellipse(ctx, nx, ny, 6 * s, 4.5 * s)
    setc(ctx, SQ['nose'])
    ctx.fill()
    if mouth > 0.08:
        ellipse(ctx, nx, ny + 15 * s, 9 * s, (3 + 9 * mouth) * s)
        fill_stroke(ctx, '#5a1a12', lw * 0.6, LINE)
    ctx.rectangle(nx - 5 * s, ny + 7 * s, 10 * s, 9 * s)   # two buck teeth
    fill_stroke(ctx, '#fffdf4', lw * 0.5, LINE)
    ctx.move_to(nx, ny + 7 * s)
    ctx.line_to(nx, ny + 16 * s)
    ctx.set_line_width(lw * 0.4)
    ctx.stroke()
    sm = smile
    ctx.move_to(nx - 14 * s, ny + 6 * s - sm * 2 * s)
    ctx.curve_to(nx - 8 * s, ny + 8 * s + sm * 4 * s, nx - 2 * s, ny + 7 * s, nx, ny + 5 * s)
    ctx.curve_to(nx + 2 * s, ny + 7 * s, nx + 8 * s, ny + 8 * s + sm * 4 * s, nx + 14 * s, ny + 6 * s - sm * 2 * s)
    setc(ctx, LINE)
    ctx.set_line_width(lw * 0.7)
    ctx.stroke()
    setc(ctx, (0.2, 0.14, 0.1, 0.55))
    ctx.set_line_width(1.6 * s)
    for k in (-1, 1):
        for j in (-1, 1):
            ctx.move_to(nx + k * 12 * s, ny + 4 * s)
            ctx.line_to(nx + k * 48 * s, ny + j * 8 * s)
    ctx.stroke()
    ctx.restore()
    if pose == 'tin':
        gilli_tin(ctx, x, y, s)


# ---------------------------------------------------------------- things in hands
def _hold_duster(ctx, hands, s, lw, t):
    x, y = hands[1][0], hands[1][1] - 18 * s
    ctx.rectangle(x - 40 * s, y - 16 * s, 80 * s, 26 * s)
    fill_stroke(ctx, '#a8703e', lw * 0.8, LINE)
    ctx.rectangle(x - 40 * s, y + 10 * s, 80 * s, 14 * s)
    fill_stroke(ctx, '#d9d4c8', lw * 0.8, LINE)


def _hold_chalk(ctx, hands, s, lw, t):
    x, y = hands[1][0], hands[1][1] - 16 * s
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.6)
    ctx.rectangle(-6 * s, -28 * s, 12 * s, 34 * s)
    fill_stroke(ctx, '#f7f5ee', lw * 0.6, LINE)
    ctx.restore()


def _hold_ball(ctx, hands, s, lw, t):
    x, y = hands[1][0] + 4 * s, hands[1][1] - 22 * s
    ellipse(ctx, x, y, 24 * s, 24 * s)
    ctx.set_source(rad_grad(x - 7 * s, y - 8 * s, 2, 26 * s, [(0, '#f4ff8a'), (1, '#b8d02a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw * 0.8)
    ctx.stroke()
    setc(ctx, '#fbfbf2')
    ctx.set_line_width(3 * s)
    ctx.arc(x - 26 * s, y, 22 * s, -0.9, 0.9)
    ctx.stroke()
    ctx.arc(x + 26 * s, y, 22 * s, math.pi - 0.9, math.pi + 0.9)
    ctx.stroke()


def _hold_packet(ctx, hands, s, lw, t):
    toffee_packet(ctx, hands[1][0], hands[1][1] - 40 * s, s * 0.8, lw * 0.8)


def _hold_box(ctx, hands, s, lw, t):
    toffee_box(ctx, hands[1][0] + 10 * s, hands[1][1] - 60 * s, s * 0.8, lw * 0.8)


def _hold_packet_box(ctx, hands, s, lw, t):
    toffee_packet(ctx, hands[0][0], hands[0][1] - 40 * s, s * 0.8, lw * 0.8)
    toffee_box(ctx, hands[1][0] + 10 * s, hands[1][1] - 60 * s, s * 0.8, lw * 0.8)


def _hold_peanuts(ctx, hands, s, lw, t):
    toffee_packet(ctx, hands[1][0], hands[1][1] - 40 * s, s * 0.8, lw * 0.8, label='10')


def _hold_coin(ctx, hands, s, lw, t):
    x, y = hands[1][0], hands[1][1] - 18 * s
    ellipse(ctx, x, y, 16 * s, 16 * s)
    fill_stroke(ctx, '#e8c24a', lw * 0.6, LINE)
    _text(ctx, '5', x, y, 18 * s, '#8a5a10', font='Inter', bold=True)


people.HOLDS.update(duster=_hold_duster, chalk=_hold_chalk, ball=_hold_ball, packet=_hold_packet, box=_hold_box,
                    packet_box=_hold_packet_box, peanuts=_hold_peanuts, coin=_hold_coin)


# ---------------------------------------------------------------- the shop
RATES = [('Sugar', '5', '0'), ('Rice', '6', '0'), ('Toffee', '1', ''), ('Cricket bat', '5', '00')]
RATES_SHOWN = [('Sugar', '₹50'), ('Rice', '₹60'), ('Toffee', '₹1'), ('Cricket bat', '₹500')]
BOARD = (60, 430, 620, 1060)   # x0, y0, x1, y1


def rate_board(ctx, t, zeros=1.0, sawaal=0.0, chalk_back=None, x0=60, y0=430, x1=620, y1=1060, title=True):
    """DADI'S RATES: a blackboard in a wooden frame. zeros (0..1): how much of each price's zeros is left
    (the duster goes line by line, top to bottom). sawaal (0..1): Noor's question chalked in the corner."""
    ctx.rectangle(x0 - 26, y0 - 26, x1 - x0 + 52, y1 - y0 + 52)
    ctx.set_source(lin_grad(0, y0 - 26, 0, y1 + 26, [(0, '#a8703e'), (1, '#7a4a24')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    ctx.set_source(rad_grad((x0 + x1) / 2, (y0 + y1) / 2, 40, 520, [(0, '#33503f'), (1, '#1f3329')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    r = random.Random(3)   # old chalk smudges
    for _ in range(10):
        ellipse(ctx, r.uniform(x0 + 40, x1 - 40), r.uniform(y0 + 40, y1 - 40), r.uniform(30, 90), r.uniform(10, 26))
        setc(ctx, (1, 1, 1, 0.035))
        ctx.fill()
    cx = (x0 + x1) / 2
    if title:
        _text(ctx, "DADI'S RATES", cx, y0 + 62, 60, (0.97, 0.86, 0.45), font='Yatra One')
        setc(ctx, (0.97, 0.86, 0.45, 0.6))
        ctx.set_line_width(4)
        ctx.move_to(cx - 190, y0 + 108); ctx.line_to(cx + 190, y0 + 108)
        ctx.stroke()
    n = len(RATES)
    for i, (item, head, zs) in enumerate(RATES):
        y = y0 + 170 + i * 82
        _text(ctx, item, x0 + 40, y, 48, CHALK, 0.95, anchor='l')
        # price, right aligned: ₹ + head digits, then the zeros that the duster can take away
        k = min(1, max(0, zeros * n - (n - 1 - i))) if zeros < 1 else 1.0   # bottom line goes first back, top first off
        k = min(1, max(0, (zeros - i / n) * n)) if False else k
        ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(54)
        wz = ctx.text_extents(zs).x_advance if zs else 0
        wh = ctx.text_extents('₹' + head).x_advance
        xr = x1 - 40
        xs = xr - wz
        _text(ctx, '₹' + head, xs - wh, y, 54, (1, 0.93, 0.62), 1.0, anchor='l', bold=True)
        if zs:
            if k > 0.01:
                _text(ctx, zs, xs, y, 54, (1, 0.93, 0.62), k, anchor='l', bold=True)
            if 0.02 < k < 0.98:   # a smear where the zeros were
                ellipse(ctx, xs + wz / 2, y, wz * 0.7, 26)
                setc(ctx, (1, 1, 1, 0.12 * (1 - k)))
                ctx.fill()
    if sawaal > 0.01:   # AAJ KA SAWAAL corner box
        by0 = y0 + 500
        ctx.rectangle(x0 + 26, by0, x1 - x0 - 52, y1 - by0 - 20)
        setc(ctx, (0.97, 0.86, 0.45, 0.8 * min(1, sawaal * 4)))
        ctx.set_line_width(4)
        ctx.set_dash([14, 10])
        ctx.stroke()
        ctx.set_dash([])
        lines = ['AAJ KA SAWAAL', 'Zero means nothing...', 'so why did it change', 'everything?']
        tot = sum(len(l) for l in lines)
        shown = sawaal * tot
        y = by0 + 34
        for j, ln in enumerate(lines):
            m = int(max(0, min(len(ln), shown)))
            shown -= len(ln)
            if m:
                if j == 0:
                    _text(ctx, ln[:m], cx, y, 38, (0.97, 0.86, 0.45), font='Yatra One')
                else:
                    _text(ctx, ln[:m], x0 + 50, y, 36, CHALK, anchor='l')
            y += 0 if j == 0 else 0
            y += 40 if j == 0 else 38


def _jar(ctx, x, y, w, h, fill, lid='#c0392b', n=12, seed=0):
    r = random.Random(seed)
    ctx.save()
    _rr(ctx, x - w / 2, y - h, w, h, 18)
    ctx.clip_preserve()
    setc(ctx, (0.85, 0.93, 0.95, 0.35))
    ctx.fill()
    for _ in range(n):
        toffee(ctx, x + r.uniform(-w * 0.35, w * 0.35), y - r.uniform(12, h * 0.7), 0.55, r.choice(fill), r.uniform(-1, 1), lw=1.6)
    ctx.restore()
    _rr(ctx, x - w / 2, y - h, w, h, 18)
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    setc(ctx, (1, 1, 1, 0.5))
    ctx.set_line_width(5)
    ctx.move_to(x - w / 2 + 12, y - h + 24); ctx.line_to(x - w / 2 + 12, y - 20)
    ctx.stroke()
    ctx.rectangle(x - w / 2 - 4, y - h - 22, w + 8, 26)
    fill_stroke(ctx, lid, 3.5, LINE)


def _sack(ctx, x, y, w, h, label='', col='#e2d3ad'):
    ctx.move_to(x - w / 2, y)
    ctx.curve_to(x - w / 2 - 14, y - h * 0.6, x - w / 2 + 10, y - h, x - w * 0.2, y - h)
    ctx.curve_to(x - w * 0.1, y - h - 30, x + w * 0.1, y - h - 30, x + w * 0.2, y - h)
    ctx.curve_to(x + w / 2 - 10, y - h, x + w / 2 + 14, y - h * 0.6, x + w / 2, y)
    ctx.close_path()
    ctx.set_source(lin_grad(x - w / 2, 0, x + w / 2, 0, [(0, mix(col, '#ffffff', 0.2)), (1, mix(col, '#000000', 0.2))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ellipse(ctx, x, y - h + 6, w * 0.32, 18)   # grains showing
    setc(ctx, '#fbf7ec')
    ctx.fill()
    if label:
        _text(ctx, label, x, y - h * 0.45, 34, '#7a3a1a', 0.85, font='Yatra One')


def _bat(ctx, x, y, s=1.0, ang=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.rectangle(-9 * s, -10 * s, 18 * s, 120 * s)   # handle
    fill_stroke(ctx, '#3b3b3b', 3, LINE)
    _rr(ctx, -34 * s, 104 * s, 68 * s, 300 * s, 20 * s)
    ctx.set_source(lin_grad(-34 * s, 0, 34 * s, 0, [(0, '#f3dcaa'), (0.6, '#e2c084'), (1, '#c79e5e')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    _text(ctx, 'SIXER', 0, 250 * s, 26 * s, '#c0392b', 0.9, font='Yatra One')
    ctx.restore()


def shop(ctx, t, zeros=1.0, sawaal=0.0, khata_open=0.0, khata_glow=0.0, dim=0.0, sign=True, counter_items=True,
         tin=False, **kw):
    """Inside Ek Number Kirana Store. Board on the left, shelves on the right, the counter in front of them.
    Gilli's tin sits on the top shelf (drawn by Gilli herself when she is in it; tin=True draws it empty)."""
    scisets._plaster(ctx, -400, -700, W + 400, 1480, '#f0d79a', seed=7, blot=0.05)
    # sign plank across the top
    if sign:
        ctx.rectangle(-60, 170, W + 120, 150)
        ctx.set_source(lin_grad(0, 170, 0, 320, [(0, '#d6452f'), (1, '#a3291a')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(5)
        ctx.stroke()
        _text(ctx, 'EK NUMBER', 540, 212, 54, '#ffe9a6', font='Yatra One', outline='#5a1a10', ow=6)
        _text(ctx, 'KIRANA STORE', 540, 276, 60, '#ffffff', font='Yatra One', outline='#5a1a10', ow=6)
        for k in (-1, 1):   # marigold strings
            for j in range(7):
                ellipse(ctx, 540 + k * (300 + j * 32), 330 + math.sin(j * 0.9) * 8, 14, 14)
                setc(ctx, '#f39a1e' if j % 2 else '#f6c21c')
                ctx.fill()
    rate_board(ctx, t, zeros=zeros, sawaal=sawaal)
    # the bat on its hook between board and shelves
    ctx.arc(690, 438, 8, 0, 6.29)
    fill_stroke(ctx, '#777777', 3, LINE)
    _bat(ctx, 690, 450, 0.95, 0.05)
    # shelves on the right
    for i, sy in enumerate((560, 820, 1080)):
        ctx.rectangle(760, sy, 500, 26)
        fill_stroke(ctx, '#8a5a32', 4, LINE)
        for k in (790, 1050):
            poly(ctx, [(k, sy + 26), (k + 20, sy + 26), (k + 20, sy + 70), (k, sy + 40)])
            fill_stroke(ctx, '#6e4524', 3, LINE)
    _jar(ctx, 830, 560, 110, 150, TOFFEE_COLS, '#c0392b', 14, 1)
    if tin:
        gilli_tin(ctx, 990, 560, 1.0)
    else:   # a few biscuit packets where her tin sits when she's drawn as an actor
        pass
    for k, col in enumerate(('#e2463c', '#2f7fc8', '#f2b51c', '#4fb35a')):   # biscuit and soap packets
        _rr(ctx, 790 + k * 72, 820 - 150, 62, 150, 8)
        fill_stroke(ctx, col, 3.5, LINE)
        _rr(ctx, 798 + k * 72, 820 - 120, 46, 40, 6)
        fill_stroke(ctx, '#fff3d8', 2.5, LINE)
    _jar(ctx, 840, 1080, 120, 170, ['#f2b51c', '#e2463c'], '#2f7fc8', 12, 2)
    _jar(ctx, 980, 1080, 120, 170, ['#4fb35a', '#c95bc2', '#3a9ad9'], '#f2b51c', 12, 3)
    # floor
    ctx.rectangle(-400, 1480, W + 800, H + 400)
    ctx.set_source(lin_grad(0, 1480, 0, H, [(0, '#b8846a'), (1, '#d1a084')]))
    ctx.fill()
    setc(ctx, (0, 0, 0, 0.08))
    ctx.set_line_width(3)
    for k in range(-6, 14):
        ctx.move_to(540 + k * 120, 1480)
        ctx.line_to(540 + k * 220, H + 300)
    ctx.stroke()
    # sacks on the floor, left
    _sack(ctx, 110, 1520, 200, 230, 'CHAWAL', '#e8dcb8')
    _sack(ctx, 280, 1510, 170, 190, 'DAL', '#e6c98a')
    # the counter on the right
    ctx.rectangle(560, 1180, 700, 320)
    ctx.set_source(lin_grad(0, 1180, 0, 1500, [(0, '#9a6236'), (1, '#6e4122')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    for k in range(4):
        _rr(ctx, 590 + k * 150, 1230, 120, 220, 12)
        setc(ctx, (0, 0, 0, 0.15))
        ctx.fill()
    ctx.rectangle(540, 1150, 740, 36)
    ctx.set_source(lin_grad(0, 1150, 0, 1186, [(0, '#c8915a'), (1, '#a06a3a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    if counter_items:
        _jar(ctx, 1010, 1150, 100, 130, ['#e2463c', '#f2b51c'], '#4fb35a', 10, 5)
    khata(ctx, 800, 1160, 1.0, khata_open, khata_glow, t)
    if dim > 0.01:
        ctx.rectangle(-400, -700, W + 800, H + 1400)
        setc(ctx, (0.08, 0.05, 0.04, dim))
        ctx.fill()


# ---------------------------------------------------------------- Shunya's glow: the place-value houses
HOUSES = ('HUNDREDS', 'TENS', 'ONES')
HCOL = ('#ff9f6b', '#7fd0ff', '#9cf08a')


def _house(ctx, cx, y, w, h, label, col, a, digit='', dk=1.0, big=1.0):
    if a <= 0.01:
        return
    ctx.save()
    ctx.push_group()
    roof = h * 0.36
    poly(ctx, [(cx - w / 2 - 14, y - h + roof), (cx, y - h), (cx + w / 2 + 14, y - h + roof)])
    setc(ctx, hexc(col, 0.25))
    ctx.fill_preserve()
    setc(ctx, col)
    ctx.set_line_width(7)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    ctx.rectangle(cx - w / 2, y - h + roof, w, h - roof)
    setc(ctx, (1, 1, 1, 0.07))
    ctx.fill_preserve()
    setc(ctx, col)
    ctx.stroke()
    _text(ctx, label, cx, y - h + roof * 0.62, 34 if len(label) > 5 else 40, col, font='Inter', bold=True)
    if digit and dk > 0.01:
        ctx.save()
        ctx.translate(cx, y - (h - roof) / 2 + 6)
        sc = (0.6 + 0.4 * smooth(min(dk, 1))) * big
        ctx.scale(sc, sc)
        ctx.set_source(rad_grad(0, 0, 10, 140, [(0, (1, 0.95, 0.7, 0.45 * dk)), (1, (1, 0.9, 0.5, 0))]))
        ctx.arc(0, 0, 140, 0, 6.29)
        ctx.fill()
        _text(ctx, digit, 0, 0, 210, '#fff4c4', min(1, dk), font='Yatra One', outline=col, ow=8)
        ctx.restore()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


def _items(ctx, cx, y, kind, n, a=1.0):
    """What sits under a house: kind peanut | pnpacket | toffee | packet | box, n of them."""
    if n <= 0 or a <= 0.01:
        return
    ctx.push_group()
    if kind in ('peanut', 'toffee'):
        cols = 3
        for i in range(n):
            r_, c_ = divmod(i, cols)
            px, py = cx + (c_ - 1) * 84, y + r_ * 70
            if kind == 'peanut':
                peanut(ctx, px, py, 1.45, ang=0.3 * ((i % 3) - 1))
            else:
                toffee(ctx, px, py, 1.3, TOFFEE_COLS[i % 5], ang=0.2 * ((i % 3) - 1))
    elif kind in ('packet', 'pnpacket'):
        for i in range(n):
            toffee_packet(ctx, cx + (i - (n - 1) / 2) * 130, y + 60, 1.5, label='10')
    elif kind == 'box':
        for i in range(n):
            toffee_box(ctx, cx + (i - (n - 1) / 2) * 260, y + 90, 1.25, label='100')
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


WORDS = [('DIGIT', 'one of the ten symbols, 0 to 9'),
         ('PLACE VALUE', 'what a digit is worth, because of its house'),
         ('PLACEHOLDER', 'a zero that keeps a place empty')]


def glow(ctx, t, houses=1.0, digits='   ', dk=(1, 1, 1), squash=0.0, under=((), (), ()), under_k=1.0, words=0.0,
         mode='houses', number='', number_k=0.0, number_col='#fff4c4', number_size=150, number_y=1800, **kw):
    """Shunya's golden glow over the dim shop. mode houses: three glowing houses with digits (digits is a
    3-character string, ' ' = empty; dk = how far each digit has popped in, 0..1). squash (0..1): the tens
    house vanishes and the other two slide together (105 -> 15). under: per house a (kind, n) pair of things
    to show beneath it. number: a big caption number under the houses. mode words: Number Words."""
    ctx.rectangle(-400, -700, W + 800, H + 1400)
    ctx.set_source(rad_grad(540, 900, 80, 1300, [(0, '#5a3a1e'), (0.6, '#2e1d10'), (1, '#160d07')]))
    ctx.fill()
    r = random.Random(12)
    for _ in range(26):   # warm bokeh
        x, y, rr = r.uniform(-100, W + 100), r.uniform(-200, H + 200), r.uniform(20, 70)
        ellipse(ctx, x + math.sin(t * 0.3 + x) * 10, y, rr, rr)
        setc(ctx, (1, 0.8, 0.4, 0.05 + 0.04 * math.sin(t + y)))
        ctx.fill()
    if mode == 'words':
        k = words
        for i, (wd, sub) in enumerate(WORDS):   # one card at a time, inside the text area (above the bottom 22%)
            a = smooth(min(1, max(0, k - i)) * 1.6)
            if i < len(WORDS) - 1:
                a *= 1 - smooth(min(1, max(0, k - i - 1)) * 1.6)
            if a <= 0.01:
                continue
            y = 1150
            _rr(ctx, 110, y - 70, 860, 240, 26)
            setc(ctx, (1, 0.85, 0.4, 0.13 * a))
            ctx.fill_preserve()
            setc(ctx, (1, 0.85, 0.4, 0.7 * a))
            ctx.set_line_width(4)
            ctx.stroke()
            _text(ctx, wd, 540, y, 76, '#ffe9a0', a, font='Yatra One', outline='#5a3010', ow=6)
            _text(ctx, sub, 540, y + 96, 44, '#fff6e2', a, font='Kalam', bold=True)
        return
    hk = houses
    q = smooth(squash)
    xs = [lerp(240, 390, q), 540, lerp(840, 690, q)]
    ys = 1400
    labels = [HOUSES[0], HOUSES[1], HOUSES[2]]
    for i in range(3):
        a = smooth(min(1, max(0, hk * 3 - i)))
        if i == 1:
            a *= 1 - q
        lab = labels[i]
        if i == 0 and q > 0.5:
            lab = 'TENS'
        w = 270 if q < 0.5 or i != 1 else 270
        dch = digits[i] if i < len(digits) else ' '
        _house(ctx, xs[i], ys, w, 560, lab, HCOL[i] if not (i == 0 and q > 0.5) else HCOL[1], a,
               '' if dch == ' ' else dch, dk[i] if i < len(dk) else 1)
        kind_n = under[i] if i < len(under) else ()
        if kind_n:
            _items(ctx, xs[i], ys + 80, kind_n[0], int(kind_n[1]), under_k * a)
    if number and number_k > 0.01:
        _text(ctx, number, 540, number_y, number_size, number_col, smooth(min(1, number_k)), font='Yatra One', outline='#5a3010', ow=10)


# ---------------------------------------------------------------- outside: the lane and the neem tree
def _neem(ctx, x, y, s, t):
    ctx.move_to(x - 40 * s, y)
    ctx.curve_to(x - 30 * s, y - 300 * s, x - 70 * s, y - 520 * s, x - 120 * s, y - 700 * s)
    ctx.line_to(x - 40 * s, y - 700 * s)
    ctx.curve_to(x + 10 * s, y - 500 * s, x + 50 * s, y - 300 * s, x + 50 * s, y)
    ctx.close_path()
    ctx.set_source(lin_grad(x - 60 * s, 0, x + 60 * s, 0, [(0, '#6e5440'), (1, '#4a3626')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    r = random.Random(21)
    for k in range(70):
        lx = x + r.uniform(-420, 380) * s
        ly = y - r.uniform(640, 1180) * s
        sway = math.sin(t * 1.2 + k) * 4
        ellipse(ctx, lx + sway, ly, r.uniform(60, 120) * s, r.uniform(36, 70) * s)
        setc(ctx, mix('#2f6b2a', '#6fae4a', r.random()))
        ctx.fill()


def _person_simple(ctx, x, y, s, t, col, skin, run=1.0, coin=True, sad=0.0, face=1):
    """A customer in the crowd: simple and quick to read, waving a coin."""
    ph = t * 10 * run
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(face, 1)
    for k in (-1, 1):   # legs
        a = math.sin(ph + (k > 0) * math.pi) * 0.5 * run
        ctx.move_to(0, -150 * s)
        ctx.line_to(math.sin(a) * 90 * s, -150 * s + math.cos(a) * 150 * s)
        setc(ctx, LINE)
        ctx.set_line_width(26 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    _rr(ctx, -48 * s, -330 * s, 96 * s, 200 * s, 36 * s)
    fill_stroke(ctx, col, 4 * s, LINE)
    ax, ay = 70 * s, -390 * s + math.sin(ph * 1.3) * 20 * s * run   # arm waving a coin
    if sad:
        ax, ay = 40 * s, -170 * s
    ctx.move_to(30 * s, -300 * s)
    ctx.line_to(ax, ay)
    setc(ctx, skin)
    ctx.set_line_width(22 * s)
    ctx.stroke()
    if coin and not sad:
        ellipse(ctx, ax, ay - 16 * s, 18 * s, 18 * s)
        fill_stroke(ctx, '#f0c84a', 3 * s, LINE)
        _text(ctx, '5', ax, ay - 16 * s, 22 * s, '#8a5a10', font='Inter', bold=True)
    hy = -380 * s
    ellipse(ctx, 0, hy, 50 * s, 54 * s)
    ctx.set_source(rad_grad(-14 * s, hy - 16 * s, 2, 60 * s, [(0, mix(skin, '#ffffff', 0.25)), (1, skin)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    for k in (-1, 1):
        ellipse(ctx, 18 * s + k * 14 * s, hy - 6 * s, 5 * s, 7 * s)
        setc(ctx, LINE)
        ctx.fill()
    ctx.move_to(8 * s, hy + 22 * s)
    if sad:
        ctx.curve_to(16 * s, hy + 14 * s, 28 * s, hy + 14 * s, 36 * s, hy + 22 * s)
    else:
        ctx.curve_to(16 * s, hy + 34 * s, 28 * s, hy + 34 * s, 36 * s, hy + 22 * s)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    ctx.restore()


CROWD = [('#e2463c', '#b5774c'), ('#2f7fc8', '#8a5a3a'), ('#f2b51c', '#c98a5c'), ('#8e44ad', '#a86d45'),
         ('#16a085', '#9b6238'), ('#d35400', '#c08454')]


def lane(ctx, t, tod='morning', slate='', slate_k=1.0, crowd=0.0, groan=0.0, board_zeros=1.0, **kw):
    """The lane outside Ek Number Kirana Store: the shop front on the left, the neem tree on the right, and
    BABLOO'S RUNS chalked on a slate leaning on the wall. crowd (0..1): customers rush in from the right;
    groan (0..1): they trudge away again."""
    sky(ctx, t, tod)
    # far houses
    r = random.Random(5)
    x = -300
    while x < W + 300:
        w = r.uniform(160, 300)
        h = r.uniform(250, 520)
        ctx.rectangle(x, 1100 - h, w, h + 200)
        setc(ctx, mix(r.choice(['#e9b77a', '#d98f7a', '#a9c6a0', '#e6d2a0', '#9ec3d6']), '#ffffff', 0.15))
        ctx.fill()
        for k in range(int(w // 70)):
            ctx.rectangle(x + 20 + k * 70, 1100 - h + 50, 36, 46)
            setc(ctx, (0.3, 0.25, 0.25, 0.35))
            ctx.fill()
        x += w + 16
    # the shop front: a deep open shutter showing the inside
    ctx.rectangle(-200, 560, 760, 980)
    fill_stroke(ctx, '#e8c27a', 5, LINE)
    ctx.rectangle(-200, 600, 760, 110)
    ctx.set_source(lin_grad(0, 600, 0, 710, [(0, '#d6452f'), (1, '#a3291a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    _text(ctx, 'EK NUMBER KIRANA STORE', 200, 656, 48, '#ffffff', font='Yatra One', outline='#5a1a10', ow=6)
    ctx.rectangle(-140, 740, 640, 800)
    ctx.set_source(lin_grad(0, 740, 0, 1540, [(0, '#5a3a22'), (1, '#3a2414')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.save()
    ctx.rectangle(-140, 740, 640, 800)
    ctx.clip()
    ctx.translate(60, 790)
    ctx.scale(0.5, 0.5)
    rate_board(ctx, t, zeros=board_zeros, title=True)
    ctx.restore()
    for k in range(5):   # rolled-up shutter
        ctx.rectangle(-160, 712 + k * 6, 680, 4)
        setc(ctx, (0.3, 0.3, 0.32, 0.8))
        ctx.fill()
    # boundary wall and slate
    ctx.rectangle(560, 1150, 900, 400)
    fill_stroke(ctx, '#d9c3a0', 5, LINE)
    for k in range(9):
        ctx.move_to(560 + k * 110, 1150)
        ctx.line_to(560 + k * 110, 1550)
    setc(ctx, (0, 0, 0, 0.08))
    ctx.set_line_width(3)
    ctx.stroke()
    # ground
    ctx.rectangle(-400, 1540, W + 800, H + 400)
    ctx.set_source(lin_grad(0, 1540, 0, H, [(0, '#c9a77c'), (1, '#e0c39a')]))
    ctx.fill()
    r = random.Random(9)
    for _ in range(40):
        ellipse(ctx, r.uniform(-200, W + 200), r.uniform(1560, H + 100), r.uniform(4, 12), r.uniform(2, 5))
        setc(ctx, (0.45, 0.32, 0.2, 0.3))
        ctx.fill()
    _neem(ctx, 900, 1560, 1.0, t)
    # the slate, leaning on the wall
    ctx.save()
    ctx.translate(700, 1530)
    ctx.rotate(-0.06)
    ctx.rectangle(-150, -330, 300, 330)
    fill_stroke(ctx, '#a8703e', 5, LINE)
    ctx.rectangle(-128, -308, 256, 286)
    setc(ctx, '#263a30')
    ctx.fill()
    _text(ctx, "BABLOO'S", 0, -272, 36, (0.97, 0.86, 0.45), font='Yatra One')
    _text(ctx, 'RUNS', 0, -232, 36, (0.97, 0.86, 0.45), font='Yatra One')
    if slate:
        _text(ctx, slate, 0, -110, 150 if len(slate) < 3 else 120, CHALK, slate_k, font='Kalam', bold=True)
    ctx.restore()
    # the crowd
    if crowd > 0.01 or groan > 0.01:
        for i, (col, skin) in enumerate(CROWD):
            if groan > 0.01:
                k = smooth(min(1, max(0, groan * 1.4 - i * 0.07)))
                x = lerp(380 + i * 110, 1600 + i * 130, k)
                _person_simple(ctx, x, 1800 + (i % 3) * 45, 1.25, t + i, col, skin, run=0.5, sad=1, face=1)
            else:
                k = smooth(min(1, max(0, crowd * 1.4 - i * 0.07)))
                x = lerp(1500 + i * 130, 380 + i * 110, k)
                _person_simple(ctx, x, 1800 + (i % 3) * 45, 1.25, t + i, col, skin, run=1.0 if k < 1 else 0.2, face=-1)


def board_close(ctx, t, zeros=1.0, sawaal=0.0, **kw):
    """DADI'S RATES filling the frame (the wipe, Noor's question)."""
    scisets._plaster(ctx, -400, -700, W + 400, H + 700, '#f0d79a', seed=7, blot=0.05)
    ctx.save()
    ctx.translate(540, 960)
    ctx.scale(1.62, 1.62)
    ctx.translate(-340, -745)
    rate_board(ctx, t, zeros=zeros, sawaal=sawaal)
    ctx.restore()


scisets.SETS.update(shop=(shop, None), glow=(glow, None), lane_n=(lane, None), board=(board_close, None))
PROPS['toffee_box'] = lambda ctx, x, y, sc, t=0.0: toffee_box(ctx, x, y, sc)
PROPS['toffee_packet'] = lambda ctx, x, y, sc, t=0.0, label='10': toffee_packet(ctx, x, y, sc, label=label)
PROPS['toffee'] = lambda ctx, x, y, sc, t=0.0, col='#e2463c': toffee(ctx, x, y, sc, col)
PROPS['peanut'] = lambda ctx, x, y, sc, t=0.0, half=0.0: peanut(ctx, x, y, sc, half=half)
PROPS['jar_hide'] = lambda ctx, x, y, sc, t=0.0: _jar(ctx, x, y, 130 * sc, 180 * sc, TOFFEE_COLS, '#c0392b', 14, 8)
def stool_crate(ctx, x, y, s=1.0):
    """An upturned wooden crate; (x, y) = middle of its top, where Babloo stands."""
    w, h = 250 * s, 210 * s
    ctx.rectangle(x - w / 2, y, w, h)
    ctx.set_source(lin_grad(x - w / 2, 0, x + w / 2, 0, [(0, '#c8955e'), (1, '#9a6a3c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    for k in (1, 2):
        ctx.move_to(x - w / 2, y + h * k / 3)
        ctx.line_to(x + w / 2, y + h * k / 3)
    ctx.move_to(x - w / 2, y); ctx.line_to(x + w / 2, y + h)
    setc(ctx, (0.3, 0.18, 0.08, 0.6))
    ctx.set_line_width(4)
    ctx.stroke()
    _text(ctx, 'MANGO', x, y + h * 0.5, 34 * s, '#6a3a16', 0.7, font='Yatra One')


PROPS['stool'] = lambda ctx, x, y, sc, t=0.0: stool_crate(ctx, x, y, sc)
PROPS['tin'] = lambda ctx, x, y, sc, t=0.0: gilli_tin(ctx, x, y, sc)
