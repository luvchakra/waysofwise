# The Ways of English (Rumi, Bittu, Myna Ma'am at Shabdpur Junction)

Read [../episodes.md](../episodes.md) first. Kit: `production/eng/framework/` (`README.md`). List: `eng.json`, ids
`eng01`..., R2 `eng/<id>.mp4`. School English as stories, 3 seasons of 10 planned.

## Rules
- Cold open → cliffhanger → intro → story. Narration: `production/eng/framework/narration/scripts.py` (source of
  truth; writes `engNN.json`). Narrator ids `nr1..` (never `n`, that is Nanu). Cliffhanger = Myna Ma'am offscreen
  line `m0`. Last narrator line speaks to the child, before the try-at-home line.
- Narrator voice `bm_fable`. Hindi words: shared lexicon + per-voice edge respellings; American/British Kokoro get an
  English r for the Hindi tap (`names.py`). Ear-check with `production/hindi/earcheck.py` (workflow "Hindi ear-check").
- **Episode 11 on (Intermediate and Advanced)** use `eng/kit.py` and ElevenLabs voices (`eng/eleven.py`):
  - Website length about 5:00 to 5:30, close to Basic (5:35 to 5:44); pauses are 1.25 times wider in the full version. Scenes made with `more(...)` are only in the website video;
    `ENG_REEL=1` leaves them out, which gives the download copy of at most 2:59 (R2 `reel/eng/<id>.mp4`). So the scenes
    made with `scene(...)` must tell a whole story by themselves.
  - Voices: `eleven_manifest.py <batch> eng11 ...` lists only the lines still missing, one take per role; make each take
    **once**, then `eleven_cut.py align` and `cut`. Lines live in `eleven/mp3/`: never regenerate one, never change the
    words of a line that is recorded. Use a new batch name each time (cuts of older batches were fixed by hand). Pushing
    new lines runs "English voice check", which hears every line and compares it with its caption.
  - Cost: about 0.5 credit a character, about 1,450 credits for a full episode.
- Voice filters run at 44.1 kHz (Myna Ma'am whine fix, PR 152).
- Render: `render/eng-*` → "Series re-render"; publish after OK via `publish/eng-*` → "English publish".
  The site PR adds `img/eng/<id>.webp` **and** `.jpg` (540x960, from the render's `poster.jpg`); link previews use the `.jpg`.
