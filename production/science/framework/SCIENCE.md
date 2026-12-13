# The Ways of Science: reel framework

This folder is a copy of the Whisker reel framework (Documents\Whisker\framework, 12 December 2026), set up for
The Ways of Science. The voice chain, mixing and render commands work the same way. README.md and NOTES.md still describe the Whisker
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

## Hindi pronunciation and emotion (2026-12-12, Kunal's episode 1 feedback)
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
