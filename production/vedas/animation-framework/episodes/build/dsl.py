"""Tiny helpers to write episode JSON by hand (Season 3+). The JSON in episodes/ is the source of truth;
these scripts just make it quicker to write. Usage: python3 episodes/build/s3e01.py  -> episodes/s3e01.json"""
import json, os
W = {"B": "baby", "F": "baba", "M": "ma", "N": "narr"}
def b(who, say, m=None, tts=None, **kw):
    d = {"who": W.get(who, who), "say": say}
    if tts: d["tts"] = tts
    elif m: d["mood"] = m
    if tts and m and "[" not in tts: d["mood"] = m
    for k, v in kw.items():
        if v is not None: d[k] = v
    return d
def hold(sec, **kw): return dict({"hold": sec}, **kw)
def shot(bg, beats, music="mystic", cast=None, cam=None, **kw):
    d = {"bg": bg, "music": music, "cam": cam or [[1.0, 0.5, 0.5], [1.05, 0.5, 0.52]]}
    if cast: d["cast"] = cast
    d.update(kw); d["beats"] = beats; return d
def c(x, s=1.0, expr="neutral", prop=None, y=None, z=None, flip=None, lit=None):
    d = {"x": x, "s": s, "expr": expr}
    for k, v in (("prop", prop), ("y", y), ("z", z), ("flip", flip), ("lit", lit)):
        if v is not None: d[k] = v
    return d
def title_shot(bg, season_line, ep_line, ep_tts, music="mystic"):
    return shot(bg, [b("N", season_line, "neutral", sfx="twinkle", pause=0.4,
                       tts=season_line.replace("&", "and")),
                     b("N", ep_line, "wonder", tts=ep_tts, pause=1.2)], music=music, lead=1.0,
                cam=[[1.0, 0.5, 0.5], [1.06, 0.5, 0.52]])
def drop(): return {"kind": "title", "kicker": "THE VEDA DROP", "title": "Today's verse", "sub": "Pause and read slowly", "dur": 5, "sfx": "gong"}
def verse(ref, refl, deva, iast, meaning, dur=13):
    return {"ref": ref, "refl": refl, "dur": dur, "deva": deva, "iast": iast, "meaning": meaning}
def text(kicker, lines, dur=None): return {"kind": "text", "kicker": kicker, "lines": lines, "dur": dur or (8 if len(lines) < 3 else 12)}
def nxt(title, sub): return {"kind": "title", "kicker": "BABA & BABY", "title": title, "sub": sub, "dur": 6, "music": "fun"}
def _entries(shots):
    """A cast member whose first appearance is a beat with set {who: {"enter": True}} must not be on screen before it:
    move their starting spec from the shot's cast into that beat."""
    for sh in shots:
        for bt in sh["beats"]:
            for who, ch in list((bt.get("set") or {}).items()):
                if ch and ch.get("enter") and who in sh.get("cast", {}):
                    bt["set"][who] = dict(sh["cast"].pop(who), **ch)
def save(ep_id, title, shots, cards):
    _entries(shots)
    out = os.path.join(os.path.dirname(__file__), "..", f"{ep_id}.json")
    json.dump({"id": ep_id, "title": title, "shots": shots, "cards": cards}, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    from bbanim.check import check
    from bbanim.compose import timeline
    w = check(json.load(open(out, encoding="utf-8")))
    n = sum(len(s["beats"]) for s in shots)
    print(ep_id, f"{n} beats", "\n".join(w) if w else "all checks passed")
