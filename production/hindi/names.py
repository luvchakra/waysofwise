"""One shared list of Hindi names and words for every series kit (the founder, 2026-12-15: "the characters should
pronounce the Hindi names properly, like they are actually pronounced in Hindi conversations").

The words live in lexicon.json next to this file. Each kit's hindi.py calls install(globals()) at its end, so a
word added here reaches every series (English, Science, Computers, Numbers and any kit copied from them).

How each kind of voice gets the word right:
- Kokoro voices: the Devanagari ("hi") goes through espeak-ng's Hindi rules, so vowel length, dental t/d,
  retroflex ṭ/ḍ, aspiration and the dropped final "a" come out as in Hindi. American and British Kokoro voices
  (no accent='in') can't say retroflex ṭ/ḍ and turn them into "j" ("Dabba" came out "Jubba"), so for them those
  sounds become plain t/d, the way an English speaker who knows the word says it.
- Microsoft (edge) voices can't take sounds and skip Devanagari, so they get an English respelling ("edge").
  Indian English voices (en-IN-...) already read Indian names right and keep the spelling as written, unless an
  entry says otherwise. American and British voices get the respelling for their voice, or the default "*".
  Respellings were picked by ear-check (speech recogniser) on each voice: hyphens make some voices read the
  parts as English words ("Bit-too" -> "bit two"), so most are one word.
- Words that are also English ("main", "par", "se", "ka") count as Hindi only next to another Hindi word,
  so "the main road" stays English and "Main kuch nahi" is Hindi.
- "Chacha's", "Nani's": the 's is read in English after the Hindi word.
- Voices that read Devanagari themselves (ElevenLabs, any new engine): devanagari_text() swaps each Hindi word
  for its Devanagari before the line is sent, so the voice says it the Hindi way. Captions keep the Roman spelling.
- Series with their own word list (Vedas bbanim INDIC): plain_words() gives the shared words to add to it.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
LEX = json.load(open(os.path.join(HERE, 'lexicon.json'), encoding='utf-8'))
WORDS_LEX = {k: v for k, v in LEX['words'].items() if not k.startswith('_')}
AMBIG = set(LEX.get('only_next_to_hindi', []))

_RETRO = [('ʈʰ', 'tʰ'), ('ɖʰ', 'dʰ'), ('ʈ', 't'), ('ɖ', 'd'), ('ɽʰ', 'ɾ'), ('ɽ', 'ɾ'), ('ɳ', 'n'), ('ʂ', 'ʃ'), ('ɾ', 'ɹ')]
# The last pair (2026-12-19): the American and British Kokoro voices say the Hindi tapped r as a d ("Rumi" came
# out "Dromi", "roti" "droughty", "Tara" "Tada" in the English ear-check), so for them it becomes an English r.
_WORD = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")


def edge_word(word, voice):
    """Respelling of a lower-case Hindi word for one Microsoft voice, or None to keep it as written."""
    e = (WORDS_LEX.get(word) or {}).get('edge')
    if e is None:
        return None
    if isinstance(e, str):
        e = {'*': e}
    if voice in e:
        return e[voice]
    if voice and voice.startswith('en-IN') and 'en-IN' not in e:
        return None
    return e.get('en-IN') if voice and voice.startswith('en-IN') else e.get('*')


def install(g):
    """Called at the end of a kit's hindi.py with its globals(): adds the shared words and replaces
    has_hindi, phonemes and edge_text with versions that know the voice and the English look-alikes."""
    WORDS, FIXED, EDGE = g['WORDS'], g['FIXED'], g['EDGE']
    for w, e in WORDS_LEX.items():
        if e.get('hi'):
            WORDS[w] = e['hi']
        if e.get('ipa'):
            FIXED[w] = e['ipa']
        elif w in FIXED and w in WORDS_LEX:
            FIXED.pop(w)
        EDGE.pop(w, None)          # the shared respellings win over the kit's old ones
    g['LEX'] = LEX
    kit_edge = g['edge_text']

    def hindi_spans(text):
        """[(start, end, lower-case word, is_hindi)] for the words of a line ("Chacha's" -> "chacha")."""
        out = []
        for m in _WORD.finditer(text):
            w = m.group(0)
            base = w[:-2] if w.lower().endswith("'s") and w[:-2].lower() in WORDS else w
            out.append([m.start(), m.start() + len(base), base.lower(), False])
        for s in out:
            s[3] = s[2] in WORDS and s[2] not in AMBIG
        changed = True
        while changed:
            changed = False
            for i, s in enumerate(out):
                if not s[3] and s[2] in AMBIG and s[2] in WORDS and any(
                        0 <= j < len(out) and out[j][3] for j in (i - 1, i + 1)):
                    s[3] = changed = True
        return out

    def has_hindi(text):
        return any(s[3] for s in hindi_spans(text))

    def phonemes(text, tok, accent=None, voice=None):
        spans = [s for s in hindi_spans(text) if s[3]]
        fold = accent != 'in' and bool(voice) and voice[:1] in 'ab'   # American/British Kokoro voice
        out, pos = [], 0
        for a, b, w, _ in spans:
            if text[pos:a]:
                out.append(('en', text[pos:a]))
            out.append(('hi', w))
            pos = b
        if text[pos:]:
            out.append(('en', text[pos:]))
        res = []
        for kind, t in out:
            if kind == 'hi':
                p = g['_hi'](t, tok)
                if fold:
                    for x, y in _RETRO:
                        p = p.replace(x, y)
                res.append(p)
            elif re.search('[A-Za-z]', t):
                if t.startswith("'s"):              # possessive after a Hindi word: "Chacha's"
                    res[-1] = res[-1] + 'z'
                    t = t[2:]
                lead = ' ' if t[:1].isspace() else ''
                trail = ' ' if t[-1:].isspace() else ''
                if re.search('[A-Za-z]', t):
                    p = tok.phonemize(t, 'en-us')       # English rules only: an English "main" stays English
                    if accent == 'in':
                        p = g['indian'](p)
                    res.append(lead + p.strip() + trail)
                else:
                    res.append(t.replace('-', ' '))
            else:
                res.append(t.replace('-', ' '))
        s = ''.join(res)
        s = re.sub(r'\s+([,.!?…])', r'\1', s)
        return re.sub(r'\s+', ' ', s).strip()

    def edge_text(text, voice=None):
        res, pos = [], 0
        for a, b, w, hindi in hindi_spans(text):
            res.append(text[pos:a])
            orig = text[a:b]
            r = edge_word(w, voice) if hindi else None
            if r is None and hindi and w not in WORDS_LEX:
                r = kit_edge(orig).lower() if kit_edge(orig) != orig else None   # kit-only word: old respelling
            if r:
                orig = r[0].upper() + r[1:] if orig[0].isupper() else r[0].lower() + r[1:]
            res.append(orig)
            pos = b
        res.append(text[pos:])
        return ''.join(res)

    g['has_hindi'], g['phonemes'], g['edge_text'], g['hindi_spans'] = has_hindi, phonemes, edge_text, hindi_spans


def spans(text, words=None):
    """[(start, end, lower-case word, is_hindi)] for a line, with no kit needed. words: extra {roman: devanagari}."""
    known = dict((k, v['hi']) for k, v in WORDS_LEX.items() if v.get('hi'))
    known.update(words or {})
    out = []
    for m in _WORD.finditer(text):
        w = m.group(0)
        base = w[:-2] if w.lower().endswith("'s") and w[:-2].lower() in known else w
        out.append([m.start(), m.start() + len(base), base.lower(), False])
    for s in out:
        s[3] = s[2] in known and s[2] not in AMBIG
    changed = True
    while changed:
        changed = False
        for i, s in enumerate(out):
            if not s[3] and s[2] in AMBIG and s[2] in known and any(
                    0 <= j < len(out) and out[j][3] for j in (i - 1, i + 1)):
                s[3] = changed = True
    return out, known


def devanagari_text(text, words=None, skip=()):
    """The line with every Hindi word in Devanagari, for voices that read Hindi script (ElevenLabs eleven_v3 and
    multilingual models). "Gulab jamun aur tikki!" -> "गुलाब जामुन और टिक्की!". English words stay as they are;
    "Nani's" -> "नानी's". skip: words to leave in Roman letters."""
    sp, known = spans(text, words)
    res, pos = [], 0
    for a, b, w, hindi in sp:
        res.append(text[pos:a])
        res.append(known[w] if hindi and w not in skip else text[a:b])
        pos = b
    res.append(text[pos:])
    return ''.join(res)


def plain_words():
    """{roman word: devanagari} for words that are never English, for series that keep their own word list."""
    return {k: v['hi'] for k, v in WORDS_LEX.items() if v.get('hi') and k not in AMBIG}


def hindi_words_in(text, words=None):
    """The Hindi words of a line that the shared list knows (for review sheets and checks)."""
    return [w for a, b, w, h in spans(text, words)[0] if h]
