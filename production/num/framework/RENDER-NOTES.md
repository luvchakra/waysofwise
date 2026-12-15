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
