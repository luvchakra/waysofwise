"""Voice casting + TTS with caching. Kokoro-onnx, post-processed with ffmpeg rubberband."""
import os, re, hashlib, json, subprocess, tempfile
import numpy as np, soundfile as sf
from . import hindi, eleven

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS = os.path.join(ROOT, 'models')
CACHE = os.path.join(ROOT, 'cache', 'vo')
SR = 24000
_k = None


def kokoro():
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(os.path.join(MODELS, 'kokoro-v1.0.onnx'), os.path.join(MODELS, 'voices-v1.0.bin'))
    return _k


# pitch: rubberband ratio (1.26 = +4 semitones). formant 'shifted' moves formants with pitch
# (smaller/bigger vocal tract), 'preserved' keeps them.
# eq: ffmpeg filter chain appended after pitch shift. gain_db: loudness offset in the mix.
# Global pacing: every voice speaks at this fraction of its listed speed (the founder: slower, calmer delivery).
PACE = 0.9
# Clean voices (the founder, 2026-12-11: no echo, no phasey "bathroom" sound, clear and loud).
# A 'shifted' voice is NOT run through a phase vocoder any more: Kokoro speaks slower/faster by the pitch
# ratio and the result is simply resampled (asetrate), which gives the same pitch+formant shift with no
# artifacts. Rubberband is only used for formant='preserved' voices whose pitch is not 1.0.
RB = 'transients=smooth:window=long:smoothing=on:pitchq=quality:phase=laminar'
CLEAN = 4   # bump to invalidate the voice cache
# Applied to every voice after its own EQ: even out level so quiet words stay audible, then catch peaks.
LEVEL = 'acompressor=threshold=-20dB:ratio=2.5:attack=6:release=140:makeup=2,alimiter=limit=0.9:attack=3:release=60'
# Series-rules episodes (whisker/rules.py; the founder 2026-12-19: "clean up the sound properly, remove any unnecessary code
# or filters" and "make the pace of the video slower"): the same voices, but plain. No per-voice EQ boosts, no
# compressors or limiters (they lifted the noise between words); only a 70 Hz high-pass. Everyone speaks slower.
# Episode(rules=True) switches this on.
PLAIN = False
SLOW = 0.9          # speed factor for Kokoro voices when PLAIN (0.9 = 10% slower)
EDGE_SLOW = -10     # extra rate % for edge voices when PLAIN
# Clear Kokoro voices for series-rules episodes (the founder 2026-12-19: "narrator voice is not clear. clean it properly, seems
# choppy and noisy"). Kokoro breaks up when asked to speak much slower than its natural speed (PACE x mood speeds took
# the narrator down to ~0.7x), and the compressor's make-up gain lifted the noise floor between words. CLEAR keeps
# Kokoro near its natural speed (moods change pace only a little), drops compressors and limiters, and resamples with
# soxr. The slower storytelling pace comes from the pauses between lines, not from the voice. Episode(rules=True)
# switches it on; edge-tts voices are unchanged.
CLEAR = False
CLEAR_MIN = 0.9     # slowest Kokoro speed allowed when CLEAR

VOICES = {
    'narrator': dict(voice='bm_fable', speed=0.92, pitch=1.0, formant='preserved',
                     eq='highpass=f=70,equalizer=f=3000:t=q:w=1.2:g=2', gain_db=0),
    'whisker': dict(voice='bm_lewis', speed=0.84, pitch=0.93, formant='shifted',
                    eq='highpass=f=55,equalizer=f=140:t=q:w=1:g=4,equalizer=f=3200:t=q:w=1.2:g=3,'
                       'acompressor=threshold=0.1:ratio=3:attack=10:release=200', gain_db=3),
    # Tiger (the founder, 2026-12-11: a real child, not "a lady speaking through him", and no echo).
    # af_heart is the driest, cleanest Kokoro voice (af_bella has a breathy, roomy tail); a little af_sky
    # makes it lighter. Raised 1.32x by plain resampling = child pitch (about 275 Hz) and a small vocal tract.
    # The gate closes the gaps between words so no tail hangs after them.
    # Round 3 (the founder, 2026-12-12): a real recorded child voice. Microsoft "Ana" (en-US-AnaNeural) via the
    # free edge-tts service (needs speech.platform.bing.com reachable). Recorded dry, no pitch shifting.
    # Moods become per-phrase prosody (rate/pitch) instead of resampling.
    'tiger': dict(engine='edge', voice='en-US-AnaNeural', speed=1.0, pitch=1.0, formant='preserved',
                  eq='highpass=f=110,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000', gain_db=0.5),
    'bruno': dict(voice='am_fenrir', speed=0.95, pitch=0.82, formant='shifted',
                  eq='highpass=f=60,equalizer=f=250:t=q:w=1:g=3', gain_db=1),
    # Child characters (the founder, 2026-12-12): every child gets a real recorded-child voice, each one distinct.
    # Only two English child voices exist (Ana, US; Maisie, UK), so each character also gets its own pitch (Hz) and pace (%).
    'megh': dict(engine='edge', voice='en-GB-MaisieNeural', hz=-28, rate=-8, speed=1.0, pitch=1.0, formant='preserved',
                 eq='highpass=f=100,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000', gain_db=0.5),   # quieter boy
    'naya': dict(engine='edge', voice='en-US-AnaNeural', hz=26, rate=4, speed=1.0, pitch=1.0, formant='preserved',
                 eq='highpass=f=120,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000', gain_db=0.5),   # little cream cat, ep22
    'boy': dict(engine='edge', voice='en-US-AnaNeural', hz=-45, rate=2, speed=1.0, pitch=1.0, formant='preserved',
                eq='highpass=f=100,equalizer=f=250:t=q:w=1:g=1.5,lowpass=f=11000', gain_db=2),         # tea boy, ep36
    'girl': dict(engine='edge', voice='en-GB-MaisieNeural', hz=0, rate=-4, speed=1.0, pitch=1.0, formant='preserved',
                 eq='highpass=f=120,lowpass=f=11000', gain_db=0),                                         # little girl, ep42
    'sultan': dict(voice='bm_daniel', speed=0.95, pitch=1.06, formant='preserved',
                   eq='highpass=f=80,equalizer=f=3500:t=q:w=1:g=2', gain_db=0),
    'kitten': dict(engine='edge', voice='en-GB-MaisieNeural', hz=22, rate=6, speed=1.0, pitch=1.0, formant='preserved',
                   eq='highpass=f=130,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11500', gain_db=0),   # Mithu, bright and tiny
    'auntie': dict(voice='hf_alpha', speed=1.0, pitch=1.0, formant='preserved', eq='highpass=f=90', gain_db=0),
}


# Emotion: Kokoro has no emotion control, so feeling comes from pace, pitch and level per phrase.
# In a story line write  "[upset]Bruno took my fish head! [small]But... he's bigger than me."
# Each tag lasts until the next one; untagged text is neutral. Captions never show the tags.
MOODS = {   # speed multiplier, pitch multiplier, gain dB, pause after the phrase (s)
    'neutral': (1.0, 1.0, 0, 0.22),
    'excited': (1.1, 1.05, 1.0, 0.16),
    'upset': (1.12, 1.06, 1.5, 0.14),
    'angry': (1.08, 1.02, 2.0, 0.16),
    'whine': (0.95, 1.06, 0.5, 0.22),
    'small': (0.86, 0.97, -1.5, 0.32),
    'sad': (0.84, 0.95, -1.5, 0.36),
    'wonder': (0.84, 1.03, -1.0, 0.34),
    'thinking': (0.92, 0.99, -0.5, 0.3),
    'sure': (0.97, 1.0, 0.5, 0.24),
}
_TAG = re.compile(r'\[(\w[\w ]*)\]')   # one word, or an Eleven v3 tag of a few words


def strip_moods(text):
    return ' '.join(_TAG.sub(' ', text).split())


def _style(k, voice):
    if isinstance(voice, str):
        return voice
    return sum(k.get_voice_style(n) * w for n, w in voice) / sum(w for _, w in voice)


EDGE_CA = os.path.expanduser('~/.ccr/ca-bundle.crt')
# Edge voices: how far each mood moves pitch (Hz) and rate (%) - a real voice needs gentler moves than Kokoro.
EDGE_MOODS = {   # rate %, pitch Hz, volume %
    'neutral': (0, 0, 0), 'excited': (8, 12, 0), 'upset': (10, 14, 5), 'angry': (6, 6, 8),
    'whine': (-4, 14, 0), 'small': (-14, -6, -25), 'sad': (-18, -14, -20), 'wonder': (-16, 4, -35),
    'thinking': (-8, -4, -5), 'sure': (-4, -2, 0),
}
EDGE_PACE = -6   # %, slower like the other voices


def _edge_raw(text, v, mood):
    import asyncio, edge_tts, certifi
    if os.path.exists(EDGE_CA):
        certifi.where = lambda: EDGE_CA
        import importlib, edge_tts.communicate as ec
        import ssl
        ec.SSL_CTX = ssl.create_default_context(cafile=EDGE_CA)
    r, p, vol = EDGE_MOODS.get(mood, (0, 0, 0))
    r, p = r + v.get('rate', 0), p + v.get('hz', 0)
    with tempfile.NamedTemporaryFile(suffix='.mp3', delete=False) as tf:
        mp3 = tf.name
    text = hindi.edge_text(text, v['voice'])   # Hindi words: the shared lexicon's respelling for this voice
    c = edge_tts.Communicate(text, v['voice'], rate=f'{r + EDGE_PACE + (EDGE_SLOW if PLAIN else 0):+d}%', pitch=f'{p:+d}Hz', volume=f'{vol:+d}%')
    for n in range(4):
        try:
            asyncio.run(c.save(mp3)); break
        except Exception:
            if n == 3: raise
    return mp3


def _phrase(text, v, mood):
    ms, mp, mg, _ = MOODS[mood]
    if v.get('engine') == 'edge':
        mp3 = _edge_raw(text, v, mood)
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tf:
            out = tf.name
        filt = ['highpass=f=70', 'aresample=44100'] if PLAIN else [x for x in (v.get('eq'), LEVEL, 'aresample=44100') if x]
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mp3, '-af', ','.join(filt), '-ac', '1', out], check=True)
        b, _ = sf.read(out); os.remove(mp3); os.remove(out)
        return _finish(b, mg)
    pitch = v['pitch'] * mp
    shifted = v['formant'] == 'shifted' and abs(pitch - 1) > 1e-3
    if CLEAR:
        spd = max(v['speed'] * (1 + (ms - 1) * 0.3), CLEAR_MIN) / (pitch if shifted else 1.0)
    else:
        spd = v['speed'] * PACE * ms * (SLOW if PLAIN else 1.0) / (pitch if shifted else 1.0)
    k = kokoro()
    spd = min(max(spd, 0.5), 2.0)
    if hindi.has_hindi(text):   # Hindi words keep their Hindi sounds (production/hindi/lexicon.json)
        a, sr = k.create(hindi.phonemes(text, k.tokenizer, v.get('accent'), v['voice']), voice=_style(k, v['voice']), speed=spd, is_phonemes=True)
    else:
        a, sr = k.create(text, voice=_style(k, v['voice']), speed=spd, lang='en-us')
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tf:
        raw = tf.name
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tf:
        out = tf.name
    sf.write(raw, a, sr)
    filt = []
    if shifted:
        filt.append(f"asetrate={int(round(sr * pitch))},aresample=44100:resampler=soxr")
    elif abs(pitch - 1) > 1e-3:
        filt.append(f"rubberband=pitch={pitch}:formant=preserved:{RB}")
    if CLEAR:
        filt.append(','.join(x for x in (v.get('eq') or 'highpass=f=70').split(',') if not x.startswith('acompressor')))
        filt.append('aresample=44100:resampler=soxr')
    elif PLAIN:
        filt.append('highpass=f=70')
    else:
        if v.get('eq'):
            filt.append(v['eq'])
        filt.append(LEVEL)
    filt.append('aresample=44100')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', ','.join(filt), '-ac', '1', out], check=True)
    b, _ = sf.read(out)
    os.remove(raw); os.remove(out)
    return _finish(b, mg)


def _finish(b, mg):
    # trim silence at both ends, level the phrase, apply the mood's gain
    e = np.abs(b) > 0.01 * np.max(np.abs(b))
    i0, i1 = np.argmax(e), len(e) - np.argmax(e[::-1])
    b = b[max(i0 - 441, 0):i1 + 2205]
    b[-2205:] *= np.linspace(1, 0, 2205) ** 2
    rms = np.sqrt(np.mean(b[np.abs(b) > 0.05 * np.max(np.abs(b))] ** 2)) + 1e-9
    return b * (0.12 / rms) * 10 ** (mg / 20)


_SAD = re.compile(r"\b(lost|sorry|miss|missed|alone|cry|crying|gone|sad|hurt|hurts|nobody|never again|tired|scared|afraid)\b", re.I)
_UPSET = re.compile(r"\b(took|stole|not fair|mine|stop|hate|why won't|it's not|no!|go away|thief|chor)\b", re.I)


def auto_moods(text):
    """Child lines without [mood] tags get one per sentence from punctuation and a few words, so feeling
    comes through without hand-tagging every episode. Hand tags always win."""
    if '[' in text:
        return text
    out = []
    for sen in re.findall(r'[^.!?]+(?:\.\.\.|[.!?]+)?\s*', text):
        st = sen.strip()
        if not st:
            continue
        if _SAD.search(st) and not st.endswith('!'):
            m = 'sad'
        elif st.endswith('!') and _UPSET.search(st):
            m = 'upset'
        elif st.endswith('!'):
            m = 'excited'
        elif st.endswith('...') or st.startswith('...'):
            m = 'small'
        else:
            m = 'neutral'
        out.append(f'[{m}]{st}')
    return ' '.join(out) if out else text


def _synth_eleven(text, vkey):
    """An ElevenLabs line (whisker/eleven.py), close and dry: only a rumble filter, no compressor, no EQ, no reverb."""
    src = eleven.mp3(text, vkey)
    os.makedirs(CACHE, exist_ok=True)
    # the 2:59 Reel copy speaks a touch faster, pitch kept (as ep37's)
    fast = os.environ.get('WHISKER_REEL') == '1'
    path = os.path.join(CACHE, os.path.basename(src)[:-4] + ('_e1x110.wav' if fast else '_e1.wav'))
    if not os.path.exists(path) or os.path.getmtime(path) < os.path.getmtime(src):   # made, or cut again
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tf:
            out = tf.name
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af',
                        'highpass=f=70,aresample=44100:resampler=soxr' + (',atempo=1.1' if fast else ''),
                        '-ac', '1', out], check=True)
        b, _ = sf.read(out)
        os.remove(out)
        b = _finish(b, 0)
        sf.write(path, b / (np.max(np.abs(b)) + 1e-9) * 0.9, 44100)
    info = sf.info(path)
    return path, info.frames / info.samplerate


def synth(text, vkey, out_path=None):
    if eleven.handles(vkey):
        return _synth_eleven(text, vkey)
    """Returns (path, duration). Cached by text+voice settings. Text may carry [mood] tags."""
    v = VOICES[vkey]
    if v.get('engine') == 'edge':
        text = auto_moods(text)
    # Lines with Hindi words also key on those words' lexicon entries; other lines keep their old key (and sound).
    hw = sorted(set(w for a, b, w, x in hindi.hindi_spans(text) if x))
    hk = [[w, hindi.LEX['words'].get(w), hindi.WORDS.get(w), 'hi1'] for w in hw]
    h = hashlib.sha1(json.dumps([text, v, PACE, RB, CLEAN, LEVEL, MOODS] + (['plain', SLOW, EDGE_SLOW] if PLAIN else []) + (['clear', CLEAR_MIN] if CLEAR and v.get('engine') != 'edge' else []) + ([EDGE_MOODS, EDGE_PACE] if v.get('engine') == 'edge' else []) + ([hk] if hk else []), sort_keys=True).encode()).hexdigest()[:16]
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, f'{vkey}_{h}.wav')
    if not os.path.exists(path):
        parts, mood, pos = [], 'neutral', 0
        for m in list(_TAG.finditer(text)) + [None]:
            seg = text[pos:m.start() if m else len(text)].strip()
            if seg:
                parts.append((mood, seg))
            if m:
                mood, pos = (m.group(1) if m.group(1) in MOODS else 'neutral'), m.end()
        out = []
        for n, (mood, seg) in enumerate(parts):
            out.append(_phrase(seg, v, mood))
            if n < len(parts) - 1:
                out.append(np.zeros(int(MOODS[mood][3] * 44100)))
        b = np.concatenate(out)
        b = b / max(np.max(np.abs(b)) / 0.9, 1.0) if len(parts) > 1 else b / (np.max(np.abs(b)) + 1e-9) * 0.9
        sf.write(path, b, 44100)
    info = sf.info(path)
    return path, info.frames / info.samplerate


def envelope(path, fps=24):
    a, sr = sf.read(path)
    hop = sr // fps
    n = len(a) // hop + 1
    e = np.array([np.sqrt(np.mean(a[k * hop:(k + 1) * hop] ** 2)) if k * hop < len(a) else 0 for k in range(n)])
    e = np.nan_to_num(e)
    e = e / (e.max() + 1e-9)
    return np.clip((e - 0.08) / 0.6, 0, 1).tolist()
