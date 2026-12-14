"""Procedural music + SFX (numpy). Two moods: 'mystic' (tanpura drone, bansuri, bells) and 'fun' (marimba, pizzicato, shaker)."""
import numpy as np
SR = 44100
rng = np.random.default_rng(7)

def t_(d): return np.arange(int(d * SR)) / SR

def env(n, a=0.01, r=0.3):
    e = np.ones(n); ai = max(1, int(a * SR)); ri = max(1, min(n, int(r * SR)))
    e[:ai] = np.linspace(0, 1, ai); e[-ri:] *= np.linspace(1, 0, ri); return e

def reverb(x, secs=2.5, mix=0.35, seed=1):
    r = np.random.default_rng(seed); n = int(secs * SR)
    ir = r.standard_normal(n) * np.exp(-np.linspace(0, 7, n)); ir /= np.sqrt((ir ** 2).sum())
    L = len(x) + n; N = 1 << (L - 1).bit_length()
    y = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:len(x)]
    return (1 - mix) * x + mix * y * 0.6

def add(buf, sig, at):
    i = int(at * SR); j = min(len(buf), i + len(sig))
    if i < len(buf): buf[i:j] += sig[:j - i]

# ---------- instruments ----------
def tanpura_pluck(f, d=3.2):
    t = t_(d); s = np.zeros_like(t)
    for h in range(1, 14):
        s += (1 / h ** 0.9) * np.sin(2 * np.pi * f * h * t + rng.random()) * np.exp(-t * (0.6 + h * 0.08)) * (1 + 0.3 * np.sin(2 * np.pi * (0.7 + h * 0.13) * t))
    return s * env(len(t), 0.02, 0.6) * 0.18

def bansuri(f, d):
    t = t_(d); vib = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * t) * np.clip(t / 0.4, 0, 1)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    s = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    s += 0.05 * rng.standard_normal(len(t)) * (0.5 + 0.5 * np.sin(ph))
    return s * env(len(t), 0.12, min(0.5, d * 0.5)) * 0.16

def bell(f, d=4.0):
    t = t_(d); s = np.zeros_like(t)
    for m, a, dec in ((1, 1, 1.2), (2.76, .5, 2), (5.4, .3, 3), (8.9, .15, 4)):
        s += a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * dec)
    return s * env(len(t), 0.002, 0.5) * 0.12

def marimba(f, d=0.5):
    t = t_(d)
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + 0.3 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 30)
    return s * env(len(t), 0.002, 0.05) * 0.22

def pizz(f, d=0.35):
    t = t_(d); s = sum((1 / h) * np.sin(2 * np.pi * f * h * t) for h in range(1, 6)) * np.exp(-t * 14)
    return s * env(len(t), 0.003, 0.05) * 0.2

def shaker(d=0.08):
    n = int(d * SR); return rng.standard_normal(n) * np.exp(-np.linspace(0, 8, n)) * 0.04

def midi(m): return 440 * 2 ** ((m - 69) / 12)

# ---------- music beds ----------
def mystic(dur, seed=0):
    r = np.random.default_rng(seed); buf = np.zeros(int(dur * SR) + SR * 4)
    sa = 146.83  # D
    cyc = [sa * 0.75, sa, sa, sa / 2]  # low Pa, Sa, Sa, low Sa
    t = 0.0
    while t < dur:
        for f in cyc: add(buf, tanpura_pluck(f), t); t += 0.75
    # pad
    tt = np.arange(len(buf)) / SR
    pad = (np.sin(2 * np.pi * sa / 2 * tt) + 0.5 * np.sin(2 * np.pi * sa * 1.5 / 2 * tt)) * 0.03 * (0.7 + 0.3 * np.sin(2 * np.pi * 0.05 * tt))
    buf += pad
    # bansuri phrases (Bhupali: S R G P D)
    scale = [62, 64, 66, 69, 71, 74, 76, 78]
    t = 2.0
    while t < dur - 3:
        n = r.integers(3, 6); i = r.integers(0, 5)
        for _ in range(n):
            d = float(r.choice([0.6, 0.9, 1.2, 1.8]))
            add(buf, bansuri(midi(scale[i] + 12), d + 0.2), t); t += d
            i = int(np.clip(i + r.integers(-2, 3), 0, len(scale) - 1))
        t += float(r.uniform(3, 6))
    t = 1.0
    while t < dur:
        add(buf, bell(midi(81 + int(r.choice([0, 3, 7]))), 4.5), t); t += float(r.uniform(7, 12))
    return reverb(buf, 3.0, 0.45)[:int(dur * SR)]

def fun(dur, seed=1):
    r = np.random.default_rng(seed); buf = np.zeros(int(dur * SR) + SR)
    bpm = 104; b = 60 / bpm
    prog = [(62, [62, 66, 69]), (67, [67, 71, 74]), (69, [69, 73, 76]), (62, [62, 66, 69])]
    mel = [74, 76, 78, 81, 78, 76, 74, None, 76, 78, 76, 74, 71, None, 69, None]
    t = 0.0; bar = 0
    while t < dur:
        root, chord = prog[bar % 4]
        for beat in range(4):
            tb = t + beat * b
            add(buf, pizz(midi(root - 12) if beat % 2 == 0 else midi(root - 5)), tb)
            add(buf, shaker(), tb + b / 2)
            if beat in (1, 3):
                for k, m in enumerate(chord): add(buf, marimba(midi(m), 0.4) * 0.5, tb + k * 0.02)
        if bar % 2 == 1:
            for k in range(8):
                m = mel[(k + (bar // 2) * 8) % len(mel)]
                if m and r.random() < .85: add(buf, marimba(midi(m)), t + k * b / 2)
        t += 4 * b; bar += 1
    return reverb(buf, 0.8, 0.15)[:int(dur * SR)]

# ---------- sfx ----------
def sfx(name):
    if name == "powerdown":
        t = t_(1.4); f = 120 * np.exp(-t * 1.2); s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.5) * 0.4
        s[:int(.05 * SR)] += rng.standard_normal(int(.05 * SR)) * 0.3; return s
    if name == "powerup":
        t = t_(1.0); f = 80 + 300 * t; return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), .05, .3) * 0.25
    if name == "boing":
        t = t_(0.7); f = 220 + 160 * np.sin(2 * np.pi * 9 * t) * np.exp(-t * 4); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 4) * 0.35
    if name == "twinkle":
        out = np.zeros(int(2.0 * SR))
        for k, m in enumerate([88, 91, 95, 100, 103]): add(out, bell(midi(m), 1.6) * 1.5, k * 0.12)
        return out
    if name == "sting":  # comedic 'wah-wah' style low
        out = np.zeros(int(1.6 * SR))
        for k, m in enumerate([55, 54, 53]): add(out, pizz(midi(m), 0.5) * 1.6, k * 0.3)
        add(out, pizz(midi(52), 0.9) * 1.6, 0.9); return out
    if name == "pop":
        t = t_(0.15); return np.sin(2 * np.pi * (600 + 900 * t) * t) * np.exp(-t * 40) * 0.4
    if name == "whoosh":
        n = int(0.8 * SR); x = rng.standard_normal(n); x = np.convolve(x, np.ones(40) / 40, 'same')
        return x * np.sin(np.linspace(0, np.pi, n)) * 0.5
    if name == "scream":
        t = t_(0.9); f = 700 + 200 * np.sin(2 * np.pi * 7 * t); return np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * env(len(t), .02, .3) * 0.06
    if name == "crickets":
        out = np.zeros(int(6 * SR)); t0 = 0.0
        while t0 < 5.5:
            for k in range(3):
                tt = t_(0.05); add(out, np.sin(2 * np.pi * 4800 * tt) * np.sin(np.pi * tt / 0.05) * 0.03, t0 + k * 0.07)
            t0 += float(rng.uniform(0.5, 1.1))
        return out
    if name == "gong":
        return bell(midi(45), 6) * 2.5
    raise KeyError(name)

def write_wav(path, x):
    import wave
    x = np.clip(x, -1, 1); st = np.stack([x, x], 1) if x.ndim == 1 else x
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
