"""Makes a "How Nature Built It" film.

  python3 narrate.py NAME OUT                   first: puts the recorded lines on the timeline
  python3 make.py NAME OUT still 10 25.5 40     looks at frames (OUT/stills.png)
  python3 make.py NAME OUT video                OUT/NAME.mp4 with captions and OUT/NAME-clean.mp4 without them
  python3 make.py NAME OUT poster 40 FILE.jpg   one frame without captions, 540x960"""
import importlib
import os
import subprocess
import sys
import cv2
import numpy as np
import kit
from kit import NAME, OUT, FPS, TOTAL, W, H, picture

movie = importlib.import_module(f'movie_{NAME}')


def pipe(f):
    return subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264',
                             '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-threads', '1', f], stdin=subprocess.PIPE)


def part(k, n):
    """One stretch of the film, drawn once and written twice: with and without captions."""
    N = int(TOTAL * FPS)
    ps = [pipe(f'{OUT}/cap{k}.mp4'), pipe(f'{OUT}/clean{k}.mp4')]
    for i in range(N * k // n, N * (k + 1) // n):
        both = picture(movie, i / FPS, 'both')
        ps[0].stdin.write(both[0].tobytes())
        ps[1].stdin.write(both[1].tobytes())
    for p in ps:
        p.stdin.close()
        assert p.wait() == 0


def join(kind, n, out):
    open(f'{OUT}/{kind}.txt', 'w').write(''.join(f"file '{kind}{k}.mp4'\n" for k in range(n)))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/{kind}.txt', '-i', f'{OUT}/mix.wav', '-c:v', 'copy', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11',
                    '-ar', '44100', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest', out], check=True)


mode = sys.argv[3]
if mode == 'still':
    ims = [cv2.resize(picture(movie, float(x)), (360, 640), interpolation=cv2.INTER_AREA) for x in sys.argv[4:]]
    while len(ims) % 6 and len(ims) > 6:
        ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(f'{OUT}/stills.png', np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]))
elif mode == 'poster':
    cv2.imwrite(sys.argv[5], cv2.resize(picture(movie, float(sys.argv[4]), False), (540, 960), interpolation=cv2.INTER_AREA), [1, 90])
elif mode == 'part':
    part(int(sys.argv[4]), int(sys.argv[5]))
elif mode == 'audio':
    kit.audio(movie, f'{OUT}/mix.wav')
elif mode == 'video':
    n = os.cpu_count()
    ps = [subprocess.Popen([sys.executable, __file__, NAME, OUT, 'part', str(k), str(n)]) for k in range(n)]
    kit.audio(movie, f'{OUT}/mix.wav')
    assert all(p.wait() == 0 for p in ps)
    join('cap', n, f'{OUT}/{NAME}.mp4')
    join('clean', n, f'{OUT}/{NAME}-clean.mp4')
