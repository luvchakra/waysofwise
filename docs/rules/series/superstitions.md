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
- Render: push `render/superstitions-*` → "Superstitions re-render"; publish after Kunal's OK via
  `publish/superstitions-*` → "Superstitions publish".
