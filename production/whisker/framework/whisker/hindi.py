"""Hindi names and words for Whisker's voices (the founder, 2026-12-19: every Hindi word in every new episode said the way
it is said in Hindi). Until now Whisker read names like Mithu, Megh, Kesar, Sheru and Amma with English rules.

The words come from the shared list, production/hindi/lexicon.json (one list for every series). For Kokoro voices a
Hindi word is written in Devanagari, turned into sounds by espeak-ng's Hindi rules and spliced into the English
sounds of the line; Microsoft (edge) voices get the lexicon's English respelling.

Lines with no Hindi word are voiced exactly as before (same cache key), so old episodes don't change.
"""
import re

WORDS = {}
EDGE = {}

# espeak's Hindi sounds -> sounds every Kokoro voice knows (Indian English says ch/j for च/ज)
_MAP = [('cʰ', 'tʃʰ'), ('c', 'tʃ'), ('ɟʰ', 'dʒʰ'), ('ɟ', 'dʒ'), ('aː', 'ɑː')]
_cache = {}
FIXED = {}   # hand-made Kokoro sounds go in lexicon.json as "ipa"


def _hi(word, tok):
    if word in FIXED:
        return FIXED[word]
    if word not in _cache:
        p = tok.phonemize(WORDS[word], 'hi').strip()
        for a, b in _MAP:
            p = p.replace(a, b)
        _cache[word] = p
    return _cache[word]


_TOK = re.compile(r"[A-Za-z']+|[^A-Za-z']+")


def has_hindi(text):
    return any(w.lower() in WORDS for w in re.findall(r"[A-Za-z']+", text))


# Everyday Indian English: retroflex t/d, dental th, soft v/w (ʋ), tapped r with no American r-colouring,
# pure long vowels for "oh"/"ay", æ as in "bed". Applied to the English parts of lines for accent='in' voices.
_IN = [('ɚ', 'əɾ'), ('ɝ', 'ɜɾ'), ('ɹ', 'ɾ'), ('oʊ', 'oː'), ('əʊ', 'oː'), ('eɪ', 'eː'), ('æ', 'ɛ'), ('ɐ', 'ʌ'),
       ('ᵻ', 'ɪ'), ('w', 'ʋ'), ('v', 'ʋ')]


def indian(p):
    p = re.sub(r'(?<=[aeiouɑɔəɛɪʊʌː])ɾ(?=[aeiouɑɔəɛɪʊʌ])', 'ʈ', p)    # American flap ("better") -> clear t
    p = re.sub(r't(?!ʃ)', 'ʈ', p)
    p = re.sub(r'd(?!ʒ)', 'ɖ', p)
    p = p.replace('θ', 'tʰ').replace('ð', 'd')
    for a, b in _IN:
        p = p.replace(a, b)
    return re.sub('ɾ+', 'ɾ', p)


def phonemes(text, tok, accent=None):
    """English text with Hindi words -> Kokoro phonemes. English runs keep English rules (and their
    punctuation, which carries the intonation); Hindi words get Hindi sounds."""
    out, run = [], ''

    def flush():
        nonlocal run
        if re.search('[A-Za-z]', run):
            p = tok.phonemize(run, 'en-us')
            if accent == 'in':
                p = indian(p)
            lead = run[:len(run) - len(run.lstrip())]
            out.append((' ' if lead else '') + p.strip())
            if run != run.rstrip():
                out.append(' ')
        elif run:
            out.append(run.replace('-', ' '))
        run = ''

    for t in _TOK.findall(text):
        if t.lower() in WORDS:
            flush()
            out.append(_hi(t.lower(), tok))
        else:
            run += t
    flush()
    s = ''.join(out)
    s = re.sub(r'\s+([,.!?…])', r'\1', s)
    return re.sub(r'\s+', ' ', s).strip()


def edge_text(text):
    def sub(m):
        w = m.group(0)
        r = EDGE.get(w.lower())
        if not r:
            return w
        return r[0].upper() + r[1:] if w[0].isupper() else r.lower()
    return re.sub(r"[A-Za-z']+", sub, text)


# The shared list of Hindi names and words for every series (production/hindi/lexicon.json; Superstitions joined
# it 2026-12-19, the founder: every Hindi word in every new episode said right). It adds its words to the lists above,
# wins where both have a word, and makes has_hindi, phonemes and edge_text know which voice speaks.
# Add new words there, not here.
def _load_shared():
    import importlib.util, os
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'hindi', 'names.py')
    spec = importlib.util.spec_from_file_location('hindi_names', p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.install(globals())


_load_shared()
