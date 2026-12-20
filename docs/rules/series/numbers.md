# The Ways of Numbers (Noor, Babloo, Gilli the squirrel, Shunya the talking zero)

Read [../episodes.md](../episodes.md) first. Kit: `production/num/framework/` (`RENDER-NOTES.md`). List: `num.json`,
ids `num01`..., R2 `num/<id>.mp4`. School maths at Dadi's Ek Number Kirana Store.

## Rules
- Cold open → cliffhanger → intro → story. **Series intro** (Kunal 2026-12-19: "add an intro with proper cliffhanger
  before the intro, in intro keep all the main characters, once intro is decided use it for all numbers episodes"):
  `num/intro.py` `series_intro(EP)` is the episode's 'title' shot in EVERY Numbers episode (7 s: Shunya, Babloo, Noor,
  Dadi and Gilli pop in, "The Ways of Numbers / Shunya se shuru!", then "Episode N" and the title; ElevenLabs jingle
  `eleven/music/num_intro.mp3`). Never draw a per-episode title shot again. The **cliffhanger** shot right before it
  ends on an open question with stakes (a customer is waiting, Dadi is coming...), a 'tension' cue and a gulp, not on
  a joke. Shunya's snarky line, if any, goes before it as a site-only 'tease' shot (`reel=False`). Narration script: `production/num/narration/num01.md` +
  `num01-narration.json` (intro idea "Shunya se shuru" suggested; awaiting Kunal).
- **Audio check** (`num/audiocheck.py`) stops any render with a whine, too much energy above 11 kHz, or clipping.
  It skips silent 10 s windows (an end card). A line's last "s" alone in a quiet sum-wait window can still trip it:
  move the episode's timing a little (e.g. a shorter `pre` on the first shot) rather than loosening the check.
  Never turn it off for an upload. Voice filters run after resampling to 44.1 kHz (Gilli whine, 2026-12-15).
- Render: `render/num-*` → "Series re-render"; publish via `publish/num-*` → "Numbers publish".
- **ElevenLabs** from episode 2 on (`EP.tts = 'eleven'`): voices in `production/num/framework/eleven/voices.json`
  (narrator Niharika, Babloo Piku, Noor Gudiya, Dadi the Aai clone, Gilli VALF, Shunya the filmi-uncle voice; Kunal may
  swap any), lines cached in `eleven/mp3/` (`eleven_manifest.py <ids>` lists what is missing). Music: the shared
  ElevenLabs cues in `production/sci/framework/eleven/music/` (`num/score.py` CUE_ALIAS), once per mood change.
- **Sums for the child to solve** (Kunal 2026-12-19): every episode has contextual sums from the story (Maths Mela).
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
