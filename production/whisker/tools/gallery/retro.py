"""retro.py epNN master out.mp4 -> master trimmed (<=173.5 s) + 7 s source card, crossfaded; total < 3:00."""
import sys, subprocess, json, numpy as np, cairo
sys.path.insert(0, '/home/claude/wf')
from PIL import Image, ImageFilter
from whisker import engine
from whisker.quotes import QUOTES
from whisker.score import Mix, SR
ep, master, out = sys.argv[1:4]
CARD, XF = engine.SOURCE_HOLD, 1.0
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', master]))
cut = min(dur - 1.6, 179.4 - CARD + XF)          # drop the old fade-out; keep total under 3:00
W, H = 1080, 1920
# background: the frame at the cut, blurred and veiled
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{cut - 0.05:.3f}', '-i', master, '-frames:v', '1', f'{ep}_bg.png'], check=True)
bg = Image.open(f'{ep}_bg.png').convert('RGB').filter(ImageFilter.GaussianBlur(22))
arr = np.asarray(bg).astype(np.float32)
veil = np.array([0.1, 0.05, 0.08]) * 255
arr = arr * 0.28 + veil * 0.72
surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
buf = np.ndarray((H, W, 4), np.uint8, surf.get_data())
buf[..., 0], buf[..., 1], buf[..., 2], buf[..., 3] = arr[..., 2], arr[..., 1], arr[..., 0], 255
surf.mark_dirty()
ctx = cairo.Context(surf)
engine.source_card(ctx, QUOTES[ep], 99.0, CARD)
surf.flush()
img = np.ndarray((H, W, 4), np.uint8, surf.get_data())[..., [2, 1, 0]].copy()
Image.fromarray(img).save(f'{ep}_card.png')
# audio: a soft tanpura bed for the card
m = Mix(CARD + 0.5, 7)
m.tanpura(0, CARD - 0.3)
m.master(f'{ep}_card.wav')
def meanvol(path, ss, t):
    o = subprocess.run(['ffmpeg', '-ss', str(ss), '-t', str(t), '-i', path, '-af', 'volumedetect', '-vn', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(o.split('mean_volume:')[1].split('dB')[0])
gain = max(-20.0, min(0.0, meanvol(master, max(0, cut - 10), 10) - meanvol(f'{ep}_card.wav', 0, CARD - 1.5) - 2.0))
fc = (f"[0:v]trim=0:{cut:.3f},setpts=PTS-STARTPTS,fps=24,settb=1/24,format=yuv420p[a];"
      f"[1:v]loop=-1:1,trim=0:{CARD},setpts=PTS-STARTPTS,fps=24,settb=1/24,format=yuv420p,fade=t=out:st={CARD - 1.2}:d=1.2[b];"
      f"[a][b]xfade=transition=fadeblack:duration={XF}:offset={cut - XF:.3f}[v];"
      f"[0:a]atrim=0:{cut:.3f},asetpts=PTS-STARTPTS[x];[2:a]atrim=0:{CARD},asetpts=PTS-STARTPTS,volume={gain:.1f}dB,afade=t=out:st={CARD - 1.5}:d=1.5[y];"
      f"[x][y]acrossfade=d={XF}[aud]")
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', master, '-i', f'{ep}_card.png', '-i', f'{ep}_card.wav',
                '-filter_complex', fc, '-map', '[v]', '-map', '[aud]', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19',
                '-pix_fmt', 'yuv420p', '-r', '24', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
od = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out]))
exp = cut + CARD - XF
print(ep, f'master {dur:.2f} cut {cut:.2f} -> {od:.2f} (expected {exp:.2f})', 'OK' if abs(od - exp) < 0.3 and od < 180 else 'BAD')
