"""Episode 14: The Courage Not to Dare (bravery). Sheru the dog, the chemist's shop, the wall and the moth
are episode props, registered here only (no shared framework changes)."""
import numpy as np
from whisker.engine import *
from whisker import score as _sc

S = SPOTS
EP = Episode(
    id='ep14', title='The Courage Not to Dare',
    nugget="True courage doesn't need to prove itself.",
    nugget_sub="Sometimes it is saying no when everyone is watching, and stepping forward, calmly, when someone truly needs you.",
    source='Tao Te Ching, chapter 73', tod='sunset', rain=False, seed=14)

EP.lines([
    ('n1', 'narrator', 'At the far end of the lane lived Sheru, the big brown street dog.'),
    ('n1b', 'narrator', "He did not like cats anywhere near his patch, outside the chemist's shop."),
    ('k1', 'kaalu', "A real cat would walk right past Sheru's nose. Slowly. Tail up."),
    ('k1b', 'kaalu', 'Unless some cats are scared.'),
    ('t1', 'tiger', "I'm not scared!"),
    ('k2', 'kaalu', 'Prove it. Tomorrow. Everyone will watch.'),
    ('n2', 'narrator', "That night, Tiger couldn't sleep."),
    ('t2', 'tiger', "If I don't do it, everyone will think I'm a coward. Whisker, what does a brave cat do?"),
    ('w1', 'whisker', 'There are two kinds of brave. One is brave enough to dare. That kind often gets killed.'),
    ('w2', 'whisker', 'The other is brave enough not to dare. That kind lives, to be brave again.'),
    ('t3', 'tiger', 'But not daring looks like being scared.'),
    ('w3', 'whisker', 'Yes. That is why it takes more courage.'),
    ('n3', 'narrator', 'Every cat in the alley had come.'),
    ('k3', 'kaalu', 'Well?'),
    ('t4', 'tiger', "No. I'm not doing it."),
    ('t4b', 'tiger', "Walking past a dog to prove something to you isn't brave. It's just silly."),
    ('n4', 'narrator', "Kaalu laughed. A few others laughed too. But Tiger didn't look away."),
    ('n5', 'narrator', 'Just then, little Mithu went tumbling off the end of the wall, chasing a moth...'),
    ('n6', 'narrator', '...and landed right in front of Sheru.'),
    ('n6b', 'narrator', 'Sheru growled. Mithu froze.'),
    ('n7', 'narrator', 'On the wall, nobody moved.'),
    ('n7b', 'narrator', 'Tiger was already walking.'),
    ('n8', 'narrator', 'Not running. Not hissing. Slowly, quietly, the way Whisker walked through everything.'),
    ('n9', 'narrator', 'Tiger stood between the kitten and the dog, and simply waited. Calm, like a stone in a river.'),
    ('n10', 'narrator', 'After a long, long moment, Sheru huffed, laid his head on his paws, and closed his eyes.'),
    ('n11', 'narrator', 'Tiger and Mithu walked back up the lane together. Nobody on the wall said a word.'),
    ('t5', 'tiger', 'I was so scared, Whisker. Both times.'),
    ('w4', 'whisker', 'That is the only kind of brave there is, little one.'),
    ('w4b', 'whisker', "The kind that's scared, and does the right thing anyway."),
    ('w5', 'whisker', "True courage doesn't need to prove itself."),
])

# ------------------------------------------------------------------ episode props
D_BODY, D_SHADE, D_LIGHT, D_EAR = '#a06c3a', '#7d5129', '#d2a56e', '#5e3d1f'


def sheru(ctx, x, y, s=1.0, t=0.0, head=0.0, growl=0.0, eye=0.0, sniff=0.0, look=0.0):
    """Big brown street dog lying down, facing right. head 0 = on paws, 1 = raised. (x, y) = ground centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    br = 1 + 0.03 * math.sin(t * 1.5)
    setc(ctx, (0.05, 0.03, 0.05, 0.28))
    ellipse(ctx, 10, 2, 300, 24)
    ctx.fill()
    jit = growl * math.sin(t * 43) * 2.2
    hx = lerp(258, 205, head) + sniff * 34
    hy = lerp(-56, -208, head) + jit + sniff * 26
    # tail
    wag = math.sin(t * 1.3) * 5
    for lw, col in ((34, LINE), (26, D_BODY)):
        ctx.move_to(-185, -52)
        ctx.curve_to(-255, -62, -300, -34, -335, -14 + wag)
        ctx.set_line_width(lw)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        setc(ctx, col)
        ctx.stroke()
    # far front paw
    ctx.rectangle(150, -44, 128, 26)
    fill_stroke(ctx, D_SHADE, 4)
    shapes = [lambda: ellipse(ctx, -120, -82, 104, 82 * br),
              lambda: ellipse(ctx, 10, -84, 190, 78 * br),
              lambda: ellipse(ctx, 138, -92, 86, 84),
              lambda: poly(ctx, [(96, -150), (190, -40), (hx + 26, hy + 44), (hx - 56, hy - 6)])]
    for f in shapes:
        f()
        setc(ctx, LINE)
        ctx.set_line_width(8)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke()
    for f in shapes:
        f()
        setc(ctx, D_BODY)
        ctx.fill()
    # shading and belly
    ctx.save()
    shapes[1]()
    ctx.clip()
    setc(ctx, D_SHADE)
    ellipse(ctx, 0, -18, 200, 30)
    ctx.fill()
    setc(ctx, mix(D_BODY, '#ffffff', 0.18))
    ellipse(ctx, 10, -150, 150, 22)
    ctx.fill()
    ctx.restore()
    setc(ctx, D_LIGHT)
    ellipse(ctx, 150, -62, 46, 40)
    ctx.fill()
    # haunch line
    ctx.arc(-110, -78, 84, -2.3, -0.2)
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    # hind paw and near front paw
    ellipse(ctx, -52, -16, 74, 19)
    fill_stroke(ctx, D_LIGHT, 4)
    ctx.move_to(150, -30)
    ctx.line_to(272, -30)
    ctx.curve_to(296, -30, 296, -2, 272, -2)
    ctx.line_to(150, -2)
    ctx.close_path()
    fill_stroke(ctx, D_LIGHT, 4)
    for k in (258, 274):
        ctx.move_to(k, -8)
        ctx.line_to(k + 6, -2)
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
    # head
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(lerp(0.22, -0.05, head) + sniff * 0.15)
    ellipse(ctx, 62, 16, 54, 32)          # snout
    fill_stroke(ctx, D_LIGHT, 4)
    ellipse(ctx, 0, 0, 62, 58)            # skull
    fill_stroke(ctx, D_BODY, 4)
    setc(ctx, D_LIGHT)
    ellipse(ctx, 40, 20, 36, 24)
    ctx.fill()
    # mouth, lips, teeth
    lip = growl * 12
    ctx.move_to(108, 30)
    ctx.curve_to(80, 40 - lip, 50, 42 - lip, 22, 34)
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    if growl > 0.08:
        ctx.move_to(104, 30)
        ctx.curve_to(80, 40 - lip, 50, 42 - lip, 30, 36)
        ctx.line_to(34, 36 + 10 * growl)
        ctx.curve_to(56, 46 + 6 * growl, 80, 44 + 6 * growl, 102, 34 + 8 * growl)
        ctx.close_path()
        fill_stroke(ctx, '#5a1f22', 3)
        setc(ctx, '#fffbea')
        for k in range(5):
            tx = 40 + k * 14
            ty = 40 - lip * 0.8 - (k - 2) ** 2 * 0.6
            poly(ctx, [(tx - 5, ty), (tx + 5, ty), (tx, ty + 6 + 8 * growl)])
            ctx.fill()
    ellipse(ctx, 110, 6 + math.sin(t * 9) * 2 * sniff, 15, 12)   # nose
    setc(ctx, '#1b1413')
    ctx.fill()
    # eye
    if eye < 0.15:
        ctx.arc(22, -10, 13, 0.25, math.pi - 0.25)
        setc(ctx, LINE)
        ctx.set_line_width(4)
        ctx.stroke()
    else:
        ellipse(ctx, 22, -14, 14, 14 * eye)
        fill_stroke(ctx, '#fff6e0', 3)
        setc(ctx, '#2a1a10')
        ellipse(ctx, 26 + look * 5, -13, 7.5, min(8, 13 * eye))
        ctx.fill()
        setc(ctx, '#ffffff')
        ellipse(ctx, 28 + look * 5, -16, 2.2, 2.2)
        ctx.fill()
        ctx.move_to(0, -34 - 4 * (1 - growl))
        ctx.line_to(42, -30 + 12 * growl)
        setc(ctx, LINE)
        ctx.set_line_width(6)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    # floppy ear
    tw = math.sin(t * 0.9) ** 16 * 8
    ctx.move_to(-22, -52)
    ctx.curve_to(-70, -50 - tw, -84, 6, -62, 40)
    ctx.curve_to(-40, 30, -16, 0, -6, -40)
    ctx.close_path()
    fill_stroke(ctx, D_EAR, 4)
    ctx.restore()
    ctx.restore()


def chemist(ctx, x, y, s=1.0, t=0.0):
    """Small chemist's shop front. (x, y) = ground centre."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rectangle(-170, -360, 340, 360)
    ctx.set_source(lin_grad(0, -360, 0, 0, [(0, '#eef2e4'), (1, '#c9d2bd')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.rectangle(-145, -300, 290, 190)          # open front, shelves
    fill_stroke(ctx, '#3b4a48', 4)
    rnd = random.Random(14)
    cols = ['#e8b04a', '#d9584a', '#6fb7a8', '#f3ead0', '#7d9fd1', '#b9d86a']
    for row in range(3):
        yy = -250 + row * 60
        ctx.rectangle(-145, yy, 290, 7)
        setc(ctx, '#a98a62')
        ctx.fill()
        xx = -135
        while xx < 125:
            w, h = rnd.uniform(14, 24), rnd.uniform(24, 44)
            ctx.rectangle(xx, yy - h, w, h)
            fill_stroke(ctx, rnd.choice(cols), 2)
            xx += w + rnd.uniform(4, 10)
    ctx.rectangle(-160, -112, 320, 112)          # counter
    ctx.set_source(lin_grad(0, -112, 0, 0, [(0, '#f6f7ef'), (1, '#b9c4b0')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(-160, -112, 320, 16)
    fill_stroke(ctx, '#2e8a55', 3)
    # sign board
    ctx.rectangle(-185, -440, 370, 86)
    fill_stroke(ctx, '#fbfbf2', 5)
    ctx.rectangle(-185, -440, 370, 86)
    setc(ctx, '#2e8a55')
    ctx.set_line_width(4)
    ctx.stroke()
    setc(ctx, '#2e8a55')
    ctx.rectangle(-160, -410, 54, 20)
    ctx.rectangle(-143, -427, 20, 54)
    ctx.fill()
    ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(50)
    ctx.move_to(-88, -380)
    ctx.show_text('CHEMIST')
    # little bulb over the sign
    a = 0.75 + 0.25 * math.sin(t * 3.1)
    ctx.set_source(rad_grad(0, -455, 2, 60, [(0, (1, 0.95, 0.7, 0.9 * a)), (1, (1, 0.9, 0.6, 0))]))
    ellipse(ctx, 0, -455, 60, 60)
    ctx.fill()
    ctx.restore()


def moth(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x + math.sin(t * 5.3) * 14 * s, y + math.sin(t * 7.9) * 12 * s)
    ctx.scale(s, s)
    f = 0.25 + 0.75 * abs(math.sin(t * 26))
    ctx.set_source(rad_grad(0, 0, 1, 34, [(0, (1, 0.97, 0.8, 0.5)), (1, (1, 0.95, 0.7, 0))]))
    ellipse(ctx, 0, 0, 34, 34)
    ctx.fill()
    for k in (-1, 1):
        poly(ctx, [(0, 0), (k * 16 * f, -14), (k * 20 * f, 4), (k * 8 * f, 10)])
        fill_stroke(ctx, '#f6edd2', 1.5)
    ellipse(ctx, 0, 0, 2.5, 8)
    setc(ctx, '#6a5a48')
    ctx.fill()
    ctx.restore()


def brickwall(ctx, x, y, s=1.0, t=0.0, w=820, h=760):
    """Low brick wall the cats sit on. (x, y) = top-left corner of the top edge."""
    rnd = random.Random(73)
    ctx.rectangle(x, y, w, h)
    setc(ctx, '#6e3a2a')
    ctx.fill()
    bh, bw = 46, 104
    row = 0
    yy = y + 26
    while yy < y + h:
        xx = x - (bw / 2 if row % 2 else 0)
        while xx < x + w:
            x0, x1 = max(xx + 3, x), min(xx + bw - 3, x + w)
            if x1 > x0:
                ctx.rectangle(x0, yy + 3, x1 - x0, bh - 6)
                setc(ctx, mix('#b25c3c', rnd.choice(['#c9774e', '#9a4a32', '#b9603f', '#a55236']), rnd.random()))
                ctx.fill()
            xx += bw
        yy += bh
        row += 1
    ctx.rectangle(x, y, w, h)
    ctx.set_source(lin_grad(0, y, 0, y + h, [(0, (0, 0, 0, 0)), (1, (0.1, 0.04, 0.1, 0.55))]))
    ctx.fill()
    ctx.rectangle(x - 10, y - 6, w + 10, 34)      # coping stones
    ctx.set_source(lin_grad(0, y - 6, 0, y + 28, [(0, '#e2cfb0'), (1, '#a88f72')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    for k in range(1, 7):
        ctx.move_to(x + k * w / 7, y - 6)
        ctx.line_to(x + k * w / 7, y + 28)
        setc(ctx, LINE, 0.5)
        ctx.set_line_width(2)
        ctx.stroke()
    ctx.rectangle(x - 10, y - 6, 12, h)           # end pier
    fill_stroke(ctx, '#8a4a34', 4)


PROPS.update(sheru=sheru, chemist=chemist, moth=moth, brickwall=brickwall)

# ------------------------------------------------------------------ episode sounds (growl, huff)
if not getattr(_sc.Mix, '_ep14', False):
    _orig_sfx = _sc.Mix.sfx_at

    def _sfx(self, t, name):
        SR = _sc.SR
        if name in ('growl', 'growl_low'):
            secs = 2.8 if name == 'growl' else 4.0
            m = int(secs * SR)
            tm = np.arange(m) / SR
            f = 74 * (1 + 0.05 * np.sin(2 * np.pi * 4.3 * tm))
            ph = np.cumsum(f) / SR
            saw = 2 * (ph % 1) - 1
            rough = 0.55 + 0.45 * np.sin(2 * np.pi * 24 * tm)
            s = _sc.lp(saw, 420) * rough + _sc.lp(self.rng.standard_normal(m), 260) * 1.2 * rough
            env = np.sin(np.pi * np.clip(tm / secs, 0, 1)) ** 0.6
            self.add(self.sfx, t, s * env, 0.30 if name == 'growl' else 0.16)
        elif name == 'huff':
            m = int(0.7 * SR)
            tm = np.arange(m) / SR
            s = _sc.lp(self.rng.standard_normal(m), 900) * np.sin(np.pi * tm / 0.7) ** 2 * np.exp(-tm * 2)
            self.add(self.sfx, t, s, 0.5)
        else:
            _orig_sfx(self, t, name)

    _sc.Mix.sfx_at = _sfx
    _sc.Mix._ep14 = True


class Path(Actor):
    """Actor whose place and pose come from fn(tl, d) -> (x, y, pose)."""
    def __init__(self, char, fn, **kw):
        super().__init__(char, 'sit', **kw)
        self.fn = fn

    def draw(self, ctx, tl, tg, d, ep):
        x, y, self.pose = self.fn(tl, d)
        self.at = (x, y)
        super().draw(ctx, tl, tg, d, ep)


# ------------------------------------------------------------------ staging
NOPUD = dict(puddle_on=False)
SHOP = ('chemist', 350, 1196, 0.5)
DOG = (372, 1232)
DS = 0.56


def dog(**k):
    return ('sheru', DOG[0], DOG[1], DS, k)


WY = 1640                                   # top of the wall
WALL = ('brickwall', 330, WY, 1.0)
WS = 0.85
MX, GX, TX, KX, BX = 405, 535, 675, 825, 965    # Mithu, Megh, Tiger, Kaalu, Bruno on the wall
on_wall = lambda ch, x, **k: Actor(ch, 'sit', at=(x, WY + 4), scale=WS, **k)
GROUP = (690, 1450, 1.45)
T_CLOSE = (TX, 1485, 2.7)
# night: Whisker and Tiger on two blue drums
DR1, DR2 = ('drum', 385, 1725, 1.05), ('drum', 645, 1725, 1.05)
W_DRUM, T_DRUM = (392, 1486), (645, 1486)
NIGHT = dict(tod='night', tint=(0.74, 0.8, 1.02), glow=1.0, **NOPUD)
TWO = (515, 1350, 1.9)
MITHU_DOWN = (692, 1236)
T_STAND = (618, 1240)
GS = depth_scale(1236)

EP.shot('title', dur=4.0, cam=move((540, 760, 1.02), (540, 960, 1.02)), music='intro', **NOPUD, rays=0.3,
        props_back=[SHOP, dog()])
EP.shot('sheru', lines=['n1', 'n1b'], pre=0.3, gap=0.4, post=0.4, **NOPUD, rays=0.25,
        cam=move((500, 1090, 1.7), (450, 1110, 2.9)), sfx=[(7.2, 'growl_low')],
        props_back=[SHOP, dog(head=ease(0, 1, 5.8, 6.8), eye=ease(0, 0.8, 5.6, 6.2), growl=ease(0, 0.6, 6.9, 7.8))])
EP.shot('dare', lines=['k1', 'k1b'], pre=0.3, gap=0.4, post=0.3, music='playful', **NOPUD,
        cam=move(GROUP, (745, 1470, 1.85)), props_back=[WALL],
        actors=[on_wall('mithu', MX, look=(-0.6, -0.4)),
                on_wall('megh', GX, look=(0.7, 0.1), tilt=0.1),
                on_wall('tiger', TX, look=(0.7, 0.3), brows=ease(0, 0.8), smile=0),
                on_wall('kaalu', KX, look=lambda tl, d: (-0.9 if tl > d * 0.55 else 0, 0), smile=1, brows=0.8,
                        tilt=lambda tl, d: -0.12 if tl > d * 0.55 else 0.05, tail=0.6),
                on_wall('bruno', BX, look=(-0.7, 0.2), eye=0.8)])
EP.shot('not_scared', lines=['t1'], pre=0.3, post=0.5, music='tension', **NOPUD,
        cam=move(T_CLOSE, (TX, 1485, 3.0), shake=0.15), props_back=[WALL],
        actors=[on_wall('megh', GX, look=(0.8, 0)),
                on_wall('tiger', TX, look=(0.8, -0.1), brows=1.2, mood='alert', fur_spiky=1),
                on_wall('kaalu', KX, look=(-0.9, 0), smile=1, brows=0.8)])
EP.shot('prove', lines=['k2'], pre=0.3, post=0.5, **NOPUD, cam=move((750, 1470, 2.1), (760, 1470, 2.3)), props_back=[WALL],
        actors=[on_wall('megh', GX, look=(0.8, 0.1), brows=-0.3),
                on_wall('tiger', TX, look=(0.6, 0.5), brows=0.5, fur_spiky=ease(1, 0.3), head_dy=ease(0, 10)),
                on_wall('kaalu', KX, look=(-0.9, 0.1), smile=1, brows=1, tilt=-0.15),
                on_wall('bruno', BX, look=(-0.7, 0.4), eye=0.7, brows=-0.4)])
EP.shot('night', lines=['n2', 't2'], pre=0.7, gap=0.8, post=0.4, fade=True, music='sad', **NIGHT,
        cam=move((640, 430, 1.3), TWO, 0.3, 4.2), props_front=[DR1, DR2],
        actors=[Actor('whisker', 'curl', at=W_DRUM, scale=0.62, eye=0.25, eye_open_r=0.25),
                Actor('tiger', 'sit', at=T_DRUM, scale=0.8, look=lambda tl, d: (0.2, -0.8) if tl < 7 else (-0.8, 0.1),
                      brows=-0.5, head_dy=4)])
EP.shot('two_kinds', lines=['w1', 'w2'], pre=0.4, gap=0.7, post=0.5, music='wise', **NIGHT,
        cam=move((430, 1400, 2.5), (420, 1400, 3.0)), props_front=[DR1, DR2],
        actors=[Actor('whisker', 'curl', at=W_DRUM, scale=0.62, eye=0.55, eye_open_r=0.55, head_lift=0.35, look=(0.6, -0.2),
                      smile=0.3),
                Actor('tiger', 'sit', at=T_DRUM, scale=0.8, look=(-0.8, 0.1), brows=-0.3)])
EP.shot('looks_scared', lines=['t3', 'w3'], pre=0.3, gap=0.8, post=0.5, **NIGHT,
        cam=move(TWO, (515, 1360, 2.1)), props_front=[DR1, DR2],
        actors=[Actor('whisker', 'curl', at=W_DRUM, scale=0.62, eye=0.5, eye_open_r=0.5, head_lift=0.35, look=(0.7, 0),
                      smile=0.6),
                Actor('tiger', 'sit', at=T_DRUM, scale=0.8, look=(-0.8, 0.2), brows=-0.6, tilt=0.15)])
EP.shot('next_evening', lines=['n3', 'k3'], pre=1.0, gap=0.9, post=0.5, card='The next evening', fade=True,
        music='tension', tod='dusk', **NOPUD, cam=move((560, 1230, 1.12), (700, 1450, 1.5), 0.5, 5.5),
        props_back=[SHOP, dog(), WALL],
        actors=[on_wall('mithu', MX, look=(-0.7, -0.5), smile=0.6),
                on_wall('megh', GX, look=(0.7, 0.2), brows=-0.4),
                on_wall('tiger', TX, look=(0, 0.6), brows=-0.3, head_dy=8),
                on_wall('kaalu', KX, look=(-0.9, 0), smile=1, brows=0.8, tilt=-0.12, tail=0.6),
                on_wall('bruno', BX, look=(-0.8, 0.1), eye=0.8)])
EP.shot('no', lines=['t4', 't4b'], pre=1.0, gap=0.7, post=0.6, music='reveal', tod='dusk', **NOPUD,
        cam=move((TX, 1485, 3.0), (720, 1480, 2.2), 2.0, 5.0), props_back=[WALL],
        actors=[on_wall('megh', GX, look=(0.8, 0), smile=ease(0, 0.6, 3, 5)),
                on_wall('tiger', TX, look=lambda tl, d: (0, 0.5) if tl < 1.0 else (0.85, -0.05),
                        eye=lambda tl, d: 0.15 if tl < 1.0 else 1, brows=0.5, head_dy=ease(8, -4, 0.6, 1.4)),
                on_wall('kaalu', KX, look=(-0.9, 0), smile=ease(1, 0, 1.5, 3), brows=0.6),
                on_wall('bruno', BX, look=(-0.8, 0), eye=0.9)])
EP.shot('laugh', lines=['n4'], pre=0.3, post=0.5, music='tension', tod='dusk', **NOPUD,
        cam=move((720, 1470, 1.7), (690, 1480, 2.5)), props_back=[WALL],
        actors=[on_wall('megh', GX, look=(0.8, 0.1), brows=-0.5),
                on_wall('tiger', TX, look=(0.85, -0.05), brows=0.3, head_dy=-2, tail=0.2),
                on_wall('kaalu', KX, look=(-0.6, -0.5), eye=0.25, smile=1,
                        mouth=lambda tl, d: abs(math.sin(tl * 9)) * (0.9 if tl < d * 0.55 else 0),
                        tilt=lambda tl, d: 0.14 * math.sin(tl * 9) * (1 if tl < d * 0.55 else 0),
                        head_dy=lambda tl, d: -8 * abs(math.sin(tl * 9)) * (1 if tl < d * 0.55 else 0)),
                on_wall('bruno', BX, look=(-0.7, 0), smile=ease(0.8, 0, 3, 5), eye=0.7)])


def mithu_leap(tl, d):
    t0 = d * 0.7
    if tl < t0:
        return MX, WY + 4, 'sit'
    k = (tl - t0) / 1.0
    return MX - 250 * k, WY - 20 - 330 * k + 760 * k * k, 'run'


moth_x = lambda tl, d: lerp(330, 150, smooth((tl - d * 0.55) / 1.6))
EP.shot('moth', lines=['n5'], pre=0.5, post=0.3, music='playful', tod='dusk', **NOPUD,
        cam=move((520, 1470, 1.9), (470, 1500, 1.9), 2.5, 4.5), props_back=[WALL],
        props_front=[('moth', moth_x, lambda tl, d: 1440 + 30 * math.sin(tl * 2.2), 1.0)],
        sfx=[(0.3, 'meow')],
        actors=[Path('mithu', mithu_leap, scale=WS, look=(-0.8, -0.7), smile=1, paw_raise=lambda tl, d: 0.8 * abs(math.sin(tl * 4)),
                     face=-1),
                on_wall('megh', GX, look=(0.7, 0.2)),
                on_wall('tiger', TX, look=(0.85, -0.05), brows=0.3)])


def mithu_fall(tl, d):
    k = min(tl / 0.55, 1)
    j = math.sin(tl * 46) * 1.6 if tl > 1.6 else 0
    return MITHU_DOWN[0] + j, lerp(820, MITHU_DOWN[1], k * k), 'sit'


def mithu_down(shiver=1.4, **k):
    return Path('mithu', lambda tl, d: (MITHU_DOWN[0] + math.sin(tl * 46) * shiver, MITHU_DOWN[1], 'sit'), scale=GS, **k)
EP.shot('lands', lines=['n6', 'n6b'], pre=0.8, gap=1.0, post=0.5, music='tension', tod='dusk', **NOPUD,
        cam=move((500, 1130, 2.0), (510, 1140, 2.5), 0.6, 6.0, shake=0.25), sfx=[(0.55, 'thud'), (3.2, 'growl')],
        props_back=[SHOP, dog(head=ease(0, 1, 0.9, 1.7), eye=ease(0, 1, 0.7, 1.1), growl=ease(0, 1, 2.6, 3.6), look=1)],
        actors=[Path('mithu', mithu_fall, scale=GS, look=(-0.9, 0), mood='alert', brows=-0.8, fur_spiky=ease(0, 1, 1.0, 2.0))])
EP.shot('frozen', lines=['n7', 'n7b'], pre=0.4, gap=1.0, post=0.6, music='none', tod='dusk', **NOPUD,
        cam=move((700, 1460, 1.6), (690, 1470, 2.0)), props_back=[WALL], sfx=[(0.2, 'growl_low')],
        actors=[on_wall('megh', GX, look=lambda tl, d: (-0.9, 0.3) if tl < d * 0.5 else (0.6, 0.6), mood='alert', brows=-0.6),
                on_wall('kaalu', KX, look=lambda tl, d: (-0.9, 0.3) if tl < d * 0.55 else (-0.5, 0.7), mood='alert',
                        brows=-0.8, smile=0),
                on_wall('bruno', BX, look=(-0.9, 0.3), mood='alert', brows=-0.6)])
EP.shot('walking', lines=['n8'], pre=0.5, post=0.5, music='wise', tod='dusk', **NOPUD,
        cam=FnCam(lambda tl, d: (lerp(700, 560, smooth(tl / d)), lerp(1430, 1150, smooth(tl / d)), lerp(1.9, 2.5, smooth(tl / d)))),
        props_back=[SHOP, dog(head=1, eye=1, growl=0.8, look=1)], sfx=[(0.3, 'growl_low'), (4.6, 'growl_low')],
        actors=[mithu_down(look=(-0.9, 0), mood='alert', brows=-0.8, fur_spiky=1),
                Actor('tiger', 'walk', at=(790, 1590), to=T_STAND, move=(0.3, 9.5), then='sit', head_down=0.3, tail_up=0.12,
                      eye=0.7, look=(-0.4, 0.5))])
EP.shot('between', lines=['n9'], pre=0.4, post=0.8, tod='dusk', **NOPUD,
        cam=move((540, 1140, 2.5), (540, 1145, 2.9)), sfx=[(0.2, 'growl_low'), (4.0, 'growl_low')],
        props_back=[SHOP, dog(head=1, eye=1, growl=ease(0.8, 0.3), look=1)],
        actors=[mithu_down(look=(-0.8, 0.1), brows=-0.8, fur_spiky=ease(1, 0.3), shiver=0.9),
                Actor('tiger', 'sit', at=T_STAND, look=(-0.2, 0.75), eye=0.55, smile=0.2, tail=0.1)])
EP.shot('huff', lines=['n10'], pre=0.8, post=1.3, music='reveal', tod='dusk', **NOPUD,
        cam=move((535, 1150, 2.8), (520, 1160, 3.0)), sfx=[(4.3, 'huff')],
        props_back=[SHOP, dog(head=ease(1, 0, 5.2, 7.0), eye=ease(1, 0, 6.6, 7.6), growl=ease(0.3, 0, 0, 1.5),
                              sniff=lambda tl, d: math.sin(math.pi * min(max((tl - 1.2) / 2.6, 0), 1)), look=1)],
        actors=[mithu_down(look=(-0.8, 0.1), brows=-0.4, shiver=0.3),
                Actor('tiger', 'sit', at=T_STAND, look=(-0.2, 0.75), eye=0.55, smile=0.2, tail=0.1)])
EP.shot('back', lines=['n11'], pre=0.4, post=0.6, music='calm', tod='dusk', **NOPUD,
        cam=move((600, 1330, 1.35), (680, 1440, 1.6)), props_back=[SHOP, dog(), WALL],
        actors=[Actor('tiger', 'walk', at=(450, 1300), to=(250, 1620), move=(0, 9), then=None, tail_up=0.2, face=1),
                Actor('mithu', 'walk', at=(380, 1296), to=(150, 1640), move=(0, 9), then=None, tail_up=0.5, face=1),
                on_wall('megh', GX, look=(-0.8, 0.3), smile=0.7),
                on_wall('kaalu', KX, look=(-0.1, 0.9), eye=0.5, brows=-0.9, head_dy=12),
                on_wall('bruno', BX, look=(-0.8, 0.3), eye=0.9, brows=-0.3)])
EP.shot('scared', lines=['t5'], pre=1.0, post=0.6, fade=True, card='Later that night', music='calm', **NIGHT,
        cam=move((560, 1370, 2.2), (540, 1360, 2.0)), props_front=[DR1, DR2],
        actors=[Actor('whisker', 'curl', at=W_DRUM, scale=0.62, eye=0.5, eye_open_r=0.5, head_lift=0.35, look=(0.7, 0), smile=0.4),
                Path('tiger', lambda tl, d: (T_DRUM[0] + math.sin(tl * 38) * 1.6, T_DRUM[1], 'sit'), scale=0.8,
                     look=(-0.7, 0.5), brows=-0.8, head_dy=10, fur_spiky=0.5)])
EP.shot('only_brave', lines=['w4', 'w4b'], pre=0.6, gap=0.8, post=1.0, music='finale', **NIGHT,
        cam=move((430, 1400, 2.6), (420, 1400, 3.0)), props_front=[DR1, DR2],
        actors=[Actor('whisker', 'curl', at=W_DRUM, scale=0.62, eye=0.6, eye_open_r=0.6, head_lift=0.4, look=(0.7, 0), smile=1),
                Actor('tiger', 'sit', at=T_DRUM, scale=0.8, look=(-0.8, 0.2), brows=-0.3, smile=ease(0, 0.7))])
EP.shot('end', lines=['w5'], pre=0.6, post=3.5, **NIGHT, cam=move((530, 1040, 1.25), (520, 1100, 1.35)),
        props_front=[DR1, DR2],
        actors=[Actor('whisker', 'curl', at=W_DRUM, scale=0.62, smile=1),
                Actor('tiger', 'curl', at=T_DRUM, scale=0.8, smile=1)])
