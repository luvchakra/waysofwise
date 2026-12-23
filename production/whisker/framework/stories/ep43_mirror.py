"""Episode 43: Why Is Everyone So Grumpy Today? (was: Knowing Yourself Is True Wisdom) (self-awareness). Remade 2026-12-22
like season 2: a horrible morning, a puddle, and a very good chair. Voices: ElevenLabs.
Episode-specific pieces (shared framework code untouched):
- Tiger's flattened ears (state prop: ear=0..1) and lashing tail (lash=0..1), on top of ep34's kinked tail.
- 'mirror' set: looking straight down into the rain puddle; the drum rim, Tiger's and Whisker's reflected faces,
  water wobble, ripples. Options ear / brows / eye / lash / smile.
- callable sets (set=function), lazy line-synced times at('line', fraction), sfx with lazy times.
- memory vignette frame, low brick wall, tea glass that tips and spills, water flick, flying pigeons, tears, heart,
  thought-bubble icons (megh hissing, mithu crying, tea glass, pigeons, night dogs), sounds hiss / clink / flap.
Loads ep34_goodday.py as a library (kinked tail, bubble, catp, neem, crate, steam, sunwash, chirp/chime/pop/purr)."""
import math, random, os, importlib.util
import cairo
import numpy as np
import whisker.art as A
import whisker.engine as E
import whisker.score as SC
from whisker.engine import *
from whisker.remake import *

_sp = importlib.util.spec_from_file_location('ep34lib', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ep34_goodday.py'))
G = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(G)
lin, sm, catp, cutcam = G.lin, G.sm, G.catp, G.cutcam

S = SPOTS
EP = Episode(
    id='ep43', title='Why Is Everyone So Grumpy Today?',
    nugget="Uh-oh. Who's that in the puddle?",
    source='Tao Te Ching, chapter 33', tod='morning', rain=False, seed=43, rules=True, tts='eleven')

EP.lines([
    ('co1', 'tiger', '[angry] Everybody is horrible today! [shouting] Everybody!'),
    ('co2', 'narrator', '[playfully] Megh hissed. Mithu cried. And the tea boy went splash. [whispers] And nobody knew why... until somebody looked in a puddle.'),
    ('t1', 'tiger', '[angry] Hmph! [upset] Everyone is horrible today.'),
    ('w1', 'whisker', '[surprised] Everyone?'),
    ('t2', 'tiger', '[angry] Everyone! Megh hissed at me. Mithu ran away from me. And the tea boy splashed me!'),
    ('t2b', 'tiger', '[upset] Even the pigeons flew away!'),
    ('w2', 'whisker', '[curious] All of them? On the same day? [amused] How strange.'),
    ('t3', 'tiger', '[angry] I know!'),
    ('w3', 'whisker', '[gently] So what happened with Megh?'),
    ('t4', 'tiger', '[grumbling] Well. I was walking on the wall. And she was lying right in the way. So I stepped over her.'),
    ('w4', 'whisker', '[amused] Over her?'),
    ('t5', 'tiger', '[mumbling] On her. A bit. On her tail. [upset] And she hissed!'),
    ('w5', 'whisker', '[gently] And Mithu?'),
    ('t6', 'tiger', "[grumbling] She wanted to play. And I said, go away! I'm busy! [quietly] And then she cried. And she ran off."),
    ('w6', 'whisker', '[gently] And the tea boy?'),
    ('t7', 'tiger', '[mumbling] I knocked his cup over. By accident! [quietly] Mostly. [upset] And then, splash!'),
    ('t7b', 'tiger', '[upset] Why are you looking at me like that?'),
    ('n1', 'narrator', "[whispers] Whisker didn't say a word. He just looked down, over the edge of the drum. At the puddle."),
    ('n2', 'narrator', '[whispers] So Tiger looked, too.'),
    ('n3', 'narrator', '[gasps] Oh! [whispers] In the puddle was a cat. A very, very cross cat. [playfully] With flat ears, and tiny eyes, and a tail going swish, swish, swish.'),
    ('n5a', 'narrator', "[softly] Tiger's ears came up. Slowly."),
    ('n5b', 'narrator', '[whispers] And in the puddle, the cross cat put his ears up, too.'),
    ('t8', 'tiger', "[small voice] Oh. [softly] It's me."),
    ('w7', 'whisker', '[chuckles] Hello, little one. [softly] There you are.'),
    ('t9', 'tiger', "[small voice] I didn't sleep. The dogs were barking, all night long. [sad] And I woke up all... prickly."),
    ('w8', 'whisker', '[warmly] I get prickly, too. [amused] Once, I was cross with a chair. All morning.'),
    ('t10', 'tiger', '[giggles] What did the chair do?'),
    ('w9', 'whisker', '[chuckles] Nothing. It was a very good chair.'),
    ('n6', 'narrator', "[happily] So off Tiger went. A big, soft sorry for Megh. [playfully] A game for Mithu. [warmly] And he walked very, very carefully, all the way round the tea boy's cup."),
    ('n7', 'narrator', '[surprised] And do you know what? [laughing] Everybody was lovely again.'),
    ('t11', 'tiger', "[curious] Do you ever wake up all prickly? [softly] I do. [giggles] Now I go and say good morning to the puddle first."),
    ('w10', 'whisker', '[amused] And I did say sorry to that chair, you know. [whispers] It took it very well.'),
])

# ================================================================ patches (this process only)
NOW, EAR, LASH = [0.0], [0.0], [0.0]

_ds0 = E.draw_set


def _ds(ctx, ep, s, tl, tg):
    NOW[0], EAR[0], LASH[0] = tg, 0.0, 0.0
    if callable(s.set):
        s.set(ctx, ep, s, tl, tg, **{k: V(v, tl, s.dur) for k, v in s.setkw.items() if k != 'tod'})
    else:
        _ds0(ctx, ep, s, tl, tg)


E.draw_set = _ds

# -- Tiger's ears can flatten
_ears0 = A._ears


def _ears(ctx, P, hx, hy, hs, twitch=0.0, lw=4):
    f = EAR[0] if P is A.TIGER else 0.0
    if f <= 0.01:
        return _ears0(ctx, P, hx, hy, hs, twitch, lw)
    for side in (-1, 1):
        ctx.save()
        px, py = hx + side * 46 * hs, hy - 30 * hs
        ctx.translate(px, py)
        ctx.rotate(side * f * 1.0)
        ctx.scale(1, 1 - 0.28 * f)
        ctx.translate(-px, -py)
        base_out = (hx + side * 62 * hs, hy - 18 * hs)
        base_in = (hx + side * 16 * hs, hy - 52 * hs)
        tip = (hx + side * 60 * hs, hy - 96 * hs)
        ctx.move_to(*base_out)
        ctx.curve_to(base_out[0] + side * 4 * hs, tip[1] + 30 * hs, tip[0], tip[1] + 6 * hs, *tip)
        ctx.curve_to(tip[0] - side * 12 * hs, tip[1] + 14 * hs, base_in[0] + side * 10 * hs, base_in[1] - 6 * hs, *base_in)
        ctx.close_path()
        fill_stroke(ctx, P['body'], lw, P['line'])
        ctx.move_to(hx + side * 52 * hs, hy - 30 * hs)
        ctx.line_to(tip[0] - side * 4 * hs, tip[1] + 18 * hs)
        ctx.line_to(hx + side * 26 * hs, hy - 52 * hs)
        ctx.close_path()
        setc(ctx, P['ear'])
        ctx.fill()
        ctx.restore()


A._ears = _ears

# -- Tiger's tail can lash (wraps ep34's kinked tail)
_tail1 = A._tail


def _tail(ctx, P, pts, width, s):
    if P is A.TIGER and LASH[0] > 0.01:
        w = math.sin(NOW[0] * 10.5) * LASH[0]
        pts = list(pts)
        for i, f in ((2, 0.55), (3, 1.0)):
            pts[i] = (pts[i][0] + w * 34 * s * f, pts[i][1] - (0.5 + 0.5 * abs(w)) * 46 * s * f * LASH[0])
    return _tail1(ctx, P, pts, width, s)


A._tail = _tail

# -- sounds
_sfx1 = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR = SC.SR
    r = self.rng
    if name == 'hiss':
        m = int(1.0 * SR); tm = np.arange(m) / SR
        n = r.standard_normal(m)
        n = n - SC.lp(n, 2500)
        env = np.minimum(tm / 0.04, 1) * np.exp(-tm * 2.6)
        self.add(self.sfx, t, n * env, 0.16)
    elif name == 'clink':
        for f, dl in ((2100, 0.0), (3150, 0.0), (1700, 0.16), (2600, 0.3)):
            m = int(0.5 * SR); tm = np.arange(m) / SR
            self.add(self.sfx, t + dl, np.sin(2 * np.pi * f * tm) * np.exp(-tm * 16), 0.05)
    elif name == 'flap':
        for k in range(9):
            m = int(0.07 * SR); tm = np.arange(m) / SR
            n = SC.lp(r.standard_normal(m), 900)
            self.add(self.sfx, t + k * 0.105 + r.uniform(0, 0.02), n * np.sin(np.pi * tm / 0.07) ** 2, 0.5 * (1 - k / 12))
    else:
        _sfx1(self, t, name)


SC.Mix.sfx_at = _sfx

# -- lazy times: at('t4', 0.9) = local second inside the line's shot at 90 % of the line
_SOF = {}


def at(lid, f=0.0, off=0.0):
    if not _SOF:
        for s in EP.shots:
            for i in s.line_ids:
                _SOF[i] = s
    l = EP.L[lid]
    return l['at'] - _SOF[lid].start + l['dur'] * f + off


_build0 = EP.build


def _build():
    r = _build0()
    for s in EP.shots:
        s.sfx = [(t() if callable(t) else t, n) for t, n in s.sfx]
    return r


EP.build = _build


def cl(x):
    return min(max(x, 0.0), 1.0)


# ================================================================ props
def state(ctx, x=0, y=0, s=1.0, t=0.0, ear=0.0, lash=0.0):
    EAR[0], LASH[0] = ear, lash


DXm, DBASE, DS = 600, 1600, 1.7
LIDY = DBASE - 210 * DS       # 1243
LRX, LRY = 120 * DS, 26 * DS


def mdrum(ctx, x=0, y=0, s=1.0, t=0.0, warm=0.0):
    drum(ctx, DXm, DBASE, DS)
    ellipse(ctx, DXm, LIDY, LRX, LRY)
    fill_stroke(ctx, mix('#2f6fa8', '#ffffff', 0.2 + 0.1 * warm), 5)
    ellipse(ctx, DXm, LIDY + 3, LRX * 0.9, LRY * 0.8)
    setc(ctx, mix('#2f6fa8', '#ffffff', 0.08 + 0.12 * warm))
    ctx.fill()
    rnd = random.Random(3)
    for _ in range(6):
        a, rr = rnd.uniform(0, 6.28), rnd.uniform(0.2, 0.85)
        setc(ctx, '#9a5a2c', 0.3)
        ellipse(ctx, DXm + math.cos(a) * LRX * rr, LIDY + math.sin(a) * LRY * rr, rnd.uniform(4, 10), rnd.uniform(2, 4))
        ctx.fill()


def clutter(ctx, x=0, y=0, s=1.0, t=0.0):
    A.scrap_pile(ctx, 612, 1062, 0.42)
    A.crate(ctx, 250, 1280, 70, 60)
    A.crate(ctx, 262, 1222, 54, 50, '#b98a5a')
    A.dustbin(ctx, 150, 1360, 0.75)
    A.tea_stall(ctx, 880, 1330, 0.78, t)
    A.tap_drip(ctx, 880 + 170 * 0.78, 1330 - 126 * 0.78, 0.78, t)


PUD = (300, 1722)


def pud(ctx, x, y, s=1.0, t=0.0, tig=0.0, sad=0.0):
    """Rain puddle on the ground (side view), reflecting the morning sky, the drum and a small orange cat."""
    rx, ry = 225 * s, 58 * s
    ctx.save()
    ctx.move_to(x - rx, y)
    ctx.curve_to(x - rx, y - ry * 1.1, x - rx * 0.2, y - ry * 1.2, x + rx * 0.3, y - ry)
    ctx.curve_to(x + rx * 1.05, y - ry * 0.9, x + rx * 1.1, y + ry * 0.6, x + rx * 0.4, y + ry)
    ctx.curve_to(x - rx * 0.3, y + ry * 1.25, x - rx, y + ry * 0.8, x - rx, y)
    ctx.close_path()
    path = ctx.copy_path()
    setc(ctx, '#2a2422', 0.9)
    ctx.set_line_width(9 * s)
    ctx.stroke_preserve()
    ctx.clip()
    ctx.set_source(lin_grad(0, y - ry, 0, y + ry, [(0, '#fff3d6'), (0.5, '#cfe6f2'), (1, '#8fbfe6')]))
    ctx.paint()
    # the drum, upside down
    ctx.rectangle(x + rx * 0.42, y - ry * 1.3, rx * 0.9, ry * 1.55)
    setc(ctx, '#2f6fa8', 0.75)
    ctx.fill()
    ellipse(ctx, x + rx * 0.87, y + ry * 0.25, rx * 0.45, ry * 0.22)
    setc(ctx, '#5b93c6', 0.8)
    ctx.fill()
    if tig > 0.02:
        hx, hy = x + rx * 0.45, y + ry * 0.42
        setc(ctx, A.TIGER['body'], tig)
        ellipse(ctx, hx, hy, 30 * s, 20 * s)
        ctx.fill()
        for sd in (-1, 1):
            poly(ctx, [(hx + sd * 12 * s, hy + 10 * s), (hx + sd * (30 - 8 * sad) * s, hy + (36 - 20 * sad) * s), (hx + sd * 28 * s, hy + 4 * s)])
            ctx.fill()
        setc(ctx, A.TIGER['line'], tig)
        for sd in (-1, 1):
            ellipse(ctx, hx + sd * 11 * s, hy + 2 * s, 4 * s, 3 * s)
            ctx.fill()
    for k in range(3):
        f = (t * 0.3 + k / 3) % 1
        setc(ctx, (1, 1, 1, 0.5 * (1 - f)))
        ellipse(ctx, x - rx * 0.2, y + ry * 0.1, f * rx * 0.9, f * ry * 0.9)
        ctx.set_line_width(2.5)
        ctx.stroke()
    ctx.restore()


def memory(ctx, x=0, y=0, s=1.0, t=0.0, a=1.0):
    """Soft pale frame: this is a memory."""
    ctx.save()
    ctx.identity_matrix()
    ctx.set_source(rad_grad(540, 960, 520, 1150, [(0, (1, 0.97, 0.9, 0)), (0.6, (1, 0.97, 0.9, 0.5 * a)), (1, (1, 0.97, 0.9, 0.95 * a))]))
    ctx.paint()
    ctx.restore()


def lowwall(ctx, x, y, s=1.0, t=0.0):
    """Brick wall seen flat-on; its top edge is at y."""
    ctx.rectangle(-200, y, 1500, 700)
    setc(ctx, '#a8583c')
    ctx.fill()
    rnd = random.Random(5)
    bh, bw = 46, 118
    for r_ in range(16):
        yy = y + 22 + r_ * bh
        for c in range(-2, 12):
            xx = c * bw + (bw / 2 if r_ % 2 else 0)
            ctx.rectangle(xx + 3, yy + 3, bw - 6, bh - 6)
            setc(ctx, mix('#b9654a', '#8e4630', rnd.random()))
            ctx.fill()
    ctx.rectangle(-200, y - 6, 1500, 30)
    fill_stroke(ctx, '#d8c2a2', 4, (0.25, 0.16, 0.12))
    for k in range(9):
        setc(ctx, '#5f7a3a', 0.7)
        ellipse(ctx, rnd.uniform(0, 1080), y + 26 + rnd.uniform(0, 30), rnd.uniform(14, 40), 7)
        ctx.fill()


def spark(ctx, x, y, s=1.0, t=0.0, a=1.0):
    if a <= 0.02:
        return
    setc(ctx, '#fff0a0', a)
    ctx.set_line_width(6 * s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(7):
        an = -math.pi * (0.08 + k / 6 * 0.84)
        r0, r1 = 26 * s, (52 + 14 * math.sin(t * 20 + k)) * s
        ctx.move_to(x + math.cos(an) * r0, y + math.sin(an) * r0)
        ctx.line_to(x + math.cos(an) * r1, y + math.sin(an) * r1)
        ctx.stroke()


def hsss(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Hiss lines fanning out from a mouth, toward the right."""
    if a <= 0.02:
        return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(5):
        an = -0.65 + k * 0.3
        f = (t * 2.4 + k * 0.23) % 1
        setc(ctx, (1, 1, 1, a * (1 - f)))
        ctx.set_line_width(5 * s)
        r0, r1 = (20 + f * 70) * s, (48 + f * 80) * s
        ctx.move_to(x - math.cos(an) * r0, y + math.sin(an) * r0)
        ctx.line_to(x - math.cos(an) * r1, y + math.sin(an) * r1)
        ctx.stroke()


def tears(ctx, x, y, s=1.0, t=0.0, a=1.0):
    if a <= 0.02:
        return
    for sd in (-1, 1):
        f = (t * 0.9 + (0.4 if sd > 0 else 0)) % 1
        setc(ctx, '#7fc4ee', a * (1 - f * 0.6))
        px, py = x + sd * 24 * s, y + f * 46 * s
        ctx.move_to(px, py - 14 * s)
        ctx.curve_to(px + 9 * s, py, px + 7 * s, py + 9 * s, px, py + 9 * s)
        ctx.curve_to(px - 7 * s, py + 9 * s, px - 9 * s, py, px, py - 14 * s)
        ctx.fill()


def heart(ctx, x, y, s=1.0, t=0.0, a=1.0):
    if a <= 0.02:
        return
    y = y - a * 26 * s + math.sin(t * 2) * 4
    k = s * (0.7 + 0.3 * a)
    ctx.move_to(x, y + 16 * k)
    ctx.curve_to(x - 34 * k, y - 8 * k, x - 14 * k, y - 30 * k, x, y - 12 * k)
    ctx.curve_to(x + 14 * k, y - 30 * k, x + 34 * k, y - 8 * k, x, y + 16 * k)
    fill_stroke(ctx, (0.95, 0.42, 0.45, a), 3 * k, (0.5, 0.15, 0.2))


def glass(ctx, x, y, s=1.0, t=0.0, tip=0.0, spill=0.0, tea=1.0):
    """Tea glass standing at (x, y). tip 0..1 knocks it over to the right; spill 0..1 grows the puddle of tea."""
    if spill > 0.02:
        setc(ctx, '#a8622c', 0.85)
        ellipse(ctx, x + 96 * s, y + 4 * s, 80 * s * spill, 15 * s * spill)
        ctx.fill()
        setc(ctx, '#c98a4c', 0.6)
        ellipse(ctx, x + 84 * s, y + 2 * s, 40 * s * spill, 6 * s * spill)
        ctx.fill()
    ctx.save()
    ctx.translate(x + 14 * s, y)
    ctx.rotate(tip * math.pi / 2)
    ctx.translate(-14 * s, 0)
    w0, w1, h = 13 * s, 18 * s, 50 * s
    if tea > 0.05 and tip < 0.5:
        poly(ctx, [(-w0 + 1, -2), (w0 - 1, -2), (w1 - 3 * s, -h * 0.82), (-w1 + 3 * s, -h * 0.82)])
        setc(ctx, '#b8702e')
        ctx.fill()
    poly(ctx, [(-w0, 0), (w0, 0), (w1, -h), (-w1, -h)])
    setc(ctx, (0.9, 0.96, 1.0, 0.35))
    ctx.fill_preserve()
    setc(ctx, (0.25, 0.3, 0.36))
    ctx.set_line_width(3 * s)
    ctx.stroke()
    setc(ctx, (1, 1, 1, 0.7))
    ctx.move_to(-w0 * 0.5, -h * 0.2)
    ctx.line_to(-w1 * 0.6, -h * 0.85)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ctx.restore()


def flick(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """Water drops flicked in from the upper right, landing at (x, y). k = 0..1 flight."""
    if k <= 0.0 or k >= 1.25:
        return
    rnd = random.Random(4)
    for i in range(11):
        kk = cl(k * rnd.uniform(0.85, 1.15))
        sx, sy = x + 420 * s + rnd.uniform(-30, 30), y - 330 * s + rnd.uniform(-40, 40)
        ex, ey = x + rnd.uniform(-60, 60) * s, y + rnd.uniform(-70, 10) * s
        px = lerp(sx, ex, kk)
        py = lerp(sy, ey, kk) - math.sin(kk * math.pi) * 90 * s
        setc(ctx, '#bfe4fa', 0.95 * (1 - smooth((k - 1.0) / 0.25)))
        ellipse(ctx, px, py, 8 * s, 11 * s)
        ctx.fill()
        setc(ctx, (1, 1, 1, 0.8 * (1 - smooth((k - 1.0) / 0.25))))
        ellipse(ctx, px - 2 * s, py - 3 * s, 2.5 * s, 3 * s)
        ctx.fill()


def flybird(ctx, x, y, s=1.0, t=0.0, ph=0.0, a=1.0):
    fl = math.sin(t * 17 + ph)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ln = (0.2, 0.2, 0.26)
    for sd in (-1, 1):
        poly(ctx, [(0, -4), (sd * 44, -26 * fl - 8), (sd * 30, 4 - 10 * fl), (0, 8)])
        fill_stroke(ctx, (0.62, 0.65, 0.72, a), 2.5, ln)
    ellipse(ctx, 0, 2, 14, 20)
    fill_stroke(ctx, (0.72, 0.74, 0.8, a), 2.5, ln)
    ellipse(ctx, 0, -18, 9, 9)
    fill_stroke(ctx, (0.5, 0.56, 0.66, a), 2.5, ln)
    ctx.restore()


def flock(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """Pigeons bursting off the ground at (x, y) and away to the upper left. k = seconds since take-off."""
    if k <= 0:
        for i, dx in enumerate((-70, 0, 64, 120)):
            PROPS['pigeon'](ctx, x + dx * s, y + (i % 2) * 14 * s, 0.6 * s, t)
        return
    rnd = random.Random(9)
    for i, dx in enumerate((-70, 0, 64, 120)):
        vx, vy = rnd.uniform(-190, -60), rnd.uniform(-330, -230)
        flybird(ctx, x + dx * s + vx * k * s, y + vy * k * s - 20 * s, 0.62 * s, t, ph=i * 1.7)


# -- thought bubble icons (drawn inside ep34's bubble)
_icon0 = G._icon


def _icon(ctx, kind, t):
    if kind == 'megh':
        A.draw_head(ctx, A.MEGH, 6, 6, 0.62, eye_open=0.6, mouth=1.0, brows=1.0, look=(-0.6, 0))
        hsss(ctx, -34, 26, 0.5, t, 1.0)
    elif kind == 'mithu':
        A.draw_head(ctx, A.MITHU, 0, 4, 0.6, eye_open=0.05, brows=-1.0, smile=-1.0)
        tears(ctx, 0, 10, 0.55, t, 1.0)
    elif kind == 'tea':
        glass(ctx, -34, 34, 1.15)
        flick(ctx, 30, 30, 0.22, t, k=(t * 0.9) % 1.3)
    elif kind == 'night':
        ellipse(ctx, 0, 0, 84, 60)
        setc(ctx, '#27305e')
        ctx.fill()
        setc(ctx, '#fff2b8')
        ellipse(ctx, 34, -22, 17, 17)
        ctx.fill()
        setc(ctx, '#27305e')
        ellipse(ctx, 42, -27, 15, 15)
        ctx.fill()
        # a dog barking at the moon
        setc(ctx, '#0e1228')
        poly(ctx, [(-58, 40), (-56, 4), (-40, -6), (-34, -24), (-24, -8), (-6, -2), (-22, 6), (-20, 40)])
        ctx.fill()
        setc(ctx, '#fff2b8', 0.9)
        ctx.set_line_width(3.5)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(3):
            f = (t * 1.6 + k / 3) % 1
            ctx.arc(-6, -4, 10 + f * 26, -0.7, 0.5)
            setc(ctx, (1, 0.95, 0.72, 1 - f))
            ctx.stroke()
    else:
        _icon0(ctx, kind, t)


G._icon = _icon

PROPS.update(state=state, mdrum=mdrum, clutter=clutter, pud=pud, memory=memory, lowwall=lowwall, spark=spark, hsss=hsss,
             tears=tears, heart=heart, glass=glass, flick=flick, flock=flock, flybird=flybird,
             crateP=lambda ctx, x, y, s=1.0, t=0.0: A.crate(ctx, x - 40 * s, y - 62 * s, 80 * s, 62 * s))


# ================================================================ the puddle seen from above
def mirror(ctx, ep, s, tl, tg, ear=1.0, brows=1.0, eye=0.5, lash=1.0, smile=-1.0, look=(0.0, 0.25), tilt=-0.05, wsmile=0.6,
           **_):
    t = tg
    ctx.rectangle(-300, -300, 1700, 2600)
    setc(ctx, '#3d3633')
    ctx.fill()
    rnd = random.Random(2)
    for _i in range(90):
        setc(ctx, mix('#4b423e', '#6a5e56', rnd.random()))
        ellipse(ctx, rnd.uniform(-150, 1230), rnd.uniform(-150, 2070), rnd.uniform(40, 90), rnd.uniform(30, 60))
        ctx.fill()
    ctx.save()
    ctx.move_to(540, 150)
    ctx.curve_to(900, 130, 1040, 420, 1010, 900)
    ctx.curve_to(990, 1400, 1060, 1700, 760, 1820)
    ctx.curve_to(460, 1930, 120, 1800, 80, 1400)
    ctx.curve_to(40, 1000, 40, 520, 180, 310)
    ctx.curve_to(280, 170, 420, 155, 540, 150)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.clip()
    ctx.push_group()
    ctx.set_source(lin_grad(0, 0, 0, 1920, [(0, '#86b8e2'), (0.5, '#cbe4f1'), (1, '#fff0cf')]))
    ctx.paint()
    for cx_, cy_, r_ in ((300, 1420, 150), (420, 1470, 120), (760, 1280, 110), (860, 1320, 90), (240, 1150, 70)):
        setc(ctx, (1, 1, 1, 0.55))
        ellipse(ctx, cx_ + math.sin(t * 0.1 + cy_) * 14, cy_, r_ * 1.5, r_ * 0.5)
        ctx.fill()
    setc(ctx, (0.15, 0.15, 0.2, 0.55))
    ctx.set_line_width(4)
    ctx.move_to(60, 1620)
    ctx.curve_to(400, 1540, 700, 1600, 1040, 1500)
    ctx.stroke()
    # tail thrashing behind the drum's edge
    w = math.sin(t * 10.5) * lash
    w2 = math.sin(t * 10.5 - 0.9) * lash
    p0, p1 = (862, 520), (930 + w2 * 34, 650)
    p2, p3 = (905 + w * 70, 760 - lash * 30), (940 + w * 110, 850 - lash * 50)
    pl = G._bez(p0, p1, p2, p3, 14)
    dx, dy = pl[-1][0] - pl[-3][0], pl[-1][1] - pl[-3][1]
    an = math.atan2(dy, dx) + 1.2
    pl = pl + [(pl[-1][0] + math.cos(an) * 74, pl[-1][1] + math.sin(an) * 74)]
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_MITER)
    for col, wd, dash in ((A.TIGER['line'], 62, None), (A.TIGER['body'], 50, None), (A.TIGER['stripe'], 44, [20, 40])):
        ctx.move_to(*pl[0])
        for p in pl[1:]:
            ctx.line_to(*p)
        setc(ctx, col)
        ctx.set_line_width(wd)
        ctx.set_dash(dash or [])
        ctx.stroke()
    ctx.set_dash([])
    # the drum, looming from the top edge
    ellipse(ctx, 540, -150, 840, 740)
    fill_stroke(ctx, '#2f6fa8', 8, (0.1, 0.16, 0.26))
    ellipse(ctx, 540, -205, 800, 730)
    setc(ctx, '#255a8a')
    ctx.fill()
    ctx.arc(540, -150, 1, 0, 0)
    ctx.new_path()
    ctx.save()
    ctx.translate(540, -150)
    ctx.scale(840, 740)
    ctx.arc(0, 0, 0.985, 0.25 * math.pi, 0.75 * math.pi)
    ctx.restore()
    setc(ctx, '#7fb0da', 0.8)
    ctx.set_line_width(10)
    ctx.stroke()
    # Whisker, calm
    WX, WY = 205, 850
    ellipse(ctx, WX, WY - 190, 120, 190)
    fill_stroke(ctx, A.WHISKER['body'], 6, A.WHISKER['line'])
    setc(ctx, A.WHISKER['white'])
    ellipse(ctx, WX, WY - 120, 54, 90)
    ctx.fill()
    A.draw_head(ctx, A.WHISKER, WX, WY, 1.5, eye_open=0.5, look=(0.5, 0.3), smile=wsmile, tilt=0.1, mouth=ep.mouth('whisker', tg))
    # Tiger leaning over the edge
    TX, TY = 610, 880
    ellipse(ctx, TX, TY - 230, 176, 250)
    fill_stroke(ctx, A.TIGER['body'], 7, A.TIGER['line'])
    setc(ctx, A.TIGER['stripe'])
    ctx.set_line_width(20)
    for sd in (-1, 1):
        for k in range(2):
            ctx.move_to(TX + sd * 172, TY - 300 + k * 70)
            ctx.line_to(TX + sd * 120, TY - 280 + k * 70)
            ctx.stroke()
    setc(ctx, A.TIGER['white'])
    ellipse(ctx, TX, TY - 150, 80, 120)
    ctx.fill()
    for sd in (-1, 1):
        ellipse(ctx, TX + sd * 205, 588, 56, 38)
        fill_stroke(ctx, A.TIGER['white'], 6, A.TIGER['line'])
        for k in (-1, 1):
            ctx.move_to(TX + sd * 205 + k * 18, 596)
            ctx.line_to(TX + sd * 205 + k * 18, 622)
            setc(ctx, A.TIGER['line'])
            ctx.set_line_width(4)
            ctx.stroke()
    EAR[0] = ear
    A.draw_head(ctx, A.TIGER, TX, TY, 2.6, eye_open=eye * E.blink(tg, 0.3), look=look, mouth=ep.mouth('tiger', tg), tilt=tilt,
                brows=brows, smile=smile)
    EAR[0] = 0.0
    pat = ctx.pop_group()
    # the water wobbles the picture
    hstrip = 16
    for i in range(0, 1900 // hstrip + 1):
        yy = i * hstrip
        ctx.save()
        ctx.rectangle(-300, yy, 1700, hstrip + 1)
        ctx.clip()
        ctx.translate(5.5 * math.sin(yy * 0.034 + t * 2.3) + 3.5 * math.sin(yy * 0.011 - t * 1.4), 0)
        ctx.set_source(pat)
        ctx.paint()
        ctx.restore()
    setc(ctx, (0.3, 0.5, 0.62, 0.13))
    ctx.paint()
    ctx.set_source(lin_grad(0, 1200, 0, 1900, [(0, (0.15, 0.25, 0.4, 0)), (1, (0.15, 0.25, 0.4, 0.35))]))
    ctx.paint()
    for k in range(3):
        f = (t * 0.22 + k / 3) % 1
        setc(ctx, (1, 1, 1, 0.22 * (1 - f)))
        ellipse(ctx, 420, 1380, 30 + f * 640, 30 + f * 640)
        ctx.set_line_width(3)
        ctx.stroke()
    # a neem leaf floating
    ctx.save()
    ctx.translate(330 + math.sin(t * 0.4) * 14, 1560 + math.cos(t * 0.33) * 10)
    ctx.rotate(0.5 + math.sin(t * 0.3) * 0.2)
    ctx.move_to(-56, 0)
    ctx.curve_to(-20, -26, 30, -24, 60, 0)
    ctx.curve_to(30, 22, -20, 24, -56, 0)
    fill_stroke(ctx, '#7da048', 4, (0.2, 0.3, 0.12))
    ctx.move_to(-50, 0)
    ctx.line_to(54, 0)
    setc(ctx, (0.2, 0.3, 0.12))
    ctx.set_line_width(2.5)
    ctx.stroke()
    ctx.restore()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, (0.12, 0.09, 0.08, 0.85))
    ctx.set_line_width(12)
    ctx.stroke()


# ================================================================ staging
BASE = dict(props=False, puddle_on=False, wet=0.9)
CS = 0.66
T_AT, W_AT = (505, 1256), (702, 1258)
TWO = (600, 1110, 2.3)
TCLOSE = (505, 1150, 3.3)
WCLOSE = (690, 1190, 3.1)
COOL = (0.97, 1.0, 1.04)
WARM = (1.05, 0.99, 0.9)
GOLD = (1.08, 0.98, 0.84)
MEMO = (1.04, 0.98, 0.9)
NEEM = ('neem', 0, 0, 1.0)
BACK = [('clutter', 0, 0, 1.0), NEEM, ('pud', *PUD, 1.0), ('mdrum', 0, 0, 1.0)]
CROSS = dict(brows=1.0, eye=0.62, smile=-1.0)


def st(ear=1.0, lash=1.0):
    return ('state', 0, 0, 1.0, dict(ear=ear, lash=lash))


def T(**k):
    k.setdefault('look', (0.8, 0.05))
    return Actor('tiger', 'sit', at=T_AT, scale=CS, **k)


def Wk(**k):
    k.setdefault('eye', 0.55)
    k.setdefault('look', (-0.7, -0.1))
    k.setdefault('head_lift', 0.35)
    return Actor('whisker', 'curl', at=W_AT, scale=CS, **k)


def bub(kind, x, y, s, a, tail=(-0.8, 1.0)):
    return ('bubble', x, y, s, dict(kind=kind, a=a, tail=tail))


def pop(t0):
    return lambda tl, d: smooth((tl - t0()) / 0.3) if callable(t0) else smooth((tl - t0) / 0.3)


# ================================================================ shots
EP.shot('cold1', lines=['co1'], pre=0.4, post=0.3, music='tension', tint=COOL, **BASE, cam=move((520, 1150, 2.6), (508, 1146, 3.2)),
        props_back=[st(1.0, 1.0)] + BACK,
        actors=[T(look=lambda tl, d: (0.2, 0.1) if tl < d * 0.6 else EYES, head_dy=lambda tl, d: -abs(math.sin(tl * 6.0)) * 7, **CROSS), Wk(eye=0.1, head_lift=0.1)])
EP.shot('cliffhanger', lines=['co2'], pre=0.3, post=1.2, tint=COOL, **BASE, cam=move((590, 1130, 2.0), (420, 1330, 1.7), 4.0, 9.0),
        props_back=[st(1.0, 0.8)] + BACK,
        actors=[T(look=(0.0, 0.3), **CROSS), Wk(eye=0.6, head_lift=0.5, look=lambda tl, d: (lerp(-0.7, -0.9, smooth((tl - 2) / 2)), lerp(-0.1, 0.9, smooth((tl - 2) / 2))))])
intro_slot(EP, tint=COOL, **BASE, props_back=BACK)
EP.shot('title', dur=4.4, cam=move((570, 1020, 1.12), (585, 1090, 1.42)), music='intro', tint=COOL, **BASE,
        sfx=[(0.8, 'chirp'), (3.6, 'chirp')],
        props_back=[st(1.0, 0.9)] + BACK,
        actors=[T(look=(-0.3, 0.2), **CROSS), Wk(eye=0.0)])

EP.shot('horrible', lines=['t1', 'w1'], pre=0.2, gap=0.5, post=0.3, music='playful', tint=COOL, **BASE,
        cam=move(TWO, (598, 1114, 2.42)),
        props_back=[st(1.0, 1.0)] + BACK,
        actors=[T(look=lambda tl, d: (0.2, 0.1) if tl < at('t1', 0.6) else (0.8, 0.05), **CROSS),
                Wk(eye=lambda tl, d: 0.1 + 0.5 * smooth((tl - at('t1', 0.8)) / 0.5),
                   head_lift=lambda tl, d: 0.1 + 0.3 * smooth((tl - at('t1', 0.9)) / 0.6))])

# the list of complaints: one bubble, three pictures
_B = [0.17, 0.42, 0.68]


def _kind(tl, d):
    f = (tl - at('t2')) / EP.L['t2']['dur']
    return 'megh' if f < _B[1] else ('mithu' if f < _B[2] else 'tea')


def _ba(tl, d):
    f = (tl - at('t2')) / EP.L['t2']['dur']
    if f < _B[0]:
        return 0.0
    k = min(f - b for b in _B if f >= b) * EP.L['t2']['dur']
    return smooth(k / 0.22)


EP.shot('list', lines=['t2'], pre=0.15, post=0.3, tint=COOL, **BASE,
        cam=move((530, 1130, 2.9), (536, 1124, 3.05)),
        sfx=[(lambda: at('t2', _B[0]), 'pop'), (lambda: at('t2', _B[1]), 'pop'), (lambda: at('t2', _B[2]), 'pop')],
        props_back=[st(1.0, 1.0)] + BACK,
        props_front=[bub(_kind, 612, 1062, 0.5, _ba)],
        actors=[T(look=(0.7, -0.1), brows=1.0, eye=0.7, smile=-1.0,
                  head_dy=lambda tl, d: -abs(math.sin(tl * 5.0)) * 7), Wk(eye=0.6, look=(-0.7, -0.2))])

EP.shot('pigeons', lines=['t2b'], pre=0.15, post=0.35, tint=COOL, **BASE,
        cam=move((560, 1150, 1.75), (572, 1130, 1.9)), sfx=[(0.35, 'flap')],
        props_back=[st(1.0, 1.0), ('clutter', 0, 0, 1.0), NEEM, ('flock', 800, 1500, 1.0, dict(k=lambda tl, d: tl - 0.35)),
                    ('pud', *PUD, 1.0), ('mdrum', 0, 0, 1.0)],
        actors=[T(look=lambda tl, d: (0.9, -0.6 + 0.5 * smooth((tl - 2.0) / 0.6)), brows=1.0, eye=0.7, smile=-1.0),
                Wk(eye=0.6, look=(0.4, -0.6))])

EP.shot('strange', lines=['w2', 't3'], pre=0.3, gap=0.35, post=0.3, tint=COOL, **BASE,
        cam=move((640, 1150, 2.7), (620, 1140, 2.5)),
        props_back=[st(1.0, 0.8)] + BACK,
        actors=[T(look=(0.8, 0.05), brows=1.0, eye=lambda tl, d: 0.62 + 0.3 * smooth((tl - at('t3')) / 0.2), smile=-1.0,
                  head_dy=lambda tl, d: -8 * smooth((tl - at('t3')) / 0.2)),
                Wk(eye=0.6, look=(-0.7, -0.1), smile=0.5, head_lift=0.4)])

EP.shot('tell', lines=['w3'], pre=0.25, post=0.2, tint=COOL, **BASE,
        cam=move(WCLOSE, (686, 1186, 3.25)),
        props_back=[st(1.0, 0.6)] + BACK,
        actors=[T(**CROSS), Wk(eye=0.65, look=(-0.7, -0.1), head_lift=0.45)])

# -- memory 1: Megh on the wall
WY_ = 1500
MG = (500, WY_ + 4)
_step = lambda: at('t4', 0.93)
_hiss = lambda: at('t5', 0.62)


def _tx(tl, d):
    t0, ts, th = at('t4', 0.05), _step(), _hiss()
    if tl < ts:
        return lerp(1060, 668, cl((tl - t0) / (ts - t0)))
    if tl < th + 0.15:
        return 668
    return 668 + 520 * cl((tl - th - 0.15) / 0.8) ** 0.8      # jumps back the way it came


EP.shot('megh_fb', lines=['t4', 'w4', 't5'], pre=0.2, gap=0.3, post=0.45, tint=MEMO, fade=True,
        puddle_on=False, wet=0.4,
        cam=move((560, 1390, 1.85), (575, 1395, 2.1)),
        sfx=[(0.4, 'footsteps'), (lambda: _step(), 'thud'), (lambda: _hiss(), 'hiss')],
        props_back=[st(0.7, 0.0), ('lowwall', 0, WY_, 1.0),
                    ('catp', *MG, 0.86, dict(char='megh', pose='curl',
                                              eye_open=lambda tl, d: 1.0 if tl > _step() + 0.1 else 0.0,
                                              head_lift=lambda tl, d: 0.05 + 0.85 * smooth((tl - _step()) / 0.25),
                                              mouth=lambda tl, d: 1.0 if _hiss() < tl < _hiss() + 1.0 else 0.0,
                                              look=(0.9, -0.2))),
                    ('catp', _tx, WY_ + 4, 0.86, dict(char='tiger', pose='walk',
                                                      face=lambda tl, d: 1 if tl > _hiss() + 0.15 else -1,
                                                      phase=lambda tl, d: tl * 7 if (tl < _step() or tl > _hiss() + 0.15) else 1.2,
                                                      tail_up=1.0, swagger=0.6,
                                                      eye_open=lambda tl, d: 0.25 if tl < _step() else 1.0)),
                    ('spark', 606, WY_ - 30, 1.0, dict(a=lambda tl, d: smooth((tl - _step()) / 0.1) * (1 - smooth((tl - _step() - 1.6) / 0.4)))),
                    ('hsss', 448, WY_ - 78, 1.5, dict(a=lambda tl, d: 1.0 if _hiss() < tl < _hiss() + 1.0 else 0.0))],
        props_front=[('memory', 0, 0, 1.0)])

# -- memory 2: Mithu wants to play
MI, TM = (400, 1650), (640, 1640)
_snap = lambda: at('t6', 0.24)
_cry = lambda: at('t6', 0.56)
_run = lambda: at('t6', 0.7)
EP.shot('mithu_fb', lines=['w5', 't6'], pre=0.2, gap=0.3, post=0.3, tint=MEMO, fade=True, puddle_on=False, wet=0.4,
        cam=move((520, 1500, 2.0), (530, 1505, 2.15)),
        sfx=[(0.3, 'meow'), (lambda: _run(), 'footsteps')],
        props_back=[st(1.0, 1.0),
                    ('feather', lambda tl, d: 468 + 10 * math.sin(tl * 3), lambda tl, d: 1640 if tl > _snap() else 1560 - abs(math.sin(tl * 4)) * 26, 0.8),
                    ('catp', *MI, 0.78, dict(char='mithu', pose='sit', show=lambda tl, d: 1 if tl < _run() else 0,
                                              look=(0.8, -0.1),
                                              smile=lambda tl, d: 1.0 - 2.0 * smooth((tl - _snap()) / 0.3),
                                              brows=lambda tl, d: -1.0 * smooth((tl - _snap()) / 0.3),
                                              paw_raise=lambda tl, d: 0.7 * (1 - smooth((tl - _snap()) / 0.2)),
                                              head_dy=lambda tl, d: -abs(math.sin(tl * 6)) * 14 * (1 - smooth((tl - _snap()) / 0.2))
                                              + 10 * smooth((tl - _snap()) / 0.4))),
                    ('tears', MI[0], MI[1] - 152, 1.0, dict(a=lambda tl, d: 1.0 if _cry() < tl < _run() else 0.0)),
                    ('catp', lambda tl, d: MI[0] - 700 * cl((tl - _run()) / 1.3), MI[1], 0.78,
                     dict(char='mithu', pose='walk', face=-1, run=1, show=lambda tl, d: 1 if tl >= _run() else 0,
                          phase=lambda tl, d: tl * 16, head_down=0.5, tail_up=0.1)),
                    ('catp', *TM, 0.8, dict(char='tiger', pose='sit', brows=1.0, smile=-1.0,
                                             eye_open=lambda tl, d: 0.4 if tl < _snap() else 0.75,
                                             look=lambda tl, d: (0.6, -0.2) if tl < _snap() or tl > _snap() + 1.6 else (-0.9, 0.1),
                                             mouth=lambda tl, d: 0.9 * abs(math.sin(tl * 9)) if _snap() < tl < _snap() + 1.4 else 0.0,
                                             head_dx=lambda tl, d: -12 if _snap() < tl < _snap() + 1.4 else 0))],
        props_front=[('memory', 0, 0, 1.0)])

# -- memory 3: the tea boy's cup
CR, TT = (700, 1500), (560, 1502)
_swat = lambda: at('t7', 0.2)
_fl = lambda: at('t7', 0.86)
EP.shot('tea_fb', lines=['w6', 't7'], pre=0.2, gap=0.3, post=0.6, tint=MEMO, fade=True, puddle_on=False, wet=0.4,
        cam=move((640, 1370, 2.1), (650, 1375, 2.25)),
        sfx=[(lambda: _swat() + 0.12, 'clink'), (lambda: _fl() + 0.3, 'splash')],
        props_back=[st(lambda tl, d: 1.0 - 0.9 * smooth((tl - _swat() - 0.5) / 0.3) + 0.9 * smooth((tl - _fl() - 0.2) / 0.2), 0.6),
                    ('crateP', *CR, 1.2),
                    ('glass', lambda tl, d: CR[0] - 14 + 70 * smooth((tl - _swat()) / 0.3),
                     lambda tl, d: CR[1] - 75 + 75 * smooth((tl - _swat() - 0.12) / 0.3) ** 2, 1.0,
                     dict(tip=lambda tl, d: smooth((tl - _swat()) / 0.3), spill=lambda tl, d: smooth((tl - _swat() - 0.35) / 0.8))),
                    ('catp', *TT, 0.82, dict(char='tiger', pose='sit',
                                              paw_raise=lambda tl, d: 0.95 * smooth((tl - _swat() + 0.35) / 0.3) * (1 - smooth((tl - _swat() - 0.3) / 0.4)),
                                              brows=lambda tl, d: 1.0 - 1.7 * smooth((tl - _swat() - 0.5) / 0.3),
                                              smile=lambda tl, d: -1.0 + 1.6 * smooth((tl - _swat() - 0.5) / 0.3),
                                              eye_open=lambda tl, d: 0.1 if tl > _fl() + 0.3 else (0.6 if tl < _swat() + 0.5 else 1.0),
                                              look=lambda tl, d: (0.8, 0.2) if tl < _swat() + 0.5 else ((0.0, 0.0) if tl < at('t7', 0.74) else (-0.8, -0.3)),
                                              fur_spiky=lambda tl, d: 1.0 if tl > _fl() + 0.3 else 0.0,
                                              head_dy=lambda tl, d: 12 * smooth((tl - _fl() - 0.25) / 0.1))),
                    ('flick', TT[0], TT[1] - 150, 1.0, dict(k=lambda tl, d: (tl - _fl()) / 0.3))],
        props_front=[('memory', 0, 0, 1.0)])

EP.shot('problem', lines=['t7b'], pre=0.2, post=0.5, tint=COOL, fade=True, **BASE,
        cam=move((520, 1150, 2.9), (510, 1148, 3.25)),
        props_back=[st(1.0, 1.0)] + BACK,
        actors=[T(look=(0.8, 0.05), brows=1.0, eye=0.7, smile=-1.0,
                  head_dx=lambda tl, d: 6 * smooth((tl - at('t7b', 0.6)) / 0.2)),
                Wk(eye=0.55, look=(-0.7, -0.1), head_lift=0.4)])

EP.shot('silent', lines=['n1'], pre=0.9, post=0.5, tint=COOL, **BASE,
        cam=move(WCLOSE, (440, 1470, 2.25), 1.6, 6.6), sfx=[(4.4, 'drips')],
        props_back=[st(1.0, lin(1.0, 0.5, 0, 4))] + BACK,
        actors=[T(look=lambda tl, d: (0.8, 0.05), **CROSS),
                Wk(eye=0.6, head_lift=sm(0.4, 0.55, 0.8, 2.2),
                   look=lambda tl, d: (lerp(-0.7, -0.9, smooth((tl - 0.8) / 1.2)), lerp(-0.1, 0.9, smooth((tl - 0.8) / 1.2))))])

LEAN = dict(head_dx=sm(0, -52, 0.3, 1.5), head_dy=sm(0, 30, 0.3, 1.5), tilt=sm(0, -0.2, 0.3, 1.5),
            look=lambda tl, d: (lerp(0.8, -0.7, smooth((tl - 0.2) / 0.8)), lerp(0.05, 0.9, smooth((tl - 0.2) / 0.8))))
EP.shot('look', lines=['n2'], pre=0.5, post=1.2, tint=COOL, **BASE,
        cam=move((440, 1470, 2.25), (372, 1520, 2.4), 1.0, 4.0),
        props_back=[st(1.0, 0.5), ('clutter', 0, 0, 1.0), NEEM, ('pud', *PUD, 1.0, dict(tig=sm(0, 1, 0.8, 1.6))), ('mdrum', 0, 0, 1.0)],
        actors=[T(**LEAN, **CROSS), Wk(eye=0.6, head_lift=0.55, look=(-0.9, 0.9))])

EP.shot('mirror', lines=['n3'], pre=0.7, post=0.9, set=mirror, music='discovery', tint=COOL, fade=True,
        cam=move((540, 990, 1.0), (560, 960, 1.14)), sfx=[(0.1, 'drips')],
        ear=1.0, brows=1.0, eye=0.5, lash=1.0, smile=-1.0)

LEANED = dict(head_dx=-52, head_dy=30, tilt=-0.2)
EP.shot('ears', lines=['n5a'], pre=0.5, post=0.5, tint=COOL, **BASE,
        cam=move((470, 1160, 3.2), (466, 1158, 3.4)),
        props_back=[st(sm(1.0, 0.0, 1.0, 3.6), sm(0.6, 0.0, 0.3, 1.6))] + BACK,
        actors=[T(look=(-0.7, 0.9), brows=sm(1.0, -0.5, 0.8, 3.0), eye=sm(0.62, 1.0, 0.8, 2.8), smile=sm(-1.0, -0.2, 1, 3),
                  blink=False, **LEANED),
                Wk(eye=0.5, head_lift=0.5, look=(-0.9, 0.6))])

EP.shot('ears2', lines=['n5b', 't8'], pre=0.4, gap=0.9, post=0.9, set=mirror, tint=COOL,
        cam=move((560, 960, 1.14), (575, 930, 1.3)), sfx=[(lambda: at('t8', 0.0, -0.3), 'chime')],
        ear=sm(1.0, 0.0, 0.8, 3.4), brows=sm(1.0, -0.7, 1.0, 3.6), eye=sm(0.5, 1.0, 1.0, 3.2), lash=sm(0.5, 0.0, 0.2, 1.5),
        smile=sm(-1.0, 0.0, 1.0, 3.6), wsmile=0.8)

EP.shot('meeting', lines=['w7'], pre=0.5, post=0.6, music='home', tint=WARM, **BASE,
        cam=move((650, 1160, 2.7), (620, 1145, 2.4)),
        props_back=[st(0.0, 0.0)] + BACK,
        actors=[T(look=(0.8, 0.05), brows=-0.6, eye=1.0, smile=-0.2),
                Wk(eye=0.6, look=(-0.7, -0.1), head_lift=0.45, smile=0.6)])

EP.shot('admit', lines=['t9'], pre=0.5, post=0.5, tint=WARM, **BASE,
        cam=move((530, 1130, 2.9), (536, 1126, 3.0)),
        sfx=[(lambda: at('t9', 0.22), 'pop')],
        props_back=[st(0.25, 0.0)] + BACK,
        props_front=[bub('night', 612, 1062, 0.5,
                         lambda tl, d: smooth((tl - at('t9', 0.22)) / 0.3) * (1 - smooth((tl - at('t9', 0.68)) / 0.3)))],
        actors=[T(look=lambda tl, d: (0.2, 0.7) if tl < at('t9', 0.62) else (0.8, 0.05), brows=-0.8, eye=0.85, smile=-0.3,
                  head_dy=6),
                Wk(eye=0.55, look=(-0.7, -0.1), head_lift=0.4, smile=0.6)])

EP.shot('chair', lines=['w8'], pre=0.3, post=0.4, tint=GOLD, **BASE, cam=move(WCLOSE, (686, 1186, 3.25)), props_back=[st(0.0, 0.0)] + BACK,
        actors=[T(look=(0.8, 0.05), brows=-0.5, eye=1.0), Wk(eye=0.6, look=(-0.7, -0.1), head_lift=0.45, smile=0.8)])
EP.shot('good_chair', lines=['t10', 'w9'], pre=0.3, gap=0.5, post=0.8, music='playful', tint=GOLD, **BASE, cam=move((605, 1125, 2.3), (612, 1130, 2.5)),
        props_back=[st(0.0, 0.0)] + BACK,
        actors=[T(look=(0.8, 0.05), brows=-0.3, eye=0.9, smile=1.2, tilt=giggle(0.06, 11)), Wk(eye=0.5, look=(-0.7, -0.1), head_lift=0.4, smile=1.0)])

# -- that afternoon: three small kindnesses
_c1 = lambda: at('n6', 0.42)
_c2 = lambda: at('n6', 0.58)
_A = lambda tl, d: 1 if tl < _c1() else 0
_Bw = lambda tl, d: 1 if _c1() <= tl < _c2() else 0
_C = lambda tl, d: 1 if tl >= _c2() else 0


def _acam(tl, d):
    c1, c2 = _c1(), _c2()
    if tl < c1:
        k = tl / c1
        return (330 + 10 * k, 1380, 2.5 + 0.12 * k)
    if tl < c2:
        k = (tl - c1) / (c2 - c1)
        return (610, 1590 - 6 * k, 2.3 + 0.1 * k)
    k = (tl - c2) / max(d - c2, 0.1)
    return (700, 1365, 2.3 + 0.15 * k)


EP.shot('afternoon', lines=['n6'], pre=0.4, post=0.4, tod='sunset', fade=True, puddle_on=False, wet=0.3,
        cam=FnCam(_acam), sfx=[(lambda: _c1() + 0.2, 'meow'), (lambda: _c2() + 0.5, 'purr')],
        props_back=[('catp', 270, 1475, 0.8, dict(char='megh', pose='sit', show=_A, look=(0.8, 0.0), smile=0.8, tilt=0.1)),
                    ('catp', 392, 1480, 0.8, dict(char='tiger', pose='sit', show=_A, look=(-0.8, 0.0), smile=1.0, tilt=-0.14,
                                                  head_dx=-16, eye_open=0.3)),
                    ('heart', 330, 1255, 1.0, dict(a=lambda tl, d: smooth((tl - 1.2) / 0.6) * _A(tl, d))),
                    ('catp', 520, 1700, 0.86, dict(char='mithu', pose='sit', show=_Bw, look=(0.6, -0.7), smile=1.0, paw_raise=0.8,
                                                   head_dy=lambda tl, d: -abs(math.sin(tl * 6)) * 16)),
                    ('feather', lambda tl, d: 612 + 16 * math.sin(tl * 5), lambda tl, d: 1575 - abs(math.sin(tl * 5)) * 30, 0.8, dict(show=_Bw)),
                    ('catp', 705, 1700, 0.86, dict(char='tiger', pose='sit', show=_Bw, look=(-0.6, -0.6), smile=1.0,
                                                   paw_raise=lambda tl, d: 0.5 + 0.4 * math.sin(tl * 5))),
                    ('crateP', 800, 1460, 1.0, dict(show=_C)), ('glass', 800, 1398, 0.9, dict(show=_C)),
                    ('bowl', 640, 1462, 0.5, dict(show=_C, water=1.0)),
                    ('catp', 560, 1466, 0.8, dict(char='tiger', pose='walk', show=_C, phase=0.0,
                                                  head_down=lambda tl, d: 0.85 + 0.1 * abs(math.sin(tl * 7)), tail_up=0.9)),
                    ('heart', 660, 1290, 0.9, dict(a=lambda tl, d: smooth((tl - _c2() - 0.8) / 0.6) * _C(tl, d)))])

HAPPY = [('clutter', 0, 0, 1.0), NEEM, ('flock', 850, 1640, 1.0, dict(k=0)), ('pud', *PUD, 1.0), ('mdrum', 0, 0, 1.0, dict(warm=1.0)),
         ('catp', 250, 1560, 0.78, dict(char='megh', pose='sit', look=(0.6, -0.5), smile=0.8)),
         ('catp', 880, 1790, 0.86, dict(char='mithu', pose='sit', look=(-0.5, -0.6), smile=1.0,
                                        head_dy=lambda tl, d: -abs(math.sin(tl * 5)) * 10))]
EP.shot('mood', lines=['n7'], pre=0.3, post=0.6, tod='sunset', **BASE, sfx=[(0.6, 'chirp'), (2.6, 'chime')],
        cam=move((600, 1150, 2.0), (560, 1260, 1.42)),
        props_back=HAPPY,
        props_front=[('sunwash', 560, 1300, 1.3, dict(a=sm(0, 0.5, 0.5, 4)))],
        actors=[T(look=(0.5, 0.0), smile=1.0, eye=0.95), Wk(eye=0.25, smile=0.9, head_lift=0.3)])

EP.shot('prickly', lines=['t11'], pre=0.5, post=4.2, tod='sunset', music='home', **BASE, cam=move((540, 1140, 2.5), (570, 1140, 2.1)), props_back=HAPPY,
        props_front=[('sunwash', 560, 1300, 1.3, dict(a=0.4))],
        actors=[T(look=EYES, smile=1.0, eye=1.0, brows=-0.2), Wk(eye=0.45, look=(-0.7, -0.1), smile=0.9, head_lift=0.35)])
story_end(EP, 't11')
EP.shot('end', lines=['w10'], pre=1.0, post=3.5, tod='sunset', music='wise', **BASE, props_back=HAPPY, props_front=[('sunwash', 560, 1300, 1.3, dict(a=0.5))],
        cam=move((560, 1260, 1.42), (550, 1230, 1.3)),
        actors=[T(look=(0.5, 0.0), smile=1.0, eye=0.9), Wk(eye=0.3, smile=0.9, head_lift=0.2)])

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('pigeons', 'problem', 'chair', 'good_chair'), hold={'prickly': 2.2, 'end': 1.8})
