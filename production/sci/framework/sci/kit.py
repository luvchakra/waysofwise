"""Shared helpers for The Ways of Science stories (Season 1 episodes 2-10, 2026-12-18).

    from sci.engine import *
    from sci.kit import *
    EP = Episode(...); bind(EP)

Timing helpers (worked out after the voices are made), all measured inside a shot:
    T(lid, dt=0, end=False)        when line lid starts (or ends) in its shot
    after(lid, a, b, dt, span)     goes a -> b just after that moment
    pick(lid, a, b, dt)            a before, b after
    at(lid, dt)                    an sfx time
Cast with their usual places in the Joshis' kitchen: mili(), gappu(), aai(), dabba(), chipku().
Close-up shots: screen(...) for Dabba's face, diary(...) for the Why Diary, words(...), end(...).
"""
import math
from .engine import Actor, fixed, move, ease, lerp, smooth, FnCam

_EP = [None]


def bind(ep):
    _EP[0] = ep


def _shot_of(lid):
    return next(s for s in _EP[0].shots if lid in s.line_ids)


def T(lid, dt=0.0, end=False):
    l = _EP[0].L[lid]
    return l['at'] - _shot_of(lid).start + dt + (l['dur'] if end else 0)


def after(lid, a, b, dt=0.0, span=0.5, end=False):
    return lambda tl, d: lerp(a, b, smooth((tl - T(lid, dt, end)) / span))


def pick(lid, a, b, dt=0.0, end=False):
    return lambda tl, d: a if tl < T(lid, dt, end) else b


def at(lid, dt=0.0, end=False):
    return lambda: T(lid, dt, end)


def over(lid, a, b):
    return lambda tl, d: lerp(a, b, smooth((tl - T(lid)) / max(_EP[0].L[lid]['dur'], 0.1)))


def bounce(k=0.3, f=6, t0=0.0, t1=99.0):
    return lambda tl, d: k * abs(math.sin(tl * f)) if t0 <= tl <= t1 else 0.0


# ---- places in the kitchen (same as episode 1)
MILI_AT, GAPPU_AT, DABBA_AT, AAI_AT = (300, 1872), (575, 1885), (835, 1880), (880, 1872)
CH = (950, 440)                     # Chipku on the wall above the fridge
ON_CH = (CH[0] + 10, CH[1] + 60, 2.5)
WIDE_K = (540, 1160, 1.0)
KIDS = (430, 1460, 1.4)
DAB = (800, 1560, 1.9)
K = dict(set='kitchen', bowl=False)
# the counter close-up ('table'): Chipku sits on the wall by the tube light, kids stand at the sides
CH_T = (870, 900)   # low on the tiles, right of the plate: clear of the top bar and of the on-screen lists
TABLE = (540, 1080, 1.22)   # the counter top sits a little below the middle


def mili(arms='down', expr='neutral', look=(0.5, -0.2), at=MILI_AT, scale=1.15, **kw):
    kw.setdefault('turn', 0.25)
    return Actor('mili', 'stand', at=at, scale=scale, arms=arms, expr=expr, look=look, **kw)


def gappu(arms='down', expr='neutral', look=(0.4, -0.3), at=GAPPU_AT, scale=1.12, **kw):
    kw.setdefault('turn', 0.2)
    return Actor('gappu', 'stand', at=at, scale=scale, arms=arms, expr=expr, look=look, **kw)


def aai(arms='down', expr='kind', look=(-0.7, -0.1), at=AAI_AT, scale=1.08, **kw):
    kw.setdefault('turn', -0.3)
    return Actor('aai', 'stand', at=at, scale=scale, arms=arms, expr=expr, look=look, **kw)


def dabba(eyes='normal', at=DABBA_AT, scale=0.8, **kw):
    kw.setdefault('look', (-0.5, 0))
    return Actor('dabba', 'stand', at=at, scale=scale, eyes=eyes, **kw)


def chipku(at=CH, scale=0.62, **kw):
    kw.setdefault('look', (0, 0.4))
    return Actor('chipku', 'wall', at=at, scale=scale, **kw)


# kids at the counter close-up: big, feet below the picture, but the whole of each kid inside the safe zone
# (the founder 2026-12-19: Instagram safe zones on every video; they used to be cut by the frame edges)
def mili_t(arms='down', expr='curious', look=(0.6, -0.1), **kw):
    kw.setdefault('turn', 0.35)
    return mili(arms, expr, look, at=kw.pop('at', (330, 2240)), scale=kw.pop('scale', 1.4), **kw)


def gappu_t(arms='down', expr='curious', look=(-0.6, -0.1), **kw):
    kw.setdefault('turn', -0.35)
    return gappu(arms, expr, look, at=kw.pop('at', (740, 2050)), scale=kw.pop('scale', 1.45), **kw)


def chipku_t(**kw):
    kw.setdefault('look', (-0.3, 0.6))
    return chipku(at=kw.pop('at', CH_T), scale=kw.pop('scale', 0.55), **kw)


# ---- close-ups
def screen(name, lines=(), mode='eyes', eyes='normal', pre=0.3, post=0.5, cam=None, **kw):
    """Dabba's face (and the pictures on it) filling the frame."""
    return _EP[0].shot(name, lines=list(lines), pre=pre, post=post, set='screen', talker='dabba', mode=mode,
                       eyes=eyes, cam=cam or move((540, 960, 1.0), (540, 960, 1.05)), **kw)


def checks(title, rows, k=None, focus=None):
    return dict(title=title, rows=list(rows), k=len(rows) if k is None else k, focus=focus)


def diary(name, line, text, doodle, sfx_n=3, **kw):
    """Mili writes the episode's question in her Why Diary (and a doodle appears at the end of the line)."""
    EP = _EP[0]
    return EP.shot(name, lines=[line], pre=0.5, post=1.2, set='diary', music='calm', fade=True, sub='low',
                   k=lambda tl, d: smooth((tl - 0.3) / max(T(line, end=True) - 0.3, 0.1)),
                   doodles=after(line, 0, 1, -1.6, 1.2, end=True), doodle=doodle, text=tuple(text),
                   cam=move((540, 960, 1.0), (540, 1000, 1.08)), sfx=[(0.6 + i * 2.6, 'chalk') for i in range(sfx_n)], **kw)


def words(line, wonder, music='playful'):
    """Dabba's Wonder Words: each word appears in turn while he reads them."""
    EP = _EP[0]
    n = len(wonder)
    lead = 1.0

    def k(tl, d):
        span = max(EP.L[line]['dur'] - lead - 0.4, 1)
        return min(float(n), max(0.0, (tl - T(line, lead)) / span * n + 0.3))
    sfx = [(lambda i=i: T(line, lead + 0.2) + (EP.L[line]['dur'] - lead - 0.4) * i / n, 'ding') for i in range(n)]
    return EP.shot('words', lines=[line], pre=0.4, post=1.4, set='screen', talker='dabba',
                   mode=pick(line, 'eyes', 'words', lead), words=k, wonder=list(wonder), cam=fixed(540, 960, 1.0),
                   music=music, sfx=sfx)


def series_intro():
    """The Ways of Science intro (eleven/intro.mp4, 5.5 s), spliced in by splice_intro.py after the render. RULE (the founder,
    2026-12-19): sitcom style, every episode opens with a short setup that ends on a GOOD cliffhanger, then the intro
    drops in, then the title and the story. The shot just before it must be named 'cliffhanger' and carry lines;
    Episode.build() refuses a story that breaks this."""
    return _EP[0].shot('intro_slot', dur=5.5, music='none', set='kitchen', cam=fixed(540, 1200, 1.0))


def end(line, **kw):
    """The closing nugget on the terrace at sunset, Chipku on the parapet."""
    return _EP[0].shot('end', lines=[line], pre=0.8, post=3.0, set='terrace', tod='sunset', music='wise',
                       cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
                       actors=[chipku(at=(250, 1480), scale=0.75, ang=0.0, smile=0.6, look=(0.4, 0.2))], **kw)


S1_QUOTE_HEAD = 'Find this in your school books'


def school(ep, *quotes):
    ep.quotes = [tuple(q) for q in quotes]
    ep.source_head = S1_QUOTE_HEAD
    ep.syllabus = True
