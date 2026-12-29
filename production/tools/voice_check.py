#!/usr/bin/env python3
"""Listens to every ElevenLabs line of the Whisker episodes and compares it with its script line (= the caption).

The founder, 2026-12-22 (ep01 at 1:14): "what Tiger said didn't match the caption". The long take had been cut at the wrong
pause, so the last words of one line had landed at the start of the next. A speech recogniser hears that at once.
Runs in "Whisker voice check" (GitHub); needs faster-whisper. Usage: voice_check.py [ep01 ep02 ...] (default: all)
Lines marked CHECK have extra or missing words at the start or end, or little in common with the script. The recogniser
misspells names and little sounds (Oi, Hmph), so a CHECK is something to listen to, not always a fault.
"""
import difflib
import glob
import json
import os
import re
import sys

FW = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'whisker', 'framework')


def words(t):
    t = re.sub(r'\[[^\]]*\]', ' ', t).lower().replace('\u2019', "'")
    return re.sub(r"[^a-z' ]+", ' ', t).replace("'", '').split()


def compare(script, heard):
    """(similarity 0-1, words only heard at the start, only heard at the end, missing at the start, missing at the end)"""
    a, b = words(script), words(heard)
    m = difflib.SequenceMatcher(None, a, b, autojunk=False)
    blocks = [x for x in m.get_matching_blocks() if x.size]
    if not blocks:
        return 0.0, b, [], a, []
    f, z = blocks[0], blocks[-1]
    return (m.ratio(), b[:f.b], b[z.b + z.size:], a[:f.a], a[z.a + z.size:])


def main(ids):
    from faster_whisper import WhisperModel
    model = WhisperModel('small.en', device='cpu', compute_type='int8')
    bad = n = 0
    for f in sorted(glob.glob(os.path.join(FW, 'eleven', 'takes-ep*.json'))):
        ep = os.path.basename(f)[6:-5]
        if ids and ep not in ids:
            continue
        for take in json.load(open(f, encoding='utf-8')):
            for line in take['lines']:
                p = os.path.join(FW, line['file'])
                if not os.path.exists(p):
                    print(f"CHECK {ep} {take['role']:9}{line['id']:5} file is missing")
                    bad += 1
                    continue
                segs, _ = model.transcribe(p, beam_size=5, condition_on_previous_text=False, temperature=0.0)
                heard = ' '.join(s.text.strip() for s in segs)
                r, xs, xe, ms, me = compare(line['text'], heard)
                # one misheard word at an edge is normal: it shows up as one extra AND one missing word there
                off = abs(len(xs) - len(ms)) + abs(len(xe) - len(me))
                flag = off >= 1 or r < 0.75
                n += 1
                bad += flag
                script = ' '.join(re.sub(r'\[[^\]]*\]', ' ', line['text']).split())
                print(f"{'CHECK' if flag else 'ok   '} {ep} {take['role']:9}{line['id']:5}{r:.2f}  {script}" +
                      ('' if r == 1 else f'\n        heard: {heard}'), flush=True)
    print(f'{n} lines heard, {bad} to check')


if __name__ == '__main__':
    main(sys.argv[1:])
