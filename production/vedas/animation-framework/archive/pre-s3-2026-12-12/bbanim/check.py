"""Pre-render checks for an episode JSON: the founder's house rules. compose.py runs these first and prints warnings.
Run alone: python3 -m bbanim.check episodes/epNN.json"""
import json, re, sys
from . import voice as V

# Bengali/Hindi words the voices mispronounce. Dialogue is English only (captions may keep a word only if "tts" says it in English).
NON_ENGLISH = ["para", "cholo", "chhad", "ki holo", "accha", "acha", "arre", "haan", "nahi", "bhalo", "ki", "na re", "dada", "didi",
               "jaldi", "chal", "beta", "shona", "khub", "kemon", "achhe", "thik", "baba re", "ore", "eki", "bas"]
NE = re.compile(r"\b(" + "|".join(re.escape(w) for w in NON_ENGLISH) + r")\b", re.I)
# Sanskrit terms that should be said in English in speech (they stay on the silent Veda Drop cards)
SANSKRIT = re.compile(r"\b(Mandala|Sukta|Rik|Riks)\b")
# slang that should have exact phonemes in voice.WORD_PH
SLANG = ["bruh", "aura", "rizz", "sigma", "skibidi", "gyatt", "mid", "slay", "yeet", "sus", "ohio", "fanum", "delulu", "bussin",
         "glazing", "cooked", "lowkey", "highkey", "no cap", "bet", "ate", "goated", "npc", "simp", "vibe"]
VERSE_WORDS = re.compile(r"\b(verse|hymn|book|Veda|Rig|Savitar|Agni|Ushas)\b", re.I)

def check(ep):
    warn = []
    ma_seen = ma_knows = False
    for si, sh in enumerate(ep["shots"]):
        if "ma" in sh.get("cast", {}): ma_seen = True
        for b in sh.get("beats", []):
            if "ma" in (b.get("set") or {}) and b["set"]["ma"]: ma_seen = True
            say = b.get("say", "")
            if not say or b.get("silent"): continue
            spoken = V.strip_moods(b.get("tts", say))
            if NE.search(spoken): warn.append(f"shot {si}: non-English word in speech: {NE.search(spoken).group(0)!r} in {say!r}")
            if SANSKRIT.search(spoken) and not b.get("teach"): warn.append(f"shot {si}: say 'Book/Hymn/verse' in speech, not {SANSKRIT.search(spoken).group(0)!r}: {say!r}")
            for w in SLANG:
                if re.search(rf"\b{w}\b", spoken, re.I) and w not in V.WORD_PH and w not in OK_SLANG:
                    warn.append(f"shot {si}: slang {w!r} has no phonemes in voice.WORD_PH (check it sounds right)")
            if b.get("who") == "ma":
                ma_seen = True
                if VERSE_WORDS.search(say): ma_knows = True
                if re.search(r"always forgets|you forgot|you missed", say, re.I):
                    warn.append(f"shot {si}: Ma should share knowledge warmly, not catch Baba's mistakes (the founder, 2026-12-11): {say!r}")
    if ma_seen and not ma_knows:
        warn.append("Ma appears but never shows her knowledge of the Vedas (rule: she knows as much as Baba).")
    for c in ep.get("cards", []):
        if "deva" in c:
            for ln in c["iast"].split("\n"):
                if len(ln) > 40: warn.append(f"card {c['ref']}: IAST line too long ({len(ln)} chars); use a half-verse per card")
            if c["deva"].count("\n") > 1: warn.append(f"card {c['ref']}: max 2 lines per card")
    return warn

# slang that espeak already pronounces correctly (checked by phonemes): no override needed
OK_SLANG = {"glazing", "cooked", "lowkey", "highkey", "no cap", "bet", "ate", "goated", "npc", "ick", "simp", "vibe", "delulu", "bussin", "fanum"}

if __name__ == "__main__":
    w = check(json.load(open(sys.argv[1])))
    print("\n".join(w) if w else "all checks passed")
