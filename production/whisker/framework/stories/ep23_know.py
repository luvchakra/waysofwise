"""Episode 23: The Bird Who Knew Everything (was: To Know That You Do Not Know) (knowledge). Remade 2026-12-22 like season 1: the bird who knows everything
has never been outside, Whisker once said he could swim, and somebody opens a little door. Voices: ElevenLabs (tts='eleven').
Pandit-ji the caged myna, the bookshop front, the river seen from the water tank, rear-view cats and Tiger's
kinked tail are episode props, registered here only (no shared framework changes)."""
import numpy as np
import whisker.engine as E
import whisker.art as A
import whisker.voices as VO
from whisker.engine import *
from whisker.remake import *
from whisker import score as _sc

S = SPOTS
EP = Episode(
    id='ep23', title='The Bird Who Knew Everything',
    nugget="Three exciting words: I don't know!",
    source='Tao Te Ching, chapter 71', tod='dusk', rain=False, seed=23, rules=True, tts='eleven')

# Pandit-ji: his own ElevenLabs voice ('pandit' in eleven/voices.json); the old Kokoro voice only guesses lengths
VO.VOICES['pandit'] = dict(voice='am_puck', speed=1.2, pitch=1.2, formant='shifted', eq='highpass=f=170', gain_db=-1)
E.CAST['pandit'] = dict(pal=None, voice='pandit', size=1, sub='#ffe27a')
E.CAST['pandit_soft'] = E.CAST['pandit']

EP.lines([
    ('co1', 'narrator', '[playful] This is Pandit-ji. And Pandit-ji knows EVERYTHING.'),
    ('p1', 'pandit', "[proud] The moon's made of rock! The capital of Japan is Tokyo!"),
    ('co2', 'narrator', "[whispers] But one very small cat is about to ask him one very small question. [playful] And Pandit-ji won't know what to say."),
    ('n1', 'narrator', '[warmly] A new bookshop had opened in the lane. And by the door hung a cage. And in the cage sat Pandit-ji.'),
    ('t1', 'tiger', '[amazed] How do you know so MUCH?'),
    ('p2', 'pandit', "[proud] I listen! I've heard every book in this shop! Ask me anything!"),
    ('t2', 'tiger', '[excited] Whisker! Pandit-ji knows everything! [thoughtful] He knows way more than you.'),
    ('w1', 'whisker', '[amused] Oh, he does. [warmly] Ask him about something you love.'),
    ('t3', 'tiger', "[happily] Pandit-ji, what's the river like?"),
    ('p3', 'pandit', '[proud] The river is three hundred metres wide! And the river is BLUE!'),
    ('t4', 'tiger', "[confused] It's not blue. [softly] In the evening, it goes all silver. And there's a bridge, with lights on. And it smells of mud, and fish."),
    ('p4', 'pandit', '[nervous] The book says blue.'),
    ('t5', 'tiger', "[curious] Haven't you ever seen it?"),
    ('n2', 'narrator', "[softly] And Pandit-ji didn't say anything. He looked at his little cage. [sad] He'd never, ever been outside it."),
    ('p5', 'pandit', "[quietly] I've only heard about it."),
    ('t6', 'tiger', "[sad] I made him sad, Whisker. I didn't mean to."),
    ('w2', 'whisker', "[softly] I know you didn't. [thoughtful] When I was small, I told everybody I could swim. [amused] I'd never even been in a puddle."),
    ('t7', 'tiger', '[gasps] What happened?'),
    ('w3', 'whisker', "[chuckles] Somebody said, show us! [softly] And I was so scared to say, I don't know how. I think Pandit-ji is scared too."),
    ('n3', 'narrator', '[softly] So the next day, Tiger went back.'),
    ('t8', 'tiger', "[gently] Pandit-ji? I came to tell you about the river. [softly] If you'd like."),
    ('p6', 'pandit', "[softly] Yes, please. I... I don't know what it's like."),
    ('n4', 'narrator', '[warmly] They were the bravest words he\'d ever said. So Tiger told him everything. The silver, and the lights, and the mud, and the fish.'),
    ('n5', 'narrator', '[whispers] And somebody else was listening too. It was the man from the bookshop. [joyful] And that evening, he opened the little door.'),
    ('p7', 'pandit', "[amazed] Oh! It ISN'T blue!"),
    ('t9', 'tiger', '[giggles] I told you!'),
    ('t10', 'tiger', "[curious] Is there something you don't know how to do yet? [whispers] I can't whistle."),
    ('w4', 'whisker', "[warmly] You can always say, I don't know. [softly] That's how all the good stories start."),
    ('t11', 'tiger', '[curious] Whisker? How many stars are there?'),
    ('w5', 'whisker', "[softly] I don't know."),
    ('t12', 'tiger', "[happily] Me neither! Let's count. [sleepy] One... two... three..."),
    ('w6', 'whisker', "[warmly] And if you don't know, little one, just say so. [softly] We'll find out together."),
])



# ------------------------------------------------------------------ Tiger's kinked tail (from story 15 onward)
A.TIGER['kink'] = True
if not getattr(A, '_ep23_tail', False):
    _orig_tail = A._tail

    def _tail_kink(ctx, P, pts, width, s):
        if not P.get('kink'):
            return _orig_tail(ctx, P, pts, width, s)
        (px, py), (ex, ey) = pts[-2], pts[-1]
        dx, dy = ex - px, ey - py
        n = math.hypot(dx, dy) or 1
        dx, dy = dx / n, dy / n
        ca, sa = math.cos(1.25), math.sin(1.25)
        L = width * 1.35
        kx, ky = ex + (dx * ca - dy * sa) * L, ey + (dx * sa + dy * ca) * L

        def path():
            ctx.move_to(*pts[0])
            ctx.curve_to(*pts[1], *pts[2], *pts[3])
            if len(pts) > 4:
                ctx.curve_to(*pts[4], *pts[5], *pts[6])
            ctx.line_to(kx, ky)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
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

    A._tail = _tail_kink
    A._ep23_tail = True

# ------------------------------------------------------------------ custom sets: a function passed as set=
if not getattr(E, '_ep23_set', False):
    _orig_draw_set = E.draw_set

    def _draw_set(ctx, ep, s, tl, tg):
        if callable(s.set):
            kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
            s.set(ctx, ep, s, tl, tg, kw)
        else:
            _orig_draw_set(ctx, ep, s, tl, tg)

    E.draw_set = _draw_set
    E._ep23_set = True

# captions: allow a display text that differs from the spoken text
if not getattr(E, '_ep23_ov', False):
    _orig_overlays = E.overlays

    def _overlays(ctx, ep, s, tl):
        swapped = []
        for lid, _ in getattr(s, 'line_at', []):
            l = ep.L[lid]
            if 'text_show' in l:
                swapped.append((l, l['text']))
                l['text'] = l['text_show']
        try:
            _orig_overlays(ctx, ep, s, tl)
        finally:
            for l, t in swapped:
                l['text'] = t

    E.overlays = _overlays
    E._ep23_ov = True

# ------------------------------------------------------------------ sounds: myna squawk, soft wind
if not getattr(_sc.Mix, '_ep23', False):
    _orig_sfx = _sc.Mix.sfx_at

    def _sfx(self, t, name):
        SR = _sc.SR
        if name == 'squawk':
            for c, f0 in ((0.0, 2500), (0.17, 2900), (0.36, 2300)):
                m = int(0.14 * SR)
                tm = np.arange(m) / SR
                f = f0 + 700 * np.sin(2 * np.pi * 17 * tm) - 900 * tm / 0.14
                ph = 2 * np.pi * np.cumsum(f) / SR
                sig = (np.sin(ph) + 0.35 * np.sin(2 * ph)) * _sc.adsr(m, 0.1, 0.3, 0.7, 0.25)
                self.add(self.sfx, t + c, sig, 0.035)
        elif name == 'wind':
            m = int(6.0 * SR)
            tm = np.arange(m) / SR
            sig = _sc.lp(self.rng.standard_normal(m), 500) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * tm)) \
                * np.sin(np.pi * tm / 6.0) ** 2
            self.add(self.sfx, t, sig, 0.5)
        else:
            _orig_sfx(self, t, name)

    _sc.Mix.sfx_at = _sfx
    _sc.Mix._ep23 = True


# ------------------------------------------------------------------ Pandit-ji the myna
M_BODY, M_HEAD, M_WING, M_BELLY, M_YEL, M_YEL2 = '#3a2c28', '#17120f', '#221a18', '#5a443a', '#f6bf2c', '#dc9518'


def myna(ctx, x, y, s=1.0, t=0.0, talk=0.0, puff=0.0, small=0.0, tilt=0.0, down=0.0, eye=1.0, look=(0.3, 0.2), face=1):
    """Perched myna facing right. (x, y) = where the feet grip the perch."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(face * s * (1 - 0.08 * small), s * (1 - 0.13 * small))
    bob = -7 * puff + 6 * small + math.sin(t * 2.4) * 1.2
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    # tail feathers
    poly(ctx, [(-30, -52), (-98, 30), (-74, 44), (-58, 40), (-14, -24)])
    fill_stroke(ctx, M_WING, 4)
    poly(ctx, [(-98, 30), (-74, 44), (-70, 36), (-90, 24)])
    setc(ctx, '#efe9dc')
    ctx.fill()
    # legs
    for lx in (-6, 14):
        ctx.move_to(lx, -30)
        ctx.line_to(lx + 2, -2)
        setc(ctx, LINE)
        ctx.set_line_width(9)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        ctx.move_to(lx, -30)
        ctx.line_to(lx + 2, -2)
        setc(ctx, M_YEL)
        ctx.set_line_width(5)
        ctx.stroke()
        for k in (-9, 0, 9):
            ctx.move_to(lx + 2, -3)
            ctx.line_to(lx + 2 + k, 7)
            setc(ctx, M_YEL2)
            ctx.set_line_width(4)
            ctx.stroke()
    # body
    ctx.save()
    ctx.translate(0, -66 + bob)
    ctx.rotate(-0.38 + 0.1 * small)
    ellipse(ctx, 0, 0, 46 + 9 * puff, 64 + 3 * puff)
    path = ctx.copy_path()
    setc(ctx, M_BODY)
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    setc(ctx, M_BELLY)
    ellipse(ctx, 30, 22, 32 + 8 * puff, 46)
    ctx.fill()
    setc(ctx, mix(M_BODY, '#ffffff', 0.14))
    ellipse(ctx, -10, -52, 36, 12)
    ctx.fill()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    # wing
    ctx.move_to(-30, -34)
    ctx.curve_to(-52, -4, -48, 44, -26, 72)
    ctx.curve_to(-2, 50, 8, 6, -4, -32)
    ctx.close_path()
    fill_stroke(ctx, M_WING, 3.5)
    ctx.move_to(-34, 22)
    ctx.curve_to(-26, 28, -14, 28, -4, 20)
    setc(ctx, '#efe9dc')
    ctx.set_line_width(7)
    ctx.stroke()
    for k in range(3):
        ctx.move_to(-36 + k * 9, 36 + k * 5)
        ctx.line_to(-22 + k * 7, 56 + k * 3)
        setc(ctx, mix(M_WING, '#ffffff', 0.18))
        ctx.set_line_width(2.5)
        ctx.stroke()
    if puff > 0.05:   # ruffled chest
        setc(ctx, M_BELLY)
        for k in range(5):
            yy = -30 + k * 17
            xx = 44 + 9 * puff - abs(k - 2) * 7
            poly(ctx, [(xx - 6, yy - 6), (xx + 9 * puff, yy), (xx - 6, yy + 6)])
            setc(ctx, mix(M_BELLY, '#ffffff', 0.12))
            ctx.fill()
    ctx.restore()
    # head
    hx, hy = 24 + 4 * puff - 4 * small, -134 + bob + 10 * small
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(tilt + down * 0.55)
    ellipse(ctx, -8, 20, 30, 26)            # neck hood
    setc(ctx, M_HEAD)
    ctx.fill()
    if puff > 0.05:                         # raised crest
        for k in range(4):
            a = -2.3 + k * 0.32
            poly(ctx, [(math.cos(a) * 26, math.sin(a) * 26), (math.cos(a - 0.1) * (36 + 12 * puff), math.sin(a - 0.1) * (36 + 12 * puff)),
                       (math.cos(a + 0.3) * 27, math.sin(a + 0.3) * 27)])
            fill_stroke(ctx, M_HEAD, 2.5)
    # beak (behind the head circle edge)
    op = talk * 15
    poly(ctx, [(20, 2), (56, 8 + op * 0.9), (22, 15 + op * 0.5)])
    fill_stroke(ctx, M_YEL2, 3)
    if talk > 0.1:
        poly(ctx, [(22, 0), (50, 2), (50, 7 + op * 0.6), (22, 12)])
        setc(ctx, '#7a2a22')
        ctx.fill()
    poly(ctx, [(18, -10), (62, 0 - op * 0.25), (20, 6)])
    fill_stroke(ctx, M_YEL, 3)
    ellipse(ctx, 0, 0, 31, 30)
    fill_stroke(ctx, M_HEAD, 4)
    setc(ctx, mix(M_HEAD, '#ffffff', 0.13))
    ellipse(ctx, -6, -19, 17, 6)
    ctx.fill()
    # yellow eye patch + eye
    ctx.move_to(4, -4)
    ctx.curve_to(8, -16, 26, -12, 24, -2)
    ctx.curve_to(22, 8, 6, 8, 4, -4)
    setc(ctx, M_YEL)
    ctx.fill()
    eo = max(eye, 0.0)
    if eo < 0.15:
        ctx.arc(12, -6, 8, 0.2, math.pi - 0.2)
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
    else:
        ellipse(ctx, 12, -6, 9, 9 * eo)
        fill_stroke(ctx, '#fff8e8', 2.5)
        setc(ctx, '#1a1210')
        ellipse(ctx, 12 + look[0] * 3.5, -6 + look[1] * 3.5, 4.6, min(4.6, 9 * eo))
        ctx.fill()
        setc(ctx, '#ffffff')
        ellipse(ctx, 13.5 + look[0] * 3.5, -8 + look[1] * 3.5, 1.5, 1.5)
        ctx.fill()
        if small > 0.3:                     # worried brow
            ctx.move_to(0, -15)
            ctx.line_to(22, -20 - 4 * small)
            setc(ctx, mix(M_HEAD, '#ffffff', 0.4))
            ctx.set_line_width(3)
            ctx.stroke()
    ctx.restore()
    ctx.restore()


BRASS, BRASS_D, BRASS_L = '#c99a3c', '#7d5c22', '#f1d589'
HOOK = (215, 850)
PERCH_Y = 255


def cage(ctx, t, bird, sway=1.0):
    """Hanging dome cage with Pandit-ji inside. bird = keyword options for myna (plus dx along the perch)."""
    ctx.save()
    ctx.translate(*HOOK)
    # wall bracket (does not sway)
    ctx.move_to(-118, -18)
    ctx.line_to(-118, 60)
    setc(ctx, LINE)
    ctx.set_line_width(16)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    for col, w in ((LINE, 12), ('#4a4038', 7)):
        ctx.move_to(-116, -4)
        ctx.curve_to(-70, -24, -30, -26, 0, -12)
        ctx.curve_to(10, -6, 8, 6, 0, 6)
        ctx.move_to(-116, 46)
        ctx.curve_to(-80, 30, -60, 4, -52, -18)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    ctx.rotate(math.sin(t * 0.9) * 0.018 * sway + math.sin(t * 2.3) * 0.006 * sway)
    HW, Y0, Y1 = 108, 100, 362
    # ring + top
    ctx.arc(0, 14, 11, 0, 2 * math.pi)
    setc(ctx, LINE)
    ctx.set_line_width(8)
    ctx.stroke()
    ctx.arc(0, 14, 11, 0, 2 * math.pi)
    setc(ctx, BRASS)
    ctx.set_line_width(4)
    ctx.stroke()

    def bars(xs, col, w):
        for bx in xs:
            ctx.move_to(bx, Y1)
            ctx.line_to(bx, Y0)
            ctx.curve_to(bx, 58, bx * 0.35, 30, 0, 27)
            setc(ctx, col)
            ctx.set_line_width(w)
            ctx.stroke()

    # inside tint, back bars
    ctx.move_to(-HW, Y1)
    ctx.line_to(-HW, Y0)
    ctx.curve_to(-HW, 58, -HW * 0.35, 30, 0, 27)
    ctx.curve_to(HW * 0.35, 30, HW, 58, HW, Y0)
    ctx.line_to(HW, Y1)
    ctx.close_path()
    setc(ctx, (0.25, 0.16, 0.1, 0.16))
    ctx.fill()
    bars((-86, -43, 0, 43, 86), BRASS_D, 3)
    # perch, seed cup
    ctx.rectangle(-HW, PERCH_Y, 2 * HW, 9)
    fill_stroke(ctx, '#9a6a3c', 3)
    ctx.rectangle(-HW + 6, Y1 - 44, 40, 30)
    fill_stroke(ctx, '#d8dde2', 3)
    b = dict(bird)
    dx = b.pop('dx', 0.0)
    myna(ctx, -10 + dx, PERCH_Y, 1.0, t, **b)
    # front bars + bands
    bars((-HW, -64, -21, 21, 64, HW), LINE, 7)
    bars((-HW, -64, -21, 21, 64, HW), BRASS, 4)
    for bx in (-64, -21, 21, 64):
        ctx.move_to(bx - 1, Y1)
        ctx.line_to(bx - 1, Y0)
        setc(ctx, BRASS_L, 0.7)
        ctx.set_line_width(1.2)
        ctx.stroke()
    for yy in (Y0, 232):
        ctx.move_to(-HW, yy)
        ctx.curve_to(-HW * 0.5, yy + 12, HW * 0.5, yy + 12, HW, yy)
        setc(ctx, LINE)
        ctx.set_line_width(7)
        ctx.stroke()
        ctx.move_to(-HW, yy)
        ctx.curve_to(-HW * 0.5, yy + 12, HW * 0.5, yy + 12, HW, yy)
        setc(ctx, BRASS)
        ctx.set_line_width(4)
        ctx.stroke()
    ctx.move_to(-HW - 8, Y1)
    ctx.line_to(HW + 8, Y1)
    ctx.line_to(HW + 2, Y1 + 26)
    ctx.curve_to(HW * 0.5, Y1 + 38, -HW * 0.5, Y1 + 38, -HW - 2, Y1 + 26)
    ctx.close_path()
    ctx.set_source(lin_grad(-HW, 0, HW, 0, [(0, BRASS_L), (0.4, BRASS), (1, BRASS_D)]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.restore()


# ------------------------------------------------------------------ the bookshop front
SX0, SX1, SY0, SY1 = 392, 1000, 640, 1560
SPINES = ['#b4483c', '#d9a23f', '#3f7f86', '#e9dcc0', '#6b4a7a', '#4f7d4a', '#c9703a', '#2f4f73', '#a23a52', '#e0c06a']


def _books(ctx, rnd, x0, x1, base, hmin, hmax, lean=True):
    xx = x0
    while xx < x1 - 12:
        w, h = rnd.uniform(13, 30), rnd.uniform(hmin, hmax)
        col = rnd.choice(SPINES)
        if lean and rnd.random() < 0.08 and xx + 60 < x1:
            ctx.save()
            ctx.translate(xx + 4, base)
            ctx.rotate(0.28)
            ctx.rectangle(0, -h, w, h)
            fill_stroke(ctx, col, 2)
            ctx.restore()
            xx += w + 26
            continue
        ctx.rectangle(xx, base - h, w, h)
        fill_stroke(ctx, col, 2)
        if w > 18:
            setc(ctx, mix(col, '#fff3c8', 0.55))
            ctx.rectangle(xx + 3, base - h + 10, w - 6, 5)
            ctx.rectangle(xx + 3, base - 18, w - 6, 3)
            ctx.fill()
        xx += w + rnd.uniform(0.5, 2.5)


def _stack(ctx, rnd, x, base, n, w=120):
    yy = base
    for k in range(n):
        h = rnd.uniform(18, 30)
        ww = w * rnd.uniform(0.78, 1.0)
        ox = rnd.uniform(-10, 10)
        ctx.rectangle(x - ww / 2 + ox, yy - h, ww, h)
        fill_stroke(ctx, rnd.choice(SPINES), 2.5)
        ctx.rectangle(x + ww / 2 + ox - 9, yy - h + 3, 7, h - 6)
        setc(ctx, '#f5ecd8')
        ctx.fill()
        yy -= h


def bookshop(ctx, ep, s, tl, tg, kw):
    """Afternoon lane with the bookshop. Options: bird (dict of myna options), late (0..1 more golden),
    slips [(frac, text, x, y)], page 0..1, sway."""
    late = kw.get('late', 0.0)
    rnd = random.Random(23)
    # plaster wall
    ctx.rectangle(-500, -500, 2080, 2060)
    ctx.set_source(lin_grad(0, 0, 0, 1560, [(0, '#f0c693'), (0.55, '#e7b27e'), (1, '#cf9364')]))
    ctx.fill()
    for _ in range(26):                      # weathered patches
        px, py = rnd.uniform(-300, 1300), rnd.uniform(0, 1500)
        setc(ctx, (0.55, 0.32, 0.2, rnd.uniform(0.03, 0.08)))
        ellipse(ctx, px, py, rnd.uniform(40, 150), rnd.uniform(20, 70))
        ctx.fill()
    for bx0, by0 in ((60, 1330), (1010, 1180)):   # bare brick showing through
        for r in range(4):
            for c in range(3):
                if rnd.random() < 0.75:
                    ctx.rectangle(bx0 + c * 46 + (r % 2) * 22, by0 + r * 24, 42, 20)
                    setc(ctx, mix('#b9603f', '#9a4a32', rnd.random()), 0.8)
                    ctx.fill()
    ctx.rectangle(-500, 1470, 2080, 90)           # painted skirting band
    setc(ctx, (0.45, 0.22, 0.18, 0.5))
    ctx.fill()
    # lane
    ctx.rectangle(-500, 1560, 2080, 900)
    ctx.set_source(lin_grad(0, 1560, 0, 1920, [(0, '#b3906f'), (1, '#77594a')]))
    ctx.fill()
    for k in range(7):
        yy = 1590 + k * k * 9 + k * 22
        ctx.move_to(-500, yy)
        ctx.line_to(1580, yy)
        setc(ctx, (0.3, 0.18, 0.14, 0.22))
        ctx.set_line_width(3)
        ctx.stroke()
    # shop interior
    ctx.rectangle(SX0, SY0, SX1 - SX0, SY1 - SY0)
    ctx.set_source(lin_grad(0, SY0, 0, SY1, [(0, '#3b4a48'), (1, '#1f2a2e')]))
    ctx.fill()
    ctx.save()
    ctx.rectangle(SX0, SY0, SX1 - SX0, SY1 - SY0)
    ctx.clip()
    ctx.set_source(rad_grad(700, 800, 10, 520, [(0, (1, 0.85, 0.5, 0.55)), (1, (1, 0.8, 0.4, 0))]))
    ctx.paint()
    for row in range(5):
        base = 830 + row * 118
        _books(ctx, rnd, SX0 + 26, SX1 - 26, base, 62, 100)
        ctx.rectangle(SX0, base, SX1 - SX0, 12)
        ctx.set_source(lin_grad(0, base, 0, base + 12, [(0, '#c79a62'), (1, '#7d5a36')]))
        ctx.fill()
    # counter with stacks
    ctx.rectangle(SX0, 1392, SX1 - SX0, 170)
    ctx.set_source(lin_grad(0, 1392, 0, 1560, [(0, '#a87848'), (1, '#6e4a2c')]))
    ctx.fill()
    ctx.rectangle(SX0, 1392, SX1 - SX0, 14)
    setc(ctx, '#d2a56e')
    ctx.fill()
    for k in range(5):
        ctx.move_to(SX0 + 60 + k * 120, 1406)
        ctx.line_to(SX0 + 60 + k * 120, 1560)
        setc(ctx, LINE, 0.35)
        ctx.set_line_width(3)
        ctx.stroke()
    _stack(ctx, rnd, 560, 1392, 5)
    _stack(ctx, rnd, 720, 1392, 3, 130)
    _stack(ctx, rnd, 890, 1392, 6, 110)
    # hanging bulb
    ctx.move_to(700, SY0)
    ctx.line_to(700, 770)
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    fl = 0.85 + 0.15 * math.sin(tg * 3.3)
    ctx.set_source(rad_grad(700, 790, 4, 120, [(0, (1, 0.96, 0.75, 0.95 * fl)), (1, (1, 0.9, 0.5, 0))]))
    ellipse(ctx, 700, 790, 120, 120)
    ctx.fill()
    ellipse(ctx, 700, 788, 16, 20)
    fill_stroke(ctx, '#fff6d0', 2.5)
    ctx.restore()
    # door frame
    ctx.rectangle(SX0, SY0, SX1 - SX0, SY1 - SY0)
    setc(ctx, LINE)
    ctx.set_line_width(30)
    ctx.stroke()
    ctx.rectangle(SX0, SY0, SX1 - SX0, SY1 - SY0)
    setc(ctx, '#2f8079')
    ctx.set_line_width(22)
    ctx.stroke()
    # scalloped cloth valance
    n = 8
    wv = (SX1 - SX0 + 22) / n
    for k in range(n):
        x0 = SX0 - 11 + k * wv
        sw = math.sin(tg * 1.4 + k * 0.8) * 3
        ctx.move_to(x0, SY0 - 4)
        ctx.line_to(x0 + wv, SY0 - 4)
        ctx.line_to(x0 + wv + sw, SY0 + 52)
        ctx.curve_to(x0 + wv * 0.75 + sw, SY0 + 86, x0 + wv * 0.25 + sw, SY0 + 86, x0 + sw, SY0 + 52)
        ctx.close_path()
        fill_stroke(ctx, '#c9483c' if k % 2 == 0 else '#f6e7c6', 3.5)
    # step
    ctx.rectangle(SX0 - 30, SY1 - 6, SX1 - SX0 + 60, 40)
    ctx.set_source(lin_grad(0, SY1 - 6, 0, SY1 + 34, [(0, '#d9c3a6'), (1, '#9a826a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    # sign board
    ctx.rectangle(352, 470, 690, 138)
    fill_stroke(ctx, '#fbf1d6', 6)
    ctx.rectangle(366, 484, 662, 110)
    setc(ctx, '#b4382f')
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.select_font_face('Yatra One', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(76)
    e = ctx.text_extents('KITAB GHAR')
    ctx.move_to(697 - e.x_advance / 2, 556)
    setc(ctx, '#a02c26')
    ctx.show_text('KITAB GHAR')
    ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(24)
    e = ctx.text_extents('BOOKS  ·  OLD & NEW')
    ctx.move_to(697 - e.x_advance / 2, 587)
    setc(ctx, '#3b5a57')
    ctx.show_text('BOOKS  ·  OLD & NEW')
    # upper window with shutters
    ctx.rectangle(520, 120, 300, 230)
    fill_stroke(ctx, '#33464a', 5)
    for sx in (520, 760):
        ctx.rectangle(sx - 60 if sx == 520 else sx + 60, 120, 60, 230)
        fill_stroke(ctx, '#2f8079', 4)
    ctx.rectangle(500, 350, 340, 16)
    fill_stroke(ctx, '#d9c3a6', 4)
    # tulsi pot by the wall
    ctx.move_to(40, 1500)
    ctx.line_to(140, 1500)
    ctx.line_to(126, 1590)
    ctx.line_to(54, 1590)
    ctx.close_path()
    fill_stroke(ctx, '#b9603f', 4)
    ctx.rectangle(34, 1488, 112, 18)
    fill_stroke(ctx, '#c9774e', 4)
    for k in range(9):
        a = -math.pi / 2 + (k - 4) * 0.22 + math.sin(tg * 1.1 + k) * 0.03
        L = 110 + (k % 3) * 22
        ex, ey = 90 + math.cos(a) * L, 1488 + math.sin(a) * L
        ctx.move_to(90, 1488)
        ctx.line_to(ex, ey)
        setc(ctx, '#3f6a34')
        ctx.set_line_width(4)
        ctx.stroke()
        for j in range(3):
            fx, fy = lerp(90, ex, 0.45 + j * 0.25), lerp(1488, ey, 0.45 + j * 0.25)
            ellipse(ctx, fx, fy, 15, 9)
            fill_stroke(ctx, '#5f9a48' if (k + j) % 2 else '#4f8640', 2)
    # crate of books outside
    ctx.rectangle(880, 1592, 190, 96)
    fill_stroke(ctx, '#a5774a', 4)
    for k in range(1, 3):
        ctx.move_to(880, 1592 + k * 32)
        ctx.line_to(1070, 1592 + k * 32)
        setc(ctx, LINE, 0.5)
        ctx.set_line_width(3)
        ctx.stroke()
    _books(ctx, random.Random(5), 890, 1066, 1594, 34, 58, lean=False)
    # afternoon light: warm slant on the wall, awning shadow
    poly(ctx, [(-500, 300), (700, -500), (1300, -500), (-500, 1250)])
    setc(ctx, (1, 0.93, 0.7, 0.10 + 0.07 * late))
    ctx.fill()
    if late:
        ctx.rectangle(-500, -500, 2080, 2960)
        setc(ctx, (1, 0.55, 0.25, 0.10 * late))
        ctx.fill()
    # cage shadow on the wall, then the cage
    ctx.save()
    ctx.translate(HOOK[0] - 62, HOOK[1] + 70)
    ellipse(ctx, 0, 190, 100, 170)
    setc(ctx, (0.35, 0.18, 0.1, 0.13))
    ctx.fill()
    ctx.restore()
    bird = dict(kw.get('bird', {}))
    for k, v in list(bird.items()):
        bird[k] = V(v, tl, s.dur)
    bird['talk'] = max(bird.get('talk', 0), ep.mouth('pandit', tg), ep.mouth('pandit_soft', tg))
    if bird.pop('blink', True):
        bird['eye'] = bird.get('eye', 1.0) * blink(tg, 1.9, 3.1)
    cage(ctx, tg, bird, sway=kw.get('sway', 1.0))
    for a in s.actors:
        a.draw(ctx, tl, tg, s.dur, ep)
    # fact slips fluttering out of the cage
    for frac, text, x, y in kw.get('slips', ()):
        dt = tl - frac * s.dur
        if dt < 0 or dt > 3.0:
            continue
        a = smooth(dt / 0.2) * (1 - smooth((dt - 2.3) / 0.7))
        ctx.save()
        ctx.translate(x + math.sin(dt * 2.2 + x) * 8, y - dt * 34)
        ctx.rotate(math.sin(dt * 1.7 + y) * 0.07 - 0.05)
        k = 0.6 + 0.4 * smooth(dt / 0.2)
        ctx.scale(k, k)
        ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(27)
        e = ctx.text_extents(text)
        w = e.x_advance + 26
        ctx.rectangle(-w / 2, -24, w, 44)
        setc(ctx, (0.99, 0.96, 0.86, a))
        ctx.fill_preserve()
        setc(ctx, (0.17, 0.12, 0.1, a))
        ctx.set_line_width(2.5)
        ctx.stroke()
        ctx.move_to(-w / 2 + 13, 9)
        setc(ctx, (0.3, 0.16, 0.12, a))
        ctx.show_text(text)
        ctx.restore()
    pg = kw.get('page', 0.0)
    if pg > 0.02:
        book_page(ctx, 424, 1075, pg, tg)


def book_page(ctx, x, y, k, t):
    """What the book says: a flat blue river on a page."""
    for i, (bx, by, r) in enumerate(((x - 138, y - 62, 7), (x - 118, y - 40, 10))):
        if k > 0.2 + i * 0.2:
            ellipse(ctx, bx, by, r, r)
            fill_stroke(ctx, '#fbf5e4', 2.5)
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(0.05 + math.sin(t * 1.3) * 0.015)
    ctx.scale(k, k)
    ctx.rectangle(-96, -128, 192, 256)
    fill_stroke(ctx, '#fbf5e4', 4)
    ctx.select_font_face('Inter', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(21)
    setc(ctx, '#3a2c28')
    ctx.move_to(-66, -92)
    ctx.show_text('THE RIVER')
    ctx.move_to(-80, -30)
    for i in range(4):
        x0 = -80 + i * 40
        ctx.curve_to(x0 + 10, -46, x0 + 30, -14, x0 + 40, -30)
    ctx.line_to(80, 22)
    for i in range(4):
        x0 = 80 - i * 40
        ctx.curve_to(x0 - 10, 38, x0 - 30, 6, x0 - 40, 22)
    ctx.close_path()
    fill_stroke(ctx, '#2f7fd6', 3)
    setc(ctx, '#3a2c28')
    ctx.set_line_width(2.5)
    ctx.move_to(-70, 52)
    ctx.line_to(70, 52)
    for sx in (-70, 70):
        ctx.move_to(sx, 44)
        ctx.line_to(sx, 60)
    ctx.stroke()
    ctx.set_font_size(19)
    ctx.move_to(-30, 80)
    ctx.show_text('300 m')
    ctx.set_font_size(15)
    setc(ctx, '#6a5a50')
    ctx.move_to(-62, 108)
    ctx.show_text('colour: blue')
    ctx.restore()


# ------------------------------------------------------------------ rear-view cats (for the water tank)
DUSKC = '#4a3a66'


def _dusk(P, k=0.3):
    q = dict(P)
    for key in ('body', 'shade', 'light', 'white', 'stripe', 'patches'):
        if q.get(key):
            q[key] = mix(q[key], DUSKC, k)
    return q


def cat_rear(ctx, P, x, y, s, t=0.0, tilt=0.0):
    """Sitting cat seen from behind. (x, y) = ground centre."""
    lw = 4 * s
    sw = math.sin(t * 1.3 + x) * 14 * s
    A._tail(ctx, P, [(x + 50 * s, y - 14 * s), (x + 135 * s, y + 8 * s), (x + 178 * s, y - 20 * s + sw),
                     (x + 166 * s, y - 74 * s + sw)], 24 * s, s)
    ctx.move_to(x - 40 * s, y - 150 * s)
    ctx.curve_to(x - 70 * s, y - 120 * s, x - 98 * s, y - 80 * s, x - 90 * s, y - 34 * s)
    ctx.curve_to(x - 86 * s, y - 8 * s, x - 76 * s, y, x - 58 * s, y)
    ctx.line_to(x + 58 * s, y)
    ctx.curve_to(x + 76 * s, y, x + 86 * s, y - 8 * s, x + 90 * s, y - 34 * s)
    ctx.curve_to(x + 98 * s, y - 80 * s, x + 70 * s, y - 120 * s, x + 40 * s, y - 150 * s)
    ctx.close_path()
    path = ctx.copy_path()
    setc(ctx, P['body'])
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    setc(ctx, P['shade'])
    ellipse(ctx, x + 95 * s, y - 50 * s, 55 * s, 110 * s)
    ctx.fill()
    ellipse(ctx, x, y + 6 * s, 100 * s, 22 * s)
    ctx.fill()
    if P.get('stripe'):
        setc(ctx, P['stripe'])
        ctx.set_line_width(9 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(4):
            yy = y - (128 - k * 30) * s
            ctx.move_to(x - 70 * s, yy + 8 * s)
            ctx.curve_to(x - 30 * s, yy - 10 * s, x + 30 * s, yy - 10 * s, x + 70 * s, yy + 8 * s)
            ctx.stroke()
    setc(ctx, (1.0, 0.85, 0.6, 0.22))          # evening rim light
    ellipse(ctx, x - 96 * s, y - 70 * s, 22 * s, 90 * s)
    ctx.fill()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, P['line'])
    ctx.set_line_width(lw)
    ctx.stroke()
    hs = s * P['head']
    hx, hy = x, y - 205 * s
    ctx.save()
    ctx.translate(hx, hy)
    ctx.rotate(tilt)
    ctx.translate(-hx, -hy)
    A._ears(ctx, P, hx, hy, hs, max(0, math.sin(t * 0.9 + x) ** 30), lw)
    ctx.move_to(hx, hy - 58 * hs)
    ctx.curve_to(hx + 50 * hs, hy - 60 * hs, hx + 72 * hs, hy - 30 * hs, hx + 72 * hs, hy + 2 * hs)
    ctx.line_to(hx + 82 * hs, hy + 14 * hs)
    ctx.line_to(hx + 66 * hs, hy + 20 * hs)
    ctx.line_to(hx + 74 * hs, hy + 32 * hs)
    ctx.curve_to(hx + 52 * hs, hy + 52 * hs, hx + 26 * hs, hy + 58 * hs, hx, hy + 58 * hs)
    ctx.curve_to(hx - 26 * hs, hy + 58 * hs, hx - 52 * hs, hy + 52 * hs, hx - 74 * hs, hy + 32 * hs)
    ctx.line_to(hx - 66 * hs, hy + 20 * hs)
    ctx.line_to(hx - 82 * hs, hy + 14 * hs)
    ctx.line_to(hx - 72 * hs, hy + 2 * hs)
    ctx.curve_to(hx - 72 * hs, hy - 30 * hs, hx - 50 * hs, hy - 60 * hs, hx, hy - 58 * hs)
    ctx.close_path()
    hp = ctx.copy_path()
    setc(ctx, P['body'])
    ctx.fill()
    ctx.save()
    ctx.append_path(hp)
    ctx.clip()
    setc(ctx, P['shade'])
    ellipse(ctx, hx + 70 * hs, hy + 30 * hs, 50 * hs, 70 * hs)
    ctx.fill()
    if P.get('stripe'):
        setc(ctx, P['stripe'])
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for dx, ln in ((-22, 30), (0, 40), (22, 30)):
            ctx.move_to(hx + dx * hs, hy - 58 * hs)
            ctx.line_to(hx + dx * hs * 0.8, hy - (58 - ln) * hs)
            ctx.set_line_width(7 * hs)
            ctx.stroke()
        for k in range(2):
            yy = hy + (8 + k * 20) * hs
            ctx.move_to(hx - 40 * hs, yy + 4 * hs)
            ctx.curve_to(hx - 14 * hs, yy - 6 * hs, hx + 14 * hs, yy - 6 * hs, hx + 40 * hs, yy + 4 * hs)
            ctx.set_line_width(6 * hs)
            ctx.stroke()
    setc(ctx, (1.0, 0.85, 0.6, 0.22))
    ellipse(ctx, hx - 74 * hs, hy, 18 * hs, 50 * hs)
    ctx.fill()
    ctx.restore()
    ctx.append_path(hp)
    setc(ctx, P['line'])
    ctx.set_line_width(lw)
    ctx.stroke()
    ctx.restore()


# ------------------------------------------------------------------ the river from the water tank
HZ = 800


def _rk(y):
    return min(max((y - HZ) / 900.0, 0), 1)


def _rcx(y):
    k = _rk(y)
    return 560 + (60 + 190 * k) * math.sin(k * 5.2 + 0.5) - 60 * k


def _rw(y):
    k = _rk(y)
    return 10 + 250 * k ** 1.5


def river(ctx, ep, s, tl, tg, kw):
    """Evening river, silver like a ribbon. Options: cats ('tiger',) or ('whisker', 'tiger'), glow."""
    rnd = random.Random(71)
    ctx.rectangle(-500, -500, 2080, 3000)
    ctx.set_source(lin_grad(0, 0, 0, HZ, [(0, '#33305e'), (0.45, '#7a5484'), (0.78, '#e08f78'), (0.93, '#f8c188'), (1, '#ffe3b0')]))
    ctx.fill()
    for _ in range(40):                          # first stars
        sx, sy = rnd.uniform(-200, 1280), rnd.uniform(-100, 380)
        a = (0.25 + 0.35 * abs(math.sin(tg * rnd.uniform(0.6, 1.6) + sx))) * (1 - sy / 480)
        setc(ctx, (1, 0.97, 0.88, a))
        ellipse(ctx, sx, sy, 2.2, 2.2)
        ctx.fill()
    ctx.set_source(rad_grad(700, HZ - 6, 10, 420, [(0, (1, 0.93, 0.7, 0.9)), (0.3, (1, 0.75, 0.5, 0.4)), (1, (1, 0.6, 0.4, 0))]))
    ellipse(ctx, 700, HZ - 6, 420, 420)
    ctx.fill()
    ellipse(ctx, 700, HZ - 2, 58, 58)
    setc(ctx, (1, 0.95, 0.8, 0.95))
    ctx.fill()
    for cx_, cy_, w_ in ((250, 520, 210), (820, 430, 260), (560, 640, 170), (40, 660, 150)):   # thin clouds
        xx = cx_ + (tg * 3) % 60
        setc(ctx, (1, 0.8, 0.72, 0.26))
        ellipse(ctx, xx, cy_, w_, 13)
        ctx.fill()
        setc(ctx, (0.5, 0.36, 0.56, 0.22))
        ellipse(ctx, xx + 30, cy_ + 12, w_ * 0.8, 9)
        ctx.fill()
    # far bank: low hills and the far town
    ctx.move_to(-500, HZ + 6)
    xx = -500
    while xx < 1600:
        ctx.line_to(xx, HZ - 16 - 26 * abs(math.sin(xx * 0.004 + 1)) - 10 * math.sin(xx * 0.013))
        xx += 40
    ctx.line_to(1600, HZ + 6)
    ctx.close_path()
    setc(ctx, '#7d5f88')
    ctx.fill()
    for _ in range(46):
        bx = rnd.uniform(-300, 1380)
        bh = rnd.uniform(8, 30)
        ctx.rectangle(bx, HZ + 2 - bh, rnd.uniform(10, 26), bh)
        setc(ctx, '#5f4a74')
        ctx.fill()
        if rnd.random() < 0.6:
            setc(ctx, (1, 0.85, 0.5, 0.5 + 0.4 * math.sin(tg * 2 + bx)))
            ellipse(ctx, bx + 5, HZ - bh * 0.5, 1.8, 1.8)
            ctx.fill()
    # land
    ctx.rectangle(-500, HZ, 2080, 1600)
    ctx.set_source(lin_grad(0, HZ, 0, 1700, [(0, '#6a5680'), (0.3, '#4c4468'), (1, '#2b2844')]))
    ctx.fill()
    for _ in range(70):                          # fields and trees, soft blobs
        ty = rnd.uniform(HZ + 20, 1500)
        k = _rk(ty)
        tx = rnd.uniform(-300, 1380)
        if abs(tx - _rcx(ty)) < _rw(ty) + 30:
            continue
        setc(ctx, mix('#5a4f78', '#35345a', rnd.random()), 0.8)
        ellipse(ctx, tx, ty, (20 + 70 * k) * rnd.uniform(0.6, 1.3), (6 + 18 * k))
        ctx.fill()
    # the river ribbon
    ys = list(range(HZ - 2, 1760, 12))
    ctx.move_to(_rcx(ys[0]) - _rw(ys[0]), ys[0])
    for y in ys:
        ctx.line_to(_rcx(y) - _rw(y), y)
    for y in reversed(ys):
        ctx.line_to(_rcx(y) + _rw(y), y)
    ctx.close_path()
    rpath = ctx.copy_path()
    ctx.set_source(lin_grad(0, HZ, 0, 1700, [(0, '#f8e2bd'), (0.2, '#e3d8d2'), (0.5, '#c3ccd9'), (1, '#8e9db8')]))
    ctx.fill()
    ctx.save()
    ctx.append_path(rpath)
    ctx.clip()
    ctx.set_source(rad_grad(660, HZ + 40, 10, 520, [(0, (1, 0.9, 0.66, 0.6)), (1, (1, 0.85, 0.6, 0))]))
    ctx.paint()
    r2 = random.Random(9)
    for _ in range(150):                         # shimmer
        y = r2.uniform(HZ + 6, 1740)
        k = _rk(y)
        x = _rcx(y) + r2.uniform(-1, 1) * _rw(y)
        ph = r2.uniform(0, 6.28)
        a = (0.25 + 0.75 * max(0, math.sin(tg * r2.uniform(1.2, 2.6) + ph))) * 0.85
        L = (5 + 46 * k) * r2.uniform(0.5, 1.2)
        ctx.move_to(x - L + math.sin(tg * 0.7 + ph) * 6 * k, y)
        ctx.line_to(x + L + math.sin(tg * 0.7 + ph) * 6 * k, y)
        setc(ctx, (1, 1, 1, a))
        ctx.set_line_width(1 + 3.2 * k)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    # bridge light reflections
    BY = 1030
    bx0, bx1 = _rcx(BY) - _rw(BY) - 150, _rcx(BY) + _rw(BY) + 170
    nl = 17
    for i in range(nl):
        lx = lerp(bx0 + 30, bx1 - 30, i / (nl - 1))
        tw = 0.7 + 0.3 * math.sin(tg * 3 + i * 1.7)
        ctx.set_source(lin_grad(0, BY, 0, BY + 120, [(0, (1, 0.82, 0.4, 0.75 * tw)), (1, (1, 0.8, 0.4, 0))]))
        ctx.rectangle(lx - 3 + math.sin(tg * 2 + i) * 1.5, BY + 6, 6, 120)
        ctx.fill()
    ctx.restore()
    # boats: little dots with a lamp
    for i, (by, off, sp) in enumerate(((880, -0.3, 2.0), (950, 0.5, -1.5), (1150, -0.45, 3.0), (1290, 0.35, -2.5), (1440, -0.1, 3.5))):
        k = _rk(by)
        x = _rcx(by) + off * _rw(by) + sp * tg * (0.4 + k)
        yb = by + math.sin(tg * 1.4 + i) * 1.5 * (0.5 + k)
        w = 7 + 40 * k
        ctx.move_to(x - w, yb - 2 - 3 * k)
        ctx.curve_to(x - w * 0.6, yb + 4 + 8 * k, x + w * 0.6, yb + 4 + 8 * k, x + w, yb - 2 - 3 * k)
        ctx.close_path()
        setc(ctx, '#2a2540')
        ctx.fill()
        setc(ctx, (0.16, 0.14, 0.25, 0.3))
        ellipse(ctx, x, yb + 6 + 10 * k, w * 0.9, 2 + 4 * k)
        ctx.fill()
        ctx.set_source(rad_grad(x, yb - 6 - 8 * k, 1, 8 + 16 * k, [(0, (1, 0.9, 0.6, 0.95)), (1, (1, 0.8, 0.4, 0))]))
        ellipse(ctx, x, yb - 6 - 8 * k, 8 + 16 * k, 8 + 16 * k)
        ctx.fill()
    # the bridge
    for px in np.linspace(bx0 + 40, bx1 - 40, 7):
        ctx.rectangle(px - 5, BY, 10, 34)
        setc(ctx, '#2e2946')
        ctx.fill()
    ctx.move_to(bx0, BY + 2)
    ctx.curve_to(lerp(bx0, bx1, 0.3), BY - 10, lerp(bx0, bx1, 0.7), BY - 10, bx1, BY + 2)
    setc(ctx, '#2e2946')
    ctx.set_line_width(9)
    ctx.stroke()
    for i in range(nl):
        u = i / (nl - 1)
        lx = lerp(bx0 + 30, bx1 - 30, u)
        ly = BY - 12 - 7 * math.sin(u * math.pi)
        ctx.move_to(lx, ly + 10)
        ctx.line_to(lx, ly)
        setc(ctx, '#2e2946')
        ctx.set_line_width(2)
        ctx.stroke()
        tw = 0.75 + 0.25 * math.sin(tg * 3 + i * 1.7)
        ctx.set_source(rad_grad(lx, ly, 1, 20, [(0, (1, 0.95, 0.75, tw)), (0.25, (1, 0.8, 0.4, 0.6 * tw)), (1, (1, 0.7, 0.3, 0))]))
        ellipse(ctx, lx, ly, 20, 20)
        ctx.fill()
    # near rooftops
    r3 = random.Random(4)
    xx = -420
    while xx < 1500:
        w = r3.uniform(110, 210)
        top = r3.uniform(1500, 1600)
        ctx.rectangle(xx, top, w, 700)
        setc(ctx, mix('#262440', '#1b1a30', r3.random()))
        ctx.fill()
        if r3.random() < 0.5:                     # little rooftop tank or stair hut
            ctx.rectangle(xx + w * 0.2, top - 34, w * 0.3, 34)
            ctx.fill()
        for wy in range(int(top) + 30, 1700, 46):
            for wx in range(int(xx) + 18, int(xx + w) - 24, 44):
                if r3.random() < 0.3:
                    setc(ctx, (1, 0.8, 0.45, 0.55 + 0.25 * math.sin(tg * 1.3 + wx)))
                    ctx.rectangle(wx, wy, 16, 20)
                    ctx.fill()
        xx += w + r3.uniform(4, 16)
    # wind streaks
    for i in range(5):
        u = ((tg * 0.16 + i * 0.23) % 1.0)
        wx, wy = lerp(-200, 1250, u), 1180 + i * 62 + math.sin(u * 9 + i) * 16
        ctx.move_to(wx, wy)
        ctx.curve_to(wx + 40, wy - 10, wx + 80, wy + 10, wx + 130, wy - 2)
        setc(ctx, (1, 1, 1, 0.13 * math.sin(u * math.pi)))
        ctx.set_line_width(3)
        ctx.stroke()
    # the water tank's rim
    TY = 1716
    ctx.rectangle(-140, TY, 1360, 700)
    ctx.set_source(lin_grad(-140, 0, 1220, 0, [(0, '#8f859c'), (0.5, '#6f6884'), (1, '#474262')]))
    ctx.fill()
    ellipse(ctx, 540, TY, 680, 96)
    ctx.set_source(lin_grad(0, TY - 96, 0, TY + 96, [(0, '#bfb2bd'), (1, '#8c8098')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    ellipse(ctx, 540, TY + 4, 560, 70)
    setc(ctx, (0.25, 0.2, 0.33, 0.25))
    ctx.set_line_width(4)
    ctx.stroke()
    for name, cx_, sc in kw.get('cats', ()):
        P = _dusk(CAST[name]['pal'])
        s2 = sc * CAST[name]['size']
        setc(ctx, (0.1, 0.08, 0.18, 0.3))
        ellipse(ctx, cx_ + 20 * s2, TY + 26, 130 * s2, 16 * s2)
        ctx.fill()
        cat_rear(ctx, P, cx_, TY + 22, s2, tg, tilt=math.sin(tg * 0.5 + cx_) * 0.04)
    g = kw.get('glow', 0.0)
    if g:
        ctx.rectangle(-500, -500, 2080, 3000)
        setc(ctx, (1, 0.8, 0.55, 0.12 * g))
        ctx.fill()

# ------------------------------------------------------------------ the little door
_myna, _cage = myna, cage


def myna(ctx, x, y, s=1.0, t=0.0, gone=0.0, **k):
    if gone < 0.5:
        _myna(ctx, x, y, s, t, **k)


def cage(ctx, t, bird, sway=1.0):
    """The cage; bird=dict(door=0..1) swings a little door open on its right side."""
    b = dict(bird)
    door = b.pop('door', 0.0)
    _cage(ctx, t, b, sway)
    if door <= 0.01:
        return
    x0, y0, y1 = HOOK[0] + 24, HOOK[1] + 128, HOOK[1] + 236
    ctx.save()
    ctx.rectangle(x0, y0, 66, y1 - y0)               # the way out
    setc(ctx, '#e7a368')
    ctx.fill()
    ctx.rectangle(x0, y0, 66, y1 - y0)
    setc(ctx, LINE)
    ctx.set_line_width(9)
    ctx.stroke_preserve()
    setc(ctx, BRASS)
    ctx.set_line_width(5)
    ctx.stroke()
    hx, w = x0 + 66, 66 * math.sin(door * 1.25) + 2       # the door, hinged on the right
    sk = 16 * door
    for col, lw in ((LINE, 9), (BRASS, 5)):
        ctx.move_to(hx, y0)
        ctx.line_to(hx + w, y0 - sk)
        ctx.line_to(hx + w, y1 + sk)
        ctx.line_to(hx, y1)
        ctx.close_path()
        for u in (0.33, 0.66):
            ctx.move_to(hx + w * u, y0 - sk * u)
            ctx.line_to(hx + w * u, y1 + sk * u)
        setc(ctx, col)
        ctx.set_line_width(lw)
        ctx.stroke()
    ctx.restore()



def river_b(ctx, ep, s, tl, tg, kw):
    """The river, with Pandit-ji sitting on the tank between the two cats."""
    kw = dict(kw)
    b = {k: V(v, tl, s.dur) for k, v in kw.pop('bird').items()}
    river(ctx, ep, s, tl, tg, kw)
    setc(ctx, (0.1, 0.08, 0.18, 0.3))
    ellipse(ctx, 560, 1742, 70, 11)
    ctx.fill()
    _myna(ctx, 560, 1738, 0.95, tg, talk=ep.mouth('pandit', tg), **b)


def P(name, x, y, sc, **k):
    return (name, x, y, sc, k)


# ------------------------------------------------------------------ staging
TG = (345, 1712)                              # Tiger under the cage
T_UP = dict(look=(-0.5, -1.0), head_dy=-16, tilt=-0.16)
CAGE_C = (292, 1052, 2.2)                     # close on the cage (clear of the captions)
CAGE_CC = (300, 1048, 2.4)
BOTH = (310, 1150, 1.3)                       # Tiger looking up at the cage
BOTH2 = (318, 1160, 1.42)
WARM = (1.04, 0.99, 0.9)
EVE = (0.98, 0.9, 0.96)
W_AT, T_AT = (390, 1890), (620, 1895)
ALLEY = dict(puddle_on=False, wet=0.3, rays=0.3)
SHOP = dict(set=bookshop, tint=WARM)
RIV = dict(set=river, tint=(1, 1, 1))
jit = lambda amp, f=9.0: (lambda tl, d: math.sin(tl * f) * amp)


def tiger(**k):
    kw = dict(T_UP)
    kw.update(k)
    return Actor('tiger', 'sit', at=TG, scale=1.0, **kw)


Wh = lambda **k: Actor('whisker', 'sit', at=W_AT, tail_side=-1, **k)
Ti = lambda **k: Actor('tiger', 'sit', at=T_AT, **k)
TWO = lambda z0=1.8, z1=1.95: move((510, 1755, z0), (510, 1750, z1))
CW = lambda k0=1.7, k1=2.0: close('whisker', W_AT, k0, k1)
CT = lambda k0=1.7, k1=2.0: close('tiger', T_AT, k0, k1)

# ---- cold open
EP.shot('cold1', lines=['co1', 'p1'], pre=0.5, gap=0.3, post=0.5, **SHOP, music='playful', cam=move((292, 1052, 2.0), CAGE_CC),
        bird=dict(puff=ease(0.3, 1.0, 3.5, 5.0), tilt=lambda tl, d: -0.12 + 0.1 * math.sin(tl * 3.1) * (1 if tl > 5 else 0), look=(0.7, -0.2), dx=lambda tl, d: 5 * math.sin(tl * 5) * (1 if tl > 5 else 0)),
        slips=[(0.6, 'moon = rock', 418, 1150), (0.8, 'Japan: Tokyo', 416, 1200)])
EP.shot('cliffhanger', lines=['co2'], pre=0.3, post=1.0, **SHOP, music='tension', cam=move(BOTH, (318, 1160, 1.5)), actors=[tiger(smile=0.4, brows=-0.5, tilt=0.12)],
        bird=dict(puff=ease(1.0, 0.2, 3, 6), down=0.5, look=(0.5, 0.7)))
intro_slot(EP, **ALLEY)
EP.shot('title', dur=4.2, **SHOP, cam=move((118, 885, 1.55), (135, 900, 1.66)), music='intro', bird=dict(look=(0.5, 0.3)))

# ---- he knows everything
EP.shot('shop', lines=['n1'], pre=0.3, post=0.4, **SHOP, cam=move((540, 1000, 1.0), (330, 1060, 1.9), 1.2, 7.5), music='morning', sfx=[(6.4, 'squawk')],
        bird=dict(tilt=lambda tl, d: -0.18 if 5 < tl < 7 else 0.05, puff=ease(0, 0.5, 5.5, 6.5), look=(0.6, 0.1)))
EP.shot('so_much', lines=['t1', 'p2'], pre=0.3, gap=0.5, post=0.4, **SHOP, cam=move(BOTH, BOTH2), music='playful', actors=[tiger(smile=1, brows=-0.5, mood='alert', tail=0.8)],
        bird=dict(puff=ease(0.3, 1.0, 2.2, 3.2), down=lambda tl, d: 0.5 if tl < 2.6 else 0.0, tilt=lambda tl, d: 0 if tl < 2.6 else -0.2, look=(0.5, 0.6)))
EP.shot('more_than_you', lines=['t2', 'w1'], pre=0.4, gap=0.6, post=0.6, fade=True, music='calm', **ALLEY, cam=TWO(1.8, 1.95),
        actors=[Wh(look=(0.7, 0.1), eye=0.8, brows=lambda tl, d: 0.4 if 4.6 < tl < 6.6 else -0.2, smile=ease(0.3, 1.1, 5.5, 7)), Ti(look=(-0.7, 0), eye=1, brows=-0.4, smile=1.2)])
EP.shot('ask', lines=['t3'], pre=0.5, post=0.4, fade=True, **SHOP, music='playful', cam=move(BOTH, BOTH2), actors=[tiger(smile=0.8, brows=-0.3, tilt=0.12)], bird=dict(down=0.5, puff=0.3, look=(0.5, 0.7)))
EP.shot('blue', lines=['p3'], pre=0.2, post=0.7, **SHOP, cam=move(CAGE_C, (298, 1050, 2.3)), bird=dict(puff=ease(0.4, 1.0, 0, 0.6), tilt=-0.1, look=(0.7, -0.2), dx=jit(3, 6)),
        page=lambda tl, d: smooth((tl - d * 0.4) / 0.35))
EP.shot('silver', lines=['t4'], pre=0.5, post=0.8, fade=True, **RIV, music='reveal', cam=move((540, 1180, 1.22), (540, 980, 1.0), 0.3, 9), cats=[('tiger', 560, 0.95)])
EP.shot('book_says', lines=['p4', 't5'], pre=0.5, gap=0.8, post=1.0, fade=True, **SHOP, music='none', cam=move(BOTH, BOTH2), actors=[tiger(smile=0.2, brows=-0.5, tilt=0.1, tail=0.1)],
        bird=dict(puff=ease(0.4, 0, 1.0, 2.5), down=ease(0, 0.5, 2.2, 3.0), look=(0.5, 0.6), small=ease(0, 0.5, 3.4, 5)))
EP.shot('cage', lines=['n2'], pre=0.5, post=0.6, set=bookshop, tint=EVE, music='sad', sway=1.6, cam=move((260, 1045, 2.5), (290, 1070, 1.85), 0.6, 8),
        bird=dict(small=ease(0.5, 0.9, 0, 3), down=0.3, look=lambda tl, d: (-0.6, 0.2) if tl < 3.4 else ((0.7, -0.3) if tl < 5.6 else (0.2, 0.8)), tilt=lambda tl, d: 0.1 * math.sin(tl * 1.4)))
EP.shot('heard', lines=['p5'], pre=0.6, post=1.0, set=bookshop, tint=EVE, cam=move(CAGE_C, CAGE_CC), bird=dict(small=1.0, down=0.7, look=(0.2, 0.9), eye=0.6))

# ---- I can swim
EP.shot('made_sad', lines=['t6'], pre=0.4, post=0.6, fade=True, music='sad', **ALLEY, cam=CT(1.7, 2.0), actors=[Ti(look=ease_look((0, 0.9), (-0.7, 0), 1.8, 2.8), head_dx=shaky(0.6), **SAD)])
EP.shot('swim', lines=['w2', 't7'], pre=0.3, gap=0.4, post=0.4, music='calm', **ALLEY, cam=TWO(1.8, 2.0),
        actors=[Wh(look=lambda tl, d: (0.7, 0.1) if tl < 2.6 or tl > 6.4 else (0.1, -0.6), eye=0.8, brows=-0.4, smile=ease(0.3, 1.1, 5, 7)), Ti(look=(-0.7, 0), eye=1, brows=-0.7, smile=ease(-0.7, 0.5, 4, 7))])
EP.shot('scared_too', lines=['w3'], pre=0.3, post=1.0, **ALLEY, cam=CW(1.7, 2.1), actors=[Wh(look=ease_look((0.6, 0.1), (0.1, 0.7), 3, 4.4), eye=0.8, brows=-0.6, smile=ease(1.2, 0.1, 2.5, 4.5))])

# ---- the bravest words
EP.shot('back', lines=['n3', 't8'], pre=0.5, gap=0.8, post=0.5, fade=True, **SHOP, late=0.8, music='morning', cam=move((400, 1150, 1.12), BOTH2, 0.5, 5.0),
        actors=[Actor('tiger', 'walk', at=(820, 1730), to=TG, move=(0.2, 3.4), then='sit', scale=1.0, tail_up=0.7, look=(-0.5, -1.0), head_dy=-16, tilt=-0.16, smile=0.7, brows=-0.4)],
        bird=dict(small=ease(0.8, 0.5, 4, 8), down=0.5, look=(0.5, 0.7), tilt=ease(0, -0.22, 6.0, 7.0)))
EP.shot('please', lines=['p6'], pre=0.6, post=0.9, **SHOP, late=0.8, music='home', cam=move(CAGE_C, CAGE_CC), bird=dict(small=ease(0.5, 0.15, 0, 4), down=0.6, tilt=-0.22, look=(0.4, 0.8)))
EP.shot('listened', lines=['n4'], pre=0.4, post=0.8, **SHOP, late=1.0, cam=move(BOTH2, (322, 1150, 1.62)),
        actors=[tiger(smile=1, brows=-0.3, mouth=lambda tl, d: 0.5 * abs(math.sin(tl * 6.5)) * (0.5 + 0.5 * math.sin(tl * 1.9) ** 2) if tl > 3 else 0, tail=0.9)],
        bird=dict(down=0.75, tilt=ease(-0.2, -0.3), look=(0.3, 0.9), eye=ease(1.0, 0.6, 3.0, 5.0)))
FD = 0.80                                    # the little door swings on "opened"
EP.shot('door', lines=['n5'], pre=0.4, post=1.6, fade=True, set=bookshop, tint=EVE, late=1.0, sway=0, music='reveal', cam=move((300, 1060, 1.9), (300, 1055, 2.2)),
        bird=dict(small=ease(0.3, 0, 4, 7), puff=ease(0, 0.6, 5, 8), look=lambda tl, d: (0.8, 0.1), gone=lambda tl, d: 1 if tl > FD * d + 0.7 else 0, door=lambda tl, d: smooth((tl - FD * d) / 0.6)))
soften(EP, 'silver')
_build = EP.build


def _with_door():
    """The door chimes when it opens, whatever the voice's length."""
    ep = _build()
    s = next(x for x in ep.shots if x.name == 'door')
    s.sfx = [(FD * s.dur, 'sparkle')]
    return ep


EP.build = _with_door
RIV_B = dict(set=river_b, tint=(1, 1, 1))
CATS = [('whisker', 330, 0.95), ('tiger', 775, 0.95)]
EP.shot('isnt_blue', lines=['p7', 't9'], pre=1.2, gap=0.5, post=1.2, fade=True, **RIV_B, glow=0.4, music='home', cam=move((560, 1240, 1.3), (540, 1050, 1.02), 0.8, 5.5), cats=CATS,
        bird=dict(puff=ease(0, 1, 1, 2), look=(0.5, -0.6)))

# ---- I don't know
E2 = dict(tod='sunset', **ALLEY)
EP.shot('tiger_asks', lines=['t10'], pre=0.5, post=2.0, fade=True, music='calm', **E2, cam=CT(1.7, 2.1), actors=[Ti(look=EYES, eye=1, brows=-0.4, smile=0.7, tilt=ease(0, 0.12, 2.4, 3.8))])
EP.shot('good_stories', lines=['w4'], pre=0.2, post=0.7, **E2, cam=CW(1.7, 2.0), actors=[Wh(look=EYES, eye=0.85, brows=-0.3, smile=1, tilt=0.06)])
N2 = dict(tod='night', puddle_on=False, wet=0.3)
EP.shot('how_many', lines=['t11', 'w5'], pre=0.5, gap=0.9, post=0.6, fade=True, music='home', **N2, cam=TWO(1.8, 1.9), actors=[Wh(look=ease_look((0.1, -0.9), (0.7, 0.1), 2.6, 3.4), eye=0.85, brows=-0.3, smile=0.8), Ti(look=ease_look((0.1, -0.9), (-0.7, 0), 0.8, 1.4), eye=1, brows=-0.5, smile=0.6)])
EP.shot('count', lines=['t12'], pre=0.3, post=4.2, **N2, music='home', cam=move((510, 1750, 1.8), (540, 1500, 1.3), 1.5, 8),
        actors=[Wh(look=(0.1, -0.9), eye=0.85, smile=1), Ti(look=(0.1, -0.9), eye=ease(1, 0, 6, 8), smile=1.1, tilt=ease(0, -0.1, 5, 7.5))])
story_end(EP, 't12')
EP.shot('end', lines=['w6'], pre=0.8, post=3.5, **RIV_B, music='wise', cam=move((540, 1010, 1.0), (540, 1040, 1.1)), cats=CATS, glow=0.6, bird=dict(look=(0.4, -0.5)))

# the 2:59 download copy: the question, the cage, the bravest words and the little door stay
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('more_than_you', 'tiger_asks', 'good_stories', 'heard', 'so_much', 'made_sad', 'swim', 'scared_too'),
               hold={'count': 2.2, 'end': 1.8})
