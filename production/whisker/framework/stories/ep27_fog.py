"""Episode 27: Who Hid the Whole Town? (was: Dim and Dark, Yet Something True Within) (faith). Remade 2026-12-22 like
season 2: both cats are scared, and Whisker keeps talking all the way down. Voices: ElevenLabs (tts='eleven').

Episode-specific sets live here; the shared framework is untouched:
  set_roof      cinema rooftop over the river at dusk, with fog that swallows it in three layers
  set_fogworld  Tiger (on the parapet) and/or Whisker (far below) as small islands in white, with voice ripples
  set_paw       close-up of Tiger's paw feeling down into the white; the brick ledge appears when it lands
  set_wall      the tall cinema wall (ledge, pipe bracket, tin awning, windowsill, crate); each perch is
                revealed through a soft hole in the fog as Tiger lands on it
Also: fog_paint (fog with soft holes), wisps, Tiger's kinked tail (patched for TIGER only), sounds wind, chimeN, pat, tink.
A shot's `set=` may be a function: set_fn(ctx, ep, shot, tl, tg, **options).
"""
import math, random
import numpy as np
import cairo
import whisker.engine as E
import whisker.score as SC
import whisker.art as A
from whisker.engine import *
from whisker.remake import *

# ------------------------------------------------------------------ hooks (episode-local, idempotent)
if not getattr(E, '_ep27_hook', False):
    _orig_draw_set = E.draw_set

    def _draw_set(ctx, ep, s, tl, tg):
        if callable(s.set):
            kw = {k: V(v, tl, s.dur) for k, v in s.setkw.items() if k not in ('tod', 'rain', 'dim')}
            s.set(ctx, ep, s, tl, tg, **kw)
        else:
            _orig_draw_set(ctx, ep, s, tl, tg)
    E.draw_set = _draw_set
    E._ep27_hook = True

if not getattr(SC.Mix, '_ep27_hook', False):
    _orig_sfx = SC.Mix.sfx_at

    def _sfx_at(self, t, name):
        SR = SC.SR
        if name.startswith('wind'):
            D = float(name.split(':')[1]) if ':' in name else 5.0
            m = int(D * SR)
            tm = np.arange(m) / SR
            s = SC.lp(SC.lp(self.rng.standard_normal(m), 650), 450) * np.sin(np.pi * tm / D) ** 2
            s *= 0.75 + 0.25 * np.sin(2 * np.pi * 0.23 * tm + 1)
            self.add(self.sfx, t, s, 0.20)
        elif name.startswith('chime'):
            f = [1174.7, 1318.5, 1568.0, 1760.0, 2349.3][int(name[5:] or 0)]
            m = int(2.4 * SR)
            tm = np.arange(m) / SR
            s = np.sin(2 * np.pi * f * tm) * np.exp(-tm * 3.0) + 0.35 * np.sin(2 * np.pi * f * 2.01 * tm) * np.exp(-tm * 5)
            self.add(self.sfx, t, s * np.clip(tm / 0.004, 0, 1), 0.05)
        elif name == 'pat':      # soft paws landing
            m = int(0.25 * SR)
            tm = np.arange(m) / SR
            s = np.sin(2 * np.pi * (95 + 60 * np.exp(-tm * 30)) * tm) * np.exp(-tm * 22) \
                + SC.lp(self.rng.standard_normal(m), 1200) * np.exp(-tm * 45) * 0.6
            self.add(self.sfx, t, s, 0.16)
        elif name == 'tink':     # paws on tin
            m = int(0.7 * SR)
            tm = np.arange(m) / SR
            s = sum(np.sin(2 * np.pi * f * tm) * np.exp(-tm * dk) * g for f, dk, g in
                    ((410, 9, 1.0), (977, 12, 0.6), (1630, 16, 0.4), (2890, 22, 0.25)))
            s += SC.lp(self.rng.standard_normal(m), 3000) * np.exp(-tm * 40) * 0.5
            self.add(self.sfx, t, s, 0.07)
        else:
            _orig_sfx(self, t, name)
    SC.Mix.sfx_at = _sfx_at
    SC.Mix._ep27_hook = True

# Tiger's tail has had a kink near the tip since story 15.
if not getattr(A, '_ep27_tail', False):
    _orig_tail = A._tail

    def _bez(p0, p1, p2, p3, n=12):
        out = []
        for i in range(n + 1):
            u = i / n
            a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
            out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
        return out

    def _tail27(ctx, P, pts, width, s):
        if P is not A.TIGER:
            return _orig_tail(ctx, P, pts, width, s)
        pl = _bez(*pts[:4])
        if len(pts) > 4:
            pl += _bez(pts[3], *pts[4:7])[1:]
        c = int(len(pl) * 0.66)
        cx, cy = pl[c]
        px, py = pl[c - 1]
        d0 = math.atan2(cy - py, cx - px)
        seg = math.hypot(pl[-1][0] - cx, pl[-1][1] - cy)
        # the tip leaves the kink at a sharp angle
        bend = 1.25
        tip = (cx + math.cos(d0 + bend) * seg * 0.9, cy + math.sin(d0 + bend) * seg * 0.9)
        line = pl[:c + 1] + [tip]
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        for col, w in ((P['line'], width + 8 * s), (P['body'], width)):
            ctx.move_to(*line[0])
            for p in line[1:]:
                ctx.line_to(*p)
            setc(ctx, col)
            ctx.set_line_width(w)
            ctx.stroke()
        ctx.set_dash([10 * s, 18 * s])
        ctx.move_to(*line[0])
        for p in line[1:]:
            ctx.line_to(*p)
        setc(ctx, P['stripe'])
        ctx.set_line_width(width * 0.9)
        ctx.stroke()
        ctx.set_dash([])
    A._tail = _tail27
    A._ep27_tail = True

T_PAL, W_PAL = CAST['tiger']['pal'], CAST['whisker']['pal']

EP = Episode(
    id='ep27', title='Who Hid the Whole Town?',
    nugget='Fog is only playing hide-and-seek.',
    source='Tao Te Ching, chapter 21', tod='dusk', rain=False, seed=27, rules=True, tts='eleven')

EP.lines([
    ('co1', 'narrator', "[whispers] Have you ever been out in the fog? So thick, you couldn't even see your own feet?"),
    ('co2', 'tiger', "[scared] Hello? Is anybody there? [whispers] I can't see my paws."),
    ('co3', 'narrator', '[softly] The whole town had disappeared. And one little cat was all alone, high up on the roof.'),
    ('n1', 'narrator', '[warmly] The fog came the way it does in winter. Quietly, quietly, and all at once.'),
    ('n2', 'narrator', '[softly] Tiger had climbed up to the cinema roof, to watch the river go to sleep.'),
    ('n3', 'narrator', '[worried] But when he turned to go home, the river was gone. The bridge was gone. [whispers] Even his own front paws were gone.'),
    ('t1', 'tiger', '[scared] Whisker? [shouting] Whisker!'),
    ('w1', 'whisker', "[calling out] I'm here, little one! I'm right at the bottom!"),
    ('t2', 'tiger', "[crying] I can't get down! I can't see anything! Somebody took it all away!"),
    ('w2', 'whisker', "[gently] I can't see you either. [softly] But I can hear you. Can you hear me?"),
    ('t3', 'tiger', '[sniffles] Yes.'),
    ('w3', 'whisker', "[warmly] Then we're not lost. We're just a bit foggy."),
    ('w3b', 'whisker', '[curious] When you climbed up this afternoon, was there a ledge under the roof?'),
    ('t4', 'tiger', '[thoughtful] Yes. With a crack in it. I always step on the crack.'),
    ('w4', 'whisker', "[warmly] I don't think fog can eat a ledge. [softly] I think it's only hiding it."),
    ('n5', 'narrator', '[whispers] Tiger stretched one paw down, into the white. There was nothing there. He snatched it back!'),
    ('t5', 'tiger', "[voice breaking] I'm too scared, Whisker. My tummy has gone all tight. What if it isn't there?"),
    ('w5', 'whisker', "[softly] I'm scared too. My heart is going bumpety bump down here."),
    ('t5b', 'tiger', "[surprised] You're scared?"),
    ('w5b', 'whisker', "[warmly] Oh, yes. So let's be scared together. One paw at a time. I'll keep talking, and I won't stop."),
    ('n6', 'narrator', '[softly] Tiger shut his eyes. He thought about the ledge. He had walked on it a hundred times.'),
    ('n7', 'narrator', '[whispers] He put one paw down, into the white. Further. And further.'),
    ('n8', 'narrator', '[relieved] Brick!'),
    ('t5c', 'tiger', "[excited] It's here! Whisker! The crack is here!"),
    ('n9a', 'narrator', '[happily] Then the pipe, right where it always was.'),
    ('n9b', 'narrator', '[happily] The tin roof.'),
    ('n9c', 'narrator', '[happily] The windowsill.'),
    ('n9d', 'narrator', '[happily] The wooden box.'),
    ('n10', 'narrator', '[in awe] Every time, he stepped into nothing at all. And every time, something was there to catch his paws.'),
    ('t6', 'tiger', '[relieved] Whisker! [softly] You kept talking. The whole way.'),
    ('w6', 'whisker', "[chuckles] I told you about every biscuit I've ever eaten. I ran out at the windowsill."),
    ('t6b', 'tiger', '[giggles] You like the round ones best.'),
    ('w6b', 'whisker', "[softly] I couldn't see you at all. I just knew you were there. [warmly] I'm so glad you're here."),
    ('n11', 'narrator', '[warmly] In the morning, the fog went home. And there was the whole town, right where they had left it.'),
    ('m1', 'mithu', "[curious] Weren't you scared?"),
    ('t7', 'tiger', '[softly] The whole way down. [warmly] But I could hear my friend. [curious] Who do you call, when you feel scared?'),
    ('w7', 'whisker', "[softly] If you can't see the way, little one, stay where you are and call out. Somebody who loves you will answer."),
])

# ------------------------------------------------------------------ fog
FOG_T, FOG_M, FOG_B = (0.50, 0.52, 0.64), (0.74, 0.75, 0.80), (0.80, 0.80, 0.83)


def fog_paint(ctx, dens, holes=(), cols=(FOG_T, FOG_M, FOG_B)):
    """Screen-filling fog. holes: (x, y, r, strength) in world coordinates, soft-edged."""
    if dens <= 0.004:
        return
    ctx.push_group()
    ctx.save()
    ctx.identity_matrix()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *cols[0], dens)
    g.add_color_stop_rgba(0.42, *cols[1], dens)
    g.add_color_stop_rgba(1, *cols[2], dens)
    ctx.set_source(g)
    ctx.paint()
    ctx.restore()
    ctx.set_operator(cairo.OPERATOR_DEST_OUT)
    for x, y, r, a in holes:
        if a <= 0.01 or r <= 2:
            continue
        a = min(a, 1.0)
        ctx.set_source(rad_grad(x, y, r * 0.15, r, [(0, (0, 0, 0, a)), (0.45, (0, 0, 0, a * 0.72)),
                                                    (0.75, (0, 0, 0, a * 0.25)), (1, (0, 0, 0, 0))]))
        ctx.arc(x, y, r, 0, 2 * math.pi)
        ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.pop_group_to_source()
    ctx.paint()


def wisps(ctx, tg, amt=1.0, n=9, seed=0, col=(0.93, 0.93, 0.96)):
    """Slow drifting banks of lighter fog (screen space)."""
    if amt <= 0.01:
        return
    ctx.save()
    ctx.identity_matrix()
    rnd = random.Random(seed + 5)
    for k in range(n):
        y = rnd.uniform(520, 1850)
        rx, ry = rnd.uniform(380, 720), rnd.uniform(70, 160)
        sp = rnd.uniform(9, 28) * rnd.choice((-1, 1))
        ph = rnd.uniform(0, 2000)
        x = ((ph + tg * sp) % (W + 2 * rx)) - rx
        a = amt * rnd.uniform(0.10, 0.24) * (0.75 + 0.25 * math.sin(tg * 0.35 + k))
        ctx.save()
        ctx.translate(x, y + math.sin(tg * 0.2 + k) * 14)
        ctx.scale(rx, ry)
        ctx.set_source(rad_grad(0, 0, 0, 1, [(0, (*col, a)), (0.6, (*col, a * 0.5)), (1, (*col, 0))]))
        ctx.arc(0, 0, 1, 0, 2 * math.pi)
        ctx.fill()
        ctx.restore()
    ctx.restore()


def fog_base(ctx):
    ctx.save()
    ctx.identity_matrix()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, *FOG_T)
    g.add_color_stop_rgb(0.42, *FOG_M)
    g.add_color_stop_rgb(1, *FOG_B)
    ctx.set_source(g)
    ctx.paint()
    ctx.restore()


def RD(dct, tl, d):
    return {k: V(v, tl, d) for k, v in (dct or {}).items()}


def voice_env(ep, char, tg):
    return max(ep.mouth(char, tg - j * 0.07) for j in range(9))


def draw_cat(ctx, ep, tg, char, pose, x, y, s, rot=0.0, pivot=None, **kw):
    P = CAST[char]['pal']
    mouth = max(ep.mouth(char, tg) if kw.pop('talk', True) else 0.0, kw.pop('mouth', 0.0))
    eye = kw.pop('eye', 1.0) * (E.blink(tg, sum(map(ord, char)) % 7 * 0.37) if kw.pop('blink', True) else 1.0)
    ctx.save()
    if rot:
        px, py = pivot or (x, y)
        ctx.translate(px, py)
        ctx.rotate(rot)
        ctx.translate(-px, -py)
    if pose == 'sit':
        cat_sit(ctx, P, x, y, s, tg, eye_open=eye, mouth=mouth, **kw)
    elif pose == 'curl':
        cat_curl(ctx, P, x, y, s, tg, eye_open=eye, mouth=mouth, **kw)
    else:
        cat_walk(ctx, P, x, y, s, tg, eye_open=eye, mouth=mouth, **kw)
    ctx.restore()


def rrect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


# ------------------------------------------------------------------ set: cinema rooftop over the river
ROOF_Y = 1470


def _deck_y(x):
    return 992 - x * 0.03


def set_roof(ctx, ep, s, tl, tg, fog=0.0, tx=640, tface=1, twalk=0.0, thead=0.0, teye=1.0, morning=0.0, wisp=None):
    rnd = random.Random(7)
    # sky
    ctx.rectangle(-200, -200, W + 400, 1140)
    if morning:
        ctx.set_source(lin_grad(0, 0, 0, 940, [(0, '#7fb2e0'), (0.6, '#cfe6f2'), (1, '#fff0cc')]))
    else:
        ctx.set_source(lin_grad(0, 0, 0, 940, [(0, '#3d3766'), (0.5, '#a9688a'), (0.82, '#f09c70'), (1, '#ffd8a0')]))
    ctx.fill()
    sx, sy = 770, 915
    ctx.set_source(rad_grad(sx, sy, 20, 520, [(0, (1, 0.9, 0.6, 0.75)), (0.4, (1, 0.7, 0.45, 0.28)), (1, (1, 0.6, 0.4, 0))]))
    ctx.rectangle(0, 300, W, 660)
    ctx.fill()
    ellipse(ctx, sx, sy, 62, 62)
    setc(ctx, '#fff0c4')
    ctx.fill()
    for k in range(5):   # thin clouds
        cx, cy = rnd.uniform(0, W), rnd.uniform(330, 800)
        ellipse(ctx, cx + math.sin(tg * 0.05 + k) * 20, cy, rnd.uniform(140, 300), rnd.uniform(10, 22))
        setc(ctx, (0.45, 0.3, 0.5, 0.35) if not morning else (1, 1, 1, 0.5))
        ctx.fill()
    # far bank
    x = -20
    while x < W + 40:
        w_, h_ = rnd.uniform(40, 110), rnd.uniform(18, 62)
        ctx.rectangle(x, 936 - h_, w_, h_ + 4)
        setc(ctx, (0.42, 0.30, 0.46, 0.85))
        ctx.fill()
        x += w_ + rnd.uniform(-6, 8)
    # river
    ctx.rectangle(-200, 932, W + 400, 280)
    ctx.set_source(lin_grad(0, 932, 0, 1210, [(0, '#f8bd8c'), (0.35, '#d98a84'), (1, '#5f5488')]))
    ctx.fill()
    for k in range(24):    # sun path on the water
        yy = 944 + k * 11
        ww = (26 + k * 8) * (0.6 + 0.4 * math.sin(tg * 2.2 + k * 1.7))
        ctx.move_to(sx - ww, yy)
        ctx.line_to(sx + ww, yy)
        setc(ctx, (1, 0.93, 0.7, 0.55 - k * 0.012))
        ctx.set_line_width(4)
        ctx.stroke()
    for k in range(40):    # shimmer
        xx, yy = rnd.uniform(0, W), rnd.uniform(950, 1200)
        ln = rnd.uniform(18, 60)
        a = 0.12 + 0.2 * max(0, math.sin(tg * 1.3 + k * 2.1))
        ctx.move_to(xx + math.sin(tg * 0.4 + k) * 10, yy)
        ctx.rel_line_to(ln, 0)
        setc(ctx, (1, 0.92, 0.8, a))
        ctx.set_line_width(3)
        ctx.stroke()
    # bridge
    bc = (0.27, 0.21, 0.36)
    ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    for i in range(9):
        px = -60 + i * 150
        ctx.rectangle(px - 11, _deck_y(px), 22, 78)
        setc(ctx, bc)
        ctx.fill()
        nx = px + 150
        ctx.move_to(px + 11, _deck_y(px) + 66)
        ctx.curve_to(px + 45, _deck_y(px) + 16, nx - 45, _deck_y(nx) + 16, nx - 11, _deck_y(nx) + 66)
        ctx.line_to(nx - 11, _deck_y(nx))
        ctx.line_to(px + 11, _deck_y(px))
        ctx.close_path()
        setc(ctx, bc)
        ctx.fill()
        # lamp
        lx, ly = px, _deck_y(px) - 46
        ctx.move_to(px, _deck_y(px))
        ctx.line_to(lx, ly)
        ctx.set_line_width(4)
        ctx.stroke()
        ctx.set_source(rad_grad(lx, ly, 2, 34, [(0, (1, 0.9, 0.6, 0.9)), (1, (1, 0.8, 0.5, 0))]))
        ctx.arc(lx, ly, 34, 0, 6.3)
        ctx.fill()
    poly(ctx, [(-80, _deck_y(-80) - 12), (W + 80, _deck_y(W + 80) - 12), (W + 80, _deck_y(W + 80) + 8), (-80, _deck_y(-80) + 8)])
    setc(ctx, bc)
    ctx.fill()
    a1 = smooth(fog / 0.45) * 0.97
    a2 = smooth((fog - 0.25) / 0.45) * 0.97
    a3 = smooth((fog - 0.55) / 0.45) * 0.97
    fog_paint(ctx, a1)
    # near rooftops
    x = -40
    k = 0
    while x < W + 40:
        w_, top = rnd.uniform(130, 230), rnd.uniform(1195, 1330)
        col = mix('#5a4468', '#8a5a66', rnd.random())
        ctx.rectangle(x, top, w_, 400)
        setc(ctx, col)
        ctx.fill()
        ctx.rectangle(x - 4, top - 8, w_ + 8, 12)
        setc(ctx, mix(col, '#ffcfa0', 0.25))
        ctx.fill()
        for j in range(int(w_ // 60)):
            wx, wy = x + 22 + j * 58, top + 46 + rnd.uniform(0, 30)
            lit = rnd.random() < 0.5
            ctx.rectangle(wx, wy, 26, 36)
            setc(ctx, (1, 0.82, 0.5, 0.9) if lit else mix(col, '#000000', 0.3))
            ctx.fill()
        if k % 2 == 0:      # water tank
            tx_ = x + w_ * 0.6
            ctx.rectangle(tx_ - 26, top - 62, 52, 44)
            setc(ctx, mix(col, '#000000', 0.35))
            ctx.fill()
            for q in (-20, 20):
                ctx.move_to(tx_ + q, top - 18)
                ctx.line_to(tx_ + q, top)
                ctx.set_line_width(5)
                ctx.stroke()
        else:               # antenna
            ax = x + w_ * 0.3
            setc(ctx, mix(col, '#000000', 0.4))
            ctx.set_line_width(4)
            ctx.move_to(ax, top)
            ctx.line_to(ax, top - 90)
            ctx.move_to(ax - 26, top - 80)
            ctx.line_to(ax + 26, top - 80)
            ctx.move_to(ax - 18, top - 62)
            ctx.line_to(ax + 18, top - 62)
            ctx.stroke()
        x += w_ + rnd.uniform(-10, 14)
        k += 1
    fog_paint(ctx, a2)
    # cinema sign on its mast
    bx, by, bw, bh = 78, 968, 156, 480
    for q in (bx + 30, bx + bw - 30):
        ctx.rectangle(q - 7, by + bh, 14, ROOF_Y - by - bh + 30)
        setc(ctx, '#3a2c38')
        ctx.fill()
    rrect(ctx, bx, by, bw, bh, 16)
    ctx.set_source(lin_grad(bx, 0, bx + bw, 0, [(0, '#a8323a'), (0.5, '#c8443f'), (1, '#8a2633')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(5)
    ctx.stroke()
    ctx.select_font_face('Yatra One', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(74)
    for i, ch in enumerate('CINEMA'):
        e = ctx.text_extents(ch)
        lx, ly = bx + bw / 2 - e.x_advance / 2, by + 86 + i * 72
        fl = 0.8 + 0.2 * math.sin(tg * 3 + i)
        ctx.set_source(rad_grad(bx + bw / 2, ly - 26, 4, 70, [(0, (1, 0.9, 0.55, 0.35 * fl)), (1, (1, 0.8, 0.4, 0))]))
        ctx.arc(bx + bw / 2, ly - 26, 70, 0, 6.3)
        ctx.fill()
        ctx.move_to(lx, ly)
        setc(ctx, '#ffe9a8')
        ctx.show_text(ch)
    nb = 30
    for i in range(nb):     # chasing bulbs round the frame
        u = i / nb
        per = 2 * (bw + bh)
        dd = u * per
        if dd < bw:
            qx, qy = bx + dd, by
        elif dd < bw + bh:
            qx, qy = bx + bw, by + dd - bw
        elif dd < 2 * bw + bh:
            qx, qy = bx + bw - (dd - bw - bh), by + bh
        else:
            qx, qy = bx, by + bh - (dd - 2 * bw - bh)
        on = ((i + int(tg * 3)) % 3) == 0
        ctx.arc(qx, qy, 6, 0, 6.3)
        setc(ctx, (1, 0.92, 0.6, 1) if on else (0.6, 0.4, 0.3, 1))
        ctx.fill()
    # roof and parapet
    ctx.rectangle(-200, ROOF_Y + 30, W + 400, 700)
    ctx.set_source(lin_grad(0, ROOF_Y, 0, H, [(0, '#8c6a70'), (1, '#55425a')]))
    ctx.fill()
    for k in range(1, 9):
        yy = ROOF_Y + 30 + k * k * 7
        ctx.move_to(-200, yy)
        ctx.line_to(W + 200, yy)
        setc(ctx, (0.3, 0.2, 0.3, 0.25))
        ctx.set_line_width(3)
        ctx.stroke()
    for k in range(-6, 12):
        ctx.move_to(540 + k * 70, ROOF_Y + 36)
        ctx.line_to(540 + k * 190, H + 40)
        setc(ctx, (0.3, 0.2, 0.3, 0.2))
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.rectangle(-200, ROOF_Y - 2, W + 400, 42)
    setc(ctx, '#a57a6c')
    ctx.fill()
    ctx.rectangle(-200, ROOF_Y - 20, W + 400, 24)
    setc(ctx, '#d2a88e')
    ctx.fill()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    for yy in (ROOF_Y - 20, ROOF_Y + 4, ROOF_Y + 40):
        ctx.move_to(-200, yy)
        ctx.line_to(W + 200, yy)
        ctx.stroke()
    for k in range(-2, 12):
        ctx.move_to(k * 120 + 30, ROOF_Y + 4)
        ctx.line_to(k * 120 + 30, ROOF_Y + 40)
        ctx.set_line_width(3)
        ctx.stroke()
    # Tiger on the parapet
    ts = 0.62
    draw_cat(ctx, ep, tg, 'tiger', 'walk', tx, ROOF_Y - 14, ts, phase=tg * 7 if twalk else 0, face=tface,
             head_down=thead, tail_up=0.75, eye=teye)
    fog_paint(ctx, a3, holes=[(tx + tface * 40, ROOF_Y - 150, 210, 0.9)])
    wisps(ctx, tg, (0.25 + fog * 0.9) if wisp is None else wisp, seed=3)


# ------------------------------------------------------------------ set: two islands in the white
def cobbles(ctx, x0, y0, x1, y1, seed=2):
    rnd = random.Random(seed)
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    ctx.set_source(lin_grad(0, y0, 0, y1, [(0, '#86706c'), (1, '#5f4f58')]))
    ctx.fill()
    row = 0
    y = y0 + 8
    while y < y1:
        hgt = 26 + row * 5
        x = x0 - rnd.uniform(0, 60)
        while x < x1:
            w_ = rnd.uniform(60, 110) + row * 6
            rrect(ctx, x + 3, y + 2, w_ - 6, hgt - 5, 8)
            setc(ctx, mix('#8f7872', '#6d5c62', rnd.random()))
            ctx.fill()
            x += w_
        y += hgt
        row += 1


def parapet_slab(ctx, x, y, hw=460):
    ctx.rectangle(x - hw, y + 14, 2 * hw, 150)
    ctx.set_source(lin_grad(0, y + 14, 0, y + 164, [(0, '#a57a6c'), (1, '#7c5a58')]))
    ctx.fill()
    ctx.rectangle(x - hw, y - 24, 2 * hw, 40)
    setc(ctx, '#d2a88e')
    ctx.fill()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    for yy in (y - 24, y + 16):
        ctx.move_to(x - hw, yy)
        ctx.line_to(x + hw, yy)
        ctx.stroke()
    ctx.set_line_width(3)
    for k in range(-4, 5):
        ctx.move_to(x + k * 130 + 40, y + 16)
        ctx.line_to(x + k * 130 + 40, y + 90)
        ctx.stroke()
    ctx.move_to(x - hw, y + 90)
    ctx.line_to(x + hw, y + 90)
    ctx.stroke()


def beads(ctx, x, y, s, tg):
    """Fog beading on Whisker's whiskers."""
    hs = s * W_PAL['head']
    hx, hy = x, y - 205 * s
    ny = hy + 22 * hs
    L = W_PAL.get('whisker_len', 70) * hs
    for side in (-1, 1):
        for k, ang in enumerate((-0.12, 0.02, 0.16)):
            x0, y0 = hx + side * 22 * hs, ny + 6 * hs + k * 3 * hs
            for j, u in enumerate((0.45, 0.72, 0.97)):
                if (j + k) % 2 and u < 0.9:
                    continue
                bx = x0 + side * L * u
                by = y0 + ang * L * (0.3 * u + 1.1 * u * u) + 6 * hs * u * u
                tw = 0.6 + 0.4 * math.sin(tg * 2.5 + k * 2 + j + side)
                ctx.arc(bx, by, 4.2 * hs, 0, 6.3)
                setc(ctx, (0.92, 0.97, 1.0, 0.95))
                ctx.fill()
                ctx.arc(bx - 1.2 * hs, by - 1.2 * hs, 1.6 * hs, 0, 6.3)
                setc(ctx, (1, 1, 1, tw))
                ctx.fill()


def ripples(ctx, x, y, amp, tg, up=True, col=(1, 1, 1)):
    if amp <= 0.02:
        return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(4):
        ph = (tg * 0.55 + k / 4) % 1
        r = 110 + ph * 640
        a = amp * (1 - ph) ** 1.5 * 0.42
        c = -math.pi / 2 if up else math.pi / 2
        ctx.new_sub_path()
        ctx.arc(x, y, r, c - 0.55, c + 0.55)
        setc(ctx, (*col, a))
        ctx.set_line_width(7)
        ctx.stroke()


def set_fogworld(ctx, ep, s, tl, tg, tiger=None, whisker=None, wisp=1.0, tvis=0.93, wvis=0.9, rip=1.0):
    fog_base(ctx)
    holes = []
    if tiger:
        t = RD(tiger, tl, s.dur)
        x, y = t.pop('at')
        sc = t.pop('s', 0.9)
        sh = t.pop('shake', 0.0)
        r = t.pop('r', 430 * sc)
        parapet_slab(ctx, x, y)
        jx = math.sin(tg * 47) * 2.2 * sh * sc
        draw_cat(ctx, ep, tg, 'tiger', 'sit', x + jx, y - 22, sc, **t)
        holes.append((x, y - 150 * sc, r, tvis))
    if whisker:
        w = RD(whisker, tl, s.dur)
        x, y = w.pop('at')
        sc = w.pop('s', 0.9)
        r = w.pop('r', 400 * sc)
        dew = w.pop('beads', 1)
        cobbles(ctx, x - 520, y - 70, x + 520, y + 190)
        ctx.set_source(rad_grad(x + 60, y - 260 * sc, 10, 520 * sc, [(0, (1, 0.82, 0.5, 0.30)), (1, (1, 0.8, 0.5, 0))]))
        ctx.arc(x + 60, y - 260 * sc, 520 * sc, 0, 6.3)
        ctx.fill()
        draw_cat(ctx, ep, tg, 'whisker', 'sit', x, y, sc, **w)
        if dew:
            beads(ctx, x, y, sc, tg)
        holes.append((x, y - 130 * sc, r, wvis))
    fog_paint(ctx, 0.985, holes)
    if rip:
        if whisker:
            wx, wy = whisker['at']
            ripples(ctx, wx, wy - 200 * V(whisker.get('s', 0.9), tl, s.dur), voice_env(ep, 'whisker', tg) * rip, tg, up=True,
                    col=(1.0, 0.95, 0.85))
        if tiger:
            tx_, ty_ = tiger['at']
            ripples(ctx, tx_, ty_ - 120, voice_env(ep, 'tiger', tg) * rip * 0.8, tg, up=False)
    wisps(ctx, tg, wisp, seed=11)


# ------------------------------------------------------------------ set: the paw going down into the white
LEDGE_Y = 1290


def ledge_close(ctx):
    # wall below
    ctx.rectangle(-200, LEDGE_Y + 190, W + 400, 800)
    setc(ctx, '#8a5444')
    ctx.fill()
    rnd = random.Random(4)
    for r_ in range(6):
        y = LEDGE_Y + 196 + r_ * 96
        x = -260 + (r_ % 2) * 130
        while x < W + 200:
            rrect(ctx, x + 5, y + 5, 250, 86, 6)
            setc(ctx, mix('#a8644c', '#8e4f40', rnd.random()))
            ctx.fill()
            x += 260
    ctx.rectangle(-200, LEDGE_Y + 190, W + 400, 70)
    ctx.set_source(lin_grad(0, LEDGE_Y + 190, 0, LEDGE_Y + 260, [(0, (0.15, 0.08, 0.1, 0.55)), (1, (0.15, 0.08, 0.1, 0))]))
    ctx.fill()
    # ledge blocks: front face and top face
    x = -335
    i = 0
    while x < W + 200:
        col = mix('#c08e72', '#b07c64', rnd.random())
        ctx.rectangle(x, LEDGE_Y + 60, 250, 132)
        fill_stroke(ctx, col, 5)
        poly(ctx, [(x, LEDGE_Y + 60), (x + 250, LEDGE_Y + 60), (x + 250 - (x + 250 - 540) * 0.08, LEDGE_Y), (x - (x - 540) * 0.08, LEDGE_Y)])
        fill_stroke(ctx, mix('#e2c0a2', '#d6b092', rnd.random()), 5)
        if i == 3:      # the third brick from the corner, with its crack
            setc(ctx, (0.2, 0.1, 0.08))
            ctx.set_line_width(6)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.move_to(x + 150, LEDGE_Y + 2)
            for dx, dy in ((132, 34), (150, 62), (124, 96), (146, 128), (120, 160), (132, 190)):
                ctx.line_to(x + dx, LEDGE_Y + dy)
            ctx.stroke()
            ctx.set_line_width(3)
            ctx.move_to(x + 124, LEDGE_Y + 96)
            ctx.line_to(x + 92, LEDGE_Y + 112)
            ctx.line_to(x + 84, LEDGE_Y + 136)
            ctx.stroke()
        x += 250
        i += 1
    # a little moss
    for k in range(9):
        ellipse(ctx, 200 + k * 97 + rnd.uniform(-30, 30), LEDGE_Y + 58, rnd.uniform(10, 26), 5)
        setc(ctx, (0.42, 0.5, 0.3, 0.7))
        ctx.fill()


def set_paw(ctx, ep, s, tl, tg, depth=0.0, reveal=0.0, tremble=1.0, wisp=1.0):
    fog_base(ctx)
    P = T_PAL
    if reveal > 0.01:
        ledge_close(ctx)
    tip = lerp(540, LEDGE_Y + 28, depth)
    landed = smooth((depth - 0.985) / 0.015)
    jx = math.sin(tg * 43) * 4 * tremble * (1 - landed) + math.sin(tg * 1.7) * 6 * (1 - landed)
    cx = 470 + jx
    lw_ = 82
    # leg
    ctx.move_to(cx - lw_ - 30, -60)
    ctx.curve_to(cx - lw_ - 12, tip - 600, cx - lw_, tip - 300, cx - lw_, tip - 70)
    ctx.line_to(cx + lw_, tip - 70)
    ctx.curve_to(cx + lw_, tip - 300, cx + lw_ + 12, tip - 600, cx + lw_ + 30, -60)
    ctx.close_path()
    path = ctx.copy_path()
    setc(ctx, P['body'])
    ctx.fill()
    ctx.save()
    ctx.append_path(path)
    ctx.clip()
    setc(ctx, P['shade'])
    ctx.rectangle(cx + 30, -60, 200, tip + 100)
    ctx.fill()
    setc(ctx, P['stripe'])
    ctx.set_line_width(20)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(9):
        yy = tip - 210 - k * 118
        ctx.move_to(cx - lw_ - 20, yy)
        ctx.curve_to(cx - 40, yy + 26, cx - 10, yy + 30, cx + 6, yy + 8)
        ctx.stroke()
        ctx.move_to(cx + lw_ + 20, yy + 50)
        ctx.curve_to(cx + 50, yy + 76, cx + 30, yy + 78, cx + 14, yy + 60)
        ctx.stroke()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, P['line'])
    ctx.set_line_width(7)
    ctx.stroke()
    # paw
    sq = landed * 0.14
    ellipse(ctx, cx, tip - 58 + sq * 30, 112 * (1 + sq), 64 * (1 - sq))
    fill_stroke(ctx, P['white'], 7, P['line'])
    setc(ctx, P['line'])
    ctx.set_line_width(5)
    for k in (-1, 1):
        ctx.move_to(cx + k * 36, tip - 34)
        ctx.line_to(cx + k * 38, tip - 2 + sq * 20)
        ctx.stroke()
    holes = [(cx, tip - 90, 330, 0.95), (cx, tip - 420, 300, 0.6), (cx, tip - 760, 280, 0.25)]
    if reveal > 0.01:
        holes.append((520, LEDGE_Y + 110, 60 + reveal * 800, min(1.0, reveal * 1.6) * 0.97))
    fog_paint(ctx, 0.985, holes)
    wisps(ctx, tg, wisp, seed=21)


# ------------------------------------------------------------------ set: the cinema wall, top to bottom
WX0, WX1, WY1 = -340, 1420, 3040
SS = 1.4
ROOF_TOP = 350
GROUND = 2620
#          roof        ledge       bracket      awning       sill         crate        ground
PERCH = [(300, 350), (395, 748), (840, 1122), (400, 1596), (712, 2030), (470, 2440), (690, 2652)]
HOLES = [(300, 420, 330), (395, 800, 310), (840, 1150, 250), (400, 1680, 330), (712, 1950, 320), (470, 2530, 270),
         (800, 2640, 520)]
TS_WALL = 0.62
_wall_surf = None


def wall_static():
    global _wall_surf
    if _wall_surf is not None:
        return _wall_surf
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, int((WX1 - WX0) * SS), int(WY1 * SS))
    ctx = cairo.Context(surf)
    ctx.scale(SS, SS)
    ctx.translate(-WX0, 0)
    rnd = random.Random(27)
    # brick wall
    ctx.rectangle(WX0, ROOF_TOP + 30, WX1 - WX0, GROUND - ROOF_TOP - 30)
    setc(ctx, '#6c4438')
    ctx.fill()
    row = 0
    y = ROOF_TOP + 34
    while y < GROUND:
        x = WX0 - (row % 2) * 62 - 10
        while x < WX1:
            rrect(ctx, x + 2, y + 2, 120, 41, 3)
            c = mix('#b06a4e', '#8f5242', rnd.random())
            if rnd.random() < 0.08:
                c = mix(c, '#d9a070', 0.5)
            setc(ctx, c)
            ctx.fill()
            x += 124
        y += 45
        row += 1
    for _ in range(14):     # plaster patches and stains
        px, py = rnd.uniform(WX0, WX1), rnd.uniform(ROOF_TOP + 80, GROUND - 100)
        ctx.save()
        ctx.translate(px, py)
        ctx.scale(rnd.uniform(60, 170), rnd.uniform(40, 120))
        ctx.set_source(rad_grad(0, 0, 0.3, 1, [(0, (0.86, 0.72, 0.6, 0.55)), (1, (0.86, 0.72, 0.6, 0))]))
        ctx.arc(0, 0, 1, 0, 6.3)
        ctx.fill()
        ctx.restore()
    # faded hand-painted film poster panel
    rrect(ctx, 930, 1420, 330, 440, 8)
    setc(ctx, (0.92, 0.82, 0.6, 0.55))
    ctx.fill()
    ctx.set_source(rad_grad(1095, 1580, 10, 120, [(0, (0.85, 0.35, 0.3, 0.55)), (1, (0.85, 0.35, 0.3, 0))]))
    ctx.arc(1095, 1580, 120, 0, 6.3)
    ctx.fill()
    for k in range(3):
        ctx.rectangle(970, 1740 + k * 30, 250 - k * 50, 12)
        setc(ctx, (0.3, 0.25, 0.4, 0.4))
        ctx.fill()
    # drainpipe
    px = 840
    ctx.rectangle(px - 17, ROOF_TOP + 20, 34, GROUND - ROOF_TOP - 20)
    ctx.set_source(lin_grad(px - 17, 0, px + 17, 0, [(0, '#4f5f66'), (0.4, '#9fb2b8'), (1, '#55656c')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    for yy in range(ROOF_TOP + 200, GROUND, 330):
        ctx.rectangle(px - 22, yy, 44, 18)
        fill_stroke(ctx, '#6f8088', 4)
    # the pipe bracket: a rusty iron plate with a strut
    by = PERCH[2][1]
    poly(ctx, [(px - 76, by + 14), (px - 18, by + 74), (px - 18, by + 54), (px - 60, by + 14)])
    fill_stroke(ctx, '#6e4638', 4)
    rrect(ctx, px - 92, by, 184, 16, 4)
    fill_stroke(ctx, '#9a5f44', 4)
    ctx.rectangle(px - 24, by + 14, 48, 22)
    fill_stroke(ctx, '#7a4c3c', 4)
    for q in (-70, 70):
        ctx.arc(px + q, by + 8, 4, 0, 6.3)
        setc(ctx, '#4a2e28')
        ctx.fill()
    # parapet cap
    ctx.rectangle(WX0, ROOF_TOP, WX1 - WX0, 44)
    fill_stroke(ctx, '#d2a88e', 4)
    ctx.rectangle(WX0, ROOF_TOP + 44, WX1 - WX0, 26)
    ctx.set_source(lin_grad(0, ROOF_TOP + 44, 0, ROOF_TOP + 70, [(0, (0.15, 0.08, 0.1, 0.5)), (1, (0.15, 0.08, 0.1, 0))]))
    ctx.fill()
    # the ledge (ends at x = 720); third block from its end is cracked
    ly = PERCH[1][1]
    ctx.rectangle(WX0, ly + 60, 720 - WX0, 46)
    ctx.set_source(lin_grad(0, ly + 60, 0, ly + 106, [(0, (0.15, 0.08, 0.1, 0.55)), (1, (0.15, 0.08, 0.1, 0))]))
    ctx.fill()
    x = 720
    i = 0
    while x > WX0:
        ctx.rectangle(x - 130, ly + 22, 130, 40)
        fill_stroke(ctx, mix('#b98a70', '#a8785f', rnd.random()), 4)
        ctx.rectangle(x - 130, ly, 130, 24)
        fill_stroke(ctx, mix('#e0bea0', '#d4ae90', rnd.random()), 4)
        if i == 2:
            setc(ctx, (0.2, 0.1, 0.08))
            ctx.set_line_width(4)
            ctx.move_to(x - 58, ly + 1)
            for dx, dy in ((-66, 14), (-56, 26), (-70, 40), (-60, 52), (-66, 62)):
                ctx.line_to(x + dx, ly + dy)
            ctx.stroke()
        x -= 130
        i += 1
    # window with the tin awning
    ay = PERCH[3][1]
    wx_, wy_, ww, wh = 250, ay + 70, 300, 300
    ctx.rectangle(wx_ - 14, wy_ - 14, ww + 28, wh + 28)
    fill_stroke(ctx, '#d9c3a2', 4)
    ctx.rectangle(wx_, wy_, ww, wh)
    fill_stroke(ctx, '#2f2a3c', 4)
    for q in range(2):
        ctx.rectangle(wx_ + q * ww / 2 + 6, wy_ + 6, ww / 2 - 12, wh - 12)
        fill_stroke(ctx, '#4f7d76', 4)
        for k in range(9):
            ctx.move_to(wx_ + q * ww / 2 + 16, wy_ + 26 + k * 30)
            ctx.rel_line_to(ww / 2 - 32, 0)
            setc(ctx, '#3a5f5a')
            ctx.set_line_width(5)
            ctx.stroke()
    poly(ctx, [(180, ay - 34), (620, ay - 34), (650, ay + 50), (150, ay + 50)])
    ctx.set_source(lin_grad(0, ay - 34, 0, ay + 50, [(0, '#7f9299'), (1, '#b7c6ca')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    for k in range(1, 16):
        u = k / 16
        ctx.move_to(lerp(180, 620, u), ay - 34)
        ctx.line_to(lerp(150, 650, u), ay + 50)
        setc(ctx, (0.3, 0.38, 0.42, 0.7))
        ctx.set_line_width(3)
        ctx.stroke()
    ctx.rectangle(150, ay + 50, 500, 10)
    fill_stroke(ctx, '#6c7d84', 3)
    for _ in range(10):
        ellipse(ctx, rnd.uniform(190, 610), rnd.uniform(ay - 20, ay + 40), rnd.uniform(6, 22), rnd.uniform(4, 9))
        setc(ctx, (0.6, 0.35, 0.2, 0.4))
        ctx.fill()
    # window with the sill
    sy = PERCH[4][1]
    wx_, wy_, ww, wh = 628, sy - 250, 170, 250
    ctx.rectangle(wx_ - 12, wy_ - 12, ww + 24, wh + 12)
    fill_stroke(ctx, '#d9c3a2', 4)
    ctx.rectangle(wx_, wy_, ww, wh)
    ctx.set_source(lin_grad(0, wy_, 0, wy_ + wh, [(0, '#ffd88a'), (1, '#f0a85a')]))
    ctx.fill_preserve()
    setc(ctx, LINE)
    ctx.set_line_width(4)
    ctx.stroke()
    ctx.move_to(wx_ + ww / 2, wy_)
    ctx.line_to(wx_ + ww / 2, wy_ + wh)
    ctx.move_to(wx_, wy_ + wh * 0.45)
    ctx.line_to(wx_ + ww, wy_ + wh * 0.45)
    ctx.stroke()
    poly(ctx, [(wx_ + 6, wy_ + 6), (wx_ + 60, wy_ + 6), (wx_ + 40, wy_ + wh * 0.7), (wx_ + 6, wy_ + wh * 0.8)])
    setc(ctx, (0.75, 0.3, 0.35, 0.75))
    ctx.fill()
    rrect(ctx, wx_ - 34, sy, ww + 68, 26, 4)
    fill_stroke(ctx, '#e0c6a8', 4)
    ctx.rectangle(wx_ - 30, sy + 26, ww + 60, 30)
    ctx.set_source(lin_grad(0, sy + 26, 0, sy + 56, [(0, (0.15, 0.08, 0.1, 0.5)), (1, (0.15, 0.08, 0.1, 0))]))
    ctx.fill()
    # door at street level
    ctx.rectangle(60, GROUND - 400, 230, 400)
    fill_stroke(ctx, '#d9c3a2', 4)
    ctx.rectangle(78, GROUND - 382, 194, 382)
    fill_stroke(ctx, '#3f6d74', 4)
    for q in (0, 1):
        rrect(ctx, 92 + q * 92, GROUND - 360, 76, 150, 6)
        fill_stroke(ctx, '#356068', 3)
        rrect(ctx, 92 + q * 92, GROUND - 190, 76, 160, 6)
        fill_stroke(ctx, '#356068', 3)
    # ground
    ctx.save()
    ctx.rectangle(WX0, GROUND, WX1 - WX0, WY1 - GROUND)
    ctx.clip()
    cobbles(ctx, WX0, GROUND, WX1, WY1, seed=6)
    ctx.restore()
    ctx.rectangle(WX0, GROUND, WX1 - WX0, 40)
    ctx.set_source(lin_grad(0, GROUND, 0, GROUND + 40, [(0, (0.12, 0.07, 0.1, 0.5)), (1, (0.12, 0.07, 0.1, 0))]))
    ctx.fill()
    # the wooden crate, and a few alley things
    crate(ctx, 380, GROUND + 22, 180, 200)
    crate(ctx, 566, GROUND + 14, 96, 92, '#b98a5a')
    drum(ctx, 1250, GROUND + 70, 0.9)
    dustbin(ctx, -120, GROUND + 60, 0.85)
    surf.flush()
    _wall_surf = surf
    return surf


def tiger_pose(u):
    """u: 0 on the roof .. 6 on the ground. Returns x, y, rot, face, head_down, squash, phase."""
    u = min(max(u, 0.0), len(PERCH) - 1)
    i = min(int(u), len(PERCH) - 2)
    f = u - i
    a, b = PERCH[i], PERCH[i + 1]
    face = 1 if b[0] >= a[0] else -1
    if f < 0.5:
        k = smooth(f / 0.5)
        return a[0] + face * 26 * k, a[1], face * 0.5 * k, face, 0.55 * k, 0.0, 0.0
    if f < 0.8:
        k = (f - 0.5) / 0.3
        x = lerp(a[0] + face * 26, b[0], smooth(k))
        y = lerp(a[1], b[1], k ** 1.7) - math.sin(k * math.pi) * 46
        return x, y, face * lerp(0.5, 0.0, smooth(k)), face, 0.55 * (1 - k), 0.0, 1.2 + k * 2.4
    k = (f - 0.8) / 0.2
    return b[0], b[1], 0.0, face, 0.25 * (1 - k), math.sin(k * math.pi) * 0.13, 0.0


def hole_strength(j, u, trail):
    if j == 0:
        ap = 1.0
    else:
        ap = smooth((u - (j - 1 + 0.70)) / 0.12)
    fd = lerp(1.0, trail, smooth((u - j - 0.45) / 0.9))
    return ap * fd * 0.95


def set_wall(ctx, ep, s, tl, tg, u=0.0, fog=1.0, trail=0.45, tiger='path', whisker=None, morning=0.0, wisp=1.0,
             extra=(), sun=0.0):
    # sky behind the roof line
    ctx.save()
    ctx.identity_matrix()
    if morning:
        ctx.set_source(lin_grad(0, 0, 0, H, [(0, '#8fc0e6'), (0.5, '#d6ecf4'), (1, '#fff2d2')]))
    else:
        ctx.set_source(lin_grad(0, 0, 0, H, [(0, '#4a4470'), (1, '#9a8aa0')]))
    ctx.paint()
    ctx.restore()
    surf = wall_static()
    ctx.save()
    ctx.translate(WX0, 0)
    ctx.scale(1 / SS, 1 / SS)
    ctx.set_source_surface(surf, 0, 0)
    ctx.get_source().set_filter(cairo.FILTER_BILINEAR)
    ctx.paint()
    ctx.restore()
    if not morning:      # dusk grade over the wall
        ctx.rectangle(WX0, 0, WX1 - WX0, WY1)
        setc(ctx, (0.25, 0.2, 0.42, 0.22))
        ctx.fill()
    if sun:
        ctx.set_source(rad_grad(380, 560, 40, 900, [(0, (1, 0.9, 0.55, 0.42 * sun)), (1, (1, 0.85, 0.5, 0))]))
        ctx.arc(380, 560, 900, 0, 6.3)
        ctx.fill()
    holes = [(hx, hy, hr, hole_strength(j, u, trail)) for j, (hx, hy, hr) in enumerate(HOLES)]
    if whisker:
        w = RD(whisker, tl, s.dur)
        x, y = w.pop('at')
        sc = w.pop('s', 0.9)
        dew = w.pop('beads', 1)
        vis = w.pop('vis', 0.9)
        ctx.set_source(rad_grad(x - 40, y - 330, 10, 560, [(0, (1, 0.82, 0.5, 0.26)), (1, (1, 0.8, 0.5, 0))]))
        ctx.arc(x - 40, y - 330, 560, 0, 6.3)
        ctx.fill()
        draw_cat(ctx, ep, tg, 'whisker', w.pop('pose', 'sit'), x, y, sc, **w)
        if dew:
            beads(ctx, x, y, sc, tg)
        holes.append((x, y - 130 * sc, 380 * sc, vis))
    if tiger == 'path':
        x, y, rot, face, hd, sq, ph = tiger_pose(u)
        sc = TS_WALL
        ctx.save()
        ctx.translate(x, y)
        ctx.scale(1 + sq, 1 - sq)
        ctx.translate(-x, -y)
        draw_cat(ctx, ep, tg, 'tiger', 'walk', x, y, sc, rot=rot, pivot=(x - face * 55 * sc, y), phase=ph, face=face,
                 head_down=hd, tail_up=0.55 + 0.3 * math.sin(tg * 1.1), run=1 if ph else 0)
        ctx.restore()
        holes.append((x + face * 20, y - 80, 250, 0.93))
    elif tiger:
        t = RD(tiger, tl, s.dur)
        x, y = t.pop('at')
        sc = t.pop('s', TS_WALL)
        pose = t.pop('pose', 'sit')
        vis = t.pop('vis', 0.93)
        sh = t.pop('shake', 0.0)
        draw_cat(ctx, ep, tg, 'tiger', pose, x + math.sin(tg * 47) * 2 * sh, y, sc, **t)
        holes.append((x, y - 90, 260, vis))
    holes += list(extra)
    fog_paint(ctx, 0.985 * fog, holes)
    wisps(ctx, tg, wisp * (0.25 + 0.75 * fog), seed=31)


# ------------------------------------------------------------------ helpers for timing
def L_at(lid, shot):
    return EP.L[lid]['at'] - shot.start


def u_descent(tl, d):
    u = 1.0
    for j, lid in ((2, 'n9a'), (3, 'n9b'), (4, 'n9c'), (5, 'n9d')):
        land = L_at(lid, SH_DESC) + 0.30
        k = (tl - (land - 1.2)) / 1.5
        if k > 0:
            u = (j - 1) + min(k, 1.0)
    return u


def cam_descent(tl, d):
    ys = [tiger_pose(u_descent(tl + q * 0.14, d))[1] for q in range(-4, 5)]
    return (560, sum(ys) / len(ys) + 40, 1.3)


def u_held(tl, d):
    land = L_at('n10', SH_HELD) + EP.L['n10']['dur'] - 1.5
    return 5.0 + min(max((tl - (land - 1.2)) / 1.5, 0), 1)


def brick_hit():
    return L_at('n8', SH_BRICK) + 0.02


# ------------------------------------------------------------------ shots
DUSK = (0.98, 0.98, 1.04)
T_AT, W_AT = (540, 1030), (540, 1650)

EP.shot('cold1', lines=['co1', 'co2'], pre=0.6, gap=0.4, post=0.4, set=set_fogworld, music='calm', tint=DUSK, cam=move((540, 860, 1.7), (540, 880, 2.1)),
        tiger=dict(at=T_AT, s=0.9, look=lambda tl, d: (0.7 * math.sin(tl * 1.3), 0.2) if tl < d - 2.6 else (0.0, 0.9), brows=0.8, mood='alert', shake=0.6, tail=1.0), sfx=[(0.3, 'wind:7')])
EP.shot('cliffhanger', lines=['co3'], pre=0.4, post=1.0, set=set_fogworld, music='tension', tint=DUSK, cam=move((540, 880, 2.0), (540, 980, 1.0)),
        tiger=dict(at=T_AT, s=0.9, look=(0.0, 0.7), brows=1.0, mood='alert', shake=0.8, tail=1.0), sfx=[(0.5, 'wind:6')])
intro_slot(EP, puddle_on=False)

EP.shot('title', set=set_roof, music='intro', tint=(1.02, 0.98, 0.96), cam=move((540, 1010, 1.06), (540, 960, 1.0)),
        fog=0.0, sfx=[(1.0, 'wind:6')])
EP.shot('fog_in', lines=['n1'], pre=0.3, post=0.4, set=set_roof, music='calm', tint=(1.02, 0.98, 0.96),
        cam=move((540, 960, 1.0), (560, 1000, 1.12)), fog=ease(0.0, 0.42), sfx=[(0.2, 'wind:7')])
EP.shot('watch', lines=['n2'], pre=0.2, post=0.3, set=set_roof, tint=(1.0, 0.98, 0.99),
        cam=move((600, 1150, 1.5), (640, 1230, 1.9)), fog=ease(0.42, 0.52))
EP.shot('gone', lines=['n3'], pre=0.3, post=0.5, set=set_roof, music='tension', tint=DUSK,
        cam=move((620, 1200, 1.7), (540, 1300, 2.0)), fog=ease(0.52, 1.0, 0.5, 8.2),
        tx=ease(640, 520, 0.4, 2.4), tface=lambda tl, d: -1 if tl > 0.3 else 1, twalk=lambda tl, d: 1 if 0.4 < tl < 2.4 else 0,
        thead=ease(0.0, 0.6, 6.0, 8.0), sfx=[(2.5, 'wind:7')])
EP.shot('call', lines=['t1'], pre=0.6, gap=0.2, post=0.2, set=set_fogworld, fade=True, music='tension', tint=DUSK,
        cam=move((540, 860, 1.9), (540, 880, 2.1)),
        tiger=dict(at=T_AT, s=0.9, look=(0.0, 0.9), brows=1.0, mood='alert', shake=1.0, head_dy=8))
EP.shot('here', lines=['w1'], pre=2.0, post=0.9, set=set_fogworld, music='wise', tint=DUSK,
        cam=move((540, 900, 1.9), (540, 1500, 1.5), 0.1, 2.0), wvis=ease(0.0, 0.9, 0.4, 2.2),
        tiger=dict(at=T_AT, s=0.9, look=(0.0, 0.9), brows=1.0, mood='alert', shake=0.6),
        whisker=dict(at=W_AT, s=0.95, look=(0.0, -0.9), smile=0.5, eye=0.75), sfx=[(1.2, 'chime1')])
EP.shot('cant', lines=['t2'], pre=0.2, post=0.2, set=set_fogworld, tint=DUSK, cam=move((540, 880, 2.0), (540, 900, 1.8)),
        tiger=dict(at=T_AT, s=0.9, look=(0.0, 0.9), brows=1.0, mood='alert', shake=1.0,
                   head_dx=lambda tl, d: math.sin(tl * 2.2) * 10))
BOTH = lambda a=1.0, b=1.0: move((540, 1150, a), (540, 1170, b))
F_T = lambda **k: dict(dict(at=T_AT, s=0.9, look=(0.0, 0.9), mood='alert', shake=0.4), **k)
F_W = lambda **k: dict(dict(at=W_AT, s=0.95, look=(0.0, -0.9), eye=0.8), **k)
ctf = lambda a=1.8, b=2.1: move((540, 880, a), (540, 885, b))
cwf = lambda a=1.5, b=1.8: move((540, 1500, a), (540, 1500, b))
EP.shot('hear', lines=['w2', 't3', 'w3'], pre=0.3, gap=0.3, post=0.5, set=set_fogworld, music='calm', tint=DUSK, cam=BOTH(),
        tiger=F_T(brows=ease(1.0, 0.4), shake=ease(0.8, 0.2)), whisker=F_W(smile=0.6))
EP.shot('ledge', lines=['w3b', 't4'], pre=0.2, gap=0.4, post=0.4, set=set_fogworld, tint=DUSK, cam=ctf(1.6, 1.9),
        tiger=F_T(brows=0.3, look=lambda tl, d: (0.0, 0.9) if tl < d * 0.5 else (0.4, -0.4), tilt=lambda tl, d: 0.12 * smooth((tl - 4) / 1.5)))
EP.shot('eat_a_ledge', lines=['w4'], pre=0.2, post=0.6, set=set_fogworld, music='wise', tint=DUSK, cam=cwf(), whisker=F_W(smile=0.9))
EP.shot('paw1', lines=['n5'], pre=0.2, post=0.3, set=set_paw, music='tension', tint=DUSK,
        cam=move((540, 900, 1.0), (540, 960, 1.06)),
        depth=lambda tl, d: 0.72 * smooth((tl - 0.2) / 2.6) * (1 - smooth((tl - 5.6) / 0.35)) - 0.9 * smooth((tl - 5.6) / 0.4),
        tremble=ease(0.5, 2.2, 0, 5.5), sfx=[(5.6, 'whoosh')])
EP.shot('doubt', lines=['t5'], pre=0.2, post=0.4, set=set_fogworld, tint=DUSK, cam=ctf(1.9, 2.3),
        tiger=F_T(brows=1.0, shake=1.4, fur_spiky=1.0, look=lambda tl, d: (0.0, 0.9) if tl < 3 else (0.0, 0.1), smile=-1.4))
EP.shot('me_too', lines=['w5', 't5b'], pre=0.4, gap=0.3, post=0.4, set=set_fogworld, music='wise', tint=DUSK, cam=BOTH(1.05, 1.0),
        tiger=F_T(brows=ease(1.0, 0.2, 4, 6), shake=0.5), whisker=F_W(smile=0.3, brows=-0.7))
EP.shot('together', lines=['w5b'], pre=0.3, post=0.7, set=set_fogworld, tint=DUSK, cam=cwf(1.6, 1.95), whisker=F_W(smile=0.9, brows=-0.3))
EP.shot('memory', lines=['n6'], pre=0.3, post=0.4, set=set_wall, music='calm', tint=(1.1, 1.0, 0.84), fade=True,
        cam=move((250, 700, 1.5), (330, 730, 2.3)), u=1.0, sun=1.0, wisp=0.3, morning=1,
        extra=[(330, 740, 900, 1.0)],
        tiger=dict(at=lambda tl, d: (lerp(-60, 250, min(tl / 7.0, 1)), 748), pose='walk', face=1,
                   phase=lambda tl, d: tl * 7 if tl < 7.0 else 0, tail_up=1.0, vis=1.0),
        sfx=[(0.4, 'chime0'), (1.0, 'chime2')])
SH_LOWER = EP.shot('lower', lines=['n7'], pre=0.3, post=0.0, set=set_paw, music='tension', tint=DUSK, fade=True,
                   cam=move((540, 900, 1.0), (540, 1000, 1.1)), depth=ease(0.0, 0.9), tremble=ease(0.6, 1.8))
SH_BRICK = EP.shot('brick', lines=['n8', 't5c'], pre=0.3, gap=0.6, post=1.0, set=set_paw, music='reveal', tint=(1.0, 0.99, 1.0),
                   cam=move((540, 1000, 1.1), (540, 1080, 1.0)),
                   depth=lambda tl, d: lerp(0.9, 1.0, smooth(tl / max(brick_hit(), 0.1))),
                   reveal=lambda tl, d: smooth((tl - brick_hit()) / 1.6),
                   tremble=lambda tl, d: 1.8 * (1 - smooth(tl / max(brick_hit(), 0.1))))
SH_DESC = EP.shot('descent', lines=['n9a', 'n9b', 'n9c', 'n9d'], pre=0.9, gap=0.25, post=0.5, set=set_wall,
                  music='playful', tint=DUSK, cam=FnCam(cam_descent), u=u_descent, trail=0.5)
SH_HELD = EP.shot('held', lines=['n10'], pre=0.3, post=0.9, set=set_wall, music='reveal', tint=DUSK,
                  cam=move((540, 1560, 0.72), (540, 1520, 0.665)), u=u_held, trail=0.85, wisp=0.7,
                  whisker=dict(at=(960, 2668), s=0.9, look=(-0.5, -0.6), smile=0.6, eye=0.75, vis=0.85))
EP.shot('bottom', lines=['t6', 'w6', 't6b', 'w6b'], pre=0.4, gap=0.4, post=0.8, set=set_wall, music='wise', tint=DUSK,
        cam=move((820, 2470, 1.45), (840, 2490, 1.62)), u=6.0, trail=1.0, wisp=0.6,
        tiger=dict(at=(690, 2668), s=0.64, look=(0.8, -0.35), brows=ease(0.4, -0.2), smile=ease(0, 1.0, 3, 6),
                   mouth=lambda tl, d: 0.5 * abs(math.sin(tl * 6)) * (1 - smooth((tl - 0.2) / 0.9)), tail=1.0),
        whisker=dict(at=(960, 2668), s=0.9, look=(-0.7, 0.15), smile=0.8, eye=0.7))
EP.shot('lifted', lines=['n11'], pre=0.5, post=0.6, set=set_wall, music='morning', tint=(1.0, 1.0, 1.0), fade=True,
        cam=move((540, 1520, 0.665), (540, 1560, 0.72)), u=6.0, trail=1.0, morning=1, tiger=None,
        fog=ease(1.0, 0.0, 0.3, 4.6), sun=ease(0.0, 0.8, 2.0, 6.0), sfx=[(1.2, 'chime0'), (2.0, 'chime2'), (2.8, 'chime4')])
MORN = dict(tod='morning', rain=False, mud=0.1, rays=0.5, puddle_on=False)
M_AT, T_M = (620, 1800), (775, 1800)
EP.shot('morning', lines=['m1', 't7'], pre=0.6, gap=0.3, post=4.2, fade=True, music='home', **MORN,
        cam=move((580, 1600, 1.6), (590, 1610, 1.8)),
        actors=[Actor('whisker', 'curl', at=SPOTS['CARD'], eye=0.5, eye_open_r=0.0, smile=1, look=(0.8, 0)),
                Actor('mithu', 'sit', at=M_AT, look=(0.8, -0.1), brows=-0.6, mood='alert', tilt=-0.1),
                Actor('tiger', 'sit', at=T_M, look=lambda tl, d: (-0.8, 0.1) if tl < d - 8.5 else EYES if tl < d - 4 else (-0.9, 0.0), smile=ease(0.2, 1.0), brows=-0.3)])
story_end(EP, 't7')
EP.shot('end', lines=['w7'], pre=0.8, post=3.5, music='wise', **MORN, cam=move((560, 1080, 1.1), (540, 980, 1.0)),
        actors=[Actor('whisker', 'curl', at=SPOTS['CARD'], eye=0.6, eye_open_r=0.6, head_lift=0.2, smile=1),
                Actor('mithu', 'sit', at=M_AT, look=(0.8, -0.1), smile=1),
                Actor('tiger', 'sit', at=T_M, look=(-0.6, -0.3), smile=1)])


def _late_sfx(ep):
    SH_BRICK.sfx += [(brick_hit(), 'pat'), (brick_hit() + 0.05, 'chime3'), (brick_hit() + 0.5, 'chime4')]
    for lid, snd, ch in (('n9a', 'pat', 'chime1'), ('n9b', 'tink', 'chime2'), ('n9c', 'pat', 'chime3'), ('n9d', 'thud', 'chime4')):
        t = L_at(lid, SH_DESC) + 0.30
        SH_DESC.sfx += [(t, snd), (t + 0.05, ch)]
    t = L_at('n10', SH_HELD) + ep.L['n10']['dur'] - 1.5
    SH_HELD.sfx += [(t, 'pat')]


_build = EP.build


def _build2():
    ep = _build()
    if not getattr(ep, '_late', False):
        _late_sfx(ep)
        ep._late = True
    return ep


EP.build = _build2

# the 2:59 download copy
from whisker import rules  # noqa: E402
rules.reel_cut(EP, shots=('hear', 'memory', 'eat_a_ledge', 'watch'), lines=('t6b',), hold={'morning': 2.2, 'end': 1.8})
