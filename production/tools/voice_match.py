#!/usr/bin/env python3
"""Does a newly cloned voice sound like the old recordings? Compares pitch and tone of a few new lines with old ones.

  python3 production/tools/voice_match.py production/sci/framework/eleven/mp3 chipku NEW.mp3 [NEW2.mp3 ...]

Prints the old voice's usual pitch, then for each new line its pitch and its distance to every voice in the folder
(smaller = more alike). The nearest voice must be the one you cloned, at a similar pitch. Needs ffmpeg, numpy, scipy.
It is a first filter for mixed-up samples (2026-12-23: a "Chipku" clone made from Dabba's file), not a replacement for
listening."""
import collections, glob, os, random, subprocess, sys
import numpy as np
from scipy.fft import dct

SR = 16000


def _filters():
    mel = np.linspace(2595 * np.log10(1 + 80 / 700), 2595 * np.log10(1 + 7600 / 700), 32)
    p = 700 * (10 ** (mel / 2595) - 1); f = np.fft.rfftfreq(512, 1 / SR)
    return np.array([np.clip(np.minimum((f - p[i]) / (p[i + 1] - p[i]), (p[i + 2] - f) / (p[i + 2] - p[i + 1])), 0, None)
                     for i in range(30)])


FB = _filters()


def features(path):
    """(median pitch in Hz, tone vector) of the voiced part of a recording."""
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'])
    x = np.frombuffer(raw, np.float32)
    fr = np.lib.stride_tricks.sliding_window_view(x, 1024)[::160]
    level = np.sqrt((fr ** 2).mean(1)); fr = fr[level > level.max() * .15]
    ac = np.fft.irfft(np.abs(np.fft.rfft(fr, 2048)) ** 2)[:, :230]; ac = ac / (ac[:, :1] + 1e-9)
    lag = ac[:, 40:].argmax(1) + 40; ok = ac[np.arange(len(lag)), lag] > .5
    spec = np.abs(np.fft.rfft(fr[:, :512] * np.hanning(512))) ** 2
    c = dct(np.log(spec @ FB.T + 1e-8), norm='ortho')[:, 1:14]
    return (float(np.median(SR / lag[ok])) if ok.any() else 0.0), np.r_[c.mean(0), c.std(0)]


def main():
    folder, role, new = sys.argv[1], sys.argv[2], sys.argv[3:]
    skip = {os.path.realpath(f) for f in new}
    files = collections.defaultdict(list)
    for f in sorted(glob.glob(os.path.join(folder, '*.mp3'))):
        if os.path.realpath(f) not in skip:
            files[os.path.basename(f).rsplit('_', 1)[0]].append(f)
    rnd = random.Random(1)
    ref = {r: [features(f) for f in rnd.sample(fs, min(20, len(fs)))] for r, fs in files.items()}
    sd = np.array([t for v in ref.values() for _, t in v]).std(0) + 1e-9
    centre = {r: np.mean([t / sd for _, t in v], 0) for r, v in ref.items()}
    old = np.median([p for p, _ in ref[role]])
    print(f'{role}: old pitch {old:.0f} Hz')
    bad = 0
    for f in new:
        p, t = features(f)
        d = sorted((round(float(np.linalg.norm(t / sd - c)), 1), r) for r, c in centre.items())
        ok = d[0][1] == role and abs(p / old - 1) < .25; bad += not ok
        print(f"{'OK ' if ok else 'BAD'} {os.path.basename(f)}  {p:.0f} Hz  nearest: " + ', '.join(f'{r} {v}' for v, r in d[:3]))
    sys.exit(bad * 2 > len(new))


if __name__ == '__main__':
    main()
