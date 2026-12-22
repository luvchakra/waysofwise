"""Episode 16: The Invisible Cat on Tiger's Back (was: Every Day, Something Is Dropped) (letting go). Remade 2026-12-22 like season 1: Whisker helps Kaalu home,
Tiger is hurt, and at the end of the walk he says where it hurts and puts it down. Voices: ElevenLabs (tts='eleven').

Everything specific to this episode lives in this file: the night street (side-on strip of shops), the big road with
trucks, Kaalu's gate, the jasmine, the "burden" Tiger carries, path-driven walkers, and a few extra sounds.
"""
import math, random
import numpy as np
import cairo
import whisker.engine as E
import whisker.score as SC
import whisker.art as A
from whisker.engine import *
from whisker.remake import *

EP = Episode(
    id='ep16', title="The Invisible Cat on Tiger's Back",
    nugget="Put the grumps down. They're heavy!",
    source='Tao Te Ching, chapter 48, and a Zen tale of two monks', tod='night', rain=False, seed=16, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', "[softly] It was very late. And at the corner, by the chemist's shop, somebody was sitting all alone."),
    ('co2', 'tiger', "[whispers] Whisker, it's Kaalu. He looks all wobbly."),
    ('co3', 'whisker', "[concerned] Oh dear. Come on. Let's help him home."),
    ('co4', 'tiger', '[upset] No! Not HIM.'),
    ('co5', 'narrator', "[whispers] That night, Tiger carried something very heavy, all the way home. [mysteriously] And he didn't even know it was there."),
    ('n1', 'narrator', '[softly] A scooter had bumped into Kaalu. His head was going round, and round, and round. And his home was on the other side of the big, big road.'),
    ('t1', 'tiger', '[hurt] Last week, he pushed me against the wall. And he called me a striped rat! [voice breaking] In front of everybody.'),
    ('w1', 'whisker', '[gently] That was a horrible thing to say. Does it still hurt?'),
    ('t2', 'tiger', '[quietly] Yes.'),
    ('w2', 'whisker', "[softly] You don't have to help him, Tiger. Just stay close to me."),
    ('n2', 'narrator', '[softly] So Kaalu leaned on Whisker. Slow step, by slow step. They waited for the trucks to go by. And then they went across.'),
    ('n3', 'narrator', "[softly] Kaalu went in at his gate. And he didn't even say thank you."),
    ('n4', 'narrator', '[playful] Tiger said nothing for one whole street. He said nothing for two. And then...'),
    ('t3', 'tiger', '[angry] He called me a striped RAT, Whisker! And you HELPED him!'),
    ('t4', 'tiger', "[angry] And he didn't even say thank you!"),
    ('w3', 'whisker', "[calmly] No. He didn't."),
    ('n5', 'narrator', '[playful] Past the sweet shop. Past the cinema. Past the neem tree. Tiger was cross all the way home.'),
    ('w4', 'whisker', "[gently] Tiger? I put Kaalu down at his gate. [softly] I think you're still carrying him."),
    ('t5', 'tiger', "[confused] I'm not carrying him! I'm not... [softly] Oh."),
    ('n6', 'narrator', "[softly] There was jasmine on the wall that night. And there was a big, round moon. And Tiger hadn't seen any of it."),
    ('n7', 'narrator', "[amused] And Kaalu was fast asleep. He wasn't thinking about Tiger at all."),
    ('t6', 'tiger', "[tired] He's so heavy, Whisker. I've been carrying him all week."),
    ('w5', 'whisker', "[thoughtful] I know. An old friend of mine once ate a fish that we were meant to share. [quietly] I didn't speak to him for a whole winter."),
    ('t7', 'tiger', '[surprised] A whole winter?'),
    ('w6', 'whisker', '[wistful] It was a very cold winter. [softly] And I missed him.'),
    ('t8', 'tiger', '[softly] How do I put Kaalu down?'),
    ('w7', 'whisker', "[gently] You don't have to say it was all right. It wasn't. [softly] Just tell me where it hurts."),
    ('t9', 'tiger', '[sad] Everybody laughed. [voice breaking] And I thought, maybe I AM just a rat.'),
    ('w8', 'whisker', "[warmly] You're not a rat. [softly] You're my Tiger."),
    ('n8', 'narrator', '[softly] Tiger took a big breath in. And a long breath out. And those old words got smaller... and smaller... and smaller.'),
    ('t10', 'tiger', '[in wonder] Whisker? [softly] I can smell flowers.'),
    ('t11', 'tiger', "[curious] Are you carrying somebody's words, too? [softly] Who could you tell?"),
    ('w9', 'whisker', "[warmly] Tell somebody who loves you. It's much lighter with two."),
    ('t12', 'tiger', "[sleepy] Whisker? There's more room up here now."),
    ('w10', 'whisker', "[softly] You can put it down now, little one. [warmly] It's been a long walk."),
])


# ------------------------------------------------------------------ extra sounds (this episode only)
_sfx_orig = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR = SC.SR
    if name == 'truck':
        m = int(3.4 * SR); tm = np.arange(m) / SR
        env = np.sin(np.pi * tm / 3.4) ** 3
        f = 62 - 9 * (tm / 3.4)
        ph = 2 * np.pi * np.cumsum(f) / SR
        eng = SC.lp(2 * ((ph / 6.283) % 1) - 1, 420) * (0.75 + 0.25 * np.sin(2 * np.pi * 11 * tm))
        s = (SC.lp(self.rng.standard_normal(m), 500) * 2.4 + eng * 0.9) * env
        self.add(self.sfx, t - 1.5, s / (np.max(np.abs(s)) + 1e-9), 0.26)
    elif name == 'horn':
        for off, ln in ((0.0, 0.22), (0.32, 0.6)):
            m = int(ln * SR); tm = np.arange(m) / SR
            s = sum(SC.lp(np.sign(np.sin(2 * np.pi * f * (1 - 0.03 * tm) * tm)), 1900) for f in (349, 440))
            self.add(self.sfx, t + off, s * SC.adsr(m, 0.02, 0.3, 0.85, 0.08), 0.03)
    elif name == 'buzz':
        m = int(3.0 * SR); tm = np.arange(m) / SR
        ph = 2 * np.pi * 100 * tm
        fl = 0.6 + 0.4 * (SC.lp(self.rng.standard_normal(m), 9) * 14 > 0.2)
        s = SC.lp(2 * ((ph / 6.283) % 1) - 1, 2600) * fl * np.sin(np.pi * tm / 3.0) ** 0.5
        self.add(self.sfx, t, s, 0.016)
    elif name == 'chime':
        for k, (sw, o) in enumerate((('S', 2), ('R', 2), ('G', 2), ('P', 2), ('D', 2), ('S', 3), ('G', 3))):
            m = int(2.2 * SR); tm = np.arange(m) / SR
            f = SC.hz(sw, o)
            s = (np.sin(2 * np.pi * f * tm) + 0.35 * np.sin(2 * np.pi * f * 2.76 * tm) * np.exp(-tm * 5)) * np.exp(-tm * 2.2)
            self.add(self.sfx, t + k * 0.26, s, 0.028)
    else:
        _sfx_orig(self, t, name)


SC.Mix.sfx_at = _sfx

# ------------------------------------------------------------------ small helpers
NT = (0.90, 0.91, 1.03)          # tint for the sets painted here (already night-coloured)
AT = (0.74, 0.78, 1.0)           # tint for the stock alley at night
GY = 1600                        # street: base of the buildings
FY = 1722                        # street: where the cats walk
CS = 0.9                         # street cat scale


def view(ctx):
    return ctx.clip_extents()


def label(ctx, txt, cx, cy, size, col, font='Yatra One', a=1.0):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    e = ctx.text_extents(txt)
    ctx.move_to(cx - e.x_advance / 2, cy + e.height / 2)
    setc(ctx, col, a)
    ctx.show_text(txt)


def glow(ctx, x, y, r, col, a):
    ctx.save()
    ellipse(ctx, x, y, r, r)
    ctx.set_source(rad_grad(x, y, r * 0.05, r, [(0, col + (a,)), (0.4, col + (a * 0.4,)), (1, col + (0,))]))
    ctx.fill()
    ctx.restore()


def pool(ctx, x, y, rx, ry, a):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, ry / rx)
    ctx.arc(0, 0, rx, 0, 6.2832)
    ctx.set_source(rad_grad(0, 0, rx * 0.04, rx, [(0, (1, 0.86, 0.55, a)), (1, (1, 0.86, 0.55, 0))]))
    ctx.fill()
    ctx.restore()


def moon(ctx, x, y, r=70, a=1.0):
    glow(ctx, x, y, r * 4.2, (0.75, 0.82, 1.0), 0.30 * a)
    ellipse(ctx, x, y, r, r)
    ctx.set_source(rad_grad(x - r * 0.3, y - r * 0.3, r * 0.1, r * 1.2, [(0, (1, 1, 0.95, a)), (1, (0.93, 0.92, 0.80, a))]))
    ctx.fill()
    for dx, dy, q in ((-0.3, -0.2, 0.2), (0.25, 0.1, 0.26), (-0.1, 0.4, 0.15), (0.4, -0.35, 0.1)):
        ellipse(ctx, x + dx * r, y + dy * r, q * r, q * r * 0.9)
        setc(ctx, (0.80, 0.80, 0.72, 0.45 * a))
        ctx.fill()


def night_sky(ctx, t, moon_at=(0.74, 0.115), moon_w=None, moon_r=62):
    x0, y0, x1, y1 = view(ctx)
    ctx.rectangle(x0 - 5, y0 - 5, x1 - x0 + 10, y1 - y0 + 10)
    ctx.set_source(lin_grad(0, 300, 0, 1650, [(0, '#080d28'), (0.45, '#162252'), (0.8, '#39407e'), (1, '#6a5890')]))
    ctx.fill()
    rnd = random.Random(4)
    for k in range(150):
        u = (rnd.random() - x0 * 0.05 / 2600) % 1.0
        px, py = x0 - 300 + u * 2600, rnd.uniform(200, 1350)
        r = rnd.uniform(1.4, 3.4)
        setc(ctx, (1, 1, 0.9, rnd.uniform(0.3, 0.95) * (0.65 + 0.35 * math.sin(t * 2 + k * 1.7))))
        ellipse(ctx, px, py, r, r)
        ctx.fill()
    if moon_w:
        moon(ctx, moon_w[0], moon_w[1], moon_r)
    elif moon_at:
        moon(ctx, x0 + (x1 - x0) * moon_at[0], y0 + (y1 - y0) * moon_at[1], moon_r)


def skyline(ctx, base, par=0.45, step=170, hmin=500, hmax=770, seed=0):
    x0, y0, x1, y1 = view(ctx)
    off = x0 * par
    i0 = int(math.floor((x0 - off) / step)) - 1
    for i in range(i0, i0 + int((x1 - x0) / step) + 3):
        rnd = random.Random(i * 13 + seed)
        bx = off + i * step
        h = rnd.uniform(hmin, hmax)
        w = step * rnd.uniform(0.8, 1.15)
        ctx.rectangle(bx, base - h, w, h)
        setc(ctx, mix('#141a40', '#232a5c', rnd.random()))
        ctx.fill()
        if rnd.random() < 0.4:      # water tank
            ctx.rectangle(bx + w * 0.3, base - h - 34, 46, 34)
            ctx.fill()
        for wy in range(4):
            for wx in range(3):
                if rnd.random() < 0.13:
                    ctx.rectangle(bx + 22 + wx * 44, base - h + 34 + wy * 64, 22, 30)
                    setc(ctx, (1, 0.82, 0.48, 0.75))
                    ctx.fill()
                    setc(ctx, mix('#141a40', '#232a5c', 0.5))


# ------------------------------------------------------------------ jasmine, petals
def flower(ctx, x, y, r, t=0.0, gl=0.0, k=0):
    if gl > 0.01:
        glow(ctx, x, y, r * 4.5, (1, 1, 0.9), 0.36 * gl * (0.7 + 0.3 * math.sin(t * 2.2 + k)))
    for j in range(5):
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(j * 1.2566 + k)
        ellipse(ctx, r * 0.62, 0, r * 0.62, r * 0.34)
        setc(ctx, (1, 1, 0.97, 1))
        ctx.fill_preserve()
        setc(ctx, (0.70, 0.74, 0.80, 0.8))
        ctx.set_line_width(max(r * 0.09, 0.7))
        ctx.stroke()
        ctx.restore()
    ellipse(ctx, x, y, r * 0.24, r * 0.24)
    setc(ctx, '#ffd54a')
    ctx.fill()


def jasmine(ctx, x, y, s=1.0, t=0.0, gl=0.0, w=380, drop=420, seed=5, dense=1.0):
    rnd = random.Random(seed)
    n = max(int(w / 36), 2)
    if gl > 0.01:
        glow(ctx, x + w * s / 2, y + drop * s * 0.3, w * s * 0.95, (1, 1, 0.88), 0.22 * gl)
    fl = []
    for k in range(n):
        sx = x + (k + 0.5 + rnd.uniform(-0.35, 0.35)) * w * s / n
        L = drop * s * rnd.uniform(0.3, 1.0)
        ph, amp = rnd.uniform(0, 6), rnd.uniform(8, 22) * s
        pts = [(sx + math.sin(j / 12 * 4 + ph) * amp * j / 12 + math.sin(t * 0.9 + ph) * 7 * s * (j / 12) ** 2, y + L * j / 12)
               for j in range(13)]
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        setc(ctx, '#2a5f3a')
        ctx.set_line_width(3.6 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        for j in range(1, 13):
            px, py = pts[j]
            for side in (-1, 1):
                if rnd.random() < 0.85:
                    ctx.save()
                    ctx.translate(px, py)
                    ctx.rotate(1.57 + side * (0.95 + rnd.uniform(-0.35, 0.35)))
                    ellipse(ctx, 14 * s, 0, 15 * s, 6.5 * s)
                    setc(ctx, mix('#4a9a58', '#235634', rnd.random()))
                    ctx.fill()
                    ctx.restore()
            if rnd.random() < 0.40 * dense:
                fl.append((px + rnd.uniform(-16, 16) * s, py + rnd.uniform(-9, 9) * s, rnd.uniform(9, 13) * s, rnd.uniform(0, 6)))
    for k in range(int(w / 9)):          # thick band of leaves along the top
        px, py = x + rnd.uniform(-10, w + 10) * s, y + rnd.uniform(-26, 30) * s
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(rnd.uniform(0, 3.14))
        ellipse(ctx, 0, 0, 19 * s, 8 * s)
        setc(ctx, mix('#4a9a58', '#1f4c30', rnd.random()))
        ctx.fill()
        ctx.restore()
        if rnd.random() < 0.3 * dense:
            fl.append((px, py, rnd.uniform(9, 13) * s, rnd.uniform(0, 6)))
    for i, (px, py, r, k) in enumerate(fl):
        flower(ctx, px, py, r, t, gl, k)


def petals(ctx, x, y, s=1.0, t=0.0, a=1.0, n=30, w=1100, h=1300, seed=9):
    """Jasmine petals drifting down and across a w x h box whose top-left is (x, y)."""
    rnd = random.Random(seed)
    for k in range(n):
        sp = rnd.uniform(26, 60)
        px = x + (rnd.uniform(0, w) + t * sp * 0.7 + math.sin(t * 0.8 + k) * 40) % w
        py = y + (rnd.uniform(0, h) + t * sp) % h
        r = rnd.uniform(6, 12) * s
        edge = min((py - y) / 160, (y + h - py) / 160, 1)
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(t * rnd.uniform(0.5, 1.6) + k)
        ellipse(ctx, 0, 0, r, r * (0.35 + 0.3 * abs(math.sin(t * 1.3 + k))))
        setc(ctx, (1, 1, 0.96, 0.85 * a * max(edge, 0)))
        ctx.fill()
        ctx.restore()


# ------------------------------------------------------------------ the thing Tiger carries
def burden(ctx, x, y, s=1.0, t=0.0, a=1.0, words=1.0):
    """A dusky cloud with Kaalu's sneering face in it, riding on Tiger's back. (x, y) = where it rests."""
    if a <= 0.01 or s <= 0.01:
        return
    ctx.push_group()
    cy = y - 96 * s
    rnd = random.Random(2)
    for k in range(11):
        an = k / 11 * 6.283
        r = (64 + 16 * math.sin(t * 1.3 + k * 2.1)) * s
        ellipse(ctx, x + math.cos(an) * 74 * s, cy + math.sin(an) * 52 * s + 10 * s, r, r * 0.8)
        setc(ctx, mix('#2a2140', '#4a3a66', rnd.random()))
        ctx.fill()
    ellipse(ctx, x, cy, 104 * s, 80 * s)
    setc(ctx, '#33284e')
    ctx.fill()
    for k in range(3):                       # wisps trailing down to Tiger's back
        ctx.move_to(x + (k - 1) * 34 * s, cy + 60 * s)
        ctx.curve_to(x + (k - 1) * 40 * s + math.sin(t * 2 + k) * 10 * s, cy + 84 * s, x + (k - 1) * 14 * s, cy + 92 * s,
                     x + (k - 1) * 10 * s, y + 6 * s)
        setc(ctx, '#33284e')
        ctx.set_line_width(20 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    A.draw_head(ctx, A.KAALU, x, cy + 4 * s, s * 0.74, 0.62, (-0.3, 0.6), 0.25 + 0.25 * abs(math.sin(t * 5)) * words,
                tilt=0.08 * math.sin(t * 1.4), mood='alert', brows=-0.9, smile=0.9)
    if words > 0.05:                         # old words, circling
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(7):
            an = t * 1.5 + k * 0.898
            px, py = x + math.cos(an) * 140 * s, cy + math.sin(an) * 62 * s - 6 * s
            front = math.sin(an) > 0
            ln = (18 + 10 * (k % 3)) * s
            ctx.move_to(px - ln, py)
            ctx.curve_to(px - ln / 3, py - 9 * s, px + ln / 3, py + 9 * s, px + ln, py)
            setc(ctx, (0.93, 0.86, 1.0, (0.9 if front else 0.35) * words))
            ctx.set_line_width(5 * s)
            ctx.stroke()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(0.9 * a)


def release(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """The burden coming apart into petals and light. k = 0..1."""
    if k <= 0.001 or k >= 0.999:
        return
    rnd = random.Random(6)
    glow(ctx, x, y - 60 * s - k * 260 * s, (150 + 240 * k) * s, (1, 0.98, 0.86), 0.42 * math.sin(k * math.pi))
    for i in range(34):
        an = rnd.uniform(0, 6.283)
        d = rnd.uniform(40, 330) * s * (k ** 0.7)
        px = x + math.cos(an) * d * 1.1 + math.sin(t * 1.2 + i) * 14 * s
        py = y - 80 * s + math.sin(an) * d * 0.6 - k * rnd.uniform(160, 520) * s
        r = rnd.uniform(7, 13) * s
        al = math.sin(min(k * 1.15, 1) * math.pi) ** 0.7
        if i % 3 == 0:
            flower(ctx, px, py, r * 1.1 * (0.4 + k), t, al * 0.8, i)
        else:
            ctx.save()
            ctx.translate(px, py)
            ctx.rotate(t * 1.3 + i)
            ellipse(ctx, 0, 0, r, r * 0.5)
            setc(ctx, (1, 1, 0.95, 0.9 * al))
            ctx.fill()
            ctx.restore()


def fume(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Little puffs of steam and an anger mark over an angry head."""
    if a <= 0.01:
        return
    for k in range(3):
        f = (t * 0.9 + k / 3) % 1.0
        px, py = x + (k - 1) * 30 * s + math.sin(f * 5 + k) * 8 * s, y - f * 86 * s
        ellipse(ctx, px, py, (10 + 14 * f) * s, (8 + 11 * f) * s)
        setc(ctx, (1, 0.96, 0.9, 0.75 * a * (1 - f)))
        ctx.fill()
    p = 1 + 0.14 * math.sin(t * 9)
    ctx.save()
    ctx.translate(x + 62 * s, y + 8 * s)
    ctx.scale(p * s, p * s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for q in range(4):
        ctx.save()
        ctx.rotate(q * 1.5708)
        ctx.move_to(7, 20)
        ctx.curve_to(7, 10, 10, 7, 20, 7)
        setc(ctx, (1.0, 0.36, 0.30, a))
        ctx.set_line_width(6)
        ctx.stroke()
        ctx.restore()
    ctx.restore()


def dizzy(ctx, x, y, s=1.0, t=0.0, a=1.0):
    for k in range(3):
        an = t * 3.2 + k * 2.094
        px, py = x + math.cos(an) * 62 * s, y + math.sin(an) * 17 * s
        r = (13 + 4 * math.sin(an)) * s
        ctx.move_to(px, py - r)
        for j in range(1, 10):
            rr = r if j % 2 == 0 else r * 0.45
            ctx.line_to(px + math.sin(j * 0.6283) * rr, py - math.cos(j * 0.6283) * rr)
        ctx.close_path()
        setc(ctx, (1, 0.86, 0.35, a * (0.95 if math.sin(an) > 0 else 0.5)))
        ctx.fill()


def zzz(ctx, x, y, s=1.0, t=0.0, a=1.0):
    for k in range(3):
        f = (t * 0.33 + k / 3) % 1.0
        label(ctx, 'z', x + f * 46 * s + math.sin(f * 6) * 6 * s, y - f * 92 * s, (20 + 26 * f) * s, (0.90, 0.92, 1.0),
              'Kalam', a * math.sin(f * math.pi))


# ------------------------------------------------------------------ street set (side-on strip of night shops)
KINDS = ['house', 'chemist', 'house', 'house', 'house', 'house', 'bakery', 'jasmine', 'house', 'house', 'house',
         'house', 'house', 'tailor', 'chai', 'sweets', 'cinema', 'neem', 'house', 'house', 'house']
UNITS, LM = [], {}
_x = -720
for _i, _k in enumerate(KINDS):
    _w = {'cinema': 640, 'chemist': 600}.get(_k, 520)
    UNITS.append((_i, _x, _w, _k))
    LM.setdefault(_k, _x)
    _x += _w
WALLC = ['#4d4670', '#3f5578', '#614a66', '#3c5a66', '#5a5274', '#48507c']


def shutter(ctx, x, y, w, h, col='#68718a'):
    ctx.rectangle(x, y, w, h)
    ctx.set_source(lin_grad(0, y, 0, y + h, [(0, mix(col, '#0a0f2a', 0.1)), (1, mix(col, '#0a0f2a', 0.4))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    for k in range(1, int(h / 20)):
        ctx.move_to(x + 4, y + k * 20)
        ctx.line_to(x + w - 4, y + k * 20)
        setc(ctx, (0.08, 0.08, 0.2, 0.42))
        ctx.set_line_width(2.5)
        ctx.stroke()
    ctx.rectangle(x + w / 2 - 16, y + h - 26, 32, 16)
    fill_stroke(ctx, '#c9a23a', 2.5)


def board(ctx, x, y, w, h, col, txt, tcol='#fff3d6', size=58):
    ctx.rectangle(x, y, w, h)
    fill_stroke(ctx, col, 4)
    ctx.rectangle(x + 9, y + 9, w - 18, h - 18)
    setc(ctx, (1, 1, 1, 0.22))
    ctx.set_line_width(2.5)
    ctx.stroke()
    label(ctx, txt, x + w / 2, y + h / 2 + 2, size, tcol)


def lit_window(ctx, x, y, w, h, t, on=True, col=(1, 0.80, 0.42)):
    if on:
        glow(ctx, x + w / 2, y + h / 2, w * 1.9, col, 0.30)
    ctx.rectangle(x, y, w, h)
    if on:
        ctx.set_source(lin_grad(0, y, 0, y + h, [(0, col + (1,)), (1, (col[0], col[1] * 0.8, col[2] * 0.7, 1))]))
    else:
        setc(ctx, '#1b2148')
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.move_to(x + w / 2, y); ctx.line_to(x + w / 2, y + h)
    ctx.move_to(x, y + h * 0.45); ctx.line_to(x + w, y + h * 0.45)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.rectangle(x - 8, y + h, w + 16, 12)
    fill_stroke(ctx, '#8a86a8', 3)


def tree(ctx, x, y, s, t, seed=1):
    rnd = random.Random(seed)
    ctx.move_to(x - 36 * s, y)
    ctx.curve_to(x - 20 * s, y - 200 * s, x - 44 * s, y - 330 * s, x - 90 * s, y - 470 * s)
    ctx.line_to(x - 40 * s, y - 480 * s)
    ctx.curve_to(x - 10 * s, y - 400 * s, x + 6 * s, y - 400 * s, x + 50 * s, y - 520 * s)
    ctx.line_to(x + 92 * s, y - 500 * s)
    ctx.curve_to(x + 36 * s, y - 350 * s, x + 30 * s, y - 180 * s, x + 44 * s, y)
    ctx.close_path()
    fill_stroke(ctx, '#3a2c38', 4)
    for k in range(46):
        an, d = rnd.uniform(0, 6.283), rnd.random() ** 0.6
        px = x + math.cos(an) * d * 330 * s + math.sin(t * 0.7 + k) * 4
        py = y - 640 * s + math.sin(an) * d * 210 * s
        r = rnd.uniform(60, 110) * s
        ellipse(ctx, px, py, r, r * 0.74)
        setc(ctx, mix('#1c3f3a', '#2f6650', rnd.random() * (0.4 + 0.6 * (1 - d))))
        ctx.fill()
    for k in range(130):                     # feathery neem leaves catching the lamp
        an, d = rnd.uniform(0, 6.283), rnd.random() ** 0.5
        px = x + math.cos(an) * d * 360 * s + math.sin(t * 0.7 + k) * 5
        py = y - 640 * s + math.sin(an) * d * 240 * s
        ctx.move_to(px - 22 * s, py)
        ctx.curve_to(px - 6 * s, py - 12 * s, px + 8 * s, py - 10 * s, px + 24 * s, py + 5 * s)
        setc(ctx, (0.55, 0.80, 0.56, rnd.uniform(0.2, 0.65)))
        ctx.set_line_width(3.2 * s)
        ctx.stroke()
    ellipse(ctx, x, y + 4, 180 * s, 30 * s)          # round platform at the foot
    fill_stroke(ctx, '#77718f', 4)
    ctx.rectangle(x - 180 * s, y + 4, 360 * s, 34 * s)
    fill_stroke(ctx, '#5a5574', 4)


def facade(ctx, i, x0, w, kind, t):
    rnd = random.Random(i * 7 + 3)
    col = WALLC[i % 6]
    h = {'cinema': 740, 'jasmine': 0, 'neem': 0}.get(kind, rnd.uniform(500, 640))
    top = GY - h
    if h:
        ctx.rectangle(x0, top, w, h)
        ctx.set_source(lin_grad(0, top, 0, GY, [(0, mix(col, '#0a0f2a', 0.30)), (1, mix(col, '#0a0f2a', 0.08))]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(4)
        ctx.stroke()
        ctx.rectangle(x0 - 8, top - 20, w + 16, 24)
        fill_stroke(ctx, mix(col, '#ffffff', 0.14), 3.5)
        for k in range(5):                    # damp streaks
            sx = x0 + rnd.uniform(20, w - 20)
            ctx.move_to(sx, top + 6)
            ctx.line_to(sx + rnd.uniform(-6, 6), top + rnd.uniform(60, 190))
            setc(ctx, (0.04, 0.05, 0.16, 0.20))
            ctx.set_line_width(rnd.uniform(8, 22))
            ctx.stroke()
    if kind == 'house':
        dx = x0 + (50 if rnd.random() < 0.5 else w - 210)
        ctx.rectangle(dx, GY - 290, 160, 290)
        fill_stroke(ctx, mix(rnd.choice(['#7a4a3a', '#2f6a66', '#49558a', '#6a5a2c']), '#0a0f2a', 0.35), 4)
        ctx.move_to(dx + 80, GY - 290); ctx.line_to(dx + 80, GY)
        setc(ctx, LINE); ctx.set_line_width(3); ctx.stroke()
        for q in (-1, 1):
            ellipse(ctx, dx + 80 + q * 14, GY - 140, 5, 5)
            setc(ctx, '#d8b04a'); ctx.fill()
        ctx.rectangle(dx - 14, GY - 16, 188, 16)
        fill_stroke(ctx, '#77718f', 3)
        wx = x0 + (w - 200 if dx < x0 + w / 2 else 60)
        lit = rnd.random() < 0.45
        lit_window(ctx, wx, GY - 270, 140, 150, t, lit)
        if h > 560:
            for q in range(2):
                lit_window(ctx, x0 + 70 + q * (w - 280), top + 60, 120, 120, t, rnd.random() < 0.3)
        if rnd.random() < 0.6:                # pots by the door
            for q in range(2):
                px = dx + 190 + q * 62 if dx < x0 + w / 2 else dx - 60 - q * 62
                poly(ctx, [(px - 22, GY - 44), (px + 22, GY - 44), (px + 15, GY), (px - 15, GY)])
                fill_stroke(ctx, '#8f4f38', 3)
                for a in (-0.7, -0.2, 0.3, 0.8):
                    ctx.save()
                    ctx.translate(px, GY - 44)
                    ctx.rotate(a)
                    ellipse(ctx, 0, -34, 9, 34)
                    setc(ctx, mix('#2f6b45', '#1d4a36', rnd.random()))
                    ctx.fill()
                    ctx.restore()
    elif kind in ('chemist', 'tailor', 'sweets', 'bakery'):
        name, bc, tc = {'chemist': ('CHEMIST', '#e9efe6', '#1f7a4a'), 'tailor': ('TAILOR', '#7a2f3f', '#ffe6b8'),
                        'sweets': ('SWEETS', '#c9622a', '#fff0c8'), 'bakery': ('BAKERY', '#5a3a2a', '#ffd9a0')}[kind]
        board(ctx, x0 + 34, GY - 440, w - 68, 96, bc, name, tc)
        if kind == 'bakery':
            lit_window(ctx, x0 + 60, GY - 310, 250, 210, t, True, (1, 0.74, 0.36))
            for q in range(3):                # loaves on the sill
                ellipse(ctx, x0 + 110 + q * 74, GY - 122, 30, 17)
                fill_stroke(ctx, '#c98a45', 3)
            shutter(ctx, x0 + 350, GY - 300, 130, 300, '#6a5a50')
            for q in range(4):                # the warm smell, drifting out
                f = (t * 0.16 + q / 4) % 1.0
                bx, by = x0 + 190 + q * 30 - f * 250, GY - 330 - f * 260
                ctx.move_to(bx, by)
                ctx.curve_to(bx - 30, by - 30, bx + 24, by - 62, bx - 14, by - 100)
                setc(ctx, (1, 0.86, 0.62, 0.5 * math.sin(f * math.pi)))
                ctx.set_line_width(7)
                ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.stroke()
        else:
            shutter(ctx, x0 + 46, GY - 320, w - 92, 320)
        if kind == 'chemist':
            cx, cy = x0 + w - 6, GY - 520
            fl = 0.85 + 0.15 * math.sin(t * 19) * math.sin(t * 5.3)
            glow(ctx, cx, cy, 190, (0.35, 1.0, 0.6), 0.34 * fl)
            ctx.rectangle(cx - 48, cy - 48, 96, 96)
            fill_stroke(ctx, '#f2f7ee', 4)
            ctx.rectangle(cx - 12, cy - 36, 24, 72)
            ctx.rectangle(cx - 36, cy - 12, 72, 24)
            setc(ctx, (0.12, 0.72 * fl + 0.1, 0.38, 1))
            ctx.fill()
        if kind == 'tailor':                  # scissors painted on the shutter
            cx, cy = x0 + w / 2, GY - 175
            for q in (-1, 1):
                ctx.move_to(cx - 80, cy + q * 34)
                ctx.line_to(cx + 96, cy - q * 22)
                setc(ctx, (0.92, 0.90, 0.82, 0.8))
                ctx.set_line_width(9)
                ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.stroke()
                ellipse(ctx, cx - 104, cy + q * 44, 26, 18)
                setc(ctx, (0.85, 0.35, 0.32, 0.9))
                ctx.set_line_width(8)
                ctx.stroke()
        if kind == 'sweets':                  # striped awning
            for q in range(8):
                x1 = x0 + 30 + q * (w - 60) / 8
                poly(ctx, [(x1, GY - 344), (x1 + (w - 60) / 8, GY - 344), (x1 + (w - 60) / 8 + 10, GY - 286), (x1 - 10 + 10, GY - 286)])
                fill_stroke(ctx, '#d9862f' if q % 2 == 0 else '#f1e3c2', 3)
    elif kind == 'chai':
        lit_window(ctx, x0 + 60, top + 70, 120, 130, t, False)
        tea_stall(ctx, x0 + w / 2 + 10, GY + 62, 1.0, t)
    elif kind == 'cinema':
        ctx.rectangle(x0 + 50, top + 46, w - 100, 150)
        fill_stroke(ctx, '#7a2646', 4)
        label(ctx, 'CINEMA', x0 + w / 2, top + 122, 104, '#ffd870')
        for q in range(22):                   # chasing bulbs
            on = (q + int(t * 5)) % 3 == 0
            for yy in (top + 46, top + 196):
                bx = x0 + 60 + q * (w - 120) / 21
                if on:
                    glow(ctx, bx, yy, 30, (1, 0.85, 0.45), 0.6)
                ellipse(ctx, bx, yy, 8, 8)
                setc(ctx, '#ffe9a8' if on else '#8a6a3a')
                ctx.fill()
        for q in range(2):                    # posters
            px = x0 + 70 + q * 190
            ctx.rectangle(px, GY - 420, 150, 220)
            fill_stroke(ctx, ['#3a5f8f', '#8f5a3a'][q], 4)
            ellipse(ctx, px + 75, GY - 340, 34, 40)
            setc(ctx, (1, 0.86, 0.66, 0.75)); ctx.fill()
            ctx.rectangle(px + 22, GY - 262, 106, 16)
            setc(ctx, (1, 0.93, 0.7, 0.7)); ctx.fill()
        ctx.rectangle(x0 + w - 200, GY - 330, 150, 330)
        fill_stroke(ctx, '#2a2038', 4)
        ctx.rectangle(x0 + 30, GY - 160, w - 250, 14)
        fill_stroke(ctx, '#c9a23a', 3)
    elif kind == 'jasmine':
        for q, sd in ((0.25, 3), (0.8, 8)):   # dark garden trees behind the wall
            for k in range(8):
                rr = random.Random(sd * 10 + k)
                ellipse(ctx, x0 + w * q + rr.uniform(-110, 110), GY - 430 + rr.uniform(-90, 90), rr.uniform(70, 120), rr.uniform(60, 90))
                setc(ctx, mix('#16303a', '#234a48', rr.random()))
                ctx.fill()
        ctx.rectangle(x0, GY - 330, w, 330)
        ctx.set_source(lin_grad(0, GY - 330, 0, GY, [(0, '#6d6790'), (1, '#4a4670')]))
        ctx.fill_preserve()
        setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
        for k in range(1, 6):
            ctx.move_to(x0, GY - 330 + k * 55); ctx.line_to(x0 + w, GY - 330 + k * 55)
            setc(ctx, (0.1, 0.1, 0.25, 0.25)); ctx.set_line_width(2.5); ctx.stroke()
        ctx.rectangle(x0 - 6, GY - 352, w + 12, 26)
        fill_stroke(ctx, '#8a86a8', 3.5)
        jasmine(ctx, x0 + 40, GY - 352, 1.0, t, 0.55, w=440, drop=250, seed=11)
    elif kind == 'neem':
        ctx.rectangle(x0, GY - 240, w, 240)
        fill_stroke(ctx, '#4f4a72', 4)
        ctx.rectangle(x0 - 6, GY - 262, w + 12, 24)
        fill_stroke(ctx, '#77718f', 3.5)
        tree(ctx, x0 + w / 2, GY + 44, 1.0, t)


def lamp_post(ctx, x, t, base=GY + 28, hgt=640, face=1):
    fl = 0.9 + 0.1 * math.sin(t * 23 + x) * math.sin(t * 7 + x * 0.3)
    hx, hy = x + face * 96, base - hgt + 14
    poly(ctx, [(hx - 34, hy + 12), (hx + 34, hy + 12), (hx + 250, base + 150), (hx - 250, base + 150)])
    ctx.set_source(lin_grad(0, hy, 0, base + 150, [(0, (1, 0.84, 0.5, 0.20 * fl)), (1, (1, 0.84, 0.5, 0.03))]))
    ctx.fill()
    pool(ctx, hx, base + 96, 270, 62, 0.30 * fl)
    ctx.rectangle(x - 7, base - hgt, 14, hgt)
    fill_stroke(ctx, '#2c2c3c', 3)
    ctx.rectangle(x - 13, base - 60, 26, 60)
    fill_stroke(ctx, '#3a3a4c', 3)
    ctx.move_to(x, base - hgt + 6)
    ctx.curve_to(x + face * 30, base - hgt - 22, x + face * 70, base - hgt - 16, hx, hy - 8)
    setc(ctx, '#2c2c3c'); ctx.set_line_width(9); ctx.stroke()
    poly(ctx, [(hx - 36, hy + 12), (hx + 36, hy + 12), (hx + 22, hy - 12), (hx - 22, hy - 12)])
    fill_stroke(ctx, '#3a3a4c', 3)
    glow(ctx, hx, hy + 14, 150, (1, 0.88, 0.55), 0.85 * fl)
    ellipse(ctx, hx, hy + 14, 24, 9)
    setc(ctx, (1, 0.97, 0.82, fl)); ctx.fill()


def street(ctx, x, y, sc, t=0.0, moon_w=None, moon_at=(0.74, 0.115)):
    x0, y0, x1, y1 = view(ctx)
    night_sky(ctx, t, moon_at, moon_w)
    skyline(ctx, GY)
    for i, ux, w, kind in UNITS:
        if ux + w + 420 > x0 and ux - 420 < x1:
            facade(ctx, i, ux, w, kind, t)
    ctx.rectangle(x0 - 5, GY, x1 - x0 + 10, 210)            # footpath
    ctx.set_source(lin_grad(0, GY, 0, GY + 210, [(0, '#55527a'), (1, '#3f3d62')]))
    ctx.fill()
    for k in range(int(x0 // 150) - 1, int(x1 // 150) + 2):
        ctx.move_to(k * 150, GY); ctx.line_to(k * 150 - 26, GY + 210)
        setc(ctx, (0.1, 0.1, 0.26, 0.38)); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(x0 - 5, GY + 92); ctx.line_to(x1 + 5, GY + 92)
    ctx.stroke()
    ctx.move_to(x0 - 5, GY); ctx.line_to(x1 + 5, GY)
    setc(ctx, LINE); ctx.set_line_width(4); ctx.stroke()
    for k in range(int(x0 // 90) - 1, int(x1 // 90) + 2):   # kerb
        ctx.rectangle(k * 90, GY + 210, 90, 30)
        setc(ctx, '#8d8aa6' if k % 2 else '#26263e'); ctx.fill()
    ctx.rectangle(x0 - 5, GY + 240, x1 - x0 + 10, max(y1 - GY - 235, 10))   # road
    ctx.set_source(lin_grad(0, GY + 240, 0, GY + 800, [(0, '#23233e'), (1, '#12122a')]))
    ctx.fill()
    for k in range(int(x0 // 300) - 1, int(x1 // 300) + 2):
        ctx.rectangle(k * 300, GY + 420, 150, 14)
        setc(ctx, (0.85, 0.82, 0.68, 0.35)); ctx.fill()
    for k in range(int((x0 - 400) // 780), int((x1 + 400) // 780) + 1):
        lamp_post(ctx, k * 780 + 330, t)


# ------------------------------------------------------------------ the big road, seen from the near footpath
GATE = (700, 860)            # x range of the opening to Kaalu's lane
FARY = 1090                  # foot of the far wall


def far_wall(ctx, xa, xb):
    ctx.rectangle(xa, 860, xb - xa, FARY - 860)
    ctx.set_source(lin_grad(0, 860, 0, FARY, [(0, '#5d5884'), (1, '#454168')]))
    ctx.fill()
    for k in range(1, 5):
        ctx.move_to(xa, 860 + k * 46); ctx.line_to(xb, 860 + k * 46)
        setc(ctx, (0.1, 0.1, 0.25, 0.22)); ctx.set_line_width(2); ctx.stroke()
    ctx.rectangle(xa, 846, xb - xa, 18)
    fill_stroke(ctx, '#8581a6', 3)
    ctx.move_to(xa, FARY); ctx.line_to(xb, FARY)
    setc(ctx, LINE); ctx.set_line_width(3.5); ctx.stroke()


def pillar(ctx, x, t, lamp=True):
    ctx.rectangle(x - 13, 818, 26, FARY - 818)
    fill_stroke(ctx, '#7a7598', 3)
    ctx.rectangle(x - 19, 806, 38, 14)
    fill_stroke(ctx, '#9692b4', 3)
    if lamp:
        glow(ctx, x, 786, 150, (1, 0.86, 0.55), 0.7)
        ellipse(ctx, x, 788, 15, 17)
        fill_stroke(ctx, '#fff0c4', 2.5)


def gate_front(ctx, x=0, y=0, s=1.0, t=0.0):
    """Wall and pillar to the right of the opening, drawn in front so a cat can walk in behind it."""
    far_wall(ctx, GATE[1], 1500)
    jasmine(ctx, 905, 850, 0.55, t, 0.3, w=330, drop=210, seed=4)
    pillar(ctx, GATE[1] + 4, t)


def truck(ctx, x, y, s=1.0, t=0.0, face=1, col='#d9622b', cab='#2f6fb2'):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(face * s, s)
    poly(ctx, [(300, -150), (1050, -260), (1050, 30), (300, -92)])       # headlight beam
    ctx.set_source(lin_grad(300, 0, 1050, 0, [(0, (1, 0.93, 0.7, 0.42)), (1, (1, 0.93, 0.7, 0))]))
    ctx.fill()
    for k in range(5):                                                    # speed lines
        yy = -330 + k * 62
        ctx.move_to(-340, yy); ctx.line_to(-520 - 60 * (k % 2), yy)
        setc(ctx, (0.85, 0.88, 1, 0.22)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.rectangle(-320, -96, 640, 30)
    fill_stroke(ctx, '#1a1a26', 4)
    ctx.rectangle(-320, -400, 400, 306)                                   # painted cargo box
    ctx.set_source(lin_grad(0, -400, 0, -94, [(0, mix(col, '#ffffff', 0.12)), (1, mix(col, '#1a1030', 0.35))]))
    ctx.fill_preserve()
    setc(ctx, LINE); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(-320, -400, 400, 44)
    fill_stroke(ctx, '#e9c03a', 4)
    ctx.rectangle(-320, -150, 400, 30)
    fill_stroke(ctx, '#2f8f7a', 4)
    for k in range(5):
        cx = -280 + k * 80
        poly(ctx, [(cx, -252), (cx + 30, -292), (cx + 60, -252), (cx + 30, -212)])
        fill_stroke(ctx, ['#f2e2b0', '#3f8fd0', '#e04a5a'][k % 3], 3)
        ellipse(ctx, cx + 30, -252, 9, 9)
        setc(ctx, '#e9c03a'); ctx.fill()
    for k in range(10):
        ellipse(ctx, -302 + k * 40, -378, 8, 8)
        setc(ctx, ['#e04a5a', '#2f8f7a'][k % 2]); ctx.fill()
    poly(ctx, [(96, -372), (236, -372), (300, -268), (312, -94), (96, -94)])   # cab
    fill_stroke(ctx, cab, 5)
    poly(ctx, [(150, -350), (228, -350), (280, -262), (150, -262)])
    fill_stroke(ctx, (0.75, 0.9, 1.0, 0.75), 4)
    ctx.rectangle(96, -402, 150, 30)
    fill_stroke(ctx, '#e04a5a', 4)
    for k in range(5):                                                    # tassels
        ctx.move_to(108 + k * 30, -372); ctx.line_to(108 + k * 30 + math.sin(t * 9 + k) * 5 - 8, -340)
        setc(ctx, '#e9c03a'); ctx.set_line_width(5); ctx.stroke()
    for wx in (-232, -130, 214):
        ellipse(ctx, wx, -62, 66, 66)
        fill_stroke(ctx, '#15151e', 5)
        ellipse(ctx, wx, -62, 30, 30)
        fill_stroke(ctx, '#8d8d9a', 4)
        for q in range(4):
            an = t * 16 + q * 0.785
            ctx.move_to(wx - math.cos(an) * 28, -62 - math.sin(an) * 28)
            ctx.line_to(wx + math.cos(an) * 28, -62 + math.sin(an) * 28)
            setc(ctx, '#4a4a58'); ctx.set_line_width(4); ctx.stroke()
    glow(ctx, 312, -128, 120, (1, 0.95, 0.7), 0.95)
    ellipse(ctx, 308, -128, 13, 20)
    setc(ctx, '#fff6cf'); ctx.fill()
    glow(ctx, -322, -120, 60, (1, 0.25, 0.2), 0.8)
    ctx.restore()


def bigroad(ctx, x, y, sc, t=0.0, lane_glow=0.5):
    x0, y0, x1, y1 = view(ctx)
    night_sky(ctx, t, moon_at=None, moon_w=(250, 520), moon_r=58)
    skyline(ctx, FARY - 200, par=0.0, hmin=260, hmax=520, seed=5)
    for k in range(9):                                    # trees behind the wall
        rr = random.Random(k)
        ellipse(ctx, 60 + k * 150 + rr.uniform(-30, 30), 850 + rr.uniform(-40, 10), rr.uniform(80, 120), rr.uniform(60, 90))
        setc(ctx, mix('#15303a', '#22484a', rr.random())); ctx.fill()
    far_wall(ctx, -400, GATE[0])
    ctx.rectangle(GATE[0], 872, GATE[1] - GATE[0], FARY - 872)          # the lane, glimpsed through the gate
    ctx.set_source(lin_grad(0, 872, 0, FARY, [(0, '#0c1030'), (1, '#262a55')]))
    ctx.fill()
    poly(ctx, [(GATE[0] + 10, FARY), (GATE[1] - 10, FARY), (GATE[0] + 100, 990), (GATE[0] + 62, 990)])
    setc(ctx, (0.45, 0.45, 0.68, 0.5)); ctx.fill()
    glow(ctx, GATE[0] + 52, 950, 70, (1, 0.8, 0.45), 0.5 * lane_glow)
    ctx.rectangle(GATE[0] + 40, 934, 24, 30)
    setc(ctx, (1, 0.84, 0.5, 0.9)); ctx.fill()
    for k in range(5):                                    # iron gate leaf, swung open
        bx = GATE[0] + 6 + k * 7
        ctx.move_to(bx, 880 + k * 3); ctx.line_to(bx, FARY - k * 2)
        setc(ctx, '#14142a'); ctx.set_line_width(3); ctx.stroke()
    pillar(ctx, GATE[0] - 4, t, lamp=False)
    gate_front(ctx, t=t)
    jasmine(ctx, 380, 850, 0.55, t, 0.3, w=300, drop=190, seed=14)
    ctx.rectangle(x0 - 5, FARY, x1 - x0 + 10, 62)                        # far footpath
    ctx.set_source(lin_grad(0, FARY, 0, FARY + 62, [(0, '#5a5780'), (1, '#44426a')]))
    ctx.fill()
    ctx.rectangle(x0 - 5, FARY + 54, x1 - x0 + 10, 12)
    setc(ctx, '#77749a'); ctx.fill()
    ctx.rectangle(x0 - 5, FARY + 66, x1 - x0 + 10, 560)                  # road
    ctx.set_source(lin_grad(0, FARY + 66, 0, 1716, [(0, '#2c2c4c'), (1, '#1c1c36')]))
    ctx.fill()
    for k in range(9):                                    # zebra crossing, slanting to the gate
        f = k / 9
        ya, yb = lerp(1690, 1172, f), lerp(1690, 1172, f + 0.062)
        xa, xb = lerp(250, 660, f), lerp(600, 900, f)
        xa2, xb2 = lerp(250, 660, f + 0.062), lerp(600, 900, f + 0.062)
        poly(ctx, [(xa, ya), (xb, ya), (xb2, yb), (xa2, yb)])
        setc(ctx, (0.9, 0.9, 0.86, 0.34)); ctx.fill()
    for k in range(int(x0 // 240) - 1, int(x1 // 240) + 2):
        if not (300 < k * 240 + 60 < 820):
            ctx.rectangle(k * 240, 1424, 130, 13)
            setc(ctx, (0.9, 0.86, 0.6, 0.5)); ctx.fill()
    rnd = random.Random(3)
    for k in range(60):                                    # worn tarmac
        px, py = rnd.uniform(-300, 1400), rnd.uniform(1170, 1690)
        ellipse(ctx, px, py, rnd.uniform(20, 70), rnd.uniform(3, 8))
        setc(ctx, (0.6, 0.62, 0.85, 0.05)); ctx.fill()
    lamp_post(ctx, 520, t, base=FARY + 30, hgt=470, face=-1)
    lamp_post(ctx, 1010, t, base=FARY + 30, hgt=470, face=-1)
    for k in range(int(x0 // 100) - 1, int(x1 // 100) + 2):              # near kerb
        ctx.rectangle(k * 100, 1700, 100, 34)
        setc(ctx, '#9895b2' if k % 2 else '#2a2a44'); ctx.fill()
    ctx.rectangle(x0 - 5, 1734, x1 - x0 + 10, max(y1 - 1730, 10))        # near footpath
    ctx.set_source(lin_grad(0, 1734, 0, 2300, [(0, '#55527a'), (1, '#35335a')]))
    ctx.fill()
    for k in range(int(x0 // 190) - 1, int(x1 // 190) + 3):
        ctx.move_to(k * 190, 1734); ctx.line_to(k * 190 - 90, 2300)
        setc(ctx, (0.1, 0.1, 0.26, 0.35)); ctx.set_line_width(3.5); ctx.stroke()
    ctx.move_to(x0, 1900); ctx.line_to(x1, 1900); ctx.stroke()
    pool(ctx, 330, 1850, 420, 110, 0.26)                    # pool of light where the cats wait


def nightwash(ctx, x, y, s=1.0, t=0.0, a=0.5):
    """Cool the stock alley down to moonlight, with a soft pool of light around the drum."""
    x0, y0, x1, y1 = view(ctx)
    ctx.rectangle(x0 - 5, y0 - 5, x1 - x0 + 10, y1 - y0 + 10)
    setc(ctx, (0.05, 0.07, 0.27, a))
    ctx.fill()
    glow(ctx, 330, 1500, 620, (0.62, 0.72, 1.0), 0.20)


def big_drum(ctx, x, y, s=1.0, t=0.0):
    ellipse(ctx, x + 20, y - 6, 150 * s, 26 * s)
    setc(ctx, (0.03, 0.03, 0.10, 0.45)); ctx.fill()
    drum(ctx, x, y, s)


PROPS.update(nightwash=nightwash, street=street, bigroad=bigroad, gatefront=gate_front, truck=truck, burden=burden, release=release,
             fume=fume, dizzy=dizzy, zzz=zzz, jasmine=jasmine, petals=petals, bigdrum=big_drum)

# the stock blue drum is only wanted in the flashback; everywhere else this episode places its own
STOCK_FG = {'flash'}
_fg_orig = E.foreground


def _foreground(ctx, tg):
    if EP.shot_at(tg).name in STOCK_FG:
        _fg_orig(ctx, tg)


E.foreground = _foreground

# ------------------------------------------------------------------ path-driven actor
_dh = A.draw_head


class Wk(Actor):
    """Actor on a path. Walks with leg phase tied to distance (no skating); posef can switch to sit/curl.
    Extra looks while walking: brows, smile, mood, mouth, limp, face."""

    def __init__(self, char, path, scale=CS, face=1, show=None, posef=None, limp=0.0, **kw):
        super().__init__(char, 'walk', scale=scale, **kw)
        self.path, self.face, self.show, self.posef, self.limp = path, face, show, posef, limp

    def draw(self, ctx, tl, tg, d, ep):
        if self.show and not (self.show[0] <= tl < self.show[1]):
            return
        x, y = self.path(tl, d)
        pose = self.posef(tl, d) if self.posef else 'walk'
        if pose != 'walk':
            self.at, self.pose, self.to = (x, y), pose, None
            return super().draw(ctx, tl, tg, d, ep)
        kw = {k: V(v, tl, d) for k, v in self.kw.items()}
        P = CAST[self.char]['pal']
        s = V(self.scale, tl, d) * CAST[self.char]['size']
        face = V(self.face, tl, d)
        ph = (x + 1.5 * y) * 0.044 / max(s, 0.05) * kw.pop('stride', 1.0)
        eye = kw.pop('eye', 1.0) * E.blink(tg, sum(map(ord, self.char)) % 7 * 0.37)
        mouth = max(ep.mouth(self.char, tg), kw.pop('mouth', 0.0))
        extra = {k: kw.pop(k) for k in ('brows', 'smile', 'mood') if k in kw}
        kw.pop('look', None)
        look = kw.pop('wlook', None)
        limp = V(self.limp, tl, d)

        def dh(c, P_, hx, hy, s_, eye_open=1.0, look_=(0, 0), mouth_=0.0, **k):
            k.update(extra)
            return _dh(c, P_, hx, hy, s_, eye_open, look or look_, mouth_, **k)
        ctx.save()
        if limp:
            ctx.translate(x, y)
            ctx.rotate(limp * 0.07 * math.sin(ph))
            ctx.translate(-x, -y + limp * 5 * abs(math.sin(ph)))
        A.draw_head = dh
        try:
            A.cat_walk(ctx, P, x, y, s, tg, phase=ph, face=face, mouth=mouth, eye_open=eye, **E._only(A.cat_walk, kw))
        finally:
            A.draw_head = _dh
        ctx.restore()


LK = lambda a, b, t0, t1, dy=0.0: lambda tl, d: (lerp(a, b, smooth((tl - t0) / (t1 - t0))), dy)


def lin(x0, v, y=FY, t0=0.0, t1=1e9):
    return lambda tl, d: (x0 + v * (min(max(tl, t0), t1) - t0), y)


def seg(a, b, t0, t1):
    return lambda tl, d: (lerp(a[0], b[0], smooth((tl - t0) / (t1 - t0))), lerp(a[1], b[1], smooth((tl - t0) / (t1 - t0))))


def St(name, **kw):
    """A shot on the night street."""
    st = kw.pop('st', {})
    back = [('street', 0, 0, 1, st)] + list(kw.pop('props_back', []))
    kw.setdefault('tint', NT)
    return EP.shot(name, props=False, puddle_on=False, props_back=back, **kw)


def Rd(name, trucks=(), front=(), **kw):
    """A shot on the big road. trucks: (t0, lane) with lane 'far' (heading left) or 'near' (heading right)."""
    back = [('bigroad', 0, 0, 1)]
    sfx = list(kw.pop('sfx', []))
    for k, (t0, lane) in enumerate(trucks):
        if lane == 'far':
            it = ('truck', (lambda t0: lambda tl, d: 1750 - (tl - t0) * 1150)(t0), 1345, 0.6,
                  dict(face=-1, col=['#3f8f6a', '#c94a5a'][k % 2], cab='#d9a02b'))
        else:
            it = ('truck', (lambda t0: lambda tl, d: -700 + (tl - t0) * 1500)(t0), 1640, 0.95,
                  dict(face=1, col=['#d9622b', '#7a4ab0'][k % 2]))
        back.append(it)
        sfx += [(t0 + 0.9, 'truck')] + ([(t0 + 0.5, 'horn')] if k % 2 == 0 else [])
    kw.setdefault('tint', NT)
    return EP.shot(name, props=False, puddle_on=False, props_back=back + list(kw.pop('props_back', [])),
                   props_front=list(front), sfx=sfx, **kw)


def Al(name, jas=0.35, pet=0.0, **kw):
    """A shot in the home alley at night, with the big blue drum and the jasmine on the wall."""
    back = [('nightwash', 0, 0, 1), ('jasmine', 6, 742, 1.0, dict(gl=jas, w=400, drop=560, seed=5, dense=1.25)),
            ('bigdrum', DRUM[0], DRUM[1], DRUM[2])] + list(kw.pop('props_back', []))
    front = list(kw.pop('props_front', []))
    if pet is not None and pet != 0.0:
        front.append(('petals', -100, 500, 1.0, dict(a=pet)))
    kw.setdefault('tint', AT)
    return EP.shot(name, puddle_on=False, wet=0.35, props_back=back, props_front=front, **kw)

# ------------------------------------------------------------------ staging
# the painted streets are much wider than the alley, so their cameras are framed by hand (autoframe stops at the alley walls)
for _name in ('St', 'Rd'):
    def _hand(fn):
        def shot(name, **kw):
            sh = fn(name, **kw)
            sh.cam.by_hand = True
            return sh
        return shot
    globals()[_name] = _hand(globals()[_name])
CH = LM['chemist']                           # chemist's shop spans CH .. CH + 600
K_AT = (CH + 430, FY)                        # Kaalu, dazed, under the green cross
W_AT, T_AT = (CH + 190, FY + 6), (CH + 10, FY + 16)
TS = CS * CAST['tiger']['size']              # Tiger's real scale on the street


def t_back(fx, dx=-14, up=122):
    """Where the burden rests on walking Tiger, given Tiger's path."""
    return (lambda tl, d: fx(tl, d)[0] + dx), (lambda tl, d: fx(tl, d)[1] - up * CS)


def kaalu_dazed(**k):
    kw = dict(look=(-0.2, 0.5), eye=0.6, brows=-0.7, smile=-0.8, head_dy=10, tilt=lambda tl, d: 0.13 * math.sin(tl * 1.9),
              head_dx=lambda tl, d: 9 * math.sin(tl * 1.9 + 0.6))
    kw.update(k)
    return Actor('kaalu', 'sit', at=K_AT, scale=CS, **kw)


STARS = ('dizzy', K_AT[0], K_AT[1] - 330 * CS * 0.95, 0.9)
WS_ = lambda **k: Actor('whisker', 'sit', at=W_AT, scale=CS, tail_side=-1, **k)
TS_ = lambda **k: Actor('tiger', 'sit', at=T_AT, scale=CS, **k)
PAIR = lambda z0, z1: move((CH + 110, FY - 150, z0), (CH + 110, FY - 155, z1))
TC = lambda z0=2.2, z1=2.5: move((T_AT[0] + 10, FY - 120, z0), (T_AT[0] + 10, FY - 125, z1))

# ---- cold open: the corner
St('cold1', lines=['co1'], pre=0.6, post=0.3, music='calm', sfx=[(0.3, 'buzz'), (4.6, 'buzz')],
   cam=move((CH + 330, 1240, 0.98), (CH + 400, 1400, 1.45)), actors=[kaalu_dazed()], props_front=[STARS])
WALKIN = 1.9
St('cold2', lines=['co2', 'co3', 'co4'], pre=1.6, gap=0.3, post=0.4, sfx=[(0.2, 'footsteps')],
   cam=move((CH + 282, FY - 190, 1.25), (CH + 282, FY - 185, 1.36)),
   actors=[Wk('tiger', seg((CH - 420, FY + 16), T_AT, 0.0, WALKIN), posef=lambda tl, d: 'walk' if tl < WALKIN else 'sit', stride=0.9,
              look=lambda tl, d: (0.8, 0.1) if tl < 7.4 else (0.6, -0.4), brows=ease(-0.5, 0.9, 7.2, 8.0), smile=-0.8),
           Wk('whisker', seg((CH - 240, FY + 6), W_AT, 0.0, WALKIN), posef=lambda tl, d: 'walk' if tl < WALKIN else 'sit', eye=0.85, brows=-0.6,
              look=lambda tl, d: (0.8, 0.1) if tl < 5.6 else (-0.7, 0.2), smile=0.2),
           kaalu_dazed()], props_front=[STARS])
BK, JS = LM['bakery'], LM['jasmine']
TPC = lin(BK - 260, 70, FY + 16)
bxc, byc = t_back(TPC)
St('cliffhanger', lines=['co5'], pre=0.3, post=0.9, music='tension', sfx=[(0.5, 'footsteps'), (3.5, 'footsteps'), (6.5, 'footsteps')],
   cam=FnCam(lambda tl, d: (TPC(tl, d)[0] + 10, FY - 170, lerp(1.6, 2.0, smooth(tl / d)))),
   actors=[Wk('tiger', TPC, brows=0.8, smile=-1, head_down=0.3, tail_up=0.15, eye=0.8, stride=0.9)],
   props_front=[('burden', bxc, byc, ease(0.2, 0.6, 2, 8), dict(a=ease(0, 1, 2, 5), words=0.5))])
intro_slot(EP, puddle_on=False)
St('title', dur=4.2, music='intro', cam=move((CH + 330, 1180, 0.92), (CH + 330, 1300, 1.02)), actors=[kaalu_dazed()], props_front=[STARS])

# ---- a striped rat
St('dazed', lines=['n1'], pre=0.4, post=0.3, fade=True, music='sad', cam=move((K_AT[0], FY - 170, 1.6), (K_AT[0], FY - 190, 2.1)),
   actors=[kaalu_dazed()], props_front=[STARS])
Rd('road', dur=3.4, music='tension', trucks=[(0.1, 'far'), (1.1, 'near')], cam=move((560, 1240, 1.0), (600, 1300, 1.1)))
St('last_week', lines=['t1'], pre=0.4, post=0.4, fade=True, music='sad', cam=TC(2.0, 2.5),
   actors=[TS_(look=ease_look((0.7, -0.3), (0, 0.8), 5.4, 6.4), brows=ease(0.6, -0.9, 4.5, 6), smile=-1.3, eye=0.95, head_dx=shaky(0.9))])
St('horrible', lines=['w1', 't2', 'w2'], pre=0.3, gap=0.5, post=0.5, cam=PAIR(1.9, 2.1),
   actors=[WS_(look=(-0.7, 0.2), eye=0.85, brows=-0.7, smile=0.2, tilt=-0.06),
           TS_(look=lambda tl, d: (0.7, -0.3) if tl < 4.6 or tl > 7 else (0, 0.8), brows=-0.8, smile=-1, eye=0.95)])
K2 = seg((K_AT[0] + 30, FY), (K_AT[0] + 330, FY), 1.0, 7.5)

# ---- across the big road
NK, NW, NT_ = (470, 1792), (318, 1806), (180, 1815)       # Kaalu, Whisker, Tiger on the near footpath
FK, FW = (770, 1128), (650, 1138)                         # at the gate
NS, FS = 0.86, 0.44
CR = (6.0, 11.4)
ksc = lambda tl, d: lerp(NS, FS, smooth((tl - CR[0]) / (CR[1] - CR[0])))
Rd('cross', lines=['n2'], pre=0.4, post=1.6, fade=True, music='tension', trucks=[(0.6, 'near'), (2.6, 'far')],
   sfx=[(6.2, 'footsteps'), (8.0, 'footsteps'), (9.8, 'footsteps')],
   cam=FnCam(lambda tl, d: (lerp(430, 700, smooth((tl - 5.8) / 5.6)), lerp(1480, 1180, smooth((tl - 5.8) / 5.6)),
                            lerp(1.15, 1.75, smooth((tl - 5.8) / 5.6)))),
   actors=[Wk('kaalu', seg(NK, FK, *CR), scale=ksc, limp=1.0, eye=0.65, brows=-0.6, tail_up=0.15, head_down=0.2, look=(-0.4, 0.3),
              posef=lambda tl, d: 'sit' if tl < CR[0] else 'walk'),
           Wk('whisker', seg(NW, FW, *CR), scale=ksc, eye=0.8, smile=0.3, tail_up=0.8, look=(0.6, 0),
              posef=lambda tl, d: 'sit' if tl < CR[0] else 'walk'),
           Actor('tiger', 'sit', at=NT_, scale=NS, look=(0.7, -0.4), brows=0.6, smile=-1, eye=0.9)])


def k_in(tl, d):
    if tl < 2.2:
        k = smooth((tl - 0.7) / 1.5)
        return (lerp(FK[0], 800, k), lerp(FK[1], 1087, k))
    return (lerp(800, 1010, smooth((tl - 2.2) / 2.6)), 1087)


Rd('gate', lines=['n3'], pre=0.4, post=0.9, music='calm', cam=move((772, 1010, 2.25), (780, 1005, 2.45)),
   actors=[Wk('kaalu', k_in, scale=FS, limp=1.0, eye=0.65, tail_up=0.15, head_down=0.2),
           Actor('whisker', 'sit', at=FW, scale=FS, look=(0.8, -0.1), eye=0.8, smile=0.4, tail_side=-1)],
   front=[('gatefront', 0, 0, 1)])

# ---- the long walk home
V1 = 118.0
WP1 = lin(BK - 330, V1, FY + 6)
TP1 = lin(BK - 330 - 240, V1, FY + 16)
bx, by = t_back(TP1)
St('silent', lines=['n4'], pre=0.4, post=0.3, fade=True, music='none', sfx=[(0.5, 'footsteps'), (3.5, 'footsteps'), (6.5, 'footsteps')],
   st=dict(moon_w=(JS + 250, 690)),
   cam=FnCam(lambda tl, d: (WP1(tl, d)[0] - 75, lerp(1300, 1400, smooth(tl / d)), lerp(1.2, 1.5, smooth(tl / d)))),
   actors=[Wk('tiger', TP1, brows=ease(0.3, 1.0, 2, 8), smile=-1, head_down=0.22, tail_up=0.2, eye=0.8),
           Wk('whisker', WP1, eye=0.7, smile=0.3, tail_up=0.8)],
   props_front=[('burden', bx, by, ease(0.14, 0.42, 1.0, 8.5), dict(a=ease(0, 1, 0.8, 2.6), words=0.6))])
RCAM = lambda fx, z0, z1: FnCam(lambda tl, d: (fx(tl, d)[0] - 56, FY - 150, lerp(z0, z1, smooth(tl / d))))


def rant(name, x0, lines, b0, b1, z0, z1, **kw):
    wp, tp = lin(x0, 96, FY + 6), lin(x0 - 235, 96, FY + 16)
    ux, uy = t_back(tp)
    St(name, lines=lines, cam=RCAM(wp, z0, z1),
       actors=[Wk('tiger', tp, brows=1.0, mood='alert', tail_up=0.8, eye=0.95), Wk('whisker', wp, eye=0.7, brows=-0.3, smile=0.35, tail_up=0.8)],
       props_front=[('burden', ux, uy, ease(b0, b1), dict(words=1.0))], **kw)


rant('rant1', LM['house'] + 4500, ['t3'], 0.45, 0.48, 1.45, 1.6, pre=0.1, post=0.2, music='playful')
rant('rant2', LM['house'] + 5560, ['t4', 'w3'], 0.48, 0.54, 1.6, 1.5, pre=0.2, gap=0.5, post=0.5)
PX0, PX1 = LM['tailor'] + 60, LM['neem'] + 420
WP4 = lambda tl, d: (lerp(PX0, PX1, tl / d), FY + 6)
TP4 = lambda tl, d: (lerp(PX0, PX1, tl / d) - 235, FY + 16)
bx4, by4 = t_back(TP4)
St('past', lines=['n5'], pre=0.2, post=0.4, sfx=[(0.5, 'footsteps'), (3, 'footsteps'), (5.5, 'footsteps'), (8, 'footsteps')],
   cam=FnCam(lambda tl, d: (WP4(tl, d)[0] - 90, 1330, lerp(1.1, 1.2, tl / d))),
   actors=[Wk('tiger', TP4, brows=1.0, mood='alert', tail_up=0.8, eye=0.95, stride=0.62,
              mouth=lambda tl, d: 0.75 * abs(math.sin(tl * 8.3)) * (0.5 + 0.5 * math.sin(tl * 1.7) ** 2)),
           Wk('whisker', WP4, eye=0.7, smile=0.35, tail_up=0.8, stride=0.62)],
   props_front=[('burden', bx4, by4, ease(0.52, 0.62), dict(words=1.0))])

# ---- home: the old blue drum
DRUM = (400, 1975, 2.0)
LID = DRUM[1] - 210 * DRUM[2]
WL = (318, LID + 8)                          # Whisker on the lid
TL_ = (512, LID + 8)                         # Tiger on the lid
WSC, TSC = 0.66, 0.74
BUR = lambda s, **k: ('burden', TL_[0] + 8, TL_[1] - 262 * TSC - 6, s, k)
WD = lambda **k: Actor('whisker', 'sit', at=WL, scale=WSC, tail_side=-1, **k)
TD = lambda **k: Actor('tiger', 'sit', at=TL_, scale=TSC, **k)
DUO = lambda z0, z1: move((425, LID - 140, z0), (425, LID - 145, z1))
WC = lambda z0=2.2, z1=2.5: move((WL[0] + 10, LID - 120, z0), (WL[0] + 10, LID - 125, z1))
TCL = lambda z0=2.3, z1=2.6, y=0: move((TL_[0], LID - 130 + y, z0), (TL_[0], LID - 135 + y, z1))
Al('put_down', lines=['w4', 't5'], pre=0.7, gap=0.4, post=0.8, fade=True, music='wise', cam=DUO(1.7, 1.9),
   actors=[WD(look=(0.7, 0.1), eye=0.8, brows=-0.4, smile=0.5, tilt=0.06),
           TD(look=lambda tl, d: (-0.7, 0) if tl < d - 1.9 else (0.1, -0.9), brows=lambda tl, d: 0.9 if tl < d - 1.9 else -0.7, smile=-0.6, eye=1)],
   props_front=[BUR(0.42, words=0.8)])
MW = (JS + 250, 690)
TPM = lambda tl, d: (lerp(BK + 40, JS + 470, tl / d), FY + 16)


def missed_cam(tl, d):
    a, b, c = (JS + 260, 1330, 1.7), (JS + 255, 1200, 1.5), (JS + 250, 800, 1.7)
    k1, k2 = smooth((tl - 1.0) / 2.0), smooth((tl - 3.4) / 2.4)
    p = tuple(lerp(a[i], b[i], k1) for i in range(3))
    return tuple(lerp(p[i], c[i], k2) for i in range(3))


St('missed', lines=['n6'], pre=0.3, post=0.6, fade=True, music='calm', st=dict(moon_w=MW), cam=FnCam(missed_cam),
   props_front=[('petals', JS - 100, 1150, 1.0, dict(a=0.8, n=16, w=700, h=560, seed=3))])
Rd('asleep', lines=['n7'], pre=0.4, post=0.6, fade=True, cam=move((800, 1020, 2.5), (806, 1030, 3.0)),
   actors=[Actor('kaalu', 'curl', at=(806, 1092), scale=0.40, smile=0.5)],
   front=[('gatefront', 0, 0, 1), ('zzz', 770, 1030, 0.5)])
Al('all_week', lines=['t6'], pre=0.5, post=0.4, fade=True, music='sad', jas=0.4, cam=DUO(1.8, 2.0),
   actors=[WD(look=(0.7, 0.1), eye=0.8, brows=-0.6, smile=0.2), TD(look=ease_look((0, 0.7), (-0.6, 0.1), 2, 3), eye=0.9, head_dy=10, **SAD)],
   props_front=[BUR(0.5, words=0.6)])
Al('winter', lines=['w5'], pre=0.3, post=0.3, music='wise', jas=0.4, cam=WC(2.0, 2.4),
   actors=[WD(look=ease_look((0.6, 0), (-0.4, -0.5), 0.8, 2), eye=0.8, brows=ease(-0.2, -0.7, 5, 7), smile=ease(0.4, -0.2, 6, 7.5))])
Al('missed_him', lines=['t7', 'w6'], pre=0.1, gap=0.3, post=0.6, jas=0.4, cam=DUO(1.9, 2.05),
   actors=[WD(look=ease_look((0.6, 0), (0, 0.6), 4, 5), eye=0.75, brows=-0.6, smile=0.2), TD(look=(-0.7, 0), eye=1, brows=-0.6, smile=-0.3)],
   props_front=[BUR(0.5, words=0.4)])
Al('where', lines=['t8', 'w7'], pre=0.3, gap=0.4, post=0.4, jas=0.45, music='calm', cam=DUO(1.9, 2.1),
   actors=[WD(look=(0.7, 0.1), eye=0.8, brows=-0.5, smile=0.6, tilt=0.07), TD(look=(-0.7, 0), eye=0.95, brows=-0.7, smile=-0.6)],
   props_front=[BUR(0.5, words=0.4)])
Al('hurts', lines=['t9'], pre=0.3, post=0.5, jas=0.45, music='sad', cam=TCL(2.2, 2.7),
   actors=[TD(look=ease_look((-0.6, 0.1), (0, 0.8), 2.6, 3.6), eye=0.95, head_dx=shaky(0.8), **SAD)], props_front=[tear('tiger', TL_, scale=TSC)])
Al('my_tiger', lines=['w8'], pre=0.3, post=0.9, jas=0.5, music='home', cam=DUO(1.95, 2.2),
   actors=[WD(look=(0.7, 0.1), eye=0.8, brows=-0.4, smile=1, tilt=0.09), TD(look=(-0.7, 0), eye=0.95, brows=-0.8, smile=ease(-0.8, 0.7, 2.6, 4))],
   props_front=[BUR(0.5, words=0.3)])
REL = (6.4, 11.0)                            # when the burden comes apart (seconds into the shot)
rk = lambda tl, d: min(max((tl - REL[0]) / (REL[1] - REL[0]), 0), 1)
BY0 = TL_[1] - 262 * TSC - 6
Al('letgo', lines=['n8'], pre=0.5, post=1.6, music='reveal', jas=ease(0.5, 1.0, 5.5, 10.5), pet=ease(0, 0.9, 7.5, 10.8),
   sfx=[(REL[0] + 0.2, 'chime')], cam=move((TL_[0] - 40, LID - 190, 1.9), (440, LID - 200, 1.6), 6, 11),
   actors=[WD(look=(0.6, 0), eye=0.6, smile=0.8),
           TD(look=(0, 0.3), brows=ease(-0.7, -0.1, 4, 7), eye=ease(0.9, 0.0, 1.0, 2.4), smile=ease(-0.4, 1, 7.5, 10.5), head_dy=lambda tl, d: 6 - 14 * smooth((tl - 1.2) / 1.6) + 14 * smooth((tl - 3.6) / 2.4))],
   props_front=[('burden', TL_[0] + 8, lambda tl, d: BY0 - 150 * rk(tl, d) ** 1.5, lambda tl, d: lerp(0.5, 0.3, smooth((tl - 2) / 7)),
                 dict(words=ease(0.6, 0.0, 4.2, 6.6), a=lambda tl, d: 1 - smooth(rk(tl, d) * 2.2))),
                ('release', TL_[0] + 8, BY0, 0.8, dict(k=rk))])
Al('flowers', lines=['t10'], pre=0.5, post=1.0, jas=1.0, pet=0.9, cam=TCL(2.0, 1.8, -20),
   actors=[TD(look=ease_look((0, 0), (-0.6, -0.9), 0.4, 1.2), eye=ease(0.1, 1, 0.2, 0.9), smile=1.2, brows=-0.5, head_dy=-6)])
Al('tiger_asks', lines=['t11'], pre=0.4, post=1.9, jas=1.0, music='calm', cam=TCL(2.1, 2.5), actors=[TD(look=EYES, eye=1, brows=-0.4, smile=0.5, tilt=ease(0, 0.13, 3, 4.4))])
Al('lighter', lines=['w9'], pre=0.2, post=0.7, jas=1.0, cam=WC(2.1, 2.4), actors=[WD(look=EYES, eye=0.85, brows=-0.3, smile=1, tilt=0.06)])
Al('room', lines=['t12'], pre=0.5, post=4.2, jas=1.0, pet=0.8, music='home', cam=move((430, LID - 140, 1.9), (450, LID - 220, 1.5), 3, 8),
   actors=[WD(look=(0.7, 0.1), eye=0.7, smile=1), TD(look=(-0.6, 0), eye=ease(0.8, 0.0, 3, 6), smile=1, tilt=ease(0, -0.14, 4, 6))])
story_end(EP, 't12')
Al('end', lines=['w10'], pre=0.8, post=3.5, music='wise', jas=1.0, pet=0.8, cam=move((520, 1260, 1.2), (520, 1230, 1.15)),
   actors=[Actor('whisker', 'sit', at=WL, scale=WSC, tail_side=-1, look=EYES, eye=0.8, smile=1), Actor('tiger', 'curl', at=(TL_[0] + 10, TL_[1] + 2), scale=0.68, eye=0.0, smile=1)])

soften(EP, 'cliffhanger', 'gate')

# the 2:59 download copy: the road, the long cross walk and the letting go stay
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('road', 'winter', 'missed_him', 'tiger_asks', 'lighter', 'past', 'flowers', 'asleep', 'horrible'),
               hold={'room': 2.2, 'end': 1.8})
