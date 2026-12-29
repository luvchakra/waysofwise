"""Dialogue voices with Kokoro (kokoro-onnx, offline, free), shaped with ffmpeg. Same approach as the Whisker reels.
Setup: run setup.sh (pip install kokoro-onnx soundfile; download kokoro-v1.0.onnx + voices-v1.0.bin into models/).
Each line is generated once and cached in cache/voice/."""
import hashlib, json, os, re, subprocess, functools
import numpy as np
from . import audio as A

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "cache", "voice")
MODELS = os.environ.get("BB_MODELS", os.path.join(ROOT, "models"))
SPEED = 0.9   # calmer delivery for children

# Indian English accent (the founder, 2026-12-11): Kokoro has no Indian-English voice, so for these speakers the English text is
# phonemised as British English and then reshaped the way Indian English sounds (retroflex t/d, dental th, v/w -> v,
# tapped r, pure e:/o: vowels), and spoken by Kokoro's Hindi voices, which know these sounds.
INDIAN = {"baba", "ma", "mrssen", "clerk"}
_IN_RULES = [
    ("əʊ", "oː"), ("eɪ", "eː"), ("eə", "eː"), ("ɛə", "eː"), ("ɜː", "əɾ"), ("ɒ", "ɔ"), ("æ", "ɛ"), ("ɐ", "ə"),
    ("θ", "tʰ"), ("ð", "d"), ("w", "ʋ"), ("v", "ʋ"), ("ɹ", "ɾ"), ("ɾ", "ɾ"),
]
def indian_phonemes(ph):
    ph = re.sub(r"t(?![ʃ])", "ʈ", ph)           # English t/d sound retroflex in Indian English (not in ch/j)
    ph = re.sub(r"d(?![ʒ])", "ɖ", ph)
    for a, b in _IN_RULES: ph = ph.replace(a, b)  # then th -> dental t/d, which stay plain
    return ph

# ---------------- Voice casting (the founder, 2026-12-12: ported from the Whisker voice upgrade) ----------------
# Every character has a distinct voice that fits their gender and age. Two free engines, as in Whisker:
#   edge  = Microsoft neural voices via edge-tts (needs speech.platform.bing.com). Real recorded voices: real children
#           (Ana, Maisie) and real Indian-English adults (Prabhat, Neerja), so no pitch-shifting of adult voices into kids.
#           Indian words are spoken natively by the en-IN voices (Latin spelling; these voices skip Devanagari).
#   kokoro = offline Kokoro; Indian words go through INDIC (Hindi G2P) as before. Pitch moves by speed + resample
#           (asetrate, no phase vocoder / atempo), so the voice stays clean.
# Edge fields: voice, hz (pitch offset), rate (%), eq, gain_db. Kokoro fields: voice, speed, pitch, eq, gain_db, indian.
VOICES = {
    # Baby (~10, girl): real child voice, like Whisker's Tiger
    "baby": dict(engine="edge", voice="en-US-AnaNeural", hz=4, rate=0,
                 eq="highpass=f=110,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000", gain_db=0.5),
    # Baba (~40, Bengali father): natural Indian-English man, a little slower and deeper, warm low end
    "baba": dict(engine="edge", voice="en-IN-PrabhatNeural", hz=-8, rate=-6,
                 eq="highpass=f=60,equalizer=f=150:t=q:w=1:g=3,equalizer=f=3200:t=q:w=1.2:g=2", gain_db=1.0),
    # Ma (~38): natural Indian-English woman, the expressive (warmer, livelier) model
    "ma": dict(engine="edge", voice="en-IN-NeerjaExpressiveNeural", hz=-2, rate=-6,
               eq="highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=1.5", gain_db=0.5),
    # Other children: real child voices, each with its own pitch and pace so they stay distinct
    "rohan": dict(engine="edge", voice="en-US-AnaNeural", hz=-40, rate=4,
                  eq="highpass=f=100,equalizer=f=250:t=q:w=1:g=1.5,lowpass=f=11000", gain_db=1.5),   # classmate boy
    "rhea": dict(engine="edge", voice="en-GB-MaisieNeural", hz=10, rate=4,
                 eq="highpass=f=120,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000", gain_db=0),   # best friend
    "tublu": dict(engine="edge", voice="en-GB-MaisieNeural", hz=-35, rate=-4,
                  eq="highpass=f=100,equalizer=f=250:t=q:w=1:g=1.5,lowpass=f=11000", gain_db=1.0),   # boy, 12
    "mishti": dict(engine="edge", voice="en-US-AnaNeural", hz=18, rate=2,
                   eq="highpass=f=120,lowpass=f=11000", gain_db=0),                                    # girl, 11
    "bonny": dict(engine="edge", voice="en-GB-MaisieNeural", hz=24, rate=8,
                  eq="highpass=f=130,lowpass=f=11500", gain_db=0),                                     # little one, 9
    # Older adults
    "mrssen": dict(engine="edge", voice="en-IN-NeerjaNeural", hz=-22, rate=-12,
                   eq="highpass=f=90", gain_db=0),                                                     # librarian ~65
    "clerk": dict(engine="edge", voice="en-IN-PrabhatNeural", hz=10, rate=4,
                  eq="highpass=f=90,equalizer=f=2500:t=q:w=1:g=2", gain_db=0),                        # post office clerk
    # Narrator: storyteller (same as Whisker), Kokoro
    "narr": dict(voice="bm_fable", speed=0.92, pitch=1.0, eq="highpass=f=70,equalizer=f=3000:t=q:w=1.2:g=2", gain_db=-1.0),
}
# Adults on Kokoro, as in Whisker (the founder, 2026-12-12): each with its own speed, pitch and EQ, dry and levelled.
# Baba = Whisker's own voice settings (bm_lewis, speed 0.84, pitch 0.93 by resampling, bass + 3.2 kHz, +3 dB).
KOKORO_ADULTS = {
    "baba": dict(voice="bm_lewis", speed=0.84, pitch=0.93,
                 eq="highpass=f=55,equalizer=f=140:t=q:w=1:g=4,equalizer=f=3200:t=q:w=1.2:g=3,"
                    "acompressor=threshold=0.1:ratio=3:attack=10:release=200", gain_db=3),
    "ma": dict(voice="hf_alpha", speed=0.95, pitch=1.0, eq="highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=1.5", gain_db=0.5),
    "mrssen": dict(voice="hf_beta", speed=0.88, pitch=0.95, eq="highpass=f=90", gain_db=0),
    "clerk": dict(voice="hm_psi", speed=1.0, pitch=1.0, eq="highpass=f=80,equalizer=f=2500:t=q:w=1:g=2", gain_db=0),
}
# Option B (BB_ADULTS=edge): real Indian-English neural voices for the adults (en-IN Prabhat / Neerja), as cast above.
ADULTS = os.environ.get("BB_ADULTS", "kokoro")
if ADULTS == "kokoro": VOICES.update(KOKORO_ADULTS)
INDIAN = {k for k in KOKORO_ADULTS if ADULTS == "kokoro"}   # Kokoro adults get the Indian-English phoneme reshaping

# ---------------- The founder's picks (admin page "Voice casting", 2026-12-12) ----------------
# These are the voices in use. Settings match the samples he heard on the admin page exactly.
_EQK = "highpass=f=110,equalizer=f=3000:t=q:w=1.4:g=1.5,lowpass=f=11000"
_EQB = "highpass=f=100,equalizer=f=250:t=q:w=1:g=1.5,lowpass=f=11000"
_EQM = "highpass=f=60,equalizer=f=150:t=q:w=1:g=3,equalizer=f=3200:t=q:w=1.2:g=2"
_EQF = "highpass=f=90,equalizer=f=3000:t=q:w=1.2:g=1.5"
PICKS = {
    "baba":   KOKORO_ADULTS["baba"],                                                          # 1: Kokoro bm_lewis, Whisker settings + Indian accent
    "ma":     dict(engine="edge", voice="en-IN-NeerjaExpressiveNeural", hz=-2, rate=-6, eq=_EQF, gain_db=0),   # 2
    # the founder, 2026-12-13: a raw blend, no pitch shift, EQ or compressor (he heard noise in the processed one, af_bella x1.24).
    # All live episodes carry it; "raw" keeps the moods' pace, pauses and loudness but never their pitch.
    "baby":   dict(voice={"af_heart": 0.6, "hf_alpha": 0.4}, speed=1.0, pitch=1.0, eq=None, gain_db=0, raw=True),
    "narr":   VOICES["narr"],                                                                  # 1: bm_fable
    "rohan":  dict(voice="am_echo", speed=1.0, pitch=1.2, eq=_EQB, gain_db=0),                 # 3: am_echo pitched up 1.2x
    "rhea":   VOICES["rhea"],                                                                  # 1: Maisie +10 Hz
    "tublu":  VOICES["tublu"],                                                                 # 1: Maisie -35 Hz
    "mishti": VOICES["mishti"],                                                                # 1: Ana +18 Hz
    "bonny":  VOICES["bonny"],                                                                 # 1: Maisie +24 Hz
    "mrssen": KOKORO_ADULTS["mrssen"],                                                         # 1: Kokoro hf_beta + Indian accent
    "clerk":  dict(engine="edge", voice="en-IN-PrabhatNeural", hz=10, rate=4, eq=_EQM, gain_db=0),  # 2: Prabhat, brisk
}
# An "Indian accent blend" (mixing a Kokoro Hindi voice's style into each English voice) was tried on 2026-12-12 and
# REMOVED: it raised the background hiss by up to 17 dB and the founder heard noise/crackle. Indian words are handled only by
# the tested INDIC pronunciations below, on the clean voices.
if os.environ.get("BB_PICKS", "1") == "1":
    VOICES.update(PICKS)
    INDIAN = {k for k, v in PICKS.items() if v.get("engine") != "edge" and k in ("baba", "mrssen")}
# Season 3 + 4 cast (2026-12-12). Each new character gets a voice of the right gender and age, with its own pitch/pace
# so nobody sounds like an existing character. Same clean chain as everyone else (no blend, no denoise).
NEW_CAST = {
    "twins":    dict(engine="edge", voice="en-US-AnaNeural", hz=34, rate=10, eq=_EQK, gain_db=0),                 # Ghosh twins, 6
    "arjun":    dict(voice="am_puck", speed=1.0, pitch=1.10, eq=_EQB, gain_db=0),                               # Rhea's cousin, Class 9
    "maitra":   dict(voice="am_michael", speed=1.02, pitch=1.12, eq=_EQB, gain_db=0),                           # Maitra Mansion boy, Class 8
    "shuktara": dict(engine="edge", voice="en-IN-NeerjaNeural", hz=-26, rate=-10, eq=_EQF, gain_db=0),         # music teacher, ~60
    "banerjee": dict(voice="hf_alpha", speed=0.95, pitch=0.98, eq=_EQF, gain_db=0),                             # class teacher
    "priest":   dict(voice="hm_psi", speed=0.9, pitch=0.92, eq=_EQM, gain_db=0),                                # thread-ceremony priest
    "dutta":    dict(engine="edge", voice="en-IN-PrabhatNeural", hz=-22, rate=-10, eq=_EQM, gain_db=0),        # Mr Dutta, ground floor
}
VOICES.update(NEW_CAST)
INDIAN |= {"banerjee", "priest"}
EDGE_PACE = -6   # %, every edge voice a little slower, like the Kokoro SPEED
CLEAN = 1        # bump to re-render every line
# Applied to every phrase after its EQ (Whisker): even out level so quiet words stay audible, then catch peaks.
LEVEL = "acompressor=threshold=-20dB:ratio=2.5:attack=6:release=140:makeup=2,alimiter=limit=0.9:attack=3:release=60"

# ---------------- Emotion (Whisker's [mood] system, extended) ----------------
# In "tts" (or a beat's "mood" field) write e.g. "[upset]My tablet died! [small]But... okay." Each tag lasts until the next.
# Captions never show tags. Untagged lines get a mood per sentence from auto_moods().
#        kokoro: speed x, pitch x, gain dB, pause after (s)   edge: rate %, pitch Hz
MOODS = {
    # The founder, 2026-12-12 (Ep 1 v3 review): feelings must come through clearly, so moves are bigger than Whisker's.
    "neutral":  ((1.0, 1.0, 0.0, 0.22),  (0, 0)),
    "excited":  ((1.14, 1.08, 2.0, 0.16), (12, 18)),
    "upset":    ((1.14, 1.08, 2.0, 0.14), (12, 18)),
    "angry":    ((1.10, 1.02, 2.5, 0.16), (8, 6)),
    "whine":    ((0.92, 1.08, 0.5, 0.24), (-8, 18)),
    "small":    ((0.86, 0.96, -2.0, 0.32), (-14, -8)),
    "sad":      ((0.82, 0.94, -2.0, 0.40), (-20, -16)),
    "wonder":   ((0.84, 1.04, -1.0, 0.36), (-16, 6)),
    "thinking": ((0.90, 0.99, -0.5, 0.32), (-10, -4)),
    "sure":     ((0.97, 0.99, 0.5, 0.24),  (-4, -4)),
    "wail":     ((0.82, 1.12, 2.5, 0.30), (-14, 28)),   # NOOOO!
    "warm":     ((0.94, 0.99, 0.0, 0.26), (-6, -3)),    # gentle, loving
    "mystery":  ((0.86, 0.95, -1.0, 0.38), (-14, -10)), # the hymn, the cosmos
    "tease":    ((1.06, 1.04, 1.0, 0.20), (6, 10)),     # jokes, "I heard that"
    "whisper":  ((0.88, 0.97, -3.5, 0.30), (-12, -8)),
    "proud":    ((0.98, 1.03, 1.5, 0.22), (-2, 6)),
    "curious":  ((1.02, 1.05, 0.5, 0.22), (4, 12)),     # plain questions
    "surprised": ((1.08, 1.12, 2.5, 0.20), (10, 26)),   # "You know the Rig Veda too?!", "Wait."
    "shocked":  ((1.16, 1.12, 3.0, 0.16), (14, 26)),    # "AAAH!"
    "disappointed": ((0.84, 0.93, -1.5, 0.42), (-18, -16)),  # "My tablet is on four percent", "worst day"
    "laugh":    ((1.08, 1.06, 1.5, 0.18), (8, 14)),     # amused
}
_TAG = re.compile(r"\[(\w+)\]")
def strip_moods(text): return " ".join(_TAG.sub(" ", text).split())

_SAD = re.compile(r"\b(lost|sorry|miss|missed|alone|cry|crying|gone|sad|hurt|hurts|nobody|never again|tired|scared|afraid|worst)\b", re.I)
_UPSET = re.compile(r"\b(took|stole|not fair|mine|stop|hate|why won't|it's not|no!|go away|thief)\b", re.I)
_WONDER = re.compile(r"\b(stars|universe|beautiful|sky|heaven|beginning|mystery|wow)\b", re.I)
def auto_moods(text):
    """Whisker's automatic emotion: one mood per sentence from punctuation and a few words. Hand tags always win."""
    if "[" in text: return text
    out = []
    for sen in re.findall(r"[^.!?]+(?:\.\.\.|[.!?]+)?\s*", text):
        st = sen.strip()
        if not st: continue
        if _SAD.search(st) and not st.endswith("!"): m = "sad"
        elif st.endswith("!") and _UPSET.search(st): m = "upset"
        elif st.endswith(("?!", "!?")): m = "excited"
        elif st.endswith("!"): m = "excited"
        elif st.endswith("?"): m = "curious"
        elif st.endswith("...") or st.startswith("..."): m = "small"
        elif _WONDER.search(st): m = "wonder"
        else: m = "neutral"
        out.append(f"[{m}]{st}")
    return " ".join(out) if out else text

def spoken(b):
    """The text a beat speaks, with its mood: inline tags in tts, else the beat's "mood" for the whole line, else auto."""
    t = b.get("tts", b.get("say", ""))
    if "[" not in t and b.get("mood"): t = f"[{b['mood']}]{t}"
    return t

# pronunciation hints for the voice only (captions keep the original spelling)
SAY = [
    (r"\bNOOOO!?", "Nooooo!"), (r"\bAAAH!?", "Aaaah!"), (r"\bLOT\b", "lot"), (r"\bWHO\b", "who"), (r"9:14 at night", "nine fourteen at night"), (r"10:02 p\.m\.", "ten oh two P M"), (r"\b[Pp]huchka\b", "foochka"), (r"\b[Pp]ani puri\b", "paani poori"), (r"\b[Gg]olgappa\b", "gol guppa"), (r"\bUNESCO\b", "you-ness-co"), (r"\bGWAAK\b", "gwaak"), (r"o'er", "over"), (r"\bThakurda\b", "Grandpa"), (r"\bngl\b", "not gonna lie"), (r"&", "and"),
]

# Slang the phonemiser gets wrong (the founder, 2026-12-11: "bruh" came out as "brew"). Exact phonemes, US English base;
# Indian speakers get indian_phonemes() applied on top. Add new slang here.
WORD_PH = {
    "bruh": "bɹˈʌ", "bruhh": "bɹˈʌ", "aura": "ˈɔːɹə", "rizz": "ɹˈɪz", "sigma": "sˈɪɡmə", "skibidi": "skˈɪbɪdi",
    "gyatt": "ɡjˈat", "ick": "ˈɪk", "mid": "mˈɪd", "slay": "slˈeɪ", "yeet": "jˈiːt", "sus": "sˈʌs", "ohio": "oʊhˈaɪoʊ",
}
# Hindi and Sanskrit words (the founder, 2026-12-11: "most of the Hindi words are pronounced wrong").
# English respellings ("Gungaa", "Sum-hitaa") went through the ENGLISH phonemiser, so they came out anglicised.
# Now every Indian word is written in Devanagari here and phonemised with espeak-ng's Hindi G2P (Kokoro's own Hindi
# front end, lang "hi"), then spliced into the English phoneme stream. This gives real Indian sounds: dental t/d,
# retroflex ʈ ɖ ɳ ʂ, aspirates (ʰ), long vowels, ऋ as "ri". Sanskrit terms whose English spelling ends in -a keep their
# final vowel (Veda, not Ved). Add new words here (Devanagari, or "/ipa/" for an exact override); plurals and 's are handled.
INDIC = {
    "Rig Veda": "ऋग्वेद", "Rigveda": "ऋग्वेद", "Sama Veda": "साम वेद", "Yajur Veda": "यजुर्वेद", "Atharva Veda": "अथर्ववेद",
    "Veda": "वेद", "Vedic": "वैदिक", "Rig": "ऋग्", "Sama": "साम", "Yajur": "यजुर्", "Atharva": "अथर्व",
    "Shruti": "श्रुति", "Smriti": "स्मृति", "Samhita": "संहिता", "Pada": "पद", "Krama": "क्रम", "Jata": "जटा", "Ghana": "घन",
    "patha": "पाठ", "Brahmana": "ब्राह्मण", "Aranyaka": "आरण्यक", "Aranya": "अरण्य", "Aranyani": "अरण्यानी",
    "Upanishad": "/ʊpˈʌnɪʂəd/", "Vedanta": "वेदान्त", "Vyasa": "व्यास", "Paila": "पैल", "Vaishampayana": "/ʋˌɛːʃəmpˈaːjənə/",
    "Jaimini": "जैमिनि", "Sumantu": "सुमन्तु", "Romaharshana": "रोमहर्षण", "Sukta": "सूक्त", "Mandala": "मण्डल",
    "Rik": "ऋक्", "rishi": "ऋषि", "rishika": "ऋषिका", "mantra": "मन्त्र", "mantra-drashta": "मन्त्र-द्रष्टा",
    "apaurusheya": "अपौरुषेय", "Agni": "अग्नि", "Agnim ile purohitam": "/ˌʌɡnɪmˈiːɽeː pʊɾˈoːhɪtəm/", "Agnim": "अग्निम्",
    "purah hitam": "पुरः हितम्", "purah": "/pˈʊɾəh/", "hitam": "/hˈɪtəm/", "Ushas": "उषस्", "Savitar": "सवितर", "Indra": "इन्द्र", "Varuna": "वरुण", "Mitra": "मित्र",
    "Yama": "यम", "Garutman": "गरुत्मान्", "Matarishvan": "/mˌaːtəɾˈɪʃʋən/", "Parjanya": "पर्जन्य", "Nasadiya": "/nˌaːsəˈdiːjə/",
    "Brihaspati": "बृहस्पति", "Angirasa": "आङ्गिरस", "Madhuchhandas": "मधुच्छन्दस्", "Kutsa": "कुत्स",
    "Dirghatamas": "दीर्घतमस्", "Vasishtha": "वसिष्ठ", "Vishvamitra": "विश्वामित्र",
    "Ganga": "गङ्गा", "Yamuna": "यमुना", "Saraswati": "सरस्वती", "Sarasvati": "सरस्वती", "Shutudri": "शुतुद्री",
    "Parushni": "परुष्णी", "Asikni": "असिक्नी", "Marudvridha": "मरुद्वृधा", "Vitasta": "वितस्ता", "Arjikiya": "आर्जीकीया",
    "Sushoma": "सुषोमा", "Ravi": "रावी", "Chenab": "चिनाब", "Jhelum": "झेलम", "Sutlej": "सतलुज", "Ghaggar-Hakra": "घग्गर-हकरा",
    "Mahabharata": "महाभारत", "Ramayana": "रामायण", "Bhagavata": "भागवत", "Bhagavad Gita": "भगवद्गीता", "Gita": "गीता",
    "Purana": "पुराण", "Vishnu": "विष्णु", "Dvapara": "द्वापर", "Brihadaranyaka": "बृहदारण्यक", "Shatapatha": "शतपथ",
    "Asato ma sad gamaya": "/ˈʌsʌtoː mˈaː sˈʌd ɡˈʌmʌjə/", "Tamaso ma jyotir gamaya": "/tˈʌmʌsoː mˈaː ɟjˈoːtɪɾ ɡˈʌmʌjə/",
    "Mrityor ma amritam gamaya": "/mɾɪtjˈoːɾ mˈaː ʌmɾˈɪtəm ɡˈʌmʌjə/",
    "Kolkata": "कोलकाता", "Puja": "पूजा", "phuchka": "फुचका", "pani puri": "पानी पूरी", "golgappa": "गोलगप्पा",
    "Tublu": "टुबलू", "Mishti": "मिष्टी", "Feluda": "फेलूदा", "Topshe": "तोपशे", "Khoka": "खोका", "Hooghly": "हुगली",
    "Howrah": "हावड़ा", "Babughat": "बाबूघाट", "ghat": "घाट", "Sundarbans": "सुंदरबन", "Barisal": "बोरिशाल",
    "Chattopadhyay": "चट्टोपाध्याय", "Shanti": "शान्ति", "Baba": "बाबा", "Ma": "/mˈaː/", "Aditya": "आदित्य",
    "Rohan": "रोहन", "Rhea": "रिया", "Ghosh": "घोष", "Mitra's": "मित्रा", "Sen": "सेन", "Chatterjee": "चटर्जी",
    "Delhi": "दिल्ली", "Mumbai": "/mʊmbˈɛː/", "Siliguri": "सिलीगुड़ी", "Punjab": "पंजाब", "Haryana": "हरियाणा", "Rajasthan": "राजस्थान",
    "Prinsep": "/pɾˈɪnsɛp/", "Bengali": "बंगाली", "Shoondor": "सुंदर",
    "Anukramani": "अनुक्रमणी", "Samvanana": "संवनन", "Anushtubh": "अनुष्टुभ्", "susahasati": "/sʊsəhˈaːsəti/", "Soma": "सोम",
    "Shantiniketan": "शान्तिनिकेतन", "Ashok": "अशोक", "Banerjee": "बनर्जी", "Lansdowne": "/lˈɛnsɖaʊn/", "Valakhilya": "वालखिल्य",
    "Vedanga": "वेदाङ्ग", "Shiksha": "शिक्षा", "Chandas": "छन्दस्", "Vyakarana": "व्याकरण", "Nirukta": "निरुक्त",
    "Jyotisha": "ज्योतिष", "Kalpa": "कल्प", "Panini": "पाणिनि", "Yaska": "यास्क", "Mundaka": "मुण्डक", "akshara": "अक्षर",
    "Chandi": "चण्डी", "Devi Mahatmya": "देवी माहात्म्य", "Durga": "दुर्गा", "Mahalaya": "महालया", "Haricharan": "हरिचरण",
    "Shaka": "शक", "Sharada": "/ʃˈaːɾədaː/", "Sayana": "सायण", "Bhandarkar": "भांडारकर", "Pune": "पुणे", "Kashmir": "कश्मीर",
    "Sarama": "सरमा", "Dirghatamas": "दीर्घतमस्", "Ekam sat": "/ˈeːkəm sˈʌt/", "Vasishtha's": "वसिष्ठ", "Vishvamitra's": "विश्वामित्र",
}
# Everyday pronunciations, tested with speech recognition across the Kokoro voices (2026-12-12). These beat the
# Hindi G2P for English voices: long final vowels, plain v, and Kolkata with an English o.
INDIC.update({"Rig Veda": "/ɾˈɪɡ vˈeːdaː/", "Rigveda": "/ɾˈɪɡ vˈeːdaː/", "Veda": "/vˈeːdaː/", "Baba": "/bˈaːbaː/",
              "Kolkata": "/kˈoʊlkɑːtɑː/", "Ma": "/mˈɑː/"})
# Per-voice winners where a clean (unblended) voice needs its own spelling (tested 2026-12-12, Whisper en + hi).
INDIC_BY = {"baba": {"Rig Veda": "ɹˈɪɡvˌeɪdɑː", "Rigveda": "ɹˈɪɡvˌeɪdɑː"},
            "narr": {"Rig Veda": "ɹˈɪɡ vˈɛdɑː", "Rigveda": "ɹˈɪɡ vˈɛdɑː"},
            "baby": {"Veda": "vˈeːdə"}}
# Season 3 + 4 words (2026-12-12): legends of the Rig Veda, the Sama Veda, Chandogya. Hindi G2P unless an /ipa/ tested better.
INDIC.update({
    "Pani": "पणि", "Rasa": "रसा", "Bhulu": "भूलू", "Sarameya": "सारमेय", "Vipash": "विपाश्", "Beas": "ब्यास", "Bharata": "भरत",
    "Sudas": "सुदास्", "Tritsu": "तृत्सु", "Shunahshepa": "शुनःशेप", "Harishchandra": "हरिश्चन्द्र", "Rohita": "रोहित",
    "Ajigarta": "अजीगर्त", "Aditi": "अदिति", "Devarata": "देवरात", "Haru-da": "हारु-दा", "Ribhu": "ऋभु", "Vibhvan": "विभ्वन्",
    "Vaja": "वाज", "Sudhanvan": "सुधन्वन्", "Ashvin": "अश्विन्", "Tvashtar": "त्वष्टर्", "Ghosha": "घोषा", "Apala": "अपाला",
    "Lopamudra": "लोपामुद्रा", "Agastya": "अगस्त्य", "Vishvavara": "विश्ववारा", "Vak": "वाक्", "Ambhrina": "अम्भृण",
    "Devi Sukta": "देवी सूक्त", "Gayatri": "गायत्री", "Bumba": "बुम्बा", "Om": "/ˈoːm/", "Om bhur bhuvah svah": "/ˈoːm bʰˈuːɾ bʰˈʊvəh svˈəh/",
    "Tat": "तत्", "savitur": "सवितुर्", "varenyam": "/ʋəɾˈeːɳjəm/", "vareniyam": "/ʋəɾˈeːɳɪjəm/", "va-re-ni-yam": "/ʋə ɾˈeː ɳɪ jəm/",
    "bhargo": "भर्गो", "devasya": "देवस्य", "dhimahi": "धीमहि", "dhiyo": "धियो", "dhiyo yo nah": "धियो यो नः", "prachodayat": "प्रचोदयात्",
    "Tat savitur varenyam": "/tˈət səvˈɪtʊɾ vəɾˈeːɳjəm/",
    "Tryambakam yajamahe": "त्र्यम्बकं यजामहे", "sugandhim pushtivardhanam": "सुगन्धिं पुष्टिवर्धनम्",
    "Urvarukam iva bandhanan": "उर्वारुकमिव बन्धनान्", "mrityor mukshiya mamritat": "मृत्योर्मुक्षीय मामृतात्",
    "Urvarukam": "उर्वारुकम्", "Urvaruka": "उर्वारुक", "bandhanat": "बन्धनात्", "pushtivardhanam": "पुष्टिवर्धनम्",
    "Tryambaka": "त्र्यम्बक", "Mahamrityunjaya": "महामृत्युंजय", "Dadu": "दादू", "Shiva": "शिव",
    "Purvarchika": "पूर्वार्चिक", "Uttararchika": "उत्तरार्चिक", "udgatri": "उद्गातृ", "stobha": "स्तोभ", "gana": "गान",
    "shakha": "शाखा", "Kauthuma": "कौथुम", "Ranayaniya": "राणायनीय", "Jaiminiya": "जैमिनीय", "Bharadvaja": "भरद्वाज",
    "Agna a yahi vitaye": "अग्न आ याहि वीतये", "Rabindra Sangeet": "रवीन्द्र संगीत", "Shuktara": "शुकतारा",
    "Natyashastra": "नाट्यशास्त्र", "Natya": "नाट्य", "Brahma": "ब्रह्मा", "Krishna": "कृष्ण", "Arjuna": "अर्जुन", "Arjun": "अर्जुन",
    "Himalaya": "हिमालय", "Naradiya": "नारदीय", "Kerala": "केरल", "Tamil Nadu": "तमिल नाडु", "Dutta": "दत्ता", "Maitra": "मैत्र",
    "Sa Re Ga Ma Pa Dha Ni Sa": "सा रे गा मा पा धा नी सा", "Sa": "सा", "ha-u": "/hˈaːʊ/", "o-va": "/ˈoːʋaː/",
    "Ambhrini": "आम्भृणी", "Shuktara-di": "शुकतारा-दी", "Banerjee": "बनर्जी", "Chandogya": "छान्दोग्य", "Kena": "केन", "Uma": "उमा", "Haimavati": "हैमवती",
})
# Schwa-deletion fixes (Hindi G2P drops Sanskrit's inner -a-: Sarama came out "Sarma"), checked with Whisper 2026-12-12.
INDIC.update({
    "Sarama": "/sˈʌɾəmaː/", "Sarameya": "/sˌaːɾəmˈeːjə/", "Shunahshepa": "/ʃˌʊnəhʃˈeːpə/", "Devarata": "/dˌeːvəɾˈaːtə/",
    "Gayatri": "/ɡˈaːjətɾiː/", "dhimahi": "/dʰˈiːməhi/", "prachodayat": "/pɾəʧˈoːdəjaːt/", "Tryambaka": "/tɾjˈʌmbəkə/",
    "Tryambakam yajamahe": "/tɾjˈʌmbəkəm jəʤˈaːməheː/", "sugandhim pushtivardhanam": "/sʊɡˈʌndʰɪm pˌʊʂʈɪvəɾdʰˈʌnəm/",
    "Urvarukam iva bandhanan": "/ˌʊɾvaːɾˈuːkəmɪvə bˈʌndʰənaːn/", "mrityor mukshiya mamritat": "/mɾˈɪtjoːɾ mˈʊkʂiːjə mˈaːmɾɪtaːt/",
    "Urvarukam": "/ˌʊɾvaːɾˈuːkəm/", "Urvaruka": "/ˌʊɾvaːɾˈuːkə/", "Mahamrityunjaya": "/məhˌaːmɾɪtjʊnʤˈʌjə/",
    "Purvarchika": "/pˌuːɾvaːɾʧˈɪkə/", "Uttararchika": "/ˌʊtːəɾaːɾʧˈɪkə/", "Ranayaniya": "/ɾˌaːɳaːjəɳˈiːjə/",
    "Jaiminiya": "/ʤˌɛːmɪnˈiːjə/", "Bharadvaja": "/bʰəɾˌədvˈaːʤə/", "Naradiya": "/nˌaːɾədˈiːjə/", "dhiyo yo nah": "/dʰˈɪjoː jˈoː nˈəh/",
    "Tat-sa-vi-tur-va-ren-yam": "/tˈət sˈə vˈɪ tˈʊɾ vˈə ɾˈeːɳ jˈəm/", "Tat-sa-vi-tur-va-re-ni-yam": "/tˈət sˈə vˈɪ tˈʊɾ vˈə ɾˈeː ɳˈɪ jˈəm/",
    "Bhar-go-de-vas-ya-dhi-ma-hi": "/bʰˈəɾ ɡˈoː dˈeː vˈəs jˈə dʰˈiː mˈə hˈɪ/", "Dhi-yo-yo-nah-pra-cho-da-yat": "/dʰˈɪ jˈoː jˈoː nˈəh pɾˈə ʧˈoː dˈə jˈaːt/",
    "bhargo devasya dhimahi": "/bʰˈəɾɡoː deːvˈəsjə dʰˈiːməhi/", "dhiyo yo nah prachodayat": "/dʰˈɪjoː jˈoː nˈəh pɾəʧˈoːdəjaːt/",
})
# Shared Hindi words for every series (production/hindi/lexicon.json, the founder 2026-12-19: every Hindi word in every new
# episode said right). Only words this list doesn't have yet are added, so every tested entry above (and in ext/) wins.
# Words that are also everyday English are skipped. Lines without these words keep their old cache key and sound.
VEDAS_SKIP_SHARED = {"beta", "gully", "bas", "phool", "tara", "sab"}
def _shared_hindi():
    import importlib.util
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "hindi", "names.py")
    if not os.path.exists(p): return {}
    spec = importlib.util.spec_from_file_location("hindi_names", p); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    have = {k.lower() for k in INDIC}
    return {k: v for k, v in m.plain_words().items() if k not in have and k not in VEDAS_SKIP_SHARED}
SHARED_INDIC = _shared_hindi()
INDIC.update(SHARED_INDIC)
ENGLISH_KOKORO = {"baba", "baby", "narr", "rohan", "arjun", "maitra"}
_IKEYS = sorted(INDIC, key=len, reverse=True)
_IRE = re.compile(r"(?<![\w-])(" + "|".join(re.escape(k) for k in _IKEYS) + r")('s|s|es)?(?![\w-])", re.I)
_ILOW = {k.lower(): k for k in INDIC}

@functools.lru_cache(maxsize=None)
def indic_ph(key):
    v = INDIC[key]
    if v.startswith("/"): return v.strip("/")
    ph = _kokoro().tokenizer.phonemize(v, "hi").strip()
    ph = re.sub(r"([bdɡɖʈptkcɟ])h", r"\1ʰ", ph)          # bh, dh, gh -> aspirated
    ph = ph.replace("r.", "ɽ").replace(".", "")                # ड़ comes out as "r." (a pause): make it ɽ
    if key[-1:].lower() == "a" and v[-1:] not in "ािीुूेैोौंःँ्" and not ph.endswith(("ə", "a", "aː")):
        ph += "ə"                                          # Sanskrit final -a kept: Veda, not Ved
    return ph

_MRE = re.compile("|".join([r"\b(?P<w>" + "|".join(sorted(WORD_PH, key=len, reverse=True)) + r")\b", _IRE.pattern]), re.I)

def rebuild_indic():
    """Recompile the INDIC/WORD_PH matchers after INDIC or WORD_PH changes (ext/ files call this via ext.load)."""
    global _IKEYS, _IRE, _ILOW, _MRE
    _IKEYS = sorted(INDIC, key=len, reverse=True)
    _IRE = re.compile(r"(?<![\w-])(" + "|".join(re.escape(k) for k in _IKEYS) + r")('s|s|es)?(?![\w-])", re.I)
    _ILOW = {k.lower(): k for k in INDIC}
    _MRE = re.compile("|".join([r"\b(?P<w>" + "|".join(sorted(WORD_PH, key=len, reverse=True)) + r")\b", _IRE.pattern]), re.I)
    indic_ph.cache_clear()

def phonemes(text, lang, indian=False, who=None):
    """Phonemise English text. Slang comes from WORD_PH, Indian words from INDIC (Hindi G2P); only the English parts
    get the Indian-English accent reshaping (so Hindi dental t/d stay dental)."""
    k = _kokoro(); out, last = [], 0
    eng = lambda seg: indian_phonemes(k.tokenizer.phonemize(seg, lang)) if indian else k.tokenizer.phonemize(seg, lang)
    for m in _MRE.finditer(text):
        seg = text[last:m.start()]
        if seg.strip(): out.append(eng(seg))
        if m.group("w"):
            ph = WORD_PH[m.group("w").lower()]; out.append(indian_phonemes(ph) if indian else ph)
        else:
            word = m.group(2)
            key = _ILOW[word.lower()]; ph = INDIC_BY.get(who, {}).get(key) or indic_ph(key); suf = m.group(3)
            if who in ENGLISH_KOKORO: ph = ph.replace("ʋ", "v")   # English voices say Hindi ʋ badly; plain v tested better
            if who in ENGLISH_KOKORO and not INDIC[key].startswith("/"): ph = ph.replace("c", "ʧ").replace("ɟ", "ʤ")   # Hindi palatal stops: "Harishchandra" came out "Harish Jandra" (Whisper, 2026-12-12)
            if suf: ph += "z" if suf.lower() in ("s", "'s") else "ɪz"
            out.append(ph)
        last = m.end()
    tail = text[last:]
    if tail.strip():
        ph = eng(tail)
        if tail[:1] in ",.!?;:" and out: out[-1] += ph; ph = None   # keep punctuation on the word
        if ph: out.append(ph)
    return re.sub(r" ([,.!?;:])", r"\1", " ".join(out))

def prep(text):
    for a, b in SAY: text = re.sub(a, b, text)
    return text

@functools.lru_cache(maxsize=1)
def _kokoro():
    from kokoro_onnx import Kokoro
    return Kokoro(os.path.join(MODELS, "kokoro-v1.0.onnx"), os.path.join(MODELS, "voices-v1.0.bin"))

EDGE_CA = os.path.expanduser("~/.ccr/ca-bundle.crt")
_CAPS_KEEP = {"UNESCO", "OK", "TV", "AM", "PM"}
# Non-Indian edge voices (the kids' US/UK voices) say "Veda" as "Vader": give them the Indian vowel by spelling.
# The en-IN voices (Baba, Ma, Mrs Sen, clerk) say Indian words natively and need none of this.
EDGE_SAY = [(r"\bVedas\b", "Vaydaas"), (r"\bVeda\b", "Vayda"), (r"\bVedic\b", "Vaydic")]
def edge_text(text, voice=""):
    """Text prep for edge voices: SAY hints, shouted all-caps words to normal case (else they get spelled out)."""
    text = prep(text)
    if not voice.startswith("en-IN"):
        for a, b in EDGE_SAY: text = re.sub(a, b, text)
    text = re.sub(r"\b[A-Z]{3,}\b", lambda m: m.group(0) if m.group(0) in _CAPS_KEEP else m.group(0).capitalize(), text)
    return text

def _edge_raw(text, v, mood, mod=None):
    import asyncio, tempfile, edge_tts
    if os.path.exists(EDGE_CA):
        import certifi, ssl, edge_tts.communicate as ec
        certifi.where = lambda: EDGE_CA
        ec.SSL_CTX = ssl.create_default_context(cafile=EDGE_CA)
    r, p = MOODS.get(mood, MOODS["neutral"])[1]
    mod = mod or PUNCT["."]
    r, p = r + v.get("rate", 0) + EDGE_PACE + mod[3], p + v.get("hz", 0) + int(round((mod[1] - 1) * 200))
    fd, mp3 = tempfile.mkstemp(suffix=".mp3"); os.close(fd)
    import time
    for n in range(6):   # a fresh Communicate per try (a stream can only be read once)
        try:
            asyncio.run(edge_tts.Communicate(edge_text(text, v["voice"]), v["voice"], rate=f"{r:+d}%", pitch=f"{p:+d}Hz").save(mp3))
            if os.path.getsize(mp3) > 0: break
        except Exception:
            if n == 5: raise
            time.sleep(2 * (n + 1))
    return mp3

def _ff(args_in, chain, inp=None):
    p = subprocess.run(["ffmpeg", "-v", "error"] + args_in + ["-af", chain + f",aresample={A.SR}", "-f", "f32le", "-ac", "1", "-"],
                       input=inp, capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).astype(np.float64)

# Punctuation shading (the founder, 2026-12-12): on top of the mood, every sentence is shaded by how it ends, the way people
# talk: "?" lifts the pitch (questions rise), "!" and "?!" add energy and loudness, "..." trails off softer and slower.
# Each entry: speed x, pitch x, gain dB, edge rate %, extra pause (s).
PUNCT = {"?!": (1.04, 1.06, 2.0, 6, 0.0), "!": (1.04, 1.03, 1.5, 4, 0.0), "?": (1.0, 1.05, 0.5, 0, 0.0),
         "...": (0.93, 0.98, -1.0, -6, 0.12), ".": (1.0, 1.0, 0.0, 0, 0.0)}
def _sentences(seg):
    out = []
    for sen in re.findall(r"[^.!?]+(?:\.\.\.|[.!?]+)?\s*|\.\.\.\s*", seg):
        st = sen.strip()
        if not st or not re.search(r"\w", st):
            if out and st: out[-1] = (out[-1][0] + st, out[-1][1])
            continue
        end = "?!" if re.search(r"(\?!|!\?)$", st) else "..." if st.endswith("...") else st[-1] if st[-1] in "!?." else "."
        out.append((st, PUNCT[end]))
    return out or [(seg, PUNCT["."])]

def _phrase(text, who, v, mood, mod=PUNCT["."]):
    (ms, mp, mg, _), _e = MOODS.get(mood, MOODS["neutral"])
    ms, mp, mg = ms * mod[0], mp * mod[1], mg + mod[2]
    filt = "anull" if v.get("raw") else ",".join(x for x in (v.get("eq"), LEVEL) if x)
    if v.get("engine") == "edge":
        mp3 = _edge_raw(text, v, mood, mod)
        try: b = _ff(["-i", mp3], filt)
        finally: os.remove(mp3)
    else:
        pitch = 1.0 if v.get("raw") else v.get("pitch", 1.0) * mp
        spd = v.get("speed", 1.0) * SPEED * ms / pitch            # speak faster/slower by the pitch ratio, then resample
        ind = who in INDIAN
        ph = phonemes(prep(text), "en-gb" if ind else "en-us", indian=ind, who=who)
        k = _kokoro()
        voice = v["voice"] if isinstance(v["voice"], str) else sum(k.get_voice_style(n) * w for n, w in v["voice"].items())
        s, sr = k.create(ph, voice=voice, speed=min(max(spd, 0.5), 2.0), is_phonemes=True)
        pre = f"asetrate={int(round(sr * pitch))},aresample={A.SR}:resampler=soxr," if abs(pitch - 1) > 1e-3 else ""
        b = _ff(["-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-"], pre + filt, np.asarray(s, np.float32).tobytes())
    return _finish(b, mg)

def _finish(b, mg):
    """Trim silence, level the phrase by speech RMS (not peak), apply the mood's gain (Whisker)."""
    if not len(b): return b
    e = np.abs(b) > 0.01 * np.max(np.abs(b))
    i0, i1 = np.argmax(e), len(e) - np.argmax(e[::-1])
    b = b[max(i0 - 441, 0):i1 + 2205].copy()
    f = min(2205, len(b)); b[-f:] *= np.linspace(1, 0, f) ** 2
    g = min(220, len(b)); b[:g] *= np.linspace(0, 1, g)          # 5 ms fade-in: no click where phrases are joined
    rms = np.sqrt(np.mean(b[np.abs(b) > 0.05 * np.max(np.abs(b))] ** 2)) + 1e-9
    return b * (0.12 / rms) * 10 ** (mg / 20)

VO_RMS = 0.2   # speech loudness of every line (peaks capped at 0.9); music levels are unchanged from Season 1
def line(who, text):
    """Speak one beat. text may carry [mood] tags. Cached in cache/voice/ by text + every setting."""
    v = VOICES.get(who, VOICES["narr"])
    text = auto_moods(text)
    os.makedirs(CACHE, exist_ok=True)
    used = sorted(k for k in SHARED_INDIC if re.search(r"(?<![\w-])" + re.escape(k) + r"(?:'s|s|es)?(?![\w-])", text, re.I))
    own = {k: x for k, x in INDIC.items() if k not in SHARED_INDIC}   # the key moves only for lines that use a shared word
    key = hashlib.md5(json.dumps(["v9", who in ENGLISH_KOKORO, INDIC_BY.get(who), PUNCT, own, EDGE_SAY, who, v, text, SPEED, EDGE_PACE, CLEAN, LEVEL, MOODS, VO_RMS, who in INDIAN] + ([[(k, SHARED_INDIC[k]) for k in used]] if used else []), sort_keys=True).encode()).hexdigest()
    out = os.path.join(CACHE, key + ".npy")
    if os.path.exists(out): return np.load(out)
    parts, mood, pos = [], "neutral", 0
    for m in list(_TAG.finditer(text)) + [None]:
        seg = text[pos:m.start() if m else len(text)].strip()
        if seg and re.search(r"\w", seg): parts.append((mood, seg))
        if m: mood, pos = (m.group(1) if m.group(1) in MOODS else "neutral"), m.end()
    parts = [(m, sen, mod) for m, seg in parts for sen, mod in _sentences(seg)]
    chunks = []
    for n, (mood, seg, mod) in enumerate(parts):
        chunks.append(_phrase(seg, who, v, mood, mod))
        if n < len(parts) - 1: chunks.append(np.zeros(int((MOODS[mood][0][3] + mod[4]) * A.SR)))
    x = np.concatenate(chunks) if chunks else np.zeros(int(0.3 * A.SR))
    fr = x[:len(x) // 1024 * 1024].reshape(-1, 1024)
    r = np.sqrt((fr ** 2).mean(1)) if len(fr) else np.array([0.1])
    rms = np.sqrt(np.mean(r[r > r.max() * 0.1] ** 2)) + 1e-9
    x = x * (VO_RMS / rms) * 10 ** (v.get("gain_db", 0) / 20)
    pk = np.abs(x).max()
    if pk > 0.9: x = x * (0.9 / pk)                             # linear: a tanh ceiling here distorted loud lines (crackle)
    x = x.astype(np.float32); np.save(out, x); return x
