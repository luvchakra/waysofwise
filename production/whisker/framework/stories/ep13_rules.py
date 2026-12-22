"""Episode 13: Who's Watching the Fish Cart? (was: When the Way Is Lost, There Are Rules) (morality). Remade 2026-12-22 like season 1: Tiger tells Whisker how
much he wants the fish, Whisker tells about a bun he once took, and Tiger looks at Amma's cart and finds his own answer.
Voices: ElevenLabs (tts='eleven'). Episode-specific props (Amma, her fish cart, pomfret, crows on a wire) live in this file."""
import math, random
import cairo
from whisker.engine import *
from whisker.remake import *
from whisker.art import crow as _crow, drum as _drum

S = SPOTS
EP = Episode(
    id='ep13', title="Who's Watching the Fish Cart?",
    nugget='Look again! What do you see this time?',
    source='Tao Te Ching, chapter 38', tod='night', rain=False, seed=13, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[warmly] Have you ever been all alone with something you really, really wanted? [whispers] And nobody was looking?'),
    ('co2', 'tiger', '[whispers] Whisker? Is there a rule about fish?'),
    ('co3', 'whisker', '[sleepy] Hm? What sort of fish?'),
    ('co4', 'tiger', "[nervous] The sort that's... somebody else's."),
    ('co5', 'narrator', '[whispers] One big basket of fish. One hungry little cat. And a whole, long night to decide.'),
    ('n1', 'narrator', '[warmly] Every evening, old Amma the fish seller pushed her cart past the alley. And every evening she stopped, and threw the cats her last few scraps.'),
    ('t1', 'tiger', '[happy] Thank you, Amma! [giggles] She always saves me a tail.'),
    ('n2', 'narrator', "[worried] But one night, Amma's little grandson was ill. She hurried home to him, as fast as she could. And she left her cart behind."),
    ('t2', 'tiger', "[sniffs] Mmm. It's still half full. [whispers] And nobody's watching."),
    ('t3', 'tiger', "[quietly] Whisker, are you awake? Kaalu says, if nobody's there, it isn't stealing. It's finding."),
    ('w1', 'whisker', '[gently] Come and sit with me. [softly] Are you hungry?'),
    ('t4', 'tiger', "[sad] So hungry. [softly] And I feel all funny inside. Like I've already done something bad."),
    ('w2', 'whisker', "[warmly] You haven't done anything bad. You came and told me. That was brave."),
    ('t5', 'tiger', '[hopeful] So... is there a rule?'),
    ('w3', 'whisker', "[thoughtful] I don't know all the rules. [softly] When I was small, I took a bun out of an old man's bag. Nobody saw me."),
    ('t6', 'tiger', '[curious] Was it a good bun?'),
    ('w4', 'whisker', '[chuckles] Delicious. [softly] Then he sat down for his dinner, and he looked in his bag. And he looked again. [sad] I can still see his face.'),
    ('t7', 'tiger', '[quietly] Oh.'),
    ('w5', 'whisker', "[gently] Go and have a look at Amma's cart. Not at the fish. Just at the cart. [softly] I'm right here."),
    ('n3', 'narrator', '[softly] So Tiger looked. The wheels were worn almost flat. The handle was wrapped in old cloth, for her sore hands. And in the corner sat a little tin of coins, and a picture of a small boy.'),
    ('t8', 'tiger', "[softly] That's her grandson. [sad] She hasn't got very much, has she? [voice breaking] And she still gives us her fish."),
    ('n4', 'narrator', "[softly] And then a funny thing happened. Tiger was still hungry. But he didn't want that fish any more."),
    ('t9', 'tiger', "[determined] Somebody should look after it for her. [softly] I think it's me."),
    ('w6', 'whisker', '[warmly] Would you like some company?'),
    ('t10', 'tiger', "[nervous] Yes, please. [whispers] It's quite dark."),
    ('n5', 'narrator', '[whispers] At midnight, two yellow eyes came out of the shadows. It was Kaalu. And Kaalu loves fish.'),
    ('k1', 'kaalu', '[slyly] Well, well. All that fish. And only one little guard.'),
    ('t11', 'tiger', "[scared] My legs are shaking, Kaalu. [bravely] But I'm not going to move. It's Amma's fish."),
    ('k2', 'kaalu', '[scoffs] And who told you to guard it?'),
    ('t12', 'tiger', "[softly] Nobody. She's my friend."),
    ('k3', 'kaalu', "[quietly] Hm. Nobody ever stayed up all night for me."),
    ('n6', 'narrator', '[softly] And Kaalu turned around, and he went away, very quietly.'),
    ('n7', 'narrator', '[warmly] At sunrise, Amma came hurrying back. Her grandson was better! She lifted the cloth... [in awe] and every single fish was there.'),
    ('n8', 'narrator', '[amused] And next to the basket, there was one very sleepy cat. [warmly] Amma laughed and laughed. Then she picked out the fattest fish of all.'),
    ('t13', 'tiger', '[amazed] For me? The whole thing? [excited] Whisker! Half of it is yours!'),
    ('t14', 'tiger', "[curious] Did you ever want something that wasn't yours? [softly] I did. I wanted it so, so much."),
    ('w7', 'whisker', "[gently] Wanting something isn't bad. I want things too. [chuckles] Mostly buns."),
    ('t15', 'tiger', '[softly] I kept thinking about her face, when she looked in the basket. [happy] And did you see it? She was smiling!'),
    ('w8', 'whisker', "[warmly] When you really look at somebody, little one, you don't need a rule. [softly] Your heart already knows."),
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
T_CART = (CART[0] - 160 * CS, CTOP + 4)    # Tiger on the cart
CAT = 0.8
NOPUD = dict(puddle_on=False, wet=0.5)
HANDLE = (112, -404)                        # Amma's hand on the cart handle (her local coords)
T_AT, W_AT = (630, 1905), (395, 1900)       # side by side on the ground, in front of the cart
NIGHT = dict(tod='night', tint=(0.80, 0.83, 0.99), **NOPUD)
T_S = lambda **k: Actor('tiger', 'sit', at=T_AT, **k)
W_S = lambda **k: Actor('whisker', 'sit', at=W_AT, tail_side=-1, **k)
ct = lambda k0=1.9, k1=2.3: close('tiger', T_AT, k0, k1)
cw = lambda k0=1.8, k1=2.1: close('whisker', W_AT, k0, k1)
two = lambda z0=1.8, z1=1.95: move((510, 1760, z0), (510, 1755, z1))


def cart(x=CART[0], **k):
    return ('fishcart', x, CART[1], CS, k)


def w_drum(**k):
    k.setdefault('eye', 0.0)
    return Actor('whisker', 'curl', at=W_ON, scale=CAT, **k)


def tiger_cart(pose='sit', **k):
    return Actor('tiger', pose, at=T_CART, scale=CAT, **k)


def toss(t0, to):
    """A scrap thrown from Amma's hand to the cats; it lies on the ground in front of them."""
    x0, y0 = 800, 1420
    def k(tl):
        return min(max((tl - t0) / 0.9, 0), 1)
    return ('fish', lambda tl, d: lerp(x0, to[0], k(tl)),
            lambda tl, d: lerp(y0, to[1], k(tl)) - math.sin(k(tl) * math.pi) * 260, 0.55,
            dict(show=lambda tl, d: 1 if tl >= t0 else 0))


HALF_CART = dict(props_back=[WDRUM, cart(cover=0.86, lamp=1.0)])

# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.2, music='calm', **NIGHT, cam=move((660, 1500, 1.7), (650, 1740, 1.75), 0.5, 5.5), **HALF_CART,
        actors=[T_S(look=ease_look((0.3, -0.9), (0, 0), 4.5, 6), eye=1, brows=-0.4, head_dy=ease(0, 5, 4, 6))])
EP.shot('cold2', lines=['co2', 'co3'], pre=0.1, gap=0.3, post=0.3, **NIGHT, cam=move((440, 1690, 1.55), (440, 1690, 1.65)), **HALF_CART,
        actors=[w_drum(eye=ease(0, 0.55, 2.6, 3.4), eye_open_r=ease(0, 0.3, 2.8, 3.6), look=(0.7, 0.6), head_lift=ease(0, 0.3, 2.6, 3.4)),
                T_S(look=(-0.7, -0.6), eye=1, brows=-0.5, smile=-0.3, head_dx=shaky(1))])
EP.shot('cold3', lines=['co4'], pre=0.2, post=0.4, **NIGHT, cam=ct(1.9, 2.2), **HALF_CART,
        actors=[T_S(look=ease_look((-0.7, -0.4), (0.5, -0.8), 1.4, 2.0), eye=1, brows=-0.7, smile=-0.8)])
EP.shot('cliffhanger', lines=['co5'], pre=0.3, post=0.9, **NIGHT, sfx=[(0.4, 'tiptoe')], cam=move((655, 1500, 2.1), (650, 1640, 1.5)), **HALF_CART,
        actors=[T_S(look=(0.2, -0.9), eye=1, brows=-0.5, smile=-0.4)])
intro_slot(EP, **NOPUD)
EP.shot('title', dur=4.4, tod='sunset', cam=move((540, 800, 1.02), (540, 1000, 1.02)), music='intro', **NOPUD, rays=0.3,
        props_back=[WDRUM], actors=[w_drum()])

# ---- every evening
AX = lambda tl, d: lerp(1500, CART[0], smooth(tl / 3.2))
AMMA_X = CART[0] + 345
EVE = dict(tod='sunset', rays=0.35, **NOPUD)
EP.shot('amma', lines=['n1'], pre=0.5, post=0.7, fade=True, music='morning', **EVE,
        cam=move((600, 1420, 1.12), (585, 1470, 1.25)), sfx=[(0.2, 'footsteps'), (5.6, 'meow')],
        props_back=[WDRUM, ('fishcart', AX, CART[1], CS, dict(cover=0.0, fish=0.4)),
                    ('amma', lambda tl, d: AX(tl, d) + 345, CART[1] + 12, CS,
                     dict(phase=lambda tl, d: tl * 7 if tl < 3.2 else 0,
                          hand=lambda tl, d: HANDLE if tl < 4.6 else (lerp(60, 150, abs(math.sin((tl - 4.6) * 1.45))), lerp(-330, -470, abs(math.sin((tl - 4.6) * 1.45))))))],
        props_front=[toss(5.4, (555, 1925)), toss(7.6, (380, 1935))],
        actors=[Actor('megh', 'sit', at=(300, 1890), scale=CAT, look=(0.7, -0.6), smile=0.8),
                Actor('tiger', 'sit', at=(480, 1880), scale=CAT, look=(0.8, -0.6), smile=1, tilt=giggle(0.08, 2.4))])
EP.shot('thank_you', lines=['t1'], pre=0.2, post=0.3, **EVE, cam=close('tiger', (480, 1880), 1.7, 2.0, scale=CAT),
        props_back=[WDRUM, cart(cover=0.0, fish=0.2)], props_front=[('fish', 555, 1925, 0.55)],
        actors=[Actor('megh', 'sit', at=(300, 1890), scale=CAT, look=(0.7, -0.6), smile=0.8),
                Actor('tiger', 'sit', at=(480, 1880), scale=CAT, look=ease_look((0.8, -0.6), EYES, 1.4, 2.0), smile=1.3, eye=1, tilt=giggle(0.07, 5))])
EP.shot('hurry', lines=['n2'], pre=0.5, post=0.5, tod='night', tint=(0.86, 0.8, 0.95), music='tension', **NOPUD, fade=True,
        cam=move((600, 1420, 1.12), (585, 1480, 1.2)), sfx=[(3.4, 'footsteps'), (4.6, 'footsteps')],
        props_back=[WDRUM, cart(cover=1.0, lamp=0.6),
                    ('amma', lambda tl, d: lerp(AMMA_X, 1360, smooth((tl - 3.2) / 2.8)), CART[1] + 12, CS,
                     dict(face=lambda tl, d: -1 if tl < 3.0 else 1, phase=lambda tl, d: 0 if tl < 3.2 else tl * 11,
                          worry=1.0, hand=lambda tl, d: HANDLE if tl < 2.6 else (70, -330)))],
        actors=[Actor('tiger', 'sit', at=(480, 1880), scale=CAT, look=(0.9, -0.3), mood='alert', brows=-0.6)])
EP.shot('sniff', lines=['t2'], pre=0.6, post=0.5, fade=True, **NIGHT, cam=move((650, 1640, 1.5), (650, 1700, 1.85)), **HALF_CART,
        actors=[T_S(look=ease_look((0.2, -0.9), (-0.8, 0), 3.4, 4.2), eye=1, head_dy=-5, brows=0.3, smile=ease(0.8, -0.2, 3, 4), tilt=giggle(0.04, 3))])

# ---- sit with me
EP.shot('finding', lines=['t3'], pre=0.4, post=0.3, music='calm', **NIGHT, cam=ct(1.8, 2.1), **HALF_CART,
        actors=[T_S(look=(-0.7, -0.5), eye=1, brows=-0.4, smile=-0.3, paw_raise=lambda tl, d: 0.5 * smooth((tl - 3) / 0.6) * (1 - smooth((tl - 5.4) / 0.6)))])
EP.shot('sit_with_me', lines=['w1', 't4'], pre=0.3, gap=0.4, post=0.4, **NIGHT, cam=two(1.65, 1.95), **HALF_CART,
        actors=[W_S(look=TO_R, eye=0.8, brows=-0.4, smile=0.6, tilt=0.06), T_S(look=ease_look((-0.7, 0), (0, 0.8), 5.6, 6.6), brows=-0.8, smile=-1.3)])
EP.shot('told_me', lines=['w2', 't5'], pre=0.2, gap=0.3, post=0.4, **NIGHT, cam=two(1.9, 2.05), **HALF_CART,
        actors=[W_S(look=TO_R, eye=0.75, brows=-0.3, smile=0.9), T_S(look=TO_L, eye=1, brows=-0.6, smile=ease(-1, 0.3, 2, 4))])
EP.shot('bun', lines=['w3'], pre=0.3, post=0.3, music='wise', **NIGHT, cam=cw(1.75, 2.05), **HALF_CART,
        actors=[W_S(look=ease_look((0.7, 0), (-0.3, -0.5), 2.4, 3.4), eye=0.8, brows=-0.5, smile=0.3)])
EP.shot('his_face', lines=['t6', 'w4', 't7'], pre=0.1, gap=0.3, post=0.5, **NIGHT, cam=two(1.85, 2.1), **HALF_CART,
        actors=[W_S(look=ease_look((0.7, 0), (0, 0.7), 4.6, 5.8), eye=0.75, brows=ease(-0.2, -0.9, 4, 6), smile=ease(0.9, -0.9, 4, 6.5)),
                T_S(look=TO_L, eye=1, brows=-0.4, smile=ease(0.6, -0.8, 5, 8), tilt=0.06)])
EP.shot('go_look', lines=['w5'], pre=0.3, post=0.4, **NIGHT, cam=cw(1.8, 2.0), **HALF_CART,
        actors=[W_S(look=TO_R, eye=0.8, smile=0.6, tilt=0.05)])

WHEEL = (CART[0] + 150 * CS, CART[1] - 96 * CS, 2.9)
HAND = (CART[0] + 318 * CS, CART[1] - 318 * CS, 3.6)
TIN = (CART[0] + 244 * CS, CART[1] - 300 * CS, 5.2)
ALL = (640, 1560, 1.5)


def look_cam(tl, d):
    keys = [(0.0, ALL), (0.10, ALL), (0.22, WHEEL), (0.36, WHEEL), (0.46, HAND), (0.64, HAND), (0.74, TIN), (1.0, (TIN[0], TIN[1], 5.6))]
    f = tl / d
    for (fa, a), (fb, b) in zip(keys, keys[1:]):
        if f <= fb:
            k = smooth((f - fa) / (fb - fa))
            return tuple(lerp(a[i], b[i], k) for i in range(3))
    return keys[-1][1]


LOOKCAM = FnCam(look_cam)
LOOKCAM.by_hand = True
EP.shot('look', lines=['n3'], pre=0.8, post=1.2, tod='night', tint=(0.86, 0.86, 0.98), music='sad', **NOPUD, cam=LOOKCAM, **HALF_CART)
EP.shot('grandson', lines=['t8'], pre=0.3, post=0.5, **NIGHT, cam=ct(1.9, 2.4), **HALF_CART, props_front=[tear('tiger', T_AT, a=ease(0, 1, 5.5, 6.5))],
        actors=[T_S(look=ease_look((0.6, -0.8), (0, 0.5), 5, 6.5), eye=0.95, **SAD)])
EP.shot('funny_thing', lines=['n4'], pre=0.4, post=0.5, music='reveal', **NIGHT, cam=ct(1.7, 2.1), **HALF_CART,
        actors=[T_S(look=ease_look((0.3, -0.8), (0, 0.1), 3, 5), eye=0.9, brows=-0.3, smile=ease(-0.4, 0.8, 4, 6.5))])
EP.shot('its_me', lines=['t9', 'w6', 't10'], pre=0.2, gap=0.3, post=0.5, **NIGHT, cam=two(1.8, 2.0), **HALF_CART,
        actors=[W_S(look=TO_R, eye=0.8, smile=0.9), T_S(look=lambda tl, d: (0.5, -0.7) if tl < 3.2 else (-0.7, 0), eye=1, brows=lambda tl, d: 0.5 if tl < 3.2 else -0.6, smile=0.5)])

# ---- midnight
CROWS = [('wire', 0, 1178, 1), ('crow', 610, 1190, 0.62, dict(face=-1)), ('crow', 700, 1192, 0.62, dict(face=-1))]
MID = dict(tod='night', tint=(0.76, 0.80, 0.99), **NOPUD)
EP.shot('midnight', lines=['n5'], pre=0.9, post=0.5, card='Midnight', fade=True, music='tension', **MID,
        cam=move((600, 1420, 1.15), (610, 1510, 1.4)), sfx=[(1.6, 'crow')],
        props_back=[WDRUM, *CROWS, cart(cover=0.86, lamp=1.0),
                    ('eyes', ease(930, 850, 1.5, 5.5), 1795, 1.0, dict(a=ease(0, 1, 1.0, 2.2)))],
        actors=[w_drum(eye=0.45, look=(0.8, 0.2), head_lift=0.2), tiger_cart(look=lambda tl, d: (0.3, -0.7) if tl < 2.5 else (0.9, 0.4), eye=1.0, mood='alert', brows=-0.5, tail=0.8)])
K_AT = (770, 1905)
KS = lambda **k: Actor('kaalu', 'sit', at=K_AT, scale=CAT, **k)
EP.shot('kaalu', lines=['k1'], pre=1.3, post=0.3, **MID, cam=move((650, 1660, 1.6), (650, 1650, 1.75)), **HALF_CART,
        actors=[tiger_cart(look=(0.8, 0.7), eye=1, brows=-0.7, tail=0.8, head_dx=shaky(1.2)),
                Actor('kaalu', 'walk', at=(1180, 1905), to=K_AT, move=(0, 1.5), then='sit', face=-1, scale=CAT, look=(-0.8, -0.8), brows=0.8, smile=0.9)])
EP.shot('not_moving', lines=['t11'], pre=0.2, post=0.4, **MID, cam=close('tiger', T_CART, 1.7, 2.1, scale=CAT), **HALF_CART,
        actors=[tiger_cart(look=(0.7, 0.6), eye=1, brows=ease(-0.9, 0.5, 2.4, 3.4), smile=ease(-1.4, -0.3, 2.4, 3.4), head_dx=shaky(1.6), fur_spiky=ease(1, 0, 2.4, 3.6))])
EP.shot('friend', lines=['k2', 't12', 'k3'], pre=0.2, gap=0.5, post=0.5, music='calm', **MID, cam=move((660, 1650, 1.75), (660, 1655, 1.9)), **HALF_CART,
        actors=[tiger_cart(look=(0.8, 0.7), eye=0.95, brows=-0.4, smile=0.3, tail=0.8),
                KS(look=ease_look((-0.8, -0.8), (0.1, 0.6), 5.4, 6.6), brows=ease(0.8, -0.7, 5, 6.2), smile=-0.4)])
EP.shot('leaves', lines=['n6'], pre=0.3, post=1.0, **MID, cam=move((650, 1640, 1.75), (640, 1600, 1.5)), sfx=[(2.0, 'footsteps')], **HALF_CART,
        actors=[tiger_cart(look=(0.8, 0.6), eye=0.9, brows=-0.3, smile=0.3, tail=0.8),
                Actor('kaalu', 'walk', at=K_AT, to=(1290, 1905), move=(1.6, 4.6), wait='sit', scale=CAT, look=(0.1, 0.6), then=None, head_down=0.25)])

# ---- sunrise
A_END = 905
DAWN = dict(tod='morning', rays=0.45, **NOPUD)
EP.shot('dawn', lines=['n7'], pre=0.9, post=0.6, card='Sunrise', fade=True, music='morning', **DAWN,
        cam=move((600, 1400, 1.12), (640, 1450, 1.35)), sfx=[(0.6, 'bell'), (1.4, 'footsteps')],
        props_back=[WDRUM, cart(cover=ease(0.86, 0.12, 6.4, 7.6), lamp=0.0)],
        props_front=[('amma', lambda tl, d: lerp(1330, A_END, smooth((tl - 1.0) / 2.6)), CART[1] + 40, CS,
                      dict(phase=lambda tl, d: tl * 11 if 1.0 < tl < 3.6 else 0, worry=ease(1.0, 0.0, 3.5, 5.0),
                           hand=lambda tl, d: (lerp(80, 250, smooth((tl - 5.2) / 1.0)) - 190 * smooth((tl - 6.4) / 1.2),
                                               lerp(-330, -415, smooth((tl - 5.2) / 1.0)))))],
        actors=[tiger_cart('curl', eye=0.0)])
PX = lambda tl, d: lerp(735, 598, smooth((tl - 8.2) / 1.6))
PY = lambda tl, d: lerp(1440, CTOP - 22, smooth((tl - 8.2) / 1.6)) - 60 * math.sin(smooth((tl - 8.2) / 1.6) * math.pi)
EP.shot('fattest', lines=['n8'], pre=0.3, post=1.6, music='reveal', **DAWN,
        cam=move((650, 1430, 1.5), (630, 1470, 1.8)), sfx=[(9.8, 'plop')],
        props_back=[WDRUM, cart(cover=0.12, lamp=0.0)],
        props_front=[('amma', A_END, CART[1] + 40, CS,
                      dict(laugh=lambda tl, d: 1.0 if 3.8 < tl < 7.0 or tl > 10.6 else 0.0,
                           hand=lambda tl, d: (90, -330) if tl < 7.2 else ((A_END - PX(tl, d)) / CS + 6, (PY(tl, d) - CART[1] - 40) / CS - 10) if tl < 10.2
                           else (lerp((A_END - 598) / CS, 90, smooth((tl - 10.2) / 1.0)), lerp((CTOP - 62 - CART[1]) / CS, -330, smooth((tl - 10.2) / 1.0))))),
                     ('pomfret', PX, PY, 0.62, dict(show=lambda tl, d: 1 if tl > 7.4 else 0))],
        actors=[tiger_cart('curl', eye=ease(0.0, 0.7, 3.4, 5), head_lift=ease(0, 0.4, 3.4, 5), look=(0.7, -0.4), smile=ease(0, 1, 7, 9))])

# ---- half of it
T_HOME, W_HOME = (635, 1890), (400, 1880)
FISH = ('pomfret', 510, 1935, 0.62)
TH = lambda **k: Actor('tiger', 'sit', at=T_HOME, **k)
WH = lambda **k: Actor('whisker', 'sit', at=W_HOME, tail_side=-1, **k)
HOME = dict(tod='morning', rays=0.45, **NOPUD, props_back=[WDRUM], props_front=[FISH])
EP.shot('half', lines=['t13'], pre=0.3, post=0.6, fade=True, music='playful', sfx=[(0.3, 'tada')], **HOME, cam=move((510, 1750, 1.75), (510, 1750, 1.9)),
        actors=[WH(look=ease_look((0.8, 0.1), (0.6, 0.8), 3, 4), eye=0.85, smile=1), TH(look=ease_look((-0.3, 0.8), (-0.7, 0), 3, 3.8), eye=1, smile=1.3, tilt=giggle(0.06))])
EP.shot('tiger_asks', lines=['t14'], pre=0.4, post=1.9, music='calm', **dict(HOME, props_front=[]), cam=close('tiger', T_HOME, 1.8, 2.3),
        actors=[TH(look=EYES, eye=1, brows=-0.5, smile=0.3, tilt=ease(0, 0.12, 2, 3.4))])
EP.shot('buns', lines=['w7'], pre=0.2, post=0.8, **HOME, cam=close('whisker', W_HOME, 1.7, 2.0),
        actors=[WH(look=EYES, eye=0.8, brows=-0.3, smile=1, tilt=0.06)])
EP.shot('smiling', lines=['t15'], pre=0.3, post=4.2, music='home', **HOME, cam=move((510, 1755, 1.9), (510, 1735, 1.6), 5, 10),
        actors=[WH(look=TO_R, eye=0.7, smile=1), TH(look=ease_look((0, 0.6), (-0.7, 0), 4.5, 5.2), eye=1, smile=ease(0.2, 1.4, 4, 5.4))])
story_end(EP, 't15')
EP.shot('end', lines=['w8'], pre=0.8, post=3.5, music='wise', tod='sunset', **NOPUD, rays=0.4, cam=move((510, 1590, 1.3), (510, 1580, 1.4)), props_back=[WDRUM],
        actors=[WH(look=EYES, eye=0.8, smile=1), Actor('tiger', 'curl', at=(690, 1900), eye=0.0, smile=0.9)])

# time passes or the place changes here: dip to black instead of a hard cut
soften(EP, 'sit_with_me', 'grandson')

# the 2:59 download copy: the bun, the cart, the long night and the fattest fish stay
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('thank_you', 'finding', 'told_me', 'go_look', 'its_me', 'tiger_asks', 'buns', 'funny_thing', 'grandson', 'not_moving'),
               hold={'smiling': 2.2, 'end': 1.8})
