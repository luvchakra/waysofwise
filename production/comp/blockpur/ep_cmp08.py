"""Props, gags, sounds and the Hole Field set for The Ways of Computers S1 E8 "Chutki Moves the Robot" (story_cmp08.py).

render.py loads this as ep.hook and sets X = the render module. Every shot is told apart by its first line id.
The Hole Field (set 'c08_holes') is built here and registered in sets.EXTRA, so sets.py stays untouched.

The field is walked in SQUARES of 2x2 ground blocks. Square (i, j): i goes right across the picture ("forward" for
Jeebo), j goes back into the picture (turn LEFT from forward = away from us, turn RIGHT = towards us).
Jeebo stands on the centre of a square; his walk (TRACKS) is timed to the words of each line. The friends stand in
front, below the squares, so they never hide the holes, the grid or Jeebo.
"""
import math, random, functools
from PIL import Image, ImageDraw, ImageFilter
import voxel as v
import sets as S
import ep_cmp02 as E2

X = None   # set by render.Ep
W, H = v.W, v.H

X0, Z0 = -2.6, 18          # square (0, 0) starts at block x X0, z Z0
CARD_XY = (700, 662)       # the step card / loop card: upper right, under the top caption, above Jeebo's head
EGG_SHOP = (906, 1052)     # Nani's egg in its cloth, on top of the scanner (right end of the desk)


def _e2():
    E2.X = X
    return E2


def first(s):
    return s['events'][0].get('lid') or s['events'][0].get('name')


def E(ep, s, k):
    return ep.ev(s, k)


def after(ep, s, k, t, d=0.0):
    e = ep.ev(s, k)
    return e is not None and t >= e['t0'] + d


def during(ep, s, k, t, d0=0.0, d1=0.0):
    e = ep.ev(s, k)
    return e is not None and e['t0'] + d0 <= t < e['t1'] + d1


def at_frac(e, f):
    return e['t0'] + (e['t1'] - e['t0']) * f


# ---------------------------------------------------------------- squares
def corner(g, i, j):
    """Front-left corner (on the ground's top surface) of square (i, j)."""
    bx, bz = X0 + 2 * i, Z0 + 2 * j
    return g.ox + bx * g.S + bz * g.DX, g.oy - g.S - bz * g.DY


def sq_xy(g, i, j):
    """Centre of square (i, j) on the ground: where Jeebo's feet go."""
    sx, sy = corner(g, i, j)
    return sx + g.S + g.DX, sy - g.DY


def sq_poly(g, i, j, w=1, d=1, inset=0):
    sx, sy = corner(g, i, j)
    a, b = 2 * g.S * w, 2 * g.DX * d
    c = 2 * g.DY * d
    k = inset
    return [(sx + k, sy - k * 0.5), (sx + a - k, sy - k * 0.5), (sx + a + b - k, sy - c + k * 0.5), (sx + b + k, sy - c + k * 0.5)]


def box_of(poly):
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]
    return min(xs), min(ys), max(xs), max(ys)


# ---------------------------------------------------------------- the Hole Field set
def make_holes():
    img = v.sky(*S.SKY, seed=8)
    g = S.grid()
    S.ground(g, 'grass', -14, 20, 0, 38)
    rng = random.Random(6)
    for x in range(-14, 22):            # a low ridge on the horizon
        for z in range(36, 39):
            hgt = 1 + int(1.2 + math.sin(x * 0.5) + rng.random() * 0.8) - (38 - z) // 2
            for y in range(1, max(1, hgt) + 1):
                g.put(x, y, z, 'grass' if y == max(1, hgt) else 'dirt')
    for (x, z, h) in [(-8, 27, 4), (-7, 33, 3), (6, 35, 4)]:
        S.tree(g, x, z, h)
    # the HOLE FIELD sign, back right
    g.box(3, 6, 2, 2, 30, 30, 'plank'); g.put(3, 1, 30, 'log'); g.put(6, 1, 30, 'log')
    g.render(img)
    S.sign(img, g, 3, 2, 30, 4, 'HOLE FIELD', 20, (255, 250, 220))
    S.flowers(img, g, 14)
    return dict(bg=img, grid=g, fg=None, screen=None, slot='top', props={})


S.EXTRA['c08_holes'] = make_holes


def hole(img, g, i, j, w=1, d=1, inset=5):
    """A deep pit over w x d squares: black deep down, an earth wall at the back and on the left, a grass lip."""
    p = sq_poly(g, i, j, w, d, inset)
    d_ = ImageDraw.Draw(img)
    d_.polygon(p, fill=(14, 10, 8, 255))
    (fx0, fy), (fx1, _), (bx1, by), (bx0, _) = p
    span = fy - by
    depth = span * 0.42
    slope = (bx0 - fx0) / span
    # back wall: earth, getting darker the deeper it goes
    for k in range(int(depth)):
        q = k / depth
        col = (int(150 - 125 * q), int(98 - 84 * q), int(60 - 50 * q), 255)
        d_.line([(bx0 - slope * k + 14 * (1 - q), by + k), (bx1 - slope * k - 2, by + k)], fill=col)
    # left wall: a darker strip down the left edge
    d_.polygon([(fx0 + 2, fy), (bx0 + 1, by + 1), (bx0 + 16, by + depth * 0.7), (fx0 + 16, fy)], fill=(70, 46, 28, 255))
    # grass lip around the opening
    d_.line([(fx0, fy), (fx1, fy)], fill=(60, 140, 45, 255), width=6)
    d_.line([(fx0, fy), (bx0, by)], fill=(70, 150, 50, 255), width=4)
    d_.line([(bx0, by), (bx1, by)], fill=(110, 185, 70, 255), width=4)
    d_.line([(fx1, fy), (bx1, by)], fill=(90, 165, 60, 255), width=3)


# holes per part of the story: (i, j, w, d). The cliff hole is first.
HOLES_A = [(4, 2, 2, 2), (3, 1, 2, 1), (0, 0, 1, 1), (1, 3, 1, 1), (0, 4, 1, 1), (2, 4, 1, 1)]
HOLES_B = [(1, 0, 4, 1), (1, 2, 4, 1), (0, 3, 1, 1), (3, 3, 2, 1)]
HOLES_C = [(0, 2, 1, 1), (0, 0, 1, 1), (1, 3, 1, 1), (3, 0, 1, 1)]


def holes_for(f):
    return HOLES_B if f == 'n5' else HOLES_C if f == 'n6' else HOLES_A


def light_grid(img, g, t, q, path=(), cols=6, rows=5):
    """Pixel's light: glowing cyan squares over the field (q 0..1 fades it in)."""
    if q <= 0:
        return
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for j in range(rows):
        for i in range(cols):
            p = sq_poly(g, i, j, 1, 1, 3)
            lit = (i, j) in path
            d.polygon(p, fill=(140, 235, 255, int((70 if lit else 26) * q)), outline=(170, 245, 255, int(230 * q)))
    img.alpha_composite(ov)


# ---------------------------------------------------------------- Jeebo's walk
DIRS = {'E': (1, 0), 'S': (0, -1), 'W': (-1, 0), 'N': (0, 1)}
RIGHT = {'E': 'S', 'S': 'W', 'W': 'N', 'N': 'E'}
LEFT = {v_: k_ for k_, v_ in RIGHT.items()}
STEP = 0.42   # seconds per square

# first line of the shot -> (start square, facing, [(line id, fraction of the line, move)]).
# F forward one square, B back one (to the square behind), R/L turn, C creep a quarter square (toes over the edge)
TRACKS = {
    'n2': ((0, 2), 'E', [('j2', 0.24, 'F'), ('j2', 0.46, 'F'), ('j2', 0.68, 'F'), ('k2', 0.25, 'C')]),
    'c5': ((3.25, 2), 'E', []),
    'n4': ((3.25, 2), 'E', [('j4', 0.18, 'B'), ('j4', 0.4, 'R'), ('j4', 0.58, 'F'), ('j4', 0.72, 'F'),
                            ('j5', 0.14, 'L'), ('j5', 0.3, 'F'), ('j5', 0.44, 'F'), ('j5', 0.58, 'F')]),
    'n5': ((0, 1), 'E', [('j6', 0.3, 'F'), ('j6', 0.45, 'F'), ('j6', 0.6, 'F'), ('j6', 0.75, 'F')]),
    'n6': ((2, 0), 'E', [('n6', 0.22, 'L'), ('n6', 0.4, 'F')]),
}


def moves(ep, s):
    """[(t, kind, (i0, j0), (i1, j1), facing after)] for this shot, plus the start state."""
    tr = TRACKS.get(first(s))
    if tr is None:
        return (0, 0), 'E', []
    (i, j), fac, steps = tr
    out = []
    for lid, fr, mv in steps:
        tm = at_frac(E(ep, s, lid), fr)
        a = (i, j)
        if mv == 'F':
            i, j = i + DIRS[fac][0], j + DIRS[fac][1]
        elif mv == 'C':
            i, j = i + DIRS[fac][0] * 0.25, j + DIRS[fac][1] * 0.25
        elif mv == 'B':
            i, j = round(i - DIRS[fac][0]), round(j - DIRS[fac][1])
        elif mv == 'R':
            fac = RIGHT[fac]
        elif mv == 'L':
            fac = LEFT[fac]
        out.append((tm, mv, a, (i, j), fac))
    return tr[0], tr[1], out


def jeebo_state(ep, s, t):
    """(i, j, facing, hop 0..1, wobble px, done squares) at time t."""
    (i, j), fac, mv = moves(ep, s)
    hop, done = 0.0, [(round(i), round(j))]
    for tm, kind, a, b, f2 in mv:
        if t < tm:
            break
        dur = STEP if kind in ('F', 'B') else 1.4 if kind == 'C' else 0.2
        p = min(1.0, (t - tm) / dur)
        q = X.ease(p)
        i, j = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q
        fac = f2
        if p < 1:
            hop = math.sin(p * math.pi) * (0.3 if kind == 'C' else 1.0)
        if kind in ('F', 'B') and p >= 1:
            done.append((round(b[0]), round(b[1])))
    wob = 0.0
    f = first(s)
    if f == 'n2' and t >= E(ep, s, 'cz')['t0']:
        wob = 7 * math.sin(t * 19)
    if f == 'c5' and t < E(ep, s, 'n3')['t0']:
        wob = (5 if t < E(ep, s, 'j3')['t1'] else 0) * math.sin(t * 17)
    return i, j, fac, hop, wob, done


def holding(ep, s, t):
    """Jeebo carries the egg until he puts it down at the hen house."""
    if s['set'] != 'c08_holes':
        return False
    if first(s) == 'n6':
        return t < E(ep, s, 'n7')['t0'] + 0.15
    return True


def jeebo_feet(ep, s, t):
    g = S.build('c08_holes')['grid']
    i, j, fac, hop, wob, _ = jeebo_state(ep, s, t)
    x, y = sq_xy(g, i, j)
    return x + wob, y - 22 * hop


@functools.lru_cache(maxsize=None)
def egg_img(w=64, blocky=True):
    h = int(w * 1.25)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([2, 2, w - 3, h - 3], fill=(244, 196, 60, 255), outline=(150, 100, 20, 255), width=3)
    d.ellipse([w * 0.22, h * 0.14, w * 0.46, h * 0.42], fill=(255, 246, 190, 255))
    d.ellipse([w * 0.6, h * 0.55, w * 0.74, h * 0.68], fill=(255, 230, 140, 200))
    if blocky:   # pulled through the scanner: in Blockpur even the egg is a little blocky
        b = 6
        im = im.resize((w // b, h // b), Image.NEAREST).resize((w, h), Image.NEAREST)
    return im


def egg_glow(img, cx, cy, r=70, a=120):
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 230, 120, a))
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(18)))


def facing_arrow(img, x, y, fac, a=230):
    """A small arrow on the ground beside Jeebo's tracks: which way is 'forward' now."""
    dx, dj = DIRS[fac]
    vx, vy = dx * 1.0 + dj * 0.28, -dj * 0.5
    n = math.hypot(vx, vy)
    vx, vy = vx / n, vy / n
    cx, cy = x + vx * 120, y + vy * 64 + 8
    px, py = -vy, vx
    L, Wd = 34, 18
    pts = [(cx + vx * L, cy + vy * L), (cx + px * Wd, cy + py * Wd), (cx - vx * 10 + px * 7, cy - vy * 10 + py * 7),
           (cx - vx * 26 + px * 7, cy - vy * 26 + py * 7), (cx - vx * 26 - px * 7, cy - vy * 26 - py * 7),
           (cx - vx * 10 - px * 7, cy - vy * 10 - py * 7), (cx - px * Wd, cy - py * Wd)]
    ImageDraw.Draw(img).polygon(pts, fill=(255, 220, 70, a), outline=(90, 60, 10, a))


# ---------------------------------------------------------------- cards
STEP_ROWS = [('BACK 1', 'B'), ('TURN RIGHT', 'R'), ('FORWARD 2', 'F'), ('TURN LEFT', 'L'), ('FORWARD 3', 'F')]


def mini_arrow(d, cx, cy, kind, col):
    if kind == 'R':
        d.arc([cx - 16, cy - 14, cx + 16, cy + 18], 200, 360, fill=col, width=5)
        d.polygon([(cx + 18, cy + 2), (cx + 8, cy + 16), (cx + 26, cy + 14)], fill=col)
    elif kind == 'L':
        d.arc([cx - 16, cy - 14, cx + 16, cy + 18], 180, 340, fill=col, width=5)
        d.polygon([(cx - 18, cy + 2), (cx - 8, cy + 16), (cx - 26, cy + 14)], fill=col)
    else:
        s_ = 1 if kind == 'F' else -1
        d.rectangle([cx - 16 * s_ if s_ > 0 else cx - 2, cy - 4, cx + 2 if s_ > 0 else cx + 16, cy + 4], fill=col)
        d.polygon([(cx + 18 * s_, cy), (cx + 2 * s_, cy - 13), (cx + 2 * s_, cy + 13)], fill=col)


def step_card(n, hi=-1, seq=False):
    w_, h_ = 320, 76 + 5 * 54 + 16
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=18, fill=(30, 34, 60, 238), outline=(140, 235, 255, 255), width=5)
    d.text((w_ / 2, 40), 'SEQUENCE' if seq else "JEEBO'S STEPS", font=S.pix(20 if not seq else 24),
           fill=(255, 220, 90, 255) if seq else (140, 235, 255, 255), anchor='mm')
    for k in range(min(n, 5)):
        txt, kind = STEP_ROWS[k]
        y = 98 + k * 54
        if k == hi:
            d.rounded_rectangle([12, y - 24, w_ - 12, y + 24], radius=10, fill=(255, 220, 90, 255))
        col = (30, 34, 60, 255) if k == hi else (255, 255, 255, 255)
        d.text((26, y), f'{k + 1}', font=S.pix(18), fill=col if k == hi else (140, 235, 255, 255), anchor='lm')
        mini_arrow(d, 82, y, kind, col)
        d.text((116, y), txt, font=S.fred(32, 'SemiBold'), fill=col, anchor='lm')
    return im


def loop_card(count=0, forever=False, stop=False):
    w_, h_ = 320, 300
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=18, fill=(30, 34, 60, 238), outline=(140, 235, 255, 255), width=5)
    if forever:
        d.text((w_ / 2, 44), 'REPEAT', font=S.pix(24), fill=(210, 170, 255, 255), anchor='mm')
        d.text((w_ / 2, 92), 'FOREVER?!', font=S.pix(24), fill=(210, 170, 255, 255), anchor='mm')
    else:
        d.text((w_ / 2, 44), 'REPEAT 4x', font=S.pix(26), fill=(255, 220, 90, 255), anchor='mm')
    # the loop: a round arrow around FORWARD
    d.arc([40, 116, w_ - 40, 226], 200, 520 - 20, fill=(140, 235, 255, 255), width=6)
    d.polygon([(w_ - 52, 140), (w_ - 30, 128), (w_ - 34, 156)], fill=(140, 235, 255, 255))
    d.text((w_ / 2, 171), 'FORWARD', font=S.fred(36, 'Bold'), fill=(255, 255, 255, 255), anchor='mm')
    if stop:
        d.rounded_rectangle([96, 240, w_ - 96, 284], radius=10, fill=(220, 60, 60, 255))
        d.text((w_ / 2, 262), 'then STOP', font=S.fred(28, 'Bold'), fill=(255, 255, 255, 255), anchor='mm')
    else:
        for k in range(4):
            cx = w_ / 2 - 66 + k * 44
            on = k < count
            d.ellipse([cx - 15, 247, cx + 15, 277], fill=(255, 220, 90, 255) if on else (70, 76, 110, 255),
                      outline=(140, 235, 255, 255), width=3)
            if on:
                d.text((cx, 262), str(k + 1), font=S.pix(14), fill=(30, 34, 60, 255), anchor='mm')
    return im


def stop_sign(size=200):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    r = size / 2 - 4
    pts = [(size / 2 + r * math.cos(math.pi / 8 + k * math.pi / 4), size / 2 + r * math.sin(math.pi / 8 + k * math.pi / 4))
           for k in range(8)]
    d.polygon(pts, fill=(220, 50, 50, 255), outline=(255, 255, 255, 255))
    d.line(pts + [pts[0]], fill=(255, 255, 255, 255), width=6)
    d.text((size / 2, size / 2), 'STOP', font=S.pix(int(size * 0.18)), fill=(255, 255, 255, 255), anchor='mm')
    return im


# ---------------------------------------------------------------- the hen house, the hen and the chick
@functools.lru_cache(maxsize=None)
def hen_house_layer():
    g = S.grid()
    hg = v.Grid(S=g.S, ox=g.ox, oy=g.oy)
    hg.box(5, 7, 1, 3, 21, 22, 'plank')
    hg.box(4, 8, 4, 4, 20, 23, 'red')
    hg.box(5, 7, 5, 5, 21, 22, 'red')
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    hg.render(img)
    d = ImageDraw.Draw(img)
    x0, y0 = hg.screen(6, 2, 21)
    d.rectangle([x0 + 8, y0 + 10, x0 + 56, y0 + 128], fill=(50, 34, 24, 255))      # the little door
    d.polygon([(x0 + 8, y0 + 10), (x0 + 32, y0 - 8), (x0 + 56, y0 + 10)], fill=(50, 34, 24, 255))
    for k in range(3):                                                               # straw at the door
        d.line([(x0 - 10 + k * 30, y0 + 128), (x0 + 10 + k * 30, y0 + 116)], fill=(240, 210, 100, 255), width=4)
    sx, sy = hg.screen(4, 5, 20)
    d.text((sx + 160, sy + 40), 'HENS', font=S.pix(20), fill=(255, 250, 220, 255), anchor='mm',
           stroke_width=3, stroke_fill=(90, 30, 20, 255))
    xa, ya = hg.screen(4, 5, 23)
    xb, yb = hg.screen(8, 0, 20)
    return img, (xa, ya, xb + g.S + g.DX, yb)


@functools.lru_cache(maxsize=None)
def hen(size=110, flap=0):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    u = size / 11
    d.rectangle([2 * u, 4 * u, 8 * u, 9 * u], fill=(248, 246, 238, 255), outline=(60, 50, 50, 255), width=2)    # body
    d.rectangle([6 * u, 1.5 * u, 9.5 * u, 5 * u], fill=(248, 246, 238, 255), outline=(60, 50, 50, 255), width=2)  # head
    d.rectangle([6.8 * u, 0.4 * u, 8.8 * u, 1.6 * u], fill=(220, 50, 50, 255))                                   # comb
    d.rectangle([9.5 * u, 3 * u, 10.7 * u, 3.8 * u], fill=(245, 170, 40, 255))                                   # beak
    d.rectangle([8.6 * u, 4.4 * u, 9.3 * u, 5.4 * u], fill=(220, 50, 50, 255))
    d.rectangle([7.8 * u, 2.4 * u, 8.5 * u, 3.1 * u], fill=(30, 30, 40, 255))                                    # eye
    wy = 5 * u - (u if flap else 0)
    d.rectangle([3 * u, wy, 6 * u, wy + 2.4 * u], fill=(225, 220, 205, 255), outline=(60, 50, 50, 255), width=2)  # wing
    d.rectangle([0.5 * u, 3.4 * u, 2.2 * u, 5.4 * u], fill=(225, 220, 205, 255))                                 # tail
    for lx in (4, 6):
        d.rectangle([lx * u, 9 * u, lx * u + u * 0.6, 10.6 * u], fill=(245, 170, 40, 255))
    return im


@functools.lru_cache(maxsize=None)
def chick(size=70, mouth=0):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    u = size / 10
    d.rectangle([2 * u, 3 * u, 8 * u, 8.6 * u], fill=(255, 222, 60, 255), outline=(120, 90, 20, 255), width=2)
    d.rectangle([3.4 * u, 4.6 * u, 4.4 * u, 5.6 * u], fill=(30, 30, 40, 255))
    d.rectangle([5.8 * u, 4.6 * u, 6.8 * u, 5.6 * u], fill=(30, 30, 40, 255))
    d.rectangle([4.4 * u, 6.0 * u, 5.8 * u, (6.8 + mouth * 0.8) * u], fill=(245, 140, 30, 255))
    d.rectangle([4.6 * u, 1.6 * u, 5.4 * u, 3 * u], fill=(255, 222, 60, 255))                                    # tuft
    for lx in (3.6, 5.6):
        d.rectangle([lx * u, 8.6 * u, lx * u + 0.6 * u, 9.6 * u], fill=(245, 140, 30, 255))
    return im


def egg_shell(t_crack, t):
    """The egg on the ground: whole, then cracked, then two shell halves."""
    im = egg_img(64).copy()
    d = ImageDraw.Draw(im)
    if t >= t_crack:
        d.line([(6, 40), (18, 32), (28, 44), (40, 30), (50, 42), (60, 34)], fill=(90, 60, 10, 255), width=4)
    return im


EGG_DOWN = (610, 1296)     # where Jeebo puts the egg down, in front of the hen house


# ---------------------------------------------------------------- blocky shots
def back_props(ep, s, t, img, g, info):
    if s['set'] != 'c08_holes':
        return
    f = first(s)
    hs = holes_for(f)
    for k, (i, j, w_, d_) in enumerate(hs):
        hole(img, g, i, j, w_, d_)
    if f in ('n2', 'c5'):
        X.rec('prop', 'hole', box_of(sq_poly(g, *hs[0])))
    # Pixel's grid of squares (lit from "n4" on, and on the long path)
    q = 0.0
    if f == 'n4':
        q = X.ease(X.prog(E(ep, s, 'n4'), t, 1.2))
    elif f in ('n5', 'n6'):
        q = 0.8 if f == 'n5' else max(0.0, 0.8 - X.prog(E(ep, s, 'n7'), t, 1.5) * 0.8)
    if q:
        done = jeebo_state(ep, s, t)[5] if f in ('n4', 'n5') else []
        light_grid(img, g, t, q, set(done))
    if f == 'n6':
        layer, box = hen_house_layer()
        img.alpha_composite(layer)
        X.rec('prop', 'hen_house', box)
        hx, hy = 838, 1262
        n6 = E(ep, s, 'n6')
        flap = int(t * 6) % 2 if t >= E(ep, s, 'n7')['t0'] else 0
        X.paste_center(img, hen(100, flap), hx, hy - 50 - abs(math.sin(t * 3)) * 4)
    # the egg's soft glow under Jeebo's hands
    if holding(ep, s, t):
        fx, fy = jeebo_feet(ep, s, t)
        egg_glow(img, fx - 12, fy - 92, 80, 90)


def front_props(ep, s, t, img, g, info):
    if s['set'] != 'c08_holes':
        return
    f = first(s)
    fx, fy = jeebo_feet(ep, s, t)
    i, j, fac, hop, wob, done = jeebo_state(ep, s, t)
    if f in ('n4', 'n5', 'n6') and not (f == 'n6' and t >= E(ep, s, 'n7')['t0']):
        facing_arrow(img, fx - wob, fy + 22 * hop, fac)
    if holding(ep, s, t):
        X.paste_center(img, egg_img(64), fx - 12, fy - 96)
        X.rec('prop', 'egg', (fx - 44, fy - 136, fx + 20, fy - 56))
    d = ImageDraw.Draw(img)
    if f == 'n2':
        c3, j1, c4, cz, edge = (E(ep, s, k) for k in ('c3', 'j1', 'c4', 'cz', 'edge'))
        if c3['t0'] + 0.4 <= t < c4['t0']:
            X.pop_in(img, X.label('GO THERE!', 36, (255, 255, 255), (240, 120, 170, 240), 'pix', (12, 22), 18), 670, 640, t,
                     c3['t0'] + 0.4)
        if j1['t0'] <= t < c4['t0']:
            X.pop_in(img, X.label('where is\n"there"?', 40, (60, 40, 90), (255, 255, 255, 240), 'fred', (12, 22), 18),
                     fx + 200, fy - 360, t, j1['t0'])
        if c4['t0'] + (c4['t1'] - c4['t0']) * 0.6 <= t < cz['t0']:
            X.pop_in(img, X.label('FORWARD!', 38, (255, 255, 255), (60, 170, 100, 240), 'pix', (12, 22), 18), 670, 640, t,
                     at_frac(c4, 0.6))
        if t >= cz['t0']:
            # pebbles tumble from under his tracks into the hole
            p = t - cz['t0']
            rng = random.Random(3)
            for k in range(6):
                t0 = rng.uniform(0, 1.6)
                q = p - t0
                if 0 <= q < 1.0:
                    x = fx + 70 + rng.uniform(-10, 40)
                    y = fy - 6 + q * q * 160
                    sz = rng.randint(8, 14)
                    d.rectangle([x, y, x + sz, y + sz], fill=(120, 90, 60, int(255 * (1 - q))))
            if (t * 3) % 1 < 0.6:
                X.paste_center(img, X.label('!!', 64, (255, 255, 255), (220, 50, 50, 240), 'pix', (12, 20), 18), fx - 190,
                               fy - 430)
        return
    if f == 'c5':
        c5, j3 = E(ep, s, 'c5'), E(ep, s, 'j3')
        if c5['t0'] <= t < j3['t1']:
            X.pop_in(img, stop_sign(200), CARD_XY[0], CARD_XY[1], t, c5['t0'] + 0.1)
        m2 = E(ep, s, 'm2')
        if t >= at_frac(m2, 0.55):
            X.pop_in(img, X.label('exact steps', 46, (255, 255, 255), (70, 110, 200, 235), 'fred', (12, 24), 18),
                     CARD_XY[0], CARD_XY[1], t, at_frac(m2, 0.55))
        return
    if f == 'n4':
        c7, j4, c8, j5, m3 = (E(ep, s, k) for k in ('c7', 'j4', 'c8', 'j5', 'm3'))
        n = 0
        for e_, fr in ((c7, 0.35), (c7, 0.6), (c7, 0.82), (c8, 0.1), (c8, 0.55)):
            if t >= at_frac(e_, fr):
                n += 1
        hi = -1
        tr = moves(ep, s)[2]
        for k, (tm, kind, a, b, f2) in enumerate(tr):
            if tm <= t < (tr[k + 1][0] if k + 1 < len(tr) else tm + 0.8):
                hi = [0, 1, 2, 2, 3, 4, 4, 4][k]
        if n:
            X.pop_in(img, step_card(n, hi, t >= m3['t0'] + 0.3), CARD_XY[0], CARD_XY[1], t, at_frac(c7, 0.35))
            X.rec('prop', 'steps', (CARD_XY[0] - 160, CARD_XY[1] - 181, CARD_XY[0] + 160, CARD_XY[1] + 181))
        return
    if f == 'n5':
        c9, c10, j6, p3, g1, k4, g2 = (E(ep, s, k) for k in ('c9', 'c10', 'j6', 'p3', 'g1', 'k4', 'g2'))
        if c9['t0'] <= t < c10['t0']:
            for k in range(4):
                tk = at_frac(c9, 0.06 + k * 0.13)
                if t >= tk:
                    X.pop_in(img, X.label('FORWARD', 30, (255, 255, 255), (60, 170, 100, 235), 'pix', (8, 16), 12),
                             CARD_XY[0], CARD_XY[1] - 120 + k * 66, t, tk)
        if t >= c10['t0'] + 0.3:
            cnt = 0
            for k, (tm, *_r) in enumerate(moves(ep, s)[2]):
                if t >= tm + 0.1:
                    cnt = k + 1
            forever = at_frac(g1, 0.3) <= t < k4['t0'] + 0.4
            stop = t >= k4['t0'] + 0.4
            X.pop_in(img, loop_card(cnt, forever, stop), CARD_XY[0], CARD_XY[1], t, c10['t0'] + 0.3)
            X.rec('prop', 'loop', (CARD_XY[0] - 160, CARD_XY[1] - 150, CARD_XY[0] + 160, CARD_XY[1] + 150))
        if p3['t0'] + 0.3 <= t < g1['t0']:
            X.pop_in(img, X.label('LOOP!', 50, (255, 255, 255), (240, 150, 40, 240), 'pix', (12, 24), 18), CARD_XY[0],
                     CARD_XY[1] + 205, t, p3['t0'] + 0.3)
        if t >= g1['t0']:
            # a Gadbad pops up on the field and wants the loop to go on forever
            gx, gy = sq_xy(g, 0.3, 3.1)
            sad = t >= g2['t0']
            hop = abs(math.sin(t * (3 if sad else 8))) * (6 if sad else 30)
            sp_, (ax, ay) = X.sprite('gadbad', 0.5 if (not sad and int(t * 6) % 2) else 0, sad, 0.0, 0.0, int(t * 8), 0.78, 3)
            k_ = min(1.0, (t - g1['t0']) / 0.3)
            if k_ < 1:
                sp_ = sp_.resize((max(1, int(sp_.width * k_)), max(1, int(sp_.height * k_))))
                ax, ay = ax * k_, ay * k_
            img.alpha_composite(sp_, (int(gx - ax), int(gy - ay - hop)))
            if k_ >= 1:
                X.rec('actor', 'gadbad', (int(gx - ax), int(gy - ay - hop), int(gx - ax) + sp_.width,
                                          int(gy - ay - hop) + sp_.height), sp_.getchannel('A'))
        return
    if f == 'n6':
        n7, c11, hm = E(ep, s, 'n7'), E(ep, s, 'c11'), E(ep, s, 'home')
        put = n7['t0'] + 0.15
        if t >= put:
            p = min(1.0, (t - put) / 0.6)
            sx, sy = fx - 12, fy - 96
            ex, ey = EGG_DOWN
            x = sx + (ex - sx) * X.ease(p)
            y = sy + (ey - sy) * X.ease(p) - 60 * math.sin(p * math.pi)
            crack = at_frac(n7, 0.42)
            hatch = at_frac(n7, 0.6)
            if t < hatch:
                egg_glow(img, x, y, 60, 70)
                X.paste_center(img, egg_shell(crack, t), x, y)
                X.rec('prop', 'egg', (x - 32, y - 40, x + 32, y + 40))
            else:
                # two shell halves and the chick between them
                X.paste_center(img, egg_img(64).crop((0, 40, 64, 80)), ex - 40, ey + 20)
                X.paste_center(img, egg_img(64).crop((0, 40, 64, 80)).transpose(Image.FLIP_LEFT_RIGHT), ex + 40, ey + 20)
                q = min(1.0, (t - hatch) / 0.3)
                peep = at_frac(n7, 0.86) <= t < n7['t1'] + 0.3
                jump = abs(math.sin((t - hatch) * 7)) * 14 if t >= c11['t0'] else 0
                X.paste_center(img, chick(int(40 + 34 * q), 1 if peep else 0), ex, ey + 4 - 30 * q - jump)
                X.rec('prop', 'chick', (ex - 37, ey - 60, ex + 37, ey + 20))
                if peep:
                    X.pop_in(img, X.label('peep!', 40, (60, 40, 90), (255, 255, 255, 240), 'fred', (10, 18), 16), ex + 20,
                             ey - 120, t, at_frac(n7, 0.86))
        j7 = E(ep, s, 'j7')
        if j7['t0'] <= t < n7['t0']:
            X.pop_in(img, X.label('DELIVERED', 34, (255, 255, 255), (60, 170, 100, 240), 'pix', (12, 20), 18), CARD_XY[0] - 20,
                     CARD_XY[1], t, j7['t0'])
        if t >= c11['t0'] + 0.2 and t < hm['t0']:
            X.pop_in(img, X.label('first chick\nof the year!', 42, (255, 255, 255), (240, 150, 40, 235), 'fred', (12, 24), 18),
                     CARD_XY[0], CARD_XY[1], t, c11['t0'] + 0.2)
        if t >= hm['t0']:
            img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * X.ease(X.prog(hm, t))))))
        return


def pose(ep, s, who, t, x, y, bl, arm):
    if s['set'] != 'c08_holes':
        return x, y, bl, arm
    f = first(s)
    if who == 'jeebo':
        bx, by = X.place(ep, s, 'jeebo', t)[:2]
        tx, ty = jeebo_feet(ep, s, t)
        x, y = tx + (x - bx), ty + (y - by)
        if holding(ep, s, t):
            arm = 0.5
        if f == 'n2' and t >= E(ep, s, 'cz')['t0']:
            bl = int(t * 4) % 2 == 0
        return x, y, bl, arm
    if f == 'n2':
        if who == 'chutki' and during(ep, s, 'c3', t):
            arm = 1.0
        if who in ('kabir', 'chutki', 'mausa') and t >= E(ep, s, 'k2')['t0']:
            y -= abs(math.sin(t * 15 + len(who))) * 12
    if f == 'c5' and who == 'chutki' and during(ep, s, 'c5', t):
        arm = 1.0
        y -= abs(math.sin(t * 12)) * 10
    if f == 'c5' and who == 'chutki' and during(ep, s, 'n3', t, 0, 0.0):
        bl = True
    if f == 'n5' and who == 'chutki' and during(ep, s, 'c10', t):
        y -= abs(math.sin(t * 10)) * 14
    if f == 'n6' and who in ('chutki', 'kabir') and t >= E(ep, s, 'c11')['t0']:
        y -= abs(math.sin(t * 9 + len(who))) * 14
    return x, y, bl, arm


def overlay(ep, s, t, img, text):
    """After the camera: the cliffhanger beat pulses red at the edges while Jeebo teeters."""
    if s['set'] == 'c08_holes' and first(s) == 'n2':
        cz = E(ep, s, 'cz')
        if t >= cz['t0']:
            q = min(1.0, (t - cz['t0']) / 0.4) * (0.6 + 0.4 * abs(math.sin(t * 5)))
            m = Image.new('L', (W, H), 0)
            ImageDraw.Draw(m).ellipse([-240, 160, W + 240, H - 160], fill=255)
            m = m.filter(ImageFilter.GaussianBlur(90))
            ov = Image.new('RGBA', (W, H), (150, 10, 20, int(150 * q)))
            from PIL import ImageChops
            ov.putalpha(ImageChops.subtract(ov.getchannel('A'), m))
            img = img.copy()
            img.alpha_composite(ov)
    return img


# ---------------------------------------------------------------- the real shop
@functools.lru_cache(maxsize=None)
def egg_nest():
    im = Image.new('RGBA', (170, 130), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([10, 74, 160, 126], fill=(236, 120, 150, 255), outline=(60, 40, 40, 255), width=3)    # soft cloth
    eg = egg_img(70, blocky=False)
    im.alpha_composite(eg, (50, 6))
    d = ImageDraw.Draw(im)
    d.chord([14, 70, 156, 122], 0, 180, fill=(244, 140, 170, 255), outline=(60, 40, 40, 255), width=3)
    for k in range(4):
        d.line([(34 + k * 32, 84), (44 + k * 32, 112)], fill=(255, 200, 215, 255), width=3)
    return im


def tree_card():
    w_, h_ = 320, 200
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=18, fill=(255, 255, 255, 240), outline=(60, 60, 90, 255), width=4)
    rng = random.Random(5)
    for k in range(14):
        x, y = 24 + (k % 7) * 42 + rng.uniform(-4, 4), 50 + (k // 7) * 70
        d.rectangle([x + 10, y + 20, x + 18, y + 44], fill=(120, 80, 40, 255))
        d.ellipse([x - 2, y - 6, x + 30, y + 26], fill=(70, 160, 70, 255))
    d.text((w_ / 2, h_ / 2), '?', font=S.fred(110, 'Bold'), fill=(230, 80, 80, 230), anchor='mm')
    return im


def route_card():
    rows = [('2nd lane', None), ('turn LEFT', 'L'), ('3rd house', None), ('blue door', 'D')]
    w_, h_ = 320, 56 + 4 * 42
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=18, fill=(255, 250, 230, 245), outline=(120, 90, 50, 255), width=5)
    d.text((w_ / 2, 30), 'EXACT STEPS', font=S.pix(18), fill=(150, 60, 40, 255), anchor='mm')
    for k, (txt, kind) in enumerate(rows):
        y = 76 + k * 42
        d.text((28, y), f'{k + 1}.', font=S.fred(30, 'Bold'), fill=(150, 60, 40, 255), anchor='lm')
        d.text((70, y), txt, font=S.fred(32, 'SemiBold'), fill=(40, 40, 70, 255), anchor='lm')
        if kind == 'D':
            d.rectangle([250, y - 20, 280, y + 20], fill=(60, 110, 220, 255), outline=(40, 40, 70, 255), width=3)
    return im


def robot_card():
    w_, h_ = 320, 230
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=18, fill=(30, 34, 60, 240), outline=(140, 235, 255, 255), width=5)
    d.text((w_ / 2, 36), 'PLAY ROBOT', font=S.pix(22), fill=(255, 220, 90, 255), anchor='mm')
    col = (255, 255, 255, 255)
    cx, cy = w_ / 2, 128
    for (dx, dy) in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        x, y = cx + dx * 56 - 50, cy + dy * 40
        d.polygon([(x + dx * 22, y + dy * 22), (x - dy * 16 - dx * 6, y + dx * 16 - dy * 6),
                   (x + dy * 16 - dx * 6, y - dx * 16 - dy * 6)], fill=col)
    d.rounded_rectangle([cx + 40, cy - 26, cx + 140, cy + 26], radius=10, fill=(220, 60, 60, 255))
    d.text((cx + 90, cy), 'STOP', font=S.pix(18), fill=col, anchor='mm')
    d.text((w_ / 2, 200), 'eyes closed!', font=S.fred(28, 'SemiBold'), fill=(200, 220, 255, 255), anchor='mm')
    return im


def laddoo_box(size=170):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, size - 6, size - 6], radius=22, fill=(255, 255, 255, 235), outline=(60, 60, 90, 255), width=4)
    d.rectangle([size * .14, size * .44, size * .86, size * .84], fill=(230, 80, 60, 255), outline=(120, 40, 30, 255), width=3)
    for k in range(3):
        x = size * (.24 + k * .2)
        d.ellipse([x, size * .26, x + size * .2, size * .46], fill=(245, 170, 50, 255), outline=(160, 100, 20, 255), width=2)
    d.text((size / 2, size * .66), 'LADDOO', font=S.pix(int(size * .085)), fill=(255, 240, 200, 255), anchor='mm')
    return im


def real_back(ep, s, t, img, info):
    name = s['set']
    rect = info['screen']
    f = first(s)
    if name == 'pull':
        X.screen_draw(img, rect, t, 'glow', 1.0)
        X.paste_center(img, egg_nest(), *EGG_SHOP)
        return
    if name == 'shop' and f == 'n1':
        bl = E(ep, s, 'blip')
        ev = ep.event_at(s, t)
        if t < bl['t0']:
            X.screen_draw(img, rect, t, 'off', 0)
        else:
            p = 0.0
            if ev and ev.get('who') == 'pixel' and ev['kind'] == 'say':
                p = X.actor_state(ep, dict(s, cast={'pixel': (0, 0)}), 'pixel', t, ev)[0]
            mode = 'off' if (t < bl['t1'] and int(t * 8) % 2) else 'pixel'
            X.screen_draw(img, rect, t, mode, p)
        # Nani's golden egg in its soft cloth, glowing a little on the scanner
        n1 = E(ep, s, 'n1')
        k = X.ease(X.prog(n1, t, 1.2))
        egg_glow(img, EGG_SHOP[0], EGG_SHOP[1] - 20, 80, int(150 * k))
        X.paste_center(img, egg_nest(), *EGG_SHOP)
        X.rec('prop', 'egg', (EGG_SHOP[0] - 70, EGG_SHOP[1] - 60, EGG_SHOP[0] + 70, EGG_SHOP[1] + 60))
        return
    X.screen_draw(img, rect, t, 'off', 0)


def real_front(ep, s, t, img, info):
    name = s['set']
    f = first(s)
    if name == 'pull':
        return _e2().pull_frame(ep, s, t, img, None, info)
    if name == 'shop' and f == 'n1':
        n1, c2 = E(ep, s, 'n1'), E(ep, s, 'c2')
        if at_frac(n1, 0.7) <= t < E(ep, s, 'p1')['t0']:
            X.pop_in(img, X.label('from Nani', 40, (255, 255, 255), (230, 110, 150, 235), 'fred', (12, 22), 18), 700, 760,
                     t, at_frac(n1, 0.7))
        if t >= at_frac(c2, 0.3):
            X.pop_in(img, X.label('BUG #8', 36, (255, 255, 255), (200, 60, 60, 235), 'pix', (12, 20), 18), 700, 760, t,
                     at_frac(c2, 0.3))
        return img
    if name == 'shop2':
        r1, c12, r2, m4 = (E(ep, s, k) for k in ('r1', 'c12', 'r2', 'm4'))
        if at_frac(r1, 0.4) <= t < r2['t0']:
            X.pop_in(img, tree_card(), 700, 812, t, at_frac(r1, 0.4))
        if t >= r2['t0'] + 0.2:
            X.pop_in(img, route_card(), 700, 812, t, r2['t0'] + 0.2)
        return img
    if name == 'try':
        k5, c13 = E(ep, s, 'k5'), E(ep, s, 'c13')
        if t >= k5['t0'] + 0.5:
            X.pop_in(img, robot_card(), 700, 820, t, k5['t0'] + 0.5)
        if t >= c13['t0'] + 0.4:
            X.pop_in(img, laddoo_box(150), 200, 775, t, c13['t0'] + 0.4)
        return img
    return img


# ---------------------------------------------------------------- sounds
def cue_events(ep):
    out = []
    for s in ep.shots:
        ev = {e.get('lid') or e.get('name'): e for e in s['events']}
        n = s['set']
        f = first(s)
        if n == 'shop' and f == 'n1':
            out.append((ev['n1']['t0'] + 0.4, 'sparkle'))
            out.append((ev['blip']['t0'], 'glitch'))
            out.append((ev['blip']['t0'] + 0.5, 'pop'))
            out.append((at_frac(ev['c2'], 0.3), 'pop'))
        if n == 'pull':
            out.append((ev['fall']['t0'], 'crumble'))
            out.append((ev['fall']['t0'] + 0.3, 'whoosh'))
        if n == 'c08_holes':
            for tm, kind, *_r in moves(ep, s)[2]:
                out.append((tm, 'place' if kind in ('F', 'B') else 'blip'))
        if n == 'c08_holes' and f == 'n2':
            for i in range(3):
                out.append((s['t0'] + 0.2 + 0.25 * i + 0.55, 'land'))
            out.append((ev['c3']['t0'] + 0.4, 'pop'))
            out.append((ev['j1']['t0'], 'blip'))
            out.append((at_frac(ev['c4'], 0.6), 'pop'))
            out.append((ev['cz']['t0'] + 0.2, 'crumble'))
            out.append((ev['edge']['t0'] + 0.3, 'thunk'))
        if n == 'c08_holes' and f == 'c5':
            out.append((ev['c5']['t0'] + 0.1, 'thunk'))
            out.append((at_frac(ev['m2'], 0.55), 'pop'))
        if n == 'c08_holes' and f == 'n4':
            out.append((ev['n4']['t0'] + 0.2, 'sparkle'))
            for e_, fr in (('c7', 0.35), ('c7', 0.6), ('c7', 0.82), ('c8', 0.1), ('c8', 0.55)):
                out.append((at_frac(ev[e_], fr), 'pop'))
            out.append((ev['m3']['t0'] + 0.3, 'ding'))
        if n == 'c08_holes' and f == 'n5':
            for k in range(4):
                out.append((at_frac(ev['c9'], 0.06 + k * 0.13), 'blip'))
            out.append((ev['c10']['t0'] + 0.3, 'pop'))
            out.append((ev['p3']['t0'] + 0.3, 'ding'))
            out.append((ev['g1']['t0'], 'glitch'))
            out.append((ev['k4']['t0'] + 0.4, 'thunk'))
        if n == 'c08_holes' and f == 'n6':
            out.append((ev['j7']['t0'], 'coin'))
            out.append((ev['n7']['t0'] + 0.7, 'land'))
            out.append((at_frac(ev['n7'], 0.42), 'crumble'))
            out.append((at_frac(ev['n7'], 0.6), 'sparkle'))
            out.append((at_frac(ev['n7'], 0.86), 'blip'))
            out.append((ev['home']['t0'], 'whoosh'))
        if n == 'shop2':
            out.append((at_frac(ev['r1'], 0.4), 'pop'))
            out.append((ev['r2']['t0'] + 0.2, 'pop'))
        if n == 'try':
            out.append((ev['k5']['t0'] + 0.5, 'pop'))
            out.append((ev['c13']['t0'] + 0.4, 'pop'))
        if n == 'words':
            for lid in ('p5', 'p6', 'p7', 'p8'):
                out.append((ev[lid]['t0'], 'blip'))
            out.append((ev['source']['t0'] + 0.3, 'thunk'))
        if n == 'title':
            out.append((s['t0'] + 0.3, 'sparkle'))
        if n == 'end':
            out.append((ev['end']['t0'], 'sparkle'))
    return out


def poster_t(ep):
    s = next(s for s in ep.shots if s['set'] == 'c08_holes' and first(s) == 'n4')
    return at_frac(ep.ev(s, 'j5'), 0.4)
