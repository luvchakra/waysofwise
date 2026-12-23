"""Makes the narration (free, on this machine) and the timeline: out/vo/*.wav and out/timeline.json."""
import json
import os
import re
import sys
import numpy as np
import soundfile as sf
import script_gecko as SC
from voice import Teller

OUT = sys.argv[1] if len(sys.argv) > 1 else 'out'
GAP = 0.32

os.makedirs(f'{OUT}/vo', exist_ok=True)
teller = Teller(SC.VOICE, SC.LANG)
t, beats = 0.0, {}
for bid, lines, before, after in SC.BEATS:
    b = dict(start=t, lines=[])
    if bid == 'intro':
        t += SC.INTRO
    t += before
    for i, s in enumerate(lines):
        mood, s = re.match(r'\[(\w+)\] (.*)', s).groups()
        a, sr = teller.say(s.replace('*', ''), mood, SC.S)[:2]
        v = np.where(np.abs(a) > 0.008)[0]
        a = a[max(0, v[0] - 500):v[-1] + 2200].copy()
        a[:200] *= np.linspace(0, 1, 200)
        a[-1200:] *= np.linspace(1, 0, 1200)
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
