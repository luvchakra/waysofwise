"""Episode 9: Like Water, Good to All (friendship with an enemy). Tiger saves Bruno in a monsoon flood.

Everything flood-specific (water, paint tin, plank, storm clouds, rain streaks, lightning, thunder) lives in this
file, so the shared framework is untouched.
"""
import math, random
import numpy as np
import whisker.engine as E
import whisker.score as SC
from whisker.engine import *

S = SPOTS
EP = Episode(
    id='ep09', title='Like Water, Good to All',
    nugget='Be good to the good. Be good to the not-good, too.',
    nugget_sub="Friendship isn't only kept, it's made. Sometimes with the very one who hurt you.",
    source='Tao Te Ching, chapters 8 and 49', tod='night', rain=True, seed=9)

EP.lines([
    ('n1', 'narrator', 'The monsoon came all at once. By evening the drain had choked, and brown water rose over the bricks.'),
    ('n2', 'narrator', 'The cats scattered upward. Whisker sat on the highest crate, perfectly dry, and perfectly calm.'),
    ('n2b', 'narrator', 'Tiger perched on the blue drum, fur on end.'),
    ('n3', 'narrator', 'Then Tiger heard a yowl.'),
    ('n4', 'narrator', 'Across the alley, on a wobbling paint tin, was Bruno. His eyes wide.'),
    ('k1', 'kaalu', 'Ha! Look at the big bully now!'),
    ('t1', 'tiger', 'Serves him right.'),
    ('w1', 'whisker', 'Water is the softest thing there is. And it is good to everything.'),
    ('w1b', 'whisker', "It gives itself to the rose, and to the weed. It doesn't ask which one deserves it."),
    ('t2', 'tiger', "But he's Bruno! He was never good to me."),
    ('w2', 'whisker', 'No. And who will you be tonight? That is the only part you get to choose.'),
    ('n5', 'narrator', 'The paint tin tipped.'),
    ('n5b', 'narrator', 'Tiger looked at a broken plank, floating near the drum.'),
    ('t3', 'tiger', 'Ugh... Fine!'),
    ('n6', 'narrator', 'Tiger hooked the plank with both paws, and shoved.'),
    ('t4', 'tiger', 'Walk! Bruno, walk on it! Now!'),
    ('n7', 'narrator', 'Shaking, limping, Bruno crossed the plank, and tumbled onto the drum. Dripping, miserable, and alive.'),
    ('b1', 'bruno', "Why'd you do that? I took your fish head."),
    ('t5', 'tiger', "I don't know. I guess I didn't want to be a cat who laughs."),
    ('n8', 'narrator', "Very stiffly, the way you do something you've never done before, Bruno pressed his big wet side against Tiger's."),
    ('n8b', 'narrator', 'They sat like that until morning, when the water went down, and the sun came out.'),
    ('n9', 'narrator', 'From then on, whenever Kaalu tried to push Tiger out of the sunny spot, a large shape would appear, and simply sit there.'),
    ('t6', 'tiger', 'I think I have a new friend.'),
    ('w3', 'whisker', 'Water wears down stone. Not by hitting it. By being good to it, long enough.'),
    ('w4', 'whisker', 'Kindness is how enemies turn into friends.'),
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
AWN_M, AWN_K = (830, 1108), (935, 1108)  # Megh and Mithu on the tailor's awning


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
F('title', dur=4.4, cam=move((540, 800, 1.0), (540, 960, 1.0)), music='intro', flash=(1.3,),
  fl=dict(level=ease(0.25, 0.6)), actors=extras() + [whisker_top(), tiger_lid()])
F('monsoon', lines=['n1'], pre=0.4, post=0.6, music='tension', cam=move((540, 1100, 1.05), (560, 1500, 1.5)),
  fl=dict(level=ease(0.5, 1.0, 0, 6)), actors=extras() + [whisker_top(), tiger_lid()])
F('scatter', lines=['n2', 'n2b'], pre=0.3, gap=0.9, post=0.5,
  cam=FnCam(lambda tl, d: tuple(lerp(a, b, smooth((tl - 6.6) / 2.2)) for a, b in
                                zip(frame_on(W_TOP, 'whisker', zoom=2.5), frame_on(T_LID, 'tiger', zoom=2.6)))),
  actors=extras() + [whisker_top(look=(0.2, 0.5), eye=0.45, smile=0.5), tiger_lid(look=(0.3, 0.6))])
F('yowl', lines=['n3'], pre=1.5, post=0.7, sfx=[(0.35, 'yowl')],
  cam=move(frame_on(T_LID, 'tiger', zoom=2.6), frame_on(T_LID, 'tiger', zoom=2.9), 0.3, 1.2),
  actors=[whisker_top(), tiger_lid(look=LK(0.2, 0.9, 0.5, 0.9, 0.1), tilt=ease(0, 0.14, 0.5, 1.0), eye=1.0)])
F('bruno', lines=['n4'], pre=0.4, post=0.6, sfx=[(0.2, 'yowl'), (4.0, 'splash')], flash=(4.6,),
  cam=move((700, 1560, 1.45), frame_on(TIN, 'bruno', zoom=2.25)),
  actors=[bruno_tin(wob(0.075), mouth=lambda tl, d: 0.9 * smooth(1 - abs(tl - 0.7) / 0.6)), tiger_lid()])
F('laugh', lines=['k1'], pre=0.3, post=0.5, music='playful',
  cam=move((SILL[0] + 10, SILL[1] - 40, 3.3), (SILL[0] + 10, SILL[1] - 45, 3.7)),
  actors=[Actor('kaalu', 'sit', at=SILL, scale=0.36, look=(0.8, 0.7), smile=1.0, brows=-0.4,
                tilt=lambda tl, d: 0.1 * math.sin(tl * 9))])
F('serves', lines=['t1'], pre=0.4, post=0.9, music='tension', cam=move(WB, (300, 1410, 1.72)),
  actors=[whisker_top(look=(0.3, 0.8), eye=0.5, smile=0.2),
          tiger_lid(look=LK(0.8, -0.5, 1.6, 2.2, -0.5), brows=-0.7, fur_spiky=0.5, smile=0.4,
                    head_dy=ease(0, -6, 1.6, 2.2))])
F('water', lines=['w1'], pre=0.6, post=0.5, music='wise',
  cam=move(frame_on(W_TOP, 'whisker', zoom=2.5), frame_on(W_TOP, 'whisker', zoom=2.9)),
  actors=[whisker_top(look=(0.4, 0.8), eye=0.5, smile=0.4)])
F('rose', lines=['w1b'], pre=0.5, post=0.8, rain_amt=0.7, cam=move((560, 1380, 1.7), (600, 1560, 2.1)),
  fl=dict(tin_on=False), actors=[])
F('but', lines=['t2', 'w2'], pre=0.3, gap=0.8, post=0.9, cam=move(WB, (300, 1415, 1.75)),
  actors=[whisker_top(look=LK(0.3, -0.5, 3.0, 3.8, 0.8), eye=0.55, smile=0.4,
                      head_dy=ease(0, 5, 3.0, 3.8)),
          tiger_lid(look=(-0.5, -0.7), brows=-0.5, fur_spiky=0.4, head_dy=-6,
                    tilt=lambda tl, d: 0.08 * math.sin(tl * 4) * (tl < 3))])
F('tips', lines=['n5'], pre=0.4, post=0.8, music='tension', sfx=[(0.5, 'splash'), (0.6, 'yowl')], flash=(0.4,),
  cam=move(frame_on(TIN, 'bruno', zoom=2.0), frame_on(TIN, 'bruno', zoom=2.3), shake=0.5),
  fl=dict(rock=lambda tl, d: 0.17 * math.sin(tl * 3.1) * (0.6 + 0.4 * math.sin(tl * 1.3))),
  actors=[bruno_tin(lambda tl, d: 0.17 * math.sin(tl * 3.1) * (0.6 + 0.4 * math.sin(tl * 1.3)),
                    mouth=lambda tl, d: 0.9 * smooth(1 - abs(tl - 0.9) / 0.5), brows=-1.0)])
F('plank', lines=['n5b'], pre=0.3, post=0.5,
  cam=FnCam(lambda tl, d: tuple(lerp(a, b, smooth((tl - 1.6) / 1.6)) for a, b in
                                zip(frame_on(T_LID, 'tiger', zoom=2.5), (430, 1800, 2.0)))),
  fl=dict(plank_th=-1.25), actors=[tiger_lid(look=LK(0.8, 0.5, 1.2, 2.0, 0.7), head_dy=ease(0, 9, 1.2, 2.0), fur_spiky=0.5)])
F('fine', lines=['t3'], pre=0.5, post=0.5, cam=move(frame_on(T_LID, 'tiger', zoom=2.9), frame_on(T_LID, 'tiger', zoom=3.2)),
  fl=dict(plank_th=-1.25),
  actors=[tiger_lid(look=LK(0.3, 0.9, 0.9, 1.4, 0.1), brows=-0.8, fur_spiky=0.3, eye=ease(0.45, 1.0, 0.9, 1.3),
                    head_dy=ease(-8, 0, 0.9, 1.4))])
F('shove', lines=['n6', 't4'], pre=0.3, gap=0.7, post=0.6, music='reveal', sfx=[(2.4, 'splash'), (4.3, 'thud')],
  cam=move((430, 1700, 1.6), ACTION, 1.5, 4.5),
  fl=dict(plank_th=ease(-1.25, 0.0, 2.3, 4.4), rock=wob(0.09, 3.0)),
  actors=[tiger_lid(look=(0.9, 0.5), fur_spiky=0.3, brows=-0.3, paw_raise=lambda tl, d: 0.9 * smooth((tl - 1.2) / 0.6) * (1 - smooth((tl - 2.6) / 0.5)),
                    head_dx=lambda tl, d: 10 * smooth((tl - 1.2) / 0.8)),
          bruno_tin(wob(0.09, 3.0))])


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


F('cross', lines=['n7'], pre=0.5, post=1.0, sfx=[(1.3, 'tap'), (7.3, 'thud'), (8.0, 'splash')],
  cam=FnCam(lambda tl, d: tuple(lerp(a, b, smooth((tl - 5.5) / 2.5)) for a, b in zip(ACTION, (400, 1620, 1.6)))),
  fl=dict(plank_th=0.0, rock=lambda tl, d: 0.07 * math.sin(tl * 2.6) if tl < 1.4 else 0.0,
          roll=ease(0, 1.45, 1.5, 4.0), tin_dx=ease(0, 150, 1.5, 7.5)),
  actors=[tiger_lid(look=(0.9, 0.4), fur_spiky=0.2, mood='calm', smile=ease(0, 0.5, 7.3, 8.5)),
          X('bruno', 'walk', at=TIN, scale=BS, path=cross_path, face=-1, tail_up=0.2, mood='alert', fur_spiky=0.8,
            posef=lambda tl, d: 'sit' if (tl < 0.25 or tl >= 7.3) else 'walk',
            rock=lambda tl, d: (math.sin(tl * 41) * 1.6, 0, 0.05 * math.sin(tl * 3.4) if 1.4 < tl < 6.4 else 0),
            look=(-0.3, 0.6), eye=0.8, brows=0.5, head_dy=8)])
F('why', lines=['b1', 't5'], pre=0.8, gap=1.0, post=0.8, music='calm', rain_amt=0.55, cam=move(DUO, (DUO[0], DUO[1], 2.5)),
  fl=dict(tin_on=False, plank_th=0.0, rings=0.6),
  actors=[tiger_lid(look=LK(0.2, 0.8, 5.5, 6.2, 0.2), fur_spiky=0, mood='calm', eye=0.85, tilt=ease(0, 0.12, 4.6, 5.4)),
          X('bruno', 'sit', at=B_LID, scale=BS, rock=SHIVER, look=LK(0.2, -0.8, 0.6, 1.4, 0.2), eye=0.75, brows=0.6,
            fur_spiky=0.7, head_dy=6)])
F('press', lines=['n8'], pre=0.6, post=1.4, rain_amt=ease(0.5, 0.25), cam=move((DUO[0], DUO[1], 2.5), (DUO[0] + 20, DUO[1] - 30, 1.9)),
  fl=dict(tin_on=False, plank_th=0.0, rings=0.4, clouds=ease(1, 0.7)),
  actors=[tiger_lid(look=(0.5, 0.3), fur_spiky=0, mood='calm', eye=ease(0.85, 0.5, 5, 7), smile=ease(0, 0.7, 5, 6.5)),
          X('bruno', 'sit', path=lambda tl, d: (lerp(B_LID[0], B_LID[0] - 38, smooth((tl - 4.4) / 1.6)), B_LID[1]),
            scale=BS, look=LK(-0.2, -0.7, 4.4, 5.5, 0.2), eye=ease(0.75, 0.5, 5.5, 7.5), brows=0.4,
            fur_spiky=ease(0.7, 0.3), head_dy=6, smile=ease(0, 0.4, 6, 7.5),
            rock=lambda tl, d: (math.sin(tl * 41) * 1.4 * (1 - smooth((tl - 5) / 2)), 0, 0))])
F('dawn', lines=['n8b'], pre=0.9, post=1.3, fade=True, music='reveal', tod='morning', rain=False, rain_amt=0.0, wet=1.0,
  rays=ease(0.1, 0.6), cam=move((330, 1560, 1.75), (400, 1420, 1.3)), sfx=[(1.2, 'bell'), (3.5, 'drips')],
  fl=dict(tin_on=False, plank_th=None, rings=0.0, clouds=0.0, level=ease(1.0, 0.0, 1.0, 6.5)),
  actors=[whisker_top(look=(-0.3, 0.8), eye=0.4, smile=0.7),
          Actor('tiger', 'curl', at=(T_LID[0] + 6, T_LID[1] + 2), scale=TS, smile=0.6),
          Actor('bruno', 'curl', at=(B_LID[0] - 26, B_LID[1]), scale=BS, smile=0.4)])

NOPUD = dict(puddle_on=False, tod='morning', rain=False)
SUN = (620, 1720)
EP.shot('sunny', lines=['n9'], pre=0.5, post=1.2, music='playful', **NOPUD, rays=0.55, sfx=[(0.3, 'footsteps'), (4.4, 'footsteps')],
        cam=move((600, 1570, 1.4), (590, 1580, 1.6)),
        actors=[X('kaalu', 'walk', at=(1180, 1790), to=(875, 1750), move=(0.2, 2.6), then=None, swagger=1, tail_up=0.9,
                  show=(0, 7.6)),
                X('kaalu', 'walk', at=(875, 1750), to=(1250, 1800), move=(7.6, 10.2), then=None, tail_up=0.1, show=(7.6, 99)),
                Actor('bruno', 'walk', at=(-140, 1740), to=(455, 1730), move=(4.2, 6.6), then='sit', look=(0.9, 0.1),
                      eye=0.6, brows=-0.3),
                Actor('tiger', 'sit', at=SUN, look=LK(0.8, -0.6, 6.5, 7.5, 0.0), smile=ease(0, 1, 6.6, 7.6),
                      brows=ease(0.6, 0, 5.5, 6.6), eye=0.9)])
W_CARD = (330, 1790)
T_BY_W = (640, 1780)
EP.shot('friend', lines=['t6'], pre=0.5, post=0.7, **NOPUD, rays=0.4, cam=move((490, 1640, 1.8), (490, 1650, 2.0)),
        actors=[Actor('whisker', 'sit', at=W_CARD, look=(0.6, 0.2), eye=0.5, smile=0.5),
                Actor('tiger', 'sit', at=T_BY_W, look=(-0.7, 0), smile=1, tilt=0.12)])
EP.shot('stone', lines=['w3'], pre=0.5, post=1.0, music='finale', **NOPUD, rays=0.45,
        cam=move(frame_on(W_CARD, 'whisker', zoom=2.4), frame_on(W_CARD, 'whisker', zoom=2.8)),
        actors=[Actor('whisker', 'sit', at=W_CARD, look=(0.6, 0.1), eye=0.45, smile=0.6),
                Actor('tiger', 'sit', at=T_BY_W, look=(-0.8, 0))])
EP.shot('end', lines=['w4'], pre=0.8, post=3.5, puddle_on=False, tod='sunset', rain=False,
        cam=move((600, 1480, 1.35), (600, 1490, 1.45)),
        actors=[Actor('bruno', 'sit', at=(520, 1700), look=(0.5, 0), eye=0.7, smile=0.5),
                Actor('tiger', 'sit', at=(690, 1705), look=(-0.6, -0.2), eye=0.8, smile=0.8)])
