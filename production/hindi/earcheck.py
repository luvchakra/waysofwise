"""Ear-check the Hindi words of one series (the founder, 2026-12-19: "identify all the Hindi words and correct the
pronunciation every place").

Finds every line in the series' story files (and narration/*.json) that has a word from the Hindi lists, then for
each (word, voice) pair speaks a short test line through the series' own voice code ("This is <Word>.") and writes
down what an English speech recogniser hears. When it writes the Hindi spelling back ("Shabdpur", "Bittu"), the
sounds are right; when it hears a different English word ("Shabd-paw", "Bitchu"), the respelling needs work.
Respellings to try can be listed in earcheck/request.json; the current one is always checked too.

The Microsoft voices are not reachable from the cloud container, so this runs on GitHub Actions
(.github/workflows/hindi-earcheck.yml), which commits earcheck/<series>/report.md and the test clips back.

    python3 production/hindi/earcheck.py eng
"""
import collections, glob, json, os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SERIES = sys.argv[1] if len(sys.argv) > 1 else 'eng'
KIT = os.path.join(HERE, '..', SERIES, 'framework')
sys.path.insert(0, KIT)
os.chdir(KIT)
pkg = __import__(SERIES, fromlist=['voices', 'hindi'])
voices, hindi = pkg.voices, pkg.hindi
OUT = os.path.join(HERE, 'earcheck', SERIES)
REQ = json.load(open(os.path.join(HERE, 'earcheck', 'request.json'))).get(SERIES, {})


def lines():
    for f in sorted(glob.glob('stories/*.py')):
        for lid, role, text in re.findall(r"^\s*\('(\w+)', '(\w+)', \"(.*)\"\),?$", open(f).read(), re.M):
            yield os.path.basename(f)[:-3], lid, role, text.replace('\\"', '"')
    for f in sorted(glob.glob('narration/*.json')):
        for l in json.load(open(f)):
            yield l['episode'], l['line'], l['role'], l['text']


def words_of(text):
    t = re.sub(r'\[\w+\]', '', text)
    return [s[2] for s in hindi.hindi_spans(t) if s[3]]


def main():
    try:
        from faster_whisper import WhisperModel
        asr = WhisperModel('small.en', device='cpu', compute_type='int8')
    except Exception:                                  # noqa: BLE001  (no model here: clips only)
        asr = None
    pairs = collections.OrderedDict()
    for ep, lid, role, text in lines():
        if role not in voices.VOICES:
            continue
        for w in words_of(text):
            pairs.setdefault((w, role), []).append(f'{ep}/{lid}')
    for w in REQ.get('add_pairs', []):          # words not yet in the lists: [word, role]
        pairs.setdefault(tuple(w), ['(new)'])
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT)
    rows = []
    for (w, role), where in pairs.items():
        v = voices.VOICES[role]
        edge = v.get('engine') == 'edge'
        entry = hindi.LEX['words'].setdefault(w, {})
        tries = [None] + (REQ.get('edge', {}).get(w, []) if edge else REQ.get('hi', {}).get(w, []))
        orig = (entry.get('edge'), hindi.WORDS.get(w), hindi.EDGE.get(w))
        for n, cand in enumerate(tries):
            if cand is not None:
                if edge:
                    entry['edge'] = {v['voice']: cand, '*': cand}
                    hindi.EDGE[w] = cand
                else:
                    hindi.WORDS[w] = cand
            shown = hindi.edge_text(w.capitalize(), v['voice']) if edge else (hindi.WORDS.get(w) or w)
            text = f'This is {w.capitalize()}.'
            try:
                wav, _ = voices.synth(text, role)
            except Exception as e:                     # noqa: BLE001
                rows.append((w, role, v['voice'], shown, f'ERROR {e}', n == 0, where))
                for d, k, o in ((entry, 'edge', orig[0]), (hindi.WORDS, w, orig[1]), (hindi.EDGE, w, orig[2])):
                    if o is None:
                        d.pop(k, None)
                    else:
                        d[k] = o
                continue
            clip = f'{w}-{role}-{n}.mp3'
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-b:a', '64k', os.path.join(OUT, clip)], check=True)
            if asr:
                import numpy as np, soundfile as sf
                from scipy.signal import resample_poly
                a, sr = sf.read(wav, dtype='float32')
                a = a.mean(axis=1) if a.ndim > 1 else a
                a = resample_poly(a, 16000, sr).astype(np.float32)
                segs, _ = asr.transcribe(a, language='en', beam_size=5)
                heard = ' '.join(s.text.strip() for s in segs)
            else:
                heard = '(no recogniser)'
            rows.append((w, role, v['voice'], shown, heard, n == 0, where, clip))
            for d, k, o in ((entry, 'edge', orig[0]), (hindi.WORDS, w, orig[1]), (hindi.EDGE, w, orig[2])):
                if o is None:
                    d.pop(k, None)
                else:
                    d[k] = o
    md = [f'# Hindi ear-check: {SERIES}', '', 'Test line "This is <Word>." in each voice that says the word. '
          '"current" = what the episodes use now.', '',
          '| word | voice | sent as | heard | | lines | clip |', '| --- | --- | --- | --- | --- | --- | --- |']
    for r in rows:
        w, role, vid, shown, heard, cur, where = r[:7]
        clip = f'[mp3]({r[7]})' if len(r) > 7 else ''
        md.append(f'| {w} | {role} ({vid}) | {shown} | {heard} | {"current" if cur else "try"} | '
                  f'{len(where)}: {", ".join(where[:3])} | {clip} |')
    open(os.path.join(OUT, 'report.md'), 'w').write('\n'.join(md) + '\n')
    print('\n'.join(md))


if __name__ == '__main__':
    main()
