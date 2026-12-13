"""Episode 13: When the Way Is Lost, There Are Rules (morality).
Episode-specific props (Amma, her fish cart, pomfret, crows on a wire) live in this file."""
import math, random
import cairo
from whisker.engine import *
from whisker.art import crow as _crow, drum as _drum

S = SPOTS
EP = Episode(
    id='ep13', title='When the Way Is Lost, There Are Rules',
    nugget='When you truly see someone, you need no rule.',
    nugget_sub="Morality isn't remembering rules. It's remembering others. Real goodness is what you do when nobody is watching.",
    source='Tao Te Ching, chapter 38', tod='night', rain=False, seed=13)

EP.lines([
    ('n1', 'narrator', 'Every evening, old Amma the fish-seller pushed her cart past the alley. And every evening, she tossed the cats her leftover scraps.'),
    ('n2', 'narrator', 'But one night, her grandson came running. Amma hurried away, and left the cart behind.'),
    ('n2b', 'narrator', 'The basket was still half full. And nobody was watching.'),
    ('t1', 'tiger', 'Whisker... is there a rule about this?'),
    ('w1', 'whisker', 'About what?'),
    ('t2', 'tiger', "About taking fish when nobody is there. Kaalu says the street belongs to whoever is fastest."),
    ('t2b', 'tiger', "So it's not really stealing. It's more like... finding."),
    ('w2', 'whisker', 'Hmm. That is a lot of thinking.'),
    ('t3', 'tiger', "So it's allowed?"),
    ('w3', 'whisker', 'When cats need a rule to tell them not to take, they have already forgotten something.'),
    ('w3b', 'whisker', 'Go and look again. Not at the fish. At the cart.'),
    ('n3', 'narrator', 'Tiger looked. The wheels were worn almost flat. The handle was wrapped in old cloth. And in a corner sat a little tin of coins, and a photo of a small boy.'),
    ('n4', 'narrator', 'Tiger thought of the scraps she threw every single evening. Even when her basket was nearly empty.'),
    ('n4b', 'narrator', 'Tiger stopped thinking about rules.'),
    ('n5', 'narrator', 'At midnight, Tiger sat on top of the cart. Two crows watched from the wire. And Kaalu prowled in the shadows.'),
    ('t4', 'tiger', 'Not tonight, Kaalu.'),
    ('k1', 'kaalu', 'Who made you the fish guard?'),
    ('t5', 'tiger', "Nobody. That's the point."),
    ('n6', 'narrator', 'Kaalu looked at Tiger for a long moment. Then he wandered away.'),
    ('n7', 'narrator', 'At dawn, Amma came hurrying back. She pulled back the cloth, and stopped. Every fish was there.'),
    ('n8', 'narrator', 'She laughed. And she set the fattest pomfret in front of Tiger. Not a scrap. The best one.'),
    ('t6', 'tiger', "I didn't need a rule. I just had to look at her properly."),
    ('w4', 'whisker', "The rule says, don't. The heart says, how could I?"),
    ('w4b', 'whisker', 'The second one never needs to be written down.'),
    ('w5', 'whisker', 'When you truly see someone, you need no rule.'),
])

# ------------------------------------------------------------------ episode props
SARI, SARI_SH, BORDER, SKIN, SKIN_SH = '#efe8da', '#d3c9b6', '#b98f8a', '#b57a55', '#8f5a3c'


def _rot(px, py, a):
    return px * math.cos(a) - py * math.sin(a), px * math.sin(a) + py * math.cos(a)


def amma(ctx, x, y, s=1.0, t=0.0, face=-1, phase=0.0, bend=0.36, laugh=0.0, hand=(95, -300), worry=0.0):
    """Old fish-seller in a faded white sari, side view. (x, y) = feet. face=-1 looks left."""
    ctx.save()
    ctx.translate(x, y - abs(math.sin(phase)) * 7 * s)
    ctx.scale(s * face, s)
    sw = math.sin(phase) * 22
    bend = bend + laugh * 0.05 * math.sin(t * 11)
    setc(ctx, (0, 0, 0, 0.22))
    ellipse(ctx, 0, 4, 95, 16)
    ctx.fill()
    # feet in chappals
    for fx in (-22 - sw, 36 + sw):
        ellipse(ctx, fx + 12, -6, 30, 10)
        fill_stroke(ctx, SKIN_SH, 3)
        ellipse(ctx, fx + 10, 0, 34, 6)
        setc(ctx, '#3a2a22')
        ctx.fill()
    # skirt of the sari, with pleats
    ctx.move_to(-72, -8)
    ctx.curve_to(-30, 2, 40, 2, 80, -10)
    ctx.curve_to(74, -150, 66, -260, 58, -345)
    ctx.line_to(-52, -345)
    ctx.curve_to(-62, -240, -70, -120, -72, -8)
    ctx.set_source(lin_grad(-72, 0, 80, 0, [(0, SARI_SH), (0.45, SARI), (1, '#ddd3c0')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    setc(ctx, SARI_SH)
    ctx.set_line_width(3)
    for k in range(5):
        px = 10 + k * 13
        ctx.move_to(px, -330)
        ctx.curve_to(px + 4, -200, px + 8 + sw * 0.2, -90, px + 12 + sw * 0.3, -6)
        ctx.stroke()
    ctx.move_to(-70, -26)
    ctx.curve_to(-30, -14, 40, -14, 79, -28)
    setc(ctx, BORDER, 0.85)
    ctx.set_line_width(9)
    ctx.stroke()
    # torso leaning forward
    ctx.save()
    ctx.translate(0, -335)
    ctx.rotate(bend)
    ellipse(ctx, -30, -130, 52, 80)          # rounded old back
    fill_stroke(ctx, SARI_SH, 4)
    ctx.move_to(-56, 6)
    ctx.line_to(60, 6)
    ctx.curve_to(62, -80, 58, -150, 40, -205)
    ctx.line_to(-40, -205)
    ctx.curve_to(-62, -140, -62, -60, -56, 6)
    fill_stroke(ctx, SARI, 4)
    # pallu across the chest
    ctx.move_to(58, -20)
    ctx.curve_to(30, -90, -10, -160, -40, -200)
    ctx.line_to(-12, -205)
    ctx.curve_to(20, -150, 50, -100, 61, -50)
    ctx.close_path()
    setc(ctx, SARI_SH)
    ctx.fill()
    ctx.move_to(58, -20)
    ctx.curve_to(30, -90, -10, -160, -40, -200)
    setc(ctx, BORDER, 0.85)
    ctx.set_line_width(6)
    ctx.stroke()
    # head: pallu hood, face in profile
    hb = laugh * 5 * math.sin(t * 11)
    ctx.translate(0, hb)
    ctx.move_to(-52, -200)
    ctx.curve_to(-78, -260, -50, -335, 14, -332)
    ctx.curve_to(52, -330, 62, -300, 58, -280)
    ctx.curve_to(30, -290, 0, -250, 6, -196)
    ctx.close_path()
    fill_stroke(ctx, SARI, 4)
    ellipse(ctx, 24, -255, 44, 52)
    fill_stroke(ctx, SKIN, 3.5)
    ctx.move_to(-8, -292)                      # grey hair under the pallu
    ctx.curve_to(10, -318, 44, -318, 60, -288)
    ctx.curve_to(40, -300, 14, -298, -8, -272)
    ctx.close_path()
    fill_stroke(ctx, '#d9d9d6', 2.5)
    ctx.move_to(64, -262)                      # nose
    ctx.curve_to(80, -252, 78, -240, 64, -240)
    fill_stroke(ctx, SKIN, 3)
    setc(ctx, LINE)
    ctx.set_line_width(3.2)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if laugh > 0.4:
        ctx.move_to(34, -264)
        ctx.curve_to(40, -274, 50, -274, 56, -264)
        ctx.stroke()
    else:
        ellipse(ctx, 46, -266, 4.5, 5.5)
        ctx.fill()
        ctx.move_to(34, -280 - worry * 4)
        ctx.line_to(56, -280 + worry * 6)
        ctx.stroke()
    setc(ctx, SKIN_SH)
    ctx.set_line_width(2.2)
    for k in range(3):                         # kind wrinkles
        ctx.move_to(22, -262 + k * 5)
        ctx.line_to(30, -264 + k * 6)
        ctx.stroke()
    ctx.move_to(30, -300)
    ctx.line_to(52, -302)
    ctx.stroke()
    setc(ctx, '#c0392b')                        # bindi
    ellipse(ctx, 58, -286, 3.5, 3.5)
    ctx.fill()
    if laugh > 0.4:
        ctx.move_to(40, -232)
        ctx.curve_to(48, -214, 64, -216, 66, -232)
        ctx.close_path()
        fill_stroke(ctx, '#7a2e2a', 2.5)
    else:
        ctx.move_to(44, -228)
        ctx.curve_to(52, -224 + worry * -5 + 3, 60, -224 + worry * -4 + 2, 66, -230 + worry * 4)
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
    setc(ctx, '#e0b84a')
    ellipse(ctx, 2, -244, 4, 4)
    ctx.fill()
    ctx.restore()
    # arm from the shoulder to the hand target
    sx, sy = _rot(34, -168, bend)
    sy -= 335
    hx, hy = hand
    ex, ey = (sx + hx) / 2 - 8, (sy + hy) / 2 + 34
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for lw, col in ((32, LINE), (25, SKIN)):
        ctx.move_to(sx, sy)
        ctx.line_to(ex, ey)
        ctx.line_to(hx, hy)
        setc(ctx, col)
        ctx.set_line_width(lw)
        ctx.stroke()
    for lw, col in ((40, LINE), (33, SARI)):    # short sleeve
        ctx.move_to(sx, sy)
        ctx.line_to(lerp(sx, ex, 0.55), lerp(sy, ey, 0.55))
        setc(ctx, col)
        ctx.set_line_width(lw)
        ctx.stroke()
    for k in (0.78, 0.86):                      # glass bangles
        bx, by = lerp(ex, hx, k), lerp(ey, hy, k)
        setc(ctx, '#2f8f6a' if k < 0.8 else '#c0392b')
        ellipse(ctx, bx, by, 15, 15)
        ctx.set_line_width(5)
        ctx.stroke()
    ellipse(ctx, hx, hy, 17, 15)
    fill_stroke(ctx, SKIN, 3)
    ctx.restore()


def _silver_fish(ctx, x, y, w, h, rot=0.0, col='#c9d3da'):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    poly(ctx, [(w * 0.8, 0), (w * 1.35, -h * 0.8), (w * 1.2, 0), (w * 1.35, h * 0.8)])
    fill_stroke(ctx, mix(col, '#6a7a86', 0.4), 2.5)
    ellipse(ctx, 0, 0, w, h)
    ctx.set_source(lin_grad(0, -h, 0, h, [(0, mix(col, '#5a6a78', 0.45)), (0.45, col), (1, '#f6f8fa')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(2.5)
    ctx.stroke()
    setc(ctx, '#ffffff', 0.7)
    ellipse(ctx, -w * 0.1, -h * 0.35, w * 0.5, h * 0.16)
    ctx.fill()
    setc(ctx, '#15151a')
    ellipse(ctx, -w * 0.62, -h * 0.15, 3.2, 3.2)
    ctx.fill()
    ctx.restore()


def fish_cart(ctx, x, y, s=1.0, t=0.0, cover=1.0, lamp=0.0, fish=1.0):
    """Amma's wooden hand cart, side view. (x, y) = ground centre. cover 1 = cloth over the basket."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.3))
    ellipse(ctx, 10, 4, 300, 24)
    ctx.fill()
    # under-frame
    for lx in (-200, 200):
        ctx.rectangle(lx - 9, -238, 18, 150)
        fill_stroke(ctx, '#6e4a2a', 3)
    ctx.rectangle(-215, -150, 430, 16)
    fill_stroke(ctx, '#7a5430', 3)
    # worn wheels
    rnd = random.Random(5)
    for wx in (-150, 150):
        R = 104
        ctx.save()
        ctx.translate(wx, -R + 5)
        ctx.scale(1.0, 0.965)                  # tyres sagging, worn almost flat
        ellipse(ctx, 0, 0, R, R)
        fill_stroke(ctx, '#2e2a2a', 4)
        ellipse(ctx, 0, 0, R - 13, R - 13)
        fill_stroke(ctx, '#8c6a44', 3)
        ellipse(ctx, 0, 0, R - 24, R - 24)
        setc(ctx, (0.2, 0.15, 0.12, 0.55))
        ctx.fill()
        for k in range(10):
            a = k * math.pi / 5 + 0.2
            ctx.move_to(0, 0)
            ctx.line_to(math.cos(a) * (R - 16), math.sin(a) * (R - 16))
            setc(ctx, '#a98558')
            ctx.set_line_width(7)
            ctx.stroke()
        for k in range(9):                     # bald, cracked patches on the tyre
            a = rnd.uniform(0, 2 * math.pi)
            setc(ctx, '#77706a', 0.8)
            ctx.set_line_width(rnd.uniform(4, 8))
            ctx.arc(0, 0, R - 5, a, a + rnd.uniform(0.15, 0.4))
            ctx.stroke()
        ellipse(ctx, 0, 0, 17, 17)
        fill_stroke(ctx, '#5a4634', 3)
        ctx.restore()
        ctx.rectangle(wx - 46, -3, 92, 7)       # flat spot on the ground
        setc(ctx, '#2e2a2a')
        ctx.fill()
    # platform planks
    ctx.rectangle(-262, -272, 524, 40)
    ctx.set_source(lin_grad(0, -272, 0, -232, [(0, '#b98a55'), (1, '#8a6238')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    setc(ctx, '#6e4a2a', 0.8)
    ctx.set_line_width(2.5)
    for k in range(1, 8):
        ctx.move_to(-262 + k * 65.5, -270)
        ctx.line_to(-262 + k * 65.5, -234)
        ctx.stroke()
    # lantern pole at the back end
    ctx.rectangle(-258, -480, 10, 210)
    fill_stroke(ctx, '#5a4028', 3)
    ctx.move_to(-253, -476)
    ctx.curve_to(-250, -500, -215, -500, -212, -474)
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    lx, ly = -212, -440 + math.sin(t * 1.7) * 2
    if lamp > 0:
        fl = 0.9 + 0.1 * math.sin(t * 19) * math.sin(t * 5.3)
        ctx.set_source(rad_grad(lx, ly, 6, 430, [(0, (1, 0.86, 0.5, 0.75 * lamp * fl)), (0.25, (1, 0.72, 0.36, 0.3 * lamp)),
                                                 (1, (1, 0.6, 0.3, 0))]))
        ctx.paint()
    ctx.rectangle(lx - 15, ly - 32, 30, 8)
    fill_stroke(ctx, '#4a4a4e', 2.5)
    ctx.rectangle(lx - 13, ly - 24, 26, 38)
    fill_stroke(ctx, mix('#6a7a80', '#ffe9a8', min(1, lamp)), 2.5)
    if lamp > 0:
        ellipse(ctx, lx, ly - 2, 5, 10)
        setc(ctx, '#fff6d0')
        ctx.fill()
    ctx.rectangle(lx - 17, ly + 14, 34, 9)
    fill_stroke(ctx, '#4a4a4e', 2.5)
    # handle, wrapped in old cloth where her hands hold it
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, col in ((18, LINE), (12, '#7a5430')):
        ctx.move_to(250, -256)
        ctx.line_to(352, -338)
        setc(ctx, col)
        ctx.set_line_width(lw)
        ctx.stroke()
    for lw, col in ((30, LINE), (24, '#d9cfbc')):
        ctx.move_to(300, -296)
        ctx.line_to(352, -338)
        setc(ctx, col)
        ctx.set_line_width(lw)
        ctx.stroke()
    setc(ctx, '#a89c86')
    ctx.set_line_width(2.5)
    for k in range(6):
        px, py = lerp(296, 350, k / 5), lerp(-293, -336, k / 5)
        ctx.move_to(px - 9, py - 11)
        ctx.line_to(px + 9, py + 11)
        ctx.stroke()
    for px, py in ((316, -309), (337, -326)):   # worn through in two places
        ellipse(ctx, px, py, 7, 5)
        setc(ctx, '#5e4024')
        ctx.fill()
    # the little tin with coins, and the photo
    ctx.save()
    ctx.translate(222, -272)
    ctx.save()
    ctx.rotate(0.16)
    ctx.rectangle(14, -66, 40, 50)
    fill_stroke(ctx, '#f3ead6', 2.5)
    ctx.rectangle(18, -62, 32, 38)
    setc(ctx, '#9cc0d6')
    ctx.fill()
    ctx.move_to(22, -24)
    ctx.curve_to(24, -40, 44, -40, 46, -24)
    setc(ctx, '#d8553a')
    ctx.fill()
    ellipse(ctx, 34, -45, 9, 10)
    setc(ctx, '#b57a55')
    ctx.fill()
    ctx.move_to(24, -47)
    ctx.curve_to(26, -60, 42, -60, 44, -47)
    ctx.curve_to(38, -52, 30, -52, 24, -47)
    setc(ctx, '#1e1a1a')
    ctx.fill()
    for ex in (30.5, 37.5):
        ellipse(ctx, ex, -45, 1.3, 1.5)
        ctx.fill()
    ctx.arc(34, -42.5, 3.4, 0.3, math.pi - 0.3)
    ctx.set_line_width(1.1)
    ctx.stroke()
    ctx.restore()
    ctx.rectangle(-18, -34, 40, 34)
    ctx.set_source(lin_grad(-18, 0, 22, 0, [(0, '#8a9298'), (0.4, '#dfe4e6'), (1, '#737b82')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(2.5)
    ctx.stroke()
    ellipse(ctx, 2, -34, 20, 6)
    fill_stroke(ctx, '#5c6368', 2.5)
    for cx_, cy_ in ((-5, -35), (6, -36), (1, -33)):
        ellipse(ctx, cx_, cy_, 6, 2.6)
        fill_stroke(ctx, '#e3b84e', 1.2, line=(0.45, 0.3, 0.08))
    ctx.restore()
    # basket, patched with string
    ctx.move_to(-78, -272)
    ctx.line_to(182, -272)
    ctx.line_to(206, -362)
    ctx.line_to(-102, -362)
    ctx.close_path()
    ctx.set_source(lin_grad(-102, 0, 206, 0, [(0, '#a67838'), (0.4, '#dcb068'), (1, '#9a6c30')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    setc(ctx, '#7c5626', 0.75)
    ctx.set_line_width(2.5)
    for k in range(1, 5):
        yy = -272 - k * 18
        ctx.move_to(-78 - k * 4.8, yy)
        ctx.curve_to(0, yy + 5, 100, yy + 5, 182 + k * 4.8, yy)
        ctx.stroke()
    for k in range(14):
        xx = -70 + k * 19.5
        ctx.move_to(xx, -274)
        ctx.line_to(xx + (xx - 52) * 0.09, -360)
        ctx.stroke()
    setc(ctx, '#f1ead8')
    ctx.set_line_width(2.6)
    for px, py in ((20, -318), (120, -300)):
        for k in range(4):
            ctx.move_to(px + k * 7, py - 14)
            ctx.line_to(px + k * 7 + 9, py + 14)
            ctx.move_to(px + k * 7 + 9, py - 14)
            ctx.line_to(px + k * 7, py + 14)
        ctx.stroke()
    # the catch
    if fish > 0:
        rnd = random.Random(8)
        for k in range(9):
            fx = -70 + k * 30 + rnd.uniform(-6, 6)
            _silver_fish(ctx, fx, -372 - rnd.uniform(0, 16) - 10 * math.sin(k / 8 * math.pi), rnd.uniform(34, 46),
                         rnd.uniform(15, 21), rnd.uniform(-0.3, 0.3), mix('#c9d3da', '#e8d6c0', rnd.random() * 0.5))
        for k in range(6):
            px = -40 + k * 40
            ctx.arc(px, -366, 11, math.pi * 0.9, math.pi * 2.2)
            setc(ctx, '#f09a86')
            ctx.set_line_width(7)
            ctx.stroke()
        gl = 0.5 + 0.5 * math.sin(t * 2.4)
        setc(ctx, (1, 1, 1, 0.5 * gl))
        ellipse(ctx, 60, -388, 5, 5)
        ctx.fill()
    ellipse(ctx, 52, -362, 154, 9)
    setc(ctx, '#8a6028')
    ctx.set_line_width(5)
    ctx.stroke()
    # the loose cloth (a faded checked gamcha)
    if cover > 0.02:
        x0, x1 = -122, lerp(-70, 226, cover)
        top = -412
        ctx.move_to(x0, -340)
        ctx.curve_to(x0 + 6, top + 14, x0 + 50, top, lerp(x0, x1, 0.5), top - 6)
        ctx.curve_to(x1 - 50, top, x1 - 6, top + 14, x1, -340 + (1 - cover) * -30)
        n = 6
        for k in range(n):
            xa = lerp(x1, x0, k / n)
            xb = lerp(x1, x0, (k + 1) / n)
            ctx.curve_to(lerp(xa, xb, 0.3), -322 + (k % 2) * 8, lerp(xa, xb, 0.7), -348 + (k % 2) * 8, xb, -340)
        ctx.close_path()
        path = ctx.copy_path()
        ctx.set_source(lin_grad(x0, 0, max(x1, x0 + 1), 0, [(0, '#b9c6cf'), (0.5, '#e6ebe8'), (1, '#c3ccd0')]))
        ctx.fill()
        ctx.save()
        ctx.append_path(path)
        ctx.clip()
        setc(ctx, '#5f86a8', 0.55)
        ctx.set_line_width(4)
        for k in range(16):
            xx = x0 + k * 24
            ctx.move_to(xx, top - 12)
            ctx.line_to(xx - 8, -318)
            ctx.stroke()
        for yy in (-392, -368, -344):
            ctx.move_to(x0, yy + 16)
            ctx.curve_to(lerp(x0, x1, 0.3), yy - 4, lerp(x0, x1, 0.7), yy - 4, x1 + 4, yy + 16)
            ctx.stroke()
        ctx.restore()
        ctx.append_path(path)
        setc(ctx, LINE)
        ctx.set_line_width(3.5)
        ctx.stroke()
    ctx.restore()


def pomfret(ctx, x, y, s=1.0, t=0.0, half=0.0, rot=0.0):
    """The fattest pomfret. half=1 shows the half Tiger carried home."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    if half > 0.5:
        ctx.rectangle(-140, -90, 146, 180)
        ctx.clip()
    poly(ctx, [(52, 0), (112, -44), (94, 0), (112, 44)])
    fill_stroke(ctx, '#8c9aa6', 3)
    poly(ctx, [(-20, -40), (30, -78), (26, -30)])
    fill_stroke(ctx, '#9aa8b2', 3)
    poly(ctx, [(-20, 40), (30, 78), (26, 30)])
    fill_stroke(ctx, '#9aa8b2', 3)
    ctx.move_to(-78, 0)
    ctx.curve_to(-60, -52, 20, -62, 66, 0)
    ctx.curve_to(20, 62, -60, 52, -78, 0)
    ctx.set_source(lin_grad(0, -55, 0, 55, [(0, '#8e9eac'), (0.4, '#dfe7ec'), (1, '#ffffff')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    setc(ctx, '#ffffff', 0.75)
    ellipse(ctx, -10, -18, 38, 9)
    ctx.fill()
    ctx.arc(-44, 0, 20, -0.9, 0.9)
    setc(ctx, '#8794a0')
    ctx.set_line_width(2.5)
    ctx.stroke()
    ellipse(ctx, -56, -8, 7, 7)
    setc(ctx, '#f4f4f0')
    ctx.fill()
    ellipse(ctx, -56, -8, 3.4, 3.4)
    setc(ctx, '#15151a')
    ctx.fill()
    ctx.restore()
    if half > 0.5:
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(rot)
        setc(ctx, '#e9b4a4')
        ellipse(ctx, 6 * s, 0, 5 * s, 44 * s)
        ctx.fill()
        ctx.restore()


def wire(ctx, x, y, s=1.0, t=0.0):
    ctx.move_to(40, y - 40)
    ctx.curve_to(360, y + 16, 720, y + 16, 1040, y - 30)
    setc(ctx, (0.08, 0.07, 0.1, 0.95))
    ctx.set_line_width(3.5)
    ctx.stroke()


def crow_p(ctx, x, y, s=1.0, t=0.0, landed=1.0, face=1):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(face, 1)
    _crow(ctx, 0, 0, s, t, landed)
    ctx.restore()


def moon_eyes(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Kaalu's eyes shining from the shadows."""
    for k in (-1, 1):
        ctx.set_source(rad_grad(x + k * 17 * s, y, 1, 16 * s, [(0, (0.95, 1, 0.5, a)), (0.5, (0.8, 0.95, 0.3, 0.6 * a)), (1, (0.7, 0.9, 0.2, 0))]))
        ellipse(ctx, x + k * 17 * s, y, 16 * s, 12 * s)
        ctx.fill()


PROPS.update(amma=amma, fishcart=fish_cart, pomfret=pomfret, wire=wire, crow=crow_p, eyes=moon_eyes,
             wdrum=lambda ctx, x, y, s=1.0, t=0.0: _drum(ctx, x, y, s, col='#2a78b0'))

# ------------------------------------------------------------------ staging
CS = 0.8                                   # cart and Amma scale
CART = (660, 1775)
CTOP = CART[1] - 272 * CS                  # platform top
WDRUM = ('wdrum', 335, 1738, 1.0)
W_ON = (342, 1540)                         # Whisker on his blue drum
T_GROUND = (575, 1890)                     # Tiger in front of the cart
T_CART = (CART[0] - 160 * CS, CTOP + 4)    # Tiger on the cart
CAT = 0.8
NOPUD = dict(puddle_on=False, wet=0.5)
HANDLE = (112, -404)                        # Amma's hand on the cart handle (her local coords)


def cart(x=CART[0], **k):
    return ('fishcart', x, CART[1], CS, k)


def whisker(**k):
    k.setdefault('eye', 0.0)
    return Actor('whisker', 'curl', at=W_ON, scale=CAT, **k)


def tiger_ground(**k):
    return Actor('tiger', 'sit', at=T_GROUND, scale=CAT * 1.06, **k)


def tiger_cart(pose='sit', **k):
    return Actor('tiger', pose, at=T_CART, scale=CAT, **k)


def toss(i, t0, to):
    """A scrap thrown from Amma's hand to the cats."""
    x0, y0 = 800, 1420
    def k(tl):
        return min(max((tl - t0) / 0.9, 0), 1)
    return ('fish', lambda tl, d: lerp(x0, to[0], k(tl)),
            lambda tl, d: lerp(y0, to[1], k(tl)) - math.sin(k(tl) * math.pi) * 260, 0.55,
            dict(show=lambda tl, d: 1 if tl >= t0 else 0))


WIDE_CART = (585, 1330, 1.1)
W_FACE = (285, 1478)
DUSK_TINT = (0.86, 0.8, 0.95)
NIGHT_TINT = (0.72, 0.76, 0.98)

# 1 title: the alley at sunset, Whisker asleep on the blue drum
EP.shot('title', dur=4.4, tod='sunset', cam=move((540, 800, 1.02), (540, 1000, 1.02)), music='intro', **NOPUD, rays=0.3,
        props_back=[WDRUM], actors=[whisker()])

# 2 every evening: Amma, her cart, and the scraps
AX = lambda tl, d: lerp(1500, CART[0], smooth(tl / 3.2))
EP.shot('amma', lines=['n1'], pre=0.5, post=0.9, tod='sunset', music='calm', **NOPUD, rays=0.35,
        cam=move((589, 1340, 1.1), (575, 1380, 1.22)), sfx=[(0.2, 'footsteps'), (5.3, 'meow'), (7.6, 'meow')],
        props_back=[WDRUM, ('fishcart', AX, CART[1], CS, dict(cover=0.0, fish=0.4)),
                    ('amma', lambda tl, d: AX(tl, d) + 345, CART[1] + 12, CS,
                     dict(phase=lambda tl, d: tl * 7 if tl < 3.2 else 0,
                          hand=lambda tl, d: HANDLE if tl < 4.2 else (lerp(60, 150, abs(math.sin((tl - 4.2) * 1.45))), lerp(-330, -470, abs(math.sin((tl - 4.2) * 1.45))))))],
        props_front=[toss(0, 5.0, (330, 1850)), toss(1, 7.2, (480, 1880)), toss(2, 9.3, (200, 1900))],
        actors=[whisker(eye=0.35, look=(0.6, -0.2), smile=0.5),
                Actor('megh', 'sit', at=(470, 1900), scale=CAT, look=(0.7, -0.6), smile=0.8),
                Actor('tiger', 'sit', at=(310, 1880), scale=CAT, look=(0.8, -0.6), smile=1, tilt=lambda tl, d: 0.1 * math.sin(tl * 2.4)),
                Actor('mithu', 'sit', at=(190, 1915), scale=CAT, look=(0.8, -0.6), smile=0.8)])

# 3 one night she hurries away
EP.shot('hurry', lines=['n2'], pre=0.5, post=0.5, tod='night', tint=DUSK_TINT, music='tension', **NOPUD, fade=True,
        cam=move((589, 1330, 1.1), (560, 1400, 1.2)), sfx=[(1.6, 'footsteps'), (2.6, 'footsteps')],
        props_back=[WDRUM, cart(cover=1.0, lamp=0.6),
                    ('amma', lambda tl, d: lerp(1005, 1330, smooth((tl - 1.8) / 2.6)), CART[1] + 12, CS,
                     dict(face=lambda tl, d: -1 if tl < 1.6 else 1, phase=lambda tl, d: 0 if tl < 1.8 else tl * 11,
                          worry=1.0, hand=lambda tl, d: HANDLE if tl < 1.4 else (70, -330)))],
        actors=[whisker(), Actor('tiger', 'sit', at=(330, 1890), scale=CAT, look=(0.9, -0.3), mood='alert')])

# 4 the basket, half full; nobody watching
EP.shot('basket', lines=['n2b'], pre=0.5, post=0.8, tod='night', tint=NIGHT_TINT, **NOPUD,
        cam=move((700, 1500, 1.9), (705, 1470, 2.6)),
        props_back=[WDRUM, cart(cover=0.86, lamp=1.0)],
        actors=[tiger_ground(look=(0.5, -0.9), eye=1.0, mood='alert', tail=0.6)])

# 5 "is there a rule about this?"
EP.shot('rule', lines=['t1', 'w1'], pre=0.5, gap=0.7, post=0.4, tod='night', tint=NIGHT_TINT, **NOPUD,
        cam=move((480, 1690, 1.75), (470, 1680, 1.9)),
        props_back=[WDRUM, cart(cover=0.86, lamp=1.0)],
        actors=[whisker(eye=ease(0.0, 0.5, 2.6, 3.2), eye_open_r=0.0, look=(0.8, 0.6)),
                tiger_ground(look=lambda tl, d: (lerp(0.5, -0.8, smooth((tl - 0.2) / 0.7)), -0.6), head_dx=ease(0, -8, 0.2, 0.9),
                             tilt=lambda tl, d: 0.035 * math.sin(tl * 21), brows=0.4)])

# 6 Tiger's clever reasons
EP.shot('reasons', lines=['t2', 't2b'], pre=0.3, gap=0.8, post=0.4, tod='night', tint=NIGHT_TINT, **NOPUD,
        cam=move((575, 1790, 2.5), (580, 1780, 2.9)),
        props_back=[WDRUM, cart(cover=0.86, lamp=1.0)],
        actors=[tiger_ground(look=lambda tl, d: (-0.8 if (tl % 5.2) < 3.4 else 0.7, -0.5), brows=0.5, smile=0.3,
                             tilt=lambda tl, d: 0.1 * math.sin(tl * 1.7), paw_raise=ease(0, 0.7, 5.0, 5.8))])

# 7 "that is a lot of thinking"
EP.shot('thinking', lines=['w2', 't3'], pre=0.4, gap=0.8, post=0.5, tod='night', tint=NIGHT_TINT, music='wise', **NOPUD,
        cam=move((*W_FACE, 2.5), (W_FACE[0] + 40, W_FACE[1] + 30, 2.2)),
        props_back=[WDRUM, cart(cover=0.86, lamp=1.0)],
        actors=[whisker(eye=0.55, eye_open_r=0.0, look=(0.8, 0.6), smile=0.5, head_lift=0.3), tiger_ground(look=(-0.8, -0.6))])

# 8 the teaching
EP.shot('forgotten', lines=['w3', 'w3b'], pre=0.4, gap=0.9, post=0.7, tod='night', tint=NIGHT_TINT, **NOPUD,
        cam=move((W_FACE[0] + 10, W_FACE[1], 2.4), (W_FACE[0], W_FACE[1] - 5, 2.9)),
        props_back=[WDRUM, cart(cover=0.86, lamp=1.0)],
        actors=[whisker(eye=0.6, look=(0.8, 0.5), smile=0.4, head_lift=0.5), tiger_ground(look=(-0.8, -0.6))])

# 9 look at the cart: wheel, handle, the tin and the photo
WHEEL = (CART[0] + 150 * CS, CART[1] - 96 * CS, 2.9)
HAND = (CART[0] + 318 * CS, CART[1] - 318 * CS, 3.6)
TIN = (CART[0] + 244 * CS, CART[1] - 300 * CS, 5.2)
ALL = (640, 1560, 1.5)


def look_cam(tl, d):
    keys = [(0.0, ALL), (0.10, ALL), (0.24, WHEEL), (0.40, WHEEL), (0.52, HAND), (0.70, HAND), (0.82, TIN), (1.0, (TIN[0], TIN[1], 5.6))]
    f = tl / d
    for (fa, a), (fb, b) in zip(keys, keys[1:]):
        if f <= fb:
            k = smooth((f - fa) / (fb - fa))
            return tuple(lerp(a[i], b[i], k) for i in range(3))
    return keys[-1][1]


EP.shot('look', lines=['n3'], pre=0.9, post=1.4, tod='night', tint=(0.82, 0.82, 0.98), music='sad', **NOPUD,
        cam=FnCam(look_cam), props_back=[WDRUM, cart(cover=0.86, lamp=1.0)],
        actors=[Actor('tiger', 'sit', at=(520, 1900), scale=CAT, look=(0.8, -0.5), eye=1.0, brows=-0.2)])

# 10 the memory of her kindness (warm, at sunset)
EP.shot('memory', lines=['n4'], pre=0.5, post=0.6, tod='sunset', tint=(1.1, 0.95, 0.8), music='reveal', fade=True, **NOPUD, rays=0.5,
        cam=move((640, 1500, 1.5), (600, 1560, 1.3)),
        props_back=[WDRUM, cart(cover=0.0, fish=0.0),
                    ('amma', 1005, CART[1] + 12, CS,
                     dict(hand=lambda tl, d: (lerp(60, 150, abs(math.sin(tl * 1.3))), lerp(-330, -470, abs(math.sin(tl * 1.3))))))],
        props_front=[toss(0, 1.2, (360, 1860)), toss(1, 3.6, (500, 1890))],
        actors=[Actor('megh', 'sit', at=(480, 1900), scale=CAT, look=(0.7, -0.6), smile=0.8),
                Actor('tiger', 'sit', at=(330, 1880), scale=CAT, look=(0.8, -0.6), smile=1)])

# 11 Tiger stops thinking about rules
EP.shot('stopped', lines=['n4b'], pre=0.7, post=1.0, tod='night', tint=NIGHT_TINT, fade=True, **NOPUD,
        cam=move((575, 1780, 2.7), (575, 1770, 3.1)),
        props_back=[WDRUM, cart(cover=0.86, lamp=1.0)],
        actors=[tiger_ground(look=lambda tl, d: (lerp(0.5, 0.0, smooth((tl - 0.5) / 1.5)), lerp(-0.8, 0.1, smooth((tl - 0.5) / 1.5))), eye=ease(1.0, 0.75, 0.5, 2.0), smile=ease(0, 0.7, 1.0, 2.5), brows=-0.2)])

# 12 midnight: Tiger keeps watch
CROWS = [('wire', 0, 1178, 1), ('crow', 610, 1190, 0.62, dict(face=-1)), ('crow', 700, 1192, 0.62, dict(face=-1))]
EP.shot('midnight', lines=['n5'], pre=0.9, post=0.6, tod='night', card='Midnight', fade=True, music='tension', **NOPUD,
        cam=move((585, 1330, 1.1), (585, 1420, 1.28)), sfx=[(4.2, 'crow'), (5.6, 'crow')],
        props_back=[WDRUM, *CROWS, cart(cover=0.86, lamp=1.0),
                    ('eyes', ease(1010, 930, 6.0, 9.5), 1795, 1.0, dict(a=ease(0, 1, 5.5, 7.0)))],
        actors=[whisker(eye=ease(0.0, 0.5, 1.2, 1.8), eye_open_r=0.0, look=(0.8, -0.2)),
                tiger_cart(look=lambda tl, d: (0.3, -0.9) if tl < 6.5 else (0.9, 0.3), eye=1.0, mood='alert', tail=0.8)])

# 13 "Not tonight, Kaalu."
K_AT = (800, 1905)
EP.shot('standoff', lines=['t4', 'k1', 't5'], pre=0.5, gap=0.8, post=0.6, tod='night', tint=NIGHT_TINT, **NOPUD,
        cam=move((650, 1660, 1.65), (640, 1650, 1.85)),
        props_back=[WDRUM, cart(cover=0.86, lamp=1.0)],
        actors=[tiger_cart(look=(0.8, 0.7), eye=0.9, brows=0.5, tail=0.8),
                Actor('kaalu', 'walk', at=(1180, 1905), to=K_AT, move=(0, 1.6), then='sit', scale=CAT, look=(-0.8, -0.8),
                      brows=0.8, mood='alert')])

# 14 Kaalu wanders away
EP.shot('leaves', lines=['n6'], pre=0.4, post=0.8, tod='night', tint=NIGHT_TINT, music='calm', **NOPUD,
        cam=move((640, 1650, 1.85), (620, 1620, 1.6)), sfx=[(4.0, 'footsteps')],
        props_back=[WDRUM, cart(cover=0.86, lamp=1.0)],
        actors=[tiger_cart(look=(0.8, 0.7), eye=0.9, brows=0.3, tail=0.8),
                Actor('kaalu', 'sit', at=K_AT, to=(1260, 1905), move=(3.6, 6.4), scale=CAT, look=(-0.8, -0.8), then=None)])

# 15 the long cold night: crows
EP.shot('watch', dur=3.8, tod='night', tint=NIGHT_TINT, **NOPUD, sfx=[(0.5, 'crow'), (1.7, 'crow'), (2.0, 'whoosh')],
        cam=move((600, 1480, 1.6), (600, 1470, 1.7)),
        props_back=[WDRUM, ('wire', 0, 1178, 1), ('crow', 610, 1190, 0.62, dict(face=-1)), cart(cover=0.86, lamp=1.0)],
        props_front=[('crow', lambda tl, d: lerp(700, 640, smooth((tl - 0.8) / 1.0)) + 150 * smooth((tl - 2.1) / 1.2),
                      lambda tl, d: lerp(1192, 1440, smooth((tl - 0.8) / 1.0)) - 320 * smooth((tl - 2.1) / 1.2), 0.62,
                      dict(face=-1, landed=lambda tl, d: 1.0 if tl < 0.8 else 0.0))],
        actors=[tiger_cart(look=lambda tl, d: (0.6, -0.8), eye=1.0, mood='alert', brows=0.6, tail=0.9,
                           paw_raise=lambda tl, d: math.sin(min(max((tl - 1.6) / 0.8, 0), 1) * math.pi),
                           tilt=lambda tl, d: 0.03 * math.sin(tl * 26), fur_spiky=0.5)])

# 16 dawn: Amma comes hurrying back
A_END = 905
EP.shot('dawn', lines=['n7'], pre=1.0, post=0.9, tod='morning', card='Dawn', fade=True, music='calm', **NOPUD, rays=0.45,
        cam=move((585, 1330, 1.1), (640, 1420, 1.4)), sfx=[(0.6, 'bell'), (1.4, 'footsteps'), (2.4, 'footsteps')],
        props_back=[WDRUM, cart(cover=ease(0.86, 0.12, 5.3, 6.5), lamp=0.0)],
        props_front=[('amma', lambda tl, d: lerp(1330, A_END, smooth((tl - 1.0) / 2.6)), CART[1] + 40, CS,
                      dict(phase=lambda tl, d: tl * 11 if 1.0 < tl < 3.6 else 0, worry=ease(1.0, 0.0, 7.0, 7.8),
                           hand=lambda tl, d: (lerp(80, 250, smooth((tl - 4.2) / 1.0)) - 190 * smooth((tl - 5.3) / 1.2),
                                               lerp(-330, -415, smooth((tl - 4.2) / 1.0)))))],
        actors=[whisker(), tiger_cart('curl', eye=ease(0.0, 0.5, 6.3, 7.3), head_lift=ease(0, 0.4, 6.3, 7.3))])

# 17 the fattest pomfret
PX = lambda tl, d: lerp(735, 598, smooth((tl - 2.6) / 1.6))
PY = lambda tl, d: lerp(1440, CTOP - 22, smooth((tl - 2.6) / 1.6)) - 60 * math.sin(smooth((tl - 2.6) / 1.6) * math.pi)
EP.shot('pomfret', lines=['n8'], pre=0.5, post=1.2, tod='morning', music='reveal', **NOPUD, rays=0.5,
        cam=move((650, 1430, 1.55), (620, 1470, 1.9)), sfx=[(4.2, 'thud')],
        props_back=[WDRUM, cart(cover=0.12, lamp=0.0)],
        props_front=[('amma', A_END, CART[1] + 40, CS,
                      dict(laugh=lambda tl, d: 1.0 if 0.3 < tl < 2.6 or tl > 5.0 else 0.0,
                           hand=lambda tl, d: ((A_END - PX(tl, d)) / CS + 6, (PY(tl, d) - CART[1] - 40) / CS - 10) if tl < 4.6
                           else (lerp((A_END - 598) / CS, 90, smooth((tl - 4.6) / 1.0)), lerp((CTOP - 62 - CART[1]) / CS, -330, smooth((tl - 4.6) / 1.0))))),
                     ('pomfret', PX, PY, 0.62, dict(show=lambda tl, d: 1 if tl > 1.9 else 0))],
        actors=[whisker(eye=0.4, look=(0.8, -0.1), smile=0.6),
                tiger_cart(look=lambda tl, d: (0.8, -0.5) if tl < 4.2 else (0.5, 0.6), eye=1.0,
                           smile=ease(0.0, 1.0, 4.0, 5.0), brows=-0.3)])

# 18 Tiger brings half of it to Whisker
T_HOME = (590, 1880)
HALF = ('pomfret', 480, 1876, 0.85, dict(half=1.0))
EP.shot('home', lines=['t6'], pre=0.6, post=0.6, tod='morning', music='wise', fade=True, **NOPUD, rays=0.4,
        cam=move((480, 1700, 1.7), (470, 1690, 1.9)), props_back=[WDRUM], props_front=[HALF],
        actors=[whisker(eye=0.6, look=(0.8, 0.6), smile=0.6, head_lift=0.4),
                Actor('tiger', 'sit', at=T_HOME, scale=CAT * 1.06, look=(-0.8, -0.7), smile=0.8, eye=0.95)])

# 19 "the heart says, how could I?"
EP.shot('heart', lines=['w4', 'w4b'], pre=0.5, gap=0.9, post=0.9, tod='morning', music='finale', **NOPUD, rays=0.5,
        cam=move((W_FACE[0] + 10, W_FACE[1], 2.4), (W_FACE[0], W_FACE[1] - 5, 2.9)), props_back=[WDRUM],
        actors=[whisker(eye=0.55, look=(0.8, 0.5), smile=0.9, head_lift=0.5),
                Actor('tiger', 'sit', at=T_HOME, scale=CAT * 1.06, look=(-0.8, -0.7), smile=0.8)])

# 20 the lesson card
EP.shot('end', lines=['w5'], pre=0.8, post=3.5, tod='sunset', **NOPUD, cam=move((520, 1560, 1.3), (520, 1570, 1.42)),
        props_back=[WDRUM], props_front=[HALF],
        actors=[whisker(eye=0.0, smile=1.0),
                Actor('tiger', 'curl', at=(640, 1885), scale=CAT * 1.06, eye=0.0, smile=0.8)])
