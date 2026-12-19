"""Episode 37: Which Is Dearer, Name or Body? (health).

Everything episode-specific lives in this file (shared framework code is untouched):
- set 'wall': a long side-on run of wall tops from the tea stall to the temple, with parallax houses behind.
  Extra times of day 'dawn' and 'noon' are added to TOD in this process.
- shot.fx = dict(swim=, ghost=, roll=, heat=): the lane tilts, swims and doubles (dizzy Tiger) or shimmers (noon heat).
- a closing 'source' card (quote + reference) after the lesson card.
- cast: Kesar the ginger tom. Tiger's kinked tail by wrapping art._tail.
- props: catp (any cat as a prop), egg, sweat, dizzy, puff, petals, medal, wellcat, zzz, sunpatch, fishp, birds.
- sounds: runsteps, sizzle, chirp, cheer.
"""
import math, random
import numpy as np
import cairo
import soundfile as _sf
import whisker.engine as _eng
import whisker.art as _art
import whisker.score as _sc
from whisker import voices as _voices
from whisker import rules
from whisker.engine import *
from whisker.art import W, H, tea_stall, fish_head

S = SPOTS


def _c4(c):
    c = hexc(c) if isinstance(c, str) else tuple(c)
    return c if len(c) == 4 else c + (1.0,)


def mx(a, b, t):
    a, b = _c4(a), _c4(b)
    return tuple(a[i] * (1 - t) + b[i] * t for i in range(4))

import os as _os
REEL = _os.environ.get('WHISKER_REEL') == '1'   # the admin-download Reel copy (2:59 at most)

# ------------------------------------------------------------------ voice clips: trim the trailing silence
_synth0 = _voices.synth


def _synth_trim(text, vkey, out_path=None):
    path, dur = _synth0(text, vkey, out_path)
    x, sr = _sf.read(path)
    x = np.abs(x if x.ndim == 1 else x.mean(1))
    idx = np.where(x > 0.02 * x.max())[0]
    return path, min(dur, idx[-1] / sr + 0.3)


_voices.synth = _synth_trim

if REEL:   # the 2:59 Reel copy: voices 1.1x faster, pitch kept (as Science does past 5:30)
    _voices.SLOW, _voices.EDGE_SLOW = 1.0, 0   # the slower storytelling pace is for the website copy only
    import hashlib as _hl, subprocess as _sp
    _synth1 = _voices.synth

    def _synth_fast(text, vkey, out_path=None):
        path, dur = _synth1(text, vkey, out_path)
        fast = path[:-4] + '_x110.wav'
        if not _os.path.exists(fast):
            _sp.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', path, '-af', 'atempo=1.1', fast], check=True)
        return fast, dur / 1.1

    _voices.synth = _synth_fast

# shorter automatic padding; pauses are set shot by shot
# Website version (Kunal 2026-12-19: "make the pace of the video slower"): roomy pauses. The admin-download Reel copy
# (WHISKER_REEL=1) starts tight and drops the site-only shots so it fits 2:59.
_eng.EXTRA_PRE, _eng.EXTRA_POST, _eng.EXTRA_GAP = (0.2, 0.3, 0.4) if REEL else (0.7, 1.2, 1.0)

KESAR = dict(body='#b85a26', shade='#8a3e18', light='#de8a4c', white='#efd6b0',
             eye='#ffe84a', ear='#d39484', stripe='#7a3210', notch=True, eye_size=0.95,
             head=0.94, line=(0.2, 0.09, 0.04), thin=0.76)
CAST['kesar'] = dict(pal=KESAR, voice='bruno', size=0.9, sub='#ffc9a0')

TOD['dawn'] = dict(sky=('#5b5a8e', '#e8a0a0', '#ffd0a8', '#fff0d0'), sun=(1, 0.8, 0.6), glow=0.6, lamp=0.3,
                   tint=(1.0, 0.94, 0.97), rays=0.6)
TOD['noon'] = dict(sky=('#3f95e0', '#9fd4f4', '#f2f6e0', '#fffdf0'), sun=(1, 1, 0.9), glow=0.0, lamp=0.0,
                   tint=(1.06, 1.02, 0.9), rays=0.4)

EP = Episode(
    id='ep37', title='Which Is Dearer, Name or Body?',
    nugget='Your body is the only home you will ever have.',
    nugget_sub='Be gentle with it. Feed it when it is hungry, rest it when it is tired, '
               'and let it lie in the sun.',
    source='Tao Te Ching, chapter 44', tod='morning', rain=False, seed=37,
    quotes=[('Fame or health, which is dearer?', 'Tao Te Ching, chapter 44'),
            ('When hungry, eat. When tired, sleep.', 'Zen saying')],
    title_hold=3.5 if REEL else None,
    rules=True)   # series rules copied from The Ways of Science (whisker/rules.py, SERIES-RULES.md)

EP.lines([
    # cold open (production/whisker/narration/ep37.json): setup -> cliffhanger -> series intro -> title
    ('co1', 'narrator', '[excited]There was going to be a race! Along the top of every wall. And Tiger wanted to win more than anything.'),
    ('co2', 'tiger', "No time! Kesar's faster on the corners!"),
    ('co3', 'narrator', '[thinking]Tiger trained day and night. No food. No sleep. Can you guess what happened on race day?'),
    ('n1a', 'narrator', 'The wall race was in three days.'),
    ('n1b', 'narrator', 'From the tea stall to the temple, along the top of every wall in the lane.'),
    ('n1c', 'narrator', 'Whoever won would be Fastest Cat in the Alley, until next Diwali.'),
    ('n2', 'narrator', 'Tiger meant to win.'),
    # Kunal 2026-12-19 (second note): Tiger tells the children what he feels, all the way through
    ('tf1', 'tiger', "[excited]I really, really want to win! Do you know that feeling? When your heart runs faster than your legs?"),
    ('n3a', 'narrator', 'Tiger ran the walls at dawn.'),
    ('n3b', 'narrator', 'At noon, on bricks hot enough to fry an egg.'),
    ('n3c', 'narrator', 'And at midnight, by streetlight.'),
    ('n4', 'narrator', 'Tiger forgot to eat, then forgot to sleep, and drank only when passing a puddle.'),
    ('sn1', 'narrator', "[small]Tiger's tummy was empty. Tiger's eyes were heavy."),
    ('tf2', 'tiger', "[whine]My tummy is rumbling... and my eyes keep closing. But if I stop, Kesar will win."),
    ('w1', 'whisker', '[small]Hey, little brother. You look so tired. Come and lie in the sun with me, just for a bit?'),
    ('t1', 'tiger', "No time! Kesar's faster on the corners!"),
    ('n5a', 'narrator', 'On the morning of the race, Tiger felt very strange.'),
    ('tf3', 'tiger', "[small]Why is everything wobbling? My legs feel like jelly..."),
    ('n5b', 'narrator', 'The lane tilted. The walls swam.'),
    ('b1', 'bruno', 'Go!'),
    ('n6a', 'narrator', 'Tiger made it to the first drainpipe, and sat down, hard, on the bricks.'),
    ('n6b', 'narrator', 'Megh won.'),
    ('n6c', 'narrator', "Tiger didn't even see the finish."),
    ('sn2', 'narrator', "[small]All that training. And Tiger didn't even finish."),
    ('tf4', 'tiger', "[sad]I let everyone down. I let myself down."),
    ('n7', 'narrator', "That night Tiger lay shivering on Whisker's cardboard. Whisker lay down close beside him, to keep him warm."),
    # Kunal 2026-12-19: "let tiger express his feelings ... heart to heart connect ... whiskers suggestions should be
    # heartfelt not preachy"
    ('t2', 'tiger', '[sad]I trained so hard, Whisker. Harder than anyone!'),
    ('t2b', 'tiger', "[small]And I couldn't even finish. Everybody saw me sit down. I wanted to disappear."),
    ('ta1', 'tiger', "[small]Have you ever wanted something so much... that you forgot about everything else?"),
    # Kunal 2026-12-19 (third note): Whisker is a caring big brother, not a preacher; both say how they really feel.
# Whisker doesn't advise: he tells his own story and stays with Tiger.
    ('w2a', 'whisker', '[small]Oh, little one. Come here. I saw you sit down... and my heart hurt for you.'),
    ('w2s1', 'whisker', '[small]You know, when I was young, I chased pigeons from morning till night. I forgot to eat. I forgot to sleep.'),
    ('w2s2', 'whisker', '[small]One evening I fell asleep in a gutter, too tired to walk home. I felt so silly. An old cat found me, and shared her fish with me.'),
    ('w2s3', 'whisker', "[wonder]She didn't scold me. She just stayed with me, until I felt better. So tonight, I'm staying with you."),
    ('t3', 'tiger', '[small]I just wanted everyone to call me Fastest Cat. Is that silly?'),
    ('w3a', 'whisker', '[small]Not silly at all. I would have wanted it too.'),
    ('w3b', 'whisker', '[thinking]Can I ask you something, just between us? Right now, shivering here... The name, or a body that feels well. Which one do you miss more?'),
    ('sn3', 'narrator', '[thinking]A name, or feeling well. Which would you choose?'),
    ('n8', 'narrator', "Tiger didn't have to think about it."),
    ('t4', 'tiger', '[small]I just want to feel better. I miss feeling like me.'),
    ('w4a', 'whisker', "[small]Then that's what we'll do, together. I'm right here with you."),
    ('w4b', 'whisker', "[small]When you're hungry, we'll eat. I'll share my fish."),
    ('w4c', 'whisker', "[small]When you're tired, you sleep. I'll keep watch."),
    ('w4d', 'whisker', "[wonder]And when the sun comes out, we'll go and lie in it, side by side."),
    ('w4e', 'whisker', "[small]And next year, if you still want to race, I'll be the one cheering the loudest."),
    ('n9a', 'narrator', 'Over the next week Tiger did exactly that. He grumbled, and Whisker just smiled.'),
    ('tf5', 'tiger', '[whine]Resting is so boring, Whisker!'),
    ('n9b', 'narrator', 'Then one morning, Tiger ran the wall from end to end, just for the joy of it,'),
    ('n9c', 'narrator', 'and arrived feeling better than ever.'),
    ('t5', 'tiger', "[excited]Whisker! I'm not Fastest Cat... but I feel like me again!"),
    ('sn4', 'narrator', '[wonder]A rested body runs happily.'),
    ('n10', 'narrator', "Nobody was timing. It didn't matter at all."),
    ('sn5', 'narrator', "[sure]Look after your body, little one. Eat, sleep, and play in the sun. It's the only home you'll ever have."),
])

# ------------------------------------------------------------------ Tiger's kinked tail (from story 15 onward)
_tail0 = _art._tail


def _tail_kink(ctx, P, pts, width, s):
    if P is not TIGER:
        return _tail0(ctx, P, pts, width, s)
    (ex, ey), (px, py) = pts[-1], pts[-2]
    dx, dy = ex - px, ey - py
    n = math.hypot(dx, dy) or 1.0
    dx, dy = dx / n, dy / n
    a = 1.35
    kx, ky = dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
    L = width * 1.25
    tip = (ex + kx * L, ey + ky * L)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(ex, ey)
    ctx.line_to(*tip)
    setc(ctx, P['line'])
    ctx.set_line_width(width * 0.86 + 8 * s)
    ctx.stroke()
    _tail0(ctx, P, pts, width, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(ex, ey)
    ctx.line_to(*tip)
    setc(ctx, P['body'])
    ctx.set_line_width(width * 0.86)
    ctx.stroke()
    if P.get('stripe'):
        ctx.move_to(ex + kx * L * 0.45, ey + ky * L * 0.45)
        ctx.line_to(ex + kx * L * 0.7, ey + ky * L * 0.7)
        setc(ctx, P['stripe'])
        ctx.set_line_width(width * 0.78)
        ctx.set_line_cap(cairo.LINE_CAP_BUTT)
        ctx.stroke()
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)


_art._tail = _tail_kink


# ================================================================== cats as props
def catp(ctx, x, y, s=1.0, t=0.0, char='tiger', pose='sit', face=1, phase=None, rot=0.0, a=1.0, flip=False, **kw):
    """Any cat as a prop. pose: sit | walk | run | curl | drink."""
    P = CAST[char]['pal']
    s2 = s * CAST[char]['size']
    m = max(EP.mouth(char, t), kw.pop('mouth', 0.0))
    ctx.save()
    if rot:
        ctx.translate(x, y)
        ctx.rotate(rot)
        ctx.translate(-x, -y)
    if flip:
        ctx.translate(x, 0)
        ctx.scale(-1, 1)
        ctx.translate(-x, 0)
    if a < 0.99:
        ctx.push_group()
    if pose == 'sit':
        eye = kw.pop('eye', 1.0) * (blink(t, sum(map(ord, char)) % 7 * 0.37) if kw.pop('blink', True) else 1)
        cat_sit(ctx, P, x, y, s2, t, eye_open=eye, mouth=m, **_eng._only(cat_sit, kw))
    elif pose in ('walk', 'run'):
        cat_walk(ctx, P, x, y, s2, t, phase=t * (16 if pose == 'run' else 7) if phase is None else phase,
                 run=1 if pose == 'run' else 0, face=face, mouth=m, eye_open=kw.pop('eye', 1.0), **_eng._only(cat_walk, kw))
    elif pose == 'drink':
        lap = abs(math.sin(t * 9))
        cat_walk(ctx, P, x, y, s2, t, phase=0, face=face, head_down=0.9 + 0.1 * lap, mouth=lap * 0.7, tail_up=0.5)
    elif pose == 'curl':
        cat_curl(ctx, P, x, y, s2, t, eye_open=kw.pop('eye', 0.0), mouth=m, **_eng._only(cat_curl, kw))
    if a < 0.99:
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(max(a, 0))
    ctx.restore()


def cat(char, pose, x, y, sc, **k):
    return ('catp', x, y, sc, dict(char=char, pose=pose, **k))


def PR(name, x, y, sc=1.0, **k):
    return (name, x, y, sc, k)


# ================================================================== small props
def egg(ctx, x, y, s=1.0, t=0.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s * 0.42)
    ctx.move_to(-70, 0)
    ctx.curve_to(-80, -50, -20, -62, 10, -48)
    ctx.curve_to(60, -66, 96, -20, 74, 14)
    ctx.curve_to(60, 52, 0, 40, -24, 46)
    ctx.curve_to(-60, 54, -66, 24, -70, 0)
    fill_stroke(ctx, '#fffaf0', 4)
    ellipse(ctx, 6, -4, 30, 28)
    fill_stroke(ctx, '#f6b21a', 3)
    setc(ctx, (1, 1, 1, 0.7))
    ellipse(ctx, -4, -14, 9, 7)
    ctx.fill()
    ctx.restore()
    for k in range(4):                                   # sizzle steam
        ph = (t * 0.9 + k * 0.27) % 1
        xx = x + (k - 1.5) * 34 * s + math.sin(t * 3 + k) * 8
        ctx.move_to(xx, y - 26 * s - ph * 120 * s)
        ctx.rel_curve_to(14 * s, -14 * s, -14 * s, -26 * s, 0, -42 * s)
        setc(ctx, (1, 1, 1, 0.55 * (1 - ph)))
        ctx.set_line_width(6 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()


def sweat(ctx, x, y, s=1.0, t=0.0):
    for k in range(4):
        ph = (t * 1.7 + k * 0.25) % 1
        dx, dy = -60 * s - ph * 130 * s - k * 10, -150 * s - k * 34 * s + ph * ph * 120 * s
        ctx.save()
        ctx.translate(x + dx, y + dy)
        ctx.rotate(-1.0)
        ctx.scale(s, s)
        ctx.move_to(0, -16)
        ctx.curve_to(12, 0, 10, 14, 0, 14)
        ctx.curve_to(-10, 14, -12, 0, 0, -16)
        setc(ctx, (0.6, 0.85, 1.0, 0.9 * (1 - ph)))
        ctx.fill_preserve()
        setc(ctx, (0.2, 0.4, 0.7, 0.6 * (1 - ph)))
        ctx.set_line_width(2.5)
        ctx.stroke()
        ctx.restore()


def _star(ctx, x, y, r, rot=0.0):
    for i in range(10):
        a = rot + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        (ctx.move_to if i == 0 else ctx.line_to)(x + rr * math.sin(a), y - rr * math.cos(a))
    ctx.close_path()


def dizzy(ctx, x, y, s=1.0, t=0.0, a=1.0):
    if a <= 0.02:
        return
    for k in range(4):
        ang = t * 3.2 + k * math.pi / 2
        px, py = x + math.cos(ang) * 95 * s, y + math.sin(ang) * 26 * s
        back = math.sin(ang) < 0
        _star(ctx, px, py, (15 if back else 20) * s, t * 2 + k)
        setc(ctx, '#ffe27a', a * (0.55 if back else 1))
        ctx.fill_preserve()
        setc(ctx, (0.45, 0.3, 0.05, a * (0.5 if back else 0.9)))
        ctx.set_line_width(2.5 * s)
        ctx.stroke()


def puff(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """A dust puff; k runs 0..1."""
    if k <= 0 or k >= 1:
        return
    for i in range(7):
        a = i * 0.9
        r = (30 + 16 * (i % 3)) * s * (0.5 + k)
        setc(ctx, (0.93, 0.87, 0.78, 0.7 * (1 - k)))
        ellipse(ctx, x + math.cos(a) * 110 * s * k * (1 if i % 2 else -1), y - 14 * s - abs(math.sin(a)) * 50 * s * k, r, r * 0.7)
        ctx.fill()


def petals(ctx, x, y, s=1.0, t=0.0, k=0.0):
    """Marigold petals bursting; k = seconds since the burst."""
    if k <= 0:
        return
    rnd = random.Random(5)
    for i in range(46):
        a, v = rnd.uniform(-2.9, -0.2), rnd.uniform(260, 620)
        px = x + math.cos(a) * v * k * s
        py = y + (math.sin(a) * v * k + 380 * k * k) * s
        ctx.save()
        ctx.translate(px, py)
        ctx.rotate(k * rnd.uniform(-6, 6) + i)
        setc(ctx, rnd.choice(['#ff9a1a', '#ffc21a', '#f2701a', '#ffd95a']), max(0, 1 - k / 2.2))
        ellipse(ctx, 0, 0, 13 * s, 7 * s)
        ctx.fill()
        ctx.restore()


def medal(ctx, x, y, s=1.0, t=0.0, a=1.0):
    if a <= 0.02:
        return
    ctx.push_group()
    y = y + math.sin(t * 1.6) * 6
    for sx in (-1, 1):
        poly(ctx, [(x + sx * 8 * s, y - 40 * s), (x + sx * 52 * s, y - 150 * s), (x + sx * 92 * s, y - 150 * s), (x + sx * 40 * s, y - 20 * s)])
        fill_stroke(ctx, '#c8372f' if sx < 0 else '#2f62b8', 4 * s)
    ellipse(ctx, x, y + 30 * s, 74 * s, 74 * s)
    ctx.set_source(rad_grad(x - 20 * s, y + 8 * s, 4, 90 * s, [(0, '#fff3b0'), (0.6, '#f2bd2c'), (1, '#b77c12')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4 * s)
    ctx.stroke()
    ellipse(ctx, x, y + 30 * s, 56 * s, 56 * s)
    setc(ctx, (0.55, 0.35, 0.05, 0.6))
    ctx.set_line_width(3 * s)
    ctx.stroke()
    ctx.select_font_face('Yatra One', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(84 * s)
    e = ctx.text_extents('1')
    ctx.move_to(x - e.x_advance / 2, y + 60 * s)
    setc(ctx, '#8a5a08')
    ctx.show_text('1')
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


def wellcat(ctx, x, y, s=1.0, t=0.0, a=1.0, glow=1.0):
    """A small, well, sleeping Tiger in a warm glow."""
    if a <= 0.02:
        return
    ctx.push_group()
    y = y + math.sin(t * 1.6 + 2) * 6
    r = 150 * s * (1 + 0.04 * math.sin(t * 2.2))
    ctx.set_source(rad_grad(x, y, 10, r, [(0, (1, 0.93, 0.6, 0.85 * glow)), (0.6, (1, 0.8, 0.4, 0.35 * glow)), (1, (1, 0.8, 0.4, 0))]))
    ellipse(ctx, x, y, r, r)
    ctx.fill()
    cat_curl(ctx, TIGER, x + 16 * s, y + 46 * s, s * 0.46, t, eye_open=0.0, smile=0.8)
    ctx.pop_group_to_source()
    ctx.paint_with_alpha(a)


def zzz(ctx, x, y, s=1.0, t=0.0, a=1.0):
    ctx.select_font_face('Kalam', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    for k in range(3):
        ph = (t * 0.45 + k / 3) % 1
        ctx.set_font_size((30 + 34 * ph) * s)
        ctx.move_to(x + ph * 70 * s + math.sin(ph * 6) * 10 * s, y - ph * 150 * s)
        ctx.text_path('z')
        setc(ctx, (0.1, 0.1, 0.2, 0.6 * a * math.sin(ph * math.pi)))
        ctx.set_line_width(5 * s)
        ctx.stroke_preserve()
        setc(ctx, (1, 1, 1, a * math.sin(ph * math.pi)))
        ctx.fill()


def sunpatch(ctx, x, y, s=1.0, t=0.0, a=0.4):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(1, 0.3)
    ctx.set_source(rad_grad(0, 0, 20, 330 * s, [(0, (1, 0.93, 0.6, a)), (0.7, (1, 0.9, 0.55, a * 0.5)), (1, (1, 0.9, 0.5, 0))]))
    ellipse(ctx, 0, 0, 330 * s, 330 * s)
    ctx.fill()
    ctx.restore()
    poly(ctx, [(x - 260 * s, y + 30), (x + 260 * s, y + 30), (x + 620 * s, y - 1500), (x + 300 * s, y - 1500)])
    ctx.set_source(lin_grad(0, y - 1300, 0, y, [(0, (1, 0.95, 0.7, 0)), (1, (1, 0.93, 0.65, a * 0.42))]))
    ctx.fill()


def fishp(ctx, x, y, s=1.0, t=0.0):
    fish_head(ctx, x, y, s)


def birds(ctx, x, y, s=1.0, t=0.0):
    for k in range(5):
        bx = x + k * 90 * s + math.sin(t + k) * 12
        by = y + (k % 3) * 46 * s + math.sin(t * 1.3 + k * 2) * 10
        f = math.sin(t * 9 + k) * 14 * s
        ctx.move_to(bx - 24 * s, by - f)
        ctx.curve_to(bx - 10 * s, by - 8 * s, bx - 4 * s, by, bx, by + 4 * s)
        ctx.curve_to(bx + 4 * s, by, bx + 10 * s, by - 8 * s, bx + 24 * s, by - f)
        setc(ctx, (0.2, 0.15, 0.2, 0.75))
        ctx.set_line_width(4 * s)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()


PROPS.update(catp=catp, egg=egg, sweat=sweat, dizzy=dizzy, puff=puff, petals=petals, medal=medal, wellcat=wellcat,
             zzz=zzz, sunpatch=sunpatch, fishp=fishp, birds=birds)

# ================================================================== the wall set
WT = 1300                         # usual height of the wall top
BW, BH = 104, 46
SEG = [(-900, 900, WT, None), (900, 1900, WT - 50, '#dcb072'), (1900, 3100, WT + 26, None),
       (3100, 4300, WT - 44, '#7fb3ad'), (4300, 7200, WT, None)]
TEA_X, PIPE_X, LAMP_X, TEMPLE_X = 110, 1700, 2640, 5760
HOP = 85


def topy(x):
    for a, b, y, _ in SEG:
        if a <= x < b:
            return y
    return WT


def wally(x):
    """Height a running cat is at: wall top, with a hop over each step."""
    for a, b, y, _ in SEG[1:]:
        if abs(x - a) < HOP:
            k = (x - (a - HOP)) / (2 * HOP)
            return lerp(topy(a - 1), y, smooth(k)) - 60 * math.sin(math.pi * k)
    return topy(x)


def _rr(k, n=0):
    return random.Random(k * 7919 + n * 104729 + 13)


def _far(ctx, camx, tod):
    p = 0.2
    c = TOD[tod]['sky']
    col = mx(hexc(c[2])[:3], (0.35, 0.33, 0.5), 0.45 if tod != 'night' else 0.8)
    ctx.save()
    ctx.translate(camx * (1 - p), 0)
    k0 = int((camx * p - 800) // 170)
    for k in range(k0, k0 + 12):
        r = _rr(k)
        x, w, h = k * 170, r.uniform(120, 200), r.uniform(200, 520)
        ctx.rectangle(x, WT + 80 - h, w, h + 100)
        if r.random() < 0.4:
            ctx.rectangle(x + w * 0.2, WT + 80 - h - 46, 54, 46)
        if r.random() < 0.3:
            ctx.rectangle(x + w * 0.7, WT + 80 - h - 110, 5, 110)
        setc(ctx, col, 0.75)
        ctx.fill()
    ctx.restore()


_HOUSE = ['#e8c58c', '#d99a86', '#9cc3bd', '#e3d6b4', '#c7a6c9', '#e9b36a', '#b9cf9c']


def _mid(ctx, camx, tod, t):
    p = 0.55
    lit = tod in ('night', 'dawn')
    ctx.save()
    ctx.translate(camx * (1 - p), 0)
    k0 = int((camx * p - 900) // 340)
    for k in range(k0, k0 + 7):
        r = _rr(k, 1)
        x, w, h = k * 340 + r.uniform(0, 30), r.uniform(280, 335), r.uniform(420, 760)
        y0 = WT + 120 - h
        col = hexc(r.choice(_HOUSE))[:3]
        ctx.rectangle(x, y0, w, h + 200)
        ctx.set_source(lin_grad(0, y0, 0, WT + 100, [(0, mx(col, (1, 1, 1), 0.12)), (1, mx(col, (0.3, 0.2, 0.3), 0.3))]))
        ctx.fill_preserve()
        setc(ctx, LINE, 0.55)
        ctx.set_line_width(3)
        ctx.stroke()
        ctx.rectangle(x - 8, y0 - 16, w + 16, 22)
        fill_stroke(ctx, mx(col, (0.3, 0.2, 0.2), 0.35), 3)
        if r.random() < 0.45:                                  # water tank
            ctx.rectangle(x + w * 0.55, y0 - 86, 90, 70)
            fill_stroke(ctx, '#3a3a44', 3)
        yy = y0 + 60
        while yy < WT - 120:
            for j in range(2):
                wx = x + 46 + j * (w - 170)
                on = lit and r.random() < (0.55 if tod == 'night' else 0.3)
                ctx.rectangle(wx, yy, 78, 104)
                fill_stroke(ctx, '#ffd98a' if on else mx(col, (0.12, 0.14, 0.25), 0.72), 3)
                ctx.move_to(wx + 39, yy)
                ctx.line_to(wx + 39, yy + 104)
                ctx.move_to(wx, yy + 50)
                ctx.line_to(wx + 78, yy + 50)
                setc(ctx, LINE, 0.5)
                ctx.set_line_width(2.5)
                ctx.stroke()
                ctx.rectangle(wx - 8, yy + 104, 94, 10)
                fill_stroke(ctx, mx(col, (1, 1, 1), 0.3), 2)
            yy += 190
    ctx.restore()


def _temple(ctx, x, t, tod):
    b = WT + 60
    ctx.rectangle(x - 230, b - 240, 460, 300)                          # hall
    ctx.set_source(lin_grad(0, b - 240, 0, b, [(0, '#fff6e2'), (1, '#e6d2ac')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(x - 250, b - 262, 500, 30)
    fill_stroke(ctx, '#e8862a', 4)
    for i, (w, h) in enumerate([(360, 120), (290, 120), (220, 110), (150, 100), (90, 80)]):   # shikhara
        y1 = b - 262 - sum(hh for _, hh in [(360, 120), (290, 120), (220, 110), (150, 100), (90, 80)][:i])
        ctx.move_to(x - w / 2, y1)
        ctx.curve_to(x - w / 2 + 6, y1 - h * 0.6, x - w / 2 + 26, y1 - h, x - w / 2 + 34, y1 - h)
        ctx.line_to(x + w / 2 - 34, y1 - h)
        ctx.curve_to(x + w / 2 - 26, y1 - h, x + w / 2 - 6, y1 - h * 0.6, x + w / 2, y1)
        ctx.close_path()
        fill_stroke(ctx, '#fff3dc' if i % 2 == 0 else '#f6dfb4', 4)
        ctx.rectangle(x - w / 2 + 20, y1 - 12, w - 40, 10)
        setc(ctx, '#e8862a')
        ctx.fill()
    top = b - 262 - 530
    ellipse(ctx, x, top - 20, 30, 24)
    fill_stroke(ctx, '#f2bd2c', 4)
    ctx.move_to(x, top - 44)
    ctx.line_to(x, top - 230)
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    f = math.sin(t * 3.2) * 14                                        # saffron flag
    ctx.move_to(x, top - 228)
    ctx.curve_to(x + 50, top - 236 + f, x + 100, top - 196 - f, x + 150, top - 190 + f * 0.6)
    ctx.curve_to(x + 100, top - 176, x + 50, top - 160 + f * 0.4, x, top - 150)
    ctx.close_path()
    fill_stroke(ctx, '#f47a1c', 4)
    ctx.move_to(x - 70, b)                                            # doorway
    ctx.line_to(x - 70, b - 120)
    ctx.curve_to(x - 70, b - 200, x + 70, b - 200, x + 70, b - 120)
    ctx.line_to(x + 70, b)
    ctx.close_path()
    fill_stroke(ctx, '#5a2c22' if tod != 'night' else '#ffcf70', 4)
    sw = math.sin(t * 2.0) * 0.12                                     # bell
    ctx.save()
    ctx.translate(x, b - 182)
    ctx.rotate(sw)
    ctx.move_to(0, 0)
    ctx.line_to(0, 26)
    setc(ctx, LINE)
    ctx.set_line_width(3)
    ctx.stroke()
    ctx.move_to(-24, 70)
    ctx.curve_to(-22, 30, -10, 26, 0, 26)
    ctx.curve_to(10, 26, 22, 30, 24, 70)
    ctx.close_path()
    fill_stroke(ctx, '#e2b23a', 3)
    ellipse(ctx, 0, 76, 7, 7)
    fill_stroke(ctx, '#8a5a08', 2)
    ctx.restore()


def _garland(ctx, x0, x1, y, sag=90):
    for i in range(27):
        u = i / 26
        gx, gy = lerp(x0, x1, u), y + sag * 4 * u * (1 - u)
        ellipse(ctx, gx, gy, 17, 17)
        fill_stroke(ctx, '#ff9a1a' if i % 2 else '#ffc21a', 2.5)


def _pillar(ctx, x, t):
    """The first drainpipe: a house corner rising behind the wall, with a pipe down it."""
    ctx.rectangle(x - 20, WT - 900, 230, 1100)
    ctx.set_source(lin_grad(x - 20, 0, x + 210, 0, [(0, '#c98a70'), (1, '#a8644e')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.rectangle(x + 96, WT - 640, 90, 120)
    fill_stroke(ctx, '#3d4a66', 3)
    ctx.rectangle(x + 30, WT - 900, 34, 1100)
    ctx.set_source(lin_grad(x + 30, 0, x + 64, 0, [(0, '#9aa3a8'), (0.4, '#d5dbde'), (1, '#6c757a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(3.5)
    ctx.stroke()
    for yy in (WT - 720, WT - 420, WT - 130):
        ctx.rectangle(x + 22, yy, 50, 18)
        fill_stroke(ctx, '#5c666b', 3)
    for yy, a in ((WT - 560, 0.35), (WT - 250, 0.3)):                # rust streaks
        ctx.rectangle(x + 40, yy, 10, 90)
        setc(ctx, (0.6, 0.3, 0.1, a))
        ctx.fill()


def _lamp(ctx, x, t, on):
    ctx.rectangle(x - 9, WT - 640, 18, 800)
    fill_stroke(ctx, '#3a3f46', 3)
    ctx.move_to(x, WT - 636)
    ctx.curve_to(x, WT - 720, x + 60, WT - 730, x + 110, WT - 700)
    setc(ctx, '#3a3f46')
    ctx.set_line_width(12)
    ctx.stroke()
    poly(ctx, [(x + 84, WT - 706), (x + 150, WT - 700), (x + 140, WT - 672), (x + 94, WT - 676)])
    fill_stroke(ctx, '#ffe9a0' if on else '#8a8f96', 3)


def _lampglow(ctx, x):
    cx, cy = x + 118, WT - 680
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_ADD)
    poly(ctx, [(cx - 20, cy), (cx + 20, cy), (cx + 520, WT + 700), (cx - 520, WT + 700)])
    ctx.set_source(lin_grad(0, cy, 0, WT + 500, [(0, (1, 0.85, 0.5, 0.5)), (1, (1, 0.8, 0.4, 0.05))]))
    ctx.fill()
    ctx.set_source(rad_grad(cx, cy, 4, 240, [(0, (1, 0.95, 0.7, 0.9)), (1, (1, 0.8, 0.4, 0))]))
    ellipse(ctx, cx, cy, 240, 240)
    ctx.fill()
    ctx.restore()


def _wallface(ctx, camx, z):
    half = 620 / max(z, 0.3) + 220
    for a, b, y, plaster in SEG:
        x0, x1 = max(a, camx - half), min(b, camx + half)
        if x1 <= x0:
            continue
        ctx.save()
        ctx.rectangle(x0, y, x1 - x0, 1400)
        ctx.clip()
        setc(ctx, '#6e3a2a')
        ctx.paint()
        row = 0
        yy = y + 30
        while yy < y + 1100:
            off = BW / 2 if row % 2 else 0
            c0 = int((x0 + off) // BW) - 1
            c1 = int((x1 + off) // BW) + 1
            for c in range(c0, c1 + 1):
                r = _rr(c, row + 3)
                bx = c * BW - off
                ctx.rectangle(bx + 3, yy + 3, BW - 6, BH - 6)
                setc(ctx, mx(hexc('#b25c3c')[:3], hexc(r.choice(['#c9774e', '#9a4a32', '#b9603f', '#a55236']))[:3], r.random()))
                ctx.fill()
            yy += BH
            row += 1
        if plaster:                                           # painted plaster with a worn patch of brick showing
            ctx.push_group()
            setc(ctx, plaster)
            ctx.paint()
            ctx.set_operator(cairo.OPERATOR_CLEAR)
            for k in range(int(a // 460), int(b // 460) + 1):
                r = _rr(k, 9)
                px, py = k * 460 + r.uniform(0, 200), y + r.uniform(140, 420)
                ctx.move_to(px, py)
                for i in range(9):
                    an = i * 0.7
                    ctx.line_to(px + math.cos(an) * r.uniform(50, 120), py + math.sin(an) * r.uniform(40, 90))
                ctx.close_path()
                ctx.fill()
            ctx.set_operator(cairo.OPERATOR_OVER)
            ctx.pop_group_to_source()
            ctx.paint()
        ctx.set_source(lin_grad(0, y, 0, y + 700, [(0, (0, 0, 0, 0)), (1, (0.1, 0.04, 0.1, 0.45))]))
        ctx.paint()
        ctx.restore()
        ctx.rectangle(x0 if x0 > a else a - 8, y - 8, (x1 if x1 < b else b + 8) - (x0 if x0 > a else a - 8), 38)   # coping
        ctx.set_source(lin_grad(0, y - 8, 0, y + 30, [(0, '#ead8ba'), (1, '#a88f72')]))
        ctx.fill_preserve()
        setc(ctx, LINE)
        ctx.set_line_width(4)
        ctx.stroke()
        for c in range(int(x0 // 208), int(x1 // 208) + 1):
            xx = c * 208
            if x0 < xx < x1:
                ctx.move_to(xx, y - 8)
                ctx.line_to(xx, y + 30)
                setc(ctx, LINE, 0.45)
                ctx.set_line_width(2)
                ctx.stroke()


def _pots(ctx, camx, t):
    for k in range(int((camx - 800) // 610), int((camx + 800) // 610) + 1):
        r = _rr(k, 21)
        x = k * 610 + r.uniform(60, 420)
        if any(abs(x - a) < 150 for a, _, _, _ in SEG) or abs(x - PIPE_X) < 260 or abs(x - TEMPLE_X) < 420 or r.random() < 0.3:
            continue
        y = topy(x) - 6
        for i in range(7):
            a = -math.pi / 2 + (i - 3) * 0.34 + math.sin(t * 1.4 + i + k) * 0.04
            ctx.move_to(x, y - 50)
            ctx.curve_to(x + math.cos(a) * 30, y - 50 + math.sin(a) * 40, x + math.cos(a) * 60, y - 50 + math.sin(a) * 70,
                         x + math.cos(a) * 74, y - 50 + math.sin(a) * 104)
            setc(ctx, '#4f8f3c' if i % 2 else '#3c7a34')
            ctx.set_line_width(9)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
        poly(ctx, [(x - 40, y - 56), (x + 40, y - 56), (x + 28, y), (x - 28, y)])
        fill_stroke(ctx, '#c4673a', 3.5)
        ctx.rectangle(x - 46, y - 66, 92, 16)
        fill_stroke(ctx, '#d67a48', 3.5)


def wallset(ctx, t, tod='morning', cam=(540, 960, 1.0), lamp=True, finish=True, tea=True):
    camx, camy, z = cam
    c = TOD[tod]['sky']
    ctx.save()
    ctx.identity_matrix()
    setc(ctx, c[3])
    ctx.paint()
    sky(ctx, t, tod)
    ctx.restore()
    _far(ctx, camx, tod)
    _mid(ctx, camx, tod, t)
    if tea and abs(camx - TEA_X) < 1500:
        tea_stall(ctx, TEA_X, WT + 170, 1.5, t)
    if abs(camx - PIPE_X) < 1500:
        _pillar(ctx, PIPE_X, t)
    if lamp and abs(camx - LAMP_X) < 1600:
        _lamp(ctx, LAMP_X, t, tod in ('night', 'dawn'))
    if abs(camx - TEMPLE_X) < 1800:
        _temple(ctx, TEMPLE_X, t, tod)
        if finish:
            for px in (TEMPLE_X - 560, TEMPLE_X - 250):
                ctx.rectangle(px - 7, WT - 470, 14, 480)
                fill_stroke(ctx, '#b98a4a', 3)
            _garland(ctx, TEMPLE_X - 560, TEMPLE_X - 250, WT - 466)
    _wallface(ctx, camx, z)
    _pots(ctx, camx, t)


# ================================================================== engine hooks (this process only)
_orig_draw_set = _eng.draw_set


def _scene(ctx, ep, s, tl, tg):
    if s.set != 'wall':
        return _orig_draw_set(ctx, ep, s, tl, tg)
    kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
    back, front = kw.pop('props_back', ()), kw.pop('props_front', ())
    tod = kw.pop('tod', ep.tod)
    for k in ('rain', 'dim'):
        kw.pop(k, None)
    wallset(ctx, tg, tod=tod, cam=s.cam.at(tl, s.dur), **kw)
    draw_props(ctx, back, tl, tg, s.dur)
    for a in s.actors:
        a.draw(ctx, tl, tg, s.dur, ep)
    draw_props(ctx, front, tl, tg, s.dur)
    if tod == 'night' and kw.get('lamp', True):
        _lampglow(ctx, LAMP_X)


def _draw_set(ctx, ep, s, tl, tg):
    fx = getattr(s, 'fx', None) or {}
    swim, ghost = V(fx.get('swim', 0), tl, s.dur), V(fx.get('ghost', 0), tl, s.dur)
    roll, heat = V(fx.get('roll', 0), tl, s.dur), V(fx.get('heat', 0), tl, s.dur)
    if abs(roll) > 1e-4:
        m = ctx.get_matrix()
        ctx.identity_matrix()
        ctx.translate(W / 2, H / 2)
        ctx.rotate(roll)
        ctx.translate(-W / 2, -H / 2)
        ctx.transform(m)
    if swim > 0.3 or ghost > 0.02 or heat > 0.3:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        c2 = cairo.Context(surf)
        c2.set_matrix(ctx.get_matrix())
        _scene(c2, ep, s, tl, tg)
        surf.flush()
        arr = np.ndarray((H, W, 4), np.uint8, surf.get_data()).copy()
        yy = np.arange(H)
        off = swim * np.sin(yy / 115.0 + tg * 2.7) + 0.4 * swim * np.sin(yy / 47.0 - tg * 3.9)
        if heat > 0.3:
            band = np.exp(-((yy - 1180) / 420.0) ** 2)
            off = off + heat * band * np.sin(yy / 11.0 + tg * 11)
        idx = np.clip(np.arange(W)[None, :] + off.astype(int)[:, None], 0, W - 1)
        arr = arr[yy[:, None], idx]
        if ghost > 0.02:
            sh = int(26 + 20 * math.sin(tg * 2.1))
            g2 = np.roll(arr, sh, axis=1)
            arr = (arr.astype(np.float32) * (1 - ghost) + g2.astype(np.float32) * ghost).astype(np.uint8)
        buf = bytearray(arr.tobytes())
        s2 = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32, W, H, W * 4)
        ctx.save()
        ctx.identity_matrix()
        ctx.set_source_surface(s2, 0, 0)
        ctx.paint()
        ctx.restore()
    else:
        _scene(ctx, ep, s, tl, tg)


_orig_overlays = _eng.overlays


def _overlays(ctx, ep, s, tl):
    if s.name != 'title':
        return _orig_overlays(ctx, ep, s, tl)
    sub, ep.subtitle = ep.subtitle, ''
    _orig_overlays(ctx, ep, s, tl)
    ep.subtitle = sub
    a = smooth((tl - 0.2) / 0.6) * (1 - smooth((tl - (s.dur - _eng.TITLE_OUT)) / 0.6))
    text_block(ctx, sub, 'Kalam', 50, 600 + 116 * 1.05 * 2 + 10, '#fff6e6', a * smooth((tl - 0.5) / 0.7), outline=8)


_eng.draw_set = _draw_set
_eng.overlays = _overlays

# ================================================================== episode sounds
_orig_sfx = _sc.Mix.sfx_at


def _sfx(self, t, name):
    SR = _sc.SR
    if name == 'runsteps':
        for k in range(26):
            m = int(0.06 * SR)
            tm = np.arange(m) / SR
            self.add(self.sfx, t + k * 0.115, _sc.lp(self.rng.standard_normal(m), 1000) * np.exp(-tm * 60),
                     0.10 if k % 2 else 0.07)
    elif name == 'sizzle':
        m = int(3.2 * SR)
        tm = np.arange(m) / SR
        nz = self.rng.standard_normal(m)
        nz = nz - _sc.lp(nz, 3500)
        cr = (self.rng.random(m) > 0.9995) * 6.0
        self.add(self.sfx, t, (nz * (0.6 + 0.4 * np.sin(tm * 31)) + _sc.lp(cr, 5000) * 8) * np.sin(np.pi * tm / 3.2) ** 0.7, 0.05)
    elif name == 'chirp':
        for k, f0 in enumerate((3200, 3800, 3400, 4100, 3600)):
            m = int(0.11 * SR)
            tm = np.arange(m) / SR
            ph = 2 * np.pi * np.cumsum(f0 * (1 + 0.25 * np.sin(np.pi * tm / 0.11))) / SR
            self.add(self.sfx, t + k * 0.17 + (0.2 if k > 2 else 0), np.sin(ph) * np.sin(np.pi * tm / 0.11) ** 2, 0.035)
    elif name == 'cheer':
        for k in range(5):
            _orig_sfx(self, t + k * 0.28 + self.rng.random() * 0.1, 'meow')
    else:
        _orig_sfx(self, t, name)


_sc.Mix.sfx_at = _sfx

# ================================================================== staging
CS = 1.55                                # cat scale on the wall
CAMY = WT - 330
DRY = dict(puddle_on=False, wet=0.25)


def shot(name, fx=None, **kw):
    s = EP.shot(name, **kw)
    s.fx = fx
    return s


def LT(lid):
    """Start of a line, in seconds from the start of its shot (valid once the episode is built)."""
    for s in EP.shots:
        for i, st in s.line_at:
            if i == lid:
                return st
    return 0.0


def runner(char, xfn, sc=CS, pose='run', **k):
    return cat(char, pose, xfn, lambda tl, d: wally(xfn(tl, d)), sc, **k)


def sitter(char, x, sc=CS, **k):
    return cat(char, 'sit', x, topy(x) + 4, sc, **k)


def follow(xfn, lead=120, z=1.0, dy=0, shake=0.0):
    return FnCam(lambda tl, d: (xfn(tl, d) + lead, CAMY + dy, z), shake=shake)


# 1 title: dawn over the long line of walls; Tiger at the tea stall end, looking all the way down
shot('title', dur=6.4, set='wall', tod='dawn', music='intro',
     cam=move((520, CAMY - 60, 1.0), (700, CAMY, 1.0)),
     props_front=[sitter('tiger', 600, look=(0.8, -0.1), mood='alert', smile=0.3, tail=0.5)])

# 2 the course: the camera flies the whole race, tea stall to temple
_fly = lambda tl, d: lerp(620, TEMPLE_X - 330, smooth((tl - 1.6) / (d - 2.6)))
shot('course', lines=['n1a', 'n1b', 'n1c'], pre=0.1, gap=0.15, post=0.2, set='wall', tod='morning', music='playful',
     cam=FnCam(lambda tl, d: (_fly(tl, d), CAMY, 1.0)),
     props_front=[sitter('tiger', 600, look=(0.8, -0.1), mood='alert', smile=0.3, tail=0.5),
                  PR('birds', 2500, 700, 1.0)],
     sfx=[(1.4, 'whoosh'), (0.2, 'chirp')])

# 3 Tiger meant to win
shot('meant', lines=['n2', 'tf1'], pre=0.3, post=0.5, set='wall', tod='morning',
     cam=move((600, WT - 190, 1.7), (600, WT - 200, 2.0)),
     props_front=[sitter('tiger', 600, look=(0.7, -0.05), mood='alert', brows=0.55, smile=0.1, tail=0.8)])

# 4 dawn
_r1 = lambda tl, d: 1000 + tl * 620
shot('dawn', lines=['n3a'], pre=0.1, post=0.25, set='wall', tod='dawn', music='tension', cam=follow(_r1, shake=0.3),
     props_front=[runner('tiger', _r1)], sfx=[(0.0, 'runsteps')])

# 5 noon: heat shimmer, an egg frying on the coping
_r2 = lambda tl, d: 2150 + tl * 560
shot('noon', lines=['n3b'], pre=0.1, post=0.25, set='wall', tod='noon', cam=follow(_r2, shake=0.3),
     fx=dict(heat=7),
     props_back=[PR('egg', 3560, topy(3560) + 10, 1.0)],
     props_front=[runner('tiger', _r2, eye=0.6), PR('sweat', _r2, lambda tl, d: wally(_r2(tl, d)), 1.0)],
     sfx=[(0.0, 'runsteps'), (0.6, 'sizzle')])

# 6 midnight, by streetlight
_r3 = lambda tl, d: 2080 + tl * 500
shot('midnight', lines=['n3c'], pre=0.1, post=0.3, set='wall', tod='night', cam=follow(_r3, shake=0.25),
     props_front=[runner('tiger', _r3, eye=0.5)], sfx=[(0.0, 'runsteps')])

# 7 past the fish, past sleeping Whisker, a lap at the puddle, and gone
_PX = 440                                                     # where Tiger drinks
_T7 = (0.52, 0.86)                                            # arrive at the puddle, leave it (fractions of the shot)


def _x7(tl, d):
    k = tl / d
    if k < _T7[0]:
        return lerp(-160, _PX, k / _T7[0])
    if k < _T7[1]:
        return _PX
    return lerp(_PX, 1300, (k - _T7[1]) / (1 - _T7[1]))


_k7 = lambda tl, d: tl / d
shot('forgot', lines=['n4', 'sn1', 'tf2'], pre=0.1, post=0.2, tod='dusk', cam=move((560, 1560, 1.45), (600, 1570, 1.5)),
     music='tension',
     actors=[Actor('whisker', 'curl', at=(700, 1560), scale=0.62, eye=lambda tl, d: 0.7 if 0.2 < tl / d < 0.5 else 0.0,
                   head_lift=lambda tl, d: 0.5 * smooth((tl / d - 0.2) / 0.1))],
     props_back=[PR('fishp', 300, 1690, 0.55)],
     props_front=[('catp', _x7, 1790, 0.84, dict(char='tiger', pose='run', show=lambda tl, d: 0 if _T7[0] <= tl / d < _T7[1] else 1)),
                  ('catp', _PX, 1790, 0.84, dict(char='tiger', pose='drink', show=lambda tl, d: 1 if _T7[0] <= tl / d < _T7[1] else 0))],
     puddle_on=True, mud=0.2, wet=0.4,
     sfx=[(0.0, 'runsteps')])

# 8 "Come and lie in the sun." / "No time!"
_x8 = lambda tl, d: lerp(1250, 700, smooth(tl / 1.5)) if tl < LT('t1') + 2.9 else lerp(700, -300, (tl - LT('t1') - 2.9) / 0.9)
shot('sun', lines=['w1', 't1'], pre=0.9, gap=0.3, post=0.9, tod='morning', **DRY, rays=0.5, music='calm',
     cam=move((470, 1590, 1.5), (500, 1590, 1.58)),
     props_back=[PR('sunpatch', 395, 1790, 1.0, a=0.42)],
     actors=[Actor('whisker', 'curl', at=(395, 1786), eye=0.75, head_lift=0.6, look=(0.6, 0.0), smile=0.5)],
     props_front=[('catp', _x8, 1800, 0.84, dict(char='tiger', pose='run', face=-1,
                                                 phase=lambda tl, d: tl * 16))],
     sfx=[(0.0, 'runsteps'), (0.3, 'chirp')])

# 9 race morning: the lane tilts, the walls swim
LINE_UP = [('megh', 330), ('kesar', 520), ('tiger', 720)]
_wob = lambda tl, d: 0.07 * math.sin(tl * 1.5) * smooth(tl / 2.0)


def lineup(tiger_kw, others=True):
    out = [sitter('bruno', 40, sc=1.45, look=(0.6, 0), mood='alert')] if others else []
    if others:
        out += [sitter('megh', 320, look=(0.7, 0), mood='alert', tail=0.6),
                sitter('kesar', 570, look=(0.7, 0), mood='alert', brows=0.4)]
    return out + [sitter('tiger', 820, **tiger_kw)]


_sick = dict(eye=lambda tl, d: 0.55 + 0.2 * math.sin(tl * 2.2), brows=-0.6, smile=-0.3, look=lambda tl, d: (0.3 * math.sin(tl * 1.7), 0.2),
             head_dx=lambda tl, d: 10 * math.sin(tl * 1.5), tilt=lambda tl, d: 0.1 * math.sin(tl * 1.5))
shot('strange', lines=['n5a', 'tf3'], pre=0.2, post=0.2, set='wall', tod='morning', music='sad',
     cam=move((440, CAMY, 0.98), (600, CAMY + 40, 1.15)),
     fx=dict(swim=lambda tl, d: 10 * smooth(tl / 2.5), roll=_wob),
     props_front=lineup(_sick))
shot('swam', lines=['n5b'], pre=0.1, post=0.3, set='wall', tod='morning',
     cam=move((820, WT - 200, 1.9), (820, WT - 210, 2.2)),
     fx=dict(swim=lambda tl, d: 14 + 16 * smooth(tl / 2.0), ghost=lambda tl, d: 0.32 * smooth(tl / 1.2),
             roll=lambda tl, d: 0.11 * math.sin(tl * 1.6)),
     props_front=lineup(_sick) + [PR('dizzy', 820, WT - 330, 1.0)])

# 10 "Go!"
_go = 0.75
_bolt = lambda x0, v: (lambda tl, d: x0 + max(0, tl - _go) ** 1.5 * v)
_xt10 = lambda tl, d: 820 + max(0, tl - _go - 0.25) * 150
shot('go', lines=['b1'], pre=0.3, post=1.3, set='wall', tod='morning', music='tension',
     cam=move((480, CAMY, 0.98), (700, CAMY, 0.98), 0.8, 2.0, shake=0.4),
     props_front=[sitter('bruno', 40, sc=1.45, look=(0.6, 0), mood='alert', paw_raise=lambda tl, d: 0.9 * (1 - smooth((tl - 0.45) / 0.2))),
                  ('catp', _bolt(320, 1500), lambda tl, d: wally(_bolt(320, 1500)(tl, d)), CS, dict(char='megh', pose='run')),
                  ('catp', _bolt(570, 1350), lambda tl, d: wally(_bolt(570, 1350)(tl, d)), CS, dict(char='kesar', pose='run')),
                  ('catp', _xt10, lambda tl, d: wally(_xt10(tl, d)), CS,
                   dict(char='tiger', pose='walk', eye=0.5, rot=lambda tl, d: 0.05 * math.sin(tl * 5)))],
     sfx=[(0.8, 'whoosh'), (0.8, 'runsteps')])

# 11 the first drainpipe
_SITX = PIPE_X - 150
_t11 = 3.0
_x11 = lambda tl, d: lerp(1080, _SITX, min(1, tl / _t11) ** 0.8)
shot('pipe', lines=['n6a'], pre=0.3, post=0.9, set='wall', tod='morning', music='sad',
     cam=FnCam(lambda tl, d: (_x11(tl, d) + 90, CAMY + 20, 1.12)),
     fx=dict(swim=lambda tl, d: 12 * (1 - smooth((tl - _t11) / 1.5)), roll=lambda tl, d: 0.05 * math.sin(tl * 2.2) * (1 - smooth((tl - _t11) / 1.0))),
     props_front=[('catp', _x11, lambda tl, d: wally(_x11(tl, d)), CS,
                   dict(char='tiger', pose='walk', eye=0.45, head_down=0.35, tail_up=0.2,
                        rot=lambda tl, d: 0.07 * math.sin(tl * 4.4), show=lambda tl, d: 1 if tl < _t11 else 0)),
                  cat('tiger', 'sit', _SITX, lambda tl, d: topy(_SITX) + 4 - 26 * max(0, 1 - (tl - _t11) / 0.14) , CS,
                      eye=0.35, brows=-0.7, smile=-0.4, look=(0, 0.6), head_dy=lambda tl, d: 16 * smooth((tl - _t11) / 0.5),
                      tail=-0.3, show=lambda tl, d: 1 if tl >= _t11 else 0),
                  PR('puff', _SITX, topy(_SITX), 1.0, k=lambda tl, d: (tl - _t11 - 0.1) / 0.9),
                  PR('dizzy', _SITX, WT - 400, 1.0, a=lambda tl, d: smooth((tl - _t11 - 0.2) / 0.3))],
     sfx=[(_t11 + 0.12, 'thud'), (_t11 + 0.05, 'slide_down')])

# 12 Megh won
_xm = lambda tl, d: TEMPLE_X - 1150 + tl * 900
_hit = (1150 - 560) / 900
shot('megh', lines=['n6b'], pre=0.5, post=0.9, set='wall', tod='morning', music='playful',
     cam=move((TEMPLE_X - 520, CAMY - 30, 0.95), (TEMPLE_X - 400, CAMY - 30, 0.95)),
     props_front=[('catp', _xm, lambda tl, d: wally(_xm(tl, d)), CS, dict(char='megh', pose='run', show=lambda tl, d: 1 if tl < 1.75 else 0)),
                  sitter('megh', TEMPLE_X - 150, smile=0.9, look=(-0.5, -0.2), tail=0.9, show=lambda tl, d: 1 if tl >= 1.75 else 0),
                  runner('kesar', lambda tl, d: TEMPLE_X - 2000 + tl * 520),
                  PR('petals', TEMPLE_X - 500, WT - 420, 1.0, k=lambda tl, d: tl - _hit)],
     sfx=[(0.1, 'runsteps'), (_hit, 'bell'), (_hit + 0.3, 'cheer')])

# 13 Tiger didn't even see the finish
shot('nofinish', lines=['n6c', 'sn2', 'tf4'], pre=0.5, post=1.0, set='wall', tod='morning', music='sad',
     cam=move((_SITX + 60, CAMY + 10, 1.25), (_SITX + 120, CAMY - 40, 0.92)),
     props_front=[cat('tiger', 'sit', _SITX, topy(_SITX) + 4, CS, eye=0.3, brows=-0.7, smile=-0.4, look=(0, 0.7), head_dy=16, tail=-0.3)])

# ------------------------------------------------------------------ night on the cardboard
TC = (350, 1800)                        # Tiger, curled on the cardboard
WC = (560, 1778)                        # Whisker, sitting at Tiger's head
NIGHT = dict(tod='night', **DRY, glow=1.0)
_shiver = lambda tl, d: TC[0] + 2.5 * math.sin(tl * 46) * (0.5 + 0.5 * math.sin(tl * 2.3))
_lickk = lambda tl, d: 0.5 + 0.5 * math.sin(tl * 2.6)


def tiger_bed(shiver=True, **k):
    kw = dict(eye=0.5, head_lift=0.15, flip=True)
    kw.update(k)
    return cat('tiger', 'curl', _shiver if shiver else TC[0], TC[1], 0.84, **kw)


def whisker_by(lick=False, **k):
    kw = dict(look=(-0.7, 0.6), smile=0.3)
    if lick:
        kw.update(head_dx=lambda tl, d: -44 - 10 * _lickk(tl, d), head_dy=lambda tl, d: 50 + 14 * _lickk(tl, d), tilt=-0.3,
                  eye=0.35, mouth=lambda tl, d: 0.5 * _lickk(tl, d))
    kw.update(k)
    return Actor('whisker', 'sit', at=WC, **kw)


CLOSE = (450, 1520, 1.75)
shot('night', lines=['n7'], pre=0.6, post=0.6, **NIGHT, fade=True, music='sad',
     cam=move((480, 1300, 1.0), CLOSE, 0.0, 5.0),
     actors=[whisker_by(lick=True)], props_front=[tiger_bed()])

shot('trained', lines=['t2', 't2b'], pre=0.3, gap=0.5, post=0.4, **NIGHT, cam=move(CLOSE, (440, 1560, 1.95)),
     actors=[whisker_by(look=(-0.7, 0.6), head_dx=-20, head_dy=14, tilt=-0.12)],
     props_front=[tiger_bed(eye=0.6, head_lift=0.35, look=(-0.5, -0.4), smile=-0.4, brows=-0.5)])

# Tiger turns to the children (site only: the 2:59 Reel copy leaves it out)
shot('aside', lines=['ta1'], pre=0.5, post=1.0, **NIGHT, cam=move((345, 1755, 2.6), (342, 1758, 2.75)),
     props_front=[tiger_bed(shiver=False, eye=0.8, head_lift=0.6, look=(0.0, 0.15), smile=-0.7)])

shot('trained2', lines=['w2a'], pre=0.4, post=0.6, **NIGHT, cam=move((455, 1535, 1.85), (455, 1540, 1.9)),
     actors=[whisker_by(look=(-0.7, 0.6), head_dx=-20, head_dy=14, tilt=-0.12, smile=0.45)],
     props_front=[tiger_bed(eye=0.6, head_lift=0.35, look=(-0.5, -0.4))])

# Whisker's own story: he looks up at the moon while he remembers; Tiger listens
shot('story', lines=['w2s1', 'w2s2', 'w2s3'], pre=0.4, gap=0.9, post=0.9, **NIGHT, cam=move((470, 1500, 1.6), (500, 1440, 1.45)),
     actors=[whisker_by(look=(0.1, -0.8), head_dx=0, head_dy=0, tilt=0.05, smile=0.4)],
     props_front=[tiger_bed(shiver=False, eye=0.8, head_lift=0.55, look=(0.6, -0.6), smile=0.1)])

shot('name', lines=['t3', 'w3a'], pre=0.3, gap=0.6, post=0.4, **NIGHT, cam=move((455, 1535, 1.85), (450, 1512, 1.7)),
     music='wise',
     actors=[whisker_by(look=(-0.7, 0.6), head_dx=-20, head_dy=14, tilt=-0.12)],
     props_front=[tiger_bed(eye=0.55, head_lift=0.3, look=(-0.4, -0.3))])

# 17 the name, or a body that feels well?
MED, WEL = (290, 1322), (615, 1325)
ASK = (450, 1482, 1.55)
def KT(lid, key):
    """When a word is said in a line, from the start of its shot (estimated from its place in the line)."""
    t = EP.L[lid]['text']
    return LT(lid) + EP.L[lid]['dur'] * max(0, t.find(key)) / max(1, len(t))


_aname = lambda tl, d: smooth((tl - KT('w3b', 'The name')) / 0.5)
_abody = lambda tl, d: smooth((tl - KT('w3b', 'a body')) / 0.5)
shot('which', lines=['w3b', 'sn3'], pre=0.2, post=0.5, **NIGHT, cam=move((450, 1512, 1.7), ASK, 0, 2.5),
     actors=[whisker_by(look=(-0.7, 0.5), head_dx=-16, head_dy=10, tilt=-0.1)],
     props_front=[tiger_bed(shiver=False, eye=0.7, head_lift=0.5, look=(-0.3, -0.6)),
                  PR('medal', MED[0], MED[1], 0.8, a=_aname), PR('wellcat', WEL[0], WEL[1], 0.95, a=_abody)])

shot('nothink', lines=['n8'], pre=0.4, post=0.8, **NIGHT, cam=move(ASK, (490, 1490, 1.62)),
     actors=[whisker_by(look=(-0.7, 0.5), head_dx=-16, head_dy=10, tilt=-0.1, smile=0.5)],
     props_front=[tiger_bed(shiver=False, eye=0.85, head_lift=0.6, look=(0.5, -0.7), smile=0.4),
                  PR('medal', MED[0], lambda tl, d: MED[1] + 120 * smooth((tl - 0.8) / 1.5), 0.8, a=lambda tl, d: 1 - smooth((tl - 0.6) / 1.2)),
                  PR('wellcat', WEL[0], WEL[1], lambda tl, d: 0.95 + 0.2 * smooth((tl - 0.8) / 1.5), glow=lambda tl, d: 1 + 0.2 * smooth((tl - 0.8) / 1.5))],
     sfx=[(1.2, 'bell'), (1.0, 'sparkle')])

# 19 the name lasts one year
shot('life', lines=['t4', 'w4a'], pre=0.3, post=0.5, **NIGHT, cam=move((545, 1560, 2.0), (535, 1556, 2.15)),
     actors=[whisker_by(look=(-0.5, 0.3), head_dx=-8, head_dy=4, smile=0.35)],
     props_front=[tiger_bed(shiver=False, eye=0.8, head_lift=0.5, look=(-0.5, -0.5))])

# 20-22 eat, sleep, lie in the sun
shot('eat', lines=['w4b'], pre=0.3, post=0.5, tod='dusk', **DRY, cam=move((500, 1530, 1.75), (510, 1535, 1.85)), fade=True,
     props_back=[PR('fishp', 590, 1792, 0.6)],
     actors=[Actor('tiger', 'eat', at=(480, 1800), face=1, scale=0.84)], sfx=[(0.2, 'chirp')])
shot('sleep', lines=['w4c'], pre=0.3, post=0.5, **NIGHT, cam=move((470, 1515, 1.6), (480, 1525, 1.68)),
     actors=[Actor('whisker', 'curl', at=(610, 1775), scale=0.74)],
     props_front=[tiger_bed(shiver=False, eye=0.0, head_lift=0.0, smile=0.6), PR('zzz', 400, 1660, 1.0)])
shot('lie', lines=['w4d'], pre=0.3, post=1.6, tod='morning', **DRY, rays=0.6, cam=move((470, 1500, 1.52), (480, 1515, 1.6)),
     props_back=[PR('sunpatch', 450, 1795, 1.2, a=0.45)],
     actors=[Actor('whisker', 'curl', at=(610, 1775), scale=0.74, smile=0.6)],
     props_front=[tiger_bed(shiver=False, eye=0.0, head_lift=0.0, smile=0.8)], sfx=[(0.3, 'chirp')])

# 23 it is not lazy
shot('repair', lines=['w4e'], pre=0.3, post=0.8, **NIGHT, fade=True, cam=move((470, 1528, 1.8), (450, 1505, 1.65)),
     actors=[whisker_by(look=(-0.6, 0.5), head_dx=-14, head_dy=8, tilt=-0.08, smile=0.6)],
     props_front=[tiger_bed(shiver=False, eye=lambda tl, d: 0.7 * (1 - smooth((tl - 3.5) / 2.0)), head_lift=lambda tl, d: 0.4 * (1 - smooth((tl - 3.5) / 2.0)),
                            look=(-0.4, -0.4), smile=0.5)])

# 24 a week of rest, grumbling
shot('grumble', lines=['n9a', 'tf5'], pre=0.4, post=0.5, tod='morning', **DRY, rays=0.6, fade=True, music='playful',
     cam=move((470, 1495, 1.5), (480, 1515, 1.6)),
     props_back=[PR('sunpatch', 450, 1795, 1.2, a=0.45), PR('fishp', 800, 1810, 0.5)],
     actors=[Actor('whisker', 'curl', at=(610, 1775), scale=0.74, smile=0.7)],
     props_front=[tiger_bed(shiver=False, eye=lambda tl, d: 0.75 if (tl % 2.4) < 1.6 else 0.0, head_lift=0.3,
                            look=lambda tl, d: (0.6 * math.sin(tl * 1.3), -0.2), smile=-0.5)],
     sfx=[(0.4, 'chirp')])

# 25 the wall, end to end, for joy
_j0 = 520
_xj = lambda tl, d: _j0 + (TEMPLE_X - 200 - _j0) * min(1, tl / (d - 0.05))
shot('joy', lines=['n9b'], pre=0.3, post=0.6, set='wall', tod='morning', music='finale', finish=False,
     cam=FnCam(lambda tl, d: (_xj(tl, d) + 100, CAMY - 20, 0.98)),
     props_back=[PR('birds', lambda tl, d: _xj(tl, d) - 200, 640, 1.0)],
     props_front=[runner('tiger', _xj, smile=0.0)], sfx=[(0.0, 'runsteps'), (3.0, 'runsteps'), (0.2, 'chirp')])

# 26 and arrived feeling better than ever
_AX = TEMPLE_X - 200
# The story ends here (EP.story_end_after = 't5'): after "I feel like me again!" the music swells for a few seconds on
# a happy Tiger, so the story-only ending (Message off) closes smoothly (Kunal 2026-12-19: "it's ending abruptly ...
# give it a nice and smooth end with music supporting it"). The Reel copy keeps a short hold to fit 2:59.
shot('arrive', lines=['n9c', 't5'], pre=0.5, post=0.7 if REEL else 4.2, set='wall', tod='morning', finish=False,
     cam=move((_AX + 40, WT - 230, 1.5), (_AX + 40, WT - 240, 1.75)),
     props_front=[sitter('tiger', _AX, smile=1.0, look=(0.2, -0.5), tail=0.9, eye=lambda tl, d: 1 - 0.75 * smooth((tl - 1.4) / 0.6))],
     sfx=[(0.3, 'tada'), (1.0, 'chirp'), (lambda: LT('t5') + EP.L['t5']['dur'] + 0.2, 'sparkle'),
          (lambda: LT('t5'), 'cue:triumph')])   # the music swells under "I feel like me again!" and carries the end

# 26b the closing message begins (shown only with Message on)
shot('message', lines=['sn4'], pre=0.3, post=0.7, set='wall', tod='morning', finish=False,
     cam=move((_AX + 40, WT - 240, 1.75), (_AX + 40, WT - 245, 1.8)),
     props_front=[sitter('tiger', _AX, smile=1.0, look=(0.2, -0.5), tail=0.9, eye=0.25)])

# 27 nobody was timing
shot('timing', lines=['n10', 'sn5'], pre=0.5, post=1.2, set='wall', tod='morning', finish=False, music='wise',
     cam=move((_AX - 60, CAMY - 60, 1.05), (_AX - 320, CAMY - 160, 0.72)),
     props_back=[PR('birds', _AX - 700, 520, 1.0)],
     props_front=[sitter('tiger', _AX, smile=1.0, look=(-0.4, -0.5), tail=0.9, eye=0.3)],
     sfx=[(1.5, 'chirp')])

# 28 the lesson, then the sources
_END = dict(set='wall', tod='morning', finish=False, cam=fixed(_AX - 120, CAMY - 60, 0.95),
            props_front=[sitter('whisker', _AX - 230, sc=1.3, smile=0.5, look=(0.4, -0.3), eye=0.6),
                         sitter('tiger', _AX, smile=1.0, look=(-0.4, -0.5), tail=0.9, eye=0.3)])
shot('end', dur=10.0, music='finale', **_END)


# ================================================================== series rules: big list, cold open
EP.board(['eat', 'sleep', 'lie'], "What we'll do",
         [('w4b', 'eat', "Eat when you're hungry"),
          ('w4c', 'sleep', "Sleep when you're tired"),
          ('w4d', 'lie in it', 'Lie in the sun')])

_main = list(EP.shots)
EP.shots = []
# cold open 1: the race course, tea stall to temple; Tiger at the start, wanting it badly
shot('cold_race', lines=['co1'], pre=0.4, post=0.3, set='wall', tod='morning', music='playful',
     cam=FnCam(lambda tl, d: (lerp(620, 2400, smooth((tl - 1.2) / (d - 1.6))), CAMY, 1.0)),
     props_front=[sitter('tiger', 600, look=(0.8, -0.1), mood='alert', brows=0.55, smile=0.2, tail=0.8),
                  PR('birds', 2300, 700, 1.0)],
     sfx=[(0.3, 'chirp'), (1.4, 'whoosh')])
# cold open 2: "No time!" Tiger racing along the wall at dawn
_rc = lambda tl, d: 1000 + tl * 600
shot('cold_run', lines=['co2'], pre=0.2, post=0.3, set='wall', tod='dawn', cam=follow(_rc, shake=0.3),
     props_front=[runner('tiger', _rc)], sfx=[(0.0, 'runsteps')])
# cliffhanger: day and night, no food, no sleep ... race day, and the walls begin to swim
shot('cliffhanger', lines=['co3'], pre=0.2, post=1.0, set='wall', tod='morning', music='tension',
     cam=move((700, CAMY, 1.05), (820, WT - 210, 1.9)),
     fx=dict(swim=lambda tl, d: 16 * smooth((tl - d + 2.6) / 1.6), ghost=lambda tl, d: 0.3 * smooth((tl - d + 1.8) / 1.0),
             roll=lambda tl, d: 0.08 * math.sin(tl * 1.6) * smooth((tl - d + 2.6) / 1.6)),
     props_front=lineup(_sick) + [PR('dizzy', 820, WT - 330, 1.0, a=lambda tl, d: smooth((tl - d + 1.6) / 0.4))],
     sfx=[(lambda: LT('co3') + EP.L['co3']['dur'] + 0.1, 'slide_down')])
EP.shot('intro_slot', dur=rules.INTRO_DUR, music='none', set='wall', tod='morning', cam=fixed(700, CAMY, 1.0))
EP.shots += _main
# the 2:59 Reel copy for admin downloads leaves out Tiger's aside and a few in-between beats
# The story ends on Tiger's "I feel like me again!"; what follows is the closing message, which the player shows only
# when the viewer turns "Message" on (Kunal 2026-12-19: "when tiger says 'i feel like me again', the video can end").
EP.story_end_after = 't5'

SITE_ONLY = ('aside', 'noon', 'midnight', 'swam', 'nothink', 'grumble')
SITE_LINES = {'tf1', 'tf3', 'w2s2', 'tf4', 'sn3', 'sn4'}
if REEL:
    EP.shots = [x for x in EP.shots if x.name not in SITE_ONLY]
    for x in EP.shots:
        x.line_ids = [i for i in x.line_ids if i not in SITE_LINES]
