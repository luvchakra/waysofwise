#!/usr/bin/env python3
"""Makes an Instagram copy (insta_reel.js) ready to upload from a computer: under 10 MB, because Chrome's upload tool takes no more,
still 1080x1920, plus a cover picture.
  python3 production/tools/insta_pack.py <name.mp4> <OUTDIR>   ->  OUTDIR/<name>/video.mp4, cover.jpg, caption.txt (from <name>.txt)
The cover is the most colourful of the story's frames, with the words on it. Look at the covers before posting."""
import json, os, shutil, subprocess, sys
SIZE, AUDIO, W, H = 9.0e6, 64, 54, 96


def run(*a, **k):
    return subprocess.run(a, check=True, stdin=subprocess.DEVNULL, capture_output=True, **k).stdout


def cover_at(src, gaps, end, start=45):
    """seconds of the best frame, one looked at every 3 s: past the title card, words showing, not in the last moments"""
    raw = run('ffmpeg', '-v', 'error', '-ss', str(start), '-i', src, '-vf', f'fps=1/3,scale={W}:{H}', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-')
    best = (-1, start)
    for i in range(len(raw) // (W * H * 3)):
        t = start + 3 * i + 1.5   # the fps filter takes the middle of each step
        if t > end - 10:
            break
        if any(a - .4 < t < b + .4 for a, b in gaps):
            continue
        f = raw[i * W * H * 3:(i + 1) * W * H * 3]
        px = [f[j:j + 3] for y in range(30, 64) for j in range((y * W + 4) * 3, (y * W + W - 4) * 3, 3)]   # under the captions
        light = [sum(p) / 3 for p in px]
        mean = sum(light) / len(light)
        spread = (sum((v - mean) ** 2 for v in light) / len(light)) ** .5
        colour = sum(max(p) - min(p) for p in px) / len(px)
        best = max(best, (colour + 2 * spread + min(mean, 110) * .4, t))   # spread: figures, not an empty wall
    return best[1]


def main(src, out):
    name = os.path.splitext(os.path.basename(src))[0]
    d = os.path.join(out, name)
    os.makedirs(d, exist_ok=True)
    length = float(run('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src))
    rate, log = int(SIZE * 8 / length / 1000 - AUDIO - 5), os.path.join(d, 'pass')
    video = ['-c:v', 'libx264', '-preset', 'slow', '-tune', 'animation', '-b:v', f'{rate}k', '-maxrate', '2500k', '-bufsize', '5000k', '-pix_fmt', 'yuv420p', '-passlogfile', log]
    run('ffmpeg', '-v', 'error', '-y', '-i', src, '-an', *video, '-pass', '1', '-f', 'null', os.devnull)
    run('ffmpeg', '-v', 'error', '-y', '-i', src, *video, '-pass', '2', '-c:a', 'aac', '-b:a', f'{AUDIO}k', '-movflags', '+faststart', f'{d}/video.mp4')
    for f in os.listdir(d):
        if f.startswith('pass'):
            os.remove(os.path.join(d, f))
    away = json.load(open(os.path.splitext(src)[0] + '.gaps.json'))
    at = cover_at(src, away['gaps'], away['end'])
    run('ffmpeg', '-v', 'error', '-y', '-ss', str(at), '-i', src, '-frames:v', '1', '-q:v', '3', f'{d}/cover.jpg')
    shutil.copyfile(os.path.splitext(src)[0] + '.txt', f'{d}/caption.txt')
    size = os.path.getsize(f'{d}/video.mp4')
    if size > 9.9e6:
        sys.exit(f'{name} is {size / 1e6:.1f} MB, over 10')
    print(name, f'{size / 1e6:.1f} MB, cover at {at:.0f} s')


if __name__ == '__main__':
    main(*sys.argv[1:]) if len(sys.argv) == 3 else sys.exit(__doc__)
