"""Episode 7: Who Can Say What Is Good? (disappointment). Remade 2026-12-22 like ep01/ep02: Whisker lets the sad night
be sad and tells about his own worst night. Voices: ElevenLabs. Wedding gate, padlock, tarp and garlands are local props."""
import math, random
from whisker.engine import *
from whisker.remake import *
from whisker.sets import PROPS, wall_pt
from whisker.art import setc, poly, ellipse, fill_stroke, lin_grad, rad_grad, LINE

S = SPOTS
EP = Episode(
    id='ep07', title="The Secret Behind the Locked Gate",
    nugget="Maybe... maybe... wait till morning!",
    nugget_sub='You can be sad for as long as you need. Maybe is like a little door.',
    source='Tao Te Ching, chapter 58', tod='dusk', rain=False, seed=7, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', "[warmly] Have you ever waited and waited for something lovely... and then it didn't happen? [softly] Then you know just how Tiger felt."),
    ('co2', 'tiger', '[desperate] Open! Please open! I waited a whole WEEK!'),
    ('co3', 'tiger', "[voice breaking] It's the worst night of my whole life."),
    ('co4', 'narrator', '[whispers] But that locked gate was hiding something. And nobody would find out until the morning.'),
    ('n1', 'narrator', '[warmly] All week long, the lane had been hung with marigolds and tiny lights. There was going to be a wedding. And after a wedding, there are always leftovers.'),
    ('t1', 'tiger', "[excited] I'm going to eat until I'm round! I'll bring you some too, Whisker. The softest bits!"),
    ('n2', 'narrator', '[softly] On the night of the wedding, Tiger was the very first one at the gate. [worried] And then... clang.'),
    ('n3', 'narrator', '[sad] Somebody had locked it. All night long, the smell of biryani came floating over the wall. But not one grain of rice.'),
    ('t2', 'tiger', "[sad] I waited a whole week. And I got nothing. [voice breaking] I couldn't even bring you the soft bits."),
    ('w1', 'whisker', "[softly] Come in under here, out of the rain. You're soaked."),
    ('t3', 'tiger', "[upset] It's the worst night ever. Say it is!"),
    ('w2', 'whisker', "[gently] It really does feel like it, doesn't it?"),
    ('t4', 'tiger', '[sniffs] Yes.'),
    ('w3', 'whisker', '[softly] Can I tell you about my worst night?'),
    ('t5', 'tiger', '[softly] You had one too?'),
    ('w4', 'whisker', '[softly] My first winter, I had a warm place behind a bakery. One night, they shut the door. [sad] I walked and walked in the cold. I cried the whole way.'),
    ('t6', 'tiger', '[worried] Where did you go?'),
    ('w5', 'whisker', "[warmly] I saw a little light. It was the old tea man, here in this alley. He gave me warm milk. [softly] And that's how I came to live here. That's how I found you."),
    ('t7', 'tiger', "[thoughtful] So if they hadn't shut the door... [softly] I wouldn't have you."),
    ('w6', 'whisker', "[softly] I didn't know that, that night. That night I was just cold and sad."),
    ('t8', 'tiger', "[yawns] I'm still sad about the biryani."),
    ('w7', 'whisker', '[chuckles] Of course you are. You can be sad about the biryani, and be warm, too. Come closer.'),
    ('n4', 'narrator', "[whispers] And Tiger fell asleep, listening to Whisker's heart, going bump, bump, bump."),
    ('m1', 'megh', "[breathless] Tiger! Oh, you're here! You're all right!"),
    ('m2', 'megh', "[worried] Bruno and Kaalu climbed into that kitchen last night. The cooks chased them right across town! Kaalu's limping, and Bruno's been sick all morning."),
    ('t9', 'tiger', '[shocked] But... I was going to go in there. [softly] I was first at the gate.'),
    ('m3', 'megh', "[relieved] I'm so glad it was locked."),
    ('t10', 'tiger', '[amazed] So my worst night... was looking after me?'),
    ('w8', 'whisker', "[softly] Maybe. [warmly] We never know the whole story, do we? I certainly don't."),
    ('t11', 'tiger', "[thoughtful] Maybe. [giggles] That's a nice word. It's like a little door."),
    ('t12', 'tiger', '[curious] Did something go wrong for you today? [gently] Was it a big sad, or a little sad?'),
    ('t13', 'tiger', "[warmly] Come on, Megh. Let's take Bruno some water. His tummy must hurt."),
    ('w9', 'whisker', "[touched] That's my Tiger."),
    ('t14', 'tiger', "[happy] And Whisker? Last night wasn't the worst night. [softly] It was the night you told me your story."),
    ('w10', 'whisker', "[warmly] If today went wrong, little one, you can be sad for as long as you need. [softly] The story isn't finished yet. And I'm right here."),
])


# ------------------------------------------------------------------ local props
def _swag(ctx, x0, y0, x1, y1, sag, r, t, n=None, lights=0.0, seed=0):
    """Marigold garland between two points, with optional fairy lights hanging just below."""
    L = math.hypot(x1 - x0, y1 - y0)
    n = n or max(6, int(L / (r * 1.7)))
    pts = []
    for i in range(n + 1):
        k = i / n
        sway = math.sin(t * 0.9 + seed + k * 3) * r * 0.25
        pts.append((x0 + (x1 - x0) * k + sway * math.sin(k * math.pi),
                    y0 + (y1 - y0) * k + sag * math.sin(k * math.pi)))
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    setc(ctx, '#5a6b2a')
    ctx.set_line_width(max(1.5, r * 0.3))
    ctx.stroke()
    for i, (px, py) in enumerate(pts):
        col = ('#f58a12', '#ffc21f', '#f9a51a')[i % 3]
        ellipse(ctx, px, py, r, r * 0.92)
        setc(ctx, col)
        ctx.fill_preserve()
        setc(ctx, '#b85a08', 0.8)
        ctx.set_line_width(max(1, r * 0.16))
        ctx.stroke()
        ellipse(ctx, px - r * 0.2, py - r * 0.25, r * 0.4, r * 0.35)
        setc(ctx, '#ffe27a', 0.7)
        ctx.fill()
    if lights > 0:
        for i, (px, py) in enumerate(pts):
            if i % 2:
                continue
            by = py + r * 2.4
            tw = 0.6 + 0.4 * math.sin(t * 2.6 + i * 1.7 + seed)
            ctx.set_source(rad_grad(px, by, 0, r * 4.5, [(0, (1, 0.93, 0.65, 0.75 * lights * tw)), (1, (1, 0.8, 0.4, 0))]))
            ellipse(ctx, px, by, r * 4.5, r * 4.5)
            ctx.fill()
            ellipse(ctx, px, by, r * 0.45, r * 0.55)
            setc(ctx, (1, 0.97, 0.82, 0.5 + 0.5 * lights))
            ctx.fill()


def garlands(ctx, x, y, s=1.0, t=0.0, lit=0.0, droop=0.0):
    """Marigold swags and fairy lights strung across the alley at three depths."""
    for j, (u, v) in enumerate(((0.16, 0.50), (0.42, 0.56), (0.70, 0.60))):
        a, b = wall_pt(-1, u, v), wall_pt(1, u, v)
        r = 17 * (1 - u * 0.72) * s
        mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 20 * (1 - u))
        sag = (70 + 60 * droop) * (1 - u * 0.6)
        _swag(ctx, a[0], a[1], mid[0], mid[1], sag, r, t, lights=lit, seed=j)
        _swag(ctx, mid[0], mid[1], b[0], b[1], sag, r, t, lights=lit, seed=j + 5)
        # tassel at the middle knot
        for k in range(4):
            ellipse(ctx, mid[0], mid[1] + r * (1.6 + k * 1.5), r * 0.8, r * 0.8)
            setc(ctx, ('#ffc21f', '#f58a12')[k % 2])
            ctx.fill()


def gate_scene(ctx, x, y, s=1.0, t=0.0, open=0.0, lock=1.0, smell=0.0, glow=1.0):
    """Full backdrop: the back wall and iron gate of the wedding hall at night. Paints over the alley."""
    rnd = random.Random(11)
    ctx.save()
    ctx.translate(x, 0)
    # night sky with warm party glow rising behind the wall
    ctx.rectangle(-400, 200, 1900, 2100)
    ctx.set_source(lin_grad(0, 300, 0, 1000, [(0, '#141d4a'), (0.6, '#3a3470'), (1, '#8a5a6a')]))
    ctx.fill()
    for i in range(40):
        sx, sy = rnd.uniform(-100, 1200), rnd.uniform(320, 760)
        setc(ctx, (1, 1, 0.9, 0.35 + 0.3 * math.sin(t * 1.5 + i)))
        ellipse(ctx, sx, sy, 2.2, 2.2)
        ctx.fill()
    ctx.set_source(rad_grad(540, 960, 40, 620, [(0, (1, 0.72, 0.35, 0.75 * glow)), (1, (1, 0.6, 0.3, 0))]))
    ctx.rectangle(-400, 200, 1900, 900)
    ctx.fill()
    # the hall behind the wall, windows blazing
    ctx.rectangle(190, 610, 700, 400)
    setc(ctx, '#6a4a5e')
    ctx.fill()
    poly(ctx, [(170, 610), (910, 610), (880, 575), (200, 575)])
    setc(ctx, '#553a4c')
    ctx.fill()
    for i in range(5):
        wx = 240 + i * 130
        ctx.rectangle(wx, 670, 80, 130)
        fl = 0.85 + 0.15 * math.sin(t * 3.1 + i * 2)
        setc(ctx, (1.0, 0.86 * fl, 0.5 * fl))
        ctx.fill()
        ctx.rectangle(wx, 670, 80, 130)
        setc(ctx, '#3a2a36')
        ctx.set_line_width(5)
        ctx.stroke()
        ctx.move_to(wx + 40, 670)
        ctx.line_to(wx + 40, 800)
        ctx.stroke()
        # guests passing behind the windows
        gx = wx + 40 + 30 * math.sin(t * 0.5 + i * 1.3)
        setc(ctx, (0.35, 0.18, 0.2, 0.55))
        ellipse(ctx, gx, 742, 13, 13)
        ctx.fill()
        ctx.rectangle(gx - 16, 755, 32, 45)
        ctx.fill()
    _swag(ctx, 190, 600, 540, 600, 34, 9, t, lights=1.0, seed=3)
    _swag(ctx, 540, 600, 890, 600, 34, 9, t, lights=1.0, seed=4)
    # boundary wall
    ctx.rectangle(-400, 960, 1900, 620)
    ctx.set_source(lin_grad(0, 960, 0, 1580, [(0, '#b0705a'), (1, '#8a5246')]))
    ctx.fill()
    setc(ctx, '#6e4038', 0.55)
    ctx.set_line_width(2.5)
    for r_ in range(15):
        yy = 990 + r_ * 40
        ctx.move_to(-400, yy)
        ctx.line_to(1500, yy)
        for c in range(-6, 22):
            xx = c * 78 + (39 if r_ % 2 else 0)
            ctx.move_to(xx, yy)
            ctx.line_to(xx, yy + 40)
    ctx.stroke()
    for _ in range(14):   # damp patches
        setc(ctx, '#5a3a3a', 0.18)
        ellipse(ctx, rnd.uniform(-100, 1200), rnd.uniform(1050, 1540), rnd.uniform(30, 90), rnd.uniform(20, 60))
        ctx.fill()
    ctx.rectangle(-400, 940, 1900, 34)
    fill_stroke(ctx, '#c9a08a', 3)
    # broken glass along the top
    for i in range(70):
        gx = -100 + i * 19 + rnd.uniform(-4, 4)
        if 318 < gx < 765:
            continue
        gh = rnd.uniform(16, 40)
        poly(ctx, [(gx - 7, 942), (gx + rnd.uniform(-5, 5), 942 - gh), (gx + 7, 942)])
        tw = 0.5 + 0.5 * math.sin(t * 2 + i * 0.9)
        setc(ctx, (0.7 + 0.3 * tw, 0.95, 0.85 + 0.15 * tw, 0.85))
        ctx.fill_preserve()
        setc(ctx, '#2f5a50', 0.8)
        ctx.set_line_width(1.5)
        ctx.stroke()
    # barred drain
    dx, dy = 880, 1580
    ctx.move_to(dx - 62, dy)
    ctx.line_to(dx - 62, dy - 50)
    ctx.curve_to(dx - 62, dy - 100, dx + 62, dy - 100, dx + 62, dy - 50)
    ctx.line_to(dx + 62, dy)
    ctx.close_path()
    setc(ctx, '#17121a')
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    for k in range(-2, 3):
        ctx.move_to(dx + k * 22, dy - 2)
        ctx.line_to(dx + k * 22, dy - 86 + abs(k) * 9)
    setc(ctx, '#8d8f96')
    ctx.set_line_width(6)
    ctx.stroke()
    # ground
    ctx.rectangle(-400, 1580, 1900, 700)
    ctx.set_source(lin_grad(0, 1580, 0, 2100, [(0, '#7a6660'), (1, '#4d3f44')]))
    ctx.fill()
    for _ in range(26):
        setc(ctx, '#3d3238', 0.25)
        ellipse(ctx, rnd.uniform(-100, 1200), rnd.uniform(1600, 2050), rnd.uniform(20, 70), rnd.uniform(5, 14))
        ctx.fill()
    # gate opening, pillars
    gx0, gx1, gy0, gy1 = 350, 730, 1010, 1580
    w = (gx1 - gx0) * 0.5 * open
    if open > 0.01:
        ctx.rectangle(gx0, gy0, w, gy1 - gy0)
        ctx.set_source(lin_grad(0, gy0, 0, gy1, [(0, '#ffd88a'), (1, '#ffb65c')]))
        ctx.fill()
        ctx.save()
        ctx.rectangle(gx0, gy0, w, gy1 - gy0)
        ctx.clip()
        mx = gx0 + 95                       # the man in the white uniform
        ctx.rectangle(mx - 52, 1200, 104, 250)
        fill_stroke(ctx, '#f6f3ec', 4)
        ctx.rectangle(mx - 46, 1440, 40, 140)
        fill_stroke(ctx, '#ecebe6', 4)
        ctx.rectangle(mx + 6, 1440, 40, 140)
        fill_stroke(ctx, '#ecebe6', 4)
        for b in range(4):
            ellipse(ctx, mx, 1240 + b * 45, 5, 5)
            setc(ctx, '#c8a24a')
            ctx.fill()
        ellipse(ctx, mx, 1150, 44, 50)
        fill_stroke(ctx, '#a8704a', 4)
        ctx.rectangle(mx - 46, 1080, 92, 44)
        fill_stroke(ctx, '#ffffff', 4)
        ctx.move_to(mx - 20, 1168)
        ctx.curve_to(mx - 8, 1160, mx + 8, 1160, mx + 20, 1168)
        setc(ctx, '#2a1a14')
        ctx.set_line_width(7)
        ctx.stroke()
        for k in (-1, 1):
            ctx.move_to(mx + k * 26, 1132)
            ctx.line_to(mx + k * 8, 1139)
        ctx.set_line_width(5)
        ctx.stroke()
        ctx.restore()
        poly(ctx, [(gx0, gy1), (gx0 + w, gy1), (gx0 + w + 160 * open, gy1 + 330), (gx0 - 190 * open, gy1 + 330)])
        ctx.set_source(lin_grad(0, gy1, 0, gy1 + 330, [(0, (1, 0.82, 0.45, 0.5)), (1, (1, 0.8, 0.4, 0))]))
        ctx.fill()
    # gate leaf (corrugated iron)
    ctx.rectangle(gx0 + w, gy0, gx1 - gx0 - w, gy1 - gy0)
    ctx.set_source(lin_grad(gx0, 0, gx1, 0, [(0, '#4f7a6c'), (0.5, '#5f8c7c'), (1, '#3f6558')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(6)
    ctx.stroke()
    nrib = 11
    for k in range(1, nrib):
        xx = gx0 + w + (gx1 - gx0 - w) * k / nrib
        ctx.move_to(xx, gy0 + 8)
        ctx.line_to(xx, gy1 - 8)
    setc(ctx, '#2f5247', 0.7)
    ctx.set_line_width(3)
    ctx.stroke()
    for yy in (gy0 + 60, 1295, gy1 - 60):
        ctx.rectangle(gx0 + w, yy - 13, gx1 - gx0 - w, 26)
        fill_stroke(ctx, '#3a5f53', 3)
    for _ in range(10):   # rust
        setc(ctx, '#9a5a2a', 0.35)
        ellipse(ctx, rnd.uniform(gx0 + w + 10, gx1 - 10), rnd.uniform(gy0 + 20, gy1 - 10), rnd.uniform(6, 22), rnd.uniform(5, 16))
        ctx.fill()
    for px in (gx0 - 46, gx1):
        ctx.rectangle(px, 930, 46, 650)
        fill_stroke(ctx, '#c79a84', 5)
        ctx.rectangle(px - 8, 906, 62, 30)
        fill_stroke(ctx, '#d9b29c', 4)
    # garlands and lights dressing the gate
    _swag(ctx, gx0 - 30, 915, 540, 925, 62, 13, t, lights=1.0, seed=1)
    _swag(ctx, 540, 925, gx1 + 30, 915, 62, 13, t, lights=1.0, seed=2)
    _swag(ctx, -150, 950, gx0 - 30, 915, 50, 11, t, lights=0.8, seed=6)
    _swag(ctx, gx1 + 30, 915, 1240, 950, 50, 11, t, lights=0.8, seed=8)
    # latch and padlock
    if lock > 0.01 and open < 0.02:
        lx, ly = gx0 + 34, 1295
        ctx.rectangle(gx0 - 12, ly - 9, 76, 18)
        fill_stroke(ctx, '#8d8f96', 3)
        ctx.set_line_width(9)
        ctx.arc(lx, ly + 16, 17, math.pi, 0)
        setc(ctx, '#d8dbe2', lock)
        ctx.stroke()
        ctx.rectangle(lx - 27, ly + 16, 54, 46)
        ctx.set_source(lin_grad(lx - 27, 0, lx + 27, 0, [(0, (0.86, 0.66, 0.2, lock)), (0.45, (1, 0.9, 0.5, lock)), (1, (0.7, 0.5, 0.12, lock))]))
        ctx.fill_preserve()
        setc(ctx, LINE, lock)
        ctx.set_line_width(3.5)
        ctx.stroke()
        ellipse(ctx, lx, ly + 34, 5, 5)
        setc(ctx, '#3a2a10', lock)
        ctx.fill()
        ctx.rectangle(lx - 2, ly + 34, 4, 14)
        ctx.fill()
        g = max(0.0, math.sin(t * 1.8)) ** 6 * lock      # cold glint
        if g > 0.02:
            cx_, cy_ = lx - 12, ly + 24
            for ang in (0, math.pi / 2):
                ctx.move_to(cx_ - math.cos(ang) * 34 * g, cy_ - math.sin(ang) * 34 * g)
                ctx.line_to(cx_ + math.cos(ang) * 34 * g, cy_ + math.sin(ang) * 34 * g)
            setc(ctx, (1, 1, 1, 0.95))
            ctx.set_line_width(4)
            ctx.stroke()
            ctx.set_source(rad_grad(cx_, cy_, 0, 46, [(0, (0.9, 0.95, 1, 0.8 * g)), (1, (0.9, 0.95, 1, 0))]))
            ellipse(ctx, cx_, cy_, 46, 46)
            ctx.fill()
    # the smell of biryani drifting over the wall
    if smell > 0.01:
        ctx.set_line_cap(1)
        for i in range(7):
            ph = (t * 0.11 + i / 7) % 1.0
            bx = 250 + i * 95 + 40 * math.sin(i * 2.1)
            a = math.sin(ph * math.pi) * 0.5 * smell
            ctx.move_to(bx, 930 - ph * 90)
            for k in range(1, 13):
                yy = 930 - ph * 90 + k * 34 * (0.5 + ph)
                ctx.line_to(bx + math.sin(k * 0.9 + t * 1.3 + i) * 26 - k * 5, yy)
            setc(ctx, (1, 0.93, 0.75, a * 0.8))
            ctx.set_line_width(9)
            ctx.stroke()
    ctx.restore()


def tarp(ctx, x, y, s=1.0, t=0.0):
    """Old blue tarp slung over Whisker's cardboard, dripping at its lowest corner."""
    A, B, C, D = (-30, 1215), (690, 1335), (735, 1432), (-40, 1400)
    for p, q in ((B, (1120, 1120)), (C, (1100, 1330))):
        ctx.move_to(*p)
        ctx.line_to(*q)
    setc(ctx, '#6a5a44')
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.move_to(*A)
    ctx.curve_to(220, 1290, 480, 1330, *B)
    ctx.line_to(*C)
    ctx.curve_to(520, 1480 + 4 * math.sin(t * 1.3), 240, 1470, *D)
    ctx.close_path()
    ctx.set_source(lin_grad(0, 1220, 0, 1480, [(0, '#5a8fc8'), (1, '#2f5f98')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    setc(ctx, '#86b4e0', 0.5)
    ctx.set_line_width(5)
    for k in range(1, 6):
        xx = k * 118
        ctx.move_to(xx, 1232 + k * 19)
        ctx.curve_to(xx + 10, 1330, xx + 6, 1400, xx + 14, 1466 - abs(k - 3) * 6)
    ctx.stroke()
    poly(ctx, [(380, 1340), (470, 1352), (462, 1420), (372, 1408)])     # patch
    fill_stroke(ctx, '#c8b48a', 3)
    for i, (dx, base) in enumerate(((735, 1432), (500, 1478), (250, 1470))):
        ph = (t * (0.85 + i * 0.13) + i * 0.37) % 1.0
        yy = base + ph * ph * 330
        setc(ctx, (0.8, 0.9, 1, 0.85 * (1 - ph * 0.5)))
        ctx.move_to(dx, yy)
        ctx.curve_to(dx - 6, yy + 12, dx + 6, yy + 12, dx, yy)
        ellipse(ctx, dx, yy + 8, 4.5, 7)
        ctx.fill()


def tea_hand(ctx, x, y, s=1.0, t=0.0):
    """The old tea-stall man's arm setting down a saucer of milk. (x, y) = saucer centre."""
    ctx.move_to(x + 330, y - 250)
    ctx.curve_to(x + 250, y - 200, x + 150, y - 110, x + 62, y - 34)
    ctx.line_to(x + 96, y + 6)
    ctx.curve_to(x + 190, y - 60, x + 290, y - 130, x + 380, y - 170)
    ctx.close_path()
    fill_stroke(ctx, '#8a5a3c', 4)                     # woollen shawl sleeve
    setc(ctx, '#b88a5a', 0.7)
    ctx.set_line_width(3)
    for k in range(5):
        ctx.move_to(x + 120 + k * 46, y - 86 - k * 28)
        ctx.line_to(x + 150 + k * 46, y - 44 - k * 30)
    ctx.stroke()
    ctx.move_to(x + 66, y - 36)                        # hand
    ctx.curve_to(x + 30, y - 30, x + 14, y - 14, x + 30, y - 2)
    ctx.curve_to(x + 50, y + 8, x + 80, y + 10, x + 96, y + 4)
    ctx.close_path()
    fill_stroke(ctx, '#b07850', 3.5)
    ellipse(ctx, x, y, 62, 17)                         # saucer
    fill_stroke(ctx, '#e9e4da', 3.5)
    ellipse(ctx, x, y - 2, 46, 11)
    setc(ctx, '#fffdf6')
    ctx.fill()
    for k in range(2):                                 # steam of warm milk
        ph = (t * 0.4 + k * 0.5) % 1
        ctx.move_to(x - 14 + k * 26, y - 14 - ph * 40)
        ctx.curve_to(x - 26 + k * 26, y - 40 - ph * 40, x - 2 + k * 26, y - 60 - ph * 40, x - 14 + k * 26, y - 86 - ph * 40)
        setc(ctx, (1, 1, 1, 0.5 * math.sin(ph * math.pi)))
        ctx.set_line_width(5)
        ctx.stroke()


def fog(ctx, x, y, s=1.0, t=0.0, a=0.3):
    for k in range(5):
        fx = 300 + k * 190 + 60 * math.sin(t * 0.15 + k * 2)
        fy = 1050 + k * 120
        ctx.set_source(rad_grad(fx, fy, 0, 420, [(0, (1, 0.97, 0.9, a)), (1, (1, 0.97, 0.9, 0))]))
        ellipse(ctx, fx, fy, 420, 240)
        ctx.fill()


def queasy(ctx, x, y, s=1.0, t=0.0):
    """Little dizzy swirls over a sick cat's head."""
    for k in range(3):
        a = t * 2.2 + k * 2.1
        cx_, cy_ = x + math.cos(a) * 26 * s, y + math.sin(a) * 9 * s
        ctx.new_sub_path()
        ctx.arc(cx_, cy_, 7 * s, a, a + 4.6)
        setc(ctx, '#bfe08a')
        ctx.set_line_width(3 * s)
        ctx.stroke()


PROPS.update(garlands=garlands, gate_scene=gate_scene, tarp=tarp, tea_hand=tea_hand, fog=fog, queasy=queasy)

# ------------------------------------------------------------------ staging
NOPUD = dict(puddle_on=False)
GARL_DAY = ('garlands', 0, 0, 1.0, dict(lit=0.25))
GARL_MORN = ('garlands', 0, 0, 1.0, dict(lit=0.0, droop=0.5))
GARL_NIGHT = ('garlands', 0, 0, 1.0, dict(lit=1.0))
W_AT = (330, 1790)
T_BY_W = (640, 1780)
T_SLEEP = (585, 1800)
W_CARD = lambda **k: Actor('whisker', 'sit', at=W_AT, **k)
GX = 320   # the gate scene is painted shifted right, clear of the foreground drum
GATE_T = (500 + GX, 1690)
DRAIN_T = (800 + GX, 1680)
NIGHT = dict(tod='night', rain=False)
SEPIA = (1.12, 0.98, 0.78)


def gate(**k):
    return [('gate_scene', GX, 0, 1.0, k)]


def slam_cam(tl, d):
    k = max(0.0, 1 - abs(tl - 0.75) / 0.5) if tl > 0.7 else 0.0
    return (540 + GX + math.sin(tl * 70) * 14 * k, 1330 + math.cos(tl * 57) * 12 * k, 1.5 + 0.06 * k)

W_AT, T_BY_W = (330, 1790), (650, 1782)
T_B = lambda **k: Actor('tiger', 'sit', at=T_BY_W, **k)
T_G = lambda **k: Actor('tiger', 'sit', at=GATE_T, **k)
two = lambda z0=1.8, z1=2.0: move((490, 1630, z0), (490, 1625, z1))
cw = lambda k0=1.9, k1=2.3: close('whisker', W_AT, k0, k1)
ct = lambda k0=1.9, k1=2.3: close('tiger', T_BY_W, k0, k1)
NA = dict(tod='night', rain=True, puddle_on=False, glow=0.5, props_back=[GARL_NIGHT])
TARP = ('tarp', 0, 0, 1.0)
WET = dict(props_front=[TARP], **NA)
MORN = dict(tod='morning', rain=False, puddle_on=False, rays=0.4, props_back=[GARL_MORN])

# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.2, **NIGHT, music='calm', cam=move((540 + GX, 1250, 1.25), (540 + GX, 1400, 1.7)), props_back=gate(), actors=[T_G(look=(0, -0.9), **SAD)])
EP.shot('cold2', lines=['co2', 'co3'], pre=0.1, gap=0.4, post=0.4, **NIGHT, cam=close('tiger', GATE_T, 1.8, 2.3), props_back=gate(), props_front=[tear('tiger', GATE_T, a=ease(0, 1, 3.6, 4.6))],
        actors=[T_G(look=ease_look((0.1, -1), (0, 0.6), 3.2, 4.0), paw_raise=lambda tl, d: 0.8 * abs(math.sin(tl * 6)) if tl < 3 else 0, **SAD)])
EP.shot('cliffhanger', lines=['co4'], pre=0.3, post=0.9, **NIGHT, sfx=[(0.3, 'bell')], cam=move((420 + GX, 1330, 2.6), (392 + GX, 1325, 4.2)), props_back=gate())
intro_slot(EP, **NOPUD)
EP.shot('title', dur=4.2, cam=move((540, 700, 1.02), (540, 930, 1.02)), music='intro', **NOPUD, rays=0.3, props_back=[GARL_DAY], actors=[Actor('whisker', 'curl', at=S['CARD'])])

# ---- the wedding
EP.shot('wedding', lines=['n1'], pre=0.3, post=0.3, music='playful', **NOPUD, rays=0.3, fade=True, cam=cuts((0, (540, 760, 1.1), (540, 900, 1.2)), (6.2, (490, 1560, 1.5), (490, 1600, 1.6))), props_back=[GARL_DAY],
        actors=[W_CARD(look=(0.7, 0), eye=0.8, smile=0.6), T_B(look=(0, -0.9), smile=1.2, tilt=giggle(0.1, 3))])
EP.shot('round', lines=['t1'], pre=0.2, post=0.4, **NOPUD, cam=two(), props_back=[GARL_DAY],
        actors=[W_CARD(look=TO_R, eye=0.8, smile=1), T_B(look=ease_look((0.2, -0.6), (-0.8, 0), 2.6, 3.2), smile=1.3, tilt=giggle(0.08, 5), paw_raise=lambda tl, d: 0.5 + 0.4 * math.sin(tl * 6))])


def slam_cam(tl, d):
    k = max(0.0, 1 - abs(tl - 0.75) / 0.5) if tl > 0.7 else 0.0
    return (540 + GX + math.sin(tl * 70) * 14 * k, 1330 + math.cos(tl * 57) * 12 * k, 1.5 + 0.06 * k)

SLAM = 6.2
EP.shot('first_at_gate', lines=['n2'], pre=0.5, post=1.2, music='calm', fade=True, **NIGHT, sfx=[(SLAM, 'bell')],
        cam=FnCam(lambda tl, d: (540 + GX, lerp(1250, 1400, smooth(tl / 4)), 1.45) if tl < SLAM - 0.7 else slam_cam(tl - SLAM + 0.75, d)),
        props_back=gate(open=ease(1.0, 0.0, SLAM - 0.3, SLAM), lock=ease(0, 1, SLAM + 0.2, SLAM + 0.5)),
        actors=[Actor('tiger', 'run', at=(120 + GX, 1740), to=GATE_T, move=(0.3, 1.8), then='sit', look=(0, -0.9), smile=ease(1.2, -1.2, SLAM - 0.2, SLAM + 0.3), brows=ease(0, -1, SLAM - 0.1, SLAM + 0.3))])
EP.shot('locked', lines=['n3'], pre=0.3, post=0.6, music='sad', **NIGHT, cam=cuts((0, (420 + GX, 1330, 3.3), (392 + GX, 1325, 4.0)), (2.4, (540 + GX, 1420, 1.8), (540 + GX, 1360, 1.5))),
        props_back=gate(smell=ease(0.3, 1.0), glow=ease(1.0, 0.6)), actors=[T_G(look=(0, -0.8), eye=0.85, head_dy=ease(-4, 12), tail=-0.3, **SAD)])

# ---- under the tarp
EP.shot('soaked', lines=['t2'], pre=0.8, post=0.3, fade=True, **NA, cam=ct(1.8, 2.2), props_front=[TARP, tear('tiger', T_BY_W, a=ease(0, 1, 5, 6))], actors=[W_CARD(look=TO_R), T_B(look=ease_look((0, 0.7), (-0.8, 0.1), 3.4, 4.2), eye=0.85, fur_spiky=0.4, **SAD)])
EP.shot('come_in', lines=['w1', 't3'], pre=0.2, gap=0.3, post=0.2, **WET, cam=two(), actors=[W_CARD(look=TO_R, eye=0.9, brows=-0.7, smile=0.3, head_dx=ease(0, 12, 0.5, 2)), T_B(look=TO_L, fur_spiky=0.3, brows=ease(-0.9, 1.1, 3, 3.6), smile=-1.6)])
EP.shot('feels_like_it', lines=['w2', 't4'], pre=0.2, gap=0.5, post=0.5, **WET, cam=cw(), actors=[W_CARD(look=TO_R, eye=0.8, brows=-0.7, smile=0.2, tilt=0.08), T_B(look=TO_L)])
EP.shot('one_too', lines=['w3', 't5'], pre=0.3, gap=0.4, post=0.3, music='wise', **WET, cam=two(1.85, 2.05), actors=[W_CARD(look=TO_R, eye=0.8, smile=0.5), T_B(look=TO_L, eye=1.05, brows=-0.7, smile=ease(-1, 0, 2, 4))])
EP.shot('bakery', lines=['w4'], pre=0.3, post=0.3, **NA, cam=cw(1.9, 2.4), props_front=[TARP, tear('whisker', W_AT, a=ease(0, 1, 8.5, 9.5))],
        actors=[W_CARD(look=ease_look((0.7, 0), (-0.3, 0.5), 1.5, 2.8), eye=0.8, brows=ease(-0.4, -1, 4, 6), smile=ease(0.3, -1, 4, 6)), T_B(look=TO_L)])
EP.shot('winter', lines=['t6', 'w5'], pre=0.4, gap=0.4, post=0.6, fade=True, tod='morning', rain=False, puddle_on=False, tint=SEPIA, music='reveal', card='Long ago', cam=move((760, 1280, 2.0), (780, 1320, 2.5)),
        props_back=[('tea_hand', 800, ease(1330, 1418, 4.0, 7.0), 1.0)], props_front=[('fog', 0, 0, 1.0, dict(a=0.16))],
        actors=[Actor('whisker', 'sit', at=(700, 1425), scale=0.44, talk=False, look=ease_look((0.8, -0.5), (0.8, 0.5), 4, 7), eye=0.95, brows=-0.7, smile=ease(-0.8, 1, 6, 8.5), tail=-0.4)])
EP.shot('wouldnt_have', lines=['t7'], pre=0.4, post=0.5, fade=True, **WET, cam=ct(1.9, 2.3), actors=[W_CARD(look=TO_R), T_B(look=ease_look((0.2, -0.3), (-0.8, 0), 2.6, 3.4), eye=1, brows=-0.7, smile=ease(-0.5, 0.7, 3, 5))])
EP.shot('cold_and_sad', lines=['w6', 't8'], pre=0.3, gap=0.4, post=0.2, **WET, cam=two(), actors=[W_CARD(look=TO_R, eye=0.8, brows=-0.5, smile=0.3), T_B(look=TO_L, eye=ease(1, 0.5, 5.5, 7), brows=-0.6, smile=-0.4)])
EP.shot('warm_too', lines=['w7'], pre=0.2, post=0.4, music='home', **WET, cam=cw(1.9, 2.2), actors=[W_CARD(look=TO_R, eye=0.8, smile=1.1, tilt=0.1), T_B(look=TO_L)])
EP.shot('asleep', lines=['n4'], pre=0.6, post=1.0, fade=True, **WET, cam=move((450, 1660, 2.1), (450, 1620, 1.8)), actors=[Actor('whisker', 'curl', at=(360, 1790), eye=0.0, smile=0.8), Actor('tiger', 'curl', at=(560, 1806), eye=0.0, smile=0.8)])

# ---- the morning after
MEGH_AT, T_MORN = (832, 1755), (620, 1790)
W_M = lambda **k: W_CARD(**k)
T_M = lambda **k: Actor('tiger', 'sit', at=T_MORN, **k)
MG = lambda **k: Actor('megh', 'sit', at=MEGH_AT, **k)
EP.shot('megh', lines=['m1'], pre=1.5, post=0.3, card='The next morning', fade=True, music='morning', **MORN, cam=move((580, 1530, 1.45), (590, 1540, 1.55)),
        actors=[W_M(look=TO_R, eye=0.8), T_M(look=TO_R, eye=1), Actor('megh', 'run', at=(1200, 1740), to=MEGH_AT, move=(0.2, 1.4), then='sit', face=-1, look=(-0.7, 0), brows=-0.7)])
EP.shot('chased', lines=['m2'], pre=0.2, post=0.4, **{**MORN, 'props_back': []}, cam=move((620, 1010, 2.4), (600, 1030, 2.8)), props_front=[('queasy', 512, 1010, 1.0)],
        actors=[Actor('bruno', 'curl', at=(560, 1108), eye=0.35, head_lift=0.0, **{'smile': -1}), Actor('kaalu', 'walk', at=(790, 1132), to=(690, 1128), move=(0.5, 7.5), then='sit', face=-1, look=(-0.5, 0.5), head_down=0.6, tail_up=0.1, eye=0.7)])
EP.shot('first_at', lines=['t9'], pre=0.3, post=0.3, **MORN, cam=close('tiger', T_MORN, 1.8, 2.2), actors=[T_M(look=ease_look((0.8, 0), (0, 0.5), 2.4, 3.2), eye=1.15, brows=-0.9, smile=-0.8)])
EP.shot('glad_locked', lines=['m3', 't10'], pre=0.2, gap=0.5, post=0.5, music='reveal', **MORN, cam=move((720, 1620, 1.8), (720, 1615, 2.0)), actors=[MG(look=(-0.8, 0), eye=0.9, brows=-0.5, smile=1), T_M(look=ease_look((0.8, 0), (-0.2, -0.4), 2.4, 3.2), eye=1.1, brows=-0.5, smile=ease(-0.5, 0.6, 4, 6))])
EP.shot('maybe', lines=['w8'], pre=0.3, post=0.4, music='wise', **MORN, cam=cw(1.9, 2.2), actors=[W_M(look=TO_R, eye=0.8, smile=0.9, tilt=0.08)])
EP.shot('little_door', lines=['t11'], pre=0.2, post=0.3, **MORN, cam=close('tiger', T_MORN, 1.8, 2.1), actors=[T_M(look=ease_look((-0.5, -0.5), (-0.7, 0), 1.4, 2.2), smile=1.2, tilt=giggle(0.05))])
EP.shot('tiger_asks', lines=['t12'], pre=0.2, post=2.0, **MORN, cam=close('tiger', T_MORN, 1.9, 2.4), actors=[T_M(look=EYES, eye=1, brows=-0.7, smile=0.3, tilt=ease(0, 0.14, 1.5, 3))])
EP.shot('bruno_water', lines=['t13', 'w9'], pre=0.3, gap=0.5, post=0.4, music='home', **MORN, cam=move((580, 1540, 1.5), (570, 1545, 1.6)),
        actors=[W_M(look=TO_R, eye=0.8, smile=1.2), T_M(look=TO_R, smile=0.8), MG(look=(-0.8, 0), smile=1)])
EP.shot('your_story', lines=['t14'], pre=0.3, post=4.2, **MORN, cam=move((480, 1625, 1.9), (490, 1560, 1.5), 4.5, 9),
        actors=[W_M(look=TO_R, eye=ease(0.85, 0.6, 5, 7), brows=-0.3, smile=1.2, tilt=ease(0, 0.1, 5, 7)), T_M(look=TO_L, smile=1.1, tilt=ease(0, -0.12, 5, 7))])
story_end(EP, 't14')
EP.shot('end', lines=['w10'], pre=0.8, post=3.5, tod='sunset', rain=False, puddle_on=False, rays=0.4, music='wise', cam=move((520, 1440, 1.25), (520, 1440, 1.35)), props_back=[GARL_MORN],
        actors=[W_M(look=EYES, eye=0.8, smile=0.8), Actor('tiger', 'curl', at=(620, 1795), eye=0.0, smile=0.8)])

# time passes or the place changes here: dip to black instead of a hard cut
soften(EP, 'cliffhanger', 'chased', 'first_at')

# the 2:59 download copy: everything but the talk to the children and the little door
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('little_door', 'tiger_asks'),
               hold={'your_story': 2.5, 'end': 2.0})
