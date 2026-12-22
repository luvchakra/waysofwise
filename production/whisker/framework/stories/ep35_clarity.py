"""Episode 35: The Slowest Walk in the World (was: Seeing the Small Is Called Clarity) (awareness). Remade 2026-12-22 like
season 2: a very fast Tiger, a very slow walk, and Megh, who has a secret. Voices: ElevenLabs.

Everything episode-specific lives in this file (shared framework code is untouched):
- set 'lane': a long side-on strip of the alley (Megh's wall, tea stall + tea man, cracked brick, ants on the
  gutter, the tailor's freshly painted green door, bunting, washing line). The camera can zoom far into it.
- set 'paw': macro of Megh's paw, the thorn and Tiger pulling it.
- shot.fx = dict(blur=, hblur=): the whole set layer is blurred (rack focus / motion streaks); shot.top = props
  drawn sharp above the blurred layer; shot.fg = props drawn in front of the stock blue drum.
- Tiger's kinked tail (from story 15 on) by wrapping art._tail in this process.
- props: catp (any cat as a prop), bubble (sweets thought bubble), speed, lights, cart, laddoo, bunting, greendoor.
- sounds: ting, hum, wind, pop, sigh, runsteps.
"""
import math, random
import numpy as np
import cairo
from PIL import Image, ImageFilter
import whisker.engine as _eng
import whisker.art as _art
import whisker.score as _sc
from whisker.engine import *
from whisker.remake import *
from whisker.art import W, H

S = SPOTS
EP = Episode(
    id='ep35', title='The Slowest Walk in the World',
    nugget='Tiptoe slowly. The tiny things are hiding!',
    source='Tao Te Ching, chapter 52', tod='morning', rain=False, seed=35, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[excited] Zoom! There went Tiger! Past the wall! Past the tea stall! Past everybody!'),
    ('co2', 'narrator', "[softly] He was going so fast, he didn't see Megh. [worried] And Megh wasn't all right."),
    ('co3', 'narrator', '[whispers] She was hiding something, in one little paw. And nobody had noticed.'),
    ('n1', 'narrator', '[playfully] Tiger came racing home, already talking.'),
    ('t1', 'tiger', "[excited] Whisker! The festival's on Friday! There'll be three carts of sweets! And I know just where to stand, and..."),
    ('w1', 'whisker', "[playfully] What colour is the tailor's door?"),
    ('t2', 'tiger', "[confused] What? Brown. It's always brown."),
    ('w2', 'whisker', '[amused] He painted it this morning. And who was on the wall, when you ran by?'),
    ('n2', 'narrator', "[thoughtful] Tiger thought very hard. And he didn't know."),
    ('n3', 'narrator', "[amused] His paws were here in the lane. But his head had run all the way to Friday."),
    ('t3', 'tiger', "[sulkily] I like going fast."),
    ('w5', 'whisker', '[playfully] I know. So let us have a race. [whispers] The slowest one wins.'),
    ('n4', 'narrator', '[slowly] One paw. And then... the next. It was the slowest walk in the world. [whispers] And things began to peep out.'),
    ('n5', 'narrator', "[amazed] The door was green! And still wet!"),
    ('n6', 'narrator', '[softly] The wind smelled of rain.'),
    ('n7', 'narrator', '[playfully] The wall had a brand-new crack, just like a smile.'),
    ('n8', 'narrator', '[whispers] And a row of tiny ants was crossing the gutter on a stick, with their shopping. Heave. Ho. Heave. Ho.'),
    ('n9', 'narrator', "[warmly] Even the tea man was humming."),
    ('t4', 'tiger', "[amazed] Was all this here before?"),
    ('w6', 'whisker', '[chuckles] All of it. You were in Friday.'),
    ('n10', 'narrator', '[softly] And then Tiger saw Megh, sitting where she always sat.'),
    ('n10b', 'narrator', '[whispers] And this time, he saw her paw. She was holding it up. Just a tiny bit.'),
    ('t5', 'tiger', "[gently] Megh? Does your paw hurt?"),
    ('m1', 'megh', "[small voice] It's only a thorn. Since yesterday. I didn't want to be a bother."),
    ('t5b', 'tiger', "[softly] You're not a bother. You're Megh."),
    ('n11', 'narrator', '[whispers] He tried once. He tried twice. He tried ever so gently. [excited] And pop! Out it came.'),
    ('m2', 'megh', "[softly] Everybody said good morning. But nobody saw. [voice breaking] You saw."),
    ('t6', 'tiger', "[sad] I ran right past you this morning. I'm sorry, Megh."),
    ('m3', 'megh', '[warmly] You came back slowly. I liked that better.'),
    ('n12', 'narrator', '[happily] And on Friday, there were three carts of sweets. And Tiger ate one laddoo. Very, very slowly.'),
    ('t7', 'tiger', "[warmly] Is there somebody who says, I'm fine, in a very small voice? [softly] Go slowly. Look at their paws."),
    ('w7', 'whisker', '[softly] Run, little one. Running is lovely. And now and then, walk slowly with somebody you love.'),
])


# ================================================================== Tiger's kinked tail
def _bez(p0, p1, p2, p3, n=12):
    out = []
    for i in range(n + 1):
        u = i / n
        a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


if not getattr(_art, '_ep35_tail', False):
    _orig_tail = _art._tail

    def _tail_kink(ctx, P, pts, width, s):
        if P is not TIGER:
            return _orig_tail(ctx, P, pts, width, s)
        line = _bez(*pts[:4])
        if len(pts) > 4:
            line += _bez(pts[3], *pts[4:7])[1:]
        k = int(len(line) * 0.66)
        cx, cy = line[k]
        ang = 1.05                                   # the kink: the tip turns sharply aside
        ca, sa = math.cos(ang), math.sin(ang)
        bent = line[:k + 1] + [(cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca)
                               for x, y in line[k + 1:]]
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_join(cairo.LINE_JOIN_MITER)
        for col, w_, dash in ((P['line'], width + 8 * s, None), (P['body'], width, None),
                              (P['stripe'], width * 0.9, [10 * s, 18 * s])):
            ctx.move_to(*bent[0])
            for p in bent[1:]:
                ctx.line_to(*p)
            if dash:
                ctx.set_dash(dash)
            setc(ctx, col)
            ctx.set_line_width(w_)
            ctx.stroke()
            ctx.set_dash([])
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)

    _art._tail = _tail_kink
    _art._ep35_tail = True


# ================================================================== cats as props
def catp(ctx, x, y, s=1.0, t=0.0, char='tiger', pose='sit', face=1, phase=None, rot=0.0, **kw):
    """Any cat as a prop. pose: sit | walk | run | curl. s is the on-screen scale before the cast size."""
    P = CAST[char]['pal']
    s2 = s * CAST[char]['size']
    m = max(EP.mouth(char, t), kw.pop('mouth', 0.0))
    ctx.save()
    if rot:
        ctx.translate(x, y)
        ctx.rotate(rot)
        ctx.translate(-x, -y)
    if pose == 'sit':
        eye = kw.pop('eye', 1.0) * (blink(t, sum(map(ord, char)) % 7 * 0.37) if kw.pop('blink', True) else 1)
        cat_sit(ctx, P, x, y, s2, t, eye_open=eye, mouth=m, **kw)
    elif pose in ('walk', 'run'):
        cat_walk(ctx, P, x, y, s2, t, phase=t * (16 if pose == 'run' else 7) if phase is None else phase,
                 run=1 if pose == 'run' else 0, face=face, mouth=m, eye_open=kw.pop('eye', 1.0), **kw)
    elif pose == 'curl':
        cat_curl(ctx, P, x, y, s2, t, eye_open=kw.pop('eye', 0.0), mouth=m, **kw)
    ctx.restore()


def cat(char, pose, x, y, sc, **k):
    return ('catp', x, y, sc, dict(char=char, pose=pose, **k))


def PR(name, x, y, sc=1.0, **k):
    return (name, x, y, sc, k)


# ================================================================== small props
def jalebi(ctx, x, y, r):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for col, w_ in (('#a8480c', r * 0.42), ('#f08a1c', r * 0.28)):
        ctx.new_path()
        for i in range(60):
            a = i / 59 * 4.6 * math.pi
            rr = r * (0.12 + 0.88 * i / 59)
            px, py = x + math.cos(a) * rr, y + math.sin(a) * rr * 0.92
            ctx.line_to(px, py)
        setc(ctx, col)
        ctx.set_line_width(w_)
        ctx.stroke()
    setc(ctx, '#ffd9a0', 0.7)
    ellipse(ctx, x - r * 0.35, y - r * 0.5, r * 0.16, r * 0.08)
    ctx.fill()


def laddoo(ctx, x, y, s=1.0, t=0.0, bite=0.0):
    r = 30 * s
    ellipse(ctx, x, y + r * 0.85, r * 1.0, r * 0.25)
    setc(ctx, (0, 0, 0, 0.25))
    ctx.fill()
    ellipse(ctx, x, y, r, r)
    ctx.set_source(rad_grad(x - r * 0.3, y - r * 0.35, r * 0.1, r * 1.1, [(0, '#ffe08a'), (0.6, '#f2b53a'), (1, '#c8801a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3 * s)
    ctx.stroke()
    rnd = random.Random(4)
    for _ in range(9):
        a, rr = rnd.uniform(0, 6.28), rnd.uniform(0, r * 0.75)
        setc(ctx, '#b86a14', 0.7)
        ellipse(ctx, x + math.cos(a) * rr, y + math.sin(a) * rr, 2.4 * s, 2.4 * s)
        ctx.fill()
    if bite > 0.01:
        setc(ctx, '#3a3230')
        ellipse(ctx, x + r * 0.75, y - r * 0.55, r * 0.55 * bite, r * 0.5 * bite)
        ctx.fill()


def bubble(ctx, x, y, s=1.0, t=0.0, a=1.0, pop=0.0):
    """Thought bubble full of Friday's sweets. (x, y) = centre of the cloud. pop 0..1 bursts it."""
    if a <= 0.01 or pop >= 1:
        return
    ctx.save()
    ctx.translate(x, y + math.sin(t * 2.2) * 6 * s)
    sc = s * (1 + 0.35 * pop)
    ctx.scale(sc, sc)
    ctx.push_group()
    for dx, dy, r in ((-150, 150, 16), (-112, 112, 26)):
        ellipse(ctx, dx, dy, r, r)
        fill_stroke(ctx, '#fffaf0', 4)
    blobs = [(-80, 10, 70), (0, -40, 86), (84, -4, 72), (40, 46, 70), (-36, 48, 66), (-110, -30, 50), (110, 40, 46)]
    for bx, by, r in blobs:
        ellipse(ctx, bx, by, r + 4, r + 4)
        setc(ctx, LINE)
        ctx.fill()
    for bx, by, r in blobs:
        ellipse(ctx, bx, by, r, r)
        setc(ctx, '#fffaf0')
        ctx.fill()
    b1 = abs(math.sin(t * 4.0)) * 10
    b2 = abs(math.sin(t * 4.0 + 1.2)) * 10
    jalebi(ctx, -58, 4 - b1, 46)
    laddoo(ctx, 34, -22 - b2, 1.15)
    laddoo(ctx, 78, 30 - b1, 0.95)
    laddoo(ctx, 6, 40 - b2 * 0.6, 0.8)
    for k in range(3):                                # little sparkles
        f = (t * 0.9 + k / 3) % 1
        setc(ctx, '#f2a03a', 1 - f)
        px, py = -120 + k * 115, -90 - f * 26
        ctx.move_to(px - 9, py)
        ctx.line_to(px + 9, py)
        ctx.move_to(px, py - 9)
        ctx.line_to(px, py + 9)
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a * (1 - pop))
    ctx.restore()


def speed(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Speed lines and dust around a running cat at (x, y)."""
    rnd = random.Random(8)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(16):
        yy = y - rnd.uniform(-60, 620)
        ln = rnd.uniform(140, 380)
        xx = x + 760 - ((k * 211 + t * rnd.uniform(2400, 3600)) % 1700)
        setc(ctx, (1, 1, 1, 0.5 * a))
        ctx.move_to(xx, yy)
        ctx.line_to(xx - ln, yy)
        ctx.set_line_width(rnd.uniform(3, 8))
        ctx.stroke()
    for k in range(5):
        f = (t * 2.6 + k / 5) % 1
        setc(ctx, (0.93, 0.86, 0.76, 0.6 * (1 - f) * a))
        ellipse(ctx, x - 150 - f * 330, y - 16 - f * 50 + math.sin(k * 3) * 10, 22 + f * 56, 16 + f * 36)
        ctx.fill()


def flags(ctx, x0, y0, x1, y1, t, sag=40, n=11, wind=0.5, size=1.0):
    """A string of festival bunting between two points."""
    cols = ['#f08a1c', '#e23a6c', '#3fa05a', '#f2c230', '#2f80c0', '#f4efe2']
    ctx.move_to(x0, y0)
    ctx.curve_to(lerp(x0, x1, .33), y0 + sag, lerp(x0, x1, .66), y1 + sag, x1, y1)
    setc(ctx, (0.2, 0.15, 0.12, 0.9))
    ctx.set_line_width(2.5 * size)
    ctx.stroke()
    for k in range(n):
        u = (k + 0.5) / n
        px = lerp(x0, x1, u)
        py = lerp(y0, y1, u) + sag * 0.75 * 4 * u * (1 - u)
        wv = math.sin(t * 5.5 + k * 1.3) * 7 * wind * size
        w_ = (x1 - x0) / n * 0.36
        poly(ctx, [(px - w_, py), (px + w_, py), (px - 14 * wind * size + wv, py + 52 * size + wv * 0.4)])
        fill_stroke(ctx, cols[k % len(cols)], 2 * size)


def bunting_alley(ctx, x=0, y=0, s=1.0, t=0.0, wind=0.5):
    """Festival bunting strung across the stock alley at three depths."""
    for u, v, sag, n, sz in ((0.2, 0.62, 80, 13, 1.0), (0.45, 0.66, 50, 11, 0.7), (0.72, 0.7, 30, 9, 0.45)):
        a, b = wall_pt(-1, u, v), wall_pt(1, u, v)
        flags(ctx, a[0], a[1], b[0], b[1], t + u * 9, sag=sag, n=n, wind=wind, size=sz)


def greendoor(ctx, x=0, y=0, s=1.0, t=0.0):
    """Repaints the stock alley's near right-hand door: the tailor painted it green this morning."""
    wall_quad(ctx, 1, 0.06, 0.2, 0.0, 0.33)
    fill_stroke(ctx, '#2f7d46', 4)
    wall_quad(ctx, 1, 0.08, 0.18, 0.02, 0.3)
    setc(ctx, '#46b866')
    ctx.fill()
    wall_quad(ctx, 1, 0.1, 0.115, 0.04, 0.28)
    setc(ctx, '#c8f2c0', 0.55)
    ctx.fill()


def lights(ctx, x=0, y=0, s=1.0, t=0.0, a=1.0):
    """Strings of festival bulbs across the stock alley."""
    cols = ['#ffd24a', '#ff7a4a', '#6ad0ff', '#ff6aa8', '#9af07a']
    for u, v, sag, n, sz in ((0.12, 0.5, 110, 15, 1.0), (0.34, 0.58, 70, 13, 0.75), (0.58, 0.64, 44, 11, 0.5),
                             (0.8, 0.7, 24, 9, 0.32)):
        p0, p1 = wall_pt(-1, u, v), wall_pt(1, u, v)
        ctx.move_to(*p0)
        ctx.curve_to(lerp(p0[0], p1[0], .33), p0[1] + sag, lerp(p0[0], p1[0], .66), p1[1] + sag, *p1)
        setc(ctx, (0.1, 0.08, 0.1, 0.9))
        ctx.set_line_width(2.5 * sz)
        ctx.stroke()
        for k in range(n):
            q = (k + 0.5) / n
            px = lerp(p0[0], p1[0], q)
            py = lerp(p0[1], p1[1], q) + sag * 0.75 * 4 * q * (1 - q) + 8 * sz
            tw = 0.75 + 0.25 * math.sin(t * 3.1 + k * 2.3 + u * 20)
            c = hexc(cols[(k + int(u * 10)) % len(cols)])
            ctx.set_source(rad_grad(px, py, 2, 70 * sz, [(0, (c[0], c[1], c[2], 0.55 * tw * a)), (1, (c[0], c[1], c[2], 0))]))
            ellipse(ctx, px, py, 70 * sz, 70 * sz)
            ctx.fill()
            ellipse(ctx, px, py, 9 * sz, 11 * sz)
            setc(ctx, mix(cols[(k + int(u * 10)) % len(cols)], '#ffffff', 0.45 * tw))
            ctx.fill()


def cart(ctx, x, y, s=1.0, t=0.0, kind=0):
    """A festival sweet cart. (x, y) = ground centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.set_source(rad_grad(0, -260, 10, 380, [(0, (1, 0.85, 0.5, 0.5)), (1, (1, 0.7, 0.4, 0))]))
    ellipse(ctx, 0, -260, 380, 380)
    ctx.fill()
    for wx in (-120, 120):
        ellipse(ctx, wx, -50, 50, 50)
        fill_stroke(ctx, '#3a2a22', 5)
        ellipse(ctx, wx, -50, 14, 14)
        fill_stroke(ctx, '#c9a24a', 3)
        for k in range(8):
            a = k * math.pi / 4
            ctx.move_to(wx, -50)
            ctx.line_to(wx + math.cos(a) * 46, -50 + math.sin(a) * 46)
            setc(ctx, '#8a6a4a')
            ctx.set_line_width(3)
            ctx.stroke()
    ctx.rectangle(-190, -190, 380, 100)
    fill_stroke(ctx, ['#c43a4a', '#2f80a0', '#d8862a'][kind % 3], 5)
    for k in range(6):
        poly(ctx, [(-190 + k * 63.3, -190), (-158 + k * 63.3, -150), (-127 + k * 63.3, -190)])
        setc(ctx, '#f6e2a8')
        ctx.fill()
    for px in (-180, 172):
        ctx.rectangle(px, -470, 9, 280)
        fill_stroke(ctx, '#5a3a20', 3)
    for k in range(7):
        poly(ctx, [(-210 + k * 60, -500), (-150 + k * 60, -500), (-150 + k * 60, -440), (-180 + k * 60, -424),
                   (-210 + k * 60, -440)])
        fill_stroke(ctx, '#f29a1a' if k % 2 == 0 else '#fff1d0', 3)
    # heaps of sweets
    rnd = random.Random(kind + 2)
    for hx, col in ((-120, '#f2b53a'), (0, '#f08a1c'), (118, '#f6e7c8')):
        for row in range(4):
            for k in range(4 - row):
                ex = hx + (k - (3 - row) / 2) * 26
                ey = -204 - row * 20
                ellipse(ctx, ex, ey, 14, 13)
                fill_stroke(ctx, mix(col, '#ffffff', rnd.random() * 0.25), 2)
    ellipse(ctx, 0, -400, 16, 20)                       # hanging lantern
    setc(ctx, '#ffe9a0')
    ctx.fill()
    ctx.restore()


PROPS.update(catp=catp, bubble=bubble, speed=speed, laddoo=laddoo, bunting=bunting_alley, greendoor=greendoor,
             lights=lights, cart=cart)

# ================================================================== SET: the lane (side-on strip)
GY = 1480            # where the wall meets the street
MEGH_X, WALL_TOP = 930, 1132
MEGH_S = 1.25
TEA_X = 1960
BRX, BRY = 2756, 1004    # exposed brick patch (top-left)
BW, BH = 104, 46
CRK = (BRX + 2 * BW + 52, BRY + 6 * BH + 23)   # centre of the third brick in the row at cat's eye level
ANT = (3040, GY + 44)                        # where the ants cross the gutter
DOOR_X = 3950                                # centre of the tailor's door
DRUM_X = 5060
_SECT = [(-900, 1500, '#dcab72', '#b98048'), (1500, 2560, '#74b0aa', '#44878a'), (2560, 3620, '#dfa491', '#bb7662'),
         (3620, 4330, '#f1e5cc', '#cfb894'), (4330, 7500, '#dcab72', '#b98048')]


def _note(ctx, x, y, s, a, kind=0):
    setc(ctx, (0.16, 0.1, 0.2, a))
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(-0.35)
    ellipse(ctx, 0, 0, 11 * s, 8 * s)
    ctx.fill()
    ctx.restore()
    ctx.move_to(x + 9 * s, y - 2 * s)
    ctx.line_to(x + 9 * s, y - 46 * s)
    if kind:
        ctx.line_to(x + 30 * s, y - 34 * s)
    ctx.set_line_width(4 * s)
    ctx.stroke()


def _ant(ctx, x, y, ang, s, t, carry=None):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(ang)
    ctx.scale(s, s)
    setc(ctx, (0.13, 0.07, 0.05))
    ctx.set_line_width(0.9)
    for k in (-1, 0, 1):                            # legs
        sw = math.sin(t * 16 + k * 2.1) * 2.2
        for side in (-1, 1):
            ctx.move_to(k * 2.4, 0)
            ctx.line_to(k * 3.6 + sw * side, side * 4.2)
            ctx.line_to(k * 4.6 + sw * side, side * 7.0)
        ctx.stroke()
    ctx.move_to(6.6, -1)
    ctx.line_to(10.5, -3.6 + math.sin(t * 9) * 0.8)
    ctx.move_to(6.6, 1)
    ctx.line_to(10.5, 3.6 - math.sin(t * 9) * 0.8)
    ctx.stroke()
    ellipse(ctx, -5.6, 0, 4.6, 3.3)
    ctx.fill()
    ellipse(ctx, 0, 0, 3.0, 2.2)
    ctx.fill()
    ellipse(ctx, 5.2, 0, 2.9, 2.5)
    ctx.fill()
    setc(ctx, (1, 1, 1, 0.35))
    ellipse(ctx, -6.2, -1.1, 1.8, 0.8)
    ctx.fill()
    if carry == 'jalebi':
        jalebi(ctx, 9.5, 0, 6.5)
    elif carry == 'sugar':
        ctx.rectangle(7.2, -2.6, 5, 5)
        setc(ctx, '#fffdf2')
        ctx.fill_preserve()
        setc(ctx, (0.5, 0.45, 0.4))
        ctx.set_line_width(0.5)
        ctx.stroke()
    elif carry == 'leaf':
        poly(ctx, [(6, 0), (11, -4.5), (17, 0), (11, 4.5)])
        setc(ctx, '#6aa83a')
        ctx.fill()
    ctx.restore()


_ANT_PATH = [(2946, GY - 60), (2952, GY - 20), (2966, GY + 6), (2996, GY + 20), (3040, GY + 44), (3082, GY + 66),
             (3120, GY + 86), (3190, GY + 100), (3290, GY + 96), (3420, GY + 112), (3560, GY + 104)]
_ANT_LEN = [0.0]
for _i in range(1, len(_ANT_PATH)):
    _ANT_LEN.append(_ANT_LEN[-1] + math.dist(_ANT_PATH[_i - 1], _ANT_PATH[_i]))


def _ant_pos(d):
    d = d % _ANT_LEN[-1]
    for i in range(1, len(_ANT_PATH)):
        if d <= _ANT_LEN[i]:
            a, b = _ANT_PATH[i - 1], _ANT_PATH[i]
            u = (d - _ANT_LEN[i - 1]) / (_ANT_LEN[i] - _ANT_LEN[i - 1])
            return lerp(a[0], b[0], u), lerp(a[1], b[1], u), math.atan2(b[1] - a[1], b[0] - a[0])
    return (*_ANT_PATH[-1], 0)


def tea_man(ctx, x, y, t, hum=0.0):
    """Tea-stall man behind the counter. (x, y) = centre of his chest at counter height."""
    sway = math.sin(t * 1.5) * 5 * (0.3 + hum)
    ctx.move_to(x - 78, y + 30)
    ctx.curve_to(x - 82, y - 60, x - 40, y - 86, x, y - 86)
    ctx.curve_to(x + 40, y - 86, x + 82, y - 60, x + 78, y + 30)
    ctx.close_path()
    fill_stroke(ctx, '#f2efe4', 4)
    poly(ctx, [(x - 16, y - 86), (x, y - 50), (x + 16, y - 86)])
    setc(ctx, '#c88a5e')
    ctx.fill()
    hx, hy = x + sway, y - 128
    ellipse(ctx, hx, hy, 44, 50)
    fill_stroke(ctx, '#c88a5e', 4)
    ctx.move_to(hx - 46, hy - 16)                  # white cap
    ctx.curve_to(hx - 40, hy - 66, hx + 40, hy - 66, hx + 46, hy - 16)
    ctx.close_path()
    fill_stroke(ctx, '#fbf6ea', 4)
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    for k in (-1, 1):                              # happy closed eyes
        ctx.move_to(hx + k * 18 - 9, hy - 4)
        ctx.curve_to(hx + k * 18 - 4, hy - 12, hx + k * 18 + 4, hy - 12, hx + k * 18 + 9, hy - 4)
        ctx.stroke()
    ctx.move_to(hx - 24, hy + 16)                  # moustache
    ctx.curve_to(hx - 10, hy + 6, hx + 10, hy + 6, hx + 24, hy + 16)
    ctx.curve_to(hx + 10, hy + 20, hx - 10, hy + 20, hx - 24, hy + 16)
    setc(ctx, '#3a2a22')
    ctx.fill()
    r = 4 + 3 * hum * (0.6 + 0.4 * math.sin(t * 7))
    ellipse(ctx, hx, hy + 28, r, r * 0.9)
    setc(ctx, '#5a2a22')
    ctx.fill()
    if hum > 0.02:
        for k in range(4):
            f = (t * 0.33 + k / 4) % 1
            _note(ctx, hx + 70 + f * 170 + math.sin(f * 9 + k) * 22, hy - 40 - f * 250, 1.15, hum * math.sin(f * math.pi) ** 0.6, k % 2)


def tailor_door(ctx, t, wet=1.0):
    x0, x1, y0 = DOOR_X - 170, DOOR_X + 170, 960
    # signboard
    ctx.rectangle(x0 - 40, y0 - 170, 420, 110)
    ctx.set_source(lin_grad(0, y0 - 170, 0, y0 - 60, [(0, '#2a4a7a'), (1, '#1e3558')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(70)
    setc(ctx, '#ffe6a8')
    ctx.move_to(x0 + 70, y0 - 88)
    ctx.show_text('TAILOR')
    sx_, sy_ = x0 + 8, y0 - 116                    # scissors
    setc(ctx, '#ffe6a8')
    ctx.set_line_width(5)
    for k in (-1, 1):
        ctx.move_to(sx_ - 22, sy_ + k * 16)
        ctx.line_to(sx_ + 34, sy_ - k * 12)
        ctx.stroke()
        ellipse(ctx, sx_ - 28, sy_ + k * 20, 9, 8)
        ctx.stroke()
    # frame
    ctx.rectangle(x0 - 22, y0 - 22, x1 - x0 + 44, GY - y0 + 22)
    fill_stroke(ctx, '#e9dcc0', 5)
    # leaves: fresh glossy green
    for a, b in ((x0, DOOR_X - 3), (DOOR_X + 3, x1)):
        ctx.rectangle(a, y0, b - a, GY - y0)
        ctx.set_source(lin_grad(a, 0, b, 0, [(0, '#2f9a50'), (0.35, '#52c878'), (0.6, '#3aae5e'), (1, '#278a46')]))
        ctx.fill_preserve()
        setc(ctx, (0.08, 0.25, 0.14))
        ctx.set_line_width(4)
        ctx.stroke()
        for py, ph in ((y0 + 34, 190), (y0 + 262, 210)):
            ctx.rectangle(a + 24, py, b - a - 48, ph)
            ctx.set_source(lin_grad(0, py, 0, py + ph, [(0, '#2a8c48'), (1, '#46bc6c')]))
            ctx.fill_preserve()
            setc(ctx, (0.08, 0.3, 0.16, 0.8))
            ctx.set_line_width(3)
            ctx.stroke()
    # the old brown still showing where the brush missed, low on the left leaf
    rnd = random.Random(12)
    for _ in range(7):
        setc(ctx, '#7a3a2a', 0.9)
        ellipse(ctx, x0 + rnd.uniform(6, 60), GY - rnd.uniform(4, 30), rnd.uniform(5, 16), rnd.uniform(3, 7))
        ctx.fill()
    # wet shine: soft bands that drift, plus drips
    if wet > 0:
        ctx.save()
        ctx.rectangle(x0, y0, x1 - x0, GY - y0)
        ctx.clip()
        for k in range(3):
            bx = x0 + ((t * 26 + k * 150) % 420) - 40
            ctx.set_source(lin_grad(bx - 34, 0, bx + 34, 0, [(0, (1, 1, 1, 0)), (0.5, (0.92, 1, 0.9, 0.42 * wet)), (1, (1, 1, 1, 0))]))
            poly(ctx, [(bx - 34, y0), (bx + 34, y0), (bx - 6, GY), (bx - 74, GY)])
            ctx.fill()
        for k, (dx, base, sp) in enumerate(((58, 70, 9), (212, 300, 6), (292, 120, 11))):
            ln = base + (t * sp) % 90
            px = x0 + dx
            ctx.move_to(px, y0 + 232)
            ctx.line_to(px, y0 + 232 + ln)
            setc(ctx, '#7fe0a0', 0.95)
            ctx.set_line_width(6)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
            ellipse(ctx, px, y0 + 232 + ln + 4, 6, 8)
            setc(ctx, '#8ff0b0')
            ctx.fill()
            setc(ctx, (1, 1, 1, 0.85))
            ellipse(ctx, px - 1.5, y0 + 232 + ln + 2, 1.8, 2.6)
            ctx.fill()
        ctx.restore()
    ellipse(ctx, DOOR_X - 22, y0 + 250, 9, 9)       # brass knobs
    fill_stroke(ctx, '#d9b24a', 3)
    ellipse(ctx, DOOR_X + 22, y0 + 250, 9, 9)
    fill_stroke(ctx, '#d9b24a', 3)
    # step, paint tin and brush
    ctx.rectangle(x0 - 60, GY - 4, x1 - x0 + 120, 34)
    ctx.set_source(lin_grad(0, GY - 4, 0, GY + 30, [(0, '#d8cbb4'), (1, '#9a8c78')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    tx, ty = x1 + 96, GY + 28
    ctx.rectangle(tx - 34, ty - 76, 68, 76)
    ctx.set_source(lin_grad(tx - 34, 0, tx + 34, 0, [(0, '#8a9096'), (0.4, '#e8ecee'), (1, '#6c7278')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    ellipse(ctx, tx, ty - 76, 34, 9)
    fill_stroke(ctx, '#46b866', 3.5)
    poly(ctx, [(tx - 34, ty - 70), (tx - 20, ty - 70), (tx - 24, ty - 30), (tx - 30, ty - 22)])   # green dribble
    setc(ctx, '#46b866')
    ctx.fill()
    ctx.save()
    ctx.translate(tx + 6, ty - 80)
    ctx.rotate(0.5)
    ctx.rectangle(-5, -70, 10, 70)
    fill_stroke(ctx, '#c49a62', 3)
    ctx.rectangle(-12, -8, 24, 26)
    fill_stroke(ctx, '#3fae60', 3)
    ctx.restore()
    for k in range(4):                              # spatters on the ground
        setc(ctx, '#46b866', 0.9)
        ellipse(ctx, tx - 70 + k * 26, ty + 16 + (k % 2) * 9, 7 - k, 3)
        ctx.fill()


def lane(ctx, t, sx=1.0, megh=None, megh_on=True, hum=0.0, wind=0.45, leaves=0.0, wet=1.0, cloud=0.35):
    ctx.save()
    ctx.scale(sx, 1)
    # ---- sky above the roofline, with rain clouds gathering
    ctx.rectangle(-900, -1200, 8400, 1500)
    ctx.set_source(lin_grad(0, -700, 0, 200, [(0, '#7fb2e0'), (0.6, '#bfe0f0'), (1, '#f4f2e4')]))
    ctx.fill()
    rnd = random.Random(17)
    for k in range(26):
        cx = (rnd.uniform(-900, 7500) - t * (10 + 14 * wind)) % 8400 - 900
        cy = rnd.uniform(-520, 60)
        g = rnd.random() * cloud
        for j in range(5):
            setc(ctx, mix('#fffdf6', '#7d8494', min(1, g * 1.6)), 0.75)
            ellipse(ctx, cx + j * 60 - 120, cy + rnd.uniform(-16, 16), rnd.uniform(80, 130), rnd.uniform(30, 46))
            ctx.fill()
    # ---- the house walls
    for x0, x1, c1, c2 in _SECT:
        ctx.rectangle(x0, 150, x1 - x0, GY - 150)
        ctx.set_source(lin_grad(0, 150, 0, GY, [(0, c1), (0.75, mix(c1, c2, 0.5)), (1, c2)]))
        ctx.fill()
        ctx.rectangle(x0, 1340, x1 - x0, GY - 1340)        # dado band
        setc(ctx, c2, 0.55)
        ctx.fill()
        ctx.move_to(x0, 150)
        ctx.line_to(x0, GY)
        setc(ctx, LINE, 0.55)
        ctx.set_line_width(5)
        ctx.stroke()
    rnd = random.Random(5)
    for _ in range(90):
        x = rnd.uniform(-800, 7400)
        y = rnd.uniform(190, 1420)
        setc(ctx, '#fff4dc' if rnd.random() < 0.55 else '#6a4a3a', rnd.uniform(0.1, 0.24))
        ellipse(ctx, x, y, rnd.uniform(30, 120), rnd.uniform(14, 50))
        ctx.fill()
    ctx.rectangle(-900, 132, 8400, 30)                       # roof edge
    fill_stroke(ctx, '#8a5a40', 4)
    for wx, wy, col in ((250, 560, '#7a4a8a'), (1700, 520, '#c25a3a'), (2300, 600, '#c99a3a'), (3160, 420, '#4a7a9a'),
                        (4640, 560, '#6b8a3a'), (5480, 520, '#7a4a8a'), (6200, 580, '#c25a3a')):
        ctx.rectangle(wx - 12, wy - 12, 184, 244)
        setc(ctx, '#f4e7cf', 0.9)
        ctx.fill()
        ctx.rectangle(wx, wy, 160, 220)
        fill_stroke(ctx, '#2a2a33', 3)
        for k in range(1, 4):
            ctx.move_to(wx + k * 40, wy)
            ctx.line_to(wx + k * 40, wy + 220)
            setc(ctx, '#3a3a3a')
            ctx.set_line_width(2.5)
            ctx.stroke()
        for sxx in (wx - 74, wx + 164):
            ctx.rectangle(sxx, wy, 70, 220)
            fill_stroke(ctx, col, 3)
            for k in range(1, 6):
                ctx.move_to(sxx + 8, wy + k * 36)
                ctx.line_to(sxx + 62, wy + k * 36)
                setc(ctx, LINE, 0.35)
                ctx.set_line_width(2)
                ctx.stroke()
    # ---- festival bunting, and the washing line where the wind shows
    for k in range(-1, 11):
        flags(ctx, k * 720 - 180, 300, k * 720 + 540, 300, t + k, sag=70, n=11, wind=wind)
    lx0, lx1, ly = 2640, 3560, 610
    ctx.move_to(lx0, ly)
    ctx.curve_to(lerp(lx0, lx1, .3), ly + 50, lerp(lx0, lx1, .7), ly + 50, lx1, ly)
    setc(ctx, (0.95, 0.95, 0.9, 0.9))
    ctx.set_line_width(2.5)
    ctx.stroke()
    for k, (cx0, w_, h_, col, col2) in enumerate(((2720, 150, 260, '#d6336c', '#f2c94c'), (2900, 90, 120, '#f2efe6', None),
                                                  (3030, 120, 190, '#2f80c0', '#f2f2f2'), (3190, 70, 90, '#f2b33a', None),
                                                  (3300, 170, 280, '#8a4ac0', '#f2c94c'))):
        u = (cx0 - lx0) / (lx1 - lx0)
        yy = ly + 38 * 4 * u * (1 - u) * 0.95
        blow = (40 + 26 * math.sin(t * 2.6 + k * 1.7) + 10 * math.sin(t * 6.1 + k)) * wind * 1.6
        ctx.move_to(cx0, yy)
        ctx.line_to(cx0 + w_, yy + 3)
        ctx.curve_to(cx0 + w_ - blow * 0.3, yy + h_ * 0.5, cx0 + w_ - blow * 0.8, yy + h_ * 0.8, cx0 + w_ - blow, yy + h_)
        ctx.line_to(cx0 - blow, yy + h_ - 6)
        ctx.curve_to(cx0 - blow * 0.8, yy + h_ * 0.8, cx0 - blow * 0.3, yy + h_ * 0.5, cx0, yy)
        ctx.close_path()
        fill_stroke(ctx, col, 3)
        if col2:
            ctx.move_to(cx0 - blow * 0.93, yy + h_ - 22)
            ctx.line_to(cx0 + w_ - blow * 0.93, yy + h_ - 16)
            setc(ctx, col2)
            ctx.set_line_width(9)
            ctx.stroke()
    # ---- street, cobbles and the gutter
    ctx.rectangle(-900, GY, 8400, 1100)
    ctx.set_source(lin_grad(0, GY, 0, 2100, [(0, '#b39a88'), (0.3, '#8a7364'), (1, '#463a36')]))
    ctx.fill()
    rnd = random.Random(44)
    for _ in range(900):
        x = rnd.uniform(-900, 7500)
        f = rnd.random() ** 1.3
        y = GY + 80 + f * 560
        setc(ctx, mix('#5e4d44', '#b09886', rnd.random() * (1 - f * 0.5)), 0.5)
        ellipse(ctx, x, y, (26 + 26 * f) * rnd.uniform(0.7, 1.3), (8 + 9 * f) * rnd.uniform(0.7, 1.2))
        ctx.fill()
    ctx.rectangle(-900, GY + 14, 8400, 56)
    ctx.set_source(lin_grad(0, GY + 14, 0, GY + 70, [(0, '#2e2622'), (0.45, '#4d5a5e'), (1, '#39302c')]))
    ctx.fill()
    for yy, a in ((GY + 14, 0.8), (GY + 70, 0.6)):
        ctx.move_to(-900, yy)
        ctx.line_to(7500, yy)
        setc(ctx, (0.12, 0.09, 0.08, a))
        ctx.set_line_width(4)
        ctx.stroke()
    rnd = random.Random(3)
    for k in range(150):                                  # water glints sliding along the gutter
        x = (rnd.uniform(-900, 7500) + t * 34) % 8400 - 900
        setc(ctx, (0.8, 0.92, 1, rnd.uniform(0.15, 0.45)))
        ellipse(ctx, x, GY + 36 + rnd.uniform(-6, 12), rnd.uniform(8, 26), 1.8)
        ctx.fill()
    # ---- Megh's low brick wall
    _bricks(ctx, 520, WALL_TOP, 820, GY - WALL_TOP + 10, seed=73, coping=True)
    if megh_on:
        mk = dict(megh or {})
        eye = mk.pop('eye', 1.0) * (blink(t, 2.1) if mk.pop('blink', True) else 1)
        cat_sit(ctx, MEGH, MEGH_X, WALL_TOP + 2, MEGH_S * CAST['megh']['size'], t, eye_open=eye,
                mouth=EP.mouth('megh', t), **mk)
    dustbin(ctx, 1430, GY + 20, 0.95)
    # ---- tea stall with the tea man
    tea_man(ctx, TEA_X + 40, GY - 190, t, hum)
    tea_stall(ctx, TEA_X, GY + 8, 1.15, t)
    crate(ctx, 2330, GY + 14, 110, 96)
    crate(ctx, 2352, GY - 70, 84, 80, '#b98a5a')
    # ---- the bare brick patch with the new crack
    _bricks(ctx, BRX, BRY, 7 * BW + 52, GY - BRY, seed=9, coping=False, ragged=True)
    _crack(ctx, *CRK)
    # ---- ants crossing the gutter on a twig
    ellipse(ctx, 2946, GY - 62, 9, 12)                    # their hole at the foot of the wall
    setc(ctx, '#1a100c')
    ctx.fill()
    ctx.move_to(2984, GY + 8)
    ctx.curve_to(3020, GY + 26, 3060, GY + 60, 3100, GY + 80)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for col, w_ in (((0.16, 0.1, 0.07), 9), ('#9a7444', 6)):
        ctx.move_to(2984, GY + 8)
        ctx.curve_to(3020, GY + 26, 3060, GY + 60, 3100, GY + 80)
        setc(ctx, col)
        ctx.set_line_width(w_)
        ctx.stroke()
    ctx.new_path()
    for px, py, rot in ((3010, GY + 60, 0.4), (3084, GY + 20, -0.7)):     # fallen marigold petals
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(rot)
        ellipse(ctx, 0, 0, 7, 3.4)
        setc(ctx, '#f2a01a')
        ctx.fill()
        ctx.restore()
    n = 24
    for k in range(n):
        d = k / n * _ANT_LEN[-1] + t * 13
        ax, ay, ang = _ant_pos(d)
        wob = math.sin(t * 5 + k * 1.9) * 0.8
        carry = 'jalebi' if k % 8 == 3 else ('sugar' if k % 4 == 1 else ('leaf' if k % 8 == 6 else None))
        _ant(ctx, ax + wob * math.sin(ang), ay + wob * math.cos(ang), ang, 0.92, t + k, carry)
    # ---- the tailor's door, and Whisker's end of the lane
    tailor_door(ctx, t, wet)
    crate(ctx, 4560, GY + 14, 100, 90)
    drum(ctx, DRUM_X, GY + 60, 1.05)
    dustbin(ctx, 5390, GY + 20, 0.95)
    # ---- leaves on the wind
    if leaves > 0.01:
        rnd = random.Random(61)
        for k in range(22):
            sp = rnd.uniform(240, 420)
            x = 3900 - ((t * sp + rnd.uniform(0, 1800)) % 1800)
            y = rnd.uniform(250, 1250) + math.sin(t * 2.2 + k) * 40 + (3900 - x) * 0.06
            ctx.save()
            ctx.translate(x, y)
            ctx.rotate(t * rnd.uniform(2, 5) + k)
            ellipse(ctx, 0, 0, 16, 7)
            setc(ctx, rnd.choice(['#8aa83a', '#c9a23a', '#d8782a', '#6a9a3a']), 0.95 * leaves)
            ctx.fill()
            ctx.restore()
        for k in range(10):                               # wind streaks
            f = (t * 0.6 + k / 10) % 1
            yy = 330 + k * 92
            xx = 3800 - f * 1500
            ctx.move_to(xx, yy)
            ctx.curve_to(xx - 80, yy - 22, xx - 170, yy + 22, xx - 260, yy)
            setc(ctx, (1, 1, 1, 0.3 * leaves * math.sin(f * math.pi)))
            ctx.set_line_width(4)
            ctx.stroke()
    ctx.restore()


def _bricks(ctx, x, y, w, h, seed=1, coping=True, ragged=False):
    rnd = random.Random(seed)
    if ragged:                                            # plaster fallen away in an uneven outline
        ctx.save()
        ctx.move_to(x - 20, y + h)
        pts = [(x - 26, y + h * 0.55), (x + 30, y + h * 0.3), (x + 90, y + 10), (x + w * 0.4, y - 24),
               (x + w * 0.7, y + 16), (x + w - 30, y + h * 0.22), (x + w + 24, y + h * 0.5), (x + w + 10, y + h)]
        for p in pts:
            ctx.line_to(*p)
        ctx.close_path()
        edge = ctx.copy_path()
        ctx.clip()
    ctx.rectangle(x - 40, y - 40, w + 80, h + 40)
    setc(ctx, '#6e3a2a')
    ctx.fill()
    row = 0
    yy = y + (26 if coping else 0)
    while yy < y + h:
        xx = x - (BW / 2 if row % 2 else 0) - (BW if ragged else 0)
        while xx < x + w + (BW if ragged else 0):
            x0, x1 = (xx + 3, xx + BW - 3) if ragged else (max(xx + 3, x), min(xx + BW - 3, x + w))
            if x1 > x0:
                ctx.rectangle(x0, yy + 3, x1 - x0, BH - 6)
                setc(ctx, mix('#b25c3c', rnd.choice(['#c9774e', '#9a4a32', '#b9603f', '#a55236']), rnd.random()))
                ctx.fill()
                setc(ctx, (1, 0.9, 0.8, 0.12))
                ctx.rectangle(x0, yy + 3, x1 - x0, 5)
                ctx.fill()
            xx += BW
        yy += BH
        row += 1
    ctx.rectangle(x - 40, y - 40, w + 80, h + 40)
    ctx.set_source(lin_grad(0, y, 0, y + h, [(0, (0, 0, 0, 0)), (1, (0.1, 0.04, 0.1, 0.4))]))
    ctx.fill()
    if ragged:
        ctx.restore()
        ctx.append_path(edge)
        setc(ctx, (0.3, 0.18, 0.14, 0.7))
        ctx.set_line_width(5)
        ctx.stroke()
    if coping:
        ctx.rectangle(x - 10, y - 6, w + 20, 34)
        ctx.set_source(lin_grad(0, y - 6, 0, y + 28, [(0, '#e2cfb0'), (1, '#a88f72')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(4)
        ctx.stroke()
        for k in range(1, 7):
            ctx.move_to(x + k * w / 7, y - 6)
            ctx.line_to(x + k * w / 7, y + 28)
            setc(ctx, LINE, 0.5)
            ctx.set_line_width(2)
            ctx.stroke()


def _crack(ctx, cx, cy):
    """A fresh crack through one brick: dark line, pale chipped edge, a crumb of dust below."""
    pts = [(-8, -21), (-3, -12), (-10, -5), (1, 2), (-4, 9), (5, 15), (2, 21)]
    ctx.set_line_join(cairo.LINE_JOIN_MITER)
    for col, w_, off in (('#f0c8a8', 4.2, 1.6), ((0.1, 0.04, 0.03), 2.6, 0)):
        ctx.move_to(cx + pts[0][0] + off, cy + pts[0][1])
        for px, py in pts[1:]:
            ctx.line_to(cx + px + off, cy + py)
        setc(ctx, col)
        ctx.set_line_width(w_)
        ctx.stroke()
    for a, b in (((-10, -5), (-22, -1)), ((1, 2), (13, -2)), ((5, 15), (16, 18))):
        ctx.move_to(cx + a[0], cy + a[1])
        ctx.line_to(cx + b[0], cy + b[1])
        setc(ctx, (0.1, 0.04, 0.03))
        ctx.set_line_width(1.5)
        ctx.stroke()
    poly(ctx, [(cx - 3, cy - 12), (cx + 6, cy - 10), (cx + 1, cy - 3)])     # the chip that fell out
    setc(ctx, '#5a2c20')
    ctx.fill()
    rnd = random.Random(2)
    for _ in range(9):
        setc(ctx, '#e8b89a', 0.9)
        ellipse(ctx, cx + rnd.uniform(-16, 18), cy + 24 + rnd.uniform(0, 5), rnd.uniform(1, 3), rnd.uniform(0.8, 1.8))
        ctx.fill()


# ================================================================== SET: the paw and the thorn (macro)
def paw_set(ctx, t, tl=0.0, pulls=(1.2, 2.7, 4.2)):
    # soft, out-of-focus brick behind
    ctx.rectangle(-200, -200, 1500, 2400)
    ctx.set_source(lin_grad(0, 0, 0, 1920, [(0, '#c98a6a'), (0.6, '#b0694c'), (1, '#7a4636')]))
    ctx.fill()
    rnd = random.Random(5)
    for r in range(12):
        for c in range(5):
            ctx.rectangle(-140 + c * 300 + (r % 2) * 150, r * 170, 280, 150)
            setc(ctx, mix('#b9654a', '#d39a78', rnd.random()), 0.3)
            ctx.fill()
    ctx.set_source(rad_grad(480, 900, 100, 1100, [(0, (1, 0.92, 0.75, 0.35)), (1, (0.2, 0.08, 0.1, 0.45))]))
    ctx.paint()
    # pull timing: two slips, then out
    p1, p2, p3 = pulls
    tug, out, slip = 0.0, 0.0, 0.0
    for p in (p1, p2):
        dt = tl - p
        if 0 <= dt < 0.6:
            tug = math.sin(dt / 0.6 * math.pi) ** 0.7
        if 0.6 <= dt < 1.0:
            slip = math.sin((dt - 0.6) / 0.4 * math.pi)
    dt3 = tl - p3
    if 0 <= dt3 < 0.5:
        tug = smooth(dt3 / 0.5)
    if dt3 >= 0.5:
        out = smooth((dt3 - 0.5) / 0.5)
        tug = 1 - out * 0.0
    loose = 0.18 * (tl > p1 + 0.3) + 0.2 * (tl > p2 + 0.3)        # each try leaves it a little looser
    PX, PY = 470 - tug * 26 * (1 - out) + out * 20, 980 + tug * 22 * (1 - out) - out * 26
    M = MEGH
    # Megh's foreleg, coming down from the top left, paw turned up
    ctx.save()
    ctx.translate(PX, PY)
    ctx.rotate(-0.5 + math.sin(t * 9) * 0.012 * (1 - out))
    ctx.move_to(-170, -1300)
    ctx.line_to(-190, -120)
    ctx.curve_to(-200, 80, 200, 80, 190, -120)
    ctx.line_to(170, -1300)
    ctx.close_path()
    ctx.set_source(lin_grad(-190, 0, 190, 0, [(0, M['shade']), (0.4, M['body']), (1, M['light'])]))
    ctx.fill_preserve()
    setc(ctx, M['line'])
    ctx.set_line_width(9)
    ctx.stroke()
    setc(ctx, M['stripe'])
    for k in range(5):
        ctx.move_to(-186, -330 - k * 170)
        ctx.curve_to(-90, -300 - k * 170, -30, -310 - k * 170, 20, -350 - k * 170)
        ctx.set_line_width(26)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    ellipse(ctx, 0, -40, 230, 200)
    ctx.set_source(rad_grad(-40, -90, 20, 260, [(0, M['white']), (1, M['light'])]))
    ctx.fill_preserve()
    setc(ctx, M['line'])
    ctx.set_line_width(9)
    ctx.stroke()
    for k, (bx, by) in enumerate(((-140, -110), (-54, -168), (46, -168), (134, -108))):   # toe beans
        ellipse(ctx, bx, by, 42, 50)
        fill_stroke(ctx, '#e8a2a4', 6, M['line'])
    ctx.move_to(-96, 30)                                 # the big pad
    ctx.curve_to(-120, -50, -40, -92, 0, -70)
    ctx.curve_to(40, -92, 120, -50, 96, 30)
    ctx.curve_to(60, 82, -60, 82, -96, 30)
    ctx.close_path()
    fill_stroke(ctx, '#e39a9e', 6, M['line'])
    sore = 1 - out * 0.6
    ctx.set_source(rad_grad(14, 4, 4, 70, [(0, (0.86, 0.2, 0.22, 0.85 * sore)), (1, (0.86, 0.2, 0.22, 0))]))
    ellipse(ctx, 14, 4, 70, 60)
    ctx.fill()
    ctx.restore()
    # the thorn: sunk in the pad, pointing down-right toward Tiger
    ang = 0.62
    depth = 46 * (1 - loose) * (1 - out)
    slide = tug * 16 * (1 - out) + out * 120
    tx = PX + 14 + math.cos(ang) * (slide - depth)
    ty = PY + 4 + math.sin(ang) * (slide - depth) + out * 30
    ctx.save()
    ctx.translate(tx, ty)
    ctx.rotate(ang + out * 0.25)
    L = 210
    if out < 0.05:                                       # hide the buried tip
        ctx.rectangle(depth, -60, L, 120)
        ctx.clip()
    poly(ctx, [(0, 0), (L * 0.55, -13), (L, -9), (L, 9), (L * 0.55, 13)])
    ctx.set_source(lin_grad(0, -13, 0, 13, [(0, '#8a5a2c'), (0.5, '#5a3418'), (1, '#3a200e')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()
    # Tiger, from the lower right, teeth on the end of the thorn
    hx = PX + 14 + math.cos(ang) * (L + 150 + slide) + slip * 46 - out * 40
    hy = PY + 4 + math.sin(ang) * (L + 150 + slide) + slip * 30 + out * 10 + 60
    strain = max(tug * (1 - out), 0)
    draw_head(ctx, TIGER, hx + 60, hy + 110, 3.3, eye_open=0.9 - 0.65 * strain + 0.1 * out, look=(-0.7, -0.6),
              mouth=0.25 + 0.2 * strain + 0.5 * slip, tilt=0.32 + 0.1 * strain, brows=-0.8 * strain - 0.2,
              smile=out, mood='calm')
    if 0.5 <= dt3 < 1.3:                                 # it's out
        f = (dt3 - 0.5) / 0.8
        for k in range(10):
            a = k * 0.628 + 0.2
            setc(ctx, (1, 0.97, 0.8, 1 - f))
            ctx.move_to(PX + 14 + math.cos(a) * (50 + f * 90), PY + 4 + math.sin(a) * (50 + f * 90))
            ctx.line_to(PX + 14 + math.cos(a) * (90 + f * 170), PY + 4 + math.sin(a) * (90 + f * 170))
            ctx.set_line_width(9)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()


# ================================================================== engine hooks (this process only)
_CUR = dict(s=None, tl=0.0, tg=0.0)
_orig_draw_set = _eng.draw_set
_orig_fg = _eng.foreground


def _fg(ctx, t):
    _orig_fg(ctx, t)
    s = _CUR['s']
    if s is not None and getattr(s, 'fg', None):
        draw_props(ctx, s.fg, _CUR['tl'], _CUR['tg'], s.dur)


def _scene(ctx, ep, s, tl, tg):
    if s.set not in ('lane', 'paw'):
        return _orig_draw_set(ctx, ep, s, tl, tg)
    kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
    back, front = kw.pop('props_back', ()), kw.pop('props_front', ())
    for k in ('tod', 'rain', 'dim'):
        kw.pop(k, None)
    if s.set == 'lane':
        if isinstance(kw.get('megh'), dict):
            kw['megh'] = {k: V(v, tl, s.dur) for k, v in kw['megh'].items()}
        lane(ctx, tg, **kw)
    else:
        paw_set(ctx, tg, tl=tl, **kw)
    draw_props(ctx, back, tl, tg, s.dur)
    for a in s.actors:
        a.draw(ctx, tl, tg, s.dur, ep)
    draw_props(ctx, front, tl, tg, s.dur)


def _draw_set(ctx, ep, s, tl, tg):
    _CUR.update(s=s, tl=tl, tg=tg)
    fx = getattr(s, 'fx', None) or {}
    blur = V(fx.get('blur', 0), tl, s.dur)
    hblur = V(fx.get('hblur', 0), tl, s.dur)
    if blur > 0.35 or hblur > 1.5:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c2 = cairo.Context(surf)
        c2.set_matrix(ctx.get_matrix())
        _scene(c2, ep, s, tl, tg)
        surf.flush()
        im = Image.frombuffer('RGBA', (W, H), bytes(surf.get_data()), 'raw', 'RGBA', surf.get_stride(), 1)
        if hblur > 1.5:
            im = im.resize((max(6, int(W / hblur)), H), Image.BOX).resize((W, H), Image.BILINEAR)
        if blur > 0.35:
            if blur > 6:
                im = im.resize((W // 3, H // 3), Image.BILINEAR).filter(ImageFilter.GaussianBlur(blur / 3)).resize((W, H), Image.BILINEAR)
            else:
                im = im.filter(ImageFilter.GaussianBlur(blur))
        buf = bytearray(im.tobytes())
        s2 = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W, H, W * 4)
        ctx.save()
        ctx.identity_matrix()
        ctx.set_source_surface(s2, 0, 0)
        ctx.paint()
        ctx.restore()
    else:
        _scene(ctx, ep, s, tl, tg)
    if getattr(s, 'top', None):
        draw_props(ctx, s.top, tl, tg, s.dur)


_eng.draw_set = _draw_set
_eng.foreground = _fg

# ================================================================== episode sounds
if not getattr(_sc.Mix, '_ep35', False):
    _orig_sfx = _sc.Mix.sfx_at

    def _sfx(self, t, name):
        SR = _sc.SR
        if name == 'ting':                               # a small clear bell as each detail comes into focus
            m = int(2.4 * SR)
            tm = np.arange(m) / SR
            s = sum(np.sin(2 * np.pi * f * tm) * np.exp(-tm * d) * g for f, d, g in
                    ((1174.7, 2.2, 1), (2349.3, 3.5, 0.35), (3524, 5, 0.15)))
            self.add(self.sfx, t, s * np.clip(tm / 0.004, 0, 1), 0.05)
        elif name == 'hum':                              # the tea man humming his grandfather's song
            notes = [('S', 0, .7), ('R', 0, .35), ('G', 0, .7), ('P', 0, .5), ('G', 0, .35), ('R', 0, .5), ('S', 0, 1.1)]
            tt = t
            for sw, o, d in notes:
                m = int((d + 0.12) * SR)
                tm = np.arange(m) / SR
                f = _sc.hz(sw, o) * 0.5 * (1 + 0.012 * np.sin(2 * np.pi * 5.2 * tm))
                ph = 2 * np.pi * np.cumsum(f) / SR
                v = sum(np.sin(ph * h) / h ** 1.6 for h in range(1, 9))
                v = _sc.lp(v, 700) * _sc.adsr(m, 0.09, 0.1, 0.85, 0.14)
                self.add(self.sfx, tt, v, 0.085)
                tt += d
        elif name == 'wind':
            m = int(4.6 * SR)
            tm = np.arange(m) / SR
            nz = _sc.lp(self.rng.standard_normal(m), 600)
            sw = 0.6 + 0.4 * np.sin(2 * np.pi * 0.45 * tm + 1)
            self.add(self.sfx, t, nz * sw * np.sin(np.pi * tm / 4.6) ** 1.5, 0.9)
        elif name == 'pop':
            m = int(0.25 * SR)
            tm = np.arange(m) / SR
            s = np.sin(2 * np.pi * (300 + 900 * np.exp(-tm * 30)) * tm) * np.exp(-tm * 22)
            self.add(self.sfx, t, s, 0.22)
        elif name == 'sigh':
            m = int(1.5 * SR)
            tm = np.arange(m) / SR
            s = _sc.lp(self.rng.standard_normal(m), 1300) * np.sin(np.pi * tm / 1.5) ** 2 * np.exp(-tm * 1.2)
            self.add(self.sfx, t, s, 0.55)
        elif name == 'runsteps':
            for k in range(44):
                m = int(0.06 * SR)
                tm = np.arange(m) / SR
                self.add(self.sfx, t + k * 0.115, _sc.lp(self.rng.standard_normal(m), 1000) * np.exp(-tm * 60),
                         0.10 if k % 2 else 0.07)
        else:
            _orig_sfx(self, t, name)

    _sc.Mix.sfx_at = _sfx
    _sc.Mix._ep35 = True

# ================================================================== staging
DRY = dict(puddle_on=False, wet=0.3)
DRUM_TOP = (120, 1503)
WS = 0.8                                             # Whisker's scale up on the stock drum
FEST = [PR('greendoor', 0, 0), PR('bunting', 0, 0, wind=0.5)]
CY = GY + 250                                        # the line the cats walk along in the lane
LS = 1.0                                             # cat scale in the lane


def whisker_drum(pose='sit', **k):
    return cat('whisker', pose, DRUM_TOP[0], DRUM_TOP[1], WS, **k)


def shot(name, fx=None, top=None, fg=None, **kw):
    s = EP.shot(name, **kw)
    s.fx, s.top, s.fg = fx, top, fg
    return s


# 0 cold open
RUSH_SX = 3.0
_rx = lambda tl, d: lerp(250, 4720, min(1, tl / d) ** 1.0) * RUSH_SX
shot('cold1', lines=['co1'], pre=0.3, post=0.0, set='lane', sx=RUSH_SX, music='playful', megh=dict(paw_raise=0.5, look=(0.2, 0.5)), wind=0.6,
     cam=FnCam(lambda tl, d: (_rx(tl, d) + 60, 1090, 1.0)), fx=dict(hblur=lambda tl, d: 70 * smooth(tl / 0.5) + 2),
     top=[PR('speed', lambda tl, d: _rx(tl, d), CY + 110, 1.0, a=lambda tl, d: smooth(tl / 0.5)),
          cat('tiger', 'run', lambda tl, d: _rx(tl, d) - 60, CY + 110, 2.1, face=1)])
MEGH_SORE = dict(paw_raise=0.5, look=(0.1, 0.6), brows=-0.5, smile=0, eye=0.7)
shot('cold2', lines=['co2'], pre=0.3, post=0.3, set='lane', megh=MEGH_SORE, music='tension', cam=move((1000, 1160, 1.5), (960, 1120, 1.9)))
shot('cliffhanger', lines=['co3'], pre=0.3, post=1.0, set='lane', megh=MEGH_SORE, cam=move((960, 1100, 1.9), (945, 1060, 2.4)))
intro_slot(EP, set='lane', megh=MEGH_SORE)

# 1 title: a bright morning, bunting going up for the festival, Whisker on his drum
shot('title', dur=6.4, cam=move((540, 800, 1.02), (540, 1010, 1.02)), music='intro', **DRY, rays=0.35,
     props_back=FEST, fg=[whisker_drum(look=(0.5, 0.1), eye=0.7, smile=0.4)])

# 2 the rush: Tiger sprints the whole lane; everything is a streak, and the head is already at Friday
shot('rush', lines=['n1', 't1'], pre=0.1, gap=0.1, post=0.0, set='lane', sx=RUSH_SX, music='playful',
     megh=dict(paw_raise=0.5, look=(0.2, 0.5)), wind=0.6,
     cam=FnCam(lambda tl, d: (_rx(tl, d) + 60, 1090, 1.0), shake=0.5),
     fx=dict(hblur=lambda tl, d: 70 * smooth(tl / 0.5) + 2),
     top=[PR('speed', lambda tl, d: _rx(tl, d), CY + 110, 1.0, a=lambda tl, d: smooth(tl / 0.5)),
          cat('tiger', 'run', lambda tl, d: _rx(tl, d) - 60, CY + 110, 2.1, face=1),
          PR('bubble', lambda tl, d: _rx(tl, d) + 250, CY - 520, 1.3, a=lambda tl, d: smooth((tl - 0.6) / 0.6))],
     sfx=[(0.1, 'whoosh'), (0.1, 'runsteps'), (5.1, 'runsteps')])

# 3 the first question
TQ = (455, 1795)
tq = lambda **k: Actor('tiger', 'sit', at=TQ, **k)
shot('q1', lines=['w1', 't2'], pre=0.3, gap=0.4, post=0.4, **DRY, music='calm', props_back=FEST,
     cam=move((345, 1500, 1.6), (345, 1520, 1.7)),
     actors=[tq(look=lambda tl, d: (-0.7, -0.6), brows=lambda tl, d: -0.6 if tl > 3.4 else -0.1,
                tilt=lambda tl, d: 0.18 * smooth((tl - 3.4) / 0.4), mood='alert', tail=0.4)],
     fg=[whisker_drum(look=(0.6, 0.6), eye=0.75)], sfx=[(0.0, 'thud')])

# 4 green, and who was on the wall
shot('q2', lines=['w2'], pre=0.2, post=0.3, **DRY, props_back=FEST, cam=move((330, 1480, 1.8), (345, 1500, 1.95)),
     actors=[tq(look=(-0.7, -0.6), brows=-0.4, mood='alert', eye=1.1)],
     fg=[whisker_drum(look=(0.6, 0.6), eye=0.75, smile=0.8)])

# 5 no idea
shot('noidea', lines=['n2'], pre=0.2, post=0.4, **DRY, props_back=FEST,
     cam=move((455, 1640, 2.3), (440, 1630, 2.6)),
     actors=[tq(look=lambda tl, d: (0.9 * math.sin(tl * 2.4), -0.3) if tl < 3.0 else (-0.6, -0.6),
                brows=-0.4, mood='alert', tilt=lambda tl, d: 0.1 * math.sin(tl * 2.4) if tl < 3.0 else 0.0,
                smile=0)],
     fg=[whisker_drum(look=(0.6, 0.6), eye=0.75)])

# 6 paws here, head in Friday: the whole alley soft and unseen behind a head full of sweets
shot('friday', lines=['n3'], pre=0.3, post=0.3, **DRY, props_back=FEST,
     cam=move((540, 1500, 1.5), (520, 1420, 1.75)),
     fx=dict(blur=ease(0, 13, 0.2, 2.2)),
     top=[cat('tiger', 'sit', 500, 1800, 0.85, look=lambda tl, d: (0.3, -0.8) if tl > 5.6 else (0, 0.75),
              brows=-0.4, smile=0, head_dy=lambda tl, d: 8 * (1 - smooth((tl - 5.4) / 0.5))),
          PR('bubble', 610, 1290, 1.0, a=ease(0, 1, 4.6, 5.6))],
     sfx=[(4.6, 'ting')])

# 7 "only a door"; Whisker says nothing, gets down from the drum
_hop = lambda tl: smooth((tl - 2.6) / 0.8)
shot('matter', lines=['t3', 'w5'], pre=0.3, gap=1.5, post=0.3, **DRY, props_back=FEST, music='playful',
     cam=move((345, 1500, 1.65), (370, 1560, 1.7), 2.8, 4.2),
     actors=[tq(look=lambda tl, d: (-0.7, -0.6 + 0.5 * _hop(tl)), brows=lambda tl, d: 0.6 if tl < 2.6 else -0.3,
                mood='calm', tail=1.2)],
     fg=[cat('whisker', 'sit', lambda tl, d: lerp(DRUM_TOP[0], 250, _hop(tl)),
             lambda tl, d: lerp(DRUM_TOP[1], 1800, _hop(tl)) - math.sin(_hop(tl) * math.pi) * 90,
             lambda tl, d: lerp(WS, 0.86, _hop(tl)), look=(0.6, 0.3), eye=0.75),
         PR('bubble', 560, 1330, 0.75, pop=ease(0, 1, 0.1, 0.5))],
     sfx=[(0.2, 'pop'), (3.35, 'thud')])

# 8 the slow walk begins; the lane, a blur until now, starts to come clear
def walkers(x0, x1, t0=None, t1=None, gapx=210, tiger_kw=None, whisker_kw=None, face=-1):
    xf = ease(x0, x1, t0, t1) if x0 != x1 else (lambda tl, d: x0)
    lin = (lambda tl, d: lerp(x0, x1, min(max(((tl - (t0 or 0)) / max((t1 or d) - (t0 or 0), 1e-6)), 0), 1))) if x0 != x1 else xf
    return [cat('whisker', 'walk', lin, CY, LS, face=face, phase=lambda tl, d: lin(tl, d) * 0.05, tail_up=0.75,
                eye=0.7, **(whisker_kw or {})),
            cat('tiger', 'walk', lambda tl, d: lin(tl, d) - face * gapx, CY + 46, LS, face=face,
                phase=lambda tl, d: lin(tl, d) * 0.073 + 1.0, tail_up=0.9, **(tiger_kw or {}))]


shot('slow', lines=['n4'], pre=0.3, post=0.3, set='lane', music='calm', fade=True,
     cam=FnCam(lambda tl, d: (lerp(4840, 4560, tl / d), 1210, 1.3)),
     fx=dict(blur=ease(15, 0, 3.6, 6.4)),
     props_front=walkers(4900, 4640), sfx=[(0.3, 'footsteps'), (4.2, 'ting')])

# 9 the door: green, and still wet
shot('door', lines=['n5'], pre=0.6, post=0.6, set='lane',
     cam=move((3960, 1375, 1.5), (3990, 1300, 2.3), 0.3, 5.0),
     fx=dict(blur=ease(12, 0, 0.0, 1.1)),
     props_front=[cat('tiger', 'sit', 4135, CY - 60, LS, look=(-0.7, -0.8), brows=-0.4, mood='alert', tail=0.5)],
     sfx=[(0.5, 'ting'), (2.2, 'drips')])

# 10 the wind: from the river, with rain on it
shot('wind', lines=['n6'], pre=0.5, post=0.6, set='lane', wind=1.0, leaves=1.0, cloud=ease(0.5, 0.9),
     cam=move((3120, 990, 1.12), (3060, 900, 1.2)),
     fx=dict(blur=ease(10, 0, 0.0, 1.0)),
     props_front=[cat('tiger', 'sit', 3060, CY + 60, 1.25, look=(0.5, -0.9), eye=lambda tl, d: 1.0 if tl < 1.6 else 0.12,
                      smile=0.5, head_dy=-6, tail=2.0, blink=False)],
     sfx=[(0.1, 'wind'), (0.5, 'ting')])

# 11 the crack in the third brick
shot('crack', lines=['n7'], pre=0.7, post=0.8, set='lane',
     cam=move((CRK[0] + 30, CRK[1] + 46, 3.2), (CRK[0] + 8, CRK[1] + 10, 5.4), 0.2, 4.6),
     fx=dict(blur=ease(14, 0, 0.0, 1.2)),
     props_front=[cat('tiger', 'sit', CRK[0] + 96, CRK[1] + 250, 0.72, look=(-0.8, -0.7), brows=-0.4, mood='alert',
                      tilt=-0.12)],
     sfx=[(0.6, 'ting')])

# 12 the ants, with great seriousness
shot('ants', lines=['n8'], pre=0.7, post=0.6, set='lane',
     cam=move((ANT[0] + 14, ANT[1] + 30, 4.2), (ANT[0] + 4, ANT[1] + 8, 5.6), 0.2, 6.5),
     fx=dict(blur=ease(14, 0, 0.0, 1.2)),
     props_front=[cat('tiger', 'sit', ANT[0] + 20, ANT[1] + 268, 0.62, look=lambda tl, d: (0.5 * math.sin(tl * 0.8), -0.9),
                      brows=-0.4, mood='alert', head_dy=4)],
     sfx=[(0.6, 'ting')])

# 13 the tea man humming
shot('tea', lines=['n9'], pre=0.8, post=0.8, set='lane', hum=ease(0, 1, 0.2, 1.0),
     cam=move((TEA_X + 60, 1270, 1.45), (TEA_X + 60, 1250, 1.7)),
     fx=dict(blur=ease(11, 0, 0.0, 1.1)),
     props_front=walkers(2060, 1930, tiger_kw=dict(head_down=0.0), gapx=190), sfx=[(0.5, 'ting'), (0.9, 'hum')])

# 14 "There is so much."
shot('somuch', lines=['t4', 'w6'], pre=0.5, gap=0.6, post=0.5, set='lane', leaves=0.5, wind=0.7, hum=0.4,
     cam=move((1640, 1420, 1.75), (1560, 1400, 1.95)),
     props_front=[cat('whisker', 'sit', 1470, CY + 10, LS, look=(0.7, 0.1), eye=0.7, smile=0.5),
                  cat('tiger', 'sit', 1690, CY + 40, LS, look=lambda tl, d: (0.8 * math.sin(tl * 1.1), -0.5) if tl < 2.6 else (-0.8, -0.2),
                      brows=-0.4, mood='alert', smile=0.8, tail=0.8)],
     music='discovery')

# 15 then Tiger saw Megh
shot('megh1', lines=['n10'], pre=0.4, post=0.3, set='lane', megh=MEGH_SORE, music='calm',
     cam=move((1010, 1210, 1.22), (975, 1190, 1.35)),
     props_front=[cat('whisker', 'walk', ease(1420, 1330), CY + 10, LS, face=-1, phase=lambda tl, d: tl * 1.6, tail_up=0.7, eye=0.7),
                  cat('tiger', 'walk', ease(1260, 1130, 0, 3.2), CY + 46, LS, face=-1,
                      phase=lambda tl, d: tl * 2.0 if tl < 3.2 else 0.3, tail_up=0.9)])

# 16 what nobody had noticed: slowly in, onto the paw held just off the bricks
PAW = (MEGH_X - 24 * MEGH_S * 0.74 * 0.82, WALL_TOP - 30)
shot('megh2', lines=['n10b'], pre=0.3, post=0.5, set='lane', megh=MEGH_SORE,
     cam=move((965, 1240, 1.5), (PAW[0] + 40, PAW[1] - 150, 2.5), 0.4, 7.4),
     props_front=[cat('tiger', 'sit', 1130, CY + 46, LS, look=(-0.6, -0.9), brows=-0.4, mood='alert')],
     sfx=[(5.6, 'ting')])

# 17 asking
shot('ask', lines=['t5', 'm1', 't5b'], pre=0.3, gap=0.6, post=0.3, set='lane',
     megh=dict(paw_raise=0.5, look=lambda tl, d: (0.6, 0.7) if tl < 3.4 else (0.1, 0.8),
               brows=lambda tl, d: -0.5 if tl < 3.4 else -0.7, mood='alert', smile=0,
               head_dy=lambda tl, d: 8 * smooth((tl - 4.5) / 0.6)),
     cam=move((1010, 1170, 1.38), (1000, 1160, 1.45)),
     props_front=[cat('tiger', 'sit', 1130, CY + 46, LS, look=(-0.6, -0.9), brows=-0.6, mood='calm')])

# 18 three careful tries
shot('thorn', lines=['n11'], pre=0.2, post=0.3, dur=6.2, set='paw', pulls=(1.0, 2.4, 3.8),
     cam=move((540, 960, 1.0), (540, 980, 1.08)), sfx=[(4.35, 'pop'), (4.45, 'ting')])

# 19 the paw goes down; a long breath
_down = lambda tl, d: 0.5 * (1 - smooth((tl - 0.3) / 1.0))
shot('relief', lines=['m2'], pre=1.6, post=0.4, set='lane', music='home',
     megh=dict(paw_raise=_down, look=(0.6, 0.7), brows=-0.4, smile=ease(0, 1, 1.0, 2.0),
               head_dy=lambda tl, d: 6 * math.sin(min(max((tl - 0.7) / 1.3, 0), 1) * math.pi)),
     cam=move((1010, 1170, 1.45), (1010, 1165, 1.4)),
     props_front=[cat('tiger', 'sit', 1130, CY + 46, LS, look=(-0.6, -0.9), smile=1, brows=-0.4, tail=1.0)],
     sfx=[(0.8, 'sigh')])

# 20 sorry
shot('sorry', lines=['t6', 'm3'], pre=0.3, gap=0.5, post=0.7, set='lane', megh=dict(look=(0.6, 0.7), brows=-0.4, smile=1),
     cam=move((1010, 1170, 1.5), (1010, 1165, 1.6)),
     props_front=[cat('tiger', 'sit', 1130, CY + 46, LS, look=ease_look((0.1, 0.8), (-0.6, -0.9), 2.6, 3.6), brows=-0.8, smile=ease(-1, 0.8, 4, 6), tail=0.5)])

# 21 Friday: three carts of sweets, and Tiger is there
shot('fest', lines=['n12'], pre=0.5, post=0.5, **DRY, tod='night', glow=1.0, tint=(0.8, 0.77, 0.92), music='playful',
     fade=True, cam=move((540, 1380, 1.15), (585, 1650, 2.1), 0.5, 8.5),
     props_back=FEST + [PR('cart', 600, 1140, 0.36, kind=1), PR('cart', 330, 1330, 0.52, kind=0),
                        PR('cart', 800, 1500, 0.66, kind=2), PR('lights', 0, 0)],
     actors=[Actor('whisker', 'sit', at=(400, 1800), look=(0.6, 0.2), eye=0.6, smile=0.7),
             Actor('tiger', 'sit', at=(600, 1820), look=(0.2, 0.8), eye=lambda tl, d: 1.0 if tl < 4.6 else 0.1, smile=1,
                   mouth=lambda tl, d: 0.35 * abs(math.sin(tl * 3.2)) if tl > 4.9 else 0.0, blink=False, tail=1.4)],
     props_front=[PR('laddoo', 668, 1806, 0.8, bite=ease(0, 1, 4.4, 4.9))])

# 22 Tiger, to the children
NIGHTF = dict(**DRY, tod='night', glow=1.0, tint=(0.8, 0.77, 0.92))
CARTS = FEST + [PR('cart', 600, 1140, 0.36, kind=1), PR('cart', 330, 1330, 0.52, kind=0), PR('cart', 800, 1500, 0.66, kind=2), PR('lights', 0, 0)]
shot('small_voice', lines=['t7'], pre=0.6, post=4.2, **NIGHTF, music='home', cam=move((500, 1660, 1.95), (500, 1620, 1.65)), props_back=CARTS,
     actors=[Actor('megh', 'sit', at=(390, 1800), look=TO_R, eye=0.8, smile=1), Actor('tiger', 'sit', at=(620, 1815), look=EYES, eye=1, brows=-0.3, smile=0.8)])
story_end(EP, 't7')
# 23 the closing card
shot('end', lines=['w7'], pre=1.0, post=3.5, **NIGHTF, music='wise', cam=move((540, 1300, 1.1), (540, 1240, 1.16)), props_back=CARTS,
     actors=[Actor('whisker', 'sit', at=(400, 1800), look=(0.4, 0.1), eye=0.5, smile=0.7),
             Actor('tiger', 'sit', at=(600, 1820), look=(-0.4, -0.1), smile=1, tail=1.4)])
soften(EP, 'megh1', 'megh2', 'somuch', 'small_voice')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('noidea', 'wind', 'tea', 'sorry', 'megh1'), hold={'small_voice': 2.2, 'end': 1.8})
