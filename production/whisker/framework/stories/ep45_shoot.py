"""Episode 45: Help! My Paws Did It Again! (was: A Tree That Fills the Arms Grows from a Tiny Shoot) (habits). Remade
2026-12-22 like season 2: a scratched basket, a tomato, and two paws that learn a new way. Voices: ElevenLabs.
Episode-specific pieces live in this file:
- set 'walltop': the top of the back wall seen from the alley side, with Whisker's polished path (shine= 0..1) running
  to the sunny corner (late= adds a sunset wash). Cats stand on it at y = YW.
- cat(): any cat as a prop (flip, rear-up rot for scratching, lip-sync, alpha for ghosts).
- props: tokri (Amma's ground fish basket: shred=, new=), beam (old scratching post: patch=, web=, paws=) + tstep
  (tailor's step and door), shreds, scratchfx, tomato, splat, bang (!), daytxt (screen-space day label), route (dashed
  arrows), sunpool.
- voice 'amma' (hf_alpha, lower), sounds scr (claws on wicker/wood), splat.
- lt(line, k): lazy line-synced local time; sfx times may be callables (resolved in EP.build).
Loads ep34_goodday.py (Tiger's kinked tail, chirp / chime / pop, no stock front drum) and ep13_rules.py (Amma, cart)."""
import math, random, os, importlib.util
import cairo
import numpy as np
import whisker.art as A
import whisker.engine as E
import whisker.score as SC
from whisker import voices as VO
from whisker.engine import *
from whisker.remake import *


def _lib(name):
    sp = importlib.util.spec_from_file_location(name, os.path.join(os.path.dirname(os.path.abspath(__file__)), name + '.py'))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


G = _lib('ep34_goodday')       # patches: kinked tail, no stock front drum, chime/chirp/pop sounds
R13 = _lib('ep13_rules')       # registers amma, fishcart

VO.VOICES['amma'] = dict(voice='hf_alpha', speed=1.0, pitch=0.9, formant='preserved',
                         eq='highpass=f=90,equalizer=f=320:t=q:w=1:g=2,equalizer=f=2800:t=q:w=1.2:g=2', gain_db=1)
E.CAST['amma'] = dict(pal=None, voice='amma', size=1, sub='#ffe9c9')




EP = Episode(
    id='ep45', title='Help! My Paws Did It Again!',
    nugget='Tip, tap, tip. Where are your paws taking you?',
    source='Tao Te Ching, chapter 64', tod='morning', rain=False, seed=45, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', "[playfully] Scritch. Scratch. Scritch. [whispers] Every single morning, somebody scratched up Amma's fish basket."),
    ('co2', 'tiger', "[whispers] It wasn't me. [small voice] It was my paws."),
    ('a0', 'amma', "[angry] Who is scratching my basket? [determined] Today, I am going to catch you!"),
    ('n1', 'narrator', '[warmly] Up on the back wall, there was a tiny little path.'),
    ('n2', 'narrator', '[whispers] It was smooth. It was shiny. And it was just as wide as one cat.'),
    ('t1', 'tiger', '[curious] Who made that?'),
    ('w1a', 'whisker', '[proudly] I did.'),
    ('w1b', 'whisker', '[softly] I go to the sunny corner, every morning. Tip, tap, tip, tap. [warmly] For eleven years.'),
    ('t2', 'tiger', "[laughing] You didn't make it! You only walked!"),
    ('w2', 'whisker', '[chuckles] I know. It was a big surprise to me, too.'),
    ('n3', 'narrator', '[playfully] And the next morning... [surprised] oh dear. Somebody was shouting.'),
    ('a1', 'amma', '[angry] Again! Every day! Every single day, this one!'),
    ('n4', 'narrator', '[gasps] Amma held up her fish basket. [amused] One side was all spaghetti.'),
    ('n5', 'narrator', '[playfully] Because every morning, Tiger trotted past. And every morning... scritch, scratch, scritch.'),
    ('n6', 'narrator', "[whispers] He didn't even decide to do it. [amused] His paws just went."),
    ('t3', 'tiger', "[crying] I don't mean to, Whisker! It's my paws! [small voice] They did it again."),
    ('w3a', 'whisker', '[gently] Show me those paws. [warmly] Hmm. Very nice paws.'),
    ('w3b', 'whisker', '[softly] They have been that way so many times, little one. They could do it with their eyes shut. [amused] Just like mine.'),
    ('t4', 'tiger', '[small voice] Can I un-walk it?'),
    ('w4', 'whisker', '[softly] I never found out how. [warmly] But I do know how to make a new one.'),
    ('n7', 'narrator', "[whispers] And there, by the tailor's step, was an old wooden post. Nobody ever scratched it."),
    ('tp', 'tiger', '[thinking] So... not the basket. [excited] Left! To the post! And scratch there!'),
    ('w5b', 'whisker', "[chuckles] Your paws won't like it. [warmly] Not at first."),
    ('n8', 'narrator', '[playfully] On the first day, Tiger forgot. Scritch, scratch... [shouting] Splat! [laughing] A tomato!'),
    ('n9', 'narrator', '[playfully] On the second day, he remembered. [amused] In the middle.'),
    ('n10a', 'narrator', '[whispers] On the third day, he stopped. His paws went twitch, twitch, twitch. [excited] And he turned left!'),
    ('n10b', 'narrator', '[amused] The post was hard. The post was boring. [softly] It felt all wrong.'),
    ('n11', 'narrator', '[warmly] But he came back on the fourth day. And the fifth. [excited] And the twentieth!'),
    ('n12a', 'narrator', '[softly] And then, one morning, Tiger was having a lovely long scratch. [surprised] And he stopped. He was at the post!'),
    ('t5', 'tiger', '[astonished] Whisker! My paws did it again! [laughing] They did the good one!'),
    ('n13', 'narrator', '[whispers] And on the old wood, there was a little shiny patch. [softly] Just as wide as two small paws.'),
    ('n14', 'narrator', '[happily] And along came Amma, with a brand new basket. [warmly] And a fish head, for somebody with very good paws.'),
    ('t6', 'tiger', "[curious] What do your paws do, all by themselves? [playfully] Mine go tip, tap, tip. [giggles] Oh! They're taking me to breakfast!"),
    ('w6', 'whisker', "[amused] Mine go to sleep, all by themselves. [sleepily] They're doing it... now."),
])

# ================================================================ sounds
_sfx0 = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR = SC.SR
    r = self.rng
    if name.startswith('scr'):          # scr or scr:N  (N rasps)
        n = int(name[4:]) if ':' in name else 3
        tt = 0.0
        for k in range(n):
            dur = r.uniform(0.16, 0.24)
            m = int(dur * SR); tm = np.arange(m) / SR
            w = r.standard_normal(m)
            band = SC.lp(w, 3800) - SC.lp(w, 900)
            grit = 0.55 + 0.45 * np.sign(np.sin(2 * np.pi * r.uniform(70, 110) * tm))
            self.add(self.sfx, t + tt, band * grit * np.sin(np.pi * tm / dur) ** 0.8, 0.085)
            tt += dur + r.uniform(0.07, 0.14)
    elif name == 'splat':
        m = int(0.45 * SR); tm = np.arange(m) / SR
        s = SC.lp(r.standard_normal(m), 1500) * np.exp(-tm * 16) * 1.5 + np.sin(2 * np.pi * (140 - 70 * tm) * tm) * np.exp(-tm * 20)
        self.add(self.sfx, t, s, 0.26)
    else:
        _sfx0(self, t, name)


SC.Mix.sfx_at = _sfx

# ================================================================ helpers
lin, sm = G.lin, G.sm
_LT = {}


def lt(lid, k=0.0):
    """Local time (inside its shot) of a point k (0..1) through a voice line. Call it at render time."""
    if lid not in _LT:
        s = next(s for s in EP.shots if lid in s.line_ids)
        _LT[lid] = (EP.L[lid]['at'] - s.start, EP.L[lid]['dur'])
    a, d = _LT[lid]
    return a + k * d


_build0 = EP.build


def _build():
    r = _build0()
    for s in EP.shots:
        s.sfx = [((t() if callable(t) else t), n) for t, n in s.sfx]
    return r


EP.build = _build


def cat(ctx, x, y, s=1.0, t=0.0, char='tiger', pose='sit', flip=0, rot=0.0, talk=1, phase=None, alpha=1.0, **kw):
    """A cat as a prop. Walk pose always faces right; flip=1 mirrors it. rot (walk pose) rears the cat up on its hind feet."""
    if alpha <= 0.01:
        return
    P = E.CAST[char]['pal']
    s2 = s * E.CAST[char]['size']
    if talk:
        kw['mouth'] = max(kw.get('mouth', 0.0), EP.mouth(char, t))
    if 'eye_open' in kw:
        kw['eye_open'] = kw['eye_open'] * E.blink(t, sum(map(ord, char)) % 7 * 0.37)
    if alpha < 0.99:
        ctx.push_group()
    ctx.save()
    ctx.translate(x, y)
    if flip:
        ctx.scale(-1, 1)
    if rot:
        ctx.translate(-60 * s2, 0); ctx.rotate(rot); ctx.translate(60 * s2, 0)
    ctx.translate(-x, -y)
    seed = (sum(map(ord, char)) % 10) * 0.7
    if pose == 'sit':
        cat_sit(ctx, P, x, y, s2, t + seed, **E._only(cat_sit, kw))
    elif pose == 'curl':
        cat_curl(ctx, P, x, y, s2, t + seed, **E._only(cat_curl, kw))
    else:
        cat_walk(ctx, P, x, y, s2, t, phase=t * 7 if phase is None else phase, face=1, **E._only(cat_walk, kw))
    ctx.restore()
    if alpha < 0.99:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(alpha)


def C(char, pose, x, y, sc, **kw):
    return ('cat', x, y, sc, dict(char=char, pose=pose, **kw))


# ================================================================ set: the top of the back wall
WY0, WY1 = 1345, 1500          # far and near edge of the wall top
YW = 1462                      # where cats stand
PATH_Y = 1436
XC = 1800                      # the sunny corner (a taller wall starts here)
_HOUSES = None


def _houses():
    global _HOUSES
    if _HOUSES is None:
        rnd = random.Random(45)
        cols = ['#e9c9a0', '#d9b8c4', '#b9d3cf', '#e6d6a8', '#c9c4e0', '#e3b596', '#bcd0b0']
        out = []
        for layer, (base, hmin, hmax) in enumerate(((1385, 330, 700), (1385, 150, 430))):
            x = -700
            while x < 3000:
                w = rnd.uniform(170, 330)
                h = rnd.uniform(hmin, hmax)
                wins = [(rnd.uniform(0.12, 0.7), rnd.uniform(0.12, 0.75)) for _ in range(rnd.randint(1, 3))]
                out.append((layer, x, base - h, w, h, rnd.choice(cols), wins, rnd.random()))
                x += w - 6
        _HOUSES = out
    return _HOUSES


def walltop(ctx, t, tod='morning', shine=1.0, late=0.0):
    ctx.save()
    ctx.identity_matrix()
    E.sky(ctx, t, tod)
    ctx.restore()
    ln = (0.24, 0.14, 0.12)
    # far houses, two layers, hazy
    for layer, x, y, w, h, col, wins, r in _houses():
        haze = 0.55 if layer == 0 else 0.25
        c = A.hexc(col)
        c = tuple(lerp(c[i], (1.0, 0.95, 0.86)[i], haze) for i in range(3))
        ctx.rectangle(x, y, w, h + 20)
        setc(ctx, (*c, 1))
        ctx.fill()
        ctx.rectangle(x - 6, y - 10, w + 12, 12)
        setc(ctx, (c[0] * 0.86, c[1] * 0.84, c[2] * 0.84, 1))
        ctx.fill()
        for (u, v) in wins:
            ctx.rectangle(x + u * w, y + 30 + v * (h - 120), 34, 50)
            setc(ctx, (0.36, 0.42, 0.5, 0.55 - 0.25 * (1 - layer)))
            ctx.fill()
        if r > 0.7 and layer == 1:                      # water tank
            ctx.rectangle(x + w * 0.3, y - 60, 70, 50)
            setc(ctx, (0.25, 0.25, 0.3, 0.5))
            ctx.fill()
    # the taller corner wall, in the sun
    ctx.rectangle(XC, 560, 1500, 1700)
    g = cairo.LinearGradient(XC, 0, XC + 600, 0)
    g.add_color_stop_rgb(0, 0.95, 0.78, 0.45)
    g.add_color_stop_rgb(1, 0.88, 0.66, 0.38)
    ctx.set_source(g)
    ctx.fill()
    ctx.rectangle(XC - 10, 540, 1500, 26)
    fill_stroke(ctx, '#b8724e', 3, ln)
    rnd = random.Random(9)
    for _ in range(9):                                   # plaster patches
        ctx.new_sub_path()
        ellipse(ctx, XC + rnd.uniform(40, 520), rnd.uniform(650, 1900), rnd.uniform(30, 90), rnd.uniform(14, 40))
        setc(ctx, (0.82, 0.6, 0.36, 0.35))
        ctx.fill()
    ctx.rectangle(XC + 150, 840, 150, 210)               # shuttered window
    fill_stroke(ctx, '#4d8f7b', 4, ln)
    ctx.move_to(XC + 225, 840); ctx.line_to(XC + 225, 1050)
    for k in range(6):
        ctx.move_to(XC + 160, 868 + k * 32); ctx.line_to(XC + 290, 868 + k * 32)
    setc(ctx, (0.16, 0.3, 0.26, 0.7))
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.move_to(XC, 560); ctx.line_to(XC, 2300)
    setc(ctx, ln)
    ctx.set_line_width(4)
    ctx.stroke()
    # wall top (seen a little from above)
    ctx.rectangle(-800, WY0, XC + 800, WY1 - WY0)
    g = cairo.LinearGradient(0, WY0, 0, WY1)
    g.add_color_stop_rgb(0, 0.80, 0.52, 0.40)
    g.add_color_stop_rgb(1, 0.86, 0.60, 0.46)
    ctx.set_source(g)
    ctx.fill()
    for k in range(-8, 24):                              # coping bricks
        bx = k * 118 + 30
        if bx > XC:
            break
        ctx.move_to(bx + 14, WY0); ctx.line_to(bx, WY1)
    setc(ctx, (0.45, 0.24, 0.18, 0.55))
    ctx.set_line_width(3)
    ctx.stroke()
    # the polished path: paler, smoother, with a soft gloss
    if shine > 0.01:
        for wd, al in ((84, 0.2), (68, 0.28), (50, 0.38)):
            ctx.move_to(-800, PATH_Y); ctx.line_to(XC - 20, PATH_Y)
            setc(ctx, (1.0, 0.86, 0.72, al * shine))
            ctx.set_line_width(wd)
            ctx.stroke()
        for k in range(16):
            gx = -700 + ((k * 171 + t * 26) % 2500)
            if gx > XC - 60:
                continue
            a = 0.5 + 0.5 * math.sin(t * 1.3 + k * 1.9)
            ctx.new_sub_path()
            ellipse(ctx, gx, PATH_Y - 8, 58, 6)
            setc(ctx, (1, 1, 0.95, 0.75 * a * shine))
            ctx.fill()
    # sun pooling in the corner
    ctx.save()
    ctx.rectangle(-800, WY0, XC + 800, WY1 - WY0)
    ctx.clip()
    ctx.new_sub_path()
    ellipse(ctx, XC - 170, PATH_Y, 230, 90)
    ctx.set_source(rad_grad(XC - 170, PATH_Y, 20, 230, [(0, (1, 0.95, 0.65, 0.6)), (1, (1, 0.95, 0.65, 0.0))]))
    ctx.fill()
    ctx.restore()
    ctx.move_to(-800, WY0); ctx.line_to(XC, WY0)
    setc(ctx, ln)
    ctx.set_line_width(4)
    ctx.stroke()
    # lip and brick face
    ctx.rectangle(-800, WY1, XC + 800, 20)
    fill_stroke(ctx, '#9c4f3a', 4, ln)
    ctx.rectangle(-800, WY1 + 20, XC + 800, 900)
    g = cairo.LinearGradient(0, WY1, 0, WY1 + 700)
    g.add_color_stop_rgb(0, 0.72, 0.36, 0.27)
    g.add_color_stop_rgb(1, 0.50, 0.25, 0.22)
    ctx.set_source(g)
    ctx.fill()
    rnd = random.Random(4)
    for row in range(16):
        y = WY1 + 20 + row * 50
        ctx.move_to(-800, y); ctx.line_to(XC, y)
        off = 60 if row % 2 else 0
        for k in range(-7, 16):
            bx = k * 120 + off
            if bx < XC:
                ctx.move_to(bx, y); ctx.line_to(bx, y + 50)
    setc(ctx, (0.9, 0.74, 0.62, 0.4))
    ctx.set_line_width(3.5)
    ctx.stroke()
    for _ in range(26):
        bx = rnd.randint(-7, 14) * 120 + (60 if rnd.random() < 0.5 else 0)
        by = WY1 + 20 + rnd.randint(0, 12) * 50
        if bx + 120 < XC:
            ctx.rectangle(bx + 3, by + 3, 114, 44)
            setc(ctx, (0.35, 0.14, 0.12, rnd.uniform(0.08, 0.2)))
            ctx.fill()
    # sun shaft on the corner wall
    poly(ctx, [(XC, 700), (XC + 330, 560), (XC + 800, 560), (XC + 800, 1500), (XC, 1500)])
    setc(ctx, (1, 0.95, 0.7, 0.16))
    ctx.fill()
    if late > 0.01:
        ctx.rectangle(-900, 0, 4000, 2400)
        setc(ctx, (1.0, 0.55, 0.3, 0.2 * late))
        ctx.fill()


_draw0 = E.draw_set


def _draw_set(ctx, ep, s, tl, tg):
    if s.set == 'walltop':
        kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
        back, front = kw.pop('props_back', ()), kw.pop('props_front', ())
        kw.pop('rain', None)
        walltop(ctx, tg, **kw)
        draw_props(ctx, back, tl, tg, s.dur)
        draw_props(ctx, front, tl, tg, s.dur)
    else:
        _draw0(ctx, ep, s, tl, tg)


E.draw_set = _draw_set


# ================================================================ props
def tokri(ctx, x, y, s=1.0, t=0.0, shred=0.0, new=0.0, rot=0.0, shake=0.0):
    """Amma's round wicker fish basket on the ground. (x, y) = base centre. The left side is the scratched one."""
    ln = (0.22, 0.13, 0.07)
    ctx.save()
    ctx.translate(x + math.sin(t * 40) * 3 * shake, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    wt, wb, h = 96, 68, 128
    base = A.hexc('#b98d52')
    fresh = A.hexc('#ecc66a')
    col = tuple(lerp(base[i], fresh[i], new) for i in range(3))
    dark = tuple(c * 0.72 for c in col)
    setc(ctx, (0, 0, 0, 0.22))
    ellipse(ctx, 0, 4, wb + 26, 14)
    ctx.fill()
    # body
    ctx.move_to(-wt, -h)
    ctx.line_to(wt, -h)
    ctx.curve_to(wt - 4, -h * 0.4, wb + 8, -14, wb, 0)
    ctx.curve_to(wb * 0.4, 10, -wb * 0.4, 10, -wb, 0)
    ctx.curve_to(-wb - 8, -14, -wt + 4, -h * 0.4, -wt, -h)
    ctx.close_path()
    body = ctx.copy_path()
    setc(ctx, (*col, 1))
    ctx.fill()
    ctx.save()
    ctx.append_path(body)
    ctx.clip()
    for k in range(7):                      # woven bands
        yy = -h + 14 + k * 18
        ctx.move_to(-wt - 4, yy)
        ctx.curve_to(-30, yy + 8, 30, yy + 8, wt + 4, yy)
    setc(ctx, (*dark, 0.75))
    ctx.set_line_width(4)
    ctx.stroke()
    for k in range(-5, 6):                  # ribs
        ctx.move_to(k * 19, -h)
        ctx.line_to(k * 14, 6)
    setc(ctx, (*dark, 0.5))
    ctx.set_line_width(3)
    ctx.stroke()
    if new > 0.5:
        ctx.rectangle(-wt - 4, -h + 44, 2 * wt + 8, 16)
        setc(ctx, (0.82, 0.25, 0.2, 0.85))
        ctx.fill()
    if shred > 0.02:                        # the torn side: dark gap
        ctx.move_to(-wt - 6, -h + 10)
        rnd = random.Random(3)
        edge = [(-wt + 20 + shred * rnd.uniform(18, 58), -h + 10 + j * (h - 6) / 7) for j in range(8)]
        for p in edge:
            ctx.line_to(*p)
        ctx.line_to(-wb - 10, 6)
        ctx.close_path()
        setc(ctx, (0.16, 0.1, 0.06, 0.92))
        ctx.fill()
    ctx.restore()
    ctx.append_path(body)
    setc(ctx, ln)
    ctx.set_line_width(4.5)
    ctx.stroke()
    # rim
    ellipse(ctx, 0, -h, wt + 6, 15)
    fill_stroke(ctx, tuple(c * 0.86 for c in col) + (1,), 4.5, ln)
    ellipse(ctx, 0, -h, wt - 10, 8)
    setc(ctx, (0.2, 0.13, 0.08, 0.75))
    ctx.fill()
    # loose strings
    if shred > 0.02:
        rnd = random.Random(8)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for j in range(int(4 + 9 * shred)):
            y0 = -h + 16 + rnd.uniform(0, h - 30)
            L = rnd.uniform(30, 86) * (0.5 + 0.5 * shred)
            sw = math.sin(t * 2.2 + j * 1.7) * 6
            x0 = -wt + 24 + rnd.uniform(0, 20)
            ctx.move_to(x0, y0)
            ctx.curve_to(x0 - L * 0.5, y0 - rnd.uniform(-8, 18), x0 - L * 0.9 + sw, y0 + rnd.uniform(4, 30),
                         x0 - L + sw, y0 + rnd.uniform(18, 60))
            setc(ctx, ln)
            ctx.set_line_width(6.5)
            ctx.stroke_preserve()
            setc(ctx, (*[min(1, c * rnd.uniform(0.95, 1.2)) for c in col], 1))
            ctx.set_line_width(3.5)
            ctx.stroke()
    ctx.restore()


BEAM_H = 330


def beam(ctx, x, y, s=1.0, t=0.0, patch=0.0, web=1.0, paws=0.0, marks=0.0, glow=0.0):
    """The old wooden beam standing by the tailor's step. (x, y) = foot. patch: the pale worn place (0..1)."""
    ln = (0.2, 0.13, 0.08)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.rotate(0.035)
    setc(ctx, (0, 0, 0, 0.25))
    ellipse(ctx, 6, 2, 56, 11)
    ctx.fill()
    w, h = 62, BEAM_H
    ctx.rectangle(-w / 2, -h, w, h)
    g = cairo.LinearGradient(-w / 2, 0, w / 2, 0)
    g.add_color_stop_rgb(0, 0.42, 0.33, 0.27)
    g.add_color_stop_rgb(0.5, 0.55, 0.45, 0.36)
    g.add_color_stop_rgb(1, 0.36, 0.28, 0.23)
    ctx.set_source(g)
    ctx.fill_preserve()
    setc(ctx, ln)
    ctx.set_line_width(4.5)
    ctx.stroke()
    ctx.save()
    ctx.rectangle(-w / 2, -h, w, h)
    ctx.clip()
    rnd = random.Random(12)
    for j in range(9):                       # grain
        gx = -w / 2 + 6 + j * 6.4
        ctx.move_to(gx, -h + rnd.uniform(0, 30))
        ctx.curve_to(gx + rnd.uniform(-4, 4), -h * 0.66, gx + rnd.uniform(-4, 4), -h * 0.33, gx + rnd.uniform(-3, 3), -rnd.uniform(0, 20))
    setc(ctx, (0.25, 0.17, 0.12, 0.45))
    ctx.set_line_width(2)
    ctx.stroke()
    ellipse(ctx, 6, -h * 0.82, 9, 13)        # knot
    setc(ctx, (0.25, 0.17, 0.12, 0.6))
    ctx.set_line_width(3)
    ctx.stroke()
    PY = -h * 0.50
    if patch > 0.01:                          # the pale worn patch
        ctx.new_sub_path()
        ellipse(ctx, 0, PY, 6 + 22 * min(patch * 1.4, 1), 26 + 48 * patch)
        ctx.set_source(rad_grad(0, PY, 2, 78, [(0, (0.74, 0.65, 0.52, 0.95 * min(1, patch * 1.6))),
                                                (0.5, (0.7, 0.6, 0.48, 0.8 * min(1, patch * 1.4))),
                                                (1, (0.6, 0.5, 0.4, 0.0))]))
        ctx.fill()
    if marks > 0.01:                          # fresh claw lines
        for k in (-1, 0, 1):
            ctx.move_to(k * 11 - 2, PY - 46)
            ctx.line_to(k * 11 + 2, PY - 46 + 92 * marks)
        setc(ctx, (0.97, 0.9, 0.76, 0.8))
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.restore()
    if glow > 0.01:
        ctx.new_sub_path()
        ellipse(ctx, 0, PY, 80, 110)
        ctx.set_source(rad_grad(0, PY, 10, 110, [(0, (1, 0.95, 0.7, 0.22 * glow)), (1, (1, 0.95, 0.7, 0.0))]))
        ctx.fill()
    if paws > 0.01:                           # two small paw outlines over the patch
        for sx in (-1, 1):
            cx_, cy_ = sx * 13, PY + 4
            ctx.new_sub_path()
            ellipse(ctx, cx_, cy_ + 6, 8, 7)
            for j in (-1, 0, 1):
                ctx.new_sub_path()
                ctx.arc(cx_ + j * 6.5, cy_ - 6 - (2 if j == 0 else 0), 3.2, 0, 2 * math.pi)
        setc(ctx, (0.42, 0.3, 0.2, 0.6 * paws))
        ctx.fill()
    if web > 0.01:                            # cobweb between beam top and nothing much
        ctx.set_line_width(1.8)
        setc(ctx, (1, 1, 1, 0.55 * web))
        ox, oy = w / 2, -h + 4
        for k in range(5):
            an = -0.15 - k * 0.3
            ctx.move_to(ox, oy)
            ctx.line_to(ox + math.cos(an) * 70, oy + math.sin(an) * 70)
        ctx.stroke()
        for r in (22, 40, 58):
            ctx.new_sub_path()
            ctx.arc(ox, oy, r, -1.4, -0.1)
        ctx.stroke()
    ctx.restore()


def tstep(ctx, x, y, s=1.0, t=0.0):
    """The tailor's doorway and stone step on the left. (x, y) = front right corner of the step, on the ground."""
    ln = (0.22, 0.14, 0.1)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    # door
    ctx.rectangle(-250, -470, 190, 430)
    fill_stroke(ctx, '#3f6f8f', 4.5, ln)
    ctx.rectangle(-232, -450, 154, 190)
    setc(ctx, (0.2, 0.36, 0.5, 1))
    ctx.fill()
    ctx.rectangle(-232, -240, 154, 180)
    ctx.fill()
    # sign
    ctx.rectangle(-270, -560, 230, 66)
    fill_stroke(ctx, '#f1e3c0', 4, ln)
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(44)
    e = ctx.text_extents('TAILOR')
    ctx.move_to(-155 - e.x_advance / 2, -512)
    setc(ctx, (0.6, 0.16, 0.16, 1))
    ctx.show_text('TAILOR')
    # a measuring tape hanging by the door
    ctx.move_to(-46, -440)
    ctx.curve_to(-30, -360, -60, -300, -40, -230)
    setc(ctx, (0.95, 0.82, 0.3, 1))
    ctx.set_line_width(9)
    ctx.stroke()
    # steps
    ctx.rectangle(-300, -44, 300, 44)
    fill_stroke(ctx, '#a79c8e', 4.5, ln)
    ctx.rectangle(-300, -58, 300, 16)
    fill_stroke(ctx, '#c4baab', 4, ln)
    ctx.restore()


def shreds(ctx, x, y, s=1.0, t=0.0, a=1.0, dirx=-1.0, col=(0.82, 0.66, 0.4)):
    """Bits of wicker (or wood dust) flying off."""
    if a <= 0.01:
        return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(9):
        u = (t * 1.9 + k * 0.37) % 1.0
        an = -1.1 + (k * 0.61 % 1.4)
        px = x + dirx * math.cos(an) * 150 * u * s
        py = y - math.sin(an + 1.2) * 90 * u * s + 160 * u * u * s
        r = k * 1.3 + u * 6
        ctx.move_to(px, py)
        ctx.line_to(px + math.cos(r) * 15 * s, py + math.sin(r) * 15 * s)
        setc(ctx, (*col, a * (1 - u)))
        ctx.set_line_width(4.5 * s)
        ctx.stroke()


def scratchfx(ctx, x, y, s=1.0, t=0.0, a=1.0):
    if a <= 0.01:
        return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 0, 1):
        ctx.move_to(x + k * 15 * s - 8 * s, y - 34 * s)
        ctx.line_to(x + k * 15 * s + 8 * s, y + 34 * s)
    setc(ctx, (0.2, 0.1, 0.05, a))
    ctx.set_line_width(9 * s)
    ctx.stroke_preserve()
    setc(ctx, (1, 0.96, 0.86, a))
    ctx.set_line_width(4.5 * s)
    ctx.stroke()


def tomato(ctx, x, y, s=1.0, t=0.0, spin=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(spin)
    ctx.scale(s, s)
    ellipse(ctx, 0, 0, 30, 27)
    fill_stroke(ctx, '#e23b2e', 4, (0.35, 0.08, 0.06))
    ellipse(ctx, -9, -9, 9, 6)
    setc(ctx, (1, 1, 1, 0.45))
    ctx.fill()
    for k in range(5):
        an = k * 1.257 - 1.57
        ctx.move_to(0, -22)
        ctx.line_to(math.cos(an) * 15, -22 + math.sin(an) * 9)
    setc(ctx, (0.2, 0.5, 0.2, 1))
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.restore()


def splat(ctx, x, y, s=1.0, t=0.0, k=1.0):
    if k <= 0.01:
        return
    rnd = random.Random(5)
    for j in range(11):
        an = j * 0.571
        r = (34 + rnd.uniform(0, 60)) * s * min(k * 3, 1)
        ctx.new_sub_path()
        ellipse(ctx, x + math.cos(an) * r, y + math.sin(an) * r * 0.32, rnd.uniform(8, 20) * s, rnd.uniform(4, 9) * s)
    ctx.new_sub_path()
    ellipse(ctx, x, y, 52 * s * min(k * 3, 1), 16 * s * min(k * 3, 1))
    setc(ctx, (0.86, 0.2, 0.15, 0.9))
    ctx.fill()
    for j in range(4):
        ctx.new_sub_path()
        ctx.arc(x + rnd.uniform(-26, 26) * s, y + rnd.uniform(-5, 5) * s, 3 * s, 0, 2 * math.pi)
    setc(ctx, (0.98, 0.9, 0.6, 0.9))
    ctx.fill()


def bang(ctx, x, y, s=1.0, t=0.0, a=1.0, ch='!'):
    if a <= 0.01:
        return
    ctx.save()
    ctx.translate(x, y - 14 * s * smooth(a))
    ctx.scale(s * (0.6 + 0.4 * smooth(a)), s * (0.6 + 0.4 * smooth(a)))
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(120)
    e = ctx.text_extents(ch)
    ctx.move_to(-e.x_advance / 2, 0)
    ctx.text_path(ch)
    setc(ctx, (0.25, 0.1, 0.05, a))
    ctx.set_line_width(14)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke_preserve()
    setc(ctx, (1.0, 0.82, 0.3, a))
    ctx.fill()
    ctx.restore()


def daytxt(ctx, x=0, y=0, s=1.0, t=0.0, text='', a=1.0, yy=700):
    """Screen-space day label (stays put whatever the camera does)."""
    txt = text
    if not txt or a <= 0.01:
        return
    ctx.save()
    ctx.identity_matrix()
    E.text_block(ctx, txt, 'Kalam', 84, yy, '#ffe0a6', a, weight=cairo.FONT_WEIGHT_BOLD, outline=12)
    ctx.restore()


def route(ctx, x=0, y=0, s=1.0, t=0.0, pts=(), k=1.0, col=(1.0, 0.8, 0.3), a=1.0, cross=0.0):
    """A dashed arrow along a polyline, drawn up to fraction k."""
    if k <= 0.01 or a <= 0.01:
        return
    n = 40
    P = []
    for i in range(n + 1):                   # Catmull-Rom-ish through the points
        u = i / n * (len(pts) - 1)
        j = min(int(u), len(pts) - 2)
        f = u - j
        p0, p1, p2, p3 = pts[max(j - 1, 0)], pts[j], pts[j + 1], pts[min(j + 2, len(pts) - 1)]
        P.append(tuple(0.5 * ((2 * p1[d]) + (-p0[d] + p2[d]) * f + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * f * f
                              + (-p0[d] + 3 * p1[d] - 3 * p2[d] + p3[d]) * f ** 3) for d in (0, 1)))
    m = max(2, int(n * min(k, 1)) + 1)
    ctx.save()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_dash([26, 22], -t * 30)
    ctx.move_to(*P[0])
    for p in P[1:m]:
        ctx.line_to(*p)
    setc(ctx, (0.15, 0.08, 0.05, 0.6 * a))
    ctx.set_line_width(17)
    ctx.stroke_preserve()
    setc(ctx, (*col, a))
    ctx.set_line_width(10)
    ctx.stroke()
    ctx.set_dash([])
    if k >= 0.98:
        (ax, ay), (bx, by) = P[-3], P[-1]
        an = math.atan2(by - ay, bx - ax)
        poly(ctx, [(bx + math.cos(an) * 34, by + math.sin(an) * 34),
                   (bx + math.cos(an + 2.3) * 30, by + math.sin(an + 2.3) * 30),
                   (bx + math.cos(an - 2.3) * 30, by + math.sin(an - 2.3) * 30)])
        fill_stroke(ctx, (*col, a), 5, (0.15, 0.08, 0.05, 0.6 * a))
    if cross > 0.01:
        bx, by = P[-1]
        for sx in (-1, 1):
            ctx.move_to(bx - 30 * sx, by - 30)
            ctx.line_to(bx + 30 * sx, by + 30)
        setc(ctx, (0.9, 0.2, 0.15, cross * a))
        ctx.set_line_width(13)
        ctx.stroke()
    ctx.restore()


def sunpool(ctx, x, y, s=1.0, t=0.0, a=1.0):
    ctx.new_sub_path()
    ellipse(ctx, x, y, 210 * s, 60 * s)
    ctx.set_source(rad_grad(x, y, 10, 210 * s, [(0, (1, 0.93, 0.6, 0.4 * a)), (1, (1, 0.93, 0.6, 0.0))]))
    ctx.fill()


PROPS.update(cat=cat, tokri=tokri, beam=beam, tstep=tstep, shreds=shreds, scratchfx=scratchfx, tomato=tomato, splat=splat,
             bang=bang, daytxt=daytxt, route=route, sunpool=sunpool)

# ================================================================ staging
BASE = dict(puddle_on=False, wet=0.45)
SEPIA = (1.08, 0.98, 0.84)
WARM = (1.05, 1.0, 0.93)
GOLD = (1.08, 0.98, 0.86)

# -- on the wall
WS = 0.92
W_COR = (1640, YW + 4)         # Whisker, curled in the sunny corner
T_WALL = (1335, YW + 6)        # Tiger sitting beside him
CAM_TWO = (1480, 1290, 1.55)
CAM_W = (1590, 1370, 2.6)
CAM_T = (1335, 1345, 2.9)


def Wc(**k):
    k.setdefault('eye_open', 0.55)
    k.setdefault('head_lift', 0.35)
    k.setdefault('look', (-0.6, 0.0))
    k.setdefault('smile', 0.4)
    return C('whisker', 'curl', *W_COR, WS, flip=1, **k)


def Tw(x=T_WALL[0], **k):
    k.setdefault('eye_open', 1.0)
    k.setdefault('look', (0.8, 0.0))
    return C('tiger', 'sit', x, T_WALL[1], WS, **k)


# -- in the alley
CS = 0.8
CART = (770, 1775)
AX, AY = 1010, 1800                  # Amma, in front of the cart's right end
BK = (500, 1815)                      # the basket on the ground
TB = (356, 1822)                      # Tiger's place when scratching the basket (faces right)
BM = (232, 1570)                      # foot of the beam
STEP = (200, 1568)
TM = (276, 1590)                      # Tiger's place when scratching the beam (faces left)
TS, TS2 = 0.9, 0.78                   # Tiger's scale at the cart / at the beam
WIDEC = (560, 1500, 1.3)
BASKC = (470, 1690, 2.2)
BEAMC = (270, 1450, 2.5)


def cartp(**k):
    k.setdefault('cover', 1.0)
    return ('fishcart', CART[0], CART[1], CS, k)


def ammap(x=AX, **k):
    k.setdefault('hand', (95, -300))
    return ('amma', x, AY, CS, k)


def basket(**k):
    return ('tokri', BK[0], BK[1], 1.0, k)


def BEAM(**k):
    return ('beam', BM[0], BM[1], 0.95, k)


TSTEP = ('tstep', STEP[0], STEP[1], 0.9)


def scratching(x, y, sc, flip=0, on=1.0, speed=13.0, rot=-0.66, **k):
    """Tiger reared up, front paws raking. on: 0..1 (callable ok) blends from standing to scratching."""
    def ph(tl, d):
        return math.sin(tl * speed) * 1.25 * V(on, tl, d)
    k.setdefault('head_down', 0.55)
    k.setdefault('tail_up', 0.9)
    k.setdefault('eye_open', 0.85)
    return C('tiger', 'walk', x, y, sc, flip=flip, phase=ph, rot=lambda tl, d: rot * V(on, tl, d), **k)


def trot(x0, x1, t0, t1, y, sc, flip=0, **k):
    xf = lin(x0, x1, t0, t1)
    k.setdefault('tail_up', 1.0)
    k.setdefault('eye_open', 1.0)
    return C('tiger', 'walk', xf, y, sc, flip=flip, phase=lambda tl, d: xf(tl, d) * 0.055, **k)


def show(t0, t1=1e9):
    return lambda tl, d: 1 if t0 <= tl < t1 else 0


def day(txt, t0=0.3, t1=None):
    return ('daytxt', 0, 0, 1.0, dict(text=txt, a=lambda tl, d: smooth((tl - t0) / 0.4) * (1 - smooth((tl - (t1 if t1 else d - 0.5)) / 0.4))))


# ================================================================ shots
# 0 cold open
EP.shot('cold1', lines=['co1'], pre=0.5, post=0.3, music='playful', **BASE, cam=move((470, 1620, 1.8), (445, 1665, 2.4)),
        props_back=[TSTEP, BEAM(), cartp(), basket(shred=0.8, shake=0.6), scratching(TB[0], TB[1], TS, eye_open=0.0, head_down=0.25, rot=-0.55),
                    ('shreds', BK[0] - 80, BK[1] - 110, 1.0, dict(a=1.0))])
EP.shot('cold2', lines=['co2'], pre=0.3, post=0.3, **BASE, cam=move((400, 1660, 2.4), (400, 1655, 2.7)),
        props_back=[cartp(), basket(shred=0.9), C('tiger', 'sit', TB[0] + 10, TB[1], TS * 0.9, look=(0, 0), brows=-0.7, eye_open=1.1, paw_raise=ease(0, 0.8, 1.2, 1.8))])
EP.shot('cliffhanger', lines=['a0'], pre=0.3, post=1.2, music='tension', **BASE, cam=move((690, 1430, 1.45), (770, 1400, 1.8)),
        props_back=[cartp(), basket(shred=0.9),
                    ammap(worry=1.0, hand=lambda tl, d: (150 + 6 * math.sin(tl * 8), lerp(-300, -500, smooth(tl / 0.6)) + 10 * math.sin(tl * 8)))])
intro_slot(EP, set='walltop')

# 1 title: morning on the back wall; Tiger wanders along and finds the path
TX0 = lin(640, 1120, 0.4, 5.6)
EP.shot('title', dur=4.4, set='walltop', cam=move((1230, 1130, 0.95), (1300, 1190, 1.08)), music='intro',
        sfx=[(0.8, 'chirp'), (3.4, 'chirp')],
        props_back=[Wc(eye_open=0.0, head_lift=0.0),
                    C('tiger', 'walk', TX0, YW + 6, WS, phase=lambda tl, d: TX0(tl, d) * 0.055, tail_up=1.0, eye_open=1.0,
                      head_down=sm(0.0, 0.7, 4.6, 5.8))])

# 2 the path
EP.shot('path1', set='walltop', lines=['n1'], pre=0.2, post=0.3, music='calm',
        cam=move((760, 1430, 2.5), (1060, 1400, 2.1)),
        props_back=[C('tiger', 'walk', 1120, YW + 6, WS, phase=0.0, tail_up=0.9, eye_open=1.0, head_down=0.8)])

EP.shot('path2', set='walltop', lines=['n2'], pre=0.2, post=0.3,
        cam=move((1180, 1400, 2.6), (1230, 1395, 3.0)),
        props_back=[C('tiger', 'walk', 1120, YW + 6, WS, phase=lambda tl, d: 0.5 * math.sin(tl * 2.2), tail_up=0.9,
                      eye_open=1.1, head_down=lambda tl, d: 0.82 + 0.1 * math.sin(tl * 2.2))])

EP.shot('who', set='walltop', lines=['t1'], pre=0.3, post=0.3, cam=move(CAM_TWO, (1470, 1300, 1.7)),
        props_back=[Wc(eye_open=sm(0.0, 0.55, 0.8, 1.8), head_lift=sm(0.0, 0.35, 0.8, 1.8)),
                    Tw(look=(0.8, 0.1), tilt=0.07, tail=0.6)])

EP.shot('idid', set='walltop', lines=['w1a'], pre=0.3, post=0.2, cam=move(CAM_W, (1595, 1368, 2.75)),
        props_back=[Wc(eye_open=0.6, smile=0.5), Tw()])

# 3 eleven years of mornings: ghost Whiskers walking the same line while the path wears in
def _ghost(i):
    xf = lambda tl, d: 300 + ((i * 260 + tl * 95) % 1300)
    al = lambda tl, d: 0.6 * math.sin(math.pi * ((xf(tl, d) - 300) / 1300)) ** 0.7
    return C('whisker', 'walk', xf, YW + 4, WS * 0.96, talk=0, phase=lambda tl, d: xf(tl, d) * 0.05, tail_up=0.8,
             eye_open=0.6, alpha=al)


EP.shot('years', set='walltop', lines=['w1b'], pre=0.3, post=0.3, tint=SEPIA, fade=True, sfx=[(0.4, 'footsteps'), (3.2, 'footsteps')],
        shine=sm(0.0, 1.0, 0.5, 7.0), cam=move((980, 1260, 1.25), (1260, 1280, 1.4)),
        props_back=[_ghost(i) for i in range(5)])

EP.shot('just', set='walltop', lines=['t2'], pre=0.3, post=0.3, fade=True, cam=move(CAM_T, (1340, 1343, 3.05)),
        props_back=[Wc(), Tw(look=(0.8, -0.1), brows=-0.5, tilt=-0.06, tail=0.7)])

EP.shot('allpaths', set='walltop', lines=['w2'], pre=0.4, post=0.5, 
        cam=move((1595, 1368, 2.75), (1540, 1340, 2.0)),
        props_back=[Wc(eye_open=0.6, smile=0.7, head_lift=0.45), Tw(look=(0.6, 0.5))])

# 4 the next morning: Amma shouts
EP.shot('nextday', lines=['n3'], pre=0.3, post=0.2, fade=True, **BASE,
        cam=FnCam(lambda tl, d: (lerp(520, 600, smooth(tl / d)), 1500, 1.3), shake=0.0),
        sfx=[(0.3, 'footsteps'), (1.8, 'chirp'), (lambda: lt('n3', 0.86), 'thud')],
        props_back=[TSTEP, BEAM(), cartp(),
                    ammap(worry=1.0, hand=lambda tl, d: (lerp(95, 150, smooth((tl - lt('n3', 0.8)) / 0.4)),
                                                         lerp(-300, -500, smooth((tl - lt('n3', 0.8)) / 0.4)))),
                    ('tokri', lambda tl, d: AX - CS * lerp(95, 150, smooth((tl - lt('n3', 0.8)) / 0.4)) - 62,
                     lambda tl, d: AY + CS * lerp(-300, -500, smooth((tl - lt('n3', 0.8)) / 0.4)) + 96, 0.85, dict(shred=1.0)),
                    trot(60, 420, 0.3, 4.2, TB[1], TS)])

HB = (AX - CS * 150 - 62, AY - CS * 500 + 96)     # the basket held up
EP.shot('again', lines=['a1'], pre=0.15, post=0.3, music='tension', **BASE,
        cam=move((768, 1400, 1.75), (790, 1400, 1.9), shake=0.3),
        props_back=[cartp(),
                    ammap(worry=1.0, hand=lambda tl, d: (150 + 8 * math.sin(tl * 9), -500 + 14 * math.sin(tl * 9))),
                    ('tokri', lambda tl, d: HB[0] - CS * 8 * math.sin(tl * 9), lambda tl, d: HB[1] + CS * 14 * math.sin(tl * 9),
                     0.85, dict(shred=1.0, rot=lambda tl, d: 0.05 * math.sin(tl * 9)))])

EP.shot('shredded', lines=['n4'], pre=0.2, post=0.3, **BASE,
        cam=move((HB[0] + 30, HB[1] - 30, 2.4), (HB[0] - 10, HB[1] - 50, 3.3)),
        props_back=[cartp(), ammap(worry=1.0, hand=(150, -500)), ('tokri', HB[0], HB[1], 0.85, dict(shred=1.0))])

# 5 it was true: every morning (three mornings in a row, the same trot, the same scratch)
def _loop(tl, d):
    p = d / 3.0
    return (tl % p), p


def _lx(tl, d):
    u, p = _loop(tl, d)
    return lerp(120, TB[0], min(u / (p * 0.45), 1))


def _lon(tl, d):
    u, p = _loop(tl, d)
    return smooth((u - p * 0.45) / 0.25)


def _flash(ctx, x=0, y=0, s=1.0, t=0.0, a=0.0):
    if a > 0.01:
        ctx.save(); ctx.identity_matrix()
        ctx.rectangle(0, 0, W, H)
        setc(ctx, (1, 0.97, 0.9, a))
        ctx.fill(); ctx.restore()


PROPS['flash'] = _flash
EP.shot('true', lines=['n5'], pre=0.2, post=0.3, tint=SEPIA, fade=True, **BASE,
        cam=move((500, 1560, 1.65), (510, 1580, 1.8)),
        sfx=[(lambda k=k: EP_dur('true') / 3 * (k + 0.5), 'scr') for k in range(3)],
        props_back=[TSTEP, BEAM(), cartp(), ammap(x=AX + 40, face=1),
                    basket(shred=lambda tl, d: 0.25 + 0.25 * int(tl / (d / 3.0)), shake=lambda tl, d: _lon(tl, d)),
                    C('tiger', 'walk', _lx, TB[1], TS, phase=lambda tl, d: _lx(tl, d) * 0.055 if _lon(tl, d) < 0.05 else math.sin(tl * 13) * 1.25,
                      rot=lambda tl, d: -0.66 * _lon(tl, d), head_down=lambda tl, d: 0.55 * _lon(tl, d), tail_up=1.0, eye_open=0.9),
                    ('shreds', BK[0] - 80, BK[1] - 110, 1.0, dict(a=_lon)),
                    ],
        props_front=[('flash', 0, 0, 1, dict(a=lambda tl, d: max(0, 1 - min(_loop(tl, d)[0], _loop(tl, d)[1] - _loop(tl, d)[0]) / 0.12) if tl > 0.3 and tl < d - 0.3 else 0))])


def EP_dur(name):
    return next(s for s in EP.shots if s.name == name).dur


EP.shot('paws', lines=['n6'], pre=0.2, post=0.4, tint=SEPIA, **BASE, sfx=[(0.3, 'scr:5'), (3.4, 'scr:5')],
        cam=move((440, 1680, 2.5), (450, 1670, 2.8)),
        props_back=[cartp(), basket(shred=0.9, shake=0.6),
                    scratching(TB[0], TB[1], TS, eye_open=0.0, head_down=0.25, rot=-0.55),
                    ('shreds', BK[0] - 80, BK[1] - 110, 1.0, dict(a=1.0))])

# 6 back on the wall
EP.shot('mean', set='walltop', lines=['t3'], pre=0.4, post=0.4, music='sad', fade=True,
        cam=move((1380, 1330, 2.2), (1345, 1345, 2.7)),
        props_back=[Wc(), Tw(look=(0.3, 0.7), brows=-0.8, head_dy=12, eye_open=0.75, tilt=-0.05, tail=0.1)])

EP.shot('habit', set='walltop', lines=['w3a'], pre=0.3, post=0.3, cam=move(CAM_W, (1595, 1368, 2.75)),
        props_back=[Wc(eye_open=0.6), Tw(look=(0.5, 0.6), brows=-0.6, head_dy=10)])

EP.shot('without', set='walltop', lines=['w3b'], pre=0.3, post=0.5,
        cam=move((1595, 1368, 2.75), (1540, 1340, 2.0)),
        props_back=[Wc(eye_open=0.6), Tw(look=(0.2, 0.7), brows=-0.4, head_dy=8)])

EP.shot('unwalk', set='walltop', lines=['t4'], pre=0.3, post=0.3, cam=move(CAM_T, (1340, 1343, 3.05)),
        props_back=[Wc(), Tw(look=(0.8, -0.2), brows=-0.5, tilt=0.07, tail=0.5, eye_open=1.1)])

EP.shot('newone', set='walltop', lines=['w4'], pre=0.3, post=0.5, cam=move((1590, 1368, 2.75), (1560, 1350, 2.3)),
        props_back=[Wc(eye_open=0.65, smile=0.7, head_lift=0.5,
                       look=lambda tl, d: (-0.6, 0.0) if tl < lt('w4', 0.75) else (-0.7, 0.6)),
                    Tw(look=(0.8, -0.1), tilt=0.07, brows=-0.2)])

# 7 the old beam by the tailor's step
EP.shot('beam', lines=['n7'], pre=0.3, post=0.3, music='discovery', fade=True, **BASE, 
        cam=move((420, 1480, 1.55), BEAMC, 0.5, 5.5),
        props_back=[('sunpool', 300, 1600, 1.0, dict(a=sm(0, 1, 2.5, 5))), TSTEP, BEAM(), cartp(), basket(shred=1.0)])

OLD = [(70, 1840), (230, 1850), (TB[0] + 60, TB[1] + 20)]
NEW = [(TB[0] + 60, TB[1] + 10), (440, 1720), (410, 1640), (TM[0] + 40, TM[1] + 16)]
EP.shot('plan', lines=['tp'], pre=0.3, post=0.6, **BASE,
        cam=move((500, 1560, 1.5), (470, 1570, 1.6)),
        props_back=[TSTEP, BEAM(glow=lambda tl, d: smooth((tl - lt('tp', 0.7)) / 0.6)), cartp(), basket(shred=1.0),
                    ('route', 0, 0, 1, dict(pts=OLD, k=lambda tl, d: smooth((tl - 0.3) / 1.4), col=(0.95, 0.5, 0.4),
                                            cross=lambda tl, d: smooth((tl - lt('tp', 0.3)) / 0.3))),
                    ('route', 0, 0, 1, dict(pts=NEW, k=lambda tl, d: smooth((tl - lt('tp', 0.42)) / 1.3)))])

EP.shot('anyway', set='walltop', lines=['w5b'], pre=0.3, post=0.6, cam=move((1560, 1350, 2.3), (1500, 1320, 1.8)),
        props_back=[Wc(eye_open=0.65, smile=0.6, head_lift=0.45), Tw(look=(0.8, 0.0), brows=-0.3, tail=0.5)])

# 8 the first day: forgets completely
_T8 = lambda: lt('n8', 0.6) - 0.45          # the tomato leaves Amma's hand


def _tom(tl, d):
    k = min(max((tl - _T8()) / 0.55, 0), 1)
    return (lerp(AX - 120, TB[0] + 40, k), lerp(AY - 430, TB[1] - 150, k) - math.sin(k * math.pi) * 170)


def _run_x(tl, d):
    return lerp(TB[0], -260, min(max((tl - _T8() - 0.75) / 1.0, 0), 1))


EP.shot('day1', lines=['n8'], pre=0.5, post=0.6, music='playful', fade=True, **BASE,
        cam=move((540, 1540, 1.42), (540, 1550, 1.5)),
        sfx=[(0.2, 'footsteps'), (2.3, 'scr:6'), (lambda: _T8() + 0.1, 'whoosh'), (lambda: _T8() + 0.55, 'splat'),
             (lambda: _T8() + 0.7, 'meow'), (lambda: _T8() + 0.9, 'footsteps')],
        props_back=[TSTEP, BEAM(), cartp(),
                    ammap(worry=1.0, hand=lambda tl, d: (95, -300) if tl < _T8() - 0.7 else
                          (lerp(60, 190, smooth((tl - _T8() + 0.25) / 0.25)), lerp(-520, -420, smooth((tl - _T8() + 0.25) / 0.25)))),
                    basket(shred=lambda tl, d: 0.3 + 0.7 * smooth((tl - 2.2) / 3.0), shake=lambda tl, d: 1.0 if 2.2 < tl < _T8() + 0.5 else 0),
                    C('tiger', 'walk', lambda tl, d: lerp(60, TB[0], min(tl / 2.0, 1)), TB[1], TS, tail_up=1.0, eye_open=0.9,
                      phase=lambda tl, d: lerp(60, TB[0], min(tl / 2.0, 1)) * 0.055 if tl < 2.0 else math.sin(tl * 13) * 1.25,
                      rot=lambda tl, d: -0.66 * smooth((tl - 2.0) / 0.25), head_down=lambda tl, d: 0.55 * smooth((tl - 2.0) / 0.25),
                      show=lambda tl, d: 1 if tl < _T8() + 0.55 else 0),
                    C('tiger', 'walk', _run_x, TB[1], TS, flip=1, run=1, phase=lambda tl, d: tl * 17, tail_up=1.0, eye_open=1.2,
                      show=lambda tl, d: 1 if tl >= _T8() + 0.55 else 0),
                    ('shreds', BK[0] - 80, BK[1] - 110, 1.0, dict(a=lambda tl, d: 1.0 if 2.2 < tl < _T8() + 0.5 else 0)),
                    ('splat', TB[0] + 30, TB[1] + 8, 1.0, dict(k=lambda tl, d: min(max((tl - _T8() - 0.55) / 0.2, 0), 1))),
                    ('tomato', lambda tl, d: _tom(tl, d)[0], lambda tl, d: _tom(tl, d)[1], 0.9,
                     dict(spin=lambda tl, d: tl * 9, show=lambda tl, d: 1 if _T8() <= tl < _T8() + 0.55 else 0)),
                    day('Day 1')])

# 9 the second day: remembers halfway through
_T9 = lambda: lt('n9', 0.62)
EP.shot('day2', lines=['n9'], pre=0.5, post=0.7, fade=True, **BASE, sfx=[(0.2, 'scr:5'), (lambda: _T9(), 'pop')],
        cam=move((470, 1640, 1.9), (455, 1650, 2.15)),
        props_back=[cartp(), basket(shred=1.0, shake=lambda tl, d: 1.0 if tl < _T9() else 0),
                    scratching(TB[0], TB[1], TS, on=lambda tl, d: 1.0 if tl < _T9() else (0.92 if tl < _T9() + 1.0 else 1 - smooth((tl - _T9() - 1.0) / 0.4)),
                               speed=13.0, eye_open=lambda tl, d: 0.8 if tl < _T9() else 1.25,
                               show=lambda tl, d: 1 if tl < _T9() else 0),
                    C('tiger', 'walk', TB[0], TB[1], TS, phase=1.2, rot=lambda tl, d: -0.66 * (1 - smooth((tl - _T9() - 1.1) / 0.4)),
                      head_down=lambda tl, d: 0.55 * (1 - smooth((tl - _T9() - 1.1) / 0.4)), tail_up=0.4, eye_open=1.25,
                      show=lambda tl, d: 1 if tl >= _T9() else 0),
                    ('shreds', BK[0] - 80, BK[1] - 110, 1.0, dict(a=lambda tl, d: 1.0 if tl < _T9() else 0)),
                    ('bang', TB[0] + 60, TB[1] - 330, 1.0, dict(a=lambda tl, d: smooth((tl - _T9()) / 0.15) * (1 - smooth((tl - _T9() - 1.2) / 0.3)))),
                    day('Day 2')])

# 10 the third day: stops, twitches, turns left
_T10 = lambda: lt('n10a', 0.74)        # the turn
_twx = lambda tl, d: TB[0] - 60 + (3.5 * math.sin(tl * 31) if 2.0 < tl < _T10() else 0)


def _walk3(tl, d):
    k = smooth((tl - _T10() - 0.35) / max(d - _T10() - 0.75, 0.5))
    return lerp(TB[0] - 60, TM[0], k), lerp(TB[1], TM[1], k), lerp(TS, TS2, k)


EP.shot('day3', lines=['n10a'], pre=0.8, post=0.9, fade=True, **BASE,
        sfx=[(0.2, 'footsteps'), (lambda: _T10() + 0.5, 'footsteps')],
        cam=move((480, 1570, 1.6), (430, 1540, 1.75)),
        props_back=[TSTEP, BEAM(), cartp(), basket(shred=1.0),
                    C('tiger', 'walk', lambda tl, d: lerp(60, TB[0] - 60, min(tl / 2.0, 1)) if tl < 2.0 else _twx(tl, d), TB[1], TS,
                      phase=lambda tl, d: lerp(60, TB[0] - 60, min(tl / 2.0, 1)) * 0.055 if tl < 2.0 else 0.35 * math.sin(tl * 23),
                      tail_up=0.9, eye_open=1.15, show=lambda tl, d: 1 if tl < _T10() + 0.35 else 0,
                      flip=lambda tl, d: 1 if tl >= _T10() else 0),
                    C('tiger', 'walk', lambda tl, d: _walk3(tl, d)[0], lambda tl, d: _walk3(tl, d)[1], lambda tl, d: _walk3(tl, d)[2],
                      flip=1, phase=lambda tl, d: _walk3(tl, d)[0] * 0.075, tail_up=0.35, eye_open=0.8, head_down=0.25,
                      show=lambda tl, d: 1 if tl >= _T10() + 0.35 else 0),
                    day('Day 3')])

EP.shot('boring', lines=['n10b'], pre=0.3, post=0.5, **BASE, sfx=[(1.2, 'scr:2'), (4.2, 'scr:2')],
        cam=move((300, 1470, 2.2), (290, 1465, 2.4)),
        props_back=[TSTEP, BEAM(web=0.6, marks=sm(0, 0.5, 1.0, 5.0)),
                    scratching(TM[0], TM[1], TS2, flip=1, speed=4.5, eye_open=0.5, tail_up=0.25, head_down=0.5)])

# 11 the fourth day, the fifth, the twentieth
def _dayn():
    return 4


def _daycount(tl):
    a, b, c = lt('n11', 0.42), lt('n11', 0.62), lt('n11', 0.98)
    if tl < a:
        return 4
    if tl < b:
        return 5
    return int(round(lerp(6, 20, min((tl - b) / max(c - b, 0.1), 1))))


_NOW = [0.0]


def _daylabel(ctx, x=0, y=0, s=1.0, t=0.0, tl=0.0):
    daytxt(ctx, text='Day %d' % _daycount(tl), a=min(1, tl / 0.4))


PROPS['daylabel'] = _daylabel
_k11 = lambda tl, d: smooth((tl - lt('n11', 0.3)) / max(lt('n11', 1.0) - lt('n11', 0.3), 0.5))
EP.shot('days', lines=['n11'], pre=0.3, post=0.8, tint=WARM, **BASE,
        sfx=[(0.5, 'scr:4'), (2.6, 'scr:4'), (4.6, 'scr:6'), (lambda: lt('n11', 0.98), 'pop')],
        cam=move((305, 1470, 2.0), (300, 1460, 2.2)),
        props_back=[('sunpool', lambda tl, d: 240 + 140 * _k11(tl, d), 1610, 1.0, dict(a=0.9)), TSTEP,
                    BEAM(web=lambda tl, d: 0.6 * (1 - _k11(tl, d)), patch=lambda tl, d: 0.55 * _k11(tl, d), marks=0.6),
                    scratching(TM[0], TM[1], TS2, flip=1, speed=10.0,
                               eye_open=lambda tl, d: 0.6 + 0.3 * _k11(tl, d), tail_up=lambda tl, d: 0.3 + 0.7 * _k11(tl, d)),
                    ('shreds', BM[0] + 30, BM[1] - 170, 0.6, dict(a=lambda tl, d: 0.7 * _k11(tl, d), dirx=1.0, col=(0.9, 0.8, 0.6))),
                    ('daylabel', 0, 0, 1, dict(tl=lambda tl, d: tl))])

# 12 a month later
_T12 = lambda: lt('n12a', 0.68)
EP.shot('month', lines=['n12a'], pre=0.4, post=0.5, tint=GOLD, music='home', fade=True, **BASE,
        sfx=[(0.3, 'scr:5'), (3.0, 'scr:5'), (5.6, 'scr:4'), (lambda: _T12(), 'pop'), (1.5, 'chirp')],
        cam=move((330, 1480, 1.8), (310, 1460, 2.3)),
        props_back=[('sunpool', 330, 1610, 1.0, dict(a=1.0)), TSTEP, BEAM(web=0.0, patch=0.85, marks=0.3),
                    scratching(TM[0], TM[1], TS2, flip=1, speed=9.0,
                               on=lambda tl, d: 1.0 if tl < _T12() else 0.9,
                               eye_open=lambda tl, d: 0.0 if tl < _T12() else 1.3, tail_up=1.0,
                               show=lambda tl, d: 1 if tl < _T12() else 0),
                    C('tiger', 'walk', TM[0], TM[1], TS2, flip=1, phase=1.2, rot=-0.62, head_down=0.3, tail_up=0.6, eye_open=1.3,
                      show=lambda tl, d: 1 if tl >= _T12() else 0),
                    ('shreds', BM[0] + 30, BM[1] - 170, 0.6, dict(a=lambda tl, d: 0.7 if tl < _T12() else 0, dirx=1.0, col=(0.9, 0.8, 0.6))),
                    ('bang', TM[0] + 20, TM[1] - 330, 0.9, dict(a=lambda tl, d: smooth((tl - _T12()) / 0.15) * (1 - smooth((tl - _T12() - 1.3) / 0.3)), ch='?')),
                    ])

EP.shot('themselves', lines=['t5'], pre=0.4, post=0.6, tint=GOLD, music='playful', **BASE,
        cam=move((350, 1480, 2.5), (345, 1475, 2.75)),
        props_back=[('sunpool', 330, 1610, 1.0, dict(a=1.0)), TSTEP, BEAM(web=0.0, patch=0.85, marks=0.3),
                    C('tiger', 'sit', TM[0] + 50, TM[1] + 14, TS2, paw_raise=0.85, look=(-0.35, 0.75), brows=-0.3,
                      smile=sm(0.3, 1.0, 1.0, 2.5), eye_open=1.1, tail=0.6)])

EP.shot('patch', lines=['n13'], pre=0.4, post=0.5, tint=GOLD, **BASE,
        cam=move((250, 1420, 3.0), (236, 1408, 4.2), 0.5, 7.0),
        props_back=[TSTEP, BEAM(web=0.0, patch=0.95, marks=0.2, glow=sm(0, 0.5, 2.5, 5.0),
                                paws=lambda tl, d: smooth((tl - lt('n13', 0.78)) / 0.8))])

# 13 Amma passes with a brand new basket
_AXW = lambda tl, d: lerp(1380, 760, smooth(tl / 3.6))
_T14 = lambda: lt('n14', 0.52)
T_END = (400, 1650)


def _fh(tl, d):
    k = min(max((tl - _T14()) / 0.8, 0), 1)
    return lerp(760 - 70, T_END[0] + 90, k), lerp(AY - 200, T_END[1] - 4, k) - math.sin(k * math.pi) * 230


EP.shot('gift', lines=['n14'], pre=0.4, post=1.2, tint=GOLD, fade=True, **BASE,
        sfx=[(0.3, 'footsteps'), (1.8, 'footsteps'), (lambda: _T14(), 'whoosh'), (lambda: _T14() + 0.9, 'meow'), (lambda: _T14() + 1.6, 'purr')],
        cam=move((520, 1500, 1.35), (490, 1510, 1.5)),
        props_back=[('sunpool', 330, 1610, 1.0, dict(a=1.0)), TSTEP, BEAM(web=0.0, patch=0.95, marks=0.2),
                    C('tiger', 'sit', *T_END, 0.82, look=lambda tl, d: (0.8, -0.2), smile=0.6, tail=0.7, eye_open=1.1,
                      show=lambda tl, d: 1 if tl < _T14() + 0.8 else 0),
                    C('tiger', 'walk', T_END[0], T_END[1], 0.82, talk=0, phase=0.0, tail_up=0.9, eye_open=0.6,
                      head_down=lambda tl, d: 0.88 + 0.1 * abs(math.sin(tl * 7)), mouth=lambda tl, d: abs(math.sin(tl * 7)),
                      show=lambda tl, d: 1 if tl >= _T14() + 0.8 else 0),
                    ('fish', lambda tl, d: _fh(tl, d)[0], lambda tl, d: _fh(tl, d)[1], 0.62, dict(show=lambda tl, d: 1 if tl >= _T14() else 0))],
        props_front=[('amma', _AXW, AY + 30, CS * 1.05,
                      dict(phase=lambda tl, d: tl * 6.5 if tl < 3.6 else 0, laugh=lambda tl, d: 1.0 if tl > _T14() + 0.6 else 0,
                           hand=(70, -250))),
                     ('tokri', lambda tl, d: _AXW(tl, d) - 70 * CS * 1.05 - 10, AY + 30 - 250 * CS * 1.05 + 104, 0.8, dict(new=1.0))])

# 14 Tiger, to the children
EP.shot('mine_go', set='walltop', lines=['t6'], pre=0.5, post=4.2, tod='sunset', late=0.6, music='home', fade=True, cam=move((1400, 1335, 2.1), (1430, 1320, 1.75)),
        props_back=[Wc(eye_open=0.4, smile=0.8), Tw(look=(0, 0), smile=1.0, brows=-0.2, tail=0.8, paw_raise=lambda tl, d: 0.5 * max(0, math.sin(tl * 5)) if lt('t6', 0.45) < tl < lt('t6', 0.65) else 0)])
story_end(EP, 't6')
# 15 the closing card: two cats walking the shiny path to the sunny corner
WXE = lin(1100, 1500, 0.0, 17.0)
EP.shot('end', set='walltop', lines=['w6'], pre=1.0, post=3.5, tod='sunset', late=1.0, music='wise',
        cam=move((1250, 1150, 1.25), (1300, 1090, 1.08)),
        props_back=[C('whisker', 'walk', WXE, YW + 4, WS, talk=0, phase=lambda tl, d: WXE(tl, d) * 0.05, tail_up=0.8, eye_open=0.6),
                    C('tiger', 'walk', lambda tl, d: WXE(tl, d) - 250, YW + 6, WS, talk=0,
                      phase=lambda tl, d: (WXE(tl, d) - 250) * 0.075, tail_up=1.0, eye_open=1.0)])
soften(EP, 'cold2', 'again', 'themselves', 'boring')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('path2', 'shredded', 'paws', 'anyway', 'boring', 'patch'), hold={'mine_go': 2.2, 'end': 1.8})
