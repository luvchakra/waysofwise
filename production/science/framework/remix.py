#!/usr/bin/env python3
"""New soundtrack for a finished episode, without drawing a single frame again (the founder, 2026-12-26: new music, same voices).

  python3 remix.py stories/ep01_cat.py live.mp4 out.mp4

Rebuilds the episode's sound with the recorded music (wos/cuesheet.py) and puts it under the picture of live.mp4, which is
copied untouched. It refuses when that could go wrong:
  - the story's length is not the video's length (mouths and captions would drift);
  - a line made here does not sound like the same line in the live video (wos/live.py looks for every line where it is there);
  - a funny sting would cover a spoken line, the music is too loud under speech, or the sound clips or hisses.
"""
import importlib.util, os, subprocess, sys
import numpy as np, soundfile as sf
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
os.environ['WOS_HINDI'] = 'kit'      # the live episodes were voiced before the shared Hindi list
from wos import score
from wos.live import place
from wos.engine import FPS
SAME = 0.88     # the live sound has its old music under the voices, so the same line gives a little under 1


def load(path):
    spec = importlib.util.spec_from_file_location('story', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.EP.build()


def sound(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '2', '-ar', str(score.SR), '-f', 'f32le', '-'],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64).reshape(-1, 2).mean(1)     # ffmpeg's own mono is 3 dB up


def speech_band(x):
    """500 Hz to 4 kHz, where the voices are and the old music's drums are not."""
    F, f = np.fft.rfft(x), np.fft.rfftfreq(len(x), 1 / score.SR)
    return np.fft.irfft(F * ((f > 500) & (f < 4000)), len(x))


def db(x):
    return 20 * np.log10(x + 1e-9)


def main(story, live, out):
    ep = load(story)
    length = float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=duration', '-of',
                                   'csv=p=0', live], capture_output=True, text=True, check=True).stdout.strip().strip(','))
    fit = place(ep, live)
    same, worst = min((like, i) for i, (like, _) in fit.items())
    far = max(abs(move) for _, move in fit.values())
    problems = score.check_sheet(ep)
    want = int(ep.total * FPS) / FPS
    if abs(length - want) > 1.5 / FPS:
        sys.exit(f'{ep.id}: the live video is {length:.2f} s but the story is {want:.2f} s now; render it again instead')
    score.RECORDED = True
    wav = out + '.wav'
    m = score.build_audio(ep, wav)
    new = sf.read(wav)[0]
    talk = m.act > 0.5
    talk &= np.abs(m.vo) > 0
    duck = 1 - score.CUE_DUCK
    under = db(np.sqrt((m.vo[talk] ** 2).mean())) - db(np.sqrt(((m.cues[talk] * duck) ** 2).mean()))
    P = np.abs(np.fft.rfft(new.mean(1))) ** 2
    fr = np.fft.rfftfreq(len(new), 1 / score.SR)
    hiss = 100 * P[fr > 11000].sum() / P.sum()
    was, mid = speech_band(sound(live)), speech_band(new.mean(1))
    n = min(len(was), len(mid), len(talk))
    level = db(np.sqrt((mid[:n][talk[:n]] ** 2).mean())) - db(np.sqrt((was[:n][talk[:n]] ** 2).mean()))
    new = score.limit(new, 10 ** (-level / 20))      # the voices exactly as loud as they were
    sf.write(wav, new, score.SR)
    print(f'{ep.id}: {want:.1f} s, {len(fit)} lines, voices like the live video {same:.3f} or more (line {worst}), moved '
          f'{far:.2f} s at most, speech over music {under:.1f} dB, sound above 11 kHz {hiss:.2f}%, '
          f'peak {np.abs(new).max():.2f}, voices turned {-level:+.1f} dB to stay as loud as before')
    if same < SAME:
        problems.append(f'{ep.id}: the voices made here differ from the live video ({same:.3f}, line {worst})')
    if far > 0.05:
        problems.append(f'{ep.id}: a line had to move {far:.2f} s to fit the live video')
    ends = sorted((l['at'], l['at'] + l['dur']) for l in ep.L.values())
    if any(b[0] < a[1] - 0.05 for a, b in zip(ends, ends[1:])):
        problems.append(f'{ep.id}: two lines run into each other')
    if under < 12:
        problems.append(f'{ep.id}: music only {under:.1f} dB under the voices')
    if hiss > 3 or np.abs(new).max() > 0.99:
        problems.append(f'{ep.id}: hiss {hiss:.1f}% or clipping')
    print('  least alike or most moved:', {i: (round(like, 2), round(move, 2)) for i, (like, move) in fit.items()
                                            if like < 0.95 or abs(move) > 0.02})
    if problems:
        sys.exit('\n'.join(problems))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', live, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-shortest', out], check=True)
    os.remove(wav)


if __name__ == '__main__':
    main(*sys.argv[1:4])
