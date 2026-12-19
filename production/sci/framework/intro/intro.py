"""The Ways of Science: 5-second series intro (Kunal 2026-12-19). 5.5 s, 24 fps, 1080x1920.

    python3 intro/intro.py out/intro            # frames -> out/intro/intro_silent.mp4 (+ intro.mp4 if music is there)

Beats:
  0.0-0.9  a big '?' bounces in on a sunburst, wobbles, then pops (on the music's beat at 0.91 s)
  0.9-1.8  science doodles burst out of the pop (atom, magnet, leaf, drop, star, magnifier, rainbow, bulb)
  1.3-2.4  Mili and Gappu jump up from the bottom, Dabba rolls in, Chipku drops from the top
  2.2-3.4  'The Ways of' + 'SCIENCE' stamp in, letter by letter
  3.7-5.0  final chord (HIT): everyone cheers, letters wave, sparkles
  5.05-5.5 white flash wipe into the episode
"""
import math, os, sys, subprocess
import numpy as np
import cairo

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from sci.art import hexc, setc  # noqa: E402
from sci.sets import smooth, lerp  # noqa: E402
from sci.people import PEOPLE, person  # noqa: E402
from sci import joshi  # noqa: E402

W, H, FPS = 1080, 1920, 24
DUR = 5.5
N = int(DUR * FPS)
HIT = 3.73       # the music's final chord: everyone cheers
MUSIC = os.path.join(HERE, 'music.mp3')   # ElevenLabs Music take A (2026-12-19), see intro/README.md
CX = 540


def clamp(v, a=0.0, b=1.0):
    return max(a, min(b, v))


def k(t, t0, t1):
    return clamp((t - t0) / (t1 - t0))


def back_out(x, s=1.9):
    x = clamp(x) - 1
    return 1 + x * x * ((s + 1) * x + s)


def elastic(x):
    x = clamp(x)
    if x in (0, 1):
        return x
    return 2 ** (-10 * x) * math.sin((x * 10 - 0.75) * 2 * math.pi / 3) + 1


# ------------------------------------------------------------------ background
def background(ctx, t):
    g = cairo.RadialGradient(CX, 760, 60, CX, 760, 1400)
    g.add_color_stop_rgb(0, *hexc('#fff6c9')[:3])
    g.add_color_stop_rgb(0.45, *hexc('#ffc14d')[:3])
    g.add_color_stop_rgb(1, *hexc('#f27a2c')[:3])
    ctx.set_source(g)
    ctx.paint()
    # turning sun rays
    ctx.save()
    ctx.translate(CX, 760)
    ctx.rotate(t * 0.35)
    n = 18
    for i in range(n):
        a0 = i * 2 * math.pi / n
        ctx.move_to(0, 0)
        ctx.arc(0, 0, 1700, a0, a0 + math.pi / n)
        ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.16)
    ctx.fill()
    ctx.restore()
    # soft floor glow where the cast stands
    g = cairo.LinearGradient(0, 1450, 0, 1920)
    g.add_color_stop_rgba(0, 0.55, 0.85, 0.75, 0)
    g.add_color_stop_rgba(1, 0.30, 0.66, 0.58, 0.55)
    ctx.set_source(g)
    ctx.rectangle(0, 1450, W, 470)
    ctx.fill()


# ------------------------------------------------------------------ doodles
INK = '#2b2440'


def _line(ctx, lw, col=INK):
    setc(ctx, col)
    ctx.set_line_width(lw)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)


def badge(ctx, x, y, r, col):
    ctx.arc(x, y, r, 0, 2 * math.pi)
    setc(ctx, col)
    ctx.fill_preserve()
    _line(ctx, r * 0.09, '#ffffff')
    ctx.stroke()


def icon(ctx, name, x, y, r, t):
    lw = r * 0.13
    if name == 'atom':
        badge(ctx, x, y, r, '#5b6cff')
        _line(ctx, lw, '#ffffff')
        for a in (0, math.pi / 3, -math.pi / 3):
            ctx.save(); ctx.translate(x, y); ctx.rotate(a + t * 1.5); ctx.scale(1, 0.36)
            ctx.arc(0, 0, r * 0.68, 0, 2 * math.pi); ctx.restore(); ctx.stroke()
        ctx.arc(x, y, r * 0.14, 0, 2 * math.pi); setc(ctx, '#ffe15a'); ctx.fill()
    elif name == 'magnet':
        badge(ctx, x, y, r, '#ff5a6a')
        _line(ctx, r * 0.3, '#ffffff')
        ctx.arc(x, y - r * 0.05, r * 0.38, math.pi, 2 * math.pi)
        ctx.move_to(x - r * 0.38, y - r * 0.05); ctx.line_to(x - r * 0.38, y + r * 0.42)
        ctx.move_to(x + r * 0.38, y - r * 0.05); ctx.line_to(x + r * 0.38, y + r * 0.42)
        ctx.stroke()
        _line(ctx, r * 0.3, '#c9d2e8')
        ctx.move_to(x - r * 0.38, y + r * 0.3); ctx.line_to(x - r * 0.38, y + r * 0.45)
        ctx.move_to(x + r * 0.38, y + r * 0.3); ctx.line_to(x + r * 0.38, y + r * 0.45)
        ctx.stroke()
    elif name == 'leaf':
        badge(ctx, x, y, r, '#33b56b')
        ctx.move_to(x - r * 0.5, y + r * 0.5)
        ctx.curve_to(x - r * 0.6, y - r * 0.4, x + r * 0.2, y - r * 0.7, x + r * 0.55, y - r * 0.55)
        ctx.curve_to(x + r * 0.5, y + r * 0.1, x - r * 0.1, y + r * 0.6, x - r * 0.5, y + r * 0.5)
        setc(ctx, '#c8f7a0'); ctx.fill()
        _line(ctx, lw * 0.8, '#1f7a46')
        ctx.move_to(x - r * 0.5, y + r * 0.5); ctx.line_to(x + r * 0.35, y - r * 0.38); ctx.stroke()
    elif name == 'drop':
        badge(ctx, x, y, r, '#2fb3e8')
        ctx.move_to(x, y - r * 0.6)
        ctx.curve_to(x + r * 0.2, y - r * 0.25, x + r * 0.45, y, x + r * 0.45, y + r * 0.2)
        ctx.arc(x, y + r * 0.2, r * 0.45, 0, math.pi)
        ctx.curve_to(x - r * 0.45, y, x - r * 0.2, y - r * 0.25, x, y - r * 0.6)
        setc(ctx, '#ffffff'); ctx.fill()
        ctx.arc(x - r * 0.16, y + r * 0.18, r * 0.1, 0, 2 * math.pi); setc(ctx, '#bfe9ff'); ctx.fill()
    elif name == 'star':
        badge(ctx, x, y, r, '#8a4fd8')
        pts = []
        for i in range(10):
            rr = r * (0.6 if i % 2 == 0 else 0.26)
            a = -math.pi / 2 + i * math.pi / 5
            pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
        ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.close_path(); setc(ctx, '#ffe15a'); ctx.fill()
    elif name == 'lens':
        badge(ctx, x, y, r, '#ff9a2e')
        _line(ctx, r * 0.18, '#ffffff')
        ctx.move_to(x + r * 0.12, y + r * 0.12); ctx.line_to(x + r * 0.52, y + r * 0.52); ctx.stroke()
        _line(ctx, r * 0.12, '#ffffff')
        ctx.arc(x - r * 0.12, y - r * 0.12, r * 0.34, 0, 2 * math.pi)
        ctx.set_source_rgba(0.8, 0.95, 1, 0.7); ctx.fill_preserve(); setc(ctx, '#ffffff'); ctx.stroke()
    elif name == 'bulb':
        badge(ctx, x, y, r, '#ffb81c')
        ctx.arc(x, y - r * 0.12, r * 0.38, math.pi * 0.8, math.pi * 2.2)
        ctx.line_to(x + r * 0.17, y + r * 0.32); ctx.line_to(x - r * 0.17, y + r * 0.32); ctx.close_path()
        setc(ctx, '#fff7c2'); ctx.fill()
        _line(ctx, lw * 0.8, '#ffffff')
        ctx.move_to(x - r * 0.17, y + r * 0.45); ctx.line_to(x + r * 0.17, y + r * 0.45); ctx.stroke()
    elif name == 'rainbow':
        badge(ctx, x, y, r, '#ffffff')
        for i, c in enumerate(('#ff4d4d', '#ff9a2e', '#ffd21c', '#33b56b', '#2fb3e8', '#8a4fd8')):
            _line(ctx, r * 0.09, c)
            ctx.arc(x, y + r * 0.3, r * (0.66 - i * 0.09), math.pi, 2 * math.pi); ctx.stroke()


# (name, end x, end y, end radius, spin)
ICONS = [('atom', 165, 420, 82, 1), ('magnet', 915, 400, 74, -1), ('leaf', 120, 860, 66, 1),
         ('drop', 965, 840, 64, -1), ('star', 330, 250, 52, 1), ('lens', 760, 240, 58, -1),
         ('bulb', 150, 1060, 58, 1), ('rainbow', 935, 1050, 62, -1)]


def doodles(ctx, t):
    t0 = 0.88
    if t < t0:
        return
    for i, (name, ex, ey, r, sp) in enumerate(ICONS):
        kk = back_out(k(t, t0 + i * 0.035, t0 + 0.55 + i * 0.035), 1.4)
        if kk <= 0:
            continue
        x = lerp(CX, ex, kk) + 10 * math.sin(t * 2.2 + i)
        y = lerp(760, ey, kk) + 12 * math.sin(t * 2.6 + i * 1.7)
        rr = r * min(kk, 1.15) * (1 + 0.05 * math.sin(t * 6 + i))
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(sp * (1 - kk) * 2.5 + 0.08 * math.sin(t * 3 + i))
        icon(ctx, name, 0, 0, rr, t)
        ctx.restore()


# ------------------------------------------------------------------ question mark + pop
def question(ctx, t):
    if t > 0.95:
        return
    s = elastic(k(t, 0.0, 0.55)) * (1 + 0.25 * smooth(k(t, 0.72, 0.88)))
    a = 1 - k(t, 0.86, 0.95)
    if s <= 0:
        return
    ctx.save()
    ctx.translate(CX, 760)
    ctx.rotate(0.18 * math.sin(t * 14) * (1 - k(t, 0.3, 0.8)))
    ctx.scale(s, s)
    ctx.select_font_face('Yatra One')
    ctx.set_font_size(520)
    ext = ctx.text_extents('?')
    ctx.move_to(-ext.width / 2 - ext.x_bearing, ext.height / 2)
    ctx.text_path('?')
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_source_rgba(*hexc(INK)[:3], a)
    ctx.set_line_width(36)
    ctx.stroke_preserve()
    ctx.set_source_rgba(1, 1, 1, a)
    ctx.fill()
    ctx.restore()


def burst(ctx, t):
    """White ring + spokes when the '?' pops."""
    kk = k(t, 0.86, 1.3)
    if kk <= 0 or kk >= 1:
        return
    e = smooth(kk)
    ctx.set_source_rgba(1, 1, 1, 0.9 * (1 - e))
    ctx.set_line_width(40 * (1 - e) + 4)
    ctx.arc(CX, 760, 80 + 520 * e, 0, 2 * math.pi)
    ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(12):
        a = i * math.pi / 6 + 0.2
        r0, r1 = 160 + 420 * e, 230 + 520 * e
        ctx.move_to(CX + r0 * math.cos(a), 760 + r0 * math.sin(a))
        ctx.line_to(CX + r1 * math.cos(a), 760 + r1 * math.sin(a))
    ctx.set_line_width(18 * (1 - e) + 2)
    ctx.stroke()


# ------------------------------------------------------------------ title
def title(ctx, t):
    # 'The Ways of' slides down, then SCIENCE stamps in letter by letter
    a = k(t, 2.19, 2.45)
    if a > 0:
        y = lerp(500, 590, back_out(k(t, 2.19, 2.6)))
        ctx.select_font_face('Yatra One')
        ctx.set_font_size(92)
        txt = 'The Ways of'
        ext = ctx.text_extents(txt)
        ctx.move_to(CX - ext.width / 2 - ext.x_bearing, y)
        ctx.text_path(txt)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_source_rgba(*hexc(INK)[:3], a)
        ctx.set_line_width(16)
        ctx.stroke_preserve()
        ctx.set_source_rgba(1, 1, 1, a)
        ctx.fill()
    word = 'SCIENCE'
    cols = ['#ff4d4d', '#ff9a2e', '#ffd21c', '#33b56b', '#2fb3e8', '#5b6cff', '#b05be0']
    ctx.select_font_face('Yatra One')
    size = 176
    ctx.set_font_size(size)
    widths = [ctx.text_extents(c).x_advance for c in word]
    total = sum(widths) + 8 * (len(word) - 1)
    x = CX - total / 2
    base = 790
    for i, c in enumerate(word):
        t0 = 2.55 + i * 0.09
        kk = k(t, t0, t0 + 0.32)
        if kk > 0:
            s = back_out(kk, 2.6)
            wob = 0.06 * math.sin((t - t0) * 9) * math.exp(-(t - t0) * 3) if t > t0 else 0
            # wave through the letters during the hold
            hop = -18 * max(0.0, math.sin((t - HIT) * 7 - i * 0.7)) if HIT < t < 5.0 else 0
            cx = x + widths[i] / 2
            ctx.save()
            ctx.translate(cx, base - size * 0.35 + hop)
            ctx.rotate(wob + (i - 3) * 0.035)
            ctx.scale(s, s)
            ext = ctx.text_extents(c)
            ctx.move_to(-ext.x_advance / 2, size * 0.35)
            ctx.text_path(c)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND)
            ctx.save()
            ctx.translate(6, 10)
            ctx.set_source_rgba(0.17, 0.14, 0.25, 0.35)
            ctx.fill_preserve()
            ctx.restore()
            setc(ctx, INK)
            ctx.set_line_width(22)
            ctx.stroke_preserve()
            setc(ctx, cols[i])
            ctx.fill_preserve()
            # shine
            g = cairo.LinearGradient(0, -size * 0.4, 0, size * 0.35)
            g.add_color_stop_rgba(0, 1, 1, 1, 0.55)
            g.add_color_stop_rgba(0.5, 1, 1, 1, 0.0)
            ctx.set_source(g)
            ctx.fill()
            ctx.restore()
        x += widths[i] + 8


def sparkles(ctx, t):
    if t < HIT:
        return
    pts = [(205, 640, 0.0), (880, 610, 0.25), (300, 900, 0.5), (800, 930, 0.15), (540, 470, 0.4),
           (120, 760, 0.65), (960, 770, 0.8)]
    for x, y, ph in pts:
        f = (t - HIT + ph) * 2.2
        a = max(0.0, math.sin(f * math.pi)) if f > 0 else 0
        if a <= 0:
            continue
        r = 26 * a
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(f)
        ctx.move_to(0, -r)
        for q in range(4):
            ang = q * math.pi / 2
            ctx.curve_to(0, 0, 0, 0, r * math.cos(ang + math.pi / 2), r * math.sin(ang + math.pi / 2))
        ctx.close_path()
        ctx.set_source_rgba(1, 1, 1, a)
        ctx.fill()
        ctx.restore()


# ------------------------------------------------------------------ cast
def cast(ctx, t):
    # Dabba rolls in from the right to the middle
    kd = smooth(k(t, 1.25, 2.0))
    if kd > 0:
        dx = lerp(1400, CX, kd)
        hop = 0.25 * max(0, math.sin((t - HIT) * 7)) if t > HIT else 0
        joshi.dabba(ctx, dx, 1975, 1.05, t, roll=-(1 - kd) * 9, eyes='happy' if t > 2.1 else 'normal',
                    arms='up' if t > HIT else 'down', jump=hop, tilt=0.12 * (1 - kd) * math.sin(t * 20),
                    blink=0.1 if 3.0 < t < 3.1 else 1.0)
    # Mili (left) and Gappu (right) jump up from below the frame
    for who, x0, t0, turn, look in (('mili', 250, 1.27, 0.35, (0.5, -0.3)), ('gappu', 840, 1.61, -0.35, (-0.5, -0.3))):
        kk = k(t, t0, t0 + 0.55)
        if kk <= 0:
            continue
        rise = back_out(kk, 1.6)
        y = lerp(2900, 2190, rise)
        cheer = t > HIT
        hop = 0.18 * max(0, math.sin((t - HIT) * 7 + (0 if who == 'mili' else 1.2))) if cheer else 0
        arms = 'up' if (cheer or kk < 1) else ('wave' if False else 'cheer')
        eye = 0.1 if (who == 'mili' and 2.75 < t < 2.85) or (who == 'gappu' and 3.05 < t < 3.15) else 1.0
        person(ctx, PEOPLE[who], x0, y, 1.5, t + (0 if who == 'mili' else 1.3), eye_open=eye,
               mouth=0.55 if cheer else (0.35 if kk < 1 else 0.0), look=look,
               expr='joy' if cheer else 'happy', arms=arms, turn=turn, jump=hop)
    # Chipku drops on his thread-like tail from the top and dangles
    kc = k(t, 1.85, 2.4)
    if kc > 0:
        y = lerp(-200, 235, back_out(kc, 2.2))
        sw = 0.18 * math.sin(t * 4.5) * math.exp(-max(0, t - 2.4) * 0.8)
        ctx.save()
        ctx.translate(540, 0)
        ctx.rotate(sw)
        joshi.gecko(ctx, 0, y, 0.85, t, ang=math.pi, look=(0, 0.6), smile=0.9,
                    mouth=0.5 if t > HIT else 0.0, wave=1.0 if t > HIT else 0.0, tail_wag=1.0)
        ctx.restore()


# ------------------------------------------------------------------ flash out
def flash(ctx, t):
    a = k(t, 5.05, 5.45)
    if a <= 0:
        return
    r = 2200 * smooth(a)
    ctx.arc(CX, 760, r, 0, 2 * math.pi)
    ctx.set_source_rgba(1, 1, 1, 1)
    ctx.fill()


def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    # tiny camera push for energy
    z = 1 + 0.04 * smooth(k(t, 0, 5.0)) + 0.03 * math.exp(-max(0, t - 0.88) * 8) * (t > 0.88)
    ctx.translate(CX, 960)
    ctx.scale(z, z)
    ctx.translate(-CX, -960)
    background(ctx, t)
    burst(ctx, t)
    doodles(ctx, t)
    question(ctx, t)
    cast(ctx, t)
    title(ctx, t)
    sparkles(ctx, t)
    ctx.identity_matrix()
    flash(ctx, t)
    surf.flush()
    arr = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    return arr[:, :, [2, 1, 0]].copy()


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else 'out/intro'
    os.makedirs(out, exist_ok=True)
    if '--sheet' in sys.argv:
        from PIL import Image
        ts = [0.3, 0.7, 1.0, 1.5, 2.0, 2.6, 3.0, 3.6, 4.3, 5.25]
        ims = [Image.fromarray(frame(t)).resize((270, 480)) for t in ts]
        sheet = Image.new('RGB', (270 * 5, 480 * 2))
        for i, im in enumerate(ims):
            sheet.paste(im, ((i % 5) * 270, (i // 5) * 480))
        sheet.save(os.path.join(out, 'sheet.jpg'), quality=88)
        return
    silent = os.path.join(out, 'intro_silent.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18',
                          '-pix_fmt', 'yuv420p', silent], stdin=subprocess.PIPE)
    for i in range(N):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close()
    p.wait()
    print('wrote', silent)
    if os.path.exists(MUSIC):
        final = os.path.join(out, 'intro.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-i', MUSIC, '-filter_complex',
                        f'[1:a]atrim=0:{DUR},afade=t=out:st={DUR - 0.35}:d=0.35,aresample=48000,'
                        'loudnorm=I=-16:TP=-1.5:LRA=11[a]', '-map', '0:v', '-map', '[a]', '-c:v', 'copy',
                        '-c:a', 'aac', '-b:a', '192k', '-ac', '2', '-shortest', final], check=True)
        print('wrote', final)


if __name__ == '__main__':
    main()
