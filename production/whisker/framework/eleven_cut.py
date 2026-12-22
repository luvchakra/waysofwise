"""Cut the long ElevenLabs takes of an episode into one file per line.

    python3 eleven_cut.py ep01 <folder with ep01_<role>.mp3 takes>

Reads eleven/takes-<id>.json (which lines are in which take, in order) and eleven/cuts-<id>.json
({role: {line id: [start, end]}}, seconds in the take, silence outside the words). Pauses inside a
line longer than MAX_PAUSE are shortened. The cut is lossless until the one mp3 encode; no effects.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SR = 44100
PAD = 0.05
MAX_PAUSE = 0.85
QUIET_DB = -45


def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def shorten_pauses(x):
    hop = SR // 100
    n = len(x) // hop
    db = 20 * np.log10(np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-7)
    keep = np.ones(len(x), bool)
    i = 0
    while i < n:
        j = i
        while j < n and db[j] < QUIET_DB:
            j += 1
        extra = (j - i) / 100 - MAX_PAUSE
        if extra > 0:
            mid = (i + j) * hop // 2
            half = int(extra * SR / 2)
            keep[mid - half:mid + half] = False
        i = max(j, i + 1)
    return x[keep]


def cut(x, a, b):
    y = shorten_pauses(x[max(0, int((a - PAD) * SR)):int((b + PAD) * SR)].copy())
    f = int(0.012 * SR)
    ramp = np.linspace(0, 1, f, dtype=np.float32)
    y[:f] *= ramp
    y[-f:] *= ramp[::-1]
    return y


def main(ep, folder):
    takes = json.loads((HERE / f'eleven/takes-{ep}.json').read_text())
    cuts = json.loads((HERE / f'eleven/cuts-{ep}.json').read_text())
    for take in takes:
        x = load(Path(folder) / f"{ep}_{take['role']}.mp3")
        for line in take['lines']:
            y = cut(x, *cuts[take['role']][line['id']])
            out = HERE / line['file']
            out.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                            '-c:a', 'libmp3lame', '-b:a', '160k', str(out)], input=y.tobytes(), check=True)
            print(f"{take['role']:9}{line['id']:5}{len(y) / SR:6.2f}s  {line['file']}")


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
