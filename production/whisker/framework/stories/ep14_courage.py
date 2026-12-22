"""Episode 14: Tiger and the Big Dog Dare (was: The Courage Not to Dare) (bravery). Remade 2026-12-22 like season 1: Tiger tells Whisker he is scared,
Whisker tells how he once jumped half a drain, and Tiger says a small no. Voices: ElevenLabs (tts='eleven').
Sheru the dog, the chemist's shop, the wall and the moth are episode props, registered here only."""
import numpy as np
from whisker.engine import *
from whisker.remake import *
from whisker import score as _sc

S = SPOTS
EP = Episode(
    id='ep14', title='Tiger and the Big Dog Dare',
    nugget='Sometimes brave is very, very quiet.',
    source='Tao Te Ching, chapter 73', tod='sunset', rain=False, seed=14, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[warmly] What does a brave cat look like? [playful] Is he big? Is he loud? Does he walk right up to dogs?'),
    ('co2', 'kaalu', '[mocking] Are you scared, little Tiger?'),
    ('co3', 'tiger', "[defensive] I'm NOT scared!"),
    ('co4', 'narrator', '[whispers] But Tiger was scared. He was very scared. And tomorrow, the whole alley was coming to watch.'),
    ('n1', 'narrator', "[warmly] At the end of the lane, outside the chemist's shop, lived Sheru. Sheru was a very big dog. And he did not like cats anywhere near his patch."),
    ('k1', 'kaalu', "[slyly] A real cat would walk right past Sheru's nose. Slowly. With his tail up."),
    ('t1', 'tiger', '[nervous] Well... I could do that.'),
    ('k2', 'kaalu', "[mocking] Then do it. Tomorrow. We'll all come and watch."),
    ('n2', 'narrator', "[softly] That night, Tiger couldn't sleep."),
    ('t2', 'tiger', "[whispers] Whisker? If I don't do it, they'll all laugh at me. [voice breaking] But if I do it, Sheru might bite me."),
    ('w1', 'whisker', "[gently] Oh, Tiger. That's a very big worry to take to bed. [softly] I'm glad you told me."),
    ('t3', 'tiger', "[sad] Kaalu's never scared of anything."),
    ('w2', 'whisker', '[chuckles] Is that what he told you?'),
    ('w3', 'whisker', "[thoughtful] When I was as small as you, somebody dared me to jump over the big drain. [softly] My whole tummy said no. But I didn't want them to laugh at me."),
    ('t4', 'tiger', '[curious] Did you jump it?'),
    ('w4', 'whisker', '[amused] I jumped half of it. [laughs] I smelled for a week.'),
    ('t5', 'tiger', '[giggles] Poor Whisker!'),
    ('w5', 'whisker', "[softly] I wish I'd listened to my tummy. [gently] What does yours say?"),
    ('t6', 'tiger', '[quietly] It says no. [nervous] But saying no is even scarier than the dog.'),
    ('w6', 'whisker', "[warmly] I know it is. [softly] Whatever you say tomorrow, you're coming home to me."),
    ('n3', 'narrator', '[softly] The next evening, everybody came.'),
    ('k3', 'kaalu', '[slyly] Well? Off you go.'),
    ('t7', 'tiger', "[nervous] No. [bravely] No, thank you. I don't want to. And I'm not going to."),
    ('n4', 'narrator', "[sad] Kaalu laughed, and laughed. And Tiger's ears went very hot. But he didn't change his mind."),
    ('n5', 'narrator', '[playful] And just then, little Mithu saw a moth. She reached... and she reached... [gasps] and she fell right off the wall!'),
    ('n6', 'narrator', '[whispers] She landed right in front of Sheru. And Sheru growled.'),
    ('m1', 'mithu', '[scared] Tiger! Help!'),
    ('n7', 'narrator', '[whispers] Nobody on the wall moved. Not even Kaalu. [softly] But Tiger was already walking.'),
    ('t8', 'tiger', "[nervous] Hello, Sheru. [softly] She's only little. She fell. We're just going home."),
    ('n8', 'narrator', "[softly] He didn't run. He didn't hiss. He stood in front of Mithu, with his heart going bump, bump, bump. And he waited."),
    ('n9', 'narrator', '[relieved] And then that big, big dog went... huff. And he put his head down on his paws, and he shut his eyes.'),
    ('t9', 'tiger', "[whispers] Come on, Mithu. Nice and slowly. I've got you."),
    ('n10', 'narrator', '[warmly] And when they came back, nobody was laughing at all.'),
    ('k4', 'kaalu', "[quietly] I was too scared. [softly] I couldn't move."),
    ('t10', 'tiger', '[gently] I was scared too, Kaalu. [whispers] My knees are still wobbling.'),
    ('t11', 'tiger', '[softly] I was so scared, Whisker. Both times.'),
    ('w7', 'whisker', '[warmly] I know. I was watching you. [softly] I was scared too. And I was so proud.'),
    ('t12', 'tiger', '[curious] Did anybody ever dare you to do something? [softly] What did your tummy say?'),
    ('w8', 'whisker', "[gently] It's all right to say no. I'd still think you were brave."),
    ('t13', 'tiger', "[yawns] Whisker? My tummy's saying something else now. [sleepy] It says... goodnight."),
    ('w9', 'whisker', "[warmly] Brave isn't always big and loud, little one. [softly] Sometimes it's one very small no."),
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
        self.behind = kw.pop('behind', None)     # (shot seconds, y): from then on only what is above y shows
        super().__init__(char, 'sit', **kw)
        self.fn = fn

    def draw(self, ctx, tl, tg, d, ep):
        x, y, self.pose = self.fn(tl, d)
        self.at = (x, y)
        ctx.save()
        if self.behind and tl > self.behind[0]:
            ctx.rectangle(-400, -400, 1900, 400 + self.behind[1])
            ctx.clip()
        super().draw(ctx, tl, tg, d, ep)
        ctx.restore()

# ------------------------------------------------------------------ staging
NOPUD = dict(puddle_on=False)
SHOP = ('chemist', 350, 1196, 0.5)
DOG = (372, 1232)
DS = 0.56


def dog(**k):
    return ('sheru', DOG[0], DOG[1], DS, k)


WY = 1640                                   # top of the wall
WALL = ('brickwall', 330, WY, 1.0)
WS = 0.8
MX, GX, TX, KX = 408, 520, 640, 778         # Mithu, Megh, Tiger, Kaalu on the wall
on_wall = lambda ch, x, **k: Actor(ch, 'sit', at=(x, WY + 4), scale=WS, **k)
ONW = dict(props_back=[WALL])
GROUP = (620, 1490, 1.45)
twall = lambda k0=1.8, k1=2.2: close('tiger', (TX, WY + 4), k0, k1, scale=WS)
TK = lambda z0=2.2, z1=2.35: move((715, 1520, z0), (715, 1515, z1))        # Tiger and Kaalu
# night: Whisker and Tiger on two blue drums
DR1, DR2 = ('drum', 385, 1725, 1.05), ('drum', 645, 1725, 1.05)
W_DRUM, T_DRUM = (400, 1511), (640, 1511)
NIGHT = dict(tod='night', tint=(0.78, 0.83, 1.02), glow=1.0, **NOPUD, props_back=[DR1, DR2])
TWO = lambda z0=1.85, z1=2.0: move((505, 1370, z0), (505, 1365, z1))
W_D = lambda **k: Actor('whisker', 'sit', at=W_DRUM, scale=0.72, tail_side=-1, **k)
T_D = lambda **k: Actor('tiger', 'sit', at=T_DRUM, scale=0.78, **k)
cwd = lambda k0=1.7, k1=2.0: close('whisker', W_DRUM, k0, k1, scale=0.72)
ctd = lambda k0=1.8, k1=2.2: close('tiger', T_DRUM, k0, k1, scale=0.78)
MITHU_DOWN = (700, 1236)
T_STAND = (612, 1240)
GS = depth_scale(1236)
DUSK = dict(tod='dusk', **NOPUD)
RUDE = dict(smile=1, brows=0.8)

# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.2, music='calm', **NOPUD, rays=0.3, **ONW, cam=twall(1.6, 2.0),
        actors=[on_wall('tiger', TX, look=ease_look((0, 0.2), (-0.8, -0.3), 4.5, 5.5), eye=1, brows=-0.3, smile=0.2)])
EP.shot('cold2', lines=['co2', 'co3'], pre=0.1, gap=0.2, post=0.4, **NOPUD, **ONW, cam=TK(),
        actors=[on_wall('tiger', TX, look=(0.8, -0.1), brows=lambda tl, d: -0.6 if tl < 2.9 else 1.2, mood='alert', smile=-1.2, fur_spiky=ease(0, 1, 2.6, 3.1)),
                on_wall('kaalu', KX, look=(-0.9, 0.1), tilt=-0.12, **RUDE)])
EP.shot('cliffhanger', lines=['co4'], pre=0.3, post=0.9, **NOPUD, **ONW, cam=twall(1.7, 2.3),
        actors=[on_wall('tiger', TX, look=ease_look((0.5, 0), (0, 0.8), 1.5, 2.5), eye=1, brows=-0.9, smile=-1.2, head_dx=shaky(1.2))])
intro_slot(EP, **NOPUD)
EP.shot('title', dur=4.2, cam=move((540, 760, 1.02), (540, 960, 1.02)), music='intro', **NOPUD, rays=0.3, props_back=[SHOP, dog()])

# ---- the dare
EP.shot('sheru', lines=['n1'], pre=0.4, post=0.4, fade=True, music='morning', **NOPUD, rays=0.25,
        cam=move((500, 1090, 1.7), (450, 1110, 2.8)), sfx=[(9.6, 'growl_low')],
        props_back=[SHOP, dog(head=ease(0, 1, 7.4, 8.4), eye=ease(0, 0.8, 7.2, 7.8), growl=ease(0, 0.6, 8.6, 9.6))])
EP.shot('dare', lines=['k1'], pre=0.3, post=0.3, music='playful', **NOPUD, **ONW, cam=move(GROUP, (640, 1500, 1.6)),
        actors=[on_wall('mithu', MX, look=(0.8, -0.1)), on_wall('megh', GX, look=(0.7, 0.1), brows=-0.3),
                on_wall('tiger', TX, look=(0.8, 0), brows=-0.4), on_wall('kaalu', KX, look=(-0.7, 0), tilt=lambda tl, d: 0.06 * math.sin(tl * 1.8), **RUDE)])
EP.shot('do_it', lines=['t1', 'k2'], pre=0.2, gap=0.3, post=0.6, **NOPUD, **ONW, cam=TK(2.1, 2.35),
        actors=[on_wall('tiger', TX, look=ease_look((0.8, 0), (0, 0.8), 5, 6), brows=-0.8, smile=-0.8, head_dy=ease(0, 8, 5, 6)),
                on_wall('kaalu', KX, look=(-0.9, 0.1), tilt=-0.12, **RUDE)])

# ---- what does your tummy say?
EP.shot('night', lines=['n2'], pre=0.8, post=0.4, fade=True, music='sad', **NIGHT, cam=move((520, 560, 1.3), (515, 1380, 1.7), 0.3, 3.6),
        actors=[W_D(eye=0.0, smile=0.3), T_D(look=(0.2, -0.8), eye=1, brows=-0.7, smile=-0.8)])
EP.shot('worry', lines=['t2'], pre=0.3, post=0.4, **NIGHT, cam=ctd(1.8, 2.3),
        actors=[T_D(look=ease_look((-0.8, 0), (0, 0.7), 4.5, 5.5), eye=1, head_dy=ease(0, 6, 5, 6), **SAD)])
EP.shot('told_me', lines=['w1'], pre=0.3, post=0.3, **NIGHT, cam=TWO(1.8, 1.95),
        actors=[W_D(look=TO_R, eye=ease(0.2, 0.85, 0, 0.8), brows=-0.7, smile=0.5, tilt=0.07), T_D(look=TO_L, brows=-0.8, smile=-1.1)])
EP.shot('never_scared', lines=['t3', 'w2'], pre=0.2, gap=0.4, post=0.4, music='calm', **NIGHT, cam=TWO(1.9, 2.05),
        actors=[W_D(look=TO_R, eye=0.8, smile=1), T_D(look=ease_look((0, 0.7), (-0.7, 0), 2.6, 3.4), brows=-0.6, smile=-0.8)])
EP.shot('drain', lines=['w3'], pre=0.3, post=0.3, music='wise', **NIGHT, cam=cwd(1.7, 2.1),
        actors=[W_D(look=ease_look((0.7, 0), (-0.3, -0.5), 1.8, 2.8), eye=0.8, brows=ease(0, -0.7, 4, 6), smile=0.3)])
EP.shot('half_of_it', lines=['t4', 'w4', 't5'], pre=0.1, gap=0.3, post=0.5, music='playful', **NIGHT, cam=TWO(1.9, 2.1), sfx=[(4.0, 'plop')],
        actors=[W_D(look=ease_look((0.7, 0), (0.2, 0.5), 3.5, 4.5), eye=0.75, smile=1.2), T_D(look=TO_L, eye=1, smile=ease(0, 1.3, 3.4, 4.6), tilt=lambda tl, d: 0.07 * math.sin(tl * 9) if tl > 5 else 0.05)])
EP.shot('tummy', lines=['w5', 't6'], pre=0.3, gap=0.5, post=0.4, music='calm', **NIGHT, cam=TWO(1.9, 2.1),
        actors=[W_D(look=TO_R, eye=0.8, brows=-0.4, smile=0.5, tilt=0.06), T_D(look=lambda tl, d: (-0.7, 0) if tl < 5 or tl > 7 else (0, 0.8), eye=1, brows=-0.8, smile=-0.8)])
EP.shot('coming_home', lines=['w6'], pre=0.3, post=0.7, **NIGHT, cam=TWO(1.95, 2.2),
        actors=[W_D(look=TO_R, eye=0.75, smile=1, tilt=0.09), T_D(look=TO_L, eye=0.9, brows=-0.4, smile=ease(-0.5, 0.8, 3, 4.5))])

# ---- one small no
EP.shot('next_evening', lines=['n3', 'k3'], pre=1.0, gap=0.7, post=0.4, card='The next evening', fade=True,
        music='tension', **DUSK, cam=move((560, 1330, 1.15), (630, 1480, 1.5), 0.5, 4.5),
        props_back=[SHOP, dog(), WALL],
        actors=[on_wall('mithu', MX, look=(-0.7, -0.5), smile=0.6), on_wall('megh', GX, look=(0.7, 0.2), brows=-0.4),
                on_wall('tiger', TX, look=(0, 0.6), brows=-0.6, smile=-0.6, head_dy=8), on_wall('kaalu', KX, look=(-0.9, 0), tilt=-0.12, tail=0.6, **RUDE)])
EP.shot('no', lines=['t7'], pre=1.0, post=0.6, **DUSK, **ONW, cam=twall(1.9, 2.3),
        actors=[on_wall('tiger', TX, look=lambda tl, d: (0, 0.5) if tl < 1.0 else (0.8, -0.05), eye=lambda tl, d: 0.1 if tl < 1.0 else 1,
                        brows=ease(-0.8, 0.4, 2, 3.2), smile=-0.3, head_dy=ease(8, -4, 1.8, 3))])
EP.shot('laugh', lines=['n4'], pre=0.3, post=0.5, music='sad', **DUSK, **ONW, cam=TK(2.0, 2.35),
        actors=[on_wall('tiger', TX, look=ease_look((0.8, 0), (0, 0.7), 2, 3.5), brows=-0.8, smile=-1.3),
                on_wall('kaalu', KX, look=(-0.6, -0.5), eye=0.25, smile=1, mouth=lambda tl, d: abs(math.sin(tl * 9)) * (0.9 if tl < 3.6 else 0),
                        tilt=lambda tl, d: 0.14 * math.sin(tl * 9) * (1 if tl < 3.6 else 0))])

# ---- Mithu falls
T_FALL = 7.2                                 # seconds into the shot when she slips


def mithu_leap(tl, d):
    if tl < T_FALL:
        return MX - 14 * smooth((tl - 3) / 3), WY + 4, 'sit'
    k = (tl - T_FALL) / 1.0
    return MX - 14 + 130 * k, WY - 420 * k + 900 * k * k, 'run'       # a hop, then down behind the wall


moth_x = lambda tl, d: lerp(330, 170, smooth((tl - T_FALL + 1) / 1.6))
EP.shot('moth', lines=['n5'], pre=0.5, post=0.4, music='playful', **DUSK, cam=move((500, 1490, 1.75), (460, 1500, 1.75), 5.5, 7.5), **ONW,
        props_front=[('moth', moth_x, lambda tl, d: 1440 + 30 * math.sin(tl * 2.2), 1.0)], sfx=[(T_FALL, 'slide_down')],
        actors=[Path('mithu', mithu_leap, behind=(T_FALL + 0.24, WY - 14), scale=WS, look=(-0.8, -0.7), smile=1, paw_raise=lambda tl, d: 0.9 * abs(math.sin(tl * 2.4)), face=-1),
                on_wall('megh', GX, look=(0.7, 0.2)), on_wall('tiger', TX, look=(0.3, 0.7), brows=-0.7, smile=-1.1)])


def mithu_fall(tl, d):
    k = min(tl / 0.55, 1)
    j = math.sin(tl * 46) * 1.6 if tl > 1.6 else 0
    return MITHU_DOWN[0] + j, lerp(820, MITHU_DOWN[1], k * k), 'sit'


def mithu_down(shiver=1.4, **k):
    return Path('mithu', lambda tl, d: (MITHU_DOWN[0] + math.sin(tl * 46) * shiver, MITHU_DOWN[1], 'sit'), scale=GS, **k)


EP.shot('lands', lines=['n6', 'm1'], pre=0.8, gap=0.5, post=0.5, music='tension', **DUSK,
        cam=move((520, 1130, 1.9), (530, 1140, 2.2), 0.6, 6.0), sfx=[(0.55, 'plop'), (4.4, 'growl')],
        props_back=[SHOP, dog(head=ease(0, 1, 0.9, 1.7), eye=ease(0, 1, 0.7, 1.1), growl=ease(0, 1, 3.8, 4.6), look=1)],
        actors=[Path('mithu', mithu_fall, scale=GS, look=(-0.9, 0), mood='alert', brows=-0.9, smile=-1.4, fur_spiky=ease(0, 1, 1.0, 2.0))])
EP.shot('frozen', lines=['n7'], pre=0.4, post=0.5, music='none', **DUSK, cam=move((650, 1490, 1.6), (640, 1500, 1.75)), **ONW, sfx=[(0.2, 'growl_low')],
        actors=[on_wall('megh', GX, look=(-0.9, 0.3), mood='alert', brows=-0.8, smile=-1),
                during(on_wall('tiger', TX, look=(-0.9, 0.3), mood='alert', brows=-0.8, smile=-1), 0, 3.4),
                on_wall('kaalu', KX, look=(-0.9, 0.3), mood='alert', brows=-0.9, smile=-1.2)])
DOGUP = dict(head=1, eye=1, look=1)
EP.shot('walking', lines=['t8'], pre=3.2, post=0.6, music='calm', **DUSK, cam=move((560, 1190, 1.7), (540, 1140, 2.3), 0, 4),
        props_back=[SHOP, dog(growl=0.7, **DOGUP)], sfx=[(0.3, 'growl_low')],
        actors=[mithu_down(look=(-0.9, 0), mood='alert', brows=-0.8, smile=-1, fur_spiky=1),
                Actor('tiger', 'walk', at=(640, 1500), to=T_STAND, move=(0.1, 3.0), then='sit', face=-1, head_down=0.2, tail_up=0.12,
                      eye=0.95, look=(-0.7, 0), brows=-0.7, smile=-0.5)])
STANDS = lambda **k: Actor('tiger', 'sit', at=T_STAND, **k)
EP.shot('between', lines=['n8'], pre=0.4, post=0.8, **DUSK, cam=move((525, 1140, 2.3), (530, 1142, 2.5)), sfx=[(0.2, 'growl_low')],
        props_back=[SHOP, dog(growl=ease(0.7, 0.2), **DOGUP)],
        actors=[mithu_down(look=(-0.8, 0.1), brows=-0.8, smile=-0.8, fur_spiky=ease(1, 0.3), shiver=0.9),
                STANDS(look=ease_look((-0.8, 0), (-0.3, 0.4), 5, 7), eye=0.9, brows=-0.7, smile=-0.4, tail=0.1, head_dx=shaky(0.7))])
EP.shot('huff', lines=['n9'], pre=0.6, post=0.9, music='reveal', **DUSK, cam=move((525, 1142, 2.4), (525, 1150, 2.5)), sfx=[(4.4, 'huff')],
        props_back=[SHOP, dog(head=ease(1, 0, 5.2, 7.2), eye=ease(1, 0, 7.4, 8.4), growl=ease(0.2, 0, 0, 1.5), look=1,
                              sniff=lambda tl, d: math.sin(math.pi * min(max((tl - 1.2) / 2.6, 0), 1)))],
        actors=[mithu_down(look=(-0.8, 0.1), brows=-0.4, smile=ease(-0.8, 0.6, 7, 8.5), shiver=0.3),
                STANDS(look=(-0.7, 0.1), eye=1, brows=-0.6, smile=ease(-0.4, 0.8, 7, 8.5), tail=0.1)])
EP.shot('got_you', lines=['t9'], pre=0.3, post=0.5, **DUSK, cam=move((640, 1135, 2.7), (640, 1135, 2.9)), props_back=[SHOP, dog()],
        actors=[mithu_down(look=(-0.7, 0), smile=0.5, shiver=0), STANDS(look=ease_look((-0.6, 0.1), (0.8, 0), 0, 0.6), eye=1, brows=-0.5, smile=0.8)])

# ---- nobody was laughing
EP.shot('not_laughing', lines=['n10'], pre=0.4, post=0.4, fade=True, **DUSK, **ONW, cam=move((620, 1490, 1.45), (630, 1495, 1.55)),
        actors=[on_wall('mithu', MX, look=(0.8, 0), smile=1), on_wall('megh', GX, look=(0.6, 0), smile=0.8),
                on_wall('tiger', TX, look=(0, 0.3), smile=0.3, brows=-0.3), on_wall('kaalu', KX, look=(-0.1, 0.9), eye=0.7, brows=-0.9, smile=-1.2, head_dy=10)])
EP.shot('knees', lines=['k4', 't10'], pre=0.3, gap=0.5, post=0.7, **DUSK, **ONW, cam=TK(2.1, 2.35),
        actors=[on_wall('tiger', TX, look=(0.8, 0), eye=0.95, brows=-0.5, smile=0.7, head_dx=shaky(0.8)),
                on_wall('kaalu', KX, look=ease_look((0, 0.9), (-0.8, 0.1), 1.6, 2.6), eye=0.8, brows=-0.9, smile=ease(-1.2, 0.5, 5, 7), head_dy=6)])

# ---- goodnight
EP.shot('both_times', lines=['t11', 'w7'], pre=0.9, gap=0.4, post=0.6, fade=True, card='Later that night', music='home', **NIGHT, cam=TWO(1.8, 2.05),
        actors=[W_D(look=TO_R, eye=0.8, brows=-0.4, smile=0.9, tilt=0.07), T_D(look=TO_L, eye=0.95, brows=-0.7, smile=ease(-0.6, 0.9, 6, 9))])
EP.shot('tiger_asks', lines=['t12'], pre=0.4, post=1.9, **NIGHT, cam=ctd(1.8, 2.3), actors=[T_D(look=EYES, eye=1, brows=-0.4, smile=0.4, tilt=ease(0, 0.13, 2, 3.4))])
EP.shot('still_brave', lines=['w8'], pre=0.2, post=0.7, **NIGHT, cam=cwd(1.7, 2.0), actors=[W_D(look=EYES, eye=0.85, brows=-0.3, smile=0.9, tilt=0.06)])
EP.shot('goodnight', lines=['t13'], pre=0.4, post=4.2, **NIGHT, cam=move((505, 1375, 1.95), (510, 1300, 1.5), 4, 9),
        actors=[W_D(look=TO_R, eye=ease(0.75, 0.5, 4, 7), smile=1.1), T_D(look=TO_L, eye=ease(0.8, 0.0, 2.5, 6), smile=1, tilt=ease(0, -0.14, 4, 6))])
story_end(EP, 't13')
EP.shot('end', lines=['w9'], pre=0.8, post=3.5, music='wise', **NIGHT, cam=move((520, 1200, 1.25), (520, 1190, 1.35)),
        actors=[W_D(look=EYES, eye=0.8, smile=1), Actor('tiger', 'curl', at=(675, 1486), scale=0.72, eye=0.0, smile=1)])

# time passes or the place changes here: dip to black instead of a hard cut
soften(EP, 'lands', 'walking')

# the 2:59 download copy: the dare, the drain, the small no and Sheru stay
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('do_it', 'told_me', 'never_scared', 'laugh', 'got_you', 'tiger_asks', 'still_brave', 'knees', 'coming_home', 'not_laughing'),
               hold={'goodnight': 2.2, 'end': 1.8})
