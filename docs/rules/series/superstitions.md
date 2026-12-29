# The Ways of Superstitions (Kaalu and Tara, myth busters)

Read [../episodes.md](../episodes.md) first. Kit: `production/science/framework/` (engine `wos/`). List:
`science.json`, ids `wos01`..., R2 `science/<id>.mp4`. Site page `/superstitions` (player `?series=superstitions`; old `?series=science` still opens it);
inside the code the series key is still `science` (renamed from "The Ways of Science" on 2026-12-14, PR 123).
Don't confuse it with the newer **The Ways of Science** (`sci`, see [science.md](science.md)).

## Rules
- Cold open → cliffhanger → intro → story. Narration: `production/science/framework/narration/scripts.py`
  (separate narrator; Kaalu keeps the science, no new facts in narration; each episode ends "Just between you and
  me..." in the end shot).
- Tagline: Kaalu & Tara are **myth busters** (2026-12-19).
- All 28 published videos show and say "The Ways of Superstitions" (re-rendered and published 2026-12-15; every live
  file read and listened to again 2026-12-24). No rename re-render is needed.
- Captions: `wos/safezone.py` picks the slot per shot from where characters are; max 2 lines, words inside x 160-920.
- **Music is fun and situational, never one common background score** (the founder, 2026-12-26: "something fun and situational and with
  funny cues at some places where required as per the script"). Every episode has its own entry in `wos/cuesheet.py`: a cue for each
  situation (panic, wedding band, detective, Dadi's story...) that plays once and then leaves silence, and short funny stings after
  punchlines. No funny sting on a serious moment, none on top of a spoken line. Pick from `music/CUES.md` before making a new one.
- New music under the same picture and voices: push `music/superstitions-*` -> "Superstitions music" (checks that length and voices
  match the live video), then publish as below. The sound from before 2026-12-26 is at R2 `orig/science/<id>.before-music.m4a`.
- **Keep `kokoro-onnx==0.4.7`** in this kit: it is the version the live voices were made with. 0.6 and later say the same
  lines up to 0.3 s quicker or slower, so mouths and captions would drift.
- Render: push `render/superstitions-*` → "Superstitions re-render"; publish after the founder's OK via
  `publish/superstitions-*` → "Superstitions publish".
