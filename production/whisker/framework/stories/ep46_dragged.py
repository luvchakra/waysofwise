"""Episode 46: What's in Sultan's Little Bag? (was: Let It Go, or Be Dragged) (one more, one more; Tao Te Ching ch. 46).
Remade 2026-12-22 like season 2: a tickly little bag, two paws that will not go home, and an empty fish tin. Voices: ElevenLabs.
Episode-specific pieces in this file: the yellow house front with Sultan behind window bars ('house', full frame,
with evening and Sultan-state options), paper bag of catnip ('bag', can dangle on a string), catnip heap ('nip'),
top-down brick floor ('floor'), the gentle pastel "soft and swirly" overlay ('dream'), a colour-drain veil ('grey'),
a faint leash ('leash'), thought bubble ('thinkb': bag / megh+river), R actor (X with rotation, for rolling),
sounds rustle, sparkle. Wall, bottle cap, X actor, kinked tail and giggle/tink sounds come from ep44_nonbeing.py."""
import math, random, os, importlib.util
import numpy as np
import cairo
import whisker.engine as E
import whisker.score as SC
from whisker.engine import *
from whisker.remake import *
from whisker.art import draw_head, cat_sit, cat_walk, TIGER, SULTAN, MEGH

_spec = importlib.util.spec_from_file_location('ep44', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ep44_nonbeing.py'))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)      # patches: Tiger's kinked tail, no front drum, extra sounds
X, hop, pulse, WALLTOP = M.X, M.hop, M.pulse, M.WALLTOP

EP = Episode(
    id='ep46', title="What's in Sultan's Little Bag?",
    nugget="Hey, little bag! Who's the boss here?",
    source='Tao Te Ching, chapter 46', tod='dusk', rain=False, seed=46, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[playfully] This is a bag. A very, very small bag. [whispers] And it told a cat what to do.'),
    ('co2', 'sultan', '[smugly] Sit! And stay!'),
    ('co3', 'narrator', "[whispers] And Tiger sat. And Tiger stayed. [worried] And when he wanted to go home... his paws wouldn't go."),
    ('n1', 'narrator', '[warmly] Sultan had been away, on a holiday. And he came back with a little paper bag.'),
    ('s1', 'sultan', "[proudly] A present. It is called catnip. [warmly] Try it."),
    ('n2', 'narrator', '[whispers] So Tiger had a little sniff. [laughing] And then he was upside down!'),
    ('n3', 'narrator', '[laughing] It was tickly. And it was giggly. And it was the funniest thing in the whole wide world.'),
    ('n4', 'narrator', '[playfully] And the next morning, guess who was at the window?'),
    ('t1', 'tiger', '[excited] Is there any more?'),
    ('n5', 'narrator', '[softly] There was a bit more. [whispers] And then, a bit less.'),
    ('n6', 'narrator', '[amused] And then Sultan had an idea.'),
    ('s2', 'sultan', '[smugly] Sit! Roll over! And now, fetch the bottle cap!'),
    ('g1', 'megh', "[cheerfully] We're going to the river! Are you coming?"),
    ('t2', 'tiger', '[quietly] Later.'),
    ('m1', 'mithu', '[hopefully] Tiger? Do you want to play bottle cap?'),
    ('t3', 'tiger', '[quietly] Not now.'),
    ('n8', 'narrator', "[sad] And soon, Tiger didn't go anywhere at all. He just sat, and looked up at the bag."),
    ('n9', 'narrator', "[whispers] And it wasn't even tickly any more."),
    ('n11', 'narrator', '[softly] And one evening, Whisker came, and sat down next to him. For a long, long time.'),
    ('w1', 'whisker', '[gently] We miss you, up on the wall.'),
    ('t4', 'tiger', "[quietly] I've been busy."),
    ('w2', 'whisker', '[curious] Ooh. Busy doing what?'),
    ('n12', 'narrator', '[whispers] Tiger opened his mouth. [sad] And nothing came out. There was only the bag.'),
    ('w3', 'whisker', '[gently] Can I ask you a funny question? [curious] Have you got the bag? [whispers] Or has the bag got you?'),
    ('n13', 'narrator', "[whispers] Tiger looked up. The bag went this way. And Tiger's head went this way. [surprised] And the bag went that way. And so did Tiger's head!"),
    ('t5', 'tiger', "[crying] I want to go home, Whisker. [small voice] But my paws won't go."),
    ('w4', 'whisker', '[softly] I know, little one. [amused] I had a fish tin, once. An empty one. I licked it for nine days.'),
    ('t6', 'tiger', '[surprised] Nine days?'),
    ('w5', 'whisker', '[chuckles] I missed two birthdays, and a wedding.'),
    ('w6', 'whisker', "[warmly] The sun is going down. I'm going up to see it. [softly] There's a warm place, right next to me."),
    ('n15', 'narrator', '[whispers] Sultan shook the bag. Shake, shake, shake. [breathless] And Tiger pulled... and he pulled... [excited] and he turned around!'),
    ('n16', 'narrator', '[softly] The first night was hard. So Whisker stayed awake, too. [warmly] And the next night was a little bit easier.'),
    ('n17', 'narrator', '[warmly] And then one evening, there was Tiger. Up on the wall, with Megh, and Mithu, and everybody.'),
    ('n18', 'narrator', '[whispers] And the sky was orange again.'),
    ('t7', 'tiger', "[curious] Is there something that always tells you, one more, one more? [playfully] I said, hey, little bag! I'm the boss of my paws! [giggles] And my paws said, hurray!"),
    ('w7', 'whisker', '[amused] I still have that tin, you know. [warmly] I keep a flower in it.'),
])

# ------------------------------------------------------------------ sounds
_sfx0 = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR, lp = SC.SR, SC.lp
    r = self.rng
    if name == 'rustle':                      # a paper bag
        for k in range(7):
            m = int(r.uniform(0.04, 0.09) * SR); tm = np.arange(m) / SR
            s = r.standard_normal(m) - lp(r.standard_normal(m), 2500)
            self.add(self.sfx, t + k * 0.085 + r.uniform(0, 0.03), s * np.exp(-tm * 45), 0.035)
    elif name == 'sparkle':                   # soft rising bells
        for k, f in enumerate((1318, 1568, 1976, 2349, 2637, 3136)):
            m = int(1.2 * SR); tm = np.arange(m) / SR
            s = np.sin(2 * np.pi * f * tm) * np.exp(-tm * 5) + 0.3 * np.sin(2 * np.pi * f * 2.01 * tm) * np.exp(-tm * 8)
            self.add(self.sfx, t + k * 0.16, s * np.clip(tm / 0.01, 0, 1), 0.022)
    else:
        _sfx0(self, t, name)


SC.Mix.sfx_at = _sfx

# ------------------------------------------------------------------ the yellow house
WL, WR_, WT, WB = 300, 780, 600, 1060       # window opening
GY = 1500                                    # where the wall meets the lane
LN = (0.28, 0.2, 0.14)
SUL_AT = (540, WB - 6)
HOLD = (640, 930)                            # where Sultan's paw holds the bag string, between the bars


def house(ctx, x=0, y=0, s=1.0, t=0.0, eve=0.0, s_on=1.0, s_look=(0.0, 0.6), s_smile=0.2, s_brows=0.0, s_paw=0.0,
          s_eye=1.0, s_dx=0.0, s_tilt=0.0):
    rnd = random.Random(21)
    ctx.rectangle(-700, -700, 2480, 2200)
    ctx.set_source(lin_grad(0, 0, 0, GY, [(0, hexc('#f4cd6a')), (1, hexc('#dfa84a'))]))
    ctx.fill()
    for _ in range(40):                                            # plaster patches
        setc(ctx, rnd.choice(['#f8dc8c', '#cf9838', '#e9b852']), 0.35)
        ellipse(ctx, rnd.uniform(-300, 1380), rnd.uniform(-200, GY - 120), rnd.uniform(30, 130), rnd.uniform(14, 50))
        ctx.fill()
    for bx, by in ((120, 380), (176, 404), (900, 1240), (958, 1262), (60, 1180)):   # a few bare bricks
        ctx.rectangle(bx, by, 54, 22)
        setc(ctx, '#c97a52', 0.55)
        ctx.fill()
    ctx.rectangle(-700, GY - 130, 2480, 130)                       # plinth
    fill_stroke(ctx, '#b9793a', 4, LN)
    ctx.rectangle(-700, GY - 130, 2480, 16)
    setc(ctx, '#d79a52')
    ctx.fill()
    # lane paving
    ctx.rectangle(-700, GY, 2480, 1400)
    ctx.set_source(lin_grad(0, GY, 0, GY + 520, [(0, hexc('#8f6a5c')), (1, hexc('#a67c68'))]))
    ctx.fill()
    row, yy = 0, GY + 4
    while yy < GY + 900:
        bh = 44 + row * 7
        bw = 150 + row * 22
        xx = -700 - (row % 2) * bw / 2
        while xx < 1780:
            c = mix(hexc('#a9745c'), hexc(rnd.choice(['#96604c', '#b98468', '#a06a56', '#8c5a4a'])), rnd.random())
            ctx.rectangle(xx + 3, yy + 3, bw - 6, bh - 6)
            setc(ctx, c)
            ctx.fill()
            xx += bw
        yy += bh
        row += 1
    ctx.rectangle(-700, GY, 2480, 70)                              # wall shadow on the lane
    ctx.set_source(lin_grad(0, GY, 0, GY + 70, [(0, (0.15, 0.08, 0.1, 0.4)), (1, (0.15, 0.08, 0.1, 0))]))
    ctx.fill()
    # drainpipe
    ctx.rectangle(958, -700, 36, GY + 690)
    fill_stroke(ctx, '#7d8a8c', 4, LN)
    for py in (300, 820, 1300):
        ctx.rectangle(950, py, 52, 18)
        fill_stroke(ctx, '#5f6a6c', 3, LN)
    # tulsi pot
    poly(ctx, [(80, GY - 20), (200, GY - 20), (184, GY + 70), (96, GY + 70)])
    fill_stroke(ctx, '#b5573a', 4, LN)
    ctx.rectangle(70, GY - 38, 140, 24)
    fill_stroke(ctx, '#c96a48', 4, LN)
    for k in range(9):
        a = -1.2 + k * 0.3 + 0.03 * math.sin(t * 1.3 + k)
        ex, ey = 140 + math.sin(a) * 100, GY - 40 - math.cos(a) * (120 + 30 * (k % 3))
        ctx.move_to(140, GY - 38)
        ctx.line_to(ex, ey)
        setc(ctx, '#3f6b34')
        ctx.set_line_width(5)
        ctx.stroke()
        ellipse(ctx, ex, ey, 22, 13)
        fill_stroke(ctx, '#5f9a48' if k % 2 else '#4f8a3e', 3, LN)
    # shutters
    for sx in (WL - 150, WR_ + 46):
        ctx.rectangle(sx, WT - 30, 104, WB - WT + 60)
        fill_stroke(ctx, '#3f8a7a', 5, LN)
        for k in range(9):
            ctx.move_to(sx + 14, WT + k * 54)
            ctx.line_to(sx + 90, WT + k * 54)
        setc(ctx, (0.1, 0.25, 0.22, 0.6))
        ctx.set_line_width(5)
        ctx.stroke()
    # frame + room
    ctx.rectangle(WL - 46, WT - 46, WR_ - WL + 92, WB - WT + 92)
    fill_stroke(ctx, '#fbf4e2', 6, LN)
    ctx.rectangle(WL, WT, WR_ - WL, WB - WT)
    ctx.set_source(lin_grad(WL, WT, WR_, WB, [(0, hexc('#2c4a52')), (1, hexc('#16282e'))]))
    ctx.fill()
    ctx.save()
    ctx.rectangle(WL, WT, WR_ - WL, WB - WT)
    ctx.clip()
    ctx.set_source(rad_grad(WR_ - 80, WT + 110, 10, 420, [(0, (1, 0.8, 0.45, 0.45 + 0.4 * eve)), (1, (1, 0.7, 0.4, 0))]))
    ctx.paint()
    for k in range(4):                                             # curtain
        xx = WL + k * 30
        ctx.move_to(xx, WT)
        ctx.curve_to(xx + 24 + math.sin(t * 0.8 + k) * 3, WT + 160, xx - 6, WT + 330, xx + 12, WB)
        ctx.line_to(xx - 40, WB)
        ctx.line_to(xx - 40, WT)
        ctx.close_path()
        setc(ctx, '#b8405a' if k % 2 else '#9c3049')
        ctx.fill()
    if s_on > 0.02:
        ctx.push_group()
        ellipse(ctx, SUL_AT[0] + s_dx, WB + 6, 210, 40)
        fill_stroke(ctx, '#c9a23a', 4, LN)
        cat_sit(ctx, SULTAN, SUL_AT[0] + s_dx, SUL_AT[1], 1.02, t, look=s_look, mouth=EP.mouth('sultan', t), brows=s_brows,
                smile=s_smile, eye_open=s_eye * E.blink(t, 0.4), paw_raise=s_paw, tilt=s_tilt, tail=0.3)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(min(1.0, s_on))
    ctx.restore()
    for k in range(6):                                             # iron bars
        bx = WL + (k + 0.5) * (WR_ - WL) / 6
        ctx.rectangle(bx - 7, WT, 14, WB - WT)
        setc(ctx, '#2a2a30')
        ctx.fill()
        ctx.rectangle(bx - 5, WT, 4, WB - WT)
        setc(ctx, (1, 1, 1, 0.16))
        ctx.fill()
    ctx.rectangle(WL - 70, WB + 40, WR_ - WL + 140, 34)           # sill
    fill_stroke(ctx, '#f3e6c8', 5, LN)
    if eve > 0.01:                                                 # evening wash
        ctx.rectangle(-700, -700, 2480, 3300)
        setc(ctx, (0.28, 0.14, 0.3, 0.34 * eve))
        ctx.fill()
        ctx.set_source(rad_grad(540, 830, 60, 760, [(0, (1, 0.78, 0.42, 0.30 * eve)), (1, (1, 0.7, 0.4, 0))]))
        ctx.rectangle(-700, -700, 2480, 3300)
        ctx.fill()


def bag(ctx, x, y, s=1.0, t=0.0, rot=0.0, string=0.0, hx=0.0, hy=0.0, a=1.0):
    """Little paper bag of catnip; (x, y) = bottom centre. string=1 draws a string up to (hx, hy)."""
    if a < 0.05:
        return
    if string > 0.5:
        ctx.move_to(hx, hy)
        ctx.line_to(x, y - 96 * s)
        setc(ctx, '#f3e6c8')
        ctx.set_line_width(4)
        ctx.stroke()
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    ellipse(ctx, 0, 4, 44, 8)
    setc(ctx, (0, 0, 0, 0.2))
    ctx.fill()
    poly(ctx, [(-34, 0), (34, 0), (40, -84), (26, -98), (12, -88), (-2, -100), (-16, -88), (-30, -98), (-40, -84)])
    fill_stroke(ctx, '#cfa46c', 4, LN)
    poly(ctx, [(-34, 0), (-12, 0), (-16, -88), (-30, -98), (-40, -84)])
    setc(ctx, (0.45, 0.3, 0.15, 0.22))
    ctx.fill()
    ctx.move_to(0, -30)                                            # leaf mark
    ctx.curve_to(22, -44, 20, -66, 2, -72)
    ctx.curve_to(-16, -62, -16, -42, 0, -30)
    fill_stroke(ctx, '#5f9a48', 3, LN)
    ctx.move_to(0, -30)
    ctx.line_to(2, -66)
    setc(ctx, LN)
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.restore()


def nip(ctx, x, y, s=1.0, t=0.0, amt=1.0):
    rnd = random.Random(5)
    n = int(26 * max(0.0, amt))
    for k in range(n):
        r = (k / 26) ** 0.6
        a = rnd.uniform(0, 6.28)
        px, py = x + math.cos(a) * r * 62 * s, y + math.sin(a) * r * 16 * s - (1 - r) * 16 * s
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(rnd.uniform(0, 3.14))
        ellipse(ctx, 0, 0, 11 * s, 5.5 * s)
        fill_stroke(ctx, rnd.choice(['#5f9a48', '#7ab35a', '#4f8a3e', '#8cc070']), 2, LN)
        ctx.restore()


def floor(ctx, x=0, y=0, s=1.0, t=0.0):
    """Top-down brick lane (Tiger lies on it and looks at the sky)."""
    rnd = random.Random(9)
    ctx.rectangle(-700, -700, 2480, 3300)
    setc(ctx, '#8a6252')
    ctx.fill()
    bw, bh = 190, 86
    for r in range(-4, 34):
        for c in range(-5, 11):
            col = mix(hexc('#b47c62'), hexc(rnd.choice(['#a0684f', '#c08a6c', '#a87058', '#99604c'])), rnd.random())
            ctx.rectangle(c * bw + (r % 2) * bw / 2 + 4, r * bh + 4, bw - 8, bh - 8)
            setc(ctx, col)
            ctx.fill()
    for _ in range(10):
        ellipse(ctx, rnd.uniform(0, 1080), rnd.uniform(300, 1800), rnd.uniform(30, 70), rnd.uniform(12, 30))
        setc(ctx, (0.35, 0.5, 0.28, 0.25))
        ctx.fill()
    ctx.set_source(rad_grad(540, 1050, 200, 1100, [(0, (1, 0.9, 0.7, 0.16)), (1, (0.2, 0.1, 0.15, 0.3))]))
    ctx.rectangle(-700, -700, 2480, 3300)
    ctx.fill()


PASTEL = [(1.0, 0.78, 0.86), (0.8, 0.86, 1.0), (0.82, 1.0, 0.86), (1.0, 0.95, 0.72), (0.9, 0.82, 1.0), (1.0, 0.86, 0.74)]


def dream(ctx, x=540, y=1000, s=1.0, t=0.0, a=1.0, clouds=0.0):
    """The gentle catnip feeling: soft pastel colours drifting in slow circles, lazy spirals, little twinkles."""
    if a <= 0.02:
        return
    ctx.save()
    ctx.push_group()
    for k in range(8):
        ang = t * (0.35 + 0.05 * k) * (1 if k % 2 else -1) + k * 0.8
        rr = 330 + 110 * math.sin(t * 0.5 + k)
        px, py = x + math.cos(ang) * rr * 1.0, y + math.sin(ang) * rr * 1.5
        c = PASTEL[k % 6]
        ctx.set_source(rad_grad(px, py, 10, 330, [(0, (*c, 0.55)), (1, (*c, 0))]))
        ctx.arc(px, py, 330, 0, 2 * math.pi)
        ctx.fill()
    for k in range(4):                                             # lazy spirals
        cx_, cy_ = x + (-330, 340, -280, 310)[k], y + (-520, -330, 420, 600)[k]
        c = PASTEL[(k * 2 + 1) % 6]
        for i in range(70):
            th = i * 0.2
            r = 5 + th * 10
            px, py = cx_ + math.cos(th + t * (0.9 if k % 2 else -0.9)) * r, cy_ + math.sin(th + t * (0.9 if k % 2 else -0.9)) * r
            (ctx.line_to if i else ctx.move_to)(px, py)
        setc(ctx, (*c, 0.75))
        ctx.set_line_width(12)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    rnd = random.Random(4)
    for k in range(16):                                            # twinkles
        px, py = x + rnd.uniform(-480, 480), y + rnd.uniform(-720, 760)
        tw = max(0.0, math.sin(t * 2.2 + k * 1.7))
        r = 22 * tw
        ctx.move_to(px, py - r)
        for j in range(1, 8):
            aa = j * math.pi / 4
            rr = r if j % 2 == 0 else r * 0.3
            ctx.line_to(px + math.sin(aa) * rr, py - math.cos(aa) * rr)
        ctx.close_path()
        setc(ctx, (1, 1, 0.92, 0.9))
        ctx.fill()
    if clouds > 0.02:                                              # clouds drifting over (their reflection of the sky)
        for k in range(4):
            px = ((t * 46 + k * 420) % 1700) - 300
            py = y + (-640, -260, 330, 640)[k]
            for dx, dy, r in ((-70, 10, 56), (0, -18, 78), (76, 8, 60), (22, 26, 62), (-26, 28, 54)):
                ctx.arc(px + dx, py + dy, r, 0, 2 * math.pi)
            setc(ctx, (1, 1, 1, 0.6 * clouds))
            ctx.fill()
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(min(1.0, a) * 0.8)
    ctx.restore()


def grey(ctx, x=0, y=0, s=1.0, t=0.0, a=0.0):
    """Drain the colour out of everything drawn so far (a = 0..1)."""
    if a <= 0.01:
        return
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_HSL_SATURATION)
    ctx.rectangle(-3000, -3000, 8000, 8000)
    setc(ctx, (0.5, 0.5, 0.5, min(1.0, a)))
    ctx.fill()
    ctx.restore()
    ctx.rectangle(-3000, -3000, 8000, 8000)
    setc(ctx, (0.42, 0.44, 0.5, 0.16 * min(1.0, a)))
    ctx.fill()


def leash(ctx, x, y, s=1.0, t=0.0, x1=0.0, y1=0.0, a=0.0, sag=60.0):
    """A faint leash from (x, y) to (x1, y1)."""
    if a <= 0.02:
        return
    mx, my = (x + x1) / 2 + sag * 0.5, (y + y1) / 2 + sag
    for w, col in ((11, (0.25, 0.12, 0.1, 0.55 * a)), (6, (0.86, 0.3, 0.28, 0.9 * a))):
        ctx.move_to(x, y)
        ctx.curve_to(mx, my, mx, my, x1, y1)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()


def thinkb(ctx, x, y, s=1.0, t=0.0, a=1.0, mode='bag', flip=1):
    """Thought bubble rising from (x, y)."""
    if a <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.push_group()
    for k, (dx, dy, r) in enumerate(((0, 0, 11), (flip * 20, -34, 17))):
        ctx.arc(dx, dy, r, 0, 2 * math.pi)
        fill_stroke(ctx, '#fffaf0', 4)
    cx_, cy_ = flip * 70, -170
    for dx, dy, r in ((-80, 10, 70), (0, -30, 96), (84, 6, 72), (10, 40, 84), (-40, 44, 70), (56, 46, 66)):
        ctx.arc(cx_ + dx, cy_ + dy, r + 4, 0, 2 * math.pi)
    setc(ctx, LINE)
    ctx.fill()
    for dx, dy, r in ((-80, 10, 70), (0, -30, 96), (84, 6, 72), (10, 40, 84), (-40, 44, 70), (56, 46, 66)):
        ctx.arc(cx_ + dx, cy_ + dy, r, 0, 2 * math.pi)
    setc(ctx, '#fffaf0')
    ctx.fill()
    if mode == 'bag':
        bag(ctx, cx_, cy_ + 66, 1.25 + 0.05 * math.sin(t * 3), t)
    else:                                                          # the river, and Megh
        for j in range(3):
            ctx.move_to(cx_ - 110, cy_ + 34 + j * 22)
            for i in range(1, 12):
                ctx.line_to(cx_ - 110 + i * 20, cy_ + 34 + j * 22 + 7 * math.sin(i * 1.3 + t * 3 + j))
            setc(ctx, '#6fb0e0')
            ctx.set_line_width(7)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
        draw_head(ctx, MEGH, cx_, cy_ - 34, 0.42, eye_open=1.0, look=(0, 0.1), smile=0.9)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(min(a, 1.0))
    ctx.restore()


PROPS.update(house=house, bag=bag, nip=nip, floor=floor, dream=dream, grey=grey, leash=leash, thinkb=thinkb)


# ------------------------------------------------------------------ helpers
class R(X):
    """X actor whose function may also return rot (radians, about the cat's middle)."""

    def draw(self, ctx, tl, tg, d, ep):
        st = dict(self.fn(tl, d))
        rot = st.pop('rot', 0.0)
        ctx.save()
        if rot:
            px, py = st['x'], st['y'] - 105 * self.scale * CAST[self.char]['size']
            ctx.translate(px, py)
            ctx.rotate(rot)
            ctx.translate(-px, -py)
        X(self.char, lambda tl_, d_: st, self.scale, **self.kw).draw(ctx, tl, tg, d, ep)
        ctx.restore()


_LT = {}


def L0(shot, lid, k=0.0):
    if (shot, lid) not in _LT:
        s = next(x for x in EP.shots if x.name == shot)
        _LT[(shot, lid)] = (EP.L[lid]['at'] - s.start, EP.L[lid]['dur'])
    a, dur = _LT[(shot, lid)]
    return a + k * dur


def at(shot, lid, k=0.0, plus=0.0):
    return lambda: L0(shot, lid, k) + plus


CAT = 1.16
GROUND = 1665
TG = (600, GROUND)               # Tiger under the window
WH = (330, GROUND + 4)           # Whisker beside Tiger
HB = dict(set='alley', props=False, puddle_on=False, wet=0.3, rays=0.0)
DAY = (1.04, 1.0, 0.93)
MORN = (1.0, 1.0, 1.0)
EVE = (1.03, 0.97, 0.94)
HCAM = (540, 1130, 1.0)
UP = (-0.15, -0.9)               # Tiger looking up at the window


def HOUSE(**k):
    return ('house', 0, 0, 1.0, k)


def GREY(a):
    return ('grey', 0, 0, 1.0, dict(a=a))


def swing(tl, d, amp=16, w=2.2):
    return amp * math.sin(tl * w)


def DANGLE(amp=16, w=2.2, show=1):
    return ('bag', lambda tl, d: HOLD[0] + 60 + swing(tl, d, amp, w), lambda tl, d: HOLD[1] + 210 - abs(swing(tl, d, amp, w)) * 0.2, 0.95,
            dict(string=1, hx=HOLD[0] + 26, hy=HOLD[1], rot=lambda tl, d: -swing(tl, d, amp, w) * 0.012, show=show))


def T_(**k):
    k.setdefault('look', UP)
    k.setdefault('at', TG)
    return Actor('tiger', 'sit', scale=CAT, **k)


def W_(**k):
    k.setdefault('look', (0.7, 0.1))
    k.setdefault('eye', 0.75)
    return Actor('whisker', 'sit', at=WH, scale=CAT * 0.92, **k)


# 0 cold open: the small bag, and who tells whom
follow_bag = lambda amp, w: (lambda tl, d: (0.9 * math.sin(tl * w), -0.75))
EP.shot('cold1', lines=['co1', 'co2'], pre=0.5, gap=0.4, post=0.3, tint=EVE, music='playful', **HB, cam=move((HOLD[0] + 20, 1000, 1.9), (590, 1080, 1.3)),
        props_back=[HOUSE(eve=0.5, s_look=(0.3, 0.85), s_smile=0.7, s_eye=0.6, s_paw=0.9)], props_front=[DANGLE(22, 2.2)],
        actors=[T_(look=follow_bag(22, 2.2), eye=1.1, tail=0.4)])
EP.shot('cliffhanger', lines=['co3'], pre=0.3, post=1.2, tint=EVE, music='tension', **HB, cam=move((580, 1200, 1.2), (TG[0], 1400, 1.9)),
        props_back=[HOUSE(eve=0.5, s_look=(0.3, 0.85), s_smile=0.8, s_eye=0.6, s_paw=0.9)], props_front=[DANGLE(22, 2.2)],
        actors=[T_(look=lambda tl, d: (0.9 * math.sin(tl * 2.2), -0.75) if tl < L0('cliffhanger', 'co3', 0.55) else (0.0, 0.9), eye=1.05,
                   brows=lambda tl, d: -0.9 * smooth((tl - L0('cliffhanger', 'co3', 0.5)) / 0.6), smile=-0.3, tail=0.2,
                   paw_raise=lambda tl, d: 0.25 * abs(math.sin(tl * 9)) * smooth((tl - L0('cliffhanger', 'co3', 0.7)) / 0.3))])
intro_slot(EP, tint=DAY, **HB, props_back=[HOUSE()])

# 1 title: the yellow house, Sultan at his window, Tiger looking up
EP.shot('title', dur=4.4, tint=DAY, music='intro', **HB, cam=move((540, 690, 0.8), (540, 715, 0.84)),
        props_back=[HOUSE(s_look=(0.2, 0.7), s_smile=0.4)], props_front=[DANGLE(10, 1.6)],
        actors=[T_(tail=lambda tl, d: 0.5 + 0.3 * math.sin(tl * 3), smile=0.3, eye=1.05)])

# 2 the little paper bag comes out through the bars
def bag_fall(tl, d):
    t0 = L0('gift', 'n1', 0.78)
    k = min(max((tl - t0) / 0.75, 0), 1)
    if k <= 0:
        return 700, WB + 40
    if k < 0.3:
        return 700 + 70 * (k / 0.3), WB + 40 - 30 * math.sin(k / 0.3 * math.pi)
    q = (k - 0.3) / 0.7
    return 770 + 40 * q, lerp(WB + 40, GROUND + 6, q * q)


EP.shot('gift', lines=['n1'], pre=0.5, post=0.8, tint=DAY, **HB, cam=move(HCAM, (560, 1150, 1.08)),
        sfx=[(at('gift', 'n1', 0.78), 'rustle'), (at('gift', 'n1', 0.78, 0.75), 'thud')],
        props_back=[HOUSE(s_on=ease(0, 1, 0.4, 1.2), s_look=lambda tl, d: (0.3, 0.6) if tl < L0('gift', 'n1', 0.7) else (0.6, 0.9),
                          s_smile=0.5, s_paw=lambda tl, d: pulse(tl, L0('gift', 'n1', 0.7), 0.9))],
        props_front=[('bag', lambda tl, d: bag_fall(tl, d)[0], lambda tl, d: bag_fall(tl, d)[1], 0.95,
                      dict(show=lambda tl, d: 1 if tl > L0('gift', 'n1', 0.45) else 0))],
        actors=[Actor('tiger', 'sit', at=(360, GROUND), scale=CAT, tail=0.5, mood='alert',
                      look=lambda tl, d: (0.2, -0.9) if tl < L0('gift', 'n1', 0.9) else (0.8, 0.5))])

# 3 "A gift. It's called catnip. Try it."
EP.shot('try', lines=['s1'], pre=0.4, post=0.5, tint=DAY, **HB, cam=move((540, 880, 1.5), (540, 870, 1.65)),
        props_back=[HOUSE(s_look=(0.3, 0.8), s_smile=0.8, s_eye=0.8, s_tilt=0.06,
                          s_paw=lambda tl, d: 0.8 * pulse(tl, 0.4, 1.4))])

# 4 Tiger sniffs, then rolls in it
BAGX = 760


def t_sniff(tl, d):
    a = L0('sniff', 'n2', 0.42)
    if tl < 1.0:
        return dict(x=lerp(300, 560, smooth(tl / 1.0)), y=GROUND, pose='walk', face=1, phase=tl * 7, head_down=0.3)
    if tl < a:
        return dict(x=560, y=GROUND, pose='walk', face=1, phase=0, head_down=0.75 + 0.1 * math.sin(tl * 12), tail_up=0.9)
    k = min((tl - a) / 2.4, 1.0)
    return dict(x=560 + 90 * math.sin(k * math.pi * 2) * 0.5 + 60 * k, y=GROUND + 10, rot=smooth(k) * 2 * math.pi, smile=1.0,
                eye=0.5, look=(0, -0.2), paw_raise=0.5 + 0.4 * math.sin(tl * 6), tail=0.9, blink=False)


EP.shot('sniff', lines=['n2'], pre=0.9, post=1.2, tint=DAY, music='playful', **HB, cam=move((600, 1420, 1.45), (620, 1400, 1.55)),
        sfx=[(0.1, 'footsteps'), (1.0, 'rustle'), (at('sniff', 'n2', 0.42), 'sparkle'), (at('sniff', 'n2', 0.42, 0.5), 'purr')],
        props_back=[HOUSE(s_on=0), ('bag', BAGX + 60, GROUND + 4, 0.95, dict(rot=1.45)), ('nip', BAGX - 60, GROUND + 6, 1.2)],
        props_front=[('dream', 600, 1400, 0.8, dict(a=lambda tl, d: 0.6 * smooth((tl - L0('sniff', 'n2', 0.42)) / 1.5)))],
        actors=[R('tiger', t_sniff, CAT)])

# 5 soft and swirly and wonderful (seen from above; Tiger on the bricks, the clouds drifting over)
def t_high(tl, d):
    return dict(x=540, y=1330, rot=0.22 * math.sin(tl * 1.1), smile=1.0, eye=0.45 + 0.15 * math.sin(tl * 0.9), look=(0.3 * math.sin(tl * 0.7), -0.3),
                paw_raise=0.5 + 0.45 * math.sin(tl * 2.4), tail=0.6 + 0.3 * math.sin(tl * 1.7), blink=False,
                mouth=0.35 + 0.3 * abs(math.sin(tl * 5.2)), talk=False)


EP.shot('high', lines=['n3'], pre=0.5, post=0.6, tint=(1.03, 1.0, 1.0), **HB,
        cam=FnCam(lambda tl, d: (540 + 22 * math.sin(tl * 0.7), 1000 + 18 * math.cos(tl * 0.55), 1.0 + 0.1 * smooth(tl / d))),
        sfx=[(0.2, 'sparkle'), (2.6, 'giggle'), (4.6, 'sparkle'), (5.6, 'giggle')],
        props_back=[('floor', 0, 0, 1.0), ('nip', 330, 1420, 1.3, dict(amt=0.6)), ('nip', 760, 1200, 1.1, dict(amt=0.4))],
        props_front=[('dream', 540, 1000, 1.0, dict(a=ease(0.7, 1.0, 0, 1.5), clouds=ease(0.2, 1.0, 1.0, 4.0)))],
        actors=[R('tiger', t_high, 1.9)])

# 6 the next morning: "Is there more?"
def t_back(tl, d):
    k = min(tl / 1.3, 1.0)
    if k < 1:
        return dict(x=lerp(1250, TG[0], k), y=GROUND, pose='run', face=-1)
    return dict(x=TG[0], y=GROUND, look=UP, smile=0.7, eye=1.1, mood='alert', tail=0.5 + 0.4 * math.sin(tl * 7),
                paw_raise=0.6 * smooth((tl - L0('more', 't1')) / 0.3))


EP.shot('more', lines=['n4', 't1'], pre=0.7, gap=0.3, post=0.5, tint=MORN, fade=True, **HB,
        cam=move(HCAM, (560, 1160, 1.12)), sfx=[(0.1, 'footsteps')],
        props_back=[HOUSE(s_look=(0.3, 0.8), s_smile=0.3, s_eye=0.7)],
        actors=[X('tiger', t_back, CAT)])

# 7 a little more, then a little less
EP.shot('less', lines=['n5'], pre=0.4, post=0.6, tint=MORN, **HB, cam=move((640, 1440, 1.6), (650, 1450, 1.8)),
        sfx=[(0.3, 'rustle'), (at('less', 'n5', 0.55), 'rustle')],
        props_back=[HOUSE(s_on=0),
                    ('nip', 740, GROUND + 6, 1.1, dict(amt=lambda tl, d: 0.55 - 0.3 * smooth((tl - L0('less', 'n5', 0.5)) / 0.5)
                                                       - 0.2 * smooth((tl - L0('less', 'n5', 1.0)) / 0.8)))],
        actors=[Actor('tiger', 'walk', at=(580, GROUND), scale=CAT, face=1,
                      head_down=lambda tl, d: 0.7 + 0.1 * math.sin(tl * 10), tail_up=0.5)])

# 8 Sultan makes Tiger beg
def t_tricks(tl, d):
    a, D = L0('tricks', 's2'), L0('tricks', 's2', 1.0) - L0('tricks', 's2')
    r0, f0 = a + 0.36 * D, a + 0.75 * D
    if tl < r0:
        return dict(x=TG[0], y=GROUND - hop(tl, a + 0.05 * D, 0.35, 40), look=UP, smile=0.5, eye=1.1,
                    paw_raise=0.9 * smooth((tl - a - 0.1 * D) / 0.3), tail=0.6)
    if tl < r0 + 1.3:
        k = (tl - r0) / 1.3
        return dict(x=TG[0] - 40 * math.sin(k * math.pi), y=GROUND + 6, rot=-smooth(k) * 2 * math.pi, look=(0, -0.3), smile=0.4, tail=0.6)
    if tl < f0:
        return dict(x=TG[0], y=GROUND, look=UP, smile=0.5, eye=1.1, tail=0.6)
    k = (tl - f0) / 1.1
    if k < 1:
        return dict(x=lerp(TG[0], 1250, k), y=GROUND, pose='run', face=1)
    if k < 2:
        return dict(x=lerp(1250, TG[0], k - 1), y=GROUND, pose='run', face=-1)
    return dict(x=TG[0], y=GROUND, look=UP, smile=0.6, eye=1.1, tail=lambda tl_, d_: 0.5 + 0.4 * math.sin(tl_ * 8))


def cap_fetch(tl, d):
    f0 = L0('tricks', 's2', 0.75)
    k = (tl - f0) / 1.1
    if k < 1:
        return 2000, 0
    if k < 2:
        return lerp(1250, TG[0], k - 1) - 112, GROUND - 118
    return TG[0] - 90, GROUND + 14


EP.shot('tricks', lines=['n6', 's2'], pre=0.4, gap=0.6, post=2.3, tint=MORN, **HB,
        cam=move((560, 1160, 1.08), (560, 1150, 1.0)),
        sfx=[(at('tricks', 's2', 0.36), 'whoosh'), (at('tricks', 's2', 0.75), 'footsteps'), (at('tricks', 's2', 0.75, 2.2), 'tink')],
        props_back=[HOUSE(s_look=(0.3, 0.85), s_smile=0.7, s_eye=0.6, s_brows=0.3, s_paw=0.9, s_tilt=0.05)],
        props_front=[DANGLE(22, 2.6), ('cap', lambda tl, d: cap_fetch(tl, d)[0], lambda tl, d: cap_fetch(tl, d)[1], 1.5)],
        actors=[R('tiger', t_tricks, CAT)])

# 9 Megh: the river
EP.shot('megh', lines=['g1', 't2'], pre=1.0, gap=0.5, post=0.7, tint=DAY, music='sad', fade=True, **HB,
        cam=move((620, 1200, 1.12), (640, 1220, 1.2)), sfx=[(0.1, 'footsteps')],
        props_back=[HOUSE(s_look=(0.2, 0.7), s_smile=0.5, s_eye=0.6, s_paw=0.9)], props_front=[DANGLE(8, 1.4), GREY(0.15)],
        actors=[T_(at=(480, GROUND), tail=0.3, eye=1.0),
                Actor('megh', 'walk', at=(1250, GROUND + 10), to=(830, GROUND + 10), move=(0.1, 1.3), scale=CAT, look=(-0.8, -0.1),
                      smile=lambda tl, d: 0.7 - 1.0 * smooth((tl - L0('megh', 't2', 1.0)) / 0.5),
                      brows=lambda tl, d: -0.5 * smooth((tl - L0('megh', 't2', 1.0)) / 0.5), tail=0.6)])

# 10 Mithu: bottle cap
EP.shot('mithu', lines=['m1', 't3'], pre=0.5, gap=0.5, post=1.6, tint=DAY, **HB,
        cam=move((640, 1220, 1.2), (640, 1230, 1.26)), sfx=[(0.2, 'tink'), (at('mithu', 't3', 1.0, 0.5), 'footsteps')],
        props_back=[HOUSE(s_look=(0.2, 0.7), s_smile=0.5, s_eye=0.6, s_paw=0.9)],
        props_front=[DANGLE(8, 1.4), ('cap', 720, GROUND + 22, 1.5), GREY(0.3)],
        actors=[T_(at=(480, GROUND), tail=0.2, eye=0.95, brows=-0.2),
                X('mithu', lambda tl, d: (dict(x=850, y=GROUND + 10, look=(-0.8, -0.1), smile=0.9 - 1.2 * smooth((tl - L0('mithu', 't3', 0.9)) / 0.4),
                                               brows=-0.6 * smooth((tl - L0('mithu', 't3', 0.9)) / 0.4), tail=0.7,
                                               paw_raise=0.5 * pulse(tl, 0.2, 0.8))
                                          if tl < L0('mithu', 't3', 1.0) + 0.6 else
                                          dict(x=850 + 150 * (tl - L0('mithu', 't3', 1.0) - 0.6), y=GROUND + 10, pose='walk', face=1,
                                               tail_up=0.2, head_down=0.35)), CAT)])

# 11 by the end of the week: days pass, the colour drains
days = lambda tl, d: 0.5 - 0.5 * math.cos(tl * 2 * math.pi / 3.2)
EP.shot('week', lines=['n8', 'n9'], pre=0.5, gap=0.4, post=1.0, tint=MORN, fade=True, **HB,
        cam=move((540, 1160, 1.08), (550, 1230, 1.2)),
        props_back=[HOUSE(eve=days, s_on=lambda tl, d: 1.0 if (tl % 6.4) < 3.6 else 0.0, s_look=(-0.6, 0.1), s_smile=0.0, s_eye=0.5)],
        props_front=[GREY(ease(0.3, 0.7)), ('thinkb', TG[0] - 70, GROUND - 150, 0.9, dict(a=lambda tl, d: smooth((tl - L0('week', 'n9', 0.0)) / 0.8)))],
        actors=[Actor('tiger', 'curl', at=(TG[0] - 20, GROUND), scale=CAT, eye=0.8, head_lift=0.6, look=(0.1, -0.9))])

# 13 one evening, Whisker comes and sits, for a long time
EV = dict(eve=0.75)
EP.shot('arrive', lines=['n11'], pre=0.6, post=1.3, tint=EVE, music='calm', fade=True, **HB,
        cam=move(HCAM, (520, 1200, 1.14)), sfx=[(0.3, 'footsteps')],
        props_back=[HOUSE(**EV, s_look=(0.0, 0.7), s_smile=0.4, s_eye=0.6)], props_front=[DANGLE(6, 1.2), GREY(0.6)],
        actors=[Actor('whisker', 'walk', at=(-160, WH[1]), to=WH, move=(0.3, 2.6), scale=CAT * 0.92, look=(0.0, 0.0), eye=0.7),
                T_(tail=0.1, eye=0.85, brows=-0.2)])

# 14 "You haven't been on the wall all week." / "I've been busy." / "With what?"
TWO = (470, 1400, 1.45)
EP.shot('wall_q', lines=['w1', 't4', 'w2'], pre=0.6, gap=0.4, post=0.5, tint=EVE, **HB,
        cam=move(TWO, (480, 1390, 1.55)),
        props_back=[HOUSE(**EV, s_on=0)], props_front=[GREY(0.5)],
        actors=[W_(look=lambda tl, d: (0.0, 0.0) if tl < 0.5 else (0.7, 0.1)),
                T_(tail=0.1, brows=-0.2, look=lambda tl, d: (-0.7, -0.1) if L0('wall_q', 't4') - 0.2 < tl < L0('wall_q', 't4', 1.0) + 0.3 else UP)])

# 15 Tiger opens a mouth to answer, and can't
EP.shot('nothing', lines=['n12'], pre=0.4, post=0.6, tint=EVE, **HB,
        cam=move((TG[0], 1400, 2.0), (TG[0], 1390, 2.3)),
        props_back=[HOUSE(**EV, s_on=0)], props_front=[GREY(0.5)],
        actors=[T_(tail=0.1, talk=False, mouth=lambda tl, d: 0.6 * pulse(tl, L0('nothing', 'n12', 0.02), L0('nothing', 'n12', 0.3) - L0('nothing', 'n12', 0.0)),
                   look=lambda tl, d: (-0.6, -0.1) if tl < L0('nothing', 'n12', 0.4) else (0.0, 0.8),
                   brows=lambda tl, d: -0.7 * smooth((tl - L0('nothing', 'n12', 0.3)) / 0.8), smile=-0.3,
                   head_dy=lambda tl, d: 10 * smooth((tl - L0('nothing', 'n12', 0.45)) / 1.0))])

# 16 "Who has whom now?"
EP.shot('whom', lines=['w3'], pre=0.5, post=0.7, tint=EVE, **HB,
        cam=move((WH[0] + 30, 1380, 2.0), (WH[0] + 30, 1370, 2.3)),
        props_back=[HOUSE(**EV, s_on=0)], props_front=[GREY(0.6)],
        actors=[W_(smile=0.2, eye=0.85, tilt=0.05)])

# 17 Sultan dangles the bag between the bars, smirking; and there is the leash
EP.shot('smirk', lines=['n13'], pre=0.4, post=1.0, tint=EVE, **HB,
        cam=move((580, 1060, 1.3), (590, 1010, 1.42)), sfx=[(0.3, 'rustle'), (at('smirk', 'n13', 0.6), 'rustle')],
        props_back=[HOUSE(**EV, s_look=(0.3, 0.9), s_smile=0.9, s_eye=0.55, s_brows=0.4, s_paw=0.9, s_tilt=0.07)],
        props_front=[DANGLE(24, 3.0), GREY(0.5),
                     ('leash', lambda tl, d: HOLD[0] + 60 + swing(tl, d, 24, 3.0), HOLD[1] + 205, 1.0,
                      dict(x1=TG[0], y1=GROUND - 235, a=lambda tl, d: 0.9 * smooth((tl - L0('smirk', 'n13', 0.75)) / 1.2), sag=40))],
        actors=[T_(tail=0.1, eye=1.1, brows=-0.6, smile=-0.3, mood='alert', look=lambda tl, d: (0.95 * math.sin(tl * 3.0), -0.75),
                   head_dx=lambda tl, d: 9 * math.sin(tl * 3.0))])

# 18 heart to heart: the fish tin
EP.shot('hard', lines=['t5'], pre=0.5, post=0.5, tint=EVE, music='sad', **HB, cam=move((TG[0], 1400, 2.0), (TG[0], 1390, 2.25)),
        props_back=[HOUSE(**EV, s_on=0)], props_front=[tear('tiger', TG, scale=CAT, a=ease(0, 1, 1.2, 2.2)), GREY(0.45)],
        actors=[T_(tail=0.05, head_dy=0, look=ease_look((-0.7, -0.2), (0.0, 0.8), 2.0, 2.8), **SAD)])
EP.shot('tin', lines=['w4'], pre=0.3, post=0.5, tint=EVE, **HB, cam=move((WH[0] + 30, 1380, 1.9), (WH[0] + 30, 1370, 2.15)),
        props_back=[HOUSE(**EV, s_on=0)], props_front=[GREY(0.4)],
        actors=[W_(smile=0.6, eye=0.8, brows=ease(-0.6, 0.0, 1.5, 2.5), look=ease_look((0.7, 0.1), (0.1, -0.5), 2.5, 3.5))])
EP.shot('ninedays', lines=['t6', 'w5'], pre=0.3, gap=0.4, post=0.8, tint=EVE, music='playful', **HB, cam=move((480, 1390, 1.5), (470, 1390, 1.62)),
        props_back=[HOUSE(**EV, s_on=0)], props_front=[GREY(0.3)],
        actors=[W_(smile=1.0, eye=0.7, tilt=giggle(0.04, 6)),
                T_(tail=0.3, look=(-0.7, -0.1), brows=-0.4, smile=lambda tl, d: 1.1 * smooth((tl - L0('ninedays', 'w5', 0.4)) / 0.5))])

# 20 "I am going up to the wall for the sunset. You can come, or not."
def w_go(tl, d):
    a = L0('invite', 'w6', 1.0) + 0.3
    if tl < a:
        return dict(x=WH[0], y=WH[1], look=(0.7, 0.1) if tl > L0('invite', 'w6', 0.6) else (0.2, -0.6), eye=0.8, smile=0.3)
    return dict(x=WH[0] - 85 * (tl - a), y=WH[1], pose='walk', face=-1)


EP.shot('invite', lines=['w6'], pre=0.5, post=1.3, tint=EVE, **HB, cam=move((500, 1240, 1.18), (500, 1200, 1.1)),
        props_back=[HOUSE(**EV, s_look=(0.0, 0.8), s_smile=0.7, s_eye=0.6, s_paw=0.9)], props_front=[DANGLE(10, 1.6), GREY(0.4)],
        actors=[X('whisker', w_go, CAT * 0.92), T_(tail=0.2, brows=-0.4, look=lambda tl, d: (-0.7, -0.2) if tl < L0('invite', 'w6', 1.0) else UP)])

# 21 Sultan shakes the bag. It takes every bit of Tiger to turn around.
def turn_t():
    return L0('turn', 'n15', 0.84)


def t_turn(tl, d):
    a = turn_t()
    if tl < a:
        j = 3.0 * math.sin(tl * 31) * smooth((tl - 0.3) / 1.0)
        return dict(x=TG[0] + j, y=GROUND, look=UP if tl < a - 0.9 else (-0.5, 0.3), brows=-0.8, smile=-0.4, eye=1.0 if tl < a - 0.9 else 0.3, tail=0.05,
                    paw_raise=0.25 * smooth((tl - L0('turn', 'n15')) / 0.6), mood='alert')
    return dict(x=TG[0] - 105 * (tl - a), y=GROUND, pose='walk', face=-1, head_down=0.35 * (1 - smooth((tl - a) / 2.0)), tail_up=0.3 + 0.5 * smooth((tl - a) / 2.5))


def leash_end(tl, d):
    a = turn_t()
    return (TG[0] - 105 * max(0.0, tl - a) - (60 if tl > a else 0), GROUND - (235 if tl < a else 150))


EP.shot('turn', lines=['n15'], pre=0.6, post=2.6, tint=EVE, music='tension', **HB,
        cam=move((520, 1180, 1.08), (470, 1200, 1.04)),
        sfx=[(0.2, 'rustle'), (0.7, 'rustle'), (1.2, 'rustle'), (lambda: turn_t() + 0.9, 'tink'), (lambda: turn_t() + 0.1, 'footsteps')],
        props_back=[HOUSE(**EV, s_look=(0.2, 0.9), s_eye=0.7, s_paw=0.9,
                          s_smile=lambda tl, d: 0.9 - 1.5 * smooth((tl - turn_t() - 0.6) / 0.8),
                          s_brows=lambda tl, d: 0.4 - 1.2 * smooth((tl - turn_t() - 0.6) / 0.8))],
        props_front=[('bag', lambda tl, d: HOLD[0] + 60 + swing(tl, d, 34 if tl < turn_t() + 0.8 else 6, 5.0),
                      HOLD[1] + 206, 0.95, dict(string=1, hx=HOLD[0] + 26, hy=HOLD[1])),
                     GREY(lambda tl, d: 0.4 - 0.2 * smooth((tl - turn_t()) / 2.5)),
                     ('leash', lambda tl, d: HOLD[0] + 60 + swing(tl, d, 34 if tl < turn_t() + 0.8 else 6, 5.0), HOLD[1] + 205, 1.0,
                      dict(x1=lambda tl, d: leash_end(tl, d)[0], y1=lambda tl, d: leash_end(tl, d)[1],
                           a=lambda tl, d: 0.9 * (1 - smooth((tl - turn_t() - 0.5) / 0.5)),
                           sag=lambda tl, d: 40 * (1 - smooth((tl - turn_t()) / 0.8))))],
        actors=[Actor('whisker', 'walk', at=(WH[0] - 60, WH[1]), to=(-200, WH[1]), move=(0.0, 5.5), scale=CAT * 0.92, face=-1),
                X('tiger', t_turn, CAT)])

# 22 hard for a few days, then less hard (the alley at night, Whisker close by)
EP.shot('days', lines=['n16'], pre=0.6, post=0.8, tod='night', set='alley', puddle_on=False, wet=0.3, rays=0.0, music='home', fade=True,
        cam=move((440, 1640, 1.5), (430, 1620, 1.62)),
        props_front=[GREY(ease(0.5, 0.2))],
        actors=[Actor('whisker', 'sit', at=(560, 1800), scale=0.9, look=(-0.7, 0.3), eye=0.7, smile=0.3),
                Actor('tiger', 'curl', at=(330, 1790), scale=0.92, head_lift=lambda tl, d: 0.6 * (1 - smooth((tl - L0('days', 'n16', 0.6)) / 1.2)),
                      eye=lambda tl, d: 0.9 * (1 - smooth((tl - L0('days', 'n16', 0.6)) / 1.5)), look=(-0.5, -0.8))])

# 23 the fourth evening, on the wall; the colours come back
WCAT = 0.96
WALL = ('bwall', 0, 0, 1.0)
colour = lambda tl, d: 0.45 * (1 - smooth((tl - L0('sunset', 'n18') + 0.6) / 1.8))


def wall_cats(tsmile=0.9):
    return [Actor('whisker', 'sit', at=(170, WALLTOP), scale=WCAT, look=(0.4, -0.4), eye=0.7, smile=0.4),
            Actor('megh', 'sit', at=(420, WALLTOP), scale=WCAT, look=(0.3, -0.5), smile=0.8, tilt=-0.08),
            Actor('mithu', 'sit', at=(770, WALLTOP), scale=WCAT, look=(-0.3, -0.5), smile=0.9, tilt=0.08, tail=0.6),
            Actor('tiger', 'sit', at=(595, WALLTOP), scale=WCAT * 1.08, look=(0, -0.5), smile=tsmile, tail=0.7, eye=1.05)]


EP.shot('sunset', lines=['n17', 'n18'], pre=0.6, gap=0.5, post=0.8, tod='sunset', props=False, puddle_on=False, wet=0.3, fade=True,
        rays=lambda tl, d: 0.05 + 0.2 * smooth((tl - L0('sunset', 'n18')) / 1.5),
        cam=move((540, 1200, 1.5), (540, 1020, 1.12)), sfx=[(at('sunset', 'n18', 0.2), 'sparkle')],
        props_back=[WALL], props_front=[GREY(colour)],
        actors=wall_cats(ease(0.3, 1.0, 2.0, 6.0)))

# 24 Tiger, to the children
EP.shot('boss', lines=['t7'], pre=0.5, post=4.2, tod='sunset', props=False, puddle_on=False, wet=0.3, rays=0.25, music='home',
        cam=move((595, WALLTOP - 110, 1.9), (580, 1080, 1.35)), props_back=[WALL],
        actors=wall_cats()[:-1] + [Actor('tiger', 'sit', at=(595, WALLTOP), scale=WCAT * 1.08, look=EYES, smile=1.0, brows=-0.2, tail=0.7, eye=1.0,
                                         paw_raise=lambda tl, d: 0.8 * smooth((tl - L0('boss', 't7', 0.75)) / 0.3))])
story_end(EP, 't7')
# 25 the closing card
EP.shot('end', lines=['w7'], pre=1.0, post=3.5, tod='sunset', props=False, puddle_on=False, wet=0.3, rays=0.25, music='wise',
        cam=move((540, 1020, 1.12), (540, 960, 1.0)), props_back=[WALL], actors=wall_cats())
soften(EP, 'gift', 'sniff', 'less', 'tricks', 'week')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('mithu', 'ninedays', 'less', 'nothing'), hold={'boss': 2.2, 'end': 1.8})

EP.build()
for _s in EP.shots:
    _s.sfx = [(t() if callable(t) else t, n) for t, n in _s.sfx]
