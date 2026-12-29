"""Episode 33: Can Whisker Nap Next to a Tuba? (was: Stillness Sets the World Right) (peace). Remade 2026-12-22 like
season 2: a very tired Tiger, a nap he can't find anywhere, and Whisker, who once bit a tuba. Voices: ElevenLabs.
Everything specific to this episode lives in this file, shared framework code is untouched:
  - sets passed as functions (set=fn): the wedding-season alley with a brass band and a big blue drum the cats lie on,
    a temple garden with a swinging bell, a cinema roof with kites, a riverbank of crows, a park with a whistle seller
  - person() (simple human figure), bandman() (trumpet / tuba / bass drum), flying music notes, sound words
  - Tiger's kinked tail (wraps art._tail for Tiger's palette only)
  - a 'noise' sound layer mixed in by wrapping score.Mix.master: a synthesised brass band on a loop with a level and
    a 'sink' (muffle) envelope per shot, temple bell, crows, kite boys, whistles, sewing machine, horn, pressure
    cooker, snoring. The layer ducks hard under every voice line so dialogue is never drowned.
"""
import math, random
import numpy as np
import cairo
import whisker.engine as _eng
import whisker.art as _art
import whisker.score as _score
from whisker.engine import *
from whisker.remake import *
from whisker import voices as _voices

EP = Episode(
    id='ep33', title='Can Whisker Nap Next to a Tuba?',
    nugget='Oompah, oompah... zzzzz.',
    source='Tao Te Ching, chapters 45 and 16', tod='dusk', rain=False, seed=33, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', '[playfully] Oompah! Oompah! Oompah! There was a tuba in the lane. A very, very big one.'),
    ('co2', 'tiger', '[exhausted] I only want... one... little... nap.'),
    ('co3', 'narrator', '[whispers] And right beside the tuba, somebody was fast asleep. [amazed] But how?'),
    ('n1', 'narrator', '[amused] It was wedding season. And nobody in the lane had slept for a week.'),
    ('n2a', 'narrator', '[playfully] Every evening, the band practised. All the same song. All very loud.'),
    ('n2b', 'narrator', '[playfully] The sewing machine went rattle, rattle.'),
    ('n2c', 'narrator', '[playfully] The scooters went beep.'),
    ('n2d', 'narrator', '[playfully] The pressure cooker went wheee!'),
    ('n2e', 'narrator', '[amused] And Bruno snored.'),
    ('t1', 'tiger', "[whining] I'm so tired, Whisker, I could cry! I'm going to find somewhere quiet."),
    ('w1', 'whisker', '[sleepily] Mm. Come home for dinner.'),
    ('n4a', 'narrator', '[whispers] The temple garden was lovely and quiet. Tiger closed his eyes.'),
    ('n4b', 'narrator', '[playfully] And then the bell began.'),
    ('n5', 'narrator', '[amused] The cinema roof was quiet too. Until the boys came to fly their kites.'),
    ('n6', 'narrator', '[playfully] The river had crows. Hundreds of them. All telling each other off.'),
    ('n7', 'narrator', '[laughing] And the park had a man who was selling whistles.'),
    ('n8', 'narrator', '[softly] So home he came, on four sore paws. [sad] And he had not slept one wink.'),
    ('n9a', 'narrator', '[playfully] Oompah! Oompah! Oompah!'),
    ('n9b', 'narrator', '[softly] And there, on the old blue drum, right beside the tuba, lay Whisker. Eyes closed. Paws tucked in.'),
    ('t2', 'tiger', '[upset] How are you sleeping?'),
    ('w2', 'whisker', '[gently] Oh, Tiger. You look worn out. Hop up here.'),
    ('t4', 'tiger', "[voice breaking] It won't stop! I told it to stop, and it won't!"),
    ('w3', 'whisker', '[softly] I know. I told it, too, my first summer here. [chuckles] And then I bit the tuba.'),
    ('t3', 'tiger', '[giggling] You bit it?'),
    ('w4', 'whisker', '[chuckles] It hurt. My tooth, not the tuba. [softly] So after that, I just let it be loud. And I had my nap.'),
    ('n10', 'narrator', '[softly] So Tiger lay down. But his ears went twitch at every oompah.'),
    ('t5', 'tiger', '[grumpily] Stop. Stop. Stop.'),
    ('n11', 'narrator', '[softly] Then, right beside him, Whisker began to purr. And Tiger was too tired to say stop any more.'),
    ('n12', 'narrator', '[whispers] Oompah, went the tuba. Like rain on a roof. [softly] And purr, went Whisker. In... and out. In... and out.'),
    ('n13', 'narrator', '[whispers] And when the band packed up and went home... nobody on the blue drum noticed.'),
    ('t6', 'tiger', "[sleepily] Is it noisy where you are? [softly] Listen. Under all the noise, there's a little purr. [yawns] It might be yours."),
    ('w5', 'whisker', "[whispers] Sleep well, little one. The world can be loud. And you can be cosy, right in the middle of it."),
])

BEAT = 0.44          # one band beat (two eighth notes), shared by sound and picture
TAU = 2 * math.pi


def LA(i):
    return EP.L[i]['at']


def LD(i):
    return EP.L[i]['dur']


def SH(name):
    return next(s for s in EP.shots if s.name == name)


# ================================================================== Tiger's kinked tail
_orig_tail = _art._tail


def _bez(p0, p1, p2, p3, n=10):
    out = []
    for i in range(n + 1):
        u = i / n
        a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def _ktail(ctx, P, pts, width, s):
    if P is not TIGER:
        return _orig_tail(ctx, P, pts, width, s)
    line = _bez(*pts[:4])
    if len(pts) > 4:
        line += _bez(pts[3], *pts[4:7])[1:]
    seg = [math.hypot(line[i + 1][0] - line[i][0], line[i + 1][1] - line[i][1]) for i in range(len(line) - 1)]
    total = sum(seg)
    cut, acc, keep = total * 0.66, 0.0, [line[0]]
    for i, L_ in enumerate(seg):
        if acc + L_ >= cut:
            u = (cut - acc) / max(L_, 1e-6)
            keep.append((lerp(line[i][0], line[i + 1][0], u), lerp(line[i][1], line[i + 1][1], u)))
            break
        acc += L_
        keep.append(line[i + 1])
    (ax, ay), (bx, by) = keep[-2], keep[-1]
    ang = math.atan2(by - ay, bx - ax) + 1.25          # the kink: the last third turns sharply
    rest = total * 0.30
    keep.append((bx + math.cos(ang) * rest, by + math.sin(ang) * rest))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for col, w, dash in ((P['line'], width + 8 * s, None), (P['body'], width, None), (P['stripe'], width * 0.9, [10 * s, 18 * s])):
        ctx.move_to(*keep[0])
        for p in keep[1:]:
            ctx.line_to(*p)
        setc(ctx, col)
        ctx.set_line_width(w)
        if dash:
            ctx.set_dash(dash)
        ctx.stroke()
        ctx.set_dash([])


_art._tail = _ktail


# ================================================================== small drawing helpers
def vrect(ctx, x, y, w, h, stops):
    ctx.rectangle(x, y, w, h)
    ctx.set_source(lin_grad(0, y, 0, y + h, stops))
    ctx.fill()


def word(ctx, txt, x, y, size, col='#fff1d6', rot=0.0, a=1.0, font='Kalam'):
    if a <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    ctx.set_font_size(size)
    e = ctx.text_extents(txt)
    ctx.move_to(-e.x_advance / 2, size * 0.35)
    ctx.text_path(txt)
    setc(ctx, (0.1, 0.05, 0.04, 0.85 * a))
    ctx.set_line_width(size * 0.17)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke_preserve()
    setc(ctx, col, a)
    ctx.fill()
    ctx.restore()


def note(ctx, x, y, sz, a, col='#ffe9a8', rot=0.0, double=False):
    if a <= 0.02:
        return
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    for c, o, extra in (((0.12, 0.06, 0.05), 0.0, sz * 0.22), (col, 0.0, 0.0)):
        setc(ctx, c, a)
        heads = [(0, 0)] + ([(sz * 1.7, -sz * 0.35)] if double else [])
        for hx, hy in heads:
            ctx.new_sub_path()
            ellipse(ctx, hx, hy, sz * 0.62 + extra, sz * 0.45 + extra)
            ctx.fill()
            ctx.move_to(hx + sz * 0.5, hy)
            ctx.line_to(hx + sz * 0.5, hy - sz * 2.1)
            ctx.set_line_width(sz * 0.2 + extra * 1.6)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
        if double:
            ctx.move_to(sz * 0.5, -sz * 2.1)
            ctx.line_to(sz * 2.2, -sz * 2.45)
            ctx.set_line_width(sz * 0.42 + extra * 1.6)
            ctx.stroke()
        else:
            ctx.move_to(sz * 0.5, -sz * 2.1)
            ctx.curve_to(sz * 1.2, -sz * 1.7, sz * 1.3, -sz * 1.2, sz * 1.0, -sz * 0.8)
            ctx.set_line_width(sz * 0.2 + extra * 1.6)
            ctx.stroke()
    ctx.restore()


def rings(ctx, x, y, t, a=1.0, n=3, r0=60, r1=330, col=(1, 0.95, 0.75), a0=0.0, a1=TAU, speed=1.0):
    for k in range(n):
        ph = (t * speed + k / n) % 1
        setc(ctx, col, a * (1 - ph) * 0.7)
        ctx.set_line_width(8 * (1 - ph) + 2)
        ctx.new_sub_path()
        ctx.arc(x, y, lerp(r0, r1, ph), a0, a1)
        ctx.stroke()


def blob_tree(ctx, x, y, r, seed, c1='#3f7d3a', c2='#6fae4c', trunk=True):
    rnd = random.Random(seed)
    if trunk:
        ctx.rectangle(x - r * 0.09, y - r * 0.9, r * 0.18, r * 0.9)
        setc(ctx, '#5a4030')
        ctx.fill()
    for k in range(9):
        setc(ctx, mix(c1, c2, rnd.random()))
        ctx.new_sub_path()
        ellipse(ctx, x + rnd.uniform(-0.6, 0.6) * r, y - r * 1.1 + rnd.uniform(-0.45, 0.4) * r, rnd.uniform(0.35, 0.6) * r,
                rnd.uniform(0.3, 0.5) * r)
        ctx.fill()


def cat(ctx, ep, tg, char, pose, x, y, s, **kw):
    """Any cat, any pose, at an exact place and scale (s is before the character's own size)."""
    P = CAST[char]['pal']
    s2 = s * CAST[char]['size']
    seed = (sum(map(ord, char)) % 10) * 0.7
    mouth = max(ep.mouth(char, tg), kw.pop('mouth', 0.0))
    eye = kw.pop('eye', 0.0 if pose == 'curl' else 1.0)
    if kw.pop('blink', pose != 'curl'):
        eye *= blink(tg, sum(map(ord, char)) % 7 * 0.37)
    if pose == 'sit':
        cat_sit(ctx, P, x, y, s2, tg + seed, eye_open=eye, mouth=mouth, **kw)
    elif pose == 'curl':
        cat_curl(ctx, P, x, y, s2, tg + seed, eye_open=eye, mouth=mouth, **kw)
    else:
        ph = kw.pop('phase', tg * 7)
        cat_walk(ctx, P, x, y, s2, tg, phase=ph, mouth=mouth, eye_open=eye, **kw)


# ================================================================== people
def person(ctx, x, y, s, t, coat='#c22a2a', pants='#f4efe6', skin='#b9794f', hat='band', hands=((-58, -150), (58, -150)),
           step=0.0, mouth=0.0, puff=0.0, shorts=False, mous=True, face=1, mid=None, hs=1.0, hop=0.0, trim=True,
           hair='#221a18'):
    """Simple figure facing us. (x, y) = ground between the feet; about 345 units tall at s=1.
    hands: where the two hands are (local units). mid: callback drawn between body and arms (instruments)."""
    L_ = (0.17, 0.11, 0.09)
    ctx.save()
    ctx.translate(x, y - hop * s)
    ctx.scale(s * face, s)
    for side in (-1, 1):
        a = math.sin(step + (0 if side < 0 else math.pi)) * 0.3 if step else 0
        ctx.save()
        ctx.translate(side * 18, -135)
        ctx.rotate(a)
        ctx.rectangle(-14, 0, 28, 126)
        fill_stroke(ctx, skin if shorts else pants, 3, L_)
        if shorts:
            ctx.rectangle(-16, -2, 32, 56)
            fill_stroke(ctx, pants, 3, L_)
        ctx.new_sub_path()
        ellipse(ctx, 4, 128, 21, 9)
        fill_stroke(ctx, '#2a2422', 3, L_)
        ctx.restore()
    ctx.move_to(-48, -245)
    ctx.curve_to(-57, -200, -51, -150, -45, -122)
    ctx.line_to(45, -122)
    ctx.curve_to(51, -150, 57, -200, 48, -245)
    ctx.curve_to(20, -258, -20, -258, -48, -245)
    ctx.close_path()
    fill_stroke(ctx, coat, 3.5, L_)
    if trim and hat == 'band':
        for k in range(4):
            for sx in (-11, 11):
                ctx.new_sub_path()
                ellipse(ctx, sx, -226 + k * 25, 4.5, 4.5)
                setc(ctx, '#f6c84a')
                ctx.fill()
        for sx in (-46, 46):
            ctx.new_sub_path()
            ellipse(ctx, sx, -244, 15, 7)
            fill_stroke(ctx, '#f6c84a', 2.5, L_)
        ctx.rectangle(-46, -142, 92, 11)
        fill_stroke(ctx, '#f4efe6', 2.5, L_)
    # head
    ctx.save()
    ctx.translate(0, -252)
    ctx.scale(hs, hs)
    ctx.rectangle(-9, -8, 18, 14)
    setc(ctx, mix(skin, '#40201a', 0.25))
    ctx.fill()
    ctx.new_sub_path()
    ellipse(ctx, 0, -32, 27, 31)
    fill_stroke(ctx, skin, 3, L_)
    for sx in (-1, 1):
        if puff > 0.02:
            ctx.new_sub_path()
            ellipse(ctx, sx * 20, -22, 7 + 5 * puff, 7 + 5 * puff)
            fill_stroke(ctx, mix(skin, '#e0503a', 0.35), 2, L_)
        ctx.new_sub_path()
        ellipse(ctx, sx * 10, -37, 3.2, 3.6)
        setc(ctx, '#1c1412')
        ctx.fill()
    if mous:
        ctx.move_to(-13, -20)
        ctx.curve_to(-6, -26, 6, -26, 13, -20)
        setc(ctx, hair)
        ctx.set_line_width(5)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    ctx.new_sub_path()
    ellipse(ctx, 0, -13, 5 + 3 * mouth, 1.5 + 7 * mouth)
    setc(ctx, '#3a1410')
    ctx.fill()
    if hat == 'band':
        ctx.rectangle(-27, -84, 54, 28)
        fill_stroke(ctx, coat, 3, L_)
        ctx.rectangle(-27, -66, 54, 8)
        setc(ctx, '#f6c84a')
        ctx.fill()
        ctx.new_sub_path()
        ellipse(ctx, 0, -56, 31, 6)
        fill_stroke(ctx, '#2a2422', 2.5, L_)
        ctx.new_sub_path()
        ellipse(ctx, 0, -100, 7, 19)
        fill_stroke(ctx, '#fffaf0', 2.5, L_)
    elif hat == 'topi':
        poly(ctx, [(-28, -52), (-22, -74), (24, -76), (28, -52)])
        fill_stroke(ctx, '#fbf6ea', 3, L_)
    else:
        ctx.new_sub_path()
        ctx.arc(0, -36, 28, math.pi * 1.02, math.pi * 1.98)
        ctx.close_path()
        fill_stroke(ctx, hair, 3, L_)
    ctx.restore()
    if mid:
        mid(ctx)
    for side, (hx, hy) in zip((-1, 1), hands):
        sx, sy = side * 46, -236
        mx, my = (sx + hx) / 2 + side * 16, (sy + hy) / 2 + 20
        for col, w in ((L_, 23), (coat, 17)):
            ctx.move_to(sx, sy)
            ctx.curve_to(mx, my, mx, my, hx, hy)
            setc(ctx, col)
            ctx.set_line_width(w)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
        ctx.new_sub_path()
        ellipse(ctx, hx, hy, 10, 10)
        fill_stroke(ctx, skin, 2.5, L_)
    ctx.restore()


GOLD, GOLD_D, GOLD_L = '#e9b53c', '#8a6418', '#ffe08a'


def _trumpet(ctx, ang):
    ctx.save()
    ctx.translate(0, -266)
    ctx.rotate(ang)
    for col, w in ((GOLD_D, 15), (GOLD, 10)):
        ctx.move_to(0, 0)
        ctx.line_to(-100, 0)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    poly(ctx, [(-92, -7), (-132, -30), (-132, 30), (-92, 7)])
    fill_stroke(ctx, GOLD, 3, GOLD_D)
    ctx.new_sub_path()
    ellipse(ctx, -132, 0, 7, 30)
    fill_stroke(ctx, GOLD_L, 3, GOLD_D)
    for k in range(3):
        ctx.rectangle(-58 + k * 12, -20, 8, 20)
        fill_stroke(ctx, GOLD_L, 2, GOLD_D)
    ctx.restore()


def _tuba(ctx, play, t):
    for col, w in ((GOLD_D, 24), (GOLD, 17)):
        ctx.new_sub_path()
        ellipse(ctx, 6, -186, 60, 76)
        setc(ctx, col)
        ctx.set_line_width(w)
        ctx.stroke()
        ctx.move_to(34, -250)
        ctx.curve_to(20, -262, 12, -266, 4, -266)
        ctx.set_line_width(w * 0.45)
        ctx.stroke()
    wob = math.sin(t / BEAT * math.pi) * 3 * play
    poly(ctx, [(34, -246), (-6 + wob, -380), (122 + wob, -380), (66, -246)])
    fill_stroke(ctx, GOLD, 3.5, GOLD_D)
    ctx.new_sub_path()
    ellipse(ctx, 58 + wob, -380, 66, 24)
    fill_stroke(ctx, GOLD_L, 3.5, GOLD_D)
    ctx.new_sub_path()
    ellipse(ctx, 58 + wob, -378, 44, 14)
    setc(ctx, '#5a3c10')
    ctx.fill()


def _bass(ctx, hit):
    ctx.move_to(-40, -246)
    ctx.line_to(-60, -200)
    ctx.move_to(40, -246)
    ctx.line_to(60, -200)
    setc(ctx, '#f4efe6')
    ctx.set_line_width(8)
    ctx.stroke()
    ctx.new_sub_path()
    ellipse(ctx, 0, -148, 100 + hit * 3, 100 + hit * 3)
    fill_stroke(ctx, '#b8262a', 4, (0.17, 0.11, 0.09))
    ctx.new_sub_path()
    ellipse(ctx, 0, -148, 86, 86)
    ctx.set_source(rad_grad(-20, -170, 10, 110, [(0, '#fffaf0'), (1, '#e6d8c0')]))
    ctx.fill_preserve()
    setc(ctx, GOLD_D)
    ctx.set_line_width(3)
    ctx.stroke()
    for k in range(10):
        a = k / 10 * TAU
        ctx.new_sub_path()
        ellipse(ctx, math.cos(a) * 93, -148 + math.sin(a) * 93, 4.5, 4.5)
        setc(ctx, '#f6c84a')
        ctx.fill()
    ctx.select_font_face('Yatra One', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    for txt, yy, sz in (('LUCKY', -158, 36), ('BAND', -120, 36)):
        ctx.set_font_size(sz)
        e = ctx.text_extents(txt)
        ctx.move_to(-e.x_advance / 2, yy)
        setc(ctx, '#b8262a')
        ctx.show_text(txt)
    # mallet
    hx, hy = 122, -196
    mx, my = lerp(168, 66, hit), lerp(-262, -176, hit)
    ctx.move_to(hx, hy)
    ctx.line_to(mx, my)
    setc(ctx, '#6a4a2a')
    ctx.set_line_width(7)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()
    ctx.new_sub_path()
    ellipse(ctx, mx, my, 15, 15)
    fill_stroke(ctx, '#fbf6ea', 3, (0.17, 0.11, 0.09))


def bandman(ctx, x, y, s, t, inst, play=1.0, walk=False, face=1):
    b = t / BEAT
    hop = abs(math.sin(b * math.pi)) * 6 * play
    step = b * math.pi if (play > 0.05 or walk) else 0.0
    blow = play * (0.55 + 0.45 * math.sin(b * TAU))
    if inst == 'trumpet':
        ang = (0.12 + 0.2 * math.sin(b * math.pi * 0.5 + x)) * play - (1 - play) * 0.9
        if play > 0.05:
            person(ctx, x, y, s, t, hands=((-52, -262), (-30, -258)), step=step, puff=blow, hop=hop, face=face,
                   mid=lambda c: _trumpet(c, ang))
        else:   # carried at the side
            person(ctx, x, y, s, t, hands=((-58, -150), (58, -150)), step=step, hop=hop, face=face,
                   mid=lambda c: (c.save(), c.translate(60, 110), _trumpet(c, 1.3), c.restore()))
    elif inst == 'tuba':
        person(ctx, x, y, s, t, hands=((-56, -176), (62, -206)), step=step, puff=blow, hop=hop, face=face,
               coat='#b8262a', mid=lambda c: _tuba(c, play, t))
    else:
        hit = max(0.0, math.cos(b * TAU)) ** 5 * play
        person(ctx, x, y, s, t, hands=((-98, -150), (122, -196)), step=step, hop=hop, face=face, mouth=0.3 * play,
               mid=lambda c: _bass(c, hit))


BAND = [('trumpet', 765, 1445, 1.62), ('tuba', 470, 1470, 1.75), ('trumpet', 620, 1500, 1.75), ('bass', 915, 1515, 1.75)]


def band_xy(i, far=0.0):
    inst, x, y, s = BAND[i]
    k = smooth(far)
    return inst, lerp(x, 540 + (x - 690) * 0.22, k), lerp(y, 1075, k), lerp(s, 0.5, k)


def draw_band(ctx, tg, play=1.0, far=0.0):
    for i in range(len(BAND)):
        inst, x, y, s = band_xy(i, far)
        bandman(ctx, x, y, s, tg, inst, play, walk=far > 0.001)


def band_notes(ctx, tg, loud, far=0.0):
    if loud <= 0.02:
        return
    rnd = random.Random(7)
    for i in range(len(BAND)):
        inst, x, y, s = band_xy(i, far)
        sx, sy = {'trumpet': (x - 130 * s, y - 262 * s), 'tuba': (x + 58 * s, y - 390 * s), 'bass': (x - 60 * s, y - 250 * s)}[inst]
        for k in range(4):
            ph = (tg * 0.55 + k / 4 + rnd.random()) % 1
            dx = (rnd.uniform(-150, 60) if inst != 'tuba' else rnd.uniform(-90, 90)) * ph
            nx = sx + dx + math.sin(tg * 3 + k * 2 + i) * 14
            ny = sy - 250 * ph * (0.7 + 0.3 * rnd.random())
            note(ctx, nx, ny, (11 + 7 * rnd.random()) * (0.6 + 0.6 * loud), math.sin(ph * math.pi) * min(loud * 1.2, 1),
                 col=['#ffe9a8', '#ffd0a0', '#fff6dc'][k % 3], rot=math.sin(tg * 2 + k) * 0.25, double=(k + i) % 3 == 0)


# ================================================================== the wedding-season alley
DRUMX, DRUMY, DRUMS = 250, 1840, 1.6
LID = DRUMY - 210 * DRUMS            # 1504: top of the big blue drum
WPOS, TPOS, CS = (212, LID + 12), (366, LID + 14), 0.62
TGROUND = (600, 1800)
CLOSE = (275, 1420, 2.9)


def garlands(ctx, t, lights=0.0):
    for x0, y0, x1, y1, sag, kind in ((-30, 600, 1110, 588, 70, 'flag'), (-30, 648, 1110, 700, 95, 'mari'),
                                      (-30, 770, 1110, 724, 120, 'bulb')):
        n = 44
        pts = []
        for i in range(n + 1):
            u = i / n
            pts.append((lerp(x0, x1, u), lerp(y0, y1, u) + sag * 4 * u * (1 - u) + math.sin(t * 1.3 + u * 9 + sag) * 3))
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        setc(ctx, (0.2, 0.15, 0.12, 0.8))
        ctx.set_line_width(2.5)
        ctx.stroke()
        for i, (x, y) in enumerate(pts):
            if kind == 'mari':
                ctx.new_sub_path()
                ellipse(ctx, x, y + 6, 13, 13)
                fill_stroke(ctx, '#f59a1c' if i % 2 else '#ffd23a', 2, (0.45, 0.22, 0.05))
                if i % 6 == 3:
                    for j in range(1, 5):
                        ctx.new_sub_path()
                        ellipse(ctx, x + math.sin(t * 1.5 + i) * j * 1.2, y + 6 + j * 21, 10, 10)
                        fill_stroke(ctx, '#ffd23a' if (i + j) % 2 else '#f59a1c', 2, (0.45, 0.22, 0.05))
            elif kind == 'bulb':
                col = ['#ff5a4a', '#ffd23a', '#5ad06a', '#5aa8ff', '#ff7ad0'][i % 5]
                if lights > 0.02:
                    tw = 0.7 + 0.3 * math.sin(t * 5 + i * 1.7)
                    ctx.set_source(rad_grad(x, y + 8, 2, 44, [(0, hexc(col, 0.65 * lights * tw)), (1, hexc(col, 0))]))
                    ctx.new_sub_path()
                    ellipse(ctx, x, y + 8, 44, 44)
                    ctx.fill()
                ctx.new_sub_path()
                ellipse(ctx, x, y + 8, 7, 9)
                fill_stroke(ctx, mix(col, '#ffffff', 0.5 * lights), 1.5, (0.2, 0.15, 0.12))
            elif i % 2 == 0:
                poly(ctx, [(x - 11, y), (x + 11, y), (x, y + 30)])
                fill_stroke(ctx, ['#e8483a', '#f6c84a', '#3a9ad0', '#58b05a'][(i // 2) % 4], 1.5, (0.2, 0.15, 0.12))


def big_drum(ctx):
    drum(ctx, DRUMX, DRUMY, DRUMS)


def night_noises(ctx, ep, tg):
    """The midnight montage: each noise switches on when its line starts and stays on."""
    def on(i):
        return smooth((tg - LA(i)) / 0.3)
    # tailor's lit window, right wall
    a = on('n2b')
    if a > 0:
        wall_quad(ctx, 1, 0.20, 0.36, 0.33, 0.47)
        setc(ctx, (1, 0.86, 0.45, 0.9 * a))
        ctx.fill()
        x, y = wall_pt(1, 0.28, 0.40)
        ctx.set_source(rad_grad(x, y, 10, 260, [(0, (1, 0.85, 0.5, 0.35 * a)), (1, (1, 0.8, 0.4, 0))]))
        ctx.paint()
        j = math.sin(tg * 110) * 4
        word(ctx, 'TRRRRRRR', x - 150 + j, y - 110, 62, '#ffe08a', -0.12, a)
        word(ctx, 'trrrrr', x - 190 - j, y + 120, 44, '#ffd0a0', 0.08, a * 0.9)
    a = on('n2c')
    if a > 0:
        u = ((tg - LA('n2c')) / 3.2) % 1
        sx, sy = lerp(410, 670, u), 1052
        ctx.set_source(rad_grad(sx + 20, sy - 20, 2, 130, [(0, (1, 0.97, 0.8, 0.9 * a)), (1, (1, 0.9, 0.6, 0))]))
        ctx.paint()
        setc(ctx, '#1a1a22', a)
        for wx in (-18, 18):
            ctx.new_sub_path()
            ellipse(ctx, sx + wx, sy, 8, 8)
            ctx.fill()
        poly(ctx, [(sx - 22, sy - 6), (sx + 14, sy - 6), (sx + 20, sy - 34), (sx + 10, sy - 34), (sx + 4, sy - 16), (sx - 22, sy - 18)])
        ctx.fill()
        ctx.new_sub_path()
        ellipse(ctx, sx - 6, sy - 34, 9, 14)
        ctx.fill()
        pulse = 1 + 0.12 * math.sin(tg * 14)
        word(ctx, 'BEEP! BEEP!', 560, 930, 70 * pulse, '#fff1a0', 0.05, a)
    a = on('n2d')
    if a > 0:
        wall_quad(ctx, -1, 0.22, 0.38, 0.30, 0.43)
        setc(ctx, (1, 0.8, 0.5, 0.85 * a))
        ctx.fill()
        x, y = wall_pt(-1, 0.30, 0.44)
        rnd = random.Random(5)
        for k in range(9):
            ph = (tg * 0.7 + k / 9) % 1
            setc(ctx, (1, 1, 1, 0.5 * a * (1 - ph)))
            ctx.new_sub_path()
            ellipse(ctx, x + 40 * ph + rnd.uniform(-20, 20), y - 190 * ph, 22 + 40 * ph, 18 + 30 * ph)
            ctx.fill()
        word(ctx, 'PSSSSHHH!', x + 190, y - 150, 66 + 5 * math.sin(tg * 20), '#ffffff', -0.1, a)
    a = on('n2e')
    if a > 0:
        for k in range(3):
            ph = (tg * 0.4 + k / 3) % 1
            word(ctx, 'Z', 905 + 60 * ph + math.sin(ph * 9) * 12, 1560 - 190 * ph, 40 + 46 * ph, '#d9e4ff', 0.2,
                 a * math.sin(ph * math.pi))


def alley_scene(ctx, ep, tl, tg, d, tod='dusk', band=1.0, play=1.0, loud=1.0, far=0.0, lights=0.2, ground=(), top=(),
                extra=(), words=1.0, fly=0.0, hush=0.0, montage=False, rays=0.2, dim=None):
    alley(ctx, tg, tod=tod, rain=False, puddle_on=False, mud=0.3)
    garlands(ctx, tg, lights)
    if montage:
        night_noises(ctx, ep, tg)
    if band > 0.5:
        draw_band(ctx, tg, play, far)
    for c in ground:
        cat(ctx, ep, tg, c[0], c[1], V(c[2], tl, d), V(c[3], tl, d), V(c[4], tl, d),
            **{k: V(v, tl, d) for k, v in (c[5] if len(c) > 5 else {}).items()})
    big_drum(ctx)
    for c in top:
        cat(ctx, ep, tg, c[0], c[1], V(c[2], tl, d), V(c[3], tl, d), V(c[4], tl, d),
            **{k: V(v, tl, d) for k, v in (c[5] if len(c) > 5 else {}).items()})
    for fn in extra:
        fn(ctx, ep, tl, tg, d)
    if band > 0.5:
        band_notes(ctx, tg, loud * play, far)
        if words * loud * play > 0.05 and far < 0.01:
            b = tg / BEAT
            p = max(0.0, math.cos(b * TAU)) ** 3
            a = min(1, loud * words)
            word(ctx, 'DHOOM!', 905, 1650 - 14 * p, 54 + 26 * p, '#ffd0a0', 0.1, a * (0.35 + 0.65 * p))
            p2 = max(0.0, math.cos(b * TAU + math.pi)) ** 3
            word(ctx, 'POM!', 300, 915 - 12 * p2, 56 + 26 * p2, '#ffe08a', -0.12, a * (0.35 + 0.65 * p2))
            word(ctx, 'TA-RAA!', 800 + math.sin(tg * 9) * 5, 868, 50 + 8 * math.sin(tg * 6), '#fff6dc', -0.05, a * 0.9)
    if fly > 0.02:      # notes streaming across the cats in close-up
        rnd = random.Random(21)
        for k in range(11):
            ph = (tg * (0.32 + 0.12 * rnd.random()) + rnd.random()) % 1
            nx = lerp(520, 60, ph)
            ny = 1150 + rnd.uniform(0, 250) + math.sin(tg * 4 + k) * 16
            note(ctx, nx, ny, 7 + 5 * rnd.random(), fly * math.sin(ph * math.pi) ** 0.6, rot=math.sin(tg * 3 + k) * 0.3,
                 col=['#ffe9a8', '#ffd0a0', '#fff6dc'][k % 3], double=k % 3 == 0)
    if rays and TOD[tod]['rays']:
        light_rays(ctx, tg, rays * TOD[tod]['rays'])
    if hush > 0.01:     # the world falls away; a warm stillness around the two cats
        cx, cy = 290, 1430
        ctx.set_source(rad_grad(cx, cy, 230, 900, [(0, (0.06, 0.05, 0.14, 0)), (1, (0.06, 0.05, 0.14, 0.62 * hush))]))
        ctx.paint()
        ctx.set_source(rad_grad(cx, cy, 20, 330, [(0, (1, 0.88, 0.6, 0.22 * hush)), (1, (1, 0.85, 0.55, 0))]))
        ctx.paint()


# ================================================================== the four "quiet" places
def temple_scene(ctx, ep, tl, tg, d, **kw):
    vrect(ctx, -100, -100, 1300, 1300, [(0, '#7fbde8'), (0.7, '#dcefe6'), (1, '#fdf0d0')])
    ctx.set_source(rad_grad(820, 560, 10, 520, [(0, (1, 0.98, 0.85, 0.8)), (1, (1, 0.95, 0.8, 0))]))
    ctx.paint()
    for k in range(9):
        blob_tree(ctx, -40 + k * 150, 1130, 150 + (k % 3) * 30, 40 + k, '#4a8a4a', '#7ab860')
    vrect(ctx, -100, 1100, 1300, 900, [(0, '#9cc862'), (1, '#4f8a3a')])
    poly(ctx, [(640, 1110), (960, 1110), (1180, 1920), (380, 1920)])
    setc(ctx, '#e6d3ae')
    ctx.fill()
    # temple
    ctx.move_to(650, 770)
    ctx.curve_to(690, 620, 760, 500, 800, 430)
    ctx.curve_to(840, 500, 910, 620, 950, 770)
    ctx.close_path()
    fill_stroke(ctx, '#fbf3e4', 4)
    for k in range(5):
        yy = 730 - k * 58
        w = 138 - k * 27
        ctx.move_to(800 - w, yy)
        ctx.line_to(800 + w, yy)
        setc(ctx, '#d9c6a4')
        ctx.set_line_width(5)
        ctx.stroke()
    ctx.new_sub_path()
    ellipse(ctx, 800, 420, 18, 22)
    fill_stroke(ctx, '#f6c84a', 3)
    ctx.move_to(800, 400)
    ctx.line_to(800, 300)
    setc(ctx, '#6a4a2a')
    ctx.set_line_width(5)
    ctx.stroke()
    fw = math.sin(tg * 4) * 10
    poly(ctx, [(800, 304), (880, 322 + fw), (800, 352)])
    fill_stroke(ctx, '#f58a1c', 3)
    ctx.rectangle(610, 770, 380, 280)
    fill_stroke(ctx, '#fbf3e4', 4)
    ctx.move_to(745, 1050)
    ctx.line_to(745, 900)
    ctx.curve_to(745, 830, 855, 830, 855, 900)
    ctx.line_to(855, 1050)
    ctx.close_path()
    fill_stroke(ctx, '#5a3020', 4)
    ctx.set_source(rad_grad(800, 1000, 4, 70, [(0, (1, 0.8, 0.4, 0.9)), (1, (1, 0.7, 0.3, 0))]))
    ctx.paint()
    ctx.rectangle(560, 1050, 480, 64)
    fill_stroke(ctx, '#eadcc0', 4)
    # bell gate
    ring0 = LA('n4b') + LD('n4b') - 0.25
    ringing = tg >= ring0
    ang = 0.5 * math.sin(math.pi * (tg - ring0) / 1.15) if ringing else 0.02 * math.sin(tg)
    for px in (150, 470):
        ctx.rectangle(px - 28, 640, 56, 700)
        fill_stroke(ctx, '#f1e2c4', 4)
        ctx.rectangle(px - 40, 1320, 80, 40)
        fill_stroke(ctx, '#d9c6a4', 4)
    ctx.rectangle(100, 590, 420, 58)
    fill_stroke(ctx, '#e8b84a', 4)
    ctx.save()
    ctx.translate(310, 648)
    ctx.rotate(ang)
    ctx.move_to(0, 0)
    ctx.line_to(0, 70)
    setc(ctx, '#5a4030')
    ctx.set_line_width(8)
    ctx.stroke()
    ctx.move_to(-22, 70)
    ctx.curve_to(-30, 150, -70, 190, -96, 250)
    ctx.line_to(96, 250)
    ctx.curve_to(70, 190, 30, 150, 22, 70)
    ctx.close_path()
    ctx.set_source(lin_grad(-96, 0, 96, 0, [(0, '#b8862a'), (0.4, '#ffe08a'), (1, '#a8741c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4.5)
    ctx.stroke()
    ctx.new_sub_path()
    ellipse(ctx, 0, 250, 96, 14)
    fill_stroke(ctx, '#8a6418', 4)
    ctx.new_sub_path()
    ellipse(ctx, -ang * 110, 272, 17, 17)
    fill_stroke(ctx, '#6a4a14', 3.5)
    ctx.restore()
    if ringing:
        k = int((tg - ring0) / 1.15)
        ph = (tg - ring0) / 1.15 - k
        rings(ctx, 310, 880, (tg - ring0) / 1.15, 0.9, n=3, r0=120, r1=620)
        word(ctx, 'DONG!', 330 + (k % 2) * 60, 1120, 120 + 40 * (1 - ph), '#ffe08a', -0.1 + 0.2 * (k % 2), 1 - ph * 0.7,
             font='Yatra One')
    for k in range(7):
        bx = 60 + k * 170
        blob_tree(ctx, bx, 1900 + (k % 2) * 30, 120, 90 + k, '#3f7d3a', '#5fa048', trunk=False)
        rnd = random.Random(k)
        for _ in range(9):
            ctx.new_sub_path()
            ellipse(ctx, bx + rnd.uniform(-70, 70), 1780 + rnd.uniform(-60, 40) + (k % 2) * 30, 11, 11)
            fill_stroke(ctx, '#f59a1c' if rnd.random() < 0.6 else '#ffd23a', 2, (0.45, 0.22, 0.05))
    # stone bench and Tiger
    ctx.rectangle(560, 1500, 400, 44)
    fill_stroke(ctx, '#cfc6b8', 4)
    for px in (600, 890):
        ctx.rectangle(px, 1544, 32, 90)
        fill_stroke(ctx, '#b3aa9c', 4)
    if not ringing:
        cat(ctx, ep, tg, 'tiger', 'curl', 770, 1502, 0.95, smile=0.6)
    else:
        jolt = math.exp(-(tg - ring0) * 3) * 40
        ph = ((tg - ring0) / 1.15) % 1
        cat(ctx, ep, tg, 'tiger', 'sit', 770 + math.sin(tg * 60) * 3 * (1 - ph), 1502 - jolt, 0.95, mood='alert', fur_spiky=1.0,
            brows=-0.8, look=(-0.8, -0.3), eye=1.25, blink=False, mouth=0.5 * (1 - ph))


def roof_scene(ctx, ep, tl, tg, d, **kw):
    vrect(ctx, -100, -100, 1300, 1400, [(0, '#4f9ad8'), (0.75, '#bfe0f2'), (1, '#f3ead0')])
    rnd = random.Random(12)
    for k in range(5):
        cx = (rnd.uniform(0, 1200) + tg * 6) % 1300 - 100
        cy = rnd.uniform(560, 900)
        for j in range(4):
            setc(ctx, (1, 1, 1, 0.55))
            ctx.new_sub_path()
            ellipse(ctx, cx + j * 46, cy + rnd.uniform(-10, 10), 60, 22)
            ctx.fill()
    for k in range(11):   # far rooftops
        bx = -60 + k * 110
        bh = rnd.uniform(60, 190)
        ctx.rectangle(bx, 1180 - bh, 104, bh + 20)
        setc(ctx, mix('#c9a58a', '#9fb0c0', rnd.random()))
        ctx.fill()
        if k % 3 == 0:
            ctx.rectangle(bx + 30, 1180 - bh - 34, 40, 34)
            setc(ctx, '#3a3a40')
            ctx.fill()
    # cinema hoarding
    for px in (110, 470):
        ctx.rectangle(px, 1000, 18, 190)
        setc(ctx, '#4a3a30')
        ctx.fill()
    ctx.rectangle(50, 610, 490, 400)
    fill_stroke(ctx, '#b8262a', 5)
    ctx.rectangle(74, 634, 442, 352)
    fill_stroke(ctx, '#f6c84a', 3)
    ctx.rectangle(92, 652, 406, 316)
    fill_stroke(ctx, '#2a2a5a', 3)
    for k in range(16):
        on = (int(tg * 4) + k) % 2
        for xx, yy in ((62 + k * 31, 622), (62 + k * 31, 998)):
            ctx.new_sub_path()
            ellipse(ctx, xx, yy, 7, 7)
            setc(ctx, '#fff6c0' if on else '#c9963a')
            ctx.fill()
    word(ctx, 'ROXY', 295, 745, 110, '#ffd23a', 0, 1, font='Yatra One')
    word(ctx, 'TALKIES', 295, 880, 84, '#fff1d6', 0, 1, font='Yatra One')
    # water tank
    ctx.rectangle(830, 1060, 14, 110)
    ctx.rectangle(966, 1060, 14, 110)
    setc(ctx, '#4a3a30')
    ctx.fill()
    ctx.rectangle(806, 880, 200, 190)
    fill_stroke(ctx, '#2c2c34', 4)
    ctx.new_sub_path()
    ellipse(ctx, 906, 880, 100, 22)
    fill_stroke(ctx, '#44444e', 4)
    # parapet and floor
    ctx.rectangle(-100, 1160, 1300, 120)
    fill_stroke(ctx, '#d9b08c', 4)
    ctx.rectangle(-100, 1146, 1300, 26)
    fill_stroke(ctx, '#ecc8a4', 4)
    vrect(ctx, -100, 1280, 1300, 800, [(0, '#c98f6a'), (1, '#8a5a44')])
    for k in range(7):
        ctx.move_to(-100, 1280 + k * k * 14 + k * 30)
        ctx.line_to(1200, 1280 + k * k * 14 + k * 30)
        setc(ctx, (0.3, 0.18, 0.12, 0.25))
        ctx.set_line_width(3)
        ctx.stroke()
    a = smooth((tg - (LA('n5') + LD('n5') * 0.42)) / 0.5)      # "until the boys arrived"
    boys = [(250, 1540, 1.15, '#3a9ad0', '#2a4a7a'), (560, 1470, 1.0, '#e8483a', '#4a4a4a'), (860, 1580, 1.25, '#58b05a', '#6a4a2a')]
    kcol = ['#e8483a', '#ffd23a', '#58b05a', '#ff7ad0', '#ffffff', '#8a5ad0', '#f58a1c', '#3a9ad0']
    rnd = random.Random(4)
    hands = []
    for i, (bx, by, bs, cc, pc) in enumerate(boys):
        x = bx + math.sin(tg * 1.7 + i * 2) * 90 * a + (1 - a) * (700 if i != 1 else -900)
        hx, hy = -70 + math.sin(tg * 5 + i) * 14, -330 + math.cos(tg * 4 + i) * 16
        hands.append((x + hx * bs, by + hy * bs))
    for k in range(8):     # kites and strings (behind the boys)
        kx = 120 + k * 122 + math.sin(tg * 0.9 + k * 1.7) * 60
        ky = 640 + (k * 97) % 330 + math.sin(tg * 1.3 + k) * 40 - (1 - a) * 900
        hx, hy = hands[k % 3]
        ctx.move_to(kx, ky + 30)
        ctx.curve_to(kx, ky + 300, hx, hy - 200, hx, hy)
        setc(ctx, (1, 1, 1, 0.75))
        ctx.set_line_width(2)
        ctx.stroke()
        ctx.save()
        ctx.translate(kx, ky)
        ctx.rotate(math.sin(tg * 2.2 + k) * 0.35)
        poly(ctx, [(0, -48), (38, 0), (0, 48), (-38, 0)])
        fill_stroke(ctx, kcol[k], 3)
        ctx.move_to(0, -48)
        ctx.line_to(0, 48)
        ctx.move_to(-38, 0)
        ctx.curve_to(-10, -22, 10, -22, 38, 0)
        ctx.set_line_width(2)
        ctx.stroke()
        ctx.move_to(0, 48)
        ctx.curve_to(14 * math.sin(tg * 6 + k), 78, -14 * math.sin(tg * 6 + k), 100, 6, 128)
        setc(ctx, kcol[(k + 3) % 8])
        ctx.set_line_width(5)
        ctx.stroke()
        ctx.restore()
    for i, (bx, by, bs, cc, pc) in enumerate(boys):
        x = bx + math.sin(tg * 1.7 + i * 2) * 90 * a + (1 - a) * (700 if i != 1 else -900)
        person(ctx, x, by, bs, tg, coat=cc, pants=pc, hat=None, mous=False, shorts=True, hs=1.3,
               hands=((-70 + math.sin(tg * 5 + i) * 14, -330 + math.cos(tg * 4 + i) * 16), (-30, -300 + math.sin(tg * 5 + i) * 14)),
               step=tg * 9 + i, mouth=0.5 + 0.5 * math.sin(tg * 7 + i * 2), hop=abs(math.sin(tg * 6 + i)) * 14, trim=False)
    for i, (txt, x, y) in enumerate((('MINE!', 250, 1130), ('PULL!', 620, 1060), ('CUT IT!', 860, 1160))):
        p = max(0.0, math.sin(tg * 2.6 + i * 2.1))
        word(ctx, txt, x, y, 56 + 22 * p, '#fff6dc', -0.12 + 0.12 * i, a * (0.25 + 0.75 * p))
    if a < 0.5:
        cat(ctx, ep, tg, 'tiger', 'curl', 560, 1790, 1.0, smile=0.6)
    else:
        cat(ctx, ep, tg, 'tiger', 'sit', 560 + math.sin(tg * 50) * 1.5, 1790, 1.0, mood='alert', brows=-0.7,
            look=(math.sin(tg * 1.7) * 0.9, -0.6), eye=1.15, head_dy=10)


def river_scene(ctx, ep, tl, tg, d, **kw):
    vrect(ctx, -100, -100, 1300, 1100, [(0, '#8fbfe0'), (0.7, '#e6e2c8'), (1, '#f6e6c0')])
    ctx.set_source(rad_grad(300, 700, 10, 480, [(0, (1, 0.97, 0.85, 0.7)), (1, (1, 0.95, 0.8, 0))]))
    ctx.paint()
    rnd = random.Random(8)
    for k in range(14):
        setc(ctx, mix('#5a8a5a', '#7aa070', rnd.random()))
        ctx.new_sub_path()
        ellipse(ctx, -60 + k * 95, 950 + rnd.uniform(-10, 10), 80, 46)
        ctx.fill()
    vrect(ctx, -100, 960, 1300, 380, [(0, '#7ab0c8'), (1, '#a8d8dc')])
    for k in range(40):
        yy = 975 + rnd.random() * 340
        xx = (rnd.random() * 1300 + tg * (10 + 30 * rnd.random())) % 1300 - 100
        setc(ctx, (1, 1, 1, 0.35))
        ctx.rectangle(xx, yy, 30 + (yy - 960) * 0.25, 3)
        ctx.fill()
    # boat
    by = 1150 + math.sin(tg * 1.4) * 5
    ctx.move_to(700, by)
    ctx.curve_to(760, by + 60, 960, by + 60, 1020, by - 6)
    ctx.close_path()
    fill_stroke(ctx, '#7a4a2a', 4)
    vrect(ctx, -100, 1320, 1300, 700, [(0, '#dcc496'), (1, '#a08456')])
    for k in range(60):
        setc(ctx, (0.4, 0.3, 0.18, 0.18))
        ctx.new_sub_path()
        ellipse(ctx, rnd.uniform(-50, 1130), rnd.uniform(1340, 1900), rnd.uniform(4, 16), rnd.uniform(2, 5))
        ctx.fill()
    # bare tree with crows
    branches = [((230, 1480), (210, 1100), (250, 900), (200, 640)), ((225, 1150), (120, 1000), (60, 900), (20, 760)),
                ((235, 1060), (360, 960), (440, 860), (520, 700)), ((215, 880), (130, 780), (120, 700), (90, 590)),
                ((240, 940), (330, 820), (350, 720), (380, 590)), ((400, 905), (470, 880), (540, 880), (600, 840))]
    for i, b in enumerate(branches):
        ctx.move_to(*b[0])
        ctx.curve_to(*b[1], *b[2], *b[3])
        setc(ctx, '#4a3628')
        ctx.set_line_width(46 if i == 0 else 18)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.stroke()
    perch = []
    for b in branches[1:] + branches[:1]:
        for u in (0.55, 0.8, 1.0):
            perch.append(_bez(*b, n=20)[int(u * 20)])
    for i, (px, py) in enumerate(perch):
        hop = abs(math.sin(tg * 5 + i * 1.3)) * 10
        ctx.save()
        ctx.translate(px, py - 6 - hop)
        if i % 2:
            ctx.scale(-1, 1)
        crow(ctx, 0, 0, 0.95, tg, 1.0)
        if math.sin(tg * 6 + i * 2.2) > 0.2:      # open beak
            poly(ctx, [(40, -52), (64, -60), (44, -46)])
            setc(ctx, '#1c1c22')
            ctx.fill()
        ctx.restore()
    for i in range(9):      # flying
        u = ((tg * (0.10 + 0.03 * (i % 3)) + i * 0.137) % 1)
        fx = lerp(-150, 1230, u) if i % 2 else lerp(1230, -150, u)
        fy = 620 + (i * 83) % 330 + math.sin(tg * 2 + i) * 30
        ctx.save()
        ctx.translate(fx, fy)
        if not i % 2:
            ctx.scale(-1, 1)
        crow(ctx, 0, 0, 0.8 + (i % 3) * 0.2, tg + i, 0.0)
        ctx.restore()
    ground_crows = [(120, 1640, 1.5), (330, 1560, 1.25), (470, 1700, 1.7), (900, 1520, 1.2), (980, 1700, 1.7),
                    (640, 1480, 1.1), (820, 1420, 1.0), (300, 1820, 1.9), (540, 1400, 0.95)]
    for i, (gx, gy, gs) in enumerate(ground_crows):
        hop = abs(math.sin(tg * 6 + i * 1.9)) * 16 * gs
        ctx.save()
        ctx.translate(gx + math.sin(tg * 1.1 + i) * 20, gy - hop)
        if gx > 700:
            ctx.scale(-1, 1)
        crow(ctx, 0, 0, gs, tg, 1.0)
        if math.sin(tg * 7 + i * 2.6) > 0.0:
            poly(ctx, [(40 * gs, -52 * gs), (66 * gs, -62 * gs), (44 * gs, -45 * gs)])
            setc(ctx, '#1c1c22')
            ctx.fill()
        ctx.restore()
    cat(ctx, ep, tg, 'tiger', 'sit', 700, 1800, 1.0, brows=-0.6, eye=0.45, look=(0, 0.6), head_dy=16, blink=False,
        tilt=math.sin(tg * 3) * 0.04)
    for i, (txt, x, y, sz) in enumerate((('CAW!', 420, 1130, 84), ('CAW! CAW!', 780, 1290, 60), ('caw!', 160, 1320, 56),
                                         ('CAW!', 900, 1010, 70), ('caw caw!', 560, 880, 52))):
        p = max(0.0, math.sin(tg * 3.1 + i * 1.9))
        word(ctx, txt, x, y - 10 * p, sz * (0.85 + 0.3 * p), '#fff6dc', -0.15 + 0.08 * i, 0.2 + 0.8 * p)


def park_scene(ctx, ep, tl, tg, d, **kw):
    vrect(ctx, -100, -100, 1300, 1300, [(0, '#6fb8ea'), (0.7, '#d6efe0'), (1, '#f0f6d8')])
    for k in range(8):
        blob_tree(ctx, 20 + k * 150, 1190, 190 + (k % 3) * 40, 20 + k, '#3f8a44', '#7cc060')
    vrect(ctx, -100, 1160, 1300, 900, [(0, '#a4d468'), (1, '#559040')])
    ctx.move_to(-100, 1700)
    ctx.curve_to(300, 1560, 700, 1900, 1200, 1700)
    ctx.line_to(1200, 2000)
    ctx.line_to(-100, 2000)
    ctx.close_path()
    setc(ctx, '#e2cfa4')
    ctx.fill()
    # bench
    for yy in (1330, 1372, 1440):
        ctx.rectangle(60, yy, 330, 30)
        fill_stroke(ctx, '#b06a3a', 4)
    for px in (90, 340):
        ctx.rectangle(px, 1330, 18, 200)
        fill_stroke(ctx, '#3a3a40', 3)
    # whistle seller's pole
    px = 905
    ctx.rectangle(px - 9, 600, 18, 1050)
    fill_stroke(ctx, '#7a5a3a', 4)
    wcol = ['#e8483a', '#ffd23a', '#58b05a', '#3a9ad0', '#ff7ad0', '#8a5ad0', '#f58a1c']
    for r in range(5):
        yy = 700 + r * 105
        ctx.rectangle(px - 140, yy, 280, 10)
        fill_stroke(ctx, '#7a5a3a', 3)
        for k in range(7):
            wx = px - 126 + k * 42
            sw = math.sin(tg * 3 + k + r) * 0.12
            ctx.save()
            ctx.translate(wx, yy + 10)
            ctx.rotate(sw)
            ctx.move_to(0, 0)
            ctx.line_to(0, 22)
            setc(ctx, '#3a3a3a')
            ctx.set_line_width(2)
            ctx.stroke()
            ctx.rectangle(-9, 22, 18, 40)
            fill_stroke(ctx, wcol[(k + r) % 7], 2.5)
            ctx.new_sub_path()
            ellipse(ctx, 0, 62, 13, 13)
            fill_stroke(ctx, wcol[(k + r) % 7], 2.5)
            ctx.restore()
    for i, (dx, dy) in enumerate(((-110, 0), (0, -50), (110, 0))):    # pinwheels
        cx, cy = px + dx, 610 + dy
        ctx.save()
        ctx.translate(cx, cy)
        ctx.rotate(tg * (5 + i))
        for k in range(4):
            ctx.rotate(math.pi / 2)
            poly(ctx, [(0, 0), (44, -12), (26, 22)])
            fill_stroke(ctx, wcol[(k + i * 2) % 7], 2.5)
        ctx.restore()
    blow = 0.5 + 0.5 * math.sin(tg * 9)
    person(ctx, 660, 1640, 2.25, tg, coat='#f4efe6', pants='#3a6aa8', hat='topi', hands=((-16, -262), (108, -200)),
           puff=0.6 + 0.4 * blow, hop=abs(math.sin(tg * 4.5)) * 3, trim=False,
           mid=lambda c: (c.rectangle(-30, -270, 34, 12), fill_stroke(c, '#e8483a', 2.5)))
    mx, my = 660 - 30 * 2.25, 1640 - 268 * 2.25
    rings(ctx, mx, my, tg * 1.6, 0.9, n=4, r0=30, r1=330, col=(1, 1, 1), a0=math.pi * 0.75, a1=math.pi * 1.25)
    word(ctx, 'PHWEEEEEE!', 330 + math.sin(tg * 40) * 4, 1010, 86 + 8 * math.sin(tg * 11), '#ffffff', -0.1, 1)
    word(ctx, 'tweeet!', 250, 1180, 54, '#fff1a0', 0.08, 0.5 + 0.5 * math.sin(tg * 5))
    word(ctx, 'PEEP!', 420, 840, 60, '#ffd0a0', -0.2, max(0, math.sin(tg * 6.5)))
    # Tiger trudging past, ears flat
    u = tl / d
    cat(ctx, ep, tg, 'tiger', 'walk', lerp(520, 150, u), 1830, 1.0, face=-1, head_down=0.55, tail_up=0.15, eye=0.5,
        phase=tg * 5)


# ================================================================== hook custom sets into the engine (this process only)
_orig_draw_set = _eng.draw_set


def _draw_set(ctx, ep, s, tl, tg):
    if not callable(s.set):
        return _orig_draw_set(ctx, ep, s, tl, tg)
    kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items()}
    s.set(ctx, ep, tl, tg, s.dur, **kw)


_eng.draw_set = _draw_set

# ================================================================== staging
W_SLEEP = ('whisker', 'curl', WPOS[0], WPOS[1], CS, dict(smile=0.5))
T_GROUND = dict(mood='alert', brows=-0.6, look=(-0.5, -0.5))


def tiger_ground(x=TGROUND[0], **kw):
    o = dict(T_GROUND)
    o.update(kw)
    return ('tiger', 'sit', x, TGROUND[1], 0.85, o)


DUSKY = dict(set=alley_scene, tod='dusk', lights=0.3)
EP.shot('cold1', lines=['co1'], pre=0.6, post=0.3, music='none', **DUSKY, cam=move((640, 1200, 1.3), (700, 1200, 1.7)), top=[W_SLEEP], ground=[tiger_ground(look=(0.6, -0.5))])
EP.shot('cold2', lines=['co2'], pre=0.2, post=0.4, **DUSKY, loud=0.6, words=0.0, cam=move((600, 1650, 2.0), (600, 1650, 2.4)),
        ground=[tiger_ground(look=ease_look((0.6, -0.5), EYES, 0.6, 1.2), eye=lambda tl, d: 0.55 + 0.2 * math.sin(tl * 3), brows=-1.0, smile=-1.0)])
EP.shot('cliffhanger', lines=['co3'], pre=0.3, post=1.0, **DUSKY, words=0.4, cam=move((560, 1300, 1.4), (235, 1440, 2.8), 0.2, 4.5), top=[W_SLEEP],
        ground=[tiger_ground(look=(-0.8, -0.6), eye=1.2)])
intro_slot(EP, set=alley_scene, tod='dusk', band=0)

EP.shot('title', set=alley_scene, tod='dusk', band=0, lights=0.25, music='intro',
        cam=move((540, 960, 1.0), (500, 1040, 1.12)),
        top=[W_SLEEP], ground=[('tiger', 'curl', 610, 1800, 0.85, dict(smile=0.5))])

EP.shot('season', lines=['n1'], set=alley_scene, tod='dusk', lights=0.3, music='none', post=0.5,
        cam=move((540, 990, 1.0), (560, 1040, 1.1), shake=0.7),
        top=[W_SLEEP], ground=[tiger_ground(fur_spiky=1.0, eye=1.2, look=(0.6, -0.5))])

EP.shot('band', lines=['n2a'], set=alley_scene, tod='dusk', lights=0.3, post=0.4,
        cam=move((660, 1230, 1.45), (700, 1200, 1.75), shake=0.5),
        top=[W_SLEEP], ground=[tiger_ground(fur_spiky=1.0, look=(0.6, -0.5))])

EP.shot('montage', lines=['n2b', 'n2c', 'n2d', 'n2e'], set=alley_scene, tod='night', band=0, lights=1.0, montage=True,
        gap=-0.2, post=0.6, fade=True, cam=move((540, 1000, 1.0), (560, 1080, 1.14)),
        top=[W_SLEEP],
        ground=[('bruno', 'curl', 860, 1770, 0.85, dict(smile=0.3)),
                tiger_ground(540, eye=1.25, brows=-0.4, look=lambda tl, d: (math.sin(tl * 1.6) * 0.9, -0.3))])

EP.shot('cant', lines=['t1', 'w1'], set=alley_scene, tod='dusk', lights=0.3, loud=0.8, words=0.6, fade=True, gap=0.5,
        cam=move((420, 1540, 1.75), (400, 1520, 1.95)),
        top=[('whisker', 'curl', WPOS[0], WPOS[1], CS,
              dict(smile=0.5, eye=1.0, eye_open_r=lambda tl, d: 0.55 * smooth((tl - (LA('w1') - SH('cant').start) + 0.5) / 0.4),
                   head_lift=0.0))],
        ground=[tiger_ground(look=(-0.8, -0.7), brows=-0.8, fur_spiky=0.6)])
# Whisker keeps the near eye shut: only the far eye half-opens for "Mm."
EP.shots[-1].setkw['top'][0][5]['eye'] = 0.0

EP.shot('temple', lines=['n4a', 'n4b'], set=temple_scene, tint=(1.0, 1.0, 1.0), music='playful', fade=True, gap=0.35,
        post=2.0, cam=FnCam(lambda tl, d: (540, 1010, 1.0), shake=0.0))
EP.shot('roof', lines=['n5'], set=roof_scene, tint=(1.0, 1.0, 1.0), fade=True, post=1.5,
        cam=move((540, 1010, 1.0), (540, 1040, 1.06), shake=0.4))
EP.shot('river', lines=['n6'], set=river_scene, tint=(1.02, 0.99, 0.95), fade=True, post=1.3,
        cam=move((540, 1010, 1.0), (560, 1060, 1.08), shake=0.4))
EP.shot('park', lines=['n7'], set=park_scene, tint=(1.0, 1.0, 1.0), fade=True, post=1.5,
        cam=move((540, 1010, 1.0), (540, 1030, 1.05), shake=0.5))


def _home_x(tl, d):
    return lerp(1190, 800, smooth(tl / (d - 1.6)))


EP.shot('home', lines=['n8'], set=alley_scene, tod='sunset', lights=0.6, loud=0.5, words=0.0, music='sad', fade=True,
        post=0.7, sfx=[(0.2, 'footsteps'), (2.0, 'footsteps')],
        cam=FnCam(lambda tl, d: (min(_home_x(tl, d) - 40, 760), 1620, 1.7)),
        top=[W_SLEEP],
        ground=[('tiger', 'walk', _home_x, 1800, 0.85,
                 dict(face=-1, tail_up=0.15, eye=0.6, phase=lambda tl, d: 0 if tl > d - 1.6 else tl * 5,
                      head_down=lambda tl, d: 0.6 * (1 - smooth((tl - (d - 1.4)) / 0.5))))])

EP.shot('blast', lines=['n9a'], set=alley_scene, tod='sunset', lights=0.7, music='none', post=1.3,
        cam=move((560, 1080, 1.05), (600, 1160, 1.3), shake=1.0),
        top=[W_SLEEP],
        ground=[('tiger', 'sit', 800, 1800, 0.85, dict(mood='alert', eye=1.3, fur_spiky=1.0, brows=0.3, look=(-0.6, -0.6)))])

EP.shot('whisker', lines=['n9b'], set=alley_scene, tod='sunset', lights=0.7, words=0.5, post=0.3,
        cam=move((470, 1330, 1.55), (235, 1440, 3.3), 0.3, 6.5),
        top=[W_SLEEP],
        ground=[('tiger', 'sit', 800, 1800, 0.85, dict(mood='alert', eye=1.25, look=(-0.9, -0.6)))])


def _jump(ctx, ep, tl, tg, d):
    """Tiger hops from the ground onto the drum, then sits beside Whisker."""
    k = min(max((tl - 0.45) / 0.55, 0), 1)
    if k <= 0:
        cat(ctx, ep, tg, 'tiger', 'sit', 600, 1800, 0.85, mood='alert', look=(-0.8, -0.7), eye=1.2)
    elif k < 1:
        x, y = lerp(600, TPOS[0], k), lerp(1800, TPOS[1], k) - math.sin(k * math.pi) * 190
        cat(ctx, ep, tg, 'tiger', 'walk', x, y, lerp(0.85, CS, k), face=-1, run=1, phase=k * 5, tail_up=0.9)
    else:
        land = math.exp(-(tl - 1.0) * 7) * 10
        cat(ctx, ep, tg, 'tiger', 'sit', TPOS[0], TPOS[1] + land * 0, CS, mood='alert', look=(-0.9, 0.2), eye=1.25,
            brows=-0.3, fur_spiky=0.5)


def tiger_top(**kw):
    o = dict(mood='alert', look=(-0.9, 0.25), eye=1.15)
    o.update(kw)
    return ('tiger', 'sit', TPOS[0], TPOS[1], CS, o)


def whisker_top(**kw):
    o = dict(smile=0.5)
    o.update(kw)
    return ('whisker', 'curl', WPOS[0], WPOS[1], CS, o)


EP.shot('how', lines=['t2', 'w2'], set=alley_scene, tod='sunset', lights=0.7, loud=0.85, words=0.4, fly=0.6, pre=1.3,
        gap=0.6, sfx=[(1.0, 'thud')], cam=move((400, 1500, 1.9), CLOSE, 0.2, 1.7),
        top=[whisker_top(eye=0.0, eye_open_r=lambda tl, d: 0.8 * smooth((tl - (LA('w2') - SH('how').start) + 0.6) / 0.4))],
        extra=[_jump])

HILL = dict(set=alley_scene, tod='sunset', lights=0.7, loud=0.85, fly=0.6)
EP.shot('wont_stop', lines=['t4'], gap=0.5, post=0.4, **HILL, music='calm', cam=move((300, 1420, 2.7), (310, 1420, 3.0)),
        top=[whisker_top(eye=0.0, eye_open_r=0.8, head_lift=0.5), tiger_top(eye=1.0, fur_spiky=0.4, look=(-0.2, 0.6), **SAD)])
EP.shot('bit', lines=['w3', 't3'], gap=0.3, post=0.3, **HILL, cam=move((290, 1425, 2.8), (290, 1425, 3.0)),
        top=[whisker_top(eye=0.0, eye_open_r=0.8, head_lift=0.5, smile=1), tiger_top(eye=1.1, brows=ease(-0.8, 0, 4, 6), smile=ease(-0.8, 1.2, 5, 7))])
EP.shot('let_it', lines=['w4'], gap=0.5, post=0.6, **HILL, cam=move((290, 1425, 2.9), (280, 1430, 3.1)),
        top=[whisker_top(eye=0.0, eye_open_r=lambda tl, d: 0.8 * (1 - smooth((tl - d + 1.6) / 1.0)), head_lift=0.4, smile=1), tiger_top(eye=1.0, smile=0.4)])


def _twitch(tl, tg, amt):
    return max(0.0, math.cos(tg / BEAT * TAU)) ** 6 * amt


def _sulk_extra(ctx, ep, tl, tg, d):
    """Little 'twitch' ticks above Tiger's ears, on every band beat."""
    amt = ep_argue(tg)
    p = _twitch(tl, tg, amt)
    if p > 0.05:
        hx, hy = TPOS[0] - 112 * CS * 0.68, TPOS[1] - 150 * CS * 0.68
        for dx, r in ((-26, -0.5), (0, 0), (26, 0.5)):
            ctx.save()
            ctx.translate(hx + dx, hy - 20)
            ctx.rotate(r)
            ctx.move_to(0, 0)
            ctx.line_to(0, -12 - 8 * p)
            setc(ctx, (1, 0.95, 0.8, p))
            ctx.set_line_width(3)
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.stroke()
            ctx.restore()


def ep_argue(tg):
    """1 while Tiger argues with the noise; falls to 0 as Tiger stops (during line n11)."""
    return 1 - smooth((tg - (LA('n11') + LD('n11') * 0.55)) / 2.2)


def tiger_lying(**kw):
    o = dict(eye=lambda tl, d: 0.9, head_lift=0.3, smile=0.0)
    o.update(kw)
    return ('tiger', 'curl', TPOS[0] + 6, TPOS[1], CS, o)


def _tg(shot, tl):
    return SH(shot).start + tl


EP.shot('sulk', lines=['n10', 't5'], set=alley_scene, tod='sunset', lights=0.7, loud=0.95, fly=1.0, gap=0.5, post=0.4,
        cam=move((290, 1420, 2.6), (300, 1425, 3.0)),
        top=[whisker_top(),
             tiger_lying(eye=0.85, head_lift=lambda tl, d: 0.3 + 0.5 * _twitch(tl, _tg('sulk', tl), 1.0))],
        extra=[_sulk_extra])

EP.shot('stop', lines=['n11'], set=alley_scene, tod='sunset', lights=0.8, music='home', post=1.7,
        loud=lambda tl, d: 0.95 * (0.25 + 0.75 * ep_argue(_tg('stop', tl))),
        fly=lambda tl, d: ep_argue(_tg('stop', tl)),
        hush=lambda tl, d: 0.7 * (1 - ep_argue(_tg('stop', tl))),
        words=lambda tl, d: ep_argue(_tg('stop', tl)),
        cam=move((300, 1425, 3.0), (290, 1430, 3.3)),
        top=[whisker_top(),
             tiger_lying(eye=lambda tl, d: 0.85 * ep_argue(_tg('stop', tl)),
                         smile=lambda tl, d: 0.6 * (1 - ep_argue(_tg('stop', tl))),
                         head_lift=lambda tl, d: ep_argue(_tg('stop', tl)) * (0.3 + 0.5 * _twitch(tl, _tg('stop', tl), 1.0)))],
        extra=[_sulk_extra])

EP.shot('just', lines=['n12'], set=alley_scene, tod='sunset', lights=0.9, loud=0.3, words=0.0, hush=0.75,
        post=0.5, cam=move((560, 1260, 1.5), (290, 1430, 3.0), 0.5, 9.0),
        top=[whisker_top(), tiger_lying(eye=0.0, head_lift=0.0, smile=0.7)])

EP.shot('left', lines=['n13'], set=alley_scene, tod='night', lights=1.0, fade=True, pre=0.8, post=1.0,
        play=0.0, loud=0.0, far=ease(0.0, 1.0, 0.3, 5.5), hush=0.35,
        cam=move((540, 1040, 1.0), (430, 1250, 1.5)),
        top=[whisker_top(), tiger_lying(eye=0.0, head_lift=0.0, smile=0.7)])

EP.shot('little_purr', lines=['t6'], set=alley_scene, tod='night', band=0, lights=1.0, hush=0.4, music='home', pre=0.8, post=4.2,
        cam=move((290, 1420, 2.7), (300, 1430, 2.3)),
        top=[whisker_top(), tiger_lying(eye=lambda tl, d: 0.75 - 0.3 * smooth((tl - 3) / 4) - 0.45 * smooth((tl - d + 4.5) / 1.5), look=EYES, head_lift=lambda tl, d: 0.5 * (1 - smooth((tl - d + 4.5) / 1.5)), smile=0.7)])
story_end(EP, 't6')
EP.shot('end', lines=['w5'], pre=1.0, post=3.5, set=alley_scene, tod='night', band=0, lights=1.0, hush=0.4, music='wise',
        cam=move((300, 1420, 2.0), (290, 1430, 2.2)),
        top=[whisker_top(eye=0.0, eye_open_r=lambda tl, d: 0.5 * (1 - smooth((tl - 7) / 1.0)), smile=0.8), tiger_lying(eye=0.0, head_lift=0.0, smile=0.7)])
soften(EP, 'cold2', 'wont_stop', 'sulk')


# ================================================================== sound: the noise layer
SR = _score.SR
lp = _score.lp
adsr = _score.adsr


def _hp(x, c):
    return x - lp(x, c)


def _brass(f, dur, bright=1.0):
    n = int((dur + 0.08) * SR)
    t = np.arange(n) / SR
    vib = 1 + 0.004 * np.sin(TAU * 5.6 * t) * np.clip((t - 0.12) / 0.2, 0, 1)
    scoop = 1 - 0.035 * np.exp(-t * 40)
    ph = TAU * np.cumsum(f * vib * scoop) / SR
    sig = np.zeros(n)
    for h in range(1, 14):
        if f * h > 9000:
            break
        sig += np.sin(h * ph) / h ** 0.7 * np.clip(t / (0.012 * h), 0, 1)
    env = np.clip(t / 0.025, 0, 1) * np.clip((dur + 0.07 - t) / 0.07, 0, 1)
    return np.tanh(sig * 0.9 * bright) * env


PHR = [
    [(12, 1), (12, 1), (11, 1), (9, 1), (7, 2), (9, 1), (7, 1), (4, 1), (4, 1), (7, 1), (9, 1), (7, 3), (None, 1)],
    [(4, 1), (4, 1), (2, 1), (0, 1), (2, 1), (4, 1), (7, 2), (9, 1), (7, 1), (4, 1), (2, 1), (0, 3), (None, 1)],
    [(7, 1), (9, 1), (12, 1), (12, 1), (14, 1), (14, 1), (12, 1), (9, 1), (12, 1), (9, 1), (7, 1), (4, 1), (7, 3), (None, 1)],
    [(4, 1), (7, 1), (9, 1), (12, 1), (9, 1), (7, 1), (4, 1), (2, 1), (0, 1), (2, 1), (4, 1), (2, 1), (0, 2), (0, 1), (None, 1)],
]
SCALE = [0, 2, 4, 7, 9, 12, 14, 16]


def band_loop(rng):
    """One 64-eighth loop of an original wedding-band march in D (the tanpura's Sa), so it sits in tune with the score."""
    E = BEAT / 2
    L_ = int(round(64 * E * SR))
    buf = np.zeros(L_)

    def add(t, sig, g):
        idx = (int(t * SR) + np.arange(len(sig))) % L_
        np.add.at(buf, idx, sig * g)

    t = 0.0
    for p, phrase in enumerate(PHR):
        add(t, _hp(rng.standard_normal(int(0.7 * SR)), 5000) * np.exp(-np.arange(int(0.7 * SR)) / SR * 6), 0.25)   # cymbal
        for deg, ln in phrase:
            if deg is not None:
                f = 293.66 * 2 ** (deg / 12)
                d = ln * E * 0.9
                add(t, _brass(f, d), 0.42)
                add(t + 0.014, _brass(f * 1.005, d), 0.30)
                if p >= 2 and deg in SCALE and SCALE.index(deg) >= 2:
                    add(t + 0.006, _brass(293.66 * 2 ** (SCALE[SCALE.index(deg) - 2] / 12), d, 0.8), 0.26)
            t += ln * E
    for q in range(32):
        tq = q * BEAT
        f = 73.42 if q % 2 == 0 else 55.0
        if q % 8 == 7:
            f = 61.74 * 1.0
        add(tq, _brass(f, 0.30, 0.7), 0.75)
        m = int(0.45 * SR)
        tm = np.arange(m) / SR
        add(tq, np.sin(TAU * (48 + 40 * np.exp(-tm * 25)) * tm) * np.exp(-tm * 9) + lp(rng.standard_normal(m), 900) * np.exp(-tm * 60) * 0.4, 0.95)
        m = int(0.14 * SR)
        tm = np.arange(m) / SR
        sn = (_hp(lp(rng.standard_normal(m), 6000), 900)) * np.exp(-tm * 38)
        add(tq + BEAT / 2, sn, 0.42)
        if q % 8 == 7:
            for r in range(4):
                add(tq + r * BEAT / 4, sn, 0.3 + 0.06 * r)
    return buf / np.max(np.abs(buf))


def _bell(rng):
    n = int(4.5 * SR)
    t = np.arange(n) / SR
    sig = sum(a * np.sin(TAU * 311 * r * t + k) * np.exp(-t * dk)
              for k, (r, a, dk) in enumerate([(0.5, 0.5, 0.6), (1, 1, 0.9), (1.19, 0.7, 1.2), (1.56, 0.5, 1.6), (2.0, 0.6, 2.0),
                                              (2.66, 0.35, 2.8), (3.76, 0.22, 4.0), (5.1, 0.12, 6.0)]))
    return sig + _hp(rng.standard_normal(n), 2000) * np.exp(-t * 90) * 0.6


def _caw(rng):
    dur = rng.uniform(0.2, 0.38)
    n = int(dur * SR)
    t = np.arange(n) / SR
    f0 = rng.uniform(430, 660)
    ph = TAU * np.cumsum(f0 * (1 - 0.3 * t / dur)) / SR
    saw = 2 * ((ph / TAU) % 1) - 1
    rough = 1 + 0.6 * np.sign(np.sin(TAU * rng.uniform(55, 90) * t))
    return lp(saw * rough, 2600) * adsr(n, 0.02, 0.2, 0.7, 0.06)


def _pea(rng, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = rng.uniform(2500, 3100)
    tr = rng.uniform(26, 40)
    ph = TAU * np.cumsum(f * (1 + 0.035 * np.sin(TAU * tr * t))) / SR
    am = 0.6 + 0.4 * np.sin(TAU * tr * t)
    sig = (np.sin(ph) + 0.25 * np.sin(2 * ph)) * am + _hp(rng.standard_normal(n), 3000) * 0.12
    return lp(sig, 5000) * adsr(n, 0.02, 0.3, 0.85, 0.06)


def _slide(dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 900 + 1300 * np.sin(np.pi * t / dur) ** 2
    ph = TAU * np.cumsum(f) / SR
    return (np.sin(ph) + 0.2 * np.sin(2 * ph)) * adsr(n, 0.04, 0.3, 0.8, 0.1)


def build_noise(m):
    rng = np.random.default_rng(33)
    N = m.N
    t = np.arange(N) / SR
    buf = np.zeros(N)

    def add(tt, sig, g=1.0):
        m.add(buf, tt, sig, g)

    # ---- the band, with a level and a 'sink' (muffled, far away) envelope
    loop = band_loop(rng)
    band = np.tile(loop, N // len(loop) + 1)[:N]
    S = SH
    pts = [(0, 0, 0)]

    def P(tt, lv, sk=0.0):
        pts.append((max(tt, pts[-1][0] + 1e-3), lv, sk))

    P(0.3, 0.9)
    P(S('cliffhanger').start + S('cliffhanger').dur - 0.3, 0.9)
    P(S('intro_slot').start, 0.0)
    P(S('season').start - 0.05, 0)
    P(S('season').start + 0.12, 1.0)
    P(S('montage').start - 0.35, 1.0)
    P(S('montage').start, 0.0)
    P(S('cant').start - 0.05, 0.0)
    P(S('cant').start + 0.3, 0.8)
    e = S('cant').start + S('cant').dur
    P(e - 1.1, 0.8)
    P(e - 0.1, 0.0, 0.6)
    P(S('home').start, 0.0, 0.9)
    P(S('home').start + 0.8, 0.5, 0.9)
    P(S('blast').start - 0.3, 0.7, 0.35)
    P(S('blast').start + 0.1, 1.0, 0.0)
    P(S('whisker').start, 0.92)
    P(S('how').start, 0.88)
    P(S('sulk').start, 0.95)
    a0 = LA('n11') + LD('n11') * 0.55
    P(a0, 0.95, 0.0)
    P(a0 + 2.6, 0.30, 0.75)
    P(S('just').start + S('just').dur, 0.12, 0.92)
    P(S('left').start + S('left').dur * 0.62, 0.0, 1.0)
    P(m.total + 1, 0, 1.0)
    T_ = [p[0] for p in pts]
    lvl = np.interp(t, T_, [p[1] for p in pts])
    sink = np.interp(t, T_, [p[2] for p in pts])
    muff = lp(lp(band, 380), 380) * 2.6
    buf += (band * (1 - sink) + muff * sink) * lvl * 0.62

    # ---- midnight montage
    mo = S('montage')
    mend = mo.start + mo.dur
    tt, k = LA('n2b'), 0
    while tt < mend - 0.1:      # sewing machine: bursts of fast ticks
        if (tt - LA('n2b')) % 1.9 < 1.5:
            n = int(0.04 * SR)
            tm = np.arange(n) / SR
            add(tt, lp(rng.standard_normal(n), 3500) * np.exp(-tm * 180) + 0.6 * np.sin(TAU * 170 * tm) * np.exp(-tm * 90), 0.16)
        tt += 1 / 17.0
        k += 1

    def beep(dur):
        n = int(dur * SR)
        tm = np.arange(n) / SR
        return lp(np.tanh(3 * (np.sin(TAU * 415 * tm) + np.sin(TAU * 523 * tm))), 2600) * adsr(n, 0.01, 0.2, 0.9, 0.03)

    for off, du in ((0.15, 0.17), (0.45, 0.17), (1.5, 0.6), (3.3, 0.16), (3.58, 0.16), (5.2, 0.5)):
        if LA('n2c') + off < mend:
            add(LA('n2c') + off, beep(du), 0.16)
    tt = LA('n2d') + 0.1
    while tt < mend - 0.3:      # pressure cooker whistles
        n = int(2.0 * SR)
        tm = np.arange(n) / SR
        ramp = np.clip(tm / 0.5, 0, 1) * np.clip((2.0 - tm) / 0.4, 0, 1)
        hiss = _hp(rng.standard_normal(n), 3500)
        ph = TAU * np.cumsum(1700 + 350 * ramp) / SR
        add(tt, (hiss * 0.7 + np.sin(ph) * 0.35) * ramp, 0.2)
        tt += 2.6
    tt = LA('n2e') + 0.15
    while tt < mend + 0.5:      # Bruno
        n = int(1.0 * SR)
        tm = np.arange(n) / SR
        add(tt, lp(rng.standard_normal(n), 320) * (0.5 + 0.5 * np.sign(np.sin(TAU * 26 * tm))) * np.sin(np.pi * tm) ** 2, 1.1)
        n2 = int(0.8 * SR)
        tm = np.arange(n2) / SR
        add(tt + 1.1, _hp(lp(rng.standard_normal(n2), 1400), 500) * np.sin(np.pi * tm / 0.8) ** 2, 0.22)
        tt += 2.3

    # ---- temple: birdsong, then the bell
    te = S('temple')
    for _ in range(14):
        tb = rng.uniform(te.start + 0.3, LA('n4b') + LD('n4b'))
        for j in range(rng.integers(2, 5)):
            n = int(0.09 * SR)
            tm = np.arange(n) / SR
            f = rng.uniform(3000, 4600)
            add(tb + j * 0.13, np.sin(TAU * np.cumsum(f * (1 + 0.25 * np.sin(np.pi * tm / 0.09))) / SR) * np.sin(np.pi * tm / 0.09), 0.035)
    bell = _bell(rng)
    tt = LA('n4b') + LD('n4b') - 0.25
    while tt < te.start + te.dur - 0.2:
        add(tt, bell, 0.34)
        tt += 1.15

    # ---- cinema roof: boys and kites
    ro = S('roof')
    t0 = LA('n5') + LD('n5') * 0.42
    for _ in range(18):       # paper kites snapping in the wind
        tk = rng.uniform(t0, ro.start + ro.dur)
        n = int(0.12 * SR)
        tm = np.arange(n) / SR
        add(tk, _hp(rng.standard_normal(n), 1500) * np.exp(-tm * 40), 0.08)

    # ---- riverbank: crows
    ri = S('river')
    tt = ri.start + 0.1
    while tt < ri.start + ri.dur - 0.1:
        g = rng.uniform(0.06, 0.22)
        c = _caw(rng)
        add(tt, c, g)
        if rng.random() < 0.6:
            add(tt + len(c) / SR + 0.06, _caw(rng), g * 0.9)
        tt += rng.uniform(0.07, 0.22)

    # ---- park: whistles
    pk = S('park')
    tt = pk.start + 0.1
    while tt < pk.start + pk.dur - 0.2:
        r = rng.random()
        if r < 0.6:
            d = rng.uniform(0.25, 1.1)
            add(tt, _pea(rng, d), rng.uniform(0.07, 0.13))
            tt += d * rng.uniform(0.5, 1.0)
        else:
            d = rng.uniform(0.5, 0.9)
            add(tt, _slide(d), 0.09)
            tt += d * 0.8
    return buf


NOISE = 0.5     # how loud the lane is: a joke in the background, never over a voice (the founder: clean sound)
_orig_master = _score.Mix.master_clean


def _master(self, path):
    duck = 1 - 0.85 * lp(np.clip(self.act, 0, 1), 4.0)     # voices always sit on top of the lane
    self.sfx += build_noise(self) * duck * NOISE
    _orig_master(self, path)


_score.Mix.master_clean = _master

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('cold2',), hold={'little_purr': 2.2, 'end': 1.8})
