#!/usr/bin/env python3
"""List the ElevenLabs lines an episode still needs, with the exact file each must be saved as (num/eleven.py).
Usage: python3 eleven_manifest.py num02 [num03 ...]  -> eleven/lines-<ids>.json (only lines whose mp3 is missing)
Make each through the ElevenLabs connector: model eleven_v3, stability 0.5, generations_count 1, never retry."""
import sys, os, json, importlib.util, glob
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT); os.chdir(ROOT)
from num import eleven as E, engine
vo = E.load_voices()
out = []
for sid in sys.argv[1:]:
    path = glob.glob(f'stories/{sid}_*.py')[0]
    spec = importlib.util.spec_from_file_location('s' + sid, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for i in m.EP.order:
        l = m.EP.L[i]; role = engine.CAST[l['spk']]['voice']
        if role not in vo:
            print(f'  {sid} {i}: no ElevenLabs voice for {role} in eleven/voices.json'); continue
        f, say, vid = E.line_file(l['say'], role)
        if not os.path.exists(f):
            out.append(dict(episode=sid, line=i, role=role, voice_id=vid, text=say,
                            file='production/num/framework/eleven/mp3/' + os.path.basename(f)))
name = f'eleven/lines-{"-".join(sys.argv[1:])}.json'
json.dump(out, open(name, 'w'), indent=1, ensure_ascii=False)
print(f'{name}: {len(out)} lines to make, {sum(len(x["text"]) for x in out)} characters')
