"""Props, gags, a set and sounds for The Ways of Computers S1 E6 "The Giant Laddoo Problem" (story_cmp06.py).

render.py loads this as ep.hook and sets X = the render module. Every shot is told apart by its first event.
New blocky set (registered in sets.EXTRA, sets.py untouched): 'c06_hill', Laddoo Hill. A grassy ridge runs across the
back; a hill rises on the left (where Jeebo builds the giant laddoo); the Output Window stands on the ridge on the right.
The laddoo rolls down the hill along the ridge towards the window; Jeebo's wall goes up at ridge x = 5.
The Job Board scenes use the Thinking Table ('table'); the pull reuses ep_cmp02's pull_frame.
"""
import math, random, functools
from PIL import Image, ImageDraw, ImageFilter
import voxel as v
import sets as S
import ep_cmp02 as E2

X = None   # set by render.Ep
W, H = v.W, v.H

# ---------------------------------------------------------------- Laddoo Hill geometry (grid units)
RZ = 19.5                 # the row the laddoo rolls along
HILL_H = {-8: 8, -7: 8, -6: 8, -5: 8, -4: 8, -3: 8, -2: 8, -1: 7, 0: 6, 1: 5, 2: 4}   # top block height on the left
RIDGE_TOP = 3             # the ridge's top block (x >= 3)
WALL_X, WALL_Z = 5, 20    # Jeebo's wall
WIN_X0, WIN_X1, WIN_Z = 6, 9, 21
R_BIG = 120               # the giant laddoo's radius in pixels ("as tall as a house")
CARD_XY = (540, 760)      # the Job Board, below the top caption, above the Thinking Table
# Shop cards sit in the band above the caption slot (the sunset window and the shelf), at most 170 px tall, so that
# after the shop camera they stay below the Reels top bar and above the upper_mid caption, clear of the PC screen.
LEFT_CARD = (360, 435)
RIGHT_CARD = (720, 435)
UNDER_CAP = (540, 780)    # one short label between the caption and the top of the PC screen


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


def frac(e, f):
    """The time f of the way through event e."""
    return e['t0'] + (e['t1'] - e['t0']) * f


# ---------------------------------------------------------------- the Laddoo Hill set
def make_hill():
    img = v.sky(*S.SKY, seed=6)
    g = S.grid()
    S.ground(g)
    S.hills(g, 6, z0=23, z1=26)
    for x in range(-8, 16):                       # the ridge
        for z in range(18, 23):
            top = HILL_H.get(x, RIDGE_TOP)
            for y in range(1, top + 1):
                g.put(x, y, z, 'grass' if y == top else 'dirt')
    S.tree(g, 12, 23, 4)
    S.tree(g, -5, 24, 5)
    g.box(WIN_X0, WIN_X1, 4, 4, WIN_Z, WIN_Z, 'stone')            # the Output Window on the ridge
    g.box(WIN_X0, WIN_X1, 5, 10, WIN_Z, WIN_Z, 'dark')
    g.render(img)
    d = ImageDraw.Draw(img)
    x0, y0 = g.screen(WIN_X0, 10, WIN_Z)
    x1, y1 = g.screen(WIN_X1 + 1, 4, WIN_Z)
    scr = (int(x0 + 10), int(y0 + 10), int(x1 - 10), int(y1 - 10))
    d.rectangle(scr, fill=(120, 190, 255, 255))
    sw, sh = scr[2] - scr[0], scr[3] - scr[1]
    d.rectangle([scr[0], scr[3] - sh * 0.22, scr[2], scr[3]], fill=(80, 170, 70, 255))
    d.rectangle([scr[0] + sw * 0.7, scr[1] + sh * 0.1, scr[0] + sw * 0.86, scr[1] + sh * 0.24], fill=(255, 236, 140, 255))
    d.rectangle([scr[0], scr[1], scr[2], scr[1] + 6], fill=(255, 255, 255, 90))
    cx = (x0 + x1) / 2
    for i, word in enumerate(('OUTPUT', 'WINDOW')):
        d.text((cx, y0 - 58 + i * 30), word, font=S.pix(20), fill=(255, 255, 255, 255), anchor='mm',
               stroke_width=4, stroke_fill=(40, 40, 70, 255))
    S.flowers(img, g, 14, 18)
    win = (int(x0), int(y0), int(x1), int(g.screen(WIN_X1 + 1, 3, WIN_Z)[1]))
    return dict(bg=img, grid=g, fg=None, screen=None, slot='top', props={'window': win})


S.EXTRA['c06_hill'] = make_hill


# ---------------------------------------------------------------- the laddoo
@functools.lru_cache(maxsize=512)
def laddoo(r, rot=0, shine=True):
    """A blocky besan laddoo, drawn small and blown up with square pixels. rot: roll angle in 10-degree steps."""
    c = 6 if r > 60 else 3                       # size of one square
    n = max(6, int(2 * r / c) + 2)
    m = (n - 1) / 2
    rr = r / c
    disc = Image.new('L', (n, n), 0)
    ImageDraw.Draw(disc).ellipse([m - rr, m - rr, m + rr, m + rr], fill=255)
    light = Image.new('L', (n, n), 0)            # lower right in shade
    ImageDraw.Draw(light).ellipse([m - rr * 0.5, m - rr * 0.5, m + rr * 1.6, m + rr * 1.6], fill=255)
    im = Image.composite(Image.new('RGBA', (n, n), (196, 120, 38, 255)), Image.new('RGBA', (n, n), (230, 156, 56, 255)),
                         light)
    im.putalpha(disc)
    d = ImageDraw.Draw(im)
    if shine:
        d.ellipse([m - rr * 0.62, m - rr * 0.66, m - rr * 0.12, m - rr * 0.3], fill=(250, 204, 120, 255))
    rng = random.Random(11)                      # boondi specks and pistachio bits, turning as it rolls
    a0 = math.radians(rot * 10)
    for k in range(int(10 + rr * rr * 0.35)):
        q, ang = math.sqrt(rng.random()) * rr * 0.86, rng.uniform(0, math.tau)
        x, y = m + q * math.cos(ang + a0), m + q * math.sin(ang + a0)
        col = (176, 100, 28, 255) if k % 7 else (110, 170, 70, 255)
        if k % 11 == 0:
            col = (255, 226, 150, 255)
        d.point((x, y), fill=col)
        if rr > 8 and k % 3 == 0:
            d.point((x + 1, y), fill=col)
    d.ellipse([m - rr, m - rr, m + rr, m + rr], outline=(110, 60, 18, 255))
    return im.resize((n * c, n * c), Image.NEAREST)


def draw_laddoo(img, cx, cy, r, rot=0.0, squash=0.0):
    sp = laddoo(int(r), int(rot / 10) % 36)
    bottom = cy + sp.height / 2
    if squash:
        sp = sp.resize((int(sp.width * (1 - squash * 0.5)), int(sp.height * (1 + squash * 0.3))), Image.NEAREST)
    sh = Image.new('RGBA', (int(r * 2.2), 40), (0, 0, 0, 0))   # soft shadow under it
    ImageDraw.Draw(sh).ellipse([0, 6, sh.width - 1, 34], fill=(0, 0, 0, 70))
    img.alpha_composite(sh, (int(cx - sh.width / 2), int(cy + r - 22)))
    img.alpha_composite(sp, (int(cx - sp.width / 2), int(bottom - sp.height)))


def ridge_xy(g, gx):
    """(screen x, ground y) of the slope/ridge surface along the laddoo's row at grid x (fractional)."""
    sx, _ = g.at(gx, RZ, 0)
    xs = sorted(set(list(HILL_H) + list(range(3, 12))))
    tops = [(g.at(x, RZ, 0)[0], g.at(x, RZ, HILL_H.get(x, RIDGE_TOP) + 1)[1]) for x in xs]
    for (xa, ya), (xb, yb) in zip(tops, tops[1:]):
        if xa <= sx <= xb:
            return sx, ya + (yb - ya) * (sx - xa) / (xb - xa)
    return sx, tops[-1][1]


START_GX = -2.0           # the laddoo sits on the hilltop here


def stop_gx(g):
    """Grid x where the big laddoo touches the wall."""
    wx, _ = g.screen(WALL_X, RIDGE_TOP + 1, WALL_Z)
    # solve g.at(gx, RZ)[0] + R_BIG = wx
    x0, _ = g.at(0, RZ, 0)
    return (wx - R_BIG - x0) / g.S


def laddoo_at(g, u):
    """Centre (x, y) of the big laddoo u of the way (0 hilltop .. 1 at the wall)."""
    gx = START_GX + (stop_gx(g) - START_GX) * u
    sx, gy = ridge_xy(g, gx)
    return sx, gy - R_BIG + 8


def wall_blocks(n):
    """The first n blocks of Jeebo's wall, bottom up, as (x, y, z)."""
    out = []
    for y in range(RIDGE_TOP + 1, RIDGE_TOP + 6):
        for z in (WALL_Z, WALL_Z + 1):
            out.append((WALL_X, y, z))
    out.sort(key=lambda b: (b[1], -b[2]))
    return out[:n]


def draw_wall(img, g, n):
    for (x, y, z) in sorted(wall_blocks(n), key=lambda b: (-b[2], b[1])):
        X.put_block(img, g, x, y, z, 'brick')
    if n:
        x0, y1 = g.screen(WALL_X, RIDGE_TOP, WALL_Z)
        top = RIDGE_TOP + 1 + (n - 1) // 2
        _, y0 = g.screen(WALL_X, top, WALL_Z + 1)
        X.rec('prop', 'wall', (x0, y0 - g.DY, x0 + g.S + g.DX, y1))


def crumbs(img, cx, base_y, q, seed=4, n=150):
    """The laddoo breaking into a heap of crumbs around (cx, base_y); q 0..1 how far they have fallen."""
    rng = random.Random(seed)
    d = ImageDraw.Draw(img)
    if q > 0.5:     # the heap itself
        a = int(255 * min(1.0, (q - 0.5) / 0.4))
        hgt = 70 * min(1.0, (q - 0.5) / 0.4)
        d.polygon([(cx - 170, base_y), (cx - 60, base_y - hgt), (cx + 60, base_y - hgt * 0.9), (cx + 170, base_y)],
                  fill=(206, 132, 44, a))
    for k in range(n):
        ex = max(-165.0, min(165.0, rng.gauss(0, 70)))
        ey = -rng.uniform(0, 75 * (1 - abs(ex) / 175))
        sx0 = cx + rng.uniform(-R_BIG, R_BIG) * 0.8
        sy0 = base_y - R_BIG + rng.uniform(-R_BIG, R_BIG) * 0.8
        x = sx0 + (cx + ex - sx0) * X.ease(q)
        y = sy0 + (base_y + ey - sy0) * min(1.0, q * q * 1.3)
        sz = rng.choice((8, 10, 12, 14, 18))
        col = rng.choice([(226, 150, 52), (200, 120, 40), (240, 180, 80), (186, 108, 30)])
        d.rectangle([x - sz / 2, y - sz, x + sz / 2, y], fill=col + (255,), outline=(110, 60, 18, 255))


@functools.lru_cache(maxsize=8)
def laddoo_tower(scale=1.0):
    """The little tower of perfect laddoos on a plate (3 + 2 + 1)."""
    r = int(30 * scale)
    w_, h_ = int(260 * scale), int(230 * scale)
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([4, h_ - 46 * scale, w_ - 4, h_ - 4], fill=(240, 240, 250, 255), outline=(120, 120, 150, 255), width=4)
    d.ellipse([30 * scale, h_ - 40 * scale, w_ - 30 * scale, h_ - 14 * scale], fill=(220, 222, 236, 255))
    sp = laddoo(r, 0)
    base = h_ - 30 * scale
    for row, cnt in enumerate((3, 2, 1)):
        for i in range(cnt):
            cx = w_ / 2 + (i - (cnt - 1) / 2) * 2 * r * 0.98
            cy = base - r - row * 2 * r * 0.84
            im.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))
    # a candle on top
    d = ImageDraw.Draw(im)
    tx, ty = w_ / 2, base - r - 2 * 2 * r * 0.84 - r
    d.rectangle([tx - 6, ty - 46, tx + 6, ty + 4], fill=(120, 190, 255, 255), outline=(50, 60, 100, 255), width=2)
    d.ellipse([tx - 9, ty - 72, tx + 9, ty - 46], fill=(255, 200, 60, 255))
    d.ellipse([tx - 4, ty - 64, tx + 4, ty - 52], fill=(255, 250, 200, 255))
    return im


# ---------------------------------------------------------------- the Job Board
JOBS = [('Mix', (255, 170, 205)), ('Roll', (255, 196, 120)), ('Shape', (255, 214, 110)), ('Sparkle', (140, 235, 255))]
JOB_ITEM = ['mix', 'roll', 'shape', 'sparkle']
JUMBLE = [(30, -40, 14), (-50, -110, -10), (60, -170, 20), (-20, -230, -18)]


def job_board(n, ticks=0, jumble=0.0):
    """One big job on top, n small jobs under it; ticked jobs get a tick and a picture of what was made."""
    w_, h_ = 560, 430
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=18, fill=(255, 250, 230, 250), outline=(120, 90, 50, 255), width=6)
    d.text((w_ / 2, 36), 'JOB BOARD', font=S.pix(26), fill=(150, 60, 40, 255), anchor='mm')
    d.rounded_rectangle([40, 64, w_ - 40, 128], radius=12, fill=(230, 90, 120, 255), outline=(120, 40, 60, 255), width=3)
    d.text((w_ / 2, 96), 'Birthday laddoo!', font=S.fred(40, 'Bold'), fill=(255, 255, 255, 255), anchor='mm')
    for i in range(min(n, 4)):
        word, col = JOBS[i]
        y = 176 + i * 62
        dx = dy = 0
        if jumble > 0:
            jx, jy, _ = JUMBLE[i]
            dx, dy = jx * jumble, (100 - i * 62) * jumble * 0.6 + jy * jumble * 0.2
        row = Image.new('RGBA', (w_ - 120, 52), (0, 0, 0, 0))
        rd = ImageDraw.Draw(row)
        rd.rounded_rectangle([0, 0, row.width - 1, 51], radius=10, fill=col + (255,), outline=(70, 50, 40, 255), width=3)
        rd.text((24, 26), f'{i + 1}', font=S.pix(22), fill=(70, 50, 40, 255), anchor='lm')
        rd.text((70, 26), word, font=S.fred(36, 'SemiBold'), fill=(50, 40, 40, 255), anchor='lm')
        if i < ticks:
            ic = table_item(JOB_ITEM[i], 50)
            row.alpha_composite(ic, (row.width - 112, 1))
            bx = row.width - 52
            rd.rounded_rectangle([bx, 8, bx + 36, 44], radius=6, fill=(255, 255, 255, 255), outline=(40, 130, 60, 255), width=3)
            rd.line([(bx + 7, 26), (bx + 16, 36), (bx + 31, 13)], fill=(40, 150, 60, 255), width=6)
        if jumble > 0:
            row = row.rotate(JUMBLE[i][2] * jumble, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(row, (int(60 + dx - (row.width - (w_ - 120)) / 2), int(y - 26 + dy - (row.height - 52) / 2)))
    return im


def table_item(kind, size=110):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = size
    if kind == 'mix':        # a bowl of besan and ghee
        d.chord([s * .08, s * .2, s * .92, s * .96], 0, 180, fill=(120, 170, 220, 255), outline=(50, 60, 100, 255), width=4)
        d.ellipse([s * .1, s * .5, s * .9, s * .68], fill=(236, 190, 100, 255), outline=(50, 60, 100, 255), width=3)
        d.line([(s * .58, s * .58), (s * .8, s * .08)], fill=(150, 100, 50, 255), width=7)
    elif kind == 'roll':     # dough balls
        for i, (x, y) in enumerate([(.3, .66), (.7, .66), (.5, .38)]):
            d.ellipse([s * (x - .19), s * (y - .19), s * (x + .19), s * (y + .19)], fill=(236, 190, 100, 255),
                      outline=(120, 80, 30, 255), width=3)
    elif kind == 'shape':    # nice round laddoos
        sp = laddoo(int(s * 0.2), 0)
        for (x, y) in [(.3, .7), (.7, .7), (.5, .42)]:
            im.alpha_composite(sp, (int(s * x - sp.width / 2), int(s * y - sp.height / 2)))
    elif kind == 'sparkle':  # Pixel's sparkle
        sp = laddoo(int(s * 0.26), 0)
        im.alpha_composite(sp, (int(s / 2 - sp.width / 2), int(s * .6 - sp.height / 2)))
        for (x, y, r) in [(.2, .2, .1), (.82, .26, .08), (.78, .78, .06), (.16, .7, .06)]:
            cx, cy, rr = s * x, s * y, s * r
            d.polygon([(cx, cy - rr * 2), (cx + rr * .5, cy - rr * .5), (cx + rr * 2, cy), (cx + rr * .5, cy + rr * .5),
                       (cx, cy + rr * 2), (cx - rr * .5, cy + rr * .5), (cx - rr * 2, cy), (cx - rr * .5, cy - rr * .5)],
                      fill=(255, 255, 255, 255), outline=(140, 235, 255, 255))
    return im


def tick_times(ep, s):
    """When each job gets its tick, in the line 'Mix. Roll. Shape. Sparkle.'"""
    n7 = E(ep, s, 'n7')
    if n7 is None:
        return None
    return [frac(n7, f) for f in (0.6, 0.71, 0.82, 0.93)]


def sparkle_burst(img, cx, cy, t, t0, n=8, r=120):
    p = t - t0
    if p < 0 or p > 0.9:
        return
    d = ImageDraw.Draw(img)
    for k in range(n):
        a = k * math.tau / n
        q = X.ease(p / 0.9)
        x, y = cx + math.cos(a) * r * q, cy + math.sin(a) * r * q
        sz = 10 * (1 - q) + 3
        d.rectangle([x - sz, y - sz, x + sz, y + sz], fill=(255, 255, 255, int(255 * (1 - q))))


# ---------------------------------------------------------------- blocky shots
def hill_state(ep, s, t, g):
    """(u, r, rot, squash, crumble q, wall n) of the laddoo on Laddoo Hill at time t, per shot."""
    f = first(s)
    if f == 'land':      # the cliffhanger
        j1, bd, wb, cz, rl = (E(ep, s, k) for k in ('j1', 'build', 'wobble', 'cz', 'roll'))
        g0 = frac(j1, 0.5)
        if t < g0:
            return None
        r = R_BIG * X.ease(min(1.0, (t - g0) / (bd['t1'] - g0)))
        rot = 0.0
        if t >= E(ep, s, 'k3')['t0']:
            w = min(1.0, (t - E(ep, s, 'k3')['t0']) / 2.0)
            rot = 14 * w * math.sin(t * 9)
        u = 0.0
        if t >= cz['t0']:
            p = (t - cz['t0']) / (rl['t1'] - cz['t0'])
            u = 0.62 * p * p
            rot = u * 1400
        return u, max(r, 4), rot, 0.0, 0.0, 0
    if f == 'n3':        # the chase
        n3, j2, n4 = (E(ep, s, k) for k in ('n3', 'j2', 'n4'))
        hit = n4['t0'] + 0.25
        if t < hit:
            p = (t - n3['t0']) / (hit - n3['t0'])
            u = 0.45 + 0.55 * (1 - (1 - p) ** 1.4)
        else:
            u = 1.0
        rot = u * 2300
        nw = 0
        if t >= j2['t0']:
            nw = min(10, int((t - j2['t0']) / max(j2['t1'] - j2['t0'], 0.5) * 11) + 1)
        sq = 0.0
        if hit <= t < hit + 0.5:
            sq = math.sin((t - hit) / 0.5 * math.pi) * 0.35
        cr = 0.0
        ct = frac(n4, 0.55)
        if t >= ct:
            cr = min(1.0, (t - ct) / 0.9)
        return u, R_BIG, rot, sq, cr, nw
    if f == 'n5':        # crumbs on the ridge, the wall still standing
        return 1.0, R_BIG, 0.0, 0.0, 1.0, 10
    return None


def back_props(ep, s, t, img, g, info):
    name = s['set']
    f = first(s)
    if name == 'c06_hill':
        X.rec('prop', 'window', info['props']['window'])
        st = hill_state(ep, s, t, g)
        if st is None:
            return
        u, r, rot, sq, cr, nw = st
        draw_wall(img, g, nw)
        cx, cy = laddoo_at(g, u)
        if f == 'land':
            if u == 0:
                cy = ridge_xy(g, START_GX)[1] - r + 8
        if cr < 1.0:
            if cr > 0:
                # breaking apart: the ball fades while the crumbs fly out
                sp = laddoo(int(r), int(rot / 10) % 36).copy()
                sp.putalpha(sp.getchannel('A').point(lambda q: int(q * max(0.0, 1 - cr * 2.2))))
                img.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))
            else:
                draw_laddoo(img, cx, cy, r, rot, sq)
            if r > 30:
                X.rec('prop', 'laddoo', (cx - r, cy - r, cx + r, cy + r))
        if cr > 0:
            crumbs(img, cx + 10, cy + r - 4, cr)
            X.rec('prop', 'crumbs', (cx - 150, cy + r - 80, cx + 170, cy + r))
        # dust puffs while it rolls
        if f in ('land', 'n3') and cr == 0 and u > 0.02 and u < 1.0:
            d = ImageDraw.Draw(img)
            for k in range(4):
                q = (t * 2.2 + k * 0.25) % 1
                d.ellipse([cx - r - 40 * q - 30 - k * 12, cy + r - 30 - 50 * q, cx - r - 40 * q + 10 - k * 12, cy + r + 10 - 50 * q],
                          fill=(240, 230, 210, int(150 * (1 - q))))
        return
    if name == 'table':
        table_back(ep, s, t, img, g, info, f)


def mini_jeebo(img, ep, s, t, g):
    """Jeebo, small and far away, rolling down the hill after the laddoo, then throwing blocks for the wall."""
    n3, j2 = E(ep, s, 'n3'), E(ep, s, 'j2')
    p = min(1.0, max(0.0, (t - n3['t0']) / (n3['t1'] - n3['t0'] + 3.0)))
    gx = -3.2 + 3.6 * X.ease(p)
    sx, gy = ridge_xy(g, gx)
    ev = ep.event_at(s, t)
    talk = ev is not None and ev.get('lid') == 'j2' and ev['t0'] <= t < ev['t1']
    sp, (ax, ay) = X.sprite('jeebo', 0.5 if talk and int(t * 8) % 2 else 0, False, 1.0, 0.6 if talk else 0.0,
                            int(t * 8), 0.55)
    hop = abs(math.sin(t * 8)) * 8 if p < 1 else 0
    img.alpha_composite(sp, (int(sx - ax), int(gy - ay - hop + 6)))
    if t >= j2['t0']:     # blocks arc over the laddoo to the wall
        wx, wy = g.screen(WALL_X, RIDGE_TOP + 3, WALL_Z)
        d = ImageDraw.Draw(img)
        for k in range(3):
            q = ((t - j2['t0']) * 1.8 + k / 3) % 1
            if t > j2['t1'] + 0.3:
                break
            x = sx + (wx + 32 - sx) * q
            y = gy - 160 + (wy - (gy - 160)) * q - 260 * math.sin(q * math.pi)
            d.rectangle([x - 14, y - 14, x + 14, y + 14], fill=(170, 70, 50, 255), outline=(80, 30, 20, 255), width=3)


def table_back(ep, s, t, img, g, info, f):
    X.rec('prop', 'table', info['props']['table'])
    if f == 'n8':        # the birthday morning: warm light
        gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(gl).ellipse([150, 300, 950, 1100], fill=(255, 220, 150, 60))
        img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(60)))


def front_props(ep, s, t, img, g, info):
    name = s['set']
    f = first(s)
    if name == 'c06_hill':
        if f == 'land':
            j1, bd = E(ep, s, 'j1'), E(ep, s, 'build')
            if frac(j1, 0.4) <= t < bd['t1']:          # Jeebo's building sparks fly up the hill
                x, y, k, a = X.place(ep, s, 'jeebo', t)
                tx, ty = laddoo_at(g, 0.0)
                d = ImageDraw.Draw(img)
                for q_ in range(6):
                    q = ((t - j1['t0']) * 1.6 + q_ / 6) % 1
                    bx = x + (tx - x) * q
                    by = (y - 260) + (ty - (y - 260)) * q - 200 * math.sin(q * math.pi)
                    d.rectangle([bx - 10, by - 10, bx + 10, by + 10], fill=(240, 180, 80, 255), outline=(120, 66, 20, 255), width=2)
            c3 = E(ep, s, 'c3')
            if during(ep, s, 'c3', t, 0.3, 0.6):
                X.pop_in(img, X.label('as tall as a HOUSE!', 40, (255, 255, 255), (230, 90, 120, 235), 'fred', (12, 22), 18),
                         540, 560, t, c3['t0'] + 0.3)
            return
        if f == 'n3':
            mini_jeebo(img, ep, s, t, g)
            k4 = E(ep, s, 'k4')
            if during(ep, s, 'k4', t, 0.4, 0.2):
                X.pop_in(img, X.label('WALL!', 50, (255, 255, 255), (200, 80, 60, 240), 'pix', (12, 26), 18), 540, 560, t,
                         k4['t0'] + 0.4)
            n4 = E(ep, s, 'n4')
            hit = n4['t0'] + 0.25
            if hit <= t < hit + 1.2:
                X.pop_in(img, X.label('THUMP!', 50, (255, 255, 255), (240, 150, 40, 240), 'pix', (12, 26), 18), 540, 560, t, hit)
            return
        if f == 'n5':
            k5 = E(ep, s, 'k5')
            if during(ep, s, 'k5', t, 0.4, 0.3):       # the job feels too big: four jobs piled in one heavy cloud
                X.pop_in(img, X.label('mix  roll  sweets\ndecorate  ...?', 36, (255, 255, 255), (90, 90, 120, 230), 'fred',
                                      (12, 22), 18), 540, 600, t, k5['t0'] + 0.4)
            m3 = E(ep, s, 'm3')
            if t >= frac(m3, 0.45):
                X.pop_in(img, X.label('BIG job  =  small jobs', 38, (255, 255, 255), (60, 170, 100, 235), 'fred', (12, 22), 18),
                         540, 600, t, frac(m3, 0.45))
            return
        return
    if name == 'table':
        table_front(ep, s, t, img, g, info, f)


def table_front(ep, s, t, img, g, info, f):
    if f == 'n6':
        n6 = E(ep, s, 'n6')
        ids = ['c5', 'k7', 'j3', 'p3']
        n = sum(1 for k in ids if t >= E(ep, s, k)['t0'] + 0.2)
        tk = tick_times(ep, s)
        ticks = sum(1 for x in tk if t >= x)
        if t >= frac(n6, 0.3):
            X.pop_in(img, job_board(n, ticks), *CARD_XY, t, frac(n6, 0.3))
            for i, tt in enumerate(tk):    # each job's sparkle as it is ticked
                sparkle_burst(img, CARD_XY[0] + 170, CARD_XY[1] - 39 + i * 62, t, tt, 8, 70)
            X.rec('prop', 'job_board', (CARD_XY[0] - 280, CARD_XY[1] - 215, CARD_XY[0] + 280, CARD_XY[1] + 215))
        p3 = E(ep, s, 'p3')
        if during(ep, s, 'p3', t, 0.4, 0.0):
            sparkle_burst(img, CARD_XY[0] + 180, CARD_XY[1] + 150, t, p3['t0'] + 0.4, 10, 90)
        m4 = E(ep, s, 'm4')
        if during(ep, s, 'm4', t, 0.3, 0.0):
            X.pop_in(img, X.label('5. Taste?', 34, (255, 255, 255), (150, 150, 170, 235), 'fred', (10, 20), 16),
                     CARD_XY[0] + 170, CARD_XY[1] + 250, t, m4['t0'] + 0.3)
        return
    if f == 'g1':
        g1, jm, k8, g2 = (E(ep, s, k) for k in ('g1', 'jumble', 'k8', 'g2'))
        q = 0.0
        if jm['t0'] - 0.6 <= t < k8['t0'] + 0.5:
            q = min(1.0, (t - jm['t0'] + 0.6) / 0.6) * (1 - min(1.0, max(0.0, (t - k8['t0']) / 0.5)))
            q *= 0.8 + 0.2 * math.sin(t * 11)
        X.paste_center(img, job_board(4, 4, q), *CARD_XY)
        X.rec('prop', 'job_board', (CARD_XY[0] - 280, CARD_XY[1] - 215, CARD_XY[0] + 280, CARD_XY[1] + 215))
        if during(ep, s, 'k8', t, 0.4, 0.4):
            X.pop_in(img, X.label('one at a time', 38, (255, 255, 255), (60, 170, 100, 235), 'fred', (12, 22), 18),
                     CARD_XY[0], CARD_XY[1] + 250, t, k8['t0'] + 0.4)
        # three Gadbads bounce along the table edge, then droop away
        if g1['t0'] <= t < g2['t1'] + 0.3:
            for i in range(3):
                if t < g1['t0'] + i * 0.25:
                    continue
                sx, sy = g.at(0.2 + i * 3.0, 15.5, 3)
                sad = t >= g2['t0']
                hop = 0 if sad else abs(math.sin((t - g1['t0']) * 6 + i)) * 30
                drop = 0
                if sad:
                    drop = 120 * X.ease(min(1.0, (t - g2['t0'] - 0.6) / 0.8)) if t > g2['t0'] + 0.6 else 0
                sp_, (ax, ay) = X.sprite('gadbad', 0.5 if (not sad and (t * 6 + i) % 1 < 0.5) else 0, sad, 0.0, 0.0,
                                         int(t * 8), 0.7, i)
                if drop:
                    sp_ = sp_.copy()
                    sp_.putalpha(sp_.getchannel('A').point(lambda a: int(a * max(0.0, 1 - drop / 120))))
                img.alpha_composite(sp_, (int(sx - ax), int(sy - ay - hop - 10 + drop)))
        return
    if f == 'n8':
        n8, c7, k9, hm = (E(ep, s, k) for k in ('n8', 'c7', 'k9', 'home'))
        tw = laddoo_tower(1.15)
        cx, cy = CARD_XY[0], CARD_XY[1] + 60
        if t >= n8['t0'] + 0.6:
            X.pop_in(img, tw, cx, cy, t, n8['t0'] + 0.6)
            X.rec('prop', 'laddoo_tower', (cx - tw.width / 2, cy - tw.height / 2, cx + tw.width / 2, cy + tw.height / 2))
        if t >= c7['t0'] + 0.2:
            X.pop_in(img, X.label('HAPPY BIRTHDAY', 34, (255, 255, 255), (230, 90, 120, 240), 'pix', (14, 26), 18),
                     540, 560, t, c7['t0'] + 0.2)
        if during(ep, s, 'k9', t, 0.4, 0.4):
            X.pop_in(img, X.label('4 small jobs', 36, (255, 255, 255), (60, 170, 100, 235), 'fred', (10, 22), 16),
                     cx, cy + 190, t, k9['t0'] + 0.4)
        if t >= hm['t0']:
            img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * X.ease(X.prog(hm, t))))))


def pose(ep, s, who, t, x, y, bl, arm):
    f = first(s)
    if s['set'] == 'c06_hill' and f == 'land':
        if who in ('kabir', 'chutki', 'mausa') and t >= E(ep, s, 'cz')['t0']:
            bl = False
            y -= abs(math.sin(t * 11)) * 14
        if who == 'chutki' and during(ep, s, 'c3', t):
            y -= abs(math.sin(t * 10)) * 16
        if who == 'jeebo' and during(ep, s, 'j1', t, 0.0, 2.0):
            arm = 0.5 + 0.4 * math.sin(t * 14)
    if s['set'] == 'c06_hill' and f == 'n3' and who == 'kabir' and during(ep, s, 'k4', t):
        arm = 0.6 + 0.3 * math.sin(t * 14)
    if s['set'] == 'c06_hill' and f == 'n5' and who == 'kabir' and t < E(ep, s, 'p2')['t0']:
        y += 6          # a little slumped
    if s['set'] == 'table' and f == 'n6' and who == 'chutki' and during(ep, s, 'c5', t):
        y -= abs(math.sin(t * 10)) * 14
    if s['set'] == 'table' and f == 'n8' and who == 'chutki' and during(ep, s, 'c7', t):
        y -= abs(math.sin(t * 10)) * 18
    return x, y, bl, arm


def overlay(ep, s, t, img, text):
    """After the camera: the crash zoom on the rolling laddoo at the end of the cliffhanger; a shake on the thump."""
    if s['set'] != 'c06_hill':
        return img
    f = first(s)
    if f == 'land':
        rl = E(ep, s, 'roll')
        if t >= rl['t0']:
            p = X.ease(min(1.0, (t - rl['t0']) / (rl['t1'] - rl['t0'] - 0.35)))
            z = 1 + 0.45 * p
            cx, cy = 520, 900
            cw, ch = W / z, H / z
            x0 = min(max(cx - cw / 2, 0), W - cw)
            y0 = min(max(cy - ch / 2, 0), H - ch)
            img = img.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BILINEAR).convert('RGBA')
            red = Image.new('RGBA', (W, H), (200, 30, 40, int(60 * p * (0.6 + 0.4 * math.sin(t * 20)))))
            img.alpha_composite(red)
            if t >= rl['t1'] - 0.3:      # freeze to black on the cut
                q = min(1.0, (t - rl['t1'] + 0.3) / 0.3)
                img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(230 * q))))
        return img
    if f == 'n3':
        n4 = E(ep, s, 'n4')
        hit = n4['t0'] + 0.25
        if hit <= t < hit + 0.45:
            a = (1 - (t - hit) / 0.45) * 14
            dx, dy = int(a * math.sin(t * 90)), int(a * math.cos(t * 77))
            out = img.copy()
            out.paste(img, (dx, dy))
            return out
    return img


# ---------------------------------------------------------------- the real shop
def calendar():
    w_, h_ = 270, 168
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 14, w_ - 1, h_ - 1], radius=16, fill=(255, 255, 255, 250), outline=(60, 60, 90, 255), width=5)
    d.rectangle([0, 14, w_ - 1, 62], fill=(230, 90, 120, 255), outline=(60, 60, 90, 255), width=5)
    for x in (70, w_ - 70):
        d.rounded_rectangle([x - 8, 0, x + 8, 30], radius=6, fill=(90, 90, 110, 255))
    d.text((w_ / 2, 39), 'TOMORROW', font=S.pix(20), fill=(255, 255, 255, 255), anchor='mm')
    d.text((w_ / 2, 92), "Mausa-ji's", font=S.fred(34, 'SemiBold'), fill=(50, 40, 60, 255), anchor='mm')
    d.text((w_ / 2, 134), 'birthday!', font=S.fred(34, 'SemiBold'), fill=(50, 40, 60, 255), anchor='mm')
    return im


@functools.lru_cache(maxsize=4)
def laddoo_box(open_=1.0):
    """Rafiq Chacha's big box of twenty laddoos (4 x 5)."""
    w_, h_ = 300, 170
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 18, w_ - 1, h_ - 1], radius=14, fill=(200, 150, 90, 255), outline=(100, 60, 30, 255), width=5)
    d.rectangle([12, 28, w_ - 13, h_ - 11], fill=(240, 220, 180, 255))
    sp = laddoo(14, 0)
    for r in range(4):
        for c in range(5):
            cx, cy = 42 + c * 44, 48 + r * 31
            im.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))
    d.rounded_rectangle([w_ - 74, 0, w_ - 4, 48], radius=12, fill=(230, 90, 120, 255), outline=(100, 40, 60, 255), width=4)
    d.text((w_ - 39, 25), '20', font=S.pix(24), fill=(255, 255, 255, 255), anchor='mm')
    return im


def tidy_card(done=()):
    """One big job (tidy my room), three small jobs: books, toys, clothes, with tick boxes."""
    w_, h_ = 340, 170
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=18, fill=(255, 250, 230, 250), outline=(120, 90, 50, 255), width=5)
    d.text((w_ / 2, 32), 'Tidy my room', font=S.fred(34, 'Bold'), fill=(150, 60, 40, 255), anchor='mm')
    for i in range(3):
        cx, cy = 62 + i * 108, 98
        if i == 0:      # books
            for k, c in enumerate([(230, 90, 90), (90, 150, 230), (90, 190, 110)]):
                d.rectangle([cx - 30 + k * 20, cy - 26, cx - 14 + k * 20, cy + 20], fill=c + (255,), outline=(60, 50, 50, 255), width=2)
        elif i == 1:    # toys
            d.ellipse([cx - 30, cy - 18, cx + 4, cy + 16], fill=(240, 90, 90, 255), outline=(120, 40, 40, 255), width=3)
            d.rectangle([cx + 2, cy - 24, cx + 30, cy + 4], fill=(255, 214, 110, 255), outline=(130, 100, 40, 255), width=3)
        else:           # clothes
            d.polygon([(cx - 30, cy - 18), (cx - 12, cy - 26), (cx + 12, cy - 26), (cx + 30, cy - 18), (cx + 22, cy - 4),
                       (cx + 14, cy - 8), (cx + 14, cy + 20), (cx - 14, cy + 20), (cx - 14, cy - 8), (cx - 22, cy - 4)],
                      fill=(150, 120, 230, 255), outline=(70, 50, 120, 255))
        bx, by = cx - 16, cy + 30
        d.rounded_rectangle([bx, by, bx + 32, by + 30], radius=6, fill=(255, 255, 255, 255), outline=(60, 60, 90, 255), width=3)
        if i in done:
            d.line([(bx + 5, by + 15), (bx + 13, by + 24), (bx + 28, by + 4)], fill=(40, 150, 60, 255), width=6)
    return im


def cabinet():
    w_, h_ = 170, 170
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([20, 20, w_ - 20, h_ - 10], fill=(170, 120, 70, 255), outline=(90, 60, 30, 255), width=5)
    d.line([(w_ / 2, 20), (w_ / 2, h_ - 10)], fill=(90, 60, 30, 255), width=4)
    d.polygon([(w_ / 2, 20), (w_ - 6, 2), (w_ - 6, h_ - 30), (w_ / 2, h_ - 10)], fill=(200, 150, 95, 255), outline=(90, 60, 30, 255))
    # toys spilling out
    d.ellipse([52, 40, 92, 80], fill=(240, 90, 90, 255), outline=(120, 40, 40, 255), width=3)
    d.rectangle([40, 96, 84, 140], fill=(90, 160, 255, 255), outline=(40, 70, 130, 255), width=3)
    d.ellipse([60, 120, 96, 156], fill=(255, 214, 110, 255), outline=(130, 100, 40, 255), width=3)
    return im


def real_back(ep, s, t, img, info):
    name = s['set']
    rect = info['screen']
    f = first(s)
    if name == 'pull':
        X.screen_draw(img, rect, t, 'glow', 1.0)
        return
    if name == 'shop' and f == 'n1':
        n2 = E(ep, s, 'n2')
        if t >= frac(n2, 0.45):
            X.screen_draw(img, rect, t, 'glow', min(1.0, (t - frac(n2, 0.45)) / max(n2['t1'] - frac(n2, 0.45), 0.3)))
            return
    X.screen_draw(img, rect, t, 'off', 0)


def real_front(ep, s, t, img, info):
    name = s['set']
    f = first(s)
    if name == 'pull':
        return _e2().pull_frame(ep, s, t, img, None, info)
    if name == 'shop' and f == 'n1':
        c1, k1, c2, m1, k2, n2 = (E(ep, s, k) for k in ('c1', 'k1', 'c2', 'm1', 'k2', 'n2'))
        if c1['t0'] + 0.4 <= t < m1['t0']:
            X.pop_in(img, calendar(), *LEFT_CARD, t, c1['t0'] + 0.4)
        if frac(k1, 0.5) <= t < m1['t0']:
            big = t >= c2['t0'] + 0.3
            t0 = c2['t0'] + 0.3 if big else frac(k1, 0.5)
            X.pop_in(img, laddoo(80 if big else 50, 0), *RIGHT_CARD, t, t0)
            if big:
                X.pop_in(img, X.label('the BIGGEST!', 30, (255, 255, 255), (230, 90, 120, 240), 'pix', (10, 18), 16),
                         *UNDER_CAP, t, t0 + 0.3)
        if m1['t0'] + 0.3 <= t < k2['t0'] + 0.3:
            X.pop_in(img, X.label('?', 70, (60, 40, 90), (255, 255, 255, 240), 'pix', (16, 24), 22), *LEFT_CARD,
                     t, m1['t0'] + 0.3)
        if t >= k2['t0'] + 0.3 and t < n2['t0'] + 0.3:
            X.pop_in(img, X.label('BUG #6\nmake it BIG?', 24, (200, 50, 50), (255, 245, 150, 245), 'pix', (14, 20), 10),
                     *RIGHT_CARD, t, k2['t0'] + 0.3)
        return img
    if name == 'shop2':
        r1, k10, r2, c8, m6 = (E(ep, s, k) for k in ('r1', 'k10', 'r2', 'c8', 'm6'))
        if t >= r1['t0'] + 0.4:
            X.pop_in(img, laddoo_box(), *LEFT_CARD, t, r1['t0'] + 0.4)
        if frac(r2, 0.2) <= t < c8['t0']:
            X.pop_in(img, X.label('1. all the mixing\n2. all the rolling', 30, (255, 255, 255), (60, 170, 100, 235), 'fred',
                                  (10, 20), 16), RIGHT_CARD[0], RIGHT_CARD[1], t, frac(r2, 0.2))
        if c8['t0'] + 0.3 <= t < m6['t0']:
            X.pop_in(img, X.label('computers too!', 36, (255, 255, 255), (70, 110, 200, 235), 'fred', (10, 22), 16),
                     RIGHT_CARD[0], RIGHT_CARD[1], t, c8['t0'] + 0.3)
        if t >= m6['t0'] + 0.4:
            X.pop_in(img, X.label('one bite\nat a time', 36, (255, 255, 255), (230, 90, 120, 235), 'fred', (10, 22), 16),
                     RIGHT_CARD[0], RIGHT_CARD[1], t, m6['t0'] + 0.4)
        return img
    if name == 'try':
        k11, c9, m7 = E(ep, s, 'k11'), E(ep, s, 'c9'), E(ep, s, 'm7')
        if t >= frac(k11, 0.25):
            done = (1,) if t >= c9['t0'] + 0.3 else ()
            X.pop_in(img, tidy_card(done), *LEFT_CARD, t, frac(k11, 0.25))
        if t >= m7['t0'] + 0.3:
            X.pop_in(img, cabinet(), RIGHT_CARD[0], RIGHT_CARD[1], t, m7['t0'] + 0.3)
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
            out.append((ev['c1']['t0'] + 0.4, 'pop'))
            out.append((frac(ev['k1'], 0.5), 'pop'))
            out.append((ev['c2']['t0'] + 0.3, 'ding'))
            out.append((ev['m1']['t0'] + 0.3, 'blip'))
            out.append((ev['k2']['t0'] + 0.3, 'pop'))
            out.append((frac(ev['n2'], 0.45), 'sparkle'))
        if n == 'pull':
            out.append((ev['fall']['t0'], 'crumble'))
            out.append((ev['fall']['t0'] + 0.3, 'whoosh'))
        if n == 'c06_hill' and f == 'land':
            for i in range(4):
                out.append((s['t0'] + 0.2 + 0.25 * i + 0.55, 'land'))
            out.append((s['t0'] + 1.2, 'pop'))
            out.append((frac(ev['j1'], 0.4), 'whirr'))
            for i in range(8):
                out.append((frac(ev['j1'], 0.5) + i * 0.3, 'place'))
            out.append((ev['c3']['t0'] + 0.3, 'ding'))
            out.append((ev['wobble']['t0'], 'thunk'))
            out.append((ev['cz']['t0'] + 0.2, 'crumble'))
            out.append((ev['roll']['t0'], 'whoosh'))
            out.append((ev['roll']['t1'] - 0.3, 'thunk'))
        if n == 'c06_hill' and f == 'n3':
            for i in range(5):
                out.append((ev['n3']['t0'] + i * 0.9, 'land'))
            out.append((ev['k4']['t0'] + 0.4, 'pop'))
            for i in range(10):
                out.append((ev['j2']['t0'] + i * (ev['j2']['t1'] - ev['j2']['t0']) / 11, 'place'))
            hit = ev['n4']['t0'] + 0.25
            out.append((hit, 'thunk'))
            out.append((hit + 0.05, 'land'))
            out.append((frac(ev['n4'], 0.55), 'crumble'))
        if n == 'c06_hill' and f == 'n5':
            out.append((frac(ev['m3'], 0.45), 'ding'))
        if n == 'table' and f == 'n6':
            out.append((frac(ev['n6'], 0.3), 'pop'))
            for k in ('c5', 'k7', 'j3', 'p3'):
                out.append((ev[k]['t0'] + 0.2, 'place'))
            out.append((ev['p3']['t0'] + 0.4, 'sparkle'))
            out.append((ev['m4']['t0'] + 0.3, 'blip'))
            n7 = ev['n7']
            for f_ in (0.6, 0.71, 0.82, 0.93):
                out.append((frac(n7, f_), 'ding'))
        if n == 'table' and f == 'g1':
            out.append((ev['g1']['t0'], 'glitch'))
            out.append((ev['jumble']['t0'], 'whoosh'))
            out.append((ev['k8']['t0'] + 0.4, 'ding'))
        if n == 'table' and f == 'n8':
            out.append((ev['n8']['t0'] + 0.6, 'pop'))
            out.append((ev['c7']['t0'] + 0.2, 'sparkle'))
            out.append((ev['k9']['t0'] + 0.4, 'coin'))
            out.append((ev['home']['t0'], 'whoosh'))
        if n == 'shop2':
            out.append((ev['r1']['t0'] + 0.4, 'pop'))
            out.append((frac(ev['r2'], 0.2), 'pop'))
            out.append((ev['c8']['t0'] + 0.3, 'ding'))
            out.append((ev['m6']['t0'] + 0.4, 'pop'))
        if n == 'try':
            out.append((frac(ev['k11'], 0.25), 'pop'))
            out.append((ev['c9']['t0'] + 0.3, 'ding'))
            out.append((ev['m7']['t0'] + 0.3, 'thunk'))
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
    s = next(s for s in ep.shots if s['set'] == 'c06_hill' and first(s) == 'n3')
    return frac(ep.ev(s, 'j2'), 0.6)
