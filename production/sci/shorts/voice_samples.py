"""Narrator samples from free voice models that can act (run by .github/workflows/nature-voice-samples.yml).

  voice_samples.py WHO OUT      makes three takes of the same lines
  voice_samples.py listen OUT   writes what a listener hears, and how much the voice moves, next to each take"""
import glob
import os
import subprocess
import sys
import time

LINES = ["Uh-oh! Look! He's sliding down the wall!",
         "Quick! Can you fix him, before the moth flies away?",
         "Glue? Uh-oh! Now he's stuck!",
         "Shh! Can you see who's watching him? A cat! And she's caught his tail!",
         "Don't worry, little one. He'll grow a new one.",
         "So tonight, look up at your wall. Somebody amazing may be looking back at you!"]
TEXT = ' '.join(LINES)
HOW = (" Medium-low adult pitch, mature and natural, never childish, never squeaky, never cartoonish. She is a professional audiobook "
       "storyteller with a very expressive delivery: real surprise, honest curiosity in the questions, a hushed secretive moment, "
       "then tender and comforting at the end. Clear General American accent, unhurried, close and intimate studio recording.")
# "bright", "small child" and "gasps" gave voices as high as a toddler's, so the words here ask for a grown-up.
DESIGN = {'design-teacher': "A grown American woman, about 40 years old, with a warm, rich, smiling mezzo voice." + HOW,
          'design-host': "A grown American woman, about 30 years old, with a clear, friendly, lively alto voice, like a nature documentary host who loves her subject." + HOW,
          'design-mother': "A grown American woman, about 35 years old, with a soft, warm, slightly husky low voice, like a loving mother telling a bedtime story." + HOW}
AIDEN = ("Tell this as a story to one small child, very expressively: excited and surprised at first, curious when asking questions, "
         "whispering playfully for the secret, then tender and full of wonder at the end.")
TAKES = 3


def save(out, who, n, wav, sr):
    import numpy as np
    import soundfile as sf
    a = np.asarray(wav, dtype='float32').reshape(-1)
    sf.write(f'{out}/{who}-{n}.wav', a, sr)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{out}/{who}-{n}.wav', '-af', 'loudnorm=I=-18:TP=-1.5:LRA=11', '-ar', '44100',
                    '-b:a', '160k', f'{out}/{who}-{n}.mp3'], check=True)
    print(who, n, round(len(a) / sr, 1), 's', flush=True)


def make(who, out):
    import torch
    torch.set_num_threads(os.cpu_count())
    if who.startswith('chatterbox'):
        import numpy as np
        from chatterbox.tts import ChatterboxTTS
        m = ChatterboxTTS.from_pretrained(device='cpu')
        m.prepare_conditionals(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'heart_ref.wav'), exaggeration=0.75)      # the sound of Heart, which Kunal picked
        for n in range(1, TAKES + 1):
            torch.manual_seed(n)
            parts = []
            for s in LINES:
                w = m.generate(s, exaggeration=0.75, cfg_weight=0.4).numpy().reshape(-1)
                parts += [w, np.zeros(int(0.35 * m.sr), 'float32')]
            save(out, who, n, np.concatenate(parts), m.sr)
        return
    from qwen_tts import Qwen3TTSModel
    kind = 'CustomVoice' if who == 'aiden' else 'VoiceDesign'
    m = Qwen3TTSModel.from_pretrained(f'Qwen/Qwen3-TTS-12Hz-1.7B-{kind}', device_map='cpu', dtype=torch.float32, attn_implementation='sdpa')
    for n in range(1, TAKES + 1):
        torch.manual_seed(n)
        t = time.time()
        if who == 'aiden':
            w, sr = m.generate_custom_voice(text=TEXT, language='English', speaker='Aiden', instruct=AIDEN)
        else:
            w, sr = m.generate_voice_design(text=TEXT, language='English', instruct=DESIGN[who])
        save(out, who, n, w[0], sr)
        print('took', round(time.time() - t), 's', flush=True)


def listen(out):
    import re
    import difflib
    import librosa
    import numpy as np
    from faster_whisper import WhisperModel
    ear = WhisperModel('small.en', compute_type='int8')
    words = lambda s: re.sub(r"[^a-z' ]", ' ', s.lower().replace('-', ' ')).split()
    want = words(TEXT)
    for p in sorted(glob.glob(f'{out}/*.wav')):
        heard = ' '.join(s.text for s in ear.transcribe(p)[0])
        ok = sum(b.size for b in difflib.SequenceMatcher(None, want, words(heard)).get_matching_blocks())
        a, sr = librosa.load(p, sr=16000)
        f = librosa.pyin(a, fmin=75, fmax=650, sr=sr)[0]
        f = f[~np.isnan(f)]
        q = np.percentile(f, [5, 50, 95])
        line = f'{os.path.basename(p)[:-4]}: {len(a) / sr:.1f} s, words {ok}/{len(want)}, pitch {q.round()}, range {12 * np.log2(q[2] / q[0]):.1f} semitones\n   {heard}'
        print(line)
        open(p[:-4] + '.txt', 'w').write(line + '\n')
        os.remove(p)


if __name__ == '__main__':
    os.makedirs(sys.argv[2], exist_ok=True)
    listen(sys.argv[2]) if sys.argv[1] == 'listen' else make(sys.argv[1], sys.argv[2])
