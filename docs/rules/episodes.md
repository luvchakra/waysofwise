# Episode rules (every series)

Read this, plus your series file in [series/](series/), **before any new video is made or an existing one is
updated** (the founder, 2026-12-19). These apply to new episodes and to remakes. Existing live episodes are not redone
unless the founder asks for that episode.

## 1. Story shape
- **Cold open → good cliffhanger → series intro → story** in every episode of every series (the founder, 2026-12-19:
  "always give a good cliffhanger before intro drops in"). The cliffhanger is a shot named `cliffhanger` with lines,
  then the 5.5 s series intro (`intro_slot`), then the title.
- **Whisker only: the story ends on the character's own moment** (e.g. Tiger's "I feel like me again!"), then a short
  closing card. The viewer always sees the whole video: the player's Message button and its early stop were removed
  (the founder, 2026-12-22), so the closing must be brief and warm, never a lecture, and `storyEnd` is no longer used.
  **The story ending is smooth, never abrupt**: after the last story line the music swells for ~4 s on the character
  (no speech) before the closing card (2026-12-19: "it's ending abruptly ... give it a nice and smooth end with music
  supporting it").
- One small lesson per episode, told through the story. Calm little cartoons for ages 2 to 16.
- **Titles and on-site text are fun, never serious or preachy, in every series** (the founder, 2026-12-22: "everything is child
  friendly, which makes them curious. It should be fun and not very serious"). Title: a question, a funny moment or a small
  mystery, about 7 words at most. The line under it (`nugget`): a playful whisper that hints at the lesson. School facts go
  in `nugget_sub`, not in the line. Safety lines (strangers, PINs, lightning) stay clear about what to do. Taglines talk to
  the child. Write a few options and pick the one a small child would tap. Picks so far: `docs/fun-titles.md` and
  `production/whisker/docs/titles.md`. The story file and the series JSON must carry the same title and nugget.

## 2. Narration and feeling
- **Storybook narrator**: warm, like a grandparent telling a story; asks the child questions; the last narrator line
  speaks straight to the child as a **heart-to-heart talk** ("little one..."). (2026-12-19: "child story feel, heart
  to heart talk with children".)
- **Heartfelt, not preachy.** Wise characters suggest gently from the heart; they never lecture. (2026-12-19)
- **Characters share their feelings** and connect with the audience (e.g. Tiger tells the children how he feels).
- **Pace for kids**: unhurried; the website version may run slower than the Reel copy. (2026-12-19)
- Narration scripts per series live in `production/<series>/narration/` (and `production/science/framework/narration/`
  for Superstitions). Use them; don't invent a second narrator voice for a series that has one.

## 3. Sound
- **Music cues play once when the mood changes, then silence**, with quiet beds, ducked under speech. Music never
  competes with voices.
- **Fun sound stings**: slide_up, slide_down, wahwah, sparkle, tada, tiptoe.
- **Clean sound**: no hiss, whine or noise; no unnecessary filters or code in the voice chain. Run filters at 44.1 kHz
  and keep the audio check (`num/audiocheck.py` pattern: fails on steady tones > 5 kHz, > 3% energy > 11 kHz, clipping).
  (2026-12-15 whine fix; 2026-12-19 "clean up the sound properly, remove any unnecessary code or filters".)
- Narrator must be clearly audible and carry the story.
- **Clear, natural voices** (2026-12-19: "the voice is not clear", "narrator voice ... choppy and noisy"): never slow
  the TTS much below its natural speed (Kokoro breaks up below ~0.9x); make the pace slower with pauses instead. No
  compressor make-up gain on voices (it lifts noise between words). Music cues play through (no stop-start), ducking
  glides.
- **Wise characters are a caring big brother/sister, never a preacher** (the founder 2026-12-19): they share their own story,
  stay with the child character, and both say how they really feel.

## 4. Voices
- Each series keeps its chosen voices (see the series file). Don't redo existing voiceovers unless the founder asks
  (2026-12-19, Whisker: "you don't need to redo the voiceover").
- **New episodes always use ElevenLabs** (the founder 2026-12-19: "for [new] episodes always use eleven labs"): voices from
  ElevenLabs, music from ElevenLabs cues (played once at a mood change, then silence). Every series, every new episode.
  Two exceptions: Science's "How Nature Built It" uses its own free acted voice (the founder, 2026-12-23; `series/science.md`), and
  new **Vedas** episodes keep the free voices the series has (the founder, 2026-12-29: "yes free voices"; `series/vedas.md`).
  Episodes already live keep their voices unless the founder asks. Kits: Science `production/sci/framework/eleven/`,
  Numbers `production/num/framework/eleven/` (`EP.tts = 'eleven'`).
- **ElevenLabs credits: minimise.** Lines are cached by hash; a render that misses a line stops instead of paying full
  price. Make lines through the ElevenLabs connector (model `eleven_v3`, stability 0.5, one take, never retry).
  The connector's status shows only the first ~200 characters of a prompt: match long lines by prefix, and never
  re-generate a line just because its shown prompt looks cut. Check each new mp3 for long silences (one take came back
  with 2 minutes of silence after the words; trim the file, the cache key stays the same).
- **Hindi words**: every Hindi word in a new episode is said right. One list for all series:
  `production/hindi/lexicon.json`. Devanagari goes to ElevenLabs; captions stay in Roman letters. The Hindi words guard
  fails a PR with an unknown Hindi-looking word: add it to `lexicon.json` (with Devanagari) or `not_hindi.txt`.
  Applies to new episodes only; don't re-voice live ones for this. See `production/hindi/README.md`.

## 5. Picture, captions and safe zones
- **Instagram Reels safe zones** for every caption and on-screen word: `production/safe-zones.json` and
  `production/CAPTIONS.md` (top 14% and bottom 22% no text; right rail; left edge).
- **Captions: at most 2 lines at a time**, longer lines paged; they end at 58% height (`captions_y1`) so they **never
  overlap the player's title or nugget**, and stay left of 80% width (player buttons). (2026-12-15)
- **Nobody stands in front of a screen** (a PC, TV or phone screen in the scene): standing characters go beside it
  (the founder, 2026-12-19: "ensure kabir doesn't block the pc screen when he is standing"). Record the screen as a key prop.
- **Characters stay inside the safe zone and never cover the prop being talked about** (`key_content`;
  `production/tools/scene_check.py` runs before every render and in CI; must be 0 problems). (2026-12-19)
- **No jump between two shots** (the founder, 2026-12-22, Whisker ep01 at 1:06: "the scene seems to be abruptly cut ... few
  scenes seem to have been skipped"). When a character is lying or far away in one shot, never show them sitting somewhere
  else in the next: draw the getting up and the walk. Whisker: `production/tools/jump_check.py` must list 0 jumps.
- **The voice says exactly what the caption says** (same day, at 1:14: "what Tiger said didn't match the caption"). After
  cutting ElevenLabs takes into lines, listen to every line. Whisker: the "Whisker voice check" workflow does it with a
  speech recogniser (`production/tools/voice_check.py`); look at each CHECK line before rendering.
- **Bodies must look right, always** (the founder, 2026-12-22, on a paw stuck in a jar: "the paw looks broken, keep special care of
  such things as it's for children"). Every arm, leg and paw is joined to its own body, nobody has an extra one, and no prop
  is drawn across a face. Look at every shot with a hand, paw or prop at full size before rendering.
- **Big on-screen lists**: when a list is spoken, it builds up on a board (`EP.board(...)`), captions move clear of it.
- Burned-in text check: `python3 production/safe_zones.py <file.mp4>` exits 1 if text falls in a blocked zone.

## 6. Length
- **Never shrink an episode to save credits** (the founder, 2026-12-23: "don't shrink the episodes", "don't compromise on
  episodes length though"). A new episode is as long as the ones already live in its series; if the credits run out, it waits.
- Website version: up to 5:30 for Science-rules episodes (series files give limits).
- **Never shorten episodes to save credits** (the founder, 2026-12-23: "don't shrink the episodes"). A new level is as long as
  the live episodes of its series; if credits run out, finish the scripts and wait.
- **Reel / admin-download copy: 2:59 or less** (the founder, 2026-12-19: "when i download from admin portal make it 2 min 59
  second"). Make it from the same final version (tighter pauses, no closing source card).

## 7. Rendering and publishing
1. Read these rules + the series file. 2. Write/adjust the story and narration. 3. Make missing voice lines (credits!).
4. Render on GitHub Actions (series file names the workflow). 5. Check: scene check 0, caption guard, safe zones,
audio clean, length. 6. **Publish straight to the website** (the founder, 2026-12-19: "from now on directly upload to website
unless i say otherwise"); hold back only if he asks for a review first. 7. Share the phone copy with the founder so he can
watch it. Keep the old file at R2 `orig/`. 8. New episode: series JSON entry with
`"added"` set to its series' next free Sunday, 10 AM India time (`T04:30:00Z`; the founder, 2026-12-28, [site.md](site.md)), and no `"flag"` (the founder 2026-12-19: no feature flag on new episodes unless he asks). Goal: one new episode a week in each series (the founder, 2026-12-29). 9. After replacing any mp4, the HLS copy must
rebuild (its workflow runs after every publish workflow; dispatch with `only=<ids> force=true` if not), and
Whisker's audio-only `<id>.m4a` must be cut from the new video. Update the series JSON `"len"` to the new video.
Then run the **Media audit** (push a branch `audit/<name>`; report lands on that branch as `media-audit.md`): every
copy (mp4, HLS, Reel, m4a, caption times) must match the newest mp4 and the JSON length.
The render without captions is still made: publishing reads from it when captions sit low, then deletes it.
10. Every fix to one episode goes into the series framework so future episodes get it.
