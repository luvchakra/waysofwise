"""Episode 5: Enough Is a Feast (desires). Remade 2026-12-22 like ep01/ep02: Whisker is with Tiger first ('I'll love you
with a jar on'), tells about his ball of wool, and Tiger opens the paw himself. Voices: ElevenLabs (tts='eleven').
The glass jar, dried fish, paratha, sparrow and scent props live in this file only (registered into PROPS at import)."""
from whisker.engine import *
from whisker.remake import *
from whisker.sets import PROPS
from whisker.art import TIGER, foreleg

S = SPOTS
EP = Episode(
    id='ep05', title='Enough Is a Feast',
    nugget='Open your paw. You already have enough.',
    nugget_sub='One claw at a time. We will wait for you.',
    source='Tao Te Ching, chapter 46 · the Zen monkey trap', tod='morning', rain=False, seed=5, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', "[warmly] Have you ever wanted something so, so much, that you just couldn't let go of it? [amused] Well. Look at Tiger."),
    ('co2', 'tiger', "[panicked] Whisker! WHISKER! The jar's got me!"),
    ('co3', 'tiger', "[straining] It won't... let... go!"),
    ('co4', 'narrator', "[whispers] Now, a jar hasn't got any hands. So who was holding on to who?"),
    ('n1', 'narrator', '[warmly] That morning, the cook at the sweet shop threw out an old glass jar. And right at the bottom lay one little dried fish, golden and crunchy.'),
    ('t1', 'tiger', "[sniffs] Ooh. I smell fish. [excited] That's mine!"),
    ('n2', 'narrator', "[amused] The neck of the jar was very narrow. But Tiger's paw was very small. In it went... down, down... and snap! He had it."),
    ('n3', 'narrator', '[worried] Then Tiger pulled. [amused] And the paw did not come out.'),
    ('n4', 'narrator', '[playful] He tugged. He twisted. He dragged that jar all the way down the alley. Bump, bump, bump.'),
    ('w1', 'whisker', '[concerned] Tiger! Are you hurt?'),
    ('t2', 'tiger', "[upset] No. I'm STUCK. And everybody's laughing at me."),
    ('w2', 'whisker', "[gently] I'm not laughing. [softly] Let me sit down next to you. Are you scared?"),
    ('t3', 'tiger', '[softly] A little bit. [voice breaking] What if I have a jar on my paw for ever?'),
    ('w3', 'whisker', "[warmly] Then I'll love you with a jar on. [chuckles] It's quite a nice jar."),
    ('t4', 'tiger', "[giggles] It's a silly jar."),
    ('w4', 'whisker', '[curious] What does your paw feel like, in there?'),
    ('t5', 'tiger', "[thoughtful] Tight. Really tight. [softly] I'm squeezing the fish so hard, it aches."),
    ('w5', 'whisker', "[softly] I did that once, with a ball of blue wool. I held it for two whole days. I wouldn't eat. I wouldn't play. [chuckles] I was so afraid somebody would take it."),
    ('t6', 'tiger', '[curious] What happened to it?'),
    ('w6', 'whisker', '[warmly] I fell asleep, and my paw opened. And when I woke up, the wool was still there. And so was my breakfast.'),
    ('t7', 'tiger', "[thoughtful] Your paw opened... [nervous] But if I open mine, I'll lose my fish."),
    ('w7', 'whisker', "[gently] You might. I'll be right here, whatever you do."),
    ('n5', 'narrator', '[softly] Tiger looked at the fish. He looked at his paw. He took a big, wobbly breath. [whispers] And one by one... he let his claws go.'),
    ('t8', 'tiger', '[gasps] It came out! [relieved] Oh, it came out! Hello, paw!'),
    ('w8', 'whisker', '[laughs] Hello, paw! We missed you.'),
    ('t9', 'tiger', "[sad] But now I haven't got anything."),
    ('n6', 'narrator', "[softly] Then the wind went by, and the sun came over the wall, and it was warm on his back. He hadn't even noticed it was a sunny day."),
    ('m1', 'megh', "[warmly] Tiger! There you are! I've got paratha. It's too big for just me."),
    ('t10', 'tiger', "[surprised] For us? [thoughtful] Whisker... it was all here. The sun, and Megh, and you. I just couldn't see it. [giggles] I was looking in a jar."),
    ('n7', 'narrator', '[warmly] So they tore it in three, and they ate it in the sun.'),
    ('t11', 'tiger', '[curious] Is there something you hold on to really, really tight? [softly] What does it feel like?'),
    ('w9', 'whisker', "[warmly] It's hard, letting go. It's hard for me too."),
    ('n8', 'narrator', '[softly] Later, when nobody was pulling, the little fish slid out of the jar, all by itself. And a hungry sparrow came hopping by.'),
    ('t12', 'tiger', "[gently] Go on. You have it. [happy] I'm full up!"),
    ('w10', 'whisker', "[warmly] You don't have to let go all at once, little one. [softly] Just one claw at a time. We'll wait."),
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


def glass_jar(ctx, x, y, s=1.0, t=0.0, rot=0.0, fish=1.0, held=0.0, cat=None, reach=1.0, fist=1.0, glint=0.0, lift=0.0):
    """(x, y) = ground point under the jar. rot in radians (0 upright, -pi/2 lying with its neck to the left).
    cat=(x, y, scale) of the sitting Tiger draws HIS right foreleg from his own shoulder into the neck (put hide_leg=1 on
    Tiger, so that he has two front legs and not three); reach -1 = the paw is still on the ground, 0 = at the neck,
    1 = at the bottom; fist 1 closed, 0 open. held=1 puts the fish inside the fist. Local units: body 86 wide, 146 tall."""
    k = abs(math.sin(rot))
    # soft ground shadow
    setc(ctx, (0, 0, 0, 0.22))
    ellipse(ctx, x, y, (48 + 40 * k) * s, 11 * s)
    ctx.fill()
    cx, cy = x, y - (75 * abs(math.cos(rot)) + 43 * k) * s - lift * s

    def world(lx, ly):       # jar units -> picture
        a, b = lx * s, (ly + 75) * s
        return cx + a * math.cos(rot) - b * math.sin(rot), cy + a * math.sin(rot) + b * math.cos(rot)

    ctx.save()
    ctx.translate(cx, cy)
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
    fy = lerp(-150, -27, max(reach, 0))
    if fish > 0.5:
        if held > 0.5:
            _fish(ctx, 0, fy + 4, 1.0, 0.25)
        else:
            _fish(ctx, 2, -13, 1.0, 0.06)
    if cat:
        tx, ty, ts = cat
        ts *= CAST['tiger']['size']
        sh = (tx + 24 * ts, ty - 78 * ts)
        ctx.save()
        ctx.translate(0, -75)
        ctx.scale(1 / s, 1 / s)
        ctx.rotate(-rot)
        ctx.translate(-cx, -cy)      # back to picture units
        mouth, end = world(0, -150), world(0, fy)
        if reach < 0:                # on the way: up from the ground, over to the neck
            q = smooth(reach + 1)
            end = (lerp(tx + 24 * ts, mouth[0], q), lerp(ty - 6 * ts, mouth[1], q) - 26 * ts * math.sin(q * math.pi))
            pts, ang = [sh, end], (rot * q)
        else:
            pre = world(0, -176)     # the leg turns gently into the line of the neck
            pts = [((1 - u) ** 2 * sh[0] + 2 * u * (1 - u) * pre[0] + u * u * mouth[0],
                    (1 - u) ** 2 * sh[1] + 2 * u * (1 - u) * pre[1] + u * u * mouth[1]) for u in [i / 12 for i in range(13)]]
            pts, ang = pts + ([end] if fy > -149 else []), rot
        q = smooth(reach + 1) if reach < 0 else 1.0
        foreleg(ctx, TIGER, pts, ts, paw=(lerp(19, lerp(17, 24, fist), q), lerp(10, lerp(17, 21, fist), q)), ang=ang)
        ctx.restore()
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
LYING = -math.pi / 2
STUCK = -1.3                       # the jar on Tiger's paw: neck up towards his shoulder


def tug(tl, d):       # fist yanking up against the shoulders of the jar
    return 0.63 + 0.37 * (0.5 + 0.5 * math.cos(tl * 5.2)) ** 3

# room for each face alone, and nothing behind the blue drum
W_SIT, T_HELP, JAR_HELP = (330, 1795), (645, 1765), (744, 1792)
W_S = lambda **k: Actor('whisker', 'sit', at=W_SIT, **k)
T_H = lambda **k: Actor('tiger', 'sit', at=T_HELP, hide_leg=1, tail_side=-1, **k)      # his right front leg is the one in the jar


def on_paw(tx=T_HELP[0], dy=0.0, **k):
    """The jar on Tiger's paw, with his own leg going in. tx: Tiger's x (may move)."""
    at = lambda tl, d: (V(tx, tl, d), T_HELP[1] - V(dy, tl, d), depth_scale(T_HELP[1]))
    return ('jar', lambda tl, d: V(tx, tl, d) + JAR_HELP[0] - T_HELP[0], JAR_HELP[1], 0.62, dict(dict(rot=STUCK, held=1, reach=0.8, cat=at), **k))


JH = dict(props_front=[on_paw()])
NEAR = lambda z0, z1, **k: move((690, 1715, z0), (690, 1715, z1), **k)       # Tiger and the jar, close
two = lambda z0=1.85, z1=2.0: move((510, 1640, z0), (510, 1640, z1))

# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.2, music='calm', **NOPUD, rays=0.3, cam=move((640, 1500, 1.5), (640, 1610, 1.9)),
        **JH, actors=[T_H(look=(0.8, 0.5), eye=1, brows=0.5, smile=-0.6, tilt=giggle(0.05, 5))])
EP.shot('cold2', lines=['co2', 'co3'], pre=0.1, gap=0.3, post=0.4, **NOPUD, cam=close('tiger', T_HELP, 1.9, 2.3), **JH,
        actors=[T_H(look=ease_look((-0.6, -0.1), (0.7, 0.7), 2.4, 3.0), brows=-0.9, mood='alert', smile=-1.4, fur_spiky=0.8, head_dx=shaky(2))])
EP.shot('cliffhanger', lines=['co4'], pre=0.3, post=0.8, **NOPUD, sfx=[(0.3, 'wahwah')], cam=NEAR(2.6, 3.3),
        props_front=[on_paw(reach=lambda tl, d: 0.63 + 0.3 * (0.5 + 0.5 * math.cos(tl * 2.6)) ** 3)],
        actors=[T_H(look=(0.8, 0.6), eye=1, brows=-0.6, smile=-0.6)])
intro_slot(EP, **NOPUD)
EP.shot('title', dur=4.2, cam=move((560, 900, 1.02), (600, 1080, 1.15)), music='intro', **NOPUD, rays=0.35,
        props_back=[JAR0], actors=[Actor('whisker', 'curl', at=S['CARD'])])

# ---- the fish
EP.shot('jar', lines=['n1'], pre=0.4, post=0.3, **NOPUD, rays=0.3, fade=True, music='morning', cam=move((SHOP[0], 1400, 2.3), (SHOP[0], 1408, 4.2)), props_back=[JAR0])
EP.shot('smell', lines=['t1'], pre=0.4, post=0.4, **NOPUD, cam=move((420, 1580, 1.7), (400, 1610, 2.2)),
        props_front=[('scent', SHOP[0], 1400, 1.0, dict(to=(372, 1622), amount=ease(0, 1, 0, 1.2)))], props_back=[JAR0],
        actors=[Actor('tiger', 'sit', at=(330, 1720), look=(0.8, -0.5), smile=ease(0, 1.2, 0.8, 1.6), head_dy=-6, tilt=giggle(0.1, 2.5))])
EP.shot('reach', lines=['n2'], pre=0.3, post=0.3, music='playful', **NOPUD, sfx=[(6.4, 'plop')], cam=NEAR(2.4, 2.9),
        props_front=[on_paw(reach=lambda tl, d: lerp(-1, 0, smooth((tl - 2.6) / 1.4)) + smooth((tl - 4.0) / 2.4), fist=ease(0.0, 1.0, 6.8, 7.3), held=ease(0, 1, 7.0, 7.2))],
        actors=[T_H(look=(0.9, 0.5), smile=0.8, brows=0.2, head_dx=ease(0, 8, 2.6, 4))])
EP.shot('stuck', lines=['n3'], pre=0.3, post=0.4, **NOPUD, sfx=[(3.2, 'wahwah')], cam=NEAR(2.9, 2.6, shake=0.25),
        props_front=[on_paw(reach=tug, rot=lambda tl, d: STUCK + 0.07 * math.sin(tl * 9))],
        actors=[T_H(look=(0.9, 0.5), brows=1.0, mood='alert', head_dx=lambda tl, d: 8 - 8 * (1 - (tug(tl, d) - 0.63) / 0.37), fur_spiky=ease(0, 1, 1.0, 2.5))])


def _shuffle(self, ctx, tl, tg, d, ep):
    ctx.save()
    ctx.translate(drag_x(tl, d) - T_HELP[0], -hop(tl, d))
    Actor.draw(self, ctx, tl, tg, d, ep)
    ctx.restore()


# he shuffles backwards on his bottom, hop by hop, and the jar bumps along with him
def drag_x(tl, d):
    u = min(tl / (d - 1.2), 1) * 6
    return lerp(860, T_HELP[0], (int(u) + smooth((u % 1) / 0.6)) / 6 if u < 6 else 1)


def hop(tl, d):
    u = min(tl / (d - 1.2), 1) * 6
    return 0.0 if u >= 6 else 16 * math.sin(math.pi * min((u % 1) / 0.6, 1))


EP.shot('drag', lines=['n4'], pre=0.2, post=0.4, **NOPUD, sfx=[(0.3, 'meow')],
        cam=FnCam(lambda tl, d: (lerp(700, 610, smooth(tl / d)), 1640, 1.6)),
        props_front=[on_paw(drag_x, hop, reach=0.7, lift=lambda tl, d: hop(tl, d) * 0.7, rot=lambda tl, d: STUCK + 0.10 * math.sin(tl * 11))],
        actors=[Actor('bruno', 'sit', at=(480, 1700), look=(0.8, 0.3), smile=1.2, eye=0.45,
                      head_dy=lambda tl, d: 5 * math.sin(tl * 16) if tl > 3 else 0.0),
                type('ShuffleTiger', (Actor,), {'draw': _shuffle})('tiger', 'sit', at=T_HELP, hide_leg=1, tail_side=-1, look=(0.8, 0.5), brows=0.9, smile=-1.0)])


# ---- with a jar on
EP.shot('hurt', lines=['w1', 't2'], pre=0.3, gap=0.3, post=0.4, music='sad', **NOPUD, cam=two(1.7, 1.9), **JH,
        actors=[Actor('whisker', 'walk', at=(170, 1790), to=W_SIT, move=(0.0, 1.4), then='sit', look=(0.8, 0.2), eye=1, brows=-0.7),
                T_H(look=ease_look((0.6, 0.6), (-0.8, 0), 1.4, 2.2), brows=lambda tl, d: 0.9 if tl < 5.4 else -0.8, smile=-1.5)])
EP.shot('not_laughing', lines=['w2'], pre=0.2, post=0.2, **NOPUD, cam=close('whisker', W_SIT, 1.9, 2.2), **JH,
        actors=[W_S(look=TO_R, eye=0.85, brows=-0.6, smile=0.5, tilt=0.08), T_H(look=TO_L, **SAD)])
EP.shot('for_ever', lines=['t3'], pre=0.2, post=0.4, **NOPUD, cam=close('tiger', T_HELP, 1.9, 2.4), props_front=[on_paw(), tear('tiger', T_HELP, side=-1, a=ease(0, 1, 2.5, 3.5))],
        actors=[W_S(look=TO_R), T_H(look=ease_look((-0.7, 0), (0.6, 0.8), 1.4, 2.4), eye=0.85, **SAD)])
EP.shot('love_jar', lines=['w3', 't4'], pre=0.2, gap=0.2, post=0.5, **NOPUD, cam=two(1.85, 2.05), **JH,
        actors=[W_S(look=ease_look((0.8, 0), (0.8, 0.7), 2.8, 3.5), eye=0.8, smile=1.2), T_H(look=ease_look((-0.8, 0), (0.6, 0.7), 5.5, 6.2), smile=ease(-1, 1.2, 3.5, 5), tilt=giggle(0.05))])
EP.shot('feels', lines=['w4', 't5'], pre=0.3, gap=0.4, post=0.4, music='calm', **NOPUD, cam=two(1.9, 2.1), **JH,
        actors=[W_S(look=TO_R, eye=0.85, smile=0.5), T_H(look=ease_look((-0.8, 0), (0.7, 0.8), 2.8, 3.8), eye=0.85, brows=-0.6, smile=-0.5)])
EP.shot('wool', lines=['w5'], pre=0.3, post=0.4, music='wise', **NOPUD, cam=two(1.85, 2.05), **JH,
        actors=[W_S(look=ease_look((0.7, 0), (-0.3, -0.5), 1.6, 2.6), eye=0.8, brows=-0.4, smile=ease(0.3, 0.9, 8, 9.5)), T_H(look=TO_L)])
EP.shot('breakfast', lines=['t6', 'w6'], pre=0.1, gap=0.3, post=0.4, **NOPUD, cam=two(1.9, 2.05), **JH,
        actors=[W_S(look=ease_look((0.8, 0), (0, -0.4), 3, 4), eye=0.8, smile=0.9), T_H(look=TO_L, eye=1, brows=-0.3, tilt=0.08)])
EP.shot('lose_fish', lines=['t7'], pre=0.3, post=0.3, **NOPUD, cam=close('tiger', T_HELP, 1.9, 2.3), **JH,
        actors=[W_S(look=TO_R), T_H(look=ease_look((-0.7, 0), (0.7, 0.7), 1.4, 2.4), eye=0.95, brows=-0.9, smile=-0.9)])
EP.shot('right_here', lines=['w7'], pre=0.2, post=0.5, **NOPUD, cam=two(1.95, 2.1), **JH,
        actors=[W_S(look=TO_R, eye=0.8, smile=0.8, tilt=0.1), T_H(look=TO_L)])


def _open(a, b):      # eased 0..1 between fractions a..b of the shot
    return lambda tl, d: smooth(min(max((tl / d - a) / (b - a), 0), 1))

EP.shot('letgo', lines=['n5'], pre=0.3, post=1.2, **NOPUD, sfx=[(11.8, 'plop')], cam=NEAR(2.5, 2.9),
        props_front=[on_paw(fist=lambda tl, d: 1 - _open(0.72, 0.9)(tl, d), held=lambda tl, d: 1 - _open(0.9, 0.91)(tl, d), reach=0.85)],
        actors=[T_H(look=ease_look((0.9, 0.6), (0.6, 0.9), 2, 4), brows=-0.8, head_dx=10, head_dy=ease(0, -8, 5, 6.5))])
T_FREE, JAR_REST = (650, 1770), ('jar', 800, 1806, 0.62, dict(rot=0.0))
T_F = lambda **k: Actor('tiger', 'sit', at=T_FREE, **k)
REST = dict(props_front=[JAR_REST])
EP.shot('hello_paw', lines=['t8', 'w8'], pre=0.1, gap=0.2, post=0.5, music='reveal', **NOPUD, sfx=[(0.2, 'tada')], cam=two(1.85, 2.0), **REST,
        actors=[W_S(look=TO_R, eye=0.8, smile=1.2), T_F(look=(-0.3, 0.5), eye=1, smile=1.3, paw_raise=lambda tl, d: 0.75 + 0.25 * math.sin(tl * 8))])
EP.shot('nothing', lines=['t9'], pre=0.4, post=0.4, **NOPUD, cam=close('tiger', T_FREE, 1.9, 2.3), **REST,
        actors=[W_S(look=TO_R), T_F(look=(0.5, 0.8), eye=0.8, head_dy=6, **SAD)])
EP.shot('sunny', lines=['n6'], pre=0.4, post=0.4, music='home', **NOPUD, rays=lambda tl, d: 0.2 + 0.5 * tl / d, sfx=[(1.0, 'bell')],
        cam=move((590, 1610, 2.1), (560, 1480, 1.35), 0.8, 8.0), **REST,
        actors=[W_S(look=(0.6, -0.2), eye=0.6, smile=0.7), T_F(look=lambda tl, d: (math.sin(tl * 0.8) * 0.8, lerp(0.6, -0.5, smooth((tl - 1.5) / 1.5))), smile=ease(-1, 0.9, 3, 6))])
M_AT = (832, 1735)
EP.shot('paratha', lines=['m1'], pre=0.9, post=0.3, **NOPUD, rays=0.6, cam=move((600, 1580, 1.45), (600, 1590, 1.55)),
        props_front=[JAR_REST, ('paratha', M_AT[0] - 70, 1712, 0.55, dict(show=lambda tl, d: 1 if tl > 1.5 else 0))],
        actors=[W_S(look=TO_R, smile=0.9), Actor('megh', 'walk', at=(1200, 1770), to=M_AT, move=(0, 1.5), face=-1, then='sit', look=(-0.7, 0.1), smile=1), T_F(look=(0.8, 0), eye=1, brows=-0.3, smile=0.6)])
EP.shot('all_here', lines=['t10'], pre=0.2, post=0.7, **NOPUD, rays=0.6, cam=move((750, 1610, 1.75), (755, 1605, 1.95)), **REST,
        actors=[Actor('megh', 'sit', at=M_AT, look=(-0.7, 0.1), smile=1), T_F(look=lambda tl, d: (0.7, 0) if tl < 1.4 else (math.sin((tl - 1.4) * 1.1) * -0.7, -0.2), eye=1, smile=ease(0.3, 1.2, 4, 9))])
EP.shot('feast', lines=['n7'], pre=0.4, post=0.8, **NOPUD, rays=0.55, cam=move((575, 1610, 1.6), (575, 1585, 1.5)),
        props_front=[('paratha', 590, 1795, 1.7, dict(parts=3, spread=ease(0, 1, 0.8, 2.6)))],
        actors=[Actor('megh', 'sit', at=(820, 1745), look=(-0.6, 0.6), smile=0.8, eye=0.75), Actor('whisker', 'sit', at=(345, 1765), look=(0.6, 0.6), smile=0.8, eye=0.6),
                Actor('tiger', 'sit', at=(600, 1722), look=(0, 0.8), smile=1, mouth=lambda tl, d: 0.5 * abs(math.sin(tl * 7)) if tl > d * 0.55 else 0.0)])
EP.shot('tiger_asks', lines=['t11'], pre=0.3, post=1.9, **NOPUD, rays=0.55, cam=close('tiger', T_FREE, 1.8, 2.4),
        actors=[W_S(look=TO_R, eye=0.7), T_F(look=EYES, eye=1, brows=-0.5, smile=0.4, tilt=ease(0, 0.14, 2, 3.4), paw_raise=ease(0, 0.6, 1, 2))])
EP.shot('hard_too', lines=['w9'], pre=0.2, post=0.7, **NOPUD, rays=0.55, cam=close('whisker', W_SIT, 1.8, 2.2),
        actors=[W_S(look=ease_look((0.7, 0), (0, 0), 2, 2.8), eye=0.85, smile=0.8, tilt=0.08)])


def sp_x(tl, d):
    return lerp(1010, 722, smooth(min(max((tl - 2.2) / 2.6, 0), 1)))

SPARROW = dict(tod='sunset', rays=0.4, **NOPUD)
EP.shot('sparrow', lines=['n8'], pre=0.6, post=0.3, card='Later', fade=True, music='calm', **SPARROW, sfx=[(6.4, 'chirp')], cam=move((560, 1650, 1.8), (560, 1660, 1.95)),
        props_front=[('jar', 560, 1800, 0.62, dict(rot=-LYING, fish=0)), ('dfish', ease(600, 668, 2.6, 4.0), 1792, 0.62, dict(glow=0.5)),
                     ('sparrow', lambda tl, d: sp_x(tl - 3.4, d) + 40, lambda tl, d: 1796 - abs(math.sin(tl * 7)) * 14 * (1 if 5.6 < tl < 8.2 else 0), 1.0, dict(face=-1))],
        actors=[Actor('tiger', 'curl', at=(400, 1790), eye=0.85, head_lift=0.35, look=(0.8, 0.1), smile=ease(0.2, 1, 6, 8))])
EP.shot('have_it', lines=['t12'], pre=0.3, post=4.2, **SPARROW, music='home', cam=move((540, 1660, 1.95), (560, 1600, 1.6), 1.5, 6),
        props_front=[('jar', 560, 1800, 0.62, dict(rot=-LYING, fish=0)), ('dfish', 668, 1792, 0.62, dict(glow=0.5)),
                     ('sparrow', ease(762, 722, 1.8, 2.8), 1796, 1.0, dict(face=-1, peck=ease(0, 1, 3.2, 3.6)))],
        actors=[Actor('tiger', 'curl', at=(400, 1790), eye=ease(0.95, 0.6, 3, 5), head_lift=0.4, look=(0.8, 0.1), smile=1.2)])
story_end(EP, 't12')
EP.shot('end', lines=['w10'], pre=0.8, post=3.5, **NOPUD, tod='sunset', rays=0.5, music='wise', cam=move((580, 1440, 1.25), (580, 1430, 1.36)),
        actors=[Actor('whisker', 'sit', at=(400, 1760), look=EYES, eye=0.8, smile=0.9), Actor('tiger', 'curl', at=(640, 1790), eye=0.0, smile=1)])

# time passes or the place changes here: dip to black instead of a hard cut
soften(EP, 'reach', 'drag', 'hurt', 'letgo', 'hello_paw', 'feast', 'tiger_asks')

# the 2:59 download copy: the stuck paw, the blue wool, letting go, the sunny day and the sparrow stay
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('smell', 'not_laughing', 'for_ever', 'love_jar', 'lose_fish', 'right_here', 'tiger_asks', 'hard_too'),
               hold={'have_it': 2.5, 'end': 2.0})
