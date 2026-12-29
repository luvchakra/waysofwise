"""Story engine: an Episode holds lines and shots; shots hold a set, a camera and actors.

Any actor/set value can be animated:
  ease(a, b)          -> eased from a to b over the whole shot
  ease(a, b, t0, t1)  -> eased from a to b between local seconds t0..t1
  lambda tl, d: ...   -> anything (tl = seconds into the shot, d = shot length)
Plain numbers and tuples (like look=(0.6, 0.7)) are fixed values.
"""
import math, os, sys, json, inspect
import numpy as np
import cairo
from PIL import Image, ImageFilter
from .art import *
from .sets import *
from . import hindub, voices

FPS = 24
# Pacing defaults (the founder: more pauses). Every shot gets these on top of its own pre/gap/post.
EXTRA_PRE, EXTRA_GAP, EXTRA_POST = 0.3, 0.45, 0.5
END_HOLD = 13.0   # minimum length of the final lesson card, so it can be read fully
TITLE_HOLD = 4.5  # seconds the opening title (and subtitle) stay fully visible; set Episode(title_hold=...) to override
STORY_HOLD = 3.5   # seconds of music, no speech, after the last story shot (the story-only ending)
MAX_TOTAL = 178.5   # Instagram reels must stay under 3:00; build() tightens pauses until the reel fits
SEASON_LEN = 12     # episodes per season (the founder, 2026-12-11); the last episode of a season gets a closing card
SEASON_HOLD = 7.0
SOURCE_HOLD = 7.0      # closing source card (Tao Te Ching / Zen quote + reference), auto-added after 'end' when Episode(quotes=...) is set
END_HOLD_SRC = 10.0    # lesson card minimum when a source card follows (the source moves to its own card)
TITLE_IN, TITLE_OUT = 1.2, 0.7   # title fades in over the first 1.2 s (subtitle included) and out over the last 0.7 s
CAST = {
    # key: palette, voice, size multiplier, display colour for subtitles
    'whisker': dict(pal=WHISKER, voice='whisker', size=1.0, sub='#e4ecff'),
    'tiger': dict(pal=TIGER, voice='tiger', size=0.68, sub='#ffd9a8'),
    'bruno': dict(pal=BRUNO, voice='bruno', size=1.05, sub='#d9c7b0'),
    'mithu': dict(pal=MITHU, voice='kitten', size=0.7, sub='#ffe1ec'),
    'kaalu': dict(pal=KAALU, voice='bruno', size=0.95, sub='#d8d4f0'),
    'megh': dict(pal=MEGH, voice='megh', size=0.74, sub='#d6f0c0'),
    'sultan': dict(pal=SULTAN, voice='sultan', size=0.95, sub='#cfe4ff'),
    'narrator': dict(pal=None, voice='narrator', size=1, sub='#fff3dc'),
}

# Instagram Reels safe zone (1080x1920): keep text clear of top bar, right-hand buttons
# and the bottom caption/username area. The margins are shared by every series in production/safe-zones.json
# (see production/CAPTIONS.md and production/whisker/SAFE-ZONES.md); the numbers here are never looser than it.
SAFE = dict(top=270, bottom=1248, left=160, right=920)
CAP_TOP_Y = 330          # baseline of the first caption line in 'top' mode: cap height starts ~15%, as in all 48 episodes
CAP_MAX_LINES = 4        # Whisker exception (shared rule is 2); longer lines shrink the font instead of growing down
CAP_MIN_SIZE = 40
TALL_PHONE = {'x0': 0.148, 'x1': 0.852}   # 20:9 phones filling the screen crop ~15% per side: words stay in x 160-920


def _load_safe():
    import json
    here = os.path.dirname(os.path.abspath(__file__))
    for up in range(2, 6):   # framework/whisker -> production/
        f = os.path.join(here, *(['..'] * up), 'safe-zones.json')
        if os.path.exists(f):
            z = json.load(open(f))['instagram_reels']; W, H = 1080, 1920
            SAFE['top'] = max(SAFE['top'], round(z['top'] * H))
            SAFE['left'] = max(SAFE['left'], round(z['left'] * W))
            SAFE['right'] = min(SAFE['right'], round((1 - z['right']) * W))
            SAFE['bottom'] = min(SAFE['bottom'], round((1 - z.get('bottom_soft', z['bottom'])) * H))
            tp = json.load(open(f)).get('tall_phone', TALL_PHONE)
            SAFE['left'] = max(SAFE['left'], round(tp['x0'] * W))
            SAFE['right'] = min(SAFE['right'], round(tp['x1'] * W))
            return f


_load_safe()


def ease(a, b, t0=None, t1=None):
    def f(tl, d):
        s0 = 0 if t0 is None else t0
        s1 = d if t1 is None else t1
        return lerp(a, b, smooth((tl - s0) / max(s1 - s0, 1e-6)))
    return f


def V(p, tl, d):
    return p(tl, d) if callable(p) else p


def depth_scale(y):
    return 0.35 + 0.5 * min(max((y - 1000) / 800, 0), 1)


# ---------------------------------------------------------------- cameras
class Cam:
    def __init__(self, a, b=None, t0=None, t1=None, shake=0.0):
        self.a, self.b, self.t0, self.t1, self.shake = a, b or a, t0, t1, shake

    def at(self, tl, d):
        t0 = 0 if self.t0 is None else self.t0
        t1 = d if self.t1 is None else self.t1
        k = smooth((tl - t0) / max(t1 - t0, 1e-6))
        return tuple(lerp(self.a[i], self.b[i], k) for i in range(3))


class FnCam(Cam):
    """Custom camera: fn(tl, d) -> (x, y, zoom)."""
    def __init__(self, fn, shake=0.0):
        super().__init__((0, 0, 1), shake=shake)
        self.fn = fn

    def at(self, tl, d):
        return self.fn(tl, d)


def fixed(x, y, z=1.0, shake=0.0):
    return Cam((x, y, z), shake=shake)


def move(a, b, t0=None, t1=None, shake=0.0):
    """a, b = (x, y, zoom)."""
    return Cam(a, b, t0, t1, shake)


def frame_on(spot, char='whisker', pose='sit', zoom=2.4):
    """Camera (x, y, z) centred on a character's upper body at a spot."""
    x, y = spot
    s = depth_scale(y) * CAST[char]['size']
    if pose == 'curl':
        return (x - 60 * s, y - 80 * s, zoom)
    return (x, y - 140 * s, zoom)


def two_shot(spot_a, spot_b, zoom=1.6, lift=150):
    return ((spot_a[0] + spot_b[0]) / 2, (spot_a[1] + spot_b[1]) / 2 - lift, zoom)


WIDE = (540, 960, 1.0)


# ---------------------------------------------------------------- actors
class Actor:
    """pose: sit | curl | walk | run | eat | lick.  at/to: spots; move=(t0, t1) seconds for walking.
    then: pose after arriving (default 'sit').
    wait='sit': the pose until the walk starts (move's t0).
    rise=(t0, t1) with pose 'curl': the lying cat gets up into 'sit' (and glides to `to`, if given), so that a lying shot
    never jumps to a sitting one (tools/jump_check.py)."""

    def __init__(self, char, pose='sit', at=(540, 1700), to=None, move=None, then='sit', scale=None, **kw):
        self.char, self.pose, self.at, self.to, self.move, self.then, self.scale, self.kw = char, pose, at, to, move, then, scale, kw

    def draw(self, ctx, tl, tg, d, ep):
        P = CAST[self.char]['pal']
        kw = {k: V(v, tl, d) for k, v in self.kw.items()}
        x, y = self.at
        pose = self.pose
        face = kw.pop('face', None)
        rise, up = kw.pop('rise', None), None
        wait = kw.pop('wait', None)
        if rise:
            up = (tl - rise[0]) / max(rise[1] - rise[0], 1e-6)
        if self.to:
            t0, t1 = self.move or rise or (0, d)
            k = min(max((tl - t0) / max(t1 - t0, 1e-6), 0), 1)
            if pose in ('walk', 'run'):
                pass
            else:
                k = smooth(k)
            x, y = lerp(self.at[0], self.to[0], k), lerp(self.at[1], self.to[1], k)
            if face is None:
                face = 1 if self.to[0] >= self.at[0] else -1
            if k >= 1 and self.then and not rise:
                pose = self.then
            elif wait and tl < t0:
                pose = wait
        face = face or 1
        if up is not None:
            ctx.save()
            ctx.translate(x, y)
            if up <= 0:       # still lying; a small squash just before getting up
                a = smooth(1 + up * 3) if up > -1 / 3 else 0
                ctx.scale(1 + 0.04 * a, 1 - 0.09 * a)
            else:             # stretches up from lying height, a touch over, and settles
                pose = 'sit'
                u = min(up, 1.0)
                h = 1 - 0.42 * (1 - u) ** 3 + 0.07 * math.sin(math.pi * u) * u
                ctx.scale(1 + 0.75 * (1 - h), h)
            ctx.translate(-x, -y)
        try:
            self._draw_pose(ctx, P, kw, x, y, pose, face, tl, tg, d, ep)
        finally:
            if up is not None:
                ctx.restore()

    def _draw_pose(self, ctx, P, kw, x, y, pose, face, tl, tg, d, ep):
        s = (V(self.scale, tl, d) if self.scale is not None else depth_scale(y)) * CAST[self.char]['size']
        mouth = ep.mouth(self.char, tg) if kw.pop('talk', True) else 0.0
        mouth = max(mouth, kw.pop('mouth', 0.0))
        eye = kw.pop('eye', 1.0)
        if kw.pop('blink', True):
            eye *= blink(tg, sum(map(ord, self.char)) % 7 * 0.37)
        seed = (sum(map(ord, self.char)) % 10) * 0.7
        if pose == 'sit':
            cat_sit(ctx, P, x, y, s, tg + seed, eye_open=eye, mouth=mouth, **_only(cat_sit, kw))
        elif pose == 'lick':
            cat_sit(ctx, P, x, y, s, tg + seed, eye_open=eye * 0.4, mouth=max(mouth, abs(math.sin(tg * 5)) * 0.7),
                    paw_raise=0.9, **_only(cat_sit, {k: v for k, v in kw.items() if k != 'paw_raise'}))
        elif pose == 'curl':
            cat_curl(ctx, P, x, y, s, tg + seed, eye_open=eye if 'eye' in self.kw else 0.0, mouth=mouth, **_only(cat_curl, kw))
        elif pose in ('walk', 'run'):
            run = 1 if pose == 'run' else 0
            moving = self.to is not None
            ph = tg * (16 if run else 7) if moving else 0
            cat_walk(ctx, P, x, y, s, tg, phase=ph, run=run, face=face, mouth=mouth, eye_open=eye, **_only(cat_walk, kw))
        elif pose == 'eat':
            chew = abs(math.sin(tg * 7))
            cat_walk(ctx, P, x, y, s, tg, phase=0, face=face, head_down=0.85 + chew * 0.15, mouth=chew,
                     tail_up=0.6, **_only(cat_walk, {k: v for k, v in kw.items() if k not in ('head_down', 'tail_up')}))


def _only(fn, kw):
    """Drop options a pose doesn't use (e.g. look= while running) instead of crashing."""
    ok = inspect.signature(fn).parameters
    return {k: v for k, v in kw.items() if k in ok}


def blink(t, seed=0.0, rate=3.7):
    f = (t + seed) % rate
    return 0.1 if f < 0.12 else 1.0


# ---------------------------------------------------------------- episode
class Shot:
    def __init__(self, ep, name, lines=(), pre=0.4, gap=0.5, post=0.6, dur=None, set='alley', cam=None, actors=(),
                 music=None, sfx=(), card=None, fade=False, sub=None, tint=None, **setkw):
        self.ep, self.name, self.line_ids, self.pre, self.gap, self.post = ep, name, list(lines), pre, gap, post
        self.fixed_dur = dur
        self.set, self.cam, self.actors, self.music, self.sfx, self.card = set, cam or fixed(*WIDE), list(actors), music, list(sfx), card
        self.fade, self.setkw, self.sub, self.tint = fade, setkw, sub, tint


class Episode:
    def __init__(self, id, title, subtitle='a Whisker & Tiger story', nugget='', nugget_sub='', source='',
                 tod='dusk', rain=True, seed=1, sub='top', title_hold=None, quotes=(), rules=False,
                 story_hold=STORY_HOLD, clean=True, tts=None):
        self.id, self.title, self.subtitle, self.nugget, self.nugget_sub, self.source = id, title, subtitle, nugget, nugget_sub, source
        self.tod, self.rain, self.seed, self.sub = tod, rain, seed, sub   # sub: 'top' or 'bottom' captions
        self.title_hold = TITLE_HOLD if title_hold is None else title_hold
        # quotes: [(text, reference), ...] e.g. [('Who can wait quietly while the mud settles?', 'Tao Te Ching, chapter 15')]
        if not quotes:
            from .quotes import QUOTES
            quotes = QUOTES.get(id, ())
        self.quotes = [tuple(q) for q in quotes]
        # Story end (the founder 2026-12-19): the story ends where the closing message ('end' shot: moral card + wise line)
        # begins. The shot before it holds story_hold seconds longer with no speech, so the music carries a smooth
        # ending; the player's Message toggle (off by default) stops there. ep37-style stories set story_end_after.
        self.story_hold = story_hold
        # clean: the clean voice + mix chain (voices.CLEAR, score master_clean) for every re-render; the founder 2026-12-19
        # "clean up the sound properly", "the voice is not clear". clean=False keeps the old chain.
        self.clean = clean
        if clean:
            voices.CLEAR = True
        self.season_end = None   # set automatically for the last episode of a season (see build)
        self.pad = 1.0           # pause scale; build() lowers it if the reel would run past MAX_TOTAL
        self.L = {}
        self.order = []
        self.shots = []
        self.rules = rules       # series rules copied from The Ways of Science (whisker/rules.py, SERIES-RULES.md)
        if rules:
            voices.CLEAR = True  # clear Kokoro voices at their natural speed (whisker/voices.py CLEAR)
        self.boards = []
        self.tts = tts           # 'eleven': ElevenLabs voices (whisker/eleven.py) and the louder, closer mix
        voices.eleven.ON = tts == 'eleven'

    def board(self, shots, title, items):
        """Series rules: a big on-screen list. shots: the shot names it stays up for. items: (line_id, keyword, text):
        each row pops in when its keyword is said and stays until the board's last shot ends."""
        self.boards.append(dict(shots=list(shots), title=title, items=list(items)))

    def lines(self, items):
        """items: (id, speaker, text). Speaker is a CAST key."""
        for i, spk, txt in items:
            # txt may carry [mood] tags for the voice (see voices.MOODS); captions get the clean text
            self.L[i] = dict(spk=spk, text=voices.strip_moods(txt), say=txt)
            self.order.append(i)

    def shot(self, name, **kw):
        s = Shot(self, name, **kw)
        self.shots.append(s)
        return s

    # -- build timing from voice durations
    def build(self):
        reel = self.rules and os.environ.get('WHISKER_REEL') == '1'   # admin-download Reel copy: 2:59 at most
        if self.quotes and not reel and not any(s.name == 'source' for s in self.shots):
            import copy
            end = next((s for s in self.shots if s.name == 'end'), None)
            if end is not None:
                src = copy.copy(end)
                src.name, src.line_ids, src.sfx, src.fixed_dur, src.fade, src.music = 'source', [], [], SOURCE_HOLD, False, None
                src.end_cam = end.cam
                self.shots.insert(self.shots.index(end) + 1, src)
        try:
            num = int(''.join(ch for ch in self.id if ch.isdigit()))
        except ValueError:
            num = 0
        if num and num % SEASON_LEN == 0 and not any(s.name == 'season' for s in self.shots):
            import copy
            src = next((s for s in self.shots if s.name == 'source'), None)
            if src is not None:
                sea = copy.copy(src)
                sea.name, sea.fixed_dur, sea.line_ids, sea.sfx, sea.music = 'season', SEASON_HOLD, [], [], None
                self.shots.insert(self.shots.index(src) + 1, sea)
                self.season_end = num // SEASON_LEN
        if hindub.on():   # same pictures and English captions, Hindi voices
            hindub.apply(self)
        for i, l in self.L.items():
            path, dur = voices.synth(l.get('say', l['text']), CAST[l['spk']]['voice'])
            l['path'], l['dur'] = path, dur
            l['env'] = voices.envelope(path, FPS)
        limit = MAX_TOTAL
        if self.rules:
            from . import rules
            rules.check(self)
            limit = rules.REEL_MAX if reel else rules.MAX_TOTAL
        for self.pad in (1.0, 0.85, 0.7, 0.55, 0.4, 0.3) + ((0.2, 0.1) if reel else ()):
            self._timing()
            if self.total <= limit:
                break
        if self.total > limit:
            print(f'WARNING {self.id}: {self.total:.1f}s is over {limit}s even with tight pauses')
        if self.rules:   # characters inside the safe zones (safe-zones.json key_content), below any big list
            from . import autoframe
            autoframe.autoframe(self)
        return self._done()

    def _timing(self):
        k = self.pad
        T = 0.0
        for s in self.shots:
            gap = (s.gap + EXTRA_GAP) * k
            t = (s.pre + (EXTRA_PRE if s.line_ids else 0)) * (k if s.name not in ('title', 'end') else 1)
            s.line_at = []
            for i in s.line_ids:
                s.line_at.append((i, t))
                self.L[i]['at'] = T + t
                t += self.L[i]['dur'] + gap
            if s.line_ids:
                t -= gap
            s.dur = s.fixed_dur if s.fixed_dur else t + (s.post + (EXTRA_POST if s.line_ids else 0)) * (k if s.name != 'end' else 1)
            if s.name == 'end':
                s.dur = max(s.dur, (END_HOLD_SRC if self.quotes else END_HOLD) * (1 if k >= 0.55 else 0.85))
            i = self.shots.index(s)
            if (self.story_hold and not getattr(self, 'story_end_after', None) and i + 1 < len(self.shots)
                    and self.shots[i + 1].name == 'end' and not s.fixed_dur):
                s.dur += self.story_hold   # the musical hold that closes the story
            if s.name in ('source', 'season') and hasattr(s, 'end_cam'):
                prev = self.shots[self.shots.index(s) - 1]
                s.cam = fixed(*prev.cam.at(prev.dur, prev.dur))
            if s.name == 'title':
                s.dur = max(s.dur, TITLE_IN + self.title_hold + TITLE_OUT)
            s.start = T
            T += s.dur
        self.total = T

    def _done(self):
        return self

    def mouth(self, char, tg):
        m = 0.0
        for i, l in self.L.items():
            if l['spk'] != char or 'at' not in l:
                continue
            k = int((tg - l['at']) * FPS)
            if 0 <= k < len(l['env']):
                m = max(m, l['env'][k])
        return m

    def shot_at(self, tg):
        for s in self.shots:
            if s.start <= tg < s.start + s.dur:
                return s
        return self.shots[-1]


# ---------------------------------------------------------------- drawing a frame
def draw_props(ctx, items, tl, tg, d):
    """items: (name, x, y, scale[, {extra}]); x/y/scale may be ease(...) or lambdas."""
    for it in items:
        name, x, y, sc = it[:4]
        extra = it[4] if len(it) > 4 else {}
        if V(extra.get('show', 1), tl, d) < 0.5:
            continue
        PROPS[name](ctx, V(x, tl, d), V(y, tl, d), V(sc, tl, d), t=tg,
                    **{k: V(v, tl, d) for k, v in extra.items() if k != 'show'})
def draw_set(ctx, ep, s, tl, tg):
    kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
    tod = kw.pop('tod', ep.tod)
    if s.set == 'alley':
        crow_spec = kw.pop('crow', None)   # ('land', t0) or ('perch',)
        crow_state = None
        if crow_spec:
            if crow_spec[0] == 'perch':
                crow_state = (*SPOTS['CROW_PERCH'], 1.0)
            else:
                t0 = crow_spec[1]
                land = smooth((tl - t0) / 1.2)
                cx = lerp(-80, SPOTS['CROW_PERCH'][0], land)
                cy = lerp(1000, SPOTS['CROW_PERCH'][1], land) - math.sin(land * math.pi) * 60
                crow_state = (cx, cy, 1.0 if land >= 1 else 0.0)
        rays = kw.pop('rays', 0.2)
        back, front = kw.pop('props_back', ()), kw.pop('props_front', ())
        alley(ctx, tg, tod=tod, rain=kw.pop('rain', ep.rain), crow_state=crow_state, **kw)
        draw_props(ctx, back, tl, tg, s.dur)
        for a in s.actors:
            a.draw(ctx, tl, tg, s.dur, ep)
        draw_props(ctx, front, tl, tg, s.dur)
        foreground(ctx, tg)
        if rays and TOD[tod]['rays']:
            light_rays(ctx, tg, rays * TOD[tod]['rays'])
    elif s.set == 'puddle_top':
        faces = kw.pop('faces', ('tiger',))
        paw_hits = kw.pop('paw_hits', ())
        paw, splash, at = None, 0.0, (560, 930)
        for n, h in enumerate(paw_hits):      # left, right, left: each splash starts under the paw
            hx = 560 + (-95 if n % 2 == 0 else 95)
            dt = tl - h
            if -0.3 < dt < 0.5:
                y = 930 - max(0, -dt) / 0.3 * 900 if dt < 0 else 930 - smooth((dt - 0.12) / 0.36) * 1000
                paw = (hx, y, None, 0.10 if n % 2 == 0 else -0.10)
            if 0 <= dt < 0.8:
                splash, at = dt / 0.8, (hx, 940)
        warm = {'dusk': 0.0, 'sunset': 0.7}.get(tod, 0.0)
        topdown(ctx, tg, faces=faces, tiger_mouth=ep.mouth('tiger', tg), whisker_mouth=ep.mouth('whisker', tg),
                splash=splash, splash_at=at, warm=kw.pop('warm', warm), **kw)
        if paw:
            paw_from_top(ctx, *paw)
    elif s.set == 'sky':
        ctx.save()
        ctx.identity_matrix()
        sky(ctx, tg, tod)
        ctx.restore()


def _wrap(ctx, text, maxw):
    words, lines, cur = text.split(), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if ctx.text_extents(t).x_advance > maxw and cur:
            lines.append(cur)
            cur = w_
        else:
            cur = t
    lines.append(cur)
    return lines


def fit_size(ctx, text, font, size, max_lines, min_size, outline=9, weight=cairo.FONT_WEIGHT_BOLD,
             slant=cairo.FONT_SLANT_NORMAL):
    """Largest size from `size` down to `min_size` at which `text` wraps to at most `max_lines` lines inside SAFE."""
    maxw = SAFE['right'] - SAFE['left'] - 2 * outline - 16   # same width text_block uses by default
    n = 0
    for sz in range(size, min_size - 1, -2):
        ctx.select_font_face(font, slant, weight); ctx.set_font_size(sz)
        n = len(_wrap(ctx, text, maxw))
        if n <= max_lines:
            return sz, n
    if max_lines > 1 and text not in _TOO_LONG:
        _TOO_LONG.add(text)
        print(f'  caption needs {n} lines even at {min_size}px, split it: {text[:60]}...', file=sys.stderr)
    return min_size, n


_TOO_LONG = set()


def caption_size(ctx, text, italic=False, size=48):
    """Caption font size: 48 px, shrunk (not below CAP_MIN_SIZE) until the text fits in CAP_MAX_LINES lines."""
    return fit_size(ctx, text, 'Inter', size, CAP_MAX_LINES, CAP_MIN_SIZE, outline=9,
                    slant=cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL)[0]


def text_block(ctx, text, font, size, y, color, alpha=1.0, maxw=None, weight=cairo.FONT_WEIGHT_NORMAL,
               slant=cairo.FONT_SLANT_NORMAL, outline=8, lh=1.25, anchor='top', cx=None):
    if alpha <= 0.01 or not text:
        return y
    cx = cx if cx is not None else (SAFE['left'] + SAFE['right']) / 2
    maxw = maxw or (SAFE['right'] - SAFE['left'] - 2 * outline - 16)   # the outline and glyph overhang stay inside SAFE too
    ctx.select_font_face(font, slant, weight)
    ctx.set_font_size(size)
    lines = _wrap(ctx, text, maxw)
    if anchor == 'bottom':
        y = y - (len(lines) - 1) * size * lh
    for i, ln in enumerate(lines):
        e = ctx.text_extents(ln)
        ctx.move_to(cx - e.x_advance / 2, y + i * size * lh)
        ctx.text_path(ln)
    setc(ctx, (0.08, 0.05, 0.04, 0.8 * alpha))
    ctx.set_line_width(outline)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke_preserve()
    setc(ctx, color, alpha)
    ctx.fill()
    return y + len(lines) * size * lh


def source_card(ctx, quotes, tl, dur):
    """The closing card: each quote with its reference, centred in the safe zone."""
    a = smooth((tl - 0.5) / 0.9)
    text_block(ctx, 'From the source', 'Cormorant Garamond', 50, 430, '#ffe6c0', a * 0.95,
               slant=cairo.FONT_SLANT_ITALIC, weight=cairo.FONT_WEIGHT_BOLD, outline=7)
    size = 62 if sum(len(q[0]) for q in quotes) < 170 else 54
    # measure, then centre the block vertically between y 520 and 1400
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    h = 0
    for i, (q, r) in enumerate(quotes):
        h += len(_wrap(ctx, '\u201c' + q + '\u201d', SAFE['right'] - SAFE['left'] - 2 * 11 - 16)) * size * 1.22 + 26 + 48 + (70 if i < len(quotes) - 1 else 0)
    y = max(520, 960 - h / 2)
    for i, (q, r) in enumerate(quotes):
        ai = a * smooth((tl - 0.5 - 0.9 * i) / 0.9)
        y = text_block(ctx, '\u201c' + q + '\u201d', 'Kalam', size, y + size * 0.8, '#fff1d6', ai,
                       weight=cairo.FONT_WEIGHT_BOLD, outline=11, lh=1.22)
        y = text_block(ctx, '\u2014 ' + r, 'Cormorant Garamond', 54, y + 20, '#ffcf8a', ai,
                       slant=cairo.FONT_SLANT_ITALIC, weight=cairo.FONT_WEIGHT_BOLD, outline=8)
        y += 70


def overlays(ctx, ep, s, tl):
    ctx.identity_matrix()
    if s.name == 'title':
        a = smooth((tl - 0.2) / 0.6) * (1 - smooth((tl - (s.dur - TITLE_OUT)) / 0.6))
        words = ep.title.split()
        half = len(words) // 2 if len(words) > 3 else 0
        top, big = (' '.join(words[:half]), ' '.join(words[half:])) if half else ('', ep.title)
        text_block(ctx, top, 'Yatra One', 70, 470, '#fff1d6', a, outline=10)
        bsz, bn = fit_size(ctx, big, 'Yatra One', 116, 1, 92, outline=14, weight=cairo.FONT_WEIGHT_NORMAL)
        if bn > 1:   # keep a short title on one line if a slightly smaller size does it; otherwise two lines
            bsz, bn = fit_size(ctx, big, 'Yatra One', 116, 2, 84, outline=14, weight=cairo.FONT_WEIGHT_NORMAL)
        text_block(ctx, big, 'Yatra One', bsz, 600, '#ffe0a6', a, outline=14, lh=1.05)
        text_block(ctx, ep.subtitle, 'Kalam', 50, 600 + bsz * 1.05 * bn + 10, '#fff6e6',
                   a * smooth((tl - 0.5) / 0.7), outline=8)
        return
    if s.name == 'source':
        source_card(ctx, ep.quotes, tl, s.dur)
        return
    if s.name == 'season' and ep.season_end:
        n = ep.season_end
        y = text_block(ctx, f'End of Season {n}', 'Yatra One', 104, 560, '#ffe0a6', smooth((tl - 0.5) / 0.9), outline=14)
        y = text_block(ctx, 'Thank you for walking the alley with Whisker and Tiger.', 'Kalam', 58, max(700, y), '#fff1d6',
                       smooth((tl - 1.4) / 0.9), weight=cairo.FONT_WEIGHT_BOLD, outline=10, lh=1.22)
        text_block(ctx, f'The Way goes on. See you in Season {n + 1}.', 'Cormorant Garamond', 58, y + 50, '#ffd9a0',
                   smooth((tl - 2.8) / 0.9), slant=cairo.FONT_SLANT_ITALIC, weight=cairo.FONT_WEIGHT_BOLD, outline=8)
        return
    if s.name == 'end':
        if ep.quotes:   # fade the lesson out just before the source card
            k = 1 - smooth((tl - (s.dur - 0.6)) / 0.6)
            text_block(ctx, ep.nugget, 'Kalam', 80, 560, '#fff1d6', k * smooth((tl - 0.6) / 0.8),
                       weight=cairo.FONT_WEIGHT_BOLD, outline=12, lh=1.15)
            text_block(ctx, ep.nugget_sub, 'Inter', 44, 940, '#f6efe4', k * smooth((tl - 2.6) / 0.8), outline=7, lh=1.35,
                       )
            return
        text_block(ctx, ep.nugget, 'Kalam', 80, 560, '#fff1d6', smooth((tl - 0.6) / 0.8),
                   weight=cairo.FONT_WEIGHT_BOLD, outline=12, lh=1.15)
        text_block(ctx, ep.nugget_sub, 'Inter', 44, 940, '#f6efe4', smooth((tl - 2.6) / 0.8), outline=7, lh=1.35,
                   )
        if ep.source:
            text_block(ctx, 'inspired by the ' + ep.source, 'Cormorant Garamond', 42, 330, '#ffe6c0',
                       smooth((tl - 3.4) / 0.8), slant=cairo.FONT_SLANT_ITALIC, outline=6)
        return
    if s.card:
        a = smooth(tl / 0.6) * (1 - smooth((tl - 2.3) / 0.7))
        text_block(ctx, s.card, 'Kalam', 64, 640, '#fff2dc', a, weight=cairo.FONT_WEIGHT_BOLD, outline=9)
    if ep.rules:
        return rules_captions(ctx, ep, s, tl)
    for lid, st in s.line_at:
        l = ep.L[lid]
        t0 = tl - st
        if -0.1 < t0 < l['dur'] + 0.25:
            a = smooth((t0 + 0.1) / 0.15) * (1 - smooth((t0 - l['dur']) / 0.25))
            pos = s.sub or ep.sub
            y = CAP_TOP_Y if pos == 'top' else SAFE['bottom'] - 20
            size = caption_size(ctx, l['text'], l['spk'] == 'narrator')
            text_block(ctx, l['text'], 'Inter', size, y, CAST[l['spk']]['sub'], a, weight=cairo.FONT_WEIGHT_BOLD,
                       outline=9, lh=1.28, anchor='top' if pos == 'top' else 'bottom',
                       slant=cairo.FONT_SLANT_ITALIC if l['spk'] == 'narrator' else cairo.FONT_SLANT_NORMAL)


def rules_captions(ctx, ep, s, tl):
    """Series rules: big lists, and captions of at most 2 lines (paged), below any list on screen."""
    from . import rules
    bs = rules.boards_of(ep, s)
    for b in bs:
        rules.draw_board(ctx, ep, b, s.start + tl, SAFE)
    maxw = SAFE['right'] - SAFE['left'] - 2 * 9 - 16
    for lid, st in s.line_at:
        l = ep.L[lid]
        t0 = tl - st
        if -0.1 < t0 < l['dur'] + 0.25:
            a = smooth((t0 + 0.1) / 0.15) * (1 - smooth((t0 - l['dur']) / 0.25))
            italic = l['spk'] == 'narrator'
            size, pages = rules.caption_pages(ctx, _wrap, l['text'], italic, maxw)
            text = rules.page_at(pages, max(0.0, t0), l['dur'])
            pos = s.sub or ep.sub
            if bs:
                y, anchor = rules.board_box(SAFE)[3] + 40 + size, 'top'
            elif pos == 'top':
                y, anchor = CAP_TOP_Y, 'top'
            else:
                y, anchor = SAFE['bottom'] - 20, 'bottom'
            text_block(ctx, text, 'Inter', size, y, CAST[l['spk']]['sub'], a, weight=cairo.FONT_WEIGHT_BOLD,
                       outline=9, lh=1.28, anchor=anchor, maxw=maxw,
                       slant=cairo.FONT_SLANT_ITALIC if italic else cairo.FONT_SLANT_NORMAL)


# ---------------------------------------------------------------- post-processing
_PAPER = None


def paper():
    global _PAPER
    if _PAPER is None:
        rng0 = np.random.default_rng(1)
        small = rng0.random((60, 34)).astype(np.float32)
        a = np.asarray(Image.fromarray((small * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
        f = np.asarray(Image.fromarray((rng0.random((H // 2, W // 2)) * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255
        pp = 0.94 + 0.06 * a + 0.03 * (f - 0.5)
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
        _PAPER = (pp * np.clip(1.08 - 0.42 * d ** 2.2, 0.45, 1.0))[..., None]
    return _PAPER


def post(arr_bgra, fidx, tint=(1, 1, 1)):
    img = arr_bgra[..., [2, 1, 0]].astype(np.float32) / 255
    small = Image.fromarray((img * 255).astype(np.uint8)).resize((W // 6, H // 6), Image.BILINEAR)
    s = np.clip(np.asarray(small).astype(np.float32) / 255 - 0.62, 0, 1) * 2.2
    bl = Image.fromarray((np.clip(s, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BILINEAR)
    img = img + 0.32 * np.asarray(bl).astype(np.float32) / 255
    img = img * paper()
    img[..., 0] = img[..., 0] * 1.03 * tint[0] + 0.015
    img[..., 1] = img[..., 1] * tint[1]
    img[..., 2] = img[..., 2] * 0.96 * tint[2] + 0.02
    img = 0.5 + (img - 0.5) * 1.04
    g = np.random.default_rng(fidx).standard_normal((H // 2, W // 2)).astype(np.float32)
    img += np.repeat(np.repeat(g, 2, 0), 2, 1)[..., None] * 0.010
    return (np.clip(img, 0, 1) * 255).astype(np.uint8)


def render_frame(ep, fidx):
    tg = fidx / FPS
    s = ep.shot_at(tg)
    tl = tg - s.start
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    ctx.save()
    cx, cy, z = s.cam.at(tl, s.dur)
    shake = s.cam.shake
    ctx.translate(W / 2 + shake * math.sin(tg * 37) * 6, H / 2 + shake * math.cos(tg * 29) * 6)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)
    draw_set(ctx, ep, s, tl, tg)
    ctx.restore()
    if s.name in ('end', 'source', 'season') or s.setkw.get('dim'):
        ctx.identity_matrix()
        ctx.rectangle(0, 0, W, H)
        veil = (0.75 if s.name == 'season' else 0.45 + 0.3 * smooth(tl / 1.0)) if s.name in ('source', 'season') else 0.45 * smooth(tl / 1.0)
        setc(ctx, (0.1, 0.05, 0.08, veil))
        ctx.fill()
    overlays(ctx, ep, s, tl)
    surf.flush()
    arr = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    tod = s.setkw.get('tod', ep.tod)
    out = post(arr, fidx, s.tint or TOD[tod if isinstance(tod, str) else ep.tod]['tint'])
    fade = smooth(tg / 1.0) * (1 - smooth((tg - (ep.total - 1.5)) / 1.5))
    for sh in ep.shots[1:]:
        if sh.fade or sh.name == 'end':
            dt = abs(tg - sh.start)
            if dt < 0.35:
                fade *= dt / 0.35
    if fade < 0.999:
        out = (out.astype(np.float32) * fade).astype(np.uint8)
    return out
