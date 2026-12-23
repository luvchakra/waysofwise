#!/usr/bin/env python3
"""Listens to the ElevenLabs lines of The Ways of English and compares them with the script (= the caption).

Same idea and same rules for "CHECK" as voice_check.py (Whisker); here one take covers several episodes.
Runs in "English voice check" (GitHub); needs faster-whisper. Usage: voice_check_eng.py [inter/rumi adv/bittu ...]
(batch/take names from production/eng/framework/eleven/takes-<batch>.json; default: all)
"""
import glob
import json
import os
import re
import sys

from voice_check import compare

HERE = os.path.dirname(os.path.abspath(__file__))
FW = os.path.join(HERE, '..', 'eng', 'framework')
ROMAN = {'बिट्टू': 'Bittu', 'रूमी': 'Rumi', 'चोम्पू': 'Chompu', 'नानू': 'Nanu', 'लड्डू': 'laddoo', 'साड़ी': 'saree',
         'शब्दपुर': 'Shabdpur'}


def roman(t):
    for hi, en in ROMAN.items():
        t = t.replace(hi, en)
    return t


def main(names):
    from faster_whisper import WhisperModel
    model = WhisperModel('small.en', device='cpu', compute_type='int8')
    bad = n = 0
    for f in sorted(glob.glob(os.path.join(FW, 'eleven', 'takes-*.json'))):
        batch = os.path.basename(f)[6:-5]
        for take in json.load(open(f, encoding='utf-8')):
            if names and f"{batch}/{take['take']}" not in names:
                continue
            for line in take['lines']:
                segs, _ = model.transcribe(os.path.join(FW, line['file']), beam_size=5,
                                           condition_on_previous_text=False, temperature=0.0)
                heard = ' '.join(s.text.strip() for s in segs)
                text = roman(line['text'])
                r, xs, xe, ms, me = compare(text, heard)
                flag = abs(len(xs) - len(ms)) + abs(len(xe) - len(me)) >= 1 or r < 0.75
                n += 1
                bad += flag
                script = ' '.join(re.sub(r'\[[^\]]*\]', ' ', text).split())
                print(f"{'CHECK' if flag else 'ok   '} {take['take']:11}{line['id']:18}{r:.2f}  {script}" +
                      ('' if r == 1 else f'\n        heard: {heard}'), flush=True)
    print(f'{n} lines heard, {bad} to check')


if __name__ == '__main__':
    main(sys.argv[1:])
