"""Props, gags and sounds for The Ways of Computers S1 E4 "Ye Button Kya Karta Hai?" (story_cmp04.py).

render.py loads this as ep.hook and sets X = the render module. Every shot is told apart by its first line id.
Shared helpers come from ep_cmp02.py (note, pull_frame) and ep_cmp03.py (Pixel on the screen).
"""
import math, random, functools
from PIL import Image, ImageDraw, ImageFilter
import voxel as v
import sets as S
import ep_cmp02 as E2

X = None   # set by render.Ep
W, H = v.W, v.H
PRINTER = (95, 1330, 300, 1460)      # Rafiq Chacha's all-in-one printer, on a stool at the bottom left (clear of everyone)
SIGN_Y = 792                          # centre line of the picture signs, just above the bazaar doors (door top 1062)
LAB_Y = 640                           # word labels, above the signs and the BUTTON BAZAAR name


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


# ---------------------------------------------------------------- icons (the picture signs)
@functools.lru_cache(maxsize=None)
def icon(kind, size=130, ring=None):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = size
    d.rounded_rectangle([4, 4, s - 4, s - 4], radius=22, fill=(255, 255, 255, 240), outline=ring or (60, 60, 90, 255), width=5)
    ink = (50, 54, 80, 255)
    if kind == 'keyboard':
        d.rounded_rectangle([s * .12, s * .34, s * .88, s * .7], radius=8, fill=(70, 74, 100, 255))
        for r in range(2):
            for c in range(5):
                x = s * (.17 + c * .14)
                y = s * (.39 + r * .12)
                d.rectangle([x, y, x + s * .1, y + s * .08], fill=(240, 240, 250, 255))
        d.rectangle([s * .3, s * .62, s * .7, s * .66], fill=(240, 240, 250, 255))
    elif kind == 'mouse':
        d.rounded_rectangle([s * .32, s * .24, s * .68, s * .82], radius=int(s * .18), fill=(235, 238, 248, 255), outline=ink,
                            width=4)
        d.line([(s * .5, s * .24), (s * .5, s * .46)], fill=ink, width=4)
        d.arc([s * .44, s * .02, s * .74, s * .3], 180, 300, fill=ink, width=4)
    elif kind == 'mic':
        d.rounded_rectangle([s * .4, s * .16, s * .6, s * .56], radius=int(s * .1), fill=(90, 94, 120, 255))
        d.arc([s * .3, s * .3, s * .7, s * .66], 0, 180, fill=ink, width=5)
        d.line([(s * .5, s * .66), (s * .5, s * .82)], fill=ink, width=5)
        d.line([(s * .36, s * .82), (s * .64, s * .82)], fill=ink, width=5)
    elif kind == 'camera':
        d.rounded_rectangle([s * .16, s * .32, s * .84, s * .78], radius=10, fill=(70, 74, 100, 255))
        d.rectangle([s * .36, s * .24, s * .56, s * .34], fill=(70, 74, 100, 255))
        d.ellipse([s * .36, s * .4, s * .64, s * .68], fill=(150, 210, 255, 255), outline=(240, 240, 250, 255), width=4)
    elif kind == 'screen':
        d.rectangle([s * .14, s * .2, s * .86, s * .66], fill=(40, 44, 60, 255))
        d.rectangle([s * .19, s * .25, s * .81, s * .61], fill=(120, 210, 255, 255))
        d.rectangle([s * .44, s * .66, s * .56, s * .76], fill=(40, 44, 60, 255))
        d.rectangle([s * .32, s * .76, s * .68, s * .82], fill=(40, 44, 60, 255))
    elif kind == 'speaker':
        d.polygon([(s * .18, s * .4), (s * .34, s * .4), (s * .54, s * .22), (s * .54, s * .78), (s * .34, s * .6),
                   (s * .18, s * .6)], fill=(70, 74, 100, 255))
        for k in range(2):
            d.arc([s * (.5 - k * .1), s * (.3 - k * .1), s * (.72 + k * .1), s * (.7 + k * .1)], -50, 50, fill=ink, width=5)
    elif kind == 'printer':
        d.rectangle([s * .3, s * .14, s * .7, s * .34], fill=(255, 255, 255, 255), outline=ink, width=3)
        d.rounded_rectangle([s * .14, s * .32, s * .86, s * .66], radius=8, fill=(110, 116, 140, 255))
        d.rectangle([s * .3, s * .58, s * .7, s * .86], fill=(255, 255, 255, 255), outline=ink, width=3)
        for k in range(2):
            d.line([(s * .36, s * (.68 + k * .08)), (s * .64, s * (.68 + k * .08))], fill=(80, 90, 160, 255), width=3)
    elif kind == 'house':
        d.polygon([(s * .5, s * .14), (s * .86, s * .48), (s * .14, s * .48)], fill=(220, 90, 70, 255))
        d.rectangle([s * .24, s * .46, s * .76, s * .84], fill=(250, 210, 140, 255), outline=ink, width=3)
        d.rectangle([s * .44, s * .6, s * .56, s * .84], fill=(120, 80, 50, 255))
    elif kind == 'stop':
        d.rectangle([s * .26, s * .26, s * .74, s * .74], fill=(230, 70, 70, 255), outline=(130, 30, 30, 255), width=4)
    elif kind == 'headphones':
        d.arc([s * .2, s * .16, s * .8, s * .76], 180, 360, fill=ink, width=8)
        d.rounded_rectangle([s * .16, s * .44, s * .32, s * .76], radius=8, fill=(70, 74, 100, 255))
        d.rounded_rectangle([s * .68, s * .44, s * .84, s * .76], radius=8, fill=(70, 74, 100, 255))
    elif kind == 'remote':
        d.rounded_rectangle([s * .36, s * .1, s * .64, s * .9], radius=12, fill=(60, 64, 86, 255))
        d.ellipse([s * .44, s * .16, s * .56, s * .28], fill=(230, 70, 70, 255))
        for r in range(3):
            for c in range(2):
                d.rectangle([s * (.41 + c * .1), s * (.38 + r * .14), s * (.49 + c * .1), s * (.46 + r * .14)],
                            fill=(230, 232, 245, 255))
    elif kind == 'nopaper':
        d.rectangle([s * .3, s * .2, s * .7, s * .8], fill=(255, 252, 235, 255), outline=(160, 140, 110, 255), width=3)
        d.line([(s * .18, s * .82), (s * .82, s * .18)], fill=(230, 70, 70, 255), width=9)
    return im


SIGNS = {'n3': ['keyboard', 'mouse', 'mic', 'camera'],
         'n4': ['screen', 'speaker', 'printer', 'headphones'],
         'n5': ['speaker', 'printer', 'house', 'stop'],
         'n6': ['speaker', 'printer', 'house', 'stop']}


def door_rect(info, i):
    return info['props'][f'door{i}']


def door_mid(info, i):
    x0, y0, x1, y1 = door_rect(info, i)
    return (x0 + x1) / 2, (y0 + y1) / 2


def arrow(img, cx, cy, out, t, col):
    """A little IN (down into the door) or OUT (up out of it) arrow beside a sign."""
    d = ImageDraw.Draw(img)
    bob = 8 * math.sin(t * 5)
    y = cy + bob
    if out:
        d.polygon([(cx - 18, y + 10), (cx + 18, y + 10), (cx, y - 18)], fill=col + (255,))
    else:
        d.polygon([(cx - 18, y - 10), (cx + 18, y - 10), (cx, y + 18)], fill=col + (255,))


def paper(w=70, h=90, rot=0):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w - 1, h - 1], fill=(255, 253, 240, 255), outline=(170, 160, 130, 255), width=2)
    for k in range(4):
        d.line([(8, 16 + k * 16), (w - 8, 16 + k * 16)], fill=(120, 130, 190, 255), width=3)
    return im.rotate(rot, expand=True, resample=Image.BICUBIC)


def paper_rain(img, x0, y0, x1, y1, t, t0, n=14, seed=3, fall=True):
    """Sheets of paper floating down (or piling) inside a box."""
    rng = random.Random(seed)
    for k in range(n):
        st = t0 + rng.uniform(0, 1.6)
        if t < st:
            continue
        p = ((t - st) * rng.uniform(0.35, 0.6)) % 1 if fall else min(1.0, (t - st) * 0.8)
        x = x0 + rng.uniform(0, 1) * (x1 - x0) + 30 * math.sin((t + k) * 2)
        y = y0 + p * (y1 - y0)
        sp = paper(56, 72, int(30 * math.sin(t * 2 + k)))
        img.alpha_composite(sp, (int(x - sp.width / 2), int(y - sp.height / 2)))


def paper_heap(img, cx, base_y, w, h, seed=7):
    rng = random.Random(seed)
    for k in range(int(w * h / 1400)):
        x = cx + rng.uniform(-w / 2, w / 2) * (1 - 0.0)
        yy = base_y - rng.uniform(0, 1) ** 1.6 * h * (1 - abs(x - cx) / (w / 2 + 1)) ** 0.5
        sp = paper(60, 76, rng.randint(-70, 70))
        img.alpha_composite(sp, (int(x - sp.width / 2), int(yy - sp.height / 2)))


def red_button(size, on):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, size * .55, size - 1, size - 1], radius=14, fill=(80, 84, 110, 255), outline=(40, 40, 60, 255),
                        width=4)
    c = (255, 60, 60) if on else (150, 40, 40)
    d.ellipse([size * .18, size * .2, size * .82, size * .8], fill=c + (255,), outline=(90, 20, 20, 255), width=5)
    if on:
        d.ellipse([size * .32, size * .3, size * .5, size * .44], fill=(255, 200, 200, 255))
    return im


# ---------------------------------------------------------------- blocky shots
def back_props(ep, s, t, img, g, info):
    if s['set'] != 'bazaar':
        return
    f = first(s)
    signs = SIGNS.get(f, SIGNS['n3'])
    for i, kind in enumerate(signs):
        cx, _ = door_mid(info, i)
        ring = None
        glow = 0.0
        if f == 'n5' and kind == 'stop' and t >= E(ep, s, 'k6')['t0']:
            glow = 0.6 + 0.4 * math.sin(t * 8)
            ring = (230, 70, 70, 255)
        if f == 'n5' and during(ep, s, 'n5', t):
            n5 = E(ep, s, 'n5')
            k_ = (t - n5['t0']) / max(0.1, n5['t1'] - n5['t0'])
            if kind in ('speaker', 'printer', 'house') and abs(k_ - (0.35 + 0.18 * ['speaker', 'printer', 'house'].index(kind))) < 0.12:
                glow = 0.8
        if f == 'n5' and during(ep, s, 'c5', t) and kind in ('speaker', 'house'):
            glow = 0.6
        if glow:
            gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(gl).ellipse([cx - 100, SIGN_Y - 100, cx + 100, SIGN_Y + 100], fill=(255, 240, 150, int(170 * glow)))
            img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(22)))
        X.paste_center(img, icon(kind, 130, ring), cx, SIGN_Y)
        X.rec('prop', f'sign{i}', (cx - 65, SIGN_Y - 65, cx + 65, SIGN_Y + 65))
        if f == 'n3':
            arrow(img, cx + 86, SIGN_Y, False, t + i, (70, 190, 110))
        if f == 'n4':
            arrow(img, cx + 86, SIGN_Y, True, t + i, (240, 150, 50))


def front_props(ep, s, t, img, g, info):
    if s['set'] != 'bazaar':
        return
    f = first(s)
    if f == 'n3':
        # K A B I R flies in through the keyboard door
        j2 = E(ep, s, 'k4')
        cx, cy = door_mid(info, 0)
        for i, ch in enumerate('KABIR'):
            t0 = j2['t0'] + 0.25 + i * 0.32
            p = (t - t0) / 0.9
            if 0 <= p < 1:
                q = X.ease(p)
                x = 540 + (cx - 540) * q
                y = 1000 + (cy - 1000) * q - 120 * math.sin(q * math.pi)
                X.paste_center(img, X.letter_block(ch, 64), x, y, alpha=1 - 0.6 * max(0, q - 0.7) / 0.3)
        j2_ = E(ep, s, 'j2')
        if j2_['t0'] <= t < j2_['t1'] + 0.4:
            X.pop_in(img, X.label('IN', 64, (255, 255, 255), (60, 170, 100, 240), 'pix', (14, 30), 18), cx, cy - 10, t, j2_['t0'])
        m3 = E(ep, s, 'm3')
        if t >= m3['t0'] + 0.4:
            X.pop_in(img, X.label('INPUT = goes IN', 44, (255, 255, 255), (60, 170, 100, 235), 'fred', (12, 24), 18), 540, LAB_Y,
                     t, m3['t0'] + 0.4)
        return
    if f == 'n4':
        # paper comes OUT of the printer door and piles up during "print, print, print"
        cx, cy = door_mid(info, 2)
        x0, y0, x1, y1 = door_rect(info, 2)
        k5 = E(ep, s, 'k5')
        if t >= k5['t0'] + 0.6:
            paper_rain(img, x0 - 40, y0 + 40, x1 + 40, y1 + 60, t, k5['t0'] + 0.6, n=10, seed=4)
        p3 = E(ep, s, 'p3')
        if t >= p3['t0'] + 0.4:
            X.pop_in(img, X.label('OUTPUT = comes OUT', 44, (255, 255, 255), (230, 130, 40, 235), 'fred', (12, 24), 18),
                     540, LAB_Y, t, p3['t0'] + 0.4)
        return
    if f == 'n5':
        g1, j5 = E(ep, s, 'g1'), E(ep, s, 'j5')
        # the Gadbads hop from door to door, pressing every picture
        if g1['t0'] <= t < j5['t0'] + 0.3:
            for i in range(3):
                dx, dy = door_mid(info, (int((t - g1['t0']) * 1.5) + i) % 4)
                hop = abs(math.sin((t - g1['t0']) * 6 + i)) * 40
                sp_, (ax, ay) = X.sprite('gadbad', 0.5 if (t * 6 + i) % 1 < 0.5 else 0, False, 0.0, 0.0, int(t * 8), 0.6, i)
                img.alpha_composite(sp_, (int(dx - ax + (i - 1) * 40), int(dy + 140 - ay - hop)))
            x0, y0, x1, y1 = door_rect(info, 1)
            paper_rain(img, x0 - 60, y0 + 40, x1 + 60, y1 + 60, t, g1['t0'] + 0.4, n=12, seed=6)
        p4 = E(ep, s, 'p4')
        if p4['t0'] + 0.4 <= t < E(ep, s, 'g1')['t0']:
            X.pop_in(img, X.label('ICONS = picture signs', 42, (255, 255, 255), (70, 110, 200, 235), 'fred', (12, 24), 18),
                     540, LAB_Y, t, p4['t0'] + 0.4)
        c6 = E(ep, s, 'c6')
        if c6['t0'] <= t < c6['t1'] + 0.6:
            X.pop_in(img, X.label('STOP', 60, (255, 255, 255), (220, 60, 60, 240), 'pix', (14, 30), 18), door_mid(info, 3)[0],
                     LAB_Y, t, c6['t0'])
        return
    if f == 'n6':
        n6, m6 = E(ep, s, 'n6'), E(ep, s, 'm6')
        on = t < m6['t0'] + 0.3 and int(t * 3) % 2 == 0
        btn = red_button(170, on or t >= m6['t0'] + 0.3 and int(t * 1.5) % 2 == 0)
        X.paste_center(img, btn, 540, LAB_Y)
        X.rec('prop', 'red_button', (455, LAB_Y - 85, 625, LAB_Y + 85))
        if t >= m6['t0'] + (m6['t1'] - m6['t0']) * 0.45:
            X.pop_in(img, icon('nopaper', 140), 760, LAB_Y - 20, t, m6['t0'] + (m6['t1'] - m6['t0']) * 0.45)
            X.pop_in(img, X.label('no paper!', 36, (255, 255, 255), (60, 64, 90, 235), 'fred', (10, 20), 16), 760, LAB_Y + 85, t,
                     m6['t0'] + (m6['t1'] - m6['t0']) * 0.45)
        c7 = E(ep, s, 'c7')
        if c7['t0'] <= t < c7['t1']:
            X.pop_in(img, X.label('ASK FIRST', 48, (255, 255, 255), (70, 110, 200, 235), 'pix', (12, 26), 18), 320, LAB_Y, t,
                     c7['t0'] + 0.3)
        hm = E(ep, s, 'home')
        if t >= hm['t0']:
            img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * X.ease(X.prog(hm, t))))))
        return


def pose(ep, s, who, t, x, y, bl, arm):
    f = first(s)
    if s['set'] == 'bazaar' and f == 'n3' and who == 'kabir' and during(ep, s, 'k4', t):
        arm = 0.5 + 0.3 * math.sin(t * 14)
    if s['set'] == 'bazaar' and f == 'n5' and who == 'chutki' and during(ep, s, 'c6', t):
        y -= abs(math.sin(t * 10)) * 16
    return x, y, bl, arm


# ---------------------------------------------------------------- the real shop
def draw_printer(img, red_on, busy=False, t=0.0):
    d = ImageDraw.Draw(img)
    INK = (40, 34, 44, 255)
    x0, y0, x1, y1 = PRINTER
    d.rectangle([x0 + 10, y1, x1 - 10, y1 + 18], fill=(150, 100, 60, 255), outline=INK, width=4)                # the stool
    for lx in (x0 + 22, x1 - 40):
        d.rectangle([lx, y1 + 18, lx + 18, y1 + 150], fill=(150, 100, 60, 255), outline=INK, width=4)
    d.rounded_rectangle([x0 + 30, y0 - 26, x1 - 30, y0 + 6], 6, fill=(250, 248, 238, 255), outline=INK, width=4)   # paper in
    d.rounded_rectangle([x0, y0, x1, y1], 12, fill=(196, 200, 214, 255), outline=INK, width=5)
    d.rectangle([x0 + 24, y0 + 64, x1 - 24, y0 + 76], fill=(60, 64, 80, 255))                                   # paper out
    for i, c in enumerate([(90, 200, 110), (80, 150, 240), (250, 200, 60)]):
        cx = x0 + 34 + i * 34
        d.ellipse([cx - 11, y0 + 22, cx + 11, y0 + 44], fill=c + (255,), outline=INK, width=3)
    rc = (255, 50, 50) if red_on else (130, 50, 50)
    d.ellipse([x1 - 52, y0 + 18, x1 - 22, y0 + 48], fill=rc + (255,), outline=INK, width=3)
    if red_on:
        gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(gl).ellipse([x1 - 82, y0 - 12, x1 + 8, y0 + 78], fill=(255, 60, 60, 120))
        img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(12)))
    if busy:
        q = (t * 1.4) % 1
        sp = paper(90, 70)
        img.alpha_composite(sp, (int((x0 + x1) / 2 - 45), int(y0 + 70 + q * 50)))
    X.rec('prop', 'printer', PRINTER)


def real_back(ep, s, t, img, info):
    name = s['set']
    if name == 'board':
        e = E(ep, s, 'pin')
        k = X.ease(X.prog(e, t, 0.5))
        n_ = _e2().note(['What does each', 'button actually', 'DO?'], 'BUG #4', True)
        x0, y0, x1, y1 = info['page']
        X.paste_center(img, n_.rotate(-3, expand=True, resample=Image.BICUBIC), (x0 + x1) / 2, (y0 + y1) / 2 - (1 - k) * 80,
                       alpha=k)
        return
    rect = info['screen']
    f = first(s)
    if name == 'pull':
        X.screen_draw(img, rect, t, 'glow', 1.0)
        return
    if name == 'shop' and f == 'blip':
        bl = E(ep, s, 'blip')
        ev = ep.event_at(s, t)
        p = 0.0
        if ev and ev.get('who') == 'pixel' and ev['kind'] == 'say':
            p = X.actor_state(ep, dict(s, cast={'pixel': (0, 0)}), 'pixel', t, ev)[0]
        mode = 'off' if (t < bl['t1'] and int(t * 8) % 2) else 'pixel'
        X.screen_draw(img, rect, t, mode, p)
    else:
        X.screen_draw(img, rect, t, 'off', 0)
    busy = False
    red = False
    if name == 'shop' and f == 'open':
        busy = t >= E(ep, s, 'print')['t0']
        if t >= E(ep, s, 'c2')['t0']:
            red = False
    if name == 'shop' and f == 'n2':
        busy = t < E(ep, s, 'blink')['t0']
        red = t >= E(ep, s, 'blink')['t0'] and int(t * 3) % 2 == 0
    if name == 'shop' and f == 'blip':
        red = int(t * 3) % 2 == 0
    draw_printer(img, red, busy, t)


def real_front(ep, s, t, img, info):
    name = s['set']
    f = first(s)
    if name == 'pull':
        return _e2().pull_frame(ep, s, t, img, None, info)
    x0, y0, x1, y1 = PRINTER
    if name == 'shop' and f == 'open':
        c1 = E(ep, s, 'c1')
        if c1['t0'] + 0.3 <= t < E(ep, s, 'k2')['t0']:
            X.pop_in(img, X.label('so many buttons!', 38, (255, 255, 255), (60, 120, 210, 235), 'fred', (12, 22), 18),
                     200, 900, t, c1['t0'] + 0.3)
        pr = E(ep, s, 'print')
        if t >= pr['t0']:
            paper_rain(img, 80, 1100, 620, 1700, t, pr['t0'], n=8, seed=2)
        return img
    if name == 'shop' and f == 'n2':
        n2, m2, cz = E(ep, s, 'n2'), E(ep, s, 'm2'), E(ep, s, 'cz')
        paper_rain(img, 80, 1000, 1000, 1760, t, n2['t0'] - 1.5, n=16, seed=5)
        # the heap grows over Mausa-ji on the desk
        mx, my, mk = s['cast']['mausa']
        h = 60 + 200 * X.ease(min(1.0, (t - n2['t0']) / max(0.5, m2['t0'] - n2['t0'])))
        paper_heap(img, mx, my + 6, 220, h, seed=8)
        if t >= cz['t0']:
            # the cliffhanger: everything dims except the blinking red light
            gone = E(ep, s, 'gone')
            k_ = 0.5 * X.ease(X.prog(cz, t, 1.0)) + (0.4 * X.ease(X.prog(gone, t)) if t >= gone['t0'] else 0)
            ov = Image.new('RGBA', (W, H), (6, 6, 14, int(200 * k_)))
            ImageDraw.Draw(ov).ellipse([x1 - 110, y0 - 70, x1 + 50, y0 + 100], fill=(0, 0, 0, 0))
            img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(16)))
        return img
    if name == 'shop2':
        mx, my, mk = s['cast']['mausa']
        n7 = E(ep, s, 'n7')
        h = 200 * (1 - X.ease(min(1.0, max(0.0, (t - n7['t0']) / max(0.5, n7['t1'] - n7['t0'])))))
        if h > 4:
            paper_heap(img, mx, 1166, 220, h, seed=8)
        c8 = E(ep, s, 'c8')
        if c8['t0'] + 0.4 <= t < E(ep, s, 'k8')['t1'] + 0.3:
            X.pop_in(img, icon('house', 140), 180, 760, t, c8['t0'] + 0.4)
        c9 = E(ep, s, 'c9')
        if t >= c9['t0'] + 0.3:
            X.pop_in(img, X.label('read the sign first!', 38, (255, 255, 255), (70, 110, 200, 235), 'fred', (12, 22), 18),
                     700, 760, t, c9['t0'] + 0.3)
        return img
    if name == 'try':
        k9 = E(ep, s, 'k9')
        if t >= k9['t0'] + 0.6:
            X.pop_in(img, icon('remote', 170), 180, 760, t, k9['t0'] + 0.6)
        if t >= k9['t0'] + (k9['t1'] - k9['t0']) * 0.55:
            X.pop_in(img, X.label('guess, then ask!', 38, (255, 255, 255), (60, 170, 100, 235), 'fred', (12, 22), 18), 780,
                     760, t, k9['t0'] + (k9['t1'] - k9['t0']) * 0.55)
        return img
    return img


# ---------------------------------------------------------------- sounds
def cue_events(ep):
    out = []
    for s in ep.shots:
        ev = {e.get('lid') or e.get('name'): e for e in s['events']}
        n = s['set']
        f = first(s)
        if n == 'shop' and f == 'open':
            c2 = ev['c2']
            for i in range(4):
                out.append((c2['t0'] + 0.2 + i * 0.4, 'blip'))
            for i in range(4):
                out.append((ev['print']['t0'] + i * 0.35, 'whirr' if i == 0 else 'place'))
        if 'pin' in ev:
            out.append((ev['pin']['t0'] + 0.4, 'thunk'))
        if n == 'shop' and f == 'n2':
            out.append((ev['m2']['t0'] - 0.2, 'crumble'))
            for i in range(3):
                out.append((ev['blink']['t0'] + i * 0.66, 'blip'))
            out.append((ev['gone']['t0'], 'whoosh'))
        if n == 'shop' and f == 'blip':
            out.append((ev['blip']['t0'], 'glitch'))
            out.append((ev['blip']['t0'] + 0.5, 'pop'))
        if n == 'pull':
            out.append((ev['fall']['t0'], 'crumble'))
            out.append((ev['fall']['t0'] + 0.3, 'whoosh'))
        if n == 'bazaar' and f == 'n3':
            for i in range(3):
                out.append((s['t0'] + 0.2 + 0.25 * i + 0.55, 'land'))
            for i in range(5):
                out.append((ev['k4']['t0'] + 0.25 + i * 0.32, 'keys'))
            out.append((ev['j2']['t0'], 'ding'))
        if n == 'bazaar' and f == 'n4':
            out.append((ev['k5']['t0'] + 0.6, 'whirr'))
        if n == 'bazaar' and f == 'n5':
            out.append((ev['g1']['t0'], 'glitch'))
            for i in range(6):
                out.append((ev['g1']['t0'] + 0.3 + i * 0.4, 'blip'))
            out.append((ev['c6']['t0'], 'thunk'))
            out.append((ev['j5']['t0'], 'ding'))
        if n == 'bazaar' and f == 'n6':
            out.append((ev['m6']['t0'] + (ev['m6']['t1'] - ev['m6']['t0']) * 0.45, 'pop'))
            out.append((ev['home']['t0'], 'whoosh'))
        if n == 'shop2':
            out.append((ev['c8']['t0'] + 0.4, 'pop'))
            out.append((ev['c9']['t0'] + 0.3, 'ding'))
        if n == 'try':
            out.append((ev['k9']['t0'] + 0.6, 'pop'))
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
    s = next(s for s in ep.shots if s['set'] == 'bazaar' and first(s) == 'n3')
    return ep.ev(s, 'j2')['t0'] + 0.6
