"""Lays an episode's lines exactly where they are in its finished, live video, so new sound fits the old picture.

The voice engine must be the one that made the live videos (kokoro-onnx 0.4.7, with the Hindi list of that time): 0.6 says
some phrases up to 0.3 s quicker or slower. place() takes the shot times that the live render printed
(rerender/live-timeline.json), then looks for every line in the live sound by its shape (a coarse mel spectrogram).
"""
import json, os, subprocess
import numpy as np

SR, HOP, WIN, BANDS = 16000, 160, 512, 40
REACH = 30          # how far a line may be moved, in hundredths of a second
TIMELINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'rerender', 'live-timeline.json')


def _bank():
    mel, hz = lambda f: 2595 * np.log10(1 + f / 700), lambda m: 700 * (10 ** (m / 2595) - 1)
    p, f = hz(np.linspace(mel(150), mel(6000), BANDS + 2)), np.fft.rfftfreq(WIN, 1 / SR)
    return np.array([np.clip(np.minimum((f - a) / (b - a), (c - f) / (c - b)), 0, None) for a, b, c in zip(p, p[1:], p[2:])])


def shape(path):
    """The mel picture of a sound file."""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vn', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         check=True, capture_output=True).stdout
    x = np.pad(np.frombuffer(raw, np.float32).astype(np.float64), (WIN // 2, WIN))
    frames = np.lib.stride_tricks.sliding_window_view(x, WIN)[::HOP] * np.hanning(WIN)
    return (np.abs(np.fft.rfft(frames)) ** 2 @ _bank().T) ** 0.25


def find(line, whole, at):
    """(likeness 0-1, seconds to move) for the best place of a line near `at`."""
    w, best = line - line.mean(0), (-1.0, 0.0)
    for k in range(-REACH, REACH + 1):
        a = int(round(at * SR / HOP)) + k
        if a < 0 or a + len(w) > len(whole):
            continue
        q = whole[a:a + len(w)]
        q = q - q.mean(0)
        best = max(best, (float((q * w).sum() / np.sqrt((q * q).sum() * (w * w).sum() + 1e-12)), k * HOP / SR))
    return best


def place(ep, video):
    """Moves ep's shots and lines to where they are in the live video. Returns {line: (likeness, seconds moved)}."""
    rows = json.load(open(TIMELINE))[ep.id]
    if [r[0] for r in rows] != [s.name for s in ep.shots]:
        raise SystemExit(f'{ep.id}: the shots of the live video are not the shots of the story')
    whole, out = shape(video), {}
    for s, (_, start, dur) in zip(ep.shots, rows):
        for i in s.line_ids:
            at = ep.L[i]['at'] - s.start + start
            like, move = find(shape(ep.L[i]['path']), whole, at)
            ep.L[i]['at'] = at + move
            out[i] = (like, move)
        s.start, s.dur = start, dur
    ep.total = rows[-1][1] + rows[-1][2]
    return out
