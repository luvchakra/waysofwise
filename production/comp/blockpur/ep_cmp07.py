"""Props, gags and sounds for The Ways of Computers S1 E7 "The Map That Left Things Out" (story_cmp07.py).

render.py loads this as ep.hook and sets X = the render module. Every shot is told apart by its set and first event.
Two blocky places of this episode's own are registered in sets.EXTRA at import (sets.py is not touched):
  c07_lake   a grass field with a lake in front ("the blue bit")
  c07_above  Blockpur seen from high above: only the paths and the big places
The pull into Blockpur reuses ep_cmp02's pull_frame.
"""
import math, random, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import voxel as v
import sets as S
import ep_cmp02 as E2

X = None   # set by render.Ep
W, H = v.W, v.H

LAKE_X, LAKE_Z = (6, 15), (3, 11)        # lake blocks (grid x, z) in c07_lake
CARD_XY = (540, 740)                     # the sand map in Ret Ghati: below the top caption, above the heads
SHOP_CARD = (730, 690)                   # cards in the real shop: right of the screen, above Kabir's head
SHOP_LEFT = (196, 700)                   # small labels in the real shop: above Mausa-ji / Rafiq Chacha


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
    return e['t0'] + (e['t1'] - e['t0']) * f


def word_t(ep, s, lid, word):
    """Roughly when a word is said in a line (by its place in the text)."""
    e = E(ep, s, lid)
    i = e['text'].find(word)
    return frac(e, max(0, i) / max(1, len(e['text'])))


def head(ep, s, who, t):
    """(centre x, top y, feet y) of an actor on screen (before the camera, without pose offsets)."""
    x, y, k, a = X.place(ep, s, who, t)
    sp, (ax, ay) = X.sprite(who, 0, False, 0.0, 0.0, 0, round(k, 2))
    bb = sp.getchannel('A').getbbox() or (0, 0, sp.width, sp.height)
    return x - ax + (bb[0] + bb[2]) / 2, y - ay + bb[1], y


# ---------------------------------------------------------------- this episode's blocky places
def make_lake():
    img, g = S.field_base(13)
    for x in range(LAKE_X[0] - 1, LAKE_X[1] + 2):          # a sandy bank round the lake
        for z in range(LAKE_Z[0] - 1, LAKE_Z[1] + 2):
            g.put(x, 0, z, 'sand')
    for x in range(LAKE_X[0], LAKE_X[1] + 1):
        for z in range(LAKE_Z[0], LAKE_Z[1] + 1):
            g.put(x, 0, z, 'blue')
    g.render(img)
    d = ImageDraw.Draw(img)
    rng = random.Random(4)
    for k in range(26):                                      # ripples on the water
        x, z = rng.uniform(LAKE_X[0] + 0.3, LAKE_X[1]), rng.uniform(LAKE_Z[0] + 0.3, LAKE_Z[1] - 0.3)
        sx, sy = g.at(x, z)
        d.line([(sx - 22, sy - 20), (sx + 22, sy - 20)], fill=(200, 230, 255, 170), width=4)
    for k in range(40):                                      # flowers, never in the lake
        x, z = rng.uniform(-3, 17), rng.uniform(1, 19)
        if LAKE_X[0] - 1.5 < x < LAKE_X[1] + 1.5 and LAKE_Z[0] - 1.5 < z < LAKE_Z[1] + 1.5:
            continue
        sx, sy = g.at(x, z)
        c = rng.choice([(255, 90, 90), (255, 220, 70), (250, 250, 250), (200, 120, 255)])
        d.rectangle([sx - 3, sy - 20, sx + 1, sy], fill=(40, 130, 40, 255))
        d.rectangle([sx - 7, sy - 30, sx + 5, sy - 18], fill=c + (255,))
    x0, y0 = g.screen(LAKE_X[0], 0, LAKE_Z[1])
    x1, y1 = g.screen(LAKE_X[1] + 1, 0, LAKE_Z[0])
    lake = (x0, y0 - g.DY, min(W, x1 + g.DX), y1 + g.S)
    return dict(bg=img, grid=g, fg=None, screen=None, slot='top', props={}, lake=lake)


# the view from above: places as (name, centre, size, colour)
UP_US = (300, 1520)
PLACES = [('INPUT GATE', (230, 1000), 130, (43, 179, 163)), ('FORGE', (780, 860), 150, (196, 87, 62)),
          ('VAULT', (720, 1230), 120, (233, 185, 73)), ('HOME', (470, 640), 130, (230, 90, 70))]
UP_PATHS = [[UP_US, (300, 1300), (230, 1300), (230, 1000)], [(230, 1000), (230, 860), (780, 860)],
            [(780, 860), (780, 1230), (720, 1230)], [(230, 1000), (230, 640), (470, 640)]]


def make_above():
    T = 48
    rng = random.Random(21)
    img = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    grass, sand, stone = v.TEX['grass_top'].resize((T, T), Image.NEAREST), v.TEX['sand'].resize((T, T), Image.NEAREST), \
        v.TEX['stone'].resize((T, T), Image.NEAREST)
    dune = v.TEX['dune'].resize((T, T), Image.NEAREST)
    for by in range(0, H, T):
        for bx in range(0, W, T):
            desert = bx + (by - 1300) * 0.9 < 560 and by > 1300      # Ret Ghati, bottom left
            tile = (dune if rng.random() < 0.2 else sand) if desert else grass
            img.paste(tile.convert('RGBA'), (bx, by))
    d = ImageDraw.Draw(img)
    # the lake (top-down) and a few big round tree tops, but not one flower
    d.ellipse([840, 1420, 1160, 1720], fill=(61, 111, 214, 255), outline=(40, 70, 150, 255), width=6)
    for (x, y, r) in [(120, 560, 56), (900, 560, 64), (560, 1080, 50), (990, 1060, 58), (90, 1240, 46), (620, 1560, 44), (700, 420, 50)]:
        d.ellipse([x - r, y - r, x + r, y + r], fill=(46, 120, 46, 255), outline=(30, 80, 30, 255), width=4)
        d.ellipse([x - r * .5, y - r * .6, x + r * .1, y - r * .1], fill=(80, 160, 70, 255))
    # paths: stone tiles three blocks wide
    for path in UP_PATHS:
        for (a, b) in zip(path, path[1:]):
            x0, x1 = sorted((a[0], b[0]))
            y0, y1 = sorted((a[1], b[1]))
            d.rectangle([x0 - 30, y0 - 30, x1 + 30, y1 + 30], fill=(170, 172, 180, 255))
    for path in UP_PATHS:
        for (a, b) in zip(path, path[1:]):
            x0, x1 = sorted((a[0], b[0]))
            y0, y1 = sorted((a[1], b[1]))
            d.rectangle([x0 - 22, y0 - 22, x1 + 22, y1 + 22], fill=(196, 198, 205, 255))
    props = {}
    for name, (cx, cy), sz, col in PLACES:
        h = sz / 2
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle([cx - h + 16, cy - h + 20, cx + h + 16, cy + h + 20], fill=(0, 0, 0, 90))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
        d = ImageDraw.Draw(img)
        d.rectangle([cx - h, cy - h, cx + h, cy + h], fill=col + (255,), outline=(40, 30, 40, 255), width=6)
        dk = tuple(int(c * 0.72) for c in col)
        if name == 'HOME':        # a roof seen from above: two halves
            d.rectangle([cx - h + 6, cy - h + 6, cx + h - 6, cy], fill=dk + (255,))
            d.line([(cx - h, cy), (cx + h, cy)], fill=(40, 30, 40, 255), width=5)
        elif name == 'INPUT GATE':
            d.rectangle([cx - h * .55, cy - h, cx + h * .55, cy + h], fill=(150, 240, 255, 255))
        elif name == 'FORGE':
            d.rectangle([cx - h * .3, cy - h * .3, cx + h * .3, cy + h * .3], fill=(255, 170, 60, 255), outline=dk + (255,), width=5)
        else:
            for k in range(3):
                d.rectangle([cx - h + 12, cy - h + 14 + k * 34, cx + h - 12, cy - h + 30 + k * 34], fill=dk + (255,))
        d.text((cx, cy + h + 34), name, font=S.pix(24), fill=(255, 255, 255, 255), anchor='mm', stroke_width=5,
               stroke_fill=(40, 30, 40, 255))
        props[name.split()[-1].lower()] = (cx - h, cy - h, cx + h, cy + h)
    # the friends: three tiny dots in the sand
    for k, c in enumerate([(255, 170, 205), (255, 196, 120), (235, 235, 210)]):
        x, y = UP_US[0] - 30 + k * 30, UP_US[1] + 40
        d.ellipse([x - 11, y - 11, x + 11, y + 11], fill=c + (255,), outline=(40, 30, 40, 255), width=3)
    return dict(bg=img, grid=S.grid(), fg=None, screen=None, slot='top', props=props)


S.EXTRA['c07_lake'] = make_lake
S.EXTRA['c07_above'] = make_above


# ---------------------------------------------------------------- the maps
@functools.lru_cache(maxsize=None)
def crowded_map(w=300, h=250):
    """Kabir's perfect map: every block, flower, cloud and bug. The road is in there somewhere."""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=14, fill=(255, 246, 218, 255), outline=(140, 100, 50, 255), width=5)
    rng = random.Random(7)
    k = w / 300
    d.line([(20 * k, h - 30 * k), (100 * k, h * 0.55), (190 * k, h * 0.6), (w - 30 * k, 50 * k)], fill=(200, 190, 170, 255),
           width=max(2, int(5 * k)))
    d.ellipse([w * 0.6, h * 0.62, w * 0.86, h * 0.86], fill=(80, 140, 230, 255))     # the "blue bit"
    for i in range(70):
        x, y = rng.uniform(12, w - 16) , rng.uniform(34 * k, h - 14)
        c = rng.choice([(255, 90, 90), (255, 210, 60), (200, 120, 255), (90, 180, 70), (150, 150, 160), (120, 80, 40)])
        r = rng.uniform(2.5, 6) * k
        if rng.random() < 0.35:
            d.rectangle([x - r, y - r, x + r, y + r], fill=c + (255,))
        else:
            d.ellipse([x - r, y - r, x + r, y + r], fill=c + (255,))
    for i in range(14):                                     # clouds
        x, y = rng.uniform(16, w - 40), rng.uniform(34 * k, h - 30)
        d.ellipse([x, y, x + 26 * k, y + 12 * k], fill=(255, 255, 255, 255), outline=(170, 170, 190, 255))
    for i in range(18):                                     # bugs on the leaves
        x, y = rng.uniform(16, w - 16), rng.uniform(34 * k, h - 16)
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(30, 30, 30, 255))
        d.line([(x - 4, y - 3), (x + 4, y + 3)], fill=(30, 30, 30, 255), width=1)
    if w >= 200:
        d.text((w / 2, 20 * k), 'BLOCKPUR', font=S.pix(max(8, int(14 * k))), fill=(140, 70, 30, 255), anchor='mm')
    return im


def held_map(scale=0.36, ang=0.0):
    m = crowded_map()
    m = m.resize((int(m.width * scale), int(m.height * scale)), Image.LANCZOS)
    return m.rotate(ang, expand=True, resample=Image.BICUBIC) if ang else m


def _gate(d, cx, cy, s):
    d.rectangle([cx - s, cy - s, cx - s * .5, cy + s], fill=(43, 179, 163, 255), outline=(30, 70, 70, 255), width=3)
    d.rectangle([cx + s * .5, cy - s, cx + s, cy + s], fill=(43, 179, 163, 255), outline=(30, 70, 70, 255), width=3)
    d.rectangle([cx - s, cy - s, cx + s, cy - s * .55], fill=(43, 179, 163, 255), outline=(30, 70, 70, 255), width=3)


def _forge(d, cx, cy, s):
    d.rectangle([cx - s, cy - s * .8, cx + s, cy + s], fill=(196, 87, 62, 255), outline=(80, 30, 20, 255), width=3)
    d.polygon([(cx - s * .4, cy + s), (cx, cy - s * .2), (cx + s * .4, cy + s)], fill=(255, 180, 60, 255))


def _vault(d, cx, cy, s):
    d.rectangle([cx - s, cy - s * .7, cx + s, cy + s * .8], fill=(233, 185, 73, 255), outline=(110, 70, 20, 255), width=3)
    d.rectangle([cx - s, cy - s * .7, cx + s, cy - s * .2], fill=(201, 154, 46, 255), outline=(110, 70, 20, 255), width=3)
    d.rectangle([cx - s * .18, cy - s * .35, cx + s * .18, cy + s * .1], fill=(110, 70, 20, 255))


def _home(d, cx, cy, s):
    d.rectangle([cx - s * .8, cy - s * .1, cx + s * .8, cy + s], fill=(250, 240, 220, 255), outline=(80, 50, 40, 255), width=3)
    d.polygon([(cx - s, cy), (cx, cy - s * .9), (cx + s, cy)], fill=(220, 80, 70, 255), outline=(80, 50, 40, 255))
    d.rectangle([cx - s * .2, cy + s * .4, cx + s * .2, cy + s], fill=(140, 90, 50, 255))


def star(d, cx, cy, r, col=(255, 210, 50), out=(150, 90, 20)):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=col + (255,), outline=out + (255,))


# where things sit on the sand map (fractions of its size)
SM = [('road', None), ('gate', (0.2, 0.62)), ('forge', (0.48, 0.3)), ('vault', (0.78, 0.62)), ('home', (0.8, 0.22))]
SM_ROAD = [(0.06, 0.92), (0.2, 0.86), (0.2, 0.62), (0.48, 0.62), (0.48, 0.3), (0.48, 0.62), (0.78, 0.62), (0.78, 0.4),
           (0.8, 0.22)]


@functools.lru_cache(maxsize=None)
def sand_map(n, extras=0, glow=False, w=560, h=400):
    """The new map, drawn big in the sand: n of road, gate, forge, vault, home; extras = Gadbad clouds and flowers."""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=16, fill=(236, 205, 140, 250),
                        outline=(255, 220, 90, 255) if glow else (170, 120, 60, 255), width=10 if glow else 7)
    rng = random.Random(3)
    for k in range(60):
        x, y = rng.uniform(14, w - 14), rng.uniform(14, h - 14)
        d.rectangle([x, y, x + 4, y + 4], fill=(215, 180, 110, 255))
    if n >= 1:
        pts = [(x * w, y * h) for x, y in SM_ROAD]
        d.line(pts, fill=(130, 90, 45, 255), width=16, joint='curve')
    fns = {'gate': _gate, 'forge': _forge, 'vault': _vault, 'home': _home}
    lab = {'gate': 'GATE', 'forge': 'FORGE', 'vault': 'VAULT', 'home': 'HOME'}
    for i, (name, pos) in enumerate(SM[1:], 1):
        if n <= i:
            break
        cx, cy = pos[0] * w, pos[1] * h
        fns[name](d, cx, cy, 34)
        d.text((cx, cy + 58), lab[name], font=S.fred(26, 'Bold'), fill=(90, 55, 25, 255), anchor='mm')
    if n >= 5:
        star(d, 0.8 * w + 46, 0.22 * h - 40, 26)
    rng = random.Random(9)
    for k in range(extras):                                  # what the Gadbads add
        x, y = rng.uniform(40, w - 60), rng.uniform(40, h - 50)
        if k % 2 == 0:
            d.ellipse([x, y, x + 50, y + 24], fill=(255, 255, 255, 255), outline=(160, 150, 200, 255), width=2)
            d.ellipse([x + 12, y - 10, x + 38, y + 14], fill=(255, 255, 255, 255))
        else:
            d.rectangle([x + 8, y + 8, x + 11, y + 26], fill=(40, 130, 40, 255))
            d.ellipse([x, y, x + 20, y + 16], fill=(255, 90, 160, 255))
    return im


@functools.lru_cache(maxsize=None)
def small_simple_map(scale=0.36):
    m = sand_map(5)
    return m.resize((int(m.width * scale), int(m.height * scale)), Image.LANCZOS)


@functools.lru_cache(maxsize=None)
def no_flower(w=220):
    im = Image.new('RGBA', (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, w - 4, w - 4], radius=26, fill=(255, 255, 255, 235), outline=(60, 60, 90, 255), width=5)
    c = w / 2
    d.rectangle([c - 5, c, c + 5, c + 70], fill=(40, 130, 40, 255))
    for k in range(5):
        a = k / 5 * math.tau
        d.ellipse([c + 30 * math.cos(a) - 22, c - 20 + 30 * math.sin(a) - 22, c + 30 * math.cos(a) + 22,
                   c - 20 + 30 * math.sin(a) + 22], fill=(255, 130, 170, 255))
    d.ellipse([c - 16, c - 36, c + 16, c - 4], fill=(255, 210, 60, 255))
    d.line([(30, 30), (w - 30, w - 30)], fill=(220, 50, 50, 255), width=14)
    d.line([(w - 30, 30), (30, w - 30)], fill=(220, 50, 50, 255), width=14)
    return im


# ---------------------------------------------------------------- real-shop cards
@functools.lru_cache(maxsize=None)
def phone_map(w=190, h=320):
    """Rafiq Chacha's phone: a wedding map with every shop in the city on it."""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=26, fill=(40, 44, 60, 255))
    x0, y0, x1, y1 = 14, 34, w - 14, h - 34
    d.rectangle([x0, y0, x1, y1], fill=(236, 240, 230, 255))
    rng = random.Random(5)
    for k in range(14):
        y = rng.uniform(y0, y1)
        d.line([(x0, y), (x1, y + rng.uniform(-20, 20))], fill=(255, 255, 255, 255), width=4)
        x = rng.uniform(x0, x1)
        d.line([(x, y0), (x + rng.uniform(-20, 20), y1)], fill=(255, 255, 255, 255), width=4)
    for k in range(90):
        x, y = rng.uniform(x0 + 4, x1 - 8), rng.uniform(y0 + 4, y1 - 8)
        c = rng.choice([(230, 80, 80), (80, 140, 230), (240, 170, 50), (90, 180, 90), (160, 90, 200)])
        d.rectangle([x, y, x + 7, y + 7], fill=c + (255,))
    px, py = x1 - 34, y0 + 40
    d.ellipse([px - 16, py - 16, px + 16, py + 16], fill=(230, 40, 60, 255), outline=(120, 20, 30, 255), width=3)
    d.polygon([(px - 10, py + 10), (px + 10, py + 10), (px, py + 30)], fill=(230, 40, 60, 255))
    d.rounded_rectangle([w / 2 - 24, 12, w / 2 + 24, 20], radius=4, fill=(90, 94, 120, 255))
    return im


@functools.lru_cache(maxsize=None)
def three_lines(n, w=250, h=230):
    """Kabir's better map for Chacha: three lines and a star."""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=16, fill=(255, 252, 240, 250), outline=(80, 110, 180, 255), width=6)
    pts = [(36, h - 36), (36, 110), (150, 110), (150, 62)]
    for i in range(min(n, 3)):
        d.line([pts[i], pts[i + 1]], fill=(60, 100, 210, 255), width=16)
    if n >= 4:
        star(d, 190, 62, 34)
    return im


@functools.lru_cache(maxsize=None)
def whisker_sketch(w=250, h=230):
    """Kabir's drawing of Mausa-ji: every single whisker."""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=16, fill=(255, 252, 240, 250), outline=(150, 110, 60, 255), width=6)
    cx, cy = w / 2, h / 2 + 10
    ink = (60, 60, 80, 255)
    d.ellipse([cx - 84, cy - 96, cx - 30, cy - 42], fill=(200, 200, 205, 255), outline=ink, width=3)
    d.ellipse([cx + 30, cy - 96, cx + 84, cy - 42], fill=(200, 200, 205, 255), outline=ink, width=3)
    d.ellipse([cx - 60, cy - 60, cx + 60, cy + 50], fill=(210, 210, 215, 255), outline=ink, width=3)
    d.ellipse([cx - 30, cy - 24, cx - 18, cy - 10], fill=ink)
    d.ellipse([cx + 18, cy - 24, cx + 30, cy - 10], fill=ink)
    d.ellipse([cx - 9, cy + 4, cx + 9, cy + 18], fill=(240, 130, 150, 255))
    for k in range(9):
        a = -0.5 + k * 0.125
        for sgn in (-1, 1):
            x0, y0 = cx + sgn * 14, cy + 12
            d.line([(x0, y0), (x0 + sgn * 95 * math.cos(a), y0 + 95 * math.sin(a))], fill=ink, width=2)
    return im


@functools.lru_cache(maxsize=None)
def bed_map(fridge=False, w=250, h=310):
    """The try-it game: a map from bed to kitchen with only what you need."""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=16, fill=(255, 252, 240, 250), outline=(60, 150, 100, 255), width=6)
    f = S.fred(24, 'Bold')
    ink = (50, 50, 70, 255)
    boxes = [('BED', (64, 50)), ('DOOR', (180, 50)), ('HALL', (180, 150)), ('KITCHEN', (110, 250))]
    for a, b in zip(boxes, boxes[1:]):
        (x0, y0), (x1, y1) = a[1], b[1]
        for q in range(8):
            p0, p1 = q / 8, q / 8 + 0.06
            d.line([(x0 + (x1 - x0) * p0, y0 + (y1 - y0) * p0), (x0 + (x1 - x0) * p1, y0 + (y1 - y0) * p1)], fill=(230, 90, 80, 255),
                   width=6)
    for name, (x, y) in boxes:
        tw = d.textlength(name, font=f)
        d.rounded_rectangle([x - tw / 2 - 10, y - 20, x + tw / 2 + 10, y + 20], radius=8, fill=(220, 240, 255, 255), outline=ink,
                            width=3)
        d.text((x, y), name, font=f, fill=ink, anchor='mm')
    if fridge:
        d.rounded_rectangle([170, 160, 236, 296], radius=8, fill=(250, 252, 255, 255), outline=ink, width=4)
        d.line([(170, 208), (236, 208)], fill=ink, width=3)
        d.rectangle([180, 184, 186, 200], fill=ink)
        d.rectangle([180, 220, 186, 250], fill=ink)
    return im


# ---------------------------------------------------------------- dusk over Ret Ghati
@functools.lru_cache(maxsize=24)
def dusk_layer(k):
    """Sunset light: a warm wash over everything, purple from the top, a little darker. k 0..1."""
    im = Image.new('RGBA', (W, H), (255, 120, 60, int(38 * k)))
    a = (np.linspace(1, 0, H) ** 1.8 * 160 * k).astype(np.uint8)
    top = Image.new('RGBA', (W, H), (70, 30, 110, 0))
    top.putalpha(Image.fromarray(np.repeat(a[:, None], W, axis=1), 'L'))
    im.alpha_composite(top)
    im.alpha_composite(Image.new('RGBA', (W, H), (20, 10, 40, int(36 * k))))
    return im


def dusk_k(ep, s, t):
    """How far the sun has gone down in this shot."""
    f = first(s)
    if s['set'] == 'ghati':
        if f == 'n4':
            n4, dk = E(ep, s, 'n4'), E(ep, s, 'dusk')
            if t < dk['t0']:
                return 0.15 + 0.45 * X.ease((t - n4['t0']) / max(1e-3, dk['t0'] - n4['t0']))
            return 0.6 + 0.4 * X.ease(X.prog(dk, t))
        return {'n5': 0.62, 'c4': 0.66, 'n7': 0.7, 'g1': 0.74}.get(f, 0.0)
    if s['set'] == 'c07_lake' and f == 'n8':
        return 0.8
    return 0.0


# ---------------------------------------------------------------- Chutki follows the map
def lake_target(ep, s):
    info = S.build('c07_lake')
    x0, y0, x1, y1 = info['lake']
    return x0 + 230


def chutki_walk(ep, s, t, x):
    """(dx, dy) for Chutki at rest x: walking to the lake (first lake shot), round it (last lake shot)."""
    f = first(s)
    if f == 'land':
        n2, n3 = E(ep, s, 'n2'), E(ep, s, 'n3')
        t0, t1 = n2['t0'] + 0.4, frac(n3, 0.75)
        q = X.ease((t - t0) / (t1 - t0))
        dx = (lake_target(ep, s) - x) * q
        bob = abs(math.sin(t * 9)) * 12 if t0 < t < t1 else 0
        if t >= t1:
            bob = abs(math.sin(t * 13)) * 8 if during(ep, s, 'c3', t) else 0
        return dx, -bob
    if f == 'n8':
        n8, rd = E(ep, s, 'n8'), E(ep, s, 'round')
        t0, t1 = n8['t0'] + 0.5, rd['t1']
        q = X.ease((t - t0) / (t1 - t0))
        bob = abs(math.sin(t * 9)) * 12 if t0 < t < t1 else 0
        return (780 - x) * q, -bob - 26 * math.sin(q * math.pi)
    return 0.0, 0.0


def hand(ep, s, who, t, dx=0.0, dy=0.0):
    hx, ht, hf = head(ep, s, who, t)
    return hx + dx + 70, ht + dy + (hf - ht) * 0.5


# ---------------------------------------------------------------- blocky shots
def back_props(ep, s, t, img, g, info):
    name = s['set']
    f = first(s)
    if name == 'c07_lake' and f == 'land':
        n3 = E(ep, s, 'n3')
        if t >= n3['t0']:
            X.rec('prop', 'lake', info['lake'])
        return
    if name == 'c07_above':
        return


def front_props(ep, s, t, img, g, info):
    name = s['set']
    f = first(s)
    d = ImageDraw.Draw(img)
    if name == 'c07_lake' and f == 'land':
        sp_ = E(ep, s, 'splash')
        x, y, k, a = X.place(ep, s, 'chutki', t)
        dx, dy = chutki_walk(ep, s, t, x)
        if t < sp_['t0'] + 0.15:     # the map in her hand, held up to read
            if a > 0.5:
                hx, hy = hand(ep, s, 'chutki', t, dx, dy)
                m = held_map(0.4, 6 * math.sin(t * 3))
                X.paste_center(img, m, hx, hy - 120)
        else:                        # the map floats on the water, soaked
            q = min(1.0, (t - sp_['t0']) / 0.6)
            m = held_map(0.36, 20 + 8 * math.sin(t * 2))
            X.paste_center(img, m, x + dx + 170, y + 40 - 30 * (1 - q), alpha=0.85)
        if t >= sp_['t0']:
            # water round her legs, and the splash
            cx, fy = x + dx, y
            ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            od.ellipse([cx - 120, fy - 62, cx + 120, fy + 30], fill=(61, 111, 214, 235), outline=(200, 230, 255, 220), width=5)
            img.alpha_composite(ov)
            p = t - sp_['t0']
            if p < 1.2:
                rng = random.Random(2)
                for kk in range(22):
                    ang = rng.uniform(-2.7, -0.45)
                    sp = rng.uniform(260, 520)
                    xx = cx + math.cos(ang) * sp * p
                    yy = fy - 40 + math.sin(ang) * sp * p + 520 * p * p
                    r = rng.uniform(7, 13)
                    d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(170, 215, 255, 235))
            if during(ep, s, 'c3', t):
                rng = random.Random(int(t * 8))
                hx, ht, hf = head(ep, s, 'chutki', t)
                for kk in range(4):
                    xx = hx + dx + rng.uniform(-80, 80)
                    yy = ht + rng.uniform(30, (hf - ht) * 0.6)
                    d.rectangle([xx, yy, xx + 8, yy + 14], fill=(140, 200, 255, 230))
        if during(ep, s, 'n3', t, (E(ep, s, 'n3')['t1'] - E(ep, s, 'n3')['t0']) * 0.4):
            X.pop_in(img, X.label('the blue bit?', 40, (255, 255, 255), (61, 111, 214, 235), 'fred', (12, 22), 18), 640, 860,
                     t, frac(E(ep, s, 'n3'), 0.4))
        if t >= sp_['t0'] and t < sp_['t1'] + 0.4:
            X.pop_in(img, X.label('SPLASH!', 58, (255, 255, 255), (40, 120, 220, 240), 'pix', (14, 30), 18), 600, 860, t,
                     sp_['t0'])
        return
    if name == 'c07_above':
        p2 = E(ep, s, 'p2')
        for word, place in (('Input Gate', 'INPUT GATE'), ('Forge', 'FORGE'), ('road home', 'HOME'), ('Vault', 'VAULT')):
            if word not in p2['text']:
                continue
            t0 = word_t(ep, s, 'p2', word)
            if t0 <= t < p2['t1'] + 0.6:
                (cx, cy), sz = next((c, z) for n_, c, z, col in PLACES if n_ == place)
                r = sz / 2 + 18 + 6 * math.sin(t * 6)
                ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(ov).rectangle([cx - r, cy - r, cx + r, cy + r], outline=(255, 230, 90, 230), width=12)
                img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(3)))
        return
    if name == 'c07_lake' and f == 'n8':
        x, y, k, a = X.place(ep, s, 'chutki', t)
        dx, dy = chutki_walk(ep, s, t, x)
        hx, hy = hand(ep, s, 'chutki', t, dx, dy)
        X.paste_center(img, small_simple_map(0.34), hx + 30, hy - 30)
        rd, hm = E(ep, s, 'round'), E(ep, s, 'home')
        if t >= rd['t0']:
            X.pop_in(img, X.label('no splash!', 48, (255, 255, 255), (60, 170, 100, 240), 'fred', (12, 24), 18), 560, 860,
                     t, rd['t0'])
        if t >= hm['t0']:
            img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * X.ease(X.prog(hm, t))))))
        return
    if name != 'ghati':
        return
    if f == 'n4':
        n4, gone, cz = E(ep, s, 'n4'), E(ep, s, 'gone'), E(ep, s, 'cz')
        wind0 = frac(n4, 0.12)
        if wind0 <= t < cz['t1']:
            rng = random.Random(5)
            for kk in range(26):          # hot wind: sand streaks right to left
                sp = rng.uniform(700, 1300)
                yy = rng.uniform(760, 1700)
                xx = W + 200 - ((t - wind0) * sp + rng.uniform(0, 1400)) % (W + 400)
                ln = rng.uniform(60, 160)
                d.line([(xx, yy), (xx + ln, yy)], fill=(255, 235, 190, 150), width=4)
        fly0 = word_t(ep, s, 'n4', 'whoosh')
        hx, hy = hand(ep, s, 'chutki', t)
        if t < fly0:
            X.paste_center(img, held_map(0.4, 8 * math.sin(t * 5)), hx, hy - 120)
        else:
            p = (t - fly0) / max(0.5, gone['t1'] - fly0)
            if p < 1.4:
                q = min(1.0, p)
                sx, sy = hx, hy - 120
                ex, ey = 860, 380
                xx = sx + (ex - sx) * X.ease(q) + 60 * math.sin(q * 7)
                yy = sy + (ey - sy) * (1 - (1 - q) ** 2)
                sc = 0.4 * (1 - 0.82 * q)
                X.paste_center(img, held_map(max(0.05, sc), q * 540), xx, yy)
        return
    if f == 'n5':
        n5 = E(ep, s, 'n5')
        for i, (w_, fr, col) in enumerate([('Sand.', 0.5, (230, 180, 90)), ('More sand.', 0.66, (220, 160, 70)),
                                          ('One cactus.', 0.82, (79, 157, 74))]):
            nxt = frac(n5, [0.66, 0.82, 1.0][i]) if i < 2 else E(ep, s, 'k3')['t0']
            if frac(n5, fr) <= t < nxt:
                X.pop_in(img, X.label(w_, 52, (255, 255, 255), col + (240,), 'fred', (12, 26), 18), 540, 760, t, frac(n5, fr))
        p1 = E(ep, s, 'p1')
        if t >= p1['t0']:
            px, pt, pf = head(ep, s, 'pixel', t)
            X.bubble(img, px, pt - 60, '!', 64)
        return
    if f == 'c4':
        c4, m3 = E(ep, s, 'c4'), E(ep, s, 'm3')
        if c4['t0'] + 0.3 <= t < m3['t0'] + 0.3:
            X.pop_in(img, no_flower(), 540, 760, t, c4['t0'] + 0.3)
        if t >= frac(m3, 0.35):
            X.pop_in(img, X.label('Keep what you NEED.\nLeave the rest OUT.', 46, (255, 255, 255), (60, 120, 200, 240), 'fred',
                                  (14, 26), 18), 540, 760, t, frac(m3, 0.35))
        return
    if f == 'n7':
        n7, j1, k4, c5 = E(ep, s, 'n7'), E(ep, s, 'j1'), E(ep, s, 'k4'), E(ep, s, 'c5')
        if t >= n7['t0'] + 0.4:
            n = 0
            for i, wd in enumerate(['Road', 'Gate', 'Forge', 'Vault', 'Home']):
                if t >= word_t(ep, s, 'j1', wd):
                    n = i + 1
            m = sand_map(n, 0, t >= c5['t0'])
            X.pop_in(img, m, *CARD_XY, t, n7['t0'] + 0.4)
            X.rec('prop', 'sand_map', (CARD_XY[0] - 280, CARD_XY[1] - 200, CARD_XY[0] + 280, CARD_XY[1] + 200))
        if k4['t0'] + 0.3 <= t < c5['t0']:
            X.pop_in(img, X.label('5 things!', 46, (255, 255, 255), (230, 120, 40, 240), 'fred', (12, 24), 18), 540, 1030, t,
                     k4['t0'] + 0.3)
        if t >= c5['t0'] + 0.3:
            X.pop_in(img, X.label('1 second!', 46, (255, 255, 255), (60, 170, 100, 240), 'fred', (12, 24), 18), 540, 1030, t,
                     c5['t0'] + 0.3)
        return
    if f == 'g1':
        g1, k5, g2 = E(ep, s, 'g1'), E(ep, s, 'k5'), E(ep, s, 'g2')
        extras = 0
        if t >= g1['t0'] + 0.5:
            extras = min(8, int((t - g1['t0'] - 0.5) * 5) + 1)
        wipe = X.prog(k5, t, 0.8) if t >= frac(k5, 0.45) else 0.0
        if t >= frac(k5, 0.45):
            wipe = min(1.0, (t - frac(k5, 0.45)) / 0.5)
        if wipe >= 1:
            extras = 0
        X.paste_center(img, sand_map(5, extras), *CARD_XY)
        if 0 < wipe < 1:
            ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            xx = CARD_XY[0] - 300 + wipe * 600
            ImageDraw.Draw(ov).rectangle([xx - 40, CARD_XY[1] - 200, xx + 40, CARD_XY[1] + 200], fill=(255, 240, 200, 180))
            img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(10)))
        X.rec('prop', 'sand_map', (CARD_XY[0] - 280, CARD_XY[1] - 200, CARD_XY[0] + 280, CARD_XY[1] + 200))
        # three Gadbads hop on the edge of the map, then hop off sadly
        for i, (gx, gy) in enumerate([(700, 1010), (800, 1000), (600, 1020)]):
            t0 = g1['t0'] - 0.4 + i * 0.25
            if t < t0:
                continue
            p = min(1.0, (t - t0) / 0.9)
            xx = W + 140 + (gx - W - 140) * X.ease(p)
            hop = abs(math.sin(t * 7 + i)) * 20 if p < 1 else abs(math.sin(t * 4 + i)) * 8
            if t >= frac(g2, 0.5):
                q = min(1.0, (t - frac(g2, 0.5)) / 1.2)
                xx += q * 520
                hop = abs(math.sin(t * 5 + i)) * 10
            sad = t >= k5['t1']
            spr, (ax, ay) = X.sprite('gadbad', 0 if sad else (0.5 if int(t * 6 + i) % 2 else 0), sad, 0.0, 0.0,
                                     int(t * 8), 0.75, i + 3)
            img.alpha_composite(spr, (int(xx - ax), int(gy - ay - hop)))
        return


def pose(ep, s, who, t, x, y, bl, arm):
    f = first(s)
    if s['set'] == 'c07_lake' and who == 'chutki':
        dx, dy = chutki_walk(ep, s, t, x)
        x, y = x + dx, y + dy
        if f == 'land' and after(ep, s, 'splash', t) and not during(ep, s, 'c3', t):
            bl = True
        arm = 0.8 if f == 'n8' or not after(ep, s, 'splash', t) else arm
    if s['set'] == 'ghati' and f == 'n4' and who in ('kabir', 'chutki', 'mausa'):
        cz = E(ep, s, 'cz')
        if t >= cz['t0']:
            y -= abs(math.sin(t * 14)) * 6
    if s['set'] == 'ghati' and f == 'n5' and who == 'kabir' and during(ep, s, 'k3', t):
        bl = True
    if s['set'] == 'ghati' and f == 'n7' and who == 'jeebo' and during(ep, s, 'j1', t):
        arm = 0.5 + 0.5 * math.sin(t * 12)
    if s['set'] == 'ghati' and f == 'n7' and who == 'chutki' and during(ep, s, 'c5', t):
        y -= abs(math.sin(t * 10)) * 14
    return x, y, bl, arm


def overlay(ep, s, t, img, text):
    """After the camera: the sun goes down over Ret Ghati (and over the lake on the way home)."""
    k = dusk_k(ep, s, t)
    if k > 0:
        img = img.copy()
        img.alpha_composite(dusk_layer(round(k * 20) / 20))
    if s['set'] == 'ghati' and first(s) == 'n4':
        dk = E(ep, s, 'dusk')
        if t >= dk['t0']:     # the last light: a vignette closes in
            q = X.ease(X.prog(dk, t))
            vg = Image.new('L', (W, H), 0)
            ImageDraw.Draw(vg).ellipse([-200 + 260 * q, 200 + 300 * q, W + 200 - 260 * q, H - 100 - 200 * q], fill=255)
            vg = vg.filter(ImageFilter.GaussianBlur(120))
            dark = Image.new('RGBA', (W, H), (10, 6, 24, int(235 * q)))
            from PIL import ImageChops
            dark.putalpha(ImageChops.subtract(dark.getchannel('A'), vg.point(lambda a: int(a * 0.9))))
            img.alpha_composite(dark)
    return img


# ---------------------------------------------------------------- the real shop
def real_back(ep, s, t, img, info):
    name = s['set']
    rect = info['screen']
    if name == 'pull':
        X.screen_draw(img, rect, t, 'glow', 1.0)
        return
    if name == 'shop':
        m1 = E(ep, s, 'm1')
        if t >= frac(m1, 0.5):
            X.screen_draw(img, rect, t, 'glow', X.prog(m1, t))
        else:
            X.screen_draw(img, rect, t, 'off', 0)
        return
    X.screen_draw(img, rect, t, 'off', 0)


def real_front(ep, s, t, img, info):
    name = s['set']
    if name == 'pull':
        return _e2().pull_frame(ep, s, t, img, None, info)
    if name == 'shop':
        n1, c1, k2, m1 = E(ep, s, 'n1'), E(ep, s, 'c1'), E(ep, s, 'k2'), E(ep, s, 'm1')
        if t >= frac(n1, 0.45):
            X.pop_in(img, crowded_map(), *SHOP_CARD, t, frac(n1, 0.45))
            X.rec('prop', 'map', (SHOP_CARD[0] - 150, SHOP_CARD[1] - 125, SHOP_CARD[0] + 150, SHOP_CARD[1] + 125))
        if c1['t0'] + 0.4 <= t < k2['t0']:
            X.pop_in(img, X.label('road?', 46, (255, 255, 255), (150, 70, 200, 235), 'fred', (12, 22), 18), *SHOP_LEFT, t,
                     c1['t0'] + 0.4)
        if k2['t0'] + 0.3 <= t < m1['t1']:
            X.pop_in(img, X.label('BUG #7\ntoo much?', 30, (255, 255, 255), (220, 70, 60, 240), 'pix', (12, 18), 16), *SHOP_LEFT, t,
                     k2['t0'] + 0.3)
        if t >= frac(m1, 0.5):
            x0, y0, x1, y1 = info['screen']
            q = X.prog(m1, t)
            ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(ov).rectangle([x0 - 40 * q, y0 - 40 * q, x1 + 40 * q, y1 + 40 * q], outline=(150, 255, 200, 200),
                                         width=18)
            img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(10)))
        return img
    if name == 'shop2':
        r1, k6, r2, c6, m4 = (E(ep, s, k) for k in ('r1', 'k6', 'r2', 'c6', 'm4'))
        if r1['t0'] + 0.3 <= t < c6['t0']:
            X.pop_in(img, phone_map(), SHOP_LEFT[0], 700, t, r1['t0'] + 0.3)
        if k6['t0'] + 0.5 <= t < m4['t0'] + 0.2:
            n = 1 + int((t - k6['t0'] - 0.5) / 0.55)
            if t >= r2['t0']:
                n = 4
            X.pop_in(img, three_lines(min(4, n)), *SHOP_CARD, t, k6['t0'] + 0.5)
            X.rec('prop', 'three_lines', (SHOP_CARD[0] - 125, SHOP_CARD[1] - 115, SHOP_CARD[0] + 125, SHOP_CARD[1] + 115))
        if t >= m4['t0'] + 0.2:
            X.pop_in(img, whisker_sketch(), *SHOP_CARD, t, m4['t0'] + 0.2)
        return img
    if name == 'try':
        k8, c7, m5 = E(ep, s, 'k8'), E(ep, s, 'c7'), E(ep, s, 'm5')
        if t >= k8['t0'] + 0.6:
            X.pop_in(img, bed_map(t >= c7['t0'] + 0.3), SHOP_CARD[0], SHOP_CARD[1], t, k8['t0'] + 0.6)
            X.rec('prop', 'bed_map', (SHOP_CARD[0] - 125, SHOP_CARD[1] - 155, SHOP_CARD[0] + 125, SHOP_CARD[1] + 155))
        if t >= m5['t0'] + 0.4:
            X.pop_in(img, X.label('hunger!', 44, (255, 255, 255), (230, 120, 40, 240), 'fred', (12, 22), 18), *SHOP_LEFT, t,
                     m5['t0'] + 0.4)
        return img
    return img


# ---------------------------------------------------------------- sounds
def cue_events(ep):
    out = []
    for s in ep.shots:
        ev = {e.get('lid') or e.get('name'): e for e in s['events']}
        n = s['set']
        f = first(s)
        if n == 'shop':
            out.append((frac(ev['n1'], 0.45), 'pop'))
            out.append((ev['c1']['t0'] + 0.4, 'pop'))
            out.append((ev['k2']['t0'] + 0.3, 'glitch'))
            out.append((ev['m1']['t1'] - 0.4, 'sparkle'))
        if n == 'pull':
            out.append((ev['fall']['t0'], 'crumble'))
            out.append((ev['fall']['t0'] + 0.3, 'whoosh'))
        if n == 'c07_lake' and f == 'land':
            for i in range(4):
                out.append((s['t0'] + 0.2 + 0.25 * i + 0.55, 'land'))
            n2, n3 = ev['n2'], ev['n3']
            t0, t1 = n2['t0'] + 0.4, frac(n3, 0.75)
            k = 0
            while t0 + k * 0.45 < t1:
                out.append((t0 + k * 0.45, 'place'))
                k += 1
            out.append((ev['splash']['t0'], 'land'))
            out.append((ev['splash']['t0'] + 0.05, 'whoosh'))
        if n == 'ghati' and f == 'n4':
            out.append((frac(ev['n4'], 0.12), 'whoosh'))
            fly = ev['n4']['t0'] + (ev['n4']['t1'] - ev['n4']['t0']) * max(0, ev['n4']['text'].find('whoosh')) / len(ev['n4']['text'])
            out.append((fly, 'whoosh'))
            out.append((ev['dusk']['t0'] + 0.4, 'thunk'))
        if n == 'ghati' and f == 'n5':
            for fr in (0.5, 0.66, 0.82):
                out.append((frac(ev['n5'], fr), 'pop'))
            out.append((ev['p1']['t0'], 'ding'))
        if n == 'c07_above':
            out.append((ev['rise']['t0'], 'whirr'))
            out.append((ev['p2']['t0'], 'sparkle'))
        if n == 'ghati' and f == 'c4':
            out.append((ev['c4']['t0'] + 0.3, 'pop'))
            out.append((frac(ev['m3'], 0.35), 'ding'))
        if n == 'ghati' and f == 'n7':
            out.append((ev['n7']['t0'] + 0.4, 'pop'))
            j1 = ev['j1']
            for wd in ('Road', 'Gate', 'Forge', 'Vault', 'Home'):
                out.append((j1['t0'] + (j1['t1'] - j1['t0']) * j1['text'].find(wd) / len(j1['text']), 'place'))
            out.append((ev['k4']['t0'] + 0.3, 'pop'))
            out.append((ev['c5']['t0'] + 0.3, 'ding'))
        if n == 'ghati' and f == 'g1':
            out.append((ev['g1']['t0'], 'glitch'))
            for i in range(4):
                out.append((ev['g1']['t0'] + 0.5 + i * 0.4, 'pop'))
            out.append((frac(ev['k5'], 0.45), 'whoosh'))
        if n == 'c07_lake' and f == 'n8':
            out.append((ev['round']['t0'], 'coin'))
            out.append((ev['home']['t0'], 'whoosh'))
        if n == 'shop2':
            out.append((ev['r1']['t0'] + 0.3, 'pop'))
            for i in range(3):
                out.append((ev['k6']['t0'] + 0.5 + i * 0.55, 'place'))
            out.append((ev['r2']['t0'], 'ding'))
            out.append((ev['m4']['t0'] + 0.2, 'pop'))
        if n == 'try':
            out.append((ev['k8']['t0'] + 0.6, 'pop'))
            out.append((ev['c7']['t0'] + 0.3, 'pop'))
            out.append((ev['m5']['t0'] + 0.4, 'pop'))
        if n == 'words':
            for lid in ('p4', 'p5', 'p6', 'p7'):
                out.append((ev[lid]['t0'], 'blip'))
            out.append((ev['source']['t0'] + 0.3, 'thunk'))
        if n == 'title':
            out.append((s['t0'] + 0.3, 'sparkle'))
        if n == 'end':
            # a ding, not the sparkle: in this episode the end card's last seconds hold nothing else, so a sparkle
            # alone puts most of that window's energy above 11 kHz and fails the audio check
            out.append((ev['end']['t0'], 'ding'))
    return out


def poster_t(ep):
    s = next(s for s in ep.shots if s['set'] == 'ghati' and first(s) == 'n7')
    return ep.ev(s, 'c5')['t0'] + 0.6
