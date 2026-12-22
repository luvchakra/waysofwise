"""Episode 20: Tiger's Tail Goes Up, Up, Up! (was: The Sea Lies Lowest) (humility). Remade 2026-12-22 like season 1: Tiger knows best and loses his friends,
Whisker once told a duck how to swim, and Mithu gets to be the teacher. Voices: ElevenLabs (tts='eleven').
Episode-specific sets and props live in this file: the old stepwell (drawn in simple 3D), the tailor's door,
back-view and rear-view cats, and `catp` (any cat as a prop, so it can jump, fall over or change pose mid-shot).
The two extra sets are hooked in by wrapping engine.draw_set here, so shared framework code is untouched."""
import math, random
import cairo
import whisker.engine as _eng
from whisker.engine import *
from whisker.remake import *
from whisker.art import _tail

S = SPOTS
EP = Episode(
    id='ep20', title="Tiger's Tail Goes Up, Up, Up!",
    nugget='Where do all the raindrops go? Down, down, down!',
    source='Tao Te Ching, chapter 66', tod='morning', rain=False, seed=20, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[playful] Do you know somebody who always, ALWAYS knows better? Well, this week, it was Tiger.'),
    ('co2', 'tiger', "[bossy] Mithu, you're jumping all wrong! Megh, you're SITTING all wrong!"),
    ('co3', 'narrator', '[softly] And then, one morning, Tiger came to tell everybody something new. [whispers] And there was nobody there.'),
    ('n1', 'narrator', '[warmly] It began on the day that Tiger stood up to Sheru, the big dog. Everybody was so proud of him. And his tail went up, up, up. [playful] And it stayed up.'),
    ('t1', 'tiger', "[proudly] Bruno! You'd never be scared of dogs, if you were just more like ME."),
    ('n2', 'narrator', '[amused] And whenever Tiger came by, his friends all remembered that they had to be somewhere else.'),
    ('t2', 'tiger', '[sad] Nobody wants to play with me, Whisker. [confused] And I know SO much now.'),
    ('w1', 'whisker', '[gently] You do know a lot. [curious] What does Mithu know?'),
    ('t3', 'tiger', "[puzzled] Mithu? [quietly] I don't know. I never asked."),
    ('w2', 'whisker', '[warmly] Come with me tomorrow. I want to show you my favourite place.'),
    ('n3', 'narrator', '[in wonder] And when the sun was only just awake, they came to the old stepwell. Its stairs went down, and down, and down. And at the very bottom, there was deep, green water.'),
    ('t4', 'tiger', '[in awe] Where does it all come from?'),
    ('w3', 'whisker', '[softly] Watch the little channels.'),
    ('n4', 'narrator', '[softly] And there it came. It came from every roof, and every road, and every gutter. And it all ran down, and down, to the well.'),
    ('t5', 'tiger', '[curious] But why does it all come here?'),
    ('w4', 'whisker', "[softly] Because it's the lowest place. It doesn't shout. It just makes room."),
    ('w5', 'whisker', '[thoughtful] I used to know better than everybody, too. [amused] Once, I told a duck how to swim.'),
    ('t6', 'tiger', '[laughs] You told a DUCK?'),
    ('w6', 'whisker', '[chuckles] She pushed me in.'),
    ('t7', 'tiger', "[quietly] I've been telling everybody how to swim. Haven't I?"),
    ('w7', 'whisker', '[kindly] Only a little bit.'),
    ('n5', 'narrator', '[softly] And on the way home, there was Mithu. And Tiger sat down, right beside her.'),
    ('t8', 'tiger', "[shyly] Mithu? How do you get under the tailor's door? I can never do it."),
    ('m1', 'mithu', '[amazed] You want ME to show YOU?'),
    ('t9', 'tiger', '[softly] Yes, please.'),
    ('n6', 'narrator', '[playful] So Mithu showed him. You make your ears flat. And then you wriggle, and wriggle, and wriggle!'),
    ('n7', 'narrator', '[playful] And Tiger wriggled, and he wriggled... [laughs] and he got stuck!'),
    ('n8', 'narrator', '[laughs] Mithu laughed so much that she fell over. And Tiger laughed too, with his bottom sticking out.'),
    ('m2', 'mithu', "[curious] Tiger? Will you show me how you climb so high? You're really good at it."),
    ('t10', 'tiger', '[happily] Only if you show me the wriggle again.'),
    ('t11', 'tiger', "[curious] Is there somebody smaller than you? [softly] What do they know, that you don't?"),
    ('w8', 'whisker', '[warmly] You could ask them. I ask Tiger things all the time.'),
    ('t12', 'tiger', "[sleepy] Whisker? I learned something today. [yawns] I'm too big for that door."),
    ('w9', 'whisker', "[warmly] You don't have to be the tallest, little one. [softly] Just leave some room for everybody else."),
])


# ================================================================== cats as props
def cat_back(ctx, P, x, y, s, t=0.0, turn=0.0):
    """Sitting cat seen from behind. (x, y) = ground centre. turn tilts the head a little."""
    sw = math.sin(t * 1.4 + x) * 14 * s
    _tail(ctx, P, [(x + 40 * s, y - 16 * s), (x + 120 * s, y + 6 * s), (x + 165 * s, y - 16 * s + sw),
                   (x + 150 * s, y - 62 * s + sw)], 24 * s, s)
    br = 1 + 0.012 * math.sin(t * 2.1 + x)
    hs = P['head']
    hx, hy = x + turn * 10 * s, y - 232 * s
    shapes = [(x, y - 72 * s, 78 * s, 76 * s * br), (x, y - 150 * s, 54 * s, 66 * s * br)]

    def ears(fill):
        for k in (-1, 1):
            poly(ctx, [(hx + k * 60 * s * hs, hy - 18 * s * hs), (hx + k * 50 * s * hs, hy - 82 * s * hs),
                       (hx + k * 14 * s * hs, hy - 46 * s * hs)])
            if fill:
                setc(ctx, P['body'])
                ctx.fill()
            else:
                setc(ctx, P['line'])
                ctx.set_line_width(8 * s)
                ctx.set_line_join(cairo.LINE_JOIN_ROUND)
                ctx.stroke()
    for ex, ey, rx, ry in shapes + [(hx, hy, 66 * s * hs, 56 * s * hs)]:
        ellipse(ctx, ex, ey, rx, ry)
        setc(ctx, P['line'])
        ctx.set_line_width(8 * s)
        ctx.stroke()
    ears(False)
    for ex, ey, rx, ry in shapes:
        ellipse(ctx, ex, ey, rx, ry)
        setc(ctx, P['body'])
        ctx.fill()
    ctx.save()
    ellipse(ctx, x, y - 72 * s, 78 * s, 76 * s * br)
    ctx.clip()
    setc(ctx, P['shade'], 0.8)
    ellipse(ctx, x, y - 6 * s, 90 * s, 34 * s)
    ctx.fill()
    ctx.restore()
    if P.get('stripe'):
        setc(ctx, P['stripe'])
        ctx.set_line_width(9 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(4):
            yy = y - (60 + k * 34) * s
            w = (58 - k * 9) * s
            ctx.move_to(x - w, yy)
            ctx.curve_to(x - w * 0.4, yy + 12 * s, x + w * 0.4, yy + 12 * s, x + w, yy)
            ctx.stroke()
    ears(True)
    ellipse(ctx, hx, hy, 66 * s * hs, 56 * s * hs)
    setc(ctx, P['body'])
    ctx.fill()
    if P.get('stripe'):
        setc(ctx, P['stripe'])
        ctx.set_line_width(8 * s)
        for k in (-1, 0, 1):
            ctx.move_to(hx + k * 20 * s, hy - 48 * s * hs)
            ctx.line_to(hx + k * 16 * s, hy - 14 * s * hs)
            ctx.stroke()
    # a hint of cheek fur
    setc(ctx, P['light'], 0.7)
    for k in (-1, 1):
        ellipse(ctx, hx + k * 50 * s * hs, hy + 16 * s * hs, 12 * s, 9 * s)
        ctx.fill()


def cat_rear(ctx, P, x, y, s, t=0.0, wiggle=0.0, paddle=0.0, tail_on=True, bent=False, body_on=True):
    """Cat crawling away from us, low to the ground: rump, hind feet, tail. (x, y) = ground under the rump."""
    ctx.save()
    ctx.translate(x + math.sin(t * 13) * 7 * wiggle * s, y)
    ctx.scale(s, s)
    if body_on:
        setc(ctx, (0, 0, 0, 0.25))
        ellipse(ctx, 0, 2, 100, 14)
        ctx.fill()
        for k in (-1, 1):
            fx = k * 62 + math.sin(t * 9 + k) * 14 * paddle
            fy = -10 - abs(math.sin(t * 9 + k * 1.3)) * 12 * paddle
            ellipse(ctx, fx, fy, 30, 15)
            fill_stroke(ctx, P['white'] if P.get('white_paws') else P['light'], 4, P['line'])
            setc(ctx, '#e8a0a0')
            ellipse(ctx, fx, fy + 2, 10, 6)
            ctx.fill()
        ellipse(ctx, 0, -62, 84, 62)
        path = ctx.copy_path()
        setc(ctx, P['body'])
        ctx.fill()
        ctx.save()
        ctx.append_path(path)
        ctx.clip()
        setc(ctx, P['shade'], 0.7)
        ellipse(ctx, 0, -8, 90, 26)
        ctx.fill()
        if P.get('stripe'):
            setc(ctx, P['stripe'])
            ctx.set_line_width(10)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for k in range(3):
                w = 66 - k * 14
                yy = -50 - k * 26
                ctx.move_to(-w, yy)
                ctx.curve_to(-w * 0.4, yy + 14, w * 0.4, yy + 14, w, yy)
                ctx.stroke()
        if P.get('patches'):
            setc(ctx, P['patches'])
            ellipse(ctx, -40, -84, 34, 26)
            ctx.fill()
            setc(ctx, '#4a3a36')
            ellipse(ctx, 46, -40, 24, 20)
            ctx.fill()
        ctx.restore()
        ctx.append_path(path)
        setc(ctx, P['line'])
        ctx.set_line_width(4)
        ctx.stroke()
    if tail_on:
        ctx.save()
        ctx.translate(0, -96)
        ctx.rotate(math.sin(t * 6.5) * (0.16 + 0.3 * wiggle))
        if bent:
            pts = [(0, 0), (-6, -50), (4, -92), (2, -128), (6, -150), (40, -176), (64, -182)]
        else:
            pts = [(0, 0), (-10, -50), (8, -100), (0, -150)]
        _tail(ctx, P, pts, 24, 1)
        ctx.restore()
    ctx.restore()


def catp(ctx, x, y, s=1.0, t=0.0, char='mithu', pose='sit', rot=0.0, face=1, phase=None, sy=1.0, **kw):
    """Any cat as a prop. pose: sit | walk | run | back | rear. rot turns it about its ground point."""
    P = CAST[char]['pal']
    s2 = s * CAST[char]['size']
    m = max(EP.mouth(char, t), kw.pop('mouth', 0.0))
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(1, sy)
    ctx.translate(-x, -y)
    if pose == 'sit':
        eye = kw.pop('eye', 1.0) * (blink(t, 1.3) if kw.pop('blink', True) else 1)
        cat_sit(ctx, P, x, y, s2, t, eye_open=eye, mouth=m, **kw)
    elif pose in ('walk', 'run'):
        cat_walk(ctx, P, x, y, s2, t, phase=t * (16 if pose == 'run' else 7) if phase is None else phase,
                 run=1 if pose == 'run' else 0, face=face, mouth=m, eye_open=kw.pop('eye', 1.0), **kw)
    elif pose == 'back':
        cat_back(ctx, P, x, y, s2, t, **kw)
    elif pose == 'rear':
        cat_rear(ctx, P, x, y, s2, t, **kw)
    ctx.restore()


def mithu_jump(ctx, x, y, s=1.0, t=0.0, period=2.7, off=0.0):
    """Mithu trying for the wall (to the upper left) and sliding back down, again and again."""
    p = ((t + off) % period) / period
    P = CAST['mithu']['pal']
    s2 = s * CAST['mithu']['size']
    if p < 0.22 or p > 0.8:
        crouch = math.sin(min(p / 0.22, 1) * math.pi) if p < 0.22 else 0
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(1, 1 - 0.14 * crouch)
        ctx.translate(-x, -y)
        cat_sit(ctx, P, x, y, s2, t, look=(-0.7, -0.9), mood='alert', brows=0.4 if p < 0.22 else -0.5,
                eye_open=1.0 if p < 0.22 else 0.6)
        ctx.restore()
        return
    k = (p - 0.22) / 0.58
    up = math.sin(min(k / 0.55, 1) * math.pi / 2) if k < 0.55 else 1 - ((k - 0.55) / 0.45) ** 2
    jx, jy = x - 105 * s * up, y - 250 * s * up
    ctx.save()
    ctx.translate(jx, jy)
    ctx.rotate(0.95 if k < 0.55 else 0.75)
    ctx.translate(-jx, -jy)
    cat_walk(ctx, P, jx, jy, s2, t, phase=t * 20, run=1, face=-1, eye_open=1.0, tail_up=0.4)
    ctx.restore()


def milk(ctx, x, y, s=1.0, t=0.0):
    setc(ctx, '#f8f6ee', 0.95)
    ellipse(ctx, x, y, 78 * s, 15 * s)
    ctx.fill()
    ellipse(ctx, x + 60 * s, y + 9 * s, 26 * s, 7 * s)
    ctx.fill()
    setc(ctx, '#ffffff', 0.9)
    ellipse(ctx, x - 16 * s, y - 3 * s, 30 * s, 5 * s)
    ctx.fill()
    # the milkman's tipped can
    ctx.save()
    ctx.translate(x - 96 * s, y - 16 * s)
    ctx.rotate(-1.25)
    ctx.rectangle(-22 * s, -64 * s, 44 * s, 64 * s)
    ctx.set_source(lin_grad(-22 * s, 0, 22 * s, 0, [(0, '#8a9096'), (0.35, '#eef0f2'), (1, '#737a80')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    ellipse(ctx, 0, -64 * s, 22 * s, 7 * s)
    fill_stroke(ctx, '#5a6066', 3)
    ctx.restore()


# ================================================================== the stepwell (simple 3D)
DC, HC, TH, FL, PCX, PCY = 1050.0, 760.0, math.radians(30), 1500.0, 540.0, 760.0
_C, _SN = math.cos(TH), math.sin(TH)
NL, A0, STEP, RH = 11, 330.0, 22.0, 30.0
HORIZON = PCY - FL * math.tan(TH)


def P3d(X, Y, Z):
    ry, rz = Y + DC, Z - HC
    dep = ry * _C - rz * _SN
    up = ry * _SN + rz * _C
    return (PCX + FL * X / dep, PCY - FL * up / dep, dep)


def P3(X, Y, Z=0.0):
    return P3d(X, Y, Z)[:2]


def _a(k):
    return A0 - k * STEP


def _z(k):
    return -k * RH


WATER_Z = _z(NL) + 12
STONE, STONE_D, MOSS, MOSS_D = '#e6c594', '#b98a58', '#77845a', '#3c4a34'


def _channel3(ctx, pts, t, flow, w0=13.0, speed=70.0):
    """A stone rain channel through 3D points, with water glinting along it."""
    seg = []
    for (p, q) in zip(pts, pts[1:]):
        n = max(2, int(math.dist(p, q) / 60))
        for i in range(n):
            seg.append(tuple(lerp(p[j], q[j], i / n) for j in range(3)))
    seg.append(pts[-1])
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    proj = [P3d(*p) for p in seg]
    for col, wk, al in (('#5e452e', 1.0, 0.9), ('#2f6f86', 0.62, 0.9 * flow)):
        if al <= 0.01:
            continue
        for (a, b) in zip(proj, proj[1:]):
            ctx.move_to(a[0], a[1])
            ctx.line_to(b[0], b[1])
            setc(ctx, col, al)
            ctx.set_line_width(max(1.2, w0 * wk * FL / ((a[2] + b[2]) / 2)))
            ctx.stroke()
    if flow > 0.01:
        ctx.new_path()
        ctx.move_to(proj[0][0], proj[0][1])
        for a in proj[1:]:
            ctx.line_to(a[0], a[1])
        ctx.set_dash([10, 22], -t * speed)
        setc(ctx, '#dff6ff', 0.85 * flow)
        ctx.set_line_width(max(1.5, w0 * 0.3 * FL / proj[len(proj) // 2][2]))
        ctx.stroke()
        ctx.set_dash([])


def _stair_path(side):
    """Channel running down the middle of one flight of steps: side = 'far' | 'left' | 'right'."""
    pts = []
    for k in range(NL):
        a0, a1 = _a(k), _a(k + 1) if k < NL - 1 else _a(k) - 6
        z0, z1 = _z(k), _z(k + 1) if k < NL - 1 else WATER_Z
        if side == 'far':
            pts += [(0, a0, z0), (0, a0, z1), (0, a1, z1)]
        elif side == 'left':
            pts += [(-a0, 0, z0), (-a0, 0, z1), (-a1, 0, z1)]
        else:
            pts += [(a0, 0, z0), (a0, 0, z1), (a1, 0, z1)]
    return pts


GROUND_CH = [
    [(0, 5200, 0), (40, 2600, 0), (-30, 1400, 0), (0, A0, 0)],
    [(-2600, 5200, 0), (-1500, 2400, 0), (-760, 700, 0), (-520, 60, 0), (-A0, 0, 0)],
    [(2700, 5200, 0), (1500, 2500, 0), (800, 760, 0), (540, 60, 0), (A0, 0, 0)],
    [(-1200, 5200, 0), (-640, 2300, 0), (-250, 1100, 0), (-40, 700, 0)],
    [(1300, 5200, 0), (700, 2500, 0), (260, 1200, 0), (20, 760, 0)],
    [(-3300, 3000, 0), (-1700, 1300, 0), (-760, 700, 0)],
    [(3300, 3200, 0), (1800, 1500, 0), (800, 760, 0)],
]
TALL_X = 300          # the highest roof in town (screen x of its left edge)
TALL_W, TALL_H = 96, 372


def _skyline(ctx, t, roofrain=0.0):
    hz = HORIZON
    rnd = random.Random(7)
    x = -700
    while x < 1800:                              # far, hazy layer
        w, h = rnd.uniform(50, 110), rnd.uniform(40, 150)
        ctx.rectangle(x, hz - h, w + 2, h + 4)
        setc(ctx, mix('#c98a9a', '#e8b49a', rnd.random()), 0.85)
        ctx.fill()
        x += w
    # temple shikhara
    ctx.move_to(760, hz)
    ctx.curve_to(775, hz - 120, 795, hz - 190, 810, hz - 230)
    ctx.curve_to(825, hz - 190, 845, hz - 120, 860, hz)
    ctx.close_path()
    setc(ctx, '#c47a7a')
    ctx.fill()
    ctx.move_to(810, hz - 230)
    ctx.line_to(810, hz - 262)
    setc(ctx, '#a85a5a')
    ctx.set_line_width(3)
    ctx.stroke()
    poly(ctx, [(810, hz - 262), (834, hz - 254), (810, hz - 246)])
    setc(ctx, '#f0803a')
    ctx.fill()
    x = -700
    rnd = random.Random(12)
    while x < 1800:                              # nearer layer, with windows and roof clutter
        w, h = rnd.uniform(70, 150), rnd.uniform(60, 210)
        if TALL_X - 140 < x < TALL_X + TALL_W + 20:
            h = min(h, 120)
        col = mix(mix('#b9685a', '#e0a070', rnd.random()), '#7fa0a0', rnd.random() * 0.35)
        ctx.rectangle(x, hz - h, w + 2, h + 6)
        ctx.set_source(lin_grad(x, 0, x + w, 0, [(0, mix(col, '#5a3050', 0.25)), (1, mix(col, '#ffd9a0', 0.3))]))
        ctx.fill()
        ctx.rectangle(x - 3, hz - h - 6, w + 8, 8)
        setc(ctx, mix(col, '#40243a', 0.4))
        ctx.fill()
        for _ in range(int(w * h / 2600)):
            setc(ctx, '#ffe9a8' if rnd.random() < 0.3 else '#5a3a4a', 0.8)
            ctx.rectangle(x + rnd.uniform(8, w - 18), hz - rnd.uniform(20, h - 14), 9, 13)
            ctx.fill()
        if rnd.random() < 0.4:
            ctx.rectangle(x + w * 0.3, hz - h - 26, 26, 22)
            setc(ctx, '#3a2a36')
            ctx.fill()
        x += w + rnd.uniform(-4, 10)
    # the highest roof, with its water tank
    bx, by = TALL_X, hz - TALL_H
    ctx.rectangle(bx, by, TALL_W, TALL_H + 6)
    ctx.set_source(lin_grad(bx, 0, bx + TALL_W, 0, [(0, '#a9605a'), (0.6, '#d98f6a'), (1, '#f2bf8a')]))
    ctx.fill()
    ctx.rectangle(bx - 6, by - 8, TALL_W + 12, 10)
    setc(ctx, '#7a4040')
    ctx.fill()
    rnd = random.Random(4)
    for r in range(9):
        for c in range(3):
            setc(ctx, '#ffe9a8' if rnd.random() < 0.35 else '#5a3046', 0.85)
            ctx.rectangle(bx + 12 + c * 27, by + 22 + r * 38, 14, 20)
            ctx.fill()
    for k in (0, 1):
        ctx.rectangle(bx + 22 + k * 36, by - 40, 5, 34)
        setc(ctx, '#3a2a30')
        ctx.fill()
    ctx.rectangle(bx + 14, by - 74, 62, 40)
    fill_stroke(ctx, '#2b2b33', 2.5)
    ellipse(ctx, bx + 45, by - 74, 31, 7)
    fill_stroke(ctx, '#3d3d48', 2)
    ctx.move_to(bx + 84, by - 8)
    ctx.line_to(bx + 84, by - 96)
    setc(ctx, '#3a2a30')
    ctx.set_line_width(2.5)
    ctx.stroke()
    if roofrain > 0.01:
        rnd = random.Random(31)
        for k in range(46):
            px = bx - 30 + rnd.uniform(0, TALL_W + 60)
            f = (t * rnd.uniform(1.4, 2.2) + rnd.random()) % 1
            py = by - 330 + f * 330 - (60 if px < bx + 80 and px > bx + 10 else 0) * 0
            setc(ctx, (0.86, 0.94, 1, 0.75 * roofrain * (0.4 + 0.6 * f)))
            ctx.move_to(px, py)
            ctx.line_to(px - 3, py + 26)
            ctx.set_line_width(2.4)
            ctx.stroke()
        for k in range(7):
            f = (t * 2.3 + k * 0.37) % 1
            px = bx + 6 + (k * 53 % TALL_W)
            setc(ctx, (0.9, 0.97, 1, 0.8 * roofrain * (1 - f)))
            ellipse(ctx, px, by - 8, 4 + f * 12, 2 + f * 4)
            ctx.set_line_width(2)
            ctx.stroke()
        # a little cloud sitting over that one roof
        for k in range(6):
            setc(ctx, mix('#8a7a9a', '#c9a8b8', k / 6), 0.8 * roofrain)
            ellipse(ctx, bx - 60 + k * 44 + math.sin(t * 0.4 + k) * 6, by - 350 + (k % 2) * 16, 70, 34)
            ctx.fill()


def _chhatri(ctx, X, Y):
    x, y, dep = P3d(X, Y, 0)
    s = FL / dep
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.2))
    ellipse(ctx, 10, 2, 86, 12)
    ctx.fill()
    ctx.rectangle(-70, -14, 140, 14)
    fill_stroke(ctx, '#c9a06a', 2.5)
    for px in (-56, 44):
        ctx.rectangle(px, -110, 12, 96)
        ctx.set_source(lin_grad(px, 0, px + 12, 0, [(0, '#b98a58'), (1, '#f0d2a0')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(2)
        ctx.stroke()
    ctx.rectangle(-74, -124, 148, 16)
    fill_stroke(ctx, '#d9b47c', 2.5)
    ctx.move_to(-58, -124)
    ctx.curve_to(-56, -180, -26, -206, 0, -208)
    ctx.curve_to(26, -206, 56, -180, 58, -124)
    ctx.close_path()
    ctx.set_source(lin_grad(-58, 0, 58, 0, [(0, '#b07a52'), (0.6, '#e8c08a'), (1, '#ffe2b0')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(2.5)
    ctx.stroke()
    ctx.move_to(0, -208)
    ctx.line_to(0, -232)
    ctx.stroke()
    ellipse(ctx, 0, -236, 5, 5)
    setc(ctx, '#e8a03a')
    ctx.fill()
    # a little lamp inside
    fl = 0.8 + 0.2 * math.sin(X + Y)
    ctx.set_source(rad_grad(0, -30, 2, 70, [(0, (1, 0.85, 0.5, 0.75 * fl)), (1, (1, 0.7, 0.3, 0))]))
    ctx.paint()
    ctx.restore()


def _tree(ctx, X, Y, t):
    x, y, dep = P3d(X, Y, 0)
    s = FL / dep
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.22))
    ellipse(ctx, 40, 4, 170, 22)
    ctx.fill()
    ctx.move_to(-16, 0)
    ctx.curve_to(-10, -90, -26, -150, -44, -210)
    ctx.line_to(-18, -214)
    ctx.curve_to(-4, -170, 6, -150, 22, -220)
    ctx.line_to(44, -212)
    ctx.curve_to(26, -140, 18, -80, 22, 0)
    ctx.close_path()
    fill_stroke(ctx, '#6a4a34', 3)
    rnd = random.Random(3)
    for k in range(22):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(0, 120)
        cx_, cy_ = math.cos(a) * r * 1.3 + math.sin(t * 0.8 + k) * 3, -300 + math.sin(a) * r * 0.75
        setc(ctx, mix('#3f6a3a', '#9ab85a', rnd.random() ** 1.5 * (0.4 + 0.6 * (cx_ > 0))), 0.96)
        ellipse(ctx, cx_, cy_, rnd.uniform(46, 76), rnd.uniform(36, 56))
        ctx.fill()
    ctx.restore()


def stepwell(ctx, t, flow=0.25, roofrain=0.0, leaf=1.0):
    # ---- dawn sky
    ctx.rectangle(-900, -1700, 2900, 1700 + HORIZON + 4)
    ctx.set_source(lin_grad(0, -1500, 0, HORIZON, [(0, '#2f3f7c'), (0.45, '#8a6aa8'), (0.72, '#f09a8a'), (0.9, '#ffc890'), (1, '#ffe9b8')]))
    ctx.fill()
    ctx.set_source(rad_grad(640, HORIZON - 30, 10, 620, [(0, (1, 0.98, 0.84, 1)), (0.1, (1, 0.9, 0.6, 0.85)), (0.4, (1, 0.7, 0.45, 0.3)), (1, (1, 0.6, 0.4, 0))]))
    ctx.rectangle(-900, -1700, 2900, 1700 + HORIZON + 4)
    ctx.fill()
    rnd = random.Random(5)
    for k in range(11):
        cx_ = (rnd.uniform(-600, 1700) + t * rnd.uniform(3, 8) + 900) % 2600 - 900
        cy_ = rnd.uniform(-1150, HORIZON - 230)
        for j in range(6):
            setc(ctx, mix('#f6a8a0', '#ffe0c0', rnd.random()), 0.42)
            ellipse(ctx, cx_ + j * 52 - 130, cy_ + rnd.uniform(-12, 12), rnd.uniform(60, 120), rnd.uniform(16, 30))
            ctx.fill()
    for k in range(5):                           # birds heading out for the day
        bx = (k * 90 + t * 26) % 2400 - 600
        by = HORIZON - 560 - k * 34 + math.sin(t * 0.7 + k) * 10
        fl = math.sin(t * 7 + k * 1.3) * 9
        ctx.move_to(bx - 15, by - fl)
        ctx.line_to(bx, by)
        ctx.line_to(bx + 15, by - fl)
        setc(ctx, '#3a2a4a', 0.8)
        ctx.set_line_width(2.6)
        ctx.stroke()
    # ---- ground
    ctx.rectangle(-900, HORIZON, 2900, 2600)
    ctx.set_source(lin_grad(0, HORIZON, 0, 1950, [(0, '#f2cf9e'), (0.08, '#e3b884'), (0.35, '#cfa06e'), (1, '#8f6c4c')]))
    ctx.fill()
    _skyline(ctx, t, roofrain)
    ctx.rectangle(-900, HORIZON - 6, 2900, 150)   # morning haze at the foot of the town
    ctx.set_source(lin_grad(0, HORIZON - 6, 0, HORIZON + 144, [(0, (1, 0.9, 0.72, 0.75)), (1, (1, 0.9, 0.72, 0))]))
    ctx.fill()
    rnd = random.Random(40)
    for _ in range(360):                          # earth speckle and stones
        Y = rnd.uniform(-700, 4200)
        X = rnd.uniform(-1, 1) * (900 + (Y + 700) * 0.9)
        if abs(X) < A0 + 30 and abs(Y) < A0 + 30:
            continue
        x, y, dep = P3d(X, Y, 0)
        sc = FL / dep
        setc(ctx, mix('#a57a52', '#f0d6a8', rnd.random()), 0.5)
        ellipse(ctx, x, y, rnd.uniform(14, 60) * sc, rnd.uniform(4, 14) * sc)
        ctx.fill()
    for _ in range(40):                           # dry grass tufts
        Y = rnd.uniform(-600, 2600)
        X = rnd.uniform(-1, 1) * (700 + (Y + 700) * 0.8)
        if abs(X) < A0 + 70 and abs(Y) < A0 + 70:
            continue
        x, y, dep = P3d(X, Y, 0)
        sc = FL / dep
        setc(ctx, mix('#8a8a4a', '#c9b46a', rnd.random()), 0.9)
        ctx.set_line_width(max(1, 3 * sc))
        for j in range(5):
            ctx.move_to(x + (j - 2) * 5 * sc, y)
            ctx.line_to(x + (j - 2) * 11 * sc + math.sin(t * 1.5 + j + X) * 3 * sc, y - rnd.uniform(18, 34) * sc)
            ctx.stroke()
    for ch in GROUND_CH:
        _channel3(ctx, ch, t, flow)
    _tree(ctx, 560, 640, t)
    _chhatri(ctx, -470, 520)
    # paved rim around the well
    R = A0 + 58
    poly(ctx, [P3(-R, -R), P3(R, -R), P3(R, R), P3(-R, R)])
    ctx.set_source(lin_grad(0, P3(0, R)[1], 0, P3(0, -R)[1], [(0, '#ecd0a2'), (1, '#d2a877')]))
    ctx.fill_preserve()
    setc(ctx, LINE, 0.55)
    ctx.set_line_width(3)
    ctx.stroke()
    setc(ctx, '#8f6a48', 0.5)
    ctx.set_line_width(1.6)
    for k in range(-6, 7):
        v = k * R / 6.5
        for (p, q) in (((v, A0), (v, R)), ((v, -R), (v, -A0)), ((-R, v), (-A0, v)), ((A0, v), (R, v))):
            ctx.move_to(*P3(*p))
            ctx.line_to(*P3(*q))
            ctx.stroke()
    for ch in (GROUND_CH[0][-2:], GROUND_CH[1][-2:], GROUND_CH[2][-2:]):
        _channel3(ctx, ch, t, flow)
    # ---- the steps, level by level, each seen through the opening above it
    ctx.save()
    for k in range(NL):
        a, z0 = _a(k), _z(k)
        z1 = _z(k + 1) if k < NL - 1 else WATER_Z - 40
        poly(ctx, [P3(-a, -a, z0), P3(a, -a, z0), P3(a, a, z0), P3(-a, a, z0)])
        ctx.clip()
        f = (k / (NL - 1)) ** 1.15
        tread = mix(mix(STONE, STONE_D, f * 0.75), MOSS, max(0, f - 0.35) * 0.9)
        poly(ctx, [P3(-a, -a, z1), P3(a, -a, z1), P3(a, a, z1), P3(-a, a, z1)])
        setc(ctx, tread)
        ctx.fill()
        far = mix(mix('#d6a56c', '#8a6846', f * 0.8), MOSS_D, max(0, f - 0.3) * 0.85)
        lft = mix(mix('#f0cf9a', '#a98a5e', f * 0.8), MOSS, max(0, f - 0.3) * 0.8)
        rgt = mix(mix('#a87a52', '#5a4634', f * 0.8), MOSS_D, max(0, f - 0.3) * 0.9)
        for col, quad in ((far, [(-a, a, z0), (a, a, z0), (a, a, z1), (-a, a, z1)]),
                          (lft, [(-a, -a, z0), (-a, a, z0), (-a, a, z1), (-a, -a, z1)]),
                          (rgt, [(a, -a, z0), (a, a, z0), (a, a, z1), (a, -a, z1)])):
            poly(ctx, [P3(*p) for p in quad])
            setc(ctx, col)
            ctx.fill_preserve()
            setc(ctx, LINE, 0.4)
            ctx.set_line_width(2)
            ctx.stroke()
        setc(ctx, (0.2, 0.13, 0.08, 0.3))            # block joints on the far risers
        ctx.set_line_width(1.5)
        n = int(a / 34)
        for j in range(-n, n + 1):
            xx = j * 34 + (17 if k % 2 else 0)
            if abs(xx) < a:
                ctx.move_to(*P3(xx, a, z0))
                ctx.line_to(*P3(xx, a, z1))
                ctx.stroke()
        # soft shadow thrown by the right-hand wall across each tread
        poly(ctx, [P3(a, -a, z1), P3(a - 60, -a, z1), P3(a - 60, a, z1), P3(a, a, z1)])
        setc(ctx, (0.15, 0.1, 0.12, 0.16))
        ctx.fill()
    # ---- the dark green pool
    a = _a(NL - 1)
    q = [P3(-a, -a, WATER_Z), P3(a, -a, WATER_Z), P3(a, a, WATER_Z), P3(-a, a, WATER_Z)]
    poly(ctx, q)
    ctx.set_source(lin_grad(0, q[2][1], 0, q[0][1], [(0, '#123a30'), (0.5, '#1f5a44'), (1, '#3a7a52')]))
    ctx.fill()
    poly(ctx, q)
    ctx.clip()
    wx, wy = P3(0, 0, WATER_Z)
    ww = (q[1][0] - q[0][0]) / 2
    poly(ctx, [(wx - ww * 0.15, q[2][1]), (wx + ww * 0.5, q[2][1]), (wx + ww * 0.15, q[0][1]), (wx - ww * 0.6, q[0][1])])
    ctx.set_source(lin_grad(0, q[2][1], 0, q[0][1], [(0, (1, 0.86, 0.62, 0.55)), (1, (1, 0.8, 0.6, 0.08))]))
    ctx.fill()
    for src in (P3(0, a - 6, WATER_Z), P3(-a + 6, 0, WATER_Z), P3(a - 6, 0, WATER_Z)):
        for k in range(3):
            f = (t * 0.45 + k / 3) % 1
            setc(ctx, (0.85, 1, 0.9, (0.25 + 0.5 * flow) * (1 - f)))
            ellipse(ctx, src[0], src[1], 6 + f * ww * 0.75, 2 + f * ww * 0.26)
            ctx.set_line_width(2)
            ctx.stroke()
    if leaf > 0:
        rnd = random.Random(9)
        for k in range(5):
            lx = wx + rnd.uniform(-0.7, 0.7) * ww + math.sin(t * 0.3 + k) * 8
            ly = wy + rnd.uniform(-0.25, 0.3) * ww * 0.5 + math.cos(t * 0.25 + k * 2) * 3
            ctx.save()
            ctx.translate(lx, ly)
            ctx.rotate(rnd.uniform(0, 3) + t * 0.1)
            setc(ctx, mix('#c9b03a', '#7fae4a', rnd.random()))
            ellipse(ctx, 0, 0, 10, 4)
            ctx.fill()
            ctx.restore()
    ctx.restore()
    for side in ('far', 'left', 'right'):
        _channel3(ctx, _stair_path(side), t, flow, w0=11, speed=90)
    # marigolds and a clay lamp someone left on the near rim
    for k, (X, Y) in enumerate(((-250, -372), (-232, -362), (-262, -356), (250, -365))):
        x, y, dep = P3d(X, Y, 0)
        s = FL / dep
        setc(ctx, '#f29a1a' if k % 2 else '#e8c22a')
        ellipse(ctx, x, y, 10 * s, 6 * s)
        ctx.fill()
        setc(ctx, '#c9661a')
        ellipse(ctx, x, y, 4 * s, 2.5 * s)
        ctx.fill()


# ================================================================== the tailor's door
DOOR_L, DOOR_R, DOOR_T, DOOR_B, SILL = 330, 750, 770, 1462, 1550


def door_set(ctx, t, lamp=0.6):
    ctx.rectangle(-500, -400, 2100, 2000)
    ctx.set_source(lin_grad(0, 0, 0, 1560, [(0, '#e8a890'), (0.6, '#dc9480'), (1, '#b9705e')]))
    ctx.fill()
    rnd = random.Random(6)
    for _ in range(34):
        x, y = rnd.uniform(-300, 1380), rnd.uniform(-200, 1500)
        setc(ctx, '#f4c4ac' if rnd.random() < 0.6 else '#b9806c', 0.4)
        ellipse(ctx, x, y, rnd.uniform(30, 120), rnd.uniform(16, 60))
        ctx.fill()
    for _ in range(6):                             # bare brick showing through
        x, y = rnd.uniform(-200, 1200), rnd.uniform(900, 1480)
        for r in range(3):
            for c in range(3):
                ctx.rectangle(x + c * 46 + (r % 2) * 22, y + r * 22, 42, 18)
                setc(ctx, mix('#a85a40', '#c47a52', rnd.random()), 0.75)
                ctx.fill()
    ctx.rectangle(-500, 1330, 2100, 230)           # painted band along the bottom of the wall
    setc(ctx, '#8f4a4a', 0.5)
    ctx.fill()
    # street
    ctx.rectangle(-500, SILL, 2100, 900)
    ctx.set_source(lin_grad(0, SILL, 0, 1950, [(0, '#9a8272'), (1, '#4a3e3a')]))
    ctx.fill()
    rnd = random.Random(8)
    for _ in range(130):
        y = SILL + rnd.random() ** 1.4 * 420
        f = (y - SILL) / 420
        setc(ctx, mix('#6a5a50', '#b8a08c', rnd.random()), 0.5)
        ellipse(ctx, rnd.uniform(-300, 1380), y, (16 + 40 * f) * rnd.uniform(0.6, 1.3), (5 + 12 * f))
        ctx.fill()
    ctx.move_to(-500, SILL)
    ctx.line_to(1600, SILL)
    setc(ctx, (0.1, 0.07, 0.06, 0.55))
    ctx.set_line_width(9)
    ctx.stroke()
    # signboard
    ctx.rectangle(250, 520, 580, 170)
    ctx.set_source(lin_grad(0, 520, 0, 690, [(0, '#fff3d6'), (1, '#f0dcb0')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.rectangle(262, 532, 556, 146)
    setc(ctx, '#c23a2a')
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.select_font_face('Yatra One', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(74)
    txt = 'RAJU TAILORS'
    e = ctx.text_extents(txt)
    ctx.move_to(540 - e.x_advance / 2, 632)
    setc(ctx, '#b02a22')
    ctx.show_text(txt)
    ctx.set_font_size(27)
    txt = 'suits  •  blouses  •  alterations'
    e = ctx.text_extents(txt)
    ctx.move_to(540 - e.x_advance / 2, 668)
    setc(ctx, '#2f5f8a')
    ctx.show_text(txt)
    ctx.new_path()
    # bulb over the sign
    ctx.set_source(rad_grad(540, 500, 4, 330, [(0, (1, 0.92, 0.65, 0.5 * lamp)), (1, (1, 0.8, 0.5, 0))]))
    ctx.paint()
    ellipse(ctx, 540, 498, 13, 16)
    fill_stroke(ctx, '#fff2c0', 2.5)
    # window on the left with a kurta on a hanger; cloth bolts on the right
    ctx.rectangle(40, 900, 210, 300)
    fill_stroke(ctx, '#3a2e3a', 5)
    ctx.set_source(rad_grad(145, 1050, 10, 200, [(0, (1, 0.8, 0.45, 0.55)), (1, (1, 0.7, 0.4, 0))]))
    ctx.rectangle(40, 900, 210, 300)
    ctx.fill()
    ctx.save()
    ctx.rectangle(40, 900, 210, 300)
    ctx.clip()
    sw = math.sin(t * 1.2) * 4
    poly(ctx, [(95 + sw, 960), (195 + sw, 960), (225 + sw, 1010), (198 + sw, 1024), (192 + sw, 1180), (98 + sw, 1180), (92 + sw, 1024), (65 + sw, 1010)])
    fill_stroke(ctx, '#3f8f7a', 3)
    ctx.move_to(145 + sw, 960)
    ctx.line_to(145 + sw, 1060)
    setc(ctx, '#e8d48a')
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.restore()
    setc(ctx, '#2a2228')
    ctx.set_line_width(5)
    for k in range(1, 4):
        ctx.move_to(40 + k * 52.5, 900)
        ctx.line_to(40 + k * 52.5, 1200)
        ctx.stroke()
    ctx.rectangle(22, 1200, 246, 20)
    fill_stroke(ctx, '#c9a88a', 3)
    for k, col in enumerate(('#d6336c', '#f2b33a', '#2f80c0', '#7a4a9a')):
        bx = 850 + k * 52
        ctx.save()
        ctx.translate(bx, SILL)
        ctx.rotate(-0.1 + k * 0.045)
        ctx.rectangle(-22, -420 + k * 34, 44, 420 - k * 34)
        ctx.set_source(lin_grad(-22, 0, 22, 0, [(0, mix(col, '#201018', 0.35)), (0.4, col), (1, mix(col, '#ffffff', 0.25))]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
        ellipse(ctx, 0, -420 + k * 34, 22, 7)
        fill_stroke(ctx, mix(col, '#ffffff', 0.4), 2.5)
        ctx.restore()
    # measuring tape nailed by the door
    ctx.move_to(DOOR_R + 44, 800)
    ctx.curve_to(DOOR_R + 80, 1000, DOOR_R + 30, 1150, DOOR_R + 62, 1330)
    setc(ctx, '#f2d43a')
    ctx.set_line_width(13)
    ctx.stroke()
    # door frame, and the dark room behind it
    ctx.rectangle(DOOR_L - 30, DOOR_T - 30, DOOR_R - DOOR_L + 60, SILL - DOOR_T + 30)
    fill_stroke(ctx, '#5a3a22', 5)
    ctx.rectangle(DOOR_L, DOOR_T, DOOR_R - DOOR_L, SILL - DOOR_T)
    setc(ctx, '#1a1214')
    ctx.fill()
    ctx.set_source(lin_grad(0, DOOR_B - 10, 0, SILL, [(0, (1, 0.75, 0.4, 0.0)), (1, (1, 0.78, 0.42, 0.5 * lamp))]))
    ctx.rectangle(DOOR_L, DOOR_B - 10, DOOR_R - DOOR_L, SILL - DOOR_B + 10)
    ctx.fill()
    # stone doorstep
    poly(ctx, [(DOOR_L - 60, SILL - 4), (DOOR_R + 60, SILL - 4), (DOOR_R + 84, SILL + 34), (DOOR_L - 84, SILL + 34)])
    fill_stroke(ctx, '#b8a490', 4)


def door_leaf(ctx, t):
    ctx.rectangle(DOOR_L, DOOR_T, DOOR_R - DOOR_L, DOOR_B - DOOR_T)
    ctx.set_source(lin_grad(DOOR_L, 0, DOOR_R, 0, [(0, '#2a6f7f'), (0.5, '#3b93a2'), (1, '#2f7b8a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    w = (DOOR_R - DOOR_L) / 6
    setc(ctx, '#1f5562', 0.9)
    ctx.set_line_width(4)
    for k in range(1, 6):
        ctx.move_to(DOOR_L + k * w, DOOR_T + 4)
        ctx.line_to(DOOR_L + k * w, DOOR_B - 4)
        ctx.stroke()
    rnd = random.Random(2)
    for _ in range(16):                            # worn paint
        setc(ctx, '#8fc6c8' if rnd.random() < 0.5 else '#6a4a34', 0.45)
        ellipse(ctx, rnd.uniform(DOOR_L + 20, DOOR_R - 20), rnd.uniform(DOOR_T + 40, DOOR_B - 10), rnd.uniform(8, 30), rnd.uniform(5, 16))
        ctx.fill()
    for yy in (DOOR_T + 120, DOOR_B - 150):
        ctx.rectangle(DOOR_L + 6, yy, DOOR_R - DOOR_L - 12, 34)
        fill_stroke(ctx, '#27606e', 3.5)
        for k in range(7):
            ellipse(ctx, DOOR_L + 34 + k * 59, yy + 17, 6, 6)
            fill_stroke(ctx, '#c9a84a', 1.5)
    ctx.rectangle(DOOR_L, DOOR_B - 22, DOOR_R - DOOR_L, 22)   # scuffed bottom edge
    setc(ctx, '#1d4a55')
    ctx.fill()
    ellipse(ctx, DOOR_R - 58, 1130, 15, 15)
    fill_stroke(ctx, '#d9b85a', 3)
    ctx.rectangle(DOOR_R - 70, 1150, 24, 60)
    fill_stroke(ctx, '#8a8a90', 3)


PROPS.update(catp=catp, mjump=mithu_jump, milk=milk)

# ---- hook the two extra sets into the engine (this process only)
_orig_draw_set = _eng.draw_set


def _draw_set(ctx, ep, s, tl, tg):
    if s.set not in ('stepwell', 'door'):
        return _orig_draw_set(ctx, ep, s, tl, tg)
    kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
    back, front = kw.pop('props_back', ()), kw.pop('props_front', ())
    kw.pop('tod', None)
    if s.set == 'stepwell':
        stepwell(ctx, tg, **kw)
        draw_props(ctx, back, tl, tg, s.dur)
    else:
        door_set(ctx, tg, **kw)
        draw_props(ctx, back, tl, tg, s.dur)
        door_leaf(ctx, tg)
    for a in s.actors:
        a.draw(ctx, tl, tg, s.dur, ep)
    draw_props(ctx, front, tl, tg, s.dur)


_eng.draw_set = _draw_set

# ================================================================== staging
DRY = dict(puddle_on=False, wet=0.35)
DAWN_TINT = (1.07, 0.95, 0.9)
GOLD_TINT = (1.06, 0.98, 0.88)


def P(name, x, y, sc, **k):
    return (name, x, y, sc, k)


def cat(char, pose, x, y, sc, **k):
    return ('catp', x, y, sc, dict(char=char, pose=pose, **k))


W_AT, T_AT = (395, 1890), (630, 1895)
Wh = lambda **k: Actor('whisker', 'sit', at=W_AT, tail_side=-1, **k)
Ti = lambda **k: Actor('tiger', 'sit', at=T_AT, **k)
TWO = lambda z0=1.8, z1=1.95: move((510, 1750, z0), (510, 1745, z1))
CW = lambda k0=1.7, k1=2.0: close('whisker', W_AT, k0, k1)
CT = lambda k0=1.8, k1=2.2: close('tiger', T_AT, k0, k1)
BOSS = dict(brows=0.4, smile=0.9, eye=0.85)

# ---- cold open: he knows best
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.3, music='playful', **DRY, rays=0.3, sfx=[(0.6, 'footsteps'), (3.6, 'footsteps')],
        cam=FnCam(lambda tl, d: (lerp(400, 560, smooth(tl / d)), 1560, lerp(1.45, 1.7, smooth(tl / d)))),
        actors=[Actor('tiger', 'walk', at=(150, 1690), to=(560, 1690), move=(0.2, 6.0), then='sit', swagger=1, tail_up=1.3, look=EYES, **BOSS)])
EP.shot('cold2', lines=['co2'], pre=0.3, post=0.4, fade=True, **DRY, rays=0.3, cam=move((575, 1480, 1.5), (575, 1480, 1.6)), sfx=[(1.0, 'thud'), (3.6, 'thud')],
        props_back=[P('mjump', 445, 1590, 0.72, off=1.4)],
        actors=[Actor('tiger', 'sit', at=(600, 1650), look=lambda tl, d: (-0.8, -0.2) if tl < 3.0 else (0.8, 0), tilt=lambda tl, d: 0.06 * math.sin(tl * 2.6), **BOSS),
                Actor('megh', 'sit', at=(770, 1600), look=(-0.8, 0.1), eye=0.95, brows=ease(-0.3, -0.8, 3, 4), smile=ease(0.3, -0.6, 3, 4))])
EP.shot('cliffhanger', lines=['co3'], pre=0.3, post=1.2, fade=True, music='sad', **DRY, cam=move((540, 1500, 1.7), (540, 1290, 1.2), 2.5, 8), sfx=[(0.2, 'footsteps')],
        actors=[Actor('tiger', 'walk', at=(330, 1690), to=(540, 1690), move=(0, 2.2), then='sit', swagger=1, tail_up=1.2,
                      look=lambda tl, d: (0.8 * math.sin((tl - 2.4) * 1.1), -0.1), brows=ease(0.2, -0.8, 3.5, 5), smile=ease(0.9, -0.9, 3.5, 5.5), eye=1)])
intro_slot(EP, **DRY)
EP.shot('title', dur=4.2, cam=move((540, 760, 1.02), (540, 960, 1.02)), music='intro', **DRY, rays=0.3)

# ---- just like me
EP.shot('proud', lines=['n1'], pre=0.4, post=0.3, fade=True, music='playful', **DRY, rays=0.3, sfx=[(2.0, 'footsteps'), (6.0, 'footsteps')],
        cam=FnCam(lambda tl, d: (lerp(420, 640, smooth(tl / d)), 1510, 1.5)),
        actors=[Actor('megh', 'sit', at=(760, 1500), look=lambda tl, d: (lerp(-0.9, 0.2, smooth(tl / d)), 0.2), brows=-0.3, smile=0.4),
                Actor('mithu', 'sit', at=(330, 1510), look=lambda tl, d: (lerp(-0.3, 0.9, smooth(tl / d)), 0.1), smile=0.8),
                Actor('tiger', 'walk', at=(180, 1700), to=(690, 1700), then=None, swagger=1, tail_up=1.3, eye=0.8)])
EP.shot('like_me', lines=['t1'], pre=0.4, post=0.9, **DRY, cam=move((560, 1530, 1.65), (560, 1530, 1.75)),
        actors=[Actor('bruno', 'sit', at=(730, 1700), scale=0.85, look=ease_look((-0.7, 0.2), (0.7, -0.3), 4.6, 5.4), eye=0.8, brows=-0.4, smile=-0.5),
                Actor('tiger', 'sit', at=(455, 1710), look=(0.8, -0.2), head_dy=-6, **BOSS)])
EP.shot('elsewhere', lines=['n2'], pre=0.4, post=0.8, fade=True, **DRY, cam=move((540, 1400, 1.3), (540, 1500, 1.5)), sfx=[(0.3, 'footsteps'), (2.4, 'footsteps')],
        actors=[Actor('megh', 'walk', at=(770, 1470), to=(1250, 1400), move=(1.6, 4.4), then=None, tail_up=0.4),
                Actor('mithu', 'walk', at=(330, 1500), to=(-140, 1470), move=(2.2, 4.8), then=None, tail_up=0.4),
                Actor('tiger', 'walk', at=(330, 1700), to=(540, 1700), move=(0, 1.8), then='sit', swagger=1, tail_up=1.2,
                      look=lambda tl, d: (0.8 * math.sin((tl - 1.8) * 1.2), -0.2), brows=ease(0.2, -0.8, 4, 5.5), smile=ease(0.8, -0.8, 4, 5.5), eye=1.0)])
EVE = dict(tod='sunset', **DRY)
EP.shot('nobody', lines=['t2'], pre=0.5, post=0.4, fade=True, music='sad', **EVE, cam=CT(1.8, 2.1), actors=[Ti(look=ease_look((0, 0.8), (-0.6, 0), 1.5, 2.3), eye=0.95, **SAD)])
EP.shot('never_asked', lines=['w1', 't3'], pre=0.3, gap=0.5, post=0.6, music='calm', **EVE, cam=TWO(1.85, 1.95),
        actors=[Wh(look=TO_R, eye=0.85, brows=-0.4, smile=0.7, tilt=0.06), Ti(look=lambda tl, d: (-0.7, 0) if tl < 5.4 else (0.3, 0.7), eye=1, brows=-0.6, smile=-0.4)])
EP.shot('come_with_me', lines=['w2'], pre=0.3, post=0.6, **EVE, cam=CW(), actors=[Wh(look=TO_R, eye=0.8, brows=-0.3, smile=1, tilt=0.06)])

# ---- the stepwell
W_SW, T_SW, CS = (395, 1300), (520, 1306), 0.5
BACKS = [cat('whisker', 'back', W_SW[0], W_SW[1], CS), cat('tiger', 'back', 575, 1312, CS)]
POOL = P3(0, 0, WATER_Z)
SW_CAM = lambda z0, z1: move((468, 1210, z0), (468, 1206, z1))
WELL = dict(set='stepwell', tint=DAWN_TINT)
sw_w = lambda **k: Actor('whisker', 'sit', at=W_SW, scale=CS, tail_side=-1, **k)
sw_t = lambda **k: Actor('tiger', 'sit', at=T_SW, scale=CS, **k)


def keycam(keys):
    def f(tl, d):
        x = tl / d
        for (fa, a), (fb, b) in zip(keys, keys[1:]):
            if x <= fb:
                k = smooth((x - fa) / (fb - fa))
                return tuple(lerp(a[i], b[i], k) for i in range(3))
        return keys[-1][1]
    return FnCam(f)


EP.shot('stepwell', lines=['n3'], pre=0.7, post=0.8, fade=True, card='Very early', music='reveal', **WELL, flow=0.15, props_back=BACKS, sfx=[(4.0, 'drips')],
        cam=keycam([(0, (540, -420, 1.0)), (0.12, (540, -420, 1.0)), (0.62, (540, 960, 1.0)), (1.0, (540, 930, 1.32))]))
EP.shot('where_from', lines=['t4', 'w3'], pre=0.4, gap=0.5, post=0.5, music='wise', **WELL, flow=0.15, cam=SW_CAM(2.7, 2.9),
        actors=[sw_w(eye=0.85, look=ease_look((0.7, 0.2), (0.2, -0.8), 3.2, 4), smile=0.7), sw_t(look=ease_look((0.1, -0.9), (-0.7, 0), 1, 1.8), eye=1, brows=-0.5, smile=0.3)])
EP.shot('channels', lines=['n4'], pre=0.5, post=0.8, **WELL, props_back=BACKS, sfx=[(1.0, 'drips'), (4.5, 'drips')], flow=ease(0.1, 1.0, 0.5, 5.0),
        cam=keycam([(0, (520, HORIZON - 60, 1.9)), (0.14, (520, HORIZON - 60, 1.9)), (0.5, (540, 380, 1.7)), (0.78, (540, 800, 1.5)), (1.0, (POOL[0], POOL[1] - 60, 1.9))]))
EP.shot('makes_room', lines=['t5', 'w4'], pre=0.4, gap=0.6, post=0.6, **WELL, flow=1.0, cam=SW_CAM(2.75, 2.95),
        actors=[sw_w(eye=0.85, brows=-0.3, smile=0.7, look=(0.7, 0.1), tilt=0.06), sw_t(look=ease_look((0.1, -0.9), (-0.7, 0), 0.8, 1.6), eye=1, brows=-0.5, smile=0.1)])
EP.shot('duck', lines=['w5', 't6', 'w6'], pre=0.4, gap=0.4, post=0.7, music='playful', **WELL, flow=0.8, cam=SW_CAM(2.8, 3.0), sfx=[(12.2, 'splash')],
        actors=[sw_w(eye=0.8, brows=-0.2, smile=ease(0.3, 1.2, 4, 6), look=ease_look((0.1, -0.5), (0.7, 0.1), 3, 4)),
                sw_t(look=(-0.7, 0), eye=1, brows=-0.3, smile=ease(0.2, 1.3, 6, 7.5), tilt=lambda tl, d: 0.06 * math.sin(tl * 9) if tl > 8 else 0)])
EP.shot('little_bit', lines=['t7', 'w7'], pre=0.5, gap=0.6, post=0.9, music='calm', **WELL, flow=0.8, cam=SW_CAM(2.8, 3.0),
        actors=[sw_w(eye=0.8, brows=-0.4, smile=0.9, look=(0.7, 0.1), tilt=0.07), sw_t(look=ease_look((0, 0.9), (-0.7, 0), 2.8, 3.6), eye=0.95, brows=-0.8, smile=ease(-0.8, 0.5, 5, 6.5), head_dy=4)])

# ---- please show me
M_T, T_T = (390, 1700), (600, 1705)
EP.shot('home', lines=['n5'], pre=0.5, post=0.6, fade=True, **DRY, rays=0.35, sfx=[(0.4, 'footsteps')], cam=move((540, 1500, 1.4), (510, 1580, 1.7)),
        actors=[Actor('mithu', 'sit', at=M_T, look=lambda tl, d: (0.8, 0), eye=1, brows=ease(-0.2, -0.6, 3, 4), smile=0.2),
                Actor('tiger', 'walk', at=(1250, 1715), to=T_T, move=(0.4, 4.6), then='sit', tail_up=0.4, look=(-0.8, 0), brows=-0.6, eye=1.0, smile=0.4)])
EP.shot('ask', lines=['t8', 'm1', 't9'], pre=0.4, gap=0.5, post=0.8, music='wise', **DRY, rays=0.35, cam=move((500, 1590, 1.85), (500, 1590, 2.0)),
        actors=[Actor('mithu', 'sit', at=M_T, look=(0.8, -0.1), brows=ease(0, -0.6, 5.2, 6), eye=1, tilt=ease(0, -0.12, 5.2, 6), smile=ease(0.2, 1.2, 7.5, 9)),
                Actor('tiger', 'sit', at=T_T, look=(-0.8, 0.1), brows=-0.8, smile=0.5, eye=0.95, head_dy=5)])
MK = lambda tl: smooth((tl - 4.0) / 4.0)
DOOR = dict(set='door', tod='morning', tint=GOLD_TINT)
EP.shot('demo', lines=['n6'], pre=0.6, post=0.5, fade=True, music='playful', **DOOR, cam=move((540, 1330, 1.3), (540, 1450, 1.6)),
        props_back=[cat('mithu', 'rear', lambda tl, d: 440 + math.sin(tl * 11) * 9 * MK(tl) * (1 - MK(tl)) * 4, lambda tl, d: lerp(1640, SILL + 2, smooth((tl - 0.6) / 2.4)) - 14 * MK(tl),
                        lambda tl, d: lerp(0.95, 0.8, smooth((tl - 0.6) / 2.4)) * (1 - 0.72 * MK(tl)), wiggle=lambda tl, d: 1.0 if tl > 3.4 else 0.2,
                        paddle=lambda tl, d: 1.0 if tl > 0.6 else 0, show=lambda tl, d: 1 if MK(tl) < 0.985 else 0)],
        actors=[Actor('tiger', 'sit', at=(690, 1750), scale=0.8, look=(-0.8, 0.1), brows=-0.4, eye=1.0, tilt=lambda tl, d: 0.12 * smooth((tl - 2.5) / 1.0), smile=0.5)])
TY = lambda tl, d: lerp(1700, SILL + 6, smooth(tl / 1.3))
TSC = 1.02
EP.shot('stuck', lines=['n7'], pre=1.2, post=0.9, fade=True, **DOOR, cam=move((540, 1420, 1.7), (540, 1440, 1.95)), sfx=[(1.35, 'thud'), (4.6, 'wahwah')],
        props_back=[cat('tiger', 'rear', 540, TY, TSC, tail_on=False, wiggle=lambda tl, d: 1.0 if tl > 1.3 else 0.15, paddle=1.0)],
        props_front=[cat('tiger', 'rear', 540, TY, TSC, body_on=False, bent=True, wiggle=lambda tl, d: 1.0 if tl > 1.3 else 0.15)])
FALL = lambda tl, d: 1.45 * smooth((tl - 2.8) / 0.7)
EP.shot('laugh', lines=['n8'], pre=0.4, post=0.8, **DOOR, sfx=[(3.4, 'thud')], cam=move((480, 1460, 1.55), (480, 1470, 1.65)),
        props_back=[cat('tiger', 'rear', 540, SILL + 6, TSC, tail_on=False, wiggle=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 3), paddle=0.5)],
        props_front=[cat('tiger', 'rear', 540, SILL + 6, TSC, body_on=False, bent=True, wiggle=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 3)),
                     cat('mithu', 'sit', 265, lambda tl, d: 1740 - abs(math.sin(tl * 9)) * 10 * (1 if tl < 2.8 else 0), 0.95, rot=FALL, look=(0.8, -0.2), eye=0.12,
                         blink=False, smile=1.0, mouth=lambda tl, d: 0.45 + 0.4 * abs(math.sin(tl * 9)))])
EP.shot('climb_so_high', lines=['m2', 't10'], pre=0.6, gap=0.5, post=0.8, fade=True, card='That evening', music='home', **EVE, rays=0.4, cam=move((500, 1590, 1.8), (500, 1590, 1.95)),
        actors=[Actor('mithu', 'sit', at=M_T, look=(0.8, -0.1), eye=1, brows=-0.4, smile=1), Actor('tiger', 'sit', at=T_T, look=(-0.8, 0.1), eye=0.95, brows=-0.4, smile=1.2, tilt=ease(0, -0.08, 5, 6))])

# ---- what do they know?
EP.shot('tiger_asks', lines=['t11'], pre=0.5, post=2.0, fade=True, music='calm', **EVE, rays=0.3, cam=CT(1.8, 2.2), actors=[Ti(look=EYES, eye=1, brows=-0.4, smile=0.5, tilt=ease(0, 0.13, 2.4, 3.8))])
EP.shot('ask_them', lines=['w8'], pre=0.2, post=0.7, **EVE, rays=0.3, cam=CW(1.7, 2.0), actors=[Wh(look=EYES, eye=0.85, brows=-0.3, smile=1, tilt=0.06)])
NIGHT = dict(tod='night', **DRY)
EP.shot('too_big', lines=['t12'], pre=0.6, post=4.2, fade=True, music='home', **NIGHT, cam=move((510, 1755, 1.85), (520, 1660, 1.45), 3, 8),
        actors=[Wh(look=(0.7, 0.2), eye=0.75, smile=1.2, tilt=0.06), Ti(look=TO_L, eye=ease(0.85, 0.0, 4, 6.5), smile=1.1, tilt=ease(0, -0.12, 4.5, 6.5))])
story_end(EP, 't12')
EP.shot('end', lines=['w9'], pre=0.8, post=3.5, music='wise', **NIGHT, cam=move((540, 1340, 1.2), (540, 1310, 1.26)),
        actors=[Wh(look=EYES, eye=0.8, smile=1), Actor('tiger', 'curl', at=(660, 1890), scale=0.82, eye=0.0, smile=1)])

soften(EP, 'like_me')

# the 2:59 download copy: the bossy tail, the well, the duck and the door stay
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('like_me', 'where_from', 'come_with_me', 'climb_so_high', 'tiger_asks', 'ask_them', 'elsewhere', 'proud'),
               hold={'too_big': 2.2, 'end': 1.8})
