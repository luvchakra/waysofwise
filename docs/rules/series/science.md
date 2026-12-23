# The Ways of Science (Mili, Gappu, Chipku the gecko, Dabba the robot)

Read [../episodes.md](../episodes.md) first. **This series sets the template the other series copy.** Kit:
`production/sci/framework/` (`README.md`, `eleven/README.md`), stories in `production/sci/SEASON1.md`, narration in
`production/sci/narration/`. List: `sci.json`, ids `sci01`..., R2 `sci/<id>.mp4`, posters `img/sci/`.
School science as stories (one per NCERT Class 6 *Curiosity* chapter in Season 1).

## Names of the seasons (Kunal, 2026-12-23)
- Season 1, 2 and 3 are called **Basic, Intermediate and Advanced** everywhere people see them: site, player, admin,
  Instagram and YouTube text, Full text downloads and the closing card. Never "Season 1" for Science. The names live in
  `config.js` `LEVELS` (site), `production/tools/fulltext.py` and `sci/engine.py`. Links, ids and `"season"` in
  `sci.json` stay numbers. New stories say "level", not "season", in narration.

## Rules (Kunal, 2026-12-19, built into the engine)
- **Cold open → cliffhanger → 5.5 s series intro** (`eleven/intro.mp4`) → story. `intro_slot` must follow a shot
  named `cliffhanger` with lines; the build refuses anything else.
- **ElevenLabs voices** (`eleven/voices.json`): Mili = Gudiya, Gappu = Piku, Aai = option 3 clone, Dabba = B3,
  Chipku = D1, narrator = Niharika. Lines cached in `eleven/mp3/`; the render stops if a line is missing.
  New episode: `python3 eleven_manifest.py sciNN` → make the lines through the connector → exact paths. Credits: minimise.
- Music: recorded cues in `eleven/music/` play once at a mood change, then silence. Stings for fun.
- **Big lists on boards** (`EP.board`). "Why Diary" with "Why ..." questions (not "Kyun"). 
- Hindi words to ElevenLabs in Devanagari (`sci/eleven.py` hindi_say), Roman captions.
- `sci/autoframe.py` keeps characters in the safe zone and below boards. Max 5:30; voices speed to 1.1x if longer.
- S1 E2-E10 carry flag `sci-season1` (switched ON 2026-12-19). New episodes get no flag unless Kunal asks (2026-12-19).
- Re-renders of existing Science episodes may go straight to the site (2026-12-19 08:42).

## Render and publish
- Render: push `render/sci-*` (ids in `episodes.txt`) → "Series re-render". Publish: `publish/sci-*` → "Science
  publish" (old files at `orig/sci/`). Update `sci.json` `len`.
