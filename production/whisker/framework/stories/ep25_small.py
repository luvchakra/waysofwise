"""Episode 25: Uh-Oh! Tiger Is in Charge (was: Deal with the Big While It Is Small) (responsibilities). Remade 2026-12-22 like
season 2: Tiger tells Whisker how frightened he was, Whisker tells about his own little toothache, and Tiger finds his own
answer. Voices: ElevenLabs (tts='eleven').
Everything specific to this episode lives in this file, so shared framework code is untouched:
Tiger's kinked tail, the tear in the blue tarp (paw-sized to ripped across, then mended), the drain with a loose grate,
a plank, Whisker's vet basket, Amma's tipped fish basket, a cartoon scuffle cloud, crown, Zzz, lens rain with lightning,
and the sounds thunder, rip, yowl, squeak, growl, clang.
It borrows the tarp corner set from ep17_storm.py and Amma + her cart from ep13_rules.py (both must sit beside it)."""
import math, random, os, importlib.util
import numpy as np
import cairo
import whisker.engine as E
import whisker.score as SC
import whisker.art as ART
from whisker.engine import *
from whisker import voices
from whisker.art import draw_head, TIGER, WHISKER, setc, poly, ellipse, fill_stroke, lin_grad, mix, LINE
from whisker.sets import PROPS, TOD
from whisker.remake import *
from whisker.remake import tear as cheek


def _load(fn):
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), fn)
    spec = importlib.util.spec_from_file_location(fn[:-3], p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


E13 = _load('ep13_rules.py')      # amma, fishcart, pomfret
E17 = _load('ep17_storm.py')      # stall17, tarp17, card17, clutter17, gloom17, rings17, skies 'grey' / 'rainnight'

EP = Episode(
    id='ep25', title='Uh-Oh! Tiger Is in Charge',
    nugget='“Later” is a sneaky little monster.',
    source='Tao Te Ching, chapter 63', tod='morning', rain=False, seed=25, rules=True, tts='eleven')

GINGER = dict(body='#b85a26', shade='#8a3e18', light='#de8a4c', white='#efd6b0',
              eye='#ffe84a', ear='#d39484', stripe='#7a3210', notch=True, eye_size=0.95,
              head=0.94, line=(0.2, 0.09, 0.04), thin=0.76)
E.CAST['ginger'] = dict(pal=GINGER, voice='bruno', size=0.92, sub='#ffc9a0')

LINES = [
    ('co1', 'narrator', '[playfully] Psst! Have you ever been in charge? Of a whole alley? [whispers] With nobody bigger to help you?'),
    ('co2', 'tiger', "[proudly] I'm in charge today! [giggles] What could go wrong?"),
    ('co3', 'narrator', '[whispers] A little rip. A little wobble. A little growl. And one little cat who said... later.'),
    ('n1', 'narrator', '[warmly] One morning, Whisker had to go to the animal doctor. For a whole day. [amused] In a basket.'),
    ('w1', 'whisker', "[grumpy] This is very undignified. [gently] Tiger, will you look after everybody while I'm gone?"),
    ('t1', 'tiger', "[excited] Me? I'll be in charge!"),
    ('w2', 'whisker', "[warmly] I know you'll do your best."),
    ('n2a', 'narrator', '[amused] Being in charge was wonderful! For about an hour.'),
    ('n2b', 'narrator', '[curious] Then Tiger saw a tear in the old blue tarp. A tiny one. No bigger than a paw.'),
    ('t2', 'tiger', "[cheerfully] Oh, that's teeny. I'll do it later."),
    ('n3', 'narrator', '[softly] Then little Mithu went to play by the drain. And the grate went wobble, wobble.'),
    ('t3', 'tiger', "[lazily] She'll be fine. I'll look later."),
    ('n4', 'narrator', '[whispers] And by the fish cart, Kaalu and a ginger stranger were growling at each other.'),
    ('t4', 'tiger', "[yawns] I'll sort them out. Right after my nap."),
    ('n5', 'narrator', "[quietly] But do you know something about little troubles? [whispers] They don't take naps."),
    ('n6', 'narrator', '[urgently] That night the rain came pouring down. And the teeny tear went rip! All the way across.'),
    ('m1', 'mithu', "[scared] Tiger! Tiger, help! I can't hold on!"),
    ('n7', 'narrator', '[worried] The grate had tipped over, and Mithu was hanging on by her paws.'),
    ('n8', 'narrator', "[worried] And by the cart, the growl was a great big fight now. All of Amma's fish lay in the mud."),
    ('t5', 'tiger', '[voice breaking] Oh no. I saw them. I saw all of them, when they were little.'),
    ('t5b', 'tiger', '[crying] I want to hide. [softly] Do you ever want to hide?'),
    ('n9', 'narrator', '[softly] Tiger shut his eyes. He took one big, wobbly breath.'),
    ('t5c', 'tiger', '[determined] Mithu first.'),
    ('n10', 'narrator', '[excited] And Tiger ran! He held on tight, and he pulled, and he pulled... [relieved] and out she came.'),
    ('t6', 'tiger', "[shouting] Stop! Both of you! [softly] Please. I need help. I can't do this all by myself."),
    ('n12', 'narrator', '[amazed] And do you know what? They stopped. And they helped.'),
    ('n13', 'narrator', '[softly] Everybody was wet that night. But everybody was safe.'),
    ('n14', 'narrator', '[warmly] In the morning, Whisker came home. He smelled of medicine.'),
    ('t7', 'tiger', "[sad] Don't be nice to me, Whisker. I said later to everything. And then everything got big."),
    ('w3', 'whisker', '[gently] Oh, little one. Were you frightened?'),
    ('t8', 'tiger', '[crying] So frightened. Mithu was only holding on with her paws. [voice breaking] And it was because of me.'),
    ('w4', 'whisker', "[softly] That's a lot to carry, all alone in the rain. [warmly] Shall I tell you a secret?"),
    ('w4b', 'whisker', '[embarrassed] I had a sore tooth. Just a teeny one. And I said later, too. For three whole weeks.'),
    ('t9', 'tiger', "[surprised] Is that why you went to the doctor?"),
    ('w5', 'whisker', "[chuckles] That's why I went in a basket."),
    ('t10', 'tiger', '[giggles] Whisker!'),
    ('w6', 'whisker', '[warmly] You were so scared, and you ran to Mithu anyway. [softly] I wish I had seen it. I am so proud of you.'),
    ('n15', 'narrator', '[warmly] That afternoon, Tiger and Megh patched up the old blue tarp.'),
    ('t11', 'tiger', "[gasps] Look! There's one more teeny hole. [excited] I'm doing it now! Right now!"),
    ('w8', 'whisker', '[warmly] Is something small wobbling near you, little one? [softly] Give it a little help today. And if it got big already, come and tell somebody. We can mend it together.'),
]
EP.lines(LINES)
_TX = {i: (spk, txt) for i, spk, txt in LINES}


def D(i):
    spk, txt = _TX[i]
    return voices.synth(txt, CAST[spk]['voice'])[1]


def starts(ids, pre, gap):
    """Local start time of each line in a shot (same sums as Episode.build)."""
    t, out = pre + EXTRA_PRE, {}
    for i in ids:
        out[i] = t
        t += D(i) + gap + EXTRA_GAP
    return out


def seg(tl, a, b):
    return smooth((tl - a) / max(b - a, 1e-6))


# ================================================================ Tiger's kinked tail (since story 15)
_tail0 = ART._tail


def _split(p, u):
    l = lambda a, b: (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)
    a, b, c = l(p[0], p[1]), l(p[1], p[2]), l(p[2], p[3])
    d, e = l(a, b), l(b, c)
    f = l(d, e)
    return (p[0], a, d, f), (f, e, c, p[3])


def _tail_kink(ctx, P, pts, width, s):
    if P is not TIGER:
        return _tail0(ctx, P, pts, width, s)
    last = pts[-4:]
    L, R = _split(last, 0.55)
    px, py = R[0]
    ang = -1.3
    ca, sa = math.cos(ang), math.sin(ang)
    R2 = [(px + (x - px) * ca - (y - py) * sa, py + (x - px) * sa + (y - py) * ca) for x, y in R]

    def path():
        ctx.move_to(*pts[0])
        if len(pts) > 4:
            ctx.curve_to(*pts[1], *pts[2], *pts[3])
        ctx.curve_to(*L[1], *L[2], *L[3])
        ctx.curve_to(*R2[1], *R2[2], *R2[3])
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for col, w in ((P['line'], width + 8 * s), (P['body'], width)):
        path()
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    ctx.set_dash([10 * s, 18 * s])
    path()
    setc(ctx, P['stripe'])
    ctx.set_line_width(width * 0.9)
    ctx.stroke()
    ctx.set_dash([])


ART._tail = _tail_kink

# ================================================================ layout
DRUM = (300, 1800, 1.1)
LID = DRUM[1] - 210 * DRUM[2]          # 1569
T_LID, TLS = (300, LID + 7), 0.82      # Tiger on the drum
T_G = (505, 1812)                      # on the ground beside the drum
RIP = (300, 1308)                      # the tear, on the tarp above the drum
RIP_TOP, RIP_BOT = 1259, 1366
DRAIN = (850, 1800)
DRX, DRY = 105, 34
RIM = DRAIN[1] + DRY - 2               # near rim of the hole
CART, CS = (660, 1775), 0.8
OPEN = dict(shut=0.0, who=1, stove=1, steam=1, glasses=1, jug=1)


# ================================================================ props
def tear(ctx, x, y, s=1.0, t=0.0, rip=0.0, pour=0.0, mend=0.0):
    """The tear in the tarp. rip 0 = paw-sized slit, 1 = ripped right across. pour = water coming through. mend = patched."""
    top, bot = lerp(y - 9, RIP_TOP, rip), lerp(y + 9, RIP_BOT + 6, rip)
    hw = lerp(10, 30, rip)
    rnd = random.Random(5)
    n = 12
    Ls, Rs = [], []
    for k in range(n + 1):
        u = k / n
        prof = lerp(math.sin(math.pi * u) ** 0.6, 0.25 + 0.75 * u ** 0.7, rip)
        if k == 0:
            prof = 0.0
        flut = math.sin(t * 5 + k) * 3 * rip
        yy = lerp(top, bot, u)
        Ls.append((x - hw * prof - rnd.uniform(0, 5) * (0.4 + rip) + flut - 10 * u * rip, yy))
        Rs.append((x + hw * prof + rnd.uniform(0, 5) * (0.4 + rip) + flut * 0.6 + 14 * u * rip, yy))
    if mend > 0.5:
        poly(ctx, [(x - 52, RIP_TOP + 8), (x + 40, RIP_TOP + 4), (x + 62, RIP_BOT - 6), (x - 44, RIP_BOT)])
        ctx.set_source(lin_grad(0, RIP_TOP, 0, RIP_BOT, [(0, '#7fd08a'), (1, '#3f9a58')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.set_dash([9, 8])
        poly(ctx, [(x - 43, RIP_TOP + 17), (x + 32, RIP_TOP + 14), (x + 51, RIP_BOT - 14), (x - 36, RIP_BOT - 9)])
        setc(ctx, '#fff6dc')
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.set_dash([])
        setc(ctx, (1, 1, 1, 0.25))
        ctx.set_line_width(7)
        ctx.move_to(x - 28, RIP_TOP + 26)
        ctx.line_to(x - 22, RIP_BOT - 22)
        ctx.stroke()
        return
    poly(ctx, Ls + Rs[::-1])
    setc(ctx, '#0d1626', 0.93)
    ctx.fill()
    for pts, col in ((Ls, '#8fc4ee'), (Rs, '#17406e')):      # frayed edges
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        setc(ctx, col)
        ctx.set_line_width(3)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.stroke()
    if rip > 0.6:                                              # hanging flap
        fl = math.sin(t * 4.2) * 10
        poly(ctx, [Ls[-1], (Ls[-1][0] - 36, Ls[-1][1] - 4), (Ls[-1][0] - 22 + fl, Ls[-1][1] + 44), (Ls[-1][0] + 4 + fl, Ls[-1][1] + 30)])
        fill_stroke(ctx, '#2c68a6', 3)
    if pour > 0.02:
        rnd = random.Random(9)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(int(26 * pour)):
            xx = x + rnd.uniform(-22, 26)
            per = rnd.uniform(0.35, 0.6)
            f = ((t + rnd.uniform(0, 2)) % per) / per
            y0 = RIP_BOT - 30 + f * (LID - RIP_BOT + 40)
            setc(ctx, (0.84, 0.93, 1, 0.75))
            ctx.set_line_width(rnd.uniform(3, 6))
            ctx.move_to(xx, y0)
            ctx.line_to(xx + rnd.uniform(-2, 2), min(y0 + rnd.uniform(34, 70), LID + 6))
            ctx.stroke()
        for k in range(7):                                     # splash on the drum lid
            f = ((t * 2.3 + k * 0.37) % 1.0)
            a = k * 0.9 + 0.4
            setc(ctx, (0.9, 0.96, 1, 0.8 * (1 - f) * pour))
            ellipse(ctx, x + math.cos(a) * (20 + 90 * f), LID + 2 - math.sin(a * 1.7) ** 2 * 60 * f * (1 - f) * 4, 7 * (1 - f) + 2, 5 * (1 - f) + 2)
            ctx.fill()


def drain(ctx, x, y, s=1.0, t=0.0, open=0.0, wob=0.0):
    """Street drain. open 0 = loose grate sitting crooked on it, 1 = grate flipped aside."""
    ellipse(ctx, x, y, DRX + 16, DRY + 9)                      # stone rim
    fill_stroke(ctx, '#8d7b6c', 3.5)
    ellipse(ctx, x, y, DRX, DRY)
    ctx.set_source(lin_grad(0, y - DRY, 0, y + DRY, [(0, '#07080c'), (1, '#1c2230')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    for k in range(3):                                         # a glint of water far below
        setc(ctx, (0.6, 0.75, 0.95, 0.25 + 0.15 * math.sin(t * 2 + k)))
        ellipse(ctx, x - 40 + k * 38, y + 12 + 4 * math.sin(t * 1.6 + k), 16, 3)
        ctx.fill()
    ctx.save()
    ctx.translate(x + open * 150, y - open * 46 + (1 - open) * 2)
    ctx.rotate(0.07 + open * 0.42 + wob)
    ctx.scale(1, 1 - 0.25 * open)
    ellipse(ctx, 0, 0, DRX + 3, DRY + 2)
    path = ctx.copy_path()
    setc(ctx, (0.1, 0.1, 0.12, 0.35))
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    for k in range(-4, 5):
        ctx.rectangle(k * 24 - 6, -DRY - 4, 12, 2 * DRY + 8)
        ctx.set_source(lin_grad(k * 24 - 6, 0, k * 24 + 6, 0, [(0, '#3a3c44'), (0.5, '#7a7d88'), (1, '#2a2c33')]))
        ctx.fill()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, '#4b4e58')
    ctx.set_line_width(9)
    ctx.stroke()
    ctx.append_path(path)
    setc(ctx, LINE)
    ctx.set_line_width(2.5)
    ctx.stroke()
    ctx.restore()


def rim_paws(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Mithu's two paws hooked over the near rim of the drain."""
    if a < 0.5:
        return
    for dx in (-36, 36):
        ellipse(ctx, x + dx + math.sin(t * 31 + dx) * 1.2, y, 15, 11)
        fill_stroke(ctx, '#ffffff', 3, line=(0.28, 0.2, 0.18))
        for j in (-5, 5):
            ctx.move_to(x + dx + j, y + 2)
            ctx.line_to(x + dx + j, y + 9)
            setc(ctx, (0.28, 0.2, 0.18))
            ctx.set_line_width(2)
            ctx.stroke()


def plank(ctx, x, y, s=1.0, t=0.0, rot=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    setc(ctx, (0, 0, 0, 0.3))
    ctx.rectangle(-168, -18, 340, 50)
    ctx.fill()
    ctx.rectangle(-170, -28, 340, 50)
    ctx.set_source(lin_grad(0, -28, 0, 22, [(0, '#c99a64'), (1, '#96693c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    rnd = random.Random(3)
    for k in range(6):
        yy = -22 + k * 8
        ctx.move_to(-160, yy + rnd.uniform(-2, 2))
        ctx.curve_to(-60, yy + rnd.uniform(-5, 5), 60, yy + rnd.uniform(-5, 5), 160, yy + rnd.uniform(-2, 2))
        setc(ctx, (0.35, 0.2, 0.08, 0.35))
        ctx.set_line_width(1.6)
        ctx.stroke()
    for kx in (-150, 150):
        ellipse(ctx, kx, -3, 4, 4)
        setc(ctx, '#4a3320')
        ctx.fill()
    ctx.restore()


def _weave(ctx, x0, y0, x1, y1, rows, col='#8a5f2c'):
    for r in range(1, rows):
        yy = lerp(y0, y1, r / rows)
        ctx.move_to(x0, yy)
        ctx.line_to(x1, yy)
    setc(ctx, col, 0.7)
    ctx.set_line_width(2.5)
    ctx.stroke()
    for k in range(int((x1 - x0) / 16)):
        xx = x0 + 8 + k * 16
        ctx.move_to(xx, y0)
        ctx.line_to(xx, y1)
    setc(ctx, col, 0.35)
    ctx.set_line_width(2)
    ctx.stroke()


def carrier(ctx, x, y, s=1.0, t=0.0, look=(-0.6, 0.2), eye=0.5, brows=0.6, hand=0.0, smile=0.0):
    """Wicker vet basket with Whisker's unimpressed head sticking out. hand 0..1 brings the grandson's hand to the handle."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    setc(ctx, (0, 0, 0, 0.28))
    ellipse(ctx, 0, 4, 135, 20)
    ctx.fill()
    # handle (behind the head)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for col, w in ((LINE, 20), ('#9a6a34', 13)):
        ctx.move_to(-92, -150)
        ctx.curve_to(-92, -400, 92, -400, 92, -150)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    # inside of the basket
    ellipse(ctx, 0, -156, 112, 24)
    fill_stroke(ctx, '#4a3118', 3.5)
    ctx.restore()
    draw_head(ctx, WHISKER, x, y - 205 * s, s * 0.74, eye_open=eye * blink(t, 1.1), look=look, mouth=EP.mouth('whisker', t),
              brows=brows, smile=smile, tilt=0.02 * math.sin(t * 1.3))
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    poly(ctx, [(-116, -152), (116, -152), (98, 0), (-98, 0)])
    ctx.set_source(lin_grad(-116, 0, 116, 0, [(0, '#a8763a'), (0.4, '#d9a860'), (1, '#8f6230')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.save()
    poly(ctx, [(-116, -152), (116, -152), (98, 0), (-98, 0)])
    ctx.clip()
    _weave(ctx, -120, -152, 120, 0, 8)
    ctx.restore()
    ctx.rectangle(-122, -166, 244, 22)
    fill_stroke(ctx, '#c08a44', 3.5)
    ctx.restore()
    if hand > 0.01:
        E17._hand(ctx, x + 4 * s, y - (334 + (1 - hand) * 700) * s, s * 0.9)


def fbasket(ctx, x, y, s=1.0, t=0.0, tip=0.0, fish=0.0):
    """Amma's round fish basket. tip 1 = on its side in the mud. fish = fish back inside (0..1)."""
    if tip > 0.5:
        setc(ctx, (0.25, 0.17, 0.1, 0.55))
        ellipse(ctx, x - 40 * s, y + 8 * s, 190 * s, 26 * s)
        ctx.fill()
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(-1.2 * tip)
    if tip > 0.5:
        ctx.translate(0, 40)
    ellipse(ctx, 0, -72, 108, 22)
    fill_stroke(ctx, '#4a3118', 3.5)
    for k in range(int(fish * 4.99)):
        E13.pomfret(ctx, -55 + k * 36, -82 - (k % 2) * 6, 0.42, rot=-0.3 + k * 0.25)
    ctx.move_to(-108, -72)
    ctx.curve_to(-100, 6, 100, 6, 108, -72)
    ctx.curve_to(60, -48, -60, -48, -108, -72)
    ctx.close_path()
    p = ctx.copy_path()
    ctx.set_source(lin_grad(-108, 0, 108, 0, [(0, '#a8763a'), (0.4, '#dcae66'), (1, '#8f6230')]))
    ctx.fill()
    ctx.save()
    ctx.append_path(p)
    ctx.clip()
    _weave(ctx, -110, -76, 110, 0, 6)
    ctx.restore()
    ctx.append_path(p)
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.restore()


def scuffle(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Cartoon fight cloud with bits of black and ginger cat flying out of it."""
    if a <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y - 95 * s)
    ctx.scale(s * (0.6 + 0.4 * a), s * (0.6 + 0.4 * a))
    for k, (col, ln) in enumerate((('#26242b', (0.05, 0.05, 0.07)), ('#b85a26', (0.2, 0.09, 0.04)), ('#26242b', (0.05, 0.05, 0.07)),
                                  ('#b85a26', (0.2, 0.09, 0.04)))):
        an = t * (5.5 if k % 2 else -4.6) + k * 1.7                 # limbs and tails whirling out
        r0, r1 = 70, 150 + 26 * math.sin(t * 9 + k)
        ctx.move_to(math.cos(an) * r0, math.sin(an) * r0 * 0.8)
        ctx.curve_to(math.cos(an + 0.5) * r1 * 0.8, math.sin(an + 0.5) * r1 * 0.7, math.cos(an + 0.2) * r1, math.sin(an + 0.2) * r1 * 0.8,
                     math.cos(an - 0.2) * r1 * 1.05, math.sin(an - 0.2) * r1 * 0.85)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for c, w in ((ln, 30), (col, 22)):
            setc(ctx, c, a)
            ctx.set_line_width(w)
            ctx.stroke_preserve()
        ctx.new_path()
    rnd = random.Random(12)
    for k in range(13):
        an = k * 0.483 * math.pi + math.sin(t * 6 + k) * 0.3
        r = rnd.uniform(30, 86) + 10 * math.sin(t * 11 + k * 2)
        ellipse(ctx, math.cos(an) * r, math.sin(an) * r * 0.75, rnd.uniform(46, 66), rnd.uniform(40, 56))
        setc(ctx, mix('#e6dccb', '#b9ad9c', rnd.random()), 0.96 * a)
        ctx.fill_preserve()
        setc(ctx, (0.3, 0.25, 0.22, 0.5 * a))
        ctx.set_line_width(3)
        ctx.stroke()
    for k in range(5):                                             # stars and whacks
        an = t * 3.1 + k * 1.257
        sx, sy = math.cos(an) * 150, math.sin(an) * 105 - 20
        setc(ctx, '#ffe27a', a)
        for j in range(4):
            aa = j * math.pi / 4 + t * 2
            ctx.move_to(sx - math.cos(aa) * 17, sy - math.sin(aa) * 17)
            ctx.line_to(sx + math.cos(aa) * 17, sy + math.sin(aa) * 17)
        ctx.set_line_width(4.5)
        ctx.stroke()
    ctx.restore()


def crown(ctx, x, y, s=1.0, t=0.0, a=1.0):
    if a <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y + math.sin(t * 2.2) * 3)
    ctx.rotate(-0.08)
    ctx.scale(s, s)
    poly(ctx, [(-34, 0), (-40, -34), (-20, -16), (0, -44), (20, -16), (40, -34), (34, 0)])
    setc(ctx, '#ffd24a', a)
    ctx.fill_preserve()
    setc(ctx, (0.45, 0.28, 0.05, a))
    ctx.set_line_width(3.5)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke()
    for dx, c in ((-20, '#e2483d'), (0, '#4aa3e0'), (20, '#e2483d')):
        ellipse(ctx, dx, -8, 4.5, 4.5)
        setc(ctx, c, a)
        ctx.fill()
    k = 0.5 + 0.5 * math.sin(t * 5)
    setc(ctx, (1, 1, 0.85, a * k))
    for sx, sy in ((48, -44), (-50, -30)):
        for an in (0, math.pi / 2):
            ctx.move_to(sx - math.cos(an) * 11, sy - math.sin(an) * 11)
            ctx.line_to(sx + math.cos(an) * 11, sy + math.sin(an) * 11)
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.restore()


def zzz(ctx, x, y, s=1.0, t=0.0, a=1.0):
    if a <= 0.02:
        return
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for k in range(3):
        f = ((t * 0.45 + k / 3) % 1.0)
        ctx.set_font_size((22 + 26 * f) * s)
        ctx.move_to(x - f * 60 * s + math.sin(f * 6) * 8, y - f * 120 * s)
        ctx.text_path('z')
        setc(ctx, (0.1, 0.1, 0.2, 0.6 * a * math.sin(math.pi * f)))
        ctx.set_line_width(5)
        ctx.stroke_preserve()
        setc(ctx, (1, 1, 1, a * math.sin(math.pi * f)))
        ctx.fill()


def scent(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Wavy medicine smell."""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(3):
        f = ((t * 0.35 + k / 3) % 1.0)
        xx, yy = x + (k - 1) * 30 * s, y - f * 110 * s
        ctx.move_to(xx, yy)
        ctx.curve_to(xx + 14 * s, yy - 14 * s, xx - 14 * s, yy - 28 * s, xx, yy - 44 * s)
        setc(ctx, (0.62, 0.9, 0.7, 0.7 * a * math.sin(math.pi * f)))
        ctx.set_line_width(5 * s)
        ctx.stroke()


def sunpatch(ctx, x, y, s=1.0, t=0.0, a=0.35):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, 0.32)
    ctx.set_source(rad_grad(0, 0, 0, 170 * s, [(0, (1, 0.9, 0.55, a)), (1, (1, 0.9, 0.55, 0))]))
    ctx.arc(0, 0, 170 * s, 0, 6.3)
    ctx.fill()
    ctx.restore()


def puff(ctx, x, y, s=1.0, t=0.0, a=0.0):
    """A long breath out."""
    if a <= 0.02 or a >= 0.99:
        return
    for k in range(4):
        ellipse(ctx, x + (18 + 60 * a) * s + k * 16 * s * a, y + math.sin(k * 2.1) * 9 * s * a, (9 + 16 * a) * s, (7 + 12 * a) * s)
        setc(ctx, (1, 1, 1, 0.55 * (1 - a)))
        ctx.fill()


def clutter_c(ctx, x, y, s=1.0, t=0.0):
    """The stretch of lane by the fish cart."""
    ART.scrap_pile(ctx, 612, 1062, 0.42)
    ART.crate(ctx, 250, 1280, 70, 60)
    ART.dustbin(ctx, 130, 1420, 0.8)
    ART.crate(ctx, 820, 1250, 60, 52, '#b98a5a')


def rings(ctx, x, y, s=1.0, t=0.0, a=1.0):
    rnd = random.Random(31)
    for k in range(int(46 * a)):
        yy = 1040 + rnd.random() ** 1.3 * 860
        f = (yy - 1000) / 900
        hw = lerp(130, 560, f)
        xx = 540 + rnd.uniform(-hw, hw)
        per = rnd.uniform(0.7, 1.3)
        g = ((t + rnd.uniform(0, 4)) % per) / per
        setc(ctx, (0.9, 0.95, 1, 0.5 * (1 - g)))
        ctx.set_line_width(1.6 + f)
        ellipse(ctx, xx, yy, (5 + g * 26) * (0.5 + f), (2 + g * 8) * (0.5 + f))
        ctx.stroke()


PROPS.update(tear25=tear, drain25=drain, paws25=rim_paws, plank25=plank, carrier25=carrier, fbasket25=fbasket,
             scuffle25=scuffle, crown25=crown, zzz25=zzz, scent25=scent, sun25=sunpatch, puff25=puff, clutterC25=clutter_c,
             rings25=rings)

# ================================================================ rain and lightning in front of the lens
RAIN, FLASH = {}, {}


def _foreground(ctx, tg):
    s = EP.shot_at(tg)
    tl = tg - s.start
    amt = V(RAIN.get(s.name, 0.0), tl, s.dur)
    ctx.save()
    ctx.identity_matrix()
    if amt > 0.01:
        rnd = random.Random(8)
        for k in range(int(210 * amt)):
            near = rnd.random()
            sp = 1.25 + near * 1.35
            x = rnd.uniform(-40, 1160)
            y = ((rnd.random() + tg * sp) % 1.0) * 2200 - 140
            ln = 36 + 80 * near
            setc(ctx, (0.86, 0.92, 1.0, 0.09 + 0.17 * near))
            ctx.set_line_width(1.3 + 1.7 * near)
            ctx.move_to(x - y * 0.035, y)
            ctx.line_to(x - y * 0.035 - ln * 0.035, y + ln)
            ctx.stroke()
        ctx.rectangle(0, 0, W, H)
        setc(ctx, (0.75, 0.8, 0.9, 0.07 * min(amt, 1)))
        ctx.fill()
    fl = 0.0
    for t0 in FLASH.get(s.name, ()):
        dt = tl - t0
        if 0 <= dt < 0.9:
            fl = max(fl, math.exp(-dt * 7) * (1.0 if (dt < 0.08 or 0.16 < dt) else 0.3))
    if fl > 0.02:
        ctx.rectangle(0, 0, W, H)
        setc(ctx, (0.92, 0.95, 1, 0.6 * fl))
        ctx.fill()
    ctx.restore()


E.foreground = _foreground

# ================================================================ extra sounds
_sfx_prev = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR, lp = SC.SR, SC.lp
    r = self.rng
    if name == 'thunder':
        m = int(4.5 * SR); tm = np.arange(m) / SR
        n = r.standard_normal(m)
        crack = (lp(n, 2600) - lp(n, 300)) * np.exp(-tm * 9) * 1.3
        roll = lp(lp(n, 110), 170) * np.exp(-tm * 0.9) * (0.5 + 0.5 * np.sin(2 * np.pi * 1.7 * tm + 0.6) ** 2) * 9
        s = crack + roll
        self.add(self.sfx, t, s / (np.max(np.abs(s)) + 1e-9), 0.42)
    elif name == 'rip':
        m = int(0.7 * SR); tm = np.arange(m) / SR
        n = r.standard_normal(m)
        s = (n - lp(n, 1800)) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * (70 - 40 * tm) * tm))) * np.sin(np.pi * tm / 0.7) ** 0.6
        self.add(self.sfx, t, lp(s, 7000) / (np.max(np.abs(s)) + 1e-9), 0.2)
    elif name in ('yowl', 'squeak'):
        dur, f0, f1, g = (0.9, 620, 980, 0.11) if name == 'yowl' else (0.34, 1250, 1750, 0.07)
        m = int(dur * SR); tm = np.arange(m) / SR
        f = f0 + (f1 - f0) * np.sin(np.pi * tm / dur) ** 0.7 + (30 * np.sin(2 * np.pi * 27 * tm) if name == 'yowl' else 0)
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.4 * np.sin(3 * ph) + (0.35 * np.sin(4.02 * ph) if name == 'yowl' else 0)
        if name == 'yowl':
            s = np.tanh(s * 1.6) + lp(r.standard_normal(m), 3000) * 0.25
        self.add(self.sfx, t, lp(s, 4200) * SC.adsr(m, 0.06, 0.25, 0.8, 0.2), g)
    elif name == 'growl':
        m = int(1.6 * SR); tm = np.arange(m) / SR
        ph = 2 * np.pi * np.cumsum(92 + 10 * np.sin(2 * np.pi * 0.8 * tm)) / SR
        s = np.tanh((np.sin(ph) + 0.6 * np.sin(2 * ph) + 0.4 * np.sin(3 * ph)) * 2) * (0.55 + 0.45 * np.sin(2 * np.pi * 24 * tm))
        s = lp(s + lp(r.standard_normal(m), 700) * 0.4, 900) * np.sin(np.pi * tm / 1.6) ** 0.8
        self.add(self.sfx, t, s / (np.max(np.abs(s)) + 1e-9), 0.13)
    elif name == 'clang':
        m = int(0.9 * SR); tm = np.arange(m) / SR
        s = sum(np.sin(2 * np.pi * f * tm) * np.exp(-tm * dk) for f, dk in ((412, 7), (1093, 9), (1719, 12), (2630, 16)))
        s += lp(r.standard_normal(m), 2500) * np.exp(-tm * 40)
        self.add(self.sfx, t, s / (np.max(np.abs(s)) + 1e-9), 0.13)
    else:
        _sfx_prev(self, t, name)


SC.Mix.sfx_at = _sfx


# ================================================================ staging helpers
class X(Actor):
    """Actor with a time window (show), an offset function off(tl, d) -> (dx, dy[, rot]) and an optional clip box."""

    def __init__(self, *a, show=None, off=None, clip=None, **k):
        super().__init__(*a, **k)
        self.show, self.off, self.clip = show, off, clip

    def draw(self, ctx, tl, tg, d, ep):
        if self.show and not (self.show[0] <= tl < self.show[1]):
            return
        ctx.save()
        if self.clip:
            x0, y0, x1, y1 = self.clip
            ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
            ctx.clip()
        if self.off:
            o = self.off(tl, d)
            ctx.translate(o[0], o[1])
            if len(o) > 2:
                ctx.translate(self.at[0], self.at[1])
                ctx.rotate(o[2])
                ctx.translate(-self.at[0], -self.at[1])
        super().draw(ctx, tl, tg, d, ep)
        ctx.restore()


def SH(name, loc='corner', tod='morning', rain=0.0, gloom=0.0, dark=0.0, rip=0.0, pour=0.0, mend=0.0, dr=None, st=None,
       ck=None, flash=(), back=(), front=(), **kw):
    """One shot. loc 'corner' = the tarp corner (drum, tea stall, drain); 'cart' = the lane by Amma's fish cart."""
    pb = [('gloom17', 0, 0, 1, dict(a=gloom, dark=dark))]
    if loc == 'corner':
        sk = dict(OPEN) if tod in ('morning', 'sunset', 'dusk') else dict(shut=1.0)
        sk.update(st or {})
        d = dict(open=0.0)
        d.update(dr or {})
        pb += [('clutter17', 0, 0, 1), ('stall17', 900, 1440, 0.9, sk), ('tarp17', 0, 0, 1, dict(wet=rain)),
               ('tear25', RIP[0], RIP[1], 1, dict(rip=rip, pour=pour, mend=mend)), ('card17', 0, 0, 1), ('drum', *DRUM),
               ('drain25', DRAIN[0], DRAIN[1], 1, d)]
    else:
        c = dict(cover=0.0, fish=0.6, lamp=0.0)
        c.update(ck or {})
        pb += [('clutterC25', 0, 0, 1), ('fishcart', CART[0], CART[1], CS, c)]
    pb += list(back)
    pf = list(front)
    if rain:
        RAIN[name] = rain
        pf.append(('rings17' if loc == 'corner' else 'rings25', 0, 0, 1, dict(a=rain)))
    if flash:
        FLASH[name] = flash
    kw.setdefault('wet', 1.0 if rain else 0.35)
    return EP.shot(name, props=False, puddle_on=False, rain=bool(rain), tod=tod, props_back=pb, props_front=pf, **kw)


def keycam(keys):
    """keys: [(t_seconds, (x, y, z)), ...] -> FnCam easing between them."""
    def f(tl, d):
        if tl <= keys[0][0]:
            return keys[0][1]
        for (ta, a), (tb, b) in zip(keys, keys[1:]):
            if tl <= tb:
                k = smooth((tl - ta) / max(tb - ta, 1e-6))
                return tuple(lerp(a[i], b[i], k) for i in range(3))
        return keys[-1][1]
    return FnCam(f)


P = dict(pre=0.25, post=0.35, gap=0.35)       # tight pads; the engine adds its own pauses on top
PLANK = ('plank25', DRAIN[0], DRAIN[1] - 2, 1, dict(rot=-0.04))
STORM = dict(tod='rainnight', gloom=1.0, dark=1.0)
SHIVER = lambda tl, d: (math.sin(tl * 43) * 1.8, 0)
t_drum = lambda **k: X('tiger', 'sit', at=T_LID, scale=TLS, **k)
w_drum = lambda **k: Actor('whisker', 'sit', at=(300, LID + 6), scale=0.78, **k)
T_HEAD = (T_LID[0], T_LID[1] - 205 * TLS * 0.68)          # Tiger's head when sitting on the drum

# ================================================================ shots
# cold open: king of the alley, then the three little troubles
SH('cold1', lines=['co1', 'co2'], pre=0.5, gap=0.3, post=0.4, music='playful', rays=0.35, cam=move((330, 1500, 1.6), (305, 1475, 2.2)),
   front=[('crown25', T_HEAD[0] + 4, T_HEAD[1] - 52, 0.9)],
   actors=[t_drum(look=ease_look((0.7, 0.1), EYES, 3.2, 4.4), smile=1.1, brows=0.2, tail=0.8, head_dy=-5, tilt=giggle(0.05, 2.4))])
_c3 = starts(['co3'], 0.4, 0.4)['co3']
SH('cliffhanger', lines=['co3'], pre=0.4, post=1.0, tod='grey', gloom=0.7, music='tension', dr=dict(wob=lambda tl, d: 0.07 * math.sin(tl * 7)),
   sfx=[(_c3 + 0.4, 'rip'), (_c3 + 2.2, 'clang'), (_c3 + 4.0, 'growl')],
   cam=cuts((0, (300, 1330, 2.7), (300, 1330, 3.0)), (_c3 + 1.9, (840, 1760, 2.2), (845, 1770, 2.5)), (_c3 + 3.8, (330, 1500, 2.0), (310, 1480, 2.3)), by_hand=True),
   front=[('zzz25', 236, 1478, 1.0)], actors=[X('tiger', 'curl', at=(306, LID + 10), scale=0.8, smile=0.6)])
intro_slot(EP, props=False, puddle_on=False)

# 1 title: a bright morning in the corner
SH('title', dur=4.0, music='intro', rays=0.3, cam=move((540, 1120, 1.0), (560, 1250, 1.12)),
   actors=[w_drum(look=(0.7, 0.2), eye=0.5, smile=0.4),
           Actor('tiger', 'sit', at=T_G, look=(-0.7, -0.6), smile=0.6, tilt=lambda tl, d: 0.05 * math.sin(tl * 1.8))])

# 2-3 Whisker in the vet basket; "you look after the alley"; the basket is carried off
CARR, TB = (640, 1866), (450, 1866)
_s3 = starts(['n1', 'w1', 't1', 'w2'], 0.4, 0.4)
_up = _s3['w2'] + D('w2') + 0.4
_hd = _s3['w1'] - 1.6
lift = lambda tl, d: seg(tl, _up, _up + 1.5) ** 1.6
SH('charge', lines=['n1', 'w1', 't1', 'w2'], **dict(P, pre=0.4, gap=0.4, post=1.4), music='calm', rays=0.3, st=dict(who=0),
   cam=keycam([(0, (545, 1640, 1.75)), (_s3['w1'], (560, 1650, 2.1)), (_up, (550, 1630, 2.25)), (99, (550, 1630, 2.25))]),
   sfx=[(_hd, 'footsteps'), (_up, 'footsteps')],
   front=[('carrier25', lambda tl, d: CARR[0] + 230 * lift(tl, d), lambda tl, d: CARR[1] - 1150 * lift(tl, d), 1.0,
           dict(hand=lambda tl, d: seg(tl, _hd, _hd + 1.2), eye=0.45, brows=lambda tl, d: 0.7 if tl < _s3['w1'] - 0.3 else 0.4,
                look=lambda tl, d: (0.3, -0.5) if _hd + 0.3 < tl < _s3['w1'] - 0.3 else (-0.75, 0.25)))],
   actors=[Actor('tiger', 'sit', at=TB, look=lambda tl, d: (0.8 + 0.1 * lift(tl, d), -0.2 - 0.7 * lift(tl, d)),
                 smile=lambda tl, d: 1.0 if _s3['t1'] - 0.2 < tl < _s3['w2'] + 0.6 else 0.5,
                 paw_raise=lambda tl, d: math.sin(seg(tl, _s3['t1'] - 0.1, _s3['t1'] + 1.2) * math.pi) * 0.9,
                 brows=lambda tl, d: -0.4 * seg(tl, _s3['w2'] + 1.0, _s3['w2'] + 1.8),
                 tilt=lambda tl, d: 0.06 * math.sin(tl * 1.5))])

# 4 king of the alley
SH('king', lines=['n2a'], **P, music='playful', rays=0.35, cam=move((365, 1500, 1.5), (310, 1470, 2.1)),
   front=[('crown25', T_HEAD[0] + 4, T_HEAD[1] - 52, 0.9, dict(a=ease(0, 1, 0.3, 0.9)))],
   actors=[t_drum(look=lambda tl, d: (0.8 * math.sin(tl * 1.1), -0.1), smile=1.0, brows=0.25, tail=0.8, head_dy=-5),
           Actor('megh', 'sit', at=(530, 1830), look=(-0.7, -0.7), smile=0.3),
           Actor('mithu', 'sit', at=(650, 1870), look=(-0.8, -0.7), smile=0.8)])

# 5 small thing one: a tear the size of a paw
_q0 = starts(['n2b', 't2'], 0.25, 0.4)
SH('tear', lines=['n2b', 't2'], **dict(P, gap=0.4, post=0.35), rays=0.3,
   cam=keycam([(0.0, (310, 1470, 2.1)), (2.4, (300, 1345, 3.0)), (99, (300, 1345, 3.0))]),
   actors=[t_drum(look=lambda tl, d: (0.05, -0.95) if 0.6 < tl < _q0['t2'] - 0.2 else (0.8, 0.1),
                  smile=lambda tl, d: 0.9 if tl > _q0['t2'] - 0.2 else 0.2, brows=lambda tl, d: 0.0 if tl > _q0['t2'] - 0.2 else -0.3,
                  paw_raise=lambda tl, d: math.sin(seg(tl, _q0['t2'], _q0['t2'] + 1.5) * math.pi) * 0.8, tail=0.6)])

# 6 small thing two: Mithu and the loose grate
_q1 = starts(['n3', 't3'], 0.25, 0.5)
_pan = _q1['t3'] - 0.9
hop = lambda tl, d: (36 * math.sin(tl * 1.4), -abs(math.sin(tl * 3.4)) * 34)
SH('drain', lines=['n3', 't3'], **dict(P, gap=0.5, post=0.4), rays=0.3, sfx=[(1.0, 'clang'), (2.8, 'clang'), (0.6, 'squeak')],
   dr=dict(wob=lambda tl, d: 0.06 * math.sin(tl * 6.8)),
   cam=keycam([(0, (790, 1690, 1.95)), (_pan, (780, 1700, 2.05)), (_pan + 1.0, (340, 1500, 2.05)), (99, (340, 1500, 2.05))]),
   actors=[t_drum(look=lambda tl, d: (0.9, 0.4) if tl < _q1['t3'] + 0.3 else (-0.5, -0.3), smile=0.6,
                  eye=lambda tl, d: 1.0 if tl < _q1['t3'] + 0.3 else 0.6, tail=0.5),
           X('mithu', 'sit', at=(830, 1790), off=hop, look=(0, 0.5), smile=1.0)])

# 7 small thing three: growling over the fish cart
K_AT, G_AT = (215, 1850), (455, 1850)
JIT = lambda tl, d: (math.sin(tl * 37) * 1.6, 0)
AMMA = lambda **k: ('amma', 100, 1790, CS, dict(k, face=1))
SH('growl', loc='cart', lines=['n4'], **dict(P, post=0.5), rays=0.35, sfx=[(0.6, 'growl'), (2.6, 'growl'), (4.4, 'growl')],
   cam=move((480, 1520, 1.25), (420, 1600, 1.6)),
   actors=[X('kaalu', 'walk', at=K_AT, face=1, scale=0.82, off=JIT, tail_up=1.0, head_down=0.25),
           X('ginger', 'walk', at=G_AT, face=-1, scale=0.82, off=lambda tl, d: (math.sin(tl * 31 + 1) * 1.6, 0), tail_up=1.0,
             head_down=0.25)])

# 8 "that's their business" ... and a nap
_s8 = starts(['t4'], 0.25, 0.5)
_nap = _s8['t4'] + D('t4') + 0.9
SH('nap', lines=['t4'], **dict(P, post=2.5), rays=0.3, cam=move((400, 1560, 1.8), (330, 1500, 2.3)),
   front=[('zzz25', 236, 1478, 1.0, dict(a=lambda tl, d: seg(tl, _nap + 0.3, _nap + 0.9)))],
   actors=[t_drum(show=(0, _nap), look=lambda tl, d: (0.8, 0.6) if tl < _s8['t4'] + 0.4 else (-0.4, -0.2),
                  eye=lambda tl, d: 1.0 - 0.6 * seg(tl, _s8['t4'] + 0.8, _nap), smile=0.5,
                  mouth=lambda tl, d: math.sin(seg(tl, _nap - 0.8, _nap) * math.pi) * 0.9),
           X('tiger', 'curl', at=(306, LID + 10), scale=0.8, show=(_nap, 99), smile=0.6),
           Actor('megh', 'sit', at=T_G, look=(-0.7, -0.8), brows=-0.5,
                 head_dx=lambda tl, d: 5 * math.sin(tl * 2.2) * (1 - seg(tl, 1.5, 2.5)))])

# 9 by evening
SH('evening', lines=['n5'], **dict(P, pre=0.4, post=0.4), tod='grey', gloom=ease(0.15, 1.0, 0.0, 5.0), fade=True, music='tension',
   cam=move((540, 1150, 1.0), (540, 1320, 1.22)), sfx=[(0.8, 'whoosh'), (3.4, 'rumble')],
   front=[('zzz25', 236, 1478, 1.0)],
   actors=[X('tiger', 'curl', at=(306, LID + 10), scale=0.8, smile=0.5)])

# 10 the storm: the tiny tear rips right across
_q2 = starts(['n6'], 0.25, 0.35)
_rp = _q2['n6'] + 3.4
SH('rip', lines=['n6'], **dict(P, post=0.6), **STORM, rain=1.2, flash=(0.35, _rp - 0.15),
   rip=lambda tl, d: seg(tl, _rp, _rp + 0.45), pour=lambda tl, d: seg(tl, _rp + 0.3, _rp + 0.9),
   cam=keycam([(0, (400, 1500, 1.5)), (_rp, (390, 1500, 1.6)), (_rp + 0.4, (385, 1490, 1.8)), (99, (385, 1500, 1.75))]),
   sfx=[(0.35, 'thunder'), (_rp - 0.15, 'thunder'), (_rp, 'rip'), (_rp + 0.5, 'splash'), (_rp + 0.9, 'squeak')],
   actors=[X('tiger', 'curl', at=(306, LID + 10), scale=0.8, show=(0, _rp + 0.5),
             eye=lambda tl, d: 0.0 if tl < 0.5 else 0.9, head_lift=lambda tl, d: seg(tl, 0.4, 0.8)),
           t_drum(show=(_rp + 0.5, 99), off=SHIVER, fur_spiky=1.0, eye=1.0, mood='alert', brows=-0.6, look=(0, -0.8)),
           Actor('megh', 'sit', at=T_G, look=lambda tl, d: (-0.6, -0.8) if tl > _rp else (0.3, -0.6), mood='alert',
                 fur_spiky=lambda tl, d: 0.8 * seg(tl, _rp, _rp + 0.4)),
           Actor('bruno', 'sit', at=(628, 1838), look=lambda tl, d: (-0.8, -0.7) if tl > _rp else (0.0, -0.5), eye=0.8,
                 fur_spiky=lambda tl, d: 0.6 * seg(tl, _rp, _rp + 0.4))])

# 11 Mithu slips through the grate
_fall = 1.25
SH('slip', lines=['m1', 'n7'], **dict(P, post=0.7), **STORM, rain=1.2, rip=1, pour=1,
   dr=dict(open=lambda tl, d: seg(tl, _fall - 0.25, _fall + 0.15), wob=lambda tl, d: 0.08 * math.sin(tl * 9) * (1 - seg(tl, 0.9, 1.2))),
   cam=keycam([(0, (790, 1700, 1.9)), (_fall, (800, 1710, 1.95)), (_fall + 1.2, (835, 1752, 2.3)), (99, (835, 1752, 2.3))]),
   sfx=[(_fall - 0.2, 'clang'), (_fall + 0.25, 'splash'), (_fall + 0.6, 'squeak'), (_fall + 2.6, 'squeak')],
   front=[('paws25', DRAIN[0], RIM + 1, 1, dict(a=lambda tl, d: 1.0 if tl > _fall + 0.5 else 0.0))],
   actors=[X('mithu', 'sit', at=(DRAIN[0], DRAIN[1] + 4), show=(0, _fall), look=(0, 0.6), eye=1.0, mood='alert', brows=-0.4,
             off=lambda tl, d: (math.sin(tl * 9) * 4, 0)),
           X('mithu', 'sit', at=(DRAIN[0], RIM + 62), show=(_fall, 99), clip=(DRAIN[0] - DRX, 0, DRAIN[0] + DRX, RIM),
             off=lambda tl, d: (math.sin(tl * 43) * 1.8, -98 * (1 - seg(tl, _fall, _fall + 0.3)) - 8 * math.sin(tl * 3)),
             look=(0, -0.7), eye=1.0, mood='alert', brows=-1.0, fur_spiky=0.9, mouth=lambda tl, d: 0.5 + 0.4 * math.sin(tl * 9))])

# 12 the growl has become a fight
FISH = [('pomfret', 150, 1905, 0.5, dict(rot=0.3)), ('pomfret', 585, 1915, 0.5, dict(rot=-0.5)), ('pomfret', 395, 1935, 0.55, dict(rot=2.9))]
BASK = (650, 1930)
wave = lambda tl, d: (lerp(60, 150, abs(math.sin(tl * 3.1))), lerp(-330, -480, abs(math.sin(tl * 3.1))))
SH('fight', loc='cart', lines=['n8'], **dict(P, post=0.6), **STORM, rain=1.2, flash=(2.6,), ck=dict(lamp=0.7, fish=0.0),
   cam=move((440, 1560, 1.3), (420, 1640, 1.6)),
   sfx=[(0.4, 'yowl'), (1.5, 'yowl'), (2.6, 'thunder'), (3.4, 'yowl'), (4.6, 'thud'), (5.2, 'yowl')],
   back=[AMMA(worry=1.0, hand=wave, phase=lambda tl, d: math.sin(tl * 6) * 0.4)],
   front=[('scuffle25', 350, 1850, 1.15), ('fbasket25', BASK[0], BASK[1], 0.95, dict(tip=1.0)), *FISH])

# 13-14 "this is my fault" ... and Tiger takes a breath
T_MID = (540, 1790)
_s13 = starts(['t5', 't5b', 'n9', 't5c'], 0.5, 0.4)
_n9 = _s13['n9']
_br = _n9 + 1.6


def t_look(tl, d):
    if tl < _n9 - 0.2:
        return (-0.8, -0.2) if tl < 1.9 else (0.8, -0.1) if tl < 3.2 else (0.0, 0.8) if tl < _s13['t5b'] + 1.6 else (0, 0)
    if tl < _br - 0.4:
        return (0.9 * math.sin(tl * 4.5), 0.3)
    return (0, 0)


SH('fault', lines=['t5', 't5b', 'n9', 't5c'], fade=True, **dict(P, pre=0.5, gap=0.4, post=0.4), **STORM, rain=1.2, rip=1, pour=1, dr=dict(open=1), flash=(0.25,),
   music='sad', cam=keycam([(0, (540, 1640, 2.1)), (_n9, (540, 1630, 2.6)), (_br + 2.2, (540, 1612, 3.1)), (99, (540, 1612, 3.1))]),
   sfx=[(0.25, 'thunder')],
   front=[('puff25', T_MID[0], T_MID[1] - 150, 1.0, dict(a=lambda tl, d: seg(tl, _br + 1.0, _br + 2.2)))],
   actors=[Actor('tiger', 'sit', at=T_MID, fur_spiky=0.8, blink=False, tail=0.2, look=t_look,
                 eye=lambda tl, d: 1.0 - 0.95 * seg(tl, _br - 0.3, _br) + 0.95 * seg(tl, _br + 1.8, _br + 2.1),
                 brows=lambda tl, d: lerp(-1.0, 0.7, seg(tl, _br + 1.7, _br + 2.2)), smile=lambda tl, d: lerp(-1.6, -0.2, seg(tl, _br + 1.7, _br + 2.2)),
                 head_dy=lambda tl, d: 8 * seg(tl, 3.2, 3.9) - 14 * seg(tl, _br, _br + 1.0) + 6 * seg(tl, _br + 1.0, _br + 2.0))])

# 15 first, the most important thing: Mithu
_q3 = starts(['n10'], 0.25, 0.35)
_h = _q3['n10'] + 1.75                      # "Tiger grabbed the kitten..."
_out = _h + 1.5
T_EDGE = (742, 1852)
back_step = lambda tl, d: (-70 * seg(tl, _h + 0.2, _out + 0.3), 0)
SH('haul', lines=['n10'], **dict(P, post=0.8), **STORM, rain=1.0, rip=1, pour=1, dr=dict(open=1),
   cam=move((780, 1700, 1.9), (800, 1745, 2.2)), sfx=[(0.3, 'footsteps'), (_h, 'squeak'), (_out, 'thud'), (_out + 0.4, 'squeak')],
   front=[('paws25', DRAIN[0], RIM + 1, 1, dict(a=lambda tl, d: 1.0 if tl < _h + 0.4 else 0.0))],
   actors=[X('mithu', 'sit', at=(DRAIN[0], RIM + 62), show=(0, _out), clip=(DRAIN[0] - DRX - 20, 0, DRAIN[0] + DRX, RIM),
             off=lambda tl, d: (math.sin(tl * 43) * 1.8 - 22 * seg(tl, _h + 0.2, _out), -68 * seg(tl, _h + 0.2, _out)),
             look=(-0.6, -0.5), eye=1.0, mood='alert', brows=-1.0, fur_spiky=0.9),
           X('mithu', 'sit', at=(DRAIN[0] - 22, RIM - 6), to=(885, 1900), move=(_out, _out + 0.6), show=(_out, 99), off=SHIVER,
             look=(-0.7, -0.3), eye=0.9, brows=-0.8, fur_spiky=0.9, face=1),
           X('tiger', 'run', at=(330, T_EDGE[1]), to=T_EDGE, move=(0.2, _h - 0.3), show=(0, _h - 0.3), then=None),
           X('tiger', 'walk', at=T_EDGE, face=1, show=(_h - 0.3, 99), off=back_step,
             head_down=lambda tl, d: 0.75 - 0.5 * seg(tl, _out, _out + 0.6), tail_up=0.9)])

# 17 "Stop. Both of you."
_q4 = starts(['t6'], 0.8, 0.35)
_st = _q4['t6'] + 0.35
clear = lambda tl, d: 1 - seg(tl, _st, _st + 0.5)
SH('stop', loc='cart', lines=['t6'], **dict(P, pre=0.8, post=0.7), **STORM, rain=1.0, ck=dict(lamp=0.7, fish=0.0),
   cam=move((420, 1640, 1.6), (385, 1668, 1.9)), sfx=[(0.1, 'yowl'), (0.75, 'yowl'), (0.2, 'footsteps')],
   back=[AMMA(worry=lambda tl, d: 1.0 - 0.5 * seg(tl, _st + 1, _st + 3))],
   front=[('fbasket25', BASK[0], BASK[1], 0.95, dict(tip=1.0)), *FISH],
   actors=[X('kaalu', 'sit', at=(222, 1838), scale=0.82, show=(_st + 0.2, 99), look=(0.8, 0.3), fur_spiky=0.8, eye=1.0, brows=0.2),
           X('ginger', 'sit', at=(520, 1838), scale=0.82, show=(_st + 0.2, 99), look=(-0.8, 0.3), fur_spiky=0.8, eye=1.0, brows=0.2),
           Actor('tiger', 'run', at=(-80, 1896), to=(368, 1900), move=(0.15, 1.1), then='sit', scale=0.86, fur_spiky=0.7, brows=0.8,
                 eye=1.0, look=lambda tl, d: (0.8 * math.sin((tl - _st) * 2.2), -0.3))],
   )
EP.shots[-1].setkw['props_front'].insert(0, ('scuffle25', 350, 1850, 1.15, dict(a=clear)))

# 18 and, astonishingly, they did
SH('did', loc='cart', lines=['n12'], **dict(P, post=0.9), **STORM, rain=0.6, ck=dict(lamp=0.7, fish=0.0), music='calm',
   cam=move((430, 1650, 1.5), (445, 1660, 1.62)), sfx=[(0.3, 'footsteps'), (2.9, 'thud')],
   back=[AMMA(worry=0.0, laugh=lambda tl, d: seg(tl, 2.6, 3.2))],
   front=[('fbasket25', BASK[0], BASK[1] - 6, 0.95, dict(tip=0.0, fish=lambda tl, d: 0.45 + 0.4 * seg(tl, 2.8, 3.0))),
          ('pomfret', lambda tl, d: lerp(222, 500, min(max((tl - 0.3) / 2.6, 0), 1)) + 88, 1838, 0.5,
           dict(rot=0.2, show=lambda tl, d: 1 if tl < 2.9 else 0))],
   actors=[Actor('tiger', 'sit', at=(370, 1808), scale=0.84, look=(0.7, 0.3), smile=0.7, fur_spiky=0.6),
           Actor('ginger', 'walk', at=(520, 1868), to=(610, 1868), move=(1.0, 2.9), then='sit', scale=0.82, look=(0.6, 0.2)),
           Actor('kaalu', 'walk', at=(222, 1912), to=(500, 1912), move=(0.3, 2.9), then='sit', scale=0.82, look=(0.7, 0.0))])

# 19 wet, but safe
SH('night', lines=['n13'], **dict(P, pre=0.4, post=0.6), **STORM, rain=0.7, rip=1, pour=0.6, dr=dict(open=1), back=[PLANK], fade=True,
   cam=move((480, 1560, 1.5), (530, 1660, 1.9)),
   actors=[Actor('megh', 'sit', at=(452, 1806), look=(0.6, 0.3), eye=0.5, fur_spiky=0.5),
           Actor('bruno', 'sit', at=(668, 1822), look=(-0.7, 0.3), eye=0.45, fur_spiky=0.4),
           Actor('tiger', 'sit', at=(545, 1846), look=(0.6, 0.7), eye=0.7, smile=0.5, fur_spiky=0.5),
           Actor('mithu', 'curl', at=(690, 1905), smile=0.6)])

# 20 next morning
W_HOME, T_HOME = (700, 1866), (478, 1866)
MORN = dict(tod='morning', wet=0.7, rip=1, dr=dict(open=1), back=[PLANK, ('sun25', 870, 1650, 1.0)])
SH('home', lines=['n14'], **dict(P, pre=0.6, post=0.5), **MORN, fade=True, music='calm', rays=0.5, st=dict(who=1),
   cam=move((560, 1450, 1.15), (585, 1590, 1.5)), sfx=[(0.3, 'bell'), (0.9, 'footsteps'), (2.3, 'footsteps')],
   front=[('scent25', W_HOME[0], W_HOME[1] - 300, 1.0, dict(a=lambda tl, d: seg(tl, 3.6, 4.2)))],
   actors=[Actor('tiger', 'sit', at=T_HOME, look=(0.8, -0.1), brows=-0.7, head_dy=6, eye=0.9),
           Actor('whisker', 'walk', at=(1160, W_HOME[1]), to=W_HOME, move=(0.8, 3.5), then='sit', look=(-0.7, 0.1), eye=0.45,
                 brows=0.4)])

# 21 sitting close: "were you frightened?"
MT = dict(MORN, rays=0.45)
T_H = lambda **k: Actor('tiger', 'sit', at=T_HOME, **k)
W_H = lambda **k: Actor('whisker', 'sit', at=W_HOME, **k)
two = lambda z0=1.75, z1=1.9: move((585, 1700, z0), (585, 1695, z1))
SH('sorry', lines=['t7'], **dict(P, pre=0.4, post=0.5), **MT, music='calm', cam=close('tiger', T_HOME, 1.75, 2.15),
   actors=[T_H(look=ease_look((0.7, -0.2), (0, 0.8), 2.0, 3.2), eye=0.9, tail=0.2, **SAD), W_H(look=TO_L, eye=0.7, brows=-0.4)])
SH('frightened', lines=['w3', 't8'], **dict(P, gap=0.4, post=0.6), **MT, cam=two(),
   front=[cheek('tiger', T_HOME, a=ease(0, 1, 6.5, 7.5))],
   actors=[T_H(look=ease_look((0.7, -0.3), (0, 0.7), 4.5, 6), eye=0.95, tail=0.2, **SAD),
           W_H(look=TO_L, eye=0.8, brows=-0.7, smile=0.2, tilt=-0.06)])
SH('secret', lines=['w4', 'w4b'], **dict(P, pre=0.4, gap=0.5, post=0.4), **MT, music='wise', cam=close('whisker', W_HOME, 1.7, 2.1),
   actors=[T_H(look=TO_R, eye=1, brows=-0.6, smile=-0.4),
           W_H(look=lambda tl, d: (-0.7, 0.0) if tl < d * 0.52 else (0.4, 0.5) if tl < d * 0.8 else (-0.6, 0.0), eye=0.75, brows=ease(-0.5, -0.8, 5, 6.5),
               smile=ease(0.4, 0.8, 4, 6), tilt=0.05)])
SH('basket', lines=['t9', 'w5', 't10'], **dict(P, gap=0.25, post=0.6), **MT, cam=two(1.8, 2.0),
   actors=[T_H(look=TO_R, eye=1, brows=-0.2, smile=ease(0, 1.3, 2.5, 4), tilt=lambda tl, d: 0.07 * math.sin(tl * 9) * seg(tl, d - 2.2, d - 1.6)),
           W_H(look=TO_L, eye=0.7, smile=1)])
SH('proud', lines=['w6'], **dict(P, pre=0.4, post=0.8), **MT, music='home', cam=close('whisker', W_HOME, 1.7, 2.0),
   actors=[T_H(look=TO_R, eye=1, brows=-0.3, smile=0.8), W_H(look=TO_L, eye=0.8, brows=-0.3, smile=1, tilt=-0.05)])

# 23 that afternoon: no more "later"
_s23 = starts(['n15', 't11'], 0.4, 0.4)['t11']
SH('patch', lines=['n15', 't11'], **dict(P, pre=0.4, gap=0.4, post=4.2), tod='sunset', mend=1, back=[PLANK], fade=True, music='finale', rays=0.45,
   cam=move((330, 1400, 2.15), (345, 1490, 1.7)),
   actors=[X('tiger', 'sit', at=(246, LID + 7), scale=0.8, look=lambda tl, d: (0.2, -0.95) if tl < _s23 + 1.6 else EYES if tl < d - 3.6 else (0.2, -0.95), eye=1, smile=1.2,
             paw_raise=lambda tl, d: 0.9 * abs(math.sin(tl * 2.2)) * (1 - seg(tl, _s23 - 0.8, _s23 - 0.2) * (1 - seg(tl, d - 3.8, d - 3.2)))),
           Actor('megh', 'sit', at=(366, LID + 8), scale=0.8, look=(-0.2, -0.95), smile=0.8),
           Actor('whisker', 'sit', at=(545, 1830), look=(-0.6, -0.6), eye=0.45, smile=0.8)])

# 24 the lesson card
story_end(EP, 't11')
SH('end', lines=['w8'], music='wise', pre=0.8, post=3.5, tod='sunset', mend=1, back=[PLANK], rays=0.5,
   cam=move((520, 1500, 1.2), (520, 1520, 1.3)),
   actors=[w_drum(look=(0.6, 0.4), eye=0.4, smile=0.9),
           Actor('tiger', 'sit', at=T_G, look=(-0.6, -0.5), eye=0.9, smile=0.9),
           Actor('mithu', 'curl', at=(660, 1850), smile=0.7)])

soften(EP, 'king', 'fight', 'haul', 'stop', 'drain', 'growl', 'nap', 'slip')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('king', 'basket', 'night', 'growl', 'evening'), lines=('n9',), hold={'patch': 2.2, 'end': 1.8})
