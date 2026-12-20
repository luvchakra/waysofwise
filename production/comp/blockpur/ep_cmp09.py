"""Props, gags and sounds for The Ways of Computers S1 E9 "Hardware or Software?" (story_cmp09.py).

render.py loads this as ep.hook and sets X = the render module. Every shot is told apart by its first line id.
Adds one blocky set of its own, 'c09_room' (the first room inside the Processor Forge, where the Starting Scroll is
kept), through sets.EXTRA, so sets.py is untouched.
"""
import math, random, functools
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import voxel as v
import sets as S

X = None   # set by render.Ep
W, H = v.W, v.H
CARD_XY = (540, 690)       # big cards in Blockpur: under the top caption, above the heads
SHOP_L, SHOP_R = (190, 700), (740, 700)   # pop-in cards in the real shop, beside the PC screen (never over it)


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


INK = (40, 30, 60, 255)


# ---------------------------------------------------------------- the first room in the Forge (own blocky set)
def _fan(d, cx, cy, r, ang=0.0, col=(150, 160, 180)):
    d.ellipse([cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8], fill=(60, 62, 80, 255), outline=INK, width=4)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(34, 36, 50, 255))
    for k in range(4):
        a = ang + k * math.pi / 2
        p = [(cx, cy), (cx + r * 0.95 * math.cos(a - 0.35), cy + r * 0.95 * math.sin(a - 0.35)),
             (cx + r * 0.95 * math.cos(a + 0.25), cy + r * 0.95 * math.sin(a + 0.25))]
        d.polygon(p, fill=col + (255,), outline=INK)
    d.ellipse([cx - r * 0.2, cy - r * 0.2, cx + r * 0.2, cy + r * 0.2], fill=(90, 92, 110, 255), outline=INK, width=3)


def _board(d, x0, y0, w, h, seed=1):
    """A circuit board: a blue-green board with gold tracks, a row of small chips and round capacitors."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(30, 110, 120, 255), outline=(15, 55, 60, 255), width=5)
    rng = random.Random(seed)
    for k in range(5):                                    # gold tracks
        yy = y0 + 16 + k * (h - 32) / 4
        xa = x0 + 12 + rng.randint(0, 30)
        d.line([(xa, yy), (x0 + w * 0.6, yy), (x0 + w * 0.6 + 16, yy + 12), (x0 + w - 12, yy + 12)],
               fill=(225, 190, 90, 255), width=4)
    n = 4
    cw = (w - 40) / n
    for k in range(n):                                    # a row of small chips with legs
        cx = x0 + 20 + cw * (k + 0.5)
        cy = y0 + h * 0.42
        s = min(cw * 0.32, 22)
        for q in range(3):
            xx = cx - s + 6 + q * (2 * s - 12) / 2
            d.line([(xx, cy - s - 7), (xx, cy + s + 7)], fill=(230, 220, 170, 255), width=3)
        d.rectangle([cx - s, cy - s * 0.7, cx + s, cy + s * 0.7], fill=(30, 30, 36, 255), outline=(10, 10, 14, 255), width=2)
    for k in range(3):                                    # capacitors
        cx = x0 + w * (0.2 + 0.3 * k)
        cy = y0 + h * 0.8
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(90, 140, 220, 255), outline=(20, 30, 60, 255), width=3)


def make_room():
    img = v.sky((22, 20, 44), (60, 54, 92), sun=False, clouds=False)
    g = S.grid()
    for x in range(-8, 23):
        for z in range(0, 17):
            g.put(x, 0, z, 'tiles')
    g.box(-8, 22, 1, 24, 17, 17, 'stone')                  # the back wall
    g.box(-8, 22, 1, 1, 16, 16, 'dark')                    # skirting
    for x in range(-8, 23):
        g.put(x, 0, 11, 'wire')
    for z in range(11, 17):
        g.put(1, 0, z, 'wire'); g.put(12, 0, z, 'wire')
    g.render(img)
    d = ImageDraw.Draw(img)
    _board(d, 70, 1040, 270, 170, 3)                       # motherboards on the wall, behind the friends
    _board(d, 750, 1040, 270, 170, 5)
    _fan(d, 150, 640, 62)                                  # big wall fans, still
    _fan(d, 930, 640, 62, 0.4)
    return dict(bg=img, grid=g, fg=None, screen=None, slot='top', props={})


S.EXTRA['c09_room'] = make_room


# ---------------------------------------------------------------- cards and props
@functools.lru_cache(maxsize=None)
def tower(spin_q=0, size=220):
    """The open shop computer: a beige tower with a fan and green lights (spin_q = fan angle step)."""
    s = size
    im = Image.new('RGBA', (s, int(s * 1.1)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, s - 4, im.height - 4], radius=20, fill=(255, 250, 235, 245), outline=INK, width=4)
    d.rounded_rectangle([s * .24, s * .1, s * .76, s * 1.0], radius=10, fill=(232, 224, 200, 255), outline=INK, width=4)
    _fan(d, s * .5, s * .38, s * .16, spin_q * 0.45)
    for k in range(2):
        d.ellipse([s * .38 + k * s * .14, s * .74, s * .46 + k * s * .14, s * .82], fill=(90, 220, 110, 255),
                  outline=(30, 80, 40, 255))
    return im


@functools.lru_cache(maxsize=None)
def power_card(on, size=170):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = (90, 220, 110) if on else (200, 200, 210)
    d.ellipse([6, 6, size - 6, size - 6], fill=(40, 44, 64, 240), outline=c + (255,), width=8)
    r = size * 0.26
    cx = cy = size / 2
    d.arc([cx - r, cy - r, cx + r, cy + r], -60, 240, fill=c + (255,), width=12)
    d.line([(cx, cy - r - 10), (cx, cy - 4)], fill=c + (255,), width=12)
    return im


@functools.lru_cache(maxsize=None)
def case_card(checks=0):
    """Inside the case: a green board with chips, a fan and wires; a tick appears on each part as Mausa-ji checks."""
    w_, h_ = 300, 270
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=20, fill=(232, 224, 200, 248), outline=INK, width=5)
    _board(d, 22, 30, 190, 130, 2)
    _fan(d, 248, 70, 32)
    for k, col in enumerate([(230, 70, 70), (70, 130, 230), (250, 200, 60)]):
        d.line([(30, 200 + k * 16), (140, 196 + k * 16), (270, 214 + k * 12)], fill=col + (255,), width=7)
    ticks = [(110, 96), (248, 70), (210, 220)]
    for k in range(min(checks, 3)):
        x, y = ticks[k]
        d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=(255, 255, 255, 235), outline=(40, 150, 80, 255), width=4)
        d.line([(x - 11, y), (x - 3, y + 9), (x + 12, y - 9)], fill=(40, 150, 80, 255), width=6)
    return im


def chip(size=54):
    im = Image.new('RGBA', (size + 16, size + 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for q in range(4):
        x = 8 + 8 + q * (size - 16) / 3
        d.line([(x, 0), (x, size + 15)], fill=(220, 210, 160, 255), width=3)
    d.rectangle([8, 8, size + 8, size + 8], fill=(30, 30, 36, 255), outline=(140, 140, 150, 255), width=2)
    d.ellipse([14, 14, 22, 22], fill=(120, 120, 130, 255))
    return im


@functools.lru_cache(maxsize=None)
def hw_sw_card(right=True):
    w_, h_ = 780, 300
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    halves = [('HARDWARE', 'you can touch it', (255, 200, 90)), ('SOFTWARE', 'instructions', (140, 235, 255))]
    for i, (t1, t2, c) in enumerate(halves):
        if i == 1 and not right:
            continue
        x = i * 400
        d.rounded_rectangle([x, 0, x + 380, h_ - 1], radius=24, fill=(30, 34, 60, 240), outline=c + (255,), width=6)
        d.text((x + 190, 50), t1, font=S.pix(26), fill=c + (255,), anchor='mm')
        d.text((x + 190, 262), t2, font=S.fred(34, 'SemiBold'), fill=(255, 255, 255, 255), anchor='mm')
        if i == 0:   # chip, keyboard, screen
            im.alpha_composite(chip(60), (x + 26, 104))
            d.rounded_rectangle([x + 120, 150, x + 230, 196], radius=6, fill=(230, 230, 220, 255), outline=INK, width=3)
            for k in range(6):
                d.rectangle([x + 128 + k * 17, 160, x + 140 + k * 17, 168], fill=(150, 150, 160, 255))
                d.rectangle([x + 128 + k * 17, 176, x + 140 + k * 17, 184], fill=(150, 150, 160, 255))
            d.rectangle([x + 250, 104, x + 360, 180], fill=(28, 42, 92, 255), outline=(230, 224, 200, 255), width=6)
            d.rectangle([x + 290, 180, x + 320, 200], fill=(230, 224, 200, 255))
        else:        # a scroll of instructions
            d.rectangle([x + 110, 92, x + 270, 214], fill=(255, 240, 200, 255), outline=(150, 100, 50, 255), width=4)
            d.rectangle([x + 100, 86, x + 280, 100], fill=(190, 130, 70, 255))
            d.rectangle([x + 100, 206, x + 280, 220], fill=(190, 130, 70, 255))
            for k in range(4):
                d.line([(x + 126, 120 + k * 24), (x + 254 - (k % 2) * 30, 120 + k * 24)], fill=(110, 70, 30, 255), width=5)
    return im


@functools.lru_cache(maxsize=None)
def hands_card():
    """Chutki's idea: hands (hardware) and the harmonium song (software)."""
    w_, h_ = 780, 300
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, (t1, c) in enumerate([('hands = HARDWARE', (255, 200, 90)), ('song = SOFTWARE', (140, 235, 255))]):
        x = i * 400
        d.rounded_rectangle([x, 0, x + 380, h_ - 1], radius=24, fill=(255, 250, 235, 245), outline=c + (255,), width=6)
        d.text((x + 190, 258), t1, font=S.fred(34, 'Bold'), fill=(60, 45, 30, 255), anchor='mm')
    skin, dark = (197, 134, 96, 255), (120, 70, 40, 255)
    for cx in (120, 260):      # two open hands
        d.rounded_rectangle([cx - 46, 120, cx + 46, 210], radius=22, fill=skin, outline=dark, width=4)
        for k in range(4):
            d.rounded_rectangle([cx - 44 + k * 23, 56 + abs(k - 1.5) * 10, cx - 26 + k * 23, 140], radius=9, fill=skin,
                                outline=dark, width=3)
        side = -1 if cx < 190 else 1
        d.rounded_rectangle([cx + side * 40 - 12, 120, cx + side * 40 + 12, 176], radius=10, fill=skin, outline=dark, width=3)
    x = 400                    # the harmonium, with notes rising
    d.rectangle([x + 70, 120, x + 310, 210], fill=(150, 80, 50, 255), outline=INK, width=4)
    for k in range(5):
        d.rectangle([x + 76, 132 + k * 14, x + 304, 138 + k * 14], fill=(110, 55, 35, 255))
    d.rectangle([x + 70, 100, x + 310, 124], fill=(250, 250, 240, 255), outline=INK, width=3)
    for k in range(13):
        d.line([(x + 70 + k * 18.5, 100), (x + 70 + k * 18.5, 124)], fill=INK, width=2)
    for k, (nx, ny) in enumerate([(110, 70), (190, 46), (270, 66)]):
        d.ellipse([x + nx - 14, ny, x + nx + 6, ny + 16], fill=(120, 80, 200, 255))
        d.line([(x + nx + 5, ny + 8), (x + nx + 5, ny - 30)], fill=(120, 80, 200, 255), width=5)
    return im


JUMBLE = [['pu', 'ekaw', 'snaf'], ['eht', 'rcnees'], ['Pxl', 'ie', 'kwae'], ['vieg', 'boeej'], ['sntrucion', 'sit']]


@functools.lru_cache(maxsize=None)
def torn_half(side):
    """One half of the torn Starting Scroll, with jumbled words. side 0 = left, 1 = right."""
    w_, h_ = 270, 400
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rng = random.Random(11)
    edge = [(rng.randint(-18, 18), y) for y in range(0, h_ + 1, 26)]
    if side == 0:
        poly = [(0, 18), (0, h_ - 18)] + [(w_ - 30 + dx, y) for dx, y in reversed(edge)]
    else:
        poly = [(30 + dx, y) for dx, y in edge] + [(w_, h_ - 18), (w_, 18)]
    d.polygon(poly, fill=(250, 232, 190, 255), outline=(150, 100, 50, 255))
    if side == 0:
        d.rectangle([0, 0, w_ - 40, 20], fill=(190, 130, 70, 255)); d.rectangle([0, h_ - 20, w_ - 40, h_], fill=(190, 130, 70, 255))
        d.text((120, 52), 'STARTING', font=S.pix(16), fill=(120, 70, 30, 255), anchor='mm')
    else:
        d.rectangle([40, 0, w_, 20], fill=(190, 130, 70, 255)); d.rectangle([40, h_ - 20, w_, h_], fill=(190, 130, 70, 255))
        d.text((150, 52), 'SCROLL', font=S.pix(16), fill=(120, 70, 30, 255), anchor='mm')
    f = S.fred(26, 'SemiBold')
    for i, words in enumerate(JUMBLE):
        yy = 104 + i * 58
        ws = words[: (len(words) + 1) // 2] if side == 0 else words[(len(words) + 1) // 2:]
        x = 26 if side == 0 else 64
        d.text((x, yy), ' '.join(ws), font=f, fill=(110, 70, 40, 255), anchor='lm')
    return im.rotate(4 if side == 0 else -5, expand=True, resample=Image.BICUBIC)


NEW_STEPS = ['1. Wake up the fans', '2. Wake up the screen', '3. Wake up Pixel', '4. Give Jeebo instructions',
             '5. No tug of war!']


def new_scroll(n, part=1.0, hi=-1, glow=0.0):
    """The Starting Scroll, written again: n full lines, the next one part-written."""
    w_ = 560
    rh = 56
    h_ = 96 + rh * 5
    im = Image.new('RGBA', (w_ + 20, h_ + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([10, 14, w_ + 10, h_ + 6], fill=(255, 242, 205, 255),
                outline=(230, 180, 40, 255) if glow > 0 else (150, 100, 50, 255), width=4 + int(4 * glow))
    d.rectangle([0, 0, w_ + 20, 22], fill=(190, 130, 70, 255)); d.rectangle([0, h_, w_ + 20, h_ + 20], fill=(190, 130, 70, 255))
    d.text((w_ / 2 + 10, 52), 'STARTING SCROLL', font=S.pix(20), fill=(120, 70, 30, 255), anchor='mm')
    f = S.fred(32, 'SemiBold')
    for i, st in enumerate(NEW_STEPS):
        if i > n or (i == n and part <= 0):
            break
        yy = 106 + i * rh
        if i == hi:
            d.rectangle([18, yy - 25, w_ + 2, yy + 25], fill=(255, 220, 120, 255))
        txt = st if i < n else st[:max(1, int(len(st) * part))]
        d.text((30, yy), txt, font=f, fill=(70, 45, 20, 255), anchor='lm')
    if glow > 0:
        gl = Image.new('RGBA', im.size, (0, 0, 0, 0))
        ImageDraw.Draw(gl).rectangle([4, 8, w_ + 16, h_ + 12], outline=(255, 230, 120, int(220 * glow)), width=16)
        im = Image.alpha_composite(gl.filter(ImageFilter.GaussianBlur(9)), im)
    return im


# ---------------------------------------------------------------- darkness
def night(img, ep, s, t, k, pixel_r=150, extra=()):
    """Dark over the blocky world, with soft holes of light around Pixel (and anything in extra)."""
    if k <= 0:
        return
    ov = Image.new('RGBA', (W, H), (8, 10, 30, int(220 * k)))
    holes = Image.new('L', (W, H), 0)
    hd = ImageDraw.Draw(holes)
    if 'pixel' in s['cast'] and pixel_r > 0:
        x, y, kk, a = X.place(ep, s, 'pixel', t)
        hd.ellipse([x - pixel_r, y - 330, x + pixel_r, y + 30], fill=200)
    for (x, y, r, a) in extra:
        hd.ellipse([x - r, y - r, x + r, y + r], fill=a)
    holes = holes.filter(ImageFilter.GaussianBlur(40))
    ov.putalpha(ImageChops.subtract(ov.getchannel('A'), holes))
    img.alpha_composite(ov)


def lit_time(ep, s):
    """The moment the Forge lights up (in "And as the last word was written, the Forge lit up")."""
    return frac(E(ep, s, 'n6'), 0.42)


# ---------------------------------------------------------------- blocky shots
FORGE_FANS = [(5, 'fan', (850, 1080)), (6, 'fan', (975, 1080))]


def forge_parts(g):
    """Screen spots of the still parts on the ground in front of the Forge: chips by the wire."""
    return [g.at(-0.5, 12.0), g.at(3.0, 12.2), g.at(6.5, 12.0)]


def back_props(ep, s, t, img, g, info):
    name = s['set']
    f = first(s)
    if name == 'forge':
        spin = 0.0
        lit = f == 'n6' and t >= lit_time(ep, s)
        if lit:
            spin = (t - lit_time(ep, s)) * 9
        d = ImageDraw.Draw(img)
        for _, _, (cx, cy) in FORGE_FANS:
            _fan(d, cx, cy, 46, spin + cx * 0.01)
        X.rec('prop', 'fans', (790, 1020, 1035, 1140))
        for i, (cx, cy) in enumerate(forge_parts(g)):
            c = chip(48)
            img.alpha_composite(c, (int(cx - c.width / 2), int(cy - c.height + 10)))
            if lit and (t * 3 + i * 0.4) % 1 < 0.5:
                d.rectangle([cx + 10, cy - 70, cx + 22, cy - 58], fill=(255, 250, 200, 255))
        if not lit:      # the Forge fire is out: cover the warm door glow baked into the set
            x0, y0, x1, y1 = info['props']['forge']
            cold = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(cold).ellipse([x0 - 140, y0 - 100, x1 + 120, y1 + 120], fill=(30, 22, 34, 150))
            img.alpha_composite(cold.filter(ImageFilter.GaussianBlur(36)))
            ImageDraw.Draw(img).rectangle([x0, y0, x1, y1], fill=(96, 60, 40, 255))
        if lit:
            q = min(1.0, (t - lit_time(ep, s)) / 0.6)
            x0, y0, x1, y1 = info['props']['forge']
            gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(gl).ellipse([x0 - 160, y0 - 140, x1 + 100, y1 + 120],
                                       fill=(255, 190, 80, int(120 * q * (0.8 + 0.2 * math.sin(t * 6)))))
            img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(40)))
        return


def part_glow(img, x, y, r=90):
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse([x - r, y - r, x + r, y + r], outline=(255, 236, 140, 230), width=10)
    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(4)))


def gadbad_at(ep, s, img, t, x, y, seed, sad=False, tug=0.0):
    ev = ep.event_at(s, t)
    mouth = 0.0
    if ev and ev.get('who') == 'gadbad' and ev['kind'] == 'say' and ev['t0'] <= t < ev['t1'] and seed == 1:
        mouth = X.actor_state(ep, dict(s, cast={'gadbad': (0, 0)}), 'gadbad', t, ev)[0]
    hop = 0 if sad else abs(math.sin(t * 7 + seed)) * 10
    sp_, (ax, ay) = X.sprite('gadbad', round(mouth * 2) / 2, sad and int(t * 2) % 3 == 0, 0.0, 0.0, int(t * 8),
                             0.75 if sad else 0.88, seed)
    px, py = int(x - ax), int(y - ay - hop)
    img.alpha_composite(sp_, (px, py))
    X.rec('actor', 'gadbad', (px, py, px + sp_.width, py + sp_.height), sp_.getchannel('A'))


def front_props(ep, s, t, img, g, info):
    name = s['set']
    f = first(s)
    cx, cy = CARD_XY
    if name == 'forge' and f == 'n3':
        n3, j1 = E(ep, s, 'n3'), E(ep, s, 'j1')
        night(img, ep, s, t, 0.75, 120)
        # "The wires, the fans, the little chips": each still part gets a ring as it is named
        if frac(n3, 0.35) <= t < frac(n3, 0.5):
            p0 = forge_parts(g)[1]
            part_glow(img, p0[0], p0[1] - 40, 110)
        if frac(n3, 0.5) <= t < frac(n3, 0.64):
            part_glow(img, 912, 1080, 150)
        if frac(n3, 0.64) <= t < frac(n3, 0.78):
            for p0 in forge_parts(g):
                part_glow(img, p0[0], p0[1] - 30, 60)
        if t >= frac(n3, 0.8):
            X.pop_in(img, X.label('nothing moves', 44, (255, 255, 255), (60, 60, 100, 235), 'fred', (12, 24), 18),
                     cx, cy, t, frac(n3, 0.8))
        return
    if name == 'forge' and f == 'm2':
        m2, m3, c3, m4 = (E(ep, s, k) for k in ('m2', 'm3', 'c3', 'm4'))
        night(img, ep, s, t, 0.62, 130)
        if t < c3['t0']:
            X.pop_in(img, hw_sw_card(t >= m3['t0']), cx, cy, t, m2['t0'] + 0.3)
            X.rec('prop', 'hwsw', (cx - 390, cy - 150, cx + 390, cy + 150))
        else:
            X.pop_in(img, hands_card(), cx, cy, t, c3['t0'] + 0.3)
            X.rec('prop', 'hands', (cx - 390, cy - 150, cx + 390, cy + 150))
        if t >= m4['t0'] + 0.4:
            X.pop_in(img, X.label('hands + song = music', 40, (255, 255, 255), (230, 90, 120, 240), 'fred', (12, 24), 18),
                     cx, cy + 215, t, m4['t0'] + 0.4)
        return
    if name == 'c09_room' and f in ('n4', 'g1'):
        night(img, ep, s, t, 0.6, 140, [(cx, cy, 300, 120)])
        p2 = E(ep, s, 'p2')
        if p2 is not None and t < p2['t0'] + 0.3:
            return
        t0 = p2['t0'] + 0.3 if p2 is not None else s['t0']
        gap, dy = 30, 0
        if f == 'n4' and during(ep, s, 'k4', t):
            gap = 30 + 8 * math.sin(t * 20)
        sad = False
        if f == 'g1':
            g1, tug, c4, g2 = (E(ep, s, k) for k in ('g1', 'tug', 'c4', 'g2'))
            if t < c4['t0']:
                gap = 50 + 40 * abs(math.sin((t - g1['t0']) * 3.2))
            else:
                gap = 60
            sad = t >= c4['t0']
        L, R = torn_half(0), torn_half(1)
        k = min(1.0, max(0.0, (t - t0) / 0.25))
        if k < 1:
            L = L.resize((max(1, int(L.width * k)), max(1, int(L.height * k))))
            R = R.resize((max(1, int(R.width * k)), max(1, int(R.height * k))))
        X.paste_center(img, L, cx - L.width / 2 - gap / 2 + 14, cy + dy)
        X.paste_center(img, R, cx + R.width / 2 + gap / 2 - 14, cy + dy)
        X.rec('prop', 'scroll', (cx - 290 - gap / 2, cy - 210, cx + 290 + gap / 2, cy + 210))
        if f == 'g1':
            g1 = E(ep, s, 'g1')
            if t >= g1['t0']:
                gadbad_at(ep, s, img, t, cx - 250 - gap / 2, cy + 290, 1, sad)
                gadbad_at(ep, s, img, t, cx + 250 + gap / 2, cy + 290, 2, sad)
        return
    if name == 'c09_room' and f == 'n5':
        n5, k5, j2, c5 = (E(ep, s, k) for k in ('n5', 'k5', 'j2', 'c5'))
        # write times for the five lines: three in Kabir's line, then Jeebo's, then Chutki's
        wt = [frac(k5, 0.02), frac(k5, 0.36), frac(k5, 0.7), j2['t0'] + 0.1, frac(c5, 0.2)]
        n, part, hi = 0, 0.0, -1
        for i, w0 in enumerate(wt):
            if t >= w0:
                n, part, hi = i, min(1.0, (t - w0) / 0.9), i
        if t < wt[0]:
            n, part = 0, 0.0
        else:
            n = hi if part < 1 else hi + 1
            if part >= 1:
                part = 0.0
        light = 0.6 - 0.05 * (hi + 1)
        night(img, ep, s, t, light, 140 + 20 * (hi + 1), [(cx, cy, 340, 150)])
        tear_out = min(1.0, max(0.0, (t - n5['t0']) / 1.2))
        if tear_out < 1:
            a = 1 - tear_out
            X.paste_center(img, torn_half(0), cx - 150, cy, alpha=a)
            X.paste_center(img, torn_half(1), cx + 150, cy, alpha=a)
        if t >= frac(n5, 0.4):
            X.pop_in(img, new_scroll(n, part, hi), cx, cy + 20, t, frac(n5, 0.4))
            X.rec('prop', 'scroll', (cx - 290, cy - 200, cx + 290, cy + 240))
        return
    if name == 'forge' and f == 'n6':
        n6, p3, g3, hm = (E(ep, s, k) for k in ('n6', 'p3', 'g3', 'home'))
        lt = lit_time(ep, s)
        if t < lt:
            night(img, ep, s, t, 0.5, 150)
            X.paste_center(img, new_scroll(5, 0.0, -1, 0.6 + 0.4 * math.sin(t * 6)), cx, cy + 20)
        else:
            q = min(1.0, (t - lt) / 0.7)
            night(img, ep, s, t, 0.5 * (1 - q), 150)
            if t < lt + 0.6:
                X.paste_center(img, new_scroll(5, 0.0, -1, 1.0), cx, cy + 20, alpha=1 - (t - lt) / 0.6)
                img.alpha_composite(Image.new('RGBA', (W, H), (255, 250, 220, int(200 * (1 - (t - lt) / 0.6)))))
            # Pixel glows bright again
            x, y, kk, a = X.place(ep, s, 'pixel', t)
            gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            r = 150 + 12 * math.sin(t * 5)
            ImageDraw.Draw(gl).ellipse([x - r, y - 300 - r * 0.3, x + r, y - 40 + r * 0.3], fill=(150, 240, 255, int(90 * q)))
            img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(30)))
        if t >= p3['t0'] + 0.5 and t < hm['t0']:
            X.pop_in(img, X.label('HARDWARE: fine\nSOFTWARE: fixed!', 44, (255, 255, 255), (40, 150, 90, 240), 'fred',
                                  (14, 26), 18), cx, cy, t, p3['t0'] + 0.5)
            X.rec('prop', 'summary', (cx - 220, cy - 80, cx + 220, cy + 80))
        if t >= hm['t0']:
            img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * X.ease(X.prog(hm, t))))))
        return


DARK_SHOTS = ('n3', 'm2', 'n4', 'g1', 'n5')


def pose(ep, s, who, t, x, y, bl, arm):
    f = first(s)
    if s['set'] in ('forge', 'c09_room'):
        dark = f in DARK_SHOTS or (f == 'n6' and t < lit_time(ep, s))
        if who == 'jeebo' and dark:
            bl, arm = True, 0.0                          # no instructions: Jeebo just sits and waits
        if who == 'jeebo' and f == 'n5' and during(ep, s, 'j2', t):
            bl = False                                   # waking up a little as he hears his step
            y -= abs(math.sin(t * 9)) * 10
        if who == 'chutki' and (during(ep, s, 'c3', t) or during(ep, s, 'c5', t)):
            y -= abs(math.sin(t * 10)) * 14
        if f == 'n6' and t >= lit_time(ep, s) and t < E(ep, s, 'p3')['t1'] and who in ('kabir', 'chutki', 'jeebo'):
            y -= abs(math.sin(t * 9 + len(who))) * 16
    return x, y, bl, arm


# ---------------------------------------------------------------- the real shop
def note(lines, title):
    w_, h_ = 420, 390
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w_ - 1, h_ - 1], fill=(255, 245, 150, 255), outline=(200, 170, 60, 255), width=5)
    d.ellipse([w_ / 2 - 14, 8, w_ / 2 + 14, 36], fill=(220, 50, 50, 255))
    d.text((w_ / 2, 90), title, font=S.pix(34), fill=(200, 50, 50, 255), anchor='mm')
    for j, l in enumerate(lines):
        d.text((w_ / 2, 165 + j * 62), l, font=S.kalam(50), fill=(40, 40, 70, 255), anchor='mm')
    return im


@functools.lru_cache(maxsize=None)
def radio(crackle=0, notes=False):
    w_, h_ = 290, 240
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=20, fill=(255, 250, 235, 240), outline=INK, width=4)
    d.line([(190, 70), (240, 18)], fill=INK, width=5)                          # aerial
    d.rounded_rectangle([30, 70, 260, 210], radius=16, fill=(150, 90, 50, 255), outline=INK, width=4)
    d.ellipse([46, 92, 146, 192], fill=(60, 44, 34, 255), outline=(200, 170, 120, 255), width=4)
    for k in range(4):
        d.line([(60, 112 + k * 20), (132, 112 + k * 20)], fill=(110, 80, 60, 255), width=3)
    d.rectangle([160, 96, 244, 128], fill=(250, 230, 160, 255), outline=INK, width=3)
    d.ellipse([186, 146, 226, 186], fill=(230, 220, 200, 255), outline=INK, width=3)
    if crackle:
        rng = random.Random(crackle)
        for k in range(2):
            pts = [(30 + 18 * i, 40 - k * 18 + rng.randint(-10, 10)) for i in range(9)]
            d.line(pts, fill=(120, 120, 140, 255), width=4)
    if notes:
        for nx, ny in [(70, 24), (130, 14)]:
            d.ellipse([nx - 12, ny + 22, nx + 6, ny + 36], fill=(230, 90, 120, 255))
            d.line([(nx + 5, ny + 29), (nx + 5, ny)], fill=(230, 90, 120, 255), width=4)
    return im


@functools.lru_cache(maxsize=None)
def home_card(kind):
    w_, h_ = 300, 210
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=20, fill=(255, 255, 255, 240), outline=INK, width=4)
    if kind == 'tv':
        d.rectangle([30, 30, 190, 140], fill=(40, 44, 60, 255))
        d.rectangle([40, 40, 180, 130], fill=(120, 200, 255, 255))
        d.ellipse([90, 60, 130, 100], fill=(255, 210, 80, 255), outline=INK, width=3)     # a cartoon face
        d.ellipse([100, 72, 106, 78], fill=INK); d.ellipse([114, 72, 120, 78], fill=INK)
        d.arc([100, 76, 120, 94], 20, 160, fill=INK, width=3)
        d.line([(110, 140), (110, 158)], fill=(40, 44, 60, 255), width=6)
        d.rectangle([80, 156, 140, 164], fill=(40, 44, 60, 255))
    else:
        d.rounded_rectangle([80, 22, 150, 160], radius=10, fill=(40, 44, 60, 255))
        d.rectangle([88, 36, 142, 140], fill=(150, 240, 160, 255))
        for k in range(3):
            d.rectangle([96 + k * 15, 110 - k * 18, 108 + k * 15, 122 - k * 18], fill=(240, 120, 60, 255))
    d.text((240, 64), 'HARD', font=S.pix(18), fill=(200, 130, 30, 255), anchor='mm')
    d.text((240, 92), 'WARE', font=S.pix(18), fill=(200, 130, 30, 255), anchor='mm')
    d.text((150, 188), 'on it: SOFTWARE', font=S.fred(26, 'Bold'), fill=(40, 120, 170, 255), anchor='mm')
    return im


def real_back(ep, s, t, img, info):
    name = s['set']
    if name == 'board':
        e = E(ep, s, 'pin')
        k = X.ease(X.prog(e, t, 0.5))
        n_ = note(['What is broken', 'if nothing', 'is broken?'], 'BUG #9')
        x0, y0, x1, y1 = info['page']
        X.paste_center(img, n_.rotate(-3, expand=True, resample=Image.BICUBIC), (x0 + x1) / 2, (y0 + y1) / 2 - (1 - k) * 80,
                       alpha=k)
        return
    rect = info['screen']
    f = first(s)
    if name == 'pull':
        X.screen_draw(img, rect, t, 'glow', 1.0)
        return
    if name == 'shop' and f == 'n2':
        bl = E(ep, s, 'blip')
        if t < bl['t0']:
            X.screen_draw(img, rect, t, 'off', 0)
            return
        ev = ep.event_at(s, t)
        p = 0.0
        if ev and ev.get('who') == 'pixel' and ev['kind'] == 'say':
            p = X.actor_state(ep, dict(s, cast={'pixel': (0, 0)}), 'pixel', t, ev)[0]
        X.screen_draw(img, rect, t, 'pixel', p)
        # faint: Pixel only just shows through the black, and flickers
        a = 205 if (t < bl['t1'] and int(t * 8) % 2) else 150 + int(40 * (0.5 + 0.5 * math.sin(t * 7)))
        ov = Image.new('RGBA', (int(rect[2] - rect[0]), int(rect[3] - rect[1])), (10, 12, 22, a))
        img.alpha_composite(ov, (int(rect[0]), int(rect[1])))
        return
    if name == 'shop2':
        n7 = E(ep, s, 'n7')
        if t < frac(n7, 0.3):
            X.screen_draw(img, rect, t, 'off', 0)
        else:
            ev = ep.event_at(s, t)
            p = 0.0
            X.screen_draw(img, rect, t, 'pixel', p)
        return
    if name == 'try':
        X.screen_draw(img, rect, t, 'pixel', 0.0)
        return
    X.screen_draw(img, rect, t, 'off', 0)


def ring(img, rect, q):
    x0, y0, x1, y1 = rect
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).rectangle([x0 - 40 * q, y0 - 40 * q, x1 + 40 * q, y1 + 40 * q], outline=(150, 255, 200, 200), width=18)
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(10)))


def real_front(ep, s, t, img, info):
    name = s['set']
    f = first(s)
    if name == 'pull':
        return pull_frame(ep, s, t, img, None, info)
    if name == 'shop' and f == 'press':
        pr, k1, c1, pk = (E(ep, s, k) for k in ('press', 'k1', 'c1', 'poke'))
        on = (pr['t0'] + 0.3 <= t < pr['t0'] + 0.6) or (pk['t0'] + 0.1 <= t < pk['t0'] + 0.35) or \
             (pk['t0'] + 0.5 <= t < pk['t0'] + 0.75)
        X.pop_in(img, power_card(on), *SHOP_R, t, pr['t0'])
        if t >= k1['t0'] + 0.2:
            X.pop_in(img, tower(int(t * 10) % 8), *SHOP_L, t, k1['t0'] + 0.2)
        return img
    if name == 'shop' and f == 'n2':
        n2, m1, p1, c2 = (E(ep, s, k) for k in ('n2', 'm1', 'p1', 'c2'))
        if t >= frac(n2, 0.15) and t < p1['t0']:
            checks = 0
            for i in range(3):
                if t >= frac(m1, 0.1 + i * 0.25):
                    checks = i + 1
            X.pop_in(img, case_card(checks), *SHOP_R, t, frac(n2, 0.15))
        if t >= c2['t0']:
            ring(img, info['screen'], X.prog(c2, t))
        return img
    if name == 'shop2':
        r1, tune, r2, k7, c6 = (E(ep, s, k) for k in ('r1', 'tune', 'r2', 'k7', 'c6'))
        if t >= r1['t0'] + 0.3:
            crackle = (int(t * 12) % 5) + 1 if t < tune['t1'] else 0
            X.pop_in(img, radio(crackle, t >= tune['t1']), *SHOP_L, t, r1['t0'] + 0.3)
        if k7['t0'] + 0.5 <= t < c6['t0']:
            X.pop_in(img, X.label('station\n= software', 40, (255, 255, 255), (70, 110, 200, 235), 'fred', (12, 22), 18),
                     *SHOP_R, t, k7['t0'] + 0.5)
        if t >= c6['t0'] + 0.3:
            X.pop_in(img, X.label('fix the hands\nor the song', 40, (255, 255, 255), (230, 90, 120, 235), 'fred', (12, 22), 18),
                     *SHOP_R, t, c6['t0'] + 0.3)
        return img
    if name == 'try':
        k8, c7 = E(ep, s, 'k8'), E(ep, s, 'c7')
        if k8['t0'] + 0.8 <= t:
            X.pop_in(img, home_card('tv'), *SHOP_L, t, k8['t0'] + 0.8)
        if frac(k8, 0.5) <= t < c7['t0']:
            X.pop_in(img, home_card('phone'), *SHOP_R, t, frac(k8, 0.5))
        if t >= c7['t0'] + 0.4:
            X.pop_in(img, X.label('appetite\n= software!', 40, (255, 255, 255), (240, 150, 40, 240), 'fred', (12, 22), 18),
                     *SHOP_R, t, c7['t0'] + 0.4)
        return img
    return img


def pull_frame(ep, s, t, img, g, info):
    """They shrink and are sucked into the screen, then fall, tiny, into the dark (the cliffhanger)."""
    cz, dk = E(ep, s, 'cz'), E(ep, s, 'dark')
    rect = info['screen']
    cx, cy = (rect[0] + rect[2]) / 2, (rect[1] + rect[3]) / 2
    if t < dk['t0']:
        p = max(0.0, t - cz['t0']) * 2.2 / max(cz['t1'] - cz['t0'], 1.0)
        base = img.copy()
        out = Image.new('RGBA', (W, H), (8, 8, 20, 255))
        d = ImageDraw.Draw(out)
        rng = random.Random(1)
        for k in range(80):
            a = rng.uniform(0, math.tau)
            r = 1200 - ((t * 300 * rng.uniform(0.6, 1.4) + k * 37) % 1200)    # squares rush INTO the screen
            sz = 4 + r * 0.04
            c = rng.choice([(90, 230, 255), (150, 255, 150), (200, 160, 255), (80, 90, 140)])
            x, y = cx + r * math.cos(a), cy + r * math.sin(a) * 1.4
            d.rectangle([x - sz, y - sz, x + sz, y + sz], fill=c + (255,))
        T = 64
        rng = random.Random(7)
        for by in range(0, H, T):
            for bx in range(0, W, T):
                dist = math.hypot(bx + T / 2 - cx, by + T / 2 - cy)
                delay = 0.1 + (dist / 1400) * 0.5 + rng.uniform(0, 0.4)
                q = p - delay
                if q <= 0:
                    out.alpha_composite(base.crop((bx, by, bx + T, by + T)), (bx, by))
                    continue
                k_ = max(0.0, 1 - q)
                if k_ <= 0.05:
                    continue
                tx, ty = cx + (bx - cx) * k_, cy + (by - cy) * k_
                tile = base.crop((bx, by, bx + T, by + T)).rotate(rng.uniform(-180, 180) * min(q, 1), expand=False)
                tile = tile.resize((max(1, int(T * k_)), max(1, int(T * k_))))
                out.alpha_composite(tile, (int(tx), int(ty)))
        return out
    # the fall: three tiny friends tumbling down into the black, past a dark, silent Forge far below
    out = Image.new('RGBA', (W, H), (4, 4, 10, 255))
    q = X.prog(dk, t)
    d = ImageDraw.Draw(out)
    fx, fy = 540, 1500 - 260 * q
    sil = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sil)
    sd.rectangle([fx - 170, fy - 140, fx + 170, fy + 120], fill=(26, 22, 34, 255))
    sd.rectangle([fx + 70, fy - 260, fx + 130, fy - 140], fill=(26, 22, 34, 255))
    sd.rectangle([fx - 50, fy + 10, fx + 50, fy + 120], fill=(48, 30, 24, 255))      # the door, cold
    out.alpha_composite(sil)
    for i, (col, x0) in enumerate([((240, 150, 60), 440), ((240, 130, 180), 560), ((170, 170, 180), 660)]):
        y = 620 + q * (700 + i * 60) + 30 * math.sin(t * 5 + i)
        sz = 22 * (1 - 0.5 * q)
        ang = t * 4 + i
        pts = [(x0 + sz * math.cos(ang + k * math.pi / 2), y + sz * math.sin(ang + k * math.pi / 2)) for k in range(4)]
        d.polygon(pts, fill=col + (255,))
    if q > 0.75:
        out.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * min(1.0, (q - 0.75) / 0.25)))))
    return out


# ---------------------------------------------------------------- sounds
def cue_events(ep):
    out = []
    for s in ep.shots:
        ev = {e.get('lid') or e.get('name'): e for e in s['events']}
        n = s['set']
        f = first(s)
        if n == 'shop' and f == 'press':
            out.append((ev['press']['t0'] + 0.3, 'keys'))
            out.append((ev['press']['t0'] + 0.5, 'whirr'))
            out.append((ev['k1']['t0'] + 0.2, 'pop'))
            out.append((ev['poke']['t0'] + 0.1, 'thunk'))
            out.append((ev['poke']['t0'] + 0.5, 'thunk'))
        if 'pin' in ev:
            out.append((ev['pin']['t0'] + 0.4, 'thunk'))
        if n == 'shop' and f == 'n2':
            out.append((frac(ev['n2'], 0.15), 'pop'))
            for i in range(3):
                out.append((frac(ev['m1'], 0.1 + i * 0.25), 'place'))
            out.append((ev['blip']['t0'], 'glitch'))
            out.append((ev['c2']['t0'], 'whoosh'))
        if n == 'pull':
            out.append((ev['cz']['t0'], 'crumble'))
            out.append((ev['cz']['t0'] + 0.4, 'whoosh'))
            out.append((ev['dark']['t0'], 'whoosh'))
        if n == 'forge' and f == 'n3':
            for i in range(3):
                out.append((s['t0'] + 0.2 + 0.25 * i + 0.55, 'land'))
            for fr in (0.35, 0.5, 0.64):
                out.append((frac(ev['n3'], fr), 'blip'))
        if n == 'forge' and f == 'm2':
            out.append((ev['m2']['t0'] + 0.3, 'pop'))
            out.append((ev['m3']['t0'], 'pop'))
            out.append((ev['c3']['t0'] + 0.3, 'pop'))
            out.append((ev['m4']['t0'] + 0.4, 'ding'))
        if n == 'c09_room' and f == 'n4':
            out.append((ev['p2']['t0'] + 0.3, 'pop'))
            out.append((ev['k4']['t0'], 'glitch'))
        if n == 'c09_room' and f == 'g1':
            out.append((ev['g1']['t0'], 'glitch'))
            out.append((ev['tug']['t0'], 'whoosh'))
            out.append((ev['tug']['t0'] + 0.6, 'whoosh'))
            out.append((ev['c4']['t0'], 'thunk'))
        if n == 'c09_room' and f == 'n5':
            out.append((frac(ev['n5'], 0.4), 'pop'))
            for tt in (frac(ev['k5'], 0.02), frac(ev['k5'], 0.36), frac(ev['k5'], 0.7), ev['j2']['t0'] + 0.1,
                       frac(ev['c5'], 0.2)):
                out.append((tt, 'place'))
            out.append((ev['c5']['t1'], 'ding'))
        if n == 'forge' and f == 'n6':
            lt = frac(ev['n6'], 0.42)
            out.append((lt, 'whoosh'))
            out.append((lt + 0.1, 'sparkle'))
            out.append((lt + 0.4, 'whirr'))
            out.append((ev['p3']['t0'] + 0.5, 'coin'))
            out.append((ev['g3']['t0'], 'pop'))
            out.append((ev['home']['t0'], 'whoosh'))
        if n == 'shop2':
            out.append((frac(ev['n7'], 0.3), 'ding'))
            out.append((ev['r1']['t0'] + 0.3, 'pop'))
            out.append((ev['r1']['t0'] + 0.6, 'glitch'))
            out.append((ev['tune']['t0'], 'keys'))
            out.append((ev['tune']['t1'], 'sparkle'))
            out.append((ev['k7']['t0'] + 0.5, 'pop'))
            out.append((ev['c6']['t0'] + 0.3, 'ding'))
        if n == 'try':
            out.append((ev['k8']['t0'] + 0.8, 'pop'))
            out.append((frac(ev['k8'], 0.5), 'pop'))
            out.append((ev['c7']['t0'] + 0.4, 'pop'))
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
    """The Gadbads' tug of war over the torn Starting Scroll."""
    s = next(s for s in ep.shots if s['set'] == 'c09_room' and first(s) == 'g1')
    return ep.ev(s, 'tug')['t0'] + 0.5
