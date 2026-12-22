"""Staging helpers for the 2026-12-22 remakes (Episode(rules=True, tts='eleven')): close faces, two-shots, frowns and
tears, as first made for ep01/ep02. Import after the engine: from whisker.remake import *"""
import math
import os
from .engine import Actor, CAST, FnCam, depth_scale, ease, lerp, move, smooth
from . import rules

EYES = (0, 0)                          # looking straight out at the children
SAD = dict(brows=-1.0, smile=-1.6)
CROSS = dict(brows=1.2, smile=-1.5, mood='alert')
TO_R, TO_L = (0.8, 0.0), (-0.8, -0.1)
NOPUD = dict(puddle_on=False)


def cat_scale(char, at, scale=None):
    """The drawn size of a cat standing at a spot (Actor(scale=...) overrides the depth size)."""
    return (depth_scale(at[1]) if scale is None else scale) * CAST[char]['size']


def head(char, at, scale=None):
    s = cat_scale(char, at, scale)
    return at[0] + 14 * s, at[1] - 193 * s


def close(char, at, k0=2.1, k1=2.4, scale=None, dx=0, dy=0):
    """Camera slowly moving in on one sitting cat's face; k = how big the face is (2.0 bust, 2.6 very close)."""
    s = cat_scale(char, at, scale)
    x, y = head(char, at, scale)
    return move((x + dx, y + dy, k0 / s), (x + dx, y + dy - 3, k1 / s))


def cuts(*parts, by_hand=False):
    """Cuts inside one shot: (start second, (x0, y0, z0), (x1, y1, z1)) each. Use it to show the sky or a prop far from
    the characters: a pan would drag them through the unsafe zones. by_hand=True keeps auto-framing off this shot."""
    def cam(tl, d):
        i = max(k for k, p in enumerate(parts) if k == 0 or tl >= p[0])
        t0, a, b = parts[i]
        t1 = parts[i + 1][0] if i + 1 < len(parts) else d
        return tuple(lerp(u, v, smooth((tl - t0) / max(t1 - t0, 0.1))) for u, v in zip(a, b))
    c = FnCam(cam)
    c.by_hand = by_hand
    return c


def during(actor, t0=0, t1=1e9, hide=(0, 0)):
    """The actor is only drawn between t0 and t1 seconds of the shot, and not during hide=(from, to): takes a neighbour out of the picture while a cut
    (see cuts) shows someone else's face."""
    draw = actor.draw
    actor.draw = lambda ctx, tl, *a: draw(ctx, tl, *a) if t0 <= tl < t1 and not hide[0] <= tl < hide[1] else None
    return actor


def soften(EP, *names, reel=()):
    """These shots start with a short dip to black (no extra time). Use it wherever a cat's place or pose changes between two
    shots and nobody is seen moving: a hard cut there looks as if a piece of the video is missing. reel: shots that only
    need it in the 2:59 copy, because the shot before them is left out there."""
    names += tuple(reel) if os.environ.get('WHISKER_REEL') == '1' else ()
    for n in names:
        next(s for s in EP.shots if s.name == n).fade = True


def tear(char, at, scale=None, side=1, **k):
    """A tear on the cheek; k: any prop option, e.g. a=ease(0, 1, 2, 3)."""
    s = cat_scale(char, at, scale)
    return ('tear', at[0] + 41 * s * side, at[1] - 180 * s, 1.4 * s, k)


def giggle(a=0.07, sp=9):
    return lambda tl, d: a * math.sin(tl * sp)


def shaky(a=1.6):
    return lambda tl, d: a * math.sin(tl * 22)


def intro_slot(EP, **kw):
    """The slot the series intro is spliced into: right after the 'cliffhanger' shot."""
    return EP.shot('intro_slot', dur=rules.INTRO_DUR, **{**dict(music='none'), **kw})


def story_end(EP, lid):
    """The story ends on this line: the music swells just as the line finishes (its shot needs post=4.2)."""
    EP.story_end_after = lid
    build = EP.build

    def with_swell():
        ep = build()
        s = next(x for x in ep.shots if lid in x.line_ids)
        if not any(str(n).startswith('cue:') for _, n in s.sfx):
            s.sfx = list(s.sfx) + [(dict(s.line_at)[lid] + ep.L[lid]['dur'] - 0.2, 'cue:triumph')]
        return ep
    EP.build = with_swell


def ease_look(a, b, t0, t1):
    """look= that turns from a to b between local seconds t0..t1."""
    ex, ey = ease(a[0], b[0], t0, t1), ease(a[1], b[1], t0, t1)
    return lambda tl, d: (ex(tl, d), ey(tl, d))
