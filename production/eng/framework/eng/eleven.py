"""ElevenLabs voices for The Ways of English, episode 11 on (the founder, 2026-12-19: new episodes always use ElevenLabs).

Used by an episode made with Episode(..., tts='eleven') (eng/kit.py does it); episodes 1-10 keep their voices.
- eleven/voices.json maps role -> voice id.
- Every line is cached as eleven/mp3/<role>_<hash>.mp3 (hash of voice id + exact text + model eleven_v3 + stability
  0.5). A render that finds the file spends nothing; one that doesn't STOPS (no surprise credits).
- New lines, the cheap way (the founder, 2026-12-23: optimise credits): python3 eleven_manifest.py <batch> eng11 eng12 ...
  lists ONE take per role over several episodes; make each take once, cut it with eleven_cut.py.
- [tag] is a voice tag sent to Eleven v3 as it is written (it costs characters, so use few); {mood} or {mood_arms}
  is the acting for the drawing (eng/kit.py) and is never sent. Hindi words go in Devanagari.
"""
import os, re, json, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, 'eleven')
CACHE = os.path.join(DIR, 'mp3')   # not 'cache': .gitignore drops every cache/ folder
VOICES_JSON = os.path.join(DIR, 'voices.json')
MODEL = 'eleven_v3'
ON = False   # set by Episode.build for an episode with tts='eleven'

_ACT = re.compile(r'\{\w+\}')   # {mood} or {mood_arms}: acting for the drawing, never sent to the voice
NOT_HINDI = {'india'}


def load_voices():
    with open(VOICES_JSON) as f:
        return json.load(f)


def handles(vkey):
    return ON and bool(load_voices().get(vkey))


def _hindi_words():
    from . import hindi
    try:
        lex = json.load(open(os.path.join(ROOT, '..', '..', 'hindi', 'lexicon.json'), encoding='utf-8'))
        near = set(lex.get('only_next_to_hindi', []))
        extra = {k: v['hi'] for k, v in lex.get('words', {}).items() if isinstance(v, dict) and v.get('hi')}
    except Exception:
        near, extra = set(), {}
    words = dict(extra)
    words.update({k: v for k, v in hindi.WORDS.items() if isinstance(v, str) and re.search('[\u0900-\u097F]', v)})
    return words, near


def hindi_say(text):
    words, near = _hindi_words()
    toks = re.split(r"([A-Za-z']+)", text)
    low = [t.lower() for t in toks]

    def hind(i):
        w = low[i]
        return w in words and w not in NOT_HINDI and w not in near
    out = []
    for i, t in enumerate(toks):
        w = low[i]
        if i % 2 == 1 and w in words and w not in NOT_HINDI:
            if w not in near or (i >= 2 and hind(i - 2)) or (i + 2 < len(toks) and hind(i + 2)):
                out.append(words[w]); continue
        out.append(t)
    return ''.join(out)


def eleven_text(text):
    return ' '.join(_ACT.sub(' ', hindi_say(text)).split())


def line_file(text, role):
    """(path, exact text sent, voice id) of one line's mp3."""
    vid = load_voices()[role]
    say = eleven_text(text)
    body = dict(text=say, model_id=MODEL, voice_settings=dict(stability=0.5))
    h = hashlib.sha1(json.dumps([vid, body], sort_keys=True).encode()).hexdigest()[:16]
    return os.path.join(CACHE, f'{role}_{h}.mp3'), say, vid


class Missing(RuntimeError):
    pass


def mp3(text, role):
    path, say, _ = line_file(text, role)
    if not (os.path.exists(path) and os.path.getsize(path) > 0):
        raise Missing(f'ElevenLabs line not made yet ({role}: {say[:60]}). Run eleven_manifest.py and make '
                      f'the listed takes through the ElevenLabs connector, then render again.')
    return path
