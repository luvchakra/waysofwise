"""Episode 36: One Samosa Too Many (was: Fill the Bowl to the Brim) (greed). Remade 2026-12-22 like season 2: Tiger
remembers being hungry, and Whisker remembers it with him. Voices: ElevenLabs.
Episode props in this file: samosa (whole / half), the spilled steel tray, Tiger's stash, crumbs, the steel tumbler
(falls and rings), the tea boy (side view, argues, turns, raises a broom), flying crows carrying samosas,
a Runner (Walker that gallops) and trips() which choreographs fetch-and-carry runs.
Amma's cart comes from ep13_rules.py. The stock foreground drum is switched off; Whisker's blue drum sits at x=210."""
import math, os, importlib.util
import cairo
import whisker.art as _art
import whisker.engine as E
from whisker.engine import *
from whisker.remake import *
from whisker.remake import tear as cheek
from whisker.art import drum as _drum, crow as _crow, cat_walk, cat_sit, TIGER, WHISKER
from whisker import voices as _voices
import soundfile as _sf, numpy as _np

_spec = importlib.util.spec_from_file_location('ep13_rules', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ep13_rules.py'))
_ep13 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ep13)          # registers amma, fishcart, wdrum in PROPS

E.foreground = lambda ctx, t: None       # no stock drum in front




EP = Episode(
    id='ep36', title='One Samosa Too Many',
    nugget='Is your tummy hungry, or just your eyes?',
    source='Tao Te Ching, chapter 9', tod='morning', rain=False, seed=36, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[excited] Samosas! A whole tray of them! All over the ground!'),
    ('co2', 'narrator', '[playfully] One for Tiger. Two for Tiger. Three for Tiger! [whispers] And then he looked back.'),
    ('co3', 'tiger', '[whispers] Just... one... more.'),
    ('n1a', 'narrator', '[playfully] Oops! The tea boy had dropped the samosas. [whispers] And nobody was looking.'),
    ('n2a', 'narrator', '[excited] So Tiger grabbed one, and zoomed home to the blue drum. Hot! Crispy! Full of potato!'),
    ('n3', 'narrator', '[playfully] Then back for number two. And back for number three.'),
    ('w1', 'whisker', '[warmly] Three! What a feast. Come and eat with me.'),
    ('t1', 'tiger', "[breathless] I can't! There are nine more!"),
    ('n5', 'narrator', '[playfully] And off he went. Number four was easy. Number five was easy.'),
    ('n6', 'narrator', '[amused] And at number six, he took one in his mouth. And one in his paw.'),
    ('n7a', 'narrator', "[worried] But you can't run very well on three legs. [playfully] Crash! Went the tea boy's cup. Ting, ting, ting."),
    ('n8', 'narrator', '[whispers] And the tea boy... turned... around. [shouting] Hey!'),
    ('n9', 'narrator', '[excited] Run, Tiger! Over the crate! Under the cart!'),
    ('n10', 'narrator', '[playfully] Plop, went one samosa. Plop, went the other.'),
    ('n11', 'narrator', '[breathless] He hid behind the dustbins. Boom, boom, boom, went his heart.'),
    ('n12', 'narrator', '[laughing] And round the corner, Kaalu was having a very nice lunch.'),
    ('n13a', 'narrator', '[sad] So Tiger crept home to his pile of samosas. [worried] And it was gone! Every crumb! The crows had found it.'),
    ('t2', 'tiger', "[crying] I had five, Whisker. And now I haven't got any."),
    ('w3', 'whisker', "[gently] Oh, come here. Did the boy frighten you?"),
    ('t3', 'tiger', "[small voice] Yes. [softly] I wasn't even hungry any more. I just kept thinking, what if there's none tomorrow?"),
    ('w4', 'whisker', '[softly] I know that thought. I was hungry for a whole winter once. [sad] My tummy forgot it. My eyes never did.'),
    ('n15', 'narrator', '[whispers] And there, next to Whisker, was one samosa. He had kept it warm.'),
    ('w5', 'whisker', "[warmly] Half for you. Half for me."),
    ('n16', 'narrator', '[softly] And Tiger ate it slowly. It was the best one of all.'),
    ('t4', 'tiger', "[happily] I'm full, Whisker. [surprised] And it was only half!"),
    ('w6', 'whisker', "[chuckles] It's bigger when there are two of us."),
    ('t5', 'tiger', "[softly] Do you ever want one more, and one more, and one more? [warmly] Me too. Now I ask my tummy first."),
    ('w7', 'whisker', "[softly] And if you're scared there won't be any tomorrow, little one, come and tell me. We'll share."),
])

# ------------------------------------------------------------------ Tiger's kinked tail
_tail0 = _art._tail


def _tail_kink(ctx, P, pts, width, s):
    if P is not TIGER:
        return _tail0(ctx, P, pts, width, s)
    (ex, ey), (px, py) = pts[-1], pts[-2]
    dx, dy = ex - px, ey - py
    n = math.hypot(dx, dy) or 1.0
    dx, dy = dx / n, dy / n
    a = 1.35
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


# ------------------------------------------------------------------ props
def samosa(ctx, x, y, s=1.0, t=0.0, rot=0.0, half=0.0, glow=0.0, eaten=0.0):
    """(x, y) = base centre. half=1 draws the left half with its potato filling showing. eaten 0..1 shrinks it."""
    if eaten >= 0.98:
        return
    if glow > 0:
        ctx.set_source(rad_grad(x, y - 16 * s, 0, 95 * s, [(0, hexc('#ffe9a0', 0.6 * glow)), (1, hexc('#ffe9a0', 0))]))
        ellipse(ctx, x, y - 16 * s, 95 * s, 95 * s)
        ctx.fill()
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    k = 1 - 0.75 * eaten
    ctx.scale(s * k, s * k)
    setc(ctx, (0, 0, 0, 0.2))
    ellipse(ctx, 0, 1, 30, 6)
    ctx.fill()

    def shape():
        ctx.move_to(-26, -3)
        ctx.curve_to(-30, 0, -24, 2, -18, 2)
        ctx.line_to(20, 2)
        ctx.curve_to(28, 2, 30, -2, 25, -8)
        ctx.line_to(7, -36)
        ctx.curve_to(3, -42, -3, -42, -6, -36)
        ctx.close_path()

    if half > 0.5:
        ctx.save()
        ctx.rectangle(-40, -50, 42, 60)
        ctx.clip()
    shape()
    ctx.set_source(lin_grad(0, -40, 0, 4, [(0, '#f3c66a'), (0.55, '#e3a244'), (1, '#b9772a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.2)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    setc(ctx, '#a8672a', 0.8)
    for bx, by in ((-8, -12), (6, -20), (10, -7), (-14, -4), (0, -28)):
        ellipse(ctx, bx, by, 2.6, 2.0)
        ctx.fill()
    ctx.move_to(-20, -3)
    ctx.curve_to(-8, -7, 8, -7, 20, -3)
    setc(ctx, '#9a5f22', 0.7)
    ctx.set_line_width(2.2)
    ctx.stroke()
    if half > 0.5:
        ctx.restore()
        ctx.move_to(2, 2)
        ctx.line_to(2, -40)
        ctx.curve_to(-3, -42, -5, -38, -6, -36)
        ctx.line_to(-12, -26)
        ctx.line_to(-8, 2)
        ctx.close_path()
        fill_stroke(ctx, '#f6e08c', 2.6)
        for bx, by, c in ((-3, -8, '#6fae4a'), (-4, -22, '#6fae4a'), (-2, -15, '#d9902e'), (-5, -30, '#d9902e')):
            setc(ctx, c)
            ellipse(ctx, bx, by, 2.6, 2.6)
            ctx.fill()
    ctx.restore()


TRAY_POS = [(-190, 8), (-150, -8), (-128, 16), (-100, 0), (-74, 14), (-52, -22), (-30, 10), (-8, -28), (20, -20),
            (46, -32), (72, -22), (98, -30)]


def tray(ctx, x, y, s=1.0, t=0.0, taken=0):
    """Dented steel tray on the ground with twelve samosas spilled on and beside it; taken = how many are gone
    (they go from the left)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.22))
    ellipse(ctx, 44, 6, 150, 20)
    ctx.fill()
    ctx.save()
    ctx.translate(44, -8)
    ctx.rotate(-0.05)
    ellipse(ctx, 0, 0, 140, 26)
    ctx.set_source(lin_grad(-140, 0, 140, 0, [(0, '#8f989f'), (0.3, '#eef2f4'), (0.6, '#b9c2c8'), (1, '#7c858c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ellipse(ctx, 0, -2, 118, 18)
    setc(ctx, '#d9dfe3')
    ctx.fill_preserve()
    setc(ctx, '#7c858c')
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.restore()
    ctx.restore()
    left = [(dy, i) for i, (dx, dy) in enumerate(TRAY_POS) if i >= int(taken)]
    for dy, i in sorted(left):
        dx = TRAY_POS[i][0]
        samosa(ctx, x + dx * s, y + dy * s, s * 1.0, t, rot=0.25 * math.sin(i * 2.3))


STASH_POS = [(0, 0), (40, 5), (-34, 6), (20, -24), (-14, -22)]
CRUMBS = [(-40, 2), (-18, -4), (4, 5), (22, -2), (44, 4), (-4, -8), (30, 8), (-30, 9), (58, 0), (12, 0)]


def stash(ctx, x, y, s=1.0, t=0.0, n=0, crumbs=0.0):
    if crumbs > 0:
        for i, (dx, dy) in enumerate(CRUMBS):
            setc(ctx, '#d9a44a' if i % 2 else '#b9772a', crumbs)
            ellipse(ctx, x + dx * s, y + dy * s, (3 + i % 3) * s, (2 + i % 2) * s)
            ctx.fill()
    order = sorted(range(min(int(n), len(STASH_POS))), key=lambda i: STASH_POS[i][1])
    for i in order:
        dx, dy = STASH_POS[i]
        samosa(ctx, x + dx * s, y + dy * s, s, t, rot=0.2 * math.sin(i * 1.7 + 1))


def tumbler(ctx, x, y, s=1.0, t=0.0, fall=0.0, ring=0.0):
    """Steel tumbler of tea. fall 0..1 tips it over to the left; ring 0..1 draws ringing arcs."""
    if fall > 0.6:
        k = (fall - 0.6) / 0.4
        ellipse(ctx, x - 78 * s, y + 2 * s, 62 * s * k, 11 * s * k)
        setc(ctx, '#8a5a34', 0.75)
        ctx.fill()
    setc(ctx, (0, 0, 0, 0.2))
    ellipse(ctx, x - 20 * s * fall, y + 2 * s, 26 * s, 6 * s)
    ctx.fill()
    ctx.save()
    ctx.translate(x - 16 * s, y)
    ctx.rotate(-fall * math.pi / 2 + (0.05 * math.sin(t * 40) * ring))
    ctx.scale(s, s)
    poly(ctx, [(0, 0), (30, 0), (36, -58), (-6, -58)])
    ctx.set_source(lin_grad(-6, 0, 36, 0, [(0, '#8f989f'), (0.3, '#f4f7f8'), (0.65, '#b9c2c8'), (1, '#737c83')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.2)
    ctx.stroke()
    ellipse(ctx, 15, -58, 21, 6)
    fill_stroke(ctx, '#8a5a34' if fall < 0.5 else '#c9d0d5', 2.6)
    ctx.restore()
    if ring > 0.02:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(3):
            f = (t * 1.6 + k / 3) % 1
            setc(ctx, (1, 0.95, 0.7, ring * (1 - f)))
            ctx.set_line_width(5 * s)
            r = (50 + 150 * f) * s
            for a0 in (-2.6, -0.9):
                ctx.new_sub_path()
                ctx.arc(x - 20 * s, y - 30 * s, r, a0, a0 + 0.9)
            ctx.stroke()


def boy(ctx, x, y, s=1.0, t=0.0, face=1, phase=0.0, arm=0.0, broom=0.0, angry=0.0, mouth=0.0):
    """The tea boy, side view. (x, y) = feet. face=1 looks right. arm = how much he waves while arguing;
    broom=1 raises a broom overhead."""
    skin, skin_d = '#c98f63', '#a9714a'
    ctx.save()
    ctx.translate(x, y - abs(math.sin(phase)) * 8 * s)
    ctx.scale(s * face, s)
    setc(ctx, (0, 0, 0, 0.22))
    ellipse(ctx, 0, 4, 80, 14)
    ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    sw = math.sin(phase) * 46

    def limb(pts, col, w):
        for c, ww in ((LINE, w + 7), (col, w)):
            ctx.move_to(*pts[0])
            for p in pts[1:]:
                ctx.line_to(*p)
            setc(ctx, c)
            ctx.set_line_width(ww)
            ctx.stroke()

    for sgn, col in ((-1, skin_d), (1, skin)):
        fx = sgn * sw
        limb([(sgn * 8, -150), (fx * 0.5 + sgn * 6, -80), (fx, -10)], col, 24)
        ellipse(ctx, fx + 12, -5, 26, 9)
        fill_stroke(ctx, '#6a4226', 3)
    limb([(-14, -318), (-34 - sw * 0.3, -262), (-30 - sw * 0.5, -212)], skin_d, 20)     # far arm
    poly(ctx, [(-46, -222), (44, -222), (52, -128), (4, -128), (0, -160), (-6, -128), (-52, -128)])
    fill_stroke(ctx, '#6b5237', 4)
    ctx.move_to(-44, -334)
    ctx.curve_to(-48, -350, 40, -352, 42, -334)
    ctx.line_to(50, -212)
    ctx.line_to(-50, -212)
    ctx.close_path()
    fill_stroke(ctx, '#4f9a6e', 4)
    for yy in (-300, -268, -236):
        ctx.move_to(-46, yy)
        ctx.line_to(46, yy)
    setc(ctx, '#3d7d57')
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.rectangle(-10, -358, 26, 22)
    fill_stroke(ctx, skin_d, 3)
    hx, hy = 8, -398
    ctx.arc(hx, hy, 50, 0, 2 * math.pi)
    fill_stroke(ctx, skin, 4)
    ctx.move_to(hx + 46, hy - 18)                         # hair
    ctx.curve_to(hx + 40, hy - 70, hx - 60, hy - 74, hx - 54, hy - 6)
    ctx.curve_to(hx - 52, hy + 14, hx - 44, hy + 26, hx - 38, hy + 30)
    ctx.curve_to(hx - 30, hy - 10, hx + 4, hy - 30, hx + 46, hy - 18)
    fill_stroke(ctx, '#211b1b', 3.5)
    ellipse(ctx, hx - 16, hy + 6, 9, 13)
    fill_stroke(ctx, skin_d, 2.6)
    ctx.move_to(hx + 48, hy)                              # nose
    ctx.curve_to(hx + 62, hy + 8, hx + 58, hy + 14, hx + 47, hy + 14)
    fill_stroke(ctx, skin, 3)
    ellipse(ctx, hx + 26, hy - 4, 6, 8 + 2 * angry)
    setc(ctx, '#1b1512')
    ctx.fill()
    ctx.move_to(hx + 12, hy - 22 - 8 * angry)
    ctx.line_to(hx + 38, hy - 20 + 4 * angry)
    setc(ctx, '#1b1512')
    ctx.set_line_width(5)
    ctx.stroke()
    if mouth > 0.08:
        ellipse(ctx, hx + 30, hy + 28, 9 + 4 * angry, 4 + 12 * mouth)
        fill_stroke(ctx, '#5a1f1f', 2.6)
    else:
        ctx.move_to(hx + 20, hy + 28)
        ctx.line_to(hx + 40, hy + 26 + 4 * angry)
        setc(ctx, '#5a1f1f')
        ctx.set_line_width(4)
        ctx.stroke()
    if broom > 0.5:                                        # near arm, with the broom raised
        wob = 0.22 * math.sin(t * 9)
        hand = (66, -420)
        ctx.save()
        ctx.translate(*hand)
        ctx.rotate(0.35 + wob)
        ctx.move_to(0, 130)
        ctx.line_to(0, -150)
        setc(ctx, LINE)
        ctx.set_line_width(13)
        ctx.stroke()
        ctx.move_to(0, 130)
        ctx.line_to(0, -150)
        setc(ctx, '#b98a4a')
        ctx.set_line_width(8)
        ctx.stroke()
        poly(ctx, [(-16, -150), (16, -150), (40, -262), (-40, -262)])
        fill_stroke(ctx, '#d8b45a', 3.5)
        setc(ctx, '#a8842e')
        ctx.set_line_width(2.5)
        for k in range(-3, 4):
            ctx.move_to(k * 4, -152)
            ctx.line_to(k * 11, -258)
        ctx.stroke()
        ctx.rectangle(-18, -162, 36, 14)
        fill_stroke(ctx, '#c4443b', 2.5)
        ctx.restore()
        limb([(14, -320), (56, -350), hand], skin, 22)
    else:
        w = abs(math.sin(t * 4.3))
        limb([(14, -320), (46, -268), (78 + 8 * math.sin(t * 5), -288 - arm * 56 * w)], skin, 22)
    ctx.restore()


def fcrow(ctx, x, y, s=1.0, t=0.0, face=1, landed=0.0, carry=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(face, 1)
    _crow(ctx, 0, 0, s, t, landed)
    if carry > 0.5:
        samosa(ctx, 70 * s, -30 * s, s * 0.8, t, rot=0.4)
    ctx.restore()


def heart(ctx, x, y, s=1.0, t=0.0, a=1.0):
    k = 1 + 0.25 * max(math.sin(t * 9.5), 0) ** 3
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s * k, s * k)
    ctx.move_to(0, 14)
    ctx.curve_to(-30, -8, -16, -30, 0, -14)
    ctx.curve_to(16, -30, 30, -8, 0, 14)
    setc(ctx, '#e0443c', a)
    ctx.fill_preserve()
    setc(ctx, LINE, a)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.restore()


def bigcrate(ctx, x, y, s=1.0, t=0.0):
    _art.crate(ctx, x - 70 * s, y, 140 * s, 110 * s)


PROPS.update(samosa=samosa, tray=tray, stash=stash, tumbler=tumbler, boy=boy, fcrow=fcrow, heart=heart, bigcrate=bigcrate,
             wdrum=lambda ctx, x, y, s=1.0, t=0.0: _drum(ctx, x, y, s, col='#2a78b0'))


# ------------------------------------------------------------------ walking / running cats on keyframes
class Walker:
    """Side-view cat following keys [(fraction of shot, x, y), ...]. hd = head down 0..1 (value or fn)."""

    def __init__(self, char, keys, scale, hd=0.0, face=None, eye=1.0, tail_up=1.0, step=0.055, run=0, bob=0.0):
        self.char, self.keys, self.scale, self.hd, self.face, self.eye, self.tail_up, self.step = char, keys, scale, hd, face, eye, tail_up, step
        self.run, self.bob = run, bob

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
        if face is None:
            face = 1
            f = tl / d
            for (fa, xa, ya), (fb, xb, yb) in zip(self.keys, self.keys[1:]):
                if fa <= f and abs(xb - xa) > 1:
                    face = 1 if xb >= xa else -1
        if self.bob and dr is not None:
            y -= abs(math.sin(dist * 0.06)) * self.bob
        return x, y, dist, face

    def mouth_at(self, tl, d):
        x, y, dist, face = self.state(tl, d)
        s = self.scale * CAST[self.char]['size']
        hd = V(self.hd, tl, d)
        return x + face * (112 + 26 + hd * 14) * s, y - (178 - hd * 110) * s + 40 * s

    def draw(self, ctx, tl, tg, d, ep):
        x, y, dist, face = self.state(tl, d)
        moving = self.pos(tl, d)[3] is not None
        s = self.scale * CAST[self.char]['size']
        eye = V(self.eye, tl, d) * blink(tg, 0.4)
        cat_walk(ctx, CAST[self.char]['pal'], x, y, s, tg, phase=dist * self.step / s * 0.8, face=face,
                 run=self.run if moving else 0, mouth=ep.mouth(self.char, tg), eye_open=eye, head_down=V(self.hd, tl, d),
                 tail_up=V(self.tail_up, tl, d))


def _bump(f, a, p, b):
    if f <= a or f >= b:
        return 0.0
    return smooth((f - a) / (p - a)) if f < p else 1 - smooth((f - p) / (b - p))


CAT = 0.8
TS = CAT * 1.06
GY = 1892
WD = ('wdrum', 210, 1738, 1.0)
W_ON = (205, 1540)
W_FACE = (150, 1478)
STASH = (350, 1912)
T_ST = 452                 # Tiger standing at the stash
T_HOME = (480, 1888)       # Tiger sitting by the stash
TRAY = (865, 1916)
T_PK = 640                 # Tiger standing at the tray
TUMB = (560, 1872)
BOY = (995, 1836)
BS = 0.82
NOPUD = dict(puddle_on=False, wet=0.35)


def trips(tr, taken0, stash0, run=1):
    """tr: [(go, at, leave, home)] shot fractions for each fetch. Returns walker, carried samosa prop, tray-taken fn, stash fn."""
    keys = [(0.0, T_ST, GY)]
    for a, b, c, e in tr:
        keys += [(a, T_ST, GY), (b, T_PK, GY), (c, T_PK, GY), (e, T_ST, GY)]
    if tr[-1][3] < 1.0:
        keys.append((1.0, T_ST, GY))

    def hd(tl, d):
        f = tl / d
        return max(max(_bump(f, b - 0.02, (b + c) / 2, c), _bump(f, e - 0.012, e + 0.012, e + 0.045)) for a, b, c, e in tr)

    w = Walker('tiger', keys, TS, hd=hd, run=run, step=0.05, tail_up=0.9)
    taken = lambda tl, d: taken0 + sum(1 for a, b, c, e in tr if tl / d >= (b + c) / 2)
    stashed = lambda tl, d: stash0 + sum(1 for a, b, c, e in tr if tl / d >= e + 0.012)
    held = lambda tl, d: 1 if any((b + c) / 2 <= tl / d < e + 0.012 for a, b, c, e in tr) else 0
    carried = ('samosa', lambda tl, d: w.mouth_at(tl, d)[0], lambda tl, d: w.mouth_at(tl, d)[1] + 16, 0.9, dict(show=held))
    return w, carried, taken, stashed


def whisker(**k):
    k.setdefault('eye', 0.0)
    return Actor('whisker', 'curl', at=W_ON, scale=CAT, **k)


def tiger(at=T_HOME, **k):
    return Actor('tiger', 'sit', at=at, scale=TS, **k)


def BOYP(**k):
    kk = dict(arm=1.0, mouth=lambda tl, d: 0.5 * abs(math.sin(tl * 7.0)) * (0.5 + 0.5 * math.sin(tl * 1.9) ** 2))
    kk.update(k)
    return ('boy', BOY[0], BOY[1], BS, kk)


def TRAYP(taken=0):
    return ('tray', TRAY[0], TRAY[1], 0.9, dict(taken=taken))


def STASHP(n=0, **k):
    return ('stash', STASH[0], STASH[1], 0.9, dict(n=n, **k))


def TUMBP(**k):
    return ('tumbler', TUMB[0], TUMB[1], 0.95, k)


_LT = {}


def L0(shot, lid, k=0.0):
    if (shot, lid) not in _LT:
        s = next(x for x in EP.shots if x.name == shot)
        _LT[(shot, lid)] = (EP.L[lid]['at'] - s.start, EP.L[lid]['dur'])
    a, dur = _LT[(shot, lid)]
    return a + k * dur


FSFX = {}     # shot -> [(fraction, name)], turned into seconds once the timing is known
WIDE_A = (610, 1500, 1.2)

# 0 cold open
EP.shot('cold1', lines=['co1'], pre=0.4, post=0.3, music='playful', **NOPUD, rays=0.35, cam=move((760, 1660, 1.6), (780, 1700, 2.1)), props_back=[WD, BOYP(), TUMBP(), TRAYP(0)],
        actors=[tiger(look=(0.9, 0.1), eye=1.15, mood='alert', brows=-0.4, smile=0.8, tail=0.8)])
EP.shot('cold2', lines=['co2'], pre=0.2, post=0.4, **NOPUD, rays=0.35, cam=move((T_HOME[0] - 40, 1760, 1.9), (T_HOME[0] - 40, 1760, 2.1)), props_back=[WD, STASHP(3)],
        actors=[tiger(look=lambda tl, d: (-0.6, 0.6) if tl < d - 2.0 else (0.9, 0.0), eye=1.1, smile=1, brows=-0.3, tail=0.9)])
EP.shot('cliffhanger', lines=['co3'], pre=0.4, post=1.2, music='tension', **NOPUD, rays=0.35, cam=move((T_HOME[0], 1770, 2.2), (T_HOME[0], 1765, 2.8)), props_back=[WD, STASHP(3)],
        actors=[tiger(look=(0.9, 0.0), eye=1.2, mood='alert', brows=-0.2, smile=0.3, tail=0.9)])
intro_slot(EP, **NOPUD)

# 1 title
EP.shot('title', dur=4.4, tod='morning', cam=move((540, 820, 1.02), (540, 1010, 1.02)), music='intro', **NOPUD, rays=0.35,
        props_back=[WD, TUMBP()], actors=[whisker(), tiger(look=(0.3, 0.2), eye=0.9, tail=0.4)])

# 2 the spill
EP.shot('spill', lines=['n1a'], pre=0.5,  post=0.5, music='playful', **NOPUD, rays=0.35,
        cam=move((640, 1500, 1.2), (760, 1660, 1.75)), sfx=[(0.5, 'thud'), (0.9, 'tap')],
        props_back=[WD, BOYP(), TUMBP(), TRAYP(0)],
        actors=[whisker(eye=ease(0.0, 0.4, 1.0, 1.8), eye_open_r=0.0, look=(0.9, 0.5)),
                tiger(look=(0.9, 0.1), eye=1.15, mood='alert', brows=-0.4, smile=ease(0, 0.8, 2.5, 4.0), tail=0.8,
                      tilt=lambda tl, d: 0.06 * math.sin(tl * 3.0))])

# 3 the first one
W1, C1, TK1, ST1 = trips([(0.05, 0.25, 0.33, 0.52)], 0, 0)
EP.shot('first', lines=['n2a'], pre=0.4, post=0.6, **NOPUD, rays=0.35,
        cam=move((640, 1640, 1.45), (470, 1760, 2.1), 3.2, 6.0),
        props_back=[WD, BOYP(), TUMBP(), ('tray', TRAY[0], TRAY[1], 0.9, dict(taken=TK1)),
                    ('stash', STASH[0], STASH[1], 0.9, dict(n=ST1))],
        props_front=[C1], actors=[whisker(eye=0.4, eye_open_r=0.0, look=(0.9, 0.5)), W1])
FSFX['first'] = [(0.05, 'runsteps'), (0.34, 'runsteps')]

# 4 a second, then a third
W2, C2, TK2, ST2 = trips([(0.03, 0.2, 0.26, 0.44), (0.5, 0.67, 0.73, 0.92)], 1, 1)
EP.shot('more', lines=['n3'], pre=0.4, post=1.3, **NOPUD, rays=0.35,
        cam=move((640, 1620, 1.4), (620, 1640, 1.5)),
        props_back=[WD, BOYP(), TUMBP(), ('tray', TRAY[0], TRAY[1], 0.9, dict(taken=TK2)),
                    ('stash', STASH[0], STASH[1], 0.9, dict(n=ST2))],
        props_front=[C2], actors=[whisker(eye=0.4, eye_open_r=0.0, look=(0.9, 0.5)), W2])
FSFX['more'] = [(0.03, 'runsteps'), (0.27, 'runsteps'), (0.5, 'runsteps'), (0.74, 'runsteps')]

# 5 "Three. That is a feast."
TWO = (350, 1700, 1.75)
EP.shot('three', lines=['w1', 't1'], pre=0.5, gap=0.55, post=0.5, music='calm', **NOPUD, rays=0.3,
        cam=move(TWO, (360, 1690, 1.9)),
        props_back=[WD, STASHP(3)],
        actors=[whisker(eye=0.5, eye_open_r=0.0, look=(0.8, 0.6), head_lift=0.4, smile=0.3),
                tiger(look=lambda tl, d: (-0.8, -0.6) if tl < L0('three', 't1', 1.0) + 0.3 else (0.9, 0.0), eye=1.1, mood='alert',
                      brows=-0.3, smile=0.6, tail=0.9, tilt=lambda tl, d: 0.05 * math.sin(tl * 12),
                      paw_raise=lambda tl, d: 0.7 * _bump(tl, L0('three', 't1', 0.0), L0('three', 't1', 0.5), L0('three', 't1', 1.0) + 0.4))])

# 6 already gone: the fourth, the fifth
W3, C3, TK3, ST3 = trips([(0.02, 0.2, 0.26, 0.45), (0.52, 0.7, 0.76, 0.95)], 3, 3)
EP.shot('easy', lines=['n5'], pre=0.3, post=0.9, music='playful', **NOPUD, rays=0.35,
        cam=move((620, 1630, 1.45), (640, 1640, 1.55)),
        props_back=[WD, BOYP(), TUMBP(), ('tray', TRAY[0], TRAY[1], 0.9, dict(taken=TK3)),
                    ('stash', STASH[0], STASH[1], 0.9, dict(n=ST3))],
        props_front=[C3], actors=[whisker(eye=0.4, eye_open_r=0.0, look=(0.9, 0.5)), W3])
FSFX['easy'] = [(0.02, 'runsteps'), (0.27, 'runsteps'), (0.52, 'runsteps'), (0.77, 'runsteps')]

# 7 two at once
W4 = Walker('tiger', [(0.0, T_ST, GY), (0.3, T_PK, GY), (1.0, T_PK, GY)], TS, run=1, step=0.05, tail_up=1.0,
            hd=lambda tl, d: _bump(tl / d, 0.28, 0.36, 0.44) + 0.75 * _bump(tl / d, 0.55, 0.64, 2.0))
PAW = lambda w: (lambda tl, d: w.state(tl, d)[0] + w.state(tl, d)[3] * 70 * TS * 0.68)
EP.shot('sixth', lines=['n6'], pre=0.3, post=0.8, music='tension', **NOPUD, rays=0.3,
        cam=move((720, 1720, 1.9), (740, 1760, 2.5)),
        props_back=[WD, BOYP(), TUMBP(),
                    ('tray', TRAY[0], TRAY[1], 0.9, dict(taken=lambda tl, d: 5 + (tl / d >= 0.36) + (tl / d >= 0.64)))],
        props_front=[('samosa', lambda tl, d: W4.mouth_at(tl, d)[0], lambda tl, d: W4.mouth_at(tl, d)[1] + 16, 0.9,
                      dict(show=lambda tl, d: 1 if 0.36 <= tl / d < 0.6 or tl / d >= 0.72 else 0)),
                     ('samosa', lambda tl, d: PAW(W4)(tl, d) + (0 if tl / d >= 0.72 else 22), GY - 4, 0.9, dict(rot=0.5, show=lambda tl, d: 1 if tl / d >= 0.6 else 0))],
        actors=[W4])

# 8 the tumbler
HIT = 0.36
W5 = Walker('tiger', [(0.0, T_PK, GY), (0.06, T_PK, GY), (0.62, 490, GY), (1.0, 490, GY)], TS, step=0.05, tail_up=0.5, bob=16,
            eye=lambda tl, d: 1.0 if tl / d < HIT else 1.25)
EP.shot('tumbler', lines=['n7a'], pre=0.3, post=0.9, **NOPUD, rays=0.3,
        cam=move((640, 1730, 2.0), (600, 1740, 2.3), shake=0.0),
        props_back=[WD, BOYP(), ('tumbler', TUMB[0], TUMB[1], 0.95,
                                 dict(fall=lambda tl, d: smooth((tl / d - HIT) / 0.05),
                                      ring=lambda tl, d: _bump(tl / d, HIT, HIT + 0.05, 1.0))),
                    TRAYP(7)],
        props_front=[('samosa', lambda tl, d: W5.mouth_at(tl, d)[0], lambda tl, d: W5.mouth_at(tl, d)[1] + 16, 0.9),
                     ('samosa', lambda tl, d: PAW(W5)(tl, d), lambda tl, d: W5.state(tl, d)[1] - 14, 0.9, dict(rot=-0.5))],
        actors=[W5])
FSFX['tumbler'] = [(HIT, 'clang'), (HIT + 0.02, 'bell'), (HIT + 0.3, 'bell')]

# 9 the boy turns around
TURN = lambda tl, d: tl >= L0('turn', 'n8', 0.6)
GRAB = lambda tl, d: tl >= L0('turn', 'n8', 0.85)
EP.shot('turn', lines=['n8'], pre=0.5, post=0.9, **NOPUD, rays=0.3,
        cam=move((780, 1600, 1.9), (805, 1570, 2.1)),
        props_back=[('boy', BOY[0], BOY[1], BS,
                     dict(face=lambda tl, d: -1 if TURN(tl, d) else 1, arm=lambda tl, d: 0.0 if TURN(tl, d) else 1.0,
                          angry=lambda tl, d: 1.0 if TURN(tl, d) else 0.0, broom=lambda tl, d: 1 if GRAB(tl, d) else 0,
                          mouth=lambda tl, d: (0.8 if GRAB(tl, d) else 0.0) if TURN(tl, d) else 0.4 * abs(math.sin(tl * 7)))),
                    ('tumbler', TUMB[0], TUMB[1], 0.95, dict(fall=1.0)), TRAYP(7)],
        sfx=[])
FSFX['turn'] = []


# 10 the chase: over the crate, under the cart; then the samosas are lost
class Chase:
    char = 'tiger'

    def __init__(self, x0, x1, span=1.0, jump=None):
        self.x0, self.x1, self.span, self.jump = x0, x1, span, jump

    def xy(self, tl, d):
        x = lerp(self.x0, self.x1, tl / (d * self.span))
        lift = 175 * math.sin(math.pi * min(max((self.jump + 120 - x) / 230, 0), 1)) if self.jump else 0.0
        return x, GY - lift

    def t_at(self, x, d):
        return (self.x0 - x) / (self.x0 - self.x1) * d * self.span

    def draw(self, ctx, tl, tg, d, ep):
        x, y = self.xy(tl, d)
        cat_walk(ctx, TIGER, x, y, TS * 0.68, tg, phase=tg * 17, run=1, face=-1, tail_up=0.3, eye_open=1.2, mouth=0.0)


def _drop(ch, x0, rest, dy0):
    """A samosa carried by a Chase cat (dy0 above the ground: 18 = hooked in a paw, 62 = in the mouth) until x0."""
    off = 53 if dy0 > 30 else 40

    def k(tl, d):
        return min(max((tl - ch.t_at(x0, d)) / 0.5, 0.0), 1.0)

    def px(tl, d):
        x, y = ch.xy(tl, d)
        return x - off if x > x0 else lerp(x0 - off, rest[0], k(tl, d))

    def py(tl, d):
        x, y = ch.xy(tl, d)
        return y - dy0 if x > x0 else lerp(GY - dy0, rest[1], k(tl, d) ** 2) - 40 * math.sin(k(tl, d) * math.pi)

    return ('samosa', px, py, 0.9, dict(rot=lambda tl, d: 0.0 if ch.xy(tl, d)[0] > x0 else 5.0 * k(tl, d) + 0.4))


CRATE = (760, 1915)
CH = Chase(1220, -260, 0.8, jump=CRATE[0])
EP.shot('chase', lines=['n9'], pre=0.25, post=0.3, **NOPUD, rays=0.3, props=False,
        cam=FnCam(lambda tl, d: (560 + 4 * math.sin(tl * 31), 1560 + 4 * math.cos(tl * 27), 1.28)),
        props_back=[('bigcrate', CRATE[0], CRATE[1], 1.0),
                    ('boy', lambda tl, d: lerp(1560, 980, smooth(tl / d)), 1870, BS,
                     dict(face=-1, broom=1, angry=1.0, mouth=0.6, phase=lambda tl, d: tl * 9))],
        props_front=[_drop(CH, -9999, (0, 0), 18), _drop(CH, -9999, (0, 0), 62), ('fishcart', 250, 1950, 0.95, dict(cover=1.0, fish=0.0))],
        actors=[CH], sfx=[(0.1, 'runsteps'), (1.4, 'runsteps'), (2.7, 'runsteps'), (0.3, 'meow')])

CH2 = Chase(1250, -250, 1.0)
DROP_P, DROP_M = 690, 300              # x where the paw / mouth samosa is lost
R_P, R_M = (650, 1925), (270, 1932)
EP.shot('drop', lines=['n10'], pre=0.2, post=0.4, **NOPUD, rays=0.3, props=False,
        cam=FnCam(lambda tl, d: (540 + 4 * math.sin(tl * 31), 1650 + 4 * math.cos(tl * 27), 1.5)),
        props_back=[('boy', lambda tl, d: lerp(1700, 1060, smooth(tl / d)), 1870, BS,
                     dict(face=-1, broom=1, angry=1.0, mouth=0.6, phase=lambda tl, d: tl * 9 if tl < d * 0.85 else 0.0))],
        props_front=[_drop(CH2, DROP_P, R_P, 18), _drop(CH2, DROP_M, R_M, 62)],
        actors=[CH2], sfx=[(0.1, 'runsteps'), (1.4, 'runsteps'), (2.7, 'runsteps')])
FSFX['drop'] = [((1250 - DROP_P) / 1500 + 0.1, 'tap1'), ((1250 - DROP_M) / 1500 + 0.1, 'tap1')]

# 11 behind the dustbins
EP.shot('hide', lines=['n11'], pre=0.4, post=0.8, **NOPUD, rays=0.25, props=False,
        cam=move((620, 1700, 1.75), (660, 1720, 2.1)), sfx=[(1.2, 'thud'), (1.75, 'thud'), (2.3, 'thud'), (2.85, 'thud'), (3.4, 'thud'), (3.95, 'thud'), (4.5, 'thud')],
        props_front=[('dustbin', 390, 1935, 1.3), ('dustbin', 600, 1945, 1.35),
                     ('heart', 820, 1700, 1.2, dict(a=ease(0, 1, 1.0, 1.5)))],
        actors=[tiger((738, 1895), look=(0.9, 0.2), eye=1.25, mood='alert', brows=-0.7, fur_spiky=0.8,
                      head_dx=ease(0, 16, 2.2, 3.2), tilt=0.12, tail=0.1)])

# 12 Kaalu, very pleased with life
EP.shot('kaalu', lines=['n12'], pre=0.4, post=0.9, **NOPUD, rays=0.35, props=False, music='playful',
        cam=move((600, 1740, 1.9), (590, 1750, 2.2)),
        props_back=[('bigcrate', CRATE[0] + 130, CRATE[1] - 20, 1.0)],
        props_front=[('samosa', 540, 1932, 0.95, dict(eaten=lambda tl, d: smooth(tl / (d * 0.8)), half=lambda tl, d: 1 if tl > d * 0.3 else 0)),
                     ('samosa', 460, 1929, 0.95)],
        actors=[Actor('kaalu', 'eat', at=(690, 1905), scale=CAT, face=-1)])

# 13 back to the drum: the stash is gone
W6 = Walker('tiger', [(0.0, 1130, GY), (0.42, 520, GY), (1.0, 520, GY)], TS, step=0.05, tail_up=0.1,
            hd=lambda tl, d: 0.3 + 0.5 * smooth((tl / d - 0.4) / 0.1), eye=0.8)


def crow_fly(i, t0):
    sx, sy = STASH[0] + (-30, 40)[i], STASH[1] - 8
    k = lambda tl: min(max((tl - t0) / 3.2, 0), 1.3)
    return ('fcrow', lambda tl, d: sx + (300 + 160 * i) * k(tl) ** 1.2, lambda tl, d: sy - 900 * k(tl) ** 1.4 - 20 * math.sin(tl * 9),
            0.95, dict(landed=lambda tl, d: 1.0 if tl < t0 else 0.0, face=1))


EP.shot('gone', lines=['n13a'], pre=0.4, post=0.7, music='sad', **NOPUD, rays=0.3, fade=True,
        cam=move((560, 1560, 1.3), (440, 1620, 1.6)), sfx=[(1.0, 'crow'), (2.4, 'crow'), (1.2, 'whoosh')],
        props_back=[WD, STASHP(0, crumbs=1.0)],
        props_front=[crow_fly(0, 1.0), crow_fly(1, 1.5)],
        actors=[whisker(eye=0.4, eye_open_r=0.0, look=(0.9, 0.5), head_lift=0.3), W6])

# 14 heart to heart: nothing at all
ONE = (318, 1532)
DRUMW = dict(eye=0.6, eye_open_r=0.0, look=(0.8, 0.6), head_lift=0.5)
EP.shot('nothing', lines=['t2', 'w3'], pre=0.6, gap=0.5, post=0.4, **NOPUD, rays=0.25, cam=move(TWO, (345, 1690, 1.9)), props_back=[WD, STASHP(0, crumbs=1.0)],
        props_front=[cheek('tiger', T_HOME, scale=TS, a=ease(0, 1, 1, 2))],
        actors=[whisker(brows=-0.6, **DRUMW), tiger(look=ease_look((-0.2, 0.8), (-0.8, -0.7), 4, 5), eye=0.95, tail=0.0, **SAD)])
EP.shot('tomorrow', lines=['t3'], pre=0.3, post=0.5, music='calm', **NOPUD, rays=0.25, cam=close('tiger', T_HOME, 1.9, 2.2, scale=TS), props_back=[WD, STASHP(0, crumbs=1.0)],
        actors=[tiger(look=ease_look((-0.6, -0.5), (0, 0.7), 1.5, 2.5), eye=0.9, tail=0.0, **SAD)])
EP.shot('winter', lines=['w4'], pre=0.4, post=0.6, **NOPUD, rays=0.25, cam=move(TWO, (330, 1690, 1.95)), props_back=[WD, STASHP(0, crumbs=1.0)],
        actors=[whisker(eye=0.55, eye_open_r=0.0, look=ease_look((0.8, 0.6), (0.2, 0.7), 2, 3.5), head_lift=0.4, brows=-0.7), tiger(look=(-0.8, -0.7), eye=1, brows=-0.7, smile=-0.6, tail=0.2)])

# 15 one samosa, kept warm
EP.shot('one', lines=['n15'], pre=0.5, post=0.8, music='home', **NOPUD, rays=0.4,
        cam=move((275, 1508, 2.0), (262, 1508, 2.6)), sfx=[(1.6, 'bell')],
        props_back=[WD], props_front=[('samosa', ONE[0], ONE[1], 0.95, dict(glow=ease(0, 1, 0.8, 2.0)))],
        actors=[whisker(eye=0.5, look=(0.6, 0.3), smile=0.5, head_lift=0.5)])

# 17 "Half is yours."
HALF_REST = (402, 1916)
HK = lambda tl, d: smooth((tl - L0('half', 'w5', 0.22)) / 0.9)
EP.shot('half', lines=['w5'], pre=0.5, post=0.8, **NOPUD, rays=0.3,
        cam=move((340, 1690, 1.9), (360, 1700, 2.0)), sfx=[],
        props_back=[WD, STASHP(0, crumbs=1.0)],
        props_front=[('samosa', ONE[0] - 6, ONE[1], 0.95, dict(half=1.0)),
                     ('samosa', lambda tl, d: lerp(ONE[0] + 12, HALF_REST[0], HK(tl, d)),
                      lambda tl, d: lerp(ONE[1], HALF_REST[1], HK(tl, d) ** 2) - 60 * math.sin(HK(tl, d) * math.pi), 0.95,
                      dict(half=1.0, rot=lambda tl, d: 2 * math.pi * HK(tl, d)))],
        actors=[whisker(eye=0.55, eye_open_r=0.0, look=(0.8, 0.6), smile=0.6, head_lift=0.5),
                tiger(look=lambda tl, d: (-0.8, lerp(-0.7, 0.7, HK(tl, d))), eye=1.1, brows=-0.4, smile=ease(-0.2, 0.6, 3.0, 5.0), tail=0.5)])
FSFX['half'] = []

# 18 Tiger eats the half very slowly
EP.shot('ate', lines=['n16'], pre=0.5, post=1.2, **NOPUD, rays=0.35,
        cam=move((430, 1780, 2.3), (430, 1790, 2.7)),
        props_back=[WD, STASHP(0, crumbs=0.6)],
        props_front=[('samosa', HALF_REST[0], HALF_REST[1], 0.95, dict(half=1.0, eaten=lambda tl, d: 0.9 * smooth(tl / d)))],
        actors=[Actor('tiger', 'walk', at=(498, GY), scale=TS, face=-1, tail_up=0.4,
                      head_down=lambda tl, d: 0.85 + 0.12 * abs(math.sin(tl * 2.6)), mouth=lambda tl, d: 0.6 * abs(math.sin(tl * 2.6)), eye=0.5)])

# 19 full
EP.shot('full', lines=['t4', 'w6'], pre=0.5, gap=0.5, post=0.8, music='playful', **NOPUD, rays=0.3, cam=move(TWO, (340, 1685, 1.95)), props_back=[WD],
        actors=[whisker(smile=1, **DRUMW), tiger(look=(-0.8, -0.7), eye=1.0, brows=-0.3, smile=1.2, tail=0.8)])
# 20 Tiger, to the children
EP.shot('ask_tummy', lines=['t5'], pre=0.6, post=4.2, tod='sunset', fade=True, music='home', **NOPUD, rays=0.4, cam=move((350, 1700, 1.95), (355, 1660, 1.65)), props_back=[WD],
        actors=[whisker(eye=0.45, eye_open_r=0.0, look=(0.8, 0.6), head_lift=0.4, smile=1), tiger(look=EYES, eye=1, brows=-0.2, smile=0.9, tail=0.6)])
story_end(EP, 't5')
# 21 the closing card
EP.shot('end', lines=['w7'], pre=1.0, post=3.5, tod='sunset', music='wise', **NOPUD, rays=0.4, cam=move((400, 1470, 1.3), (410, 1480, 1.42)),
        props_back=[WD],
        actors=[whisker(eye=0.3, eye_open_r=0.0, smile=1.0), Actor('tiger', 'curl', at=(470, 1880), scale=TS, eye=0.0, smile=0.8)])
soften(EP, 'nothing', 'full', 'easy', 'sixth', 'half')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('cold2', 'drop', 'full', 'more'), hold={'ask_tummy': 2.2, 'end': 1.8})

SI = {s.name: i for i, s in enumerate(EP.shots)}

# ------------------------------------------------------------------ extra sounds
from whisker import score as _score
_sfx0 = _score.Mix.sfx_at


def _sfx(self, t, name):
    SR = _score.SR
    if name == 'runsteps':
        for k in range(7):
            m = int(0.06 * SR)
            tm = _np.arange(m) / SR
            self.add(self.sfx, t + k * 0.11, _score.lp(self.rng.standard_normal(m), 1400) * _np.exp(-tm * 70), 0.10)
    elif name == 'tap1':
        m = int(0.12 * SR)
        tm = _np.arange(m) / SR
        self.add(self.sfx, t, _score.lp(self.rng.standard_normal(m), 700) * _np.exp(-tm * 40), 0.2)
    elif name == 'clang':
        m = int(1.6 * SR)
        tm = _np.arange(m) / SR
        s = sum(_np.sin(2 * _np.pi * f * tm) * _np.exp(-tm * dk) * g for f, dk, g in
                ((1320, 5, 1.0), (2110, 7, 0.7), (3470, 9, 0.5), (4890, 12, 0.3), (640, 8, 0.5)))
        s[:int(0.01 * SR)] += self.rng.standard_normal(int(0.01 * SR)) * 0.8
        self.add(self.sfx, t, s, 0.11)
    else:
        _sfx0(self, t, name)


_score.Mix.sfx_at = _sfx

# fraction-timed sounds need the shot lengths
EP.build()
for _name, _items in FSFX.items():
    if _name not in SI:      # left out of the 2:59 copy
        continue
    _s = EP.shots[SI[_name]]
    _s.sfx = list(_s.sfx) + [(f * _s.dur, nm) for f, nm in _items]
