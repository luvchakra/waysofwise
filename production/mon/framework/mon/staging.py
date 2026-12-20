"""Shared staging for The Ways of Money stories from episode 2 on: where everybody stands in Kamal Vihar, the cast as
actors, the timing helpers episode 1 defined inline, and the shots every episode has (the riddle on the fridge, the
gullak waking up, Chavanni's coin toss, the picture board, Money Words, the end card).

    from mon.staging import *
    T, F, pick, after, at = timers(EP)

Every place here keeps characters inside production/safe-zones.json key_content (x 65..940, face line y 1498);
autoframe (mon/autoframe.py) corrects what is left. Picture-board shots put their captions in the 'top' slot and the
board between y 560 and 1480.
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


def bounce(t0=0.0, amp=0.25, speed=6):
    return lambda tl, d: amp * abs(math.sin(tl * speed)) if tl > t0 else 0


def hop(tl, d):
    return 0.22 * abs(math.sin(tl * 6))


# ---- places
R = dict(set='room')                     # the children's room: Nani's gullak on the shelf, the balcony door right
H = dict(set='haat')                     # the Sunday haat
K = dict(set='kitchen')                  # Shalini's Tiffin Service
B = dict(set='bharosa')                  # Bharosa Bank at the colony gate (inside=True: the counter)
G = dict(set='cards')                    # Chavanni's glow as a picture board
SHELF_C = (470, 988)                     # Chavanni standing on the shelf beside the gullak
MON_R, IRA_R = (560, 1880), (220, 1880)  # the kids in their room
DHEERU_AT = (850, 1432)                  # Dheeru on the rim of the tulsi pot
ON_SHELF = (430, 1040, 1.9)
DHEERU_CAM = (840, 1380, 2.6)
ROOM_WIDE = (520, 1300, 1.05)
HAAT_WIDE = (540, 1180, 1.0)
CH_BOARD = (840, 1410)                   # Chavanni at the bottom right of her picture board


def monty(arms='down', expr='neutral', look=(0.6, -0.3), at=MON_R, **kw):
    kw.setdefault('turn', 0.25)
    return Actor('monty', 'stand', at=at, scale=kw.pop('scale', 1.12), arms=arms, expr=expr, look=look, **kw)


def ira(arms='down', expr='neutral', look=(0.5, -0.2), at=IRA_R, **kw):
    kw.setdefault('turn', 0.2)
    return Actor('ira', 'stand', at=at, scale=kw.pop('scale', 1.12), arms=arms, expr=expr, look=look, **kw)


def mumma(arms='down', expr='kind', look=(-0.6, -0.1), at=(760, 1880), **kw):
    kw.setdefault('turn', -0.3)
    return Actor('mumma', 'stand', at=at, scale=kw.pop('scale', 1.05), arms=arms, expr=expr, look=look, **kw)


def papa(arms='down', expr='kind', look=(-0.6, -0.2), at=(780, 1880), **kw):
    kw.setdefault('turn', -0.3)
    return Actor('papa', 'stand', at=at, scale=kw.pop('scale', 1.0), arms=arms, expr=expr, look=look, **kw)


def kulfi(arms='down', expr='kind', look=(-0.7, 0.1), at=(820, 1875), **kw):
    kw.setdefault('turn', -0.3)
    return Actor('kulfi', 'stand', at=at, scale=kw.pop('scale', 1.0), arms=arms, expr=expr, look=look, **kw)


def gopal(arms='down', expr='kind', look=(0.5, 0.1), at=(330, 1590), **kw):
    kw.setdefault('turn', 0.2)
    return Actor('gopal', 'stand', at=at, scale=kw.pop('scale', 0.78), arms=arms, expr=expr, look=look, **kw)


def chavanni(at=SHELF_C, scale=0.9, **kw):
    kw.setdefault('look', (0.2, 0.4))
    return Actor('chavanni', 'float', at=at, scale=scale, **kw)


def dheeru(at=DHEERU_AT, scale=0.6, **kw):
    kw.setdefault('look', (-0.5, 0.2))
    kw.setdefault('out', 1.0)
    return Actor('dheeru', 'sit', at=at, scale=scale, face=kw.pop('face', -1), **kw)


def shunya(at=(470, 900), scale=0.85, **kw):
    kw.setdefault('look', (0.3, 0.4))
    return Actor('shunya', 'float', at=at, scale=scale, **kw)


def board_chav(**kw):
    """Chavanni, small, at the bottom right of her picture board (inside the safe zone, no wide halo)."""
    kw.setdefault('look', (-0.5, -0.4))
    kw.setdefault('glow', 0.25)
    kw.setdefault('smile', 0.8)
    kw.setdefault('arms', 'present')
    return chavanni(at=kw.pop('at', CH_BOARD), scale=kw.pop('scale', 0.62), **kw)


# ---- the shots every episode has
PAHELI_SET = dict(set='fridge', music='calm', fade=True)


def paheli_shot(EP, lid, lines4, T):
    """Ira writes today's riddle on the fridge whiteboard under PAISE KI PAHELI (lines4: four short lines)."""
    return EP.shot('paheli', lines=[lid], pre=0.5, post=1.0, **PAHELI_SET, paheli=list(lines4),
                   pk=lambda tl, d: smooth((tl - 0.3) / max(T(lid, end=True) - 0.3, 0.1)),
                   cam=move((560, 1000, 1.05), (560, 1060, 1.12)), sfx=[(0.5, 'chalk'), (2.6, 'chalk')],
                   actors=[ira(at=(880, 1880), arms='write', hold='marker', expr='curious', look=(-0.8, -0.5), turn=-0.3)])


def gullak_wakes(EP, nr_lid, c_lid, T, F, reel_lines=None):
    """The gullak rattles (narrator line), then Chavanni rolls out of it onto the shelf with her first line."""
    EP.shot('rattle', lines=[nr_lid], pre=0.4, post=0.3, **R, music='reveal', reel_lines=reel_lines,
            rattle=lambda tl, d: 1.0 if 0.2 < tl < T(nr_lid, end=True) else 0.0,
            cam=move((380, 1060, 1.6), (360, 1040, 1.75)), sfx=[(0.3, 'ting'), (0.9, 'ting'), (1.5, 'ting')])
    return EP.shot('rollout', lines=[c_lid], pre=1.5, post=0.4, **R, cam=move((380, 1040, 1.75), ON_SHELF, 0, 1.5),
                   sfx=[(0.1, 'pop'), (0.3, 'whir')],
                   actors=[Actor('chavanni', 'float', at=(300, 932), to=SHELF_C, move=(0.1, 1.4), scale=0.9, bob=0,
                                 roll=lambda tl, d: smooth(min(1, max(0, (tl - 0.1) / 1.3))) * 6.0,
                                 dy=lambda tl, d: -math.sin(min(1, max(0, (tl - 0.1) / 1.3)) * math.pi) * 30,
                                 smile=0.9, arms='hips', look=(-0.6, 0.5), brows=-0.3)])


def uchhalo_shot(EP, lid, T, F, at, name='uchhalo'):
    """'Ab main chalti nahi... par sab jaanti hoon! Chalo, sikka uchhalo!': Chavanni flips up and spins."""
    flip = lambda tl, d: smooth(min(1, max(0, (tl - T(lid, 0.15, end=True)) / 1.2)))
    return EP.shot(name, lines=[lid], pre=0.2, post=1.5, **R, cam=move(ON_SHELF, (500, 1000, 1.4), 0, None),
                   sfx=[(at(lid, 0.15, end=True), 'whoosh'), (at(lid, 0.4, end=True), 'whir')],
                   actors=[chavanni(smile=lambda tl, d: 0.9 if tl > F(lid, 0.35) else 0.4,
                                    arms=lambda tl, d: 'present' if tl < F(lid, 0.8) else 'up',
                                    spin=lambda tl, d: flip(tl, d) * 4.0, dy=lambda tl, d: -flip(tl, d) * 200,
                                    glow=flip, sparkle=flip)])


def said_at(EP, T, lid, key):
    """When a word is said inside a line (estimated from its place in the text), in shot time."""
    l = EP.L[lid]
    txt = l['text'].lower()
    i = txt.find(key.lower()) if key else 0
    return T(lid) + l.get('dur', 0) * max(0, i) / max(1, len(txt))


def board_k(EP, T, cues):
    """k for the picture board: cues = [(line id, word), ...], one per board step; step n starts when its word is said."""
    def k(tl, d):
        n = 0.0
        for i, (lid, key) in enumerate(cues):
            t0 = said_at(EP, T, lid, key) - 0.15
            if tl >= t0:
                n = i + min(1.0, (tl - t0) / 0.6)
        return n
    return k


def board_shot(EP, name, lines, T, items, cues, title='', chav=None, music=None, sfx=(), **kw):
    """Chavanni's picture board: items pop in as the cue words are said (see kamal_s1.cards)."""
    kk = board_k(EP, T, cues)
    pops = [(lambda i=i: said_at(EP, T, cues[i][0], cues[i][1]), 'pop') for i in range(len(cues))]
    return EP.shot(name, lines=lines, pre=kw.pop('pre', 0.5), post=kw.pop('post', 0.6), **G, sub='top', music=music,
                   items=items, k=kk, title=title, cam=fixed(540, 960, 1.0), sfx=list(sfx) + pops,
                   actors=[board_chav(**(chav or {}))], **kw)


def words_shot(EP, lid, words, T, at):
    """Money Words: three words, one at a time, each with a ting."""
    def wk(tl, d):
        return min(3.0, max(0.0, (tl - T(lid, 1.0)) / max(EP.L[lid]['dur'] - 1.4, 1) * 3.0 + 0.3))
    dur = lambda: EP.L[lid]['dur']
    return EP.shot('words', lines=[lid], pre=0.4, post=1.4, **G, sub='top', music='playful', fade=True, words=words, wk=wk,
                   cam=fixed(540, 960, 1.0),
                   sfx=[(at(lid, 1.2), 'ting'), (lambda: T(lid, 1.2) + (dur() - 1.4) / 3, 'ting'),
                        (lambda: T(lid, 1.2) + (dur() - 1.4) * 2 / 3, 'ting')],
                   actors=[board_chav(spin=lambda tl, d: tl * 0.2)])


def end_shot(EP, lids, **kw):
    """The end card at the haat at sunset: Chavanni big in the middle says the nugget and the sign-off."""
    return EP.shot('end', lines=list(lids), pre=0.8, post=3.0, **H, tod='sunset', sky_tod='sunset', music='wise',
                   cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
                   actors=[chavanni(at=(560, 1360), scale=1.1, smile=0.9, arms='wave', wave=0.4, glow=0.6, look=(0, 0.3)),
                           monty(at=(250, 1880), arms='wave', wave=0.4, expr='joy', look=(0.6, -0.4), turn=0.3),
                           ira(at=(780, 1880), arms='wave', wave=0.3, hold='diary', expr='happy', look=(-0.6, -0.4), turn=-0.3)])
