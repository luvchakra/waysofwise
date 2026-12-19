"""Writes narration/NARRATION.md (readable copy of scripts.py, with the character line each narrator line leads into).
Run from production/science/framework:  python3 narration/build_md.py"""
import ast, re, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from scripts import EPISODES
HERE = os.path.dirname(os.path.abspath(__file__)); STORIES = os.path.join(HERE, '..', 'stories')
FILES = {}
for f in sorted(os.listdir(STORIES)):
    m = re.match(r'ep(\d\d)_', f)
    if m and not f.endswith(('_lines.py', '_sets.py')): FILES['wos' + m.group(1)] = f

def story(eid):
    path = os.path.join(STORIES, FILES[eid]); srcs = [path]
    for extra in ('ep%s_lines.py' % eid[3:],):
        if os.path.exists(os.path.join(STORIES, extra)): srcs.append(os.path.join(STORIES, extra))
    meta, lines, shots = {}, {}, {}
    for p in srcs:
        for n in ast.walk(ast.parse(open(p).read())):
            if isinstance(n, ast.Call):
                name = getattr(n.func, 'attr', None) or getattr(n.func, 'id', None)
                if name == 'Episode':
                    meta.update({k.arg: ast.literal_eval(k.value) for k in n.keywords if k.arg in ('title',)})
                if name == 'shot' and n.args and isinstance(n.args[0], ast.Constant):
                    for k in n.keywords:
                        if k.arg == 'lines':
                            try: shots[n.args[0].value] = ast.literal_eval(k.value)
                            except Exception: pass
            if isinstance(n, ast.List) and n.elts and isinstance(n.elts[0], ast.Tuple) and len(n.elts[0].elts) == 3:
                try:
                    for i, who, t in ast.literal_eval(n):
                        if all(isinstance(x, str) for x in (i, who, t)): lines[i] = (who, t)
                except Exception: pass
    return meta, lines, shots

clean = lambda t: re.sub(r'\s+', ' ', re.sub(r'\[\w+\]', '', t)).strip()
mood = lambda t: (re.match(r'\[(\w+)\]', t) or [None, ''])[1]
WHO = {'pappu': 'Pappu', 'tara': 'Tara', 'dadi': 'Dadi', 'kaalu': 'Kaalu', 'lallan': 'Lallan', 'baba': 'Baba',
       'aunty': 'Aunty', 'meher': 'Meher', 'bunty': 'Bunty'}

def episode_md(eid):
    meta, lines, shots = story(eid); e = EPISODES[eid]; n = int(eid[3:])
    out = [f"### Episode {n} · {meta.get('title', '')}", '',
           f"**Cold open:** {', '.join(e['cold_open'])} → **cliffhanger (narrator):** “{clean(e['c0'])}” → 5.5 s intro → title card.", '']
    for i, (nid, shot, text) in enumerate(e['lines'], 1):
        nxt = shots.get(shot, [])
        lead = ''
        if nxt and nxt[0] in lines:
            who, t = lines[nxt[0]]
            t = clean(t)
            if shot == 'end' and t.startswith("Kaalu's Rule"):
                lead = " *(then Kaalu's Rule)*"
            else:
                t = re.match(r'.+?[.!?](?=\s|$)', t + ' ').group(0) if re.search(r'[.!?]', t) else t
                t = t if len(t) < 60 else t[:57].rsplit(' ', 1)[0] + '…'
                lead = f" *(then {WHO.get(who.split('_')[0], who)}: “{t}”)*"
        out.append(f"{i}. **{shot}** · _{mood(text)}_ · {clean(text)}{lead}")
    return '\n'.join(out)

def season_md(s):
    return '\n\n'.join(episode_md('wos%02d' % k) for k in range(s * 10 - 9, s * 10 + 1))

if __name__ == '__main__':
    body = ['# The Ways of Superstitions: narration scripts', '',
            'Generated from narration/scripts.py by narration/build_md.py. Edit scripts.py, then re-run.', '']
    for s in (1, 2, 3):
        body += [f'## Season {s}', '', season_md(s), '']
    open(os.path.join(HERE, 'NARRATION.md'), 'w').write('\n'.join(body))
    print('ok')
