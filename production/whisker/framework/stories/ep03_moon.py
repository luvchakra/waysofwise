"""Episode 3: The Moon in Every Puddle (jealousy). Remade 2026-12-22 like ep01/ep02 (the founder: Whisker as a big brother,
heart to heart, talking to the children, a story and not a message). Whisker hears the 'pinch' first and tells his own
silly story; Tiger sees Sultan's side for himself and makes a friend. Voices: ElevenLabs (tts='eleven').

Episode-specific sets (yellow house window, drum top, night rooftop, top-down moonlit alley, window cutaway) live in
this file; a shot's `set=` may be a function here: set_fn(ctx, ep, shot, tl, tg, **options).
"""
import math, random
import numpy as np
import cairo
import whisker.engine as E
import whisker.score as SC
from whisker.engine import *
from whisker.remake import *

# ------------------------------------------------------------------ hooks (episode-local, idempotent)
if not getattr(E, '_ep03_hook', False):
    _orig_draw_set = E.draw_set

    def _draw_set(ctx, ep, s, tl, tg):
        if callable(s.set):
            kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items() if k not in ('tod', 'rain', 'dim')}
            s.set(ctx, ep, s, tl, tg, **kw)
        else:
            _orig_draw_set(ctx, ep, s, tl, tg)
    E.draw_set = _draw_set
    E._ep03_hook = True

if not getattr(SC.Mix, '_ep03_hook', False):
    _orig_sfx = SC.Mix.sfx_at

    def _sfx_at(self, t, name):
        SR = SC.SR
        if name.startswith('crickets:'):
            D = float(name.split(':')[1])
            n = int(D * SR)
            tm = np.arange(n) / SR
            out = np.zeros(n)
            for f, rate, ph, g in ((4300, 1.7, 0.0, 1.0), (3750, 1.25, 0.4, 0.7), (4900, 2.1, 0.7, 0.45)):
                gate = (((tm * rate + ph) % 1) < 0.34).astype(float)
                pulse = 0.5 + 0.5 * np.sin(2 * np.pi * 34 * tm)
                out += np.sin(2 * np.pi * f * tm) * SC.lp(gate, 40) * pulse * g
            out *= np.clip(tm / 1.5, 0, 1) * np.clip((D - tm) / 1.5, 0, 1)
            self.add(self.sfx, t, out, 0.011)
        elif name.startswith('chime'):
            f = [1174.7, 1318.5, 1568.0, 1760.0, 2349.3][int(name[5:] or 0)]
            m = int(2.2 * SR)
            tm = np.arange(m) / SR
            s = np.sin(2 * np.pi * f * tm) * np.exp(-tm * 3.2) + 0.35 * np.sin(2 * np.pi * f * 2.01 * tm) * np.exp(-tm * 5)
            self.add(self.sfx, t, s * np.clip(tm / 0.004, 0, 1), 0.05)
        elif name == 'wind':
            m = int(5.0 * SR)
            tm = np.arange(m) / SR
            s = SC.lp(SC.lp(self.rng.standard_normal(m), 700), 500) * np.sin(np.pi * tm / 5.0) ** 2
            self.add(self.sfx, t, s, 0.22)
        elif name == 'softmeow':
            m = int(0.8 * SR)
            tm = np.arange(m) / SR
            f = 620 + 180 * np.sin(np.pi * tm / 0.8) - 120 * tm
            ph = 2 * np.pi * np.cumsum(f) / SR
            s = (np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)) * SC.adsr(m, 0.08, 0.3, 0.7, 0.3)
            self.add(self.sfx, t, SC.lp(s, 2200), 0.035)
        else:
            _orig_sfx(self, t, name)
    SC.Mix.sfx_at = _sfx_at
    SC.Mix._ep03_hook = True

S = SPOTS
EP = Episode(
    id='ep03', title="Who Dropped the Moon in a Puddle?",
    nugget="Psst... there's a moon in your puddle too!",
    nugget_sub='And the cat in the big window might be looking at yours.',
    source='Tao Te Ching, chapter 44, and the Zen moon in a dewdrop', tod='dusk', rain=False, seed=3, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', "[warmly] Have you ever looked at somebody else's things, and suddenly your own didn't feel nice any more? [softly] One evening, that happened to Tiger."),
    ('co2', 'tiger', '[annoyed] Cream! A velvet cushion! And a silver BELL! [sad] And what have I got? Old roti.'),
    ('co3', 'tiger', '[whispers] I wish I was him.'),
    ('co4', 'narrator', '[whispers] But the white cat in the window had a secret. And Tiger was going to find it out, that very night.'),
    ('n1', 'narrator', '[warmly] At the end of the alley stood a yellow house, with a big glass window. And in that window sat Sultan. Every day he had cream in a china saucer. And every day, Tiger watched him.'),
    ('t1', 'tiger', "[grumpy] Look at him, Whisker. He doesn't even have to run for it."),
    ('w1', 'whisker', "[gently] You've been looking at that window a lot, little one."),
    ('t2', 'tiger', "[upset] I'm faster than him. I'm nicer than him! [sad] So why does he get everything?"),
    ('w2', 'whisker', '[softly] That sounds like it really hurts.'),
    ('t3', 'tiger', '[softly] It does. Right here. Like a little pinch. [sad] Even my roti tastes sad now.'),
    ('w3', 'whisker', '[warmly] I know that pinch. When I was young, there was a cat with a long, fluffy tail. [chuckles] I looked at that tail so much, I walked into a wall.'),
    ('t4', 'tiger', '[giggles] You did not!'),
    ('w4', 'whisker', '[amused] I did. Twice. [warmly] Come on. I want to show you my favourite place.'),
    ('n2', 'narrator', '[softly] That night, when the moon was high, they climbed up and up, across the tin roofs.'),
    ('n3', 'narrator', '[in awe] It had rained that evening. And down below, in every single puddle, there was a moon.'),
    ('t5', 'tiger', '[in awe] Whisker... how many moons are there?'),
    ('w5', 'whisker', '[playful] You tell me. Shall we all count?'),
    ('c1', 'tiger', '[curious] One in the big puddle.'),
    ('c2', 'tiger', '[happy] One in the bucket!'),
    ('c3', 'tiger', '[excited] One on top of the drum!'),
    ('c4', 'tiger', "[excited] One in Megh's water bowl!"),
    ('c5', 'tiger', "[laughs] They're everywhere!"),
    ('t6', 'tiger', "[thoughtful] And the one in the puddle is just as round as the big one up there. [in awe] It's the same moon."),
    ('n4', 'narrator', '[softly] Then Tiger looked down at the yellow house. The velvet cushion was empty. Sultan was pressed against the glass, looking up.'),
    ('t7', 'tiger', "[surprised] He's... looking at us."),
    ('w6', 'whisker', "[softly] He's there every night. I wave my tail, and he taps the glass."),
    ('t8', 'tiger', "[softly] Can't he come out?"),
    ('w7', 'whisker', "[gently] That door stays shut. I don't think he's ever felt the rain."),
    ('t9', 'tiger', "[sad] Oh. [softly] He's got a bell, and nobody to play with. [voice breaking] And I was being so cross with him."),
    ('w8', 'whisker', "[warmly] You didn't know. The pinch comes to me too, sometimes. Even now. [softly] It gets smaller when I tell you about it."),
    ('t10', 'tiger', '[curious] Do you get that pinch, sometimes? [softly] When somebody has something that you want?'),
    ('t11', 'tiger', "[thoughtful] I've got a whole sky. And puddles. [warmly] And you."),
    ('w9', 'whisker', "[touched] And I've got you."),
    ('n5', 'narrator', '[warmly] The next morning, Tiger ate his old roti in the sun. And do you know, it tasted lovely.'),
    ('n6', 'narrator', '[softly] Then he trotted all the way down to the yellow house, and put his nose against the glass.'),
    ('t12', 'tiger', "[warmly] Hello, Sultan. I'm Tiger. [excited] Tonight, I'll wave to you from the roof!"),
    ('n7', 'narrator', '[whispers] And on the other side of the glass, a little silver bell went ting, ting, ting.'),
    ('t13', 'tiger', '[happy] Whisker! He said hello back!'),
    ('w10', 'whisker', "[warmly] When you see the moon tonight, little one, wave to it. [softly] Somebody else is looking at it too."),
])

BIG = (-600, -800, 2400, 3600)
NIGHT_TINT = (0.9, 0.94, 1.04)


def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def draw_actors(ctx, actors, s, tl, tg, ep, night=None):
    """night=(r, g, b): multiply the cats by a moonlight colour so they sit in the night scene."""
    if not actors:
        return
    if night is None:
        for a in actors:
            a.draw(ctx, tl, tg, s.dur, ep)
        return
    ctx.push_group()
    for a in actors:
        a.draw(ctx, tl, tg, s.dur, ep)
    pat = ctx.pop_group()
    ctx.set_source(pat)
    ctx.paint()
    ctx.set_operator(cairo.OPERATOR_MULTIPLY)
    ctx.set_source_rgba(*night, 1)
    ctx.mask(pat)
    ctx.set_operator(cairo.OPERATOR_OVER)


def moon_disc(ctx, x, y, r, t=0.0, glow=1.0, water=False, seed=0):
    ctx.set_source(rad_grad(x, y, r * 0.6, r * 3.4, [(0, (0.85, 0.9, 1, 0.42 * glow)), (0.4, (0.7, 0.8, 1, 0.14 * glow)), (1, (0.6, 0.7, 1, 0))]))
    ellipse(ctx, x, y, r * 3.4, r * 3.4)
    ctx.fill()
    if water:
        # reflection wobbles gently
        for k in range(3):
            f = (t * 0.28 + k / 3 + seed * 0.37) % 1
            setc(ctx, (1, 1, 0.95, 0.30 * (1 - f) * glow))
            ellipse(ctx, x, y, r * (1.1 + f * 1.5), r * (1.1 + f * 1.5) * 0.92)
            ctx.set_line_width(max(1.2, r * 0.045))
            ctx.stroke()
        wob = 1 + 0.02 * math.sin(t * 1.7 + seed)
        ellipse(ctx, x, y, r * wob, r / wob)
    else:
        ellipse(ctx, x, y, r, r)
    ctx.set_source(rad_grad(x - r * 0.25, y - r * 0.25, r * 0.1, r * 1.15, [(0, '#fffef4'), (0.75, '#f7f1d4'), (1, '#e2dcc4')]))
    ctx.fill()
    rnd = random.Random(5)
    for _ in range(6):
        a, d = rnd.uniform(0, 6.28), rnd.uniform(0.1, 0.62)
        setc(ctx, (0.62, 0.62, 0.66, 0.16))
        ellipse(ctx, x + math.cos(a) * d * r, y + math.sin(a) * d * r, rnd.uniform(0.1, 0.24) * r, rnd.uniform(0.08, 0.18) * r)
        ctx.fill()


# ================================================================== SET: the yellow house window
WIN = (204, 654, 876, 1306)   # inner glass rectangle
CUSHION = (470, 1232)


def roti(ctx, x, y, s=1.0, bite=0.0):
    ctx.save()
    ellipse(ctx, x, y, 58 * s, 17 * s)
    ctx.clip()
    ellipse(ctx, x, y, 58 * s, 17 * s)
    setc(ctx, '#e2bd7c')
    ctx.fill()
    rnd = random.Random(8)
    for _ in range(9):
        setc(ctx, '#9a6a34', 0.7)
        ellipse(ctx, x + rnd.uniform(-44, 44) * s, y + rnd.uniform(-10, 10) * s, rnd.uniform(3, 8) * s, rnd.uniform(1.5, 3.5) * s)
        ctx.fill()
    ctx.restore()
    ellipse(ctx, x, y, 58 * s, 17 * s)
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    if bite > 0:
        for k in range(int(1 + bite * 3)):
            ellipse(ctx, x + (50 - k * 22) * s, y - (12 - k * 2) * s, 17 * s, 11 * s)
            setc(ctx, '#3b6f9c')
            ctx.fill()


def velvet_cushion(ctx, x, y, s=1.0, moon=0.0):
    ctx.move_to(x - 200 * s, y)
    ctx.curve_to(x - 210 * s, y - 62 * s, x - 100 * s, y - 70 * s, x, y - 66 * s)
    ctx.curve_to(x + 100 * s, y - 70 * s, x + 210 * s, y - 62 * s, x + 200 * s, y)
    ctx.curve_to(x + 206 * s, y + 34 * s, x - 206 * s, y + 34 * s, x - 200 * s, y)
    ctx.close_path()
    ctx.set_source(lin_grad(0, y - 70 * s, 0, y + 30 * s, [(0, '#d8343c'), (0.55, '#a81a2a'), (1, '#6e0e1c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    # velvet sheen + dent
    setc(ctx, (1, 0.75, 0.7, 0.28 + 0.3 * moon))
    ellipse(ctx, x - 20 * s, y - 46 * s, 120 * s, 12 * s)
    ctx.fill()
    setc(ctx, (0.3, 0, 0.05, 0.35))
    ellipse(ctx, x, y - 30 * s, 90 * s, 10 * s)
    ctx.fill()
    ctx.move_to(x - 196 * s, y + 4 * s)
    ctx.curve_to(x - 100 * s, y + 26 * s, x + 100 * s, y + 26 * s, x + 196 * s, y + 4 * s)
    setc(ctx, '#f0c040')
    ctx.set_line_width(5 * s)
    ctx.stroke()
    for k in (-1, 1):
        tx, ty = x + k * 200 * s, y
        setc(ctx, '#f0c040')
        ellipse(ctx, tx, ty, 9 * s, 9 * s)
        ctx.fill()
        for j in range(-2, 3):
            ctx.move_to(tx, ty + 4 * s)
            ctx.line_to(tx + j * 5 * s + k * 6 * s, ty + 40 * s)
            ctx.set_line_width(3 * s)
            ctx.stroke()


def saucer(ctx, x, y, s=1.0):
    ellipse(ctx, x, y + 6 * s, 70 * s, 14 * s)
    setc(ctx, (0, 0, 0, 0.25))
    ctx.fill()
    ellipse(ctx, x, y, 68 * s, 17 * s)
    fill_stroke(ctx, '#fdfdfb', 3)
    ellipse(ctx, x, y, 60 * s, 13.5 * s)
    setc(ctx, '#3a62c4')
    ctx.set_line_width(2.5 * s)
    ctx.stroke()
    ellipse(ctx, x, y - 1 * s, 46 * s, 9.5 * s)
    setc(ctx, '#fff3d0')
    ctx.fill()
    setc(ctx, (1, 1, 1, 0.9))
    ellipse(ctx, x - 14 * s, y - 3 * s, 16 * s, 3 * s)
    ctx.fill()


def set_house(ctx, ep, s, tl, tg, night=0.0, inside=(), fog=None, show_saucer=True, lamp=0.0):
    x0, y0, x1, y1 = WIN
    # --- wall
    ctx.rectangle(*BIG)
    ctx.set_source(lin_grad(0, 200, 0, 1900, [(0, '#f7cf5e'), (0.6, '#eeb53c'), (1, '#d99a2c')]))
    ctx.fill()
    rnd = random.Random(17)
    for _ in range(46):
        setc(ctx, mix('#fbe08a', '#c98a22', rnd.random()), 0.22)
        rrect(ctx, rnd.uniform(-200, 1200), rnd.uniform(0, 1750), rnd.uniform(60, 220), rnd.uniform(30, 110), 14)
        ctx.fill()
    for _ in range(26):   # hairline cracks
        cx_, cy_ = rnd.uniform(-100, 1150), rnd.uniform(100, 1700)
        ctx.move_to(cx_, cy_)
        ctx.rel_curve_to(10, 20, -14, 40, 6, rnd.uniform(50, 110))
        setc(ctx, (0.55, 0.36, 0.1, 0.22))
        ctx.set_line_width(2)
        ctx.stroke()
    # painted skirting band
    ctx.rectangle(-600, 1560, 2400, 150)
    setc(ctx, '#b9532e')
    ctx.fill()
    ctx.rectangle(-600, 1552, 2400, 12)
    setc(ctx, '#f4e7cf')
    ctx.fill()
    # terracotta roof eave across the top
    ctx.rectangle(-600, -800, 2400, 1010)
    setc(ctx, '#8a3f26')
    ctx.fill()
    for k in range(-8, 26):
        xx = k * 74
        ctx.move_to(xx, 150)
        ctx.curve_to(xx + 6, 240, xx + 68, 240, xx + 74, 150)
        ctx.close_path()
        fill_stroke(ctx, '#c4623a' if k % 2 else '#b45530', 3)
    ctx.rectangle(-600, 222, 2400, 20)
    setc(ctx, (0.25, 0.12, 0.05, 0.35))
    ctx.fill()
    # ground
    ctx.rectangle(-600, 1710, 2400, 900)
    ctx.set_source(lin_grad(0, 1710, 0, 2200, [(0, '#8d7566'), (1, '#4a3f3a')]))
    ctx.fill()
    for _ in range(70):
        setc(ctx, mix('#5a4a42', '#a8907e', rnd.random()), 0.5)
        ellipse(ctx, rnd.uniform(-300, 1400), rnd.uniform(1730, 2200), rnd.uniform(20, 60), rnd.uniform(7, 16))
        ctx.fill()
    if night > 0:
        ctx.rectangle(*BIG)
        setc(ctx, (0.05, 0.07, 0.24, 0.72 * night))
        ctx.fill()
        # moonlight falling across the wall from the upper right
        poly(ctx, [(1300, 250), (2000, 250), (1100, 2300), (200, 2300)])
        setc(ctx, (0.6, 0.7, 1, 0.10 * night))
        ctx.fill()
    # --- window: outer casing
    rrect(ctx, x0 - 62, y0 - 62, x1 - x0 + 124, y1 - y0 + 124, 18)
    setc(ctx, (0, 0, 0, 0.22))
    ctx.fill()
    rrect(ctx, x0 - 54, y0 - 70, x1 - x0 + 108, y1 - y0 + 124, 16)
    fill_stroke(ctx, mix('#f6efe0', '#56608c', 0.62 * night), 5)
    # --- interior
    ctx.save()
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    ctx.clip()
    ctx.set_source(lin_grad(0, y0, 0, y1, [(0, '#5a2f4a'), (0.6, '#8a4a52'), (1, '#6a3840')]))
    ctx.paint()
    rnd = random.Random(3)
    for iy in range(8):          # wallpaper motif
        for ix in range(9):
            px, py = x0 + 40 + ix * 80 + (iy % 2) * 40, y0 + 40 + iy * 70
            setc(ctx, '#e8b860', 0.22)
            ellipse(ctx, px, py, 7, 11)
            ctx.fill()
    # framed picture + lamp
    ctx.rectangle(x0 + 150, y0 + 70, 150, 190)
    fill_stroke(ctx, '#d9a441', 5)
    ctx.rectangle(x0 + 166, y0 + 86, 118, 158)
    setc(ctx, '#3d6a80')
    ctx.fill()
    setc(ctx, '#f6e7c0')
    ellipse(ctx, x0 + 225, y0 + 150, 24, 30)
    ctx.fill()
    lx, ly = x1 - 190, y0 + 250
    L = max(lamp, 0.25 * (1 - night))
    ctx.set_source(rad_grad(lx, ly, 10, 520, [(0, (1, 0.85, 0.5, 0.75 * L)), (1, (1, 0.7, 0.4, 0))]))
    ctx.paint()
    poly(ctx, [(lx - 60, ly + 40), (lx + 60, ly + 40), (lx + 36, ly - 50), (lx - 36, ly - 50)])
    fill_stroke(ctx, mix('#b0764a', '#ffd98a', L), 4)
    ctx.rectangle(lx - 5, ly + 40, 10, 420)
    setc(ctx, '#3a2a22')
    ctx.fill()
    # window seat
    ctx.rectangle(x0 - 10, 1232, x1 - x0 + 20, 90)
    ctx.set_source(lin_grad(0, 1232, 0, 1320, [(0, '#a87044'), (1, '#6a4024')]))
    ctx.fill()
    ctx.rectangle(x0 - 10, 1228, x1 - x0 + 20, 8)
    setc(ctx, '#d19a62')
    ctx.fill()
    if night > 0:
        ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
        setc(ctx, (0.04, 0.05, 0.2, 0.62 * night * (1 - 0.5 * lamp)))
        ctx.fill()
        # moonlight pool on the empty cushion
        poly(ctx, [(x0 + 420, y0), (x0 + 640, y0), (CUSHION[0] + 150, 1300), (CUSHION[0] - 230, 1300)])
        setc(ctx, (0.7, 0.8, 1, 0.16 * night))
        ctx.fill()
    velvet_cushion(ctx, *CUSHION, 1.0, moon=night)
    if show_saucer:
        saucer(ctx, 760, 1262, 0.9)
    draw_actors(ctx, inside, s, tl, tg, ep, night=(0.74, 0.8, 1.0) if night > 0.5 else None)
    # curtains
    for side in (0, 1):
        cx_ = x0 if side == 0 else x1
        d = 1 if side == 0 else -1
        ctx.move_to(cx_, y0)
        ctx.line_to(cx_ + d * 150, y0)
        ctx.curve_to(cx_ + d * 130, y0 + 260, cx_ + d * 60, y0 + 380, cx_ + d * 30, y0 + 470)
        ctx.line_to(cx_ + d * 70, y0 + 620)
        ctx.line_to(cx_, y0 + 640)
        ctx.close_path()
        ctx.set_source(lin_grad(cx_, 0, cx_ + d * 150, 0, [(0, '#7a1f3a'), (0.5, '#b03a56'), (1, '#6a1830')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
        for k in range(1, 4):
            ctx.move_to(cx_ + d * k * 36, y0)
            ctx.curve_to(cx_ + d * k * 32, y0 + 200, cx_ + d * k * 18, y0 + 360, cx_ + d * 28, y0 + 468)
            setc(ctx, (0.25, 0.03, 0.1, 0.4))
            ctx.set_line_width(3)
            ctx.stroke()
        setc(ctx, '#f0c040')
        ellipse(ctx, cx_ + d * 30, y0 + 470, 13, 9)
        ctx.fill()
    if night > 0:
        ctx.rectangle(x0, y0, x1 - x0, 640)
        setc(ctx, (0.04, 0.05, 0.2, 0.25 * night))
        ctx.fill()
    # breath fog on the glass
    if fog:
        fx, fy, fa = fog
        pulse = 0.75 + 0.25 * math.sin(tg * 1.9)
        ctx.set_source(rad_grad(fx, fy, 6, 92 * pulse, [(0, (0.92, 0.95, 1, 0.62 * fa)), (0.6, (0.9, 0.94, 1, 0.3 * fa)), (1, (0.9, 0.94, 1, 0))]))
        ellipse(ctx, fx, fy, 100, 100)
        ctx.fill()
    # glass sheen
    setc(ctx, (0.75, 0.88, 1, 0.07 + 0.05 * night))
    ctx.paint()
    for dx, w_, a in ((120, 70, 0.16), (230, 26, 0.12), (520, 44, 0.10)):
        poly(ctx, [(x0 + dx + 240, y0), (x0 + dx + 240 + w_, y0), (x0 + dx + w_ - 60, y1), (x0 + dx - 60, y1)])
        setc(ctx, (1, 1, 1, a))
        ctx.fill()
    ctx.restore()
    # frame
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    setc(ctx, mix('#2f7f78', '#16264a', 0.5 * night))
    ctx.set_line_width(26)
    ctx.stroke()
    ctx.rectangle(x0 - 13, y0 - 13, x1 - x0 + 26, y1 - y0 + 26)
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(x0 + 13, y0 + 13, x1 - x0 - 26, y1 - y0 - 26)
    ctx.stroke()
    # sill
    rrect(ctx, x0 - 84, y1 + 44, x1 - x0 + 168, 46, 8)
    fill_stroke(ctx, mix('#e9dcc4', '#4c5684', 0.6 * night), 4)
    # flower pots on the sill ends
    for px in (x0 - 40, x1 + 40):
        poly(ctx, [(px - 30, y1 + 4), (px + 30, y1 + 4), (px + 22, y1 + 46), (px - 22, y1 + 46)])
        fill_stroke(ctx, mix('#c4623a', '#3a2c50', 0.55 * night), 3)
        for k in range(6):
            ang = -math.pi / 2 + (k - 2.5) * 0.36 + math.sin(tg * 1.2 + k + px) * 0.04
            ex, ey = px + math.cos(ang) * 58, y1 + 4 + math.sin(ang) * 58
            ctx.move_to(px, y1 + 4)
            ctx.line_to(ex, ey)
            setc(ctx, mix('#3f7a3a', '#1c3350', 0.6 * night))
            ctx.set_line_width(5)
            ctx.stroke()
            setc(ctx, mix('#f29a1a' if k % 2 else '#e8c22a', '#56608c', 0.6 * night))
            ellipse(ctx, ex, ey, 11, 11)
            ctx.fill()
    draw_actors(ctx, s.actors, s, tl, tg, ep, night=(0.5, 0.56, 0.9) if night > 0.5 else None)


# ================================================================== SET: on top of the blue drum
DRUM_X, DRUM_Y, DRUM_S = 330, 1840, 1.95
DTOP = DRUM_Y - 210 * DRUM_S          # y of the lid
ON_DRUM_W, ON_DRUM_T = (250, DTOP + 4), (455, DTOP + 10)


def set_drum(ctx, ep, s, tl, tg, tod='dusk', rays=0.25, props=(), grey=0.0):
    alley(ctx, tg, tod=tod, rain=False, mud=0.15, wet=0.5)
    drum(ctx, DRUM_X, DRUM_Y, DRUM_S)
    draw_props(ctx, [p for p in props if p[0] != 'roti'], tl, tg, s.dur)
    for p in props:
        if p[0] == 'roti':
            ex = p[4] if len(p) > 4 else {}
            roti(ctx, V(p[1], tl, s.dur), V(p[2], tl, s.dur), V(p[3], tl, s.dur), bite=V(ex.get('bite', 0), tl, s.dur))
    draw_actors(ctx, s.actors, s, tl, tg, ep)
    if rays and TOD[tod]['rays']:
        light_rays(ctx, tg, rays * TOD[tod]['rays'])
    if grey > 0:
        ctx.save()
        ctx.identity_matrix()
        ctx.set_operator(cairo.OPERATOR_HSL_SATURATION)
        ctx.set_source_rgba(0.5, 0.5, 0.5, 0.75 * grey)
        ctx.paint()
        ctx.restore()


# ================================================================== SET: the rooftop at night
LEDGE_Y = 1500
MOON = (800, 860, 118)


def tin_roof(ctx, pts, base, hi, n=14, t=0.0):
    poly(ctx, pts)
    setc(ctx, base)
    ctx.fill_preserve()
    setc(ctx, (0.03, 0.04, 0.12))
    ctx.set_line_width(4)
    ctx.stroke()
    (ax, ay), (bx, by), (cx_, cy_), (dx, dy) = pts
    for k in range(1, n):
        f = k / n
        ctx.move_to(lerp(ax, bx, f), lerp(ay, by, f))
        ctx.line_to(lerp(dx, cx_, f), lerp(dy, cy_, f))
        setc(ctx, hi, 0.30 if k % 2 else 0.12)
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.move_to(ax, ay)
    ctx.line_to(bx, by)
    setc(ctx, hi, 0.75)
    ctx.set_line_width(4)
    ctx.stroke()


def set_roof(ctx, ep, s, tl, tg, wind=0.0, front=(), window_glow=0.6):
    ctx.rectangle(*BIG)
    ctx.set_source(lin_grad(0, -300, 0, 1250, [(0, '#050818'), (0.35, '#0c1438'), (0.7, '#1e2c66'), (1, '#44508e')]))
    ctx.fill()
    rnd = random.Random(21)
    for _ in range(170):
        sx, sy = rnd.uniform(-300, 1400), rnd.uniform(-300, 1120)
        tw = 0.55 + 0.45 * math.sin(tg * rnd.uniform(1.2, 3.2) + rnd.random() * 9)
        r = rnd.choice((1.6, 1.6, 2.2, 2.2, 3.2))
        setc(ctx, (1, 1, 0.92, rnd.uniform(0.35, 0.95) * tw))
        ellipse(ctx, sx, sy, r, r)
        ctx.fill()
        if r > 3:
            setc(ctx, (1, 1, 0.95, 0.35 * tw))
            ctx.set_line_width(1.2)
            ctx.move_to(sx - 9, sy)
            ctx.line_to(sx + 9, sy)
            ctx.move_to(sx, sy - 9)
            ctx.line_to(sx, sy + 9)
            ctx.stroke()
    mx, my, mr = MOON
    moon_disc(ctx, mx, my, mr, tg, glow=1.2)
    # drifting thin clouds
    rnd = random.Random(4)
    for k in range(7):
        cx_ = (rnd.uniform(-300, 1400) + tg * rnd.uniform(5, 11)) % 1900 - 400
        cy_ = rnd.uniform(620, 1080)
        for j in range(5):
            setc(ctx, (0.62, 0.7, 0.95, 0.10))
            ellipse(ctx, cx_ + j * 60 - 120, cy_ + rnd.uniform(-8, 8), rnd.uniform(80, 140), rnd.uniform(10, 20))
            ctx.fill()
    # the lake across the city, holding its own moon
    ctx.rectangle(-600, 1118, 1180, 44)
    ctx.set_source(lin_grad(0, 1118, 0, 1162, [(0, '#8fa2e0'), (1, '#3c4a8c')]))
    ctx.fill()
    for k in range(9):
        setc(ctx, (1, 1, 0.95, 0.5 + 0.3 * math.sin(tg * 2 + k)))
        ellipse(ctx, 250 + math.sin(k * 2.1) * 26, 1124 + k * 4, 30 - k * 2.4, 1.8)
        ctx.fill()
    # far city
    rnd = random.Random(12)
    x = -500
    while x < 1500:
        w_ = rnd.uniform(46, 110)
        h_ = rnd.uniform(50, 230) if not (60 < x < 440) else rnd.uniform(14, 36)
        ctx.rectangle(x, 1170 - h_, w_, h_ + 200)
        setc(ctx, mix('#141b44', '#222c62', rnd.random()))
        ctx.fill()
        for _ in range(int(h_ / 26)):
            if rnd.random() < 0.6:
                setc(ctx, '#ffd98a', rnd.uniform(0.5, 0.95))
                ctx.rectangle(x + rnd.uniform(6, w_ - 14), 1170 - rnd.uniform(14, h_ - 8), 7, 10)
                ctx.fill()
        x += w_ - 4
    # palace dome by the lake
    setc(ctx, '#18204e')
    ctx.rectangle(120, 1090, 150, 80)
    ctx.fill()
    ctx.arc(195, 1090, 46, math.pi, 0)
    ctx.fill()
    for k in range(4):
        setc(ctx, '#ffd98a', 0.85)
        ctx.rectangle(136 + k * 34, 1118, 14, 26)
        ctx.fill()
    # middle roofs
    tin_roof(ctx, [(-300, 1250), (330, 1215), (380, 1420), (-300, 1470)], '#1b2452', (0.6, 0.7, 1), 12)
    tin_roof(ctx, [(470, 1290), (1010, 1240), (1400, 1300), (1400, 1470), (430, 1470)][:4], '#202b5e', (0.6, 0.7, 1), 11)
    tin_roof(ctx, [(900, 1330), (1500, 1300), (1500, 1500), (860, 1500)], '#182048', (0.6, 0.7, 1), 9)
    # water tank + antenna + clothesline
    ctx.rectangle(60, 1085, 130, 150)
    setc(ctx, '#0f1538')
    ctx.fill()
    ellipse(ctx, 125, 1085, 65, 16)
    setc(ctx, '#3b4a8a')
    ctx.fill()
    for lx in (72, 178):
        ctx.rectangle(lx - 4, 1235, 8, 40)
        setc(ctx, '#0f1538')
        ctx.fill()
    setc(ctx, (0.04, 0.05, 0.14))
    ctx.set_line_width(4)
    ctx.move_to(980, 1300)
    ctx.line_to(980, 1050)
    ctx.move_to(940, 1080)
    ctx.line_to(1020, 1080)
    ctx.move_to(950, 1110)
    ctx.line_to(1010, 1110)
    ctx.stroke()
    ctx.move_to(190, 1090)
    ctx.curve_to(400, 1150, 760, 1150, 980, 1070)
    ctx.set_line_width(2)
    ctx.stroke()
    for k, (cx_, w_, h_, col) in enumerate(((250, 50, 80, '#5a2a56'), (318, 30, 46, '#8e93b8'), (820, 44, 70, '#27407e'))):
        sway = math.sin(tg * (1.3 + wind) + k) * (4 + 14 * wind)
        yy = (1112, 1124, 1108)[k]
        poly(ctx, [(cx_, yy), (cx_ + w_, yy + 2), (cx_ + w_ + sway, yy + h_), (cx_ + sway, yy + h_ - 4)])
        fill_stroke(ctx, col, 2)
    # warm light spilling up from the yellow house below the ledge
    if window_glow > 0:
        ctx.set_source(rad_grad(720, 2050, 30, 620, [(0, (1, 0.78, 0.4, 0.5 * window_glow)), (1, (1, 0.7, 0.4, 0))]))
        ctx.rectangle(*BIG)
        ctx.fill()
    # the ledge the cats sit on
    ctx.rectangle(-600, LEDGE_Y + 44, 2400, 1400)
    ctx.set_source(lin_grad(0, LEDGE_Y + 44, 0, LEDGE_Y + 620, [(0, '#151b42'), (1, '#0a0e28')]))
    ctx.fill()
    rnd = random.Random(31)
    for _ in range(40):   # brick hints
        bx, by = rnd.uniform(-400, 1400), rnd.uniform(LEDGE_Y + 70, LEDGE_Y + 520)
        ctx.rectangle(bx, by, 86, 30)
        setc(ctx, (0.3, 0.36, 0.7, 0.10))
        ctx.fill()
    ctx.rectangle(-600, LEDGE_Y - 14, 2400, 60)
    ctx.set_source(lin_grad(0, LEDGE_Y - 14, 0, LEDGE_Y + 46, [(0, '#7f8fd0'), (0.3, '#56639f'), (1, '#2a3368')]))
    ctx.fill()
    ctx.rectangle(-600, LEDGE_Y - 14, 2400, 5)
    setc(ctx, (0.85, 0.9, 1, 0.75))
    ctx.fill()
    # drainpipe they climbed
    ctx.rectangle(1010, LEDGE_Y - 30, 34, 1200)
    ctx.set_source(lin_grad(1010, 0, 1044, 0, [(0, '#2a3368'), (0.4, '#6c7bc0'), (1, '#1a2150')]))
    ctx.fill()
    ctx.rectangle(1000, LEDGE_Y - 44, 54, 22)
    setc(ctx, '#3d4a8a')
    ctx.fill()
    wx, wy = 600, LEDGE_Y + 250
    ctx.set_source(rad_grad(wx + 110, wy + 130, 30, 520, [(0, (1, 0.8, 0.45, 0.42 * window_glow)), (1, (1, 0.7, 0.4, 0))]))
    ctx.rectangle(-600, LEDGE_Y + 46, 2400, 1400)
    ctx.fill()
    rrect(ctx, wx - 16, wy - 16, 252, 292, 10)
    setc(ctx, '#39457e')
    ctx.fill()
    ctx.rectangle(wx, wy, 220, 260)
    ctx.set_source(lin_grad(0, wy, 0, wy + 260, [(0, '#ffd98a'), (1, '#f2a04a')]))
    ctx.fill()
    setc(ctx, '#39457e')
    ctx.set_line_width(8)
    ctx.move_to(wx + 110, wy)
    ctx.line_to(wx + 110, wy + 260)
    ctx.move_to(wx, wy + 90)
    ctx.line_to(wx + 220, wy + 90)
    ctx.stroke()
    poly(ctx, [(wx, wy), (wx + 70, wy), (wx + 40, wy + 260), (wx, wy + 260)])
    setc(ctx, '#8a2a48', 0.9)
    ctx.fill()
    rnd = random.Random(61)
    for vx in (150, 190, 236, 900, 940):
        ln = rnd.uniform(120, 300)
        ctx.move_to(vx, LEDGE_Y + 40)
        ctx.curve_to(vx + 14, LEDGE_Y + 40 + ln * 0.4, vx - 14, LEDGE_Y + 40 + ln * 0.7, vx + math.sin(tg * 1.1 + vx) * (6 + 10 * wind), LEDGE_Y + 40 + ln)
        setc(ctx, '#27507a')
        ctx.set_line_width(4)
        ctx.stroke()
        for j in range(int(ln / 34)):
            setc(ctx, '#3a6c8c')
            ellipse(ctx, vx + (10 if j % 2 else -10), LEDGE_Y + 60 + j * 34, 11, 6)
            ctx.fill()
    for px in (128, 930):
        poly(ctx, [(px - 30, LEDGE_Y - 60), (px + 30, LEDGE_Y - 60), (px + 22, LEDGE_Y - 14), (px - 22, LEDGE_Y - 14)])
        fill_stroke(ctx, '#4a3a6a', 3)
        for k in range(6):
            ang = -math.pi / 2 + (k - 2.5) * 0.36 + math.sin(tg * 1.2 + k + px) * (0.04 + 0.1 * wind)
            ctx.move_to(px, LEDGE_Y - 60)
            ctx.line_to(px + math.cos(ang) * 56, LEDGE_Y - 60 + math.sin(ang) * 56)
            setc(ctx, '#2c5a7a')
            ctx.set_line_width(5)
            ctx.stroke()
    draw_actors(ctx, s.actors, s, tl, tg, ep, night=(0.74, 0.78, 1.0))
    # moon rim light on the cats' side
    draw_props(ctx, front, tl, tg, s.dur)


# ================================================================== SET: the alley from above, at night
BIGP = dict(x=570, y=1180, rx=250, ry=185)
BUCKET = (270, 700, 108)
DRUMTOP = (810, 640, 138)
BOWL = (300, 1590, 82)
_SMALL = None


def small_puddles():
    global _SMALL
    if _SMALL is None:
        rnd = random.Random(77)
        out, tries = [], 0
        keep = [(BIGP['x'], BIGP['y'], 300), (BUCKET[0], BUCKET[1], 150), (DRUMTOP[0], DRUMTOP[1], 180), (BOWL[0], BOWL[1], 125)]
        while len(out) < 30 and tries < 4000:
            tries += 1
            x, y, r = rnd.uniform(140, 940), rnd.uniform(-260, 2150), rnd.uniform(26, 66)
            if all(math.hypot(x - a, y - b) > r + c for a, b, c in keep + [(o[0], o[1], o[2] + 34) for o in out]):
                out.append((x, y, r, rnd.uniform(0.7, 1.0), rnd.random() * 9))
        _SMALL = out
    return _SMALL


def blob(ctx, x, y, rx, ry, seed=0, n=9):
    rnd = random.Random(seed)
    pts = []
    for k in range(n):
        a = k / n * 2 * math.pi
        rr = rnd.uniform(0.82, 1.12)
        pts.append((x + math.cos(a) * rx * rr, y + math.sin(a) * ry * rr))
    ctx.move_to((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2)
    for k in range(n):
        p, q = pts[k], pts[(k + 1) % n]
        ctx.curve_to(p[0], p[1], p[0], p[1], (p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    ctx.close_path()


def water(ctx, x, y, rx, ry, seed):
    blob(ctx, x, y, rx, ry, seed)
    ctx.set_source(rad_grad(x - rx * 0.2, y - ry * 0.2, rx * 0.1, rx * 1.2, [(0, '#3d54a6'), (0.7, '#263a80'), (1, '#18245a')]))
    ctx.fill_preserve()
    setc(ctx, (0.62, 0.72, 1, 0.55))
    ctx.set_line_width(3)
    ctx.stroke()


def set_puddles(ctx, ep, s, tl, tg, hl=(0, 0, 0, 0, 0), bright=1.0):
    """hl: highlight strength 0..1 for (big puddle, bucket, drum dent, bowl, all the small ones)."""
    ctx.rectangle(*BIG)
    setc(ctx, '#11163a')
    ctx.fill()
    rnd = random.Random(52)
    for _ in range(520):
        x, y = rnd.uniform(60, 1020), rnd.uniform(-420, 2320)
        rx, ry = rnd.uniform(30, 58), rnd.uniform(22, 40)
        setc(ctx, mix('#1a2150', '#2b3670', rnd.random()))
        ellipse(ctx, x, y, rx, ry)
        ctx.fill()
        setc(ctx, (0.55, 0.65, 1, 0.16))
        ctx.set_line_width(2)
        ctx.arc(x, y, min(rx, ry) * 0.9, math.pi * 1.1, math.pi * 1.7)
        ctx.stroke()
    # wet sheen
    ctx.set_source(rad_grad(560, 1000, 100, 1300, [(0, (0.5, 0.62, 1, 0.16)), (1, (0.5, 0.62, 1, 0))]))
    ctx.paint()
    # roof edges of the two walls
    for side in (0, 1):
        xa, xb = (-600, 96) if side == 0 else (984, 1700)
        ctx.rectangle(xa, -800, xb - xa, 3600)
        setc(ctx, '#0c1030')
        ctx.fill()
        for k in range(-20, 80):
            yy = -800 + k * 46
            ctx.move_to(xa, yy)
            ctx.line_to(xb, yy)
            setc(ctx, (0.5, 0.6, 1, 0.10))
            ctx.set_line_width(3)
            ctx.stroke()
        ex = xb if side == 0 else xa
        ctx.move_to(ex, -800)
        ctx.line_to(ex, 2800)
        setc(ctx, (0.75, 0.82, 1, 0.55))
        ctx.set_line_width(5)
        ctx.stroke()
        ctx.rectangle(ex if side == 0 else ex - 36, -800, 36, 3600)
        setc(ctx, (0, 0, 0.05, 0.35))
        ctx.fill()
    # small puddles, each with its own moon
    tw = hl[4]
    for i, (x, y, r, sq, ph) in enumerate(small_puddles()):
        water(ctx, x, y, r, r * sq, i)
        pop = 1 + 0.35 * tw * (0.5 + 0.5 * math.sin(tg * 5 + ph))
        moon_disc(ctx, x + r * 0.08, y - r * 0.05, r * 0.36 * pop, tg, glow=bright * (0.75 + 0.9 * tw), water=True, seed=ph)
    # the big puddle
    water(ctx, BIGP['x'], BIGP['y'], BIGP['rx'], BIGP['ry'], 3)
    moon_disc(ctx, BIGP['x'] + 20, BIGP['y'] - 14, 62 * (1 + 0.16 * hl[0]), tg, glow=bright * (0.8 + hl[0]), water=True, seed=1)
    # bucket
    bx, by, br = BUCKET
    ellipse(ctx, bx + 16, by + 20, br * 1.06, br * 1.06)
    setc(ctx, (0, 0, 0.05, 0.4))
    ctx.fill()
    ellipse(ctx, bx, by, br, br)
    ctx.set_source(lin_grad(bx - br, by - br, bx + br, by + br, [(0, '#b9c2e4'), (0.5, '#6a76aa'), (1, '#39427a')]))
    ctx.fill_preserve()
    setc(ctx, (0.05, 0.06, 0.18))
    ctx.set_line_width(4)
    ctx.stroke()
    ellipse(ctx, bx, by, br * 0.84, br * 0.84)
    ctx.set_source(rad_grad(bx - 20, by - 20, 8, br, [(0, '#3d54a6'), (1, '#1c2a66')]))
    ctx.fill_preserve()
    setc(ctx, (0.05, 0.06, 0.18))
    ctx.set_line_width(3)
    ctx.stroke()
    moon_disc(ctx, bx + 4, by - 2, 40 * (1 + 0.16 * hl[1]), tg, glow=bright * (0.8 + hl[1]), water=True, seed=2)
    ctx.arc(bx, by, br * 1.03, 0.25, math.pi - 0.25)
    setc(ctx, (0.75, 0.8, 0.95, 0.9))
    ctx.set_line_width(5)
    ctx.stroke()
    # the blue drum, with a dent in its lid
    dx, dy, dr = DRUMTOP
    ellipse(ctx, dx + 20, dy + 26, dr * 1.05, dr * 1.05)
    setc(ctx, (0, 0, 0.05, 0.4))
    ctx.fill()
    ellipse(ctx, dx, dy, dr, dr)
    ctx.set_source(rad_grad(dx - 40, dy - 40, 10, dr * 1.3, [(0, '#4f8fd0'), (0.7, '#2a5a98'), (1, '#173566')]))
    ctx.fill_preserve()
    setc(ctx, (0.05, 0.06, 0.18))
    ctx.set_line_width(5)
    ctx.stroke()
    ellipse(ctx, dx, dy, dr * 0.88, dr * 0.88)
    setc(ctx, (0.7, 0.82, 1, 0.35))
    ctx.set_line_width(4)
    ctx.stroke()
    rnd = random.Random(9)
    for _ in range(9):
        a, d = rnd.uniform(0, 6.28), rnd.uniform(0.3, 0.85)
        setc(ctx, '#7a4a2c', 0.4)
        ellipse(ctx, dx + math.cos(a) * d * dr, dy + math.sin(a) * d * dr, rnd.uniform(5, 13), rnd.uniform(4, 9))
        ctx.fill()
    water(ctx, dx + 14, dy + 12, 66, 50, 14)
    moon_disc(ctx, dx + 16, dy + 10, 25 * (1 + 0.2 * hl[2]), tg, glow=bright * (0.8 + hl[2]), water=True, seed=3)
    # Megh's steel bowl
    gx, gy, gr = BOWL
    ellipse(ctx, gx + 12, gy + 16, gr * 1.05, gr * 1.05)
    setc(ctx, (0, 0, 0.05, 0.4))
    ctx.fill()
    ellipse(ctx, gx, gy, gr, gr)
    ctx.set_source(lin_grad(gx - gr, gy - gr, gx + gr, gy + gr, [(0, '#e4e9f6'), (0.45, '#8892b8'), (1, '#4a5488')]))
    ctx.fill_preserve()
    setc(ctx, (0.05, 0.06, 0.18))
    ctx.set_line_width(4)
    ctx.stroke()
    ellipse(ctx, gx, gy, gr * 0.78, gr * 0.78)
    ctx.set_source(rad_grad(gx - 14, gy - 14, 6, gr, [(0, '#3d54a6'), (1, '#1c2a66')]))
    ctx.fill()
    moon_disc(ctx, gx + 2, gy - 2, 30 * (1 + 0.18 * hl[3]), tg, glow=bright * (0.8 + hl[3]), water=True, seed=4)
    # sparkle rings on the one being counted
    for i, (x, y, r) in enumerate(((BIGP['x'] + 20, BIGP['y'] - 14, 62), (bx + 4, by - 2, 40), (dx + 16, dy + 10, 25), (gx + 2, gy - 2, 30))):
        if hl[i] > 0.02:
            for k in range(8):
                a = k / 8 * 2 * math.pi + tg * 0.6
                d = r * (1.9 + 0.9 * hl[i])
                sx, sy = x + math.cos(a) * d, y + math.sin(a) * d
                setc(ctx, (1, 1, 0.9, 0.85 * hl[i]))
                ctx.set_line_width(2.5)
                ln = 9 + 9 * hl[i]
                ctx.move_to(sx - ln, sy)
                ctx.line_to(sx + ln, sy)
                ctx.move_to(sx, sy - ln)
                ctx.line_to(sx, sy + ln)
                ctx.stroke()


def count_hl(tl, d, s=None):
    """Highlights follow Tiger's counting lines c1..c5 (times read from the built shot)."""
    out = []
    for lid, st in SHOT_COUNT.line_at:
        L = EP.L[lid]['dur']
        up = smooth((tl - st + 0.1) / 0.35)
        down = 1 - smooth((tl - st - L - 0.5) / 0.6)
        out.append(up * (down if lid != 'c5' else 1))
    return tuple(out)


def count_cam(tl, d):
    stops = [(540, 960, 1.0), (BIGP['x'], BIGP['y'], 1.75), (BUCKET[0] + 40, BUCKET[1] + 60, 2.0),
             (DRUMTOP[0] - 40, DRUMTOP[1] + 60, 2.0), (BOWL[0] + 60, BOWL[1] - 60, 2.1), (540, 960, 0.78)]
    times = [0.0] + [st - 0.25 for _, st in SHOT_COUNT.line_at]
    cur = stops[0]
    for k in range(1, len(stops)):
        dur = 0.75 if k < 5 else 2.4
        f = smooth((tl - times[k]) / dur)
        cur = tuple(lerp(cur[i], stops[k][i], f) for i in range(3))
    return cur

# ================================================================== SET: window cutaway (nose to nose through the glass)
GX, SILL = 540, 1500


def set_cutaway(ctx, ep, s, tl, tg, tx=380, tphase=0.0, lean=0.0, sx=742, spark=0.0, sultan_eye=1.0):
    # outside, morning
    ctx.rectangle(-600, -800, GX + 600, 3600)
    ctx.set_source(lin_grad(0, 0, 0, 1700, [(0, '#7fb2e0'), (0.5, '#cfe6f2'), (0.85, '#fff2d0'), (1, '#ffe6b0')]))
    ctx.fill()
    ctx.set_source(rad_grad(120, 900, 20, 700, [(0, (1, 0.97, 0.8, 0.9)), (1, (1, 0.9, 0.6, 0))]))
    ctx.rectangle(-600, -800, GX + 600, 3600)
    ctx.fill()
    # soft far alley walls
    poly(ctx, [(-600, 700), (40, 860), (40, 1700), (-600, 1900)])
    setc(ctx, '#d9a56a', 0.9)
    ctx.fill()
    poly(ctx, [(120, 930), (330, 990), (330, 1620), (120, 1680)])
    setc(ctx, '#8cc4b8', 0.8)
    ctx.fill()
    for k, (cx_, w_, h_, col) in enumerate(((150, 60, 110, '#d6336c'), (240, 44, 70, '#f2efe6'))):
        sway = math.sin(tg * 1.4 + k) * 5
        poly(ctx, [(cx_, 1010), (cx_ + w_, 1014), (cx_ + w_ + sway, 1010 + h_), (cx_ + sway, 1006 + h_)])
        fill_stroke(ctx, col, 2)
    ctx.move_to(40, 1000)
    ctx.line_to(340, 1016)
    setc(ctx, (0.3, 0.25, 0.2, 0.7))
    ctx.set_line_width(2)
    ctx.stroke()
    # inside, warm room
    ctx.rectangle(GX, -800, 1400, 3600)
    ctx.set_source(lin_grad(GX, 0, 1300, 0, [(0, '#b0646a'), (1, '#6a3848')]))
    ctx.fill()
    for iy in range(14):
        for ix in range(8):
            setc(ctx, '#e8b860', 0.2)
            ellipse(ctx, GX + 60 + ix * 84 + (iy % 2) * 42, 420 + iy * 76, 7, 11)
            ctx.fill()
    ctx.set_source(rad_grad(GX + 40, 1150, 20, 640, [(0, (1, 0.95, 0.75, 0.42)), (1, (1, 0.9, 0.6, 0))]))
    ctx.rectangle(GX, -800, 1400, 3600)
    ctx.fill()
    # curtain on the far right
    ctx.move_to(1300, 300)
    ctx.line_to(960, 300)
    ctx.curve_to(990, 800, 1040, 1100, 1010, SILL)
    ctx.line_to(1300, SILL)
    ctx.close_path()
    ctx.set_source(lin_grad(960, 0, 1200, 0, [(0, '#7a1f3a'), (0.5, '#b03a56'), (1, '#6a1830')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    velvet_cushion(ctx, 900, SILL - 4, 0.8)
    # light through the glass
    poly(ctx, [(GX, 760), (GX, SILL), (GX + 520, SILL), (GX + 260, 760)])
    setc(ctx, (1, 0.96, 0.8, 0.14))
    ctx.fill()
    # cats
    tig, sul = E.CAST['tiger'], E.CAST['sultan']
    ts, ss = 1.25 * tig['size'], 1.12 * sul['size']
    cat_walk(ctx, sul['pal'], sx - lean * 10, SILL, ss, tg, phase=0, face=-1, eye_open=sultan_eye * E.blink(tg, 0.9), tail_up=0.85,
             mouth=0)
    cat_walk(ctx, tig['pal'], tx + lean * 12, SILL, ts, tg, phase=tphase, face=1, eye_open=(1 - 0.75 * spark) * E.blink(tg, 0.3),
             tail_up=0.95, mouth=0)
    # sill + wall section
    ctx.rectangle(-600, SILL, 2400, 46)
    ctx.set_source(lin_grad(0, SILL, 0, SILL + 46, [(0, '#f4e9d2'), (1, '#c9b89a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(-600, SILL + 46, 2400, 1200)
    ctx.set_source(lin_grad(0, SILL + 46, 0, 2000, [(0, '#eeb53c'), (1, '#d08f26')]))
    ctx.fill()
    rnd = random.Random(17)
    for _ in range(26):
        setc(ctx, mix('#fbe08a', '#c98a22', rnd.random()), 0.25)
        rrect(ctx, rnd.uniform(-200, 1200), rnd.uniform(SILL + 70, 2000), rnd.uniform(60, 220), rnd.uniform(30, 90), 14)
        ctx.fill()
    ctx.rectangle(GX - 46, -800, 92, 1500)
    ctx.set_source(lin_grad(GX - 46, 0, GX + 46, 0, [(0, '#f7cf5e'), (1, '#d99a2c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(GX - 56, 690, 112, 30)
    fill_stroke(ctx, '#2f7f78', 4)
    # the glass
    ctx.rectangle(GX - 7, 720, 14, SILL - 720)
    ctx.set_source(lin_grad(GX - 7, 0, GX + 7, 0, [(0, (0.8, 0.93, 1, 0.75)), (0.5, (1, 1, 1, 0.9)), (1, (0.7, 0.86, 0.98, 0.7))]))
    ctx.fill_preserve()
    setc(ctx, (0.25, 0.4, 0.5, 0.8))
    ctx.set_line_width(2)
    ctx.stroke()
    # the little spark where the noses meet
    if spark > 0.01:
        ny = SILL - 190
        ctx.set_source(rad_grad(GX, ny, 4, 150 * spark, [(0, (1, 1, 0.9, 0.9 * spark)), (1, (1, 0.95, 0.7, 0))]))
        ellipse(ctx, GX, ny, 160, 160)
        ctx.fill()
        for k in range(8):
            a = k / 8 * 2 * math.pi + tg * 0.8
            d0, d1 = 46 + 30 * spark, 70 + 60 * spark
            ctx.move_to(GX + math.cos(a) * d0, ny + math.sin(a) * d0)
            ctx.line_to(GX + math.cos(a) * d1, ny + math.sin(a) * d1)
            setc(ctx, (1, 0.95, 0.7, 0.9 * spark))
            ctx.set_line_width(5)
            ctx.stroke()
    light_rays(ctx, tg, 0.16)

# ================================================================== shots
RW, RT = (380, LEDGE_Y), (640, LEDGE_Y)                 # where Whisker and Tiger sit on the ledge
R_W = lambda **k: Actor('whisker', 'sit', at=RW, scale=1.0, **k)
R_T = lambda **k: Actor('tiger', 'sit', at=RT, scale=1.0, **k)
DW, DT = (225, DTOP + 4), (440, DTOP + 10)
D_W = lambda **k: Actor('whisker', 'sit', at=DW, scale=0.74, **k)
D_T = lambda **k: Actor('tiger', 'sit', at=DT, scale=0.82, **k)
SUL_CUSH = lambda **k: Actor('sultan', 'sit', at=(CUSHION[0], CUSHION[1] - 42), scale=1.28, **k)
SUL_GLASS = lambda **k: Actor('sultan', 'sit', at=(560, 1322), scale=1.6, **k)
ROTI = [('roti', 570, DTOP + 22, 0.8)]
DAY = dict(tint=(1.02, 1.0, 0.96))
ROOF = dict(set=set_roof, tint=NIGHT_TINT)
DRUM_SET = dict(set=set_drum)
d_two = lambda z0=1.95, z1=2.1: move((335, DTOP - 130, z0), (335, DTOP - 130, z1))
r_two = lambda z0=1.7, z1=1.85: move((510, 1290, z0), (510, 1295, z1))
cw = lambda k0=2.0, k1=2.3: close('whisker', DW, k0, k1, 0.74)
ct = lambda k0=2.0, k1=2.3: close('tiger', DT, k0, k1, 0.82)
rw = lambda k0=2.0, k1=2.3: close('whisker', RW, k0, k1, 1.0)
rt = lambda k0=2.0, k1=2.3: close('tiger', RT, k0, k1, 1.0)
WATCH = lambda **k: Actor('tiger', 'sit', at=(260, 1890), scale=1.35, **k)

# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.2, set=set_house, music='calm', **DAY, cam=move((540, 1010, 0.95), (520, 1010, 1.25)),
        inside=[SUL_CUSH(eye=ease(0.25, 0.9, 2, 3), smile=0.7)], actors=[WATCH(look=(0.4, -0.9), brows=0.3)])
EP.shot('cold2', lines=['co2'], pre=0.1, post=0.2, **DRUM_SET, cam=ct(1.8, 2.1), props=ROTI,
        actors=[D_T(look=lambda tl, d: (0.7, lerp(-0.4, 0.7, smooth((tl - 4.4) / 0.8))), **CROSS, fur_spiky=0.6)])
EP.shot('cliffhanger', lines=['co3', 'co4'], pre=0.4, gap=0.4, post=0.8, set=set_house, **DAY, sfx=[(2.4, 'tiptoe')],
        cam=cuts((0, (520, 1150, 1.05), (520, 1130, 1.15)), (3.6, (490, 1010, 1.8), (490, 1010, 2.2))),
        inside=[SUL_CUSH(eye=1, look=ease_look((0.3, 0.3), (0, 0), 3, 4))], actors=[during(WATCH(look=(0.4, -0.9), eye=0.8, **SAD), 0, 3.6)])
intro_slot(EP)
EP.shot('title', dur=4.2, set=set_puddles, tint=NIGHT_TINT, music='intro', cam=move((540, 1040, 1.25), (540, 980, 1.05)))

# ---- the pinch
EP.shot('house', lines=['n1'], pre=0.3, post=0.4, set=set_house, fade=True, sfx=[(0.8, 'bell')], **DAY,
        cam=move((540, 1010, 0.95), (520, 1040, 1.55), 1.0, 9.0),
        inside=[SUL_CUSH(eye=ease(0.3, 0.8, 3, 4), smile=0.8, tilt=lambda tl, d: 0.05 * math.sin(tl * 1.2))])
EP.shot('not_run', lines=['t1', 'w1'], pre=0.2, gap=0.3, post=0.1, **DRUM_SET, cam=d_two(), props=ROTI,
        actors=[D_W(look=TO_R, eye=0.8, brows=-0.4), D_T(look=ease_look((0.8, -0.3), (-0.7, 0), 3.6, 4.4), **CROSS)])
EP.shot('everything', lines=['t2'], pre=0.1, post=0.4, **DRUM_SET, cam=ct(2.0, 2.4), props=ROTI,
        actors=[D_T(look=(-0.4, 0), mood='alert', brows=ease(1.3, -1.0, 2.8, 3.8), smile=-1.6)])
EP.shot('hurts', lines=['w2'], pre=0.2, post=0.2, **DRUM_SET, music='sad', cam=d_two(2.0, 2.05), props=ROTI,
        actors=[D_W(look=TO_R, eye=0.8, brows=-0.7, tilt=0.08), D_T(look=(-0.4, 0.3), **SAD)])
EP.shot('pinch', lines=['t3'], pre=0.3, post=0.6, **DRUM_SET, cam=ct(2.1, 2.5), props=ROTI,
        actors=[D_T(look=ease_look((0.1, 0.9), (0.6, 0.8), 3.6, 4.4), eye=0.75, head_dy=8, paw_raise=ease(0, 0.45, 1.0, 1.8), **SAD)])
EP.shot('fluffy_tail', lines=['w3'], pre=0.2, post=0.2, **DRUM_SET, music='playful', cam=d_two(2.0, 2.2), props=ROTI, sfx=[(9.2, 'thud')],
        actors=[D_W(look=ease_look((0.7, 0.1), (-0.2, -0.8), 1.8, 2.6), eye=0.85, smile=0.7), D_T(look=TO_L, eye=1, brows=-0.4, smile=ease(-0.8, 0.8, 7, 9.5))])
EP.shot('did_not', lines=['t4', 'w4'], pre=0.0, gap=0.2, post=0.5, **DRUM_SET, cam=d_two(2.0, 2.15), props=ROTI,
        actors=[D_W(look=TO_R, eye=0.8, smile=1.1), D_T(look=TO_L, smile=1.2, tilt=giggle())])

# ---- the roof
EP.shot('climb', lines=['n2'], pre=0.9, post=0.5, **ROOF, fade=True, card='That night', music='calm', sfx=[(1.0, 'footsteps')],
        cam=cuts((0, (540, 1160, 1.0), (540, 1200, 1.12)), by_hand=True),
        actors=[Actor('whisker', 'walk', at=(1400, LEDGE_Y), to=RW, move=(0.4, 4.6), then='sit', scale=1.0, look=(0.15, 0.9), eye=0.6),
                Actor('tiger', 'walk', at=(1660, LEDGE_Y), to=RT, move=(0.4, 4.6), then='sit', scale=1.0, look=(0.1, 0.9))])
EP.shot('glitter', lines=['n3'], pre=0.4, post=0.6, set=set_puddles, tint=NIGHT_TINT, music='reveal', sfx=[(0.6, 'chime2'), (1.5, 'chime4')],
        cam=move((540, 1500, 1.9), (540, 1000, 1.0), 0.2, 6.5), hl=lambda tl, d: (0, 0, 0, 0, 0.35 * smooth(tl / 3)))
EP.shot('how_many', lines=['t5', 'w5'], pre=0.2, gap=0.3, post=0.5, **ROOF, cam=r_two(),
        actors=[R_W(look=ease_look((0.7, 0.1), EYES, 4.0, 4.6), eye=0.85, smile=0.9), R_T(look=(0.0, 0.9), eye=1.0, brows=-0.5, smile=0.6)])
SHOT_COUNT = EP.shot('count', lines=['c1', 'c2', 'c3', 'c4', 'c5'], pre=0.5, gap=0.35, post=1.3, set=set_puddles,
                     tint=NIGHT_TINT, music='playful', cam=FnCam(count_cam), hl=count_hl)
EP.shot('same_moon', lines=['t6'], pre=0.3, post=0.8, **ROOF, music='reveal', sfx=[(7.4, 'sparkle')],
        cam=move((620, 1290, 1.9), (690, 1120, 1.25), 4.0, 7.4),
        actors=[R_W(look=(0.7, -0.1), eye=0.7, smile=0.7), R_T(look=ease_look((0.1, 0.9), (0.4, -1.0), 4.0, 5.2), eye=1, smile=0.7)])
EP.shot('sultan_night', lines=['n4'], pre=0.5, post=0.5, set=set_house, tint=NIGHT_TINT, night=1.0, lamp=0.25, music='sad', fog=(590, 1010, 0.9),
        cam=FnCam(lambda tl, d: tuple(lerp(a, b, smooth((tl - 3.4) / 2.6)) for a, b in zip((400, 1150, 1.7), (560, 1010, 1.5)))),
        inside=[SUL_GLASS(look=(0.25, -1.0), eye=1.0, brows=-0.8, smile=-0.8, head_dy=-10, tilt=-0.08)])
EP.shot('looking_at_us', lines=['t7', 'w6'], pre=0.2, gap=0.3, post=0.2, **ROOF, cam=r_two(1.75, 1.9),
        actors=[R_W(look=(0.6, 0.6), eye=0.8, smile=0.3, brows=-0.5), R_T(look=ease_look((0.2, 0.95), (-0.7, 0), 3.4, 4.2), eye=1.0, brows=-0.5)])
EP.shot('come_out', lines=['t8', 'w7'], pre=0.1, gap=0.4, post=0.6, set=set_house, tint=NIGHT_TINT, night=1.0, lamp=0.25,
        fog=(590, 1010, 0.9), cam=move((570, 960, 1.75), (550, 1000, 1.2)),
        inside=[SUL_GLASS(look=(0.25, -1.0), eye=0.9, **SAD, head_dy=-10, tilt=-0.08)])
EP.shot('nobody', lines=['t9'], pre=0.2, post=0.7, **ROOF, cam=rt(2.0, 2.5), front=[tear('tiger', RT, 1.0, a=ease(0, 1, 4.5, 5.5))],
        actors=[R_T(look=(0.1, 0.8), eye=0.8, head_dy=8, **SAD)])
EP.shot('didnt_know', lines=['w8'], pre=0.2, post=0.6, **ROOF, cam=r_two(1.75, 1.95),
        actors=[R_W(look=(0.8, 0.1), eye=0.8, brows=-0.5, smile=0.5, tilt=ease(0, 0.12, 4, 7), head_dx=ease(0, 12, 4, 7)),
                R_T(look=TO_L, eye=1, brows=-0.6, smile=ease(-1.2, 0.5, 5, 8), tilt=ease(0, -0.12, 5, 8))])
EP.shot('tiger_asks', lines=['t10'], pre=0.2, post=2.0, **ROOF, cam=r_two(1.85, 2.1),
        actors=[R_W(look=TO_R, eye=0.7, smile=0.6), R_T(look=EYES, eye=1, brows=-0.4, smile=0.3, tilt=ease(0, 0.14, 2, 3.4))])
EP.shot('whole_sky', lines=['t11', 'w9'], pre=0.3, gap=0.5, post=1.0, **ROOF, music='home', cam=move((560, 1250, 1.5), (510, 1290, 1.85)),
        actors=[R_W(look=(0.8, 0.1), eye=ease(0.9, 0.6, 5, 7), smile=1, tilt=ease(0, 0.12, 4, 6)),
                R_T(look=ease_look((0.3, -1.0), (-0.8, 0), 3.4, 4.2), eye=1, smile=1)])

# ---- the next day
EP.shot('morning', lines=['n5'], pre=0.6, post=0.4, **DRUM_SET, tod='morning', rays=0.45, fade=True, card='The next morning', music='morning',
        cam=move((DT[0] - 20, DTOP - 150, 1.75), (DT[0] + 40, DTOP - 110, 2.2)),
        props=[('roti', 570, DTOP + 22, 0.8, dict(bite=ease(0, 1, 1.5, 5.5)))],
        actors=[D_T(look=(0.6, 0.7), smile=1.0, eye=0.8, mouth=lambda tl, d: 0.55 * abs(math.sin(tl * 6.5)) * (1 if 1.2 < tl < 5.6 else 0))])


def _walk_k(tl):
    return min(max((tl - 0.4) / 3.4, 0), 1)


CUT = dict(set=set_cutaway, tint=(1.03, 1.01, 0.97))
EP.shot('noses', lines=['n6'], pre=0.4, post=0.6, **CUT, sfx=[(0.4, 'footsteps'), (2.0, 'footsteps'), (5.4, 'chime3')],
        tx=lambda tl, d: lerp(-150, 318, _walk_k(tl)), tphase=lambda tl, d: _walk_k(tl) * 8 * math.pi,
        sx=ease(1010, 786, 2.0, 4.4), lean=ease(0, 1, 4.6, 5.4), spark=ease(0, 1, 5.2, 5.7),
        cam=move((500, 1240, 1.15), (540, 1290, 1.7), 3.0, 6.0))
EP.shot('hello_sultan', lines=['t12', 'n7'], pre=0.1, gap=0.4, post=0.6, **CUT, tx=318, tphase=0, sx=786, lean=0.5, spark=0,
        sfx=[(7.8, 'bell'), (8.6, 'bell'), (9.4, 'bell')], cam=move((540, 1290, 1.7), (560, 1280, 1.9)))
EP.shot('said_hello', lines=['t13'], pre=0.4, post=4.2, **ROOF, music='home', fade=True, cam=move((510, 1290, 1.8), (560, 1180, 1.15), 1.5, 7),
        actors=[R_W(look=TO_R, eye=0.7, smile=1.1, tilt=0.1), R_T(look=ease_look((-0.8, 0), EYES, 1.6, 2.4), eye=1, smile=1.3, paw_raise=lambda tl, d: 0.5 + 0.4 * math.sin(tl * 6))])
story_end(EP, 't13')
EP.shot('end', lines=['w10'], pre=0.8, post=3.5, set=set_puddles, tint=NIGHT_TINT, music='wise',
        cam=move((540, 1100, 1.35), (540, 1040, 1.12)), hl=lambda tl, d: (0, 0, 0, 0, 0.3))

# time passes or the place changes here: dip to black instead of a hard cut
soften(EP, 'cold2', 'cliffhanger', 'not_run', 'noses',
         reel=('everything',))

# the 2:59 download copy: climb straight after the pinch; Whisker still says the pinch comes to him too
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('not_run', 'fluffy_tail', 'did_not', 'morning'),
               hold={'said_hello': 2.0, 'end': 1.8})
