"""The narrator's lines, acted (run by .github/workflows/nature-voices.yml, free, no keys).

Heart is Kokoro's voice, which Kunal picked, but Kokoro cannot act. So Chatterbox (open model, MIT) speaks the lines in Heart's
sound, copying a short cheerful clip of her (ref_*.wav). Every line gets several takes; a listener checks the words and
a mood model scores how happy each take sounds. The best take is kept.

  act.py SCRIPT make REF PART PARTS OUT     takes for one part of the lines
  act.py SCRIPT pick IN OUT                 keeps the reference that sounds happiest, writes OUT/<line>.flac and report.txt"""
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
    for lid, mood, text in list(lines())[part::parts]:
        ex, cfg, temp = MOODS[mood]
        tts.prepare_conditionals(f'{HERE}/ref_{ref}.wav', exaggeration=ex)
        want, best, tried = norm(text), None, 0
        long = 0.075 * len(text) + 0.9
        most = 8 if len(text) < 16 else 5
        for n in range(most):
            torch.manual_seed(100 * n + 7)
            a = tts.generate(text, exaggeration=ex, cfg_weight=cfg, temperature=temp).numpy().reshape(-1)
            v = np.where(np.abs(a) > 0.012)[0]
            if len(v) < 2000:
                continue
            a = a[max(0, v[0] - 600):v[-1] + 2400]
            tried += 1
            x = librosa.resample(a, orig_sr=tts.sr, target_sr=16000)
            heard = ' '.join(s.text for s in ear.transcribe(np.pad(x, 4000), language='en')[0])
            words = difflib.SequenceMatcher(None, want, norm(heard)).ratio()
            with torch.no_grad():
                p = mood_model(**fx(x, sampling_rate=16000, return_tensors='pt')).logits.softmax(-1)[0]
            f = librosa.pyin(x, fmin=80, fmax=700, sr=16000)[0]
            f = f[~np.isnan(f)]
            mid = float(np.median(f)) if len(f) else 0
            d = len(a) / tts.sr
            score = 3 * words + float(p[happy]) - 2 * max(0, d / long - 1) - (1 if mid > 340 else 0)
            t = dict(id=lid, mood=mood, text=text, heard=heard.strip(), words=round(words, 2), happy=round(float(p[happy]), 2), pitch=round(mid), s=round(d, 2), score=round(score, 2), seed=n)
            if best is None or score > best[0]['score']:
                best = (t, a)
        t, a = best
        print(json.dumps(t), flush=True)
        a = a / np.abs(a).max() * 0.7
        sf.write(f'{out}/{ref}__{lid}.flac', a, tts.sr)
        json.dump(t, open(f'{out}/{ref}__{lid}.json', 'w'))


def pick(src, out):
    import collections
    R = collections.defaultdict(list)
    for p in glob.glob(f'{src}/*.json'):
        R[os.path.basename(p).split('__')[0]].append(json.load(open(p)))
    n = len(list(lines()))
    mean = lambda ts, k: sum(t[k] for t in ts) / len(ts)
    rep = [f'{r}: {len(ts)}/{n} lines, words {mean(ts, "words"):.2f}, happy {mean(ts, "happy"):.2f}, pitch {mean(ts, "pitch"):.0f}' for r, ts in R.items()]
    whole = {r: ts for r, ts in R.items() if len(ts) == n}
    win = max(whole, key=lambda r: mean(whole[r], 'score'))
    rep.append('kept: ' + win)
    os.makedirs(out, exist_ok=True)
    for t in R[win]:
        shutil.copy(f'{src}/{win}__{t["id"]}.flac', f'{out}/{t["id"]}.flac')
    order = [i for i, _, _ in lines()]
    for r, ts in R.items():
        rep += ['', r] + [f'{t["id"]:14s} {t["mood"]:8s} words {t["words"]:.2f} happy {t["happy"]:.2f} pitch {t["pitch"]} {t["s"]} s | {t["text"]} | {t["heard"]}' for t in sorted(ts, key=lambda t: order.index(t['id']))]
    open(f'{out}/report.txt', 'w').write('\n'.join(rep) + '\n')
    print('\n'.join(rep))


if __name__ == '__main__':
    if sys.argv[2] == 'make':
        make(sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), sys.argv[6])
    else:
        pick(sys.argv[3], sys.argv[4])
