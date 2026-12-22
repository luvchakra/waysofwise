"""Episode 26: Who Is Sheru Waiting For? (was: Taking Another's Heart as Your Own) (empathy). Sheru's backstory. Remade
2026-12-22 like season 2: Whisker was left behind once, too, and Tiger sits where Sheru sits. Voices: ElevenLabs.
Sheru, the chemist's shop and the wall come from episode 14 (stories/ep14_courage.py) so he is the same dog;
this file only adds a sad brow, tail thump and bark to him, a scooter with riders, Tiger's kinked tail,
a mirrored actor, and the sounds scooter, bark, purr. No shared framework changes."""
import os, re, importlib.util
import numpy as np
from whisker.engine import *
from whisker import score as _sc
from whisker import art as _art
from whisker.remake import *

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ep14_courage.py')
_spec = importlib.util.spec_from_file_location('ep14_courage', _p)
E14 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E14)
Path, SHOP, WALL, WY, DS = E14.Path, E14.SHOP, E14.WALL, E14.WY, E14.DS
WS = 0.85
on_wall = lambda ch, x, **k: Actor(ch, 'sit', at=(x, WY + 4), scale=WS, **k)
W_D, T_D, TWO, cwd, ctd, DRUMS = E14.W_D, E14.T_D, E14.TWO, E14.cwd, E14.ctd, E14.NIGHT     # the two blue drums

EP = Episode(
    id='ep26', title='Who Is Sheru Waiting For?',
    nugget='Sit in his spot. What can you see?',
    source='Tao Te Ching, chapter 49', tod='sunset', rain=False, seed=26, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[quietly] At the end of the lane sat a big, big dog. He growled at everybody. And he never, ever left his spot.'),
    ('co2', 'tiger', '[whispers] Why does he just sit there? Is he guarding something?'),
    ('co3', 'narrator', "[whispers] He wasn't guarding. He was waiting. [softly] But who was he waiting for?"),
    ('n1', 'narrator', '[amused] Every cat in the lane agreed. Sheru was the grumpiest dog in the whole wide world.'),
    ('t1', 'tiger', '[angry] He barked at me, Whisker! I only walked past! My ears are still ringing!'),
    ('w1', 'whisker', '[gently] Oh, Tiger. That must have made you jump.'),
    ('t2', 'tiger', "[sulkily] I jumped right out of my fur. He's horrible."),
    ('w2', 'whisker', '[thoughtful] Hmm. I wonder what he sees, from down there.'),
    ('t2b', 'tiger', "[curious] Don't you know?"),
    ('w2b', 'whisker', "[warmly] No. I've never sat in his spot."),
    ('n3', 'narrator', '[softly] So that evening, Tiger lay on top of the wall, as flat as a pancake, and he watched.'),
    ('n4', 'narrator', "[quietly] Sheru didn't bark. He just looked up the road."),
    ('n5', 'narrator', '[gently] And when a scooter came by, up went his head. And thump, went his tail. Just once.'),
    ('n6', 'narrator', '[sad] Then the scooter was gone. And down went his head again.'),
    ('t3', 'tiger', "[softly] Whisker... he's waiting for somebody."),
    ('w3', 'whisker', '[softly] Yes. A family used to live above that shop. They had a little brown puppy.'),
    ('w4', 'whisker', '[sad] One day they went away, up that road, on a scooter. And the puppy stayed behind.'),
    ('t4', 'tiger', '[voice breaking] They left him?'),
    ('w5', 'whisker', '[softly] They did. And he still looks for them. Every single evening.'),
    ('t4b', 'tiger', '[crying] And I called him horrible.'),
    ('w6', 'whisker', "[gently] You didn't know. [softly] I was left behind once, too. I hissed at everybody. It was easier than crying."),
    ('t4c', 'tiger', '[softly] What made it better?'),
    ('w6b', 'whisker', "[warmly] Somebody came and sat with me. Not too close. She didn't say anything at all."),
    ('n8', 'narrator', '[whispers] The next evening, Tiger walked down the lane. Slowly, slowly. His knees were wobbling.'),
    ('n9', 'narrator', '[softly] Sheru growled. So Tiger sat down, a little way off. And he looked where Sheru was looking.'),
    ('n10', 'narrator', "[warmly] A scooter came. Up went Sheru's head. And up went Tiger's."),
    ('n11', 'narrator', '[softly] It rode away. And they both lay down again.'),
    ('n12', 'narrator', '[gently] He came back the next evening. And the next.'),
    ('n13', 'narrator', '[in awe] And on the seventh evening, Sheru shuffled over. He was making room.'),
    ('n14', 'narrator', '[playfully] Then one day, Kaalu came bouncing up the lane! [worried] And Sheru began to growl.'),
    ('t5', 'tiger', "[gently] It's all right, Sheru. He's my friend."),
    ('n15', 'narrator', '[amazed] All the cats on the wall held their breath. And Sheru... lay back down.'),
    ('m1', 'mithu', '[curious] How did you make Sheru nice?'),
    ('t6', 'tiger', "[thoughtful] I didn't make him. I just sat where he sits. [softly] And then I could feel how much he misses them."),
    ('t7', 'tiger', "[softly] Do you know somebody who's always grumpy? [warmly] Maybe they're waiting for somebody, too."),
    ('w7', 'whisker', "[softly] You can't always mend a sad heart, little one. But you can sit beside it for a while."),
])

# ------------------------------------------------------------------ Sheru from episode 14, plus sad / thump / bark
_src = open(_p).read()
_src = _src[_src.index('def sheru('):_src.index('def chemist(')]
for a, b in [('sniff=0.0, look=0.0):', 'sniff=0.0, look=0.0, sad=0.0, thump=0.0, bark=0.0):'),
             ('    br = 1 + 0.03', '    growl = max(growl, bark)\n    br = 1 + 0.03'),
             ('jit = growl * math.sin(t * 43) * 2.2', 'jit = growl * math.sin(t * 43) * 2.2 - bark * 12'),
             ('wag = math.sin(t * 1.3) * 5', 'wag = math.sin(t * 1.3) * 5 - thump * 52'),
             ('ctx.move_to(0, -34 - 4 * (1 - growl))', 'ctx.move_to(0, -34 - 4 * (1 - growl) + 9 * sad)'),
             ('ctx.line_to(42, -30 + 12 * growl)', 'ctx.line_to(42, -30 + 12 * growl - 15 * sad)')]:
    assert a in _src, a
    _src = _src.replace(a, b)
_ns = dict(vars(E14))
exec(_src, _ns)
sheru26 = _ns['sheru']

# ------------------------------------------------------------------ Tiger's kinked tail (from story 15 onward)
if not getattr(_art, '_kink26', False):
    _tail0 = _art._tail

    def _tail_kink(ctx, P, pts, width, s):
        if P is not _art.TIGER:
            return _tail0(ctx, P, pts, width, s)
        ex, ey = pts[-1]
        dx, dy = ex - pts[-2][0], ey - pts[-2][1]
        n = math.hypot(dx, dy) or 1
        dx, dy = dx / n, dy / n
        a = -1.25                                   # bend the last bit sharply to one side
        kx, ky = dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
        L = width * 1.25
        tip = (ex + kx * L, ey + ky * L)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)

        def path():
            ctx.move_to(*pts[0])
            ctx.curve_to(*pts[1], *pts[2], *pts[3])
            if len(pts) > 4:
                ctx.curve_to(*pts[4], *pts[5], *pts[6])
            ctx.line_to(*tip)
        for col, w in ((P['line'], width + 8 * s), (P['body'], width)):
            path()
            setc(ctx, col)
            ctx.set_line_width(w)
            ctx.stroke()
        if P.get('stripe'):
            ctx.set_dash([10 * s, 18 * s])
            path()
            setc(ctx, P['stripe'])
            ctx.set_line_width(width * 0.9)
            ctx.stroke()
            ctx.set_dash([])

    _art._tail = _tail_kink
    _art._kink26 = True


# ------------------------------------------------------------------ scooter with riders
def rider(ctx, x, y, s=1.0, t=0.0, face=1, load=0, light=1.0, col='#3f8a94', shirt='#e9e2d0'):
    """Scooter and rider, side view, facing right (face=1). load=1 adds a second rider and bundles. (x, y) = ground."""
    ctx.save()
    ctx.translate(x, y + math.sin(t * 31) * 1.2 * s)
    ctx.scale(face * s, s)
    setc(ctx, (0.05, 0.03, 0.05, 0.25))
    ellipse(ctx, 0, 0, 170, 12)
    ctx.fill()
    if light > 0.02:
        ctx.move_to(118, -128)
        ctx.line_to(470, -200)
        ctx.line_to(470, -10)
        ctx.close_path()
        ctx.set_source(lin_grad(118, 0, 470, 0, [(0, (1, 0.93, 0.62, 0.5 * light)), (1, (1, 0.9, 0.6, 0))]))
        ctx.fill()
    for wx in (-92, 96):
        ctx.arc(wx, -36, 36, 0, math.tau)
        fill_stroke(ctx, '#2a2a30', 5)
        ctx.arc(wx, -36, 15, 0, math.tau)
        fill_stroke(ctx, '#b9bec6', 3)
    if load:
        ctx.rectangle(-178, -196, 62, 76)             # tied bundle at the back
        fill_stroke(ctx, '#b08a55', 4)
        ctx.move_to(-178, -160)
        ctx.line_to(-116, -160)
        ctx.move_to(-148, -196)
        ctx.line_to(-148, -120)
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
        ellipse(ctx, -150, -214, 30, 20)
        fill_stroke(ctx, '#d9b23f', 4)
    # body
    ctx.move_to(-150, -70)
    ctx.curve_to(-156, -128, -90, -132, -30, -122)
    ctx.line_to(-18, -70)
    ctx.line_to(70, -70)
    ctx.line_to(96, -178)
    ctx.line_to(120, -178)
    ctx.line_to(128, -66)
    ctx.curve_to(120, -48, 100, -46, 60, -46)
    ctx.line_to(-110, -46)
    ctx.curve_to(-140, -48, -148, -56, -150, -70)
    ctx.close_path()
    fill_stroke(ctx, col, 5)
    ctx.move_to(104, -178)
    ctx.line_to(84, -200)
    setc(ctx, LINE)
    ctx.set_line_width(8)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    ellipse(ctx, 122, -130, 10, 14)
    fill_stroke(ctx, mix('#8a8470', '#fff2a8', min(light, 1)), 3)
    if load:
        ctx.rectangle(14, -112, 50, 44)               # suitcase on the footboard
        fill_stroke(ctx, '#7a4a34', 4)

    def person(px, shirt_c, sc=1.0, scarf=None):
        ctx.save()
        ctx.translate(px, -126)
        ctx.scale(sc, sc)
        ctx.move_to(-8, -8)                           # leg
        ctx.line_to(46, 44)
        setc(ctx, LINE)
        ctx.set_line_width(26)
        ctx.stroke()
        ctx.move_to(-8, -8)
        ctx.line_to(46, 44)
        setc(ctx, '#4a4f66')
        ctx.set_line_width(19)
        ctx.stroke()
        ellipse(ctx, -6, -56, 34, 60)
        fill_stroke(ctx, shirt_c, 4)
        ellipse(ctx, 2, -134, 24, 26)
        fill_stroke(ctx, '#c98d5e', 4)
        ctx.arc(0, -140, 25, math.pi * 0.95, math.pi * 1.95)
        ctx.close_path()
        fill_stroke(ctx, scarf or '#2b2220', 3)
        ctx.restore()
    if load:
        person(-84, '#c7506a', 0.92, scarf='#e08aa0')
        ellipse(ctx, -44, -176, 17, 26)               # child squeezed in the middle
        fill_stroke(ctx, '#e0b24a', 3)
        ellipse(ctx, -40, -214, 15, 16)
        fill_stroke(ctx, '#c98d5e', 3)
    person(-14, shirt)
    ctx.move_to(-2, -196)                             # arm to the handlebar
    ctx.line_to(86, -196)
    setc(ctx, LINE)
    ctx.set_line_width(19)
    ctx.stroke()
    ctx.move_to(-2, -196)
    ctx.line_to(84, -196)
    setc(ctx, shirt)
    ctx.set_line_width(12)
    ctx.stroke()
    ctx.restore()


ROAD_Y = 1036                                         # the road crosses the far end of the lane
CLIP = (432, 676)


def cross(ctx, x, y, s=1.0, t=0.0, **k):
    """A scooter passing along the far road, seen only through the mouth of the lane."""
    ctx.save()
    ctx.rectangle(CLIP[0], 700, CLIP[1] - CLIP[0], 500)
    ctx.clip()
    rider(ctx, x, y, s, t, **k)
    ctx.restore()


def scrap26(ctx, x, y, s=1.0, t=0.0):
    scrap_pile(ctx, 612, 1062, 0.42)


def heart(ctx, x, y, s=1.0, t=0.0, a=1.0, crack=1.0):
    """Small cracked heart that floats up (thought)."""
    if a <= 0.01:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(0, 26)
    ctx.curve_to(-52, -10, -30, -52, 0, -22)
    ctx.curve_to(30, -52, 52, -10, 0, 26)
    setc(ctx, hexc('#e0566a', 0.9 * a))
    ctx.fill_preserve()
    setc(ctx, (0.17, 0.12, 0.10, a))
    ctx.set_line_width(4)
    ctx.stroke()
    if crack > 0.05:
        ctx.move_to(0, -22)
        ctx.line_to(-8, -8)
        ctx.line_to(6, 2)
        ctx.line_to(-3, 14 * crack + 2)
        setc(ctx, (0.17, 0.12, 0.10, a))
        ctx.set_line_width(3.5)
        ctx.stroke()
    ctx.restore()


PROPS.update(sheru26=sheru26, rider=rider, cross=cross, scrap26=scrap26, heart=heart)

# ------------------------------------------------------------------ sounds: scooter, bark, purr
if not getattr(_sc.Mix, '_ep26', False):
    _orig_sfx26 = _sc.Mix.sfx_at

    def _sfx26(self, t, name):
        SR = _sc.SR
        if name.startswith('scooter'):
            secs = float(name[7:] or 3.4)
            m = int(secs * SR)
            tm = np.arange(m) / SR
            k = tm / secs
            f = 96 * (1.06 - 0.12 * k)                         # falls a little as it goes by
            ph = np.cumsum(f) / SR
            putter = 0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 21 * tm))
            s = _sc.lp((2 * (ph % 1) - 1) * putter, 650) + _sc.lp(self.rng.standard_normal(m), 500) * 0.5
            self.add(self.sfx, t, s * np.sin(np.pi * k) ** 1.6, 0.11)
        elif name == 'bark':
            m = int(0.2 * SR)
            tm = np.arange(m) / SR
            f = 240 * np.exp(-tm * 3.5)
            ph = np.cumsum(f) / SR
            s = _sc.lp(2 * (ph % 1) - 1, 1500) + _sc.lp(self.rng.standard_normal(m), 1400) * 0.9
            self.add(self.sfx, t, s * np.sin(np.pi * tm / 0.2) ** 0.7, 0.3)
        elif name.startswith('purr'):
            secs = float(name[4:] or 4)
            m = int(secs * SR)
            tm = np.arange(m) / SR
            s = _sc.lp(self.rng.standard_normal(m), 240) * (0.5 + 0.5 * np.sin(2 * np.pi * 24 * tm)) ** 2
            breath = 0.6 + 0.4 * np.sin(2 * np.pi * tm / 2.6)
            self.add(self.sfx, t, s * breath * np.sin(np.pi * tm / secs) ** 0.5, 0.5)
        else:
            _orig_sfx26(self, t, name)

    _sc.Mix.sfx_at = _sfx26
    _sc.Mix._ep26 = True


class Flip(Path):
    """Path actor drawn mirrored left to right (so a curled cat has its head on the right)."""
    def draw(self, ctx, tl, tg, d, ep):
        x = self.fn(tl, d)[0]
        ctx.save()
        ctx.translate(2 * x, 0)
        ctx.scale(-1, 1)
        super().draw(ctx, tl, tg, d, ep)
        ctx.restore()


# ------------------------------------------------------------------ staging
NOPUD = dict(puddle_on=False)
DOG = E14.DOG


def dog(dx=0, **k):
    return ('sheru26', (lambda tl, d: DOG[0] + V(dx, tl, d)), DOG[1], DS, k)


def pulse(t0s, hold=2.9, rise=0.5, fall=1.2):
    """1 while a scooter is in sight (each starts at t0), else 0."""
    def f(tl, d):
        return max([smooth((tl - (t0 - 0.2)) / rise) * (1 - smooth((tl - (t0 + hold)) / fall)) for t0 in t0s] or [0])
    return f


def thumps(t0s):
    return lambda tl, d: max([math.sin(math.pi * min(max((tl - (t0 + 0.5)) / 0.55, 0), 1)) for t0 in t0s] or [0])


def scoot(t0, face=-1, col='#3f8a94', shirt='#e9e2d0', secs=3.2):
    """Scooter crossing the far road, starting t0 seconds into the shot."""
    a, b = (CLIP[1] + 60, CLIP[0] - 60) if face < 0 else (CLIP[0] - 60, CLIP[1] + 60)
    return ('cross', lambda tl, d: lerp(a, b, (tl - t0) / secs), ROAD_Y, 0.26,
            dict(face=face, col=col, shirt=shirt, show=lambda tl, d: 1 if t0 <= tl <= t0 + secs else 0))


SCRAP = ('scrap26', 0, 0, 1)
SIDE = (700, 1262)            # Tiger "a little way off"
NEAR = (632, 1252)            # ... and beside Sheru once there is room
TS = 0.78                     # Tiger's size next to the dog
DOGCAM = (520, 1120, 2.0)
DUSK = dict(tod='dusk', **NOPUD)
EVE = dict(tod='night', tint=(0.86, 0.86, 1.0), glow=1.0, **NOPUD)     # late evening, softer than deep night


def barks(ts):
    return lambda tl, d: max([1 - min(abs(tl - t) / 0.13, 1) for t in ts] or [0])


# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.3, music='calm', **DUSK, cam=move((560, 1120, 1.5), (500, 1120, 2.0)), sfx=[(3.2, 'growl_low')],
        props_back=[SCRAP, SHOP, dog(head=ease(0.2, 1, 2.4, 3.2), eye=1, growl=lambda tl, d: 0.6 * smooth((tl - 2.8) / 0.6) * (1 - smooth((tl - 4.8) / 0.6)), look=1)])
EP.shot('cold2', lines=['co2'], pre=0.2, post=0.4, **DUSK, cam=close('tiger', (640, WY + 4), 1.7, 2.0, scale=WS), props_back=[SHOP, WALL],
        actors=[on_wall('tiger', 640, look=ease_look((-0.6, -0.7), EYES, 2.2, 3.0), eye=1, brows=-0.5, smile=-0.2)])
EP.shot('cliffhanger', lines=['co3'], pre=0.3, post=1.0, **EVE, cam=move((500, 1130, 1.9), (480, 1150, 2.4)), sfx=[(1.0, 'scooter'), (1.9, 'thud')],
        props_back=[scoot(1.0), SCRAP, SHOP, dog(head=pulse((1.0,)), eye=lambda tl, d: 0.5 + 0.5 * pulse((1.0,))(tl, d), sad=0.8, look=1, thump=thumps((1.3,)))])
intro_slot(EP, **NOPUD)

EP.shot('title', dur=4.0, cam=move((540, 800, 1.02), (540, 980, 1.02)), music='intro', **NOPUD, rays=0.3,
        props_back=[SHOP, dog(head=0, eye=0.5, sad=0.6, look=1)])
B1 = (4.6, 4.95, 6.3, 6.65, 7.0)
EP.shot('mean', lines=['n1'], pre=0.3, gap=0.3, post=1.2, music='playful', **NOPUD, rays=0.25,
        cam=move((560, 1120, 1.55), (500, 1120, 2.1), shake=0.1),
        sfx=[(3.6, 'growl')] + [(b, 'bark') for b in B1],
        props_back=[SHOP, dog(head=ease(0.2, 1, 2.6, 3.4), eye=1, growl=ease(0, 0.9, 3.0, 4.2), bark=barks(B1), look=1)],
        actors=[Actor('megh', 'run', at=(690, 1262), to=(1010, 1560), move=(4.6, 6.4), then=None, scale=0.8),
                Actor('kaalu', 'run', at=(880, 1420), to=(1080, 1680), move=(6.3, 8.2), then=None, scale=0.8)])
EP.shot('barked', lines=['t1', 'w1'], pre=0.3, gap=0.3, post=0.3, music='calm', fade=True, **DRUMS, cam=TWO(1.7, 1.9),
        actors=[W_D(look=TO_R, eye=0.8, brows=-0.5, smile=0.3), T_D(look=TO_L, eye=1, brows=1.0, smile=-1.4, fur_spiky=ease(1, 0.3, 3, 6), tail=0.6)])
EP.shot('horrible', lines=['t2', 'w2'], pre=0.2, gap=0.5, post=0.3, **DRUMS, cam=TWO(1.85, 2.0),
        actors=[W_D(look=ease_look(TO_R, (-0.5, -0.4), 3.8, 5), eye=0.75, smile=0.3), T_D(look=lambda tl, d: (0.5, 0.4) if tl < 3.6 else TO_L, eye=0.9, brows=ease(1, -0.2, 4, 6), smile=ease(-1.5, -0.2, 4, 6))])
EP.shot('his_spot', lines=['t2b', 'w2b'], pre=0.2, gap=0.4, post=0.5, **DRUMS, cam=cwd(1.6, 1.9),
        actors=[W_D(look=TO_R, eye=0.8, smile=0.8, tilt=0.05), T_D(look=TO_L, eye=1, tilt=0.08)])
EP.shot('wall', lines=['n3'], pre=0.6, post=0.3, card='That evening', fade=True, music='sad', **DUSK,
        cam=move((640, 1500, 1.5), (560, 1330, 1.3), 0.5, 6.0), props_back=[SHOP, dog(sad=0.6, eye=0.5, look=1), WALL],
        actors=[Actor('tiger', 'walk', at=(1010, WY + 4), to=(700, WY + 4), move=(0.2, 3.4), then=None, scale=WS, head_down=0.5,
                      tail_up=0.1)])
P5 = (2.2,)
EP.shot('stares', lines=['n4', 'n5'], pre=0.4, gap=0.5, post=0.5, **DUSK,
        cam=move((540, 1130, 1.8), DOGCAM, 0, 5), sfx=[(5.6, 'scooter'), (6.5, 'thud')],
        props_back=[scoot(5.6), SCRAP, SHOP,
                    dog(head=pulse((5.6,)), eye=lambda tl, d: 0.5 + 0.5 * pulse((5.6,))(tl, d), sad=0.7, look=1,
                        thump=thumps((5.9,)))])
EP.shot('again', lines=['n6'], pre=0.2, post=0.6, **EVE,
        cam=move(DOGCAM, (560, 1200, 1.45), 0.5, 7.5), sfx=[(3.2, 'scooter'), (4.1, 'thud')],
        props_back=[scoot(-1.4, face=1, col='#b9553f', secs=2.6), scoot(3.2, col='#8a8f9a', shirt='#7fa0d0'), SCRAP, SHOP,
                    dog(head=lambda tl, d: max(1 - smooth((tl - 0.6) / 1.4), pulse((3.2,), hold=2.4)(tl, d)),
                        eye=lambda tl, d: 0.45 + 0.55 * max(1 - smooth((tl - 0.6) / 1.4), pulse((3.2,), hold=2.4)(tl, d)),
                        sad=0.8, look=1, thump=thumps((3.4,))), WALL],
        actors=[Actor('tiger', 'curl', at=(700, WY + 4), scale=WS, eye=0.8, eye_open_r=0.8, head_lift=0.5, look=(-0.5, -0.8))])
EP.shot('waiting', lines=['t3', 'w3'], pre=0.4, gap=0.6, post=0.2, fade=True, music='wise', **DRUMS, cam=TWO(1.8, 1.95),
        actors=[W_D(look=ease_look(TO_R, (-0.4, 0.4), 4, 5.5), eye=0.7, brows=-0.6), T_D(look=TO_L, eye=1, brows=-0.7, smile=-0.6)])
SEPIA = (1.1, 0.98, 0.78)
EP.shot('left', lines=['w4'], pre=0.5, post=0.5, fade=True, music='sad', tod='sunset', **NOPUD, tint=SEPIA, rays=0.35,
        cam=move((520, 1120, 2.0), (540, 1090, 1.7)), sfx=[(0.6, 'scooter5.5')],
        props_back=[('rider', ease(520, 566, 0.4, 6.0), ease(1262, 1050, 0.4, 6.0), ease(0.36, 0.1, 0.4, 6.0), dict(load=1, light=0)),
                    SCRAP, SHOP,
                    ('sheru26', ease(400, 470, 0.6, 2.4), 1236, 0.27, dict(head=1, eye=1, look=1, sad=ease(0, 1, 2.5, 5),
                                                                              thump=lambda tl, d: abs(math.sin(tl * 6)) * (1 - smooth((tl - 2.2) / 1.5))))])
EP.shot('since', lines=['t4', 'w5'], pre=0.4, gap=0.5, post=0.6, fade=True, **EVE, cam=move((500, 1130, 2.2), (490, 1140, 2.5)),
        props_back=[SCRAP, SHOP, dog(head=0, eye=0.5, sad=1, look=1)])
EP.shot('sorry', lines=['t4b'], pre=0.4, post=0.4, fade=True, **DRUMS, cam=ctd(1.8, 2.2), props_front=[tear('tiger', E14.T_DRUM, scale=0.78, a=ease(0, 1, 1, 2))],
        actors=[W_D(look=TO_R, eye=0.8, brows=-0.7), T_D(look=(-0.1, 0.8), eye=0.95, **SAD)])
EP.shot('left_too', lines=['w6'], pre=0.3, post=0.3, **DRUMS, cam=cwd(1.7, 2.1),
        actors=[W_D(look=ease_look(TO_R, (0, 0.6), 2.6, 4.2), eye=0.75, brows=ease(-0.4, -0.9, 2.6, 4.2), smile=ease(0.3, -0.7, 3, 5)), T_D(look=TO_L, eye=1, brows=-0.8, smile=-0.8)])
EP.shot('better', lines=['t4c', 'w6b'], pre=0.2, gap=0.5, post=0.7, music='home', **DRUMS, cam=TWO(1.9, 2.05),
        actors=[W_D(look=ease_look((0, 0.5), TO_R, 2, 3), eye=0.75, brows=-0.4, smile=ease(-0.2, 1, 3, 5)), T_D(look=TO_L, eye=1, brows=-0.6, smile=ease(-0.6, 0.4, 5, 7))])
EP.shot('walks', lines=['n8'], pre=0.7, post=0.2, card='The next evening', fade=True, music='calm', **DUSK,
        cam=move((600, 1300, 1.5), (500, 1170, 1.75)), sfx=[(4.0, 'growl_low')],
        props_back=[SCRAP, SHOP, dog(head=ease(0, 1, 2.6, 3.6), eye=ease(0.5, 1, 2.4, 3.0), growl=ease(0, 0.5, 3.6, 5.0), look=1)],
        actors=[Actor('tiger', 'walk', at=(1000, 1560), to=SIDE, move=(0.2, 6.6), then='sit', head_down=0.3, tail_up=0.12,
                      eye=0.8, look=(0.9, -0.1), scale=lambda tl, d: lerp(1.1, TS, min(max((tl - 0.2) / 6.4, 0), 1)))])
EP.shot('sits', lines=['n9'], pre=0.2, post=0.7, **DUSK,
        cam=move((500, 1170, 1.75), (500, 1150, 1.85)), sfx=[(0.1, 'growl_low')],
        props_back=[SCRAP, SHOP, dog(head=1, eye=1, growl=ease(0.6, 0, 2.2, 5.0), look=ease(1, -0.2, 4.5, 5.5),
                                     sad=ease(0, 0.6, 3, 6))],
        actors=[Actor('tiger', 'sit', at=SIDE, scale=TS, look=(0.9, -0.5), eye=0.85, smile=0.15, tail=0.1, talk=False)])


def tig_lie(head, pos=SIDE, **k):
    return Flip('tiger', lambda tl, d: (pos[0], pos[1], 'curl'), scale=TS, eye=0.8, eye_open_r=0.8, head_lift=head,
                look=(-0.8, -0.5), **k)


H10 = pulse((2.0,), hold=6.0, fall=1.4)
EP.shot('together', lines=['n10', 'n11'], pre=0.3, gap=0.5, post=0.5, music='reveal', **EVE,
        cam=move((500, 1150, 1.85), (510, 1120, 1.95)), sfx=[(2.0, 'scooter'), (2.9, 'thud')],
        props_back=[scoot(2.0, col='#d9a53f', shirt='#c7506a'), SCRAP, SHOP,
                    dog(head=H10, eye=lambda tl, d: 0.4 + 0.6 * H10(tl, d), sad=0.6, look=1, thump=thumps((2.3,)))],
        actors=[tig_lie(lambda tl, d: 0.08 + 0.6 * H10(tl, d))])
EP.shot('days', lines=['n12', 'n13'], pre=0.3, gap=0.6, post=0.5, fade=True, music='calm', tod='sunset', **NOPUD, rays=0.3,
        cam=move((500, 1150, 1.8), (480, 1160, 2.0)),
        props_back=[SCRAP, SHOP, dog(dx=ease(0, -46, 5.4, 6.8), head=ease(0.15, 0.6, 4.6, 5.4), eye=ease(0.5, 1, 4.4, 5.0),
                                     look=-0.3, sad=0.3)],
        actors=[Flip('tiger', lambda tl, d: (lerp(SIDE[0], NEAR[0], smooth((tl - 7.0) / 1.6)),
                                             lerp(SIDE[1], NEAR[1], smooth((tl - 7.0) / 1.6)), 'curl'),
                     scale=TS, eye=0.8, eye_open_r=0.8, head_lift=0.5, look=(0.7, 0), smile=ease(0, 0.8, 6, 8))])
DOGX = -46
EP.shot('kaalu', lines=['n14', 't5'], pre=0.6, gap=0.5, post=0.2, card='Weeks later', fade=True, music='tension', **DUSK,
        cam=move((560, 1210, 1.55), (530, 1180, 1.65)), sfx=[(4.4, 'growl')],
        props_back=[SCRAP, SHOP, dog(dx=DOGX, head=ease(0, 1, 3.4, 4.2), eye=ease(0.4, 1, 3.2, 3.8),
                                     growl=lambda tl, d: smooth((tl - 4.2) / 0.8) * (1 - smooth((tl - (d - 2.2)) / 1.2)), look=1)],
        actors=[tig_lie(ease(0.1, 0.65, 4.0, 5.0), pos=NEAR, smile=0.5),
                Actor('kaalu', 'run', at=(1040, 1640), to=(810, 1340), move=(1.6, 4.2), then='sit', scale=0.8,
                      mood='alert', brows=-0.8, look=(-0.9, -0.2), fur_spiky=1)])
EP.shot('laydown', lines=['n15'], pre=0.3, post=0.6, music='reveal', **DUSK,
        cam=move((610, 1250, 1.35), (640, 1330, 1.3)), sfx=[(2.6, 'huff')],
        props_back=[SCRAP, SHOP, dog(dx=DOGX, head=ease(1, 0, 2.2, 3.8), eye=ease(1, 0.3, 3.2, 4.4), look=1), WALL],
        actors=[tig_lie(0.5, pos=NEAR, smile=0.6),
                Actor('kaalu', 'sit', at=(810, 1340), scale=0.8, look=(-0.9, -0.2), brows=-0.6, mood='alert'),
                on_wall('mithu', 470, look=(-0.3, -0.9), mood='alert', brows=-0.7),
                on_wall('megh', 640, look=(-0.4, -0.9), mood='alert', brows=-0.7),
                on_wall('bruno', 840, look=(-0.6, -0.9), mood='alert', brows=-0.5)])
EP.shot('how', lines=['m1'], pre=0.3, post=0.2, music='calm', **DUSK,
        cam=move((610, 1480, 2.0), (600, 1480, 2.15)), props_back=[WALL], fade=True,
        actors=[on_wall('mithu', 500, look=(0.8, 0), brows=-0.8, eye=1, tilt=-0.1),
                on_wall('tiger', 700, look=(-0.7, 0.1), smile=0.4, tail=0.3)])
EP.shot('felt', lines=['t6'], pre=0.3, post=0.8, music='calm', **DUSK,
        cam=move((620, 1480, 2.1), (640, 1485, 2.3)), props_back=[WALL],
        props_front=[('heart', 795, ease(1400, 1330, 7.0, 10.5), 0.55,
                      dict(a=lambda tl, d: smooth((tl - 7.0) / 0.8), crack=ease(1, 0, 8.2, 10.0)))],
        actors=[on_wall('mithu', 500, look=(0.8, 0), brows=-0.5, smile=ease(0, 0.6)),
                on_wall('tiger', 700, look=lambda tl, d: (0.2, -0.5) if tl < 2.4 else (-0.5, 0.1), smile=0.5,
                        eye=lambda tl, d: 0.3 if tl > d - 2.6 else 1, tail=0.3)])
EP.shot('beside', lines=['t7'], pre=0.6, post=4.2, fade=True, music='home', **EVE, cam=move((520, 1150, 2.1), (520, 1090, 1.8)), sfx=[(0.2, 'purr5')],
        props_back=[SCRAP, SHOP, dog(dx=DOGX, head=0.1, eye=0.6, sad=0.2, look=-0.2, thump=lambda tl, d: 0.5 * max(0, math.sin((tl - d + 4) * 3)) if tl > d - 4 else 0)],
        actors=[tig_lie(0.55, pos=NEAR, smile=0.7)])
story_end(EP, 't7')
EP.shot('end', lines=['w7'], pre=1.0, post=3.5, music='wise', **EVE, sfx=[(7.0, 'scooter')], cam=move((520, 990, 1.9), (520, 870, 1.6)),
        props_back=[scoot(7.0, col='#8a8f9a'), SCRAP, SHOP,
                    dog(dx=DOGX, head=pulse((7.0,)), eye=lambda tl, d: 0.35 + 0.65 * pulse((7.0,))(tl, d), sad=0.3, look=1, thump=thumps((7.3,)))],
        actors=[tig_lie(lambda tl, d: 0.08 + 0.6 * pulse((7.0,))(tl, d), pos=NEAR, smile=0.6)])
soften(EP, 'days', 'together')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('horrible', 'his_spot', 'again', 'how', 'felt', 'sorry'), hold={'beside': 2.2, 'end': 1.8})
