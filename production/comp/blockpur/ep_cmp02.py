"""Props, gags and sounds for The Ways of Computers S1 E2 "The Nimbu Pani Algorithm" (story_cmp02.py).

render.py loads this as ep.hook and sets X = the render module, so the helpers there (place, prog, ease, label,
paste_center, rec, sprite, gadbads, screen_draw, ...) are X.<name>. Every shot is told apart by its first line id.
"""
import math, random, functools
from PIL import Image, ImageDraw, ImageFilter
import voxel as v
import sets as S
import real as R

X = None   # set by render.Ep
W, H = v.W, v.H

CHUTKI_STEPS = ['Put sugar.', 'Squeeze lemon.', 'Pour water.', 'Stir.', 'Drink!']
KABIR_STEPS = ['1. Put the glass on the table', '2. Pour water into the glass', '3. Cut the lemon in half',
               '4. Squeeze one half into the glass', '5. Add sugar to the glass', '6. Stir',
               '7. Give the glass to the Oont']
SUGAR_FIX = '5. Add TWO spoons of sugar'
STIR_FIX = '6. Stir till the sugar melts. STOP'
SCROLL_XY = (440, 490)     # top-left of the Recipe Scroll in Ret Ghati (below the top caption, above the heads)


def first(s):
    return s['events'][0].get('lid') or s['events'][0].get('name')


def E(ep, s, k):
    return ep.ev(s, k)


def after(ep, s, k, t, d=0.0):
    e = ep.ev(s, k)
    return e is not None and t >= e['t0'] + d


def head(ep, s, who, t):
    """(centre x, top y, feet y) of an actor on screen (before the camera)."""
    x, y, k, a = X.place(ep, s, who, t)
    sp, (ax, ay) = X.sprite(who, 0, False, 0.0, 0.0, 0, round(k, 2))
    bb = sp.getchannel('A').getbbox() or (0, 0, sp.width, sp.height)
    return x - ax + (bb[0] + bb[2]) / 2, y - ay + bb[1], y


# ---------------------------------------------------------------- little props
def scroll(steps, hi=-1, red=-1, done=(), glow=0.0, w=470):
    rh = 44
    h = 74 + rh * len(steps)
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([10, 14, w + 10, h + 6], fill=(255, 240, 200, 255),
                outline=(230, 180, 40, 255) if glow > 0 else (150, 100, 50, 255), width=4 + int(4 * glow))
    d.rectangle([0, 0, w + 20, 22], fill=(190, 130, 70, 255)); d.rectangle([0, h, w + 20, h + 20], fill=(190, 130, 70, 255))
    d.text((w / 2 + 10, 46), 'RECIPE SCROLL', font=S.pix(16), fill=(120, 70, 30, 255), anchor='mm')
    f = S.fred(25, 'SemiBold')
    for i, st in enumerate(steps):
        yy = 82 + i * rh
        if i == hi:
            d.rectangle([16, yy - 22, w + 4, yy + 22], fill=(255, 220, 120, 255))
        if i == red:
            d.rectangle([16, yy - 22, w + 4, yy + 22], fill=(255, 170, 170, 255))
        if i in done:
            d.rectangle([16, yy - 22, w + 4, yy + 22], fill=(190, 245, 190, 255))
        d.text((24, yy), st, font=f, fill=(70, 45, 20, 255), anchor='lm')
    if glow > 0:
        g = Image.new('RGBA', im.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).rectangle([4, 8, w + 16, h + 12], outline=(255, 230, 120, int(200 * glow)), width=14)
        im = Image.alpha_composite(g.filter(ImageFilter.GaussianBlur(8)), im)
    return im


def put_scroll(img, sp, x=None, y=None):
    x = SCROLL_XY[0] if x is None else x
    y = SCROLL_XY[1] if y is None else y
    img.alpha_composite(sp, (int(x), int(y)))
    X.rec('prop', 'scroll', (x, y, x + sp.width, y + sp.height))


@functools.lru_cache(maxsize=None)
def glass(full=0.0, size=60, sugar=False):
    w_, h_ = size, int(size * 1.3)
    im = Image.new('RGBA', (w_ + 8, h_ + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if full > 0:
        top = 4 + (h_ - 8) * (1 - full)
        d.rectangle([8, top, w_ - 4, h_], fill=(250, 240, 140, 230))
        d.rectangle([w_ * 0.3, top + 6, w_ * 0.5, top + 20], fill=(255, 250, 200, 255))
    if sugar:
        d.rectangle([8, h_ - 14, w_ - 4, h_], fill=(255, 255, 255, 255))
    d.rectangle([4, 4, w_, h_ + 2], outline=(120, 170, 200, 255), width=4)
    d.line([(10, 10), (10, h_ - 8)], fill=(255, 255, 255, 180), width=4)
    return im


@functools.lru_cache(maxsize=None)
def emoji_icon(kind, size=150):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = size
    d.rounded_rectangle([4, 4, s - 4, s - 4], radius=24, fill=(255, 255, 255, 235), outline=(60, 60, 90, 255), width=4)
    if kind == 'map':
        d.rounded_rectangle([s * .3, s * .12, s * .7, s * .88], radius=10, fill=(40, 44, 60, 255))
        d.rectangle([s * .34, s * .2, s * .66, s * .76], fill=(200, 235, 200, 255))
        d.line([(s * .38, s * .7), (s * .46, s * .5), (s * .58, s * .44), (s * .62, s * .26)], fill=(60, 120, 230, 255), width=6)
        d.ellipse([s * .56, s * .2, s * .68, s * .32], fill=(230, 60, 60, 255))
    elif kind == 'washer':
        d.rectangle([s * .22, s * .16, s * .78, s * .86], fill=(230, 235, 245, 255), outline=(90, 90, 110, 255), width=4)
        d.ellipse([s * .32, s * .36, s * .68, s * .72], fill=(120, 190, 255, 255), outline=(60, 60, 90, 255), width=5)
    elif kind == 'brush':
        d.rectangle([s * .18, s * .46, s * .7, s * .56], fill=(80, 160, 240, 255))
        d.rectangle([s * .62, s * .3, s * .82, s * .48], fill=(250, 250, 250, 255), outline=(150, 150, 170, 255), width=3)
        for k in range(4):
            d.line([(s * (.65 + k * .045), s * .3), (s * (.65 + k * .045), s * .46)], fill=(200, 220, 255, 255), width=2)
    elif kind == 'chai':
        d.rectangle([s * .26, s * .36, s * .66, s * .8], fill=(250, 245, 235, 255), outline=(120, 90, 60, 255), width=4)
        d.rectangle([s * .3, s * .4, s * .62, s * .5], fill=(200, 140, 80, 255))
        d.arc([s * .58, s * .44, s * .8, s * .68], -90, 90, fill=(120, 90, 60, 255), width=6)
        for k in range(3):
            d.arc([s * (.3 + k * .1), s * .12, s * (.4 + k * .1), s * .32], 200, 340, fill=(170, 170, 180, 255), width=4)
    elif kind == 'sandwich':
        d.polygon([(s * .2, s * .7), (s * .8, s * .7), (s * .5, s * .22)], fill=(240, 200, 130, 255), outline=(150, 100, 50, 255))
        d.polygon([(s * .27, s * .62), (s * .73, s * .62), (s * .5, s * .3)], fill=(200, 40, 70, 255))
    elif kind == 'list':
        pass
    return im


def bedtime_card(crossed=False):
    lines = ['1. Brush teeth', '2. Go to bed', '3. Eat a gulab jamun']
    w_, h_ = 520, 250
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w_ - 1, h_ - 1], fill=(255, 250, 225, 245), outline=(150, 100, 50, 255), width=5)
    d.text((w_ / 2, 34), "CHUTKI'S BEDTIME", font=S.pix(16), fill=(200, 60, 110, 255), anchor='mm')
    for i, l in enumerate(lines):
        d.text((30, 90 + i * 54), l, font=S.kalam(38), fill=(40, 40, 70, 255), anchor='lm')
    if crossed:
        d.line([(24, 200), (w_ - 30, 200)], fill=(220, 40, 40, 255), width=6)
        d.text((w_ - 60, 200), 'BUG', font=S.pix(16), fill=(220, 40, 40, 255), anchor='mm')
    return im


def lemon_tower(n):
    """n lemon blocks stacked two wide, as its own sprite. Returns (image, base centre x offset, base y)."""
    bs = 64
    sp = v.block_sprite('lemon', bs, int(0.28 * bs), int(0.5 * bs))
    rows = (n + 1) // 2
    w_, h_ = 2 * bs + sp.width, rows * bs + sp.height
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    for i in range(n):
        r, c = i // 2, i % 2
        im.alpha_composite(sp, (c * bs, h_ - sp.height - r * bs))
    return im, bs, h_


# ---------------------------------------------------------------- blocky shots
def back_props(ep, s, t, img, g, info):
    name = s['set']
    if name != 'ghati':
        if name == 'end':
            return
        return
    f = first(s)
    ev = ep.event_at(s, t)
    # night falls during the endless stir
    if f == 'j9':
        n8 = E(ep, s, 'n8')
        q = X.ease(X.prog(n8, t)) if t >= n8['t0'] else 0.0
        if q > 0:
            night = S.build('ghati_night')['bg'].copy()
            night.putalpha(night.getchannel('A').point(lambda a: int(a * q)))
            img.alpha_composite(night)
    if f == 'n2':
        j1, sq, cz, tp = E(ep, s, 'j1'), E(ep, s, 'squeeze'), E(ep, s, 'cz'), E(ep, s, 'topple')
        if t >= j1['t0'] + 0.6:
            n = int(min(30, (t - j1['t0'] - 0.6) * 4.5))
            tw, bs, th = lemon_tower(max(n, 1))
            bx, by = g.at(10.8, 13.0)
            ang = 0.0
            if t >= cz['t0']:
                ang = 5 * math.sin((t - cz['t0']) * 9)
            if t >= tp['t0']:
                ang = -ease_in(X.prog(tp, t)) * 75
            rot = tw.rotate(ang, expand=True, resample=Image.BICUBIC, center=(bs, th))
            # keep the base corner in place: rotate about (bs, th) and re-anchor
            ox, oy = bx - bs, by - th
            cx, cy = tw.width / 2, tw.height / 2
            dx, dy = (rot.width - tw.width) / 2, (rot.height - tw.height) / 2
            img.alpha_composite(rot, (int(ox - dx), int(oy - dy)))
            X.rec('prop', 'lemons', (ox - dx, max(oy - dy, 0), ox - dx + rot.width, oy - dy + rot.height))
        return
    if f == 'n4':
        for (x, z) in [(2.0, 9.5), (7.6, 11.0), (10.2, 7.0), (5.0, 13.0), (13.0, 12.0)]:
            sx, sy = g.at(x, z)
            X.put_block(img, g, sx - 20, sy, 0, 'lemon', size=40)
        return
    if f == 'm2':
        steps = list(CHUTKI_STEPS)
        hi = -1
        for i, k in enumerate(['j3', 'j4', 'j5']):
            if after(ep, s, k, t):
                hi = i
        if t < E(ep, s, 'c4')['t0']:
            steps = []
        elif t < E(ep, s, 'c4')['t1']:
            steps = steps[:1 + int(X.prog(E(ep, s, 'c4'), t) * 5)]
        red = 2 if after(ep, s, 'm3', t) else -1
        if steps:
            put_scroll(img, scroll(steps, hi=hi if red < 0 else -1, red=red))
        else:
            put_scroll(img, scroll(['', '', '', '', '']))
        return
    if f == 'n6':
        ks = ['k4', 'k5', 'k6', 'k7', 'k8', 'k9', 'k10']
        steps = []
        for i, k in enumerate(ks):
            e = E(ep, s, k)
            if t >= e['t0'] + 0.2:
                steps.append(KABIR_STEPS[i])
        hi = len(steps) - 1 if steps and t < E(ep, s, 'k10')['t1'] else -1
        glow = 0.0
        p4 = E(ep, s, 'p4')
        if t >= p4['t0']:
            glow = 0.6 + 0.4 * math.sin(t * 6)
        put_scroll(img, scroll(steps + [''] * (7 - len(steps)), hi=hi, glow=glow), SCROLL_XY[0])
        return
    if f == 'g1':
        sw = E(ep, s, 'swap')
        q = X.ease(X.prog(sw, t)) if t >= sw['t0'] else 0.0
        steps = KABIR_STEPS if q < 0.5 else [KABIR_STEPS[6]] + KABIR_STEPS[:6]
        red = 0 if after(ep, s, 'c6', t) else -1
        hi = 0 if after(ep, s, 'j6', t) and red < 0 else -1
        sp = scroll(steps, hi=hi, red=red)
        x, y = SCROLL_XY[0], SCROLL_XY[1]
        if 0 < q < 1:   # the scroll shakes while the Gadbads shuffle it
            x += 10 * math.sin(t * 40)
        put_scroll(img, sp, x, y)
        g1 = E(ep, s, 'g1')
        if t >= g1['t0']:
            pts = [(x + 40, y + 30), (x + 420, y + 60), (x + 220, y + 380), (x + 440, y + 320)]
            for i, (px, py) in enumerate(pts):
                if t < g1['t0'] + i * 0.2:
                    continue
                hop = abs(math.sin((t - g1['t0']) * 6 + i)) * 26
                sp_, (ax, ay) = X.sprite('gadbad', 0.5 if (t * 6 + i) % 1 < 0.5 else 0, False, 0.0, 0.0, int(t * 8), 0.6, i)
                img.alpha_composite(sp_, (int(px - ax), int(py - ay - hop)))
        # the empty glass carried to the Oont
        j6 = E(ep, s, 'j6')
        if t >= j6['t0'] + 0.8:
            jx, jt, _ = head(ep, s, 'jeebo', t)
            ox, ot, _ = head(ep, s, 'oont', t)
            p = min(1.0, (t - j6['t0'] - 0.8) / 0.9)
            gx, gy = jx + (ox - 60 - jx) * X.ease(p), (jt + 140) + (ot + 120 - jt - 140) * X.ease(p) - 80 * math.sin(p * math.pi)
            X.paste_center(img, glass(0.0, 56), gx, gy)
        return
    if f == 'n7':
        steps = list(KABIR_STEPS)
        k12 = E(ep, s, 'k12')
        if t >= k12['t0'] + 0.8:
            steps[4] = SUGAR_FIX
        hi = 4 if after(ep, s, 'j7', t) else -1
        red = 4 if after(ep, s, 'k11', t) and t < k12['t0'] + 0.8 else -1
        put_scroll(img, scroll(steps, hi=hi if red < 0 else -1, red=red, done=range(4) if hi == 4 else ()),
                   SCROLL_XY[0])
        return
    if f == 'j9':
        steps = list(KABIR_STEPS)
        steps[4] = SUGAR_FIX
        k13 = E(ep, s, 'k13')
        if t >= k13['t0'] + 1.0:
            steps[5] = STIR_FIX
        red = 5 if after(ep, s, 'j10', t) and t < k13['t0'] + 1.0 else -1
        put_scroll(img, scroll(steps, hi=5 if red < 0 else -1, red=red, done=range(5)), SCROLL_XY[0])
        return
    if f == 'n9':
        steps = list(KABIR_STEPS)
        steps[4], steps[5] = SUGAR_FIX, STIR_FIX
        run = E(ep, s, 'run')
        k = -1
        if t >= run['t0']:
            k = min(6, int(X.prog(run, t) * 7))
        glow = 0.7 + 0.3 * math.sin(t * 5)
        m8 = E(ep, s, 'm8')
        if t < m8['t1'] + 0.3:
            put_scroll(img, scroll(steps, hi=k if t < run['t1'] else -1, done=range(k if t < run['t1'] else 7), glow=glow),
                       SCROLL_XY[0])
        else:
            put_scroll(img, scroll(steps, done=range(7), glow=glow), SCROLL_XY[0])
        # a hundred glasses, in rows on the sand behind
        if t >= run['t1'] - 0.3:
            n = int(min(100, (t - run['t1'] + 0.3) * 160))
            for i in range(n):
                r, c = i // 20, i % 20
                gx, gy = g.at(-1.0 + c * 0.8, 15.5 - r * 0.7)
                img.alpha_composite(glass(0.85, 28), (int(gx - 16), int(gy - 42)))
        # the Gadbads, caught under a Sandook chest
        g2 = E(ep, s, 'g2')
        if t >= g2['t0'] - 0.3:
            cx, cy = g.at(13.6, 13.0)
            q = min(1.0, (t - g2['t0'] + 0.3) / 0.4)
            ch = v.block_sprite('blue', 90, 25, 45)
            img.alpha_composite(ch, (int(cx - 45), int(cy - 90 - (1 - q) * 400)))
            if q >= 1:
                d = ImageDraw.Draw(img)
                for k_ in (0, 1):
                    ex = cx - 22 + k_ * 30
                    d.rectangle([ex, cy - 14, ex + 14, cy - 4], fill=(240, 225, 255, 255))
        return


def ease_in(x):
    x = min(max(x, 0.0), 1.0)
    return x * x


def front_props(ep, s, t, img, g, info):
    if s['set'] != 'ghati':
        return
    f = first(s)
    if f == 'm2':
        # sugar on the Oont's head
        j3 = E(ep, s, 'j3')
        if t >= j3['t0'] + 0.5:
            ox, ot, _ = head(ep, s, 'oont', t)
            hx, hy = ox - 70, ot + 10
            p = min(1.0, (t - j3['t0'] - 0.5) / 0.8)
            d = ImageDraw.Draw(img)
            rng = random.Random(3)
            if p < 1:
                for k in range(40):
                    x = hx + rng.uniform(-50, 50)
                    y = hy - 260 + ((t * 600 + k * 37) % 260)
                    d.rectangle([x, y, x + 6, y + 6], fill=(255, 255, 255, 255))
            pile = int(6 * p)
            for k in range(pile):
                d.rectangle([hx - 45 + k * 6, hy - 10 - k * 3, hx + 45 - k * 6, hy - k * 3], fill=(255, 255, 255, 255),
                            outline=(210, 210, 220, 255))
        # lemon squirt into Kabir's eye
        j4 = E(ep, s, 'j4')
        k3 = E(ep, s, 'k3')
        if j4['t0'] + 0.6 <= t < k3['t1']:
            jx, jt, _ = head(ep, s, 'jeebo', t)
            kx, kt, _ = head(ep, s, 'kabir', t)
            p = min(1.0, (t - j4['t0'] - 0.6) / 0.35)
            d = ImageDraw.Draw(img)
            sx, sy = jx - 40, jt + 120
            ex, ey = kx + 20, kt + 70
            for k in range(12):
                q = k / 12 * p
                x = sx + (ex - sx) * q
                y = sy + (ey - sy) * q - 120 * math.sin(q * math.pi)
                d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(250, 235, 90, 255))
            if p >= 1:
                for k in range(6):
                    a = k / 6 * math.tau + t * 3
                    d.rectangle([ex + 40 * math.cos(a) - 5, ey + 40 * math.sin(a) - 5, ex + 40 * math.cos(a) + 5,
                                 ey + 40 * math.sin(a) + 5], fill=(250, 235, 90, 255))
        # a bucket of water over Mausa-ji, who stays dripping
        j5 = E(ep, s, 'j5')
        if t >= j5['t0'] + 0.5:
            mx, mt, mf = head(ep, s, 'mausa', t)
            p = min(1.0, (t - j5['t0'] - 0.5) / 0.6)
            d = ImageDraw.Draw(img)
            if p < 1:
                bx, by = mx, mt - 120
                d.polygon([(bx - 50, by - 40), (bx + 50, by - 40), (bx + 38, by + 30), (bx - 38, by + 30)],
                          fill=(110, 140, 170, 255), outline=(50, 60, 80, 255))
                for k in range(10):
                    x = bx - 40 + k * 9
                    d.line([(x, by + 30), (x, by + 30 + 200 * p)], fill=(120, 190, 255, 220), width=5)
            else:
                rng = random.Random(int(t * 6))
                for k in range(6):
                    x = mx + rng.uniform(-70, 70)
                    y = mt + rng.uniform(40, (mf - mt) * 0.9)
                    d.rectangle([x, y, x + 8, y + 14], fill=(120, 190, 255, 230))
        return
    if f == 'n7':
        # the sugar mountain on the stall
        pr = E(ep, s, 'pour')
        if t >= pr['t0']:
            k12 = E(ep, s, 'k12')
            n = int(min(15, (t - pr['t0']) * 12))
            if t >= k12['t1'] - 0.2:
                n = max(0, 15 - int((t - k12['t1'] + 0.2) * 20))
            bx, by = g.at(10.0, 13.0)
            for r in range(5):
                for c in range(5 - r):
                    if r * 5 + c >= n:
                        break
                    sp = v.block_sprite('white', 46, 13, 23)
                    img.alpha_composite(sp, (int(bx - 115 + c * 46 + r * 23), int(by - 46 * (r + 1) - 23)))
            if n:
                X.rec('prop', 'sugar', (bx - 115, by - 46 * 5 - 23, bx + 115, by))
        return
    if f == 'j9':
        # Jeebo's spoon whirling in the glass
        jx, jt, jf = head(ep, s, 'jeebo', t)
        gx, gy = jx + 120, jf - 150
        X.paste_center(img, glass(0.8, 70, True), gx, gy)
        k13 = E(ep, s, 'k13')
        d = ImageDraw.Draw(img)
        if t < k13['t1'] + 0.6:
            a = t * 14
            d.line([(gx, gy - 10), (gx + 30 * math.cos(a), gy - 90 + 10 * math.sin(a))], fill=(180, 180, 190, 255), width=8)
            for k in range(3):
                r = 18 + k * 10
                d.arc([gx - r, gy - r / 2, gx + r, gy + r / 2], (a * 60 + k * 120) % 360, (a * 60 + k * 120 + 200) % 360,
                      fill=(255, 255, 255, 200), width=3)
        X.rec('prop', 'glass', (gx - 40, gy - 50, gx + 40, gy + 50))
        return
    if f == 'n9':
        o4 = E(ep, s, 'o4')
        if t >= o4['t0'] - 0.3:
            ox, ot, _ = head(ep, s, 'oont', t)
            X.paste_center(img, glass(max(0.0, 0.9 - (t - o4['t0']) * 0.4), 64), ox - 150, ot + 90)
            if t < o4['t1']:
                X.bubble(img, ox - 40, ot - 70, 'AAH!', 44)
        hm = E(ep, s, 'home')
        if t >= hm['t0']:
            img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * X.ease(X.prog(hm, t))))))
        return


def pose(ep, s, who, t, x, y, bl, arm):
    if s['set'] != 'ghati':
        return x, y, bl, arm
    f = first(s)
    if f == 'j9' and who == 'jeebo':
        arm = 0.5 + 0.5 * math.sin(t * 14)
    if f == 'm2' and who == 'kabir':
        k3 = E(ep, s, 'k3')
        if t >= k3['t0'] - 0.2:
            bl, arm = True, 1.0     # one hand over his stinging eye
    if f == 'n6' and who == 'kabir':
        arm = 0.6 + 0.3 * math.sin(t * 8)
    if f == 'n2' and who in ('kabir', 'chutki', 'mausa'):
        cz = E(ep, s, 'cz')
        if t >= cz['t0']:
            y -= abs(math.sin(t * 16)) * 10
    if f == 'n9' and who == 'oont':
        o4 = E(ep, s, 'o4')
        if o4['t0'] <= t < o4['t1']:
            y -= abs(math.sin(t * 8)) * 12
    return x, y, bl, arm


def overlay(ep, s, t, img, text):
    """After the camera: the cliffhanger goes dark, with a few lemons rolling in the black."""
    if s['set'] == 'ghati' and first(s) == 'n2':
        tp, dk = E(ep, s, 'topple'), E(ep, s, 'dark')
        if t >= tp['t0'] + (tp['t1'] - tp['t0']) * 0.55:
            q = min(1.0, (t - tp['t0'] - (tp['t1'] - tp['t0']) * 0.55) / 0.35)
            img = img.copy()
            img.alpha_composite(Image.new('RGBA', (W, H), (8, 6, 4, int(255 * q))))
            if q >= 1:
                rng = random.Random(4)
                for k in range(5):
                    p = t - dk['t0']
                    x = rng.uniform(150, 900) + p * rng.uniform(-80, 80)
                    y = rng.uniform(700, 1300)
                    sp = v.block_sprite('lemon', 40, 11, 20)
                    sp = sp.copy(); sp.putalpha(sp.getchannel('A').point(lambda a: int(a * 0.5)))
                    img.alpha_composite(sp, (int(x), int(y)))
    return img


# ---------------------------------------------------------------- the real shop
def note(lines, title, big=False):
    s_ = 1.0 if big else 0.6
    w_, h_ = int(420 * s_), int(390 * s_)
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w_ - 1, h_ - 1], fill=(255, 245, 150, 255), outline=(200, 170, 60, 255), width=5)
    d.ellipse([w_ / 2 - 14, 8, w_ / 2 + 14, 36], fill=(220, 50, 50, 255))
    d.text((w_ / 2, 90 * s_), title, font=S.pix(int(34 * s_)), fill=(200, 50, 50, 255), anchor='mm')
    for j, l in enumerate(lines):
        d.text((w_ / 2, (165 + j * 62) * s_), l, font=S.kalam(int(50 * s_)), fill=(40, 40, 70, 255), anchor='mm')
    return im


def real_back(ep, s, t, img, info):
    name = s['set']
    ev = ep.event_at(s, t)
    if name == 'board':
        e = E(ep, s, 'pin')
        k = X.ease(X.prog(e, t, 0.5))
        n_ = note(['How do you teach', 'a computer to do', 'something NEW?'], 'BUG #2', True)
        x0, y0, x1, y1 = info['page']
        X.paste_center(img, n_.rotate(3, expand=True, resample=Image.BICUBIC), (x0 + x1) / 2, (y0 + y1) / 2 - (1 - k) * 80,
                       alpha=k)
        return
    rect = info['screen']
    if name in ('shop', 'pull'):
        mode, p = 'off', 0.0
        bl = E(ep, s, 'blip')
        if name == 'pull':
            mode, p = 'glow', 1.0
        elif bl and t >= bl['t0']:
            mode = 'pixel'
            if ev and ev.get('who') == 'pixel' and ev['kind'] == 'say':
                p = X.actor_state(ep, dict(s, cast={'pixel': (0, 0)}), 'pixel', t, ev)[0]
            if t < bl['t1'] and int(t * 8) % 2:
                mode = 'off'
        X.screen_draw(img, rect, t, mode, p)
        if name == 'shop':
            # the heatwave: a big thermometer label by the window, and sweat drops on the kids
            n1 = E(ep, s, 'n1')
            if t >= n1['t0']:
                X.pop_in(img, X.label('45\u00b0C', 54, (255, 255, 255), (220, 70, 50, 240), 'pix', (14, 20), 18), 860, 420,
                         t, n1['t0'] + 0.6)
        return
    if name == 'shop2':
        X.screen_draw(img, rect, t, 'off', 0)
        return
    if name == 'try':
        X.screen_draw(img, rect, t, 'off', 0)
        return


def real_front(ep, s, t, img, info):
    name = s['set']
    if name == 'shop':
        d = ImageDraw.Draw(img)
        rng = random.Random(int(t * 3))
        for who in ('kabir', 'chutki'):
            if who in s['cast']:
                x, y, k = s['cast'][who]
                for q in range(2):
                    dx = rng.uniform(-60, 60)
                    dy = -340 * k + ((t * 160 + q * 90) % 140)
                    d.ellipse([x + dx - 7, y + dy - 10, x + dx + 7, y + dy + 10], fill=(140, 200, 255, 230))
        m1 = E(ep, s, 'm1')
        if m1 and t >= m1['t0'] + (m1['t1'] - m1['t0']) * 0.5:
            # the screen starts to pull: a glow ring around the monitor
            x0, y0, x1, y1 = info['screen']
            q = X.prog(m1, t)
            ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(ov).rectangle([x0 - 40 * q, y0 - 40 * q, x1 + 40 * q, y1 + 40 * q], outline=(150, 255, 200, 200),
                                         width=18)
            img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(10)))
        return img
    if name == 'pull':
        return pull_frame(ep, s, t, img, None, info)
    if name == 'shop2':
        r1 = E(ep, s, 'r1')
        if r1['t0'] <= t < E(ep, s, 'k15')['t1']:
            X.pop_in(img, emoji_icon('chai', 170), 200, 840, t, r1['t0'] + 0.3)
        p7 = E(ep, s, 'p7')
        if p7['t0'] <= t < p7['t1'] + 0.6:
            for i, kind in enumerate(['map', 'washer', 'brush']):
                X.pop_in(img, emoji_icon(kind, 150), 280 + i * 260, 830, t, p7['t0'] + (p7['t1'] - p7['t0']) * (0.12 + i * 0.3))
        c12 = E(ep, s, 'c12')
        if t >= c12['t0'] + 0.3:
            X.pop_in(img, bedtime_card(crossed=after(ep, s, 'k16', t)), 540, 840, t, c12['t0'] + 0.3)
        return img
    if name == 'try':
        k17 = E(ep, s, 'k17')
        if t >= k17['t0'] + 1.0:
            X.pop_in(img, emoji_icon('sandwich', 190), 540, 850, t, k17['t0'] + 1.0)
        return img
    return img


def pull_frame(ep, s, t, img, g, info):
    """The heatwave shop breaks into blocks and pours into the glowing screen, then a white flash."""
    fall = E(ep, s, 'fall')
    p = max(0.0, t - fall['t0']) * 2.0 / max(fall['t1'] - fall['t0'], 1.0)
    base = img.copy()
    out = Image.new('RGBA', (W, H), (12, 10, 30, 255))
    rect = info['screen']
    cx, cy = (rect[0] + rect[2]) / 2, (rect[1] + rect[3]) / 2
    d = ImageDraw.Draw(out)
    rng = random.Random(1)
    for k in range(90):
        a = rng.uniform(0, math.tau)
        sp_ = rng.uniform(0.6, 1.4)
        r = ((t * 260 * sp_ + k * 37) % 1200)
        sz = 6 + r * 0.05
        c = rng.choice([(255, 230, 90), (255, 200, 80), (150, 255, 150), (255, 170, 90), (250, 240, 140)])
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
            k_ = max(0.0, 1 - q)   # tiles fly INTO the screen this time
            if k_ <= 0.05:
                continue
            tx = cx + (bx - cx) * k_
            ty = cy + (by - cy) * k_
            tile = base.crop((bx, by, bx + T, by + T)).rotate(rng.uniform(-180, 180) * min(q, 1), expand=False)
            tile = tile.resize((max(1, int(T * k_)), max(1, int(T * k_))))
            out.alpha_composite(tile, (int(tx), int(ty)))
    end = s['t1'] - 0.45
    if t > end:
        out.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * X.ease((t - end) / 0.45)))))
    return out


# ---------------------------------------------------------------- sounds
def cue_events(ep):
    out = []
    for s in ep.shots:
        ev = {e.get('lid') or e.get('name'): e for e in s['events']}
        n = s['set']
        f = first(s)
        if n == 'shop':
            out.append((ev['blip']['t0'], 'glitch'))
            out.append((ev['blip']['t0'] + 0.5, 'pop'))
            out.append((ev['m1']['t1'] - 0.4, 'sparkle'))
        if 'pin' in ev:
            out.append((ev['pin']['t0'] + 0.4, 'thunk'))
        if n == 'pull':
            out.append((ev['fall']['t0'], 'crumble'))
            out.append((ev['fall']['t0'] + 0.3, 'whoosh'))
        if n == 'ghati' and f == 'n2':
            for i in range(3):
                out.append((s['t0'] + 0.2 + 0.25 * i + 0.55, 'land'))
            j1 = ev['j1']
            for i in range(26):
                out.append((j1['t0'] + 0.6 + i / 4.5, 'place'))
            out.append((ev['topple']['t0'], 'crumble'))
            out.append((ev['topple']['t0'] + 0.6, 'thunk'))
        if n == 'ghati' and f == 'm2':
            out.append((ev['j3']['t0'] + 0.5, 'whoosh'))
            out.append((ev['j4']['t0'] + 0.6, 'pop'))
            out.append((ev['j5']['t0'] + 0.5, 'whoosh'))
            out.append((ev['j5']['t0'] + 1.0, 'land'))
        if n == 'ghati' and f == 'n6':
            for k in ('k4', 'k5', 'k6', 'k7', 'k8', 'k9', 'k10'):
                out.append((ev[k]['t0'] + 0.2, 'blip'))
            out.append((ev['p4']['t0'], 'ding'))
        if n == 'ghati' and f == 'g1':
            out.append((ev['g1']['t0'], 'glitch'))
            out.append((ev['swap']['t0'], 'glitch'))
            out.append((ev['p5']['t0'], 'glitch'))
        if n == 'ghati' and f == 'n7':
            for i in range(15):
                out.append((ev['pour']['t0'] + i / 12, 'place'))
            out.append((ev['k12']['t1'], 'ding'))
        if n == 'ghati' and f == 'j9':
            out.append((ev['j9']['t1'], 'whirr'))
            out.append((ev['p6']['t0'], 'glitch'))
            out.append((ev['k13']['t1'] + 0.2, 'ding'))
        if n == 'ghati' and f == 'n9':
            out.append((ev['n9']['t0'] + 0.3, 'sparkle'))
            for i in range(7):
                out.append((ev['run']['t0'] + i * ev['run']['t1'] / 1e9 + i * 0.2, 'blip'))
            out.append((ev['run']['t1'], 'coin'))
            out.append((ev['g2']['t0'] - 0.3, 'thunk'))
            out.append((ev['home']['t0'], 'whoosh'))
        if n == 'shop2':
            out.append((ev['r1']['t0'] + 0.3, 'pop'))
            p7 = ev['p7']
            for i in range(3):
                out.append((p7['t0'] + (p7['t1'] - p7['t0']) * (0.12 + i * 0.3), 'pop'))
            out.append((ev['c12']['t0'] + 0.3, 'pop'))
            out.append((ev['k16']['t0'], 'glitch'))
        if n == 'try':
            out.append((ev['k17']['t0'] + 1.0, 'pop'))
        if n == 'words':
            for lid in ('p9', 'p10', 'p11', 'p12'):
                out.append((ev[lid]['t0'], 'blip'))
            out.append((ev['source']['t0'] + 0.3, 'thunk'))
        if n == 'title':
            out.append((s['t0'] + 0.3, 'sparkle'))
        if n == 'end':
            out.append((ev['end']['t0'], 'sparkle'))
    return out


def poster_t(ep):
    s = next(s for s in ep.shots if s['set'] == 'ghati' and first(s) == 'n9')
    return ep.ev(s, 'run')['t1'] + 1.2
