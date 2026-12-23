"""Episode 30: What's That Big Thing in the Dark? (was: Front and Back Follow Each Other) (perspectives). Remade 2026-12-22
like season 2: Tiger is hurt that nobody believes him, and finds out that nobody was fibbing. Voices: ElevenLabs.
Episode-specific pieces live here so shared framework code is untouched:
  - set 'dalley': the alley during a power cut (power=1 lights on .. 0 blackout, no moon)
  - set 'ele': the temple end of the lane with the temple elephant. Options: parts= (draw only some parts, for the
    in-the-dark encounters), deco (garlands, cloth), dark + spot (darkness with a soft pool of visibility),
    wall/backs (brick wall with the cats seen from behind), haze, flap/trunk/tailsw/eye overrides.
  - props: catx (any cat as a prop: sit/back/walk with rotation), touch (Tiger's reaching paw), ledge
  - Tiger's kinked tail (patches art._tail in this process only)
  - sounds: breath, rumble, flap, click, crickets:N, birds:N, jingle, hiss
"""
import math, random
import numpy as np
import cairo
import whisker.engine as _eng
import whisker.art as _art
from whisker import score as _sc
from whisker import voices as _vo
from whisker.engine import *
from whisker.remake import *

S = SPOTS

# ------------------------------------------------------------------ cast tweaks (this process only)
_vo.VOICES['kaalu30'] = dict(voice='am_fenrir', speed=1.0, pitch=0.97, formant='shifted',
                             eq='highpass=f=70,equalizer=f=2800:t=q:w=1:g=2', gain_db=1)
CAST['kaalu'] = dict(CAST['kaalu'], voice='kaalu30')      # so Kaalu and Bruno don't sound alike back to back
GINGER = dict(TIGER, body='#d8742a', shade='#a8531c', light='#eea050', stripe='#8a3c12')
CAST['ginger'] = dict(pal=GINGER, voice='bruno', size=1.0, sub='#ffd0a0')

_orig_tail = _art._tail


def _ktail(ctx, P, pts, width, s):
    """Tiger's tail has a kink near the tip (since story 15)."""
    if P is not TIGER:
        return _orig_tail(ctx, P, pts, width, s)
    ex, ey = pts[-1]
    px, py = pts[-2]
    dx, dy = ex - px, ey - py
    n = math.hypot(dx, dy) or 1
    dx, dy = dx / n, dy / n
    a = 1.3
    kx, ky = dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
    L = width * 1.7

    def path():
        ctx.move_to(*pts[0])
        ctx.curve_to(*pts[1], *pts[2], *pts[3])
        if len(pts) > 4:
            ctx.curve_to(*pts[4], *pts[5], *pts[6])
        ctx.line_to(ex + kx * L, ey + ky * L)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for col, w in ((P['line'], width + 8 * s), (P['body'], width)):
        path()
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    ctx.set_dash([10 * s, 18 * s])
    path()
    setc(ctx, P['stripe'])
    ctx.set_line_width(width * 0.9)
    ctx.stroke()
    ctx.set_dash([])


_art._tail = _ktail

EP = Episode(
    id='ep30', title="What's That Big Thing in the Dark?",
    nugget='A snake? A tree? A fan? Ask all your friends!',
    source='Tao Te Ching, chapter 2, and the old Indian tale of the elephant in the dark', tod='night', rain=False, seed=30,
    rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[whispers] Shhh. Listen. Something is breathing in the dark. Something very, very big.'),
    ('co2', 'mithu', "[scared] What is it?"),
    ('co3', 'narrator', '[whispers] Five little cats crept up to touch it. [mysteriously] And every one of them touched something different.'),
    ('n1', 'narrator', '[softly] The night the lights went out, something enormous came and stood at the end of the lane.'),
    ('n2', 'narrator', '[whispers] Nobody could see it. But they could hear it. In... and out. In... and out.'),
    ('n3', 'narrator', '[whispers] So one by one, on their tippy-toes, the cats crept closer.'),
    ('k1a', 'kaalu', "[shouting] It's a snake!"),
    ('k1b', 'kaalu', '[scared] A fat one, hanging down from the sky. It swung at me!'),
    ('b1a', 'bruno', "[grumpily] Rubbish. It's a tree."),
    ('b1b', 'bruno', '[grumpily] I walked right into it. Bonk. Ow.'),
    ('m1a', 'megh', "[excited] No, no! It's a giant fan!"),
    ('m1b', 'megh', '[laughing] It went whoosh, and nearly blew me off the wall!'),
    ('i1a', 'mithu', "[giggling] It's a rope! With a brush on the end!"),
    ('i1b', 'mithu', '[proudly] I bopped it!'),
    ('t1a', 'tiger', "[annoyed] You're all wrong. It's a wall."),
    ('t1b', 'tiger', '[in awe] A big warm wall. I put my paw on it.'),
    ('q1', 'kaalu', '[shouting] Snake!'),
    ('q2', 'bruno', '[shouting] Tree!'),
    ('q3', 'tiger', '[shouting] Wall! I was there!'),
    ('t2', 'tiger', "[upset] Whisker! Nobody believes me!"),
    ('w1', 'whisker', '[gently] Oh, that stings. [softly] You really did feel a wall.'),
    ('t3', 'tiger', "[upset] I did! So they must all be fibbing!"),
    ('w2', 'whisker', "[softly] Hmm. Does Mithu look like she's fibbing?"),
    ('t3b', 'tiger', '[thoughtful] No. [quietly] She looks sad. Like me.'),
    ('w2b', 'whisker', "[warmly] Come up here by me. It's dark for everybody tonight. We'll look together in the morning."),
    ('n4', 'narrator', '[softly] And in the morning, all the cats lined up along the wall. And the sun came up. Slowly. Slowly.'),
    ('n5', 'narrator', '[amazed] Oh! It was an elephant! A great big temple elephant, all dressed in marigolds, and fast asleep on her feet.'),
    ('p1', 'narrator', '[delighted] There was the snake.'),
    ('p2', 'narrator', '[playfully] There were the trees.'),
    ('p3', 'narrator', '[playfully] There was the fan.'),
    ('p4', 'narrator', '[giggling] There was the rope, with a brush on the end.'),
    ('p5', 'narrator', '[softly] And there was the big warm wall. Exactly where Tiger had left it.'),
    ('t4', 'tiger', "[amazed] Nobody was fibbing! [softly] We each had one little bit of her."),
    ('i2', 'mithu', '[shyly] I had the best bit.'),
    ('t5', 'tiger', "[sheepishly] I'm sorry I shouted, Mithu. I was so busy being right, I forgot to ask you."),
    ('w3', 'whisker', '[chuckles] I once hissed at a moustache for a whole week. [warmly] There was a very kind man behind it.'),
    ('t5b', 'tiger', '[laughing] A moustache!'),
    ('t6', 'tiger', "[warmly] Did anybody ever not believe you? [softly] It hurts, doesn't it? Next time, I'm going to say, tell me what you touched."),
    ('w4', 'whisker', "[softly] The world is as big as an elephant, little one. Nobody can hold all of it. That's why we have friends."),
])

NIGHT = (0.02, 0.03, 0.09)


def darkness(ctx, a, spot=None, col=NIGHT):
    """Cover the frame with darkness of strength a. spot=(wx, wy, r0, r1, amin) leaves a soft pool of visibility."""
    if a <= 0.003:
        return
    if spot:
        sx, sy = ctx.user_to_device(spot[0], spot[1])
        k = ctx.user_to_device_distance(1, 0)[0]
    ctx.save()
    ctx.identity_matrix()
    if spot:
        amin = spot[4] if len(spot) > 4 else 0.3
        ctx.set_source(rad_grad(sx, sy, spot[2] * k, spot[3] * k,
                                [(0, (*col, a * amin)), (0.55, (*col, a * (amin + (1 - amin) * 0.55))), (1, (*col, a))]))
    else:
        ctx.set_source_rgba(*col, a)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    ctx.restore()


# ------------------------------------------------------------------ back-view cat + cat-as-prop
def cat_back(ctx, P, x, y, s, t=0.0, turn=0.0):
    sw = math.sin(t * 1.4 + x) * 14 * s
    _ktail(ctx, P, [(x + 40 * s, y - 16 * s), (x + 110 * s, y + 20 * s), (x + 150 * s, y + 50 * s + sw * 0.3),
                    (x + 140 * s + sw, y + 120 * s)], 24 * s, s)
    br = 1 + 0.012 * math.sin(t * 2.1 + x)
    hs = P['head']
    hx, hy = x + turn * 10 * s, y - 232 * s
    shapes = [(x, y - 72 * s, 78 * s, 76 * s * br), (x, y - 150 * s, 54 * s, 66 * s * br)]

    def ears(fill):
        for k in (-1, 1):
            poly(ctx, [(hx + k * 60 * s * hs, hy - 18 * s * hs), (hx + k * 50 * s * hs, hy - 82 * s * hs),
                       (hx + k * 14 * s * hs, hy - 46 * s * hs)])
            if fill:
                setc(ctx, P['body'])
                ctx.fill()
            else:
                setc(ctx, P['line'])
                ctx.set_line_width(8 * s)
                ctx.set_line_join(cairo.LINE_JOIN_ROUND)
                ctx.stroke()
    for ex, ey, rx, ry in shapes + [(hx, hy, 66 * s * hs, 56 * s * hs)]:
        ellipse(ctx, ex, ey, rx, ry)
        setc(ctx, P['line'])
        ctx.set_line_width(8 * s)
        ctx.stroke()
    ears(False)
    for ex, ey, rx, ry in shapes:
        ellipse(ctx, ex, ey, rx, ry)
        setc(ctx, P['body'])
        ctx.fill()
    ctx.save()
    ellipse(ctx, x, y - 72 * s, 78 * s, 76 * s * br)
    ctx.clip()
    setc(ctx, P['shade'], 0.8)
    ellipse(ctx, x, y - 6 * s, 90 * s, 34 * s)
    ctx.fill()
    ctx.restore()
    if P.get('stripe'):
        setc(ctx, P['stripe'])
        ctx.set_line_width(9 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(4):
            yy = y - (60 + k * 34) * s
            w = (58 - k * 9) * s
            ctx.move_to(x - w, yy)
            ctx.curve_to(x - w * 0.4, yy + 12 * s, x + w * 0.4, yy + 12 * s, x + w, yy)
            ctx.stroke()
    ears(True)
    ellipse(ctx, hx, hy, 66 * s * hs, 56 * s * hs)
    setc(ctx, P['body'])
    ctx.fill()
    if P.get('stripe'):
        setc(ctx, P['stripe'])
        ctx.set_line_width(8 * s)
        for k in (-1, 0, 1):
            ctx.move_to(hx + k * 20 * s, hy - 48 * s * hs)
            ctx.line_to(hx + k * 16 * s, hy - 14 * s * hs)
            ctx.stroke()
    setc(ctx, P['light'], 0.7)
    for k in (-1, 1):
        ellipse(ctx, hx + k * 50 * s * hs, hy + 16 * s * hs, 12 * s, 9 * s)
        ctx.fill()


def catx(ctx, x, y, s=1.0, t=0.0, char='tiger', pose='sit', rot=0.0, face=1, phase=0.0, **kw):
    P = CAST[char]['pal']
    s = s * CAST[char]['size']
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    if pose == 'sit':
        cat_sit(ctx, P, 0, 0, s, t, **kw)
    elif pose == 'back':
        cat_back(ctx, P, 0, 0, s, t, **kw)
    else:
        cat_walk(ctx, P, 0, 0, s, t, phase=phase, face=face, **kw)
    ctx.restore()


def touch(ctx, x, y, s=1.0, t=0.0, reach=1.0):
    """Tiger's front leg reaching up to press a paw on something. (x, y) = shoulder."""
    P = TIGER
    ex, ey = x + 34 * s * reach, y - 120 * s * reach
    for col, w in ((P['line'], 34 * s), (P['body'], 26 * s)):
        ctx.move_to(x, y)
        ctx.curve_to(x + 4 * s, y - 50 * s * reach, x + 24 * s * reach, y - 90 * s * reach, ex, ey)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    ellipse(ctx, ex, ey - 4 * s, 19 * s, 15 * s)
    fill_stroke(ctx, P['white'], 3.5 * s, P['line'])
    if reach > 0.9:
        ctx.set_source(rad_grad(ex, ey, 4, 150 * s, [(0, (1, 0.72, 0.4, 0.22 + 0.08 * math.sin(t * 1.1))), (1, (1, 0.6, 0.3, 0))]))
        ellipse(ctx, ex, ey, 150 * s, 150 * s)
        ctx.fill()


def ledge(ctx, x, y, s=1.0, t=0.0, w=600):
    """Top of a wall for a cat to stand on. (x, y) = top-left corner."""
    ctx.rectangle(x, y, w, 900)
    setc(ctx, '#7a5648')
    ctx.fill()
    rnd = random.Random(4)
    for r in range(16):
        yy = y + 22 + r * 44
        off = 0 if r % 2 else 48
        for c in range(-1, int(w / 96) + 2):
            xx = x + c * 96 + off
            if xx + 90 < x or xx > x + w:
                continue
            ctx.rectangle(max(xx, x), yy, min(90, x + w - max(xx, x)), 38)
            setc(ctx, mix('#8f5f4a', '#a8705a', rnd.random()))
            ctx.fill()
    ctx.rectangle(x - 10, y - 8, w + 20, 30)
    fill_stroke(ctx, '#b9a08c', 4)


PROPS.update(catx=catx, touch=touch, ledge=ledge)

# ------------------------------------------------------------------ the elephant
SKIN, SKIN_D, SKIN_L, ELINE = '#8f8c97', '#5c5966', '#b6b2ba', (0.15, 0.13, 0.17)
ALL = ('tail', 'far', 'body', 'near', 'head', 'ear', 'trunk')


def _wr(ctx, rnd, n, x0, y0, x1, y1, a=0.2, L=44, vert=False, lw=2.2):
    setc(ctx, ELINE, a)
    ctx.set_line_width(lw)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for _ in range(n):
        x, y, l = rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(0.45, 1) * L
        ctx.move_to(x, y)
        if vert:
            ctx.curve_to(x + rnd.uniform(-8, 8), y + l * .3, x + rnd.uniform(-8, 8), y + l * .7, x + rnd.uniform(-4, 4), y + l)
        else:
            ctx.curve_to(x + l * .3, y + rnd.uniform(-7, 7), x + l * .7, y + rnd.uniform(-7, 7), x + l, y + rnd.uniform(-3, 3))
        ctx.stroke()


def _body_path(ctx):
    ctx.move_to(-270, -560)
    ctx.curve_to(-200, -655, -40, -672, 80, -652)
    ctx.curve_to(220, -632, 345, -600, 368, -470)
    ctx.curve_to(385, -380, 372, -290, 330, -240)
    ctx.curve_to(200, -203, -100, -203, -210, -250)
    ctx.curve_to(-292, -300, -312, -420, -270, -560)
    ctx.close_path()


def _leg(ctx, x0, x1, top, far=False, nails=True, deco=0.0, seed=1):
    ctx.move_to(x0, top)
    ctx.line_to(x0 + 8, -42)
    ctx.curve_to(x0 - 8, -6, x0 - 2, 0, x0 + 12, 0)
    ctx.line_to(x1 - 12, 0)
    ctx.curve_to(x1 + 2, 0, x1 + 8, -6, x1 - 8, -42)
    ctx.line_to(x1, top)
    path = ctx.copy_path()
    if far:
        setc(ctx, mix(SKIN_D, '#3c3a46', 0.45))
    else:
        ctx.set_source(lin_grad(x0, 0, x1, 0, [(0, SKIN_L), (0.4, SKIN), (1, SKIN_D)]))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    rnd = random.Random(seed)
    _wr(ctx, rnd, 26, x0 + 8, top, x1 - 8, -90, a=0.26 if not far else 0.15, L=90, vert=True)
    setc(ctx, ELINE, 0.3)
    ctx.set_line_width(3)
    for yy in (-178, -160, -142):       # knee folds
        ctx.move_to(x0 + 6, yy)
        ctx.curve_to(x0 + 30, yy + 10, x1 - 30, yy + 10, x1 - 6, yy)
        ctx.stroke()
    if nails:
        n = 4
        for k in range(n):
            cx = x0 + 18 + (x1 - x0 - 36) * k / (n - 1)
            ellipse(ctx, cx, -2, 12, 16)
            setc(ctx, '#e9dcc6' if not far else '#8f8880')
            ctx.fill_preserve()
            setc(ctx, ELINE, 0.6)
            ctx.set_line_width(2)
            ctx.stroke()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, ELINE)
    ctx.set_line_width(5)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    if deco > 0.5 and not far:
        ctx.rectangle(x0 + 2, -74, x1 - x0 - 4, 14)
        fill_stroke(ctx, '#e6b23c', 2.5)
        for k in range(5):
            cx = x0 + 12 + (x1 - x0 - 24) * k / 4
            ellipse(ctx, cx, -52, 7, 8)
            fill_stroke(ctx, '#f2cc5a', 2)


def _trunk(ctx, sway, ext):
    L_, R_ = [], []
    us = [-ext + k * 0.035 for k in range(int((1 + ext) / 0.035) + 2)]
    us = [min(u, 1.0) for u in us]

    def c(u):
        uu = max(u, 0)
        x = -418 - 46 * math.sin(uu * math.pi * 0.85) + sway * uu * uu * 120 + (max(0, uu - 0.8) / 0.2) ** 2 * 44
        return x, -455 + u * 405
    for u in us:
        x, y = c(u)
        x2, y2 = c(u + 0.01)
        dx, dy = x2 - x, y2 - y
        n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n, dx / n
        w = (104 - 62 * max(u, 0)) / 2
        L_.append((x + nx * w, y + ny * w))
        R_.append((x - nx * w, y - ny * w))
    poly(ctx, L_ + R_[::-1])
    ctx.set_source(lin_grad(-490, 0, -350, 0, [(0, SKIN_L), (0.45, SKIN), (1, SKIN_D)]))
    ctx.fill()
    setc(ctx, ELINE, 0.38)
    ctx.set_line_width(2.6)
    for k in range(2, len(us) - 1):
        (ax, ay), (bx, by) = L_[k], R_[k]
        ctx.move_to(ax, ay)
        ctx.curve_to(lerp(ax, bx, .3), lerp(ay, by, .3) + 9, lerp(ax, bx, .7), lerp(ay, by, .7) + 9, bx, by)
        ctx.stroke()
    for side in (L_, R_):
        ctx.move_to(*side[0])
        for p in side[1:]:
            ctx.line_to(*p)
        setc(ctx, ELINE)
        ctx.set_line_width(5)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke()
    (ax, ay), (bx, by) = L_[-1], R_[-1]
    ellipse(ctx, (ax + bx) / 2, (ay + by) / 2, abs(bx - ax) / 2 + 3, 9)
    fill_stroke(ctx, '#b9939a', 4, ELINE)


def _flowers(ctx, pts, r, t=0.0):
    for k, (x, y) in enumerate(pts):
        ellipse(ctx, x, y, r, r)
        setc(ctx, '#f39a1c' if k % 2 else '#f7c82e')
        ctx.fill_preserve()
        setc(ctx, '#b9600c')
        ctx.set_line_width(2)
        ctx.stroke()
        ellipse(ctx, x, y, r * 0.38, r * 0.38)
        setc(ctx, '#d9780f' if k % 2 else '#eaa51a')
        ctx.fill()


def elephant(ctx, x, y, s=1.0, t=0.0, parts=ALL, deco=1.0, trunk=None, flap=None, tailsw=None, eye=0.0, nails=True,
             ext=0.12):
    """Temple elephant, side view, facing left. (x, y) = ground under the middle of the body."""
    sway = 0.5 * math.sin(t * 0.8) if trunk is None else trunk
    flap = max(0.0, math.sin(t * 1.15)) ** 3 * 0.8 if flap is None else flap
    tsw = math.sin(t * 1.5) * 0.35 if tailsw is None else tailsw
    br = 1 + 0.012 * math.sin(t * 1.25)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if 'tail' in parts:
        ex, ey = 384 + tsw * 120, -196
        top = -540 if parts == ALL else -1200
        for col, w in ((ELINE, 26), (SKIN, 17)):
            ctx.move_to(350, top)
            if parts != ALL:
                ctx.line_to(350, -540)
            ctx.curve_to(402, -470, 398 + tsw * 50, -320, ex, ey)
            setc(ctx, col)
            ctx.set_line_width(w)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
        ctx.set_dash([5, 13])
        ctx.move_to(350, top)
        if parts != ALL:
            ctx.line_to(350, -540)
        ctx.curve_to(402, -470, 398 + tsw * 50, -320, ex, ey)
        setc(ctx, ELINE, 0.45)
        ctx.set_line_width(15)
        ctx.set_line_cap(cairo.LINE_CAP_BUTT)
        ctx.stroke()
        ctx.set_dash([])
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        rnd = random.Random(6)
        for k in range(22):
            a = math.pi / 2 + (k - 10.5) * 0.045 - tsw * 0.5
            l = rnd.uniform(70, 110)
            ctx.move_to(ex + (k - 10.5) * 1.1, ey - 8)
            ctx.curve_to(ex + math.cos(a) * l * .4 + (k - 10.5) * 1.5, ey + l * .35, ex + math.cos(a) * l * .8, ey + l * .7,
                         ex + math.cos(a) * l + (k - 10.5) * 2.2, ey + math.sin(a) * l)
            setc(ctx, mix('#221f28', '#4a4450', rnd.random()))
            ctx.set_line_width(rnd.uniform(3, 5.5))
            ctx.stroke()
    if 'far' in parts:
        _leg(ctx, -168, -72, -330, far=True, nails=nails, seed=2)
        _leg(ctx, 128, 226, -330, far=True, nails=nails, seed=3)
    if 'body' in parts:
        ctx.save()
        ctx.translate(0, -430)
        ctx.scale(1, br)
        ctx.translate(0, 430)
        _body_path(ctx)
        path = ctx.copy_path()
        ctx.set_source(lin_grad(0, -670, 0, -200, [(0, SKIN_L), (0.4, SKIN), (1, SKIN_D)]))
        ctx.fill()
        ctx.save()
        ctx.append_path(path)
        ctx.clip()
        rnd = random.Random(8)
        _wr(ctx, rnd, 120, -300, -660, 340, -220, a=0.2, L=60)
        _wr(ctx, rnd, 40, -300, -560, 340, -260, a=0.14, L=70, vert=True)
        ctx.set_source(rad_grad(40, -330, 20, 330, [(0, (0.15, 0.13, 0.2, 0.0)), (1, (0.15, 0.13, 0.2, 0.22))]))
        ctx.paint()
        if deco > 0.5:
            poly(ctx, [(64, -720), (290, -720), (290, -478), (276, -458), (78, -458), (64, -478)])
            cp = ctx.copy_path()
            setc(ctx, '#b3283a')
            ctx.fill()
            setc(ctx, '#ebb944')
            ctx.rectangle(64, -482, 226, 16)
            ctx.rectangle(64, -720, 16, 250)
            ctx.rectangle(274, -720, 16, 250)
            ctx.fill()
            for i in range(4):
                for j in range(4):
                    cx, cy = 106 + i * 48, -640 + j * 40 + (i % 2) * 20
                    poly(ctx, [(cx, cy - 11), (cx + 9, cy), (cx, cy + 11), (cx - 9, cy)])
                    setc(ctx, '#f3cf6a')
                    ctx.fill()
            ctx.append_path(cp)
            setc(ctx, ELINE)
            ctx.set_line_width(4)
            ctx.stroke()
            setc(ctx, (1, 0.85, 0.6, 0.5))          # dawn light along the back
            ctx.set_line_width(16)
            ctx.move_to(-270, -560)
            ctx.curve_to(-200, -655, -40, -672, 80, -652)
            ctx.curve_to(220, -632, 345, -600, 368, -470)
            ctx.stroke()
        ctx.restore()
        ctx.append_path(path)
        setc(ctx, ELINE)
        ctx.set_line_width(5.5)
        ctx.stroke()
        if deco > 0.5:
            for k in range(8):
                cx = 80 + k * 28
                ctx.move_to(cx, -458)
                ctx.line_to(cx, -444)
                setc(ctx, '#8a5a1a')
                ctx.set_line_width(2)
                ctx.stroke()
                ellipse(ctx, cx, -438 + math.sin(t * 2 + k) * 1.5, 7, 8)
                fill_stroke(ctx, '#f2cc5a', 2)
            _flowers(ctx, [(lerp(-150, -30, k / 25) - 26 * math.sin(math.pi * k / 25),
                            -655 + 350 * math.sin(math.pi * k / 25) ** 0.8 + (10 if k in (0, 25) else 0)) for k in range(26)], 15)
        ctx.restore()
    if 'near' in parts or 'legF' in parts:
        top = -330 if 'near' in parts else -1200
        _leg(ctx, -252, -142, top, nails=nails, deco=deco, seed=4)
        if 'near' in parts:
            _leg(ctx, 206, 322, -330, nails=nails, deco=0, seed=5)
    if 'head' in parts:
        ellipse(ctx, -300, -392, 62, 40)       # lower jaw
        fill_stroke(ctx, SKIN_D, 5, ELINE)
        shapes = [(-335, -505, 128, 150), (-345, -628, 88, 58)]
        for sx, sy, rx, ry in shapes:
            ellipse(ctx, sx, sy, rx, ry)
            setc(ctx, ELINE)
            ctx.set_line_width(11)
            ctx.stroke()
        for sx, sy, rx, ry in shapes:
            ellipse(ctx, sx, sy, rx, ry)
            ctx.set_source(lin_grad(0, -690, 0, -360, [(0, SKIN_L), (0.5, SKIN), (1, SKIN_D)]))
            ctx.fill()
        ctx.save()
        ellipse(ctx, -335, -505, 126, 148)
        ctx.clip()
        _wr(ctx, random.Random(12), 34, -460, -640, -220, -380, a=0.2, L=40)
        ctx.restore()
        if deco > 0.5:
            for k in range(9):                 # painted festival dots
                a = math.pi * (1.05 + k * 0.1)
                ellipse(ctx, -392 + math.cos(a) * 46, -528 + math.sin(a) * 40, 5.5, 5.5)
                setc(ctx, '#fff4e0' if k % 2 else '#f06a8a')
                ctx.fill()
            poly(ctx, [(-352, -668), (-336, -640), (-352, -606), (-368, -640)])
            fill_stroke(ctx, '#e8483a', 2.5)
            ellipse(ctx, -352, -640, 7, 7)
            setc(ctx, '#ffe9a8')
            ctx.fill()
            _flowers(ctx, [(lerp(-452, -262, k / 13), lerp(-572, -652, k / 13) + 30 * math.sin(math.pi * k / 13)) for k in range(14)], 10.5)
    if 'ear' in parts:
        ctx.save()
        ctx.translate(-262, 0)
        ctx.scale(1 - 0.62 * flap, 1 + 0.03 * flap)
        ctx.translate(262, 0)
        ctx.move_to(-262, -612)
        ctx.curve_to(-165, -648, -112, -565, -122, -470)
        ctx.curve_to(-130, -385, -190, -340, -228, -368)
        ctx.curve_to(-266, -398, -270, -500, -262, -612)
        ctx.close_path()
        path = ctx.copy_path()
        ctx.set_source(lin_grad(-270, 0, -120, 0, [(0, SKIN), (0.6, mix(SKIN, SKIN_L, 0.6)), (1, SKIN_L)]))
        ctx.fill()
        ctx.save()
        ctx.append_path(path)
        ctx.clip()
        rnd = random.Random(14)
        for _ in range(46):
            px, py = rnd.uniform(-240, -115), rnd.uniform(-470, -345)
            setc(ctx, '#dba9a2', 0.55)
            ellipse(ctx, px, py, rnd.uniform(3, 8), rnd.uniform(3, 7))
            ctx.fill()
        setc(ctx, ELINE, 0.3)
        ctx.set_line_width(2.4)
        for k in range(6):
            ctx.move_to(-255, -590 + k * 14)
            ctx.curve_to(-215, -560 + k * 30, -175, -520 + k * 26, -135 - k * 8, -520 + k * 34)
            ctx.stroke()
        ctx.restore()
        ctx.append_path(path)
        setc(ctx, ELINE)
        ctx.set_line_width(5)
        ctx.stroke()
        ctx.restore()
    if 'trunk' in parts:
        _trunk(ctx, sway, ext)
    if 'head' in parts:
        ex, ey = -394, -530
        if eye > 0.3:
            ellipse(ctx, ex, ey, 11, 9 * eye)
            setc(ctx, '#2a2024')
            ctx.fill()
            ellipse(ctx, ex - 3, ey - 3, 3, 3)
            setc(ctx, '#ffffff')
            ctx.fill()
        setc(ctx, ELINE)
        ctx.set_line_width(4)
        ctx.arc(ex, ey - 6, 15, 0.25, math.pi - 0.25)
        ctx.stroke()
        for k in (-1, 0, 1):
            ctx.move_to(ex + k * 9, ey + 8)
            ctx.line_to(ex + k * 12, ey + 15)
            ctx.set_line_width(2.5)
            ctx.stroke()
    ctx.restore()


def keeper(ctx, x, y, s=1.0, t=0.0):
    """The mahout asleep on a mat, wrapped in a shawl."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    poly(ctx, [(-150, 6), (140, -2), (160, 26), (-140, 34)])
    fill_stroke(ctx, '#c9a66a', 3)
    br = 1 + 0.03 * math.sin(t * 1.4)
    ctx.save()
    ctx.scale(1, br)
    ctx.move_to(-110, 10)
    ctx.curve_to(-100, -52, -10, -62, 60, -40)
    ctx.curve_to(110, -26, 140, -4, 138, 14)
    ctx.close_path()
    fill_stroke(ctx, '#7a4a3a', 3.5)
    setc(ctx, '#d9b25a')
    ctx.set_line_width(4)
    for k in range(5):
        ctx.move_to(-70 + k * 40, -40 + abs(k - 1.5) * 5)
        ctx.line_to(-66 + k * 42, 8)
        ctx.stroke()
    ctx.restore()
    ellipse(ctx, -128, -16, 30, 20)          # bundle pillow
    fill_stroke(ctx, '#b9b0a0', 3)
    ellipse(ctx, -118, -34, 21, 19)          # head
    fill_stroke(ctx, '#b07a52', 3)
    ctx.arc(-118, -40, 22, math.pi * 0.95, math.pi * 2.05)
    ctx.close_path()
    fill_stroke(ctx, '#f2ead8', 3)             # turban
    setc(ctx, LINE)
    ctx.set_line_width(2)
    ctx.arc(-112, -30, 5, 0.2, math.pi - 0.2)
    ctx.stroke()
    ctx.restore()


def temple_bg(ctx, t, dawn=1.0):
    cn = ('#04060e', '#080d1e', '#0e172e', '#141d36')
    cd = ('#56648f', '#b79aa8', '#f3b88e', '#ffe3ae')
    c = [mix(a, b, dawn) for a, b in zip(cn, cd)]
    ctx.rectangle(-600, -800, 2300, 2100)
    ctx.set_source(lin_grad(0, -100, 0, 1100, [(0, c[0]), (0.45, c[1]), (0.8, c[2]), (1, c[3])]))
    ctx.fill()
    rnd = random.Random(2)
    for _ in range(90):
        a = rnd.uniform(0.3, 0.95) * (1 - dawn) * (0.7 + 0.3 * math.sin(t * 2 + rnd.random() * 9))
        px, py = rnd.uniform(-200, 1280), rnd.uniform(-300, 800)
        if a > 0.02:
            setc(ctx, (1, 1, 0.92, a))
            ellipse(ctx, px, py, 2.2, 2.2)
            ctx.fill()
    if dawn > 0.05:
        ctx.set_source(rad_grad(120, 980, 10, 760, [(0, (1, 0.93, 0.75, 0.85 * dawn)), (0.35, (1, 0.75, 0.5, 0.35 * dawn)), (1, (1, 0.7, 0.5, 0))]))
        ctx.paint()
        rnd = random.Random(5)
        for k in range(6):
            cx = (rnd.uniform(-100, 1180) + t * rnd.uniform(3, 7)) % 1400 - 160
            cy = rnd.uniform(120, 520)
            for j in range(5):
                setc(ctx, mix('#e8a9a0', '#ffe9d0', rnd.random()), 0.3 * dawn)
                ellipse(ctx, cx + j * 40 - 80, cy + rnd.uniform(-10, 10), rnd.uniform(50, 90), rnd.uniform(14, 22))
                ctx.fill()
    # side houses
    for x0, w, top, col in ((-400, 560, 610, '#b08a7c'), (900, 700, 560, '#9c8580')):
        ctx.rectangle(x0, top, w, 700)
        fill_stroke(ctx, col, 4)
        for r in range(3):
            for k in range(3):
                wx = x0 + 60 + k * 150 + (0 if x0 > 0 else 180)
                ctx.rectangle(wx, top + 60 + r * 150, 54, 78)
                fill_stroke(ctx, '#3a3238', 3)
    # shikhara
    ctx.move_to(196, 800)
    ctx.curve_to(212, 560, 272, 372, 330, 296)
    ctx.curve_to(388, 372, 448, 560, 464, 800)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source(lin_grad(196, 0, 464, 0, [(0, '#e0b88e'), (0.5, '#d2a67c'), (1, '#b2855f')]))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    setc(ctx, (0.35, 0.22, 0.14, 0.45))
    ctx.set_line_width(4)
    for k in range(12):
        yy = 340 + k * 40
        ctx.move_to(180, yy)
        ctx.curve_to(280, yy + 14, 380, yy + 14, 480, yy)
        ctx.stroke()
    for xx in (290, 330, 370):
        ctx.move_to(xx, 300)
        ctx.line_to(330 + (xx - 330) * 2.6, 800)
        ctx.stroke()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, LINE)
    ctx.set_line_width(4.5)
    ctx.stroke()
    ellipse(ctx, 330, 296, 40, 15)
    fill_stroke(ctx, '#c4935f', 4)
    ellipse(ctx, 330, 270, 13, 14)
    fill_stroke(ctx, '#e6b23c', 3)
    ctx.move_to(330, 256)
    ctx.line_to(330, 190)
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    fl = math.sin(t * 2.4) * 6
    poly(ctx, [(330, 192), (392, 204 + fl), (330, 226)])
    fill_stroke(ctx, '#f08a24', 2.5)
    # hall
    ctx.rectangle(70, 812, 940, 460)
    ctx.set_source(lin_grad(0, 812, 0, 1260, [(0, '#e6c8a2'), (1, '#c9a27c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(50, 790, 980, 28)
    fill_stroke(ctx, '#b98a62', 4)
    for px in (110, 300, 500, 700, 900):
        ctx.rectangle(px, 818, 44, 440)
        fill_stroke(ctx, '#d6b08a', 3)
    ctx.rectangle(590, 930, 150, 330)
    ctx.arc(665, 930, 75, math.pi, 2 * math.pi)
    fill_stroke(ctx, '#2e2226', 4)
    # marigold toran along the cornice, pennants
    pts = []
    for k in range(64):
        f = k / 63
        pts.append((70 + f * 940, 832 + 26 * abs(math.sin(f * math.pi * 6))))
    _flowers(ctx, pts, 8.5)
    cols = ['#e8483a', '#f2b33a', '#2f9a7a', '#e86a9a', '#3a7ac4']
    for (xa, ya, xb, yb) in ((464, 600, 1180, 470), (196, 600, -200, 500)):
        ctx.move_to(xa, ya)
        ctx.curve_to(lerp(xa, xb, .3), ya + 70, lerp(xa, xb, .7), yb + 70, xb, yb)
        setc(ctx, (0.2, 0.15, 0.15, 0.9))
        ctx.set_line_width(2.5)
        ctx.stroke()
        for k in range(1, 13):
            f = k / 13
            px = (1 - f) ** 3 * xa + 3 * (1 - f) ** 2 * f * lerp(xa, xb, .3) + 3 * (1 - f) * f * f * lerp(xa, xb, .7) + f ** 3 * xb
            py = (1 - f) ** 3 * ya + 3 * (1 - f) ** 2 * f * (ya + 70) + 3 * (1 - f) * f * f * (yb + 70) + f ** 3 * yb
            sw = math.sin(t * 2 + k) * 4
            poly(ctx, [(px - 15, py), (px + 15, py), (px + sw, py + 38)])
            fill_stroke(ctx, cols[k % 5], 2)
    # ground
    ctx.rectangle(-600, 1240, 2300, 900)
    ctx.set_source(lin_grad(0, 1240, 0, 1900, [(0, '#b39a86'), (0.4, '#8a7466'), (1, '#4a3e3a')]))
    ctx.fill()
    rnd = random.Random(9)
    for _ in range(120):
        yy = 1250 + rnd.random() ** 1.5 * 400
        setc(ctx, mix('#6a584e', '#bca590', rnd.random()), 0.45)
        ellipse(ctx, rnd.uniform(-100, 1180), yy, rnd.uniform(14, 44), rnd.uniform(4, 10))
        ctx.fill()


def brick_wall(ctx, top):
    ctx.rectangle(-300, top, 1700, 900)
    setc(ctx, '#6e4a40')
    ctx.fill()
    rnd = random.Random(3)
    for r in range(12):
        yy = top + 24 + r * 46
        for c in range(-3, 14):
            xx = c * 104 + (52 if r % 2 else 0)
            ctx.rectangle(xx, yy, 98, 40)
            setc(ctx, mix('#8a5644', '#a96e56', rnd.random()))
            ctx.fill()
    ctx.rectangle(-300, top - 10, 1700, 34)
    ctx.set_source(lin_grad(0, top - 10, 0, top + 24, [(0, '#cdb6a0'), (1, '#a48c78')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()


EX, EY = 575, 1280        # where the elephant stands
WALL = 1500               # top of the cats' wall
BACKS = [('bruno', 118, 0.92), ('kaalu', 285, 0.86), ('megh', 432, 0.9), ('whisker', 592, 0.92), ('tiger', 768, 0.92), ('mithu', 915, 0.8)]


def ele_set(ctx, t, tl, d, s, ep, parts=None, deco=1.0, dark=0.0, spot=None, bgdim=0.0, wall=False, backs=False, haze=0.0,
            dawn=1.0, trunk=None, flap=None, tailsw=None, eye=0.0, side=False, bg=True, sleeper=True,
            props_back=(), props_front=()):
    if bg:
        temple_bg(ctx, t, dawn)
    else:
        ctx.rectangle(-600, -800, 2300, 3200)
        setc(ctx, '#0a0f20')
        ctx.fill()
    if bgdim:
        ctx.rectangle(-600, -800, 2300, 3200)
        setc(ctx, (*NIGHT, bgdim))
        ctx.fill()
    if side:
        br = 1 + 0.018 * math.sin(t * 1.25)
        ctx.save()
        ctx.translate(540, 1300)
        ctx.scale(1, br)
        ctx.translate(-540, -1300)
        ctx.move_to(-200, 1340)
        ctx.line_to(-200, 760)
        ctx.curve_to(100, 520, 800, 470, 1300, 640)
        ctx.line_to(1300, 1340)
        ctx.close_path()
        path = ctx.copy_path()
        ctx.set_source(lin_grad(0, 520, 0, 1340, [(0, SKIN_L), (0.4, SKIN), (1, SKIN_D)]))
        ctx.fill()
        ctx.save()
        ctx.append_path(path)
        ctx.clip()
        rnd = random.Random(8)
        _wr(ctx, rnd, 200, -100, 560, 1180, 1320, a=0.24, L=90, lw=3)
        _wr(ctx, rnd, 70, -100, 600, 1180, 1250, a=0.16, L=110, vert=True, lw=3)
        ctx.restore()
        ctx.restore()
    else:
        if parts is None:       # soft ground shadow
            ellipse(ctx, EX + 20, EY + 4, 440, 34)
            setc(ctx, (0.1, 0.07, 0.1, 0.32))
            ctx.fill()
        elephant(ctx, EX, EY, 1.0, t, parts=ALL if parts is None else parts, deco=deco, trunk=trunk, flap=flap,
                 tailsw=tailsw, eye=eye, nails=parts is None, ext=0.12 if parts is None else 2.0)
    if sleeper and parts is None and not side:
        keeper(ctx, 905, 1352, 0.72, t)
    draw_props(ctx, props_back, tl, t, d)
    if haze:
        ctx.rectangle(-600, -800, 2300, 3200)
        setc(ctx, (1, 0.9, 0.78, haze))
        ctx.fill()
    if wall:
        brick_wall(ctx, WALL)
        if backs:
            for ch, bx, sc in BACKS:
                cat_back(ctx, CAST[ch]['pal'], bx, WALL - 6, sc * CAST[ch]['size'], t,
                         turn=math.sin(t * 0.5 + bx) * 0.6)
    for a in s.actors:
        a.draw(ctx, tl, t, d, ep)
    draw_props(ctx, props_front, tl, t, d)
    darkness(ctx, dark, spot)
    if dawn > 0.05 and dark < 0.5 and bg:
        sx, sy = ctx.user_to_device(60, 900)
        ctx.save()
        ctx.identity_matrix()
        ctx.set_source(rad_grad(sx, sy, 10, 1500, [(0, (1, 0.85, 0.6, 0.20 * dawn * (1 - dark))), (1, (1, 0.8, 0.6, 0))]))
        ctx.paint()
        ctx.restore()


# ------------------------------------------------------------------ the alley in a power cut
def dalley(ctx, t, tl, d, s, ep, power=0.0, props_back=(), props_front=(), deep=0.5):
    ctx.rectangle(-400, -600, 1900, 1800)
    ctx.set_source(lin_grad(0, -200, 0, 1000, [(0, '#070b1e'), (0.5, '#121a3c'), (1, '#2a2c56')]))
    ctx.fill()
    rnd = random.Random(1)
    for _ in range(70):
        setc(ctx, (1, 1, 0.9, rnd.uniform(0.3, 0.9) * (0.7 + 0.3 * math.sin(t * 2 + rnd.random() * 9))))
        ellipse(ctx, rnd.uniform(0, 1080), rnd.uniform(-100, 760), 2, 2)
        ctx.fill()
    # far end of the lane: dark roofs and the temple spire
    rnd = random.Random(11)
    x = 380
    while x < 700:
        w, h = rnd.uniform(40, 80), rnd.uniform(140, 330)
        ctx.rectangle(x, 1000 - h, w, h)
        setc(ctx, mix('#1c2040', '#2a2c50', rnd.random()))
        ctx.fill()
        for _ in range(3):
            wx, wy = x + rnd.uniform(5, w - 12), 1000 - rnd.uniform(30, h - 20)
            if power > 0.5:
                setc(ctx, '#ffe6a0', 0.85)
                ctx.rectangle(wx, wy, 6, 9)
                ctx.fill()
        x += w - 6
    ctx.move_to(506, 760)
    ctx.curve_to(520, 660, 536, 610, 548, 570)
    ctx.curve_to(560, 610, 576, 660, 590, 760)
    ctx.close_path()
    setc(ctx, '#23264a')
    ctx.fill()
    ground(ctx, t, 0.3)
    walls(ctx, t, lerp(0.27, 1.0, power))
    if power < 0.5:
        wall_quad(ctx, 1, 0.18, 0.30, 0.66, 0.80)
        setc(ctx, '#24242c')
        ctx.fill()
    wires(ctx, t)
    street_lamp(ctx, t, power)
    scrap_pile(ctx, 612, 1062, 0.42)
    crate(ctx, 250, 1280, 70, 60)
    crate(ctx, 262, 1222, 54, 50, '#b98a5a')
    dustbin(ctx, 150, 1360, 0.75)
    tea_stall(ctx, 880, 1330, 0.78, t)
    cardboard(ctx)
    draw_props(ctx, props_back, tl, t, d)
    drum(ctx, 120, 1720, 1.05)
    darkness(ctx, (1 - power) * deep)
    for a in s.actors:
        a.draw(ctx, tl, t, d, ep)
    draw_props(ctx, props_front, tl, t, d)
    darkness(ctx, (1 - power) * 0.2)


_orig_draw_set = _eng.draw_set


def _draw_set(ctx, ep, s, tl, tg):
    if s.set not in ('ele', 'dalley'):
        return _orig_draw_set(ctx, ep, s, tl, tg)
    kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items() if k not in ('props_back', 'props_front')}
    kw.pop('tod', None)
    kw.pop('rain', None)
    fn = ele_set if s.set == 'ele' else dalley
    fn(ctx, tg, tl, s.dur, s, ep, props_back=s.setkw.get('props_back', ()), props_front=s.setkw.get('props_front', ()), **kw)


_eng.draw_set = _draw_set

# ------------------------------------------------------------------ episode sounds
if not getattr(_sc.Mix, '_ep30', False):
    _orig_sfx = _sc.Mix.sfx_at

    def _sfx(self, t, name):
        SR, lp = _sc.SR, _sc.lp
        r = self.rng
        arg = None
        if ':' in name:
            name, arg = name.split(':')
            arg = float(arg)
        if name == 'breath':
            m = int(4.2 * SR)
            tm = np.arange(m) / SR
            n = lp(lp(r.standard_normal(m), 520), 700)
            env = 0.45 * np.sin(np.pi * np.clip(tm / 1.7, 0, 1)) ** 2 + np.sin(np.pi * np.clip((tm - 1.9) / 2.3, 0, 1)) ** 1.5
            rum = np.sin(2 * np.pi * 62 * tm) * 0.25 * np.sin(np.pi * np.clip((tm - 1.9) / 2.3, 0, 1)) ** 2
            self.add(self.sfx, t, n * env * 3.0 + rum, 0.30)
        elif name == 'rumble':
            m = int(2.6 * SR)
            tm = np.arange(m) / SR
            s = (np.sin(2 * np.pi * 68 * tm) + 0.6 * np.sin(2 * np.pi * 136 * tm) + 0.3 * np.sin(2 * np.pi * 204 * tm)) * \
                (0.6 + 0.4 * np.sin(2 * np.pi * 17 * tm)) * np.sin(np.pi * tm / 2.6) ** 1.2
            self.add(self.sfx, t, s, 0.13)
        elif name == 'flap':
            m = int(0.6 * SR)
            tm = np.arange(m) / SR
            s = lp(r.standard_normal(m), 650) * np.sin(np.pi * tm / 0.6) ** 2 * 3 + np.sin(2 * np.pi * 80 * tm) * np.exp(-tm * 9) * 0.8
            self.add(self.sfx, t, s, 0.3)
        elif name == 'click':
            m = int(0.9 * SR)
            tm = np.arange(m) / SR
            s = r.standard_normal(m) * np.exp(-tm * 160) * 0.8 + np.sin(2 * np.pi * np.cumsum(110 * np.exp(-tm * 2.5)) / SR) * np.exp(-tm * 5) * 0.8
            self.add(self.sfx, t, s, 0.22)
        elif name == 'crickets':
            m = int((arg or 6) * SR)
            tm = np.arange(m) / SR
            s = np.zeros(m)
            for f0, rate, ph in ((4300, 2.1, 0.0), (4850, 1.6, 0.4), (3900, 2.7, 0.7)):
                burst = (np.sin(2 * np.pi * rate * tm + ph * 6) > 0.2) * (0.5 + 0.5 * np.sin(2 * np.pi * 31 * tm)) ** 2
                s += np.sin(2 * np.pi * f0 * tm) * burst
            s *= np.clip(tm / 1.0, 0, 1) * np.clip((m / SR - tm) / 1.0, 0, 1)
            self.add(self.sfx, t, s, 0.010)
        elif name == 'birds':
            for k in range(int((arg or 5) * 2.2)):
                tt = t + r.uniform(0, arg or 5)
                for j in range(int(r.integers(2, 5))):
                    m = int(0.09 * SR)
                    tm = np.arange(m) / SR
                    f0 = r.uniform(2600, 4600)
                    ch = np.sin(2 * np.pi * np.cumsum(f0 * (1 + 0.35 * np.sin(np.pi * tm / 0.09))) / SR) * np.sin(np.pi * tm / 0.09) ** 2
                    self.add(self.sfx, tt + j * 0.12, ch, 0.022)
        elif name == 'jingle':
            for k in range(9):
                m = int(0.7 * SR)
                tm = np.arange(m) / SR
                f0 = r.uniform(2300, 3700)
                s = (np.sin(2 * np.pi * f0 * tm) + 0.5 * np.sin(2 * np.pi * f0 * 2.4 * tm)) * np.exp(-tm * 9)
                self.add(self.sfx, t + k * 0.13 + r.uniform(0, 0.05), s, 0.022)
        elif name == 'hiss':
            m = int(0.7 * SR)
            tm = np.arange(m) / SR
            n = r.standard_normal(m)
            s = (n - lp(n, 2500)) * np.sin(np.pi * tm / 0.7) ** 1.5
            self.add(self.sfx, t, lp(s, 7000), 0.05)
        else:
            _orig_sfx(self, t, name)

    _sc.Mix.sfx_at = _sfx
    _sc.Mix._ep30 = True


# ================================================================== staging
def P(name, x, y, sc, **k):
    return (name, x, y, sc, k)


def cat(char, pose, x, y, sc, **k):
    return ('catx', x, y, sc, dict(char=char, pose=pose, **k))


def pulse(t0, up=0.25, hold=0.1, down=0.5, amp=1.0):
    """0 -> amp -> 0 around local time t0."""
    return lambda tl, d: amp * (smooth((tl - t0) / up) - smooth((tl - t0 - up - hold) / down))


# where the cats huddle in the dark alley
G = dict(kaalu=(400, 1700), bruno=(580, 1650), megh=(750, 1668), mithu=(905, 1740), tiger=(655, 1815))
WD = (124, 1512)       # Whisker, on top of the blue drum
LOOKS = dict(kaalu=(0.5, 0.1), bruno=(0.2, 0.2), megh=(-0.3, 0.2), mithu=(-0.6, 0.0), tiger=(0, -0.2))


def huddle(speaker=None, skip=(), **over):
    out = []
    for ch in ('kaalu', 'bruno', 'megh', 'mithu', 'tiger'):
        if ch in skip:
            continue
        kw = dict(look=LOOKS[ch], mood='alert', tail=len(out))
        if ch == speaker:
            kw.update(brows=0.5, fur_spiky=1.0 if ch == 'kaalu' else 0.0)
        kw.update(over.get(ch, {}))
        out.append(Actor(ch, 'sit', at=G[ch], **kw))
    out.append(Actor('whisker', 'sit', at=WD, scale=0.76, **dict(dict(eye=0.25, look=(0.6, 0.5), smile=0.4), **over.get('whisker', {}))))
    return out


def on(ch, zoom=2.1, dx=0, dy=0):
    x, y, z = frame_on(G[ch], ch, 'sit', zoom)
    x = min(max(x + dx, 540 / z + 4), 1080 - 540 / z - 4)
    return (x, y + dy, z)


NT = (0.6, 0.66, 0.95)       # night tint
DARK = dict(set='ele', tod='night', tint=(0.66, 0.72, 0.98), bg=False, deco=0.0, sleeper=False)

# 1 title: the alley at night, then every light goes out
BREATH = dict(set='ele', tod='night', tint=(0.6, 0.66, 0.98), bg=False, side=True, trunk=0.0, flap=0.0, tailsw=0.0)
EP.shot('cold1', lines=['co1'], pre=0.6, post=0.3, music='tension', dark=0.90,
        spot=lambda tl, d: (560, 900, 100, 620, 0.80 - 0.10 * math.sin(tl * 1.5 - 1.2)),
        cam=move((560, 960, 1.4), (560, 940, 1.65)), sfx=[(0.1, 'breath'), (4.3, 'breath')], **BREATH)
EP.shot('cold2', lines=['co2'], pre=0.2, post=0.4, set='dalley', tod='night', tint=NT, cam=move(on('mithu', 2.2), on('mithu', 2.5)),
        actors=[Actor('mithu', 'sit', at=G['mithu'], eye=1, look=ease_look((-0.6, -0.6), EYES, 0.9, 1.4), brows=-0.8, smile=-0.6)])
EP.shot('cliffhanger', lines=['co3'], pre=0.3, post=1.0, set='dalley', tod='night', tint=NT, sfx=[(0.6, 'footsteps'), (3.6, 'breath')],
        cam=move((560, 1480, 1.4), (560, 1300, 1.7)),
        actors=[Actor('kaalu', 'walk', at=(400, 1500), to=(520, 1150), move=(0, 7), then='walk', tail_up=0.25),
                Actor('bruno', 'walk', at=(300, 1660), to=(440, 1330), move=(0.3, 7.2), then='walk', tail_up=0.3),
                Actor('megh', 'walk', at=(800, 1680), to=(650, 1420), move=(0.5, 7.2), then='walk', tail_up=0.3)])
def by_hand(cam):
    """This camera already frames its cats: auto-framing would pan past the edge of the drawn lane."""
    cam.by_hand = True
    return cam


intro_slot(EP, set='dalley', tod='night', tint=NT)

EP.shot('title', set='dalley', tod='night', tint=NT, music='intro',
        power=lambda tl, d: 1.0 if tl < 5.25 else (0.55 if 5.33 < tl < 5.42 else 0.0),
        cam=by_hand(move((540, 960, 1.0), (535, 1000, 1.05))), sfx=[(0.3, 'crickets:7'), (5.25, 'click')],
        actors=[Actor('whisker', 'sit', at=WD, scale=0.76, eye=0.2, smile=0.4),
                Actor('tiger', 'curl', at=(420, 1790)), Actor('megh', 'curl', at=(700, 1700))])

# 2 something arrives at the temple end
EP.shot('arrive', lines=['n1'], pre=0.5, post=0.5, set='dalley', tod='night', tint=NT, music='tension',
        cam=by_hand(move((455, 1180, 1.28), (385, 1200, 1.5))), sfx=[(0.2, 'crickets:9'), (3.2, 'rumble'), (6.4, 'thud')],
        actors=[Actor('whisker', 'sit', at=WD, scale=0.76, eye=lambda tl, d: 0.2 if tl < 3.6 else 0.8, look=(0.7, -0.5)),
                Actor('tiger', 'curl', at=(420, 1790), eye=lambda tl, d: 0.0 if tl < 3.5 else 1.0, head_lift=ease(0, 1, 3.4, 4.0), look=(0.5, -0.6)),
                Actor('megh', 'curl', at=(700, 1700), eye=lambda tl, d: 0.0 if tl < 3.9 else 1.0, head_lift=ease(0, 1, 3.8, 4.4), look=(-0.2, -0.6))])

# 3 breathing in the dark
EP.shot('breath', lines=['n2'], pre=0.7, post=0.9, set='ele', tod='night', tint=(0.6, 0.66, 0.98), bg=False, side=True,
        dark=0.97, spot=lambda tl, d: (560, 900, 100, 620, 0.80 - 0.10 * math.sin(tl * 1.5 - 1.2)),
        cam=move((560, 960, 1.5), (560, 940, 1.7)), sfx=[(0.2, 'breath'), (4.6, 'breath')], trunk=0.0, flap=0.0, tailsw=0.0)

# 4 the cats creep up
EP.shot('creep', lines=['n3'], pre=0.4, post=0.5, set='dalley', tod='night', tint=NT,
        cam=move((540, 1420, 1.5), (540, 1300, 1.75)), sfx=[(0.5, 'footsteps'), (2.6, 'footsteps')],
        actors=[Actor('kaalu', 'walk', at=(360, 1400), to=(520, 1090), move=(0, 5.2), then='walk', tail_up=0.25),
                Actor('bruno', 'walk', at=(250, 1640), to=(440, 1300), move=(0.4, 6.5), then='walk', tail_up=0.3),
                Actor('megh', 'walk', at=(820, 1700), to=(650, 1420), move=(0.8, 6.5), then='walk', tail_up=0.3),
                Actor('mithu', 'sit', at=(815, 1790), look=(-0.5, -0.6), mood='alert'),
                Actor('tiger', 'sit', at=(560, 1820), look=(0, -0.7), mood='alert'),
                Actor('whisker', 'sit', at=WD, scale=0.76, eye=0.25, smile=0.4)])

# 5 Kaalu: a snake
EP.shot('kaalu', lines=['k1a'], pre=0.3, post=0.1, set='dalley', tod='night', tint=NT, cam=move(on('kaalu', 2.0), on('kaalu', 2.25)),
        sfx=[(0.1, 'hiss')], actors=huddle('kaalu', kaalu=dict(look=(0.3, 0.0), brows=0.8)))
EP.shot('trunk', lines=['k1b'], pre=0.3, post=0.5, parts=('trunk',), dark=0.92, spot=(200, 1080, 90, 520, 0.08),
        cam=fixed(250, 1060, 1.9), trunk=lambda tl, d: 0.25 * math.sin(tl * 1.3) + pulse(3.6, 0.3, 0.1, 0.9, 1.5)(tl, d),
        sfx=[(0.2, 'breath'), (3.5, 'whoosh'), (3.9, 'meow')], **DARK,
        props_front=[cat('kaalu', 'sit', lambda tl, d: 370 + pulse(3.75, 0.2, 9, 1, 60)(tl, d), 1295, 0.62, look=(-0.7, -0.8),
                         mood='alert', fur_spiky=lambda tl, d: 1.0 if tl > 3.7 else 0.0, brows=0.6)])

# 6 Bruno: a tree
EP.shot('bruno', lines=['b1a'], pre=0.3, post=0.1, set='dalley', tod='night', tint=NT, cam=move(on('bruno', 2.0), on('bruno', 2.25)),
        actors=huddle('bruno', bruno=dict(look=(-0.5, 0.0), brows=0.9, mood='calm', eye=0.7)))
EP.shot('leg', lines=['b1b'], pre=0.3, post=0.6, parts=('legF',), dark=0.92, spot=(330, 1110, 90, 520, 0.08),
        cam=fixed(330, 1110, 1.9), sfx=[(0.3, 'footsteps'), (1.75, 'thud'), (2.0, 'meow')], **DARK,
        props_front=[cat('bruno', 'walk', lambda tl, d: lerp(-40, 232, min(tl / 1.75, 1)) - pulse(1.75, 0.15, 9, 1, 26)(tl, d), 1300, 0.6,
                         phase=lambda tl, d: tl * 7 if tl < 1.75 else 0, tail_up=lambda tl, d: 0.9 if tl < 1.75 else 0.2,
                         rot=pulse(1.75, 0.12, 0.25, 0.5, -0.12))])

# 7 Megh: a leather fan
EP.shot('megh', lines=['m1a'], pre=0.3, post=0.1, set='dalley', tod='night', tint=NT, cam=move(on('megh', 2.1), on('megh', 2.35)),
        actors=huddle('megh', megh=dict(look=(-0.4, -0.1), brows=0.6)))
EP.shot('ear', lines=['m1b'], pre=0.3, post=0.5, parts=('ear',), dark=0.92, spot=(450, 820, 90, 520, 0.08),
        cam=fixed(470, 810, 1.9), flap=lambda tl, d: pulse(1.5, 0.22, 0.05, 0.5)(tl, d) + 0.5 * pulse(2.6, 0.25, 0.05, 0.5)(tl, d),
        sfx=[(1.45, 'flap'), (1.7, 'meow'), (2.55, 'flap')], **DARK,
        props_back=[P('ledge', 520, 968, 1.0)],
        props_front=[cat('megh', 'walk', lambda tl, d: 610 + pulse(1.6, 0.25, 9, 1, 46)(tl, d), 968, 0.62, face=-1,
                         rot=pulse(1.6, 0.25, 0.3, 0.7, 0.32), tail_up=0.9)])

# 8 Mithu: a rope with a brush
EP.shot('mithu', lines=['i1a'], pre=0.3, post=0.1, set='dalley', tod='night', tint=NT, cam=move(on('mithu', 2.2), on('mithu', 2.45)),
        actors=huddle('mithu', mithu=dict(look=(-0.3, -0.2), smile=0.9, brows=-0.3)))
EP.shot('tail', lines=['i1b'], pre=0.9, post=0.9, parts=('tail',), dark=0.92, spot=(910, 1110, 90, 480, 0.08),
        cam=fixed(830, 1050, 2.0), tailsw=lambda tl, d: 0.3 * math.sin(tl * 2.2) - pulse(1.2, 0.15, 0.1, 0.8, 1.0)(tl, d) * math.cos((tl - 1.2) * 6),
        sfx=[(1.15, 'tap')], **DARK,
        props_front=[cat('mithu', 'sit', 880, 1290, 0.8, look=(0.5, -0.8), smile=0.9,
                         paw_raise=lambda tl, d: abs(math.sin(tl * 5.2)) * (1.0 if 0.6 < tl < 2.6 else 0.2))])

# 9 Tiger: a warm wall
EP.shot('tiger', lines=['t1a'], pre=0.3, post=0.1, set='dalley', tod='night', tint=NT, cam=move(on('tiger', 2.1, dy=-20), on('tiger', 2.35, dy=-20)),
        actors=huddle('tiger', tiger=dict(look=(0, -0.1), brows=0.8)))
EP.shot('side', lines=['t1b'], pre=0.4, post=0.9, side=True, dark=0.92, spot=(550, 1080, 90, 560, 0.1),
        cam=move((550, 1070, 2.0), (550, 1050, 1.6)), sfx=[(0.1, 'breath'), (4.0, 'breath')], **DARK,
        props_front=[cat('tiger', 'back', 520, 1300, 1.0), P('touch', 548, 1215, 1.0, reach=ease(0.0, 1.0, 0.2, 1.1))])

# 10 the quarrel
EP.shot('quarrel', lines=['q1', 'q2', 'q3'], pre=0.2, gap=-0.25, post=0.3, set='dalley', tod='night', tint=NT,
        cam=move((560, 1560, 1.5), (560, 1580, 1.72), shake=0.5), sfx=[(0.1, 'hiss'), (1.2, 'hiss'), (2.4, 'hiss')],
        actors=huddle(None, kaalu=dict(brows=0.9, fur_spiky=1.0, look=(0.6, 0.1)), bruno=dict(brows=0.9, look=(-0.6, 0.1)),
                      megh=dict(brows=0.7, look=(-0.6, 0.2)), mithu=dict(brows=0.5, look=(-0.7, 0.0)),
                      tiger=dict(brows=0.9, look=(-0.3, -0.5), fur_spiky=1.0), whisker=dict(eye=0.3, look=(0.7, 0.6))))

# 11 heart to heart by the blue drums
TW, WW = (640, 1800), (400, 1800)
NIGHT2 = dict(set='dalley', tod='night', tint=(0.72, 0.78, 1.0))


def two(wk, tk):
    return [Actor('whisker', 'sit', at=WW, **wk), Actor('tiger', 'sit', at=TW, **tk)]


EP.shot('nobody', lines=['t2', 'w1'], pre=0.4, gap=0.4, post=0.4, fade=True, music='calm', **NIGHT2, cam=move((520, 1650, 1.75), (520, 1650, 1.9)),
        actors=two(dict(eye=0.75, look=TO_R, brows=-0.6, smile=0.2), dict(look=TO_L, eye=1, brows=0.8, smile=-1.5, fur_spiky=ease(0.8, 0, 2, 4))))
EP.shot('fibbing', lines=['t3', 'w2'], pre=0.2, gap=0.5, post=0.4, **NIGHT2, cam=move((520, 1650, 1.85), (520, 1650, 2.0)),
        actors=two(dict(eye=0.75, look=ease_look(TO_R, (0.9, -0.5), 3.5, 4.5), smile=0.3), dict(look=lambda tl, d: TO_L if tl < 5.4 else (0.9, -0.2), eye=1, brows=ease(0.8, -0.4, 4, 6), smile=ease(-1.4, -0.4, 4, 6))))
EP.shot('sad_too', lines=['t3b'], pre=0.6, post=0.4, **NIGHT2, cam=by_hand(move((815, 1600, 2.2), (835, 1600, 2.4))),
        actors=[Actor('mithu', 'sit', at=(905, 1740), look=(-0.2, 0.8), eye=0.85, **SAD)])
EP.shot('morning_soon', lines=['w2b'], pre=0.3, post=0.8, music='home', **NIGHT2, cam=move((520, 1650, 1.9), (520, 1650, 2.05)),
        actors=two(dict(eye=ease(0.75, 0.5, 5, 7), look=TO_R, smile=1), dict(look=TO_L, eye=ease(1, 0.5, 5, 7.5), brows=-0.3, smile=ease(-0.3, 0.6, 2, 4))))

# 12 dawn
DAWN = (1.05, 0.97, 0.93)
EP.shot('dawn', lines=['n4'], pre=0.8, post=0.4, set='ele', tod='morning', tint=(0.9, 0.92, 1.02), fade=True, music='reveal',
        wall=True, backs=True, deco=1.0, dawn=ease(0.0, 0.55, 0.3, 6.5), dark=ease(0.86, 0.5, 0.3, 6.5),
        cam=move((540, 1330, 1.55), (540, 1150, 1.12)), sfx=[(0.6, 'birds:7')], trunk=0.1, flap=0.0)
EP.shot('reveal', lines=['n5'], pre=0.3, post=0.8, set='ele', tod='morning', tint=DAWN,
        wall=True, backs=True, deco=1.0, dawn=ease(0.55, 1.0, 0.0, 2.2), dark=ease(0.5, 0.0, 0.0, 2.2),
        cam=move((540, 1150, 1.12), (540, 1040, 1.0), 0, 5), sfx=[(1.6, 'jingle'), (0.5, 'birds:8'), (4.5, 'bell')])

# 13 the same five things, in daylight
PART = dict(set='ele', tod='morning', tint=DAWN, deco=1.0, pre=0.0)
EP.shot('p_trunk', lines=['p1'], post=0.15, cam=move((250, 1060, 1.9), (240, 1040, 1.75)), **PART)
EP.shot('p_legs', lines=['p2'], post=0.15, cam=move((400, 1110, 1.75), (470, 1110, 1.6)), **PART)
EP.shot('p_ear', lines=['p3'], post=0.15, cam=move((440, 810, 1.9), (430, 800, 1.75)),
        flap=lambda tl, d: max(0, math.sin(tl * 3.0)) ** 2 * 0.8, sfx=[(0.6, 'flap')], **PART)
EP.shot('p_tail', lines=['p4'], post=0.15, cam=move((830, 1010, 1.9), (820, 990, 1.75)), **PART)
EP.shot('p_side', lines=['p5'], post=0.9, cam=move((600, 960, 1.7), (575, 960, 1.15), 0.3, 3.6),
        eye=lambda tl, d: 1.0 if 2.6 < tl < 4.4 else 0.0, sfx=[(2.4, 'rumble')], **PART)

# 14 on the wall
WX, TX = 400, 690
FRONT = dict(set='ele', tod='morning', tint=DAWN, wall=True, deco=1.0, haze=0.2)


def pair(wk=None, tk=None):
    return [Actor('megh', 'sit', at=(150, WALL - 4), scale=0.92, look=(0.5, -0.2)),
            Actor('mithu', 'sit', at=(940, WALL - 4), scale=0.85, look=(-0.6, -0.2), smile=0.6),
            Actor('whisker', 'sit', at=(WX, WALL - 4), scale=1.0, **dict(dict(eye=0.5, look=(0.6, 0.3), smile=0.6), **(wk or {}))),
            Actor('tiger', 'sit', at=(TX, WALL - 4), scale=1.0, **dict(dict(look=(-0.7, -0.5)), **(tk or {})))]


TK, MI = (610, WALL - 4), (850, WALL - 4)


def trio(tk, mk=None, wk=None):
    out = [Actor('tiger', 'sit', at=TK, scale=1.0, **tk)]
    if mk is not None:
        out.append(Actor('mithu', 'sit', at=MI, scale=1.0, **mk))
    if wk is not None:
        out.append(Actor('whisker', 'sit', at=(370, WALL - 4), scale=1.0, **wk))
    return out


EP.shot('bits', lines=['t4', 'i2'], pre=0.8, gap=0.4, post=0.5, music='calm', cam=move((735, 1240, 1.7), (735, 1245, 1.85)), **FRONT,
        actors=trio(dict(look=lambda tl, d: (0, -0.8) if tl < 3 else TO_R, eye=1, smile=0.6, brows=-0.3), dict(look=TO_L, eye=1, smile=0.7)))
EP.shot('sorry', lines=['t5'], pre=0.3, post=0.6, cam=move((735, 1240, 1.85), (735, 1245, 2.0)), **FRONT,
        actors=trio(dict(look=ease_look((0, 0.7), TO_R, 0.8, 1.6), eye=0.9, smile=-0.2, brows=-0.8), dict(look=TO_L, eye=1, smile=ease(0, 0.9, 3, 5))))
EP.shot('moustache', lines=['w3', 't5b'], pre=0.3, gap=0.3, post=0.5, music='playful', cam=move((490, 1240, 1.75), (490, 1245, 1.9)), **FRONT,
        actors=trio(dict(look=TO_L, eye=1, smile=1.0, head_dx=lambda tl, d: 3 * math.sin(tl * 14) * smooth((tl - d + 2) / 0.3)), wk=dict(eye=0.7, look=TO_R, smile=1.0)))
EP.shot('ask', lines=['t6'], pre=0.6, post=4.2, music='home', cam=move((490, 1240, 1.9), (490, 1200, 1.6)), **FRONT, sfx=[(0.3, 'birds:12')],
        actors=trio(dict(look=EYES, eye=1, smile=0.8, brows=-0.2), wk=dict(eye=0.55, look=TO_R, smile=1.0)))
story_end(EP, 't6')
EP.shot('end', lines=['w4'], pre=1.0, post=3.5, set='ele', tod='morning', tint=DAWN, music='wise', wall=True, backs=True, deco=1.0,
        cam=move((540, 1060, 1.0), (540, 1030, 1.06)), sfx=[(0.5, 'birds:8')])
soften(EP, 'kaalu', 'trunk', 'bruno', 'leg', 'megh', 'ear', 'mithu', 'tail', 'tiger', 'side', 'quarrel', 'bits', 'ask')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('breath', 'fibbing', 'sad_too', 'moustache', 'sorry'), hold={'ask': 2.2, 'end': 1.8})
