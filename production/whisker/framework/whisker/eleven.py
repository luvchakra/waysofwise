"""ElevenLabs voices for Whisker remakes (the founder, 2026-12-22: "the voiceover and the sound is not very good. It has a lot
of noise and feels like people are speaking from very far"). An episode opts in with Episode(..., rules=True,
tts='eleven'); every other episode keeps its Kokoro/edge voices. Same method as the other series (num/eleven.py):
- eleven/voices.json maps role -> voice id.
- Every line is cached as eleven/mp3/<role>_<hash>.mp3 (hash of voice id + exact text + model + stability). A render
  that finds the file spends nothing; one that doesn't STOPS.
- New lines: python3 eleven_manifest.py ep01 -> eleven/takes-ep01.json, one take per role (cheapest, and the acting stays
  consistent); make each take once through the connector, then eleven_cut.py cuts it into the line files.
- Tags: the old [mood] words become Eleven v3 audio tags; any other tag ([chuckles], [voice breaking]) goes as written.
  Hindi words go in Devanagari (captions keep Roman letters).
- WHISKER_LANG=hi: the Hindi dub (whisker/hindub.py). Its lines come from hi/season1.txt, its cast from voices-hi.json.
"""
import hashlib, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, 'eleven')
CACHE = os.path.join(DIR, 'mp3')   # not 'cache': .gitignore drops every cache/ folder
VOICES_JSON = os.path.join(DIR, 'voices.json')
MODEL = 'eleven_v3'
ON = False   # set by the episode being loaded (engine.Episode)
TAGS = {'sure': 'confidently', 'thinking': 'thoughtful', 'small': 'softly', 'whine': 'whining', 'wonder': 'in awe',
        'neutral': None}
_TAG = re.compile(r'\[([a-z][a-z ]*)\]')


def load_voices():
    with open(VOICES_JSON) as f:
        voices = json.load(f)
    if os.environ.get('WHISKER_LANG') == 'hi':   # the Hindi cast; a role not named there keeps its voice
        with open(os.path.join(DIR, 'voices-hi.json')) as f:
            voices.update(json.load(f))
    return voices


def handles(vkey):
    return ON and bool(load_voices().get(vkey))


def hindi_say(text):
    lex = json.load(open(os.path.join(ROOT, '..', '..', 'hindi', 'lexicon.json'), encoding='utf-8'))
    near = set(lex.get('only_next_to_hindi', []))
    words = {k: v['hi'] for k, v in lex['words'].items() if isinstance(v, dict) and v.get('hi') and k not in near}
    return re.sub(r"[A-Za-z']+", lambda m: words.get(m.group(0).lower(), m.group(0)), text)


def eleven_text(text):
    parts = re.split(r'(\[[a-z][a-z ]*\])', text)

    def tag(t):
        name = t[1:-1]
        name = TAGS.get(name, name)
        return f' [{name}] ' if name else ' '
    return ' '.join(''.join(tag(p) if _TAG.fullmatch(p) else hindi_say(p) for p in parts).split())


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
        raise Missing(f'ElevenLabs line not made yet ({role}: {say[:60]}). Run eleven_manifest.py <episode id>, make the '
                      f'takes through the ElevenLabs connector, cut them with eleven_cut.py, then render again.')
    return path
