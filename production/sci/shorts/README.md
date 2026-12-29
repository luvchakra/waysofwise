# "How Nature Built It" (a season of short films in The Ways of Science)

About two minutes, one narrator, one animal built problem by problem. Science season 4, ids sci31 on: gecko, camel, giraffe, owl, you, elephant, penguin, woodpecker, spider, dolphin, tortoise.

- **Voice (the founder, 2026-12-23): Heart, acted, with a bit of a smile.** One narrator, no character voices, no ElevenLabs credits.
  Kokoro makes Heart but cannot act, so `act.py` lets Chatterbox speak in her sound from a short cheerful clip (`ref_smile.wav`).
- **Tone:** excited and curious, talking to the child who is watching. Each line starts with a mood (`[excited]`, `[curious]`,
  `[warm]`, `[hush]`). Ask the child questions and leave a pause to answer.
- Record: write `<episode> all` (or `<episode> beat,beat` to make some lines again) in `record.txt` and push it to a `voices/<name>` branch. The
  workflow "Nature narrator" commits the lines to `voice/<episode>/` with a `report.txt` (words heard, mood, pitch). Merge that branch into yours before you go on.
- Very short lines ("Snap!") come out garbled alone: put their beat in `JOIN`, so it is said in one breath and then cut.
- Look first: `python3 narrate.py NAME OUT`, then `python3 make.py NAME OUT still 10 25.5 40` (all modes in `make.py`). Needs pycairo,
  opencv, soundfile and the font `Baloo2.ttf` (SIL Open Font License; copy it to `~/.fonts`).
- Render: name the films in `render.txt` and push a branch `render/nature-<anything>` ("Nature render" puts both versions, with and
  without captions, in R2 under `rerender/`). Then "Science publish" makes them live, like every Science episode.
- `script_<name>.py` words and pauses (`TITLE` = the title card), `movie_<name>.py` scenes and sound, `<name>_cast.py` characters,
  `clay.py` the clay look, `kit.py` everything the films share.
