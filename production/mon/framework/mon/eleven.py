"""ElevenLabs voices for The Ways of Money, copied from The Ways of Numbers (the founder, 2026-12-19: "for new episodes always use eleven labs").

An episode made with Episode(..., tts='eleven') (every episode from mon02 on) is voiced by ElevenLabs; mon01 keeps its
approved edge voices. Same method as The Ways of Science (production/sci/framework/eleven/README.md):
- eleven/voices.json maps role -> voice id.
- Every line is cached as eleven/mp3/<role>_<hash>.mp3 (hash of voice id + exact text + model eleven_v3 + stability
  0.5). A render that finds the file spends nothing; one that doesn't STOPS (no surprise full-price credits).
- New lines: python3 eleven_manifest.py mon06 -> eleven/lines-mon06.json (voice_id, exact text, file to save as).
  Make them through the ElevenLabs connector: model eleven_v3, stability 0.5, one take, never retry.
- The [mood] tags become Eleven v3 audio tags; Hindi words go in Devanagari (captions keep Roman letters).
"""
import os, re, json, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, 'eleven')
CACHE = os.path.join(DIR, 'mp3')   # not 'cache': .gitignore drops every cache/ folder
VOICES_JSON = os.path.join(DIR, 'voices.json')
MODEL = 'eleven_v3'
ON = False   # set by Episode.build for an episode with tts='eleven'

TAGS = {
    'excited': 'excited', 'joy': 'happy', 'kind': 'warmly', 'sure': 'confidently', 'question': 'curious',
    'curious': 'curious', 'thinking': 'thoughtful', 'smug': 'smugly', 'sarcastic': 'sarcastic',
    'surprised': 'surprised', 'shock': 'shocked', 'worried': 'worried', 'disgusted': 'disgusted',
    'upset': 'upset', 'angry': 'annoyed', 'tense': 'mysterious', 'whine': 'whining', 'small': 'quietly', 'sad': 'sad',
    'wonder': 'in awe', 'scared': 'nervous', 'disappointed': 'disappointed', 'proud': 'proudly', 'happy': 'happy',
}
_TAG = re.compile(r'\[(\w+)\]')
NOT_HINDI = {'india'}


def load_voices():
    with open(VOICES_JSON) as f:
        return {k: v for k, v in json.load(f).items() if not k.startswith('_')}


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
    text = hindi_say(text)

    def sub(m):
        t = TAGS.get(m.group(1))
        return f' [{t}] ' if t else ' '
    return ' '.join(_TAG.sub(sub, text).split())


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
        raise Missing(f'ElevenLabs line not made yet ({role}: {say[:60]}). Run eleven_manifest.py <episode id> and make '
                      f'the listed lines through the ElevenLabs connector, then render again.')
    return path
