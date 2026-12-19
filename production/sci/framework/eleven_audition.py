#!/usr/bin/env python3
"""ElevenLabs trial: more voice options. Reads eleven/audition-request.json:
  {"design": {"dabba": ["description", ...], ...},   # each description -> 3 Voice Design previews
   "clone": {"aai": "audition/aai-3.mp3"},            # make this preview the role's voice (instant voice clone)
   "pick": {"dabba": "dabba-b-2"}}                    # save a listed preview as the role's voice
Writes eleven/audition/<role>-<letter>-<n>.mp3 and eleven/audition/previews.json (generated ids, needed by "pick")."""
import os, sys, json, base64, uuid, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sci import eleven as E

AUD = os.path.join(E.DIR, 'audition')
os.makedirs(AUD, exist_ok=True)
req = json.load(open(os.path.join(E.DIR, 'audition-request.json')))
pj = os.path.join(AUD, 'previews.json')
prev = json.load(open(pj)) if os.path.exists(pj) else {}
voices = E.load_voices()

for role, descs in req.get('design', {}).items():
    sample = E.DESCRIBE[role][2]
    for k, desc in enumerate(descs):
        tag = f'{role}-{chr(98 + k)}'   # b, c, d ... (a = the first round)
        if any(x.startswith(tag + '-') for x in prev):
            continue
        res = E._call('POST', '/v1/text-to-voice/design', dict(voice_description=desc, text=sample, model_id='eleven_ttv_v3'))
        for n, p in enumerate(res['previews'], 1):
            name = f'{tag}-{n}'
            open(os.path.join(AUD, name + '.mp3'), 'wb').write(base64.b64decode(p['audio_base_64']))
            prev[name] = dict(generated_voice_id=p['generated_voice_id'], description=desc)
            print('made', name)
        json.dump(prev, open(pj, 'w'), indent=2, sort_keys=True)

for role, name in req.get('pick', {}).items():
    p = prev[name]
    v = E._call('POST', '/v1/text-to-voice', dict(voice_name=f'WoW Science {E.DESCRIBE[role][0]} {name}',
                                                  voice_description=p['description'], generated_voice_id=p['generated_voice_id']))
    voices[role] = v['voice_id']; print('picked', role, name, v['voice_id'])

for role, rel in req.get('clone', {}).items():
    data = open(os.path.join(E.DIR, rel), 'rb').read()
    b = uuid.uuid4().hex
    body = (f'--{b}\r\nContent-Disposition: form-data; name="name"\r\n\r\nWoW Science {E.DESCRIBE[role][0]} ({os.path.basename(rel)})\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="files"; filename="{os.path.basename(rel)}"\r\nContent-Type: audio/mpeg\r\n\r\n').encode() + data + f'\r\n--{b}--\r\n'.encode()
    r = urllib.request.Request(E.API + '/v1/voices/add', data=body, method='POST',
                               headers={'xi-api-key': E._key(), 'Content-Type': f'multipart/form-data; boundary={b}'})
    with urllib.request.urlopen(r, timeout=180) as resp:
        vid = json.loads(resp.read())['voice_id']
    voices[role] = vid; print('cloned', role, rel, vid)

E._save(voices)
