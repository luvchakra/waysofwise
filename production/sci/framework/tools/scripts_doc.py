#!/usr/bin/env python3
"""Write the readable script book of a level from its story files, so the two never drift apart.
  python3 tools/scripts_doc.py ../INTERMEDIATE.md Intermediate stories/sci1[1-9]_*.py stories/sci20_*.py"""
import importlib.util, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from sci import engine

out, level, paths = sys.argv[1], sys.argv[2], sys.argv[3:]
eps = []
for p in paths:
    sp = importlib.util.spec_from_file_location(os.path.basename(p)[:-3], p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    eps.append((m.EP, m.__doc__.split('(')[-1].split(')')[0]))
L = [f'# The Ways of Science · {level} scripts', '',
     'Made from `framework/stories/` by `framework/tools/scripts_doc.py`; change the story, then run it again.', '',
     '| Ep | Title | About |', '|---|---|---|']
L += [f'| {e.id[3:]} | {e.title} | {about} |' for e, about in eps]
for e, _ in eps:
    L += ['', f'## {e.id[3:]}. {e.title}', '', f'**Nugget:** {e.nugget}  ', e.nugget_sub, '']
    for s in e.shots:
        for i in s.line_ids:
            l = e.L[i]; text = l['text']
            L.append(f'**{engine.CAST[l["spk"]].get("name", l["spk"].title())}:** {text}  ')
open(out, 'w').write('\n'.join(L) + '\n')
print(out, len(eps), 'episodes')
