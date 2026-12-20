"""Blockpur sets: each builds a block Grid and a backdrop, pre-rendered once per set.

build(name) -> dict(bg=RGBA backdrop with all blocks, grid=Grid, fg=optional RGBA drawn over the actors,
                    screen=(x0, y0, x1, y1) of the shop monitor if any, slot=caption slot)
"""
import functools, math, random, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import voxel as v
from voxel import W, H, rgb

FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'framework', 'fonts')


@functools.lru_cache(maxsize=None)
def font(name, size, var=None):
    f = ImageFont.truetype(os.path.join(FONTS, name), int(size))
    if var:
        f.set_variation_by_name(var)
    return f


def pix(size):
    return font('PressStart2P-Regular.ttf', size)


def baloo(size):
    return font('Baloo2[wght].ttf', size, 'ExtraBold')


def fred(size, var='Bold'):
    return font('Fredoka[wdth,wght].ttf', size, var)


def kalam(size):
    return font('Kalam-Bold.ttf', size)


SKY = ((96, 170, 255), (196, 232, 255))


def grid():
    return v.Grid(S=64, ox=-60, oy=1990)


def ground(g, kind='grass', x0=-8, x1=22, z0=0, z1=26):
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            g.put(x, 0, z, kind)


def tree(g, x, z, h=4):
    g.box(x, x, 1, h, z, z, 'log')
    g.box(x - 1, x + 1, h, h + 1, z - 1, z + 1, 'leaves')
    g.put(x, h + 2, z, 'leaves')


def hills(g, seed=3, z0=22, z1=26):
    rng = random.Random(seed)
    for x in range(-8, 24):
        hgt = 1 + int(2.5 + 2.5 * math.sin(x * 0.45 + seed) + rng.random())
        for z in range(z0, z1 + 1):
            for y in range(1, max(1, hgt - (z1 - z) // 2) + 1):
                g.put(x, y, z, 'grass' if y == max(1, hgt - (z1 - z) // 2) else 'dirt')


def flowers(img, g, seed=5, n=26):
    rng = random.Random(seed)
    d = ImageDraw.Draw(img)
    for k in range(n):
        x, z = rng.uniform(-2, 17), rng.uniform(1, 18)
        if 2 < x < 16 and 2 < z < 10:
            continue
        sx, sy = g.at(x, z)
        c = rng.choice([(255, 90, 90), (255, 220, 70), (250, 250, 250), (200, 120, 255)])
        d.rectangle([sx - 3, sy - 20, sx + 1, sy], fill=(40, 130, 40, 255))
        d.rectangle([sx - 7, sy - 30, sx + 5, sy - 18], fill=c + (255,))


def sign(img, g, x, y, z, w, text, size=30, fg=(60, 35, 15), boardh=1):
    """Text painted on the front face of a row of blocks starting at (x, y, z), w blocks wide."""
    d = ImageDraw.Draw(img)
    sx, sy = g.screen(x, y, z)
    cx = sx + w * g.S / 2
    cy = sy + boardh * g.S / 2
    d.text((cx, cy), text, font=pix(size), fill=fg + (255,), anchor='mm')


def field_base(seed=3, town=True):
    img = v.sky(*SKY, seed=seed)
    g = grid()
    ground(g)
    hills(g, seed)
    for (x, z, h) in [(-3, 17, 4), (17, 15, 5), (0, 21, 3), (13, 20, 4)]:
        tree(g, x, z, h)
    return img, g


def render_grid(img, g, only=None):
    g.render(img, only)
    return img


# Episode sets (Computers eps 6+): an ep_<id>.py hook may add its own blocky set without touching this file:
#   S.EXTRA['holes'] = make_holes   # make_holes() returns dict(bg=, grid=, fg=None, screen=None, slot=, props={})
# Then use set='holes' in story_<id>.py. Names must not clash with the sets below.
EXTRA = {}


@functools.lru_cache(maxsize=None)
def build(name):
    if name in EXTRA:
        return EXTRA[name]()
    fg = None
    screen = None
    slot = 'upper_mid'
    props = {}
    if name in ('shop', 'board', 'shop2', 'try', 'pull'):
        img = Image.new('RGBA', (W, H), rgb('f2dfb8') + (255,))
        g = grid()
        ground(g, 'plank', z1=13)
        g.box(-8, 22, 1, 20, 13, 13, 'plaster')
        g.box(-8, 22, 1, 1, 12, 12, 'brick')
        # corkboard, sign board, shelves, door
        g.box(0, 3, 5, 8, 12, 12, 'cork')
        g.box(4, 13, 13, 14, 12, 12, 'plank')
        for y in (7, 10):
            g.box(14, 19, y, y, 11, 11, 'plank')
        for x, y, k in [(14, 8, 'dark'), (15, 8, 'teal'), (17, 8, 'red'), (18, 8, 'yellow'), (15, 11, 'blue'),
                        (16, 11, 'white'), (18, 11, 'dark'), (19, 11, 'orange')]:
            g.put(x, y, 11, k)
        g.box(19, 21, 1, 6, 12, 12, 'plank')
        # counter with the old computer
        g.box(5, 14, 1, 2, 7, 8, 'counter')
        g.box(8, 12, 4, 7, 8, 8, 'dark')
        g.box(9, 11, 3, 3, 8, 8, 'dark')
        g.box(8, 11, 3, 3, 6, 6, 'white')      # keyboard
        g.box(13, 13, 3, 3, 7, 7, 'teal')      # chai cup-ish block
        g.render(img)
        sign(img, g, 4, 14, 12, 10, 'FIX-IT POINT', 34, (255, 244, 210))
        d = ImageDraw.Draw(img)
        # notes on the corkboard
        for (x, y, c) in [(0.2, 8.0, (255, 240, 120)), (1.6, 7.6, (160, 230, 255)), (0.6, 6.2, (255, 180, 200)),
                          (2.2, 6.0, (200, 255, 180))]:
            sx, sy = g.screen(x, y, 12)
            d.rectangle([sx, sy, sx + 70, sy + 60], fill=c + (255,))
            d.rectangle([sx + 30, sy + 4, sx + 40, sy + 14], fill=(220, 60, 60, 255))
        # window on the door with the bazaar outside
        sx, sy = g.screen(19.5, 5.4, 12)
        d.rectangle([sx, sy, sx + 110, sy + 110], fill=(255, 214, 150, 255), outline=(90, 60, 30, 255), width=6)
        d.line([(sx + 55, sy), (sx + 55, sy + 110)], fill=(90, 60, 30, 255), width=5)
        x0, y0 = g.screen(8, 7, 8)
        x1, y1 = g.screen(13, 3, 8)
        screen = (int(x0 + 12), int(y0 + 12), int(x1 - 12), int(y1 - 12))
        if name == 'try':
            pass
        slot = 'top' if name in ('board',) else 'upper_mid'
    elif name in ('field', 'walk', 'title', 'words', 'end'):
        img, g = field_base(3 if name != 'walk' else 7)
        g.box(-1, 1, 3, 3, 14, 14, 'plank'); g.put(0, 1, 14, 'log'); g.put(0, 2, 14, 'log')
        g.render(img)
        sign(img, g, -1, 3, 14, 3, 'BLOCKPUR', 15, (255, 250, 220))
        flowers(img, g)
    elif name == 'gate':
        img, g = field_base(4)
        g.box(3, 4, 1, 9, 15, 15, 'teal'); g.box(11, 12, 1, 9, 15, 15, 'teal')
        g.box(3, 12, 10, 11, 15, 15, 'teal')
        for k, x in enumerate(range(4, 12, 2)):
            g.box(x, x + 1, 12, 12, 15, 15, 'white')
        for x in range(-8, 23):
            g.put(x, 0, 11, 'sand')
        g.render(img)
        sign(img, g, 3, 11, 15, 10, 'INPUT GATE', 30, (255, 255, 255), 1)
        d = ImageDraw.Draw(img)
        for k, (x, ch) in enumerate(zip(range(4, 12, 2), 'ABCD')):
            sx, sy = g.screen(x, 12, 15)
            d.text((sx + 64, sy + 32), ch, font=pix(26), fill=(60, 60, 80, 255), anchor='mm')
        # the shimmering doorway
        x0, y0 = g.screen(5, 9, 15)
        x1, y1 = g.screen(11, 0, 15)
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        od.rectangle([x0, y0, x1, y1], fill=(150, 240, 255, 110))
        for k in range(8):
            yy = y0 + k * (y1 - y0) / 8
            od.rectangle([x0, yy, x1, yy + 6], fill=(255, 255, 255, 70))
        img.alpha_composite(ov)
        flowers(img, g, 6)
        slot = 'top'
        props['gate'] = (x0, y0, x1, y1)
    elif name in ('forge', 'road'):
        img, g = field_base(5)
        g.box(8, 15, 1, 7, 16, 19, 'brick')
        g.box(8, 15, 8, 8, 16, 19, 'stone')
        g.box(13, 14, 9, 13, 18, 18, 'brick')
        g.box(10, 12, 1, 3, 15, 15, 'orange')
        for x in range(-8, 10):
            g.put(x, 0, 12, 'wire')
        for z in range(12, 16):
            g.put(9, 0, z, 'wire')
        g.box(4, 4, 1, 1, 10, 10, 'plank')
        g.render(img)
        sign(img, g, 8, 7, 16, 8, 'PROCESSOR FORGE', 18, (255, 240, 200))
        flowers(img, g, 7)
        # warm glow from the forge door
        x0, y0 = g.screen(10, 3, 15)
        gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(gl).ellipse([x0 - 120, y0 - 80, x0 + 320, y0 + 300], fill=(255, 170, 60, 90))
        img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(40)))
        fx0, fy0 = g.screen(10, 3, 15)
        fx1, fy1 = g.screen(13, 0, 15)
        props['forge'] = (fx0, fy0, fx1, fy1)
    elif name == 'window':
        img, g = field_base(6)
        g.box(4, 12, 1, 2, 17, 17, 'stone')
        g.box(3, 13, 3, 12, 17, 17, 'dark')
        g.box(14, 15, 1, 3, 13, 13, 'black')      # speaker
        g.box(-1, 1, 1, 2, 13, 13, 'white')       # printer
        g.render(img)
        d = ImageDraw.Draw(img)
        x0, y0 = g.screen(4, 11, 17)
        x1, y1 = g.screen(13, 3, 17)
        screen = (int(x0 + 6), int(y0 + 6), int(x1 - 70), int(y1 - 6))
        sign(img, g, 3, 12, 17, 11, 'OUTPUT WINDOW', 24, (230, 240, 255))
        # speaker cone and printer slot
        sx, sy = g.screen(14, 3, 13)
        d.ellipse([sx + 14, sy + 30, sx + 114, sy + 130], fill=(70, 74, 90, 255), outline=(150, 150, 170, 255), width=5)
        d.ellipse([sx + 44, sy + 60, sx + 84, sy + 100], fill=(30, 30, 40, 255))
        sx, sy = g.screen(-1, 2, 13)
        d.rectangle([sx + 30, sy + 50, sx + 160, sy + 60], fill=(40, 40, 50, 255))
        flowers(img, g, 8)
        slot = 'top'
        props['window'] = screen
    elif name == 'table':
        # the Thinking Table (RAM): a long work table under a hanging lamp, on a stone floor
        img, g = field_base(11)
        for x in range(-6, 14):
            for z in range(11, 19):
                g.put(x, 0, z, 'stone')
        g.box(-3, -3, 1, 10, 18, 18, 'log'); g.box(10, 10, 1, 10, 18, 18, 'log'); g.box(-3, 10, 11, 11, 18, 18, 'log')
        g.box(3, 4, 9, 10, 18, 18, 'dark')                      # the lamp
        g.box(-2, 9, 3, 3, 15, 16, 'plank')                     # table top
        for (x, z) in [(-2, 15), (9, 15), (-2, 16), (9, 16)]:
            g.box(x, x, 1, 2, z, z, 'log')
        g.render(img)
        sx, sy = g.screen(-3, 11, 18)
        d = ImageDraw.Draw(img)
        d.text((sx + 7 * g.S, sy - 34), 'THINKING TABLE', font=pix(28), fill=(255, 255, 255, 255), anchor='mm',
               stroke_width=4, stroke_fill=(60, 40, 20, 255))
        tx0, ty0 = g.screen(-2, 3, 16)
        tx1, ty1 = g.screen(10, 3, 15)
        props['table'] = (tx0, ty0 - 150, tx1, ty1 + 10)
        lx, ly = g.screen(3, 9, 18)
        props['lamp'] = (lx, ly, lx + 2 * g.S, ly + 2 * g.S)
        slot = 'top'
    elif name == 'bazaar':
        # the Button Bazaar: a row of little doors, each with a picture sign above it (signs drawn by the episode hook)
        img, g = field_base(12)
        for x in range(-6, 16):
            for z in range(12, 18):
                g.put(x, 0, z, 'tiles')
        g.box(-3, 10, 1, 3, 17, 17, 'stone')                    # the platform the doors stand on
        for i, (x, col) in enumerate(zip((-2, 1, 4, 7), ('teal', 'blue', 'orange', 'red'))):
            g.box(x, x, 4, 7, 17, 17, col); g.box(x + 2, x + 2, 4, 7, 17, 17, col); g.box(x, x + 2, 8, 8, 17, 17, col)
            g.box(x + 1, x + 1, 4, 7, 17, 17, 'dark')
            dx0, dy0 = g.screen(x, 8, 17)
            dx1, dy1 = g.screen(x + 3, 3, 17)
            props[f'door{i}'] = (dx0, dy0, dx1, dy1)
        g.render(img)
        sx, sy = g.screen(-3, 2, 17)
        d = ImageDraw.Draw(img)
        d.text((sx + 4.5 * g.S, sy + 40), 'BUTTON BAZAAR', font=pix(30), fill=(255, 255, 255, 255), anchor='mm',
               stroke_width=4, stroke_fill=(60, 40, 20, 255))
        flowers(img, g, 12)
        slot = 'top'
    elif name == 'vault':
        img, g = field_base(7)
        for k, x in enumerate((0, 3, 6, 9, 12)):
            col = ['blue', 'red', 'teal', 'blue', 'orange'][k]
            g.box(x, x + 1, 1, 1, 19, 20, col)
            g.box(x, x + 1, 2, 2, 19, 20, col)
        g.render(img)
        d = ImageDraw.Draw(img)
        for k, x in enumerate((0, 3, 6, 9, 12)):
            sx, sy = g.screen(x, 2, 19)
            d.rectangle([sx, sy + 56, sx + 128, sy + 72], fill=rgb('e9b949') + (255,))
            d.rectangle([sx + 52, sy + 44, sx + 76, sy + 84], fill=rgb('c99a2e') + (255,), outline=(90, 60, 20, 255), width=3)
            for f in range(3):
                d.ellipse([sx + 14 + f * 40, sy + 90, sx + 30 + f * 40, sy + 106], fill=(255, 240, 200, 255))
        sign_g = g
        sx, sy = g.screen(0, 4, 20)
        d.text((sx + 520, sy - 10), 'SANDOOK VAULT', font=pix(28), fill=(255, 255, 255, 255), anchor='mm',
               stroke_width=4, stroke_fill=(60, 40, 20, 255))
        flowers(img, g, 9)
        vx0, vy0 = g.screen(0, 2, 20)
        vx1, vy1 = g.screen(14, 0, 19)
        props['vault'] = (vx0, vy0, vx1, vy1)
    elif name == 'game':
        img, g = field_base(8)
        g.box(-1, -1, 1, 4, 10, 10, 'teal'); g.box(2, 2, 1, 4, 10, 10, 'teal'); g.box(-1, 2, 5, 5, 10, 10, 'teal')
        g.box(10, 11, 1, 1, 13, 14, 'blue'); g.box(10, 11, 2, 2, 13, 14, 'blue')
        g.render(img)
        x0, y0 = g.screen(0, 4, 10)
        x1, y1 = g.screen(2, 0, 10)
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).rectangle([x0, y0, x1, y1], fill=(150, 240, 255, 110))
        img.alpha_composite(ov)
        gx0, gy0 = g.screen(-1, 5, 10)
        gx1, gy1 = g.screen(3, 0, 10)
        props['gate'] = (gx0, gy0, gx1, gy1)
        flowers(img, g, 10)
    elif name in ('ghati', 'ghati_night'):
        # Ret Ghati: a hot sand valley in Blockpur with cube cacti, a dry well and Jeebo's nimbu pani stall
        night = name == 'ghati_night'
        img = v.sky((255, 170, 70), (255, 228, 150), sun=False, clouds=False) if not night else \
            v.sky((18, 22, 60), (60, 60, 120), sun=False, clouds=False)
        d = ImageDraw.Draw(img)
        if night:
            rng = random.Random(4)
            for k in range(70):
                x, y = rng.randint(0, W), rng.randint(60, 1000)
                d.rectangle([x, y, x + 5, y + 5], fill=(255, 255, 230, 200))
            d.rectangle([760, 230, 900, 370], fill=(240, 240, 220, 255))
            d.rectangle([790, 250, 830, 290], fill=(210, 210, 195, 255))
        else:
            gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(gl).rectangle([700, 150, 980, 430], fill=(255, 250, 200, 150))
            img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(40)))
            d.rectangle([760, 210, 920, 370], fill=(255, 240, 150, 255))
            d.rectangle([782, 232, 898, 348], fill=(255, 253, 225, 255))
        g = grid()
        ground(g, 'sand')
        rng = random.Random(9)
        for x in range(-8, 24):   # dunes behind
            hgt = 1 + int(2 + 2 * math.sin(x * 0.35 + 1.3) + rng.random())
            for z in range(21, 27):
                for y in range(1, max(1, hgt - (26 - z) // 2) + 1):
                    g.put(x, y, z, 'dune')
        for (x, z, h) in [(-4, 21, 4), (17, 19, 5), (14, 23, 3), (7, 22, 3)]:
            g.box(x, x, 1, h, z, z, 'cactus')
            g.box(x - 1, x - 1, 2, 3, z, z, 'cactus'); g.put(x + 1, 3, z, 'cactus'); g.put(x + 1, 4, z, 'cactus')
        g.box(10, 12, 1, 2, 19, 21, 'stone'); g.box(11, 11, 1, 2, 20, 20, None)    # the dry well
        g.box(10, 10, 3, 5, 19, 19, 'log'); g.box(12, 12, 3, 5, 19, 19, 'log'); g.box(10, 12, 6, 6, 19, 19, 'plank')
        g.box(-1, 4, 1, 2, 18, 18, 'plank')                                         # Jeebo's stall
        g.box(-1, -1, 3, 5, 18, 18, 'log'); g.box(4, 4, 3, 5, 18, 18, 'log')
        g.box(-2, 5, 6, 6, 17, 19, 'red')
        g.render(img)
        sign(img, g, -1, 6, 17, 6, 'NIMBU PANI', 18, (255, 250, 220))
        sx, sy = g.screen(12, 2, 20)
        d = ImageDraw.Draw(img)
        d.text((sx + 260, sy - 40), 'RET GHATI', font=pix(30), fill=(255, 250, 230, 255), anchor='mm',
               stroke_width=4, stroke_fill=(120, 70, 20, 255))
        if night:
            img.alpha_composite(Image.new('RGBA', (W, H), (20, 30, 90, 90)))
        else:   # heat shimmer lines over the sand
            rng = random.Random(2)
            for k in range(14):
                x, y = rng.randint(0, W - 120), rng.randint(1250, 1700)
                d.line([(x, y), (x + 120, y)], fill=(255, 255, 255, 40), width=3)
        slot = 'upper_mid'
    else:
        raise KeyError(name)
    return dict(bg=img, grid=g, fg=fg, screen=screen, slot=slot, props=props)
