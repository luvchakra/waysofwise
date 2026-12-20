"""Automatic audio checks: a render stops if a voice line or the final soundtrack has a whine or a shrill tone.

Why (2026-12-15): Gilli's voice filter ran at the edge MP3's 24 kHz rate with lowpass=f=12000, which is unstable
there, and buried every Gilli line under a loud 12 kHz whine that came and went with her lines. Nobody heard it
before upload. These checks catch that kind of fault, and any other steady tone up high, before a video is made.

What is checked
  * tone:  a narrow line in the spectrum above 5 kHz standing far above the sound around it (a whine, a
           filter ringing, a stuck oscillator). Speech, cymbal-like effects and chalk are broad, so they pass.
  * air:   the share of energy above 11 kHz. Clean speech and the score keep well under 3%.
  * clip:  samples at or past full scale.
Set NUM_AUDIO_CHECK=0 to skip (only to look at a broken render; never for an upload).
"""
import os
import numpy as np
from scipy.signal import welch, stft

TONE_DB = 60.0     # a line this far above the local median (dB) above 5 kHz is a whine...
TONE_NEAR = 15.0   # ...when it is also loud: within this many dB of the loudest part of the sound at that moment
TONE_MIN_S = 0.3   # ...if it lasts at least this long in total (short dings and pings are fine)
AIR_MAX = 0.03     # max share of energy above 11 kHz
CLIP = 0.999


class AudioCheckFailed(RuntimeError):
    pass


def enabled():
    return os.environ.get('NUM_AUDIO_CHECK', '1') != '0'


def _local_median_db(Pdb, f, half=600.0):
    df = f[1] - f[0]
    k = max(3, int(half / df))
    out = np.empty_like(Pdb)
    for i in range(Pdb.shape[0]):
        a, b = max(0, i - k), min(Pdb.shape[0], i + k + 1)
        out[i] = np.median(Pdb[a:b], axis=0)
    return out


def measure(x, sr):
    """Returns dict: tone_db (worst line above 5 kHz vs its surroundings), tone_hz, tone_s (seconds it lasts),
    air (share of energy above 11 kHz), clip (samples at full scale)."""
    x = np.asarray(x, float)
    if x.ndim > 1:
        x = x.mean(1)
    clip = int(np.sum(np.abs(x) >= CLIP))
    if len(x) < 4096 or not np.any(x):
        return dict(tone_db=0.0, tone_hz=0.0, tone_s=0.0, air=0.0, clip=clip)
    f, P = welch(x, sr, nperseg=4096)
    air = float(P[f >= 11000].sum() / (P.sum() + 1e-20))
    f2, t2, Z = stft(x, sr, nperseg=4096, noverlap=2048)
    sel = f2 >= 5000
    Pdb = 20 * np.log10(np.abs(Z[sel]) + 1e-10)
    ex = Pdb - _local_median_db(Pdb, f2[sel])
    Adb = 20 * np.log10(np.abs(Z) + 1e-10)
    loud = Pdb.max(0) > (Adb.max() - 60)            # ignore frames that are silence
    ex[:, ~loud] = 0
    ex[Pdb < Adb.max(0) - TONE_NEAR] = 0             # a line far below the rest of the sound can't be heard
    hop = 2048 / sr
    over = ex > TONE_DB
    per_bin = over.sum(1) * hop                      # seconds each frequency is a line
    i = int(np.argmax(per_bin))
    j = np.unravel_index(np.argmax(ex), ex.shape)
    return dict(tone_db=float(ex[j]), tone_hz=float(f2[sel][j[0]]), tone_s=float(per_bin[i]),
                tone_s_hz=float(f2[sel][i]), air=air, clip=clip)


def problems(m, voice=False):
    out = []
    if m['tone_s'] >= TONE_MIN_S:
        out.append(f"steady tone near {m['tone_s_hz']:.0f} Hz for {m['tone_s']:.1f}s (up to {m['tone_db']:.0f} dB above the sound around it)")
    if m['air'] > AIR_MAX:
        out.append(f"{100 * m['air']:.1f}% of the energy is above 11 kHz (limit {100 * AIR_MAX:.0f}%)")
    if voice and m['clip'] > 0:
        out.append(f"{m['clip']} clipped samples")
    return out


def check_voice(x, sr, label):
    if not enabled():
        return
    p = problems(measure(x, sr), voice=True)
    if p:
        raise AudioCheckFailed(f'voice line {label}: ' + '; '.join(p))


def check_mix(st, sr, label='soundtrack'):
    """Whole soundtrack, in 10 s windows so a short fault is not averaged away."""
    if not enabled():
        return
    st = np.asarray(st, float)
    x = st.mean(1) if st.ndim > 1 else st
    bad = []
    n = int(10 * sr)
    for a in range(0, len(x), n):
        w = x[a:a + n]
        if len(w) < sr:
            continue
        if np.sqrt(np.mean(w ** 2)) < 1e-3:   # under -60 dBFS: a silent stretch (an end card) can't be shrill or whine,
            continue                          # and its 'share above 11 kHz' is only rounding noise
        p = problems(measure(w, sr))
        if p:
            bad.append(f'{a / sr:.0f}-{(a + len(w)) / sr:.0f}s: ' + '; '.join(p))
    if bad:
        raise AudioCheckFailed(f'{label} failed the audio check:\n  ' + '\n  '.join(bad))


if __name__ == '__main__':   # python3 -m num.audiocheck file.wav|file.mp4 ...  (prints the numbers, exits 1 on a fault)
    import sys, subprocess, tempfile, soundfile as sf
    rc = 0
    for p in sys.argv[1:]:
        src = p
        if not p.endswith('.wav'):
            src = tempfile.mktemp(suffix='.wav')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-vn', '-ac', '2', '-ar', '44100', src], check=True)
        x, sr = sf.read(src)
        try:
            check_mix(x, sr, p)
            print('ok  ', p)
        except AudioCheckFailed as e:
            print('FAIL', e)
            rc = 1
    sys.exit(rc)
