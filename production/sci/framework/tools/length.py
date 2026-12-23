#!/usr/bin/env python3
"""How long a story will really run, before its voices exist: python3 tools/length.py stories/sci11_*.py ...
Uses the speaking speed measured on the recorded lines of each voice. Live Basic episodes come out at 345 s or more
here (Episode.build then trims the pauses to 5:30). Aim for 325 s or more; a shorter story needs more story."""
import importlib.util, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, '..', '..', 'tools')]
import scene_check
from sci import engine as E
scene_check._fake_voices(E)
CPS = dict(aai=11.5, gappu=9.4, chipku=10.9, dabba=11.85, mili=10.9, narrator=10.9)   # characters a second
for p in sys.argv[1:]:
    spec = importlib.util.spec_from_file_location('story', p)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    ep = mod.EP.build()
    total = ep.total
    for i in mod.EP.order:
        line = mod.EP.L[i]
        total += len(re.sub(r'\[.*?\]', '', line['say'])) / CPS.get(line['spk'], 10.9) - line['dur']
    print(f'{ep.id} about {total:.0f} s' + ('' if total >= 325 else '   SHORT'))
