"""Episode 29: Too Much Treasure! (was: The Sage Does Not Hoard) (possessions). Remade 2026-12-22 like season 2: Tiger keeps
things because he once had nothing, and gives them up for Mithu. Voices: ElevenLabs (tts='eleven').

Episode-specific pieces live in this file, so the shared framework is untouched:
  * Tiger's kinked tail (from story 15 onward) by wrapping art._tail for the TIGER palette only
  * the hoard inside the blue drum (grows / shrinks), trinkets, flung trinkets, the rain gutter
  * a view from INSIDE the drum looking out at the moon (set function `pov`)
  * cats seen from behind, a sparrow, a cardboard bed
The tipped blue drum, hard rain, lightning and thunder/downpour/purr sounds come from ep12's file and the
gold cap / keepsake pile from ep11's file (loaded as modules from this folder)."""
import math, os, random, importlib.util
import cairo
import whisker.art as art
import whisker.engine as eng
from whisker.engine import *
from whisker.remake import *

_HERE = os.path.dirname(os.path.abspath(__file__))


def _load(fn, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(_HERE, fn))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


g12 = _load('ep12_useless.py', 'ep12_lib')   # drum_side, rain, flash, purr props + thunder/downpour/purr sfx; hides stock drum
g11 = _load('ep11_giving.py', 'ep11_lib')    # cap, pile, sparkle, marble, button, bell, ribbon

EP = Episode(
    id='ep29', title='Too Much Treasure!',
    nugget='Shove over, treasure. Here comes the moon!',
    source='Tao Te Ching 81, and the Zen poet Masahide', tod='morning', rain=False, seed=29, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', "[playfully] A feather! A spoon! A shoe! Tiger's blue drum was full of treasure. All the way to the top."),
    ('co2', 'tiger', "[firmly] Nobody touch anything. I'm guarding."),
    ('co3', 'narrator', '[whispers] But a big storm was coming. [worried] And there was no room left inside. Not even for a friend.'),
    ('n1', 'narrator', "[warmly] It all began with one shiny bottle cap. [amused] And after that, Tiger couldn't stop."),
    ('n2', 'narrator', "[playfully] A blue feather! Three corks. A ribbon. A bent spoon. A doll's shoe. A watch that didn't tick."),
    ('n3', 'narrator', '[amused] In they went, one by one by one, until the old blue drum was full.'),
    ('n4', 'narrator', '[sad] Tiger stopped playing. He stopped chasing sparrows with Mithu.'),
    ('n4b', 'narrator', '[whispers] He even slept with one eye open.'),
    ('m1', 'megh', '[excited] Tiger! Come quick! The boy dropped a whole samosa!'),
    ('t1', 'tiger', "[sad] I can't. What if somebody takes my things?"),
    ('w1', 'whisker', '[gently] That looks like a very big job. [softly] Are you tired, little one?'),
    ('t2', 'tiger', '[tired] So tired. [softly] But I never had anything before, Whisker. Not one single thing.'),
    ('w2', 'whisker', '[softly] I know. I remember the night you came. All you had was your wet fur.'),
    ('t2b', 'tiger', "[voice breaking] If I lose my things, I'll be nobody again."),
    ('w2b', 'whisker', '[warmly] You were never nobody. You were Tiger, with wet fur. [chuckles] I liked you straight away.'),
    ('n6', 'narrator', '[worried] That night the rain came, cold and sideways. Every cat ran to the one dry place they knew.'),
    ('n7', 'narrator', '[sad] But there was no room. It was full of spoon, and shoe, and corks.'),
    ('n8', 'narrator', '[softly] So they stood in the rain. Megh. Bruno. Kaalu. [sad] And Mithu, the smallest of all, shivering.'),
    ('n9', 'narrator', '[softly] Tiger looked at his treasure. Tiger looked at Mithu.'),
    ('t2c', 'tiger', '[softly] She looks just like me. [voice breaking] That first night.'),
    ('n10', 'narrator', '[excited] And then he began to shove! Out went the corks, the shoe, the watch, the spoon! And the rain washed them all down the lane.'),
    ('t3', 'tiger', '[shouting] Get in! Everybody, get in!'),
    ('n11', 'narrator', '[warmly] And they all squeezed in, wet and warm, in one big heap of cats.'),
    ('n12', 'narrator', '[softly] Late that night, the rain stopped.'),
    ('n12b', 'narrator', '[in awe] And right there, where all the treasure had been, hung the moon.'),
    ('t4', 'tiger', "[amazed] Oh! I couldn't see it before. [softly] My things were in the way."),
    ('t5', 'tiger', "[surprised] Whisker? I thought I'd feel all empty. But I feel all full."),
    ('w3', 'whisker', "[warmly] Me too. [chuckles] Mostly full of Bruno's elbow."),
    ('t6', 'tiger', "[whispers] Do you have something you love so much, you're scared to lose it? [softly] I do. She's asleep on my tail."),
    ('w4', 'whisker', '[softly] Keep the things you love, little one. And always keep a bit of room, so somebody can come and sit beside you.'),
])


# ---------------------------------------------------------------- hooks (this episode only)
_orig_draw_set = eng.draw_set


def _draw_set(ctx, ep, s, tl, tg):
    if callable(s.set):
        kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items() if k not in ('tod', 'rain', 'dim')}
        s.set(ctx, ep, s, tl, tg, **kw)
    else:
        _orig_draw_set(ctx, ep, s, tl, tg)


eng.draw_set = _draw_set

_orig_tail = art._tail
KINK = dict(at=0.6, ang=1.05, on=True, hide=False)


def _bez(p, u):
    a = [(lerp(p[i][0], p[i + 1][0], u), lerp(p[i][1], p[i + 1][1], u)) for i in range(3)]
    b = [(lerp(a[i][0], a[i + 1][0], u), lerp(a[i][1], a[i + 1][1], u)) for i in range(2)]
    return lerp(b[0][0], b[1][0], u), lerp(b[0][1], b[1][1], u)


def kink_pts(pts, at=None, ang=None):
    """Polyline for a tail that runs along the bezier, then breaks sharply (the old injury)."""
    at = KINK['at'] if at is None else at
    ang = KINK['ang'] if ang is None else ang
    n = 12
    line = [_bez(pts, at * i / n) for i in range(n + 1)]
    kx, ky = line[-1]
    px, py = line[-2]
    ex, ey = pts[3]
    L = math.hypot(ex - kx, ey - ky) * 0.95 + 1e-6
    a = math.atan2(ky - py, kx - px) + ang
    return line + [(kx + math.cos(a) * L, ky + math.sin(a) * L)]


def _tail(ctx, P, pts, width, s):
    if P is not TIGER or len(pts) != 4 or not KINK['on']:
        return _orig_tail(ctx, P, pts, width, s)
    if KINK['hide']:
        return
    _draw_kinked(ctx, P, kink_pts(pts), width, s)


def _draw_kinked(ctx, P, line, width, s):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_MITER)
    for col, w, dash in ((P['line'], width + 8 * s, None), (P['body'], width, None), (P['stripe'], width * 0.9, [10 * s, 18 * s])):
        ctx.move_to(*line[0])
        for p in line[1:]:
            ctx.line_to(*p)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.set_dash(dash or [])
        ctx.stroke()
    ctx.set_dash([])
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)


art._tail = _tail


_orig_text_block = eng.text_block


def _text_block(ctx, text, font, size, y, color, alpha=1.0, **kw):
    if size == 116 and text == 'Does Not Hoard':      # keep the big title line on one line so the subtitle clears it
        size = 100
    return _orig_text_block(ctx, text, font, size, y, color, alpha, **kw)


eng.text_block = _text_block


# ---------------------------------------------------------------- helpers
def shot_named(name):
    return next(s for s in EP.shots if s.name == name)


def wt(shot, line, word=None, off=0.0):
    """Local time in `shot` when `word` of `line` is spoken (estimated from its position in the text)."""
    s = shot_named(shot)
    st = dict(s.line_at)[line]
    l = EP.L[line]
    k = l['text'].index(word) / len(l['text']) if word else 0
    return st + l['dur'] * k + off


def seg(tl, a, b):
    return smooth((tl - a) / max(b - a, 1e-6))


def ds(y):
    return depth_scale(y)


# ---------------------------------------------------------------- trinkets
def cork(ctx):
    ctx.rectangle(-17, -9, 34, 18)
    fill_stroke(ctx, '#c9995f', 2.2)
    ellipse(ctx, 17, 0, 5, 9)
    fill_stroke(ctx, '#e0b982', 2.0)
    setc(ctx, '#96683a', 0.7)
    for dx, dy in ((-9, -3), (-2, 4), (6, -4), (-12, 5)):
        ellipse(ctx, dx, dy, 2, 1.4)
        ctx.fill()


def spoon(ctx):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for col, w in ((LINE, 10), ('#cfd6dd', 6)):
        ctx.move_to(-44, 6)
        ctx.line_to(-8, -2)
        ctx.line_to(14, -20)        # the bend
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    ctx.save()
    ctx.translate(26, -29)
    ctx.rotate(-0.7)
    ellipse(ctx, 0, 0, 17, 11.5)
    ctx.restore()
    ctx.set_source(lin_grad(10, -42, 40, -18, [(0, hexc('#ffffff')), (0.5, hexc('#c2cad2')), (1, hexc('#8b949e'))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(2.4)
    ctx.stroke()
    setc(ctx, (1, 1, 1, 0.8))
    ellipse(ctx, 22, -33, 5, 2.5)
    ctx.fill()


def shoe(ctx):
    ctx.move_to(-26, 8)
    ctx.line_to(-26, -14)
    ctx.curve_to(-22, -24, -8, -24, -6, -12)
    ctx.curve_to(4, -8, 26, -8, 28, 2)
    ctx.curve_to(29, 8, 24, 9, 20, 9)
    ctx.close_path()
    fill_stroke(ctx, '#ef6f9a', 2.4)
    ctx.move_to(-24, -12)
    ctx.curve_to(-14, -4, -6, -6, -6, -12)
    setc(ctx, '#ffd0de')
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.rectangle(-27, 7, 56, 5)
    fill_stroke(ctx, '#fff3f6', 1.8)
    ctx.arc(8, -5, 3, 0, 6.3)
    fill_stroke(ctx, '#ffe07a', 1.4)


def beads(ctx):
    cols = ['#e2463c', '#f0c23a', '#3fa7d6', '#5ec26a', '#b05cd6', '#f08a3c', '#e2463c', '#3fa7d6']
    pts = [(-34 + i * 9.6, 8 * math.sin(i * 0.9) - 2) for i in range(8)]
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    setc(ctx, LINE)
    ctx.set_line_width(1.6)
    ctx.stroke()
    for (px, py), c in zip(pts, cols):
        ctx.arc(px, py, 5.6, 0, 6.3)
        ctx.set_source(rad_grad(px - 2, py - 2, 0.5, 6, [(0, mix(c, '#ffffff', 0.6)), (1, hexc(c))]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(1.5)
        ctx.stroke()


def watch(ctx):
    ctx.rectangle(-42, -7, 84, 14)
    fill_stroke(ctx, '#6b4630', 2.2)
    for dx in (-34, -28, 28, 34):
        ctx.arc(dx, 0, 1.3, 0, 6.3)
        setc(ctx, '#2a1a12')
        ctx.fill()
    ctx.arc(0, 0, 17, 0, 6.3)
    fill_stroke(ctx, '#d9b65a', 2.4)
    ctx.arc(0, 0, 12.5, 0, 6.3)
    fill_stroke(ctx, '#fbf5e4', 1.6)
    setc(ctx, LINE)
    ctx.set_line_width(2)
    ctx.move_to(0, 0); ctx.line_to(0, -9)
    ctx.move_to(0, 0); ctx.line_to(6, 3)
    ctx.stroke()


def bfeather(ctx):
    ctx.move_to(-36, 8)
    ctx.curve_to(-20, -18, 16, -22, 38, -10)
    ctx.curve_to(18, 6, -14, 12, -36, 8)
    ctx.close_path()
    ctx.set_source(lin_grad(-36, 0, 38, 0, [(0, hexc('#2c62c8')), (0.6, hexc('#4f9bea')), (1, hexc('#9fd4ff'))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.move_to(-44, 12)
    ctx.curve_to(-14, 2, 12, -8, 36, -10)
    setc(ctx, '#e8f4ff')
    ctx.set_line_width(2)
    ctx.stroke()
    setc(ctx, '#1f4aa0', 0.7)
    ctx.set_line_width(1.3)
    for k in range(5):
        x0 = -24 + k * 12
        ctx.move_to(x0, 4 - k * 2.6)
        ctx.line_to(x0 + 5, -8 - k * 1.6)
        ctx.stroke()


KINDS = dict(cork=cork, spoon=spoon, shoe=shoe, beads=beads, watch=watch, feather=bfeather,
             ribbon=lambda ctx: g11.ribbon(ctx, 0, 6, 0.75),
             cap=lambda ctx: g11.cap(ctx, 0, 10, 1.0, spark=0),
             marble=lambda ctx: g11.marble(ctx, 0, 12, 1.0),
             button=lambda ctx: g11.button(ctx, 0, 6, 1.2),
             bell=lambda ctx: g11.bell(ctx, 0, 12, 1.0))


def item(ctx, kind, x, y, s=1.0, rot=0.0, a=1.0):
    if a <= 0.01 or s <= 0.01:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    if a < 1:
        ctx.push_group()
    KINDS[kind](ctx)
    if a < 1:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)
    ctx.restore()


def trinket(ctx, x, y, s=1.0, t=0.0, kind='cork', rot=0.0, pop=1.0, spark=0.0, a=1.0):
    """One trinket lying on the ground. pop 0..1 = appear animation; spark = sparkle strength."""
    k = pop
    sc = s * (0 if k <= 0 else (1.25 * seg(k, 0, 0.6) - 0.25 * seg(k, 0.6, 1.0)))
    if sc <= 0.01:
        return
    setc(ctx, (0.1, 0.06, 0.04, 0.22 * a))
    ellipse(ctx, x, y + 10 * sc, 34 * sc, 8 * sc)
    ctx.fill()
    item(ctx, kind, x, y - 6 * sc, sc, rot, a)
    if spark > 0:
        tw = 0.5 + 0.5 * math.sin(t * 5 + x)
        g11.sparkle(ctx, x + 22 * sc, y - 30 * sc, 14 * sc * (0.6 + 0.6 * tw), spark * a)
        g11.sparkle(ctx, x - 26 * sc, y - 14 * sc, 9 * sc * (1.2 - 0.6 * tw), spark * 0.8 * a)


# ---------------------------------------------------------------- the drum and its hoard
R0 = 250
D = (330, 1730)                       # ground under the drum's mouth
MC = (D[0], D[1] - R0, R0 - 22)       # mouth clip circle
FLOOR = D[1] - 26
_rnd = random.Random(2929)
_POOL = ['cork'] * 9 + ['marble'] * 5 + ['button'] * 5 + ['ribbon'] * 3 + ['feather'] * 3 + ['beads'] * 4 + ['bell'] * 3 + \
        ['cap'] * 3 + ['shoe'] * 2 + ['watch'] * 2 + ['spoon'] * 2
HOARD = []
for _i in range(120):
    _u = _rnd.uniform(-1, 1)
    _lv = _rnd.random() ** 0.75
    HOARD.append(dict(u=_u, lv=_lv, kind=_rnd.choice(_POOL), rot=_rnd.uniform(-0.9, 0.9), sc=_rnd.uniform(0.95, 1.25)))
# the named treasures sit near the top front so they read
HOARD += [dict(u=-0.42, lv=0.93, kind='spoon', rot=-0.2, sc=1.7), dict(u=0.36, lv=0.9, kind='shoe', rot=0.15, sc=1.6),
          dict(u=0.02, lv=0.97, kind='watch', rot=-0.1, sc=1.45), dict(u=-0.05, lv=0.72, kind='beads', rot=0.1, sc=1.6),
          dict(u=0.6, lv=0.62, kind='cork', rot=0.5, sc=1.5), dict(u=-0.66, lv=0.6, kind='cork', rot=-0.4, sc=1.5),
          dict(u=0.25, lv=0.5, kind='cap', rot=0.0, sc=1.4), dict(u=-0.3, lv=0.4, kind='feather', rot=0.2, sc=1.4),
          dict(u=0.0, lv=0.05, kind='cap', rot=0.0, sc=1.5)]
HTOT = 318


def _top(u, amt):
    return FLOOR - amt * HTOT * (1 - 0.42 * u * u) - 8


def hoard(ctx, x, y, s=1.0, t=0.0, amt=1.0, shake=0.0, glint=1.0):
    """The pile inside the drum, clipped to the mouth. amt 0..1 = how full."""
    if amt <= 0.004:
        return
    ctx.save()
    ctx.arc(*MC, 0, 6.3)
    ctx.clip()
    jx = math.sin(t * 43) * 4 * shake
    ctx.translate(jx, 0)
    # dark mass under the things
    ctx.move_to(D[0] - R0, FLOOR + 40)
    for k in range(21):
        u = -1 + k / 10
        ctx.line_to(D[0] + u * R0 * 0.98, _top(u, amt) + 14)
    ctx.line_to(D[0] + R0, FLOOR + 40)
    ctx.close_path()
    ctx.set_source(lin_grad(0, FLOOR - HTOT, 0, FLOOR, [(0, hexc('#4a3a36')), (1, hexc('#231b1e'))]))
    ctx.fill()
    vis = [h for h in HOARD if h['lv'] <= amt + 0.02]
    for h in sorted(vis, key=lambda h: h['lv'], reverse=True):
        yy = FLOOR - h['lv'] * HTOT * (1 - 0.42 * h['u'] ** 2) + 4
        half = math.sqrt(max(R0 * R0 - (R0 - (D[1] - yy)) ** 2, 0))     # chord half-width at this height
        xx = D[0] + h['u'] * min(half * 0.93, R0 * 0.9)
        setc(ctx, (0.08, 0.05, 0.05, 0.25))
        ellipse(ctx, xx + 3, yy + 9, 26 * h['sc'], 8 * h['sc'])
        ctx.fill()
        item(ctx, h['kind'], xx, yy, h['sc'], h['rot'])
    if glint > 0:
        for i, h in enumerate(vis[::9]):
            tw = max(0.0, math.sin(t * 2.2 + i * 1.7)) ** 3
            yy = FLOOR - h['lv'] * HTOT * (1 - 0.42 * h['u'] ** 2)
            g11.sparkle(ctx, D[0] + h['u'] * R0 * 0.8, yy - 12, 16 * tw, tw * glint)
    ctx.restore()


def cast_prop(ctx, x, y, s=1.0, t=0.0, items=(), tl=0.0, d=1.0):
    """Actors drawn from a prop layer; each visible during [a, b) and optionally clipped to the drum mouth."""
    for it in items:
        a = it['a']() if callable(it.get('a')) else it.get('a', -1)
        b = it['b']() if callable(it.get('b')) else it.get('b', 1e9)
        if not (a <= tl < b):
            continue
        act = it['mk']() if callable(it['mk']) else it['mk']
        ctx.save()
        if it.get('clip'):
            ctx.arc(*MC, 0, 6.3)
            ctx.clip()
        act.draw(ctx, tl, t, d, EP)
        ctx.restore()


def cardboard(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    poly(ctx, [(-190, -34), (150, -44), (200, 22), (-160, 34)])
    fill_stroke(ctx, '#b98d5c', 4)
    setc(ctx, '#8f6a40')
    ctx.set_line_width(2.5)
    for k in range(7):
        xx = -150 + k * 50
        ctx.move_to(xx, -36 + k * -1)
        ctx.line_to(xx + 22, 28)
    ctx.stroke()
    poly(ctx, [(150, -44), (236, -70), (270, -12), (200, 22)])
    fill_stroke(ctx, '#a67c4e', 4)
    ctx.restore()


def sparrow(ctx, x, y, s=1.0, t=0.0, hop=1.0, face=-1):
    yy = y - abs(math.sin(t * 9)) * 26 * s * hop
    ctx.save()
    ctx.translate(x, yy)
    ctx.scale(face * s, s)
    setc(ctx, (0, 0, 0, 0.18))
    ellipse(ctx, 0, (y - yy) / s + 2, 20, 5)
    ctx.fill()
    ellipse(ctx, 0, -18, 20, 14)
    fill_stroke(ctx, '#9a6a44', 2.4)
    ellipse(ctx, 4, -14, 12, 8)
    setc(ctx, '#e9d8c0')
    ctx.fill()
    ctx.arc(16, -30, 10, 0, 6.3)
    fill_stroke(ctx, '#7a4e30', 2.2)
    poly(ctx, [(24, -32), (35, -29), (24, -26)])
    fill_stroke(ctx, '#e8b23a', 1.4)
    ctx.arc(19, -32, 1.8, 0, 6.3)
    setc(ctx, LINE)
    ctx.fill()
    fl = math.sin(t * 30) * 0.5 * hop
    ctx.save()
    ctx.translate(-4, -22)
    ctx.rotate(-0.3 + fl)
    poly(ctx, [(0, 0), (-26, -6), (-18, 8)])
    fill_stroke(ctx, '#6a432a', 2)
    ctx.restore()
    ctx.move_to(-2, -5); ctx.line_to(-2, 2)
    ctx.move_to(6, -5); ctx.line_to(6, 2)
    setc(ctx, LINE)
    ctx.set_line_width(1.8)
    ctx.stroke()
    ctx.restore()


GUT_Y = 1872


def gutter(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Rainwater running along the front of the frame, left to right."""
    if a <= 0.01:
        return
    ctx.save()
    ctx.move_to(-100, GUT_Y - 26)
    for k in range(13):
        xx = -100 + k * 110
        ctx.line_to(xx, GUT_Y - 26 + math.sin(xx * 0.013 + t * 2.4) * 5)
    ctx.line_to(1220, GUT_Y + 90)
    ctx.line_to(-100, GUT_Y + 90)
    ctx.close_path()
    ctx.set_source(lin_grad(0, GUT_Y - 30, 0, GUT_Y + 90, [(0, (0.55, 0.66, 0.9, 0.5 * a)), (1, (0.25, 0.32, 0.6, 0.7 * a))]))
    ctx.fill()
    rnd = random.Random(4)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for _ in range(38):
        x0 = (rnd.uniform(0, 1300) + t * rnd.uniform(240, 330)) % 1300 - 110
        yy = GUT_Y + rnd.uniform(-16, 70)
        L = rnd.uniform(26, 80)
        ctx.move_to(x0, yy)
        ctx.curve_to(x0 + L * 0.3, yy - 4, x0 + L * 0.7, yy + 4, x0 + L, yy)
        setc(ctx, (0.9, 0.95, 1.0, rnd.uniform(0.25, 0.6) * a))
        ctx.set_line_width(rnd.uniform(2, 4))
        ctx.stroke()
    ctx.restore()


def fling(ctx, x, y, s=1.0, t=0.0, tl=0.0, d=1.0, items=()):
    """Trinkets shoved out of the drum: an arc to the gutter, then carried off to the right by the water.
    items: (kind, t0 or callable, x0, y0, x_land, scale)."""
    for i, (kind, t0, x0, y0, xl, sc) in enumerate(items):
        t0 = t0() if callable(t0) else t0
        dt = tl - t0
        if dt < 0:
            continue
        T1 = 0.62
        if dt < T1:
            k = dt / T1
            px = lerp(x0, xl, k)
            py = lerp(y0, GUT_Y, k * k) - math.sin(k * math.pi) * 150
            rot = k * 5 * (1 if i % 2 else -1)
            item(ctx, kind, px, py, sc, rot)
        else:
            w = dt - T1
            px = xl + w * 270
            if px > 1260:
                continue
            py = GUT_Y + 4 + math.sin(t * 5 + i) * 5
            if w < 0.45:                       # splash ring
                setc(ctx, (0.92, 0.96, 1.0, 0.75 * (1 - w / 0.45)))
                ctx.set_line_width(3)
                ellipse(ctx, xl + w * 120, GUT_Y + 6, 20 + w * 110, 6 + w * 26)
                ctx.stroke()
            item(ctx, kind, px, py, sc, 0.5 * math.sin(t * 3 + i) + i)
            setc(ctx, (0.75, 0.84, 1.0, 0.55))            # water lapping over it
            ellipse(ctx, px, py + 12 * sc, 34 * sc, 7 * sc)
            ctx.fill()


def moonlight(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Cool moonlight falling into the drum mouth (front view)."""
    if a <= 0.01:
        return
    ctx.save()
    ctx.arc(*MC, 0, 6.3)
    ctx.clip()
    ctx.set_source(rad_grad(MC[0] + 40, MC[1] - 60, 20, R0 * 1.25, [(0, (0.8, 0.88, 1.0, 0.42 * a)), (0.6, (0.6, 0.72, 1.0, 0.16 * a)),
                                                                  (1, (0.5, 0.6, 1.0, 0))]))
    ctx.paint()
    ctx.restore()


def tailflag(ctx, x, y, s=1.0, t=0.0, hide=1):
    KINK['hide'] = bool(hide)


def tailrest(ctx, x, y, s=1.0, t=0.0, ms=0.39):
    """Tiger's long bent tail lying on the drum floor with Mithu asleep, chin on it. (x, y) = Tiger's sit spot, s = his scale."""
    mx, my = x + 139, y + 2
    art.cat_curl(ctx, MITHU, mx, my, ms, t + 2.1, eye_open=0.0, smile=1.0, head_lift=-0.12)
    sw = math.sin(t * 1.1) * 3
    pts = [(x + 50 * s, y - 14 * s), (x + 150 * s, y + 4 * s), (x + 330 * s, y - 2 * s), (x + 450 * s, y - 16 * s + sw)]
    _draw_kinked(ctx, TIGER, kink_pts(pts, at=0.74, ang=-1.2), 24 * s, s)
    ctx.save()                                   # Mithu's head again, over the tail
    hx, hy = mx - 112 * ms, my - 92 * ms + 0.12 * 40 * ms
    ctx.move_to(hx - 90 * ms, hy - 110 * ms)
    ctx.line_to(hx + 90 * ms, hy - 110 * ms)
    ctx.line_to(hx + 90 * ms, hy + 44 * ms)
    ctx.line_to(hx - 90 * ms, hy + 44 * ms)
    ctx.close_path()
    ctx.clip()
    art.cat_curl(ctx, MITHU, mx, my, ms, t + 2.1, eye_open=0.0, smile=1.0, head_lift=-0.12)
    ctx.restore()


PROPS.update(tailflag=tailflag, tailrest=tailrest, trinket=trinket, hoard=hoard, cast29=cast_prop, cardboard=cardboard, sparrow=sparrow, gutter=gutter,
             fling=fling, moonlight=moonlight)


# ---------------------------------------------------------------- inside the drum, looking out (set function)
PC, PR = (540, 900), 440
MOON = (592, 640)


def cat_back(ctx, P, x, y, s, t=0.0, lift=0.0, tilt=0.0, stripes=False, patch=None, notch=False):
    """A cat seen from behind, sitting, rim-lit by the moon. (x, y) = centre of the base of the neck."""
    dark = '#0a0f22'
    body = mix(P['body'], dark, 0.56)
    rim = mix(P['light'], '#dfeaff', 0.55)
    br = 1 + 0.012 * math.sin(t * 1.5 + x)
    # back / shoulders, running off the bottom of the frame
    ctx.move_to(x - 150 * s, y + 620 * s)
    ctx.curve_to(x - 170 * s, y + 200 * s, x - 120 * s, y + 10 * s * br, x - 40 * s, y - 20 * s)
    ctx.line_to(x + 40 * s, y - 20 * s)
    ctx.curve_to(x + 120 * s, y + 10 * s * br, x + 170 * s, y + 200 * s, x + 150 * s, y + 620 * s)
    ctx.close_path()
    setc(ctx, body)
    ctx.fill_preserve()
    setc(ctx, dark)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    ctx.move_to(x + 44 * s, y - 16 * s)
    ctx.curve_to(x + 112 * s, y + 14 * s, x + 150 * s, y + 130 * s, x + 156 * s, y + 300 * s)
    setc(ctx, rim, 0.55)
    ctx.set_line_width(5 * s)
    ctx.stroke()
    # head
    hx, hy = x, y - 62 * s - lift * 14 * s
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(tilt)
    for side in (-1, 1):
        ctx.move_to(side * 76 * s, -14 * s)
        ctx.curve_to(side * 80 * s, -70 * s, side * 70 * s, -100 * s, side * 66 * s, -112 * s)
        ctx.curve_to(side * 46 * s, -92 * s, side * 26 * s, -74 * s, side * 14 * s, -58 * s)
        ctx.close_path()
        setc(ctx, body)
        ctx.fill_preserve()
        setc(ctx, dark)
        ctx.set_line_width(4 * s)
        ctx.stroke()
        if notch and side == -1:
            poly(ctx, [(side * 74 * s, -86 * s), (side * 60 * s, -80 * s), (side * 72 * s, -70 * s)])
            setc(ctx, dark)
            ctx.fill()
    ellipse(ctx, 0, 0, 88 * s, 70 * s)
    setc(ctx, body)
    ctx.fill_preserve()
    setc(ctx, dark)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    if patch:
        ctx.save()
        ellipse(ctx, 0, 0, 86 * s, 68 * s)
        ctx.clip()
        setc(ctx, mix(patch, dark, 0.5))
        ellipse(ctx, -44 * s, -34 * s, 40 * s, 30 * s)
        ctx.fill()
        ctx.restore()
    if stripes:
        setc(ctx, mix(P['stripe'], dark, 0.45))
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_width(8 * s)
        for dx, ln in ((-20, 30), (0, 38), (20, 30)):
            ctx.move_to(dx * s, -62 * s)
            ctx.line_to(dx * 0.8 * s, (-62 + ln) * s)
            ctx.stroke()
    # moon rim light on the upper right of head and right ear
    ctx.arc(0, 0, 1, 0, 0)
    ctx.new_path()
    ctx.save()
    ctx.scale(88 * s, 70 * s)
    ctx.arc(0, 0, 0.96, -1.25, 0.35)
    ctx.restore()
    setc(ctx, rim, 0.8)
    ctx.set_line_width(5 * s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    ctx.move_to(66 * s, -106 * s)
    ctx.curve_to(72 * s, -84 * s, 78 * s, -60 * s, 77 * s, -30 * s)
    ctx.stroke()
    ctx.restore()


def pov(ctx, ep, s, tl, tg, cloud=0.0, moon=1.0, drops=1.0, tiger_lift=0.0, cats=True, wet=1.0):
    """From inside the drum: the round mouth frames the alley sky and the moon; the cats are heaped at the lip."""
    t = tg
    cx, cy = PC
    R = PR
    lit = moon * (1 - 0.8 * cloud)
    ctx.rectangle(-1500, -2500, 4000, 7000)
    setc(ctx, '#05070f')
    ctx.fill()
    # inner wall of the drum, lit near the mouth
    ctx.set_source(rad_grad(cx, cy, R, R * 2.5, [(0, mix('#16243c', '#4d77a6', lit)), (0.3, mix('#0e1728', '#22416a', lit)),
                                                 (1, hexc('#05070f'))]))
    ctx.arc(cx, cy, R * 2.6, 0, 6.3)
    ctx.fill()
    for k, wd in ((1.33, 12), (1.86, 18)):
        ctx.arc(cx, cy + (k - 1) * 60, R * k, 0, 6.3)
        setc(ctx, '#04060c', 0.75)
        ctx.set_line_width(wd)
        ctx.stroke()
        ctx.arc(cx, cy + (k - 1) * 60, R * k + wd * 0.8, 0.5, 2.4)
        setc(ctx, (0.6, 0.75, 1.0, 0.10 * lit))
        ctx.set_line_width(5)
        ctx.stroke()
    rnd = random.Random(11)
    for _ in range(46):
        a = rnd.uniform(0, 6.3)
        rr = R * rnd.uniform(1.05, 2.1)
        setc(ctx, '#7a4424', 0.22)
        ellipse(ctx, cx + math.cos(a) * rr, cy + math.sin(a) * rr, rnd.uniform(8, 30), rnd.uniform(5, 14))
        ctx.fill()
    # moonlight spilling on the drum floor
    ctx.set_source(rad_grad(cx + 20, cy + R + 190, 10, 520, [(0, (0.75, 0.85, 1.0, 0.30 * lit)), (1, (0.6, 0.7, 1.0, 0))]))
    ellipse(ctx, cx + 20, cy + R + 190, 520, 230)
    ctx.fill()

    # ---- the world outside, through the mouth
    ctx.save()
    ctx.arc(cx, cy, R, 0, 6.3)
    ctx.clip()
    ctx.set_source(lin_grad(0, cy - R, 0, cy + R * 0.7, [(0, hexc('#070d2b')), (0.5, mix('#131c44', '#22346e', lit)),
                                                         (1, mix('#2a2c55', '#5a5a96', lit))]))
    ctx.paint()
    rnd = random.Random(5)
    for _ in range(90):
        sx, sy = rnd.uniform(cx - R, cx + R), rnd.uniform(cy - R, cy + 150)
        tw = 0.6 + 0.4 * math.sin(t * rnd.uniform(1.5, 3.5) + rnd.random() * 9)
        setc(ctx, (1, 1, 0.92, rnd.uniform(0.35, 0.95) * tw * (1 - 0.9 * cloud)))
        r = rnd.choice((1.6, 2.0, 2.0, 2.8, 3.6))
        ellipse(ctx, sx, sy, r, r)
        ctx.fill()
    # the moon
    mx, my = MOON
    MR = 104
    if moon > 0.01:
        ctx.set_source(rad_grad(mx, my, MR * 0.7, MR * 4.4, [(0, (1, 0.98, 0.86, 0.50 * lit)), (0.35, (0.85, 0.9, 1.0, 0.18 * lit)),
                                                             (1, (0.7, 0.8, 1.0, 0))]))
        ctx.arc(mx, my, MR * 4.4, 0, 6.3)
        ctx.fill()
        ctx.arc(mx, my, MR, 0, 6.3)
        ctx.set_source(rad_grad(mx - 26, my - 30, 8, MR * 1.25, [(0, (1, 1, 0.97, moon)), (0.7, (1, 0.96, 0.82, moon)),
                                                               (1, (0.93, 0.86, 0.68, moon))]))
        ctx.fill()
        ctx.save()
        ctx.arc(mx, my, MR, 0, 6.3)
        ctx.clip()
        for dx, dy, r in ((-30, -34, 22), (28, -12, 15), (-8, 30, 26), (46, 38, 12), (-52, 16, 10), (10, -58, 9)):
            setc(ctx, (0.80, 0.74, 0.60, 0.26 * moon))
            ellipse(ctx, mx + dx, my + dy, r, r * 0.9)
            ctx.fill()
        ctx.restore()
    # rain clouds that break apart
    if cloud > 0.01:
        rnd = random.Random(8)
        for i in range(9):
            bx = cx - R + i * (2 * R / 8) + rnd.uniform(-40, 40)
            by = cy - R * 0.55 + rnd.uniform(-60, 300)
            dirx = -1 if bx < mx else 1
            ox = dirx * (1 - cloud) * 520 + t * 6
            al = min(1.0, cloud * 1.25)
            for j in range(6):
                ex_ = bx + ox + rnd.uniform(-120, 120)
                ey_ = by + rnd.uniform(-34, 34)
                rx_, ry_ = rnd.uniform(110, 190), rnd.uniform(46, 80)
                setc(ctx, mix('#161b36', '#3d4670', rnd.random() * 0.6), 0.86 * al)
                ellipse(ctx, ex_, ey_, rx_, ry_)
                ctx.fill()
                setc(ctx, (0.75, 0.82, 1.0, 0.10 * al * moon))
                ellipse(ctx, ex_, ey_ - ry_ * 0.45, rx_ * 0.8, ry_ * 0.3)
                ctx.fill()
    # the alley, in silhouette
    gy = cy + 210
    wallc = mix('#0b1026', '#1a2148', lit)
    poly(ctx, [(cx - R - 20, cy - 330), (cx - 230, cy - 60), (cx - 230, gy), (cx - R - 20, gy + 120)])
    setc(ctx, wallc)
    ctx.fill()
    poly(ctx, [(cx + R + 20, cy - 400), (cx + 250, cy - 90), (cx + 250, gy), (cx + R + 20, gy + 130)])
    ctx.fill()
    rnd = random.Random(3)
    xx = cx - 230
    while xx < cx + 250:                      # far rooftops
        w_, h_ = rnd.uniform(44, 96), rnd.uniform(40, 130)
        ctx.rectangle(xx, gy - h_, w_ + 2, h_ + 2)
        setc(ctx, mix('#0e1430', '#222a58', lit * rnd.uniform(0.5, 1)))
        ctx.fill()
        if rnd.random() < 0.55:
            ctx.rectangle(xx + w_ * 0.3, gy - h_ * 0.7, 10, 13)
            setc(ctx, (1, 0.78, 0.42, 0.85))
            ctx.fill()
        xx += w_
    for wx, wy in ((cx - 330, cy - 40), (cx + 345, cy - 110), (cx + 330, cy + 60)):
        ctx.rectangle(wx - 18, wy - 24, 36, 48)
        setc(ctx, (1, 0.76, 0.4, 0.8))
        ctx.fill()
        ctx.set_source(rad_grad(wx, wy, 4, 90, [(0, (1, 0.8, 0.45, 0.25)), (1, (1, 0.8, 0.45, 0))]))
        ctx.arc(wx, wy, 90, 0, 6.3)
        ctx.fill()
    for y0, sag in ((cy - 250, 70), (cy - 170, 46)):   # wires
        ctx.move_to(cx - R, y0)
        ctx.curve_to(cx - 150, y0 + sag, cx + 150, y0 + sag, cx + R, y0 - 30)
        setc(ctx, '#05070f', 0.8)
        ctx.set_line_width(3)
        ctx.stroke()
    # wet ground with the moon's reflection
    ctx.rectangle(cx - R, gy, 2 * R, R)
    ctx.set_source(lin_grad(0, gy, 0, cy + R, [(0, mix('#151a38', '#343c74', lit)), (1, hexc('#0b0e20'))]))
    ctx.fill()
    for k in range(9):
        yy = gy + 14 + k * 22
        wob = math.sin(t * 2.0 + k * 1.3) * (6 + k * 2)
        setc(ctx, (1, 0.97, 0.84, (0.5 - k * 0.045) * lit * wet))
        ellipse(ctx, mx + wob, yy, 54 - k * 3 + 10 * math.sin(t * 1.4 + k), 5.5)
        ctx.fill()
    ctx.restore()

    # the rim of the mouth
    ctx.arc(cx, cy, R, 0, 6.3)
    setc(ctx, '#04060c')
    ctx.set_line_width(34)
    ctx.stroke()
    ctx.arc(cx, cy, R, 0, 6.3)
    ctx.set_source(lin_grad(cx - R, cy + R, cx + R, cy - R, [(0, mix('#101c30', '#1d3c62', lit)), (0.5, mix('#1a3050', '#4f86b8', lit)),
                                                             (1, mix('#223d62', '#a9cff0', lit))]))
    ctx.set_line_width(24)
    ctx.stroke()
    ctx.arc(cx + R * 0.62, cy - R * 0.74, 50, 0, 6.3)       # the dent
    setc(ctx, '#0a1424', 0.6)
    ctx.fill()
    if drops > 0:                                           # last drops off the rim
        for k, (dx, ph) in enumerate(((-150, 0.0), (60, 0.45), (230, 0.8))):
            f = (t * 0.42 + ph) % 1
            ytop = cy - math.sqrt(R * R - dx * dx) + 14
            if f < 0.5:
                r = 3 + f * 12
                setc(ctx, (0.85, 0.92, 1.0, 0.85 * drops))
                ellipse(ctx, cx + dx, ytop + r * 0.7, r * 0.6, r * 0.9)
                ctx.fill()
            else:
                g = (f - 0.5) / 0.5
                setc(ctx, (0.85, 0.92, 1.0, 0.8 * drops * (1 - g * 0.6)))
                ellipse(ctx, cx + dx, ytop + 12 + g * g * 620, 5, 11)
                ctx.fill()
    if cats:
        base = cy + R - 40
        cat_back(ctx, BRUNO, cx - 330, base + 40, 1.25, t, notch=True)
        cat_back(ctx, KAALU, cx + 345, base + 70, 1.1, t)
        cat_back(ctx, MEGH, cx + 200, base - 30, 0.82, t, lift=0.3, notch=True)
        cat_back(ctx, WHISKER, cx + 80, base + 110, 1.2, t, lift=0.5, tilt=0.05, notch=True)
        # Tiger's kinked tail, curled up beside him
        tx, ty = cx - 150, base + 120
        pts = kink_pts([(tx - 60, ty + 260), (tx - 190, ty + 220), (tx - 215, ty + 110), (tx - 170, ty + 40)], at=0.66, ang=-1.15)
        for col, w in (('#05070f', 34), (mix(TIGER['body'], '#0a0f22', 0.56), 24)):
            ctx.move_to(*pts[0])
            for p in pts[1:]:
                ctx.line_to(*p)
            setc(ctx, col)
            ctx.set_line_width(w)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.set_line_join(cairo.LINE_JOIN_MITER)
            ctx.stroke()
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        cat_back(ctx, TIGER, tx, ty, 0.98, t, lift=tiger_lift, tilt=0.10 * tiger_lift, stripes=True)
        cat_back(ctx, MITHU, tx - 185, ty + 185, 0.66, t, tilt=0.32, patch=MITHU['patches'])


# ---------------------------------------------------------------- layout
NOPUD = dict(puddle_on=False)
SIDE_B = ('drum_side', D[0], D[1], 1.0, dict(part='back'))
SIDE_F = ('drum_side', D[0], D[1], 1.0, dict(part='front'))
TLD = dict(tl=lambda tl, d: tl, d=lambda tl, d: d)
CB = ('cardboard', 860, 1815, 0.8)
W_CB = (880, 1800)
T_OUT = (640, 1810)                 # Tiger sitting just outside the mouth
T_IN = (318, 1716)                  # Tiger at the lip, inside
IN_SC = 0.62
SEAT = dict(bruno=(205, 1652, 0.5), kaalu=(335, 1640, 0.5), megh=(448, 1662, 0.5), tiger=(300, 1716, 0.62),
            mithu=(215, 1722, 0.62), whisker=(432, 1722, 0.58))
OUT = dict(megh=(665, 1790), bruno=(800, 1846), kaalu=(945, 1786), mithu=(585, 1858))


def side(glow=0.35):
    return ('drum_side', D[0], D[1], 1.0, dict(part='back', glow=glow))


def pile(amt=1.0, **k):
    return ('hoard', 0, 0, 1, dict(amt=amt, **k))


def incast(*acts):
    return ('cast29', 0, 0, 1, dict(items=[a if isinstance(a, dict) else dict(mk=a, clip=True) for a in acts], **TLD))


def t_in(pose='sit', dx=0, dy=0, **k):
    return Actor('tiger', pose, at=(T_IN[0] + dx, T_IN[1] + dy), scale=IN_SC, **k)


def seat(char, pose='sit', dx=0, dy=0, **k):
    x, y, sc = SEAT[char]
    return Actor(char, pose, at=(x + dx, y + dy), scale=sc, **k)


def rain(amt=1.0):
    return ('rain', 0, 0, 1, dict(amt=amt))


def flash(*times):
    return g12.flash(*times)


W_CURL = lambda **k: Actor('whisker', 'curl', at=W_CB, **{**dict(eye=0.4, head_lift=0.5, smile=0.3), **k})

# ---------------------------------------------------------------- shots: how it began
DAY = dict(**NOPUD, tod='morning')
COLD = dict(**NOPUD, tod='dusk')
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.3, music='playful', **COLD, rays=0.3, cam=move((420, 1530, 1.45), (330, 1520, 1.9)), sfx=[(1.0, 'sparkle')],
        props_back=[side(0.7), pile(0.95, glint=1.0), incast(t_in('curl', dx=40, dy=6, eye=0.0, eye_open_r=0.9, look=(0.7, 0), head_lift=0.3))], props_front=[SIDE_F])
EP.shot('cold2', lines=['co2'], pre=0.2, post=0.3, **COLD, cam=move((305, 1630, 2.5), (300, 1625, 2.8)),
        props_back=[side(0.6), pile(0.95), incast(t_in('sit', dx=20, look=EYES, brows=0.8, smile=-0.6, eye=0.95))], props_front=[SIDE_F])
EP.shot('cliffhanger', lines=['co3'], pre=0.4, post=1.0, music='tension', **NOPUD, tod='night', wet=1.0, rain=True, cam=move((420, 1480, 1.35), (330, 1560, 1.8)),
        sfx=[(0.2, 'thunder'), (0.0, 'downpour9')], props_back=[side(0.45), pile(0.95, glint=0.4), incast(t_in('sit', dx=20, look=ease_look((0.7, -0.6), (0.2, 0.3), 4, 5.5), brows=-0.7, eye=1))],
        props_front=[SIDE_F, ('gutter', 0, 0, 1), rain(0.8), flash(0.2)])
intro_slot(EP, **NOPUD)

EP.shot('title', dur=6.4, cam=move((540, 1080, 1.12), (540, 1230, 1.28)), music='intro', **DAY, rays=0.4,
        props_back=[side(0.6), CB], props_front=[SIDE_F],
        actors=[W_CURL(eye=0.3), Actor('tiger', 'sit', at=T_OUT, look=(0.3, -0.2), smile=0.4, tail=1)])

CAP0 = (455, 1836)
EP.shot('cap', lines=['n1'], pre=0.15, post=0.3, music='playful', **DAY, rays=0.4,
        cam=move((600, 1650, 1.7), (520, 1710, 2.4), 0.5, 4.5),
        props_back=[side(0.6), CB], sfx=[(1.4, 'bell')],
        props_front=[SIDE_F, ('cap', CAP0[0], CAP0[1], 1.5, dict(spark=1.0, glow=ease(0.3, 1.0, 1.0, 2.2)))],
        actors=[W_CURL(eye=0.3),
                Actor('tiger', 'walk', at=(1000, 1830), to=(590, 1830), move=(0.2, 1.6), then='sit', mood='alert',
                      look=(-0.8, 0.7), smile=ease(0, 1, 1.8, 2.6), tilt=ease(0, -0.12, 1.8, 2.6))])

# the collection: each thing pops up as it is named
ROW = [('feather', 'A blue', (335, 1800), 1.9, -0.2), ('cork', 'Three', (392, 1872), 1.5, 0.3), ('cork', 'Three', (450, 1846), 1.5, -0.5),
       ('cork', 'Three', (503, 1876), 1.5, 0.9), ('ribbon', 'A ribbon', (405, 1700), 1.9, 0.1), ('spoon', 'A bent', (745, 1862), 1.9, 0.0),
       ('shoe', "A doll", (835, 1775), 1.9, 0.0), ('watch', 'A watch', (748, 1695), 1.8, -0.15)]


def row_item(i):
    kind, word, (x, y), sc, rot = ROW[i]
    extra = 0.16 * (i - 1) if kind == 'cork' else 0
    t0 = lambda: wt('collect', 'n2', word, -0.1 + extra)
    return ('trinket', x, y, sc, dict(kind=kind, rot=rot, pop=lambda tl, d: (tl - t0()) / 0.45,
                                      spark=lambda tl, d: seg(tl, t0(), t0() + 0.3) * (1 - 0.6 * seg(tl, t0() + 0.8, t0() + 1.6))))


def collect_look(tl, d):
    cur = (0.0, 0.6)
    for i, (kind, word, (x, y), sc, rot) in enumerate(ROW):
        if tl >= wt('collect', 'n2', word, -0.1):
            cur = (max(-1, min(1, (x - 585) / 260)), 0.75 if y > 1760 else 0.45)
    return cur


EP.shot('collect', lines=['n2'], pre=0.15, post=0.5, **DAY, props=False, rays=0.3,
        cam=move((575, 1640, 1.55), (575, 1655, 1.7)),
        sfx=[(0.5, 'tap'), (1.9, 'tap'), (2.2, 'tap'), (2.5, 'tap'), (3.4, 'tap'), (4.4, 'tap'), (5.4, 'tap'), (6.4, 'bell')],
        props_back=[row_item(4), row_item(7), row_item(6)],
        props_front=[row_item(0), row_item(1), row_item(2), row_item(3), row_item(5),
                     ('cap', 585, 1880, 1.5, dict(spark=0.6))],
        actors=[Actor('tiger', 'sit', at=(585, 1790), scale=1.25, look=collect_look, eye=1, mood='alert', smile=0.8,
                      tail=2)])

EP.shot('fill', lines=['n3'], pre=0.15, post=0.5, **DAY, rays=0.4, cam=move((420, 1560, 1.5), (380, 1520, 1.85)),
        sfx=[(0.6, 'tap'), (1.5, 'tap'), (2.3, 'tap'), (3.2, 'thud'), (4.0, 'tap'), (4.8, 'tap'), (5.6, 'thud')],
        props_back=[side(0.7), pile(lambda tl, d: 0.06 + 0.88 * seg(tl, 0.4, d - 1.3)), CB],
        props_front=[SIDE_F],
        actors=[Actor('tiger', 'sit', at=(655, 1800), look=(-0.8, -0.2), smile=1, eye=1, tail=1,
                      head_dy=lambda tl, d: -5 * abs(math.sin(tl * 3.2)))])

# ---------------------------------------------------------------- shots: guarding
EVE = dict(**NOPUD, tod='sunset')
MX0, MX1 = 1180, -140
m_x = lambda tl, d: lerp(MX0, MX1, (tl - 2.6) / 3.2)
EP.shot('stopped', lines=['n4'], pre=0.4, post=0.4, music='calm', **EVE, rays=0.5,
        cam=move((540, 1330, 1.15), (500, 1420, 1.35)), sfx=[(2.7, 'footsteps')],
        props_back=[('sparrow', lambda tl, d: m_x(tl, d) - 150, 1500, 1.1, dict(show=lambda tl, d: tl > 2.3)),
                    side(0.6), pile(0.95), incast(t_in('sit', look=lambda tl, d: (lerp(-0.6, 0.9, seg(tl, 2.6, 3.4)) - 1.5 * seg(tl, 4.6, 5.6) * 0 ,
                                                                             lerp(-0.8, -0.5, seg(tl, 2.6, 3.4))),
                                                       brows=-0.4, eye=0.85, head_dy=ease(0, 6, 4.5, 6))), CB],
        props_front=[SIDE_F],
        actors=[Actor('mithu', 'run', at=(MX0, 1510), to=(MX1, 1510), move=(2.6, 5.8), then=None),
                W_CURL(eye=0.35)])

EP.shot('one_eye', lines=['n4b'], pre=0.15, post=0.6, **NOPUD, tod='night', rain=False, glow=0.6,
        cam=move((340, 1560, 2.0), (322, 1672, 3.7), 0.2, 2.6), sfx=[(0.2, 'crow')],
        props_back=[side(0.5), pile(0.95, glint=0.5),
                    incast(t_in('curl', dx=40, dy=6, eye=0.0, eye_open_r=lambda tl, d: 0.0 if tl < 1.6 else 0.95,
                                look=lambda tl, d: (math.sin(tl * 2.4) * 0.8, 0.0), blink=False))],
        props_front=[SIDE_F])

DUSK = dict(**NOPUD, tod='dusk')
MEGH_AT = (760, 1470)
EP.shot('samosa', lines=['m1'], pre=0.15, post=0.3, music='playful', **DUSK, rays=0.4,
        cam=move((700, 1400, 1.5), (740, 1380, 1.9)), sfx=[(0.1, 'meow')],
        props_back=[side(0.6), pile(0.95), incast(t_in('curl', dx=40, dy=6, eye=0.8, head_lift=0.5, look=(0.8, -0.4))), CB],
        props_front=[SIDE_F],
        actors=[Actor('megh', 'walk', at=(1010, 1440), to=MEGH_AT, move=(0, 0.9), then='sit', look=(-0.7, 0.3), smile=1,
                      mood='alert', tail=1, head_dy=lambda tl, d: -6 * abs(math.sin(tl * 5)) * seg(tl, 1.0, 1.3)),
                W_CURL(eye=0.4)])
TCAM = (300, 1650, 2.9)
EP.shot('guarding', lines=['t1'], pre=0.15, post=0.4, music='sad', **DUSK,
        cam=move(TCAM, (296, 1655, 3.1)),
        props_back=[side(0.6), pile(0.95), incast(t_in('curl', dx=40, dy=6, eye=0.8, head_lift=0.6, look=(0.8, -0.3)))],
        props_front=[SIDE_F])
WCAM = (835, 1700, 2.5)
EP.shot('tired', lines=['w1'], pre=0.4, post=0.4, music='calm', **DUSK, rays=0.3,
        cam=move(WCAM, (825, 1700, 2.75)),
        props_back=[side(0.6), pile(0.95), CB], props_front=[SIDE_F],
        actors=[W_CURL(eye=0.55, head_lift=0.8, look=(-0.8, 0.0))])
IN_DRUM = lambda k0, k1: move((305, 1630, k0), (300, 1625, k1))
EP.shot('never_had', lines=['t2'], pre=0.2, post=0.4, **DUSK, cam=IN_DRUM(2.6, 2.9),
        props_back=[side(0.6), pile(0.95), incast(t_in('sit', dx=20, look=ease_look((0.8, -0.1), (0, 0.7), 2, 3.5), brows=-0.8, smile=-1.2, eye=0.85))], props_front=[SIDE_F])
EP.shot('wet_fur', lines=['w2'], pre=0.3, post=0.4, **DUSK, rays=0.3, cam=move((835, 1700, 2.4), (825, 1700, 2.7)),
        props_back=[side(0.6), pile(0.95), CB], props_front=[SIDE_F], actors=[W_CURL(eye=0.6, eye_open_r=0.6, head_lift=0.8, look=(-0.8, 0.0))])
EP.shot('nobody', lines=['t2b'], pre=0.3, post=0.4, music='sad', **DUSK, cam=IN_DRUM(2.7, 3.1),
        props_back=[side(0.6), pile(0.95), incast(t_in('sit', dx=20, look=(0.1, 0.5), eye=0.9, **SAD))], props_front=[SIDE_F])
EP.shot('somebody', lines=['w2b'], pre=0.3, post=0.7, music='home', **DUSK, rays=0.3, cam=move((835, 1700, 2.5), (825, 1700, 2.8)),
        props_back=[side(0.6), pile(0.95), CB], props_front=[SIDE_F], actors=[W_CURL(eye=0.65, eye_open_r=0.65, head_lift=0.8, look=(-0.7, 0.0), smile=1)])

# ---------------------------------------------------------------- shots: the rain
NIGHT = dict(**NOPUD, tod='night', rain=True, wet=1.0)
WET = dict(fur_spiky=1.0)
W_STALL = Actor('whisker', 'sit', at=(905, 1405), look=(-0.7, 0.4), eye=0.5)


def run_to(char, t0, t1, src=(1250, 1800)):
    x, y = OUT[char]
    return Actor(char, 'run', at=(src[0], y), to=(x, y), move=(t0, t1), then='sit', look=(-0.8, -0.1), mood='alert', **WET)


RAIN_T = lambda: wt('rain', 'n6', 'Every', -0.2)
EP.shot('rain', lines=['n6'], pre=0.5, post=0.4, music='tension', fade=True, **NIGHT,
        cam=move((540, 1050, 1.0), (540, 1380, 1.2), 0.3, 5.0), sfx=[(0.3, 'thunder'), (0.0, 'downpour11'), (4.2, 'footsteps'), (5.4, 'footsteps')],
        props_back=[side(0.4), pile(0.95, glint=0.3), incast(t_in('curl', dx=40, dy=6, eye=0.9, head_lift=0.6, look=(0.8, -0.5))),
                    ('cast29', 0, 0, 1, dict(items=[
                        dict(mk=lambda: run_to('megh', RAIN_T(), RAIN_T() + 1.3)), dict(mk=lambda: run_to('kaalu', RAIN_T() + 0.3, RAIN_T() + 1.5)),
                        dict(mk=lambda: run_to('bruno', RAIN_T() + 0.6, RAIN_T() + 2.0)), dict(mk=lambda: run_to('mithu', RAIN_T() + 0.9, RAIN_T() + 2.6))], **TLD))],
        props_front=[SIDE_F, ('gutter', 0, 0, 1), rain(1.0), flash(0.3)],
        actors=[W_STALL])


def wet_cat(char, shiver=0.0, **k):
    x, y = OUT[char]
    sh = (lambda tl, d: V(shiver, tl, d) * math.sin(tl * 46) * 5)
    base = dict(look=(-0.8, -0.2), mood='alert', brows=-0.3, head_dx=sh, tilt=lambda tl, d: sh(tl, d) * 0.004, **WET)
    return Actor(char, 'sit', at=(x, y), **{**base, **k})


WETS = lambda sh=0.0: [wet_cat('kaalu'), wet_cat('megh'), wet_cat('bruno', brows=0.3), wet_cat('mithu', shiver=sh, brows=-0.7, eye=0.9)]
T_GUARD = lambda **k: incast(t_in('sit', dx=20, **{**dict(look=(0.8, 0.1), eye=1, brows=-0.3), **k}))
EP.shot('no_room', lines=['n7'], pre=0.15, post=0.4, **NIGHT, cam=move((400, 1560, 1.5), (330, 1500, 2.1)),
        sfx=[(0.0, 'downpour7'), (2.0, 'thunder')],
        props_back=[side(0.45), pile(0.95, glint=0.6), T_GUARD()],
        props_front=[SIDE_F, ('gutter', 0, 0, 1), rain(0.9), flash(2.0)], actors=WETS())


def cam_keys(keys):
    """keys: [(time_fn, (x, y, z))] -> FnCam easing between consecutive keys."""
    def fn(tl, d):
        ks = [(tf() if callable(tf) else tf, c) for tf, c in keys]
        cur = ks[0][1]
        for (ta, ca), (tb, cb) in zip(ks, ks[1:]):
            k = seg(tl, ta, tb)
            cur = tuple(lerp(ca[i], cb[i], k) for i in range(3))
            if tl < tb:
                break
        return cur
    return FnCam(fn)


def face_cam(char, z, dy=150):
    x, y = OUT[char]
    return (min(max(x, 540 / z + 4), 1080 - 540 / z - 4), y - dy * CAST[char]['size'], z)


EP.shot('standing', lines=['n8'], pre=0.15, post=0.5, **NIGHT, sfx=[(0.0, 'downpour10')],
        cam=cam_keys([(0.0, (700, 1640, 1.45)), (lambda: wt('standing', 'n8', 'Megh', -0.5), (700, 1640, 1.45)),
                      (lambda: wt('standing', 'n8', 'Megh', 0.2), face_cam('megh', 2.3)),
                      (lambda: wt('standing', 'n8', 'Bruno', -0.3), face_cam('megh', 2.3)),
                      (lambda: wt('standing', 'n8', 'Bruno', 0.25), face_cam('bruno', 2.3)),
                      (lambda: wt('standing', 'n8', 'Kaalu', -0.3), face_cam('bruno', 2.3)),
                      (lambda: wt('standing', 'n8', 'Kaalu', 0.25), face_cam('kaalu', 2.3)),
                      (lambda: wt('standing', 'n8', 'And Mithu', -0.2), face_cam('kaalu', 2.3)),
                      (lambda: wt('standing', 'n8', 'And Mithu', 0.7), face_cam('mithu', 2.9, dy=120))]),
        props_back=[side(0.45), pile(0.95, glint=0.3), T_GUARD()],
        props_front=[SIDE_F, ('gutter', 0, 0, 1), rain(0.9)], actors=WETS(1.0))

LOOK_T = lambda: wt('looked', 'n9', 'Tiger looked at Mithu', -0.25)
EP.shot('looked', lines=['n9', 't2c'], pre=0.2, gap=0.5, post=0.6, **NIGHT, sfx=[(0.0, 'downpour8')],
        cam=move((330, 1600, 2.5), (340, 1610, 2.9)),
        props_back=[side(0.45), pile(0.95, glint=0.8),
                    T_GUARD(look=lambda tl, d: (lerp(-0.7, 0.9, seg(tl, LOOK_T(), LOOK_T() + 0.5)), lerp(-0.8, 0.5, seg(tl, LOOK_T(), LOOK_T() + 0.5))),
                            brows=lambda tl, d: -0.3 - 0.5 * seg(tl, LOOK_T() + 0.6, LOOK_T() + 1.6),
                            tilt=lambda tl, d: lerp(-0.1, 0.08, seg(tl, LOOK_T(), LOOK_T() + 0.5)))],
        props_front=[SIDE_F, rain(0.7)], actors=WETS(1.0))

# the shove
SH0 = lambda: wt('shove', 'n10', 'began to shove', 0.2)
SH1 = lambda: wt('shove', 'n10', 'And the rain', 0.3)


def flung():
    out = []
    named = [('cork', 'the corks', 0.0), ('cork', 'the corks', 0.18), ('cork', 'the corks', 0.36), ('shoe', 'the shoe', 0.05),
             ('watch', 'the watch', 0.05), ('spoon', 'the spoon', 0.05)]
    rnd = random.Random(77)
    for kind, word, off in named:
        out.append((kind, (lambda word=word, off=off: wt('shove', 'n10', word, off)), rnd.uniform(380, 470), rnd.uniform(1560, 1640),
                    rnd.uniform(600, 900), 1.9))
    fill = ['marble', 'button', 'beads', 'ribbon', 'feather', 'bell', 'cap', 'cork', 'marble', 'beads', 'button', 'cork', 'feather',
            'ribbon', 'marble', 'cap', 'bell', 'button', 'cork', 'beads', 'cap', 'marble']
    for i, kind in enumerate(fill):
        fr = (i + 0.5) / len(fill)
        out.append((kind, (lambda fr=fr: lerp(SH0(), SH1() + 0.6, fr)), rnd.uniform(380, 470), rnd.uniform(1540, 1650),
                    rnd.uniform(560, 940), rnd.uniform(1.3, 1.7)))
    return out


EP.shot('shove', lines=['n10'], pre=0.2, post=0.5, music='triumph', **NIGHT,
        cam=move((480, 1560, 1.45), (560, 1500, 1.25), 1.0, 6.0),
        sfx=[(0.0, 'downpour12'), (1.6, 'thud'), (2.6, 'tap'), (3.0, 'splash'), (3.9, 'tap'), (4.3, 'splash'), (5.0, 'tap'), (5.6, 'splash'),
             (6.4, 'splash'), (7.4, 'whoosh')],
        props_back=[side(0.5), pile(lambda tl, d: 0.95 * (1 - seg(tl, SH0(), SH1() + 0.9)), shake=lambda tl, d: 1 if SH0() < tl < SH1() + 0.9 else 0),
                    incast(dict(mk=t_in('sit', dx=20, look=(-0.7, -0.6), brows=0.6, eye=1), clip=True, b=SH0),
                           dict(mk=Actor('tiger', 'walk', at=(T_IN[0] - 60, T_IN[1] + 2), scale=IN_SC, face=1, head_down=0.35, tail_up=0.9,
                                         eye=0.9), clip=True, a=SH0, b=lambda: SH1() + 1.0),
                           dict(mk=t_in('sit', dx=-20, look=(0.8, 0.2), eye=1, smile=0.4), clip=True, a=lambda: SH1() + 1.0))],
        props_front=[SIDE_F, ('gutter', 0, 0, 1), ('fling', 0, 0, 1, dict(items=flung(), **TLD)), rain(0.9)],
        actors=[wet_cat('kaalu', look=(-0.6, 0.5)), wet_cat('megh', look=(-0.3, 0.6)), wet_cat('bruno', look=(-0.5, 0.6), brows=-0.5),
                wet_cat('mithu', shiver=0.6, look=(0.2, 0.7), brows=-0.7)])

EP.shot('get_in', lines=['t3'], pre=0.5, post=0.5, **NIGHT, sfx=[(0.0, 'downpour5')],
        cam=cuts((0, (330, 1610, 2.3), (345, 1615, 2.5)), by_hand=True),
        props_back=[side(0.6), incast(t_in('sit', dx=-20, look=(0.8, 0.1), eye=1, smile=0.5, brows=-0.3,
                                           head_dx=lambda tl, d: 10 * seg(tl, 1.4, 1.7) * (1 - seg(tl, 1.9, 2.3)), tilt=0.08))],
        props_front=[SIDE_F, rain(0.6)], actors=WETS(0.8))

# the cats pile in
ORDER = ['mithu', 'megh', 'kaalu', 'bruno', 'whisker']
RANK = {'bruno': 0, 'kaalu': 1, 'megh': 2, 'tiger': 3, 'mithu': 4, 'whisker': 5}


def squeeze_items():
    items = [dict(mk=seat('tiger', look=(0.6, 0.2), eye=1, smile=0.8), clip=True, rank=3)]
    for i, ch in enumerate(ORDER):
        t0 = 0.3 + i * 0.75
        x, y, sc = SEAT[ch]
        src = OUT.get(ch, (1100, 1760))
        lip = (D[0] + 120, D[1] - 10)
        pose = 'walk' if ch == 'whisker' else 'run'
        lead = 1.5 if ch == 'whisker' else 0.6
        if ch == 'whisker':
            src = (1150, 1790)
        items.append(dict(mk=Actor(ch, 'sit', at=src, **WET, look=(-0.8, -0.1)), b=t0 - 0.001, rank=10) if ch != 'whisker' else
                     dict(mk=Actor(ch, 'walk', at=src), b=-5, rank=10))
        items.append(dict(mk=Actor(ch, pose, at=src, to=lip, move=(t0, t0 + lead), then=None, scale=0.62), a=t0, b=t0 + lead, rank=11))
        items.append(dict(mk=Actor(ch, 'sit', at=(lip[0], lip[1] - 26), to=(x, y), move=(t0 + lead, t0 + lead + 0.45), scale=sc,
                                   eye=0.5 if ch == 'whisker' else 0.9, smile=0.6, look=(0, 0.2)), a=t0 + lead, clip=True, rank=RANK[ch]))
    return sorted(items, key=lambda it: it['rank'])


EP.shot('squeeze', lines=['n11'], pre=0.2, post=0.7, music='home', **NIGHT, cam=move((520, 1560, 1.4), (360, 1540, 2.05), 1.5, 5.8),
        sfx=[(0.3, 'footsteps'), (1.8, 'footsteps'), (0.0, 'downpour8'), (4.6, 'purr4')],
        props_back=[side(ease(0.6, 0.85)), ('cast29', 0, 0, 1, dict(items=squeeze_items(), **TLD))],
        props_front=[SIDE_F, ('gutter', 0, 0, 1), rain(0.8)])

# ---------------------------------------------------------------- shots: the moon
LATE = dict(**NOPUD, tod='night', rain=False, wet=1.0)


def heap(tiger=None, mithu=None, whisker=None, awake=0.0):
    acts = [seat('bruno', eye=0.0, smile=0.3), seat('kaalu', eye=0.6 * awake, look=(-0.2, -0.6)),
            seat('megh', eye=0.7 * awake, look=(-0.4, -0.6), tilt=-0.1),
            tiger or seat('tiger', eye=0.9, look=(0.3, -0.8)),
            mithu or Actor('mithu', 'curl', at=(SEAT['mithu'][0] + 8, SEAT['mithu'][1] + 2), scale=0.6, smile=1),
            whisker or seat('whisker', eye=0.35, smile=0.6, look=(-0.5, -0.5))]
    return incast(*acts)


EP.shot('rain_stops', lines=['n12'], pre=0.6, post=0.5, music='wise', fade=True, **LATE, card='Late that night',
        cam=move((360, 1500, 1.7), (345, 1520, 2.0)), sfx=[(0.3, 'drips'), (2.2, 'drips')],
        props_back=[side(0.5), heap(tiger=seat('tiger', eye=ease(0.0, 0.9, 2.0, 3.2), look=(0.3, -0.8), head_dy=ease(8, 0, 2.0, 3.2))),
                    ('moonlight', 0, 0, 1, dict(a=ease(0, 0.6, 1.5, 4)))],
        props_front=[SIDE_F, ('rain', 0, 0, 1, dict(amt=ease(0.5, 0.0, 0, 2.6), show=lambda tl, d: tl < 2.6))])

MOON_T = lambda: wt('moon', 'n12b', 'hung', -1.6)
EP.shot('moon', lines=['n12b'], pre=0.15, post=1.0, music='reveal', set=pov, tod='night',
        cam=move((540, 960, 1.0), (548, 930, 1.1)), sfx=[(0.4, 'drips')],
        cloud=lambda tl, d: 1 - seg(tl, MOON_T() - 1.6, MOON_T() + 1.6),
        tiger_lift=lambda tl, d: seg(tl, MOON_T(), MOON_T() + 1.5))

TW = ((SEAT['tiger'][0] + SEAT['whisker'][0]) / 2, 1640)
EP.shot('in_the_way', lines=['t4'], pre=0.4, post=0.5, **LATE, cam=move((305, 1630, 2.9), (310, 1625, 3.2)),
        props_back=[side(0.5), heap(tiger=seat('tiger', eye=1, look=(0.4, -0.9), smile=0.5, brows=-0.4, tilt=0.06)),
                    ('moonlight', 0, 0, 1, dict(a=0.8))],
        props_front=[SIDE_F])
EP.shot('all_full', lines=['t5', 'w3'], pre=0.4, gap=0.4, post=0.7, **LATE,
        cam=move((TW[0], TW[1], 2.5), (TW[0] + 6, 1640, 2.75)),
        props_back=[side(0.55), heap(tiger=seat('tiger', eye=1, look=(0.9, 0.0), tilt=0.12, smile=ease(0, 1, 3.5, 5.5)),
                                     whisker=seat('whisker', eye=ease(0.5, 0.25, 4, 6.5), smile=0.8, look=(-0.8, 0.0))),
                    ('moonlight', 0, 0, 1, dict(a=0.8))],
        props_front=[SIDE_F])

# Mithu asleep on the bent tail
TT = (250, 1682)
EP.shot('bent_tail', lines=['t6'], pre=0.4, post=4.2, music='home', **LATE, sfx=[(0.5, 'purr7')],
        cam=move((350, 1655, 3.4), (345, 1630, 2.5), 3.0, 7.5),
        props_back=[side(0.6),
                    incast(seat('bruno', dx=-10, eye=0.0, smile=0.3), seat('kaalu', eye=0.0), seat('megh', dx=6, dy=-8, eye=0.0, tilt=-0.1),
                           seat('whisker', dx=52, dy=-16, eye=0.0, eye_open_r=0.4, smile=0.8)),
                    ('tailflag', 0, 0, 1, dict(hide=1)),
                    incast(Actor('tiger', 'sit', at=TT, scale=IN_SC, eye=1, look=lambda tl, d: (0, 0) if tl < 5.2 else (0.8, 0.8), smile=1, tilt=0.12,
                                 breathe=0.6)),
                    ('tailflag', 0, 0, 1, dict(hide=0)),
                    ('tailrest', TT[0], TT[1], IN_SC * 0.68),
                    ('moonlight', 0, 0, 1, dict(a=0.8)), ('purr', 395, 1640, 0.4, dict(a=ease(0, 0.8, 0.5, 2)))],
        props_front=[SIDE_F])

story_end(EP, 't6')
EP.shot('end', lines=['w4'], pre=1.0, post=3.5, music='wise', set=pov, tod='night', cam=move((540, 330, 1.0), (540, 290, 1.05)), cloud=0.0, tiger_lift=1.0, drops=0.6)
soften(EP, 'fill', 'samosa', 'one_eye', 'no_room')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('cold2', 'stopped', 'one_eye', 'tired', 'no_room', 'all_full'), hold={'bent_tail': 2.2, 'end': 1.8})
