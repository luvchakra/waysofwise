# The Ways of Whisker (Whisker, Tiger and friends)

Read [../episodes.md](../episodes.md) first. Kit: `production/whisker/` (start with `README.md`,
`framework/SERIES-RULES.md`, `SAFE-ZONES.md`). List: `episodes.json` (ids `ep01`...; seasons of 12, S4E1 = ep37).
Hindi for Season 1 lives at R2 `hi/` (rule below).

## Rules
- **Science series rules apply to remakes and new episodes** (the founder, 2026-12-19). Episodes opt in with
  `Episode(..., rules=True)`; every other episode renders exactly as before. See `framework/SERIES-RULES.md`.
- Cold open → cliffhanger → **puddle-moon intro** (`framework/series/intro.mp4`, 5.5 s) → title.
- **Remakes use ElevenLabs voices** (the founder, 2026-12-22, on S1 ep 1 and 2: the voiceover "has a lot of noise and feels
  like people are speaking from very far"). `Episode(..., rules=True, tts='eleven')`, cast in `framework/eleven/voices.json`,
  steps in `framework/SERIES-RULES.md`. Episodes that are not being remade keep their voices.
- **Whisker is Tiger's big brother** (the founder, 2026-12-22). Both are emotionally intelligent: they hear each other, say how
  they really feel and talk heart to heart, and both also talk to the children watching. Whisker asks, listens and tells
  his own story; Tiger finds the answer himself. It is a story, never a message with characters around it.
- **S1 ep 1 and 2 remakes are approved** (the founder, 2026-12-22: "go live with the first 2 episodes"). The old Hindi audio does
  not match a rewritten story, so a remade episode drops its `langs` in `episodes.json` until Hindi is redone.
- **Hindi voices for Season 1 only** (the founder, 2026-12-23: "re-record the Hindi narration and Hindi voiceovers only for season one,
  not for other seasons, and give that option to toggle to Hindi", "no need to change the actual fonts or the text on the
  screen. It can remain English"). Rewritten Hindi script in `framework/hi/season1.txt`: everyday spoken Hindi, the way a
  warm older brother or a storyteller talks to a small child, not a word-for-word translation. ElevenLabs voices in
  `framework/eleven/voices-hi.json`. Captions, title and cards stay English, so `langs.hi` in `episodes.json` has only a
  `name` (no `vtt`, `title` or `nugget`). All 12 episodes have it.
  When a Season 1 story line changes, change its Hindi line too, or the Hindi render stops.
- **The rest of the series is remade the same way as S1 ep 1 and 2, and published directly** (the founder, 2026-12-22: "follow same
  what you did for the first 2 videos", "directly push them live, no need to ask"). Season by season: Season 1 first, then
  Season 2 (the founder, 2026-12-22: "okay start working on season 2, create all the videos"). Seasons 3 and 4 (the founder, 2026-12-22: "check if 3 and 4 done, if not then do it").
- The founder's notes on the S4E1 remake (2026-12-19), for every remake: **slower pace on the website version; Tiger
  expresses his feelings and connects with the children, heart to heart; Whisker's suggestions heartfelt, not
  preachy; clean sound, remove unnecessary code or filters.**
- Website version may run longer (up to 5:30); **admin-download Reel copy ≤ 2:59** (`WHISKER_REEL=1`; R2 `reel/`).
- Narration scripts: `production/whisker/narration/epNN.json` (last line to the child, "little one").
- Captions max 2 lines in rules episodes (older episodes sit in the top slot, up to 4 lines, accepted as is).
  Words inside x 160-920 for tall phones.
- Hindi words through `whisker/hindi.py` + the shared lexicon (respellings ear-checked: Megh "Mayg", Chhotu "Chotu",
  Mithu "Mittu").

- **Titles are fun, never preachy** (the founder, 2026-12-22: "such titles are very preachy ... something that little kids will get
  excited with ... makes them curious"). A question, a funny moment or a small mystery from the story, about 7 words at
  most, no moral and no big abstract words. The line under it (`nugget`) is a playful whisper to the child, not a lesson.
  Write a few options and pick the one a small child would tap. A sad story gets a soft, gentle title. All picks and
  runners-up: `production/whisker/docs/titles.md`. Title and nugget are also drawn into the video, so `episodes.json` and the
  story file must say the same words before a render.
- **Covers are pictures, with no story lines on them** (the founder said yes to new covers for seasons 1 and 2, 2026-12-22 and 23). A remade episode
  gets a new cover from its new story: add the moment and the crop to `production/whisker/framework/covers.py` and run it.
  A funny or mysterious moment that fits the title and doesn't give the ending away, characters in the lower part. Always a
  new file name (`img/epNN-v2.webp` + `.jpg`), because the installed app keeps every picture it has already seen.

## Render and publish
- Render: push branch `render/whisker-<name>` → workflow "Whisker series-rules render" renders ids in
  `framework/rules-episodes.txt`, puts the videos in R2 `rerender/whisker/` and commits only the poster and timing back.
- Publish straight after the render (no review step unless the founder asks): push `publish/whisker-*` with the same ids
  (a commit without `[skip ci]` on top) → `whisker-rules-publish.yml` (old file kept at `orig/`,
  Reel copy made). Update `episodes.json` `len`.
- A publish run takes about 8 minutes per episode and stops at 60, so push **at most 5 episodes per publish branch** (two
  branches queue one after the other). Merge the `episodes.json` change (`len`, no `langs`) as the publish starts.
- **Hindi**: lines `hi ep01` in `rules-episodes.txt` render and publish the Hindi copy (the publish branch must carry `episodes.json` with their `langs`) (R2 `rerender/whisker/hi-ep01.mp4`, then `hi/`, `reel/hi/`
  and its streaming copy). Merge the `langs` entry only after that publish is green, because it switches the button on.
