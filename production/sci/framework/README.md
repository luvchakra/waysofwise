# The Ways of Science: render framework

Mili, Gappu, Chipku the gecko and Dabba the cardboard robot. Episodes are Python stories in `stories/`.

    bash ci_setup.sh                                   # packages, voice model, fonts (once)
    python3 tools/smoke.py stories/sci01_dabba.py      # quick check, no drawing
    python3 make.py stories/sci01_dabba.py voices      # record every line
    python3 make.py stories/sci01_dabba.py sheet       # one frame per shot -> out/sci01/sheet.jpg
    python3 make.py stories/sci01_dabba.py part 0,1,2,3 4   # render 4 pieces in parallel, with and without text
    python3 make.py stories/sci01_dabba.py join 4      # out/sci01/sci01.mp4, out/sci01-clean/sci01.mp4, poster

Upload with `.github/workflows/upload-media.yml` (upload/sci/<id>.mp4 and upload/clean/sci/<id>.mp4 on a media/<id> branch),
then list the episode in `sci.json` with its poster in `img/sci/`.

## Season 1 (episodes 2 to 10)

Scripts for the whole season are in `../SEASON1.md`; each story file lines up with one chapter of the
Class 6 science book. Episodes 2 to 10 use two helper modules:

- `sci/kit.py`: `bind(EP)` once, then short helpers for the cast (`mili()`, `gappu()`, `dabba()`, `aai()`,
  `chipku()`), the close-ups (`mili_t`, `gappu_t`), and the shots every episode repeats (`screen`, `checks`,
  `diary`, `words`, `school`, `end`). `T('line')`, `after('line')` and `at('line', 0.4)` give times from voice lines.
- `sci/extras.py`: the extra sets (`table`, `garden`, `nightsky`), props (magnets, rulers, glass, thermometer,
  chhalni, soop, leaves, moon phases and more), hold poses and diary doodles.

Episode 10 is the last of the season, so it gets the closing card ("End of Basic"); `EP.season_next` sets its last line, with `{n}` as the next level's name.
New Hindi words go in `production/hindi/lexicon.json`.
