"""Props, gags and sounds for The Ways of Computers S1 E10 "The Stranger Who Said Hi" (story_cmp10.py).

render.py loads this as ep.hook and sets X = the render module. Every shot is told apart by its first line id.
Care (lines_cmp10.py): calm, never scary. The Stranger is a featureless soft shadow with a shiny smile and a bag of
glittering gifts; no face, no menace beyond questions.
This episode adds its own blocky set, 'c10_gate': the Input Gate stands far back with its doorway centred, so the
gang can stand in front of it without covering the Stranger, the questions or the closing gate.
"""
import math, random, functools
from PIL import Image, ImageDraw, ImageFilter
import voxel as v
import sets as S
import ep_cmp02 as E2

X = None   # set by render.Ep
W, H = v.W, v.H
GZ = 20                 # the gate's row (far back)
DOOR_X = (1, 6)         # doorway block columns
SHOP_SCREEN = (323, 858, 587, 1060)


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


def word_t(ep, s, lid, word, occ=0):
    """Rough time a word is said inside a line (by its place in the text)."""
    e = ep.ev(s, lid)
    txt = e['text'].lower()
    i = -1
    for _ in range(occ + 1):
        i = txt.find(word.lower(), i + 1)
    i = max(i, 0)
    return e['t0'] + (e['t1'] - e['t0']) * i / max(len(txt), 1)


# ---------------------------------------------------------------- the episode's Input Gate set
def make_gate():
    img = v.sky(*S.SKY, seed=4)
    g = S.grid()
    S.ground(g)
    S.hills(g, 4)
    for (x, z, h) in [(-5, 16, 4), (13, 17, 5), (-3, 23, 3), (11, 23, 4)]:
        S.tree(g, x, z, h)
    for x in range(2, 6):                    # a sandy path up to the gate
        for z in range(0, GZ):
            g.put(x, 0, z, 'sand')
    g.box(-1, 0, 1, 9, GZ, GZ, 'teal'); g.box(7, 8, 1, 9, GZ, GZ, 'teal')
    g.box(-1, 8, 10, 11, GZ, GZ, 'teal')
    for x in range(0, 8, 2):
        g.box(x, x + 1, 12, 12, GZ, GZ, 'white')
    g.render(img)
    S.sign(img, g, -1, 11, GZ, 10, 'INPUT GATE', 30, (255, 255, 255), 1)
    d = ImageDraw.Draw(img)
    for x, ch in zip(range(0, 8, 2), 'ABCD'):
        sx, sy = g.screen(x, 12, GZ)
        d.text((sx + 64, sy + 32), ch, font=S.pix(26), fill=(60, 60, 80, 255), anchor='mm')
    x0, y0 = g.screen(DOOR_X[0], 9, GZ)
    x1, y1 = g.screen(DOOR_X[1] + 1, 0, GZ)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.rectangle([x0, y0, x1, y1], fill=(150, 240, 255, 110))
    for k in range(8):
        yy = y0 + k * (y1 - y0) / 8
        od.rectangle([x0, yy, x1, yy + 6], fill=(255, 255, 255, 70))
    img.alpha_composite(ov)
    S.flowers(img, g, 14)
    return dict(bg=img, grid=g, fg=None, screen=None, slot='top', props={'gate': (x0, y0, x1, y1)})


S.EXTRA['c10_gate'] = make_gate


def door(g):
    x0, y0 = g.screen(DOOR_X[0], 9, GZ)
    x1, y1 = g.screen(DOOR_X[1] + 1, 0, GZ)
    return x0, y0, x1, y1


# ---------------------------------------------------------------- the Stranger (a soft shadow with a shiny smile)
@functools.lru_cache(maxsize=None)
def stranger_img():
    """The figure and its bag, drawn at 2x and scaled down: 380 x 440."""
    Wd, Hd = 760, 880
    sil = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(sil)
    col = (62, 60, 100, 238)
    d.ellipse([150, 20, 370, 240], fill=col)                                   # head
    d.rounded_rectangle([110, 230, 410, 880], radius=140, fill=col)             # body
    d.line([(380, 330), (470, 430), (540, 470)], fill=col, width=56, joint='curve')   # arm to the bag
    d.ellipse([515, 445, 570, 500], fill=col)
    sil = sil.filter(ImageFilter.GaussianBlur(3))
    im = sil.copy()
    d = ImageDraw.Draw(im)
    # the shiny smile: the only thing on its face
    d.arc([195, 90, 325, 190], 25, 155, fill=(255, 214, 110, 255), width=16)
    d.arc([205, 100, 315, 180], 40, 140, fill=(255, 246, 200, 255), width=5)
    # the bag of glittering gifts
    d.polygon([(470, 520), (700, 520), (740, 800), (700, 860), (470, 860), (430, 800)], fill=(150, 90, 190, 255),
              outline=(70, 40, 90, 255))
    d.rectangle([470, 500, 700, 540], fill=(120, 70, 160, 255), outline=(70, 40, 90, 255), width=4)
    for (bx, by, bw, bh, c) in [(480, 420, 90, 90, (255, 90, 110)), (570, 400, 100, 110, (80, 200, 255)),
                                (640, 450, 70, 70, (255, 210, 70))]:
        d.rectangle([bx, by, bx + bw, by + bh], fill=c + (255,), outline=(70, 40, 90, 255), width=4)
        d.rectangle([bx + bw / 2 - 7, by, bx + bw / 2 + 7, by + bh], fill=(255, 255, 255, 255))
        d.rectangle([bx, by + bh / 2 - 7, bx + bw, by + bh / 2 + 7], fill=(255, 255, 255, 255))
    for (sx, sy) in [(520, 620), (630, 700), (560, 780), (690, 600)]:
        d.ellipse([sx - 10, sy - 10, sx + 10, sy + 10], fill=(255, 240, 160, 255))
    return im.resize((380, 440), Image.LANCZOS)


def twinkle(d, x, y, r, a=255, col=(255, 250, 210)):
    d.polygon([(x, y - r), (x + r * 0.28, y - r * 0.28), (x + r, y), (x + r * 0.28, y + r * 0.28), (x, y + r),
               (x - r * 0.28, y + r * 0.28), (x - r, y), (x - r * 0.28, y - r * 0.28)], fill=col + (a,))


def draw_stranger(img, g, t, alpha=1.0, glint=0.0):
    """Stands in the gate's doorway; sways a little; the gifts twinkle."""
    if alpha <= 0:
        return None
    x0, y0, x1, y1 = door(g)
    im = stranger_img()
    cx = (x0 + x1) / 2 + 40 + 6 * math.sin(t * 1.3)
    by = y1 + 6
    X.paste_center(img, im, cx, by - im.height / 2, alpha)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    bx, byy = cx - 190 + 300, by - 440 + 320            # the bag's middle
    for k in range(6):
        ph = (t * 1.7 + k * 0.37) % 1
        a = int(255 * alpha * max(0.0, math.sin(ph * math.pi)))
        twinkle(d, bx + 70 * math.cos(k * 1.9), byy - 40 + 60 * math.sin(k * 2.3), 9 + 5 * (k % 2), a)
    if glint > 0:                                       # a sparkle runs along the smile
        hx, hy = cx - 190 + 128 + 30 * math.sin(glint * math.pi), by - 440 + 70
        twinkle(d, hx, hy, 18, int(255 * alpha * math.sin(glint * math.pi)))
    img.alpha_composite(lay)
    box = (cx - 190, by - 440, cx + 190, by)
    return box


@functools.lru_cache(maxsize=None)
def mini_stranger():
    return stranger_img().resize((95, 110), Image.LANCZOS)


# ---------------------------------------------------------------- small props
def bubble(text, col=(70, 60, 120), size=34):
    return X.label(text, size, col, (255, 255, 255, 240), 'fred', (12, 22), 20)


@functools.lru_cache(maxsize=None)
def block_button(pressed):
    w_, h_ = 300, 170
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 30, w_ - 1, h_ - 1], radius=26, fill=(90, 30, 40, 255))
    top = 30 if pressed else 0
    d.rounded_rectangle([0, top, w_ - 1, h_ - 31 + top], radius=26, fill=(235, 70, 80, 255), outline=(120, 30, 40, 255), width=5)
    d.text((w_ / 2, (h_ - 31) / 2 + top), 'BLOCK', font=S.pix(40), fill=(255, 255, 255, 255), anchor='mm')
    return im


@functools.lru_cache(maxsize=None)
def steps_board(n):
    rows = [("Don't answer", (240, 150, 40)), ('Block', (225, 70, 80)), ('Tell a grown-up', (60, 170, 100))]
    w_, h_ = 540, 290
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=22, fill=(255, 250, 230, 245), outline=(120, 90, 50, 255), width=6)
    for i, (txt, c) in enumerate(rows[:n]):
        y = 58 + i * 86
        d.ellipse([28, y - 30, 88, y + 30], fill=c + (255,))
        d.text((58, y), str(i + 1), font=S.fred(36, 'Bold'), fill=(255, 255, 255, 255), anchor='mm')
        d.text((112, y), txt, font=S.fred(44, 'SemiBold'), fill=(50, 40, 60, 255), anchor='lm')
    return im


@functools.lru_cache(maxsize=None)
def star_badge():
    s = 190
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pts = []
    for k in range(10):
        r = 88 if k % 2 == 0 else 40
        a = -math.pi / 2 + k * math.pi / 5
        pts.append((s / 2 + r * math.cos(a), s / 2 + r * math.sin(a)))
    d.polygon(pts, fill=(255, 210, 60, 255), outline=(170, 110, 20, 255))
    d.text((s / 2, s / 2 + 8), 'BRAVE', font=S.pix(16), fill=(120, 60, 10, 255), anchor='mm')
    return im


@functools.lru_cache(maxsize=None)
def treasure(kind, size=168):
    im = Image.new('RGBA', (size, size + 34), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = size
    ink = (60, 50, 70, 255)
    d.rounded_rectangle([4, 4, s - 4, s - 4], radius=24, fill=(255, 250, 230, 245), outline=(200, 150, 40, 255), width=6)
    if kind == 'name':
        d.rounded_rectangle([s * .16, s * .3, s * .84, s * .74], radius=12, fill=(255, 255, 255, 255), outline=ink, width=4)
        d.rectangle([s * .16, s * .3, s * .84, s * .44], fill=(80, 150, 230, 255))
        d.ellipse([s * .46, s * .17, s * .54, s * .25], outline=ink, width=3)
        for k in range(2):
            d.line([(s * .26, s * (.54 + k * .1)), (s * .74, s * (.54 + k * .1))], fill=(150, 150, 170, 255), width=4)
    elif kind == 'school':
        d.rectangle([s * .18, s * .42, s * .82, s * .82], fill=(250, 200, 120, 255), outline=ink, width=3)
        d.polygon([(s * .5, s * .2), (s * .86, s * .44), (s * .14, s * .44)], fill=(220, 90, 70, 255))
        d.line([(s * .5, s * .2), (s * .5, s * .08)], fill=ink, width=3)
        d.polygon([(s * .5, s * .08), (s * .64, s * .12), (s * .5, s * .16)], fill=(80, 170, 100, 255))
        d.rectangle([s * .44, s * .62, s * .56, s * .82], fill=(120, 80, 50, 255))
        for x in (.26, .64):
            d.rectangle([s * x, s * .52, s * (x + .1), s * .6], fill=(140, 210, 255, 255))
    elif kind == 'home':
        d.polygon([(s * .5, s * .14), (s * .86, s * .48), (s * .14, s * .48)], fill=(200, 90, 160, 255))
        d.rectangle([s * .24, s * .46, s * .76, s * .84], fill=(255, 220, 160, 255), outline=ink, width=3)
        d.rectangle([s * .44, s * .62, s * .56, s * .84], fill=(120, 80, 50, 255))
        d.rectangle([s * .3, s * .54, s * .4, s * .64], fill=(140, 210, 255, 255))
    elif kind == 'photos':
        d.rectangle([s * .2, s * .26, s * .8, s * .78], fill=(255, 255, 255, 255), outline=ink, width=4)
        d.rectangle([s * .26, s * .32, s * .74, s * .66], fill=(150, 210, 255, 255))
        d.polygon([(s * .26, s * .66), (s * .42, s * .46), (s * .56, s * .66)], fill=(90, 170, 90, 255))
        d.polygon([(s * .46, s * .66), (s * .6, s * .5), (s * .74, s * .66)], fill=(70, 150, 80, 255))
        d.ellipse([s * .58, s * .36, s * .68, s * .46], fill=(255, 220, 80, 255))
    lab = {'name': 'NAME', 'school': 'SCHOOL', 'home': 'HOME', 'photos': 'PHOTOS'}[kind]
    d.rounded_rectangle([s * .08, s - 6, s * .92, s + 30], radius=12, fill=(200, 150, 40, 255))
    d.text((s / 2, s + 12), lab, font=S.pix(15), fill=(255, 255, 255, 255), anchor='mm')
    return im


TREASURES = [('name', 'name'), ('school', 'school'), ('home', 'home'), ('photos', 'photos')]


@functools.lru_cache(maxsize=None)
def sandook(open_q, lock=False):
    """The small golden sandook; open_q 0 (shut) .. 1 (lid up)."""
    w_, h_ = 300, 260
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    ink = (100, 60, 15, 255)
    d.rectangle([20, 130, w_ - 20, h_ - 10], fill=(233, 185, 73, 255), outline=ink, width=6)
    for x in (70, w_ - 70):
        d.rectangle([x - 8, 130, x + 8, h_ - 10], fill=(201, 154, 46, 255))
    if open_q > 0:
        gl = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
        ImageDraw.Draw(gl).ellipse([40, 60, w_ - 40, 190], fill=(255, 245, 170, int(200 * open_q)))
        im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(14)))
    lid_h = 70
    top = 130 - lid_h - int(50 * open_q)
    lid_w = int((w_ - 40) * (1 - 0.15 * open_q))
    lx = (w_ - lid_w) / 2
    d.rounded_rectangle([lx, top, lx + lid_w, top + lid_h], radius=26, fill=(240, 196, 80, 255), outline=ink, width=6)
    if lock:
        d.rectangle([w_ / 2 - 24, 150, w_ / 2 + 24, 196], fill=(140, 140, 160, 255), outline=(50, 50, 70, 255), width=4)
        d.arc([w_ / 2 - 16, 126, w_ / 2 + 16, 162], 180, 360, fill=(50, 50, 70, 255), width=6)
    else:
        d.rectangle([w_ / 2 - 16, 140, w_ / 2 + 16, 176], fill=(201, 154, 46, 255), outline=ink, width=4)
    return im


# ---------------------------------------------------------------- the real shop: drawing game, chat, radio
def draw_game(img, rect, t, typed='', popup=0):
    x0, y0, x1, y1 = rect
    d = ImageDraw.Draw(img)
    d.rectangle(rect, fill=(250, 248, 238, 255))
    d.rectangle([x0, y0, x1, y0 + 18], fill=(120, 170, 240, 255))
    for i, c in enumerate([(230, 70, 80), (250, 200, 60), (80, 190, 110), (80, 140, 230), (180, 100, 220)]):
        d.rectangle([x0 + 6, y0 + 26 + i * 30, x0 + 30, y0 + 50 + i * 30], fill=c + (255,))
    d.ellipse([x0 + 190, y0 + 34, x0 + 236, y0 + 80], fill=(255, 210, 60, 255))              # sun
    d.polygon([(x0 + 60, y0 + 120), (x0 + 110, y0 + 76), (x0 + 160, y0 + 120)], fill=(220, 90, 70, 255))   # house
    d.rectangle([x0 + 70, y0 + 120, x0 + 150, y0 + 178], fill=(250, 210, 140, 255), outline=(90, 60, 40, 255), width=2)
    d.line([(x0 + 205, y0 + 190), (x0 + 205, y0 + 140)], fill=(60, 150, 70, 255), width=4)  # flower
    for k in range(5):
        a = k * math.tau / 5
        d.ellipse([x0 + 205 + 12 * math.cos(a) - 8, y0 + 132 + 12 * math.sin(a) - 8, x0 + 205 + 12 * math.cos(a) + 8,
                   y0 + 132 + 12 * math.sin(a) + 8], fill=(255, 130, 170, 255))
    if popup:
        d.rounded_rectangle([x0 + 120, y0 + 92, x1 - 8, y1 - 8], radius=8, fill=(255, 255, 255, 255), outline=(90, 90, 120, 255),
                            width=2)
        d.ellipse([x0 + 128, y0 + 100, x0 + 146, y0 + 118], fill=(150, 150, 165, 255))
        for k in range(min(popup, 2)):
            d.rounded_rectangle([x0 + 150, y0 + 104 + k * 22, x1 - 18, y0 + 118 + k * 22], radius=6, fill=(210, 225, 255, 255))
        d.rectangle([x0 + 128, y1 - 34, x1 - 16, y1 - 16], fill=(240, 240, 245, 255), outline=(150, 150, 170, 255))
        if typed:
            d.text((x0 + 134, y1 - 25), typed, font=S.pix(10), fill=(50, 50, 70, 255), anchor='lm')
    d.rectangle([x0, y0, x1, y0 + 4], fill=(255, 255, 255, 60))


def screen_gate(img, rect, t):
    """The game window shows the Input Gate, with someone standing in it."""
    x0, y0, x1, y1 = rect
    d = ImageDraw.Draw(img)
    d.rectangle(rect, fill=(120, 190, 255, 255))
    d.rectangle([x0, y1 - 36, x1, y1], fill=(80, 170, 70, 255))
    cx = (x0 + x1) / 2
    d.rectangle([cx - 90, y0 + 30, cx - 64, y1 - 36], fill=(43, 179, 163, 255))
    d.rectangle([cx + 64, y0 + 30, cx + 90, y1 - 36], fill=(43, 179, 163, 255))
    d.rectangle([cx - 90, y0 + 18, cx + 90, y0 + 40], fill=(43, 179, 163, 255))
    d.rectangle([cx - 64, y0 + 40, cx + 64, y1 - 36], fill=(180, 240, 255, 255))
    sp = mini_stranger()
    img.alpha_composite(sp, (int(cx - 40), int(y1 - 36 - sp.height + 4)))
    if (t * 1.5) % 1 < 0.5:
        twinkle(d, cx + 40, y1 - 80, 8)
    d.rectangle([x0, y0, x1, y0 + 4], fill=(255, 255, 255, 60))


def chat_card(n, typed='', cursor=False):
    w_, h_ = 470, 330
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=22, fill=(250, 251, 255, 248), outline=(80, 90, 140, 255), width=5)
    d.rounded_rectangle([0, 0, w_ - 1, 58], radius=22, fill=(90, 120, 210, 255))
    d.rectangle([0, 36, w_ - 1, 58], fill=(90, 120, 210, 255))
    d.ellipse([16, 9, 56, 49], fill=(170, 170, 185, 255))
    d.text((70, 30), 'New message', font=S.fred(30, 'SemiBold'), fill=(255, 255, 255, 255), anchor='lm')
    msgs = ['Hi! I love your drawings!', "What's your school's name?"]
    for i, m in enumerate(msgs[:n]):
        y = 78 + i * 74
        tw = d.textlength(m, font=S.fred(30, 'Medium'))
        d.rounded_rectangle([16, y, 16 + tw + 30, y + 56], radius=18, fill=(225, 233, 255, 255))
        d.text((31, y + 28), m, font=S.fred(30, 'Medium'), fill=(40, 40, 70, 255), anchor='lm')
    d.rounded_rectangle([16, h_ - 74, w_ - 16, h_ - 18], radius=14, fill=(255, 255, 255, 255), outline=(160, 165, 190, 255),
                        width=3)
    d.text((32, h_ - 46), typed + ('|' if cursor else ''), font=S.fred(32, 'SemiBold'), fill=(50, 50, 80, 255), anchor='lm')
    return im


@functools.lru_cache(maxsize=None)
def radio():
    w_, h_ = 160, 100
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    ink = (40, 34, 44, 255)
    d.line([(30, 30), (10, 0)], fill=ink, width=4)
    d.rounded_rectangle([4, 26, w_ - 4, h_ - 4], radius=12, fill=(150, 90, 60, 255), outline=ink, width=4)
    d.ellipse([16, 38, 68, 90], fill=(70, 60, 60, 255), outline=ink, width=3)
    d.rectangle([84, 42, w_ - 18, 62], fill=(250, 230, 160, 255), outline=ink, width=3)
    d.ellipse([100, 70, 116, 86], fill=(230, 200, 120, 255), outline=ink, width=2)
    d.ellipse([124, 70, 140, 86], fill=(230, 200, 120, 255), outline=ink, width=2)
    return im


def draw_radio(img, t, playing=False):
    X.paste_center(img, radio(), 905, 1050)
    if playing:
        d = ImageDraw.Draw(img)
        for k in range(3):
            q = (t * 0.7 + k / 3) % 1
            x, y = 905 + 40 * math.sin(q * 6 + k), 990 - q * 140
            a = int(255 * math.sin(q * math.pi))
            d.ellipse([x - 9, y - 7, x + 9, y + 7], fill=(60, 50, 90, a))
            d.line([(x + 8, y), (x + 8, y - 28)], fill=(60, 50, 90, a), width=4)


@functools.lru_cache(maxsize=None)
def lottery_phone(blocked):
    w_, h_ = 240, 330
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=30, fill=(40, 44, 60, 255))
    d.rounded_rectangle([14, 30, w_ - 14, h_ - 30], radius=12, fill=(245, 248, 255, 255))
    d.rounded_rectangle([26, 48, w_ - 26, 190], radius=14, fill=(255, 230, 120, 255))
    d.text((w_ / 2, 84), 'YOU WON!', font=S.fred(36, 'Bold'), fill=(150, 60, 20, 255), anchor='mm')
    d.text((w_ / 2, 128), 'send your', font=S.fred(28, 'Medium'), fill=(80, 50, 30, 255), anchor='mm')
    d.text((w_ / 2, 160), 'bank number', font=S.fred(28, 'Medium'), fill=(80, 50, 30, 255), anchor='mm')
    if blocked:
        st = Image.new('RGBA', (220, 80), (0, 0, 0, 0))
        sd = ImageDraw.Draw(st)
        sd.rounded_rectangle([0, 0, 219, 79], radius=12, outline=(220, 50, 60, 255), width=7)
        sd.text((110, 40), 'BLOCKED', font=S.pix(24), fill=(220, 50, 60, 255), anchor='mm')
        st = st.rotate(12, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(st, (int(w_ / 2 - st.width / 2), 190))
    return im


@functools.lru_cache(maxsize=None)
def heart(size=70):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = size
    d.ellipse([s * .06, s * .12, s * .52, s * .58], fill=(240, 80, 110, 255))
    d.ellipse([s * .48, s * .12, s * .94, s * .58], fill=(240, 80, 110, 255))
    d.polygon([(s * .1, s * .44), (s * .9, s * .44), (s * .5, s * .92)], fill=(240, 80, 110, 255))
    d.ellipse([s * .2, s * .22, s * .34, s * .34], fill=(255, 200, 210, 255))
    return im


@functools.lru_cache(maxsize=None)
def trusted_list(n):
    w_, h_ = 380, 330
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w_ - 1, h_ - 1], fill=(255, 252, 236, 250), outline=(120, 90, 50, 255), width=5)
    d.text((w_ / 2, 40), 'My trusted', font=S.fred(34, 'Bold'), fill=(60, 110, 200, 255), anchor='mm')
    d.text((w_ / 2, 80), 'grown-ups', font=S.fred(34, 'Bold'), fill=(60, 110, 200, 255), anchor='mm')
    names = ['Mummy', 'Papa', 'Mausa-ji']
    for i in range(3):
        y = 140 + i * 62
        d.text((30, y + 14), f'{i + 1}.', font=S.fred(34, 'SemiBold'), fill=(60, 50, 40, 255), anchor='lm')
        d.line([(76, y + 34), (w_ - 30, y + 34)], fill=(170, 160, 140, 255), width=3)
        if i < n:
            d.text((86, y + 12), names[i], font=S.kalam(40), fill=(200, 70, 100, 255), anchor='lm')
    return im


def screen_bezel(img, t, k=1.0):
    """Looking through Chutki's monitor: a dark rounded frame, faint scanlines."""
    ov = Image.new('RGBA', (W, H), (24, 26, 38, int(255 * k)))
    hole = Image.new('L', (W, H), 0)
    ImageDraw.Draw(hole).rounded_rectangle([60, 250, W - 60, 1690], radius=90, fill=255)
    hole = hole.filter(ImageFilter.GaussianBlur(10))
    a = ov.getchannel('A')
    from PIL import ImageChops
    ov.putalpha(ImageChops.subtract(a, hole))
    d = ImageDraw.Draw(ov)
    for y in range(250, 1690, 8):
        d.line([(60, y), (W - 60, y)], fill=(255, 255, 255, 10))
    img.alpha_composite(ov)


# ---------------------------------------------------------------- blocky shots
def back_props(ep, s, t, img, g, info):
    name = s['set']
    f = first(s)
    if name == 'c10_gate':
        dr = door(g)
        if f == 'cz':
            cz = E(ep, s, 'cz')
            sm = E(ep, s, 'smile')
            a = X.ease((t - cz['t0'] + 0.2) / 1.2)
            glint = X.prog(sm, t, 1.4) if t >= sm['t0'] else 0.0
            box = draw_stranger(img, g, t, a, glint)
            if box:
                X.rec('prop', 'stranger', box)
            return
        if f == 'n3':
            box = draw_stranger(img, g, t, 1.0, 0.0)
            X.rec('prop', 'stranger', box)
            return
        if f == 'n7':
            pr = E(ep, s, 'press')
            close0 = pr['t0'] + 0.15
            q = min(1.0, max(0.0, (t - close0) / 1.4))
            if q < 1:
                box = draw_stranger(img, g, t, 1.0 - q, 0.0)
                if box and q == 0:
                    X.rec('prop', 'stranger', box)
            shutter(img, g, q)
            g1 = E(ep, s, 'g1')
            if t >= g1['t0'] - 0.4:
                spots = [(dr[0] + 80, dr[3] + 60), (dr[2] - 60, dr[3] + 70)]
                for i, (gx, gy) in enumerate(spots):
                    hop = abs(math.sin(t * 6 + i)) * 26
                    talk = during(ep, s, 'g1', t) and int(t * 7 + i) % 2
                    sp_, (ax, ay) = X.sprite('gadbad', 0.5 if talk else 0, False, 0.0, 0.0, int(t * 8), 0.8, i + 3)
                    img.alpha_composite(sp_, (int(gx - ax), int(gy - ay - hop)))
                if during(ep, s, 'g1', t, 0.3, 0.6):
                    for i, (gx, gy) in enumerate(spots):
                        X.pop_in(img, bubble('my name!' if i == 0 else 'my name too!', (120, 70, 170), 28), gx + (-30 if i == 0 else 40),
                                 gy - 170, t, E(ep, s, 'g1')['t0'] + 0.3 + i * 0.4)
            return
    if name == 'vault' and f == 'n8':
        g2, hm = E(ep, s, 'g2'), E(ep, s, 'home')
        n8 = E(ep, s, 'n8')
        if t >= n8['t0'] + 0.6:
            for i, (gx, gy) in enumerate([(820, 1430), (930, 1400)]):
                hop = abs(math.sin(t * 4 + i)) * (16 if during(ep, s, 'g2', t) else 6)
                talk = during(ep, s, 'g2', t) and int(t * 6 + i) % 2
                sp_, (ax, ay) = X.sprite('gadbad', 0.5 if talk else 0, False, 0.0, 0.0, int(t * 8), 0.8, i + 5)
                img.alpha_composite(sp_, (int(gx - ax), int(gy - ay - hop)))
        return


def shutter(img, g, q):
    """The gate closes: rows of blocks slide down and fill the doorway (q 0..1)."""
    if q <= 0:
        return
    x0, y0, x1, y1 = door(g)
    rows = 9
    rh = (y1 - y0) / rows
    d = ImageDraw.Draw(img)
    shown = q * rows
    for r in range(rows):
        k = min(1.0, max(0.0, shown - r))                 # the top row drops in first
        if k <= 0:
            continue
        yy = y0 + r * rh - (1 - k) * rh * 0.8
        cols = DOOR_X[1] - DOOR_X[0] + 1
        cw = (x1 - x0) / cols
        for c in range(cols):
            fill = (43, 179, 163, 255) if (r + c) % 2 == 0 else (235, 240, 240, 255)
            d.rectangle([x0 + c * cw, yy, x0 + (c + 1) * cw - 1, yy + rh - 1], fill=fill, outline=(30, 110, 100, 255), width=3)
    if q >= 1:
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        d.rounded_rectangle([cx - 46, cy - 20, cx + 46, cy + 56], radius=10, fill=(250, 210, 70, 255), outline=(120, 80, 20, 255),
                            width=5)
        d.arc([cx - 30, cy - 50, cx + 30, cy + 10], 180, 360, fill=(120, 80, 20, 255), width=10)
        d.ellipse([cx - 9, cy + 6, cx + 9, cy + 24], fill=(120, 80, 20, 255))


def pixel_center(ep, s, t):
    x, y, k, a = X.place(ep, s, 'pixel', t)
    return x, y - 97


def flicker(img, ep, s, t, strength=1.0):
    """Pixel's light flickers: something isn't right."""
    if 'pixel' not in s['cast']:
        return
    x, y = pixel_center(ep, s, t)
    rr = random.Random(int(t * 9))
    on = rr.random() < 0.45 * strength
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    if on:
        d.ellipse([x - 120, y - 120, x + 120, y + 120], fill=(20, 24, 50, 150))
    else:
        d.ellipse([x - 150, y - 150, x + 150, y + 150], fill=(255, 190, 80, int(60 * strength)))
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(14)))


def steady(img, ep, s, t, k):
    x, y = pixel_center(ep, s, t)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(ov).ellipse([x - 160, y - 160, x + 160, y + 160], fill=(150, 255, 190, int(90 * k)))
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(26)))


QS = [("Where", 'Where do\nyou live?', (250, 820)), ("What's", "What's your\nschool?", (790, 800)),
      ('Are your', 'Parents\nhome?', (240, 1080)), ('Send', 'Send me\na photo?', (790, 1070))]


def front_props(ep, s, t, img, g, info):
    name = s['set']
    f = first(s)
    if name == 'c10_gate' and f == 'n3':
        n3, n4, p2, c4 = (E(ep, s, k) for k in ('n3', 'n4', 'p2', 'c4'))
        tl = word_t(ep, s, 'n3', 'lovely')
        if tl <= t < n4['t0']:
            X.pop_in(img, bubble("You're the\nbest artist!", (200, 70, 120)), 790, 820, t, tl)
            X.rec('prop', 'sweet', (680, 740, 900, 900))
        for k_, (w_, txt, (bx, by)) in enumerate(QS):
            tq = word_t(ep, s, 'n4', w_)
            if t >= tq:
                X.pop_in(img, bubble(txt), bx, by, t, tq)
        if t >= n4['t0'] + (n4['t1'] - n4['t0']) * 0.6:
            st = 0.5 if t < p2['t0'] else 1.0
            flicker(img, ep, s, t, st)
        return
    if name == 'field' and f == 'n5':
        m1, m2, m3 = E(ep, s, 'm1'), E(ep, s, 'm2'), E(ep, s, 'm3')
        tb = word_t(ep, s, 'm1', 'bravest')
        if tb <= t < m2['t0']:
            X.pop_in(img, star_badge(), 540, 900, t, tb)
            X.rec('prop', 'badge', (445, 805, 635, 995))
        if m2['t0'] + 0.4 <= t < m3['t0']:
            tt = word_t(ep, s, 'm2', 'nice words')
            X.pop_in(img, X.label('a pretend friend?', 42, (255, 255, 255), (120, 90, 170, 235), 'fred', (12, 24), 18), 540,
                     820, t, m2['t0'] + 0.4)
            if t >= tt:
                X.pop_in(img, X.label('nice words + gifts\ncan be a trick', 38, (90, 60, 20), (255, 230, 140, 240), 'fred',
                                      (12, 24), 18), 540, 990, t, tt)
            X.rec('prop', 'card', (300, 770, 780, 1080))
        if t >= m3['t0']:
            n = 1
            if t >= word_t(ep, s, 'm3', 'block'):
                n = 2
            if t >= word_t(ep, s, 'm3', 'tell'):
                n = 3
            X.pop_in(img, steps_board(n), 540, 930, t, m3['t0'])
            X.rec('prop', 'steps', (270, 785, 810, 1075))
        return
    if name == 'c10_gate' and f == 'n7':
        n7, pr, j2, p3, g1 = (E(ep, s, k) for k in ('n7', 'press', 'j2', 'p3', 'g1'))
        tb = word_t(ep, s, 'n7', 'pressed')
        bx, by = 260, 980
        if tb - 0.6 <= t < g1['t0']:
            pressed = pr['t0'] <= t < pr['t0'] + 0.5 or t >= pr['t0'] + 0.9
            X.pop_in(img, block_button(pressed), bx, by, t, tb - 0.6)
            X.rec('prop', 'block', (bx - 150, by - 85, bx + 150, by + 85))
            if pr['t0'] <= t < pr['t0'] + 0.6:
                ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(ov).ellipse([bx - 200, by - 140, bx + 200, by + 140], fill=(255, 240, 200, 120))
                img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(20)))
        if t < pr['t0']:
            flicker(img, ep, s, t, 0.5)
        if j2['t0'] + 0.5 <= t < p3['t0'] + 0.3:
            X.pop_in(img, X.label('friends only', 36, (255, 255, 255), (43, 150, 140, 240), 'fred', (10, 22), 16), 556, 690,
                     t, j2['t0'] + 0.5)
        if t >= p3['t0']:
            steady(img, ep, s, t, X.ease(X.prog(p3, t, 0.6)))
        return
    if name == 'vault' and f == 'n8':
        n8, p4, k3, hm = (E(ep, s, k) for k in ('n8', 'p4', 'k3', 'home'))
        to = word_t(ep, s, 'n8', 'opened')
        cx, cy = 430, 980
        if t >= n8['t0'] + 0.3:
            oq = X.ease((t - to) / 0.6) if t >= to else 0.0
            shut = X.ease((t - k3['t0'] - 0.3) / 0.6) if t >= k3['t0'] + 0.3 else 0.0
            q = max(0.0, oq - shut)
            lock = t >= k3['t0'] + 0.9
            X.pop_in(img, sandook(round(q * 8) / 8, lock), cx, cy, t, n8['t0'] + 0.3)
            X.rec('prop', 'sandook', (cx - 150, cy - 130, cx + 150, cy + 130))
            if q > 0.5:
                gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(gl).ellipse([cx - 240, cy - 320, cx + 240, cy + 40], fill=(255, 240, 150, int(90 * q)))
                img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(40)))
        # the four treasures rise out (said in n8: four treasures; named in p4), and sink back at k3
        xs = [258, 432, 606, 780]
        ty = 770
        sink = X.ease((t - k3['t0']) / 0.6) if t >= k3['t0'] else 0.0
        if sink < 1:
            yours = word_t(ep, s, 'p4', 'these are yours')
            for i, (kind, w_) in enumerate(TREASURES):
                t_in = word_t(ep, s, 'p4', w_)
                rise = word_t(ep, s, 'n8', 'four') + i * 0.2
                if t < rise:
                    continue
                k_ = X.ease((t - rise) / 0.5)
                yy = cy - 60 + (ty - (cy - 60)) * k_ + (cy - ty) * sink
                im = treasure(kind)
                lit = (t_in <= t < t_in + 0.9) or (t >= yours and t < k3['t0'])
                if lit:
                    gl = Image.new('RGBA', (220, 240), (0, 0, 0, 0))
                    ImageDraw.Draw(gl).ellipse([10, 10, 210, 230], fill=(255, 240, 140, 170))
                    X.paste_center(img, gl.filter(ImageFilter.GaussianBlur(18)), xs[i], yy)
                sc = 1.12 if (t_in <= t < t_in + 0.9) else 1.0
                im2 = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS) if sc != 1.0 else im
                X.paste_center(img, im2, xs[i], yy, alpha=1 - sink)
            if sink == 0 and t >= word_t(ep, s, 'n8', 'four') + 1.2:
                X.rec('prop', 'treasures', (xs[0] - 80, ty - 100, xs[-1] + 80, ty + 100))
        if t >= hm['t0']:
            img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * X.ease(X.prog(hm, t))))))
        return


def pose(ep, s, who, t, x, y, bl, arm):
    f = first(s)
    if s['set'] == 'c10_gate' and f == 'n7' and who == 'chutki' and during(ep, s, 'press', t, -0.3, 0.2):
        arm = 0.9
    if s['set'] == 'field' and f == 'n5' and who == 'chutki' and during(ep, s, 'm1', t):
        y -= abs(math.sin(t * 6)) * 8
    if s['set'] == 'c10_gate' and f == 'n7' and who in ('chutki', 'kabir') and during(ep, s, 'p3', t):
        y -= abs(math.sin(t * 10)) * 14
    return x, y, bl, arm


def overlay(ep, s, t, img, text):
    """After the camera: the cliffhanger is seen through Chutki's monitor; Blockpur fades in from the pull's white."""
    if s['set'] == 'c10_gate' and first(s) == 'cz':
        img = img.copy()
        screen_bezel(img, t)
        sm = E(ep, s, 'smile')
        if t >= sm['t1'] - 0.5:   # gently dim before the intro
            img.alpha_composite(Image.new('RGBA', (W, H), (6, 6, 16, int(200 * X.ease((t - sm['t1'] + 0.5) / 0.5)))))
        if t < s['t0'] + 0.4:     # the screen flickers on
            img.alpha_composite(Image.new('RGBA', (W, H), (230, 245, 255, int(255 * (1 - (t - s['t0']) / 0.4)))))
        return img
    if s['set'] == 'c10_gate' and first(s) == 'n3' and t < s['t0'] + 0.5:
        img = img.copy()
        img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * (1 - X.ease((t - s['t0']) / 0.5))))))
        return img
    return img


# ---------------------------------------------------------------- the real shop
def real_back(ep, s, t, img, info):
    name = s['set']
    rect = info['screen']
    f = first(s)
    if name == 'pull':
        X.screen_draw(img, rect, t, 'glow', 1.0)
        return
    if name == 'shop' and f == 'n1':
        msg = E(ep, s, 'msg')
        popup = 0 if t < msg['t0'] else (1 if t < E(ep, s, 'c3')['t0'] else 2)
        draw_game(img, rect, t, '', popup)
        draw_radio(img, t)
        return
    if name == 'shop' and f == 'n2':
        fl = E(ep, s, 'flick')
        if t < fl['t0']:
            draw_game(img, rect, t, typed_now(ep, s, t), 2)
        elif t < fl['t0'] + 0.4 and int(t * 12) % 2:
            X.screen_draw(img, rect, t, 'garbage')
        else:
            screen_gate(img, rect, t)
        draw_radio(img, t)
        return
    if name == 'shop2':
        draw_game(img, rect, t, '', 0)
        draw_radio(img, t, playing=t >= E(ep, s, 'n9')['t0'] + 1.0)
        return
    if name == 'try':
        draw_game(img, rect, t, '', 0)
        draw_radio(img, t)
        return
    X.screen_draw(img, rect, t, 'off', 0)


def typed_now(ep, s, t):
    n2 = E(ep, s, 'n2')
    ts, tt = word_t(ep, s, 'n2', 's, t'), word_t(ep, s, 'n2', 't...')
    if t < ts:
        return ''
    return 'S' if t < tt else 'ST'


def real_front(ep, s, t, img, info):
    name = s['set']
    f = first(s)
    if name == 'pull':
        return _e2().pull_frame(ep, s, t, img, None, info)
    CX, CY = 560, 680
    if name == 'shop' and f == 'n1':
        msg, c3 = E(ep, s, 'msg'), E(ep, s, 'c3')
        if t >= msg['t0'] + 0.2:
            n = 1 if t < c3['t0'] else 2
            X.pop_in(img, chat_card(n), CX, CY, t, msg['t0'] + 0.2)
            X.rec('prop', 'chat', (CX - 235, CY - 165, CX + 235, CY + 165))
        if t >= word_t(ep, s, 'c3', 'prize'):
            X.pop_in(img, X.label('a PRIZE!', 34, (255, 255, 255), (230, 90, 120, 240), 'fred', (10, 20), 16), 790, 880, t,
                     word_t(ep, s, 'c3', 'prize'))
        return img
    if name == 'shop' and f == 'n2':
        fl = E(ep, s, 'flick')
        typed = typed_now(ep, s, t)
        k_ = 1.0 - X.ease((t - fl['t0']) / 0.5) if t >= fl['t0'] else 1.0
        if k_ > 0:
            X.paste_center(img, chat_card(2, typed, (t * 2.5) % 1 < 0.5), CX, CY, alpha=k_)
            if k_ >= 1:
                X.rec('prop', 'chat', (CX - 235, CY - 165, CX + 235, CY + 165))
        if t >= fl['t0']:      # the room dims, only the screen stays bright
            x0, y0, x1, y1 = info['screen']
            kk = X.ease(X.prog(fl, t, 0.6))
            ov = Image.new('RGBA', (W, H), (6, 6, 16, int(170 * kk)))
            ImageDraw.Draw(ov).rectangle([x0 - 20, y0 - 20, x1 + 20, y1 + 20], fill=(0, 0, 0, 0))
            img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(14)))
        return img
    if name == 'shop2':
        r1, r2, c7, k4, c8 = (E(ep, s, k) for k in ('r1', 'r2', 'c7', 'k4', 'c8'))
        PX, PY = 790, 690
        if r1['t0'] + 0.4 <= t < k4['t1']:
            X.pop_in(img, lottery_phone(t >= word_t(ep, s, 'r2', 'blocked')), PX, PY, t, r1['t0'] + 0.4)
            X.rec('prop', 'phone', (PX - 120, PY - 165, PX + 120, PY + 165))
        for w_, who in (('Mausa-ji', 'mausa'), ('Bhaiya', 'kabir'), ('Chacha', 'rafiq')):
            th = word_t(ep, s, 'c8', w_)
            if t >= th:
                hx, hy = HEARTS[who]
                X.pop_in(img, heart(), hx, hy, t, th)
        return img
    if name == 'try':
        k5, c9, m5 = E(ep, s, 'k5'), E(ep, s, 'c9'), E(ep, s, 'm5')
        tl = word_t(ep, s, 'k5', 'list')
        if t >= tl:
            n = 0
            for i, w_ in enumerate(('mummy', 'papa', 'mausa-ji')):
                if t >= word_t(ep, s, 'c9', w_):
                    n = i + 1
            X.pop_in(img, trusted_list(n), LIST_XY[0], LIST_XY[1], t, tl)
            X.rec('prop', 'list', (LIST_XY[0] - 190, LIST_XY[1] - 165, LIST_XY[0] + 190, LIST_XY[1] + 165))
        if t >= m5['t0'] + 0.3:
            X.pop_in(img, heart(80), LIST_XY[0] + 150, LIST_XY[1] + 110, t, m5['t0'] + 0.3)
        return img
    return img


HEARTS = {'mausa': (400, 1010), 'kabir': (722, 880), 'rafiq': (205, 870)}
LIST_XY = (690, 680)


# ---------------------------------------------------------------- sounds
def cue_events(ep):
    out = []
    for s in ep.shots:
        ev = {e.get('lid') or e.get('name'): e for e in s['events']}
        n = s['set']
        f = first(s)
        if n == 'shop' and f == 'n1':
            out.append((ev['msg']['t0'] + 0.1, 'blip'))
            out.append((ev['msg']['t0'] + 0.2, 'pop'))
            out.append((ev['c3']['t0'], 'blip'))
        if n == 'shop' and f == 'n2':
            out.append((word_t(ep, s, 'n2', 's, t'), 'place'))
            out.append((word_t(ep, s, 'n2', 't...'), 'place'))
            out.append((ev['flick']['t0'], 'glitch'))
        if n == 'c10_gate' and f == 'cz':
            out.append((ev['smile']['t0'] + 0.3, 'sparkle'))
        if n == 'pull':
            out.append((ev['fall']['t0'], 'crumble'))
            out.append((ev['fall']['t0'] + 0.3, 'whoosh'))
        if n == 'c10_gate' and f == 'n3':
            out.append((s['t0'] + 0.2 + 0.55, 'land'))
            out.append((word_t(ep, s, 'n3', 'lovely'), 'pop'))
            out.append((word_t(ep, s, 'n3', 'gifts'), 'sparkle'))
            for w_, txt, xy in QS:
                out.append((word_t(ep, s, 'n4', w_), 'pop'))
            out.append((ev['p2']['t0'], 'blip'))
        if n == 'field' and f == 'n5':
            out.append((word_t(ep, s, 'm1', 'bravest'), 'sparkle'))
            out.append((ev['m3']['t0'], 'pop'))
            out.append((word_t(ep, s, 'm3', 'block'), 'place'))
            out.append((word_t(ep, s, 'm3', 'tell'), 'place'))
        if n == 'c10_gate' and f == 'n7':
            out.append((word_t(ep, s, 'n7', 'pressed') - 0.6, 'pop'))
            out.append((ev['press']['t0'], 'thunk'))
            for i in range(5):
                out.append((ev['press']['t0'] + 0.2 + i * 0.27, 'place'))
            out.append((ev['press']['t0'] + 1.6, 'ding'))
            out.append((ev['p3']['t0'], 'sparkle'))
            out.append((ev['g1']['t0'] + 0.3, 'pop'))
        if n == 'vault' and f == 'n8':
            out.append((word_t(ep, s, 'n8', 'opened'), 'sparkle'))
            for kind, w_ in TREASURES:
                out.append((word_t(ep, s, 'p4', w_), 'blip'))
            out.append((ev['k3']['t0'] + 0.3, 'thunk'))
            out.append((ev['k3']['t0'] + 0.9, 'coin'))
            out.append((ev['home']['t0'], 'whoosh'))
        if n == 'shop2':
            out.append((ev['r1']['t0'] + 0.4, 'pop'))
            out.append((word_t(ep, s, 'r2', 'blocked'), 'thunk'))
            for w_ in ('Mausa-ji', 'Bhaiya', 'Chacha'):
                out.append((word_t(ep, s, 'c8', w_), 'pop'))
        if n == 'try':
            out.append((word_t(ep, s, 'k5', 'list'), 'pop'))
            for w_ in ('mummy', 'papa', 'mausa-ji'):
                out.append((word_t(ep, s, 'c9', w_), 'blip'))
        if n == 'words':
            for lid in ('p6', 'p7', 'p8', 'p9'):
                out.append((ev[lid]['t0'], 'blip'))
            out.append((ev['source']['t0'] + 0.3, 'thunk'))
        if n == 'title':
            out.append((s['t0'] + 0.3, 'sparkle'))
        if n == 'end':
            out.append((ev['end']['t0'], 'sparkle'))
    return out


def poster_t(ep):
    """The golden sandook open, the four treasures glowing: a warm, friendly frame."""
    s = next(s for s in ep.shots if s['set'] == 'vault' and first(s) == 'n8')
    return min(word_t(ep, s, 'p4', 'these are yours') + 0.4, ep.ev(s, 'k3')['t0'] - 0.2)
