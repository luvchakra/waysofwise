"""The gecko, the cat and the moth, in clay. The gecko is seen flat on the wall, head up; (x, y) is his middle."""
import math
import random
from clay import blob, fill, stroke, bez, taper, mix, lerp, clamp, rrect

CLAY, GREEN, LITE, SPOT = '#d9c7ad', '#79c95a', '#c5ec9f', '#f59a3c'
INK, GOLD = '#20162e', '#ffc42e'
STRIDE = 120.0

BASE = dict(x=540, y=1010, s=1.35, ang=0.0, pads=0.0, eyes=0.0, c_leg=0.0, c_head=0.0, c_body=0.0, c_tail=0.0, spots=0.0,
            dist=0.0, gait=0.0, curl=(0, 0, 0, 0), smile=0.6, open=0.0, look=(0, 0), pupil=0.35, tail=1.0, wig=0.1,
            t=0.0, lick=0.0, wipe=0.0, worry=0.0, wave=0.0, hop=0.0, pull=0.0, cheeks=0.0, dust=0.0, squash=0.0, slip=0.0,
            spark=0.0, tailx=0.0)


def head_path(c, hy):
    c.move_to(0, hy - 66)
    c.curve_to(62, hy - 68, 92, hy - 14, 84, hy + 24)
    c.curve_to(74, hy + 62, 34, hy + 74, 0, hy + 74)
    c.curve_to(-34, hy + 74, -74, hy + 62, -84, hy + 24)
    c.curve_to(-92, hy - 14, -62, hy - 68, 0, hy - 66)
    c.close_path()


def draw_tail(c, x, y, t, wig, n, col, spots=0.0, side=0.0):
    """n: length 0..1. The tail hangs down from (x, y)."""
    if n < 0.03:
        return
    a, b = math.sin(t * 6.5) * 95 * wig, math.sin(t * 6.5 - 1.3) * 150 * wig
    L = 240 * n
    pts = bez([(x, y), (x + a * 0.35, y + L * 0.38), (x + 34 * n + a + side * 0.4, y + L * 0.62), (x - 20 * n + b + side, y + L)])
    taper(c, pts, 52, lerp(40, 13, clamp(n * 1.3)), col)
    if spots > 0.02:
        for i in (6, 12, 18, 23):
            blob(c, *pts[i], (13 - i * 0.35) * spots, 7 * spots)
            fill(c, SPOT, 0.9)


def feet(g):
    """Local positions of the four feet: front left, front right, back left, back right -> (x, y, lift)."""
    out = []
    for k, (ly, side) in enumerate(((-48, -1), (-48, 1), (58, -1), (58, 1))):
        front = ly < 0
        fx, fy, lift = side * 118, ly + (-58 if front else 62), 0.0
        if g['gait']:
            p = (g['dist'] / STRIDE + (0 if k in (0, 3) else 0.5)) % 1
            half = STRIDE * 0.3 / g['s'] * g['gait']
            if p < 0.6:
                fy += lerp(-half, half, p / 0.6)
            else:
                u = (p - 0.6) / 0.4
                fy += lerp(half, -half, u * u * (3 - 2 * u))
                lift = math.sin(math.pi * u)
        if g['wave'] and k == 1:
            fx, fy = lerp(fx, side * 138, g['wave']), lerp(fy, ly - 118 + math.sin(g['t'] * 11) * 15, g['wave'])
        fy += g['slip'] * (14 if k in (0, 3) else -10) * math.sin(g['t'] * 9)
        out.append((fx, fy, lift))
    return out


def draw_foot(c, x, y, ang, pads, curl, col, pad_col):
    if pads < 0.02:                      # smooth round feet, no toes yet
        blob(c, x, y, 25, 23)
        fill(c, col)
        return
    blob(c, x, y, 21, 21)
    fill(c, col)
    for k in range(5):
        a = ang + (k - 2) * 0.6
        n = (18 + 32 * pads) * (1 - 0.45 * curl)
        tx, ty = x + math.cos(a) * n, y + math.sin(a) * n
        stroke(c, [(x, y), (tx, ty)], 12, col)
        r = 5 + 9.5 * pads
        blob(c, tx, ty, r * (1 - 0.1 * curl), r * (1 - 0.35 * curl), a + math.pi / 2)
        fill(c, mix(col, pad_col, 0.85 * pads))


def gecko(cl, **kw):
    g = {**BASE, **kw}
    t = g['t']

    def place(f):
        def d(c):
            c.translate(g['x'], g['y'] + g['hop'])
            c.rotate(g['ang'] + 0.05 * g['gait'] * math.sin(2 * math.pi * g['dist'] / STRIDE))
            c.scale(g['s'] * (1 + 0.12 * g['squash']), g['s'] * (1 - 0.12 * g['squash']))
            f(c)
        return d
    leg, body, head, tail = (mix(CLAY, GREEN, g[k]) for k in ('c_leg', 'c_body', 'c_head', 'c_tail'))
    F = feet(g)
    cl.add(place(lambda c: draw_tail(c, 0, 84, t, g['wig'], g['tail'], tail, g['spots'], g['tailx'])), 13)

    def legs(c):
        for k, (fx, fy, lift) in enumerate(F):
            side, front = (-1 if k % 2 == 0 else 1), k < 2
            ly = -48 if front else 58
            stroke(c, [(side * 26, ly), (side * (92 + 10 * g['pull']), ly + (4 if front else -2) + (fy - ly) * 0.18), (fx, fy)], 31, leg, curve=True)
        for k, (fx, fy, lift) in enumerate(F):
            side, front = (-1 if k % 2 == 0 else 1), k < 2
            a = -math.pi / 2 + side * 0.45 if front else math.pi / 2 - side * 0.45
            draw_foot(c, fx, fy, a, g['pads'], max(lift, g['curl'][k]), leg, LITE)
    cl.add(place(legs), 8, 0.8)

    def torso(c):
        br = 1 + 0.02 * math.sin(t * 2.6)
        c.move_to(0, -112)
        c.curve_to(66 * br, -104, 72 * br, -8, 54, 54)
        c.curve_to(42, 98, 18, 108, 0, 108)
        c.curve_to(-18, 108, -42, 98, -54, 54)
        c.curve_to(-72 * br, -8, -66 * br, -104, 0, -112)
        c.close_path()
        fill(c, body)
        r = random.Random(4)
        if g['spots'] > 0.02:
            for i in range(13):
                y = -70 + i * 13
                blob(c, (-1) ** i * r.uniform(8, 38), y, r.uniform(7, 11) * g['spots'], r.uniform(6, 9) * g['spots'])
                fill(c, SPOT, 0.95)
    cl.add(place(torso), 26)

    hy = -158
    cl.add(place(lambda c: (head_path(c, hy), fill(c, head))), 26)

    def snout(c):
        for s in (-1, 1):
            blob(c, s * 11, hy - 48, 3.6, 2.8)
            fill(c, INK, 0.75)
            if g['c_head'] > 0.3 or g['cheeks']:
                blob(c, s * (56 + 8 * g['cheeks']), hy + 34, 13 + 16 * g['cheeks'], 9 + 14 * g['cheeks'])
                fill(c, '#ff8f7a', 0.45)
        sm, o = g['smile'], g['open']
        y0 = hy + 34
        if o > 0.04:
            c.move_to(-30, y0 - 4 * sm)
            c.curve_to(-20, y0 + 10 + 40 * o, 20, y0 + 10 + 40 * o, 30, y0 - 4 * sm)
            c.curve_to(14, y0 + 6, -14, y0 + 6, -30, y0 - 4 * sm)
            c.close_path()
            fill(c, '#7a1f38')
        else:
            stroke(c, [(-34, y0 - 7 * sm), (0, y0 + 15 * sm), (34, y0 - 7 * sm)], 5.5, INK, 0.85, curve=True)
    cl.add(place(snout))

    e = g['eyes']
    r = lerp(12, 37, e)
    ex, ey = lerp(40, 58, clamp(e)), hy - lerp(12, 20, clamp(e))
    if e > 0.05:                         # the eye sockets
        cl.add(place(lambda c: [(blob(c, s * ex, ey, r + 8, r + 8), fill(c, head)) for s in (-1, 1)]), 9)

    def eyes(c):
        for s in (-1, 1):
            x = s * ex
            if e < 0.05:
                blob(c, x, ey, r, r)
                fill(c, INK)
                blob(c, x + 4, ey - 4, 3.6, 3.6)
                fill(c, '#ffffff')
                continue
            blob(c, x, ey, r, r)
            fill(c, mix(INK, GOLD, clamp(e * 2)))
            blob(c, x, ey + r * 0.28, r * 0.72, r * 0.6)
            fill(c, '#ffe37a', 0.55)
            px, py = x + g['look'][0] * r * 0.3, ey + g['look'][1] * r * 0.3
            blob(c, px, py, r * lerp(0.16, 0.68, g['pupil']), r * 0.76)
            fill(c, '#120b1c')
            blob(c, px + r * 0.24, py - r * 0.34, r * 0.21, r * 0.21)
            fill(c, '#ffffff')
            blob(c, px - r * 0.2, py + r * 0.36, r * 0.1, r * 0.1)
            fill(c, '#ffffff', 0.8)
        if g['dust'] > 0.02:
            q = random.Random(2)
            for i in range(9):
                blob(c, ex + q.uniform(-0.6, 0.6) * r, ey + q.uniform(-0.6, 0.6) * r, q.uniform(4, 8), q.uniform(3.5, 7))
                fill(c, q.choice(['#a08d78', '#8a7763', '#b9a78f']), g['dust'])
    cl.add(place(eyes), 7 if e > 0.05 else 3, 0.55)
    if g['worry'] > 0.05:
        cl.add(place(lambda c: [stroke(c, [(s * (ex + 24), ey - r - 12), (s * (ex - 18), ey - r - 24)], 8, mix(head, INK, 0.55), g['worry']) for s in (-1, 1)]))
    if g['lick'] > 0.02:                 # a long pink tongue, out of the mouth and round to his own eye
        def tongue(c):
            u = g['lick']
            end = (ex + g['wipe'] * 17, ey + 12 - 24 * abs(g['wipe']))
            pts = bez([(6, hy + 40), (52, hy + 104), (124, hy + 40), end], 30)
            n = max(2, int(len(pts) * u))
            taper(c, pts[:n], 24, 30, '#ff7d95')
        cl.add(place(tongue), 7)


def cat(cl, x, y, t, look=(0, 0), reach=None, up=1.0, glee=0.0, paw2=0.0):
    """A soft grey-violet cat, seen from the front, rising from behind the shelf. reach: where her paw holds the tail."""
    fur, dark, pale = '#8d7fb8', '#6f619c', '#efe6ff'
    y += (1 - up) * 560

    def bodyf(c):
        c.move_to(x - 135, y + 620)
        c.curve_to(x - 160, y + 260, x - 110, y + 110, x, y + 100)
        c.curve_to(x + 110, y + 110, x + 160, y + 260, x + 135, y + 620)
        c.close_path()
        fill(c, fur)
        blob(c, x, y + 330, 70, 130)
        fill(c, pale)
    if reach:
        rx, ry = reach
        cl.add(lambda c: stroke(c, [(x + 70, y + 215), (max(x + 225, rx - 30), max(y + 200, ry + 130)), (rx, ry + 16)], 68, fur, curve=True), 16)
    cl.add(bodyf, 40)
    cl.add(lambda c: (stroke(c, [(x - 84, y + 230), (x - 112, y + 330), (x - 80, y + 430)], 62, fur, curve=True),
                      blob(c, x - 78, y + 436, 42, 34), fill(c, pale)), 16)

    def headf(c):
        for s in (-1, 1):
            c.move_to(x + s * 128, y - 20)
            c.line_to(x + s * 122, y - 178)
            c.line_to(x + s * 22, y - 104)
            c.close_path()
            c.set_line_width(26)
            c.set_line_join(1)
            c.set_source_rgb(*mix(fur, fur, 0))
            c.stroke_preserve()
            c.fill()
        blob(c, x, y, 150, 124)
        fill(c, fur)
    cl.add(headf, 30)

    def face(c):
        for s in (-1, 1):
            c.move_to(x + s * 106, y - 82)
            c.line_to(x + s * 106, y - 148)
            c.line_to(x + s * 58, y - 108)
            c.close_path()
            fill(c, '#f4a9bd')
        for d in (-34, 0, 34):
            stroke(c, [(x + d, y - 112), (x + d * 0.8, y - 80)], 12, dark)
        blob(c, x, y + 48, 66, 42)
        fill(c, pale)
        for s in (-1, 1):
            blob(c, x + s * 62, y - 10, 37, 40)
            fill(c, '#ffffff')
            blob(c, x + s * 62 + look[0] * 13, y - 10 + look[1] * 15, 24, 28)
            fill(c, '#2c8f6d')
            blob(c, x + s * 62 + look[0] * 15, y - 10 + look[1] * 17, 14, 21)
            fill(c, INK)
            blob(c, x + s * 62 + look[0] * 15 + 7, y - 20 + look[1] * 17, 6, 6)
            fill(c, '#ffffff')
            for k in (-1, 0, 1):
                stroke(c, [(x + s * 78, y + 44 + k * 9), (x + s * 172, y + 38 + k * 24)], 3.5, '#ffffff', 0.8)
        blob(c, x, y + 30, 15, 10)
        fill(c, '#e0607e')
        for s in (-1, 1):
            stroke(c, [(x, y + 40), (x + s * 16, y + 66), (x + s * 38, y + 52 - 8 * glee)], 5, INK, 0.85, curve=True)
    cl.add(face)
    if not reach:                        # when she reaches, paw() is drawn later, in front of the tail
        cl.add(lambda c: (stroke(c, [(x + 84, y + 230), (x + 112, y + 330 - 60 * paw2), (x + 96 + 60 * paw2, y + 430 - 40 * paw2)], 62, fur, curve=True),
                          blob(c, x + 94 + 60 * paw2, y + 436 - 40 * paw2, 42, 34), fill(c, pale)), 16)


def paw(cl, x, y):
    cl.add(lambda c: (blob(c, x, y, 45, 38), fill(c, '#efe6ff')), 16)
    cl.add(lambda c: [stroke(c, [(x + d, y - 26), (x + d, y - 6)], 5, '#6f619c', 0.7) for d in (-15, 15)])


def moth(cl, x, y, t, s=1.0):
    f = 0.35 + 0.65 * abs(math.sin(t * 15))

    def d(c):
        c.translate(x, y)
        c.rotate(0.25 * math.sin(t * 3))
        c.scale(s, s)
        for k in (-1, 1):
            blob(c, k * 34 * f, -10, 36 * f, 27, k * -0.4)
            fill(c, '#fff0cf')
            blob(c, k * 25 * f, 19, 25 * f, 19, k * 0.4)
            fill(c, '#f3d79c')
            blob(c, k * 37 * f, -11, 9 * f, 9)
            fill(c, '#e08e5b')
    cl.add(d, 5)

    def b(c):
        c.translate(x, y)
        c.rotate(0.25 * math.sin(t * 3))
        c.scale(s, s)
        blob(c, 0, 3, 10, 27)
        fill(c, '#a8754c')
        for k in (-1, 1):
            stroke(c, [(k * 3, -22), (k * 12, -42)], 3.5, '#7b5233')
            blob(c, k * 4.6, -16, 3.6, 4.4)
            fill(c, INK)
    cl.add(b, 3)


def glue_bottle(cl, x, y, ang, a):
    def d(c):
        c.translate(x, y)
        c.rotate(ang)
        c.scale(a, a)
        rrect(c, -62, -100, 124, 190, 34)
        fill(c, '#ffffff')
        rrect(c, -62, -34, 124, 78, 6)
        fill(c, '#3f8cff')
        c.move_to(-30, 88)
        c.line_to(30, 88)
        c.line_to(11, 146)
        c.line_to(-11, 146)
        c.close_path()
        fill(c, '#ff8a3c')
    cl.add(d, 16)

    def lab(c):
        c.translate(x, y)
        c.rotate(ang)
        c.scale(a, a)
        c.select_font_face('Baloo 2', 0, 1)
        c.set_font_size(46)
        w = c.text_extents('GLUE').x_advance
        c.move_to(-w / 2, 22)
        c.set_source_rgb(1, 1, 1)
        c.show_text('GLUE')
    cl.add(lab)
