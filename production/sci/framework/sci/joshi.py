"""The Ways of Science (2026-12-14): the Joshi family of Gulmohar Society and their friends.

People (drawn by people.person): Mili (10), Gappu (6), Aai (their mother).
Others drawn here: Chipku the house gecko, Dabba the cardboard robot (and his phone-screen face, which does
the teaching pictures), plus the sets: the Joshis' kitchen, the windowsill, Dabba's screen close up,
Mili's Kyun Diary close up and the terrace at sunset.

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

# ---------------------------------------------------------------- the family
MILI = dict(name='mili', height=690, head=118, shoulder=72, hip=58, leg=245, kid=True,
            skin='#b87a50', skin_shade='#935a35', skin_light='#d9a070', blush='#de6f5a',
            hair='#1e1410', hair_light='#4e3428', style='puffs', ribbon='#7b4fc9', chalk=True,
            top='#f4c430', top_shade='#d59e14', top_print='#e46a2e', top_len=0.66, sleeve='half',
            bottom='#5a3fa0', bottom_shade='#432e7a', shoe='#f2ece2', shoe2='#7b4fc9',
            iris='#4a2a14', lashes=True, eye_size=1.2, brow='#1e1410',
            book_label='KYUN DIARY', book_col='#e2574c')
GAPPU = dict(name='gappu', height=540, head=114, shoulder=58, hip=52, leg=170, kid=True, belly=0.4,
             skin='#c08454', skin_shade='#9b6238', skin_light='#dfa978', blush='#e46c58',
             hair='#1a120e', hair_light='#463026', style='short',
             top='#3e8fd6', top_shade='#2a6daf', top_print='#f2efe6', stripes=True, stain=True, top_len=0.0,
             sleeve='half', bottom='#e07b2e', bottom_shade='#b85e1e', shoe='#3a3a3a', shoe2='#e0393e',
             iris='#3e2412', lashes=False, eye_size=1.3, brow='#1a120e')
AAI = dict(name='aai', height=830, head=104, shoulder=80, hip=88, leg=0, saree=True,
           skin='#b07a52', skin_shade='#8c5c38', skin_light='#d39c70', blush='#d06a58',
           hair='#1c1412', hair_light='#4a3a30', style='bun', bindi=True,
           top='#2f7d6d', top_shade='#215a4e', top_print='#2f7d6d', sleeve='elbow',
           saree_col='#f1c9a4', saree_shade='#d9a57e', border='#2f7d6d', border2='#e8b33a',
           iris='#3a2414', lashes=True, eye_size=1.0, brow='#1c1412')
people.PEOPLE.update(mili=MILI, gappu=GAPPU, aai=AAI)
people.ARMS.update({
    'clap': ((0.55, -1.45), (0.55, -1.45)),
    'hug': ((1.05, -0.95), (1.05, -0.95)),
    'offer': ((0.12, 0.08), (1.25, -0.35)),
    'write': ((0.3, -1.75), (0.45, -1.95)),
    'switch': ((0.12, 0.08), (2.55, 0.2)),
    'pour': ((0.12, 0.08), (1.0, -0.9)),
})


# ---------------------------------------------------------------- things in hands
def laddoo(ctx, x, y, s, lw=None, bite=0.0):
    lw = lw or 3 * s
    ellipse(ctx, x, y, 26 * s, 25 * s)
    ctx.set_source(rad_grad(x - 8 * s, y - 9 * s, 2, 30 * s, [(0, '#ffd36a'), (0.6, '#f0a92e'), (1, '#c97d17')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    r = random.Random(4)
    setc(ctx, '#fff0b8', 0.9)
    for _ in range(14):
        a, d = r.uniform(0, 6.28), r.uniform(0, 18) * s
        ellipse(ctx, x + math.cos(a) * d, y + math.sin(a) * d, 2.6 * s, 2.6 * s)
        ctx.fill()


def tiffin_small(ctx, x, y, s, lw=None):
    """Gappu's own steel tiffin (he takes it everywhere)."""
    lw = lw or 3 * s
    for k in range(2):
        ctx.rectangle(x - 34 * s, y - 20 * s + k * 26 * s, 68 * s, 26 * s)
        ctx.set_source(lin_grad(x - 34 * s, 0, x + 34 * s, 0, [(0, '#8d97a3'), (0.35, '#e8edf2'), (1, '#7d8794')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
    ctx.move_to(x - 26 * s, y - 20 * s)
    ctx.curve_to(x - 26 * s, y - 52 * s, x + 26 * s, y - 52 * s, x + 26 * s, y - 20 * s)
    setc(ctx, LINE)
    ctx.set_line_width(lw * 1.4)
    ctx.stroke()


def chana_handful(ctx, x, y, s, lw=None, n=9, seed=2):
    r = random.Random(seed)
    for _ in range(n):
        cx, cy = x + r.uniform(-24, 24) * s, y + r.uniform(-12, 12) * s
        chana(ctx, cx, cy, s * 0.9, r.uniform(0, 6.28))


def chana(ctx, x, y, s, ang=0.0, sprout=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.move_to(-11 * s, 2 * s)
    ctx.curve_to(-12 * s, -10 * s, 2 * s, -14 * s, 10 * s, -5 * s)
    ctx.line_to(13 * s, -9 * s)
    ctx.curve_to(14 * s, 2 * s, 8 * s, 12 * s, -2 * s, 11 * s)
    ctx.curve_to(-8 * s, 10 * s, -11 * s, 7 * s, -11 * s, 2 * s)
    ctx.close_path()
    ctx.set_source(rad_grad(-3 * s, -4 * s, 1, 15 * s, [(0, '#e2b27a'), (1, '#a8692f')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(1.8 * s)
    ctx.stroke()
    if sprout > 0.01:   # a tiny white tail curling out of the seed
        L = sprout * 30 * s
        ctx.move_to(11 * s, -7 * s)
        ctx.curve_to(11 * s + L * 0.6, -7 * s - L * 0.5, 11 * s + L * 1.1, -7 * s + L * 0.2, 11 * s + L * 0.9, -7 * s + L * 0.7)
        setc(ctx, LINE)
        ctx.set_line_width(6 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke_preserve()
        setc(ctx, '#fbf7ea')
        ctx.set_line_width(3.6 * s)
        ctx.stroke()
    ctx.restore()


def _hold_laddoo(ctx, hands, s, lw, t):
    laddoo(ctx, hands[1][0] + 8 * s, hands[1][1] - 18 * s, s * 1.1, lw * 0.8)


def _hold_tiffin(ctx, hands, s, lw, t):
    tiffin_small(ctx, hands[0][0], hands[0][1] + 34 * s, s * 0.9, lw * 0.8)


def _hold_chana(ctx, hands, s, lw, t):
    chana_handful(ctx, hands[1][0], hands[1][1] - 10 * s, s * 1.2, lw)


def _hold_lemon(ctx, hands, s, lw, t):
    x, y = hands[1][0] + 4 * s, hands[1][1] - 26 * s
    ellipse(ctx, x, y, 30 * s, 24 * s)
    ctx.set_source(rad_grad(x - 9 * s, y - 8 * s, 2, 32 * s, [(0, '#fff6a0'), (0.6, '#f2d43a'), (1, '#c9a812')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw * 0.8)
    ctx.stroke()


people.HOLDS.update(laddoo=_hold_laddoo, tiffin=_hold_tiffin, chana=_hold_chana, lemon=_hold_lemon)


# ---------------------------------------------------------------- Chipku the house gecko
GECKO = dict(body='#b5c2a2', shade='#8a9a7a', light='#dbe4c8', spot='#93a283', belly='#e6ebd6',
             iris='#f2b81e', iris_dark='#b77a08')


def _taper(ctx, pts, w0, w1):
    """A filled shape along a polyline, w0 wide at the start, w1 at the end."""
    left, right = [], []
    n = len(pts)
    for i, (x, y) in enumerate(pts):
        a = pts[min(i + 1, n - 1)]
        b = pts[max(i - 1, 0)]
        dx, dy = a[0] - b[0], a[1] - b[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        w = lerp(w0, w1, i / (n - 1)) / 2
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    poly(ctx, left + right[::-1])


def _bez(p0, p1, p2, p3, n=24):
    out = []
    for i in range(n + 1):
        u = i / n
        a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def _foot(ctx, x, y, ang, s, lw):
    for k in range(5):
        a = ang + (k - 2) * 0.42
        tx, ty = x + math.cos(a) * 20 * s, y + math.sin(a) * 20 * s
        ctx.move_to(x, y)
        ctx.line_to(tx, ty)
        setc(ctx, LINE)
        ctx.set_line_width(7 * s + 2 * lw)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        ctx.move_to(x, y)
        ctx.line_to(tx, ty)
        setc(ctx, GECKO['body'])
        ctx.set_line_width(7 * s)
        ctx.stroke()
        ellipse(ctx, tx, ty, 6.5 * s, 6.5 * s)   # sticky toe pad
        fill_stroke(ctx, GECKO['light'], lw * 0.7, LINE)


def gecko(ctx, x, y, s, t=0.0, ang=0.0, mouth=0.0, eye_open=1.0, look=(0, 0), pupil=0.35, puff=0.0, smile=0.45,
          walk=0.0, tail_wag=0.0, wave=0.0, brows=0.0, hang=0.0):
    """Chipku seen flat against a wall, head up (ang=0). (x, y) = middle of his body. pupil 0 = thin slit (bright
    light) .. 1 = wide round (dark). puff swells his chest (breathing). hang (0..1): dangling from one back foot."""
    lw = 3.6 * s
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ph = t * 9 * walk
    sw = math.sin(t * 2.2) * 0.06 + tail_wag * math.sin(t * 7) * 0.25
    # tail
    tip = (-50 * s + sw * 300 * s, 300 * s)
    pts = _bez((0, 70 * s), (0, 150 * s), (60 * s + sw * 100 * s, 200 * s), tip)
    _taper(ctx, pts, 46 * s, 6 * s)
    ctx.set_source(lin_grad(-40 * s, 0, 60 * s, 0, [(0, GECKO['light']), (0.5, GECKO['body']), (1, GECKO['shade'])]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    for i in (6, 11, 16):   # tail bands
        px, py = pts[i]
        ellipse(ctx, px, py, (14 - i * 0.5) * s, 4 * s)
        setc(ctx, GECKO['spot'])
        ctx.fill()
    # legs: (shoulder/hip y, side, foot angle)
    for k, (ly, side) in enumerate(((-45, -1), (-45, 1), (55, -1), (55, 1))):
        step = math.sin(ph + k * math.pi / 2 + (math.pi if k in (1, 2) else 0)) * 18 * s
        front = ly < 0
        if hang > 0.5 and k == 3:   # the one back foot holding the ceiling, stretched out
            sx, sy = side * 30 * s, ly * s
            ex, ey = side * 50 * s, ly * s + 70 * s
            fx, fy = side * 40 * s, ly * s + 120 * s
            fa = math.pi / 2
        else:
            sx, sy = side * 30 * s, ly * s
            ex, ey = side * 82 * s, ly * s + (-10 if front else 10) * s + step * 0.3
            fx, fy = side * 92 * s, ly * s + (-48 if front else 46) * s + step
            if wave and k == 1:   # waving hand
                fx, fy = side * 110 * s, ly * s - 80 * s + math.sin(t * 10) * 14 * s
            fa = -math.pi / 2 + side * 0.5 if front else math.pi / 2 - side * 0.5
            if hang > 0.5:   # dangling legs hang loose
                ex, ey = side * 70 * s, ly * s + 30 * s
                fx, fy = side * 80 * s, ly * s + 70 * s + math.sin(t * 3 + k) * 6 * s
                fa = math.pi / 2
        people._stroke_limb(ctx, [(sx, sy), (ex, ey), (fx, fy)], 20 * s, GECKO['body'], lw)
        _foot(ctx, fx, fy, fa, s, lw)
    # body
    bx = 1 + 0.18 * puff
    ctx.move_to(0, -100 * s)
    ctx.curve_to(60 * s * bx, -95 * s, 62 * s * bx, -10 * s, 46 * s, 50 * s)
    ctx.curve_to(36 * s, 90 * s, 16 * s, 100 * s, 0, 100 * s)
    ctx.curve_to(-16 * s, 100 * s, -36 * s, 90 * s, -46 * s, 50 * s)
    ctx.curve_to(-62 * s * bx, -10 * s, -60 * s * bx, -95 * s, 0, -100 * s)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source(rad_grad(-15 * s, -30 * s, 5, 110 * s, [(0, GECKO['light']), (0.55, GECKO['body']), (1, GECKO['shade'])]))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    r = random.Random(11)
    for _ in range(16):   # soft spots
        ellipse(ctx, r.uniform(-45, 45) * s, r.uniform(-80, 90) * s, r.uniform(6, 11) * s, r.uniform(5, 8) * s)
        setc(ctx, GECKO['spot'], 0.75)
        ctx.fill()
    if puff > 0.02:   # chest glow as he breathes in
        ctx.set_source(rad_grad(0, -40 * s, 2, 60 * s, [(0, (1, 1, 0.9, 0.35 * puff)), (1, (1, 1, 1, 0))]))
        ctx.paint()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # head: a wide, friendly face facing us
    hy = -150 * s
    ctx.move_to(0, hy - 62 * s)
    ctx.curve_to(70 * s, hy - 62 * s, 88 * s, hy - 10 * s, 80 * s, hy + 26 * s)
    ctx.curve_to(70 * s, hy + 60 * s, 30 * s, hy + 72 * s, 0, hy + 72 * s)
    ctx.curve_to(-30 * s, hy + 72 * s, -70 * s, hy + 60 * s, -80 * s, hy + 26 * s)
    ctx.curve_to(-88 * s, hy - 10 * s, -70 * s, hy - 62 * s, 0, hy - 62 * s)
    ctx.close_path()
    ctx.set_source(rad_grad(-20 * s, hy - 25 * s, 5, 100 * s, [(0, GECKO['light']), (0.6, GECKO['body']), (1, GECKO['shade'])]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # nostrils
    for side in (-1, 1):
        ellipse(ctx, side * 10 * s, hy - 46 * s, 3 * s, 2.4 * s)
        setc(ctx, LINE)
        ctx.fill()
    # huge golden eyes on the sides of the head
    for side in (-1, 1):
        ex, ey, er = side * 56 * s, hy - 14 * s, 31 * s
        ellipse(ctx, ex, ey, er + 6 * s, er + 6 * s)
        fill_stroke(ctx, GECKO['body'], lw, LINE)
        ctx.save()
        ellipse(ctx, ex, ey, er, er)
        ctx.clip_preserve()
        ctx.set_source(rad_grad(ex - 6 * s, ey - 8 * s, 2, er * 1.1, [(0, '#ffe58a'), (0.5, GECKO['iris']), (1, GECKO['iris_dark'])]))
        ctx.fill()
        setc(ctx, (0.55, 0.32, 0.02, 0.5))   # fine veins in the iris
        ctx.set_line_width(1.2 * s)
        for k in range(10):
            a = k * 0.63
            ctx.move_to(ex + math.cos(a) * er * 0.35, ey + math.sin(a) * er * 0.35)
            ctx.line_to(ex + math.cos(a + 0.2) * er * 0.95, ey + math.sin(a + 0.2) * er * 0.95)
        ctx.stroke()
        px, py = ex + look[0] * er * 0.3, ey + look[1] * er * 0.3
        pw = er * (0.1 + 0.62 * pupil)
        ph_ = er * (0.82 - 0.08 * pupil)
        ellipse(ctx, px, py, pw, ph_)
        setc(ctx, '#0d0806')
        ctx.fill()
        setc(ctx, (1, 1, 1, 0.92))
        ellipse(ctx, ex - er * 0.38, ey - er * 0.42, er * 0.2, er * 0.16)
        ctx.fill()
        # eyelid (a gecko licks its eye, but a lid reads better in a cartoon)
        if eye_open < 0.98:
            lid = er * 2 * (1 - max(eye_open, 0))
            ctx.rectangle(ex - er - 2, ey - er - 2, 2 * er + 4, lid + 2)
            setc(ctx, GECKO['shade'])
            ctx.fill()
            ctx.move_to(ex - er, ey - er + lid)
            ctx.line_to(ex + er, ey - er + lid)
            setc(ctx, LINE)
            ctx.set_line_width(lw)
            ctx.stroke()
        ctx.restore()
        # brow ridge (expressions)
        ctx.move_to(ex - side * 20 * s, ey - er - 10 * s + brows * side * 0 - brows * 8 * s)
        ctx.curve_to(ex, ey - er - 18 * s - brows * 6 * s, ex + side * 10 * s, ey - er - 16 * s, ex + side * 26 * s, ey - er - 4 * s + brows * 6 * s)
        setc(ctx, GECKO['shade'])
        ctx.set_line_width(6 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    # mouth: a wide gecko grin
    my = hy + 30 * s
    if mouth > 0.05:
        op = 6 * s + mouth * 26 * s
        ctx.move_to(-48 * s, my)
        ctx.curve_to(-20 * s, my + smile * 10 * s, 20 * s, my + smile * 10 * s, 48 * s, my)
        ctx.curve_to(30 * s, my + op, -30 * s, my + op, -48 * s, my)
        ctx.close_path()
        fill_stroke(ctx, '#5a1d22', lw * 0.9, LINE)
        ellipse(ctx, 0, my + op * 0.55, 18 * s, op * 0.3)
        setc(ctx, '#e5737f')
        ctx.fill()
    else:
        ctx.move_to(-52 * s, my - 6 * s)
        ctx.curve_to(-20 * s, my + smile * 26 * s, 20 * s, my + smile * 26 * s, 52 * s, my - 6 * s)
        setc(ctx, LINE)
        ctx.set_line_width(lw * 1.1)
        ctx.stroke()
    for side in (-1, 1):   # cheek dimples
        ellipse(ctx, side * 58 * s, my - 4 * s, 4 * s, 3 * s)
        setc(ctx, GECKO['shade'])
        ctx.fill()
    ctx.restore()


# ---------------------------------------------------------------- Dabba's phone screen
CYAN = (0.42, 0.95, 1.0)
SIGNS = ['MOVE', 'FOOD', 'BREATHE', 'GROW', 'SENSE', 'WASTE', 'YOUNG']


def _pix(ctx, x0, y0, cell, cells, col, a=1.0):
    setc(ctx, col[:3] + (a,) if len(col) >= 3 else col)
    for (i, j) in cells:
        ctx.rectangle(x0 + i * cell + cell * 0.08, y0 + j * cell + cell * 0.08, cell * 0.84, cell * 0.84)
    ctx.fill()


def _eye_cells(kind, cx, cy, look=(0, 0), blink=1.0):
    """Pixel cells (i, j) for one eye centred on grid cell (cx, cy)."""
    lx, ly = int(round(look[0] * 1.4)), int(round(look[1] * 1.2))
    out = []
    if kind == 'happy':   # ^ shape
        for k in range(-3, 4):
            out.append((cx + k + lx, cy - (3 - abs(k)) + 1 + ly))
            out.append((cx + k + lx, cy - (3 - abs(k)) + 2 + ly))
        return out
    if kind == 'x':
        for k in range(-3, 4):
            out += [(cx + k, cy + k), (cx + k, cy - k)]
        return out
    if kind == 'closed' or blink < 0.3:
        return [(cx + k, cy + 2) for k in range(-3, 4)] + [(cx + k, cy + 3) for k in range(-2, 3)]
    w, h = {'normal': (3, 4), 'wide': (4, 5), 'droop': (3, 3)}.get(kind, (3, 4))
    for i in range(-w, w + 1):
        for j in range(-h, h + 1):
            if (abs(i) == w and abs(j) == h):
                continue   # rounded corners
            if kind == 'droop' and j < -h + 2 + (i * (1 if cx > 16 else -1) + w) // 3:
                continue   # sad slanted top
            out.append((cx + i + lx, cy + j + ly))
    if kind in ('normal', 'wide'):   # a pixel of shine
        shine = {(cx - w + 1 + lx, cy - h + 1 + ly), (cx - w + 2 + lx, cy - h + 1 + ly)}
        out = [c for c in out if c not in shine]
    return out


def screen(ctx, x0, y0, w, h, t=0.0, mode='eyes', eyes='normal', mouth=0.0, look=(0, 0), smear=0.0, dim=0.0,
           meter=None, words=0.0, fact='', on=1.0, blink=1.0, checks=None, big=None, wonder=None):
    """Draw Dabba's phone screen into the box x0, y0, w, h (landscape). Pixel art on a dark screen."""
    ctx.save()
    ctx.rectangle(x0, y0, w, h)
    ctx.clip()
    ctx.set_source(lin_grad(0, y0, 0, y0 + h, [(0, '#12233a'), (1, '#0a1626')]))
    ctx.paint()
    glow = on * (1 - 0.6 * dim)
    if glow > 0.02:
        if mode == 'eyes':
            cell = w / 32
            gy0 = y0 + (h - 20 * cell) / 2
            for cx in (10, 22):
                _pix(ctx, x0, gy0, cell, _eye_cells(eyes, cx, 8 if eyes != 'droop' else 9, look, blink), CYAN, glow)
            mw = 2 + int(round(mouth * 3))
            mh = 1 + int(round(mouth * 2))
            if eyes == 'droop' and mouth < 0.2:   # frown
                cells = [(16 + k, 16 - (1 if abs(k) < 2 else 0)) for k in range(-3, 4)]
            elif eyes == 'happy' and mouth < 0.2:   # smile
                cells = [(16 + k, 16 + (1 if abs(k) < 2 else 0)) for k in range(-3, 4)]
            else:
                cells = [(16 + i, 16 + j) for i in range(-mw, mw + 1) for j in range(0, mh)]
            _pix(ctx, x0, gy0, cell, cells, CYAN, glow)
        elif mode == 'meter':
            _meter(ctx, x0, y0, w, h, t, meter or {}, glow)
        elif mode == 'words' and wonder:   # the episode's own Wonder Words (episodes 2-10)
            from . import extras
            extras.words(ctx, x0, y0, w, h, t, words, glow, wonder)
        elif mode == 'words':
            _words(ctx, x0, y0, w, h, t, words, glow)
        elif mode == 'checks':   # a test table: rows of things with a tick or a cross (see extras.checks)
            from . import extras
            extras.checks(ctx, x0, y0, w, h, t, checks or {}, glow)
        elif mode == 'big':   # one big reading: (heading, value, small line)
            from . import extras
            extras.big(ctx, x0, y0, w, h, t, big or ('', '', ''), glow)
        elif mode == 'fact':
            _stext(ctx, 'FACT LOADED', x0 + w / 2, y0 + h * 0.3, h * 0.14, CYAN, glow)
            _stext(ctx, fact, x0 + w / 2, y0 + h * 0.62, h * 0.1, (1, 1, 1), glow, font='Inter')
        # scanlines + glass shine
        setc(ctx, (0, 0, 0, 0.16))
        k = h / 60
        for i in range(60):
            ctx.rectangle(x0, y0 + i * k, w, k * 0.35)
        ctx.fill()
    if dim > 0.01:
        ctx.rectangle(x0, y0, w, h)
        setc(ctx, (0, 0, 0, 0.45 * dim))
        ctx.fill()
    if smear > 0.01:   # a greasy laddoo smear across the glass
        ctx.set_source(rad_grad(x0 + w * 0.45, y0 + h * 0.5, 2, w * 0.4, [(0, (0.9, 0.6, 0.15, 0.75 * smear)), (0.7, (0.85, 0.55, 0.12, 0.45 * smear)), (1, (0.8, 0.5, 0.1, 0))]))
        ctx.paint()
        r = random.Random(5)
        for _ in range(14):
            ellipse(ctx, x0 + w * r.uniform(0.25, 0.7), y0 + h * r.uniform(0.3, 0.75), w * 0.02, w * 0.02)
            setc(ctx, (1, 0.85, 0.45, 0.8 * smear))
            ctx.fill()
        setc(ctx, (1, 0.9, 0.6, 0.35 * smear))
        ctx.set_line_width(w * 0.018)
        for k in range(4):
            ctx.move_to(x0 + w * (0.25 + k * 0.08), y0 + h * 0.3)
            ctx.line_to(x0 + w * (0.42 + k * 0.08), y0 + h * 0.75)
        ctx.stroke()
    ctx.set_source(lin_grad(x0, y0, x0 + w, y0 + h, [(0, (1, 1, 1, 0.12)), (0.4, (1, 1, 1, 0.02)), (0.42, (1, 1, 1, 0.0))]))
    ctx.rectangle(x0, y0, w, h)
    ctx.fill()
    ctx.restore()


def _stext(ctx, txt, x, y, size, col, a=1.0, font='Inter', anchor='c', bold=True):
    if a <= 0.01 or not txt:
        return 0
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    e = ctx.text_extents(txt)
    dx = {'c': -e.x_advance / 2, 'l': 0, 'r': -e.x_advance}[anchor]
    ctx.move_to(x + dx, y + size * 0.35)
    setc(ctx, col[:3] + (a,) if not isinstance(col, str) else hexc(col, a))
    ctx.show_text(txt)
    return e.x_advance


def _icon(ctx, name, x, y, r, col, a):
    """Small line icons for the seven signs, drawn in a box of radius r."""
    setc(ctx, col[:3] + (a,))
    ctx.set_line_width(r * 0.12)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    if name == 'MOVE':   # running legs: arrow with speed lines
        ctx.move_to(x - r * 0.6, y); ctx.line_to(x + r * 0.5, y)
        ctx.move_to(x + r * 0.15, y - r * 0.35); ctx.line_to(x + r * 0.55, y); ctx.line_to(x + r * 0.15, y + r * 0.35)
        for k in (-1, 1):
            ctx.move_to(x - r * 0.7, y + k * r * 0.35); ctx.line_to(x - r * 0.3, y + k * r * 0.35)
    elif name == 'FOOD':   # apple
        ctx.arc(x, y + r * 0.1, r * 0.45, 0, 2 * math.pi)
        ctx.move_to(x, y - r * 0.35); ctx.line_to(x + r * 0.1, y - r * 0.65)
    elif name == 'BREATHE':   # wind swirls
        for k in (-1, 0, 1):
            ctx.move_to(x - r * 0.6, y + k * r * 0.3)
            ctx.curve_to(x - r * 0.1, y + k * r * 0.3, x + r * 0.3, y + k * r * 0.3, x + r * 0.35, y + k * r * 0.3 - r * 0.15)
    elif name == 'GROW':   # sprout
        ctx.move_to(x, y + r * 0.6); ctx.line_to(x, y - r * 0.2)
        ctx.move_to(x, y); ctx.curve_to(x - r * 0.5, y - r * 0.1, x - r * 0.55, y - r * 0.45, x - r * 0.4, y - r * 0.55)
        ctx.curve_to(x - r * 0.1, y - r * 0.45, x, y - r * 0.2, x, y)
        ctx.move_to(x, y - r * 0.2); ctx.curve_to(x + r * 0.45, y - r * 0.3, x + r * 0.5, y - r * 0.6, x + r * 0.35, y - r * 0.7)
    elif name == 'SENSE':   # eye
        ctx.move_to(x - r * 0.65, y)
        ctx.curve_to(x - r * 0.3, y - r * 0.45, x + r * 0.3, y - r * 0.45, x + r * 0.65, y)
        ctx.curve_to(x + r * 0.3, y + r * 0.45, x - r * 0.3, y + r * 0.45, x - r * 0.65, y)
        ctx.new_sub_path(); ctx.arc(x, y, r * 0.17, 0, 2 * math.pi)
    elif name == 'WASTE':   # bin
        ctx.rectangle(x - r * 0.35, y - r * 0.3, r * 0.7, r * 0.8)
        ctx.move_to(x - r * 0.5, y - r * 0.4); ctx.line_to(x + r * 0.5, y - r * 0.4)
        ctx.move_to(x - r * 0.1, y - r * 0.55); ctx.line_to(x + r * 0.1, y - r * 0.55)
    elif name == 'YOUNG':   # big and small circle (parent and baby)
        ctx.arc(x - r * 0.2, y, r * 0.35, 0, 2 * math.pi)
        ctx.new_sub_path(); ctx.arc(x + r * 0.42, y + r * 0.18, r * 0.18, 0, 2 * math.pi)
    ctx.stroke()


def _mark(ctx, v, x, y, r, a):
    if v is None or a <= 0.01:
        return
    if v >= 1:
        ctx.move_to(x - r * 0.5, y); ctx.line_to(x - r * 0.12, y + r * 0.4); ctx.line_to(x + r * 0.55, y - r * 0.45)
        col = (0.35, 0.95, 0.45)
    elif v > 0:
        ctx.arc(x, y, r * 0.45, math.pi / 2, math.pi * 1.5)
        ctx.close_path()
        setc(ctx, (1, 0.82, 0.25, 0.9 * a))
        ctx.fill_preserve()
        ctx.new_sub_path(); ctx.arc(x, y, r * 0.45, 0, 2 * math.pi)
        col = (1, 0.82, 0.25)
    else:
        ctx.move_to(x - r * 0.4, y - r * 0.4); ctx.line_to(x + r * 0.4, y + r * 0.4)
        ctx.move_to(x + r * 0.4, y - r * 0.4); ctx.line_to(x - r * 0.4, y + r * 0.4)
        col = (1, 0.38, 0.38)
    setc(ctx, col + (a,))
    ctx.set_line_width(r * 0.16)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()


def _meter(ctx, x0, y0, w, h, t, m, a):
    """LIFE-O-METER: seven boxes in a row. m: k (signs shown, float), marks (7 values: 1 yes, 0.5 half, 0 no,
    None not yet), focus (index to highlight), score (0..1 shows the total)."""
    k = m.get('k', 7)
    marks = m.get('marks', [None] * 7)
    _stext(ctx, 'LIFE-O-METER', x0 + w / 2, y0 + h * 0.13, h * 0.11, CYAN, a, font='Yatra One', bold=False)
    bw = w * 0.115
    gap = (w - 7 * bw) / 8
    by = y0 + h * 0.3
    for i, name in enumerate(SIGNS):
        ai = a * smooth(k - i)
        if ai <= 0.01:
            continue
        bx = x0 + gap + i * (bw + gap)
        foc = m.get('focus') == i
        ctx.rectangle(bx, by, bw, bw)
        setc(ctx, (0.1, 0.25, 0.35, 0.9 * ai))
        ctx.fill_preserve()
        setc(ctx, (CYAN if not foc else (1, 0.95, 0.5)) + (ai,))
        ctx.set_line_width(bw * (0.05 if not foc else 0.09))
        ctx.stroke()
        _icon(ctx, name, bx + bw / 2, by + bw / 2, bw * 0.42, (0.85, 0.97, 1.0), ai * (0.35 if marks[i] is not None else 1))
        _mark(ctx, marks[i], bx + bw / 2, by + bw / 2, bw * 0.45, ai)
        _stext(ctx, name, bx + bw / 2, by + bw * 1.22, bw * 0.2, (0.85, 0.97, 1.0), ai)
    sc = m.get('score', 0)
    if sc > 0.01:
        tot = sum(v for v in marks if v)
        txt = 'SCORE: ' + ('%d' % tot if tot == int(tot) else ('%d½' % int(tot) if int(tot) else '½')) + ' / 7'
        _stext(ctx, txt, x0 + w / 2, y0 + h * 0.83, h * 0.12, (1, 0.82, 0.3), a * sc, font='Yatra One', bold=False)


WONDER = [('LIVING', 'shows the signs of life'), ('NON-LIVING', "doesn't show them"),
          ('RESPOND', 'act when something around you changes')]


def _words(ctx, x0, y0, w, h, t, k, a):
    _stext(ctx, 'WONDER WORDS', x0 + w / 2, y0 + h * 0.12, h * 0.1, (1, 0.82, 0.3), a, font='Yatra One', bold=False)
    for i, (word, mean) in enumerate(WONDER):
        ai = a * smooth((k - i) * 2)
        if ai <= 0.01:
            continue
        y = y0 + h * (0.3 + i * 0.235)
        pop = 1 + 0.15 * max(0, 1 - (k - i) * 4) if k - i < 0.25 else 1
        _stext(ctx, word, x0 + w * 0.06, y, h * 0.085 * pop, CYAN, ai, font='Inter', anchor='l')
        ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        size = h * 0.052
        ctx.set_font_size(size)
        lines, cur, maxw = [], '', w * 0.88
        for wd in mean.split():
            tt = (cur + ' ' + wd).strip()
            if ctx.text_extents(tt).x_advance > maxw and cur:
                lines.append(cur)
                cur = wd
            else:
                cur = tt
        lines.append(cur)
        for j, ln in enumerate(lines):
            _stext(ctx, ln, x0 + w * 0.06, y + h * 0.075 + j * size * 1.15, size, (0.92, 0.97, 1.0), ai, anchor='l', bold=False)


# ---------------------------------------------------------------- Dabba the cardboard robot
BOX = dict(card='#c9995c', card_shade='#9e7139', card_light='#e3bd84', tape='#b88a4a')


def _wheel(ctx, x, y, r, roll, lw):
    ellipse(ctx, x, y, r, r)
    fill_stroke(ctx, '#232326', lw, LINE)
    ellipse(ctx, x, y, r * 0.55, r * 0.55)
    ctx.set_source(rad_grad(x - r * 0.15, y - r * 0.15, 1, r * 0.6, [(0, '#ff7a6a'), (1, '#c8322a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw * 0.7)
    ctx.stroke()
    setc(ctx, '#f7f1e8')
    ctx.set_line_width(lw * 0.8)
    for k in range(3):
        a = roll + k * 2.094
        ctx.move_to(x, y)
        ctx.line_to(x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5)
    ctx.stroke()


def dabba(ctx, x, y, s, t=0.0, mouth=0.0, mode='eyes', eyes='normal', look=(0, 0), smear=0.0, dim=0.0, meter=None,
          words=0.0, fact='', on=1.0, roll=0.0, tilt=0.0, jump=0.0, arms='down', wave=0.0, bump=0.0, blink=1.0,
          head_tilt=0.0):
    """Dabba. (x, y) = ground under his middle. roll turns the wheels (radians). bump (0..1) squashes him sideways
    after hitting something."""
    lw = 4.2 * s
    ctx.save()
    ctx.translate(x, y - jump * 90 * s)
    ctx.rotate(tilt + bump * 0.08 * math.sin(t * 40))
    ctx.scale(1 - 0.06 * bump, 1 + 0.04 * bump)
    # shadow
    ctx.save()
    ctx.translate(0, 4 * s + jump * 90 * s)
    ctx.scale(1, 0.14)
    ctx.arc(0, 0, 190 * s, 0, 2 * math.pi)
    ctx.restore()
    setc(ctx, (0, 0, 0, 0.22))
    ctx.fill()
    # back wheels (peeking), axle
    for side in (-1, 1):
        _wheel(ctx, side * 118 * s, -34 * s, 30 * s, roll + 1.0, lw)
    # arms: rolled cardboard tubes with round mitten ends
    for side in (-1, 1):
        a = {'down': 0.25, 'up': 2.5, 'wave': 2.3, 'hug': 1.2, 'shrug': 1.0}.get(arms, 0.25)
        if arms == 'wave' and side == 1:
            a += math.sin(t * 9) * 0.35 * max(wave, 1)
        elif arms == 'wave':
            a = 0.25
        sx, sy = side * 158 * s, -250 * s
        ex, ey = sx + side * math.sin(a) * 110 * s, sy + math.cos(a) * 110 * s
        people._stroke_limb(ctx, [(sx, sy), (ex, ey)], 26 * s, BOX['card_light'], lw)
        ellipse(ctx, ex, ey, 22 * s, 20 * s)
        fill_stroke(ctx, '#f2f0ea', lw, LINE)
    # box body
    bx0, bx1, by0, by1 = -160 * s, 160 * s, -330 * s, -48 * s
    ctx.rectangle(bx0, by0, bx1 - bx0, by1 - by0)
    ctx.set_source(lin_grad(bx0, 0, bx1, 0, [(0, BOX['card_light']), (0.55, BOX['card']), (1, BOX['card_shade'])]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # open flaps
    for side in (-1, 1):
        poly(ctx, [(side * 160 * s, by0), (side * 96 * s, by0), (side * 120 * s, by0 - 56 * s), (side * 196 * s, by0 - 40 * s)])
        ctx.set_source(lin_grad(0, by0 - 56 * s, 0, by0, [(0, BOX['card_shade']), (1, BOX['card'])]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
    # tape strip, arrows, marker writing
    ctx.rectangle(-22 * s, by0, 44 * s, by1 - by0)
    setc(ctx, BOX['tape'], 0.55)
    ctx.fill()
    setc(ctx, (0.25, 0.15, 0.08, 0.75))
    ctx.set_line_width(3 * s)
    for k in (-1, 1):
        ax = k * 118 * s
        ctx.move_to(ax, by0 + 78 * s); ctx.line_to(ax, by0 + 40 * s)
        ctx.move_to(ax - 12 * s, by0 + 52 * s); ctx.line_to(ax, by0 + 40 * s); ctx.line_to(ax + 12 * s, by0 + 52 * s)
    ctx.stroke()
    ctx.save()
    ctx.translate(-92 * s, by1 - 70 * s)
    ctx.rotate(-0.08)
    _stext(ctx, 'DABBA', 0, 0, 36 * s, (0.12, 0.1, 0.12), 0.9, font='Kalam')
    ctx.restore()
    ctx.rectangle(56 * s, by1 - 96 * s, 76 * s, 48 * s)   # shipping label with barcode
    fill_stroke(ctx, '#f7f3ea', lw * 0.6, LINE)
    setc(ctx, (0.15, 0.12, 0.1))
    for k in range(10):
        ctx.rectangle(62 * s + k * 6.5 * s, by1 - 88 * s, (2 if k % 3 else 3.5) * s, 26 * s)
    ctx.fill()
    # front wheels
    for side in (-1, 1):
        _wheel(ctx, side * 104 * s, -30 * s, 34 * s, roll, lw)
    # tiffin head
    ctx.save()
    ctx.translate(0, by0)
    ctx.rotate(head_tilt)
    hw = 112 * s
    for k in range(3):
        ty = -k * 54 * s - 54 * s
        ctx.rectangle(-hw, ty, 2 * hw, 54 * s)
        ctx.set_source(lin_grad(-hw, 0, hw, 0, [(0, '#8f99a6'), (0.28, '#eef2f6'), (0.5, '#c4ccd5'), (1, '#6f7a88')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
        ctx.rectangle(-hw - 6 * s, ty - 4 * s, 2 * hw + 12 * s, 9 * s)   # rim
        fill_stroke(ctx, '#b9c2cc', lw * 0.7, LINE)
    top = -3 * 54 * s - 54 * s
    ctx.move_to(-hw, top + 54 * s)
    ctx.curve_to(-hw, top + 10 * s, hw, top + 10 * s, hw, top + 54 * s)
    ctx.close_path()
    ctx.set_source(lin_grad(-hw, 0, hw, 0, [(0, '#9aa4b0'), (0.3, '#f4f7fa'), (1, '#748090')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # carry handle + clips
    ctx.move_to(-70 * s, -150 * s)
    ctx.line_to(-70 * s, top + 4 * s)
    ctx.curve_to(-70 * s, top - 60 * s, 70 * s, top - 60 * s, 70 * s, top + 4 * s)
    ctx.line_to(70 * s, -150 * s)
    setc(ctx, LINE)
    ctx.set_line_width(14 * s)
    ctx.stroke_preserve()
    setc(ctx, '#d6dde4')
    ctx.set_line_width(8 * s)
    ctx.stroke()
    # bottle-cap ears (his "microphone")
    for side in (-1, 1):
        cx_, cy_ = side * (hw + 16 * s), -100 * s
        ctx.rectangle(cx_ - 10 * s, cy_ - 26 * s, 20 * s, 52 * s)
        ctx.set_source(lin_grad(cx_ - 10 * s, 0, cx_ + 10 * s, 0, [(0, '#e23a2e'), (0.5, '#ff6a5a'), (1, '#a51f17')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw * 0.8)
        ctx.stroke()
        for k in range(5):
            ctx.move_to(cx_ - 10 * s, cy_ - 22 * s + k * 11 * s)
            ctx.line_to(cx_ + 10 * s, cy_ - 22 * s + k * 11 * s)
        setc(ctx, (0.4, 0.05, 0.05, 0.6))
        ctx.set_line_width(1.5 * s)
        ctx.stroke()
    # the old phone strapped on as his face
    pw, ph = 190 * s, 120 * s
    px0, py0 = -pw / 2, -100 * s - ph / 2
    ctx.rectangle(px0 - 12 * s, py0 - 10 * s, pw + 24 * s, ph + 20 * s)
    fill_stroke(ctx, '#1b1d22', lw, LINE)
    ellipse(ctx, px0 + pw + 5 * s, py0 + ph / 2, 3 * s, 3 * s)   # camera dot
    setc(ctx, '#3c4250')
    ctx.fill()
    if on > 0.02:   # screen glow on the steel
        ctx.set_source(rad_grad(0, -100 * s, 10 * s, 170 * s, [(0, (0.4, 0.9, 1.0, 0.25 * on * (1 - dim * 0.7))), (1, (0.4, 0.9, 1.0, 0))]))
        ctx.arc(0, -100 * s, 170 * s, 0, 2 * math.pi)
        ctx.fill()
    screen(ctx, px0, py0, pw, ph, t, mode, eyes, mouth, look, smear, dim, meter, words, fact, on, blink)
    setc(ctx, '#d6453a', 0.95)   # rubber bands holding the phone on
    ctx.set_line_width(5 * s)
    for k in (-1, 1):
        ctx.move_to(-hw, -100 * s + k * 50 * s)
        ctx.line_to(hw, -100 * s + k * 50 * s)
    ctx.stroke()
    ctx.restore()
    ctx.restore()


# ---------------------------------------------------------------- sets
def _tiles(ctx, x0, y0, x1, y1, size, col, line_col):
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    setc(ctx, col)
    ctx.fill()
    setc(ctx, line_col)
    ctx.set_line_width(2)
    x = x0
    while x <= x1:
        ctx.move_to(x, y0); ctx.line_to(x, y1); x += size
    y = y0
    while y <= y1:
        ctx.move_to(x0, y); ctx.line_to(x1, y); y += size
    ctx.stroke()


def tube_light(ctx, x, y, w, light=1.0, t=0.0):
    ctx.rectangle(x - w / 2 - 20, y - 14, w + 40, 30)
    fill_stroke(ctx, '#e9e6df', 3, LINE)
    ctx.rectangle(x - w / 2, y - 8, w, 18)
    ctx.set_source(lin_grad(0, y - 8, 0, y + 10, [(0, mix('#ffffff', '#9aa0a8', 1 - light)), (1, mix('#e8f4ff', '#7d838c', 1 - light))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(2.5)
    ctx.stroke()
    if light > 0.02:
        ctx.set_source(rad_grad(x, y, 10, w * 0.9, [(0, (0.92, 0.97, 1.0, 0.55 * light)), (1, (0.92, 0.97, 1.0, 0))]))
        ctx.rectangle(x - w * 1.2, y - w * 0.9, w * 2.4, w * 1.8)
        ctx.fill()


def window(ctx, x0, y0, x1, y1, t, tod='morning', bowl=False, sprout=0.0):
    ctx.save()
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    ctx.clip()
    ctx.save()
    sx = (x1 - x0) / 1080
    ctx.translate(x0 + (x1 - x0) / 2 - 540 * 0.5, y0 - 80 * 0.5)
    ctx.scale(0.5, 0.5)
    sky(ctx, t, tod)
    ctx.restore()
    r = random.Random(13)   # the building opposite and the gulmohar tree
    for k in range(4):
        bx = x0 + k * (x1 - x0) / 3.5 + r.uniform(-20, 20)
        ctx.rectangle(bx, y0 + (y1 - y0) * r.uniform(0.35, 0.55), (x1 - x0) / 4, y1 - y0)
        setc(ctx, mix('#d8c6b0' if tod != 'night' else '#2a3050', '#ffffff', r.uniform(0, 0.15)))
        ctx.fill()
    for k in range(7):
        ellipse(ctx, x0 + (x1 - x0) * r.uniform(0.6, 1.0), y0 + (y1 - y0) * r.uniform(0.05, 0.4), 70, 50)
        setc(ctx, mix('#3f8a3a', '#e0482e', 0.55 if k % 3 == 0 else 0.0) if tod != 'night' else '#1d3324')
        ctx.fill()
    ctx.restore()
    # frame + grille
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    setc(ctx, '#f4f0e8')
    ctx.set_line_width(22)
    ctx.stroke()
    setc(ctx, '#3a4a5c')
    ctx.set_line_width(7)
    for k in range(1, 5):
        xx = x0 + k * (x1 - x0) / 5
        ctx.move_to(xx, y0); ctx.line_to(xx, y1)
    ctx.move_to(x0, (y0 + y1) / 2); ctx.line_to(x1, (y0 + y1) / 2)
    ctx.stroke()
    ctx.rectangle(x0 - 30, y1, x1 - x0 + 60, 28)   # sill
    fill_stroke(ctx, '#e8e2d6', 3, LINE)
    if bowl:
        chana_bowl(ctx, x0 + (x1 - x0) * 0.5, y1, 0.8, t, sprout=sprout)


def chana_bowl(ctx, x, y, s=1.0, t=0.0, sprout=0.0, water=1.0, n=22):
    """A steel bowl of soaked chana, (x, y) = bottom of the bowl."""
    lw = 3.4 * s
    ctx.move_to(x - 150 * s, y - 90 * s)
    ctx.curve_to(x - 140 * s, y + 4 * s, x + 140 * s, y + 4 * s, x + 150 * s, y - 90 * s)
    ctx.close_path()
    ctx.set_source(lin_grad(x - 150 * s, 0, x + 150 * s, 0, [(0, '#8e98a4'), (0.3, '#f2f5f8'), (0.6, '#b8c1cb'), (1, '#6f7a87')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    ellipse(ctx, x, y - 90 * s, 150 * s, 26 * s)
    fill_stroke(ctx, '#d9dfe6', lw, LINE)
    ellipse(ctx, x, y - 88 * s, 134 * s, 20 * s)
    setc(ctx, (0.6, 0.78, 0.85, 0.85) if water else (0.75, 0.75, 0.75, 1))
    ctx.fill()
    r = random.Random(8)
    for i in range(n):
        cx = x + r.uniform(-110, 110) * s
        cy = y - 94 * s + r.uniform(-12, 10) * s
        chana(ctx, cx, cy, s * 1.1, r.uniform(-0.6, 0.6), sprout=sprout * r.uniform(0.7, 1.1))


def kitchen(ctx, t, light=1.0, tod='morning', bowl=True, sprout=0.0, poop=0.0, chana_pile=0.0, **kw):
    # wall
    scisets._plaster(ctx, -400, -700, W + 400, 1480, '#cfe3cf', seed=5, blot=0.05)
    _tiles(ctx, -400, 900, W + 400, 1180, 70, '#f3f1ea', (0.7, 0.72, 0.7, 0.6))   # tiled splash-back
    # window over the counter
    window(ctx, 40, 480, 430, 880, t, tod, bowl=bowl, sprout=sprout)
    # utensil shelf with steel plates and a calendar
    ctx.rectangle(500, 760, 220, 16)
    fill_stroke(ctx, '#8a5a32', 3, LINE)
    for k in range(4):
        ellipse(ctx, 530 + k * 54, 725, 26, 34)
        ctx.set_source(rad_grad(522 + k * 54, 712, 2, 36, [(0, '#ffffff'), (0.6, '#c6ced6'), (1, '#7c8794')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(2.5)
        ctx.stroke()
    ctx.rectangle(530, 460, 150, 200)
    fill_stroke(ctx, '#fbf6ea', 3, LINE)
    ctx.rectangle(530, 460, 150, 70)
    setc(ctx, '#e0482e')
    ctx.fill()
    _stext(ctx, 'DEC', 605, 495, 32, (1, 1, 1), 0.95, font='Inter')
    setc(ctx, (0.4, 0.4, 0.4, 0.6))
    for i in range(4):
        for j in range(4):
            ctx.rectangle(545 + i * 34, 548 + j * 26, 20, 14)
    ctx.fill()
    # tube light high on the wall (Chipku's home)
    tube_light(ctx, 700, 300, 340, light, t)
    # counter (left) with gas stove
    ctx.rectangle(-400, 1180, 860, 34)
    ctx.set_source(lin_grad(0, 1180, 0, 1214, [(0, '#4a4f58'), (1, '#2c3038')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.rectangle(-400, 1214, 850, 266)
    setc(ctx, '#e7dcc6')
    ctx.fill()
    for k in range(3):
        ctx.rectangle(-380 + k * 280, 1240, 250, 220)
        fill_stroke(ctx, '#d9c9a6', 3, LINE)
        ellipse(ctx, -380 + k * 280 + 225, 1350, 7, 7)
        fill_stroke(ctx, '#8a8f98', 2, LINE)
    ctx.rectangle(80, 1130, 260, 50)
    fill_stroke(ctx, '#2b2d33', 3, LINE)
    for k in (0, 1):
        ellipse(ctx, 150 + k * 120, 1128, 44, 10)
        fill_stroke(ctx, '#45484f', 2.5, LINE)
    if chana_pile > 0.01:
        r = random.Random(3)
        for i in range(int(14 * chana_pile)):
            chana(ctx, 380 + r.uniform(-50, 50), 1172 + r.uniform(-8, 6), 1.0, r.uniform(0, 6.28))
    # fridge (right)
    fx0, fx1, fy0, fy1 = 760, 1160, 640, 1560
    ctx.rectangle(fx0, fy0, fx1 - fx0, fy1 - fy0)
    ctx.set_source(lin_grad(fx0, 0, fx1, 0, [(0, '#f6f7f8'), (0.6, '#e3e7ea'), (1, '#b8bec4')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.move_to(fx0, fy0 + 300); ctx.line_to(fx1, fy0 + 300)
    ctx.stroke()
    for yy in (fy0 + 120, fy0 + 380):
        ctx.rectangle(fx0 + 30, yy, 18, 140)
        fill_stroke(ctx, '#9aa2ab', 3, LINE)
    for i, c in enumerate(('#e0482e', '#f4c430', '#3e8fd6')):   # magnets
        ellipse(ctx, fx0 + 120 + i * 70, fy0 + 60, 16, 16)
        fill_stroke(ctx, c, 2.5, LINE)
    ctx.save()   # a child's drawing of a robot stuck on the door
    ctx.translate(fx0 + 200, fy0 + 520)
    ctx.rotate(0.05)
    ctx.rectangle(-80, -100, 160, 200)
    fill_stroke(ctx, '#fffdf6', 3, LINE)
    setc(ctx, (0.25, 0.35, 0.8, 0.8))
    ctx.set_line_width(4)
    ctx.rectangle(-40, -10, 80, 70); ctx.rectangle(-30, -60, 60, 46)
    ctx.move_to(-40, 60); ctx.arc(-25, 70, 10, 0, 6.28)
    ctx.move_to(35, 70); ctx.arc(25, 70, 10, 0, 6.28)
    ctx.stroke()
    ctx.restore()
    # floor
    ctx.rectangle(-400, 1480, W + 800, H)
    setc(ctx, '#d9c8a8')
    ctx.fill()
    setc(ctx, (0.55, 0.45, 0.32, 0.35))
    ctx.set_line_width(3)
    for k in range(-8, 9):
        ctx.move_to(540 + k * 60, 1480); ctx.line_to(540 + k * 220, H + 300)
    for y in (1540, 1630, 1760, 1940):
        ctx.move_to(-400, y); ctx.line_to(W + 400, y)
    ctx.stroke()
    ctx.rectangle(-400, 1470, W + 800, 14)   # skirting
    setc(ctx, '#b8a07a')
    ctx.fill()
    if poop > 0.01:   # behind the fridge: tiny dark droppings with white tips
        for i, (px, py) in enumerate(((740, 1540), (722, 1552), (748, 1556))):
            ellipse(ctx, px, py, 9, 5)
            setc(ctx, (0.2, 0.14, 0.1, poop))
            ctx.fill()
            ellipse(ctx, px + 7, py - 1, 3, 2.5)
            setc(ctx, (1, 1, 1, poop))
            ctx.fill()


def kitchen_front(ctx, t, light=1.0, **kw):
    if light < 0.98:   # lights off: everything darker and cooler
        ctx.save()
        ctx.identity_matrix()
        ctx.rectangle(0, 0, W, H)
        setc(ctx, (0.04, 0.06, 0.16, 0.62 * (1 - light)))
        ctx.fill()
        ctx.restore()


def sill(ctx, t, day=1.0, sprout=0.0, **kw):
    """Close-up of the windowsill: the chana bowl in front of the window. day 0 = night .. 1 = morning."""
    ctx.save()
    ctx.rectangle(-400, -700, W + 800, 1700)
    ctx.clip()
    ctx.save()
    ctx.translate(540, 200)
    ctx.scale(1.4, 1.4)
    ctx.translate(-540, -400)
    sky(ctx, t, 'night')
    if day > 0.01:
        ctx.push_group()
        sky(ctx, t, 'morning')
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(day)
    ctx.restore()
    ctx.restore()
    # gulmohar branches outside
    r = random.Random(4)
    for k in range(10):
        ellipse(ctx, r.uniform(-50, 1130), r.uniform(-200, 500), r.uniform(80, 140), r.uniform(50, 90))
        setc(ctx, mix(mix('#1d3324', '#3f8a3a', day), '#e0482e', 0.5 if k % 3 == 0 else 0))
        ctx.fill()
    # grille
    setc(ctx, '#2f3b4a')
    ctx.set_line_width(16)
    for k in range(1, 4):
        ctx.move_to(k * 270, -700); ctx.line_to(k * 270, 1000)
    ctx.move_to(-400, 380); ctx.line_to(W + 400, 380)
    ctx.stroke()
    # wall below + sill
    scisets._plaster(ctx, -400, 1000, W + 400, H + 400, '#cfe3cf', seed=6)
    ctx.rectangle(-400, 1000, W + 800, 90)
    ctx.set_source(lin_grad(0, 1000, 0, 1090, [(0, '#f1ece2'), (1, '#cfc7b8')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    chana_bowl(ctx, 540, 1040, 2.6, t, sprout=sprout)
    ctx.rectangle(-400, -700, W + 800, H + 1400)   # light of the hour
    setc(ctx, (0.05, 0.08, 0.25, 0.45 * (1 - day)))
    ctx.fill()


def screen_set(ctx, t, mode='eyes', eyes='normal', mouth_char=None, meter=None, words=0.0, smear=0.0, dim=0.0,
               look=(0, 0), fact='', checks=None, big=None, wonder=None, **kw):
    """Dabba's face filling the frame: the phone on his steel tiffin head."""
    ctx.rectangle(-400, -700, W + 800, H + 1400)
    ctx.set_source(lin_grad(-400, 0, W + 400, 0, [(0, '#8f99a6'), (0.3, '#eef2f6'), (0.55, '#c4ccd5'), (1, '#6f7a88')]))
    ctx.fill()
    setc(ctx, (0, 0, 0, 0.25))
    for y in (180, 1740):
        ctx.rectangle(-400, y, W + 800, 30)
    ctx.fill()
    pw, ph = 980, 620
    x0, y0 = 50, 650
    ctx.rectangle(x0 - 30, y0 - 30, pw + 60, ph + 60)
    fill_stroke(ctx, '#1b1d22', 8, LINE)
    ctx.set_source(rad_grad(540, 960, 50, 760, [(0, (0.4, 0.9, 1.0, 0.18 * (1 - dim))), (1, (0.4, 0.9, 1.0, 0))]))
    ctx.paint()
    m = kw.get('mouth', 0.0)
    screen(ctx, x0, y0, pw, ph, t, mode, eyes, m, look, smear, dim, meter, words, fact,
           checks=checks, big=big, wonder=wonder)
    setc(ctx, '#d6453a', 0.95)
    ctx.set_line_width(22)
    for k in (-1, 1):
        ctx.move_to(-400, 960 + k * 270)
        ctx.line_to(W + 400, 960 + k * 270)
    ctx.stroke()


def diary(ctx, t, k=1.0, text=(), doodles=0.0, doodle='alive', **kw):
    """Mili's Kyun Diary open on the kitchen counter, handwriting appearing as k goes 0..1."""
    ctx.rectangle(-400, -700, W + 800, H + 1400)
    ctx.set_source(lin_grad(0, 0, 0, H, [(0, '#3c4049'), (1, '#2a2d34')]))
    ctx.fill()
    ctx.save()
    ctx.translate(540, 1010)
    ctx.rotate(-0.04)
    ctx.rectangle(-470, -560, 940, 1120)   # cover peeking behind
    fill_stroke(ctx, '#e2574c', 6, LINE)
    ctx.rectangle(-440, -530, 880, 1060)   # page
    ctx.set_source(lin_grad(-440, 0, 440, 0, [(0, '#f3ead2'), (0.1, '#fffaf0'), (1, '#f6eedb')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    setc(ctx, (0.45, 0.6, 0.85, 0.45))
    ctx.set_line_width(2)
    for i in range(16):
        ctx.move_to(-440, -400 + i * 62); ctx.line_to(440, -400 + i * 62)
    ctx.stroke()
    ctx.move_to(-340, -530); ctx.line_to(-340, 530)
    setc(ctx, (0.9, 0.4, 0.4, 0.6))
    ctx.stroke()
    _stext(ctx, 'KYUN DIARY', 40, -460, 58, (0.85, 0.3, 0.26), 1.0, font='Yatra One', bold=False)
    total = sum(len(l) for l in text) or 1
    shown = k * total
    y = -330
    for ln in text:
        n = int(max(0, min(len(ln), shown)))
        shown -= len(ln)
        if n:
            _stext(ctx, ln[:n], -310, y, 54, (0.12, 0.22, 0.6), 1.0, font='Kalam', anchor='l')
        y += 124
    if doodles > 0.01 and doodle != 'alive':   # episodes 2-10 draw their own (extras.DOODLES)
        from . import extras
        extras.DOODLES[doodle](ctx, doodles)
    elif doodles > 0.01:   # a cat (alive) and a car (not alive), in pencil
        a = doodles
        setc(ctx, (0.2, 0.2, 0.25, 0.85 * a))
        ctx.set_line_width(6)
        cx, cy = -120, 300
        ctx.arc(cx, cy, 70, 0, 6.28)
        ctx.move_to(cx - 55, cy - 40); ctx.line_to(cx - 50, cy - 110); ctx.line_to(cx - 15, cy - 68)
        ctx.move_to(cx + 55, cy - 40); ctx.line_to(cx + 50, cy - 110); ctx.line_to(cx + 15, cy - 68)
        ctx.stroke()
        for sx in (-1, 1):
            ellipse(ctx, cx + sx * 24, cy - 10, 7, 9)
            ctx.fill()
        cx = 220
        ctx.rectangle(cx - 120, cy - 10, 240, 70)
        ctx.move_to(cx - 70, cy - 10); ctx.line_to(cx - 40, cy - 60); ctx.line_to(cx + 50, cy - 60); ctx.line_to(cx + 80, cy - 10)
        ctx.stroke()
        for sx in (-1, 1):
            ctx.arc(cx + sx * 70, cy + 64, 26, 0, 6.28)
            ctx.stroke()
        _stext(ctx, 'alive', -120, 420, 50, (0.15, 0.55, 0.25), a, font='Kalam')
        _stext(ctx, 'not alive?', 220, 420, 50, (0.75, 0.2, 0.2), a, font='Kalam')
        _stext(ctx, 'KYUN?', 60, 300, 70, (0.85, 0.3, 0.26), a, font='Yatra One', bold=False)
    ctx.restore()


def terrace(ctx, t, tod='sunset', board=1.0, **kw):
    """Gulmohar Society's terrace at sunset, with the Wonder Corner chalk wall."""
    sky(ctx, t, tod)
    r = random.Random(8)
    x = -300
    while x < W + 300:   # far rooftops
        w = r.uniform(120, 260)
        h = r.uniform(200, 480)
        ctx.rectangle(x, 1250 - h, w, h + 400)
        setc(ctx, mix('#6a4a6a', '#e99a78', r.uniform(0.0, 0.35)))
        ctx.fill()
        for k in range(3):
            ctx.rectangle(x + 20 + k * 40, 1250 - h + 40, 22, 30)
            setc(ctx, (1, 0.85, 0.5, 0.6 if r.random() < 0.5 else 0.1))
            ctx.fill()
        x += w + 10
    # gulmohar tree in bloom, left
    for k in range(18):
        ellipse(ctx, r.uniform(-250, 260), r.uniform(700, 1150), r.uniform(70, 130), r.uniform(45, 80))
        setc(ctx, mix('#d9402a', '#f08a3a', r.random()) if k % 2 else '#3f7a3a')
        ctx.fill()
    # parapet + floor
    ctx.rectangle(-300, 1250, W + 600, 160)
    ctx.set_source(lin_grad(0, 1250, 0, 1410, [(0, '#e0b08a'), (1, '#b88460')]))
    ctx.fill()
    ctx.rectangle(-300, 1410, W + 600, H)
    ctx.set_source(lin_grad(0, 1410, 0, H, [(0, '#a07c66'), (1, '#c89e7e')]))
    ctx.fill()
    # Wonder Corner: a painted black wall panel with a sign and chalk drawings
    if board > 0.01:
        ctx.rectangle(560, 640, 520, 620)
        fill_stroke(ctx, '#e9d6b8', 5, LINE)
        ctx.rectangle(590, 760, 460, 470)
        ctx.set_source(rad_grad(820, 990, 40, 330, [(0, '#2f4f46'), (1, '#1d332d')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(5)
        ctx.stroke()
        _stext(ctx, 'WONDER CORNER', 820, 700, 42, (0.85, 0.3, 0.26), 1.0, font='Yatra One', bold=False)
        setc(ctx, (0.96, 0.95, 0.9, 0.75))
        ctx.set_line_width(5)
        ctx.arc(700, 870, 40, 0, 6.28)   # sun
        for k in range(8):
            a = k * 0.785
            ctx.move_to(700 + math.cos(a) * 52, 870 + math.sin(a) * 52)
            ctx.line_to(700 + math.cos(a) * 72, 870 + math.sin(a) * 72)
        ctx.stroke()
        _stext(ctx, 'Kyun?', 900, 880, 54, (0.97, 0.85, 0.45), 0.9, font='Kalam')
        ctx.move_to(660, 1150); ctx.curve_to(700, 1050, 760, 1050, 800, 1150)   # a sprout
        ctx.move_to(730, 1150); ctx.line_to(730, 1060)
        setc(ctx, (0.5, 0.9, 0.55, 0.8))
        ctx.stroke()
    # plant pots along the parapet
    for i, px in enumerate((90, 220, 340)):
        poly(ctx, [(px - 46, 1250), (px + 46, 1250), (px + 34, 1340), (px - 34, 1340)])
        fill_stroke(ctx, '#c4623a', 4, LINE)
        for k in range(5):
            ellipse(ctx, px + (k - 2) * 18, 1218 - abs(k - 2) * -6 - 20, 22, 34)
            setc(ctx, '#4f9a44' if (i + k) % 2 else '#3c7d35')
            ctx.fill()
    from .sets import pigeon
    pigeon(ctx, 480, 1252, 1.5, t)   # Pinky the pigeon


scisets.SETS.update(kitchen=(kitchen, kitchen_front), sill=(sill, None), screen=(screen_set, None),
                    diary=(diary, None), terrace=(terrace, None))
PROPS['chana_bowl'] = lambda ctx, x, y, sc, t=0.0, sprout=0.0: chana_bowl(ctx, x, y, sc, t, sprout=sprout)
PROPS['laddoo'] = lambda ctx, x, y, sc, t=0.0: laddoo(ctx, x, y, sc)
