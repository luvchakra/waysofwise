"""Episode 11: Giving Without Holding On (expectations). Remade 2026-12-22 like ep01/ep02: Tiger dares to say that it
hurt, Whisker says sorry, and Tiger hears the quiet purr. Voices: ElevenLabs (tts='eleven').
Episode-only props (gold bottle cap, treasure pile, imagined string, thought bubble) live in this file."""
from whisker.engine import *
from whisker.remake import *

S = SPOTS
EP = Episode(
    id='ep11', title="What Is Whisker Hiding?",
    nugget="Some purrs hide deep inside. Listen!",
    nugget_sub='Some of us love very quietly. But we do love.',
    source='Tao Te Ching, chapters 2 and 51', tod='morning', rain=False, seed=11, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[warmly] Have you ever given somebody a present, and waited for their big, happy face? [softly] Tiger did.'),
    ('co2', 'tiger', "[excited] For you! It's the best thing I ever found!"),
    ('co3', 'whisker', '[sleepy] Hm? Oh. Thank you, Tiger.'),
    ('co4', 'tiger', "[hurt] That's... all?"),
    ('co5', 'narrator', "[whispers] Tiger's heart went crack. But Whisker was hiding something in the corner of his cardboard."),
    ('n1', 'narrator', '[warmly] It was a gold bottle cap, with a red star in the middle. Tiger had found it by the puddle, and it was the most beautiful thing in the whole neighbourhood.'),
    ('t1', 'tiger', "[excited] Whisker's going to love it. His eyes will go THIS big! He might even purr!"),
    ('n2', 'narrator', '[softly] But Whisker had been awake all night with a sore paw. He looked at the cap, he said thank you, and he fell fast asleep again.'),
    ('n3', 'narrator', '[amused] Tiger sat behind the dustbin, and he sulked so hard that even Bruno noticed.'),
    ('b1', 'bruno', "[gruffly] What's up with you, kid?"),
    ('t2', 'tiger', "[upset] I gave Whisker the best present in the whole world. [sad] And he didn't care."),
    ('b2', 'bruno', "[grunts] Hm. [softly] Nobody ever gave me a present. [gruffly] I'd be no good at it either. I wouldn't know what to do with my face."),
    ('t3', 'tiger', '[surprised] Really? [giggles] What would your face do?'),
    ('b3', 'bruno', "[embarrassed] Dunno. Nothing, probably. [quietly] But I'd keep it for ever."),
    ('n4', 'narrator', '[softly] That made Tiger think. And when the sun was going down, he went home.'),
    ('t4', 'tiger', "[nervous] Whisker? Can I tell you something? It's a bit of a sad thing."),
    ('w1', 'whisker', "[warmly] Of course. I'm awake now. Tell me."),
    ('t5', 'tiger', "[sad] When I gave you the star, I wanted you to be really, really happy. And you just went to sleep. [voice breaking] It felt like you didn't want it. Or me."),
    ('w2', 'whisker', "[softly] Oh, Tiger. I'm so sorry. [gently] My paw hurt all night, and I was so tired. But I should have told you. Thank you for telling me."),
    ('t6', 'tiger', "[softly] So you're not cross with me?"),
    ('w3', 'whisker', '[warmly] Cross? [softly] Move your tail a bit. I want to show you something.'),
    ('n5', 'narrator', '[whispers] And Whisker shifted over, just a little. And there in the corner... [in awe] a blue marble. A feather. A ribbon. A button. A tiny bell.'),
    ('t7', 'tiger', "[amazed] That's my marble. [in awe] And my feather! That's... everything I ever gave you."),
    ('w4', 'whisker', "[softly] Every single one. When you're out playing, and I miss you, I look at them. [warmly] And look what's on top."),
    ('t8', 'tiger', '[whispers] My star.'),
    ('w5', 'whisker', "[chuckles] I'm not very good at big happy faces. [softly] But inside, I was purring."),
    ('t9', 'tiger', '[giggles] Can I hear it?'),
    ('n6', 'narrator', "[softly] So Tiger put his ear on Whisker's side. And there it was. A big, slow, rumbly purr. It had been there all along."),
    ('t10', 'tiger', "[curious] Did you ever give somebody a present, and it didn't go how you wanted? [softly] Did it hurt a bit?"),
    ('w6', 'whisker', '[gently] Some of us love very quietly. But we do love.'),
    ('n7', 'narrator', '[amused] The next morning, Bruno found something shiny on his favourite step. And nobody there at all.'),
    ('b4', 'bruno', '[surprised] For me? Who... [softly] Huh.'),
    ('t11', 'tiger', "[whispers] Don't tell him it was me. [giggles] Look at his face!"),
    ('w7', 'whisker', "[warmly] Who would you like to surprise today, little one? [whispers] You don't even have to tell them it was you."),
])


# ---------------------------------------------------------------- episode props
def sparkle(ctx, x, y, r, a=1.0):
    if a <= 0.02 or r <= 0.2:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.set_source(rad_grad(0, 0, 0, r * 1.6, [(0, (1, 0.97, 0.75, 0.55 * a)), (1, (1, 0.9, 0.5, 0))]))
    ctx.arc(0, 0, r * 1.6, 0, 2 * math.pi)
    ctx.fill()
    for rot, k in ((0, 1.0), (math.pi / 4, 0.45)):
        ctx.save()
        ctx.rotate(rot)
        ctx.move_to(0, -r * k)
        for i in range(4):
            ang = i * math.pi / 2
            ctx.line_to(math.sin(ang) * r * k, -math.cos(ang) * r * k)
            ctx.line_to(math.sin(ang + math.pi / 4) * r * k * 0.16, -math.cos(ang + math.pi / 4) * r * k * 0.16)
        ctx.close_path()
        setc(ctx, (1, 1, 0.92, a))
        ctx.fill()
        ctx.restore()
    ctx.restore()


def cap(ctx, x, y, s=1.0, t=0.0, spark=1.0, a=1.0, glow=0.0):
    """Gold bottle cap with a red star, lying on the ground. (x, y) = ground centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if a < 1:
        ctx.push_group()
    if glow > 0:
        ctx.set_source(rad_grad(0, -10, 4, 90, [(0, (1, 0.85, 0.4, 0.55 * glow)), (1, (1, 0.8, 0.4, 0))]))
        ctx.arc(0, -10, 90, 0, 2 * math.pi)
        ctx.fill()
    setc(ctx, (0.1, 0.06, 0.04, 0.28))
    ellipse(ctx, 2, 1, 29, 9)
    ctx.fill()
    # crimped skirt
    n = 22
    ctx.new_path()
    for i in range(n * 2 + 1):
        ang = math.pi * 2 * i / (n * 2)
        r = 27 if i % 2 == 0 else 24.2
        px, py = math.cos(ang) * r, math.sin(ang) * r * 0.56 - 5
        ctx.line_to(px, py)
    ctx.close_path()
    fill_stroke(ctx, '#b07c1e', 2.4)
    ellipse(ctx, 0, -11, 23.5, 13)
    ctx.set_source(lin_grad(-22, -22, 22, 0, [(0, hexc('#fff0a0')), (0.45, hexc('#f6c63a')), (1, hexc('#d99a1c'))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(2.4)
    ctx.stroke()
    # red star
    ctx.save()
    ctx.translate(0, -11)
    ctx.scale(1, 0.56)
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        r = 14.5 if i % 2 == 0 else 6.2
        ctx.line_to(math.cos(ang) * r, math.sin(ang) * r)
    ctx.close_path()
    ctx.restore()
    fill_stroke(ctx, '#d62f26', 1.6, line=(0.45, 0.08, 0.06))
    # sheen
    ctx.set_source_rgba(1, 1, 1, 0.55)
    ellipse(ctx, -10, -16, 7, 2.6)
    ctx.fill()
    if a < 1:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(a)
    if spark > 0:
        for i, (dx, dy, ph, r) in enumerate(((-26, -30, 0.0, 15), (24, -24, 1.3, 11), (4, -42, 2.5, 13), (-34, -6, 3.6, 8))):
            tw = max(0.0, math.sin(t * 2.6 + ph)) ** 2
            sparkle(ctx, dx, dy, r * (0.5 + 0.7 * tw) * spark, tw * spark * a)
    ctx.restore()


def marble(ctx, x, y, s=1.0, t=0.0):
    r = 13 * s
    ctx.arc(x, y - r, r, 0, 2 * math.pi)
    ctx.set_source(rad_grad(x - r * 0.35, y - r * 1.35, r * 0.1, r * 1.25, [(0, hexc('#bfe4ff')), (0.45, hexc('#3f86e0')), (1, hexc('#173a8c'))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(2.2 * s)
    ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.5)
    ctx.set_line_width(2 * s)
    ctx.arc(x, y - r, r * 0.55, 3.6, 5.2)
    ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.9)
    ellipse(ctx, x - r * 0.4, y - r * 1.45, r * 0.2, r * 0.14)
    ctx.fill()


def ribbon(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for col, lw in ((LINE, 13), ('#d8405a', 9)):
        setc(ctx, col)
        ctx.set_line_width(lw)
        ctx.move_to(-52, -4)
        ctx.curve_to(-30, -30, -12, 10, 8, -8)
        ctx.curve_to(26, -24, 40, -2, 58, -12)
        ctx.stroke()
    ctx.set_source_rgba(1, 0.75, 0.8, 0.7)
    ctx.set_line_width(2.5)
    ctx.move_to(-48, -7)
    ctx.curve_to(-30, -30, -12, 8, 8, -11)
    ctx.stroke()
    ctx.restore()


def button(ctx, x, y, s=1.0, t=0.0):
    ellipse(ctx, x, y - 6 * s, 14 * s, 8 * s)
    fill_stroke(ctx, '#3f9a7a', 2.2 * s)
    ellipse(ctx, x, y - 6.5 * s, 9 * s, 5 * s)
    setc(ctx, '#2c7a5e')
    ctx.set_line_width(1.6 * s)
    ctx.stroke()
    setc(ctx, LINE)
    for dx in (-3.2, 3.2):
        ellipse(ctx, x + dx * s, y - 6.5 * s, 1.5 * s, 1.1 * s)
        ctx.fill()


def bell(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.arc(0, -12, 12, 0, 2 * math.pi)
    ctx.set_source(rad_grad(-4, -17, 1, 15, [(0, hexc('#f8fbff')), (0.5, hexc('#c2c8d2')), (1, hexc('#868d9a'))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(2.2)
    ctx.stroke()
    ctx.move_to(-9, -8)
    ctx.curve_to(-4, -4, 4, -4, 9, -8)
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.arc(0, -5.5, 1.8, 0, 2 * math.pi)
    ctx.fill()
    ctx.arc(0, -25, 3.4, 0, 2 * math.pi)
    ctx.set_line_width(2)
    ctx.stroke()
    ctx.restore()


def pile(ctx, x, y, s=1.0, t=0.0, spark=1.0, glow=0.0, lit=-1):
    """Whisker's keepsakes. (x, y) = ground centre. lit: index of the item to highlight (0..4), -1 none."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if glow > 0:
        ctx.set_source(rad_grad(0, -30, 10, 170, [(0, (1, 0.86, 0.5, 0.42 * glow)), (1, (1, 0.8, 0.4, 0))]))
        ctx.arc(0, -30, 170, 0, 2 * math.pi)
        ctx.fill()
    setc(ctx, (0.1, 0.06, 0.04, 0.22))
    ellipse(ctx, 0, 2, 78, 13)
    ctx.fill()
    spots = [(-52, 0), (34, -8), (0, -10), (56, 4), (-20, 10)]   # marble, feather, ribbon, button, bell
    if 0 <= lit < 5:
        lx, ly = spots[int(lit)]
        ctx.set_source(rad_grad(lx, ly - 14, 2, 46, [(0, (1, 0.96, 0.7, 0.75)), (1, (1, 0.9, 0.5, 0))]))
        ctx.arc(lx, ly - 14, 46, 0, 2 * math.pi)
        ctx.fill()
    ribbon(ctx, 0, -10, 1.0)
    PROPS['feather'](ctx, 34, -8, 0.62, t=0.4)
    marble(ctx, -52, 0, 1.15)
    button(ctx, 56, 4, 1.1)
    cap(ctx, 4, -14, 0.92, t=t, spark=spark)
    bell(ctx, -20, 10, 1.0)
    ctx.restore()


def string(ctx, x, y, s=1.0, t=0.0, x2=0.0, y2=0.0, a=1.0, pull=0.0):
    """An imagined gift with a string tied to it: glowing cap at (x, y), dotted string to (x2, y2)."""
    if a <= 0.01:
        return
    bob = math.sin(t * 1.7) * 5
    ctx.save()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    sag = 70 * (1 - pull)
    for col, lw, al in (((0.25, 0.1, 0.05), 9, 0.5 * a), ((1, 0.93, 0.8), 5, a)):
        ctx.set_source_rgba(*col, al)
        ctx.set_line_width(lw)
        ctx.set_dash([2, 15], -t * 14)
        ctx.move_to(x + 20 * s, y - 8 * s + bob)
        ctx.curve_to(x + (x2 - x) * 0.35, y + sag + bob, x + (x2 - x) * 0.7, y2 + sag, x2, y2)
        ctx.stroke()
    ctx.set_dash([])
    # little bow at the cap end
    ctx.set_source_rgba(1, 0.93, 0.8, a)
    ctx.set_line_width(4)
    for sx in (-1, 1):
        ctx.move_to(x + 20 * s, y - 8 * s + bob)
        ctx.curve_to(x + (20 + sx * 22) * s, y - 34 * s + bob, x + (20 + sx * 30) * s, y - 2 * s + bob, x + 20 * s, y - 8 * s + bob)
        ctx.stroke()
    ctx.restore()
    cap(ctx, x, y + bob, s, t=t, spark=a, a=a, glow=a)


def bubble(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Thought bubble rising from (x, y): Whisker, eyes wide, delighted."""
    if a <= 0.01:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.push_group()
    bob = math.sin(t * 1.5) * 4
    for dx, dy, r in ((6, -14, 7), (20, -40, 11), (40, -72, 15)):
        ctx.arc(dx, dy, r, 0, 2 * math.pi)
        fill_stroke(ctx, '#fffaf0', 2.5)
    cx, cy = 110, -200 + bob
    blobs = [(-78, 6, 62), (-30, -42, 70), (40, -40, 74), (88, 8, 60), (40, 50, 70), (-34, 48, 66), (0, 0, 90)]
    for dx, dy, r in blobs:
        ctx.new_sub_path()
        ctx.arc(cx + dx, cy + dy, r + 3, 0, 2 * math.pi)
    setc(ctx, LINE)
    ctx.fill()
    for dx, dy, r in blobs:
        ctx.new_sub_path()
        ctx.arc(cx + dx, cy + dy, r, 0, 2 * math.pi)
    setc(ctx, '#fffaf0')
    ctx.fill()
    draw_head(ctx, WHISKER, cx - 8, cy + 14, 0.62, eye_open=1.25, look=(0.3, 0.5), mouth=0.35, smile=1.0, mood='alert',
              brows=-0.4)
    for dx, dy, ph, r in ((-92, -52, 0.0, 16), (86, -62, 1.4, 20), (104, 34, 2.6, 13), (-98, 44, 3.4, 12)):
        tw = 0.45 + 0.55 * abs(math.sin(t * 3 + ph))
        sparkle(ctx, cx + dx, cy + dy, r * tw, 1.0)
    cap(ctx, cx + 62, cy + 74, 0.8, t=t, spark=0)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)
    ctx.restore()


PROPS.update(cap=cap, pile=pile, string=string, bubble=bubble)

# ---------------------------------------------------------------- staging
W_AT = (410, 1785)            # Whisker on the cardboard; his body hides the keepsakes
W_SHIFT = (322, 1790)         # after he shifts
PILE_AT = (506, 1772)
T_AT = (680, 1800)            # Tiger facing Whisker
CAP_AT = (575, 1815)          # where the gift is set down
SULK = (300, 1440)
B_AT = (520, 1470)
NOPUD = dict(puddle_on=False)
PIGEON = ('pigeon', 130, 1505, 0.8)
EVE = dict(tod='sunset', **NOPUD)


def W_CURL(at=W_AT, **k):
    return Actor('whisker', 'curl', at=at, **k)


def lookx(a, b, t0, t1, y=0.0):
    e = ease(a, b, t0, t1)
    return lambda tl, d: (e(tl, d), y)


def walk_xy(a, b, t0, t1):
    def f(i):
        return lambda tl, d: lerp(a[i], b[i], min(max((tl - t0) / max(t1 - t0, 1e-6), 0), 1))
    return f(0), f(1)

T_S = lambda **k: Actor('tiger', 'sit', at=T_AT, **k)
CAPP = ('cap', CAP_AT[0], CAP_AT[1], 0.9)
ct = lambda k0=1.9, k1=2.3: close('tiger', T_AT, k0, k1)
two = lambda z0=1.8, z1=1.95: move((540, 1650, z0), (540, 1650, z1))
SLEEP = dict(eye=0.0, head_lift=0.0)
WS = (380, 1785)
W_S = lambda **k: Actor('whisker', 'sit', at=WS, **k)
cw = lambda k0=1.9, k1=2.2: close('whisker', WS, k0, k1)

# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.2, **NOPUD, rays=0.35, music='calm', cam=move((560, 1640, 1.6), (590, 1650, 1.9)), props_back=[CAPP], actors=[W_CURL(**SLEEP), T_S(look=(-0.8, 0.3), eye=1.1, smile=1.2, tilt=giggle(0.06, 4))])
EP.shot('cold2', lines=['co2', 'co3'], pre=0.1, gap=0.4, post=0.3, **NOPUD, rays=0.35, cam=two(), props_back=[CAPP],
        actors=[W_CURL(eye=ease(0, 0.6, 2.8, 3.4), eye_open_r=ease(0, 0.6, 2.8, 3.4), look=(0.8, 0.2), head_lift=ease(0, 0.3, 2.6, 3.4)), T_S(look=(-0.8, 0.2), eye=1.15, smile=1.3, paw_raise=lambda tl, d: 0.5 + 0.4 * math.sin(tl * 7) if tl < 2.8 else 0)])
EP.shot('cold3', lines=['co4'], pre=0.3, post=0.3, **NOPUD, cam=ct(1.9, 2.3), props_back=[CAPP], actors=[T_S(look=(-0.7, 0.4), eye=1, brows=ease(-0.2, -1, 0.3, 1.4), smile=ease(0.3, -1.6, 0.3, 1.4))])
EP.shot('cliffhanger', lines=['co5'], pre=0.3, post=0.9, **NOPUD, sfx=[(2.6, 'sparkle')], cam=cuts((0, (540, 1650, 1.75), (540, 1650, 1.85)), (2.6, (470, 1690, 2.3), (460, 1695, 2.6))), props_back=[('pile', PILE_AT[0], PILE_AT[1], 0.72, dict(glow=ease(0, 1, 2.8, 4), spark=1.2))], actors=[W_CURL(**SLEEP), during(T_S(look=(-0.3, 0.8), eye=0.9, **SAD), 0, 2.6)])
intro_slot(EP, **NOPUD)
EP.shot('title', dur=4.2, cam=move((540, 760, 1.02), (540, 940, 1.02)), music='intro', **NOPUD, rays=0.35, props_back=[PIGEON], actors=[W_CURL()])

# ---- the best present in the world
FIND = (700, 1790)
EP.shot('find', lines=['n1'], pre=0.4, post=0.3, music='morning', rays=0.4, mud=0.35, fade=True, sfx=[(3.0, 'sparkle')], cam=move((590, 1620, 1.5), (640, 1690, 2.1), 1.0, 6), props_front=[('cap', FIND[0], FIND[1], 1.0, dict(glow=ease(0, 0.8, 1.5, 3)))],
        actors=[Actor('tiger', 'run', at=(250, 1700), to=(550, 1770), move=(0, 1.3), then='sit', look=(0.8, 0.7), smile=1.2, eye=1.15)])
A, B = (330, 1690), (770, 1745)
wx, wy = walk_xy(A, B, 0, 8.0)
EP.shot('imagine', lines=['t1'], pre=0.4, post=0.5, music='playful', **NOPUD, rays=0.35, cam=FnCam(lambda tl, d: (wx(tl, d) + 30, wy(tl, d) - 210, 1.75)),
        props_front=[('cap', lambda tl, d: wx(tl, d) + 72, lambda tl, d: wy(tl, d) - 62 + math.sin(tl * 7) * 3, 0.5, dict(spark=0.8)),
                     ('bubble', lambda tl, d: wx(tl, d) + 30, lambda tl, d: wy(tl, d) - 150, 0.95, dict(a=lambda tl, d: smooth((tl - 1.0) / 0.8)))],
        actors=[Actor('tiger', 'walk', at=A, to=B, move=(0, 8.0), then=None, tail_up=1.0, smile=1.2)])
EP.shot('asleep', lines=['n2'], pre=0.4, post=0.6, music='calm', **NOPUD, cam=move((540, 1660, 1.8), (520, 1665, 2.0)), props_back=[CAPP],
        actors=[W_CURL(eye=lambda tl, d: 0.5 * smooth((tl - 3.0) / 0.6) * (1 - smooth((tl - 6.4) / 1.2)), eye_open_r=lambda tl, d: 0.5 * smooth((tl - 3.0) / 0.6) * (1 - smooth((tl - 6.4) / 1.2)), look=(0.6, 0.6), head_lift=lambda tl, d: 0.3 * smooth((tl - 3) / 0.8) * (1 - smooth((tl - 6.4) / 1.2)), blink=False),
                T_S(look=(-0.8, 0.2), eye=1, brows=ease(0, -0.9, 6, 8), smile=ease(1.2, -1.2, 6, 8))])
SULKT, BT = (330, 1470), (590, 1490)
BIN = dict(props_front=[('dustbin', 235, 1505, 0.8)])
EP.shot('sulk', lines=['n3'], pre=0.4, post=0.3, music='sad', **NOPUD, **BIN, sfx=[(3.2, 'wahwah')], cam=move((400, 1330, 1.9), (450, 1335, 1.8)),
        actors=[Actor('tiger', 'sit', at=SULKT, look=(-0.3, 0.8), fur_spiky=0.6, head_dy=8, **CROSS), Actor('bruno', 'walk', at=(1050, 1530), to=BT, move=(2.4, 5.2), then='sit', face=-1, tail_up=0.8, look=(-0.7, 0.2))])
bt = lambda z0=2.2, z1=2.35: move((460, 1335, z0), (460, 1335, z1))
B_S = lambda **k: Actor('bruno', 'sit', at=BT, **k)
T_K = lambda **k: Actor('tiger', 'sit', at=SULKT, **k)
EP.shot('whats_up', lines=['b1', 't2'], pre=0.2, gap=0.4, post=0.4, **NOPUD, **BIN, cam=bt(), actors=[T_K(look=(0.7, -0.1), brows=lambda tl, d: 1.0 if tl < 5.2 else -1.0, smile=-1.5), B_S(look=(-0.8, 0.2), eye=0.8)])
EP.shot('my_face', lines=['b2', 't3'], pre=0.2, gap=0.3, post=0.2, music='calm', **NOPUD, **BIN, cam=bt(2.25, 2.4), actors=[T_K(look=(0.7, -0.1), eye=1.05, brows=-0.5, smile=ease(-0.8, 1.1, 8, 10)), B_S(look=ease_look((-0.7, 0.1), (0.5, 0.6), 1.2, 2.2), eye=0.8, brows=-0.5)])
EP.shot('for_ever', lines=['b3'], pre=0.2, post=0.6, **NOPUD, cam=close('bruno', BT, 1.8, 2.1), actors=[B_S(look=ease_look((0.6, 0.5), (-0.5, 0.1), 2.8, 3.6), eye=0.8, brows=-0.7, smile=0.3)])

# ---- a bit of a sad thing
EP.shot('goes_home', lines=['n4'], pre=0.8, post=0.3, card='That evening', fade=True, **EVE, rays=0.45, cam=move((540, 1600, 1.5), (530, 1630, 1.75)), actors=[W_S(look=TO_R, eye=0.8, smile=0.6), Actor('tiger', 'walk', at=(1060, 1780), to=T_AT, move=(0.4, 3.6), then='sit', face=-1, look=(-0.6, 0.5), head_down=0.2, brows=-0.7, smile=-0.6)])
EP.shot('sad_thing', lines=['t4', 'w1'], pre=0.2, gap=0.3, post=0.2, **EVE, rays=0.4, cam=two(), actors=[W_S(look=TO_R, eye=0.9, brows=-0.4, smile=0.7, head_dx=ease(0, 12, 3, 5)), T_S(look=(-0.7, 0.2), brows=-0.8, smile=-0.6)])
EP.shot('or_me', lines=['t5'], pre=0.3, post=0.6, music='sad', **EVE, cam=ct(1.9, 2.5), props_front=[tear('tiger', T_AT, a=ease(0, 1, 7.5, 8.5))], actors=[T_S(look=ease_look((-0.7, 0.1), (0, 0.7), 4.5, 5.5), eye=0.9, head_dy=ease(0, 8, 5, 7), **SAD)])
EP.shot('so_sorry', lines=['w2'], pre=0.3, post=0.5, **EVE, cam=cw(1.9, 2.3), actors=[W_S(look=TO_R, eye=0.85, brows=-0.9, smile=ease(-0.6, 0.5, 7, 9), tilt=0.08, paw_raise=lambda tl, d: 0.5 * smooth((tl - 3) / 0.6) * (1 - smooth((tl - 5) / 0.6)))])
EP.shot('not_cross', lines=['t6', 'w3'], pre=0.2, gap=0.3, post=0.4, music='calm', **EVE, rays=0.45, cam=two(1.85, 2.05), actors=[W_S(look=TO_R, eye=0.8, smile=1), T_S(look=TO_L, eye=1, brows=-0.7, smile=ease(-0.7, 0.4, 3, 5))])


def lit(tl, d):
    t0 = dict(next(s for s in EP.shots if s.name == 'shift').line_at)['n5']
    k = (tl - t0) / EP.L['n5']['dur']
    return -1 if k < 0.5 or k > 1.04 else min(4, int((k - 0.5) / 0.5 * 5))


PILEP = lambda **k: ('pile', PILE_AT[0], PILE_AT[1], 0.72, k)
W_SHIFT, PILE_AT = (380, 1790), (552, 1772)   # his face stays clear of the blue drum
EP.shot('shift', lines=['n5'], pre=0.4, post=0.6, music='reveal', **EVE, rays=0.6, sfx=[(4.6, 'sparkle')], cam=cuts((0, (540, 1660, 1.7), (540, 1665, 1.75)), (3.8, (490, 1730, 2.2), (500, 1735, 2.4))), props_back=[PILEP(glow=ease(0, 0.7, 3, 5), lit=lit, spark=ease(0, 1, 3, 5))],
        actors=[during(T_S(look=(-0.8, 0.3), eye=1.1, brows=-0.5, smile=0.3), 0, 3.8), Actor('whisker', 'curl', at=W_AT, to=W_SHIFT, move=(1.2, 3.2), then=None, face=-1, eye=0.6, eye_open_r=0.6, look=(0.8, 0.2), head_lift=0.25, smile=0.8)])
WC2 = lambda **k: W_CURL(at=W_SHIFT, **{**dict(face=-1, eye=0.7, eye_open_r=0.7, look=(0.8, 0), head_lift=0.4, smile=0.9), **k})
EP.shot('my_marble', lines=['t7'], pre=0.2, post=0.4, **EVE, rays=0.6, cam=ct(1.9, 2.3), props_back=[PILEP(glow=1.0)], actors=[T_S(look=ease_look((-0.7, 0.8), (-0.8, 0), 4.4, 5.2), eye=1.15, brows=-0.7, smile=ease(0.2, 1, 3, 5), head_dy=5)])
EP.shot('every_one', lines=['w4'], pre=0.3, post=0.3, **EVE, rays=0.6, cam=move((540, 1640, 1.5), (540, 1650, 1.6)), props_back=[PILEP(glow=1.0)], actors=[WC2(look=ease_look((0.8, -0.1), (0.6, 0.7), 6, 7)), T_S(look=ease_look((-0.8, 0.1), (-0.7, 0.8), 6.4, 7.2), brows=-0.6, smile=0.9)])
EP.shot('my_star', lines=['t8'], pre=0.4, post=0.8, **EVE, rays=0.7, sfx=[(0.2, 'sparkle')], cam=move((552, 1735, 3.4), (554, 1728, 4.2)), props_back=[PILEP(glow=1.0, spark=1.3)])
EP.shot('purring', lines=['w5', 't9'], pre=0.2, gap=0.3, post=0.4, music='home', **EVE, rays=0.6, cam=move((500, 1650, 1.85), (500, 1650, 2.0)), props_back=[PILEP(glow=0.7)], actors=[WC2(smile=1.2), T_S(look=TO_L, smile=1.2, tilt=giggle(0.05))])
EP.shot('all_along', lines=['n6'], pre=0.4, post=1.0, **EVE, rays=0.6, cam=move((520, 1640, 1.55), (520, 1650, 1.75)), props_back=[PILEP(glow=0.7)], actors=[WC2(eye=0.0, eye_open_r=0.0, head_lift=0.1, smile=1), Actor('tiger', 'curl', at=(680, 1806), eye=ease(0.8, 0.0, 3, 6), smile=1.2, head_lift=0.15)])
EP.shot('tiger_asks', lines=['t10'], pre=0.4, post=1.9, **EVE, rays=0.6, cam=ct(1.9, 2.4), actors=[T_S(look=EYES, eye=1, brows=-0.6, smile=0.3, tilt=ease(0, 0.14, 2, 3.6))])
EP.shot('quietly', lines=['w6'], pre=0.2, post=0.8, **EVE, rays=0.6, cam=cw(1.9, 2.2), actors=[W_S(look=EYES, eye=0.8, brows=-0.4, smile=0.9, tilt=0.08)])

# ---- nobody there at all
STEP = (430, 1770)
MORNB = dict(tod='morning', rays=0.45, **NOPUD)
HIDE = (800, 1640)
EP.shot('shiny', lines=['n7'], pre=0.8, post=0.3, card='The next morning', fade=True, music='playful', **MORNB, sfx=[(2.4, 'sparkle')], cam=move((560, 1600, 1.5), (520, 1640, 1.8)), props_front=[('cap', 560, 1800, 0.9, dict(glow=0.8))],
        actors=[Actor('bruno', 'walk', at=(-120, 1770), to=STEP, move=(0.3, 3.0), then='sit', look=ease_look((0.6, 0.8), (-0.6, 0), 5, 6), eye=0.95)])
EP.shot('for_me', lines=['b4'], pre=0.3, post=0.7, **MORNB, cam=close('bruno', STEP, 1.8, 2.2), props_front=[('cap', 560, 1800, 0.9, dict(glow=0.8))], actors=[Actor('bruno', 'sit', at=STEP, look=ease_look((0.7, 0.8), (0.2, 0.5), 2, 3), eye=1, brows=-0.7, smile=ease(-0.2, 1, 2, 4))])
EP.shot('his_face', lines=['t11'], pre=0.3, post=4.2, music='home', **MORNB, cam=cuts((0, (HIDE[0] - 40, HIDE[1] - 110, 2.7), (HIDE[0] - 40, HIDE[1] - 110, 2.8)), (5.0, (620, 1620, 1.45), (620, 1610, 1.4)), by_hand=True), props_front=[('dustbin', HIDE[0] - 95, HIDE[1] + 40, 0.9), ('cap', 560, 1800, 0.9, dict(glow=0.8))],
        actors=[Actor('tiger', 'sit', at=HIDE, look=ease_look(EYES, (-0.8, 0.3), 2.0, 2.8), eye=1.05, smile=1.4, tilt=giggle(0.06)), during(Actor('bruno', 'sit', at=STEP, look=(0.6, 0.8), eye=0.8, brows=-0.5, smile=1.3), 5)])
story_end(EP, 't11')
EP.shot('end', lines=['w7'], pre=0.8, post=3.5, **EVE, rays=0.8, glow=0.6, music='wise', cam=move((520, 1450, 1.3), (520, 1440, 1.4)), props_back=[PILEP(glow=0.8)], actors=[W_S(look=EYES, eye=0.8, smile=1), Actor('tiger', 'curl', at=(690, 1810), eye=0.0, smile=0.9)])

# time passes or the place changes here: dip to black instead of a hard cut
soften(EP, 'shift', 'imagine', 'asleep', 'sulk', 'all_along', 'tiger_asks', 'his_face')

# the 2:59 download copy: Bruno, the hidden corner and the purr stay
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('find', 'sad_thing', 'every_one', 'tiger_asks', 'quietly'),
               hold={'his_face': 2.0, 'end': 1.8})
