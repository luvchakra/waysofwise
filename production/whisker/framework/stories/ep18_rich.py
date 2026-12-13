"""Episode 18: Whoever Knows Enough Is Rich (rich and poor).
Episode-specific cast (the ginger stranger) and props (full moon, parting clouds, moonlight wash, treasures,
half fish, warm hollow, far window, Sultan's yellow house window) live in this file, so shared framework code
is untouched."""
import random
import whisker.engine as E
from whisker.engine import *

S = SPOTS
EP = Episode(
    id='ep18', title='Whoever Knows Enough Is Rich',
    nugget='Whoever knows they have enough is truly rich.',
    nugget_sub='Riches you must guard keep you awake. Riches you can share let you sleep. The moon, a friend, '
               'a warm spot shared, can never be stolen.',
    source='Tao Te Ching, chapter 33, and the Zen tale of Ryokan and the moon', tod='night', rain=False, seed=18)

GINGER = dict(body='#b85a26', shade='#8a3e18', light='#de8a4c', white='#efd6b0',
              eye='#ffe84a', ear='#d39484', stripe='#7a3210', notch=True, eye_size=0.95,
              head=0.94, line=(0.2, 0.09, 0.04), thin=0.76)
E.CAST['ginger'] = dict(pal=GINGER, voice='bruno', size=0.92, sub='#ffc9a0')

EP.lines([
    ('n1', 'narrator', 'One cold night, a stranger came to the alley.'),
    ('n2', 'narrator', 'A ginger tom, thin as a broom handle, with hungry yellow eyes.'),
    ('n4', 'narrator', "Tiger woke to a scraping sound. The stranger was nosing at the half fish, saved for morning."),
    ('t1', 'tiger', "Thief! Whisker, wake up! He's robbing you!"),
    ('w1', 'whisker', "You've come a long way, to find so little. I'm sorry there isn't more."),
    ('n6a', 'narrator', 'Then he nudged the fish toward the stranger, and gave up his warm, dry bed.'),
    ('n7b', 'narrator', 'Then hunger won. He snatched the fish, and vanished over the wall.'),
    ('t2', 'tiger', 'You just gave it to him! Our breakfast! And your bed!'),
    ('w2', 'whisker', "He was hungry. And now he isn't, a little."),
    ('t3', 'tiger', "We have nothing, Whisker. We're poor. Sultan has a velvet cushion, and cream every day."),
    ('n9', 'narrator', 'In its big lit window, Sultan was pacing. Back and forth. Glancing at his cushion and his saucer, as if checking they were still there.'),
    ('n8', 'narrator', 'Whisker only tipped his head, toward the yellow house.'),
    ('w3', 'whisker', "He'll be up all night now. Guarding."),
    ('w4', 'whisker', 'When you have a lot, you spend your nights afraid of losing it. When you have little, you can sleep anywhere.'),
    ('w5', 'whisker', 'Besides, we are not as poor as you think.'),
    ('n10', 'narrator', 'The clouds had parted. Above the wires and washing lines hung the full moon, pouring silver over the alley.'),
    ('w6', 'whisker', 'Poor fellow. I wish I could have given him this moon.'),
    ('n11', 'narrator', 'And it came to Tiger, slowly, that the moon belonged to whoever looked at it. Nobody could steal it. Nobody had to guard it.'),
    ('t4', 'tiger', 'I think, we might be the richest cats in the lane.'),
    ('n12', 'narrator', 'Whisker purred, very softly.'),
    ('n13', 'narrator', 'The next week, the ginger tom came back. Not to steal. He set down a fish head, and asked, a little awkwardly, if there was room.'),
    ('n14', 'narrator', 'There was.'),
    ('w7', 'whisker', 'Whoever knows they have enough, is truly rich.'),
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
    x = lerp(WX0 + 185, WX1 - 185, k)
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
CARD = S['CARD']
TB = (880, 1795)                        # Tiger's sleeping spot
G_NOSE = (715, 1748)                    # the stranger at Whisker's things
TREAS = ('treasures', 556, 1812, 0.8)
FISH0, FISH1 = (615, 1800), (668, 1798)
WB, TC = (585, 1668), (795, 1708)       # Whisker on the cold bricks, Tiger beside him
MOONP = ('fullmoon', *MOON_AT, 1.0)
WASHL = ('washing', 255, 520, 1.0)
CLOSED = ('clouds', *MOON_AT, 1.0, dict(open=0.0))
SKY_SHUT = [WASHL, CLOSED]
SKY_OPEN = [MOONP, WASHL, ('clouds', *MOON_AT, 1.0, dict(open=1.0))]
FAR = ('farwin', *FARWIN, 0.42)
SILVER = (0.74, 0.8, 1.0)
gsc = lambda y: depth_scale(y) * 0.92


def lin(a, b, t0, t1):
    return lambda tl, d: lerp(a, b, min(max((tl - t0) / (t1 - t0), 0), 1))


W_CURL = lambda **k: Actor('whisker', 'curl', at=CARD, **k)
W_B = lambda **k: Actor('whisker', 'sit', at=WB, **k)
T_CURL = lambda **k: Actor('tiger', 'curl', at=TB, **k)
T_C = lambda **k: Actor('tiger', 'sit', at=TC, **k)

# ================================================================ shots
EP.shot('title', dur=6.0, cam=move((600, 560, 1.12), (540, 980, 1.02)), music='intro', **NOPUD,
        props_back=SKY_SHUT + [FAR, TREAS, ('hfish', *FISH0, 0.62)],
        actors=[W_CURL(), T_CURL()])

EP.shot('stranger', lines=['n1'], pre=0.8, post=1.0, music='tension', **NOPUD,
        cam=move((600, 1180, 1.5), (610, 1260, 1.75)), sfx=[(0.6, 'footsteps')],
        props_back=[FAR],
        actors=[Actor('ginger', 'walk', at=(760, 1075), to=(650, 1400), move=(0.3, 5.2), then='walk', head_down=0.3,
                      tail_up=0.12, face=-1)])

G1 = (650, 1400)
EP.shot('thin', lines=['n2'], pre=0.4, post=0.7, **NOPUD,
        cam=move(frame_on(G1, 'ginger', zoom=2.5), frame_on(G1, 'ginger', zoom=3.1)),
        actors=[Actor('ginger', 'sit', at=G1, mood='alert', eye=1.0, brows=0.3,
                      look=lambda tl, d: (math.sin(tl * 1.3) * 0.85, 0.15 + 0.2 * math.sin(tl * 0.7)),
                      head_dx=lambda tl, d: math.sin(tl * 1.3) * 9, tilt=lambda tl, d: math.sin(tl * 1.3) * 0.05)])

EP.shot('slunk', dur=3.4, **NOPUD,
        cam=move((610, 1400, 1.6), (545, 1650, 1.42), 0.2, 3.2), sfx=[(0.3, 'footsteps')],
        props_back=[TREAS, ('hfish', *FISH0, 0.62)],
        actors=[Actor('ginger', 'walk', at=G1, to=G_NOSE, move=(0.1, 3.1), then='walk', head_down=0.35, tail_up=0.12, face=-1),
                W_CURL(), T_CURL()])

EP.shot('scrape', lines=['n4'], pre=0.6, post=0.7, **NOPUD,
        cam=move((840, 1730, 2.2), (600, 1730, 2.2), 2.6, 5.4), sfx=[(0.5, 'tap'), (1.1, 'tap'), (1.9, 'tap'), (6.5, 'tap')],
        props_back=[TREAS, ('hfish', lambda tl, d: FISH0[0] + 5 * math.sin(tl * 2.4), FISH0[1], 0.62)],
        actors=[W_CURL(),
                Actor('ginger', 'eat', at=G_NOSE, face=-1),
                T_CURL(eye=ease(0.0, 1.0, 1.4, 2.0), head_lift=ease(0, 0.7, 1.6, 2.4), look=(-0.8, -0.1))])

EP.shot('thief', lines=['t1'], pre=0.3, post=0.6, **NOPUD,
        cam=move((835, 1712, 2.2, ), (830, 1700, 2.35), shake=0.5), sfx=[(0.1, 'meow')],
        actors=[Actor('ginger', 'walk', at=G_NOSE, face=-1, head_down=0.45, tail_up=0.3),
                Actor('tiger', 'sit', at=TB, mood='alert', fur_spiky=1, brows=1.0, look=(-0.85, 0.0), eye=1.0,
                      tilt=lambda tl, d: 0.05 * math.sin(tl * 5))])

EP.shot('froze', dur=2.3, **NOPUD,
        cam=move((530, 1690, 1.85), (515, 1695, 2.0)),
        props_back=[TREAS, ('hfish', *FISH0, 0.62)],
        actors=[W_CURL(eye=ease(0.0, 0.7, 0.4, 1.2), head_lift=ease(0, 0.45, 0.6, 1.6), look=(0.8, 0.0)),
                Actor('ginger', 'walk', at=G_NOSE, face=-1, head_down=0.42, tail_up=0.25, eye=1.0)])

EP.shot('sorry', lines=['w1'], pre=0.6, post=0.9, music='calm', **NOPUD,
        cam=move(frame_on(CARD, 'whisker', 'curl', 2.2), frame_on(CARD, 'whisker', 'curl', 2.6)),
        props_back=[TREAS],
        actors=[W_CURL(eye=0.6, head_lift=0.5, look=(0.8, -0.05), smile=0.35)])

WN = (430, 1786)
EP.shot('gives', lines=['n6a'], pre=0.5, post=0.9, **NOPUD,
        cam=move((560, 1700, 1.9), (590, 1705, 2.05)),
        props_back=[TREAS], props_front=[('hfish', ease(FISH0[0], FISH1[0], 1.4, 3.0), FISH0[1], 0.62)],
        actors=[Actor('whisker', 'walk', at=WN, face=1, head_down=0.78, tail_up=0.5, eye=0.6),
                Actor('ginger', 'walk', at=(790, 1750), face=-1, head_down=0.2, tail_up=0.3, eye=1.0)])

EP.shot('leaves', dur=3.1, **NOPUD,
        cam=move((520, 1680, 1.7), (470, 1700, 1.95), 1.4, 3.8), sfx=[(0.5, 'footsteps')],
        props_back=[('hollow', CARD[0] - 10, CARD[1] - 6, 0.84, dict(a=ease(0, 1, 0.6, 2.0))), TREAS],
        props_front=[('hfish', *FISH1, 0.62)],
        actors=[Actor('whisker', 'walk', at=WN, to=WB, move=(0.3, 2.9), then='sit', tail_up=0.5, eye=0.55,
                      look=(0.3, 0.2), smile=0.3),
                Actor('ginger', 'walk', at=(790, 1750), face=-1, head_down=0.2, tail_up=0.3, eye=1.0)])

GS = (790, 1750)
EP.shot('stares', dur=2.1, **NOPUD,
        cam=move(frame_on(GS, 'ginger', zoom=2.2), frame_on(GS, 'ginger', zoom=2.5)),
        props_front=[('hfish', *FISH1, 0.62)],
        actors=[W_B(look=(0.6, 0.3), eye=0.5, smile=0.4),
                Actor('ginger', 'sit', at=GS, eye=1.0, brows=-0.5, tilt=ease(0, 0.16, 0.3, 1.0),
                      look=lambda tl, d: (-0.8 if (tl < 1.0 or tl > 1.7) else 0.8, -0.2))])

GX = lin(GS[0], 1290, 1.5, 2.5)
GY = lin(GS[1], 1540, 1.5, 2.5)
EP.shot('snatch', lines=['n7b'], pre=0.3, post=0.9, **NOPUD,
        cam=move((640, 1640, 1.5), (650, 1630, 1.55)), sfx=[(1.4, 'whoosh'), (1.5, 'footsteps')],
        props_back=[('hollow', CARD[0] - 10, CARD[1] - 6, 0.84), TREAS],
        props_front=[('hfish', lambda tl, d: (lerp(FISH1[0], GS[0] + 120 * gsc(GS[1]), smooth((tl - 0.9) / 0.5)) if tl < 1.5
                                             else GX(tl, d) + 130 * gsc(GY(tl, d))),
                      lambda tl, d: (lerp(FISH1[1], GS[1] - 150 * gsc(GS[1]), smooth((tl - 0.9) / 0.5)) if tl < 1.5
                                     else GY(tl, d) - 150 * gsc(GY(tl, d))), 0.62)],
        actors=[W_B(look=(0.7, 0.2), eye=0.5, smile=0.4),
                Actor('ginger', 'run', at=GS, to=(1290, 1540), move=(1.5, 2.5), then='run', face=1),
                T_CURL(eye=1.0, head_lift=0.8, look=lambda tl, d: (-0.8 if tl < 1.8 else 0.9, -0.2))])

EP.shot('outrage', lines=['t2'], pre=0.5, post=0.6, music='playful', **NOPUD,
        cam=move(two_shot(WB, TC, 1.85), two_shot(WB, TC, 2.0)),
        props_back=[('hollow', CARD[0] - 10, CARD[1] - 6, 0.84, dict(a=0.7))],
        actors=[W_B(look=(0.7, 0.2), eye=0.5, smile=0.3),
                T_C(mood='alert', fur_spiky=1, brows=1.0, look=(-0.8, -0.2), tilt=lambda tl, d: 0.07 * math.sin(tl * 4.5),
                    paw_raise=lambda tl, d: 0.5 * abs(math.sin(tl * 2.2)))])

EP.shot('hungry', lines=['w2'], pre=0.5, post=0.9, music='calm', **NOPUD,
        cam=move(frame_on(WB, 'whisker', zoom=2.4), frame_on(WB, 'whisker', zoom=2.7)),
        actors=[W_B(look=(0.6, 0.1), eye=0.5, smile=0.45), T_C(look=(-0.8, -0.2), brows=0.6)])

EP.shot('poor', lines=['t3'], pre=0.5, post=0.8, music='sad', **NOPUD,
        cam=move(frame_on(TC, 'tiger', zoom=2.4), frame_on(TC, 'tiger', zoom=2.8)),
        actors=[W_B(look=(0.6, 0.1), eye=0.5),
                T_C(look=lambda tl, d: (-0.6, ease(-0.2, 0.7, 0.5, 3.0)(tl, d)), brows=ease(0.6, -0.5, 0.5, 3.0),
                    head_dy=ease(0, 10, 0.5, 3.0), eye=0.85)])

EP.shot('tips', lines=['n8'], pre=0.5, post=0.7, **NOPUD,
        cam=move((640, 1560, 1.75), (545, 1010, 1.75), 1.4, 4.2),
        props_back=[FAR],
        actors=[W_B(look=lambda tl, d: (ease(0.5, -0.7, 0.6, 1.6)(tl, d), -0.3), eye=0.5, tilt=ease(0, -0.2, 0.8, 1.8), head_dx=ease(0, -10, 0.8, 1.8),
                    smile=0.3),
                T_C(look=lambda tl, d: (-0.7, ease(0.6, -0.6, 1.4, 2.6)(tl, d)), brows=-0.2, head_dy=ease(10, 0, 1.4, 2.6))])

EP.shot('pacing', lines=['n9', 'w3'], pre=0.6, gap=0.6, post=0.9, music='tension', fade=True, props=False, tint=(0.86, 0.84, 0.98),
        cam=move((624, 1065, 1.46), (624, 1082, 1.85)), sfx=[(1.0, 'bell'), (4.2, 'bell'), (7.4, 'bell'), (10.6, 'bell'), (13.4, 'bell')],
        props_back=[('house', 0, 0, 1)])


EP.shot('lot', lines=['w4', 'w5'], pre=0.6, gap=0.7, post=0.9, music='wise', fade=True, **NOPUD,
        cam=move(frame_on(WB, 'whisker', zoom=2.3), frame_on(WB, 'whisker', zoom=2.75)),
        actors=[W_B(look=lambda tl, d: (0.5, ease(0.1, -0.9, d - 1.5, d - 0.5)(tl, d)), eye=0.5, smile=0.45,
                    head_dy=lambda tl, d: ease(0, -8, d - 1.5, d - 0.5)(tl, d)),
                T_C(look=(-0.8, -0.2), eye=1.0)])

EP.shot('parted', lines=['n10'], pre=1.2, post=0.8, music='reveal', tint=SILVER, **NOPUD,
        cam=move((660, 380, 1.55), (540, 1215, 1.0), 5.8, 10.2), sfx=[(0.3, 'whoosh')],
        props_back=[MOONP, WASHL, ('clouds', *MOON_AT, 1.0, dict(open=ease(0, 1, 0.2, 3.4))), FAR],
        props_front=[('moonwash', 0, 0, 1, dict(a=ease(0, 1, 2.4, 6.0)))],
        actors=[W_B(look=(0.3, -0.9), eye=0.55, smile=0.5, head_dy=-8), T_C(look=(-0.1, -1.0), eye=1.0, head_dy=-8)])

EP.shot('wish', lines=['w6'], pre=0.7, post=1.1, music='wise', tint=SILVER, **NOPUD,
        cam=move(frame_on(WB, 'whisker', zoom=2.2), frame_on(WB, 'whisker', zoom=2.6)),
        props_front=[('moonwash', 0, 0, 1)],
        actors=[W_B(look=lambda tl, d: (ease(0.3, 0.9, 0.4, 1.4)(tl, d), ease(-0.9, -0.25, 0.4, 1.4)(tl, d)), eye=0.5,
                    smile=0.55, head_dy=-4),
                T_C(look=(-0.7, -0.4), eye=1.0)])

EP.shot('came', lines=['n11'], pre=0.6, post=1.0, tint=SILVER, **NOPUD,
        cam=move(frame_on(TC, 'tiger', zoom=2.5), (MOON_AT[0] - 20, MOON_AT[1] + 70, 1.7), 4.2, 9.5),
        props_back=SKY_OPEN, props_front=[('moonwash', 0, 0, 1)],
        actors=[W_B(look=(0.3, -0.9), eye=0.5, smile=0.5, head_dy=-6),
                T_C(look=(-0.1, -1.0), eye=1.0, head_dy=-8, brows=-0.2, smile=ease(0, 0.6, 2.0, 4.0))])

TCURL = (770, 1716)
EP.shot('richest', lines=['t4'], pre=0.6, post=0.9, music='calm', tint=SILVER, **NOPUD,
        cam=move(two_shot(WB, TCURL, 1.85, lift=120), two_shot(WB, TCURL, 2.1, lift=120)),
        props_front=[('moonwash', 0, 0, 1)],
        actors=[W_B(look=(0.6, 0.4), eye=0.5, smile=0.6),
                Actor('tiger', 'curl', at=TCURL, eye=0.8, head_lift=0.55, look=(-0.3, -0.6), smile=0.8)])

EP.shot('purr', lines=['n12'], pre=0.6, post=0.9, tint=SILVER, **NOPUD,
        cam=move(frame_on(WB, 'whisker', zoom=2.4), frame_on(WB, 'whisker', zoom=2.9)),
        props_front=[('moonwash', 0, 0, 1)],
        actors=[W_B(look=(0.5, 0.5), eye=ease(0.45, 0.06, 0.8, 2.2), smile=0.85, blink=False,
                    head_dx=lambda tl, d: 1.6 * math.sin(tl * 26), tilt=0.05),
                Actor('tiger', 'curl', at=TCURL, eye=ease(0.6, 0.0, 1.0, 3.0), head_lift=ease(0.5, 0.1, 1.0, 3.0), smile=0.8)])

GW0, GW1 = (1180, 1730), (815, 1765)
GWX, GWY = lin(GW0[0], GW1[0], 2.4, 6.0), lin(GW0[1], GW1[1], 2.4, 6.0)
HEAD = ('fish', lambda tl, d: (GWX(tl, d) - 150 * gsc(GWY(tl, d)) if tl < 6.8
                               else lerp(GW1[0] - 150 * gsc(GW1[1]), 640, smooth((tl - 6.8) / 0.6))),
        lambda tl, d: (GWY(tl, d) - 150 * gsc(GWY(tl, d)) if tl < 6.8
                       else lerp(GW1[1] - 150 * gsc(GW1[1]), 1806, smooth((tl - 6.8) / 0.6))), 0.5)
TW = (630, 1722)
EP.shot('week', lines=['n13'], pre=0.9, post=1.0, fade=True, tod='sunset', music='finale', **NOPUD,
        cam=move((560, 1500, 1.35), (590, 1650, 1.6), 0.3, 4.0), sfx=[(2.4, 'footsteps'), (7.1, 'tap')],
        props_back=[TREAS], props_front=[HEAD],
        actors=[Actor('tiger', 'sit', at=TW, look=lambda tl, d: (ease(-0.6, 0.85, 2.2, 3.0)(tl, d), 0.1), eye=1.0,
                      brows=ease(0, 0.4, 2.4, 3.2), smile=ease(0, 0.6, 7.3, 8.8)),
                W_CURL(eye=ease(0.0, 0.6, 2.8, 3.8), head_lift=ease(0, 0.4, 3.0, 4.2), look=(0.8, 0.0), smile=0.4),
                Actor('ginger', 'walk', at=GW0, to=GW1, move=(2.4, 6.0), then='sit', face=-1, head_down=0.15, tail_up=0.35,
                      look=(-0.5, 0.45), eye=0.8, brows=-0.5, tilt=0.1)])

EP.shot('room', lines=['n14'], pre=1.2, post=1.2, tod='sunset', **NOPUD,
        cam=move((560, 1690, 1.7), (575, 1680, 1.9)),
        props_back=[TREAS], props_front=[('fish', 640, 1812, 0.5)],
        actors=[W_CURL(eye=0.3, head_lift=0.2, smile=0.7),
                Actor('tiger', 'curl', at=(598, 1752), eye=0.0, smile=0.8),
                Actor('ginger', 'curl', at=(832, 1772), eye=ease(0.7, 0.0, 1.0, 3.0), head_lift=ease(0.4, 0.05, 1.0, 3.0),
                      smile=ease(0.2, 0.8, 0.5, 2.5))])

EP.shot('end', lines=['w7'], pre=0.9, post=3.5, tint=SILVER, **NOPUD,
        cam=move((580, 1040, 1.0), (590, 930, 1.1)),
        props_back=SKY_OPEN + [FAR, TREAS], props_front=[('moonwash', 0, 0, 1)],
        actors=[W_CURL(smile=0.7, talk=False),
                Actor('tiger', 'curl', at=(598, 1752), eye=0.0, smile=0.8),
                Actor('ginger', 'curl', at=(832, 1772), eye=0.0, smile=0.7)])

# tighten padding a little so the reel stays near three minutes (the framework's extra pauses still apply)
for _s in EP.shots:
    if _s.line_ids and _s.name not in ('end', 'week', 'parted'):
        _s.pre, _s.post = max(0.3, _s.pre - 0.2), max(0.4, _s.post - 0.3)
