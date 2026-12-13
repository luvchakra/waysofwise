"""Tag every spoken line of an episode with moods (Ep 1 style). Writes [mood] tags into "tts" (or "mood" for one-sentence lines).
Rules follow how people talk: screams wail, shocks, surprise openers, disappointment words, questions, excitement, trailing off;
parents default warm, verse/hymn lines mystery or wonder. Lines already tagged are left alone."""
import json, re, sys
sys.path.insert(0, '/home/claude/af')
from bbanim import voice as V
W = lambda *ws: re.compile(r"\b(" + "|".join(ws) + r")\b", re.I)
SCREAM = re.compile(r"^(N+O{2,}|A{2,}H+|NOO+|AAA+|EE+K|UGH+|NOOO+)\W*$", re.I)
SURPRISE = W("wait", "whoa", "woah", "wow", "huh", "what", "seriously", "no way", "really", "hold on", "oh my", "omg")
DISAPPOINT = W("ugh", "worst", "boring", "dead", "died", "lost", "ruined", "nothing", "never", "can't", "sorry", "sad", "miss", "gone", "failed", "fail", "too late", "unfair", "not fair", "broke", "broken", "four percent", "worse", "cooked", "rip", "oh no", "no signal", "zero")
LAUGH = W("haha", "hahaha", "hehe", "lol", "lmao")
TEASE = W("I'm telling", "no cap", "plus one thousand", "aura", "final boss", "busted", "caught", "nice try", "I heard that", "cabbage")
WHISPER = W("shh", "shhh", "psst", "whisper")
THINK = W("hmm", "hmmm", "let me think", "so,", "maybe", "I wonder", "wait a second")
VERSE = W("verse", "hymn", "it says", "the poet", "the rishi", "says:", "sang", "prayed", "book")
WONDER = W("stars", "universe", "beautiful", "sky", "heaven", "dawn", "sunrise", "sun", "river", "forest", "light", "beginning", "magic", "secret", "thousand years", "ancient", "palm leaf")
PARENT = {"baba", "ma", "mrssen"}
def mood_for(st, who, prev):
    s = st.strip()
    core = re.sub(r"[^\w' ]", "", s).strip()
    if SCREAM.match(s) or re.match(r"^(N+O{3,}|A{3,}H*)\b", s): return "wail" if who != "narr" else "mystery"
    if re.match(r"^A{2,}H", s, re.I): return "shocked"
    if LAUGH.search(s) or re.match(r"(?i)^sorry, sorry", s): return "laugh"
    if WHISPER.search(s): return "whisper"
    q, ex, qx = s.endswith("?"), s.endswith("!"), bool(re.search(r"(\?!|!\?)$", s))
    if ex and re.fullmatch(r"[A-Z]{2,}!+", s.replace(" ", "")) and who != "narr": return "upset"
    first = core.split(" ")[0].lower() if core else ""
    if first in ("wait", "whoa", "woah", "wow", "what", "huh", "seriously", "really") and len(core.split()) <= 3: return "surprised"
    if qx: return "surprised"
    if DISAPPOINT.search(s) and not ex and who != "narr": return "disappointed"
    if DISAPPOINT.search(s) and ex and who in ("baby", "rohan", "rhea", "tublu", "mishti", "bonny"): return "upset"
    if TEASE.search(s): return "tease"
    if THINK.search(s) and not ex: return "thinking"
    if who == "narr":
        if s.endswith("...") or WONDER.search(s): return "mystery" if not WONDER.search(s) else "wonder"
        return "neutral"
    if VERSE.search(s) and who in PARENT: return "mystery"
    if q: return "curious"
    if ex: return "excited"
    if s.endswith("...") or s.startswith("..."): return "small" if who not in PARENT else "warm"
    if WONDER.search(s): return "wonder"
    return "warm" if who in PARENT else "neutral"
def tag(ep):
    n = 0
    for sh in ep["shots"]:
        for b in sh.get("beats", []):
            if not b.get("say") or b.get("silent") or b.get("mood") or "[" in b.get("tts", ""): continue
            t = b.get("tts", b["say"]); who = b.get("who", "narr")
            sens = [x.strip() for x in re.findall(r"[^.!?]+(?:\.\.\.|[.!?]+)?\s*|\.\.\.\s*", t) if x.strip()]
            ms = [mood_for(x, who, None) for x in sens] or ["neutral"]
            # merge runs of the same mood
            parts = []
            for m, x in zip(ms, sens):
                if parts and parts[-1][0] == m: parts[-1][1] += " " + x
                else: parts.append([m, x])
            if len(parts) == 1: b["mood"] = parts[0][0]
            else: b["tts"] = " ".join(f"[{m}]{x}" for m, x in parts)
            n += 1
    return n
if __name__ == "__main__":
    for f in sys.argv[1:]:
        ep = json.load(open(f, encoding="utf-8")); n = tag(ep)
        json.dump(ep, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(f, n, "lines tagged")
