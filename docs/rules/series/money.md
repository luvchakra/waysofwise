# The Ways of Money (Chavanni the 25-paise coin, Ira and Monty)

Read [../episodes.md](../episodes.md) first. Kit: `production/mon/framework/` (copied from Numbers; keep its audio
check and 44.1 kHz filters). List: `mon.json`, ids `mon01`..., R2 `mon/<id>.mp4`, `clean/mon/<id>.mp4`,
`reel/mon/<id>.mp4`. Money and personal finance as stories (finance Olympiads, school books); Chavanni lives in
Nani's gullak. Season 1 (Classes 1 to 5) titles are in `money.html` (`plan`); keep them in step with `mon.json`.

## Rules
- Cold open → cliffhanger → series intro (`mon/intro.py`) → story. Story order after the intro: Paise ki Paheli
  (Ira's riddle on the fridge), the gullak rattles and Chavanni rolls out, "sikka uchhalo", Chavanni's picture
  board, the twist, heart to heart (storybook narrator), Money Words, Try it at home, end card at the haat.
  The helpers for these are in `mon/staging.py`.
- Kid friendly, school-book topics only (Kunal, 2026-12-15). Round example numbers, checked on the day and said
  with "about" when they move (the dollar rate in mon07).
- End card: "Find this in your Olympiad and school books", one or two Olympiad lines and a school line where there
  is one (`quotes=` in the story).
- Full episode ≤ 5:30 (`MAX_TOTAL`); the Reel copy (`MON_REEL=1`) must be ≤ 2:58: each story ends with a
  `REEL_CUT` / `REEL_LINES` block.
- Crossovers are introduced by the narrator (mon06: Shunya from The Ways of Numbers).

## Voices (ElevenLabs, from mon02)
- `eleven/voices.json`: narrator, chavanni, ira, monty, mumma, papa, dheeru, kulfi, gopal, shunya. mon01 keeps its
  first voices. Model `eleven_v3`, voice_settings stability 0.5, one take per call.
- Cheapest way: one combined take per voice per episode (lines joined by blank lines), cut at the word times the
  status call returns, saved to `eleven/mp3/<role>_<hash>.mp3`; `python3 eleven_manifest.py <id>` must show
  0 lines to make before a render. Lines shared by every episode (the gullak rattle, "sikka uchhalo", the sign-off)
  are already cached; keep their text exactly as it is.

## Render and publish
- Render: push a branch `render/mon-<name>` that changes `production/mon/framework/rerender/episodes.txt` (ids,
  one per line). `.github/workflows/mon-render.yml` runs the caption and Hindi guards, renders captions, clean and
  Reel copies, checks size and the Reel length, and commits `out/<id>_captions|clean|reel|phone.mp4`,
  `_poster.jpg` and `_len.json` back to that branch. Never merge a render branch.
- Remake of a live episode: the render also puts its files at R2 `rerender/...`; push `publish/mon-*` (ids in
  `rerender/episodes.txt`) → "Money publish" (old files kept at `orig/mon/`), then update `mon.json` `len`.
- Publish a new episode: branch `media/<id>` from main with `upload/mon/<id>.mp4` (captions copy), `upload/clean/mon/<id>.mp4`,
  `upload/reel/mon/<id>.mp4` (upload-media.yml; HLS and Full text follow by themselves), delete the branch, then
  a PR with the `mon.json` entry (`added`, no `flag`) and `img/mon/<id>.webp` + `.jpg` (540x960, from `_poster.jpg`).
