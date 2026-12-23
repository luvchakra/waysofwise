#!/usr/bin/env python3
"""Finds where every line starts in the long ElevenLabs takes, by listening: writes cuts.json for cut_takes.py.

    python3 time_takes.py <folder with <take name>.mp3> [take name ...]     (needs faster-whisper; "Computers take timings")

Guessing the cuts from pause lengths alone put about a third of the lines a pause too early or too late (2026-12-23),
so the first word of each line is found with a speech recogniser that gives word times. No credits are spent.
"""
import difflib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
TENS = dict(zip((20, 30, 40, 50, 60, 70, 80, 90), 'twenty thirty forty fifty sixty seventy eighty ninety'.split()))


def number(n):
    if n < 20:
        return [ONES[n]]
    if n < 100:
        return [TENS[n // 10 * 10]] + ([ONES[n % 10]] if n % 10 else [])
    if n < 1000:
        return [ONES[n // 100], 'hundred'] + (['and'] + number(n % 100) if n % 100 else [])
    return number(n // 1000) + ['thousand'] + (number(n % 1000) if n % 1000 else [])


def tokens(text):
    """Lower-case words; numbers spelled out, so '19' and 'nineteen' are the same."""
    text = re.sub(r'\[[^\]]*\]', ' ', text).lower().replace('\u2019', "'").replace("'", '')
    out = []
    for w in re.findall(r'[a-z]+|\d+|[\u0900-\u097f]+', re.sub(r'(?<=\d),(?=\d)', '', text)):
        out += number(int(w)) if w.isdigit() and len(w) < 7 else [w]
    return out


def starts(lines, words):
    """{line index: seconds}: the start of each line whose beginning was recognised. words = [(text, start, end)]."""
    script, owner = [], []
    for i, l in enumerate(lines):
        for k, w in enumerate(tokens(l)):
            script.append(w)
            owner.append((i, k))
    heard, when = [], []
    for w, a, _ in words:
        for q in tokens(w):
            heard.append(q)
            when.append(a)
    found = {}
    for m in difflib.SequenceMatcher(None, script, heard, autojunk=False).get_matching_blocks():
        for d in range(m.size):
            i, k = owner[m.a + d]
            if i not in found and k <= 3 and m.b + d - k >= 0:
                found[i] = round(when[m.b + d - k], 2)      # k words before the first one that matched
    order, last = {}, -1.0
    for i in sorted(found):
        if found[i] > last:
            order[i] = last = found[i]
    return order


def main(folder, only=()):
    from faster_whisper import WhisperModel
    model = WhisperModel('small.en', device='cpu', compute_type='int8')
    out = {}
    for tk in json.load(open(f'{ROOT}/takes.json', encoding='utf-8')):
        f = os.path.join(folder, tk['name'] + '.mp3')
        if (only and tk['name'] not in only) or not os.path.exists(f):
            continue
        segs, _ = model.transcribe(f, beam_size=5, word_timestamps=True, condition_on_previous_text=False, temperature=0.0)
        words = [(w.word, round(w.start, 2), round(w.end, 2)) for s in segs for w in s.words]
        out[tk['name']] = dict(words=words, starts=starts([l['text'] for l in tk['lines']], words))
        print(tk['name'], f"{len(out[tk['name']]['starts'])} of {len(tk['lines'])} line starts heard", flush=True)
    json.dump(out, open('take_words.json', 'w'), ensure_ascii=False)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2:])
