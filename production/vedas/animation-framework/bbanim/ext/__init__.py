"""Per-episode extensions (Season 5+, 2026-12-12). Lets parallel render threads add scenes, props, characters and voices
WITHOUT editing the shared backgrounds.py / characters.py / voice.py / compose.py (which caused edit races).

Rules
- One file per episode: bbanim/ext/<id>.py (e.g. s5e02.py). Only that episode's render loads it (plus any shared_*.py).
- Prefix every new key with the episode id so nothing collides: scene "s5e02_flood", prop "s5e02_fish", character
  "s5e02_manu". Reuse existing scenes/cast/props first (see README).
- A module may define any of these (all optional):
    SCENES = {"s5e02_flood": fn}            # fn() -> SVG string 810x1440, like backgrounds.py scenes (use B._wrap etc.)
    CHARS  = {"s5e02_manu": fn}             # fn(expr, talk=False, blink=False, prop=None) -> SVG, e.g. C.make_adult2(...)
    def props(P, skin): return ""           # extra props: return SVG for any names in set P you own ("s5e02_fish")
    VOICES = {"s5e02_manu": dict(...)}      # voice for a new speaking character (distinct from every existing voice)
    INDIAN = {"s5e02_manu"}                 # Kokoro speakers that should use the Indian-English phonemes
    INDIC  = {"Matsya": "/mˈət͡sjə/"}        # pronunciations (test with Whisper as in voices.md); matchers are rebuilt
    WORD_PH = {...}                         # slang phonemes, same as voice.WORD_PH
    COL    = {"s5e02_manu": (r, g, b)}      # caption name-tag colour
    NAME   = {"s5e02_manu": "MANU"}         # caption name tag
- shared_*.py files are loaded for every episode. Only the lead thread writes those.
"""
import glob, importlib, os, sys

def load(ep_id=None):
    from .. import backgrounds as B, characters as C, voice as V
    here = os.path.dirname(__file__)
    names = sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.join(here, "shared_*.py")))
    if ep_id and os.path.exists(os.path.join(here, f"{ep_id}.py")): names.append(ep_id)
    loaded = []
    for n in names:
        m = importlib.import_module(f"{__name__}.{n}")
        B.SCENES.update(getattr(m, "SCENES", {})); C.CHARS.update(getattr(m, "CHARS", {}))
        V.VOICES.update(getattr(m, "VOICES", {})); V.INDIC.update(getattr(m, "INDIC", {}))
        V.INDIAN |= set(getattr(m, "INDIAN", set()))
        if hasattr(m, "props") and not getattr(m, "_props_wrapped", False):   # wrap once, even if load() runs twice
            m._props_wrapped = True
            prev, extra = C._hats, m.props
            C._hats = lambda P, skin, _p=prev, _e=extra: _p(P, skin) + _e(P, skin)
        # Name tags: compose usually runs as __main__ (python -m bbanim.compose), which is a different module object from
        # bbanim.compose, so update whichever copies exist (bug found by s4e05).
        for CO in (sys.modules.get("__main__"), sys.modules.get("bbanim.compose")):
            if CO is not None and hasattr(CO, "COL") and hasattr(CO, "NAME"):
                CO.COL.update(getattr(m, "COL", {})); CO.NAME.update(getattr(m, "NAME", {}))
        V.WORD_PH.update(getattr(m, "WORD_PH", {}))
        loaded.append(n)
    if loaded: V.rebuild_indic()   # INDIC/WORD_PH matchers are compiled at import; recompile so ext words are used
    return loaded
