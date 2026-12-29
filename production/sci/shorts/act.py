"""The narrator's lines, acted (run by .github/workflows/nature-voices.yml, free, no keys).

Heart is Kokoro's voice, which the founder picked, but Kokoro cannot act. So Chatterbox (open model, MIT) speaks the lines in Heart's
sound, copying a short cheerful clip of her (ref_*.wav). Every line gets several takes; a listener checks the words and
a mood model scores how happy each take sounds. The best take is kept.

  act.py SCRIPT make REF PART PARTS OUT     takes for one part of the lines
  act.py SCRIPT pick IN OUT                 copies the kept takes to OUT/<line>.flac, adds to report.txt"""
import difflib
import glob
import importlib
import json
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
SC = importlib.import_module(sys.argv[1])
#        how much acting, how closely it keeps the pace of the clip, how freely it varies
MOODS = {'excited': (0.8, 0.4, 0.8), 'curious': (0.7, 0.45, 0.8), 'warm': (0.55, 0.5, 0.75), 'hush': (0.55, 0.5, 0.7)}


def lines():
    for bid, ls, _, _ in SC.BEATS:
        for i, s in enumerate(ls):
            mood, text = re.match(r'\[(\w+)\] (.*)', s).groups()
            yield f'{bid}_{i}', mood, text.replace('*', '')


def units():
    """What she says in one breath. Very short lines ("Snap!") come out wrong alone, so the beats in SC.JOIN are said whole
    and cut afterwards. ONLY=beat,beat makes just those beats again."""
    only = [b for b in os.environ.get('ONLY', '').split(',') if b]
    U = {}
    for lid, mood, text in lines():
        bid = lid.rsplit('_', 1)[0]
        if not only or bid in only:
            U.setdefault(bid if bid in SC.JOIN else lid, []).append((lid, mood, text))
    return list(U.values())


def cut(a, sr, texts, heard):
    """Cuts a breath into its lines at the quietest moment between them; None when the words are not all there."""
    import numpy as np
    n = [len(norm(t).split()) for t in texts]
    ws = [w for s in heard for w in s.words]
    ws = [w for w in ws for _ in norm(w.word).split()]         # "uh-oh" is two
    if len(ws) != sum(n):
        return None
    env = np.sqrt(np.convolve(a ** 2, np.ones(int(0.03 * sr)) / int(0.03 * sr), 'same'))
    at, k = [0], 0
    for m in n[:-1]:
        k += m
        mid = (ws[k - 1].end + ws[k].start) / 2
        lo, hi = int(max(ws[k - 1].start + 0.08, mid - 0.25) * sr), int(min(ws[k].end - 0.08, mid + 0.25) * sr)
        if hi - lo < 200:
            return None
        c = lo + int(np.argmin(env[lo:hi]))
        if env[c] > 0.03:                                      # no real pause there: cutting would click
            return None
        at.append(c)
    return [a[x:y] for x, y in zip(at, at[1:] + [len(a)])]


def norm(s):
    return re.sub(r'[^a-z ]', '', s.lower().replace('-', ' ')).strip()


def make(ref, part, parts, out):
    import librosa
    import numpy as np
    import soundfile as sf
    import torch
    from chatterbox.tts import ChatterboxTTS
    from transformers import AutoFeatureExtractor, AutoModelForAudioClassification
    from faster_whisper import WhisperModel
    torch.set_num_threads(os.cpu_count())
    tts = ChatterboxTTS.from_pretrained(device='cpu')
    ear = WhisperModel('small.en', compute_type='int8')
    name = 'superb/hubert-large-superb-er'
    fx, mood_model = AutoFeatureExtractor.from_pretrained(name), AutoModelForAudioClassification.from_pretrained(name).eval()
    happy = [i for i, l in mood_model.config.id2label.items() if l.startswith('hap')][0]
    os.makedirs(out, exist_ok=True)
    for unit in units()[part::parts]:
        ids, moods, texts = zip(*unit)
        text = ' '.join(texts)
        ex, cfg, temp = MOODS[moods[0]]
        tts.prepare_conditionals(f'{HERE}/ref_{ref}.wav', exaggeration=ex)
        want, best = norm(text), None
        long = 0.075 * len(text) + 0.9 + 0.5 * (len(ids) - 1)
        for n in range(9 if len(ids) > 1 else 5):
            torch.manual_seed(100 * n + 7)
            a = tts.generate(text, exaggeration=ex, cfg_weight=cfg, temperature=temp).numpy().reshape(-1)
            v = np.where(np.abs(a) > 0.012)[0]
            if len(v) < 2000:
                continue
            a = a[max(0, v[0] - 600):v[-1] + 2400]
            x = librosa.resample(a, orig_sr=tts.sr, target_sr=16000)
            segs = list(ear.transcribe(x, language='en', word_timestamps=True)[0])
            heard = ' '.join(s.text for s in segs)
            words = difflib.SequenceMatcher(None, want, norm(heard)).ratio()
            parts_ = cut(a, tts.sr, texts, segs) if len(ids) > 1 else [a]
            with torch.no_grad():
                p = mood_model(**fx(x, sampling_rate=16000, return_tensors='pt')).logits.softmax(-1)[0]
            f = librosa.pyin(x, fmin=80, fmax=700, sr=16000)[0]
            f = f[~np.isnan(f)]
            mid = float(np.median(f)) if len(f) else 0
            score = 3 * words + float(p[happy]) - 2 * max(0, len(a) / tts.sr / long - 1) - (1 if mid > 340 else 0) - (0 if parts_ else 3)
            t = dict(ids=ids, mood=moods[0], text=text, heard=heard.strip(), words=round(words, 2), happy=round(float(p[happy]), 2), pitch=round(mid),
                     s=round(len(a) / tts.sr, 2), score=round(score, 2), seed=n, cut=bool(parts_))
            print(json.dumps(t), flush=True)
            if parts_ and (best is None or score > best[0]['score']):
                best = (t, parts_)
        if best is None:
            print('NO GOOD TAKE', ids, flush=True)
            continue
        t, ps = best
        for lid, a in zip(ids, ps):
            sf.write(f'{out}/{ref}__{lid}.flac', a / np.abs(a).max() * 0.7, tts.sr)
        json.dump(t, open(f'{out}/{ref}__{ids[0]}.json', 'w'))


def pick(src, out):
    os.makedirs(out, exist_ok=True)
    T = [json.load(open(p)) for p in sorted(glob.glob(f'{src}/*.json'))]
    for p in glob.glob(f'{src}/*.flac'):
        shutil.copy(p, f'{out}/{os.path.basename(p).split("__")[1]}')
    order = [i for i, _, _ in lines()]
    T.sort(key=lambda t: order.index(t['ids'][0]))
    rep = [f'{t["ids"][0]:14s} {t["mood"]:8s} words {t["words"]:.2f} happy {t["happy"]:.2f} pitch {t["pitch"]} {t["s"]} s | {t["text"]} | {t["heard"]}' for t in T]
    open(f'{out}/report.txt', 'a').write('\n'.join(['', 'made again:' if os.environ.get('ONLY') else 'all lines:'] + rep) + '\n')
    print('\n'.join(rep))
    gone = [i for i in order if not os.path.exists(f'{out}/{i}.flac')]
    print('missing:', gone or 'none')


if __name__ == '__main__':
    if sys.argv[2] == 'make':
        make(sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6])
    else:
        pick(sys.argv[3], sys.argv[4])
