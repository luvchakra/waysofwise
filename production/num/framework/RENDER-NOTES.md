# The Ways of Numbers: render notes

## Render an episode

```
bash ci_setup.sh                                          # packages, Kokoro model, fonts (once per machine)
python3 make.py stories/num01_shunya.py voices            # every line voiced and checked (see Audio check)
python3 make.py stories/num01_shunya.py sheet             # one frame per shot -> out/num01/sheet.jpg
python3 make.py stories/num01_shunya.py part 0,1,2,3 4    # all 4 pieces, captioned and clean copies at once
python3 make.py stories/num01_shunya.py join 4            # soundtrack (checked) + pieces -> out/num01/num01.mp4, out/num01-clean/num01.mp4
python3 -m num.audiocheck out/num01/num01.mp4 out/num01-clean/num01.mp4   # check the finished files once more
```

Edge voices (the children and Gilli) need speech.platform.bing.com. Behind the session proxy the kit uses
`~/.ccr/ca-bundle.crt` on its own. Install `praat-parselmouth` (ci_setup.sh does): without it lines are voiced with
no intonation and print "intonation skipped".

## Audio check (num/audiocheck.py)

Every render now stops with `AudioCheckFailed` instead of making a video when:

- a voice line, as it is made, or any 10 seconds of the finished soundtrack has a **steady tone above 5 kHz**
  (a whine: a narrow line far above the sound around it, lasting 0.3 s or more), or
- more than **3% of the energy is above 11 kHz** (clean speech and the score stay far below 1%), or
- a voice line clips.

A failed line is never written to the voice cache. `python3 -m num.audiocheck <file.wav|file.mp4> ...` checks any
finished file and prints where it fails. `NUM_AUDIO_CHECK=0` turns the check off, only to look at a broken render,
never for an upload.

### Why (2026-12-15)

Episode 1 went live with a loud whine near 12 kHz on every Gilli line, which Kunal heard as a screech in the
background that came and went. Gilli's voice ends its filter chain with `lowpass=f=12000`, and the filters ran on the
edge-tts MP3 at its own 24 kHz rate, where 12 kHz is the very top. A lowpass at that point is unstable and filled each
line with a full-level 12 kHz tone (up to a third of the soundtrack's energy in those scenes). Every filter now runs
after resampling to 44.1 kHz (`num/voices.py`, `_phrase`), so any EQ value is safe, and `CLEAN = 5` threw away the
old cached lines. The fixed episode is 6 seconds shorter, because the whine had also kept silence on the ends of
Gilli's lines.

The English kit had the same filter on Myna Ma'am and was fixed the same day (PR #152). `voices._safe_eq` also keeps
every filter frequency below 0.48x the rate it runs at, so a future slip can't ring at the edge either. Any kit
copied from this one should keep both: filters at 44.1 kHz, and the audio check.

## Upload and replace

- A new episode: push a `media/<id>` branch with `upload/num/<id>.mp4` and `upload/clean/num/<id>.mp4`
  ("Upload media to R2"). It never overwrites a live file.
- A fixed episode: upload under `upload/rerender/num/<id>.mp4` and `upload/rerender/clean/num/<id>.mp4` on a
  `media/` branch, put the id in `production/num/framework/rerender/episodes.txt` and push a `publish/num-<anything>`
  branch ("Numbers publish", same as English and Science). The old files stay at `orig/num/` and `orig/clean/num/`. Then update `len` in `num.json`
  if the length changed, and run "Adaptive streaming" and "Full text videos" for the id so their copies follow.
- Never read, type or use the R2 keys: they live only as GitHub secrets.

## Episodes 2 on: ElevenLabs, sums, Reel copy (2026-12-19)
- `EP.tts = 'eleven'` in a story: every line is an ElevenLabs mp3 from `eleven/mp3/` (cached by hash of voice + text,
  `num/eleven.py`). A missing line stops the render. `python3 eleven_manifest.py num06` writes `eleven/lines-num06.json`
  (voice_id, text, file) for the connector; download each result to its `file`. Music: the shared ElevenLabs cues.
- Shared staging: `num/staging.py` (places in the shop, cast helpers, `timers(EP)`). Safe zones: `num/autoframe.py`.
- Sums: `from num.quiz import quiz` then `quiz(EP, 1, 'nr3', q='...', opts=['..','..','..'], ans=1, pic=[...],
  reel_line='nr3r')` adds shots q1 (narrator reads it), q1_wait (10 s countdown, "Waiting for your answer...") and
  q1_show (the right choice turns green). `python3 make.py stories/<story>.py quiz` writes `out/<id>/quiz.json`; copy
  its `quiz` list into the episode in `num.json` so the website can take taps.
- Sum-card pictures (`num/quiz.py` PICS, 2026-12-20, eps 6-10): besides peanuts, toffees, laddoos etc. there are
  `('shape', n, 'triangle'|'square'|'rectangle'|'circle')` (add `.dots` to mark the corners), `samosa`, `ruler`
  (arg = its label, e.g. '1m', '50 cm'), `foot`, `clock` (arg 'H:MM'), `flower` (arg colour 'r'/'y'/'p'), `diya`,
  `tally` (arg 1-5 marks). Characters can `hold=` laddoo, samosa, ruler, clock, flower or diya, and the shop/lane
  props include `clock` (kw hm='2:20'), `diya` and `flower` (kw col).
- Reel copy (2:59): `NUM_REEL=1 python3 make.py stories/<story>.py reel 4` → `out/<id>-reel/`. Shots with
  `reel=False` are left out, `reel_lines=[...]` keeps only those lines; the build stops if it is still over 2:59.

## Series intro and cliffhanger (2026-12-19)
- Every episode ends its cold open with a `cliffhanger` shot (an open question with stakes, `music='tension'`, a gulp)
  and then calls `series_intro(EP)` from `num/intro.py` instead of drawing its own title shot. The intro is 7 s on its
  own 'intro' set (sunburst + drifting digits), all five characters pop in, then "The Ways of Numbers", "Shunya se
  shuru!" and the episode's number and title. Music cue `num_intro` (`eleven/music/num_intro.mp3`), also in episode 1.
- The intro set is in autoframe's NO_ACTOR_SETS: its places are fixed inside key_content (scene_check passes).
- An older snarky Shunya line before the cliffhanger stays as a site-only `tease` shot (`reel=False`).

## lesson.py, figs.py, preview.py and long takes (2026-12-23, num11 to num30)
- A story is about 60 lines: see `stories/num11_belowzero.py`. Keep its comment line `id='numNN', tts='eleven'`: the
  "Series re-render" workflow finds the story file by those words.
- `teach(EP, name, ids, [(line, share of the line, (figure, {params}) or None, 'working' or None), ...], who)`: at that
  moment the picture and/or the working changes. `''` as working clears it. `slow=` in a figure's params stretches its
  drawing (num28's wave).
- Figures (`num/figs.py` FIGS): numline, tracks, grid, cups, strips, bars, stairs, garden, angle, triangle, right_tri,
  square, halves, chess, balance, coins, plane, sight, wheel, words. Sum-card pictures added: tri, rect, angle, box, ht, cup, ball.
- `scene(..., lift={'gilli': (y, scale)})` puts someone up high; `props=[('bigwheel', x, y, scale)]` and friends stand
  behind the people.
- Voices: `python3 eleven_takes.py <batch> num11 ...` -> `eleven/takes-<batch>.json`; make each take once through the
  connector; put the mp3s in `eleven/takes/` on a `voices/num-*` branch (they are not merged); copy the `eleven/heard/`
  results back; `python3 eleven_cut.py <batch> <takes folder>`; then `eleven/listen.txt` with the batch name on the
  `voices/` branch hears the cut lines, and `python3 eleven_cut.py --check <batch>` lists what differs from the captions.
