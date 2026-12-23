#!/usr/bin/env python3
"""List the ElevenLabs lines an episode still needs, with the exact file each must be saved as.
Usage: python3 eleven_manifest.py sci02 [sci03 ...]  -> eleven/lines-<ids>.json (only lines whose mp3 is missing)
Needs: pip install numpy soundfile scipy pillow pycairo (the story files import the engine)."""
import sys, os, json, hashlib, importlib.util, glob
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT); os.chdir(ROOT)
os.environ['SCI_TTS'] = 'eleven'
from sci import eleven as E, engine
vo = E.load_voices()
NEW = json.load(open(os.path.join(ROOT, '..', '..', 'elevenlabs-voice-map.json')))['record_with']   # old id -> id in today's account
waiting = set()
out = []
for sid in sys.argv[1:]:
    path = glob.glob(f'stories/{sid}_*.py')[0]
    spec = importlib.util.spec_from_file_location('s' + sid, path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for i in m.EP.order:
        l = m.EP.L[i]; role = engine.CAST[l['spk']]['voice']
        if role not in vo:
            print(f'  {sid} {i}: no ElevenLabs voice for {role} in eleven/voices.json'); continue
        say = E.eleven_text(l['say'])
        body = dict(text=say, model_id=E.MODEL, voice_settings=dict(stability=0.5))
        h = hashlib.sha1(json.dumps([vo[role], body], sort_keys=True).encode()).hexdigest()[:16]
        f = f'eleven/mp3/{role}_{h}.mp3'
        if not os.path.exists(f):
            if vo[role] in NEW and not NEW[vo[role]]:
                waiting.add(role)
            out.append(dict(episode=sid, line=i, role=role, voice_id=NEW.get(vo[role]) or vo[role], text=say, file='production/sci/framework/' + f))
name = f'eleven/lines-{"-".join(sys.argv[1:])}.json'
json.dump(out, open(name, 'w'), indent=1, ensure_ascii=False)
print(f'{name}: {len(out)} lines to make, {sum(len(x["text"]) for x in out)} characters')
if waiting:
    print('  not in the current ElevenLabs account yet, clone first (production/elevenlabs-voice-map.json): ' + ', '.join(sorted(waiting)))
