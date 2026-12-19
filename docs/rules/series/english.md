# The Ways of English (Rumi, Bittu, Myna Ma'am at Shabdpur Junction)

Read [../episodes.md](../episodes.md) first. Kit: `production/eng/framework/` (`README.md`). List: `eng.json`, ids
`eng01`..., R2 `eng/<id>.mp4`. School English as stories, 3 seasons of 10 planned.

## Rules
- Cold open → cliffhanger → intro → story. Narration: `production/eng/framework/narration/scripts.py` (source of
  truth; writes `engNN.json`). Narrator ids `nr1..` (never `n`, that is Nanu). Cliffhanger = Myna Ma'am offscreen
  line `m0`. Last narrator line speaks to the child, before the try-at-home line.
- Narrator voice `bm_fable`. Hindi words: shared lexicon + per-voice edge respellings; American/British Kokoro get an
  English r for the Hindi tap (`names.py`). Ear-check with `production/hindi/earcheck.py` (workflow "Hindi ear-check").
- Voice filters run at 44.1 kHz (Myna Ma'am whine fix, PR 152).
- Render: `render/eng-*` → "Series re-render"; publish after OK via `publish/eng-*` → "English publish".
