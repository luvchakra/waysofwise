# "How Nature Built It" (a season of short films in The Ways of Science)

About two minutes, one narrator, one animal built problem by problem. First one: the gecko (for review, not published).

- **Voice (Kunal, 2026-12-23): Heart, acted, with a bit of a smile.** One narrator, no character voices, no ElevenLabs credits.
  Kokoro makes Heart but cannot act, so `act.py` lets Chatterbox speak in her sound from a short cheerful clip (`ref_smile.wav`).
- **Tone:** excited and curious, talking to the child who is watching. Each line starts with a mood (`[excited]`, `[curious]`,
  `[warm]`, `[hush]`). Ask the child questions and leave a pause to answer.
- Record: push a change to `script_<animal>.py`; the workflow "Nature narrator" commits the lines to `voice/<animal>/` with a
  `report.txt` (words heard, mood, pitch). `ONLY` in the workflow names beats to make again. Don't push to the branch while it runs.
- Very short lines ("Snap!") come out garbled alone: put their beat in `JOIN`, so it is said in one breath and then cut.
- Build: `python3 narrate.py OUT`, then `python3 movie.py OUT video` (about 3 minutes on 4 cores) writes `OUT/gecko.mp4`.
  Look at frames first: `python3 movie.py OUT still 10 25.5 40`. Needs pycairo, opencv, soundfile and the Baloo 2 font.
- `script_gecko.py` words and pauses (`TITLE` = the title card), `gecko_cast.py` characters, `clay.py` the clay look, `movie.py` scenes and sound.
