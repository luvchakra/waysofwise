"""Props, gags and sounds for The Ways of Computers S1 E5 "Spot the Pattern, Catch the Thief" (story_cmp05.py).

render.py loads this as ep.hook and sets X = the render module. Every shot is told apart by its first line id.
The Sandook Vault set comes from sets.py: five chests at grid x 0, 3, 6, 9, 12 (blue, RED, teal, BLUE, orange).
"""
import math, random, functools
from PIL import Image, ImageDraw, ImageFilter
import voxel as v
import sets as S
import ep_cmp02 as E2

X = None   # set by render.Ep
W, H = v.W, v.H
CARD_XY = (540, 730)      # the Bug Book page, below the top caption and above the chests
RED_X, BLUE_X = 3, 0      # the red and the blue sandook (grid x)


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


def chest_top(g, x):
    sx, sy = g.screen(x, 2, 19)
    return sx + 64, sy + 30


@functools.lru_cache(maxsize=None)
def gem(col, size=46):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = size
    d.polygon([(s * .5, s * .04), (s * .94, s * .4), (s * .5, s * .96), (s * .06, s * .4)], fill=col + (255,),
              outline=(40, 30, 60, 255))
    d.polygon([(s * .5, s * .14), (s * .74, s * .4), (s * .5, s * .5), (s * .26, s * .4)], fill=(255, 255, 255, 150))
    return im


GEM_COLS = [(90, 160, 255), (255, 80, 90), (80, 220, 200), (90, 160, 255), (255, 170, 60)]


# ---------------------------------------------------------------- the Bug Book page
DAYS = [('Mon', 'red'), ('Tue', 'blue'), ('Wed', 'red'), ('Thu', 'blue'), ('Fri', '?')]
COL = {'red': (225, 70, 80), 'blue': (70, 130, 230), '?': (120, 120, 140)}


def bug_book(n, fri=None, hi=False):
    w_, h_ = 520, 380
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=18, fill=(255, 250, 230, 250), outline=(120, 90, 50, 255), width=6)
    d.text((w_ / 2, 40), 'BUG BOOK', font=S.pix(30), fill=(150, 60, 40, 255), anchor='mm')
    for i in range(min(n, 5)):
        day, c = DAYS[i]
        if i == 4 and fri:
            c = fri
        y = 96 + i * 56
        d.text((70, y), day, font=S.kalam(42), fill=(40, 40, 70, 255), anchor='lm')
        if c == '?':
            d.text((300, y), '?', font=S.fred(48, 'Bold'), fill=COL['?'] + (255,), anchor='mm')
        else:
            d.rounded_rectangle([230, y - 20, 370, y + 20], radius=8, fill=COL[c] + (255,), outline=(40, 30, 60, 255), width=3)
            d.text((300, y), c.upper(), font=S.pix(20), fill=(255, 255, 255, 255), anchor='mm')
        if hi and i < 4:
            d.rounded_rectangle([222, y - 26, 378, y + 26], radius=10, outline=(255, 200, 40, 255), width=5)
    return im


def strip(cells, size=70):
    """A row of light and dark blocks: the floor pattern."""
    im = Image.new('RGBA', (len(cells) * size + 20, size + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, c in enumerate(cells):
        col = (235, 228, 210) if c == 'L' else (90, 84, 100)
        d.rectangle([10 + i * size, 10, 10 + (i + 1) * size - 6, 10 + size - 6], fill=col + (255,), outline=(40, 30, 60, 255), width=3)
    return im


def predict_card(q):
    w_, h_ = 600, 190
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=20, fill=(30, 34, 60, 240), outline=(140, 235, 255, 255), width=5)
    d.text((40, 66), 'Happy birth', font=S.fred(52, 'SemiBold'), fill=(255, 255, 255, 255), anchor='lm')
    if q > 0:
        d.rounded_rectangle([340, 34, 520, 100], radius=14, fill=(140, 235, 255, int(255 * q)))
        d.text((430, 67), 'day', font=S.fred(48, 'Bold'), fill=(30, 34, 60, int(255 * q)), anchor='mm')
    d.text((w_ / 2, 150), 'the computer guesses the next word', font=S.fred(28), fill=(200, 220, 255, 255), anchor='mm')
    return im


# ---------------------------------------------------------------- blocky shots
def back_props(ep, s, t, img, g, info):
    if s['set'] != 'vault':
        return
    f = first(s)
    for i, x in enumerate((0, 3, 6, 9, 12)):
        show = True
        if f == 'n2' and x == 9 and t >= E(ep, s, 'swish')['t0'] + 0.5:
            show = False                                      # Thursday night: a blue gem goes
        if f == 'n5' and x == RED_X and E(ep, s, 'g1')['t0'] + 0.6 <= t < E(ep, s, 'n6')['t0']:
            show = False                                      # Friday: the Gadbad is holding the red gem
        if not show:
            continue
        cx, cy = chest_top(g, x)
        bob = 4 * math.sin(t * 3 + i)
        X.paste_center(img, gem(GEM_COLS[i]), cx, cy - 20 + bob)
    if f == 'n3':
        j1, j2 = E(ep, s, 'j1'), E(ep, s, 'j2')
        hi = None
        for ev_, (a, b) in ((j1, (RED_X, BLUE_X)), (j2, (RED_X, BLUE_X))):
            if ev_['t0'] <= t < ev_['t1']:
                hi = a if (t - ev_['t0']) < (ev_['t1'] - ev_['t0']) / 2 else b
        if hi is not None:
            cx, cy = chest_top(g, hi)
            gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(gl).ellipse([cx - 110, cy - 100, cx + 110, cy + 110], fill=(255, 240, 150, 150))
            img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(22)))


def night(img, ep, s, t, k, glow_who=('pixel',), extra=()):
    """Dark blue night over the vault, with soft holes of light around Pixel (and anything in extra)."""
    ov = Image.new('RGBA', (W, H), (8, 12, 40, int(200 * k)))
    holes = Image.new('L', (W, H), 0)
    hd = ImageDraw.Draw(holes)
    for who in glow_who:
        if who in s['cast']:
            x, y, kk, a = X.place(ep, s, who, t)
            hd.ellipse([x - 170, y - 300, x + 170, y + 40], fill=230)
    for (x, y, r) in extra:
        hd.ellipse([x - r, y - r, x + r, y + r], fill=230)
    holes = holes.filter(ImageFilter.GaussianBlur(40))
    a = ov.getchannel('A')
    from PIL import ImageChops
    ov.putalpha(ImageChops.subtract(a, holes))
    img.alpha_composite(ov)


def front_props(ep, s, t, img, g, info):
    if s['set'] != 'vault':
        return
    f = first(s)
    if f == 'n2':
        stp, sw, out = E(ep, s, 'steps'), E(ep, s, 'swish'), E(ep, s, 'out')
        if t >= stp['t0']:
            d = ImageDraw.Draw(img)
            n = min(6, int((t - stp['t0']) / 0.25) + 1)
            for i in range(n):
                x = 980 - i * 90
                y = 1500 + (18 if i % 2 else -18)
                d.ellipse([x - 14, y - 9, x + 14, y + 9], fill=(150, 90, 200, 180))
        if sw['t0'] <= t < sw['t1']:
            p = X.prog(sw, t)
            sp_, (ax, ay) = X.sprite('gadbad', 0, False, 0.0, 0.0, int(t * 8), 0.7, 1)
            sp_ = sp_.filter(ImageFilter.GaussianBlur(3))
            x = 1100 - p * 1300
            img.alpha_composite(sp_, (int(x - ax), int(1520 - ay)))
        lit = 1.0
        if t >= out['t0']:
            lit = max(0.0, 1 - X.prog(out, t, 0.4))
        night(img, ep, s, t, 0.75 + 0.25 * (1 - lit) if t >= out['t0'] else 0.75, ('pixel',) if lit > 0.5 else ())
        return
    if f == 'n3':
        j1, j2, k5, c3, c2 = E(ep, s, 'j1'), E(ep, s, 'j2'), E(ep, s, 'k5'), E(ep, s, 'c3'), E(ep, s, 'c2')
        k3 = E(ep, s, 'k3')
        if t < k3['t0']:
            return
        n = 0
        if t >= j1['t0'] + 0.3:
            n = 1
        if t >= j1['t0'] + (j1['t1'] - j1['t0']) * 0.55:
            n = 2
        if t >= j2['t0'] + 0.3:
            n = 3
        if t >= j2['t0'] + (j2['t1'] - j2['t0']) * 0.55:
            n = 4
        if t >= k5['t0'] + 0.4:
            n = 5
        fri = 'red' if t >= c3['t0'] else None
        hi = c2['t0'] <= t < E(ep, s, 'p3')['t1']
        book = bug_book(n, fri, hi)
        X.pop_in(img, book, *CARD_XY, t, k3['t0'])
        X.rec('prop', 'bug_book', (CARD_XY[0] - 260, CARD_XY[1] - 190, CARD_XY[0] + 260, CARD_XY[1] + 190))
        if c3['t0'] <= t < c3['t1'] + 0.8:
            X.pop_in(img, X.label('PATTERN!', 56, (255, 255, 255), (240, 150, 40, 240), 'pix', (14, 30), 18), 540, 960, t, c3['t0'])
        return
    if f == 'n4':
        c4, j3, m3 = E(ep, s, 'c4'), E(ep, s, 'j3'), E(ep, s, 'm3')
        if c4['t0'] + 0.3 <= t < m3['t0']:
            X.pop_in(img, strip('LDLDLD'), 540, 700, t, c4['t0'] + 0.3)
            if t >= c4['t0'] + (c4['t1'] - c4['t0']) * 0.55:
                X.pop_in(img, X.label('clink  clank  clink  clank', 40, (255, 255, 255), (70, 110, 200, 235), 'fred', (12, 24), 18),
                         540, 830, t, c4['t0'] + (c4['t1'] - c4['t0']) * 0.55)
        if t >= m3['t0'] + 0.3:
            q = min(1.0, max(0.0, (t - m3['t0'] - (m3['t1'] - m3['t0']) * 0.55) / 0.4))
            X.pop_in(img, predict_card(q), 540, 730, t, m3['t0'] + 0.3)
            X.rec('prop', 'predict', (240, 635, 840, 825))
        return
    if f == 'n5':
        n5, g1, k6, p4, n6, hm = (E(ep, s, k) for k in ('n5', 'g1', 'k6', 'p4', 'n6', 'home'))
        rx, ry = chest_top(g, RED_X)
        gx, gy = rx + 40, ry + 270
        tip = n5['t0'] + (n5['t1'] - n5['t0']) * 0.5
        if t >= tip:
            p = min(1.0, (t - tip) / 2.2)
            x = 1100 + (gx - 1100) * X.ease(p)
            hop = abs(math.sin(t * 7)) * 18 if p < 1 else abs(math.sin(t * 3)) * 6
            happy = t >= E(ep, s, 'g3')['t0']
            sp_, (ax, ay) = X.sprite('gadbad', 0.5 if (happy and int(t * 6) % 2) else 0, False, 0.0, 0.0, int(t * 8), 0.7, 2)
            img.alpha_composite(sp_, (int(x - ax), int(gy - ay - hop)))
            if p >= 1:
                X.rec('actor', 'gadbad', (int(x - ax), int(gy - ay - hop), int(x - ax) + sp_.width, int(gy - ay - hop) + sp_.height))
            if g1['t0'] + 0.6 <= t < n6['t0']:
                X.paste_center(img, gem(GEM_COLS[1], 40), x + 30, gy - 70 - hop)
        lit = t >= p4['t0']
        extra = [(gx, gy - 60, 160)] if lit else []
        k_ = 0.7 if not lit else max(0.25, 0.7 - 0.45 * X.prog(p4, t, 1.0))
        night(img, ep, s, t, k_, ('pixel',), extra)
        if t >= k6['t0'] and t < E(ep, s, 'j4')['t1']:
            X.pop_in(img, X.label('FRIDAY = RED', 46, (255, 255, 255), (225, 70, 80, 240), 'pix', (12, 26), 18), 540, 700, t,
                     k6['t0'])
        if t >= p4['t0'] + 0.4 and t < n6['t0']:
            X.pop_in(img, X.label('a shiny FRIEND', 44, (255, 255, 255), (60, 170, 160, 235), 'fred', (12, 24), 18), 540, 700,
                     t, p4['t0'] + 0.4)
        if t >= hm['t0']:
            img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * X.ease(X.prog(hm, t))))))
        return


def pose(ep, s, who, t, x, y, bl, arm):
    f = first(s)
    if s['set'] == 'vault' and f == 'n3' and who == 'chutki' and (during(ep, s, 'c2', t) or during(ep, s, 'c3', t)):
        y -= abs(math.sin(t * 10)) * 16
    if s['set'] == 'vault' and f == 'n2' and who in ('kabir', 'chutki', 'mausa'):
        bl = False
    return x, y, bl, arm


def overlay(ep, s, t, img, text):
    """After the camera: Pixel's light goes out at the end of the night watch."""
    if s['set'] == 'vault' and first(s) == 'n2':
        out = E(ep, s, 'out')
        if t >= out['t0']:
            q = min(1.0, (t - out['t0']) / 0.3)
            img = img.copy()
            img.alpha_composite(Image.new('RGBA', (W, H), (4, 4, 12, int(245 * q))))
            if q >= 1:
                d = ImageDraw.Draw(img)
                if (t * 1.4) % 1 < 0.85:
                    for e in (0, 1):
                        d.rectangle([600 + e * 44, 1150, 620 + e * 44, 1164], fill=(240, 225, 255, 255))
    return img


# ---------------------------------------------------------------- the real shop
def bars():
    w_, h_ = 300, 230
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=18, fill=(255, 250, 230, 245), outline=(120, 90, 50, 255), width=5)
    for i, (day, hgt, c) in enumerate([('Sat', 140, (240, 150, 40)), ('Mon', 50, (150, 150, 170)), ('Sat', 140, (240, 150, 40)),
                                       ('Mon', 50, (150, 150, 170))]):
        x = 30 + i * 64
        d.rectangle([x, 190 - hgt, x + 44, 190], fill=c + (255,), outline=(60, 50, 40, 255), width=3)
        d.text((x + 22, 208), day, font=S.fred(22, 'SemiBold'), fill=(60, 50, 40, 255), anchor='mm')
    return im


def socks():
    w_, h_ = 300, 170
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=18, fill=(255, 255, 255, 240), outline=(60, 60, 90, 255), width=4)
    for i in range(4):
        x = 30 + i * 64
        d.rectangle([x, 30, x + 46, 140], fill=(250, 210, 120, 255), outline=(60, 60, 90, 255), width=3)
        if i % 2 == 0:
            for k in range(3):
                d.rectangle([x + 3, 44 + k * 30, x + 43, 56 + k * 30], fill=(80, 140, 230, 255))
        else:
            for k in range(3):
                d.ellipse([x + 14, 44 + k * 30, x + 30, 60 + k * 30], fill=(230, 80, 90, 255))
    return im


def real_back(ep, s, t, img, info):
    name = s['set']
    rect = info['screen']
    f = first(s)
    if name == 'pull':
        X.screen_draw(img, rect, t, 'glow', 1.0)
        return
    if name == 'shop' and f == 'n1':
        bl = E(ep, s, 'blip')
        ev = ep.event_at(s, t)
        if t < bl['t0']:
            X.screen_draw(img, rect, t, 'off', 0)
            return
        p = 0.0
        if ev and ev.get('who') == 'pixel' and ev['kind'] == 'say':
            p = X.actor_state(ep, dict(s, cast={'pixel': (0, 0)}), 'pixel', t, ev)[0]
        mode = 'off' if (t < bl['t1'] and int(t * 8) % 2) else 'pixel'
        X.screen_draw(img, rect, t, mode, p)
        return
    X.screen_draw(img, rect, t, 'off', 0)


def real_front(ep, s, t, img, info):
    name = s['set']
    f = first(s)
    if name == 'pull':
        return _e2().pull_frame(ep, s, t, img, None, info)
    if name == 'shop' and f == 'n1':
        p1 = E(ep, s, 'p1')
        if t >= p1['t0'] + (p1['t1'] - p1['t0']) * 0.5:
            X.pop_in(img, X.label('4 nights!', 44, (255, 255, 255), (150, 70, 200, 235), 'fred', (12, 22), 18), 760, 760, t,
                     p1['t0'] + (p1['t1'] - p1['t0']) * 0.5)
        return img
    if name == 'shop2':
        r1, k7, c6 = E(ep, s, 'r1'), E(ep, s, 'k7'), E(ep, s, 'c6')
        if r1['t0'] + 0.5 <= t < c6['t0']:
            X.pop_in(img, bars(), 190, 760, t, r1['t0'] + 0.5)
        if k7['t0'] + 0.3 <= t < c6['t0']:
            X.pop_in(img, X.label('PATTERN!', 48, (255, 255, 255), (240, 150, 40, 240), 'pix', (12, 26), 18), 760, 760, t,
                     k7['t0'] + 0.3)
        m5 = E(ep, s, 'm5')
        if t >= m5['t0'] + 0.3:
            X.pop_in(img, X.label('common sense!', 40, (255, 255, 255), (70, 110, 200, 235), 'fred', (12, 22), 18), 760, 760,
                     t, m5['t0'] + 0.3)
        return img
    if name == 'try':
        k8, c7 = E(ep, s, 'k8'), E(ep, s, 'c7')
        if t >= k8['t0'] + 0.6:
            X.pop_in(img, X.label('3 patterns\nbefore bedtime', 38, (255, 255, 255), (60, 170, 100, 235), 'fred', (12, 22), 18),
                     760, 760, t, k8['t0'] + 0.6)
        if t >= c7['t0'] + 0.4:
            X.pop_in(img, socks(), 190, 760, t, c7['t0'] + 0.4)
        return img
    return img


# ---------------------------------------------------------------- sounds
def cue_events(ep):
    out = []
    for s in ep.shots:
        ev = {e.get('lid') or e.get('name'): e for e in s['events']}
        n = s['set']
        f = first(s)
        if n == 'shop' and f == 'n1':
            out.append((ev['blip']['t0'], 'glitch'))
            out.append((ev['blip']['t0'] + 0.5, 'pop'))
        if n == 'pull':
            out.append((ev['fall']['t0'], 'crumble'))
            out.append((ev['fall']['t0'] + 0.3, 'whoosh'))
        if n == 'vault' and f == 'n2':
            for i in range(3):
                out.append((s['t0'] + 0.2 + 0.25 * i + 0.55, 'land'))
            for i in range(5):
                out.append((ev['steps']['t0'] + i * 0.25, 'place'))
            out.append((ev['swish']['t0'], 'whoosh'))
            out.append((ev['out']['t0'], 'thunk'))
        if n == 'vault' and f == 'n3':
            out.append((ev['k3']['t0'], 'pop'))
            for k in ('j1', 'j2'):
                e = ev[k]
                out.append((e['t0'] + 0.3, 'place'))
                out.append((e['t0'] + (e['t1'] - e['t0']) * 0.55, 'place'))
            out.append((ev['k5']['t0'] + 0.4, 'place'))
            out.append((ev['c3']['t0'], 'ding'))
        if n == 'vault' and f == 'n4':
            out.append((ev['c4']['t0'] + 0.3, 'pop'))
            out.append((ev['m3']['t0'] + 0.3, 'pop'))
            out.append((ev['m3']['t0'] + (ev['m3']['t1'] - ev['m3']['t0']) * 0.55, 'ding'))
        if n == 'vault' and f == 'n5':
            out.append((ev['k6']['t0'], 'thunk'))
            out.append((ev['p4']['t0'], 'sparkle'))
            out.append((ev['n6']['t0'] + 0.3, 'coin'))
            out.append((ev['home']['t0'], 'whoosh'))
        if n == 'shop2':
            out.append((ev['r1']['t0'] + 0.5, 'pop'))
            out.append((ev['k7']['t0'] + 0.3, 'ding'))
        if n == 'try':
            out.append((ev['k8']['t0'] + 0.6, 'pop'))
            out.append((ev['c7']['t0'] + 0.4, 'pop'))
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
    s = next(s for s in ep.shots if s['set'] == 'vault' and first(s) == 'n3')
    return ep.ev(s, 'c3')['t0'] + 0.6
