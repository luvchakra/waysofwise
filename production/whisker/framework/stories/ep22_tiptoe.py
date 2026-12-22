"""Episode 22: The Great Sunny Spot Fight (was: Who Stands on Tiptoe Cannot Stand Long) (ego). Remade 2026-12-22 like season 1: Tiger wins a fight with
Megh and gets a tummy ache, Whisker was once right for nine whole days. Voices: ElevenLabs (tts='eleven').
Episode-only pieces live here (no shared framework changes): the sunny wall-top set ('wall'), Tiger's kinked tail
(wraps art._tail for the TIGER palette), Bruno on tiptoe / toppling into the dustbin, the new cream cat ('naya'),
a flying pigeon, potato peel, and the sounds clang, flap, purr."""
import numpy as np
from whisker.engine import *
from whisker.remake import *
import whisker.engine as _eng
import whisker.art as _art
from whisker import score as _sc

S = SPOTS
EP = Episode(
    id='ep22', title='The Great Sunny Spot Fight',
    nugget="Scooch over! There's room for two.",
    source='Tao Te Ching, chapter 24', tod='morning', rain=False, seed=22, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', "[playful] This is Bruno. And he's standing on the very tips of his toes."),
    ('b0', 'bruno', "[straining] I'm... ENORMOUS."),
    ('co2', 'narrator', "[whispers] Uh oh. He's wobbling. [excited] Any second now, something's going to go very, very wrong. [playful] Three... two..."),
    ('n1', 'narrator', '[warmly] Up on the wall, there was one lovely sunny spot. And one morning, two cats got there at exactly the same time.'),
    ('t1', 'tiger', '[cross] I was here first!'),
    ('m1', 'megh', "[cross] No, you weren't! I was!"),
    ('n2', 'narrator', "[softly] Now, there was room for two. But something hot and prickly had got into Tiger's tummy."),
    ('t2', 'tiger', "[shouting] It's MINE!"),
    ('m2', 'megh', '[hurt] Fine. Keep it.'),
    ('n3', 'narrator', "[softly] So Tiger won. He had the whole sunny spot, all to himself. [sad] And do you know what? It wasn't very warm."),
    ('n4', 'narrator', "[sad] The next day, Megh didn't come. And the day after that, she didn't come either."),
    ('t3', 'tiger', "[grumpy] I WAS first, Whisker. So I'm right."),
    ('w1', 'whisker', '[gently] Maybe you are.'),
    ('t4', 'tiger', '[sad] Then why does my tummy hurt?'),
    ('w2', 'whisker', '[thoughtful] My friend and I had a race once. And we argued about who won. [softly] I was right, you know. [amused] I was right, all by myself, for nine whole days.'),
    ('t5', 'tiger', '[curious] Was it nice, being right?'),
    ('w3', 'whisker', '[softly] No. It was very, very quiet.'),
    ('n5', 'narrator', '[playful] And just then, along came Bruno. He wanted a new cat to think he was big. So up he went, on the tips of his toes.'),
    ('b1', 'bruno', "[straining] I'm always... this tall."),
    ('n6', 'narrator', '[playful] He held it. And he held it. [whispers] And he wobbled.'),
    ('n7', 'narrator', '[playful] And then a pigeon flew past. [excited] And Bruno fell in the dustbin!'),
    ('b2', 'bruno', '[embarrassed] I meant to do that.'),
    ('t6', 'tiger', "[giggles] Oh, Bruno! [thoughtful] Whisker? [softly] I think I'm on my tiptoes too."),
    ('w4', 'whisker', '[softly] I know. Do your toes hurt?'),
    ('t7', 'tiger', '[voice breaking] Yes. I miss her.'),
    ('w5', 'whisker', "[warmly] Then come down, Tiger. You don't have to be big. [softly] Not with me, and not with Megh."),
    ('n8', 'narrator', '[softly] So the next morning, Tiger lay down on the sunny spot. Only on the very edge. And he waited. And he waited.'),
    ('n9', 'narrator', '[whispers] And then, two grey ears came up over the wall.'),
    ('t8', 'tiger', "[nervous] Megh? I don't know who was first. I just wanted to win. [softly] I'm sorry."),
    ('m3', 'megh', '[softly] I missed you, you silly thing.'),
    ('n10', 'narrator', '[warmly] And she lay down, right beside him. And there was room for two. [softly] There always had been.'),
    ('t9', 'tiger', '[curious] Did you ever have a fight with your friend? [softly] Who said sorry first?'),
    ('w6', 'whisker', "[warmly] Saying sorry is hard. I think it's one of the bravest things there is."),
    ('t10', 'tiger', "[sleepy] It's so much warmer with two. [giggles softly] But I was first."),
    ('w7', 'whisker', '[warmly] If you miss somebody, little one, [softly] go and tell them. They might be missing you too.'),
])


# ================================================================== Tiger's kinked tail (from story 15 on)
_orig_tail = _art._tail


def _bez(p0, p1, p2, p3, n=12):
    out = []
    for i in range(n + 1):
        u = i / n
        a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def _tail_kink(ctx, P, pts, width, s):
    if P is not TIGER:
        return _orig_tail(ctx, P, pts, width, s)
    line = _bez(*pts[0:4])
    if len(pts) > 4:
        line += _bez(*pts[3:7])[1:]
    k = int(len(line) * 0.64)
    kx, ky = line[k]
    ca, sa = math.cos(1.05), math.sin(1.05)
    bent = line[:k + 1]
    for px, py in line[k + 1:]:
        dx, dy = px - kx, py - ky
        bent.append((kx + (dx * ca - dy * sa) * 0.9, ky + (dx * sa + dy * ca) * 0.9))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_MITER)
    for col, w, dash in ((P['line'], width + 8 * s, None), (P['body'], width, None), (P['stripe'], width * 0.9, [10 * s, 18 * s])):
        ctx.move_to(*bent[0])
        for p in bent[1:]:
            ctx.line_to(*p)
        if dash:
            ctx.set_dash(dash)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
        ctx.set_dash([])
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)


_art._tail = _tail_kink

# ================================================================== new cat from the next lane
NAYA = dict(body='#f1e0c2', shade='#d6bd96', light='#fff6e4', white='#fff8ea', eye='#5aa0e0', ear='#8a6450',
            stripe=None, notch=False, eye_size=1.1, head=1.0, line=(0.26, 0.18, 0.14))
CAST['naya'] = dict(pal=NAYA, voice='naya', size=0.86, sub='#ffeccc')

# ================================================================== the wall-top set
WY = 1340                 # where paws rest on the wall top
SX0, SX1 = 250, 850       # the sunny spot


def _houses(ctx, t):
    rnd = random.Random(22)
    x = -240
    while x < 1320:                                   # far, hazy skyline
        w, h = rnd.uniform(90, 190), rnd.uniform(140, 380)
        ctx.rectangle(x, 1200 - h, w, h + 300)
        setc(ctx, mix('#b7c7e0', '#f0dfcc', rnd.random() * 0.5), 0.92)
        ctx.fill()
        if rnd.random() < 0.45:
            ctx.rectangle(x + w * 0.3, 1200 - h - 34, 44, 34)
            setc(ctx, '#8f9fb8', 0.9)
            ctx.fill()
        x += w + rnd.uniform(-12, 16)
    ctx.rectangle(-300, 700, 1700, 800)
    ctx.set_source(lin_grad(0, 760, 0, 1240, [(0, (1, 0.95, 0.85, 0)), (1, (1, 0.93, 0.8, 0.6))]))
    ctx.fill()
    for hx, top, w, col in ((-200, 1030, 380, '#e8b48c'), (210, 1110, 270, '#9cc4bd'), (500, 1050, 260, '#f0d08a'),
                            (780, 990, 480, '#e39a86')):   # near houses
        ctx.rectangle(hx, top, w, 500)
        ctx.set_source(lin_grad(0, top, 0, top + 330, [(0, hexc(col)), (1, mix(col, '#6a4a5a', 0.35))]))
        ctx.fill_preserve()
        setc(ctx, LINE, 0.55)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.rectangle(hx - 6, top - 14, w + 12, 18)
        fill_stroke(ctx, mix(col, '#ffffff', 0.4), 3, mix(LINE + (1,), col, 0.4))
        n = int(w // 120)
        for k in range(n):
            wx = hx + (k + 0.5) * w / n - 30
            ctx.rectangle(wx, top + 60, 60, 84)
            fill_stroke(ctx, '#3d4a66', 3)
            for sx in (wx - 26, wx + 60):
                ctx.rectangle(sx, top + 60, 26, 84)
                fill_stroke(ctx, mix(col, '#2f6a6a', 0.6), 2.5)
    ctx.rectangle(560, 968, 84, 82)                   # water tank
    ctx.set_source(lin_grad(560, 0, 644, 0, [(0, hexc('#20242c')), (0.4, hexc('#4a5262')), (1, hexc('#15181e'))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.rectangle(552, 958, 100, 14)
    fill_stroke(ctx, '#2a2f3a', 3)
    setc(ctx, LINE, 0.8)                              # antenna
    ctx.set_line_width(3)
    ctx.move_to(960, 990)
    ctx.line_to(960, 850)
    for yy in (862, 884, 906):
        ctx.move_to(930, yy)
        ctx.line_to(990, yy)
    ctx.stroke()
    ctx.move_to(-40, 1000)                            # washing line
    ctx.curve_to(60, 1040, 180, 1070, 300, 1088)
    setc(ctx, LINE, 0.7)
    ctx.set_line_width(2)
    ctx.stroke()
    for k, col in enumerate(('#e25a6a', '#f3e9d6', '#4a8ad0', '#f2b33a')):
        cx = 10 + k * 68
        cy = 1016 + k * 19
        sw = math.sin(t * 1.3 + k) * 5
        poly(ctx, [(cx, cy), (cx + 48, cy + 13), (cx + 44 + sw, cy + 82), (cx - 4 + sw, cy + 68)])
        fill_stroke(ctx, col, 2.5)


def _wall(ctx, t, sun=1.0):
    rnd = random.Random(73)
    y0 = WY + 30
    ctx.rectangle(-300, y0, 1700, 1000)
    setc(ctx, '#6e3a2a')
    ctx.fill()
    bh, bw, row, yy = 50, 112, 0, y0
    while yy < 2160:
        xx = -300 - (bw / 2 if row % 2 else 0)
        while xx < 1400:
            ctx.rectangle(xx + 3, yy + 3, bw - 6, bh - 6)
            setc(ctx, mix('#b25c3c', rnd.choice(['#c9774e', '#9a4a32', '#b9603f', '#a55236']), rnd.random()))
            ctx.fill()
            xx += bw
        yy += bh
        row += 1
    ctx.rectangle(-300, y0, 1700, 1000)
    ctx.set_source(lin_grad(0, y0, 0, 1960, [(0, (0.1, 0.04, 0.1, 0.05)), (1, (0.1, 0.04, 0.1, 0.6))]))
    ctx.fill()
    if sun > 0:                                       # warm light spilling down the bricks
        poly(ctx, [(SX0 + 10, y0), (SX1 - 10, y0), (SX1 + 60, y0 + 380), (SX0 - 60, y0 + 380)])
        ctx.set_source(lin_grad(0, y0, 0, y0 + 380, [(0, (1, 0.8, 0.4, 0.34 * sun)), (1, (1, 0.8, 0.4, 0))]))
        ctx.fill()
    # top surface and front lip
    ctx.rectangle(-300, WY - 34, 1700, 44)
    ctx.set_source(lin_grad(0, WY - 34, 0, WY + 10, [(0, hexc('#cdb898')), (1, hexc('#e9d8ba'))]))
    ctx.fill()
    ctx.save()
    ctx.rectangle(-300, WY - 34, 1700, 44)
    ctx.clip()
    if sun > 0:
        ctx.save()
        ctx.translate((SX0 + SX1) / 2, WY - 12)
        ctx.scale((SX1 - SX0) / 2 + 30, 34)
        ctx.set_source(rad_grad(0, 0, 0.2, 1, [(0, (1, 0.86, 0.38, min(1, 0.95 * sun))), (0.75, (1, 0.84, 0.4, min(1, 0.8 * sun))), (1, (1, 0.84, 0.4, 0))]))
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.fill()
        ctx.restore()
    ctx.restore()
    ctx.rectangle(-300, WY + 10, 1700, 22)
    ctx.set_source(lin_grad(0, WY + 10, 0, WY + 32, [(0, hexc('#b89c78')), (1, hexc('#8c7256'))]))
    ctx.fill()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    for yy in (WY - 34, WY + 10, WY + 32):
        ctx.move_to(-300, yy)
        ctx.line_to(1400, yy)
        ctx.stroke()
    setc(ctx, LINE, 0.4)
    ctx.set_line_width(2)
    for k in range(-2, 9):
        ctx.move_to(40 + k * 170, WY + 10)
        ctx.line_to(40 + k * 170, WY + 32)
        ctx.stroke()
    # drainpipe on the wall face
    px = 1010
    ctx.rectangle(px - 15, WY - 52, 30, 1000)
    ctx.set_source(lin_grad(px - 15, 0, px + 15, 0, [(0, hexc('#566068')), (0.4, hexc('#b2bcc4')), (1, hexc('#454d55'))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    ctx.rectangle(px - 21, WY - 62, 42, 16)
    fill_stroke(ctx, '#7a848c', 3.5)
    for yy in (WY + 120, WY + 380):
        ctx.rectangle(px - 24, yy, 48, 14)
        fill_stroke(ctx, '#6c7680', 3)
    # tulsi pot at the far left
    for k in range(9):
        a = -2.4 + k * 0.42
        setc(ctx, mix('#3f8a4a', '#7fc060', (k % 3) / 2))
        ellipse(ctx, 96 + math.cos(a) * 34 + math.sin(t * 1.1 + k) * 2, WY - 104 + math.sin(a) * 40 - 20, 20, 30)
        ctx.fill()
    poly(ctx, [(52, WY - 96), (140, WY - 96), (128, WY - 12), (64, WY - 12)])
    fill_stroke(ctx, '#c86a42', 4)
    ctx.rectangle(46, WY - 106, 100, 18)
    fill_stroke(ctx, '#d98054', 4)


def _shaft(ctx, t, sun=1.0):
    if sun <= 0:
        return
    poly(ctx, [(SX0, WY - 10), (SX1, WY - 10), (SX1 - 620, -300), (SX0 - 500, -300)])
    ctx.set_source(lin_grad(0, -300, 0, WY, [(0, (1, 0.9, 0.6, 0)), (0.5, (1, 0.9, 0.6, 0.07 * sun)), (1, (1, 0.86, 0.5, 0.2 * sun))]))
    ctx.fill()
    rnd = random.Random(5)
    for _ in range(22):
        u = (rnd.random() + t * rnd.uniform(0.01, 0.03)) % 1
        v = rnd.random()
        yy = lerp(700, WY - 20, u)
        k = (WY - 10 - yy) / (WY + 290)
        xx = lerp(SX0, SX1, v) - k * 560 + math.sin(t * 0.7 + v * 20) * 10
        setc(ctx, (1, 0.95, 0.75, 0.55 * sun * (0.5 + 0.5 * math.sin(t * 2 + v * 40))))
        ellipse(ctx, xx, yy, 3, 3)
        ctx.fill()


_orig_draw_set = _eng.draw_set


def _draw_set(ctx, ep, s, tl, tg):
    if s.set != 'wall':
        return _orig_draw_set(ctx, ep, s, tl, tg)
    kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
    back, front = kw.pop('props_back', ()), kw.pop('props_front', ())
    sun = kw.get('sun', 1.0)
    sky(ctx, tg, 'morning')
    _houses(ctx, tg)
    for a in s.actors:
        if getattr(a, 'behind', None) and a.behind(tl):
            a.draw(ctx, tl, tg, s.dur, ep)
    _wall(ctx, tg, sun)
    draw_props(ctx, back, tl, tg, s.dur)
    for a in s.actors:
        if not (getattr(a, 'behind', None) and a.behind(tl)):
            a.draw(ctx, tl, tg, s.dur, ep)
    draw_props(ctx, front, tl, tg, s.dur)
    _shaft(ctx, tg, sun)


_eng.draw_set = _draw_set


class Path(Actor):
    """Actor whose place and pose come from fn(tl, d) -> (x, y, pose). behind(tl) -> drawn behind the wall."""
    def __init__(self, char, fn, behind=None, **kw):
        super().__init__(char, 'sit', **kw)
        self.fn, self.behind = fn, behind

    def draw(self, ctx, tl, tg, d, ep):
        x, y, self.pose = self.fn(tl, d)
        self.at = (x, y)
        super().draw(ctx, tl, tg, d, ep)


# ================================================================== episode props
def cat_tiptoe(ctx, P, x, y, s, t=0.0, tip=1.0, wob=0.0, rot=0.0, puff=1.0, eye=1.0, look=(0.8, -0.2), brows=0.0,
               smile=0.0, clip_bin=False):
    """Side-view cat facing right, up on the tips of all four toes. (x, y) = ground under the feet; rot tips him over."""
    lift = 46 * tip
    rot = rot + math.sin(t * 9) * 0.035 * wob + math.sin(t * 23) * 0.012 * wob
    ctx.save()
    if clip_bin:                               # while falling: nothing shows below the bin rim on the bin side
        ctx.rectangle(-600, -600, 2400, 600 + BIN_TOP)
        ctx.rectangle(BIN[0] + 66, -600, 2000, 3000)
        ctx.clip()
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    L = P['line']

    def leg(lx, col, k):
        a = math.sin(t * 21 + k * 2) * 0.05 * wob
        ctx.save()
        ctx.translate(lx, -100 - lift)
        ctx.rotate(a)
        ln = 92 + lift
        ctx.move_to(-13, 0)
        ctx.line_to(-8 + 3 * tip, ln - 12)
        ctx.curve_to(-8 + 3 * tip, ln + 2, 14 - 4 * tip, ln + 2, 12 - 4 * tip, ln - 10)
        ctx.line_to(13, 0)
        ctx.close_path()
        fill_stroke(ctx, col, 4, L)
        ctx.restore()

    for k, lx in enumerate((-50, 65)):
        leg(lx, P['shade'], k)
    # fluffed-up tail, straight up
    tw = math.sin(t * 6) * 6 * wob
    tp = [(-95, -120 - lift), (-150, -150 - lift), (-158 + tw, -250 - lift), (-128 + tw, -330 - lift * 0.6)]
    _orig_tail(ctx, P, tp, 24 + 20 * puff, 1)
    if puff > 0.3:
        setc(ctx, P['light'])
        ctx.set_line_width(4)
        for k in range(7):
            u = 0.25 + k * 0.11
            bx, by = _bez(*tp, n=20)[int(u * 20)]
            for sd in (-1, 1):
                ctx.move_to(bx + sd * (14 + 8 * puff), by)
                ctx.line_to(bx + sd * (26 + 14 * puff), by - 12)
                ctx.stroke()
    shapes = [lambda: ellipse(ctx, 0, -125 - lift, 108, 52), lambda: ellipse(ctx, 62, -136 - lift - 6 * puff, 56 + 12 * puff, 52 + 14 * puff)]
    for f in shapes:
        f()
        setc(ctx, L)
        ctx.set_line_width(8)
        ctx.stroke()
    for f in shapes:
        f()
        setc(ctx, P['body'])
        ctx.fill()
    ctx.save()
    shapes[0]()
    ctx.clip()
    setc(ctx, P['shade'])
    ellipse(ctx, 0, -70 - lift, 120, 30)
    ctx.fill()
    ctx.restore()
    setc(ctx, P['light'])
    ellipse(ctx, 78, -128 - lift, 30, 34)
    ctx.fill()
    for k, lx in enumerate((-60, 55)):
        leg(lx, P['body'], k + 2)
    ctx.restore()
    hx0, hy0 = 116 * s, -(182 + lift + 10 * puff) * s
    hx = x + hx0 * math.cos(rot) - hy0 * math.sin(rot)
    hy = y + hx0 * math.sin(rot) + hy0 * math.cos(rot)
    draw_head(ctx, P, hx, hy, s * 0.92, eye, look, 0.0, tilt=rot + 0.02, mood='alert', brows=brows, smile=smile)
    ctx.restore()


BIN = (150, 1360)
BIN_S = 0.75
BIN_TOP = BIN[1] - 190 * BIN_S


def bruno_tip(ctx, x, y, s=1.0, t=0.0, **k):
    cat_tiptoe(ctx, BRUNO, x, y, s, t, **k)


def binfront(ctx, x, y, s=1.0, t=0.0):
    dustbin(ctx, x, y, s)


def legs_up(ctx, x, y, s=1.0, t=0.0, kick=1.0):
    """Hind legs and tail sticking out of the bin, kicking. (x, y) = middle of the bin's rim."""
    P = BRUNO
    _orig_tail(ctx, P, [(x + 34 * s, y + 20 * s), (x + 60 * s, y - 40 * s), (x + 84 * s + math.sin(t * 7) * 10 * s * kick, y - 90 * s),
                        (x + 70 * s, y - 130 * s)], 22 * s, s)
    for k, lx in enumerate((-26, 14)):
        a = math.sin(t * 13 + k * 2.4) * 0.38 * kick + (k - 0.5) * 0.3
        ctx.save()
        ctx.translate(x + lx * s, y + 26 * s)
        ctx.rotate(a)
        ctx.scale(s, s)
        ctx.move_to(-13, 0)
        ctx.line_to(-11, -112)
        ctx.curve_to(-11, -128, 22, -128, 18, -112)
        ctx.line_to(13, 0)
        ctx.close_path()
        fill_stroke(ctx, P['shade'] if k == 0 else P['body'], 4, P['line'])
        ellipse(ctx, 4, -116, 9, 6)
        setc(ctx, '#c9a08a')
        ctx.fill()
        ctx.restore()


def peel(ctx, x, y, s=1.0, t=0.0, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    for col, w in ((LINE, 15), ('#b98a52', 10), ('#f2e0b4', 4)):
        ctx.move_to(-34, 6)
        ctx.curve_to(-22, -22, 0, -20, 4, 0)
        ctx.curve_to(8, 18, 30, 12, 38, -8)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    ctx.restore()


def bruno_head(ctx, x, y, s=1.0, t=0.0, eye=0.8, look=(0.4, 0.6), brows=0.0, shake=0.0, tilt=0.0):
    draw_head(ctx, BRUNO, x + math.sin(t * 30) * 9 * shake, y, s, eye, look, 0.0, tilt=tilt + math.sin(t * 30) * 0.1 * shake,
              brows=brows, mood='calm')


def flybird(ctx, x, y, s=1.0, t=0.0):
    """Pigeon flying left."""
    fl = math.sin(t * 24)
    ctx.save()
    ctx.translate(x, y + math.sin(t * 12) * 5)
    ctx.scale(s, s)
    poly(ctx, [(30, -4), (72, -14), (70, 10), (30, 8)])
    fill_stroke(ctx, '#6d7686', 3)
    poly(ctx, [(-10, -4), (28, -4), (34 + 14 * fl, 8 + 70 * fl), (4, 6 + 40 * fl)])       # far wing
    fill_stroke(ctx, '#7c8596', 3)
    ellipse(ctx, 0, 0, 44, 20)
    fill_stroke(ctx, '#9aa3b2', 3.5)
    ellipse(ctx, -40, -10, 15, 14)
    fill_stroke(ctx, '#8590a2', 3.5)
    setc(ctx, '#4fa07a', 0.7)
    ellipse(ctx, -30, -2, 10, 8)
    ctx.fill()
    poly(ctx, [(-54, -10), (-68, -6), (-54, -3)])
    fill_stroke(ctx, '#e0a040', 2)
    setc(ctx, '#1a1418')
    ellipse(ctx, -44, -13, 2.6, 2.6)
    ctx.fill()
    poly(ctx, [(-14, -6), (26, -6), (40 + 10 * fl, -10 - 78 * fl), (2, -8 - 46 * fl)])     # near wing
    fill_stroke(ctx, '#b4bcc9', 3.5)
    ctx.restore()


def prickle(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """The hot, prickly feeling in Tiger's chest."""
    if a <= 0.01:
        return
    pu = 0.75 + 0.25 * math.sin(t * 7)
    ctx.set_source(rad_grad(x, y, 2, 74 * s, [(0, (1, 0.25, 0.1, 0.75 * a * pu)), (0.5, (1, 0.3, 0.1, 0.35 * a * pu)), (1, (1, 0.3, 0.1, 0))]))
    ctx.arc(x, y, 74 * s, 0, math.tau)
    ctx.fill()
    setc(ctx, (1, 0.35, 0.12, 0.9 * a))
    ctx.set_line_width(5 * s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(9):
        an = k * math.tau / 9 + t * 0.8
        r0, r1 = 40 * s, (58 + 14 * math.sin(t * 9 + k * 1.7)) * s
        ctx.move_to(x + math.cos(an) * r0, y + math.sin(an) * r0)
        ctx.line_to(x + math.cos(an) * r1, y + math.sin(an) * r1)
        ctx.stroke()


def paws(ctx, x, y, s=1.0, t=0.0):
    for dx in (-34, 34):
        ellipse(ctx, x + dx * s, y, 22 * s, 12 * s)
        fill_stroke(ctx, MEGH['white'], 3.5, MEGH['line'])


def zzz(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Little hearts of warmth drifting up (purr)."""
    for k in range(3):
        u = (t * 0.28 + k / 3) % 1
        al = a * math.sin(u * math.pi)
        if al <= 0.02:
            continue
        cx, cy, r = x + math.sin(u * 5 + k) * 22 * s, y - u * 170 * s, (9 + 5 * u) * s
        ctx.move_to(cx, cy + r)
        ctx.curve_to(cx - 2.2 * r, cy - 0.6 * r, cx - 0.8 * r, cy - 1.9 * r, cx, cy - 0.7 * r)
        ctx.curve_to(cx + 0.8 * r, cy - 1.9 * r, cx + 2.2 * r, cy - 0.6 * r, cx, cy + r)
        setc(ctx, (1, 0.62, 0.55, 0.85 * al))
        ctx.fill()


PROPS.update(bruno_tip=bruno_tip, binfront=binfront, legs_up=legs_up, peel=peel, bruno_head=bruno_head, flybird=flybird,
             prickle=prickle, paws=paws, zzz=zzz)

# ================================================================== episode sounds
if not getattr(_sc.Mix, '_ep22', False):
    _orig_sfx = _sc.Mix.sfx_at

    def _sfx(self, t, name):
        SR = _sc.SR
        if name == 'clang':
            m = int(1.4 * SR)
            tm = np.arange(m) / SR
            s = sum(np.sin(2 * np.pi * f * tm + k) * np.exp(-tm * (4 + k * 1.5)) / (1 + k * 0.5)
                    for k, f in enumerate((212, 487, 731, 1190, 1764)))
            s += _sc.lp(self.rng.standard_normal(m), 3000) * np.exp(-tm * 16) * 1.5
            self.add(self.sfx, t, s, 0.13)
            self.add(self.sfx, t + 0.34, s[:m // 2] * 0.5, 0.13)
        elif name == 'flap':
            for k in range(7):
                m = int(0.09 * SR)
                tm = np.arange(m) / SR
                self.add(self.sfx, t + k * 0.13, _sc.lp(self.rng.standard_normal(m), 1500) * np.sin(np.pi * tm / 0.09) ** 2,
                         0.16 * math.sin((k + 0.5) / 7 * math.pi))
        elif name == 'purr':
            m = int(6.0 * SR)
            tm = np.arange(m) / SR
            s = _sc.lp(self.rng.standard_normal(m), 240) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 24 * tm))) * \
                (0.6 + 0.4 * np.sin(2 * np.pi * 0.42 * tm)) * np.sin(np.pi * tm / 6.0) ** 0.7
            self.add(self.sfx, t, s, 0.5)
        else:
            _orig_sfx(self, t, name)

    _sc.Mix.sfx_at = _sfx
    _sc.Mix._ep22 = True

# ================================================================== staging
GOLD = (1.06, 0.99, 0.88)
COOL = (0.95, 0.99, 1.06)
DRY = dict(puddle_on=False, wet=0.35)
CS = 1.5                           # cat scale on the wall
G = WY - 10                        # paws on the wall
TX, MX = 430, 665                  # the quarrel
TE, ME = 388, 662                  # the making up: Tiger at the edge, Megh in the other half
W_AT, T_AT = (390, 1890), (620, 1895)


def P(name, x, y, sc, **k):
    return (name, x, y, sc, k)


def on(ch, pose, x, **k):
    return Actor(ch, pose, at=(x, G), scale=CS, **k)


def step(t0, a=0.0, b=1.0):
    return lambda tl, d: b if tl >= t0 else a


Wh = lambda **k: Actor('whisker', 'sit', at=W_AT, tail_side=-1, **k)
Ti = lambda **k: Actor('tiger', 'sit', at=T_AT, **k)
TWO = lambda z0=1.8, z1=1.95: move((510, 1755, z0), (510, 1750, z1))
CW = lambda k0=1.7, k1=2.0: close('whisker', W_AT, k0, k1)
CT = lambda k0=1.7, k1=2.0: close('tiger', T_AT, k0, k1)

# ---- Bruno on tiptoe (also the cold open)
BRX, BRY, BRS = 345, 1404, 0.66
NAYA_AT = (515, 1414)
B_WIDE = (400, 1290, 1.9)
naya = lambda **k: Actor('naya', 'sit', at=NAYA_AT, **k)
EP.shot('cold1', lines=['co1', 'b0'], pre=0.5, gap=0.4, post=0.6, **DRY, music='playful', cam=move((420, 1300, 1.7), (395, 1290, 2.0)), sfx=[(1.2, 'slide_up')],
        props_back=[P('bruno_tip', BRX, BRY, BRS, tip=ease(0, 1, 1.0, 2.6), puff=ease(0, 1, 2.4, 4.0), wob=ease(0, 0.4, 4, 7), smile=0.8, eye=0.7)],
        actors=[naya(look=(-0.8, -0.1), eye=0.75, tail=1.0)])
EP.shot('cliffhanger', lines=['co2'], pre=0.3, post=0.9, **DRY, music='tension', cam=move((395, 1290, 2.0), (380, 1275, 2.25)),
        props_back=[P('bruno_tip', BRX, BRY, BRS, tip=1, puff=1, wob=ease(0.4, 2.4), smile=ease(0.8, 0.0, 0.5, 2), eye=1.0, brows=ease(0, -0.9, 0.5, 2))],
        actors=[naya(look=(-0.8, -0.2), eye=0.8)])
intro_slot(EP, **DRY)
EP.shot('title', dur=4.2, set='wall', cam=move((540, 800, 1.02), (540, 980, 1.02)), music='intro', tint=GOLD)

# ---- one sunny spot, two cats
EP.shot('arrive', set='wall', lines=['n1'], pre=0.5, post=0.4, cam=move((550, 1030, 1.17), (550, 1130, 1.4), 0, 7), tint=GOLD, music='morning', sfx=[(4.2, 'footsteps')],
        actors=[Actor('tiger', 'walk', at=(-60, G), to=(TX, G), move=(4.0, 7.0), then='sit', scale=CS, tail_up=0.9, look=(0.7, 0), tail_side=-1),
                Actor('megh', 'walk', at=(1180, G), to=(MX, G), move=(4.0, 7.0), then='sit', scale=CS, tail_up=0.9, look=(-0.7, 0))])
EP.shot('quarrel', set='wall', lines=['t1', 'm1'], pre=0.3, gap=0.3, post=0.5, cam=move((552, 1110, 1.55), (552, 1100, 1.7)), tint=GOLD, music='tension',
        actors=[on('tiger', 'sit', TX, look=(0.8, -0.1), brows=0.9, smile=-0.8, mood='alert', tail_side=-1),
                on('megh', 'sit', MX, look=(-0.8, 0.1), brows=0.8, smile=-0.6)])
EP.shot('prickly', set='wall', lines=['n2', 't2'], pre=0.4, gap=0.3, post=0.5, cam=move((530, 1100, 1.6), (TX + 20, 1120, 2.0), 1.5, 5.0), tint=(1.1, 0.96, 0.86), sun=ease(1.0, 0.8),
        actors=[on('tiger', 'sit', TX, look=(0.8, 0.0), brows=ease(0.6, 1.0, 2.2, 4.2), smile=-1.2, mood='alert', fur_spiky=step(3.0), tail=2.0, tail_side=-1),
                on('megh', 'sit', MX, look=(-0.8, 0.1), brows=0.2, smile=-0.4)],
        props_front=[P('prickle', TX, G - 118, 1.0, a=ease(0, 1, 2.6, 4.0))])
EP.shot('keep_it', set='wall', lines=['m2'], pre=0.6, post=1.0, music='sad', cam=move((MX, 1120, 1.8), (MX, 1115, 2.0)), tint=GOLD,
        actors=[on('megh', 'sit', MX, look=ease_look((-0.7, 0.1), (0.4, 0.8), 1.4, 2.4), eye=ease(1, 0.6, 1, 2.2), **SAD)])

# ---- he won
EP.shot('alone', set='wall', lines=['n3'], pre=0.5, post=1.0, fade=True, cam=move((530, 1150, 1.6), (540, 1010, 1.05), 2.6, 8), tint=COOL, sun=ease(1.0, 0.55, 3.0, 8),
        actors=[on('tiger', 'curl', 540, eye=lambda tl, d: 0.25 if tl < 2.6 else 0.95, smile=ease(1.0, -0.8, 3.0, 5.5), brows=ease(0.2, -0.9, 3.5, 5.5),
                   head_lift=ease(0.0, 0.8, 4.4, 5.6), look=lambda tl, d: (0, 0) if tl < 4.8 else (math.sin((tl - 4.8) * 1.2) * 0.8, 0))])
EP.shot('days', set='wall', lines=['n4'], pre=0.3, post=0.9, cam=move((560, 1080, 1.25), (560, 1090, 1.4)), tint=COOL, sun=0.5, fade=True,
        actors=[on('tiger', 'sit', 480, look=ease_look((0.9, 0.0), (0.2, 0.8), 3.5, 5), tail=1.0, **SAD)])

# ---- being right
EP.shot('tummy', lines=['t3', 'w1', 't4'], pre=0.4, gap=0.6, post=0.6, fade=True, music='calm', **DRY, cam=TWO(1.8, 1.95),
        actors=[Wh(look=(0.7, 0.1), eye=0.8, brows=-0.4, smile=0.3), Ti(look=lambda tl, d: (-0.7, 0) if tl < 6.2 else (-0.2, 0.8), brows=ease(0.9, -0.9, 5, 6.4), smile=-1)])
EP.shot('race', lines=['w2'], pre=0.4, post=0.7, **DRY, cam=CW(1.7, 2.1), actors=[Wh(look=ease_look((0.5, 0.1), (-0.3, -0.5), 1.0, 2.4), eye=0.8, brows=-0.6, smile=ease(0.5, -0.2, 4, 7))])
EP.shot('very_quiet', lines=['t5', 'w3'], pre=0.2, gap=0.8, post=1.0, **DRY, cam=TWO(1.85, 2.05), actors=[Wh(look=ease_look((0.7, 0.1), (0.1, 0.7), 3, 4), eye=0.7, **SAD), Ti(look=(-0.7, 0), eye=1, brows=-0.6, smile=0)])

# ---- Bruno
EP.shot('tiptoe', lines=['n5', 'b1'], pre=0.4, gap=0.3, post=0.4, fade=True, cam=move((420, 1300, 1.6), B_WIDE, 2, 8), **DRY, music='playful', sfx=[(5.4, 'slide_up')],
        props_back=[P('bruno_tip', BRX, BRY, BRS, tip=ease(0, 1, 5.2, 7.0), puff=ease(0, 1, 6.6, 8.0), wob=ease(0, 0.4, 8, 11), smile=0.8, eye=0.7)],
        actors=[naya(look=(-0.8, -0.1), eye=0.75, tail=1.0)])
EP.shot('holding', lines=['n6'], pre=0.2, post=0.6, music='tension', cam=move(B_WIDE, (380, 1275, 2.2)), **DRY,
        props_back=[P('bruno_tip', BRX, BRY, BRS, tip=1, puff=1, wob=ease(0.4, 2.2), smile=ease(0.8, 0.0), eye=ease(0.7, 1.0), brows=ease(0, -0.9))],
        actors=[naya(look=(-0.8, -0.2), eye=0.6)])
def _legs(ctx, x, y, s=1.0, t=0.0, kick=1.0):
    """Hind legs and tail out of the bin, with proper round paws and pads."""
    P_ = BRUNO
    _orig_tail(ctx, P_, [(x + 34 * s, y + 20 * s), (x + 60 * s, y - 40 * s), (x + 84 * s + math.sin(t * 7) * 10 * s * kick, y - 90 * s),
                         (x + 70 * s, y - 130 * s)], 22 * s, s)
    for k, lx in enumerate((-30, 14)):
        ctx.save()
        ctx.translate(x + lx * s, y + 26 * s)
        ctx.rotate(math.sin(t * 13 + k * 2.4) * 0.3 * kick + (k - 0.6) * 0.3)
        ctx.scale(s, s)
        ctx.move_to(-15, 0)
        ctx.line_to(-12, -100)
        ctx.line_to(12, -100)
        ctx.line_to(15, 0)
        ctx.close_path()
        fill_stroke(ctx, P_['shade'] if k == 0 else P_['body'], 4, P_['line'])
        ellipse(ctx, 0, -112, 23, 21)
        fill_stroke(ctx, P_['shade'] if k == 0 else P_['body'], 4, P_['line'])
        setc(ctx, '#c9a08a')
        ellipse(ctx, 0, -106, 9, 7)
        ctx.fill()
        for tx, ty in ((-12, -117), (0, -122), (12, -117)):
            ellipse(ctx, tx, ty, 4, 4.5)
            ctx.fill()
        ctx.restore()


PROPS['legs_up'] = _legs
FF = 0.60                                    # he lands in the bin at this share of the shot
f1 = lambda d: FF * d
fk = lambda tl, d: min(max((tl - f1(d) + 0.7) / 0.7, 0), 1)


def _crash_cam(tl, d):
    a = 16 * math.exp(-(tl - f1(d)) * 3.5) if tl >= f1(d) else 0
    k = smooth(tl / d)
    return (lerp(390, 325, k) + math.sin(tl * 51) * a / 2, 1290 + math.cos(tl * 43) * a / 2, 1.9)


CRASH = FnCam(_crash_cam)
CRASH.by_hand = True                         # the dustbin has to stay in the picture
EP.shot('topple', lines=['n7'], pre=0.3, post=1.4, cam=CRASH, **DRY,
        props_back=[P('bruno_tip', lambda tl, d: lerp(BRX, 222, fk(tl, d) ** 1.5), lambda tl, d: lerp(BRY, BIN_TOP + 6, smooth(fk(tl, d))), BRS,
                      tip=1, puff=1, wob=lambda tl, d: 2.2 if fk(tl, d) <= 0 else 0, rot=lambda tl, d: -0.1 * smooth((tl - f1(d) + 1.3) / 0.6) - 2.2 * fk(tl, d) ** 2,
                      eye=1.0, brows=-0.9, look=lambda tl, d: (0.3, -0.9) if 1.2 < tl < f1(d) - 1 else (0.8, -0.2), clip_bin=True, show=lambda tl, d: 0 if tl >= f1(d) else 1),
                    P('legs_up', BIN[0], BIN_TOP, BRS, show=lambda tl, d: 1 if tl >= f1(d) else 0, kick=lambda tl, d: 1.0 if tl < f1(d) + 2 else 0.5),
                    P('binfront', BIN[0], BIN[1], BIN_S)],
        props_front=[P('flybird', lambda tl, d: lerp(760, -60, (tl - 0.9) / 2.6), lambda tl, d: 1130 - 30 * math.sin((tl - 0.8) * 1.2), 0.5, show=lambda tl, d: 1 if 0.9 < tl < 3.5 else 0)],
        actors=[naya(look=lambda tl, d: (-0.8, -0.5) if tl < f1(d) else (-0.9, 0.0), eye=lambda tl, d: 0.6 if tl < f1(d) else 1.0)])
_build = EP.build


def _with_fall():
    """The clang lands when Bruno does, whatever the voice's length."""
    ep = _build()
    s = next(x for x in ep.shots if x.name == 'topple')
    s.sfx = [(1.0, 'flap'), (f1(s.dur), 'clang'), (f1(s.dur), 'thud')]
    return ep


EP.build = _with_fall
HB = (BIN[0], BIN_TOP - 4)
EP.shot('meant_to', lines=['b2'], pre=1.7, post=1.1, cam=move((300, 1225, 2.0), (290, 1215, 2.2)), **DRY, sfx=[(1.0, 'plop')],
        props_back=[P('bruno_head', HB[0], lambda tl, d: HB[1] + 70 - 122 * smooth((tl - 0.5) / 1.1), 0.62, eye=0.8, look=lambda tl, d: (0.7, 0.1) if tl < 2.6 else (0.2, 0.7), brows=-0.8),
                    P('peel', HB[0] + 4, lambda tl, d: HB[1] + 20 - 122 * smooth((tl - 0.5) / 1.1), 0.62),
                    P('binfront', BIN[0], BIN[1], BIN_S)])

# ---- come down
EP.shot('me_too', lines=['t6'], pre=0.4, post=0.6, fade=True, music='calm', **DRY, cam=CT(1.7, 2.1),
        actors=[Ti(look=lambda tl, d: (-0.6, -0.3) if tl < 2.4 else ((-0.7, 0) if tl < 4.2 else (0, 0.8)), eye=0.95, brows=ease(-0.2, -0.9, 2.6, 4.5), smile=ease(1.3, -0.7, 2.4, 4.5))])
EP.shot('miss_her', lines=['w4', 't7'], pre=0.3, gap=0.7, post=0.9, music='sad', **DRY, cam=TWO(1.8, 2.0),
        actors=[Wh(look=(0.7, 0.1), eye=0.8, brows=-0.6, smile=0.4, tilt=0.06), Ti(look=ease_look((-0.7, 0.1), (0.1, 0.8), 3.4, 4.4), head_dx=shaky(0.7), **SAD)])
EP.shot('come_down', lines=['w5'], pre=0.4, post=0.8, music='home', **DRY, cam=CW(1.7, 2.05), actors=[Wh(look=(0.7, 0.1), eye=0.8, brows=-0.6, smile=0.9, tilt=0.08)])

# ---- just the edge
EP.shot('edge', set='wall', lines=['n8'], pre=0.4, post=0.8, cam=move((480, 1060, 1.15), (500, 1110, 1.4)), tint=GOLD, fade=True, music='morning', sfx=[(0.2, 'footsteps')],
        actors=[Actor('tiger', 'walk', at=(-60, G), to=(TE, G), move=(0.1, 3.2), then='curl', scale=CS, tail_up=0.6, eye=0.9, look=(0.6, 0.0), head_lift=0.3, brows=-0.6)])
RX = 782


def _rise(tl, d):
    if tl < 2.8:
        y = lerp(WY + 360, WY + 196, smooth((tl - 0.8) / 1.0))        # ears, then eyes, over the edge
    else:
        y = lerp(WY + 196, WY - 14, smooth((tl - 3.2) / 1.1))
    return (RX, y if tl < 4.4 else G, 'sit')


EP.shot('megh_back', set='wall', lines=['n9'], pre=0.3, post=1.6, cam=move((520, 1100, 1.4), (590, 1110, 1.45), 0.8, 5.0), tint=GOLD, music='reveal',
        actors=[on('tiger', 'curl', TE, eye=0.95, look=lambda tl, d: (-0.3, 0.3) if tl < 2.4 else (0.8, 0), head_lift=ease(0.3, 0.55, 2.2, 3), brows=-0.6),
                Path('megh', _rise, behind=lambda tl: tl < 4.4, scale=CS, look=(-0.8, 0.1), brows=-0.4, mood='alert')],
        props_front=[P('paws', RX, WY - 34, 1.1, show=lambda tl, d: 1 if 1.5 < tl < 3.7 else 0)])
EP.shot('sorry', set='wall', lines=['t8'], pre=0.4, post=0.8, cam=move((585, 1110, 1.45), (570, 1120, 1.6)), tint=GOLD, music='calm',
        actors=[on('tiger', 'curl', TE, eye=0.9, look=lambda tl, d: (0.7, 0.0) if tl < 3 or tl > 7 else (0, 0.6), head_lift=0.55, **SAD),
                on('megh', 'sit', RX, look=(-0.8, 0.2), brows=-0.4, smile=ease(-0.4, 0.5, 5, 8))])
EP.shot('missed_you', set='wall', lines=['m3'], pre=0.5, post=0.8, cam=move((RX - 20, 1120, 1.8), (RX - 20, 1115, 2.0)), tint=GOLD, music='home',
        actors=[on('megh', 'sit', RX, look=(-0.7, 0.1), eye=0.9, brows=-0.6, smile=ease(0.2, 1.1, 0.8, 2.2), tilt=-0.06)])
EP.shot('together', set='wall', lines=['n10'], pre=0.4, post=1.2, cam=move((560, 1110, 1.5), (520, 1130, 1.6), 2.5, 7.5), tint=GOLD, sun=ease(1.0, 1.25, 3.5, 7.5), sfx=[(5.6, 'purr')],
        actors=[on('tiger', 'curl', TE, eye=lambda tl, d: 0.85 if tl < 6.0 else 0.0, look=(0.6, 0.0), head_lift=ease(0.55, 0.0, 5.4, 6.4), smile=ease(0.3, 1.2, 2, 4)),
                Actor('megh', 'walk', at=(RX, G), to=(ME, G), move=(0.6, 2.8), then='curl', scale=CS, tail_up=0.5, eye=lambda tl, d: 0.8 if tl < 6.3 else 0.0, smile=ease(0.4, 1.1, 2, 4))])

# ---- the two of us
E2 = dict(tod='sunset', rays=0.3, **DRY)
EP.shot('tiger_asks', lines=['t9'], pre=0.5, post=2.0, fade=True, music='calm', **E2, cam=CT(1.7, 2.1), actors=[Ti(look=EYES, eye=1, brows=-0.4, smile=0.5, tilt=ease(0, 0.12, 2.4, 3.8))])
EP.shot('bravest', lines=['w6'], pre=0.2, post=0.7, **E2, cam=CW(1.7, 2.0), actors=[Wh(look=EYES, eye=0.85, brows=-0.4, smile=0.9, tilt=0.06)])
EP.shot('warmer', set='wall', lines=['t10'], pre=0.6, post=4.2, fade=True, music='home', cam=move((520, 1120, 1.55), (540, 1000, 1.1), 3, 8), tint=(1.08, 1.0, 0.86), sun=1.3,
        actors=[on('tiger', 'curl', TE, eye=ease(0.5, 0.0, 4, 6), smile=1.2, head_lift=ease(0.3, 0, 4, 6)), on('megh', 'curl', ME, eye=lambda tl, d: 0.6 if 5.2 < tl < 6.6 else 0.0, smile=1.0)])
story_end(EP, 't10')
EP.shot('end', set='wall', lines=['w7'], pre=0.8, post=3.5, cam=fixed(540, 940, 1.05), tint=(1.08, 1.0, 0.86), sun=1.3, music='wise',
        actors=[on('tiger', 'curl', TE, eye=0.0, smile=1.0), on('megh', 'curl', ME, eye=0.0, smile=1.0)], props_front=[P('zzz', 520, G - 150, 1.0, a=0.7)])

# the 2:59 download copy: the fight, the bin and the making up stay
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('days', 'holding', 'tiger_asks', 'bravest', 'keep_it', 'meant_to', 'come_down', 'very_quiet'),
               hold={'warmer': 2.2, 'end': 1.8})
