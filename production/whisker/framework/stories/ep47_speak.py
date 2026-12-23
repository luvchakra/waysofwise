"""Episode 47: The Rat as Big as a Goat (was: Those Who Know Do Not Speak) (bragging). Remade 2026-12-22 like season 2:
big stories, one cheeky rat, a quiet grey cat, and the day Whisker said he could fly. Voices: ElevenLabs.
Episode-specific pieces: low brick 'bwall' the cats sit on (with a drain hole), brag bubble 'brag' (rat tally, rat
growing to dog and goat size), rat47 (runner, limp when caught), cats as props with eat/lick poses (catx), leap blur
'streak', dust puff, sweat drop, sparkle eyes, small fish 'sfish', squeak sound, at() line-synced times.
Loads ep34_goodday.py (kinked tail, big blue drum, chime) and ep13_rules.py (Amma, fish cart) as libraries."""
import math, random, os, importlib.util
import cairo
import numpy as np
import whisker.art as A
import whisker.engine as E
import whisker.score as SC
from whisker import voices
from whisker.engine import *
from whisker.remake import *


def _lib(name, fn):
    sp = importlib.util.spec_from_file_location(name, os.path.join(os.path.dirname(os.path.abspath(__file__)), fn))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


G = _lib('ep34lib', 'ep34_goodday.py')
R = _lib('ep13lib', 'ep13_rules.py')

KESAR = dict(body='#b85a26', shade='#8a3e18', light='#de8a4c', white='#efd6b0',
             eye='#ffe84a', ear='#d39484', stripe='#7a3210', notch=True, eye_size=0.95,
             head=0.94, line=(0.2, 0.09, 0.04), thin=0.76)
voices.VOICES['kesar'] = dict(voice='am_puck', speed=1.0, pitch=1.05, formant='preserved',
                              eq='highpass=f=90,equalizer=f=2800:t=q:w=1.2:g=2', gain_db=0)
E.CAST['kesar'] = dict(pal=KESAR, voice='kesar', size=0.92, sub='#ffc9a0')

EP = Episode(
    id='ep47', title='The Rat as Big as a Goat',
    nugget='Shhh... keep your eye on the quiet cat!',
    source='Tao Te Ching, chapter 56', tod='morning', rain=False, seed=47, rules=True, tts='eleven')

EP.lines([
    ('co1', 'kesar', '[boastfully] It was a rat as big as a goat! [proudly] And I caught it. With one paw!'),
    ('co2', 'narrator', "[amused] That's what Kesar said. [whispers] And then, that very evening, a rat came out of the drain. [playfully] A real one."),
    ('co3', 'narrator', '[whispers] And everybody turned round... and looked at Kesar.'),
    ('n1', 'narrator', '[warmly] Kesar had a new story every day. [amused] And every story was about Kesar.'),
    ('k1', 'kesar', '[boastfully] Twelve rats! Last night, behind the bakery. Twelve!'),
    ('k1b', 'kesar', '[whispers] And one was as big as a dog.'),
    ('m1', 'mithu', '[amazed] Ooooh!'),
    ('k2', 'kesar', "[proudly] I'm the best rat catcher in the whole town. Maybe in two towns!"),
    ('n2', 'narrator', '[softly] Tiger listened, with big, shiny eyes. [amused] And the next day, it was fifteen rats!'),
    ('n2b', 'narrator', '[playfully] And the day after that... one of them was as big as a goat!'),
    ('n3', 'narrator', "[softly] And nobody asked Megh. She sat at the end of the wall, washing her ear. She didn't say anything about rats at all."),
    ('t1', 'tiger', "[excited] Kesar is amazing! [sighs] I've only ever caught a sock."),
    ('w1', 'whisker', '[amused] A sock is very hard to catch.'),
    ('n4', 'narrator', '[softly] And then it was evening. [whispers] And something moved.'),
    ('n5', 'narrator', '[whispers] A rat came out of the drain. [playfully] A big, fat, cheeky one.'),
    ('n5b', 'narrator', "[excited] And off it ran, all the way across the lane, to Amma's fish cart!"),
    ('m2', 'mithu', '[shouting] Kesar! A rat! Get it!'),
    ('n6', 'narrator', '[whispers] Kesar stood up. He looked at the rat. The rat looked at him. [amused] And Kesar sat down again.'),
    ('k3', 'kesar', "[nervously] I'll let that one go. It's... it's much too small for me."),
    ('n7', 'narrator', '[worried] And the rat had got hold of a fish!'),
    ('n8', 'narrator', '[whispers] And then... [excited] whoosh! Something grey! Thump! Squeak!'),
    ('n9', 'narrator', '[happily] It was Megh! And here she came, trotting back, with the rat.'),
    ('n9b', 'narrator', '[playfully] Plop! And the rat ran all the way home. [happily] Amma clapped her hands. [warmly] And she gave Megh the fish.'),
    ('n10', 'narrator', "[softly] So Megh took her fish to the blue drum, and had her supper. [whispers] She didn't say one word."),
    ('n11', 'narrator', '[amused] Kesar was very, very busy, washing one paw. [softly] So Tiger went over to Megh.'),
    ('t2', 'tiger', '[whispers] Megh? How many rats have you caught?'),
    ('g1', 'megh', "[casually] Hmm? Oh. I don't count."),
    ('t3', 'tiger', "[confused] Whisker? Why didn't she tell us?"),
    ('w2', 'whisker', '[gently] Did anybody ask her?'),
    ('t4', 'tiger', '[small voice] No. [softly] We were all looking at Kesar.'),
    ('w3', 'whisker', '[softly] I told big stories too, once. [amused] I said that I could fly. [warmly] I only wanted somebody to come and sit with me.'),
    ('t5', 'tiger', '[softly] Oh. Maybe Kesar wants that, too.'),
    ('t6', 'tiger', "[curious] Who is the quiet one, where you are? [whispers] I asked Megh just one more question. [giggles] And now I know where all the rats live!"),
    ('w4', 'whisker', "[amused] I never did learn to fly, you know. [chuckles] But I'm very good at sitting."),
])

# ================================================================ sounds
_sfx0 = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR = SC.SR
    if name == 'squeak':
        m = int(0.22 * SR); tm = np.arange(m) / SR
        f = 2600 + 1500 * np.sin(np.pi * tm / 0.22)
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * tm / 0.22) ** 0.6
        self.add(self.sfx, t, s, 0.05)
    elif name == 'clap':
        for k in range(4):
            m = int(0.09 * SR); tm = np.arange(m) / SR
            w = self.rng.standard_normal(m)
            self.add(self.sfx, t + k * 0.27, (w - SC.lp(w, 900)) * np.exp(-tm * 55), 0.12)
    else:
        _sfx0(self, t, name)


SC.Mix.sfx_at = _sfx

# ================================================================ helpers
sm, lin = G.sm, G.lin
_SOF = {}


def at(lid, f=0.0, off=0.0):
    """Shot-local time of a point inside a voice line (f = fraction through it)."""
    if not _SOF:
        for s in EP.shots:
            for i in s.line_ids:
                _SOF[i] = s
    l = EP.L[lid]
    return l['at'] - _SOF[lid].start + l['dur'] * f + off


def AT(lid, f=0.0, off=0.0):
    return lambda: at(lid, f, off)


_build0 = EP.build


def _build():
    r = _build0()
    for s in EP.shots:
        s.sfx = [(t() if callable(t) else t, n) for t, n in s.sfx]
        if s.name != 'source':
            def _w(f):
                def g(tl, d):
                    x, y, z = f(tl, d)
                    return (min(max(x, 540 / z), 1080 - 540 / z), y, z)
                return g
            s.cam.at = _w(s.cam.at)
    return r


EP.build = _build


def catx(ctx, x, y, s=1.0, t=0.0, char='tiger', pose='sit', flip=0, talk=1, face=1, phase=None, rot=0.0, **kw):
    P = E.CAST[char]['pal']
    s2 = s * E.CAST[char]['size']
    if talk:
        kw['mouth'] = max(kw.get('mouth', 0.0), EP.mouth(char, t))
    if 'eye_open' in kw:
        kw['eye_open'] = kw['eye_open'] * E.blink(t, sum(map(ord, char)) % 7 * 0.37)
    ctx.save()
    ctx.translate(x, y)
    if rot:
        ctx.rotate(rot)
    if flip:
        ctx.scale(-1, 1)
    ctx.translate(-x, -y)
    seed = (sum(map(ord, char)) % 10) * 0.7
    if pose == 'sit':
        cat_sit(ctx, P, x, y, s2, t + seed, **E._only(cat_sit, kw))
    elif pose == 'lick':
        kw['mouth'] = abs(math.sin(t * 5)) * 0.6
        kw['paw_raise'] = 0.85 + 0.1 * math.sin(t * 5)
        kw['eye_open'] = 0.3
        kw.setdefault('head_dy', 6 + 4 * math.sin(t * 5))
        cat_sit(ctx, P, x, y, s2, t + seed, **E._only(cat_sit, kw))
    elif pose == 'curl':
        cat_curl(ctx, P, x, y, s2, t + seed, **E._only(cat_curl, kw))
    elif pose == 'eat':
        chew = abs(math.sin(t * 7))
        kw.update(head_down=0.85 + chew * 0.15, mouth=chew, tail_up=0.5)
        cat_walk(ctx, P, x, y, s2, t, phase=0, face=face, **E._only(cat_walk, kw))
    else:
        cat_walk(ctx, P, x, y, s2, t, phase=t * 7 if phase is None else phase, face=face, **E._only(cat_walk, kw))
    ctx.restore()


def C(char, pose, x, y, sc, **kw):
    return ('catx', x, y, sc, dict(char=char, pose=pose, **kw))


# ---------------------------------------------------------------- the wall
WX0, WTOP, WH = 470, 1310, 170
DRAIN = (880, WTOP + WH - 4)


def bwall(ctx, x=0, y=0, s=1.0, t=0.0, lit=0.0):
    x0, x1, y0, y1 = WX0, 1400, WTOP, WTOP + WH
    setc(ctx, (0, 0, 0, 0.25))
    ellipse(ctx, (x0 + x1) / 2, y1 + 6, (x1 - x0) / 2 + 20, 16)
    ctx.fill()
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    fill_stroke(ctx, '#a8563c', 4)
    rnd = random.Random(5)
    bh, bw = 28, 74
    ctx.save()
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    ctx.clip()
    for r_ in range(int(WH / bh) + 1):
        yy = y0 + 14 + r_ * bh
        off = (r_ % 2) * bw / 2
        for c_ in range(-1, int((x1 - x0) / bw) + 2):
            xx = x0 + c_ * bw + off
            ctx.rectangle(xx + 2, yy + 2, bw - 4, bh - 4)
            setc(ctx, mix(('#b5634a', '#9c4e36', '#ad5a40', '#c06c52')[rnd.randrange(4)], '#ffd9a0', 0.12 * lit))
            ctx.fill()
    ctx.restore()
    # coping
    ctx.rectangle(x0 - 10, y0 - 12, x1 - x0 + 20, 28)
    fill_stroke(ctx, '#cdbba6', 4)
    # moss + drain hole
    for mx in (560, 700, 1010):
        ellipse(ctx, mx, y1 - 6, 30, 9)
        setc(ctx, (0.35, 0.5, 0.25, 0.7))
        ctx.fill()
    dx, dy = DRAIN
    ctx.new_path()
    ctx.move_to(dx - 46, dy)
    ctx.line_to(dx - 46, dy - 40)
    ctx.arc(dx, dy - 40, 46, math.pi, 0)
    ctx.line_to(dx + 46, dy)
    ctx.close_path()
    fill_stroke(ctx, '#17110e', 4)
    setc(ctx, (0.3, 0.42, 0.5, 0.6))
    ellipse(ctx, dx - 6, dy + 10, 70, 10)
    ctx.fill()


# ---------------------------------------------------------------- rats
def rat47(ctx, x, y, s=1.0, t=0.0, face=-1, run=0.0, limp=0.0, rot=0.0, tug=0.0):
    """Fat grey rat, side view; (x, y) = feet. face=-1 looks left."""
    ctx.save()
    ctx.translate(x, y - abs(math.sin(t * 22)) * 6 * s * run)
    ctx.rotate(rot)
    ctx.scale(s * face, s)        # drawn facing right; face=-1 looks left
    ln = (0.2, 0.18, 0.22)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    w = math.sin(t * (20 if run else 3)) * (8 if run else 3) * (1 - limp)
    ctx.move_to(-40, -14)
    ctx.curve_to(-70, -10 + w, -80, -36 - w, -108, -24 + w + limp * 40)
    setc(ctx, '#d98a94')
    ctx.set_line_width(6)
    ctx.stroke()
    for lx in (-22, 20):
        sw = math.sin(t * 22 + lx) * 12 * run
        ctx.move_to(lx, -8)
        ctx.line_to(lx + sw, 2 + limp * 8)
        setc(ctx, '#c9939b')
        ctx.set_line_width(7)
        ctx.stroke()
    ellipse(ctx, -4, -30, 46, 30)
    fill_stroke(ctx, '#7d7a80', 3.5, ln)
    ellipse(ctx, -8, -20, 30, 14)
    setc(ctx, (1, 1, 1, 0.12))
    ctx.fill()
    hx = 34 + tug * 4 * math.sin(t * 16)
    ctx.move_to(hx - 12, -50)
    ctx.curve_to(hx + 20, -56, hx + 44, -34, hx + 50, -22)
    ctx.curve_to(hx + 28, -8, hx + 4, -8, hx - 10, -14)
    ctx.close_path()
    fill_stroke(ctx, '#8b888e', 3.5, ln)
    for ex, ey, r_ in ((hx - 6, -56, 13), (hx + 9, -58, 11)):
        ctx.arc(ex, ey, r_, 0, 2 * math.pi)
        fill_stroke(ctx, '#c9939b', 3, ln)
    if limp > 0.5:
        for k in (-1, 1):
            ctx.move_to(hx + 20 - 5, -40 + k * 5)
            ctx.line_to(hx + 20 + 5, -40 - k * 5)
        setc(ctx, '#151515')
        ctx.set_line_width(3)
        ctx.stroke()
    else:
        ctx.arc(hx + 22, -40, 5, 0, 2 * math.pi)
        setc(ctx, '#151515')
        ctx.fill()
        ctx.arc(hx + 20.5, -41.5, 1.6, 0, 2 * math.pi)
        setc(ctx, '#ffffff')
        ctx.fill()
    ctx.arc(hx + 51, -23, 4.5, 0, 2 * math.pi)
    setc(ctx, '#e39aa5')
    ctx.fill()
    for k in (-1, 0, 1):
        ctx.move_to(hx + 44, -22)
        ctx.line_to(hx + 66, -24 + k * 8)
    setc(ctx, ln)
    ctx.set_line_width(1.5)
    ctx.stroke()
    ctx.restore()


def _cloud(ctx, tail, ln=(0.3, 0.26, 0.3), speech=True):
    blobs = [(0, 0, 150, 96), (-104, -30, 70, 56), (-112, 34, 62, 50), (100, -36, 74, 58), (110, 30, 66, 52),
             (0, -64, 96, 54), (-6, 62, 96, 48)]
    if speech:      # a spoken boast: pointed tail toward the speaker
        poly(ctx, [(tail[0] * 40, tail[1] * 70), (tail[0] * 110, tail[1] * 60), (tail[0] * 120, tail[1] * 172)])
        fill_stroke(ctx, (1, 1, 1, 1), 5, ln)
    for bx, by, rx, ry in blobs:
        ellipse(ctx, bx, by, rx + 3.5, ry + 3.5)
        setc(ctx, ln)
        ctx.fill()
    for bx, by, rx, ry in blobs:
        ellipse(ctx, bx, by, rx, ry)
        setc(ctx, (1, 1, 1, 1))
        ctx.fill()
    if speech:
        poly(ctx, [(tail[0] * 44, tail[1] * 66), (tail[0] * 106, tail[1] * 58), (tail[0] * 118, tail[1] * 164)])
        setc(ctx, (1, 1, 1, 1))
        ctx.fill()


def _dog(ctx, x, y, s):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ln = (0.25, 0.2, 0.16)
    for lx in (-30, -16, 18, 32):
        ctx.rectangle(lx - 5, -30, 10, 30)
        fill_stroke(ctx, '#b98a5a', 2.5, ln)
    ellipse(ctx, 0, -42, 44, 20)
    fill_stroke(ctx, '#c79a68', 3, ln)
    ellipse(ctx, 46, -62, 20, 17)
    fill_stroke(ctx, '#c79a68', 3, ln)
    ellipse(ctx, 62, -56, 10, 8)
    fill_stroke(ctx, '#e3c8a0', 2.5, ln)
    poly(ctx, [(34, -72), (40, -92), (50, -74)])
    fill_stroke(ctx, '#8f6238', 2.5, ln)
    ctx.arc(50, -65, 3, 0, 2 * math.pi)
    setc(ctx, '#151515')
    ctx.fill()
    ctx.move_to(-42, -48)
    ctx.curve_to(-60, -60, -58, -78, -50, -82)
    setc(ctx, ln)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()


def brag(ctx, x, y, s=1.0, t=0.0, a=1.0, n=12, big=0.0, kind='dog', tail=(-1, 1)):
    """Kesar's boast in a bubble: n tally rats, or (big > 0) one rat swelling to the size of a dog / goat."""
    if a <= 0.02:
        return
    k = a * (1 + 0.18 * math.sin(min(a, 1) * math.pi))
    y = y + math.sin(t * 1.4) * 5 * s
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s * k, s * k)
    _cloud(ctx, tail)
    if big <= 0.01:
        cols = 6
        for i in range(n):
            rx = -112 + (i % cols) * 45
            ry = -34 + (i // cols) * 40
            rat47(ctx, rx, ry + 20, 0.3, t + i, face=-1)
        ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(54)
        txt = f'{n}!'
        te = ctx.text_extents(txt)
        ctx.move_to(-te.width / 2, 86)
        setc(ctx, '#b3411f')
        ctx.show_text(txt)
    else:
        if kind == 'dog':
            _dog(ctx, -78, 70, 1.0)
            rat47(ctx, 50, 70, lerp(0.5, 1.25, big), t, face=-1)
        else:
            rs = lerp(0.6, 1.5, big)
            rat47(ctx, 10, 78, rs, t, face=-1)
            # goat horns and beard on the giant rat
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            hx, hy = 10 - 34 * rs, 78 - 60 * rs
            for dx in (-8, 10):
                ctx.move_to(hx + dx * rs, hy)
                ctx.curve_to(hx + (dx + 4) * rs, hy - 30 * rs, hx + (dx + 22) * rs, hy - 40 * rs, hx + (dx + 34) * rs, hy - 30 * rs)
                setc(ctx, '#6b5540')
                ctx.set_line_width(7 * rs)
                ctx.stroke()
            ctx.move_to(10 - 62 * rs, 78 - 14 * rs)
            ctx.line_to(10 - 66 * rs, 78 + 6 * rs)
            setc(ctx, '#e8e4dc')
            ctx.set_line_width(8 * rs)
            ctx.stroke()
    ctx.restore()


def sfish(ctx, x, y, s=1.0, t=0.0, rot=0.0, bite=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    ln = (0.2, 0.22, 0.26)
    poly(ctx, [(-58, 0), (-92, -24), (-84, 0), (-92, 24)])
    fill_stroke(ctx, '#9fb0bd', 3, ln)
    ellipse(ctx, 0, 0, 64, 26)
    fill_stroke(ctx, '#c9d3da', 3, ln)
    ellipse(ctx, -4, 6, 46, 12)
    setc(ctx, (1, 1, 1, 0.45))
    ctx.fill()
    ctx.arc(40, -6, 5, 0, 2 * math.pi)
    setc(ctx, '#151515')
    ctx.fill()
    ctx.arc(26, 0, 22, -1.0, 1.0)
    setc(ctx, ln)
    ctx.set_line_width(2)
    ctx.stroke()
    if bite > 0:
        ctx.arc(-20, -24, 22 * bite, 0, 2 * math.pi)
        setc(ctx, '#f3ead8')
        ctx.fill()
    ctx.restore()


def streak(ctx, x, y, s=1.0, t=0.0, a=1.0, x0=0, y0=0):
    """Grey motion blur from (x0, y0) to (x, y)."""
    if a <= 0.01:
        return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(7):
        off = (k - 3) * 13 * s
        g = cairo.LinearGradient(x0, y0, x, y)
        g.add_color_stop_rgba(0, 0.72, 0.74, 0.78, 0)
        g.add_color_stop_rgba(1, 0.72, 0.74, 0.78, 0.6 * a)
        ctx.move_to(x0 + off * 0.6, y0 + off)
        ctx.line_to(x + off * 0.6, y + off)
        ctx.set_source(g)
        ctx.set_line_width(9 * s)
        ctx.stroke()


def puff(ctx, x, y, s=1.0, t=0.0, u=0.0):
    if u <= 0 or u >= 1:
        return
    rnd = random.Random(9)
    for k in range(9):
        an = math.pi + k * math.pi / 8
        r = (30 + 150 * u) * s
        ctx.new_sub_path()
        ellipse(ctx, x + math.cos(an) * r, y + math.sin(an) * r * 0.45, (34 - 10 * u) * s, (24 - 8 * u) * s)
        setc(ctx, (0.92, 0.86, 0.76, 0.75 * (1 - u)))
        ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(6):
        an = -math.pi * (0.15 + 0.14 * k)
        ctx.move_to(x + math.cos(an) * 70 * s, y - 40 * s + math.sin(an) * 70 * s)
        ctx.line_to(x + math.cos(an) * (110 + 60 * u) * s, y - 40 * s + math.sin(an) * (110 + 60 * u) * s)
    setc(ctx, (1, 0.95, 0.7, 1 - u))
    ctx.set_line_width(7 * s)
    ctx.stroke()


def sweat(ctx, x, y, s=1.0, t=0.0, a=1.0):
    if a <= 0.01:
        return
    u = (t * 0.7) % 1
    yy = y + u * 46 * s
    ctx.move_to(x, yy - 20 * s)
    ctx.curve_to(x + 13 * s, yy, x + 9 * s, yy + 13 * s, x, yy + 13 * s)
    ctx.curve_to(x - 9 * s, yy + 13 * s, x - 13 * s, yy, x, yy - 20 * s)
    fill_stroke(ctx, (0.62, 0.84, 1.0, a * (1 - u * 0.6)), 2.5 * s, (0.2, 0.35, 0.55, a * (1 - u * 0.6)))


def sparkle(ctx, x, y, s=1.0, t=0.0, a=1.0):
    if a <= 0.01:
        return
    for k, (dx, dy, r) in enumerate(((-64, -40, 17), (62, -52, 21), (84, 8, 12), (-84, 14, 12), (0, -90, 14))):
        p = 0.55 + 0.45 * math.sin(t * 5 + k * 1.7)
        rr = r * s * p
        cx_, cy_ = x + dx * s, y + dy * s
        ctx.move_to(cx_, cy_ - rr)
        for j in range(1, 8):
            an = -math.pi / 2 + j * math.pi / 4
            q = rr if j % 2 == 0 else rr * 0.3
            ctx.line_to(cx_ + math.cos(an) * q, cy_ + math.sin(an) * q)
        ctx.close_path()
        setc(ctx, (1, 0.95, 0.6, a * p))
        ctx.fill()


def sdrum(ctx, x=120, y=1720, s=1.05, t=0.0):
    A.drum(ctx, x, y, s)


def veil(ctx, x=0, y=0, s=1.0, t=0.0, a=0.5, col=(0.1, 0.08, 0.2)):
    ctx.rectangle(-400, 0, 1900, 2400)
    setc(ctx, (*col, a))
    ctx.fill()


PROPS.update(catx=catx, bwall=bwall, rat47=rat47, brag=brag, sfish=sfish, streak=streak, puff=puff, sweat=sweat,
             sparkle=sparkle, sdrum=sdrum, veil=veil)

# ================================================================ staging
BASE = dict(puddle_on=False, wet=0.3)
CS = 0.72
K_AT = (680, WTOP - 2)          # Kesar on the wall
G_AT = (935, WTOP - 2)          # Megh, far end of the wall
T_GR = (640, 1600)              # Tiger on the ground, looking up
M_GR = (520, 1625)              # Mithu
CARTX, CARTY, CSC = 330, 1830, 0.62
AMMA = (715, CARTY + 10)
FISH_AT = (CARTX + 150, CARTY - 200)       # fish hanging off the cart edge
RAT_AT = (FISH_AT[0] + 78, CARTY - 150)
SD = (150, 1700)                # small blue drum
G_EAT = (330, 1730)
COOL = (0.97, 1.0, 1.04)
WARM = (1.05, 0.99, 0.9)
GOLD = (1.08, 0.98, 0.84)
DUSK = (0.92, 0.86, 0.98)
WALLC = (760, 1380, 1.5)
KCL = (730, 1190, 2.5)
WALL = ('bwall', 0, 0, 1.0)
SDRUM = ('sdrum', SD[0], SD[1], 1.0)


def Ks(**k):
    k.setdefault('eye_open', 1.0)
    k.setdefault('look', (-0.5, 0.5))
    k.setdefault('smile', 0.6)
    return C('kesar', 'sit', *K_AT, CS, **k)


def Gs(pose='lick', **k):
    k.setdefault('eye_open', 0.5)
    k.setdefault('look', (0.3, 0.3))
    return C('megh', pose, *G_AT, CS, talk=0, **k)


def Tg(x=T_GR[0], y=T_GR[1], **k):
    k.setdefault('eye_open', 1.15)
    k.setdefault('look', (0.4, -0.8))
    k.setdefault('head_dy', -8)
    k.setdefault('smile', 0.5)
    return C('tiger', 'sit', x, y, CS, **k)


def Mg(x=M_GR[0], y=M_GR[1], **k):
    k.setdefault('eye_open', 1.2)
    k.setdefault('look', (0.6, -0.8))
    k.setdefault('head_dy', -8)
    return C('mithu', 'sit', x, y, CS, **k)


def BR(t0, t1=99, x=560, y=1010, s=1.0, **k):
    return ('brag', x, y, s, dict(a=lambda tl, d: smooth((tl - t0) / 0.35) * (1 - smooth((tl - t1) / 0.25)), tail=(1, 1), **k))


def cart(**k):
    k.setdefault('cover', 0.0)
    k.setdefault('fish', 0.7)
    return ('fishcart', CARTX, CARTY, CSC, k)


def amma(**k):
    k.setdefault('face', 1)
    return ('amma', AMMA[0], AMMA[1], CSC, k)


# ---- cold open
EP.shot('cold1', lines=['co1'], pre=0.4, post=0.3, music='playful', tint=WARM, **BASE, cam=move((690, 1150, 2.0), (680, 1140, 2.15)),
        props_back=[WALL, Ks(look=(-0.3, 0.3), paw_raise=0.8, head_dy=-8, brows=0.3)],
        props_front=[('brag', 560, 1010, 1.0, dict(tail=(1, 1), kind='goat', a=lambda tl, d: smooth((tl - 0.6) / 0.35),
                                                  big=lambda tl, d: smooth((tl - 1.2) / 1.6)))])
CRX = lambda tl, d: float(np.interp(tl, [at('co2', 0.5), at('co2', 0.75), at('co2', 1.0)], [DRAIN[0], DRAIN[0] - 110, DRAIN[0] - 120]))
EP.shot('cold2', lines=['co2'], pre=0.3, post=0.3, tod='sunset', music='tension', tint=GOLD, fade=True, **BASE,
        cam=move((800, 1380, 1.7), (840, 1430, 2.5)),
        props_back=[WALL, ('rat47', CRX, DRAIN[1] + 12, 0.85, dict(face=-1, run=lambda tl, d: 1.0 if at('co2', 0.5) < tl < at('co2', 0.75) else 0.0,
                                                                   show=lambda tl, d: 1 if tl > at('co2', 0.48) else 0))])
EP.shot('cliffhanger', lines=['co3'], pre=0.3, post=1.2, tod='sunset', tint=GOLD, **BASE, cam=move((760, 1400, 1.6), (735, 1230, 2.3)),
        props_back=[WALL, Ks(look=(-0.6, 0.6), smile=0.0, brows=-0.4, eye_open=1.25), Tg(872, 1640, look=(-0.2, -0.8), smile=0.6), Mg(968, 1690, look=(-0.6, -0.8)),
                    ('sweat', K_AT[0] + 78, K_AT[1] - 240, 1.0, dict(a=lambda tl, d: smooth((tl - at('co3', 0.9)) / 0.4)))])
intro_slot(EP, tint=WARM, **BASE, props_back=[WALL, SDRUM])

# ---- morning: the boasting
EP.shot('title', dur=4.4, cam=move((700, 1300, 1.2), (740, 1330, 1.45)), music='intro', tint=WARM, **BASE,
        props_back=[WALL, SDRUM, Gs(), Ks(talk=0, mouth=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 9), paw_raise=0.6), Tg(), Mg()])

EP.shot('intro', lines=['n1'], pre=0.3, post=0.3, tint=WARM, **BASE,
        cam=move((740, 1330, 1.45), (735, 1280, 1.9)),
        props_back=[WALL, Gs(), Ks(talk=0, mouth=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 9),
                                   paw_raise=lambda tl, d: 0.5 + 0.4 * math.sin(tl * 2.2), head_dy=-6), Tg(), Mg()])

EP.shot('twelve', lines=['k1', 'k1b'], pre=0.2, gap=0.3, post=0.4, tint=WARM, **BASE, sfx=[(0.5, 'pop'), (AT('k1b', 0.2), 'pop')],
        cam=move((690, 1150, 2.0), (680, 1140, 2.15)),
        props_back=[WALL, Ks(look=(-0.3, 0.3), paw_raise=0.8, head_dy=-8, brows=0.3)],
        props_front=[('brag', 560, 1010, 1.0, dict(tail=(1, 1), n=12,
                                                  a=lambda tl, d: smooth((tl - 0.5) / 0.35) * (1 - smooth((tl - at('k1b') + 0.3) / 0.25)))),
                     ('brag', 560, 1010, 1.0, dict(tail=(1, 1), kind='dog',
                                                  a=lambda tl, d: smooth((tl - at('k1b')) / 0.35),
                                                  big=lambda tl, d: smooth((tl - at('k1b', 0.2)) / 1.4)))])

EP.shot('ooh', lines=['m1'], pre=0.2, post=0.3, tint=WARM, **BASE,
        cam=move((575, 1500, 2.5), (580, 1495, 2.65)),
        props_back=[WALL, Tg(), Mg(eye_open=1.35, brows=-0.5), ('sparkle', M_GR[0], M_GR[1] - 150, 0.8)])

EP.shot('best', lines=['k2'], pre=0.2, post=0.4, tint=WARM, **BASE,
        cam=move(WALLC, (750, 1330, 1.75)),
        props_back=[WALL, Gs(), Ks(look=(0.0, -0.4), eye_open=0.35, head_dy=-12, paw_raise=0.9, smile=0.9, tilt=0.06),
                    Tg(), Mg()])

EP.shot('shine', lines=['n2'], pre=0.2, post=0.2, tint=WARM, **BASE, sfx=[(0.6, 'chime'), (AT('n2', 0.8), 'pop')],
        cam=move((640, 1330, 1.9), (650, 1320, 1.75), 2.5, 6.0),
        props_back=[WALL, Ks(talk=0, mouth=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 9), paw_raise=0.7),
                    Tg(eye_open=1.3), ('sparkle', T_GR[0], T_GR[1] - 150, 0.85, dict(a=lambda tl, d: 1 - smooth((tl - at('n2', 0.5)) / 0.5)))],
        props_front=[('veil', 0, 0, 1.0, dict(a=lambda tl, d: 0.18 * smooth((tl - at('n2', 0.42)) / 0.4), col=(0.9, 0.5, 0.2))),
                     ('brag', 470, 1180, 0.62, dict(tail=(1, 1), n=15, a=lambda tl, d: smooth((tl - at('n2', 0.78)) / 0.35)))])

EP.shot('goat', lines=['n2b'], pre=0.1, post=0.4, tint=COOL, **BASE, sfx=[(AT('n2b', 0.55), 'pop')],
        cam=move((690, 1150, 2.0), (680, 1140, 2.15)),
        props_back=[WALL, Ks(talk=0, mouth=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 9), look=(-0.3, 0.3), paw_raise=0.8, head_dy=-8)],
        props_front=[('brag', 560, 1010, 1.0, dict(tail=(1, 1), kind='goat', a=lambda tl, d: smooth((tl - 0.4) / 0.35),
                                                  big=lambda tl, d: smooth((tl - at('n2b', 0.4)) / 1.6)))])

EP.shot('megh', lines=['n3'], pre=0.3, post=0.5, tint=COOL, **BASE,
        cam=move((700, 1340, 1.6), (900, 1200, 2.5), 0.5, 5.5),
        props_back=[WALL, Gs(), Ks(talk=0, mouth=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 9), paw_raise=0.6), Tg(), Mg()])

# ---- on the drum
TD = dict(look=(0.8, 0.05))
EP.shot('amazing', lines=['t1', 'w1'], pre=0.3, gap=0.7, post=0.6, tint=WARM, **BASE,
        cam=move(G.TWO, (318, 1335, 2.2)),
        props_back=[G.DRUM],
        actors=[G.T(smile=0.8, eye=1.2), G.Wk(eye=lambda tl, d: 0.3 + 0.35 * smooth((tl - at('w1')) / 0.6), smile=0.8)])

# ---- evening: the real rat
RX = lambda tl, d: float(np.interp(tl, [at('n5', 0.05), at('n5', 0.3), at('n5', 1.0)], [DRAIN[0], DRAIN[0] - 110, DRAIN[0] - 120]))
EP.shot('evening', lines=['n4'], pre=0.4, post=0.4, tod='sunset', music='tension', tint=GOLD, fade=True, **BASE,
        cam=move((560, 1380, 1.1), (580, 1420, 1.22)),
        props_back=[WALL, SDRUM, Gs(), Ks(look=(-0.5, 0.2)), cart(), amma(), Tg(872, 1640, look=(-0.3, 0.0), head_dy=0),
                    Mg(968, 1690, look=(-0.3, 0.0), head_dy=0)])

EP.shot('rat', lines=['n5'], pre=0.3, post=0.3, tod='sunset', tint=GOLD, **BASE, sfx=[(AT('n5', 0.1), 'squeak')],
        cam=move((860, 1420, 2.2), (840, 1430, 2.6)),
        props_back=[WALL, ('rat47', RX, DRAIN[1] + 12, 0.85, dict(face=-1, run=lambda tl, d: 1.0 if at('n5', 0.05) < tl < at('n5', 0.3) else 0.0))])

RUNX = lambda tl, d: lerp(DRAIN[0] - 120, RAT_AT[0], smooth((tl - 0.3) / (at('n5b', 0.9) - 0.3)))
RUNY = lambda tl, d: lerp(DRAIN[1] + 12, RAT_AT[1] + 150, smooth((tl - 0.3) / (at('n5b', 0.9) - 0.3)))
EP.shot('dash', lines=['n5b'], pre=0.2, post=0.2, tod='sunset', tint=GOLD, **BASE, sfx=[(0.3, 'footsteps')],
        cam=FnCam(lambda tl, d: (lerp(820, 560, smooth(tl / d)), lerp(1440, 1520, smooth(tl / d)), 1.45)),
        props_back=[WALL, Gs(pose='sit', eye_open=1.0, look=(-0.8, 0.5)), Ks(look=(-0.6, 0.6), smile=0.0, brows=-0.3),
                    cart(), amma(), ('sfish', *FISH_AT, 0.55, dict(rot=1.2)),
                    Tg(872, 1640, look=(-0.8, 0.2), head_dy=0, smile=0.0), Mg(968, 1690, look=(-0.8, 0.2), head_dy=0),
                    ('rat47', RUNX, RUNY, 0.8, dict(face=-1, run=1.0))])

EP.shot('getit', lines=['m2'], pre=0.1, post=0.2, tod='sunset', tint=GOLD, **BASE,
        cam=move((800, 1330, 1.6), (795, 1330, 1.7), shake=0.2),
        props_back=[WALL, Ks(look=(-0.6, 0.6), smile=0.0, brows=-0.4, eye_open=1.2),
                    Tg(872, 1640, look=(-0.2, -0.8), smile=0.6),
                    Mg(968, lambda tl, d: 1690 - abs(math.sin(tl * 9)) * 26, look=(-0.6, -0.8), eye_open=1.35, fur_spiky=0.5)])

_s3 = lambda f: at('n6', f)
EP.shot('stand', lines=['n6'], pre=0.2, post=0.3, tod='sunset', tint=GOLD, **BASE,
        cam=move((720, 1200, 2.2), (720, 1195, 2.4)),
        props_back=[WALL,
                    Ks(smile=0.0, brows=-0.4, look=(-0.6, 0.6), show=lambda tl, d: 1 if (tl < _s3(0.08) or tl >= _s3(0.72)) else 0,
                       eye_open=lambda tl, d: 1.2 if tl < _s3(0.72) else 0.5, tilt=lambda tl, d: 0.0 if tl < _s3(0.72) else 0.05),
                    C('kesar', 'walk', K_AT[0], K_AT[1], CS, face=-1, phase=0.0, tail_up=0.3, eye_open=1.25, talk=0,
                      head_down=lambda tl, d: 0.55 * smooth((tl - _s3(0.3)) / 0.5),
                      show=lambda tl, d: 1 if _s3(0.08) <= tl < _s3(0.72) else 0),
                    ('sweat', K_AT[0] + 78, K_AT[1] - 240, 1.0, dict(a=lambda tl, d: smooth((tl - _s3(0.45)) / 0.4)))])

EP.shot('excuse', lines=['k3'], pre=0.3, post=0.4, tod='sunset', tint=GOLD, music='playful', **BASE,
        cam=move(KCL, (735, 1195, 2.65)),
        props_back=[WALL, Ks(smile=0.2, look=lambda tl, d: (0.8, -0.3) if tl < at('k3', 0.45) else (0.7, 0.2), eye_open=0.6, tilt=0.07,
                             paw_raise=lambda tl, d: 0.7 * smooth((tl - at('k3', 0.4)) / 0.4), head_dy=-6),
                    ('sweat', K_AT[0] + 78, K_AT[1] - 240, 1.0)])

EP.shot('steal', lines=['n7'], pre=0.2, post=0.2, tod='sunset', tint=GOLD, **BASE,
        cam=move((FISH_AT[0] + 30, CARTY - 190, 2.4), (FISH_AT[0] + 30, CARTY - 190, 2.7)),
        props_back=[cart(), amma(worry=0.6),
                    ('sfish', lambda tl, d: FISH_AT[0] + 4 * math.sin(tl * 16), lambda tl, d: FISH_AT[1] + 10 * smooth(tl / 3), 0.55, dict(rot=1.2)),
                    ('rat47', *RAT_AT, 0.8, dict(face=-1, tug=1.0, rot=-0.5))])

# the leap
LT = lambda: at('n8', 0.36)                      # take-off
LD = 0.55                                        # flight time
LAND = (RAT_AT[0] + 30, CARTY + 20)


def _lu(tl):
    return min(max((tl - LT()) / LD, 0), 1)


LX = lambda tl, d: lerp(G_AT[0], LAND[0], _lu(tl))
LY = lambda tl, d: lerp(G_AT[1], LAND[1], _lu(tl) ** 1.6) - math.sin(_lu(tl) * math.pi) * 150
EP.shot('blur', lines=['n8'], pre=0.3, post=0.5, tod='sunset', tint=GOLD, **BASE,
        sfx=[(lambda: LT(), 'whoosh'), (AT('n8', 0.62), 'thud'), (AT('n8', 0.88), 'squeak')],
        cam=FnCam(lambda tl, d: (lerp(800, 600, smooth((tl - LT()) / 0.6)), lerp(1380, 1560, smooth((tl - LT()) / 0.6)),
                                 lerp(1.25, 1.5, smooth((tl - LT()) / 0.6))), shake=0.0),
        props_back=[WALL, Ks(smile=0.0, look=(-0.7, 0.6), eye_open=1.3, brows=-0.5),
                    Gs(pose='sit', eye_open=1.0, look=(-0.8, 0.6), show=lambda tl, d: 1 if tl < LT() else 0),
                    cart(), amma(worry=0.6), ('sfish', FISH_AT[0], FISH_AT[1] + 10, 0.55, dict(rot=1.2)),
                    ('rat47', *RAT_AT, 0.8, dict(face=-1, tug=1.0, rot=-0.5, show=lambda tl, d: 1 if tl < LT() + LD else 0)),
                    Tg(872, 1640, look=(-0.8, 0.2), head_dy=0, smile=0.0, eye_open=1.3), Mg(968, 1690, look=(-0.8, 0.2), head_dy=0),
                    ('streak', LX, lambda tl, d: LY(tl, d) - 60, 1.0,
                     dict(x0=G_AT[0], y0=G_AT[1] - 90, a=lambda tl, d: (1 - smooth((tl - LT() - LD) / 0.5)) if tl >= LT() else 0)),
                    C('megh', 'walk', LX, LY, CS, face=-1, run=1, talk=0, phase=lambda tl, d: tl * 16, tail_up=0.8, eye_open=1.0,
                      show=lambda tl, d: 1 if LT() <= tl < LT() + LD else 0),
                    C('megh', 'walk', LAND[0], LAND[1], CS, face=-1, talk=0, phase=0.0, head_down=0.9, tail_up=0.9, eye_open=0.8,
                      show=lambda tl, d: 1 if tl >= LT() + LD else 0),
                    ('puff', LAND[0] - 40, LAND[1], 1.0, dict(u=lambda tl, d: (tl - LT() - LD) / 0.7))])

# trot back with the rat, drop it for Amma
TX0, TX1 = 330, 565
GTX = lambda tl, d: lerp(TX0, TX1, smooth((tl - 0.2) / (at('n9', 0.95) - 0.2)))
GY = CARTY + 60
EP.shot('trot', lines=['n9'], pre=0.2, post=0.2, tod='sunset', tint=GOLD, music='triumph', **BASE, sfx=[(0.3, 'footsteps'), (2.4, 'footsteps')],
        cam=move((480, 1620, 1.6), (540, 1630, 1.75)),
        props_back=[cart(), amma(face=-1), ('sfish', FISH_AT[0], FISH_AT[1] + 10, 0.55, dict(rot=1.2)),
                    C('megh', 'walk', GTX, GY, CS, face=1, talk=0, phase=lambda tl, d: GTX(tl, d) * 0.045, tail_up=1.0, eye_open=0.8),
                    ('rat47', lambda tl, d: GTX(tl, d) + 88, GY - 92, 0.62, dict(face=1, limp=1.0, rot=1.25))])

DROP = lambda: at('n9b', 0.04)
HOME = lambda: at('n9b', 0.14)                 # the rat scampers off
CLAP = lambda: at('n9b', 0.45)
GIVE = lambda: at('n9b', 0.72)
EP.shot('amma', lines=['n9b'], pre=0.2, post=0.5, tod='sunset', tint=GOLD, **BASE,
        sfx=[(lambda: DROP() + 0.25, 'tap'), (lambda: CLAP(), 'clap'), (lambda: GIVE() + 0.9, 'chime')],
        cam=move((600, 1600, 1.55), (615, 1610, 1.7)),
        props_back=[cart(),
                    ('amma', AMMA[0], AMMA[1], CSC,
                     dict(face=-1, laugh=lambda tl, d: 1.0 if tl > CLAP() else 0.0,
                          hand=lambda tl, d: ((95, -300) if tl < CLAP() else
                                              ((95 + 16 * math.sin(tl * 23), -330) if tl < GIVE() else
                                               (lerp(95, 150, smooth((tl - GIVE()) / 0.8)), lerp(-330, -200, smooth((tl - GIVE()) / 0.8))))))),
                    ('sfish', FISH_AT[0], FISH_AT[1] + 10, 0.55, dict(rot=1.2, show=lambda tl, d: 1 if tl < GIVE() else 0)),
                    C('megh', 'sit', TX1, GY, CS, flip=1, talk=0, look=(-0.3, -0.7), head_dy=-6, eye_open=1.0, smile=0.3),
                    ('rat47', lambda tl, d: TX1 + 100 + 420 * max(0.0, tl - HOME()), lambda tl, d: lerp(GY - 96, GY + 16, smooth((tl - DROP()) / 0.3)), 0.62,
                     dict(face=1, limp=lambda tl, d: 1.0 if tl < HOME() else 0.0, run=lambda tl, d: 1.0 if tl >= HOME() else 0.0,
                          rot=lambda tl, d: lerp(1.25, 0.0, smooth((tl - DROP()) / 0.3)))),
                    ('sfish', lambda tl, d: lerp(AMMA[0] - 60, TX1 + 10, smooth((tl - GIVE() - 0.8) / 0.6)),
                     lambda tl, d: lerp(AMMA[1] - 130, GY + 14, smooth((tl - GIVE() - 0.8) / 0.6) ** 2), 0.55,
                     dict(rot=0.2, show=lambda tl, d: 1 if tl >= GIVE() + 0.5 else 0))])

EP.shot('eat', lines=['n10'], pre=0.3, post=0.5, tod='dusk', tint=DUSK, music='calm', **BASE, sfx=[(0.3, 'footsteps')],
        cam=move((330, 1600, 1.9), (300, 1620, 2.3)),
        props_back=[SDRUM,
                    C('megh', 'walk', lin(760, G_EAT[0], 0.0, 3.2), G_EAT[1], CS, face=-1, talk=0, phase=lambda tl, d: tl * 6,
                      tail_up=0.9, eye_open=0.8, show=lambda tl, d: 1 if tl < 3.2 else 0),
                    ('sfish', lambda tl, d: lerp(760, G_EAT[0], min(tl / 3.2, 1)) - 100, lambda tl, d: G_EAT[1] - 92 if tl < 3.2 else G_EAT[1] - 4,
                     0.5, dict(rot=lambda tl, d: 0.1 if tl < 3.2 else 0.0, bite=lambda tl, d: smooth((tl - 4.5) / 4))),
                    C('megh', 'eat', G_EAT[0], G_EAT[1], CS, face=-1, talk=0, eye_open=0.5, show=lambda tl, d: 1 if tl >= 3.2 else 0)])

CUT = lambda: at('n11', 0.62)
EP.shot('look', lines=['n11'], pre=0.2, post=0.4, tod='dusk', tint=DUSK, **BASE,
        cam=FnCam(lambda tl, d: (730, 1195, 2.4 + 0.02 * tl) if tl < CUT() else (440, 1600, 1.75 + 0.02 * tl)),
        props_back=[WALL, C('kesar', 'lick', *K_AT, CS, talk=0, look=(0.6, 0.3)), ('sweat', K_AT[0] + 78, K_AT[1] - 240, 1.0),
                    SDRUM, ('sfish', G_EAT[0] - 100, G_EAT[1] - 4, 0.5, dict(bite=0.6)),
                    C('megh', 'eat', G_EAT[0], G_EAT[1], CS, face=-1, talk=0, eye_open=0.5),
                    Tg(580, 1740, look=(-0.8, 0.1), head_dy=0, smile=0.2, flip=0)])

EP.shot('ask', lines=['t2', 'g1'], pre=0.2, gap=0.9, post=0.6, tod='dusk', tint=DUSK, **BASE,
        cam=move((440, 1600, 1.9), (420, 1610, 2.15)),
        props_back=[SDRUM, ('sfish', G_EAT[0] - 100, G_EAT[1] - 4, 0.5, dict(bite=0.8)),
                    C('megh', 'eat', G_EAT[0], G_EAT[1], CS, face=-1, talk=0, eye_open=0.5, show=lambda tl, d: 1 if tl < at('g1', 0, -0.6) else 0),
                    C('megh', 'sit', G_EAT[0] + 20, G_EAT[1], CS, look=(0.7, -0.1), eye_open=0.8, smile=0.4,
                      head_dy=lambda tl, d: -10 * math.sin(min(max((tl - at('g1', 0, -0.4)) / 0.7, 0), 1) * math.pi),
                      tilt=lambda tl, d: 0.08 * smooth((tl - at('g1', 0, -0.4)) / 0.5),
                      show=lambda tl, d: 1 if tl >= at('g1', 0, -0.6) else 0),
                    Tg(580, 1740, look=(-0.8, 0.0), head_dy=0, smile=0.3, tilt=-0.06)])

# ---- later, on the drum
LATER = dict(tod='dusk', tint=DUSK, **BASE, props_back=[G.DRUM])
EP.shot('later', lines=['t3', 'w2'], pre=0.5, gap=0.5, post=0.4, fade=True, cam=move(G.TWO, (318, 1335, 2.2)), **LATER,
        actors=[G.T(smile=0.0, brows=-0.4, tilt=0.06), G.Wk(eye=0.6, smile=0.5)])
EP.shot('looking', lines=['t4'], pre=0.3, post=0.4, music='home', cam=move(G.TCLOSE, (G.TCLOSE[0], G.TCLOSE[1] - 4, G.TCLOSE[2] * 1.08)), **LATER,
        actors=[G.T(look=ease_look((0.7, 0.0), (0.1, 0.7), 0.6, 1.4), eye=0.95, brows=-0.8, smile=-0.6), G.Wk(eye=0.6)])
EP.shot('fly', lines=['w3'], pre=0.3, post=0.6, cam=move(G.WCLOSE, (322, 1370, 2.4)), **LATER,
        actors=[G.T(brows=-0.4), G.Wk(eye=0.6, smile=0.7, head_lift=0.45)])
EP.shot('maybe', lines=['t5'], pre=0.3, post=0.7, cam=move((318, 1335, 2.2), G.TWO), **LATER,
        actors=[G.T(look=ease_look((0.8, 0.05), (0.6, -0.5), 0.5, 1.2), brows=-0.6, smile=0.3), G.Wk(eye=0.55, smile=0.9, head_lift=0.4)])
# ---- Tiger, to the children
EP.shot('quiet_one', lines=['t6'], pre=0.5, post=4.2, cam=move((318, 1335, 2.3), G.TWO), music='playful', **LATER,
        actors=[G.T(look=EYES, smile=0.9, brows=-0.2, tail=0.7), G.Wk(eye=0.5, smile=0.9, head_lift=0.35)])
story_end(EP, 't6')
# ---- the closing card
EP.shot('end', lines=['w4'], pre=1.0, post=3.5, tod='dusk', tint=DUSK, music='wise', **BASE,
        cam=move((440, 1600, 1.9), (520, 1500, 1.3)),
        props_back=[WALL, C('kesar', 'curl', K_AT[0], K_AT[1], CS, talk=0, eye_open=0.0),
                    SDRUM, ('sfish', G_EAT[0] - 100, G_EAT[1] - 4, 0.5, dict(bite=1.0)),
                    C('megh', 'curl', G_EAT[0] + 10, G_EAT[1], CS, talk=0, eye_open=0.0, smile=0.7),
                    Tg(580, 1740, look=(-0.6, 0.1), head_dy=0, smile=0.6)])
soften(EP, 'look', 'shine', 'trot')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('ooh', 'best', 'amazing', 'eat'), hold={'quiet_one': 2.2, 'end': 1.8})
