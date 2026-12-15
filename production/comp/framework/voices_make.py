#!/usr/bin/env python3
"""Voices every spoken line of a story into voices/<id>/<line>.flac and voices/<id>/manifest.json.

  python3 voices_make.py story/cmp01.py

Runs on GitHub's runners (.github/workflows/comp-voices.yml), which have the voice engines (Kokoro, edge-tts) and
the internet. The workflow commits the voices folder back to the render branch, so the picture can be rendered
anywhere with only Python, Pillow, numpy and ffmpeg (render.py). A line is voiced again only when its text or
its voice settings change."""
import sys, os, re, json, hashlib, subprocess, importlib.util
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from comp import voices, hindi

KEEP_CAPS = {'TV', 'OK'}


def spoken(text):
    """ALL-CAPS words are for the screen; voices say them as normal words (some engines spell caps out)."""
    return re.sub(r"\b[A-Z]{2,}\b", lambda m: m.group(0) if m.group(0) in KEEP_CAPS else m.group(0).capitalize()
                  if m.start() == 0 or text[:m.start()].rstrip()[-1:] in '.!?]' else m.group(0).lower(), text)


def hindi_sig(say, v):
    """What the engine gets for the Hindi words of a line, so a change in production/hindi/lexicon.json
    voices those lines again (and only those)."""
    if not hindi.has_hindi(say):
        return []
    if v.get('engine') == 'edge':
        return [hindi.edge_text(say, v['voice'])]
    words = sorted({s[2] for s in hindi.hindi_spans(say) if s[3]})
    return [[w, hindi.WORDS[w], hindi.FIXED.get(w)] for w in words] + ['h1']


def load(path):
    spec = importlib.util.spec_from_file_location('story', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main(path):
    st = load(path)
    out = os.path.join(ROOT, 'voices', st.ID)
    os.makedirs(out, exist_ok=True)
    mf = os.path.join(out, 'manifest.json')
    man = json.load(open(mf)) if os.path.exists(mf) else {}
    new = {}
    for lid, who, text in st.lines():
        say = spoken(text)
        key = hashlib.sha1(json.dumps([say, voices.VOICES[who], 'v1'] + hindi_sig(say, voices.VOICES[who]), sort_keys=True).encode()).hexdigest()[:12]
        flac = os.path.join(out, f'{lid}.flac')
        if man.get(lid, {}).get('key') == key and os.path.exists(flac):
            new[lid] = man[lid]
            continue
        wav, dur = voices.synth(say, who)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-ac', '1', '-ar', '44100', flac], check=True)
        new[lid] = dict(who=who, key=key, dur=round(dur, 3), say=say)
        print(f'{lid} {who:7s} {dur:5.2f}s  {say[:70]}')
    for f in os.listdir(out):   # drop voices of lines that are gone
        if f.endswith('.flac') and f[:-5] not in new:
            os.remove(os.path.join(out, f))
    json.dump(new, open(mf, 'w'), indent=1, ensure_ascii=False)
    print(f'{len(new)} lines, {sum(v["dur"] for v in new.values()):.1f}s of speech')


if __name__ == '__main__':
    main(sys.argv[1])
