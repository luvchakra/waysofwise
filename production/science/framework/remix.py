#!/usr/bin/env python3
"""New soundtrack for a finished episode, without drawing a single frame again (Kunal, 2026-12-26: new music, same voices).

  python3 remix.py stories/ep01_cat.py live.mp4 out.mp4

Rebuilds the episode's sound with the recorded music (wos/cuesheet.py) and puts it under the picture of live.mp4, which is
copied untouched. It refuses when that could go wrong:
  - the story's length is not the video's length (mouths and captions would drift);
  - the voices made here are not the ones in the live video (the old mix is rebuilt too and compared with the live sound);
  - a funny sting would cover a spoken line, the music is too loud under speech, or the sound clips or hisses.
"""
import importlib.util, os, subprocess, sys
import numpy as np, soundfile as sf
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from wos import score
from wos.engine import FPS


def load(path):
    spec = importlib.util.spec_from_file_location('story', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.EP.build()


def sound(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(score.SR), '-f', 'f32le', '-'],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def likeness(a, b):
    """How alike two sounds are (1 = the same), allowing the small start delay an mp4 adds."""
    n = 1 << 22
    n = min(n, len(a), len(b))
    a, b = a[:n], b[:n]
    c = np.fft.irfft(np.fft.rfft(a, 2 * n) * np.conj(np.fft.rfft(b, 2 * n)))
    near = np.concatenate([c[:4000], c[-4000:]])
    return float(near.max() / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9))


def db(x):
    return 20 * np.log10(x + 1e-9)


def main(story, live, out):
    ep = load(story)
    length = float(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=duration', '-of',
                                   'csv=p=0', live], capture_output=True, text=True, check=True).stdout.strip().strip(','))
    want = int(ep.total * FPS) / FPS
    if abs(length - want) > 1.5 / FPS:
        sys.exit(f'{ep.id}: the live video is {length:.2f} s but the story is {want:.2f} s now; render it again instead')
    problems = score.check_sheet(ep)
    wav = out + '.wav'
    score.RECORDED = False
    score.build_audio(ep, wav)
    old = sf.read(wav)[0].mean(1)
    same = likeness(sound(live), old)
    score.RECORDED = True
    m = score.build_audio(ep, wav)
    new = sf.read(wav)[0]
    talk = m.act > 0.5
    talk &= np.abs(m.vo) > 0
    duck = 1 - score.CUE_DUCK
    under = db(np.sqrt((m.vo[talk] ** 2).mean())) - db(np.sqrt(((m.cues[talk] * duck) ** 2).mean()))
    P = np.abs(np.fft.rfft(new.mean(1))) ** 2
    fr = np.fft.rfftfreq(len(new), 1 / score.SR)
    hiss = 100 * P[fr > 11000].sum() / P.sum()
    print(f'{ep.id}: {want:.1f} s, voices like the live video {same:.3f}, speech over music {under:.1f} dB, '
          f'sound above 11 kHz {hiss:.2f}%, peak {np.abs(new).max():.2f}, voice level against before '
          f'{db(m.gain / m_gain_old(ep, old, m)):+.1f} dB')
    if same < 0.9:
        problems.append(f'{ep.id}: the voices made here differ from the live video ({same:.3f})')
    if under < 12:
        problems.append(f'{ep.id}: music only {under:.1f} dB under the voices')
    if hiss > 3 or np.abs(new).max() > 0.99:
        problems.append(f'{ep.id}: hiss {hiss:.1f}% or clipping')
    if problems:
        sys.exit('\n'.join(problems))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', live, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-shortest', out], check=True)
    os.remove(wav)


def m_gain_old(ep, old, m):
    """Gain the old mix gave the voices: least squares of the old sound on the voice track."""
    v = m.vo[:len(old)]
    return float((v * old[:len(v)]).sum() / (v * v).sum())


if __name__ == '__main__':
    main(*sys.argv[1:4])
