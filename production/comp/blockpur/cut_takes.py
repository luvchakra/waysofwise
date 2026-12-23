#!/usr/bin/env python3
"""Cuts the long ElevenLabs takes into one mp3 per line (voices/<id>/<line id>.mp3).

    python3 cut_takes.py <folder with <take name>.mp3> [take name ...]

takes.json lists every take: its voice, its prompt (the lines joined by blank lines) and the lines in order. One take
holds a voice's lines for several episodes, so 20 episodes need about 30 generations instead of 500.
The cut points are pauses. cuts.json, {"<take>": {"<line index>": seconds}}, says where each line starts: it comes from
"Computers take timings" (time_takes.py listens to the take). Never cut without it: matching pauses to text lengths
alone was wrong for about a third of the lines. Lines it doesn't name are placed by the best match of pauses to text
lengths. "Computers voice check" then listens to every line. Lossless until the one mp3 encode.
"""
import json, os, re, subprocess, sys
import numpy as np

ROOT = os.path.dirname(os.path.abspath(__file__))
SR, HOP = 44100, 441
PAD, MAX_PAUSE = 0.06, 0.8


def load(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                       capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).copy()


def pauses(x, thr=-42, least=0.16):
    """[(start, end)] of the quiet stretches, relative to the take's own level."""
    n = len(x) // HOP
    db = 20 * np.log10(np.sqrt((x[:n * HOP].reshape(n, HOP) ** 2).mean(1)) + 1e-7)
    q = db < np.percentile(db, 95) + thr + 12
    out, i = [], 0
    while i < n:
        if not q[i]:
            i += 1
            continue
        j = i
        while j < n and q[j]:
            j += 1
        if (j - i) * 0.01 >= least:
            out.append((i * 0.01, j * 0.01))
        i = j
    return out


def weight(text):
    """About how long a line takes to say (letters; numbers of stops add pauses; a tag adds a little)."""
    t = re.sub(r'\[[^\]]*\]', '', text)
    return len(re.sub(r'[\u093e-\u094d\u0900-\u0903]', '', t)) + 5 * len(re.findall(r'[.!?,]+', t)) + 4 * text.count('[')


def split(x, texts, fixed=None):
    fixed = {int(k): v for k, v in (fixed or {}).items()}
    ps = pauses(x)
    t0 = ps[0][1] if ps and ps[0][0] < 0.05 else 0.0
    t1 = ps[-1][0] if ps and ps[-1][1] > len(x) / SR - 0.1 else len(x) / SR
    inner = [p for p in ps if p[0] > t0 and p[1] < t1]
    # a line said straight after the one before has no pause: its start in cuts.json is a cut point all the same
    inner = sorted(inner + [(v - 0.1, v) for v in fixed.values() if t0 < v < t1 and all(abs(p[1] - v) > 0.1 for p in ps)],
                   key=lambda p: p[1])
    w = np.array([weight(t) for t in texts], float)
    rate = (t1 - t0) / w.sum()
    # points: 0 = start, 1..m = inner pauses, m+1 = end
    ends = [None] + [p[0] for p in inner] + [t1]
    starts = [t0] + [p[1] for p in inner]
    m, n = len(inner), len(texts)
    best = np.full((n + 1, m + 2), 1e9)
    back = np.zeros((n + 1, m + 2), int)
    best[0][0] = 0
    for i in range(1, n + 1):
        for j in range(i, m + 2):
            if (i == n) != (j == m + 1):
                continue
            for k in range(i - 1, j):
                if best[i - 1][k] >= 1e9:
                    continue
                if i - 1 in fixed and abs(starts[k] - fixed[i - 1]) > 0.35:
                    continue
                d = ends[j] - starts[k]
                want = w[i - 1] * rate
                c = (d - want) ** 2 / (0.35 + 0.35 * want)
                if j <= m:
                    c += 1.3 * max(0, 0.9 - (inner[j - 1][1] - inner[j - 1][0])) ** 2 * 4   # a blank line is a long pause
                if best[i - 1][k] + c < best[i][j]:
                    best[i][j], back[i][j] = best[i - 1][k] + c, k
    cuts, j = [], m + 1
    for i in range(n, 0, -1):
        k = back[i][j]
        cuts.append((starts[k], ends[j], (inner[j - 1][1] - inner[j - 1][0]) if j <= m else 9))
        j = k
    return cuts[::-1], rate, w


def shorten(x):
    n = len(x) // HOP
    db = 20 * np.log10(np.sqrt((x[:n * HOP].reshape(n, HOP) ** 2).mean(1)) + 1e-7)
    keep, i = np.ones(len(x), bool), 0
    while i < n:
        j = i
        while j < n and db[j] < -45:
            j += 1
        extra = (j - i) / 100 - MAX_PAUSE
        if extra > 0:
            mid, half = (i + j) * HOP // 2, int(extra * SR / 2)
            keep[mid - half:mid + half] = False
        i = max(j, i + 1)
    return x[keep]


def main(folder, only=()):
    takes = json.load(open(f'{ROOT}/takes.json'))
    fp = f'{ROOT}/cuts.json'
    fixed = json.load(open(fp)) if os.path.exists(fp) else {}
    for tk in takes:
        f = os.path.join(folder, tk['name'] + '.mp3')
        if (only and tk['name'] not in only) or not os.path.exists(f):
            continue
        x = load(f)
        cuts, rate, w = split(x, [l['text'] for l in tk['lines']], fixed.get(tk['name']))
        print(f"== {tk['name']} {len(x) / SR:.1f}s")
        for l, (a, b, gap), wi in zip(tk['lines'], cuts, w):
            y = shorten(x[max(0, int((a - PAD) * SR)):int((b + PAD * 2) * SR)].copy())
            r = np.linspace(0, 1, int(0.012 * SR), dtype=np.float32)
            y[:len(r)] *= r; y[-len(r):] *= r[::-1]
            out = f"{ROOT}/voices/{l['ep']}/{l['id']}.mp3"
            os.makedirs(os.path.dirname(out), exist_ok=True)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a',
                            'libmp3lame', '-b:a', '128k', out], input=y.tobytes(), check=True)
            q = (b - a) / (wi * rate)
            print(f"{l['ep']} {l['id']:3} {a:6.2f}-{b:6.2f} gap {gap:4.2f} x{q:4.2f}{' ?' if not 0.6 < q < 1.6 or gap < 0.4 else '  '} {l['text'][:60]}")


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
