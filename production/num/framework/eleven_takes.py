#!/usr/bin/env python3
"""Many lines in few ElevenLabs takes, for a batch of episodes (the founder, 2026-12-23: optimise the credits).

    python3 eleven_takes.py <batch name> num11 num12 ...   -> eleven/takes-<batch>.json

One take = one voice, up to MAX letters, its lines in story order with an empty line between them. A line that several
episodes share ("Is it A, B, or C?") is made once. Only lines whose mp3 is missing are listed. Make each take through
the ElevenLabs connector (eleven_v3, stability 0.5, one generation, never retry), save it as <name>.mp3, let the
"Numbers voices" workflow write down when each word is said, then cut with eleven_cut.py."""
import glob
import importlib.util
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
os.chdir(ROOT)
from num import eleven as E, engine   # noqa: E402

MAX = 1900
batch, ids = sys.argv[1], sys.argv[2:]
by, seen = {}, set()
for sid in ids:
    spec = importlib.util.spec_from_file_location('s' + sid, glob.glob(f'stories/{sid}_*.py')[0])
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    for i in m.EP.order:
        l = m.EP.L[i]
        role = engine.CAST[l['spk']]['voice']
        f, say, vid = E.line_file(l['say'], role)
        if os.path.exists(f) or f in seen:
            continue
        seen.add(f)
        by.setdefault((role, vid), []).append(dict(ep=sid, id=i, text=say, file='eleven/mp3/' + os.path.basename(f)))
takes = []
for (role, vid), ls in by.items():
    total = sum(len(x['text']) + 2 for x in ls)
    size = total / -(-total // MAX)   # even takes, none tiny
    cur = []
    parts = [cur]
    for x in ls:
        if cur and sum(len(y['text']) + 2 for y in cur) + len(x['text']) / 2 > size:
            cur = []
            parts.append(cur)
        cur.append(x)
    for n, p in enumerate(parts):
        takes.append(dict(name=f'{batch}_{role}{n + 1}', role=role, voice_id=vid, lines=p,
                          prompt='\n\n'.join(x['text'] for x in p)))
json.dump(takes, open(f'eleven/takes-{batch}.json', 'w'), indent=1, ensure_ascii=False)
for t in takes:
    print(f"{t['name']:18}{len(t['lines']):4} lines{len(t['prompt']):6} letters")
print(f"{len(takes)} takes, {sum(len(t['prompt']) for t in takes)} letters, about {sum(len(t['prompt']) for t in takes) // 2} credits")
