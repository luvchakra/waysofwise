"""The Ways of Numbers: the series intro, the same in every episode (the founder, 2026-12-19).

"for numbers episodes add an intro with proper cliffhanger before the intro, in intro keep all the main characters,
once intro is decided use it for all numbers episodes"

Order in every episode: cold open -> cliffhanger (ends on an open question, a 'tension' sting) -> this intro -> story.
The intro is the episode's 'title' shot (INTRO_DUR seconds), drawn on its own 'intro' set:
  0.0  warm sunburst, digits 0-9 drifting up
  0.2  Shunya rolls in to the middle
  1.0  Babloo, Noor, Dadi and Gilli pop in one after another (a 'pop' each)
  2.4  "The Ways of Numbers" stamps in, "Shunya se shuru!" under it
  4.6  the episode's own title and number slide up underneath ("Episode 2 · Babloo Minds the Shop")
Music: the Numbers jingle (eleven/music/num_intro.mp3 via num/score.py, ElevenLabs music) once, then the story.

Everyone stands inside production/safe-zones.json key_content (x 65..940, top 35 % of each body above y 1498), and the
words sit inside the Reels text area, so autoframe leaves this set alone (NO_ACTOR_SETS).

    from num.intro import series_intro
    series_intro(EP)            # in place of the old EP.shot('title', ...)
"""
import math
import random
import cairo
from .art import setc, rad_grad, lin_grad
from .sets import smooth, lerp
from . import scisets
from .kirana import _text, _star

W, H = 1080, 1920
INTRO_DUR = 7.0
SUN = (540, 860)
# when each one arrives (seconds into the intro)
T_SHUNYA, T_BAB, T_NOOR, T_DADI, T_GILLI = 0.2, 1.0, 1.3, 1.6, 1.9
T_LOGO, T_TAG, T_EP = 2.4, 3.1, 4.6
DIGITS = [(random.Random(7 + i).uniform(90, 990), random.Random(31 + i).uniform(0, 1), str(i % 10),
           random.Random(53 + i).uniform(0.6, 1.2)) for i in range(18)]


def back(t):
    return 1.0


def pop(tl, t0, span=0.45):
    """0 before t0, springs past 1 and settles: how big a character is as it pops in."""
    x = (tl - t0) / span
    if x <= 0:
        return 0.0
    if x >= 2.2:
        return 1.0
    return 1 + math.sin(min(x, 2.2) * math.pi * 1.1) * math.exp(-2.2 * x) * 0.5 if x > 0.5 else smooth(x / 0.5) * 1.12


def intro_set(ctx, t, tl=None, **kw):
    """Background: saffron to rose glow with a slowly turning sunburst and digits floating up."""
    tl = t if tl is None else tl
    ctx.set_source(lin_grad(0, 0, 0, H, [(0, '#ff9a3d'), (0.45, '#ff6f61'), (1, '#8e3fa8')]))
    ctx.paint()
    # sunburst
    ctx.save()
    ctx.translate(*SUN)
    ctx.rotate(t * 0.12)
    for k in range(16):
        a0 = k * math.pi * 2 / 16
        ctx.move_to(0, 0)
        ctx.arc(0, 0, 1700, a0, a0 + math.pi / 16)
        ctx.close_path()
        setc(ctx, (1, 0.95, 0.75, 0.10))
        ctx.fill()
    ctx.restore()
    ctx.set_source(rad_grad(SUN[0], SUN[1], 10, 620, [(0, (1, 0.97, 0.8, 0.75)), (1, (1, 0.9, 0.6, 0.0))]))
    ctx.paint()
    # digits drifting up
    for x, ph, d, s in DIGITS:
        y = H + 80 - ((ph * (H + 160) + t * 70 * s) % (H + 160))
        _text(ctx, d, x + math.sin(t * 0.8 + ph * 6) * 18, y, 70 * s, '#fff4d6', 0.22, font='Yatra One')
    for i in range(7):
        _star(ctx, 140 + i * 135, 300 + 60 * math.sin(i * 1.7), 10 + 6 * abs(math.sin(t * 2 + i)), 0.5)


scisets.SETS.update(intro=(intro_set, None))


class _Pop:
    """Wraps an Actor so it pops in (springy scale about its feet) at t0, and isn't drawn before."""

    def __init__(self, actor, t0):
        self.a, self.t0 = actor, t0
        self.kw, self.char, self.at = actor.kw, actor.char, actor.at
        self.pose, self.to, self.move, self.scale = actor.pose, actor.to, actor.move, actor.scale

    def draw(self, ctx, tl, tg, d, ep):
        k = pop(tl, self.t0)
        if k <= 0.01:
            return
        x, y = self.a.at
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(k, k)
        ctx.translate(-x, -y)
        self.a.draw(ctx, tl, tg, d, ep)
        ctx.restore()


def words(ctx, tl, d, ep):
    """'The Ways of Numbers', the tagline, then this episode's number and title (screen space, fixed camera)."""
    out = 1 - smooth((tl - (d - 0.45)) / 0.45)
    k = pop(tl, T_LOGO, 0.4)
    if k > 0.01:
        ctx.save()
        ctx.translate(540, 410)
        ctx.scale(k, k)
        ctx.rotate(-0.03)
        _text(ctx, 'The Ways of', 0, -78, 64, '#fff6e0', out, font='Yatra One', outline='#7a2a12', ow=10)
        _text(ctx, 'Numbers', 0, 22, 150, '#ffe14d', out, font='Yatra One', outline='#7a2a12', ow=16)
        ctx.restore()
    a = smooth((tl - T_TAG) / 0.5) * (1 - smooth((tl - T_EP) / 0.4)) * out
    _text(ctx, 'Shunya se shuru!', 540, 548, 58, '#ffffff', a, font='Kalam', bold=True, outline='#7a2a12', ow=9)
    # the episode: a ribbon low in the text area
    e = smooth((tl - T_EP) / 0.6) * out
    if e > 0.01:
        from .engine import SEASON_LEN, LEVELS
        n = int(''.join(c for c in ep.id if c.isdigit()) or 1) - 1
        lv, n = n // SEASON_LEN, n % SEASON_LEN + 1   # num11 is Intermediate, Episode 1 (as on the website)
        tag = f'Episode {n}' if lv == 0 else f'{LEVELS[lv]} · Episode {n}'
        y = 600 + (1 - e) * 40
        ctx.save()
        ctx.rectangle(110, y - 70, 860, 150)
        setc(ctx, (0.35, 0.10, 0.25, 0.55 * e))
        ctx.fill()
        ctx.restore()
        _text(ctx, tag, 540, y - 30, 44, '#ffd9a0', e, font='Kalam', bold=True, outline='#3a0f22', ow=6)
        size = 66 if len(ep.title) <= 22 else 54
        ctx.select_font_face('Yatra One', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(size)
        while ctx.text_extents(ep.title).x_advance > 740 and size > 38:   # a long title stays in the text area
            size -= 2
            ctx.set_font_size(size)
        _text(ctx, ep.title, 540, y + 30, size, '#ffffff', e, font='Yatra One', outline='#3a0f22', ow=9)


def cast():
    """All five, inside the key_content safe zone: the three people on the left, Gilli and Shunya on the right.
    Feet at y 1500 so heads and shoulders sit well above y 1498; nobody covers more than a sliver of anyone else."""
    from .engine import Actor
    from .staging import bounce
    up = T_LOGO + 0.3
    return [
        _Pop(Actor('babloo', 'stand', at=(205, 1500), scale=0.96, arms=lambda tl, d: 'cheer' if tl > up else 'hips',
                   expr='joy', look=(0.4, -0.4), turn=0.3, jump=bounce(up, 0.12, 5)), T_BAB),
        _Pop(Actor('noor', 'stand', at=(400, 1500), scale=0.98, arms=lambda tl, d: 'up' if tl > up else 'down',
                   expr='happy', look=(0.2, -0.5), turn=0.1), T_NOOR),
        _Pop(Actor('dadi_n', 'stand', at=(605, 1500), scale=0.96, arms='down', expr='kind', look=(0.3, -0.4),
                   turn=-0.1), T_DADI),
        _Pop(Actor('gilli', 'sit', at=(800, 1495), scale=0.78, look=(-0.6, -0.4), smile=1.0, tail=1.0,
                   jump=bounce(up, 0.2, 6)), T_GILLI),
        _Pop(Actor('shunya', 'float', at=(750, 1050), scale=1.2, smile=0.9,
                   arms=lambda tl, d: 'up' if tl > up else 'present', look=(-0.4, 0.3)), T_SHUNYA),
    ]


def series_intro(EP, **kw):
    """Adds the series intro as the episode's 'title' shot. Same in every Numbers episode; only the ribbon's
    episode number and title change."""
    from .engine import fixed
    sfx = [(T_SHUNYA, 'whoosh'), (T_BAB, 'pop'), (T_NOOR, 'pop'), (T_DADI, 'pop'), (T_GILLI, 'pop'),
           (T_LOGO, 'ding'), (T_EP, 'ting')]
    return EP.shot('title', dur=INTRO_DUR, music='num_intro', set='intro', cam=fixed(540, 960, 1.0), sfx=sfx,
                   nocap=True, actors=cast(), fx=lambda ctx, tl, tg, d: words(ctx, tl, d, EP), **kw)
