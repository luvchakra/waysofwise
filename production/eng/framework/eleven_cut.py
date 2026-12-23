"""Cut the long ElevenLabs takes of a batch into one file per line.

    python3 eleven_cut.py align inter <folder with <take>.mp3>   # writes eleven/cuts-inter.json
    python3 eleven_cut.py cut inter <folder>                     # writes eleven/mp3/*.mp3

`align` finds every word of the script in the take (pocketsphinx forced alignment, offline and free), then puts each
line's edges in the silence next to its first and last word. Lines it is unsure about are printed: listen to them, or
fix their numbers in the cuts file by hand. `cut` shortens pauses over MAX_PAUSE inside a line and adds no effects.
"""
import json
import re
import subprocess
import sys
from difflib import SequenceMatcher
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SR = 44100
PAD = 0.05
MAX_PAUSE = 0.85
QUIET_DB = -45
NOISY_DB = -55  # a take whose quietest 5% is louder than this has audible room noise

# words the recogniser's dictionary lacks: a rough English spelling in phones
PHONES = {
    'बिट्टू': 'B IH T UW', 'रूमी': 'R UW M IY', 'चोम्पू': 'CH AO M P UW', 'नानू': 'N AA N UW', 'लड्डू': 'L AH D UW',
    'साड़ी': 'S AA R IY', 'शब्दपुर': 'SH AH B D P UH R', "bittu's": 'B IH T UW Z', "nanu's": 'N AA N UW Z',
    'myna': 'M AY N AH', "ma'am": 'M AE M', 'flippy': 'F L IH P IY', 'fastly': 'F AE S T L IY',
    'raja': 'R AA JH AA', 'k-nee': 'K AH N IY', 'k-nife': 'K AH N AY F', 'com-b': 'K OW M B AH',
    'lis-ten': 'L IH S T EH N', 'lamb-b-b': 'L AE M B AH B AH B AH', 'gnat': 'N AE T',
    'diverged': 'D AY V ER JH D', 'catamaran': 'K AE T AH M AH R AE N', 'pyjamas': 'P AH JH AA M AH Z',
    'aunty': 'AA N T IY', "aunty's": 'AA N T IY Z', 'clacked': 'K L AE K T', 'dears': 'D IH R Z',
    'preposition': 'P R EH P AH Z IH SH AH N', 'prepositions': 'P R EH P AH Z IH SH AH N Z',
    'simile': 'S IH M AH L IY', 'wriggling': 'R IH G L IH NG',
    'antonyms': 'AE N T AH N IH M Z', 'bleat': 'B L IY T', 'clonk': 'K L AA NG K', 'eye-land': 'AY L AE N D',
    'fluttery': 'F L AH T ER IY', 'letterbox': 'L EH T ER B AA K S', 'parathas': 'P AH R AA T AH Z',
    'pinches': 'P IH N CH IH Z', 'पराठा': 'P AH R AA T AA', 'लड्डू-full': 'L AH D UW F UH L',
}


def pcm(path, sr=SR):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def level(x, sr=SR):
    hop = sr // 100
    n = len(x) // hop
    return 20 * np.log10(np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-7)


def quiet_level(db):
    """The level below which a take is silent: -45 dB, or a little above its own room tone if that is louder."""
    return max(QUIET_DB, float(np.percentile(db, 5)) + 8)


def tame_noise(x):
    """Only for a voice whose take carries steady room noise (NOISY_DB): learn the noise from the take's own quietest
    moments and turn just that down, by at most 16 dB. Clean takes pass through untouched."""
    db = level(x)
    if np.percentile(db, 5) < NOISY_DB:
        return x
    from scipy.ndimage import uniform_filter
    from scipy.signal import istft, stft
    n, hop = 2048, 512
    _, _, z = stft(x, SR, nperseg=n, noverlap=n - hop)
    power = np.abs(z) ** 2
    energy = power.sum(0)
    noise = power[:, energy < np.percentile(energy, 12)].mean(1, keepdims=True)
    snr = uniform_filter(power, (3, 5)) / (noise * 2.5 + 1e-12)
    gain = np.clip(1 - 1 / np.maximum(snr, 1e-6), 10 ** (-16 / 20), 1)
    _, y = istft(z * uniform_filter(gain, (3, 3)), SR, nperseg=n, noverlap=n - hop)
    return y[:len(x)].astype(np.float32)


def spoken(text):
    t = re.sub(r'\[[^\]]*\]|\{[^}]*\}', ' ', text).lower().replace('\u2019', "'")
    return [w for w in (w.strip(".,!?:;\"'") for w in t.split()) if w]


def align_take(job):
    from pocketsphinx import Config, Decoder
    take, path = job
    unsure = 0
    d = Decoder(Config(lm=None, beam=1e-80, wbeam=1e-60, pbeam=1e-80, loglevel='FATAL'))
    names, owner = [], []
    for k, line in enumerate(take['lines']):
        for w in spoken(line['text']):
            key = w
            if w in PHONES:
                key = f'x{len(PHONES)}_{list(PHONES).index(w)}'
                if d.lookup_word(key) is None:
                    d.add_word(key, PHONES[w], True)
            elif d.lookup_word(w) is None:
                raise ValueError(f'{take["take"]}: add "{w}" to PHONES')
            names.append(key)
            owner.append(k)
    x16 = pcm(path, 16000)
    d.set_align_text(' '.join(names))
    d.start_utt()
    d.process_raw((np.clip(x16, -1, 1) * 32767).astype(np.int16).tobytes(), full_utt=True)
    d.end_utt()
    segs = [s for s in (d.seg() or []) if not s.word.startswith(('<', '[', '+', '(NULL'))]
    pairs = list(zip(segs, owner))
    if len(segs) != len(names):
        # the aligner can drop a word or two of a long take: match the words it did place, and go on if every line has some
        heard = [re.sub(r'\(\d+\)$', '', s.word) for s in segs]
        blocks = SequenceMatcher(None, heard, names, autojunk=False).get_matching_blocks()
        pairs = [(segs[b.a + i], owner[b.b + i]) for b in blocks for i in range(b.size)]
        lost = sorted(set(range(len(names))) - {b.b + i for b in blocks for i in range(b.size)})
        print(f"{take['take']}: {len(segs)} of {len(names)} words placed, not placed: "
              + ', '.join(f"{names[i]} ({take['lines'][owner[i]]['id']})" for i in lost[:12]))
        if len(lost) > 0.02 * len(names) or {k for _, k in pairs} != set(owner):
            print(f"{take['take']}: alignment failed")
            return take['take'], None, 1
    spans = {}
    for s, k in pairs:
        a, b = spans.get(k, (s.start_frame / 100, 0))
        spans[k] = (a, (s.end_frame + 1) / 100)
    db = level(tame_noise(pcm(path)))
    quiet = db < quiet_level(db)
    cuts = {}
    n = len(take['lines'])
    # the split between two lines is the longest silence around the end of one and the start of the next
    splits = [0.0]
    for k in range(n - 1):
        lo, hi = int(spans[k][1] * 100) - 25, int(spans[k + 1][0] * 100) + 25
        best, i = (0, (lo + hi) // 2, (lo + hi) // 2), max(lo, 0)
        while i < min(hi, len(quiet)):
            j = i
            while j < len(quiet) and quiet[j]:
                j += 1
            if j - i > best[0]:
                best = (j - i, i, j)
            i = max(j, i + 1)
        if best[0] < 12:
            unsure += 1
            print(f"CHECK {take['take']} {take['lines'][k]['id']} -> {take['lines'][k + 1]['id']}: "
                  f"only {best[0] * 10} ms of silence near {spans[k][1]:.2f}s")
        splits.append((best[1] + best[2]) / 200)
    splits.append(len(quiet) / 100)
    for k, line in enumerate(take['lines']):
        i, j = int(splits[k] * 100), int(splits[k + 1] * 100)
        loud = np.flatnonzero(~quiet[i:j])
        cuts[line['id']] = [round((i + loud[0]) / 100, 2), round((i + loud[-1] + 1) / 100, 2)]
    print(f"{take['take']}: {n} lines")
    return take['take'], cuts, unsure


def align(batch, folder):
    from multiprocessing import Pool
    jobs = [(t, Path(folder) / f"{t['take']}.mp3") for t in json.loads((HERE / f'eleven/takes-{batch}.json').read_text())]
    for _, p in jobs:
        if not p.exists():
            print('no take yet:', p)
    with Pool(4) as pool:
        got = pool.map(align_take, [j for j in jobs if j[1].exists()], chunksize=1)
    out = {name: cuts for name, cuts, _ in got if cuts}
    (HERE / f'eleven/cuts-{batch}.json').write_text(json.dumps(out, indent=1) + '\n')
    print('to check:', sum(g[2] for g in got))


def shorten_pauses(x, floor):
    hop = SR // 100
    db = level(x)
    n = len(db)
    keep = np.ones(len(x), bool)
    i = 0
    while i < n:
        j = i
        while j < n and db[j] < floor:
            j += 1
        extra = (j - i) / 100 - MAX_PAUSE
        if extra > 0:
            mid = (i + j) * hop // 2
            half = int(extra * SR / 2)
            keep[mid - half:mid + half] = False
        i = max(j, i + 1)
    return x[keep]


def cut(batch, folder):
    cuts = json.loads((HERE / f'eleven/cuts-{batch}.json').read_text())
    for take in json.loads((HERE / f'eleven/takes-{batch}.json').read_text()):
        if take['take'] not in cuts:
            continue
        x = tame_noise(pcm(Path(folder) / f"{take['take']}.mp3"))
        floor = quiet_level(level(x))
        for line in take['lines']:
            a, b = cuts[take['take']][line['id']]
            y = shorten_pauses(x[max(0, int((a - PAD) * SR)):int((b + PAD) * SR)].copy(), floor)
            f = int(0.012 * SR)
            ramp = np.linspace(0, 1, f, dtype=np.float32)
            y[:f] *= ramp
            y[-f:] *= ramp[::-1]
            out = HERE / line['file']
            out.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                            '-c:a', 'libmp3lame', '-b:a', '160k', str(out)], input=y.tobytes(), check=True)
        print(f"{take['take']}: {len(take['lines'])} files")


if __name__ == '__main__':
    {'align': align, 'cut': cut}[sys.argv[1]](sys.argv[2], sys.argv[3])
