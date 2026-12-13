"""Episode 5: Enough Is a Feast (desires). The glass jar, dried fish, paratha, sparrow and scent
props live in this file only (registered into PROPS at import), so shared framework code is untouched."""
from whisker.engine import *
from whisker.sets import PROPS

S = SPOTS
EP = Episode(
    id='ep05', title='Enough Is a Feast',
    nugget='Open your paw. You already have enough.',
    nugget_sub="You aren't trapped by what you want. You're trapped by refusing to let go.",
    source='Tao Te Ching, chapter 46 · the Zen monkey trap', tod='morning', rain=False, seed=5)

EP.lines([
    ('n1', 'narrator', 'Behind the sweet shop, the cook threw out an old glass jar. At the bottom of it lay a single dried fish, golden and crisp.'),
    ('n2', 'narrator', 'Tiger smelled it from three walls away.'),
    ('n3', 'narrator', "The jar's neck was narrow, but Tiger's paw was small. In it went. Down, down, until the claws closed around the fish."),
    ('n4', 'narrator', "Tiger pulled. The paw didn't come out."),
    ('n5', 'narrator', 'Tiger yanked, and twisted, and dragged the jar halfway down the alley. Bruno laughed until he coughed.'),
    ('t1', 'tiger', "Whisker! The jar's got me!"),
    ('n6', 'narrator', 'Whisker came down without hurrying, and looked at the jar for a long time.'),
    ('w1', 'whisker', "The jar isn't holding anything. Open your paw."),
    ('t2', 'tiger', "But then I'll drop the fish!"),
    ('w2', 'whisker', 'Yes.'),
    ('t3', 'tiger', 'But I want the fish!'),
    ('w3', 'whisker', 'And the fish is why you are stuck.'),
    ('w3b', 'whisker', 'A closed paw is bigger than the opening. An open paw slips right out.'),
    ('n7', 'narrator', 'With a groan from somewhere very deep, Tiger uncurled the claws. The fish dropped. The paw slid free.'),
    ('t4', 'tiger', 'Now I have nothing.'),
    ('w4', 'whisker', 'Is that so?'),
    ('n8', 'narrator', 'Tiger looked around. The sun was warm on the stones. Megh was coming with a piece of paratha to share. A minute ago, the whole world had been the size of a jar.'),
    ('t5', 'tiger', "I didn't even like dried fish that much. I just wanted it because it was there."),
    ('w5', 'whisker', "Most wanting is like that. The tighter we hold, the more we're held."),
    ('n9', 'narrator', 'Tiger tore the paratha in three. They ate in the sun, and it was plenty.'),
    ('n10', 'narrator', 'Later, the fish fell out on its own. Tiger saw it, and let a sparrow have it.'),
    ('w6', 'whisker', "Open your paw, and you'll find you already have enough."),
])


# ---------------------------------------------------------------- episode props
def _fish(ctx, x, y, s, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    poly(ctx, [(24, 0), (44, -15), (40, 0), (44, 15)])
    fill_stroke(ctx, '#c9822a', 2.5)
    ctx.move_to(-38, 0)
    ctx.curve_to(-22, -19, 12, -15, 28, 0)
    ctx.curve_to(12, 15, -22, 19, -38, 0)
    ctx.set_source(lin_grad(0, -16, 0, 16, [(0, '#f9d67a'), (0.5, '#eaa83a'), (1, '#c9822a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(2.5)
    ctx.stroke()
    setc(ctx, '#b06f1e', 0.8)
    ctx.set_line_width(1.8)
    for k in range(4):
        ctx.arc(-8 + k * 9, 0, 9, -0.9, 0.9)
        ctx.stroke()
    setc(ctx, '#3a2a18')
    ellipse(ctx, -25, -3, 3, 3)
    ctx.fill()
    ctx.restore()


def dried_fish(ctx, x, y, s=1.0, t=0.0, rot=0.0, glow=0.0):
    if glow > 0:
        ctx.set_source(rad_grad(x, y, 0, 90 * s, [(0, hexc('#ffe9a0', 0.55 * glow)), (1, hexc('#ffe9a0', 0))]))
        ellipse(ctx, x, y, 90 * s, 90 * s)
        ctx.fill()
    _fish(ctx, x, y, s, rot)


def glass_jar(ctx, x, y, s=1.0, t=0.0, rot=0.0, fish=1.0, held=0.0, arm=0.0, reach=1.0, fist=1.0,
              arm_from=(-150, -330), glint=0.0, lift=0.0):
    """(x, y) = ground point under the jar. rot in radians (0 upright, -pi/2 lying with its neck to the left).
    arm=1 draws Tiger's foreleg going in through the neck; reach 0..1 = how deep; fist 1 closed, 0 open.
    held=1 puts the fish inside the fist. Local units: body 84 wide, 150 tall."""
    k = abs(math.sin(rot))
    # soft ground shadow
    setc(ctx, (0, 0, 0, 0.22))
    ellipse(ctx, x, y, (48 + 40 * k) * s, 11 * s)
    ctx.fill()
    ctx.save()
    ctx.translate(x, y - lerp(75, 44, k) * s - lift * s)
    ctx.rotate(rot)
    ctx.scale(s, s)
    ctx.translate(0, 75)   # local origin = base centre, y up is negative

    def outline():
        ctx.move_to(-36, 0)
        ctx.curve_to(-43, 0, -43, -6, -43, -12)
        ctx.line_to(-43, -88)
        ctx.curve_to(-43, -106, -20, -108, -20, -122)
        ctx.line_to(-20, -140)
        ctx.line_to(20, -140)
        ctx.line_to(20, -122)
        ctx.curve_to(20, -108, 43, -106, 43, -88)
        ctx.line_to(43, -12)
        ctx.curve_to(43, -6, 43, 0, 36, 0)
        ctx.close_path()

    outline()
    ctx.set_source(lin_grad(-43, 0, 43, 0, [(0, hexc('#bfe3e6', 0.50)), (0.5, hexc('#eefbfa', 0.26)), (1, hexc('#9fcfd6', 0.52))]))
    ctx.fill()
    fy = lerp(-168, -27, reach)
    if fish > 0.5:
        if held > 0.5:
            _fish(ctx, 0, fy + 4, 1.0, 0.25)
        else:
            _fish(ctx, 2, -13, 1.0, 0.06)
    if arm > 0.5:
        pts = [arm_from, (0, -150), (0, fy)] if fy > -150 else [arm_from, (0, fy)]
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        for col, w in ((LINE, 31), ('#ee9440', 25)):
            ctx.move_to(*pts[0])
            for p in pts[1:]:
                ctx.line_to(*p)
            setc(ctx, col)
            ctx.set_line_width(w)
            ctx.stroke()
        # stripes on the foreleg
        setc(ctx, '#c8692a')
        ctx.set_line_width(4)
        for yy in range(int(fy) - 30, -150, -22):
            if yy > -140 or yy < -150:
                ctx.move_to(-11, yy)
                ctx.line_to(11, yy + 3)
                ctx.stroke()
        rx, ry = lerp(14, 27, fist), lerp(24, 23, fist)
        ellipse(ctx, 0, fy, rx, ry)
        fill_stroke(ctx, '#fbe8c4', 3)
        setc(ctx, LINE)
        ctx.set_line_width(2.2)
        for dx in (-0.36, 0.0, 0.36):
            ctx.move_to(dx * rx * 1.5, fy + ry * 0.35)
            ctx.line_to(dx * rx * 1.5, fy + ry * 0.92)
            ctx.stroke()
    # glass front: highlights, rim, outline
    setc(ctx, (1, 1, 1, 0.55 + 0.35 * glint))
    ctx.set_line_width(7)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-30, -84)
    ctx.line_to(-30, -30)
    ctx.stroke()
    ctx.set_line_width(4)
    ctx.move_to(-19, -90)
    ctx.line_to(-19, -62)
    ctx.stroke()
    setc(ctx, (1, 1, 1, 0.3))
    ctx.move_to(31, -70)
    ctx.line_to(31, -20)
    ctx.stroke()
    outline()
    setc(ctx, '#3d5a63')
    ctx.set_line_width(3.2)
    ctx.stroke()
    ctx.rectangle(-24, -146, 48, 9)
    ctx.set_source(lin_grad(-24, 0, 24, 0, [(0, hexc('#9fcfd6', 0.85)), (0.5, hexc('#f2fdfc', 0.7)), (1, hexc('#8fbfc8', 0.85))]))
    ctx.fill_preserve()
    setc(ctx, '#3d5a63')
    ctx.set_line_width(2.6)
    ctx.stroke()
    if glint > 0:
        g = glint * (0.6 + 0.4 * math.sin(t * 2.2))
        setc(ctx, (1, 1, 0.9, g))
        ctx.set_line_width(2.5)
        for a in range(4):
            ang = a * math.pi / 4
            ctx.move_to(-30 - math.cos(ang) * 20, -92 - math.sin(ang) * 20)
            ctx.line_to(-30 + math.cos(ang) * 20, -92 + math.sin(ang) * 20)
            ctx.stroke()
    ctx.restore()


def paratha(ctx, x, y, s=1.0, t=0.0, parts=1, spread=0.0):
    """parts=1: a folded piece. parts=3: three torn pieces, spread 0..1 apart."""
    def piece(px, py, rot, sc):
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(rot)
        ctx.scale(sc * s, sc * s * 0.55)
        ctx.move_to(-34, 4)
        ctx.curve_to(-30, -26, 22, -30, 36, -6)
        ctx.curve_to(40, 14, 6, 24, -10, 20)
        ctx.curve_to(-24, 20, -34, 14, -34, 4)
        ctx.set_source(rad_grad(0, -4, 4, 40, [(0, '#f4d28c'), (0.7, '#e2ab52'), (1, '#c58a36')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(2.6 / max(sc, 0.4))
        ctx.stroke()
        setc(ctx, '#a8672a', 0.75)
        for bx, by, br in ((-12, -6, 6), (10, -10, 5), (16, 6, 4), (-4, 8, 4.5), (-22, 4, 3)):
            ellipse(ctx, bx, by, br, br * 0.8)
            ctx.fill()
        ctx.restore()
    if parts == 1:
        piece(x, y, 0.0, 1.0)
    else:
        for i, (dx, r) in enumerate(((-1, -0.25), (0, 0.1), (1, 0.3))):
            piece(x + dx * (16 + 62 * spread) * s, y + (4 if i == 1 else 0) * s, r, 0.62)


def sparrow(ctx, x, y, s=1.0, t=0.0, peck=0.0, face=1):
    ctx.save()
    ctx.translate(x, y - abs(math.sin(t * 6)) * 5 * (1 - peck))
    ctx.scale(s * face, s)
    tip = peck * (0.5 + 0.5 * math.sin(t * 9)) * 0.7
    ctx.rotate(tip)
    setc(ctx, '#7a5a3a')
    ctx.set_line_width(2.5)
    for lx in (-4, 6):
        ctx.move_to(lx, -8)
        ctx.line_to(lx + 1, 2)
        ctx.stroke()
    poly(ctx, [(-22, -26), (-46, -34), (-24, -14)])
    fill_stroke(ctx, '#6d4a2c', 2)
    ellipse(ctx, 0, -22, 26, 17)
    fill_stroke(ctx, '#b08458', 2.5)
    ellipse(ctx, 4, -15, 17, 9)
    setc(ctx, '#ead9bf')
    ctx.fill()
    ctx.move_to(-18, -28)
    ctx.curve_to(-6, -40, 10, -34, 6, -22)
    ctx.curve_to(-2, -18, -12, -20, -18, -28)
    fill_stroke(ctx, '#7c5532', 2)
    ellipse(ctx, 22, -38, 13, 12)
    fill_stroke(ctx, '#a8774a', 2.5)
    ctx.arc(22, -40, 12.5, math.pi * 1.05, math.pi * 1.95)
    setc(ctx, '#6d4226')
    ctx.set_line_width(5)
    ctx.stroke()
    poly(ctx, [(33, -40), (45, -35), (33, -32)])
    fill_stroke(ctx, '#4a3a2a', 1.5)
    setc(ctx, '#111')
    ellipse(ctx, 26, -39, 2.6, 2.6)
    ctx.fill()
    ctx.restore()


def scent(ctx, x, y, s=1.0, t=0.0, to=(0, 0), amount=1.0):
    """Wavy golden smell trails drifting from (x, y) to `to`."""
    ctx.save()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    tx, ty = to
    for j in range(3):
        n = 46
        for i in range(n):
            u0, u1 = i / n, (i + 1) / n
            if u1 > amount:
                break

            def pt(u):
                w = math.sin(u * 9 + t * 2.2 + j * 2.1) * 26 * s * math.sin(u * math.pi)
                return lerp(x, tx, u), lerp(y, ty, u) + w + (j - 1) * 20 * s * math.sin(u * math.pi)
            a = 0.5 * math.sin(u0 * math.pi) * (0.6 + 0.4 * math.sin(t * 3 - u0 * 8 + j))
            setc(ctx, (1.0, 0.86, 0.45, max(a, 0)))
            ctx.set_line_width(5 * s)
            ctx.move_to(*pt(u0))
            ctx.line_to(*pt(u1))
            ctx.stroke()
    ctx.restore()


PROPS.update(jar=glass_jar, dfish=dried_fish, paratha=paratha, sparrow=sparrow, scent=scent)

# ---------------------------------------------------------------- staging
NOPUD = dict(puddle_on=False)
SHOP = (735, 1452)                 # where the jar lands, by the stall
JAR0 = ('jar', SHOP[0], SHOP[1], 0.62, dict(glint=1.0))
BIG = (560, 1800)                  # close-up jar spot (front of the alley)
T_HELP, JAR_HELP = (610, 1760), (742, 1792)
W_SIT = (430, 1800)
LYING = -math.pi / 2
ARM_SIDE = (-10, -238)             # foreleg comes in sideways when the jar lies on the ground


def jar_help(**k):
    return ('jar', JAR_HELP[0], JAR_HELP[1], 0.62, dict(dict(rot=LYING, arm=1, held=1, arm_from=ARM_SIDE), **k))


def tug(tl, d):       # fist yanking up against the shoulders of the jar
    return 0.63 + 0.37 * (0.5 + 0.5 * math.cos(tl * 5.2)) ** 3


EP.shot('title', dur=4.4, cam=move((560, 900, 1.02), (620, 1180, 1.25)), music='intro', **NOPUD, rays=0.35,
        props_back=[JAR0], actors=[Actor('whisker', 'curl', at=S['CARD'])])
EP.shot('jar', lines=['n1'], pre=0.5, post=0.7, **NOPUD, rays=0.3, sfx=[(0.6, 'thud')],
        cam=move((SHOP[0], 1400, 2.3), (SHOP[0], 1408, 4.2)), props_back=[JAR0])
EP.shot('smell', lines=['n2'], pre=0.5, post=0.8, music='playful', **NOPUD,
        cam=move((470, 1560, 1.5), (430, 1600, 2.0)),
        props_front=[('scent', SHOP[0], 1400, 1.0, dict(to=(372, 1622), amount=ease(0, 1, 0, 2.2)))],
        props_back=[JAR0],
        actors=[Actor('tiger', 'sit', at=(330, 1720), look=(0.8, -0.5), smile=ease(0, 1, 1.5, 2.6), head_dy=-6,
                      tilt=lambda tl, d: 0.1 * math.sin(tl * 2.5), eye=ease(0.5, 1, 1.4, 2.0))])
EP.shot('reach', lines=['n3'], pre=0.4, post=0.6, **NOPUD, sfx=[(0.2, 'footsteps')],
        cam=move((BIG[0], 1610, 1.9), (BIG[0], 1640, 2.5)),
        props_front=[('jar', BIG[0], BIG[1], 1.9, dict(arm=1, reach=ease(0.0, 1.0, 3.2, 7.2),
                                                       fist=ease(0.0, 1.0, 8.6, 9.4), held=ease(0, 1, 8.9, 9.1)))],
        actors=[Actor('tiger', 'sit', at=(270, 1790), scale=1.55, look=(0.9, 0.5), smile=0.8, brows=0.2, head_dx=10)])
EP.shot('stuck', lines=['n4'], pre=0.4, gap=0.9, post=1.0, music='tension', **NOPUD, sfx=[(0.5, 'thud'), (1.7, 'thud'), (2.9, 'thud')],
        cam=move((BIG[0], 1640, 2.5), (BIG[0], 1600, 2.2), shake=0.25),
        props_front=[('jar', BIG[0], BIG[1], 1.9, dict(arm=1, held=1, reach=tug,
                                                       lift=lambda tl, d: 16 * (1 - (tug(tl, d) - 0.63) / 0.37)))],
        actors=[Actor('tiger', 'sit', at=(270, 1790), scale=1.55, look=(0.9, 0.5), brows=1.0, mood='alert', head_dx=10,
                      fur_spiky=ease(0, 1, 1.0, 2.5))])


def drag_x(tl, d):
    return lerp(900, 520, smooth(min(tl / (d - 1.2), 1))) + 7 * math.sin(tl * 23)


EP.shot('drag', lines=['n5'], pre=0.3, post=0.7, music='playful', **NOPUD,
        sfx=[(0.3, 'thud'), (1.2, 'thud'), (2.1, 'thud'), (3.0, 'thud'), (4.0, 'thud'), (0.2, 'meow')],
        cam=FnCam(lambda tl, d: (drag_x(tl, d) - 40 + 5 * math.sin(tl * 31), 1640 + 4 * math.cos(tl * 27), 2.0)),
        props_front=[('jar', lambda tl, d: drag_x(tl, d) + 104, lambda tl, d: 1774 - abs(math.sin(tl * 9)) * 16, 0.62,
                      dict(rot=lambda tl, d: LYING + 0.22 * math.sin(tl * 11), arm=1, held=1, arm_from=ARM_SIDE))],
        actors=[Actor('bruno', 'sit', at=(330, 1700), look=(0.8, 0.3), smile=1, eye=0.45,
                      mouth=lambda tl, d: 0.75 * abs(math.sin(tl * 9)) if tl > 3.5 else 0.0,
                      head_dy=lambda tl, d: 6 * math.sin(tl * 18) if tl > 3.5 else 0.0),
                Actor('tiger', 'walk', at=(900, 1760), to=(520, 1760), then=None, face=-1, tail_up=0.3,
                      move=(0, 99), scale=lambda tl, d: 1.0)])
# the walk above is driven by drag_x through its own x: replace with a lambda-positioned actor
_drag = EP.shots[-1]
_drag.actors[1] = type('DragTiger', (Actor,), {
    'draw': lambda self, ctx, tl, tg, d, ep: cat_walk(ctx, TIGER, drag_x(tl, d), 1762, depth_scale(1762) * 0.68, tg,
                                                       phase=-tg * 15, face=1, tail_up=0.25, eye_open=0.9,
                                                       mouth=0.5 * abs(math.sin(tg * 6)))})('tiger', 'walk')

EP.shot('help', lines=['t1'], pre=0.4, post=0.8, music='sad', **NOPUD, cam=move((560, 1610, 1.5), (540, 1630, 1.75)),
        props_front=[jar_help()],
        actors=[Actor('whisker', 'curl', at=S['CARD'], eye=0.3, eye_open_r=0.8, head_lift=0.3),
                Actor('tiger', 'sit', at=T_HELP, look=(-0.8, -0.2), brows=-0.8, mood='alert', eye=1, tilt=-0.1)])
EP.shot('whisker_comes', lines=['n6'], pre=0.4, post=1.6, music='calm', **NOPUD, sfx=[(0.3, 'footsteps')],
        cam=move((550, 1630, 1.7), (585, 1650, 1.95)), props_front=[jar_help()],
        actors=[Actor('whisker', 'walk', at=(250, 1790), to=W_SIT, move=(0.2, 2.6), look=(0.9, 0.75), eye=0.55, smile=0.25),
                Actor('tiger', 'sit', at=T_HELP, look=(-0.8, 0.0), brows=-0.6, tilt=-0.1)])
EP.shot('open', lines=['w1', 't2', 'w2', 't3'], pre=0.5, gap=0.7, post=0.5, music='wise', **NOPUD,
        cam=move((575, 1650, 1.95), (575, 1655, 2.1)), props_front=[jar_help()],
        actors=[Actor('whisker', 'sit', at=W_SIT, look=(0.8, 0.2), eye=0.55, smile=0.35),
                Actor('tiger', 'sit', at=T_HELP, look=(-0.8, 0.0), brows=0.9, mood='alert', tilt=0.08)])
EP.shot('why', lines=['w3'], pre=0.5, post=0.8, **NOPUD,
        cam=move(frame_on(W_SIT, 'whisker', zoom=2.4), frame_on(W_SIT, 'whisker', zoom=2.75)),
        actors=[Actor('whisker', 'sit', at=W_SIT, look=(0.7, 0.1), eye=0.5, smile=0.45, blink=False)])
EP.shot('paw', lines=['w3b'], pre=0.5, gap=0.8, post=0.8, **NOPUD,
        cam=move((BIG[0], 1620, 2.3), (BIG[0], 1610, 2.6)),
        props_front=[('jar', BIG[0], BIG[1], 1.9, dict(arm=1, held=1,
                      reach=lambda tl, d: 0.63 + 0.37 * (0.5 + 0.5 * math.cos(tl * 2.4)) ** 2))])


def _open(a, b):      # eased 0..1 between fractions a..b of the shot
    return lambda tl, d: smooth(min(max((tl / d - a) / (b - a), 0), 1))


EP.shot('letgo', lines=['n7'], pre=0.5, post=1.2, music='reveal', **NOPUD, sfx=[(5.9, 'tap'), (7.6, 'whoosh')],
        cam=move((BIG[0], 1610, 2.6), (BIG[0], 1590, 2.2)),
        props_front=[('jar', BIG[0], BIG[1], 1.9, dict(
            arm=1, fist=lambda tl, d: 1 - _open(0.36, 0.50)(tl, d), held=lambda tl, d: 1 - _open(0.46, 0.47)(tl, d),
            reach=lambda tl, d: 0.9 - 0.9 * _open(0.62, 0.80)(tl, d)))])
T_FREE = (640, 1770)
JAR_REST = ('jar', 770, 1806, 0.62, dict(rot=0.0))
EP.shot('nothing', lines=['t4', 'w4'], pre=0.6, gap=1.0, post=1.1, music='sad', **NOPUD,
        cam=move((560, 1640, 1.9), (550, 1640, 2.05)), props_front=[JAR_REST],
        actors=[Actor('whisker', 'sit', at=W_SIT, look=(0.8, 0.1), eye=0.5, smile=0.5),
                Actor('tiger', 'lick', at=T_FREE, brows=-0.5, look=(-0.3, 0.6), head_dy=6)])


def megh_x(tl, d):
    return lerp(1180, 940, min(max((tl - 5.0) / 4.5, 0), 1))


EP.shot('look_around', lines=['n8'], pre=0.6, post=1.0, music='reveal', **NOPUD, rays=lambda tl, d: 0.25 + 0.4 * tl / d,
        sfx=[(1.0, 'bell'), (4.6, 'footsteps')],
        cam=move(frame_on(T_FREE, 'tiger', zoom=2.5), (560, 1330, 1.12), 0.8, 9.0),
        props_back=[JAR_REST], props_front=[('paratha', lambda tl, d: megh_x(tl, d) - 66, 1722, 0.55)],
        actors=[Actor('whisker', 'sit', at=W_SIT, look=(0.6, -0.2), eye=0.4, smile=0.6),
                Actor('megh', 'walk', at=(1180, 1790), to=(940, 1790), move=(5.0, 9.5), then=None, face=-1),
                Actor('tiger', 'sit', at=T_FREE, look=lambda tl, d: (math.sin(tl * 0.8) * 0.8, -0.35),
                      eye=1, smile=ease(0, 0.7, 3, 6), tilt=lambda tl, d: 0.08 * math.sin(tl * 0.8))])
EP.shot('admit', lines=['t5', 'w5'], pre=0.5, gap=0.9, post=0.9, music='wise', **NOPUD,
        cam=move((545, 1650, 1.95), (540, 1650, 2.15)), props_front=[JAR_REST],
        actors=[Actor('whisker', 'sit', at=W_SIT, look=(0.8, 0.1), eye=0.5, smile=0.5),
                Actor('tiger', 'sit', at=T_FREE, look=(-0.8, 0.1), smile=0.4, tilt=0.12, head_dy=4)])
EP.shot('feast', lines=['n9'], pre=0.6, post=1.4, music='finale', **NOPUD, rays=0.55,
        cam=move((600, 1640, 2.0), (600, 1620, 1.7)),
        props_front=[('paratha', 600, 1790, 1.7, dict(parts=3, spread=ease(0, 1, 0.8, 2.6)))],
        actors=[Actor('megh', 'sit', at=(770, 1745), look=(-0.6, 0.6), smile=0.8, eye=0.75),
                Actor('whisker', 'sit', at=(420, 1760), look=(0.6, 0.6), smile=0.8, eye=0.45),
                Actor('tiger', 'sit', at=(600, 1722), look=(0, 0.8), smile=1, eye=ease(1, 0.5, 3, 5),
                      mouth=lambda tl, d: 0.5 * abs(math.sin(tl * 7)) if tl > d * 0.55 else 0.0)])


def sp_x(tl, d):
    return lerp(1010, 722, smooth(min(max((tl - 2.2) / 2.6, 0), 1)))


EP.shot('sparrow', lines=['n10'], pre=0.6, post=1.6, card='Later', fade=True, music='calm', **NOPUD, tod='sunset',
        rays=0.4, sfx=[(0.5, 'tap')],
        cam=move((560, 1650, 1.8), (575, 1660, 2.05)),
        props_front=[('jar', 560, 1800, 0.62, dict(rot=-LYING, fish=0)), ('dfish', 668, 1792, 0.62, dict(glow=0.5)),
                     ('sparrow', sp_x, lambda tl, d: 1796 - abs(math.sin(tl * 7)) * 14 * (1 if 2.2 < tl < 4.8 else 0), 1.0,
                      dict(face=-1, peck=ease(0, 1, 4.9, 5.3)))],
        actors=[Actor('tiger', 'curl', at=(400, 1790), eye=0.85, head_lift=0.35, look=(0.8, 0.1), smile=ease(0.2, 1, 4, 6))])
EP.shot('end', lines=['w6'], pre=0.8, post=3.5, **NOPUD, tod='sunset', rays=0.5, cam=move((600, 1480, 1.3), (600, 1470, 1.42)),
        
        actors=[Actor('megh', 'curl', at=(820, 1750), eye=0.0, smile=0.8),
                Actor('whisker', 'sit', at=(400, 1760), look=(0.5, -0.2), eye=0.35, smile=0.9),
                Actor('tiger', 'sit', at=(610, 1722), look=(-0.5, -0.3), eye=0.8, smile=1)])
