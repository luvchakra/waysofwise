"""The Ways of Money: the series intro, the same in every episode from episode 2 on (2026-12-20).

Same rule as The Ways of Numbers (the founder, 2026-12-19: "add an intro with proper cliffhanger before the intro, in intro
keep all the main characters, once intro is decided use it for all ... episodes"; docs/rules/episodes.md: cold open,
then a good cliffhanger, then the series intro, then the story).

The intro is the episode's 'title' shot (INTRO_DUR seconds), drawn on its own 'mon_intro' set. Idea: the "Gullak drop"
suggested in production/mon/narration/mon01.md: coins rain into Nani's gullak.
  0.0  warm teal-to-gold glow, coins and notes tumbling down into the gullak in the middle
  0.3  Chavanni flips up out of the gullak's slot
  1.0  Ira, Monty, Mumma, Papa pop in one after another, Dheeru slides in last (a 'pop' each)
  2.4  "The Ways of Money" stamps in, "Count it, save it, grow it!" under it
  4.6  the episode's own number and title on a ribbon ("Episode 2 · Papa's Magic Money Machine")
Music: the Money jingle (eleven/music/mon_intro.mp3, ElevenLabs music, via mon/score.py) once, then the story.

Everyone stands inside production/safe-zones.json key_content (x 65..940; feet at y 1500 so heads sit well above the
face line at y 1498), and the words sit inside the Reels text area, so autoframe leaves this set alone.

    from mon.intro import series_intro
    series_intro(EP)            # in place of a per-episode title shot
"""
import math
import random
from .art import setc, rad_grad, lin_grad
from .sets import smooth
from . import scisets
from .kirana import _text, _star
from .kamal import gullak
from .kamal_s1 import money_note, rupee_coin

W, H = 1080, 1920
INTRO_DUR = 7.0
GUL = (540, 1240)   # base of the big gullak in the middle
T_CHAV, T_IRA, T_MONTY, T_MUMMA, T_PAPA, T_DHEERU = 0.3, 1.0, 1.25, 1.5, 1.75, 2.0
T_LOGO, T_TAG, T_EP = 2.4, 3.1, 4.6
FALL = [(random.Random(5 + i).uniform(160, 920), random.Random(40 + i).uniform(0, 1), i % 3,
         random.Random(77 + i).uniform(0.7, 1.2)) for i in range(16)]


def pop(tl, t0, span=0.45):
    """0 before t0, springs past 1 and settles."""
    x = (tl - t0) / span
    if x <= 0:
        return 0.0
    if x >= 2.2:
        return 1.0
    return 1 + math.sin(min(x, 2.2) * math.pi * 1.1) * math.exp(-2.2 * x) * 0.5 if x > 0.5 else smooth(x / 0.5) * 1.12


def intro_set(ctx, t, **kw):
    """Background: a teal-to-gold glow, slow rays, coins and notes falling into the gullak."""
    ctx.set_source(lin_grad(0, 0, 0, H, [(0, '#0f6e6a'), (0.5, '#2a9d8f'), (1, '#e9b44c')]))
    ctx.paint()
    ctx.save()
    ctx.translate(540, 980)
    ctx.rotate(t * 0.1)
    for k in range(14):
        a0 = k * math.pi * 2 / 14
        ctx.move_to(0, 0)
        ctx.arc(0, 0, 1700, a0, a0 + math.pi / 14)
        ctx.close_path()
        setc(ctx, (1, 0.97, 0.8, 0.09))
        ctx.fill()
    ctx.restore()
    ctx.set_source(rad_grad(540, 1060, 10, 620, [(0, (1, 0.97, 0.8, 0.6)), (1, (1, 0.9, 0.6, 0.0))]))
    ctx.paint()
    for x, ph, kind, sp in FALL:   # money falling, swallowed by the gullak's slot
        y = ((ph * 1100 + t * 260 * sp) % 1100) + 100
        a = 0.85 * (1 - smooth((y - 900) / 160)) if abs(x - 540) < 260 else 0.6
        if a <= 0.02:
            continue
        ctx.save()
        ctx.push_group()
        if kind == 0:
            rupee_coin(ctx, x, y, 0.9 * sp, ('1', '5', '10')[int(ph * 3) % 3])
        else:
            money_note(ctx, x, y, 0.55 * sp, ('10', '50', '100', '20')[int(ph * 4) % 4], ang=math.sin(t * 2 + ph * 9) * 0.5)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)
        ctx.restore()
    gullak(ctx, GUL[0], GUL[1], 1.6, t, 0.25)
    for i in range(7):
        _star(ctx, 140 + i * 135, 330 + 60 * math.sin(i * 1.7), 10 + 6 * abs(math.sin(t * 2 + i)), 0.5)
        setc(ctx, (1, 0.97, 0.8, 0.7))
        ctx.fill()


scisets.SETS.update(mon_intro=(intro_set, None))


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
    """'The Ways of Money', the tagline, then this episode's number and title (screen space, fixed camera)."""
    out = 1 - smooth((tl - (d - 0.45)) / 0.45)
    k = pop(tl, T_LOGO, 0.4)
    if k > 0.01:
        ctx.save()
        ctx.translate(540, 410)
        ctx.scale(k, k)
        ctx.rotate(-0.03)
        _text(ctx, 'The Ways of', 0, -78, 64, '#fff6e0', out, font='Yatra One', outline='#0b3d3a', ow=10)
        _text(ctx, 'Money', 0, 22, 156, '#ffd84d', out, font='Yatra One', outline='#0b3d3a', ow=16)
        ctx.restore()
    a = smooth((tl - T_TAG) / 0.5) * (1 - smooth((tl - T_EP) / 0.4)) * out
    _text(ctx, 'Count it, save it, grow it!', 540, 552, 54, '#ffffff', a, font='Kalam', bold=True, outline='#0b3d3a', ow=9)
    e = smooth((tl - T_EP) / 0.6) * out
    if e > 0.01:
        from .engine import SEASON_LEN, LEVELS
        n = int(''.join(c for c in ep.id if c.isdigit()) or 1) - 1
        lv, n = n // SEASON_LEN, n % SEASON_LEN + 1   # mon11 is Intermediate, Episode 1 (as on the website)
        tag = f'Episode {n}' if lv == 0 else f'{LEVELS[lv]} · Episode {n}'
        y = 600 + (1 - e) * 40
        ctx.rectangle(110, y - 70, 860, 150)
        setc(ctx, (0.05, 0.22, 0.22, 0.6 * e))
        ctx.fill()
        _text(ctx, tag, 540, y - 30, 44, '#ffe39a', e, font='Kalam', bold=True, outline='#06221f', ow=6)
        _text(ctx, ep.title, 540, y + 30, 64 if len(ep.title) <= 22 else (52 if len(ep.title) <= 30 else 40), '#ffffff', e,
              font='Yatra One', outline='#06221f', ow=9)


def cast():
    """All six, inside the key_content safe zone: Ira and Monty left of the gullak, Mumma and Papa right of it,
    Dheeru on the ground in front, Chavanni flipping up over the slot."""
    from .engine import Actor
    from .staging import bounce
    up = T_LOGO + 0.3

    def flip(tl, d):
        return smooth(min(1, max(0, (tl - T_CHAV) / 1.0))) * 3.0
    return [
        _Pop(Actor('ira', 'stand', at=(250, 1500), scale=0.78, arms=lambda tl, d: 'cheer' if tl > up else 'down',
                   hold='diary', expr='joy', look=(0.5, -0.4), turn=0.3), T_IRA),
        _Pop(Actor('monty', 'stand', at=(370, 1500), scale=0.84, arms=lambda tl, d: 'cheer' if tl > up else 'hips',
                   expr='joy', look=(0.4, -0.4), turn=0.3, jump=bounce(up, 0.14, 5)), T_MONTY),
        _Pop(Actor('mumma', 'stand', at=(650, 1500), scale=0.76, arms='down', expr='kind', look=(-0.4, -0.3),
                   turn=-0.2), T_MUMMA),
        _Pop(Actor('papa', 'stand', at=(790, 1500), scale=0.7, arms=lambda tl, d: 'cheer' if tl > up else 'down', expr='happy', look=(-0.5, -0.3), turn=-0.3), T_PAPA),
        _Pop(Actor('dheeru', 'sit', at=(520, 1490), scale=0.55, face=-1, out=1.0, smile=0.8, look=(-0.3, 0.2)), T_DHEERU),
        Actor('chavanni', 'float', at=(540, 720), scale=0.9, smile=0.9, glow=1.0, sparkle=1.0, bob=0.4,
              alpha=lambda tl, d: smooth((tl - T_CHAV) / 0.2), dy=lambda tl, d: (1 - smooth((tl - T_CHAV) / 1.0)) * 330,
              spin=flip, arms=lambda tl, d: 'up' if tl > up else 'present', look=(0, 0.5)),
    ]


def series_intro(EP, **kw):
    """Adds the series intro as the episode's 'title' shot. Same in every Money episode from 2 on; only the ribbon's
    episode number and title change."""
    from .engine import fixed
    sfx = [(T_CHAV, 'whoosh'), (T_IRA, 'pop'), (T_MONTY, 'pop'), (T_MUMMA, 'pop'), (T_PAPA, 'pop'), (T_DHEERU, 'pop'),
           (T_LOGO, 'ding'), (T_EP, 'ting')]
    return EP.shot('title', dur=INTRO_DUR, music='mon_intro', set='mon_intro', cam=fixed(540, 960, 1.0), sfx=sfx,
                   nocap=True, actors=cast(), fx=lambda ctx, tl, tg, d: words(ctx, tl, d, EP), **kw)
