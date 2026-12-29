"""Story engine: an Episode holds lines and shots; shots hold a set, a camera and actors.

Any actor/set value can be animated:
  ease(a, b)          -> eased from a to b over the whole shot
  ease(a, b, t0, t1)  -> eased from a to b between local seconds t0..t1
  lambda tl, d: ...   -> anything (tl = seconds into the shot, d = shot length)
Plain numbers and tuples (like look=(0.6, 0.7)) are fixed values.
"""
import math, os, json, inspect
import numpy as np
import cairo
from PIL import Image, ImageFilter
from .art import *
from .sets import *
from . import voices
from .people import PEOPLE, person, scooter_front, fish, paper
from . import scisets
from . import joshi   # The Ways of Science: Joshi family, Chipku, Dabba, their sets (registers itself)
from . import extras  # Season 1 episodes 2-10: more sets, props, holds, screen pictures (registers itself)
from . import props2  # Intermediate (episodes 11-20): props and doodles (registers itself)
from . import props3  # Advanced (episodes 21-30): the same
from . import props4  # more Intermediate props (full-length parts)

FPS = 24
# Pacing defaults (the founder: more pauses). Every shot gets these on top of its own pre/gap/post.
EXTRA_PRE, EXTRA_GAP, EXTRA_POST = 0.3, 0.45, 0.5
END_HOLD = 13.0   # minimum length of the final lesson card, so it can be read fully
TITLE_HOLD = 4.5  # seconds the opening title (and subtitle) stay fully visible; set Episode(title_hold=...) to override
MAX_TOTAL = 330.0   # The Ways of Science episodes run about 5 minutes (the founder, 2026-12-14); build() tightens pauses past 5:30
SEASON_LEN = 10     # episodes per season (the founder, 2026-12-11); the last episode of a season gets a closing card
SEASON_HOLD = 7.0
LEVELS = ['Basic', 'Intermediate', 'Advanced']   # what Science calls seasons 1, 2 and 3 (the founder, 2026-12-23)
SOURCE_HOLD = 7.0      # closing source card (Tao Te Ching / Zen quote + reference), auto-added after 'end' when Episode(quotes=...) is set
END_HOLD_SRC = 10.0    # lesson card minimum when a source card follows (the source moves to its own card)
SPARE_LINES = ('zf', 'zg')   # kit2.COMMON's "Fact loaded" lines: an episode may leave them out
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
    # The Ways of Superstitions (2026-12-12): Kaalu narrates; people are drawn by people.py (kind='human').
    # Human size is relative to the alley's depth scale, so a person stands about four cats tall.
    'kaalu_sci': dict(pal=KAALU, voice='kaalu', size=0.95, sub='#e6dcff'),
    'tara': dict(pal=None, kind='human', voice='tara', size=1.26, sub='#ffe08a'),
    'pappu': dict(pal=None, kind='human', voice='pappu', size=1.26, sub='#a8dcff'),
    'dadi': dict(pal=None, kind='human', voice='dadi', size=1.26, sub='#ffc9c0'),
}
CAST['kaalu'] = dict(CAST['kaalu_sci'])
# The Ways of Science (2026-12-14): the Joshis of Gulmohar Society, Chipku the gecko and Dabba the robot.
CAST.update({
    'mili': dict(pal=None, kind='human', voice='mili', size=1.0, sub='#ffe08a'),
    'gappu': dict(pal=None, kind='human', voice='gappu', size=1.0, sub='#a8dcff'),
    'aai': dict(pal=None, kind='human', voice='aai', size=1.0, sub='#ffc9c0'),
    'chipku': dict(pal=None, kind='gecko', voice='chipku', size=1.0, sub='#c9f0a8'),
    'dabba': dict(pal=None, kind='robot', voice='dabba', size=1.0, sub='#9ff0ff'),
})
for _k in ('pappu', 'tara', 'dadi'):   # dressed-up variants (episode 2 wedding): same voice and caption colour
    CAST[_k + '_wed'] = dict(CAST[_k])

# Instagram Reels safe zone (1080x1920): keep text clear of top bar, right-hand buttons
# and the bottom caption/username area.
# Margins and caption slots come from production/safe-zones.json (shared by every series), see wos/safezone.py.
from . import safezone
CLEAN = os.environ.get('SCI_CLEAN') == '1'   # SCI_CLEAN=1 renders with no overlay text at all
SAFE = safezone.SAFE
# TEXT_SAFE: where on-screen text (captions, title, cards) may go across. Players that fill a tall phone
# (19.5:9, 20:9, 21:9) with a 9:16 video crop ~110-130 px off EACH side, so text stays inside
# x 160..920 (safe-zones.json "tall_phone"; the right edge still clears Instagram's button rail). text_block
# defaults to this zone and shrinks the font if a single word would still poke out.
TEXT_SAFE = safezone.TEXT_X
LEGACY_TEXT_W = 860   # the width text was laid out for before TEXT_SAFE (x 70..930)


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
        t0 = 0 if self.t0 is None else (self.t0() if callable(self.t0) else self.t0)   # a time may be at('line')
        t1 = d if self.t1 is None else (self.t1() if callable(self.t1) else self.t1)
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
    then: pose after arriving (default 'sit')."""

    def __init__(self, char, pose='sit', at=(540, 1700), to=None, move=None, then='sit', scale=None, **kw):
        self.char, self.pose, self.at, self.to, self.move, self.then, self.scale, self.kw = char, pose, at, to, move, then, scale, kw

    def draw(self, ctx, tl, tg, d, ep):
        P = CAST[self.char]['pal']
        kw = {k: V(v, tl, d) for k, v in self.kw.items()}
        mv = tuple((m() if callable(m) else m) for m in self.move) if self.move else None   # a time may be at('line')
        x, y = self.at
        pose = self.pose
        face = kw.pop('face', None)
        if self.to:
            t0, t1 = mv or (0, d)
            k = min(max((tl - t0) / max(t1 - t0, 1e-6), 0), 1)
            if pose in ('walk', 'run'):
                pass
            else:
                k = smooth(k)
            x, y = lerp(self.at[0], self.to[0], k), lerp(self.at[1], self.to[1], k)
            if face is None:
                face = 1 if self.to[0] >= self.at[0] else -1
            if k >= 1 and self.then:
                if CAST[self.char].get('kind') == 'human':
                    pose = 'stand' if pose == 'walk' else pose   # people stop walking; riders stay on the scooter
                else:
                    pose = self.then
        face = face or 1
        s = (V(self.scale, tl, d) if self.scale is not None else depth_scale(y)) * CAST[self.char]['size']
        mouth = ep.mouth(self.char, tg) if kw.pop('talk', True) else 0.0
        mouth = max(mouth, kw.pop('mouth', 0.0))
        eye = kw.pop('eye', 1.0)
        if kw.pop('blink', True):
            eye *= blink(tg, sum(map(ord, self.char)) % 7 * 0.37)
        seed = (sum(map(ord, self.char)) % 10) * 0.7
        kind = CAST[self.char].get('kind')
        if kind == 'gecko':
            joshi.gecko(ctx, x, y, s, tg + seed, mouth=mouth, eye_open=eye, **_only(joshi.gecko, kw))
            return
        if kind == 'robot':
            joshi.dabba(ctx, x, y, s, tg, mouth=mouth, blink=eye, **_only(joshi.dabba, kw))
            return
        if kind == 'human':
            spec = PEOPLE[self.char]
            ok = {k: v for k, v in kw.items() if k in _PERSON_KW}
            if pose == 'scooter':
                # rider sits with hips at about half the handlebar height, so the bar crosses the chest
                person(ctx, spec, x, y - 65 * s, s, tg + seed, eye_open=eye, mouth=mouth, legs=False, **ok)
                scooter_front(ctx, x, y, s * 1.25, tg, moving=kw.get('moving', 0.0), light=kw.get('light', 0.0))
            elif pose == 'sit':
                person(ctx, spec, x, y, s, tg + seed, eye_open=eye, mouth=mouth, legs=False, **ok)
            else:
                walk = 1.0 if (pose == 'walk' and self.to is not None and (not mv or mv[0] <= tl <= mv[1])) else ok.pop('walk', 0.0)
                person(ctx, spec, x, y, s, tg + seed, eye_open=eye, mouth=mouth, walk=walk, **ok)
            return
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


_PERSON_KW = set(inspect.signature(person).parameters) - {'ctx', 'P', 'x', 'y', 's', 't', 'eye_open', 'mouth'}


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
                 tod='dusk', rain=True, seed=1, sub='top', title_hold=None, quotes=()):
        self.id, self.title, self.subtitle, self.nugget, self.nugget_sub, self.source = id, title, subtitle, nugget, nugget_sub, source
        self.tod, self.rain, self.seed, self.sub = tod, rain, seed, sub   # sub: 'top' or 'bottom' captions
        self.boards = []
        self.title_hold = TITLE_HOLD if title_hold is None else title_hold
        # quotes: [(text, reference), ...] e.g. [('Who can wait quietly while the mud settles?', 'Tao Te Ching, chapter 15')]
        if not quotes:
            from .quotes import QUOTES
            quotes = QUOTES.get(id, ())
        self.quotes = [tuple(q) for q in quotes]
        self.season_end = None   # set automatically for the last episode of a season (see build)
        self.pad = 1.0           # pause scale; build() lowers it if the reel would run past MAX_TOTAL
        self.L = {}
        self.order = []
        self.shots = []

    def board(self, shots, title, items):
        """A big on-screen list for kids to read (the founder, 2026-12-19: "each nutrient should be listed on screen list wise
        as and when spoken ... large enough for kids to read and it should stay on screen").
        shots: the shot names it stays up for. items: (line_id, keyword, text): the row appears when the keyword is
        spoken in that line (estimated from its place in the line) and stays until the board's last shot ends."""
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
        if self.quotes and not any(s.name == 'source' for s in self.shots):
            import copy
            end = next((s for s in self.shots if s.name == 'end'), None)
            if end is not None:
                src = copy.copy(end)
                src.name, src.line_ids, src.sfx, src.fixed_dur, src.fade, src.music = 'source', [], [], SOURCE_HOLD, False, None
                src.end_cam = end.cam
                self.shots.insert(self.shots.index(end) + 1, src)
        placed = {i for s in self.shots for i in s.line_ids}
        for i in [i for i in self.L if i not in placed]:
            if i not in SPARE_LINES:   # the sound mix needs a time for every line: stop here, not after an hour of drawing
                raise ValueError(f"{self.id}: line '{i}' is in no shot, so nobody would hear it: {self.L[i]['text']}")
            del self.L[i]; self.order.remove(i)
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
        names = [s.name for s in self.shots]
        if 'intro_slot' in names:   # the founder 2026-12-19: "always give a good cliffhanger before intro drops in"
            k = names.index('intro_slot')
            if k == 0 or names[k - 1] != 'cliffhanger' or not self.shots[k - 1].line_ids:
                raise ValueError(f"{self.id}: the shot before the series intro must be the 'cliffhanger' shot, with lines")
        elif self.id.startswith('sci') and self.id[3:].isdigit() and int(self.id[3:]) >= 2:
            print(f'WARNING {self.id}: no series intro; every episode should open: setup -> cliffhanger -> intro (kit.series_intro)')
        for tempo in (1.0, 1.05, 1.1):   # still too long with tight pauses: the voices speak a little quicker
            voices.ELEVEN_TEMPO = tempo
            for i, l in self.L.items():
                path, dur = voices.synth(l.get('say', l['text']), CAST[l['spk']]['voice'])
                l['path'], l['dur'] = path, dur
                l['env'] = voices.envelope(path, FPS)
            for self.pad in (1.0, 0.85, 0.7, 0.55, 0.4, 0.3):
                self._timing()
                if self.total <= MAX_TOTAL:
                    break
            if self.total <= MAX_TOTAL or os.environ.get('SCI_TTS') != 'eleven':
                break
        if voices.ELEVEN_TEMPO != 1.0:
            print(f'  {self.id}: voices at {voices.ELEVEN_TEMPO:.2f}x to fit')
        if self.total > MAX_TOTAL:
            print(f'WARNING {self.id}: {self.total:.1f}s is over {MAX_TOTAL}s even with tight pauses')
        from . import autoframe   # characters inside the safe zones (safe-zones.json key_content)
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
    kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items() if k != 'fx'}
    if 'fx' in s.setkw:
        kw['fx'] = s.setkw['fx']
    tod = kw.pop('tod', ep.tod)
    if 'talker' in kw:   # a set that draws a speaking face itself (Dabba's screen close-up)
        kw['mouth'] = ep.mouth(kw.pop('talker'), tg)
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
        paw, splash = None, 0.0
        for h in paw_hits:
            dt = tl - h
            if -0.3 < dt < 0.35:
                y = 900 - max(0, -dt) / 0.3 * 700 if dt < 0 else 900 - dt / 0.35 * 500
                paw = (560 + (h - 0.75) * 120, y)
            if 0 <= dt < 0.8:
                splash = dt / 0.8
        warm = {'dusk': 0.0, 'sunset': 0.7}.get(tod, 0.0)
        topdown(ctx, tg, faces=faces, tiger_mouth=ep.mouth('tiger', tg), whisker_mouth=ep.mouth('whisker', tg),
                splash=splash, warm=kw.pop('warm', warm), **kw)
        if paw:
            paw_from_top(ctx, *paw)
    elif s.set in scisets.SETS or s.set == 'lane':
        back, front = (scisets.lane_morning, None) if s.set == 'lane' else scisets.SETS[s.set]
        kw.pop('rays', None)
        props_b, props_f = kw.pop('props_back', ()), kw.pop('props_front', ())
        fx = kw.pop('fx', None)   # fx(ctx, tl, tg, d): extra drawing in world space, after actors
        if 'tod' in s.setkw:   # a shot's own time of day reaches the set (the terrace in the morning or at night)
            kw['tod'] = tod
        back(ctx, tg, **kw)
        draw_props(ctx, props_b, tl, tg, s.dur)
        for a in s.actors:
            if not a.kw.get('front'):
                a.draw(ctx, tl, tg, s.dur, ep)
        if front:
            front(ctx, tg, **kw)
        for a in s.actors:   # front=True actors stand in front of the set's foreground (e.g. the shop counter)
            if a.kw.get('front'):
                a.draw(ctx, tl, tg, s.dur, ep)
        draw_props(ctx, props_f, tl, tg, s.dur)
        if fx:
            fx(ctx, tl, tg, s.dur)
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


def text_block(ctx, text, font, size, y, color, alpha=1.0, maxw=None, weight=cairo.FONT_WEIGHT_NORMAL,
               slant=cairo.FONT_SLANT_NORMAL, outline=8, lh=1.25, anchor='top', cx=None):
    if alpha <= 0.01 or not text:
        return y
    zone = TEXT_SAFE['right'] - TEXT_SAFE['left']
    if cx is None:   # centred text: keep the whole block inside TEXT_SAFE
        cx = (TEXT_SAFE['left'] + TEXT_SAFE['right']) / 2
        want = maxw or LEGACY_TEXT_W
        if want > zone:   # scale the type with the narrower box, so line breaks (and layouts) stay as designed
            size *= zone / want
            outline *= zone / want
        maxw = min(want, zone)
    else:            # placed text: never wider than the room left between cx and the nearer TEXT_SAFE edge
        maxw = min(maxw or zone, 2 * max(80, min(cx - TEXT_SAFE['left'], TEXT_SAFE['right'] - cx)))
    ctx.select_font_face(font, slant, weight)
    ctx.set_font_size(size)
    lines = _wrap(ctx, text, maxw)
    widest = max(ctx.text_extents(ln).x_advance for ln in lines) + outline
    if widest > maxw:   # one word longer than the line: shrink until it fits
        size *= maxw / widest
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


ep_ref = [None]


def source_card(ctx, quotes, tl, dur):
    """The closing card: each quote with its reference, centred in the safe zone."""
    a = smooth((tl - 0.5) / 0.9)
    text_block(ctx, getattr(ep_ref[0], 'source_head', 'From the source'), 'Cormorant Garamond', 50, 430, '#ffe6c0', a * 0.95,
               slant=cairo.FONT_SLANT_ITALIC, weight=cairo.FONT_WEIGHT_BOLD, outline=7)
    size = 62 if sum(len(q[0]) for q in quotes) < 170 else 54
    # measure, then centre the block vertically between y 520 and 1400
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    h = 0
    for i, (q, r) in enumerate(quotes):
        h += len(_wrap(ctx, '\u201c' + q + '\u201d', LEGACY_TEXT_W)) * size * 1.22 + 26 + 48 + (70 if i < len(quotes) - 1 else 0)
    y = max(520, 960 - h / 2)
    syl = getattr(ep_ref[0], 'syllabus', False)   # The Ways of Science: book and chapter, no quote marks
    for i, (q, r) in enumerate(quotes):
        ai = a * smooth((tl - 0.5 - 0.9 * i) / 0.9)
        if syl:
            y = text_block(ctx, q, 'Kalam', size, y + size * 0.8, '#fff1d6', ai, weight=cairo.FONT_WEIGHT_BOLD, outline=11, lh=1.22)
            y = text_block(ctx, r, 'Cormorant Garamond', 54, y + 20, '#ffcf8a', ai,
                           slant=cairo.FONT_SLANT_ITALIC, weight=cairo.FONT_WEIGHT_BOLD, outline=8)
            y += 70
            continue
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
        end = text_block(ctx, big, 'Yatra One', 116, 600, '#ffe0a6', a, outline=14, lh=1.05)
        rows = 2 if len(big) >= 15 or end - 600 > 116 * 1.05 * 1.3 else 1   # wide letters can wrap a short title too
        text_block(ctx, ep.subtitle, 'Kalam', 50, 600 + 116 * 1.05 * rows + 10, '#fff6e6',
                   a * smooth((tl - 0.5) / 0.7), outline=8)
        return
    if s.name == 'source':
        ep_ref[0] = ep
        source_card(ctx, ep.quotes, tl, s.dur)
        return
    if s.name == 'season' and ep.season_end:
        n = ep.season_end; level = lambda k: LEVELS[k - 1] if k <= len(LEVELS) else f'Season {k}'
        text_block(ctx, f'End of {level(n)}', 'Yatra One', 104 if len(level(n)) < 9 else 80, 560, '#ffe0a6', smooth((tl - 0.5) / 0.9), outline=14)
        y = text_block(ctx, getattr(ep, 'season_thanks', 'Thank you for walking the alley with Whisker and Tiger.'), 'Kalam', 58, 700, '#fff1d6',
                       smooth((tl - 1.4) / 0.9), weight=cairo.FONT_WEIGHT_BOLD, outline=10, lh=1.22, maxw=780)
        text_block(ctx, getattr(ep, 'season_next', 'The Way goes on. See you in {n}.').format(n=level(n + 1)), 'Cormorant Garamond', 58, y + 50, '#ffd9a0',
                   smooth((tl - 2.8) / 0.9), slant=cairo.FONT_SLANT_ITALIC, weight=cairo.FONT_WEIGHT_BOLD, outline=8, maxw=780)
        return
    if s.name == 'end':
        if ep.quotes:   # fade the lesson out just before the source card
            k = 1 - smooth((tl - (s.dur - 0.6)) / 0.6)
            text_block(ctx, ep.nugget, 'Kalam', 80, 560, '#fff1d6', k * smooth((tl - 0.6) / 0.8),
                       weight=cairo.FONT_WEIGHT_BOLD, outline=12, lh=1.15)
            text_block(ctx, ep.nugget_sub, 'Inter', 44, 940, '#f6efe4', k * smooth((tl - 2.6) / 0.8), outline=7, lh=1.35,
                       maxw=800)
            return
        text_block(ctx, ep.nugget, 'Kalam', 80, 560, '#fff1d6', smooth((tl - 0.6) / 0.8),
                   weight=cairo.FONT_WEIGHT_BOLD, outline=12, lh=1.15)
        text_block(ctx, ep.nugget_sub, 'Inter', 44, 940, '#f6efe4', smooth((tl - 2.6) / 0.8), outline=7, lh=1.35,
                   maxw=800)
        if ep.source:
            text_block(ctx, 'inspired by the ' + ep.source, 'Cormorant Garamond', 42, 330, '#ffe6c0',
                       smooth((tl - 3.4) / 0.8), slant=cairo.FONT_SLANT_ITALIC, outline=6)
        return
    if s.card:
        a = smooth(tl / 0.6) * (1 - smooth((tl - 2.3) / 0.7))
        text_block(ctx, s.card, 'Kalam', 64, 640, '#fff2dc', a, weight=cairo.FONT_WEIGHT_BOLD, outline=9)
    for b in boards_of(ep, s):
        draw_board(ctx, ep, b, s.start + tl)
    if s.line_at:
        slot = caption_slot(ep, s)
        for lid, st in s.line_at:
            l = ep.L[lid]
            t0 = tl - st
            if -0.1 < t0 < l['dur'] + 0.25:
                a = smooth((t0 + 0.1) / 0.15) * (1 - smooth((t0 - l['dur']) / 0.25))
                caption(ctx, caption_page_at(l['text'], l['spk'], t0, l['dur']), l['spk'], slot, a)


# ---------------------------------------------------------------- big on-screen lists (Episode.board)
# The board fills the upper caption area (y 0.145-0.42), so captions of its shots move below it.
BOARD_Y0, BOARD_Y1 = 0.145, 0.42
BOARD_SIZE = 66          # px for a row on a 1080 px wide frame: big enough for young readers on a phone
BOARD_COLORS = ('#ffd34d', '#8ee07a', '#ff9f80', '#8fd3ff', '#e0a8ff', '#ffc2d6')


def boards_of(ep, s):
    return [b for b in getattr(ep, 'boards', ()) if s.name in b['shots']]


def board_box():
    return TEXT_SAFE['left'], BOARD_Y0 * H, TEXT_SAFE['right'], BOARD_Y1 * H   # inside the tall-phone text zone


def board_item_t(ep, lid, key):
    l = ep.L[lid]
    txt = l['text'].lower()
    i = txt.find(key.lower()) if key else 0
    frac = max(0, i) / max(1, len(txt))
    return l['at'] + l['dur'] * frac - 0.1


def draw_board(ctx, ep, b, tg):
    shots = [x for x in ep.shots if x.name in b['shots']]
    t0, t1 = shots[0].start, shots[-1].start + shots[-1].dur
    a = smooth((tg - t0) / 0.5) * (1 - smooth((tg - (t1 - 0.5)) / 0.5))
    if a <= 0.01:
        return
    x0, y0, x1, y1 = board_box()
    n = len(b['items'])
    title_sz = BOARD_SIZE * 0.95
    size = min(BOARD_SIZE, (y1 - y0 - 40 - title_sz * 1.3) / max(1, n) / 1.22)
    ctx.identity_matrix()
    ctx.save()
    r = 34
    ctx.new_sub_path()
    ctx.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); ctx.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    ctx.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); ctx.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()
    ctx.set_source_rgba(0.13, 0.09, 0.05, 0.78 * a)
    ctx.fill_preserve()
    ctx.set_source_rgba(1, 0.83, 0.3, 0.9 * a); ctx.set_line_width(5); ctx.stroke()
    ctx.select_font_face('Yatra One', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(title_sz)
    e = ctx.text_extents(b['title'])
    ctx.move_to((x0 + x1) / 2 - e.x_advance / 2, y0 + 22 + title_sz)
    ctx.set_source_rgba(1, 0.95, 0.85, a); ctx.show_text(b['title'])
    y = y0 + 22 + title_sz * 1.3
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for k, (lid, key, text) in enumerate(b['items']):
        ti = board_item_t(ep, lid, key)
        ai = a * smooth((tg - ti) / 0.35)
        y += size * 1.22
        if ai <= 0.01:
            continue
        sz = size
        ctx.set_font_size(sz)
        while ctx.text_extents(text).x_advance > (x1 - x0) - 110 and sz > 44:
            sz -= 2; ctx.set_font_size(sz)
        pop = 1 + 0.25 * (1 - smooth((tg - ti) / 0.3))     # each row pops in
        col = BOARD_COLORS[k % len(BOARD_COLORS)]
        rr, gg, bb = (int(col[i:i + 2], 16) / 255 for i in (1, 3, 5))
        ctx.save()
        ctx.translate(x0 + 52, y - sz * 0.32); ctx.scale(pop, pop)
        ctx.arc(0, 0, sz * 0.2, 0, 2 * math.pi); ctx.set_source_rgba(rr, gg, bb, ai); ctx.fill()
        ctx.restore()
        ctx.move_to(x0 + 84, y)
        ctx.text_path(text)
        ctx.set_source_rgba(0, 0, 0, 0.6 * ai); ctx.set_line_width(6); ctx.stroke_preserve()
        ctx.set_source_rgba(rr, gg, bb, ai); ctx.fill()
    ctx.restore()


# ---------------------------------------------------------------- captions in the safe zone
CAP_FONT, CAP_LH = 'Inter', 1.28


def caption_fit(ctx, text, spk):
    """Font size and wrapped lines: start at 50 px, shrink to the spec's minimum to stay within max_lines;
    a very long line may take one extra line rather than go below the minimum."""
    slant = cairo.FONT_SLANT_ITALIC if spk == 'narrator' else cairo.FONT_SLANT_NORMAL
    ctx.select_font_face(CAP_FONT, slant, cairo.FONT_WEIGHT_BOLD)
    maxw = TEXT_SAFE['right'] - TEXT_SAFE['left'] - 2 * safezone.PLATE['pad_px'][1]
    lo, ml = safezone.RULES.get('min_font_px', 44), safezone.RULES.get('max_lines', 2)
    for size in range(50, lo - 1, -2):
        ctx.set_font_size(size)
        lines = _wrap(ctx, text, maxw)
        if len(lines) <= ml:
            break
    w = max(ctx.text_extents(ln).x_advance for ln in lines)
    return size, lines, w, slant


def caption_pages(text, spk):
    """Split a long spoken line into caption pages of at most max_lines lines at a readable size
    (production/CAPTIONS.md: max 2 lines; long lines are paged 2 at a time, as Vedas does).
    Pages break at sentence ends where possible, else at a word. Cached per text."""
    key = (text, spk)
    if key in _PAGES:
        return _PAGES[key]
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)
    ctx = cairo.Context(surf)
    slant = cairo.FONT_SLANT_ITALIC if spk == 'narrator' else cairo.FONT_SLANT_NORMAL
    ctx.select_font_face(CAP_FONT, slant, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(48)
    maxw = TEXT_SAFE['right'] - TEXT_SAFE['left'] - 2 * safezone.PLATE['pad_px'][1]
    ml = safezone.RULES.get('max_lines', 2)
    fits = lambda t: len(_wrap(ctx, t, maxw)) <= ml
    if fits(text):
        _PAGES[key] = [text]
        return _PAGES[key]
    import re as _re
    parts = [p for p in _re.split(r'(?<=[.!?…])\s+', text) if p]
    units = []
    for p in parts:   # a sentence too long for one page is cut at words
        if fits(p):
            units.append(p)
            continue
        # cut at commas or colons first, then into k even pieces of words (no one-word orphans)
        bits = [b for b in _re.split(r'(?<=[,:;])\s+', p) if b]
        if len(bits) > 1 and all(fits(b) for b in bits):
            cur = ''
            for b in bits:
                nxt = (cur + ' ' + b).strip()
                if cur and not fits(nxt):
                    units.append(cur)
                    cur = b
                else:
                    cur = nxt
            units.append(cur)
            continue
        ws = p.split()
        for k in range(2, len(ws) + 1):
            tot = sum(len(w) + 1 for w in ws)
            chunks, cur, acc, i = [], [], 0, 1
            for w in ws:
                if cur and acc >= tot * i / k:
                    chunks.append(' '.join(cur))
                    cur, i = [], i + 1
                cur.append(w)
                acc += len(w) + 1
            chunks.append(' '.join(cur))
            if all(fits(c) for c in chunks):
                units.extend(chunks)
                break
    pages, cur = [], ''
    for u in units:
        nxt = (cur + ' ' + u).strip()
        if cur and not fits(nxt):
            pages.append(cur)
            cur = u
        else:
            cur = nxt
    if cur:
        pages.append(cur)
    _PAGES[key] = pages
    return pages


_PAGES = {}


def caption_page_at(text, spk, t0, dur):
    """The caption page showing t0 seconds into a line of length dur, timed by each page's share of the words."""
    pages = caption_pages(text, spk)
    if len(pages) == 1:
        return pages[0]
    n = [max(1, len(p)) for p in pages]
    tot, acc = float(sum(n)), 0.0
    for p, k in zip(pages, n):
        acc += k
        if t0 < dur * acc / tot:
            return p
    return pages[-1]


def caption_box(ctx, text, spk, slot, align='center'):
    size, lines, w, slant = caption_fit(ctx, text, spk)
    py, px = safezone.PLATE['pad_px']
    bh = len(lines) * size * CAP_LH
    y = safezone.slot_y(slot, bh)
    cx = safezone.caption_cx(align, w + 2 * px)
    return (cx - w / 2 - px, y - py, cx + w / 2 + px, y + bh + py), size, lines, slant, y, cx


def caption(ctx, text, spk, place, a):
    if a <= 0.01:
        return
    (x0, y0, x1, y1), size, lines, slant, y, cx = caption_box(ctx, text, spk, *place)
    safezone.assert_inside((x0, y0, x1, y1), text)   # never draw words where players put titles and buttons
    r = safezone.PLATE['radius_px']
    ctx.new_sub_path()
    ctx.arc(x1 - r, y0 + r, r, -math.pi / 2, 0)
    ctx.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    ctx.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi)
    ctx.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()
    setc(ctx, (0, 0, 0, safezone.PLATE['opacity'] * a))
    ctx.fill()
    ctx.select_font_face(CAP_FONT, slant, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    for i, ln in enumerate(lines):
        e = ctx.text_extents(ln)
        ctx.move_to(cx - e.x_advance / 2, y + size * 0.86 + i * size * CAP_LH)
        ctx.text_path(ln)
    setc(ctx, (0.08, 0.05, 0.04, 0.7 * a))
    ctx.set_line_width(6)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke_preserve()
    setc(ctx, CAST[spk]['sub'], a)
    ctx.fill()


def _scene(ep, s, tl, actors=True):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    cx, cy, z = s.cam.at(tl, s.dur)
    ctx.translate(W / 2, H / 2)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)
    keep = s.actors
    if not actors:
        s.actors = []
    try:
        draw_set(ctx, ep, s, tl, s.start + tl)
    finally:
        s.actors = keep
    surf.flush()
    return np.ndarray((H, W, 4), np.uint8, surf.get_data()).copy()


def caption_slot(ep, s):
    """(slot, align) for a shot's captions, cached per shot. A story can prefer a slot: EP.shot(..., sub=<slot name>)."""
    if getattr(s, '_slot', None):
        return s._slot
    want = s.sub or ep.sub
    # a story's slot (EP.shot(..., sub=...)) is tried first, but never kept if it covers a character or a face
    prefer = want if want in safezone.SLOT and (s.sub or want not in safezone.LEGACY) else None
    masks, faces = [], []
    if s.actors:
        for k in (0.1, 0.35, 0.6, 0.9):
            tl = s.dur * k
            full = _scene(ep, s, tl, True).astype(np.int16)
            for i in range(len(s.actors)):   # one actor at a time, so each gets its own head box
                keep = s.actors
                s.actors = keep[:i] + keep[i + 1:]
                try:
                    m = np.abs(full - _scene(ep, s, tl, True).astype(np.int16)).max(axis=2) > 24
                finally:
                    s.actors = keep
                masks.append(m)
                ys = np.where(m.any(axis=1))[0]
                if len(ys):
                    f = np.zeros_like(m)
                    top = ys[0]
                    f[top:top + max(40, int((ys[-1] - top) * 0.3))] = True   # the top ~30% of a character: head and face
                    faces.append(f & m)
    if boards_of(ep, s):   # a big list is on screen: captions go anywhere but on top of it
        f = np.zeros((H, W), bool)
        x0, y0, x1, y1 = [int(v) for v in board_box()]
        f[y0:y1, x0:x1] = True
        faces.append(f)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)
    ctx = cairo.Context(surf)
    pages = [(p, ep.L[i]['spk']) for i, _ in s.line_at for p in caption_pages(ep.L[i]['text'], ep.L[i]['spk'])]
    longest = max(pages, key=lambda x: len(x[0]))

    def box(slot, align):   # the shot's longest caption page, so every page of the shot fits where it is placed
        return caption_box(ctx, longest[0], longest[1], slot, align)[0]
    s._slot, s._slot_scores = safezone.choose(masks, box, faces, prefer)
    return s._slot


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


def _frame_base(ep, fidx):
    """Scene, veils and flash for frame fidx, before any on-screen text."""
    tg = fidx / FPS
    s = ep.shot_at(tg)
    tl = tg - s.start
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    ctx.save()
    cx, cy, z = s.cam.at(tl, s.dur)
    shake = V(s.cam.shake, tl, s.dur)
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
    fl = s.setkw.get('flash')
    if fl is not None:   # white flash at the start of a shot (Kaalu's Lab sting); flash=seconds
        a = 1 - smooth(tl / max(fl, 0.05))
        if a > 0.01:
            ctx.identity_matrix()
            ctx.rectangle(0, 0, W, H)
            setc(ctx, (1, 1, 0.96, 0.9 * a))
            ctx.fill()
    return surf, ctx, s, tl, tg


def _frame_finish(ep, fidx, surf, s, tg):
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


def render_frame(ep, fidx):
    surf, ctx, s, tl, tg = _frame_base(ep, fidx)
    if not CLEAN:
        overlays(ctx, ep, s, tl)
    return _frame_finish(ep, fidx, surf, s, tg)


def render_pair(ep, fidx):
    """(with text, clean) for one frame, drawing the scene once. Used to make both masters in one pass."""
    surf, ctx, s, tl, tg = _frame_base(ep, fidx)
    bare = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c2 = cairo.Context(bare)
    c2.set_source_surface(surf, 0, 0)
    c2.paint()
    overlays(ctx, ep, s, tl)
    return _frame_finish(ep, fidx, surf, s, tg), _frame_finish(ep, fidx, bare, s, tg)
