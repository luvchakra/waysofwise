#!/usr/bin/env python3
"""The ElevenLabs takes a batch of episodes still needs: ONE take per role over the whole batch, the cheapest way
(the founder, 2026-12-23: "Try and optimize 11 labs credit consumption"; a take costs about 0.5 credit per character).

    python3 eleven_manifest.py inter-a eng11 eng12 eng13      -> eleven/takes-inter-a.json, and the characters per role
    python3 eleven_manifest.py --count eng11 eng12            only counts, writes nothing

Lines already in eleven/mp3 are left out. Make each take ONCE through the ElevenLabs connector (creative_generate_speech,
model eleven_v3, model_parameters {"voice_settings": {"stability": 0.5}}, generations_count 1), then eleven_cut.py.
A take holds at most MAX characters; a longer role gets a second take (role-2).
"""
import importlib.util, json, os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from eng import eleven as E, engine

MAX = 2900


def load(eid):
    spec = importlib.util.spec_from_file_location('story', f'{ROOT}/stories/{eid}.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.EP


def main(args):
    count = '--count' in args
    args = [a for a in args if a != '--count']
    batch, ids = (None, args) if count else (args[0], args[1:])
    roles, seen = {}, set()
    for eid in ids:
        ep, n = load(eid), 0
        for i in ep.order:
            role = engine.CAST[ep.L[i]['spk']]['voice']
            f, say, vid = E.line_file(ep.L[i]['say'], role)
            n += len(say) + 2
            if os.path.exists(f) or f in seen:
                continue
            seen.add(f)
            roles.setdefault(role, []).append(dict(id=f'{eid}/{i}', text=say, file=os.path.relpath(f, ROOT), voice=vid))
        print(f'{eid}: {len(ep.order)} lines, {n} characters')
    takes = []
    for role, lines in roles.items():
        k, cur = 1, []
        for ln in lines + [None]:
            if cur and (ln is None or sum(len(x['text']) + 2 for x in cur) + len(ln['text']) > MAX):
                takes.append(dict(take=role if k == 1 else f'{role}-{k}', role=role, voice_id=cur[0]['voice'],
                                  lines=[{q: x[q] for q in ('id', 'text', 'file')} for x in cur],
                                  prompt='\n\n'.join(x['text'] for x in cur)))
                k, cur = k + 1, []
            if ln:
                cur.append(ln)
    tot = sum(len(t['prompt']) for t in takes)
    for t in takes:
        print(f"  {t['take']}: {len(t['lines'])} lines, {len(t['prompt'])} characters")
    print(f'still to make: {tot} characters, about {tot // 2} credits')
    if not count and takes:
        out = f'{ROOT}/eleven/takes-{batch}.json'
        json.dump(takes, open(out, 'w'), indent=1, ensure_ascii=False)
        print(out)


if __name__ == '__main__':
    main(sys.argv[1:])
