"""Puts the narrator's lines (voice/<episode>/*.flac, made by act.py) on the timeline: OUT/vo/*.wav and OUT/timeline.json.
  python3 narrate.py OUT"""
import json
import os
import re
import sys
import numpy as np
import soundfile as sf
import script_gecko as SC

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
GAP = 0.32

os.makedirs(f'{OUT}/vo', exist_ok=True)
t, beats = 0.0, {}
for bid, lines, before, after in SC.BEATS:
    b = dict(start=t, lines=[])
    if bid == 'intro':
        t += SC.INTRO
    t += before
    for i, s in enumerate(lines):
        mood, s = re.match(r'\[(\w+)\] (.*)', s).groups()
        a, sr = sf.read(f'{HERE}/voice/{SC.NAME}/{bid}_{i}.flac', dtype='float32')
        v = np.where(np.abs(a) > 0.012)[0]
        a = a[max(0, v[0] - 500):v[-1] + 2200].copy()
        a[:200] *= np.linspace(0, 1, 200)
        a[-1200:] *= np.linspace(1, 0, 1200)
        loud = np.sqrt(np.mean(a[np.abs(a) > 0.02] ** 2))       # every line equally loud, hushed ones a little softer
        a *= min((0.085 if mood == 'hush' else 0.105) / loud, 0.95 / np.abs(a).max())
        f = f'{bid}_{i}.wav'
        sf.write(f'{OUT}/vo/{f}', a, sr)
        d = len(a) / sr
        b['lines'].append(dict(text=s, mood=mood, file=f, at=round(t, 3), end=round(t + d, 3)))
        t += d + (GAP if i < len(lines) - 1 else 0)
    t += after
    b['end'] = t
    beats[bid] = b
json.dump(dict(total=t, beats=beats), open(f'{OUT}/timeline.json', 'w'), indent=1)
print(f'total {t:.1f} s')
for n, b in beats.items():
    print(n, round(b['start'], 1), [(x['at'], x['end']) for x in b['lines']])
