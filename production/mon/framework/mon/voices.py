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
# Money kit (the founder, 2026-12-15, noise and echo): Praat's overlap-add resynthesis left a hiss under edge voices
# (their silence went from digital silence to about -65 dB) and can double a syllable when it misreads the pitch.
# Edge voices already get their moods from the request's rate and pitch, so here they skip it, as in Vedas.
EDGE_INTONATE = False
CLEAN = 7   # 7: Monty young Swara, Mumma Neerja; 6: Money cast all edge voices, no re-intonation for them; bump to invalidate the voice cache (5: every filter runs at 44.1 kHz, see the note in _phrase)
# Applied to every voice after its own EQ: even out level so quiet words stay audible, then catch peaks.
LEVEL = 'acompressor=threshold=-20dB:ratio=2.5:attack=6:release=140:makeup=2,alimiter=limit=0.9:attack=3:release=60'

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

    # ---------------- The Ways of Superstitions cast (2026-12-12) ----------------
    # Kaalu, the narrator cat: deep, smooth, deadpan. am_onyx, a touch slower and deeper (resampled), presence lift.
    'kaalu': dict(voice='am_onyx', speed=0.95, pitch=0.96, formant='shifted',
                  eq='highpass=f=60,equalizer=f=160:t=q:w=1:g=2.5,equalizer=f=3200:t=q:w=1.2:g=3.5', gain_db=2.5),
    # Pappu Chacha: loud, warm, dramatic Indian uncle. Kokoro's Hindi male voice speaking English, quick.
    'pappu': dict(voice='hm_psi', accent='in', speed=1.04, pitch=0.97, formant='shifted',
                  eq='highpass=f=70,equalizer=f=220:t=q:w=1:g=2,equalizer=f=2800:t=q:w=1.2:g=2.5', gain_db=2),
    # Dadi: slow, warm, wise grandmother. Kokoro's Hindi female voice, slower and a little deeper.
    'dadi': dict(voice='hf_beta', speed=0.86, pitch=0.92, formant='shifted',
                 eq='highpass=f=80,equalizer=f=3000:t=q:w=1.2:g=2.5', gain_db=1),
    # Tara (11): a real recorded child voice like Tiger, a little lower and quicker than Tiger so she sounds older.
    'tara': dict(engine='edge', voice='en-US-AnaNeural', hz=-10, rate=4, speed=1.0, pitch=1.0, formant='preserved',
                 eq='highpass=f=110,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000', gain_db=0.5),

    # ---------------- The Ways of Science cast (2026-12-14) ----------------
    # Mili (10): a real recorded child voice, UK Maisie (Tara is US Ana), bright and quick.
    'mili': dict(engine='edge', voice='en-GB-MaisieNeural', hz=-6, rate=3, speed=1.0, pitch=1.0, formant='preserved',
                 eq='highpass=f=110,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000', gain_db=0.5),
    # Gappu (6): smaller and slower, US Ana pitched up.
    'gappu': dict(engine='edge', voice='en-US-AnaNeural', hz=20, rate=-6, speed=1.0, pitch=1.0, formant='preserved',
                  eq='highpass=f=120,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000', gain_db=1),
    # Aai: warm, kind, firm. Kokoro's Hindi female voice in Indian English.
    'aai': dict(voice='hf_alpha', accent='in', speed=0.97, pitch=1.0, formant='preserved',
                eq='highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=2', gain_db=1),
    # Chipku: a dramatic filmi uncle of a gecko. Kokoro's Hindi male voice, a touch higher (he is small).
    'chipku': dict(voice='hm_omega', accent='in', speed=1.02, pitch=1.06, formant='shifted',
                   eq='highpass=f=80,equalizer=f=250:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1.2:g=3', gain_db=2),
    # Dabba: a polite robot. Kokoro am_puck, slightly higher, with a light buzzy tremolo (robot, no echo).
    'dabba': dict(voice='am_puck', speed=0.95, pitch=1.08, formant='shifted',
                  eq='highpass=f=140,tremolo=f=62:d=0.22,equalizer=f=2400:t=q:w=1:g=3,lowpass=f=9000', gain_db=1.5),
}

# The Ways of Numbers (2026-12-15): Ek Number Kirana Store. Voices kept apart from the other series.
VOICES.update({
    # Shunya: a talking zero, warm, wise and playful. Kokoro am_michael in Indian English, a touch bright.
    'shunya': dict(voice='am_michael', accent='in', speed=1.0, pitch=1.05, formant='shifted',
                   eq='highpass=f=80,equalizer=f=220:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1.2:g=2.5', gain_db=1.5),
    # Noor (9): bright and sure. UK Maisie, a little higher and quicker than Mili.
    'noor': dict(engine='edge', voice='en-GB-MaisieNeural', hz=8, rate=5, speed=1.0, pitch=1.0, formant='preserved',
                 eq='highpass=f=110,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000', gain_db=0.5),
    # Babloo (7): loud cricket-mad boy. US Ana pitched down, quick.
    'babloo': dict(engine='edge', voice='en-US-AnaNeural', hz=-30, rate=8, speed=1.0, pitch=1.0, formant='preserved',
                   eq='highpass=f=110,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000', gain_db=1),
    # Gilli: a tiny squeaky squirrel. US Ana pitched right up, fast.
    'gilli': dict(engine='edge', voice='en-US-AnaNeural', hz=80, rate=16, speed=1.0, pitch=1.0, formant='preserved',
                  eq='highpass=f=180,equalizer=f=3500:t=q:w=1.4:g=2,lowpass=f=12000', gain_db=0),
    # Dadi of Ek Number Kirana Store: brisk, sharp, loving. Kokoro hf_alpha, older and lower (not Aai, not hf_beta).
    'dadi_n': dict(voice='hf_alpha', accent='in', speed=0.92, pitch=0.9, formant='shifted',
                   eq='highpass=f=80,equalizer=f=3000:t=q:w=1.2:g=2', gain_db=1.5),
})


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
    # 2026-12-12 (the founder: exclamations, surprise, questions, disappointment, like real conversation)
    'shock': (1.12, 1.08, 2.0, 0.14),
    'surprised': (1.0, 1.06, 1.0, 0.2),
    'question': (0.97, 1.02, 0, 0.24),
    'curious': (0.94, 1.03, -0.5, 0.26),
    'disappointed': (0.86, 0.95, -1.0, 0.34),
    'scared': (1.06, 1.04, -1.0, 0.18),
    'joy': (1.08, 1.06, 1.5, 0.16),
    'sarcastic': (0.9, 0.98, 0, 0.3),
    'kind': (0.9, 1.0, -0.5, 0.28),
    # 2026-12-14 (The Ways of Science)
    'worried': (0.94, 1.02, -0.5, 0.28),
    'proud': (1.0, 1.03, 1.0, 0.22),
    'smug': (0.92, 0.99, 0.5, 0.28),
    'disgusted': (1.05, 1.04, 1.0, 0.2),
}

# Intonation: the melody of a phrase, reshaped with Praat (free, PSOLA, no phasey sound).
# range: how far the pitch swings around its middle (1 = as spoken, 1.4 = livelier, 0.8 = flatter).
# end: 'rise' lifts the last part of the phrase (questions, surprise), 'fall' drops it (disappointment, finality),
# by `amount` (0.2 = 20% higher or lower at the very end).
INTON = {   # range, end, amount
    'neutral': (1.12, None, 0), 'sure': (1.05, 'fall', 0.07), 'thinking': (0.95, None, 0),
    'excited': (1.45, None, 0), 'joy': (1.5, 'rise', 0.08), 'upset': (1.35, None, 0), 'angry': (1.3, 'fall', 0.1),
    'whine': (1.3, 'rise', 0.1), 'small': (0.85, 'fall', 0.06), 'sad': (0.75, 'fall', 0.12),
    'wonder': (1.3, 'rise', 0.1), 'shock': (1.6, None, 0), 'surprised': (1.5, 'rise', 0.3),
    'question': (1.25, 'rise', 0.3), 'curious': (1.25, 'rise', 0.15), 'disappointed': (0.8, 'fall', 0.18),
    'scared': (1.25, 'rise', 0.06), 'sarcastic': (0.8, 'fall', 0.1), 'kind': (1.12, 'fall', 0.05),
    'worried': (1.1, 'rise', 0.08), 'proud': (1.3, 'fall', 0.06), 'smug': (0.9, 'fall', 0.08), 'disgusted': (1.4, None, 0),
}
INTON_V = 3


def _shape(mood, text):
    """Intonation for a phrase: its mood's, plus what its last punctuation says when the mood is plain."""
    rf, end, amt = INTON.get(mood, INTON['neutral'])
    t = text.rstrip()
    if mood in ('neutral', 'sure', 'thinking'):
        if t.endswith('?'):
            rf, end, amt = 1.25, 'rise', 0.3
        elif t.endswith('!'):
            rf, end, amt = 1.35, None, 0
    return rf, end, amt


def _intonate(b, sr, mood, text):
    rf, end, amt = _shape(mood, text)
    if abs(rf - 1) < 1e-3 and not end:
        return b
    try:
        import parselmouth
        from parselmouth.praat import call
        snd = parselmouth.Sound(np.asarray(b, dtype=np.float64), sampling_frequency=sr)
        f0 = snd.to_pitch(0.01, 60, 650).selected_array['frequency']
        f0 = f0[f0 > 0]
        if len(f0) < 10:
            return b
        med = float(np.median(f0))   # this voice's own range, so octave slips aren't mistaken for melody
        man = call(snd, 'To Manipulation', 0.01, max(50, 0.55 * med), min(800, 2.1 * med))
        tier = call(man, 'Extract pitch tier')
        n = int(call(tier, 'Get number of points'))
        if n < 6:
            return b
        ts = np.array([call(tier, 'Get time from index', i) for i in range(1, n + 1)])
        fs = np.array([call(tier, 'Get value at index', i) for i in range(1, n + 1)])
        mid = np.exp(np.median(np.log(fs)))
        fs = np.clip(fs, mid / 1.7, mid * 1.7)
        new = mid * (fs / mid) ** rf
        if end:
            t1 = ts[-1]
            t0 = max(ts[0], t1 - min(0.6, 0.45 * (t1 - ts[0])))
            w = np.clip((ts - t0) / max(t1 - t0, 1e-3), 0, 1) ** 1.4
            if end == 'rise':   # first undo the speaker's own end-of-sentence drop, then lift
                new = np.where(w > 0, np.maximum(new, mid * (1 + 0.1 * w)), new)
            new = new * ((1 + amt) if end == 'rise' else (1 - amt)) ** w
        new = np.clip(new, mid / 2.2, mid * 2.4)
        call(tier, 'Remove points between', 0, snd.duration)
        for t, f in zip(ts, new):
            call(tier, 'Add point', float(t), float(f))
        call([man, tier], 'Replace pitch tier')
        out = call(man, 'Get resynthesis (overlap-add)')
        return out.values[0].astype(np.float64)
    except Exception as e:   # never lose a line over intonation
        print('intonation skipped:', e)
        return b
_TAG = re.compile(r'\[(\w+)\]')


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
    'shock': (10, 18, 8), 'surprised': (2, 16, 4), 'question': (-2, 6, 0), 'curious': (-6, 6, -5),
    'disappointed': (-14, -12, -15), 'scared': (6, 10, -10), 'joy': (8, 16, 6), 'sarcastic': (-8, -4, 0),
    'kind': (-8, 0, -5),
    'worried': (-4, 4, -5), 'proud': (2, 8, 4), 'smug': (-6, -2, 0), 'disgusted': (6, 10, 6),
}
EDGE_PACE = -6   # %, slower like the other voices


EDGE_CACHE = os.path.join(ROOT, 'edge_cache')   # raw edge-tts MP3s, one per phrase, shareable between machines
EDGE_NEEDED = []   # phrases this run could not fetch (no internet to speech.platform.bing.com)


class EdgeMissing(RuntimeError):
    pass


def _hindi_script(text):
    """For the Hindi voices (hi-IN-...): Hindi words from the shared list go in Devanagari, so they're said as
    in Hindi, and English stays English (these voices read mixed Hindi and English, as people talk). Words that are also English (main, par, ab) stay as written."""
    def sub(m):
        w = m.group(0)
        if "'" in w:   # "Nani's", "you're": a Hindi voice reads these fine in Roman; Devanagari plus 's breaks
            return w
        hi = hindi.WORDS.get(w.lower())
        return hi if hi and w.lower() not in hindi.LEX.get('only_next_to_hindi', []) else w
    return re.sub(r"[A-Za-z]+(?:'[A-Za-z]+)?", sub, text)


def edge_request(text, v, mood):
    text = _hindi_script(text) if v['voice'].startswith('hi-IN') else hindi.edge_text(text, v["voice"])
    r, p, vol = EDGE_MOODS.get(mood, (0, 0, 0))
    r, p = r + v.get('rate', 0), p + v.get('hz', 0)
    req = dict(text=text, voice=v['voice'], rate=f'{r + EDGE_PACE:+d}%', pitch=f'{p:+d}Hz', volume=f'{vol:+d}%')
    key = hashlib.sha1(json.dumps(req, sort_keys=True).encode()).hexdigest()[:16]
    return key, req


def _edge_raw(text, v, mood):
    """Edge phrases are kept in edge_cache/<key>.mp3. When this machine can't reach the edge service, the
    request is listed in EDGE_NEEDED and EdgeMissing is raised; edge_fetch.py on any machine with internet
    downloads them (see NOTES.md)."""
    import shutil
    key, req = edge_request(text, v, mood)
    cached = os.path.join(EDGE_CACHE, key + '.mp3')
    with tempfile.NamedTemporaryFile(suffix='.mp3', delete=False) as tf:
        mp3 = tf.name
    if os.path.exists(cached) and os.path.getsize(cached) > 0:
        shutil.copy(cached, mp3)
        return mp3
    try:
        _edge_online(text, v, mood, mp3)
    except Exception:
        EDGE_NEEDED.append(dict(key=key, **req))
        raise EdgeMissing(f'edge-tts unreachable for: {text[:40]}')
    os.makedirs(EDGE_CACHE, exist_ok=True)
    shutil.copy(mp3, cached)
    return mp3


def _edge_online(text, v, mood, mp3):
    import asyncio, edge_tts, certifi
    if os.path.exists(EDGE_CA):
        certifi.where = lambda: EDGE_CA
        import importlib, edge_tts.communicate as ec
        import ssl
        ec.SSL_CTX = ssl.create_default_context(cafile=EDGE_CA)
    _, req = edge_request(text, v, mood)
    c = edge_tts.Communicate(req['text'], req['voice'], rate=req['rate'], pitch=req['pitch'], volume=req['volume'])
    for n in range(2 if os.environ.get('MON_OFFLINE_EDGE') is None else 0):
        try:
            asyncio.run(c.save(mp3)); return
        except Exception:
            if n == 1: raise
    raise RuntimeError('edge offline')


def _safe_eq(eq, sr=44100):
    """Keep every filter frequency below 0.48x the rate the filter runs at. An ffmpeg lowpass at the Nyquist
    frequency (sr/2) rings as a loud whine there: Gilli's lowpass=f=12000 on 24 kHz edge audio screeched through
    num01 (the founder, 2026-12-15). Filters now run at 44.1 kHz, so this only guards against a future slip."""
    if not eq:
        return eq
    lim = int(sr * 0.48)
    return re.sub(r'\b(lowpass|highpass|equalizer)=f=(\d+)', lambda m: f'{m.group(1)}=f={min(int(m.group(2)), lim)}', eq)


def _phrase(text, v, mood):
    ms, mp, mg, _ = MOODS[mood]
    if v.get('engine') == 'edge':
        mp3 = _edge_raw(text, v, mood)
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tf:
            out = tf.name
        # Resample to 44.1 kHz BEFORE any filter. Edge MP3s are 24 kHz, so their top frequency is 12 kHz; a
        # lowpass or EQ band at or above 12 kHz run at 24 kHz is unstable and buries the voice in a loud
        # 12 kHz whine (Gilli's lowpass=f=12000 did this in num01, 2026-12-15). At 44.1 kHz every value is safe.
        # 'young' (Money kit): resample a grown-up voice up a little (pitch and vocal tract together, no phase
        # vocoder, so no echo) to make a child of it; the rate in the request makes up the speed.
        young = f"asetrate={int(round(44100 * v['young']))},aresample=44100" if v.get('young') else None
        filt = [x for x in ('aresample=44100', young, _safe_eq(v.get('eq')), LEVEL) if x]
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mp3, '-af', ','.join(filt), '-ac', '1', out], check=True)
        b, _ = sf.read(out); os.remove(mp3); os.remove(out)
        return _finish(_intonate(b, 44100, mood, text) if EDGE_INTONATE else b, mg)
    pitch = v['pitch'] * mp
    shifted = v['formant'] == 'shifted' and abs(pitch - 1) > 1e-3
    spd = v['speed'] * PACE * ms / (pitch if shifted else 1.0)
    k = kokoro()
    spd = min(max(spd, 0.5), 2.0)
    if hindi.has_hindi(text) or v.get('accent'):   # Hindi words keep their everyday Hindi sounds; accent='in' = Indian English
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
    if not shifted:
        filt.append('aresample=44100')   # Kokoro is 24 kHz: filter at 44.1 kHz, as for edge voices above
    if v.get('eq'):
        filt.append(_safe_eq(v['eq']))
    filt.append(LEVEL)
    filt.append('aresample=44100')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', ','.join(filt), '-ac', '1', out], check=True)
    b, _ = sf.read(out)
    os.remove(raw); os.remove(out)
    return _finish(_intonate(b, 44100, mood, text), mg)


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
        elif st.endswith('?'):
            m = 'question'
        elif st.endswith('...') or st.startswith('...'):
            m = 'small'
        else:
            m = 'neutral'
        out.append(f'[{m}]{st}')
    return ' '.join(out) if out else text


def _synth_eleven(text, vkey, v):
    """An ElevenLabs line (mon/eleven.py): the whole line in one take, moods as v3 audio tags. Only a highpass, a
    gentle lowpass and the shared LEVEL chain are added, at 44.1 kHz. The lowpass is needed: the narrator's
    sibilants put 4.5% of a window's energy above 11 kHz (audio check limit 3%, num03 2026-12-19); the
    narrator gets it twice (his last "s" before a quiet moment stopped five num11-30 renders, 2026-12-23)."""
    src = eleven.mp3(text, vkey)
    eq = 'highpass=f=80,lowpass=f=9500' + (',lowpass=f=9500' if vkey == 'narrator' else '')
    with open(src, 'rb') as f:   # the content, not only the name: a line cut again keeps its name
        content = hashlib.sha1(f.read()).hexdigest()
    h = hashlib.sha1(json.dumps([os.path.basename(src), content, eq, LEVEL, v.get('gain_db', 0)]).encode()).hexdigest()[:16]
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, f'{vkey}_eleven_{h}.wav')
    if not os.path.exists(path):
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tf:
            out = tf.name
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', f'aresample=44100,{eq},{LEVEL}',
                        '-ac', '1', '-ar', '44100', out], check=True)
        b, _ = sf.read(out)
        os.remove(out)
        b = _finish(b, 0)
        sf.write(path, b / (np.max(np.abs(b)) + 1e-9) * 0.9, 44100)
    info = sf.info(path)
    return path, info.frames / info.samplerate


def synth(text, vkey, out_path=None):
    if eleven.handles(vkey):
        return _synth_eleven(text, vkey, VOICES[vkey])
    """Returns (path, duration). Cached by text+voice settings. Text may carry [mood] tags."""
    v = VOICES[vkey]
    if v.get('engine') == 'edge':
        text = auto_moods(text)
    h = hashlib.sha1(json.dumps([text, v, PACE, RB, CLEAN, LEVEL, MOODS, INTON, INTON_V, hindi.WORDS, hindi.EDGE, hindi.FIXED, hindi._IN, hindi.LEX, 'in2'] + ([EDGE_MOODS, EDGE_PACE] if v.get('engine') == 'edge' else []), sort_keys=True).encode()).hexdigest()[:16]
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
        out, missing = [], 0
        for n, (mood, seg) in enumerate(parts):
            try:
                out.append(_phrase(seg, v, mood))
            except EdgeMissing:
                missing += 1   # keep going so every missing phrase of the line gets listed
                continue
            if n < len(parts) - 1:
                out.append(np.zeros(int(MOODS[mood][3] * 44100)))
        if missing:
            raise EdgeMissing(f'{missing} edge phrase(s) missing for {vkey}')
        b = np.concatenate(out)
        b = b / max(np.max(np.abs(b)) / 0.9, 1.0) if len(parts) > 1 else b / (np.max(np.abs(b)) + 1e-9) * 0.9
        from .audiocheck import check_voice
        check_voice(b, 44100, f'{vkey}: {text[:50]}')   # a whine or shrill tone stops the render; nothing bad is cached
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


# The Ways of Money (2026-12-15): Kamal Vihar colony. Voices kept apart from the other series.
# Round 2 (the founder, 2026-12-15: "the Hindi accent of the character chavanni is not up to the mark", "there is noise
# and echo in the voice"): every voice is a real recorded Microsoft neural voice, as in the founder's Vedas series
# (Ma = Neerja Expressive, Baba = Prabhat). Kokoro voices carry a breathy noise floor about 50 dB down and a
# slightly roomy tail, and the American Kokoro voice could only fake Indian sounds. The adults are now real
# Indian voices (en-IN and hi-IN), which say Hindi words the way they're said in Indian homes. Edge voices
# also skip the Praat re-intonation (see EDGE_INTONATE): their moods come from rate and pitch in the request.
VOICES.update({
    # Chavanni: a retired 25-paise coin, a grown-up woman, warm, quick and chatty. Neerja Expressive (Vedas' Ma),
    # a little higher and quicker than Ma so the two stay apart.
    'chavanni': dict(engine='edge', voice='en-IN-NeerjaExpressiveNeural', hz=6, rate=4, speed=1.0, pitch=1.0,
                     formant='preserved', eq='highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=1.5', gain_db=0.5),
    # Ira (10): bright, quick and sure. UK Maisie, lower than Noor and Mili.
    'ira': dict(engine='edge', voice='en-GB-MaisieNeural', hz=-16, rate=6, speed=1.0, pitch=1.0, formant='preserved',
                eq='highpass=f=110,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000', gain_db=0.5),
    # Monty (7): small, loud, fast and sincere. Round 3 (the founder, 2026-12-15: "Make the accent of Monty and Mumma
    # also better in terms of Hindi accent. The voice is okay"): Swara, the Hindi voice, so his English is Indian
    # and his Hindi words are read from Devanagari, made a child by a small resample (young=1.12: pitch and
    # vocal tract up 12%, about 320 Hz like the US Ana voice he had) with no phase vocoder.
    'monty': dict(engine='edge', voice='hi-IN-SwaraNeural', hz=10, rate=-2, young=1.12, speed=1.0, pitch=1.0,
                  formant='preserved', eq='highpass=f=110,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000', gain_db=1),
    # Dheeru: a very slow, deep, sleepy snail. UK Ryan, slowed and lowered by the service itself (no resampling).
    'dheeru': dict(engine='edge', voice='en-GB-RyanNeural', hz=-14, rate=-30, speed=1.0, pitch=1.0, formant='preserved',
                   eq='highpass=f=60,equalizer=f=150:t=q:w=1:g=3,equalizer=f=3200:t=q:w=1.2:g=2', gain_db=1),
    # Mumma (Shalini): warm, brisk, a little dry. Round 3: Neerja (the calmer Indian voice, not Chavanni's Expressive
    # one), lower and a touch slower, so she sounds like an Indian mother and not like Chavanni.
    'mumma': dict(engine='edge', voice='en-IN-NeerjaNeural', hz=-12, rate=-4, speed=1.0, pitch=1.0, formant='preserved',
                  eq='highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=1.5', gain_db=0.5),
    # Kulfi Bhaiya: cheerful street seller. Prabhat (Vedas' Baba), brisk and a little higher.
    'kulfi': dict(engine='edge', voice='en-IN-PrabhatNeural', hz=8, rate=4, speed=1.0, pitch=1.0, formant='preserved',
                  eq='highpass=f=60,equalizer=f=150:t=q:w=1:g=3,equalizer=f=3200:t=q:w=1.2:g=2', gain_db=1),
    # Gopal Bhaiya: the fruit seller, kind and unhurried. Madhur, the Hindi man's voice speaking English, slower.
    'gopal': dict(engine='edge', voice='hi-IN-MadhurNeural', hz=-6, rate=-6, speed=1.0, pitch=1.0, formant='preserved',
                  eq='highpass=f=60,equalizer=f=150:t=q:w=1:g=3,equalizer=f=3200:t=q:w=1.2:g=2', gain_db=1),
})
# Papa (Vikram), from episode 2: voiced by ElevenLabs (mon/eleven.py); this edge voice is only a fallback.
VOICES['papa'] = dict(VOICES['kulfi'], hz=-6, rate=-4)
