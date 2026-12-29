# Whisker: series rules (copied from The Ways of Science)

The founder, 2026-12-19: "copying the rules defined for science series, update the episode 1 of season 4 in whisker series".
Episodes opt in with `Episode(..., rules=True)` (first: ep37, season 4 episode 1). Every other episode renders exactly as before.

1. **Cold open, cliffhanger, intro.** Shots: cold open, a shot named `cliffhanger` with lines, then
   `EP.shot('intro_slot', dur=rules.INTRO_DUR, ...)`, then `title`. The build refuses anything else. `make.py reel`
   splices `series/intro.mp4` (the puddle moon, 5.5 s, made by `intro/intro.py` with `intro/music.mp3`) into the slot.
2. **Storyteller narration.** New `narrator` lines from `production/whisker/narration/epNN.json` (cold open, questions
   to the child, a heart-to-heart last line).
3. **Music.** `series/music/<cue>.mp3` (the Science cues). A cue starts when a shot's `music=` changes, plays once,
   then silence; ducked under speech. Mood names map: intro -> morning, sad -> calm, tension -> twist, finale -> home.
   The closing cards never run out in silence: if the last cue started under 18 s before, theirs waits for it (score.py).
4. **Fun stings** as sfx: slide_up, slide_down, wahwah, sparkle, tada, tiptoe.
5. **Big lists.** `EP.board(shots, title, [(line_id, keyword, text)])`; captions move below the board.
6. **Voices.** Remakes from 2026-12-22 on use ElevenLabs: `Episode(..., rules=True, tts='eleven')` (the founder: the old
   voiceover is noisy and sounds far away). ep37 keeps its earlier voices. How to make the lines, once per episode:
   1. Write the lines with free-form tags (`[softly]`, `[voice breaking]`), then `python3 eleven_manifest.py epNN`
      writes one take per role to `eleven/takes-epNN.json`.
   2. Make each take once through the ElevenLabs connector (eleven_v3, stability 0.5) and download it as `epNN_<role>.mp3`.
   3. Write the line times to `eleven/cuts-epNN.json` and run `python3 eleven_cut.py epNN <folder>`. Check the cuts by
      recognising the words in each one (pocketsphinx is enough): a pause inside a line can be longer than the pause
      between two lines.
   The voices are dry and close (rumble filter only), nothing plays under them that hisses, and the finished episode is
   mastered at -15 LUFS (`score.LOUDNESS`), level with the intro.
   **Faces:** close-ups show one actor; `smile=-1.6` draws a real frown for sad or cross; `tear` and `fresh_fish` are props.
7. **Hindi words** keep the shared lexicon pronunciations (whisker/hindi.py), captions in Roman letters.
8. **Safe zones and props.** `whisker/autoframe.py` pans/zooms each shot so characters stay inside
   `production/safe-zones.json` key_content (and below a board); `production/tools/scene_check.py` runs before every render.
   Whisker hairs count as part of the face, and the camera never shows past the painted edges of the alley.
   `whisker/remake.py` has the staging helpers of the 2026-12-22 remakes (`from whisker.remake import *`): `close` for a face,
   `cuts` for cuts inside a shot, `during` to take a neighbour out of a close-up, `tear`, `intro_slot`, `story_end`.
   **No jumps between shots** (the founder, 2026-12-22, on ep 1: "the scene seems to be abruptly cut"). Between two shots of the same
   place every cat keeps its spot and pose, is seen walking in or out, or the next shot starts with `soften(EP, 'shot', ...)`,
   a short dip to black for time passing. In a close-up of one of two cats sitting side by side, keep both in the picture.
   **Bodies must look right** (the founder, 2026-12-22, on ep 5's paw in the jar: "the paw looks broken, keep special care of such
   things as it's for children"). A cat has two front legs, joined at his own shoulders. A paw that does something is drawn by
   `cat_sit` itself (`paw_raise`, `point`) or by a prop with `foreleg()` plus `hide_leg=` on the cat; never an arm drawn next to
   him. No limb floats, no prop's edge crosses a face, nobody's ears stick out from behind another head. Before rendering, look
   at every shot where a cat touches, holds or sits near a prop at full size.
9. **Captions** at most 2 lines at a time (48-42 px), longer lines paged.
10. **Length** up to 5:30 (rules.MAX_TOTAL) instead of the 3:00 reel limit.
11. **Render on GitHub:** push a branch `render/whisker-<anything>`; workflow "Whisker series-rules render" renders the
    ids in `rules-episodes.txt` and puts the videos in R2 `rerender/whisker/`; only the poster and timing come back to the branch.
12. **Admin downloads fit 2:59.** The founder 2026-12-19: "keep it like that, when i download from admin portal make it 2 min 59 second". The render also makes a Reel copy (WHISKER_REEL=1: no source card, tighter pauses, at most 2:59); "Whisker series-rules publish" (push publish/whisker-*) puts the site video at <id>.mp4 (old one kept at orig/) and the Reel copy at reel/<id>.mp4, which /api/video serves for admin downloads.
    A story longer than about 3:30 needs `rules.reel_cut(EP, shots=(...), lines=(...), hold={...})` at the end of its file: it
    names the shots and lines the Reel copy leaves out (keep the cold open, the heart talk and the ending). ElevenLabs lines
    are spoken 1.1x faster in the Reel copy only. Check that `WHISKER_REEL=1` builds at 179 s or less before you render.
    A `render/whisker-*` branch must carry a commit that no other pushed branch has yet, or GitHub starts no render.
13. **Clean sound** (the founder 2026-12-19: "clean up the sound properly, remove any unnecessary code or filters"):
    series-rules episodes use `Mix.master_clean`: no tanh soft clipper (it distorted loud words), no reverb on music or
    effects, no fake stereo delay; one look-ahead limiter at the end.
14. **Pace and heart** (same day): the website version has roomy pauses; Tiger says how he feels and speaks to the
    children; Whisker shares what he does instead of giving rules. The Reel copy drops a few in-between shots and
    speeds voices 1.1x to fit 2:59.

## Clear voices, smooth music (the founder, 2026-12-19: "the voice is not clear, music is choppy")
- Voices keep their normal speed and their own clean chain (whisker/voices.py). Never slow the TTS itself to slow the
  pace (0.8x slurs the words): make the pace slower with longer pauses instead.
- A recorded cue plays through (at least CUE_MIN = 18 s) before another cue may replace it, so music doesn't stop and
  start at every mood change; a replaced cue fades out over 2 s.
- Ducking under speech is smooth: gaps under 1.5 s between lines stay ducked and the level glides, so music never pumps
  between lines.
- Kokoro voices run in CLEAR mode for rules episodes (whisker/voices.py): near natural speed (never under 0.9x), no
  compressor/limiter, soxr resampling. The founder 2026-12-19: "narrator voice is not clear. clean it properly".

## Story end (the founder, 2026-12-19; Message toggle removed 2026-12-22)
- The website plays the whole video, closing card included. The player no longer stops at `storyEnd`, so nothing needs to
  go into `episodes.json` for it. The musical hold below stays: it gives the story its smooth ending.
- `EP.story_end_after = '<line id>'` marks the last story line. The render writes `out/<id>/timing.json` with
  `storyEnd` (end of that line + 0.6 s, before the next line), committed as `review/<id>.json`.
- `storyEnd` is the end of the shot holding that line. Give that shot ~4 s of `post` (no speech) so the music swells on
  the character before the closing card (the Reel copy keeps a short hold).

## Story-only ending for every Whisker episode (the founder 2026-12-19: "this needs to be done for all episodes")
- Every episode (rules or not) ends its story where the 'end' shot (moral card + wise line) begins, unless it sets
  `EP.story_end_after`. The shot before 'end' holds `STORY_HOLD` (3.5 s) longer with no speech; a recorded cue ('home')
  swells there while the synthesised bed steps aside, and the bed returns for the message.
- Every re-render uses the clean chain (`Episode(clean=True)` default: voices.CLEAR + master_clean).
- Roll out with "Whisker ending rollout": list ids in `ending-episodes.txt`, push `rollout/whisker-<name>`; each episode
  renders and publishes straight to R2, and `review/<id>.json` (storyEnd, total) comes back for `episodes.json`.

## Hindi voices (Season 1)
Same pictures, music, captions and English text; only the voices change, and every shot is timed to the Hindi lines
(`whisker/hindub.py`, switched on by `WHISKER_LANG=hi`).
1. Write the lines in `hi/season1.txt` (`== ep01`, then `line id | Hindi with the same [tags]`; every line id of the story).
2. `WHISKER_LANG=hi python3 eleven_manifest.py ep01` writes `eleven/takes-hi-ep01.json`. Make each take once (cast:
   `eleven/voices-hi.json`). Small roles of several episodes can share one take.
3. Put the line times in `eleven/cuts-hi-ep01.json` and run `python3 eleven_cut.py hi-ep01 <folder>` (takes named
   `hi-ep01_<role>.mp3`). Hear every cut line again with a speech recogniser set to Hindi and compare it with the script.
4. Render with a line `hi ep01` in `rules-episodes.txt`; publish the same way.
