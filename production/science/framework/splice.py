#!/usr/bin/env python3
"""Re-caption a finished Ways of Superstitions episode without re-rendering it all.

usage: python3 splice.py stories/epNN_x.py finished.mp4 out_dir [jobs]
Writes out_dir/<id>.mp4 (captions in the safe zones) and out_dir/clean/<id>.mp4 (no on-screen text).
Only frames that show text (captions, title, cards) are redrawn, once each, giving both versions from one scene
render (engine.render_pair). Every other frame and the audio are copied from the finished video, so art, voices
and timing stay exactly as published. The story must give the same length as the video (checked).
"""
import sys, os, subprocess, time, multiprocessing as mp, cairo
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import make
from wos import engine as E

story, src, outdir = sys.argv[1:4]
jobs = int(sys.argv[4]) if len(sys.argv) > 4 else os.cpu_count()
EP = make.load(story)
N = int(EP.total * E.FPS)
hit = [False]


def flagged():
    """Frames where overlays() would draw any text."""
    real_tb, real_cap = E.text_block, E.caption
    def tb(ctx, text, *a, **k):
        alpha = a[4] if len(a) > 4 else k.get('alpha', 1.0)
        if text and alpha > 0.01:
            hit[0] = True
        return a[2] if len(a) > 2 else 0
    def cap(ctx, text, spk, place, a):
        if a > 0.01:
            hit[0] = True
    E.text_block, E.caption = tb, cap
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 8, 8)
    ctx = cairo.Context(surf)
    F = []
    for s in EP.shots:   # slots need the real caption_slot (it renders scenes), so warm them first
        if s.line_at:
            E.caption_slot(EP, s)
    for f in range(N):
        tg = f / E.FPS
        s = EP.shot_at(tg)
        hit[0] = False
        E.overlays(ctx, EP, s, tg - s.start)
        if hit[0]:
            F.append(f)
    E.text_block, E.caption = real_tb, real_cap
    return F


def rnd(f):
    a, b = E.render_pair(EP, f)
    return f, a.tobytes(), b.tobytes()


def encoder(out, br):
    return subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{E.W}x{E.H}',
                             '-r', str(E.FPS), '-i', '-', '-i', src, '-map', '0:v', '-map', '1:a', '-vf', 'hqdn3d=3:3:6:6',
                             '-c:v', 'libx264', '-preset', 'medium', '-b:v', f'{br}k', '-maxrate', f'{int(br * 1.6)}k',
                             '-bufsize', f'{br * 3}k', '-x264-params', 'keyint=48:scenecut=0', '-pix_fmt', 'yuv420p',
                             '-c:a', 'copy', '-movflags', '+faststart', out], stdin=subprocess.PIPE)


if __name__ == '__main__':
    t0 = time.time()
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]))
    if abs(dur - EP.total) > 0.1:
        sys.exit(f'{EP.id}: video is {dur:.2f}s but the story gives {EP.total:.2f}s; render it with make.py reel instead')
    F = flagged()
    print(f'{EP.id}: {N} frames, {len(F)} with text ({100 * len(F) / N:.0f}%)', flush=True)
    os.makedirs(os.path.join(outdir, 'clean'), exist_ok=True)
    out_t, out_c = os.path.join(outdir, EP.id + '.mp4'), os.path.join(outdir, 'clean', EP.id + '.mp4')
    br = min(2600, int(22 * 8 * 1024 / EP.total - 140))
    dec = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    et, ec = encoder(out_t + '.part.mp4', br), encoder(out_c + '.part.mp4', br)
    FS, sz, last = set(F), E.W * E.H * 3, None
    with mp.get_context('fork').Pool(jobs) as pool:
        it = pool.imap(rnd, F, chunksize=4)
        nxt, done = next(it, None), 0
        for f in range(N):
            buf = dec.stdout.read(sz)
            if len(buf) < sz:
                buf = last
            last = buf
            a = b = buf
            if f in FS:
                g, a, b = nxt
                assert g == f
                nxt = next(it, None)
                done += 1
                if done % 600 == 0:
                    print(f'  {done}/{len(F)} {time.time() - t0:.0f}s', flush=True)
            et.stdin.write(a)
            ec.stdin.write(b)
    dec.stdout.close()
    for e in (et, ec):
        e.stdin.close()
        e.wait()
    dec.wait()
    os.replace(out_t + '.part.mp4', out_t)
    os.replace(out_c + '.part.mp4', out_c)
    print(f'done {EP.id} {time.time() - t0:.0f}s {os.path.getsize(out_t)} {os.path.getsize(out_c)}', flush=True)
