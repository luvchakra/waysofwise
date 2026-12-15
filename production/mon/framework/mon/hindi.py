"""Everyday Hindi pronunciation for English-speaking voices (Kunal, 2026-12-12: "Hindi words should be
pronounced the way we say them in day-to-day life").

Kokoro reads Hindi words in Roman letters with English rules: "Nahi" became nah-HIGH, "Chacha" chat-cha,
"Arre" are, "Dadi" daddy, "ji" jai. So every Hindi word in a line is looked up here, written in Devanagari,
turned into sounds by espeak-ng's Hindi rules, and spliced into the English sounds of the rest of the line.
Kokoro then speaks the whole line from those sounds.

Edge voices (Tara) can't take sounds, so for them a Hindi word is respelled the way an English reader says it right.

To add a word: put its Roman spelling (lower case) and its Devanagari in WORDS, and, if an edge character
says it, an English respelling in EDGE.
"""
import re

WORDS = {
    # names
    'kaalu': 'कालू', 'pappu': 'पप्पू', 'chacha': 'चाचा', 'tara': 'तारा', 'dadi': 'दादी', 'ji': 'जी',
    'baba': 'बाबा', 'bhaiya': 'भैया', 'didi': 'दीदी', 'beta': 'बेटा', 'bhai': 'भाई', 'gully': 'गली',
    # everyday words and exclamations
    'nahi': 'नहीं', 'kaali': 'काली', 'billi': 'बिल्ली', 'arre': 'अरे', 'arey': 'अरे', 'are': None,
    'baap': 'बाप', 're': 'रे', 'haaye': 'हाय', 'hai': 'है', 'hain': 'हैं', 'haan': 'हाँ', 'achha': 'अच्छा',
    'accha': 'अच्छा', 'uff': 'उफ़्फ़', 'wah': 'वाह', 'oho': 'ओहो', 'chalo': 'चलो', 'bas': 'बस',
    'bhagwan': 'भगवान', 'hey': None, 'yaar': 'यार', 'kya': 'क्या', 'bilkul': 'बिल्कुल', 'theek': 'ठीक',
    'nimbu': 'निंबू', 'mirchi': 'मिर्ची', 'nazar': 'नज़र', 'shubh': 'शुभ', 'ashubh': 'अशुभ',
    'jaldi': 'जल्दी', 'shaadi': 'शादी', 'ram': 'राम', 'jeete': 'जीते', 'raho': 'रहो', 'tadka': 'तड़का',
    'laddoo': 'लड्डू', 'laddoos': 'लड्डू', 'baitho': 'बैठो', 'sab': 'सब', 'dekho': 'देखो', 'chalo': 'चलो', 'haaye': 'हाय', 'ullu': 'उल्लू', 'kauwa': 'कौवा', 'grahan': 'ग्रहण', 'puja': 'पूजा',
}
WORDS = {k: v for k, v in WORDS.items() if v}

# Microsoft's English voices: Roman respellings that come out right
EDGE = {'chacha': 'Chah-chah', 'shaadi': 'Shah-dee', 'haaye': 'Hai', 'jeete': 'Jee-tay', 'raho': 'ruh-ho', 'kaalu': 'Kah-loo', 'dadi': 'Dah-dee', 'nahi': 'Nuh-heen', 'arre': 'Uh-ray', 'ji': 'jee',
        'pappu': 'Puppoo', 'achha': 'Uchha', 'haan': 'Haan'}

# espeak's Hindi sounds -> sounds every Kokoro voice knows (Indian English says ch/j for च/ज)
_MAP = [('cʰ', 'tʃʰ'), ('c', 'tʃ'), ('ɟʰ', 'dʒʰ'), ('ɟ', 'dʒ'), ('aː', 'ɑː')]
_cache = {}
# hand-tuned sounds that beat the automatic ones (Kunal, 2026-12-12: "Chacha" still not everyday Hindi):
# both syllables long and full, stress on the first, the second keeps a light stress so it isn't swallowed.
# Added from season 1 episodes 3-10 (2026-12-12)
WORDS.update({
    'aa': 'आ',
    'achaar': 'अचार',
    'aryabhata': 'आर्यभट',
    'babaji': 'बाबाजी',
    'babas': 'बाबा',
    'bandh': 'बंद',
    'bechara': 'बेचारा',
    'bua': 'बुआ',
    'chai': 'चाय',
    'chamatkar': 'चमत्कार',
    'chamatkari': 'चमत्कारी',
    'chhalni': 'छलनी',
    'chuna': 'चूना',
    'dahi': 'दही',
    'diwali': 'दिवाली',
    'ek': 'एक',
    'gulak': 'गुल्लक',
    'haldi': 'हल्दी',
    'hazaar': 'हज़ार',
    'ho': 'हो',
    'jaao': 'जाओ',
    'jai': 'जय',
    'kamar': 'कमर',
    'karo': 'करो',
    'ketu': 'केतु',
    'khana': 'खाना',
    'lakshmi': 'लक्ष्मी',
    'lallan': 'लल्लन',
    'maa': 'माँ',
    'mela': 'मेला',
    'meri': 'मेरी',
    'mithai': 'मिठाई',
    'paan': 'पान',
    'paisa': 'पैसा',
    'pakka': 'पक्का',
    'raha': 'रहा',
    'rahu': 'राहु',
    'ruko': 'रुको',
    'samosa': 'समोसा',
    'samosas': 'समोसे',
    'shanti': 'शांति',
    'shikanji': 'शिकंजी',
    'suno': 'सुनो',
    'tulsi': 'तुलसी',
    'ustad': 'उस्ताद',
    'vahana': 'वाहन',
    'vastu': 'वास्तु',
})

FIXED = {'chacha': 'tʃˈɑːtʃˌɑː'}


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


# The Ways of Science (2026-12-14): names and words of Gulmohar Society
WORDS.update({
    'mili': 'मिली', 'gappu': 'गप्पू', 'chipku': 'चिपकू', 'dabba': 'डब्बा', 'aai': 'आई', 'joshi': 'जोशी',
    'chhipkali': 'छिपकली', 'chee': 'छी', 'chhee': 'छी', 'kyun': 'क्यों', 'chana': 'चना', 'moong': 'मूंग',
    'chappals': 'चप्पल', 'gulmohar': 'गुलमोहर',
})
EDGE.update({
    'didi': 'Dee-dee', 'dabba': 'Dub-bah', 'chhipkali': 'chhip-kuh-lee', 'chee': 'Chhee', 'chhee': 'Chhee',
    'aai': 'Aa-ee', 'chappals': 'chup-puls', 'diwali': 'Dee-vah-lee', 'chipku': 'Chip-koo', 'kyun': 'Kyoon',
    'chana': 'chuh-nah', 'gappu': 'Gup-poo', 'mili': 'Mee-lee', 'laddoo': 'lud-doo', 'gulmohar': 'Gul-mo-hur',
})


# The Ways of Numbers (2026-12-15): names and words of Ek Number Kirana Store
WORDS.update({
    'shunya': 'शून्य', 'shunyas': 'शून्य', 'noor': 'नूर', 'babloo': 'बबलू', 'gilli': 'गिल्ली', 'khata': 'खाता',
    'kirana': 'किराना', 'main': 'मैं', 'kuch': 'कुछ', 'mere': 'मेरे', 'bina': 'बिना', 'shuru': 'शुरू', 'se': 'से',
    'par': 'पर', 'mujhe': 'मुझे', 'chahiye': 'चाहिए', 'aaj': 'आज', 'ka': 'का', 'sawaal': 'सवाल', 'sifr': 'सिफ़्र',
    'moongphali': 'मूंगफली', 'desi': 'देसी', 'brahmagupta': 'ब्रह्मगुप्त',
})
EDGE.update({
    'shunya': 'Shoon-yuh', 'shunyas': 'Shoon-yuhs', 'noor': 'Noor', 'babloo': 'Bub-loo', 'gilli': 'Gil-lee',
    'khata': 'khaa-taa', 'mujhe': 'Moo-jhay', 'chahiye': 'chaa-hee-yay', 'wah': 'Waah', 'sifr': 'sifr',
    'moongphali': 'moong-phuh-lee', 'kirana': 'ki-raa-naa',
})


# The Ways of Money (2026-12-15): names and words of Kamal Vihar
WORDS.update({
    'chavanni': 'चवन्नी', 'ira': 'इरा', 'monty': 'मोंटी', 'dheeru': 'धीरू', 'mumma': 'मम्मा', 'nani': 'नानी',
    'gullak': 'गुल्लक', 'kulfi': 'कुल्फ़ी', 'gopal': 'गोपाल', 'haat': 'हाट', 'abhi': 'अभी', 'mujhe': 'मुझे',
    'chahiye': 'चाहिए', 'ab': 'अब', 'main': 'मैं', 'chalti': 'चलती', 'par': 'पर', 'jaanti': 'जानती', 'hoon': 'हूँ',
    'sikka': 'सिक्का', 'uchhalo': 'उछालो', 'sabziwala': 'सब्ज़ीवाला', 'paise': 'पैसे', 'paheli': 'पहेली',
})
EDGE.update({
    'chavanni': 'Chuh-vun-nee', 'ira': 'Ee-raa', 'monty': 'Mon-tee', 'dheeru': 'Dhee-roo', 'mumma': 'Mum-maa',
    'nani': 'Naa-nee', 'gullak': 'gul-luck', 'kulfi': 'kul-fee', 'gopal': 'Go-paal', 'haat': 'haat', 'abhi': 'Uh-bhee',
    'mujhe': 'Moo-jhay', 'chahiye': 'chaa-hee-yay', 'bhaiya': 'Bhai-yaa', 'beta': 'bay-taa', 'wah': 'Waah',
})
