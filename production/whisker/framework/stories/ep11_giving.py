"""Episode 11: Giving Without Holding On (expectations).
Episode-only props (gold bottle cap, treasure pile, imagined string, thought bubble) live in this file."""
from whisker.engine import *

S = SPOTS
EP = Episode(
    id='ep11', title='Giving Without Holding On',
    nugget='Give the way the sun shines.',
    nugget_sub='An expectation is a string tied to a gift. Give freely, without waiting for thanks, '
               'and you will never be disappointed. Often, you will be surprised.',
    source='Tao Te Ching, chapters 2 and 51', tod='morning', rain=False, seed=11)

EP.lines([
    ('n1', 'narrator', 'Tiger had found the most beautiful thing in the whole neighbourhood. A gold bottle cap, with a red star in the middle.'),
    ('n2', 'narrator', "All the way home, Tiger imagined the moment. Whisker's eyes would go wide. Maybe he would even purr."),
    ('t1', 'tiger', 'For you!'),
    ('n3', 'narrator', 'Whisker opened his eyes. He looked at the bottle cap. He looked at Tiger.'),
    ('w1', 'whisker', 'Thank you.'),
    ('n4', 'narrator', 'And he closed his eyes again. That was all.'),
    ('n5', 'narrator', 'Tiger sat behind the dustbins, and sulked so hard that even Bruno noticed.'),
    ('b1', 'bruno', "What's wrong with you?"),
    ('t2', 'tiger', "I gave Whisker the best present in the world, and he didn't even care."),
    ('b2', 'bruno', 'Did you give it to make him happy? Or to make him say nice things to you?'),
    ('n6', 'narrator', "Tiger opened a mouth, and found there wasn't a good answer."),
    ('t3', 'tiger', "You didn't like it."),
    ('w2', 'whisker', 'What did you expect?'),
    ('t4', 'tiger', 'I expected you to be happy! To say it was wonderful!'),
    ('w3', 'whisker', "Ah. So the gift came with a string tied to it. And when I didn't pull the string the way you wanted, it hurt you."),
    ('t5', 'tiger', 'I just wanted it to matter.'),
    ('w4', 'whisker', 'Look at the sun. Does it wait for thanks, before it rises tomorrow?'),
    ('t6', 'tiger', 'No.'),
    ('w5', 'whisker', 'Is it any less warm, because nobody thanks it?'),
    ('n7', 'narrator', 'Then Whisker shifted, just a little. And Tiger saw what was tucked in the corner of the cardboard. A blue marble. A feather. A ribbon. A button. A tiny bell.'),
    ('n8', 'narrator', 'Every single thing Tiger had ever brought him. And right on top, the gold bottle cap.'),
    ('t7', 'tiger', 'You kept them. All of them.'),
    ('w6', 'whisker', 'When you give freely, you never know where the gift will land. That is the beauty of it.'),
    ('w7', 'whisker', 'Give the way the sun shines. Freely, and without waiting for thanks.'),
])


def lt(shot, lid):
    """Local start time of a line inside a shot (known after build)."""
    for s in EP.shots:
        if s.name == shot:
            return dict(s.line_at)[lid]
    return 0.0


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


# 1 title
EP.shot('title', dur=4.2, cam=move((540, 760, 1.02), (540, 940, 1.02)), music='intro', **NOPUD, rays=0.35,
        props_back=[PIGEON], actors=[W_CURL()])

# 2 the find: a gold cap glinting at the edge of the puddle
FIND = (760, 1790)
EP.shot('find', lines=['n1'], pre=0.5, post=0.7, music='playful', rays=0.4, mud=0.35,
        cam=move((640, 1640, 1.5), (735, 1735, 3.0), 1.0, 7.5),
        props_front=[('cap', FIND[0], FIND[1], 1.0, dict(glow=ease(0, 0.8, 2.5, 5)))],
        sfx=[(0.3, 'footsteps'), (3.2, 'splash')],
        actors=[Actor('tiger', 'run', at=(330, 1700), to=(610, 1770), move=(0, 1.3), look=(0.8, 0.7), smile=1,
                      eye=1.15, mood='alert', paw_raise=lambda tl, d: 0.8 * smooth((tl - 2.6) / 0.5) * (1 - smooth((tl - 3.6) / 0.6)))])

# 3 walking home, imagining the moment
A, B = (130, 1640), (760, 1720)
wx, wy = walk_xy(A, B, 0, 9.0)
EP.shot('imagine', lines=['n2'], pre=0.5, post=0.8, **NOPUD, rays=0.35, sfx=[(0.2, 'footsteps'), (4.0, 'footsteps')],
        cam=FnCam(lambda tl, d: (wx(tl, d) + 60, wy(tl, d) - 250, 1.75)),
        props_front=[('cap', lambda tl, d: wx(tl, d) + 72, lambda tl, d: wy(tl, d) - 62 + math.sin(tl * 7) * 3, 0.5, dict(spark=0.8)),
                     ('bubble', lambda tl, d: wx(tl, d) + 40, lambda tl, d: wy(tl, d) - 150, 1.05,
                      dict(a=lambda tl, d: smooth((tl - 1.6) / 0.8) * (1 - smooth((tl - (d - 0.7)) / 0.6))))],
        actors=[Actor('tiger', 'walk', at=A, to=B, move=(0, 9.0), then=None, tail_up=1.0, smile=1)])

# 4 the gift
EP.shot('gift', lines=['t1'], pre=0.9, post=0.9, **NOPUD, rays=0.3, sfx=[(0.1, 'footsteps'), (1.0, 'tap')],
        cam=move((540, 1640, 1.7), (540, 1660, 1.95)),
        props_back=[('cap', CAP_AT[0], CAP_AT[1], 0.9, dict(show=lambda tl, d: 1 if tl > 1.0 else 0))],
        actors=[W_CURL(),
                Actor('tiger', 'run', at=(980, 1760), to=T_AT, move=(0, 0.9), look=(-0.8, 0.2), smile=1, eye=1.1,
                      tail=0.6)])

# 5 Whisker looks at the cap, looks at Tiger, says thank you, closes his eyes
def w_eye(tl, d):
    o = smooth((tl - lt('look', 'n3')) / 0.9)
    c = smooth((tl - lt('look', 'n4') + 0.1) / 1.0)
    return 0.75 * o * (1 - c)


def w_look(tl, d):
    k = smooth((tl - (lt('look', 'n3') + 3.4)) / 0.7)
    return (lerp(0.55, 0.9, k), lerp(0.75, -0.15, k))


EP.shot('look', lines=['n3', 'w1', 'n4'], pre=0.4, gap=0.7, post=0.5, music='calm', **NOPUD,
        cam=move((455, 1700, 2.3), (440, 1690, 2.6)),
        props_back=[('cap', CAP_AT[0], CAP_AT[1], 0.9)],
        actors=[W_CURL(eye=w_eye, eye_open_r=w_eye, look=w_look, head_lift=lambda tl, d: 0.35 * w_eye(tl, d) / 0.75,
                       blink=False),
                Actor('tiger', 'sit', at=T_AT, look=(-0.8, 0.2), smile=1, eye=1.1)])

# 6 that was all
EP.shot('waits', dur=4.0, music='sad', **NOPUD,
        cam=move(frame_on(T_AT, 'tiger', zoom=2.5), frame_on(T_AT, 'tiger', zoom=2.9)),
        props_back=[('cap', CAP_AT[0], CAP_AT[1], 0.9, dict(spark=0.4))],
        actors=[W_CURL(),
                Actor('tiger', 'sit', at=T_AT, look=lookx(-0.8, -0.5, 1.5, 3.5, y=0.4), smile=ease(1, 0, 0.8, 2.6),
                      eye=ease(1.1, 0.8, 1.5, 3.5), brows=ease(0, -0.5, 1.5, 3.5), head_dy=ease(0, 9, 1.8, 3.8),
                      tilt=lambda tl, d: 0.1 * smooth((tl - 0.3) / 0.6) * (1 - smooth((tl - 1.6) / 0.8)))])

# 7 sulking behind the dustbins
EP.shot('sulk', lines=['n5'], pre=0.5, post=0.5, **NOPUD, cam=move((300, 1280, 1.75), (380, 1300, 1.6)),
        props_front=[('dustbin', 150, 1470, 0.9)], sfx=[(3.4, 'footsteps')],
        actors=[Actor('tiger', 'sit', at=SULK, look=(-0.3, 0.8), eye=0.6, brows=1.1, fur_spiky=0.8, head_dy=8,
                      tail=lambda tl, d: math.sin(tl * 5) * 0.5),
                Actor('bruno', 'walk', at=(1000, 1520), to=B_AT, move=(2.6, 5.4), then='sit', swagger=0.7, tail_up=0.8,
                      look=(-0.7, 0.2))])
EP.shot('bruno', lines=['b1', 't2', 'b2'], pre=0.3, gap=0.55, post=0.6, **NOPUD,
        cam=move((400, 1300, 1.75), (410, 1295, 1.95)), props_front=[('dustbin', 150, 1470, 0.9)],
        actors=[Actor('tiger', 'sit', at=SULK, look=(0.6, 0.3), eye=0.75, brows=1.0, fur_spiky=0.6, head_dy=5),
                Actor('bruno', 'sit', at=B_AT, look=(-0.8, 0.2), eye=0.8,
                      tilt=lambda tl, d: 0.14 * smooth((tl - lt('bruno', 'b2')) / 0.6))])
EP.shot('no_answer', lines=['n6'], pre=0.3, post=0.8, music='none', **NOPUD,
        cam=move(frame_on(SULK, 'tiger', zoom=2.9), frame_on(SULK, 'tiger', zoom=3.3)),
        props_front=[('dustbin', 150, 1470, 0.9)],
        actors=[Actor('tiger', 'sit', at=SULK, talk=False, look=lookx(0.6, 0.1, 1.5, 3.0, y=0.6), eye=ease(0.8, 1.0, 0.5, 1.5),
                      brows=ease(1.0, -0.2, 1.0, 2.5), fur_spiky=ease(0.6, 0, 1, 3),
                      mouth=lambda tl, d: 0.7 * smooth((tl - 0.6) / 0.4) * (1 - smooth((tl - 2.6) / 0.9)))])

# 8 evening: back at the cardboard
EP.shot('evening', lines=['t3', 'w2', 't4'], pre=1.6, gap=0.6, post=0.5, card='That evening', fade=True, music='calm',
        **EVE, rays=0.45, cam=move((530, 1620, 1.55), (540, 1650, 1.85)), sfx=[(0.2, 'footsteps')],
        actors=[W_CURL(eye=lambda tl, d: 0.6 * smooth((tl - 1.4) / 0.6), eye_open_r=lambda tl, d: 0.6 * smooth((tl - 1.4) / 0.6),
                       look=(0.9, -0.1), head_lift=0.3, smile=0.3),
                Actor('tiger', 'walk', at=(1000, 1770), to=T_AT, move=(0, 1.5), then='sit', look=(-0.8, 0.3),
                      brows=0.7, eye=0.85, head_dy=4)])

# 9 the string
EP.shot('string', lines=['w3'], pre=0.4, post=0.7, music='wise', **EVE, rays=0.45,
        cam=move((540, 1650, 1.85), (545, 1640, 2.05)),
        props_front=[('string', 520, 1560, 1.25, dict(
            x2=T_AT[0] - 28, y2=T_AT[1] - 36,
            a=lambda tl, d: smooth((tl - 2.2) / 1.0) * (1 - smooth((tl - (d - 0.9)) / 0.7)),
            pull=lambda tl, d: 0.75 * smooth((tl - 6.5) / 1.2)))],
        actors=[W_CURL(eye=0.6, eye_open_r=0.6, look=(0.9, -0.1), head_lift=0.3, smile=0.4),
                Actor('tiger', 'sit', at=T_AT, look=lookx(-0.8, -0.7, 2, 4, y=0.1), eye=0.85, brows=ease(0.7, 0, 2, 5),
                      head_dy=4, paw_raise=lambda tl, d: 0.35 * smooth((tl - 2.4) / 0.8))])

# 10 I just wanted it to matter
EP.shot('matter', lines=['t5'], pre=0.5, post=0.9, **EVE,
        cam=move(frame_on(T_AT, 'tiger', zoom=2.7), frame_on(T_AT, 'tiger', zoom=3.0)),
        actors=[W_CURL(eye=0.6, eye_open_r=0.6, look=(0.9, -0.1), head_lift=0.3),
                Actor('tiger', 'sit', at=T_AT, look=(-0.5, 0.7), eye=0.7, brows=-0.7, head_dy=10, tilt=-0.08)])

# 11 the sun, warming every cat in the alley
EP.shot('sun', lines=['w4', 't6', 'w5'], pre=0.8, gap=0.8, post=0.9, music='reveal', **EVE, glow=0.6,
        rays=ease(0.45, 0.95, 0, 6), cam=move((540, 1330, 1.3), (540, 930, 1.0), 0.3, 7.0),
        props_back=[PIGEON],
        actors=[Actor('kaalu', 'curl', at=(700, 1180)), Actor('mithu', 'sit', at=(800, 1400), look=(-0.3, -0.8), smile=0.6),
                Actor('megh', 'curl', at=(450, 1500), eye=0.0),
                Actor('bruno', 'curl', at=(880, 1600)),
                W_CURL(eye=0.6, eye_open_r=0.6, look=(0.3, -0.9), head_lift=0.45, smile=0.4),
                Actor('tiger', 'sit', at=T_AT, look=lookx(-0.8, -0.2, 0.5, 2.0, y=-0.8), eye=0.95, head_dy=ease(4, -6, 0.5, 2.0),
                      brows=-0.2)])

# 12 Whisker shifts, and the keepsakes appear
def lit(tl, d):
    t0 = lt('shift', 'n7')
    dur = EP.L['n7']['dur']
    k = (tl - t0) / dur
    if k < 0.53 or k > 1.04:
        return -1
    return min(4, int((k - 0.53) / 0.47 * 5))


EP.shot('shift', lines=['n7'], pre=0.5, post=0.8, music='wise', **EVE, rays=0.6,
        cam=move((500, 1680, 1.9), (506, 1737, 3.3), 1.5, 7.5),
        props_back=[('pile', PILE_AT[0], PILE_AT[1], 0.72, dict(glow=ease(0, 0.7, 3, 6), lit=lit, spark=ease(0, 1, 3, 5)))],
        actors=[Actor('whisker', 'curl', at=W_AT, to=W_SHIFT, move=(0.9, 2.9), then=None, eye=0.45, eye_open_r=0.45,
                      look=(0.8, 0.2), head_lift=0.25, smile=0.5),
                Actor('tiger', 'sit', at=T_AT, look=lookx(-0.8, -0.75, 2, 4, y=0.5), eye=ease(0.95, 1.2, 2.6, 3.6), mood='alert',
                      head_dy=ease(0, 6, 2.6, 3.6))])
EP.shot('top', lines=['n8'], pre=0.4, post=0.9, music='reveal', **EVE, rays=0.7,
        cam=move((506, 1737, 3.3), (508, 1730, 4.3)),
        props_back=[('pile', PILE_AT[0], PILE_AT[1], 0.72, dict(glow=ease(0.7, 1.0), spark=1.3))],
        actors=[W_CURL(at=W_SHIFT, eye=0.45, eye_open_r=0.45, look=(0.8, 0.2), head_lift=0.25, smile=0.5),
                Actor('tiger', 'sit', at=T_AT, look=(-0.75, 0.6), eye=1.2, mood='alert')])

# 13 you kept them
EP.shot('kept', lines=['t7'], pre=0.7, post=0.9, **EVE, rays=0.6,
        cam=move(frame_on(T_AT, 'tiger', zoom=2.8), frame_on(T_AT, 'tiger', zoom=3.2)),
        props_back=[('pile', PILE_AT[0], PILE_AT[1], 0.72, dict(glow=1.0))],
        actors=[W_CURL(at=W_SHIFT, eye=0.0, smile=0.6),
                Actor('tiger', 'sit', at=T_AT, look=lookx(-0.75, -0.85, 1.5, 3, y=0.2), eye=1.2, mood='alert', brows=-0.5,
                      smile=ease(0, 0.7, 2.2, 4.0), head_dy=ease(6, 0, 1.5, 3))])
EP.shot('freely', lines=['w6'], pre=0.5, post=1.0, music='finale', **EVE, rays=0.6,
        cam=move(frame_on(W_SHIFT, 'whisker', 'curl', 2.5), frame_on(W_SHIFT, 'whisker', 'curl', 2.9)),
        props_back=[('pile', PILE_AT[0], PILE_AT[1], 0.72, dict(glow=1.0))],
        actors=[W_CURL(at=W_SHIFT, eye=0.0, eye_open_r=0.0, smile=1, head_lift=0.1),
                Actor('tiger', 'sit', at=T_AT, look=(-0.85, 0.1), eye=1.0, smile=0.7)])

# 14 lesson card
EP.shot('end', lines=['w7'], pre=0.6, post=3.5, **EVE, rays=0.9, glow=0.7,
        cam=move((530, 1500, 1.35), (530, 1480, 1.45)),
        props_back=[('pile', PILE_AT[0], PILE_AT[1], 0.72, dict(glow=0.8))],
        actors=[W_CURL(at=W_SHIFT, eye=0.0, smile=0.8),
                Actor('tiger', 'curl', at=(690, 1810), eye=0.0, smile=0.8)])
