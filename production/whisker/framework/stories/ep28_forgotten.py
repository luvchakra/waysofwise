"""Episode 28: The Story That Grew and Grew (was: The Work Is Done, Then Forgotten) (ego: the need for praise). Remade
2026-12-22 like season 2: Tiger is afraid he is only special when everybody says so. Voices: ElevenLabs (tts='eleven').
Episode-specific props live in this file: the alley drain with its litter, the coin tin, thought bubbles
(the growing tale with its rats, the hungry pet, the light tin, the heavy medal), a keyframed walking cat that
can pick things up with its teeth, and Tiger's kinked tail. Amma and her cart come from ep13_rules.py."""
import math, os, importlib.util
import cairo
import whisker.art as _art
from whisker.engine import *
from whisker.art import drum as _drum, draw_head, cat_walk, TIGER, WHISKER

_spec = importlib.util.spec_from_file_location('ep13_rules', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ep13_rules.py'))
_ep13 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ep13)          # registers amma, fishcart, wdrum in PROPS

# Narration here is cut into short caption-sized lines. Each synthesised clip ends in up to a second of silence,
# so count a line as over shortly after its last audible sample; the pauses are then set by the shots themselves.
import soundfile as _sf, numpy as _np
from whisker import voices as _voices
_synth0 = _voices.synth



from whisker.remake import *
from whisker.remake import tear as cheek

EP = Episode(
    id='ep28', title='The Story That Grew and Grew',
    nugget='Shhh... somebody did a secret good thing.',
    source='Tao Te Ching, chapter 2', tod='night', rain=False, seed=28, rules=True, tts='eleven')

EP.lines([
    ('co1', 'tiger', "[excited] And then there was a rat! No, two rats! [proudly] As big as a cow!"),
    ('co2', 'narrator', '[amused] Hmm. Is that really what happened?'),
    ('co3', 'narrator', '[whispers] Tiger had done one very good thing. But his story about it... was growing. And growing.'),
    ('n1a', 'narrator', '[warmly] Here is what really happened.'),
    ('n1b', 'narrator', "[warmly] Amma's coin tin fell into the drain. And Tiger fished it out, and carried it all the way back."),
    ('n1c', 'narrator', '[proudly] Every single coin was still inside.'),
    ('n2a', 'narrator', '[playfully] Tiger told Megh all about it.'),
    ('n2b', 'narrator', '[playfully] Then he told Bruno.'),
    ('n2c', 'narrator', '[playfully] Then he told Mithu. Twice.'),
    ('n2d', 'narrator', '[playfully] Then he told the pigeons.'),
    ('n3a', 'narrator', '[amused] And every time, the story grew. The drain got deeper.'),
    ('n3b', 'narrator', '[amused] Along came a rat.'),
    ('n3c', 'narrator', '[amused] And then there were two rats. Enormous ones!'),
    ('t0', 'tiger', '[excited] Did I ever tell you about the time I...'),
    ('n4', 'narrator', '[playfully] And suddenly, everybody had somewhere else to be.'),
    ('t1', 'tiger', '[sad] They all went away, Whisker. Nobody wants to hear it any more.'),
    ('w1', 'whisker', "[gently] I'll listen. [softly] What was the best bit? The real one?"),
    ('t1b', 'tiger', "[softly] When Amma counted her coins, and she didn't cry any more."),
    ('w1b', 'whisker', '[warmly] Oh, I like that bit. There are no rats in it at all.'),
    ('t1c', 'tiger', "[voice breaking] But if I stop telling it... they'll forget I was good."),
    ('w1c', 'whisker', '[softly] Oh, little one. Come here. [whispers] Can you stay awake tonight?'),
    ('n5a', 'narrator', '[whispers] At midnight, when everybody was asleep, Whisker climbed down, and walked to the old drain.'),
    ('n6a', 'narrator', '[softly] One by one, he picked up all the leaves, and all the wrappers. With his teeth. It took him a long, long time.'),
    ('t2', 'tiger', '[whispers] Whisker! Do you do this every night?'),
    ('w2', 'whisker', '[shyly] Ever since the big flood. So that everybody can sleep dry.'),
    ('t3', 'tiger', "[amazed] But nobody knows! Doesn't that make you sad?"),
    ('w3', 'whisker', '[thoughtful] It did, at first. I wanted somebody to say, well done, Whisker.'),
    ('w4a', 'whisker', '[softly] And then one night it rained and rained. I sat up here, and I listened to all of you snoring. [warmly] Nice and dry. And I felt so happy, I forgot to be sad.'),
    ('n8a', 'narrator', '[whispers] The next night, somebody small crept out, all alone. And he picked up every single leaf.'),
    ('n8b', 'narrator', '[whispers] And he told nobody.'),
    ('n9a', 'narrator', '[playfully] At midnight, Whisker came to clean the drain. [surprised] But it was clean already!'),
    ('n9b', 'narrator', '[warmly] He looked this way. He looked that way. And he went back to bed, smiling.'),
    ('t4', 'tiger', "[giggles] Shh! Don't tell him it was me. [whispers] I feel all warm and tickly inside."),
    ('t5', 'tiger', '[whispers] Do you have a secret good thing, too? [giggles] You can keep it. It stays warm.'),
    ('w5', 'whisker', "[softly] You were good when they clapped, little one. And you're just as good when it's quiet."),
])

# ------------------------------------------------------------------ Tiger's kinked tail (from story 15 onward)
_tail0 = _art._tail


def _tail_kink(ctx, P, pts, width, s):
    if P is not TIGER:
        return _tail0(ctx, P, pts, width, s)
    (ex, ey), (px, py) = pts[-1], pts[-2]
    dx, dy = ex - px, ey - py
    n = math.hypot(dx, dy) or 1.0
    dx, dy = dx / n, dy / n
    a = 1.35                                    # the bend
    kx, ky = dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
    L = width * 1.25
    tip = (ex + kx * L, ey + ky * L)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(ex, ey)
    ctx.line_to(*tip)
    setc(ctx, P['line'])
    ctx.set_line_width(width * 0.86 + 8 * s)
    ctx.stroke()
    _tail0(ctx, P, pts, width, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(ex, ey)
    ctx.line_to(*tip)
    setc(ctx, P['body'])
    ctx.set_line_width(width * 0.86)
    ctx.stroke()
    if P.get('stripe'):
        ctx.move_to(ex + kx * L * 0.45, ey + ky * L * 0.45)
        ctx.line_to(ex + kx * L * 0.7, ey + ky * L * 0.7)
        setc(ctx, P['stripe'])
        ctx.set_line_width(width * 0.78)
        ctx.set_line_cap(cairo.LINE_CAP_BUTT)
        ctx.stroke()
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)


_art._tail = _tail_kink

# ------------------------------------------------------------------ episode props
LEAF_COLS = ['#c9862e', '#a8612a', '#d8a13a', '#7d8a3a', '#b5532c']
WRAP_COLS = [('#d8433b', '#f4d35e'), ('#3d8fc4', '#f1f1f1'), ('#c8cdd2', '#8c97a1')]
# litter on the grate: (dx, dy, kind, rot, colour index); index 0 is on top and goes first
ITEMS = [(-34, -6, 'leaf', 0.5, 0), (22, 4, 'wrap', -0.3, 0), (-66, 8, 'leaf', -0.9, 2), (58, -8, 'leaf', 1.9, 1),
         (-8, 10, 'wrap', 0.7, 1), (40, 14, 'leaf', -2.2, 4)]
PILE_AT = [(0, 0), (26, -6), (-22, -4), (8, -16), (-10, -22), (20, -26)]


def litter(ctx, x, y, s=1.0, t=0.0, i=0, rot=None, flat=0.55):
    dx, dy, kind, r0, ci = ITEMS[i % len(ITEMS)]
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s * flat)
    ctx.rotate(r0 if rot is None else rot)
    if kind == 'leaf':
        ctx.move_to(-30, 0)
        ctx.curve_to(-12, -20, 14, -18, 32, 0)
        ctx.curve_to(14, 18, -12, 20, -30, 0)
        fill_stroke(ctx, LEAF_COLS[ci % len(LEAF_COLS)], 3)
        ctx.move_to(-38, 0)
        ctx.line_to(26, 0)
        for k in (-12, 4, 16):
            ctx.move_to(k, 0)
            ctx.line_to(k + 8, -9)
            ctx.move_to(k, 0)
            ctx.line_to(k + 8, 9)
        setc(ctx, (0.3, 0.16, 0.06, 0.7))
        ctx.set_line_width(2)
        ctx.stroke()
    else:
        a, b = WRAP_COLS[ci % len(WRAP_COLS)]
        poly(ctx, [(-34, -13), (-26, -8), (-34, -3), (-26, 3), (-34, 9), (-27, 14), (27, 14), (34, 9), (26, 3), (34, -3),
                   (26, -8), (34, -13)])
        fill_stroke(ctx, a, 3)
        ctx.rectangle(-14, -13, 28, 27)
        setc(ctx, b)
        ctx.fill()
        ctx.move_to(-22, -6)
        ctx.line_to(-17, 6)
        setc(ctx, (1, 1, 1, 0.6))
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.restore()


def drain(ctx, x, y, s=1.0, t=0.0, removed=0, shine=0.0, hide=False):
    """The storm drain: an iron grate set in a stone kerb, seen from a little above. (x, y) = centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    w, h = 118, 34
    # stone surround
    poly(ctx, [(-w - 30, -h - 14), (w + 22, -h - 14), (w + 40, h + 16), (-w - 44, h + 16)])
    fill_stroke(ctx, '#6f6a66', 4)
    ctx.move_to(-w - 40, h + 16)
    ctx.line_to(w + 38, h + 16)
    ctx.line_to(w + 36, h + 28)
    ctx.line_to(-w - 42, h + 28)
    ctx.close_path()
    fill_stroke(ctx, '#55504d', 3)
    for cx_, cy_ in ((-w - 12, -h - 2), (w + 12, h + 6), (-40, h + 9), (60, -h - 7)):
        ellipse(ctx, cx_, cy_, 9, 3)
        setc(ctx, (0.3, 0.28, 0.27, 0.6))
        ctx.fill()
    # the pit and the bars
    poly(ctx, [(-w, -h), (w - 4, -h), (w + 8, h), (-w - 8, h)])
    path = ctx.copy_path()
    setc(ctx, '#0c0d12')
    ctx.fill_preserve()
    ctx.save()
    ctx.clip()
    if shine > 0:   # moonlit water running freely below
        for k in range(5):
            xx = -w + ((t * 26 + k * 55) % (2 * w))
            ellipse(ctx, xx, 6 + 6 * math.sin(k * 2.1), 20, 3)
            setc(ctx, (0.62, 0.74, 0.95, 0.5 * shine))
            ctx.fill()
    for k in range(9):
        xx = -w + 12 + k * 27
        ctx.move_to(xx, -h - 2)
        ctx.line_to(xx + (xx / w) * 6, h + 2)
        setc(ctx, '#3d3e45')
        ctx.set_line_width(11)
        ctx.stroke()
        ctx.move_to(xx - 3, -h - 2)
        ctx.line_to(xx - 3 + (xx / w) * 6, h + 2)
        setc(ctx, (0.62, 0.66, 0.76, 0.35 + 0.3 * shine))
        ctx.set_line_width(2.5)
        ctx.stroke()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()
    if not hide:
        for i in reversed(range(int(removed), len(ITEMS))):
            dx, dy, *_ = ITEMS[i]
            litter(ctx, x + dx * s, y + dy * s, s, t, i)


def pile(ctx, x, y, s=1.0, t=0.0, n=0):
    for i in range(int(n)):
        dx, dy = PILE_AT[i % len(PILE_AT)]
        litter(ctx, x + dx * s, y + dy * s, s * 0.95, t, i, rot=ITEMS[i][3] + 0.8 * i)


def tin(ctx, x, y, s=1.0, t=0.0, wet=0.0, glow=0.0, rot=0.0):
    """Amma's coin tin: a small dented round tin with a slot in the lid. (x, y) = base centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(rot)
    if glow > 0:
        ctx.set_source(rad_grad(0, -30, 10, 150, [(0, (1, 0.9, 0.55, 0.6 * glow)), (1, (1, 0.9, 0.55, 0))]))
        ctx.arc(0, -30, 150, 0, 2 * math.pi)
        ctx.fill()
    ctx.move_to(-38, -52)
    ctx.line_to(-38, -8)
    ctx.curve_to(-38, 8, 38, 8, 38, -8)
    ctx.line_to(38, -52)
    ctx.close_path()
    fill_stroke(ctx, '#b8433a', 4)
    ctx.rectangle(-38, -40, 76, 20)
    setc(ctx, '#e9c46a')
    ctx.fill()
    ctx.move_to(-28, -50)
    ctx.line_to(-24, -4)
    setc(ctx, (1, 1, 1, 0.35))
    ctx.set_line_width(7)
    ctx.stroke()
    ellipse(ctx, 0, -52, 38, 11)
    fill_stroke(ctx, '#d7dade', 4)
    ctx.move_to(-13, -52)
    ctx.line_to(13, -52)
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    if wet > 0:
        for k in range(3):
            f = (t * 1.3 + k * 0.37) % 1
            ellipse(ctx, -24 + k * 22, 6 + f * 46, 3.5, 6)
            setc(ctx, (0.7, 0.85, 1, wet * (1 - f)))
            ctx.fill()
    ctx.restore()


def _rat(ctx, x, y, s, t=0.0, face=-1, gape=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s * face, s)
    ctx.move_to(-34, -8)
    ctx.curve_to(-70, -4, -76, -40, -100, -30)
    setc(ctx, '#d98a94')
    ctx.set_line_width(6)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    ellipse(ctx, 0, -26, 44, 28)
    fill_stroke(ctx, '#7d7a80', 3.5)
    ctx.move_to(22, -46)
    ctx.curve_to(52, -52, 76, -32, 82, -20 + gape * 4)
    ctx.curve_to(60, -8 + gape * 10, 36, -6, 24, -12)
    ctx.close_path()
    fill_stroke(ctx, '#8b888e', 3.5)
    if gape > 0:
        ctx.move_to(50, -18)
        ctx.curve_to(62, -18 + gape * 4, 74, -20 + gape * 6, 80, -18 + gape * 4)
        ctx.curve_to(72, -4 + gape * 22, 56, -2 + gape * 22, 50, -18)
        fill_stroke(ctx, '#4a1f24', 3)
    for ex in (62, 70):
        ctx.rectangle(ex, -19 + gape * 4, 5, 9)
        fill_stroke(ctx, '#fff8e0', 1.5)
    for ex, ey, r in ((26, -54, 13), (42, -56, 11)):
        ctx.arc(ex, ey, r, 0, 2 * math.pi)
        fill_stroke(ctx, '#c9939b', 3)
    ctx.arc(58, -38, 5, 0, 2 * math.pi)
    setc(ctx, '#c21f2a')
    ctx.fill()
    ctx.move_to(48, -47)
    ctx.line_to(66, -41)
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    ctx.arc(83, -22 + gape * 4, 4, 0, 2 * math.pi)
    setc(ctx, '#e39aa5')
    ctx.fill()
    ctx.restore()


BLOBS = [(-118, 8, 82), (-52, -56, 92), (48, -56, 96), (122, 8, 80), (56, 62, 90), (-48, 60, 86), (0, 0, 120)]


def tale(ctx, x, y, s=1.0, t=0.0, a=1.0, mode='tale', depth=0.0, rats=0.0, big=1.0, g=1.0, flip=1, heavy=0.0):
    """Thought bubble rising from (x, y).
    mode 'tale': the gutter rescue as Tiger tells it (depth 0..1, rats 0..2, big = rat size).
    mode 'tin': the tin, light and shining.  mode 'pet': the story as a hungry pet (g = its size).
    mode 'medal': Whisker bowed under a great medal (heavy 0..1)."""
    if a <= 0.01:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s * flip, s)
    ctx.push_group()
    bob = math.sin(t * 1.4) * 4
    for dx, dy, r in ((8, -16, 8), (26, -46, 13), (52, -84, 18)):
        ctx.arc(dx, dy, r, 0, 2 * math.pi)
        fill_stroke(ctx, '#fffaf0', 3)
    cx, cy = 150, -262 + bob
    for dx, dy, r in BLOBS:
        ctx.new_sub_path()
        ctx.arc(cx + dx, cy + dy, r + 4, 0, 2 * math.pi)
    setc(ctx, LINE)
    ctx.fill()
    for dx, dy, r in BLOBS:
        ctx.new_sub_path()
        ctx.arc(cx + dx, cy + dy, r, 0, 2 * math.pi)
    setc(ctx, '#fffaf0')
    ctx.fill()
    ctx.save()
    ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    for dx, dy, r in BLOBS:
        ctx.new_sub_path()
        ctx.arc(cx + dx, cy + dy, r - 5, 0, 2 * math.pi)
    ctx.clip()
    ctx.translate(cx, cy)
    ctx.scale(flip, 1)          # keep the picture un-mirrored
    if mode == 'tale':
        gy = -18
        ctx.rectangle(-240, -200, 480, 400)
        setc(ctx, '#f3e3c4')
        ctx.fill()
        ctx.rectangle(-240, gy, 480, 300)
        setc(ctx, '#a98a68')
        ctx.fill()
        dp = 46 + depth * 150
        hw = 62 + depth * 8
        poly(ctx, [(-hw, gy), (hw, gy), (hw - 8, gy + dp), (-hw + 8, gy + dp)])
        ctx.set_source(lin_grad(0, gy, 0, gy + dp, [(0, hexc('#4a4038')), (1, hexc('#0f0d12'))]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(4)
        ctx.stroke()
        if depth > 0.5:
            for k in range(3):
                ctx.move_to(-hw + 14 + k * 4, gy + 30 + k * 34)
                ctx.line_to(-hw + 30 + k * 4, gy + 30 + k * 34)
            setc(ctx, (1, 1, 1, 0.25))
            ctx.set_line_width(3)
            ctx.stroke()
        ty = min(gy + dp - 4, 108)
        tin(ctx, 0, ty, 0.5, t, glow=0.5)
        draw_head(ctx, TIGER, -128, gy - 40, 0.42, eye_open=1.1, look=(0.7, 0.5), mouth=0.2, smile=0.6, mood='alert', brows=0.5)
        if rats > 0.02:
            k = min(rats, 1.0)
            _rat(ctx, 132 - 10 * big, gy + 4 + (1 - smooth(k)) * 90, 0.62 * big, t, face=-1)
        if rats > 1.02:
            k = min(rats - 1, 1.0)
            _rat(ctx, 20 + 30 * big, gy + 30 + 26 * big + (1 - smooth(k)) * 120, 0.7 * big, t, face=-1, gape=0.6)
    elif mode == 'tin':
        fl = math.sin(t * 2.2) * 8
        tin(ctx, 0, 30 + fl, 1.5, t, glow=1.0)
        for k in range(6):
            aa = k * math.pi / 3 + t * 0.6
            r0, r1 = 118, 138 + 8 * math.sin(t * 3 + k)
            ctx.move_to(math.cos(aa) * r0, -20 + fl + math.sin(aa) * r0 * 0.8)
            ctx.line_to(math.cos(aa) * r1, -20 + fl + math.sin(aa) * r1 * 0.8)
        setc(ctx, '#e9b949')
        ctx.set_line_width(6)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    elif mode == 'pet':
        gp = 0.5 + 0.5 * abs(math.sin(t * 4.2))
        ellipse(ctx, 0, 92, 150, 16)
        setc(ctx, (0, 0, 0, 0.12))
        ctx.fill()
        _rat(ctx, -30 * g, 92, 1.5 * g, t, face=1, gape=gp)
        tin(ctx, 150, 96, 0.42, t)
    elif mode == 'medal':
        hy = -36 + heavy * 34
        draw_head(ctx, WHISKER, -6, hy, 0.74, eye_open=0.55 - heavy * 0.25, look=(0.0, 0.7), mouth=0.0,
                  smile=-0.3 * heavy, brows=0.5 * heavy, tilt=0.12 * heavy)
        my = hy + 118 + heavy * 16
        for sx in (-1, 1):
            poly(ctx, [(sx * 56, hy + 44), (sx * 34, hy + 50), (sx * 6, my - 34), (sx * 24, my - 40)])
            fill_stroke(ctx, '#c4443b' if sx < 0 else '#a8362f', 3)
        ctx.arc(0, my, 46, 0, 2 * math.pi)
        fill_stroke(ctx, '#e9b949', 4.5)
        ctx.arc(0, my, 34, 0, 2 * math.pi)
        setc(ctx, '#c8922e')
        ctx.set_line_width(4)
        ctx.stroke()
        for k in range(-2, 3):
            ctx.move_to(k * 10, my - 18)
            ctx.line_to(k * 10, my + 18)
        setc(ctx, '#8d641c')
        ctx.set_line_width(5)
        ctx.stroke()
    ctx.restore()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(min(a, 1.0))
    ctx.restore()


PROPS.update(drain=drain, litter=litter, pile=pile, tin=tin, tale=tale)


# ------------------------------------------------------------------ a walking cat on keyframes
class Walker:
    """Side-view cat following keys [(fraction of shot, x, y), ...]. hd = head down 0..1 (value or fn)."""

    def __init__(self, char, keys, scale, hd=0.0, face=None, eye=1.0, tail_up=1.0, step=0.055):
        self.char, self.keys, self.scale, self.hd, self.face, self.eye, self.tail_up, self.step = char, keys, scale, hd, face, eye, tail_up, step

    def pos(self, tl, d):
        f = tl / d
        ks = self.keys
        if f <= ks[0][0]:
            return ks[0][1], ks[0][2], 0.0, None
        dist = 0.0
        for (fa, xa, ya), (fb, xb, yb) in zip(ks, ks[1:]):
            seg = math.hypot(xb - xa, yb - ya)
            if f <= fb:
                k = smooth((f - fa) / max(fb - fa, 1e-6))
                dr = None if seg < 1 else (1 if xb >= xa else -1)
                return lerp(xa, xb, k), lerp(ya, yb, k), dist + seg * k, dr
            dist += seg
        return ks[-1][1], ks[-1][2], dist, None

    def state(self, tl, d):
        x, y, dist, dr = self.pos(tl, d)
        face = V(self.face, tl, d) if self.face is not None else None
        if face is None:
            face = dr
        if face is None:   # standing still: keep the direction of the last move
            face = 1
            f = tl / d
            for (fa, xa, ya), (fb, xb, yb) in zip(self.keys, self.keys[1:]):
                if fa <= f and abs(xb - xa) > 1:
                    face = 1 if xb >= xa else -1
        return x, y, dist, face

    def mouth_at(self, tl, d):
        x, y, dist, face = self.state(tl, d)
        s = self.scale * CAST[self.char]['size']
        hd = V(self.hd, tl, d)
        return x + face * (112 + 26 + hd * 14) * s, y - (178 - hd * 110) * s + 40 * s

    def draw(self, ctx, tl, tg, d, ep):
        x, y, dist, face = self.state(tl, d)
        s = self.scale * CAST[self.char]['size']
        eye = V(self.eye, tl, d) * blink(tg, 0.4)
        cat_walk(ctx, CAST[self.char]['pal'], x, y, s, tg, phase=dist * self.step / s * 0.8, face=face,
                 mouth=ep.mouth(self.char, tg), eye_open=eye, head_down=V(self.hd, tl, d), tail_up=V(self.tail_up, tl, d))


def clear_job(walker, n, f0, f1, pile_xy, sc, first=0):
    """Choreography for picking n pieces of litter off the grate between shot fractions f0..f1.
    Returns (head_down fn, removed fn, pile-count fn, carried props)."""
    def cyc(tl, d):
        c = (f1 - f0) * d / n
        k = (tl - f0 * d) / c
        return c, k

    def hd(tl, d):
        c, k = cyc(tl, d)
        if k < 0 or k >= n:
            return 0.0
        u = k - int(k)
        if u < 0.3:
            return smooth(u / 0.3)
        if u < 0.4:
            return 1.0
        if u < 0.62:
            return lerp(1.0, 0.2, smooth((u - 0.4) / 0.22))
        if u < 0.88:
            return 0.2
        return lerp(0.2, 0.0, (u - 0.88) / 0.12)

    def removed(tl, d):
        c, k = cyc(tl, d)
        return first + min(max(int(k - 0.34 + 1), 0), n)

    def piled(tl, d):
        c, k = cyc(tl, d)
        return first + min(max(int(k - 0.9 + 1), 0), n)

    def carried(i):
        def u(tl, d):
            c, k = cyc(tl, d)
            return k - i

        def xy(tl, d):
            uu = u(tl, d)
            mx, my = walker.mouth_at(tl, d)
            if uu < 0.62:
                return mx, my
            k = smooth((uu - 0.62) / 0.28)
            px, py = pile_xy[0] + PILE_AT[(first + i) % len(PILE_AT)][0] * sc, pile_xy[1] + PILE_AT[(first + i) % len(PILE_AT)][1] * sc
            # leaves the mouth where it was when the toss began
            c, _ = cyc(tl, d)
            t_rel = (f0 * d) + (i + 0.62) * c
            sx, sy = walker.mouth_at(t_rel, d)
            return lerp(sx, px, k), lerp(sy, py, k) - math.sin(k * math.pi) * 46

        return ('litter', lambda tl, d: xy(tl, d)[0], lambda tl, d: xy(tl, d)[1], sc,
                dict(i=first + i, show=lambda tl, d: 1 if 0.34 <= u(tl, d) < 0.9 else 0,
                     rot=lambda tl, d: ITEMS[first + i][3] + 3.0 * max(u(tl, d) - 0.62, 0)))

    return hd, removed, piled, [carried(i) for i in range(n)]


# ------------------------------------------------------------------ staging
CS, CART, WDRUM, W_ON, CAT, NOPUD = _ep13.CS, _ep13.CART, _ep13.WDRUM, _ep13.W_ON, _ep13.CAT, _ep13.NOPUD
cart = _ep13.cart
W_FACE = (285, 1478)
DUSK_TINT = (0.86, 0.8, 0.95)
NIGHT_TINT = (0.72, 0.76, 0.98)
TS = CAT * 1.06                      # Tiger's scale
T_HOME = (590, 1885)                 # Tiger beside Whisker's drum
DR = (800, 1846)                     # the drain
DSC = 0.9
PILE = (975, 1900)
N = len(ITEMS)


def whisker(**k):
    k.setdefault('eye', 0.0)
    return Actor('whisker', 'curl', at=W_ON, scale=CAT, **k)


def tiger(at=T_HOME, **k):
    return Actor('tiger', 'sit', at=at, scale=TS, **k)


def DRAIN(removed=0, shine=0.0):
    return ('drain', DR[0], DR[1], DSC, dict(removed=removed, shine=shine))


def PILED(n):
    return ('pile', PILE[0], PILE[1], DSC, dict(n=n))


_LT = {}


def L0(shot, lid, k=0.0):
    """Local time in a shot at which a line starts (k=0) .. ends (k=1). Only valid once the episode is built."""
    if (shot, lid) not in _LT:
        s = next(x for x in EP.shots if x.name == shot)
        _LT[(shot, lid)] = (EP.L[lid]['at'] - s.start, EP.L[lid]['dur'])
    a, dur = _LT[(shot, lid)]
    return a + k * dur


babble = lambda tl, d: 0.25 + 0.6 * abs(math.sin(tl * 9.0)) * (0.5 + 0.5 * math.sin(tl * 2.3 + 1) ** 2)
wave = lambda tl, d: 0.5 + 0.5 * math.sin(tl * 5.0)

COLD = dict(tod='morning', tint=(1.03, 0.97, 0.92), **NOPUD, rays=0.3, props_back=[WDRUM])


def cold_teller(**k):
    k.setdefault('look', (0.6, -0.6))
    return tiger((430, 1885), smile=1.0, brows=-0.3, tail=0.8, paw_raise=wave, tilt=lambda tl, d: 0.08 * math.sin(tl * 3.1), **k)


EP.shot('cold1', lines=['co1'], pre=0.4, post=0.3, music='playful', cam=move((470, 1700, 1.7), (560, 1440, 1.4), 0.4, 3.0), sfx=[(1.6, 'slide_up')], **COLD,
        props_front=[('tale', 460, 1635, 1.18, dict(a=ease(0, 1, 0.3, 1.0), mode='tale', depth=1.0, rats=lambda tl, d: smooth((tl - 1.2) / 0.4) + smooth((tl - 2.6) / 0.5),
                                                    big=lambda tl, d: 1.0 + 0.75 * smooth((tl - 3.4) / 0.7)))],
        actors=[cold_teller()])
EP.shot('cliffhanger', lines=['co2', 'co3'], pre=0.2, gap=0.4, post=1.0, music='calm', cam=move((560, 1440, 1.4), (560, 1420, 1.5)), **COLD,
        props_front=[('tale', 460, 1635, 1.18, dict(mode='tale', depth=1.0, rats=2, big=lambda tl, d: 1.75 + 0.12 * math.sin(tl * 2)))],
        actors=[cold_teller(mouth=lambda tl, d: 0 if tl > 2.6 else babble(tl, d))])
intro_slot(EP, **NOPUD)

# 1 title: sunset, Whisker asleep on the blue drum
EP.shot('title', dur=4.4, tod='sunset', cam=move((540, 800, 1.02), (540, 1000, 1.02)), music='intro', **NOPUD, rays=0.3,
        props_back=[WDRUM, DRAIN(0)], actors=[whisker()])

# 2 the good deed: Tiger carries the dripping tin back to Amma
A_X = 915
TW = Walker('tiger', [(0.0, 150, 1905), (0.16, 150, 1905), (0.56, 700, 1905)], TS, tail_up=1.0)
TIN_DOWN = (790, 1908)


def tin_xy(tl, d):
    f = tl / d
    mx, my = TW.mouth_at(tl, d)
    k = smooth((f - 0.58) / 0.07)
    return lerp(mx, TIN_DOWN[0], k), lerp(my + 22, TIN_DOWN[1], k)


EP.shot('deed', lines=['n1a', 'n1b', 'n1c'], pre=0.5, gap=0.0, post=0.9, tod='morning', music='playful', **NOPUD, rays=0.45,
        cam=move((600, 1420, 1.15), (680, 1520, 1.5)), sfx=[(0.4, 'drips'), (1.6, 'footsteps'), (6.6, 'bell'), (7.6, 'meow')],
        props_back=[WDRUM, cart(cover=0.0, fish=0.7)],
        props_front=[('amma', A_X, CART[1] + 40, CS,
                      dict(laugh=lambda tl, d: 1.0 if tl / d > 0.66 else 0.0, worry=ease(1.0, 0.0, 5.2, 6.4),
                           hand=lambda tl, d: (lerp(70, 120, smooth((tl / d - 0.62) / 0.1)), lerp(-330, -440, smooth((tl / d - 0.62) / 0.1))))),
                     ('tin', lambda tl, d: tin_xy(tl, d)[0], lambda tl, d: tin_xy(tl, d)[1], 0.62,
                      dict(wet=ease(1.0, 0.0, 4.0, 8.0), glow=ease(0.0, 0.5, 6.0, 8.0)))],
        actors=[whisker(eye=ease(0.0, 0.45, 5.0, 6.0), eye_open_r=0.0, look=(0.8, 0.4), smile=0.5), TW])

# 3 Tiger tells everyone
TELL = (430, 1885)


def teller(at=TELL, **k):
    k.setdefault('look', (0.8, -0.2))
    return tiger(at, mouth=babble, paw_raise=wave, smile=0.9, brows=-0.3, tilt=lambda tl, d: 0.08 * math.sin(tl * 3.1), tail=0.8, **k)


EP.shot('megh', lines=['n2a'], pre=0.3, post=0.3, tod='morning', **NOPUD, rays=0.4, fade=True,
        cam=move((560, 1740, 1.85), (570, 1740, 1.95)),
        props_back=[WDRUM], actors=[teller(), Actor('megh', 'sit', at=(720, 1890), scale=CAT, look=(-0.8, -0.1), smile=0.5, eye=1.0)])

EP.shot('bruno', lines=['n2b'], pre=0.15, post=0.2, tod='morning', tint=(1.05, 0.98, 0.9), **NOPUD, rays=0.4,
        cam=move((600, 1720, 1.8), (600, 1720, 1.88)),
        props_back=[WDRUM], actors=[teller(), Actor('bruno', 'sit', at=(760, 1895), scale=CAT, look=(-0.6, 0.2), eye=0.55, brows=0.7)])

EP.shot('mithu', lines=['n2c'], pre=0.15, post=0.4, tod='sunset', **NOPUD, rays=0.35,
        cam=move((560, 1760, 1.95), (570, 1765, 2.05)),
        props_back=[WDRUM],
        actors=[teller(), Actor('mithu', 'sit', at=(700, 1895), scale=CAT, look=(-0.7, 0.3), eye=ease(0.7, 0.08, 0.8, 2.6),
                                tilt=ease(0.0, 0.3, 1.2, 2.8), head_dy=ease(0, 14, 1.2, 2.8), blink=False)])

EP.shot('pigeons', lines=['n2d'], pre=0.15, post=0.6, tod='dusk', **NOPUD, sfx=[(1.7, 'whoosh')],
        cam=move((600, 1720, 1.75), (600, 1700, 1.75)),
        props_back=[WDRUM, ('pigeon', 760, 1880, 0.9),
                    ('pigeon', lambda tl, d: 860 + 260 * smooth((tl - 1.7) / 0.9), lambda tl, d: 1900 - 520 * smooth((tl - 1.7) / 0.9), 0.9)],
        actors=[teller(look=(0.8, 0.1))])

# 4 the story grows
BUB = (TELL[0] + 30, TELL[1] - 250)
EP.shot('grew', lines=['n3a', 'n3b', 'n3c'], pre=0.4, gap=0.1, post=0.7, tod='morning', tint=(1.03, 0.97, 0.92), **NOPUD, rays=0.3, fade=True,
        cam=move((560, 1440, 1.36), (575, 1425, 1.46)), sfx=[(4.9, 'tap'), (7.2, 'thud'), (9.4, 'thud')],
        props_back=[WDRUM],
        props_front=[('tale', BUB[0], BUB[1], 1.18,
                      dict(a=ease(0, 1, 0.2, 0.9), mode='tale',
                           depth=lambda tl, d: smooth((tl - L0('grew', 'n3a', 0.55)) / 1.1),
                           rats=lambda tl, d: smooth((tl - L0('grew', 'n3b', 0.1)) / 0.4) + smooth((tl - L0('grew', 'n3c', 0.4)) / 0.5),
                           big=lambda tl, d: 1.0 + 0.75 * smooth((tl - L0('grew', 'n3c', 0.72)) / 0.7) + 0.03 * math.sin(tl * 9)))],
        actors=[teller(look=(0.6, -0.6)),
                Actor('kaalu', 'sit', at=(770, 1895), scale=CAT, look=(-0.7, -0.4), eye=ease(0.8, 0.35, 2.0, 8.0), brows=0.4,
                      mouth=lambda tl, d: math.sin(min(max((tl - 7.2) / 1.6, 0), 1) * math.pi) * 0.9, talk=False)])

# 5 urgent business elsewhere
EP.shot('excuse', lines=['t0', 'n4'], pre=0.4, gap=0.5, post=0.8, tod='sunset', music='sad', **NOPUD, rays=0.3,
        cam=move((560, 1640, 1.45), (560, 1620, 1.35)), sfx=[(2.9, 'footsteps'), (3.5, 'whoosh'), (4.2, 'footsteps')],
        props_back=[WDRUM],
        actors=[Actor('megh', 'sit', at=(300, 1830), to=(-160, 1800), move=(2.7, 5.2), scale=CAT, look=(0.8, -0.1), then=None),
                Actor('kaalu', 'sit', at=(820, 1840), to=(1260, 1800), move=(3.4, 6.0), scale=CAT, look=(-0.8, -0.1), then=None),
                tiger((540, 1890), paw_raise=lambda tl, d: 0.8 * (1 - smooth((tl - 3.2) / 0.8)), smile=ease(0.9, 0.0, 3.0, 4.2),
                      brows=ease(-0.3, -0.6, 3.0, 4.5), tail=0.6,
                      look=lambda tl, d: ((-0.8 if tl < 3.6 else 0.8) if tl < 5.2 else 0.0, -0.1 if tl < 5.2 else 0.6)),
                Actor('mithu', 'sit', at=(700, 1905), to=(1240, 1905), move=(3.0, 4.6), scale=CAT, look=(-0.8, -0.3), then=None)])

# 6 "I'll listen": side by side in front of the drum
T_SIT, W_SIT = (640, 1890), (410, 1885)
T_S = lambda **k: Actor('tiger', 'sit', at=T_SIT, **k)
W_S = lambda **k: Actor('whisker', 'sit', at=W_SIT, tail_side=-1, **k)
two = lambda z0=1.75, z1=1.9: move((520, 1745, z0), (520, 1740, z1))
ct = lambda k0=1.8, k1=2.2: close('tiger', T_SIT, k0, k1)
cw = lambda k0=1.7, k1=2.0: close('whisker', W_SIT, k0, k1)
EVE = dict(tod='dusk', **NOPUD, props_back=[WDRUM, DRAIN(0)])
EP.shot('complain', lines=['t1', 'w1'], pre=0.5, gap=0.5, post=0.4, music='calm', fade=True, **EVE, cam=two(),
        actors=[W_S(look=TO_R, eye=0.75, brows=-0.4, smile=0.5), T_S(look=ease_look((0.1, 0.8), TO_L, 3, 4.2), **SAD)])
EP.shot('real_bit', lines=['t1b', 'w1b'], pre=0.3, gap=0.5, post=0.4, **EVE, cam=two(1.85, 2.0),
        actors=[W_S(look=TO_R, eye=0.7, smile=1), T_S(look=ease_look((0.3, -0.5), TO_L, 3, 4.5), eye=0.95, brows=-0.4, smile=ease(-0.6, 0.9, 1.5, 4))])
EP.shot('forget', lines=['t1c'], pre=0.3, post=0.4, **EVE, cam=ct(1.8, 2.3), props_front=[cheek('tiger', T_SIT, a=ease(0, 1, 2.5, 3.5))],
        actors=[W_S(look=TO_R, eye=0.8, brows=-0.7), T_S(look=ease_look(TO_L, (0, 0.7), 1.5, 2.8), eye=0.95, **SAD)])
EP.shot('come_here', lines=['w1c'], pre=0.3, post=0.7, **EVE, cam=cw(),
        actors=[W_S(look=TO_R, eye=0.8, brows=-0.6, smile=0.6, tilt=0.06), T_S(look=TO_L, eye=1, brows=-0.7)])

# 7 midnight: Whisker climbs down and walks to the drain
WX = DR[0] - 152                       # where Whisker stands to work
WY = 1892
WW = Walker('whisker', [(0.0, 300, 1890), (0.2, 300, 1890), (0.92, WX, WY)], CAT, tail_up=0.35, step=0.05)
EP.shot('midnight', lines=['n5a'], pre=0.8, gap=0.1, post=0.6, tod='night', card='Midnight', fade=True, music='discovery', **NOPUD,
        cam=move((585, 1400, 1.12), (640, 1500, 1.42)), sfx=[(2.4, 'thud'), (3.2, 'footsteps'), (5.4, 'footsteps'), (7.6, 'footsteps')],
        props_back=[WDRUM, DRAIN(0)],
        actors=[tiger((420, 1795), look=lambda tl, d: (lerp(-0.3, 0.9, smooth(tl / d * 1.4)), 0.3), eye=1.0, mood='alert', tail=0.3), WW])

# 8 one by one, with his teeth
WC = Walker('whisker', [(0.0, WX, WY), (1.0, WX, WY)], CAT, tail_up=0.35, face=1, eye=0.8)
HD, REM, PIL, CARRY = clear_job(WC, N, 0.06, 0.93, PILE, DSC)
WC.hd = HD
EP.shot('clearing', lines=['n6a'], pre=0.6, gap=1.0, post=3.0, tod='night', tint=NIGHT_TINT, **NOPUD,
        cam=move((770, 1670, 1.75), (800, 1700, 2.0)), sfx=[(1.2, 'tap'), (3.2, 'tap'), (5.2, 'tap'), (7.2, 'tap'), (9.2, 'tap'), (11.0, 'tap')],
        props_back=[('drain', DR[0], DR[1], DSC, dict(removed=REM, shine=lambda tl, d: smooth((tl / d - 0.7) / 0.25))),
                    ('pile', PILE[0], PILE[1], DSC, dict(n=PIL))],
        props_front=CARRY, actors=[WC])

# 9 "do you do this every night?"
NT = dict(tod='night', tint=(0.8, 0.83, 1.0), **NOPUD, props_back=[WDRUM, DRAIN(N, 1.0)])
EP.shot('every_night', lines=['t2', 'w2'], pre=0.5, gap=0.5, post=0.5, fade=True, music='wise', **NT, cam=two(),
        actors=[W_S(look=ease_look(TO_R, (-0.2, 0.6), 3.6, 4.6), eye=0.75, brows=-0.3, smile=0.6), T_S(look=TO_L, eye=1.05, brows=-0.4, smile=0.4, tilt=0.07)])
EP.shot('nobody_knows', lines=['t3', 'w3'], pre=0.2, gap=0.5, post=0.4, **NT, cam=two(1.85, 2.0),
        actors=[W_S(look=ease_look(TO_R, (0, 0.6), 4, 5.5), eye=0.75, brows=ease(-0.2, -0.8, 4, 6), smile=ease(0.5, -0.5, 4, 6)), T_S(look=TO_L, eye=1.05, brows=-0.6)])
EP.shot('snoring', lines=['w4a'], pre=0.4, post=0.9, music='home', **NT, cam=cw(1.7, 2.1),
        actors=[W_S(look=ease_look((-0.3, -0.6), TO_R, 5, 7), eye=0.7, brows=-0.3, smile=ease(0, 1.1, 4, 7)), T_S(look=TO_L, eye=1, smile=ease(0, 0.8, 6, 9))])

# 15 the next night: Tiger clears the grate alone
TX = DR[0] - 112
TC = Walker('tiger', [(0.0, 380, 1900), (0.26, TX, 1896), (1.0, TX, 1896)], TS, tail_up=0.8, eye=1.0, step=0.07)
HD2, REM2, PIL2, CARRY2 = clear_job(TC, N, 0.3, 0.9, PILE, DSC)
TC.hd = HD2
EP.shot('nextnight', lines=['n8a', 'n8b'], pre=0.8, gap=0.2, post=0.9, tod='night', card='The next night', fade=True, music='playful', **NOPUD,
        cam=move((600, 1520, 1.3), (720, 1640, 1.7)), sfx=[(1.0, 'footsteps'), (3.6, 'tap'), (4.6, 'tap'), (5.6, 'tap'), (6.6, 'tap'), (7.6, 'tap')],
        props_back=[WDRUM, ('drain', DR[0], DR[1], DSC, dict(removed=REM2, shine=lambda tl, d: smooth((tl / d - 0.75) / 0.2))),
                    ('pile', PILE[0], PILE[1], DSC, dict(n=PIL2))],
        props_front=CARRY2, actors=[whisker(), TC])

# 16 midnight: Whisker comes, looks, and goes back to bed
T_BED = (455, 1800)
WB = Walker('whisker', [(0.0, 320, 1890), (0.1, 320, 1890), (0.4, WX + 20, WY), (0.72, WX + 20, WY), (1.0, 300, 1890)], CAT, tail_up=0.35,
            step=0.05, hd=lambda tl, d: 0.55 * smooth((tl / d - 0.4) / 0.06) * (1 - smooth((tl / d - 0.54) / 0.05)),
            face=lambda tl, d: None if tl / d < 0.4 or tl / d > 0.72 else 1, eye=0.75)
EP.shot('check', lines=['n9a', 'n9b'], pre=0.7, gap=0.0, post=0.6, tod='night', card='Midnight', fade=True, music='wise', **NOPUD,
        cam=move((600, 1460, 1.25), (640, 1520, 1.42)), sfx=[(1.4, 'footsteps'), (3.0, 'footsteps'), (7.6, 'footsteps')],
        props_back=[WDRUM, DRAIN(N, 1.0)],
        actors=[Actor('tiger', 'curl', at=T_BED, scale=TS, eye=lambda tl, d: 0.0 if tl / d < 0.3 else 0.5, eye_open_r=0.0, look=(0.9, 0.2),
                      head_lift=0.15, blink=False), WB])

# 17 Tiger in the dark, giggling
GR = dict(tod='night', tint=(0.8, 0.83, 1.0), **NOPUD, props_back=[WDRUM, DRAIN(N, 1.0)])
EP.shot('grin', lines=['t4'], pre=0.6, post=0.4, music='playful', **GR, cam=move((440, 1650, 1.9), (440, 1670, 2.3)),
        actors=[whisker(smile=0.9), Actor('tiger', 'curl', at=T_BED, scale=TS, eye=0.9, eye_open_r=0.9, look=lambda tl, d: (0, 0) if tl < 3.2 else (0.3, -0.4), smile=1.2, head_lift=0.35)])
EP.shot('warm', lines=['t5'], pre=0.3, post=4.2, music='home', **GR, cam=move((440, 1670, 2.3), (450, 1640, 1.8), 4, 9),
        actors=[whisker(smile=0.9), Actor('tiger', 'curl', at=T_BED, scale=TS, eye=ease(0.95, 0.0, 6.5, 8.5), eye_open_r=ease(0.95, 0.0, 6.5, 8.5), look=(0, 0), smile=1.2, head_lift=ease(0.35, 0.05, 6.5, 8.5))])
story_end(EP, 't5')

# 18 the closing card
EP.shot('end', lines=['w5'], pre=0.8, post=3.5, music='wise', tod='sunset', **NOPUD, cam=move((560, 1450, 1.3), (570, 1460, 1.42)),
        props_back=[WDRUM, DRAIN(N, 0.6)],
        actors=[whisker(eye=0.6, eye_open_r=0.6, head_lift=0.3, smile=1.0), Actor('tiger', 'curl', at=T_BED, scale=TS, eye=0.0, smile=0.8)])
soften(EP, 'check', 'bruno')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('bruno', 'pigeons', 'real_bit', 'forget', 'nobody_knows', 'check'), hold={'warm': 2.2, 'end': 1.8})
