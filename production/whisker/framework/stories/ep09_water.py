"""Episode 9: Like Water, Good to All (friendship with an enemy). Tiger saves Bruno in a monsoon flood. Remade 2026-12-22
like ep01/ep02: Tiger is allowed to be angry, remembers being scared himself, and chooses. Voices: ElevenLabs.
Everything flood-specific (water, paint tin, plank, storm clouds, rain streaks, lightning, thunder) lives in this
file, so the shared framework is untouched.
"""
import math, random
import numpy as np
import whisker.engine as E
import whisker.score as SC
from whisker.engine import *
from whisker.remake import *

S = SPOTS
EP = Episode(
    id='ep09', title='Like Water, Good to All',
    nugget='Be good to the good. Be good to the not-good, too.',
    nugget_sub='You can feel two things at the same time, and still be kind.',
    source='Tao Te Ching, chapters 8 and 49', tod='night', rain=True, seed=9, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[warmly] Has somebody ever been really mean to you? [softly] And then, one day, they needed help?'),
    ('co2', 'bruno', "[scared] Help! Somebody! I can't swim!"),
    ('co3', 'tiger', "[shocked] It's Bruno. [quietly] The one who took my fish."),
    ('co4', 'narrator', '[whispers] The water was rising, and only Tiger was close enough. What would you do?'),
    ('n1', 'narrator', '[warmly] The monsoon came all at once that night. The drain was blocked, and the brown water rose, and rose, right over the bricks.'),
    ('n2', 'narrator', '[softly] All the cats climbed up as high as they could. Tiger sat on the blue drum, with his fur sticking out everywhere.'),
    ('w1', 'whisker', '[calling] Tiger! Are you all right down there?'),
    ('t1', 'tiger', "[scared] I'm all right! I'm just a bit wobbly!"),
    ('n3', 'narrator', '[worried] And then, on an old paint tin, spinning in the water, they saw Bruno.'),
    ('k1', 'narrator', '[amused] Ha! laughed Kaalu, up on his windowsill. Look at the big bully now!'),
    ('t2', 'tiger', "[grumpy] Good. He took my fish. He takes everybody's things."),
    ('w2', 'whisker', "[gently] He does. He hurt you. You don't have to forget that."),
    ('t3', 'tiger', '[upset] So why do I feel all horrible inside?'),
    ('w3', 'whisker', '[softly] What does it feel like?'),
    ('t4', 'tiger', '[softly] Like when I was little, and I fell in the drain. [voice breaking] And I thought nobody was coming.'),
    ('w4', 'whisker', "[softly] I remember. I've never run so fast in my life."),
    ('n4', 'narrator', "[scared] The paint tin tipped. And for one moment, Bruno looked straight at Tiger. He wasn't big at all. He was only frightened."),
    ('t5', 'tiger', "[determined] Oh... Whisker! There's a plank!"),
    ('w5', 'whisker', "[firmly] Keep your back paws on the drum! I'm watching you!"),
    ('n5', 'narrator', '[excited] Tiger hooked the plank with both paws. And he pushed as hard as he could!'),
    ('t6', 'tiger', '[shouting] Bruno! Walk! Look at me, not at the water! Just look at me!'),
    ('n6', 'narrator', '[softly] One shaky step. Two shaky steps. Three. [relieved] And a big, wet, heavy cat tumbled onto the drum.'),
    ('b1', 'bruno', "[panting] Why'd you do that, kid? [ashamed] I took your fish."),
    ('t7', 'tiger', '[softly] I know. I was really angry with you. [gently] But you looked so scared.'),
    ('b2', 'bruno', '[quietly] I was. [softly] Nobody ever came for me before.'),
    ('t8', 'tiger', "[softly] Whisker came for me, once. [warmly] It's nice, isn't it?"),
    ('n7', 'narrator', "[softly] Bruno didn't say anything. But very slowly, very stiffly, he leaned his big wet side against Tiger's. And they sat like that until the morning."),
    ('t9', 'tiger', "[thoughtful] I didn't want to help him, you know. Not at first. [curious] Do you ever feel two things at the same time?"),
    ('w6', 'whisker', '[chuckles] I do. All the time. [warmly] I was proud of you, and I was scared to bits.'),
    ('n8', 'narrator', '[amused] And after that, whenever Kaalu tried to push Tiger out of the sunny spot, somebody very large would come along... and just sit there.'),
    ('b3', 'bruno', '[gruffly] Morning, kid. [reluctantly] I, um. I brought you a fish.'),
    ('t10', 'tiger', '[surprised] For me? [warmly] Half for me... and half for you.'),
    ('w7', 'whisker', "[warmly] Were you ever kind when it was hard, little one? [softly] I'd love to hear about it. Tell somebody you love, tonight."),
])

# ------------------------------------------------------------------ extra sounds (this episode only)
_sfx_orig = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR = SC.SR
    if name == 'thunder':
        m = int(4.5 * SR); tm = np.arange(m) / SR
        n = SC.lp(SC.lp(self.rng.standard_normal(m), 160), 220)
        env = np.exp(-tm * 0.9) * (0.55 + 0.45 * np.sin(2 * np.pi * 1.7 * tm + 1) ** 2) * np.minimum(tm / 0.05, 1)
        crack = SC.lp(self.rng.standard_normal(m), 1400) * np.exp(-tm * 9) * 0.35
        s = n * env * 9 + crack
        self.add(self.sfx, t, s / (np.max(np.abs(s)) + 1e-9), 0.42)
    elif name == 'yowl':
        m = int(1.3 * SR); tm = np.arange(m) / SR
        f = 330 + 240 * np.sin(np.pi * tm / 1.3) ** 0.7 + 14 * np.sin(2 * np.pi * 7 * tm)
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = (np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.4 * np.sin(3 * ph) + 0.2 * np.sin(5 * ph)) * SC.adsr(m, 0.08, 0.3, 0.8, 0.25)
        self.add(self.sfx, t, SC.lp(s, 2600), 0.085)
    else:
        _sfx_orig(self, t, name)


SC.Mix.sfx_at = _sfx

# ------------------------------------------------------------------ flood art
GROUND = [(0, 1560), (400, 1000), (680, 1000), (1080, 1560), (1080, 2400), (0, 2400)]
DRUM = (250, 1960, 1.5)                 # big blue drum near the camera; lid at y = 1645
LID_Y = DRUM[1] - 210 * DRUM[2]
T_LID, B_LID = (165, LID_Y + 6), (338, LID_Y + 8)
TIN = (805, 1742)                        # top of the paint tin (where Bruno sits)
PLANK_A, PLANK_L = (452, 1822), 285
W_TOP = (392, 1166)                      # top of Whisker's crate stack
SILL = (318, 930)                        # Kaalu's windowsill
AWN_M, AWN_K = (775, 1108), (855, 1108)  # Megh and Mithu on the tailor's awning


def depth_px(y, level):
    return level * 85 * depth_scale(y)


def _clip_above(ctx, wl):
    ctx.rectangle(-3000, -3000, 9000, wl + 3000)
    ctx.clip()


def _lap(ctx, x0, x1, wl, t, a=0.5):
    """Light lapping line where an object meets the water."""
    for k in range(2):
        g = 6 + k * 9 + 3 * math.sin(t * 2.2 + k + x0)
        ctx.move_to(x0 - g, wl + k * 5)
        ctx.curve_to(x0 + (x1 - x0) * 0.3, wl + 7 + k * 5, x0 + (x1 - x0) * 0.7, wl + 7 + k * 5, x1 + g, wl + k * 5)
        setc(ctx, (0.93, 0.86, 0.72, a * (0.9 - 0.4 * k)))
        ctx.set_line_width(3.2 - k)
        ctx.stroke()


def _refl(ctx, x0, x1, wl, h, t, a=0.3):
    """Dark wobbly reflection of an object in the water below its waterline."""
    n = 9
    for k in range(n):
        y = wl + h * k / n
        w = math.sin(t * 2.0 + k * 1.3) * (4 + k * 1.2)
        ctx.rectangle(x0 + w, y, x1 - x0, h / n * 0.72)
        setc(ctx, (0.10, 0.07, 0.08, a * (1 - k / n)))
        ctx.fill()


def storm_clouds(ctx, t, amt):
    ctx.save()
    poly(ctx, [(0, -60), (1080, -60), (690, 566), (392, 566)])
    ctx.clip()
    rnd = random.Random(5)
    for k in range(16):
        x = (rnd.uniform(-200, 1200) + t * rnd.uniform(6, 16)) % 1500 - 200
        y = rnd.uniform(-20, 430)
        rx, ry = rnd.uniform(170, 330), rnd.uniform(50, 95)
        c = rnd.uniform(0.0, 1.0)
        setc(ctx, (0.10 + 0.10 * c, 0.12 + 0.10 * c, 0.24 + 0.12 * c, 0.62 * amt))
        for dx, dy, q in ((0, 0, 1), (-rx * 0.5, 18, 0.7), (rx * 0.45, 12, 0.75)):
            ellipse(ctx, x + dx, y + dy, rx * q, ry * q)
            ctx.fill()
    ctx.restore()


def water_plane(ctx, t, level):
    a = smooth(level / 0.3)
    poly(ctx, GROUND)
    ctx.set_source(lin_grad(0, 1000, 0, 1950, [(0, (0.86, 0.66, 0.44, a)), (0.4, (0.70, 0.49, 0.30, a)),
                                               (1, (0.42, 0.28, 0.18, a))]))
    ctx.fill()
    ctx.save()
    poly(ctx, GROUND)
    ctx.clip()
    # sky sheen down the middle and warm lamp reflection on the right
    ctx.set_source(lin_grad(250, 0, 830, 0, [(0, (0.6, 0.7, 1, 0)), (0.5, (0.7, 0.8, 1, 0.26 * a)), (1, (0.6, 0.7, 1, 0))]))
    ctx.paint()
    rnd = random.Random(21)
    for k in range(26):
        y = 1150 + k * 22 + rnd.uniform(-5, 5)
        wob = math.sin(t * 2.4 + k * 0.9)
        w = (26 + k * 2.6) * (0.75 + 0.25 * wob)
        setc(ctx, (1, 0.82, 0.48, a * (0.34 - k * 0.009) * (0.7 + 0.3 * math.sin(t * 3.1 + k * 1.7))))
        ellipse(ctx, 880 + wob * 7 + rnd.uniform(-8, 8), y, w, 4 + k * 0.16)
        ctx.fill()
    # drifting ripples
    rnd = random.Random(77)
    for k in range(170):
        f = rnd.random() ** 1.5
        y = 1010 + f * 940
        hw = lerp(150, 760, f)
        x = 540 + ((rnd.uniform(-hw, hw) + t * (10 + 26 * f) + hw) % (2 * hw)) - hw
        ln = (24 + 110 * f) * rnd.uniform(0.6, 1.3)
        al = a * (0.14 + 0.30 * (0.5 + 0.5 * math.sin(t * 1.6 + k * 2.3)))
        dark = k % 3 == 0
        setc(ctx, (0.20, 0.12, 0.08, al) if dark else (1.0, 0.93, 0.78, al))
        ctx.set_line_width(1.5 + 3.5 * f)
        ctx.move_to(x - ln / 2, y)
        ctx.curve_to(x - ln / 6, y - 3 - 5 * f, x + ln / 6, y + 3 + 5 * f, x + ln / 2, y)
        ctx.stroke()
    ctx.restore()


def rain_rings(ctx, t, amt):
    rnd = random.Random(31)
    for k in range(int(70 * amt)):
        f = rnd.random() ** 1.3
        y = 1020 + f * 900
        hw = lerp(140, 700, f)
        x = 540 + rnd.uniform(-hw, hw)
        per = rnd.uniform(0.7, 1.3)
        age = ((t + rnd.uniform(0, 3)) % per) / per
        r = (6 + 40 * f) * (0.2 + age)
        setc(ctx, (0.95, 0.93, 0.88, 0.5 * (1 - age)))
        ctx.set_line_width(1.2 + 1.8 * f)
        ellipse(ctx, x, y, r, r * 0.32)
        ctx.stroke()


def floaters(ctx, t, level):
    a = smooth(level / 0.5)
    rnd = random.Random(12)
    # marigold petals
    for k in range(34):
        f = rnd.random() ** 1.2
        y = 1120 + f * 800
        hw = lerp(200, 620, f)
        x = 540 + ((rnd.uniform(-hw, hw) + t * (14 + 20 * f) + hw) % (2 * hw)) - hw
        r = 4 + 10 * f
        bob = math.sin(t * 2 + k) * 2
        setc(ctx, mix('#ffb21e', '#ff7a1a', rnd.random()), a)
        ctx.save()
        ctx.translate(x, y + bob)
        ctx.rotate(rnd.uniform(0, 3) + math.sin(t * 0.7 + k) * 0.4)
        ellipse(ctx, 0, 0, r, r * 0.45)
        ctx.fill()
        ctx.restore()
    # a lost slipper
    sx = 540 + ((t * 22 + 150) % 1100) - 550
    sy = 1440 + math.sin(t * 1.7) * 3
    ctx.save()
    ctx.translate(sx, sy)
    ctx.rotate(-0.25 + math.sin(t * 0.6) * 0.15)
    ellipse(ctx, 0, 0, 40, 13)
    fill_stroke(ctx, hexc('#3f8fd0', a), 3)
    ctx.move_to(-8, 0); ctx.curve_to(4, -16, 22, -12, 30, 2)
    ctx.move_to(-8, 0); ctx.curve_to(6, 8, 20, 9, 30, 2)
    setc(ctx, (0.95, 0.9, 0.3, a)); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    # a plastic bag
    bx = 540 + ((t * 15 + 700) % 1000) - 500
    by = 1330 + math.sin(t * 1.3 + 1) * 2
    ctx.move_to(bx - 30, by)
    ctx.curve_to(bx - 26, by - 30 - 4 * math.sin(t * 2), bx + 24, by - 34, bx + 30, by)
    ctx.curve_to(bx + 12, by + 8, bx - 14, by + 8, bx - 30, by)
    setc(ctx, (0.96, 0.97, 1, 0.62 * a)); ctx.fill_preserve()
    setc(ctx, (0.6, 0.65, 0.75, 0.7 * a)); ctx.set_line_width(2); ctx.stroke()


def paint_tin(ctx, t, level, rock, roll, dx):
    x, top = TIN[0] + dx, TIN[1]
    wl = top + 96 + (1 - level) * 60
    hw, hh = 92, 200
    _refl(ctx, x - hw, x + hw, wl, 90, t, 0.28 * min(level * 2, 1))
    ctx.save()
    _clip_above(ctx, wl)
    ctx.translate(x, wl)
    ctx.rotate(rock + roll)
    ctx.translate(-x, -wl)
    ctx.rectangle(x - hw, top, 2 * hw, hh)
    ctx.set_source(lin_grad(x - hw, 0, x + hw, 0, [(0, '#8d8a84'), (0.3, '#f4efe2'), (0.65, '#d8d2c4'), (1, '#77736c')]))
    ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    # label and paint drips
    ctx.rectangle(x - hw, top + 34, 2 * hw, 58)
    setc(ctx, '#d2452e'); ctx.fill()
    rnd = random.Random(3)
    for k in range(7):
        px = x - hw + 14 + k * 26
        ctx.move_to(px, top + 4)
        ctx.line_to(px, top + rnd.uniform(18, 60))
        setc(ctx, '#3fa7a0'); ctx.set_line_width(rnd.uniform(7, 13)); ctx.set_line_cap(1); ctx.stroke()
    ellipse(ctx, x, top, hw, 22)
    fill_stroke(ctx, '#c9c4b8', 4)
    ellipse(ctx, x, top, hw * 0.8, 15)
    setc(ctx, '#3fa7a0', 0.8); ctx.fill()
    ctx.restore()
    _lap(ctx, x - hw, x + hw, wl, t, 0.6)


def plank(ctx, t, th, level):
    ax, ay = PLANK_A
    ay += (1 - level) * 60 + math.sin(t * 2.1) * 2.5
    bx, by = ax + PLANK_L * math.cos(th), ay - PLANK_L * 0.45 * math.sin(th) + math.sin(t * 2.1 + 1.3) * 2.5
    nx, ny = -(by - ay), (bx - ax)
    n = math.hypot(nx, ny)
    w = 17 + 6 * abs(math.sin(th))
    nx, ny = nx / n * w, ny / n * w * (0.55 + 0.45 * abs(math.cos(th)))
    poly(ctx, [(ax - nx, ay - ny + 9), (bx - nx, by - ny + 9), (bx + nx, by + ny + 9), (ax + nx, ay + ny + 9)])
    setc(ctx, '#4a321f'); ctx.fill()
    poly(ctx, [(ax - nx, ay - ny), (bx - nx, by - ny), (bx + nx, by + ny), (ax + nx, ay + ny)])
    fill_stroke(ctx, '#b88954', 3.5)
    for q in (-0.4, 0.3):
        ctx.move_to(ax + nx * q + (bx - ax) * 0.06, ay + ny * q + (by - ay) * 0.06)
        ctx.line_to(ax + nx * q + (bx - ax) * 0.92, ay + ny * q + (by - ay) * 0.92)
        setc(ctx, '#8a6238', 0.8); ctx.set_line_width(2); ctx.stroke()
    for q in (0.08, 0.93):          # nails
        setc(ctx, '#3a2c22')
        ellipse(ctx, ax + (bx - ax) * q, ay + (by - ay) * q, 3.5, 2.5)
        ctx.fill()
    _lap(ctx, min(ax, bx) + 10, max(ax, bx) - 10, max(ay, by) + ny + 12, t, 0.35)


def big_drum(ctx, t, level):
    x, y, s = DRUM
    wl = y - depth_px(y, level)
    if level > 0.05:
        _refl(ctx, x - 120 * s, x + 120 * s, wl, 120, t, 0.3 * min(level * 2, 1))
    ctx.save()
    _clip_above(ctx, wl)
    drum(ctx, x, y, s)
    ctx.restore()
    if level > 0.05:
        _lap(ctx, x - 120 * s, x + 120 * s, wl, t, 0.6 * min(level * 3, 1))


def flood(ctx, x, y, sc, t=0.0, level=1.0, plank_th=None, rock=0.05, roll=0.0, tin_dx=0.0, tin_on=True,
          clouds=1.0, rings=1.0, sill=True):
    storm_clouds(ctx, t, clouds)
    if level > 0.01:
        water_plane(ctx, t, level)
        rain_rings(ctx, t, rings * min(level * 2, 1))
        floaters(ctx, t, level)

    def sunk(base, fn, x0, x1):
        wl = base - depth_px(base, level)
        if level > 0.05:
            _refl(ctx, x0, x1, wl, (x1 - x0) * 0.55, t, 0.26 * min(level * 2, 1))
        ctx.save()
        _clip_above(ctx, wl)
        fn()
        ctx.restore()
        if level > 0.05:
            _lap(ctx, x0, x1, wl, t, 0.5 * min(level * 3, 1))

    sunk(1066, lambda: scrap_pile(ctx, 612, 1062, 0.42), 560, 670)
    sunk(1330, lambda: tea_stall(ctx, 880, 1330, 0.78, t), 762, 1000)
    sunk(1360, lambda: dustbin(ctx, 150, 1360, 0.75), 100, 205)

    def stack():
        crate(ctx, 300, 1500, 176, 124)
        crate(ctx, 314, 1376, 150, 112, '#b98a5a')
        crate(ctx, 330, 1264, 122, 98, '#a07045')
    sunk(1500, stack, 300, 476)
    if sill:   # ledge under Kaalu's window
        sx, sy = SILL
        poly(ctx, [(sx - 52, sy + 2), (sx + 46, sy - 16), (sx + 50, sy - 4), (sx - 50, sy + 16)])
        fill_stroke(ctx, '#e9d8c0', 3)
    if tin_on:
        paint_tin(ctx, t, level, rock, roll, tin_dx)
    big_drum(ctx, t, level)
    if plank_th is not None:
        plank(ctx, t, plank_th, level)


PROPS['flood'] = flood
PROPS['bigdrum'] = lambda ctx, x, y, s=1.0, t=0.0: big_drum(ctx, t, 0.0)

# ------------------------------------------------------------------ rain streaks + lightning, drawn over everything
FLOOD_SHOTS, RAIN_AMT, FLASH = set(), {}, {}
_fg_orig = E.foreground


def _foreground(ctx, tg):
    s = EP.shot_at(tg)
    if s.name not in FLOOD_SHOTS:
        return _fg_orig(ctx, tg)
    tl = tg - s.start
    amt = V(RAIN_AMT.get(s.name, 1.0), tl, s.dur)
    ctx.save()
    ctx.identity_matrix()
    rnd = random.Random(8)
    for k in range(int(230 * amt)):
        near = rnd.random()
        sp = 1.5 + near * 1.6
        x = rnd.uniform(-60, 1180)
        y = ((rnd.random() + tg * sp) % 1.0) * 2200 - 140
        ln = 40 + 85 * near
        setc(ctx, (0.86, 0.92, 1.0, 0.10 + 0.20 * near))
        ctx.set_line_width(1.4 + 1.8 * near)
        ctx.move_to(x - y * 0.08, y)
        ctx.line_to(x - y * 0.08 - ln * 0.08, y + ln)
        ctx.stroke()
    fl = 0.0
    for t0 in FLASH.get(s.name, ()):
        for off, g in ((0, 1.0), (0.22, 0.6)):
            dt = tl - t0 - off
            if dt >= 0:
                fl = max(fl, g * math.exp(-dt * 7))
    if fl > 0.01:
        ctx.rectangle(0, 0, W, H)
        setc(ctx, (0.82, 0.88, 1.0, 0.5 * fl))
        ctx.fill()
    ctx.restore()


E.foreground = _foreground


# ------------------------------------------------------------------ actor with a path, a rocking motion, a time window
class X(Actor):
    def __init__(self, char, pose='sit', path=None, posef=None, rock=None, show=None, **kw):
        super().__init__(char, pose, **kw)
        self.path, self.posef, self.rock, self.show = path, posef, rock, show

    def draw(self, ctx, tl, tg, d, ep):
        if self.show and not (self.show[0] <= tl < self.show[1]):
            return
        if self.path:
            self.at = self.path(tl, d)
            self.pose = self.posef(tl, d) if self.posef else self.pose
            self.to, self.then = (self.at if self.pose in ('walk', 'run') else None), None
        ctx.save()
        if self.rock:
            dx, dy, ang = self.rock(tl, d)
            ctx.translate(self.at[0] + dx, self.at[1] + dy)
            ctx.rotate(ang)
            ctx.translate(-self.at[0], -self.at[1])
        super().draw(ctx, tl, tg, d, ep)
        ctx.restore()


def F(name, flash=(), rain_amt=1.0, fl=None, **kw):
    """A shot on the flooded-alley set."""
    FLOOD_SHOTS.add(name)
    RAIN_AMT[name] = rain_amt
    FLASH[name] = flash
    sfx = list(kw.pop('sfx', [])) + [(max(t0 - 0.05, 0) + 0.25, 'thunder') for t0 in flash]
    return EP.shot(name, props=False, puddle_on=False, props_back=[('flood', 0, 0, 1, fl or {})], sfx=sfx, **kw)


def wob(a=0.05, sp=2.3):
    return lambda tl, d: a * math.sin(tl * sp) + a * 0.4 * math.sin(tl * sp * 2.7 + 1)


def LK(a, b, t0, t1, dy=0.0):
    return lambda tl, d: (lerp(a, b, smooth((tl - t0) / max(t1 - t0, 1e-6))), dy)


BS, TS = 0.80, 0.86      # Bruno / Tiger scale near the camera
SHIVER = lambda tl, d: (math.sin(tl * 41) * 1.6, 0, 0)


def bruno_tin(rockf=wob(), **k):
    kw = dict(look=(-0.5, 0.2), mood='alert', eye=1.0, brows=-0.6, fur_spiky=0.8)
    kw.update(k)
    return X('bruno', 'sit', at=TIN, scale=BS,
             rock=lambda tl, d: (math.sin(tl * 41) * 1.5, 96 * (1 - math.cos(rockf(tl, d))), rockf(tl, d)), **kw)


def tiger_lid(**k):
    kw = dict(look=(0.7, 0.1), fur_spiky=0.9, mood='alert')
    kw.update(k)
    return Actor('tiger', 'sit', at=T_LID, scale=TS, **kw)


def whisker_top(**k):
    kw = dict(look=(0.3, 0.7), eye=0.5, smile=0.3)
    kw.update(k)
    return Actor('whisker', 'sit', at=W_TOP, **kw)


def extras():
    return [Actor('megh', 'sit', at=AWN_M, look=(-0.5, 0.6), eye=0.9, mood='alert'),
            Actor('mithu', 'sit', at=AWN_K, look=(-0.6, 0.6), eye=1.0, mood='alert'),
            Actor('kaalu', 'sit', at=SILL, scale=0.36, look=(0.7, 0.7), smile=0.6)]


WB = (300, 1420, 1.62)       # Whisker on the crates + Tiger on the drum
ACTION = (482, 1640, 1.25)    # drum, plank and paint tin
DUO = ((T_LID[0] + B_LID[0]) / 2, LID_Y - 90, 2.25)

# ------------------------------------------------------------------ shots
# the drum, the plank and the tin stand a little further in, so every face fits the safe zones without showing the edge of the set
DRUM = (320, 1960, 1.5)
T_LID, B_LID, TIN = (235, LID_Y + 6), (408, LID_Y + 8), (750, 1742)
PLANK_A, PLANK_L = (518, 1822), 178
AWN_M, AWN_K = (760, 1108), (820, 1108)
WB, ACTION, DUO = (345, 1310, 1.6), (505, 1500, 1.15), ((T_LID[0] + B_LID[0]) / 2 + 10, LID_Y - 90, 2.25)
TL = lambda k0=1.7, k1=2.1: close('tiger', T_LID, k0, k1, TS)
BL = lambda k0=1.7, k1=2.1: close('bruno', B_LID, k0, k1, BS)
BT = lambda k0=1.5, k1=1.9: close('bruno', TIN, k0, k1, BS, dx=-25, dy=20)
WT = lambda k0=1.8, k1=2.2: close('whisker', W_TOP, k0, k1)
NO = dict(tin_on=False)
SAFE = dict(tin_on=False, plank_th=0.0, rings=0.6)

# ---- cold open
F('cold1', lines=['co1'], pre=0.5, post=0.2, music='calm', cam=move((540, 1380, 1.08), (505, 1490, 1.15)), actors=[bruno_tin(wob(0.06)), tiger_lid(look=(0.9, 0.2), brows=-0.5)])
F('cold2', lines=['co2'], pre=0.1, post=0.2, flash=(0.3,), cam=BT(), fl=dict(rock=wob(0.1, 3)), actors=[bruno_tin(wob(0.1, 3), look=(-0.7, 0), brows=-1, smile=-1.5)])
F('cold3', lines=['co3'], pre=0.1, post=0.2, cam=TL(), fl=NO, actors=[tiger_lid(look=ease_look((0.9, 0.1), (0.2, 0.5), 1.4, 2.2), brows=ease(-0.7, 0.6, 1.4, 2.4), smile=-1)])
F('cliffhanger', lines=['co4'], pre=0.3, post=0.9, cam=move(ACTION, (505, 1510, 1.2)), actors=[bruno_tin(wob(0.08)), tiger_lid(look=ease_look((0.9, 0.2), EYES, 3.4, 4.2), brows=-0.7)])
intro_slot(EP)
F('title', dur=4.2, cam=move((540, 800, 1.0), (540, 960, 1.0)), music='intro', flash=(1.3,), fl=dict(level=ease(0.25, 0.6)), actors=extras() + [whisker_top(), tiger_lid()])

# ---- the flood
F('monsoon', lines=['n1'], pre=0.3, post=0.3, music='tension', cam=move((540, 1100, 1.05), (560, 1480, 1.4)), fl=dict(level=ease(0.5, 1.0, 0, 6), tin_on=False), actors=extras() + [whisker_top(), tiger_lid()])
F('climbed', lines=['n2'], pre=0.2, post=0.3, fl=NO, cam=cuts((0, (540, 1080, 1.15), (540, 1090, 1.2)), (3.6, (310, 1680, 2.0), (305, 1680, 2.1)), by_hand=True),
  actors=extras() + [during(whisker_top(look=(-0.3, 0.8), eye=0.8), 0, 3.6), tiger_lid(look=(0.2, -0.3), brows=-0.7, smile=-0.6)])
F('all_right', lines=['w1', 't1'], pre=0.2, gap=0.3, post=0.3, fl=NO, cam=move(WB, (340, 1310, 1.66)),
  actors=[whisker_top(look=(-0.3, 0.9), eye=1, brows=-0.7), tiger_lid(look=(0.4, -0.8), brows=-0.6, smile=0.3, head_dx=shaky(2))])
F('bruno', lines=['n3'], pre=0.3, post=0.4, flash=(3.0,), cam=move((760, 1550, 1.7), (TIN[0], TIN[1] - 170, 2.0)), fl=dict(rock=wob(0.09, 3)), actors=[bruno_tin(wob(0.09, 3), brows=-1, smile=-1.2)])
F('laugh', lines=['k1'], pre=0.1, post=0.3, cam=move((SILL[0] + 10, SILL[1] - 40, 3.3), (SILL[0] + 10, SILL[1] - 45, 3.7)),
  actors=[Actor('kaalu', 'sit', at=SILL, scale=0.36, look=(0.8, 0.7), smile=1.2, brows=0.6, tilt=giggle(0.1, 9))])
F('good', lines=['t2'], pre=0.2, post=0.3, cam=TL(1.6, 2.0), fl=NO, actors=[tiger_lid(look=(0.8, 0.1), fur_spiky=0.5, **{**CROSS})])
F('hurt_you', lines=['w2'], pre=0.2, post=0.3, music='sad', cam=WT(), fl=NO, actors=[whisker_top(look=(-0.4, 0.8), eye=0.8, brows=-0.7, smile=0.2)])
F('horrible', lines=['t3', 'w3'], pre=0.2, gap=0.3, post=0.2, cam=move(WB, (340, 1310, 1.68)), fl=NO,
  actors=[whisker_top(look=(-0.3, 0.9), eye=0.8, brows=-0.6), tiger_lid(look=ease_look((0.8, 0.2), (0.4, -0.9), 1.0, 1.8), fur_spiky=0.4, **SAD)])
F('nobody_coming', lines=['t4'], pre=0.3, post=0.5, cam=TL(1.8, 2.3), fl=NO, props_front=[tear('tiger', T_LID, TS, a=ease(0, 1, 4.5, 5.5))],
  actors=[tiger_lid(look=ease_look((0.3, -0.6), (0, 0.7), 1.5, 2.8), fur_spiky=0.2, eye=0.85, **{**SAD})])
F('run_so_fast', lines=['w4'], pre=0.2, post=0.6, cam=WT(1.9, 2.3), fl=NO, actors=[whisker_top(look=(-0.4, 0.8), eye=0.8, brows=-0.7, smile=0.5, tilt=-0.08)])

# ---- the plank
F('tips', lines=['n4'], pre=0.3, post=0.4, music='tension', flash=(0.4,), cam=move((TIN[0], TIN[1] - 160, 1.8), (TIN[0] - 10, TIN[1] - 175, 2.2)), fl=dict(rock=lambda tl, d: 0.15 * math.sin(tl * 3.1) * (1 - 0.6 * smooth((tl - 2) / 2))),
  actors=[bruno_tin(lambda tl, d: 0.15 * math.sin(tl * 3.1) * (1 - 0.6 * smooth((tl - 2) / 2)), look=ease_look((0.2, 0.6), (-0.8, 0), 2, 2.8), brows=-1.0, smile=-1.6)])
F('a_plank', lines=['t5', 'w5'], pre=0.2, gap=0.2, post=0.2, fl=dict(plank_th=-1.25), cam=cuts((0, (330, 1600, 1.8), (330, 1605, 1.9)), (2.9, (400, 1000, 2.0), (400, 995, 2.2)), by_hand=True),
  actors=[during(whisker_top(look=(-0.3, 0.9), eye=1, brows=0.4), 2.9), during(tiger_lid(look=ease_look((0.8, 0.1), (0.8, 0.8), 0.8, 1.4), brows=0.5, fur_spiky=0.2, smile=0), 0, 2.9)])
F('push', lines=['n5', 't6'], pre=0.2, gap=0.2, post=0.4, music='reveal', cam=move((500, 1540, 1.25), ACTION, 1.0, 3.5), fl=dict(plank_th=ease(-1.25, 0.0, 1.6, 4.0), rock=wob(0.07, 3.0)),
  actors=[whisker_top(look=(0.3, 0.8), eye=1, brows=-0.6), tiger_lid(look=ease_look((0.9, 0.6), (0.9, 0.1), 4, 5), fur_spiky=0.3, brows=0.7, paw_raise=lambda tl, d: 0.9 * smooth((tl - 0.6) / 0.6) * (1 - smooth((tl - 2.6) / 0.5)),
                    head_dx=lambda tl, d: 10 * smooth((tl - 1.2) / 0.8)), bruno_tin(wob(0.07, 3.0), look=(-0.8, 0.1), brows=-0.9)])
def cross_path(tl, d):
    x0, y0 = TIN
    py = PLANK_A[1] - 6
    if tl < 1.4:
        k = smooth(tl / 1.4)
        return (lerp(x0, 715, k), lerp(y0, py, k) - math.sin(k * math.pi) * 12)
    if tl < 6.4:
        k = (tl - 1.4) / 5.0
        return (lerp(715, 480, k), py + abs(math.sin(tl * 3.4)) * 5)
    if tl < 7.3:
        k = smooth((tl - 6.4) / 0.9)
        return (lerp(480, B_LID[0], k), lerp(py, B_LID[1], k) - math.sin(k * math.pi) * 95)
    return B_LID

F('cross', lines=['n6'], pre=0.5, post=1.0, sfx=[(8.2, 'plop')], cam=FnCam(lambda tl, d: tuple(lerp(a, b, smooth((tl - 5.5) / 2.5)) for a, b in zip(ACTION, (440, 1540, 1.35)))),
  fl=dict(plank_th=0.0, rock=lambda tl, d: 0.07 * math.sin(tl * 2.6) if tl < 1.4 else 0.0, roll=ease(0, 1.45, 1.5, 4.0), tin_dx=ease(0, 150, 1.5, 7.5)),
  actors=[whisker_top(look=(0.2, 0.9), eye=1, brows=-0.4, smile=ease(0, 1, 7.3, 8.5)), tiger_lid(look=(0.9, 0.3), fur_spiky=0.2, mood='calm', brows=-0.3, smile=ease(0, 0.8, 7.3, 8.5)),
          X('bruno', 'walk', at=TIN, scale=BS, path=cross_path, face=-1, tail_up=0.2, mood='alert', fur_spiky=0.8,
            posef=lambda tl, d: 'sit' if (tl < 0.25 or tl >= 7.3) else 'walk',
            rock=lambda tl, d: (math.sin(tl * 41) * 1.6, 0, 0.05 * math.sin(tl * 3.4) if 1.4 < tl < 6.4 else 0), look=(-0.5, 0.3), eye=0.9, brows=-0.8, head_dy=8)])

# ---- side by side
b_lid = lambda **k: X('bruno', 'sit', at=B_LID, scale=BS, **{**dict(rock=SHIVER, fur_spiky=0.6, head_dy=6), **k})
D2 = lambda z0=2.2, z1=2.3: move((DUO[0], 1616, z0), (DUO[0], 1616, z1))      # Whisker, up on the crates, is just above the picture
F('why', lines=['b1', 't7'], pre=0.5, gap=0.5, post=0.4, music='calm', rain_amt=0.55, cam=D2(), fl=SAFE,
  actors=[tiger_lid(look=TO_R, fur_spiky=0, mood='calm', eye=0.9, brows=ease(0, -0.6, 4, 6), smile=0.2), b_lid(look=ease_look((-0.8, 0), (0.1, 0.7), 1.8, 2.6), eye=0.8, brows=-0.8, smile=-0.8)])
F('nobody_ever', lines=['b2', 't8'], pre=0.4, gap=0.5, post=0.6, rain_amt=0.5, cam=D2(2.25, 2.35), fl=SAFE,
  actors=[tiger_lid(look=TO_R, fur_spiky=0, mood='calm', brows=-0.6, smile=ease(-0.4, 0.9, 5, 7), tilt=ease(0, 0.12, 5, 7)), b_lid(look=ease_look((0.1, 0.8), (-0.8, 0), 5.5, 6.5), eye=0.8, brows=-0.8, smile=ease(-0.9, 0.3, 6, 8))])
F('lean', lines=['n7'], pre=0.4, post=1.0, music='home', rain_amt=ease(0.5, 0.2), cam=D2(2.35, 2.2), fl=dict(tin_on=False, plank_th=0.0, rings=0.4, clouds=ease(1, 0.7)),
  actors=[tiger_lid(look=(0.5, 0.2), fur_spiky=0, mood='calm', eye=ease(0.9, 0.55, 6, 8), smile=ease(0.2, 1, 5, 6.5)),
          X('bruno', 'sit', path=lambda tl, d: (lerp(B_LID[0], B_LID[0] - 38, smooth((tl - 3.4) / 2.4)), B_LID[1]), scale=BS, look=LK(-0.2, -0.7, 3.4, 4.5, 0.2), eye=ease(0.8, 0.55, 5.5, 7.5),
            brows=-0.3, fur_spiky=ease(0.6, 0.2), head_dy=6, smile=ease(0, 0.6, 6, 7.5), rock=lambda tl, d: (math.sin(tl * 41) * 1.4 * (1 - smooth((tl - 5) / 2)), 0, 0))])

# ---- the sunny spot
NOPUD = dict(puddle_on=False, tod='morning', rain=False)
W_CARD, T_BY_W, SUN = (330, 1790), (650, 1782), (620, 1720)
EP.shot('tiger_asks', lines=['t9'], pre=0.9, post=1.9, **NOPUD, fade=True, card='The next morning', music='morning', rays=0.4, cam=close('tiger', T_BY_W, 1.8, 2.4),
        actors=[Actor('whisker', 'sit', at=W_CARD, look=TO_R), Actor('tiger', 'sit', at=T_BY_W, look=ease_look((-0.6, 0.2), EYES, 3.6, 4.4), eye=1, brows=-0.5, smile=0.3, tilt=ease(0, 0.14, 4.4, 5.6))])
EP.shot('two_things', lines=['w6'], pre=0.2, post=0.7, **NOPUD, rays=0.4, cam=move((490, 1630, 1.8), (490, 1625, 2.0)),
        actors=[Actor('whisker', 'sit', at=W_CARD, look=TO_R, eye=0.8, smile=1, tilt=0.08), Actor('tiger', 'sit', at=T_BY_W, look=TO_L, smile=1.1)])
EP.shot('sunny', lines=['n8'], pre=0.4, post=0.6, music='playful', **NOPUD, rays=0.55, cam=move((560, 1540, 1.35), (560, 1550, 1.5)), sfx=[(8.4, 'wahwah')],
        actors=[X('kaalu', 'walk', at=(1180, 1790), to=(830, 1750), move=(0.2, 2.6), then=None, face=-1, swagger=1, tail_up=0.9, show=(0, 8.2)),
                X('kaalu', 'walk', at=(830, 1750), to=(1250, 1800), move=(8.2, 10.4), then=None, tail_up=0.1, show=(8.2, 99)),
                Actor('bruno', 'walk', at=(-140, 1740), to=(415, 1730), move=(4.6, 7.0), then='sit', look=(0.9, 0.1), eye=0.7, brows=0.5),
                Actor('tiger', 'sit', at=SUN, look=LK(0.8, -0.6, 6.5, 7.5, 0.0), smile=ease(-0.6, 1.2, 6.6, 7.6), brows=ease(-0.6, 0, 5.5, 6.6), eye=0.9)])
BB, TT = (380, 1740), (680, 1735)
EP.shot('a_fish', lines=['b3', 't10'], pre=0.4, gap=0.5, post=4.2, **NOPUD, rays=0.55, music='home', cam=move((530, 1590, 1.7), (530, 1560, 1.45), 4, 9),
        props_front=[('fresh_fish', 535, 1800, 0.8)],
        actors=[Actor('bruno', 'sit', at=BB, look=ease_look((0.1, 0.8), (0.8, 0), 3.6, 4.6), eye=0.85, brows=-0.4, smile=ease(0, 0.9, 5, 7)),
                Actor('tiger', 'sit', at=TT, look=ease_look((-0.3, 0.9), (-0.8, 0), 6, 6.8), eye=1, brows=-0.3, smile=1.2, tilt=ease(0, -0.12, 6, 7.4))])
story_end(EP, 't10')
EP.shot('end', lines=['w7'], pre=0.8, post=3.5, puddle_on=False, tod='sunset', rain=False, music='wise', cam=move((540, 1430, 1.25), (540, 1420, 1.35)),
        actors=[Actor('whisker', 'sit', at=(330, 1780), look=EYES, eye=0.8, smile=0.9), Actor('bruno', 'curl', at=(800, 1730), eye=0.0, smile=0.6), Actor('tiger', 'curl', at=(610, 1800), eye=0.0, smile=0.9)])

# time passes or the place changes here: dip to black instead of a hard cut
soften(EP, 'sunny', 'a_fish')

# the 2:59 download copy: no Kaalu at the window and no talk after; the rescue stays whole
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('all_right', 'laugh', 'tiger_asks', 'two_things'),
               hold={'a_fish': 2.0, 'end': 1.8})
