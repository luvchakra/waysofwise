"""Characters and sets for The Ways of Computers, drawn in code with Pillow (no other drawing library).

Everything is drawn at 2x and scaled down once, so edges are smooth. Characters are cached sprites:
draw_char(name, eyes, mouth, arm, scale) -> (RGBA image, (anchor_x, anchor_y)), anchor = the feet.
Sets: make_set(name) -> dict(bg=RGBA 1080x1920, fg=RGBA or None, spots={...}).
"""
import math, random, functools, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
S = 2   # supersampling
FONTS = os.environ.get('COMP_FONTS', os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fonts'))


def font(name, size, var=None):
    f = ImageFont.truetype(os.path.join(FONTS, name), int(size))
    if var:
        try:
            f.set_variation_by_name(var)
        except Exception:
            pass
    return f


def fredoka(size, w='Bold'):
    return font('Fredoka[wdth,wght].ttf', size, w)


def baloo(size, w='ExtraBold'):
    return font('Baloo2[wght].ttf', size, w)


def kalam(size, bold=True):
    return font('Kalam-Bold.ttf' if bold else 'Kalam-Regular.ttf', size)


def pixfont(size):
    return font('PressStart2P-Regular.ttf', size)


# ---------------------------------------------------------------- drawing helper (coordinates in 1x units)
class Pen:
    def __init__(self, w, h, ox=0, oy=0, k=1.0):
        self.img = Image.new('RGBA', (int(w * S), int(h * S)), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)
        self.ox, self.oy, self.k = ox, oy, k   # origin (1x px) and drawing scale

    def p(self, x, y):
        return ((self.ox + x * self.k) * S, (self.oy + y * self.k) * S)

    def box(self, x0, y0, x1, y1):
        a, b = self.p(x0, y0)
        c, d = self.p(x1, y1)
        return [min(a, c), min(b, d), max(a, c), max(b, d)]

    def lw(self, w):
        return max(1, int(round(w * self.k * S)))

    def ell(self, cx, cy, rx, ry, fill, line=None, w=4):
        self.d.ellipse(self.box(cx - rx, cy - ry, cx + rx, cy + ry), fill=fill, outline=line, width=self.lw(w) if line else 0)

    def circ(self, cx, cy, r, fill, line=None, w=4):
        self.ell(cx, cy, r, r, fill, line, w)

    def rect(self, x0, y0, x1, y1, fill, line=None, w=4, r=0):
        b = self.box(x0, y0, x1, y1)
        if r:
            self.d.rounded_rectangle(b, radius=r * self.k * S, fill=fill, outline=line, width=self.lw(w) if line else 0)
        else:
            self.d.rectangle(b, fill=fill, outline=line, width=self.lw(w) if line else 0)

    def poly(self, pts, fill, line=None, w=4):
        q = [self.p(x, y) for x, y in pts]
        self.d.polygon(q, fill=fill)
        if line:
            self.d.line(q + [q[0]], fill=line, width=self.lw(w), joint='curve')

    def line(self, pts, fill, w=4):
        q = [self.p(x, y) for x, y in pts]
        self.d.line(q, fill=fill, width=self.lw(w), joint='curve')
        r = self.lw(w) / 2   # round caps
        for x, y in (q[0], q[-1]):
            self.d.ellipse([x - r, y - r, x + r, y + r], fill=fill)

    def arc(self, cx, cy, rx, ry, a0, a1, fill, w=4):
        self.d.arc(self.box(cx - rx, cy - ry, cx + rx, cy + ry), a0, a1, fill=fill, width=self.lw(w))

    def chord(self, cx, cy, rx, ry, a0, a1, fill):
        self.d.chord(self.box(cx - rx, cy - ry, cx + rx, cy + ry), a0, a1, fill=fill)

    def text(self, x, y, s, f, fill, anchor='mm', stroke=0, sfill=None):
        fs = ImageFont.truetype(f.path, int(f.size * S * self.k))
        if getattr(f, '_var', None):
            fs.set_variation_by_name(f._var)
        self.d.text(self.p(x, y), s, font=fs, fill=fill, anchor=anchor, stroke_width=int(stroke * S * self.k), stroke_fill=sfill)

    def done(self):
        return self.img.resize((self.img.width // S, self.img.height // S), Image.LANCZOS)


def vfont(path, size, var):
    f = ImageFont.truetype(path, int(size))
    f._var = var
    if var:
        f.set_variation_by_name(var)
    return f


def F(kind, size):
    """Fonts for Pen.text (scaled by the pen)."""
    if kind == 'fredoka':
        return vfont(os.path.join(FONTS, 'Fredoka[wdth,wght].ttf'), size, 'Bold')
    if kind == 'fredoka_m':
        return vfont(os.path.join(FONTS, 'Fredoka[wdth,wght].ttf'), size, 'Medium')
    if kind == 'baloo':
        return vfont(os.path.join(FONTS, 'Baloo2[wght].ttf'), size, 'ExtraBold')
    if kind == 'kalam':
        return vfont(os.path.join(FONTS, 'Kalam-Bold.ttf'), size, None)
    if kind == 'pix':
        return vfont(os.path.join(FONTS, 'PressStart2P-Regular.ttf'), size, None)
    raise KeyError(kind)


INK = (52, 36, 30, 255)
SKIN = (196, 134, 92, 255)
SKIN_D = (168, 108, 72, 255)
SKIN_ADULT = (184, 124, 86, 255)


def shade(c, f):
    return tuple(max(0, min(255, int(v * f))) for v in c[:3]) + (c[3] if len(c) > 3 else 255,)


# ---------------------------------------------------------------- faces
def eyes(p, cx, cy, gap, r, look, lid_col, ink=INK, white=(255, 255, 255, 255), shape='round'):
    """Two eyes centred on cx. look: c, l, r, x (closed), w (wide)."""
    for sx in (-1, 1):
        ex = cx + sx * gap
        if look == 'x':
            p.arc(ex, cy + r * 0.1, r * 0.95, r * 0.6, 20, 160, ink, w=5)
            continue
        rr = r * (1.18 if look == 'w' else 1.0)
        p.ell(ex, cy, rr * 0.86, rr, white, ink, w=3.5)
        dx = {'l': -0.38, 'r': 0.38}.get(look, 0) * rr
        pr = rr * (0.5 if look == 'w' else 0.58)
        p.circ(ex + dx, cy + rr * 0.12, pr, ink)
        p.circ(ex + dx - pr * 0.35, cy + rr * 0.12 - pr * 0.4, pr * 0.32, (255, 255, 255, 255))


def mouth(p, cx, cy, wd, m, ink=INK, inside=(120, 40, 46, 255), tongue=(222, 104, 112, 255)):
    if m == 0:
        p.arc(cx, cy - wd * 0.35, wd * 0.55, wd * 0.45, 30, 150, ink, w=5)
    elif m == 1:
        p.ell(cx, cy, wd * 0.34, wd * 0.24, inside, ink, w=4)
        p.chord(cx, cy + wd * 0.1, wd * 0.22, wd * 0.12, 180, 360, tongue)
    else:
        p.chord(cx, cy - wd * 0.12, wd * 0.5, wd * 0.5, 0, 180, inside)
        p.arc(cx, cy - wd * 0.12, wd * 0.5, wd * 0.5, 0, 180, ink, w=4.5)
        p.line([(cx - wd * 0.5, cy - wd * 0.12), (cx + wd * 0.5, cy - wd * 0.12)], ink, w=4.5)
        p.chord(cx, cy + wd * 0.26, wd * 0.28, wd * 0.12, 180, 360, tongue)


# ---------------------------------------------------------------- characters (feet at 0,0; y up is negative)
def _kabir(p, e, m, arm):
    shirt, shirt_d = (242, 140, 40, 255), (214, 112, 24, 255)
    shorts = (44, 62, 110, 255)
    # legs and shoes
    for sx in (-1, 1):
        p.rect(sx * 42 - 20, -150, sx * 42 + 20, -24, SKIN, INK, 4, r=10)
        p.ell(sx * 46, -16, 40, 20, (240, 240, 245, 255), INK, 4)
        p.rect(sx * 46 - 34, -22, sx * 46 + 34, -12, (210, 60, 60, 255))
    p.rect(-92, -230, 92, -140, shorts, INK, 4, r=18)
    # arms behind body sides
    for sx in (-1, 1):
        if arm and sx == 1:
            p.line([(78, -400), (150, -470), (176, -560)], SKIN, 30)
            p.circ(178, -566, 24, SKIN, INK, 4)
            p.ell(118, -432, 30, 26, shirt, INK, 4)
        else:
            p.rect(sx * 112 - 22, -400, sx * 112 + 22, -230, SKIN, INK, 4, r=20)
            p.circ(sx * 112, -224, 24, SKIN, INK, 4)
            p.rect(sx * 112 - 30, -410, sx * 112 + 30, -330, shirt, INK, 4, r=22)
    # shirt
    p.rect(-100, -440, 100, -210, shirt, INK, 4, r=40)
    p.rect(-96, -300, 96, -256, shirt_d)
    p.text(0, -360, '{ }', F('fredoka', 52), (255, 236, 200, 255))
    # neck + head
    p.rect(-22, -470, 22, -430, SKIN_D)
    p.ell(-92, -560, 20, 28, SKIN, INK, 4)
    p.ell(92, -560, 20, 28, SKIN, INK, 4)
    p.ell(0, -565, 92, 100, SKIN, INK, 4.5)
    # hair
    p.chord(0, -580, 96, 96, 180, 360, (34, 26, 24, 255))
    p.poly([(-96, -588), (-60, -640), (-20, -604), (20, -650), (54, -606), (96, -592), (90, -640), (0, -676), (-86, -640)],
           (34, 26, 24, 255))
    p.ell(-70, -605, 22, 14, (34, 26, 24, 255))
    # brows, eyes, nose, mouth
    p.line([(-58, -606), (-22, -612)], INK, 7)
    p.line([(22, -612), (58, -606)], INK, 7)
    eyes(p, 0, -568, 38, 22, e, SKIN)
    p.arc(0, -536, 12, 10, 20, 160, SKIN_D, w=4)
    mouth(p, 0, -506, 54, m)
    # Bug Book in the left hand
    if not arm:
        p.rect(-170, -300, -96, -200, (30, 120, 90, 255), INK, 4, r=6)
        p.text(-133, -250, 'BUG', F('fredoka', 22), (255, 240, 160, 255))


def _chutki(p, e, m, arm):
    coat, coat_d = (240, 102, 154, 255), (210, 72, 126, 255)
    for sx in (-1, 1):
        p.rect(sx * 30 - 15, -110, sx * 30 + 15, -26, SKIN, INK, 4, r=8)
        p.rect(sx * 32 - 26, -50, sx * 32 + 26, -6, (250, 204, 50, 255), INK, 4, r=8)  # yellow boots
    # arms
    for sx in (-1, 1):
        if arm and sx == 1:
            p.line([(60, -290), (120, -350), (138, -420)], coat, 34)
            p.circ(140, -432, 22, SKIN, INK, 4)
        else:
            p.poly([(sx * 62, -300), (sx * 96, -170), (sx * 70, -160), (sx * 48, -280)], coat, INK, 4)
            p.circ(sx * 86, -160, 20, SKIN, INK, 4)
    # raincoat (A-line)
    p.poly([(-62, -320), (62, -320), (104, -100), (-104, -100)], coat, INK, 4.5)
    p.line([(0, -316), (0, -104)], coat_d, 5)
    for y in (-270, -210, -150):
        p.circ(14, y, 8, (255, 230, 120, 255), INK, 2.5)
    # hood behind the neck
    p.ell(0, -326, 70, 24, coat_d, INK, 4)
    # head
    p.ell(0, -410, 78, 82, SKIN, INK, 4.5)
    # pigtails
    for sx in (-1, 1):
        p.circ(sx * 92, -440, 34, (30, 22, 22, 255))
        p.circ(sx * 74, -452, 12, (230, 40, 70, 255))
    p.chord(0, -420, 80, 80, 180, 360, (30, 22, 22, 255))
    p.poly([(-80, -430), (-40, -470), (0, -446), (40, -472), (80, -430), (78, -470), (0, -496), (-78, -470)], (30, 22, 22, 255))
    p.circ(-36, -400, 9, (236, 150, 150, 180))
    p.circ(36, -400, 9, (236, 150, 150, 180))
    eyes(p, 0, -418, 30, 20, e, SKIN)
    p.arc(0, -392, 9, 7, 20, 160, SKIN_D, w=3.5)
    mouth(p, 0, -366, 44, m)


GREY, GREY_D, PINK = (150, 156, 166, 255), (118, 124, 136, 255), (236, 160, 170, 255)


def _mausa(p, e, m, arm):
    vest = (150, 40, 52, 255)
    # tail
    p.line([(40, -30), (110, -20), (140, -70), (118, -110)], PINK, 9)
    # feet
    for sx in (-1, 1):
        p.ell(sx * 34, -10, 30, 12, PINK, INK, 3.5)
    # body
    p.ell(0, -120, 74, 112, GREY, INK, 4.5)
    p.ell(0, -100, 48, 72, (205, 208, 214, 255))
    # knitted vest
    p.poly([(-70, -170), (-18, -186), (0, -120), (18, -186), (70, -170), (64, -62), (-64, -62)], vest, INK, 4)
    for y in (-150, -126, -102, -80):
        p.line([(-60, y), (-12, y + 4)], shade(vest, 1.2), 3)
        p.line([(12, y + 4), (60, y)], shade(vest, 1.2), 3)
    # arms
    if arm:
        p.line([(56, -170), (96, -214), (104, -250)], GREY, 18)
        p.circ(104, -254, 12, PINK, INK, 3)
    else:
        p.line([(58, -160), (84, -110)], GREY, 18)
        p.circ(86, -106, 11, PINK, INK, 3)
    p.line([(-58, -160), (-84, -112)], GREY, 18)
    p.circ(-86, -108, 11, PINK, INK, 3)
    # pencil-stub stick in the left hand
    p.line([(-90, -40), (-84, -190)], (246, 196, 60, 255), 12)
    p.line([(-90, -40), (-89, -62)], (238, 130, 150, 255), 12)
    p.poly([(-90, -190), (-78, -190), (-84, -214)], (240, 214, 170, 255))
    # head
    for sx in (-1, 1):
        p.circ(sx * 66, -320, 48, GREY, INK, 4)
        p.circ(sx * 66, -320, 30, PINK)
    p.ell(0, -262, 70, 64, GREY, INK, 4.5)
    p.poly([(-44, -244), (44, -244), (0, -196)], GREY)
    p.ell(0, -226, 40, 30, GREY)
    p.circ(0, -206, 13, (60, 46, 50, 255))
    for sx in (-1, 1):
        for dy in (-8, 4):
            p.line([(sx * 22, -220 + dy), (sx * 84, -228 + dy * 2.2)], (90, 90, 96, 255), 2.5)
    eyes(p, 0, -272, 26, 15, e, GREY)
    # round spectacles
    for sx in (-1, 1):
        p.circ(sx * 26, -270, 22, None, (196, 150, 40, 255), 4)
    p.line([(-5, -272), (5, -272)], (196, 150, 40, 255), 4)
    # mouth under the snout
    if m == 0:
        p.arc(0, -196, 14, 9, 20, 160, INK, w=3.5)
    else:
        p.ell(0, -186, 13, 7 + 5 * m, (110, 40, 50, 255), INK, 3)
        p.rect(-7, -195, 7, -186, (255, 255, 255, 255))   # buck teeth


PX_C = [(40, 214, 230), (70, 190, 255), (90, 236, 200), (120, 220, 255)]


def _pixel(p, e, m, arm):
    """A square of glowing pixels with two pixel eyes and no mouth (he says so)."""
    n, c = 8, 26
    x0, y0 = -n * c / 2, -n * c - 20
    rnd = random.Random(7)
    for i in range(n):
        for j in range(n):
            if (i in (0, n - 1)) and (j in (0, n - 1)):
                continue
            col = PX_C[rnd.randrange(4)]
            k = 1.0 + 0.15 * (m if (i + j) % 3 == 0 else 0)
            p.rect(x0 + i * c + 1.5, y0 + j * c + 1.5, x0 + (i + 1) * c - 1.5, y0 + (j + 1) * c - 1.5,
                   tuple(min(255, int(v * k)) for v in col) + (255,))
    p.rect(x0 - 3, y0 - 3, x0 + n * c + 3, y0 + n * c + 3, None, (20, 90, 120, 255), 4, r=10)
    # eyes: white pixel blocks with black pupils
    for sx in (-1, 1):
        ex = sx * 2 * c
        if e == 'x':
            p.rect(ex - c, y0 + 3.2 * c, ex + c, y0 + 3.6 * c, (10, 30, 50, 255))
            continue
        hgt = 2.4 if e == 'w' else 2.0
        p.rect(ex - c, y0 + 2 * c, ex + c, y0 + (2 + hgt) * c, (255, 255, 255, 255), (10, 30, 50, 255), 3)
        dx = {'l': -0.5, 'r': 0.5}.get(e, 0) * c
        p.rect(ex - 0.5 * c + dx, y0 + 2.8 * c, ex + 0.5 * c + dx, y0 + 3.8 * c, (10, 30, 50, 255))
    # little legs and arms
    for sx in (-1, 1):
        p.rect(sx * 40 - 9, -22, sx * 40 + 9, 0, (40, 170, 210, 255))
        if arm and sx == 1:
            p.rect(n * c / 2, y0 + 2 * c, n * c / 2 + 40, y0 + 2 * c + 16, (40, 170, 210, 255))
            p.rect(n * c / 2 + 30, y0 + c - 4, n * c / 2 + 46, y0 + 2 * c + 16, (40, 170, 210, 255))
        else:
            p.rect(sx * (n * c / 2) - (36 if sx < 0 else 0), y0 + 4 * c, sx * (n * c / 2) + (0 if sx < 0 else 36), y0 + 4 * c + 16,
                   (40, 170, 210, 255))


def _rafiq(p, e, m, arm):
    shirt = (88, 134, 190, 255)
    for sx in (-1, 1):
        p.rect(sx * 40 - 26, -260, sx * 40 + 26, -24, (110, 84, 64, 255), INK, 4, r=8)
        p.ell(sx * 44, -14, 44, 18, (60, 44, 36, 255), INK, 4)
    for sx in (-1, 1):
        if arm and sx == 1:
            p.line([(100, -560), (170, -470), (150, -420)], shirt, 44)
            p.circ(140, -420, 26, SKIN_ADULT, INK, 4)
            p.rect(118, -500, 162, -430, (240, 220, 180, 200), INK, 3, r=6)   # chai glass
            p.rect(122, -470, 158, -434, (196, 120, 60, 255))
        else:
            p.rect(sx * 122 - 26, -560, sx * 122 + 26, -320, shirt, INK, 4, r=24)
            p.circ(sx * 122, -312, 26, SKIN_ADULT, INK, 4)
    p.rect(-110, -600, 110, -250, shirt, INK, 4.5, r=40)
    for x in range(-90, 100, 30):
        p.line([(x, -590), (x, -260)], shade(shirt, 0.88), 4)
    p.poly([(-30, -600), (0, -560), (30, -600)], (240, 240, 240, 255), INK, 3)
    # head
    p.rect(-24, -630, 24, -590, SKIN_ADULT)
    p.ell(-92, -712, 18, 26, SKIN_ADULT, INK, 4)
    p.ell(92, -712, 18, 26, SKIN_ADULT, INK, 4)
    p.ell(0, -712, 90, 100, SKIN_ADULT, INK, 4.5)
    p.chord(0, -722, 92, 94, 195, 345, (200, 200, 204, 255))
    p.ell(-70, -748, 26, 34, (200, 200, 204, 255))
    p.ell(70, -748, 26, 34, (200, 200, 204, 255))
    # grey beard
    p.chord(0, -690, 88, 92, 10, 170, (214, 214, 218, 255))
    p.line([(-50, -756), (-18, -760)], (150, 150, 155, 255), 8)
    p.line([(18, -760), (50, -756)], (150, 150, 155, 255), 8)
    eyes(p, 0, -722, 36, 18, e, SKIN_ADULT)
    for sx in (-1, 1):
        p.rect(sx * 36 - 26, -742, sx * 36 + 26, -702, None, (60, 50, 50, 255), 4, r=8)
    p.line([(-10, -724), (10, -724)], (60, 50, 50, 255), 4)
    p.arc(0, -690, 12, 10, 20, 160, shade(SKIN_ADULT, 0.8), w=4)
    mouth(p, 0, -660, 50, m)


GINGER, GINGER_D = (236, 150, 64, 255), (200, 112, 40, 255)


def _billo_sleep(p, e, m, arm):
    p.ell(0, -48, 96, 50, GINGER, INK, 4)
    for x in (-50, -20, 10, 40):
        p.line([(x, -92), (x + 8, -60)], GINGER_D, 7)
    p.line([(70, -20), (110, -34), (104, -70)], GINGER, 16)
    p.circ(-70, -70, 44, GINGER, INK, 4)
    p.poly([(-104, -92), (-96, -134), (-74, -104)], GINGER, INK, 3.5)
    p.poly([(-62, -106), (-44, -136), (-36, -98)], GINGER, INK, 3.5)
    p.arc(-86, -72, 12, 8, 20, 160, INK, w=3.5)
    p.arc(-56, -72, 12, 8, 20, 160, INK, w=3.5)
    p.circ(-71, -60, 5, (210, 110, 120, 255))
    p.text(30, -150, 'z', F('fredoka', 40), (90, 90, 140, 200))


def _billo_walk(p, e, m, arm):
    for x in (-60, -30, 40, 70):
        p.rect(x - 10, -70, x + 10, -6, GINGER, INK, 3.5, r=8)
    p.line([(80, -100), (130, -150), (120, -200)], GINGER, 16)
    p.ell(10, -100, 92, 46, GINGER, INK, 4)
    for x in (-30, 0, 30):
        p.line([(x, -142), (x + 6, -112)], GINGER_D, 7)
    p.circ(-86, -140, 44, GINGER, INK, 4)
    p.poly([(-120, -164), (-112, -206), (-92, -174)], GINGER, INK, 3.5)
    p.poly([(-80, -178), (-60, -206), (-56, -168)], GINGER, INK, 3.5)
    eyes(p, -86, -146, 18, 11, e if e != 'w' else 'c', GINGER)
    p.circ(-86, -128, 5, (210, 110, 120, 255))
    if m:
        p.ell(-86, -112, 9, 4 + 4 * m, (120, 40, 50, 255), INK, 2.5)


CHARS = {
    'kabir': (_kabir, 420, 720),
    'chutki': (_chutki, 320, 520),
    'mausa': (_mausa, 260, 400),
    'pixel': (_pixel, 300, 280),
    'rafiq': (_rafiq, 440, 820),
    'billo': (_billo_sleep, 260, 180),
    'billo_walk': (_billo_walk, 320, 240),
}


@functools.lru_cache(maxsize=512)
def draw_char(name, eyes_='c', mouth_=0, arm=0, scale=1.0, flip=False):
    fn, w, h = CHARS[name]
    pw, ph = w * scale, h * scale
    p = Pen(pw, ph, ox=pw / 2, oy=ph - 6 * scale, k=scale)
    fn(p, eyes_, mouth_, arm)
    im = p.done()
    if flip:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im, (im.width / 2, ph - 6 * scale)


# ---------------------------------------------------------------- sets
def _wall(p, top, bot, col, stripe):
    p.rect(0, top, W, bot, col)
    for x in range(0, W, 90):
        p.rect(x, top, x + 40, bot, stripe)


def _floor(p, y):
    p.rect(0, y, W, H, (176, 122, 74, 255))
    for i, yy in enumerate(range(int(y), H, 70)):
        p.line([(0, yy), (W, yy)], (150, 100, 58, 255), 3)
        for x in range((i % 2) * 120, W, 240):
            p.line([(x, yy), (x, yy + 70)], (150, 100, 58, 255), 3)


CRT = (226, 214, 186, 255)
CRT_D = (196, 182, 152, 255)
SCREEN = (16, 34, 52, 255)


def crt(p, x0, y0, w, h):
    """Old beige monitor. Returns the screen box (x0, y0, x1, y1)."""
    p.rect(x0 + w * 0.3, y0 + h, x0 + w * 0.7, y0 + h + 26, CRT_D, INK, 4, r=6)
    p.rect(x0 + w * 0.2, y0 + h + 20, x0 + w * 0.8, y0 + h + 40, CRT, INK, 4, r=8)
    p.rect(x0, y0, x0 + w, y0 + h, CRT, INK, 5, r=26)
    sx0, sy0, sx1, sy1 = x0 + w * 0.1, y0 + h * 0.1, x0 + w * 0.9, y0 + h * 0.82
    p.rect(sx0, sy0, sx1, sy1, SCREEN, INK, 4, r=18)
    p.circ(x0 + w * 0.86, y0 + h * 0.91, 7, (80, 220, 110, 255))
    return sx0, sy0, sx1, sy1


def cabinet(p, x0, y0, w, h):
    p.rect(x0, y0, x0 + w, y0 + h, CRT, INK, 5, r=12)
    p.rect(x0 + w * 0.15, y0 + h * 0.12, x0 + w * 0.85, y0 + h * 0.2, CRT_D, INK, 3, r=4)   # floppy slot
    p.rect(x0 + w * 0.35, y0 + h * 0.15, x0 + w * 0.65, y0 + h * 0.17, (60, 60, 60, 255))
    p.rect(x0 + w * 0.15, y0 + h * 0.3, x0 + w * 0.85, y0 + h * 0.38, CRT_D, INK, 3, r=4)
    p.circ(x0 + w * 0.5, y0 + h * 0.62, 16, CRT_D, INK, 3)
    p.circ(x0 + w * 0.5, y0 + h * 0.75, 6, (240, 60, 60, 255))
    for i in range(5):
        p.line([(x0 + w * 0.2, y0 + h * (0.84 + i * 0.03)), (x0 + w * 0.8, y0 + h * (0.84 + i * 0.03))], CRT_D, 3)


def keyboard(p, x0, y0, w, h):
    p.rect(x0, y0, x0 + w, y0 + h, CRT, INK, 4, r=8)
    kw = (w - 20) / 12
    for r in range(3):
        for c in range(12):
            p.rect(x0 + 10 + c * kw + 2, y0 + 6 + r * (h - 12) / 3 + 2, x0 + 10 + (c + 1) * kw - 2,
                   y0 + 6 + (r + 1) * (h - 12) / 3 - 2, (246, 240, 222, 255))


def router(p, x, y):
    p.rect(x - 70, y - 40, x + 70, y, (40, 44, 52, 255), INK, 4, r=10)
    p.line([(x - 50, y - 40), (x - 66, y - 110)], (40, 44, 52, 255), 8)
    p.line([(x + 50, y - 40), (x + 66, y - 110)], (40, 44, 52, 255), 8)
    for i in range(4):
        p.circ(x - 40 + i * 26, y - 18, 6, (90, 230, 120, 255))


def corkboard(p, x0, y0, x1, y1):
    p.rect(x0, y0, x1, y1, (196, 150, 98, 255), (120, 84, 50, 255), 12, r=8)
    rnd = random.Random(3)
    for _ in range(int((x1 - x0) * (y1 - y0) / 400)):
        x, y = rnd.uniform(x0 + 12, x1 - 12), rnd.uniform(y0 + 12, y1 - 12)
        p.circ(x, y, 2.2, (170, 124, 76, 255))


def note(p, x, y, w, h, col=(255, 246, 170, 255), pin=(230, 60, 60, 255), tilt=0):
    p.poly([(x, y), (x + w, y + tilt), (x + w - tilt * 0.3, y + h), (x - tilt * 0.3, y + h - tilt)], col, (180, 160, 90, 255), 2)
    p.circ(x + w / 2, y + 12, 9, pin, INK, 2)


def make_room():
    p = Pen(W, H)
    _wall(p, 0, 1330, (246, 228, 176, 255), (240, 220, 164, 255))
    p.rect(0, 1300, W, 1340, (200, 150, 96, 255))
    _floor(p, 1340)
    # window with evening sky
    p.rect(70, 290, 420, 640, (250, 200, 140, 255), (150, 100, 60, 255), 14, r=6)
    p.rect(84, 304, 406, 626, (255, 180, 120, 255))
    p.circ(330, 420, 46, (255, 236, 170, 255))
    p.rect(84, 520, 406, 626, (120, 110, 160, 255))
    for x, h_ in ((110, 70), (170, 110), (240, 60), (300, 130), (360, 90)):
        p.rect(x, 626 - h_, x + 50, 626, (84, 78, 128, 255))
    p.line([(245, 304), (245, 626)], (150, 100, 60, 255), 10)
    p.line([(84, 465), (406, 465)], (150, 100, 60, 255), 10)
    # shelf with parts
    p.rect(560, 470, 1040, 490, (150, 100, 60, 255))
    p.rect(580, 380, 700, 470, (90, 80, 72, 255), INK, 4, r=10)   # old radio
    p.circ(620, 425, 26, (60, 54, 50, 255))
    p.rect(650, 400, 690, 450, (230, 200, 120, 255), INK, 2)
    p.rect(730, 404, 820, 470, (200, 160, 110, 255), INK, 3)    # box
    p.rect(850, 420, 900, 470, (110, 170, 120, 255), INK, 3)
    p.line([(920, 470), (940, 410), (990, 440), (1010, 400)], (60, 60, 70, 255), 7)   # cables
    # cork board (Bug Board)
    corkboard(p, 600, 600, 1000, 880)
    note(p, 630, 640, 140, 110, (190, 230, 255, 255))
    note(p, 830, 630, 130, 100, (255, 210, 220, 255), tilt=6)
    note(p, 700, 770, 120, 90, (210, 250, 200, 255), tilt=-4)
    # desk
    p.rect(110, 1160, 1010, 1200, (160, 104, 60, 255), INK, 5, r=6)
    p.rect(140, 1200, 180, 1560, (140, 90, 50, 255), INK, 4)
    p.rect(940, 1200, 980, 1560, (140, 90, 50, 255), INK, 4)
    p.rect(180, 1200, 940, 1260, (150, 96, 56, 255), INK, 4)
    scr = crt(p, 290, 830, 330, 280)
    cabinet(p, 660, 900, 150, 260)
    keyboard(p, 320, 1172, 280, 44)
    router(p, 200, 1160)
    p.rect(860, 1140, 960, 1160, (240, 240, 236, 255), INK, 3)   # homework
    p.rect(864, 1120, 956, 1140, (240, 240, 236, 255), INK, 3)
    return dict(bg=p.done(), fg=None, screen=scr, desk_y=1160, cabinet=(660, 900, 810, 1160), keyboard=(320, 1172, 600, 1216))


def make_board():
    p = Pen(W, H)
    _wall(p, 0, H, (246, 228, 176, 255), (240, 220, 164, 255))
    corkboard(p, 60, 330, 1020, 1500)
    note(p, 120, 1180, 220, 180, (190, 230, 255, 255), tilt=8)
    note(p, 780, 420, 200, 160, (255, 210, 220, 255), tilt=-6)
    return dict(bg=p.done(), fg=None, page=(150, 480, 760, 1060))


def bug_page(ticked=False):
    """Kabir's Bug Book page, 620x600."""
    p = Pen(620, 600)
    p.rect(6, 6, 614, 594, (252, 252, 246, 255), (160, 150, 130, 255), 3)
    for y in range(120, 590, 52):
        p.line([(20, y), (600, y)], (170, 200, 235, 255), 2)
    p.line([(80, 10), (80, 590)], (240, 150, 150, 255), 3)
    p.circ(310, 32, 14, (230, 60, 60, 255), INK, 3)
    p.text(320, 92, 'BUG #1', F('kalam', 64), (40, 60, 140, 255))
    p.text(110, 190, 'Is a computer', F('kalam', 56), (40, 40, 60, 255), anchor='lm')
    p.text(110, 262, 'clever?', F('kalam', 56), (40, 40, 60, 255), anchor='lm')
    p.text(110, 360, 'Or is it just', F('kalam', 56), (40, 40, 60, 255), anchor='lm')
    p.text(110, 432, 'FAST?', F('kalam', 64), (200, 50, 60, 255), anchor='lm')
    if ticked:
        p.line([(380, 500), (430, 560), (560, 400)], (40, 170, 80, 255), 18)
    return p.done()


def make_screen():
    p = Pen(W, H)
    p.rect(0, 0, W, H, (60, 50, 46, 255))
    p.rect(40, 360, 1040, 1480, CRT, INK, 8, r=60)
    p.rect(110, 430, 970, 1300, SCREEN, INK, 6, r=40)
    p.rect(110 + 20, 430 + 20, 970 - 20, 1300 - 20, (20, 44, 66, 255), r=30)
    p.rect(800, 1360, 960, 1420, CRT_D, INK, 4, r=10)
    p.circ(170, 1390, 14, (80, 220, 110, 255))
    return dict(bg=p.done(), fg=None, screen=(130, 450, 950, 1280))


def make_city():
    p = Pen(W, H)
    # night sky inside the computer, with a grid
    for y in range(0, 1300, 10):
        t = y / 1300
        p.rect(0, y, W, y + 10, (int(12 + 20 * t), int(20 + 26 * t), int(52 + 40 * t), 255))
    rnd = random.Random(5)
    for _ in range(80):
        p.circ(rnd.uniform(0, W), rnd.uniform(0, 700), rnd.uniform(1.5, 3.5), (150, 220, 255, 160))
    # circuit-board ground
    p.rect(0, 1280, W, H, (16, 70, 52, 255))
    for i in range(14):
        y = 1310 + i * 46
        x = rnd.uniform(-100, 300)
        p.line([(x, y), (x + 300, y), (x + 340, y + 40), (x + 900, y + 40)], (60, 170, 110, 255), 5)
        p.circ(x + 900, y + 40, 8, (230, 200, 90, 255))
    # glowing roads
    p.line([(40, 1290), (1040, 1290)], (80, 240, 255, 255), 8)
    # STORAGE warehouse (far back, right)
    p.rect(760, 640, 1010, 780, (60, 70, 120, 255), (140, 200, 255, 255), 5, r=8)
    p.poly([(750, 640), (885, 580), (1020, 640)], (80, 90, 150, 255), (140, 200, 255, 255), 5)
    for i in range(3):
        p.rect(790 + i * 70, 690, 840 + i * 70, 780, (40, 50, 90, 255), (140, 200, 255, 255), 3)
    p.text(885, 820, 'STORAGE', F('fredoka', 40), (150, 210, 255, 255))
    # INPUT gate (left)
    p.rect(70, 960, 110, 1290, (60, 120, 200, 255), INK, 4)
    p.rect(270, 960, 310, 1290, (60, 120, 200, 255), INK, 4)
    p.rect(50, 900, 330, 980, (40, 90, 170, 255), (120, 220, 255, 255), 6, r=14)
    p.text(190, 942, 'INPUT', F('fredoka', 54), (255, 255, 255, 255))
    p.poly([(140, 1120), (230, 1120), (230, 1090), (270, 1150), (230, 1210), (230, 1180), (140, 1180)], (90, 220, 255, 140))
    # PROCESSOR tower (middle)
    p.rect(380, 640, 700, 1290, (40, 48, 90, 255), (120, 220, 255, 255), 6, r=10)
    p.rect(420, 700, 660, 900, (70, 80, 120, 255), INK, 4, r=10)
    for i in range(6):
        p.line([(410, 716 + i * 32), (380, 716 + i * 32)], (200, 200, 210, 255), 5)
        p.line([(670, 716 + i * 32), (700, 716 + i * 32)], (200, 200, 210, 255), 5)
    p.text(540, 800, 'CPU', F('fredoka', 70), (180, 240, 255, 255))
    for r in range(7):
        for c in range(5):
            p.rect(410 + c * 58, 930 + r * 46, 450 + c * 58, 958 + r * 46, (255, 220, 120, 255) if (r + c) % 3 else (90, 110, 150, 255))
    p.rect(330, 560, 750, 630, (40, 90, 170, 255), (120, 220, 255, 255), 6, r=14)
    p.text(540, 596, 'PROCESSOR', F('fredoka', 50), (255, 255, 255, 255))
    # OUTPUT gate (right)
    p.rect(760, 960, 800, 1290, (200, 120, 60, 255), INK, 4)
    p.rect(900, 960, 940, 1290, (200, 120, 60, 255), INK, 4)
    p.rect(730, 900, 960, 980, (170, 90, 40, 255), (255, 200, 120, 255), 6, r=14)
    p.text(845, 942, 'OUTPUT', F('fredoka', 48), (255, 255, 255, 255))
    return dict(bg=p.done(), fg=None, input=(190, 1150), cpu=(540, 1060), output=(850, 1150), labels=dict(input=(50, 900, 330, 980), cpu=(330, 560, 750, 630), output=(730, 900, 960, 980), storage=(750, 580, 1020, 840)))


def make_counter():
    p = Pen(W, H)
    _wall(p, 0, H, (210, 232, 228, 255), (200, 224, 220, 255))
    # sign
    p.rect(150, 300, 930, 430, (40, 60, 110, 255), (250, 200, 80, 255), 8, r=20)
    p.text(540, 368, 'FIX-IT POINT', F('baloo', 86), (255, 220, 90, 255))
    # shelves with phones and gadgets
    for y in (560, 760):
        p.rect(60, y, 600, y + 18, (150, 100, 60, 255))
    rnd = random.Random(9)
    for i, y in enumerate((560, 760)):
        x = 80
        while x < 560:
            kind = rnd.randrange(3)
            if kind == 0:
                p.rect(x, y - 110, x + 56, y, (50, 54, 64, 255), INK, 3, r=8); p.rect(x + 6, y - 102, x + 50, y - 20, (110, 170, 210, 255), r=4); x += 76
            elif kind == 1:
                p.rect(x, y - 70, x + 100, y, (200, 120, 70, 255), INK, 3, r=8); p.circ(x + 30, y - 35, 20, (80, 60, 50, 255)); x += 120
            else:
                p.line([(x, y - 10), (x + 20, y - 80), (x + 60, y - 40), (x + 80, y - 90)], (60, 60, 70, 255), 6); x += 100
    # window to the street with the chai stall and its TV
    p.rect(660, 500, 1010, 860, (230, 200, 150, 255), (150, 100, 60, 255), 14, r=6)
    p.rect(676, 516, 994, 844, (170, 210, 240, 255))
    p.rect(676, 700, 994, 844, (190, 170, 140, 255))
    p.rect(700, 640, 980, 700, (220, 70, 60, 255))     # stall awning
    for x in range(700, 980, 40):
        p.rect(x, 640, x + 20, 700, (250, 240, 230, 255))
    p.rect(760, 560, 900, 640, (40, 40, 46, 255), INK, 3, r=6)   # TV at the chai stall
    p.rect(770, 570, 890, 630, (120, 200, 160, 255), r=4)
    p.rect(720, 720, 960, 760, (150, 100, 60, 255))
    p.rect(800, 740, 840, 800, (240, 240, 230, 255), INK, 2)     # kettle-ish
    # counter (foreground, drawn over the people standing behind it)
    q = Pen(W, H)
    q.rect(0, 1250, W, H, (170, 110, 64, 255), INK, 6)
    q.rect(0, 1230, W, 1270, (196, 136, 84, 255), INK, 6, r=6)
    for x in range(60, W, 160):
        q.rect(x, 1310, x + 120, 1880, (158, 100, 58, 255), (140, 88, 50, 255), 4, r=10)
    scr = crt(q, 60, 1010, 250, 210)          # small monitor on the counter (Pixel's screen)
    q.rect(380, 1180, 520, 1236, (246, 246, 236, 255), INK, 3)    # bill book (open)
    q.line([(450, 1180), (450, 1236)], (180, 180, 170, 255), 3)
    q.rect(560, 1170, 640, 1234, (60, 64, 72, 255), INK, 3, r=6)   # calculator
    q.rect(570, 1178, 630, 1196, (170, 210, 170, 255), r=3)
    q.rect(760, 1150, 900, 1234, (220, 224, 230, 255), INK, 3, r=10)   # billing machine
    q.rect(790, 1120, 870, 1152, (250, 250, 250, 255), INK, 2)
    q.rect(780, 1170, 880, 1196, (90, 160, 210, 255), r=4)
    q.rect(940, 1180, 990, 1234, (40, 40, 46, 255), INK, 3, r=8)     # Chacha's phone
    q.rect(946, 1186, 984, 1226, (120, 190, 240, 255), r=4)
    return dict(bg=p.done(), fg=q.done(), screen=scr, billbook=(380, 1180, 520, 1236),
                phone=(965, 1170), billing=(830, 1120), tv=(830, 560))


def make_words():
    p = Pen(W, H)
    p.rect(0, 0, W, H, (14, 22, 44, 255))
    for x in range(0, W, 40):
        p.line([(x, 0), (x, H)], (24, 36, 66, 255), 2)
    for y in range(0, H, 40):
        p.line([(0, y), (W, y)], (24, 36, 66, 255), 2)
    return dict(bg=p.done(), fg=None)


def make_title():
    p = Pen(W, H)
    for y in range(0, H, 8):
        t = y / H
        p.rect(0, y, W, y + 8, (int(20 + 30 * t), int(30 + 20 * t), int(80 + 40 * t), 255))
    rnd = random.Random(11)
    for i in range(18):
        y = rnd.uniform(0, H)
        x = rnd.uniform(-200, 600)
        p.line([(x, y), (x + 260, y), (x + 300, y + 40), (x + 700, y + 40)], (60, 110, 190, 160), 5)
        p.circ(x + 700, y + 40, 9, (255, 210, 90, 200))
    return dict(bg=p.done(), fg=None)


def make_source():
    p = Pen(W, H)
    _wall(p, 0, H, (246, 228, 176, 255), (240, 220, 164, 255))
    corkboard(p, 60, 300, 1020, 1520)
    return dict(bg=p.done(), fg=None)


SETS = {'room': make_room, 'board': make_board, 'screen': make_screen, 'city': make_city, 'counter': make_counter,
        'words': make_words, 'title': make_title, 'source': make_source}


@functools.lru_cache(maxsize=None)
def get_set(name):
    return SETS[name]()
