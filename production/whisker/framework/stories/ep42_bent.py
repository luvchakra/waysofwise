"""Episode 42: The Tail in the Torchlight (was: Bent, and So Whole) (acceptance). Remade 2026-12-22 like season 2: a tail
that will not go straight, a cabbage leaf, and one little torch. Voices: ElevenLabs.
Episode-specific pieces in this file:
  - Tiger's kinked tail with a state (ST): 'up' (every sitting cat holds its tail straight up), 'kink' (0 = forced
    straight .. 1 = bent), 'splint' (stick and string), 'flick'.
  - The power cut: street lamp and windows driven per shot (shot.power, glow=), 'shade' darkness overlay.
  - The night wall: 'brick' backdrop, Shadow actors (silhouettes that can be lit), 'torchdark' (darkness with a
    torch-beam hole), 'eyes' (glowing eyes in the dark), 'girl' (Amma's granddaughter from behind, with torch), 'arm'.
  - Tumble actor (a sitting cat that can tip over), keycam(), lazy sfx times, sounds pop / boing / powerdown.
  - The closing source card comes from the framework (Episode(quotes=...))."""
import math, random
import cairo
import numpy as _np
import whisker.art as A
import whisker.engine as E
import whisker.sets as SETS
import whisker.score as SC
from whisker.engine import *
from whisker.remake import *
from whisker.art import TIGER, WHISKER, MEGH, BRUNO, MITHU, KAALU
from whisker import voices




# ------------------------------------------------------------------ cast
GINGER = dict(body='#b85a26', shade='#8a3e18', light='#de8a4c', white='#efd6b0',
              eye='#ffe84a', ear='#d39484', stripe='#7a3210', notch=True, eye_size=0.95,
              head=0.94, line=(0.2, 0.09, 0.04), thin=0.76)          # Kesar, as in episodes 18 and 32
KIT = dict(body='#6f7684', shade='#555b68', light='#959cab', white='#f4f1ea',
           eye='#8fd0e0', ear='#eeb0ae', stripe='#4d5360', notch=False, eye_size=1.3,
           head=1.18, line=(0.14, 0.14, 0.18))
voices.VOICES['kesar'] = dict(voice='am_puck', speed=1.0, pitch=1.05, formant='preserved',
                              eq='highpass=f=90,equalizer=f=2800:t=q:w=1.2:g=2', gain_db=0)
E.CAST['kesar'] = dict(pal=GINGER, voice='kesar', size=0.92, sub='#ffc9a0')
E.CAST['girl'] = dict(pal=None, voice='girl', size=1.0, sub='#ffd3e4')
E.CAST['kit'] = dict(pal=KIT, voice='kitten', size=0.42, sub='#ffffff')

EP = Episode(
    id='ep42', title='The Tail in the Torchlight',
    nugget='Straight tails are nice. Bendy ones are famous!',
    source='Tao Te Ching, chapter 22', tod='dusk', rain=False, seed=42, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[whispers] All the lights were out. [playfully] And up on the wall, all the cats looked just the same.'),
    ('cog', 'girl', '[worried] Kitty? Which one is mine?'),
    ('co2', 'narrator', '[whispers] And the torch went along the wall... along... and along... [surprised] and it stopped. On a very funny tail.'),
    ('n1', 'narrator', '[amused] Tiger had a tail. [softly] And Tiger did not like it.'),
    ('n2', 'narrator', "[playfully] Megh's tail was straight. Bruno's tail was straight. [amused] And even tiny Mithu's tail was as straight as a pencil."),
    ('n3', 'narrator', "[playfully] But Tiger's tail went up, and up... [surprised] and boing! It bent over, like a question mark."),
    ('k1', 'kesar', '[laughing] Ha! Bendy-tail! Bendy-tail!'),
    ('n4', 'narrator', '[softly] So Tiger tried to fix it.'),
    ('n5a', 'narrator', '[playfully] He licked it flat. Lick, lick, lick.'),
    ('n5b', 'narrator', '[whispers] He slept on it, all night long. [surprised] Boing!'),
    ('n5c', 'narrator', '[amused] And he tied it to a stick, with a bit of string. [shouting] Whoops! [laughing] And he fell off the box.'),
    ('t1', 'tiger', "[upset] It won't go straight!"),
    ('w1', 'whisker', '[chuckles] No. It never does what it is told. I like that about it.'),
    ('t2', 'tiger', '[crying] I hate it. [small voice] Everybody laughs.'),
    ('w2a', 'whisker', '[softly] Oh, little one. [amused] Do you see my ear? It has a bite out of it. I used to hide it, under a cabbage leaf.'),
    ('t2b', 'tiger', '[giggles] A cabbage leaf?'),
    ('w2b', 'whisker', '[chuckles] For a whole week. I was a cat with a salad on his head.'),
    ('n6', 'narrator', '[softly] And that night... [surprised] click! All the lights went out.'),
    ('n7', 'narrator', '[whispers] It was as dark as the inside of a boot. [worried] And down the lane came a little girl, with a torch. She had lost her kitten.'),
    ('g1', 'girl', "[worried] Which one is mine? They all look the same!"),
    ('n8a', 'narrator', '[whispers] The torch went along the wall. One cat. Two cats. Three cats.'),
    ('n8b', 'narrator', '[surprised] And then it stopped. On a tail. [playfully] Up, and up... and bent over, like a question mark.'),
    ('g2', 'girl', '[excited] That one! The bendy tail! My kitten always sits next to the bendy tail!'),
    ('n9a', 'narrator', '[softly] And there she was. One tiny kitten, all snuggled up to Tiger.'),
    ('n9b', 'narrator', '[happily] The girl scooped her up, and gave her a great big hug. [warmly] And she gave Tiger a pat, too. Pat, pat.'),
    ('n10', 'narrator', '[softly] And Tiger sat in the dark for a long, long time.'),
    ('t3', 'tiger', "[softly] It's the same tail, Whisker. [curious] It's still bendy."),
    ('w3', 'whisker', '[warmly] Still bendy.'),
    ('t3b', 'tiger', "[softly] But if it was straight... she'd still be looking."),
    ('n11', 'narrator', '[playfully] And the tail went... flick. All by itself. [warmly] And this time, Tiger let it.'),
    ('t4', 'tiger', "[curious] Is there something about you that's a little bit bendy? [warmly] Don't hide it under a cabbage leaf. [giggles] Somebody might be looking for you!"),
    ('w4', 'whisker', '[chuckles] I kept that leaf for years, you know. [whispers] Well. Until lunch.'),
])

# ------------------------------------------------------------------ tails
ST = dict(up=0.0, kink=1.0, splint=0.0, flick=0.0, t=0.0)
LAMP = dict(on=1.0)
THICK = {id(BRUNO): 1.4, id(MEGH): 0.72, id(MITHU): 0.8, id(KAALU): 1.05}
_tail0 = A._tail


def _bez(p, u):
    a, b, c, d = p
    v = 1 - u
    return (v ** 3 * a[0] + 3 * v * v * u * b[0] + 3 * v * u * u * c[0] + u ** 3 * d[0],
            v ** 3 * a[1] + 3 * v * v * u * b[1] + 3 * v * u * u * c[1] + u ** 3 * d[1])


def _tail(ctx, P, pts, width, s):
    walk = (s == 1 and width == 24)
    sit = (not walk) and abs(width / s - 24) < 0.5
    tiger = P is TIGER
    up = ST['up'] if sit else 0.0
    if not tiger and up <= 0.01:
        return _tail0(ctx, P, pts, width, s)
    p = [tuple(q) for q in pts[:4]]
    p0 = p[0]
    sway = (p[3][1] - (p0[1] - 56 * s)) if sit else 0.0
    if sit and tiger:      # sitting: Tiger's tail rises, then juts sideways at the bend
        p[1] = (p0[0] + 74 * s, p0[1] + 2 * s)
        p[2] = (p0[0] + 112 * s, p0[1] - 34 * s + sway * 0.5)
        p[3] = (p0[0] + 150 * s, p0[1] - 104 * s + sway)
    if up > 0:             # tail held straight up
        tgt = ((84, 0, 0.0), (114, -110, 0.2), (110, -262, 0.5))
        for i in range(1, 4):
            ox, oy, sw = tgt[i - 1]
            p[i] = (lerp(p[i][0], p0[0] + ox * s + sway * sw, up), lerp(p[i][1], p0[1] + oy * s, up))
    if not tiger:
        return _tail0(ctx, P, p, width * THICK.get(id(P), 1.0), s)
    N = 28
    K = 17 if up > 0.5 else 18
    line = [_bez(p, i / N) for i in range(N + 1)]
    kx, ky = line[K]
    base = -0.95 if walk else (1.25 if up > 0.5 else 0.95)
    ang = base * ST['kink'] + ST['flick'] * 0.42 * math.sin(ST['t'] * 10.0) * (-1 if walk else 1)
    ca, sa = math.cos(ang), math.sin(ang)
    for i in range(K + 1, N + 1):
        dx, dy = line[i][0] - kx, line[i][1] - ky
        line[i] = (kx + dx * ca - dy * sa, ky + dx * sa + dy * ca)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)

    def path():
        ctx.move_to(*line[0])
        for q in line[1:]:
            ctx.line_to(*q)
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
    ctx.move_to(*line[-2])          # cream tip
    ctx.line_to(*line[-1])
    setc(ctx, P['white'])
    ctx.set_line_width(width * 0.8)
    ctx.stroke()
    d0 = (line[K][0] - line[K - 2][0], line[K][1] - line[K - 2][1])
    n = math.hypot(*d0) or 1
    nx, ny = -d0[1] / n, d0[0] / n
    setc(ctx, P['line'], 0.55 * min(1.0, abs(ST['kink'])))     # crease at the bend
    ctx.set_line_width(2.4 * s)
    ctx.move_to(kx - nx * width * 0.42, ky - ny * width * 0.42)
    ctx.line_to(kx + nx * width * 0.1, ky + ny * width * 0.1)
    ctx.stroke()
    sp = ST['splint']
    if sp > 0.01 and sit:           # a stick tied along the tail with string
        a0, a1 = line[3], line[N]
        dx, dy = a1[0] - a0[0], a1[1] - a0[1]
        m = math.hypot(dx, dy) or 1
        ux, uy = dx / m, dy / m
        px, py = -uy, ux
        off = width * 0.72
        q0 = (a0[0] - px * off - ux * 6 * s, a0[1] - py * off - uy * 6 * s)
        q1 = (a1[0] - px * off + ux * 34 * s, a1[1] - py * off + uy * 34 * s)
        for col, w in ((LINE, 14 * s), ('#9a6e3c', 8 * s)):
            ctx.move_to(*q0)
            ctx.line_to(*q1)
            setc(ctx, col, sp)
            ctx.set_line_width(w)
            ctx.stroke()
        for i in (6, 12, 19, 25):
            cx_, cy_ = line[i]
            for dd in (-3, 3):
                ctx.move_to(cx_ + px * width * 0.62 + ux * dd * s, cy_ + py * width * 0.62 + uy * dd * s)
                ctx.line_to(cx_ - px * (off + 9 * s) + ux * (dd + 5) * s, cy_ - py * (off + 9 * s) + uy * (dd + 5) * s)
            setc(ctx, '#f6efe0', sp)
            ctx.set_line_width(3.2 * s)
            ctx.stroke()
        bx, by = line[25][0] - px * (off + 12 * s), line[25][1] - py * (off + 12 * s)
        for dd in (-1, 1):          # a little bow
            ctx.move_to(bx, by)
            ctx.curve_to(bx - 16 * s, by + dd * 14 * s, bx - 22 * s, by - dd * 2 * s, bx, by)
        ctx.stroke()


A._tail = _tail

_lamp0 = SETS.street_lamp
SETS.street_lamp = lambda ctx, t, on=1.0: _lamp0(ctx, t, on * LAMP['on'])

_ds0 = E.draw_set


def _draw_set(ctx, ep, s, tl, tg):
    ST.update(up=0.0, kink=1.0, splint=0.0, flick=0.0, t=tg)
    LAMP['on'] = V(getattr(s, 'power', 1.0), tl, s.dur)
    FG['on'] = s.setkw.get('props', True) is not False
    return _ds0(ctx, ep, s, tl, tg)


E.draw_set = _draw_set
_fg0 = E.foreground
FG = dict(on=True)
E.foreground = lambda ctx, t: _fg0(ctx, t) if FG['on'] else None


def tailstate(ctx, x, y, s=1.0, t=0.0, **k):
    ST.update(k)


def TST(**k):
    return ('tailstate', 0, 0, 1, k)


# ------------------------------------------------------------------ sounds
_sfx0 = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR = SC.SR
    if name == 'pop':
        m = int(0.2 * SR); tm = _np.arange(m) / SR
        s = _np.sin(2 * _np.pi * _np.cumsum(380 + 1100 * tm / 0.2) / SR) * _np.exp(-tm * 16)
        self.add(self.sfx, t, s, 0.16)
    elif name == 'boing':
        m = int(1.0 * SR); tm = _np.arange(m) / SR
        f = 210 * (1 + 0.4 * _np.sin(2 * _np.pi * 8 * tm) * _np.exp(-tm * 3))
        ph = 2 * _np.pi * _np.cumsum(f) / SR
        self.add(self.sfx, t, (_np.sin(ph) + 0.3 * _np.sin(2 * ph)) * _np.exp(-tm * 3.6), 0.13)
    elif name == 'powerdown':
        m = int(1.6 * SR); tm = _np.arange(m) / SR
        ph = 2 * _np.pi * _np.cumsum(170 * _np.exp(-tm * 2.0) + 28) / SR
        s = (_np.sin(ph) + 0.4 * _np.sin(2 * ph)) * _np.exp(-tm * 2.2)
        k = int(0.03 * SR)
        s[:k] += self.rng.standard_normal(k) * _np.linspace(1, 0, k) * 0.8
        self.add(self.sfx, t, s, 0.2)
    elif name == 'pat':
        m = int(0.09 * SR); tm = _np.arange(m) / SR
        self.add(self.sfx, t, SC.lp(self.rng.standard_normal(m), 700) * _np.exp(-tm * 45), 0.2)
    else:
        _sfx0(self, t, name)


SC.Mix.sfx_at = _sfx


# ------------------------------------------------------------------ props
def shade(ctx, x, y, s=1.0, t=0.0, a=0.5):
    if a <= 0.005:
        return
    ctx.rectangle(-1500, -1500, 4200, 5200)
    setc(ctx, (0.015, 0.02, 0.07, a))
    ctx.fill()


def box(ctx, x, y, s=1.0, t=0.0, w=190, h=150):
    """A wooden crate; (x, y) = base centre."""
    w, h = w * s, h * s
    ctx.rectangle(x - w / 2, y - h, w, h)
    fill_stroke(ctx, '#a5774a', 4)
    setc(ctx, mix('#a5774a', '#000', .35))
    ctx.set_line_width(4)
    for k in range(1, 4):
        ctx.move_to(x - w / 2, y - h * k / 4)
        ctx.line_to(x + w / 2, y - h * k / 4)
    ctx.move_to(x - w / 2, y)
    ctx.line_to(x + w / 2, y - h)
    ctx.stroke()
    ctx.rectangle(x - w / 2 - 6, y - h - 12, w + 12, 14)
    fill_stroke(ctx, '#b98a5a', 4)


LEDGE = 1330


def brick(ctx, x, y, s=1.0, t=0.0):
    """Backdrop: an old brick wall with a stone ledge the cats sit on."""
    ctx.rectangle(-1200, -1500, 3500, 5200)
    setc(ctx, '#5c3f34')
    ctx.fill()
    rnd = random.Random(42)
    bh, bw = 54, 132
    for r in range(-8, 44):
        yy = LEDGE - (r + 1) * bh
        off = (r % 2) * bw / 2
        for c in range(-8, 16):
            xx = c * bw + off - 200
            k = rnd.random()
            ctx.rectangle(xx + 3, yy + 3, bw - 6, bh - 6)
            setc(ctx, mix('#9a6048', '#7a4838', k))
            ctx.fill()
            if k > 0.85:
                ctx.rectangle(xx + 3, yy + 3, bw - 6, bh - 6)
                setc(ctx, (0.75, 0.6, 0.5, 0.25))
                ctx.fill()
    for px, py, sc, col in ((190, 760, 1.2, '#c4a88c'), (830, 930, 0.9, '#b89a80'), (560, 300, 1.4, '#c4a88c'), (960, 520, 0.8, '#b89a80')):
        poly(ctx, [(px - 90 * sc, py - 40 * sc), (px - 20 * sc, py - 72 * sc), (px + 70 * sc, py - 50 * sc), (px + 96 * sc, py + 10 * sc),
                   (px + 40 * sc, py + 58 * sc), (px - 50 * sc, py + 44 * sc), (px - 104 * sc, py + 8 * sc)])
        setc(ctx, col, 0.85)
        ctx.fill()
    # drain pipe
    ctx.rectangle(996, -1500, 34, 1500 + LEDGE)
    fill_stroke(ctx, '#55606a', 4)
    for yy in (420, 880, 1240):
        ctx.rectangle(988, yy, 50, 16)
        fill_stroke(ctx, '#3e464e', 3)
    # below the ledge: wall in shadow, then the ground
    ctx.rectangle(-1200, LEDGE + 44, 3500, 420)
    setc(ctx, (0.05, 0.03, 0.05, 0.4))
    ctx.fill()
    ctx.rectangle(-1200, LEDGE, 3500, 46)
    fill_stroke(ctx, '#a89888', 4)
    ctx.rectangle(-1200, LEDGE + 46, 3500, 12)
    setc(ctx, (0.1, 0.07, 0.07, 0.5))
    ctx.fill()
    ctx.rectangle(-1200, 1760, 3500, 2000)
    setc(ctx, '#4a403c')
    ctx.fill()
    ctx.move_to(-1200, 1760)
    ctx.line_to(2300, 1760)
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()


def torchdark(ctx, x, y, s=1.0, t=0.0, on=1.0, amb=0.0):
    """Darkness over everything, with a soft hole where the torch beam falls. (x, y) = beam centre, s = size."""
    R = 250 * s
    D = (0.012, 0.016, 0.05)
    a = 0.955 * (1 - amb)
    jx, jy = math.sin(t * 5.1) * 4, math.cos(t * 4.3) * 4
    x, y = x + jx, y + jy
    ctx.set_source(rad_grad(x, y, R * 0.5, R, [(0, (*D, a * (1 - on))), (0.65, (*D, a * (1 - 0.55 * on))), (1, (*D, a))]))
    ctx.rectangle(-1500, -1500, 4200, 5200)
    ctx.fill()
    if on > 0.01:
        ctx.set_source(rad_grad(x, y, 0, R, [(0, (1, 0.86, 0.55, 0.16 * on)), (0.7, (1, 0.8, 0.5, 0.07 * on)), (1, (1, 0.8, 0.5, 0))]))
        ctx.arc(x, y, R, 0, 2 * math.pi)
        ctx.fill()


def eyes(ctx, x, y, s=1.0, t=0.0, cats=(), a=1.0):
    """Pairs of eyes glowing in the dark. cats: (x, y, scale, palette)."""
    if a <= 0.01:
        return
    for i, (cx_, cy_, cs, P) in enumerate(cats):
        hs = cs * P['head']
        es = P['eye_size']
        bl = blink(t, i * 0.9 + 0.3, 3.1 + i * 0.4)
        hy = cy_ - 205 * cs - 2 * hs
        for side in (-1, 1):
            ex = cx_ + side * 30 * hs
            rx, ry = 13 * hs * es, 15 * hs * es * (0.12 if bl < 0.5 else 1.0)
            ctx.set_source(rad_grad(ex, hy, 1, rx * 3, [(0, hexc(P['eye'], 0.4 * a)), (1, hexc(P['eye'], 0))]))
            ctx.arc(ex, hy, rx * 3, 0, 2 * math.pi)
            ctx.fill()
            ellipse(ctx, ex, hy, rx, ry)
            setc(ctx, P['eye'], a)
            ctx.fill()
            ellipse(ctx, ex, hy, rx * 0.26, ry * 0.86)
            setc(ctx, (0.02, 0.02, 0.04, a))
            ctx.fill()


TORCH = (150, -335)      # torch grip in the girl's local coordinates


def girl(ctx, x, y, s=1.0, t=0.0, aim=(540, 1200), R=250, on=1.0, a=1.0):
    """Amma's little granddaughter from behind, dark against her own torchlight. (x, y) = bottom centre."""
    bob = math.sin(t * 2.3) * 5
    y = y + bob
    tx, ty = x + TORCH[0] * s, y + TORCH[1] * s
    bx, by = aim
    dx, dy = bx - tx, by - ty
    m = math.hypot(dx, dy) or 1
    ux, uy = dx / m, dy / m
    px, py = -uy, ux
    tipx, tipy = tx + ux * 96 * s, ty + uy * 96 * s
    if on > 0.01:        # the beam
        poly(ctx, [(tipx + px * 20 * s, tipy + py * 20 * s), (bx + px * R * 0.92, by + py * R * 0.92),
                   (bx - px * R * 0.92, by - py * R * 0.92), (tipx - px * 20 * s, tipy - py * 20 * s)])
        ctx.set_source(lin_grad(tipx, tipy, bx, by, [(0, (1, 0.9, 0.62, 0.3 * on * a)), (1, (1, 0.88, 0.6, 0.035 * on * a))]))
        ctx.fill()
    DK = (0.1, 0.085, 0.14, a)
    RIM = (1, 0.82, 0.52, 0.38 * on * a)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # shoulders and frock
    ctx.move_to(-205, 40)
    ctx.curve_to(-200, -120, -170, -230, -60, -262)
    ctx.line_to(60, -262)
    ctx.curve_to(170, -230, 200, -120, 205, 40)
    ctx.close_path()
    setc(ctx, DK)
    ctx.fill_preserve()
    setc(ctx, RIM)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.move_to(-205, 40)
    ctx.line_to(205, 40)
    setc(ctx, DK)
    ctx.set_line_width(12)
    ctx.stroke()
    # plaits with ribbons
    for sd in (-1, 1):
        for k in range(4):
            ellipse(ctx, sd * (112 + k * 5), -330 + k * 46 + math.sin(t * 2.3 + k) * 2, 25 - k * 2, 30)
            setc(ctx, DK)
            ctx.fill_preserve()
            setc(ctx, RIM)
            ctx.set_line_width(3)
            ctx.stroke()
        for dd in (-1, 1):
            poly(ctx, [(sd * 108, -368), (sd * 108 + dd * 40, -392), (sd * 108 + dd * 40, -346)])
            setc(ctx, (0.42, 0.08, 0.14, a))
            ctx.fill()
    # head
    ctx.arc(0, -372, 104, 0, 2 * math.pi)
    setc(ctx, DK)
    ctx.fill_preserve()
    setc(ctx, RIM)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.move_to(0, -476)             # parting
    ctx.line_to(0, -300)
    setc(ctx, (0.2, 0.17, 0.2, 0.6 * a))
    ctx.set_line_width(3)
    ctx.stroke()
    # arm
    ctx.move_to(150, -160)
    ctx.line_to(TORCH[0], TORCH[1] + 20)
    setc(ctx, RIM)
    ctx.set_line_width(66)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    ctx.move_to(150, -160)
    ctx.line_to(TORCH[0], TORCH[1] + 20)
    setc(ctx, DK)
    ctx.set_line_width(58)
    ctx.stroke()
    ctx.restore()
    # torch
    ctx.save()
    ctx.translate(tx, ty)
    ctx.rotate(math.atan2(uy, ux))
    ctx.scale(s, s)
    ctx.rectangle(-46, -22, 100, 44)
    setc(ctx, (0.1, 0.1, 0.13, a))
    ctx.fill()
    poly(ctx, [(54, -22), (96, -36), (96, 36), (54, 22)])
    setc(ctx, (0.16, 0.16, 0.2, a))
    ctx.fill()
    ellipse(ctx, 96, 0, 9, 34)
    setc(ctx, (1, 0.96, 0.75, on * a))
    ctx.fill()
    ctx.restore()
    if on > 0.01:
        ctx.set_source(rad_grad(tipx, tipy, 2, 90 * s, [(0, (1, 0.95, 0.7, 0.55 * on * a)), (1, (1, 0.9, 0.6, 0))]))
        ctx.arc(tipx, tipy, 90 * s, 0, 2 * math.pi)
        ctx.fill()


def arm(ctx, x, y, s=1.0, t=0.0, lean=0.0, a=1.0, flip=1, up=1):
    """A child's arm reaching up from below the frame; (x, y) = the palm."""
    if a <= 0.01:
        return
    bx, by = x + lean * 700, y + 900 * up
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for col, w in ((LINE, 58 * s), ('#c98e66', 50 * s)):
        ctx.move_to(x, y + 10 * s * up)
        ctx.line_to(bx, by)
        setc(ctx, col, a)
        ctx.set_line_width(w)
        ctx.stroke()
    k0, k1 = 0.42, 1.0                     # frock sleeve further down
    for col, w in ((LINE, 68 * s), ('#d8507a', 60 * s)):
        ctx.move_to(lerp(x, bx, k0), lerp(y, by, k0))
        ctx.line_to(bx, by)
        setc(ctx, col, a)
        ctx.set_line_width(w)
        ctx.set_line_cap(cairo.LINE_CAP_BUTT)
        ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for dd in (0.13, 0.16):                # bangles
        ctx.move_to(lerp(x, bx, dd) - 30 * s, lerp(y, by, dd))
        ctx.line_to(lerp(x, bx, dd) + 30 * s, lerp(y, by, dd))
        setc(ctx, '#e9c04a', a)
        ctx.set_line_width(7 * s)
        ctx.stroke()
    ellipse(ctx, x, y, 40 * s, 30 * s)
    ctx.set_source_rgba(*hexc('#d49a72', a))
    ctx.fill_preserve()
    setc(ctx, LINE, a)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    for k in (-1, 0, 1):
        ctx.move_to(x + k * 14 * s, y - 24 * s)
        ctx.line_to(x + k * 14 * s, y - 8 * s)
    ctx.set_line_width(2.5 * s)
    ctx.stroke()
    ellipse(ctx, x + flip * 40 * s, y + 6 * s, 12 * s, 18 * s)    # thumb
    ctx.set_source_rgba(*hexc('#d49a72', a))
    ctx.fill_preserve()
    setc(ctx, LINE, a)
    ctx.set_line_width(3 * s)
    ctx.stroke()


PROPS.update(tailstate=tailstate, shade=shade, box=box, brick=brick, torchdark=torchdark, eyes=eyes, girl=girl, arm=arm)


# ------------------------------------------------------------------ actors, cameras, timing helpers
class Shadow(Actor):
    """An actor seen as a dark shape; lit 0..1 brings its colours back."""

    def __init__(self, *a, lit=0.0, **k):
        super().__init__(*a, **k)
        self.lit = lit

    def draw(self, ctx, tl, tg, d, ep):
        lit = V(self.lit, tl, d)
        ctx.push_group()
        Actor.draw(self, ctx, tl, tg, d, ep)
        pat = ctx.pop_group()
        ctx.set_source(pat)
        ctx.paint()
        if lit < 0.99:
            ctx.set_source_rgba(0.04, 0.035, 0.07, (1 - lit) * 0.97)
            ctx.mask(pat)


class Tumble(Actor):
    """A sitting cat that can be tipped: rot (radians), dx, dy may be animated."""

    def __init__(self, *a, rot=0.0, dx=0.0, dy=0.0, **k):
        super().__init__(*a, **k)
        self.rot, self.dx, self.dy = rot, dx, dy

    def draw(self, ctx, tl, tg, d, ep):
        x, y = self.at
        ctx.save()
        ctx.translate(x + V(self.dx, tl, d), y + V(self.dy, tl, d))
        ctx.rotate(V(self.rot, tl, d))
        ctx.translate(-x, -y)
        Actor.draw(self, ctx, tl, tg, d, ep)
        ctx.restore()


def keycam(*keys):
    """Camera through keys (time, (x, y, zoom)); a time may be a lambda tl, d."""
    def fn(tl, d):
        ks = [(V(t, tl, d), p) for t, p in keys]
        if tl <= ks[0][0]:
            return ks[0][1]
        for (ta, pa), (tb, pb) in zip(ks, ks[1:]):
            if tl <= tb:
                k = smooth((tl - ta) / max(tb - ta, 1e-6))
                return tuple(lerp(pa[i], pb[i], k) for i in range(3))
        return ks[-1][1]
    return FnCam(fn)


_LT = {}


def L0(shot, lid, k=0.0):
    """Local time in a shot at which a line starts (k=0) .. ends (k=1). Only valid once the episode is built."""
    if (shot, lid) not in _LT:
        s = next(x for x in EP.shots if x.name == shot)
        _LT[(shot, lid)] = (EP.L[lid]['at'] - s.start, EP.L[lid]['dur'])
    a, dur = _LT[(shot, lid)]
    return a + k * dur


def at(shot, lid, k=0.0, plus=0.0):
    return lambda tl=0, d=0: L0(shot, lid, k) + plus


_build0 = EP.build


def _build():
    r = _build0()
    for s in EP.shots:       # sfx times may be given as lambdas tied to a spoken line
        s.sfx = [(t(0, s.dur) if callable(t) else t, n) for t, n in s.sfx]
    return r


EP.build = _build

# ------------------------------------------------------------------ staging
NOPUD = dict(puddle_on=False, wet=0.5)
W_AT = (400, 1790)
T_AT = (700, 1805)
TSC = 0.85 * 0.68                      # Tiger's default on-screen scale down here
T_HEAD = (T_AT[0], T_AT[1] - 205 * TSC)
W_HEAD = (W_AT[0] - 95, W_AT[1] - 80)
NIGHT_TINT = (0.56, 0.62, 0.9)
TWO = (545, 1640, 1.75)


def W(**k):
    k.setdefault('eye', 0.0)
    return Actor('whisker', 'curl', at=W_AT, **k)


def T(at=T_AT, **k):
    return Actor('tiger', 'sit', at=at, **k)


def SH(a=0.36):
    return ('shade', 0, 0, 1, dict(a=a))


# 1 title: sunset, Tiger scowling back at the tail
EP.shot('title', dur=4.4, tod='sunset', music='intro', **NOPUD, rays=0.3,
        cam=move((560, 1480, 1.3), (580, 1560, 1.5)),
        actors=[W(), T(look=(0.9, 0.5), brows=0.4, smile=-0.3, head_dx=6, tilt=0.06)])

# 2 "Tiger had always hated the tail."
EP.shot('hated', lines=['n1'], pre=0.3, post=0.5, tod='morning', **NOPUD, rays=0.4,
        cam=move((735, 1690, 2.4), (750, 1700, 2.8)),
        actors=[T(look=(0.9, 0.6), brows=0.6, smile=-0.5, head_dx=8, tilt=0.08, tail=0.5)])

# 3 every other cat had a straight tail
C_MEGH, C_BRUNO, C_MITHU = (255, 1815), (540, 1820), (815, 1815)
EP.shot('straight', lines=['n2'], pre=0.3, post=0.5, tod='morning', music='playful', **NOPUD, rays=0.4,
        cam=keycam((0, (300, 1640, 1.7)), (at('straight', 'n2', 0.28), (300, 1640, 1.78)),
                   (at('straight', 'n2', 0.38), (560, 1640, 1.75)), (at('straight', 'n2', 0.52), (560, 1640, 1.78)),
                   (at('straight', 'n2', 0.66), (800, 1690, 2.1)), (at('straight', 'n2', 1.3), (805, 1690, 2.2))),
        props_back=[TST(up=1.0)],
        actors=[Actor('megh', 'sit', at=C_MEGH, look=(0.3, -0.2), smile=0.6, tail=0.3),
                Actor('bruno', 'sit', at=C_BRUNO, look=(0.0, 0.0), smile=0.3, eye=0.7, tail=1.7),
                Actor('mithu', 'sit', at=C_MITHU, look=(-0.3, -0.2), smile=0.8, tail=2.9,
                      paw_raise=lambda tl, d: 0.5 * smooth((tl - L0('straight', 'n2', 0.8)) / 0.4))])

# 4 but Tiger's bent sideways
T_BIG = (520, 1815)
BEND = at('bent', 'n3', 0.5)
bent_k = lambda tl, d: smooth((tl - BEND()) / 0.22)
EP.shot('bent', lines=['n3'], pre=0.3, post=0.6, tod='morning', **NOPUD, rays=0.4,
        cam=move((580, 1560, 1.7), (600, 1545, 1.9)), sfx=[(BEND, 'boing')],
        props_back=[TST(up=1.0, kink=lambda tl, d: bent_k(tl, d) * (1 + 0.25 * math.exp(-max(tl - BEND(), 0) * 5) * math.cos((tl - BEND()) * 18)))],
        actors=[T(T_BIG, scale=1.25, look=lambda tl, d: (0.9 * bent_k(tl, d), -0.5 * bent_k(tl, d)),
                  smile=lambda tl, d: 0.8 - 1.3 * bent_k(tl, d), brows=lambda tl, d: -0.7 * bent_k(tl, d),
                  eye=lambda tl, d: 1.0 + 0.15 * bent_k(tl, d), head_dx=lambda tl, d: 6 * bent_k(tl, d))])

# 5 "Ha! Kinky-tail!"
K_AT = (330, 1805)
EP.shot('kesar', lines=['k1', 'n4'], pre=0.3, gap=0.5, post=0.4, tod='morning', **NOPUD, rays=0.4, fade=True,
        cam=move((530, 1650, 1.7), (560, 1655, 1.85)),
        actors=[Actor('kesar', 'sit', at=K_AT, look=(0.8, 0.1), smile=1.0, brows=0.3, paw_raise=0.8,
                      head_dy=lambda tl, d: 5 * math.sin(tl * 15) * (1 - smooth((tl - 2.6) / 0.5)),
                      tilt=lambda tl, d: 0.1 * math.sin(tl * 7.5), eye=0.5),
                T(look=lambda tl, d: (-0.5, 0.2) if tl < 1.4 else (0.2, 0.8), brows=-0.7, smile=-0.6,
                  head_dy=ease(0, 10, 1.2, 2.2), tail=0.4)])

# 6 licked it flat / slept on it / tied it to a stick
EP.shot('lick', lines=['n5a'], pre=0.2, post=0.3, tod='morning', **NOPUD, rays=0.4,
        cam=move((570, 1650, 1.9), (580, 1655, 2.0)),
        actors=[Actor('tiger', 'lick', at=T_BIG, scale=1.25, look=(0.8, 0.6), brows=0.3, tilt=0.1)])

POP = at('sleep', 'n5b', 0.82)
EP.shot('sleep', lines=['n5b'], pre=0.2, post=1.1, tod='night', tint=(0.74, 0.78, 0.98), **NOPUD, sfx=[(POP, 'pop')],
        cam=move((500, 1700, 1.95), (500, 1705, 2.05)),
        props_back=[TST(kink=lambda tl, d: -0.15 + 1.15 * smooth((tl - POP()) / 0.12) * (1 + 0.3 * math.exp(-max(tl - POP(), 0) * 6) * math.cos((tl - POP()) * 20)))],
        actors=[Actor('tiger', 'curl', at=(540, 1815), scale=1.25, eye=lambda tl, d: 0.0 if tl < POP() + 0.15 else 0.6,
                      look=(0.9, 0.8), blink=False, head_lift=lambda tl, d: 0.3 * smooth((tl - POP() - 0.1) / 0.3))])

BOX = (680, 1840)
BH = 150
T_BOX = (BOX[0], BOX[1] - BH - 12)
FALL = at('stick', 'n5c', 0.55)
fall_k = lambda tl, d: min(max((tl - FALL()) / 0.5, 0), 1)
SBIG = 1.25 * 0.68
EP.shot('stick', lines=['n5c'], pre=0.3, post=1.2, tod='morning', **NOPUD, rays=0.4,
        cam=move((620, 1560, 1.5), (580, 1600, 1.6)), sfx=[(at('stick', 'n5c', 0.55, 0.45), 'thud'), (at('stick', 'n5c', 0.55, 0.85), 'boing')],
        props_back=[TST(up=lambda tl, d: 1.0 - 0.6 * smooth((tl - FALL() - 0.7) / 0.3),
                        kink=lambda tl, d: smooth((tl - FALL() - 0.75) / 0.15),
                        splint=lambda tl, d: 1 - smooth((tl - FALL() - 0.7) / 0.15)),
                    ('box', BOX[0], BOX[1], 1.0)],
        actors=[Tumble('tiger', 'sit', at=T_BOX, scale=1.25,
                       rot=lambda tl, d: 0.07 * math.sin(tl * 6.5) * smooth((tl - 1.6) / 1.5) * (1 - fall_k(tl, d)) - 1.5 * fall_k(tl, d) ** 2,
                       dx=lambda tl, d: -175 * fall_k(tl, d),
                       dy=lambda tl, d: (BH + 12 - 78 * SBIG) * fall_k(tl, d) ** 2 - 18 * math.sin(min(max((tl - FALL() - 0.5) / 0.3, 0), 1) * math.pi),
                       smile=lambda tl, d: 0.9 if tl < FALL() - 0.4 else -0.4,
                       brows=lambda tl, d: 0.0 if tl < FALL() - 0.4 else -0.7,
                       eye=lambda tl, d: 1.0 if tl < FALL() + 0.5 else 0.45,
                       look=lambda tl, d: (0.5, -0.6) if tl < FALL() else (0, 0))])

# 7 "It won't go straight!"  "No. It is not that kind of tail."
EP.shot('wontgo', lines=['t1', 'w1'], pre=0.4, gap=0.6, post=0.5, **NOPUD, fade=True,
        cam=move((550, 1640, 1.65), (540, 1640, 1.8)),
        actors=[W(eye=lambda tl, d: 0.5 * smooth((tl - L0('wontgo', 't1', 0.8)) / 0.4), look=(0.8, 0.3),
                  head_lift=lambda tl, d: 0.4 * smooth((tl - L0('wontgo', 't1', 0.9)) / 0.6), smile=0.3),
                T(look=(-0.8, -0.1), brows=-0.8, smile=-0.5, tail=0.9,
                  paw_raise=lambda tl, d: 0.7 * (0.5 + 0.5 * math.sin(tl * 9)) * (1 - smooth((tl - L0('wontgo', 't1', 1.0)) / 0.4)),
                  tilt=lambda tl, d: 0.06 * math.sin(tl * 8) * (1 - smooth((tl - L0('wontgo', 't1', 1.0)) / 0.4)))])

# 8 "I hate it."
EP.shot('hate', lines=['t2'], pre=0.4, post=0.5, music='sad', **NOPUD,
        cam=move((T_HEAD[0] + 20, T_HEAD[1] + 20, 2.7), (T_HEAD[0] + 20, T_HEAD[1] + 14, 3.0)),
        actors=[W(eye=0.5, head_lift=0.4), T(look=ease_look((0.6, 0.8), (-0.6, 0.3), 2.0, 3.0), head_dy=8, tail=0.4, **SAD)])

# 9 the cabbage leaf
EP.shot('leaf', lines=['w2a'], pre=0.3, post=0.4, **NOPUD, cam=move((W_HEAD[0] + 60, W_HEAD[1] + 10, 2.4), (W_HEAD[0] + 60, W_HEAD[1] + 5, 2.7)),
        actors=[W(eye=0.6, look=ease_look((0.9, 0.1), (0.1, -0.7), 2.5, 3.5), head_lift=0.5, smile=0.5, tilt=ease(0, 0.1, 2.5, 3.5))])
EP.shot('salad', lines=['t2b', 'w2b'], pre=0.3, gap=0.4, post=0.8, music='playful', **NOPUD, cam=move((545, 1645, 1.75), (540, 1650, 1.9)),
        actors=[W(eye=0.55, look=(0.9, 0.1), head_lift=0.5, smile=0.9),
                T(look=(-0.8, -0.1), brows=-0.3, smile=1.2, tail=0.7, tilt=giggle(0.05, 11))])

# 10 that evening the lights went out
CUT = at('cut', 'n6', 0.5)


def power(tl, d):
    x = tl - CUT()
    if x < 0:
        return 1.0
    if x < 0.1:
        return 0.25
    if x < 0.26:
        return 0.95
    if x < 0.36:
        return 0.12
    if x < 0.55:
        return 0.7
    return 0.0


s_cut = EP.shot('cut', lines=['n6'], pre=0.6, post=0.9, tod='night', music='tension', **NOPUD, fade=True, glow=power,
                cam=move((540, 1180, 1.0), (540, 1260, 1.08)), sfx=[(CUT, 'powerdown')],
                props_front=[('shade', 0, 0, 1, dict(a=lambda tl, d: 0.5 * (1 - power(tl, d))))],
                actors=[W(eye=lambda tl, d: 0.0 if tl < CUT() + 0.4 else 0.45, eye_open_r=0.0, look=(0.5, -0.5), blink=False),
                        T(look=lambda tl, d: (0.0, 0.2) if tl < CUT() else (0.2, -0.8), mood='alert', tail=0.3,
                          eye=lambda tl, d: 1.0 if tl < CUT() else 1.15)])
s_cut.power = power

# 11 the wall in the dark
SROW = 0.8
ROW = [('megh', 80), ('bruno', 240), ('kaalu', 410), ('mithu', 555)]
TX, KX = 700, 882
TROW = 0.96                    # Tiger's scale on the ledge
T_L = (TX, LEDGE + 2)
K_L = (KX, LEDGE + 2)
WALL = dict(tod='night', props=False, puddle_on=False, tint=(1.0, 0.94, 0.86))
EYE_ROW = [(x, LEDGE + 2, SROW * E.CAST[c]['size'], E.CAST[c]['pal']) for c, x in ROW]
EYE_T = [(TX, LEDGE + 2, TROW * 0.68, TIGER)]
TAILPT = (TX + 95, LEDGE - 140)          # about where Tiger's tail bends


def row(lit_t=0.0, lit_k=0.0, t_kw=None, k_kw=None, k_to=None, k_move=None):
    t_kw = {**dict(look=(0, 0.1), tail=0.2), **(t_kw or {})}
    k_kw = dict(k_kw or {})
    k_kw.setdefault('eye', 0.0)
    acts = [Shadow(c, 'sit', at=(x, LEDGE + 2), scale=SROW, tail=i * 1.3, look=(0.1, 0.5)) for i, (c, x) in enumerate(ROW)]
    acts.append(Shadow('tiger', 'sit', at=T_L, scale=TROW, lit=lit_t, **t_kw))
    acts.append(Shadow('kit', 'curl', at=K_L, to=k_to, move=k_move, then='curl', scale=TROW, lit=lit_k, **k_kw))
    return acts


def wall(name, beam, R=1.0, girl_x=300, girl_on=True, eyes_t=1.0, on=1.0, front=(), amb=0.0, **kw):
    bx = lambda tl, d: beam(tl, d)[0]
    by = lambda tl, d: beam(tl, d)[1]
    pf = list(front) + [('torchdark', bx, by, R, dict(on=on, amb=amb)),
                        ('eyes', 0, 0, 1, dict(cats=EYE_ROW)), ('eyes', 0, 0, 1, dict(cats=EYE_T, a=eyes_t))]
    if girl_on:
        pf.append(('girl', girl_x, 1960, 1.0, dict(aim=lambda tl, d: beam(tl, d), R=lambda tl, d: 250 * V(R, tl, d), on=on)))
    return EP.shot(name, **WALL, props_back=[TST(up=1.0), ('brick', 0, 0, 1)], props_front=pf, **kw)


def path(*keys):
    """Beam path through (time, (x, y)); a time may be a lambda."""
    def fn(tl, d):
        ks = [(V(t, tl, d), p) for t, p in keys]
        if tl <= ks[0][0]:
            return ks[0][1]
        for (ta, pa), (tb, pb) in zip(ks, ks[1:]):
            if tl <= tb:
                k = smooth((tl - ta) / max(tb - ta, 1e-6))
                return (lerp(pa[0], pb[0], k), lerp(pa[1], pb[1], k))
        return ks[-1][1]
    return fn


wall('girl', lines=['n7'], pre=0.6, post=0.4, fade=True,
     beam=path((0.3, (-320, 1640)), (2.9, (170, 1600)), (5.4, (420, 1660)), (7.6, (300, 1540)), (10.0, (520, 1600))),
     girl_x=lambda tl, d: lerp(-420, 300, smooth((tl - 0.2) / 4.6)), R=0.85,
     cam=move((540, 1000, 1.0), (540, 1040, 1.04)), sfx=[(1.2, 'footsteps'), (3.0, 'footsteps'), (6.0, 'meow')],
     actors=row())

wall('which', lines=['g1'], pre=0.3, post=0.5,
     beam=path((0, (520, 1600)), (1.2, (760, 1500)), (2.4, (330, 1470)), (3.6, (600, 1520)), (5.0, (420, 1480))),
     girl_x=lambda tl, d: 300 + 14 * math.sin(tl * 1.9), R=0.85, cam=fixed(540, 1040, 1.04), actors=row())

wall('sweep', lines=['n8a'], pre=0.3, post=0.3,
     beam=path((0, (420, 1480)), (0.9, (40, 1210)), (at('sweep', 'n8a', 0.5), (250, 1200)), (at('sweep', 'n8a', 0.78), (420, 1200)),
               (at('sweep', 'n8a', 1.0, 0.3), (560, 1215))),
     girl_x=300, R=0.85, cam=move((540, 1040, 1.04), (500, 1120, 1.3)), actors=row())

wall('caught', lines=['n8b'], pre=0.2, post=0.6, music='discovery',
     beam=path((0, (560, 1215)), (at('caught', 'n8b', 0.22), (TAILPT[0], TAILPT[1] + 10)), (99, (TAILPT[0], TAILPT[1] + 10))),
     girl_x=300, R=lambda tl, d: 0.85 - 0.2 * smooth((tl - L0('caught', 'n8b', 0.2)) / 1.0),
     cam=keycam((0, (500, 1120, 1.3)), (at('caught', 'n8b', 0.3), (TAILPT[0] - 30, TAILPT[1] + 30, 2.3)),
                (at('caught', 'n8b', 1.0, 0.6), (TAILPT[0] - 30, TAILPT[1] + 30, 2.6))),
     sfx=[(at('caught', 'n8b', 0.24), 'bell')],
     actors=row())

lit_in = lambda tl, d: smooth((tl - 0.3) / 0.7)
wall('thatone', lines=['g2'], pre=0.3, post=0.6,
     beam=path((0, (TAILPT[0], TAILPT[1] + 10)), (0.9, (770, 1215)), (99, (770, 1215))),
     girl_on=False, R=lambda tl, d: 0.65 + 0.95 * smooth((tl - 0.1) / 0.9), eyes_t=lambda tl, d: 1 - lit_in(tl, d),
     cam=move((TAILPT[0] - 30, TAILPT[1] + 30, 2.3), (775, 1205, 1.95), 0.0, 1.2),
     actors=row(lit_t=lit_in, lit_k=lit_in,
                t_kw=dict(eye=1.15, brows=-0.4, mood='alert', look=lambda tl, d: (0.0, 0.3) if tl < 2.2 else (0.8, 0.5)),
                k_kw=dict(eye=lambda tl, d: 0.0 if tl < 1.6 else 0.9, head_lift=ease(0, 0.6, 1.5, 2.2), look=(0, 0.2))))

wall('kitten', lines=['n9a'], pre=0.3, post=0.5,
     beam=lambda tl, d: (770, 1215), girl_on=False, R=1.6, eyes_t=0.0, sfx=[(0.5, 'meow')],
     cam=move((790, 1215, 2.3), (815, 1235, 2.7)),
     actors=row(lit_t=1.0, lit_k=1.0, t_kw=dict(look=(0.8, 0.6), smile=0.4, eye=0.9),
                k_kw=dict(eye=0.9, head_lift=0.6, look=(-0.3, -0.4), smile=0.8)))

SC0 = at('scoop', 'n9b', 0.05)
SC1 = at('scoop', 'n9b', 0.45)
PAT = at('scoop', 'n9b', 0.55)
GO = at('scoop', 'n9b', 1.0, 0.5)
K_OUT = (KX - 120, LEDGE + 800)


def kit_xy(tl, d):
    k = smooth((tl - SC0() - 0.5) / max(SC1() - SC0(), 0.1))
    return lerp(K_L[0], K_OUT[0], k), lerp(K_L[1], K_OUT[1], k) - 60 * math.sin(min(k * 2.4, 1) * math.pi)


def hands_y(tl, d):
    rise = smooth((tl - SC0()) / 0.5)
    return lerp(LEDGE + 700, kit_xy(tl, d)[1] - 2, rise)


def pat_k(tl, d):
    return smooth((tl - PAT()) / 0.5) * (1 - smooth((tl - GO() + 0.2) / 0.5))


T_TOP = (TX, LEDGE + 2 - 205 * TROW * 0.68 - 66 * TROW * 0.68 * 1.12)
pat_bob = lambda tl, d: max(0.0, math.sin((tl - PAT() - 0.5) * 7.5)) * (1 if PAT() + 0.5 < tl < GO() - 0.2 else 0)


class Kit(Shadow):
    def draw(self, ctx, tl, tg, d, ep):
        self.at = kit_xy(tl, d)
        Shadow.draw(self, ctx, tl, tg, d, ep)
        self.at = K_L


_scoop_row = row(lit_t=1.0, lit_k=1.0,
                 t_kw=dict(look=lambda tl, d: (0.6, 0.6) if tl < PAT() else (0, 0.2),
                           eye=lambda tl, d: 0.9 - 0.8 * pat_k(tl, d), smile=lambda tl, d: 0.3 + 0.7 * pat_k(tl, d),
                           head_dy=lambda tl, d: 7 * pat_bob(tl, d), blink=False))[:-1]
_scoop_row.append(Kit('kit', 'curl', at=K_L, scale=TROW, lit=1.0, eye=0.9, head_lift=0.6, look=(-0.2, -0.5), smile=0.9))
wall('scoop', lines=['n9b'], pre=0.3, post=1.4,
     beam=path((0, (770, 1215)), (GO, (770, 1215)), (at('scoop', 'n9b', 1.0, 1.7), (300, 1900))),
     girl_on=False, R=lambda tl, d: 1.6 - 0.7 * smooth((tl - GO()) / 1.0), eyes_t=lambda tl, d: smooth((tl - GO() - 0.5) / 0.6),
     cam=move((815, 1235, 2.3), (760, 1215, 1.9), 0.0, 1.5),
     sfx=[(at('scoop', 'n9b', 0.05, 0.5), 'meow'), (at('scoop', 'n9b', 0.55, 0.55), 'pat'), (at('scoop', 'n9b', 0.55, 1.39), 'pat'),
          (at('scoop', 'n9b', 1.0, 0.5), 'footsteps')],
     front=[('arm', lambda tl, d: kit_xy(tl, d)[0] - 46, hands_y, 0.8, dict(lean=-0.12, flip=-1, a=lambda tl, d: 1.0 if tl > SC0() else 0.0)),
            ('arm', lambda tl, d: kit_xy(tl, d)[0] + 52, hands_y, 0.8, dict(lean=-0.06, a=lambda tl, d: 1.0 if tl > SC0() else 0.0)),
            ('arm', lambda tl, d: T_TOP[0] + 6, lambda tl, d: lerp(T_TOP[1] - 700, T_TOP[1] - 6 + 7 * pat_bob(tl, d), pat_k(tl, d)), 0.8,
             dict(lean=0.45, flip=-1, up=-1, a=lambda tl, d: 1.0 if tl > PAT() else 0.0))],
     actors=_scoop_row)

# 12 Tiger sat in the dark a long time after
DARK = dict(tod='night', tint=NIGHT_TINT, glow=0.0, **NOPUD)


def dark_shot(name, **kw):
    s = EP.shot(name, **DARK, **kw)
    s.power = 0.0
    return s


dark_shot('after', lines=['n10'], pre=1.0, post=0.8, music='home', fade=True,
          cam=move((560, 1420, 1.15), (600, 1580, 1.55)), props_front=[SH(0.34)],
          actors=[W(), T(look=(0.9, 0.5), tail=0.5, eye=0.9)])

dark_shot('same', lines=['t3', 'w3'], pre=0.4, gap=0.6, post=0.4,
          cam=move(TWO, (530, 1640, 1.9)), props_front=[SH(0.3)],
          actors=[W(eye=0.5, look=(0.8, 0.2), head_lift=0.45, smile=0.6),
                  T(look=lambda tl, d: (0.9, 0.5) if tl < L0('same', 't3', 0.45) else (-0.8, -0.1), brows=-0.3, tail=0.5)])
dark_shot('looking', lines=['t3b'], pre=0.3, post=1.0,
          cam=move((T_HEAD[0] + 20, T_HEAD[1] + 14, 2.6), (T_HEAD[0] + 20, T_HEAD[1] + 10, 2.9)), props_front=[SH(0.24)],
          actors=[W(eye=0.5, look=(0.8, 0.2), head_lift=0.45, smile=0.6),
                  T(look=ease_look((0.1, 0.7), (0, 0), 1.8, 2.6), brows=-0.6, eye=1.05, smile=ease(-0.2, 0.9, 1.8, 3.2), tail=0.5)])

FL = at('flick', 'n11', 0.32)
BACK = at('flick', 'n11', 1.0, 0.5)
back_k = lambda tl, d: smooth((tl - BACK()) / 0.9)
flick_k = lambda tl, d: (math.exp(-max(tl - FL(), 0) * 1.6) if tl > FL() else 0.0) + 0.6 * (math.exp(-max(tl - BACK() + 0.4, 0) * 1.2) if tl > BACK() - 0.4 else 0.0)
s_fl = EP.shot('flick', lines=['n11'], pre=0.5, post=1.5, tod='night', tint=NIGHT_TINT, **NOPUD,
               glow=back_k, cam=move((740, 1690, 2.3), (700, 1660, 1.9), 1.0, 99.0),
               sfx=[(at('flick', 'n11', 1.0, 0.5), 'bell')],
               props_back=[TST(flick=flick_k)],
               props_front=[('shade', 0, 0, 1, dict(a=lambda tl, d: 0.3 * (1 - back_k(tl, d))))],
               actors=[W(eye=0.0, smile=0.8),
                       T(look=(0.9, 0.6), head_dx=6, tilt=0.06, tail=0.5,
                         brows=lambda tl, d: -0.3 * (1 - smooth((tl - L0('flick', 'n11', 0.55)) / 0.8)),
                         smile=lambda tl, d: 1.0 * smooth((tl - L0('flick', 'n11', 0.55)) / 1.0),
                         eye=lambda tl, d: 0.95 - 0.4 * smooth((tl - L0('flick', 'n11', 0.8)) / 0.8))])
s_fl.power = back_k

# 13 Tiger, to the children
EP.shot('bendy', lines=['t4'], pre=0.6, post=4.2, tod='night', music='home', **NOPUD, cam=move((600, 1650, 1.95), (580, 1620, 1.7)),
        props_back=[TST(flick=lambda tl, d: 0.35 * max(0.0, math.sin(tl * 0.9)) ** 6)],
        actors=[W(eye=0.4, look=(0.8, 0.2), head_lift=0.35, smile=0.9), T(look=EYES, brows=-0.2, smile=1.0, tail=0.6)])
story_end(EP, 't4')
# 14 the closing card
EP.shot('end', lines=['w4'], pre=1.0, post=3.5, tod='night', music='wise', **NOPUD,
        cam=move((560, 1500, 1.3), (570, 1540, 1.42)),
        props_back=[TST(flick=lambda tl, d: 0.35 * max(0.0, math.sin(tl * 0.9)) ** 6)],
        actors=[W(eye=0.2, smile=1.0), T(look=(0.5, 0.5), eye=0.12, smile=1.0, tail=0.5, blink=False)])

# 0 cold open (made here, because it uses the night wall above; it plays first)
_n = len(EP.shots)
wall('cold1', lines=['co1', 'cog'], pre=0.5, gap=0.4, post=0.3, music='tension',
     beam=path((0, (200, 1700)), (2.0, (500, 1600)), (3.6, (250, 1450)), (5.6, (600, 1500)), (8.0, (420, 1480))),
     girl_x=300, R=0.85, cam=move((540, 1040, 1.0), (540, 1060, 1.08)), actors=row())
wall('cliffhanger', lines=['co2'], pre=0.3, post=1.2,
     beam=path((0, (420, 1480)), (0.8, (40, 1210)), (at('cliffhanger', 'co2', 0.6), (560, 1215)), (at('cliffhanger', 'co2', 0.72), (TAILPT[0], TAILPT[1] + 10)), (99, (TAILPT[0], TAILPT[1] + 10))),
     girl_x=300, R=0.7, sfx=[(at('cliffhanger', 'co2', 0.72), 'bell')],
     cam=keycam((0, (540, 1060, 1.08)), (at('cliffhanger', 'co2', 0.6), (520, 1110, 1.3)), (at('cliffhanger', 'co2', 1.0, 0.5), (TAILPT[0] - 30, TAILPT[1] + 30, 2.3))),
     actors=row())
intro_slot(EP, tod='sunset', **NOPUD)
EP.shots[:] = EP.shots[_n:] + EP.shots[:_n]
soften(EP, 'lick', 'stick', 'bendy')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('hated', 'which', 'after'), hold={'bendy': 2.2, 'end': 1.8})
