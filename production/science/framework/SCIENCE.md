# The Ways of Superstitions: reel framework

This folder is a copy of the Whisker reel framework (Documents\Whisker\framework, 12 December 2026), set up for
The Ways of Superstitions. The voice chain, mixing and render commands work the same way. README.md and NOTES.md still describe the Whisker
parts. This page lists what is new.

## Render an episode
1. `bash setup.sh` (first time only; WSL or the cloud container).
2. `python3 make.py stories/ep01_cat.py voices`: voices every line. Kokoro runs offline. If this machine
   can't reach the edge-tts service, the child (Tara) phrases still to fetch are listed in `edge_cache/needed.json`.
3. On any machine with internet: `pip install edge-tts`, then `python edge_fetch.py`. It saves `edge_cache/<key>.mp3`.
   Copy the edge_cache folder back next to make.py. On a home PC with internet, step 2 fetches them directly.
4. `python3 make.py stories/ep01_cat.py sheet`: one frame per shot, saved to out/wos01/sheet.jpg.
5. `python3 make.py stories/ep01_cat.py reel 4`: renders out/wos01/wos01.mp4 (1080x1920) and poster.jpg.

## What's new
- Package renamed `whisker/` → `wos/`.
- `wos/people.py`: people drawn in a feature-animation style. They have big eyes with two highlights, gradient skin
  with a warm rim light, blush, squash and stretch (`jump`, `squash`), breathing, a head bob while talking, and
  two-bone arms.
  - Characters: `TARA`, `PAPPU`, `DADI`.
  - Face presets: `expr=` neutral, happy, joy, shock, angry, worried, smug, curious, thinking, tense, proud, kind.
  - Arm poses: `arms=` down, relax, hips, point_r, point_l, point_up, up, shrug, book, book_point, chin, fan, fist,
    cheer, wave, give, pray, shell, cover_eyes, grip. You can also pass ((a1, a2), (a1, a2)) angles.
  - More options: `wave`, `turn`, `tilt`, `lean`, `look`, `sweat`, `book=True` (LAB BOOK), `hold='fish'|'paper'|'files'`.
  - Scooter: `scooter_front`. Props: `fish`, `paper`.
- Actor poses for people: `stand`, `walk` (with to=/move=), `sit` (no legs, for behind a cot or counter), and
  `scooter`. Pass `front=True` to draw an actor in front of a set's foreground, such as the shop counter.
- Kaalu (`kaalu`) is the narrator cat, with bigger feature-film eyes. `glasses=0..1` drops his lab glasses in.
- `wos/scisets.py` sets: `lane` (the alley in the morning), `store` (Pappu General Store, plus `counter=False`), `lab`
  (Kaalu's chalkboard, `board='tally'|'brain'|'map'|'world'`, `k=` progress 0..1), `courtyard`, `flash` (night
  flashback; use `tint=`), `bank` (`is_open`, `clock=(h, m)`), and `rooftop` (the water-tank end card).
  Props: `charpai`, `peas`, `nimbu`.
- Shot options: `flash=0.35` gives a white flash at the start (the Lab sting). `fx=` is a custom draw function.
- SFX: ting, screech, scooter, reverse, boing, pop, chalk, stamp, shutter, birds, gulp.
- Seasons have 10 episodes (`SEASON_LEN = 10`). Set `EP.source_head` and `EP.season_thanks` per episode. The closing
  card shows `quotes=` as "The science behind it".

## Voice casting (wos/voices.py)
| Character | Engine and voice | Speed | Pitch | Notes |
|---|---|---|---|---|
| Kaalu (narrator cat) | Kokoro am_onyx | 0.95 | 0.96, resampled | bass and 3.2 kHz presence, +2.5 dB |
| Pappu Chacha | Kokoro hm_psi | 1.04 | 0.97, resampled | warm low end, +2 dB |
| Dadi | Kokoro hf_beta | 0.86 | 0.92, resampled | slower and older, +1 dB |
| Tara (11) | edge en-US-AnaNeural | +4% | -10 Hz | real child voice, a bit older than Tiger |
The voice chain is the same as Whisker's: dry, compressor and limiter, line levelling, [mood] tags, about -12.5 LUFS.

## Hindi pronunciation and emotion (2026-12-12, the founder's episode 1 feedback)
- wos/hindi.py: Hindi words in Roman letters (Nahi, Chacha, Arre, Dadi, ji...) are looked up in WORDS (Devanagari),
  sounded with espeak-ng's Hindi rules and spliced into Kokoro's phonemes. Edge voices (Tara) use EDGE respellings.
  Add new words there for each episode.
- New moods: shock, surprised, question, curious, disappointed, scared, joy, sarcastic, kind.
- INTON in voices.py: Praat (pip install praat-parselmouth, free) reshapes each phrase's melody: wider swings for
  excitement, rising ends for questions and surprise, falling ends for disappointment. Plain lines ending in ? rise.
- Write natural interjections into lines: "Arre baap re!", "Uff!", "Hey Bhagwan...", "Arre wah!", "Hmm...".
- `python3 make.py stories/<ep>.py remix`: audio-only fix in about a minute when no line changed length (otherwise run `reel`).
- Needs: pip install praat-parselmouth (free) for the intonation step; without it lines are voiced without reshaping.
- The 3D (Blender) look was tried and paused for speed; archive in ..\rnd-3d (README.md there).

## Captions: Instagram Reels safe zones (the founder, 2026-12-13)
Captions must stay inside the Instagram safe area and off the main picture. The rule is shared by every series and lives in
`production/safe-zones.json` (see `production/CAPTIONS.md`); `wos/safezone.py` reads it, so change margins or slots there, not here.
- Text area: y 269-1498 (1080x1920); nothing in the top 14%, the bottom 22%, the left 6% or the right 13% (button rail).
- Words also stay within x 160-920 (`tall_phone` in the JSON, `TEXT_SAFE` in engine.py): a 9:16 video that fills a
  20:9 phone loses about 12% per side, which cut captions off before.
- Four caption slots: `top` (14-27%), `upper_mid` (27-40%), `lower_mid` (52-65%), `low` (65-78%).
- Per shot, `caption_slot()` renders the shot with and without each actor at four moments, so it knows where every
  character and every head is. It takes the first slot (centred, then pushed left, then right) that covers under 5% of
  any character and no face. If none is free, it takes the one with the lowest score (a face counts 10x a body).
  The place is kept for the whole shot. Chalkboard drawings and set signs are not characters, so lab shots use `top`.
- Force a place in a story with `EP.shot(..., sub='top'|'upper_mid'|'lower_mid'|'low')`.
- Captions: Inter bold, 50 px shrinking to 44 px to fit 2 lines (very long lines may take 3), on a 45% black rounded
  plate, in each speaker's caption colour (narrator italic).
- Check a sheet (`make.py <story> sheet`) and run `python3 production/safe_zones.py out/<id>/<id>.mp4` before upload.

## Clean master (no on-screen text)
`WOS_CLEAN=1 python3 make.py stories/<ep>.py reel 4` renders the same reel with no titles, captions or cards into
`out/<id>-clean/<id>.mp4`. Signs and chalk drawn into the art stay. It goes to R2
`rerender/clean/science/<id>.mp4`; publishing reads from it when captions sit low and then deletes it. The captioned one goes live at `science/<id>.mp4`.

## Re-captioning finished episodes (splice.py)
`python3 splice.py stories/epNN_x.py finished.mp4 out_dir 4` redraws only the frames that show text, once each, and writes
`out_dir/<id>.mp4` (new captions) and `out_dir/clean/<id>.mp4` (no text) with the finished video's other frames and audio
copied as they are (`engine.render_pair` gives both from one scene render). It refuses if the story's length no longer matches
the video. `batch.sh 1 2 3 ...` runs it over episodes (paths inside). About 25 minutes per episode on 4 cores (~80% of frames have text).

## Render time in the cloud
About 25-30 minutes per episode with `reel 4` on a 4-core container (the lab/chalkboard part is the slowest).
All 30 story files are in stories/ (ep04 and ep24 import their own extra modules; extra10.py belongs to ep10).
