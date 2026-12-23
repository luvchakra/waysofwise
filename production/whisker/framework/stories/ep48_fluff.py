"""Episode 48: The Secret That Flew Away (was: To Speak Little Is Natural) (gossip). Remade 2026-12-22 like season 2:
one little secret, a cushion full of fluff, and a dark step with room for two. Voices: ElevenLabs.
Episode-specific pieces live here: the tailor's shop front with a raised step (cats lie in the dark gap under it),
gossip speech bubbles that grow with each telling (lvl 1..3), a low brick wall with a row of giggling cats, flat ears
(catx flat=), the torn cushion, cotton fluff (burst from the cushion, drifting on the wind, settled tufts), the rooftop
backdrop with parapet (late= turns it to sunset), a washing line, ghost / silhouette cats (catx alpha=, sil=), the
closing 'season' card (silhouettes on a wall against the sun, text drawn by a patched overlay), line-synced times
(L0 / at, also for sfx), sounds giggle / whimper / powerdown / wind:N. Loads ep34_goodday.py for Tiger's kinked tail
and chime / pop / purr sounds."""
import math, random, os, importlib.util
import cairo
import numpy as np
import whisker.art as A
import whisker.engine as E
import whisker.score as SC
from whisker.engine import *
from whisker.remake import *
from whisker import voices

_sp = importlib.util.spec_from_file_location('ep34lib', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ep34_goodday.py'))
G = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(G)          # patches: kinked tail, no stock front drum, chime/chirp/pop/purr sounds

# count a line as over shortly after its last audible sample (clips end in up to a second of silence)



# ------------------------------------------------------------------ cast
GINGER = dict(body='#b85a26', shade='#8a3e18', light='#de8a4c', white='#efd6b0',
              eye='#ffe84a', ear='#d39484', stripe='#7a3210', notch=True, eye_size=0.95,
              head=0.94, line=(0.2, 0.09, 0.04), thin=0.76)          # Kesar, as in episodes 18, 32, 42
voices.VOICES['kaalu'] = dict(voice='am_michael', speed=1.0, pitch=0.97, formant='preserved',
                              eq='highpass=f=80,equalizer=f=2800:t=q:w=1.2:g=2', gain_db=0)
E.CAST['kesar'] = dict(pal=GINGER, voice='bruno', size=0.92, sub='#ffc9a0')
E.CAST['kaalu'] = dict(E.CAST['kaalu'], voice='kaalu30')

EP = Episode(
    id='ep48', title='The Secret That Flew Away',
    nugget='Poof! Secrets are fluffier than they look.',
    source='Tao Te Ching, chapter 23', tod='morning', rain=False, seed=48, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[whispers] One morning, Tiger told a secret. [amused] Just one little secret, to just one little cat.'),
    ('co2', 'narrator', '[playfully] And by the evening, it was everywhere. [softly] And it had grown!'),
    ('co3', 'narrator', '[whispers] And then, round the corner... came Bruno.'),
    ('n1', 'narrator', '[playfully] Tiger had a secret, and it was wriggling to get out.'),
    ('n2', 'narrator', "[softly] Last night, all the lights had gone out. [whispers] And under the tailor's step, Tiger saw somebody shaking. [surprised] It was Bruno. Big, strong Bruno!"),
    ('n2b', 'narrator', '[gently] Bruno was scared of the dark.'),
    ('t1', 'tiger', "[whispers] Megh! Don't tell anyone. [excited] Bruno is scared of the dark!"),
    ('m1', 'megh', "[whispers] Kaalu! Don't tell anyone. Bruno cries in the dark!"),
    ('k1', 'kaalu', "[whispers] Kesar! Don't tell anyone. [amused] Bruno cries for his mummy when the lights go out!"),
    ('n3', 'narrator', '[softly] And by the evening, the whole alley knew.'),
    ('n4', 'narrator', '[softly] Bruno came walking past the wall. All the cats went quiet. [whispers] And then... somebody giggled.'),
    ('n5a', 'narrator', "[sadly] Bruno's ears went flat."),
    ('n5b', 'narrator', "[softly] And the next day, he didn't come out at all."),
    ('n6', 'narrator', "[gently] Tiger's tummy felt all funny."),
    ('t2', 'tiger', '[small voice] I only said it to Megh. Just once. [sadly] Can I put it back?'),
    ('n7', 'narrator', "[softly] Whisker didn't say yes, and he didn't say no. [playfully] He went behind the dustbins, and he came back pulling an old cushion."),
    ('w1', 'whisker', '[warmly] Bring this up to the roof with me. [amused] And give it a really good shake.'),
    ('n8', 'narrator', '[excited] So Tiger did. One, two, three... whoosh!'),
    ('n9', 'narrator', "[laughs] Fluff! Fluff on the washing. Fluff on the wall. Fluff all the way down the lane. [amused] And one bit that Mithu couldn't catch."),
    ('w2', 'whisker', '[amused] Now, can you put it all back?'),
    ('t3', 'tiger', "[laughs] No! It's gone everywhere!"),
    ('t3b', 'tiger', "[small voice] Oh. [softly] Like Bruno's secret."),
    ('w3', 'whisker', "[softly] I let one fly away once, too. It was my best friend's. [gently] I never could catch it. [warmly] So I went and sat with him."),
    ('n10', 'narrator', '[softly] Tiger stayed on the roof for a long time, thinking.'),
    ('n11a', 'narrator', '[whispers] And that night, the lights went out again.'),
    ('n11b', 'narrator', "[softly] Tiger went down to the tailor's step, all by himself. Somebody big was there, breathing very fast. [gently] And Tiger lay down beside him."),
    ('b1', 'bruno', '[gruffly] What do you want?'),
    ('t4', 'tiger', "[softly] I'm sorry, Bruno. [whispers] I'm scared of the dark, too. Can I stay here?"),
    ('b2', 'bruno', '[gently] Hmm. [softly] Move up, then.'),
    ('n12', 'narrator', "[softly] So they breathed together, in... and out. [whispers] And the dark wasn't quite so big."),
    ('m2', 'megh', '[curious] Tiger! What did Bruno say to you last night?'),
    ('t5', 'tiger', "[happily] That one's Bruno's. Ask him!"),
    ('t6', 'tiger', "[giggles] Does a secret ever tickle your tongue? Mine does! [whispers] Bruno says I can tell you this one. [giggles] He snores!"),
    ('w4', 'whisker', "[amused] I've got a secret, too. [whispers] It's about a fish. [chuckles] And I'm keeping it."),
])

# ================================================================ sounds
_sfx0 = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR = SC.SR
    r = self.rng
    if name == 'giggle':
        tt = 0.0
        for k in range(6):
            dur = 0.13
            m = int(dur * SR); tm = np.arange(m) / SR
            f = (1250 - 70 * k) * (1 + 0.12 * np.sin(np.pi * tm / dur))
            ph = 2 * np.pi * np.cumsum(f) / SR
            s = (np.sin(ph) + 0.4 * np.sin(2 * ph)) * np.sin(np.pi * tm / dur) ** 1.5
            self.add(self.sfx, t + tt, s, 0.035)
            tt += 0.17
    elif name == 'whimper':
        for k in range(2):
            dur = 0.5
            m = int(dur * SR); tm = np.arange(m) / SR
            f = (640 - 190 * tm / dur) * (1 + 0.03 * np.sin(2 * np.pi * 9 * tm))
            ph = 2 * np.pi * np.cumsum(f) / SR
            s = (np.sin(ph) + 0.3 * np.sin(2 * ph)) * np.sin(np.pi * tm / dur) ** 0.8
            self.add(self.sfx, t + k * 0.75, SC.lp(s, 2200), 0.03)
    elif name == 'powerdown':
        dur = 1.1
        m = int(dur * SR); tm = np.arange(m) / SR
        f = 150 * np.exp(-tm * 2.2) + 30
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = np.sign(np.sin(ph)) * 0.5 + np.sin(ph)
        click = r.standard_normal(m) * np.exp(-tm * 90)
        self.add(self.sfx, t, SC.lp(s, 600) * np.exp(-tm * 2.6) + click * 0.6, 0.16)
    elif name.startswith('wind:'):
        dur = float(name[5:])
        m = int(dur * SR); tm = np.arange(m) / SR
        n = SC.lp(r.standard_normal(m), 520) - SC.lp(r.standard_normal(m), 90)
        sw = 0.55 + 0.45 * np.sin(2 * np.pi * 0.23 * tm + 1.0) * np.sin(2 * np.pi * 0.11 * tm)
        env = np.minimum(tm / 1.0, 1) * np.minimum((dur - tm) / 1.5, 1)
        self.add(self.sfx, t, n * sw * env, 0.16)
    else:
        _sfx0(self, t, name)


SC.Mix.sfx_at = _sfx


# ================================================================ helpers
def lin(a, b, t0, t1):
    return lambda tl, d: lerp(a, b, min(max((tl - t0) / (t1 - t0), 0), 1))


def sm(a, b, t0, t1):
    return lambda tl, d: lerp(a, b, smooth((tl - t0) / (t1 - t0)))


_SH = {}


def SHOT(name, **kw):
    s = EP.shot(name, **kw)
    _SH[name] = s
    return s


def L0(name, lid, k=0.0, plus=0.0):
    """Local time of a point inside a voice line (k = fraction of the line), valid once the episode is built."""
    s = _SH[name]
    return dict(s.line_at)[lid] + EP.L[lid]['dur'] * k + plus


def at(name, lid, k=0.0, plus=0.0):
    return lambda: L0(name, lid, k, plus)


_build0 = EP.build


def _build():
    ep = _build0()
    for s in ep.shots:
        s.sfx = [(t() if callable(t) else t, n) for t, n in s.sfx]
    return ep


EP.build = _build

# -- flat ears
FLAT = {}
_ears0 = A._ears


def _ears(ctx, P, hx, hy, hs, twitch=0.0, lw=4):
    f = FLAT.get(id(P), 0.0)
    if f <= 0.01:
        return _ears0(ctx, P, hx, hy, hs, twitch, lw)
    ctx.save()
    ctx.translate(hx, hy - 22 * hs)
    ctx.scale(1 + 0.3 * f, 1 - 0.6 * f)
    ctx.translate(-hx, -(hy - 22 * hs))
    _ears0(ctx, P, hx, hy, hs, twitch, lw)
    ctx.restore()


A._ears = _ears


def catx(ctx, x, y, s=1.0, t=0.0, char='tiger', pose='sit', flip=0, talk=1, face=1, phase=None, rot=0.0, blinks=1,
         alpha=1.0, flat=0.0, sil=None, clip=None, **kw):
    """A cat as a prop: mirrored (flip), rotated, lip-synced, ghosted (alpha), silhouetted (sil=colour), clipped."""
    if alpha <= 0.01:
        return
    P = E.CAST[char]['pal']
    s2 = s * E.CAST[char]['size']
    if talk:
        kw['mouth'] = max(kw.get('mouth', 0.0), EP.mouth(char, t))
    if blinks and 'eye_open' in kw:
        kw['eye_open'] = kw['eye_open'] * E.blink(t, sum(map(ord, char)) % 7 * 0.37)
    ctx.save()
    if clip:
        ctx.rectangle(clip[0], clip[1], clip[2] - clip[0], clip[3] - clip[1])
        ctx.clip()
    group = alpha < 0.999 or sil is not None
    if group:
        ctx.push_group()
    ctx.translate(x, y)
    if rot:
        ctx.rotate(rot)
    if flip:
        ctx.scale(-1, 1)
    ctx.translate(-x, -y)
    FLAT[id(P)] = flat
    seed = (sum(map(ord, char)) % 10) * 0.7
    if pose == 'sit':
        cat_sit(ctx, P, x, y, s2, t + seed, **E._only(cat_sit, kw))
    elif pose == 'curl':
        cat_curl(ctx, P, x, y, s2, t + seed, **E._only(cat_curl, kw))
    else:
        cat_walk(ctx, P, x, y, s2, t, phase=t * 7 if phase is None else phase, face=face, **E._only(cat_walk, kw))
    FLAT[id(P)] = 0.0
    if group:
        pat = ctx.pop_group()
        if sil is not None:
            setc(ctx, sil)
            ctx.mask(pat)
        else:
            ctx.set_source(pat)
            ctx.paint_with_alpha(alpha)
    ctx.restore()


def C(char, pose, x, y, sc, **kw):
    return ('catx', x, y, sc, dict(char=char, pose=pose, **kw))


def _tuft(ctx, x, y, r, a=1.0, seed=0):
    rnd = random.Random(seed)
    for k in range(4):
        ctx.arc(x + rnd.uniform(-0.7, 0.7) * r, y + rnd.uniform(-0.45, 0.45) * r, r * rnd.uniform(0.55, 0.9), 0, 2 * math.pi)
        setc(ctx, (1, 1, 0.98, a * 0.82))
        ctx.fill()


def _rr(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


# ---------------------------------------------------------------- the tailor's shop (full-frame backdrop)
GAP = (285, 1386, 795, 1562)          # the dark space under the step
GCLIP = (GAP[0], GAP[1], GAP[2], GAP[3] + 60)
LN = (0.2, 0.13, 0.1)


def shop(ctx, x=0, y=0, s=1.0, t=0.0):
    rnd = random.Random(48)
    ctx.rectangle(-500, -600, 2100, 2200)
    ctx.set_source(lin_grad(0, 0, 0, 1560, [(0, '#c9a678'), (1, '#dcbf92')]))
    ctx.fill()
    for _ in range(26):          # plaster patches
        px, py = rnd.uniform(-200, 1200), rnd.uniform(100, 1500)
        ellipse(ctx, px, py, rnd.uniform(30, 110), rnd.uniform(14, 40))
        setc(ctx, (0.55, 0.4, 0.26, 0.08))
        ctx.fill()
    for bx, by in ((60, 900), (930, 760), (980, 1250), (40, 1300)):      # showing bricks
        for j in range(3):
            for i in range(3 - j % 2):
                ctx.rectangle(bx + i * 62 + (j % 2) * 30, by + j * 30, 56, 24)
                setc(ctx, (0.64, 0.33, 0.22, 0.55))
                ctx.fill()
    # shutter
    ctx.rectangle(300, 700, 480, 632)
    fill_stroke(ctx, '#5f7f8c', 6, LN)
    for k in range(1, 16):
        ctx.move_to(304, 700 + k * 39.5)
        ctx.line_to(776, 700 + k * 39.5)
    setc(ctx, (0.25, 0.36, 0.42, 0.8))
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(500, 1290, 80, 26)
    fill_stroke(ctx, '#3c4a50', 3, LN)
    for fx in (270, 780):      # door frame
        ctx.rectangle(fx, 680, 32, 652)
        fill_stroke(ctx, '#7b5a3c', 5, LN)
    # sign
    ctx.rectangle(240, 548, 600, 124)
    fill_stroke(ctx, '#7a2e2a', 6, LN)
    ctx.rectangle(254, 562, 572, 96)
    setc(ctx, (1, 0.88, 0.6, 0.9))
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.select_font_face('Yatra One', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(74)
    e = ctx.text_extents('TAILOR')
    ctx.move_to(540 - e.x_advance / 2, 637)
    setc(ctx, '#ffe6b0')
    ctx.show_text('TAILOR')
    # a string of cloth scraps under the sign
    cols = ['#d9544a', '#f0b23e', '#4a9a8a', '#e9e2d0', '#7a5aa8', '#e88a3c', '#3f7fb5']
    for k in range(9):
        cx_ = 262 + k * 62
        sw = math.sin(t * 1.6 + k) * 5
        poly(ctx, [(cx_, 676), (cx_ + 46, 676), (cx_ + 23 + sw, 730)])
        fill_stroke(ctx, cols[k % len(cols)], 3, LN)
    # ground
    ctx.rectangle(-500, 1560, 2100, 900)
    ctx.set_source(lin_grad(0, 1560, 0, 1920, [(0, '#8d7762'), (1, '#77624f')]))
    ctx.fill()
    for k in range(7):
        yy = 1560 + 22 * (k + 1) ** 1.55
        ctx.move_to(-500, yy)
        ctx.line_to(1600, yy)
    for k in range(-4, 16):
        ctx.move_to(540 + (k - 5.5) * 120, 1560)
        ctx.line_to(540 + (k - 5.5) * 300, 2000)
    setc(ctx, (0.3, 0.22, 0.16, 0.3))
    ctx.set_line_width(3)
    ctx.stroke()
    # dark under the step
    ctx.rectangle(GAP[0] - 10, GAP[1], GAP[2] - GAP[0] + 20, GAP[3] - GAP[1])
    setc(ctx, '#2a1e17')
    ctx.fill()


def shopfront(ctx, x=0, y=0, s=1.0, t=0.0, shade=0.35):
    """Drawn over whoever is under the step: shadow, the slab and its two brick piers."""
    g = cairo.LinearGradient(0, GAP[1], 0, GAP[3] + 30)
    g.add_color_stop_rgba(0, 0.08, 0.05, 0.04, min(1, shade + 0.35))
    g.add_color_stop_rgba(0.5, 0.08, 0.05, 0.04, shade)
    g.add_color_stop_rgba(1, 0.08, 0.05, 0.04, 0.0)
    ctx.rectangle(GAP[0], GAP[1], GAP[2] - GAP[0], GAP[3] - GAP[1] + 30)
    ctx.set_source(g)
    ctx.fill()
    for px in (GAP[0] - 62, GAP[2]):
        ctx.rectangle(px, 1380, 62, 186)
        fill_stroke(ctx, '#a6543a', 5, LN)
        for j in range(1, 6):
            ctx.move_to(px, 1380 + j * 31)
            ctx.line_to(px + 62, 1380 + j * 31)
            ctx.move_to(px + (20 if j % 2 else 42), 1380 + (j - 1) * 31)
            ctx.line_to(px + (20 if j % 2 else 42), 1380 + j * 31)
        setc(ctx, (0.35, 0.16, 0.1, 0.7))
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.rectangle(GAP[0] - 84, 1326, GAP[2] - GAP[0] + 168, 60)
    fill_stroke(ctx, '#c2b9aa', 6, LN)
    ctx.rectangle(GAP[0] - 84, 1326, GAP[2] - GAP[0] + 168, 16)
    setc(ctx, (1, 1, 1, 0.25))
    ctx.fill()


def dark(ctx, x=0, y=0, s=1.0, t=0.0, a=0.4, col=(0.02, 0.03, 0.12)):
    if a <= 0.005:
        return
    ctx.rectangle(-900, -900, 3000, 3800)
    setc(ctx, (*col, a))
    ctx.fill()


def lampglow(ctx, x, y, s=1.0, t=0.0, a=1.0):
    if a <= 0.01:
        return
    ctx.set_source(rad_grad(x, y, 20, 900 * s, [(0, (1, 0.82, 0.45, 0.42 * a)), (0.5, (1, 0.75, 0.4, 0.14 * a)), (1, (1, 0.7, 0.3, 0))]))
    ctx.rectangle(-900, -900, 3000, 3800)
    ctx.fill()


def tears(ctx, x, y, s=1.0, t=0.0, a=1.0, rate=1.2):
    if a <= 0.01:
        return
    for k in range(3):
        u = (t * rate + k / 3) % 1
        px, py = x + (k - 1) * 9 * s, y + u * 70 * s
        ctx.move_to(px, py - 12 * s)
        ctx.curve_to(px + 9 * s, py, px + 7 * s, py + 9 * s, px, py + 9 * s)
        ctx.curve_to(px - 7 * s, py + 9 * s, px - 9 * s, py, px, py - 12 * s)
        setc(ctx, (0.62, 0.84, 1.0, a * (1 - u) ** 0.6))
        ctx.fill()


def puff(ctx, x, y, s=1.0, t=0.0, rate=2.2, a=1.0, dirx=1.0):
    """Little breath marks: fast when frightened, slow when calm."""
    if a <= 0.01:
        return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    u = (t * rate) % 1
    for k in range(2):
        r = (16 + 30 * u + k * 14) * s
        ctx.new_path()
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(dirx, 1)
        ctx.arc(0, 0, r, -0.6, 0.6)
        ctx.restore()
        setc(ctx, (0.9, 0.95, 1.0, a * (1 - u) * 0.75))
        ctx.set_line_width(4 * s)
        ctx.stroke()


# ---------------------------------------------------------------- gossip bubble
def gossip(ctx, x, y, s=1.0, t=0.0, a=1.0, lvl=1, px=0.0):
    """Speech bubble with Bruno in it. lvl 1: one tear; 2: streams; 3: bawling 'MAA!'. px: pointer offset -1..1."""
    if a <= 0.02:
        return
    k = a * (1 + 0.2 * math.sin(min(a, 1) * math.pi))
    y = y + math.sin(t * 1.7 + x * 0.01) * 4 * s
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s * k, s * k)
    ln = (0.3, 0.26, 0.3)
    ctx.new_path()
    ctx.move_to(px * 60 - 26, 84)
    ctx.line_to(px * 130, 150)
    ctx.line_to(px * 60 + 26, 84)
    ctx.close_path()
    ellipse(ctx, 0, 0, 132, 100)
    setc(ctx, ln)
    ctx.set_line_width(10)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke_preserve()
    setc(ctx, (1, 1, 1, 1))
    ctx.fill()
    ctx.save()
    ellipse(ctx, 0, 0, 128, 96)
    ctx.clip()
    if lvl >= 1:      # the dark, behind him
        ctx.rectangle(-140, -110, 280, 220)
        setc(ctx, (0.16, 0.18, 0.36, 0.2 + 0.22 * lvl))
        ctx.fill()
        ctx.arc(-84, -52, 17, 0, 2 * math.pi)
        setc(ctx, (1, 0.96, 0.75, 0.95))
        ctx.fill()
        ctx.arc(-76, -57, 15, 0, 2 * math.pi)
        setc(ctx, (0.3, 0.32, 0.5, 1))
        ctx.fill()
    hs = 0.6
    hy = 26
    shake = math.sin(t * 21) * (0, 0.6, 2.2, 5.0)[lvl]
    A.draw_head(ctx, A.BRUNO, shake + 12, hy, hs, eye_open=(1.0, 1.1, 0.5, 0.15)[lvl], look=(0, 0.3),
                mouth=(0, 0.1, 0.5, 1.0)[lvl], brows=-0.9, smile=-0.6 if lvl < 3 else 0.0)
    if lvl == 1:
        tears(ctx, shake - 14, hy + 2, 0.5, t, 1.0, 0.7)
    else:
        for sx in (-1, 1):
            tears(ctx, shake + 12 + sx * 26 * hs / 0.6, hy + 2, 0.55 if lvl == 2 else 0.8, t + sx * 0.2, 1.0, 1.0 + 0.6 * lvl)
    ctx.restore()
    if lvl == 3:
        ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        ctx.set_font_size(46)
        ctx.save()
        ctx.translate(26, -48)
        ctx.rotate(-0.12 + 0.04 * math.sin(t * 9))
        ctx.move_to(0, 0)
        ctx.text_path('MAA!')
        setc(ctx, (1, 1, 1, 1))
        ctx.set_line_width(8)
        ctx.stroke_preserve()
        setc(ctx, '#d43a2f')
        ctx.fill()
        ctx.restore()
    ctx.restore()


def hee(ctx, x, y, s=1.0, t=0.0, a=1.0, txt='hee hee'):
    if a <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y - 14 * s * a + math.sin(t * 11 + x) * 4)
    ctx.rotate(-0.1 + 0.05 * math.sin(t * 7 + x))
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(44 * s)
    e = ctx.text_extents(txt)
    ctx.move_to(-e.x_advance / 2, 0)
    ctx.text_path(txt)
    setc(ctx, (0.15, 0.08, 0.06, 0.85 * a))
    ctx.set_line_width(8 * s)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke_preserve()
    setc(ctx, (1, 0.93, 0.6, a))
    ctx.fill()
    ctx.restore()


# ---------------------------------------------------------------- low brick wall
def lowwall(ctx, x, y, s=1.0, t=0.0, w=620, h=210):
    ctx.rectangle(x, y, w, h)
    fill_stroke(ctx, '#a85a40', 5, LN)
    ctx.save()
    ctx.rectangle(x, y, w, h)
    ctx.clip()
    bh = 34
    for j in range(int(h / bh) + 1):
        ctx.move_to(x, y + j * bh)
        ctx.line_to(x + w, y + j * bh)
        for i in range(int(w / 84) + 2):
            bx = x + i * 84 + (42 if j % 2 else 0)
            ctx.move_to(bx, y + j * bh)
            ctx.line_to(bx, y + (j + 1) * bh)
    setc(ctx, (0.36, 0.17, 0.11, 0.6))
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.restore()
    ctx.rectangle(x - 10, y - 20, w + 20, 26)
    fill_stroke(ctx, '#c9b49a', 5, LN)


# ---------------------------------------------------------------- cushion and fluff
def cushion(ctx, x, y, s=1.0, t=0.0, torn=0.3, rot=0.0, limp=0.0):
    """(x, y) = centre of the base. torn 0..1: how much fluff shows. limp: emptied."""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s * (1 - 0.55 * limp))
    w, h = 190, 120
    if torn > 0.02:
        for k in range(5):
            _tuft(ctx, -30 + k * 22, -h + 6 - 10 * torn, 20 + 16 * torn, 1.0 * (1 - limp), seed=k)
    _rr(ctx, -w / 2, -h, w, h, 34)
    fill_stroke(ctx, '#9c3b4a', 5, LN)
    ctx.save()
    _rr(ctx, -w / 2, -h, w, h, 34)
    ctx.clip()
    for k in range(-3, 8):
        ctx.move_to(-w / 2 + k * 34, -h)
        ctx.line_to(-w / 2 + k * 34 + 60, 0)
    setc(ctx, (0.95, 0.7, 0.4, 0.35))
    ctx.set_line_width(7)
    ctx.stroke()
    ctx.restore()
    ctx.rectangle(-70, -60, 54, 46)      # a patch
    fill_stroke(ctx, '#d9a441', 3, LN)
    ctx.set_dash([7, 6])
    ctx.rectangle(-64, -54, 42, 34)
    setc(ctx, (0.3, 0.15, 0.1, 0.8))
    ctx.set_line_width(2.5)
    ctx.stroke()
    ctx.set_dash([])
    # the tear
    ctx.move_to(-10, -h - 2)
    ctx.line_to(8, -h + 22)
    ctx.line_to(26, -h + 4)
    ctx.line_to(44, -h + 30 + 20 * torn)
    ctx.line_to(60, -h - 2)
    setc(ctx, '#3a1218')
    ctx.set_line_width(5)
    ctx.stroke()
    if torn > 0.02 and limp < 0.9:
        for k in range(3):
            _tuft(ctx, 6 + k * 20, -h + 4, 13 + 10 * torn, 1 - limp, seed=10 + k)
    ctx.restore()


def burst(ctx, x, y, s=1.0, t=0.0, tl=0.0, t0=0.0, n=170, span=6.0, wind=1.0):
    """Fluff pouring out of the cushion at (x, y) from local time t0, carried up and away by the wind."""
    rnd = random.Random(5)
    for i in range(n):
        b = t0 + rnd.uniform(0, span)
        vx, vy = rnd.uniform(70, 330) * wind, rnd.uniform(-240, 40)
        ph, r = rnd.uniform(0, 6.3), rnd.uniform(7, 19)
        side = -1 if rnd.random() < 0.3 else 1
        age = tl - b
        if age < 0:
            continue
        px = x + side * vx * age ** 0.9 + math.sin(age * 2.1 + ph) * 26
        py = y + vy * age ** 0.85 + math.sin(age * 1.6 + ph * 2) * 22 + 12 * age
        if px < -120 or px > 1220 or py < -150:
            continue
        _tuft(ctx, px, py, r * s * (1 - min(age / 14, 0.5)), min(age / 0.2, 1), seed=i)


def drift(ctx, x=0, y=0, s=1.0, t=0.0, a=1.0, n=60, y0=500, y1=1750, speed=1.0, size=1.0, seed=9):
    """Fluff drifting across the whole frame on the wind."""
    if a <= 0.01:
        return
    rnd = random.Random(seed)
    for i in range(n):
        bx, by = rnd.uniform(0, 1500), rnd.uniform(y0, y1)
        vx, vy = rnd.uniform(40, 130) * speed, rnd.uniform(-14, 14) * speed
        ph, r = rnd.uniform(0, 6.3), rnd.uniform(6, 16) * size
        px = (bx + vx * t) % 1500 - 200
        py = by + vy * math.sin(t * 0.3 + ph) * 6 + math.sin(t * 1.3 + ph) * 28
        dep = 0.6 + 0.4 * (by - y0) / max(y1 - y0, 1)
        _tuft(ctx, px, py, r * dep * s, a, seed=i)


SETTLED = [(118, 1190, 15), (232, 1206, 12), (330, 1436, 14), (455, 1830, 16), (610, 1612, 13), (760, 1420, 12),
           (905, 1180, 14), (980, 1702, 15), (700, 1065, 9), (520, 1080, 8), (84, 1560, 13), (1010, 1400, 12),
           (270, 1730, 14), (835, 1850, 15), (600, 1300, 10), (420, 1200, 9)]


def settled(ctx, x=0, y=0, s=1.0, t=0.0, a=1.0, pts=None, k=1.0):
    """Tufts that have landed. k 0..1: how many of them have arrived yet."""
    pts = pts or SETTLED
    for i, (px, py, r) in enumerate(pts):
        ai = a * smooth(k * len(pts) - i)
        if ai > 0.02:
            _tuft(ctx, px + math.sin(t * 1.1 + i) * 2, py, r * s, ai, seed=i)


def wline(ctx, x, y, s=1.0, t=0.0, w=860, tufts=0.0):
    """Washing line across the lane with clothes; tufts 0..1 = fluff caught on it."""
    sag = 46
    pts = [(x + w * u, y + sag * 4 * u * (1 - u) - 30 * u) for u in [i / 20 for i in range(21)]]
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    setc(ctx, (0.25, 0.2, 0.18, 0.9))
    ctx.set_line_width(3)
    ctx.stroke()
    cols = ['#e9e2d0', '#d9544a', '#f0b23e', '#4a9a8a', '#e9e2d0', '#7a5aa8']
    for k, u in enumerate((0.1, 0.25, 0.42, 0.58, 0.74, 0.9)):
        px, py = x + w * u, y + sag * 4 * u * (1 - u) - 30 * u
        sw = math.sin(t * 1.5 + k * 1.3) * 10
        cw, ch = (70, 92) if k % 2 else (88, 74)
        poly(ctx, [(px - cw / 2, py), (px + cw / 2, py), (px + cw / 2 + sw, py + ch), (px - cw / 2 + sw, py + ch)])
        fill_stroke(ctx, cols[k], 3, LN)
        if tufts > 0.02:
            _tuft(ctx, px + 8, py - 2, 13, smooth(tufts * 6 - k), seed=k)
            _tuft(ctx, px + cw * 0.9, py + 6 + 8 * u, 9, smooth(tufts * 6 - k - 0.5), seed=20 + k)


# ---------------------------------------------------------------- the roof (full-frame backdrop)
ROOF_Y = 1448          # cats sit here on the parapet


def roof(ctx, x=0, y=0, s=1.0, t=0.0, late=0.0):
    ctx.rectangle(-500, -700, 2100, 2400)
    ctx.set_source(lin_grad(0, -100, 0, 1420, [(0, mix('#5f9fd6', '#4a2a56', late)), (0.55, mix('#a9d4ee', '#e0705a', late)),
                                               (1, mix('#fff0cc', '#ffc27a', late))]))
    ctx.fill()
    sx, sy = lerp(860, 800, late), lerp(420, 1150, late)
    ctx.set_source(rad_grad(sx, sy, 10, 520, [(0, (1, 0.97, 0.82, 0.95)), (0.22, (1, 0.9, 0.6, 0.5)), (1, (1, 0.8, 0.5, 0))]))
    ctx.rectangle(-500, -700, 2100, 2400)
    ctx.fill()
    rnd = random.Random(3)
    for k in range(6):
        cx_ = (rnd.uniform(-100, 1180) + t * rnd.uniform(8, 16)) % 1500 - 200
        cy_ = rnd.uniform(200, 820)
        for j in range(5):
            setc(ctx, mix('#ffffff', '#ffd0a8', late), 0.4)
            ellipse(ctx, cx_ + j * 44 - 88, cy_ + rnd.uniform(-10, 10), rnd.uniform(56, 96), rnd.uniform(18, 28))
            ctx.fill()
    # other rooftops, far then near
    for layer, (base, hz, col0, col1) in enumerate(((1180, 0.55, '#c9c4c8', '#a26a6a'), (1290, 0.25, '#c2a98e', '#7a4a52'))):
        rnd = random.Random(40 + layer)
        bx = -160
        while bx < 1240:
            bw = rnd.uniform(110, 210)
            top = base - rnd.uniform(0, 190)
            col = mix(mix(col0, '#ffffff', hz * 0.5), col1, late * 0.8)
            ctx.rectangle(bx, top, bw, 1500 - top)
            fill_stroke(ctx, col, 3, (0.3, 0.22, 0.2, 0.5))
            if rnd.random() < 0.55:      # water tank
                tx = bx + rnd.uniform(14, bw - 60)
                ctx.rectangle(tx, top - 44, 46, 40)
                fill_stroke(ctx, mix('#2e2a2c', col, 0.45), 3, (0.2, 0.15, 0.15, 0.6))
            if rnd.random() < 0.4:       # antenna
                ax = bx + rnd.uniform(10, bw - 10)
                ctx.move_to(ax, top)
                ctx.line_to(ax, top - 80)
                ctx.move_to(ax - 18, top - 66)
                ctx.line_to(ax + 18, top - 66)
                setc(ctx, (0.25, 0.2, 0.2, 0.6))
                ctx.set_line_width(3)
                ctx.stroke()
            for wy in range(int(top) + 34, 1420, 74):
                for wx in range(int(bx) + 22, int(bx + bw) - 30, 56):
                    if rnd.random() < 0.6:
                        ctx.rectangle(wx, wy, 24, 32)
                        setc(ctx, mix('#6b7f92', '#ffcf7a', late * (0.4 + 0.6 * rnd.random())), 0.75)
                        ctx.fill()
            bx += bw + rnd.uniform(-10, 26)
    # the parapet
    ctx.rectangle(-500, ROOF_Y + 44, 2100, 900)
    ctx.set_source(lin_grad(0, ROOF_Y, 0, 1920, [(0, mix('#c8a47c', '#9a5c4a', late)), (1, mix('#a8845f', '#6e3e3a', late))]))
    ctx.fill()
    rnd = random.Random(7)
    for _ in range(18):
        bx, by = rnd.uniform(-100, 1100), rnd.uniform(ROOF_Y + 80, 1900)
        ctx.rectangle(bx, by, 64, 26)
        setc(ctx, (0.6, 0.3, 0.2, 0.3))
        ctx.fill()
    ctx.rectangle(-500, ROOF_Y - 8, 2100, 54)
    fill_stroke(ctx, mix('#ead9bd', '#d79a78', late), 5, LN)


# ---------------------------------------------------------------- season card backdrop
def sunwall(ctx, x=0, y=0, s=1.0, t=0.0, tl=0.0):
    ctx.rectangle(-500, -700, 2100, 3000)
    ctx.set_source(lin_grad(0, 0, 0, 1400, [(0, '#2c1a44'), (0.42, '#8a3550'), (0.72, '#e9784a'), (1, '#ffd27a')]))
    ctx.fill()
    sy = 1170 + 4 * tl
    ctx.set_source(rad_grad(540, sy, 40, 760, [(0, (1, 0.95, 0.7, 0.9)), (0.3, (1, 0.72, 0.4, 0.45)), (1, (1, 0.6, 0.3, 0))]))
    ctx.rectangle(-500, -700, 2100, 3000)
    ctx.fill()
    ctx.arc(540, sy, 215, 0, 2 * math.pi)
    ctx.set_source(lin_grad(0, sy - 215, 0, sy + 215, [(0, '#fff6c8'), (1, '#ffc35e')]))
    ctx.fill()
    rnd = random.Random(11)
    for k in range(5):
        cx_ = (rnd.uniform(-100, 1180) + t * rnd.uniform(5, 10)) % 1500 - 200
        cy_ = rnd.uniform(850, 1080)
        for j in range(5):
            setc(ctx, (1, 0.75, 0.55, 0.3))
            ellipse(ctx, cx_ + j * 50 - 100, cy_ + rnd.uniform(-8, 8), rnd.uniform(60, 110), rnd.uniform(12, 20))
            ctx.fill()
    rnd = random.Random(21)
    bx = -160
    while bx < 1240:      # far town
        bw = rnd.uniform(90, 190)
        top = 1290 - rnd.uniform(0, 130)
        ctx.rectangle(bx, top, bw, 400)
        setc(ctx, (0.42, 0.17, 0.26, 0.92))
        ctx.fill()
        if rnd.random() < 0.5:
            ctx.rectangle(bx + rnd.uniform(10, bw - 50), top - 34, 38, 34)
            ctx.fill()
        bx += bw + rnd.uniform(-8, 20)
    for k in range(3):      # birds going home
        bxp = 240 + k * 70 + tl * 16
        byp = 760 - k * 34 + math.sin(t * 1.2 + k) * 6
        fl = math.sin(t * 7 + k) * 9
        ctx.move_to(bxp - 18, byp - fl)
        ctx.curve_to(bxp - 8, byp - 8, bxp - 2, byp, bxp, byp + 2)
        ctx.curve_to(bxp + 2, byp, bxp + 8, byp - 8, bxp + 18, byp - fl)
        setc(ctx, (0.2, 0.08, 0.16, 0.85))
        ctx.set_line_width(3.5)
        ctx.stroke()
    ctx.rectangle(-500, 1392, 2100, 900)      # the wall
    setc(ctx, '#1e0f1c')
    ctx.fill()
    ctx.rectangle(-500, 1380, 2100, 16)
    setc(ctx, (1, 0.72, 0.4, 0.55))
    ctx.fill()


def sdrum(ctx, x=120, y=1720, s=1.05, t=0.0):
    A.drum(ctx, x, y, s)


PROPS.update(catx=catx, shop=shop, shopfront=shopfront, dark=dark, lampglow=lampglow, tears=tears, puff=puff,
             gossip=gossip, hee=hee, lowwall=lowwall, cushion=cushion, burst=burst, drift=drift, settled=settled,
             wline=wline, roof=roof, sunwall=sunwall, sdrum=sdrum)

# -- the closing season card
# ================================================================ staging
BASE = dict(puddle_on=False, wet=0.5)
BARE = dict(props=False, puddle_on=False, wet=0.3, rays=0.0)
CS = 0.72
COOL = (0.96, 1.0, 1.04)
SOFT = (1.03, 1.0, 0.95)
WARM = (1.06, 0.99, 0.9)
GOLD = (1.09, 0.98, 0.84)
GREY = (0.93, 0.96, 1.0)
DUSKY = (0.86, 0.84, 0.98)
NIGHT = (0.6, 0.66, 0.95)
DRUM = ('sdrum', 120, 1720, 1.05)
W_DRUM = (128, 1500)
FULL = (540, 960, 1.0)


def Wd(**k):          # Whisker on the drum
    k.setdefault('eye_open', 0.5)
    k.setdefault('head_lift', 0.4)
    k.setdefault('look', (-0.6, 0.1))
    return C('whisker', 'curl', *W_DRUM, 0.6, flip=1, **k)


def Tg(x, y, sc=CS, **k):
    k.setdefault('eye_open', 1.0)
    return C('tiger', 'sit', x, y, sc, **k)


# ---------------------------------------------------------------- shots
BUBS = [(250, 1010, 0.8, 0.3), (640, 880, 0.62, 0.7), (880, 1100, 0.85, 1.1), (460, 1290, 0.9, 1.5), (760, 1420, 0.75, 1.9),
        (180, 1380, 0.7, 2.2)]
CATS4 = [C('megh', 'sit', 300, 1640, 0.66, talk=0, eye_open=1.0, look=(0.6, 0)),
         C('kesar', 'sit', 470, 1660, 0.66, talk=0, eye_open=1.0, look=(-0.6, 0)),
         C('mithu', 'sit', 780, 1700, 0.7, talk=0, eye_open=1.2, look=(0.5, 0)),
         C('kaalu', 'sit', 930, 1690, 0.7, talk=0, eye_open=1.0, look=(-0.6, 0), smile=0.5)]
SHOT('cold1', lines=['co1'], pre=0.4, post=0.4, music='playful', tint=SOFT, **BASE, cam=move((540, 1400, 1.8), (540, 1390, 2.05)),
     sfx=[(at('cold1', 'co1', 0.5), 'pop')],
     props_back=[Tg(430, 1700, look=(0.8, 0.0), tilt=0.12, head_dx=10, smile=0.6, paw_raise=0.6),
                 C('megh', 'sit', 660, 1700, CS, talk=0, eye_open=1.2, look=(-0.8, 0.0), tilt=-0.08)],
     props_front=[('gossip', 520, 1300, 1.0, dict(lvl=1, px=-0.6, a=lambda tl, d: smooth((tl - L0('cold1', 'co1', 0.5)) / 0.3)))])
SHOT('cold2', lines=['co2'], pre=0.2, post=0.4, tod='sunset', tint=WARM, **BASE, cam=move((540, 1280, 1.05), (540, 1300, 1.18)),
     sfx=[(b[3] + 0.4, 'pop') for b in BUBS], props_back=[DRUM] + CATS4,
     props_front=[('gossip', bx, by, bs, dict(lvl=3, px=0.0, a=sm(0, 1, bt + 0.4, bt + 0.7))) for bx, by, bs, bt in BUBS])
SHOT('cliffhanger', lines=['co3'], pre=0.3, post=1.3, tod='sunset', tint=WARM, music='tension', **BASE,
     cam=move((560, 1420, 1.35), (560, 1470, 1.7)),
     props_back=[('lowwall', 440, 1440, 1.0, dict(w=700, h=250))] + [
         C(c, 'sit', x_, 1424, 0.56, talk=0, look=(-0.8, 0.6), eye_open=1.25)
         for c, x_ in (('megh', 520), ('kaalu', 660), ('kesar', 810), ('mithu', 950))] + [
         C('bruno', 'walk', lambda tl, d: lerp(-140, 400, smooth((tl - 0.8) / 3.4)), 1790, 0.86, face=1, talk=0, swagger=0.6,
           phase=lambda tl, d: 6.5 * min(max(tl - 0.8, 0), 3.4), eye_open=1.0)])
intro_slot(EP, tint=SOFT, **BASE, props_back=[DRUM, Wd(eye_open=0.0)])

SHOT('title', dur=4.4, cam=move((540, 1400, 1.15), (560, 1500, 1.45)), music='intro', tint=SOFT, **BASE,
     props_back=[DRUM, Wd(eye_open=0.0), Tg(560, 1700, smile=0.8, look=lambda tl, d: (0.8 * math.sin(tl * 1.3), 0.0),
                                            tail=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 5))])

SHOT('secret', lines=['n1'], pre=0.2, post=0.3, music='playful', tint=SOFT, **BASE,
     cam=move((560, 1580, 2.3), (560, 1590, 2.7)),
     props_back=[Tg(560, 1700, smile=1.0, brows=0.5, look=lambda tl, d: (0.9 * math.sin(tl * 1.8), 0.1),
                    tilt=lambda tl, d: 0.06 * math.sin(tl * 1.8), tail=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 6))])

# -- last night: the power cut
CUT1 = 1.3
BR_IN = dict(char='bruno', pose='curl', clip=GCLIP)
BX, BY, BS = 470, 1566, 0.66


def bruno_in(**k):
    k.setdefault('eye_open', 1.15)
    k.setdefault('head_lift', 0.35)
    k.setdefault('look', (0.6, 0.0))
    return ('catx', k.pop('x', BX), BY, BS, dict(BR_IN, flip=1, **k))


SHOT('cut', lines=['n2'], pre=0.3, post=0.2, music='tension', set='alley', tod='night', tint=NIGHT, **BARE,
     cam=cuts((0, (540, 960, 1.0), (540, 962, 1.02)), (4.6, (545, 1390, 1.62), (545, 1400, 1.78)), by_hand=True),
     sfx=[(CUT1 - 0.1, 'powerdown'), (4.4, 'whimper'), (7.2, 'whimper'), (2.0, 'footsteps')],
     props_back=[('shop', 0, 0, 1.0),
                 bruno_in(x=lambda tl, d: BX + math.sin(tl * 31) * 2.5, flat=0.8),
                 ('tears', BX + 96, BY - 62, 0.7, dict(a=lambda tl, d: smooth((tl - L0('cut', 'n2', 0.62)) / 0.8))),
                 ('shopfront', 0, 0, 1.0, dict(shade=0.25)),
                 C('tiger', 'walk', lin(1260, 985, 2.0, 4.6), 1640, 0.8, face=-1, tail_up=0.6,
                   phase=lambda tl, d: tl * 7 if tl < 4.6 else 0.0, eye_open=1.25, head_down=sm(0, 0.3, 4.6, 5.2))],
     props_front=[('lampglow', 900, 500, 1.0, dict(a=lambda tl, d: 1.0 if tl < CUT1 else 0.0)),
                  ('dark', 0, 0, 1.0, dict(a=lambda tl, d: 0.08 if tl < CUT1 else 0.4))])

SHOT('scared', lines=['n2b'], pre=0.2, post=0.3, tod='night', tint=NIGHT, **BARE,
     cam=move((545, 1420, 2.0), (545, 1440, 2.3)), sfx=[(0.5, 'whimper')],
     props_back=[('shop', 0, 0, 1.0),
                 bruno_in(x=lambda tl, d: BX + math.sin(tl * 31) * 2.5, flat=0.9),
                 ('tears', BX + 96, BY - 62, 0.7, dict(a=1.0)),
                 ('puff', BX + 150, BY - 46, 0.8, dict(rate=2.6)),
                 ('shopfront', 0, 0, 1.0, dict(shade=0.25))],
     props_front=[('dark', 0, 0, 1.0, dict(a=0.36))])

# -- the telling, three times, a little bigger each time
SHOT('tell1', lines=['t1'], pre=0.2, post=0.3, music='playful', tint=SOFT, **BASE,
     cam=move((540, 1400, 1.9), (540, 1390, 2.05)), sfx=[(at('tell1', 't1', 0.45), 'pop')],
     props_back=[Tg(430, 1700, look=(0.8, 0.0), tilt=0.12, head_dx=10, smile=0.6, paw_raise=0.6),
                 C('megh', 'sit', 660, 1700, CS, eye_open=sm(1.0, 1.3, 2.0, 2.6), look=(-0.8, 0.0), tilt=-0.08,
                   mouth=lambda tl, d: 0.5 * smooth((tl - L0('tell1', 't1', 0.75)) / 0.3))],
     props_front=[('gossip', 520, 1300, 1.0, dict(lvl=1, px=-0.6, a=lambda tl, d: smooth((tl - L0('tell1', 't1', 0.45)) / 0.3)))])

SHOT('tell2', lines=['m1'], pre=0.2, post=0.3, tint=SOFT, **BASE,
     cam=move((745, 1170, 2.3), (745, 1160, 2.45)), sfx=[(at('tell2', 'm1', 0.45), 'pop')],
     props_back=[C('megh', 'sit', 650, 1450, 0.6, look=(0.8, 0.0), tilt=0.12, head_dx=8, smile=0.6, eye_open=1.0),
                 C('kaalu', 'sit', 840, 1450, 0.6, eye_open=sm(1.0, 1.3, 2.0, 2.6), look=(-0.8, 0.0), tilt=-0.08,
                   mouth=lambda tl, d: 0.5 * smooth((tl - L0('tell2', 'm1', 0.8)) / 0.3))],
     props_front=[('gossip', 742, 1085, 1.0, dict(lvl=2, px=-0.6, a=lambda tl, d: smooth((tl - L0('tell2', 'm1', 0.45)) / 0.3)))])

SHOT('tell3', lines=['k1'], pre=0.2, post=0.4, tint=SOFT, **BASE,
     cam=move((350, 1130, 2.2), (350, 1120, 2.3)), sfx=[(at('tell3', 'k1', 0.35), 'pop')],
     props_back=[C('kaalu', 'sit', 250, 1470, 0.6, look=(0.8, 0.0), tilt=0.12, head_dx=8, smile=0.6, eye_open=1.0),
                 C('kesar', 'sit', 455, 1470, 0.6, talk=0, eye_open=sm(1.0, 1.35, 2.5, 3.1), look=(-0.8, 0.0), tilt=-0.08,
                   mouth=lambda tl, d: 0.7 * smooth((tl - L0('tell3', 'k1', 0.8)) / 0.3))],
     props_front=[('gossip', 352, 1085, 1.0, dict(lvl=3, px=-0.5, a=lambda tl, d: smooth((tl - L0('tell3', 'k1', 0.35)) / 0.3)))])

BUBS = [(250, 1010, 0.8, 0.3), (640, 880, 0.62, 0.7), (880, 1100, 0.85, 1.1), (460, 1290, 0.9, 1.5), (760, 1420, 0.75, 1.9),
        (180, 1380, 0.7, 2.2)]
SHOT('knew', lines=['n3'], pre=0.3, post=0.4, tod='sunset', tint=WARM, music='tension', **BASE,
     cam=move((540, 1280, 1.05), (540, 1300, 1.15)), sfx=[(b[3], 'pop') for b in BUBS],
     props_back=[DRUM, C('megh', 'sit', 300, 1640, 0.66, eye_open=1.0, look=(0.6, 0)),
                 C('kesar', 'sit', 470, 1660, 0.66, talk=0, eye_open=1.0, look=(-0.6, 0)),
                 C('mithu', 'sit', 780, 1700, 0.7, eye_open=1.2, look=(0.5, 0)),
                 C('kaalu', 'sit', 930, 1690, 0.7, talk=0, eye_open=1.0, look=(-0.6, 0), smile=0.5)],
     props_front=[('gossip', bx, by, bs, dict(lvl=3, px=0.0, a=sm(0, 1, bt, bt + 0.3))) for bx, by, bs, bt in BUBS])

# -- Bruno walks past the wall
WALLY = 1440
ROW = [('megh', 520), ('kaalu', 660), ('kesar', 810), ('mithu', 950)]
GIG = lambda: L0('walk', 'n4', 0.86)
QUIET = lambda: L0('walk', 'n4', 0.55)
BWX = lambda tl, d: lerp(-140, 560, min(tl / max(QUIET() + 0.6, 1), 1))


def row(giggle):
    out = []
    for i, (c, x_) in enumerate(ROW):
        g = (lambda tl, d: smooth((tl - GIG()) / 0.3)) if giggle else 0.0
        out.append(C(c, 'sit', x_, WALLY - 16, 0.56, talk=0,
                     look=lambda tl, d, x_=x_: (max(-1, min(1, (BWX(tl, d) - x_) / 260)), 0.75),
                     eye_open=(lambda tl, d, i=i: 1.0 - 0.6 * smooth((tl - GIG() - 0.1 * i) / 0.3)) if giggle else 1.0,
                     smile=(lambda tl, d: smooth((tl - GIG()) / 0.3)) if giggle else 0.0,
                     mouth=(lambda tl, d, i=i: 0.5 * smooth((tl - GIG()) / 0.3) * abs(math.sin(tl * 9 + i))) if giggle else 0.0,
                     head_dy=(lambda tl, d, i=i: 4 * smooth((tl - GIG()) / 0.3) * math.sin(tl * 12 + i)) if giggle else 0.0))
    return out


HEES = [('hee', 590, 1210, 1.0, dict(a=lambda tl, d: smooth((tl - GIG()) / 0.25))),
        ('hee', 880, 1190, 0.9, dict(a=lambda tl, d: smooth((tl - GIG() - 0.5) / 0.25), txt='hee hee hee'))]
SHOT('walk', lines=['n4'], pre=0.2, post=0.9, tod='sunset', tint=WARM, **BASE,
     cam=move((560, 1420, 1.35), (590, 1440, 1.6), 3.0, 8.0),
     sfx=[(0.3, 'footsteps'), (2.4, 'footsteps'), (at('walk', 'n4', 0.86, 0.05), 'giggle'), (at('walk', 'n4', 0.86, 0.75), 'giggle')],
     props_back=[('lowwall', 440, WALLY, 1.0, dict(w=700, h=250))] + row(True) + [
         C('bruno', 'walk', BWX, 1790, 0.86, face=1, talk=0, swagger=lambda tl, d: 0.6 * (1 - smooth((tl - QUIET()) / 0.6)),
           phase=lambda tl, d: min(tl, QUIET() + 0.6) * 6.5, eye_open=1.0,
           head_down=lambda tl, d: 0.5 * smooth((tl - GIG()) / 0.6), tail_up=lambda tl, d: 1 - 0.8 * smooth((tl - GIG()) / 0.6),
           flat=lambda tl, d: smooth((tl - GIG() - 0.1) / 0.5))],
     props_front=HEES)

SHOT('flat', lines=['n5a'], pre=0.2, post=0.5, tod='sunset', tint=WARM, music='sad', **BASE,
     cam=move((560, 1470, 1.75), (560, 1500, 1.95)),
     props_back=[('lowwall', 440, WALLY, 1.0, dict(w=700, h=250))] + [
                     C(c, 'sit', x_, WALLY - 16, 0.56, talk=0, look=(0.2, 0.8), eye_open=0.8) for c, x_ in ROW] + [
                 C('bruno', 'sit', 560, 1790, 0.86, talk=0, flat=sm(0.5, 1.0, 0.0, 1.2), brows=-1.0, eye_open=sm(1.0, 0.55, 0.5, 2.0),
                   look=lambda tl, d: (0.0, 0.3 + 0.5 * smooth(tl / 1.6)),
                   head_dy=sm(0, 16, 0.4, 2.0), smile=-0.6)])

SHOT('gone', lines=['n5b'], pre=0.3, post=0.5, tint=GREY, **BARE,
     cam=move((545, 1300, 1.3), (545, 1420, 1.9)),
     props_back=[('shop', 0, 0, 1.0),
                 bruno_in(x=BX - 40, eye_open=0.6, look=(0.3, 0.5), head_lift=0.05, flat=1.0, blinks=0),
                 ('shopfront', 0, 0, 1.0, dict(shade=0.62))])

# -- Tiger and Whisker
W_AT = (390, 1720)
T_AT = (680, 1730)


def Ws(**k):
    k.setdefault('eye_open', 0.6)
    k.setdefault('look', (0.6, 0.1))
    return C('whisker', 'sit', *W_AT, CS, **k)


SHOT('sick', lines=['n6', 't2'], pre=0.3, gap=0.4, post=0.4, tint=GREY, **BASE,
     cam=FnCam(lambda tl, d: (lerp(680, 540, smooth((tl - L0('sick', 'n6', 1.0, 0.1)) / 0.9)),
                              lerp(1620, 1560, smooth((tl - L0('sick', 'n6', 1.0, 0.1)) / 0.9)),
                              lerp(2.7, 1.9, smooth((tl - L0('sick', 'n6', 1.0, 0.1)) / 0.9)))),
     props_back=[DRUM, Ws(),
                 Tg(*T_AT, brows=-0.9, smile=-0.5, eye_open=0.75, head_dy=10, tilt=-0.05,
                    look=lambda tl, d: (0.0, 0.7) if tl < L0('sick', 't2', 0.0, -0.2) else (-0.8, -0.1))])

CWX = lin(170, 470, 1.6, 5.6)
CWY = lin(1420, 1730, 1.6, 5.6)
CWS = lin(0.5, CS, 1.6, 5.6)
SHOT('cushion', lines=['n7'], pre=0.2, post=0.3, tint=SOFT, music='playful', **BASE, sfx=[(1.6, 'footsteps'), (4.0, 'footsteps')],
     cam=move((430, 1440, 1.45), (520, 1560, 1.8), 1.5, 7.5),
     props_back=[Tg(*T_AT, brows=-0.5, look=(-0.8, -0.1), tilt=0.06),
                 ('cushion', lambda tl, d: CWX(tl, d) + 120 * CWS(tl, d), lambda tl, d: CWY(tl, d) + 4, lambda tl, d: CWS(tl, d) * 1.0,
                  dict(torn=0.35, rot=lambda tl, d: 0.05 * math.sin(tl * 9) * (1 if 1.6 < tl < 5.6 else 0))),
                 C('whisker', 'walk', CWX, CWY, CWS, face=1, talk=0, eye_open=0.6, tail_up=0.5, head_down=0.55,
                   phase=lambda tl, d: min(max(tl - 1.6, 0), 4.0) * 4.5)])

SHOT('carry', lines=['w1'], pre=0.3, post=0.4, tint=SOFT, **BASE,
     cam=move((540, 1570, 1.9), (540, 1560, 2.05)),
     props_back=[Ws(look=(0.7, 0.1)), ('cushion', 545, 1745, 0.72, dict(torn=0.35)),
                 Tg(*T_AT, brows=-0.3, tilt=0.08, look=lambda tl, d: (-0.8, -0.1) if tl < 3.4 else (-0.6, 0.6))])

# -- the roof
TR = (640, ROOF_Y)
WR = (330, ROOF_Y)
SHK = lambda tl, d: smooth((tl - L0('roof1', 'n8', 0.72)) / 0.4)
SHOT('roof1', lines=['n8'], pre=0.3, post=1.6, tint=COOL, music='discovery', **BARE,
     cam=move((560, 1150, 1.2), (560, 1080, 1.0), 2.0, 7.0),
     sfx=[(0.0, 'wind:9'), (at('roof1', 'n8', 0.72), 'whoosh'), (at('roof1', 'n8', 0.72, 1.0), 'whoosh')],
     props_back=[('roof', 0, 0, 1.0),
                 C('whisker', 'sit', *WR, 0.74, talk=0, eye_open=0.6, look=(0.7, -0.2)),
                 C('tiger', 'walk', TR[0], TR[1], 0.9, face=1, talk=0, tail_up=0.8, eye_open=1.0,
                   phase=0.0, head_down=lambda tl, d: 0.25 + 0.3 * SHK(tl, d) * math.sin(tl * 15)),
                 ('cushion', lambda tl, d: TR[0] + 118, lambda tl, d: TR[1] - 20 + 34 * SHK(tl, d) * math.sin(tl * 15), 0.62,
                  dict(torn=lambda tl, d: 0.4 + 0.6 * SHK(tl, d), rot=lambda tl, d: 0.5 + 0.35 * SHK(tl, d) * math.sin(tl * 15),
                       limp=lambda tl, d: 0.8 * smooth((tl - L0('roof1', 'n8', 0.72) - 3.5) / 2.5))),
                 ('burst', TR[0] + 140, TR[1] - 120, 1.0, dict(tl=lambda tl, d: tl, t0=lambda tl, d: L0('roof1', 'n8', 0.72, 0.2)))])

SHOT('every', lines=['n9'], pre=0.3, post=0.5, tod='dusk', tint=SOFT, **BASE,
     cam=move((540, 1000, 1.0), (540, 1330, 1.22)), sfx=[(0.0, 'wind:9')],
     props_back=[DRUM, ('wline', 110, 930, 1.0, dict(tufts=sm(0, 1, 2.0, 6.5))),
                 ('settled', 0, 0, 1.0, dict(k=sm(0, 1, 1.0, 7.0))),
                 C('mithu', 'sit', 800, 1700, 0.7, talk=0, eye_open=1.2, look=lambda tl, d: (0.6 * math.sin(tl * 0.9), -0.8),
                   paw_raise=lambda tl, d: 0.8 * max(0, math.sin(tl * 2.2)))],
     props_front=[('drift', 0, 0, 1.0, dict(n=90, y0=420, y1=1800, speed=1.5))])

SHOT('gather', lines=['w2', 't3', 't3b', 'w3'], pre=0.4, gap=0.6, post=0.9, tint=SOFT, music='home', **BARE,
     cam=FnCam(lambda tl, d: (lerp(500, 500, 0), 1290, lerp(1.6, 1.75, smooth(tl / d)))),
     sfx=[(0.0, 'wind:14'), (at('gather', 'w3', 1.0, 0.2), 'chime')],
     props_back=[('roof', 0, 0, 1.0, dict(late=0.25)),
                 ('drift', 0, 0, 1.0, dict(n=26, y0=700, y1=1250, speed=0.8, size=0.6, a=0.8, seed=4)),
                 C('whisker', 'sit', *WR, 0.74, eye_open=0.6, look=(0.7, 0.0)),
                 ('cushion', 790, ROOF_Y + 2, 0.6, dict(torn=0.3, limp=0.85)),
                 Tg(TR[0] - 40, TR[1], 0.9,
                    look=lambda tl, d: (0.5, -0.5) if tl < L0('gather', 't3', 1.0, 0.2) else ((0.1, 0.7) if tl < L0('gather', 'w3', 0.0) else (-0.8, -0.1)),
                    brows=lambda tl, d: 0.2 - 1.0 * smooth((tl - L0('gather', 't3b', 0.0)) / 0.5),
                    head_dy=lambda tl, d: 12 * smooth((tl - L0('gather', 't3b', 0.0)) / 1.0) * (1 - smooth((tl - L0('gather', 'w3', 0.0)) / 0.8)),
                    eye_open=lambda tl, d: 1.15 - 0.3 * smooth((tl - L0('gather', 't3b', 0.0)) / 1.0))])

SHOT('long', lines=['n10'], pre=0.5, post=1.0, tint=WARM, fade=True, **BARE,
     cam=move((560, 1150, 1.25), (540, 1020, 1.0)), sfx=[(0.0, 'wind:6')],
     props_back=[('roof', 0, 0, 1.0, dict(late=sm(0.35, 1.0, 0.0, 4.5))),
                 ('drift', 0, 0, 1.0, dict(n=14, y0=600, y1=1200, speed=0.5, size=0.55, a=0.7, seed=6)),
                 ('cushion', 750, ROOF_Y + 2, 0.6, dict(torn=0.3, limp=0.85)),
                 Tg(TR[0] - 40, TR[1], 0.9, talk=0, look=(0.2, 0.5), brows=-0.6, eye_open=0.7, head_dy=10,
                    sil=None)])

# -- that night
TNX = lin(1200, 760, 0.3, 4.0)
LIE = lambda: L0('night', 'n11b', 0.82)
SHOT('night', lines=['n11a', 'n11b'], pre=0.3, gap=0.3, post=0.5, tod='night', tint=NIGHT, music='tension', **BARE,
     cam=FnCam(lambda tl, d: (545, lerp(1250, 1430, smooth((tl - 1.0) / 6.0)), lerp(1.25, 1.9, smooth((tl - 1.0) / 6.0)))),
     sfx=[(0.5, 'powerdown'), (at('night', 'n11b', 0.0, 0.2), 'footsteps'), (at('night', 'n11b', 0.45), 'whimper')],
     props_back=[('shop', 0, 0, 1.0),
                 bruno_in(x=lambda tl, d: BX - 50 + math.sin(tl * 31) * 2.2, flat=0.9, look=(0.7, 0.0)),
                 ('puff', BX + 100, BY - 46, 0.8, dict(rate=2.6)),
                 C('tiger', 'curl', 690, BY + 2, 0.86, talk=0, eye_open=1.0, head_lift=0.5, look=(-0.6, 0.0), clip=GCLIP,
                   show=lambda tl, d: 1 if tl >= LIE() else 0),
                 ('shopfront', 0, 0, 1.0, dict(shade=0.25)),
                 C('tiger', 'walk', lambda tl, d: lerp(1230, 700, smooth((tl - L0('night', 'n11b', 0.0)) / max(LIE() - L0('night', 'n11b', 0.0), 0.1))),
                   1650, 0.8, face=-1, talk=0, tail_up=0.4, eye_open=1.1, head_down=0.3,
                   phase=lambda tl, d: tl * 5, show=lambda tl, d: 1 if tl < LIE() else 0)],
     props_front=[('lampglow', 900, 500, 1.0, dict(a=lambda tl, d: 1.0 if tl < 0.6 else 0.0)),
                  ('dark', 0, 0, 1.0, dict(a=lambda tl, d: 0.08 if tl < 0.6 else 0.36))])


def under(b_kw, t_kw, puff_rate=2.4, puff_a=1.0, shade=0.25, dk=0.33):
    return dict(props_back=[('shop', 0, 0, 1.0),
                            bruno_in(x=BX - 50, **b_kw),
                            ('puff', BX + 100, BY - 46, 0.8, dict(rate=puff_rate, a=puff_a)),
                            C('tiger', 'curl', 690, BY + 2, 0.86, clip=GCLIP, **t_kw),
                            ('shopfront', 0, 0, 1.0, dict(shade=shade))],
                props_front=[('dark', 0, 0, 1.0, dict(a=dk))])


SHOT('want', lines=['b1', 't4', 'b2'], pre=0.4, gap=0.7, post=0.5, tod='night', tint=NIGHT, music='calm', **BARE,
     cam=move((545, 1440, 2.0), (545, 1450, 2.25)),
     **under(dict(flat=0.8, look=(0.8, 0.0), eye_open=1.0, head_lift=0.4),
             dict(eye_open=1.0, head_lift=0.45, look=(-0.7, 0.0), smile=0.3)))

SLOW = lambda tl, d: smooth((tl - 0.8) / 4.0)
SHOT('slow', lines=['n12'], pre=0.5, post=1.2, tod='night', tint=NIGHT, music='wise', **BARE,
     cam=move((545, 1450, 2.25), (545, 1440, 1.9)), sfx=[(2.2, 'purr'), (4.6, 'purr'), (5.4, 'chime')],
     **under(dict(flat=lambda tl, d: 0.8 * (1 - SLOW(tl, d)), look=(0.6, 0.1), eye_open=lambda tl, d: 1.0 - 0.85 * SLOW(tl, d),
                  head_lift=lambda tl, d: 0.4 - 0.3 * SLOW(tl, d), smile=lambda tl, d: 0.7 * SLOW(tl, d), blinks=0),
             dict(talk=0, eye_open=lambda tl, d: 1.0 - 0.8 * SLOW(tl, d), head_lift=lambda tl, d: 0.45 - 0.3 * SLOW(tl, d),
                  look=(-0.7, 0.0), smile=0.6, blinks=0),
             puff_rate=0.55, puff_a=lambda tl, d: 1 - 0.5 * SLOW(tl, d)))

# -- in the morning
RT = ('settled', 0, 0, 1.0, dict(pts=SETTLED[:6], a=0.9))
FEW = [('drift', 0, 0, 1.0, dict(n=5, y0=1150, y1=1500, speed=0.6, size=0.8, seed=12))]


def morning(tg, megh=None, bru=None):
    return dict(props_back=[DRUM, Wd(eye_open=0.4), RT,
                            C('megh', 'sit', 790, 1720, CS, **(megh or dict(talk=0, look=(-0.8, 0.0), eye_open=1.0, smile=0.4))),
                            C('bruno', 'sit', 330, 1725, CS, talk=0, **(bru or dict(look=(0.6, 0.0), eye_open=0.9, smile=0.6))),
                            Tg(580, 1725, **tg)],
                props_front=FEW)


ANS = lambda: L0('ask', 't5', 0.0)
SHOT('ask', lines=['m2', 't5'], pre=0.5, gap=0.6, post=0.8, tod='morning', tint=SOFT, music='home', fade=True, **BASE,
     cam=move((560, 1500, 1.5), (560, 1530, 1.7)),
     **morning(dict(look=lambda tl, d: (0.8, 0.0) if tl < ANS() + 0.9 else (-0.8, 0.0), smile=0.7),
               megh=dict(look=(-0.8, 0.0), eye_open=1.1, tilt=-0.08),
               bru=dict(look=(0.7, 0.0), eye_open=lambda tl, d: 1.15 - 0.25 * smooth((tl - ANS() - 0.6) / 0.6),
                        smile=lambda tl, d: 0.8 * smooth((tl - ANS() - 0.6) / 0.6))))
# ---- Tiger, to the children
SHOT('tickle', lines=['t6'], pre=0.4, post=4.2, tod='morning', tint=SOFT, music='playful', **BASE,
     cam=move((570, 1560, 1.95), (560, 1500, 1.5)),
     **morning(dict(look=(0.0, 0.0), smile=0.9, tail=0.7),
               bru=dict(look=lambda tl, d: (0.6, 0.0), smile=0.6,
                        eye_open=lambda tl, d: 0.9 + 0.35 * smooth((tl - L0('tickle', 't6', 0.9)) / 0.3))))
story_end(EP, 't6')
# ---- the closing card
SHOT('end', lines=['w4'], pre=1.0, post=3.5, tod='sunset', tint=SOFT, music='wise', **BASE, cam=move((560, 1540, 1.7), (540, 1400, 1.2)),
     **morning(dict(talk=0, look=(-0.5, 0.0), smile=0.7)))
soften(EP, 'tickle')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('secret', 'scared', 'gone', 'long'), hold={'tickle': 2.2, 'end': 1.8})
