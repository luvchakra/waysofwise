"""The real world (Fix-It Point in the bazaar), drawn in the series' usual round, soft style.

Kabir, Chutki, Mausa-ji, Rafiq Chacha and Billo are ordinary here; only Blockpur is blocky.
Uses the Ways of Computers art kit in ../framework/comp/art.py.
"""
import os, sys, functools, math
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'framework'))
from comp import art as A  # noqa: E402

INK = A.INK
SCANNER = (812, 1096, 1000, 1160)   # flatbed scanner on the right end of the desk


@functools.lru_cache(maxsize=None)
def info(name):
    if name == 'board':
        s = A.get_set('board')
        return dict(bg=s['bg'], screen=None, page=s['page'], slot='top')
    s = A.get_set('room')
    bg = s['bg'].copy()
    d = ImageDraw.Draw(bg)
    x0, y0, x1, y1 = SCANNER
    d.rounded_rectangle([x0, y0 + 14, x1, y1], 10, fill=(214, 204, 178, 255), outline=INK, width=5)
    d.rounded_rectangle([x0 + 6, y0, x1 - 6, y0 + 22], 8, fill=(232, 224, 200, 255), outline=INK, width=5)
    d.rectangle([x0 + 20, y0 + 34, x1 - 20, y0 + 44], fill=(120, 130, 140, 255))
    d.ellipse([x1 - 34, y1 - 26, x1 - 20, y1 - 12], fill=(90, 200, 110, 255))
    return dict(bg=bg, screen=s['screen'], desk_y=s['desk_y'], slot='upper_mid')


def char(who, mouth, look, speaking, blinkk, k, wide=False):
    m_ = 2 if mouth > 0.55 else 1 if mouth > 0.18 else 0
    e_ = 'x' if blinkk else 'w' if wide else ('l' if look < 0 else 'r' if look > 0 else 'c')
    return A.draw_char(who, e_, m_, 1 if speaking else 0, round(k, 2))


def pixelate(im, amount):
    """amount 0..1: the character breaks up into ever bigger squares."""
    if amount <= 0:
        return im
    b = max(2, int(2 + amount * 26))
    w, h = im.size
    small = im.resize((max(1, w // b), max(1, h // b)), Image.NEAREST)
    out = small.resize((w, h), Image.NEAREST)
    if amount < 0.25:   # first a flicker between the two
        return Image.blend(im, out, amount / 0.25)
    return out


def scan_light(img, p):
    """A green scanner beam sweeping right to left across the whole room, p 0..1."""
    W_, H_ = img.size
    ov = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    bx = W_ + 120 - p * (W_ + 240)
    d.rectangle([bx - 70, 0, bx + 70, H_], fill=(120, 255, 150, 70))
    d.rectangle([bx - 14, 0, bx + 14, H_], fill=(200, 255, 210, 190))
    for y in range(0, H_, 24):
        d.line([(bx - 70, y), (bx + 70, y)], fill=(255, 255, 255, 60), width=3)
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(6)))


def lying(im, who):
    r = im.rotate(90 if who == 'kabir' else -90, expand=True, resample=Image.BICUBIC)
    return r, (r.width / 2, r.height - 8)
