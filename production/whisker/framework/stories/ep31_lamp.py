"""Episode 31: The Monster on the Alley Wall (was: The Five Colours Blind the Eye) (perceptions). Remade 2026-12-22 like
season 2: nobody laughs at Tiger's fright, Whisker had one too, and Tiger helps Mithu with hers. Voices: ElevenLabs.
Episode-specific pieces live here so shared framework code is untouched:
  - set 'wall': the alley wall seen head-on at night, lit by the street lamp; a snail crawls over the lamp glass and
    its giant shadow slides along the wall (same horn wave for both). `imag` paints what fear adds (eye, teeth, spikes).
  - set 'tailor': the tailor's window with a shirt on a hanger.
  - props: catb (cat from behind; cat_back is borrowed from ep20_sea.py in this folder), stretch, paw.
  - Tiger's kinked tail (from story 15 on): art._tail is wrapped for the TIGER palette, this process only.
  - sounds: rumble, scooter, ting, crickets:N.
  - line-relative timing: lt('id') = seconds into its shot when a line starts; sfx may be (('id', offset), name).
"""
import math, os, random
import numpy as np
import cairo
import whisker.engine as _eng
import whisker.art as _art
import whisker.score as _score
from whisker.engine import *
from whisker.remake import *

S = SPOTS
EP = Episode(
    id='ep31', title='The Monster on the Alley Wall',
    nugget='Big shadow, little somebody. Boo!',
    source='Tao Te Ching, chapter 12', tod='night', rain=False, seed=31, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[whispers] It was late. It was dark. And Tiger was all alone.'),
    ('co2', 'narrator', '[scared] Then, on the wall, something began to grow. Bigger. And bigger. With two... long... horns.'),
    ('co3', 'tiger', '[whispers] Is it... looking at me?'),
    ('n1', 'narrator', '[softly] Tiger was trotting home, humming a little tune. [whispers] And then he stopped humming.'),
    ('n2', 'narrator', '[scared] There was a monster on the wall! With a back as tall as a door, and two long horns, waving at him. Slowly.'),
    ('n3', 'narrator', '[whispers] Tiger stood as still as a stone. And the monster growled.'),
    ('n4', 'narrator', '[scared] And down in the gutter, one gold eye went... blink.'),
    ('n5', 'narrator', '[excited] Tiger ran!'),
    ('t1', 'tiger', '[panicking] Whisker! Whisker! A monster! It has horns! It growled at me! And it has a gold eye!'),
    ('n6', 'narrator', '[amused] Whisker opened one eye.'),
    ('w1', 'whisker', '[sleepily] How big?'),
    ('t2', 'tiger', '[panicking] As big as the whole wall!'),
    ('w2', 'whisker', "[gently] Oh, your heart is going so fast. [warmly] Come close. Breathe with me."),
    ('t2b', 'tiger', "[shaky] You're not going to laugh at me?"),
    ('w2b', 'whisker', "[softly] Never. When I was small, I hid from a flapping bag for a whole night. [chuckles] I called it Mister Teeth."),
    ('t2c', 'tiger', "[small voice] Will you come and look? If you hold my tail?"),
    ('n7', 'narrator', '[softly] So off they went, side by side. Tiger stayed very, very close.'),
    ('n8', 'narrator', "[whispers] The monster was still there. But Whisker didn't look at the wall. He looked up. Up at the street lamp."),
    ('w3', 'whisker', '[whispers] There.'),
    ('n9a', 'narrator', '[delighted] And on the lamp, sliding along the glass, was one tiny brown snail.'),
    ('n9b', 'narrator', '[laughing] Two tiny horns! And one great big shadow, all the way across the wall!'),
    ('t3', 'tiger', '[amazed] A snail? [suspicious] But it growled!'),
    ('w4', 'whisker', '[chuckles] That was a scooter.'),
    ('t4', 'tiger', '[whispers] And the gold eye?'),
    ('n10', 'narrator', '[playfully] Tiger stretched out one brave paw. Poke. And a bottle cap rolled over, and winked at him.'),
    ('t5', 'tiger', "[sheepishly] I feel so silly. I was scared of a snail."),
    ('w5', 'whisker', "[gently] You weren't silly. You were all by yourself, in the dark. [warmly] And you came back to look. That's brave."),
    ('t5b', 'tiger', "[softly] It got smaller when you were next to me."),
    ('w5b', 'whisker', '[softly] Mine too, little one. Mine too.'),
    ('n11', 'narrator', "[excited] And the very next week, who came skidding round the corner?"),
    ('i1', 'mithu', "[crying] Tiger! There's a ghost! A big white one! In the tailor's window!"),
    ('t6', 'tiger', "[gently] Oh, Mithu. Your heart is going so fast. [warmly] Come on. I'll go with you."),
    ('n13', 'narrator', '[whispers] And there it was. Big, and white, and floating! [laughing] It was a shirt.'),
    ('t7', 'tiger', "[warmly] Does something scare you in the dark? [softly] Find a paw to hold. And then look for the snail."),
    ('w7', 'whisker', '[softly] Everybody gets scared, little one. Even big cats. And scary things get smaller, when somebody sits with you.'),
])


def lt(lid):
    """Seconds into its shot at which line `lid` starts (valid after build)."""
    s = next(s for s in EP.shots if lid in s.line_ids)
    return EP.L[lid]['at'] - s.start


_build = EP.build


def _build2():
    r = _build()
    for s in EP.shots:
        s.sfx = [((lt(a[0]) + a[1]) if isinstance(a, tuple) else a, n) for a, n in s.sfx]
    return r


EP.build = _build2

# ================================================================== Tiger's kinked tail
_orig_tail = _art._tail


def _bez(p0, p1, p2, p3, k):
    m = 1 - k
    return tuple(m ** 3 * p0[i] + 3 * m * m * k * p1[i] + 3 * m * k * k * p2[i] + k ** 3 * p3[i] for i in (0, 1))


def _tail(ctx, P, pts, width, s):
    if P is not TIGER:
        return _orig_tail(ctx, P, pts, width, s)
    segs = [pts[0:4]] + ([[pts[3]] + list(pts[4:7])] if len(pts) > 4 else [])
    line = [_bez(*seg, k / 14) for seg in segs for k in range(15)]
    ki = int(len(line) * 0.7)
    K = line[ki]
    ca, sa = math.cos(-1.0), math.sin(-1.0)
    line = line[:ki + 1] + [(K[0] + (x - K[0]) * ca - (y - K[1]) * sa, K[1] + (x - K[0]) * sa + (y - K[1]) * ca)
                            for x, y in line[ki + 1:]]
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_MITER)
    for col, w, dash in ((P['line'], width + 8 * s, None), (P['body'], width, None), (P.get('stripe'), width * 0.9, [10 * s, 18 * s])):
        if not col:
            continue
        ctx.move_to(*line[0])
        for p in line[1:]:
            ctx.line_to(*p)
        if dash:
            ctx.set_dash(dash)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
        ctx.set_dash([])
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)


_art._tail = _tail

# cat seen from behind: borrowed from ep20_sea.py (same folder) so the look matches
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ep20_sea.py')).read()
_a = _src.index('def cat_back(')
exec(_src[_a:_src.index('\n\n\n', _a)], globals())

# ================================================================== the night wall set
LP = (905, 470)      # lamp glass centre
CAP = (330, 1528)    # bottle cap in the gutter
_rng = random.Random(31)
BR = [[_rng.random() for _ in range(40)] for _ in range(70)]
BIG = (-700, -500, 2500, 2900)


def bricks(ctx, x0, x1, y0, y1, base=(0.66, 0.38, 0.28)):
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    setc(ctx, (base[0] * 0.42, base[1] * 0.45, base[2] * 0.55))
    ctx.fill()
    bh, bw = 44, 112
    y, r = y0, 0
    while y < y1:
        x, c = x0 - (r % 2) * bw / 2, 0
        while x < x1:
            v = BR[r % 70][c % 40]
            setc(ctx, (base[0] * (0.78 + 0.34 * v), base[1] * (0.8 + 0.3 * v), base[2] * (0.84 + 0.26 * v)))
            ctx.rectangle(x + 2, y + 2, bw - 4, min(bh - 4, y1 - y - 2))
            ctx.fill()
            x += bw
            c += 1
        y += bh
        r += 1


def foot_path(ctx):
    ctx.move_to(-1.75, 0)
    ctx.line_to(1.9, 0)
    ctx.curve_to(1.5, -0.35, 1.0, -0.45, 0.6, -0.5)
    ctx.line_to(-0.9, -0.55)
    ctx.curve_to(-1.2, -0.7, -1.45, -1.2, -1.6, -1.55)
    ctx.curve_to(-1.95, -1.6, -2.15, -1.3, -2.05, -1.0)
    ctx.curve_to(-2.0, -0.6, -1.95, -0.25, -1.75, 0)
    ctx.close_path()


def horn_pts(t, horn=1.0):
    out = []
    for bx, by, ang, L, ph, w in ((-1.72, -1.5, -0.55, 1.5, 0.0, 0.12), (-1.6, -1.52, -0.08, 1.35, 1.7, 0.12),
                                  (-2.05, -1.0, -1.25, 0.45, 0.6, 0.09), (-1.98, -0.9, -1.5, 0.4, 2.2, 0.09)):
        L2 = L * (horn if L > 1 else 1)
        a = ang + 0.22 * math.sin(t * 0.9 + ph) + 0.05 * math.sin(t * 2.3 + ph)
        out.append(((bx, by), (bx + L2 * 0.5 * math.sin(ang), by - L2 * 0.5 * math.cos(ang)),
                    (bx + L2 * math.sin(a), by - L2 * math.cos(a)), w))
    return out


def snail_sil(ctx, t, horn=1.0, grow=0.0):
    """Snail silhouette in snail units (shell radius about 1, facing left, origin under the foot)."""
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for shape in (foot_path, lambda c: c.arc(0.15, -1.25, 1.05, 0, 2 * math.pi)):
        shape(ctx)
        ctx.fill_preserve()
        if grow:
            ctx.set_line_width(grow)
            ctx.stroke()
        else:
            ctx.new_path()
    for b, c, tip, w in horn_pts(t, horn):
        ctx.move_to(*b)
        ctx.curve_to(*c, *c, *tip)
        ctx.set_line_width(w + grow)
        ctx.stroke()
        ctx.arc(tip[0], tip[1], w * 1.1 + grow / 2, 0, 2 * math.pi)
        ctx.fill()


def shadow(ctx, t, cx, base_y, sc, alpha, horn=1.45):
    for grow, a in ((0.36, 0.2), (0.18, 0.28), (0.0, 0.5)):
        ctx.push_group()
        ctx.save()
        ctx.translate(cx, base_y)
        ctx.scale(sc, sc * 1.2)
        setc(ctx, (0.05, 0.03, 0.09))
        snail_sil(ctx, t, horn, grow)
        ctx.restore()
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a * alpha)


def imagined(ctx, t, cx, base_y, sc, a):
    """What fear adds to the shadow: a burning eye, teeth, spikes on the hump."""
    if a <= 0.01:
        return
    ctx.save()
    ctx.translate(cx, base_y)
    ctx.scale(sc, sc * 1.2)
    for k in range(7):
        an = -2.55 + k * 0.33
        r0, r1 = 1.02, 1.36 + 0.06 * math.sin(t * 2 + k)
        poly(ctx, [(0.15 + r0 * math.cos(an - 0.13), -1.25 + r0 * math.sin(an - 0.13)),
                   (0.15 + r1 * math.cos(an), -1.25 + r1 * math.sin(an)),
                   (0.15 + r0 * math.cos(an + 0.13), -1.25 + r0 * math.sin(an + 0.13))])
        setc(ctx, (0.05, 0.03, 0.09, 0.75 * a))
        ctx.fill()
    for i in range(5):
        x0, y0 = -2.1 + i * 0.12, -0.93 + i * 0.045
        poly(ctx, [(x0, y0), (x0 + 0.11, y0 + 0.04), (x0 + 0.05, y0 + 0.24)])
        setc(ctx, (0.96, 0.93, 0.86, 0.9 * a))
        ctx.fill()
    ex, ey = -1.83, -1.3
    ctx.set_source(rad_grad(ex, ey, 0.02, 0.5, [(0, (1, 0.75, 0.2, 0.6 * a)), (1, (1, 0.5, 0.1, 0))]))
    ctx.arc(ex, ey, 0.5, 0, 2 * math.pi)
    ctx.fill()
    ctx.save()
    ctx.translate(ex, ey)
    ctx.rotate(0.45)
    ctx.scale(0.21, 0.085 + 0.01 * math.sin(t * 3))
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    setc(ctx, (1, 0.84, 0.25, a))
    ctx.fill()
    ctx.save()
    ctx.translate(ex, ey)
    ctx.rotate(0.45)
    ctx.scale(0.035, 0.075)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    setc(ctx, (0.1, 0.02, 0.02, a))
    ctx.fill()
    ctx.restore()


def snail(ctx, x, y, sc, t):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(sc, sc)
    # slime trail
    ctx.move_to(1.8, -0.03)
    ctx.line_to(7.5, -0.03)
    ctx.set_source(lin_grad(1.8, 0, 7.5, 0, [(0, (1, 1, 1, 0.4)), (1, (1, 1, 1, 0))]))
    ctx.set_line_width(0.1)
    ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    hp = horn_pts(t)
    for b, c, tip, w in hp:
        for col, ww in (('#5a3c22', w + 0.12), ('#d9bd92', w)):
            ctx.move_to(*b)
            ctx.curve_to(*c, *c, *tip)
            setc(ctx, col)
            ctx.set_line_width(ww)
            ctx.stroke()
        ctx.arc(tip[0], tip[1], w * 1.15, 0, 2 * math.pi)
        fill_stroke(ctx, '#3a2414' if w > 0.1 else '#d9bd92', 0.05, '#5a3c22')
    foot_path(ctx)
    ctx.set_source(lin_grad(0, -1.6, 0, 0, [(0, '#e2c89c'), (1, '#b89468')]))
    ctx.fill_preserve()
    setc(ctx, '#5a3c22')
    ctx.set_line_width(0.08)
    ctx.stroke()
    ctx.arc(0.15, -1.25, 1.05, 0, 2 * math.pi)
    ctx.set_source(rad_grad(-0.15, -1.6, 0.1, 1.5, [(0, '#d09a5c'), (0.6, '#9a6234'), (1, '#6a3e1e')]))
    ctx.fill_preserve()
    setc(ctx, '#4a2a12')
    ctx.set_line_width(0.09)
    ctx.stroke()
    for k in range(60):
        an = 2.6 + k * 0.21
        r = 0.95 * (1 - k / 66)
        px, py = 0.15 + 0.06 * (k / 60) + r * math.cos(an), -1.25 + 0.1 * (k / 60) + r * math.sin(an)
        ctx.line_to(px, py) if k else ctx.move_to(px, py)
    setc(ctx, '#4a2a12')
    ctx.set_line_width(0.08)
    ctx.stroke()
    ctx.arc(-0.2, -1.7, 0.42, 3.5, 4.9)
    setc(ctx, (1, 0.95, 0.8, 0.55))
    ctx.set_line_width(0.1)
    ctx.stroke()
    # mouth smile
    ctx.arc(-1.93, -1.12, 0.12, 0.5, 2.0)
    setc(ctx, '#5a3c22')
    ctx.set_line_width(0.05)
    ctx.stroke()
    ctx.restore()


def lamp(ctx, t, on=1.0, sn=0.0, moths=True):
    x, y = LP
    fl = 0.94 + 0.06 * math.sin(t * 23) * math.sin(t * 7)
    ctx.set_source(rad_grad(x, y + 15, 10, 460, [(0, (1, 0.9, 0.6, 0.6 * on * fl)), (0.2, (1, 0.8, 0.45, 0.26 * on)), (1, (1, 0.7, 0.4, 0))]))
    ctx.rectangle(x - 480, y - 480, 960, 960)
    ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(1700, y - 100)
    ctx.line_to(x + 34, y - 100)
    ctx.curve_to(x, y - 100, x, y - 96, x, y - 72)
    setc(ctx, '#17171d')
    ctx.set_line_width(13)
    ctx.stroke()
    ctx.arc(x + 62, y - 128, 28, 0.6, 5.2)
    ctx.set_line_width(7)
    ctx.stroke()
    poly(ctx, [(x - 80, y - 40), (x + 80, y - 40), (x + 34, y - 76), (x - 34, y - 76)])
    fill_stroke(ctx, '#2a2a33', 4, '#121217')
    poly(ctx, [(x - 54, y - 40), (x + 54, y - 40), (x + 44, y + 62), (x - 44, y + 62)])
    ctx.set_source(rad_grad(x, y + 6, 6, 95, [(0, (1, 0.99, 0.86, 1)), (0.5, (1, 0.9, 0.6, 1)), (1, (0.98, 0.72, 0.36, 1))]))
    ctx.fill_preserve()
    setc(ctx, '#17171d')
    ctx.set_line_width(5)
    ctx.stroke()
    # dust specks on the glass
    for k in range(9):
        setc(ctx, (0.6, 0.4, 0.2, 0.25))
        ctx.arc(x - 40 + BR[3][k] * 80, y - 30 + BR[4][k] * 85, 0.8 + BR[5][k], 0, 6.3)
        ctx.fill()
    poly(ctx, [(x - 46, y + 62), (x + 46, y + 62), (x + 30, y + 78), (x - 30, y + 78)])
    fill_stroke(ctx, '#2a2a33', 4, '#121217')
    snail(ctx, x + 30 - 50 * sn, y + 36, 7.5, t)
    if moths:
        for k in range(3):
            a = t * (1.7 + k * 0.6) + k * 2.1
            mx, my = x + math.cos(a) * (90 + 30 * k) + math.sin(t * 5 + k) * 8, y + 10 + math.sin(a * 1.3) * (60 + 14 * k)
            setc(ctx, (1, 0.95, 0.8, 0.8))
            fw = abs(math.sin(t * 30 + k)) * 5 + 1.5
            ellipse(ctx, mx - 3, my, fw, 2.4)
            ctx.fill()
            ellipse(ctx, mx + 3, my, fw, 2.4)
            ctx.fill()


def cap(ctx, x, y, s, tilt, glint, t):
    rx, ry = 15 * s, lerp(6.5, 15, tilt) * s
    ctx.set_source(rad_grad(x, y, 2, 260 * s, [(0, (1, 0.8, 0.3, 0.33 * glint)), (1, (1, 0.7, 0.2, 0))]))
    ctx.arc(x, y, 260 * s, 0, 6.3)
    ctx.fill()
    ellipse(ctx, x, y + 2.5 * s, rx, ry)
    setc(ctx, '#5c4310')
    ctx.fill()
    ellipse(ctx, x, y, rx, ry)
    ctx.set_source(rad_grad(x - 4 * s, y - ry * 0.35, 1, rx * 1.3, [(0, '#fff3b0'), (0.45, '#e9b93a'), (1, '#9a6c12')]))
    ctx.fill_preserve()
    setc(ctx, '#4a340c')
    ctx.set_line_width(1.6 * s)
    ctx.stroke()
    for k in range(16):
        a = k * math.pi / 8
        ctx.move_to(x + rx * 0.82 * math.cos(a), y + ry * 0.82 * math.sin(a))
        ctx.line_to(x + rx * math.cos(a), y + ry * math.sin(a))
    setc(ctx, (0.3, 0.2, 0.05, 0.7))
    ctx.set_line_width(1.2 * s)
    ctx.stroke()
    if tilt > 0.5:
        ellipse(ctx, x, y, 2.8 * s, ry * 0.72)
        setc(ctx, (0.12, 0.06, 0.02, (tilt - 0.5) * 1.7))
        ctx.fill()
    if glint > 0.02:
        L = 26 * s * glint * (0.75 + 0.25 * math.sin(t * 3.1))
        gx, gy = x - 5 * s, y - ry * 0.4
        for dx, dy in ((1, 0), (0, 1), (0.5, 0.5), (0.5, -0.5)):
            ctx.move_to(gx - dx * L, gy - dy * L)
            ctx.line_to(gx + dx * L, gy + dy * L)
        setc(ctx, (1, 1, 0.9, min(1, glint)))
        ctx.set_line_width(1.6 * s)
        ctx.stroke()


def night_ground(ctx):
    ctx.rectangle(BIG[0], 1500, BIG[2], 1000)
    ctx.set_source(lin_grad(0, 1500, 0, 2000, [(0, '#5a4a50'), (1, '#33293a')]))
    ctx.fill()
    for k in range(34):   # worn paving stones
        gx, gy = -600 + BR[10][k] * 2300, 1570 + BR[11][k] * 420
        ellipse(ctx, gx, gy, 60 + BR[12][k] * 50, 10 + BR[13][k] * 8)
        setc(ctx, (0.2, 0.15, 0.2, 0.25))
        ctx.fill()
    ctx.rectangle(BIG[0], 1500, BIG[2], 52)
    ctx.set_source(lin_grad(0, 1500, 0, 1552, [(0, '#120f18'), (0.7, '#231d2a'), (1, '#3a3038')]))
    ctx.fill()
    for k in range(16):
        gx = -500 + k * 137 + BR[14][k] * 60
        ctx.move_to(gx, 1532 + BR[15][k] * 8)
        ctx.line_to(gx + 40 + BR[16][k] * 50, 1532 + BR[15][k] * 8)
        setc(ctx, (1, 0.8, 0.5, 0.16))
        ctx.set_line_width(3)
        ctx.stroke()


def wall_set(ctx, t, sn=0.0, sh=1.0, imag=0.0, cone=0.3, cap_roll=0.0, cap_tilt=1.0, glint=0.5, sc=168, dark=1.0):
    bricks(ctx, -700, 1800, -500, 1500)
    # old plaster and a faded poster
    poly(ctx, [(-60, 300), (150, 260), (240, 420), (200, 640), (40, 700), (-80, 560)])
    setc(ctx, (0.78, 0.68, 0.55, 0.55))
    ctx.fill()
    ctx.save()
    ctx.translate(700, 1180)
    ctx.rotate(-0.05)
    ctx.rectangle(0, 0, 150, 200)
    setc(ctx, (0.8, 0.74, 0.6, 0.55))
    ctx.fill()
    for k in range(4):
        ctx.rectangle(16, 30 + k * 38, 118 - k * 16, 12)
        setc(ctx, (0.45, 0.25, 0.2, 0.4))
        ctx.fill()
    ctx.restore()
    # drainpipe
    ctx.rectangle(18, -500, 34, 2010)
    ctx.set_source(lin_grad(18, 0, 52, 0, [(0, '#3d4750'), (0.5, '#66727c'), (1, '#353d45')]))
    ctx.fill()
    cx = 600 - 230 * sn
    if sh > 0.01:
        ctx.save()
        ctx.rectangle(BIG[0], BIG[1], BIG[2], 2000)
        ctx.clip()
        shadow(ctx, t, cx, 1502, sc, sh)
        ctx.restore()
    night_ground(ctx)
    crate(ctx, 905, 1505, 96, 84)
    dustbin(ctx, 1040, 1610, 0.72)
    drum(ctx, 150, 1650, 1.0)
    cap(ctx, CAP[0] + 86 * cap_roll, CAP[1] + 4 * cap_roll, 1.0, cap_tilt, glint, t)
    # night: dark everywhere except the lamp's pool of light
    ctx.set_source(rad_grad(470, 1050, 140, 1300, [(0, (0.04, 0.03, 0.1, 0.04 * dark)), (0.4, (0.04, 0.03, 0.1, 0.42 * dark)), (1, (0.03, 0.02, 0.08, 0.9 * dark))]))
    ctx.rectangle(*BIG)
    ctx.fill()
    ctx.set_source(rad_grad(470, 1050, 0, 760, [(0, (1, 0.78, 0.42, 0.17)), (1, (1, 0.7, 0.4, 0))]))
    ctx.rectangle(*BIG)
    ctx.fill()
    if sh > 0.01:
        ctx.save()
        ctx.rectangle(BIG[0], BIG[1], BIG[2], 2000)
        ctx.clip()
        imagined(ctx, t, cx, 1502, sc, imag * sh)
        ctx.restore()
    if cone > 0.01:
        poly(ctx, [(LP[0] - 50, LP[1] - 36), (LP[0] - 44, LP[1] + 60), (-700, 1900), (-700, 100)])
        ctx.set_source(lin_grad(LP[0], 0, -300, 0, [(0, (1, 0.86, 0.5, 0.3 * cone)), (0.5, (1, 0.82, 0.5, 0.1 * cone)), (1, (1, 0.8, 0.5, 0))]))
        ctx.fill()
    lamp(ctx, t, 1.0, sn)


# ================================================================== the tailor's window
def tailor_set(ctx, t, sway=1.0):
    bricks(ctx, -700, 1800, -500, 1500, base=(0.5, 0.45, 0.52))
    ctx.rectangle(240, 100, 600, 120)
    fill_stroke(ctx, '#2e5560', 5)
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(76)
    e = ctx.text_extents('TAILOR')
    ctx.move_to(540 - e.x_advance / 2, 188)
    setc(ctx, '#f3e3b8')
    ctx.show_text('TAILOR')
    for sx in (140, 846):   # shutters
        ctx.rectangle(sx, 430, 94, 830)
        fill_stroke(ctx, '#3f6f66', 4)
        for k in range(16):
            ctx.move_to(sx + 10, 460 + k * 50)
            ctx.line_to(sx + 84, 460 + k * 50)
        setc(ctx, (0.1, 0.2, 0.2, 0.6))
        ctx.set_line_width(4)
        ctx.stroke()
    ctx.rectangle(230, 430, 620, 830)
    fill_stroke(ctx, '#6b4a32', 5)
    ctx.rectangle(262, 462, 556, 766)
    ctx.set_source(lin_grad(0, 462, 0, 1228, [(0, '#1c2440'), (1, '#0e111f')]))
    ctx.fill()
    ctx.save()
    ctx.rectangle(262, 462, 556, 766)
    ctx.clip()
    ctx.set_source(rad_grad(540, 820, 20, 460, [(0, (0.75, 0.85, 1, 0.42)), (1, (0.6, 0.7, 1, 0))]))
    ctx.paint()
    ctx.move_to(262, 524)
    ctx.line_to(818, 524)
    setc(ctx, '#9aa0aa')
    ctx.set_line_width(9)
    ctx.stroke()
    ctx.translate(540, 524)
    ctx.rotate(0.075 * math.sin(t * 1.25) * sway)
    ctx.translate(-540, -524)
    ctx.arc(540, 548, 22, math.pi, 2.2 * math.pi)
    setc(ctx, '#c9ced6')
    ctx.set_line_width(6)
    ctx.stroke()
    for side in (-1, 1):   # sleeves
        poly(ctx, [(540 + side * 112, 646), (540 + side * 176, 716), (540 + side * 196, 930), (540 + side * 146, 940), (540 + side * 104, 760)])
        fill_stroke(ctx, '#e6e9f0', 4, '#8088a0')
    poly(ctx, [(428, 644), (652, 644), (668, 1030), (412, 1030)])
    ctx.set_source(lin_grad(412, 0, 668, 0, [(0, '#f7f8fc'), (0.7, '#eceef5'), (1, '#cfd4e2')]))
    ctx.fill_preserve()
    setc(ctx, '#8088a0')
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.move_to(540, 600)
    ctx.line_to(410, 652)
    ctx.move_to(540, 600)
    ctx.line_to(670, 652)
    ctx.move_to(540, 572)
    ctx.line_to(540, 600)
    setc(ctx, '#a8763f')
    ctx.set_line_width(12)
    ctx.stroke()
    for side in (-1, 1):   # collar
        poly(ctx, [(540, 668), (540 + side * 62, 628), (540 + side * 50, 704)])
        fill_stroke(ctx, '#ffffff', 3.5, '#8088a0')
    ctx.move_to(540, 668)
    ctx.line_to(540, 1030)
    setc(ctx, '#aab0c2')
    ctx.set_line_width(3)
    ctx.stroke()
    for k in range(5):
        ctx.arc(540, 720 + k * 66, 7, 0, 6.3)
        fill_stroke(ctx, '#d8dcea', 2, '#8088a0')
    ctx.rectangle(580, 760, 56, 60)   # pocket
    setc(ctx, '#aab0c2')
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.restore()
    ctx.rectangle(206, 1258, 668, 36)
    fill_stroke(ctx, '#7a5638', 5)
    night_ground(ctx)
    ctx.set_source(rad_grad(540, 880, 200, 1300, [(0, (0.04, 0.03, 0.1, 0.05)), (0.5, (0.04, 0.03, 0.1, 0.5)), (1, (0.03, 0.02, 0.08, 0.9))]))
    ctx.rectangle(*BIG)
    ctx.fill()


# ================================================================== props
def catb(ctx, x, y, s, t=0.0, char='tiger', turn=0.0):
    cat_back(ctx, CAST[char]['pal'], x, y, s * CAST[char]['size'], t, turn)


def stretch(ctx, x, y, s, t=0.0, char='tiger', k=0.0, face=1):
    """Standing cat that bows (front legs), then stretches long (back legs). k 0..1."""
    P, sc = CAST[char]['pal'], s * CAST[char]['size']
    bow = smooth((k - 0.1) / 0.14) * (1 - smooth((k - 0.42) / 0.12))
    back = smooth((k - 0.56) / 0.14) * (1 - smooth((k - 0.86) / 0.12))
    ctx.save()
    px = x + face * 55 * sc
    ctx.translate(px, y)
    ctx.rotate(face * 0.2 * bow)
    ctx.translate(-px, -y)
    px = x - face * 60 * sc
    ctx.translate(px, y)
    ctx.rotate(-face * 0.05 * back)
    ctx.scale(1 + 0.13 * back, 1 - 0.05 * back)
    ctx.translate(-px, -y)
    cat_walk(ctx, P, x, y, sc, t, phase=0, face=face, head_down=0.3 * bow, tail_up=1.0 + 0.25 * back - 0.2 * bow,
             eye_open=1 - 0.75 * max(bow, back), mouth=max(0.9 * bow, EP.mouth(char, t)))
    ctx.restore()


def paw(ctx, x, y, s, t=0.0):
    ctx.move_to(x - 260 * s, y - 60 * s)
    ctx.curve_to(x - 140 * s, y - 50 * s, x - 60 * s, y - 28 * s, x - 6 * s, y - 20 * s)
    ctx.line_to(x - 6 * s, y + 6 * s)
    ctx.curve_to(x - 70 * s, y + 6 * s, x - 150 * s, y - 6 * s, x - 260 * s, y - 14 * s)
    ctx.close_path()
    fill_stroke(ctx, TIGER['body'], 3 * s, TIGER['line'])
    ellipse(ctx, x, y - 6 * s, 20 * s, 15 * s)
    fill_stroke(ctx, TIGER['white'], 3 * s, TIGER['line'])
    for k in (-1, 1):
        ctx.move_to(x + 8 * s, y - 6 * s + k * 5 * s)
        ctx.line_to(x + 18 * s, y - 6 * s + k * 5 * s)
    setc(ctx, TIGER['line'])
    ctx.set_line_width(1.6 * s)
    ctx.stroke()


PROPS.update(catb=catb, stretch=stretch, paw=paw)

_orig_draw_set = _eng.draw_set


def _draw_set(ctx, ep, s, tl, tg):
    if s.set not in ('wall', 'tailor'):
        return _orig_draw_set(ctx, ep, s, tl, tg)
    kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
    back, front = kw.pop('props_back', ()), kw.pop('props_front', ())
    kw.pop('tod', None)
    kw.pop('dim', None)
    (wall_set if s.set == 'wall' else tailor_set)(ctx, tg, **kw)
    draw_props(ctx, back, tl, tg, s.dur)
    for a in s.actors:
        a.draw(ctx, tl, tg, s.dur, ep)
    draw_props(ctx, front, tl, tg, s.dur)


_eng.draw_set = _draw_set

# ================================================================== sounds
_orig_sfx = _score.Mix.sfx_at


def _sfx_at(self, t, name):
    SR, lp, r = _score.SR, _score.lp, self.rng
    if name == 'rumble':     # a far-off engine that sounds like a growl
        m = int(3.0 * SR); tm = np.arange(m) / SR
        s = lp(2 * ((46 * tm * (1 + 0.04 * np.sin(tm * 3))) % 1) - 1, 210) * (0.55 + 0.45 * np.sin(2 * np.pi * 11 * tm))
        self.add(self.sfx, t, s * np.sin(np.pi * tm / 3.0) ** 2, 0.42)
    elif name == 'scooter':  # the same engine, heard for what it is
        m = int(3.4 * SR); tm = np.arange(m) / SR
        rate = 15 + 6 * tm / 3.4
        ph = np.cumsum(rate) / SR
        putt = np.exp(-((ph % 1) * 9))
        s = lp(r.standard_normal(m), 900) * putt * 0.8 + np.sin(2 * np.pi * 92 * tm) * putt * 0.6
        self.add(self.sfx, t, s * np.sin(np.pi * tm / 3.4) ** 1.5, 0.13)
    elif name == 'ting':
        m = int(1.2 * SR); tm = np.arange(m) / SR
        s = sum(np.sin(2 * np.pi * f * tm) * np.exp(-tm * d) for f, d in ((2350, 7), (3720, 9), (5260, 12)))
        self.add(self.sfx, t, s, 0.045)
        for k in range(5):
            n2 = int(0.05 * SR); t2 = np.arange(n2) / SR
            self.add(self.sfx, t - 0.9 + k * 0.17, np.sin(2 * np.pi * 3100 * t2) * np.exp(-t2 * 90), 0.03)
    elif name.startswith('crickets:'):
        d = float(name.split(':')[1])
        m = int(d * SR); tm = np.arange(m) / SR
        s = np.sin(2 * np.pi * 4300 * tm) * (np.sin(2 * np.pi * 31 * tm) > 0.2) * ((tm * 1.9) % 1 < 0.45)
        s2 = np.sin(2 * np.pi * 3650 * tm) * (np.sin(2 * np.pi * 27 * tm) > 0.3) * (((tm + 0.3) * 1.3) % 1 < 0.35)
        env = np.clip(tm / 1.5, 0, 1) * np.clip((d - tm) / 1.5, 0, 1)
        self.add(self.sfx, t, (s + 0.7 * s2) * env, 0.011)
    else:
        _orig_sfx(self, t, name)


_score.Mix.sfx_at = _sfx_at

# ================================================================== staging
A = dict(puddle_on=False, wet=0.5)
WT = (0.92, 0.88, 0.98)


def shot(name, **kw):
    kw.setdefault('pre', 0.25)
    kw.setdefault('post', 0.35)
    return EP.shot(name, **kw)


def P(name, x, y, sc, **k):
    return (name, x, y, sc, k)


def after(lid, off, span):
    """0..1 ramp starting `off` seconds after line `lid` begins."""
    return lambda tl, d: smooth((tl - lt(lid) - off) / span)


T_SEE = (720, 1760)     # where Tiger stops and sees it
WC = (450, 1786)       # Whisker's place on the cardboard, clear of the front drum
W_F, T_F = (390, 1800), (650, 1812)   # the two cats in front of the wall

# 0 cold open
shot('cold1', lines=['co1'], pre=0.5, set='wall', tint=WT, cam=move((620, 1450, 1.4), (640, 1500, 1.6)), music='tension', sn=0.0, sh=0.0, cone=0.0, glint=0.15,
     sfx=[(0.1, 'crickets:9')], actors=[Actor('tiger', 'walk', at=(1100, 1760), to=T_SEE, move=(0, 3.6), then='sit', scale=0.8, look=(-0.7, -0.5), eye=1, tail_up=0.6)])
shot('cold2', lines=['co2'], set='wall', tint=WT, cam=move((470, 1130, 1.28), (430, 1090, 1.4)), sn=ease(0.0, 0.08), sh=ease(0, 1, 1.4, 4.6), cone=0.0,
     glint=0.15, sfx=[(4.6, 'rumble')],
     actors=[Actor('tiger', 'sit', at=T_SEE, scale=0.8, look=(-0.7, -0.7), mood='alert', eye=1.15, brows=-0.6)])
shot('cliffhanger', lines=['co3'], pre=0.3, post=1.2, set='wall', tint=WT, cam=move((560, 1640, 1.9), (560, 1635, 2.2)), sn=0.1, cone=0.0, glint=0.2, imag=0.3,
     actors=[Actor('tiger', 'sit', at=(560, 1800), scale=1.2, look=ease_look((-0.7, -0.6), EYES, 1.0, 1.6), eye=1.2, brows=-1, smile=-0.8, fur_spiky=1, blink=False, head_dx=shaky(2))])
intro_slot(EP, set='wall', tint=WT, sn=0.1)

# 1 title: the alley at night, Tiger trotting home
shot('title', cam=move((540, 900, 1.0), (540, 1010, 1.07)), dur=5.0, music='intro', sfx=[(0.2, 'crickets:40')], **A,
        actors=[Actor('whisker', 'curl', at=WC),
                Actor('tiger', 'walk', at=(1180, 1560), to=(640, 1600), then=None, tail_up=0.9)])

# 2 the monster appears
shot('appear', lines=['n1'], set='wall', tint=WT, cam=move((470, 1130, 1.28), (430, 1130, 1.3)), music='tension',
        sn=ease(0.0, 0.1), sh=ease(0, 1, 2.2, 4.6), cone=0.0, glint=0.15,
        actors=[Actor('tiger', 'walk', at=(1150, 1760), to=T_SEE, move=(0, 3.4), then='sit', scale=0.8,
                      look=(-0.7, -0.7), mood='alert', eye=1.15, brows=0.5, tail_up=0.9)])

# 3 huge: hump and horns
shot('monster', lines=['n2'], set='wall', tint=WT, cam=move((430, 1130, 1.3), (400, 1010, 1.52)),
        sn=ease(0.1, 0.2), cone=0.0, glint=0.15, imag=ease(0, 0.35),
        actors=[Actor('tiger', 'sit', at=T_SEE, scale=0.8, look=(-0.7, -0.7), mood='alert', eye=1.15, brows=0.5)])

# 4 Tiger freezes; the growl
shot('freeze', lines=['n3'], set='wall', tint=WT, cam=move((520, 1330, 1.5), (530, 1360, 1.62)),
        sn=ease(0.2, 0.27), cone=0.0, glint=0.2, imag=ease(0.35, 0.75), sfx=[(('n3', 1.5), 'rumble')],
        actors=[Actor('tiger', 'sit', at=(560, 1800), scale=1.25, look=lambda tl, d: (-0.75 if tl < lt('n3') + 2 else 0.6, -0.5),
                      mood='alert', eye=1.2, brows=0.7, fur_spiky=after('n3', 0.2, 0.4), blink=False,
                      head_dx=lambda tl, d: math.sin(tl * 40) * 2.5)])

# 5 the gold eye in the gutter
shot('eye', lines=['n4'], set='wall', tint=WT, cam=move((470, 1300, 1.6), (CAP[0] + 10, 1505, 3.6), 0.6, 4.6),
        sn=ease(0.27, 0.31), cone=0.0, glint=ease(0.3, 1.0, 1.0, 4.0), imag=ease(0.75, 0.3, 0.5, 3.5), sfx=[(3.0, 'bell')])

# 6 Tiger runs
shot('run', lines=['n5'], post=0.3, cam=move((640, 1560, 1.35), (500, 1600, 1.45), shake=0.5), sfx=[(0.3, 'footsteps'), (1.2, 'whoosh')],
        **A, actors=[Actor('whisker', 'curl', at=WC),
                     Actor('tiger', 'run', at=(1250, 1700), to=(710, 1795), move=(0.3, 2.0), then='sit', fur_spiky=1,
                           look=(-0.8, 0.1), mood='alert', eye=1.2)])

# 7 breathless report
shot('tell', lines=['t1'], gap=0.2, cam=move((560, 1650, 1.7), (570, 1650, 1.82)), music='playful', **A,
        actors=[Actor('whisker', 'curl', at=WC),
                Actor('tiger', 'sit', at=(710, 1795), fur_spiky=1, look=(-0.8, 0.15), mood='alert', eye=1.2, brows=0.6,
                      paw_raise=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 5), head_dx=lambda tl, d: math.sin(tl * 9) * 4)])

# 8 one eye; "How big?"
shot('oneeye', lines=['n6', 'w1'], cam=move(frame_on(WC, 'whisker', 'curl', 2.3), frame_on(WC, 'whisker', 'curl', 2.6)),
        music='calm', **A,
        actors=[Actor('whisker', 'curl', at=WC, eye=0.02, eye_open_r=after('n6', 0.8, 0.5), look=(0.7, 0.0),
                      head_lift=after('n6', 1.0, 0.8), smile=0.3)])

# 9 "Big as the wall!"
shot('big', lines=['t2'], cam=fixed(*frame_on((710, 1795), 'tiger', 'sit', 2.5)), **A,
        actors=[Actor('tiger', 'sit', at=(710, 1795), fur_spiky=0.8, look=(-0.7, 0.1), mood='alert', eye=1.2, brows=0.6, paw_raise=1.0)])

# 10 breathe with me
W2, T2 = (460, 1795), (700, 1800)


def pair(wk, tk):
    return [Actor('whisker', 'sit', at=W2, **wk), Actor('tiger', 'sit', at=T2, **tk)]


shot('breathe', lines=['w2', 't2b'], gap=0.6, music='calm', fade=True, cam=move((580, 1650, 1.75), (580, 1650, 1.9)), **A,
     actors=pair(dict(look=TO_R, eye=0.8, brows=-0.5, smile=0.4),
                 dict(look=TO_L, eye=ease(1.2, 0.95, 2, 5), brows=-0.9, smile=-0.9, fur_spiky=ease(1, 0.2, 2, 6), head_dx=lambda tl, d: math.sin(tl * 22) * 2 * (1 - smooth((tl - 2) / 3)))))
shot('teeth', lines=['w2b'], post=0.5, cam=move((580, 1650, 1.85), (570, 1650, 2.0)), **A,
     actors=pair(dict(look=ease_look((0, 0.5), TO_R, 2, 3.5), eye=0.75, brows=-0.3, smile=ease(0, 1.0, 5, 6.5)), dict(look=TO_L, eye=1, brows=-0.5, smile=ease(-0.6, 0.6, 5.5, 7))))
shot('hold', lines=['t2c'], post=0.5, cam=close('tiger', T2, 1.8, 2.0, dx=-30), **A,
     actors=pair(dict(look=TO_R, eye=0.8, smile=0.8), dict(look=TO_L, eye=1, brows=-0.7, smile=-0.2)))

# 12 the unhurried walk
shot('walk', lines=['n7'], cam=move((480, 1500, 1.25), (600, 1480, 1.3)), **A,
        actors=[Actor('whisker', 'walk', at=(330, 1700), to=(930, 1660), then=None, tail_up=0.85, eye=0.6),
                Actor('tiger', 'walk', at=(60, 1730), to=(690, 1690), then=None, tail_up=0.3, head_down=0.25)])

# 13 still there; Whisker looks up instead
shot('still', lines=['n8'], set='wall', tint=WT, music='tension',
        cam=FnCam(
            lambda tl, d: tuple(lerp(a, b, smooth((tl - lt('n8') - 3.9) / max(d - lt('n8') - 4.0, 0.5))) for a, b in zip((440, 1180, 1.22), (800, 640, 1.9)))),
        sn=ease(0.44, 0.5), cone=after('n8', 4.2, 2.5), glint=0.3, imag=0.45,
        props_front=[P('catb', 400, 1830, 0.86, char='whisker', turn=after('n8', 4.4, 0.8)),
                     P('catb', 560, 1850, 0.86, char='tiger', turn=-0.6)])

# 14 "There."
shot('there', lines=['w3'], pre=0.6, post=0.8, set='wall', tint=WT, music='reveal',
        cam=move((800, 640, 1.9), (LP[0] - 4, LP[1] + 12, 5.6)), sn=ease(0.5, 0.53), cone=1.0, glint=0.3, imag=0.3)

# 15 the snail
shot('snail', lines=['n9a'], set='wall', tint=(1.0, 0.96, 0.96),
        cam=FnCam(lambda tl, d: (LP[0] + 30 - 50 * lerp(0.53, 0.58, tl / d) - 6, LP[1] + 24, lerp(6.4, 7.4, smooth(tl / d)))),
        sn=ease(0.53, 0.58), cone=1.0, imag=0.0)

# 16 pull back: small snail, giant shadow
shot('reveal', lines=['n9b'], pre=0.5, post=1.2, set='wall', tint=WT,
        cam=move((LP[0] - 10, LP[1] + 20, 5.0), (540, 1000, 1.0), 0.2, 4.6), sn=ease(0.58, 0.64), cone=1.0, glint=0.3,
        imag=0.0, dark=0.85,
        props_front=[P('catb', 400, 1830, 0.86, char='whisker', turn=0.6),
                     P('catb', 560, 1850, 0.86, char='tiger', turn=lambda tl, d: math.sin(tl * 1.4) * 0.9)])

# 17 "But it growled." / "A scooter."
shot('growled', lines=['t3', 'w4'], set='wall', tint=WT, music='calm', cam=move((520, 1570, 1.66), (520, 1580, 1.76)),
        sn=ease(0.64, 0.68), cone=0.6, glint=0.3, sfx=[(('w4', -0.5), 'scooter')],
        actors=[Actor('whisker', 'sit', at=W_F, look=(0.7, 0.0), eye=0.7, smile=0.5),
                Actor('tiger', 'sit', at=T_F, look=(-0.7, -0.2), brows=0.4, eye=1.05, fur_spiky=0.3)])

# 18 the gold eye is a bottle cap
NUDGE = 2.9
shot('cap', lines=['t4', 'n10'], set='wall', tint=WT, music='playful', cam=move((CAP[0] + 30, 1505, 3.3), (CAP[0] + 50, 1508, 3.7)),
        sn=0.69, cone=0.6, sfx=[(('n10', NUDGE + 1.9), 'ting')],
        glint=lambda tl, d: 0.8 * (1 - smooth((tl - lt('n10') - NUDGE) / 0.3)) + 1.3 * math.exp(-((tl - lt('n10') - NUDGE - 1.9) / 0.22) ** 2),
        cap_roll=after('n10', NUDGE, 0.9),
        cap_tilt=lambda tl, d: 1 - smooth((tl - lt('n10') - NUDGE) / 0.9) * (1 - 0.25 * math.exp(-(tl - lt('n10') - NUDGE - 0.9) * 3) * abs(math.sin((tl - lt('n10') - NUDGE) * 9))),
        props_front=[P('paw', lambda tl, d: CAP[0] - 190 + 172 * smooth((tl - lt('n10') - NUDGE + 1.3) / 1.2) - 60 * smooth((tl - lt('n10') - NUDGE - 1.4) / 1.0),
                       CAP[1] + 6, 1.0)])

# 19 heart to heart by the wall
shot('silly', lines=['t5'], set='wall', tint=WT, music='calm', cam=move((520, 1650, 1.8), (530, 1650, 1.95)), sn=0.7, cone=0.6,
     actors=[Actor('whisker', 'sit', at=W_F, look=TO_R, eye=0.75, brows=-0.4), Actor('tiger', 'sit', at=T_F, look=(0.1, 0.8), eye=0.85, **SAD)])
shot('brave', lines=['w5'], post=0.5, set='wall', tint=WT, cam=move((520, 1650, 1.9), (510, 1650, 2.05)), sn=ease(0.7, 0.74), cone=0.6,
     actors=[Actor('whisker', 'sit', at=W_F, look=TO_R, eye=0.75, smile=ease(0.2, 1, 4, 6)), Actor('tiger', 'sit', at=T_F, look=ease_look((0.1, 0.8), TO_L, 1.4, 2.4), eye=0.95, brows=-0.5, smile=ease(-1, 0.8, 5, 7))])
# 22 they watch the snail
shot('watch', dur=2.6, set='wall', tint=(1.0, 0.96, 0.96),
        cam=FnCam(lambda tl, d: (LP[0] + 30 - 50 * lerp(0.8, 0.83, tl / d) - 6, LP[1] + 22, lerp(7.6, 6.6, smooth(tl / d)))),
        sn=ease(0.8, 0.83), cone=1.0)

# 23 it got smaller
shot('smaller', lines=['t5b', 'w5b'], gap=0.6, post=0.7, set='wall', tint=WT, music='home', cam=move((520, 1650, 1.85), (520, 1645, 2.0)), sn=ease(0.83, 0.88), cone=0.6,
     actors=[Actor('whisker', 'sit', at=W_F, look=TO_R, eye=ease(0.75, 0.5, 4, 6), smile=1), Actor('tiger', 'sit', at=T_F, look=TO_L, eye=0.95, brows=-0.3, smile=0.7)])

# 24 the following week: Mithu skids in
shot('week', lines=['n11', 'i1'], gap=0.2, fade=True, tod='dusk', music='playful', cam=move((620, 1600, 1.4), (650, 1620, 1.5)), **A,
        sfx=[(0.6, 'footsteps'), (1.7, 'meow')],
        actors=[Actor('whisker', 'curl', at=WC),
                Actor('tiger', 'sit', at=(690, 1795), look=(0.8, 0.0), smile=0.3),
                Actor('mithu', 'run', at=(1250, 1720), to=(900, 1800), move=(0.5, 1.8), then='sit', fur_spiky=1,
                      look=(-0.7, -0.2), mood='alert', eye=1.2, brows=0.6, paw_raise=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 6))])

# 26 Tiger does for Mithu what Whisker did for him
shot('come', lines=['t6'], tod='dusk', post=0.6, music='calm', cam=move((790, 1650, 1.75), (795, 1650, 1.9)), **A,
     actors=[Actor('tiger', 'sit', at=(690, 1795), look=TO_R, eye=0.9, brows=-0.4, smile=0.6),
             Actor('mithu', 'sit', at=(910, 1800), fur_spiky=ease(0.8, 0, 1, 4), look=(-0.7, -0.1), eye=1.1, brows=-0.8, smile=ease(-0.8, 0.3, 3, 5))])

# 27 a shirt on a hanger
shot('shirt', lines=['n13'], pre=0.8, post=1.2, music='playful', set='tailor', tint=(0.9, 0.9, 1.0), fade=True,
        cam=move((540, 1050, 1.12), (540, 960, 1.0)), sfx=[(0.3, 'crickets:8')],
        props_front=[P('catb', 400, 1830, 0.84, char='tiger', turn=after('n13', 5.0, 0.6)),
                     P('catb', 640, 1840, 0.84, char='mithu', turn=-0.5)])

# 28 Tiger, to the children
shot('paw_to_hold', lines=['t7'], pre=0.6, post=4.2, set='wall', tint=WT, fade=True, music='home', cam=move((560, 1640, 1.85), (560, 1600, 1.6)), sn=ease(0.88, 0.92), cone=0.8,
     sfx=[(0.3, 'crickets:12')],
     actors=[Actor('tiger', 'sit', at=(450, 1805), look=EYES, eye=1, brows=-0.2, smile=0.8), Actor('mithu', 'sit', at=(680, 1812), look=lambda tl, d: TO_L if tl < 4 else (0.2, -0.8), eye=1, smile=0.7)])
story_end(EP, 't7')
# 29 closing card over the lamp and its small traveller
shot('end', lines=['w7'], pre=1.0, post=3.5, set='wall', tint=WT, music='wise', cam=move((560, 940, 1.0), (600, 900, 1.08)), sn=ease(0.88, 1.0), cone=0.8,
     glint=0.3, sfx=[(0.5, 'crickets:12')])
soften(EP, 'cliffhanger', 'freeze', 'appear', 'tell', 'big', 'walk', 'still', 'growled', 'cap', 'silly', 'smaller', 'come')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('hold', 'watch', 'smaller', 'monster', 'big'), hold={'paw_to_hold': 2.2, 'end': 1.8})
