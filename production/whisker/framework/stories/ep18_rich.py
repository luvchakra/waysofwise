"""Episode 18: The Fish Thief Who Got Tucked In (was: Whoever Knows Enough Is Rich) (enough). Remade 2026-12-22 like season 1: a thin stranger takes the last half
fish, Tiger feels poor, and the two of them find out what they've got. Voices: ElevenLabs (tts='eleven').
The ginger tom, the full moon, the washing line and Sultan's window are episode props, registered here only."""
import random
import numpy as np
from whisker.engine import *
from whisker.remake import *
import whisker.engine as E

S = SPOTS
EP = Episode(
    id='ep18', title='The Fish Thief Who Got Tucked In',
    nugget='Half a fish, a whole moon. Yum!',
    source='Tao Te Ching, chapter 33, and the Zen tale of Ryokan and the moon', tod='night', rain=False, seed=18, rules=True, tts='eleven')

GINGER = dict(body='#b85a26', shade='#8a3e18', light='#de8a4c', white='#efd6b0',
              eye='#ffe84a', ear='#d39484', stripe='#7a3210', notch=True, eye_size=0.95,
              head=0.94, line=(0.2, 0.09, 0.04), thin=0.76)
E.CAST['ginger'] = dict(pal=GINGER, voice='bruno', size=0.92, sub='#ffc9a0')

EP.lines([
    ('co1', 'narrator', '[whispers] It was the middle of the night. Everybody was asleep. And somebody was creeping down the lane.'),
    ('co2', 'narrator', "[whispers] He came closer. And closer. And he sniffed... at Tiger's breakfast!"),
    ('co3', 'tiger', '[gasps] Thief! Whisker, wake up!'),
    ('co4', 'narrator', '[playful] And Whisker opened one eye. And then he did something that Tiger could NOT believe.'),
    ('n1', 'narrator', '[softly] The stranger was a ginger cat. He was as thin as a broom. And he was shivering all over.'),
    ('w1', 'whisker', "[gently] Hello. You've come a long way, haven't you? [softly] When did you last eat?"),
    ('g1', 'ginger', "[gruffly] I don't remember."),
    ('n2', 'narrator', '[softly] So Whisker pushed the fish across to him. It was only half a fish. And it was all they had.'),
    ('w2', 'whisker', "[kindly] Go on. It's yours. And you can have my bed, too. It's still warm."),
    ('n3', 'narrator', '[softly] The stranger looked at the fish. He looked at Whisker. [excited] And then he grabbed it, and he ran!'),
    ('t1', 'tiger', "[outraged] Whisker! That was our BREAKFAST! And he didn't even say thank you!"),
    ('w3', 'whisker', "[gently] He was hungry, Tiger. [softly] And now he's a little bit less hungry."),
    ('t2', 'tiger', "[upset] But now WE haven't got anything. We're poor, Whisker. [sad] Sultan's got a velvet cushion. And cream, every single day."),
    ('w4', 'whisker', '[amused] He has. Come and look at him.'),
    ('n4', 'narrator', '[playful] And there was Sultan, in his big, bright window. He was walking up and down, and up and down. He looked at his cushion. He looked at his cream. And he looked at the door.'),
    ('t3', 'tiger', "[puzzled] Why isn't he asleep?"),
    ('w5', 'whisker', "[softly] He's afraid that somebody will take it all."),
    ('w6', 'whisker', "[thoughtful] I found a great big fish once. I was so afraid of losing it, I sat on it all night. [amused] I didn't sleep. And I didn't eat it, either."),
    ('t4', 'tiger', '[giggles] You SAT on it?'),
    ('w7', 'whisker', '[chuckles] It was very cold. And very slimy.'),
    ('n5', 'narrator', '[in wonder] And just then, the clouds rolled away. And there was the moon. It was big, and round, and it poured silver all over the lane.'),
    ('t5', 'tiger', '[in awe] Ohhh. [softly] Whose is it?'),
    ('w8', 'whisker', "[warmly] It's yours, if you look at it. And nobody can ever take it away."),
    ('w9', 'whisker', "[wistful] I wish he'd waited. I'd have liked to give him the moon, as well."),
    ('t6', 'tiger', "[thoughtful] I'm still a bit hungry. [softly] But I'm warm. And I've got you. And I've got a moon."),
    ('w10', 'whisker', "[warmly] Then we're very rich, you and I."),
    ('n6', 'narrator', "[softly] And the next week, somebody came down the lane again. It was the ginger cat. And this time, he'd brought something with him."),
    ('g2', 'ginger', "[awkwardly] It's only a fish head. [softly] But it's for you. Is there... is there any room?"),
    ('t7', 'tiger', "[warmly] You can have my side. It's the warm one."),
    ('t8', 'tiger', '[curious] What have you got, that nobody can take away?'),
    ('w11', 'whisker', "[fondly] I've got a moon. And I've got a friend. [softly] And there's always room for one more."),
    ('t9', 'tiger', "[sleepy] Whisker? Sultan's still awake. [yawns] Poor Sultan."),
    ('w12', 'whisker', "[warmly] We've got enough, little one. [softly] And enough is such a lot."),
])


# ================================================================ episode props
def _tr(ctx, x, y, s, a=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(a)
    ctx.scale(s, s)


def sparkle(ctx, x, y, r, a=1.0):
    if a <= 0.02:
        return
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_ADD)
    ctx.set_source(rad_grad(x, y, 0, r * 1.1, [(0, (0.9, 0.95, 1, 0.55 * a)), (1, (0.7, 0.8, 1, 0))]))
    ellipse(ctx, x, y, r * 1.1, r * 1.1)
    ctx.fill()
    ctx.move_to(x, y - r)
    ctx.curve_to(x + r * 0.12, y - r * 0.12, x + r * 0.12, y - r * 0.12, x + r, y)
    ctx.curve_to(x + r * 0.12, y + r * 0.12, x + r * 0.12, y + r * 0.12, x, y + r)
    ctx.curve_to(x - r * 0.12, y + r * 0.12, x - r * 0.12, y + r * 0.12, x - r, y)
    ctx.curve_to(x - r * 0.12, y - r * 0.12, x - r * 0.12, y - r * 0.12, x, y - r)
    setc(ctx, (1, 1, 1, 0.95 * a))
    ctx.fill()
    ctx.restore()


MOON_AT = (700, 262)
MR = 112


def fullmoon(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Enormous full moon; sits on top of the night sky's own small disc."""
    if a <= 0.01:
        return
    _tr(ctx, x, y, s)
    R = MR
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_ADD)
    pulse = 1 + 0.03 * math.sin(t * 0.9)
    ctx.set_source(rad_grad(0, 0, R * 0.8, R * 5.2 * pulse, [(0, (0.75, 0.82, 1, 0.55 * a)), (0.25, (0.55, 0.65, 1, 0.22 * a)),
                                                             (0.6, (0.4, 0.5, 0.95, 0.07 * a)), (1, (0.3, 0.4, 0.9, 0))]))
    ellipse(ctx, 0, 0, R * 5.2 * pulse, R * 5.2 * pulse)
    ctx.fill()
    ctx.restore()
    ellipse(ctx, 0, 0, R, R)
    ctx.set_source(rad_grad(-R * 0.3, -R * 0.35, R * 0.1, R * 1.25, [(0, (1, 1, 0.98, a)), (0.6, (0.97, 0.97, 0.93, a)),
                                                                     (1, (0.84, 0.87, 0.95, a))]))
    ctx.fill()
    ctx.save()
    ellipse(ctx, 0, 0, R, R)
    ctx.clip()
    rnd = random.Random(8)
    for cx, cy, r in ((-34, -30, 30), (26, -48, 18), (40, 10, 26), (-12, 36, 22), (-56, 24, 14), (10, -8, 12), (58, 52, 12),
                      (-20, 74, 13)):
        setc(ctx, (0.74, 0.77, 0.86, 0.34 * a))
        ellipse(ctx, cx, cy, r, r * rnd.uniform(0.75, 0.95))
        ctx.fill()
    ctx.restore()
    ellipse(ctx, 0, 0, R, R)
    setc(ctx, (1, 1, 1, 0.5 * a))
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.restore()


def clouds(ctx, x, y, s=1.0, t=0.0, open=0.0):
    """Cloud bank over the moon. open 0 = moon fully hidden, 1 = clouds drawn apart."""
    rnd = random.Random(11)
    o = smooth(open)
    for side in (-1, 1):
        for k in range(15):
            bx = x + side * (rnd.uniform(-20, 300) + o * 560) + math.sin(t * 0.25 + k) * 14
            by = y + rnd.uniform(-200, 150) - o * side * 30
            rx, ry = rnd.uniform(170, 300), rnd.uniform(60, 105)
            sh = rnd.uniform(0, 1)
            ctx.set_source(rad_grad(bx, by, 10, rx, [(0, (0.17 + 0.07 * sh, 0.2 + 0.07 * sh, 0.38 + 0.08 * sh, 0.96)),
                                                     (0.7, (0.13, 0.16, 0.33, 0.8)), (1, (0.1, 0.13, 0.3, 0))]))
            ctx.save()
            ctx.translate(bx, by)
            ctx.scale(1, ry / rx)
            ctx.translate(-bx, -by)
            ellipse(ctx, bx, by, rx, rx)
            ctx.fill()
            ctx.restore()
            if o > 0.05:   # silver lining on the edge that faces the moon
                ctx.save()
                ctx.set_operator(cairo.OPERATOR_ADD)
                ctx.set_source(rad_grad(bx - side * rx * 0.55, by, 4, rx * 0.5, [(0, (0.6, 0.68, 0.9, 0.16 * o)), (1, (0.5, 0.6, 0.9, 0))]))
                ellipse(ctx, bx - side * rx * 0.55, by, rx * 0.5, ry * 0.8)
                ctx.fill()
                ctx.restore()


def washing(ctx, x, y, s=1.0, t=0.0):
    x1 = x + 570 * s
    sag = 46 * s

    def pt(u):
        return (lerp(x, x1, u), y + math.sin(u * math.pi) * sag)
    ctx.move_to(x, y)
    for k in range(1, 25):
        ctx.line_to(*pt(k / 24))
    setc(ctx, (0.2, 0.15, 0.15, 0.85))
    ctx.set_line_width(2.2)
    ctx.stroke()
    for k, (u, col, kind) in enumerate([(0.16, '#e9584a', 'kurta'), (0.33, '#f4ead6', 'cloth'), (0.5, '#3a8fb5', 'kurta'),
                                        (0.66, '#f0b23a', 'cloth'), (0.83, '#c85a9a', 'cloth')]):
        px, py = pt(u)
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(math.sin(t * 1.4 + k * 1.3) * 0.07)
        ctx.scale(s, s)
        if kind == 'kurta':
            poly(ctx, [(-22, 0), (22, 0), (40, 22), (30, 32), (20, 22), (22, 84), (-22, 84), (-20, 22), (-30, 32), (-40, 22)])
        else:
            poly(ctx, [(-24, 0), (24, 0), (26, 70 + 6 * math.sin(t * 2 + k)), (-22, 66)])
        fill_stroke(ctx, col, 2.2)
        ctx.restore()


SHINE = [(150, 1248, 30), (96, 1262, 16), (206, 1266, 14), (262, 1218, 15), (300, 1276, 12), (772, 1168, 20), (980, 1150, 16),
         (880, 1236, 13), (612, 1008, 13), (540, 1440, 11), (420, 1560, 10), (700, 1620, 12), (330, 1700, 10), (860, 1730, 11)]


def moonwash(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Silver moonlight poured over the lane: a soft shaft, a sheen on the ground, glints on the clutter."""
    if a <= 0.01:
        return
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_ADD)
    mx, my = MOON_AT
    poly(ctx, [(mx - 90, my), (mx + 90, my), (1180, 1950), (-100, 1950)])
    ctx.set_source(lin_grad(0, my, 0, 1900, [(0, (0.5, 0.6, 1, 0.0)), (0.3, (0.45, 0.55, 0.95, 0.07 * a)), (1, (0.4, 0.5, 0.9, 0.08 * a))]))
    ctx.fill()
    for gx, gy, rx, ry in ((540, 1640, 430, 120), (560, 1330, 300, 70), (540, 1120, 190, 40)):
        ctx.save()
        ctx.translate(gx, gy)
        ctx.scale(1, ry / rx)
        ctx.set_source(rad_grad(0, 0, 8, rx, [(0, (0.6, 0.7, 1, 0.11 * a)), (1, (0.5, 0.6, 1, 0))]))
        ellipse(ctx, 0, 0, rx, rx)
        ctx.fill()
        ctx.restore()
    ctx.restore()
    for k, (sx, sy, r) in enumerate(SHINE):
        tw = 0.55 + 0.45 * math.sin(t * 2.1 + k * 1.7)
        sparkle(ctx, sx, sy, r * (0.8 + 0.3 * tw), a * tw)


def treasures(ctx, x, y, s=1.0, t=0.0):
    """Whisker's little pile: bottle caps, a marble, a button, a loop of string."""
    _tr(ctx, x, y, s)
    setc(ctx, (0, 0, 0, 0.22))
    ellipse(ctx, 0, 8, 70, 13)
    ctx.fill()
    ctx.move_to(-58, 4)
    ctx.curve_to(-70, -22, -30, -30, -34, -6)
    ctx.curve_to(-36, 10, -10, 8, -4, 2)
    setc(ctx, '#c8a060')
    ctx.set_line_width(3.5)
    ctx.stroke()
    for cx, cy, col, rot in ((-22, -2, '#d8483a', 0.2), (16, 0, '#e8b83a', -0.3), (-4, -17, '#3a8fb5', 0.1), (42, 3, '#9aa3a8', 0.4)):
        ctx.save()
        ctx.translate(cx, cy)
        ctx.rotate(rot)
        ellipse(ctx, 0, 0, 19, 8)
        fill_stroke(ctx, col, 2.5)
        for j in range(7):
            ctx.move_to(-16 + j * 5.4, 5)
            ctx.line_to(-16 + j * 5.4, 9)
        setc(ctx, LINE)
        ctx.set_line_width(1.6)
        ctx.stroke()
        ellipse(ctx, -3, -2, 9, 3)
        setc(ctx, (1, 1, 1, 0.4))
        ctx.fill()
        ctx.restore()
    ellipse(ctx, 26, -17, 10, 10)
    ctx.set_source(rad_grad(23, -20, 1, 11, [(0, '#e8fff4'), (0.5, '#4ac0a0'), (1, '#1f6a5c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(2.2)
    ctx.stroke()
    ctx.restore()


def hfish(ctx, x, y, s=1.0, t=0.0, rot=0.0):
    """Half a piece of fish: the tail half."""
    _tr(ctx, x, y, s, rot)
    setc(ctx, (0, 0, 0, 0.2))
    ellipse(ctx, 4, 12, 50, 8)
    ctx.fill()
    poly(ctx, [(34, 0), (64, -20), (58, 0), (64, 20)])
    fill_stroke(ctx, '#8fa3aa', 3)
    ctx.move_to(-38, -20)
    ctx.curve_to(-10, -26, 20, -14, 38, 0)
    ctx.curve_to(20, 14, -10, 24, -38, 20)
    ctx.curve_to(-44, 8, -32, -6, -38, -20)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source(lin_grad(0, -24, 0, 24, [(0, '#9db4bc'), (0.55, '#d6e2e4'), (1, '#f1ecdf')]))
    ctx.fill()
    for k in range(4):
        ctx.arc(-22 + k * 14, -2, 9, -0.9, 0.9)
        setc(ctx, (0.35, 0.45, 0.5, 0.45))
        ctx.set_line_width(1.8)
        ctx.stroke()
    ctx.append_path(path)
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    ellipse(ctx, -37, 0, 5, 17)       # cut face
    fill_stroke(ctx, '#f0b8a4', 2.2)
    ctx.restore()


def hollow(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """The warm, dry hollow Whisker leaves behind on the cardboard."""
    if a <= 0.01:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s * 0.34)
    setc(ctx, (0.45, 0.3, 0.14, 0.3 * a))
    ellipse(ctx, 0, 0, 122, 122)
    ctx.fill()
    ctx.set_operator(cairo.OPERATOR_ADD)
    pulse = 0.85 + 0.15 * math.sin(t * 1.5)
    ctx.set_source(rad_grad(0, 0, 6, 150, [(0, (1, 0.62, 0.25, 0.42 * a * pulse)), (0.6, (1, 0.5, 0.2, 0.16 * a)), (1, (1, 0.4, 0.1, 0))]))
    ellipse(ctx, 0, 0, 150, 150)
    ctx.fill()
    ctx.restore()
    for k in range(3):     # a little warmth rising
        u = (t * 0.35 + k / 3) % 1
        ctx.move_to(x + (k - 1) * 46 * s, y - 14 * s - u * 70 * s)
        ctx.rel_curve_to(10 * s, -12 * s, -10 * s, -22 * s, 0, -34 * s)
        setc(ctx, (1, 0.85, 0.6, 0.3 * a * math.sin(u * math.pi)))
        ctx.set_line_width(3 * s)
        ctx.stroke()


FARWIN = (540, 905)


def farwin(ctx, x, y, s=1.0, t=0.0):
    """The yellow house at the far end of the lane, one big lit window, a small white cat pacing in it."""
    _tr(ctx, x, y, s)
    ctx.rectangle(-150, -250, 300, 430)
    ctx.set_source(lin_grad(0, -250, 0, 180, [(0, '#8e7430'), (1, '#b89a44')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    poly(ctx, [(-170, -250), (170, -250), (150, -282), (-150, -282)])
    fill_stroke(ctx, '#7a4a3a', 3)
    ctx.rectangle(-42, 70, 84, 110)
    fill_stroke(ctx, '#5a3a26', 3)
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_ADD)
    ctx.set_source(rad_grad(0, -90, 20, 330, [(0, (1, 0.75, 0.35, 0.5)), (1, (1, 0.6, 0.2, 0))]))
    ellipse(ctx, 0, -90, 330, 330)
    ctx.fill()
    ctx.restore()
    ctx.rectangle(-104, -170, 208, 150)
    ctx.set_source(lin_grad(0, -170, 0, -20, [(0, '#fff0b8'), (1, '#ffc866')]))
    ctx.fill()
    ctx.save()
    ctx.rectangle(-104, -170, 208, 150)
    ctx.clip()
    u = (t % 5.0) / 5.0
    k = u * 2 if u < 0.5 else 2 - u * 2
    face = 1 if u < 0.5 else -1
    cat_walk(ctx, SULTAN, lerp(-50, 50, k), -20, 0.34, t, phase=t * 8, face=face, tail_up=1.0)
    ctx.restore()
    ctx.rectangle(-104, -170, 208, 150)
    setc(ctx, '#5a3a22')
    ctx.set_line_width(9)
    ctx.stroke()
    ctx.move_to(0, -170)
    ctx.line_to(0, -20)
    ctx.move_to(-104, -110)
    ctx.line_to(104, -110)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.rectangle(-118, -20, 236, 14)
    fill_stroke(ctx, '#d8c9a4', 2.5)
    ctx.restore()


# ---- Sultan's window, close up (fills the frame; used with props=False)
WX0, WX1, WY0, WY1 = 340, 900, 760, 1330
FLOOR = 1322


def _sultan(ctx, t, look_back=0.0):
    per = 5.6
    u = (t % per) / per
    k = u * 2 if u < 0.5 else 2 - u * 2
    face = 1 if u < 0.5 else -1
    x = lerp(WX0 + 235, WX1 - 235, k)
    # puffed-out tail: a fuzzy halo behind the tail
    sc = 1.02
    bx, by = x - face * 150 * sc, FLOOR - 235 * sc
    rnd = random.Random(3)
    for j in range(16):
        a = rnd.uniform(0, 6.28)
        r = rnd.uniform(8, 30)
        setc(ctx, (1, 1, 1, 0.9))
        ellipse(ctx, bx + math.cos(a) * r * 0.7 + face * 10, by + math.sin(a) * r * 2.4 + 50, 17, 17)
        ctx.fill()
    cat_walk(ctx, SULTAN, x, FLOOR, sc, t, phase=t * 9, face=face, tail_up=1.0, eye_open=1.0, run=0.0)
    # wide anxious eyes: tiny worry marks above the head
    hx, hy = x + face * 112 * sc, FLOOR - 178 * sc
    for j in (-1, 0, 1):
        ctx.move_to(hx + j * 26 - face * 4, hy - 118 - abs(j) * -8)
        ctx.rel_line_to(j * 9, -20)
    setc(ctx, (0.35, 0.3, 0.3, 0.5 + 0.4 * math.sin(t * 6)))
    ctx.set_line_width(3.5)
    ctx.stroke()


def house(ctx, x, y, s=1.0, t=0.0):
    # wall of the yellow house, in moonlight
    ctx.rectangle(-500, -400, 2100, 2700)
    ctx.set_source(lin_grad(0, 300, 0, 1800, [(0, '#9a7f36'), (0.5, '#c0a048'), (1, '#8a7030')]))
    ctx.fill()
    rnd = random.Random(31)
    for _ in range(26):
        setc(ctx, rnd.choice(['#d2b25a', '#8a7030', '#b08c3c']), 0.35)
        ellipse(ctx, rnd.uniform(150, 1050), rnd.uniform(380, 1750), rnd.uniform(30, 90), rnd.uniform(12, 30))
        ctx.fill()
    for yy in range(420, 1760, 74):   # faint brick courses
        ctx.move_to(100, yy)
        ctx.line_to(1100, yy)
    setc(ctx, (0.3, 0.22, 0.08, 0.13))
    ctx.set_line_width(2.5)
    ctx.stroke()
    # light spilling out of the window onto the wall
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_ADD)
    cxm, cym = (WX0 + WX1) / 2, (WY0 + WY1) / 2
    ctx.set_source(rad_grad(cxm, cym, 200, 720, [(0, (1, 0.72, 0.32, 0.42)), (1, (1, 0.6, 0.2, 0))]))
    ellipse(ctx, cxm, cym, 720, 720)
    ctx.fill()
    ctx.restore()
    # the room
    ctx.rectangle(WX0, WY0, WX1 - WX0, WY1 - WY0)
    ctx.set_source(lin_grad(0, WY0, 0, WY1, [(0, '#ffe9ae'), (0.7, '#ffd27c'), (1, '#f6b65c')]))
    ctx.fill()
    ctx.save()
    ctx.rectangle(WX0, WY0, WX1 - WX0, WY1 - WY0)
    ctx.clip()
    # wallpaper motif and a framed picture
    for i in range(7):
        for j in range(5):
            setc(ctx, (0.95, 0.62, 0.3, 0.22))
            ellipse(ctx, WX0 + 40 + i * 84 + (j % 2) * 42, WY0 + 50 + j * 84, 9, 13)
            ctx.fill()
    ctx.rectangle(WX0 + 330, WY0 + 70, 120, 150)
    fill_stroke(ctx, '#8a5a2a', 5)
    ctx.rectangle(WX0 + 345, WY0 + 85, 90, 120)
    setc(ctx, '#f6e6c8')
    ctx.fill()
    ellipse(ctx, WX0 + 390, WY0 + 150, 26, 30)
    setc(ctx, '#e0d6c4')
    ctx.fill()
    # hanging lamp
    ctx.move_to(WX0 + 150, WY0)
    ctx.line_to(WX0 + 150, WY0 + 70)
    setc(ctx, '#5a4030')
    ctx.set_line_width(4)
    ctx.stroke()
    poly(ctx, [(WX0 + 110, WY0 + 120), (WX0 + 190, WY0 + 120), (WX0 + 172, WY0 + 70), (WX0 + 128, WY0 + 70)])
    fill_stroke(ctx, '#d8563a', 3.5)
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_ADD)
    ctx.set_source(rad_grad(WX0 + 150, WY0 + 130, 6, 260, [(0, (1, 0.95, 0.7, 0.7)), (1, (1, 0.8, 0.4, 0))]))
    ellipse(ctx, WX0 + 150, WY0 + 130, 260, 260)
    ctx.fill()
    ctx.restore()
    # floor
    ctx.rectangle(WX0, FLOOR - 40, WX1 - WX0, 80)
    ctx.set_source(lin_grad(0, FLOOR - 40, 0, FLOOR + 10, [(0, '#b0683a'), (1, '#8a4a26')]))
    ctx.fill()
    # red velvet cushion (right), with tassels
    cx, cy = WX1 - 105, FLOOR - 34
    for k in (-1, 1):
        ctx.move_to(cx + k * 86, cy + 6)
        ctx.rel_line_to(k * 10, 26)
        setc(ctx, '#e8b83a')
        ctx.set_line_width(5)
        ctx.stroke()
    ctx.move_to(cx - 92, cy + 12)
    ctx.curve_to(cx - 100, cy - 40, cx - 40, cy - 34, cx, cy - 26)
    ctx.curve_to(cx + 40, cy - 34, cx + 100, cy - 40, cx + 92, cy + 12)
    ctx.curve_to(cx + 50, cy + 30, cx - 50, cy + 30, cx - 92, cy + 12)
    ctx.close_path()
    ctx.set_source(lin_grad(0, cy - 40, 0, cy + 30, [(0, '#d83a48'), (1, '#8e1c2c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    ctx.move_to(cx - 60, cy - 16)
    ctx.curve_to(cx - 20, cy - 4, cx + 20, cy - 4, cx + 60, cy - 16)
    setc(ctx, (1, 0.7, 0.7, 0.45))
    ctx.set_line_width(4)
    ctx.stroke()
    # china saucer of cream (left)
    sx, sy = WX0 + 92, FLOOR - 16
    ellipse(ctx, sx, sy, 62, 15)
    fill_stroke(ctx, '#f4f4f0', 3)
    ellipse(ctx, sx, sy - 3, 46, 9)
    fill_stroke(ctx, '#fff8e4', 2)
    ellipse(ctx, sx, sy + 3, 62, 15)
    setc(ctx, (0.3, 0.5, 0.8, 0.5))
    ctx.set_line_width(2)
    ctx.stroke()
    _sultan(ctx, t)
    # curtains
    for side, x0 in ((1, WX0), (-1, WX1)):
        ctx.move_to(x0, WY0)
        ctx.line_to(x0 + side * 96, WY0)
        ctx.curve_to(x0 + side * 80, WY0 + 200, x0 + side * 30, WY0 + 330, x0 + side * 22, WY1)
        ctx.line_to(x0, WY1)
        ctx.close_path()
        ctx.set_source(lin_grad(x0, 0, x0 + side * 96, 0, [(0, '#5a2a50'), (0.5, '#8a4078'), (1, '#6a3060')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
    # glass reflections
    for k, (gx, w) in enumerate(((WX0 + 120, 46), (WX0 + 200, 16), (WX0 + 420, 30))):
        poly(ctx, [(gx, WY0), (gx + w, WY0), (gx + w - 190, WY1), (gx - 190, WY1)])
        setc(ctx, (1, 1, 1, 0.09))
        ctx.fill()
    ctx.restore()
    # frame, mullions, sill
    ctx.rectangle(WX0, WY0, WX1 - WX0, WY1 - WY0)
    setc(ctx, '#5c3c22')
    ctx.set_line_width(26)
    ctx.stroke()
    ctx.rectangle(WX0 - 13, WY0 - 13, WX1 - WX0 + 26, WY1 - WY0 + 26)
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    ctx.move_to((WX0 + WX1) / 2, WY0)
    ctx.line_to((WX0 + WX1) / 2, WY1)
    ctx.move_to(WX0, WY0 + 190)
    ctx.line_to(WX1, WY0 + 190)
    setc(ctx, '#5c3c22')
    ctx.set_line_width(12)
    ctx.stroke()
    ctx.rectangle(WX0 - 44, WY1 + 12, WX1 - WX0 + 88, 34)
    fill_stroke(ctx, '#d9c9a2', 3.5)
    # little awning above
    poly(ctx, [(WX0 - 50, WY0 - 40), (WX1 + 50, WY0 - 40), (WX1 + 20, WY0 - 108), (WX0 - 20, WY0 - 108)])
    fill_stroke(ctx, '#7a4636', 3.5)
    for k in range(9):
        xx = WX0 - 40 + k * (WX1 - WX0 + 80) / 8
        ctx.move_to(xx, WY0 - 40)
        ctx.line_to(xx + (4 - k) * -7, WY0 - 108)
    setc(ctx, (0, 0, 0, 0.22))
    ctx.set_line_width(3)
    ctx.stroke()
    # flower pot on the sill
    px, py = WX0 + 10, WY1 + 12
    poly(ctx, [(px - 26, py - 44), (px + 26, py - 44), (px + 19, py), (px - 19, py)])
    fill_stroke(ctx, '#b5562e', 3)
    for k, (dx, dy) in enumerate(((-20, -78), (0, -96), (22, -80), (-6, -66), (12, -62))):
        ctx.move_to(px, py - 44)
        ctx.line_to(px + dx, py + dy + 8)
        setc(ctx, '#3f7d4a')
        ctx.set_line_width(4)
        ctx.stroke()
        ellipse(ctx, px + dx, py + dy, 11, 11)
        fill_stroke(ctx, '#e85a8a' if k % 2 else '#ff9ab8', 2)


PROPS.update(fullmoon=fullmoon, clouds=clouds, washing=washing, moonwash=moonwash, treasures=treasures, hfish=hfish,
             hollow=hollow, farwin=farwin, house=house)

# ================================================================ staging
NOPUD = dict(puddle_on=False)


def moonwash_all(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """The moonlight, carried on down below the picture's old bottom edge (these cameras look lower)."""
    ctx.save()
    ctx.scale(1, 2200 / 1920)
    moonwash(ctx, x, y, s, t, a)
    ctx.restore()


PROPS['moonwash'] = moonwash_all
CARD = S['CARD']
W_AT, T_AT = (395, 1880), (630, 1885)
Wh = lambda **k: Actor('whisker', 'sit', at=W_AT, tail_side=-1, **k)
Ti = lambda **k: Actor('tiger', 'sit', at=T_AT, **k)
TWO = lambda z0=1.8, z1=1.95: move((510, 1740, z0), (510, 1735, z1))
CW = lambda k0=1.7, k1=2.0: close('whisker', W_AT, k0, k1)
CT = lambda k0=1.8, k1=2.2: close('tiger', T_AT, k0, k1)
TREAS = ('treasures', 545, 1842, 0.8)
FISH0 = (560, 1862)                     # the half fish, by Whisker's bed
FISH1 = (600, 1885)                     # pushed across to the stranger
FISH = lambda p, s=0.8: ('hfish', p[0], p[1], s)
G_AT = (715, 1845)                      # the stranger, across from Whisker
GS_ = lambda **k: Actor('ginger', 'sit', at=G_AT, **k)
MOONP = ('fullmoon', *MOON_AT, 1.0)
WASHL = ('washing', 255, 520, 1.0)
CLOSED = ('clouds', *MOON_AT, 1.0, dict(open=0.0))
SKY_SHUT = [WASHL, CLOSED]
SKY_OPEN = [MOONP, WASHL, ('clouds', *MOON_AT, 1.0, dict(open=1.0))]
FAR = ('farwin', *FARWIN, 0.42)
SILVER = dict(tint=(0.8, 0.85, 1.02), props_front=[('moonwash', 0, 0, 1)], **NOPUD)
gsc = lambda y: depth_scale(y) * 0.92
W_CURL = lambda **k: Actor('whisker', 'curl', at=(440, 1868), **k)
TB = (810, 1880)
T_CURL = lambda **k: Actor('tiger', 'curl', at=TB, scale=0.8, **k)


def lin(a, b, t0, t1):
    return lambda tl, d: lerp(a, b, min(max((tl - t0) / (t1 - t0), 0), 1))


# ---- cold open: somebody in the lane
G1, G_NOSE = (640, 1400), (672, 1800)
EP.shot('cold1', lines=['co1'], pre=0.6, post=0.3, music='tension', **NOPUD, cam=move((580, 1200, 1.35), (600, 1290, 1.7)), sfx=[(1.0, 'tiptoe'), (4.4, 'tiptoe')],
        props_back=[FAR], actors=[Actor('ginger', 'walk', at=(745, 1090), to=G1, move=(0.4, 8.0), then='walk', head_down=0.3, tail_up=0.12, face=-1)])
EP.shot('cold2', lines=['co2'], pre=0.3, post=0.5, **NOPUD, cam=move((560, 1560, 1.4), (580, 1750, 1.7), 0.3, 4.5), sfx=[(0.6, 'tiptoe')],
        props_front=[FISH((590, 1905))],
        actors=[W_CURL(), Actor('ginger', 'walk', at=G1, to=G_NOSE, move=(0.2, 4.8), then='walk', head_down=ease(0.3, 0.5, 4.5, 5.5), tail_up=0.12, face=-1)])
EP.shot('cold3', lines=['co3'], pre=0.1, post=0.4, music='playful', **NOPUD, cam=close('tiger', T_AT, 1.8, 2.0), sfx=[(0.1, 'meow')],
        actors=[Ti(mood='alert', fur_spiky=1, brows=0.7, smile=-1, look=(-0.6, 0.1), eye=1, head_dy=ease(8, -4, 0, 0.4))])
EP.shot('cliffhanger', lines=['co4'], pre=0.4, post=1.0, **NOPUD, cam=move((530, 1770, 1.7), (530, 1770, 1.75)), props_front=[FISH((590, 1905))],
        actors=[W_CURL(eye=ease(0, 0.85, 1.0, 1.8), head_lift=ease(0, 0.5, 2.6, 4), look=(0.8, 0), smile=ease(0, 1, 5, 6.5)),
                GS_(eye=1, look=(-0.8, 0.1), brows=-0.8, smile=-0.8, head_dx=shaky(1.0))])
intro_slot(EP, **NOPUD)
EP.shot('title', dur=4.2, cam=move((560, 760, 1.05), (540, 960, 1.02)), music='intro', **NOPUD, props_back=SKY_SHUT + [FAR])

# ---- half a fish
EP.shot('thin', lines=['n1'], pre=0.5, post=0.5, fade=True, music='sad', **NOPUD, cam=close('ginger', G_AT, 1.6, 2.0),
        actors=[GS_(eye=1, brows=-0.8, smile=-0.9, look=lambda tl, d: (math.sin(tl * 1.1) * 0.7, 0.2), head_dx=shaky(1.4), head_dy=6)])
EP.shot('hello', lines=['w1', 'g1'], pre=0.4, gap=0.6, post=0.5, music='calm', **NOPUD, cam=move((560, 1720, 1.6), (560, 1715, 1.75)), props_back=[FISH(FISH0)],
        actors=[Wh(look=(0.7, 0.1), eye=0.85, brows=-0.6, smile=0.6, tilt=0.07), GS_(eye=0.95, look=ease_look((-0.8, 0.1), (0, 0.8), 5, 6), brows=-0.8, smile=-0.8, head_dx=shaky(0.9), head_dy=6)])
EP.shot('gives', lines=['n2', 'w2'], pre=0.4, gap=0.4, post=0.6, **NOPUD, cam=move((560, 1735, 1.65), (560, 1730, 1.85)),
        props_front=[('hfish', ease(505, FISH1[0], 1.4, 3.2), 1905, 0.8)],
        actors=[Wh(look=ease_look((0.5, 0.8), (0.7, 0), 3.4, 4.2), eye=0.8, brows=-0.4, smile=1), GS_(eye=1, look=ease_look((-0.7, 0.6), (-0.8, 0), 6, 7), brows=-0.7, smile=-0.4, head_dy=4)])
T_RUN = 5.9
GX, GY = lin(G_AT[0], 1330, T_RUN, T_RUN + 1.0), lin(G_AT[1], 1640, T_RUN, T_RUN + 1.0)
EP.shot('snatch', lines=['n3'], pre=0.3, post=1.0, music='playful', **NOPUD, cam=move((570, 1720, 1.6), (560, 1715, 1.55)), sfx=[(T_RUN - 0.4, 'slide_up'), (T_RUN, 'footsteps')],
        props_front=[('hfish', lambda tl, d: lerp(FISH1[0], G_AT[0] + 125 * gsc(G_AT[1]), smooth((tl - T_RUN + 0.6) / 0.5)) if tl < T_RUN else GX(tl, d) + 130 * gsc(GY(tl, d)),
                      lambda tl, d: lerp(1905, G_AT[1] - 150 * gsc(G_AT[1]), smooth((tl - T_RUN + 0.6) / 0.5)) if tl < T_RUN else GY(tl, d) - 150 * gsc(GY(tl, d)), 0.8)],
        actors=[Wh(look=(0.7, 0.1), eye=0.85, smile=ease(0.8, 0.3, 6, 7), brows=ease(-0.3, -0.7, 6, 7)),
                during(GS_(eye=1, brows=-0.6, smile=-0.3, look=lambda tl, d: (-0.7, 0.7) if tl < 2.6 else (-0.8, -0.1)), 0, T_RUN),
                during(Actor('ginger', 'run', at=G_AT, to=(1330, 1640), move=(T_RUN, T_RUN + 1.0), then=None, face=1), T_RUN, 99)])

# ---- are we poor?
EP.shot('breakfast', lines=['t1'], pre=0.3, post=0.4, fade=True, **NOPUD, cam=TWO(1.8, 1.95),
        actors=[Wh(look=(0.7, 0.1), eye=0.8, brows=-0.3, smile=0.5), Ti(mood='alert', brows=1.0, smile=-1, fur_spiky=0.6, look=ease_look((0.8, 0), (-0.8, 0), 0.2, 0.9), eye=1, tail=0.8)])
EP.shot('less_hungry', lines=['w3'], pre=0.3, post=0.5, music='calm', **NOPUD, cam=CW(), actors=[Wh(look=(0.6, 0.1), eye=0.8, brows=-0.6, smile=0.7, tilt=0.06)])
EP.shot('poor', lines=['t2'], pre=0.3, post=0.5, music='sad', **NOPUD, cam=CT(1.8, 2.2), actors=[Ti(look=ease_look((-0.6, 0), (0, 0.8), 3, 4), eye=0.95, head_dy=ease(0, 6, 3, 4), **SAD)])
EP.shot('look_at_him', lines=['w4'], pre=0.3, post=0.8, music='playful', **NOPUD, cam=move((520, 1740, 1.8), (545, 1050, 1.7), 1.9, 4.0), props_back=[FAR],
        actors=[Wh(look=ease_look((0.6, 0), (0.2, -0.9), 1.2, 1.9), eye=0.85, smile=0.9), Ti(look=ease_look((-0.6, 0), (0, -0.9), 1.6, 2.3), eye=1, brows=-0.5, smile=-0.4)])
EP.shot('pacing', lines=['n4'], pre=0.6, post=0.7, fade=True, props=False, tint=(0.86, 0.84, 0.98), cam=move((624, 1065, 1.46), (624, 1082, 1.8)), sfx=[(1.0, 'tiptoe'), (6.0, 'tiptoe')],
        props_back=[('house', 0, 0, 1)])
EP.shot('afraid', lines=['t3', 'w5'], pre=0.4, gap=0.4, post=0.6, fade=True, music='calm', **NOPUD, cam=TWO(1.85, 1.95),
        actors=[Wh(look=(0.6, -0.1), eye=0.8, brows=-0.5, smile=0.3), Ti(look=ease_look((0.1, -0.9), (-0.7, 0), 1.6, 2.4), eye=1, brows=-0.5, smile=-0.2)])
EP.shot('big_fish', lines=['w6'], pre=0.3, post=0.4, music='wise', **NOPUD, cam=CW(1.7, 2.05),
        actors=[Wh(look=ease_look((0.6, 0), (-0.3, -0.5), 0.8, 1.8), eye=0.8, brows=-0.4, smile=ease(0.3, 1.1, 5.5, 7))])
EP.shot('slimy', lines=['t4', 'w7'], pre=0.1, gap=0.4, post=0.6, music='playful', **NOPUD, cam=TWO(1.9, 2.05),
        actors=[Wh(look=(0.7, 0.1), eye=0.75, smile=1.2), Ti(look=(-0.7, 0), eye=1, smile=1.3, brows=-0.2, tilt=lambda tl, d: 0.07 * math.sin(tl * 9) if tl < 2 else 0)])

# ---- the moon
EP.shot('parted', lines=['n5'], pre=0.8, post=0.8, music='reveal', tint=(0.8, 0.85, 1.02), **NOPUD, cam=move((660, 380, 1.55), (540, 1160, 1.0), 6.0, 10.0), sfx=[(0.5, 'chime')],
        props_back=[MOONP, WASHL, ('clouds', *MOON_AT, 1.0, dict(open=ease(0, 1, 0.6, 3.8))), FAR],
        props_front=[('moonwash', 0, 0, 1, dict(a=ease(0, 1, 2.4, 6.0)))],
        actors=[Wh(look=(0.3, -0.9), eye=0.85, smile=0.9, head_dy=-8), Ti(look=(-0.1, -1.0), eye=1.0, head_dy=-8, smile=0.8)])
EP.shot('whose', lines=['t5', 'w8'], pre=0.3, gap=0.6, post=0.8, **SILVER, cam=TWO(1.8, 2.0),
        actors=[Wh(look=(0.6, 0), eye=0.8, smile=1, brows=-0.3, tilt=0.06), Ti(look=ease_look((0.1, -1), (-0.6, -0.2), 3.4, 4.4), eye=1, brows=-0.6, smile=0.9, head_dy=-4)])
EP.shot('wish', lines=['w9'], pre=0.4, post=0.7, music='wise', **SILVER, cam=CW(1.7, 2.0), actors=[Wh(look=ease_look((0.3, -0.8), (0.9, -0.2), 0.8, 1.8), eye=0.8, brows=-0.6, smile=0.4)])
EP.shot('got_you', lines=['t6', 'w10'], pre=0.4, gap=0.5, post=1.0, music='home', **SILVER, cam=TWO(1.85, 2.1),
        actors=[Wh(look=(0.7, 0.1), eye=0.8, brows=-0.4, smile=1, tilt=ease(0, 0.08, 6, 8)), Ti(look=lambda tl, d: (0, 0.7) if tl < 2.6 else (-0.7, 0) if tl < 6 else (0.1, -0.8), eye=0.95, brows=-0.5, smile=ease(-0.2, 1, 2.6, 5))])

# ---- room for one more
GW0, GW1 = (1180, 1800), (745, 1850)
GWX, GWY = lin(GW0[0], GW1[0], 3.4, 6.8), lin(GW0[1], GW1[1], 3.4, 6.8)
HX = lambda tl, d: GWX(tl, d) - 128 * gsc(GWY(tl, d)) if tl < 7.4 else lerp(GW1[0] - 128 * gsc(GW1[1]), 610, smooth((tl - 7.4) / 0.6))
HY = lambda tl, d: GWY(tl, d) - 148 * gsc(GWY(tl, d)) if tl < 7.4 else lerp(GW1[1] - 148 * gsc(GW1[1]), 1900, smooth((tl - 7.4) / 0.6))
T2 = (500, 1885)
W2 = (300, 1862)
EVE = dict(tod='sunset', **NOPUD)
EP.shot('week', lines=['n6'], pre=0.7, post=0.8, fade=True, card='The next week', music='calm', **EVE, cam=move((540, 1600, 1.3), (560, 1700, 1.5), 0.3, 4.0), sfx=[(3.4, 'footsteps'), (8.0, 'tap')],
        props_front=[('fish', HX, HY, 0.6)],
        actors=[Actor('whisker', 'sit', at=(410, 1870), tail_side=-1, look=(0.8, 0), eye=0.85, smile=0.7),
                Actor('ginger', 'walk', at=GW0, to=GW1, move=(3.4, 6.8), then='sit', face=-1, head_down=0.15, tail_up=0.35, look=(-0.6, 0.4), eye=0.9, brows=-0.6, smile=-0.2)])
HEAD_ = ('fish', 610, 1900, 0.6)
EP.shot('any_room', lines=['g2'], pre=0.3, post=0.5, **EVE, cam=close('ginger', GW1, 1.6, 1.9), actors=[Actor('ginger', 'sit', at=GW1, look=lambda tl, d: (-0.7, 0.1) if 2 < tl < 4 or tl > 5.4 else (0, 0.8), eye=0.95, brows=-0.8, smile=ease(-0.4, 0.4, 3, 6), head_dy=5)])
EP.shot('my_side', lines=['t7'], pre=0.4, post=1.0, music='home', **EVE, cam=CT(1.8, 2.1), actors=[Ti(look=(0.8, 0), eye=1, brows=-0.4, smile=1.2, tilt=0.08)])
EP.shot('tiger_asks', lines=['t8'], pre=0.6, post=2.0, fade=True, music='calm', **SILVER, cam=CT(1.8, 2.3), actors=[Ti(look=EYES, eye=1, brows=-0.4, smile=0.6, tilt=ease(0, 0.13, 1.5, 3))])
EP.shot('one_more', lines=['w11'], pre=0.2, post=0.7, **SILVER, cam=CW(1.7, 2.0), actors=[Wh(look=EYES, eye=0.85, brows=-0.3, smile=1, tilt=0.06)])
SLEEP = [Actor('ginger', 'curl', at=(755, 1800), scale=0.72, eye=0.0, smile=0.9), Actor('tiger', 'curl', at=(620, 1890), scale=0.8, eye=ease(0.8, 0.0, 3.6, 6), head_lift=ease(0.5, 0.05, 4, 6.5), look=(0.1, -0.6), smile=1)]
EP.shot('poor_sultan', lines=['t9'], pre=0.6, post=4.2, music='home', **SILVER, cam=move((550, 1740, 1.75), (550, 1640, 1.45), 3, 8),
        actors=[Actor('whisker', 'sit', at=(400, 1860), tail_side=-1, look=(0.6, 0.3), eye=0.75, smile=1.1)] + SLEEP)
story_end(EP, 't9')
EP.shot('end', lines=['w12'], pre=0.9, post=3.5, music='wise', **SILVER, cam=move((560, 1300, 1.12), (560, 1270, 1.16)), props_back=SKY_OPEN + [FAR],
        actors=[Actor('whisker', 'sit', at=(400, 1860), tail_side=-1, look=EYES, eye=0.8, smile=1), SLEEP[0], Actor('tiger', 'curl', at=(620, 1890), scale=0.8, eye=0.0, smile=1)])

# the 2:59 download copy: the stranger, the snatched fish, Sultan and the moon stay
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('less_hungry', 'big_fish', 'slimy', 'wish', 'tiger_asks', 'one_more', 'afraid'),
               hold={'poor_sultan': 2.2, 'end': 1.8})
