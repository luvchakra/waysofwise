"""The Ways of English: the series intro from episode 11 on, the same in every episode ("The Word Express").

Order in every episode: cold open -> cliffhanger -> this intro -> story. It is the episode's 'title' shot:
  0.0  dawn over the hills, the little blue train rolls in
  0.3  Rumi, Bittu, Aunty, Nanu, Chompu and Myna Ma'am pop in one after another
  1.2  seven big split flaps clatter and settle: E N G L I S H, with "The Ways of" above
  3.2  the level and the episode's own title on a ticket underneath
Music: the shared recorded intro cue (production/sci/framework/eleven/music/intro.mp3), so it costs no new credits.
"""
import math, random
import cairo
from .art import setc, fill_stroke, rad_grad, lin_grad, LINE
from .sets import smooth, lerp
from . import scisets, shabd

W, H = 1080, 1920
INTRO_DUR = 6.0
T_CAST = dict(rumi=0.3, bittu=0.5, aunty=0.7, nanu=0.9, chompu=1.1, myna=1.3)
T_FLAPS, T_EP = 1.2, 3.1
BOLD = cairo.FONT_WEIGHT_BOLD


def pop(tl, t0, span=0.4):
    """0 before t0, then springs a little past 1 and settles."""
    x = (tl - t0) / span
    if x <= 0:
        return 0.0
    return smooth(min(x, 1.0)) * (1 + 0.14 * math.sin(min(x, 2.0) * math.pi) * (1 if x > 0.5 else 0))


def intro_set(ctx, t, tl=0.0, **kw):
    ctx.set_source(lin_grad(0, 0, 0, 1330, [(0, '#3f6fb0'), (0.5, '#f7a86a'), (1, '#ffe0a0')]))
    ctx.rectangle(-300, -300, 1700, 1700)
    ctx.fill()
    ctx.save()
    ctx.translate(540, 900)
    ctx.rotate(t * 0.1)
    for k in range(14):
        a0 = k * math.pi / 7
        ctx.move_to(0, 0)
        ctx.arc(0, 0, 1600, a0, a0 + math.pi / 14)
        ctx.close_path()
        setc(ctx, (1, 0.96, 0.75, 0.13))
        ctx.fill()
    ctx.restore()
    shabd._hills(ctx, t, 'sunset')
    ctx.rectangle(-300, 1150, 1700, 200)
    setc(ctx, '#7d7466')
    ctx.fill()
    for ry in (1268, 1300):
        ctx.rectangle(-300, ry, 1700, 9)
        setc(ctx, '#b8bcc4')
        ctx.fill()
    shabd.blue_train(ctx, lerp(1150, 30, smooth(tl / 2.2)), 1316, 1.0, t, moving=1.0 - smooth((tl - 1.6) / 0.8))
    ctx.rectangle(-300, 1330, 1700, 1400)
    ctx.set_source(lin_grad(0, 1330, 0, 2300, [(0, '#d8c8a8'), (1, '#9c8a72')]))
    ctx.fill()
    ctx.rectangle(-300, 1330, 1700, 26)
    setc(ctx, '#f2c14e')
    ctx.fill()


scisets.SETS['intro'] = (intro_set, None)


class _Pop:
    """An Actor that springs up at t0 and isn't drawn before."""

    def __init__(self, actor, t0):
        self.a, self.t0 = actor, t0
        self.kw, self.char, self.at = actor.kw, actor.char, actor.at
        self.pose, self.to, self.move, self.scale = actor.pose, actor.to, actor.move, actor.scale

    def draw(self, ctx, tl, tg, d, ep):
        k = pop(tl, self.t0)
        if k <= 0.01:
            return
        x, y = self.at[0], self.at[1] - (90 if self.char in ('chompu', 'myna') else 380)   # grows from the middle of the body
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(k, k)
        ctx.translate(-x, -y)
        self.a.draw(ctx, tl, tg, d, ep)
        ctx.restore()


def _fit(ctx, txt, size, maxw, font):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, BOLD if font == 'Kalam' else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    w = ctx.text_extents(txt).x_advance
    return size * min(1.0, maxw / w)


def words(ctx, tl, d, ep):
    """The series name on split flaps, then this episode's ticket (the camera is fixed, so this is screen space)."""
    from .engine import LEVELS, SEASON_LEN
    out = 1 - smooth((tl - (d - 0.4)) / 0.4)
    a = smooth((tl - 0.9) / 0.4) * out
    scisets._text(ctx, 'The Ways of', 540, 372, 84, '#fff6e0', alpha=a, outline='#5a2a12')
    rnd = random.Random(int(tl * 20) * 5 + 1)
    tw, gap = 98, 8
    x0 = 540 - (7 * tw + 6 * gap) / 2
    for i, ch in enumerate('ENGLISH'):
        k = pop(tl, T_FLAPS - 0.25 + i * 0.05, 0.3) * out
        if k <= 0.01:
            continue
        cx, cy = x0 + i * (tw + gap) + tw / 2, 486
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(k, k)
        shabd._rounded(ctx, -tw / 2, -76, tw, 152, 14)
        fill_stroke(ctx, '#1a2333', 5, LINE)
        done = tl > T_FLAPS + 0.35 + i * 0.13
        c = ch if done else rnd.choice(shabd.FLAPS[:26])
        scisets._text(ctx, c, 0, 46, 128, '#ffe14d' if done else '#c9c3b0', font='Inter', weight=BOLD)
        ctx.rectangle(-tw / 2, -2, tw, 4)
        setc(ctx, (0, 0, 0, 0.75))
        ctx.fill()
        ctx.restore()
    e = smooth((tl - T_EP) / 0.45) * out
    if e > 0.01:
        n = int(''.join(c for c in ep.id if c.isdigit()))
        level, k = LEVELS[(n - 1) // SEASON_LEN], (n - 1) % SEASON_LEN + 1
        y = 700 + 40 * (1 - e)
        ctx.push_group()
        ctx.rectangle(166, y - 92, 692, 190)
        fill_stroke(ctx, '#f6e3b0', 5, LINE)
        for sx in (166, 858):
            for j in range(6):
                ctx.arc(sx, y - 76 + j * 32, 9, 0, 2 * math.pi)
                setc(ctx, '#8a5a32')
                ctx.fill()
        scisets._text(ctx, f'{level} \u00b7 Episode {k}', 512, y - 34, 42, '#a8432f', font='Kalam', weight=BOLD)
        scisets._text(ctx, ep.title, 512, y + 48, _fit(ctx, ep.title, 64, 630, 'Yatra One'), '#22304a')
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(e)


def series_intro(EP, **kw):
    """Adds the series intro as the episode's 'title' shot; only the ticket changes from episode to episode."""
    from .engine import Actor, fixed

    def up(tl, d):
        return 'cheer' if tl > T_FLAPS + 0.9 else 'wave'

    def hop(t0):
        return lambda tl, d: 0.18 * abs(math.sin((tl - t0) * 5)) if t0 < tl < t0 + 1.25 else 0.0
    c = [Actor('rumi', 'stand', at=(198, 1700), scale=0.86, arms=up, expr='joy', look=(0.3, -0.5), jump=hop(2.0)),
         Actor('aunty', 'stand', at=(502, 1690), scale=0.84, arms='give', expr='happy', look=(0, -0.5)),
         Actor('nanu', 'stand', at=(690, 1690), scale=0.84, arms='hips', expr='proud', look=(-0.2, -0.4)),
         Actor('bittu', 'stand', at=(338, 1690), scale=0.90, arms=up, expr='joy', look=(0.2, -0.6), jump=hop(2.2)),
         Actor('chompu', 'stand', at=(836, 1590), scale=0.64, face=-1, chew=1.0, paper=1.0),
         Actor('myna', 'sit', at=(846, 1300), scale=0.66, face=-1, specs=1.0, flap=lambda tl, d: 1.0 if 2.0 < tl < 2.8 else 0.0)]
    cast = [_Pop(a, T_CAST[a.char]) for a in c]
    sfx = [(0.1, 'chug'), (T_FLAPS, 'flap'), (2.3, 'toot'), (T_EP, 'ting')] + [(t, 'pop') for t in T_CAST.values()]

    def perch(ctx, tl, tg, d):
        words(ctx, tl, d, EP)
    EP.title_hold = 0.0
    return EP.shot('title', dur=INTRO_DUR, music='intro', set='intro', cam=fixed(540, 960, 1.0), sfx=sfx, actors=cast,
                   props_back=[('perch', 846, 1300, 0.66, dict(floor=1560, show=lambda tl, d: 1 if tl > T_CAST['myna'] else 0))],
                   fx=perch, **kw)
