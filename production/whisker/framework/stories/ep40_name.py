"""Episode 40: Who Lives Under the Tailor's Step? (was: The Name That Can Be Named) (labelling). Remade 2026-12-22 like
season 2: a missing ribbon, a wrong label, and why they once called Whisker Stinky. Voices: ElevenLabs.
Episode-specific pieces live in this file: Rani (scruffy mother cat with a torn ear and a patchy tail) and her three
kittens, Tiger's red ribbon (bow and strip), the tailor's shop front with its raised step (set 'shop'), the nook under
the step (set 'nook'), the label box (set 'box'), the night walk along the railway (set 'rail'), a low brick wall, and
the closing source card comes from Episode(quotes=...).  Walker, the drum staging and Tiger's kinked tail come from ep28."""
import math, os, importlib.util
import cairo
import whisker.art as _art
import whisker.engine as _eng
from whisker.engine import *
from whisker.remake import *
from whisker.art import draw_head, cat_walk, cat_sit, cat_curl, TIGER, WHISKER, MEGH, KAALU, MITHU
from whisker import voices as _voices

_spec = importlib.util.spec_from_file_location('ep28_forgotten', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ep28_forgotten.py'))
_e28 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_e28)     # trims clip tails, kinks Tiger's tail, registers wdrum; gives Walker and staging
Walker, WDRUM, W_ON, CAT, NOPUD, TS, T_HOME, W_FACE = _e28.Walker, _e28.WDRUM, _e28.W_ON, _e28.CAT, _e28.NOPUD, _e28.TS, _e28.T_HOME, _e28.W_FACE
whisker, tiger, babble, wave = _e28.whisker, _e28.tiger, _e28.babble, _e28.wave

# pacing: this story plus the source card has to fit under 3:00

# ------------------------------------------------------------------ Rani and her kittens
RANI = dict(body='#b48f6c', shade='#8c6a4e', light='#d2b596', white='#ecdfc8',
            eye='#86c06a', ear='#d9a39a', stripe=None, notch=False, eye_size=1.12,
            head=1.0, line=(0.21, 0.13, 0.10), thin=0.84, patches='#7b5942')
KIT1 = dict(RANI, body='#c9a37c', shade='#a07c5a', light='#e0c4a2', patches=None, thin=1.0, eye_size=1.3, head=1.2)
KIT2 = dict(MEGH, thin=1.0, eye_size=1.3, head=1.2, stripe=None, notch=False)
KIT3 = dict(MITHU, eye_size=1.35, head=1.25)
_eng.CAST['rani'] = dict(pal=RANI, voice='rani', size=0.9, sub='#ffd3dc')
_voices.VOICES['rani'] = dict(voice='af_heart', speed=0.88, pitch=0.97, formant='preserved',
                              eq='highpass=f=90,equalizer=f=5500:t=q:w=1.2:g=-3,lowpass=f=9500', gain_db=1)

_ears0 = _art._ears


def _ears_torn(ctx, P, hx, hy, hs, twitch=0.0, lw=4):
    if P is not RANI:
        return _ears0(ctx, P, hx, hy, hs, twitch, lw)
    ctx.push_group()
    _ears0(ctx, P, hx, hy, hs, twitch, lw)
    tx, ty = hx - 60 * hs, hy - 96 * hs
    V_ = [(tx - 16 * hs, ty - 14 * hs), (tx + 6 * hs, ty + 40 * hs), (tx + 30 * hs, ty - 8 * hs)]
    ctx.set_operator(cairo.OPERATOR_CLEAR)
    poly(ctx, V_ + [(tx + 10 * hs, ty - 40 * hs)])
    ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.pop_group_to_source()
    ctx.paint()
    ctx.save()
    ctx.move_to(tx - 7 * hs, ty + 8 * hs)
    ctx.line_to(V_[1][0], V_[1][1])
    ctx.line_to(tx + 20 * hs, ty + 12 * hs)
    setc(ctx, P['line'])
    ctx.set_line_width(lw)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    ctx.restore()


_art._ears = _ears_torn
_tail1 = _art._tail


def _bez(p, u):
    a, b, c, d = p[:4]
    w = [(1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3]
    return sum(w[i] * (a, b, c, d)[i][0] for i in range(4)), sum(w[i] * (a, b, c, d)[i][1] for i in range(4))


def _tail_patchy(ctx, P, pts, width, s):
    _tail1(ctx, P, pts, width, s)
    if P is RANI:
        for u, r in ((0.28, 0.42), (0.55, 0.36), (0.8, 0.4)):
            px, py = _bez(pts, u)
            ellipse(ctx, px, py, width * r, width * r * 0.8)
            setc(ctx, '#ecd3c0')
            ctx.fill()
            for k in (-1, 1):
                ctx.move_to(px + k * width * 0.5, py - width * 0.5)
                ctx.line_to(px + k * width * 0.75, py - width * 0.85)
            setc(ctx, P['line'])
            ctx.set_line_width(2.5 * s)
            ctx.stroke()


_art._tail = _tail_patchy

EP = Episode(
    id='ep40', title="Who Lives Under the Tailor's Step?",
    nugget='Oops, wrong label! Peel it off and peek.',
    source='Tao Te Ching, chapter 1', tod='morning', rain=False, seed=40, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', "[whispers] Somebody lives under the tailor's step. Can you see two eyes?"),
    ('co2', 'tiger', "[whispers] It's a thief! I just know it."),
    ('co3', 'narrator', '[whispers] So Tiger crept up close. And closer. [surprised] And something under the step went... mew.'),
    ('n1a', 'narrator', '[warmly] A new cat came to the lane on Monday.'),
    ('n1b', 'narrator', '[softly] She was thin and scruffy, with one torn ear, and a very patchy tail.'),
    ('n1c', 'narrator', "[whispers] And she slept under the tailor's step."),
    ('t1', 'tiger', "[whispers] I think she's a thief. Look at her! She even walks like a thief."),
    ('n2', 'narrator', "[worried] And on Tuesday, Tiger's best red ribbon was gone!"),
    ('t2', 'tiger', '[shouting] Thief! [proudly] I told you so!'),
    ('n3a', 'narrator', '[sad] And after that, nobody talked to the new cat.'),
    ('n3b', 'narrator', '[softly] She came to the tea stall, to say hello. And they all turned round.'),
    ('n3c', 'narrator', '[softly] She sat down on the wall. Hop. Hop. And they all got off.'),
    ('n4', 'narrator', '[whispers] And Whisker saw it all, from the blue drum.'),
    ('w1', 'whisker', "[gently] Tiger? What's her name?"),
    ('t3', 'tiger', '[surprised] Who? The thief?'),
    ('w2', 'whisker', "[amused] Hmm. That's a funny name to give a kitten."),
    ('n5', 'narrator', "[softly] Tiger opened his mouth. And he closed it again. [whispers] He didn't know."),
    ('w3a', 'whisker', '[chuckles] Do you know what they called me, when I was new here? Stinky.'),
    ('t3b', 'tiger', '[laughing] Stinky?'),
    ('w3b', 'whisker', '[amused] I fell in the fish bin. Once! [sad] And after that, nobody saw me any more. They only saw Stinky.'),
    ('n5b', 'narrator', '[whispers] And Tiger thought about a box. [softly] With somebody inside it. [sad] And a great big label on the front.'),
    ('t4', 'tiger', "[small voice] What if there's somebody nice in there?"),
    ('w4', 'whisker', "[warmly] Then she must be waiting for somebody to say hello."),
    ('n6', 'narrator', "[whispers] So Tiger crept to the tailor's step. And he peeped underneath."),
    ('n7a', 'narrator', '[gasps] Oh! [whispers] Three tiny kittens. All fast asleep.'),
    ('n7b', 'narrator', '[softly] And tucked around the smallest one, to keep it warm... was a red ribbon.'),
    ('r1', 'rani', '[softly] I found it in the gutter. My little one was so cold.'),
    ('r2', 'rani', "[worried] Oh! I'm sorry. Is it yours?"),
    ('n8', 'narrator', '[softly] Tiger looked at the ribbon. And he looked at the kitten. [whispers] And he looked at that poor torn ear.'),
    ('t5', 'tiger', "[softly] No. I think it's hers now."),
    ('t5b', 'tiger', "[shyly] I'm Tiger. What's your name?"),
    ('r3', 'rani', '[warmly] Rani. [softly] Nobody has asked me that before.'),
    ('n9b', 'narrator', '[softly] And do you know, she had walked all the way from the railway yard? Carrying her kittens. One at a time.'),
    ('t6', 'tiger', "[excited] Listen, everybody! Her name is Rani! [laughing] And I was wrong! I was so, so wrong!"),
    ('t7', 'tiger', "[softly] I called her a thief, before I even said hello. [curious] What's your name? [giggles] Ooh. That's a good one. [warmly] I'm so glad I asked."),
    ('w5', 'whisker', '[chuckles] Old Kaalu still calls me Stinky, you know. [whispers] But only on Tuesdays.'),
])

_LT = {}


def L0(shot, lid, k=0.0):
    if (shot, lid) not in _LT:
        s = next(x for x in EP.shots if x.name == shot)
        _LT[(shot, lid)] = (EP.L[lid]['at'] - s.start, EP.L[lid]['dur'])
    a, dur = _LT[(shot, lid)]
    return a + k * dur


# ------------------------------------------------------------------ props
RED, RED_D = '#d7263d', '#9c1426'


def bow(ctx, x, y, s=1.0, t=0.0):
    """Tiger's red ribbon, tied in a bow at the neck."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in (-1, 1):
        ctx.move_to(k * 6, 6)
        ctx.curve_to(k * 16, 30, k * 30, 52, k * 26, 70)
        ctx.line_to(k * 10, 62)
        ctx.curve_to(k * 12, 44, k * 4, 26, 0, 8)
        ctx.close_path()
        fill_stroke(ctx, RED_D, 3)
    for k in (-1, 1):
        ctx.move_to(0, 0)
        ctx.curve_to(k * 22, -34, k * 62, -30, k * 58, 0)
        ctx.curve_to(k * 62, 28, k * 22, 26, 0, 4)
        ctx.close_path()
        fill_stroke(ctx, RED, 3)
        ctx.move_to(k * 12, 0)
        ctx.line_to(k * 40, -4)
        setc(ctx, (0.45, 0.05, 0.1, 0.7))
        ctx.set_line_width(2.5)
        ctx.stroke()
    ellipse(ctx, 0, 2, 12, 13)
    fill_stroke(ctx, RED, 3)
    ctx.restore()


def strip(ctx, x, y, s=1.0, t=0.0, glow=0.0):
    """The ribbon as a loose strip lying on the ground, from (x, y) to the right."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    if glow > 0:
        ctx.set_source(rad_grad(110, 0, 5, 190, [(0, (1, 0.5, 0.4, 0.5 * glow)), (1, (1, 0.5, 0.4, 0))]))
        ellipse(ctx, 110, 0, 190, 70)
        ctx.fill()
    for col, w in ((LINE, 30), (RED, 22)):
        ctx.move_to(0, 0)
        ctx.curve_to(50, -16, 80, 14, 130, 2)
        ctx.curve_to(170, -8, 196, 10, 232, -6)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.set_line_cap(cairo.LINE_CAP_BUTT)
        ctx.stroke()
    ctx.move_to(4, -5)
    ctx.curve_to(52, -21, 82, 9, 130, -3)
    setc(ctx, (1, 0.6, 0.6, 0.55))
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.restore()


def lowwall(ctx, x, y, s=1.0, t=0.0, w=1500, h=260):
    """A low brick wall; (x, y) = left end of its top edge."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rectangle(0, 0, w, h)
    fill_stroke(ctx, '#a8553a', 4)
    ctx.save()
    ctx.rectangle(0, 0, w, h)
    ctx.clip()
    for r in range(0, h // 40 + 1):
        ctx.move_to(0, r * 40)
        ctx.line_to(w, r * 40)
        for c in range(-1, w // 90 + 1):
            xx = c * 90 + (45 if r % 2 else 0)
            ctx.move_to(xx, r * 40)
            ctx.line_to(xx, r * 40 + 40)
    setc(ctx, (0.35, 0.16, 0.1, 0.55))
    ctx.set_line_width(3)
    ctx.stroke()
    for c in range(0, w, 210):
        ctx.rectangle(c + 30, 44 + (c // 210 % 3) * 40, 86, 36)
        setc(ctx, (0.75, 0.42, 0.28, 0.5))
        ctx.fill()
    ctx.set_source(lin_grad(0, 0, 0, h, [(0, (0, 0, 0, 0)), (1, (0.1, 0.05, 0.08, 0.35))]))
    ctx.rectangle(0, 0, w, h)
    ctx.fill()
    ctx.restore()
    ctx.rectangle(-10, -22, w + 20, 26)
    fill_stroke(ctx, '#c9b9a6', 4)
    ctx.restore()


def kit_carried(ctx, x, y, s=1.0, t=0.0, P=None):
    """A kitten carried by the scruff: (x, y) = the mother's mouth."""
    P = P or KIT1
    sw = math.sin(t * 7) * 0.08
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(sw)
    ctx.scale(s, s)
    ctx.move_to(-6, 0)
    ctx.curve_to(-40, 10, -44, 70, -20, 92)
    ctx.curve_to(0, 104, 30, 96, 36, 70)
    ctx.curve_to(42, 40, 26, 6, 6, 0)
    ctx.close_path()
    fill_stroke(ctx, P['body'], 3.5, P['line'])
    for px in (-22, 4, 22):
        ellipse(ctx, px, 96, 9, 12)
        fill_stroke(ctx, P['white'], 2.5, P['line'])
    ctx.move_to(-30, 80)
    ctx.curve_to(-50, 100, -44, 122, -30, 128)
    setc(ctx, P['line'])
    ctx.set_line_width(13)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke_preserve()
    setc(ctx, P['body'])
    ctx.set_line_width(8)
    ctx.stroke()
    ctx.restore()
    draw_head(ctx, P, x + 30 * s, y + 34 * s, s * 0.5, 0.0, (0, 0), 0.0)


PROPS.update(bow=bow, strip=strip, lowwall=lowwall, kitc=kit_carried)

# ------------------------------------------------------------------ set: the tailor's shop front
GY = 1740           # where the wall meets the ground
DOOR = (470, 770, 1040, 1560)
SLAB = (400, 840, 1560, 1610)
GAP = (450, 790, 1610, GY)
STEP_TOP = 1578
FRONT = 1872        # where cats stand in front of the shop


def _scissors(ctx, x, y, s):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    for k in (-1, 1):
        ctx.move_to(-34, k * 12)
        ctx.line_to(44, -k * 8)
        setc(ctx, '#55606a')
        ctx.set_line_width(7)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
        ellipse(ctx, -46, k * 17, 13, 10)
        setc(ctx, RED_D)
        ctx.set_line_width(6)
        ctx.stroke()
    ctx.restore()


def shop(ctx, t, inside=0.0, eyes=0.0, lamp=0.0, kits=0.0):
    # wall
    ctx.rectangle(-500, -400, 2100, GY + 400)
    ctx.set_source(lin_grad(0, 300, 0, GY, [(0, hexc('#e2b677')), (1, hexc('#c8935a'))]))
    ctx.fill()
    rnd = random.Random(40)
    for _ in range(26):
        x, y = rnd.uniform(-300, 1400), rnd.uniform(500, GY - 80)
        ellipse(ctx, x, y, rnd.uniform(40, 130), rnd.uniform(14, 50))
        setc(ctx, (0.55, 0.36, 0.2, rnd.uniform(0.05, 0.13)))
        ctx.fill()
    for bx, by, n in ((930, 1420, 4), (60, 980, 3), (1000, 760, 3)):
        for r in range(n):
            for c in range(3 - r % 2):
                ctx.rectangle(bx + c * 74 + (r % 2) * 37, by + r * 34, 70, 30)
                fill_stroke(ctx, '#b0583c', 2.5)
    ctx.rectangle(-500, GY - 64, 2100, 64)
    ctx.set_source(lin_grad(0, GY - 64, 0, GY, [(0, hexc('#9c7450')), (1, hexc('#7e5a3c'))]))
    ctx.fill()
    # ground
    ctx.rectangle(-500, GY, 2100, 800)
    ctx.set_source(lin_grad(0, GY, 0, 2100, [(0, hexc('#97826c')), (1, hexc('#6e5d50'))]))
    ctx.fill()
    for k in range(40):
        x, y = rnd.uniform(-300, 1400), rnd.uniform(GY + 20, 2050)
        ellipse(ctx, x, y, rnd.uniform(18, 60), rnd.uniform(4, 10))
        setc(ctx, (0.35, 0.28, 0.24, 0.22))
        ctx.fill()
    # window with the sewing machine
    wx0, wy0, ww, wh = 110, 1130, 250, 300
    ctx.rectangle(wx0 - 14, wy0 - 14, ww + 28, wh + 28)
    fill_stroke(ctx, '#6b4a30', 4)
    ctx.rectangle(wx0, wy0, ww, wh)
    ctx.set_source(lin_grad(0, wy0, 0, wy0 + wh, [(0, mix(hexc('#2a2530'), hexc('#f3c46a'), lamp)), (1, mix(hexc('#1c1820'), hexc('#d9963a'), lamp))]))
    ctx.fill()
    ctx.save()
    ctx.rectangle(wx0, wy0, ww, wh)
    ctx.clip()
    mc = (0.08, 0.06, 0.08, 0.9)
    ctx.rectangle(wx0 + 30, wy0 + 240, 190, 60)
    ctx.rectangle(wx0 + 150, wy0 + 150, 34, 90)
    ctx.rectangle(wx0 + 50, wy0 + 140, 140, 40)
    ctx.rectangle(wx0 + 56, wy0 + 180, 12, 50)
    setc(ctx, mc)
    ctx.fill()
    ctx.arc(wx0 + 196, wy0 + 176, 30, 0, 2 * math.pi)
    ctx.set_line_width(9)
    ctx.stroke()
    ctx.restore()
    for k in range(1, 4):
        ctx.move_to(wx0 + k * ww / 4, wy0)
        ctx.line_to(wx0 + k * ww / 4, wy0 + wh)
    setc(ctx, '#3a2a20')
    ctx.set_line_width(7)
    ctx.stroke()
    # hanging cloth on a rod
    ctx.move_to(880, 1090)
    ctx.line_to(1110, 1090)
    setc(ctx, '#5b3d26')
    ctx.set_line_width(10)
    ctx.stroke()
    for i, col in enumerate(('#e8862e', '#2f7fb8', '#d6497a', '#e8c53a')):
        x0 = 892 + i * 54
        sw = math.sin(t * 1.3 + i) * 7
        ctx.move_to(x0, 1090)
        ctx.line_to(x0 + 44, 1090)
        ctx.curve_to(x0 + 44 + sw * 0.4, 1220, x0 + 46 + sw, 1330, x0 + 42 + sw, 1400 - i * 22)
        ctx.line_to(x0 - 2 + sw, 1400 - i * 22)
        ctx.curve_to(x0 + 2 + sw, 1330, x0 + sw * 0.4, 1220, x0, 1090)
        fill_stroke(ctx, col, 3.5)
    # sign
    ctx.rectangle(420, 880, 400, 112)
    fill_stroke(ctx, '#fbf0d6', 5)
    ctx.rectangle(432, 892, 376, 88)
    setc(ctx, RED_D)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(70)
    ctx.move_to(540, 962)
    setc(ctx, '#3a2a20')
    ctx.show_text('TAILOR')
    _scissors(ctx, 492, 936, 0.75)
    # door
    x0, x1, y0, y1 = DOOR
    ctx.rectangle(x0 - 20, y0 - 22, x1 - x0 + 40, y1 - y0 + 22)
    fill_stroke(ctx, '#5b3d26', 5)
    for k in range(2):
        dx = x0 + k * (x1 - x0) / 2
        ctx.rectangle(dx, y0, (x1 - x0) / 2, y1 - y0)
        fill_stroke(ctx, '#3f7d5a', 4)
        for py, ph in ((y0 + 30, 200), (y0 + 270, 210)):
            ctx.rectangle(dx + 22, py, (x1 - x0) / 2 - 44, ph)
            setc(ctx, '#356a4c')
            ctx.fill_preserve()
            setc(ctx, (0.1, 0.2, 0.15, 0.6))
            ctx.set_line_width(3)
            ctx.stroke()
    ellipse(ctx, (x0 + x1) / 2 + 18, (y0 + y1) / 2 + 30, 9, 9)
    fill_stroke(ctx, '#d9b24a', 3)
    # the step: side stones, the dark gap, the slab
    gx0, gx1, gy0, gy1 = GAP
    ctx.rectangle(gx0, gy0, gx1 - gx0, gy1 - gy0)
    setc(ctx, '#17100e')
    ctx.fill()
    if inside > 0.01:
        ctx.save()
        ctx.rectangle(gx0, gy0, gx1 - gx0, gy1 - gy0)
        ctx.clip()
        cat_curl(ctx, RANI, 650, gy1 - 6, 0.66, t, eye_open=eyes, look=(-0.6, 0.2))
        if kits > 0.01:
            for P, kx, ks in ((KIT1, 610, 0.2), (KIT2, 668, 0.19), (KIT3, 722, 0.16)):
                cat_curl(ctx, P, kx, gy1 - 2, ks, t + kx)
        ctx.rectangle(gx0, gy0, gx1 - gx0, gy1 - gy0)
        ctx.set_source(lin_grad(0, gy0, 0, gy1, [(0, (0.06, 0.03, 0.03, 0.85 * (1 - 0.5 * kits))), (1, (0.06, 0.03, 0.03, 0.35 * (1 - 0.6 * kits)))]))
        ctx.fill()
        ctx.restore()
    for sx in (SLAB[0], gx1):
        ctx.rectangle(sx, gy0, gx0 - SLAB[0], gy1 - gy0 + 8)
        fill_stroke(ctx, '#958b80', 4)
    poly(ctx, [(SLAB[0] + 16, SLAB[2]), (SLAB[1] - 16, SLAB[2]), (SLAB[1], STEP_TOP + 8), (SLAB[0], STEP_TOP + 8)])
    fill_stroke(ctx, '#cfc6b8', 4)
    ctx.rectangle(SLAB[0], STEP_TOP + 8, SLAB[1] - SLAB[0], SLAB[3] - STEP_TOP - 8)
    fill_stroke(ctx, '#aaa094', 4)
    ellipse(ctx, 620, GY + 14, 250, 16)
    setc(ctx, (0.1, 0.06, 0.05, 0.25))
    ctx.fill()


# ------------------------------------------------------------------ set: the nook under the step
RX, RY, RS = 600, 1370, 1.5
KITS = ((KIT1, 500, 1392, 0.44), (KIT2, 665, 1398, 0.42), (KIT3, 812, 1402, 0.34))


def nook(ctx, t, ep=None, tg=0.0, eye=0.0, look=(-0.7, 0.0), tig=0.0, glow=0.0, smile=0.0, tig_smile=0.0, tig_look=(0.8, 0.3)):
    ctx.rectangle(-500, -400, 2100, 2800)
    ctx.set_source(lin_grad(0, 700, 0, 1500, [(0, hexc('#241714')), (1, hexc('#3c2a20'))]))
    ctx.fill()
    # stone ceiling (the slab seen from below) and floor
    ctx.rectangle(-500, -400, 2100, 1260)
    ctx.set_source(lin_grad(0, 500, 0, 860, [(0, hexc('#4a433d')), (1, hexc('#2c2622'))]))
    ctx.fill()
    for k in range(7):
        ctx.move_to(-300 + k * 290, 860)
        ctx.line_to(-340 + k * 290, 300)
    setc(ctx, (0.1, 0.08, 0.07, 0.5))
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.rectangle(-500, 1330, 2100, 900)
    ctx.set_source(lin_grad(0, 1330, 0, 1800, [(0, hexc('#6b5442')), (1, hexc('#3d2e25'))]))
    ctx.fill()
    # evening light coming in from the opening on the left
    ctx.set_source(rad_grad(-60, 1250, 40, 950, [(0, (1.0, 0.78, 0.45, 0.55)), (0.5, (1.0, 0.7, 0.4, 0.16)), (1, (1, 0.7, 0.4, 0))]))
    ctx.rectangle(-500, 200, 2100, 2000)
    ctx.fill()
    # a nest of cloth scraps from the tailor
    for i, col in enumerate(('#2f7fb8', '#e8c53a', '#d6497a', '#7fa35a', '#e8862e')):
        ellipse(ctx, 420 + i * 120, 1404 + (i % 2) * 10, 130, 26)
        fill_stroke(ctx, mix(hexc(col), hexc('#5a4636'), 0.45), 3)
    cat_curl(ctx, RANI, RX, RY, RS, t, eye_open=eye, look=look, head_lift=0.55 * min(eye * 2, 1),
             mouth=ep.mouth('rani', tg) if ep else 0.0, smile=smile)
    strip(ctx, 742, 1412, 0.95, t, glow=glow)
    for P, kx, ky, ks in KITS:
        cat_curl(ctx, P, kx, ky, ks, t * 1.3 + kx)
    if tig > 0.01:
        hx = lerp(-260, 96, smooth(tig))
        ctx.rectangle(-520, 860, 470, 480)
        setc(ctx, '#1b1210')
        ctx.fill()
        draw_head(ctx, TIGER, hx, 1215, 1.25, 1.12, tig_look, ep.mouth('tiger', tg) if ep else 0.0, tilt=0.22,
                  mood='alert', brows=-0.5, smile=tig_smile)
    ctx.rectangle(-500, 200, 2100, 2000)
    ctx.set_source(rad_grad(560, 1250, 380, 1050, [(0, (0, 0, 0, 0)), (1, (0.05, 0.02, 0.03, 0.6))]))
    ctx.fill()


# ------------------------------------------------------------------ set: the label box
def boxset(ctx, t, drop=0.0, label=0.0, lid=0.0):
    ctx.rectangle(-500, -400, 2100, 2800)
    ctx.set_source(rad_grad(540, 1150, 80, 1150, [(0, hexc('#6a5a86')), (0.55, hexc('#3a3158')), (1, hexc('#1c1830'))]))
    ctx.fill()
    ellipse(ctx, 540, 1420, 400, 70)
    ctx.set_source(rad_grad(540, 1420, 20, 400, [(0, (1, 0.9, 0.7, 0.35)), (1, (1, 0.9, 0.7, 0))]))
    ctx.fill()
    if drop < 0.999:
        cat_sit(ctx, RANI, 540, 1420, 0.95, t, eye_open=1.0, look=(0.1, -0.6 * smooth(drop * 3)), fur_spiky=0.6,
                brows=-0.4 * smooth(drop * 2), tail=0.4)
    # the carton, open at the bottom, coming down over her
    bw, bh = 250, 400
    by = lerp(180, 1432, smooth(drop)) + (math.sin(min(max((drop - 0.97) / 0.03, 0), 1) * math.pi) * -10 if drop < 1 else 0)
    ctx.save()
    ctx.translate(540, by)
    if drop < 0.999:      # inside back of the box seen from below while it is in the air
        poly(ctx, [(-bw, 0), (bw, 0), (bw - 30, -46), (-bw + 30, -46)])
        fill_stroke(ctx, '#7a5a38', 4)
    ctx.rectangle(-bw, -bh, 2 * bw, bh) if drop >= 0.999 else ctx.rectangle(-bw, -bh, 2 * bw, bh - 46)
    ctx.set_source(lin_grad(-bw, 0, bw, 0, [(0, hexc('#c99b62')), (0.7, hexc('#d6aa72')), (1, hexc('#b88a54'))]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    # top flaps: open (standing up) -> closed (lid = 1)
    for k in (-1, 1):
        a = lerp(2.05, 0.0, smooth(lid))
        fx, fy = k * bw, -bh
        ex, ey = fx - k * bw * math.cos(a), fy - bw * math.sin(a) * 0.9
        poly(ctx, [(fx, fy), (ex, ey), (ex, ey - 18), (fx, fy - 18)])
        fill_stroke(ctx, '#b88a54', 4)
    poly(ctx, [(-bw, -bh), (bw, -bh), (bw - 26, -bh - 36 * smooth(lid)), (-bw + 26, -bh - 36 * smooth(lid))])
    fill_stroke(ctx, '#dbb27c', 4)
    if lid > 0.6:
        ctx.rectangle(-34, -bh - 2, 68, 120)
        setc(ctx, (0.93, 0.86, 0.66, 0.85 * smooth((lid - 0.6) / 0.4)))
        ctx.fill()
    for k in (-1, 1):
        ellipse(ctx, k * 150, -bh + 70, 26, 12)
        setc(ctx, '#4a3524')
        ctx.fill()
    if label > 0.01:
        k = smooth(label)
        sc = lerp(2.2, 1.0, k)
        ctx.save()
        ctx.translate(0, -170)
        ctx.rotate(-0.09)
        ctx.scale(sc, sc)
        ctx.rectangle(-190, -74, 380, 148)
        setc(ctx, (0.99, 0.96, 0.88, k))
        ctx.fill_preserve()
        setc(ctx, (0.6, 0.08, 0.12, k))
        ctx.set_line_width(7)
        ctx.stroke()
        ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(118)
        e = ctx.text_extents('THIEF')
        ctx.move_to(-e.x_advance / 2, 44)
        setc(ctx, (0.6, 0.08, 0.12, k))
        ctx.show_text('THIEF')
        ctx.restore()
    ctx.restore()


# ------------------------------------------------------------------ set: the walk from the railway yard
def rail(ctx, t):
    ctx.rectangle(-500, -400, 2100, 2800)
    ctx.set_source(lin_grad(0, 300, 0, 1500, [(0, hexc('#0b1230')), (0.7, hexc('#27305e')), (1, hexc('#4a4674'))]))
    ctx.fill()
    rnd = random.Random(7)
    for _ in range(70):
        x, y = rnd.uniform(-200, 1300), rnd.uniform(380, 1250)
        r = rnd.uniform(1.5, 4)
        ellipse(ctx, x, y, r, r)
        setc(ctx, (1, 1, 0.9, 0.4 + 0.4 * abs(math.sin(t * 1.5 + x))))
        ctx.fill()
    ctx.set_source(rad_grad(800, 760, 60, 330, [(0, (0.85, 0.9, 1, 0.5)), (1, (0.85, 0.9, 1, 0))]))
    ellipse(ctx, 800, 760, 330, 330)
    ctx.fill()
    ellipse(ctx, 800, 760, 86, 86)
    setc(ctx, '#f4f1e0')
    ctx.fill()
    # goods wagons and a signal, far behind, drifting past slowly
    off = (t * 26) % 520
    for k in range(-1, 5):
        x = k * 520 - off
        ctx.rectangle(x, 1310, 440, 150)
        ctx.rectangle(x + 440, 1420, 80, 12)
        for wx in (70, 370):
            ctx.arc(x + wx, 1475, 26, 0, 2 * math.pi)
        setc(ctx, '#141834')
        ctx.fill()
    ctx.rectangle(-500, 1490, 2100, 900)
    ctx.set_source(lin_grad(0, 1490, 0, 1900, [(0, hexc('#2c2f4c')), (1, hexc('#17182c'))]))
    ctx.fill()
    so = (t * 150) % 110
    for k in range(-2, 16):
        x = k * 110 - so
        poly(ctx, [(x, 1585), (x + 46, 1585), (x + 36, 1690), (x - 14, 1690)])
        setc(ctx, '#3d3348')
        ctx.fill()
    for y, w in ((1600, 9), (1672, 12)):
        ctx.move_to(-500, y)
        ctx.line_to(1600, y)
        setc(ctx, '#aab3d6')
        ctx.set_line_width(w)
        ctx.stroke()
    x, y, s = 470, 1668, 1.05
    ph = t * 7
    cat_walk(ctx, RANI, x, y, s, t, phase=ph, face=1, eye_open=0.8, tail_up=0.3, head_down=0.12)
    kit_carried(ctx, x + (112 + 30) * s, y - (178 - 0.12 * 110) * s + 42 * s + math.sin(ph * 2) * 6 * s, 0.62, t)


# ---- hook the extra sets and the source card into the engine (this process only)
_orig_draw_set = _eng.draw_set


def _draw_set(ctx, ep, s, tl, tg):
    if s.set not in ('shop', 'nook', 'box', 'rail'):
        return _orig_draw_set(ctx, ep, s, tl, tg)
    kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
    back, front = kw.pop('props_back', ()), kw.pop('props_front', ())
    kw.pop('tod', None)
    kw.pop('dim', None)
    if s.set == 'shop':
        shop(ctx, tg, **kw)
    elif s.set == 'nook':
        nook(ctx, tg, ep=ep, tg=tg, **kw)
    elif s.set == 'box':
        boxset(ctx, tg, **kw)
    else:
        rail(ctx, tg)
    draw_props(ctx, back, tl, tg, s.dur)
    for a in s.actors:
        a.draw(ctx, tl, tg, s.dur, ep)
    draw_props(ctx, front, tl, tg, s.dur)


_eng.draw_set = _draw_set

# ------------------------------------------------------------------ staging
SUN_TINT = (1.04, 0.95, 0.88)
DUSK_TINT = (0.9, 0.84, 0.95)
TSC = TS * 0.68                      # Tiger's drawn scale when sitting


def BOW(at=T_HOME):
    return ('bow', at[0], at[1] - 136 * TSC, TSC * 1.05)


def rani_sit(at, **k):
    k.setdefault('fur_spiky', 0.6)
    return Actor('rani', 'sit', at=at, scale=CAT, **k)


def kits_out(x, y, s=0.26, look=(0, 0)):
    """The three kittens sitting in a row."""
    def f(P, dx, ks):
        return lambda ctx, xx, yy, sc=1.0, t=0.0: cat_sit(ctx, P, xx, yy, sc, t + dx, eye_open=blink(t, dx * 0.01), look=look, smile=0.5)
    out = []
    for i, (P, dx, ks) in enumerate(((KIT1, 0, 1.0), (KIT2, 78, 0.95), (KIT3, 148, 0.8))):
        PROPS[f'kit{i}'] = f(P, dx, ks)
        out.append((f'kit{i}', x + dx, y, s * ks))
    return out


# 0 cold open: two eyes under the step
UNDER = dict(set='shop', tod='sunset', tint=DUSK_TINT, inside=1.0, lamp=0.8)
EP.shot('cold1', lines=['co1'], pre=0.8, post=0.5, music='tension', cam=move((620, 1560, 1.35), (640, 1660, 2.3)),
        eyes=lambda tl, d: 0.8 * smooth((tl - L0('cold1', 'co1', 0.45)) / 0.4), **UNDER)
EP.shot('cold2', lines=['co2'], pre=0.3, post=0.3, cam=close('tiger', (330, FRONT + 6), 1.9, 2.1, scale=TS), eyes=0.6, **UNDER,
        actors=[Actor('tiger', 'sit', at=(330, FRONT + 6), scale=TS, look=ease_look((0.8, 0.0), EYES, 0.6, 1.1), eye=1.1, brows=0.4, tail=0.7)])
EP.shot('cliffhanger', lines=['co3'], pre=0.3, post=1.0, cam=move((480, 1540, 1.35), (520, 1660, 1.9)), sfx=[(0.4, 'footsteps')], **UNDER,
        actors=[Walker('tiger', [(0.0, 60, FRONT), (0.6, 300, FRONT - 40), (1.0, 300, FRONT - 40)], TS, tail_up=0.4, step=0.05,
                       hd=lambda tl, d: 0.25 + 0.5 * smooth((tl / d - 0.55) / 0.12))])
intro_slot(EP, set='shop', tod='morning')

# 1 title: the tailor's shop on a Monday morning
EP.shot('title', dur=4.4, set='shop', tod='morning', cam=move((600, 960, 1.0), (600, 1000, 1.0)), music='intro')

# 2 a new cat arrives
RW = Walker('rani', [(0.0, 1320, FRONT), (0.78, 700, FRONT), (1.0, 700, FRONT)], CAT, tail_up=0.25, hd=0.25, step=0.05)
EP.shot('arrive', lines=['n1a'], pre=0.4, post=0.5, set='shop', tod='morning', music='calm',
        cam=move((790, 1565, 1.72), (735, 1565, 1.76)), sfx=[(0.6, 'footsteps'), (2.2, 'footsteps')], actors=[RW])

# 3 thin and scruffy, a torn ear, a patchy tail
RSIT = (690, FRONT)
EP.shot('scruffy', lines=['n1b'], pre=0.3, post=0.5, set='shop', tod='morning',
        cam=FnCam(lambda tl, d: (lerp(680, 760, smooth((tl - L0('scruffy', 'n1b', 0.62)) / 1.0)),
                                 lerp(1690, 1760, smooth((tl - L0('scruffy', 'n1b', 0.62)) / 1.0)), 2.35)),
        actors=[rani_sit(RSIT, look=lambda tl, d: (-0.7 if tl < 2.0 else 0.6, 0.1), brows=-0.5, tail=0.4, fur_spiky=0.8)])

# 4 she slept under the tailor's step
EP.shot('step', lines=['n1c'], pre=0.4, post=0.8, set='shop', tod='sunset', tint=DUSK_TINT, inside=1.0, lamp=0.8,
        eyes=lambda tl, d: 0.5 * (1 - smooth((tl - 1.6) / 0.8)),
        cam=move((620, 1560, 1.5), (620, 1640, 2.1)))

# 5 "She's a thief. Look at her."
MG = (770, 1890)
EP.shot('gossip', lines=['t1'], pre=0.5, post=0.5, tod='morning', music='playful', **NOPUD, rays=0.4, fade=True,
        cam=move((640, 1700, 1.7), (650, 1700, 1.85)),
        props_back=[WDRUM], props_front=[BOW()],
        actors=[whisker(), tiger(look=lambda tl, d: (0.8, -0.1) if (tl % 2.4) < 1.5 else (0.9, 0.5), brows=0.5, tail=0.8,
                                 paw_raise=lambda tl, d: 0.8 * smooth((tl - L0('gossip', 't1', 0.3)) / 0.3) * (1 - smooth((tl - L0('gossip', 't1', 0.62)) / 0.3))),
                Actor('megh', 'sit', at=MG, scale=CAT, look=lambda tl, d: (-0.7, -0.1) if tl < 2.2 else (0.8, 0.0), brows=-0.3, eye=1.0)])

# 6 Tuesday: the ribbon is gone
EP.shot('missing', lines=['n2'], pre=0.5, post=0.4, tod='morning', tint=(1.0, 0.98, 0.96), music='tension', **NOPUD, rays=0.3, fade=True,
        cam=move((T_HOME[0], 1770, 2.3), (T_HOME[0], 1775, 2.6)), sfx=[(2.2, 'whoosh')],
        props_back=[WDRUM],
        actors=[tiger(look=lambda tl, d: (0.0, 0.9) if tl < 2.2 else ((-0.8, 0.2) if tl < 3.0 else (0.8, 0.2)), mood='alert', brows=-0.7,
                      head_dy=lambda tl, d: 10 if tl < 2.2 else 0, eye=1.15, tail=0.9, fur_spiky=ease(0, 0.6, 2.0, 2.6))])

# 7 "Thief! I told you."
EP.shot('told', lines=['t2'], pre=0.3, post=0.5, tod='morning', tint=(1.0, 0.98, 0.96), **NOPUD, rays=0.3,
        cam=move((640, 1660, 1.45), (640, 1670, 1.55)), sfx=[(0.3, 'thud')],
        props_back=[WDRUM],
        actors=[whisker(eye=ease(0.0, 0.4, 1.0, 1.6), eye_open_r=0.0, look=(0.8, 0.5)),
                Actor('kaalu', 'sit', at=(930, 1880), scale=CAT, look=(-0.8, 0.0), brows=0.4),
                Actor('megh', 'sit', at=MG, scale=CAT, look=(-0.7, 0.0), brows=0.3, eye=1.0),
                Actor('mithu', 'sit', at=(660, 1915), scale=CAT * 0.9, look=(-0.5, -0.4), brows=-0.3),
                tiger((480, 1890), look=(0.8, 0.0), brows=0.8, paw_raise=0.9, tail=1.0, fur_spiky=0.5,
                      tilt=lambda tl, d: 0.03 * math.sin(tl * 17))])

# 8 nobody spoke to her
EP.shot('nobody', lines=['n3a'], pre=0.5, post=0.5, set='shop', tod='sunset', tint=DUSK_TINT, lamp=0.6, music='sad', fade=True,
        cam=move((640, 1560, 1.5), (660, 1600, 1.7)),
        actors=[rani_sit((640, STEP_TOP + 14), look=(0.2, 0.8), brows=-0.7, head_dy=12, tail=0.1, smile=-0.4)])

# 9 at the tea stall, they turned their backs
TEA_Y = 1440
turn = lambda t0: (lambda tl, d: -1 if tl < t0 else 1)
EP.shot('tea', lines=['n3b'], pre=0.3, post=0.6, tod='morning', **NOPUD, rays=0.3,
        cam=move((700, 1290, 1.75), (720, 1290, 1.9)), sfx=[(0.3, 'footsteps')],
        actors=[Actor('rani', 'walk', at=(330, TEA_Y), to=(540, TEA_Y), move=(0.2, 2.6), then='sit', look=(0.7, 0.3), brows=-0.6, fur_spiky=0.6),
                Actor('megh', 'walk', at=(730, TEA_Y - 6), face=turn(2.9), tail_up=0.6),
                Actor('kaalu', 'walk', at=(900, TEA_Y + 16), face=turn(3.3), tail_up=0.6)])

# 10 on the wall, they got off
WT = 1650
EP.shot('wall', lines=['n3c'], pre=0.3, post=0.7, tod='sunset', **NOPUD, rays=0.2,
        cam=move((560, 1560, 1.45), (540, 1570, 1.55)), sfx=[(2.3, 'thud'), (2.8, 'thud')],
        props_back=[('lowwall', -300, WT, 1.0)],
        actors=[Actor('rani', 'walk', at=(-120, WT - 20), to=(330, WT - 20), move=(0.2, 1.8), then='sit', scale=CAT, look=(0.7, 0.2), brows=-0.6, fur_spiky=0.6),
                Actor('megh', 'sit', at=(560, WT - 20), to=(700, 1905), move=(2.1, 2.5), then='walk', scale=CAT, look=(-0.8, 0.0), tail_up=0.5),
                Actor('mithu', 'sit', at=(800, WT - 20), to=(960, 1915), move=(2.6, 3.0), then='walk', scale=CAT * 0.9, look=(-0.8, 0.0), tail_up=0.5)])

# 11 Whisker watched it all
EP.shot('watch', lines=['n4'], pre=0.4, post=0.6, tod='dusk', **NOPUD, fade=True,
        cam=move((W_FACE[0] + 120, W_FACE[1] + 60, 1.7), (W_FACE[0] + 20, W_FACE[1] + 10, 2.5)),
        props_back=[WDRUM],
        actors=[whisker(eye=0.5, eye_open_r=0.0, look=lambda tl, d: (0.8, 0.1 + 0.3 * math.sin(tl * 0.7)), head_lift=0.3)])

# 12 "Tiger. What is her name?"  "Whose? The thief's?"
TWO = dict(tod='dusk', **NOPUD, props_back=[WDRUM])
EP.shot('name', lines=['w1', 't3'], pre=0.6, gap=0.5, post=0.3, music='wise', cam=move((480, 1690, 1.75), (470, 1675, 1.9)), **TWO,
        actors=[whisker(eye=0.55, look=(0.8, 0.6), head_lift=0.4),
                tiger(look=(-0.8, -0.6), brows=lambda tl, d: 0.5 * smooth((tl - L0('name', 't3', 0.4)) / 0.3), tail=0.5,
                      tilt=lambda tl, d: 0.12 * smooth((tl - L0('name', 't3', 0.0)) / 0.3))])

# 13 "That is what you call her. What does she call herself?"
EP.shot('call', lines=['w2'], pre=0.3, post=0.6, cam=move((W_FACE[0] + 40, W_FACE[1] + 30, 2.3), (W_FACE[0], W_FACE[1], 2.7)), **TWO,
        actors=[whisker(eye=0.6, look=(0.8, 0.5), smile=0.3, head_lift=0.5), tiger(look=(-0.8, -0.6))])

# 14 Tiger didn't know. Nobody had asked.
EP.shot('asked', lines=['n5'], pre=0.3, post=0.5, cam=move((T_HOME[0], 1790, 2.5), (T_HOME[0], 1780, 2.8)), **TWO,
        actors=[tiger(look=lambda tl, d: (-0.8, -0.6) if tl < 0.8 else ((0.6, 0.2) if tl < 2.0 else (0.0, 0.8)), brows=-0.6, tail=0.2,
                      head_dy=lambda tl, d: 10 * smooth((tl - 2.0) / 0.5), tilt=-0.08)])

# 15 what they called Whisker
EP.shot('stinky', lines=['w3a', 't3b'], pre=0.3, gap=0.3, post=0.3, music='playful', cam=move((470, 1680, 1.8), (465, 1670, 1.95)), **TWO,
        actors=[whisker(eye=0.6, look=(0.8, 0.6), head_lift=0.5, smile=0.6),
                tiger(look=(-0.8, -0.6), brows=lambda tl, d: -0.5 if tl > L0('stinky', 't3b') - 0.3 else 0.0, smile=lambda tl, d: 1.4 * smooth((tl - L0('stinky', 't3b') + 0.3) / 0.3), tail=0.6)])
EP.shot('fishbin', lines=['w3b'], pre=0.2, post=0.6, cam=move((W_FACE[0] + 40, W_FACE[1] + 30, 2.2), (W_FACE[0], W_FACE[1], 2.6)), **TWO,
        actors=[whisker(eye=lambda tl, d: 0.6 - 0.15 * smooth((tl - 3) / 1), look=ease_look((0.8, 0.5), (0.1, 0.7), 2.6, 3.6), brows=ease(0, -0.8, 2.6, 3.6), head_lift=0.5)])

# 16 the box and its label
EP.shot('box', lines=['n5b'], pre=0.4, post=1.2, set='box', tod='dusk', tint=(1, 1, 1), music='sad', fade=True,
        cam=move((540, 1130, 1.0), (540, 1150, 1.12)),
        drop=lambda tl, d: smooth((tl - L0('box', 'n5b', 0.12)) / (L0('box', 'n5b', 0.55) - L0('box', 'n5b', 0.12))) ** 1.5,
        lid=lambda tl, d: smooth((tl - L0('box', 'n5b', 0.57)) / 0.7),
        label=lambda tl, d: (tl - L0('box', 'n5b', 0.8)) / 0.25)

# 17 somebody nice in there
EP.shot('but', lines=['t4', 'w4'], pre=0.4, gap=0.5, post=0.6, fade=True, cam=move((480, 1690, 1.75), (465, 1670, 2.0)), **TWO,
        actors=[whisker(eye=0.6, look=(0.8, 0.6), head_lift=0.5, smile=0.6),
                tiger(look=ease_look((0.1, 0.8), (-0.8, -0.6), 1.6, 2.4), eye=1.05, brows=-0.8, smile=-0.4, tail=0.2)])

# 18 grumbling, Tiger goes to the tailor's step and peers underneath
TP = Walker('tiger', [(0.0, -160, FRONT), (0.5, 300, FRONT - 40), (1.0, 300, FRONT - 40)], TS, tail_up=0.5, step=0.07,
            hd=lambda tl, d: 0.25 + 0.55 * smooth((tl / d - 0.55) / 0.15))
EP.shot('peer', lines=['n6'], pre=0.3, post=0.9, set='shop', tod='sunset', tint=SUN_TINT, inside=1.0, lamp=0.4, music='discovery', fade=True,
        kits=lambda tl, d: 0.5 * smooth((tl / d - 0.75) / 0.2),
        cam=move((480, 1500, 1.25), (520, 1660, 1.9)), sfx=[(0.4, 'footsteps'), (1.8, 'footsteps')], actors=[TP])

# 19 curled around three tiny kittens
EP.shot('nook', lines=['n7a'], pre=0.6, post=0.5, set='nook', tod='sunset', tint=(1.02, 0.97, 0.92), tig=ease(0, 1, 0.0, 0.9),
        cam=move((540, 1180, 1.0), (640, 1250, 1.35)))

# 20 the ribbon under the smallest one
EP.shot('ribbon', lines=['n7b'], pre=0.3, post=0.8, set='nook', tod='sunset', tint=(1.02, 0.97, 0.92), tig=0.0,
        glow=lambda tl, d: smooth((tl - L0('ribbon', 'n7b', 0.7)) / 0.8), sfx=[(4.6, 'bell')],
        cam=move((700, 1300, 1.7), (830, 1370, 2.7)))

# 21 "It was in the gutter. The little one was cold. I'm sorry. Is it yours?"
EP.shot('sorry', lines=['r1', 'r2'], pre=0.5, gap=0.5, post=0.6, set='nook', tod='sunset', tint=(1.02, 0.97, 0.92), tig=0.0,
        eye=ease(0.0, 0.85, 0.0, 0.5), look=lambda tl, d: (-0.8, 0.0) if tl < L0('sorry', 'r1', 0.5) or tl > L0('sorry', 'r2', 0.0) else (0.8, 0.6),
        glow=0.5, cam=move((520, 1230, 1.5), (500, 1220, 1.7)))

# 22 the ribbon, and the kitten, and the torn ear
def _three(tl, d):
    a, b = L0('looked', 'n8', 0.36), L0('looked', 'n8', 0.66)
    if tl < a:
        return (850, 1400, 2.6)
    if tl < b:
        return (812, 1360, 3.0)
    return (430, 1130, 2.5 + 0.1 * (tl - b))


EP.shot('looked', lines=['n8'], pre=0.3, post=0.8, set='nook', tod='sunset', tint=(1.02, 0.97, 0.92), tig=0.0, eye=0.8, look=(-0.8, 0.1),
        glow=0.6, cam=FnCam(_three))

# 23 "What's your name?"
EP.shot('hers', lines=['t5', 't5b', 'r3'], pre=0.6, gap=0.6, post=0.9, set='nook', tod='sunset', tint=(1.02, 0.97, 0.92), tig=1.0, music='home',
        eye=0.85, look=(-0.8, 0.0), smile=lambda tl, d: smooth((tl - L0('hers', 't5b', 0.8)) / 0.6), glow=0.5,
        tig_smile=lambda tl, d: smooth((tl - L0('hers', 't5', 0.25)) / 0.6),
        tig_look=lambda tl, d: (0.8, 0.6) if tl < L0('hers', 't5', 0.0) else (0.8, 0.2),
        cam=move((400, 1200, 1.25), (400, 1200, 1.4)))

# 25 all the way from the railway yard
EP.shot('walk', lines=['n9b'], pre=0.3, post=0.6, set='rail', tod='night', tint=(0.86, 0.9, 1.06),
        cam=move((560, 1300, 1.12), (600, 1330, 1.3)), sfx=[(0.3, 'footsteps'), (2.6, 'footsteps'), (5.0, 'footsteps')])

# 26 Tiger told everyone that, too
EP.shot('everyone', lines=['t6'], pre=0.4, post=0.6, tod='sunset', music='playful', **NOPUD, rays=0.35, fade=True,
        cam=move((640, 1660, 1.45), (640, 1670, 1.55)),
        props_back=[WDRUM],
        actors=[whisker(eye=0.45, eye_open_r=0.0, look=(0.8, 0.6), smile=0.9),
                Actor('kaalu', 'sit', at=(930, 1880), scale=CAT, look=(-0.8, 0.0), smile=0.5),
                Actor('megh', 'sit', at=MG, scale=CAT, look=(-0.7, 0.0), smile=0.6, eye=1.0),
                Actor('mithu', 'sit', at=(660, 1915), scale=CAT * 0.9, look=(-0.5, -0.4), smile=0.7),
                tiger((480, 1890), look=(0.8, 0.0), paw_raise=wave, smile=0.9, brows=-0.3, tail=0.8,
                      tilt=lambda tl, d: 0.08 * math.sin(tl * 3.1))])

# 27 the lesson card: everyone at the tailor's step
FAMILY = dict(set='shop', tod='sunset', tint=SUN_TINT, lamp=0.7)


def family():
    return dict(props_front=kits_out(700, FRONT + 30, 0.27, look=(0, -0.3)),
                actors=[Actor('megh', 'sit', at=(250, FRONT + 10), scale=CAT, look=(0.7, 0.0), smile=0.6, eye=1.0),
                        Actor('kaalu', 'sit', at=(940, FRONT + 6), scale=CAT, look=(-0.7, 0.0), smile=0.5),
                        Actor('tiger', 'sit', at=(400, FRONT + 6), scale=TS, look=(0.7, 0.1), smile=0.9, tail=0.6),
                        rani_sit((600, FRONT - 6), look=(0.3, 0.5), smile=0.8, fur_spiky=0.3, tail=0.5, eye=0.7)])


EP.shot('ask_name', lines=['t7'], pre=0.5, post=4.2, music='home', fade=True, cam=move((450, 1700, 1.75), (500, 1650, 1.4)), **FAMILY,
        props_front=kits_out(700, FRONT + 30, 0.27, look=(0, -0.3)),
        actors=[Actor('tiger', 'sit', at=(400, FRONT + 6), scale=TS, look=ease_look((0.3, 0.6), EYES, 1.0, 1.8), brows=-0.3, smile=0.9, tail=0.7),
                rani_sit((600, FRONT - 6), look=(-0.4, 0.2), smile=0.8, fur_spiky=0.3, tail=0.5, eye=0.8)])
story_end(EP, 't7')
EP.shot('end', lines=['w5'], pre=1.0, post=3.5, music='wise', cam=cuts((0, (588, 1545, 1.23), (588, 1552, 1.26)), by_hand=True), **FAMILY, **family())

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('wall', 'everyone', 'arrive'), hold={'ask_name': 2.2, 'end': 1.8})
