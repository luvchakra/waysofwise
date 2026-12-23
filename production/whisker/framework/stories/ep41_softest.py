"""Episode 41: The Kitten Who Wouldn't Come Out (was: The Softest Thing in the World) (strength in softness). Remade
2026-12-22 like season 2: a thunderstorm, a very loud song, and one small rusty purr. Voices: ElevenLabs.
Episode-specific pieces live here: the old upturned crate with a broken corner (eyes in the dark, kitten creeping out),
cats as props that can be mirrored and still lip-sync (cat()), purr ripples, yowl waves, scratch marks, storm rain with
lightning, a sun patch that slides along the ground, sounds purr:N / rpurr / thunder / hiss / yowl, and the
Loads ep34_goodday.py as a library for Tiger's
kinked tail, chime / chirp sounds and catp."""
import math, random, os, importlib.util
import cairo
import numpy as np
import whisker.art as A
import whisker.engine as E
import whisker.score as SC
from whisker.engine import *
from whisker.remake import *

_sp = importlib.util.spec_from_file_location('ep34lib', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ep34_goodday.py'))
G = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(G)          # patches: kinked tail, no stock front drum, chime/chirp/pop sounds

EP = Episode(
    id='ep41', title="The Kitten Who Wouldn't Come Out",
    nugget="Don't pull. Just purrrrr.",
    source='Tao Te Ching, chapter 43', tod='morning', rain=False, seed=41, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[excited] Crash! Boom! [worried] And in the middle of the big, big storm, one tiny kitten ran... and ran... and ran.'),
    ('co2', 'narrator', "[softly] Right into the back of a broken crate. [whispers] And when the rain stopped... she didn't come out."),
    ('co3', 'tiger', '[whispers] Mithu? Are you... in there?'),
    ('n1', 'narrator', '[warmly] Mithu was the smallest cat in the lane. [whispers] And she did not like thunder. Not one bit.'),
    ('n2', 'narrator', "[softly] The storm had gone home. But Mithu hadn't."),
    ('t1', 'tiger', "[excited] Mithu! It's all finished! Come on out!"),
    ('n3', 'narrator', '[whispers] Mithu went further back.'),
    ('n4', 'narrator', '[playfully] So Tiger put in a paw, to help her out. [surprised] Hiss! Scratch!'),
    ('t2', 'tiger', '[hurt] Ow! Ow, ow, ow!'),
    ('n5', 'narrator', "[playfully] Then Tiger pushed the crate. Push! Push! [breathless] Oof. It was much too heavy."),
    ('n6', 'narrator', '[amused] Then he sang her a song, to cheer her up. It was a very, very loud song.'),
    ('ts', 'tiger', '[singing] Meeee-ow! Meeee-ow-wow-wow!'),
    ('n7', 'narrator', '[amused] And then Bruno came to help.'),
    ('b1', 'bruno', '[shouting] Out!'),
    ('n8', 'narrator', '[whispers] And the two little eyes... went away.'),
    ('t3', 'tiger', '[sad] I was only trying to help. [small voice] And I made it worse.'),
    ('n9a', 'narrator', '[softly] Whisker had heard it all, from the blue drum.'),
    ('n9b', 'narrator', '[whispers] Down he came. Slowly, slowly. And he lay down by the crate. Not too close. [softly] Just near.'),
    ('n10', 'narrator', "[whispers] He didn't say, come out. He didn't say anything at all. [softly] He just closed his eyes, and went... purrrr."),
    ('t4', 'tiger', '[whispers] Whisker? What are you doing?'),
    ('w1', 'whisker', "[whispers] I'm keeping her company."),
    ('t5', 'tiger', "[small voice] I was scared of the thunder, too. [whispers] That's why I was so loud."),
    ('w2', 'whisker', "[softly] I know, little one. [warmly] Come and sit with us."),
    ('n12', 'narrator', '[softly] So they waited. Bruno went home for his dinner. And the sun walked all the way across the wall.'),
    ('n14', 'narrator', '[whispers] And then... a little white nose. [softly] Two round eyes. And one... careful... paw.'),
    ('n15', 'narrator', '[whispers] Mithu crept out, and curled up right against Whisker. [softly] And she was asleep before you could count to three.'),
    ('t6', 'tiger', '[whispers] How did you know what to do?'),
    ('w3', 'whisker', "[softly] When I was as small as her, I hid in a drainpipe. For a whole day. [warmly] And an old grey cat came and sat outside. She didn't say one word."),
    ('t7', 'tiger', '[whispers] And did you come out?'),
    ('w4', 'whisker', '[chuckles] At dinner time.'),
    ('n16', 'narrator', '[amused] So Tiger lay down on the other side, and he tried a purr, too. [playfully] Prr... krr... prrk. It was a bit rusty.'),
    ('n17', 'narrator', "[whispers] But Mithu didn't mind."),
    ('t8', 'tiger', "[whispers] Shhh. She's sleeping. [softly] What do you do, when there's a big, loud storm? [warmly] Next time, I'm going to find somebody warm."),
    ('w5', 'whisker', "[whispers] Don't tell Tiger, but I don't like thunder, either. [chuckles] That's why I sleep so close to him."),
])

# ================================================================ sounds
_sfx0 = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR = SC.SR
    r = self.rng
    if name.startswith('purr:'):
        dur = float(name[5:])
        m = int(dur * SR); tm = np.arange(m) / SR
        n = SC.lp(r.standard_normal(m), 240)
        am = 0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 23 * tm))
        breath = 0.62 + 0.38 * np.sin(2 * np.pi * 0.36 * tm)
        env = np.minimum(tm / 1.2, 1) * np.minimum((dur - tm) / 1.2, 1)
        self.add(self.sfx, t, n * am * breath * env, 0.2)
    elif name == 'rpurr':
        dur = 3.2
        m = int(dur * SR); tm = np.arange(m) / SR
        n = SC.lp(r.standard_normal(m), 420)
        am = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * (31 + 6 * np.sin(tm * 9)) * tm))
        gate = (np.sin(2 * np.pi * 1.7 * tm) > -0.25) * (np.sin(2 * np.pi * 4.3 * tm + 1) > -0.6)
        gate = SC.lp(gate.astype(float), 30)
        self.add(self.sfx, t, n * am * gate * np.sin(np.pi * tm / dur) ** 0.6, 0.17)
    elif name == 'thunder':
        m = int(4.0 * SR); tm = np.arange(m) / SR
        n = SC.lp(r.standard_normal(m), 110) * 3
        env = np.exp(-tm * 0.9) * (0.6 + 0.4 * np.sin(tm * 11) * np.exp(-tm)) * np.minimum(tm / 0.03, 1)
        crack = (r.standard_normal(m) - SC.lp(r.standard_normal(m), 1500)) * np.exp(-tm * 14) * 0.25
        self.add(self.sfx, t, n * env + crack, 0.42)
    elif name == 'hiss':
        m = int(0.75 * SR); tm = np.arange(m) / SR
        w = r.standard_normal(m)
        n = w - SC.lp(w, 2800)
        self.add(self.sfx, t, n * np.minimum(tm / 0.04, 1) * np.exp(-tm * 3.2), 0.07)
    elif name == 'yowl':
        m = int(1.5 * SR); tm = np.arange(m) / SR
        f = 520 + 420 * np.sin(np.pi * tm / 1.5) ** 0.7 + 18 * np.sin(2 * np.pi * 7 * tm)
        ph = 2 * np.pi * np.cumsum(f) / SR
        s = np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)
        self.add(self.sfx, t, SC.lp(s, 2600) * np.sin(np.pi * tm / 1.5) ** 0.5, 0.045)
    else:
        _sfx0(self, t, name)


SC.Mix.sfx_at = _sfx


# ================================================================ helpers
def lin(a, b, t0, t1):
    return lambda tl, d: lerp(a, b, min(max((tl - t0) / (t1 - t0), 0), 1))


def sm(a, b, t0, t1):
    return lambda tl, d: lerp(a, b, smooth((tl - t0) / (t1 - t0)))


def catx(ctx, x, y, s=1.0, t=0.0, char='tiger', pose='sit', flip=0, talk=1, face=1, phase=None, rot=0.0, blinks=1, **kw):
    """A cat as a prop: can be mirrored (flip), rotated, lip-synced and layered freely."""
    P = E.CAST[char]['pal']
    s2 = s * E.CAST[char]['size']
    if talk:
        kw['mouth'] = max(kw.get('mouth', 0.0), EP.mouth(char, t))
    if blinks and 'eye_open' in kw:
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
    elif pose == 'curl':
        cat_curl(ctx, P, x, y, s2, t + seed, **E._only(cat_curl, kw))
    else:
        cat_walk(ctx, P, x, y, s2, t, phase=t * 7 if phase is None else phase, face=face, **E._only(cat_walk, kw))
    ctx.restore()


def C(char, pose, x, y, sc, **kw):
    return ('catx', x, y, sc, dict(char=char, pose=pose, **kw))


# ---------------------------------------------------------------- the old crate
CR = (770, 1600)
CW, CH = 340, 250
HX0, HX1, HY0 = CR[0] - CW / 2 + 8, CR[0] - 6, CR[1] - 114      # the broken corner (hole) on the front


def ocrate(ctx, x, y, s=1.0, t=0.0, eyes=1.0, back=0.3, wide=1.0, shake=0.0, tilt=0.0, look=(-0.5, 0.0),
           mx=None, mrun=0, mface=-1, mhead=0.0, mphase=None, dark=0.85, lid=1.0, hide=0.0):
    w, h = CW * s, CH * s
    ln = (0.2, 0.13, 0.08)
    ctx.save()
    if tilt:
        px, py = x + w / 2, y
        ctx.translate(px, py); ctx.rotate(tilt); ctx.translate(-px, -py)
    # dark inside
    ctx.rectangle(x - w / 2 + 4, y - h + 4, w - 8, h - 4)
    setc(ctx, '#1a110b')
    ctx.fill()
    hx0, hx1, hy0 = x - w / 2 + 8 * s, x - 6 * s, y - 114 * s
    # eyes in the dark
    if eyes > 0.02:
        jx = math.sin(t * 43) * 2.4 * shake
        jy = math.cos(t * 37) * 1.6 * shake
        ex = lerp(hx0 + 62 * s, hx1 - 26 * s, back) + jx
        ey = y - lerp(60, 64, back) * s + jy
        es = s * lerp(1.0, 0.62, back)
        bl = E.blink(t, 1.3, 4.3)
        for sx in (-1, 1):
            cx_ = ex + sx * 19 * es
            ctx.save()
            ctx.translate(cx_, ey)
            ctx.scale(13 * es, 15 * es * wide * (bl if bl < 1 else 1))
            ctx.arc(0, 0, 1, 0, 2 * math.pi)
            ctx.restore()
            setc(ctx, (0.80, 0.93, 0.55, eyes))
            ctx.fill()
            ctx.arc(cx_ + look[0] * 3 * es, ey + look[1] * 3 * es, 8.2 * es * min(wide, 1.15) * (bl if bl < 1 else 1), 0, 2 * math.pi)
            setc(ctx, (0.05, 0.04, 0.05, eyes))
            ctx.fill()
            ctx.arc(cx_ + look[0] * 3 * es - 3 * es, ey - 4 * es, 2.6 * es, 0, 2 * math.pi)
            setc(ctx, (1, 1, 1, eyes * (0 if bl < 1 else 1)))
            ctx.fill()
    # the kitten herself, when she moves through the hole
    if mx is not None:
        catx(ctx, mx, y - 3 * s, 0.56 * s, t, char='mithu', pose='walk', talk=0, face=mface, run=mrun,
             phase=mphase if mphase is not None else (t * (16 if mrun else 5)), head_down=mhead, tail_up=0.25, eye_open=1.0)
        # shadow inside the hole: deep on the right, open at the broken edge
        g = cairo.LinearGradient(hx0, 0, hx1, 0)
        g.add_color_stop_rgba(0, 0.1, 0.07, 0.05, 0.0)
        g.add_color_stop_rgba(0.14, 0.1, 0.07, 0.05, dark * 0.6)
        g.add_color_stop_rgba(0.42, 0.1, 0.07, 0.05, min(1, dark * 1.0))
        g.add_color_stop_rgba(1, 0.1, 0.07, 0.05, min(1, dark * 1.0))
        ctx.rectangle(hx0, hy0, hx1 - hx0, y - hy0)
        ctx.set_source(g)
        ctx.fill()
    if hide > 0:
        ctx.rectangle(hx0, hy0, hx1 - hx0, y - hy0)
        setc(ctx, (0.1, 0.07, 0.05, hide))
        ctx.fill()
    # front boards: five slats; the lower two are broken away on the left
    n = 5
    sh = h / n
    rnd = random.Random(7)
    for k in range(n):
        y0 = y - h + k * sh
        x0 = x - w / 2
        broken = (y0 + sh * 0.5) > hy0
        col = ('#a97c4f', '#9c6f44', '#b08455', '#99693f', '#a5774a')[k]
        if broken:
            jag = [(hx1 + rnd.uniform(-10, 12) * s, y0 + sh * j / 4) for j in range(5)]
            ctx.move_to(x + w / 2, y0 + 3)
            ctx.line_to(jag[0][0], y0 + 3)
            for p in jag[1:-1]:
                ctx.line_to(*p)
            ctx.line_to(jag[-1][0], y0 + sh - 3)
            ctx.line_to(x + w / 2, y0 + sh - 3)
            ctx.close_path()
        else:
            ctx.rectangle(x0, y0 + 3, w, sh - 6)
        fill_stroke(ctx, col, 3.5, ln)
        # grain
        gx0 = (hx1 + 16 * s) if broken else x0 + 10
        for j in range(3):
            gy = y0 + sh * (0.3 + 0.2 * j) + rnd.uniform(-3, 3)
            a_ = rnd.uniform(gx0, x + w / 2 - 80 * s)
            ctx.move_to(a_, gy)
            ctx.line_to(a_ + rnd.uniform(30, 70) * s, gy + rnd.uniform(-2, 2))
        setc(ctx, (0.3, 0.19, 0.1, 0.5))
        ctx.set_line_width(2)
        ctx.stroke()
    # posts: right one whole, left one snapped above the hole
    ctx.rectangle(x + w / 2 - 22 * s, y - h - 4, 22 * s, h + 4)
    fill_stroke(ctx, '#b98a5a', 3.5, ln)
    poly(ctx, [(x - w / 2, y - h - 4), (x - w / 2 + 22 * s, y - h - 4), (x - w / 2 + 22 * s, hy0 - 4 * s),
               (x - w / 2 + 12 * s, hy0 + 12 * s), (x - w / 2, hy0 - 8 * s)])
    fill_stroke(ctx, '#b98a5a', 3.5, ln)
    if lid:
        ctx.rectangle(x - w / 2 - 6, y - h - 10, w + 12, 18 * s)
        fill_stroke(ctx, '#c29463', 3.5, ln)
    # a snapped board lying on the bricks
    ctx.save()
    ctx.translate(x + w / 2 - 70 * s, y + 34 * s)
    ctx.rotate(0.1)
    ctx.rectangle(-46 * s, -8 * s, 92 * s, 15 * s)
    fill_stroke(ctx, '#9c6f44', 3, ln)
    ctx.restore()
    ctx.restore()


# ---------------------------------------------------------------- effects
def purrfx(ctx, x, y, s=1.0, t=0.0, a=1.0, rusty=0.0, reach=1.0, dirx=1.0):
    """Soft warm rings drifting out from a purring cat."""
    if a <= 0.01:
        return
    ctx.save()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    n = 5
    for k in range(n):
        u = ((t * 0.32 + k / n) % 1.0)
        r = (30 + 330 * u * reach) * s
        al = a * (1 - u) ** 1.3 * min(u / 0.12, 1) * 0.55
        if rusty and (math.sin(t * 9 + k * 2.1) < -0.2):
            continue
        ctx.new_path()
        if rusty:
            m = 16
            for j in range(m + 1):
                an = -0.75 + 1.5 * j / m
                rr = r + (6 if j % 2 else -6) * s
                px, py = x + dirx * math.cos(an) * rr, y + math.sin(an) * rr * 0.55
                ctx.line_to(px, py)
        else:
            ctx.save()
            ctx.translate(x, y)
            ctx.scale(dirx, 0.55)
            ctx.arc(0, 0, r, -0.8, 0.8)
            ctx.restore()
        setc(ctx, (1.0, 0.86, 0.55, al))
        ctx.set_line_width((7 - 3 * u) * s)
        ctx.stroke()
    ctx.restore()


def waves(ctx, x, y, s=1.0, t=0.0, a=1.0, dirx=1.0):
    """Sharp shout marks."""
    if a <= 0.01:
        return
    ctx.set_line_join(cairo.LINE_JOIN_MITER)
    for k in range(3):
        u = ((t * 2.2 + k / 3) % 1.0)
        r = (40 + 190 * u) * s
        m = 10
        ctx.new_path()
        for j in range(m + 1):
            an = -0.7 + 1.4 * j / m
            rr = r + (10 if j % 2 else -10) * s
            ctx.line_to(x + dirx * math.cos(an) * rr, y + math.sin(an) * rr * 0.8)
        setc(ctx, (1.0, 0.42, 0.25, a * (1 - u) * 0.9))
        ctx.set_line_width(6 * s)
        ctx.stroke()


def scratch(ctx, x, y, s=1.0, t=0.0, a=1.0):
    if a <= 0.01:
        return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 0, 1):
        ctx.move_to(x - 34 * s + k * 16 * s, y - 30 * s)
        ctx.curve_to(x - 10 * s + k * 16 * s, y - 16 * s, x + 6 * s + k * 16 * s, y + 6 * s, x + 30 * s + k * 16 * s, y + 30 * s)
    setc(ctx, (0.15, 0.05, 0.05, a))
    ctx.set_line_width(11 * s)
    ctx.stroke_preserve()
    setc(ctx, (1, 0.97, 0.9, a))
    ctx.set_line_width(6 * s)
    ctx.stroke()


def reach(ctx, x, y, s=1.0, t=0.0, ext=1.0, wob=0.0):
    """Tiger's foreleg stretching into the hole."""
    P = A.TIGER
    x1 = x + 120 * s * ext
    y1 = y + 26 * s * ext + math.sin(t * 14) * 4 * wob
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for col, w in ((P['line'], 30 * s), (P['body'], 22 * s)):
        ctx.move_to(x, y)
        ctx.line_to(x1, y1)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
    ctx.arc(x1, y1, 12 * s, 0, 2 * math.pi)
    fill_stroke(ctx, P['white'], 3 * s, P['line'])


def storm(ctx, x=0, y=0, s=1.0, t=0.0, a=1.0, flash=0.0):
    rnd = random.Random(int(t * 24))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for _ in range(170):
        px, py = rnd.uniform(-100, 1180), rnd.uniform(700, 2100)
        L = rnd.uniform(40, 90)
        ctx.move_to(px, py)
        ctx.line_to(px - L * 0.28, py + L)
    setc(ctx, (0.8, 0.86, 1.0, 0.34 * a))
    ctx.set_line_width(2.6)
    ctx.stroke()
    for _ in range(40):
        px, py = rnd.uniform(200, 1000), rnd.uniform(1450, 1900)
        ctx.new_sub_path()
        ellipse(ctx, px, py, rnd.uniform(8, 20), rnd.uniform(2, 5))
    setc(ctx, (0.85, 0.9, 1.0, 0.3 * a))
    ctx.set_line_width(1.6)
    ctx.stroke()
    if flash > 0.01:
        ctx.rectangle(-200, 300, 1500, 2000)
        setc(ctx, (0.9, 0.93, 1.0, 0.6 * flash))
        ctx.fill()


def sunpatch(ctx, x, y, s=1.0, t=0.0, a=1.0, w=150):
    poly(ctx, [(x, y), (x + w * s, y), (x + w * s - 70 * s, y + 250 * s), (x - 70 * s, y + 250 * s)])
    g = cairo.LinearGradient(0, y, 0, y + 250 * s)
    g.add_color_stop_rgba(0, 1.0, 0.9, 0.55, 0.42 * a)
    g.add_color_stop_rgba(1, 1.0, 0.85, 0.5, 0.26 * a)
    ctx.set_source(g)
    ctx.fill()
    # beam above
    poly(ctx, [(x, y), (x + w * s, y), (x + w * s + 300, y - 1000), (x + 300, y - 1000)])
    setc(ctx, (1.0, 0.92, 0.65, 0.07 * a))
    ctx.fill()


def pud(ctx, x, y, s=1.0, t=0.0):
    ellipse(ctx, x, y, 70 * s, 16 * s)
    setc(ctx, (0.62, 0.74, 0.86, 0.42))
    ctx.fill()
    u = (t * 0.5 + x * 0.01) % 1
    ellipse(ctx, x + 10 * s, y, 44 * s * u + 4, 9 * s * u + 1)
    setc(ctx, (1, 1, 1, 0.4 * (1 - u)))
    ctx.set_line_width(2)
    ctx.stroke()


def sdrum(ctx, x=120, y=1720, s=1.05, t=0.0):
    A.drum(ctx, x, y, s)


PROPS.update(catx=catx, ocrate=ocrate, purrfx=purrfx, waves=waves, scratch=scratch, reach=reach, storm=storm,
             sunpatch=sunpatch, pud=pud, sdrum=sdrum)


# ================================================================ staging
BASE = dict(puddle_on=False, wet=0.9)
CS = 0.72
W_LIE = (395, 1655)
W_DRUM = (128, 1500)
M_LIE = (468, 1694)
T_LIE = (640, 1722)
T_SIT = (505, 1668)
MAIN = (600, 1500, 1.7)
WIDEC = (500, 1470, 1.3)
HOLE = (650, 1520, 2.9)
WCL = (440, 1590, 2.7)
COOL = (0.95, 1.0, 1.05)
SOFT = (1.03, 1.0, 0.95)
WARM = (1.06, 0.99, 0.9)
GOLD = (1.09, 0.98, 0.84)
NIGHT = (0.55, 0.62, 0.9)
PUDS = [('pud', 330, 1790, 1.3), ('pud', 880, 1730, 1.0), ('pud', 560, 1440, 0.7)]
DRUM = ('sdrum', 120, 1720, 1.05)


def crate(**k):
    return ('ocrate', *CR, 1.0, k)


def Wd(**k):          # Whisker on the drum, watching
    k.setdefault('eye_open', 0.55)
    k.setdefault('head_lift', 0.4)
    k.setdefault('look', (-0.6, 0.1))
    return C('whisker', 'curl', *W_DRUM, 0.6, flip=1, **k)


def Wl(**k):          # Whisker lying by the crate, head toward it
    k.setdefault('eye_open', 0.45)
    k.setdefault('head_lift', 0.25)
    k.setdefault('look', (-0.5, 0.0))
    k.setdefault('smile', 0.5)
    return C('whisker', 'curl', *W_LIE, CS, flip=1, **k)


def PURR(a=1.0, **k):
    return ('purrfx', W_LIE[0] + 95, W_LIE[1] - 70, 1.0, dict(a=a, **k))


def Tg(x=T_SIT[0], y=T_SIT[1], **k):
    k.setdefault('eye_open', 1.0)
    k.setdefault('look', (0.8, 0.1))
    return C('tiger', 'sit', x, y, CS, **k)


def L0(shot, lid, k=0.0):
    """Local second in a shot at which a line is k of the way through (only once the episode is built)."""
    x = next(q for q in EP.shots if q.name == shot)
    return EP.L[lid]['at'] - x.start + k * EP.L[lid]['dur']


# ================================================================ shots
# 0 cold open: the storm
EP.shot('storm', lines=['co1'], pre=0.9, post=0.3, tod='night', tint=NIGHT, music='tension', **BASE, rain=True,
        cam=move((560, 1500, 1.5), (640, 1520, 1.9), shake=0.15),
        props_back=[DRUM, crate(eyes=0.0, mx=lambda tl, d: lerp(200, 800, min(max(tl - L0('storm', 'co1', 0.45), 0) / (d - L0('storm', 'co1', 0.45)), 1)), mrun=1, mface=1, dark=1.0)],
        props_front=[('storm', 0, 0, 1.0, dict(flash=lambda tl, d: max(0, 1 - abs(tl - 0.95) / 0.18, 0.8 - abs(tl - 1.6) / 0.12,
                                                                     0.7 - abs(tl - 5.45) / 0.2)))])
EP.shot('cliffhanger', lines=['co2', 'co3'], pre=0.4, gap=0.7, post=1.2, tint=COOL, fade=True, **BASE,
        cam=move(MAIN, (680, 1525, 2.5)), sfx=[(0.3, 'drips')],
        props_back=PUDS + [DRUM, crate(eyes=1.0, back=0.5, wide=1.25, shake=0.3, look=(-0.6, 0.1)),
                           C('tiger', 'walk', lambda tl, d: lerp(330, 470, smooth((tl - L0('cliffhanger', 'co2', 0.75)) / 2.0)), 1664, CS, face=1,
                             phase=lambda tl, d: 5 * smooth((tl - L0('cliffhanger', 'co2', 0.75)) / 2.0), tail_up=0.4, eye_open=1.1, head_down=0.35)])
intro_slot(EP, tint=COOL, **BASE, props_back=PUDS + [DRUM, Wd(eye_open=0.0), crate(eyes=0.9, back=0.35)])

EP.shot('title', dur=4.4, cam=move((560, 1420, 1.15), (600, 1460, 1.3)), music='intro', tint=COOL, **BASE,
        props_back=PUDS + [DRUM, Wd(eye_open=0.0), crate(eyes=0.9, back=0.35, wide=1.2)])

EP.shot('after', lines=['n1', 'n2'], pre=0.4, gap=0.4, post=0.4, tint=COOL, **BASE,
        cam=move((640, 1500, 1.8), HOLE), sfx=[(0.3, 'drips'), (3.5, 'drips')],
        props_back=PUDS + [DRUM, crate(eyes=1.0, back=0.4, wide=1.25, shake=0.25, look=(-0.6, 0.1))])

EP.shot('call', lines=['t1', 'n3'], pre=0.2, gap=0.5, post=0.3, music='playful', tint=COOL, **BASE,
        cam=move((610, 1510, 2.1), (625, 1515, 2.3)),
        props_back=PUDS + [crate(eyes=1.0, back=lambda tl, d: 0.4 + 0.45 * smooth((tl - L0('call', 'n3', 0.4)) / 0.8), wide=1.25, shake=0.4),
                           C('tiger', 'walk', 500, 1660, CS, face=1, phase=0.0, tail_up=1.0, eye_open=1.0,
                             head_down=lambda tl, d: 0.25 + 0.08 * math.sin(tl * 9))])

EP.shot('paw', lines=['n4'], pre=0.2, post=0.2, tint=COOL, **BASE, 
        cam=move((625, 1515, 2.3), (640, 1530, 2.7)),
        props_back=PUDS + [crate(eyes=1.0, back=0.85, wide=1.3, shake=0.5),
                           C('tiger', 'walk', 478, 1664, CS, face=1, phase=0.0, tail_up=0.6, eye_open=1.0, head_down=0.45),
                           ('reach', 548, 1622, CS, dict(ext=lambda tl, d: smooth((tl - 0.6) / 1.6) * (1 - smooth((tl - L0('paw', 'n4', 0.72)) / 0.15)), wob=1.0)),
                           ('scratch', 660, 1560, 1.0, dict(a=lambda tl, d: max(0, 1 - abs(tl - L0('paw', 'n4', 0.72) - 0.1) / 0.3)))])

EP.shot('ow', lines=['t2'], pre=0.1, post=0.3, tint=COOL, **BASE,
        cam=move((520, 1540, 2.7), (515, 1540, 2.8)),
        props_back=PUDS + [crate(eyes=0.9, back=0.9, wide=1.2, shake=0.3),
                           Tg(480, 1668, paw_raise=0.8, brows=0.7, look=lambda tl, d: (0.2, 0.7) if tl < 1.0 else (0.8, 0.0),
                              fur_spiky=0.5)])

EP.shot('push', lines=['n5'], pre=0.2, post=0.3, tint=COOL, **BASE, sfx=[(1.0, 'footsteps'), (3.6, 'thud')],
        cam=move((640, 1490, 1.9), (650, 1490, 2.0)),
        props_back=PUDS + [crate(eyes=0.9, back=0.9, wide=1.2, shake=0.5,
                                 tilt=lambda tl, d: 0.035 * smooth((tl - 0.6) / 1.2) * (1 - smooth((tl - L0('push', 'n5', 0.68)) / 0.25))
                                 * (0.8 + 0.2 * math.sin(tl * 13))),
                           C('tiger', 'walk', lambda tl, d: 505 + (6 * math.sin(tl * 9) if tl < L0('push', 'n5', 0.68) else 0), 1664, CS, face=1,
                             phase=lambda tl, d: tl * 9 if tl < L0('push', 'n5', 0.68) else 0.0, tail_up=0.2, eye_open=0.5,
                             head_down=lambda tl, d: 0.55 if tl < L0('push', 'n5', 0.68) else 0.9)])

SONG = lambda tl: L0('yowl', 'ts') - 0.1 < tl < L0('yowl', 'ts', 1.0)
EP.shot('yowl', lines=['n6', 'ts'], pre=0.2, gap=0.3, post=0.4, tint=COOL, **BASE, sfx=[(0.9, 'yowl'), (2.5, 'yowl')],
        cam=move((610, 1510, 2.0), (625, 1515, 2.2), shake=0.25),
        props_back=PUDS + [crate(eyes=1.0, back=0.9, wide=1.3, shake=lambda tl, d: 0.5 + 2.0 * smooth((tl - L0('yowl', 'ts')) / 0.6)),
                           Tg(490, 1668, look=(0.8, -0.2),
                              head_dy=-8, eye_open=lambda tl, d: 0.25 if SONG(tl) else 1.0),
                           ('waves', 530, 1560, 1.0, dict(a=lambda tl, d: 1.0 if SONG(tl) else 0.0))])

EP.shot('bruno', lines=['n7', 'b1', 'n8'], pre=0.2, gap=0.35, post=0.4, tint=COOL, **BASE,
        sfx=[(0.2, 'footsteps'), (2.35, 'thud')],
        cam=FnCam(lambda tl, d: (lerp(560, 620, smooth(tl / 2.0)), 1500, lerp(1.7, 2.1, smooth(tl / 2.0))),
                  shake=0.0),
        props_back=PUDS + [crate(eyes=lambda tl, d: 1 - smooth((tl - L0('bruno', 'n8', 0.4)) / 0.8), back=lambda tl, d: 0.9 + 0.1 * smooth((tl - L0('bruno', 'b1')) / 0.6), wide=1.3,
                                 shake=lambda tl, d: 2.5 if L0('bruno', 'b1') < tl < L0('bruno', 'b1') + 1.2 else 0.6),
                           Tg(330, 1700, look=(0.8, 0.0), brows=-0.4),
                           C('bruno', 'walk', lambda tl, d: lerp(120, 470, min(tl / 1.9, 1)), 1660, CS, face=1,
                             phase=lambda tl, d: tl * 7 if tl < 1.9 else 0.0, swagger=0.6, eye_open=0.8,
                             head_down=lambda tl, d: 0.6 * smooth((tl - L0('bruno', 'b1') + 0.6) / 0.4)),
                           ('waves', 610, 1585, 1.0, dict(a=lambda tl, d: 1.0 if L0('bruno', 'b1') < tl < L0('bruno', 'b1') + 0.9 else 0.0))])

EP.shot('nouse', lines=['t3'], pre=0.3, post=0.5, music='sad', tint=COOL, **BASE,
        cam=move((480, 1560, 2.3), (470, 1565, 2.45)),
        props_back=PUDS + [crate(eyes=0.0), Tg(450, 1680, look=(0.3, 0.6), brows=-0.7, head_dy=10, eye_open=0.7, tilt=-0.05)])

EP.shot('drum', lines=['n9a'], pre=0.4, post=0.4, music='wise', tint=SOFT, **BASE, sfx=[(0.4, 'chime')],
        cam=move((210, 1440, 2.5), (230, 1445, 2.3)),
        props_back=PUDS + [DRUM, Wd(eye_open=sm(0.35, 0.8, 0.5, 1.8), head_lift=sm(0.3, 0.6, 0.5, 1.8))])

WX = lin(200, 420, 0.0, 4.6)
EP.shot('down', lines=['n9b'], pre=0.3, post=0.5, tint=SOFT, **BASE, sfx=[(0.3, 'footsteps'), (2.6, 'footsteps')],
        cam=move((440, 1500, 1.55), (520, 1520, 1.8)),
        props_back=PUDS + [DRUM, crate(eyes=0.0),
                           C('whisker', 'walk', WX, 1655, CS, face=1, phase=lambda tl, d: tl * 3.6, tail_up=0.5,
                             eye_open=0.6, show=lambda tl, d: 1 if tl < 4.6 else 0),
                           Wl(eye_open=0.6, head_lift=sm(0.6, 0.3, 4.6, 6.5), show=lambda tl, d: 1 if tl >= 4.6 else 0),
                           Tg(250, 1730, look=(0.8, -0.1), tilt=0.08, show=lambda tl, d: 1 if tl >= 3.0 else 0)])

EP.shot('purr', lines=['n10'], pre=0.3, post=1.2, tint=SOFT, **BASE,
        cam=move(WCL, (450, 1590, 2.9)),
        props_back=PUDS + [crate(eyes=0.0),
                           Wl(eye_open=lambda tl, d: 0.7 - 0.4 * smooth((tl - L0('purr', 'n10', 0.6)) / 1.0), head_lift=0.3, smile=sm(0.2, 0.7, 4, 6)),
                           PURR(a=lambda tl, d: smooth((tl - L0('purr', 'n10', 0.85)) / 0.6))])

NEAR = PUDS + [crate(eyes=0.0)]
EP.shot('company', lines=['t4', 'w1'], pre=0.5, gap=0.5, post=0.5, music='calm', tint=SOFT, **BASE, cam=move((400, 1590, 2.0), (395, 1595, 2.15)),
        props_back=NEAR + [Tg(215, 1722, look=(0.8, 0.1), brows=-0.4, tilt=0.07, eye_open=1.05), Wl(eye_open=0.45, head_lift=0.35), PURR(a=0.6)])
EP.shot('loud', lines=['t5'], pre=0.4, post=0.4, tint=SOFT, **BASE, cam=move((235, 1610, 3.0), (232, 1605, 3.3)),
        props_back=NEAR + [Tg(215, 1722, look=ease_look((0.6, 0.6), (0.1, 0.7), 2.5, 3.5), eye_open=0.95, **SAD), Wl(eye_open=0.6, head_lift=0.4)])
EP.shot('withus', lines=['w2'], pre=0.3, post=0.7, tint=SOFT, **BASE, cam=move((400, 1600, 2.2), (390, 1605, 2.35)),
        props_back=NEAR + [Tg(215, 1722, look=(0.8, 0.1), brows=ease(-0.9, -0.3, 1.5, 3), smile=ease(-0.8, 0.6, 1.5, 3), tilt=0.07),
                           Wl(eye_open=0.6, look=(0.8, -0.1), head_lift=0.4, smile=0.7), PURR(a=0.5)])

EP.shot('wait', lines=['n12'], pre=0.3, post=0.5, tint=WARM, **BASE, 
        cam=move((500, 1480, 1.35), (520, 1480, 1.42)),
        props_back=[('sunpatch', lin(640, 830, 4.0, 9.5), 1385, 1.0, dict(a=1.0))] + PUDS + [
            DRUM,
            C('bruno', 'walk', lin(600, 1200, 2.2, 7.5), 1420, 0.6, face=1, swagger=0.5, eye_open=0.7,
              phase=lambda tl, d: tl * 7 if tl > 2.2 else 0.0),
            crate(eyes=0.0), Wl(eye_open=0.3), PURR(),
            Tg(215, 1722, look=lambda tl, d: (0.8 * math.sin(tl * 2.3), 0.2 * math.sin(tl * 1.7)) if tl < 2.6 else (0.8, -0.1),
               tilt=lambda tl, d: 0.1 * math.sin(tl * 3.1) if tl < 2.6 else 0.05,
               tail=lambda tl, d: 0.5 + 0.5 * math.sin(tl * 6) if tl < 2.6 else 0.2,
               head_dx=lambda tl, d: 6 * math.sin(tl * 4.5) if tl < 2.6 else 0)])

MXP = lambda tl, d: HX0 + float(np.interp((tl - L0('peek', 'n14')) / EP.L['n14']['dur'], [0.0, 0.3, 0.42, 0.62, 0.72, 1.05], [200, 118, 112, 76, 72, 30]))
EP.shot('peek', lines=['n14'], pre=0.4, post=0.6, music='discovery', tint=WARM, **BASE, 
        cam=move((640, 1540, 3.0), (615, 1545, 3.2)),
        props_back=PUDS + [crate(eyes=0.0, mx=MXP, mphase=lambda tl, d: MXP(tl, d) * 0.05, mhead=0.25, dark=1.0),
                           PURR(a=0.7)])

MX2 = lin(HX0 + 30, 522, 0.2, 4.6)
MY2 = lin(CR[1] - 3, 1700, 0.8, 4.6)
EP.shot('creep', lines=['n15'], pre=0.3, post=0.9, tint=WARM, **BASE, 
        cam=move((560, 1560, 2.1), (470, 1600, 2.5), 3.5, 8.5),
        props_back=PUDS + [crate(eyes=0.0), Wl(eye_open=0.3, smile=0.7), PURR(a=0.8),
                           C('mithu', 'walk', MX2, MY2, 0.56, talk=0, face=-1, phase=lambda tl, d: MX2(tl, d) * 0.05,
                             head_down=0.2, tail_up=0.25, eye_open=1.0, show=lambda tl, d: 1 if tl < 4.6 else 0),
                           C('mithu', 'curl', *M_LIE, 0.62, talk=0, smile=0.6, eye_open=sm(0.5, 0.0, 6.2, 7.8),
                             show=lambda tl, d: 1 if tl >= 4.6 else 0)])

REST = [Wl(eye_open=0.35, smile=0.7), C('mithu', 'curl', *M_LIE, 0.62, talk=0, smile=0.6, eye_open=0.0)]
EP.shot('how', lines=['t6'], pre=0.5, post=0.4, music='home', tint=WARM, **BASE, cam=move((400, 1600, 2.1), (395, 1605, 2.25)),
        props_back=NEAR + [Tg(215, 1722, look=(0.8, 0.1), brows=-0.5, tilt=0.07, eye_open=1.1)] + REST)
EP.shot('pipe', lines=['w3'], pre=0.3, post=0.5, tint=GOLD, **BASE, cam=move((455, 1600, 2.7), (460, 1598, 2.95)),
        props_back=NEAR + [Wl(eye_open=lambda tl, d: 0.55 - 0.2 * smooth((tl - 2) / 2), smile=0.5, head_lift=0.35, look=(-0.2, 0.3)), REST[1]])
EP.shot('dinner', lines=['t7', 'w4'], pre=0.3, gap=0.6, post=0.7, tint=GOLD, **BASE, cam=move((400, 1600, 2.1), (395, 1605, 2.25)),
        props_back=NEAR + [Tg(215, 1722, look=(0.8, 0.1), brows=-0.3, smile=lambda tl, d: 1.2 * smooth((tl - L0('dinner', 'w4', 0.6)) / 0.4), tilt=0.07, eye_open=1.05),
                           Wl(eye_open=0.5, look=(0.8, -0.1), smile=0.9, head_lift=0.35), REST[1]])

TL = C('tiger', 'curl', *T_LIE, CS, talk=0, eye_open=sm(0.6, 0.15, 2.0, 5.0), head_lift=0.25, smile=0.6, look=(-0.6, 0))
EP.shot('rusty', lines=['n16'], pre=0.3, post=0.5, music='playful', tint=GOLD, **BASE, 
        cam=move((500, 1610, 2.0), (520, 1615, 2.15)),
        props_back=PUDS + [crate(eyes=0.0)] + REST + [PURR(a=0.5), TL,
                           ('purrfx', T_LIE[0] - 110, T_LIE[1] - 60, 0.7, dict(a=lambda tl, d: smooth((tl - L0('rusty', 'n16', 0.55)) / 0.4), rusty=1.0, dirx=-1.0))])

TL2 = C('tiger', 'curl', *T_LIE, CS, talk=0, eye_open=0.0, head_lift=0.1, smile=0.8)
EP.shot('mind', lines=['n17'], pre=0.5, post=0.8, tint=GOLD, **BASE, 
        cam=move((500, 1640, 2.6), (505, 1630, 2.3)),
        props_back=PUDS + [crate(eyes=0.0), Wl(eye_open=0.15, smile=0.8), REST[1], TL2, PURR(a=0.4)])

EP.shot('shh', lines=['t8'], pre=0.6, post=4.2, tint=GOLD, music='home', **BASE, cam=move((520, 1615, 2.3), (505, 1600, 1.9)),
        props_back=NEAR + [Wl(eye_open=0.1, smile=0.8), REST[1],
                           C('tiger', 'curl', *T_LIE, CS, eye_open=ease(0.3, 0.95, 0, 0.6), head_lift=0.35, smile=0.7, look=(0, 0)), PURR(a=0.4)])
story_end(EP, 't8')
ENDP = PUDS + [DRUM, ('sunpatch', 700, 1385, 1.0, dict(a=0.8)), crate(eyes=0.0), Wl(eye_open=0.3, smile=0.8), REST[1], TL2,
               PURR(a=0.35)]
EP.shot('end', lines=['w5'], pre=1.0, post=3.5, tod='sunset', music='wise', **BASE,
        cam=move((505, 1600, 1.7), (520, 1520, 1.45)), props_back=ENDP)
soften(EP, 'call', 'ow', 'yowl', 'nouse', 'how', 'rusty')

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('push', 'withus', 'mind'), hold={'shh': 2.2, 'end': 1.8})
