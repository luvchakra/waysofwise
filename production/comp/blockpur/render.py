#!/usr/bin/env python3
"""Renders The Ways of Computers in the blocky Blockpur look (original voxel art drawn from code).

  python3 render.py sheet cmp01          # one frame per step -> out/cmp01_sheet.jpg (fast layout check)
  python3 render.py stills cmp01 12 40   # frames at these seconds -> out/cmp01_<t>.png
  python3 render.py video cmp01 [jobs]   # out/cmp01.mp4 (captions), cmp01_clean.mp4 (no words), cmp01_phone.mp4, poster
  python3 render.py intro                # out/intro.mp4: the 5.5 s Ways of Computers opener on its own

Voices: voices/<id>/<line id>.mp3 (ElevenLabs takes, fetched by fetch_voices.py). Without them timing is estimated.
Music: music/<cue>.mp3 (ElevenLabs Eleven Music, instrumental), looped and ducked under speech. Intro jingle: music/intro_a.mp3.
Captions follow production/CAPTIONS.md: inside the Reels text area, max 2 lines, 44-64 px, dark plate.
"""
import sys, os, json, math, random, subprocess, importlib.util, functools, re
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import voxel as v
import sets as S
import real as R
from voxel import W, H, rgb

FPS = 24
SR = 44100
GAP = 0.28
SHOT_IN, SHOT_OUT = 0.3, 0.35
TAG = re.compile(r'\[[^\]]*\]')
INTRO_LEN = 5.5

SAFE = json.load(open(os.path.join(ROOT, '..', '..', 'safe-zones.json')))
SLOTS = {s['name']: (s['y0'] * H, s['y1'] * H) for s in SAFE['caption_slots']}
TX0 = SAFE['tall_phone']['x0'] * W
TX1 = min(SAFE['tall_phone']['x1'], SAFE['text_area'].get('captions_x1', 1)) * W
PLATE = SAFE['rules']['backing_plate']

COLORS = {'kabir': (255, 196, 120), 'chutki': (255, 170, 205), 'mausa': (235, 235, 210), 'pixel': (140, 235, 255),
          'rafiq': (190, 235, 180), 'jeebo': (255, 214, 110), 'gadbad': (210, 170, 255), 'narrator': (70, 45, 20),
          'oont': (240, 200, 140), 'ai': (190, 220, 255)}
SCALE = {'kabir': 1.8, 'chutki': 1.8, 'rafiq': 1.75, 'mausa': 1.3, 'jeebo': 1.25, 'pixel': 1.3, 'gadbad': 1.0, 'oont': 1.35,
         'nani': 1.6, 'golu': 1.75, 'lady': 1.7, 'man': 1.75, 'seekho': 1.35, 'coach': 1.5, 'ai': 1.35, 'pixel2': 1.0}
FLOAT = {'pixel': 250, 'pixel2': 60}
VOICE_FX = {'gadbad': 'asetrate=44100*1.32,aresample=44100,atempo=0.758',
            'oont': 'asetrate=44100*0.8,aresample=44100,atempo=1.25',
            'ai': 'asetrate=44100*1.12,aresample=44100,atempo=0.893'}   # the Oont: Mausa-ji's voice, lower and slower
NOSPEAK = {'narrator'}


def soften(a, limit=0.015):
    """Turns down only the hiss above 9 kHz of a line that has too much of it (Jeebo and the Gadbads can come out shrill,
    and the audio check then stops the render). A line at or under the limit is returned untouched."""
    f = np.fft.rfftfreq(len(a), 1 / SR)
    A = np.fft.rfft(a)
    P = np.abs(A) ** 2
    hi, tot = P[f >= 11000].sum(), P.sum() + 1e-20
    if hi / tot <= limit:
        return a
    g = np.sqrt(limit * (tot - hi) / hi)
    ramp = np.clip((f - 9000) / 2000, 0, 1)
    return np.fft.irfft(A * (1 - (1 - g) * ramp), len(a)).astype(np.float32)


# Safe-zone / blocking check (the founder 2026-12-19): while LAYOUT is a list, every actor and key prop drawn in a frame
# is recorded here so safe_check() can test it against production/safe-zones.json.
LAYOUT = None


def rec(kind, name, box, mask=None, alpha=1.0):
    if LAYOUT is not None:
        LAYOUT.append(dict(kind=kind, name=name, box=tuple(float(b) for b in box), mask=mask, alpha=alpha))


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def plain(text):
    return ' '.join(TAG.sub(' ', text).split())


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def prog(e, t, d=None):
    if e is None:
        return 0.0
    span = d if d else (e['t1'] - e['t0'])
    return min(max((t - e['t0']) / max(span, 1e-3), 0.0), 1.0)


# ---------------------------------------------------------------- audio in
def read_audio(path, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', path]
    if af:
        cmd += ['-af', af]
    cmd += ['-f', 'f32le', '-ac', '1', '-ar', str(SR), '-']
    r = subprocess.run(cmd, capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).copy()


def trim(a, thr=0.012, pad=0.06):
    idx = np.where(np.abs(a) > thr)[0]
    if len(idx) == 0:
        return a
    s, e = max(0, idx[0] - int(pad * SR)), min(len(a), idx[-1] + int(pad * 2 * SR))
    return a[s:e]


def robot(a):
    """Jeebo: a light ring-mod shimmer plus a short metal comb, still clear to understand."""
    t = np.arange(len(a)) / SR
    y = a * (0.78 + 0.22 * np.sin(2 * np.pi * 58 * t))
    d = int(0.007 * SR)
    y[d:] += 0.35 * a[:-d]
    return (y / (np.abs(y).max() + 1e-9) * np.abs(a).max()).astype(np.float32)


# ---------------------------------------------------------------- story and timing
class Ep:
    def __init__(self, ep_id):
        sys.modules.setdefault('render', sys.modules[__name__])
        self.st = load(os.path.join(ROOT, f'story_{ep_id}.py'), 'story')
        self.id = ep_id
        # optional per-episode staging (props, gags, sounds) in ep_<id>.py; cmp01's lives in this file
        # cmp11 on: no such file, the scenes are data (props, acts, tint) read by stage.py
        hp = os.path.join(ROOT, f'ep_{ep_id}.py')
        self.hook = load(hp, f'ep_{ep_id}') if os.path.exists(hp) else None
        if self.hook is None and ep_id != 'cmp01':
            import stage
            self.hook = stage
        if self.hook is not None:
            self.hook.X = sys.modules[__name__]
        lines = load(os.path.join(ROOT, f'lines_{ep_id}.py'), 'lines').LINES
        self.lines = {lid: (who, text) for lid, who, text in lines}
        vdir = os.path.join(ROOT, 'voices', ep_id)
        self.audio, self.env = {}, {}
        t, self.shots, self.events = 0.0, [], []
        self.silent = True
        for si, shot in enumerate(self.st.SHOTS):
            s0 = t
            pad = shot['set'] not in ('intro', 'title')
            t += SHOT_IN if pad else 0
            evs = []
            for k, step in enumerate(shot['steps']):
                if step[0] == 'say':
                    lid = step[1]
                    who, text = self.lines[lid]
                    f = os.path.join(vdir, f'{lid}.mp3')
                    if not os.path.exists(f):     # lines every episode shares ("Tech Words!", the sign-off)
                        f = os.path.join(ROOT, 'voices', 'common', f'{lid}.mp3')
                    if os.path.exists(f):
                        a = soften(read_audio(f, VOICE_FX.get(who)))
                        a = trim(a)
                        rms = float(np.sqrt(np.mean(a ** 2))) + 1e-9
                        a = np.clip(a * min(4.0, (0.12 if who == 'narrator' else 0.1) / rms), -1, 1)
                        self.audio[lid] = a
                        self.silent = False
                        dur = len(a) / SR
                        hop = SR // FPS
                        e = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) if i * hop < len(a) else 0
                                      for i in range(len(a) // hop + 2)])
                        self.env[lid] = np.clip((e / (e.max() + 1e-9) - 0.08) / 0.5, 0, 1)
                    else:
                        dur = max(1.0, len(plain(text)) / 11.4)     # not recorded yet: the cast's measured speed
                    ev = dict(kind='say', lid=lid, who=who, text=plain(text), t0=t, t1=t + dur, shot=si, k=k)
                    t += dur + GAP
                else:
                    ev = dict(kind='beat', name=step[1], t0=t, t1=t + step[2], shot=si, k=k)
                    t += step[2]
                evs.append(ev)
                self.events.append(ev)
            t += SHOT_OUT if pad else 0
            self.shots.append(dict(i=si, set=shot['set'], cue=shot.get('cue'), cast=dict(shot.get('cast', {})),
                                   cam=shot.get('cam'), slot=shot.get('slot'), enter=shot.get('enter', {}),
                                   **{q: shot.get(q) for q in ('props', 'acts', 'tint', 'grey', 'sfx', 'poster')},
                                   t0=s0, t1=t, events=evs))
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
        # in a gap: the last event that started
        last = None
        for e in s['events']:
            if e['t0'] <= t:
                last = e
        return last

    def ev(self, s, key):
        for e in s['events']:
            if e.get('lid') == key or e.get('name') == key:
                return e
        return None


# ---------------------------------------------------------------- text helpers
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


def cap_font(size, narr):
    return S.kalam(size) if narr else S.fred(size, 'SemiBold')


def pages(text, narr=False):
    maxw = TX1 - TX0 - 2 * PLATE['pad_px'][1]
    for size in (60, 56, 52, 48, 44):
        lines = wrap(_meas, text, cap_font(size, narr), maxw)
        if len(lines) <= 2:
            return [(lines, size, len(text))]
    sents = re.findall(r'[^.!?]+[.!?"]*\s*', text) or [text]
    out, cur = [], ''
    for s in sents:
        tr = (cur + ' ' + s.strip()).strip()
        if cur and len(wrap(_meas, tr, cap_font(52, narr), maxw)) > 2:
            out.append(cur); cur = s.strip()
        else:
            cur = tr
    if cur:
        out.append(cur)
    res = []
    for p in out:
        for size in (56, 52, 48, 44):
            lines = wrap(_meas, p, cap_font(size, narr), maxw)
            if len(lines) <= 2:
                break
        if len(lines) > 2:
            words = p.split(); h = len(words) // 2
            for q in (' '.join(words[:h]), ' '.join(words[h:])):
                res.append((wrap(_meas, q, cap_font(44, narr), maxw), 44, len(q)))
            continue
        res.append((lines, size, len(p)))
    return res


@functools.lru_cache(maxsize=256)
def caption_img(text, who, idx):
    narr = who == 'narrator'
    lines, size, _ = pages(text, narr)[idx]
    f = cap_font(size, narr)
    pad_y, pad_x = PLATE['pad_px']
    lh = int(size * (1.3 if narr else 1.22))
    tw = max(_meas.textlength(l, font=f) for l in lines)
    w_, h_ = int(tw + 2 * pad_x), int(lh * len(lines) + 2 * pad_y)
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if narr:   # storybook narrator: cream page plate, brown ink
        d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=PLATE['radius_px'], fill=(255, 246, 222, 235),
                            outline=(150, 110, 60, 255), width=3)
    else:
        d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=PLATE['radius_px'],
                            fill=(0, 0, 0, int(255 * PLATE['opacity'])))
    col = COLORS.get(who, (255, 255, 255)) + (255,)
    for i, l in enumerate(lines):
        d.text((w_ / 2, pad_y + lh * i + lh / 2), l, font=f, fill=col, anchor='mm')
    return im


def caption_page(ev, t):
    pg = pages(ev['text'], ev['who'] == 'narrator')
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
        im.putalpha(im.getchannel('A').point(lambda a: int(a * alpha)))
    base.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


@functools.lru_cache(maxsize=256)
def label(text, size, fg=(255, 255, 255), bg=None, font='fred', pad=(16, 28), radius=22, stroke=0):
    f = {'fred': S.fred(size), 'baloo': S.baloo(size), 'pix': S.pix(size), 'kalam': S.kalam(size)}[font]
    lines = text.split('\n')
    lh = int(size * (1.25 if font != 'pix' else 1.7))
    tw = max(_meas.textlength(l, font=f) for l in lines)
    w_, h_ = int(tw + 2 * pad[1] + 2 * stroke), int(lh * len(lines) + 2 * pad[0])
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if bg:
        d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], radius=radius, fill=bg)
    for i, l in enumerate(lines):
        d.text((w_ / 2, pad[0] + lh * i + lh / 2), l, font=f, fill=fg + (255,) if len(fg) == 3 else fg, anchor='mm',
               stroke_width=stroke, stroke_fill=(30, 24, 50, 255))
    return im


# ---------------------------------------------------------------- characters
def blink(t, seed):
    return (t + seed * 1.37) % (3.1 + (seed % 3) * 0.7) < 0.12


SEEDS = {'kabir': 1, 'chutki': 2, 'mausa': 3, 'pixel': 4, 'jeebo': 5, 'rafiq': 6, 'gadbad': 7, 'oont': 8}


@functools.lru_cache(maxsize=4096)
def sprite(name, mouth, bl, look, arm, tq, scale, seed=0):
    kw = dict(mouth=mouth, blinkk=bl, look=look, arm=arm, t=tq / 8.0, scale=scale)
    if name == 'gadbad':
        kw['seed'] = seed
    return v.draw(name, **kw)


def actor_state(ep, s, who, t, ev):
    """mouth, arm, look for an actor at time t."""
    mouth, arm = 0.0, 0.0
    speaking = ev is not None and ev['kind'] == 'say' and ev['who'] == who and ev['t0'] <= t < ev['t1']
    if speaking and ev['lid'] in ep.env:
        e = ep.env[ev['lid']]
        i = int((t - ev['t0']) * FPS)
        mouth = float(e[min(i, len(e) - 1)])
    elif speaking:
        mouth = 0.5 + 0.5 * math.sin(t * 22) if (t * 7) % 1 < 0.75 else 0
    if speaking:
        arm = 0.35 + 0.35 * math.sin((t - ev['t0']) * 3.1 + SEEDS.get(who, 0))
    look = 0.0
    if ev is not None and ev['kind'] == 'say' and ev['who'] in s['cast'] and ev['who'] != who:
        look = 1.0 if s['cast'][ev['who']][0] > s['cast'][who][0] else -1.0
    return mouth, arm, look, speaking


def place(ep, s, who, t):
    """Screen (x, feet y), scale, alpha and extra rotation for an actor."""
    spec = s['cast'][who]
    gx, gz = spec[0], spec[1]
    gy = spec[2] if len(spec) > 2 else 0
    g = S.build(setname(s))['grid']
    x, y = g.at(gx, gz, gy)
    x, y = fit_xy(ep, s, x, y)
    k = SCALE.get(who, 1.6) * WORLD_K
    if setname(s) in ('shop', 'shop2', 'board', 'try', 'pull') and who == 'mausa':
        k = 0.95
    a = 1.0
    y -= FLOAT.get(who, 0) + (14 * math.sin(t * 2.4) if who == 'pixel' else 0)
    ent = s['enter'].get(who)
    if ent:
        kind, idx = ent
        e = s['events'][idx]
        t0 = e['t0'] if kind != 'drop' else s['t0'] + 0.2 + 0.25 * list(s['cast']).index(who)
        p = (t - t0)
        if kind == 'drop':
            if p < 0:
                a = 0
            else:
                fall = min(1, p / 0.55)
                y -= (1 - fall * fall) * 1500
                if 0.55 <= p < 0.85:
                    y -= 40 * math.sin((p - 0.55) / 0.3 * math.pi)
        elif kind == 'pop':
            if p < 0:
                a = 0
            else:
                k *= 0.2 + 0.8 * ease(p / 0.3) + 0.12 * math.sin(min(p / 0.5, 1) * math.pi)
        elif kind == 'roll':
            if p < 0.9:
                x += (1 - ease(max(p, 0) / 0.9)) * 700
        elif kind == 'peek':
            q = ease(p / 0.9)
            y += (1 - q) * 120
            a = q
        elif kind == 'exit':
            if p > 0:
                x += ease(min(p / 1.6, 1.0)) * 900
        elif kind == 'walk':
            if p < 1.4:
                x += (1 - ease(max(p, 0) / 1.4)) * 600
    if setname(s) == 'walk':
        x += (prog_shot(s, t) - 0.5) * 2 * WALK_PAN
    return x, y, k, a


# Blocky-world staging (the founder 2026-12-19, Instagram safe zones): characters are drawn a little smaller, lifted so
# their faces stay above the Reels caption band, and each shot's line-up is squeezed into the safe width.
WORLD_K = 0.78
SCROLL_UP = 300
WALK_PAN = 90
LIFT = 165


def rest_width(who, k):
    sp, (ax, ay) = sprite(who, 0, False, 0.0, 0.0, 0, round(k, 2))
    bb = sp.getchannel('A').point(lambda q: 255 if q > 96 else 0).getbbox()
    return bb[0] - ax, bb[2] - ax


def fit_xy(ep, s, x, y):
    f = s.get('_fit')
    if f is None:
        f = s['_fit'] = shot_fit(ep, s)
    return f[0] + f[1] * (x - f[2]), y - LIFT


def shot_fit(ep, s):
    """(target centre, squeeze, source centre) so every character's rest pose fits the safe width at the camera's
    closest zoom."""
    g = S.build(setname(s))['grid']
    zx0, _, z = cam_view(s['cam'], 1.0)
    KC = SAFE['key_content']
    lo, hi = (KC['x0'] * W + 14) / z + zx0, (KC['x1'] * W - 14) / z + zx0
    if setname(s) == 'walk':  # the walk pans the line-up by +-WALK_PAN
        lo, hi = lo + WALK_PAN, hi - WALK_PAN
    spans = []
    for who, spec in s['cast'].items():
        x, _ = g.at(spec[0], spec[1], spec[2] if len(spec) > 2 else 0)
        a, b = rest_width(who, SCALE.get(who, 1.6) * WORLD_K)
        spans.append((x, a, b))
    if not spans:
        return (0.0, 1.0, 0.0)
    left = min(x + a for x, a, b in spans)
    right = max(x + b for x, a, b in spans)
    c = (left + right) / 2
    k = min(1.0, (hi - lo) / max(right - left, 1))
    # squeeze centres, not widths: solve for the squeeze that fits the outer edges
    xs = [x for x, a, b in spans]
    m = (min(xs) + max(xs)) / 2
    for _ in range(30):
        l2 = min(m + k * (x - m) + a for x, a, b in spans)
        r2 = max(m + k * (x - m) + b for x, a, b in spans)
        if r2 - l2 <= hi - lo + 0.5:
            break
        k *= 0.97
    l2 = min(m + k * (x - m) + a for x, a, b in spans)
    r2 = max(m + k * (x - m) + b for x, a, b in spans)
    shift = 0.0
    if l2 < lo:
        shift = lo - l2
    elif r2 > hi:
        shift = hi - r2
    return (m + shift, k, m)


def prog_shot(s, t):
    return min(max((t - s['t0']) / max(s['t1'] - s['t0'], 1e-3), 0), 1)


def setname(s):
    return {'walk': 'walk'}.get(s['set'], s['set'])


def draw_actor(ep, s, img, who, t, ev):
    x, y, k, a = place(ep, s, who, t)
    if a <= 0:
        return
    mouth, arm, look, speaking = actor_state(ep, s, who, t, ev)
    bl = blink(t, SEEDS.get(who, 0))
    walking = setname(s) == 'walk' or (s['enter'].get(who, (None,))[0] in ('walk', 'roll') and
                                         t - s['events'][s['enter'][who][1]]['t0'] < 1.4)
    if speaking:
        y -= abs(math.sin((t - ev['t0']) * 6)) * 6
    if walking:
        y -= abs(math.sin(t * 9)) * 14
    # special poses
    lying = False
    if ep.hook is not None and hasattr(ep.hook, 'pose'):
        x, y, bl, arm = ep.hook.pose(ep, s, who, t, x, y, bl, arm)
    elif s['set'] == 'shop2' and who in ('kabir', 'chutki'):
        e = ep.ev(s, 'r1')
        lying = e is None or t < e['t1'] - 0.4
    if ep.id == 'cmp01' and s['set'] == 'game' and who == 'jeebo':
        e = ep.ev(s, 'j5')
        if e and t > e['t1']:
            bl, arm = True, 0.0
    tq = int(t * 8) if who in ('pixel', 'pixel2', 'jeebo', 'gadbad', 'seekho', 'coach', 'ai') else 0
    sp, (ax, ay) = sprite(who, round(mouth * 2) / 2, bl, look, round(arm * 4) / 4, tq, round(k, 2))
    if lying:
        sp = sp.rotate(90 if who == 'kabir' else -90, expand=True, resample=Image.NEAREST)
        ax, ay = sp.width / 2, sp.height - 10
    if ep.hook is not None and hasattr(ep.hook, 'tweak'):
        sp, ax, ay = ep.hook.tweak(ep, s, who, t, sp, ax, ay)
        if sp is None:
            return
    if a < 1:
        sp = sp.copy(); sp.putalpha(sp.getchannel('A').point(lambda q: int(q * a)))
    shadow(img, x, y, sp.width * 0.4 if who != 'pixel' else 60, FLOAT.get(who, 0))
    img.alpha_composite(sp, (int(x - ax), int(y - ay)))
    if LAYOUT is not None:
        rec('actor', who, (int(x - ax), int(y - ay), int(x - ax) + sp.width, int(y - ay) + sp.height), sp.getchannel('A'), a)


def shadow(img, x, y, w, lift):
    yy = y + lift
    ov = Image.new('RGBA', (int(w * 2) + 4, 40), (0, 0, 0, 0))
    ImageDraw.Draw(ov).ellipse([0, 4, ov.width - 1, 34], fill=(0, 0, 0, 60 if lift == 0 else 35))
    img.alpha_composite(ov, (int(x - ov.width / 2), int(yy - 20)))


# ---------------------------------------------------------------- props
@functools.lru_cache(maxsize=64)
def letter_block(ch, S_=64, kind='white', col=(50, 50, 70)):
    sp = v.block_sprite(kind, S_, int(0.28 * S_), int(0.5 * S_)).copy()
    d = ImageDraw.Draw(sp)
    d.text((S_ / 2, int(0.5 * S_) + S_ / 2), ch, font=S.pix(int(S_ * 0.5)), fill=col + (255,), anchor='mm')
    return sp


def put_block(img, g, x, y, z, kind, ch=None, size=None):
    S_ = size or g.S
    sp = letter_block(ch, S_, kind) if ch else v.block_sprite(kind, S_, int(0.28 * S_), int(0.5 * S_))
    sx, sy = g.screen(x, y, z) if size is None else (x, y)
    img.alpha_composite(sp, (int(sx), int(sy - int(0.5 * S_))))


def scroll_panel(steps, hi=-1, crossed=(), w=330):
    h = 90 + 64 * len(steps)
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([10, 14, w + 10, h + 6], fill=(255, 240, 200, 255), outline=(150, 100, 50, 255), width=4)
    d.rectangle([0, 0, w + 20, 22], fill=(190, 130, 70, 255)); d.rectangle([0, h, w + 20, h + 20], fill=(190, 130, 70, 255))
    d.text((w / 2 + 10, 52), 'RECIPE SCROLL', font=S.pix(16), fill=(120, 70, 30, 255), anchor='mm')
    for i, st in enumerate(steps):
        yy = 96 + i * 64
        if i == hi:
            d.rectangle([18, yy - 26, w + 2, yy + 26], fill=(255, 220, 120, 255))
        for j, l in enumerate(wrap(d, st, S.fred(24, 'SemiBold'), w - 40)[:2]):
            d.text((26, yy - 12 + j * 26), l, font=S.fred(24, 'SemiBold'), fill=(70, 45, 20, 255), anchor='lm')
        if i in crossed:
            for q in range(3):
                d.line([(20, yy - 14 + q * 12), (w, yy - 4 + q * 9)], fill=(140, 80, 220, 255), width=5)
    return im


TOWER_STEPS = ['1. Place a stone block', '2. Place a block on top', '3. Do it again, 100 times']


def screen_draw(img, rect, t, mode, p=0.0, text=True):
    x0, y0, x1, y1 = rect
    d = ImageDraw.Draw(img)
    if mode == 'off':
        d.rectangle(rect, fill=(25, 30, 45, 255)); return
    d.rectangle(rect, fill=(28, 42, 92, 255))
    w, h = x1 - x0, y1 - y0
    if mode in ('tower', 'build'):
        d.rectangle([x0, y1 - h * 0.18, x1, y1], fill=(80, 170, 70, 255))
        n = 9 if mode == 'tower' else int(9 * p)
        bs = h * 0.075
        for i in range(n):
            yy = y1 - h * 0.18 - (i + 1) * bs
            d.rectangle([x0 + w * 0.45, yy, x0 + w * 0.45 + bs, yy + bs - 2], fill=(160, 165, 175, 255), outline=(90, 90, 100, 255))
        d.rectangle([x0 + w * 0.78, y0 + h * 0.1, x0 + w * 0.9, y0 + h * 0.22], fill=(255, 236, 140, 255))
    if mode == 'type':
        s_ = 'build me a gulab jamun'
        n = int(len(s_) * p)
        d.text((x0 + 18, y0 + h * 0.4), '> ' + s_[:n] + ('_' if (t * 3) % 1 < 0.5 else ''), font=S.pix(13),
               fill=(160, 255, 170, 255), anchor='lm')
    if mode == 'huh':
        d.text((x0 + 18, y0 + h * 0.3), '> build me a gulab jamun', font=S.pix(13), fill=(160, 255, 170, 255), anchor='lm')
        if (t * 2) % 1 < 0.7:
            d.text(((x0 + x1) / 2, y0 + h * 0.65), '???', font=S.pix(40), fill=(255, 220, 90, 255), anchor='mm')
    if mode == 'glow':
        a = int(255 * min(1, p))
        ov = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(ov).rectangle([x0 - 40 * p, y0 - 40 * p, x1 + 40 * p, y1 + 40 * p], fill=(220, 250, 255, a))
        img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(12)))
    if mode == 'pixel':
        sp, (ax, ay) = sprite('pixel', round(p * 2) / 2, False, 0.0, 0.0, int(t * 8), 0.75)
        img.alpha_composite(sp, (int((x0 + x1) / 2 - sp.width / 2), int((y0 + y1) / 2 - sp.height / 2)))
    if mode == 'garbage':
        rng = random.Random(int(t * 10))
        for r_ in range(6):
            s_ = ''.join(rng.choice('jjjkkk;;;;llll////') for _ in range(14))
            d.text((x0 + 12, y0 + 18 + r_ * 26), s_, font=S.pix(12), fill=(160, 255, 170, 255), anchor='lm')
    if mode == 'picture':
        d.rectangle(rect, fill=(120, 190, 255, 255))
        d.rectangle([x0, y1 - h * 0.2, x1, y1], fill=(80, 170, 70, 255))
        bs = h * 0.07
        for i in range(int(10 * p)):
            yy = y1 - h * 0.2 - (i + 1) * bs
            d.rectangle([x0 + w * 0.46, yy, x0 + w * 0.46 + bs, yy + bs - 2], fill=(160, 165, 175, 255), outline=(90, 90, 100, 255))
        d.rectangle([x0 + w * 0.8, y0 + h * 0.08, x0 + w * 0.9, y0 + h * 0.2], fill=(255, 236, 140, 255))
    # scanline sheen
    d.rectangle([x0, y0, x1, y0 + 6], fill=(255, 255, 255, 40))


def gadbads(img, g, t, spots, t0, seed=0):
    for i, (x, z) in enumerate(spots):
        if t < t0 + i * 0.25:
            continue
        hop = abs(math.sin((t - t0) * 5 + i)) * 50
        sx, sy = g.at(x + 0.6 * math.sin((t - t0) * 1.3 + i * 2), z)
        sp, (ax, ay) = sprite('gadbad', 0.5 if (t * 6 + i) % 1 < 0.5 else 0, False, 0.0, 0.0, int(t * 8), 1.0, i + seed)
        img.alpha_composite(sp, (int(sx - ax), int(sy - ay - hop)))


def icon(kind, size=150):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    s = size
    d.rounded_rectangle([4, 4, s - 4, s - 4], radius=24, fill=(255, 255, 255, 235), outline=(60, 60, 90, 255), width=4)
    if kind == 'phone':
        d.rounded_rectangle([s * .34, s * .14, s * .66, s * .86], radius=10, fill=(40, 44, 60, 255))
        d.rectangle([s * .38, s * .22, s * .62, s * .74], fill=(120, 210, 255, 255))
    elif kind == 'billing':
        d.rectangle([s * .2, s * .42, s * .8, s * .82], fill=(120, 120, 140, 255))
        d.rectangle([s * .3, s * .16, s * .7, s * .42], fill=(250, 250, 240, 255), outline=(150, 150, 150, 255))
        for k in range(3):
            d.line([(s * .35, s * (.22 + k * .06)), (s * .65, s * (.22 + k * .06))], fill=(120, 120, 120, 255), width=3)
        d.rectangle([s * .28, s * .5, s * .5, s * .6], fill=(140, 255, 160, 255))
    elif kind == 'tv':
        d.rectangle([s * .15, s * .24, s * .85, s * .7], fill=(40, 44, 60, 255))
        d.rectangle([s * .2, s * .28, s * .8, s * .66], fill=(255, 170, 90, 255))
        d.line([(s * .4, s * .7), (s * .32, s * .84)], fill=(40, 44, 60, 255), width=6)
        d.line([(s * .6, s * .7), (s * .68, s * .84)], fill=(40, 44, 60, 255), width=6)
    elif kind == 'washer':
        d.rectangle([s * .22, s * .16, s * .78, s * .86], fill=(230, 235, 245, 255), outline=(90, 90, 110, 255), width=4)
        d.ellipse([s * .32, s * .36, s * .68, s * .72], fill=(120, 190, 255, 255), outline=(60, 60, 90, 255), width=5)
    elif kind == 'traffic':
        d.rectangle([s * .38, s * .1, s * .62, s * .9], fill=(40, 44, 60, 255))
        for k, c in enumerate([(240, 70, 70), (250, 210, 60), (90, 210, 100)]):
            d.ellipse([s * .42, s * (.16 + k * .24), s * .58, s * (.32 + k * .24)], fill=c + (255,))
    elif kind == 'microwave':
        d.rectangle([s * .14, s * .26, s * .86, s * .74], fill=(220, 220, 230, 255), outline=(90, 90, 110, 255), width=4)
        d.rectangle([s * .2, s * .32, s * .62, s * .68], fill=(60, 64, 80, 255))
        d.rectangle([s * .68, s * .34, s * .8, s * .44], fill=(140, 255, 160, 255))
    return im


def pop_in(img, im, cx, cy, t, t0):
    p = t - t0
    if p < 0:
        return
    k = min(1, p / 0.25) * (1 + 0.15 * math.sin(min(p / 0.4, 1) * math.pi))
    sp = im.resize((max(1, int(im.width * k)), max(1, int(im.height * k))), Image.LANCZOS)
    paste_center(img, sp, cx, cy)


def bubble(img, cx, cy, text, size=60):
    lb = label(text, size, (60, 40, 90), (255, 255, 255, 240), 'pix', (22, 28), 26)
    paste_center(img, lb, cx, cy)


def back_props(ep, s, t, img, g, info):
    if ep.hook is not None:
        return ep.hook.back_props(ep, s, t, img, g, info)
    name = s['set']
    ev = ep.event_at(s, t)
    if name in ('shop', 'pull', 'shop2', 'try', 'board') and info['screen']:
        rect = info['screen']
        mode, p = 'tower', 1.0
        if s['i'] == 0:
            b, ty = ep.ev(s, 'build'), ep.ev(s, 'typing')
            if t < b['t0']:
                mode = 'off' if t < s['t0'] + 0.6 else 'build'
                p = 0.1
            elif t < ep.ev(s, 'c1')['t1']:
                mode, p = 'build', prog(b, t, (ep.ev(s, 'c1')['t1'] - b['t0']) * 0.8)
            if ty and t >= ty['t0']:
                mode, p = ('type', prog(ty, t)) if t < ty['t1'] else ('huh', 1)
        elif name in ('shop', 'pull'):
            mode = 'huh'
            gl = ep.ev(s, 'glow') or ep.ev(s, 'n2')
            m4 = ep.ev(s, 'm4')
            if m4 and t > m4['t0'] + 0.4:
                mode, p = 'glow', prog(m4, t)
            if name == 'pull':
                mode, p = 'glow', 1.0
        elif name == 'shop2':
            mode = 'off'
            p6 = ep.ev(s, 'p6')
            cw = ep.ev(s, 'catwalk')
            if p6 and t >= ep.ev(s, 'k14')['t0']:
                mode = 'pixel'
                p = actor_state(ep, dict(s, cast={'pixel': (0, 0)}), 'pixel', t, ev)[0] if ev and ev.get('who') == 'pixel' else 0
            if cw and cw['t0'] + 0.8 < t < ep.ev(s, 'p7')['t1']:
                mode = 'garbage'
        elif name == 'try':
            mode = 'tower'
        screen_draw(img, rect, t, mode, p)
    if name == 'board':
        e = ep.ev(s, 'pin')
        k = ease(prog(e, t, 0.5))
        note = Image.new('RGBA', (250, 230), (0, 0, 0, 0))
        d = ImageDraw.Draw(note)
        d.rectangle([0, 0, 249, 229], fill=(255, 245, 150, 255), outline=(200, 170, 60, 255), width=4)
        d.ellipse([112, 6, 136, 30], fill=(220, 50, 50, 255))
        d.text((125, 60), 'BUG #1', font=S.pix(22), fill=(200, 50, 50, 255), anchor='mm')
        for j, l in enumerate(['Is a computer', 'CLEVER?', 'or just FAST?']):
            d.text((125, 108 + j * 38), l, font=S.kalam(34), fill=(40, 40, 70, 255), anchor='mm')
        x0, y0 = g.screen(0.6, 8.6, 12)
        paste_center(img, note.rotate(-4, expand=True, resample=Image.BICUBIC), x0 + 125, y0 + 115 - (1 - k) * 60, alpha=k)
    if name == 'forge':
        sp = scroll_panel(TOWER_STEPS, hi=-1)
        j4 = ep.ev(s, 'j4')
        hi = -1
        if j4 and t >= j4['t0']:
            hi = min(2, int(prog(j4, t) * 4) - 1) if t < j4['t1'] else 2
            sp = scroll_panel(TOWER_STEPS, hi=hi)
        x0, y0 = g.at(4, 10, 1)
        img.alpha_composite(sp, (int(x0 - sp.width / 2), int(y0 - sp.height - SCROLL_UP)))
        rec('prop', 'scroll', (x0 - sp.width / 2, y0 - sp.height - SCROLL_UP, x0 + sp.width / 2, y0 - SCROLL_UP))
        # the tower
        n = 0
        if j4 and t >= j4['t0'] + 1.0:
            n = int(min(13, 1 + (t - j4['t0'] - 1.0) * 3.2))
        for i in range(n):
            put_block(img, g, 0, 1 + i, 12, 'stone')
        p3 = ep.ev(s, 'p3')
        if p3 and p3['t0'] <= t < p3['t1'] + 0.5:
            d = ImageDraw.Draw(img)
            fx, fy = g.at(11, 15, 2)
            for k in range(10):
                a = (t * 4 + k * 0.6) % 1
                yy = fy - 200 + k * 40
                d.line([(fx - 300 + a * 600, yy), (fx - 200 + a * 600, yy)], fill=(255, 240, 160, 200), width=6)
    if name == 'road':
        g1, j6, rd = ep.ev(s, 'g1'), ep.ev(s, 'j6'), ep.ev(s, 'road')
        crossed = ()
        if g1 and t >= g1['t0'] + 0.4:
            crossed = (0,) if t < g1['t1'] else (0, 2)
        sp = scroll_panel(TOWER_STEPS, hi=1 if j6 and t >= j6['t0'] else -1, crossed=crossed)
        x0, y0 = g.at(4, 10, 1)
        img.alpha_composite(sp, (int(x0 - sp.width / 2), int(y0 - sp.height - SCROLL_UP)))
        rec('prop', 'scroll', (x0 - sp.width / 2, y0 - sp.height - SCROLL_UP, x0 + sp.width / 2, y0 - SCROLL_UP))
        if rd and t >= rd['t0']:
            n = int(min(15, (t - rd['t0']) * 9))
            for i in range(n):
                put_block(img, g, -1 + i, 1, 12, 'stone')
        n6 = ep.ev(s, 'n6')
        if n6 and t >= n6['t0'] + 1.5:
            spots = [(4.2, 11.0), (6.0, 11.5)]
            p5 = ep.ev(s, 'p5')
            if p5 and t >= p5['t0']:
                spots += [(2.0, 10.5), (8.5, 10.0), (10.6, 11.0), (12.4, 9.5)]
            gadbads(img, g, t, spots, n6['t0'] + 1.5)
    if name == 'gate':
        m6, p2 = ep.ev(s, 'm6'), ep.ev(s, 'p2')
        t0 = m6['t0'] + (m6['t1'] - m6['t0']) * 0.55
        for i, ch in enumerate('GULAB'):
            tt = t - (t0 + i * 0.45)
            if tt < 0:
                continue
            fall = min(1.0, tt / 0.6)
            yy = 9.0 * (1 - fall * fall)
            put_block(img, g, 5.5 + i * 1.05, 1 + yy, 12, 'white', ch)
    if name == 'window':
        m8 = ep.ev(s, 'm8')
        p = prog(m8, t)
        screen_draw(img, info['screen'], t, 'picture', min(1, p * 2.5))
        d = ImageDraw.Draw(img)
        if p > 0.55:
            sx, sy = g.screen(14, 3, 13)
            for k in range(3):
                r = 60 + ((t * 120 + k * 40) % 120)
                d.arc([sx + 64 - r, sy + 80 - r, sx + 64 + r, sy + 80 + r], -50, 50, fill=(255, 255, 255, 200), width=6)
        if p > 0.78:
            sx, sy = g.screen(-1, 2, 13)
            q = ease((p - 0.78) / 0.2)
            d.rectangle([sx + 40, sy + 55 - 150 * q, sx + 150, sy + 55], fill=(255, 255, 255, 255), outline=(150, 150, 150, 255),
                        width=3)
            for k in range(4):
                yy = sy + 55 - 150 * q + 20 + k * 26
                if yy < sy + 50:
                    d.line([(sx + 55, yy), (sx + 135, yy)], fill=(120, 120, 140, 255), width=4)
    if name == 'vault':
        m9 = ep.ev(s, 'm9')
        p = prog(m9, t)
        tx, ty = g.at(6.9, 19.5, 3)
        if 0.45 < p:
            q = ease((p - 0.45) / 0.3)
            sx, sy = (1 - q) * 540 + q * tx, (1 - q) * 820 + q * (ty - 40)
            if q < 1:
                for i in range(5):
                    ImageDraw.Draw(img).rectangle([sx - 20, sy - (i + 1) * 40, sx + 20, sy - i * 40 - 2], fill=(160, 165, 175, 255),
                                                  outline=(90, 90, 100, 255), width=2)
            else:
                gl = Image.new('RGBA', (300, 300), (0, 0, 0, 0))
                ImageDraw.Draw(gl).ellipse([40, 40, 260, 260], fill=(255, 240, 150, int(140 * (0.6 + 0.4 * math.sin(t * 5)))))
                img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(30)), (int(tx - 150), int(ty - 190)))
    if name == 'game':
        c10, k10, p4, m10 = ep.ev(s, 'c10'), ep.ev(s, 'k10'), ep.ev(s, 'p4'), ep.ev(s, 'm10')
        for i, (ch, kind, f) in enumerate([('7', 'yellow', 0.15), ('8', 'orange', 0.6)]):
            ts = c10['t0'] + (c10['t1'] - c10['t0']) * f
            if t < ts:
                continue
            fall = min(1.0, (t - ts) / 0.5)
            x = 0.0 + i * 1.1
            yy = 6.0 * (1 - fall * fall)
            if k10 and t > k10['t0'] + 0.5:
                q = ease((t - k10['t0'] - 0.5) / 0.8)
                x = x + q * 4.5
            if not (k10 and t > k10['t0'] + 1.5):
                put_block(img, g, x + 0.5, 1 + yy, 9, kind, ch)
        if k10 and t > k10['t0'] + 1.4:
            n = int(min(15, (t - k10['t0'] - 1.4) * 6))
            bx, by = g.at(9.0, 8.0)
            for i in range(n):
                sp = v.block_sprite(['red', 'blue', 'yellow', 'teal', 'orange'][i % 5], 34, 10, 17)
                img.alpha_composite(sp, (int(bx - 17), int(by - 34 * (i + 1) - 17)))
            rec('prop', 'tower', (bx - 17, by - 34 * n - 17, bx + 17, by + 17))
            if n >= 15 and not (m10 and t > m10['t0'] + 1.0):
                paste_center(img, label('15', 40, (255, 255, 255), (60, 50, 120, 230), 'pix', (10, 14), 14), bx, by - 34 * 15 - 60)
        if k10 and t >= k10['t0']:
            e11 = ep.ev(s, 'k11')
            if t < e11['t1'] + 0.5:
                sx, sy = fit_xy(ep, s, *g.at(7.4, 5.0))
                sx -= 150
                lb = label('SCROLL:\nADD', 26, (120, 70, 30), (255, 240, 200, 245), 'pix', (14, 18), 10)
                paste_center(img, lb, sx + 150, sy - 470)
                rec('prop', 'scroll', (sx + 150 - lb.width / 2, sy - 470 - lb.height / 2, sx + 150 + lb.width / 2, sy - 470 + lb.height / 2))
        if p4 and t >= p4['t0'] and not (m10 and t > m10['t1']):
            px, py = fit_xy(ep, s, *g.at(11.6, 9.5))
            bubble(img, px, py - 470, '15', 70)
        if m10 and t >= m10['t0']:
            tx, ty = g.at(10.9, 13.5, 3)
            gl = Image.new('RGBA', (300, 300), (0, 0, 0, 0))
            ImageDraw.Draw(gl).ellipse([40, 40, 260, 260], fill=(255, 240, 150, int(120 * (0.6 + 0.4 * math.sin(t * 5)))))
            img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(30)), (int(tx - 150), int(ty - 190)))
        m12 = ep.ev(s, 'm12')
        if m12 and m12['t0'] <= t < ep.ev(s, 'k12')['t1']:
            pop_in(img, old_computers(), 540, 900, t, m12['t0'] + 0.2)
    if name == 'shop2' and g is not None:
        for lid, kind, (cx, cy) in [('c12', 'phone', (760, 900)), ('c13', 'billing', (300, 900)), ('c14', 'tv', (540, 860))]:
            e = ep.ev(s, lid)
            if e and e['t0'] <= t < ep.ev(s, 'k14')['t1']:
                pop_in(img, icon(kind, 170), cx, cy, t, e['t0'])
        e = ep.ev(s, 'p6')
        if e and e['t0'] <= t < e['t1'] + 0.6:
            for i, kind in enumerate(['washer', 'traffic', 'microwave']):
                pop_in(img, icon(kind, 150), 280 + i * 260, 880, t, e['t0'] + (e['t1'] - e['t0']) * (0.25 + i * 0.22))
    if name == 'try' and g is not None:
        k15 = ep.ev(s, 'k15')
        bx, by = g.at(7.0, 3.0)
        n = int(min(10, max(0, (t - k15['t0'] - 2) * 0.9)))
        for i in range(n):
            sp = v.block_sprite(['red', 'blue', 'yellow', 'teal', 'orange'][i % 5], 48, 13, 24)
            img.alpha_composite(sp, (int(bx - 24), int(by - 48 * (i + 1) - 24)))
        c16 = ep.ev(s, 'c16')
        if c16 and t >= c16['t0'] - 0.3:
            cx, cy = g.at(10.0, 3.6)
            ImageDraw.Draw(img).ellipse([cx + 70, cy - 220, cx + 130, cy - 160], fill=(120, 50, 25, 255), outline=(80, 30, 10, 255), width=4)
            ImageDraw.Draw(img).ellipse([cx + 84, cy - 210, cx + 100, cy - 196], fill=(230, 160, 120, 255))


@functools.lru_cache(maxsize=1)
def old_computers():
    """Long ago, 'computer' was a job: blocky people at desks doing sums."""
    w_, h_ = 640, 380
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w_ - 1, h_ - 1], fill=(240, 226, 190, 255), outline=(120, 90, 50, 255), width=10)
    d.rectangle([14, 14, w_ - 15, h_ - 15], fill=(214, 200, 168, 255))
    for i in range(3):
        sp, (ax, ay) = v.draw_person(['kabir', 'chutki', 'rafiq'][i], mouth=0, blinkk=False, look=0, arm=0.3, scale=0.55)
        sp = sp.convert('LA').convert('RGBA')
        im.alpha_composite(sp, (int(110 + i * 200 - ax), int(330 - ay)))
        d.rectangle([60 + i * 200, 260, 170 + i * 200, 290], fill=(120, 90, 60, 255))
        d.rectangle([80 + i * 200, 244, 150 + i * 200, 262], fill=(250, 250, 240, 255))
        d.text((115 + i * 200, 225), ['2+3', '7x8', '9-4'][i], font=S.pix(14), fill=(60, 50, 40, 255), anchor='mm')
    d.text((w_ / 2, 44), 'COMPUTERS, LONG AGO', font=S.pix(20), fill=(90, 60, 30, 255), anchor='mm')
    return im


def front_props(ep, s, t, img, g, info):
    if ep.hook is not None:
        return ep.hook.front_props(ep, s, t, img, g, info)
    name = s['set']
    if name == 'field':
        j2, wh, j3 = ep.ev(s, 'j2'), ep.ev(s, 'whirr'), ep.ev(s, 'j3')
        if wh and wh['t0'] <= t < wh['t1']:
            x, y, k, a = place(ep, s, 'jeebo', t)
            d = ImageDraw.Draw(img)
            rng = random.Random(int(t * 12))
            for q in range(8):
                ang = rng.uniform(0, math.tau)
                r = rng.uniform(80, 200)
                d.rectangle([x + 40 + r * math.cos(ang), y - 420 + r * math.sin(ang), x + 52 + r * math.cos(ang),
                             y - 408 + r * math.sin(ang)], fill=(255, 230, 120, 255))
        if j3 and j3['t0'] <= t < j3['t1'] + 0.6:
            x, y, k, a = place(ep, s, 'jeebo', t)
            bubble(img, x + 30, y - 560, '?', 70)
    if name == 'road':
        lo = ep.ev(s, 'logout')
        if lo and t >= lo['t0']:
            p = prog(lo, t)
            ov = Image.new('RGBA', (W, H), (255, 255, 255, int(255 * ease(p))))
            img.alpha_composite(ov)
    if name == 'shop2':
        cw = ep.ev(s, 'catwalk')
        if cw and cw['t0'] <= t < ep.ev(s, 'm17')['t1']:
            p = prog(cw, t)
            x0, y0 = g.at(14.5, 7.0, 3)
            x1, y1 = g.at(6.5, 7.0, 3)
            cx = x0 + (x1 - x0) * min(1, p)
            sp, (ax, ay) = v.draw_cat(t=t, scale=1.3)
            img.alpha_composite(sp, (int(cx - ax), int(y0 - ay)))
    if name == 'shop' and s['i'] == 0:
        ty = ep.ev(s, 'typing')
        if ty and ty['t0'] <= t < ty['t1']:
            x, y = g.at(9.5, 6.0, 3)
            d = ImageDraw.Draw(img)
            if int(t * 10) % 2:
                d.rectangle([x - 60, y - 50, x + 40, y - 30], fill=(255, 255, 255, 120))


# ---------------------------------------------------------------- special shots
def pull_frame(ep, s, t, img, g, info):
    """The shop falls apart into blocks and everyone is pulled into the screen."""
    if ep.hook is not None and hasattr(ep.hook, 'pull_frame'):
        return ep.hook.pull_frame(ep, s, t, img, g, info)
    n2, fall = ep.ev(s, 'n2'), ep.ev(s, 'fall')
    start = n2['t0'] + (n2['t1'] - n2['t0']) * 0.35
    total = fall['t1'] - start
    p = max(0.0, t - start) * 2.4 / max(total, 2.4)  # the shop crumbles across the whole line and scream
    base = img.copy()
    out = Image.new('RGBA', (W, H), (12, 10, 30, 255))
    # tunnel of coloured squares rushing out from the screen centre
    rect = info['screen']
    cx, cy = (rect[0] + rect[2]) / 2, (rect[1] + rect[3]) / 2
    d = ImageDraw.Draw(out)
    rng = random.Random(1)
    for k in range(90):
        a = rng.uniform(0, math.tau)
        sp_ = rng.uniform(0.6, 1.4)
        r = ((t * 260 * sp_ + k * 37) % 1200)
        sz = 6 + r * 0.05
        c = rng.choice([(90, 230, 255), (255, 210, 80), (150, 255, 150), (255, 120, 180), (200, 160, 255)])
        x, y = cx + r * math.cos(a), cy + r * math.sin(a) * 1.4
        d.rectangle([x - sz, y - sz, x + sz, y + sz], fill=c + (255,))
    T = 64
    rng = random.Random(7)
    for by in range(0, H, T):
        for bx in range(0, W, T):
            dist = math.hypot(bx + T / 2 - cx, by + T / 2 - cy)
            delay = 0.15 + (1 - dist / 1400) * 0.4 + rng.uniform(0, 0.6)
            q = p - delay
            if q <= 0:
                out.alpha_composite(base.crop((bx, by, bx + T, by + T)), (bx, by))
                continue
            dy = 900 * q * q
            dx = (bx - cx) * 0.4 * q
            if by + dy > H + 60:
                continue
            tile = base.crop((bx, by, bx + T, by + T)).rotate(rng.uniform(-90, 90) * min(q, 1), expand=False)
            out.alpha_composite(tile, (int(bx + dx), int(by + dy)))
    # darkness, then a pair of fuzzy purple eyes blink open: someone is waiting inside
    if t >= fall['t1']:
        out = Image.new('RGBA', (W, H), (6, 4, 14, 255))
        g0 = ep.ev(s, 'g0')
        q = (t - g0['t0']) / 0.5
        if q > 0:
            a = ease(min(1.0, q))
            dd = ImageDraw.Draw(out)
            ex, ey = W / 2 + 30 * math.sin(t * 2.2), H * 0.46
            blink = 0.15 if (t - g0['t0']) % 1.7 > 1.55 else 1.0
            # faint static cube behind the eyes
            fz = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            fd = ImageDraw.Draw(fz)
            rr = random.Random(int(t * 12))
            for k in range(260):
                x, y = ex + rr.uniform(-190, 190), ey + rr.uniform(-170, 190)
                c = rr.choice([(120, 70, 200), (170, 110, 255), (90, 50, 160)])
                fd.rectangle([x, y, x + 14, y + 14], fill=c + (int(110 * a),))
            out.alpha_composite(fz)
            for sx in (-80, 80):
                glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
                gd = ImageDraw.Draw(glow)
                gd.rectangle([ex + sx - 70, ey - 70 * blink, ex + sx + 70, ey + 70 * blink], fill=(200, 140, 255, int(140 * a)))
                out.alpha_composite(glow.filter(ImageFilter.GaussianBlur(28)))
                dd.rectangle([ex + sx - 44, ey - 44 * blink, ex + sx + 44, ey + 44 * blink], fill=(240, 225, 255, int(255 * a)))
                dd.rectangle([ex + sx - 14 + 10 * math.sin(t * 3), ey - 16 * blink, ex + sx + 18 + 10 * math.sin(t * 3), ey + 16 * blink],
                             fill=(40, 10, 70, int(255 * a)))
    # white flash at the very end
    end = s['t1'] - 0.4
    if t > end:
        out.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * ease((t - end) / 0.4)))))
    return out


LOGO_FONT = {  # 4x5 block letters (own design)
    'C': ['1111', '1000', '1000', '1000', '1111'], 'O': ['1111', '1001', '1001', '1001', '1111'],
    'M': ['10001', '11011', '10101', '10001', '10001'], 'P': ['1111', '1001', '1111', '1000', '1000'],
    'U': ['1001', '1001', '1001', '1001', '1111'], 'T': ['11111', '00100', '00100', '00100', '00100'],
    'E': ['1111', '1000', '1110', '1000', '1111'], 'R': ['1110', '1001', '1110', '1010', '1001'],
    'S': ['1111', '1000', '1111', '0001', '1111'],
}


@functools.lru_cache(maxsize=1)
def logo_cells():
    cells, x = [], 0
    for ch in 'COMPUTERS':
        rows = LOGO_FONT[ch]
        for r, row in enumerate(rows):
            for c, bit in enumerate(row):
                if bit == '1':
                    cells.append((x + c, 4 - r, ch))
        x += len(rows[0]) + 1
    return cells, x - 1


def intro_frame(t, text=True):
    """5.5 s opener: blocks rain down and build THE WAYS OF COMPUTERS, Pixel bounces across, sparkle."""
    img = v.sky((40, 30, 110), (120, 80, 200), sun=False, clouds=False)
    d = ImageDraw.Draw(img)
    rng = random.Random(3)
    for k in range(70):   # pixel stars
        x, y = rng.randint(0, W), rng.randint(0, H)
        tw = 0.5 + 0.5 * math.sin(t * 4 + k)
        s_ = 4 + 4 * (k % 3)
        d.rectangle([x, y, x + s_, y + s_], fill=(255, 255, 255, int(120 + 120 * tw)))
    cells, width = logo_cells()
    BS = 20
    DXs, DYs = 6, 10
    x0 = (W - width * BS) / 2 - 10
    base_y = 1040
    cols = {'C': 'red', 'O': 'orange', 'M': 'yellow', 'P': 'teal', 'U': 'blue', 'T': 'purple', 'E': 'pink', 'R': 'red',
            'S': 'orange'}
    order = sorted(range(len(cells)), key=lambda i: (cells[i][0], cells[i][1]))
    for rank, i in enumerate(order):
        cx, cy, ch = cells[i]
        t0 = 0.25 + rank * (1.7 / len(cells))
        if t < t0:
            continue
        q = min(1.0, (t - t0) / 0.35)
        yy = base_y - cy * BS - (1 - q * q) * 900
        sp = v.block_sprite(cols[ch], BS, DXs, DYs)
        img.alpha_composite(sp, (int(x0 + cx * BS), int(yy - DYs)))
    # logo bump when complete
    if text:
        k = ease((t - 2.1) / 0.4)
        if k > 0:
            paste_center(img, label('THE WAYS OF', 58, (255, 236, 140), None, 'pix', (0, 0), 0, stroke=5), 540, 800, alpha=k)
        k2 = ease((t - 3.0) / 0.4)
        if k2 > 0:
            paste_center(img, label('Super fast. Not super smart.', 44, (220, 230, 255), None, 'fred', (0, 0), 0), 540,
                         1160, alpha=k2)
    # Pixel bounces along the top of the letters
    if t > 1.9:
        p = min(1.0, (t - 1.9) / 2.2)
        px = x0 + 40 + p * (width * BS - 80)
        hop = abs(math.sin(p * math.pi * 5)) * 110
        sp, (ax, ay) = sprite('pixel', 0.5 if t > 4.2 else 0, False, 1.0, 0.0, int(t * 8), 0.75)
        img.alpha_composite(sp, (int(px - ax), int(base_y - 4 * BS - DYs - hop - ay)))
    # sparkle sweep at the end
    if t > 4.3:
        p = ease((t - 4.3) / 0.6)
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).polygon([(p * 1400 - 300, 700), (p * 1400 - 180, 700), (p * 1400 - 380, 1200),
                                    (p * 1400 - 500, 1200)], fill=(255, 255, 255, 110))
        img.alpha_composite(ov)
    if t > INTRO_LEN - 0.25:
        img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(255 * (t - INTRO_LEN + 0.25) / 0.25))))
    return img


def title_frame(ep, s, t, text):
    info = S.build('title')
    img = info['bg'].copy()
    a = prog_shot(s, t)
    # floating blocks
    rng = random.Random(5)
    for k in range(10):
        x = rng.randint(60, 980)
        y = 500 + rng.randint(0, 700) + 20 * math.sin(t * 2 + k)
        sp = v.block_sprite(rng.choice(['grass', 'stone', 'gold', 'teal', 'brick']), 60, 17, 30)
        img.alpha_composite(sp, (x, int(y)))
    img.alpha_composite(Image.new('RGBA', (W, H), (20, 20, 60, 70)))
    if text:
        k = ease(a / 0.25)
        paste_center(img, label('BLOCKPUR', 64, (255, 236, 140), None, 'pix', (0, 0), 0, stroke=6), 540, 560, alpha=k)
        k2 = ease((a - 0.2) / 0.2)
        paste_center(img, label(ep.st.SEASON_LINE, 46, (240, 244, 255), None, 'fred', (0, 0), 0, stroke=3), 540, 700, alpha=k2)
        ttl = ep.st.TITLE       # a long title takes two lines, so it stays inside the safe width
        if _meas.textlength(ttl, font=S.baloo(60)) + 68 > TX1 - TX0:
            ws = ttl.split()
            k_ = min(range(1, len(ws)), key=lambda i: max(_meas.textlength(' '.join(q), font=S.baloo(60)) for q in (ws[:i], ws[i:])))
            ttl = ' '.join(ws[:k_]) + '\n' + ' '.join(ws[k_:])
        paste_center(img, label(ttl, 60, (255, 255, 255), (230, 90, 120, 255), 'baloo', (12, 34), 30), 540,
                     820 + (34 if '\n' in ttl else 0), alpha=k2)
    sp, (ax, ay) = sprite('pixel', 0, False, 0.0, 0.0, int(t * 8), 1.2)
    img.alpha_composite(sp, (int(540 - ax), int(1400 - ay - 30 * abs(math.sin(t * 4)))))
    return img


def word_card(word, meaning, i, text):
    cols = [(90, 200, 255), (255, 200, 90), (140, 230, 140), (255, 150, 200)]
    w_, h_ = 760, 200
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w_ - 1, h_ - 1], fill=(28, 40, 80, 240), outline=cols[i] + (255,), width=6)
    d.rectangle([0, 0, 24, h_ - 1], fill=cols[i] + (255,))
    if text:
        d.text((50, 60), word, font=S.baloo(64), fill=cols[i] + (255,), anchor='lm')
        for k, l in enumerate(wrap(d, meaning, S.fred(40, 'Medium'), w_ - 90)[:2]):
            d.text((50, 125 + k * 46), l, font=S.fred(40, 'Medium'), fill=(240, 244, 255, 255), anchor='lm')
    return im


@functools.lru_cache(maxsize=2)
def source_card(lines):
    w_, h_ = 780, 440
    im = Image.new('RGBA', (w_, h_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w_ - 1, h_ - 1], fill=(252, 250, 240, 255), outline=(120, 90, 60, 255), width=6)
    d.text((w_ / 2, 70), lines[0], font=S.baloo(50), fill=(40, 60, 140, 255), anchor='mm')
    y = 150
    for l in lines[1:]:
        for wl in wrap(d, l, S.fred(38, 'Medium'), w_ - 80):
            d.text((w_ / 2, y), wl, font=S.fred(38, 'Medium'), fill=(40, 40, 50, 255), anchor='mm')
            y += 50
        y += 16
    return im


@functools.lru_cache(maxsize=4)
def soft_bg(name):
    im = S.build(name)['bg'].filter(ImageFilter.GaussianBlur(10))
    im.alpha_composite(Image.new('RGBA', (W, H), (16, 24, 60, 120)))
    return im


def words_frame(ep, s, t, text, img):
    img.alpha_composite(soft_bg('field'))
    # the cards come with spoken lines, or (cmp11 on, to save voice credits) with silent beats named w1, w2, w3...
    says = [e.get('lid') or e['name'] for e in s['events'] if e.get('lid') or re.fullmatch(r'w\d', e.get('name', ''))]
    p8 = ep.ev(s, says[0])
    if text:
        paste_center(img, label('TECH WORDS', 54, (255, 236, 140), None, 'pix', (0, 0), 0, stroke=5), 540, 330,
                     alpha=ease(prog(p8, t, 0.4)))
    for i, lid in enumerate(says[1:5]):
        e = ep.ev(s, lid)
        if e and t >= e['t0']:
            k = ease((t - e['t0']) / 0.3)
            card = word_card(*ep.st.WORDS[i], i, text)
            img.alpha_composite(card, (int(130 - (1 - k) * 600), 430 + i * 225))
    src = ep.ev(s, 'source')
    if src and t >= src['t0']:
        k = ease((t - src['t0']) / 0.35)
        img.alpha_composite(Image.new('RGBA', (W, H), (10, 14, 40, int(170 * k))))
        if text:
            paste_center(img, source_card(tuple(ep.st.SOURCE)), 540, 760, alpha=k)


def end_overlay(ep, s, t, text, img):
    e = ep.ev(s, 'end')
    if not e or t < e['t0']:
        return
    a = ease((t - e['t0']) / 0.5)
    img.alpha_composite(Image.new('RGBA', (W, H), (16, 26, 60, int(225 * a))))
    if text:
        paste_center(img, label('THE WAYS OF', 40, (200, 230, 255), None, 'pix', (0, 0), 0, stroke=4), 540, 520, alpha=a)
        paste_center(img, label('COMPUTERS', 66, (255, 220, 90), None, 'pix', (0, 0), 0, stroke=6), 540, 630, alpha=a)
        paste_center(img, label(getattr(ep.st, 'NUGGET', 'A computer is super fast,\nnot super smart.'), 50, (240, 244, 255), None, 'fred', (0, 0), 0),
                     540, 820, alpha=a)
        paste_center(img, label('waysofwise.com', 44, (150, 210, 255), None, 'fred', (0, 0), 0), 540, 1000, alpha=a)
    sp, (ax, ay) = sprite('pixel', 0, False, 0.0, 0.0, int(t * 8), 1.0)
    img.alpha_composite(sp, (int(540 - ax), int(1420 - ay - 20 * abs(math.sin(t * 5)))))


# ---------------------------------------------------------------- one frame
def cam_view(cam, p):
    """(x0, y0, z): the part of the picture a camera shows, as its top-left corner and zoom."""
    if not cam:
        return 0.0, 0.0, 1.0
    z0, z1, fx, fy = cam
    z = z0 + (z1 - z0) * ease(p)
    if abs(z - 1) < 1e-3:
        return 0.0, 0.0, 1.0
    cw, ch = W / z, H / z
    return min(max(fx - cw / 2, 0), W - cw), min(max(fy - ch / 2, 0), H - ch), z


def camera(img, cam, p):
    x0, y0, z = cam_view(cam, p)
    if LAYOUT is not None:
        for it in LAYOUT:
            b = it['box']
            it['box'] = ((b[0] - x0) * z, (b[1] - y0) * z, (b[2] - x0) * z, (b[3] - y0) * z)
    if z == 1.0:
        return img
    cw, ch = W / z, H / z
    return img.transform((W, H), Image.EXTENT, (x0, y0, x0 + cw, y0 + ch), Image.BILINEAR)



# ---------------------------------------------------------------- the real world (round, soft art)
REAL = ('shop', 'board', 'scan', 'pull', 'shop2', 'try')


def real_pix(ep, s, who, t):
    """How far a character has broken into squares (0..1) in the scan and pull shots."""
    if s['set'] == 'pull':
        return 1.0
    if s['set'] != 'scan':
        return 0.0
    sc = ep.ev(s, 'scan')
    if who == 'kabir':
        ks = ep.ev(s, 'ks')
        return min(1.0, 0.45 + 0.55 * prog(ks, t)) if ks and t >= ks['t0'] else 0.0
    x = s['cast'][who][0]
    if who == 'mausa':
        x += 0 if s['set'] == 'scan' else (160 if x < 455 else -160)   # where his leap ended
    cross = sc['t0'] + (sc['t1'] - sc['t0']) * (W + 120 - x) / (W + 240)
    return min(1.0, max(0.0, (t - cross) / 0.9))


def real_place(ep, s, who, t):
    x, y, k = s['cast'][who]
    a = 1.0
    ent = s['enter'].get(who)
    if ent:
        kind, key = ent
        e = ep.ev(s, key) if isinstance(key, str) else s['events'][key]
        if kind == 'peek':
            q = ease((t - e['t0']) / 0.9)
            y += (1 - q) * 110
            a = max(0.0, min(1.0, q))
        elif kind == 'walkin':
            p = (t - e['t0'] + 0.3) / 1.0
            if p < 0:
                a = 0
            x -= (1 - ease(min(max(p, 0), 1))) * 700
        elif kind == 'walkin_r':
            p = (t - e['t0']) / 1.2
            x += (1 - ease(min(max(p, 0), 1))) * 600
        elif kind == 'exit':
            p = (t - e['t1']) / 1.0
            if p > 0:
                x -= ease(min(p, 1)) * 800
                a = 1.0 if p < 1 else 0.0
        elif kind == 'leap':     # towards the keyboard, under the middle of the screen
            dx = 0 if s['set'] == 'scan' else (160 if x < 455 else -160)   # in the scan he hops on the spot
            p = (t - e['t0']) / 0.7
            if 0 < p < 1:
                x += p * dx
                y -= math.sin(p * math.pi) * 160
            elif p >= 1:
                x += dx
    if who == 'chutki' and s['set'] == 'scan':
        cl = ep.ev(s, 'climb')
        if cl and t >= cl['t0']:
            y -= ease(prog(cl, t)) * 70
    return x, y, k, a


def draw_real_actor(ep, s, img, who, t, ev):
    x, y, k, a = real_place(ep, s, who, t)
    if a <= 0:
        return
    mouth, arm, look, speaking = actor_state(ep, s, who, t, ev)
    bl = blink(t, SEEDS.get(who, 0))
    wide = s['set'] in ('scan', 'pull') and who in ('kabir', 'mausa', 'chutki') and real_pix(ep, s, who, t) > 0
    if speaking:
        y -= abs(math.sin((t - ev['t0']) * 6)) * 5
    im, (ax, ay) = R.char(who, mouth, look, speaking, bl and not wide, k, wide)
    if ep.id == 'cmp01' and s['set'] == 'shop2' and who in ('kabir', 'chutki'):
        e = ep.ev(s, 'r1')
        if e is None or t < e['t1'] - 0.4:
            im, (ax, ay) = R.lying(im, who)
            x -= 145 if who == 'kabir' else 90     # lying down they are wide: keep inside the safe area, side by side
    px = real_pix(ep, s, who, t)
    if px > 0:
        im = R.pixelate(im, px)
    if a < 1:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda q: int(q * a)))
    img.alpha_composite(im, (int(x - ax), int(y - ay)))
    if LAYOUT is not None:
        rec('actor', who, (int(x - ax), int(y - ay), int(x - ax) + im.width, int(y - ay) + im.height), im.getchannel('A'), a)


def real_scene(ep, s, t, text):
    name = s['set']
    info = R.info('board' if name == 'board' else 'room')
    img = info['bg'].copy()
    ev = ep.event_at(s, t)
    if info.get('screen') and name != 'pull':
        rec('prop', 'screen', info['screen'])     # the PC screen: nobody may stand in front of it (the founder, 2026-12-19)
    if ep.hook is not None:
        ep.hook.real_back(ep, s, t, img, info)
        for who in sorted(s['cast'], key=lambda w_: s['cast'][w_][1]):
            draw_real_actor(ep, s, img, who, t, ev)
        img = ep.hook.real_front(ep, s, t, img, info)
        return camera(img, s['cam'], prog_shot(s, t))
    if name == 'board':
        e = ep.ev(s, 'pin')
        k = ease(prog(e, t, 0.5))
        note = Image.new('RGBA', (420, 390), (0, 0, 0, 0))
        d = ImageDraw.Draw(note)
        d.rectangle([0, 0, 419, 389], fill=(255, 245, 150, 255), outline=(200, 170, 60, 255), width=5)
        d.ellipse([196, 8, 224, 36], fill=(220, 50, 50, 255))
        d.text((210, 90), 'BUG #1', font=S.pix(34), fill=(200, 50, 50, 255), anchor='mm')
        for j, l in enumerate(['Is a computer', 'CLEVER?', 'or just FAST?']):
            d.text((210, 170 + j * 64), l, font=S.kalam(56), fill=(40, 40, 70, 255), anchor='mm')
        x0, y0, x1, y1 = info['page']
        paste_center(img, note.rotate(-4, expand=True, resample=Image.BICUBIC), (x0 + x1) / 2, (y0 + y1) / 2 - (1 - k) * 80,
                     alpha=k)
    elif name == 'scan':
        rect = info['screen']
        mode, p = 'tower', 1.0
        cw = ep.ev(s, 'cw')
        if cw and t >= cw['t0']:
            mode, p = 'me', prog(cw, t, (cw['t1'] - cw['t0']) * 0.7)
        sc = ep.ev(s, 'scan')
        if t >= sc['t0']:
            mode, p = 'glow', min(1.0, 0.4 + 0.6 * prog(sc, t))
        if mode == 'me':
            screen_draw(img, rect, t, 'tower', 1.0)
            d = ImageDraw.Draw(img)
            x0, y0, x1, y1 = rect
            full = 'build tower and me'
            n = len('build tower') + int((len(full) - len('build tower')) * p)
            d.rectangle([x0, y0, x1, y0 + 46], fill=(20, 30, 60, 255))
            d.text((x0 + 14, y0 + 24), '> ' + full[:n] + ('_' if (t * 3) % 1 < 0.5 else ''), font=S.pix(13),
                   fill=(160, 255, 170, 255), anchor='lm')
        else:
            screen_draw(img, rect, t, mode, p)
    else:
        back_props(ep, s, t, img, None, info)
    # scanner lamp
    if name in ('scan', 'pull'):
        sc = ep.ev(s, 'scan')
        if name == 'pull' or (sc and t >= sc['t0']):
            x0, y0, x1, y1 = R.SCANNER
            ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(ov).rectangle([x0 - 10, y0 - 20, x1 + 10, y0 + 30], fill=(140, 255, 160, 200))
            img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(14)))
    order = sorted(s['cast'], key=lambda w_: s['cast'][w_][1])
    for who in order:
        draw_real_actor(ep, s, img, who, t, ev)
    if name == 'scan':
        sc = ep.ev(s, 'scan')
        if sc['t0'] <= t < sc['t1'] + 0.4:
            R.scan_light(img, prog(sc, t))
    if name == 'shop' and s['i'] == 0:
        ty = ep.ev(s, 'typing')
        if ty and ty['t0'] <= t < ty['t1'] and int(t * 10) % 2:
            x0, y0, x1, y1 = (320, 1172, 600, 1216)
            ImageDraw.Draw(img).rectangle([x0 + 60, y0 - 6, x0 + 180, y0 + 10], fill=(255, 255, 255, 120))
    if name == 'shop2':
        for lid, kind, (cx, cy) in [('c12', 'phone', (790, 760)), ('c13', 'billing', (290, 760)), ('c14', 'tv', (540, 700))]:
            e = ep.ev(s, lid)
            if e and e['t0'] <= t < ep.ev(s, 'k14')['t1']:
                pop_in(img, icon(kind, 170), cx, cy, t, e['t0'])
        e = ep.ev(s, 'p6')
        if e and e['t0'] <= t < e['t1'] + 0.6:
            for i, kind in enumerate(['washer', 'traffic', 'microwave']):
                pop_in(img, icon(kind, 150), 280 + i * 260, 720, t, e['t0'] + (e['t1'] - e['t0']) * (0.25 + i * 0.22))
        cw = ep.ev(s, 'catwalk')
        if cw and cw['t0'] <= t < ep.ev(s, 'm17')['t1']:
            p = min(1.0, prog(cw, t))
            cx = 980 - 560 * p
            sp, (ax, ay) = R.A.draw_char('billo_walk', 'c', 0, 0, 1.0, True)
            img.alpha_composite(sp, (int(cx - ax), int(1160 - ay - abs(math.sin(t * 9)) * 6)))
    if name == 'try':
        k15 = ep.ev(s, 'k15')
        n = int(min(10, max(0, (t - k15['t0'] - 2) * 0.9)))
        for i in range(n):
            sp = v.block_sprite(['red', 'blue', 'yellow', 'teal', 'orange'][i % 5], 48, 13, 24)
            img.alpha_composite(sp, (int(560 - 24), int(1600 - 48 * (i + 1))))
        c16 = ep.ev(s, 'c16')
        if c16 and t >= c16['t0'] - 0.3:
            cx, cy = 840, 1230
            ImageDraw.Draw(img).ellipse([cx, cy, cx + 60, cy + 60], fill=(120, 50, 25, 255), outline=(80, 30, 10, 255), width=4)
            ImageDraw.Draw(img).ellipse([cx + 14, cy + 10, cx + 30, cy + 24], fill=(230, 160, 120, 255))
    if name == 'pull':
        img = pull_frame(ep, s, t, img, None, info)
    return camera(img, s['cam'], prog_shot(s, t))


def scene(ep, s, t, text):
    if s['set'] in REAL:
        return real_scene(ep, s, t, text)
    name = s['set']
    if name == 'intro':
        return intro_frame(t - s['t0'], text)
    if name == 'title':
        return title_frame(ep, s, t, text)
    info = S.build({'pull': 'shop', 'shop2': 'shop', 'try': 'shop', 'board': 'shop'}.get(name, name)
                   if name not in ('walk',) else 'walk')
    g = info['grid']
    img = info['bg'].copy()
    ev = ep.event_at(s, t)
    if name == 'words':
        words_frame(ep, s, t, text, img)
        for who in s['cast']:
            draw_actor(ep, s, img, who, t, ev)
        return img
    back_props(ep, s, t, img, g, info)
    for pn, pb in info.get('props', {}).items():
        rec('prop', pn, pb)
    order = sorted(s['cast'], key=lambda w_: -s['cast'][w_][1])
    for who in order:
        draw_actor(ep, s, img, who, t, ev)
    front_props(ep, s, t, img, g, info)
    if name == 'pull':
        img = pull_frame(ep, s, t, img, g, info)
    img = camera(img, s['cam'], prog_shot(s, t))
    if ep.hook is not None and hasattr(ep.hook, 'overlay'):
        img = ep.hook.overlay(ep, s, t, img, text)
    if name == 'end':
        end_overlay(ep, s, t, text, img)
    return img


def caption(ep, s, t, img):
    if s['set'] in ('intro', 'title', 'words'):
        return
    ev = None
    for e in s['events']:
        if e['kind'] == 'say' and e['t0'] <= t < e['t1'] + GAP * 0.8:
            ev = e
    if ev is None:
        return
    if s['set'] == 'end' and ep.ev(s, 'end') and t >= ep.ev(s, 'end')['t0']:
        return
    slot = s['slot'] or (R.info('board' if s['set'] == 'board' else 'room')['slot'] if s['set'] in REAL
                         else S.build(s['set'])['slot'])
    y0, y1 = SLOTS[slot]
    im = caption_img(ev['text'], ev['who'], caption_page(ev, t))
    a = min(1.0, (t - ev['t0']) / 0.12)
    paste_center(img, im, (TX0 + TX1) / 2, (y0 + y1) / 2, alpha=a)


def frame(ep, f):
    """Returns (with captions, clean) RGB images for frame f, with a short cross-fade at cuts."""
    t = f / FPS
    s = ep.shot_at(t)
    base = scene(ep, s, t, True)
    clean = scene(ep, s, t, False) if s['set'] in ('intro', 'title', 'words', 'end') else base.copy()
    # fade in from the previous shot's last frame over 6 frames (not into or out of the intro)
    if s['i'] > 0 and t - s['t0'] < 6 / FPS and s['set'] != 'intro' and ep.shots[s['i'] - 1]['set'] not in ('intro', 'pull'):
        prev = ep.shots[s['i'] - 1]
        a = (t - s['t0']) / (6 / FPS)
        tp = prev['t1'] - 1e-3
        pb = scene(ep, prev, tp, True)
        base = Image.blend(pb, base, a)
        clean = Image.blend(scene(ep, prev, tp, False) if prev['set'] in ('intro', 'title', 'words', 'end') else pb, clean, a)
    text = base.copy()
    caption(ep, s, t, text)
    return text.convert('RGB'), clean.convert('RGB')


# ---------------------------------------------------------------- sound
def tone(freq, dur, kind='square', vol=0.3, sweep=None):
    n = int(dur * SR)
    tt = np.arange(n) / SR
    f = freq if sweep is None else np.linspace(freq, sweep, n)
    ph = np.cumsum(2 * np.pi * f / SR) if sweep is not None else 2 * np.pi * freq * tt
    w_ = np.sign(np.sin(ph)) * 0.6 if kind == 'square' else (2 / np.pi * np.arcsin(np.sin(ph)) if kind == 'tri' else np.sin(ph))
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
    if name == 'place':
        return np.concatenate([tone(220, 0.05, 'square', 0.12), noise(0.06, 0.15, lp=1500)])
    if name == 'keys':
        out = np.zeros(int(1.4 * SR), np.float32)
        rng = np.random.default_rng(3)
        for k in range(16):
            p = int(rng.uniform(0, 1.3) * SR)
            c = noise(0.03, 0.5, lp=3000, seed=k)
            out[p:p + len(c)] += c[:len(out) - p]
        return out
    if name == 'thunk':
        return tone(110, 0.18, 'sine', 0.5, sweep=60)
    if name == 'ding':
        return np.concatenate([tone(1047, 0.09, 'tri', 0.2), tone(1568, 0.35, 'tri', 0.2)])
    if name == 'pop':
        return tone(400, 0.09, 'sine', 0.3, sweep=900)
    if name == 'whoosh':
        return noise(0.6, 0.2, lp=1200, seed=5)
    if name == 'crumble':
        out = np.zeros(int(2.2 * SR), np.float32)
        rng = np.random.default_rng(11)
        for k in range(40):
            p = int(rng.uniform(0, 2.0) * SR)
            c = np.concatenate([tone(rng.uniform(90, 260), 0.05, 'square', 0.08), noise(0.05, 0.12, lp=900, seed=k)])
            out[p:p + len(c)] += c[:len(out) - p]
        return out
    if name == 'land':
        return np.concatenate([tone(160, 0.08, 'sine', 0.4, sweep=70), noise(0.08, 0.1, lp=600)])
    if name == 'whirr':
        return tone(300, 0.9, 'square', 0.06, sweep=900)
    if name == 'meow':
        n = int(0.7 * SR); tt = np.arange(n) / SR
        f0 = 520 + 300 * np.sin(np.pi * np.clip(tt / 0.7, 0, 1)) - 120 * tt
        ph = np.cumsum(2 * np.pi * f0 / SR)
        w_ = sum(np.sin(ph * h) / h ** 0.8 for h in range(1, 8))
        envl = np.sin(np.pi * np.clip(tt / 0.7, 0, 1)) ** 0.7
        return (w_ * envl * 0.12).astype(np.float32)
    if name == 'glitch':
        x = noise(0.5, 0.25, seed=9)
        return (np.round(x * 6) / 6 * 0.6).astype(np.float32)
    if name == 'sparkle':
        return np.concatenate([tone(f, 0.07, 'tri', 0.1) for f in (1319, 1568, 2093, 2637)])
    if name == 'coin':
        return np.concatenate([tone(988, 0.07, vol=0.16), tone(1319, 0.22, vol=0.16)])
    raise KeyError(name)


def cue_events(ep):
    """(time, sound) list for the episode."""
    if ep.hook is not None:
        return ep.hook.cue_events(ep)
    out = []
    for s in ep.shots:
        ev = {e.get('lid') or e.get('name'): e for e in s['events']}
        n = s['set']
        if n == 'shop' and 'build' in ev:
            for i in range(9):
                out.append((ev['build']['t0'] + i * 0.25, 'place'))
            out.append((ev['typing']['t0'], 'keys'))
            out.append((ev['typing']['t1'] + 0.2, 'glitch'))
        if 'pin' in ev:
            out.append((ev['pin']['t0'] + 0.4, 'thunk'))
        if 'peek' in ev:
            out.append((ev['peek']['t0'] + 0.3, 'pop'))
        if 'm4' in ev:
            out.append((ev['m4']['t1'] - 0.2, 'sparkle'))
        if n == 'scan':
            out.append((ev['cw']['t1'] - 0.3, 'keys'))
            out.append((ev['scan']['t0'], 'sparkle'))
            out.append((ev['scan']['t0'] + 0.1, 'whoosh'))
            out.append((ev['scan']['t0'] + 0.9, 'glitch'))
        if n == 'pull':
            n2 = ev['n2']
            out.append((n2['t0'] + (n2['t1'] - n2['t0']) * 0.35, 'crumble'))
            out.append((ev['fall']['t0'], 'whoosh'))
        if n == 'field':
            for i in range(3):
                out.append((s['t0'] + 0.2 + 0.25 * i + 0.55, 'land'))
            out.append((ev['p1']['t0'], 'pop'))
            out.append((ev['whirr']['t0'], 'whirr'))
        if n == 'gate':
            m6 = ev['m6']
            t0 = m6['t0'] + (m6['t1'] - m6['t0']) * 0.55
            for i in range(5):
                out.append((t0 + i * 0.45 + 0.6, 'blip'))
        if n == 'forge':
            j4 = ev['j4']
            for i in range(13):
                out.append((j4['t0'] + 1.0 + i / 3.2, 'place'))
        if n == 'game':
            c10 = ev['c10']
            out += [(c10['t0'] + (c10['t1'] - c10['t0']) * 0.15 + 0.5, 'land'), (c10['t0'] + (c10['t1'] - c10['t0']) * 0.6 + 0.5, 'land')]
            for i in range(15):
                out.append((ev['k10']['t0'] + 1.4 + i / 6, 'place'))
            out.append((ev['p4']['t0'], 'ding'))
            out.append((ev['m10']['t0'] + 0.3, 'coin'))
            out.append((ev['m12']['t0'] + 0.2, 'pop'))
        if n == 'road':
            out.append((ev['g1']['t0'], 'glitch'))
            for i in range(15):
                out.append((ev['road']['t0'] + i / 9, 'place'))
            out.append((ev['p5']['t0'], 'glitch'))
            out.append((ev['logout']['t0'], 'whoosh'))
        if n == 'shop2':
            for lid in ('c12', 'c13', 'c14'):
                out.append((ev[lid]['t0'], 'pop'))
            out.append((ev['catwalk']['t0'] + 0.8, 'keys'))
            out.append((ev['catwalk']['t0'] + 1.4, 'meow'))
            out.append((ev['catwalk']['t0'] + 1.0, 'glitch'))
        if n == 'words':
            for lid in ('p9', 'p10', 'p11', 'p12'):
                out.append((ev[lid]['t0'], 'blip'))
            out.append((ev['source']['t0'] + 0.3, 'thunk'))
        if n == 'title':
            out.append((s['t0'] + 0.3, 'sparkle'))
        if n == 'end':
            out.append((ev['end']['t0'], 'sparkle'))
    return out


@functools.lru_cache(maxsize=None)
def cue_audio(name):
    a = read_audio(os.path.join(ROOT, 'music', f'{name}.mp3'))
    rms = np.sqrt(np.mean(a ** 2)) + 1e-9
    return (a * (0.06 / rms)).astype(np.float32)


def looped(a, n, xf=1.5):
    """Tile a cue to n samples with cross-faded seams."""
    x = int(xf * SR)
    if len(a) <= 2 * x:
        return np.resize(a, n)
    out = np.zeros(n + len(a), np.float32)
    pos = 0
    fade_in = np.linspace(0, 1, x, dtype=np.float32)
    first = True
    while pos < n:
        seg = a.copy()
        if not first:
            seg[:x] *= fade_in
        seg[-x:] *= fade_in[::-1]
        out[pos:pos + len(seg)] += seg
        pos += len(a) - x
        first = False
    return out[:n]


def soundtrack(ep, path):
    n = int(ep.total * SR) + SR
    voice = np.zeros(n, np.float32)
    fx = np.zeros(n, np.float32)
    mus = np.zeros(n, np.float32)
    for e in ep.events:
        if e['kind'] == 'say' and e['lid'] in ep.audio:
            a = ep.audio[e['lid']]
            p = int(e['t0'] * SR)
            voice[p:p + len(a)] += a[:n - p]
    for tm, name in cue_events(ep):
        c = sfx(name)
        p = int(tm * SR)
        if 0 <= p < n:
            fx[p:p + len(c)] += c[:n - p]
    # music (the founder 2026-12-19: too loud, non-stop): a cue plays ONCE when its shot starts, quietly, then
    # fades out; the next cue (or the cue running out) leaves silence. Shots with cue=None add nothing.
    MUS_GAIN, XF = 0.22, 1.5
    trig = [(s['t0'], s['cue']) for s in ep.shots if s['cue']]
    for k, (t0, cue) in enumerate(trig):
        nxt = trig[k + 1][0] if k + 1 < len(trig) else ep.total
        c = cue_audio(cue)
        a0 = int(t0 * SR)
        ln = min(len(c), int((nxt - t0) * SR), n - a0)
        if ln <= 0:
            continue
        seg = c[:ln].copy()
        fi = min(int(0.6 * SR), ln // 2)
        seg[:fi] *= np.linspace(0, 1, fi)
        fo = min(int(XF * 2 * SR), ln // 2)
        seg[-fo:] *= np.linspace(1, 0, fo)
        mus[a0:a0 + ln] += seg * MUS_GAIN
    env = np.convolve(np.abs(voice), np.ones(SR // 10) / (SR // 10), mode='same')
    duck = 1 - 0.75 * np.clip(env / 0.02, 0, 1)
    duck = np.convolve(duck, np.ones(SR // 4) / (SR // 4), mode='same').astype(np.float32)
    mix = voice * 1.0 + fx * 0.6 + mus * duck
    # the intro jingle, full level, not ducked
    for s in ep.shots:
        if s['set'] == 'intro':
            j = intro_music()
            p = int(s['t0'] * SR)
            mix[p:p + len(j)] += j[:n - p]
    fade = int(1.5 * SR)
    mix = mix[:int(ep.total * SR)]
    mix[-fade:] *= np.linspace(1, 0, fade)
    peak = np.abs(mix).max() + 1e-9
    if peak > 0.95:
        mix *= 0.95 / peak
    pcm = (mix * 32767).astype('<i2').tobytes()
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-',
                    '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '48000', '-ac', '2', path], input=pcm, check=True)


def intro_music():
    a = read_audio(os.path.join(ROOT, 'music', 'intro_a.mp3'))
    n = int(INTRO_LEN * SR)
    a = np.pad(a, (0, max(0, n - len(a))))[:n]
    f = int(0.35 * SR)
    a[-f:] *= np.linspace(1, 0, f)
    pk = np.abs(a).max() + 1e-9
    return (a * (0.5 / pk)).astype(np.float32)


# ---------------------------------------------------------------- output
EP = None


def _init(ep_id):
    global EP
    EP = Ep(ep_id)


def _segment(args):
    a, b, out_text, out_clean, br = args
    enc = ['-c:v', 'libx264', '-preset', 'medium', '-b:v', f'{br}k', '-maxrate', f'{int(br * 1.6)}k',
           '-bufsize', f'{br * 3}k', '-x264-params', 'keyint=48:scenecut=0', '-pix_fmt', 'yuv420p']
    procs = [subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                               '-r', str(FPS), '-i', '-', *enc, o], stdin=subprocess.PIPE) for o in (out_text, out_clean)]
    for f in range(a, b):
        tx, cl = frame(EP, f)
        procs[0].stdin.write(tx.tobytes())
        procs[1].stdin.write(cl.tobytes())
    for p in procs:
        p.stdin.close(); p.wait()
    return out_text


def video(ep_id, jobs=4):
    ep = Ep(ep_id)
    out = os.path.join(ROOT, 'out')
    tmp = os.path.join(out, 'tmp')
    os.makedirs(tmp, exist_ok=True)
    br = 2600
    n = ep.nframes
    q = -(-n // (jobs * 3))
    q += (-q) % 48
    parts = [(i, min(n, i + q)) for i in range(0, n, q)]
    args = [(a, b, f'{tmp}/seg{k:02d}.mp4', f'{tmp}/segc{k:02d}.mp4', br) for k, (a, b) in enumerate(parts)]
    print(f'{ep.id}: {ep.total:.1f}s, {n} frames, {len(parts)} pieces, silent={ep.silent}', flush=True)
    with Pool(jobs, initializer=_init, initargs=(ep_id,)) as pool:
        for r in pool.imap_unordered(_segment, args):
            print('piece done', os.path.basename(r), flush=True)
    soundtrack(ep, f'{tmp}/mix.wav')
    for tag, pre, final in (('text', 'seg', f'{out}/{ep.id}.mp4'), ('clean', 'segc', f'{out}/{ep.id}_clean.mp4')):
        with open(f'{tmp}/list_{tag}.txt', 'w') as f:
            f.writelines(f"file '{pre}{k:02d}.mp4'\n" for k in range(len(parts)))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list_{tag}.txt',
                        '-i', f'{tmp}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k',
                        '-movflags', '+faststart', '-shortest', final], check=True)
        print('done', final, os.path.getsize(final), flush=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', f'{out}/{ep.id}.mp4', '-vf', 'scale=540:960', '-c:v', 'libx264',
                    '-preset', 'medium', '-crf', '27', '-c:a', 'aac', '-b:a', '96k', '-movflags', '+faststart',
                    f'{out}/{ep.id}_phone.mp4'], check=True)
    if ep.hook is not None and hasattr(ep.hook, 'poster_t'):
        pt = ep.hook.poster_t(ep)
    else:
        s = next(s for s in ep.shots if s['set'] == 'field')
        pt = ep.ev(s, 'p1')['t0'] + 0.6
    frame(ep, int(pt * FPS))[1].resize((540, 960), Image.LANCZOS).save(f'{out}/{ep.id}_poster.jpg', quality=86)
    sheet(ep_id, ep)
    for f in os.listdir(tmp):
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)


def intro_video():
    out = os.path.join(ROOT, 'out')
    os.makedirs(out, exist_ok=True)
    n = int(INTRO_LEN * FPS)
    wav = os.path.join(out, 'intro.wav')
    pcm = (intro_music() * 32767).astype('<i2').tobytes()
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-', '-ar', '48000', '-ac', '2',
                    wav], input=pcm, check=True)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-i', wav, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{out}/intro.mp4'],
                         stdin=subprocess.PIPE)
    for f in range(n):
        p.stdin.write(intro_frame(f / FPS).convert('RGB').tobytes())
    p.stdin.close(); p.wait()
    os.remove(wav)
    print('done', f'{out}/intro.mp4')


def sheet(ep_id, ep=None):
    ep = ep or Ep(ep_id)
    out = os.path.join(ROOT, 'out')
    os.makedirs(out, exist_ok=True)
    times = [(e['t0'] + e['t1']) / 2 for e in ep.events]
    thumbs = [frame(ep, int(t * FPS))[0].resize((216, 384), Image.LANCZOS) for t in times]
    cols = 10
    rows = -(-len(thumbs) // cols)
    sh = Image.new('RGB', (cols * 216, rows * 384), (0, 0, 0))
    for i, im in enumerate(thumbs):
        sh.paste(im, ((i % cols) * 216, (i // cols) * 384))
    sh.save(f'{out}/{ep.id}_sheet.jpg', quality=80)
    print(f'{ep.total:.1f}s, {len(times)} steps, silent={ep.silent} -> {out}/{ep.id}_sheet.jpg')


def stills(ep_id, ts):
    ep = Ep(ep_id)
    out = os.path.join(ROOT, 'out')
    os.makedirs(out, exist_ok=True)
    for t in ts:
        frame(ep, int(float(t) * FPS))[0].save(f'{out}/{ep.id}_{float(t):06.1f}.png')


# ---------------------------------------------------------------- safe zones and blocking (scene_guard)
GUARD_SKIP_SETS = ('intro', 'title', 'words', 'pull')


def _moving(ep, s, t):
    """Actors that are entering or leaving at time t (their position is mid-animation)."""
    out = set()
    for who, (kind, idx) in s.get('enter', {}).items():
        e = s['events'][idx] if isinstance(idx, int) else ep.ev(s, idx)
        t0 = e['t0'] if e else s['t0']
        if kind == 'drop':
            t0 = s['t0'] + 0.2 + 0.25 * list(s['cast']).index(who)
        if kind == 'exit' and t >= t0:
            out.add(who)
        elif t0 - 0.05 <= t < t0 + 1.6 or (kind in ('peek', 'walkin', 'walkin_r', 'leap') and t < t0):
            out.add(who)
    return out


def _guard_shot(args):
    ep_id, i, step = args
    global LAYOUT
    import scene_guard as G
    ep = _EP.get(ep_id) or Ep(ep_id)
    _EP[ep_id] = ep
    s = ep.shots[i]
    probs = []
    t = s['t0'] + 0.5
    while t < s['t1'] - 0.25:
        LAYOUT = []
        scene(ep, s, t, False)
        for p in G.check(LAYOUT, W, H, skip=_moving(ep, s, t)):
            probs.append((round(t, 1),) + p)
        LAYOUT = None
        t += step
    return i, probs


_EP = {}


def safecheck(ep_id, step=0.75, jobs=4):
    """Fails (exit 1) if a character or key prop leaves the safe area or is hidden. Prints one line per problem run."""
    sys.path.insert(0, os.path.join(ROOT, '..', '..', 'tools'))
    from multiprocessing import Pool
    ep = Ep(ep_id)
    idx = [i for i, s in enumerate(ep.shots) if s['set'] not in GUARD_SKIP_SETS]
    with Pool(jobs) as pool:
        res = dict(pool.map(_guard_shot, [(ep_id, i, step) for i in idx]))
    bad = 0
    for i in idx:
        runs = {}
        for t, rule, name, detail in res[i]:
            runs.setdefault((rule, name), []).append((t, detail))
        for (rule, name), v in runs.items():
            bad += 1
            print(f"shot {i} {ep.shots[i]['set']:6s} {v[0][0]:6.1f}-{v[-1][0]:6.1f}s  {rule:14s} {name:7s} {v[0][1]}")
    print(f'{bad} problem(s) in {len(idx)} shots')
    return bad


if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'sheet':
        sheet(sys.argv[2])
    elif cmd == 'stills':
        stills(sys.argv[2], sys.argv[3:])
    elif cmd == 'video':
        video(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 4)
    elif cmd == 'safecheck':
        sys.exit(1 if safecheck(sys.argv[2], jobs=int(sys.argv[3]) if len(sys.argv) > 3 else 4) else 0)
    elif cmd == 'intro':
        intro_video()
