"""Blockpur art kit: original blocky (voxel) look for The Ways of Computers.

Everything here is drawn from code: procedural 8x8 pixel textures, an oblique "cabinet" projection
(front face, top face and right face of each block), and chunky box characters. No outside assets.

Projection: a block at grid (x, y, z) has its front face at screen (OX + x*S, OY - (y+1)*S) and its
back is shifted by (DX, -DY) per unit of depth z. So we see the front, the top and the right side.
"""
import math, functools, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1080, 1920


def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c[:3])


def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


# ---------------------------------------------------------------- textures (8x8, own designs)
def _tex(seed, base, spread, pattern=None):
    rng = random.Random(seed)
    im = Image.new('RGB', (8, 8))
    px = im.load()
    for y in range(8):
        for x in range(8):
            k = 1 + rng.uniform(-spread, spread)
            c = base
            if pattern:
                c = pattern(x, y, rng) or base
            px[x, y] = shade(c, k)
    return im


def _grass_side(x, y, rng):
    if y < 2 or (y == 2 and rng.random() < 0.5):
        return rgb('6cc24a')
    return rgb('9a6b43')


def _bricks(x, y, rng):
    if y % 4 == 3:
        return rgb('d9c9b0')
    off = 0 if (y // 4) % 2 == 0 else 2
    if (x + off) % 4 == 3:
        return rgb('d9c9b0')
    return rgb('c4573e')


def _planks(x, y, rng):
    if y % 4 == 3:
        return rgb('8a5a2f')
    if (y // 4 == 0 and x == 5) or (y // 4 == 1 and x == 1):
        return rgb('8a5a2f')
    return rgb('c98f52')


def _stone(x, y, rng):
    return rgb('9aa0a8') if rng.random() > 0.18 else rgb('7c828c')


def _sand(x, y, rng):
    return rgb('ecd59a') if rng.random() > 0.15 else rgb('d9bd7c')


def _leaves(x, y, rng):
    return rgb('3f9a3a') if rng.random() > 0.3 else rgb('2e7d32')


def _log(x, y, rng):
    return rgb('7a4e2a') if x % 3 else rgb('5e3a1e')


def _plaster(x, y, rng):
    return rgb('f2dfb8') if rng.random() > 0.1 else rgb('e6cf9f')


def _tiles(x, y, rng):
    return rgb('e9e2d0') if (x // 4 + y // 4) % 2 == 0 else rgb('c9b99a')


def _glass(x, y, rng):
    if x in (0, 7) or y in (0, 7):
        return rgb('dfe9f2')
    return rgb('9fd8f0') if (x + y) % 5 else rgb('e8f8ff')


def _wire(x, y, rng):
    return rgb('ffd34d') if (y in (3, 4)) else rgb('5b4b8a')


def _gold(x, y, rng):
    return rgb('e9b949') if rng.random() > 0.2 else rgb('c99a2e')


def _cloth(col):
    def f(x, y, rng):
        return col if (x + y) % 4 else shade(col, 0.88)
    return f


TEX = {}


def _build_textures():
    T = {
        'grass_top': _tex(1, rgb('6cc24a'), 0.08),
        'grass_side': _tex(2, rgb('9a6b43'), 0.06, _grass_side),
        'dirt': _tex(3, rgb('9a6b43'), 0.1),
        'stone': _tex(4, rgb('9aa0a8'), 0.05, _stone),
        'brick': _tex(5, rgb('c4573e'), 0.05, _bricks),
        'plank': _tex(6, rgb('c98f52'), 0.04, _planks),
        'sand': _tex(7, rgb('ecd59a'), 0.04, _sand),
        'leaves': _tex(8, rgb('3f9a3a'), 0.08, _leaves),
        'log': _tex(9, rgb('7a4e2a'), 0.04, _log),
        'log_top': _tex(10, rgb('b98552'), 0.05),
        'plaster': _tex(11, rgb('f2dfb8'), 0.03, _plaster),
        'tiles': _tex(12, rgb('e9e2d0'), 0.02, _tiles),
        'glass': _tex(13, rgb('9fd8f0'), 0.0, _glass),
        'wire': _tex(14, rgb('5b4b8a'), 0.05, _wire),
        'gold': _tex(15, rgb('e9b949'), 0.05, _gold),
        'teal': _tex(16, rgb('2bb3a3'), 0.05),
        'blue': _tex(17, rgb('3d6fd6'), 0.05),
        'pink': _tex(18, rgb('ef7fb0'), 0.05),
        'white': _tex(19, rgb('f4f1ea'), 0.03),
        'dark': _tex(20, rgb('2a2f45'), 0.05),
        'red': _tex(21, rgb('d9483b'), 0.05),
        'orange': _tex(22, rgb('f39a2e'), 0.05),
        'purple': _tex(23, rgb('8d5bd6'), 0.06),
        'cork': _tex(24, rgb('c9955c'), 0.12),
        'counter': _tex(25, rgb('3d6fd6'), 0.03, _cloth(rgb('3d6fd6'))),
        'yellow': _tex(26, rgb('f5cf3f'), 0.05),
        'mud': _tex(27, rgb('d99b5f'), 0.06),
        'black': _tex(28, rgb('1d2130'), 0.05),
        'cactus': _tex(29, rgb('4f9d4a'), 0.07, _cloth(rgb('4f9d4a'))),
        'lemon': _tex(30, rgb('f7e04b'), 0.06),
        'dune': _tex(31, rgb('e3b768'), 0.05, _sand),
    }
    TEX.update(T)


_build_textures()

# block type -> (front, top, right) texture names
BLOCKS = {
    'grass': ('grass_side', 'grass_top', 'grass_side'),
    'dirt': ('dirt', 'dirt', 'dirt'),
    'stone': ('stone', 'stone', 'stone'),
    'brick': ('brick', 'brick', 'brick'),
    'plank': ('plank', 'plank', 'plank'),
    'sand': ('sand', 'sand', 'sand'),
    'leaves': ('leaves', 'leaves', 'leaves'),
    'log': ('log', 'log_top', 'log'),
    'plaster': ('plaster', 'plaster', 'plaster'),
    'tiles': ('tiles', 'tiles', 'tiles'),
    'glass': ('glass', 'glass', 'glass'),
    'wire': ('wire', 'wire', 'wire'),
    'gold': ('gold', 'gold', 'gold'),
    'teal': ('teal', 'teal', 'teal'),
    'blue': ('blue', 'blue', 'blue'),
    'pink': ('pink', 'pink', 'pink'),
    'white': ('white', 'white', 'white'),
    'dark': ('dark', 'dark', 'dark'),
    'red': ('red', 'red', 'red'),
    'orange': ('orange', 'orange', 'orange'),
    'purple': ('purple', 'purple', 'purple'),
    'cork': ('cork', 'cork', 'cork'),
    'counter': ('counter', 'plank', 'counter'),
    'yellow': ('yellow', 'yellow', 'yellow'),
    'mud': ('mud', 'mud', 'mud'),
    'black': ('black', 'black', 'black'),
    'cactus': ('cactus', 'cactus', 'cactus'),
    'lemon': ('lemon', 'lemon', 'lemon'),
    'dune': ('dune', 'dune', 'dune'),
}


def _face(tex, w, h):
    return tex.resize((w, h), Image.NEAREST)


@functools.lru_cache(maxsize=None)
def block_sprite(kind, S, DX, DY):
    """RGBA sprite of one block: front SxS at (0, DY); the top and right faces recede by (DX, -DY)."""
    f, t, r = BLOCKS[kind]
    im = Image.new('RGBA', (S + DX + 1, S + DY + 1), (0, 0, 0, 0))
    im.paste(_face(TEX[f], S, S), (0, DY))
    top = Image.eval(_face(TEX[t], S, S), lambda v: min(255, int(v * 1.12))).convert('RGBA')
    # out(x, y) -> in(x - (DY - y) * DX / DY, y * S / DY): the top row is the far edge
    k = DX / max(DY, 1)
    topw = top.transform((S + DX, DY), Image.AFFINE, (1, k, -DX, 0, S / max(DY, 1), 0), Image.NEAREST)
    m = Image.new('L', (S + DX, DY), 0)
    ImageDraw.Draw(m).polygon([(0, DY), (S, DY), (S + DX, 0), (DX, 0)], fill=255)
    im.paste(topw, (0, 0), m)
    side = Image.eval(_face(TEX[r], S, S), lambda v: int(v * 0.72)).convert('RGBA')
    # out(x, y) -> in(x * S / DX, y - DY + x * DY / DX)
    sidew = side.transform((DX, S + DY), Image.AFFINE, (S / max(DX, 1), 0, 0, DY / max(DX, 1), 1, -DY), Image.NEAREST)
    m2 = Image.new('L', (DX, S + DY), 0)
    ImageDraw.Draw(m2).polygon([(0, DY), (DX, 0), (DX, S), (0, S + DY)], fill=255)
    im.paste(sidew, (S, 0), m2)
    ImageDraw.Draw(im).line([(0, DY), (S, DY), (S, S + DY)], fill=(30, 26, 34, 90), width=1)
    return im


class Grid:
    """A small voxel world. put(x, y, z, kind). render() paints it back-to-front (hidden faces are overdrawn)."""

    def __init__(self, S=60, ox=0, oy=1500, kx=0.28, ky=0.5):
        self.S, self.ox, self.oy = S, ox, oy
        self.DX, self.DY = int(round(kx * S)), int(round(ky * S))
        self.b = {}

    def put(self, x, y, z, kind):
        if kind is None:
            self.b.pop((x, y, z), None)
        else:
            self.b[(x, y, z)] = kind

    def box(self, x0, x1, y0, y1, z0, z1, kind):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    self.put(x, y, z, kind)

    def screen(self, x, y, z):
        """Screen position of the front-top-left corner of block (x, y, z)."""
        return self.ox + x * self.S + z * self.DX, self.oy - (y + 1) * self.S - z * self.DY

    def at(self, x, z, y=0):
        """Screen point on the top surface of the ground at block column x (centre), row z (middle), height y."""
        return self.ox + (x + 0.5) * self.S + (z + 0.5) * self.DX, self.oy - y * self.S - (z + 0.5) * self.DY

    def render(self, img, only=None):
        for k in sorted(self.b, key=lambda k: (-k[2], k[1], k[0])):
            if only and not only(k):
                continue
            x, y, z = k
            if (x, y, z - 1) in self.b and (x, y + 1, z) in self.b and (x + 1, y, z) in self.b:
                continue
            sp = block_sprite(self.b[k], self.S, self.DX, self.DY)
            sx, sy = self.screen(x, y, z)
            px, py = int(sx), int(sy - self.DY)
            if px > W + 10 or py > H + 10 or px + sp.width < -10 or py + sp.height < -10:
                continue
            if px >= 0 and py >= 0:
                img.alpha_composite(sp, (px, py))
            else:
                _paste_clip(img, sp, px, py)
        return img


def _paste_clip(img, sp, px, py):
    x0, y0 = max(0, -px), max(0, -py)
    if x0 >= sp.width or y0 >= sp.height:
        return
    img.alpha_composite(sp.crop((x0, y0, sp.width, sp.height)), (px + x0, py + y0))


# ---------------------------------------------------------------- skies
def sky(top, bottom, sun=True, clouds=True, seed=1, h=H):
    a = np.linspace(0, 1, h)[:, None, None]
    c = (np.array(top)[None, None, :] * (1 - a) + np.array(bottom)[None, None, :] * a)
    arr = np.repeat(c, W, axis=1).astype(np.uint8)
    im = Image.fromarray(arr, 'RGB').convert('RGBA')
    d = ImageDraw.Draw(im)
    if sun:
        d.rectangle([780, 230, 920, 370], fill=(255, 236, 140, 255))
        d.rectangle([800, 250, 900, 350], fill=(255, 250, 205, 255))
    if clouds:
        rng = random.Random(seed)
        for k in range(5):
            cx, cy = rng.randint(-80, 1000), rng.randint(180, 900)
            u = 36
            for i in range(rng.randint(4, 7)):
                for j in range(2):
                    if j == 1 and (i == 0 or rng.random() < 0.4):
                        continue
                    d.rectangle([cx + i * u, cy - j * u, cx + (i + 1) * u, cy - (j - 1) * u],
                                fill=(255, 255, 255, 235))
    return im


# ---------------------------------------------------------------- characters
# A character is a stack of boxes in its own little grid (units of P px), drawn in the same oblique projection.
SKIN = rgb('b97a52')
SKIN_D = rgb('a0663f')


def obox(d, x, y, w, h, dep, col, top=None, side=None, outline=(32, 28, 40)):
    """Oblique box: front rect (x, y)-(x+w, y+h) on screen, depth dep (px). Returns front rect."""
    top = top or shade(col, 1.15)
    side = side or shade(col, 0.72)
    d.polygon([(x, y), (x + w, y), (x + w + dep, y - dep), (x + dep, y - dep)], fill=top + (255,), outline=outline + (255,))
    d.polygon([(x + w, y), (x + w + dep, y - dep), (x + w + dep, y + h - dep), (x + w, y + h)], fill=side + (255,),
              outline=outline + (255,))
    d.rectangle([x, y, x + w, y + h], fill=col + (255,), outline=outline + (255,), width=2)
    return (x, y, x + w, y + h)


def px_rect(d, x0, y0, P, cells, col):
    for (cx, cy, cw, ch) in cells:
        xa, ya = x0 + cx * P, y0 + cy * P
        d.rectangle([xa, ya, max(xa, x0 + (cx + cw) * P - 1), max(ya, y0 + (cy + ch) * P - 1)], fill=col + (255,))


def face(d, x0, y0, P, mouth, blinkk, look, kind='kid', eye=(30, 30, 40)):
    """Pixel face on an 8x8 head front at (x0, y0), P px per cell."""
    lx = 1 if look > 0.3 else -1 if look < -0.3 else 0
    if blinkk:
        px_rect(d, x0, y0, P, [(1.5, 4, 2, 0.5), (4.5, 4, 2, 0.5)], eye)
    else:
        px_rect(d, x0, y0, P, [(1.5, 3, 2, 2), (4.5, 3, 2, 2)], (250, 250, 250))
        px_rect(d, x0, y0, P, [(2.25 + 0.5 * lx, 3.5, 1, 1.5), (5.25 + 0.5 * lx, 3.5, 1, 1.5)], eye)
    if mouth > 0.55:
        px_rect(d, x0, y0, P, [(2.75, 6, 2.5, 1.5)], (120, 40, 50))
        px_rect(d, x0, y0, P, [(3.25, 6.8, 1.5, 0.7)], (230, 110, 120))
    elif mouth > 0.2:
        px_rect(d, x0, y0, P, [(3, 6.2, 2, 0.9)], (120, 40, 50))
    else:
        px_rect(d, x0, y0, P, [(3, 6.3, 2, 0.5)], (110, 50, 50))


CAST = {
    'kabir': dict(P=13, skin=SKIN, hair=rgb('20181a'), shirt=rgb('f39a2e'), pants=rgb('2f4f9a'), shoe=rgb('2a2a2a'),
                  hstyle='spiky', h=1.0),
    'chutki': dict(P=11, skin=rgb('c58660'), hair=rgb('20181a'), shirt=rgb('ef7fb0'), pants=rgb('ef7fb0'),
                   shoe=rgb('d9483b'), hstyle='pigtails', h=0.9, frock=True),
    'rafiq': dict(P=15, skin=rgb('a46a45'), hair=rgb('2a2a2a'), shirt=rgb('6aa86a'), pants=rgb('e9e2d0'),
                  shoe=rgb('5e3a1e'), hstyle='cap', h=1.15, beard=True),
    # Intermediate and Advanced: Nani, Golu from the next town, and two customers
    'nani': dict(P=13, skin=rgb('b97a52'), hair=rgb('e8e6ea'), shirt=rgb('8d5bd6'), pants=rgb('8d5bd6'), shoe=rgb('5e3a1e'),
                 hstyle='bun', h=1.0, frock=True, specs=True),
    'golu': dict(P=12, skin=rgb('c58660'), hair=rgb('3a2418'), shirt=rgb('5fb8e8'), pants=rgb('6b5b4a'), shoe=rgb('2a2a2a'),
                 hstyle='flat', h=0.95),
    'lady': dict(P=14, skin=rgb('a46a45'), hair=rgb('20181a'), shirt=rgb('2bb3a3'), pants=rgb('2bb3a3'), shoe=rgb('d9483b'),
                 hstyle='bun', h=1.1, frock=True),
    'man': dict(P=15, skin=rgb('b97a52'), hair=rgb('20181a'), shirt=rgb('e9e2d0'), pants=rgb('4a4a62'), shoe=rgb('5e3a1e'),
                hstyle='flat', h=1.15, tash=True),
}


def draw_person(name, mouth=0.0, blinkk=False, look=0.0, arm=0.0, t=0.0, scale=1.0, sit=False):
    """Returns (RGBA sprite, (anchor x, anchor y)) where the anchor is the middle of the feet."""
    c = CAST[name]
    P = c['P'] * scale
    hw = 8 * P                  # head 8x8 cells
    bw, bh = 6 * P, 5 * P       # body
    lw, lh = 2.6 * P, (2.2 if sit else 3.6) * P
    aw, ah = 2 * P, 4.6 * P
    dep = int(2.6 * P)
    Wd, Hd = int(hw + 2 * aw + dep + 40), int(hw + bh + lh + dep + 50)
    im = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    cx = Wd / 2 - dep / 2
    feet = Hd - 6
    # legs
    ly = feet - lh
    if c.get('frock'):
        obox(d, cx - 2.2 * P, ly, 1.8 * P, lh, int(dep * 0.6), c['skin'])
        obox(d, cx + 0.4 * P, ly, 1.8 * P, lh, int(dep * 0.6), c['skin'])
        obox(d, cx - 2.2 * P, feet - 0.9 * P, 1.8 * P, 0.9 * P, int(dep * 0.6), c['shoe'])
        obox(d, cx + 0.4 * P, feet - 0.9 * P, 1.8 * P, 0.9 * P, int(dep * 0.6), c['shoe'])
    else:
        obox(d, cx - lw - 0.1 * P, ly, lw, lh, int(dep * 0.7), c['pants'])
        obox(d, cx + 0.1 * P, ly, lw, lh, int(dep * 0.7), c['pants'])
        obox(d, cx - lw - 0.1 * P, feet - 0.9 * P, lw, 0.9 * P, int(dep * 0.7), c['shoe'])
        obox(d, cx + 0.1 * P, feet - 0.9 * P, lw, 0.9 * P, int(dep * 0.7), c['shoe'])
    # body
    by = ly - bh
    if c.get('frock'):
        d.polygon([(cx - 4.2 * P, ly + 0.6 * P), (cx + 4.2 * P, ly + 0.6 * P), (cx + 4.2 * P + dep * 0.8, ly + 0.6 * P - dep * 0.8),
                   (cx + 3 * P + dep * 0.8, by - dep * 0.8), (cx - 3 * P, by)], fill=shade(c['shirt'], 0.75) + (255,))
        d.polygon([(cx - 4.2 * P, ly + 0.6 * P), (cx + 4.2 * P, ly + 0.6 * P), (cx + 3 * P, by), (cx - 3 * P, by)],
                  fill=c['shirt'] + (255,), outline=(32, 28, 40, 255))
        for k in range(4):
            d.rectangle([cx - 3.6 * P + k * 2 * P, ly - 0.2 * P, cx - 2.9 * P + k * 2 * P, ly + 0.4 * P], fill=(255, 255, 255, 255))
    else:
        obox(d, cx - bw / 2, by, bw, bh, dep, c['shirt'])
        if name == 'kabir':   # a pixel "K" badge
            px_rect(d, cx - bw / 2 + 0.8 * P, by + 1 * P, P * 0.5, [(0, 0, 1, 4), (1, 1.5, 1, 1), (2, 0, 1, 1.5), (2, 2.5, 1, 1.5)],
                    (255, 245, 220))
    # arms (swing up when talking)
    for side_ in (-1, 1):
        ax = cx - bw / 2 - aw if side_ < 0 else cx + bw / 2
        lift = arm * (1.0 if side_ > 0 else 0.35)
        if lift > 0.05:
            # raised arm: draw as a box going up-out
            ay = by - lift * 2.8 * P
            obox(d, ax + side_ * lift * 0.6 * P, ay, aw, ah, int(dep * 0.7), c['shirt'] if not c.get('frock') else c['skin'])
            obox(d, ax + side_ * lift * 0.6 * P, ay - 0.1 * P, aw, 1.4 * P, int(dep * 0.7), c['skin'])
        else:
            obox(d, ax, by + 0.2 * P, aw, ah, int(dep * 0.7), c['shirt'] if not c.get('frock') else shade(c['shirt'], 0.95))
            obox(d, ax, by + ah - 1.0 * P, aw, 1.2 * P, int(dep * 0.7), c['skin'])
    # head
    hy = by - hw + 0.3 * P
    hx = cx - hw / 2
    obox(d, hx, hy, hw, hw, dep, c['skin'])
    hair = c['hair']
    if c['hstyle'] == 'spiky':
        obox(d, hx - 0.2 * P, hy - 1.1 * P, hw + 0.4 * P, 1.8 * P, dep, hair)
        for k in range(4):
            d.polygon([(hx + k * 2 * P, hy - 1.1 * P), (hx + (k * 2 + 1) * P + dep * 0.5, hy - 2.4 * P - dep * 0.5),
                       (hx + (k * 2 + 2) * P, hy - 1.1 * P)], fill=hair + (255,))
        px_rect(d, hx, hy, P, [(0, 0, 8, 1.4), (0, 1.4, 1, 1.6), (7, 1.4, 1, 1.6)], hair)
    elif c['hstyle'] == 'pigtails':
        obox(d, hx - 0.1 * P, hy - 0.8 * P, hw + 0.2 * P, 1.6 * P, dep, hair)
        px_rect(d, hx, hy, P, [(0, 0, 8, 1.6), (0, 1.6, 1.2, 2.2), (6.8, 1.6, 1.2, 2.2), (2.5, 1.6, 2, 0.6)], hair)
        obox(d, hx - 2.2 * P, hy + 2.2 * P, 2 * P, 3 * P, int(dep * 0.6), hair)
        obox(d, hx + hw + 0.4 * P, hy + 2.2 * P, 2 * P, 3 * P, int(dep * 0.6), hair)
        obox(d, hx - 1.9 * P, hy + 1.6 * P, 1.4 * P, 0.8 * P, int(dep * 0.5), rgb('ffcf3a'))
        obox(d, hx + hw + 0.7 * P, hy + 1.6 * P, 1.4 * P, 0.8 * P, int(dep * 0.5), rgb('ffcf3a'))
    elif c['hstyle'] == 'cap':
        obox(d, hx - 0.1 * P, hy - 1.6 * P, hw + 0.2 * P, 2.0 * P, dep, rgb('f4f1ea'))
        px_rect(d, hx, hy, P, [(0, 0.4, 8, 0.6)], rgb('d9cfb8'))
    elif c['hstyle'] == 'bun':
        obox(d, hx + 2.4 * P, hy - 2.6 * P, 3.2 * P, 2.2 * P, int(dep * 0.6), hair)
        obox(d, hx - 0.1 * P, hy - 0.8 * P, hw + 0.2 * P, 1.6 * P, dep, hair)
        px_rect(d, hx, hy, P, [(0, 0, 8, 1.4), (0, 1.4, 1, 3), (7, 1.4, 1, 3)], hair)
    elif c['hstyle'] == 'flat':
        obox(d, hx - 0.1 * P, hy - 1.0 * P, hw + 0.2 * P, 1.7 * P, dep, hair)
        px_rect(d, hx, hy, P, [(0, 0, 8, 1.3), (0, 1.3, 1, 1.4), (7, 1.3, 1, 1.4), (4, 1.3, 3, 0.7)], hair)
    if c.get('beard'):
        px_rect(d, hx, hy, P, [(0.6, 5.6, 6.8, 2.4), (0.6, 4.6, 1, 1), (6.4, 4.6, 1, 1)], rgb('3a3030'))
        px_rect(d, hx, hy, P, [(2, 5.2, 4, 0.6)], rgb('3a3030'))
    face(d, hx, hy + (0.3 * P if c['hstyle'] == 'cap' else 0), P, mouth if not c.get('beard') else mouth, blinkk, look)
    if c.get('beard') and mouth > 0.2:
        px_rect(d, hx, hy, P, [(3, 6.4, 2, 0.8 if mouth > 0.55 else 0.5)], (110, 40, 50))
    if c.get('specs'):
        for ex in (1.2, 4.2):
            d.rectangle([hx + ex * P, hy + 2.7 * P, hx + (ex + 2.6) * P, hy + 5.3 * P], outline=rgb('5e3a1e') + (255,), width=int(max(2, 0.35 * P)))
    if c.get('tash'):
        px_rect(d, hx, hy, P, [(2.2, 5.5, 3.6, 0.6)], hair)
    # cheeks
    px_rect(d, hx, hy, P, [(0.8, 5.4, 1, 0.6), (6.2, 5.4, 1, 0.6)], shade(c['skin'], 1.15) if name != 'chutki' else (240, 140, 150))
    return im, (cx + dep * 0.35, feet)


def draw_mausa(mouth=0.0, blinkk=False, look=0.0, arm=0.0, t=0.0, scale=1.0):
    """Mausa-ji: a blocky grey mouse with square ears, square specs and a little blue waistcoat."""
    P = 12 * scale
    dep = int(2.6 * P)
    Wd, Hd = int(20 * P + dep), int(22 * P + dep)
    im = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    grey, pink = rgb('a7a9b4'), rgb('f2a2b8')
    cx, feet = Wd / 2 - dep / 2, Hd - 6
    # tail (blocks curling out to the right)
    tail = [(5, -1), (6, -1.6), (7, -2.6), (7.6, -3.8)]
    for (tx, ty) in tail:
        obox(d, cx + tx * P, feet + ty * P - 0.9 * P, 0.9 * P, 0.9 * P, int(dep * 0.4), pink)
    # feet
    obox(d, cx - 3.2 * P, feet - 1 * P, 2.4 * P, 1 * P, int(dep * 0.6), pink)
    obox(d, cx + 0.8 * P, feet - 1 * P, 2.4 * P, 1 * P, int(dep * 0.6), pink)
    # body + waistcoat
    by = feet - 7 * P
    obox(d, cx - 3.6 * P, by, 7.2 * P, 6.2 * P, dep, grey)
    d.polygon([(cx - 3.6 * P, by), (cx - 0.4 * P, by + 4 * P), (cx - 0.4 * P, by + 6.2 * P), (cx - 3.6 * P, by + 6.2 * P)],
              fill=rgb('3d6fd6') + (255,))
    d.polygon([(cx + 3.6 * P, by), (cx + 0.4 * P, by + 4 * P), (cx + 0.4 * P, by + 6.2 * P), (cx + 3.6 * P, by + 6.2 * P)],
              fill=rgb('3d6fd6') + (255,))
    for k in range(2):
        d.rectangle([cx - 1.2 * P, by + (4.4 + k * 0.9) * P, cx - 0.7 * P, by + (4.9 + k * 0.9) * P], fill=rgb('e9b949') + (255,))
    # arms
    for side_ in (-1, 1):
        ax = cx - 3.6 * P - 1.6 * P if side_ < 0 else cx + 3.6 * P
        lift = arm * (1.0 if side_ > 0 else 0.3)
        obox(d, ax + side_ * lift * 0.5 * P, by + 0.6 * P - lift * 2.5 * P, 1.6 * P, 3.6 * P, int(dep * 0.5), grey)
    # head
    hy = by - 8 * P + 0.4 * P
    hx = cx - 4 * P
    # ears behind
    for ex in (hx - 2.4 * P, hx + 8 * P - 0.6 * P):
        obox(d, ex, hy - 2.8 * P, 3.4 * P, 3.4 * P, int(dep * 0.4), grey)
        d.rectangle([ex + 0.7 * P, hy - 2.1 * P, ex + 2.7 * P, hy - 0.1 * P], fill=pink + (255,))
    obox(d, hx, hy, 8 * P, 8 * P, dep, grey)
    # snout block
    obox(d, hx + 2.5 * P, hy + 4.6 * P, 3 * P, 2.4 * P, int(dep * 0.5), rgb('c3c5ce'))
    px_rect(d, hx, hy, P, [(3.4, 4.5, 1.2, 0.9)], pink)
    # whiskers
    for k in (-1, 1):
        for j in range(2):
            x0 = hx + (2.4 if k < 0 else 5.6) * P
            d.line([(x0, hy + (5.4 + j * 0.8) * P), (x0 + k * 3.6 * P, hy + (5.0 + j * 1.4) * P)], fill=(60, 60, 70, 255), width=2)
    # eyes with square specs
    lx = 1 if look > 0.3 else -1 if look < -0.3 else 0
    for ex in (1.2, 4.8):
        d.rectangle([hx + ex * P - 0.3 * P, hy + 1.9 * P, hx + (ex + 2) * P + 0.3 * P, hy + 4.1 * P],
                    outline=rgb('5e3a1e') + (255,), width=int(max(2, 0.4 * P)))
        if blinkk:
            d.rectangle([hx + ex * P, hy + 3.0 * P, hx + (ex + 2) * P, hy + 3.4 * P], fill=(30, 30, 40, 255))
        else:
            d.rectangle([hx + ex * P, hy + 2.2 * P, hx + (ex + 2) * P, hy + 3.8 * P], fill=(250, 250, 250, 255))
            d.rectangle([hx + (ex + 0.6 + 0.4 * lx) * P, hy + 2.6 * P, hx + (ex + 1.4 + 0.4 * lx) * P, hy + 3.8 * P],
                        fill=(30, 30, 40, 255))
    d.line([(hx + 3.5 * P, hy + 3 * P), (hx + 4.5 * P, hy + 3 * P)], fill=rgb('5e3a1e') + (255,), width=int(max(2, 0.3 * P)))
    if mouth > 0.2:
        h_ = 1.2 if mouth > 0.55 else 0.6
        d.rectangle([hx + 3.3 * P, hy + 7.0 * P, hx + 4.7 * P, hy + (7.0 + h_) * P], fill=(110, 40, 50, 255))
    else:
        d.rectangle([hx + 3.3 * P, hy + 7.1 * P, hx + 4.7 * P, hy + 7.4 * P], fill=(90, 50, 60, 255))
    return im, (cx + dep * 0.35, feet)


def draw_pixel(mouth=0.0, blinkk=False, look=0.0, arm=0.0, t=0.0, scale=1.0):
    """Pixel: one glowing cube of light with a face. Floats."""
    S = int(130 * scale)
    dep = int(S * 0.42)
    pad = int(S * 0.6)
    Wd = S + dep + 2 * pad
    im = Image.new('RGBA', (Wd, Wd), (0, 0, 0, 0))
    g = Image.new('RGBA', (Wd, Wd), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    hue = (t * 0.25) % 1.0
    col = (90, 230, 255)
    gd.rectangle([pad - 10, pad - 10, pad + S + dep + 10, pad + S + dep + 10], fill=col + (150,))
    g = g.filter(ImageFilter.GaussianBlur(S * 0.22))
    im.alpha_composite(g)
    d = ImageDraw.Draw(im)
    x, y = pad, pad + dep
    obox(d, x, y, S, S, dep, (110, 225, 255), top=(200, 248, 255), side=(60, 170, 220), outline=(255, 255, 255))
    if S * 0.22 > 6:
        d.rectangle([x + 6, y + 6, x + S * 0.3, y + S * 0.22], fill=(225, 252, 255, 255))
    face(d, x + S * 0.1, y + S * 0.05, S * 0.1, mouth, blinkk, look, eye=(20, 40, 80))
    return im, (pad + S / 2 + dep * 0.35, pad + S + dep + 4)


def draw_jeebo(mouth=0.0, blinkk=False, look=0.0, arm=0.0, t=0.0, scale=1.0):
    """Jeebo: a wood-and-brass builder robot with lamp eyes and an antenna."""
    P = 14 * scale
    dep = int(2.6 * P)
    Wd, Hd = int(22 * P + dep), int(26 * P + dep)
    im = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    wood, brass, dark = rgb('c98f52'), rgb('e9b949'), rgb('5e3a1e')
    cx, feet = Wd / 2 - dep / 2, Hd - 6
    # tracks
    obox(d, cx - 5 * P, feet - 2 * P, 10 * P, 2 * P, dep, rgb('4a4a52'))
    for k in range(5):
        d.ellipse([cx - 4.6 * P + k * 2 * P, feet - 1.7 * P, cx - 3.2 * P + k * 2 * P, feet - 0.3 * P], fill=brass + (255,))
    # body (crate)
    by = feet - 2 * P - 8 * P
    obox(d, cx - 4.5 * P, by, 9 * P, 8 * P, dep, wood)
    for k in range(3):
        d.line([(cx - 4.5 * P, by + (k + 1) * 2 * P), (cx + 4.5 * P, by + (k + 1) * 2 * P)], fill=dark + (255,), width=2)
    obox(d, cx - 1.6 * P, by + 2.4 * P, 3.2 * P, 3.2 * P, int(dep * 0.3), brass)
    d.text((cx, by + 4 * P), 'J', fill=dark + (255,), anchor='mm')
    # arms with brass claws
    for side_ in (-1, 1):
        ax = cx - 4.5 * P - 2 * P if side_ < 0 else cx + 4.5 * P
        lift = arm * (1.0 if side_ > 0 else 0.5)
        ay = by + 0.8 * P - lift * 3 * P
        obox(d, ax, ay, 2 * P, 5 * P, int(dep * 0.6), brass)
        obox(d, ax - 0.3 * P, ay + 5 * P, 2.6 * P, 1.2 * P, int(dep * 0.6), rgb('9aa0a8'))
    # neck + head
    obox(d, cx - 1 * P, by - 1.2 * P, 2 * P, 1.2 * P, int(dep * 0.6), rgb('9aa0a8'))
    hy = by - 1.2 * P - 7 * P
    hx = cx - 4.5 * P
    obox(d, hx, hy, 9 * P, 7 * P, dep, brass)
    # antenna with a bobbing light
    d.line([(cx + dep * 0.5, hy - dep), (cx + dep * 0.5, hy - dep - 3 * P)], fill=dark + (255,), width=int(0.5 * P))
    on = 0.5 + 0.5 * math.sin(t * 6)
    d.rectangle([cx + dep * 0.5 - 0.8 * P, hy - dep - 4.4 * P, cx + dep * 0.5 + 0.8 * P, hy - dep - 2.8 * P],
                fill=(255, int(80 + 150 * on), 80, 255))
    # lamp eyes
    lx = 0.4 * (1 if look > 0.3 else -1 if look < -0.3 else 0)
    for ex in (1.2, 5.4):
        d.rectangle([hx + ex * P, hy + 1.2 * P, hx + (ex + 2.4) * P, hy + 3.6 * P], fill=rgb('2a2f45') + (255,))
        if blinkk:
            d.rectangle([hx + (ex + 0.2) * P, hy + 2.3 * P, hx + (ex + 2.2) * P, hy + 2.6 * P], fill=(120, 250, 255, 255))
        else:
            d.rectangle([hx + (ex + 0.5 + lx) * P, hy + 1.6 * P, hx + (ex + 1.9 + lx) * P, hy + 3.2 * P], fill=(120, 250, 255, 255))
    # speaker-grille mouth that lights up when talking
    for k in range(5):
        lit = mouth > (k / 5) * 0.8
        d.rectangle([hx + (2 + k * 1.1) * P, hy + 4.6 * P, hx + (2.7 + k * 1.1) * P, hy + 6 * P],
                    fill=((120, 250, 255) if lit else (70, 60, 50)) + (255,))
    return im, (cx + dep * 0.35, feet)


def draw_gadbad(mouth=0.0, blinkk=False, look=0.0, arm=0.0, t=0.0, scale=1.0, seed=0):
    """A Gadbad: a small fuzzy purple cube of static with big eyes."""
    S = int(90 * scale)
    dep = int(S * 0.42)
    pad = 16
    Wd = S + dep + 2 * pad
    im = Image.new('RGBA', (Wd, Wd + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x, y = pad, pad + dep
    jit = int(3 * math.sin(t * 40 + seed))
    obox(d, x + jit, y, S, S, dep, rgb('8d5bd6'), outline=(60, 30, 100))
    rng = random.Random(int(t * 12) + seed * 101)
    q = max(4, S // 10)
    for k in range(22):
        cx_, cy_ = rng.randrange(0, S - q), rng.randrange(0, S - q)
        c = rng.choice([(180, 140, 240), (110, 70, 190), (230, 210, 255), (70, 40, 140)])
        d.rectangle([x + jit + cx_, y + cy_, x + jit + cx_ + q, y + cy_ + q], fill=c + (255,))
    # fuzz on the top edge
    for k in range(6):
        fx = x + jit + k * S / 6 + rng.randint(-3, 3)
        d.rectangle([fx, y - 6 - rng.randint(0, 8), fx + q, y + 2], fill=(160, 110, 230, 255))
    ex = 0.18 * S
    for e in (0.15, 0.55):
        d.rectangle([x + jit + e * S, y + 0.22 * S, x + jit + e * S + 0.3 * S, y + 0.52 * S], fill=(255, 255, 255, 255))
        d.rectangle([x + jit + e * S + 0.1 * S, y + 0.3 * S, x + jit + e * S + 0.22 * S, y + 0.48 * S], fill=(20, 10, 40, 255))
    d.rectangle([x + jit + 0.35 * S, y + 0.66 * S, x + jit + 0.65 * S, y + (0.74 + 0.1 * mouth) * S], fill=(40, 10, 60, 255))
    return im, (pad + S / 2 + dep * 0.35, pad + S + dep + 4)


def draw_cat(t=0.0, scale=1.0, **k):
    """Billo, the shop cat: an orange blocky cat."""
    P = 10 * scale
    dep = int(2.4 * P)
    Wd, Hd = int(26 * P + dep), int(16 * P + dep)
    im = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    o, w_ = rgb('f39a2e'), rgb('fff1dc')
    feet = Hd - 4
    x0 = 3 * P
    step = math.sin(t * 10)
    for k_, lx in enumerate((1, 4, 11, 14)):
        obox(d, x0 + lx * P, feet - (4 + (0.6 * step if k_ % 2 else -0.6 * step)) * P, 1.8 * P, 4 * P, int(dep * 0.5), o)
    obox(d, x0, feet - 9 * P, 17 * P, 5.5 * P, dep, o)
    for k_ in range(4):
        d.rectangle([x0 + (3 + k_ * 3.5) * P, feet - 9 * P, x0 + (4.2 + k_ * 3.5) * P, feet - 4 * P], fill=shade(o, 0.82) + (255,))
    # tail up
    obox(d, x0 + 16 * P, feet - 14 * P, 1.6 * P, 6 * P, int(dep * 0.5), o)
    # head
    hx, hy = x0 - 4 * P, feet - 15 * P
    obox(d, hx, hy, 8 * P, 7 * P, dep, o)
    for ex in (0, 5.6):
        d.polygon([(hx + ex * P, hy), (hx + (ex + 1.2) * P, hy - 2.2 * P), (hx + (ex + 2.4) * P, hy)], fill=o + (255,),
                  outline=(32, 28, 40, 255))
    d.rectangle([hx + 2.2 * P, hy + 4.2 * P, hx + 5.8 * P, hy + 6.6 * P], fill=w_ + (255,))
    for ex in (1.4, 4.8):
        d.rectangle([hx + ex * P, hy + 2 * P, hx + (ex + 1.6) * P, hy + 3.6 * P], fill=(120, 200, 90, 255))
        d.rectangle([hx + (ex + 0.6) * P, hy + 2 * P, hx + (ex + 1.0) * P, hy + 3.6 * P], fill=(20, 20, 20, 255))
    d.rectangle([hx + 3.6 * P, hy + 4.2 * P, hx + 4.4 * P, hy + 4.8 * P], fill=rgb('f2a2b8') + (255,))
    return im, (x0 + 8 * P, feet)


def draw_oont(mouth=0.0, blinkk=False, look=0.0, arm=0.0, t=0.0, scale=1.0):
    """The Oont of Ret Ghati: a tall, sleepy, blocky camel with one hump and droopy eyelids. Faces left."""
    P = 11 * scale
    dep = int(2.4 * P)
    Wd, Hd = int(33 * P + dep), int(34 * P + dep)
    im = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    tan, dark = rgb('d6a35c'), rgb('a8773a')
    feet = Hd - 6
    x0 = 12 * P
    sway = math.sin(t * 2.0) * 0.4
    for k_, lx in enumerate((1, 4, 13, 16)):
        obox(d, x0 + lx * P, feet - 10 * P, 2 * P, 10 * P, int(dep * 0.5), tan if k_ % 2 else dark)
        d.rectangle([x0 + lx * P, feet - 1.2 * P, x0 + (lx + 2) * P, feet], fill=shade(dark, 0.8) + (255,))
    by = feet - 17 * P
    obox(d, x0, by, 19 * P, 7.5 * P, dep, tan)
    obox(d, x0 + 6 * P, by - 4.5 * P, 7 * P, 4.5 * P, dep, tan)       # the hump
    d.rectangle([x0 + 3 * P, by + 1.5 * P, x0 + 16 * P, by + 4 * P], fill=rgb('c0392b') + (255,))   # saddle cloth
    for k_ in range(6):
        d.rectangle([x0 + (3.5 + k_ * 2.2) * P, by + 3.4 * P, x0 + (4.5 + k_ * 2.2) * P, by + 4.6 * P], fill=rgb('f5cf3f') + (255,))
    obox(d, x0 + 18.4 * P, by + 0.5 * P, 1.2 * P, 5 * P, int(dep * 0.4), dark)  # tail
    # long neck up and forward, head on top facing left
    nx = x0 - 2.5 * P
    obox(d, nx, by - 9 * P + sway * P, 3.5 * P, 11 * P, int(dep * 0.6), tan)
    hx, hy = nx - 5.5 * P, by - 15 * P + sway * P
    obox(d, hx, hy, 9 * P, 6 * P, dep, tan)
    obox(d, hx - 2.5 * P, hy + 2.2 * P, 3 * P, 3.8 * P, int(dep * 0.5), rgb('e6bd80'))   # muzzle
    d.rectangle([hx - 2.0 * P, hy + 3.0 * P, hx - 1.2 * P, hy + 3.6 * P], fill=(60, 40, 30, 255))  # nostril
    obox(d, hx + 6.5 * P, hy - 1.8 * P, 1.4 * P, 1.8 * P, int(dep * 0.3), dark)  # ear
    lx = 0.4 if look > 0.3 else -0.4 if look < -0.3 else 0
    ex, ey = hx + 1.6 * P, hy + 1.2 * P
    d.rectangle([ex, ey, ex + 2.4 * P, ey + 2.2 * P], fill=(250, 250, 250, 255))
    if blinkk:
        d.rectangle([ex, ey, ex + 2.4 * P, ey + 2.2 * P], fill=dark + (255,))
    else:
        d.rectangle([ex + (0.8 + lx) * P, ey + 0.9 * P, ex + (1.6 + lx) * P, ey + 2.2 * P], fill=(30, 30, 40, 255))
        d.rectangle([ex - 0.2 * P, ey - 0.2 * P, ex + 2.6 * P, ey + 0.9 * P], fill=dark + (255,))   # sleepy lid
    if mouth > 0.2:
        h_ = 1.3 if mouth > 0.55 else 0.7
        d.rectangle([hx - 2.3 * P, hy + 5.0 * P, hx + 0.6 * P, hy + (5.0 + h_) * P], fill=(110, 40, 50, 255))
    else:
        d.rectangle([hx - 2.3 * P, hy + 5.2 * P, hx + 0.6 * P, hy + 5.6 * P], fill=(90, 50, 40, 255))
    return im, (x0 + 9.5 * P, feet)


def draw_seekho(mouth=0.0, blinkk=False, look=0.0, arm=0.0, t=0.0, scale=1.0):
    """Seekho: a small teal learning machine on wheels with one big curious eye."""
    P = 14 * scale
    dep = int(2.6 * P)
    Wd, Hd = int(20 * P + dep), int(21 * P + dep)
    im = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    teal, grey, dark = rgb('2bb3a3'), rgb('c3c5ce'), rgb('2a2f45')
    cx, feet = Wd / 2 - dep / 2, Hd - 6
    for k in (-3.6, 0, 3.6):                                   # wheels
        d.ellipse([cx + (k - 1.5) * P, feet - 3 * P, cx + (k + 1.5) * P, feet], fill=dark + (255,), outline=(20, 20, 30, 255), width=3)
        d.ellipse([cx + (k - 0.5) * P, feet - 2 * P, cx + (k + 0.5) * P, feet - 1 * P], fill=grey + (255,))
    by = feet - 2.4 * P - 11 * P
    for side_ in (-1, 1):                                      # arms
        ax = cx - 5 * P - 1.8 * P if side_ < 0 else cx + 5 * P
        ay = by + 5 * P - arm * (3 if side_ > 0 else 1.2) * P
        obox(d, ax, ay, 1.8 * P, 4 * P, int(dep * 0.5), grey)
    obox(d, cx - 5 * P, by, 10 * P, 11 * P, dep, teal)
    d.line([(cx + dep * 0.5, by - dep), (cx + dep * 0.5, by - dep - 2.4 * P)], fill=dark + (255,), width=int(max(2, 0.5 * P)))
    d.rectangle([cx + dep * 0.5 - 0.7 * P, by - dep - 3.6 * P, cx + dep * 0.5 + 0.7 * P, by - dep - 2.2 * P], fill=(255, 210, 70, 255))
    d.rectangle([cx - 3.9 * P, by + 1 * P, cx + 3.9 * P, by + 7 * P], fill=dark + (255,))
    if blinkk:
        d.rectangle([cx - 3.1 * P, by + 3.8 * P, cx + 3.1 * P, by + 4.4 * P], fill=(150, 235, 255, 255))
    else:
        d.rectangle([cx - 3.1 * P, by + 1.7 * P, cx + 3.1 * P, by + 6.3 * P], fill=(250, 250, 250, 255))
        lx = 1.0 * (1 if look > 0.3 else -1 if look < -0.3 else math.sin(t * 0.9) * 0.6)
        d.rectangle([cx + (lx - 1.4) * P, by + 2.5 * P, cx + (lx + 1.4) * P, by + 5.7 * P], fill=rgb('3d6fd6') + (255,))
        d.rectangle([cx + (lx - 0.7) * P, by + 3.2 * P, cx + (lx + 0.7) * P, by + 5.0 * P], fill=(20, 20, 40, 255))
        d.rectangle([cx + (lx - 1.1) * P, by + 2.8 * P, cx + (lx - 0.5) * P, by + 3.4 * P], fill=(255, 255, 255, 255))
    d.rectangle([cx - 1.6 * P, by + 8.4 * P, cx + 1.6 * P, by + (8.9 + mouth) * P], fill=dark + (255,))
    return im, (cx + dep * 0.35, feet)


def draw_coach(mouth=0.0, blinkk=False, look=0.0, arm=0.0, t=0.0, scale=1.0):
    """The cricket coach: a tall white robot with a blue cap, a red light face and a measuring tape down its side."""
    P = 12 * scale
    dep = int(2.4 * P)
    Wd, Hd = int(17 * P + dep), int(31 * P + dep)
    im = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    white, blue, dark, yel = rgb('eef0f4'), rgb('3d6fd6'), rgb('2a2f45'), rgb('f5cf3f')
    cx, feet = Wd / 2 - dep / 2, Hd - 6
    for k in (-3, 0.6):
        obox(d, cx + k * P, feet - 7 * P, 2.4 * P, 7 * P, int(dep * 0.6), white)
        d.rectangle([cx + k * P, feet - 1.2 * P, cx + (k + 2.4) * P, feet], fill=dark + (255,))
    by = feet - 17 * P
    for side_ in (-1, 1):
        ax = cx - 3.6 * P - 1.8 * P if side_ < 0 else cx + 3.6 * P
        obox(d, ax, by + 0.6 * P - arm * (3 if side_ > 0 else 0) * P, 1.8 * P, 7 * P, int(dep * 0.5), white)
    obox(d, cx - 3.6 * P, by, 7.2 * P, 10 * P, dep, blue)
    d.rectangle([cx - 3.0 * P, by + 0.5 * P, cx - 1.8 * P, by + 9.6 * P], fill=yel + (255,))
    for k in range(9):
        d.line([(cx - 3.0 * P, by + (1 + k) * P), (cx - (2.3 if k % 2 else 1.9) * P, by + (1 + k) * P)], fill=dark + (255,), width=2)
    hy, hx = by - 7.4 * P, cx - 3.6 * P
    obox(d, hx, hy, 7.2 * P, 6.6 * P, dep, white)
    obox(d, hx - 0.2 * P, hy - 1.6 * P, 7.6 * P, 1.8 * P, dep, blue)
    d.rectangle([hx - 2.0 * P, hy - 0.4 * P, hx + 3 * P, hy + 0.4 * P], fill=shade(blue, 0.8) + (255,))
    d.rectangle([hx + 0.8 * P, hy + 1.6 * P, hx + 6.4 * P, hy + 3.4 * P], fill=dark + (255,))
    if not blinkk:
        lx = 2.0 * math.sin(t * 2.2)
        d.rectangle([hx + (3.0 + lx) * P, hy + 1.9 * P, hx + (4.2 + lx) * P, hy + 3.1 * P], fill=(255, 90, 90, 255))
    d.rectangle([hx + 2 * P, hy + 4.8 * P, hx + 5.2 * P, hy + (5.2 + mouth) * P], fill=dark + (255,))
    return im, (cx + dep * 0.35, feet)


def draw_ai(mouth=0.0, blinkk=False, look=0.0, arm=0.0, t=0.0, scale=1.0):
    """Kabir's science-fair helper: a white box shopkeeper with a screen face and a red bow tie."""
    P = 14 * scale
    dep = int(2.6 * P)
    Wd, Hd = int(19 * P + dep), int(23 * P + dep)
    im = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    white, dark, red = rgb('eef0f4'), rgb('22304f'), rgb('d9483b')
    cx, feet = Wd / 2 - dep / 2, Hd - 6
    obox(d, cx - 4 * P, feet - 1.6 * P, 8 * P, 1.6 * P, dep, rgb('4a4a52'))
    by = feet - 9 * P
    for side_ in (-1, 1):
        ax = cx - 3.6 * P - 1.8 * P if side_ < 0 else cx + 3.6 * P
        obox(d, ax, by + 0.8 * P - arm * (3 if side_ > 0 else 1) * P, 1.8 * P, 4.6 * P, int(dep * 0.5), white)
    obox(d, cx - 3.6 * P, by, 7.2 * P, 7.4 * P, dep, white)
    for k in (-1, 1):
        d.polygon([(cx, by + 1.4 * P), (cx + k * 2.2 * P, by + 0.4 * P), (cx + k * 2.2 * P, by + 2.4 * P)], fill=red + (255,))
    d.ellipse([cx - 0.6 * P, by + 3.6 * P, cx + 0.6 * P, by + 4.8 * P], fill=red + (255,))
    hy, hx = by - 8.6 * P, cx - 5 * P
    obox(d, hx, hy, 10 * P, 8 * P, dep, white)
    d.rectangle([hx + 0.8 * P, hy + 0.8 * P, hx + 9.2 * P, hy + 7.2 * P], fill=dark + (255,))
    lx = 0.5 * (1 if look > 0.3 else -1 if look < -0.3 else 0)
    for ex in (2.2, 6.0):
        h_ = 0.4 if blinkk else 1.9
        d.rectangle([hx + (ex + lx) * P, hy + (3.2 - h_ / 2) * P, hx + (ex + 1.8 + lx) * P, hy + (3.2 + h_ / 2) * P], fill=(120, 240, 255, 255))
    d.rectangle([hx + 3.4 * P, hy + 5.2 * P, hx + 6.6 * P, hy + (5.7 + 0.9 * mouth) * P], fill=(120, 240, 255, 255))
    return im, (cx + dep * 0.35, feet)


def draw_pixel2(scale=1.0, **kw):
    """A fake Pixel (the virus copies): the same cube, purple and grumpy."""
    im, a = draw_pixel(scale=scale, **kw)
    r, g_, b, al = im.split()
    im = Image.merge('RGBA', (g_.point(lambda q: int(q * 0.72)), r.point(lambda q: int(q * 0.55)), b, al))
    return im, a


def draw(name, **kw):
    if name in CAST:
        return draw_person(name, **kw)
    return {'mausa': draw_mausa, 'pixel': draw_pixel, 'jeebo': draw_jeebo, 'gadbad': draw_gadbad,
            'cat': draw_cat, 'oont': draw_oont, 'seekho': draw_seekho, 'coach': draw_coach, 'ai': draw_ai,
            'pixel2': draw_pixel2}[name](**kw)
