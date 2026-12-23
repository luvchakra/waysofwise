"""The Ways of Money (2026-12-15): Kamal Vihar colony.

People (drawn by people.person): Ira (10), Monty (7, towel cape), Mumma, Kulfi Bhaiya, Gopal Bhaiya,
and the villagers inside Chavanni's glow.
Drawn here: Chavanni, a retired 25-paise steel coin with a dent and a rhino on her back; Dheeru, the slow
snail who lives in the balcony tulsi pot; the things people hold; and the sets: the Sunday haat with the
red kulfi cart, the fridge whiteboard (PAISE KI PAHELI), the children's room with Nani's gullak and the
balcony, and Chavanni's glow (barter village, the cow at the shoemaker's, cowries to rupees, Money Words).

Importing this module registers everything: people in people.PEOPLE, things in hands in people.HOLDS,
sets in scisets.SETS and props in sets.PROPS.
"""
import math, random
import cairo
from .art import setc, mix, ellipse, fill_stroke, rad_grad, lin_grad, poly
from .sets import smooth, lerp, sky, PROPS
from . import people, scisets
from .people import LINE
from .kirana import _text, _rr, _sack, _star

W, H = 1080, 1920

# ---------------------------------------------------------------- the people
IRA = dict(name='ira', height=700, head=118, shoulder=72, hip=60, leg=245, kid=True,
           skin='#b67a4f', skin_shade='#925c36', skin_light='#d69b6e', blush='#df6f5c',
           hair='#1d130e', hair_light='#4c3426', style='ponytail', ribbon='#f6c625',
           top='#f2c12e', top_shade='#d29b14', top_print='#fff2b8', top_len=0.72, sleeve='half',
           bottom='#3f5f91', bottom_shade='#2d4670', shoe='#f4f1ea', shoe2='#e0533c',
           iris='#3c2313', lashes=True, eye_size=1.18, brow='#1d130e')
MONTY = dict(name='monty', height=560, head=118, shoulder=60, hip=52, leg=175, kid=True, belly=0.15,
             skin='#c0835a', skin_shade='#9a633c', skin_light='#dfa67b', blush='#e66f5a',
             hair='#1a110c', hair_light='#44302a', style='curly', cape='#2f8fdc', cape2='#ffffff',
             top='#e8513a', top_shade='#bf3a27', top_print='#e8513a', top_len=0.0, sleeve='half',
             bottom='#2f3d52', bottom_shade='#1f2a3a', shoe='#f6c625', shoe2='#2f8fdc',
             iris='#3a2210', lashes=False, eye_size=1.3, brow='#1a110c')
MUMMA = dict(name='mumma', height=770, head=106, shoulder=82, hip=92, leg=0, saree=True,
             skin='#b47a50', skin_shade='#8f5b35', skin_light='#d39c72', blush='#cf6a58',
             hair='#1f1410', hair_light='#4d3428', style='bun', bindi=True,
             top='#e07a3f', top_shade='#b85d27', top_print='#e07a3f', sleeve='elbow',
             saree_col='#2a8f86', saree_shade='#1f6d66', border='#f2a65a', border2='#c0392b',
             iris='#3a2414', lashes=True, eye_size=1.0, brow='#1f1410')
KULFI = dict(name='kulfi', height=810, head=112, shoulder=100, hip=88, leg=245,
             skin='#a96d43', skin_shade='#85502c', skin_light='#c98c60', blush='#c9634e',
             hair='#18100c', hair_light='#3e2e26', style='short', mustache=True,
             top='#f3efe4', top_shade='#d6cfbd', top_print='#f3efe4', top_len=0.55, sleeve='full',
             bottom='#e9e2cf', bottom_shade='#c9bfa6', shoe='#6a4426', shoe2='#6a4426',
             iris='#3a2210', lashes=False, eye_size=1.05, brow='#18100c')
GOPAL = dict(name='gopal', height=800, head=114, shoulder=108, hip=100, leg=240, belly=0.7,
             skin='#9a6238', skin_shade='#784826', skin_light='#ba8056', blush='#bf5f48',
             hair='#2a2420', hair_light='#5a5048', style='bald', mustache=True,
             top='#e8a33a', top_shade='#c4821f', top_print='#a85a18', check=True, top_len=0.0, sleeve='half',
             bottom='#5d6b48', bottom_shade='#46523a', shoe='#3a2418', shoe2='#3a2418',
             iris='#3e2412', lashes=False, eye_size=1.1, brow='#2a2420')
# villagers in Chavanni's glow
_V = dict(height=760, head=108, shoulder=92, hip=84, leg=235, skin='#9c6237', skin_shade='#7a4a28',
          skin_light='#bb8054', blush='#c0604a', hair='#1b120d', hair_light='#463228', iris='#3a2210',
          lashes=False, eye_size=1.05, brow='#1b120d', shoe='#6a4426', shoe2='#6a4426', sleeve='half')
FARMER = dict(_V, name='farmer', style='short', mustache=True, top='#f2ead6', top_shade='#d4c8aa', top_print='#f2ead6',
              top_len=0.5, bottom='#f7f2e2', bottom_shade='#d9d0b8')
POTTER = dict(_V, name='potter', style='bald', mustache=True, top='#c75b39', top_shade='#9f4426', top_print='#c75b39',
              top_len=0.0, bottom='#e9dfc7', bottom_shade='#cbbf9f', belly=0.4)
WEAVER = dict(_V, name='weaver', height=730, shoulder=80, hip=88, leg=0, saree=True, style='bun', bindi=True,
              top='#7a4fb0', top_shade='#5c3a8a', top_print='#7a4fb0', sleeve='elbow', lashes=True,
              saree_col='#e8b23a', saree_shade='#c4901f', border='#7a4fb0', border2='#c0392b')
COWMAN = dict(_V, name='cowman', style='short', mustache=False, top='#5d8fc4', top_shade='#46729f', top_print='#5d8fc4',
              top_len=0.55, sleeve='full', bottom='#efe7d2', bottom_shade='#d0c6ac')
COBBLER = dict(_V, name='cobbler', style='bald', mustache=True, top='#8a6a4a', top_shade='#6b5036', top_print='#8a6a4a',
               top_len=0.0, bottom='#3d3a36', bottom_shade='#2a2826', glasses=True)
people.PEOPLE.update(ira=IRA, monty=MONTY, mumma=MUMMA, kulfi=KULFI, gopal=GOPAL)
people.ARMS.update({
    'hold_up': ((0.12, 0.08), (2.05, -0.15)),
    'offer': ((0.12, 0.08), (1.25, -0.35)),
    'write': ((0.12, 0.08), (2.45, -0.35)),
    'both_up': ((1.8, -0.5), (1.8, -0.5)),
    'clap': ((0.55, -1.45), (0.55, -1.45)),
    'coin_up': ((0.12, 0.08), (2.7, -0.2)),
})

STEEL = ('#f4f7fa', '#c9d1d9', '#9aa5b1', '#dfe5eb')
EDGE = '#7d8792'


# ---------------------------------------------------------------- Chavanni, the retired 25-paise coin
_HANDS = {   # (left (dx, dy), right (dx, dy)) in coin radii, from the middle of the coin
    'down': ((-1.3, 0.6), (1.3, 0.6)),
    'up': ((-1.35, -0.9), (1.35, -0.9)),
    'hips': ((-1.18, 0.15), (1.18, 0.15)),
    'point_r': ((-1.3, 0.6), (1.7, -0.2)),
    'point_l': ((-1.7, -0.2), (1.3, 0.6)),
    'point_up': ((-1.3, 0.6), (1.35, -1.3)),
    'wave': ((-1.3, 0.6), (1.5, -0.95)),
    'shrug': ((-1.55, -0.25), (1.55, -0.25)),
    'present': ((-1.65, 0.1), (1.65, 0.1)),
    'chin': ((-1.3, 0.6), (0.6, 1.0)),
    'cover': ((-0.42, -0.1), (0.42, -0.1)),
}


def _rhino(ctx, x, y, s, a=1.0, col='#6e7884'):
    """The Indian rhinoceros on the back of a 25-paise coin, as a raised outline."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(-46, 10)
    ctx.curve_to(-50, -10, -36, -26, -12, -26)   # back
    ctx.curve_to(4, -34, 18, -26, 26, -18)
    ctx.curve_to(34, -20, 40, -14, 44, -6)       # head
    ctx.line_to(52, -18)                          # horn
    ctx.line_to(50, -2)
    ctx.curve_to(52, 4, 44, 10, 36, 8)
    ctx.line_to(32, 16)
    ctx.line_to(26, 16)
    ctx.line_to(24, 8)
    ctx.curve_to(10, 12, -10, 12, -26, 10)
    ctx.line_to(-28, 18)
    ctx.line_to(-36, 18)
    ctx.line_to(-38, 10)
    ctx.close_path()
    ctx.restore()
    setc(ctx, col, 0.55 * a)
    ctx.fill_preserve()
    setc(ctx, mix(col, '#3a4048', 0.4), 0.8 * a)
    ctx.set_line_width(2.4 * s)
    ctx.stroke()
    for dx in (-18, 2):   # skin folds
        ctx.move_to(x + dx * s, y - 22 * s)
        ctx.curve_to(x + (dx + 4) * s, y - 10 * s, x + (dx + 2) * s, y, x + (dx + 6) * s, y + 8 * s)
        ctx.stroke()


def coin(ctx, x, y, s, t=0.0, mouth=0.0, eye_open=1.0, look=(0, 0), smile=0.5, brows=0.0, arms='down', spin=0.0,
         glow=0.0, alpha=1.0, roll=0.0, bob=1.0, frown=0.0, wave=0.0, hands=True, sparkle=0.0, tilt=0.0, shake=0.0, dx=0.0, dy=0.0):
    """Chavanni: a small silvery steel coin, dented at the top right, with big eyes. (x, y) = middle of the coin.
    spin: turns of a flip (0.5 shows her back, with the rhino). roll: turn in the plane (radians), for rolling.
    glow (0..1): a silvery halo, for when she spins up a picture."""
    if alpha <= 0.01:
        return
    r = 80 * s
    lw = 3.6 * s
    x, y = x + dx, y + dy
    y += math.sin(t * 2.0) * 7 * s * bob
    x += math.sin(t * 40) * 4 * s * shake
    sx = math.cos(spin * 2 * math.pi)
    back = sx < 0
    w = max(0.06, abs(sx))
    ctx.push_group()
    if glow > 0.01:
        ctx.set_source(rad_grad(x, y, r * 0.5, r * 3.2, [(0, (0.86, 0.93, 1.0, 0.55 * glow)), (1, (0.7, 0.85, 1.0, 0))]))
        ctx.arc(x, y, r * 3.2, 0, 6.29)
        ctx.fill()
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(roll + tilt + 0.05 * math.sin(t * 1.4) * bob)
    # edge: the thickness shows while she is side-on
    ew = (1 - w) * 13 * s + 5 * s
    ctx.save()
    ctx.scale(w, 1)
    ellipse(ctx, ew / max(w, 0.2), 0, r, r)
    ctx.restore()
    setc(ctx, EDGE)
    ctx.fill()
    ctx.save()
    ctx.scale(w, 1)
    ellipse(ctx, 0, 0, r, r)
    ctx.restore()
    ctx.set_source(lin_grad(-r, -r, r, r, [(0, STEEL[0]), (0.4, STEEL[1]), (0.75, STEEL[2]), (1, STEEL[3])]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    ctx.save()
    ctx.scale(w, 1)
    ellipse(ctx, 0, 0, r * 0.86, r * 0.86)   # raised rim
    ctx.restore()
    setc(ctx, (0.45, 0.5, 0.56, 0.55))
    ctx.set_line_width(2.2 * s)
    ctx.stroke()
    # the dent, top right
    ctx.save()
    ctx.scale(w, 1)
    da = -0.75
    dx, dy = math.cos(da) * r * 0.93, math.sin(da) * r * 0.93
    ellipse(ctx, dx, dy, 13 * s, 8 * s)
    setc(ctx, (0.35, 0.4, 0.46, 0.5))
    ctx.fill()
    ctx.restore()
    # shine
    ctx.save()
    ctx.scale(w, 1)
    setc(ctx, (1, 1, 1, 0.7))
    ctx.set_line_width(6 * s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.arc(0, 0, r * 0.72, 3.5, 4.3)
    ctx.stroke()
    ctx.restore()
    if back:
        ctx.save()
        ctx.scale(w, 1)
        _rhino(ctx, -4 * s, -6 * s, 1.15 * s)
        _text(ctx, '25', 0, 46 * s, 26 * s, '#5d6772', 0.8, font='Inter', bold=True)
        ctx.restore()
    elif w > 0.25:
        ctx.save()
        ctx.scale(w, 1)
        lx, ly = look
        for side in (-1, 1):
            ex, ey = side * 22 * s, -12 * s
            eo = max(0.06, eye_open)
            ellipse(ctx, ex, ey, 17 * s, 21 * s * eo)
            fill_stroke(ctx, '#ffffff', lw * 0.7, LINE)
            if eo > 0.2:
                ellipse(ctx, ex + lx * 6 * s, ey + ly * 6 * s, 10 * s, 12 * s * min(1, eo))
                setc(ctx, '#23324a')
                ctx.fill()
                ellipse(ctx, ex + lx * 6 * s - 3.5 * s, ey + ly * 6 * s - 4.5 * s, 3.4 * s, 3.4 * s)
                setc(ctx, '#ffffff')
                ctx.fill()
                # lashes: two little flicks
                for k in (0, 1):
                    a0 = -2.0 + k * 0.45 if side < 0 else -1.14 - k * 0.45
                    px, py = ex + math.cos(a0) * 17 * s, ey + math.sin(a0) * 21 * s * eo
                    ctx.move_to(px, py)
                    ctx.line_to(px + math.cos(a0) * 7 * s, py + math.sin(a0) * 7 * s)
                    setc(ctx, LINE)
                    ctx.set_line_width(2.6 * s)
                    ctx.stroke()
            bx, by = ex, ey - 30 * s - max(0, brows) * 4 * s
            ctx.save()
            ctx.translate(bx, by)
            ctx.rotate(side * (-brows) * 0.35)
            ctx.move_to(-12 * s, 0)
            ctx.curve_to(-4 * s, -4 * s, 4 * s, -4 * s, 12 * s, 0)
            ctx.restore()
            setc(ctx, '#55606c')
            ctx.set_line_width(5 * s)
            ctx.stroke()
        my = 30 * s
        sm = smile * (1 - frown) - frown * 0.9
        if mouth > 0.08:
            ellipse(ctx, 0, my + 2 * s, (10 + 4 * max(sm, 0)) * s, (4 + 12 * mouth) * s)
            fill_stroke(ctx, '#6e2a20', lw * 0.6, LINE)
            ellipse(ctx, 0, my + (5 + 5 * mouth) * s, 6 * s, 3 * s * mouth)
            setc(ctx, '#e36a5a')
            ctx.fill()
        else:
            ctx.move_to(-14 * s, my - sm * 3 * s)
            ctx.curve_to(-6 * s, my + sm * 9 * s, 6 * s, my + sm * 9 * s, 14 * s, my - sm * 3 * s)
            setc(ctx, '#6e2a20')
            ctx.set_line_width(4 * s)
            ctx.stroke()
        for side in (-1, 1):
            ellipse(ctx, side * 38 * s, 14 * s, 8 * s, 5 * s)
            setc(ctx, (1, 0.55, 0.5, 0.35))
            ctx.fill()
        _text(ctx, '25', 0, 58 * s, 15 * s, '#6c7682', 0.75, font='Inter', bold=True)
        ctx.restore()
    ctx.restore()
    if hands:
        hp = _HANDS.get(arms, _HANDS['down']) if isinstance(arms, str) else arms
        for k, (hx0, hy0) in enumerate(hp):
            hx, hy = x + hx0 * r, y + hy0 * r
            if k == 1 and wave:
                hx += math.sin(t * 9) * 10 * s * wave
                hy += math.cos(t * 9) * 6 * s * wave
            hy += math.sin(t * 2.6 + k) * 4 * s
            ellipse(ctx, hx, hy, 15 * s, 15 * s)
            ctx.set_source(rad_grad(hx - 4 * s, hy - 5 * s, 1, 17 * s, [(0, STEEL[0]), (1, STEEL[2])]))
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(lw * 0.8)
            ctx.stroke()
    if sparkle > 0.01:
        for k in range(4):
            a = t * 0.7 + k * 1.57
            rr = 1.55 + 0.12 * math.sin(t * 1.7 + k)
            tw = 0.5 + 0.5 * math.sin(t * 4 + k * 2.1)
            _star(ctx, x + math.cos(a) * r * rr, y + math.sin(a) * r * rr, (7 + 7 * tw) * s, 0.85 * tw * sparkle)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(alpha)


# ---------------------------------------------------------------- Dheeru, the slow snail
SN = dict(shell='#a8642e', shell2='#d9914a', shell_dark='#6e3c18', body='#d9c7a2', body_shade='#b5a07a')


def snail(ctx, x, y, s, t=0.0, mouth=0.0, eye_open=1.0, look=(0, 0), smile=0.4, brows=0.0, out=1.0, face=1,
          alpha=1.0, lids=0.45):
    """Dheeru: a small brown snail with sleepy eyes. (x, y) = the ground under his shell. out (0..1): how far his
    head is out of the shell. lids: how heavy his eyelids are (he is never in a hurry)."""
    if alpha <= 0.01:
        return
    lw = 3.2 * s
    o = smooth(max(0.0, min(1.0, out)))
    ctx.push_group()
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(face, 1)
    # foot along the ground
    fx = 40 * s + 70 * s * o
    ctx.move_to(-70 * s, 0)
    ctx.curve_to(-70 * s, -18 * s, fx - 20 * s, -26 * s, fx, -16 * s)
    ctx.curve_to(fx + 12 * s, -8 * s, fx + 8 * s, 0, fx - 6 * s, 0)
    ctx.close_path()
    ctx.set_source(lin_grad(0, -26 * s, 0, 0, [(0, SN['body']), (1, SN['body_shade'])]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    # neck and head, rising slowly
    hx, hy = 34 * s + 56 * s * o, -30 * s - 52 * s * o
    sway = math.sin(t * 0.8) * 4 * s
    if o > 0.02:
        ctx.move_to(24 * s, -14 * s)
        ctx.curve_to(40 * s, -40 * s * o, hx - 26 * s, hy + 30 * s, hx - 22 * s + sway, hy + 4 * s)
        ctx.line_to(hx + 24 * s + sway, hy + 6 * s)
        ctx.curve_to(hx + 22 * s, hy + 36 * s, 70 * s, -10 * s, fx - 10 * s, -14 * s)
        ctx.close_path()
        ctx.set_source(lin_grad(0, hy, 0, 0, [(0, SN['body']), (1, SN['body_shade'])]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(lw)
        ctx.stroke()
        ellipse(ctx, hx + sway, hy, 28 * s, 24 * s)
        fill_stroke(ctx, SN['body'], lw, LINE)
        # eye stalks
        for k, side in enumerate((-1, 1)):
            ang = -1.57 + side * 0.32 + math.sin(t * 0.6 + k * 1.3) * 0.08
            ln = (30 + 16 * o) * s
            bx, by = hx + sway + side * 8 * s, hy - 18 * s
            ex, ey = bx + math.cos(ang) * ln, by + math.sin(ang) * ln
            ctx.move_to(bx, by)
            ctx.line_to(ex, ey)
            setc(ctx, LINE)
            ctx.set_line_width(9 * s)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
            setc(ctx, SN['body'])
            ctx.set_line_width(5 * s)
            ctx.stroke()
            er = 12 * s
            ellipse(ctx, ex, ey, er, er)
            fill_stroke(ctx, '#ffffff', lw * 0.7, LINE)
            lx, ly = look
            ellipse(ctx, ex + lx * 3 * s, ey + ly * 3 * s + 1.5 * s, 6 * s, 6 * s)
            setc(ctx, '#2a1a10')
            ctx.fill()
            # heavy lids
            lid = min(1.0, lids + (1 - eye_open) * 0.9)
            if lid > 0.02:
                ctx.save()
                ellipse(ctx, ex, ey, er, er)
                ctx.clip()
                ctx.rectangle(ex - er - 2, ey - er - 2, 2 * er + 4, (2 * er + 2) * lid)
                setc(ctx, SN['body_shade'])
                ctx.fill()
                ctx.restore()
                ctx.move_to(ex - er, ey - er + 2 * er * lid)
                ctx.line_to(ex + er, ey - er + 2 * er * lid)
                setc(ctx, LINE)
                ctx.set_line_width(2.4 * s)
                ctx.stroke()
            if brows:
                ctx.move_to(ex - 10 * s, ey - 18 * s - brows * 3 * s)
                ctx.line_to(ex + 10 * s, ey - 18 * s + side * brows * 3 * s)
                setc(ctx, LINE)
                ctx.set_line_width(3 * s)
                ctx.stroke()
        mx, my = hx + sway + 10 * s, hy + 8 * s
        if mouth > 0.08:
            ellipse(ctx, mx, my, 7 * s, (2 + 6 * mouth) * s)
            fill_stroke(ctx, '#6a2c1c', lw * 0.6, LINE)
        else:
            ctx.move_to(mx - 9 * s, my - smile * 2 * s)
            ctx.curve_to(mx - 3 * s, my + smile * 6 * s, mx + 3 * s, my + smile * 6 * s, mx + 9 * s, my - smile * 2 * s)
            setc(ctx, '#6a2c1c')
            ctx.set_line_width(3 * s)
            ctx.stroke()
    # shell, on top of everything
    cx, cy, R = -14 * s, -62 * s, 56 * s
    ellipse(ctx, cx, cy, R, R * 0.95)
    ctx.set_source(rad_grad(cx - 18 * s, cy - 20 * s, 4, R * 1.2, [(0, SN['shell2']), (0.7, SN['shell']), (1, SN['shell_dark'])]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    pts = []
    for i in range(70):
        a = i * 0.16
        rr = R * 0.86 * (1 - i / 78)
        pts.append((cx + math.cos(a + 1.2) * rr * 0.9, cy + math.sin(a + 1.2) * rr * 0.86))
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    setc(ctx, SN['shell_dark'])
    ctx.set_line_width(4 * s)
    ctx.stroke()
    setc(ctx, (1, 1, 1, 0.35))
    ctx.set_line_width(5 * s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.arc(cx, cy, R * 0.75, 3.6, 4.4)
    ctx.stroke()
    ctx.restore()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(alpha)


# ---------------------------------------------------------------- small things
def toy_car(ctx, x, y, s=1.0, lw=None, t=0.0):
    """Monty's red toy car with real wheels. (x, y) = the middle of its roof."""
    lw = lw or 3.6 * s
    ctx.move_to(x - 70 * s, y + 52 * s)
    ctx.line_to(x - 70 * s, y + 30 * s)
    ctx.curve_to(x - 64 * s, y + 18 * s, x - 50 * s, y + 18 * s, x - 34 * s, y + 18 * s)
    ctx.line_to(x - 22 * s, y - 6 * s)
    ctx.line_to(x + 26 * s, y - 6 * s)
    ctx.line_to(x + 42 * s, y + 18 * s)
    ctx.curve_to(x + 60 * s, y + 18 * s, x + 72 * s, y + 24 * s, x + 72 * s, y + 38 * s)
    ctx.line_to(x + 72 * s, y + 52 * s)
    ctx.close_path()
    ctx.set_source(lin_grad(0, y - 6 * s, 0, y + 52 * s, [(0, '#ff6a50'), (1, '#c42a1c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    poly(ctx, [(x - 16 * s, y), (x + 2 * s, y), (x + 2 * s, y + 16 * s), (x - 28 * s, y + 16 * s)])
    fill_stroke(ctx, '#bfe6ff', lw * 0.6, LINE)
    poly(ctx, [(x + 8 * s, y), (x + 22 * s, y), (x + 34 * s, y + 16 * s), (x + 8 * s, y + 16 * s)])
    fill_stroke(ctx, '#bfe6ff', lw * 0.6, LINE)
    for wx in (-42, 44):
        ellipse(ctx, x + wx * s, y + 54 * s, 15 * s, 15 * s)
        fill_stroke(ctx, '#2a2a2e', lw * 0.7, LINE)
        ctx.save()
        ctx.translate(x + wx * s, y + 54 * s)
        ctx.rotate(t * 3)
        ellipse(ctx, 0, 0, 6 * s, 6 * s)
        setc(ctx, '#c9cfd6')
        ctx.fill()
        ctx.rectangle(-1.5 * s, -10 * s, 3 * s, 20 * s)
        setc(ctx, '#8a9098')
        ctx.fill()
        ctx.restore()
    ellipse(ctx, x + 66 * s, y + 32 * s, 5 * s, 4 * s)
    setc(ctx, '#ffe27a')
    ctx.fill()


def note(ctx, x, y, s=1.0, val='20', ang=0.0, lw=None, a=1.0):
    """A rupee note (10: chocolate brown, 20: greenish yellow). (x, y) = its middle."""
    lw = lw or 3.0 * s
    col = {'10': '#c98a54', '20': '#c8d36a', '50': '#7fcfd6', '100': '#b8a3d9'}.get(val, '#c8d36a')
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.push_group()
    _rr(ctx, -80 * s, -40 * s, 160 * s, 80 * s, 6 * s)
    ctx.set_source(lin_grad(-80 * s, 0, 80 * s, 0, [(0, mix(col, '#ffffff', 0.25)), (1, mix(col, '#000000', 0.1))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    _rr(ctx, -70 * s, -31 * s, 140 * s, 62 * s, 4 * s)
    setc(ctx, mix(col, '#000000', 0.35), 0.6)
    ctx.set_line_width(1.6 * s)
    ctx.stroke()
    ellipse(ctx, 34 * s, 0, 20 * s, 24 * s)   # watermark window
    setc(ctx, (1, 1, 1, 0.45))
    ctx.fill()
    _text(ctx, '₹' + val, -26 * s, -2 * s, 30 * s, mix(col, '#000000', 0.6), font='Inter', bold=True)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


def small_coin(ctx, x, y, s=1.0, label='1', col='#d6dbe0', lw=None, a=1.0, hole=False):
    lw = lw or 2.6 * s
    ellipse(ctx, x, y, 24 * s, 24 * s)
    ctx.set_source(rad_grad(x - 7 * s, y - 8 * s, 2, 28 * s, [(0, mix(col, '#ffffff', 0.5)), (1, mix(col, '#000000', 0.2))]))
    ctx.fill_preserve()
    setc(ctx, LINE, a)
    ctx.set_line_width(lw)
    ctx.stroke()
    if hole:
        ctx.rectangle(x - 6 * s, y - 6 * s, 12 * s, 12 * s)
        setc(ctx, (0.15, 0.1, 0.06, a))
        ctx.fill()
    elif label:
        _text(ctx, label, x, y, 20 * s, mix(col, '#000000', 0.55), a, font='Inter', bold=True)


def cowrie(ctx, x, y, s=1.0, ang=0.0, a=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ellipse(ctx, 0, 0, 22 * s, 15 * s)
    ctx.set_source(rad_grad(-6 * s, -6 * s, 1, 24 * s, [(0, '#fffaf0'), (0.6, '#f1e2c4'), (1, '#c9ad80')]))
    ctx.fill_preserve()
    setc(ctx, LINE, a)
    ctx.set_line_width(2.4 * s)
    ctx.stroke()
    ctx.move_to(-15 * s, 0)
    ctx.curve_to(-5 * s, -3 * s, 5 * s, 3 * s, 15 * s, 0)
    setc(ctx, '#7a5a30', a)
    ctx.set_line_width(2.6 * s)
    ctx.stroke()
    for k in range(-3, 4):
        ctx.move_to(k * 4 * s, -3 * s)
        ctx.line_to(k * 4 * s, 3 * s)
    ctx.set_line_width(1.2 * s)
    ctx.stroke()
    ctx.restore()


def pot(ctx, x, y, s=1.0, col='#c0653a'):
    """A clay pot. (x, y) = its base."""
    ctx.move_to(x - 22 * s, y)
    ctx.curve_to(x - 60 * s, y - 20 * s, x - 62 * s, y - 80 * s, x - 26 * s, y - 100 * s)
    ctx.line_to(x - 26 * s, y - 112 * s)
    ctx.line_to(x + 26 * s, y - 112 * s)
    ctx.line_to(x + 26 * s, y - 100 * s)
    ctx.curve_to(x + 62 * s, y - 80 * s, x + 60 * s, y - 20 * s, x + 22 * s, y)
    ctx.close_path()
    ctx.set_source(lin_grad(x - 60 * s, 0, x + 60 * s, 0, [(0, mix(col, '#ffffff', 0.2)), (1, mix(col, '#000000', 0.3))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.4 * s)
    ctx.stroke()
    ctx.move_to(x - 50 * s, y - 60 * s)
    ctx.curve_to(x - 20 * s, y - 52 * s, x + 20 * s, y - 52 * s, x + 50 * s, y - 60 * s)
    setc(ctx, '#f6e2b8', 0.8)
    ctx.set_line_width(4 * s)
    ctx.stroke()


def cloth(ctx, x, y, s=1.0):
    """A folded pile of woven cloth. (x, y) = its base."""
    for k, col in enumerate(('#c0392b', '#2f8fdc', '#f2c12e')):
        yy = y - k * 30 * s
        _rr(ctx, x - 70 * s, yy - 30 * s, 140 * s, 30 * s, 8 * s)
        fill_stroke(ctx, col, 3 * s, LINE)
        for j in range(5):
            ctx.move_to(x - 60 * s + j * 30 * s, yy - 26 * s)
            ctx.line_to(x - 60 * s + j * 30 * s, yy - 4 * s)
        setc(ctx, (1, 1, 1, 0.4))
        ctx.set_line_width(3 * s)
        ctx.stroke()


def shoes(ctx, x, y, s=1.0):
    """A pair of brown leather chappals/shoes. (x, y) = the ground between them."""
    for dx in (-38, 38):
        cx = x + dx * s
        ctx.move_to(cx - 34 * s, y)
        ctx.curve_to(cx - 36 * s, y - 22 * s, cx - 10 * s, y - 40 * s, cx + 8 * s, y - 34 * s)
        ctx.curve_to(cx + 26 * s, y - 26 * s, cx + 38 * s, y - 14 * s, cx + 36 * s, y)
        ctx.close_path()
        ctx.set_source(lin_grad(0, y - 40 * s, 0, y, [(0, '#a3683a'), (1, '#6a3e1e')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(3.2 * s)
        ctx.stroke()
        ctx.move_to(cx - 12 * s, y - 30 * s)
        ctx.line_to(cx + 10 * s, y - 24 * s)
        setc(ctx, '#f2d7a4')
        ctx.set_line_width(3 * s)
        ctx.stroke()


def cow(ctx, x, y, s=1.0, t=0.0, half=0.0, face=1):
    """A white Indian cow with a hump, standing. (x, y) = the ground under her middle. half (0..1): a dotted
    line cuts her in two, with a question mark."""
    lw = 3.6 * s
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(face, 1)
    body = '#f4f0e6'
    shade = '#d6cfc0'
    for lx, ph in ((-90, 0.0), (-60, 1.0), (70, 0.5), (100, 1.5)):   # legs
        _rr(ctx, lx * s - 12 * s, -140 * s, 24 * s, 140 * s, 10 * s)
        fill_stroke(ctx, shade if ph > 0.7 else body, lw, LINE)
        ctx.rectangle(lx * s - 12 * s, -14 * s, 24 * s, 14 * s)
        fill_stroke(ctx, '#4a3a2a', lw * 0.7, LINE)
    sw = math.sin(t * 1.6) * 0.25   # tail
    ctx.move_to(-150 * s, -230 * s)
    ctx.curve_to(-190 * s, -200 * s, -185 * s + sw * 30 * s, -120 * s, -175 * s + sw * 40 * s, -90 * s)
    setc(ctx, LINE)
    ctx.set_line_width(7 * s)
    ctx.stroke()
    ellipse(ctx, -175 * s + sw * 40 * s, -80 * s, 10 * s, 18 * s)
    setc(ctx, '#4a3a2a')
    ctx.fill()
    ellipse(ctx, 0, -200 * s, 160 * s, 78 * s)   # body
    ctx.set_source(lin_grad(0, -280 * s, 0, -120 * s, [(0, '#ffffff'), (1, shade)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    ellipse(ctx, 90 * s, -268 * s, 42 * s, 30 * s)   # hump
    fill_stroke(ctx, body, lw, LINE)
    ellipse(ctx, -40 * s, -210 * s, 34 * s, 22 * s)   # a soft patch
    setc(ctx, (0.85, 0.8, 0.7, 0.6))
    ctx.fill()
    # neck, dewlap and head
    ctx.move_to(120 * s, -250 * s)
    ctx.curve_to(170 * s, -250 * s, 195 * s, -230 * s, 205 * s, -200 * s)
    ctx.curve_to(190 * s, -150 * s, 150 * s, -140 * s, 130 * s, -150 * s)
    ctx.close_path()
    fill_stroke(ctx, body, lw, LINE)
    hx, hy = 220 * s, -228 * s + math.sin(t * 1.2) * 3 * s
    for side in (-1, 1):   # horns
        ctx.move_to(hx - 10 * s + side * 14 * s, hy - 40 * s)
        ctx.curve_to(hx + side * 30 * s, hy - 70 * s, hx + side * 34 * s, hy - 86 * s, hx + side * 22 * s, hy - 96 * s)
        setc(ctx, LINE)
        ctx.set_line_width(12 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        setc(ctx, '#e9d7a8')
        ctx.set_line_width(7 * s)
        ctx.stroke()
    ellipse(ctx, hx - 28 * s, hy - 26 * s, 26 * s, 12 * s)   # ear
    fill_stroke(ctx, shade, lw, LINE)
    ctx.move_to(hx - 22 * s, hy - 44 * s)
    ctx.curve_to(hx + 20 * s, hy - 56 * s, hx + 46 * s, hy - 10 * s, hx + 40 * s, hy + 24 * s)
    ctx.curve_to(hx + 34 * s, hy + 50 * s, hx - 6 * s, hy + 50 * s, hx - 14 * s, hy + 24 * s)
    ctx.curve_to(hx - 26 * s, hy, hx - 30 * s, hy - 34 * s, hx - 22 * s, hy - 44 * s)
    ctx.close_path()
    fill_stroke(ctx, body, lw, LINE)
    ellipse(ctx, hx + 14 * s, hy + 32 * s, 24 * s, 16 * s)   # muzzle
    fill_stroke(ctx, '#e9b8a8', lw * 0.8, LINE)
    for nx in (6, 22):
        ellipse(ctx, hx + nx * s, hy + 32 * s, 3.5 * s, 3 * s)
        setc(ctx, LINE)
        ctx.fill()
    ellipse(ctx, hx + 12 * s, hy - 14 * s, 7 * s, 8 * s)   # eye
    fill_stroke(ctx, '#ffffff', lw * 0.6, LINE)
    ellipse(ctx, hx + 14 * s, hy - 13 * s, 4 * s, 5 * s)
    setc(ctx, '#2a1a10')
    ctx.fill()
    ctx.restore()
    if half > 0.01:
        k = smooth(min(1.0, half * 1.4))
        ctx.save()
        ctx.set_dash([18 * s, 12 * s])
        ctx.move_to(x + 10 * s, y - 330 * s)
        ctx.line_to(x + 10 * s, y - 330 * s + 360 * s * k)
        setc(ctx, '#ff6a50')
        ctx.set_line_width(7 * s)
        ctx.stroke()
        ctx.restore()
        if half > 0.7:
            _text(ctx, '½ ?', x + 10 * s, y - 400 * s, 90 * s, '#ffe9a0', smooth((half - 0.7) / 0.3),
                  font='Inter', bold=True, outline='#5a3010', ow=6 * s)


def gullak(ctx, x, y, s=1.0, t=0.0, rattle=0.0, col=None):
    """Nani's round clay gullak (piggy bank pot), painted with flowers. (x, y) = its base.
    col: the clay painted in this colour (the children's own yellow one)."""
    lw = 3.8 * s
    jig = math.sin(t * 38) * 0.06 * rattle
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(jig)
    ctx.translate(0, -abs(math.sin(t * 19)) * 6 * s * rattle)
    ctx.move_to(-40 * s, 0)
    ctx.curve_to(-100 * s, -10 * s, -110 * s, -110 * s, -50 * s, -140 * s)
    ctx.curve_to(-30 * s, -150 * s, -24 * s, -158 * s, -20 * s, -170 * s)
    ctx.line_to(20 * s, -170 * s)
    ctx.curve_to(24 * s, -158 * s, 30 * s, -150 * s, 50 * s, -140 * s)
    ctx.curve_to(110 * s, -110 * s, 100 * s, -10 * s, 40 * s, 0)
    ctx.close_path()
    ctx.set_source(lin_grad(-100 * s, 0, 100 * s, 0, [(0, mix(col, '#ffffff', 0.35)), (0.5, col), (1, mix(col, '#7a4a10', 0.45))] if col else
                            [(0, '#e08c55'), (0.5, '#c8673a'), (1, '#8f4422')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    ellipse(ctx, 0, -170 * s, 22 * s, 7 * s)   # knob top
    fill_stroke(ctx, mix(col, '#7a4a10', 0.25) if col else '#b0552c', lw * 0.8, LINE)
    _rr(ctx, -24 * s, -128 * s, 48 * s, 9 * s, 4 * s)   # the slot
    setc(ctx, '#2a140a')
    ctx.fill()
    # painted flowers and a white band
    ctx.move_to(-92 * s, -60 * s)
    ctx.curve_to(-40 * s, -48 * s, 40 * s, -48 * s, 92 * s, -60 * s)
    setc(ctx, '#f6e7c4')
    ctx.set_line_width(6 * s)
    ctx.stroke()
    for fx, fy, fc in ((-50, -88, '#e8504a' if col else '#f2c12e'), (0, -96, '#ffffff'), (50, -88, '#e8504a' if col else '#f2c12e'), (-26, -30, '#ffffff'), (30, -30, '#f6e7c4')):
        for p in range(5):
            a = p * 1.2566 + t * 0.0
            ellipse(ctx, (fx + math.cos(a) * 8) * s, (fy + math.sin(a) * 8) * s, 6 * s, 6 * s)
            setc(ctx, fc)
            ctx.fill()
        ellipse(ctx, fx * s, fy * s, 4 * s, 4 * s)
        setc(ctx, '#c0392b')
        ctx.fill()
    ctx.restore()


def tulsi(ctx, x, y, s=1.0, t=0.0):
    """A square-ish terracotta tulsi pot with the plant. (x, y) = its base. The rim is at y - 170*s."""
    lw = 3.8 * s
    poly(ctx, [(x - 90 * s, y), (x + 90 * s, y), (x + 108 * s, y - 160 * s), (x - 108 * s, y - 160 * s)])
    ctx.set_source(lin_grad(x - 108 * s, 0, x + 108 * s, 0, [(0, '#d0703c'), (1, '#8a3e1e')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    _rr(ctx, x - 118 * s, y - 182 * s, 236 * s, 26 * s, 6 * s)
    fill_stroke(ctx, '#c4622f', lw, LINE)
    ellipse(ctx, x, y - 90 * s, 26 * s, 26 * s)   # a painted om-like dot pattern, kept plain: a white circle
    setc(ctx, '#f6e7c4', 0.8)
    ctx.set_line_width(5 * s)
    ctx.stroke()
    rnd = random.Random(5)
    for k in range(7):   # tulsi stems with leaves
        bx = x + (k - 3) * 22 * s
        top = y - 182 * s - rnd.uniform(140, 230) * s
        sw = math.sin(t * 1.1 + k) * 6 * s
        ctx.move_to(bx, y - 182 * s)
        ctx.curve_to(bx, y - 230 * s, bx + sw, top + 40 * s, bx + sw, top)
        setc(ctx, '#3d5a2a')
        ctx.set_line_width(4 * s)
        ctx.stroke()
        for j in range(5):
            ly = y - 200 * s - j * (y - 182 * s - top) / 5
            for side in (-1, 1):
                ctx.save()
                ctx.translate(bx + sw * j / 5, ly)
                ctx.rotate(side * 0.7)
                ellipse(ctx, side * 14 * s, 0, 14 * s, 7 * s)
                ctx.restore()
                setc(ctx, mix('#3f8a3a', '#7fbf4a', rnd.random()))
                ctx.fill()
        ellipse(ctx, bx + sw, top, 7 * s, 12 * s)
        setc(ctx, '#7a4a8a')
        ctx.fill()


# ---------------------------------------------------------------- things in hands
def _hold_car(ctx, hands, s, lw, t):
    toy_car(ctx, hands[1][0], hands[1][1] - 34 * s, s * 0.9, lw * 0.8, t)


def _diary(ctx, x, y, s, lw):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.12)
    _rr(ctx, -40 * s, -54 * s, 80 * s, 108 * s, 6 * s)
    fill_stroke(ctx, '#7a3fa8', lw * 0.8, LINE)
    ctx.rectangle(-40 * s, -54 * s, 12 * s, 108 * s)
    setc(ctx, '#5a2a80')
    ctx.fill()
    _text(ctx, 'HISAAB', 6 * s, -18 * s, 15 * s, '#fff2b8', font='Inter', bold=True)
    _text(ctx, '₹', 6 * s, 16 * s, 30 * s, '#f6c625', font='Inter', bold=True)
    ctx.restore()


def _hold_diary(ctx, hands, s, lw, t):
    _diary(ctx, hands[0][0] - 6 * s, hands[0][1] - 30 * s, s, lw)


def _hold_marker(ctx, hands, s, lw, t):
    x, y = hands[1][0], hands[1][1] - 16 * s
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.6)
    _rr(ctx, -7 * s, -40 * s, 14 * s, 46 * s, 5 * s)
    fill_stroke(ctx, '#f4f4f4', lw * 0.6, LINE)
    _rr(ctx, -7 * s, -48 * s, 14 * s, 14 * s, 4 * s)
    fill_stroke(ctx, '#2f6fdc', lw * 0.6, LINE)
    ctx.restore()


def kulfi_stick(ctx, x, y, s=1.0, lw=None, bite=0.0):
    """A mango kulfi on a stick. (x, y) = the bottom of the stick."""
    lw = lw or 3.2 * s
    ctx.rectangle(x - 5 * s, y - 40 * s, 10 * s, 40 * s)
    fill_stroke(ctx, '#e8cfa0', lw * 0.7, LINE)
    ctx.move_to(x - 22 * s, y - 36 * s)
    ctx.line_to(x - 16 * s, y - 120 * s)
    ctx.curve_to(x - 14 * s, y - 136 * s, x + 14 * s, y - 136 * s, x + 16 * s, y - 120 * s)
    ctx.line_to(x + 22 * s, y - 36 * s)
    ctx.close_path()
    ctx.set_source(lin_grad(x - 22 * s, 0, x + 22 * s, 0, [(0, '#ffd27a'), (1, '#f0a23a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    for k in range(4):   # pista bits
        ellipse(ctx, x + (k % 2 * 12 - 6) * s, y - (56 + k * 18) * s, 3.5 * s, 2.5 * s)
        setc(ctx, '#7fae3a')
        ctx.fill()
    if bite > 0.05:
        ellipse(ctx, x + 8 * s, y - 128 * s, 14 * s * bite, 10 * s * bite)
        setc(ctx, '#fff6dc')
        ctx.fill()


def _hold_kulfi(ctx, hands, s, lw, t):
    kulfi_stick(ctx, hands[1][0], hands[1][1] - 6 * s, s * 0.9, lw * 0.8)


def _hold_note(ctx, hands, s, lw, t):
    note(ctx, hands[1][0] + 10 * s, hands[1][1] - 20 * s, s * 0.6, '20', -0.25, lw * 0.6)


def _bag(ctx, x, y, s, lw):
    """Mumma's cloth vegetable bag with greens and a gourd poking out. (x, y) = the hand on its handles."""
    ctx.move_to(x - 30 * s, y + 4 * s)
    ctx.curve_to(x - 30 * s, y - 30 * s, x + 30 * s, y - 30 * s, x + 30 * s, y + 4 * s)
    setc(ctx, LINE)
    ctx.set_line_width(7 * s)
    ctx.stroke()
    for k, col in enumerate(('#3f8a3a', '#5aa83c', '#7fbf4a')):
        ellipse(ctx, x - 20 * s + k * 20 * s, y + 18 * s, 14 * s, 26 * s)
        fill_stroke(ctx, col, lw * 0.5, LINE)
    _rr(ctx, x - 50 * s, y + 20 * s, 100 * s, 110 * s, 14 * s)
    fill_stroke(ctx, '#e9dcc0', lw * 0.8, LINE)
    for k in range(3):
        ctx.move_to(x - 44 * s, y + 46 * s + k * 26 * s)
        ctx.line_to(x + 44 * s, y + 46 * s + k * 26 * s)
    setc(ctx, '#c0392b', 0.5)
    ctx.set_line_width(4 * s)
    ctx.stroke()


def _hold_bag(ctx, hands, s, lw, t):
    _bag(ctx, hands[0][0], hands[0][1], s, lw)


def _hold_bag_note(ctx, hands, s, lw, t):
    _bag(ctx, hands[0][0], hands[0][1], s, lw)
    _hold_note(ctx, hands, s, lw, t)


people.HOLDS.update(car=_hold_car, diary=_hold_diary, marker=_hold_marker, kulfi=_hold_kulfi, note20=_hold_note,
                    bag=_hold_bag, bag_note=_hold_bag_note)


# ---------------------------------------------------------------- the Sunday haat, Kamal Vihar
def _awning(ctx, x0, x1, y, col, col2, t):
    n = 6
    wv = (x1 - x0) / n
    for i in range(n):
        poly(ctx, [(x0 + i * wv, y), (x0 + (i + 1) * wv, y), (x0 + (i + 1) * wv, y + 40), (x0 + i * wv, y + 40)])
        setc(ctx, col if i % 2 == 0 else col2)
        ctx.fill()
    for i in range(n):
        ctx.arc(x0 + (i + 0.5) * wv, y + 40, wv / 2, 0, math.pi)
        setc(ctx, col if i % 2 == 0 else col2)
        ctx.fill()
    ctx.rectangle(x0, y, x1 - x0, 40)
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()


def _stall(ctx, x, y, w, kind, col, col2, t):
    """A small market stall: two poles, a striped awning, a table of things. (x, y) = the table front middle."""
    for px in (x - w / 2 + 8, x + w / 2 - 8):
        ctx.rectangle(px - 5, y - 230, 10, 230)
        fill_stroke(ctx, '#8a6a4a', 2.5, LINE)
    _awning(ctx, x - w / 2 - 14, x + w / 2 + 14, y - 250, col, col2, t)
    ctx.rectangle(x - w / 2, y - 60, w, 60)
    fill_stroke(ctx, '#a8784a', 3, LINE)
    rnd = random.Random(int(x))
    for i in range(int(w / 26)):
        cx = x - w / 2 + 16 + i * 26
        if kind == 'veg':
            c = rnd.choice(['#c0392b', '#3f8a3a', '#e07a3f', '#7a3fa8', '#f2c12e'])
            ellipse(ctx, cx, y - 72 - rnd.uniform(0, 14), 16, 13)
            fill_stroke(ctx, c, 2, LINE)
        elif kind == 'bangle':
            c = rnd.choice(['#e0393e', '#f2c12e', '#2f8fdc', '#3aa26b', '#d9467a'])
            for j in range(3):
                ellipse(ctx, cx, y - 80 - j * 10, 12, 4)
                setc(ctx, c)
                ctx.set_line_width(4)
                ctx.stroke()
        else:   # toys: little balls and spinning tops
            c = rnd.choice(['#e0393e', '#f2c12e', '#2f8fdc', '#3aa26b'])
            ellipse(ctx, cx, y - 76, 11, 11)
            fill_stroke(ctx, c, 2, LINE)


def kulfi_cart(ctx, x, y, s=1.0, t=0.0, bell=0.0):
    """The red kulfi cart with a bell on a pole and a striped umbrella. (x, y) = the ground under its middle."""
    lw = 4 * s
    ring = math.sin(t * 30) * 0.4 * bell
    for wx in (-110, 110):   # wheels
        ellipse(ctx, x + wx * s, y - 50 * s, 50 * s, 50 * s)
        fill_stroke(ctx, '#3a3a40', lw, LINE)
        ellipse(ctx, x + wx * s, y - 50 * s, 20 * s, 20 * s)
        fill_stroke(ctx, '#c9cfd6', lw * 0.6, LINE)
        for k in range(6):
            a = k * 1.047
            ctx.move_to(x + wx * s, y - 50 * s)
            ctx.line_to(x + wx * s + math.cos(a) * 46 * s, y - 50 * s + math.sin(a) * 46 * s)
        setc(ctx, '#c9cfd6')
        ctx.set_line_width(3 * s)
        ctx.stroke()
    ctx.rectangle(x + 150 * s, y - 210 * s, 110 * s, 12 * s)   # handle
    fill_stroke(ctx, '#8a8f96', lw * 0.7, LINE)
    ctx.rectangle(x - 6 * s, y - 560 * s, 12 * s, 330 * s)   # umbrella pole
    fill_stroke(ctx, '#c9cfd6', lw * 0.6, LINE)
    for k in range(8):   # umbrella
        a0, a1 = math.pi + k * math.pi / 8, math.pi + (k + 1) * math.pi / 8
        ctx.move_to(x, y - 600 * s)
        ctx.line_to(x + math.cos(a0) * 240 * s, y - 560 * s + math.sin(a0) * 40 * s)
        ctx.line_to(x + math.cos(a1) * 240 * s, y - 560 * s + math.sin(a1) * 40 * s)
        ctx.close_path()
        setc(ctx, '#e0393e' if k % 2 == 0 else '#fff4e0')
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(2.5 * s)
        ctx.stroke()
    _rr(ctx, x - 160 * s, y - 330 * s, 320 * s, 240 * s, 18 * s)   # the box
    ctx.set_source(lin_grad(0, y - 330 * s, 0, y - 90 * s, [(0, '#f04a3e'), (1, '#b8231c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    _rr(ctx, x - 170 * s, y - 350 * s, 340 * s, 30 * s, 10 * s)
    fill_stroke(ctx, '#d9dee4', lw * 0.8, LINE)
    for k in range(3):   # lids
        ellipse(ctx, x + (k - 1) * 90 * s, y - 352 * s, 30 * s, 9 * s)
        fill_stroke(ctx, '#b8bec6', lw * 0.6, LINE)
    _text(ctx, 'KULFI', x, y - 250 * s, 64 * s, '#fff4c4', font='Yatra One', outline='#7a1410', ow=6 * s)
    _text(ctx, 'मटका कुल्फी', x, y - 168 * s, 34 * s, '#ffe08a', font='Yatra One')
    kulfi_stick(ctx, x - 110 * s, y - 120 * s, 0.55 * s)
    kulfi_stick(ctx, x + 110 * s, y - 120 * s, 0.55 * s)
    # the bell on a little pole by the handle
    bx, by = x + 200 * s, y - 330 * s
    ctx.rectangle(bx - 4 * s, by, 8 * s, 120 * s)
    fill_stroke(ctx, '#8a8f96', lw * 0.5, LINE)
    ctx.save()
    ctx.translate(bx, by)
    ctx.rotate(ring)
    ctx.move_to(-26 * s, 30 * s)
    ctx.curve_to(-26 * s, -20 * s, 26 * s, -20 * s, 26 * s, 30 * s)
    ctx.close_path()
    ctx.set_source(lin_grad(-26 * s, 0, 26 * s, 0, [(0, '#ffe27a'), (1, '#c8961e')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw * 0.7)
    ctx.stroke()
    ellipse(ctx, 0, 34 * s, 7 * s, 7 * s)
    setc(ctx, '#8a6010')
    ctx.fill()
    ctx.restore()
    if bell > 0.05:
        for k in (1, 2):
            ctx.arc(bx, by + 10 * s, (34 + k * 16) * s, -2.6, -0.5)
            setc(ctx, (1, 0.95, 0.7, 0.6 * bell))
            ctx.set_line_width(4 * s)
            ctx.stroke()


def fruit_cart(ctx, x, y, s=1.0, t=0.0):
    """Gopal Bhaiya's wooden cart piled with bananas, with a QR code sticker on the side. (x, y) = the ground."""
    lw = 4 * s
    for wx in (-120, 120):
        ellipse(ctx, x + wx * s, y - 46 * s, 46 * s, 46 * s)
        fill_stroke(ctx, '#5a3a22', lw, LINE)
        ellipse(ctx, x + wx * s, y - 46 * s, 10 * s, 10 * s)
        setc(ctx, LINE)
        ctx.fill()
    ctx.rectangle(x - 190 * s, y - 200 * s, 380 * s, 110 * s)
    ctx.set_source(lin_grad(0, y - 200 * s, 0, y - 90 * s, [(0, '#c89058'), (1, '#8a5a30')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(lw)
    ctx.stroke()
    for k in range(1, 4):
        ctx.move_to(x - 190 * s + k * 95 * s, y - 200 * s)
        ctx.line_to(x - 190 * s + k * 95 * s, y - 90 * s)
    setc(ctx, (0.3, 0.18, 0.08, 0.5))
    ctx.set_line_width(3 * s)
    ctx.stroke()
    # QR sticker
    qx, qy = x + 100 * s, y - 180 * s
    ctx.rectangle(qx, qy, 70 * s, 70 * s)
    fill_stroke(ctx, '#ffffff', lw * 0.6, LINE)
    rnd = random.Random(9)
    cell = 70 * s / 9
    for i in range(9):
        for j in range(9):
            corner = (i < 3 and j < 3) or (i > 5 and j < 3) or (i < 3 and j > 5)
            if corner or rnd.random() < 0.45:
                ctx.rectangle(qx + i * cell, qy + j * cell, cell, cell)
    setc(ctx, '#1a1a1a')
    ctx.fill()
    # bananas, in bunches
    for b in range(9):
        bx = x - 160 * s + (b % 5) * 80 * s + (b // 5) * 40 * s
        by = y - 210 * s - (b // 5) * 40 * s
        for f in range(5):
            ctx.save()
            ctx.translate(bx + (f - 2) * 10 * s, by)
            ctx.rotate(-0.5 + f * 0.25)
            ctx.move_to(0, 0)
            ctx.curve_to(-20 * s, -30 * s, -12 * s, -70 * s, 8 * s, -84 * s)
            ctx.curve_to(4 * s, -60 * s, 10 * s, -30 * s, 14 * s, 0)
            ctx.close_path()
            ctx.restore()
            setc(ctx, '#f6d23a' if (b + f) % 3 else '#e9c22a')
            ctx.fill_preserve()
            setc(ctx, LINE)
            ctx.set_line_width(2.4 * s)
            ctx.stroke()
    ctx.rectangle(x - 270 * s, y - 150 * s, 80 * s, 10 * s)   # handles
    fill_stroke(ctx, '#8a5a30', lw * 0.6, LINE)


def _flats(ctx, t, tod):
    """The colony flats behind the ground: three low blocks with balconies and water tanks."""
    ctx.rectangle(-400, 1190, W + 800, 90)   # hedge behind the flats, or a wide shot shows black beside them
    setc(ctx, '#8fae6c')
    ctx.fill()
    rnd = random.Random(4)
    tint = {'sunset': 0.18, 'morning': 0.0}.get(tod, 0.08)
    for bx, bw, bh, col in ((-120, 420, 560, '#e9d2a8'), (300, 460, 640, '#f0c9a0'), (760, 460, 520, '#d9d0b8')):
        top = 1260 - bh
        ctx.rectangle(bx, top, bw, bh)
        setc(ctx, mix(col, '#e98a5a', tint))
        ctx.fill_preserve()
        setc(ctx, LINE, 0.6)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.rectangle(bx + bw * 0.7, top - 50, 70, 50)   # water tank
        setc(ctx, '#2c2c30')
        ctx.fill()
        for row in range(int(bh / 140)):
            for colm in range(int(bw / 120)):
                wx, wy = bx + 30 + colm * 120, top + 40 + row * 140
                ctx.rectangle(wx, wy, 70, 76)
                setc(ctx, '#7aa7c2' if rnd.random() < 0.7 else '#f6d98a')
                ctx.fill()
                ctx.rectangle(wx - 10, wy + 76, 90, 14)   # balcony ledge
                setc(ctx, mix(col, '#000000', 0.25))
                ctx.fill()
                if rnd.random() < 0.3:   # washing
                    ctx.rectangle(wx + 6, wy + 50, 20, 26)
                    setc(ctx, rnd.choice(['#e0393e', '#2f8fdc', '#f2c12e', '#ffffff']))
                    ctx.fill()


def haat(ctx, t, sky_tod='morning', bell=0.0, kulfi_at=(720, 1720), gopal_cart=True, cart_broken=0.0, **kw):
    """The Sunday haat on the colony ground in Kamal Vihar: flats behind, a row of stalls (vegetables, bangles,
    toys), Gopal Bhaiya's banana cart (back left) and the red kulfi cart. bell (0..1) rings its bell."""
    tod = sky_tod
    ctx.save()
    sky(ctx, t, tod)
    _flats(ctx, t, tod)
    for nx in (60, 1020):   # neem trees at the edge of the ground
        ctx.rectangle(nx - 16, 1000, 32, 270)
        fill_stroke(ctx, '#6a4a30', 3, LINE)
        for k in range(7):
            ellipse(ctx, nx + math.cos(k) * 80, 960 + math.sin(k * 1.7) * 60, 110, 80)
            setc(ctx, mix('#3f7a3a', '#6aa84a', k / 7))
            ctx.fill()
    ctx.rectangle(-400, 1260, W + 800, 1400)   # the ground: dusty, sunny
    ctx.set_source(lin_grad(0, 1260, 0, 2300, [(0, '#e2c595'), (0.4, '#d6b07c'), (1, '#c49a66')]))
    ctx.fill()
    rnd = random.Random(7)
    for _ in range(80):
        ellipse(ctx, rnd.uniform(-300, W + 300), rnd.uniform(1300, 2300), rnd.uniform(6, 16), rnd.uniform(2, 5))
        setc(ctx, (0.55, 0.4, 0.25, 0.22))
        ctx.fill()
    _stall(ctx, 380, 1370, 220, 'veg', '#3aa26b', '#fff4e0', t)
    _stall(ctx, 640, 1360, 200, 'bangle', '#d9467a', '#fff4e0', t)
    _stall(ctx, 880, 1370, 200, 'toys', '#2f8fdc', '#fff4e0', t)
    for k, (px, py, col) in enumerate(((520, 1430, '#7a4fb0'), (760, 1440, '#2f8fdc'), (980, 1450, '#c0392b'))):   # shoppers
        ellipse(ctx, px, py - 120, 22, 24)
        setc(ctx, '#a86d45')
        ctx.fill()
        _rr(ctx, px - 26, py - 96, 52, 96, 18)
        setc(ctx, col, 0.85)
        ctx.fill()
    if gopal_cart:
        if cart_broken > 0:   # the cart has lost its front wheel: it tips forward, bananas spill on the ground
            ctx.save()
            ctx.translate(190, 1560)
            ctx.rotate(0.16 * cart_broken)
            ctx.translate(-190, -1560)
            fruit_cart(ctx, 190, 1560, 0.8, t)
            ctx.restore()
            rb = random.Random(5)
            for k in range(int(9 * cart_broken)):
                bx, by = 230 + k * 42 + rb.uniform(-12, 12), 1640 + rb.uniform(-10, 24)
                ctx.save()
                ctx.translate(bx, by)
                ctx.rotate(rb.uniform(-1.2, 1.2))
                ctx.move_to(-26, 0)
                ctx.curve_to(-10, 16, 14, 16, 28, -4)
                ctx.curve_to(12, 6, -8, 6, -26, 0)
                fill_stroke(ctx, '#f6d23a', 2.5, LINE)
                ctx.restore()
        else:
            fruit_cart(ctx, 190, 1560, 0.8, t)
    kulfi_cart(ctx, kulfi_at[0], kulfi_at[1], 1.0, t, bell)
    ctx.restore()


# ---------------------------------------------------------------- the flat: fridge whiteboard
PAHELI = ["Why can't we", "just swap things?", "Why do we need", "money at all?"]


def fridge(ctx, t, pk=0.0, title=True, card=0.0, paheli=None, **kw):
    """The kitchen: a tall fridge with a whiteboard, PAISE KI PAHELI at the top. pk (0..1): how much of
    today's riddle Ira has written. paheli: that riddle as 4 short lines (default: episode 1's)."""
    lines_ = list(paheli) if paheli else PAHELI
    ctx.rectangle(-400, -700, W + 800, H + 1400)   # tiled wall
    setc(ctx, '#f3e6cc')
    ctx.fill()
    for i in range(-6, 22):
        for j in range(-6, 30):
            ctx.rectangle(i * 90, j * 90, 90, 90)
    setc(ctx, (0.75, 0.62, 0.45, 0.25))
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.rectangle(-400, 1500, W + 800, 900)   # counter on the right, floor
    setc(ctx, '#b98a5a')
    ctx.fill()
    ctx.rectangle(-400, 1500, W + 800, 20)
    setc(ctx, '#8a5e36')
    ctx.fill()
    for k in range(4):   # steel dabbas on the shelf at the left
        _rr(ctx, -10 + k * 70, 760, 56, 90, 8)
        ctx.set_source(lin_grad(-10 + k * 70, 0, 46 + k * 70, 0, [(0, '#f2f5f8'), (1, '#9aa5b1')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.rectangle(-30, 850, 320, 16)
    fill_stroke(ctx, '#8a5e36', 3, LINE)
    # the fridge
    fx0, fx1, fy0, fy1 = 260, 820, 260, 1880
    _rr(ctx, fx0, fy0, fx1 - fx0, fy1 - fy0, 40)
    ctx.set_source(lin_grad(fx0, 0, fx1, 0, [(0, '#f8fbfd'), (0.6, '#e3eaf0'), (1, '#c3ccd5')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.move_to(fx0, 560)
    ctx.line_to(fx1, 560)
    ctx.stroke()
    for hy in ((330, 500), (640, 900)):
        _rr(ctx, fx1 - 46, hy[0], 18, hy[1] - hy[0], 9)
        fill_stroke(ctx, '#aab4be', 3, LINE)
    # magnets
    for mx, my, col in ((330, 330, '#e0393e'), (420, 300, '#f2c12e'), (720, 360, '#3aa26b')):
        ellipse(ctx, mx, my, 22, 22)
        fill_stroke(ctx, col, 3, LINE)
    # Monty's drawing of himself in a cape, stuck at the top
    ctx.save()
    ctx.translate(540, 400)
    ctx.rotate(0.05)
    ctx.rectangle(-90, -100, 180, 140)
    fill_stroke(ctx, '#ffffff', 3, LINE)
    ellipse(ctx, 0, -50, 22, 22)
    setc(ctx, '#e8513a')
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.move_to(0, -28)
    ctx.line_to(0, 10)
    ctx.move_to(-30, -10)
    ctx.line_to(30, -10)
    ctx.stroke()
    ctx.move_to(-8, -26)
    ctx.line_to(-40, 20)
    ctx.line_to(30, 20)
    ctx.close_path()
    setc(ctx, '#2f8fdc', 0.7)
    ctx.fill()
    _text(ctx, 'MONTY', 0, 26, 18, '#e8513a', font='Kalam', bold=True)
    ctx.restore()
    # the whiteboard
    bx0, bx1, by0, by1 = 300, 780, 640, 1240
    _rr(ctx, bx0 - 12, by0 - 12, bx1 - bx0 + 24, by1 - by0 + 24, 14)
    fill_stroke(ctx, '#3a3d42', 4, LINE)
    _rr(ctx, bx0, by0, bx1 - bx0, by1 - by0, 8)
    setc(ctx, '#fbfcfd')
    ctx.fill()
    if title:
        _text(ctx, 'PAISE KI PAHELI', 540, by0 + 60, 50, '#c0392b', font='Kalam', bold=True)
        ctx.move_to(bx0 + 40, by0 + 98)
        ctx.line_to(bx1 - 40, by0 + 98)
        setc(ctx, '#c0392b')
        ctx.set_line_width(4)
        ctx.stroke()
    total = sum(len(s_) for s_ in lines_)
    n = int(total * max(0.0, min(1.0, pk)))
    for i, line in enumerate(lines_):
        if n <= 0:
            break
        shown = line[:n]
        n -= len(line)
        _text(ctx, shown, bx0 + 34, by0 + 170 + i * 82 + (30 if i >= 2 else 0), 46, '#1f4fa8', font='Kalam', bold=True,
              anchor='l')
    _text(ctx, '?', 690, by1 - 70, 90, '#c0392b', smooth(max(0.0, pk - 0.95) * 20), font='Kalam', bold=True)
    # marker tray
    _rr(ctx, bx0 + 120, by1 + 14, 240, 18, 6)
    fill_stroke(ctx, '#3a3d42', 3, LINE)


# ---------------------------------------------------------------- the children's room and the balcony
GULLAK = (300, 1060)       # base of Nani's gullak on the shelf
SHELF_Y = 1060
TULSI = (880, 1600)        # base of the tulsi pot on the balcony; its rim is at y - 170


def room(ctx, t, rattle=0.0, gullak_on=True, gullak_col=None, balcony_tod='morning', rain=0.0, **kw):
    """Ira and Monty's room: a shelf with Nani's flowered gullak, a bunk bed, a rug, and the open balcony
    door at the right with the tulsi pot where Dheeru lives. rattle (0..1) shakes the gullak. rain (0..1): a monsoon
    shower seen through the balcony door (grey sky, falling streaks)."""
    ctx.rectangle(-400, -700, W + 800, H + 1400)   # wall
    ctx.set_source(lin_grad(0, 0, 0, 1600, [(0, '#cfe3d8'), (1, '#b9d4c6')]))
    ctx.fill()
    scisets._plaster(ctx, -400, -200, W + 400, 1600, '#c4dccf', seed=6, blot=0.04)
    ctx.rectangle(-400, 1560, W + 800, 900)   # floor
    ctx.set_source(lin_grad(0, 1560, 0, 2400, [(0, '#c9935c'), (1, '#9a6a3c')]))
    ctx.fill()
    for k in range(-4, 14):
        ctx.move_to(k * 120, 1560)
        ctx.line_to(k * 180 - 400, 2400)
    setc(ctx, (0.35, 0.2, 0.1, 0.25))
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.rectangle(-400, 1540, W + 800, 22)
    setc(ctx, '#8aa898')
    ctx.fill()
    ellipse(ctx, 420, 1780, 360, 70)   # rug
    setc(ctx, '#e8a33a', 0.8)
    ctx.fill()
    ellipse(ctx, 420, 1780, 300, 52)
    setc(ctx, '#c0392b', 0.6)
    ctx.set_line_width(8)
    ctx.stroke()
    # balcony door, right
    dx0, dx1, dy0, dy1 = 660, 1060, 560, 1560
    ctx.save()
    ctx.rectangle(dx0, dy0, dx1 - dx0, dy1 - dy0)
    ctx.clip()
    sky(ctx, t, balcony_tod)
    if rain > 0:   # monsoon: grey clouds over the sky
        ctx.rectangle(dx0, dy0, dx1 - dx0, dy1 - dy0)
        setc(ctx, (0.42, 0.47, 0.53, 0.75 * rain))
        ctx.fill()
    ctx.rectangle(dx0, 1200, dx1 - dx0, 360)   # balcony floor
    setc(ctx, mix('#d9c7a8', '#9aa3a8', rain))
    ctx.fill()
    for k in range(9):   # railing
        ctx.rectangle(dx0 + 10 + k * 46, 1220, 10, 180)
    ctx.rectangle(dx0, 1210, dx1 - dx0, 16)
    setc(ctx, '#5a6470')
    ctx.fill()
    if rain > 0:   # falling streaks, slanted a little
        rr = random.Random(11)
        ctx.set_line_width(3)
        setc(ctx, (0.85, 0.92, 1.0, 0.7 * rain))
        for k in range(70):
            x0 = dx0 - 60 + rr.random() * (dx1 - dx0 + 80)
            y0 = dy0 + ((rr.random() * 1000 + t * 1400) % 1000)
            ctx.move_to(x0 + (y0 - dy0) * 0.12, y0)
            ctx.line_to(x0 + (y0 - dy0) * 0.12 + 7, y0 + 46)
        ctx.stroke()
    ctx.restore()
    ctx.rectangle(dx0, dy0, dx1 - dx0, dy1 - dy0)
    setc(ctx, '#f6f1e6')
    ctx.set_line_width(26)
    ctx.stroke()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.rectangle(dx0 - 13, dy0 - 13, dx1 - dx0 + 26, dy1 - dy0 + 26)
    ctx.stroke()
    # a curtain on the door's left side
    ctx.move_to(dx0 - 20, dy0 - 20)
    ctx.curve_to(dx0 + 40, dy0 + 300, dx0 - 10, dy0 + 600, dx0 + 50, dy1)
    ctx.line_to(dx0 - 60, dy1)
    ctx.line_to(dx0 - 60, dy0 - 20)
    ctx.close_path()
    fill_stroke(ctx, '#f2c12e', 3, LINE)
    tulsi(ctx, TULSI[0], TULSI[1], 1.0, t)
    # the shelf with the gullak, books and a toy
    ctx.rectangle(40, SHELF_Y, 560, 26)
    fill_stroke(ctx, '#9a6a3c', 3, LINE)
    for bx in (60, 540):
        poly(ctx, [(bx, SHELF_Y + 26), (bx + 16, SHELF_Y + 26), (bx + 16, SHELF_Y + 80)])
        fill_stroke(ctx, '#7a5230', 2, LINE)
    for k, col in enumerate(('#c0392b', '#2f8fdc', '#3aa26b', '#f2c12e')):
        _rr(ctx, 440 + k * 30, SHELF_Y - 140 + (k % 2) * 16, 28, 140 - (k % 2) * 16, 4)
        fill_stroke(ctx, col, 3, LINE)
    if gullak_on:
        gullak(ctx, GULLAK[0], GULLAK[1], 1.0, t, rattle, gullak_col)
    # bunk bed corner at the far left, below the shelf
    ctx.rectangle(-60, 1260, 380, 330)
    fill_stroke(ctx, '#6a8fc4', 4, LINE)
    ctx.rectangle(-60, 1260, 380, 90)
    fill_stroke(ctx, '#f6f1e6', 3, LINE)
    ellipse(ctx, 220, 1300, 70, 34)   # pillow
    fill_stroke(ctx, '#fff4e0', 3, LINE)
    ctx.rectangle(300, 1180, 24, 420)
    fill_stroke(ctx, '#8a6a4a', 3, LINE)


# ---------------------------------------------------------------- Chavanni's glow
WORDS = [('BARTER', 'swapping one thing for another, without money'),
         ('MONEY', 'what everybody agrees to accept'),
         ('RUPEE  ₹', 'the money of India')]


def _village_ground(ctx, a=1.0):
    ctx.rectangle(-400, 1680, W + 800, 900)
    setc(ctx, (0.55, 0.38, 0.2, 0.55 * a))
    ctx.fill()
    for hx in (120, 560, 960):   # huts
        poly(ctx, [(hx - 130, 1690), (hx - 130, 1450), (hx + 130, 1450), (hx + 130, 1690)])
        setc(ctx, (0.85, 0.65, 0.42, 0.35 * a))
        ctx.fill()
        poly(ctx, [(hx - 170, 1460), (hx, 1300), (hx + 170, 1460)])
        setc(ctx, (0.75, 0.55, 0.25, 0.4 * a))
        ctx.fill()


def _arrow(ctx, x0, x1, y, a, up=True):
    mid = (x0 + x1) / 2
    lift = -80 if up else 80
    ctx.move_to(x0, y)
    ctx.curve_to(x0, y + lift, x1, y + lift, x1, y)
    setc(ctx, (1, 0.92, 0.6, a))
    ctx.set_line_width(8)
    ctx.stroke()
    ang = math.atan2(-lift, 0) if True else 0
    sgn = 1 if up else -1
    poly(ctx, [(x1, y + 8 * sgn), (x1 - 20, y - 22 * sgn), (x1 + 20, y - 22 * sgn)])
    setc(ctx, (1, 0.92, 0.6, a))
    ctx.fill()


def chakkar(ctx, t, mode='barter', swap=0.0, half=0.0, stage=0.0, words=0.0, bubble=0.0, figures=1.0, **kw):
    """Chavanni's spinning glow over a deep blue-silver night. mode barter: a farmer and a potter swap rice
    for a pot (swap 0..1), with a weaver behind. mode cow: a man with a cow wants shoes from the shoemaker
    (bubble shows his wish, half cuts the cow). mode history: cowries (stage 0..1), then coins (1..2), then
    rupee notes and coins (2..3). mode words: Money Words."""
    ctx.rectangle(-400, -700, W + 800, H + 1400)
    ctx.set_source(rad_grad(540, 900, 80, 1300, [(0, '#2e4a6a'), (0.6, '#1a2a44'), (1, '#0c1424')]))
    ctx.fill()
    r = random.Random(14)
    for _ in range(28):
        x, y, rr = r.uniform(-100, W + 100), r.uniform(-200, H + 200), r.uniform(20, 70)
        ellipse(ctx, x + math.sin(t * 0.3 + x) * 10, y, rr, rr)
        setc(ctx, (0.8, 0.9, 1.0, 0.05 + 0.035 * math.sin(t + y)))
        ctx.fill()
    if mode == 'words':
        k = words
        for i, (wd, sub) in enumerate(WORDS):
            a = smooth(min(1, max(0, k - i)) * 1.6)
            if i < len(WORDS) - 1:
                a *= 1 - smooth(min(1, max(0, k - i - 1)) * 1.6)
            if a <= 0.01:
                continue
            y = 1150
            _rr(ctx, 110, y - 70, 860, 240, 26)
            setc(ctx, (0.8, 0.9, 1.0, 0.13 * a))
            ctx.fill_preserve()
            setc(ctx, (0.85, 0.92, 1.0, 0.7 * a))
            ctx.set_line_width(4)
            ctx.stroke()
            _text(ctx, wd, 540, y, 76, '#ffe9a0', a, font='Inter', bold=True, outline='#2a3a5a', ow=6)
            _text(ctx, sub, 540, y + 96, 42, '#f2f6ff', a, font='Kalam', bold=True)
        return
    fa = smooth(min(1.0, figures))
    if fa <= 0.01:
        return
    ctx.push_group()
    if mode == 'barter':
        _village_ground(ctx)
        people.person(ctx, WEAVER, 560, 1560, 0.62, t, arms='give', expr='happy', look=(0, 0.2))
        cloth(ctx, 650, 1560, 0.8)
        q = smooth(swap)
        people.person(ctx, FARMER, 230, 1800, 0.78, t, arms='offer' if q < 0.05 else 'down', expr='happy', look=(0.6, 0),
                      turn=0.3)
        people.person(ctx, POTTER, 850, 1800, 0.78, t, arms='offer' if q < 0.05 else 'down', expr='happy', look=(-0.6, 0),
                      turn=-0.3, flip_arms=True)
        sx = lerp(360, 720, q)
        sy = 1800 - math.sin(q * math.pi) * 180
        _sack(ctx, sx, sy, 120, 130, 'चावल')
        px = lerp(720, 360, q)
        py = 1800 - math.sin(q * math.pi) * 240
        pot(ctx, px, py, 1.0)
        if 0.02 < q < 0.98:
            _arrow(ctx, 360, 720, 1540, 0.6 * math.sin(q * math.pi), True)
    elif mode == 'cow':
        _village_ground(ctx)
        # the shoemaker's door, right
        ctx.rectangle(730, 1260, 300, 430)
        setc(ctx, (0.55, 0.36, 0.2, 0.9))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(4)
        ctx.stroke()
        _text(ctx, 'जूते', 880, 1220, 56, '#ffe9a0', font='Yatra One', outline='#3a2208', ow=5)
        for k in range(3):
            shoes(ctx, 800 + (k % 2) * 140, 1390 + k * 90, 0.7)
        people.person(ctx, COBBLER, 900, 1820, 0.74, t, arms='offer', expr='curious', look=(-0.7, 0), turn=-0.3,
                      flip_arms=True)
        shoes(ctx, 760, 1830, 0.9)
        cow(ctx, 270, 1830, 1.3, t, half=half)
        people.person(ctx, COWMAN, 640, 1830, 0.72, t, arms='point_r', expr='happy', look=(0.6, -0.1), turn=0.3)
        if bubble > 0.01:
            b = smooth(min(1, bubble))
            for k, (cx, cy, rr) in enumerate(((600, 1200, 14), (570, 1150, 22))):
                ellipse(ctx, cx, cy, rr, rr)
                setc(ctx, (1, 1, 1, 0.85 * b))
                ctx.fill()
            ellipse(ctx, 520, 1040, 120, 80)
            setc(ctx, (1, 1, 1, 0.9 * b))
            ctx.fill()
            ctx.save()
            ctx.push_group()
            shoes(ctx, 520, 1070, 0.8)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(b)
            ctx.restore()
    elif mode == 'history':
        st = stage
        cols = [(250, 'Cowries'), (540, 'Coins'), (830, 'Rupees')]
        for i, (cx, lab) in enumerate(cols):
            a = smooth(min(1, max(0, st - i) * 1.5))
            if a <= 0.01:
                continue
            _rr(ctx, cx - 135, 1160, 270, 460, 26)
            setc(ctx, (0.85, 0.92, 1.0, 0.12 * a))
            ctx.fill_preserve()
            setc(ctx, (0.85, 0.92, 1.0, 0.6 * a))
            ctx.set_line_width(4)
            ctx.stroke()
            _text(ctx, lab, cx, 1680, 50, '#ffe9a0', a, font='Kalam', bold=True)
            ctx.save()
            ctx.push_group()
            if i == 0:
                rnd = random.Random(2)
                for k in range(9):
                    cowrie(ctx, cx - 70 + (k % 3) * 70, 1260 + (k // 3) * 110 + rnd.uniform(-10, 10), 1.5,
                           rnd.uniform(-0.6, 0.6))
            elif i == 1:
                for k, (lbl, col, hole) in enumerate((('', '#c98a54', True), ('', '#d6b04a', False), ('', '#c9cfd6', True),
                                                      ('', '#b87333', False), ('', '#d6dbe0', False), ('', '#c98a54', True))):
                    small_coin(ctx, cx - 50 + (k % 2) * 100, 1270 + (k // 2) * 120, 1.6, lbl, col, hole=hole)
            else:
                note(ctx, cx, 1270, 0.95, '10', -0.08)
                note(ctx, cx, 1400, 0.95, '20', 0.06)
                for k, v in enumerate(('1', '2', '5')):
                    small_coin(ctx, cx - 80 + k * 80, 1540, 1.25, v)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(a)
            ctx.restore()
            if i < 2 and st > i + 1:
                aa = smooth(min(1, (st - i - 1) * 2))
                poly(ctx, [(cx + 140, 1370), (cx + 158, 1390), (cx + 140, 1410)])
                setc(ctx, (1, 0.92, 0.6, aa))
                ctx.fill()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(fa)


scisets.SETS.update(haat=(haat, None), fridge=(fridge, None), room=(room, None), chakkar=(chakkar, None))
PROPS['gullak'] = lambda ctx, x, y, sc, t=0.0: gullak(ctx, x, y, sc, t)
PROPS['tulsi'] = lambda ctx, x, y, sc, t=0.0: tulsi(ctx, x, y, sc, t)
PROPS['car'] = lambda ctx, x, y, sc, t=0.0: toy_car(ctx, x, y, sc, t=t)


from . import kamal_s1  # noqa: E402,F401  (episodes 2 to 10: Papa, the bank, the kitchen, the picture board)
