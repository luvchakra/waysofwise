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

## Intermediate and Advanced (mon11 to mon30, made 2026-12-23)
- Full length, as long as Basic (Kunal: "don't compromise on episodes length"): 4:10 to 5:02. Titles are the plan in `money.html`.
- A story file is mostly story: `mon/lesson.py` (lines with a mood each, `scene`, `cliffhanger`, `paheli`, `wakes`, `teach`,
  `finish`) works out who looks where, faces, arms and places. `mon/figs.py` draws the money boards (bars, bills, cards,
  dots, flows); `mon/town.py` has the road, toy shop, park, shop front and more things to hold.
- Look before paying for voices: `python3 preview.py mon11` gives pictures of every shot, the scene check, the length and
  the letters ElevenLabs will charge for. `PREVIEW_VOICES=1` does the same with the recorded voices.
- Sums are round and worked out in the story file's first lines. Real rates are only ever said to be examples.
- Continuity: if somebody holds the gullak, take it off the shelf (`gullak_on=False`). After mon30 the old one is broken and
  the children's own gullak is yellow (`newgullak`, `gullak_col`).
- A Reel copy that is too long first leaves out the riddle: `paheli(..., reel=False)`.
- Look at the left and right edges of wide outdoor shots in the finished render: a place must be drawn well past the
  picture (from -400 to W + 400), or a black gap shows beside the buildings. `kamal._flats` now draws a hedge there.

## Voices (ElevenLabs, from mon02)
- Whole levels, the cheapest way: `eleven_takes.py` plans one long take per voice, "Money voices" (push `voices/mon-*`) hears
  every word, `eleven_cut.py` cuts the lines, and the same workflow listens to every cut line (`eleven/listen.txt`) for
  `eleven_cut.py --check`. Edges it can't find go in `eleven/cuts.json`. Raw takes are never made twice.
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
- A whole batch of new episodes: "Money publish" works for them too (at most 5 ids a branch), then the `mon.json` PR, then
  start `hls.yml` and `fulltext.yml` with `only=<ids>`.
- Publish a new episode: branch `media/<id>` from main with `upload/mon/<id>.mp4` (captions copy), `upload/clean/mon/<id>.mp4`,
  `upload/reel/mon/<id>.mp4` (upload-media.yml; HLS and Full text follow by themselves), delete the branch, then
  a PR with the `mon.json` entry (`added`, no `flag`) and `img/mon/<id>.webp` + `.jpg` (540x960, from `_poster.jpg`).
