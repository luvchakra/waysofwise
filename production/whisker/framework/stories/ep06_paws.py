"""Episode 6: The Journey Begins Beneath Your Paws (motivation). Remade 2026-12-22 like ep01/ep02: Whisker is scared of
big walls too; Tiger learns from an ant and only climbs the crate... and then the next thing. Voices: ElevenLabs.
Episode-specific pieces live here so the shared framework stays untouched:
  - set 'cinema': tall side-on view of the old cinema building (crate, tailor's sill, tin awning, ledge, pipe,
    rooftop, gap, ladder, water tank)
  - set 'vista': the view from the tank (city, river, bridge)
  - Hopper: an actor that hops / climbs through keyframes
"""
import math, random
import cairo
import whisker.engine as engine
from whisker.engine import *
from whisker.remake import *
from whisker.art import cat_sit, cat_curl, cat_walk, drum as art_drum, crate as art_crate
from whisker.sets import PROPS, pigeon

S = SPOTS
EP = Episode(
    id='ep06', title="Can Tiger Climb the Giant Water Tank?",
    nugget="Tiny paws, giant tank. Ready, steady... one step!",
    nugget_sub='You can be scared, and still take a very small one.',
    source='Tao Te Ching, chapter 64', tod='morning', rain=False, seed=6, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', "[warmly] Have you ever looked at something so big, that your legs said, no thank you? [amused] Tiger's legs said that every single morning."),
    ('co2', 'tiger', "[in awe] One day, I'm going to climb all the way up there."),
    ('co3', 'tiger', '[softly] Just... not today.'),
    ('co4', 'narrator', '[whispers] But that very same evening, a very small cat would be sitting on the very top of the city. [curious] How do you think he got there?'),
    ('n1', 'narrator', '[warmly] High above the alley, on top of the old cinema, stood a rusty water tank. The pigeons said that from up there, you could see the river.'),
    ('t1', 'tiger', "[excited] I've never seen a river! Today's the day. I can feel it!"),
    ('n2', 'narrator', '[amused] Then he had breakfast. And the feeling went away.'),
    ('t2', 'tiger', "[sad] Whisker, I think something's wrong with me. I really, really want to go. And then I just... don't."),
    ('w1', 'whisker', '[gently] Come and tell me. What happens, when you look up?'),
    ('t3', 'tiger', "[softly] It's so big. And I'm so small. [voice breaking] And my tummy says, you can't."),
    ('w2', 'whisker', '[warmly] Mine says that too. You know the big wall, by the station? I sat under it for a whole summer. I told everyone I was resting.'),
    ('t4', 'tiger', '[giggles] Were you resting?'),
    ('w3', 'whisker', "[chuckles] I was terrified. [softly] Nobody knew. I'm telling you."),
    ('t5', 'tiger', "[softly] I'm terrified, too."),
    ('w4', 'whisker', "[warmly] Then let's be terrified together. [playful] Oh, look who's here."),
    ('n3', 'narrator', '[in awe] It was an ant. She was carrying a grain of rice, ten times as big as herself. One tiny step. And then one tiny step.'),
    ('t6', 'tiger', "[thoughtful] She isn't looking at how far it is. [curious] She's only looking at her feet."),
    ('t7', 'tiger', "[thoughtful] What if I don't climb the whole cinema? [softly] What if I only climb... that crate?"),
    ('w5', 'whisker', "[warmly] I'd love to see that."),
    ('t8', 'tiger', "[excited] I did it! Did you see? [curious] Now there's a windowsill!"),
    ('n4', 'narrator', '[warmly] From the crate, he hopped to the windowsill. From the windowsill, to the tin roof. And from the tin roof, to a very high ledge.'),
    ('t9', 'tiger', "[scared] Whisker? I looked up. I shouldn't have looked up! [voice breaking] I can't do it."),
    ('w6', 'whisker', "[calling] I'm here, Tiger! I can see you! You can come down, and I'll be just as proud."),
    ('w7', 'whisker', '[gently] Where are your paws?'),
    ('t10', 'tiger', "[nervous] On the ledge. [softly] They're... okay, actually. [thoughtful] And there's a pipe. It's quite close."),
    ('n5', 'narrator', "[softly] He wasn't ready. He wasn't feeling brave. He just put one paw on the pipe. And then the other one."),
    ('n6', 'narrator', '[excited] Up the pipe! Along the roof! Over the gap! One more little step. And one more. And one more...'),
    ('n7', 'narrator', '[whispers] And then, there was nothing left to climb.'),
    ('t11', 'tiger', "[in awe] Oh... [whispers] the river. It's all silver."),
    ('t12', 'tiger', "[softly] Is there something that's too big for you, right now? [warmly] I was so scared. I'm still a bit scared. And I'm here!"),
    ('t13', 'tiger', '[excited] Whisker! I saw it! I saw the river!'),
    ('w8', 'whisker', '[warmly] Tell me everything. Start from the crate.'),
    ('mi1', 'mithu', "[in awe] Did you really climb the cinema? But it's so HIGH!"),
    ('t14', 'tiger', "[warmly] It is, isn't it? I was scared too. [softly] Shall we just look at that crate?"),
    ('w9', 'whisker', "[warmly] If something feels much too big today, little one, don't worry about the top. [softly] What's the very first little step? I'd love to see it."),
])

# ================================================================ geometry of the cinema set
GROUND = 1800
BX0, BX1 = 140, 1900          # cinema facade
ROOF = -940                   # parapet top
BLOCK = (200, 640, -1100)     # projection-room block on the roof: x0, x1, top
TOWER = (860, 1160, -1480)    # stair tower: x0, x1, top
BALC = (770, 860, -1100)      # balcony on the tower's left face
TANK = (890, 1130, -1560, -1860)
PIPE_X = 420
LEDGE = 760
BRACKETS = [560, 330, 100, -130, -360, -590, -820]
DRUM_X, DRUM_TOP = 260, 1611
CRATE = (400, 550, 1650)
SILL_Y, AWN_Y = 1330, 1050
# places Tiger stands
P_DRUM, P_CRATE, P_SILL, P_AWN, P_LEDGE = (260, DRUM_TOP), (475, 1650), (700, SILL_Y), (460, AWN_Y), (300, LEDGE)
P_TOP = (1010, -1860)
W_SPOT = (780, 1800)
CS = 0.8                      # character scale in this set

_rnd = random.Random(66)
STAINS = [(_rnd.uniform(BX0, BX1), _rnd.uniform(ROOF, 1500), _rnd.uniform(30, 120), _rnd.uniform(60, 260),
           _rnd.uniform(0.03, 0.08)) for _ in range(70)]
BRICKS = [(_rnd.uniform(BX0 + 20, BX1 - 80), _rnd.uniform(ROOF + 60, 1450)) for _ in range(40)]
FAR = []
_x = -1400
while _x < 2600:
    _w = _rnd.uniform(70, 190)
    FAR.append((_x, _w, _rnd.uniform(80, 420), _rnd.random()))
    _x += _w + _rnd.uniform(-10, 30)
CLOUDS = [(_rnd.uniform(-800, 1900), _rnd.uniform(-2600, 900), _rnd.uniform(160, 360), _rnd.uniform(0.5, 1)) for _ in range(16)]
SKY3 = [('#6fa8dc', '#bfe0f0', '#fff2d0'), ('#4f94d4', '#a9d3f2', '#ffe7b0'), ('#5a3a6a', '#f08a5e', '#ffc47a')]


def sky_cols(sun):
    a, b, k = (SKY3[0], SKY3[1], sun * 2) if sun < 0.5 else (SKY3[1], SKY3[2], sun * 2 - 1)
    return [mix(a[i], b[i], smooth(k)) for i in range(3)]


def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def label(ctx, txt, font, size, cx, y, col, bold=False):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    e = ctx.text_extents(txt)
    ctx.move_to(cx - e.x_advance / 2, y)
    setc(ctx, col)
    ctx.show_text(txt)


def window(ctx, x, y, w, h, lit=0.0, pot=False, cloth=None):
    # arched window with open shutters
    ctx.move_to(x, y + h)
    ctx.line_to(x, y + w * 0.3)
    ctx.curve_to(x, y - w * 0.15, x + w, y - w * 0.15, x + w, y + w * 0.3)
    ctx.line_to(x + w, y + h)
    ctx.close_path()
    ctx.set_source(lin_grad(0, y, 0, y + h, [(0, mix('#27364a', '#ffcf7a', lit)), (1, mix('#141c2a', '#e89a4a', lit))]))
    ctx.fill_preserve()
    setc(ctx, '#6b4a36')
    ctx.set_line_width(9)
    ctx.stroke()
    setc(ctx, '#6b4a36')
    ctx.set_line_width(4)
    ctx.move_to(x + w / 2, y - 8)
    ctx.line_to(x + w / 2, y + h)
    ctx.move_to(x, y + h * 0.45)
    ctx.line_to(x + w, y + h * 0.45)
    ctx.stroke()
    if cloth:
        ctx.move_to(x + 6, y + 20)
        ctx.curve_to(x + w * 0.5, y + 50, x + w * 0.3, y + h * 0.6, x + 8, y + h - 6)
        ctx.close_path()
        setc(ctx, cloth, 0.85)
        ctx.fill()
    for sx, d in ((x - 44, 1), (x + w + 4, -1)):
        ctx.rectangle(sx, y + 10, 40, h - 10)
        fill_stroke(ctx, '#3f8a82', 3)
        setc(ctx, '#2c6660')
        ctx.set_line_width(3)
        for k in range(1, 7):
            ctx.move_to(sx + 5, y + 10 + (h - 10) * k / 7)
            ctx.line_to(sx + 35, y + 10 + (h - 10) * k / 7)
        ctx.stroke()
    ctx.rectangle(x - 14, y + h, w + 28, 14)
    fill_stroke(ctx, '#f1dcc0', 3)
    if pot:
        poly(ctx, [(x + 14, y + h - 30), (x + 50, y + h - 30), (x + 44, y + h), (x + 20, y + h)])
        fill_stroke(ctx, '#b5532f', 3)
        for k in range(5):
            ellipse(ctx, x + 18 + k * 7, y + h - 44 - (k % 2) * 12, 9, 13)
            setc(ctx, '#4f9a4a' if k % 2 else '#6ab85a')
            ctx.fill()
        ellipse(ctx, x + 32, y + h - 62, 7, 7)
        setc(ctx, '#ff6f8a')
        ctx.fill()


def ladder(ctx, x, y0, y1, w=44):
    setc(ctx, '#4a3b36')
    ctx.set_line_width(7)
    for xx in (x - w, x):
        ctx.move_to(xx, y0)
        ctx.line_to(xx, y1)
    ctx.stroke()
    ctx.set_line_width(5)
    y = y0 - 24
    while y > y1 + 10:
        ctx.move_to(x - w, y)
        ctx.line_to(x, y)
        y -= 46
    ctx.stroke()


def far_layer(ctx, sun):
    """Hazy distant town, drawn in its own parallax space (baseline y=0)."""
    haze = mix(mix('#9fb8d6', '#7f9cc4', sun), '#8a5a7a', max(0, sun * 2 - 1))
    for i, (x, w, h, r) in enumerate(FAR):
        col = mix(haze, sky_cols(sun)[2], 0.25 + 0.3 * r)
        ctx.rectangle(x, -h, w, h + 900)
        setc(ctx, col)
        ctx.fill()
        if r > 0.8:      # little dome or tank
            ellipse(ctx, x + w / 2, -h, w * 0.3, w * 0.22)
            ctx.fill()
        if r < 0.15:
            ctx.rectangle(x + w * 0.45, -h - 70, 5, 70)
            ctx.fill()
        if sun > 0.7:
            rr = random.Random(i)
            setc(ctx, '#ffd98a', (sun - 0.7) * 2.5)
            for _ in range(int(h / 60)):
                ctx.rectangle(x + rr.uniform(8, w - 16), -h + rr.uniform(14, h - 10), 7, 9)
                ctx.fill()


def cinema(ctx, t, cam, sun=0.0, crate_glow=0.0, birds=1.0):
    cx, cy, z = cam
    # ---- sky (screen space)
    c = sky_cols(sun)
    ctx.save()
    ctx.identity_matrix()
    ctx.rectangle(0, 0, W, H)
    k = min(max((cy + 1900) / 3600, 0), 1)        # looking higher -> deeper sky
    ctx.set_source(lin_grad(0, -700 + 900 * k, 0, 1700 + 900 * k, [(0, c[0]), (0.55, c[1]), (1, c[2])]))
    ctx.fill()
    # sun glow, low on the left as evening comes
    if sun > 0.4:
        a = (sun - 0.4) / 0.6
        ctx.set_source(rad_grad(120, 1250 + 500 * k, 10, 900, [(0, (1, 0.86, 0.6, 0.75 * a)), (0.3, (1, 0.62, 0.36, 0.3 * a)), (1, (1, 0.5, 0.3, 0))]))
        ctx.paint()
    # clouds (parallax 0.45)
    ctx.translate(W / 2, H / 2)
    ctx.scale(z, z)
    ctx.save()
    ctx.translate(-(540 + (cx - 540) * 0.45), -cy * 0.45)
    for x, y, r, al in CLOUDS:
        xx = (x + t * 6 + 900) % 2900 - 900
        cc = mix('#ffffff', '#ffd0a8', sun * 0.8)
        for dx, dy, rr in ((0, 0, 1), (-0.7, 0.12, 0.62), (0.75, 0.1, 0.7), (0.2, -0.22, 0.6)):
            ellipse(ctx, xx + dx * r, y * 0.45 + dy * r, r * rr, r * rr * 0.36)
            setc(ctx, cc, 0.55 * al)
            ctx.fill()
    ctx.restore()
    # far town (parallax 0.25)
    ctx.translate(-(540 + (cx - 540) * 0.25), -(cy * 0.25) + 520)
    far_layer(ctx, sun)
    ctx.restore()

    # ---- neighbour building on the left
    ctx.rectangle(-1300, 420, 1330, 1500)
    ctx.set_source(lin_grad(-400, 0, 30, 0, [(0, '#b9705a'), (1, '#8f5246')]))
    ctx.fill()
    ctx.rectangle(-1300, 400, 1345, 30)
    fill_stroke(ctx, '#d99a7a', 3)
    for i in range(6):
        for j in range(4):
            ctx.rectangle(-1180 + i * 200, 520 + j * 300, 80, 130)
            fill_stroke(ctx, '#2c3340' if (i + j) % 3 else mix('#2c3340', '#ffcf7a', 0.3 + 0.7 * sun), 5, '#5e382e')
    # washing line from the neighbour to the cinema
    setc(ctx, '#4a3b36')
    ctx.set_line_width(2.5)
    ctx.move_to(30, 470)
    ctx.curve_to(70, 500, 110, 500, BX0, 480)
    ctx.stroke()

    # ---- cinema facade
    ctx.rectangle(BX0, ROOF, BX1 - BX0, GROUND - ROOF)
    ctx.set_source(lin_grad(BX0, 0, BX0 + 1100, 0, [(0, '#f2cfa2'), (0.5, '#ecc194'), (1, '#dfae84')]))
    ctx.fill()
    for x, y, w, h, a in STAINS:          # weather stains
        ctx.save()
        ctx.rectangle(BX0, ROOF, BX1 - BX0, GROUND - ROOF)
        ctx.clip()
        ctx.set_source(lin_grad(0, y, 0, y + h, [(0, (0.45, 0.3, 0.22, a * 2.2)), (1, (0.45, 0.3, 0.22, 0))]))
        ctx.rectangle(x, y, w, h)
        ctx.fill()
        ctx.restore()
    setc(ctx, '#c9906a', 0.55)          # exposed bricks
    for x, y in BRICKS:
        for k in range(3):
            rrect(ctx, x + (k % 2) * 22, y + k * 17, 40, 13, 3)
            ctx.fill()
    # art-deco fins on the left edge
    for k in range(3):
        ctx.rectangle(BX0 + 14 + k * 26, ROOF, 12, LEDGE - ROOF)
        setc(ctx, '#fbe3bf', 0.8)
        ctx.fill()
    # upper windows
    for ci, wx in enumerate((560, 900, 1240, 1580)):
        for ri, wy in enumerate((440, 100, -240, -580)):
            lit = sun * (1 if (ci + ri) % 3 == 0 else 0.25) if sun > 0.6 else 0
            window(ctx, wx, wy, 120, 190, lit, pot=(ci + ri) % 4 == 1,
                   cloth=('#e8607a', '#f2c14e', '#5aa6c8')[(ci + ri) % 3] if (ci * 2 + ri) % 3 == 0 else None)
    # vertical CINEMA sign
    sx, sy0, sy1 = 716, -780, 400
    ctx.rectangle(sx - 10, sy0 - 10, 124, sy1 - sy0 + 20)
    fill_stroke(ctx, '#5b2a2a', 4)
    rrect(ctx, sx, sy0, 104, sy1 - sy0, 14)
    ctx.set_source(lin_grad(sx, 0, sx + 104, 0, [(0, '#c23b32'), (1, '#9c2a2a')]))
    ctx.fill()
    for i, ch in enumerate('CINEMA'):
        label(ctx, ch, 'Yatra One', 112, sx + 52, sy0 + 170 + i * 190, '#ffe9b8')
    for i in range(27):                    # bulbs
        on = 0.55 + 0.45 * math.sin(t * 3 + i * 0.9)
        for bx in (sx - 4, sx + 108):
            ellipse(ctx, bx, sy0 + 10 + i * 45, 6, 6)
            setc(ctx, mix('#b98a4a', '#fff2b0', on * (0.3 + 0.7 * sun)))
            ctx.fill()
    # cornice ledge
    ctx.rectangle(BX0 - 16, LEDGE, BX1 - BX0 + 16, 34)
    ctx.set_source(lin_grad(0, LEDGE, 0, LEDGE + 34, [(0, '#fff0d6'), (1, '#d8aa80')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(BX0, LEDGE + 34, BX1 - BX0, 16)
    setc(ctx, (0.3, 0.18, 0.12, 0.25))
    ctx.fill()

    # ---- rooftop: parapet, block, tower, tank
    bx0, bx1, btop = BLOCK
    ctx.rectangle(bx0, btop, bx1 - bx0, ROOF - btop)
    ctx.set_source(lin_grad(bx0, 0, bx1, 0, [(0, '#eac59a'), (1, '#d4a57c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(bx0 - 12, btop - 4, bx1 - bx0 + 24, 22)
    fill_stroke(ctx, '#fbe6c6', 4)
    ellipse(ctx, 540, -1015, 34, 34)
    fill_stroke(ctx, '#27364a', 7, '#6b4a36')
    tx0, tx1, ttop = TOWER
    ctx.rectangle(tx0, ttop, tx1 - tx0, ROOF - ttop)
    ctx.set_source(lin_grad(tx0, 0, tx1, 0, [(0, '#e6bd92'), (1, '#c99a74')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(tx0 - 12, ttop - 4, tx1 - tx0 + 24, 22)
    fill_stroke(ctx, '#fbe6c6', 4)
    window(ctx, 960, -1330, 90, 150, sun if sun > 0.6 else 0)
    ctx.rectangle(950, -1090, 110, 150)       # roof door
    fill_stroke(ctx, '#3f8a82', 4)
    # parapet with little posts
    ctx.rectangle(BX0 - 10, ROOF, BX1 - BX0 + 10, 36)
    fill_stroke(ctx, '#fbe6c6', 4)
    for x in range(BX0 + 30, BX1, 120):
        if bx0 - 30 < x < bx1 + 10 or tx0 - 30 < x < tx1 + 10:
            continue
        ctx.rectangle(x, ROOF - 26, 26, 26)
        fill_stroke(ctx, '#f1d4ac', 3)
    # roof clutter far right: dish + clothesline
    setc(ctx, '#4a3b36')
    ctx.set_line_width(5)
    ctx.move_to(1330, ROOF)
    ctx.line_to(1330, ROOF - 120)
    ctx.move_to(1620, ROOF)
    ctx.line_to(1620, ROOF - 120)
    ctx.stroke()
    ctx.set_line_width(2.5)
    ctx.move_to(1330, ROOF - 112)
    ctx.curve_to(1430, ROOF - 92, 1520, ROOF - 92, 1620, ROOF - 112)
    ctx.stroke()
    for i, col in enumerate(('#e8607a', '#f7f0e0', '#5aa6c8', '#f2c14e')):
        xx = 1370 + i * 62
        sw = math.sin(t * 1.8 + i) * 5
        poly(ctx, [(xx, ROOF - 100), (xx + 44, ROOF - 99), (xx + 46 + sw, ROOF - 40), (xx + 2 + sw, ROOF - 42)])
        fill_stroke(ctx, col, 2.5)
    # balcony + railing
    ax0, ax1, ay = BALC
    ctx.rectangle(ax0 - 6, ay, ax1 - ax0 + 6, 16)
    fill_stroke(ctx, '#8a5a44', 3)
    poly(ctx, [(ax0 + 10, ay + 16), (ax1, ay + 16), (ax1, ay + 70)])
    fill_stroke(ctx, '#6e4636', 3)
    setc(ctx, '#3a2f2c')
    ctx.set_line_width(5)
    ctx.move_to(ax0, ay)
    ctx.line_to(ax0, ay - 70)
    ctx.line_to(ax0 + 34, ay - 70)
    ctx.stroke()
    ladder(ctx, tx0 - 2, ay, ttop - 40)
    # tower-top railing
    setc(ctx, '#3a2f2c')
    ctx.set_line_width(5)
    ctx.move_to(tx0 + 4, ttop - 60)
    ctx.line_to(tx1 - 4, ttop - 60)
    for x in range(tx0 + 4, tx1, 49):
        ctx.move_to(x, ttop)
        ctx.line_to(x, ttop - 60)
    ctx.stroke()
    # water tank on legs
    kx0, kx1, kbot, ktop = TANK
    setc(ctx, '#3a2f2c')
    ctx.set_line_width(9)
    for x in (kx0 + 24, kx1 - 24):
        ctx.move_to(x, ttop)
        ctx.line_to(x, kbot + 10)
    ctx.move_to(kx0 + 24, ttop)
    ctx.line_to(kx1 - 24, kbot + 10)
    ctx.stroke()
    ctx.rectangle(kx0, ktop, kx1 - kx0, kbot - ktop)
    ctx.set_source(lin_grad(kx0, 0, kx1, 0, [(0, '#8a4326'), (0.3, '#c9713e'), (0.62, '#a8552e'), (1, '#6e3420')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    rr = random.Random(9)
    for _ in range(26):
        ellipse(ctx, rr.uniform(kx0 + 10, kx1 - 10), rr.uniform(ktop + 20, kbot - 10), rr.uniform(6, 26), rr.uniform(5, 16))
        setc(ctx, rr.choice(['#5e2c1a', '#d98a52', '#74381f']), 0.4)
        ctx.fill()
    for yy in (0.33, 0.66):
        ctx.move_to(kx0, ktop + (kbot - ktop) * yy)
        ctx.curve_to(kx0 + 80, ktop + (kbot - ktop) * yy + 12, kx1 - 80, ktop + (kbot - ktop) * yy + 12, kx1, ktop + (kbot - ktop) * yy)
        setc(ctx, '#5e2c1a')
        ctx.set_line_width(6)
        ctx.stroke()
    ellipse(ctx, (kx0 + kx1) / 2, kbot, (kx1 - kx0) / 2, 14)
    setc(ctx, '#5e2c1a', 0.6)
    ctx.fill()
    ellipse(ctx, (kx0 + kx1) / 2, ktop, (kx1 - kx0) / 2, 22)
    fill_stroke(ctx, '#c47a4a', 4)
    ladder(ctx, kx0 - 2, ttop, ktop - 6, 40)
    if birds:
        pigeon(ctx, 1180, ROOF - 0, 0.9, t)
        pigeon(ctx, 590, btop - 4, 0.8, t + 1.3)
        for i in range(3):       # flying pigeons circling the tank
            a = t * 0.5 + i * 2.1
            fx, fy = 900 + math.cos(a) * 420, -1900 + math.sin(a * 1.3) * 110 - i * 60
            fl = math.sin(t * 9 + i) * 16
            setc(ctx, '#5c6474')
            ctx.set_line_width(5)
            ctx.move_to(fx - 26, fy - fl)
            ctx.curve_to(fx - 10, fy - 8, fx - 4, fy, fx, fy + 3)
            ctx.curve_to(fx + 4, fy, fx + 10, fy - 8, fx + 26, fy - fl)
            ctx.stroke()

    # ---- drain pipe with brackets
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(PIPE_X + 40, LEDGE - 6)
    ctx.curve_to(PIPE_X + 10, LEDGE - 10, PIPE_X, LEDGE - 30, PIPE_X, LEDGE - 60)
    ctx.line_to(PIPE_X, btop + 40)
    ctx.curve_to(PIPE_X, btop + 18, PIPE_X + 10, btop + 12, PIPE_X + 40, btop + 12)
    setc(ctx, LINE)
    ctx.set_line_width(26)
    ctx.stroke_preserve()
    setc(ctx, '#7f8f86')
    ctx.set_line_width(19)
    ctx.stroke_preserve()
    setc(ctx, '#aebdb2')
    ctx.set_line_width(6)
    ctx.stroke()
    for by in BRACKETS:
        rrect(ctx, PIPE_X - 46, by - 4, 76, 20, 5)
        fill_stroke(ctx, '#5a4a44', 3.5)
        for bx in (PIPE_X - 36, PIPE_X + 20):
            ellipse(ctx, bx, by + 6, 4, 4)
            setc(ctx, '#c9b8a8')
            ctx.fill()
        setc(ctx, (0.45, 0.25, 0.15, 0.35))       # rust run
        ctx.rectangle(PIPE_X - 5, by + 16, 10, 60)
        ctx.fill()

    # ---- ground floor
    ctx.rectangle(BX0, 1520, BX1 - BX0, GROUND - 1520)
    setc(ctx, '#b8735c', 0.85)
    ctx.fill()
    # shop door with rolled shutter, under the tin awning
    ctx.rectangle(230, 1150, 260, 650)
    fill_stroke(ctx, '#6f8794', 4)
    setc(ctx, '#55707e')
    ctx.set_line_width(3)
    for yy in range(1170, 1800, 22):
        ctx.move_to(232, yy)
        ctx.line_to(488, yy)
    ctx.stroke()
    poly(ctx, [(190, AWN_Y), (560, AWN_Y), (584, AWN_Y + 66), (166, AWN_Y + 66)])
    ctx.set_source(lin_grad(0, AWN_Y, 0, AWN_Y + 66, [(0, '#c5cdd2'), (1, '#8c979e')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    for i in range(1, 19):
        xa = 190 + i * 370 / 19
        xb = 166 + i * 418 / 19
        ctx.move_to(xa, AWN_Y + 2)
        ctx.line_to(xb, AWN_Y + 64)
        setc(ctx, '#6f7a82' if i % 2 else '#e6ecee', 0.8)
        ctx.set_line_width(3)
        ctx.stroke()
    rr = random.Random(4)
    for _ in range(9):
        ellipse(ctx, rr.uniform(190, 560), AWN_Y + rr.uniform(20, 60), rr.uniform(8, 22), rr.uniform(4, 9))
        setc(ctx, '#a05a30', 0.5)
        ctx.fill()
    # tailor's shop window + sill + sign
    ctx.rectangle(600, 1050, 300, 280)
    ctx.set_source(lin_grad(0, 1050, 0, 1330, [(0, '#3b2a2a'), (1, '#5a3a2c')]))
    ctx.fill()
    ctx.set_source(rad_grad(750, 1100, 5, 190, [(0, (1, 0.85, 0.5, 0.75)), (1, (1, 0.7, 0.3, 0))]))
    ctx.rectangle(600, 1050, 300, 280)
    ctx.fill()
    for i, col in enumerate(('#e8607a', '#f2c14e', '#5aa6c8', '#8fc46a', '#f08a4a')):   # hanging kurtas
        xx = 622 + i * 54
        poly(ctx, [(xx, 1082), (xx + 40, 1082), (xx + 50, 1110), (xx + 40, 1114), (xx + 42, 1210), (xx - 2, 1210),
                   (xx, 1114), (xx - 10, 1110)])
        fill_stroke(ctx, col, 2.5)
    setc(ctx, '#2a1d1a')                      # sewing machine silhouette
    rrect(ctx, 760, 1262, 110, 22, 6)
    ctx.fill()
    rrect(ctx, 840, 1236, 30, 40, 6)
    ctx.fill()
    ctx.rectangle(690, 1300, 200, 30)
    ctx.fill()
    ctx.rectangle(600, 1050, 300, 280)
    setc(ctx, '#6b4a36')
    ctx.set_line_width(10)
    ctx.stroke()
    ctx.rectangle(576, SILL_Y, 348, 24)
    fill_stroke(ctx, '#f6e2c4', 4)
    rrect(ctx, 590, 940, 320, 84, 8)
    fill_stroke(ctx, '#1f6f6a', 4)
    label(ctx, 'RAJU TAILORS', 'Kalam', 46, 750, 999, '#ffe9b8', bold=True)
    # film poster
    ctx.rectangle(1000, 1120, 250, 360)
    fill_stroke(ctx, '#f2c14e', 4)
    ellipse(ctx, 1125, 1250, 70, 70)
    setc(ctx, '#e8607a')
    ctx.fill()
    label(ctx, 'AAJ', 'Yatra One', 60, 1125, 1430, '#5b2a2a')

    # ---- ground
    ctx.rectangle(-1400, GROUND, 3600, 500)
    ctx.set_source(lin_grad(0, GROUND, 0, GROUND + 300, [(0, '#8d7466'), (1, '#5e4a42')]))
    ctx.fill()
    rr = random.Random(5)
    for _ in range(90):
        ellipse(ctx, rr.uniform(-300, 1500), GROUND + rr.uniform(8, 200), rr.uniform(16, 44), rr.uniform(5, 11))
        setc(ctx, rr.choice(['#7a6458', '#a08878', '#6a554a']), 0.5)
        ctx.fill()
    setc(ctx, (0.2, 0.12, 0.1, 0.35))
    ctx.rectangle(BX0, GROUND, BX1 - BX0, 10)
    ctx.fill()
    # Whisker's cardboard
    x, y = W_SPOT
    poly(ctx, [(x - 170, y - 6), (x + 150, y - 10), (x + 190, y + 34), (x - 150, y + 40)])
    fill_stroke(ctx, '#c49a62', 4)
    # blue drum and the crate
    art_drum(ctx, DRUM_X, GROUND + 4, 0.9)
    if crate_glow > 0:
        ctx.set_source(rad_grad(475, 1700, 30, 330, [(0, (1, 0.9, 0.55, 0.6 * crate_glow)), (1, (1, 0.85, 0.5, 0))]))
        ellipse(ctx, 475, 1700, 330, 330)
        ctx.fill()
    art_crate(ctx, CRATE[0], GROUND + 4, CRATE[1] - CRATE[0], GROUND + 4 - CRATE[2], '#b98a5a')


def cinema_light(ctx, sun):
    """Warm evening wash over everything."""
    if sun > 0.45:
        ctx.save()
        ctx.identity_matrix()
        ctx.rectangle(0, 0, W, H)
        a = (sun - 0.45) / 0.55
        ctx.set_source(lin_grad(0, 0, W, H, [(0, (1, 0.62, 0.3, 0.2 * a)), (1, (0.5, 0.2, 0.4, 0.2 * a))]))
        ctx.fill()
        ctx.restore()


# ================================================================ the view from the tank
RIV = [(1000, 770, 8), (1030, 670, 20), (1080, 790, 44), (1150, 570, 84), (1240, 730, 150), (1340, 430, 250), (1520, 300, 360)]


def river_at(y):
    for (y0, x0, w0), (y1, x1, w1) in zip(RIV, RIV[1:]):
        if y0 <= y <= y1:
            k = smooth((y - y0) / (y1 - y0))
            return lerp(x0, x1, k), lerp(w0, w1, k)
    return (RIV[0][1], RIV[0][2]) if y < RIV[0][0] else (RIV[-1][1], RIV[-1][2])


_vr = random.Random(21)
VCITY = []
for _L in range(7):
    _by = 1012 + _L * 52 + _L * _L * 2
    _x = -60
    while _x < 1140:
        _w = _vr.uniform(26, 50) * (1 + _L * 0.42)
        _h = _vr.uniform(18, 60) * (1 + _L * 0.5)
        rx, rw = river_at(_by)
        if not (_x + _w > rx - rw / 2 - 8 and _x < rx + rw / 2 + 8):
            VCITY.append((_L, _x, _by, _w, _h, _vr.random(), _vr.randrange(10 ** 6)))
        _x += _w + _vr.uniform(-4, 10)


def vista(ctx, t):
    ctx.rectangle(-200, -200, 1500, 2400)
    ctx.set_source(lin_grad(0, 0, 0, 1010, [(0, '#3b2d5e'), (0.45, '#a5507a'), (0.75, '#f08a5e'), (1, '#ffd08a')]))
    ctx.fill()
    sx, sy = 800, 985
    ctx.set_source(rad_grad(sx, sy, 20, 800, [(0, (1, 0.95, 0.75, 0.95)), (0.12, (1, 0.8, 0.5, 0.6)), (1, (1, 0.6, 0.4, 0))]))
    ctx.paint()
    ellipse(ctx, sx, sy, 62, 62)
    setc(ctx, '#fff3cf')
    ctx.fill()
    for i, (cx, cy, r) in enumerate(((240, 420, 230), (760, 300, 280), (520, 640, 200), (980, 560, 170), (120, 760, 180))):
        xx = cx + t * 5
        for dx, dy, rr in ((0, 0, 1), (-0.7, 0.1, 0.6), (0.7, 0.12, 0.66)):
            ellipse(ctx, xx + dx * r, cy + dy * r * 0.3, r * rr, r * rr * 0.2)
            setc(ctx, ('#ffb48a', '#ff9a7a', '#ffd0a0')[i % 3], 0.5)
            ctx.fill()
    # far hills
    ctx.move_to(-200, 1010)
    for x in range(-200, 1300, 40):
        ctx.line_to(x, 985 - 22 * math.sin(x * 0.006) - 12 * math.sin(x * 0.017 + 1))
    ctx.line_to(1300, 1030)
    ctx.line_to(-200, 1030)
    ctx.close_path()
    setc(ctx, '#8a4e74')
    ctx.fill()
    # land
    ctx.rectangle(-200, 1000, 1500, 1200)
    ctx.set_source(lin_grad(0, 1000, 0, 1750, [(0, '#b5627a'), (0.3, '#8f4a62'), (1, '#4a2a40')]))
    ctx.fill()
    # river ribbon
    L, R = [], []
    y = 1000
    while y <= 1520:
        x, w = river_at(y)
        L.append((x - w / 2, y))
        R.append((x + w / 2, y))
        y += 10
    poly(ctx, L + R[::-1])
    river_path = ctx.copy_path()
    ctx.set_source(lin_grad(0, 1000, 0, 1500, [(0, '#fff6d8'), (0.25, '#ffe0b0'), (0.7, '#e8c6c8'), (1, '#b8a4c8')]))
    ctx.fill()
    rr = random.Random(3)
    for i in range(90):                       # glints
        y = rr.uniform(1004, 1500)
        x, w = river_at(y)
        ph = math.sin(t * 2.2 + i * 1.7)
        if ph > 0:
            ln = w * rr.uniform(0.08, 0.3)
            xx = x + rr.uniform(-0.4, 0.4) * w
            ctx.move_to(xx - ln / 2, y)
            ctx.line_to(xx + ln / 2, y)
            setc(ctx, '#ffffff', 0.85 * ph)
            ctx.set_line_width(1.5 + (y - 1000) / 120)
            ctx.stroke()
    # the bridge
    x, w = river_at(1042)
    setc(ctx, '#5a2f4e')
    ctx.set_line_width(5)
    ctx.move_to(x - w / 2 - 70, 1040)
    ctx.line_to(x + w / 2 + 70, 1040)
    ctx.stroke()
    ctx.set_line_width(2.5)
    for k in range(-3, 4):
        bx = x + k * 22
        ctx.move_to(bx, 1040)
        ctx.line_to(bx, 1052)
        ctx.move_to(bx - 11, 1040)
        ctx.curve_to(bx - 6, 1028, bx + 6, 1028, bx + 11, 1040)
    ctx.stroke()
    # the town, far to near (never drawn over the river)
    ctx.save()
    ctx.rectangle(-200, 900, 1500, 1200)
    ctx.append_path(river_path)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    ctx.clip()
    ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
    for Lr, x, by, w, h, r, sd in VCITY:
        k = Lr / 6
        col = mix(mix('#a85a78', '#f0a070', r * 0.5), '#3a2238', k * 0.75)
        ctx.rectangle(x, by - h, w, h + 90 + Lr * 30)
        setc(ctx, col)
        ctx.fill()
        ctx.rectangle(x, by - h, w * 0.3, h + 90 + Lr * 30)   # sunlit side facing the sun
        setc(ctx, '#ffc890', 0.28)
        ctx.fill()
        if r > 0.82:
            ctx.rectangle(x + w * 0.3, by - h - w * 0.3, w * 0.34, w * 0.3)
            setc(ctx, mix(col, '#000', 0.3))
            ctx.fill()
        elif r < 0.07:
            ellipse(ctx, x + w / 2, by - h, w * 0.36, w * 0.36)
            setc(ctx, mix(col, '#ffd0a0', 0.3))
            ctx.fill()
            ctx.rectangle(x + w / 2 - 1.5, by - h - w * 0.75, 3, w * 0.4)
            ctx.fill()
        q = random.Random(sd)
        n = int(w * h / 500)
        for _ in range(n):
            if q.random() < 0.6:
                tw = 0.65 + 0.35 * math.sin(t * 1.3 + q.uniform(0, 6))
                ctx.rectangle(x + q.uniform(3, max(4, w - 9)), by - h + q.uniform(5, max(6, h - 4)), 3 + Lr * 0.9, 4 + Lr * 1.1)
                setc(ctx, '#ffe29a', 0.8 * tw)
                ctx.fill()
    ctx.restore()
    # haze
    ctx.rectangle(-200, 980, 1500, 400)
    ctx.set_source(lin_grad(0, 980, 0, 1380, [(0, (1, 0.75, 0.55, 0.42)), (1, (1, 0.7, 0.5, 0))]))
    ctx.fill()
    # birds
    for i in range(7):
        bx = (i * 190 + t * (34 + i * 5)) % 1500 - 200
        by = 520 + i * 58 + math.sin(t * 0.7 + i) * 24
        fl = math.sin(t * 8 + i * 2) * (9 + i)
        setc(ctx, '#3a2238', 0.8)
        ctx.set_line_width(3 + i * 0.3)
        ctx.move_to(bx - 16 - i, by - fl)
        ctx.curve_to(bx - 6, by - 6, bx - 2, by, bx, by + 2)
        ctx.curve_to(bx + 2, by, bx + 6, by - 6, bx + 16 + i, by - fl)
        ctx.stroke()
    # the top of the rusty tank
    ellipse(ctx, 540, 1830, 900, 420)
    ctx.set_source(lin_grad(0, 1410, 0, 1800, [(0, '#c9713e'), (0.5, '#9a4e2c'), (1, '#6e3420')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()
    ellipse(ctx, 540, 1850, 860, 400)
    setc(ctx, '#e39a62', 0.5)
    ctx.set_line_width(5)
    ctx.stroke()
    rr = random.Random(8)
    for _ in range(30):
        ellipse(ctx, rr.uniform(60, 1020), rr.uniform(1480, 1900), rr.uniform(10, 40), rr.uniform(4, 12))
        setc(ctx, rr.choice(['#5e2c1a', '#d98a52', '#74381f']), 0.4)
        ctx.fill()
    ellipse(ctx, 800, 1600, 100, 28)
    fill_stroke(ctx, '#7a3c22', 4)


# ================================================================ a climbing, hopping actor
class Hopper:
    """keys: (t, (x, y), rest_pose[, hop_seconds[, style]]). rest_pose: sit | curl | stand | cling.
    style: hop (arc) | run (flat) | climb (scramble). frac=True: t is a fraction of the shot length."""

    def __init__(self, char, keys, frac=False, scale=CS, face=1, cling_rot=-75, **kw):
        self.char, self.frac, self.scale, self.face0, self.cling, self.kw = char, frac, scale, face, math.radians(cling_rot), kw
        self.keys = []
        for k in keys:
            t, p, pose = k[:3]
            self.keys.append((t, p, pose, k[3] if len(k) > 3 else 0.6, k[4] if len(k) > 4 else None))

    def state(self, tl, d):
        K = self.keys
        f = d if self.frac else 1
        a = 0
        for i, k in enumerate(K):
            if tl >= k[0] * f:
                a = i
        face = self.face0
        for i in range(1, a + 2):
            if i < len(K) and abs(K[i][1][0] - K[i - 1][1][0]) > 30:
                if i <= a or tl >= K[i][0] * f - K[i][3]:
                    face = 1 if K[i][1][0] > K[i - 1][1][0] else -1
        cur = K[a]
        if a + 1 < len(K):
            n = K[a + 1]
            t0 = n[0] * f - n[3]
            if tl >= t0 and n[3] > 0:
                k = min(max((tl - t0) / n[3], 0), 1)
                style = n[4] or ('climb' if cur[2] == 'cling' and n[2] == 'cling' else 'hop')
                (x0, y0), (x1, y1) = cur[1], n[1]
                dist = math.hypot(x1 - x0, y1 - y0)
                if style == 'hop':
                    kk = k
                    x, y = lerp(x0, x1, kk), lerp(y0, y1, kk) - math.sin(math.pi * k) * (40 + 0.22 * dist)
                    vy = (y1 - y0) / max(dist, 1) - math.cos(math.pi * k) * 0.6
                    rot = math.atan2(vy, 1) * 0.55
                elif style == 'run':
                    x, y, rot = lerp(x0, x1, k), lerp(y0, y1, k), 0
                else:
                    kk = smooth(k)
                    x, y, rot = lerp(x0, x1, kk), lerp(y0, y1, kk), 0
                ra = self.cling if cur[2] == 'cling' else None
                rb = self.cling if n[2] == 'cling' else None
                if ra is not None or rb is not None:
                    rot = lerp(ra if ra is not None else rot * face, rb if rb is not None else rot * face, smooth(k)) * (1 if True else 0)
                    return dict(pos=(x, y), moving=style, k=k, rot=rot, face=1 if (ra is not None or rb is not None) else face, pose=None)
                return dict(pos=(x, y), moving=style, k=k, rot=rot * face, face=face, pose=None)
        return dict(pos=cur[1], moving=None, k=0, rot=self.cling if cur[2] == 'cling' else 0,
                    face=1 if cur[2] == 'cling' else face, pose=cur[2])

    def pos(self, tl, d):
        return self.state(tl, d)['pos']

    def draw(self, ctx, tl, tg, d, ep):
        P = CAST[self.char]['pal']
        kw = {k: V(v, tl, d) for k, v in self.kw.items()}
        st = self.state(tl, d)
        x, y = st['pos']
        s = self.scale * CAST[self.char]['size']
        mouth = ep.mouth(self.char, tg)
        eye = kw.pop('eye', 1.0) * engine.blink(tg, 0.4)
        pose = st['pose']
        if pose == 'sit':
            cat_sit(ctx, P, x, y, s, tg, eye_open=eye, mouth=mouth, **engine._only(cat_sit, kw))
        elif pose == 'curl':
            cat_curl(ctx, P, x, y, s, tg, eye_open=eye, mouth=mouth, **engine._only(cat_curl, kw))
        else:
            mv = st['moving']
            if mv == 'hop':
                ph, run = 0.9 + st['k'] * 2.2, 1
            elif mv == 'run':
                ph, run = tg * 16, 1
            elif mv == 'climb':
                ph, run = tg * 15, 0.5
            else:
                ph, run = (math.sin(tg * 1.5) * 0.25 if pose == 'cling' else 0), 0
            ctx.save()
            ctx.translate(x, y)
            ctx.rotate(st['rot'])
            cat_walk(ctx, P, 0, 0, s, tg, phase=ph, run=run, face=st['face'], mouth=mouth, eye_open=eye,
                     **engine._only(cat_walk, {k: v for k, v in kw.items() if k in ('tail_up', 'head_down')}))
            ctx.restore()


def follow(h, z, oy=200, ox=0, win=0.45, xr=(380, 760)):
    """Camera that follows a Hopper, keeping it below the captions."""
    def f(tl, d):
        zz = V(z, tl, d)
        xs = ys = 0
        for k in range(-3, 4):
            px, py = h.pos(min(max(tl + k * win / 3, 0), d), d)
            xs += px
            ys += py
        x, y = xs / 7 + V(ox, tl, d), ys / 7 - V(oy, tl, d) / zz
        return (min(max(x, xr[0]), xr[1]), y, zz)
    return FnCam(f)


# ================================================================ hook the new sets into the engine (this episode only)
_orig_draw_set = engine.draw_set


def draw_set(ctx, ep, s, tl, tg):
    if s.set == 'cinema':
        kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
        sun = kw.get('sun', 0.0)
        cinema(ctx, tg, s.cam.at(tl, s.dur), sun=sun, crate_glow=kw.get('crate_glow', 0.0), birds=kw.get('birds', 1.0))
        for a in s.actors:
            a.draw(ctx, tl, tg, s.dur, ep)
        if kw.get('ant'):
            ant(ctx, W_SPOT[0] + 30 + tl * 10, GROUND + 62, 1.0, tg)
        cinema_light(ctx, sun)
    elif s.set == 'vista':
        vista(ctx, tg)
        for a in s.actors:
            a.draw(ctx, tl, tg, s.dur, ep)
    else:
        _orig_draw_set(ctx, ep, s, tl, tg)


engine.draw_set = draw_set


def ant(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    tug = math.sin(t * 9) * 1.5
    setc(ctx, '#1c1210')
    ctx.set_line_width(1.6)
    for k in range(3):
        a = math.sin(t * 14 + k * 2.1) * 4
        ctx.move_to(-4 + k * 5, -5)
        ctx.line_to(-8 + k * 6 + a, 2)
        ctx.move_to(-4 + k * 5, -6)
        ctx.line_to(-7 + k * 6 - a, -13)
    ctx.stroke()
    for ex, r in ((-9, 5.5), (0, 3.6), (7, 4.4)):
        ellipse(ctx, ex, -6, r, r * 0.8)
        ctx.fill()
    ctx.move_to(10, -8)
    ctx.line_to(17, -15)
    ctx.move_to(10, -7)
    ctx.line_to(18, -10)
    ctx.stroke()
    ctx.translate(34 + tug, -12)
    ctx.rotate(-0.25)
    ellipse(ctx, 0, 0, 22, 9)
    fill_stroke(ctx, '#fffaf0', 1.6)
    ctx.restore()


PROPS['ant'] = ant

# ================================================================ shots
CIN = dict(set='cinema')
WC, DRUM_T = W_SPOT, P_DRUM
whisk = lambda **k: Hopper('whisker', [(0, W_SPOT, 'sit')], **k)
on_drum = lambda pose='sit', **k: Hopper('tiger', [(0, P_DRUM, pose)], **k)
WG, TG = (600, 1800), (900, 1800)                         # side by side on the ground
g_w = lambda **k: Hopper('whisker', [(0, WG, 'sit')], **k)
g_t = lambda **k: Hopper('tiger', [(0, TG, 'sit')], **k)
cw = lambda k0=1.9, k1=2.2: close('whisker', WG, k0, k1, CS)
ct = lambda k0=1.9, k1=2.3: close('tiger', TG, k0, k1, CS)
g_two = lambda z0=1.8, z1=2.0: move((750, 1680, z0), (750, 1680, z1))
HOME6 = dict(puddle_on=False)

# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.2, **CIN, music='calm', cam=cuts((0, (640, -900, 0.8), (640, -1100, 0.9)), (3.4, (420, 1400, 1.4), (400, 1430, 1.6))),
        actors=[whisk(look=(-0.4, 0.2), eye=0.7), on_drum(look=(0.4, -1), eye=1.1, brows=-0.8, smile=-0.4)])
EP.shot('cold2', lines=['co2', 'co3'], pre=0.1, gap=0.7, post=0.4, **CIN, cam=close('tiger', P_DRUM, 1.9, 2.3, CS),
        actors=[on_drum(look=ease_look((0.4, -1), (0, 0.4), 3.6, 4.6), brows=ease(0.2, -0.8, 3.6, 4.6), smile=ease(0.9, -0.8, 3.6, 4.6), head_dy=ease(0, 8, 3.8, 4.8))])
EP.shot('cliffhanger', lines=['co4'], pre=0.3, post=0.9, set='vista', tod='sunset', sfx=[(0.3, 'sparkle')], cam=move((430, 1330, 1.35), (500, 1200, 1.15)),
        actors=[Hopper('tiger', [(0, (360, 1560), 'sit')], scale=1.7, look=(0.9, -0.35), smile=1, tail=0.2)])
intro_slot(EP, **HOME6)
EP.shot('title', dur=4.2, cam=move((540, 760, 1.02), (540, 940, 1.02)), music='intro', **HOME6, rays=0.3,
        props_back=[('pigeon', 130, 1505, 0.8)], actors=[Actor('whisker', 'curl', at=S['CARD'])])

# ---- something's wrong with me
EP.shot('tank', lines=['n1'], pre=0.4, post=0.3, **CIN, music='morning', fade=True, cam=move((720, 200, 0.95), (900, -1560, 1.05), 0.4, None))
EP.shot('today', lines=['t1'], pre=0.2, post=0.3, **CIN, cam=close('tiger', P_DRUM, 1.7, 2.0, CS), actors=[on_drum(look=(0.5, -1), smile=1.2, tilt=giggle(0.08, 6))])
EP.shot('breakfast', lines=['n2'], pre=0.3, post=0.5, **CIN, sfx=[(3.0, 'wahwah')], cam=move((400, 1430, 1.7), (400, 1470, 1.9)),
        actors=[Hopper('tiger', [(0, P_DRUM, 'sit'), (2.6, P_DRUM, 'curl', 0)], look=(0.5, 0), smile=0, brows=-0.3, eye=ease(1, 0.45, 2.6, 4), head_lift=0.15)])
EP.shot('wrong', lines=['t2'], pre=0.3, post=0.3, **CIN, music='sad', cam=ct(1.8, 2.2),
        actors=[g_w(look=TO_R), g_t(look=ease_look((-0.7, 0), (0, 0.8), 4.0, 5.0), eye=0.85, **SAD)])
EP.shot('tell_me', lines=['w1'], pre=0.2, post=0.2, **CIN, cam=g_two(), actors=[g_w(look=TO_R, eye=0.85, brows=-0.6, smile=0.5, tilt=0.08), g_t(look=TO_L, **SAD)])
EP.shot('so_big', lines=['t3'], pre=0.3, post=0.6, **CIN, cam=ct(1.9, 2.4), props_front=[tear('tiger', TG, CS, a=ease(0, 1, 5, 6))],
        actors=[g_w(look=TO_R), g_t(look=ease_look((-0.3, -1), (0, 0.7), 2.0, 3.2), eye=0.9, **SAD)])
EP.shot('station_wall', lines=['w2'], pre=0.2, post=0.3, **CIN, music='wise', cam=cw(1.9, 2.3),
        actors=[g_w(look=ease_look((0.7, 0), (-0.3, -0.6), 2.4, 3.4), eye=0.8, brows=-0.3, smile=ease(0.3, 0.8, 6, 8)), g_t(look=TO_L)])
EP.shot('terrified', lines=['t4', 'w3', 't5'], pre=0.1, gap=0.4, post=0.3, **CIN, cam=g_two(1.85, 2.1),
        actors=[g_w(look=TO_R, eye=0.85, smile=0.7, head_dx=ease(0, 14, 3, 5)), g_t(look=TO_L, brows=-0.6, smile=0.5, tilt=ease(0, -0.1, 5, 7))])
EP.shot('together', lines=['w4'], pre=0.2, post=0.2, **CIN, cam=cw(1.9, 2.1), actors=[g_w(look=ease_look((0.8, 0), (0.5, 1.0), 2.8, 3.4), eye=0.85, smile=1), g_t(look=TO_L)])

# ---- the ant and the crate
EP.shot('ant', lines=['n3'], pre=0.3, post=0.4, music='calm', **CIN, ant=lambda tl, d: 1, cam=cuts((0, (750, 1680, 1.9), (750, 1690, 1.95)), (2.2, (W_SPOT[0] + 40, 1740, 2.8), (W_SPOT[0] + 110, 1770, 3.6))),
        actors=[during(g_w(look=(0.5, 1.0), eye=0.8, smile=0.8), 0, 2.2), during(g_t(look=(-0.4, 1.0), eye=1, smile=0.3), 0, 2.2)])
EP.shot('her_feet', lines=['t6'], pre=0.2, post=0.4, **CIN, cam=ct(1.9, 2.2), actors=[g_w(look=(0.6, 0.9)), g_t(look=(-0.3, 1.0), eye=1, brows=-0.2, smile=0.3, tilt=0.1, head_dy=6)])
EP.shot('only_crate', lines=['t7', 'w5'], pre=0.3, gap=0.4, post=0.5, **CIN, crate_glow=lambda tl, d: smooth((tl - 4.0) / 1.0), cam=move((750, 1680, 1.9), (690, 1660, 1.6), 2.5, 5.0),
        actors=[g_w(look=ease_look((0.8, 0), (0.7, -0.1), 5, 6), eye=0.8, smile=0.9), g_t(look=ease_look((-0.2, -1), (-0.9, 0.1), 2.6, 3.6), eye=1, brows=-0.3, smile=ease(0, 0.9, 5, 7))])
HOP1 = Hopper('tiger', [(0, (660, 1800), 'sit'), (0.9, P_CRATE, 'sit', 0.7)], look=ease_look((0, 0), (0.6, -0.8), 3.2, 4.0), smile=1.2)
EP.shot('did_it', lines=['t8'], pre=1.2, post=0.3, **CIN, music='playful', sfx=[(1.0, 'tada')], cam=move((560, 1580, 1.7), (560, 1500, 1.6), 2.5, 5.0), actors=[HOP1])
HOP2 = Hopper('tiger', [(0, P_CRATE, 'sit'), (0.27, P_SILL, 'stand', 0.75), (0.56, P_AWN, 'stand', 0.75),
                        (0.86, P_LEDGE, 'stand', 0.8)], frac=True)

EP.shot('chain', lines=['n4'], pre=0.3, post=0.4, **CIN, sun=0.12, cam=follow(HOP2, 1.5, oy=230, win=0.9), actors=[HOP2])
LED = lambda **k: Hopper('tiger', [(0, P_LEDGE, 'sit')], **k)
EP.shot('looked_up', lines=['t9'], pre=0.3, post=0.5, **CIN, sun=0.2, music='tension', cam=cuts((0, (330, 610, 1.5), (330, 600, 1.6)), (1.4, (560, -700, 0.7), (760, -1300, 0.62)), (3.0, (330, 640, 2.0), (330, 635, 2.4)), by_hand=True),
        actors=[during(LED(look=ease_look((0.5, -1), (0, 0.4), 3, 4), eye=1, brows=-1, smile=-1.5, head_dx=shaky(1.5)), hide=(1.4, 3.0))])
EP.shot('proud', lines=['w6', 'w7'], pre=0.2, gap=0.7, post=0.5, **CIN, sun=0.2, cam=close('whisker', W_SPOT, 1.8, 2.2, CS),
        actors=[whisk(look=(-0.5, -1), eye=0.95, brows=-0.5, smile=0.6)])
EP.shot('okay', lines=['t10'], pre=0.3, post=0.5, **CIN, sun=0.2, music='calm', cam=close('tiger', P_LEDGE, 1.7, 2.1, CS),
        actors=[LED(look=ease_look((0.2, 1), (0.9, -0.2), 4.6, 5.4), eye=0.95, brows=ease(-0.9, -0.2, 2, 4), smile=ease(-0.9, 0.5, 2, 5))])
HOP3 = Hopper('tiger', [(0, P_LEDGE, 'sit'), (0.60, (PIPE_X, BRACKETS[0]), 'cling', 1.0),
                        (0.86, (PIPE_X, BRACKETS[1]), 'cling', 0.9)], frac=True,
              look=(0.6, 1), brows=lambda tl, d: -0.3 + 0.5 * smooth((tl - 4) / 1), eye=0.9,
              paw_raise=lambda tl, d: 0.8 * smooth((tl - 4.2) / 0.8))

EP.shot('bracket', lines=['n5'], pre=0.3, post=0.5, **CIN, sun=0.25, cam=follow(HOP3, 1.9, oy=240, win=1.0, xr=(300, 520)), actors=[HOP3])
PX = PIPE_X
HOP4 = Hopper('tiger', [(0, (PX, BRACKETS[1]), 'cling'), (0.07, (PX, BRACKETS[2]), 'cling', 0.5),
                        (0.14, (PX, BRACKETS[3]), 'cling', 0.5), (0.21, (PX, BRACKETS[4]), 'cling', 0.5),
                        (0.28, (PX, BRACKETS[5]), 'cling', 0.5), (0.35, (PX, BRACKETS[6]), 'cling', 0.5),
                        (0.44, (500, BLOCK[2]), 'stand', 0.7), (0.52, (600, BLOCK[2]), 'stand', 0.45, 'run'),
                        (0.61, (815, BALC[2]), 'stand', 0.7), (0.70, (TOWER[0], -1290), 'cling', 0.7),
                        (0.78, (TOWER[0], -1480), 'cling', 0.6), (0.86, (935, TOWER[2]), 'stand', 0.5),
                        (0.97, (TANK[0], -1640), 'cling', 0.8)], frac=True)

EP.shot('montage', lines=['n6'], pre=0.3, post=0.8, **CIN, sun=ease(0.3, 0.82), music='playful', cam=follow(HOP4, 1.45, oy=250, win=0.8, xr=(400, 800)), sfx=[(0.4, 'slide_up')], actors=[HOP4])
HOP5 = Hopper('tiger', [(0, (TANK[0], -1640), 'cling'), (1.2, (TANK[0], -1800), 'cling', 0.9),
                        (2.4, (980, TANK[3]), 'stand', 0.8), (3.6, P_TOP, 'sit', 0.5, 'run')],
              look=(-0.6, -0.1), smile=ease(0, 1, 3.8, 4.6), eye=1)

EP.shot('nothing', lines=['n7'], pre=0.9, post=0.9, **CIN, sun=0.9, music='reveal',
        cam=follow(HOP5, lambda tl, d: lerp(1.7, 1.3, smooth((tl - 2.5) / 3)), oy=230, win=1.0, xr=(700, 960)), actors=[HOP5])
T_V = lambda **k: Hopper('tiger', [(0, (380, 1560), 'sit')], scale=1.7, **k)
VIS = dict(set='vista', tod='sunset')
EP.shot('vista', lines=['t11'], pre=1.4, post=1.2, **VIS, fade=True, sfx=[(0.6, 'bell')], cam=move((480, 1240, 1.3), (540, 960, 1.0), 0, 6),
        actors=[T_V(look=(0.9, -0.35), smile=1, eye=1.1, brows=-0.3, tilt=-0.08)])
EP.shot('tiger_asks', lines=['t12'], pre=0.3, post=1.8, **VIS, cam=move((440, 1330, 1.15), (440, 1320, 1.4)),
        actors=[T_V(look=EYES, eye=1, brows=-0.4, smile=ease(0.2, 1.1, 4, 7), tilt=ease(0, 0.12, 1, 2.4))])

# ---- home
WD, TD = (330, 1790), (650, 1782)
EP.shot('home', lines=['t13', 'w8'], pre=0.9, gap=0.3, post=0.7, fade=True, card='Nearly dark', tod='dusk', glow=1, music='home', **HOME6, cam=move((520, 1620, 1.6), (490, 1630, 1.9)),
        actors=[Actor('whisker', 'sit', at=WD, look=TO_R, eye=0.8, smile=1.2, tilt=0.08),
                Actor('tiger', 'run', at=(1080, 1720), to=TD, move=(0, 1.3), then='sit', smile=1.3, look=(-0.8, 0), tilt=giggle(0.08, 5))])
M_AT = (600, 1800)
EP.shot('mithu', lines=['mi1'], pre=0.9, post=0.3, **CIN, fade=True, card='The next morning', music='morning', cam=close('mithu', M_AT, 1.5, 1.8, CS),
        actors=[Hopper('mithu', [(0, M_AT, 'sit')], look=(-0.5, -1), eye=1.1, brows=-0.4, smile=0.5, tilt=0.12), Hopper('tiger', [(0, (900, 1800), 'sit')], look=TO_L, smile=0.8)])
EP.shot('that_crate', lines=['t14'], pre=0.3, post=4.2, **CIN, crate_glow=lambda tl, d: smooth((tl - 3.6) / 1.0), cam=move((750, 1690, 1.8), (680, 1640, 1.45), 3.0, 7.0),
        actors=[Hopper('mithu', [(0, M_AT, 'sit'), (8.0, P_CRATE, 'sit', 0.7)], look=ease_look((0.7, -0.2), (-0.7, -0.2), 3.6, 4.4), smile=ease(0, 1.2, 5, 6)),
                Hopper('tiger', [(0, (900, 1800), 'sit')], look=ease_look((-0.7, 0.2), (-0.9, 0), 3, 4), eye=0.9, smile=1)])
story_end(EP, 't14')
EP.shot('end', lines=['w9'], pre=0.8, post=3.5, **CIN, crate_glow=1, music='wise', cam=move((640, 1500, 1.35), (640, 1420, 1.2)),
        actors=[Hopper('mithu', [(0, P_CRATE, 'sit')], look=(0.4, 0), smile=1), Hopper('whisker', [(0, (740, 1800), 'sit')], look=EYES, eye=0.8, smile=0.9)])

# time passes or the place changes here: dip to black instead of a hard cut
soften(EP, 'cliffhanger', 'wrong', 'did_it')

# the 2:59 download copy: no morning routine and no wobble on the ledge; the ant and the climb stay
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('today', 'breakfast', 'looked_up', 'proud', 'okay', 'tiger_asks'),
               hold={'that_crate': 2.5, 'end': 2.0})
