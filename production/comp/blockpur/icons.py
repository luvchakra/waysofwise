"""Pixel-art props for Blockpur: every icon is drawn on a tiny 24 x 24 grid and blown up without smoothing, so it looks
like it was built from blocks. get(name, size) returns an RGBA image; add an icon by adding a function to ICONS.
"""
import functools
from PIL import Image, ImageDraw, ImageChops

N = 24
K, W_, R, O, Y = (40, 32, 48), (250, 250, 245), (217, 72, 59), (243, 154, 46), (250, 210, 70)
G, GD, B, BL = (95, 185, 85), (50, 130, 60), (61, 111, 214), (130, 210, 250)
P, PK, BR, TN = (141, 91, 214), (239, 127, 176), (120, 78, 42), (214, 163, 92)
S, SL, T, GO = (130, 136, 150), (205, 210, 220), (43, 179, 163), (233, 185, 73)


def r(d, x0, y0, x1, y1, c):
    d.rectangle([x0, y0, x1, y1], fill=c + (255,))


def e(d, x0, y0, x1, y1, c):
    d.ellipse([x0, y0, x1, y1], fill=c + (255,))


def g(d, pts, c):
    d.polygon(pts, fill=c + (255,))


def ln(d, pts, c, w=1):
    d.line(pts, fill=c + (255,), width=w)


def mango(d, c, c2):
    e(d, 4, 6, 19, 21, c); e(d, 8, 4, 20, 17, c); e(d, 6, 8, 10, 13, c2)
    r(d, 13, 2, 14, 5, BR); g(d, [(15, 3), (21, 1), (19, 5)], GD)


def parcel(d):
    r(d, 3, 6, 20, 21, TN); r(d, 3, 6, 20, 8, (190, 138, 70)); r(d, 10, 6, 13, 21, (240, 215, 160))


def lock(d, c=GO):
    d.arc([6, 2, 17, 16], 180, 360, fill=S + (255,), width=3); r(d, 6, 8, 8, 11, S); r(d, 15, 8, 17, 11, S)
    r(d, 4, 11, 19, 21, c); r(d, 11, 14, 12, 18, K)


def key(d):
    e(d, 2, 7, 11, 16, GO); e(d, 5, 10, 8, 13, K); r(d, 11, 10, 21, 12, GO); r(d, 17, 12, 18, 16, GO); r(d, 20, 12, 21, 15, GO)


def goldblock(d):
    r(d, 3, 7, 17, 21, GO); g(d, [(3, 7), (7, 3), (21, 3), (17, 7)], (255, 230, 130)); g(d, [(17, 7), (21, 3), (21, 17), (17, 21)], (190, 140, 40))
    r(d, 6, 10, 9, 13, (255, 240, 180)); r(d, 12, 15, 13, 16, (255, 240, 180))


def broom(d):
    ln(d, [(20, 2), (10, 13)], BR, 2); g(d, [(9, 11), (13, 15), (8, 22), (1, 16)], Y); ln(d, [(8, 13), (12, 16)], R, 2)
    ln(d, [(9, 15), (5, 20)], O); ln(d, [(7, 14), (3, 18)], O)


def moustache(d):
    g(d, [(12, 10), (6, 8), (1, 11), (0, 8), (0, 14), (6, 16), (12, 13)], K); g(d, [(11, 10), (17, 8), (22, 11), (23, 8), (23, 14), (17, 16), (11, 13)], K)


def sock(d):
    g(d, [(7, 2), (15, 2), (15, 13), (20, 17), (18, 21), (10, 20), (7, 15)], W_); r(d, 7, 2, 15, 4, R); r(d, 7, 7, 15, 8, B)
    g(d, [(16, 14), (20, 17), (18, 21), (15, 20)], R)


def laddoo(d):
    e(d, 3, 4, 21, 21, (226, 134, 28)); e(d, 4, 4, 18, 17, (250, 172, 52))
    for x, y in ((8, 7), (13, 6), (16, 10), (10, 12), (14, 15), (6, 12), (18, 14), (11, 18)):
        r(d, x, y, x + 1, y, (255, 218, 128))
    r(d, 11, 9, 13, 9, (96, 160, 62))


def ball(d):
    e(d, 4, 4, 19, 19, R); d.arc([0, 2, 13, 21], 290, 70, fill=W_ + (255,)); e(d, 7, 6, 10, 9, (245, 140, 120))


def stumps(d, down=False):
    if down:
        ln(d, [(3, 21), (1, 9)], TN, 2); ln(d, [(11, 21), (16, 9)], TN, 2); ln(d, [(17, 21), (22, 13)], TN, 2); r(d, 5, 3, 9, 4, BR); r(d, 13, 1, 17, 2, BR)
    else:
        for x in (4, 11, 18):
            r(d, x, 6, x + 1, 22, TN)
        r(d, 3, 4, 20, 5, BR)


def tick(d):
    ln(d, [(3, 13), (9, 19), (21, 5)], (60, 190, 90), 4)


def cross(d):
    ln(d, [(4, 4), (19, 19)], (225, 60, 60), 4); ln(d, [(19, 4), (4, 19)], (225, 60, 60), 4)


def heart(d, c=(235, 75, 110)):
    e(d, 2, 4, 12, 14, c); e(d, 11, 4, 21, 14, c); g(d, [(2, 11), (21, 11), (12, 21), (11, 21)], c); e(d, 5, 6, 8, 9, (255, 190, 205))


def star(d):
    g(d, [(12, 1), (15, 8), (23, 9), (17, 14), (19, 22), (12, 18), (5, 22), (7, 14), (1, 9), (9, 8)], Y)


def note(d):
    e(d, 3, 15, 10, 21, P); r(d, 9, 4, 10, 18, P); g(d, [(9, 3), (20, 6), (20, 10), (9, 7)], P)


def phone(d, scr=BL):
    r(d, 6, 1, 17, 22, K); r(d, 7, 4, 16, 18, scr); r(d, 11, 20, 12, 20, SL)


def laptop(d):
    r(d, 4, 4, 19, 15, K); r(d, 5, 5, 18, 14, BL); g(d, [(4, 16), (19, 16), (23, 21), (0, 21)], SL); r(d, 9, 19, 14, 20, S)


def cup(d):
    r(d, 5, 9, 16, 20, W_); d.arc([14, 10, 21, 17], 270, 90, fill=W_ + (255,), width=2); r(d, 6, 9, 15, 11, (176, 112, 60))
    r(d, 7, 14, 14, 15, R); ln(d, [(8, 6), (9, 3)], SL); ln(d, [(13, 6), (14, 3)], SL)


def kettle(d):
    e(d, 5, 7, 19, 21, S); r(d, 6, 18, 18, 21, S); g(d, [(6, 11), (0, 8), (1, 6), (8, 9)], S); d.arc([4, 0, 20, 16], 190, 350, fill=BR + (255,), width=1)
    r(d, 11, 6, 13, 7, K); e(d, 8, 10, 11, 13, SL)


def mop(d):
    ln(d, [(17, 1), (10, 13)], BR, 2); g(d, [(6, 12), (14, 15), (15, 22), (2, 21)], SL)
    for x in (4, 7, 10, 13):
        ln(d, [(x + 2, 15), (x, 21)], S)


def scrap(d):
    g(d, [(3, 4), (20, 2), (21, 20), (14, 18), (5, 21)], (255, 248, 215)); [ln(d, [(6, y), (17, y - 1)], S) for y in (8, 12, 16)]


def onion(d):
    e(d, 4, 7, 19, 21, (190, 80, 130)); g(d, [(9, 8), (12, 2), (14, 8)], (225, 170, 150)); d.arc([7, 7, 16, 21], 90, 270, fill=(230, 150, 190, 255)); ln(d, [(11, 21), (11, 22)], BR)


def candle(d):
    r(d, 9, 9, 14, 21, W_); r(d, 9, 13, 14, 14, PK); r(d, 9, 18, 14, 19, PK); g(d, [(11, 1), (14, 6), (11, 8), (9, 6)], O); r(d, 11, 5, 12, 7, Y)


def ghee(d):
    r(d, 5, 6, 18, 21, Y); r(d, 4, 3, 19, 6, B); r(d, 7, 10, 16, 17, W_); e(d, 9, 11, 14, 16, O)


def sugar(d):
    g(d, [(6, 6), (17, 6), (20, 21), (3, 21)], (235, 225, 205)); r(d, 7, 3, 16, 5, (235, 225, 205)); ln(d, [(6, 6), (17, 6)], R, 2); r(d, 8, 12, 11, 15, W_); r(d, 12, 13, 15, 16, W_)


def jalebi(d):
    d.ellipse([2, 3, 21, 21], outline=O + (255,), width=3); d.ellipse([7, 7, 17, 17], outline=O + (255,), width=3); e(d, 11, 11, 13, 13, Y); ln(d, [(17, 12), (20, 12)], O, 3)


def plate(d):
    e(d, 1, 7, 22, 18, SL); e(d, 5, 9, 18, 15, S); e(d, 7, 10, 16, 14, SL)


def book(d, wet=False):
    c = (90, 120, 200) if wet else R
    r(d, 4, 3, 19, 21, c); r(d, 4, 3, 6, 21, (150, 40, 40) if not wet else (60, 80, 160)); r(d, 9, 7, 16, 11, W_)
    if wet:
        [e(d, x, y, x + 2, y + 3, BL) for x, y in ((9, 15), (14, 17), (16, 13), (1, 20), (20, 19))]


def wire(d):
    d.arc([2, 4, 14, 18], 90, 330, fill=R + (255,), width=2); d.arc([9, 6, 21, 20], 270, 150, fill=R + (255,), width=2); r(d, 1, 17, 7, 19, GO); r(d, 17, 3, 21, 5, GO)


def radio(d):
    r(d, 2, 8, 21, 21, BR); e(d, 4, 11, 11, 18, K); r(d, 13, 11, 19, 13, Y); r(d, 14, 16, 15, 17, GO); r(d, 17, 16, 18, 17, GO); ln(d, [(4, 8), (1, 1)], S)


def tv(d):
    r(d, 2, 6, 21, 19, K); r(d, 4, 8, 16, 17, BL); r(d, 18, 9, 19, 10, R); r(d, 18, 12, 19, 13, Y); ln(d, [(11, 6), (6, 1)], S); ln(d, [(12, 6), (17, 1)], S); r(d, 5, 20, 7, 21, K); r(d, 16, 20, 18, 21, K)


def fan(d):
    e(d, 3, 1, 20, 18, SL); g(d, [(11, 9), (6, 3), (13, 3)], B); g(d, [(12, 9), (19, 9), (16, 15)], B); g(d, [(11, 10), (8, 16), (4, 10)], B); e(d, 10, 8, 13, 11, K); r(d, 11, 18, 12, 21, S); r(d, 7, 21, 16, 22, S)


def coin(d):
    e(d, 3, 3, 20, 20, GO); e(d, 5, 5, 18, 18, Y); r(d, 9, 8, 14, 9, BR); r(d, 9, 11, 14, 12, BR); ln(d, [(10, 12), (14, 17)], BR)


def hook(d):
    d.arc([6, 9, 17, 21], 0, 200, fill=S + (255,), width=3); r(d, 15, 4, 17, 15, S); e(d, 14, 1, 18, 5, S); g(d, [(5, 14), (9, 10), (9, 15)], S)


def gift(d):
    r(d, 3, 9, 20, 21, R); r(d, 2, 6, 21, 10, (240, 100, 90)); r(d, 10, 6, 13, 21, Y); e(d, 5, 1, 11, 7, Y); e(d, 12, 1, 18, 7, Y)


def foot(d):
    e(d, 7, 9, 16, 22, (95, 110, 170)); [e(d, x, y, x + 3, y + 3, (95, 110, 170)) for x, y in ((3, 7), (6, 4), (10, 2), (14, 3), (17, 6))]


def chest(d):
    r(d, 2, 10, 21, 21, BR); r(d, 2, 4, 21, 9, (150, 100, 55)); r(d, 2, 9, 21, 10, GO); r(d, 10, 8, 13, 14, GO); r(d, 4, 4, 5, 21, GO); r(d, 18, 4, 19, 21, GO)


def torch(d):
    g(d, [(3, 13), (14, 9), (14, 17), (3, 16)], K); g(d, [(14, 7), (18, 6), (18, 20), (14, 19)], S); g(d, [(19, 6), (23, 3), (23, 22), (19, 20)], Y)


def samosa(d):
    g(d, [(12, 2), (22, 19), (2, 19)], TN); ln(d, [(12, 4), (12, 18)], (180, 125, 60)); ln(d, [(3, 19), (21, 19)], (180, 125, 60), 2)


def tape(d):
    e(d, 1, 5, 14, 18, Y); e(d, 5, 9, 10, 14, K); r(d, 8, 16, 23, 19, Y); [r(d, x, 16, x, 17, K) for x in (12, 15, 18, 21)]


def cap(d):
    e(d, 4, 5, 19, 19, B); r(d, 0, 13, 23, 23, (0, 0, 0)); r(d, 3, 12, 23, 14, B)


def eye(d):
    e(d, 1, 6, 22, 18, W_); e(d, 8, 7, 16, 17, B); e(d, 11, 9, 14, 14, K)


def onlylist(d):
    r(d, 4, 2, 19, 22, (255, 248, 215)); [(r(d, 6, y, 8, y + 1, T), r(d, 10, y, 17, y + 1, S)) for y in (6, 10, 14, 18)]


def gear(d):
    [r(d, *q, S) for q in ((10, 1, 13, 22), (1, 10, 22, 13))]; g(d, [(4, 6), (6, 4), (20, 18), (18, 20)], S); g(d, [(18, 4), (20, 6), (6, 20), (4, 18)], S)
    e(d, 5, 5, 18, 18, S); e(d, 9, 9, 14, 14, W_)


def bulb(d, on=True):
    e(d, 4, 1, 19, 16, Y if on else (90, 92, 115)); r(d, 8, 15, 15, 18, S); r(d, 9, 19, 14, 21, K)
    if on:
        e(d, 7, 4, 12, 9, (255, 250, 210))


def worm(d):
    [e(d, x, y, x + 6, y + 6, G) for x, y in ((1, 14), (5, 11), (9, 13), (13, 10), (16, 7))]; r(d, 18, 9, 19, 10, K)


def horse(d):
    r(d, 5, 10, 17, 15, BR); r(d, 15, 3, 19, 12, BR); r(d, 19, 4, 22, 7, BR); r(d, 5, 15, 7, 20, BR); r(d, 15, 15, 17, 20, BR); r(d, 13, 3, 15, 9, K); r(d, 3, 10, 4, 15, K); r(d, 19, 5, 19, 5, W_)
    e(d, 3, 18, 8, 23, S); e(d, 14, 18, 19, 23, S)


def virus(d):
    [ln(d, q, P, 2) for q in ([(12, 1), (12, 22)], [(1, 12), (22, 12)], [(4, 4), (19, 19)], [(19, 4), (4, 19)])]; e(d, 5, 5, 18, 18, P); r(d, 8, 9, 10, 12, W_); r(d, 13, 9, 15, 12, W_); r(d, 9, 11, 9, 12, K); r(d, 14, 11, 14, 12, K); r(d, 9, 15, 14, 15, K)


def laugh(d):
    e(d, 2, 2, 21, 21, Y); ln(d, [(5, 10), (7, 8), (9, 10)], K); ln(d, [(14, 10), (16, 8), (18, 10)], K); d.chord([6, 9, 17, 19], 0, 180, fill=K + (255,)); e(d, 2, 11, 5, 15, BL); e(d, 18, 11, 21, 15, BL)


def peacock(d):
    for k, (x, y) in enumerate(((1, 6), (3, 2), (8, 0), (13, 0), (17, 3), (19, 7), (6, 5), (13, 5))):
        e(d, x, y, x + 5, y + 6, T if k % 2 else G); e(d, x + 1, y + 1, x + 3, y + 4, B); r(d, x + 2, y + 2, x + 2, y + 2, Y)
    e(d, 8, 11, 16, 21, B); r(d, 10, 6, 13, 14, B); e(d, 9, 4, 14, 9, B); r(d, 11, 6, 11, 6, W_); g(d, [(9, 7), (6, 8), (9, 9)], O); r(d, 11, 21, 11, 23, O); r(d, 14, 21, 14, 23, O)


def camera_(d):
    r(d, 2, 7, 21, 19, K); r(d, 8, 4, 15, 7, K); e(d, 7, 8, 16, 17, SL); e(d, 9, 10, 14, 15, B); r(d, 18, 9, 19, 10, Y)


def homework(d):
    r(d, 4, 2, 19, 22, W_); [r(d, 6, y, 17, y, BL) for y in (7, 11, 15, 19)]; r(d, 4, 2, 5, 22, R)


def drop(d):
    g(d, [(12, 2), (19, 14), (5, 14)], BL); e(d, 5, 9, 19, 22, BL); e(d, 8, 13, 10, 17, W_)


def chaidrop(d):
    c = (196, 122, 58)
    g(d, [(12, 2), (19, 14), (5, 14)], c); e(d, 5, 9, 19, 22, c); e(d, 8, 13, 10, 17, W_)


def cloud(d):
    e(d, 1, 9, 10, 19, SL); e(d, 6, 4, 17, 17, SL); e(d, 13, 8, 22, 19, SL); r(d, 5, 13, 18, 19, SL)


def house(d):
    r(d, 4, 11, 19, 21, (250, 215, 150)); g(d, [(12, 1), (23, 11), (0, 11)], R); r(d, 10, 14, 13, 21, BR)


def snake(d):
    ln(d, [(2, 20), (8, 16), (4, 11), (12, 8), (18, 12)], G, 4); e(d, 14, 3, 22, 11, G); r(d, 18, 6, 19, 7, K); ln(d, [(22, 8), (23, 9)], R)


ICONS = {
    'mango': lambda d: mango(d, (252, 178, 50), (255, 225, 140)), 'rawmango': lambda d: mango(d, (120, 185, 75), (185, 225, 130)),
    'parcel': parcel, 'lock': lock, 'key': key, 'goldblock': goldblock, 'broom': broom, 'moustache': moustache, 'sock': sock,
    'laddoo': laddoo, 'ball': ball, 'stumps': stumps, 'stumps_down': lambda d: stumps(d, True), 'tick': tick, 'cross': cross, 'heart': heart,
    'star': star, 'note': note, 'phone': phone, 'laptop': laptop, 'cup': cup, 'kettle': kettle, 'mop': mop, 'scrap': scrap,
    'onion': onion, 'candle': candle, 'ghee': ghee, 'sugar': sugar, 'jalebi': jalebi, 'plate': plate, 'book': book,
    'wetbook': lambda d: book(d, True), 'wire': wire, 'radio': radio, 'tv': tv, 'fan': fan, 'coin': coin, 'hook': hook,
    'gift': gift, 'foot': foot, 'chest': chest, 'torch': torch, 'samosa': samosa, 'tape': tape, 'eye': eye, 'list': onlylist,
    'gear': gear, 'bulb': bulb, 'bulb_off': lambda d: bulb(d, False), 'worm': worm, 'horse': horse, 'virus': virus,
    'laugh': laugh, 'peacock': peacock, 'camera': camera_, 'homework': homework, 'drop': drop, 'chaidrop': chaidrop, 'cloud': cloud, 'house': house,
    'snake': snake,
}


@functools.lru_cache(maxsize=None)
def tiny(name):
    im = Image.new('RGBA', (N, N), (0, 0, 0, 0))
    ICONS[name](ImageDraw.Draw(im))
    a = Image.new('L', (N + 2, N + 2), 0)
    a.paste(im.getchannel('A'), (1, 1))
    edge = a
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):      # a dark one-pixel outline
        edge = ImageChops.lighter(edge, ImageChops.offset(a, dx, dy))
    out = Image.new('RGBA', (N + 2, N + 2), K + (255,))
    out.putalpha(edge)
    out.paste(im, (1, 1), im)
    return out


@functools.lru_cache(maxsize=512)
def get(name, size=160):
    return tiny(name).resize((int(size), int(size)), Image.NEAREST)


if __name__ == '__main__':
    import sys
    names = list(ICONS)
    sh = Image.new('RGB', (12 * 140, -(-len(names) // 12) * 160), (120, 190, 120))
    d = ImageDraw.Draw(sh)
    for i, n in enumerate(names):
        im = get(n, 130)
        sh.paste(im, (i % 12 * 140 + 5, i // 12 * 160 + 5), im)
        d.text((i % 12 * 140 + 10, i // 12 * 160 + 140), n, fill=(0, 0, 0))
    sh.save(sys.argv[1])
