# The Ways of Numbers (Noor, Babloo, Gilli the squirrel, Shunya the talking zero)

Read [../episodes.md](../episodes.md) first. Kit: `production/num/framework/` (`RENDER-NOTES.md`). List: `num.json`,
ids `num01`..., R2 `num/<id>.mp4`. School maths at Dadi's Ek Number Kirana Store.

## Rules
- Cold open → cliffhanger → intro → story. **Series intro** (the founder 2026-12-19: "add an intro with proper cliffhanger
  before the intro, in intro keep all the main characters, once intro is decided use it for all numbers episodes"):
  `num/intro.py` `series_intro(EP)` is the episode's 'title' shot in EVERY Numbers episode (7 s: Shunya, Babloo, Noor,
  Dadi and Gilli pop in, "The Ways of Numbers / Shunya se shuru!", then "Episode N" and the title; ElevenLabs jingle
  `eleven/music/num_intro.mp3`). Never draw a per-episode title shot again. The **cliffhanger** shot right before it
  ends on an open question with stakes (a customer is waiting, Dadi is coming...), a 'tension' cue and a gulp, not on
  a joke. Shunya's snarky line, if any, goes before it as a site-only 'tease' shot (`reel=False`). Narration script: `production/num/narration/num01.md` +
  `num01-narration.json` (intro idea "Shunya se shuru" suggested; awaiting the founder).
- **Audio check** (`num/audiocheck.py`) stops any render with a whine, too much energy above 11 kHz, or clipping.
  It skips silent 10 s windows (an end card). A line's last "s" alone in a quiet sum-wait window can still trip it:
  move the episode's timing a little (e.g. a shorter `pre` on the first shot) rather than loosening the check.
  Never turn it off for an upload. Voice filters run after resampling to 44.1 kHz (Gilli whine, 2026-12-15).
- Render: `render/num-*` → "Series re-render"; publish via `publish/num-*` → "Numbers publish".
- **ElevenLabs** from episode 2 on (`EP.tts = 'eleven'`): voices in `production/num/framework/eleven/voices.json`
  (narrator Niharika, Babloo Piku, Noor Gudiya, Dadi the Aai clone, Gilli VALF, Shunya the filmi-uncle voice; the founder may
  swap any), lines cached in `eleven/mp3/` (`eleven_manifest.py <ids>` lists what is missing). Music: the shared
  ElevenLabs cues in `production/sci/framework/eleven/music/` (`num/score.py` CUE_ALIAS), once per mood change.
- **Sums for the child to solve** (the founder 2026-12-19): every episode has contextual sums from the story (Maths Mela).
  `num/quiz.py` `quiz(EP, n, ...)`: the narrator reads the sum and the A/B/C choices on a sum card, then **10 seconds
  "Waiting for your answer..."** with a countdown, then the right choice turns green and the story goes on. The video
  itself always waits (so the downloaded Reel shows the wait). **On the website** the child taps a choice
  (`quiz.js`, timings in the episode's `"quiz"` list in `num.json`, written by make.py to `out/<id>/quiz.json`): the
  video jumps to the answer at once and says right or wrong; right gets applause and confetti.
- **Reel copy** (admin downloads, at most 2:59): `NUM_REEL=1` drops shots marked `reel=False` and lines not in
  `reel_lines=[...]`, and sums read their short `reel_line`. Series re-render makes it as a third job and uploads
  `rerender/reel/num/<id>.mp4`; Numbers publish copies it to `reel/num/<id>.mp4`.
- **Safe zones**: `num/autoframe.py` (from the Science kit) re-frames shop shots so everyone stays inside
  `production/safe-zones.json` key_content; the sum cards are never re-framed (the website's tap targets sit on them).

## Intermediate and Advanced (num11 to num30, made 2026-12-23)
- Written with **`num/lesson.py`**, not shot by shot: `episode()`, `lines()` (each line has a mood, and faces, arms and
  eyes follow it), `scene()` for the story, `cliffhanger()` (adds the series intro), `teach()` for a maths picture with
  a line of working under it, `sum_()` for a sum, `finish()` for the ending. New maths pictures go in `num/figs.py`.
- Look before you pay: `python3 preview.py num11` makes one frame per shot, runs the scene check and counts the letters
  to be voiced, with no voices made.
- **Save ElevenLabs credits** (the founder, 2026-12-23: "Try and optimize 11 labs credit consumption"): about 1,900
  letters an episode (about 1,000 credits), "Is it A, B, or C?" is one recording shared by every sum, the intro, cues and
  stings are reused, and a mood tag is sent to the voice only where the line needs it. A whole level is recorded in
  about ten long takes, one voice per take (`eleven_takes.py`), then the "Numbers voices" workflow (push `voices/num-*`)
  writes down when each word is said, `eleven_cut.py` cuts the lines and `eleven_cut.py --check` compares every cut
  line with its caption. Never make a take twice.
- **Never make an episode shorter to save credits** (the founder, 2026-12-23: "don't shrink the episodes", "don't compromise
  on episodes length"): 4:35 to 5:26 on the website, like Basic. The extra scenes are `reel=False`, so the Reel copy
  stays under 2:59. The website pauses on a maths picture cost nothing.
- Each episode has four sums (three in the Reel copy) and names its school-book chapter on the last card. Advanced goes up to Class 11 ideas
  (sine, limits, infinity), always told as a story in the lane.
- Ananta (the infinity sign, Shunya's big sister) appears only in num30, the last episode of the series.

## Sunday Stories (num31 on, from 2026-12-29)
- The founder, 2026-12-29: one new episode a week in each series. The three levels are complete, so new Numbers stories go in a fourth one,
  "Sunday Stories" (`"season": 4`; the name is Claude's pick). Same kit, length and four sums as Intermediate; ages 4 and up.
