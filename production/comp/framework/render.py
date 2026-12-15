#!/usr/bin/env python3
"""Renders a The Ways of Computers episode with Python, Pillow, numpy and ffmpeg only.

  python3 render.py story/cmp01.py sheet          # one frame per step -> out/cmp01/sheet.jpg (fast check)
  python3 render.py story/cmp01.py stills 12 40   # frames at these seconds -> out/cmp01/still_<t>.png
  python3 render.py story/cmp01.py video [jobs]   # out/cmp01/cmp01.mp4 (captions), cmp01_clean.mp4 (no text), poster.jpg

Voices come from voices/<id>/ (made on GitHub by voices_make.py, see .github/workflows/comp-voices.yml).
Without them the timing is estimated and the video is silent apart from music and sounds (for layout checks).
Captions follow production/CAPTIONS.md: inside the Reels text area, max 2 lines, 44-64 px, dark plate.
"""
import sys, os, json, math, random, subprocess, importlib.util, functools, re
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from comp import art
from comp.art import W, H

FPS = 24
SR = 44100
GAP = 0.32        # silence after a line
SHOT_IN, SHOT_OUT = 0.35, 0.35
XFADE = 8         # frames of cross-fade between shots
TAG = re.compile(r'\[(\w+)\]')

SAFE = json.load(open(os.path.join(ROOT, '..', '..', 'safe-zones.json')))
SLOTS = {s['name']: (s['y0'] * H, s['y1'] * H) for s in SAFE['caption_slots']}
TX0, TX1 = SAFE['tall_phone']['x0'] * W, min(SAFE['tall_phone']['x1'], SAFE['text_area'].get('captions_x1', 1)) * W   # words stay inside these (right: clear of the player's rail)

COLORS = {'kabir': (255, 196, 120), 'chutki': (255, 170, 205), 'mausa': (235, 235, 210), 'pixel': (140, 235, 255),
          'rafiq': (190, 235, 180)}

# where everyone stands: x, feet y, scale, z (draw order), layer ('back' = behind the set's foreground)
SPOTS = {
    'room': {'monitor': (330, 1810, 1.25, 3), 'desk': (810, 1900, 1.05, 2), 'router': (200, 1124, 0.6, 1),
             'left': (290, 1830, 1.25, 3), 'right': (800, 1900, 1.05, 2), 'cabinet': (735, 902, 0.75, 1),
             'desk_top': (905, 1124, 0.62, 1), 'keyboard': (460, 1176, 0.62, 1), 'monitor_px': (455, 1052, 0.62, 1)},
    'board': {'board': (840, 1960, 1.38, 2)},
    'screen': {'screen': (540, 1190, 1.9, 2)},
    'city': {'city_left': (250, 1900, 1.45, 2), 'city_right': (820, 1800, 1.05, 2)},
    'counter': {'c_left': (320, 1895, 1.1, 7), 'c_mid': (700, 1905, 0.95, 7), 'c_right': (860, 1560, 1.15, 1),
                'c_counter': (470, 1240, 0.62, 5), 'c_screen': (185, 1170, 0.5, 6)},
    'words': {'words': (850, 1830, 0.95, 2)},
    'source': {'card': (840, 1820, 1.15, 2)},
    'title': {},
}
FRONT = {'c_counter', 'c_screen', 'c_left', 'c_mid'}          # drawn over the counter
SLOT = {'room': 'top', 'board': 'top', 'screen': 'top', 'city': 'top', 'counter': 'upper_mid', 'words': None,
        'title': None, 'source': 'lower_mid'}


# ---------------------------------------------------------------- story and timing
def load_story(path):
    spec = importlib.util.spec_from_file_location('story', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def read_audio(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


def plain(text):
    return ' '.join(TAG.sub(' ', text).split())


class Ep:
    def __init__(self, story_path):
        st = self.st = load_story(story_path)
        self.id = st.ID
        vdir = os.path.join(ROOT, 'voices', st.ID)
        man = json.load(open(os.path.join(vdir, 'manifest.json'))) if os.path.exists(os.path.join(vdir, 'manifest.json')) else {}
        self.silent = not man
        self.audio, self.env = {}, {}
        lids = {i: lid for i, (lid, _, _) in enumerate(st.lines())}
        t, n, self.shots, self.events = 0.0, 0, [], []
        for si, shot in enumerate(st.SHOTS):
            s0 = t
            t += SHOT_IN if shot['set'] not in ('title',) else 0
            evs = []
            for step in shot['steps']:
                if step[0] == 'say':
                    lid = lids[n]; n += 1
                    who, text = step[1], step[2]
                    f = os.path.join(vdir, f'{lid}.flac')
                    if lid in man and os.path.exists(f):
                        a = read_audio(f)
                        self.audio[lid] = a
                        dur = len(a) / SR
                        hop = SR // FPS
                        e = np.array([np.sqrt(np.mean(a[k * hop:(k + 1) * hop] ** 2)) if k * hop < len(a) else 0
                                      for k in range(len(a) // hop + 2)])
                        self.env[lid] = np.clip((e / (e.max() + 1e-9) - 0.1) / 0.55, 0, 1)
                    else:
                        dur = max(1.2, len(plain(text)) / 14.5)
                    ev = dict(kind='say', lid=lid, who=who, text=plain(text), t0=t, t1=t + dur, shot=si)
                    t += dur + GAP
                else:
                    ev = dict(kind='beat', name=step[1], t0=t, t1=t + step[2], shot=si)
                    t += step[2]
                evs.append(ev)
                self.events.append(ev)
            t += SHOT_OUT if shot['set'] not in ('title',) else 0
            self.shots.append(dict(i=si, set=shot['set'], cast=dict(shot['cast']), t0=s0, t1=t, events=evs))
        self.total = t
        self.nframes = int(math.ceil(t * FPS))

    def shot_at(self, t):
        for s in self.shots:
            if t < s['t1']:
                return s
        return self.shots[-1]

    def event_at(self, s, t):
        for e in s['events']:
            if e['t0'] <= t < e['t1']:
                return e
        return None

    def ev(self, s, key):
        for e in s['events']:
            if e.get('lid') == key or e.get('name') == key:
                return e
        return None


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def prog(e, t, d=None):
    """0..1 through event e (or through its first d seconds)."""
    if e is None:
        return 0.0
    span = d if d else (e['t1'] - e['t0'])
    return min(max((t - e['t0']) / max(span, 1e-3), 0.0), 1.0)


# ---------------------------------------------------------------- text helpers
@functools.lru_cache(maxsize=None)
def ftt(name, size, var=None):
    f = ImageFont.truetype(os.path.join(art.FONTS, name), int(size))
    if var:
        f.set_variation_by_name(var)
    return f


def fred(size, var='Bold'):
    return ftt('Fredoka[wdth,wght].ttf', size, var)


def baloo(size):
    return ftt('Baloo2[wght].ttf', size, 'ExtraBold')


def wrap(draw, text, f, maxw):
    words, lines, cur = text.split(), [], ''
    for w_ in words:
        tr = (cur + ' ' + w_).strip()
        if draw.textlength(tr, font=f) <= maxw or not cur:
            cur = tr
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


_meas = ImageDraw.Draw(Image.new('RGB', (10, 10)))


def pages(text):
    """Split a caption into pages of at most 2 lines, 64 px shrinking to 44 px. Returns [(lines, size, chars)]."""
    maxw = TX1 - TX0 - 2 * SAFE['rules']['backing_plate']['pad_px'][1]
    for size in (60, 56, 52, 48, 44):
        lines = wrap(_meas, text, fred(size, 'SemiBold'), maxw)
        if len(lines) <= 2:
            return [(lines, size, len(text))]
    sents = re.findall(r'[^.!?]+[.!?"]*\s*', text) or [text]
    out, cur = [], ''
    for s in sents:
        tr = (cur + ' ' + s.strip()).strip()
        if cur and len(wrap(_meas, tr, fred(52, 'SemiBold'), maxw)) > 2:
            out.append(cur); cur = s.strip()
        else:
            cur = tr
    if cur:
        out.append(cur)
    res = []
    for p in out:
        for size in (56, 52, 48, 44):
            lines = wrap(_meas, p, fred(size, 'SemiBold'), maxw)
            if len(lines) <= 2:
                break
        if len(lines) > 2:   # a very long sentence: cut it in two
            words = p.split(); h = len(words) // 2
            for q in (' '.join(words[:h]), ' '.join(words[h:])):
                res.append((wrap(_meas, q, fred(44, 'SemiBold'), maxw), 44, len(q)))
            continue
        res.append((lines, size, len(p)))
    return res


@functools.lru_cache(maxsize=256)
def caption_img(text, who, idx):
    pg = pages(text)[idx]
    lines, size, _ = pg
    f = fred(size, 'SemiBold')
    pad_y, pad_x = SAFE['rules']['backing_plate']['pad_px']
    lh = int(size * 1.22)
    tw = max(_meas.textlength(l, font=f) for l in lines)
    w_, h_ = int(tw + 2 * pad_x), int(lh * len(lines) + 2 * pad_y)
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=SAFE['rules']['backing_plate']['radius_px'],
                        fill=(0, 0, 0, int(255 * SAFE['rules']['backing_plate']['opacity'])))
    col = COLORS.get(who, (255, 255, 255)) + (255,)
    for i, l in enumerate(lines):
        d.text((w_ / 2, pad_y + lh * i + lh / 2), l, font=f, fill=col, anchor='mm')
    return im


def caption_at(ev, t):
    pg = pages(ev['text'])
    total = sum(p[2] for p in pg)
    span = ev['t1'] - ev['t0']
    acc = ev['t0']
    for i, p in enumerate(pg):
        acc += span * p[2] / total
        if t < acc or i == len(pg) - 1:
            return i
    return 0


def paste_center(base, im, cx, cy, alpha=1.0):
    if alpha <= 0:
        return
    if alpha < 1:
        im = im.copy()
        a = im.getchannel('A').point(lambda v: int(v * alpha))
        im.putalpha(a)
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


@functools.lru_cache(maxsize=256)
def label(text, size, fg=(255, 255, 255), bg=None, font='fredoka', pad=(18, 30), radius=24, stroke=0):
    f = fred(size) if font == 'fredoka' else baloo(size) if font == 'baloo' else ftt('PressStart2P-Regular.ttf', size) \
        if font == 'pix' else ftt('Kalam-Bold.ttf', size)
    lines = text.split('\n')
    lh = int(size * (1.25 if font != 'pix' else 1.6))
    tw = max(_meas.textlength(l, font=f) for l in lines)
    w_, h_ = int(tw + 2 * pad[1] + 2 * stroke), int(lh * len(lines) + 2 * pad[0])
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if bg:
        d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=radius, fill=bg)
    for i, l in enumerate(lines):
        d.text((w_ / 2, pad[0] + lh * i + lh / 2), l, font=f, fill=fg + (255,) if len(fg) == 3 else fg, anchor='mm',
               stroke_width=stroke, stroke_fill=(20, 20, 40, 255))
    return im


# ---------------------------------------------------------------- one frame
def blink(t, seed):
    ph = (t + seed * 1.7) % (3.3 + (seed % 3) * 0.6)
    return ph < 0.12


def place(ep, s, who, t):
    """(x, y, scale, z) for a character in this shot at time t, with the story's moves."""
    spot = s['cast'][who]
    x, y, k, z = SPOTS[s['set']][spot]
    sname = s['set']
    if who == 'mausa' and spot == 'cabinet':
        e = ep.ev(s, 'scratch')
        if e:
            y += 260 * (1 - ease(prog(e, t, 1.3)))
    if who == 'rafiq':
        e = ep.ev(s, 'chai')
        if e:
            x += 420 * (1 - ease(prog(e, t, 0.9)))
    if who == 'billo' and spot == 'keyboard':
        e = ep.ev(s, 'catwalk')
        if e:
            x = 140 + (460 - 140) * ease(prog(e, t, 1.6))
    if who == 'pixel' and sname == 'counter':
        targets = [('l35', 'phone'), ('l36', 'billing'), ('l37', 'tv')]
        st = art.get_set('counter')
        cur = (x, y)
        for lid, key in targets:
            e = ep.ev(s, lid)
            if e and t >= e['t0']:
                px, py = st[key]
                tgt = (px, py - 10)
                a = ease(prog(e, t, 0.45))
                hop = math.sin(a * math.pi) * 160
                cur = (cur[0] + (tgt[0] - cur[0]) * a, cur[1] + (tgt[1] - cur[1]) * a - hop)
        x, y = cur
        e = ep.ev(s, 'l39')
        if e and t >= e['t0']:
            a = ease(prog(e, t, 0.5))
            x, y = x + (540 - x) * a, y + (1150 - y) * a
    if who == 'mausa' and sname == 'room' and spot == 'desk_top':
        e = ep.ev(s, 'dive')
        if e and t >= e['t0']:
            a = prog(e, t)
            x = x + (735 - x) * ease(a)
            y = y - math.sin(a * math.pi) * 120 + 300 * max(0, a - 0.6) / 0.4
        e2 = ep.ev(s, 'l42')
        if e2 and t >= e2['t0'] - 0.01:
            x, y = 735, 902 + 140 * (1 - ease(prog(e2, t, 0.5))) + 60
    return x, y, k, z


def char_state(ep, s, who, t, ev):
    speaking = ev is not None and ev['kind'] == 'say' and ev['who'] == who
    mouth_ = 0
    if speaking and ev['lid'] in ep.env:
        f = int((t - ev['t0']) * FPS)
        env = ep.env[ev['lid']]
        v = env[f] if f < len(env) else 0
        mouth_ = 2 if v > 0.55 else 1 if v > 0.18 else 0
    elif speaking:
        mouth_ = [0, 1, 2, 1][int(t * 10) % 4]
    eyes_ = 'c'
    if ev is not None and ev['kind'] == 'say' and not speaking and ev['who'] in s['cast']:
        sx = place(ep, s, ev['who'], t)[0]
        mx = place(ep, s, who, t)[0]
        eyes_ = 'l' if sx < mx - 40 else 'r' if sx > mx + 40 else 'c'
    if speaking and ev['text'].strip().endswith(('!', '?')) and int((t - ev['t0']) * 2) % 3 == 0:
        eyes_ = 'w'
    if who == 'billo' and s['cast'][who] == 'router':
        eyes_ = 'x'
    if blink(t, hash(who) % 7):
        eyes_ = 'x'
    arm = 1 if speaking and who != 'billo' and int((t - ev['t0']) / 1.3) % 2 == 1 else 0
    return eyes_, mouth_, arm, speaking


def screen_content(ep, s, t, img):
    """What the room monitor (or the big screen) shows."""
    sname = s['set']
    st = art.get_set(sname)
    if sname not in ('room',):
        return
    x0, y0, x1, y1 = [int(v) for v in st['screen']]
    d = ImageDraw.Draw(img)
    f = ftt('PressStart2P-Regular.ttf', 18)
    green = (120, 255, 150, 255)
    e = ep.ev(s, 'catwalk')
    if e and t >= e['t0'] + 1.2:
        rnd = random.Random(int((t - e['t0']) * 12))
        n = int(min(1, (t - e['t0'] - 1.2) / 1.2) * 60) + 6
        chars = 'asdfjkl;qwertyuiopzxcvbnm'
        rr = random.Random(4)
        txt = ''.join(rr.choice(chars) for _ in range(n))
        for i in range(0, len(txt), 11):
            d.text((x0 + 16, y0 + 18 + (i // 11) * 26), txt[i:i + 11], font=f, fill=green)
        return
    d.text((x0 + 16, y0 + 22), 'C:\\>', font=f, fill=green)
    if int(t * 2.5) % 2 == 0:
        d.rectangle([x0 + 96, y0 + 22, x0 + 112, y0 + 40], fill=green)


def big_screen(ep, s, t, img, ev):
    """Typing beat: the monitor close up, with the sum typed and answered."""
    st = art.get_set('screen')
    x0, y0, x1, y1 = st['screen']
    d = ImageDraw.Draw(img)
    green = (120, 255, 150, 255)
    f = ftt('PressStart2P-Regular.ttf', 54)
    a = prog(ev, t)
    sumtxt = '3847 x 29'
    n = int(min(1, a / 0.55) * len(sumtxt))
    d.text((x0 + 60, y0 + 120), 'C:\\>', font=ftt('PressStart2P-Regular.ttf', 40), fill=green)
    d.text((x0 + 60, y0 + 300), sumtxt[:n] + ('_' if int(t * 3) % 2 == 0 and a < 0.62 else ''), font=f, fill=green)
    if a >= 0.66:
        k = min(1, (a - 0.66) / 0.1)
        g = ftt('PressStart2P-Regular.ttf', int(60 + 20 * k))
        d.text(((x0 + x1) / 2, y0 + 560), '= 111563', font=g, fill=(255, 240, 120, 255), anchor='mm')


def compose(ep, fidx, text=True):
    """The frame as an RGB image; text=False leaves out every caption and card text (the clean copy)."""
    t = fidx / FPS
    s = ep.shot_at(t)
    img = scene(ep, s, t, text)
    # cross-fade from the previous shot
    if s['i'] > 0 and t < s['t0'] + XFADE / FPS:
        prev = ep.shots[s['i'] - 1]
        a = (t - s['t0']) / (XFADE / FPS)
        pimg = scene(ep, prev, prev['t1'] - 1e-3, text)
        img = Image.blend(pimg, img, ease(a))
    return img


def scene(ep, s, t, text):
    sname = s['set']
    ev = ep.event_at(s, t)
    # the typing beat is a close-up of the screen
    if ev and ev['kind'] == 'beat' and ev['name'] == 'typing':
        img = art.get_set('screen')['bg'].copy()
        big_screen(ep, s, t, img, ev)
        return img.convert('RGB')
    if sname == 'title':
        return title_card(ep, s, t, text)
    st = art.get_set(sname)
    img = st['bg'].copy()
    special_back(ep, s, t, img, ev, text)
    screen_content(ep, s, t, img)
    actors = []
    for who in s['cast']:
        x, y, k, z = place(ep, s, who, t)
        actors.append((z, who, x, y, k))
    actors.sort()
    back = [a for a in actors if s['cast'][a[1]] not in FRONT]
    front = [a for a in actors if s['cast'][a[1]] in FRONT]
    for group in (back, 'fg', front):
        if group == 'fg':
            if st['fg'] is not None:
                img.alpha_composite(st['fg'])
            continue
        for z, who, x, y, k in group:
            draw_actor(ep, s, img, who, x, y, k, t, ev)
    special_front(ep, s, t, img, ev, text)
    out = img.convert('RGB')
    # gentle camera push through the shot
    a = (t - s['t0']) / max(s['t1'] - s['t0'], 1e-3)
    z = 1.0 + 0.035 * a
    if z > 1.001:
        cw, ch = W / z, H / z
        cx, cy = W / 2, min(max(H * 0.55, ch / 2), H - ch / 2)
        box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
        out = out.resize((W, H), Image.BICUBIC, box=box)
    if text and ev is not None and ev['kind'] == 'say' and SLOT.get(sname):
        cap = caption_img(ev['text'], ev['who'], caption_at(ev, t))
        y0, y1 = SLOTS[SLOT[sname]]
        o = out.convert('RGBA')
        o.alpha_composite(cap, (int(W / 2 - cap.width / 2 - 0.035 * W / 2), int((y0 + y1) / 2 - cap.height / 2)))
        out = o.convert('RGB')
    return out


def draw_actor(ep, s, img, who, x, y, k, t, ev):
    e_, m_, arm, speaking = char_state(ep, s, who, t, ev)
    name = who
    if who == 'billo' and s['cast'][who] == 'keyboard':
        name = 'billo_walk'
        cw = ep.ev(s, 'catwalk')
        if cw and cw['t0'] <= t < cw['t1'] - 0.6 and prog(cw, t) > 0.75:
            m_ = 2     # meow
    bob = 0
    if who == 'pixel':
        bob = -12 * math.sin(t * 3.1) - (14 * abs(math.sin(t * 9)) if speaking else 0)
    elif speaking:
        bob = -5 * abs(math.sin(t * 7))
    else:
        bob = -2 * math.sin(t * 1.7 + hash(who) % 5)
    if who == 'mausa' and s['set'] == 'room':
        dv = ep.ev(s, 'dive')
        if dv and dv['t0'] <= t < dv['t1']:
            e_ = 'w'
    im, (ax, ay) = art.draw_char(name, e_, m_, arm, round(k, 3))
    alpha = 1.0
    if who == 'pixel':
        fl = ep.ev(s, 'flicker')
        if fl and t < fl['t1']:
            alpha = 0 if t < fl['t0'] + 0.5 else ease(prog(fl, t) * 1.5 - 0.4)
            if alpha > 0 and int(t * 20) % 3 == 0:
                alpha *= 0.5
        gl = ep.ev(s, 'l31')
        if gl and gl['t0'] <= t < gl['t0'] + 1.0 and int(t * 16) % 2 == 0:
            im = glitch(im)
    if who == 'mausa' and s['set'] == 'room':
        dv = ep.ev(s, 'dive')
        l42 = ep.ev(s, 'l42')
        if dv and dv['t0'] + dv['t1'] - dv['t0'] > t >= dv['t0'] + 0.55 * (dv['t1'] - dv['t0']) and not (l42 and t >= l42['t0']):
            alpha = max(0, 1 - (t - dv['t0'] - 0.55 * (dv['t1'] - dv['t0'])) / 0.25)
    if alpha <= 0:
        return
    if alpha < 1:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * alpha)))
    img.alpha_composite(im, (int(x - ax), int(y - ay + bob)))
    # Mausa-ji behind the cabinet: draw the cabinet over him again
    if who == 'mausa' and s['set'] == 'room' and abs(x - 735) < 2:
        cab = cabinet_sprite()
        img.alpha_composite(cab, (655, 895))


@functools.lru_cache(maxsize=1)
def cabinet_sprite():
    return art.get_set('room')['bg'].crop((655, 895, 816, 1166))


def glitch(im):
    r, g, b, a = im.split()
    r = ImageChops.offset(r, 8, 0)
    b = ImageChops.offset(b, -8, 0)
    return Image.merge('RGBA', (r, g, b, a))


# ---------------------------------------------------------------- story moments drawn behind and in front
def special_back(ep, s, t, img, ev, text):
    sname = s['set']
    if sname == 'board':
        page = art.bug_page()
        e = ep.ev(s, 'bugpin')
        a = ease(prog(e, t, 0.7)) if e else 1
        x, y = 140, int(470 - 500 * (1 - a))
        img.alpha_composite(page.rotate(-3 + 3 * (1 - a), expand=True, resample=Image.BICUBIC), (x, y))
    if sname == 'city':
        st = art.get_set('city')
        glow = {'l13': 'input', 'l14': 'input', 'l15': 'cpu', 'l16': 'cpu', 'l17': 'output'}
        if ev and ev['kind'] == 'say' and ev['lid'] in glow:
            x0, y0, x1, y1 = st['labels'][glow[ev['lid']]]
            pulse = 0.5 + 0.5 * math.sin(t * 6)
            ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(ov).rounded_rectangle([x0 - 12, y0 - 12, x1 + 12, y1 + 12], radius=24,
                                                 outline=(255, 240, 120, int(140 + 110 * pulse)), width=10)
            img.alpha_composite(ov)
        e = ep.ev(s, 'l16')
        if e and e['t0'] <= t < e['t1']:   # the processor busy: windows flash, speed lines
            d = ImageDraw.Draw(img)
            rnd = random.Random(int(t * 12))
            for r in range(7):
                for c in range(5):
                    if rnd.random() < 0.5:
                        d.rectangle([410 + c * 58, 930 + r * 46, 450 + c * 58, 958 + r * 46], fill=(255, 255, 210, 255))
            for i in range(6):
                yy = 700 + i * 90 + (t * 900) % 90
                d.line([(720, yy), (760 + rnd.random() * 80, yy)], fill=(140, 230, 255, 200), width=5)
                d.line([(360, yy), (320 - rnd.random() * 80, yy)], fill=(140, 230, 255, 200), width=5)
    if sname == 'counter':
        st = art.get_set('counter')
        for lid, key in (('l35', 'phone'), ('l36', 'billing'), ('l37', 'tv')):
            e = ep.ev(s, lid)
            if e and e['t0'] <= t < e['t0'] + 1.6:
                cx, cy = st[key]
                a = prog(e, t, 1.6)
                ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
                r = 60 + 80 * a
                ImageDraw.Draw(ov).ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 230, 90, int(255 * (1 - a))), width=10)
                img.alpha_composite(ov)


def special_front(ep, s, t, img, ev, text):
    sname = s['set']
    if sname == 'city':
        st = art.get_set('city')
        e = ep.ev(s, 'l14')
        if e and e['t0'] <= t < e['t1'] + 0.6:
            a = ease(prog(e, t, 1.6))
            x = 40 + (500 - 40) * a
            paste_center(img, label('3847', 46, (20, 30, 60), (150, 240, 255, 255), 'fredoka', (8, 18), 16), x, 1120)
        e = ep.ev(s, 'l17')
        if e and e['t0'] <= t < e['t1'] + 0.4:
            a = ease(prog(e, t, 1.8))
            x = 600 + (1000 - 600) * a
            paste_center(img, label('111563', 42, (40, 20, 0), (255, 210, 120, 255), 'fredoka', (8, 18), 16), x, 1120)
    if sname == 'counter':
        e7 = ep.ev(s, 'l23')
        if e7 and e7['t0'] <= t < (ep.ev(s, 'l25') or e7)['t1']:
            a = prog(e7, t)
            if a > 0.05:
                paste_center(img, label('7', 80, (60, 30, 80), (255, 240, 160, 255), 'baloo', (0, 26), 40), 300, 1010)
            if a > 0.55:
                paste_center(img, label('8', 80, (60, 30, 80), (255, 240, 160, 255), 'baloo', (0, 26), 40), 450, 1010)
        e = ep.ev(s, 'l24')
        if e and e['t0'] + 0.3 <= t < (ep.ev(s, 'l25') or e)['t0']:
            paste_center(img, label('7 + 8 = 15', 64, (30, 40, 80), (200, 240, 255, 255), 'baloo', (4, 30), 30), 690, 950)
        e = ep.ev(s, 'l25')
        if e and e['t0'] <= t < e['t1'] + 0.3:
            a = prog(e, t, 0.5)
            fw = fireworks(t - e['t0'])
            img.alpha_composite(fw)
            paste_center(img, label('15', int(150 + 150 * ease(a)), (255, 230, 90), None, 'baloo', (0, 10), 0, stroke=8), 600, 1010)
        e = ep.ev(s, 'l26')
        if e and e['t0'] <= t < e['t1']:
            paste_center(img, label('7 + 8 = 15', 30, (40, 40, 80), (255, 255, 240, 255), 'kalam', (2, 10), 8), 450, 1150)
        e = ep.ev(s, 'l31')
        if e and e['t0'] <= t < e['t1'] and text:
            paste_center(img, label('FUN FACT', 44, (255, 255, 255), (230, 80, 90, 255), 'fredoka', (10, 28), 22), 540, 830,
                         alpha=ease(prog(e, t, 0.3)))
    if sname == 'words':
        heads = [('l43', None), ('l44', ('INPUT', 'what goes into a computer')),
                 ('l45', ('PROCESS', 'the work it does by following instructions')), ('l46', ('OUTPUT', 'what comes out'))]
        e = ep.ev(s, 'l43')
        if e and t >= e['t0'] and text:
            paste_center(img, label('TECH WORDS', 80, (255, 230, 90), None, 'baloo', (0, 10), 0, stroke=6), 510, 380,
                         alpha=ease(prog(e, t, 0.3)))
        for i, (lid, pair) in enumerate(heads[1:]):
            e = ep.ev(s, lid)
            if e and t >= e['t0']:
                a = ease(prog(e, t, 0.35))
                card = word_card(pair[0], pair[1], i, text)
                img.alpha_composite(card, (int(110 - 80 * (1 - a)), 520 + i * 300))
    if sname == 'source':
        e_end = ep.ev(s, 'end')
        if e_end and t >= e_end['t0']:
            a = ease(prog(e_end, t, 0.5))
            end_card(img, a, text)
        elif text:
            e = ep.ev(s, 'card')
            a = ease(prog(e, t, 0.6)) if e else 1
            src = source_card(tuple(ep.st.SOURCE))
            paste_center(img, src, 510, 640, alpha=a)


@functools.lru_cache(maxsize=8)
def word_card(word, meaning, i, text):
    cols = [(90, 200, 255), (255, 200, 90), (140, 230, 140)]
    w_, h_ = 760, 260
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=30, fill=(28, 40, 80, 240), outline=cols[i] + (255,), width=6)
    if text:
        d.text((40, 70), word, font=baloo(80), fill=cols[i] + (255,), anchor='lm')
        lines = wrap(d, meaning, fred(46, 'Medium'), w_ - 80)
        for k, l in enumerate(lines[:2]):
            d.text((40, 150 + k * 56), l, font=fred(46, 'Medium'), fill=(240, 244, 255, 255), anchor='lm')
    return im


@functools.lru_cache(maxsize=2)
def source_card(lines):
    w_, h_ = 760, 560
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=24, fill=(252, 250, 240, 255), outline=(120, 90, 60, 255), width=5)
    d.ellipse([w_ / 2 - 16, 8, w_ / 2 + 16, 40], fill=(230, 60, 60, 255))
    d.text((w_ / 2, 90), lines[0], font=baloo(54), fill=(40, 60, 140, 255), anchor='mm')
    y = 170
    for l in lines[1:]:
        for wl in wrap(d, l, fred(42, 'Medium'), w_ - 80):
            d.text((w_ / 2, y), wl, font=fred(42, 'Medium'), fill=(40, 40, 50, 255), anchor='mm')
            y += 56
        y += 18
    d.line([(560, 500), (600, 540), (700, 430)], fill=(40, 170, 80, 255), width=14)
    return im


def end_card(img, a, text):
    ov = Image.new('RGBA', (W, H), (16, 26, 60, int(235 * a)))
    img.alpha_composite(ov)
    if text and a > 0:
        paste_center(img, label('The Ways of', 70, (200, 230, 255), None, 'fredoka', (0, 0), 0), 510, 560, alpha=a)
        paste_center(img, label('COMPUTERS', 120, (255, 220, 90), None, 'baloo', (0, 0), 0, stroke=6), 510, 680, alpha=a)
        paste_center(img, label('A computer is super fast,\nnot super smart.', 50, (240, 244, 255), None, 'fredoka', (0, 0), 0),
                     510, 900, alpha=a)
        paste_center(img, label('waysofwise.com', 44, (150, 210, 255), None, 'fredoka', (0, 0), 0), 510, 1080, alpha=a)
    px, (ax, ay) = art.draw_char('pixel', 'c', 0, 1, 1.0)
    img.alpha_composite(px, (int(540 - ax), int(1420 - ay - 10 * abs(math.sin(a * 6)))))


def fireworks(dt):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for b, (cx, cy, col) in enumerate([(300, 620, (255, 120, 120)), (780, 560, (120, 220, 255)), (540, 420, (255, 230, 90)),
                                       (220, 900, (170, 255, 150)), (860, 860, (255, 160, 230))]):
        tt = dt - b * 0.12
        if tt <= 0:
            continue
        r = 40 + 260 * min(tt, 0.8)
        al = int(255 * max(0, 1 - tt / 1.4))
        for k in range(14):
            ang = k / 14 * math.tau
            x, y = cx + r * math.cos(ang), cy + r * math.sin(ang) + 60 * tt * tt
            d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=col + (al,))
    return ov


@functools.lru_cache(maxsize=2)
def title_layers(text):
    base = art.get_set('title')['bg'].copy()
    return base


def title_card(ep, s, t, text):
    img = title_layers(True).copy()
    a = (t - s['t0']) / max(s['t1'] - s['t0'], 1e-3)
    px, (ax, ay) = art.draw_char('pixel', 'w' if a < 0.2 else 'c', 0, 1 if a > 0.3 else 0, 1.2)
    img.alpha_composite(px, (int(540 - ax), int(1440 - ay - 30 * abs(math.sin(t * 5)))))
    mz, (mx, my) = art.draw_char('mausa', 'c', 0, 1, 0.9)
    img.alpha_composite(mz, (int(250 - mx), int(1480 - my)))
    if text:
        k = ease(a / 0.25)
        paste_center(img, label('The Ways of', 72, (200, 230, 255), None, 'fredoka', (0, 0), 0), 510, 520, alpha=k)
        paste_center(img, label('COMPUTERS', int(90 + 40 * k), (255, 220, 90), None, 'baloo', (0, 0), 0, stroke=6), 510, 650,
                     alpha=k)
        k2 = ease((a - 0.25) / 0.2)
        paste_center(img, label('Season 1 \u00b7 Episode 1', 46, (230, 236, 255), None, 'fredoka', (0, 0), 0), 510, 820,
                     alpha=k2)
        paste_center(img, label(ep.st.TITLE, 64, (255, 255, 255), (230, 90, 120, 255), 'baloo', (10, 34), 30), 510, 940,
                     alpha=k2)
    return img.convert('RGB')


# ---------------------------------------------------------------- sound
def tone(freq, dur, kind='square', vol=0.3, sweep=None):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    f = freq if sweep is None else np.linspace(freq, sweep, n)
    ph = np.cumsum(2 * np.pi * f / SR) if sweep is not None else 2 * np.pi * freq * tt
    if kind == 'square':
        w_ = np.sign(np.sin(ph)) * 0.6
    elif kind == 'tri':
        w_ = 2 / np.pi * np.arcsin(np.sin(ph))
    else:
        w_ = np.sin(ph)
    envl = np.minimum(1, np.minimum(tt / 0.005, (dur - tt) / max(dur * 0.6, 0.01)))
    return (w_ * envl * vol).astype(np.float32)


def noise(dur, vol=0.2, lp=None, seed=0):
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(int(dur * SR)).astype(np.float32)
    if lp:
        k = max(1, int(SR / lp))
        x = np.convolve(x, np.ones(k) / k, mode='same')
    envl = np.exp(-np.arange(len(x)) / (SR * dur * 0.3))
    return (x * envl * vol / (np.abs(x).max() + 1e-9)).astype(np.float32)


def sfx(name):
    if name == 'blip':
        return tone(880, 0.07, vol=0.18, sweep=1320)
    if name == 'coin':
        return np.concatenate([tone(988, 0.07, vol=0.16), tone(1319, 0.22, vol=0.16)])
    if name == 'keys':
        out = np.zeros(int(2.2 * SR), np.float32)
        rng = np.random.default_rng(3)
        for k in range(22):
            p = int(rng.uniform(0, 2.0) * SR)
            c = noise(0.03, 0.5, lp=3000, seed=k)
            out[p:p + len(c)] += c[:len(out) - p]
        return out
    if name == 'thunk':
        return (tone(110, 0.18, 'sine', 0.5, sweep=60) + noise(0.05, 0.2, lp=800)[:int(0.18 * SR)].tolist() * 0 if False
                else tone(110, 0.18, 'sine', 0.5, sweep=60))
    if name == 'scratch':
        out = np.zeros(int(1.4 * SR), np.float32)
        for k in range(6):
            c = noise(0.12, 0.25, lp=2500, seed=10 + k)
            p = int(k * 0.2 * SR)
            out[p:p + len(c)] += c
        return out
    if name == 'flicker':
        return np.concatenate([tone(60, 0.4, 'square', 0.08), tone(300, 0.5, 'tri', 0.14, sweep=1400)])
    if name == 'ding':
        return np.concatenate([tone(1047, 0.09, 'tri', 0.2), tone(1568, 0.35, 'tri', 0.2)])
    if name == 'pop':
        return tone(400, 0.09, 'sine', 0.3, sweep=900)
    if name == 'whoosh':
        return noise(0.5, 0.18, lp=1200, seed=5)
    if name == 'meow':
        n = int(0.7 * SR); tt = np.arange(n) / SR
        f0 = 520 + 300 * np.sin(np.pi * np.clip(tt / 0.7, 0, 1)) - 120 * tt
        ph = np.cumsum(2 * np.pi * f0 / SR)
        w_ = sum(np.sin(ph * h) / h ** 0.8 for h in range(1, 8))
        envl = np.sin(np.pi * np.clip(tt / 0.7, 0, 1)) ** 0.7
        vow = 0.6 + 0.4 * np.sin(np.pi * np.clip(tt / 0.7, 0, 1))
        return (w_ * envl * vow * 0.12).astype(np.float32)
    if name == 'fireworks':
        out = np.zeros(int(1.8 * SR), np.float32)
        for k in range(5):
            c = noise(0.4, 0.35, lp=1500, seed=20 + k)
            p = int(k * 0.12 * SR)
            out[p:p + len(c)] += c
        return out
    if name == 'glitch':
        x = noise(0.5, 0.25, seed=9)
        return (np.round(x * 6) / 6 * 0.6).astype(np.float32)
    if name == 'jingle':
        notes = [523, 659, 784, 1047, 784, 1047, 1319]
        return np.concatenate([tone(f, 0.13, 'square', 0.12) for f in notes[:-1]] + [tone(notes[-1], 0.6, 'tri', 0.18)])
    if name == 'dive':
        return tone(900, 0.4, 'sine', 0.2, sweep=200)
    raise KeyError(name)


def music(dur):
    """A soft, bouncy chip-tune loop (C, A minor, F, G) at 100 bpm."""
    bpm, n = 100, int(dur * SR)
    beat = 60 / bpm
    chords = [(261.6, 329.6, 392.0), (220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7)]
    out = np.zeros(n + SR, np.float32)
    t, i = 0.0, 0
    while t < dur:
        ch = chords[(i // 8) % 4]
        f = ch[[0, 1, 2, 1][i % 4]] * (2 if (i // 4) % 2 else 1)
        p = int(t * SR)
        nt = tone(f, beat / 2 * 0.9, 'tri', 0.05)
        out[p:p + len(nt)] += nt
        if i % 2 == 0:
            b = tone(ch[0] / 2, beat * 0.9, 'sine', 0.07)
            out[p:p + len(b)] += b
        t += beat / 2
        i += 1
    return out[:n]


CUES = {   # beat or line -> [(sound, delay seconds)]
    'cursor': [('blip', 0.2), ('blip', 0.9)], 'typing': [('keys', 0.0), ('ding', 2.1)], 'bugpin': [('thunk', 0.6)],
    'title': [('jingle', 0.2)], 'scratch': [('scratch', 0.0)], 'flicker': [('flicker', 0.0)],
    'l14': [('blip', 0.9), ('whoosh', 0.3)], 'l17': [('whoosh', 0.2)], 'l23': [('pop', 0.0), ('pop', 0.9)],
    'l24': [('pop', 0.3)], 'l25': [('fireworks', 0.1), ('ding', 0.0)], 'l30': [('glitch', 0.4)], 'l31': [('pop', 0.0)],
    'chai': [('whoosh', 0.0)], 'l35': [('coin', 0.3)], 'l36': [('coin', 0.3)], 'l37': [('coin', 0.3)],
    'catwalk': [('keys', 0.9), ('meow', 1.5)], 'dive': [('dive', 0.0)],
    'l43': [('blip', 0.0)], 'l44': [('blip', 0.0)], 'l45': [('blip', 0.0)], 'l46': [('blip', 0.0)],
    'card': [('thunk', 0.4)], 'end': [('jingle', 0.0)],
}


def soundtrack(ep, path):
    n = int(ep.total * SR) + SR
    voice = np.zeros(n, np.float32)
    fx = np.zeros(n, np.float32)
    for e in ep.events:
        if e['kind'] == 'say' and e['lid'] in ep.audio:
            a = ep.audio[e['lid']]
            p = int(e['t0'] * SR)
            voice[p:p + len(a)] += a[:n - p]
        key = e.get('lid') or e.get('name')
        for name, dly in CUES.get(key, []):
            c = sfx(name)
            p = int((e['t0'] + dly) * SR)
            fx[p:p + len(c)] += c[:max(0, n - p)]
    mus = music(n / SR)
    # duck the music under speech
    env = np.convolve(np.abs(voice), np.ones(SR // 10) / (SR // 10), mode='same')
    duck = 1 - 0.65 * np.clip(env / 0.02, 0, 1)
    duck = np.convolve(duck, np.ones(SR // 5) / (SR // 5), mode='same')
    title = ep.shots[[s['set'] for s in ep.shots].index('title')]
    t_idx = np.arange(n) / SR
    mus *= np.where((t_idx >= title['t0']) & (t_idx < title['t1']), 0.2, 1.0)
    mix = voice * 1.0 + fx * 0.8 + mus * duck * 0.9
    fade = int(1.5 * SR)
    mix[-fade:] *= np.linspace(1, 0, fade)
    mix = mix[:int(ep.total * SR)]
    peak = np.abs(mix).max() + 1e-9
    if peak > 0.95:
        mix *= 0.95 / peak
    pcm = (mix * 32767).astype('<i2').tobytes()
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-',
                    '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', str(SR), '-ac', '2', path], input=pcm, check=True)


# ---------------------------------------------------------------- output
EP = None


def _init(story):
    global EP
    EP = Ep(story)


def _segment(args):
    a, b, out_text, out_clean, br = args
    enc = ['-c:v', 'libx264', '-preset', 'medium', '-b:v', f'{br}k', '-maxrate', f'{int(br * 1.6)}k',
           '-bufsize', f'{br * 3}k', '-x264-params', 'keyint=48:scenecut=0', '-pix_fmt', 'yuv420p']
    procs = []
    for out in (out_text, out_clean):
        procs.append(subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                                       '-r', str(FPS), '-i', '-', *enc, out], stdin=subprocess.PIPE))
    for f in range(a, b):
        procs[0].stdin.write(compose(EP, f, True).tobytes())
        procs[1].stdin.write(compose(EP, f, False).tobytes())
    for p in procs:
        p.stdin.close(); p.wait()
    return out_text


def video(story, jobs=4):
    ep = Ep(story)
    out = os.path.join(ROOT, 'out', ep.id)
    os.makedirs(out, exist_ok=True)
    br = max(900, min(2400, int(55 * 8 * 1024 / ep.total - 160)))
    n = ep.nframes
    q = -(-n // (jobs * 2))
    q += (-q) % 48
    parts = [(i, min(n, i + q)) for i in range(0, n, q)]
    args = [(a, b, f'{out}/seg{k:02d}.mp4', f'{out}/segc{k:02d}.mp4', br) for k, (a, b) in enumerate(parts)]
    print(f'{ep.id}: {ep.total:.1f}s, {n} frames, {len(parts)} pieces, {br} kbps')
    with Pool(jobs, initializer=_init, initargs=(story,)) as pool:
        for r in pool.imap_unordered(_segment, args):
            print('piece done', os.path.basename(r), flush=True)
    soundtrack(ep, f'{out}/mix.wav')
    for tag, pre, final in (('text', 'seg', f'{out}/{ep.id}.mp4'), ('clean', 'segc', f'{out}/{ep.id}_clean.mp4')):
        with open(f'{out}/list_{tag}.txt', 'w') as f:
            f.writelines(f"file '{pre}{k:02d}.mp4'\n" for k in range(len(parts)))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{out}/list_{tag}.txt',
                        '-i', f'{out}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k',
                        '-movflags', '+faststart', '-shortest', final], check=True)
        print('done', final, os.path.getsize(final))
    pt = next(e['t0'] + 0.6 for e in ep.events if e.get('lid') == 'l25')
    compose(ep, int(pt * FPS), False).resize((540, 960), Image.LANCZOS).save(f'{out}/poster.jpg', quality=84)


def sheet(story):
    ep = Ep(story)
    out = os.path.join(ROOT, 'out', ep.id)
    os.makedirs(out, exist_ok=True)
    times = [(e['t0'] + e['t1']) / 2 for e in ep.events]
    thumbs = [compose(ep, int(t * FPS)).resize((270, 480), Image.LANCZOS) for t in times]
    cols = 10
    rows = -(-len(thumbs) // cols)
    sh = Image.new('RGB', (cols * 270, rows * 480), (0, 0, 0))
    for i, im in enumerate(thumbs):
        sh.paste(im, ((i % cols) * 270, (i // cols) * 480))
    sh.save(f'{out}/sheet.jpg', quality=82)
    print(f'{ep.total:.1f}s, {len(times)} steps, silent={ep.silent} -> {out}/sheet.jpg')


def stills(story, ts):
    ep = Ep(story)
    out = os.path.join(ROOT, 'out', ep.id)
    os.makedirs(out, exist_ok=True)
    for t in ts:
        compose(ep, int(float(t) * FPS)).save(f'{out}/still_{float(t):06.1f}.png')


if __name__ == '__main__':
    story, cmd = sys.argv[1], sys.argv[2]
    if cmd == 'sheet':
        sheet(story)
    elif cmd == 'stills':
        stills(story, sys.argv[3:])
    elif cmd == 'video':
        video(story, int(sys.argv[3]) if len(sys.argv) > 3 else 4)
