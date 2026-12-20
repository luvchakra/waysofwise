"""Props, gags and sounds for The Ways of Computers S1 E3 "Where Did My Drawing Go?" (story_cmp03.py).

render.py loads this as ep.hook and sets X = the render module. Every shot is told apart by its first line id.
Shared little helpers (note, pull_frame) come from ep_cmp02.py.
"""
import math, random, functools
from PIL import Image, ImageDraw, ImageFilter
import voxel as v
import sets as S
import ep_cmp02 as E2

X = None   # set by render.Ep
W, H = v.W, v.H
CARD_XY = (540, 640)     # centre of Chutki's drawing card in the Sandook Vault (below the top caption, above heads)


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


def head(ep, s, who, t):
    return _e2().head(ep, s, who, t)


# ---------------------------------------------------------------- the peacock
@functools.lru_cache(maxsize=64)
def peacock(w, frac=1.0, paper=True):
    """Chutki's crayon peacock, w px wide. frac 0..1 draws it bit by bit (feathers first, then body)."""
    h = int(w * 0.8)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if paper:
        d.rectangle([0, 0, w - 1, h - 1], fill=(255, 252, 238, 255), outline=(200, 170, 120, 255), width=max(2, w // 80))
    cx, cy = w * 0.5, h * 0.72
    nf = 13
    shown = int(nf * min(1.0, frac / 0.7))
    for i in range(shown):
        a = math.pi * (0.06 + 0.88 * i / (nf - 1))
        r = w * 0.36
        fx, fy = cx - r * math.cos(a), cy - r * math.sin(a) * 1.05
        d.line([(cx, cy), (fx, fy)], fill=(60, 150, 80, 255), width=max(2, w // 90))
        e = w * 0.055
        d.ellipse([fx - e, fy - e * 1.3, fx + e, fy + e * 1.3], fill=(70, 175, 95, 255))
        d.ellipse([fx - e * 0.6, fy - e * 0.75, fx + e * 0.6, fy + e * 0.75], fill=(40, 120, 200, 255))
        d.ellipse([fx - e * 0.28, fy - e * 0.35, fx + e * 0.28, fy + e * 0.35], fill=(20, 40, 110, 255))
    if frac > 0.7:
        q = min(1.0, (frac - 0.7) / 0.3)
        bw, bh = w * 0.11, h * 0.3 * q
        d.ellipse([cx - bw, cy - bh * 0.5, cx + bw, cy + bh * 0.5 + h * 0.06], fill=(30, 90, 200, 255))
        if q >= 0.6:
            hx, hy = cx + w * 0.02, cy - h * 0.2
            d.line([(cx, cy - h * 0.06), (hx, hy)], fill=(30, 90, 200, 255), width=max(3, int(w * 0.05)))
            d.ellipse([hx - w * 0.04, hy - w * 0.04, hx + w * 0.04, hy + w * 0.04], fill=(30, 90, 200, 255))
            d.polygon([(hx + w * 0.035, hy - w * 0.01), (hx + w * 0.08, hy + w * 0.005), (hx + w * 0.035, hy + w * 0.02)],
                      fill=(240, 170, 40, 255))
            d.ellipse([hx, hy - w * 0.015, hx + w * 0.015, hy], fill=(255, 255, 255, 255))
            for k in range(3):
                px = hx - w * 0.02 + k * w * 0.02
                d.line([(hx, hy - w * 0.04), (px, hy - w * 0.09)], fill=(30, 90, 200, 255), width=max(1, w // 160))
                d.ellipse([px - w * 0.01, hy - w * 0.1, px + w * 0.01, hy - w * 0.08], fill=(40, 120, 200, 255))
        if q >= 1:
            for k in (-1, 1):
                d.line([(cx + k * w * 0.03, cy + h * 0.06), (cx + k * w * 0.04, cy + h * 0.2)], fill=(200, 140, 40, 255),
                       width=max(2, w // 100))
    return im


def screen_peacock(img, rect, frac=1.0):
    x0, y0, x1, y1 = rect
    d = ImageDraw.Draw(img)
    d.rectangle(rect, fill=(240, 244, 255, 255))
    d.rectangle([x0, y0, x1, y0 + 14], fill=(90, 120, 200, 255))
    pc = peacock(int((x1 - x0) * 0.86), frac, False)
    X.paste_center(img, pc, (x0 + x1) / 2, (y0 + y1) / 2 + 8)


def screen_empty(img, rect, t, q=True):
    x0, y0, x1, y1 = rect
    d = ImageDraw.Draw(img)
    d.rectangle(rect, fill=(240, 244, 255, 255))
    d.rectangle([x0, y0, x1, y0 + 14], fill=(90, 120, 200, 255))
    if q and (t * 2) % 1 < 0.7:
        d.text(((x0 + x1) / 2, (y0 + y1) / 2 + 6), '?', font=S.pix(48), fill=(200, 60, 60, 255), anchor='mm')


@functools.lru_cache(maxsize=None)
def icon(kind, size=150):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = size
    d.rounded_rectangle([4, 4, s - 4, s - 4], radius=24, fill=(255, 255, 255, 235), outline=(60, 60, 90, 255), width=4)
    if kind == 'rain':      # a notebook in the rain
        d.rectangle([s * .3, s * .42, s * .7, s * .84], fill=(80, 140, 220, 255), outline=(40, 60, 120, 255), width=3)
        for k in range(3):
            d.line([(s * .36, s * (.54 + k * .1)), (s * .64, s * (.54 + k * .1))], fill=(220, 235, 255, 255), width=3)
        for k in range(6):
            x = s * (.2 + k * .12)
            d.line([(x, s * .14), (x - s * .04, s * .3)], fill=(90, 170, 255, 255), width=4)
    elif kind == 'bag':     # a plastic bag, kept safe
        d.polygon([(s * .26, s * .36), (s * .74, s * .36), (s * .8, s * .86), (s * .2, s * .86)], fill=(225, 240, 255, 255),
                  outline=(120, 150, 190, 255))
        d.arc([s * .34, s * .14, s * .66, s * .5], 180, 360, fill=(120, 150, 190, 255), width=6)
        d.rectangle([s * .36, s * .52, s * .64, s * .78], fill=(80, 140, 220, 255))
    elif kind == 'photo':
        d.rounded_rectangle([s * .3, s * .12, s * .7, s * .88], radius=10, fill=(40, 44, 60, 255))
        d.rectangle([s * .34, s * .2, s * .66, s * .76], fill=(150, 210, 255, 255))
        d.ellipse([s * .4, s * .32, s * .52, s * .44], fill=(255, 220, 120, 255))
        d.polygon([(s * .34, s * .76), (s * .48, s * .5), (s * .58, s * .64), (s * .66, s * .56), (s * .66, s * .76)],
                  fill=(80, 170, 90, 255))
    elif kind == 'game':
        d.rounded_rectangle([s * .16, s * .34, s * .84, s * .72], radius=20, fill=(70, 70, 110, 255))
        d.rectangle([s * .26, s * .5, s * .4, s * .56], fill=(255, 255, 255, 255))
        d.rectangle([s * .3, s * .46, s * .36, s * .6], fill=(255, 255, 255, 255))
        d.ellipse([s * .6, s * .44, s * .68, s * .52], fill=(240, 90, 90, 255))
        d.ellipse([s * .68, s * .54, s * .76, s * .62], fill=(90, 200, 120, 255))
        d.text((s * .5, s * .22), 'LEVEL 7', font=S.pix(int(s * .09)), fill=(60, 60, 90, 255), anchor='mm')
    elif kind == 'diary':
        d.rectangle([s * .26, s * .16, s * .74, s * .86], fill=(200, 70, 60, 255), outline=(110, 30, 30, 255), width=4)
        d.rectangle([s * .34, s * .3, s * .66, s * .44], fill=(255, 240, 200, 255))
        d.text((s * .5, s * .37), 'NANI', font=S.pix(int(s * .07)), fill=(110, 30, 30, 255), anchor='mm')
    elif kind == 'school':
        d.rounded_rectangle([s * .22, s * .3, s * .78, s * .86], radius=16, fill=(230, 120, 60, 255), outline=(130, 60, 20, 255),
                            width=4)
        d.arc([s * .36, s * .12, s * .64, s * .44], 180, 360, fill=(130, 60, 20, 255), width=7)
        d.rectangle([s * .32, s * .5, s * .68, s * .68], fill=(250, 200, 120, 255))
    elif kind == 'paper':
        d.rectangle([s * .26, s * .14, s * .74, s * .86], fill=(255, 252, 235, 255), outline=(160, 140, 110, 255), width=3)
        for k in range(5):
            d.line([(s * .34, s * (.28 + k * .12)), (s * .66, s * (.28 + k * .12))], fill=(80, 90, 160, 255), width=4)
    elif kind == 'toys':
        cols = [(230, 80, 80), (80, 150, 240), (250, 200, 60), (90, 190, 120), (200, 120, 230)]
        for i, c in enumerate(cols):
            x = s * (.14 + (i % 3) * .26)
            y = s * (.24 + (i // 3) * .3)
            d.rectangle([x, y, x + s * .2, y + s * .2], fill=c + (255,), outline=(60, 60, 90, 255), width=3)
    return im


def two_kinds():
    w_, h_ = 760, 220
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, (t1, t2, c) in enumerate([('THINKING TABLE', 'quick, but forgets', (255, 214, 110)),
                                     ('SANDOOK VAULT', 'slower, but keeps', (140, 235, 255))]):
        x = i * 390
        d.rounded_rectangle([x, 0, x + 370, h_ - 1], radius=24, fill=(30, 34, 60, 235), outline=c + (255,), width=5)
        d.text((x + 185, 62), t1, font=S.pix(22), fill=c + (255,), anchor='mm')
        d.text((x + 185, 140), t2, font=S.fred(34, 'SemiBold'), fill=(255, 255, 255, 255), anchor='mm')
    return im


# ---------------------------------------------------------------- blocky shots
TABLE_ITEMS = [('peacock', -0.6), ('page', 2.2), ('ball', 4.6), ('song', 7.0)]


def table_item(kind, size=120):
    if kind == 'peacock':
        return peacock(size + 30, 1.0)
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if kind == 'page':
        d.rectangle([10, 4, size - 10, size - 4], fill=(255, 252, 235, 255), outline=(160, 140, 110, 255), width=3)
        for k in range(5):
            d.line([(24, 24 + k * 18), (size - 24, 24 + k * 18)], fill=(80, 90, 160, 255), width=4)
    elif kind == 'ball':
        d.ellipse([14, 14, size - 14, size - 14], fill=(240, 90, 90, 255), outline=(150, 40, 40, 255), width=4)
        d.arc([14, 40, size - 14, size - 40], 0, 180, fill=(255, 255, 255, 255), width=6)
    elif kind == 'song':
        d.ellipse([20, size - 50, 56, size - 20], fill=(120, 80, 200, 255))
        d.ellipse([60, size - 60, 96, size - 30], fill=(120, 80, 200, 255))
        d.line([(54, size - 36), (54, 20), (94, 10), (94, size - 46)], fill=(120, 80, 200, 255), width=7)
    return im


def lamp_glow(img, g, on=1.0):
    if on <= 0:
        return
    lx, ly = g.screen(3, 9, 18)
    cx = lx + g.S
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.polygon([(cx - 50, ly + 2 * g.S - 20), (cx + 50, ly + 2 * g.S - 20), (cx + 430, ly + 560), (cx - 430, ly + 560)],
              fill=(255, 240, 170, int(80 * on)))
    d.rectangle([lx + 10, ly + 2 * g.S - 26, lx + 2 * g.S - 10, ly + 2 * g.S - 6], fill=(255, 250, 200, int(255 * on)))
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(18)))


def back_props(ep, s, t, img, g, info):
    name = s['set']
    f = first(s)
    if name == 'table':
        lamp_on = 1.0
        items = True
        if f == 'g1':
            off = E(ep, s, 'off')
            if t >= off['t0']:
                items = False
                lamp_on = 0.0 if t < off['t1'] - 0.3 else 1.0
        lamp_glow(img, g, lamp_on)
        if items:
            for i, (kind, x) in enumerate(TABLE_ITEMS):
                sx, sy = g.at(x, 15.5, 3)
                it = table_item(kind)
                bob = 0
                glow = kind == 'peacock' and f == 'n4' and after(ep, s, 'c4', t)
                if glow:
                    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
                    ImageDraw.Draw(gl).ellipse([sx - 120, sy - 200, sx + 120, sy + 20], fill=(255, 240, 150, 150))
                    img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(24)))
                    bob = 6 * math.sin(t * 5)
                img.alpha_composite(it, (int(sx - it.width / 2), int(sy - it.height - 6 + bob)))
        else:
            # swept away: a few tiles still tumbling off the far edge just after the light comes back
            pass
        X.rec('prop', 'table', info['props']['table'])
        # Gadbads hop along the table during "Lights off!"
        if f == 'g1':
            g1 = E(ep, s, 'g1')
            off = E(ep, s, 'off')
            if g1['t0'] <= t < off['t0'] + 0.2:
                for i in range(3):
                    if t < g1['t0'] + i * 0.25:
                        continue
                    sx, sy = g.at(0.0 + i * 3.2, 15.5, 3)
                    hop = abs(math.sin((t - g1['t0']) * 6 + i)) * 30
                    sp_, (ax, ay) = X.sprite('gadbad', 0.5 if (t * 6 + i) % 1 < 0.5 else 0, False, 0.0, 0.0, int(t * 8), 0.7, i)
                    img.alpha_composite(sp_, (int(sx - ax), int(sy - ay - hop - 10)))
        return
    if name == 'vault':
        vx0, vy0, vx1, vy1 = info['props']['vault']
        cx, cy = chest_xy(g)
        glow = 0.0
        if f == 'n6' and after(ep, s, 'm4', t):
            glow = 0.5 + 0.5 * math.sin(t * 4)
        if f == 'c7' and after(ep, s, 'c8', t):
            glow = 0.6 + 0.4 * math.sin(t * 6)
        if glow > 0:
            gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(gl).ellipse([cx - 130, cy - 130, cx + 130, cy + 90], fill=(140, 235, 255, int(140 * glow)))
            img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(26)))
        return


def chest_xy(g):
    """Centre of the teal Sandook (the third chest) on screen."""
    sx, sy = g.screen(6, 2, 19)
    return sx + 64, sy + 70


def card_frac(ep, s, t):
    dr = E(ep, s, 'draw')
    if t < dr['t0']:
        return 0.0
    return min(1.0, X.prog(dr, t))


def front_props(ep, s, t, img, g, info):
    name = s['set']
    f = first(s)
    if name == 'table':
        if f == 'g1':
            k6 = None
        return
    if name != 'vault':
        return
    cx, cy = chest_xy(g)
    if f == 'n6':
        k5 = E(ep, s, 'k5')
        if t >= k5['t0'] + 0.3:
            X.pop_in(img, X.label('SAVE', 80, (255, 255, 255), (40, 150, 90, 240), 'pix', (22, 40), 24), 540, 620, t,
                     k5['t0'] + 0.3)
        return
    if f == 'c7':
        off = E(ep, s, 'off')
        c9 = E(ep, s, 'c9')
        # Chutki's card: drawn during 'draw', gone when the lights go off
        if t < off['t0'] + 0.2:
            fr = card_frac(ep, s, t)
            card = peacock(440, max(fr, 0.001))
            X.paste_center(img, card, *CARD_XY)
            X.rec('prop', 'drawing', (CARD_XY[0] - 220, CARD_XY[1] - 176, CARD_XY[0] + 220, CARD_XY[1] + 176))
        # three saves: a glowing copy flies into the teal Sandook each time
        c8 = E(ep, s, 'c8')
        for i in range(3):
            t0 = c8['t0'] + (c8['t1'] - c8['t0']) * (0.05 + i * 0.33)
            p = (t - t0) / 0.6
            if 0 <= p < 1:
                q = X.ease(p)
                x = CARD_XY[0] + (cx - CARD_XY[0]) * q
                y = CARD_XY[1] + (cy - CARD_XY[1]) * q - 120 * math.sin(q * math.pi)
                sp = peacock(int(440 * (1 - 0.8 * q)), 1.0)
                sp = sp.copy(); sp.putalpha(sp.getchannel('A').point(lambda a: int(a * 0.85)))
                X.paste_center(img, sp, x, y)
        j4 = E(ep, s, 'j4')
        if j4['t0'] <= t < E(ep, s, 'g2')['t0']:
            X.pop_in(img, X.label('SAVED!', 56, (255, 255, 255), (40, 150, 90, 240), 'pix', (16, 30), 20), cx, cy - 190, t,
                     j4['t0'])
        # the Gadbads come back for the vault
        g2 = E(ep, s, 'g2')
        if g2['t0'] <= t < off['t0'] + 0.3:
            for i in range(3):
                px, py = CARD_XY[0] - 200 + i * 200, CARD_XY[1] + 230
                hop = abs(math.sin((t - g2['t0']) * 6 + i)) * 26
                sp_, (ax, ay) = X.sprite('gadbad', 0.5 if (t * 6 + i) % 1 < 0.5 else 0, False, 0.0, 0.0, int(t * 8), 0.6, i)
                img.alpha_composite(sp_, (int(px - ax), int(py - ay - hop)))
        # after the dark: the peacock rises out of the Sandook, safe
        if t >= c9['t0'] - 0.2:
            q = X.ease(min(1.0, (t - c9['t0'] + 0.2) / 0.8))
            x = cx + (CARD_XY[0] - cx) * q
            y = cy + (CARD_XY[1] - cy) * q
            sp = peacock(int(440 * (0.2 + 0.8 * q)), 1.0)
            gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(gl).ellipse([x - 280 * q, y - 220 * q, x + 280 * q, y + 220 * q], fill=(140, 235, 255, 120))
            img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(30)))
            X.paste_center(img, sp, x, y)
            if q >= 1:
                X.rec('prop', 'drawing', (CARD_XY[0] - 220, CARD_XY[1] - 176, CARD_XY[0] + 220, CARD_XY[1] + 176))
        m5 = E(ep, s, 'm5')
        if m5['t0'] + 0.5 <= t < m5['t1'] + 0.3:
            X.pop_in(img, icon('school', 150), 900 - 40, CARD_XY[1] - 120, t, m5['t0'] + 0.5)
        k6 = E(ep, s, 'k6')
        if t >= k6['t0'] + 0.4:
            # the two kinds of remembering, replacing the card for the summary
            X.pop_in(img, two_kinds(), 540, CARD_XY[1] + 270, t, k6['t0'] + 0.4)
        hm = E(ep, s, 'home')
        if t >= hm['t0']:
            img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * X.ease(X.prog(hm, t))))))
        return


def pose(ep, s, who, t, x, y, bl, arm):
    f = first(s)
    if s['set'] == 'vault' and f == 'c7' and who == 'chutki':
        dr = E(ep, s, 'draw')
        if dr['t0'] <= t < dr['t1']:
            arm = 0.6 + 0.3 * math.sin(t * 9)
        c8 = E(ep, s, 'c8')
        if c8['t0'] <= t < c8['t1']:
            y -= abs(math.sin(t * 10)) * 14
        c9 = E(ep, s, 'c9')
        if c9['t0'] <= t < c9['t1']:
            y -= abs(math.sin(t * 12)) * 18
    if s['set'] == 'table' and f == 'g1' and who in ('chutki', 'kabir'):
        c5 = E(ep, s, 'c5')
        if c5['t0'] <= t < c5['t1']:
            y -= abs(math.sin(t * 14)) * 8
    return x, y, bl, arm


def _dark(img, q, eyes_t=None):
    img = img.copy()
    img.alpha_composite(Image.new('RGBA', (W, H), (6, 6, 14, int(235 * q))))
    if eyes_t is not None and q > 0.8:
        d = ImageDraw.Draw(img)
        rng = random.Random(5)
        for k in range(3):
            x, y = rng.uniform(200, 880), rng.uniform(700, 1200)
            if (eyes_t * 1.5 + k * 0.37) % 1 < 0.88:
                for e in (0, 1):
                    d.rectangle([x + e * 40, y, x + e * 40 + 18, y + 12], fill=(240, 225, 255, 255))
    return img


def overlay(ep, s, t, img, text):
    """After the camera: the Gadbads switch the lights off (Thinking Table and the vault)."""
    if s['set'] in ('table', 'vault') and first(s) in ('g1', 'c7'):
        off = E(ep, s, 'off')
        if off['t0'] - 0.1 <= t < off['t1']:
            a = (t - off['t0'] + 0.1) / 0.2
            b = (off['t1'] - t) / 0.3
            q = max(0.0, min(1.0, a, b))
            return _dark(img, q, t)
    return img


# ---------------------------------------------------------------- the real shop
def real_back(ep, s, t, img, info):
    name = s['set']
    if name == 'board':
        e = E(ep, s, 'pin')
        k = X.ease(X.prog(e, t, 0.5))
        n_ = _e2().note(['Where do things', 'go when the', 'power goes OFF?'], 'BUG #3', True)
        x0, y0, x1, y1 = info['page']
        X.paste_center(img, n_.rotate(-3, expand=True, resample=Image.BICUBIC), (x0 + x1) / 2, (y0 + y1) / 2 - (1 - k) * 80,
                       alpha=k)
        return
    rect = info['screen']
    f = first(s)
    if name == 'pull':
        X.screen_draw(img, rect, t, 'glow', 1.0)
        return
    if name == 'shop' and f == 'open':
        screen_peacock(img, rect)
        return
    if name == 'shop' and f == 'n2':
        cut, back = E(ep, s, 'cut'), E(ep, s, 'back')
        n2 = E(ep, s, 'n2')
        flick = n2['t0'] + (n2['t1'] - n2['t0']) * 0.55
        if t < flick or (t < cut['t0'] and int(t * 9) % 3):
            screen_peacock(img, rect)
        elif t < back['t1']:
            X.screen_draw(img, rect, t, 'off', 0)
        else:
            screen_empty(img, rect, t, after(ep, s, 'cz', t))
        return
    if name == 'shop' and f == 'n3':
        bl = E(ep, s, 'blip')
        ev = ep.event_at(s, t)
        if t < bl['t0']:
            screen_empty(img, rect, t, False)
        else:
            p = 0.0
            if ev and ev.get('who') == 'pixel' and ev['kind'] == 'say':
                p = X.actor_state(ep, dict(s, cast={'pixel': (0, 0)}), 'pixel', t, ev)[0]
            mode = 'off' if (t < bl['t1'] and int(t * 8) % 2) else 'pixel'
            X.screen_draw(img, rect, t, mode, p)
        return
    X.screen_draw(img, rect, t, 'off', 0)


def tears(img, x, y, t, k=1.0):
    d = ImageDraw.Draw(img)
    for side, ph in ((-1, 0.0), (1, 0.5)):
        q = (t * 0.9 + ph) % 1
        tx, ty = x + side * 30 * k, y - 285 * k + q * 70 * k
        d.ellipse([tx - 7, ty - 10, tx + 7, ty + 10], fill=(140, 200, 255, int(240 * (1 - q * 0.6))))


def real_front(ep, s, t, img, info):
    name = s['set']
    f = first(s)
    if name == 'pull':
        return _e2().pull_frame(ep, s, t, img, None, info)
    if name == 'shop' and f == 'open':
        c1 = E(ep, s, 'c1')
        if t >= c1['t0'] + 0.4:
            X.pop_in(img, X.label('100 feathers!', 40, (255, 255, 255), (60, 120, 210, 235), 'fred', (12, 22), 18), 540, 820,
                     t, c1['t0'] + 0.4)
        return img
    if name == 'shop' and f == 'n2':
        n2, cut, back, cz = E(ep, s, 'n2'), E(ep, s, 'cut'), E(ep, s, 'back'), E(ep, s, 'cz')
        flick = n2['t0'] + (n2['t1'] - n2['t0']) * 0.55
        q = 0.0
        if flick <= t < cut['t0']:
            q = 0.55 if int(t * 9) % 3 == 0 else 0.15
        elif cut['t0'] <= t < back['t0']:
            q = min(1.0, (t - cut['t0']) / 0.25)
        elif back['t0'] <= t < back['t1']:
            q = 1.0 - X.prog(back, t) if int(t * 10) % 2 else 0.6
        if t >= cz['t0']:
            x, y, k = s['cast']['chutki']
            tears(img, x, y, t, k)
        gone = E(ep, s, 'gone')
        if t >= gone['t0']:
            # the cliffhanger: the room dims around the empty screen
            k_ = X.ease(X.prog(gone, t))
            ov = Image.new('RGBA', (W, H), (6, 6, 14, int(170 * k_)))
            x0, y0, x1, y1 = info['screen']
            ImageDraw.Draw(ov).rectangle([x0 - 30, y0 - 30, x1 + 30, y1 + 30], fill=(0, 0, 0, 0))
            img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(20)))
        if q > 0:
            img = img.copy()
            img.alpha_composite(Image.new('RGBA', (W, H), (6, 6, 14, int(240 * q))))
            if cut['t1'] <= t < back['t0']:
                d = ImageDraw.Draw(img)
                for who in ('kabir', 'chutki'):
                    x, y, k = s['cast'][who]
                    ey = y - 290 * k
                    if (t * 1.3) % 1 < 0.9:
                        for e in (-1, 1):
                            d.ellipse([x + e * 26 - 9, ey - 9, x + e * 26 + 9, ey + 9], fill=(250, 250, 250, 255))
        return img
    if name == 'shop' and f == 'n3':
        n3 = E(ep, s, 'n3')
        if t < E(ep, s, 'p1')['t1']:
            x, y, k = s['cast']['chutki']
            tears(img, x, y, t, k)
        m2 = E(ep, s, 'm2')
        if t >= m2['t0'] + (m2['t1'] - m2['t0']) * 0.4:
            x0, y0, x1, y1 = info['screen']
            q = X.prog(m2, t)
            ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(ov).rectangle([x0 - 40 * q, y0 - 40 * q, x1 + 40 * q, y1 + 40 * q], outline=(150, 255, 200, 200),
                                         width=18)
            img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(10)))
        return img
    if name == 'shop2':
        r1, r2 = E(ep, s, 'r1'), E(ep, s, 'r2')
        if r1['t0'] + 0.5 <= t < r2['t0']:
            X.pop_in(img, icon('rain', 170), 220, 840, t, r1['t0'] + 0.5)
        if r2['t0'] + 0.6 <= t < E(ep, s, 'k7')['t1']:
            X.pop_in(img, icon('bag', 170), 220, 840, t, r2['t0'] + 0.6)
        p5 = E(ep, s, 'p5')
        if p5['t0'] <= t < p5['t1'] + 0.6:
            for i, kind in enumerate(['photo', 'game', 'diary']):
                X.pop_in(img, icon(kind, 150), 280 + i * 260, 830, t, p5['t0'] + (p5['t1'] - p5['t0']) * (0.15 + i * 0.27))
        c11 = E(ep, s, 'c11')
        if t >= c11['t0'] + 0.4:
            X.pop_in(img, X.label('SAVE every\n5 minutes!', 40, (255, 255, 255), (40, 150, 90, 235), 'fred', (14, 24), 18),
                     540, 840, t, c11['t0'] + 0.4)
        return img
    if name == 'try':
        k8 = E(ep, s, 'k8')
        if t >= k8['t0'] + 0.8:
            X.pop_in(img, icon('toys', 180), 400, 850, t, k8['t0'] + 0.8)
        if t >= k8['t0'] + (k8['t1'] - k8['t0']) * 0.62:
            X.pop_in(img, icon('paper', 180), 680, 850, t, k8['t0'] + (k8['t1'] - k8['t0']) * 0.62)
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
            out.append((ev['c1']['t0'] + 0.4, 'sparkle'))
        if 'pin' in ev:
            out.append((ev['pin']['t0'] + 0.4, 'thunk'))
        if n == 'shop' and f == 'n2':
            n2 = ev['n2']
            out.append((n2['t0'] + (n2['t1'] - n2['t0']) * 0.55, 'glitch'))
            out.append((ev['cut']['t0'], 'thunk'))
            out.append((ev['back']['t0'], 'blip'))
            out.append((ev['gone']['t0'], 'whoosh'))
        if n == 'shop' and f == 'n3':
            out.append((ev['blip']['t0'], 'glitch'))
            out.append((ev['blip']['t0'] + 0.5, 'pop'))
            out.append((ev['m2']['t1'] - 0.4, 'sparkle'))
        if n == 'pull':
            out.append((ev['fall']['t0'], 'crumble'))
            out.append((ev['fall']['t0'] + 0.3, 'whoosh'))
        if n == 'table' and f == 'n4':
            for i in range(3):
                out.append((s['t0'] + 0.2 + 0.25 * i + 0.55, 'land'))
            out.append((ev['c4']['t0'] + 0.3, 'sparkle'))
        if n == 'table' and f == 'g1':
            out.append((ev['g1']['t0'], 'glitch'))
            out.append((ev['off']['t0'], 'thunk'))
            out.append((ev['off']['t0'] + 0.2, 'whoosh'))
            out.append((ev['off']['t1'] - 0.3, 'blip'))
        if n == 'vault' and f == 'n6':
            out.append((ev['m4']['t0'] + 0.3, 'sparkle'))
            out.append((ev['k5']['t0'] + 0.3, 'ding'))
        if n == 'vault' and f == 'c7':
            for i in range(5):
                out.append((ev['draw']['t0'] + i * 0.45, 'place'))
            c8 = ev['c8']
            for i in range(3):
                out.append((c8['t0'] + (c8['t1'] - c8['t0']) * (0.05 + i * 0.33), 'whoosh'))
            out.append((ev['j4']['t0'], 'coin'))
            out.append((ev['g2']['t0'], 'glitch'))
            out.append((ev['off']['t0'], 'thunk'))
            out.append((ev['off']['t1'] - 0.3, 'blip'))
            out.append((ev['c9']['t0'] - 0.2, 'sparkle'))
            out.append((ev['k6']['t0'] + 0.4, 'pop'))
            out.append((ev['home']['t0'], 'whoosh'))
        if n == 'shop2':
            out.append((ev['r1']['t0'] + 0.5, 'pop'))
            out.append((ev['r2']['t0'] + 0.6, 'pop'))
            p5 = ev['p5']
            for i in range(3):
                out.append((p5['t0'] + (p5['t1'] - p5['t0']) * (0.15 + i * 0.27), 'pop'))
            out.append((ev['c11']['t0'] + 0.4, 'ding'))
        if n == 'try':
            out.append((ev['k8']['t0'] + 0.8, 'pop'))
        if n == 'words':
            for lid in ('p7', 'p8', 'p9', 'p10'):
                out.append((ev[lid]['t0'], 'blip'))
            out.append((ev['source']['t0'] + 0.3, 'thunk'))
        if n == 'title':
            out.append((s['t0'] + 0.3, 'sparkle'))
        if n == 'end':
            out.append((ev['end']['t0'], 'sparkle'))
    return out


def poster_t(ep):
    s = next(s for s in ep.shots if s['set'] == 'vault' and first(s) == 'c7')
    return ep.ev(s, 'c9')['t0'] + 1.6
