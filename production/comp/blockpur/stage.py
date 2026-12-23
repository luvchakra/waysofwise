"""Staging kit for The Ways of Computers (Intermediate and Advanced): scenes are described as data in story_<id>.py.

render.py uses this module as the episode hook whenever there is no ep_<id>.py. A shot may carry:
  props=[P(...), ...]   pictures that appear, move and change on cue (see P)
  acts={who: [...]}     small acting beats of blocky actors: ('hop', ref), ('hide', ref), ('show', ref),
                        ('to', ref, dx, dy, secs), ('flip', ref), ('tilt', ref, degrees), ('shake', ref, secs)
  tint=[(ref, (r, g, b, a)), ...]   a colour wash over the set (night, storm, alarm), cross-faded at each ref
  grey=[(ref, 0..1), ...]           colour drains out of the picture and comes back
  sfx=[(ref, 'pop'), ...]           extra sounds
  poster='ref'          the shot and moment used for the episode's cover picture
A ref is a moment: 'n1' (when that line or beat starts), 'n1+0.5', 'n1.end', 'n1.end-0.3', 'n1@word' (when the word is
about said), 'n1@word#2' (its second use), 'start', or None (the shot's start).

Safe areas (production/safe-zones.json): in Blockpur put props at x 130..860, y 500..1120 (heads start about y 1180);
in the real shop the wall panel area is about x 130..860, y 470..820; art 'screen' fills the PC screen.
Props on layer 'back' are recorded for scene_guard, so an actor standing in front of one fails the check.
"""
import functools, math, random, re
from PIL import Image, ImageDraw, ImageEnhance
import icons
import sets as S
import voxel as v

X = None            # render.py, set by render.Ep
W, H = v.W, v.H
INK = (46, 38, 60)


# ---------------------------------------------------------------- moments
def when(ep, s, ref):
    """Seconds (episode time) of a ref in shot s."""
    if ref is None or ref == 'start':
        return s['t0']
    if isinstance(ref, (int, float)):
        return s['t0'] + ref
    m = re.fullmatch(r"([A-Za-z]\w*?)(\.end)?(?:@([^#+]+)(?:#(\d))?)?([+-][\d.]+)?", ref)
    if not m:
        raise ValueError(f'bad moment {ref!r}')
    key, end, word, nth, off = m.groups()
    if key == 'start':
        base = s['t0']
    else:
        e = ep.ev(s, key)
        if e is None:
            raise KeyError(f"{ep.id}: no line or beat {key!r} in shot {s['i']}")
        base = e['t1'] if end else e['t0']
        if word:
            txt, i = e['text'].lower(), -1
            for _ in range(int(nth or 1)):
                i = txt.find(word.lower(), i + 1)
            if i < 0:
                raise KeyError(f'{ep.id} {key}: {word!r} is not said')
            base = e['t0'] + (e['t1'] - e['t0']) * i / max(len(txt), 1)
    return base + float(off or 0)


def ramp(ep, s, keys, t, d=0.5):
    """Value of a list of (ref, value) steps at time t, eased over d seconds. Values: numbers or tuples."""
    cur = None
    for ref, val in keys:
        t0 = when(ep, s, ref)
        if cur is None:
            cur = val if t >= t0 or ref in (None, 'start') else (tuple(0 for _ in val) if isinstance(val, tuple) else 0)
            if ref in (None, 'start'):
                continue
        if t < t0:
            break
        k = X.ease((t - t0) / d)
        base = _prev(keys, ref, val)
        cur = tuple(a + (b - a) * k for a, b in zip(base, val)) if isinstance(val, tuple) else base + (val - base) * k
    return cur


def _prev(keys, ref, val):
    i = [r for r, _ in keys].index(ref)
    if i:
        return keys[i - 1][1]
    return tuple(val[:3]) + (0,) if isinstance(val, tuple) else 0


# ---------------------------------------------------------------- art: every picture is a hashable tuple, drawn once
FN = {'fred': S.fred, 'baloo': S.baloo, 'pix': S.pix, 'kalam': S.kalam}
CODE = {'kw': (255, 150, 200), 'str': (170, 235, 140), 'num': (255, 200, 110), 'txt': (225, 235, 255), 'tag': (120, 210, 255)}
KW = {'print', 'while', 'for', 'in', 'if', 'and', 'or', 'not', 'def', 'True', 'False', 'append', 'remove', 'sort', 'len', 'AND', 'OR', 'NOT'}


def _tokens(line):
    if line.lstrip().startswith('<'):
        return [(m, CODE['tag'] if m.startswith('<') else CODE['txt']) for m in re.findall(r'<[^>]*>?|[^<]+', line)]
    out = []
    for m in re.findall(r'"[^"]*"?|\w+|\s+|[^\w\s"]', line):
        out.append((m, CODE['str'] if m[0] == '"' else CODE['kw'] if m in KW else CODE['num'] if m.isdigit() else CODE['txt']))
    return out


def label(text, size=44, fg=(255, 255, 255), bg=(60, 50, 120, 235), font='fred', pad=(12, 24), radius=18):
    return X.label(text, size, fg, bg, font, pad, radius)


def icon(name, size=160):
    return icons.get(name, size)


def tag(name, text, size=150, fg=(255, 255, 255), bg=(60, 50, 120, 235), ts=34):
    """An icon with a word under it."""
    ic, lb = icons.get(name, size), X.label(text, ts, fg, bg, 'fred', (6, 16), 14)
    w = max(ic.width, lb.width)
    im = Image.new('RGBA', (w, ic.height + lb.height + 6), (0, 0, 0, 0))
    im.alpha_composite(ic, ((w - ic.width) // 2, 0))
    im.alpha_composite(lb, ((w - lb.width) // 2, ic.height + 6))
    return im


def row(items, gap=16):
    """Several arts side by side: items is a tuple of art tuples (None leaves an empty slot of the first one's size)."""
    ims = [draw(a) if a else None for a in items]
    ref = next(i for i in ims if i is not None)
    ims = [i if i is not None else Image.new('RGBA', ref.size, (0, 0, 0, 0)) for i in ims]
    im = Image.new('RGBA', (sum(i.width for i in ims) + gap * (len(ims) - 1), max(i.height for i in ims)), (0, 0, 0, 0))
    x = 0
    for i in ims:
        im.alpha_composite(i, (x, (im.height - i.height) // 2))
        x += i.width + gap
    return im


def col(items, gap=14):
    ims = [draw(a) for a in items]
    im = Image.new('RGBA', (max(i.width for i in ims), sum(i.height for i in ims) + gap * (len(ims) - 1)), (0, 0, 0, 0))
    y = 0
    for i in ims:
        im.alpha_composite(i, ((im.width - i.width) // 2, y))
        y += i.height + gap
    return im


def code(lines, hi=-1, err=-1, title='', size=26, w=None, out=None, dim=()):
    """A code window. hi: glowing line; err: red line; out: the text it printed, on a green strip."""
    f = S.pix(size)
    lh, x0 = int(size * 1.95), 34
    tw = max([X._meas.textlength(l, font=f) for l in lines] + [X._meas.textlength(o, font=f) for o in (out or '').split('\n')])
    w_ = int(w or max(tw + x0 * 2, 420))
    top = 56
    oh = (30 + lh * len(out.split('\n'))) if out else 0
    h_ = top + 18 + lh * len(lines) + 14 + oh
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], 16, fill=(28, 30, 56, 248), outline=(120, 130, 200, 255), width=5)
    d.rounded_rectangle([0, 0, w_ - 1, top], 16, fill=(70, 78, 140, 255))
    for i, c in enumerate(((240, 90, 90), (250, 200, 80), (100, 210, 120))):
        d.rectangle([20 + i * 30, 20, 36 + i * 30, 36], fill=c)
    if title:
        d.text((w_ / 2 + 40, 30), title, font=S.pix(18), fill=(230, 235, 255), anchor='mm')
    for i, l in enumerate(lines):
        y = top + 18 + lh * i
        if i == hi:
            d.rectangle([8, y, w_ - 9, y + lh - 4], fill=(86, 96, 170, 255))
        if i == err:
            d.rectangle([8, y, w_ - 9, y + lh - 4], fill=(190, 50, 60, 255))
        x = x0
        for tok, c in _tokens(l):
            if i in dim:
                c = tuple(int(q * 0.45 + 30) for q in c)
            d.text((x, y + lh / 2), tok, font=f, fill=c, anchor='lm')
            x += X._meas.textlength(tok, font=f)
    if out:
        y = h_ - oh
        d.rectangle([8, y, w_ - 9, h_ - 12], fill=(24, 74, 50, 255))
        for i, o in enumerate(out.split('\n')):
            d.text((x0, y + 10 + lh * i + lh / 2), o, font=f, fill=(190, 255, 190), anchor='lm')
    return im


PAPER = {'paper': ((255, 250, 230, 248), (150, 110, 60), (60, 45, 40)), 'board': ((40, 92, 70, 250), (150, 100, 55), (245, 250, 240)),
         'phone': ((246, 248, 255, 255), (40, 44, 60), (40, 40, 66)), 'red': ((255, 232, 228, 250), (205, 60, 60), (110, 30, 30)),
         'blue': ((228, 240, 255, 250), (70, 110, 200), (30, 45, 90)), 'gold': ((255, 240, 190, 250), (200, 150, 40), (90, 60, 10))}


def card(title, rows, style='paper', hi=-1, size=40, w=None, font='fred', marks=()):
    """A paper, board or message card with a title and rows. marks: one icon name (or '') per row."""
    bg, edge, ink = PAPER[style]
    f, tf = FN[font](size), S.baloo(int(size * 1.15))
    lh = int(size * 1.42)
    mk = lh if marks else 0
    tw = max([X._meas.textlength(r_, font=f) + mk for r_ in rows] + [X._meas.textlength(title, font=tf)] + [60])
    w_ = int(w or tw + 72)
    top = 28 + (int(size * 1.5) if title else 0)
    h_ = top + lh * len(rows) + 26
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], 18, fill=bg, outline=edge + (255,), width=7)
    if title:
        d.text((w_ / 2, 24 + size * 0.75), title, font=tf, fill=edge if style != 'board' else (255, 225, 130), anchor='mm')
    for i, r_ in enumerate(rows):
        y = top + lh * i
        if i == hi:
            d.rounded_rectangle([16, y, w_ - 17, y + lh - 2], 10, fill=(255, 214, 90, 255) if style != 'board' else (90, 140, 90, 255))
        if marks and i < len(marks) and marks[i]:
            im.alpha_composite(icons.get(marks[i], lh - 8), (28, y + 3))
        d.text((36 + mk, y + lh / 2), r_, font=f, fill=ink, anchor='lm')
    return im


def table(head, rows, hi=None, n=99, size=34, colw=None, total=None):
    """A little table. hi: (row, col) or (row, None) glows; n: rows filled in so far."""
    f, hf = S.fred(size, 'SemiBold'), S.fred(size)
    cw = colw or tuple(int(max(X._meas.textlength(str(r_[c]), font=hf) for r_ in (head, *rows, *([total] if total else [])))) + 36 for c in range(len(head)))
    lh = int(size * 1.6)
    k = len(rows) + 1 + (1 if total else 0)
    im = Image.new('RGBA', (sum(cw) + 12, lh * k + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], 12, fill=(250, 251, 255, 250), outline=(60, 80, 150, 255), width=6)
    for i, r_ in enumerate((head, *rows, *([total] if total else []))):
        y, x = 6 + lh * i, 6
        last = total and i == k - 1
        for c, cell in enumerate(r_):
            glow = hi and i - 1 == hi[0] and hi[1] in (None, c)
            bg = (70, 100, 190) if i == 0 else (255, 214, 90) if glow else (215, 240, 215) if last else (250, 251, 255) if i % 2 else (232, 238, 252)
            d.rectangle([x, y, x + cw[c] - 2, y + lh - 2], fill=bg)
            if i == 0 or last or i <= n:
                d.text((x + cw[c] / 2, y + lh / 2 - 1), str(cell), font=hf if i == 0 or last else f, fill=(255, 255, 255) if i == 0 else (40, 40, 70), anchor='mm')
            x += cw[c]
    return im


def photo(who='chutki', caption='', size=260, mood='sleep', style=None):
    """A printed photo. who: a blocky person or an icon name."""
    im = Image.new('RGBA', (size, int(size * 1.12)), (252, 252, 248, 255))
    d = ImageDraw.Draw(im)
    b = size // 14
    d.rectangle([0, 0, size - 1, im.height - 1], outline=INK, width=max(2, size // 60))
    d.rectangle([b, b, size - b, size - b * 2], fill=(150, 205, 250))
    d.rectangle([b, int(size * .62), size - b, size - b * 2], fill=(110, 190, 100))
    inner = Image.new('RGBA', (size - 2 * b, size - 3 * b), (0, 0, 0, 0))
    if who in icons.ICONS:
        q = icons.get(who, int(size * .66))
        inner.alpha_composite(q, ((inner.width - q.width) // 2, (inner.height - q.height) // 2))
    else:
        for i, w_ in enumerate(who.split('+')):
            n = len(who.split('+'))
            sc = size / 260 * (1.45 if n == 1 else 0.95)
            sp, (ax, ay) = v.draw(w_, mouth=1.0 if mood == 'sleep' else 0.0, blinkk=mood == 'sleep', look=0, arm=0, t=0, scale=sc)
            cx, fy = inner.width * (i + 1) / (n + 1), inner.height * (1.52 if n == 1 else 1.02)
            x, y = int(cx - ax), int(fy - ay)
            sp = sp.crop((max(0, -x), max(0, -y), min(sp.width, inner.width - x), min(sp.height, inner.height - y)))
            inner.alpha_composite(sp, (max(0, x), max(0, y)))
    im.alpha_composite(inner, (b, b))
    if mood == 'sleep':
        for k in range(3):
            d.text((size * (.70 + k * .07), size * (.26 - k * .06)), 'z', font=S.baloo(int(size * (.11 + k * .02))), fill=(60, 60, 110), anchor='mm')
    if caption:
        d.text((size / 2, im.height - b * 1.2), caption, font=S.kalam(int(size * .11)), fill=INK, anchor='mm')
    return im


def browser(url, body=None, w=640, h=420, lock=True, hi=None, bad=False):
    """A web page window. body: an art tuple in the middle. hi: a part of the address that glows."""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 18, fill=(252, 252, 255, 255), outline=(200, 60, 60, 255) if bad else (70, 80, 130, 255), width=6)
    d.rounded_rectangle([0, 0, w - 1, 84], 18, fill=(200, 210, 235, 255))
    d.rounded_rectangle([20, 14, w - 20, 72], 24, fill=(255, 255, 255, 255))
    x = 36
    if lock:
        im.alpha_composite(icons.get('lock', 42), (30, 21))
        x = 82
    size = 38
    while X._meas.textlength(url, font=S.fred(size, 'SemiBold')) > w - x - 40:
        size -= 1
    f = S.fred(size, 'SemiBold')
    if hi:
        i = url.rindex(hi)
        a, b_ = X._meas.textlength(url[:i], font=f), X._meas.textlength(url[:i + len(hi)], font=f)
        d.rounded_rectangle([x + a - 4, 20, x + b_ + 4, 66], 8, fill=(255, 150, 140) if bad else (255, 220, 90))
    d.text((x, 43), url, font=f, fill=(40, 40, 66), anchor='lm')
    if body:
        b_ = draw(body)
        k = min(1, (w - 40) / b_.width, (h - 110) / b_.height)
        if k < 1:
            b_ = b_.resize((int(b_.width * k), int(b_.height * k)), Image.LANCZOS)
        im.alpha_composite(b_, ((w - b_.width) // 2, 88 + (h - 96 - b_.height) // 2))
    return im


def phone(rows, title='New message', btn='', w=360, style='plain', body=None):
    """A phone with a message. rows: lines of the message."""
    f = S.fred(34, 'SemiBold')
    h = 150 + 46 * len(rows) + (84 if btn else 0) + (draw(body).height + 10 if body else 0)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 34, fill=(40, 44, 60, 255))
    d.rounded_rectangle([14, 24, w - 14, h - 24], 14, fill=(250, 236, 190) if style == 'gold' else (244, 247, 255))
    d.rectangle([14, 34, w - 15, 84], fill=(214, 90, 60) if style == 'gold' else (90, 120, 210))
    d.text((w / 2, 58), title, font=S.fred(32), fill=(255, 255, 255), anchor='mm')
    y = 100
    if body:
        b_ = draw(body)
        im.alpha_composite(b_, ((w - b_.width) // 2, y))
        y += b_.height + 10
    for r_ in rows:
        d.text((w / 2, y + 23), r_, font=f, fill=(50, 40, 60), anchor='mm')
        y += 46
    if btn:
        d.rounded_rectangle([44, y + 8, w - 44, y + 70], 20, fill=(70, 170, 95), outline=(30, 90, 50), width=4)
        d.text((w / 2, y + 39), btn, font=S.fred(36), fill=(255, 255, 255), anchor='mm')
    return im


def packet(n, size=120, to='NANI', hot=False):
    im = icons.get('parcel', size).copy()
    d = ImageDraw.Draw(im)
    s = size
    d.rectangle([s * .16, s * .42, s * .84, s * .82], fill=(255, 226, 90) if hot else (255, 255, 250), outline=INK, width=max(2, s // 40))
    d.text((s / 2, s * .54), to, font=S.pix(int(s * .105)), fill=(90, 80, 110), anchor='mm')
    d.text((s / 2, s * .71), str(n), font=S.pix(int(s * .19)), fill=INK, anchor='mm')
    return im


def bulbs(bits, values=False, size=120, letters=''):
    """A row of light bulbs, '10011'; values adds 16 8 4 2 1 under them."""
    n = len(bits)
    im = Image.new('RGBA', (n * (size + 14), size + (62 if values else 0)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, b in enumerate(bits):
        x = i * (size + 14) + 7
        im.alpha_composite(icons.get('bulb' if b == '1' else 'bulb_off', size), (x, 0))
        if values:
            on = b == '1'
            d.rounded_rectangle([x + 8, size + 4, x + size - 8, size + 58], 12, fill=(255, 214, 80) if on else (75, 78, 105))
            d.text((x + size / 2, size + 32), str(2 ** (n - 1 - i)), font=S.fred(38), fill=INK if on else (170, 175, 195), anchor='mm')
    return im


def mirror(a, how='v'):
    return draw(a).transpose(Image.FLIP_TOP_BOTTOM if how == 'v' else Image.FLIP_LEFT_RIGHT)


def person(who, scale=1.2, mouth=0.0, blinkk=False, flip=False):
    sp, _ = v.draw(who, mouth=mouth, blinkk=blinkk, look=0, arm=0, t=0, scale=scale)
    bb = sp.getbbox()
    sp = sp.crop(bb)
    return sp.transpose(Image.FLIP_TOP_BOTTOM) if flip else sp


def over(a, b, dx=0, dy=0):
    """Art b on top of art a, its middle moved by (dx, dy)."""
    A, B = draw(a), draw(b)
    w, h = max(A.width, B.width + 2 * abs(dx)), max(A.height, B.height + 2 * abs(dy))
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    im.alpha_composite(A, ((w - A.width) // 2, (h - A.height) // 2))
    im.alpha_composite(B, ((w - B.width) // 2 + dx, (h - B.height) // 2 + dy))
    return im


def plates(n, w=190, red=0):
    """A stack of n steel plates, drawn front on; the lowest `red` ones carry a golden name."""
    h = 15
    im = Image.new('RGBA', (w + 8, n * h + 26), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i in range(n):
        y = im.height - 14 - i * h
        c = (233, 185, 73) if i < red else ((205, 210, 220) if i % 2 else (180, 186, 200))
        d.polygon([(4, y - 7), (w + 4, y - 7), (w - 14, y + 6), (22, y + 6)], fill=c + (255,), outline=(70, 74, 90, 255))
        d.line([(16, y - 4), (w - 40, y - 4)], fill=(250, 250, 255, 255), width=2)
    return im


def stall(sign, url, door=1.0, roof=(217, 72, 59), size=350):
    """A little bazaar shop with an awning, its web address and a door (1 = open, 0 = shut)."""
    w, h = size, int(size * 1.12)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([14, 70, w - 15, h - 1], fill=(250, 222, 170), outline=INK, width=6)
    for i in range(8):
        x = i * w / 8
        d.rectangle([x, 92, x + w / 8, 140], fill=roof if i % 2 else (252, 250, 240), outline=INK, width=2)
    d.rounded_rectangle([0, 0, w - 1, 88], 10, fill=(60, 70, 140), outline=INK, width=6)
    d.text((w / 2, 44), sign, font=S.pix(int(size * .072)), fill=(255, 240, 200), anchor='mm')
    x0, x1, y0, y1 = w * .34, w * .66, h * .5, h - 8
    d.rectangle([x0, y0, x1, y1], fill=(44, 36, 60), outline=INK, width=5)
    if door < 1:
        d.rectangle([x0, y0, x0 + (x1 - x0) * (1 - door), y1], fill=(140, 86, 44), outline=INK, width=5)
    f = S.fred(int(size * .105), 'SemiBold')
    d.rounded_rectangle([24, 146, w - 24, 146 + size * .14], 10, fill=(255, 255, 255), outline=INK, width=3)
    d.text((w / 2, 146 + size * .07), url, font=f, fill=(40, 40, 66), anchor='mm')
    return im


def page(big=False, flip=False, colour=(40, 40, 66), link=False, n=3, w=560):
    """The shop's web page while it is being made. n: how many pieces are in it so far."""
    im = Image.new('RGBA', (w, 330), (255, 255, 255, 255))
    d = ImageDraw.Draw(im)
    if n > 0:
        d.text((w / 2, 46 if not big else 80), 'Fix-It Point', font=S.baloo(98 if big else 62), fill=colour, anchor='mm')
    if n > 1:
        d.text((40, 150), 'We mend', font=S.fred(38, 'Medium'), fill=(60, 60, 80), anchor='lm')
        d.text((40, 196), 'radios and TVs!', font=S.fred(38, 'Medium'), fill=(60, 60, 80), anchor='lm')
    if n > 2:
        q = person('mausa', 0.75, flip=flip)
        im.alpha_composite(q, (w - q.width - 40, 320 - q.height))
    if link:
        d.rounded_rectangle([36, 240, 316, 304], 18, fill=(70, 170, 95))
        d.text((176, 272), 'Tap to visit', font=S.fred(38), fill=(255, 255, 255), anchor='mm')
    return im


def banner(name, size=400, paint=1.0):
    """A cloth banner with Chutki's peacock on it and a name at the bottom."""
    w, h = size, int(size * 1.3)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w - 1, 22], fill=(120, 78, 42), outline=INK, width=4)
    d.polygon([(16, 22), (w - 17, 22), (w - 17, h - 1), (w / 2, h - 36), (16, h - 1)], fill=(255, 246, 220), outline=INK, width=6)
    q = icons.get('peacock', int(size * .72))
    im.alpha_composite(q, ((w - q.width) // 2, 40))
    d.text((w / 2, h * .74), 'by ' + name if name else '', font=S.kalam(int(size * (.17 if len(name) > 5 else .14))), fill=(190, 50, 90), anchor='mm')
    return im


def wall(state='crack', w=620, h=330):
    """A brick wall with a crack, or the same wall mended by an update."""
    im = Image.new('RGBA', (w, h), (217, 201, 176, 255))
    d = ImageDraw.Draw(im)
    for j in range(h // 41 + 1):
        for i in range(-1, w // 90 + 2):
            x = i * 92 + (46 if j % 2 else 0)
            d.rectangle([x, j * 42, x + 86, j * 42 + 36], fill=(196, 87, 62) if (i * 3 + j) % 4 else (180, 76, 54))
    pts = [(300, 0), (330, 60), (290, 110), (345, 170), (305, 230), (340, 290), (320, 330)]
    if state == 'crack':
        d.line(pts, fill=(30, 20, 40), width=26)
        d.line([(345, 170), (410, 200)], fill=(30, 20, 40), width=14)
    else:
        for k in range(0, h, 55):
            d.rectangle([286, k, 372, k + 50], fill=(95, 185, 85), outline=(50, 130, 60), width=4)
    d.rectangle([0, 0, w - 1, h - 1], outline=INK, width=7)
    return im


def bars(rows, title='', w=620):
    """Named bars: rows = ((name, share 0..1, note), ...)."""
    im = Image.new('RGBA', (w, (70 if title else 16) + 84 * len(rows)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, im.height - 1], 18, fill=(250, 251, 255, 248), outline=(70, 80, 130), width=6)
    if title:
        d.text((w / 2, 40), title, font=S.baloo(42), fill=(70, 80, 130), anchor='mm')
    for i, (n, q, note) in enumerate(rows):
        y = (68 if title else 14) + 84 * i
        d.text((28, y + 34), n, font=S.fred(34, 'SemiBold'), fill=INK, anchor='lm')
        x0, x1 = 230, w - 150
        d.rounded_rectangle([x0, y + 12, x1, y + 58], 10, fill=(225, 229, 242))
        d.rounded_rectangle([x0, y + 12, x0 + max(24, (x1 - x0) * q), y + 58], 10, fill=(95, 185, 85) if q > .8 else (250, 200, 70) if q > .4 else (225, 90, 80))
        d.text((w - 78, y + 34), note, font=S.fred(34), fill=INK, anchor='mm')
    return im


def hut(colour=(236, 200, 140), n=3, flip=False, who='', size=360):
    """A little house built in n steps (walls, door and window, roof). flip: upside down. who: somebody at the window."""
    w, h = size, int(size * 1.05)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    q = size / 12
    if n >= 1:
        for r_ in range(7):
            for c in range(10):
                k = 1 - 0.07 * ((r_ * 3 + c * 5) % 3)
                x, y = q * (1 + c), h - q * (r_ + 1)
                d.rectangle([x, y, x + q, y + q], fill=tuple(int(a * k) for a in colour))
        d.rectangle([q, h - 7 * q, 11 * q, h - 1], outline=INK, width=5)
    if n >= 2:
        d.rectangle([2 * q, h - 5 * q, 4.6 * q, h - 3], fill=(140, 86, 44), outline=INK, width=5)
        d.rectangle([4 * q, h - 2.8 * q, 4.3 * q, h - 2.4 * q], fill=(255, 214, 80))
        d.rectangle([6 * q, h - 6 * q, 10 * q, h - 2 * q], fill=(150, 220, 255), outline=INK, width=6)
        if who:
            p_ = person(who, 0.62)
            p_ = p_.crop((0, 0, p_.width, p_.height // 2))
            k = min(3.8 * q / p_.width, 3.7 * q / p_.height)
            p_ = p_.resize((int(p_.width * k), int(p_.height * k)), Image.NEAREST)
            if flip:                        # the finished house is turned over, so turn the person first: they stay upright
                p_ = p_.transpose(Image.FLIP_TOP_BOTTOM)
            im.alpha_composite(p_, (int(8 * q - p_.width / 2), int(h - 2.1 * q - p_.height)))
    if n >= 3 or n < 0:                     # -1: only the roof
        for r_ in range(5):
            d.rectangle([q * r_ * 1.1, h - q * (7 + r_), w - q * r_ * 1.1 - 1, h - q * (6.2 + r_) + 4], fill=(205, 70, 62) if r_ % 2 else (226, 92, 78), outline=INK, width=4)
    return im.transpose(Image.FLIP_TOP_BOTTOM) if flip else im


def gate(door=0.0, sign='INPUT GATE', size=420, lights=''):
    """A stone gate. door: 0 shut .. 1 open. lights: one letter per lamp on top, t = green, f = red, - = off."""
    w, h = size, int(size * 0.95)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0, x1, y0 = w * .24, w * .76, h * .36
    d.rectangle([x0, y0, x1, h - 1], fill=(36, 30, 60))
    k = 1 - door
    if k > 0:
        for a, b in ((x0, x0 + (x1 - x0) / 2 * k), (x1 - (x1 - x0) / 2 * k, x1)):
            d.rectangle([a, y0, b, h - 1], fill=(150, 94, 50), outline=INK, width=5)
    for a, b in ((0, x0), (x1, w)):
        for i in range(8):
            y = y0 + (h - y0) * i / 8
            d.rectangle([a, y, b - 1, y + (h - y0) / 8], fill=(150, 154, 172) if i % 2 else (170, 174, 190), outline=(104, 108, 126), width=3)
    d.rectangle([0, h * .16, w - 1, y0], fill=(84, 92, 160), outline=INK, width=6)
    d.text((w / 2, h * .26), sign, font=S.pix(int(size * .058)), fill=(255, 240, 200), anchor='mm')
    for i, l in enumerate(lights):
        x = w / 2 + (i - (len(lights) - 1) / 2) * 76
        d.ellipse([x - 26, 4, x + 26, 56], fill={'t': (90, 220, 110), 'f': (235, 80, 80)}.get(l, (90, 94, 112)), outline=INK, width=5)
    return im


def boxes(n=6, size=64):
    """What a computer shows for letters it does not know: empty boxes."""
    im = Image.new('RGBA', (n * (size + 14), size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i in range(n):
        d.rectangle([i * (size + 14) + 6, 3, i * (size + 14) + size, size - 4], outline=(40, 40, 66), width=6)
    return im


ARTS = dict(stall=stall, page=page, banner=banner, wall=wall, bars=bars, label=label, icon=icon, tag=tag, row=row, col=col, code=code, card=card, table=table, photo=photo, browser=browser,
            phone=phone, packet=packet, bulbs=bulbs, mirror=mirror, person=person, over=over, plates=plates,
            hut=hut, gate=gate, boxes=boxes)


@functools.lru_cache(maxsize=600)
def _draw(name, args, kw):
    return ARTS[name](*args, **dict(kw))


def _hash(q):
    return tuple(_hash(i) for i in q) if isinstance(q, (list, tuple)) else q


def A(name, *args, **kw):
    """A picture as a hashable tuple: A('icon', 'mango', 160)."""
    return (name, _hash(args), tuple(sorted((k, _hash(q)) for k, q in kw.items())))


def draw(a):
    if isinstance(a, str):
        return icons.get(a, 160)
    return _draw(*a)


# ---------------------------------------------------------------- props
def P(art, at, on=None, off=None, move=(), then=(), anim='pop', sfx=None, layer='back', sway=0.0, bob=0.0, spin=0.0,
      scale=1.0, guard=True, out='fade'):
    """One picture on cue. art: A(...), an icon name, or a function f(img, t, u, ctx) drawing by itself (u = seconds shown).
    at (x, y) is its middle, or 'screen' (the PC screen). move=[(ref, (x, y), secs), ...]; then=[(ref, art), ...] swaps the
    picture. anim: pop, drop, left, right, fade, none. layer: back (behind the actors), front, over (over the camera)."""
    return dict(art=art, at=at, on=on, off=off, move=list(move), then=list(then), anim=anim, sfx=sfx, layer=layer, sway=sway,
                bob=bob, spin=spin, scale=scale, guard=guard, out=out)


def _pos(ep, s, p, t):
    x, y = p['at']
    for m in p['move']:
        ref, (nx, ny), secs = (*m, 0.7)[:3]
        t0 = when(ep, s, ref)
        if t < t0:
            break
        k = X.ease((t - t0) / secs)
        x, y = x + (nx - x) * k, y + (ny - y) * k
    return x, y


def _prop(ep, s, t, img, p, info):
    t0 = when(ep, s, p['on'])
    if t < t0:
        return
    gone = when(ep, s, p['off']) if p['off'] else None
    if gone is not None and t > gone + 0.35:
        return
    art = p['art']
    if callable(art):
        art(img, t, t - t0, dict(ep=ep, s=s, info=info, when=lambda r_: when(ep, s, r_), off=gone))
        return
    ch = t0
    for ref, a in p['then']:
        if t >= when(ep, s, ref):
            art, ch = a, when(ep, s, ref)
    if p['at'] == 'screen':
        rect = info.get('screen')
        if rect:
            rect = tuple(int(q) for q in rect)
            w, h = rect[2] - rect[0], rect[3] - rect[1]
            im = draw(art)
            k = min(w / im.width, h / im.height)
            img.paste((34, 40, 74, 255), rect)
            im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)
            X.paste_center(img, im, (rect[0] + rect[2]) / 2, (rect[1] + rect[3]) / 2)
        return
    im = draw(art)
    x, y = _pos(ep, s, p, t)
    u, alpha, k = t - t0, 1.0, p['scale']
    if p['anim'] == 'pop':
        k *= min(1, u / 0.22) * (1 + 0.14 * math.sin(min(u / 0.38, 1) * math.pi))
    elif p['anim'] == 'drop':
        q = min(1, u / 0.45)
        y -= (1 - q * q) * 380
        alpha = min(1, u / 0.2)
    elif p['anim'] in ('left', 'right'):
        x += (-1 if p['anim'] == 'left' else 1) * (1 - X.ease(u / 0.6)) * 900
    elif p['anim'] == 'fade':
        alpha = min(1, u / 0.4)
    if ch > t0 and t - ch < 0.3:
        k *= 1 + 0.08 * math.sin((t - ch) / 0.3 * math.pi)
    if gone is not None and t > gone:
        q = (t - gone) / 0.35
        if p['out'] == 'pop':
            k *= max(0.02, 1 - q)
        elif p['out'] == 'left':
            x -= 900 * q * q
        elif p['out'] == 'right':
            x += 900 * q * q
        else:
            alpha *= 1 - q
    if p['bob']:
        y += p['bob'] * math.sin(t * 2.6 + x * 0.01)
    if abs(k - 1) > 0.01:
        im = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.BILINEAR)
    ang = p['sway'] * math.sin(t * 2.2 + y * 0.01) + p['spin'] * u
    if abs(ang) > 0.3:
        im = im.rotate(ang, expand=True, resample=Image.BICUBIC)
    put(img, im, x, y, alpha)
    settled = u > 0.6 and gone is None and not (p['move'] and any(0 <= t - when(ep, s, m[0]) < (*m, 0.7)[2] for m in p['move']))
    if p['guard'] and p['layer'] == 'back' and settled:
        X.rec('prop', str(art)[:40], (x - im.width / 2, y - im.height / 2, x + im.width / 2, y + im.height / 2))


def put(img, im, cx, cy, alpha=1.0):
    """Paste centred, clipped at the picture's edges."""
    if alpha <= 0:
        return
    x, y = int(cx - im.width / 2), int(cy - im.height / 2)
    a, b = max(0, -x), max(0, -y)
    c, d = min(im.width, W - x), min(im.height, H - y)
    if c <= a or d <= b:
        return
    im = im.crop((a, b, c, d))
    if alpha < 1:
        im.putalpha(im.getchannel('A').point(lambda q: int(q * alpha)))
    img.alpha_composite(im, (x + a, y + b))


# ---------------------------------------------------------------- moving extras (use as art=)
def swarm(names, path, n=12, size=70, gap=0.25, dur=2.0, wob=20, loop=False):
    """Icons travelling one after another along a path of points."""
    pts = list(path)
    seg = [math.dist(a, b) for a, b in zip(pts, pts[1:])]

    def f(img, t, u, c):
        for i in range(n):
            q = (u - i * gap) / dur
            if loop:
                q %= 1
            if not 0 <= q <= 1:
                continue
            r_, k = q * sum(seg), 0
            while k < len(seg) - 1 and r_ > seg[k]:
                r_ -= seg[k]; k += 1
            z = r_ / max(seg[k], 1)
            x = pts[k][0] + (pts[k + 1][0] - pts[k][0]) * z
            y = pts[k][1] + (pts[k + 1][1] - pts[k][1]) * z + wob * math.sin(u * 5 + i)
            a = names[i % len(names)]
            put(img, icons.get(a, size) if isinstance(a, str) else draw(a), x, y)
    return f


def burst(names=('star', 'heart'), at=(500, 800), n=18, size=54, r0=460, secs=1.8):
    """A happy burst flying out from one point."""
    def f(img, t, u, c):
        if u > secs:
            return
        rng = random.Random(5)
        for i in range(n):
            a, q = rng.uniform(0, math.tau), u / secs
            r_ = r0 * rng.uniform(.5, 1) * (1 - (1 - q) ** 2)
            put(img, icons.get(names[i % len(names)], size), at[0] + r_ * math.cos(a), at[1] + r_ * math.sin(a) + 260 * q * q, 1 - q ** 3)
    return f


def bytes_rain(chars='01', col_=(120, 255, 190), box=(130, 520, 860, 1080), size=34):
    """Columns of ones and zeros streaming down."""
    def f(img, t, u, c):
        d = ImageDraw.Draw(img)
        for k, x in enumerate(range(box[0], box[2], size + 14)):
            rng = random.Random(k)
            for j in range(9):
                y = box[1] + ((j * (size + 26) + t * rng.uniform(70, 150) + rng.uniform(0, 400)) % (box[3] - box[1]))
                q = min(1, u) * (0.35 + 0.65 * math.sin((y - box[1]) / (box[3] - box[1]) * math.pi))
                ch = rng.choice(chars)
                d.text((x, y), ch, font=S.pix(size), fill=tuple(int(g * q + 30 * (1 - q)) for g in col_) + (255,), anchor='mm')
    return f


def rainfall(n=90, col_=(190, 220, 255, 170)):
    def f(img, t, u, c):
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        rng = random.Random(2)
        for _ in range(n):
            x, y0, sp = rng.uniform(0, W + 200), rng.uniform(0, H), rng.uniform(1300, 1900)
            y = (y0 + t * sp) % H
            d.line([(x, y), (x - 14, y + 60)], fill=col_, width=4)
        img.alpha_composite(ov)
    return f


# ---------------------------------------------------------------- hook interface (called by render.py)
def _props(ep, s, t, img, info, layer):
    for p in s.get('props') or ():
        if p['layer'] == layer:
            _prop(ep, s, t, img, p, info)


def _tint(ep, s, t, img):
    """Night, storm or alarm light: colours the set only, so faces and props stay bright and easy to see."""
    w = s.get('tint')
    if w:
        c = tuple(int(q) for q in ramp(ep, s, w, t, 0.6))
        if c[3] > 1:
            img.alpha_composite(Image.new('RGBA', (W, H), c))


def _wash(ep, s, t, img):
    g = s.get('grey')
    if g:
        k = ramp(ep, s, g, t, 0.8)
        if k > 0.01:
            img.paste(ImageEnhance.Color(img.convert('RGB')).enhance(1 - k).convert('RGBA'))


def back_props(ep, s, t, img, g, info):
    _tint(ep, s, t, img)
    _props(ep, s, t, img, info, 'back')


def front_props(ep, s, t, img, g, info):
    _props(ep, s, t, img, info, 'front')
    _wash(ep, s, t, img)


def real_back(ep, s, t, img, info):
    if s['set'] in ('shop', 'shop2', 'try', 'scan') and info.get('screen'):
        if not any(p['at'] == 'screen' for p in s.get('props') or ()):
            X.screen_draw(img, info['screen'], t, 'tower', 1.0)
    _tint(ep, s, t, img)
    _props(ep, s, t, img, info, 'back')


def real_front(ep, s, t, img, info):
    _props(ep, s, t, img, info, 'front')
    _wash(ep, s, t, img)
    return img


def overlay(ep, s, t, img, text):
    _props(ep, s, t, img, S.build('field') if s['set'] in ('end',) else {}, 'over')
    return img


def pose(ep, s, who, t, x, y, bl, arm):
    for a in (s.get('acts') or {}).get(who, ()):
        kind, t0 = a[0], when(ep, s, a[1])
        u = t - t0
        if kind == 'hop' and 0 <= u < 0.9:
            y -= abs(math.sin(u / 0.45 * math.pi)) * 70
        elif kind == 'to' and u > 0:
            k = X.ease(u / (a[4] if len(a) > 4 else 0.8))
            x, y = x + a[2] * k, y + a[3] * k
            if k < 1:
                y -= abs(math.sin(u * 11)) * 14
        elif kind == 'shake' and 0 <= u < a[2]:
            x += 9 * math.sin(u * 46)
        elif kind == 'arm' and 0 <= u < a[2]:
            arm = 1.0
        elif kind == 'sleep' and u >= 0:
            bl = True
    return x, y, bl, arm


def tweak(ep, s, who, t, sp, ax, ay):
    """Changes to the finished sprite of a blocky actor: hide / show, upside down, tilted."""
    vis = True
    for a in (s.get('acts') or {}).get(who, ()):
        t0 = when(ep, s, a[1])
        if a[0] == 'show' and t < t0:
            vis = False
        elif a[0] == 'hide' and t >= t0:
            vis = False
        elif a[0] == 'show':
            vis = True
        elif a[0] == 'tilt' and t >= t0:
            sp = sp.rotate(a[2] * X.ease((t - t0) / 0.4), resample=Image.BICUBIC, center=(ax, ay))
    return (sp if vis else None), ax, ay


SOUND = {'pop': 'pop', 'drop': 'land', 'left': 'whoosh', 'right': 'whoosh'}


def cue_events(ep):
    out = []
    for s in ep.shots:
        for p in s.get('props') or ():
            if p['on'] is not None and p['sfx'] != '':
                name = p['sfx'] or (SOUND.get(p['anim']) if not callable(p['art']) else None)
                if name:
                    out.append((when(ep, s, p['on']) + (0.4 if name == 'land' else 0), name))
        for ref, name in s.get('sfx') or ():
            out.append((when(ep, s, ref), name))
        n = s['set']
        for who, (kind, idx) in s['enter'].items():
            if kind == 'pop':
                out.append((s['events'][idx]['t0'], 'pop'))
            elif kind == 'drop':
                out.append((s['t0'] + 0.75 + 0.25 * list(s['cast']).index(who), 'land'))
        if n == 'title':
            out.append((s['t0'] + 0.3, 'sparkle'))
        if n == 'words':
            for e in s['events'][1:]:
                out.append((e['t0'] + (0.3 if e.get('name') == 'source' else 0), 'thunk' if e.get('name') == 'source' else 'blip'))
        if n == 'end' and ep.ev(s, 'end'):
            out.append((ep.ev(s, 'end')['t0'], 'sparkle'))
    out.sort()
    kept, last = [], {}
    for tm, name in out:            # the same sound twice within a tenth of a second is heard once
        if tm - last.get(name, -9) > 0.1:
            kept.append((tm, name))
            last[name] = tm
    return kept


def poster_t(ep):
    for s in ep.shots:
        if s.get('poster'):
            return when(ep, s, s['poster'])
    return ep.shots[5]['t0'] + 2


# ---------------------------------------------------------------- the shots every episode shares


def shot(set_, steps, cast=None, cue=None, props=(), cam=(1.0, 1.04, 540, 1150), **kw):
    """A shot; steps is a string of line ids and beats: 'n1 c1 wait:1.2 p1' (name:seconds is a silent beat)."""
    st = [('beat', q.split(':')[0], float(q.split(':')[1])) if ':' in q else ('say', q) for q in steps.split()]
    return dict(set=set_, cue=cue, cam=cam, slot='top', cast=cast or {}, steps=st, props=list(props), **kw)


def opening(cue='arrival'):
    """The 5.5 s series intro and the title card (always right after the cliffhanger)."""
    return [dict(set='intro', cue=None, cast={}, steps=[('beat', 'intro', 5.5)]),
            dict(set='title', cue=cue, cast={}, steps=[('beat', 'title', 3.0)])]


DEPTH = {'chutki': 4.4, 'mausa': 5.6, 'pixel': 4.2, 'oont': 6.0}


def cast(names, x0=0.4):
    """Blocky actors standing side by side, left to right: cast('kabir chutki mausa pixel'). Pixel floats, so it goes last."""
    who = names.split()
    gap = {1: 0, 2: 4.4, 3: 4.2, 4: 3.5}.get(len(who), 3.15)
    return {w: (12.6 if w == 'pixel' and i == len(who) - 1 else round(x0 + gap * i, 1), DEPTH.get(w, 5.0)) for i, w in enumerate(who)}


def now_you_try(steps, names, props=(), y=625, **kw):
    """The game near the end: a sign over the picture, and whoever plays."""
    sign = P(A('label', 'NOW YOU TRY!', 60, (60, 40, 20), (255, 214, 80, 250), 'pix', (20, 26)), (500, y), 'start')
    return shot('meadow', steps, cast(names), 'game', [sign] + list(props), **kw)


def words(lines=''):
    """Three Tech Words cards and where the lesson comes from. `lines`: the three lines Pixel says, 'e28 e29 e30'
    (every finished episode has them); without them the cards are silent."""
    cards = [('say', x) for x in lines.split()] or [('beat', w, 2.6) for w in ('w1', 'w2', 'w3')]
    return dict(set='words', cue='quiz', cast={'pixel': (13.6, 4.0)},
                steps=[('say', 'tw')] + cards + [('beat', 'source', 2.8)])


def ending(cast, props=()):
    """The heart-to-heart, the sign-off and the closing card."""
    return dict(set='end', cue='home', cam=None, slot='top', cast=cast, props=list(props),
                steps=[('say', 'nh'), ('say', 'so'), ('beat', 'end', 3.0)])


# ---------------------------------------------------------------- sets added for these two levels
def _shop():
    q = dict(S.build('shop'))
    q['slot'] = 'top'
    return q


def _base(seed, night):
    """(picture, grid, finish): a field; at night the sky is dark with a moon, and finish() darkens the blocks."""
    img, g = S.field_base(seed)
    if night:
        img = v.sky((14, 18, 56), (52, 58, 120), sun=False, clouds=False)
        d, rng = ImageDraw.Draw(img), random.Random(4)
        for _ in range(60):
            x, y = rng.randint(0, W), rng.randint(60, 1000)
            d.rectangle([x, y, x + 5, y + 5], fill=(255, 255, 230, 200))
        d.rectangle([790, 250, 910, 370], fill=(240, 240, 220, 255))
        d.rectangle([815, 270, 850, 305], fill=(210, 210, 195, 255))

    def finish():
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        g.render(lay)
        S.flowers(lay, g, seed)
        if night:
            a = lay.getchannel('A')
            lay.alpha_composite(Image.new('RGBA', (W, H), (12, 16, 62, 140)))
            lay.putalpha(a)
        img.alpha_composite(lay)
        return img
    return img, g, finish


def _set(img, g):
    return dict(bg=img, grid=g, fg=None, screen=None, slot='top', props={})


def _street(night=False):
    """Blockpur's main street: little houses with windows (used for lights, web town, gates)."""
    def f():
        img, g, finish = _base(21, night)
        for x in range(-8, 23):
            for z in (9, 10, 11):
                g.put(x, 0, z, 'tiles')
        for x, h, kind, roof in ((-4, 4, 'plaster', 'red'), (1, 5, 'brick', 'dark'), (6, 4, 'plaster', 'teal'), (11, 5, 'brick', 'orange')):
            g.box(x, x + 3, 1, h, 16, 18, kind)
            g.box(x, x + 3, h + 1, h + 1, 16, 18, roof)
            g.box(x + 1, x + 2, h + 2, h + 2, 17, 17, roof)
        finish()
        d = ImageDraw.Draw(img)
        for x, h in ((-4, 4), (1, 5), (6, 4), (11, 5)):
            for k in (0.5, 2.3):
                sx, sy = g.screen(x + k, h - 0.4, 16)
                d.rectangle([sx, sy, sx + 52, sy + 60], fill=(255, 226, 130, 255), outline=(70, 50, 40, 255), width=5)
            sx, sy = g.screen(x + 1.4, 2, 16)
            d.rectangle([sx, sy, sx + 70, sy + 128], fill=(70, 46, 44, 255) if night else (110, 70, 40, 255), outline=(40, 28, 26, 255), width=5)
        return _set(img, g)
    return f


def _river():
    """The network land: three roads over a river."""
    img, g, finish = _base(17, False)
    for x in range(-8, 23):
        for z in (13, 14, 15):
            g.put(x, 0, z, 'blue')
    for x0 in (-3, 4, 11):
        for z in range(0, 21):
            for x in (x0, x0 + 1):
                g.put(x, 0, z, 'plank' if z in (13, 14, 15) else 'sand')
    for x in range(-4, 14):
        g.put(x, 0, 18, 'sand')
    return _set(finish(), g)


def _plain(seed=31, kind=None, night=False):
    def f():
        img, g, finish = _base(seed, night)
        if kind:
            for x in range(-8, 23):
                for z in range(0, 13):
                    g.put(x, 0, z, kind)
        return _set(finish(), g)
    return f


S.EXTRA.update(bshop=_shop, street=_street(), street_night=_street(True), river=_river, meadow=_plain(31),
               meadow_night=_plain(31, night=True), yard=_plain(33, 'tiles'), yard_night=_plain(33, 'tiles', True),
               sandy=_plain(35, 'sand'), sandy_night=_plain(35, 'sand', True))
