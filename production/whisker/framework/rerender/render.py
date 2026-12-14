"""Redraw a published Whisker episode with the current engine, timed to its burned captions, and keep its
published soundtrack. Usage: render.py <framework> <story.py> <ocr.json> <published.mp4> <out.mp4> [jobs]"""
import sys, os, subprocess
from multiprocessing import Process
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from retime import load_timed

def seg(args, a, b, out, br):
    ep, _ = load_timed(*args, verbose=False)
    from whisker.engine import render_frame, W, H, FPS
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-vf', 'hqdn3d=3:3:6:6', '-preset', 'medium',
                          '-b:v', f'{br}k', '-maxrate', f'{int(br * 1.6)}k', '-bufsize', f'{br * 3}k',
                          '-x264-params', 'keyint=48:scenecut=0', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for f in range(a, b):
        p.stdin.write(render_frame(ep, f).tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    fw, story, ocr, pub, out = sys.argv[1:6]; jobs = int(sys.argv[6]) if len(sys.argv) > 6 else os.cpu_count()
    args = (fw, story, ocr, pub)
    ep, dur = load_timed(*args)
    n = round(dur * 24); br = min(2600, int(22 * 8 * 1024 / dur - 140))
    q = -(-n // jobs); q += (-q) % 48
    d = out + '.parts'; os.makedirs(d, exist_ok=True); procs, parts = [], []
    for i in range(jobs):
        a, b = i * q, min(n, (i + 1) * q)
        if a >= b: break
        p = Process(target=seg, args=(args, a, b, f'{d}/seg{i}.mp4', br)); p.start(); procs.append(p); parts.append(f'{d}/seg{i}.mp4')
    for p in procs: p.join()
    if any(p.exitcode for p in procs): sys.exit('render failed')
    open(f'{d}/list.txt', 'w').writelines(f"file '{os.path.abspath(x)}'\n" for x in parts)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{d}/list.txt', '-i', pub,
                    '-map', '0:v', '-map', '1:a', '-c', 'copy', '-movflags', '+faststart', out], check=True)
    for x in parts: os.remove(x)
    print('done', out, os.path.getsize(out))
