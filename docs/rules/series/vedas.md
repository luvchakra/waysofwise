# The Way of Vedas (Baba and Baby)

Read [../episodes.md](../episodes.md) first. Kit: `production/vedas/` (`animation-framework/README.md` has the full
house rules; `bbanim/check.py` warns before every render). List: `vedas.json` (ids `v01`-`v10`, `s2e01`...).

**Claude Duet works on Vedas Season 3 on its own branches.** Other sessions: don't touch Duet's branches/PRs;
tell the founder about any overlap (2026-12-14).

## Rules (from the house rules, the founder 2026-12-11 onward)
- Cold open → cliffhanger → intro → story (all series rule, 2026-12-19). Narration scripts:
  `production/vedas/narration/vedas-narration.json` (placed by shot number; "replaces" takes over an existing beat).
- **Verified verses only**: check every Sanskrit line against sacred-texts.com (rvsan) or wisdomlib. Never invent one.
- Spoken refs as "Book 10, Hymn 34, verse 7"; Mandala/Sukta/Rik only on the silent Veda Drop cards (one half-verse per
  card, Devanagari + IAST + meaning, about 13 s).
- **Ma knows as much as Baba** and shares her own knowledge warmly; she no longer catches Baba's mistakes (Season 2+).
- Indian words spoken from Devanagari via `voice.INDIC` (+ shared `production/hindi/lexicon.json`); Sanskrit -a
  endings kept (Veda, not Ved). Slang phonemes in `voice.WORD_PH`.
- **Baby's voice**: Kokoro blend af_heart 0.6 + hf_alpha 0.4, raw, **no pitch shift, EQ or compressor** (the founder heard
  noise when processed, 2026-12-13). Baba: `bm_lewis` like Whisker, Indian accent layer.
- Music never competes with voices: ducked to -14 dB under speech (about 18-20 dB under).
- Continuity callbacks (Prinsep Ghat, the frogs, the rooftop, Grandpa's trunk); short "Sources" card before "Next".
- Captions in the safe zone via `bbanim/safecap.py` (max 2 lines paged, clean copy with every render).
- Never overwrite or delete an older render; re-renders get `-v2`, `-v3` (the founder reviews first).

## New episodes (from 2026-12-29)
- **Free voices, not ElevenLabs** (the founder, 2026-12-29: "yes free voices"): the cast in `bbanim/voice.py`, unchanged. One new story each Sunday.
- S5E1-9 and S6E1-6 had scripts and scenes but no cold open: `episodes/cold_opens.py` adds the cold open, the cliffhanger, the
  storyteller's last words to the child and the fun titles. Add a new episode there, then `python3 -m bbanim.check episodes/<id>.json`.
- Render: ids in `animation-framework/render.txt`, push `render/vedas-<name>` ("Vedas render"; contact sheet and the words heard are in the run's
  artifact). Make live: a `media/<name>` branch with `upload/keys.txt` ("Upload media to R2"), then "Adaptive streaming" by hand with `only=<ids>`.
- **A chart, phone or sign with words of its own**: put `"art": true` on the shot (or `[x0, y0, x1, y1]` for part of the drawing). It is shown whole,
  as a card below the captions. `"cap": "upper_mid"` moves a shot's captions; use it so they are never over the Indian flag.
- S5E1-9 and S6E1-6 come out one a week from 3 January to 11 April 2027 (`"added"` in `vedas.json`).
