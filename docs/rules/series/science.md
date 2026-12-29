# The Ways of Science (Mili, Gappu, Chipku the gecko, Dabba the robot)

Read [../episodes.md](../episodes.md) first. **This series sets the template the other series copy.** Kit:
`production/sci/framework/` (`README.md`, `eleven/README.md`), stories in `production/sci/SEASON1.md`, narration in
`production/sci/narration/`. List: `sci.json`, ids `sci01`..., R2 `sci/<id>.mp4`, posters `img/sci/`.
School science as stories, one per NCERT *Curiosity* chapter: Basic = Class 6 (`sci01`-`10`), Intermediate = Class 7
(`sci11`-`20`, scripts in `production/sci/INTERMEDIATE.md`), Advanced = Class 8 (`sci21`-`30`, scripts in
`production/sci/ADVANCED.md`). In `sci.json`, `n` starts
again at 1 in each level and `season` is 1, 2 or 3. Class 7's Adolescence chapter is left out (young audience).

Its seasons are called Basic, Intermediate and Advanced (see [../site.md](../site.md)).

## Rules (the founder, 2026-12-19, built into the engine)
- **Cold open → cliffhanger → 5.5 s series intro** (`eleven/intro.mp4`) → story. `intro_slot` must follow a shot
  named `cliffhanger` with lines; the build refuses anything else.
- **ElevenLabs voices** (`eleven/voices.json`): Mili = Gudiya, Gappu = Piku, Aai = option 3 clone, Dabba = B3,
  Chipku = D1, narrator = Niharika. Lines cached in `eleven/mp3/`; the render stops if a line is missing.
  New episode: `python3 eleven_manifest.py sciNN` → make the lines through the connector → exact paths. Credits: minimise.
- Music: recorded cues in `eleven/music/` play once at a mood change, then silence. Stings for fun.
- **Big lists on boards** (`EP.board`). "Why Diary" with "Why ..." questions (not "Kyun"). 
- Hindi words to ElevenLabs in Devanagari (`sci/eleven.py` hindi_say), Roman captions.
- `sci/autoframe.py` keeps characters in the safe zone and below boards. Max 5:30; voices speed to 1.1x if longer.
- S1 E2-E10 are public. Their flag `sci-season1` was on from 2026-12-19 and left the list on 2026-12-27: each page asked the database about it. New episodes get no flag unless the founder asks (2026-12-19).
- Re-renders of existing Science episodes may go straight to the site (2026-12-19 08:42).

- **From Intermediate on, build stories with `sci/kit2.py`** (short shot helpers on top of `kit.py`, plus props in
  `sci/props2.py`, `props3.py` and `props4.py`). Every episode uses the same recorded
  catchphrases (`kit2.COMMON`: "Wonder Words!", "Ding. Fact loaded.", "Try it at home!", Chipku's sign-off), so they are
  paid for once. Reuse the recorded music; don't buy new cues.
- **Full length only** (the founder, 2026-12-23: "don't shrink the episodes", "don't compromise on episodes length"). Every
  episode is as long as Basic, 5:20 to 5:30, about 3,000 characters of speech. Never shorten a story to save credits and
  never publish a short version: wait for credits instead. Check with `python3 tools/length.py stories/sciNN_*.py`.
- Look before you voice: `python3 tools/preview.py stories/sciNN_*.py out.jpg` draws a contact sheet with guessed voice
  lengths, and `production/tools/scene_check.py --estimate sci ...` finds covered faces. Fix the pictures and words
  first, because a changed line has to be paid for again.

## How Nature Built It (season 4, `sci31` on)
Short films (about 2 minutes), one animal built problem by problem. Kit and steps: `production/sci/shorts/README.md`. The founder, 2026-12-23:
- Name: "How Nature Built It" (more "How ..." seasons may follow). **Only a narrator, no character voices.**
- **Voice: Heart, acted, with a bit of a smile** ("i like heart, but bring a bit of smile in the voice"): excited, curious, talking
  to the child who is watching. Made free on GitHub Actions, **not ElevenLabs**. Plain Kokoro was turned down, because it can't act.
- Same rules as every episode: cold open, cliffhanger, series intro, story, questions to the child, heart-to-heart ending.

## Render and publish
- Render: push `render/sci-*` (ids in `episodes.txt`) → "Series re-render". Publish: `publish/sci-*` → "Science
  publish" (old files at `orig/sci/`). Update `sci.json` `len`.
