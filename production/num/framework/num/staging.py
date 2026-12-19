"""Shared staging for The Ways of Numbers stories (from episode 2 on): where everybody stands in Ek Number Kirana
Store, the cast as actors, and the timing helpers that episode 1 defined inline.

    from num.staging import *
    T, F, pick, after, at = timers(EP)
"""
import math
from .engine import Actor, move, fixed, lerp, smooth


def timers(EP):
    """Times inside a shot, measured from when a line starts or ends (worked out after the voices are made)."""
    def shot_of(lid):
        return next(s for s in EP.shots if lid in s.line_ids)

    def T(lid, dt=0.0, end=False):
        l = EP.L[lid]
        if 'at' not in l:   # a line the Reel copy leaves out (reel_lines): it never comes
            return 1e9
        return l['at'] - shot_of(lid).start + dt + (l['dur'] if end else 0)

    def F(lid, f):   # a fraction of the way through a line
        return T(lid) + EP.L[lid].get('dur', 0) * f

    def pick(lid, a, b, dt=0.0, end=False):
        return lambda tl, d: a if tl < T(lid, dt, end) else b

    def after(lid, a, b, dt=0.0, span=0.5, end=False):
        return lambda tl, d: lerp(a, b, smooth((tl - T(lid, dt, end)) / span))

    def at(lid, dt=0.0, end=False):   # an sfx time
        return lambda: T(lid, dt, end)
    return T, F, pick, after, at


# ---- places in the shop (same as episode 1)
BAB_AT, NOOR_AT, DADI_AT = (330, 1880), (600, 1872), (780, 1872)   # Dadi in from 900 (safe zones)
TIN = (990, 560)              # Gilli's tin on the top shelf
SHUNYA_AT = (800, 930)        # above Dadi's khata on the counter
SHOP = dict(set='shop', zeros=1.0, khata_open=1.0, khata_glow=0.5)
WIDE = (540, 1060, 1.0)
KIDS = (460, 1440, 1.35)
ON_SH = (800, 980, 1.9)
ON_TIN = (980, 470, 2.4)
GLOW = dict(set='glow', houses=0.0)
SH_LOW = (540, 1330)          # Shunya under a sum on the glow / the sum card
GILLI_LOW = (790, 1420)     # beside Shunya under a sum card, clear of the right rail


def noor(arms='down', expr='neutral', look=(0.5, -0.2), at=NOOR_AT, **kw):
    kw.setdefault('turn', 0.2)
    return Actor('noor', 'stand', at=at, scale=1.15, arms=arms, expr=expr, look=look, **kw)


def babloo(arms='down', expr='neutral', look=(0.4, -0.3), at=BAB_AT, **kw):
    kw.setdefault('turn', 0.2)
    return Actor('babloo', 'stand', at=at, scale=1.12, arms=arms, expr=expr, look=look, **kw)


def gilli(pose='tin', at=TIN, scale=0.8, **kw):
    kw.setdefault('look', (-0.4, 0.3))
    return Actor('gilli', pose, at=at, scale=scale, **kw)


def shunya(at=SHUNYA_AT, scale=1.0, **kw):
    kw.setdefault('look', (-0.3, 0.3))
    return Actor('shunya', 'float', at=at, scale=scale, **kw)


def dadi(at=DADI_AT, **kw):
    kw.setdefault('look', (-0.6, -0.1))
    kw.setdefault('turn', -0.3)
    return Actor('dadi_n', 'stand', at=at, scale=1.08, **kw)


def card_cast(smile=0.7):
    """Who watches a sum card: Shunya below it, looking up, and Gilli beside him."""
    return [shunya(at=SH_LOW, scale=0.75, smile=smile, arms='present', look=(0, -0.8)),
            gilli('sit', at=GILLI_LOW, scale=0.75, look=(-0.5, -0.8), smile=0.6)]


def bounce(t0=0.0, amp=0.25, speed=6):
    return lambda tl, d: amp * abs(math.sin(tl * speed)) if tl > t0 else 0
