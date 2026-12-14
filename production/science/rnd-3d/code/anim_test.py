"""10-second test of 3D Kaalu acting in the real episode: 2D lab set from the engine, 3D Kaalu from Blender, lip-sync
from his voice lines, composited and muxed with the episode's own soundtrack.
  python3 anim_test.py <t0> <t1>
"""
import os, sys, math, subprocess, time
import numpy as np
from PIL import Image
FW = '/home/claude/wos/framework'
sys.path.insert(0, FW); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(FW)
from make import load
from wos.engine import render_frame, FPS
from wos import voices
OUT = '/home/claude/wos/p3d/anim'
os.makedirs(OUT, exist_ok=True)
t0, t1 = float(sys.argv[1]), float(sys.argv[2])
ep = load('stories/ep01_cat.py')

# 1. the set without the 2D Kaalu
for s in ep.shots:
    if s.name.startswith('lab'):
        s.actors = [a for a in s.actors if getattr(a, 'who', getattr(a, 'name', '')) != 'kaalu' and 'kaalu' not in str(getattr(a, 'key', ''))]
        s.actors = []
f0, f1 = int(t0 * FPS), int(t1 * FPS)

# lip-sync: Kaalu's voice envelope on the episode clock
env = np.zeros(int(ep.total * FPS) + 10)
for i, l in ep.L.items():
    if l['spk'].startswith('kaalu'):
        e = voices.envelope(l['path'], FPS)
        a = int(round(l['at'] * FPS)); env[a:a + len(e)] = np.maximum(env[a:a + len(e)], e[:len(env) - a])

import bpy
import kaalu3d as K
bpy.ops.wm.read_factory_settings(use_empty=True)
rig = K.build(); cam = K.stage(transparent=True)
sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = 600, 760; sc.cycles.samples = 10
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'
K.frame_cam(cam, (0.9, -6.4, 2.0), (0, 0, 1.3), lens=50, fstop=8)
t_start = time.time()
for f in range(f0, f1):
    tg = f / FPS
    bg = render_frame(ep, f)
    Image.fromarray(bg).save(f'{OUT}/bg_{f:05d}.png')
    m = float(env[f]) if f < len(env) else 0
    m = max(m, float(env[f - 1]) * 0.6) if f > 0 else m
    blink = 1.0 if (tg % 3.7) < 0.12 else 0.0
    talking = m > 0.05
    K.pose(rig, turn=0.18 + 0.08 * math.sin(tg * 0.9), tilt=0.12 * math.sin(tg * 0.7), nod=0.12 * math.sin(tg * 2.3) * (1 if talking else 0.3),
           look=(-0.15, 0.05), blink=blink, lid=0.22, mouth=min(1.0, m * 1.15), smile=0.35, glasses=1.0,
           ear=0.5 * max(0, math.sin(tg * 1.3)) ** 8, tail=0.6 * math.sin(tg * 1.1), breathe=math.sin(tg * 2.0))
    sc.render.filepath = f'{OUT}/k_{f:05d}.png'
    bpy.ops.render.render(write_still=True)
    if (f - f0) % 24 == 0:
        print('frame', f, round(time.time() - t_start, 1), flush=True)

# 2. composite: Kaalu sits at the bottom right of the lab, where the 2D Kaalu sat
for f in range(f0, f1):
    bg = Image.open(f'{OUT}/bg_{f:05d}.png').convert('RGBA')
    k = Image.open(f'{OUT}/k_{f:05d}.png').convert('RGBA')
    h = 900; w = int(k.width * h / k.height); k = k.resize((w, h), Image.LANCZOS)
    bg.alpha_composite(k, (1080 - w + 40, 1920 - h + 10))
    bg.convert('RGB').save(f'{OUT}/c_{f:05d}.png')
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-start_number', str(f0), '-i', f'{OUT}/c_%05d.png',
                '-ss', f'{t0}', '-t', f'{t1 - t0}', '-i', f'{FW}/out/wos01/wos01.mp4', '-map', '0:v', '-map', '1:a',
                '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', '/home/claude/wos/p3d/kaalu3d_test.mp4'],
               check=True)
print('done', round(time.time() - t_start, 1))
