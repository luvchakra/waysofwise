"""Episode 32: A Hundred Tricks and One Big Dog (was: With Little, You Find It) (simplicity). Remade 2026-12-22 like
season 2: Tiger wants to be as clever as Kesar, and Kesar tells why he learned so many tricks. Voices: ElevenLabs.
Everything episode-specific lives in this file, so shared framework code is untouched:
  - Kesar (the ginger tom from episode 18, same palette) with his own voice
  - Tiger's kinked tail (from story 15 onward), done by wrapping art._tail for Tiger's palette only
  - a stranger yellow dog, side view (run cycle, bark, rearing up at a wall, fur tuft in teeth)
  - a flat-on 'wallside' set (ground, crate stack, windowsill, wall top) hooked in through engine.draw_set
  - paper 'tags' (trick names popping up / swirling), fur fluff, Path actor with leaps
  - sounds: bark, bark2, far_bark, snap
"""
import math, random
import numpy as np
import cairo
import whisker.engine as E
import whisker.art as A
from whisker.engine import *
from whisker.remake import *
from whisker import score as SC, voices

S = SPOTS
EP = Episode(
    id='ep32', title='A Hundred Tricks and One Big Dog',
    nugget='One good trick is plenty. Zoom!',
    source='Tao Te Ching, chapter 22, and the old tale of the fox and the cat', tod='sunset', rain=False, seed=32,
    rules=True, tts='eleven')

# ------------------------------------------------------------------ cast
GINGER = dict(body='#b85a26', shade='#8a3e18', light='#de8a4c', white='#efd6b0',
              eye='#ffe84a', ear='#d39484', stripe='#7a3210', notch=True, eye_size=0.95,
              head=0.94, line=(0.2, 0.09, 0.04), thin=0.76)          # same palette as episode 18's stranger
voices.VOICES['kesar'] = dict(voice='am_puck', speed=1.0, pitch=1.05, formant='preserved',
                              eq='highpass=f=90,equalizer=f=2800:t=q:w=1.2:g=2', gain_db=0)
E.CAST['kesar'] = dict(pal=GINGER, voice='kesar', size=0.92, sub='#ffc9a0')

# Tiger's tail has a kink (story 15 onward)
if not getattr(A, '_kink_hook', False):
    _orig_tail = A._tail

    def _bez(p, u):
        v = 1 - u
        return (v ** 3 * p[0][0] + 3 * v * v * u * p[1][0] + 3 * v * u * u * p[2][0] + u ** 3 * p[3][0],
                v ** 3 * p[0][1] + 3 * v * v * u * p[1][1] + 3 * v * u * u * p[2][1] + u ** 3 * p[3][1])

    def _tail(ctx, P, pts, width, s):
        if P is not A.TIGER or len(pts) != 4:
            return _orig_tail(ctx, P, pts, width, s)
        a, b = _bez(pts, 0.6), _bez(pts, 0.66)
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy) + 1e-6
        ox, oy = -dy / n * width * 0.95, dx / n * width * 0.95      # sideways step = the kink
        line = [_bez(pts, k / 10 * 0.6) for k in range(11)]
        line += [(_bez(pts, 0.68 + k / 6 * 0.32)[0] + ox, _bez(pts, 0.68 + k / 6 * 0.32)[1] + oy) for k in range(7)]
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_join(cairo.LINE_JOIN_MITER)

        def trace():
            ctx.move_to(*line[0])
            for q in line[1:]:
                ctx.line_to(*q)
        for col, w in ((P['line'], width + 8 * s), (P['body'], width)):
            trace()
            setc(ctx, col)
            ctx.set_line_width(w)
            ctx.stroke()
        ctx.set_dash([10 * s, 18 * s])
        trace()
        setc(ctx, P['stripe'])
        ctx.set_line_width(width * 0.9)
        ctx.stroke()
        ctx.set_dash([])

    A._tail = _tail
    A._kink_hook = True

EP.lines([
    ('co1', 'kesar', '[proudly] A hundred! I know a hundred ways to run away from a dog!'),
    ('co2', 'narrator', '[playfully] Tiger thought Kesar was the cleverest cat in the whole world.'),
    ('co3', 'narrator', '[whispers] But round the corner, a very big dog was coming. [worried] And which trick do you do first, when you know a hundred?'),
    ('n1', 'narrator', '[warmly] Kesar was the new cat in the lane. And Kesar had lived in the big city.'),
    ('k2', 'kesar', '[showing off] There is the Double-Back! The Dustbin Feint! The Play-Dead! And the Seventeen-Step Zigzag!'),
    ('n2', 'narrator', '[playfully] So all week long, Tiger ran behind Kesar, learning tricks. Zig! Zag! Oops. Zig!'),
    ('n3', 'narrator', '[amused] By Sunday, Tiger knew eleven. But number nine kept turning into number four.'),
    ('t1', 'tiger', '[curious] Whisker? How many tricks do you know?'),
    ('w1', 'whisker', '[softly] One.'),
    ('t2', 'tiger', '[surprised] Only one?'),
    ('w2', 'whisker', '[warmly] I go up.'),
    ('t2b', 'tiger', "[whispers] Poor Whisker. [softly] I didn't laugh. But I wanted to, a little bit."),
    ('n5', 'narrator', '[worried] And then, two days later, a big yellow dog came tearing into the lane!'),
    ('k3', 'kesar', '[panicking] The Zigzag! No, the Feint! Wait, where is the dustbin?'),
    ('n6', 'narrator', "[scared] Eleven tricks went round and round in Tiger's head. And his paws forgot how to move."),
    ('w3', 'whisker', '[shouting] Tiger! Up!'),
    ('n7', 'narrator', '[excited] And up he went! Onto the crate! Onto the windowsill! Onto the wall!'),
    ('n8', 'narrator', '[worried] But down below, Kesar was still choosing.'),
    ('t3', 'tiger', '[shouting] Up, Kesar! Just come up!'),
    ('n9', 'narrator', '[excited] And up he came, at the very last second! [laughing] He left a bit of orange fluff behind.'),
    ('n10', 'narrator', '[softly] The dog barked at the wall for a while. Then he got bored, and went home for his dinner.'),
    ('k4', 'kesar', "[breathless] A hundred tricks. [small voice] And I couldn't find a single one."),
    ('t4', 'tiger', '[gently] Kesar? Why did you learn so many?'),
    ('k5', 'kesar', "[softly] In the city, I was all by myself. [sad] There was nobody on the wall to shout, up."),
    ('t5', 'tiger', "[warmly] There is now."),
    ('w4', 'whisker', '[chuckles] There are quite a few of us, in fact. [warmly] And Bruno is very loud.'),
    ('n12', 'narrator', '[softly] That night Tiger forgot all eleven tricks, one by one. And he slept like a stone.'),
    ('n13', 'narrator', '[amused] Kesar kept three. Just for telling stories.'),
    ('t6', 'tiger', "[softly] When I was scared, my head got so noisy. Does yours? [warmly] I just listen for one good friend. And then, up I go."),
    ('w5', 'whisker', "[softly] You don't have to know everything, little one. One good thing, and somebody to call you. That's plenty."),
])


# ------------------------------------------------------------------ yellow dog (a stranger, not Sheru)
Y_BODY, Y_SHADE, Y_LIGHT, Y_EAR = '#e2b041', '#b98422', '#f7dd95', '#9c6a1c'


def ydog(ctx, x, y, s=1.0, t=0.0, phase=0.0, run=0.0, bark=0.0, rear=0.0, face=1, tuft=0.0, head=0.0, angry=1.0):
    """Big yellow street dog, side view, facing right (face=-1 flips). (x, y) = ground centre.
    phase/run = leg cycle, bark 0..1 = jaw open, rear 0..1 = rearing up on hind legs, head = head lift/drop."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(face * s, s)
    ctx.translate(-100, 0)
    ctx.rotate(-rear * 0.95)
    ctx.translate(100, 0)
    bob = math.sin(phase * 2) * 9 * run
    lw = 5
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)

    def leg(lx, off, col, front):
        a = math.sin(phase + off) * (0.12 + 0.55 * run)
        if front:
            a = lerp(a, -1.15 + 0.15 * math.sin(t * 14 + off), rear)
        else:
            a = lerp(a, 0.75, rear)
        ctx.save()
        ctx.translate(lx, -128 + bob)
        ctx.rotate(a)
        ctx.move_to(-17, 0)
        ctx.line_to(-13, 112)
        ctx.curve_to(-13, 130, 26, 130, 22, 114)
        ctx.line_to(17, 0)
        ctx.close_path()
        fill_stroke(ctx, col, lw)
        ctx.restore()
    leg(-88, math.pi, Y_SHADE, False)
    leg(98, 0.4, Y_SHADE, True)
    # tail
    wag = math.sin(t * 9) * 16
    for w_, col in ((30, LINE), (20, Y_BODY)):
        ctx.move_to(-128, -168 + bob)
        ctx.curve_to(-175, -190 + bob, -200 + wag * 0.4, -230 + bob, -188 + wag, -272 + bob)
        ctx.set_line_width(w_)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        setc(ctx, col)
        ctx.stroke()
    # neck + body
    hx, hy = 168, -232 + bob - head * 40
    shapes = [lambda: poly(ctx, [(70, -196 + bob), (120, -100 + bob), (hx + 14, hy + 40), (hx - 44, hy - 6)]),
              lambda: ellipse(ctx, 0, -146 + bob, 142, 60)]
    for f in shapes:
        f()
        setc(ctx, LINE)
        ctx.set_line_width(lw * 2)
        ctx.stroke()
    for f in shapes:
        f()
        setc(ctx, Y_BODY)
        ctx.fill()
    ctx.save()
    shapes[1]()
    ctx.clip()
    setc(ctx, Y_SHADE)
    ellipse(ctx, -10, -92 + bob, 150, 26)
    ctx.fill()
    setc(ctx, Y_LIGHT)
    ellipse(ctx, 60, -104 + bob, 70, 20)
    ctx.fill()
    setc(ctx, mix(Y_BODY, '#ffffff', 0.25))
    ellipse(ctx, 0, -200 + bob, 110, 16)
    ctx.fill()
    ctx.restore()
    leg(-100, 0, Y_BODY, False)
    leg(84, math.pi + 0.4, Y_BODY, True)
    # head
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(-0.1 - head * 0.25 + rear * 0.55)
    jaw = bark * 0.55
    # lower jaw
    ctx.save()
    ctx.translate(18, 20)
    ctx.rotate(jaw)
    ctx.move_to(0, -4)
    ctx.line_to(86, 2)
    ctx.curve_to(96, 6, 92, 22, 78, 22)
    ctx.line_to(4, 24)
    ctx.close_path()
    fill_stroke(ctx, Y_LIGHT, 4)
    if bark > 0.1:
        setc(ctx, '#e8707a')
        ellipse(ctx, 50, 6, 30, 7)
        ctx.fill()
        setc(ctx, '#fffbea')
        for k in range(4):
            poly(ctx, [(30 + k * 15, 0), (40 + k * 15, 0), (35 + k * 15, -10)])
            ctx.fill()
    ctx.restore()
    if bark > 0.1:
        setc(ctx, '#5a1f22')
        poly(ctx, [(20, 18), (96, 14), (20 + 80 * math.cos(jaw), 22 + 80 * math.sin(jaw))])
        ctx.fill()
    ellipse(ctx, 62, 4, 52, 28)             # snout
    fill_stroke(ctx, Y_LIGHT, 4)
    if bark > 0.1:
        setc(ctx, '#fffbea')
        for k in range(4):
            poly(ctx, [(44 + k * 15, 26), (54 + k * 15, 26), (49 + k * 15, 38)])
            ctx.fill()
    ellipse(ctx, 0, 0, 58, 54)              # skull
    fill_stroke(ctx, Y_BODY, 4)
    setc(ctx, Y_LIGHT)
    ellipse(ctx, 36, 12, 34, 22)
    ctx.fill()
    ellipse(ctx, 110, -6, 15, 12)           # nose
    setc(ctx, '#1b1413')
    ctx.fill()
    ellipse(ctx, 24, -16, 13, 13)           # eye
    fill_stroke(ctx, '#fff6e0', 3)
    setc(ctx, '#2a1a10')
    ellipse(ctx, 28, -15, 7, 8)
    ctx.fill()
    setc(ctx, '#ffffff')
    ellipse(ctx, 30, -18, 2.2, 2.2)
    ctx.fill()
    ctx.move_to(2, -36 - 6 * (1 - angry))
    ctx.line_to(44, -30 + 10 * angry)
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    fl = math.sin(phase * 2) * 10 * run       # floppy ear
    ctx.move_to(-20, -48)
    ctx.curve_to(-66, -48 - fl, -82, 4 - fl, -60, 40)
    ctx.curve_to(-38, 30, -16, 0, -6, -38)
    ctx.close_path()
    fill_stroke(ctx, Y_EAR, 4)
    if tuft > 0.05:                           # ginger fur in the teeth
        for k, (tx, ty, r) in enumerate([(96, 24, 15), (110, 30, 12), (88, 34, 11), (104, 40, 9)]):
            ellipse(ctx, tx, ty + math.sin(t * 6 + k) * 1.5, r * tuft, r * 0.8 * tuft)
            fill_stroke(ctx, GINGER['body'] if k % 2 == 0 else GINGER['light'], 3, GINGER['line'])
    ctx.restore()
    ctx.restore()


def tags(ctx, x, y, s=1.0, t=0.0, items=(), now=0.0, a=1.0, orbit=0.0, size=40):
    """Little paper tags with words on them. items: (text, dx, dy, t_on, t_off or None, rot).
    now = local shot time; orbit > 0 makes them circle (x, y) (a head full of tricks)."""
    for i, (text, dx, dy, t_on, t_off, rot) in enumerate(items):
        k = (now - t_on) / 0.28
        if k <= 0 or a <= 0.01:
            continue
        if t_off is not None and now > t_off + 0.2:
            continue
        al = a * (1 if t_off is None else 1 - smooth((now - t_off) / 0.2))
        k = min(k, 1)
        pop = 1 + 0.35 * math.sin(k * math.pi) if k < 1 else 1
        sc = s * smooth(k) * pop
        if orbit:
            ang = orbit * t * (1 + 0.13 * i) + i * 1.9
            px = x + (dx * math.cos(ang) - dy * 0.3 * math.sin(ang)) * s
            py = y + (dy * 0.45 * math.cos(ang * 1.3) + dx * 0.32 * math.sin(ang)) * s
            rot = rot + 0.25 * math.sin(t * 5 + i)
        else:
            px, py = x + dx * s, y + dy * s + math.sin(t * 2.2 + i) * 4 * s
            rot = rot + 0.04 * math.sin(t * 3 + i * 2)
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(rot)
        ctx.scale(sc, sc)
        ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(size)
        e = ctx.text_extents(text)
        w_, h_ = e.x_advance + 36, size * 1.45
        r = 12
        ctx.new_sub_path()
        ctx.arc(-w_ / 2 + r, -h_ / 2 + r, r, math.pi, 1.5 * math.pi)
        ctx.arc(w_ / 2 - r, -h_ / 2 + r, r, 1.5 * math.pi, 0)
        ctx.arc(w_ / 2 - r, h_ / 2 - r, r, 0, 0.5 * math.pi)
        ctx.arc(-w_ / 2 + r, h_ / 2 - r, r, 0.5 * math.pi, math.pi)
        ctx.close_path()
        setc(ctx, '#fff4d8', al)
        ctx.fill_preserve()
        setc(ctx, LINE, al)
        ctx.set_line_width(3.5)
        ctx.stroke()
        ctx.move_to(-e.x_advance / 2, size * 0.34)
        setc(ctx, '#5a2c14', al)
        ctx.show_text(text)
        ctx.restore()


def fluff(ctx, x, y, s=1.0, t=0.0, now=0.0, t0=0.0):
    """Bits of ginger fur drifting down from (x, y), starting at local time t0."""
    k = now - t0
    if k < 0 or k > 3.2:
        return
    rnd = random.Random(5)
    for i in range(7):
        vx, sp, ph = rnd.uniform(-70, 70), rnd.uniform(60, 110), rnd.uniform(0, 6)
        px = x + (vx * min(k, 1.2) + math.sin(k * 3 + ph) * 16) * s
        py = y + (-40 * math.sin(min(k * 2.4, math.pi / 2)) + sp * k) * s
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(k * 2 + ph)
        ellipse(ctx, 0, 0, 11 * s, 6 * s)
        setc(ctx, GINGER['light'] if i % 2 else GINGER['body'], 1 - smooth((k - 2.4) / 0.8))
        ctx.fill()
        ctx.restore()


def zzz(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Dizzy swirl stars over a muddled head."""
    for i in range(3):
        ang = t * 3.2 + i * 2.09
        px, py = x + math.cos(ang) * 58 * s, y + math.sin(ang) * 16 * s
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(t * 2 + i)
        pts = []
        for k in range(10):
            r = (15 if k % 2 == 0 else 6) * s
            pts.append((math.cos(k * math.pi / 5) * r, math.sin(k * math.pi / 5) * r))
        poly(ctx, pts)
        fill_stroke(ctx, '#ffe27a', 2.5 * s)
        ctx.restore()


PROPS.update(ydog=ydog, tags=tags, fluff=fluff, zzz=zzz)


# ------------------------------------------------------------------ sounds
if not getattr(SC.Mix, '_ep32_hook', False):
    _orig_sfx = SC.Mix.sfx_at

    def _bark(self, g=1.0):
        SR = SC.SR
        m = int(0.26 * SR)
        tm = np.arange(m) / SR
        f = 150 + 260 * np.exp(-tm * 16)
        ph = np.cumsum(f) / SR
        saw = 2 * (ph % 1) - 1
        nz = SC.lp(self.rng.standard_normal(m), 1800)
        env = np.clip(tm / 0.012, 0, 1) * np.exp(-tm * 13)
        return (SC.lp(saw, 1400) * 0.9 + nz * 1.3 + np.sin(2 * np.pi * ph * 2.02) * 0.3) * env * g

    def _sfx_at(self, t, name):
        if name == 'bark':
            self.add(self.sfx, t, _bark(self), 0.42)
        elif name == 'bark2':
            self.add(self.sfx, t, _bark(self), 0.42)
            self.add(self.sfx, t + 0.34, _bark(self), 0.36)
        elif name == 'far_bark':
            for k in range(3):
                self.add(self.sfx, t + k * 0.42, SC.lp(_bark(self), 900), 0.14 + 0.05 * k)
        elif name == 'snap':
            SR = SC.SR
            m = int(0.09 * SR)
            tm = np.arange(m) / SR
            self.add(self.sfx, t, self.rng.standard_normal(m) * np.exp(-tm * 70), 0.35)
        else:
            _orig_sfx(self, t, name)

    SC.Mix.sfx_at = _sfx_at
    SC.Mix._ep32_hook = True


# ------------------------------------------------------------------ the wall, seen flat-on
WT, GY = 760, 1600          # top of the wall, ground line
WS = 0.85                   # cat scale on this set
CRATE_TOP = (385, 1400)
SILL = (640, 1082)
RND = random.Random


def _backdrop(ctx, t, tod):
    ctx.save()
    ctx.identity_matrix()
    E.sky(ctx, t, tod)
    ctx.restore()
    rnd = RND(7)
    cols = ['#d98a6a', '#c9a074', '#7fa6a0', '#d9a25a', '#b97f8a', '#8fa9c0']
    xx = -420
    while xx < 1500:                                   # far houses peeping over the wall
        w_ = rnd.uniform(170, 300)
        h_ = rnd.uniform(120, 380)
        c = mix(rnd.choice(cols), '#f3c9a0', 0.45)
        ctx.rectangle(xx, WT - h_, w_ - 8, h_ + 10)
        setc(ctx, c)
        ctx.fill()
        for r in range(int(h_ // 90)):
            for cx_ in range(int(w_ // 80)):
                if rnd.random() < 0.6:
                    ctx.rectangle(xx + 24 + cx_ * 76, WT - h_ + 30 + r * 88, 30, 44)
                    setc(ctx, mix(c, '#3a2a40', 0.45))
                    ctx.fill()
        xx += w_
    # neem tree behind the wall
    for (bx, by, br) in [(980, WT - 120, 120), (1080, WT - 200, 130), (900, WT - 210, 100), (1010, WT - 300, 110),
                         (1150, WT - 90, 110)]:
        ellipse(ctx, bx + math.sin(t * 0.8 + bx) * 3, by, br, br * 0.82)
        setc(ctx, mix('#4f8a52', '#2f6a48', (bx % 7) / 7))
        ctx.fill()
    for (bx, by, br) in [(960, WT - 230, 46), (1060, WT - 310, 50), (1100, WT - 170, 40)]:
        ellipse(ctx, bx + math.sin(t * 0.8 + bx) * 3, by, br, br * 0.7)
        setc(ctx, '#7fb56a', 0.7)
        ctx.fill()
    # a sagging wire
    ctx.move_to(-420, WT - 330)
    ctx.curve_to(200, WT - 250, 700, WT - 260, 1500, WT - 360)
    setc(ctx, LINE, 0.7)
    ctx.set_line_width(3)
    ctx.stroke()


def _wall(ctx, t):
    x0, x1 = -420, 1500
    ctx.rectangle(x0, WT, x1 - x0, GY - WT)
    setc(ctx, '#6e3a2a')
    ctx.fill()
    rnd = RND(32)
    bh, bw = 52, 118
    row, yy = 0, WT + 28
    tones = ['#c9774e', '#9a4a32', '#b9603f', '#a55236', '#c2694a']
    while yy < GY:
        xx = x0 - (bw / 2 if row % 2 else 0)
        while xx < x1:
            ctx.rectangle(xx + 3, yy + 3, bw - 6, bh - 6)
            setc(ctx, mix('#b25c3c', rnd.choice(tones), rnd.random()))
            ctx.fill()
            xx += bw
        yy += bh
        row += 1
    # worn plaster patches
    for (px, py, pw, ph_) in [(-60, WT + 120, 330, 240), (790, WT + 330, 300, 330), (150, WT + 560, 230, 200)]:
        ctx.save()
        ctx.translate(px, py)
        ctx.move_to(0, 20)
        ctx.curve_to(pw * 0.3, -20, pw * 0.7, 10, pw, 30)
        ctx.curve_to(pw + 20, ph_ * 0.5, pw - 30, ph_ * 0.9, pw * 0.6, ph_)
        ctx.curve_to(pw * 0.3, ph_ + 16, 10, ph_ * 0.8, -10, ph_ * 0.5)
        ctx.close_path()
        setc(ctx, '#d9a886', 0.55)
        ctx.fill_preserve()
        setc(ctx, '#a8785c', 0.6)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.restore()
    ctx.rectangle(x0, WT, x1 - x0, GY - WT)
    ctx.set_source(lin_grad(0, WT, 0, GY, [(0, (1, 0.8, 0.5, 0.10)), (0.5, (0, 0, 0, 0)), (1, (0.1, 0.04, 0.1, 0.42))]))
    ctx.fill()
    # drainpipe
    ctx.rectangle(968, WT + 20, 34, GY - WT - 20)
    ctx.set_source(lin_grad(968, 0, 1002, 0, [(0, '#6f8f8a'), (0.5, '#a9c4bc'), (1, '#55706c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    for yy in (WT + 200, WT + 520):
        ctx.rectangle(960, yy, 50, 18)
        fill_stroke(ctx, '#55706c', 3)
    # window with shutters and a wide sill
    wx0, wy0, ww, wh = 545, 880, 190, 200
    ctx.rectangle(wx0 - 14, wy0 - 14, ww + 28, wh + 14)
    fill_stroke(ctx, '#efe2c6', 4)
    ctx.rectangle(wx0, wy0, ww, wh)
    fill_stroke(ctx, '#2c2a3a', 4)
    for k in range(1, 5):
        ctx.move_to(wx0 + k * ww / 5, wy0)
        ctx.line_to(wx0 + k * ww / 5, wy0 + wh)
        setc(ctx, '#5a5668')
        ctx.set_line_width(5)
        ctx.stroke()
    for sx in (wx0 - 52, wx0 + ww + 8):
        ctx.rectangle(sx, wy0 - 4, 44, wh + 4)
        fill_stroke(ctx, '#2f7f86', 4)
        for k in range(1, 7):
            ctx.move_to(sx + 6, wy0 + k * wh / 7)
            ctx.line_to(sx + 38, wy0 + k * wh / 7)
            setc(ctx, '#1f5f66')
            ctx.set_line_width(3)
            ctx.stroke()
    ctx.rectangle(wx0 - 70, SILL[1], ww + 140, 26)
    ctx.set_source(lin_grad(0, SILL[1], 0, SILL[1] + 26, [(0, '#f1e3c4'), (1, '#b89e7c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(wx0 - 60, SILL[1] + 26, ww + 120, 16)
    setc(ctx, (0.1, 0.04, 0.1, 0.3))
    ctx.fill()
    # coping stones along the top
    ctx.rectangle(x0, WT - 8, x1 - x0, 38)
    ctx.set_source(lin_grad(0, WT - 8, 0, WT + 30, [(0, '#ecd9b8'), (1, '#a88f72')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    xx = x0 + 60
    while xx < x1:
        ctx.move_to(xx, WT - 8)
        ctx.line_to(xx, WT + 30)
        setc(ctx, LINE, 0.45)
        ctx.set_line_width(2)
        ctx.stroke()
        xx += 150
    # a tuft of grass on top and a little moss
    for gx in (118, 1060):
        for k in range(5):
            ctx.move_to(gx + k * 7, WT - 6)
            ctx.curve_to(gx + k * 7 - 4, WT - 30, gx + k * 9 - 12 + math.sin(t * 1.4 + k) * 3, WT - 44,
                         gx + k * 10 - 16 + math.sin(t * 1.4 + k) * 5, WT - 50 - k % 2 * 10)
            setc(ctx, '#6f9a4a')
            ctx.set_line_width(4)
            ctx.stroke()


def _ground(ctx, t, bins=True):
    ctx.rectangle(-420, GY, 1920, 800)
    ctx.set_source(lin_grad(0, GY, 0, GY + 500, [(0, '#8d7667'), (1, '#54443f')]))
    ctx.fill()
    rnd = RND(11)
    for _ in range(120):
        gx, gy = rnd.uniform(-420, 1500), rnd.uniform(GY + 14, GY + 480)
        k = (gy - GY) / 480
        ellipse(ctx, gx, gy, rnd.uniform(26, 50) * (0.7 + k), rnd.uniform(7, 12) * (0.7 + k))
        setc(ctx, (0.25, 0.18, 0.17, 0.22))
        ctx.fill()
    ctx.rectangle(-420, GY, 1920, 46)
    ctx.set_source(lin_grad(0, GY, 0, GY + 46, [(0, (0.1, 0.04, 0.08, 0.5)), (1, (0.1, 0.04, 0.08, 0))]))
    ctx.fill()
    ctx.move_to(-420, GY)
    ctx.line_to(1500, GY)
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    if bins:
        A.dustbin(ctx, 92, GY + 56, 0.95)
        A.dustbin(ctx, 1045, GY + 50, 0.9, '#4a6f9a')
    A.crate(ctx, 292, GY + 30, 190, 122)
    A.crate(ctx, 312, GY - 92, 150, 108, '#b98a5a')


def wallside(ctx, ep, s, tl, tg):
    kw = s.setkw
    tod = V(kw.get('tod', ep.tod), tl, s.dur)
    _backdrop(ctx, tg, tod)
    _wall(ctx, tg)
    _ground(ctx, tg)
    E.draw_props(ctx, kw.get('props_back', ()), tl, tg, s.dur)
    for a in s.actors:
        a.draw(ctx, tl, tg, s.dur, ep)
    E.draw_props(ctx, kw.get('props_front', ()), tl, tg, s.dur)
    warm = V(kw.get('warm', 0.0), tl, s.dur)
    if warm:
        ctx.save()
        ctx.identity_matrix()
        ctx.rectangle(0, 0, W, H)
        ctx.set_source(lin_grad(0, 0, W, H, [(0, (1, 0.72, 0.35, 0.22 * warm)), (1, (0.9, 0.4, 0.3, 0.06 * warm))]))
        ctx.fill()
        ctx.restore()


if not getattr(E, '_ep32_hook', False):
    _orig_draw_set = E.draw_set

    def _draw_set(ctx, ep, s, tl, tg):
        if s.set is wallside:
            wallside(ctx, ep, s, tl, tg)
        else:
            _orig_draw_set(ctx, ep, s, tl, tg)

    E.draw_set = _draw_set
    E._ep32_hook = True


# ------------------------------------------------------------------ actors that follow a path
class Path(Actor):
    """Actor whose place and pose come from fn(tl, d) -> (x, y, pose, extra).
    pose 'leap' draws the side-view running cat, turned along extra['ang'], legs cycling."""
    def __init__(self, char, fn, scale=WS, **kw):
        super().__init__(char, 'sit', scale=scale, **kw)
        self.fn, self.base = fn, dict(kw)

    def draw(self, ctx, tl, tg, d, ep):
        x, y, pose, ex = self.fn(tl, d)
        if pose == 'leap':
            P = E.CAST[self.char]['pal']
            s = V(self.scale, tl, d) * E.CAST[self.char]['size']
            face = ex.get('face', 1)
            ctx.save()
            ctx.translate(x, y - 95 * s)
            ctx.rotate(ex.get('ang', 0.0))
            ctx.translate(-x, -(y - 95 * s))
            A.cat_walk(ctx, P, x, y, s, tg, phase=tg * ex.get('rate', 17), run=1, face=face,
                       mouth=max(ep.mouth(self.char, tg), ex.get('mouth', 0)), eye_open=1.0, tail_up=ex.get('tail_up', 0.7))
            ctx.restore()
            return
        self.at, self.pose = (x, y), pose
        self.kw = dict(self.base, **ex)
        super().draw(ctx, tl, tg, d, ep)


def route(pts, starts, hop=0.5, lift=110, rest=None, air=None):
    """Hop from pts[i] to pts[i+1] starting at starts[i]. rest(i, tl) -> (pose, extra) while sitting at pts[i]."""
    def fn(tl, d):
        for i, t0 in enumerate(starts):
            if t0 <= tl < t0 + hop:
                k = (tl - t0) / hop
                a, b = pts[i], pts[i + 1]
                x = lerp(a[0], b[0], k)
                y = lerp(a[1], b[1], k) - math.sin(k * math.pi) * lift
                vx = b[0] - a[0]
                vy = (b[1] - a[1]) - math.cos(k * math.pi) * math.pi * lift
                face = 1 if vx >= 0 else -1
                ang = max(-0.95, min(0.6, math.atan2(vy, abs(vx) + 60))) * face
                return x, y, 'leap', dict(face=face, ang=ang, **(air or {}))
        i = sum(1 for t0 in starts if tl >= t0 + hop)
        pose, ex = rest(i, tl) if rest else ('sit', {})
        return pts[i][0], pts[i][1], pose, ex
    return fn


# ------------------------------------------------------------------ staging
NOPUD = dict(puddle_on=False)
TOPY = WT + 2
WX, MX, TX, KX, KAX = 300, 150, 470, 660, 880          # on the wall top: Whisker / Megh, Tiger, Kesar, Kaalu
T_G, K_G = (560, 1705), (810, 1712)                    # Tiger and Kesar on the ground
T_TOP, K_TOP = (850, TOPY), (585, TOPY)                # where they end up
on_top = lambda ch, x, pose='sit', **k: Actor(ch, pose, at=(x, TOPY), scale=WS, **k)
MORN = dict(set=wallside, tod='morning')
DUSK = dict(set=wallside, tod='dusk', warm=0.5)
SUNSET = dict(set=wallside, tod='sunset', warm=1.0)
now = lambda tl, d: tl


def dog(x, y, sc=0.95, **k):
    return ('ydog', x, y, sc, k)


# ---- 0. cold open
EP.shot('cold1', lines=['co1'], pre=0.4, post=0.3, **MORN, music='playful', cam=move((KX - 30, 600, 2.3), (KX - 60, 610, 2.0)),
        actors=[on_top('tiger', TX, look=(0.8, -0.2), eye=1.0, smile=0.8, tilt=0.1),
                on_top('kesar', KX, look=lambda tl, d: (-0.7, 0) if tl < d * 0.5 else (0.6, -0.2), smile=1, brows=0.6, tilt=-0.1)],
        props_front=[('tags', KX + 10, 452, 1.0, dict(now=now, size=50, items=[('100!', 0, 0, 0.5, None, -0.08)]))])
EP.shot('cold2', lines=['co2'], pre=0.2, post=0.3, **MORN, cam=move((TX + 60, 620, 2.1), (TX + 40, 620, 2.4)),
        actors=[on_top('tiger', TX, look=(0.8, -0.2), eye=1.0, smile=1, brows=-0.4, tilt=0.12),
                on_top('kesar', KX, look=(0.6, -0.3), smile=1, brows=0.6, tilt=-0.1)])
EP.shot('cliffhanger', lines=['co3'], pre=0.5, post=0.9, fade=True, music='tension', tod='dusk', **NOPUD,
        cam=move((560, 1150, 1.5), (500, 1300, 1.25), 1.0, 6.0), sfx=[(0.5, 'far_bark'), (3.0, 'bark2'), (6.5, 'bark2')],
        props_front=[('ydog', lambda tl, d: lerp(690, 250, smooth((tl - 0.8) / (d - 0.8)) ** 1.3),
                      lambda tl, d: lerp(1040, 1640, smooth((tl - 0.8) / (d - 0.8)) ** 1.3),
                      lambda tl, d: lerp(0.16, 0.95, smooth((tl - 0.8) / (d - 0.8)) ** 1.3),
                      dict(phase=lambda tl, d: tl * 17, run=1, face=-1, bark=lambda tl, d: max(0, math.sin(tl * 9)) if 2.8 < tl < 7 else 0.15))])
intro_slot(EP, set=wallside, tod='sunset', warm=1.0)

# ---- 1. title
EP.shot('title', dur=4.0, set=wallside, tod='sunset', warm=1.0, music='intro',
        cam=move((520, 560, 1.25), (520, 700, 1.25)),
        actors=[on_top('whisker', WX + 60, 'curl', smile=0.6), on_top('tiger', 640, look=(-0.7, 0.2), smile=0.5)])

# ---- 2. Kesar the city cat
EP.shot('kesar', lines=['n1'], pre=0.4, post=0.3, **MORN, music='playful',
        cam=move((520, 640, 1.3), (KX, 610, 2.3), 0.4, 4.6),
        actors=[on_top('megh', MX, look=(0.8, 0)), on_top('tiger', TX, look=(0.8, -0.1), smile=0.5),
                on_top('kesar', KX, look=(-0.3, -0.3), smile=1, brows=0.5, tilt=-0.08, tail=0.4),
                on_top('kaalu', KAX, look=(-0.8, 0), eye=0.7)])
TR = [('The Double-Back', -170, 0), ('The Dustbin Feint', 165, 10), ('The Play-Dead', -175, 78),
      ('The 17-Step Zigzag!', 150, 88)]
EP.shot('tricks', lines=['k2'], pre=0.2, post=0.5, **MORN,
        cam=move((560, 610, 1.55), (560, 620, 1.65)),
        actors=[on_top('megh', MX, look=(0.8, -0.3), brows=-0.2), on_top('tiger', TX, look=(0.6, -0.6), eye=1.0, smile=1),
                on_top('kesar', KX, look=(-0.5, -0.4), smile=1, brows=0.6, paw_raise=lambda tl, d: 0.5 + 0.4 * math.sin(tl * 3),
                       tilt=lambda tl, d: 0.08 * math.sin(tl * 2.2)),
                on_top('kaalu', KAX, look=(-0.7, -0.4), eye=0.8)],
        props_front=[('tags', 560, 372, 1.0, dict(now=now, size=33, items=[
            (TR[0][0], TR[0][1], TR[0][2], 0.5, None, -0.07), (TR[1][0], TR[1][1], TR[1][2], 2.2, None, 0.06),
            (TR[2][0], TR[2][1], TR[2][2], 4.1, None, -0.05), (TR[3][0], TR[3][1], TR[3][2], 5.6, None, 0.07)]))])

# ---- 3. a week of lessons (alley)
def zig(delay=0.0, amp=250, y0=1380, y1=1560, wob=0.0):
    def fn(tl, d):
        u = max(tl - delay, 0)
        x = 540 + math.sin(u * 2.0) * amp
        y = lerp(y0, y1, min(u / d, 1)) + math.sin(u * 9) * wob
        face = 1 if math.cos(u * 2.0) >= 0 else -1
        return x, y, 'leap', dict(face=face, ang=0.0, rate=15, tail_up=0.9)
    return fn


EP.shot('lessons', lines=['n2'], pre=0.4, post=0.3, tod='morning', **NOPUD, rays=0.3,
        cam=move((540, 1320, 1.25), (540, 1380, 1.45)), sfx=[(0.3, 'footsteps'), (3.5, 'footsteps')],
        actors=[Path('kesar', zig(0, 250, 1330, 1500), scale=lambda tl, d: lerp(0.62, 0.72, tl / d)),
                Path('tiger', zig(0.75, 215, 1400, 1580, 5), scale=lambda tl, d: lerp(0.66, 0.76, tl / d))],
        props_front=[('tags', 540, 1160, 1.0, dict(now=now, size=46, items=[
            ('Trick no. %d' % (k + 1), 0, 0, 0.6 + k * 1.15, 0.6 + (k + 1) * 1.15 - 0.25, 0.03 * (-1) ** k) for k in range(7)]))])
EP.shot('muddle', lines=['n3'], pre=0.3, post=0.5, tod='sunset', **NOPUD,
        cam=move((540, 1330, 2.0), (540, 1320, 2.3)),
        actors=[Actor('tiger', 'sit', at=(540, 1470), scale=0.72, look=lambda tl, d: (math.sin(tl * 2.6) * 0.8, -0.3),
                      tilt=lambda tl, d: 0.14 * math.sin(tl * 2.6), brows=-0.6, eye=0.9, mood='alert')],
        props_front=[('zzz', 540, 1292, 0.8, {}),
                     ('tags', 540, 1225, 0.7, dict(now=now, size=46, orbit=0.9, items=[
                         ('no. 9?', 150, 60, 3.2, None, 0.0), ('no. 4?', -150, -60, 3.9, None, 0.0),
                         ('no. 11', 20, 90, 1.6, None, 0.0)]))])

# ---- 4. one way
W_CURL = lambda **k: Actor('whisker', 'curl', at=S['CARD'], **k)
T_EVE = (650, 1765)
EVE = dict(tod='sunset', **NOPUD, rays=0.35)
EP.shot('how_many', lines=['t1'], pre=0.5, post=0.3, fade=True, music='calm', **EVE,
        cam=move((480, 1560, 1.5), (500, 1600, 1.75)),
        actors=[W_CURL(eye=0.0), Actor('tiger', 'sit', at=T_EVE, look=(-0.8, 0.3), tilt=0.12, smile=0.3)])
EP.shot('one', lines=['w1', 't2', 'w2'], pre=0.7, gap=0.7, post=0.8, **EVE,
        cam=move((490, 1600, 1.8), (500, 1610, 1.95)),
        actors=[W_CURL(eye=0.0, eye_open_r=ease(0, 0.6, 0.2, 0.7), smile=0.5, head_lift=ease(0, 0.25, 4.0, 5.0)),
                Actor('tiger', 'sit', at=T_EVE, look=(-0.8, 0.3), brows=lambda tl, d: 0 if tl < 2.2 else -0.7,
                      eye=1.0, tilt=lambda tl, d: 0.12 if tl < 2.2 else -0.14, mood='alert')])
EP.shot('embarrassed', lines=['t2b'], pre=0.3, post=0.6, **EVE, cam=close('tiger', T_EVE, 1.8, 2.1),
        actors=[W_CURL(eye=0.0, smile=0.8),
                Actor('tiger', 'sit', at=T_EVE, look=ease_look((-0.8, 0.3), EYES, 0.8, 1.4), brows=-0.5, eye=0.95, smile=0.3)])

# ---- 5. the dog
EP.shot('dog_comes', lines=['n5'], pre=0.9, post=0.3, fade=True, card='Two days later', music='tension', tod='dusk', **NOPUD,
        cam=move((560, 1150, 1.5), (500, 1300, 1.25), 1.5, 6.0, shake=0.35),
        sfx=[(1.6, 'far_bark'), (3.6, 'bark2'), (5.2, 'bark2'), (2.5, 'footsteps')],
        props_front=[('ydog', lambda tl, d: lerp(690, 250, smooth((tl - 1.4) / (d - 1.4)) ** 1.3),
                      lambda tl, d: lerp(1040, 1640, smooth((tl - 1.4) / (d - 1.4)) ** 1.3),
                      lambda tl, d: lerp(0.16, 0.95, smooth((tl - 1.4) / (d - 1.4)) ** 1.3),
                      dict(phase=lambda tl, d: tl * 17, run=1, face=-1,
                           bark=lambda tl, d: max(0, math.sin(tl * 9)) if 3.4 < tl < 6.4 else 0.15))])
PANIC = [('Zigzag!', -40, -60, 0.5, 1.7, -0.08), ('Feint!', 90, -10, 1.8, 3.2, 0.07), ('dustbin?', 20, -70, 3.4, None, -0.04)]
EP.shot('panic', lines=['k3'], pre=0.2, post=0.4, **DUSK,
        cam=move((690, 1560, 1.7), (700, 1570, 1.9), shake=0.3), sfx=[(0.1, 'bark2'), (2.6, 'bark'), (4.6, 'bark2')],
        actors=[Path('tiger', lambda tl, d: (T_G[0] + math.sin(tl * 40) * 1.5, T_G[1], 'sit', {}), look=(0.9, 0), mood='alert',
                     brows=-0.7, eye=1.0, fur_spiky=1),
                Path('kesar', lambda tl, d: (K_G[0] + math.sin(tl * 5) * 26, K_G[1], 'sit', {}),
                     look=lambda tl, d: (math.sin(tl * 5.5), 0.1), mood='alert', brows=-0.8, eye=1.0, fur_spiky=1,
                     tilt=lambda tl, d: 0.1 * math.sin(tl * 5.5))],
        props_front=[('tags', K_G[0], 1425, 1.0, dict(now=now, size=44, items=PANIC))])
SWIRL = [('Double-Back?', 170, 50, 0.3, None, 0), ('Play dead?', -160, -50, 0.8, None, 0), ('left-left-right?', 60, 110, 1.4, None, 0),
         ('Zigzag?', -90, 90, 2.0, None, 0), ('no. 9?', 130, -90, 2.5, None, 0), ('no. 4?', -30, -110, 3.0, None, 0)]
EP.shot('frozen', lines=['n6'], pre=0.3, gap=0.3, post=0.6, **DUSK,
        cam=move((T_G[0], 1500, 1.9), (T_G[0], 1520, 2.25), shake=0.2), sfx=[(1.0, 'bark2'), (4.2, 'bark2'), (7.0, 'bark')],
        actors=[Path('tiger', lambda tl, d: (T_G[0] + math.sin(tl * 40) * 1.8, T_G[1], 'sit', {}),
                     look=lambda tl, d: (math.sin(tl * 3.1) * 0.6, -0.5), mood='alert', brows=-0.8, eye=1.0, fur_spiky=1)],
        props_front=[('tags', T_G[0], 1445, 0.78, dict(now=now, size=40, orbit=1.5, items=SWIRL))])
EP.shot('up', lines=['w3'], pre=1.9, post=0.6, **DUSK, 
        cam=move((T_G[0], 1520, 2.0), (WX + 30, 640, 2.3), 0.2, 1.7),
        actors=[Path('tiger', lambda tl, d: (T_G[0], T_G[1], 'sit', {}), look=ease(0, -0.5) and (lambda tl, d: (-0.4, -0.9)),
                     mood='alert', brows=-0.6, eye=1.0),
                on_top('whisker', WX, look=(0.5, 0.7), eye=0.55, smile=0.4, head_dy=6)],
        props_front=[('tags', T_G[0], 1445, 0.78, dict(now=now, size=40, orbit=1.5, a=ease(1, 0, 0.0, 0.5), items=[
            (a, b, c, -1, None, 0) for (a, b, c, _, _, _) in SWIRL]))])

# ---- 6. Tiger goes up
T_ROUTE = [T_G, CRATE_TOP, SILL, T_TOP]
T_HOPS = [1.75, 3.0, 4.2]
EP.shot('tiger_up', lines=['n7'], pre=0.2, post=0.5, **DUSK, music='reveal',
        cam=move((600, 925, 1.04), (625, 915, 1.07)),
        sfx=[(T_HOPS[0], 'whoosh'), (T_HOPS[0] + 0.5, 'thud'), (T_HOPS[1], 'whoosh'), (T_HOPS[1] + 0.5, 'tap'),
             (T_HOPS[2], 'whoosh'), (0.4, 'bark2'), (5.6, 'bark')],
        actors=[on_top('whisker', WX, look=lambda tl, d: (0.6, 0.6 if tl < 4.2 else 0.0), eye=0.55, smile=0.5),
                Path('kesar', lambda tl, d: (K_G[0] + math.sin(tl * 5) * 26, K_G[1], 'sit', {}),
                     look=lambda tl, d: (math.sin(tl * 5.5), 0.1), mood='alert', brows=-0.8, fur_spiky=1),
                Path('tiger', route(T_ROUTE, T_HOPS, hop=0.5, lift=120,
                                    rest=lambda i, tl: ('sit', dict(look=(0.2, -0.9) if i < 3 else (-0.6, 0.5), smile=0.6 if i == 3 else 0,
                                                                    mood='calm' if i == 3 else 'alert'))), eye=1.0)],
        props_front=[('tags', K_G[0], 1330, 1.0, dict(now=now, size=44, items=[('which one?', 20, -60, 0.2, None, -0.04)]))])
EP.shot('choosing', lines=['n8'], pre=0.3, post=0.2, **DUSK, music='tension',
        cam=move((760, 1540, 1.5), (740, 1550, 1.7), shake=0.4), sfx=[(0.2, 'bark2'), (1.4, 'bark2'), (2.6, 'bark2')],
        actors=[Path('kesar', lambda tl, d: (K_G[0] + math.sin(tl * 6) * 30, K_G[1], 'sit', {}),
                     look=lambda tl, d: (math.sin(tl * 6.5), 0.1), mood='alert', brows=-0.9, fur_spiky=1,
                     paw_raise=lambda tl, d: 0.5 * abs(math.sin(tl * 6)))],
        props_back=[dog(lambda tl, d: lerp(1480, 1120, smooth(tl / d)), 1730, 1.0, phase=lambda tl, d: tl * 17, run=1, face=-1,
                        bark=lambda tl, d: max(0, math.sin(tl * 9)))],
        props_front=[('tags', K_G[0] - 30, 1410, 0.85, dict(now=now, size=40, orbit=2.2, items=[
            ('Feint?', 150, 40, -1, None, 0), ('Zigzag?', -150, -40, -1, None, 0), ('no. 58?', 40, 100, -1, None, 0),
            ('Play-Dead?', -60, -100, -1, None, 0)]))])
EP.shot('yell', lines=['t3'], pre=0.15, post=0.25, **DUSK,
        cam=move((T_TOP[0] - 30, 640, 2.5), (T_TOP[0] - 40, 650, 2.8), shake=0.5),
        actors=[on_top('tiger', T_TOP[0], look=(-0.6, 0.9), mood='alert', brows=0.9, eye=1.0, head_dy=8, tilt=-0.1,
                       fur_spiky=1)])

# ---- 7. Kesar goes up, at the very last moment
K_ROUTE = [K_G, CRATE_TOP, SILL, K_TOP]
K_HOPS = [1.0, 1.75, 2.5]


def chaser(tl, d):
    """Dog: charges in from the right, lunges at the crate as Kesar leaves it, rears up against the wall."""
    x = lerp(1120, 640, smooth((tl - 0.2) / 1.3))
    lunge = math.sin(math.pi * min(max((tl - 1.45) / 0.5, 0), 1))
    return x - lunge * 60, 1730 - lunge * 90


EP.shot('kesar_up', lines=['n9'], pre=0.9, post=0.6, **DUSK,
        cam=move((625, 915, 1.07), (600, 925, 1.04), shake=0.3),
        sfx=[(0.1, 'bark2'), (K_HOPS[0], 'whoosh'), (1.78, 'snap'), (K_HOPS[1], 'whoosh'), (K_HOPS[2], 'whoosh'),
             (3.6, 'bark2'), (5.4, 'bark2'), (7.2, 'bark')],
        actors=[on_top('whisker', WX, look=(0.6, 0.5), eye=0.55, smile=0.4),
                on_top('tiger', T_TOP[0], look=lambda tl, d: (-0.7, 0.9 if tl < 3 else 0.2), mood='alert',
                       brows=lambda tl, d: 0.6 if tl < 3 else -0.2, eye=1.0),
                Path('kesar', route(K_ROUTE, K_HOPS, hop=0.45, lift=110,
                                    rest=lambda i, tl: ('sit', dict(look=(0.9, 0.2) if i == 0 else (0.5, 0.9), mood='alert',
                                                                    brows=-0.9, fur_spiky=1, eye=1.0)),
                                    air=dict(rate=22)))],
        props_front=[('ydog', lambda tl, d: chaser(tl, d)[0], lambda tl, d: chaser(tl, d)[1], 1.0,
                      dict(phase=lambda tl, d: tl * 17 if tl < 1.5 else 0, run=lambda tl, d: 1 if tl < 1.5 else 0, face=-1,
                           rear=ease(0, 0.8, 2.3, 2.9), tuft=lambda tl, d: 1.0 if tl > 1.72 else 0,
                           bark=lambda tl, d: (max(0, math.sin(tl * 9)) if tl < 1.4 else 1.0 if tl < 1.7 else
                                               0.0 if tl < 3.4 else 0.6 * max(0, math.sin(tl * 9))))),
                     ('fluff', 470, 1330, 1.0, dict(now=now, t0=1.72))])
EP.shot('dog_leaves', lines=['n10'], pre=0.2, post=0.4, **DUSK, music='calm',
        cam=move((600, 925, 1.04), (660, 925, 1.04)), sfx=[(0.2, 'bark2'), (1.3, 'bark2'), (2.4, 'bark')],
        actors=[on_top('whisker', WX, look=(0.6, 0.5), eye=0.5, smile=0.5),
                on_top('kesar', K_TOP[0], 'curl', eye=0.5, head_lift=0.2, mouth=lambda tl, d: 0.5 * abs(math.sin(tl * 8))),
                on_top('tiger', T_TOP[0], look=(-0.3, 0.9), eye=1.0)],
        props_front=[('ydog', lambda tl, d: lerp(580, 1560, smooth((tl - 3.6) / 3.2)), 1730, 1.0,
                      dict(phase=lambda tl, d: tl * 7 if tl > 3.5 else 0, run=lambda tl, d: 0.35 if tl > 3.5 else 0,
                           face=lambda tl, d: -1 if tl < 3.5 else 1, rear=ease(0.8, 0, 2.7, 3.3),
                           tuft=1.0, angry=ease(1, 0, 2.5, 3.5), head=ease(0, -0.5, 3.3, 4.2),
                           bark=lambda tl, d: 0.7 * max(0, math.sin(tl * 9)) if tl < 2.6 else 0))])

# ---- 8. on the wall
TALK = dict(cam=move((715, 640, 1.85), (715, 645, 2.0)))
EP.shot('panting', lines=['k4', 't4'], pre=0.6, gap=0.6, post=0.4, **SUNSET, **TALK,
        actors=[on_top('kesar', K_TOP[0], look=lambda tl, d: (0, 0.8) if tl < d - 2.4 else TO_R, eye=0.8, brows=-0.8, smile=-0.8),
                on_top('tiger', T_TOP[0], look=TO_L, brows=-0.5, smile=0.1)])
EP.shot('city', lines=['k5'], pre=0.5, post=0.5, music='sad', **SUNSET, cam=move((K_TOP[0] + 90, 640, 1.95), (K_TOP[0] + 70, 645, 2.2)),
        actors=[on_top('kesar', K_TOP[0], look=ease_look((-0.2, 0.7), (0.4, 0.3), 3.5, 5), eye=0.8, brows=-1, smile=-1),
                on_top('tiger', T_TOP[0], look=TO_L, brows=-0.8, smile=-0.6)])
EP.shot('is_now', lines=['t5'], pre=0.4, post=0.5, music='home', **SUNSET, **TALK,
        actors=[on_top('kesar', K_TOP[0], look=ease_look((0.4, 0.3), TO_R, 0.4, 1), eye=1, brows=-0.4, smile=ease(-0.6, 1, 0.8, 1.8)),
                on_top('tiger', T_TOP[0], look=TO_L, smile=1)])
EP.shot('loud_bruno', lines=['w4'], pre=0.3, post=0.7, **SUNSET, cam=move((WX + 130, 640, 1.9), (WX + 130, 640, 2.05)),
        actors=[on_top('whisker', WX, look=TO_R, eye=0.7, smile=1), on_top('kesar', K_TOP[0], look=TO_L, eye=1, smile=1)])

# ---- 9. that night
EP.shot('forgotten', lines=['n12'], pre=0.5, post=0.3, fade=True, music='calm', set=wallside, tod='night',
        cam=move((430, 640, 2.0), (450, 650, 1.8)),
        actors=[on_top('whisker', WX, 'curl', smile=0.8),
                on_top('tiger', WX + 290, 'curl', smile=1.0, eye=0.0)])
EP.shot('three', lines=['n13'], pre=0.3, post=0.6, fade=True, music='playful', **MORN,
        cam=move((840, 560, 1.75), (850, 560, 1.85)),
        actors=[on_top('kesar', 760, look=(0.6, -0.2), smile=1, brows=0.5, paw_raise=lambda tl, d: 0.5 + 0.4 * math.sin(tl * 3),
                       mouth=lambda tl, d: 0.5 * abs(math.sin(tl * 7)), tilt=lambda tl, d: 0.07 * math.sin(tl * 2)),
                on_top('megh', 960, look=(-0.8, -0.2), smile=0.6),
                Actor('mithu', 'sit', at=(1090, TOPY), scale=WS, look=(-0.8, -0.4), eye=1.0, smile=0.8)],
        props_front=[('tags', 0, 0, 1.0, dict(now=now, size=27, items=[
            ('The Double-Back', 770, 385, 0.4, None, -0.06), ('The Play-Dead', 1005, 400, 0.9, None, 0.05),
            ('The Zigzag', 900, 468, 1.4, None, -0.04)]))])
EP.shot('one_friend', lines=['t6'], pre=0.6, post=4.2, fade=True, music='home', **SUNSET, cam=move((WX + 140, 640, 1.95), (WX + 140, 610, 1.6)),
        actors=[on_top('whisker', WX, look=TO_R, eye=0.65, smile=1), on_top('tiger', WX + 270, look=EYES, eye=1, brows=-0.2, smile=0.9)])
story_end(EP, 't6')
EP.shot('end', lines=['w5'], pre=1.0, post=3.5, music='wise', set=wallside, tod='sunset', warm=1.0,
        cam=move((520, 640, 1.3), (520, 600, 1.42)),
        actors=[on_top('whisker', WX, 'curl', smile=0.8), on_top('tiger', WX + 290, 'curl', smile=1.0, eye=0.0),
                on_top('kesar', 860, 'curl', smile=0.6, eye=0.0)])
soften(EP, 'tiger_up', 'dog_leaves', 'panic', 'panting', 'loud_bruno')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('cold2', 'embarrassed', 'three', 'loud_bruno', 'dog_leaves'), hold={'one_friend': 2.2, 'end': 1.8})
