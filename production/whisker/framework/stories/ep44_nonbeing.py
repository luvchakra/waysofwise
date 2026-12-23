"""Episode 44: What's in the Middle of a Wheel? (was: Non-Being Is What We Use) (making room; Tao Te Ching ch. 11).
Remade 2026-12-22 like season 2: a bottle cap game, a spinning wheel, and somebody big and orange. Voices: ElevenLabs.
Episode-specific pieces in this file: Amma's window with her spinning wheel (charkha: turning, hub hole that can
be plugged, glow), a brick wall cats sit on, the gutter slope with a rolling bottle cap, a beetle, a 'rules' speech
bubble, a wheel thought bubble, the X actor (any pose from a function), Tiger's kinked tail, sounds giggle, giggle2,
roll, tink, whirr:N, grind."""
import math, random
import numpy as np
import cairo
import whisker.art as _art
import whisker.engine as E
import whisker.score as SC
from whisker.engine import *
from whisker.remake import *
from whisker.art import draw_head, cat_walk, TIGER




EP = Episode(
    id='ep44', title="What's in the Middle of a Wheel?",
    nugget="Nothing at all! That's why it spins.",
    source='Tao Te Ching, chapter 11', tod='morning', rain=False, seed=44, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', "[playfully] Here is a wheel. Round and round and round it goes. [whispers] And right in the middle of it... there's a secret."),
    ('co2', 'tiger', "[curious] What is it? What's in the middle?"),
    ('co3', 'narrator', '[whispers] So Tiger looked closer. And closer. And closer. [gasps] Oh!'),
    ('n1', 'narrator', '[amused] Tiger liked to be in the middle. Always.'),
    ('n2', 'narrator', '[playfully] Megh found a beetle! And who was in the middle? Tiger.'),
    ('n3', 'narrator', '[softly] Everybody sat down, to watch the sunset. [playfully] Hop! And who was in the middle? [amused] Tiger.'),
    ('n4', 'narrator', '[playfully] And when Mithu told a story, Tiger told the end of it. [amused] Louder.'),
    ('t1', 'tiger', "[cheerfully] I'm only helping!"),
    ('n5', 'narrator', '[excited] Then one day, Megh and Mithu made up a game, with a shiny bottle cap. Flick! Whirr! Pounce!'),
    ('n7', 'narrator', '[laughing] And they laughed so much that Tiger heard it from the blue drum.'),
    ('t2', 'tiger', '[excited] Let me! Let me! Let me!'),
    ('n8', 'narrator', '[breathless] So Tiger flicked it. And Tiger chased it. And Tiger pounced on it. And Tiger flicked it again.'),
    ('tr', 'tiger', '[bossy] No, no, no. Rule number one. You have to do it like this.'),
    ('n10', 'narrator', '[sad] And somehow, the laughing stopped. Mithu went for a walk. And Megh looked at the clouds.'),
    ('n11', 'narrator', '[softly] And Tiger played all by himself. Flick. Whirr. [sad] And nobody pounced.'),
    ('t3', 'tiger', "[upset] That's a boring game. [small voice] And nobody wants to play with me."),
    ('w0', 'whisker', '[softly] Come and sit with me a minute. [warmly] Look. Up there. Amma is spinning.'),
    ('w1', 'whisker', '[curious] What do you think makes it go round?'),
    ('t4', 'tiger', '[proudly] The sticks! All those sticks!'),
    ('w2', 'whisker', "[playfully] Hmm. And what's in the middle of all those sticks?"),
    ('n13', 'narrator', '[whispers] Tiger looked. And right in the middle of the wheel, there was... [surprised] a hole! With nothing in it. Nothing at all.'),
    ('w3', 'whisker', '[amused] Now. What if somebody big and orange came along, and sat in that hole?'),
    ('t5', 'tiger', '[giggles] It would stop!'),
    ('n14', 'narrator', '[whispers] And Tiger thought about the bottle cap game. And about who had been in the middle of it.'),
    ('t6', 'tiger', '[small voice] Oh. [softly] I was the big orange one.'),
    ('w4', 'whisker', '[warmly] When I was little, I sang all the songs by myself. Very loudly. [chuckles] And everybody remembered that they had to go home.'),
    ('n15', 'narrator', "[playfully] So the next day, Tiger sat up on the wall. [whispers] And he didn't help. Not even a little bit."),
    ('t7', 'tiger', "[whispers] It's very, very hard."),
    ('n17', 'narrator', '[happily] And down below, the laughing came back.'),
    ('m1', 'mithu', '[excited] Tiger! Come and play! You can be the goal!'),
    ('n18', 'narrator', '[playfully] So Tiger sat very, very still. And boing! The bottle cap bounced right off his paw.'),
    ('n19', 'narrator', '[happily] And it was the best game of the whole week.'),
    ('t8', 'tiger', '[curious] Who goes first, when you play? [warmly] I said, after you, Mithu. [giggles] And then it was my turn. And everybody clapped!'),
    ('w5', 'whisker', '[amused] I still sing, you know. [whispers] But now I leave a little gap in the middle. So you can sing, too.'),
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


_art._tail = _tail_kink

# the stock front drum is placed by hand (so full-frame props are not covered by it)
E.foreground = lambda ctx, t: None

# ------------------------------------------------------------------ sounds
_sfx0 = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR, lp, adsr = SC.SR, SC.lp, SC.adsr
    r = self.rng
    if name in ('giggle', 'giggle2'):
        f0 = 760 if name == 'giggle' else 430
        n = 6 if name == 'giggle' else 5
        for k in range(n):
            m = int(0.11 * SR); tm = np.arange(m) / SR
            f = f0 * (1 + 0.10 * math.sin(k * 1.9)) * (1 - 0.03 * k) * (1 + 0.22 * np.exp(-tm * 30))
            ph = 2 * np.pi * np.cumsum(f) / SR
            s = lp(2 * ((ph / 6.283) % 1) - 1, 2400) + 0.25 * lp(r.standard_normal(m), 3000)
            self.add(self.sfx, t + k * 0.15, s * adsr(m, 0.01, 0.05, 0.5, 0.04), 0.05 * (1 - 0.07 * k))
    elif name == 'roll':
        for k in range(11):
            m = int(0.05 * SR); tm = np.arange(m) / SR
            s = np.sin(2 * np.pi * r.uniform(2600, 3600) * tm) * np.exp(-tm * 80) + 0.5 * lp(r.standard_normal(m), 6000) * np.exp(-tm * 90)
            self.add(self.sfx, t + 0.9 * (k / 11) ** 0.8, s, 0.035)
    elif name == 'tink':
        m = int(0.5 * SR); tm = np.arange(m) / SR
        s = sum(np.sin(2 * np.pi * f * tm) * np.exp(-tm * dk) * a for f, dk, a in ((2950, 12, 1.0), (4410, 18, 0.6), (6230, 26, 0.4)))
        self.add(self.sfx, t, s, 0.05)
    elif name.startswith('whirr:'):
        dur = float(name.split(':')[1])
        m = int(dur * SR); tm = np.arange(m) / SR
        s = lp(r.standard_normal(m), 420) * (0.55 + 0.45 * np.sin(2 * np.pi * 2.2 * tm))
        s += 0.12 * np.sin(2 * np.pi * 96 * tm) * (0.6 + 0.4 * np.sin(2 * np.pi * 2.2 * tm))
        env = np.clip(tm / 0.8, 0, 1) * np.clip((dur - tm) / 0.8, 0, 1)
        self.add(self.sfx, t, s * env, 0.16)
    elif name == 'grind':
        m = int(1.6 * SR); tm = np.arange(m) / SR
        f = 150 * np.exp(-tm * 1.4) + 38
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = lp(2 * ((ph / 6.283) % 1) - 1, 700) * np.clip((1.6 - tm) / 0.5, 0, 1) + 0.4 * lp(r.standard_normal(m), 500) * np.exp(-tm * 2)
        self.add(self.sfx, t, s * np.clip(tm / 0.1, 0, 1), 0.09)
    else:
        _sfx0(self, t, name)


SC.Mix.sfx_at = _sfx

# ------------------------------------------------------------------ props
WALLTOP = 1385
WALLBASE = 1650


def bwall(ctx, x=0, y=0, s=1.0, t=0.0):
    """A low brick wall right across the lane; cats sit on its top (y = WALLTOP)."""
    rnd = random.Random(7)
    ctx.rectangle(-200, WALLTOP, 1480, WALLBASE - WALLTOP)
    setc(ctx, '#7a4a3c')
    ctx.fill()
    bh, bw = 38, 96
    row = 0
    yy = WALLTOP + 20
    while yy < WALLBASE:
        off = (row % 2) * bw / 2
        xx = -200 - off
        while xx < 1280:
            c = mix(hexc('#b0604a'), hexc(rnd.choice(['#9c4f3d', '#c07358', '#a85a48', '#8f4a3c'])), rnd.random())
            ctx.rectangle(xx + 3, yy + 3, bw - 6, bh - 6)
            setc(ctx, c)
            ctx.fill()
            xx += bw
        yy += bh
        row += 1
    ctx.rectangle(-200, WALLTOP, 1480, WALLBASE - WALLTOP)
    ctx.set_source(lin_grad(0, WALLTOP, 0, WALLBASE, [(0, (0, 0, 0, 0.0)), (0.7, (0.1, 0.05, 0.1, 0.12)), (1, (0.1, 0.05, 0.1, 0.42))]))
    ctx.fill()
    for mx, mw in ((180, 90), (640, 130), (900, 70)):          # moss
        ellipse(ctx, mx, WALLBASE - 6, mw, 16)
        setc(ctx, (0.3, 0.45, 0.22, 0.55))
        ctx.fill()
    ctx.rectangle(-200, WALLTOP - 8, 1480, 30)                  # coping stones
    fill_stroke(ctx, '#c9b9a4', 4)
    for cx_ in range(-160, 1280, 180):
        ctx.move_to(cx_, WALLTOP - 8)
        ctx.line_to(cx_, WALLTOP + 22)
    setc(ctx, (0.3, 0.25, 0.22, 0.5))
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.rectangle(-200, WALLBASE - 4, 1480, 26)                 # contact shadow
    ctx.set_source(lin_grad(0, WALLBASE - 4, 0, WALLBASE + 22, [(0, (0.1, 0.06, 0.1, 0.4)), (1, (0.1, 0.06, 0.1, 0))]))
    ctx.fill()


G0, G1 = (350, 1735), (830, 1890)          # the gutter: top and bottom of the slope


def gpt(u, lift=0.0):
    return lerp(G0[0], G1[0], u), lerp(G0[1], G1[1], u) - lift


def gutter(ctx, x=0, y=0, s=1.0, t=0.0):
    dx, dy = G1[0] - G0[0], G1[1] - G0[1]
    n = math.hypot(dx, dy)
    nx, ny = -dy / n, dx / n
    a = (G0[0] - dx * 0.16, G0[1] - dy * 0.16)
    b = (G1[0] + dx * 0.5, G1[1] + dy * 0.5)
    for w, col in ((40, '#8d8782'), (27, '#3a3d48')):
        poly(ctx, [(a[0] + nx * w * 0.75, a[1] + ny * w * 0.75), (b[0] + nx * w, b[1] + ny * w), (b[0] - nx * w, b[1] - ny * w),
                   (a[0] - nx * w * 0.75, a[1] - ny * w * 0.75)])
        fill_stroke(ctx, col, 4)
    for k in range(7):                                           # a trickle of water
        u = ((t * 0.22 + k / 7) % 1) * 1.5 - 0.1
        px, py = gpt(u)
        ctx.save()
        ctx.translate(px, py + 8)
        ctx.rotate(math.atan2(dy, dx))
        ellipse(ctx, 0, 0, 26, 3)
        setc(ctx, (0.6, 0.75, 0.92, 0.35))
        ctx.fill()
        ctx.restore()
    for k in range(9):                                           # kerb joints
        u = -0.1 + k * 0.19
        px, py = gpt(u)
        ctx.move_to(px + nx * 28, py + ny * 28)
        ctx.line_to(px + nx * 40, py + ny * 40)
        ctx.move_to(px - nx * 28, py - ny * 28)
        ctx.line_to(px - nx * 39, py - ny * 39)
    setc(ctx, (0.25, 0.22, 0.22, 0.55))
    ctx.set_line_width(3)
    ctx.stroke()


def cap(ctx, x, y, s=1.0, t=0.0, spin=0.0, a=1.0):
    """A red crimped bottle cap, seen a little from above. spin = turns."""
    if a < 0.5:
        return
    ctx.save()
    ctx.translate(x, y)
    ellipse(ctx, 0, 6 * s, 20 * s, 5 * s)
    setc(ctx, (0, 0, 0, 0.25))
    ctx.fill()
    ctx.scale(s, s * 0.72)
    ctx.rotate(spin * 2 * math.pi)
    for k in range(40):
        aa = k * 2 * math.pi / 40
        rr = 21 if k % 2 else 17.5
        (ctx.line_to if k else ctx.move_to)(math.cos(aa) * rr, math.sin(aa) * rr)
    ctx.close_path()
    fill_stroke(ctx, '#d8433b', 3)
    ctx.arc(0, 0, 12.5, 0, 2 * math.pi)
    setc(ctx, '#f6e7c8')
    ctx.fill()
    ctx.move_to(-9, 0)
    ctx.line_to(9, 0)
    ctx.move_to(0, -9)
    ctx.line_to(0, 9)
    setc(ctx, '#d8433b')
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.restore()


def beetle(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in (-1, 0, 1):
        w = math.sin(t * 14 + k * 2) * 3
        ctx.move_to(k * 9, -4)
        ctx.line_to(k * 12 + w, 7)
        ctx.move_to(k * 9, -14)
        ctx.line_to(k * 12 - w, -24)
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    ellipse(ctx, 0, -9, 19, 12)
    fill_stroke(ctx, '#2f8f6a', 3)
    ctx.move_to(-17, -9)
    ctx.line_to(12, -9)
    setc(ctx, LINE)
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.arc(18, -9, 7, 0, 2 * math.pi)
    fill_stroke(ctx, '#20303a', 3)
    ellipse(ctx, -4, -14, 8, 3)
    setc(ctx, (1, 1, 1, 0.5))
    ctx.fill()
    ctx.restore()


def rules(ctx, x, y, s=1.0, t=0.0, a=1.0, n=3.0):
    """Speech bubble with a numbered list of rules; tail points down-left to (x, y)."""
    if a <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.push_group()
    poly(ctx, [(0, 0), (36, -62), (84, -58)])
    fill_stroke(ctx, '#fffaf0', 4)
    w, h = 250, 210
    ctx.new_path()
    r = 34
    x0, y0 = 10, -60 - h
    ctx.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi)
    ctx.arc(x0 + w - r, y0 + r, r, 1.5 * math.pi, 0)
    ctx.arc(x0 + w - r, y0 + h - r, r, 0, 0.5 * math.pi)
    ctx.arc(x0 + r, y0 + h - r, r, 0.5 * math.pi, math.pi)
    ctx.close_path()
    fill_stroke(ctx, '#fffaf0', 4)
    poly(ctx, [(6, -8), (38, -64), (80, -62)])
    setc(ctx, '#fffaf0')
    ctx.fill()
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(40)
    for k in range(3):
        if n < k + 0.5:
            break
        yy = y0 + 62 + k * 56
        ctx.move_to(x0 + 26, yy)
        setc(ctx, '#c8452f')
        ctx.show_text(f'{k + 1}.')
        ctx.move_to(x0 + 74, yy - 12)
        for j in range(8):
            ctx.line_to(x0 + 74 + (j + 1) * (150 - k * 18) / 8, yy - 12 + (5 if j % 2 else -5))
        setc(ctx, '#4a3b33')
        ctx.set_line_width(5)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(min(a, 1.0))
    ctx.restore()


WC = (500, 985)        # wheel centre
WR = 300
NSP = 16


def _wheel(ctx, cx, cy, R, ang, fill=0.0, glow=0.0, hl=0.0, hole='#f2c57a', lw=1.0):
    ctx.save()
    ctx.translate(cx, cy)
    k = R / 300.0
    if glow > 0:
        ctx.set_source(rad_grad(0, 0, 10 * k, 230 * k, [(0, (1, 0.93, 0.7, 0.75 * glow)), (0.4, (1, 0.85, 0.5, 0.25 * glow)), (1, (1, 0.8, 0.4, 0))]))
        ctx.arc(0, 0, 230 * k, 0, 2 * math.pi)
        ctx.fill()
    ctx.rotate(ang)
    for i in range(NSP):                                         # spokes
        a = i * 2 * math.pi / NSP
        ctx.move_to(math.cos(a) * 60 * k, math.sin(a) * 60 * k)
        ctx.line_to(math.cos(a) * (R - 22 * k), math.sin(a) * (R - 22 * k))
        setc(ctx, LINE)
        ctx.set_line_width(19 * k)
        ctx.stroke_preserve()
        setc(ctx, mix(hexc('#c8934e' if i % 2 else '#b67f3c'), hexc('#ffe9a8'), 0.6 * hl))
        ctx.set_line_width(11 * k)
        ctx.stroke()
    ctx.arc(0, 0, R - 17 * k, 0, 2 * math.pi)                    # rim
    setc(ctx, LINE)
    ctx.set_line_width(42 * k)
    ctx.stroke()
    ctx.arc(0, 0, R - 17 * k, 0, 2 * math.pi)
    setc(ctx, '#a66f33')
    ctx.set_line_width(33 * k)
    ctx.stroke()
    ctx.arc(0, 0, R - 9 * k, 0, 2 * math.pi)
    setc(ctx, (1, 0.9, 0.65, 0.35))
    ctx.set_line_width(5 * k)
    ctx.stroke()
    for i in range(4):                                           # painted marks so the turning reads
        a = i * math.pi / 2 + 0.2
        ctx.arc(math.cos(a) * (R - 17 * k), math.sin(a) * (R - 17 * k), 8 * k, 0, 2 * math.pi)
        setc(ctx, '#e9d9b0' if i else '#c8452f')
        ctx.fill()
    ctx.arc(0, 0, 72 * k, 0, 2 * math.pi)                        # hub
    fill_stroke(ctx, '#8a5a2a', 5 * k * lw)
    ctx.arc(0, 0, 56 * k, 0, 2 * math.pi)
    setc(ctx, (1, 0.88, 0.6, 0.3))
    ctx.set_line_width(4 * k)
    ctx.stroke()
    ctx.arc(0, 0, 36 * k, 0, 2 * math.pi)                        # the hole
    fill_stroke(ctx, hole, 5 * k * lw)
    if fill > 0.01:
        ctx.arc(0, 0, 36 * k * min(1.0, fill) ** 0.5, 0, 2 * math.pi)
        fill_stroke(ctx, '#5b3c20', 4 * k)
        if fill > 0.6:
            for j in (-1, 0, 1):
                ctx.move_to(-22 * k, j * 12 * k)
                ctx.curve_to(-8 * k, j * 12 * k - 5 * k, 8 * k, j * 12 * k + 5 * k, 22 * k, j * 12 * k)
            setc(ctx, (0.25, 0.15, 0.08, 0.7))
            ctx.set_line_width(3 * k)
            ctx.stroke()
    ctx.restore()


def charkha(ctx, x=0, y=0, s=1.0, t=0.0, ang=0.0, fill=0.0, glow=0.0, hl=0.0, dusk=0.6, shake=0.0):
    """Full-frame set piece: the window of Amma's house, and inside it her spinning wheel."""
    rnd = random.Random(3)
    ctx.rectangle(-600, -600, 2280, 3400)                        # house wall
    setc(ctx, mix(hexc('#e2b064'), hexc('#b9774a'), 0.5 * dusk))
    ctx.fill()
    for _ in range(26):
        px, py = rnd.uniform(-200, 1280), rnd.uniform(-100, 2100)
        ellipse(ctx, px, py, rnd.uniform(40, 160), rnd.uniform(14, 50))
        setc(ctx, (1, 0.95, 0.8, 0.07) if rnd.random() < 0.5 else (0.4, 0.2, 0.1, 0.07))
        ctx.fill()
    X0, Y0, X1, Y1 = 150, 500, 930, 1500
    ctx.save()
    ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0)
    ctx.clip()
    ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0)                      # the room
    ctx.set_source(lin_grad(0, Y0, 0, Y1, [(0, hexc('#3b2a33')), (0.75, hexc('#5a3b33')), (1, hexc('#3a2620'))]))
    ctx.fill()
    ctx.set_source(rad_grad(790, 640, 10, 520, [(0, (1, 0.85, 0.5, 0.85)), (0.25, (1, 0.7, 0.35, 0.35)), (1, (1, 0.6, 0.3, 0))]))
    ctx.paint()
    ctx.move_to(790, Y0)                                         # hanging lamp
    ctx.line_to(790, 610)
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    poly(ctx, [(760, 610), (820, 610), (838, 652), (742, 652)])
    fill_stroke(ctx, '#c9a03c', 4)
    ellipse(ctx, 790, 656, 30, 9)
    setc(ctx, '#fff3c0')
    ctx.fill()
    ctx.rectangle(X0, 1385, X1 - X0, 140)                        # floor
    setc(ctx, '#6a4630')
    ctx.fill()
    ctx.move_to(X0, 1385)
    ctx.line_to(X1, 1385)
    setc(ctx, (0.15, 0.1, 0.08, 0.6))
    ctx.set_line_width(4)
    ctx.stroke()
    sx = shake * math.sin(t * 43) * 4
    cx, cy = WC[0] + sx, WC[1]
    for px in (cx - 70, cx + 70):                                # stand behind the wheel
        poly(ctx, [(cx - 12 if px < cx else cx + 12, cy - 10), (cx + (-34 if px < cx else 34), cy - 10), (px + (-40 if px < cx else 40), 1400),
                   (px + (-12 if px < cx else 12), 1400)])
        fill_stroke(ctx, '#6b4426', 4)
    ctx.rectangle(215, 1392, 640, 34)
    fill_stroke(ctx, '#7b4f2b', 4)
    ctx.rectangle(835, 1150, 22, 245)                            # spindle post
    fill_stroke(ctx, '#6b4426', 4)
    for yy in (cy - WR + 14, cy + WR - 14):                      # drive string
        ctx.move_to(cx + 30, yy)
        ctx.line_to(846, 1172)
    setc(ctx, (0.96, 0.92, 0.82, 0.9))
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.move_to(826, 1172)                                       # spindle with yarn
    ctx.line_to(905, 1172)
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()
    ellipse(ctx, 884, 1172, 15, 24)
    fill_stroke(ctx, '#f4efe2', 3)
    ellipse(ctx, 300, 1372, 74, 30)                              # a basket of cotton
    fill_stroke(ctx, '#a67b45', 4)
    for k in range(5):
        ctx.arc(256 + k * 22, 1352 - (k % 2) * 10, 22, 0, 2 * math.pi)
        fill_stroke(ctx, '#fbf7ee', 3)
    _wheel(ctx, cx, cy, WR, ang, fill=fill, glow=glow, hl=hl)
    ctx.restore()
    ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0)                      # window frame
    setc(ctx, LINE)
    ctx.set_line_width(36)
    ctx.stroke()
    ctx.rectangle(X0, Y0, X1 - X0, Y1 - Y0)
    setc(ctx, '#7a4a28')
    ctx.set_line_width(26)
    ctx.stroke()
    for side in (-1, 1):                                         # open shutters
        xa = X0 - 18 if side < 0 else X1 + 18
        xb = xa + side * 122
        poly(ctx, [(xa, Y0 - 14), (xb, Y0 + 14), (xb, Y1 - 6), (xa, Y1 + 14)])
        fill_stroke(ctx, '#2f8a86', 5)
        for k in range(9):
            yy = Y0 + 70 + k * 104
            ctx.move_to(xa + side * 14, yy)
            ctx.line_to(xb - side * 14, yy + 6)
        setc(ctx, (0.08, 0.3, 0.3, 0.6))
        ctx.set_line_width(5)
        ctx.stroke()
    ctx.rectangle(X0 - 60, Y1 + 14, X1 - X0 + 120, 44)           # sill
    fill_stroke(ctx, '#c9b9a4', 5)
    ctx.rectangle(X0 - 60, Y1 + 58, X1 - X0 + 120, 26)
    ctx.set_source(lin_grad(0, Y1 + 58, 0, Y1 + 84, [(0, (0.15, 0.08, 0.05, 0.4)), (1, (0.15, 0.08, 0.05, 0))]))
    ctx.fill()


BL = [(-118, 8, 82), (-52, -56, 92), (48, -56, 96), (122, 8, 80), (56, 62, 90), (-48, 60, 86), (0, 0, 120)]


def think(ctx, x, y, s=1.0, t=0.0, a=1.0, flip=1, full=1.0):
    """Thought bubble from (x, y): a wheel that cannot turn, because Tiger's own face sits where the hole should be."""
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
    for dx, dy, r in BL:
        ctx.new_sub_path()
        ctx.arc(cx + dx, cy + dy, r + 4, 0, 2 * math.pi)
    setc(ctx, LINE)
    ctx.fill()
    for dx, dy, r in BL:
        ctx.new_sub_path()
        ctx.arc(cx + dx, cy + dy, r, 0, 2 * math.pi)
    setc(ctx, '#fffaf0')
    ctx.fill()
    ctx.translate(cx, cy)
    ctx.scale(flip, 1)
    ang = 0.05 * math.sin(t * 9) * full + (1 - full) * t * 1.2
    _wheel(ctx, 0, 0, 132, ang, hole='#fffaf0', lw=2.0)
    if full > 0.02:
        draw_head(ctx, TIGER, 0, 6, 0.36 * smooth(full) ** 0.5, eye_open=1.0, look=(0.0, 0.2), smile=0.7, mood='alert')
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(min(a, 1.0))
    ctx.restore()


PROPS.update(bwall=bwall, gutter=gutter, cap=cap, beetle=beetle, rules=rules, charkha=charkha, think=think)


# ------------------------------------------------------------------ an actor driven by a function
class X:
    """fn(tl, d) -> dict(x, y, pose='sit'|'curl'|'walk'|'run', face=1, phase=..., plus any look options)."""

    def __init__(self, char, fn, scale=0.8, **kw):
        self.char, self.fn, self.scale, self.kw = char, fn, scale, kw

    def draw(self, ctx, tl, tg, d, ep):
        st = dict(self.fn(tl, d))
        x, y, pose = st.pop('x'), st.pop('y'), st.pop('pose', 'sit')
        face, phase = st.pop('face', 1), st.pop('phase', None)
        kw = dict(self.kw)
        kw.update(st)
        if pose in ('walk', 'run'):
            kw = {k: V(v, tl, d) for k, v in kw.items()}
            s = self.scale * CAST[self.char]['size']
            run = 1 if pose == 'run' else 0
            cat_walk(ctx, CAST[self.char]['pal'], x, y, s, tg, phase=tg * (16 if run else 7) if phase is None else phase, run=run,
                     face=face, mouth=ep.mouth(self.char, tg), eye_open=kw.get('eye', 1.0) * blink(tg, 0.3),
                     tail_up=kw.get('tail_up', 1.0), head_down=kw.get('head_down', 0.0))
        else:
            Actor(self.char, pose, at=(x, y), scale=self.scale, **kw).draw(ctx, tl, tg, d, ep)


def hop(tl, t0, dur, h):
    k = (tl - t0) / dur
    return h * math.sin(math.pi * k) if 0 < k < 1 else 0.0


def pulse(tl, t0, dur):
    k = (tl - t0) / dur
    return math.sin(math.pi * k) if 0 < k < 1 else 0.0


_LT = {}


def L0(shot, lid, k=0.0):
    """Local time in a shot at which a line starts (k=0) .. ends (k=1). Only valid once the episode is built."""
    if (shot, lid) not in _LT:
        s = next(x for x in EP.shots if x.name == shot)
        _LT[(shot, lid)] = (EP.L[lid]['at'] - s.start, EP.L[lid]['dur'])
    a, dur = _LT[(shot, lid)]
    return a + k * dur


# ------------------------------------------------------------------ staging
CAT = 0.96
BASE = dict(props=False, puddle_on=False, wet=0.3)
WALL = ('bwall', 0, 0, 1.0)
GUT = ('gutter', 0, 0, 1.0)
DRUM = ('drum', 120, 1720, 1.05)
AFT = (1.05, 1.0, 0.92)          # afternoon warmth
GOLD = (1.08, 0.98, 0.84)
T_DRUM = (120, 1508)             # Tiger on top of the blue drum
MEGH_AT = (262, 1752)            # top of the slope
MITHU_AT = (952, 1905)           # bottom of the slope
babble = lambda tl, d: 0.25 + 0.6 * abs(math.sin(tl * 9.0)) * (0.5 + 0.5 * math.sin(tl * 2.3 + 1) ** 2)
wave = lambda tl, d: 0.5 + 0.5 * math.sin(tl * 5.0)
PER = 3.3                        # one round of the bottle cap game


def ph(tl, t0=0.4):
    return ((tl - t0) / PER) % 1.0 if tl >= t0 else 0.0


def cap_state(tl, t0=0.4):
    """Megh flicks, the cap spins down, Mithu pounces, then bats it back up the slope."""
    p = ph(tl, t0)
    if p < 0.1:
        return 0.0, 0.0
    if p < 0.48:
        return ((p - 0.1) / 0.38) ** 1.6, 0.0
    if p < 0.64:
        return 1.0, 0.0
    if p < 0.94:
        k = (p - 0.64) / 0.3
        return 1 - k, math.sin(k * math.pi) * 150
    return 0.0, 0.0


def CAP(state=cap_state, **k):
    def xy(tl, d):
        u, lift = state(tl)
        return gpt(u, lift + 10)
    return ('cap', lambda tl, d: xy(tl, d)[0], lambda tl, d: xy(tl, d)[1], 1.25,
            dict(spin=lambda tl, d: state(tl)[0] * 3.2 + state(tl)[1] * 0.01, **k))


def megh_play(t0=0.4, **k):
    k.setdefault('smile', 0.9)
    return Actor('megh', 'sit', at=MEGH_AT, scale=CAT, look=lambda tl, d: (0.8, 0.5), tail=0.6,
                 paw_raise=lambda tl, d: pulse(ph(tl, t0), 0.0, 0.16), **k)


def mithu_play(t0=0.4, **k):
    def fn(tl, d):
        p = ph(tl, t0)
        dx = -112 * (smooth((p - 0.38) / 0.1) - smooth((p - 0.68) / 0.1))
        h = hop(p, 0.38, 0.1, 95) + hop(p, 0.68, 0.1, 60) + hop(p, 0.52, 0.06, 26) + hop(p, 0.58, 0.06, 26)
        return dict(x=MITHU_AT[0] + dx, y=MITHU_AT[1] - h, look=(-0.7, 0.5 if p < 0.6 else -0.2))
    k.setdefault('smile', 1.0)
    return X('mithu', fn, CAT, tail=0.8, **k)


def game_sfx(n, t0=0.4, laugh=True):
    out = []
    for i in range(n):
        b = t0 + i * PER
        out += [(b + 0.02 * PER, 'tink'), (b + 0.12 * PER, 'roll'), (b + 0.47 * PER, 'thud')]
        if laugh:
            out += [(b + 0.55 * PER, 'giggle'), (b + 0.7 * PER, 'giggle2')]
    return out


GAMECAM = (600, 1600, 1.32)

# 0 cold open: the wheel in Amma's window
def WHEEL(**k):
    k.setdefault('ang', spin(0.9))
    return [('charkha', 0, 0, 1.0, k)]


spin = lambda w, a0=0.0: (lambda tl, d: a0 + tl * w)
WIN = dict(set='alley', tod='dusk', **BASE, rays=0.0)
EP.shot('cold1', lines=['co1'], pre=0.6, post=0.4, music='calm', tint=GOLD, **WIN, cam=move((540, 1010, 1.0), (560, 950, 1.5)), props_front=WHEEL())
EP.shot('cold2', lines=['co2'], pre=0.2, post=0.3, tod='dusk', **BASE, rays=0.12, cam=close('tiger', (700, 1890), 1.9, 2.1, scale=CAT), props_back=[WALL],
        actors=[Actor('tiger', 'sit', at=(700, 1890), scale=CAT, look=(0.3, -0.8), eye=1.1, brows=-0.4, tail=0.7, tilt=0.08)])
EP.shot('cliffhanger', lines=['co3'], pre=0.3, post=0.9, music='tension', tint=GOLD, **WIN, cam=move((560, 950, 1.5), (WC[0], WC[1], 2.6)), props_front=WHEEL(ang=spin(0.9, 5.0)))
intro_slot(EP, tod='sunset', **BASE, props_back=[WALL, GUT])

# 1 title: sunset, the wall across the lane, three cats on it (Tiger in the middle, of course)
EP.shot('title', dur=4.4, tod='sunset', music='intro', **BASE, rays=0.12, cam=move((540, 840, 1.0), (540, 960, 1.0)),
        props_back=[WALL, GUT], props_front=[DRUM],
        actors=[Actor('megh', 'sit', at=(360, WALLTOP), scale=CAT, look=(0.3, -0.5), tilt=-0.1),
                Actor('mithu', 'sit', at=(720, WALLTOP), scale=CAT, look=(-0.3, -0.5), tilt=0.1),
                Actor('tiger', 'sit', at=(540, WALLTOP), scale=CAT * 1.08, look=(0, -0.4), smile=0.9, tail=0.8)])

# 2 always in the middle: the beetle
def t_beetle(tl, d):
    k = min(max((tl - 2.3) / 1.2, 0), 1)
    if k < 1:
        return dict(x=lerp(60, 520, k), y=1880, pose='run', face=1)
    return dict(x=520, y=1880, look=(0.2, 0.8), smile=0.9, tail=0.8)


EP.shot('beetle', lines=['n1', 'n2'], pre=0.5, gap=0.2, post=0.5, tint=AFT, music='playful', **BASE, rays=0.12,
        cam=move((560, 1680, 1.5), (560, 1700, 1.7)), sfx=[(2.3, 'footsteps')],
        props_back=[WALL, ('beetle', lambda tl, d: 470 + tl * 9, 1890, 1.5)],
        actors=[Actor('megh', 'sit', at=(700, 1870), scale=CAT, look=lambda tl, d: (-0.8, 0.8) if tl < 3.3 else (-0.7, 0.0),
                      smile=ease(0.8, -0.2, 3.2, 4.0), brows=ease(0.0, -0.5, 3.2, 4.0), tail=0.5),
                X('tiger', t_beetle, CAT)])

# 3 the sunset wall
def t_wall(tl, d):
    k = min(max((tl - 1.2) / 0.7, 0), 1)
    return dict(x=540, y=lerp(1800, WALLTOP, smooth(k)) - math.sin(k * math.pi) * 150, look=(0, -0.4), smile=0.9, tail=0.8)


EP.shot('sunset', lines=['n3'], pre=0.4, post=0.5, tod='sunset', **BASE, rays=0.12, fade=True,
        cam=move((540, 1240, 1.45), (540, 1200, 1.6)), sfx=[(1.2, 'whoosh'), (1.95, 'thud')],
        props_back=[WALL],
        actors=[Actor('megh', 'sit', at=(470, WALLTOP), to=(345, WALLTOP), move=(1.7, 2.3), scale=CAT, face=1, look=lambda tl, d: (0.2, -0.5) if tl < 1.8 else (0.8, 0.0),
                      brows=ease(0, -0.5, 1.8, 2.4), tilt=ease(0, -0.14, 1.8, 2.4)),
                Actor('mithu', 'sit', at=(610, WALLTOP), to=(735, WALLTOP), move=(1.7, 2.3), scale=CAT, face=1, look=lambda tl, d: (-0.2, -0.5) if tl < 1.8 else (-0.8, 0.0),
                      brows=ease(0, -0.5, 1.8, 2.4), tilt=ease(0, 0.14, 1.8, 2.4)),
                X('tiger', t_wall, CAT * 1.08)])

# 4 Mithu's story, finished for her
EP.shot('story', lines=['n4', 't1'], pre=0.4, gap=0.3, post=0.5, tint=AFT, **BASE, rays=0.12, fade=True,
        cam=move((560, 1690, 1.45), (560, 1680, 1.6)), sfx=[(2.2, 'whoosh')],
        props_back=[WALL],
        actors=[Actor('kaalu', 'sit', at=(795, 1875), scale=CAT * 0.92, look=lambda tl, d: (-0.8, 0.0) if tl < 2.6 else (-0.5, -0.1), eye=ease(1.0, 0.5, 2.6, 4.5)),
                Actor('mithu', 'sit', at=(335, 1880), scale=CAT, look=lambda tl, d: (0.8, -0.1) if tl < 2.6 else (0.7, 0.3),
                      mouth=lambda tl, d: babble(tl, d) * (1 - smooth((tl - 2.5) / 0.3)), talk=False,
                      paw_raise=lambda tl, d: wave(tl, d) * 0.7 * (1 - smooth((tl - 2.5) / 0.4)),
                      smile=ease(0.8, -0.3, 2.5, 3.2), brows=ease(0, -0.6, 2.5, 3.2)),
                Actor('tiger', 'sit', at=(-120, 1885), to=(560, 1885), move=(2.0, 2.7), scale=CAT * 1.05,
                      look=lambda tl, d: (0.7, -0.1) if tl < L0('story', 't1') - 0.3 else (0.0, 0.0),
                      mouth=lambda tl, d: babble(tl * 1.3, d) if 2.7 < tl < L0('story', 't1') - 0.4 else 0.0,
                      paw_raise=lambda tl, d: wave(tl * 1.4, d) if tl > 2.7 else 0.0, smile=0.9, tail=0.9)])

# 5 the bottle cap game
EP.shot('game', lines=['n5'], pre=0.5, post=1.6, tint=AFT, **BASE, rays=0.12, fade=True,
        cam=move((600, 1560, 1.22), GAMECAM), sfx=game_sfx(4),
        props_back=[WALL, GUT], props_front=[CAP()],
        actors=[megh_play(), mithu_play()])

# 6 heard from the drum
EP.shot('hears', lines=['n7', 't2'], pre=0.3, gap=0.3, post=0.2, tint=AFT, **BASE, rays=0.12,
        cam=move((330, 1500, 1.75), (350, 1500, 1.9)), sfx=[(0.3, 'giggle'), (0.8, 'giggle2'), (2.2, 'giggle')],
        props_back=[WALL], props_front=[DRUM],
        actors=[Actor('tiger', 'sit', at=T_DRUM, scale=CAT, look=lambda tl, d: (0.8, 0.3), mood='alert', eye=1.1,
                      brows=-0.3, tail=lambda tl, d: 0.5 + 0.4 * math.sin(tl * 6),
                      head_dy=lambda tl, d: -6 * smooth((tl - 0.6) / 0.3), smile=ease(0.2, 1.0, 1.5, 2.5),
                      paw_raise=lambda tl, d: 0.8 * smooth((tl - L0('hears', 't2')) / 0.3))])

# 7 Tiger takes over the whole game
def t_take(tl, d):
    p = ph(tl, 0.3)
    if p < 0.1:
        x, y = gpt(-0.02)
        return dict(x=x - 20, y=y + 42, look=(0.6, 0.6), paw_raise=pulse(p, 0.0, 0.1), smile=1.0)
    if p < 0.46:
        x, y = gpt(((p - 0.1) / 0.36) ** 1.5 * 0.9)
        return dict(x=x - 40, y=y + 46, pose='run', face=1)
    if p < 0.64:
        x, y = gpt(0.97)
        return dict(x=x - 10, y=y + 34 - hop(p, 0.46, 0.09, 80) - hop(p, 0.56, 0.07, 30), look=(0, 0.7), smile=1.0)
    if p < 0.94:
        x, y = gpt(0.97 - (p - 0.64) / 0.3 * 0.99)
        return dict(x=x - 20, y=y + 44, pose='run', face=-1)
    x, y = gpt(-0.02)
    return dict(x=x - 20, y=y + 42, look=(0.6, 0.6), smile=1.0)


def cap_take(tl):
    p = ph(tl, 0.3)
    if p < 0.08:
        return 0.0, 0.0
    if p < 0.46:
        return ((p - 0.08) / 0.38) ** 1.5 * 0.97, 0.0
    if p < 0.64:
        return 0.97, 0.0
    if p < 0.94:
        k = (p - 0.64) / 0.3
        return 0.97 * (1 - k), 70 + 10 * math.sin(k * 20)
    return 0.0, 0.0


EP.shot('takeover', lines=['n8'], pre=0.3, post=0.9, tint=AFT, **BASE, rays=0.12,
        cam=move(GAMECAM, (600, 1600, 1.3)), sfx=game_sfx(3, 0.3, laugh=False) + [(0.1, 'footsteps'), (1.6, 'footsteps'), (3.6, 'footsteps'), (5.0, 'footsteps')],
        props_back=[WALL, GUT], props_front=[CAP(cap_take)],
        actors=[Actor('megh', 'sit', at=(275, 1680), scale=CAT, look=lambda tl, d: (0.7, 0.5), smile=ease(0.5, -0.3, 1.0, 4.0), brows=ease(0, -0.5, 1.0, 4.0),
                      eye=ease(1.0, 0.6, 2.0, 5.0)),
                Actor('mithu', 'sit', at=(950, 1790), scale=CAT, look=lambda tl, d: (-0.7, 0.5), smile=ease(0.6, -0.4, 1.0, 4.0),
                      brows=ease(0, -0.6, 1.0, 4.0), tail=0.2),
                X('tiger', t_take, CAT)])

# 8 the rules, explained properly
EP.shot('rules', lines=['tr'], pre=0.3, post=0.6, tint=AFT, **BASE, rays=0.12,
        cam=move((560, 1600, 1.55), (560, 1590, 1.68)), sfx=[(0.6, 'tap')],
        props_back=[WALL, GUT],
        props_front=[('rules', 640, 1610, 1.0, dict(a=ease(0, 1, 0.3, 0.7), n=lambda tl, d: 1 + (tl - 0.7) / 1.1)),
                     ('cap', 520, 1895, 1.25)],
        actors=[Actor('megh', 'sit', at=(335, 1765), scale=CAT, look=(0.7, 0.1), eye=ease(0.7, 0.3, 0.5, 3.5), brows=0.3, smile=-0.4, blink=False),
                Actor('mithu', 'sit', at=(800, 1865), scale=CAT, look=lambda tl, d: (-0.7, -0.1) if tl < 2.6 else (0.6, 0.5), brows=-0.6, smile=-0.5, tail=0.1,
                      head_dy=ease(0, 12, 1.5, 3.5)),
                Actor('tiger', 'sit', at=(560, 1870), scale=CAT * 1.05, look=lambda tl, d: (0.7 * math.sin(tl * 1.6), -0.1),
                      paw_raise=wave, smile=0.8, tail=0.9)])

# 9 the laughing stops
EP.shot('stopped', lines=['n10'], pre=0.5, post=0.6, tod='dusk', tint=(1.0, 0.98, 0.98), music='sad', **BASE, rays=0.12, fade=True,
        cam=move((600, 1590, 1.3), (600, 1560, 1.22)), sfx=[(3.0, 'footsteps')],
        props_back=[WALL, GUT], props_front=[('cap', 590, 1898, 1.25)],
        actors=[Actor('megh', 'curl', at=(270, 1770), scale=CAT, eye=0.6, look=(0.2, -0.9), head_lift=0.5),
                X('mithu', lambda tl, d: (dict(x=930, y=1880, look=(-0.6, 0.4), brows=-0.5, smile=-0.4) if tl < L0('stopped', 'n10', 0.3)
                                           else dict(x=930 + 62 * (tl - L0('stopped', 'n10', 0.3)), y=1880, pose='walk', face=1, tail_up=0.3, head_down=0.3)), CAT),
                Actor('tiger', 'sit', at=(520, 1880), scale=CAT, tail=0.3,
                      look=lambda tl, d: (0.8, 0.0) if tl < L0('stopped', 'n10', 0.62) else (-0.8, -0.1),
                      smile=ease(0.6, -0.2, 1.0, 3.0), brows=ease(0, -0.5, 1.5, 4.0))])

# 10 alone, and not much fun
def cap_alone(tl):
    k = min(max((tl - 1.3) / 2.2, 0), 1)
    return 0.26 + 0.7 * (1 - (1 - k) ** 2), 0.0


EP.shot('alone', lines=['n11'], pre=0.4, post=1.0, tod='dusk', **BASE, rays=0.12,
        cam=move((600, 1560, 1.22), (600, 1520, 1.12)), sfx=[(1.2, 'tink'), (1.4, 'roll')],
        props_back=[WALL, GUT], props_front=[CAP(cap_alone)],
        actors=[Actor('megh', 'curl', at=(270, 1770), scale=CAT, eye=0.6, look=(0.2, -0.9), head_lift=0.5),
                Actor('tiger', 'sit', at=(430, 1850), scale=CAT, tail=0.1, paw_raise=lambda tl, d: pulse(tl, 0.9, 0.6),
                      look=lambda tl, d: (0.7, 0.6) if tl < 3.6 else (0.0, 0.8), smile=ease(0.2, -0.5, 2.0, 4.0), brows=ease(-0.2, -0.7, 2.0, 4.0),
                      head_dy=ease(0, 14, 3.4, 4.6))])

# 11 "Games are boring today."
WH = (380, 1880)
TG = (700, 1890)
TALK = dict(tod='dusk', **BASE, rays=0.12)
TWOCAM = (540, 1640, 1.6)


def W_(**k):
    k.setdefault('look', (0.7, 0.2))
    k.setdefault('eye', 0.75)
    return Actor('whisker', 'sit', at=WH, scale=CAT * 0.95, **k)


def T_(**k):
    k.setdefault('look', (-0.7, -0.3))
    return Actor('tiger', 'sit', at=TG, scale=CAT, **k)


EP.shot('boring', lines=['t3'], pre=0.5, post=0.5, fade=True, **TALK,
        cam=move(TWOCAM, (560, 1640, 1.75)), props_back=[WALL], props_front=[DRUM],
        actors=[W_(), T_(brows=-0.7, smile=-0.5, tail=0.1, head_dy=8, look=lambda tl, d: (0.0, 0.7) if tl < 2.0 else (-0.7, -0.3))])

# 12 Whisker nods at Amma's window
EP.shot('nod', lines=['w0'], pre=0.3, post=0.4, **TALK,
        cam=move((560, 1640, 1.75), (540, 1600, 1.6)), props_back=[WALL], props_front=[DRUM],
        actors=[W_(look=ease((0.7, 0.2), (0.7, -0.7), 0.5, 1.2) if False else (lambda tl, d: (0.7, lerp(0.2, -0.8, smooth((tl - L0('nod', 'w0', 0.45)) / 0.6)))),
                   head_dy=lambda tl, d: 10 * pulse(tl, L0('nod', 'w0', 0.45), 0.7), tilt=0.06),
                T_(brows=-0.3, tail=0.3, look=lambda tl, d: (-0.7, -0.3) if tl < L0('nod', 'w0', 0.6) else (0.5, -0.8))])

# 13 "What makes a wheel turn?"
EP.shot('window', lines=['w1'], pre=0.8, post=0.5, music='wise', tint=GOLD, **WIN,
        cam=move((540, 1010, 1.0), (530, 1000, 1.18)), sfx=[(0.1, 'whirr:5')], props_front=WHEEL())

# 14 "The spokes."
EP.shot('spokes', lines=['t4'], pre=0.4, post=0.5, tint=GOLD, **WIN,
        cam=move((600, 900, 1.9), (640, 880, 2.1)), sfx=[(0.0, 'whirr:3')],
        props_front=WHEEL(ang=spin(0.9, 1.0), hl=lambda tl, d: 0.4 + 0.6 * smooth((tl - 0.4) / 0.5)))

# 15 "And where do the spokes meet?"
EP.shot('meet', lines=['w2'], pre=0.5, post=0.6, **TALK,
        cam=move((WH[0] + 20, 1640, 2.3), (WH[0] + 20, 1630, 2.6)), props_back=[WALL], props_front=[DRUM],
        actors=[W_(look=(0.7, -0.5), smile=0.4, eye=0.8)])

# 16 the hole in the very middle
EP.shot('hole', lines=['n13'], pre=0.5, post=0.9, music='discovery', tint=GOLD, **WIN,
        cam=move((530, 1000, 1.25), (WC[0], WC[1], 3.3), 0.3, 5.2), sfx=[(0.0, 'whirr:7'), (4.4, 'bell')],
        props_front=WHEEL(ang=spin(0.9, 2.0), glow=lambda tl, d: smooth((tl - L0('hole', 'n13', 0.5)) / 1.2)))

# 17 "If that hole were filled in, the wheel would not go round."
def ang_stop(tl, d):
    t0 = L0('filled', 'w3', 0.95)
    if tl < t0:
        return 3.0 + tl * 0.9
    k = min((tl - t0) / 1.6, 1.0)
    return 3.0 + t0 * 0.9 + 0.9 * 1.6 * (k - k * k / 2)


EP.shot('filled', lines=['w3', 't5'], pre=0.5, gap=0.9, post=1.0, tint=(0.95, 0.93, 0.98), **WIN,
        cam=move((WC[0], WC[1], 1.7), (WC[0], WC[1], 1.5)),
        sfx=[(0.0, 'whirr:2'), (2.0, 'grind'), (3.6, 'thud')],
        props_front=WHEEL(ang=ang_stop, fill=lambda tl, d: 1.15 * smooth((tl - L0('filled', 'w3', 0.75)) / 1.0),
                          shake=lambda tl, d: pulse(tl, L0('filled', 'w3', 0.95), 1.9)))

# 19 who had been in the middle of it
EP.shot('thinks', lines=['n14', 't6'], pre=0.5, gap=0.5, post=0.6, music='sad', **TALK,
        cam=move((560, 1470, 1.4), (560, 1450, 1.5)), props_back=[WALL], props_front=[
            DRUM, ('think', TG[0] - 20, TG[1] - 250, 1.15, dict(flip=-1, a=ease(0, 1, 0.3, 1.0), full=lambda tl, d: smooth((tl - L0('thinks', 'n14', 0.5)) / 0.7)))],
        actors=[W_(eye=0.5, smile=0.4), T_(look=lambda tl, d: (0.3, -0.8) if tl < L0('thinks', 'n14', 0.95) else (0.0, 0.6), brows=ease(-0.2, -0.8, 3.0, 5.0),
                                           smile=ease(0, -0.7, 3, 5), tail=0.2, eye=1.05)])
EP.shot('songs', lines=['w4'], pre=0.3, post=0.8, music='playful', **TALK, cam=move(TWOCAM, (540, 1640, 1.75)), props_back=[WALL], props_front=[DRUM],
        actors=[W_(smile=0.9, tilt=giggle(0.04, 5)), T_(brows=ease(-0.7, -0.2, 3, 5), smile=ease(-0.4, 1.0, 4, 6), tail=0.5)])

# 20 the next day: Tiger on the wall above, simply watching
T_WALL = (640, WALLTOP - 4)


def t_up(**k):
    k.setdefault('look', lambda tl, d: (0.3 * math.sin(tl * 1.9), 0.8))
    k.setdefault('head_lift', 0.5)
    return Actor('tiger', 'curl', at=T_WALL, scale=CAT * 1.05, eye=0.95, **k)


EP.shot('nextday', lines=['n15'], pre=0.9, post=0.5, tod='morning', fade=True, **BASE, rays=0.12,
        cam=move((600, 1480, 1.16), (600, 1540, 1.26)), sfx=game_sfx(3, 0.4, laugh=False),
        props_back=[WALL, GUT], props_front=[CAP()],
        actors=[t_up(smile=0.3), megh_play(smile=0.5), mithu_play(smile=0.6)])

# 21 not helping, not explaining, just not being there
EP.shot('notbeing', lines=['t7'], pre=0.4, post=0.7, tod='morning', **BASE, rays=0.12,
        cam=move((T_WALL[0] - 40, WALLTOP - 70, 2.2), (T_WALL[0] - 50, WALLTOP - 80, 2.6)),
        props_back=[WALL],
        actors=[t_up(smile=-0.3, brows=-0.7, look=lambda tl, d: (0.25 * math.sin(tl * 3), 0.8) if tl < 0.4 else EYES)])

# 22 the laughter comes back
EP.shot('laughter', lines=['n17'], pre=0.3, post=1.1, tod='morning', **BASE, rays=0.12,
        cam=move((600, 1540, 1.26), GAMECAM), sfx=game_sfx(2, 0.2),
        props_back=[WALL, GUT], props_front=[CAP(lambda tl: cap_state(tl, 0.2))],
        actors=[t_up(smile=0.9), megh_play(0.2), mithu_play(0.2)])

# 23 "Tiger! Come play! You can be the goal!"
EP.shot('invite', lines=['m1'], pre=0.4, post=0.6, tod='morning', **BASE, rays=0.12,
        cam=move((715, 1620, 1.45), (735, 1590, 1.55)),
        props_back=[WALL, GUT], props_front=[('cap', G1[0], G1[1] - 10, 1.25)],
        actors=[t_up(look=(0.8, 0.8), smile=ease(0.5, 1.0, 1.0, 2.5), head_lift=ease(0.5, 0.9, 0.5, 1.2)),
                Actor('mithu', 'sit', at=(MITHU_AT[0] - 40, MITHU_AT[1]), scale=CAT, look=(-0.5, -0.9), smile=1.0, tail=0.9,
                      paw_raise=lambda tl, d: 0.6 + 0.4 * math.sin(tl * 7))])

# 24 Tiger is the goal
GOAL = (G1[0] + 30, G1[1] + 36)
PG = 3.0


def cap_goal(tl):
    p = ((tl - 0.5) / PG) % 1.0 if tl >= 0.5 else 0.0
    if p < 0.1:
        return 0.0, 0.0
    if p < 0.5:
        return ((p - 0.1) / 0.4) ** 1.6 * 0.9, 0.0
    if p < 0.8:
        k = (p - 0.5) / 0.3
        return 0.9 - 0.9 * k, math.sin(k * math.pi) * 190
    return 0.0, 0.0


def pg(tl):
    return ((tl - 0.5) / PG) % 1.0 if tl >= 0.5 else 0.0


def goal_sfx(n):
    out = []
    for i in range(n):
        b = 0.5 + i * PG
        out += [(b + 0.02 * PG, 'tink'), (b + 0.12 * PG, 'roll'), (b + 0.5 * PG, 'tink'), (b + 0.56 * PG, 'giggle'), (b + 0.7 * PG, 'giggle2')]
    return out


EP.shot('goal', lines=['n18', 'n19'], pre=0.5, gap=0.6, post=0.8, tod='morning', tint=(1.04, 1.0, 0.94), **BASE, rays=0.12, fade=True,
        cam=move(GAMECAM, (600, 1560, 1.2)), sfx=goal_sfx(4),
        props_back=[WALL, GUT], props_front=[CAP(cap_goal)],
        actors=[Actor('megh', 'sit', at=MEGH_AT, scale=CAT, look=(0.8, 0.4), smile=1.0, tail=0.7,
                      paw_raise=lambda tl, d: pulse(pg(tl), 0.0, 0.16)),
                X('mithu', lambda tl, d: dict(x=560, y=1730 - hop(pg(tl), 0.5, 0.14, 70) - hop(pg(tl), 0.66, 0.1, 40),
                                              look=(0.5 - 1.0 * (pg(tl) > 0.6), 0.5)), CAT, smile=1.0, tail=0.9),
                Actor('tiger', 'sit', at=GOAL, scale=CAT * 1.05, look=(-0.5, 0.2), smile=ease(0.6, 1.0, 0.5, 3.0), tail=0.15,
                      paw_raise=lambda tl, d: 0.55 * pulse(pg(tl), 0.46, 0.14), eye=1.0)])

# 25 Tiger, to the children
EP.shot('after_you', lines=['t8'], pre=0.5, post=4.2, tod='morning', tint=(1.04, 1.0, 0.94), music='home', **BASE, rays=0.12,
        cam=move((790, 1720, 1.75), (740, 1680, 1.5)), props_back=[WALL, GUT],
        actors=[Actor('mithu', 'sit', at=(560, 1730), scale=CAT, look=(0.7, 0.3), smile=1.0, tail=0.9),
                Actor('tiger', 'sit', at=GOAL, scale=CAT * 1.05, look=EYES, smile=1.0, brows=-0.2, tail=0.4)])
story_end(EP, 't8')
# 26 the closing card, over the turning wheel
EP.shot('end', lines=['w5'], pre=1.0, post=3.5, tint=GOLD, music='wise', **WIN, cam=move((540, 1000, 1.0), (535, 995, 1.1)),
        props_front=WHEEL(ang=spin(0.7), glow=0.8))
soften(EP, 'takeover', 'rules', 'alone', 'thinks', 'invite', 'cold2')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('sunset', 'rules', 'songs', 'laughter'), hold={'after_you': 2.2, 'end': 1.8})
