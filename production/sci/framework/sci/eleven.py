"""ElevenLabs voices for The Ways of Science: a TRIAL (the founder, 2026-12-19: "try elevenlabs for voiceover for
episode 2, just as a trial").

Off unless SCI_TTS=eleven is set. Then every line of a character listed in ROLES is spoken by ElevenLabs instead of
Kokoro/edge. The [mood] tags in the story become Eleven v3 audio tags ([excited], [warmly] ...) so the feeling comes
from the voice itself, not from speeding up and pitching the audio.

Needs ELEVENLABS_API_KEY. Voices: production/sci/framework/eleven/voices.json maps role -> voice_id. Roles with no id
are designed once from DESCRIBE (Voice Design), saved to the account, and written back to voices.json, so a re-run
reuses the same voices. Raw MP3s are cached in eleven/mp3/<role>_<hash>.mp3 (committed by the workflow) so a re-render
spends no credits.
"""
import os, re, json, hashlib, base64, time, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, 'eleven')
CACHE = os.path.join(DIR, 'mp3')   # not 'cache': .gitignore drops every cache/ folder
VOICES_JSON = os.path.join(DIR, 'voices.json')
API = 'https://api.elevenlabs.io'
MODEL = os.environ.get('ELEVEN_MODEL', 'eleven_v3')

# Who the characters are (same casting notes as voices.py), written for Voice Design.
DESCRIBE = {
    'mili': ('Mili', 'A bright, curious 10 year old Indian girl from Mumbai speaking English with a light, natural '
                     'Indian accent. Quick, clear and confident, like a girl who loves asking why. Clean studio recording.',
             "Question number two! Why can't we eat only our favourite food? Let's find out, and write it in the Why Diary!"),
    'gappu': ('Gappu', 'A cheeky, excitable 6 year old Indian boy speaking English with a light Indian accent. Small, '
                       'high, playful voice, a little slower than his big sister. Clean studio recording.',
              "Aai! Today I want laddoo for breakfast, laddoo for lunch, and laddoo for dinner! Can the peanut be my snack?"),
    'aai': ('Aai', 'A warm, kind but firm Indian mother in her late thirties speaking Indian English. Calm, loving, '
                   'a little amused. Clean studio recording.',
            "And what will your body do with all those laddoos, Gappu? After lunch. One. And wash your hands first."),
    'chipku': ('Chipku', 'A dramatic, funny old gecko who talks like a filmi Indian uncle, speaking English with an '
                         'Indian accent. Middle aged male, expressive, theatrical, warm, slightly nasal and small.',
               "Arre! Somebody said food? I'm a gecko, beta. I eat only mosquitoes. Don't copy my menu. Stay curious, always!"),
    'dabba': ('Dabba', 'A small, polite, friendly cardboard robot. Light, even, slightly mechanical male voice with '
                       'precise diction and cheerful beeps in his manner, like a cute cartoon robot.',
              "Ding. Fact loaded. Food carries nutrients. Different foods carry different ones. Scanning Gappu's plate."),
}
# ElevenLabs Voice Design refuses to make child voices (2026-12-19), so by default the trial voices only the grown-ups
# and Dabba; Mili and Gappu keep their current voices unless the account has voices named after them (see ensure_voices)
# or ELEVEN_ROLES lists them.
ROLES = tuple(r for r in os.environ.get('ELEVEN_ROLES', 'aai,chipku,dabba').split(',') if r in DESCRIBE)

# Our mood tags -> Eleven v3 audio tags. Tags not listed are dropped (neutral delivery).
TAGS = {
    'excited': 'excited', 'joy': 'happy', 'kind': 'warmly', 'sure': 'confidently', 'question': 'curious',
    'curious': 'curious', 'thinking': 'thoughtful', 'smug': 'smugly', 'sarcastic': 'sarcastic',
    'surprised': 'surprised', 'shock': 'shocked', 'worried': 'worried', 'disgusted': 'disgusted',
    'upset': 'upset', 'angry': 'annoyed', 'whine': 'whining', 'small': 'quietly', 'sad': 'sad',
    'wonder': 'in awe', 'scared': 'nervous', 'disappointed': 'disappointed', 'proud': 'proudly',
}
_TAG = re.compile(r'\[(\w+)\]')

SETTINGS = dict(stability=0.5, similarity_boost=0.8, use_speaker_boost=True)


def on():
    return os.environ.get('SCI_TTS') == 'eleven'


def handles(vkey):
    return on() and (vkey in ROLES or bool(load_voices().get(vkey)))


# Hindi words are sent to ElevenLabs in Devanagari (the founder, 2026-12-19: Hindi words were not pronounced properly;
# "identify all the Hindi words and correct the pronunciation every place"). The word list is the shared one:
# production/hindi/lexicon.json + sci/hindi.py WORDS. Captions keep the Roman spelling; only lines with Hindi words
# change, so only those are made again. Words in lexicon only_next_to_hindi (main, par, se...) count only beside
# another Hindi word; NOT_HINDI are English words that happen to be in the list.
NOT_HINDI = {'india'}
HINDI_VERSION = 1


def _hindi_words():
    from . import hindi
    try:
        lex = json.load(open(os.path.join(ROOT, '..', '..', 'hindi', 'lexicon.json')))
        near = set(lex.get('only_next_to_hindi', []))
    except Exception:
        near = set()
    return hindi.WORDS, near


def hindi_say(text):
    words, near = _hindi_words()
    toks = re.split(r"([A-Za-z']+)", text)
    low = [t.lower() for t in toks]
    is_w = [i % 2 == 1 for i in range(len(toks))]
    def hind(i):
        w = low[i]
        return w in words and w not in NOT_HINDI and w not in near
    out = []
    for i, t in enumerate(toks):
        w = low[i]
        if is_w[i] and w in words and w not in NOT_HINDI:
            if w not in near or (i >= 2 and hind(i - 2)) or (i + 2 < len(toks) and hind(i + 2)):
                out.append(words[w]); continue
        out.append(t)
    return ''.join(out)


def eleven_text(text):
    text = hindi_say(text)

    def sub(m):
        t = TAGS.get(m.group(1))
        return f' [{t}] ' if t else ' '
    out = ' '.join(_TAG.sub(sub, text).split())
    if MODEL != 'eleven_v3':   # older models would read the tags out loud
        out = ' '.join(re.sub(r'\[[^\]]*\]', ' ', out).split())
    return out


def _key():
    k = os.environ.get('ELEVENLABS_API_KEY', '').strip()
    if not k:
        raise RuntimeError('ELEVENLABS_API_KEY is not set')
    return k


def _call(method, path, body=None, accept='application/json', tries=4):
    data = json.dumps(body).encode() if body is not None else None
    for n in range(tries):
        req = urllib.request.Request(API + path, data=data, method=method,
                                     headers={'xi-api-key': _key(), 'Content-Type': 'application/json', 'Accept': accept})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                raw = r.read()
                return json.loads(raw) if accept == 'application/json' else raw
        except urllib.error.HTTPError as e:
            msg = e.read().decode('utf-8', 'replace')[:600]
            if e.code in (429, 500, 502, 503) and n < tries - 1:
                time.sleep(5 * (n + 1)); continue
            raise RuntimeError(f'ElevenLabs {method} {path} -> HTTP {e.code}: {msg}')
        except urllib.error.URLError:
            if n < tries - 1:
                time.sleep(5 * (n + 1)); continue
            raise


def load_voices():
    if os.path.exists(VOICES_JSON):
        with open(VOICES_JSON) as f:
            return json.load(f)
    return {}


def design(role, audition_dir=None):
    """Design a voice for one role, save it to the account and return its voice_id. All previews are kept in
    audition_dir/<role>-<n>.mp3 so the other options can be heard."""
    name, desc, sample = DESCRIBE[role]
    res = None
    for path, body in (('/v1/text-to-voice/design', dict(voice_description=desc, text=sample, model_id='eleven_ttv_v3')),
                       ('/v1/text-to-voice/design', dict(voice_description=desc, text=sample)),
                       ('/v1/text-to-voice/create-previews', dict(voice_description=desc, text=sample))):
        try:
            res = _call('POST', path, body); break
        except RuntimeError as e:
            print('  design try failed:', e)
    if not res or not res.get('previews'):
        raise RuntimeError(f'Voice Design gave no previews for {role}')
    prev = res['previews']
    if audition_dir:
        os.makedirs(audition_dir, exist_ok=True)
        for n, p in enumerate(prev, 1):
            if p.get('audio_base_64'):
                with open(os.path.join(audition_dir, f'{role}-{n}.mp3'), 'wb') as f:
                    f.write(base64.b64decode(p['audio_base_64']))
    saved = _call('POST', '/v1/text-to-voice', dict(voice_name=f'WoW Science {name}', voice_description=desc,
                                                     generated_voice_id=prev[0]['generated_voice_id']))
    return saved['voice_id']


def _save(v):
    os.makedirs(DIR, exist_ok=True)
    with open(VOICES_JSON, 'w') as f:
        json.dump(v, f, indent=2, sort_keys=True)
        f.write('\n')


def ensure_voices(audition_dir=None):
    v = load_voices()
    changed = False
    # Voices already in the account named after the character ("Mili", "WoW Science Mili") are used as they are,
    # so voices made on the ElevenLabs website (free plan: the API can't design voices) work too.
    try:
        mine = _call('GET', '/v1/voices').get('voices', [])
    except RuntimeError as e:
        print('  could not list voices:', e); mine = []
    print('Voices in the account:', ', '.join(f"{x.get('name')} ({x.get('category')})" for x in mine))
    for role in DESCRIBE:
        if v.get(role):
            continue
        name = DESCRIBE[role][0].lower()
        hit = [x for x in mine if x.get('name', '').strip().lower() in (name, f'wow science {name}')]
        if hit:
            v[role] = hit[0]['voice_id']; changed = True
            print(f'  {role}: using account voice "{hit[0]["name"]}"')
    for role in ROLES:
        if not v.get(role):
            print(f'Designing a voice for {role} ...')
            v[role] = design(role, audition_dir)
            changed = True
            print(f'  {role}: {v[role]}')
            _save(v)   # keep each new voice even if a later one fails
    if changed:
        os.makedirs(DIR, exist_ok=True)
        with open(VOICES_JSON, 'w') as f:
            json.dump(v, f, indent=2, sort_keys=True)
            f.write('\n')
    return v


def mp3(text, role):
    """Raw ElevenLabs MP3 for one line (cached). Returns the file path."""
    vid = load_voices().get(role)
    if not vid:
        raise RuntimeError(f'No ElevenLabs voice for {role}: run eleven_voices.py first')
    say = eleven_text(text)
    body = dict(text=say, model_id=MODEL, voice_settings=SETTINGS)
    if MODEL == 'eleven_v3':
        body['voice_settings'] = dict(stability=0.5)   # v3: 0 creative, 0.5 natural, 1 robust
    h = hashlib.sha1(json.dumps([vid, body], sort_keys=True).encode()).hexdigest()[:16]
    path = os.path.join(CACHE, f'{role}_{h}.mp3')
    if not (os.path.exists(path) and os.path.getsize(path) > 0):
        if not os.environ.get('ELEVENLABS_API_KEY'):   # no surprise credits: new lines are made through the connector
            raise RuntimeError(f'ElevenLabs line not made yet ({role}: {say[:60]}). Run eleven_manifest.py <episode id> and '
                               f'make the listed lines through the ElevenLabs connector (half price), then render again.')
        os.makedirs(CACHE, exist_ok=True)
        audio = _call('POST', f'/v1/text-to-speech/{vid}?output_format=mp3_44100_128', body, accept='audio/mpeg')
        with open(path, 'wb') as f:
            f.write(audio)
        print(f'  eleven {role}: {say[:70]}')
    return path
