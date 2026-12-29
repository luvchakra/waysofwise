"""Score kit: tanpura bed, bansuri phrases (Raag Bhupali), pads, tabla-ish pulse, plucks, SFX, VO mix.

Moods (set per shot with music='...', lasting until the next change):
  intro, calm, tension, reveal, playful, sad, wise, finale, none
SFX names (per shot sfx=[(t_local, name), ...]):
  splash, crow, footsteps, whoosh, tap, drips, meow, thud, bell
"""
import os, re, subprocess, tempfile
import numpy as np, soundfile as sf
from scipy.signal import lfilter, fftconvolve, resample_poly

SR = 44100
SA = 146.83
RATIO = {'S': 1, 'R': 9 / 8, 'G': 5 / 4, 'P': 3 / 2, 'D': 5 / 3}


def hz(sw, o=0):
    return SA * RATIO[sw] * 2 ** o


def lp(x, c):
    a = np.exp(-2 * np.pi * c / SR)
    return lfilter([1 - a], [1, -a], x)


def adsr(n, a, d, s, r):
    t = np.arange(n) / SR
    e = np.minimum(t / max(a, 1e-4), 1) * (s + (1 - s) * np.exp(-np.maximum(t - a, 0) / max(d, 1e-4)))
    return e * np.clip((n / SR - t) / max(r, 1e-4), 0, 1)


VO_RMS = 0.2        # speech level of every line before the final normalise
MUSIC_DUCK = 0.68   # music falls to 32% under speech
SFX_DUCK = 0.5      # rain and effects fall to 50% under speech


LOUDNESS = -15.0   # LUFS for the whole episode: voices sound close on a phone, and level with the series intro (-14)


def loudness(path):
    """Integrated loudness (EBU R128) of a file, in LUFS."""
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128=framelog=quiet', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])


class Mix:
    def __init__(self, total, seed=1):
        self.loud = False   # True = master at LOUDNESS (episodes with ElevenLabs voices)
        self.N = int((total + 0.5) * SR)
        self.total = total
        self.mus = np.zeros(self.N)
        self.sfx = np.zeros(self.N)
        self.vo = np.zeros(self.N)
        self.act = np.zeros(self.N)
        self.rng = np.random.default_rng(seed)

    def add(self, buf, t, sig, g=1.0):
        i = int(t * SR)
        if i < 0:
            sig, i = sig[-i:], 0
        if i >= self.N:
            return
        j = min(self.N, i + len(sig))
        buf[i:j] += sig[:j - i] * g

    # ---- instruments
    def tanpura_pluck(self, f, dur=3.2):
        n = int(dur * SR)
        t = np.arange(n) / SR
        sig = np.zeros(n)
        for h in range(1, 16):
            swell = (1 - np.exp(-t * 3)) * np.exp(-t * (0.6 + h * 0.05))
            sig += (1 / h ** 0.9) * (0.35 + 0.65 * swell) * np.exp(-t * (0.8 + h * 0.08)) * \
                np.sin(2 * np.pi * f * h * t * (1 + 0.0004 * h) + self.rng.random() * 6.28)
        return sig * adsr(n, 0.01, 2.0, 0.3, 0.6)

    def flute(self, f, dur, f_from=None):
        n = int(dur * SR)
        t = np.arange(n) / SR
        fr = np.full(n, f) if not f_from else f_from + (f - f_from) * np.clip(t / 0.12, 0, 1)
        v = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * t) * np.clip((t - 0.25) / 0.4, 0, 1)
        ph = 2 * np.pi * np.cumsum(fr * v) / SR
        sig = np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.05 * np.sin(3 * ph)
        sig += lp(self.rng.standard_normal(n), 2500) * 0.12 * (0.5 + 0.5 * np.exp(-t * 8))
        return sig * adsr(n, 0.09, 0.6, 0.8, min(0.35, dur * 0.4))

    def pad(self, freqs, dur, bright=900):
        n = int(dur * SR)
        t = np.arange(n) / SR
        sig = np.zeros(n)
        for f in freqs:
            for det in (-0.004, 0, 0.005):
                ph = f * (1 + det) * t + self.rng.random()
                sig += 2 * (ph % 1) - 1
        return lp(lp(sig, bright), bright * 1.5) / len(freqs) * adsr(n, 1.5, 3, 0.9, 2.0)

    def pluck(self, f, dur=1.6, bright=1.0):
        n = int(dur * SR)
        t = np.arange(n) / SR
        sig = sum(np.sin(2 * np.pi * f * h * t) / h ** 1.3 * np.exp(-t * (3 + h * 1.5 * bright)) for h in range(1, 7))
        return sig * adsr(n, 0.002, 0.5, 0, 0.2)

    def drum(self, kind):
        n = int(0.6 * SR)
        t = np.arange(n) / SR
        if kind == 'dha':
            f = 90 * np.exp(-t * 3) + 60
            return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6) + np.sin(2 * np.pi * 420 * t) * np.exp(-t * 12) * 0.4
        return np.sin(2 * np.pi * 520 * t) * np.exp(-t * 18) * 0.7 + lp(self.rng.standard_normal(n), 3000) * np.exp(-t * 40) * 0.3

    def phrase(self, t0, notes, g=0.09, bpm=60, t_end=None):
        t, prev, beat = t0, None, 60 / bpm
        for sw, o, b in notes:
            if t_end and t > t_end - 0.5:
                break
            if sw == '-':
                t += b * beat
                prev = None
                continue
            f = hz(sw, o)
            self.add(self.mus, t, self.flute(f, b * beat + 0.15, prev), g)
            prev = f
            t += b * beat
        return t

    # ---- moods
    PHRASES = {
        'intro': [[('G', 0, 1), ('R', 0, .5), ('S', 0, .5), ('D', -1, 1), ('S', 0, 2), ('-', 0, .5), ('R', 0, .5), ('G', 0, .5), ('P', 0, 1.5), ('G', 0, .5), ('R', 0, 1), ('S', 0, 2.5)]],
        'calm': [[('S', 0, 3), ('-', 0, 1), ('D', -1, 1), ('S', 0, 1), ('R', 0, 2), ('G', 0, 3)],
                 [('G', 0, 2), ('R', 0, 1), ('S', 0, 3), ('-', 0, 2), ('P', -1, 1), ('D', -1, 1), ('S', 0, 3)]],
        'wise': [[('P', 0, 1.5), ('G', 0, .5), ('R', 0, 1), ('G', 0, 1), ('S', 0, 3)],
                 [('D', -1, 1), ('S', 0, 1), ('R', 0, 1), ('G', 0, 2), ('R', 0, 1), ('S', 0, 3)]],
        'sad': [[('D', -1, 2), ('P', -1, 2), ('G', -1, 3), ('-', 0, 1), ('P', -1, 1), ('D', -1, 1), ('S', 0, 3)]],
        'playful': [[('S', 0, .5), ('R', 0, .5), ('G', 0, .5), ('P', 0, .5), ('G', 0, .5), ('R', 0, .5), ('S', 0, 1), ('-', 0, .5), ('G', 0, .5), ('P', 0, .5), ('D', 0, .5), ('P', 0, 1.5)]],
        'finale': [[('G', 0, 1), ('P', 0, 1), ('D', 0, 1), ('S', 1, 2), ('D', 0, .5), ('P', 0, .5), ('G', 0, 1), ('R', 0, 1), ('S', 0, 3)]],
    }
    CHORDS = {
        'intro': ['D'], 'calm': ['D', 'Bm'], 'wise': ['Bm', 'Asus', 'D'], 'sad': ['Bm', 'Gish'], 'playful': ['D', 'Asus'],
        'finale': ['D'], 'reveal': ['Dhigh'], 'tension': ['dark'],
    }

    def chord(self, name):
        return {'D': [hz('S', -1), hz('P', -1), hz('G')],
                'Bm': [hz('D', -2), hz('S', -1), hz('G', -1), hz('D', -1)],
                'Asus': [hz('P', -2), hz('R', -1), hz('D', -1)],
                'Gish': [hz('D', -2) * 0.9, hz('R', -1), hz('S', -1)],
                'Dhigh': [hz('S'), hz('G'), hz('P'), hz('S', 1)],
                'dark': [hz('S', -2), hz('R', -1) * 0.94, hz('P', -2)]}[name]

    def mood(self, name, t0, t1):
        if name == 'none' or t1 - t0 < 0.3:
            return
        d = t1 - t0
        rng = self.rng
        chords = self.CHORDS.get(name, ['D'])
        seg = d / len(chords)
        for k, c in enumerate(chords):
            self.add(self.mus, t0 + k * seg - 0.3, self.pad(self.chord(c), seg + 1.6, 1600 if name in ('reveal', 'finale') else 750),
                     0.06 if name != 'tension' else 0.065)
        if name == 'tension' or name == 'playful':
            bpm = 96 if name == 'tension' else 108
            pat = ['dha', 'na', '-', 'na', 'dha', '-', 'na', 'na'] if name == 'tension' else ['dha', '-', 'na', 'na', 'dha', 'na', '-', 'na']
            t, k = t0, 0
            while t < t1 - 0.3:
                p = pat[k % 8]
                if p != '-':
                    self.add(self.mus, t, self.drum(p), (0.10 if p == 'dha' else 0.06) * (0.8 if name == 'playful' else 1))
                if name == 'tension' and k % 2 == 0:
                    self.add(self.mus, t, self.pluck(hz('S', -1) if (k // 4) % 2 == 0 else hz('R', -1) * 0.94, 0.5), 0.05)
                if name == 'playful' and k % 4 == 0:
                    self.add(self.mus, t, self.pluck(hz(['S', 'G', 'P', 'D'][(k // 4) % 4], 1), 0.8), 0.04)
                t += 60 / bpm / 2
                k += 1
        if name == 'reveal':
            for i, sw in enumerate(['S', 'R', 'G', 'P', 'D', 'S', 'R', 'G', 'P', 'D']):
                self.add(self.mus, t0 + 0.4 + i * 0.24, self.pluck(hz(sw, 0 if i < 5 else 1), 2.2, 0.6), 0.07)
        if name in self.PHRASES:
            ph = self.PHRASES[name][rng.integers(len(self.PHRASES[name]))]
            bpm = {'intro': 62, 'calm': 55, 'wise': 58, 'sad': 50, 'playful': 92, 'finale': 66}[name]
            g = {'intro': 0.09, 'finale': 0.08}.get(name, 0.06)
            self.phrase(t0 + 0.4, ph, g, bpm, t_end=t1 + 1.5)
        if name == 'finale':
            t, k = t0 + 0.2, 0
            while t < t1 - 1:
                p = ['dha', '-', 'na', '-', 'dha', 'na', '-', 'na'][k % 8]
                if p != '-':
                    self.add(self.mus, t, self.drum(p), 0.04)
                t += 60 / 84 / 2
                k += 1

    def tanpura(self, t0, t1, g=0.07):
        pat = [hz('P', -1), hz('S'), hz('S'), hz('S', -1)]
        t, k = t0, 0
        while t < t1:
            self.add(self.mus, t, self.tanpura_pluck(pat[k % 4]), g)
            t += 0.72 if k % 4 != 3 else 1.44
            k += 1

    # ---- sfx
    def sfx_at(self, t, name):
        r = self.rng
        if name in FUN:
            return self.fun(t, name)
        if name == 'splash':
            m = int(0.9 * SR); tm = np.arange(m) / SR
            s = lp(r.standard_normal(m), 2200) * np.exp(-tm * 7) * 1.6 + np.sin(2 * np.pi * 70 * tm) * np.exp(-tm * 14) * 0.7
            self.add(self.sfx, t, s, 0.32)
        elif name == 'crow':
            for c in (0.0, 0.55):
                m = int(0.38 * SR); tm = np.arange(m) / SR
                ph = 2 * np.pi * np.cumsum(560 * (1 - 0.25 * tm / 0.38)) / SR
                self.add(self.sfx, t + c, lp(2 * ((ph / 6.283) % 1) - 1, 1800) * adsr(m, 0.02, 0.2, 0.7, 0.08), 0.10)
        elif name == 'footsteps':
            for k in range(8):
                m = int(0.08 * SR); tm = np.arange(m) / SR
                self.add(self.sfx, t + k * 0.18, lp(r.standard_normal(m), 900) * np.exp(-tm * 50), 0.12)
        elif name == 'whoosh':
            m = int(1.6 * SR); tm = np.arange(m) / SR
            self.add(self.sfx, t - 0.9, lp(r.standard_normal(m), 1200) * np.sin(np.pi * tm / 1.6) ** 2, 0.10)
        elif name in ('tap', 'drips'):
            n = 8 if name == 'tap' else 4
            for k in range(n):
                m = int(0.2 * SR); tm = np.arange(m) / SR
                f0 = 1500 if name == 'tap' else r.uniform(1100, 2400)
                d = np.sin(2 * np.pi * np.cumsum(f0 * (1 + 0.5 * np.exp(-tm * 30))) / SR) * np.exp(-tm * 30)
                self.add(self.sfx, t + k * (1.11 if name == 'tap' else r.uniform(0.3, 0.9)), d, 0.07)
        elif name == 'meow':
            m = int(0.7 * SR); tm = np.arange(m) / SR
            f = 500 + 300 * np.sin(np.pi * tm / 0.7)
            ph = 2 * np.pi * np.cumsum(f) / SR
            s = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * adsr(m, 0.05, 0.3, 0.8, 0.15)
            self.add(self.sfx, t, lp(s, 3000), 0.08)
        elif name == 'plop':   # a clean, tonal water plop (no noise burst)
            for dt, f0, g in ((0.0, 260, 0.30), (0.09, 420, 0.14), (0.17, 560, 0.09)):
                m = int(0.22 * SR); tm = np.arange(m) / SR
                d = np.sin(2 * np.pi * np.cumsum(f0 * (1 + 1.4 * tm / 0.22)) / SR) * np.exp(-tm * 22) * np.minimum(tm / 0.004, 1)
                self.add(self.sfx, t + dt, d, g)
        elif name == 'thud':
            m = int(0.5 * SR); tm = np.arange(m) / SR
            self.add(self.sfx, t, np.sin(2 * np.pi * (60 + 40 * np.exp(-tm * 20)) * tm) * np.exp(-tm * 10), 0.3)
        elif name == 'bell':
            m = int(3 * SR); tm = np.arange(m) / SR
            s = sum(np.sin(2 * np.pi * 880 * k * tm) * np.exp(-tm * (1 + k)) / k for k in (1, 2.76, 5.4))
            self.add(self.sfx, t, s, 0.06)

    def rain(self, mask):
        n = self.N
        noise = lp(lp(self.rng.standard_normal(n), 3500), 5000)
        self.sfx += noise * mask * 0.035
        for k in range(int(self.total * 1.6)):
            tt = self.rng.uniform(0, self.total)
            if mask[min(int(tt * SR), n - 1)] < 0.2:
                continue
            m = int(0.12 * SR); tm = np.arange(m) / SR
            f0 = self.rng.uniform(1100, 2400)
            d = np.sin(2 * np.pi * np.cumsum(f0 * (1 + 0.8 * np.exp(-tm * 40))) / SR) * np.exp(-tm * 45)
            self.add(self.sfx, tt, d, 0.03)

    def voice(self, t, path, gain_db=0):
        a, sr = sf.read(path)
        if a.ndim > 1:
            a = a.mean(1)
        if sr != SR:
            a = resample_poly(a, SR, sr)
        # level every line to the same speech loudness (RMS of the voiced part), not just the same peak
        fr = a[:len(a) // 1024 * 1024].reshape(-1, 1024)
        r = np.sqrt((fr ** 2).mean(1)) if len(fr) else np.array([0.1])
        rms = np.sqrt(np.mean(r[r > r.max() * 0.1] ** 2)) + 1e-9
        a = a * (VO_RMS / rms) * 10 ** (gain_db / 20)
        self.add(self.vo, t, a)
        self.add(self.act, t - 0.15, np.ones(len(a) + int(0.4 * SR)))

    def reverb(self, x, secs, wet):
        n = int(secs * SR)
        t = np.arange(n) / SR
        ir = lfilter([0.3], [1, -0.7], self.rng.standard_normal(n) * np.exp(-t * 6.9 / secs))
        ir[:int(0.02 * SR)] = 0
        ir /= np.sqrt(np.sum(ir ** 2))
        return x * (1 - wet) + fftconvolve(x, ir)[:len(x)] * wet * 0.9

    # ---- series rules (whisker/rules.py): recorded cues played once, comic stings
    def fun(self, t, name):
        """Comic music stings, as in The Ways of Science."""
        def glide(f0, f1, d, vib=6.0, g=0.10):
            m = int(d * SR); tm = np.arange(m) / SR
            f = f0 * (f1 / f0) ** (tm / d) * (1 + 0.015 * np.sin(2 * np.pi * vib * tm))
            env = np.minimum(tm / 0.03, 1) * np.clip((d - tm) / 0.08, 0, 1)
            self.add(self.sfx, t, np.sin(2 * np.pi * np.cumsum(f) / SR) * env, g)
        if name == 'slide_up':
            glide(420, 1700, 0.55)
        elif name == 'slide_down':
            glide(1500, 380, 0.7)
        elif name == 'wahwah':
            for k, (f, d) in enumerate([(196, 0.32), (185, 0.32), (175, 0.32), (165, 1.0)]):
                m = int(d * SR); tm = np.arange(m) / SR
                fv = f * (1 + (0.02 * np.sin(2 * np.pi * 5.5 * tm) if d > 0.5 else 0))
                saw = 2 * ((np.cumsum(fv) / SR) % 1) - 1
                w = np.sin(np.pi * np.minimum(tm / min(d, 0.35), 1))
                self.add(self.sfx, t + 0.36 * k, (lp(saw, 500) * (1 - w) + lp(saw, 1900) * w) * adsr(m, 0.03, 0.2, 0.8, 0.12), 0.16)
        elif name == 'sparkle':
            for k in range(9):
                m = int(0.35 * SR); tm = np.arange(m) / SR
                self.add(self.sfx, t + k * 0.06, np.sin(2 * np.pi * self.rng.uniform(2200, 4800) * tm) * np.exp(-tm * 14), 0.05)
        elif name == 'tada':
            from .rules import cue_file
            f = cue_file('triumph')
            if f:
                a = load_cue(f)[:int(2.4 * SR)]
                a[-int(0.5 * SR):] *= np.linspace(1, 0, int(0.5 * SR))
                self.add(self.sfx, t, a, 2.2)
        elif name == 'tiptoe':
            for k, sw in enumerate(['S', 'G', 'S', 'G', 'P']):
                self.add(self.sfx, t + k * 0.22, self.pluck(hz(sw, 0), 0.25, 0.4), 0.07)

    def cue(self, f, t0, t1):
        """A recorded cue from t0, played ONCE (then silence), cut with a fade if the next cue starts first."""
        a = load_cue(f)
        n = min(int((t1 - t0 + 1.0) * SR), len(a))
        out = a[:n].copy()
        fi, fo = min(int(1.0 * SR), n // 3), min(int(2.5 * SR), n // 2)
        out[:fi] *= np.linspace(0, 1, fi)
        out[-fo:] *= np.linspace(1, 0, fo)
        self.add(self.cues, t0 - 0.2, out)
        return len(out)

    def cue_swell(self, f, t):
        """Series rules: a cue that starts at a story moment (sfx name 'cue:<mood>'), e.g. under the last story line so
        the music swells as the story ends. The running cue fades out over 1.5 s; the new one plays once to its end."""
        i0, n = int(max(t, 0) * SR), int(1.5 * SR)
        seg = self.cues[i0:i0 + n]
        seg *= np.linspace(1, 0, len(seg))
        a = load_cue(f) * SWELL_GAIN
        self.cues[i0 + n:i0 + len(a)] = 0   # only the running cue under the swell; later cues stay
        fi, fo = int(0.4 * SR), min(int(2.5 * SR), len(a) // 2)
        a[:fi] *= np.linspace(0, 1, fi)
        a[-fo:] *= np.linspace(1, 0, fo)
        self.add(self.cues, t, a)

    def cue_cut(self, last, t):
        """Fade the running cue out over 2 s from t (a new cue is starting)."""
        i0, n = int(max(t - 0.2, 0) * SR), int(2.0 * SR)
        seg = self.cues[i0:i0 + n]
        seg *= np.linspace(1, 0, len(seg))
        self.cues[i0 + n:] = 0

    def master_clean(self, path):
        """Series rules (the founder, 2026-12-19: "lot of noise in overall sound, clean up the sound properly, remove any
        unnecessary code or filters"). The old master pushed the voices through a tanh soft clipper (voice peaks reached
        ~2x full scale, so loud words distorted) and added reverb to music and effects. Here: no clipper, no reverb, no
        fake stereo delay. Voices, cues and effects are summed, ducked under speech, set so speech peaks sit
        about 3 dB under full scale, and ffmpeg's look-ahead limiter catches the rare peak cleanly."""
        # smooth ducking: gaps under 1.5 s between lines stay ducked, and the level glides (no pumping per line)
        k = int(1.5 * SR)
        act = np.clip(self.act, 0, 1)
        cs = np.concatenate([[0.0], np.cumsum(act)])
        win = cs[np.minimum(np.arange(len(act)) + k // 2, len(act))] - cs[np.maximum(np.arange(len(act)) - k // 2, 0)]
        act = np.maximum(act, win > 0.01 * k)
        act = lp(lp(act.astype(float), 0.8), 0.8)
        cues = getattr(self, 'cues', None)
        cues = cues if cues is not None else np.zeros(self.N)
        mix = self.vo + cues * (1 - CUE_DUCK * act) + self.mus * (1 - MUSIC_DUCK * act) + self.sfx * (1 - SFX_DUCK * act)
        t = np.arange(self.N) / SR
        mix *= np.clip((self.total - t) / 2.0, 0, 1) * np.clip(t / 0.5, 0, 1)
        loud = np.percentile(np.abs(mix), 99.99) + 1e-9
        mix *= 0.7 / loud
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tf:
            raw = tf.name
        sf.write(raw, mix, SR, subtype='FLOAT')
        gain = LOUDNESS - loudness(raw) if self.loud else 0.0
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af',
                        f'volume={gain:.2f}dB,alimiter=limit=0.89:attack=5:release=80:level=disabled', '-ac', '2', '-c:a', 'pcm_s16le', path], check=True)
        os.remove(raw)

    def master(self, path):
        # Voices are DRY: no reverb or room on speech (the founder, 2026-12-11). Music and effects drop well
        # under speech, and the rain/ambience bed is ducked too so nothing hisses behind the words.
        act = lp(np.clip(self.act, 0, 1), 3.0)
        mus = self.reverb(self.mus, 3.0, 0.4) * (1 - MUSIC_DUCK * act)
        if getattr(self, 'cues', None) is not None:
            mus = mus + self.cues * (1 - CUE_DUCK * act)   # recorded cues are already mixed: no added reverb
        sfx = self.reverb(self.sfx, 1.4, 0.2) * (1 - SFX_DUCK * act)
        vo = np.tanh(self.vo / 0.95) * 0.95   # soft ceiling for the rare peak
        dl = int(0.012 * SR)
        L = vo + sfx + mus
        R = vo + sfx + np.concatenate([np.zeros(dl), mus[:-dl]])
        st = np.stack([L, R], 1)
        t = np.arange(self.N) / SR
        st *= (np.clip((self.total - t) / 2.0, 0, 1) * np.clip(t / 0.5, 0, 1))[:, None]
        st = st / np.max(np.abs(st)) * 0.89
        sf.write(path, st, SR)


CUE_RMS = 0.055     # recorded cue level before ducking (speech is VO_RMS)
CUE_DUCK = 0.6      # recorded music falls to 40% under speech
SWELL_GAIN = 2.4    # a story-end swell is the only sound in its last seconds: it sits near speech level
CUE_MIN = 18.0      # a cue plays at least this long before another cue may replace it (no choppy restarts)
FUN = ('slide_up', 'slide_down', 'wahwah', 'sparkle', 'tada', 'tiptoe')
# The founder 2026-12-19: "lot of noise in overall sound": series-rules episodes keep only tonal effects (no noise bursts)
RULES_SFX = FUN + ('bell', 'chirp', 'meow', 'plop', 'drips')


def load_cue(f):
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tf:
        w = tf.name
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f, '-ac', '1', '-ar', str(SR), w], check=True)
    a, _ = sf.read(w); os.remove(w)
    fr = a[:len(a) // 4096 * 4096].reshape(-1, 4096)
    r = np.sqrt((fr ** 2).mean(1))
    return a * CUE_RMS / (np.sqrt(np.mean(r[r > r.max() * 0.1] ** 2)) + 1e-9)


def build_audio(ep, path):
    from .engine import CAST
    from .voices import VOICES
    m = Mix(ep.total, ep.seed)
    m.loud = getattr(ep, 'tts', None) == 'eleven'
    rules = getattr(ep, 'rules', False)
    if rules:
        from .rules import cue_file
        m.cues = np.zeros(m.N)
    else:
        m.tanpura(0, ep.total - 1.0)
    # mood segments (series rules: a cue starts when the mood changes, plays once, then silence)
    segs, cur, t0 = [], 'none' if rules else 'intro', 0.0
    for s in ep.shots:
        if s.music and s.music != cur:
            segs.append((cur, t0, s.start))
            cur, t0 = s.music, s.start
    segs.append((cur, t0, ep.total))
    last_cue = None
    for name, a, b in segs:
        if not rules:
            m.mood(name, a, b)
        elif name != 'none' and b - a >= 0.3:
            # The founder 2026-12-19 "music is choppy": a cue is not restarted for a mood change that comes before it has
            # played out (CUE_MIN s); the running cue carries on, so music never stops and starts every few seconds.
            if last_cue is not None and a - last_cue[0] < CUE_MIN and name != 'finale':
                # the closing cards must not run out in silence: their cue waits for CUE_MIN instead of being dropped
                if b < ep.total or ep.total - (last_cue[0] + CUE_MIN) < 6.0:
                    continue
                a = last_cue[0] + CUE_MIN
            if last_cue is not None and a - last_cue[0] < CUE_MIN:
                m.cue_cut(last_cue, a)
            f = cue_file(name)
            if f:
                last_cue = (a, m.cue(f, a, ep.total if rules else b))
            else:
                m.mood(name, a, b)
    # the story-only ending for episodes without the series rules (the founder 2026-12-19): over the musical hold before the
    # 'end' shot a recorded cue swells (SWELL_GAIN) while the synthesised bed steps aside; the bed returns for the message.
    end = next((x for x in ep.shots if x.name == 'end'), None)
    if not rules and getattr(ep, 'clean', False) and getattr(ep, 'story_hold', 0) and end is not None:
        from .rules import cue_file
        f = cue_file('home')
        if f:
            m.cues = np.zeros(m.N)
            t0 = max(end.start - ep.story_hold - 1.0, 0)
            m.cue_swell(f, t0)
            env = np.ones(m.N)
            i0, i1, i2 = int(t0 * SR), int((t0 + 1.5) * SR), int(end.start * SR)
            env[i0:i1] = np.linspace(1, 0, i1 - i0); env[i1:i2] = 0
            i3 = min(i2 + int(1.5 * SR), m.N); env[i2:i3] = np.linspace(0, 1, i3 - i2)
            m.mus *= env
            i4 = min(i2 + int(1.0 * SR), m.N)   # the swell gives way to the message
            m.cues[i2:i4] *= np.linspace(1, 0, i4 - i2); m.cues[i4:] = 0
    # rain mask
    mask = np.zeros(m.N)
    for s in ep.shots:
        r = s.setkw.get('rain', ep.rain)
        if r:
            mask[int(s.start * SR):int((s.start + s.dur) * SR)] = 1
    if mask.any() and not rules:   # series rules: no rain hiss under the voices
        m.rain(lp(mask, 1.0))
    for s in ep.shots:
        for tl, name in s.sfx:
            if rules and name.startswith('cue:'):   # a music swell at a moment (e.g. the story's last line)
                f = cue_file(name[4:])
                if f:
                    m.cue_swell(f, s.start + (tl() if callable(tl) else tl))
                continue
            if rules and name not in RULES_SFX:   # series rules: no noise-based effects (steps, sizzle, whoosh, thud)
                continue
            m.sfx_at(s.start + (tl() if callable(tl) else tl), name)   # a time may be a function (after a line ends)
        if (s.fade or s.name == 'end') and not rules:
            m.sfx_at(s.start, 'whoosh')
    for i, l in ep.L.items():
        if 'at' not in l:   # a line whose shot this cut leaves out (the Reel copy)
            continue
        m.voice(l['at'], l['path'], VOICES.get(CAST[l['spk']]['voice'], {}).get('gain_db', 0))   # ElevenLabs-only voices have no entry
    if rules or getattr(ep, 'clean', False):
        m.master_clean(path)
    else:
        m.master(path)
