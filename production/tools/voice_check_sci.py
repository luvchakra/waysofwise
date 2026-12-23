#!/usr/bin/env python3
"""Listens to the ElevenLabs lines of The Ways of Science and compares them with the story (= the caption).

Same idea and same rules for "CHECK" as voice_check.py (Whisker); here every line is its own file.
Runs in "Science voice check" (GitHub); needs faster-whisper and the engine's packages (pycairo numpy pillow scipy
soundfile). Usage: voice_check_sci.py sci21 [sci22 ...]
"""
import glob
import hashlib
import importlib.util
import json
import os
import re
import sys

from voice_check import compare

FW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sci', 'framework')
os.environ['SCI_TTS'] = 'eleven'


def lines(sid):
    """(line id, role, caption text, mp3 path) of every line, with the file name eleven_manifest.py gives it."""
    from sci import eleven as E, engine
    voices = E.load_voices()
    spec = importlib.util.spec_from_file_location('s' + sid, glob.glob(f'stories/{sid}_*.py')[0])
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for i in mod.EP.order:
        line = mod.EP.L[i]
        role = engine.CAST[line['spk']]['voice']
        body = dict(text=E.eleven_text(line['say']), model_id=E.MODEL, voice_settings=dict(stability=0.5))
        key = hashlib.sha1(json.dumps([voices[role], body], sort_keys=True).encode()).hexdigest()[:16]
        yield i, role, line['text'], f'eleven/mp3/{role}_{key}.mp3'


def main(ids):
    os.chdir(FW)
    sys.path.insert(0, os.getcwd())
    from faster_whisper import WhisperModel
    model = WhisperModel('small.en', device='cpu', compute_type='int8')
    bad = n = missing = 0
    seen = set()
    for sid in ids:
        for i, role, text, path in lines(sid):
            if path in seen:      # shared catchphrases
                continue
            seen.add(path)
            if not os.path.exists(path):
                missing += 1
                continue
            segs, _ = model.transcribe(path, beam_size=5, condition_on_previous_text=False, temperature=0.0)
            heard = ' '.join(s.text.strip() for s in segs)
            r, xs, xe, ms, me = compare(text, heard)
            flag = abs(len(xs) - len(ms)) + abs(len(xe) - len(me)) >= 1 or r < 0.75
            n += 1
            bad += flag
            script = ' '.join(re.sub(r'\[[^\]]*\]', ' ', text).split())
            print(f"{'CHECK' if flag else 'ok   '} {sid} {role:9}{i:5}{r:.2f}  {script}" +
                  ('' if r == 1 else f'\n        heard: {heard}'), flush=True)
    print(f'{n} lines heard, {bad} to check, {missing} not recorded yet')


if __name__ == '__main__':
    main(sys.argv[1:])
