"""Vector art for the Whisker reel, drawn with pycairo."""
import math, random
import cairo

W, H = 1080, 1920
LINE = (0.17, 0.12, 0.10)


def hexc(h, a=1.0):
    h = h.lstrip('#')
    if len(h) == 3:
        h = ''.join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


def setc(ctx, c, a=None):
    if isinstance(c, str):
        c = hexc(c)
    if len(c) == 3:
        c = c + (1.0,)
    if a is not None:
        c = c[:3] + (a,)
    ctx.set_source_rgba(*c)


def mix(c1, c2, t):
    a = hexc(c1) if isinstance(c1, str) else c1
    b = hexc(c2) if isinstance(c2, str) else c2
    return tuple(a[i] * (1 - t) + b[i] * t for i in range(4))


def fill_stroke(ctx, fill, lw=4.0, line=LINE, stroke=True):
    setc(ctx, fill)
    if stroke:
        ctx.fill_preserve()
        setc(ctx, line)
        ctx.set_line_width(lw)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    else:
        ctx.fill()


def ellipse(ctx, x, y, rx, ry):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(max(rx, 0.01), max(ry, 0.01))
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()


def poly(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path()


def lin_grad(x0, y0, x1, y1, stops):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for o, c in stops:
        g.add_color_stop_rgba(o, *(hexc(c) if isinstance(c, str) else c))
    return g


def rad_grad(x, y, r0, r1, stops):
    g = cairo.RadialGradient(x, y, r0, x, y, r1)
    for o, c in stops:
        g.add_color_stop_rgba(o, *(hexc(c) if isinstance(c, str) else c))
    return g


# ---------------------------------------------------------------- palettes
WHISKER = dict(white_paws=True, whisker_len=95, body='#8d929c', shade='#6a6f7b', light='#b5b9c1', white='#f3efe6',
               eye='#e3a536', ear='#e8b4a8', stripe=None, notch=True, eye_size=1.0,
               head=1.0, line=(0.18, 0.15, 0.17))
TIGER = dict(body='#ee9440', shade='#c8692a', light='#f8b56a', white='#fbe8c4',
             eye='#f7d43a', ear='#f2b0a0', stripe='#9c4a18', notch=False, eye_size=1.35,
             head=1.12, line=(0.25, 0.12, 0.06))
MITHU = dict(body='#f4ede2', shade='#d9cbb8', light='#ffffff', white='#ffffff',
             eye='#6cc0d8', ear='#f2b4b0', stripe=None, notch=False, eye_size=1.2,
             head=1.05, line=(0.28, 0.2, 0.18), patches='#e39a4a')
KAALU = dict(dark_legs=True, body='#26242b', shade='#16151a', light='#45434d', white='#3a3842',
             eye='#f2c230', ear='#5a4048', stripe=None, notch=False, eye_size=1.05,
             head=1.0, line=(0.05, 0.05, 0.07))
MEGH = dict(body='#a9adb3', shade='#868b93', light='#c8ccd1', white='#e6e6e2',
            eye='#9fcf5a', ear='#d9a8a0', stripe='#8e939b', notch=True, eye_size=1.15,
            head=0.95, line=(0.2, 0.19, 0.22), thin=0.82)
SULTAN = dict(body='#fbf8f3', shade='#e3ddd3', light='#ffffff', white='#ffffff',
              eye='#5aa8e8', ear='#f4c0c0', stripe=None, notch=False, eye_size=1.1,
              head=1.1, line=(0.32, 0.27, 0.28), fluffy=True, collar='#2f6fd0', whisker_len=85)
BRUNO = dict(dark_whiskers=True, dark_legs=True, body='#3f3530', shade='#2a2320', light='#5e4f45', white='#b99a7a',
             eye='#b9d24a', ear='#7a5550', stripe=None, notch=True, eye_size=0.85,
             head=1.0, line=(0.08, 0.06, 0.05), scar=True)


# ---------------------------------------------------------------- cat parts
def _ears(ctx, P, hx, hy, hs, twitch=0.0, lw=4):
    for side in (-1, 1):
        tw = twitch if side == 1 else 0
        base_out = (hx + side * 62 * hs, hy - 18 * hs)
        base_in = (hx + side * 16 * hs, hy - 52 * hs)
        tip = (hx + side * (60 + tw * 8) * hs, hy - (96 - tw * 10) * hs)
        ctx.move_to(*base_out)
        ctx.curve_to(base_out[0] + side * 4 * hs, tip[1] + 30 * hs, tip[0], tip[1] + 6 * hs, *tip)
        ctx.curve_to(tip[0] - side * 12 * hs, tip[1] + 14 * hs, base_in[0] + side * 10 * hs,
                     base_in[1] - 6 * hs, *base_in)
        ctx.close_path()
        fill_stroke(ctx, P['body'], lw, P['line'])
        # inner
        ctx.move_to(hx + side * 52 * hs, hy - 30 * hs)
        ctx.line_to(tip[0] - side * 4 * hs, tip[1] + 18 * hs)
        ctx.line_to(hx + side * 26 * hs, hy - 52 * hs)
        ctx.close_path()
        setc(ctx, P['ear'])
        ctx.fill()
        if P.get('notch') and side == -1:
            # notch on left ear
            setc(ctx, (0, 0, 0, 0))
            ctx.save()
            ctx.set_operator(cairo.OPERATOR_CLEAR)
            ctx.restore()
            nx, ny = tip[0] + 10 * hs, tip[1] + 22 * hs
            ctx.move_to(nx - 2 * hs, ny - 8 * hs)
            ctx.line_to(nx + 10 * hs, ny)
            ctx.line_to(nx - 1 * hs, ny + 8 * hs)
            ctx.close_path()
            setc(ctx, P['line'])
            ctx.set_line_width(lw * 0.8)
            ctx.stroke()


def _eye(ctx, P, ex, ey, hs, openness, look, side, mood='calm'):
    es = P['eye_size']
    rx, ry = 15 * hs * es, 17 * hs * es
    if openness < 0.12:
        # closed eye: soft arc
        ctx.move_to(ex - rx, ey)
        ctx.curve_to(ex - rx * 0.4, ey + ry * 0.55, ex + rx * 0.4, ey + ry * 0.55, ex + rx, ey)
        setc(ctx, P['line'])
        ctx.set_line_width(4.5 * hs)
        ctx.stroke()
        return
    ry2 = ry * openness
    cy = ey + ry * (1 - openness) * 0.6
    ctx.save()
    ellipse(ctx, ex, cy, rx, ry2)
    ctx.clip_preserve()
    setc(ctx, '#fbf7ee')
    ctx.fill()
    # iris
    ix, iy = ex + look[0] * rx * 0.35, cy + look[1] * ry2 * 0.3
    ctx.set_source(rad_grad(ix, iy - ry * 0.3, 1, ry * 1.1,
                            [(0, mix(P['eye'], '#ffffff', 0.35)), (0.6, P['eye']),
                             (1, mix(P['eye'], '#5a3000', 0.5))]))
    ellipse(ctx, ix, iy, rx * 0.86, ry * 0.95)
    ctx.fill()
    # pupil
    setc(ctx, '#1a1210')
    pw = 0.28 if mood == 'calm' else 0.5
    ellipse(ctx, ix, iy, rx * pw, ry * 0.72)
    ctx.fill()
    # highlights
    setc(ctx, '#ffffff')
    ellipse(ctx, ix - rx * 0.3, iy - ry * 0.35, rx * 0.26, ry * 0.22)
    ctx.fill()
    ellipse(ctx, ix + rx * 0.3, iy + ry * 0.35, rx * 0.12, ry * 0.1)
    ctx.fill()
    ctx.restore()
    # upper lid line
    ctx.save()
    ctx.translate(ex, cy)
    ctx.scale(rx, max(ry2, 0.5))
    ctx.arc(0, 0, 1, math.pi * 1.05, math.pi * 1.95)
    ctx.restore()
    setc(ctx, P['line'])
    ctx.set_line_width(5 * hs)
    ctx.stroke()
    # lash flick
    ctx.move_to(ex + side * rx * 0.95, cy - ry2 * 0.35)
    ctx.line_to(ex + side * rx * 1.25, cy - ry2 * 0.55 - 3 * hs)
    ctx.set_line_width(3.5 * hs)
    ctx.stroke()


def draw_head(ctx, P, hx, hy, s, eye_open=1.0, look=(0, 0), mouth=0.0, twitch=0.0,
              tilt=0.0, mood='calm', brows=0.0, smile=0.0, eye_open_r=None):
    hs = s * P['head']
    lw = 4 * s
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(tilt)
    ctx.translate(-hx, -hy)
    _ears(ctx, P, hx, hy, hs, twitch, lw)
    if P.get('fluffy'):
        for k in range(14):
            a = math.pi * (0.05 + k / 13 * 0.9)
            for side in (-1, 1):
                cx_, cy_ = hx + side * math.cos(a - math.pi / 2) * 0, hy
                tx = hx + side * 78 * hs * math.sin(a)
                ty = hy + 60 * hs * math.cos(a) * -1 + 10 * hs
                ctx.move_to(hx + side * 60 * hs * math.sin(a), hy - 48 * hs * math.cos(a) + 10 * hs)
                ctx.line_to(tx + side * 22 * hs * math.sin(a), ty - 6 * hs)
                ctx.line_to(hx + side * 64 * hs * math.sin(a + 0.15), hy - 50 * hs * math.cos(a + 0.15) + 10 * hs)
                ctx.close_path()
                fill_stroke(ctx, P['body'], lw * 0.6, P['line'])
    # head shape with cheek fluff
    ctx.move_to(hx, hy - 58 * hs)
    ctx.curve_to(hx + 50 * hs, hy - 60 * hs, hx + 72 * hs, hy - 30 * hs, hx + 72 * hs, hy + 2 * hs)
    ctx.line_to(hx + 82 * hs, hy + 14 * hs)
    ctx.line_to(hx + 66 * hs, hy + 20 * hs)
    ctx.line_to(hx + 74 * hs, hy + 32 * hs)
    ctx.curve_to(hx + 52 * hs, hy + 52 * hs, hx + 26 * hs, hy + 58 * hs, hx, hy + 58 * hs)
    ctx.curve_to(hx - 26 * hs, hy + 58 * hs, hx - 52 * hs, hy + 52 * hs, hx - 74 * hs, hy + 32 * hs)
    ctx.line_to(hx - 66 * hs, hy + 20 * hs)
    ctx.line_to(hx - 82 * hs, hy + 14 * hs)
    ctx.line_to(hx - 72 * hs, hy + 2 * hs)
    ctx.curve_to(hx - 72 * hs, hy - 30 * hs, hx - 50 * hs, hy - 60 * hs, hx, hy - 58 * hs)
    ctx.close_path()
    path = ctx.copy_path()
    setc(ctx, P['body'])
    ctx.fill()
    # cel shading + muzzle, clipped to head
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    setc(ctx, P['shade'])
    ellipse(ctx, hx + 70 * hs, hy + 30 * hs, 50 * hs, 70 * hs)
    ctx.fill()
    setc(ctx, P['light'])
    ellipse(ctx, hx - 20 * hs, hy - 40 * hs, 40 * hs, 16 * hs)
    ctx.fill()
    setc(ctx, P['white'])
    ellipse(ctx, hx - 15 * hs, hy + 30 * hs, 26 * hs, 22 * hs)
    ctx.fill()
    ellipse(ctx, hx + 15 * hs, hy + 30 * hs, 26 * hs, 22 * hs)
    ctx.fill()
    ellipse(ctx, hx, hy + 52 * hs, 24 * hs, 14 * hs)
    ctx.fill()
    if P.get('stripe'):
        setc(ctx, P['stripe'])
        for dx, ln in ((-16, 26), (0, 32), (16, 26)):
            ctx.move_to(hx + dx * hs, hy - 58 * hs)
            ctx.line_to(hx + dx * hs * 0.8, hy - (58 - ln) * hs)
            ctx.set_line_width(7 * hs)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
        for side in (-1, 1):
            for k in range(3):
                yy = hy + (2 + k * 12) * hs
                ctx.move_to(hx + side * 74 * hs, yy)
                ctx.line_to(hx + side * 52 * hs, yy + 4 * hs)
                ctx.set_line_width(5 * hs)
                ctx.stroke()
    if P.get('patches'):
        setc(ctx, P['patches'])
        ellipse(ctx, hx - 45 * hs, hy - 35 * hs, 34 * hs, 26 * hs)
        ctx.fill()
    if P.get('scar'):
        setc(ctx, '#c79a8a')
        ctx.move_to(hx + 34 * hs, hy - 34 * hs)
        ctx.line_to(hx + 18 * hs, hy + 6 * hs)
        ctx.set_line_width(3.5 * hs)
        ctx.stroke()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, P['line'])
    ctx.set_line_width(lw)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    # eyes
    er = eye_open if eye_open_r is None else eye_open_r
    _eye(ctx, P, hx - 30 * hs, hy - 2 * hs, hs, eye_open, look, -1, mood)
    _eye(ctx, P, hx + 30 * hs, hy - 2 * hs, hs, er, look, 1, mood)
    if brows:
        setc(ctx, P['line'])
        ctx.set_line_width(4 * hs)
        for side in (-1, 1):
            ctx.move_to(hx + side * 44 * hs, hy - 30 * hs - brows * 4 * hs)
            ctx.line_to(hx + side * 16 * hs, hy - 24 * hs + brows * 6 * hs)
            ctx.stroke()
    # nose
    ny = hy + 22 * hs
    ctx.move_to(hx - 8 * hs, ny - 4 * hs)
    ctx.line_to(hx + 8 * hs, ny - 4 * hs)
    ctx.line_to(hx, ny + 5 * hs)
    ctx.close_path()
    fill_stroke(ctx, '#d9837a', 2.5 * hs, P['line'])
    # mouth
    setc(ctx, P['line'])
    ctx.set_line_width(3 * hs)
    if mouth > 0.08:
        mh = 14 * hs * mouth
        ctx.move_to(hx - 10 * hs, ny + 10 * hs)
        ctx.curve_to(hx - 8 * hs, ny + 10 * hs + mh, hx + 8 * hs, ny + 10 * hs + mh, hx + 10 * hs, ny + 10 * hs)
        ctx.close_path()
        setc(ctx, '#5a2420')
        ctx.fill_preserve()
        setc(ctx, P['line'])
        ctx.stroke()
        ctx.move_to(hx, ny + 5 * hs)
        ctx.line_to(hx, ny + 10 * hs)
        ctx.stroke()
    elif smile < -1:   # a clear little frown (smile below -1, to -2): sad or cross, readable on a phone
        d = min(-smile, 2) * 4 * hs
        ctx.move_to(hx, ny + 5 * hs)
        ctx.line_to(hx, ny + 10 * hs)
        ctx.move_to(hx - 12 * hs, ny + 11 * hs + d)
        ctx.curve_to(hx - 6 * hs, ny + 10 * hs, hx + 6 * hs, ny + 10 * hs, hx + 12 * hs, ny + 11 * hs + d)
        ctx.stroke()
    else:
        up = smile * 4 * hs
        ctx.move_to(hx, ny + 5 * hs)
        ctx.line_to(hx, ny + 10 * hs)
        ctx.curve_to(hx - 3 * hs, ny + 15 * hs, hx - 10 * hs, ny + 14 * hs - up, hx - 13 * hs, ny + 8 * hs - up)
        ctx.move_to(hx, ny + 10 * hs)
        ctx.curve_to(hx + 3 * hs, ny + 15 * hs, hx + 10 * hs, ny + 14 * hs - up, hx + 13 * hs, ny + 8 * hs - up)
        ctx.stroke()
    # whiskers
    setc(ctx, (0.85, 0.8, 0.7, 0.7) if P.get('dark_whiskers') else (1, 1, 1, 0.85))
    ctx.set_line_width(1.8 * hs)
    for side in (-1, 1):
        for k, ang in enumerate((-0.12, 0.02, 0.16)):
            x0, y0 = hx + side * 22 * hs, ny + 6 * hs + k * 3 * hs
            L = P.get('whisker_len', 70) * hs
            ctx.move_to(x0, y0)
            ctx.curve_to(x0 + side * L * 0.5, y0 + ang * L * 0.3, x0 + side * L * 0.8, y0 + ang * L,
                         x0 + side * L, y0 + ang * L * 1.4 + 6 * hs)
            ctx.stroke()
    ctx.restore()


def _tail(ctx, P, pts, width, s):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for col, w in ((P['line'], width + 8 * s), (P['body'], width)):
        ctx.move_to(*pts[0])
        ctx.curve_to(*pts[1], *pts[2], *pts[3])
        if len(pts) > 4:
            ctx.curve_to(*pts[4], *pts[5], *pts[6])
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    if P.get('stripe'):
        ctx.set_dash([10 * s, 18 * s])
        ctx.move_to(*pts[0])
        ctx.curve_to(*pts[1], *pts[2], *pts[3])
        if len(pts) > 4:
            ctx.curve_to(*pts[4], *pts[5], *pts[6])
        setc(ctx, P['stripe'])
        ctx.set_line_width(width * 0.9)
        ctx.stroke()
        ctx.set_dash([])


def lerp(a, b, k):
    return a + (b - a) * k


def smooth(k):
    k = min(max(k, 0), 1)
    return k * k * (3 - 2 * k)


def _body_edge(yy):
    """Half width of the sitting body, `yy` above the ground (cat units): where the outline really is."""
    a, b, c, e = ((40, 150), (70, 120), (98, 80), (90, 34)) if yy >= 34 else ((90, 34), (86, 8), (76, 0), (58, 0))
    lo, hi = 0.0, 1.0
    for _ in range(14):
        k = (lo + hi) / 2
        v = (1 - k) ** 3 * a[1] + 3 * (1 - k) ** 2 * k * b[1] + 3 * (1 - k) * k * k * c[1] + k ** 3 * e[1]
        lo, hi = (k, hi) if v > yy else (lo, k)
    return (1 - k) ** 3 * a[0] + 3 * (1 - k) ** 2 * k * b[0] + 3 * (1 - k) * k * k * c[0] + k ** 3 * e[0]


def foreleg(ctx, P, pts, s, paw=(19, 10), ang=0.0):
    """One front leg of a sitting cat, from the shoulder through `pts` (world units) to the paw at the last point: same
    colour, width and outline as the legs cat_sit draws. The shoulder end is left open so the leg grows out of the chest.
    Use it with cat_sit(hide_leg=side): a cat has two front legs, never three."""
    lw = 4 * s
    ctx.save()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    (x0, y0), (x1, y1) = pts[0], pts[1]
    k = 12 * s / max(math.hypot(x1 - x0, y1 - y0), 1e-6)
    for col, w, start in ((P['line'], 28 * s + lw * 0.8, pts[0]),
                          (P['body'] if P.get('dark_legs') else P['white'], 28 * s - lw * 0.8, (x0 - (x1 - x0) * k, y0 - (y1 - y0) * k))):
        ctx.move_to(*start)
        for q in pts[1:]:
            ctx.line_to(*q)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    ctx.translate(*pts[-1])
    ctx.rotate(ang)
    rx, ry = paw[0] * s, paw[1] * s
    ellipse(ctx, 0, 0, rx, ry)
    fill_stroke(ctx, P['light'] if P.get('dark_legs') else P['white'], lw * 0.8, P['line'])
    for k in (-1, 1):
        ctx.move_to(k * rx * 0.32, -ry * 0.1)
        ctx.line_to(k * rx * 0.32, ry * 0.75)
        ctx.set_line_width(2 * s)
        ctx.stroke()
    ctx.restore()


def bent_leg(sx, sy, px, py, bulge):
    """Shoulder to paw in one soft bend; `bulge` px to the left at the elbow (keep it small: a tight bend creases)."""
    ex, ey = (sx + px) / 2 - bulge * 2, (sy + py) / 2 + bulge
    return [((1 - k) ** 2 * sx + 2 * k * (1 - k) * ex + k * k * px, (1 - k) ** 2 * sy + 2 * k * (1 - k) * ey + k * k * py)
            for k in [i / 12 for i in range(13)]]


def cat_sit(ctx, P, x, y, s, t=0.0, eye_open=1.0, look=(0, 0), mouth=0.0, tail=0.0,
            tilt=0.0, mood='calm', head_dx=0.0, head_dy=0.0, brows=0.0, smile=0.0,
            breathe=1.0, eye_open_r=None, paw_raise=0.0, fur_spiky=0.0, hide_leg=0, point=0.0,
            tail_side=1):
    """Sitting cat facing viewer. (x, y) = ground centre. paw_raise 0..1 lifts his front leg on the left, bent at the elbow;
    point 0..1 stretches the one on the right up at the sky. hide_leg=-1/1 leaves a front leg out, for a prop that draws
    that same leg itself with foreleg() (a paw in a jar). tail_side=-1 puts the tail on the left."""
    lw = 4 * s
    b = 1 + 0.012 * math.sin(t * 2.2) * breathe
    # tail sweeping on the ground to the right
    sw = math.sin(t * 1.6 + tail) * 18 * s
    ts = tail_side * s
    _tail(ctx, P, [(x + 50 * ts, y - 14 * s), (x + 130 * ts, y + 4 * s), (x + 170 * ts, y - 20 * s + sw),
                   (x + 160 * ts, y - 70 * s + sw)], 24 * s, s)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(P.get('thin', 1.0) * (1.08 if P.get('fluffy') else 1.0), b)
    ctx.translate(-x, -y)
    # body
    ctx.move_to(x - 40 * s, y - 150 * s)
    ctx.curve_to(x - 70 * s, y - 120 * s, x - 98 * s, y - 80 * s, x - 90 * s, y - 34 * s)
    ctx.curve_to(x - 86 * s, y - 8 * s, x - 76 * s, y, x - 58 * s, y)
    ctx.line_to(x + 58 * s, y)
    ctx.curve_to(x + 76 * s, y, x + 86 * s, y - 8 * s, x + 90 * s, y - 34 * s)
    ctx.curve_to(x + 98 * s, y - 80 * s, x + 70 * s, y - 120 * s, x + 40 * s, y - 150 * s)
    ctx.close_path()
    path = ctx.copy_path()
    setc(ctx, P['body'])
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    setc(ctx, P['shade'])
    ellipse(ctx, x + 95 * s, y - 50 * s, 55 * s, 110 * s)
    ctx.fill()
    setc(ctx, P['white'])
    ellipse(ctx, x, y - 90 * s, 34 * s, 62 * s)
    ctx.fill()
    if P.get('stripe'):
        setc(ctx, P['stripe'])
        ctx.set_line_width(9 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for side in (-1, 1):
            for k in range(3):
                yy = y - (120 - k * 34) * s
                ctx.move_to(x + side * 98 * s, yy)
                ctx.curve_to(x + side * 80 * s, yy + 4 * s, x + side * 66 * s, yy + 10 * s,
                             x + side * 58 * s, yy + 20 * s)
                ctx.stroke()
    if fur_spiky:
        setc(ctx, P['light'])
        for k in range(6):
            xx = x + (-70 + k * 28) * s
            ctx.move_to(xx, y - 120 * s)
            ctx.line_to(xx + 6 * s, y - 100 * s)
            ctx.set_line_width(3 * s)
            ctx.stroke()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, P['line'])
    ctx.set_line_width(lw)
    ctx.stroke()
    # spiky wet fur, growing out of the outline
    if fur_spiky:
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        for side in (-1, 1):
            for k in range(4):
                h = 122 - k * 27
                pts = [(x + side * (_body_edge(h + a) + b) * s, y - (h + c) * s)
                       for a, b, c in ((9, -4, 9), (0, 15, 9), (-9, -4, -9))]
                ctx.move_to(*pts[0]); ctx.line_to(*pts[1]); ctx.line_to(*pts[2])
                setc(ctx, P['body'])
                ctx.fill_preserve()
                setc(ctx, P['line'])
                ctx.set_line_width(lw * 0.8)
                ctx.stroke()
    # front legs + paws
    for side in (-1, 1):
        lx = x + side * 24 * s
        if side == hide_leg or (side == 1 and point > 0.01):
            continue
        r = min(max(paw_raise, 0), 1.0) if side == -1 else 0
        if r > 0.01:
            px, py = lx - 40 * r * s, y - (6 + 50 * r) * s
            foreleg(ctx, P, bent_leg(lx, y - 78 * s, px, py, 5 * r * s), s, paw=(lerp(19, 17, r), lerp(10, 14, r)), ang=0.5 * r)
            continue
        ctx.move_to(lx - 14 * s, y - 80 * s)
        ctx.line_to(lx - 14 * s, y - 8 * s)
        ctx.line_to(lx + 14 * s, y - 8 * s)
        ctx.line_to(lx + 14 * s, y - 80 * s)
        setc(ctx, P['body'] if P.get('dark_legs') else P['white'])
        ctx.fill()
        ctx.move_to(lx - 14 * s, y - 70 * s)
        ctx.line_to(lx - 14 * s, y - 8 * s)
        ctx.move_to(lx + 14 * s, y - 70 * s)
        ctx.line_to(lx + 14 * s, y - 8 * s)
        setc(ctx, P['line'])
        ctx.set_line_width(lw * 0.8)
        ctx.stroke()
        ellipse(ctx, lx, y - 6 * s, 19 * s, 10 * s)
        fill_stroke(ctx, P['light'] if P.get('dark_legs') else P['white'], lw * 0.8, P['line'])
        for k in (-1, 1):
            ctx.move_to(lx + k * 6 * s, y - 12 * s)
            ctx.line_to(lx + k * 6 * s, y - 2 * s)
            ctx.set_line_width(2 * s)
            ctx.stroke()
    ctx.restore()
    draw_head(ctx, P, x + head_dx * s, y - 205 * s * b + head_dy * s, s, eye_open, look, mouth,
              twitch=max(0, math.sin(t * 0.9) ** 30), tilt=tilt, mood=mood, brows=brows,
              smile=smile, eye_open_r=eye_open_r)
    if P.get('collar'):
        cy = y - 205 * s * b + head_dy * s + 58 * s * P['head']
        ctx.move_to(x - 44 * s, cy - 6 * s)
        ctx.curve_to(x - 20 * s, cy + 10 * s, x + 20 * s, cy + 10 * s, x + 44 * s, cy - 6 * s)
        setc(ctx, P['collar'])
        ctx.set_line_width(14 * s)
        ctx.stroke()
        ellipse(ctx, x, cy + 16 * s, 11 * s, 11 * s)
        ctx.set_source(rad_grad(x - 3 * s, cy + 12 * s, 1, 12 * s, [(0, '#ffffff'), (0.5, '#c9ced6'), (1, '#7d8590')]))
        ctx.fill_preserve()
        setc(ctx, P['line'])
        ctx.set_line_width(2 * s)
        ctx.stroke()
    if point > 0.01:       # last, so the raised paw passes in front of the cheek
        r = smooth(point)
        a = lerp(math.pi / 2, -0.95, r) + math.sin(t * 1.7) * 0.012 * r
        L = lerp(72, 104, r) * s
        sx, sy = x + 24 * s, y - 78 * s
        foreleg(ctx, P, [(sx, sy), (sx + math.cos(a) * L, sy + math.sin(a) * L)], s, paw=(lerp(19, 16, r), lerp(10, 15, r)),
                ang=a - math.pi / 2)


def cat_curl(ctx, P, x, y, s, t=0.0, eye_open=0.0, eye_open_r=None, mouth=0.0, head_lift=0.0,
             look=(0, 0), smile=0.0):
    """Cat lying curled, head on the left. (x, y) = ground centre."""
    lw = 4 * s
    br = 1 + 0.02 * math.sin(t * 1.6)
    # body
    ctx.save()
    ctx.translate(x, y - 58 * s)
    ctx.scale(1, br)
    ellipse(ctx, 20 * s, 0, 140 * s, 60 * s)
    ctx.restore()
    path = ctx.copy_path()
    setc(ctx, P['body'])
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    setc(ctx, P['shade'])
    ellipse(ctx, x + 40 * s, y + 10 * s, 160 * s, 45 * s)
    ctx.fill()
    setc(ctx, P['light'])
    ellipse(ctx, x + 30 * s, y - 108 * s, 90 * s, 16 * s)
    ctx.fill()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, P['line'])
    ctx.set_line_width(lw)
    ctx.stroke()
    # back leg hint
    ctx.arc(x + 95 * s, y - 40 * s, 40 * s, math.pi * 0.9, math.pi * 1.8)
    ctx.set_line_width(lw * 0.8)
    ctx.stroke()
    # tail wrapping along front
    sw = math.sin(t * 1.2) * 6 * s
    _tail(ctx, P, [(x + 150 * s, y - 40 * s), (x + 150 * s, y + 6 * s), (x + 40 * s, y + 4 * s + sw),
                   (x - 60 * s, y - 4 * s)], 26 * s, s)
    # front paws
    for k in range(2):
        ellipse(ctx, x - 60 * s + k * 34 * s, y - 8 * s, 22 * s, 11 * s)
        fill_stroke(ctx, P['white'], lw * 0.8, P['line'])
    draw_head(ctx, P, x - 112 * s, y - 92 * s - head_lift * 40 * s, s * 0.95, eye_open, look, mouth,
              tilt=-0.12 + head_lift * 0.1, eye_open_r=eye_open_r, smile=smile)


def cat_walk(ctx, P, x, y, s, t=0.0, phase=0.0, speed=1.0, eye_open=1.0, mouth=0.0,
             head_down=0.0, tail_up=1.0, run=0.0, face=1, swagger=0.0):
    """Side-view walking cat facing right (face=1) or left (-1). (x,y) ground centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(face * s, s)
    lw = 4
    ph = phase
    bob = math.sin(ph * 2) * (6 + run * 8)
    # far legs (darker)
    legs = [(-60, 0.0), (55, math.pi)]
    def leg(lx, off, col, far):
        a = math.sin(ph + off + (0.5 if far else 0)) * (0.35 + run * 0.45)
        ctx.save()
        ctx.translate(lx, -100 + bob)
        ctx.rotate(a)
        ctx.move_to(-13, 0)
        ctx.line_to(-11, 92)
        ctx.curve_to(-11, 104, 18, 104, 16, 94)
        ctx.line_to(13, 0)
        ctx.close_path()
        fill_stroke(ctx, col, lw, P['line'])
        ctx.restore()
    for lx, off in legs:
        leg(lx + 10, off + math.pi, P['shade'], True)
    # tail
    tw = math.sin(ph * 0.5 + 1) * 12
    _tail(ctx, P, [(-95, -120 + bob), (-150, -140 + bob), (-150 - 10 * (1 - tail_up), -200 * tail_up - 60 + bob + tw),
                   (-120, -230 * tail_up - 40 + bob + tw)], 24, 1)
    # body
    ellipse(ctx, 0, -125 + bob, 108, 52 - swagger * -6)
    path = ctx.copy_path()
    setc(ctx, P['body'])
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    setc(ctx, P['shade'])
    ellipse(ctx, 0, -70 + bob, 120, 30)
    ctx.fill()
    setc(ctx, P['light'] if P.get('dark_legs') else P['white'])
    ellipse(ctx, 40, -80 + bob, 60, 18)
    ctx.fill()
    if P.get('stripe'):
        setc(ctx, P['stripe'])
        ctx.set_line_width(10)
        for k in range(4):
            xx = -70 + k * 38
            ctx.move_to(xx, -178 + bob)
            ctx.curve_to(xx + 8, -150 + bob, xx - 4, -130 + bob, xx + 4, -112 + bob)
            ctx.stroke()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, P['line'])
    ctx.set_line_width(lw)
    ctx.stroke()
    for lx, off in legs:
        leg(lx, off, P['white'] if P.get('white_paws') else P['body'], False)
    ctx.restore()
    # head drawn un-mirrored for correct features, offset to front
    hx = x + face * 112 * s
    hy = y - (178 - head_down * 110) * s + bob * s
    draw_head(ctx, P, hx, hy, s * 0.92, eye_open, (face * 0.8, head_down * 0.6), mouth,
              tilt=face * (0.15 + head_down * 0.5), mood='alert' if run else 'calm')


# ---------------------------------------------------------------- props
def drum(ctx, x, y, s, col='#2f6fa8'):
    w, h = 120 * s, 210 * s
    ctx.rectangle(x - w, y - h, 2 * w, h)
    ctx.set_source(lin_grad(x - w, 0, x + w, 0, [(0, mix(col, '#0a1530', .45)), (0.35, mix(col, '#ffffff', .25)),
                                               (0.6, col), (1, mix(col, '#0a1530', .6))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    for yy in (0.28, 0.62):
        ctx.move_to(x - w, y - h * yy)
        ctx.curve_to(x - w * 0.3, y - h * yy + 10 * s, x + w * 0.3, y - h * yy + 10 * s, x + w, y - h * yy)
        setc(ctx, mix(col, '#0a1530', .5))
        ctx.set_line_width(6 * s)
        ctx.stroke()
    # rust
    rnd = random.Random(int(x))
    for _ in range(12):
        setc(ctx, '#9a5a2c', 0.35)
        ellipse(ctx, x + rnd.uniform(-w, w) * 0.9, y - rnd.uniform(0, h), rnd.uniform(4, 16) * s, rnd.uniform(3, 10) * s)
        ctx.fill()
    # lid with dent and water
    ellipse(ctx, x, y - h, w, 26 * s)
    fill_stroke(ctx, mix(col, '#ffffff', 0.15), 4)
    ellipse(ctx, x + 10 * s, y - h, w * 0.6, 12 * s)
    setc(ctx, '#ffe2b0', 0.5)
    ctx.fill()


def dustbin(ctx, x, y, s, col='#3f7d4a'):
    w0, w1, h = 85 * s, 70 * s, 190 * s
    poly(ctx, [(x - w0, y - h), (x + w0, y - h), (x + w1, y), (x - w1, y)])
    ctx.set_source(lin_grad(x - w0, 0, x + w0, 0, [(0, mix(col, '#000', .5)), (0.4, mix(col, '#fff', .2)), (1, mix(col, '#000', .55))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    for k in range(5):
        xx = x - w0 * 0.7 + k * w0 * 0.35
        ctx.move_to(xx, y - h + 20 * s)
        ctx.line_to(xx * 0.98 + x * 0.02, y - 18 * s)
        setc(ctx, mix(col, '#000', .4))
        ctx.set_line_width(5 * s)
        ctx.stroke()
    # lid ajar + garbage
    ctx.save()
    ctx.translate(x - w0, y - h)
    ctx.rotate(-0.25)
    ctx.rectangle(-4 * s, -18 * s, 2 * w0 + 10 * s, 18 * s)
    fill_stroke(ctx, mix(col, '#fff', .1), 4)
    ctx.restore()
    setc(ctx, '#d8cdb0')
    ellipse(ctx, x + 20 * s, y - h - 4 * s, 26 * s, 12 * s)
    ctx.fill()
    setc(ctx, '#b84a3a')
    ellipse(ctx, x - 20 * s, y - h - 2 * s, 18 * s, 9 * s)
    ctx.fill()


def crate(ctx, x, y, w, h, col='#a5774a'):
    ctx.rectangle(x, y - h, w, h)
    fill_stroke(ctx, col, 4)
    setc(ctx, mix(col, '#000', .35))
    ctx.set_line_width(4)
    for k in range(1, 4):
        ctx.move_to(x, y - h * k / 4)
        ctx.line_to(x + w, y - h * k / 4)
    ctx.move_to(x, y)
    ctx.line_to(x + w, y - h)
    ctx.stroke()


def tea_stall(ctx, x, y, s, t=0.0):
    # counter
    ctx.rectangle(x - 150 * s, y - 170 * s, 300 * s, 170 * s)
    ctx.set_source(lin_grad(0, y - 170 * s, 0, y, [(0, '#8a4b2a'), (1, '#4d2716')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    # awning stripes
    for k in range(6):
        poly(ctx, [(x - 170 * s + k * 57 * s, y - 360 * s), (x - 113 * s + k * 57 * s, y - 360 * s),
                   (x - 113 * s + k * 57 * s, y - 310 * s), (x - 170 * s + k * 57 * s, y - 300 * s)])
        fill_stroke(ctx, '#d84b3a' if k % 2 == 0 else '#f2e2c4', 3)
    # posts
    for px in (-150, 140):
        ctx.rectangle(x + px * s, y - 310 * s, 10 * s, 140 * s)
        fill_stroke(ctx, '#5a3a20', 3)
    # kettle, glasses, stove glow
    setc(ctx, '#ff9a3a', 0.6)
    ellipse(ctx, x - 70 * s, y - 175 * s, 50 * s, 12 * s)
    ctx.fill()
    ellipse(ctx, x - 70 * s, y - 215 * s, 34 * s, 30 * s)
    fill_stroke(ctx, '#c9a55a', 3)
    ctx.move_to(x - 40 * s, y - 220 * s)
    ctx.line_to(x - 15 * s, y - 240 * s)
    setc(ctx, LINE)
    ctx.set_line_width(5 * s)
    ctx.stroke()
    for k in range(4):
        ctx.rectangle(x + (10 + k * 26) * s, y - 200 * s, 18 * s, 28 * s)
        fill_stroke(ctx, (1, 0.95, 0.85, 0.65), 2)
        setc(ctx, '#c47a3a', 0.9)
        ctx.rectangle(x + (10 + k * 26) * s, y - 188 * s, 18 * s, 16 * s)
        ctx.fill()
    # steam
    for k in range(3):
        ph = t * 0.6 + k * 0.33
        f = ph % 1
        setc(ctx, (1, 1, 1, 0.25 * (1 - f)))
        ellipse(ctx, x - 20 * s + math.sin(ph * 6) * 10 * s, y - 250 * s - f * 120 * s, (10 + f * 30) * s, (8 + f * 20) * s)
        ctx.fill()
    # brass tap on wall pipe
    ctx.rectangle(x + 165 * s, y - 330 * s, 14 * s, 200 * s)
    fill_stroke(ctx, '#7a7a74', 3)
    ctx.rectangle(x + 150 * s, y - 140 * s, 40 * s, 14 * s)
    fill_stroke(ctx, '#c9a24a', 3)


def tap_drip(ctx, x, y, s, t, rate=0.9):
    f = (t * rate) % 1
    if f < 0.55:
        r = 4 + f * 8
        setc(ctx, '#cfe6f0', 0.9)
        ellipse(ctx, x, y + r * s * 0.6, r * s * 0.6, r * s * 0.8)
        ctx.fill()
    else:
        g = (f - 0.55) / 0.45
        setc(ctx, '#cfe6f0', 0.9)
        ellipse(ctx, x, y + (10 + g * g * 120) * s, 5 * s, 8 * s)
        ctx.fill()


def scrap_pile(ctx, x, y, s):
    rnd = random.Random(7)
    cols = ['#6b5a4a', '#7c6a52', '#545a5e', '#8a6c4a', '#5c4a3c', '#9a8a6a']
    for k in range(26):
        cx = x + rnd.uniform(-170, 170) * s
        cy = y - rnd.uniform(0, 170) * s * (1 - abs(cx - x) / (200 * s))
        w = rnd.uniform(30, 90) * s
        h = rnd.uniform(14, 40) * s
        ctx.save()
        ctx.translate(cx, cy)
        ctx.rotate(rnd.uniform(-0.6, 0.6))
        ctx.rectangle(-w / 2, -h / 2, w, h)
        fill_stroke(ctx, rnd.choice(cols), 3)
        ctx.restore()
    # tyre
    ellipse(ctx, x + 90 * s, y - 50 * s, 55 * s, 55 * s)
    fill_stroke(ctx, '#2a2626', 4)
    ellipse(ctx, x + 90 * s, y - 50 * s, 25 * s, 25 * s)
    fill_stroke(ctx, '#5a4a3a', 3)


def fresh_fish(ctx, x, y, s=1.0, part='whole'):
    """A small silver fish, not eaten yet; part = 'whole', 'head' half or 'tail' half. (x, y) = middle."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    x0, x1 = {'whole': (-90, 90), 'head': (-90, 0), 'tail': (0, 90)}[part]
    ctx.save()
    ctx.rectangle(x0, -60, x1 - x0, 120)
    ctx.clip()
    ctx.move_to(44, 0)
    ctx.line_to(80, -24)
    ctx.curve_to(70, -8, 70, 8, 80, 24)
    ctx.close_path()
    fill_stroke(ctx, '#7fa3b5', 4)
    ctx.move_to(-66, 0)
    ctx.curve_to(-44, -38, 14, -36, 50, -2)
    ctx.curve_to(14, 34, -44, 34, -66, 0)
    fill_stroke(ctx, '#a9c6d3', 4)
    ctx.move_to(-56, 6)
    ctx.curve_to(-34, 28, 12, 26, 38, 4)
    ctx.curve_to(6, 14, -30, 14, -56, 6)
    setc(ctx, '#e6f1f4')
    ctx.fill()
    setc(ctx, '#7fa3b5')
    ctx.set_line_width(3)
    for k in (-18, 0, 18):
        ctx.move_to(k, -12)
        ctx.curve_to(k + 8, -6, k + 8, 4, k, 10)
        ctx.stroke()
    setc(ctx, '#ffffff')
    ellipse(ctx, -44, -5, 7, 7)
    ctx.fill()
    setc(ctx, '#111')
    ellipse(ctx, -44, -5, 3.5, 3.5)
    ctx.fill()
    ctx.restore()
    if part != 'whole':   # the clean cut
        setc(ctx, '#f6dcc8')
        ellipse(ctx, 0, -1, 7, 28)
        ctx.fill_preserve()
        setc(ctx, '#3a2420')
        ctx.set_line_width(4)
        ctx.stroke()
    ctx.restore()


def fish_head(ctx, x, y, s, eaten=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if eaten < 1:
        ctx.move_to(-40, 0)
        ctx.curve_to(-30, -28, 20, -26, 34, -6)
        ctx.line_to(34, 6)
        ctx.curve_to(20, 22, -30, 24, -40, 0)
        fill_stroke(ctx, '#b8c4c8', 3)
        setc(ctx, '#e8eef0')
        ellipse(ctx, -18, -4, 7, 7)
        ctx.fill()
        setc(ctx, '#111')
        ellipse(ctx, -18, -4, 3, 3)
        ctx.fill()
    # bones
    setc(ctx, '#efe8da')
    ctx.set_line_width(3)
    ctx.move_to(30, 0)
    ctx.line_to(90, 0)
    for k in range(5):
        ctx.move_to(40 + k * 11, -10)
        ctx.line_to(40 + k * 11, 10)
    ctx.stroke()
    ctx.restore()


def crow(ctx, x, y, s, t, landed=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    flap = (1 - landed) * math.sin(t * 18) * 0.9
    setc(ctx, '#1c1c22')
    ellipse(ctx, 0, -30, 34, 20)
    ctx.fill()
    ellipse(ctx, 30, -48, 14, 13)
    ctx.fill()
    poly(ctx, [(42, -50), (62, -45), (42, -42)])
    ctx.fill()
    poly(ctx, [(-28, -34), (-62, -24), (-60, -16), (-26, -24)])
    ctx.fill()
    ctx.save()
    ctx.translate(-4, -38)
    ctx.rotate(-0.3 - flap)
    poly(ctx, [(0, 0), (-50, -14 - 30 * abs(flap)), (-36, 6)])
    setc(ctx, '#2c2c36')
    ctx.fill()
    ctx.restore()
    setc(ctx, '#ffffff')
    ellipse(ctx, 33, -51, 2.5, 2.5)
    ctx.fill()
    setc(ctx, '#1c1c22')
    ctx.set_line_width(3)
    ctx.move_to(-4, -12)
    ctx.line_to(-6, 0)
    ctx.move_to(8, -12)
    ctx.line_to(8, 0)
    ctx.stroke()
    ctx.restore()
