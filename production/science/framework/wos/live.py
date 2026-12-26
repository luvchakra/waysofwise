"""Lays an episode's lines exactly where they are in its finished, live video, so new sound fits the old picture.

The voice engines say a line the same way each time, but its length can move by a few hundredths of a second from one
computer to another, and over an episode that adds up. So remix.py takes the shot times that the live render printed
(rerender/live-timeline.json) and then finds each phrase in the live sound by its shape (a coarse mel spectrogram).
"""
import json, os, subprocess, tempfile
import numpy as np, soundfile as sf

SR, HOP, WIN, BANDS = 16000, 160, 512, 40
REACH = 60          # how far a line may be moved, in hundredths of a second
TIMELINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'rerender', 'live-timeline.json')


def _bank():
    mel, hz = lambda f: 2595 * np.log10(1 + f / 700), lambda m: 700 * (10 ** (m / 2595) - 1)
    p, f = hz(np.linspace(mel(150), mel(6000), BANDS + 2)), np.fft.rfftfreq(WIN, 1 / SR)
    return np.array([np.clip(np.minimum((f - a) / (b - a), (c - f) / (c - b)), 0, None) for a, b, c in zip(p, p[1:], p[2:])])


def shape(path, x=None, sr=None):
    """The mel picture of a sound file, or of the samples x."""
    src = ['-i', path] if x is None else ['-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-']
    raw = subprocess.run(['ffmpeg', '-v', 'error', *src, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         check=True, capture_output=True, input=None if x is None else x.astype(np.float32).tobytes()).stdout
    x = np.pad(np.frombuffer(raw, np.float32).astype(np.float64), (WIN // 2, WIN))
    frames = np.lib.stride_tricks.sliding_window_view(x, WIN)[::HOP] * np.hanning(WIN)
    return (np.abs(np.fft.rfft(frames)) ** 2 @ _bank().T) ** 0.25


def find(part, whole, at, near=0.0, reach=REACH):
    """(likeness 0-1, seconds to move) for the best place of a sound near `at`, preferring a move close to `near`."""
    w = part - part.mean(0)
    best, mid = (-1.0, -1.0, 0.0), int(round(near * SR / HOP))
    for k in range(mid - reach, mid + reach + 1):
        a = int(round(at * SR / HOP)) + k
        if a < 0 or a + len(w) > len(whole):
            continue
        q = whole[a:a + len(w)]
        q = q - q.mean(0)
        like = float((q * w).sum() / np.sqrt((q * q).sum() * (w * w).sum() + 1e-12))
        best = max(best, (like - 0.0005 * abs(k - mid), like, k * HOP / SR))
    return best[1:]


def phrases(x, sr):
    """Cuts a line in the middle of its pauses. [(start, end)] in samples; short bits stay with their neighbour."""
    n = sr // 100
    e = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1))
    quiet = e < 0.02 * e.max()
    cuts, i = [0], 0
    while i < len(quiet):
        j = i
        while j < len(quiet) and quiet[j]:
            j += 1
        mid = (i + j) // 2 * n
        if j - i >= 6 and mid - cuts[-1] > 0.5 * sr and len(x) - mid > 0.5 * sr:
            cuts.append(mid)
        i = j + 1
    return list(zip(cuts, cuts[1:] + [len(x)]))


def pace(x, sr, tempo):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af', f'atempo={tempo}',
                          '-f', 'f32le', '-'], check=True, capture_output=True, input=x.astype(np.float32).tobytes()).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def fit_line(path, whole, at):
    """The line with its pauses as long as in the live video: (new path, start, seconds long, likeness, most moved)."""
    x, sr = sf.read(path)
    _, base = find(shape(path), whole, at)
    out, moves, near = [], [], base
    for a, b in phrases(x, sr):
        say = x[a:b]
        like, move = find(shape(None, say, sr), whole, at + a / sr, near, 35)
        if like < 0.88:                # the phrase itself came out a touch quicker or slower: follow the live one
            for tempo in (0.90, 0.92, 0.94, 0.96, 0.98, 1.02, 1.04, 1.06, 1.08, 1.10):
                y = pace(x[a:b], sr, tempo)
                got, m = find(shape(None, y, sr), whole, at + a / sr, near, 35)
                if got > like + 0.03:
                    like, move, say = got, m, y
        near = move
        out.append((a / sr + near, say))
        moves.append(near)
    start = out[0][0]
    y = np.zeros(int(max(t - start + len(p) / sr for t, p in out) * sr) + 1)
    for t, p in out:
        k = int((t - start) * sr)
        y[k:k + len(p)] += p
    new = tempfile.mktemp(suffix='.wav')
    sf.write(new, y, sr)
    like, more = find(shape(new), whole, at + start, 0.0, 5)
    return new, at + start + more, len(y) / sr, like, max(map(abs, moves))


def place(ep, video):
    """Moves ep's shots and lines to where they are in the live video. Returns {line: (likeness, seconds moved)}."""
    rows = json.load(open(TIMELINE))[ep.id]
    if [r[0] for r in rows] != [s.name for s in ep.shots]:
        raise SystemExit(f'{ep.id}: the shots of the live video are not the shots of the story')
    whole, out = shape(video), {}
    for s, (_, start, dur) in zip(ep.shots, rows):
        for i in s.line_ids:
            at = ep.L[i]['at'] - s.start + start
            l = ep.L[i]
            l['path'], l['at'], l['dur'], like, move = fit_line(l['path'], whole, at)
            out[i] = (like, move)
        s.start, s.dur = start, dur
    ep.total = rows[-1][1] + rows[-1][2]
    return out
