#!/usr/bin/env python3
"""Cut the long ElevenLabs takes of a batch into one mp3 per line, and check the cut lines.

    python3 eleven_cut.py <batch> <folder with <name>.mp3 takes>   (needs eleven/heard/<name>.json, "Numbers voices")
    python3 eleven_cut.py --check <batch>                          (needs eleven/heard/lines-*.json)

The recogniser's word times are matched with the script of the whole take; each cut then goes to the middle of the
longest quiet moment between the last word of one line and the first word of the next. Pauses inside a line longer
than MAX_PAUSE are shortened. Lossless until the one mp3 encode, no effects. Every line whose edge is unsure is
printed with CHECK."""
import difflib
import glob
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SR, HOP = 44100, 441
PAD, MAX_PAUSE = 0.06, 0.6
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()


def spell(n):
    if n < 20:
        return [ONES[n]]
    if n < 100:
        return [TENS[n // 10]] + ([ONES[n % 10]] if n % 10 else [])
    if n < 1000:
        return [ONES[n // 100], 'hundred'] + (['and'] + spell(n % 100) if n % 100 else [])
    if n < 100000:
        return spell(n // 1000) + ['thousand'] + (spell(n % 1000) if n % 1000 else [])
    return [str(n)]


def words(t):
    """Words as they sound: '2.25' -> two point two five, '50%' -> fifty percent."""
    t = re.sub(r'\[[^\]]*\]', ' ', t).lower().replace('\u2019', "'").replace('%', ' percent ').replace('°', ' degrees ')
    t = re.sub(r'(?<=\d),(?=\d{3})', '', t)
    out = []
    for w in re.findall(r"\d+\.\d+|\d+|[a-z']+|[\u0900-\u097f]+", t):
        if re.match(r'\d+\.\d', w):
            a, b = w.split('.')
            out += spell(int(a)) + ['point'] + [ONES[int(c)] for c in b]
        elif w.isdigit():
            out += spell(int(w))
        else:
            out.append(w.replace("'", ''))
    return [w.replace('metre', 'meter') for w in out if w]   # the recogniser spells the American way


def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def level(x):
    n = len(x) // HOP
    return 20 * np.log10(np.sqrt((x[:n * HOP].reshape(n, HOP) ** 2).mean(1)) + 1e-7)


def silences(db, quiet, least=0.12):
    """[(start, end)] seconds of every quiet stretch."""
    out, i = [], 0
    while i < len(db):
        j = i
        while j < len(db) and db[j] < quiet:
            j += 1
        if (j - i) * HOP / SR >= least:
            out.append((i * HOP / SR, j * HOP / SR))
        i = max(j, i + 1)
    return out


def shorten(x, quiet):
    keep = np.ones(len(x), bool)
    for a, b in silences(level(x), quiet, MAX_PAUSE):
        extra = b - a - MAX_PAUSE
        mid = int((a + b) / 2 * SR)
        keep[mid - int(extra * SR / 2):mid + int(extra * SR / 2)] = False
    return x[keep]


def edges(take, heard, x):
    """[(start, end, how sure)] of each line of the take."""
    script, owner = [], []
    for k, l in enumerate(take['lines']):
        for w in words(l['text']):
            script.append(w)
            owner.append(k)
    hw, ht = [], []
    for w, a, b in heard:
        ps = words(w)
        for i, p in enumerate(ps):
            hw.append(p)
            ht.append((a + (b - a) * i / len(ps), a + (b - a) * (i + 1) / len(ps)))
    first, last = {}, {}
    for m in difflib.SequenceMatcher(None, script, hw, autojunk=False).get_matching_blocks():
        for d in range(m.size):
            k = owner[m.a + d]
            pos = m.a + d - owner.index(k)
            first.setdefault(k, (ht[m.b + d][0], pos))
            last[k] = (ht[m.b + d][1], owner.count(k) - 1 - pos)
    fixed = json.loads((HERE / 'eleven/cuts.json').read_text())   # edges set by hand: "take ep line": [end, next start]
    db = level(x)
    quiet = np.percentile(db, 95) - 38
    sil = silences(db, quiet)
    n = len(take['lines'])
    cuts, sure = [], []
    for k in range(n - 1):
        hand = fixed.get(f"{take['name']} {take['lines'][k]['ep']} {take['lines'][k]['id']}")
        if hand:
            cuts.append(tuple(hand))
            sure.append(True)
            continue
        if k not in last and k + 1 not in first:
            cuts.append(None)
            sure.append(False)
            continue
        # a line of one name ("Babloo!") that the recogniser spells its own way: look on both sides of it
        (a, miss_a) = last.get(k) or (first[k + 1][0] - 1.0, 0)
        (b, miss_b) = first.get(k + 1) or (last[k][0] + 1.0, 0)
        cand = [(min(e, b + 0.35 + 0.45 * miss_b) - max(s, a - 0.35), s, e) for s, e in sil
                if e > a - 0.35 and s < b + 0.35]
        if not cand:
            cuts.append((a, b))
            sure.append(False)
            continue
        cand.sort(key=lambda c: -(c[2] - c[1]))
        cuts.append(cand[0][1:])
        rival = cand[1][2] - cand[1][1] if len(cand) > 1 else 0
        size = cand[0][2] - cand[0][1]
        sure.append(size > 0.3 and size > 1.25 * rival)
    out = []
    lead = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    tail = sil[-1][0] if sil and sil[-1][1] > len(x) / SR - 0.08 else len(x) / SR
    for k in range(n):
        a = lead if k == 0 else cuts[k - 1] and cuts[k - 1][1]
        b = tail if k == n - 1 else cuts[k] and cuts[k][0]
        out.append((a, b, (k == 0 or sure[k - 1]) and (k == n - 1 or sure[k])))
    return out, quiet


def main(batch, folder):
    unsure = total = 0
    for take in json.loads((HERE / f'eleven/takes-{batch}.json').read_text()):
        x = load(Path(folder) / f"{take['name']}.mp3")
        heard = json.loads((HERE / f"eleven/heard/{take['name']}.json").read_text())
        spans, quiet = edges(take, heard, x)
        for l, (a, b, ok) in zip(take['lines'], spans):
            total += 1
            if a is None or b is None or b - a < 0.3:
                print(f"CHECK {take['name']} {l['ep']} {l['id']}: no edge found ({a}, {b}), not cut")
                unsure += 1
                continue
            y = shorten(x[max(0, int((a - PAD) * SR)):int((b + PAD) * SR)].copy(), quiet)
            ramp = np.linspace(0, 1, int(0.012 * SR), dtype=np.float32)
            y[:len(ramp)] *= ramp
            y[-len(ramp):] *= ramp[::-1]
            out = HERE / l['file']
            out.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-',
                            '-c:a', 'libmp3lame', '-b:a', '160k', str(out)], input=y.tobytes(), check=True)
            rate = len(re.sub(r'\[[^\]]*\]', '', l['text'])) / (len(y) / SR)
            if not ok or not 6 < rate < 24:
                unsure += 1
                print(f"CHECK {take['name']} {l['ep']} {l['id']} {a:.2f}-{b:.2f} {rate:.0f} letters/s  {l['text'][:60]}")
    print(f'{batch}: {total} lines, {unsure} to check')


def check(batch):
    heard = {}
    for f in glob.glob(str(HERE / 'eleven/heard/lines-*.json')):
        heard.update(json.load(open(f)))
    if not any(heard.values()):
        sys.exit('nothing heard yet: push the lines on a voices/num-* branch with eleven/listen.txt first')
    bad = n = 0
    for take in json.loads((HERE / f'eleven/takes-{batch}.json').read_text()):
        for l in take['lines']:
            a, b = words(l['text']), words(heard.get(l['file']) or '')
            m = difflib.SequenceMatcher(None, a, b, autojunk=False)
            bl = [z for z in m.get_matching_blocks() if z.size]
            n += 1
            if bl:
                head, end = bl[0], bl[-1]
                off = abs(head.a - head.b) + abs((len(a) - end.a - end.size) - (len(b) - end.b - end.size))
            if not bl or off >= 1 or m.ratio() < 0.75:
                bad += 1
                print(f"CHECK {take['name']} {l['ep']} {l['id']} {m.ratio():.2f}\n   script: {l['text']}\n   heard:  {heard.get(l['file'])}")
    print(f'{batch}: {n} lines heard, {bad} to check')


if __name__ == '__main__':
    check(sys.argv[2]) if sys.argv[1] == '--check' else main(*sys.argv[1:3])
