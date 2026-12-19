# The Ways of Whisker (Whisker, Tiger and friends)

Read [../episodes.md](../episodes.md) first. Kit: `production/whisker/` (start with `README.md`,
`framework/SERIES-RULES.md`, `SAFE-ZONES.md`). List: `episodes.json` (ids `ep01`...; seasons of 12, S4E1 = ep37).
Hindi audio for Season 1 (ep01-12) lives at R2 `hi/`.

## Rules
- **Science series rules apply to remakes and new episodes** (Kunal, 2026-12-19). Episodes opt in with
  `Episode(..., rules=True)`; every other episode renders exactly as before. See `framework/SERIES-RULES.md`.
- Cold open → cliffhanger → **puddle-moon intro** (`framework/series/intro.mp4`, 5.5 s) → title.
- **Keep the existing voices.** No re-voicing and no ElevenLabs for the cast; new narrator lines use the series
  narrator (`bm_fable`). (2026-12-19: "you don't need to redo the voiceover for whisker episodes")
- Kunal's notes on the S4E1 remake (2026-12-19), for every remake: **slower pace on the website version; Tiger
  expresses his feelings and connects with the children, heart to heart; Whisker's suggestions heartfelt, not
  preachy; clean sound, remove unnecessary code or filters.**
- Website version may run longer (up to 5:30); **admin-download Reel copy ≤ 2:59** (`WHISKER_REEL=1`; R2 `reel/`).
- Narration scripts: `production/whisker/narration/epNN.json` (last line to the child, "little one").
- Captions max 2 lines in rules episodes (older episodes sit in the top slot, up to 4 lines, accepted as is).
  Words inside x 160-920 for tall phones.
- Hindi words through `whisker/hindi.py` + the shared lexicon (respellings ear-checked: Megh "Mayg", Chhotu "Chotu",
  Mithu "Mittu").

## Render and publish
- Render: push branch `render/whisker-<name>` → workflow "Whisker series-rules render" renders ids in
  `framework/rules-episodes.txt` and commits `review/<id>.mp4` back.
- Publish straight after the render (no review step unless Kunal asks): push `publish/whisker-*` carrying the
  review files (a commit without `[skip ci]` on top) → `whisker-rules-publish.yml` (old file kept at `orig/`, `text/`
  and Reel copies made). Update `episodes.json` `len`.
