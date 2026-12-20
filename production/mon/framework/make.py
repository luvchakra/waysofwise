#!/usr/bin/env python3
"""Usage:
  python3 make.py stories/ep02.py voices           # voice every line; lists child phrases still to fetch (edge_fetch.py)
  python3 make.py stories/ep02.py sheet            # contact sheet of one frame per shot -> out/<id>/sheet.jpg
  python3 make.py stories/ep02.py stills 12.5 40   # specific frames
  python3 make.py stories/ep02.py video [jobs]     # full render: out/<id>/<id>_1080.mp4, <id>_720.mp4, poster.jpg
  python3 make.py stories/ep02.py reel [jobs]      # FAST: one 1080p ~22 MB file encoded while frames render
                                                   # (gallery + Instagram copy, no master, no re-encode): out/<id>/<id>.mp4
  python3 make.py stories/num01_shunya.py part I N        # one of N keyframe-aligned pieces of the reel (GitHub render matrix)
  python3 make.py stories/num01_shunya.py join N          # soundtrack + the N pieces -> out/<id>/<id>.mp4 and poster.jpg
"""
import sys, os, subprocess, importlib.util
from multiprocessing import Process
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from mon.engine import render_frame, render_pair, FPS, W, H
from PIL import Image


def load(path):
    spec = importlib.util.spec_from_file_location('story', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.EP.build()


def seg(story, a, b, out, br=None):
    ep = load(story)
    enc = ['-preset', 'medium', '-crf', '17'] if br is None else \
        ['-vf', 'hqdn3d=3:3:6:6', '-preset', 'medium', '-b:v', f'{br}k', '-maxrate', f'{int(br * 1.6)}k',
         '-bufsize', f'{br * 3}k', '-x264-params', 'keyint=48:scenecut=0']
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', *enc,
                          '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for f in range(a, b):
        p.stdin.write(render_frame(ep, f).tobytes())
    p.stdin.close()
    p.wait()


def reel_br(ep):
    """Video bitrate (kbps) so a whole episode stays near 60 MB: under GitHub's 100 MB file limit for the R2 upload."""
    return max(900, min(2600, int(60 * 8 * 1024 / ep.total - 140)))


def pieces(ep, n_parts):
    n = int(ep.total * FPS)
    q = -(-n // n_parts)
    q += (-q) % 48          # pieces cut on keyframes so the copy-join is clean
    return n, [(i * q, min(n, (i + 1) * q)) for i in range(n_parts) if i * q < n]


def poster(ep, out):
    t = getattr(ep, 'poster_t', None)
    if t is None:
        t = next((s.start + s.dur * 0.5 for s in ep.shots if s.name not in ('title', 'end', 'source', 'season')), 5)
    Image.fromarray(render_pair(ep, int(t * FPS))[1]).resize((540, 960)).save(f'{out}/poster.jpg', quality=82)


def check_file(path):
    """The finished file's own soundtrack, after AAC: a whine or shrill top end stops here (mon/audiocheck.py)."""
    from mon import audiocheck
    if not audiocheck.enabled():
        return
    import tempfile, soundfile as sf
    with tempfile.NamedTemporaryFile(suffix='.wav') as tf:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', path, '-vn', '-ac', '2', '-ar', '44100', tf.name], check=True)
        x, sr = sf.read(tf.name)
    try:
        audiocheck.check_mix(x, sr, path)
    except audiocheck.AudioCheckFailed as e:
        sys.exit(str(e))


def write_quiz(ep, out):
    """The sums' times (mon/quiz.py) for mon.json "quiz": out/<id>/quiz.json. Nothing for an episode without sums."""
    import json
    from mon import quiz
    q = quiz.timings(ep)
    if q:
        with open(f'{out}/quiz.json', 'w', encoding='utf-8') as f:
            json.dump(dict(id=ep.id, len=ep.total, quiz=q), f, indent=1, ensure_ascii=False)
        print('quiz', json.dumps(q, ensure_ascii=False))


def join(ep, out, parts):
    from mon.score import build_audio
    write_quiz(ep, out)
    n = int(ep.total * FPS)
    build_audio(ep, f'{out}/mix.wav')
    with open(f'{out}/list.txt', 'w') as f:
        f.writelines(f"file '{x}'\n" for x in parts)
    final = f'{out}/{ep.id}.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{out}/list.txt', '-i',
                    f'{out}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k',
                    '-movflags', '+faststart', '-shortest', final], check=True)
    got = int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries',
                              'stream=nb_read_packets', '-of', 'csv=p=0', final], capture_output=True, text=True).stdout.strip())
    if got != n:
        sys.exit(f'frame count {got} != expected {n}')
    check_file(final)
    poster(ep, out)
    print('done', final, f'{ep.total:.1f}s', os.path.getsize(final))
    return final


def seg_pair(story, a, b, out_text, out_clean, br):
    """Frames a..b once, written twice: with captions and titles, and clean (no text) for the site's 'clean' copy."""
    ep = load(story)
    enc = ['-vf', 'hqdn3d=3:3:6:6', '-preset', 'medium', '-b:v', f'{br}k', '-maxrate', f'{int(br * 1.6)}k',
           '-bufsize', f'{br * 3}k', '-x264-params', 'keyint=48:scenecut=0']
    ps = [subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', '-c:v', 'libx264', *enc, '-pix_fmt', 'yuv420p', o], stdin=subprocess.PIPE)
          for o in (out_text, out_clean)]
    for f in range(a, b):
        for p, fr in zip(ps, render_pair(ep, f)):
            p.stdin.write(fr.tobytes())
    for p in ps:
        p.stdin.close()
        p.wait()
        if p.returncode:
            sys.exit('ffmpeg failed')


def voices_only(story):
    """Voice every line; list child-voice phrases this machine can't fetch in edge_cache/needed.json."""
    import json
    from mon import voices
    from mon.engine import CAST
    spec = importlib.util.spec_from_file_location('story', story)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    from mon import eleven
    eleven.ON = getattr(mod.EP, 'tts', None) == 'eleven'
    ok = miss = 0
    for i, l in mod.EP.L.items():
        try:
            voices.synth(l.get('say', l['text']), CAST[l['spk']]['voice'])
            ok += 1
        except (voices.EdgeMissing, eleven.Missing):
            miss += 1
    os.makedirs(voices.EDGE_CACHE, exist_ok=True)
    need = {r['key']: r for r in voices.EDGE_NEEDED}
    with open(os.path.join(voices.EDGE_CACHE, 'needed.json'), 'w', encoding='utf-8') as f:
        json.dump(list(need.values()), f, indent=1, ensure_ascii=False)
    print(f'{ok} lines voiced, {miss} waiting on {len(need)} edge phrase(s)' +
          ('; run edge_fetch.py where speech.platform.bing.com is reachable' if need else ''))


def main():
    story, mode = sys.argv[1], sys.argv[2]
    if mode == 'voices':
        return voices_only(story)
    ep = load(story)
    if mode in ('reel', 'video', 'part', 'scene'):   # characters inside the safe zones, key props clear (safe-zones.json)
        sys.path.insert(0, os.path.join(ROOT, '..', '..', 'tools'))
        import scene_check
        scene_check.guard(ep)
        if mode == 'scene':
            return
    out = os.path.join(ROOT, 'out', ep.id + ('-clean' if os.environ.get('MON_CLEAN') == '1' else '')
                       + ('-reel' if os.environ.get('MON_REEL') == '1' else ''))   # clean = no overlay text; reel = 2:59 copy
    os.makedirs(out, exist_ok=True)
    print(f'{ep.id}: {len(ep.shots)} shots, {ep.total:.1f}s')
    for s in ep.shots:
        print(f'  {s.start:6.2f} {s.dur:5.2f}  {s.name}')
    if mode == 'part':   # python3 make.py story part 4,5,6,7 N : those pieces, in parallel, with and without text
        idx, k = [int(x) for x in sys.argv[3].split(',')], int(sys.argv[4])
        n, rng = pieces(ep, k)
        clean = out + '-clean'
        os.makedirs(clean, exist_ok=True)
        procs = [Process(target=seg_pair, args=(story, *rng[i], f'{out}/seg{i:02d}.mp4', f'{clean}/seg{i:02d}.mp4', reel_br(ep)))
                 for i in idx if i < len(rng)]
        for p in procs:
            p.start()
        for p in procs:
            p.join()
        if any(p.exitcode for p in procs):
            sys.exit('a piece failed')
        print('pieces', idx, 'of', len(rng))
        return
    if mode == 'join':   # python3 make.py story join N : both copies from the pieces already in out/<id> and out/<id>-clean
        k = int(sys.argv[3])
        n, rng = pieces(ep, k)
        parts = [f'seg{i:02d}.mp4' for i in range(len(rng))]
        for d in (out, out + '-clean'):
            missing = [x for x in parts if not os.path.exists(f'{d}/{x}')]
            if missing:
                sys.exit(f'missing pieces in {d}: {missing}')
        for d in (out, out + '-clean'):
            join(ep, d, parts)
        return
    if mode == 'stills':
        for t in map(float, sys.argv[3:]):
            Image.fromarray(render_frame(ep, int(t * FPS))).save(f'{out}/still_{t:06.2f}.jpg', quality=88)
    elif mode == 'quiz':   # just the sums' times (needs the voices): out/<id>/quiz.json
        write_quiz(ep, out)
    elif mode == 'sheet':
        for s in ep.shots:   # smoke-test every shot at several moments so a crash shows here, not mid-render
            for k in (0.02, 0.25, 0.5, 0.75, 0.98):
                render_frame(ep, int((s.start + s.dur * k) * FPS))
        ims = [Image.fromarray(render_frame(ep, int((s.start + s.dur * 0.6) * FPS))).resize((270, 480)) for s in ep.shots]
        cols = 6
        rows = (len(ims) + cols - 1) // cols
        S = Image.new('RGB', (270 * cols, 480 * rows))
        for i, im in enumerate(ims):
            S.paste(im, ((i % cols) * 270, (i // cols) * 480))
        S.save(f'{out}/sheet.jpg', quality=85)
        print(f'{out}/sheet.jpg')
    elif mode == 'reel':
        jobs = int(sys.argv[3]) if len(sys.argv) > 3 else os.cpu_count()
        from mon.score import build_audio
        write_quiz(ep, out)
        n = int(ep.total * FPS)
        br = reel_br(ep)
        q = -(-n // jobs)
        q += (-q) % 48          # segment cuts on keyframes so the copy-join is clean
        procs, parts = [], []
        for i in range(jobs):
            a, b = i * q, min(n, (i + 1) * q)
            if a >= b:
                break
            p = Process(target=seg, args=(story, a, b, f'{out}/seg{i}.mp4', br))
            p.start()
            procs.append(p); parts.append(f'seg{i}.mp4')
        build_audio(ep, f'{out}/mix.wav')
        for p in procs:
            p.join()
        if any(p.exitcode for p in procs):
            sys.exit('render failed; nothing muxed')
        with open(f'{out}/list.txt', 'w') as f:
            f.writelines(f"file '{x}'\n" for x in parts)
        final = f'{out}/{ep.id}.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{out}/list.txt', '-i',
                        f'{out}/mix.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k',
                        '-movflags', '+faststart', '-shortest', final], check=True)
        got = int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries',
                                  'stream=nb_read_packets', '-of', 'csv=p=0', final], capture_output=True, text=True).stdout.strip())
        if got != n:
            sys.exit(f'frame count {got} != expected {n}')
        check_file(final)
        poster_t = next((s.start + s.dur * 0.5 for s in ep.shots if s.name not in ('title', 'end', 'source', 'season')), 5)
        Image.fromarray(render_frame(ep, int(poster_t * FPS))).resize((540, 960)).save(f'{out}/poster.jpg', quality=82)
        for x in parts:
            os.remove(f'{out}/{x}')
        print('done', final, f'{ep.total:.1f}s', os.path.getsize(final))
    elif mode == 'remix':
        # Audio-only fix (a voice changed but every line kept its length): rebuild the soundtrack and swap it
        # into the finished reel in about a minute. Refused if the timeline moved, because mouths and scenes
        # are drawn to the old timing; then render 'reel' again.
        from mon.score import build_audio
        final = f'{out}/{ep.id}.mp4'
        old = float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=duration',
                                    '-of', 'csv=p=0', final], capture_output=True, text=True).stdout.strip())
        if abs(old - int(ep.total * FPS) / FPS) > 1.5 / FPS:
            sys.exit(f'timeline changed ({old:.2f}s video vs {ep.total:.2f}s now): line lengths moved, run reel instead')
        build_audio(ep, f'{out}/mix.wav')
        tmp = f'{out}/{ep.id}.remix.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', final, '-i', f'{out}/mix.wav', '-map', '0:v', '-map', '1:a',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-shortest', tmp], check=True)
        check_file(tmp)
        os.replace(tmp, final)
        print('remixed', final)
    elif mode == 'video':
        jobs = int(sys.argv[3]) if len(sys.argv) > 3 else os.cpu_count()
        from mon.score import build_audio
        n = int(ep.total * FPS)
        q = n // jobs + 1
        procs = []
        for i in range(jobs):
            a, b = i * q, min(n, (i + 1) * q)
            p = Process(target=seg, args=(story, a, b, f'{out}/seg{i}.mp4'))
            p.start()
            procs.append(p)
        build_audio(ep, f'{out}/mix.wav')
        for p in procs:
            p.join()
        bad = [i for i, p in enumerate(procs) if p.exitcode != 0]
        if bad:
            sys.exit(f'render failed in segment(s) {bad}; nothing muxed')
        with open(f'{out}/list.txt', 'w') as f:
            for i in range(jobs):
                f.write(f"file 'seg{i}.mp4'\n")
        final = f'{out}/{ep.id}_1080.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{out}/list.txt', '-i',
                        f'{out}/mix.wav', '-c:v', 'libx264', '-preset', 'slow', '-crf', '21', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', final], check=True)
        # gallery copy: 720p, ~1.9 Mbps, fits the 32 MiB artifact limit for reels up to ~2 minutes
        vf = 'scale=720:1280:flags=lanczos,hqdn3d=1.5:1.5:3:3'
        br = str(int(min(1900, 30 * 8 * 1024 / max(ep.total, 1) - 140))) + 'k'
        small = f'{out}/{ep.id}_720.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', final, '-vf', vf, '-c:v', 'libx264', '-preset', 'slow',
                        '-b:v', br, '-pass', '1', '-passlogfile', f'{out}/p', '-an', '-f', 'mp4', '/dev/null'], check=True)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', final, '-vf', vf, '-c:v', 'libx264', '-preset', 'slow',
                        '-b:v', br, '-pass', '2', '-passlogfile', f'{out}/p', '-c:a', 'aac', '-b:a', '128k',
                        '-movflags', '+faststart', small], check=True)
        got = int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-count_packets', '-show_entries',
                                  'stream=nb_read_packets', '-of', 'csv=p=0', final], capture_output=True, text=True).stdout.strip())
        if got != n:
            sys.exit(f'frame count {got} != expected {n}: video would be out of sync')
        poster_t = next((s.start + s.dur * 0.5 for s in ep.shots if s.name not in ('title', 'end', 'source')), 5)
        Image.fromarray(render_frame(ep, int(poster_t * FPS))).resize((540, 960)).save(f'{out}/poster.jpg', quality=82)
        for i in range(jobs):
            os.remove(f'{out}/seg{i}.mp4')
        print('done', final, small)


if __name__ == '__main__':
    main()
