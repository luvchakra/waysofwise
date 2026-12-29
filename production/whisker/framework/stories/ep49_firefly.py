"""Episode 49: Who Switched Off the Firefly? (holding on, letting go). Season 5 opens on a dark, warm night: one little
light, a tea glass turned upside down, and a tail somebody once held too tight. Voices: ElevenLabs.
Episode-specific pieces live here: the firefly (body, wings, a blinking lamp with its glow), the upturned tea glass
(ground(...) lifts and lays it down), the swarm that fills the lane, a marigold and a bit of fish as presents.
Loads ep48_fluff.py for cats as props (catx) and its helper sounds; its catx reads mouths from this episode."""
import math, random, os, importlib.util
import cairo
import numpy as np
import whisker.art as A
import whisker.score as SC
from whisker.engine import *
from whisker.remake import *

_sp = importlib.util.spec_from_file_location('ep48lib', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ep48_fluff.py'))
F = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(F)

EP = Episode(
    id='ep49', title='Who Switched Off the Firefly?',
    nugget='Shh! One just landed on your nose.',
    source='Tao Te Ching, chapter 29', tod='night', rain=False, seed=49, rules=True, tts='eleven')
F.EP = EP          # catx lip-syncs to this episode

EP.lines([
    ('co1', 'narrator', '[whispers] One dark, dark night, a tiny light came down the lane. [playfully] Blink! All by itself.'),
    ('co2', 'narrator', '[amused] Tiger caught it, and put it under a glass. [softly] And he sat down to look at it for ever and ever.'),
    ('co3', 'narrator', '[whispers] And then... the little light went out.'),
    ('n1', 'narrator', '[warmly] It had been a hot, sleepy day. [softly] And now the whole lane was dark, and Tiger was wide awake.'),
    ('n2', 'narrator', '[playfully] Blink! Something came over the wall. Blink! Past the blue drum.'),
    ('t1', 'tiger', '[excited] A star! [laughs] A star fell down!'),
    ('n3', 'narrator', '[playfully] Tiger jumped. He missed. He jumped again. He missed again! [amused] And then... clink!'),
    ('t2', 'tiger', "[happily] Got you! You're my star now. [whispers] I'm going to look at you every single night."),
    ('m1', 'megh', "[giggles] That's not a star, Tiger. That's a firefly!"),
    ('n4', 'narrator', '[softly] But her light was getting smaller. And slower. [whispers] And then it stopped.'),
    ('t3', 'tiger', '[worried] Hey. Where did you go? Blink! Please blink!'),
    ('n5', 'narrator', "[amused] He brought her a flower. He brought her a bit of his fish. [laughs] He even did a dance! [softly] She didn't blink. Not once."),
    ('b1', 'bruno', "[gruffly] Hmph. It's broken."),
    ('t4', 'tiger', "[small voice] She isn't broken. [sadly] I think she's sad."),
    ('n7', 'narrator', '[softly] Whisker came, and sat down on the other side of the glass.'),
    ('t5', 'tiger', "[small voice] If I open it, she'll go away. [sadly] And then I won't have her any more."),
    ('w2', 'whisker', '[softly] I know. [warmly] When you were very small, I was so scared of losing you, I kept my paw on your tail. All day long.'),
    ('t6', 'tiger', '[surprised] On my tail? What did I do?'),
    ('w3', 'whisker', '[chuckles] You cried. [gently] So I lifted my paw. [amused] And you ran away, right round the drum. [softly] And then you came back, and fell asleep on my tail.'),
    ('n8', 'narrator', '[softly] Tiger looked at the glass for a long, long time. [whispers] And then, very slowly, he pushed it over.'),
    ('t7', 'tiger', '[whispers] Go on, then. Bye bye.'),
    ('n10', 'narrator', '[softly] She sat there. She opened her wings. [whispers] And she flew over the wall, into the dark.'),
    ('n11', 'narrator', "[gently] Tiger's eyes went all wet. Whisker didn't say, don't cry. He just moved a little bit closer."),
    ('n12', 'narrator', '[whispers] And then... blink.'),
    ('n13', 'narrator', '[excited] Blink, blink! Two. Ten. A hundred! [laughs] The whole lane was full of little lights!'),
    ('n14', 'narrator', "[whispers] And one of them came down, and sat on Tiger's nose."),
    ('t8', 'tiger', "[whispers] Whisker! Don't move. [giggles] It tickles!"),
    ('t9', 'tiger', "[whispers] Did you ever want to keep something for ever and ever? Me too. [softly] But look! Nobody's holding her. And she's still here."),
    ('w4', 'whisker', "[amused] Tiger? You're sitting on my tail."),
    ('t10', 'tiger', '[sleepily] I know. [giggles] Good night.'),
])

# ================================================================ sounds
_sfx0 = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR = SC.SR
    if name in ('blink', 'blinklow'):      # a small glassy ping, soft
        m = int(0.7 * SR); tm = np.arange(m) / SR
        f = 1568 if name == 'blink' else 988
        s = np.sin(2 * np.pi * f * tm) + 0.35 * np.sin(2 * np.pi * f * 2.01 * tm) * np.exp(-tm * 8)
        self.add(self.sfx, t, s * np.minimum(tm / 0.012, 1) * np.exp(-tm * 7), 0.03)
    elif name == 'clink':                  # the glass on the stones
        m = int(0.6 * SR); tm = np.arange(m) / SR
        s = sum(a * np.sin(2 * np.pi * f * tm) * np.exp(-tm * k) for f, a, k in ((2350, 1, 9), (3720, .6, 13), (5480, .35, 19)))
        self.add(self.sfx, t, s, 0.05)
    elif name.startswith('blinks:'):       # many, one after the other
        n = int(name[7:]); r = random.Random(4)
        for k in range(n):
            m = int(0.6 * SR); tm = np.arange(m) / SR
            f = r.choice((1175, 1319, 1568, 1760, 2093))
            self.add(self.sfx, t + 0.35 * k * (0.93 ** k) + r.uniform(0, .05), np.sin(2 * np.pi * f * tm) * np.minimum(tm / 0.012, 1) * np.exp(-tm * 7), 0.02)
    else:
        _sfx0(self, t, name)


SC.Mix.sfx_at = _sfx


# ================================================================ helpers
def lin(a, b, t0, t1):
    return lambda tl, d: lerp(a, b, min(max((tl - t0) / (t1 - t0), 0), 1))


def sm(a, b, t0, t1):
    return lambda tl, d: lerp(a, b, smooth((tl - t0) / (t1 - t0)))


def L0(shot, lid, k=0.0):
    """Local second in a shot at which a line is k of the way through (only once the episode is built)."""
    x = next(q for q in EP.shots if q.name == shot)
    return EP.L[lid]['at'] - x.start + k * EP.L[lid]['dur']


def on(shot, lid, k, dur=0.6, a=0.0, b=1.0):
    """a before the moment, gliding to b after it."""
    return lambda tl, d: lerp(a, b, smooth((tl - L0(shot, lid, k)) / dur))


_build0 = EP.build
_shot0 = EP.shot


def _shot(name, **kw):          # the lane itself lies in the dark; the cats and the lights stand out from it
    kw['props_back'] = [('dark', 0, 0, 1.0, dict(a=0.34 if kw.get('tint') == WARMN else 0.5))] + list(kw.get('props_back', ()))
    return _shot0(name, **kw)


EP.shot = _shot


def _build():
    ep = _build0()
    for s in ep.shots:
        s.sfx = [(t() if callable(t) else t, n) for t, n in s.sfx]
    return ep


EP.build = _build

pulse = lambda t, rate=0.75, ph=0.0: max(0.0, math.sin(2 * math.pi * (t * rate + ph))) ** 1.5


def firefly(ctx, x, y, s=1.0, t=0.0, a=1.0, fly=1.0, always=0.0, rate=0.75, face=1, open=0.0):
    """a: how strong her lamp is; always: how much of it stays lit between blinks; fly: wings beating; open: wings lifted."""
    g = a * (always + (1 - always) * pulse(t, rate))
    if g > 0.01:
        ctx.set_source(rad_grad(x, y, 2, 150 * s, [(0, (0.95, 1.0, 0.45, 0.75 * g)), (0.25, (0.85, 1.0, 0.35, 0.33 * g)),
                                                    (1, (0.8, 1.0, 0.3, 0))]))
        ctx.arc(x, y, 150 * s, 0, 2 * math.pi)
        ctx.fill()
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(face * s, s)
    beat = 0.5 + 0.5 * math.sin(t * 55) if fly > 0.5 else 0.0
    lift = max(open, fly * (0.55 + 0.45 * beat))
    for k in (0, 1):
        ctx.save()
        ctx.translate(2, -7)
        ctx.rotate(-0.25 - 1.0 * lift + 0.35 * k)
        ellipse(ctx, -14, 0, 17, 6)
        setc(ctx, (0.9, 0.95, 1.0, 0.5))
        ctx.fill_preserve()
        setc(ctx, (0.35, 0.35, 0.45, 0.6))
        ctx.set_line_width(1.2)
        ctx.stroke()
        ctx.restore()
    ellipse(ctx, -11, 1, 12, 8)                       # the lamp
    fill_stroke(ctx, mix('#7d7a4a', '#f6ff8a', min(g * 1.4, 1)), 2, (0.2, 0.16, 0.1))
    ellipse(ctx, 4, -1, 10, 8)
    fill_stroke(ctx, '#5b3a2a', 2, (0.2, 0.12, 0.08))
    ctx.arc(15, -3, 7.5, 0, 2 * math.pi)
    fill_stroke(ctx, '#c9503c', 2, (0.2, 0.12, 0.08))
    ctx.arc(17.5, -4.5, 2.7, 0, 2 * math.pi)
    setc(ctx, (1, 1, 1))
    ctx.fill()
    ctx.arc(18.2, -4.3, 1.4, 0, 2 * math.pi)
    setc(ctx, (0.05, 0.05, 0.08))
    ctx.fill()
    for dx in (3, 7):
        ctx.move_to(15 + dx * 0.4, -10)
        ctx.curve_to(17 + dx, -16, 19 + dx, -18, 22 + dx, -17)
    setc(ctx, (0.2, 0.12, 0.08))
    ctx.set_line_width(1.6)
    ctx.stroke()
    ctx.restore()


def glass(ctx, x, y, s=1.0, t=0.0, rot=0.0, glow=0.0):
    """A small tea glass with ridges, upside down; (x, y) = the ground under it. Draw it over the firefly."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    w0, w1, h = 58, 42, 150
    ctx.move_to(-w0, 0); ctx.line_to(-w1, -h); ctx.line_to(w1, -h); ctx.line_to(w0, 0)
    ctx.curve_to(w0 * .6, 11, -w0 * .6, 11, -w0, 0)
    ctx.close_path()
    setc(ctx, (0.75 + .2 * glow, 0.88 + .1 * glow, 0.95 - .3 * glow, 0.17 + .12 * glow))
    ctx.fill_preserve()
    setc(ctx, (0.88, 0.95, 1.0, 0.85))
    ctx.set_line_width(4)
    ctx.stroke()
    for k in range(-3, 4):
        ctx.move_to(k * 14.5, -8); ctx.line_to(k * 11.5, -h * 0.62)
    setc(ctx, (0.9, 0.96, 1.0, 0.28))
    ctx.set_line_width(3)
    ctx.stroke()
    ellipse(ctx, 0, -h, w1, 7)
    setc(ctx, (0.88, 0.95, 1.0, 0.55))
    ctx.fill()
    ctx.move_to(-w1 + 1, -h + 22); ctx.line_to(-w0 + 13, -26)
    setc(ctx, (1, 1, 1, 0.6))
    ctx.set_line_width(5)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    ctx.restore()


def swarm(ctx, x=0, y=0, s=1.0, t=0.0, k=1.0, a=1.0, n=95):
    """Little lights all over the lane; k 0..1: how many have come."""
    r = random.Random(49)
    for i in range(n):
        bx, by, ph, sp, sz = r.uniform(120, 960), r.uniform(1090, 1880), r.uniform(0, 6.3), r.uniform(.3, .8), r.uniform(.5, 1.15)
        ai = a * smooth(k * n * 1.05 - i)
        if ai < 0.02:
            continue
        px, py = bx + 34 * math.sin(t * sp + ph), by + 26 * math.sin(t * sp * 1.3 + ph * 2)
        g = ai * (0.18 + 0.82 * pulse(t, 0.42 + 0.2 * (sz - .5), ph))
        ctx.set_source(rad_grad(px, py, 1, 40 * sz, [(0, (1, 1, 0.7, 0.95 * g)), (0.16, (0.9, 1, 0.4, 0.6 * g)), (1, (0.8, 1, 0.3, 0))]))
        ctx.arc(px, py, 40 * sz, 0, 2 * math.pi)
        ctx.fill()


def warmth(ctx, x=0, y=0, s=1.0, t=0.0, a=1.0):
    """The light the swarm throws on everybody."""
    if a > 0.01:
        ctx.set_source(rad_grad(x, y, 30, 620, [(0, (0.9, 1.0, 0.45, 0.2 * a)), (1, (0.9, 1.0, 0.4, 0))]))
        ctx.rectangle(-200, 600, 1500, 1500)
        ctx.fill()


def marigold(ctx, x, y, s=1.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.curve_to(-20, -2, -36, 4, -54, 2)
    setc(ctx, '#4d8a3f'); ctx.set_line_width(6); ctx.stroke()
    for r_, n, c in ((25, 11, '#f08a1c'), (16, 8, '#ffab2e')):
        for i in range(n):
            a_ = i * 2 * math.pi / n
            ellipse(ctx, r_ * .7 * math.cos(a_), -16 + r_ * .7 * math.sin(a_), 9, 9)
            fill_stroke(ctx, c, 1.6, (0.5, 0.22, 0.05))
    ctx.restore()


PROPS.update(firefly=firefly, glass=glass, swarm=swarm, warmth=warmth, marigold=marigold)
C = F.C

# ================================================================ staging
BASE = dict(puddle_on=False, wet=0.35)
CS = 0.72
T = (395, 1712)          # Tiger, left of the glass
GL = (548, 1722)         # the glass
W = (725, 1705)          # Whisker, right of the glass
V1 = (715, 1700)         # a visitor (Megh, then Bruno) in the same place, before Whisker comes
NIGHT = (0.86, 0.9, 1.06)
WARMN = (1.0, 0.99, 0.95)
SC_ = 1.0
R = (0.85, 0.25)         # Tiger looking at the glass
FB = (GL[0] + 2, GL[1] - 16)      # the firefly on the ground, in the glass


def Tg(x=T[0], y=T[1], **k):
    k.setdefault('eye_open', 1.0)
    k.setdefault('look', R)
    return C('tiger', 'sit', x, y, CS * 1.15, **k)


def Wh(**k):
    k.setdefault('eye_open', 0.8)
    k.setdefault('look', (-0.8, 0.15))
    k.setdefault('smile', 0.4)
    k.setdefault('tail_side', -1)
    return C('whisker', 'sit', *W, CS, **k)


def FLY(x=FB[0], y=FB[1], sc=1.25, **k):
    return ('firefly', x, y, sc, k)


def GLASS(**k):
    x, y, sc = k.pop('x', GL[0]), k.pop('y', GL[1]), k.pop('sc', SC_)
    return ('glass', x, y, sc, k)


IN = [FLY(fly=0.0, always=0.15), GLASS(glow=0.4)]                # lit, in the glass
OFF = [FLY(fly=0.0, a=0.0), GLASS()]                             # out
ALL3 = move((560, 1580, 1.72), (560, 1585, 1.82))
TCL = lambda z=2.6: move((T[0] + 40, T[1] - 130, z), (T[0] + 42, T[1] - 132, z + 0.18))


def path(shot, pts, lid=None):
    """Her flight: [(second or (line, k), x, y)], smooth between points, with a wobble."""
    def at(tl, i):
        ts = [L0(shot, *p[0]) if isinstance(p[0], tuple) else p[0] for p in pts]
        return float(np.interp(tl, ts, [p[i] for p in pts])) + (13 if i == 1 else 17) * math.sin(tl * (2.9 if i == 1 else 4.3))
    return (lambda tl, d: at(tl, 1)), (lambda tl, d: at(tl, 2))


# ================================================================ shots
px, py = path('come', [(0, 760, 1230), (3.5, 640, 1420), (6, 520, 1530), (9, 420, 1600)])
EP.shot('come', lines=['co1'], pre=0.7, post=0.3, tint=NIGHT, music='calm', **BASE, sfx=[(0.9, 'blink'), (lambda: L0('come', 'co1', 0.68), 'blink')],
        cam=move((640, 1380, 1.5), (520, 1480, 1.8)), props_front=[('firefly', px, py, 1.6, dict(always=0.12))])
EP.shot('sit', lines=['co2'], pre=0.3, post=0.3, tint=NIGHT, **BASE, sfx=[(0.35, 'clink')],
        cam=move((480, 1600, 2.0), (500, 1610, 2.3)), props_back=[Tg(eye_open=1.1, smile=0.7)] + IN)
EP.shot('cliffhanger', lines=['co3'], pre=0.5, post=1.6, tint=NIGHT, music='twist', **BASE, cam=move((478, 1625, 2.05), (482, 1628, 2.25)),
        sfx=[(lambda: L0('cliffhanger', 'co3', 0.75), 'blinklow')],
        props_back=[Tg(eye_open=1.1, brows=on('cliffhanger', 'co3', 0.8, 0.5, 0, -0.9)),
                    FLY(fly=0.0, always=0.5, a=on('cliffhanger', 'co3', 0.55, 0.9, 1.0, 0.0)),
                    GLASS(glow=on('cliffhanger', 'co3', 0.55, 0.9, 0.5, 0.0))])
intro_slot(EP, tint=NIGHT, **BASE)
tx, ty = path('title', [(0, 330, 1480), (4, 700, 1380), (8, 640, 1300)])
EP.shot('title', dur=4.4, cam=move((540, 1400, 1.15), (540, 1430, 1.25)), music='intro', tint=NIGHT, **BASE,
        props_front=[('firefly', tx, ty, 1.5, dict(always=0.3))])

EP.shot('awake', lines=['n1'], pre=0.4, post=0.4, tint=NIGHT, **BASE, cam=move((420, 1540, 1.6), (410, 1590, 2.2)),
        props_back=[Tg(look=lambda tl, d: (0.6 * math.sin(tl * 0.9), -0.4), eye_open=1.1)])
bx, by = path('over', [(0, 930, 1240), (2.2, 760, 1330), (4.4, 560, 1480), (7.5, 540, 1500), (12, 560, 1480)])
EP.shot('over', lines=['n2', 't1'], pre=0.3, gap=0.4, post=0.4, tint=NIGHT, music='discovery', **BASE,
        sfx=[(lambda: L0('over', 'n2'), 'blink'), (lambda: L0('over', 'n2', 0.6), 'blink')],
        cam=move((640, 1420, 1.5), (480, 1560, 2.0)),
        props_back=[Tg(look=lambda tl, d: (0.9, -0.8 + 0.1 * min(tl, 4)), eye_open=1.2, smile=on('over', 't1', 0, 0.4, 0, 1.0),
                       head_dy=on('over', 't1', 0, 0.3, 0, -6))],
        props_front=[('firefly', bx, by, 1.5, dict(always=0.15))])

J1, J2, J3 = 0.14, 0.42, 0.88


def hop(tl, t0, dur=0.75):
    u = (tl - t0) / dur
    return math.sin(math.pi * u) if 0 < u < 1 else 0.0


def jy(tl, d):
    return T[1] - 120 * hop(tl, L0('jump', 'n3', J1)) - 150 * hop(tl, L0('jump', 'n3', J2))


def jx(tl, d):
    return T[0] + 30 * smooth((tl - L0('jump', 'n3', J1)) / .7) - 30 * smooth((tl - L0('jump', 'n3', 0.72)) / .8)


def after(tl):
    return tl >= L0('jump', 'n3', J3)


kx, ky = path('jump', [(0, 560, 1480), (('n3', J1), 540, 1500), (('n3', 0.24), 660, 1390), (('n3', J2), 590, 1450),
                       (('n3', 0.55), 440, 1360), (('n3', 0.76), 560, 1660), (('n3', J3), FB[0], FB[1])])
EP.shot('jump', lines=['n3'], pre=0.3, post=0.8, tint=NIGHT, music='playful', **BASE,
        sfx=[(lambda: L0('jump', 'n3', J1), 'slide_up'), (lambda: L0('jump', 'n3', J2), 'slide_up'), (lambda: L0('jump', 'n3', J3), 'clink')],
        cam=move((520, 1540, 1.65), (520, 1590, 1.9)),
        props_back=[Tg(jx, jy, look=lambda tl, d: (0.7, -0.8) if tl < L0('jump', 'n3', 0.7) else R, eye_open=1.15,
                       paw_raise=lambda tl, d: 1.0 * max(hop(tl, L0('jump', 'n3', J1)), hop(tl, L0('jump', 'n3', J2)))),
                    ('firefly', lambda tl, d: FB[0] if after(tl) else kx(tl, d), lambda tl, d: FB[1] if after(tl) else ky(tl, d), 1.3,
                     dict(always=0.2, fly=lambda tl, d: 0.0 if after(tl) else 1.0)),
                    GLASS(y=lambda tl, d: GL[1] - 330 * (1 - smooth((tl - L0('jump', 'n3', 0.76)) / max(L0('jump', 'n3', J3) - L0('jump', 'n3', 0.76), .1))),
                          show=lambda tl, d: 1 if tl > L0('jump', 'n3', 0.76) else 0)])
EP.shot('mine', lines=['t2'], pre=0.3, post=0.4, tint=NIGHT, **BASE, cam=move((450, 1590, 2.3), (455, 1595, 2.5)),
        props_back=[Tg(eye_open=1.1, smile=1.0, tilt=0.06)] + IN)
EP.shot('megh', lines=['m1'], pre=0.4, post=0.3, tint=NIGHT, **BASE, cam=ALL3, sfx=[(0.1, 'tiptoe')],
        props_back=[C('megh', 'sit', *V1, CS * 1.15, eye_open=1.0, look=(-0.8, 0.2), smile=0.8),
                    Tg(look=lambda tl, d: R if tl < 0.8 else (0.8, -0.1), smile=0.3)] + IN)
EP.shot('fade', lines=['n4'], pre=0.3, post=0.9, tint=NIGHT, music='sad', **BASE, cam=move((478, 1625, 2.0), (482, 1628, 2.2)),
        sfx=[(lambda: L0('fade', 'n4', 0.35), 'blinklow')],
        props_back=[Tg(smile=on('fade', 'n4', 0.4, 0.8, 0.6, -0.6), brows=on('fade', 'n4', 0.4, 0.8, 0, -0.8)),
                    FLY(fly=0.0, always=0.4, rate=0.5, a=on('fade', 'n4', 0.05, 5.0, 1.0, 0.0)), GLASS(glow=on('fade', 'n4', 0.05, 5.0, 0.5, 0.0))])
EP.shot('please', lines=['t3'], pre=0.3, post=0.4, tint=NIGHT, **BASE, cam=move((440, 1590, 2.4), (450, 1592, 2.6)),
        props_back=[Tg(x=T[0] + 12, brows=-0.9, eye_open=1.15, head_dy=6)] + OFF)
DN = lambda tl: L0('gifts', 'n5', 0.42) < tl < L0('gifts', 'n5', 0.68)
EP.shot('gifts', lines=['n5'], pre=0.3, post=0.7, tint=NIGHT, music='playful', **BASE,
        sfx=[(lambda: L0('gifts', 'n5', 0.05), 'tiptoe'), (lambda: L0('gifts', 'n5', 0.44), 'tada'), (lambda: L0('gifts', 'n5', 0.9), 'wahwah')],
        cam=move((520, 1590, 1.85), (510, 1600, 2.05)),
        props_back=[Tg(x=lambda tl, d: T[0] + (16 * math.sin(tl * 9) if DN(tl) else 0), y=lambda tl, d: T[1] - (26 * abs(math.sin(tl * 9)) if DN(tl) else 0),
                       tilt=lambda tl, d: 0.16 * math.sin(tl * 9) if DN(tl) else 0.0, paw_raise=lambda tl, d: 0.9 if DN(tl) else 0.0,
                       smile=lambda tl, d: 1.0 if tl < L0('gifts', 'n5', 0.7) else -0.7, brows=on('gifts', 'n5', 0.7, 0.6, 0, -0.9))] + OFF + [
            ('marigold', GL[0] - 10, GL[1] + 62, 1.0, dict(show=lambda tl, d: 1 if tl > L0('gifts', 'n5', 0.1) else 0)),
            ('bitfish', GL[0] + 104, GL[1] + 44, 0.8, dict(show=lambda tl, d: 1 if tl > L0('gifts', 'n5', 0.3) else 0))])
PRES = [('marigold', GL[0] - 10, GL[1] + 62, 1.0), ('bitfish', GL[0] + 104, GL[1] + 44, 0.8)]
EP.shot('broken', lines=['b1', 't4'], pre=0.5, gap=0.5, post=0.6, tint=NIGHT, music='sad', **BASE, cam=ALL3, sfx=[(0.1, 'thud')],
        props_back=[C('bruno', 'sit', V1[0] + 25, V1[1], CS, eye_open=0.7, look=(-0.7, 0.4), tail_side=1, brows=0.4),
                    Tg(brows=-0.9, smile=-0.8, look=lambda tl, d: (0.8, -0.2) if L0('broken', 'b1', .5) < tl < L0('broken', 't4', .4) else R)] + OFF + PRES)
EP.shot('whisker', lines=['n7'], pre=0.4, post=0.4, tint=NIGHT, music='wise', **BASE, cam=ALL3, sfx=[(0.3, 'footsteps')],
        props_back=[C('whisker', 'walk', lin(1010, W[0], 0.2, 3.4), W[1], CS, face=-1, phase=lambda tl, d: tl * 4.2, tail_up=0.5, eye_open=0.8,
                      show=lambda tl, d: 1 if tl < 3.4 else 0),
                    Wh(show=lambda tl, d: 1 if tl >= 3.4 else 0), Tg(brows=-0.7, smile=-0.6)] + OFF + PRES)
EP.shot('afraid', lines=['t5'], pre=0.4, post=0.8, tint=NIGHT, **BASE, cam=TCL(2.5),
        props_back=[Tg(brows=-1.0, smile=-1.2, look=lambda tl, d: R if tl < L0('afraid', 't5', .5) else (0.8, -0.2), head_dy=4)] + OFF)
EP.shot('paw', lines=['w2'], pre=0.4, post=0.5, tint=NIGHT, music='calm', **BASE, cam=move((700, 1570, 2.0), (705, 1570, 2.25)),
        props_back=[Wh(look=lambda tl, d: (-0.8, 0.25) if tl < 5 else (-0.8, 0.0), smile=0.6), Tg(brows=-0.4)] + OFF)
EP.shot('what', lines=['t6'], pre=0.3, post=0.3, tint=NIGHT, **BASE, cam=TCL(2.4),
        props_back=[Tg(look=(0.9, -0.2), eye_open=1.25, tilt=0.08)] + OFF)
EP.shot('back', lines=['w3'], pre=0.3, post=0.8, tint=NIGHT, **BASE, cam=move((570, 1580, 1.75), (580, 1580, 1.9)),
        props_back=[Wh(smile=0.9, eye_open=0.75), Tg(look=(0.9, -0.2), smile=on('back', 'w3', 0.45, 0.6, 0, 0.8))] + OFF)
PUSH = lambda tl: L0('lift', 'n8', 0.6) < tl < L0('lift', 'n8', 0.72) + 1.8
UP = lambda tl: min(max((tl - L0('lift', 'n8', 0.72)) / 1.5, 0), 1) ** 2
EP.shot('lift', lines=['n8', 't7'], pre=0.5, gap=0.8, post=0.5, tint=NIGHT, music='none', **BASE, cam=move((550, 1590, 1.75), (550, 1590, 1.88)),
        sfx=[(lambda: L0('lift', 'n8', 0.72) + 1.5, 'clink')],
        props_back=[('tipglass', GL[0], GL[1], SC_, dict(k=lambda tl, d: UP(tl))), Wh(), Tg(brows=-0.6, look=R, eye_open=0.95, head_dy=2, hide_leg=lambda tl, d: 1 if PUSH(tl) else 0), FLY(fly=0.0, a=0.0),
                    ('pushpaw', T[0], T[1], CS * 1.15, dict(k=lambda tl, d: smooth((tl - L0('lift', 'n8', 0.6)) / 0.8) * (1 - smooth((tl - L0('lift', 'n8', 0.72) - 1.2) / 0.6)), tip=lambda tl, d: UP(tl)))])
GD = ('tipglass', GL[0], GL[1], SC_, dict(k=1.0))          # lying on its side, open
fx, fy = path('fly', [(0, FB[0], FB[1]), (('n10', 0.62), FB[0], FB[1]), (('n10', 0.74), 620, 1560), (('n10', 0.92), 800, 1330), (('n10', 1.05), 900, 1180), (30, 1100, 900)])
off_ = lambda tl: tl > L0('fly', 'n10', 0.62)
EP.shot('fly', lines=['n10'], pre=0.5, post=1.0, tint=NIGHT, music='discovery', **BASE,
        cam=move((550, 1600, 2.3), (650, 1440, 1.6)), sfx=[(lambda: L0('fly', 'n10', 0.64), 'blink')],
        props_back=[GD, Wh(look=lambda tl, d: (-0.7, 0.2) if not off_(tl) else (0.2, -0.9)), Tg(brows=-0.6, look=lambda tl, d: R if not off_(tl) else (0.9, -0.9))],
        props_front=[('firefly', lambda tl, d: fx(tl, d) if off_(tl) else FB[0], lambda tl, d: fy(tl, d) if off_(tl) else FB[1], 1.3,
                      dict(a=on('fly', 'n10', 0.55, 0.8), fly=lambda tl, d: 1.0 if off_(tl) else 0.0, open=on('fly', 'n10', 0.25, 0.8), always=0.3))])
TC2 = (T[0] + 28, T[1])
EP.shot('wet', lines=['n11'], pre=0.6, post=1.2, tint=NIGHT, music='sad', **BASE, cam=move((570, 1580, 1.7), (500, 1590, 2.1)),
        props_back=[C('whisker', 'sit', sm(W[0], 578, *((5.2, 7.4))), W[1], CS, eye_open=0.7, look=(-0.8, 0.2), smile=0.2, tail_side=1),
                    Tg(**SAD, look=(0.2, 0.5), head_dy=8, eye_open=0.8),
                    tear('tiger', T, scale=CS * 1.15, a=ease(0, 1, 1.2, 2.4))])
W2 = (578, 1705)
W2p = lambda **k: C('whisker', 'sit', *W2, CS, **{**dict(eye_open=0.8, look=(0, -0.8), smile=0.6, tail_side=1), **k})
EP.shot('one', lines=['n12'], pre=1.0, post=1.6, tint=NIGHT, music='none', **BASE, cam=move((520, 1520, 1.75), (520, 1500, 1.7)),
        sfx=[(lambda: L0('one', 'n12', 0.75), 'blink')],
        props_back=[W2p(look=(-0.6, 0.1), eye_open=0.6), Tg(brows=on('one', 'n12', .8, .6, -0.9, 0), look=lambda tl, d: (0.2, 0.5) if tl < L0('one', 'n12', .8) else (0.7, -0.9),
                                              eye_open=on('one', 'n12', .8, .4, .8, 1.25), smile=on('one', 'n12', .8, .6, -1.2, .2))],
        props_front=[('firefly', lambda tl, d: 640 + 14 * math.sin(tl * 3), lambda tl, d: 1370 + 10 * math.sin(tl * 4), 1.5,
                      dict(a=on('one', 'n12', 0.75, 0.3), always=0.4, show=lambda tl, d: 1 if tl > L0('one', 'n12', 0.74) else 0))])
EP.shot('hundred', lines=['n13'], pre=0.2, post=2.2, tint=WARMN, music='triumph', **BASE, cam=move((530, 1500, 1.55), (540, 1420, 1.2)),
        sfx=[(0.3, 'blinks:16'), (lambda: L0('hundred', 'n13', 0.45), 'sparkle')],
        props_back=[('warmth', 540, 1550, 1.0, dict(a=on('hundred', 'n13', 0.2, 3.0))),
                    ('swarm', 0, 0, 1.0, dict(k=lambda tl, d: 0.02 + 0.98 * smooth((tl - 0.2) / max(L0('hundred', 'n13', 0.75), 1)) ** 2)),
                    W2p(), Tg(look=lambda tl, d: (0.8 * math.sin(tl * 1.2), -0.8), eye_open=1.25, smile=1.2, head_dy=-4)])
SW = [('swarm', 0, 0, 1.0, dict(a=0.75))]
WM = ('warmth', 500, 1560, 1.0)
TH = head('tiger', T, scale=CS * 1.15)
NOSE = (TH[0] - 10, TH[1] + 17)
nx, ny = path('nose', [(0, 640, 1400), (2.5, 520, 1470), (4.4, NOSE[0] + 20, NOSE[1] - 24), (30, NOSE[0] + 20, NOSE[1] - 24)])
land = lambda tl: smooth((tl - 3.6) / 1.0)
CROSSEYE = dict(look=(-0.05, 0.55), eye_open=1.25)
EP.shot('nose', lines=['n14', 't8'], pre=0.3, gap=0.6, post=0.6, tint=WARMN, **BASE, cam=move((480, 1570, 1.9), (482, 1580, 2.3), 0.5, 4.6),
        props_back=[WM] + SW + [W2p(look=(-0.8, 0.0)), Tg(look=lambda tl, d: (0.6, -0.7) if tl < 3.6 else CROSSEYE['look'], eye_open=1.25, smile=0.8, breathe=0.0)],
        props_front=[('firefly', lambda tl, d: lerp(nx(tl, d), NOSE[0], land(tl)), lambda tl, d: lerp(ny(tl, d), NOSE[1], land(tl)), 0.78,
                      dict(always=0.35, fly=lambda tl, d: 1.0 if tl < 4.5 else 0.0))])
ONNOSE = ('firefly', NOSE[0], NOSE[1], 0.78, dict(always=0.4, fly=0.0))
EP.shot('here', lines=['t9'], pre=0.5, post=4.2, tint=WARMN, music='home', **BASE, cam=move((482, 1580, 2.35), (486, 1570, 1.95)),
        props_back=[WM] + SW + [W2p(look=(-0.8, 0.0), eye_open=0.7, smile=0.9), Tg(look=EYES, eye_open=1.05, smile=0.7, breathe=0.0)], props_front=[ONNOSE])
story_end(EP, 't9')
EP.shot('end', lines=['w4', 't10'], pre=1.0, gap=0.7, post=3.5, tint=WARMN, music='wise', **BASE, cam=move((510, 1560, 1.7), (520, 1480, 1.4)),
        props_back=[WM] + SW + [W2p(look=lambda tl, d: (-0.8, 0.3) if tl < 5 else (-0.5, 0.2), smile=0.9, tail_side=-1),
                    C('tiger', 'curl', T[0] - 12, T[1] + 22, CS * 1.15, eye_open=lambda tl, d: 0.4 * (1 - smooth((tl - 6) / 1.5)), head_lift=0.25, smile=0.8)])
soften(EP, 'wet', 'please', 'broken', 'whisker', 'end', 'awake', 'megh', 'fly')

from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('megh', 'what'), hold={'here': 2.2, 'end': 1.8})


def bitfish(ctx, x, y, s=1.0, t=0.0):
    A.fresh_fish(ctx, x, y, s * 0.7)


def tipglass(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """The glass, tipped over its right edge until it lies on its side (k = 1), its open end towards Tiger."""
    ctx.save()
    ctx.translate(x + 58 * s, y)
    ctx.rotate(1.47 * k)
    glass(ctx, -58 * s, 0, s)
    ctx.restore()


def pushpaw(ctx, x, y, s=1.0, t=0.0, k=0.0, tip=0.0):
    """Tiger's own front leg (cat_sit hides it) reaching for the top of the glass and pushing."""
    if not (k > 0.0):
        return
    sh = (x + 26 * s, y - 74 * s)
    a = 1.47 * min(tip, 0.3)
    top = (GL[0] + 58 - 100 * math.cos(a) + 108 * math.sin(a), GL[1] - 108 * math.cos(a) - 100 * math.sin(a))
    rest = (x + 26 * s, y - 8 * s)
    end = (lerp(rest[0], top[0], k), lerp(rest[1], top[1], k))
    mid = ((sh[0] + end[0]) / 2, (sh[1] + end[1]) / 2 + 14 * s * k)
    pts = [((1 - u) ** 2 * sh[0] + 2 * u * (1 - u) * mid[0] + u * u * end[0],
            (1 - u) ** 2 * sh[1] + 2 * u * (1 - u) * mid[1] + u * u * end[1]) for u in [i / 12 for i in range(13)]]
    A.foreleg(ctx, A.TIGER, pts, s, ang=-0.5 * k)


PROPS.update(bitfish=bitfish, tipglass=tipglass, pushpaw=pushpaw)
