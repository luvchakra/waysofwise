# Whisker & Tiger reel framework

Turn a short Whisker story into a vertical 1080x1920 Instagram reel with voices, score, captions and camera moves.
Everything is free and runs in the container: art is drawn by code (pycairo), voices by Kokoro TTS, music by numpy.

## Fast path for a new episode
1. `bash setup.sh` (fresh container only; about a minute).
2. Copy `stories/ep01_mud.py` to `stories/epNN_slug.py`. Change `Episode(...)`, the `EP.lines([...])` script and the `EP.shot(...)` list.
3. `python3 make.py stories/epNN_slug.py sheet`, then look at `out/epNN/sheet.jpg` (one frame per shot). Fix framing.
4. `python3 make.py stories/epNN_slug.py video 4` (about 10 to 12 minutes for 110 s). Run it in the background.
5. Outputs in `out/epNN/`: `epNN_1080.mp4` (Instagram), `epNN_720.mp4` and `poster.jpg` (gallery).
6. Copy the 1080 file to `/mnt/project-files/whisker-reels/`, then add the 720 file, the poster and a row in `EPS` to the gallery artifact (see below).

## Story file cheat sheet
- `Episode(id, title, nugget, nugget_sub, source, tod='dusk'|'sunset'|'morning'|'night', rain=True, sub='top'|'bottom')`
- Lines: `(id, speaker, text)`. Speakers: `narrator`, `whisker`, `tiger`, `bruno`, `mithu` (white calico kitten), `kaalu` (black cat), `megh` (thin grey cat, torn ear, Tiger's friend), `sultan` (fluffy white house cat, blue collar, silver bell; spot SULTAN_WIN puts him at a window on the left wall).
- Shot: `EP.shot(name, lines=[ids], pre=, gap=, post=, dur=, set='alley'|'puddle_top'|'sky', cam=..., actors=[...], music=mood, sfx=[(t, name)], card='Text card', fade=True, **set options)`.
  - The shot named `title` shows the title card. The shot named `end` shows the nugget card.
  - Shot length comes from its voice lines plus pre and post padding, unless `dur=` is given.
- Alley set options: `mud` (0 clear to 1 muddy), `puddle_on`, `tod`, `rain`, `wet`, `glow` (auntie's window), `crow=('land', t)` or `('perch',)`, `rays`, `ripple`, `dim`.
- Puddle top-down options: `faces=('tiger','whisker')`, `face_y`, `mud`, `swirl`, `paw_hits=(t, ...)`, `tiger_eyes`, `crow_on`.
- Spots (`SPOTS[...]`): CARD (Whisker's cardboard), DRUM, PUDDLE, WSIT / TSIT (either side of the puddle), TSTAND, TEA (tea stall), DUSTBIN, SCRAP (scrap pile), BRUNO_SPOT, UNDER_WIN (under the auntie's window), MID, FAR, ENTRY_LEFT, ENTRY_RIGHT, CROW_PERCH.
- Cameras: `fixed(x, y, z)`, `move((x,y,z), (x,y,z), t0, t1, shake=)`, `frame_on(spot, char, pose, zoom)`, `two_shot(a, b, zoom)`, `WIDE`, `FnCam(lambda tl, d: (x, y, z))`.
- Actors: `Actor(char, pose, at=spot, to=spot, move=(t0, t1), then='sit', scale=, **look)`.
  - Poses: `sit`, `curl`, `walk`, `run`, `eat`, `lick`.
  - Look options: `look=(dx, dy)`, `eye`, `eye_open_r` (one eye), `mood='calm'|'alert'`, `brows`, `smile`, `tilt`, `tail`, `fur_spiky`, `head_dx`/`head_dy`, `paw_raise`, `head_lift` (curl), `swagger`/`tail_up` (walk), `face=±1`, `blink=False`, `talk=False`.
  - Mouths move automatically when that character's line plays.
- Props: `props_back=[...]` / `props_front=[...]` on alley shots, each `(name, x, y, scale)` (x/y/scale can be `ease`). Names: cooler, bowl, biscuit, dough, feather, pigeon, drum, dustbin, fish, crate. Spot COOLER is the broken water cooler.
- Animate any value with `ease(a, b)` or `ease(a, b, t0, t1)`, or a `lambda tl, d: ...`.
- **Superstitions music** (the founder, 2026-12-26): recorded situational cues and funny stings, placed per episode in `wos/cuesheet.py` from the
  files in `music/` (list in `music/CUES.md`). `python3 make.py stories/epNN_x.py music` checks the sheet and writes only the sound.
  `remix.py` puts new sound under a finished video without drawing it again. `WOS_MUSIC=synth` gives the old score.
- Old synth music moods (they last until the next change): `intro`, `calm`, `tension`, `reveal`, `playful`, `sad`, `wise`, `finale`, `none`.
- SFX: `splash`, `crow`, `footsteps`, `whoosh`, `tap`, `drips`, `meow`, `thud`, `bell`. Rain ambience follows `rain`.

## Voices (whisker/voices.py)
- Narrator bm_fable; Whisker bm_lewis (deep, +3 dB); Bruno am_fenrir; Sultan bm_daniel (Kokoro, clean dry chain: no reverb, no phase vocoder, levelled).
- CHILD voices (the founder approved 2026-12-12) are real recorded-child voices from free edge-tts (needs a cloud environment that can reach speech.platform.bing.com; the proxy CA is patched in automatically):
  tiger = en-US-AnaNeural; kitten (Mithu) = Maisie +22 Hz; megh = Maisie -28 Hz, slower; naya (ep22) = Ana +26 Hz; boy (tea boy ep36) = Ana -45 Hz; girl (ep42) = Maisie.
  Use one of these keys for any new child character, or add a new key with its own voice/hz/rate so it stays distinct.
- Emotion: write `[upset]`, `[small]`, `[sad]`, `[wonder]`, `[excited]`, `[whine]`, `[angry]`, `[thinking]`, `[sure]` inside a line. Child lines with no tags get moods automatically per sentence (voices.auto_moods).
- Lines are cached in `cache/vo` by text + settings.

## Fast batch render (2026-12-12)
- `python3 make.py stories/epNN_x.py reel 4` renders and encodes in one go (about 5 min for 2:45): out/epNN/epNN.mp4 (1080p, ~21 MB, gallery + Instagram copy) and poster.jpg. No master, no re-encode.
- build() keeps every reel under MAX_TOTAL (178.5 s) by tightening pauses (Episode.pad) if needed.
- The last episode of each season (every 12th) automatically gets a 7 s "End of Season N" card after the source card (ep48 draws its own).

## Pacing
In engine.py, every shot gets EXTRA_PRE 0.3 s, EXTRA_GAP 0.45 s and EXTRA_POST 0.5 s on top of its own values. The end card lasts at least END_HOLD (13 s). The opening `title` shot lasts at least 6.4 s: the title fades in by 0.8 s, the subtitle by 1.2 s, then both stay fully visible for TITLE_HOLD (4.5 s) before a 0.7 s fade (the founder's ask, 2026-12-10). A shorter `dur=` on the title shot is stretched automatically; pass `Episode(..., title_hold=5.0)` to change it per episode. This adds about 2 s to a reel, so trim narration or pauses elsewhere to stay under 3:00. In voices.py, PACE 0.9 slows every voice.

Source card (the founder's ask, 2026-12-11): every episode ends with a 7 s card (SOURCE_HOLD) after the lesson card, showing the Tao Te Ching chapter and/or Zen saying the story comes from, as quote plus reference. Pass `Episode(..., quotes=[('quote text', 'Tao Te Ching, chapter 15'), ('Zen line', 'Zen master Dogen')])` (one or two short quotes). Episodes 1-35 are already listed in whisker/quotes.py, which Episode falls back to by id; add new ones there or pass quotes. The engine adds the `source` shot itself after `end` (same scene, frozen camera, darker veil), and the lesson card then lasts at least END_HOLD_SRC (10 s) instead of 13 s, so the reel grows by about 4 s. Keep the total under 3:00.

## Captions
Captions sit at the top by default, inside the Instagram safe zone (x 70 to 930, y 260 to 1480), clear of the top bar, the right-hand buttons and the bottom caption area.

## Gallery artifact
"The Ways of Whisker" (swipe-up reels feed), slug `3739c992-6a62-4df7-96a4-820625f11971`. ONLY the video thread publishes to it.
Episode threads: save the 1080p master in whisker-reels/, then drop `epNN.json` (EPS row plus a "master" path) and `epNN.jpg` in whisker-reels/gallery-inbox/ and tell the video thread.
Video thread, using whisker-reels/gallery/ (copy it to local disk first):
- `python3 ingest.py pending` lists inbox episodes not yet live; `./next.sh` encodes the next 4 with `enc.sh` (1080p 2-pass, about 26.5 MB, checks the duration matches the master).
- `upload_asset` the mp4s (2 per call), then `python3 ingest.py add epNN /_blob/ID`, then `python3 ingest.py build`.
- `publish_files` (patch) with `site/episodes.json` and the new `site/epNN.jpg`. The same file streams and downloads (Download HD).
- Asset allowance is 1 GiB. Since 2026-12-11 enc.sh targets about 23 MB per episode; episodes 1-44 use 1052 MB of 1074 MB, so the gallery is FULL. Episode 45 onward needs a second gallery artifact (Season 2 Part 2).
- Episodes 1-35 got the source card after the fact with gallery/retro.py (cut the master's lesson card to stay under 3:00, crossfade to a 7 s card). Their card versions are in whisker-reels/with-source/ as 1080p gallery encodes; the original masters in whisker-reels/ do NOT have the card.
