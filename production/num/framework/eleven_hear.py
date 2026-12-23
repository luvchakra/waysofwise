#!/usr/bin/env python3
"""Runs in the "Numbers voices" workflow (faster-whisper can't be fetched in the cloud container).

    python3 eleven_hear.py <part> <parts>

Without eleven/listen.txt: every eleven/takes/<name>.mp3 -> eleven/heard/<name>.json, [[word, start, end], ...].
With it (batch names, e.g. "int adv"): every cut line of those batches -> eleven/heard/lines-<part>.json."""
import glob
import json
import os
import sys

from faster_whisper import WhisperModel

os.chdir(os.path.dirname(os.path.abspath(__file__)))
part, parts = int(sys.argv[1]), int(sys.argv[2])
os.makedirs('eleven/heard', exist_ok=True)
model = WhisperModel('medium.en', device='cpu', compute_type='int8')


def hear(path, **kw):
    segs, _ = model.transcribe(path, beam_size=5, condition_on_previous_text=False, temperature=0.0, **kw)
    return list(segs)


if os.path.exists('eleven/listen.txt'):
    files = sorted({l['file'] for b in open('eleven/listen.txt').read().split()
                    for t in json.load(open(f'eleven/takes-{b}.json')) for l in t['lines']})
    out = {f: ' '.join(s.text.strip() for s in hear(f)) if os.path.exists(f) else None for f in files[part::parts]}
    json.dump(out, open(f'eleven/heard/lines-{part}.json', 'w'), indent=1)
else:
    for f in sorted(glob.glob('eleven/takes/*.mp3'), key=os.path.getsize)[part::parts]:
        words = [[w.word.strip(), round(w.start, 2), round(w.end, 2)]
                 for s in hear(f, word_timestamps=True) for w in s.words]
        json.dump(words, open('eleven/heard/' + os.path.basename(f)[:-3] + 'json', 'w'))
        print(f, len(words), 'words', flush=True)
