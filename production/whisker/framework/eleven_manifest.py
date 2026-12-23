#!/usr/bin/env python3
"""The ElevenLabs takes an episode still needs (whisker/eleven.py): one take per role, its missing lines joined by blank
lines. Usage: python3 eleven_manifest.py ep01 -> eleven/takes-ep01.json, and prints lines and characters.
Hindi dub: WHISKER_LANG=hi python3 eleven_manifest.py ep01 -> eleven/takes-hi-ep01.json; cut with eleven_cut.py hi-ep01.
Make each take ONCE through the ElevenLabs connector (creative_generate_speech, eleven_v3, model_parameters
{"voice_settings": {"stability": 0.5}}, generations_count 1), then cut it with eleven_cut.py."""
import glob, importlib.util, json, os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from whisker import eleven as E, engine, hindub

eid = sys.argv[1]
ALL = '--all' in sys.argv   # list every line, also those already made (to re-cut or listen to them again)
spec = importlib.util.spec_from_file_location('story', glob.glob(f'{ROOT}/stories/{eid}_*.py')[0])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
if hindub.on():   # WHISKER_LANG=hi: the Hindi dub, in takes-hi-<id>.json
    hindub.apply(mod.EP)
takes = {}
for i in mod.EP.order:
    l = mod.EP.L[i]
    role = engine.CAST[l['spk']]['voice']
    f, say, vid = E.line_file(l['say'], role)
    if ALL or not os.path.exists(f):
        t = takes.setdefault(role, dict(role=role, voice_id=vid, lines=[]))
        t['lines'].append(dict(id=i, text=say, file=os.path.relpath(f, ROOT)))
for t in takes.values():
    t['prompt'] = '\n\n'.join(x['text'] for x in t['lines'])
out = f"{ROOT}/eleven/takes-{'hi-' if hindub.on() else ''}{eid}.json"
if takes:   # nothing missing: keep the list as it is, the cuts belong to it
    json.dump(list(takes.values()), open(out, 'w'), indent=1, ensure_ascii=False)
for t in takes.values():
    print(f"{t['role']}: {len(t['lines'])} lines, {len(t['prompt'])} characters")
print(out if takes else 'nothing missing')
