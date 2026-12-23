#!/usr/bin/env python3
"""Listens to every recorded line of The Ways of Computers and compares it with its script line (= the caption).

The lines are cut out of long takes (cut_takes.py), so a cut at the wrong pause would put words into the neighbour line.
Runs in "Computers voice check" (GitHub); needs faster-whisper, spends no credits. Usage: voice_check.py cmp11 [cmp12 ...]
CHECK lines have extra or missing words at an edge, or little in common with the script. The recogniser misspells names
and Hindi words, so a CHECK is something to look at, not always a fault.
"""
import importlib.util
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, '..', '..', 'tools'))
from voice_check import compare  # noqa: E402  (production/tools/voice_check.py)


def main(ids):
    from faster_whisper import WhisperModel
    model = WhisperModel('small.en', device='cpu', compute_type='int8')
    n = bad = 0
    missing = []
    for ep in ids:
        spec = importlib.util.spec_from_file_location('lines', os.path.join(ROOT, f'lines_{ep}.py'))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for lid, who, text in mod.LINES:
            p = next((q for q in (os.path.join(ROOT, 'voices', d, f'{lid}.mp3') for d in (ep, 'common')) if os.path.exists(q)), None)
            n += 1
            if not p:
                missing.append(f'{ep}/{lid}')
                continue
            segs, _ = model.transcribe(p, beam_size=5, condition_on_previous_text=False, temperature=0.0)
            heard = ' '.join(s.text.strip() for s in segs)
            r, xs, xe, ms, me = compare(text, heard)
            off = abs(len(xs) - len(ms)) + abs(len(xe) - len(me))
            flag = off >= 1 or r < 0.75
            bad += flag
            script = ' '.join(re.sub(r'\[[^\]]*\]', ' ', text).split())
            print(f"{'CHECK' if flag else 'ok   '} {ep} {who:9}{lid:4}{r:.2f}  {script}" + (f'\n      heard: {heard}' if flag else ''), flush=True)
    print(f'{n} lines, {bad} to look at, {len(missing)} not recorded yet: ' + ' '.join(missing))


if __name__ == '__main__':
    main(sys.argv[1:])
