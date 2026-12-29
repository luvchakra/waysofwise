#!/usr/bin/env python3
"""Put the series intro (eleven/intro.mp4, 5.5 s) into a rendered episode at its 'intro_slot' shot, sitcom style:
cold open -> intro -> episode (the founder, 2026-12-19).
Usage: python3 splice_intro.py stories/sci02_plate.py out/sci02/sci02.mp4 eleven/intro.mp4 result.mp4
The slot's own frames and sound are replaced by the intro's. Copies the input unchanged if the story has no slot."""
import sys, os, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make import load

story, src, intro, out = sys.argv[1:5]
ep = load(story)
slot = next((s for s in ep.shots if s.name == 'intro_slot'), None)
if slot is None:
    shutil.copy(src, out); print('no intro_slot: copied'); sys.exit(0)
a, d = slot.start, slot.dur
print(f'intro slot {a:.3f}-{a + d:.3f} s')
fc = (f"[0:v]trim=0:{a},setpts=PTS-STARTPTS[v0];"
      f"[1:v]trim=0:{d},scale=1080:1920,fps=24,setsar=1,format=yuv420p,setpts=PTS-STARTPTS[v1];"
      f"[0:v]trim=start={a + d},setpts=PTS-STARTPTS[v2];"
      f"[0:a]atrim=0:{a},aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[a0];"
      f"[1:a]atrim=0:{d},aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[a1];"
      f"[0:a]atrim=start={a + d},aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[a2];"
      "[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]")
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-i', intro, '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
                '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
                '-movflags', '+faststart', out], check=True)
print('wrote', out)
