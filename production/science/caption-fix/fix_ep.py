"""Re-render only the frames whose on-screen text would be cropped on tall phones (old layout),
splice them into the existing video, keep the original audio.
usage: python3 fix_ep.py story.py src.mp4 out.mp4 [jobs]"""
import sys, os, subprocess, time, multiprocessing as mp, numpy as np, cairo
sys.path.insert(0, '/home/claude/fw')
import make
from wos import engine as E

story, src, out = sys.argv[1:4]
jobs = int(sys.argv[4]) if len(sys.argv) > 4 else 4
EP = make.load(story)
N = int(EP.total * E.FPS)
_real = E.text_block
hit = [False]

def probe(ctx, text, font, size, y, color, alpha=1.0, maxw=None, weight=cairo.FONT_WEIGHT_NORMAL,
          slant=cairo.FONT_SLANT_NORMAL, outline=8, lh=1.25, anchor='top', cx=None):
    if alpha <= 0.01 or not text:
        return y
    # every frame showing centred text is redone, so all captions in an episode share the new size;
    # placed text (cx given) is redone only if the old layout pokes outside x 112..968
    if cx is None:
        hit[0] = True
        return y + size * lh
    ctx.select_font_face(font, slant, weight); ctx.set_font_size(size)
    lines = E._wrap(ctx, text, maxw or 860)
    w = max(ctx.text_extents(l).x_advance for l in lines)
    if cx - w / 2 - outline / 2 < 112 or cx + w / 2 + outline / 2 > 968:
        hit[0] = True
    return y + len(lines) * size * lh

def flagged():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8); ctx = cairo.Context(surf)
    E.text_block = probe
    F = []
    for f in range(N):
        tg = f / E.FPS; s = EP.shot_at(tg); hit[0] = False
        E.overlays(ctx, EP, s, tg - s.start)
        if hit[0]: F.append(f)
    E.text_block = _real
    return F

def rnd(f):
    return f, E.render_frame(EP, f).tobytes()

if __name__ == '__main__':
    t0 = time.time()
    F = flagged()
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]))
    print(f'{os.path.basename(src)}: {N} frames, {len(F)} to re-render ({100*len(F)/N:.0f}%), video {dur:.2f}s vs story {EP.total:.2f}s', flush=True)
    if not F:
        sys.exit(0)
    br = min(2600, int(22 * 8 * 1024 / EP.total - 140))
    dec = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '1080x1920', '-r', str(E.FPS),
                            '-i', '-', '-i', src, '-map', '0:v', '-map', '1:a', '-vf', 'hqdn3d=3:3:6:6', '-c:v', 'libx264', '-preset', 'medium',
                            '-b:v', f'{br}k', '-maxrate', f'{int(br*1.6)}k', '-bufsize', f'{br*3}k', '-x264-params', 'keyint=48:scenecut=0',
                            '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    FS = set(F); sz = 1080 * 1920 * 3
    with mp.get_context('fork').Pool(jobs) as pool:
        it = pool.imap(rnd, F, chunksize=4)
        nxt = next(it, None); done = 0
        for f in range(N):
            buf = dec.stdout.read(sz)
            if len(buf) < sz:
                buf = last
            last = buf
            if f in FS:
                g, b = nxt; assert g == f; buf = b; nxt = next(it, None); done += 1
                if done % 300 == 0: print(f'  {done}/{len(F)} {time.time()-t0:.0f}s', flush=True)
            enc.stdin.write(buf)
    dec.stdout.close(); enc.stdin.close(); enc.wait(); dec.wait()
    got = int(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', out]))
    print(f'done {out} frames {got}/{N} in {time.time()-t0:.0f}s size {os.path.getsize(out)}', flush=True)
