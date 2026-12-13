"""Episode 4: The Finger Is Not the Moon (misunderstanding).
Episode-specific props (moon, kite, washing, scrap heap, tyre, chair, bone, roti, bandage, pointing paw, peek mask)
live in this file and are registered into PROPS here, so shared framework code is untouched."""
import random
from whisker.engine import *

S = SPOTS
EP = Episode(
    id='ep04', title='The Finger Is Not the Moon',
    nugget='Look past the finger, to the moon.',
    nugget_sub='Words point at the truth, but they are not the truth. Before you judge, listen for the other half of the sentence.',
    source='Zen moon teaching and Tao Te Ching, chapter 1', tod='dusk', rain=False, seed=4)

EP.lines([
    ('n1', 'narrator', 'Tiger came back from the scrap pile with ears flat, and tail low.'),
    ('t1', 'tiger', "I'm done with Megh!"),
    ('w1', 'whisker', 'Done?'),
    ('t2', 'tiger', 'I heard her. Behind the scrap pile, talking to Bruno. Bruno, of all cats!'),
    ('m0', 'megh', 'Tiger is such a fool.'),
    ('t3a', 'tiger', 'Those exact words. And then, she gave him the chicken bone.'),
    ('t3b', 'tiger', 'The one I left for her, this morning.'),
    ('n2a', 'narrator', 'Whisker said nothing for a while. A kite drifted over the rooftops.'),
    ('n2b', 'narrator', 'Then he raised one paw, and pointed at the sky.'),
    ('w2', 'whisker', 'What is that?'),
    ('t4', 'tiger', 'Your paw.'),
    ('w3', 'whisker', 'Look again.'),
    ('n3', 'narrator', 'Tiger followed the line of it. Past the wires and the washing, up to the pale half moon.'),
    ('t5', 'tiger', 'The moon. Obviously.'),
    ('w4', 'whisker', 'Yet first, you saw my paw. Words are paws, pointing at things. You bit the paw, and never looked where it pointed.'),
    ('w5', 'whisker', "Go. Don't ask her anything. Just look."),
    ('n4', 'narrator', 'Tiger crept back, and peered through a gap, between an old tyre and a broken chair.'),
    ('n5', 'narrator', 'Bruno lay on his side. One leg swollen, wrapped in torn plastic. He could barely lift his head.'),
    ('m1', 'megh', "Eat. You can't hunt like this."),
    ('b1', 'bruno', "Why does the little striped one keep leaving food for you? Doesn't he know you just give it away?"),
    ('m2', 'megh', 'Tiger is such a fool. He gives away his breakfast every single day, and thinks nobody notices.'),
    ('m3', 'megh', "He'd give it to you too, if you'd ever been kind to him. That's why I love him."),
    ('n6b', 'narrator', 'Tiger sat very still. Then walked out, set down the roti saved for later, and pushed it toward Bruno.'),
    ('n7', 'narrator', 'For once, Bruno had nothing to say.'),
    ('t6', 'tiger', 'I almost lost a friend, over half a sentence.'),
    ('w6', 'whisker', 'Most quarrels are fought over half a sentence. Very few survive the other half.'),
    ('w7', 'whisker', 'Before you judge, look past the finger, to the moon.'),
])


# ================================================================ episode props
def _rot(ctx, x, y, s, a=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(a)
    ctx.scale(s, s)


def moon(ctx, x, y, s=1.0, t=0.0, night=0.0, a=1.0):
    """Pale half moon. night=1 sits on top of the night sky's own disc."""
    R = 46
    _rot(ctx, x, y, s, -0.42)
    glow = 0.30 + 0.5 * night
    ctx.set_source(rad_grad(0, 0, R * 0.6, R * 4.2, [(0, (1, 0.98, 0.86, glow * a)), (0.35, (1, 0.95, 0.8, glow * 0.35 * a)),
                                                    (1, (1, 0.95, 0.8, 0))]))
    ellipse(ctx, 0, 0, R * 4.2, R * 4.2)
    ctx.fill()
    ellipse(ctx, 0, 0, R + 1.5, R + 1.5)
    if night:
        setc(ctx, '#232c5c', a)
    else:
        setc(ctx, (1, 0.97, 0.9, 0.16 * a))
    ctx.fill()
    # lit half: right semicircle, closed by a softly bulging terminator
    ctx.new_path()
    ctx.arc(0, 0, R, -math.pi / 2, math.pi / 2)
    ctx.curve_to(-R * 0.22, R * 0.55, -R * 0.22, -R * 0.55, 0, -R)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source(lin_grad(-R * 0.2, 0, R, 0, [(0, (1, 0.97, 0.86, 0.92 * a)), (1, (1, 1, 0.96, 1.0 * a))]))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    for cx, cy, r in ((14, -16, 9), (24, 12, 6), (6, 20, 7), (30, -6, 4), (10, 2, 4)):
        setc(ctx, (0.86, 0.82, 0.72, 0.28 * a))
        ellipse(ctx, cx, cy, r, r * 0.9)
        ctx.fill()
    ctx.restore()
    ctx.restore()


def kite(ctx, x, y, s=1.0, t=0.0):
    wob = math.sin(t * 1.3) * 0.16 + math.sin(t * 2.9) * 0.05
    _rot(ctx, x + math.sin(t * 0.7) * 10, y + math.sin(t * 1.1) * 8, s, 0.35 + wob)
    # string, drooping away below
    ctx.move_to(0, 6)
    ctx.curve_to(-30, 160, -160, 330, -420, 520)
    setc(ctx, (1, 1, 1, 0.55))
    ctx.set_line_width(1.6)
    ctx.stroke()
    # tail ribbons
    for k in range(5):
        yy = 52 + k * 20
        sx = math.sin(t * 3 + k * 0.9) * (6 + k * 3)
        poly(ctx, [(sx - 9, yy), (sx + 9, yy + 5), (sx - 9, yy + 10)])
        setc(ctx, '#ffd23f' if k % 2 else '#3ab7a5')
        ctx.fill()
    ctx.move_to(0, 46)
    ctx.curve_to(4, 80, -6, 120, math.sin(t * 3 + 4) * 20, 160)
    setc(ctx, '#7a4a3a')
    ctx.set_line_width(1.5)
    ctx.stroke()
    pts = [(0, -52), (38, 0), (0, 46), (-38, 0)]
    poly(ctx, pts)
    fill_stroke(ctx, '#e8483a', 3)
    poly(ctx, [(0, -52), (38, 0), (0, 0)])
    setc(ctx, '#ffb52e')
    ctx.fill()
    poly(ctx, [(0, 46), (-38, 0), (0, 0)])
    setc(ctx, '#f6d35a')
    ctx.fill()
    ctx.move_to(0, -52)
    ctx.line_to(0, 46)
    ctx.move_to(-38, 0)
    ctx.curve_to(-12, -14, 12, -14, 38, 0)
    setc(ctx, LINE)
    ctx.set_line_width(2)
    ctx.stroke()
    poly(ctx, pts)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.restore()


def washing(ctx, x, y, s=1.0, t=0.0):
    """Washing line across the lane. (x, y) = left end; spans 570*s."""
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
    items = [(0.16, '#e9584a', 'kurta'), (0.33, '#f4ead6', 'cloth'), (0.5, '#3a8fb5', 'kurta'), (0.66, '#f0b23a', 'cloth'),
             (0.83, '#c85a9a', 'cloth')]
    for k, (u, col, kind) in enumerate(items):
        px, py = pt(u)
        sw = math.sin(t * 1.4 + k * 1.3) * 0.07
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(sw)
        ctx.scale(s, s)
        if kind == 'kurta':
            poly(ctx, [(-22, 0), (22, 0), (40, 22), (30, 32), (20, 22), (22, 84), (-22, 84), (-20, 22), (-30, 32), (-40, 22)])
        else:
            poly(ctx, [(-24, 0), (24, 0), (26, 70 + 6 * math.sin(t * 2 + k)), (-22, 66)])
        fill_stroke(ctx, col, 2.2)
        ctx.restore()


def heap(ctx, x, y, s=1.0, t=0.0):
    """Big scrap heap seen up close. (x, y) = ground centre; about 560 wide, 330 tall at s=1."""
    rnd = random.Random(21)
    _rot(ctx, x, y, s)
    # corrugated sheet leaning at the back
    ctx.save()
    ctx.translate(-150, -150)
    ctx.rotate(-0.2)
    ctx.rectangle(-120, -150, 240, 300)
    fill_stroke(ctx, '#8d9aa0', 4)
    for k in range(11):
        xx = -110 + k * 22
        ctx.move_to(xx, -148)
        ctx.line_to(xx, 148)
        setc(ctx, '#6c787e' if k % 2 else '#aab5b8')
        ctx.set_line_width(4)
        ctx.stroke()
    for _ in range(7):
        setc(ctx, '#a0582a', 0.55)
        ellipse(ctx, rnd.uniform(-100, 100), rnd.uniform(-130, 130), rnd.uniform(10, 28), rnd.uniform(6, 16))
        ctx.fill()
    ctx.restore()
    # bicycle wheel
    ellipse(ctx, 150, -215, 78, 78)
    setc(ctx, '#2c2828')
    ctx.set_line_width(9)
    ctx.stroke()
    for k in range(12):
        a = k * math.pi / 6
        ctx.move_to(150, -215)
        ctx.line_to(150 + math.cos(a) * 74, -215 + math.sin(a) * 74)
    setc(ctx, (0.75, 0.75, 0.72, 0.8))
    ctx.set_line_width(1.6)
    ctx.stroke()
    ellipse(ctx, 150, -215, 8, 8)
    fill_stroke(ctx, '#8a8a86', 2)
    # the pile itself
    cols = ['#6b5a4a', '#7c6a52', '#545a5e', '#8a6c4a', '#5c4a3c', '#9a8a6a', '#7a4a3a', '#4f6a72', '#a8763a']
    for k in range(46):
        cx = rnd.uniform(-270, 270)
        cy = -rnd.uniform(0, 250) * (1 - (abs(cx) / 290) ** 1.5)
        w, h = rnd.uniform(50, 130), rnd.uniform(22, 60)
        ctx.save()
        ctx.translate(cx, cy - h / 2)
        ctx.rotate(rnd.uniform(-0.5, 0.5))
        ctx.rectangle(-w / 2, -h / 2, w, h)
        fill_stroke(ctx, rnd.choice(cols), 3.5)
        if rnd.random() < 0.35:
            ctx.move_to(-w / 2 + 6, 0)
            ctx.line_to(w / 2 - 6, 0)
            setc(ctx, (0, 0, 0, 0.25))
            ctx.set_line_width(2)
            ctx.stroke()
        ctx.restore()
    # a pipe, an oil tin and a paint bucket in front
    ctx.save()
    ctx.translate(-210, -26)
    ctx.rotate(0.12)
    ctx.rectangle(-90, -13, 180, 26)
    fill_stroke(ctx, '#7f8a8c', 3.5)
    ellipse(ctx, 90, 0, 7, 13)
    fill_stroke(ctx, '#3a3a3a', 2.5)
    ctx.restore()
    ctx.rectangle(190, -78, 62, 78)
    fill_stroke(ctx, '#d8a83a', 3.5)
    ctx.rectangle(198, -56, 46, 26)
    fill_stroke(ctx, '#c4502a', 2)
    ellipse(ctx, 221, -78, 31, 8)
    fill_stroke(ctx, '#b88a2a', 3)
    # soft ground shadow
    setc(ctx, (0.1, 0.06, 0.05, 0.22))
    ellipse(ctx, 0, 4, 300, 20)
    ctx.fill()
    ctx.restore()


def tyre(ctx, x, y, s=1.0, t=0.0):
    """Old tyre standing on its edge, slightly tilted. (x, y) = ground contact."""
    _rot(ctx, x, y, s)
    setc(ctx, (0.1, 0.06, 0.05, 0.28))
    ellipse(ctx, 6, 2, 110, 16)
    ctx.fill()
    ctx.translate(0, -108)
    ctx.scale(0.86, 1)
    ellipse(ctx, 0, 0, 112, 112)
    fill_stroke(ctx, '#2b2727', 5)
    for k in range(26):
        a = k * math.pi / 13
        ctx.move_to(math.cos(a) * 96, math.sin(a) * 96)
        ctx.line_to(math.cos(a + 0.1) * 110, math.sin(a + 0.1) * 110)
    setc(ctx, '#151313')
    ctx.set_line_width(5)
    ctx.stroke()
    ellipse(ctx, 0, 0, 84, 84)
    setc(ctx, (0.33, 0.3, 0.29, 0.9))
    ctx.set_line_width(4)
    ctx.stroke()
    ellipse(ctx, 0, 0, 56, 56)
    ctx.set_source(lin_grad(0, -56, 0, 56, [(0, '#3a2c26'), (1, '#6a5240')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.arc(0, 0, 100, -2.4, -1.2)
    setc(ctx, (1, 0.9, 0.75, 0.22))
    ctx.set_line_width(7)
    ctx.stroke()
    ctx.restore()


def chair(ctx, x, y, s=1.0, t=0.0):
    """Broken wooden chair: one leg snapped, leaning. (x, y) = ground centre."""
    _rot(ctx, x, y, s, 0.13)
    wood, dark = '#a8743f', '#7c5228'
    setc(ctx, (0.1, 0.06, 0.05, 0.25))
    ellipse(ctx, 0, 4, 90, 13)
    ctx.fill()

    def bar(x0, y0, x1, y1, w=15, col=wood):
        ctx.save()
        ctx.translate(x0, y0)
        ctx.rotate(math.atan2(y1 - y0, x1 - x0))
        ctx.rectangle(0, -w / 2, math.hypot(x1 - x0, y1 - y0), w)
        fill_stroke(ctx, col, 3)
        ctx.restore()
    bar(52, -112, 52, 0, col=dark)          # far legs
    bar(-40, -112, -40, -52, col=dark)      # snapped far leg
    for k in range(3):                      # back slats
        bar(-56 + k * 4, -196 - k * 0 + k * 0, 54, -196, 0.1)
    bar(-58, -250, -58, -108)               # back posts
    bar(60, -250, 60, -108)
    bar(-62, -242, 64, -242, 17)
    bar(-58, -196, 60, -196, 13)
    bar(-58, -158, 26, -158, 13)            # one slat hangs loose
    ctx.save()
    ctx.translate(26, -158)
    ctx.rotate(0.55)
    ctx.rectangle(0, -6, 36, 12)
    fill_stroke(ctx, wood, 3)
    ctx.restore()
    poly(ctx, [(-72, -122), (72, -122), (84, -98), (-84, -98)])   # seat
    fill_stroke(ctx, '#bd8548', 3.5)
    bar(-70, -100, -74, 0)                  # near legs
    bar(70, -100, 76, 0)
    for xx, yy in ((-30, -112), (20, -108), (-60, -210)):
        ctx.move_to(xx, yy)
        ctx.line_to(xx + 22, yy + 3)
    setc(ctx, (0.3, 0.18, 0.08, 0.5))
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.restore()


def bone(ctx, x, y, s=1.0, t=0.0):
    _rot(ctx, x, y, s, -0.25)
    setc(ctx, (0, 0, 0, 0.2))
    ellipse(ctx, 0, 10, 46, 8)
    ctx.fill()
    ctx.rectangle(-30, -7, 60, 14)
    for k in (-1, 1):
        ctx.new_sub_path()
        ctx.arc(k * 32, -8, 10, 0, 2 * math.pi)
        ctx.new_sub_path()
        ctx.arc(k * 32, 8, 10, 0, 2 * math.pi)
    path = ctx.copy_path()
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()
    ctx.append_path(path)
    setc(ctx, '#f6ecd6')
    ctx.fill()
    # a scrap of meat left on one end
    ellipse(ctx, 18, -2, 15, 11)
    fill_stroke(ctx, '#c8794a', 2.5)
    ctx.restore()


def roti(ctx, x, y, s=1.0, t=0.0):
    _rot(ctx, x, y, s)
    setc(ctx, (0, 0, 0, 0.2))
    ellipse(ctx, 0, 6, 58, 17)
    ctx.fill()
    ellipse(ctx, 0, 0, 54, 17)
    fill_stroke(ctx, '#ecc98c', 3)
    rnd = random.Random(5)
    for _ in range(9):
        a, r = rnd.uniform(0, 6.28), rnd.uniform(0, 0.8)
        setc(ctx, '#9a6230', 0.75)
        ellipse(ctx, math.cos(a) * 44 * r, math.sin(a) * 12 * r, rnd.uniform(3, 8), rnd.uniform(1.5, 3.5))
        ctx.fill()
    ctx.restore()


def hurt_leg(ctx, x, y, s=1.0, t=0.0):
    """Bruno's swollen back leg, wrapped in a strip of torn plastic. (x, y, s) = the curled cat's x, y, drawn scale."""
    P = BRUNO
    _rot(ctx, x + 96 * s, y - 34 * s, s, 0.2)
    ctx.move_to(-34, -20)
    ctx.curve_to(10, -40, 70, -30, 112, -14)
    ctx.curve_to(128, -6, 128, 16, 108, 18)
    ctx.curve_to(70, 22, 10, 26, -34, 20)
    ctx.close_path()
    fill_stroke(ctx, P['body'], 4, P['line'])
    ellipse(ctx, 112, 2, 17, 15)
    fill_stroke(ctx, P['light'], 3, P['line'])
    for k in (-1, 0, 1):
        ctx.move_to(118 + abs(k) * -2, 2 + k * 6)
        ctx.line_to(128, 2 + k * 7)
    setc(ctx, P['line'])
    ctx.set_line_width(2)
    ctx.stroke()
    # swelling: the wrap bulges
    ctx.move_to(22, -38)
    ctx.curve_to(40, -46, 70, -42, 82, -30)
    ctx.line_to(84, 24)
    ctx.curve_to(66, 34, 38, 34, 20, 26)
    ctx.close_path()
    path = ctx.copy_path()
    setc(ctx, '#cfe6ee')
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    for k in range(7):
        ctx.move_to(14 + k * 12, -50)
        ctx.line_to(24 + k * 12, 40)
        setc(ctx, '#5aa0d0', 0.85)
        ctx.set_line_width(4)
        ctx.stroke()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, (0.2, 0.25, 0.3))
    ctx.set_line_width(3)
    ctx.stroke()
    # knot with two loose ends that stir in the air
    fl = math.sin(t * 2.3) * 5
    poly(ctx, [(50, -40), (36, -72 + fl), (52, -66 + fl), (56, -42)])
    fill_stroke(ctx, '#e6f2f6', 2.5, (0.2, 0.25, 0.3))
    poly(ctx, [(56, -40), (80, -64 - fl), (70, -48), (62, -38)])
    fill_stroke(ctx, '#bcdcea', 2.5, (0.2, 0.25, 0.3))
    ellipse(ctx, 54, -40, 8, 7)
    fill_stroke(ctx, '#e6f2f6', 2.5, (0.2, 0.25, 0.3))
    ctx.restore()


def point_paw(ctx, x, y, s=1.0, t=0.0, r=1.0):
    """Whisker's raised foreleg, pointing up at the sky. (x, y, s) = sitting Whisker's x, y, drawn scale. r 0..1."""
    if r < 0.02:
        return
    P = WHISKER
    lx = x + 24 * s
    # hide the resting leg behind a patch of chest fur
    ctx.rectangle(lx - 17 * s, y - 84 * s, 24 * s, 66 * s)
    setc(ctx, P['white'])
    ctx.fill()
    ctx.rectangle(lx + 7 * s, y - 84 * s, 11 * s, 66 * s)
    setc(ctx, P['body'])
    ctx.fill()
    ang = lerp(math.pi / 2, -1.02, smooth(r)) + math.sin(t * 1.7) * 0.012 * r
    _rot(ctx, lx + 6 * s, y - 84 * s, s, ang)
    L = 112
    ctx.move_to(0, -17)
    ctx.line_to(L - 10, -13)
    ctx.curve_to(L + 12, -13, L + 12, 13, L - 10, 13)
    ctx.line_to(0, 17)
    ctx.curve_to(-14, 12, -14, -12, 0, -17)
    ctx.close_path()
    path = ctx.copy_path()
    ctx.set_source(lin_grad(0, 0, L, 0, [(0, P['body']), (0.42, P['body']), (0.6, P['white']), (1, P['white'])]))
    ctx.fill()
    ctx.append_path(path)
    setc(ctx, P['line'])
    ctx.set_line_width(4)
    ctx.stroke()
    for k in (-1, 1):
        ctx.move_to(L - 4, k * 5)
        ctx.line_to(L + 5, k * 5.5)
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.restore()


def peek(ctx, x, y, s=1.0, t=0.0):
    """Screen-space mask: we look through the gap between the tyre (left) and the chair (right)."""
    ctx.save()
    ctx.identity_matrix()
    dark = (0.085, 0.06, 0.055, 0.97)
    sway = math.sin(t * 0.8) * 6
    ellipse(ctx, -210 + sway, 1020, 520, 900)          # tyre edge
    setc(ctx, dark)
    ctx.fill()
    ctx.arc(-210 + sway, 1020, 470, -1.1, 1.1)
    setc(ctx, (0.2, 0.17, 0.16, 0.9))
    ctx.set_line_width(10)
    ctx.stroke()
    ctx.save()                                         # chair post and slats
    ctx.translate(900 - sway, 960)
    ctx.rotate(0.07)
    setc(ctx, dark)
    ctx.rectangle(-70, -1200, 400, 2400)
    ctx.fill()
    for yy in (-560, 250):
        ctx.rectangle(-260, yy, 220, 90)
        ctx.fill()
    ctx.restore()
    ctx.rectangle(0, 1620, W, 400)                     # heap edge below
    ctx.set_source(lin_grad(0, 1620, 0, 1760, [(0, (0.085, 0.06, 0.055, 0)), (1, dark)]))
    ctx.fill()
    ctx.restore()


PROPS.update(moon=moon, kite=kite, washing=washing, heap=heap, tyre=tyre, chair=chair, bone=bone, roti=roti,
             hurt_leg=hurt_leg, point_paw=point_paw, peek=peek)

# ================================================================ staging
MOON_AT = (700, 262)
MOON = ('moon', *MOON_AT, 1.0)
MOON_N = ('moon', *MOON_AT, 1.0, dict(night=1.0))
WASH = ('washing', 255, 500, 1.0)
SKYP = [MOON, WASH]


def kite_p(x0, y0, x1, y1, sc=1.0):
    return ('kite', ease(x0, x1), ease(y0, y1), sc)


NOPUD = dict(puddle_on=False)
WS = (330, 1790)                       # Whisker on the cardboard
WSC = depth_scale(WS[1])
TS = (650, 1782)                       # Tiger beside him
W_SIT = lambda **k: Actor('whisker', 'sit', at=WS, **k)
W_CURL = lambda **k: Actor('whisker', 'curl', at=S['CARD'], **k)
PAW = lambda r: ('point_paw', WS[0], WS[1], WSC, dict(r=r))

# behind the scrap pile (alley with props=False and our own clutter)
HID = dict(props=False, rays=0.12)
GY = 1660
T_GAP = (405, 1650)
MEGH_AT = (660, GY + 6)
BRUNO_AT = (870, GY + 12)
BSC = depth_scale(BRUNO_AT[1]) * 1.05
HEAP = ('heap', 745, 1600, 0.95)
TYRE = ('tyre', 270, 1688, 0.92)
CHAIR = ('chair', 535, 1672, 0.74)
LEG = ('hurt_leg', BRUNO_AT[0], BRUNO_AT[1], BSC)
BONE_REST = (720, 1700)
BONE_GIVEN = (775, 1704)
HWIDE = (590, 1490, 1.42)
megh = lambda **k: Actor('megh', 'sit', at=MEGH_AT, **k)
bruno = lambda **k: Actor('bruno', 'curl', at=BRUNO_AT, **k)

# ================================================================ shots
EP.shot('title', dur=4.0, cam=move((560, 620, 1.05), (540, 940, 1.02)), music='intro', **NOPUD, rays=0.25,
        props_back=SKYP + [kite_p(250, 300, 330, 250, 0.8)],
        actors=[W_CURL()])

EP.shot('arrives', lines=['n1'], pre=0.5, post=0.9, music='sad', **NOPUD,
        cam=move((640, 1620, 1.45), (520, 1650, 1.7)), sfx=[(0.3, 'footsteps'), (3.35, 'thud')],
        actors=[W_CURL(),
                Actor('tiger', 'walk', at=(1130, 1770), to=TS, move=(0.2, 3.3), then='curl', head_down=0.32, tail_up=0.12,
                      eye=0.75, head_lift=0.0)])

EP.shot('done', lines=['t1', 'w1'], pre=0.3, gap=0.9, post=0.6, music='tension', **NOPUD,
        cam=move((500, 1650, 1.75), (480, 1650, 1.9)),
        actors=[W_CURL(eye=0.0, eye_open_r=ease(0.0, 0.85, 1.6, 2.2), head_lift=ease(0, 0.25, 1.8, 2.6)),
                Actor('tiger', 'curl', at=TS, eye=1.0, head_lift=ease(0.2, 0.8, 0, 0.5), look=(-0.6, 0))])

EP.shot('heard', lines=['t2'], pre=0.3, post=0.5, **NOPUD,
        cam=move(frame_on(TS, 'tiger', zoom=2.3), frame_on(TS, 'tiger', zoom=2.6)),
        actors=[W_SIT(look=(0.7, 0.1), eye=0.6),
                Actor('tiger', 'sit', at=TS, look=(-0.7, -0.1), brows=1.1, mood='alert', fur_spiky=1,
                      tilt=lambda tl, d: 0.07 * math.sin(tl * 4.2))])

EP.shot('flash', lines=['m0', 't3a'], pre=0.7, gap=0.8, post=0.7, fade=True, tint=(0.84, 0.9, 1.1), **HID,
        cam=move((680, 1580, 2.3), (687, 1576, 2.55)),
        props_back=[HEAP, ('bone', ease(BONE_REST[0], BONE_GIVEN[0] + 30, 5.2, 7.0), BONE_REST[1], 0.62)],
        props_front=[('peek', 0, 0, 1)],
        actors=[megh(look=(0.8, 0.25), eye=0.8, smile=0.5, tilt=0.1)])

EP.shot('wobble', lines=['t3b'], pre=0.5, post=1.0, fade=True, music='sad', **NOPUD,
        cam=move(frame_on(TS, 'tiger', zoom=2.6), frame_on(TS, 'tiger', zoom=2.9)),
        actors=[W_SIT(look=(0.7, 0.1), eye=0.6),
                Actor('tiger', 'sit', at=TS, look=(-0.2, 0.8), eye=0.7, brows=-0.4, head_dy=ease(0, 14), tilt=-0.08)])

EP.shot('silence', lines=['n2a'], pre=0.6, post=1.0, music='wise', **NOPUD,
        cam=move((500, 1500, 1.5), (560, 520, 1.5), 0.2, 5.2),
        props_back=SKYP + [kite_p(180, 420, 560, 300, 1.0)],
        actors=[W_SIT(look=(0.2, -0.6), eye=0.55, smile=0.2),
                Actor('tiger', 'sit', at=TS, look=(-0.2, 0.8), eye=0.7, brows=-0.4, head_dy=14, tilt=-0.08)])

EP.shot('raises', lines=['n2b'], pre=0.4, post=0.9, **NOPUD,
        cam=move((490, 1620, 1.8), (500, 1590, 1.9)),
        props_front=[PAW(ease(0, 1, 1.0, 2.6))],
        actors=[W_SIT(look=(0.6, -0.5), eye=0.6, smile=0.3),
                Actor('tiger', 'sit', at=TS, look=lambda tl, d: (-0.7, ease(0.6, -0.2, 1.5, 2.8)(tl, d)), eye=ease(0.7, 1, 1.5, 2.8), head_dy=ease(14, 0, 1.5, 2.8))])

EP.shot('what', lines=['w2', 't4', 'w3'], pre=0.3, gap=0.7, post=0.8, **NOPUD,
        cam=move((500, 1590, 1.9), (505, 1575, 2.05)),
        props_front=[PAW(1)],
        actors=[W_SIT(look=(0.7, 0.0), eye=0.55, smile=0.4),
                Actor('tiger', 'sit', at=TS, look=(-0.8, -0.35), tilt=0.14, brows=0.2)])

EP.shot('follow', lines=['n3'], pre=0.6, post=0.9, **NOPUD,
        cam=move((470, 1560, 2.0), (MOON_AT[0] - 30, MOON_AT[1] + 60, 2.1), 0.5, 6.2),
        props_back=SKYP + [kite_p(330, 380, 450, 330, 0.9)], props_front=[PAW(1)],
        actors=[W_SIT(look=(0.7, -0.6), eye=0.55, smile=0.4),
                Actor('tiger', 'sit', at=TS, look=(0.1, -1.0), head_dy=-8, eye=1.0)])

EP.shot('moon', lines=['t5'], pre=0.9, gap=0.5, post=1.2, music='reveal', **NOPUD,
        cam=move((MOON_AT[0] - 30, MOON_AT[1] + 60, 2.1), (MOON_AT[0] - 10, MOON_AT[1] + 20, 2.7)),
        props_back=SKYP + [kite_p(450, 330, 540, 300, 0.9)])

EP.shot('bit', lines=['w4'], pre=0.5, post=0.8, music='wise', **NOPUD,
        cam=move(frame_on(WS, 'whisker', zoom=2.2), frame_on(WS, 'whisker', zoom=2.55)),
        props_front=[PAW(ease(1, 0, 0.2, 1.8))],
        actors=[W_SIT(look=(0.6, 0.05), eye=0.5, smile=0.45),
                Actor('tiger', 'sit', at=TS, look=(-0.8, 0.0), eye=1.0)])

EP.shot('go', lines=['w5'], pre=0.5, post=1.0, **NOPUD,
        cam=move((500, 1620, 1.85), (510, 1630, 1.7)),
        actors=[W_SIT(look=(0.7, 0.0), eye=0.5, smile=0.5),
                Actor('tiger', 'sit', at=TS, look=lambda tl, d: (-0.7, ease(0.5, -0.1, 2.5, 3.5)(tl, d)), brows=0.2, tilt=ease(0, 0.15, 3, 4))])

EP.shot('creeps', lines=['n4'], pre=0.7, post=0.8, fade=True, music='tension', **HID,
        cam=move((560, 1500, 1.5), (520, 1510, 1.75)), sfx=[(0.4, 'footsteps')],
        props_back=[HEAP], props_front=[TYRE, CHAIR, LEG],
        actors=[megh(look=(0.8, 0.3), eye=0.8), bruno(eye=0.4, head_lift=0.05),
                Actor('tiger', 'walk', at=(150, 1650), to=T_GAP, move=(0.3, 3.6), then='sit', head_down=0.3, tail_up=0.2,
                      look=(0.9, 0.0), eye=1.0, brows=0.5)])

EP.shot('bruno', lines=['n5'], pre=0.6, post=0.9, music='sad', **HID,
        cam=move((790, 1590, 1.9), (835, 1600, 2.3)),
        props_back=[HEAP, ('bone', *BONE_REST, 0.62)], props_front=[LEG],
        actors=[megh(look=(0.8, 0.4), eye=0.75),
                bruno(eye=0.45, head_lift=lambda tl, d: 0.05 + 0.3 * smooth((tl - 5.6) / 1.0) * (1 - smooth((tl - 7.4) / 1.0)))])

EP.shot('eat', lines=['m1', 'b1'], pre=0.5, gap=0.7, post=0.7, **HID,
        cam=move((755, 1585, 2.0), (765, 1590, 2.15)),
        props_back=[HEAP, ('bone', ease(BONE_REST[0], BONE_GIVEN[0], 0.4, 1.6), ease(BONE_REST[1], BONE_GIVEN[1], 0.4, 1.6), 0.62)],
        props_front=[LEG],
        actors=[megh(look=(0.8, 0.45), eye=0.8, smile=0.3, head_dx=ease(0, 14, 0.3, 1.2)),
                bruno(eye=0.6, head_lift=ease(0.1, 0.4, 2.5, 3.5), look=(-0.7, -0.2))])

EP.shot('fool', lines=['m2'], pre=0.6, post=0.5, music='calm', **HID,
        cam=move(frame_on(MEGH_AT, 'megh', zoom=2.5), frame_on(MEGH_AT, 'megh', zoom=2.9)),
        props_back=[HEAP, ('bone', *BONE_GIVEN, 0.62)], props_front=[LEG],
        actors=[megh(look=(0.5, -0.1), eye=0.85, smile=0.9, tilt=lambda tl, d: 0.1 + 0.04 * math.sin(tl * 1.4)),
                bruno(eye=0.6, head_lift=0.4, look=(-0.7, -0.2))])

EP.shot('love', lines=['m3'], pre=0.5, post=1.3, music='reveal', **HID,
        cam=move(frame_on(T_GAP, 'tiger', zoom=2.5), frame_on(T_GAP, 'tiger', zoom=3.1)),
        props_back=[HEAP], props_front=[TYRE, CHAIR],
        actors=[Actor('tiger', 'sit', at=T_GAP, look=(0.85, 0.0), eye=1.0, brows=ease(0.5, -0.3, 1, 4),
                      smile=ease(0, 0.7, 5.5, 7.5), tilt=ease(0, 0.1, 5, 7))])

ROTI_FROM, ROTI_TO = (590, 1742), (740, 1740)
T_OUT = (510, 1736)
EP.shot('roti', lines=['n6b'], pre=0.3, post=1.0, music='finale', **HID, cam=move(HWIDE, (640, 1530, 1.6)),
        sfx=[(2.2, 'footsteps')],
        props_back=[HEAP, TYRE, CHAIR, ('bone', *BONE_GIVEN, 0.62)],
        props_front=[LEG, ('roti', ease(ROTI_FROM[0], ROTI_TO[0], 6.2, 7.8), ROTI_FROM[1], 0.6,
                           dict(show=lambda tl, d: 1 if tl > 4.6 else 0))],
        actors=[megh(look=lambda tl, d: (ease(0.8, -0.8, 2.4, 3.4)(tl, d), 0.3), eye=0.9, smile=0.9),
                bruno(eye=ease(0.6, 1.0, 3, 4), head_lift=ease(0.3, 0.7, 3, 4.5), look=(-0.8, 0.1)),
                Actor('tiger', 'walk', at=T_GAP, to=T_OUT, move=(2.2, 4.3), then='sit', look=(0.8, 0.5), eye=0.9,
                      smile=0.8, tail_up=0.9, face=1)])

EP.shot('nothing', lines=['n7'], pre=0.6, post=1.5, **HID,
        cam=move((815, 1600, 2.1), (805, 1600, 2.4)),
        props_back=[HEAP, ('bone', *BONE_GIVEN, 0.62)], props_front=[LEG, ('roti', *ROTI_TO, 0.6)],
        actors=[megh(look=(-0.4, 0.4), eye=0.8, smile=0.9),
                bruno(eye=1.0, head_lift=0.7, look=lambda tl, d: (-0.8, 0.5 - smooth((tl - 2.2) / 0.8) * 0.5))])

EP.shot('later', lines=['t6', 'w6'], pre=2.3, gap=0.9, post=1.1, card='Later', fade=True, tod='night', **NOPUD,
        cam=move((600, 640, 1.25), (500, 1625, 1.9), 0.3, 3.0), props_back=[MOON_N, WASH],
        actors=[W_SIT(look=(0.6, 0.3), eye=0.5, smile=0.6),
                Actor('tiger', 'curl', at=(640, 1786), eye=0.8, head_lift=0.45, look=(-0.5, -0.5), smile=0.5)])

EP.shot('end', lines=['w7'], pre=0.8, post=3.5, tod='night', **NOPUD,
        cam=move((560, 1010, 1.0), (580, 930, 1.12)), props_back=[MOON_N, WASH],
        actors=[W_SIT(look=(0.4, -0.7), eye=0.5, smile=0.6),
                Actor('tiger', 'curl', at=(640, 1786), eye=0.5, head_lift=0.3, look=(0.3, -0.8), smile=0.7)])
