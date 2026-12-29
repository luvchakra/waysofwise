"""Short helpers for the Intermediate and Advanced stories (episodes 11-30), on top of kit.py.

    from sci.engine import *
    from sci.kit2 import *
    EP = Episode(id='sci11', ...); bind(EP); EP.lines([...] + COMMON)

COMMON holds the catchphrases every episode shares ('zw' Wonder Words, 'zf'/'zg' fact loaded, 'zt' Try it at home,
'zc' Chipku's sign-off). The text is the same in every episode, so ElevenLabs is paid for them only once
(the founder, 2026-12-23: "Try and optimize 11 labs credit consumption").
"""
from .kit import *
from .kit import _EP
from . import kit

COMMON = [
    ('zw', 'dabba', 'Wonder Words!'),
    ('zf', 'dabba', 'Ding. Fact loaded.'), ('zg', 'dabba', 'Ding. Fact loaded.'),
    ('zt', 'mili', '[excited]Try it at home!'),
    ('zc', 'chipku', '[kind]Stay curious. This was The Ways of Science.'),
]
TR = dict(set='terrace', tod='morning', board=0.0)
NIGHT = dict(set='terrace', tod='night', board=0.0)
DARK = dict(set='kitchen', bowl=False, light=0.0, tod='night')
SPACE = dict(set='nightsky', tod='night', roofs=0, stars=0.7)


def _shot(name, lines, pre=0.3, post=0.4, **kw):
    return kit._EP[0].shot(name, lines=list(lines), pre=pre, post=post, **kw)


def kids(g=('down', 'curious'), m=('down', 'curious'), d='normal', chip=False, **gk):
    """Mili, Gappu and Dabba in a row in the kitchen; chip=True looks up at Chipku on the wall. None leaves one out."""
    up = -0.8 if chip else -0.2
    out = [chipku(smile=0.7)] if chip else []
    if d:
        out.append(dabba(eyes=d, look=(-0.4, -0.5 if chip else 0)))
    if g:
        out.append(gappu(g[0], g[1], look=(0.4, up), at=(500, 1885), **gk))
    if m:
        out.append(mili(m[0], m[1], look=(0.6, up), at=(235, 1872), book=m[0] == 'book'))
    return out


def mili_t(arms='down', expr='curious', **kw):
    return kit.mili_t(arms, expr, at=kw.pop('at', (400, 2250)), **kw)


def gappu_t(arms='down', expr='curious', **kw):
    return kit.gappu_t(arms, expr, at=kw.pop('at', (620, 2070)), **kw)


def chipku_t(**kw):
    return kit.chipku_t(at=kw.pop('at', (790, 880)), scale=kw.pop('scale', 0.5), **kw)


BOARD_K = (540, 812, 0.78)    # wide enough for a big list on top, captions under it, and the heads below both
BOARD_T = (540, 878, 0.9)     # the same on the terrace


def kt(name, lines, actors, chip=False, cam=None, base=None, board=False, **kw):
    """A kitchen shot. board=True when a big on-screen list (EP.board) is up."""
    cam = cam or (fixed(*BOARD_K) if board else None)
    return _shot(name, lines, cam=cam or (move((500, 1180, 1.0), (560, 1060, 1.12)) if chip else move((540, 1340, 1.08), (550, 1380, 1.18))),
                 actors=actors, **(base or K), **kw)


def tb(name, lines, props, actors=(), chip=True, cam=None, **kw):
    """The counter close-up, things at y about 1190."""
    return _shot(name, lines, set='table', cam=cam or fixed(*TABLE), props_back=list(props),
                 actors=([chipku_t(smile=0.6)] if chip else []) + list(actors), **kw)


def xr(name, lines, props, actors=(), cam=None, **kw):
    """Dabba's X-ray board: look inside something (the picture goes between y 520 and 1400)."""
    return _shot(name, lines, set='xray', cam=cam or move((540, 960, 1.0), (540, 950, 1.04)), props_back=list(props), actors=list(actors), **kw)


def tr(name, lines, props, actors, cam=None, base=None, board=False, **kw):
    """A terrace shot; the floor line for feet is y about 1800. board=True when a big on-screen list is up."""
    cam = cam or (fixed(*BOARD_T) if board else None)
    return _shot(name, lines, cam=cam or move((540, 1260, 1.0), (550, 1330, 1.1)), props_back=list(props), actors=list(actors), **(base or TR), **kw)


def t_mili(arms='down', expr='curious', x=250, **kw):
    kw.setdefault('look', (0.6, -0.2))
    return mili(arms, expr, at=(x, 1790), scale=kw.pop('scale', 1.0), **kw)


def t_gappu(arms='down', expr='curious', x=500, **kw):
    kw.setdefault('look', (0.5, -0.2))
    return gappu(arms, expr, at=(x, 1800), scale=kw.pop('scale', 1.0), **kw)


def t_dabba(eyes='normal', x=790, **kw):
    kw.setdefault('look', (-0.5, -0.2))
    return dabba(eyes, at=(x, 1800), scale=kw.pop('scale', 0.66), **kw)


def t_chipku(x=880, y=1330, **kw):
    kw.setdefault('look', (-0.4, 0.4))
    return chipku(at=(x, y), scale=kw.pop('scale', 0.5), ang=0.0, **kw)


def title(actors, base=None, props=()):
    base = base or K
    y = (1220, 1300) if base.get('set') == 'terrace' else (1120, 1220)
    return kit._EP[0].shot('title', dur=4.3, music='intro', cam=move((540, y[0], 1.0), (540, y[1], 1.08)), actors=actors,
                           props_back=list(props), **base)


def chipku_in(lines, **kw):
    """Chipku walks down the wall into the story."""
    return _shot('chipku_in', lines, pre=1.0, music='reveal', sfx=[(0.3, 'tap'), (0.6, 'tap')], cam=move((860, 420, 2.0), ON_CH, 0, 1.4),
                 actors=[Actor('chipku', 'wall', at=(860, 300), to=CH, move=(0.2, 1.2), scale=0.62, walk=ease(1, 0, 1.0, 1.3),
                               look=(0, 0.5), smile=0.7, brows=0.3)], **K, **kw)


def wonder(line, items):
    """'Wonder Words!' (shared line) and then the episode's own words, each popping in as Dabba reads it."""
    EP, n = kit._EP[0], len(items)

    def k(tl, d):
        return min(float(n), max(0.0, (tl - T(line)) / max(EP.L[line]['dur'] - 0.3, 1) * n + 0.35))
    sfx = [(lambda i=i: T(line, 0.1) + (EP.L[line]['dur'] - 0.3) * i / n, 'ding') for i in range(n)]
    return EP.shot('words', lines=['zw', line], pre=0.3, post=1.3, gap=0.0, set='screen', talker='dabba', mode=pick(line, 'eyes', 'words', -0.3),
                   words=k, wonder=list(items), cam=fixed(540, 960, 1.0), music='playful', sfx=sfx)


def bye(*lines):
    """The heart line, the nugget and Chipku's shared sign-off, on the terrace at sunset."""
    return _shot('end', list(lines) + ['zc'], pre=0.8, post=2.6, gap=0.1, set='terrace', tod='sunset', music='wise',
                 cam=move((540, 1060, 1.0), (540, 1000, 1.06)), sfx=[(0.4, 'ting')],
                 actors=[chipku(at=(250, 1480), scale=0.75, ang=0.0, smile=0.6, look=(0.4, 0.2))])


def rise(lid, dt=0.0, span=1.5, a=0.0, b=1.0, end=False):
    return after(lid, a, b, dt, span, end)
