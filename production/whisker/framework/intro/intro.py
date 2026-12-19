#!/usr/bin/env python3
"""Whisker and Tiger series intro, 5.5 s, 1080x1920, 24 fps: "the puddle moon" (production/whisker/narration/INTRO-IDEAS.md).
Night alley, rain just stopped. A drop falls into a puddle (plink), the ripples settle and the puddle shows the moon,
then Whisker's calm face, then Tiger's face popping in beside him. "Whisker & Tiger" fades up on the water.
Music: intro/music.mp3 (ElevenLabs Music, instrumental). Spliced into every series-rules episode between the cold open's
cliffhanger and the title (splice_intro.py), like The Ways of Science intro.

Usage (from production/whisker/framework):  python3 intro/intro.py            -> series/intro.mp4 and intro/sheet.jpg
"""
import os, sys, math, random, subprocess
import numpy as np
import cairo
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from whisker.art import W, H, WHISKER, TIGER, setc, mix, ellipse, lin_grad, rad_grad, draw_head, fill_stroke

FPS, DUR = 24, 5.5
T_DROP, T_MOON, T_WH, T_TI, T_TITLE, T_TAG = 0.75, 1.3, 2.0, 2.7, 3.2, 3.9


def sm(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def back(t, rnd_seed=2):
    ctx.rectangle(0, 0, W, H)
    setc(ctx, '#2a2330')
    ctx.fill()
    rnd = random.Random(rnd_seed)
    for _ in range(90):   # wet cobbles, catching a little moonlight
        x, y = rnd.uniform(-80, 1160), rnd.uniform(-80, 2000)
        setc(ctx, mix('#3a3140', '#544a5a', rnd.random()))
        ellipse(ctx, x, y, rnd.uniform(40, 90), rnd.uniform(30, 60))
        ctx.fill()
        setc(ctx, (0.8, 0.85, 1.0, 0.06))
        ellipse(ctx, x - 12, y - 10, 18, 8)
        ctx.fill()


def puddle_path():
    ctx.move_to(540, 330)
    ctx.curve_to(860, 300, 990, 560, 970, 900)
    ctx.curve_to(955, 1260, 1000, 1500, 760, 1600)
    ctx.curve_to(500, 1690, 150, 1600, 110, 1260)
    ctx.curve_to(70, 960, 80, 620, 200, 460)
    ctx.curve_to(290, 350, 420, 335, 540, 330)
    ctx.close_path()


def water(t):
    ctx.save()
    puddle_path()
    path = ctx.copy_path()
    ctx.clip()
    ctx.set_source(lin_grad(0, 300, 0, 1650, [(0, '#16224a'), (0.6, '#24356a'), (1, '#3a3a70')]))
    ctx.paint()
    rnd = random.Random(5)
    for _ in range(40):   # stars in the water
        x, y = rnd.uniform(140, 950), rnd.uniform(380, 1580)
        tw = 0.5 + 0.5 * math.sin(t * 3 + x)
        setc(ctx, (1, 1, 0.9, 0.5 * tw * sm((t - 0.3) / 0.8)))
        ellipse(ctx, x, y, 3, 3)
        ctx.fill()
    # wobble of the reflection while the ripples run, settling to still
    wob = 18 * math.exp(-max(0, t - T_DROP) * 1.6) * (1 if t > T_DROP else 0)
    dx = wob * math.sin(t * 13)
    # the moon
    am = sm((t - T_MOON) / 0.7)
    ctx.set_source(rad_grad(560 + dx, 620, 40, 260, [(0, (1, 0.97, 0.8, 0.55 * am)), (1, (1, 0.9, 0.6, 0))]))
    ctx.paint()
    setc(ctx, (1, 0.97, 0.84, am))
    ellipse(ctx, 560 + dx, 620, 92, 92)
    ctx.fill()
    setc(ctx, (0.86, 0.82, 0.68, 0.5 * am))
    for (cx, cy, r) in ((530, 600, 18), (590, 650, 12), (575, 585, 8)):
        ellipse(ctx, cx + dx, cy, r, r)
        ctx.fill()
    # faces looking down into the puddle
    aw = sm((t - T_WH) / 0.6)
    if aw > 0:
        ctx.save()
        ctx.push_group()
        draw_head(ctx, WHISKER, 420 + dx, 1000 + 40 * (1 - aw), 2.1, eye_open=0.55 + 0.4 * sm((t - T_WH - 0.6) / 0.3),
                  tilt=0.18, look=(0.3, 0.3), smile=0.6)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(aw * 0.95)
        ctx.restore()
    at = sm((t - T_TI) / 0.25)
    if at > 0:
        pop = 1 + 0.18 * math.sin(min(1, (t - T_TI) / 0.45) * math.pi) * (1 - sm((t - T_TI - 0.45) / 0.2))
        ctx.save()
        ctx.push_group()
        ctx.translate(690, 1110)
        ctx.scale(pop, pop)
        ctx.translate(-690, -1110)
        draw_head(ctx, TIGER, 690 + dx, 1110, 1.75, eye_open=1.0, tilt=-0.1, look=(-0.3, 0.2), smile=0.9)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(at)
        ctx.restore()
    # ripples from the drop
    if t > T_DROP:
        for k in range(5):
            f = (t - T_DROP) * 0.55 - k * 0.12
            if 0 < f < 1:
                setc(ctx, (0.85, 0.9, 1.0, 0.45 * (1 - f)))
                ctx.set_line_width(6 * (1 - f) + 2)
                ellipse(ctx, 560, 900, 30 + f * 760, (30 + f * 760) * 0.62)
                ctx.stroke()
    # a soft sheen over the water
    ctx.set_source(lin_grad(0, 330, 1080, 1600, [(0, (1, 1, 1, 0.05)), (0.5, (1, 1, 1, 0)), (1, (1, 1, 1, 0.04))]))
    ctx.paint()
    ctx.restore()
    ctx.append_path(path)
    setc(ctx, (0.08, 0.06, 0.1, 0.85))
    ctx.set_line_width(12)
    ctx.stroke()


def drop(t):
    if t >= T_DROP:
        if t < T_DROP + 0.5:   # a little splash crown
            k = (t - T_DROP) / 0.5
            for a in range(8):
                ang = a * math.pi / 4 + 0.3
                r = 30 + 120 * k
                setc(ctx, (0.85, 0.92, 1.0, 0.8 * (1 - k)))
                ellipse(ctx, 560 + math.cos(ang) * r, 900 - abs(math.sin(ang)) * r * 0.9 - 60 * math.sin(k * math.pi), 9, 12)
                ctx.fill()
        return
    y = -60 + (900 + 60) * (t / T_DROP) ** 2
    setc(ctx, (0.85, 0.92, 1.0, 0.95))
    ctx.move_to(560, y - 42)
    ctx.curve_to(574, y - 14, 584, y + 4, 560, y + 16)
    ctx.curve_to(536, y + 4, 546, y - 14, 560, y - 42)
    ctx.fill()


def text(s, font, size, y, col, a, slant=cairo.FONT_SLANT_NORMAL, outline=12):
    if a <= 0.01:
        return
    ctx.select_font_face(font, slant, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    e = ctx.text_extents(s)
    ctx.move_to(540 - e.x_advance / 2, y)
    ctx.text_path(s)
    setc(ctx, (0.06, 0.04, 0.08, 0.85 * a))
    ctx.set_line_width(outline)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.stroke_preserve()
    setc(ctx, col, a)
    ctx.fill()


def frame(t):
    global ctx
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    back(t)
    water(t)
    drop(t)
    a = sm((t - T_TITLE) / 0.5)
    k = 1 + 0.06 * (1 - a)
    ctx.save()
    ctx.translate(540, 470); ctx.scale(k, k); ctx.translate(-540, -470)
    text('Whisker & Tiger', 'Yatra One', 92, 470, '#ffe0a6', a, outline=16)
    ctx.restore()
    text('little lessons from an old cat', 'Kalam', 50, 1440, '#fff1d6', sm((t - T_TAG) / 0.5), outline=9)
    fade = sm(t / 0.35) * (1 - sm((t - (DUR - 0.3)) / 0.3))
    ctx.identity_matrix()
    ctx.rectangle(0, 0, W, H)
    setc(ctx, (0, 0, 0, 1 - fade))
    ctx.fill()
    surf.flush()
    arr = np.ndarray((H, W, 4), np.uint8, surf.get_data())
    return arr[..., [2, 1, 0]].copy()


def main():
    out = os.path.join(ROOT, 'series', 'intro.mp4')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    n = int(DUR * FPS)
    music = os.path.join(HERE, 'music.mp3')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-i', music, '-filter_complex',
                          f'[1:a]atrim=0:{DUR},afade=t=out:st={DUR - 0.6}:d=0.6,aresample=48000,aformat=channel_layouts=stereo[a]',
                          '-map', '0:v', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '160k', '-t', str(DUR), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for f in range(n):
        p.stdin.write(frame(f / FPS).tobytes())
    p.stdin.close()
    if p.wait():
        sys.exit('encode failed')
    ims = [Image.fromarray(frame(t)).resize((270, 480)) for t in (0.5, 1.0, 1.8, 2.5, 3.1, 3.8, 4.6, 5.3)]
    S = Image.new('RGB', (270 * 4, 480 * 2))
    for i, im in enumerate(ims):
        S.paste(im, ((i % 4) * 270, (i // 4) * 480))
    S.save(os.path.join(HERE, 'sheet.jpg'), quality=85)
    print('wrote', out)


if __name__ == '__main__':
    main()
