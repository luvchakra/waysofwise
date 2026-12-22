"""Episode 38: The Morning the Broom Went Missing (was: The Noble Takes the Humble as Its Root) (respect). Remade
2026-12-22 like season 2: no swish in the morning, a very smelly lane, and a thank-you that sounds like a purr. Voices: ElevenLabs.
Episode-specific pieces in this file: Kamla the sweeper (Amma from ep13 in a faded green sari, with a long broom
that sweeps), the Holi mess (powder, broken pots, banana peels, paper plates) that can be swept away from one side,
flies, stink lines, strolling rats, gulal bursts, Sultan holding his nose at his window, a closing 'source' card
with the Tao Te Ching / Zen quotes, and sounds swish / buzz / purr / sigh / squeak / pop.
The drain, rat, Walker, Tiger's kinked tail and the trimmed-voice timing come from ep28_forgotten.py."""
import math, os, random, importlib.util
import numpy as np
import cairo
import whisker.art as A
import whisker.engine as E
import whisker.score as SC
from whisker import voices as _voices
from whisker.engine import *
from whisker.remake import *

_spec = importlib.util.spec_from_file_location('ep28_forgotten', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ep28_forgotten.py'))
_ep28 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ep28)          # tail kink, trimmed synth, drain/litter props, Walker; loads ep13 (amma, wdrum)
_ep13 = _ep28._ep13
Walker = _ep28.Walker

E.CAST['kamla'] = dict(pal=None, voice='kamla', size=1, sub='#dff5d2')

EP = Episode(
    id='ep38', title='The Morning the Broom Went Missing',
    nugget='Swish, swish, swish! Give the broom a wave.',
    source='Tao Te Ching, chapter 39', tod='morning', rain=False, seed=38, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[playfully] Swish. Swish. Swish. Every morning, somebody woke up the lane. [whispers] Do you know who?'),
    ('co2', 'tiger', "[sleepily] It's only the broom."),
    ('co3', 'narrator', '[whispers] And then, one morning... no swish. [worried] No swish at all. And a very, very funny smell.'),
    ('n1a', 'narrator', '[warmly] Her name was Kamla. She came before the sun did, with a broom as tall as a tree.'),
    ('n1b', 'narrator', '[amused] And Tiger always sat exactly where she was sweeping.'),
    ('k1', 'kamla', '[chuckles] Shoo, little one! Shoo!'),
    ('t1', 'tiger', '[curious] Whisker? Why do you bow your head to her? She only sweeps.'),
    ('w1', 'whisker', '[softly] Hmm. [warmly] She says good morning to me. Every single day.'),
    ('n2a', 'narrator', '[excited] Then came Holi! Colours in the air! Colours all over the ground!'),
    ('n2b', 'narrator', '[softly] And Kamla went home to her village, to see her family.'),
    ('n3a', 'narrator', '[amused] After one day, the lane looked a bit messy.'),
    ('n3b', 'narrator', '[worried] And after two days... oh dear. Broken pots. Banana peels. Plates on top of plates.'),
    ('n3c', 'narrator', '[playfully] The drain went glug. And then it went pooh! And all the flies came to have a look.'),
    ('n3d', 'narrator', '[laughing] Even the rats came out for a walk, in the middle of the day!'),
    ('n4', 'narrator', '[amused] Sultan held his nose.'),
    ('n4b', 'narrator', '[amused] And Bruno packed up, and moved to the bridge.'),
    ('t2', 'tiger', '[disgusted] Eww! I stepped in something! [upset] Who made all this mess?'),
    ('w2a', 'whisker', '[amused] All of us, I think. [softly] We make it every day.'),
    ('t2b', 'tiger', "[confused] Every day? But it's never here in the morning."),
    ('w2b', 'whisker', '[softly] No. It never is.'),
    ('n5', 'narrator', '[whispers] Tiger stood very still. And he thought about a swish.'),
    ('t2c', 'tiger', '[small voice] It was her. Every single day, it was her. [sad] And I sat in her way.'),
    ('n6a', 'narrator', '[whispers] And on the fourth morning, from very far away... swish.'),
    ('n6b', 'narrator', '[softly] Kamla looked at the lane. She sighed a big, long sigh. And she began.'),
    ('n7a', 'narrator', "[warmly] Tiger didn't sit in her way. He sat by the wall, and he watched the lane come back. One swish at a time."),
    ('n7b', 'narrator', '[softly] And when she came to the blue drum, he walked up to her, and rubbed his head on her foot.'),
    ('k2', 'kamla', '[laughing] Oho! And what did I do, to get this?'),
    ('t3', 'tiger', '[softly] Everything.'),
    ('n8', 'narrator', '[amused] But to Kamla, it only sounded like... purrrr.'),
    ('n9', 'narrator', '[warmly] And when she went by, Whisker bowed his head. [softly] And this time, so did Tiger.'),
    ('t4', 'tiger', "[whispers] Does somebody do nice things for you, while you're still asleep? [warmly] I didn't know, either. [giggles] Let's go and give them a purr."),
    ('w5', 'whisker', "[chuckles] I was a very messy kitten, little one. Somebody swept up after me, too. [softly] I never found out who. So I say good morning to everybody."),
])

# ------------------------------------------------------------------ sounds
_sfx0 = SC.Mix.sfx_at


def _sfx(self, t, name):
    SR = SC.SR
    r = self.rng
    if name == 'swish':                       # two strokes of a stiff broom
        for k, (dl, g) in enumerate(((0.0, 0.11), (0.62, 0.09))):
            m = int(0.5 * SR); tm = np.arange(m) / SR
            n = r.standard_normal(m)
            n = SC.lp(n, 5200) - SC.lp(n, 1400)
            self.add(self.sfx, t + dl, n * np.sin(np.pi * tm / 0.5) ** 1.5 * (0.7 + 0.3 * np.sin(2 * np.pi * 31 * tm)), g)
    elif name == 'buzz':
        m = int(3.0 * SR); tm = np.arange(m) / SR
        s = 0
        for f0, vr in ((205, 5.1), (188, 6.7), (236, 4.3)):
            ph = 2 * np.pi * np.cumsum(f0 * (1 + 0.06 * np.sin(2 * np.pi * vr * tm + r.uniform(0, 6)))) / SR
            s = s + (2 * ((ph / 6.283) % 1) - 1) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * tm + r.uniform(0, 6)))
        self.add(self.sfx, t, SC.lp(s, 2400) * np.sin(np.pi * tm / 3.0) ** 0.6, 0.022)
    elif name == 'purr':
        m = int(3.5 * SR); tm = np.arange(m) / SR
        n = SC.lp(r.standard_normal(m), 260)
        am = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 24 * tm)) * 0.9
        breath = 0.6 + 0.4 * np.sin(2 * np.pi * 0.42 * tm)
        self.add(self.sfx, t, n * am * breath * np.sin(np.pi * tm / 3.5) ** 0.7, 0.24)
    elif name == 'sigh':
        m = int(1.3 * SR); tm = np.arange(m) / SR
        n = r.standard_normal(m)
        n = SC.lp(n, 1500) - SC.lp(n, 350)
        self.add(self.sfx, t, n * np.sin(np.pi * (tm / 1.3) ** 0.6) ** 2, 0.1)
    elif name == 'squeak':
        for dl in (0.0, 0.16):
            m = int(0.09 * SR); tm = np.arange(m) / SR
            ph = 2 * np.pi * np.cumsum(2900 + 900 * np.sin(np.pi * tm / 0.09)) / SR
            self.add(self.sfx, t + dl, np.sin(ph) * np.sin(np.pi * tm / 0.09) ** 2, 0.03)
    elif name == 'pop':
        m = int(0.11 * SR); tm = np.arange(m) / SR
        ph = 2 * np.pi * np.cumsum(520 + 700 * tm / 0.11) / SR
        self.add(self.sfx, t, np.sin(ph) * np.exp(-tm * 28), 0.06)
    elif name == 'dhol':                      # far-off festival drum
        for dl, f in ((0.0, 82), (0.34, 150), (0.5, 150), (0.68, 82), (1.02, 150)):
            m = int(0.3 * SR); tm = np.arange(m) / SR
            self.add(self.sfx, t + dl, np.sin(2 * np.pi * (f + 30 * np.exp(-tm * 25)) * tm) * np.exp(-tm * 13), 0.1)
    else:
        _sfx0(self, t, name)


SC.Mix.sfx_at = _sfx

# ------------------------------------------------------------------ Kamla
K_SARI = ('#a9c9a0', '#84a880', '#d9a441')            # faded green, shade, yellow border
KBROOM = dict(tip0=190, tipr=70)


def _broom_geom(sweep, sp):
    """Local (unflipped, unscaled) hand and broom-tip positions."""
    if sweep > 0.5:
        u = math.sin(sp)
        return (104 + 34 * u, -322 + 8 * u), (KBROOM['tip0'] + KBROOM['tipr'] * u, -4)
    return (92, -330), (118, -2)


def _broom(ctx, hand, tip, t, dust=0.0, sp=0.0):
    hx, hy = hand
    tx, ty = tip
    dx, dy = hx - tx, hy - ty
    n = math.hypot(dx, dy) or 1
    dx, dy = dx / n, dy / n
    top = (hx + dx * 150, hy + dy * 150)
    neck = (tx + dx * 120, ty + dy * 120)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, col in ((15, LINE), (9, '#c9a25c')):         # bamboo pole
        ctx.move_to(*top)
        ctx.line_to(*neck)
        setc(ctx, col)
        ctx.set_line_width(lw)
        ctx.stroke()
    # bundle of stiff sticks
    px, py = -dy, dx
    pts = [(neck[0] + px * 13, neck[1] + py * 13), (neck[0] - px * 13, neck[1] - py * 13),
           (tx - px * 46 - dx * 6, ty - py * 20 + 6), (tx + px * 50 - dx * 6, ty + py * 20 + 6)]
    poly(ctx, pts)
    fill_stroke(ctx, '#b58a3c', 4)
    setc(ctx, (0.35, 0.22, 0.08, 0.75))
    ctx.set_line_width(2.5)
    for k in range(-3, 4):
        ctx.move_to(neck[0] + px * k * 3, neck[1] + py * k * 3)
        ctx.line_to(tx + px * k * 13 - dx * 4, ty + py * k * 5 + 3)
        ctx.stroke()
    for lw, col in ((22, LINE), (14, '#8a3b2e')):        # binding
        ctx.move_to(neck[0] + px * 12, neck[1] + py * 12)
        ctx.line_to(neck[0] - px * 12, neck[1] - py * 12)
        setc(ctx, col)
        ctx.set_line_width(lw)
        ctx.stroke()
    if dust > 0:
        for k in range(5):
            f = (sp / (2 * math.pi) * 2 + k * 0.2) % 1
            ellipse(ctx, tx + 40 + f * 70 + k * 6, ty - 8 - f * (26 + k * 7), 16 + f * 26, 11 + f * 16)
            setc(ctx, (0.93, 0.86, 0.72, 0.4 * dust * (1 - f)))
            ctx.fill()


def kamla(ctx, x, y, s=1.0, t=0.0, face=-1, phase=0.0, sweep=0.0, sp=0.0, laugh=0.0, worry=0.0, bend=None, dust=1.0, broom=1.0):
    """Kamla the sweeper, side view; (x, y) = feet. sweep=1 works the broom (sp = stroke phase)."""
    hand, tip = _broom_geom(sweep, sp)
    if bend is None:
        bend = 0.4 + (0.05 * math.sin(sp) if sweep > 0.5 else -0.12)
    if broom > 0.5:
        ctx.save()
        ctx.translate(x, y - abs(math.sin(phase)) * 7 * s)
        ctx.scale(s * face, s)
        _broom(ctx, hand, tip, t, dust=dust if sweep > 0.5 else 0.0, sp=sp)
        ctx.restore()
    else:
        hand = (60, -300)
    old = (_ep13.SARI, _ep13.SARI_SH, _ep13.BORDER)
    _ep13.SARI, _ep13.SARI_SH, _ep13.BORDER = K_SARI
    try:
        _ep13.amma(ctx, x, y, s, t, face=face, phase=phase, bend=bend, laugh=laugh, hand=hand, worry=worry)
    finally:
        _ep13.SARI, _ep13.SARI_SH, _ep13.BORDER = old


def broomlean(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    _broom(ctx, (-40, -330), (0, -2), t)
    ctx.restore()


# ------------------------------------------------------------------ the mess
GULAL = ['#e8388a', '#f2c230', '#3aa860', '#3b8fd9', '#f07a2a', '#9a4fd0']
_rnd = random.Random(38)
MESS = []                      # (x, y, kind, variant, threshold, rot)
for i in range(64):
    fg = i % 3 != 2
    yy = _rnd.uniform(1775, 1912) if fg else _rnd.uniform(1500, 1750)
    xx = _rnd.uniform(470, 1075) if fg else _rnd.uniform(420, 930)
    kind = ['powder', 'peel', 'plate', 'powder', 'pot', 'plate', 'peel', 'powder'][i % 8]
    MESS.append((xx, yy, kind, i, _rnd.uniform(0.02, 0.95), _rnd.uniform(-0.6, 0.6)))
MESS += [(650, 1905, 'peel', 3, 0.3, 0.2), (520, 1900, 'peel', 5, 0.5, -0.4), (735, 1890, 'plate', 2, 0.4, 0.1),
         (905, 1880, 'pot', 1, 0.2, 0.0), (990, 1905, 'plate', 5, 0.6, 0.0)]
MESS.sort(key=lambda m: (m[2] != 'powder', m[1]))


def _powder(ctx, col, v):
    r = 60 + (v * 37) % 50
    c = hexc(col)
    ctx.save()
    ctx.scale(1, 0.3)
    ctx.set_source(rad_grad(0, 0, r * 0.2, r, [(0, (*c[:3], 0.85)), (0.7, (*c[:3], 0.5)), (1, (*c[:3], 0))]))
    ctx.arc(0, 0, r, 0, 2 * math.pi)
    ctx.fill()
    rr = random.Random(v)
    for _ in range(9):
        a, d = rr.uniform(0, 6.28), rr.uniform(0.7, 1.35) * r
        ctx.arc(math.cos(a) * d, math.sin(a) * d, rr.uniform(3, 9), 0, 2 * math.pi)
        setc(ctx, (*c[:3], 0.7))
        ctx.fill()
    ctx.restore()


def _peel(ctx, v):
    for k, a in enumerate((-2.6, -1.2, 0.2, 1.5)):
        ctx.save()
        ctx.rotate(a + (v % 3) * 0.2)
        ctx.scale(1, 0.55)
        ctx.move_to(0, -7)
        ctx.curve_to(18, -16, 40, -10, 54, 6)
        ctx.curve_to(36, 4, 16, 8, 0, 7)
        ctx.close_path()
        fill_stroke(ctx, '#f0cf3c' if k % 2 else '#e2b92e', 3)
        ctx.restore()
    ellipse(ctx, 0, 0, 8, 5)
    fill_stroke(ctx, '#6b4a1e', 2.5)


def _plate(ctx, v):
    n = 1 + v % 3
    for k in range(n):
        ox, oy = k * 17 - 8 * n, -k * 7
        ellipse(ctx, ox, oy, 46, 15)
        fill_stroke(ctx, '#f6f1e4', 3)
        ellipse(ctx, ox, oy - 1, 31, 9)
        setc(ctx, '#e3dccb')
        ctx.fill()
        if (v + k) % 2 == 0:
            ellipse(ctx, ox + 6, oy, 15, 5)
            setc(ctx, hexc(GULAL[(v + k) % 6]), 0.75)
            ctx.fill()


def _pot(ctx, v):
    ctx.move_to(-34, -6)
    ctx.curve_to(-40, -50, 26, -58, 36, -14)
    ctx.line_to(20, -24)
    ctx.line_to(8, -8)
    ctx.line_to(-8, -22)
    ctx.line_to(-20, -4)
    ctx.close_path()
    fill_stroke(ctx, '#b9673a', 3.5)
    ctx.move_to(-28, -30)
    ctx.curve_to(-10, -44, 12, -44, 26, -34)
    setc(ctx, (0.45, 0.2, 0.1, 0.6))
    ctx.set_line_width(3)
    ctx.stroke()
    for sx, sy, r in ((52, -2, 0.4), (-56, 2, -0.7), (70, 8, 1.3)):
        ctx.save()
        ctx.translate(sx, sy)
        ctx.rotate(r + v)
        poly(ctx, [(-14, 4), (2, -12), (15, 5)])
        fill_stroke(ctx, '#a55a32', 3)
        ctx.restore()


def mess(ctx, x=0, y=0, s=1.0, t=0.0, amount=1.0, clear_x=None, pop=True):
    """The uncollected rubbish. amount 0..1 brings items in; clear_x hides everything to its right (swept)."""
    for (mx, my, kind, v, thr, rot) in MESS:
        if amount <= thr:
            continue
        if clear_x is not None and mx > clear_x:
            continue
        k = min((amount - thr) / 0.06, 1.0) if pop else 1.0
        sc = (0.5 + 0.5 * min(max((my - 1450) / 450, 0), 1)) * s
        ctx.save()
        ctx.translate(mx, my)
        if kind == 'powder':
            ctx.scale(sc * 1.5, sc * 1.5)
            ctx.push_group()
            _powder(ctx, GULAL[v % 6], v)
            ctx.pop_group_to_source()
            ctx.paint_with_alpha(k)
        else:
            kk = 0.6 + 0.4 * k + 0.25 * math.sin(k * math.pi)
            ctx.scale(sc * kk, sc * kk)
            ctx.rotate(rot * 0.5)
            {'peel': _peel, 'plate': _plate, 'pot': _pot}[kind](ctx, v)
        ctx.restore()


def heap(ctx, x, y, s=1.0, t=0.0, n=1.0):
    """The pile Kamla pushes along in front of her broom."""
    if n <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s * (0.5 + 0.5 * n), s * (0.5 + 0.5 * n))
    for i, (ox, oy, kind, v) in enumerate(((-30, 0, 'plate', 2), (34, 2, 'pot', 1), (0, -16, 'peel', 3), (-52, -12, 'peel', 5),
                                           (20, -34, 'plate', 5), (-14, -44, 'peel', 7))):
        if i / 6 > n:
            break
        ctx.save()
        ctx.translate(ox, oy)
        ctx.rotate(0.3 * math.sin(i * 2.1))
        {'peel': _peel, 'plate': _plate, 'pot': _pot}[kind](ctx, v)
        ctx.restore()
    ctx.restore()


def flies(ctx, x, y, s=1.0, t=0.0, n=14, a=1.0, spread=1.0):
    for k in range(int(n)):
        fx = x + (math.sin(t * (2.1 + k * 0.37) + k * 1.7) * 120 + math.sin(t * 5.3 + k) * 24) * s * spread
        fy = y + (math.cos(t * (1.7 + k * 0.29) + k * 2.3) * 70 + math.cos(t * 6.1 + k * 0.6) * 16) * s * spread - (k % 5) * 22 * s
        ctx.arc(fx, fy, 4.2 * s, 0, 2 * math.pi)
        setc(ctx, (0.08, 0.07, 0.1, 0.9 * a))
        ctx.fill()
        fl = abs(math.sin(t * 40 + k))
        ellipse(ctx, fx - 4 * s, fy - 4 * s, 5 * s, 2.5 * s * (0.4 + fl))
        setc(ctx, (0.9, 0.93, 1, 0.45 * a))
        ctx.fill()
        ellipse(ctx, fx + 4 * s, fy - 4 * s, 5 * s, 2.5 * s * (0.4 + fl))
        ctx.fill()


def stink(ctx, x, y, s=1.0, t=0.0, a=1.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(4):
        f = (t * 0.33 + k * 0.25) % 1
        bx = x + (k - 1.5) * 52 * s
        by = y - f * 230 * s
        ctx.move_to(bx, by)
        for j in range(1, 7):
            ctx.line_to(bx + math.sin(j * 1.25 + t * 2 + k) * 15 * s, by - j * 17 * s)
        setc(ctx, (0.5, 0.62, 0.22, 0.65 * a * math.sin(f * math.pi)))
        ctx.set_line_width(8 * s)
        ctx.stroke()


def rat(ctx, x, y, s=1.0, t=0.0, face=-1):
    bob = abs(math.sin(t * 9 + x * 0.01)) * 5 * s
    setc(ctx, (0, 0, 0, 0.2))
    ellipse(ctx, x, y + 2, 50 * s, 8 * s)
    ctx.fill()
    for k in (-1, 1):                         # little scurrying feet
        fx = x + k * 20 * s + math.sin(t * 18 + k) * 7 * s
        ellipse(ctx, fx, y - 2, 9 * s, 4 * s)
        fill_stroke(ctx, '#d98a94', 2)
    _ep28._rat(ctx, x, y - bob, s, t, face=face)


def gulal(ctx, x, y, s=1.0, t=0.0, a=1.0):
    """Puffs of festival colour drifting over the far end of the lane."""
    for k in range(7):
        f = (t * 0.22 + k * 0.143) % 1
        px = x + (((k * 197) % 700) - 350) * s
        py = y - (((k * 83) % 260)) * s - f * 90 * s
        r = (70 + 170 * f) * s
        c = hexc(GULAL[k % 6])
        ctx.set_source(rad_grad(px, py, r * 0.1, r, [(0, (*c[:3], 0.6 * a * math.sin(f * math.pi))), (1, (*c[:3], 0))]))
        ctx.arc(px, py, r, 0, 2 * math.pi)
        ctx.fill()


def sultanwin(ctx, x=0, y=0, s=1.0, t=0.0):
    """Full-frame painting: Sultan on his cushion behind the glass, paw pressed to his nose."""
    ln = (0.28, 0.2, 0.14)
    ctx.rectangle(-200, -200, 1480, 2320)
    ctx.set_source(lin_grad(0, 0, 0, 1920, [(0, '#f2c964'), (1, '#dba445')]))
    ctx.fill()
    rnd = random.Random(21)
    for _ in range(26):
        setc(ctx, rnd.choice(['#f8dc8c', '#cf9838', '#e9b852']), 0.4)
        ellipse(ctx, rnd.uniform(0, 1080), rnd.uniform(0, 1920), rnd.uniform(30, 120), rnd.uniform(14, 50))
        ctx.fill()
    for i, (px, py) in enumerate(((120, 520), (930, 760), (160, 1560), (900, 1620), (560, 1700))):   # Holi splashes on the wall
        ctx.save()
        ctx.translate(px, py)
        ctx.scale(2.2, 6.0)
        _powder(ctx, GULAL[i % 6], i + 3)
        ctx.restore()
    L, R, T, B = 250, 850, 640, 1400
    ctx.rectangle(L - 46, T - 46, R - L + 92, B - T + 92)
    fill_stroke(ctx, '#fbf4e2', 6, ln)
    ctx.rectangle(L, T, R - L, B - T)
    ctx.set_source(lin_grad(L, T, R, B, [(0, '#2c4a52'), (1, '#16282e')]))
    ctx.fill()
    ctx.save()
    ctx.rectangle(L, T, R - L, B - T)
    ctx.clip()
    ctx.set_source(rad_grad(R - 90, T + 120, 10, 360, [(0, (1, 0.8, 0.45, 0.55)), (1, (1, 0.7, 0.4, 0))]))
    ctx.paint()
    for k in range(5):
        xx = L + k * 34
        ctx.move_to(xx, T)
        ctx.curve_to(xx + 26 + math.sin(t * 0.8 + k) * 3, T + 250, xx - 6, T + 520, xx + 14, B)
        ctx.line_to(xx - 40, B)
        ctx.line_to(xx - 40, T)
        ctx.close_path()
        setc(ctx, '#b8405a' if k % 2 else '#9c3049')
        ctx.fill()
    ellipse(ctx, 560, B - 6, 250, 54)
    fill_stroke(ctx, '#c9a23a', 4, ln)
    cat_sit(ctx, A.SULTAN, 560, B - 30, 1.5, t, look=(-0.5, 0.7), brows=0.9, smile=-0.8, head_dx=-8, head_dy=6,
            eye_open=0.45, tilt=-0.1 + 0.02 * math.sin(t * 7), paw_raise=1.0)
    ctx.rectangle(L, T, R - L, B - T)
    setc(ctx, (0.75, 0.9, 1.0, 0.13))
    ctx.fill()
    for (a0, wv, al) in ((0, 70, 0.22), (150, 26, 0.16), (420, 110, 0.12)):
        poly(ctx, [(L + a0 + 180, T), (L + a0 + 180 + wv, T), (L + a0 + wv - 240, B), (L + a0 - 240, B)])
        setc(ctx, (1, 1, 1, al))
        ctx.fill()
    ctx.restore()
    for xx in (L + (R - L) / 2,):
        ctx.rectangle(xx - 9, T, 18, B - T)
        fill_stroke(ctx, '#fbf4e2', 4, ln)
    ctx.rectangle(L - 70, B + 46, R - L + 140, 40)
    fill_stroke(ctx, '#efe2c4', 5, ln)
    flies(ctx, 330, 560, 1.6, t, n=7)
    flies(ctx, 820, 1560, 1.6, t + 3, n=6)


PROPS.update(kamla=kamla, broomlean=broomlean, mess=mess, heap=heap, flies=flies, stink=stink, rat=rat, gulal=gulal,
             sultanwin38=sultanwin)

# ------------------------------------------------------------------ staging
CS, WDRUM, W_ON, CAT, NOPUD = _ep13.CS, _ep13.WDRUM, _ep13.W_ON, _ep13.CAT, _ep13.NOPUD
TS = CAT * 1.06
T_HOME = (590, 1885)
DR = (800, 1846)
KY = 1852                              # Kamla's lane
KS = CS * 1.02
GOLD = (1.05, 0.99, 0.9)
SOUR = (0.97, 1.0, 0.84)               # sickly evening
_LT = {}


def L0(shot, lid, k=0.0):
    if (shot, lid) not in _LT:
        s = next(x for x in EP.shots if x.name == shot)
        _LT[(shot, lid)] = (EP.L[lid]['at'] - s.start, EP.L[lid]['dur'])
    a, dur = _LT[(shot, lid)]
    return a + k * dur


def whisker(**k):
    k.setdefault('eye', 0.0)
    return Actor('whisker', 'curl', at=W_ON, scale=CAT, **k)


def tiger(at=T_HOME, **k):
    return Actor('tiger', 'sit', at=at, scale=TS, **k)


class Seq:
    """Draw actor a until shot fraction f, then actor b."""
    def __init__(self, a, b, f):
        self.a, self.b, self.f = a, b, f

    def draw(self, ctx, tl, tg, d, ep):
        (self.a if tl / d < self.f else self.b).draw(ctx, tl, tg, d, ep)


def DRAIN(clog=False):
    return ('drain', DR[0], DR[1], 0.9, dict(removed=0 if clog else 99))


def K(x, **k):
    return ('kamla', x, KY, KS, k)


def tipx(kx, sp, face=-1):
    """World x of the broom tip for Kamla at kx."""
    return kx + face * (KBROOM['tip0'] + KBROOM['tipr'] * math.sin(sp)) * KS


SP = lambda tl, d: tl * 4.6            # sweeping stroke phase

# cold open: swish, swish; then the morning with no swish
EP.shot('cold1', lines=['co1', 'co2'], pre=1.0, gap=0.4, post=0.4, music='calm', **NOPUD, rays=0.4, tint=(1.0, 0.98, 1.02),
        cam=move((640, 1500, 1.3), (610, 1600, 1.55)), sfx=[(0.2, 'swish'), (1.7, 'swish'), (3.2, 'swish'), (4.8, 'swish')],
        props_back=[WDRUM, DRAIN(), K(ease(960, 880), sweep=1, sp=SP, phase=lambda tl, d: tl * 2.2)],
        actors=[whisker(), Actor('tiger', 'curl', at=(560, 1895), scale=TS, eye=ease(0.0, 0.5, 6, 7), look=EYES)])
EP.shot('cliffhanger', lines=['co3'], pre=0.5, post=1.0, tod='sunset', tint=SOUR, music='tension', **NOPUD, rays=0.2, fade=True,
        cam=move((600, 1500, 1.25), (680, 1660, 1.6)), sfx=[(5.4, 'buzz')],
        props_back=[WDRUM, DRAIN(True), ('mess', 0, 0, 1.0, dict(pop=False, amount=0.55))],
        props_front=[('stink', DR[0], DR[1] - 20, 1.0, dict(a=ease(0.0, 1.0, 4.5, 6.0)))],
        actors=[whisker(), tiger(look=lambda tl, d: (0.8 * math.sin(tl * 1.1), -0.2), eye=1.15, brows=-0.6, mood='alert')])
intro_slot(EP, **NOPUD, props_back=[WDRUM, DRAIN()])

# 1 title: dawn, the clean alley, Kamla already at work in the distance of the frame
EP.shot('title', dur=6.4, cam=move((560, 860, 1.02), (560, 1040, 1.02)), music='intro', **NOPUD, rays=0.35,
        props_back=[WDRUM, DRAIN()], actors=[whisker()])

# 2 every morning, Kamla and her long broom
EP.shot('dawn', lines=['n1a'], pre=0.5, post=0.5, music='calm', **NOPUD, rays=0.4, tint=(1.0, 0.98, 1.02),
        cam=move((640, 1480, 1.25), (620, 1500, 1.38)), sfx=[(0.3, 'swish'), (1.8, 'swish'), (3.3, 'swish'), (4.8, 'swish')],
        props_back=[WDRUM, DRAIN(), K(ease(1010, 800), sweep=1, sp=SP, phase=lambda tl, d: tl * 2.2)],
        actors=[whisker(), Actor('tiger', 'curl', at=(560, 1895), scale=TS, eye=0.0)])

# 3 just there, like the drums and the dustbins; Tiger in her way
T_WAY = (585, 1892)
KX3 = lambda tl, d: lerp(1080, 800, smooth(tl / (d * 0.55)))
EP.shot('there', lines=['n1b', 'k1'], pre=0.4, gap=0.1, post=1.3, **NOPUD, rays=0.4,
        cam=move((660, 1500, 1.3), (640, 1560, 1.5)),
        sfx=[(0.5, 'swish'), (2.2, 'swish'), (4.0, 'swish'), (5.8, 'swish')],
        props_back=[WDRUM, DRAIN(),
                    K(KX3, sweep=lambda tl, d: 1 if (tl < L0('there', 'k1') - 0.5 or tl > L0('there', 'k1', 1.0) + 0.3) else 0,
                      sp=SP, phase=lambda tl, d: tl * 2.2 if tl < d * 0.55 else 0.0,
                      laugh=0.0)],
        actors=[whisker(),
                Actor('tiger', 'lick', at=T_WAY, scale=TS, look=(-0.6, 0.3), tail=0.5)])

# 4 "She's only the sweeper."  "Only. Hmm."
EP.shot('only', lines=['t1', 'w1'], pre=0.4, gap=0.8, post=0.8, **NOPUD, rays=0.4, fade=True,
        cam=move((500, 1690, 1.55), (470, 1670, 1.8)), sfx=[(0.2, 'swish'), (2.4, 'swish')],
        props_back=[WDRUM, DRAIN(), K(ease(900, 1120), face=1, sweep=1, sp=SP, phase=lambda tl, d: tl * 2.2)],
        actors=[whisker(eye=lambda tl, d: 0.5 if tl > L0('only', 't1', 0.6) else 0.0, eye_open_r=0.0, look=(0.8, 0.5),
                        head_lift=lambda tl, d: 0.45 * smooth((tl - 0.2) / 0.5) * (1 - smooth((tl - 1.0) / 0.6)) + 0.4 * smooth((tl - L0('only', 't1', 0.7)) / 0.6),
                        smile=0.4),
                tiger(look=lambda tl, d: (0.8, -0.2) if tl < 0.9 else (-0.8, -0.5), brows=-0.3, tilt=0.1, tail=0.5)])

# 5 Holi: Kamla does not come
EP.shot('holi', lines=['n2a', 'n2b'], pre=0.9, gap=0.2, post=0.5, card='Holi', fade=True, music='playful', **NOPUD, rays=0.4, tint=GOLD,
        cam=move((560, 1300, 1.05), (600, 1500, 1.3)), sfx=[(0.2, 'dhol'), (1.7, 'dhol'), (3.2, 'dhol'), (4.9, 'dhol'), (6.6, 'dhol')],
        props_back=[('gulal', 540, 1180, 1.0), WDRUM, DRAIN(), ('mess', 0, 0, 1.0, dict(amount=ease(0.0, 0.42)))],
        actors=[whisker(eye=0.4, eye_open_r=0.0, look=(0.8, 0.3), head_lift=0.3), tiger(look=(0.6, -0.5), smile=0.6, tail=0.8)])

# 6 by the second evening
EP.shot('mess', lines=['n3a', 'n3b'], pre=0.5, gap=0.2, post=0.4, tod='sunset', tint=SOUR, music='tension', **NOPUD, rays=0.2, fade=True,
        cam=move((600, 1560, 1.25), (760, 1700, 1.75)), sfx=[(2.6, 'pop'), (3.4, 'pop'), (4.4, 'pop'), (5.6, 'pop'), (6.4, 'pop')],
        props_back=[WDRUM, DRAIN(True), ('mess', 0, 0, 1.0, dict(amount=ease(0.42, 1.0, 0.3, 7.0)))],
        actors=[whisker(), ])

# 7 the drain, the flies
EP.shot('drain', lines=['n3c'], pre=0.3, gap=0.0, post=0.3, tod='sunset', tint=SOUR, **NOPUD, rays=0.2,
        cam=move((760, 1700, 1.7), (728, 1640, 1.55)), sfx=[(0.2, 'buzz'), (2.6, 'buzz'), (5.0, 'buzz')],
        props_back=[WDRUM, DRAIN(True), ('mess', 0, 0, 1.0, dict(pop=False))],
        props_front=[('stink', DR[0], DR[1] - 20, 1.0, dict(a=ease(0.3, 1.0, 0, 1.5))),
                     ('flies', 790, 1640, 1.0, dict(n=16, a=lambda tl, d: smooth((tl - L0('drain', 'n3c', 0.4)) / 0.8))),
                     ('flies', 620, 1560, 0.9, dict(n=10, a=lambda tl, d: smooth((tl - L0('drain', 'n3c', 0.5)) / 0.8)))])

# 8 rats stroll past the blue drum in daylight
EP.shot('rats', lines=['n3d'], pre=0.3, post=0.5, tod='sunset', tint=SOUR, **NOPUD, rays=0.2,
        cam=move((470, 1700, 1.6), (450, 1690, 1.75)), sfx=[(0.8, 'squeak'), (2.6, 'squeak'), (1.0, 'buzz')],
        props_back=[WDRUM, ('mess', 0, 0, 1.0, dict(pop=False))],
        props_front=[('rat', lambda tl, d: 900 - tl * 78, 1880, 0.7, dict(face=-1)),
                     ('rat', lambda tl, d: 1120 - tl * 70, 1905, 0.82, dict(face=-1)),
                     ('flies', 640, 1640, 0.9, dict(n=9))],
        actors=[whisker(eye=0.45, eye_open_r=0.0, look=(0.8, 0.9), head_lift=0.3),
                tiger((640, 1790), look=lambda tl, d: (lerp(0.8, -0.6, smooth(tl / d)), 0.7), eye=1.1, mood='alert', brows=-0.6, tail=0.2,
                      fur_spiky=0.5)])

# 9 Sultan holds his nose
EP.shot('sultan', lines=['n4'], pre=0.2, post=0.4, tod='sunset', props=False, tint=GOLD, **NOPUD, rays=0,
        cam=move((540, 1010, 1.0), (540, 1020, 1.07)), sfx=[(0.1, 'bell'), (0.3, 'buzz')],
        props_back=[('sultanwin38', 0, 0, 1.0)])

# 9b Bruno moves out
EP.shot('bruno', lines=['n4b'], pre=0.2, post=0.5, tod='sunset', tint=SOUR, **NOPUD, rays=0.2,
        cam=move((690, 1640, 1.45), (715, 1640, 1.5)), sfx=[(0.2, 'footsteps'), (1.6, 'footsteps')],
        props_back=[WDRUM, DRAIN(True), ('mess', 0, 0, 1.0, dict(pop=False))],
        props_front=[('flies', 640, 1660, 0.9, dict(n=9))],
        actors=[Walker('bruno', [(0.0, 560, 1900), (1.0, 1180, 1880)], CAT, tail_up=0.1, hd=0.35, eye=0.6, step=0.05)])

# 10 "It's disgusting! Who let it get like this?"  "Nobody let it. Somebody simply stopped holding it back."
TW = Walker('tiger', [(0.0, 1010, 1900), (0.1, 860, 1880), (0.17, 760, 1908), (0.25, T_HOME[0] + 40, T_HOME[1])], TS, tail_up=0.3, step=0.07,
            hd=lambda tl, d: 0.3 * (1 - smooth((tl / d - 0.2) / 0.05)))
_ARR = 0.25
EP.shot('disgust', lines=['t2', 'w2a'], pre=2.2, gap=0.55, post=0.8, tod='sunset', tint=SOUR, music='sad', **NOPUD, rays=0.2, fade=True,
        cam=move((640, 1640, 1.4), (490, 1670, 1.72), 0.5, 6.0), sfx=[(0.2, 'footsteps'), (0.5, 'buzz')],
        props_back=[WDRUM, DRAIN(True), ('mess', 0, 0, 1.0, dict(pop=False))],
        props_front=[('flies', 800, 1700, 0.9, dict(n=10))],
        actors=[whisker(eye=lambda tl, d: 0.5 if tl > 3.0 else 0.0, eye_open_r=0.0, look=(0.8, 0.6), head_lift=ease(0, 0.45, 3.0, 3.8), smile=0.2),
                Seq(TW, Actor('tiger', 'sit', at=(T_HOME[0] + 40, T_HOME[1]), scale=TS, look=(-0.8, -0.5), brows=0.5, mood='alert', tail=0.3, fur_spiky=0.3,
                      paw_raise=lambda tl, d: 0.6 * smooth((tl - L0('disgust', 't2', 0.4)) / 0.3) * (1 - smooth((tl - L0('disgust', 't2', 1.0)) / 0.5))), _ARR)])

MESSY = dict(tod='sunset', tint=SOUR, **NOPUD, rays=0.2)
EP.shot('never_here', lines=['t2b', 'w2b'], pre=0.2, gap=0.6, post=0.7, **MESSY, cam=move((490, 1670, 1.72), (480, 1665, 1.85)),
        props_back=[WDRUM, DRAIN(True), ('mess', 0, 0, 1.0, dict(pop=False))],
        actors=[whisker(eye=0.5, eye_open_r=0.0, look=(0.8, 0.6), head_lift=0.45, smile=0.3),
                tiger((T_HOME[0] + 40, T_HOME[1]), look=(-0.8, -0.5), eye=1.05, brows=ease(0.3, -0.6, 1, 3), tail=0.3, tilt=0.08)])

# 11 Tiger stood very still among the peels
EP.shot('still', lines=['n5', 't2c'], pre=0.6, gap=0.4, post=0.8, tod='sunset', tint=SOUR, music='sad', **NOPUD, rays=0.2,
        cam=move((640, 1790, 2.1), (635, 1775, 2.5)),
        props_back=[WDRUM, DRAIN(True), ('mess', 0, 0, 1.0, dict(pop=False))],
        actors=[tiger((T_HOME[0] + 40, T_HOME[1]), look=lambda tl, d: (0.5, 0.8) if tl < L0('still', 't2c') else EYES, eye=1.05, brows=-0.8, smile=-1.0, blink=False,
                      tail=0.1, breathe=0.2)])

# 12 the fourth morning: swish, swish
KX12 = lambda tl, d: lerp(1260, 1010, smooth((tl - 1.0) / 3.2))
_BEG = lambda: L0('return', 'n6b', 0.72)
EP.shot('return', lines=['n6a', 'n6b'], pre=1.0, gap=0.9, post=0.9, card='The fourth morning', fade=True, music='calm', **NOPUD, rays=0.45,
        cam=move((620, 1480, 1.18), (668, 1500, 1.32)),
        sfx=[(1.0, 'swish'), (2.6, 'swish')],
        props_back=[WDRUM, DRAIN(True), ('mess', 0, 0, 1.0, dict(pop=False, clear_x=lambda tl, d: tipx(1010, SP(tl, d)) if tl > _BEG() + 0.4 else None)),
                    K(KX12, sweep=lambda tl, d: 1 if tl > _BEG() else 0, sp=SP, phase=lambda tl, d: tl * 2.4 if 1.0 < tl < 4.2 else 0.0,
                      worry=lambda tl, d: 1.0 if L0('return', 'n6b', 0.0) < tl < _BEG() else 0.0,
                      bend=lambda tl, d: None if tl > _BEG() else 0.28 + 0.14 * smooth((tl - L0('return', 'n6b', 0.3)) / 0.7))],
        props_front=[('flies', 800, 1680, 0.9, dict(n=8))],
        actors=[whisker(eye=lambda tl, d: 0.5 if tl > 1.4 else 0.0, eye_open_r=0.0, look=(0.9, 0.2), head_lift=ease(0.0, 0.5, 1.4, 2.2)),
                tiger(look=lambda tl, d: (0.9, -0.1) if tl > 1.2 else (0.0, 0.6), eye=1.1, mood='alert', brows=-0.4,
                      tail=lambda tl, d: 0.2 + 0.6 * smooth((tl - 1.2) / 0.5))])

# 13 one stroke at a time
T_WALL = (505, 1795)
KX13 = lambda tl, d: lerp(1010, 730, tl / d)
CL13 = lambda tl, d: tipx(KX13(tl, d), SP(tl, d)) + 10
EP.shot('sweep', lines=['n7a'], pre=0.5, post=1.0, music='wise', **NOPUD, rays=lambda tl, d: 0.3 + 0.3 * tl / d,
        cam=move((660, 1560, 1.3), (630, 1560, 1.4)),
        sfx=[(k * 1.37, 'swish') for k in range(8)],
        props_back=[WDRUM, ('drain', DR[0], DR[1], 0.9, dict(removed=lambda tl, d: 0 if CL13(tl, d) > DR[0] else 99)),
                    ('mess', 0, 0, 1.0, dict(pop=False, clear_x=CL13)),
                    ('heap', lambda tl, d: CL13(tl, d) - 60, KY + 30, 0.95, dict(n=lambda tl, d: 0.3 + 0.7 * tl / d)),
                    K(KX13, sweep=1, sp=SP, phase=lambda tl, d: tl * 1.6)],
        actors=[whisker(eye=0.5, eye_open_r=0.0, look=(0.9, 0.4), head_lift=0.45, smile=0.5),
                tiger(T_WALL, look=lambda tl, d: (0.85, 0.1 + 0.25 * math.sin(tl * 4.6)), eye=1.1, brows=-0.3, tail=0.6, smile=0.3)])

# 14 Tiger walks over and rubs once against her ankle;  "Oho! And what did I do to deserve this?"
KX14 = 760
TA = Walker('tiger', [(0.0, T_WALL[0], T_WALL[1]), (0.06, T_WALL[0], T_WALL[1]), (0.3, 668, 1884), (0.36, 690, 1884), (0.42, 664, 1884),
                      (0.48, 684, 1884), (1.0, 684, 1884)], TS, tail_up=1.0, step=0.07, face=1,
            eye=lambda tl, d: 1.0 if tl / d < 0.28 else (0.0 if tl / d < 0.52 else 0.9),
            hd=lambda tl, d: 0.25 * smooth((tl / d - 0.27) / 0.05) * (1 - smooth((tl / d - 0.5) / 0.06)))
_K2 = lambda k=0.0: L0('ankle', 'k2', k)
EP.shot('ankle', lines=['n7b', 'k2'], pre=0.4, gap=1.0, post=0.7, music='home', **NOPUD, rays=0.55, tint=GOLD, fade=True,
        cam=FnCam(lambda tl, d: tuple(lerp(a, b, smooth((tl - _K2() + 0.9) / 1.2)) for a, b in zip((690, 1740, 1.9), (678, 1540, 1.35)))),
        sfx=[(0.6, 'footsteps')],
        props_back=[WDRUM, DRAIN(), ('heap', 560, KY + 34, 0.95, dict(n=1.0)),
                    K(KX14, sweep=0, laugh=lambda tl, d: 1.0 if _K2(-0.05) < tl < _K2(1.0) + 0.6 else 0.0,
                      bend=lambda tl, d: 0.28 + 0.2 * smooth((tl - _K2() + 1.0) / 0.6))],
        actors=[whisker(eye=0.5, eye_open_r=0.0, look=(0.9, 0.5), head_lift=0.45, smile=0.7), TA])

# 15 "Everything."
EP.shot('everything', lines=['t3', 'n8'], pre=0.5, gap=0.5, post=0.7, **NOPUD, rays=0.55, tint=GOLD,
        cam=move((684, 1800, 2.5), (684, 1790, 2.85)), sfx=[(1.9, 'purr')],
        props_back=[WDRUM, DRAIN(), K(KX14, sweep=0, bend=0.48, laugh=1.0)],
        actors=[tiger((672, 1888), look=(0.5, -0.9), eye=ease(1.0, 0.8, 2.2, 3.4), smile=0.9, brows=-0.2, tilt=-0.1, tail=0.9, blink=False)])

# 16 Whisker lowers his head as she passes; Tiger lowers too
_N9 = lambda k=0.0: L0('bow', 'n9', k)
EP.shot('bow', lines=['n9'], pre=0.5, post=0.9, **NOPUD, rays=0.6, tint=GOLD, fade=True,
        cam=move((600, 1560, 1.25), (520, 1620, 1.5)), sfx=[(0.3, 'swish'), (2.0, 'swish'), (3.8, 'swish'), (5.8, 'swish')],
        props_back=[WDRUM, DRAIN(), K(ease(700, 1190), face=1, sweep=1, sp=SP, phase=lambda tl, d: tl * 2.0),
                    ('heap', lambda tl, d: tipx(lerp(700, 1190, smooth(tl / d)), SP(tl, d), 1) + 60, KY + 30, 0.95, dict(n=1.0))],
        actors=[whisker(eye=lambda tl, d: 0.5 * (1 - smooth((tl - _N9(0.35)) / 0.8)), eye_open_r=0.0, look=(0.9, 0.5), smile=0.7,
                        head_lift=lambda tl, d: 0.5 * (1 - smooth((tl - _N9(0.3)) / 1.0))),
                tiger(look=lambda tl, d: (0.9, 0.0) if tl < _N9(0.75) else (-0.3, 0.9),
                      eye=lambda tl, d: 1.0 - 0.9 * smooth((tl - _N9(0.85)) / 0.6), smile=0.6, tail=0.6, blink=False,
                      head_dy=lambda tl, d: 20 * smooth((tl - _N9(0.8)) / 0.8), tilt=lambda tl, d: 0.05 * smooth((tl - _N9(0.8)) / 0.8))])

# 17 Tiger, to the children
EP.shot('purr_them', lines=['t4'], pre=0.6, post=4.2, music='home', **NOPUD, rays=0.6, tint=GOLD, fade=True, cam=move((500, 1660, 1.75), (520, 1630, 1.6)),
        sfx=[(0.3, 'purr')], props_back=[WDRUM, DRAIN()],
        actors=[whisker(eye=0.4, eye_open_r=0.0, look=(0.8, 0.5), head_lift=0.4, smile=0.8), tiger(look=EYES, eye=1.0, brows=-0.2, smile=0.8, tail=0.8)])
story_end(EP, 't4')
# 18 the closing card
EP.shot('end', lines=['w5'], pre=1.0, post=3.5, music='wise', **NOPUD, cam=move((560, 1450, 1.3), (570, 1460, 1.4)), rays=0.5,
        props_back=[WDRUM, DRAIN(), ('broomlean', 520, 1745, 0.8)],
        actors=[whisker(eye=0.0, eye_open_r=0.5, smile=1.0), Actor('tiger', 'curl', at=(640, 1890), scale=TS, eye=0.0, smile=0.8)])

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('there', 'bruno'), hold={'purr_them': 2.2, 'end': 1.8})
