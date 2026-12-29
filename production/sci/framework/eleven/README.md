# The Ways of Science: series sound, intro and staging rules

Everything here is the series default (the founder, 2026-12-19). `make.py` sets `SCI_TTS=eleven` and `SCI_MUSIC=files`
unless you set them (`SCI_TTS=kokoro SCI_MUSIC=synth` gives the old stand-in voices and synth music).

## Voices (ElevenLabs)
- `voices.json` maps role -> voice id. Mili = Gudiya (library), Gappu = Piku (library), Aai = option 3 (clone),
  Dabba = B3, Chipku = D1, narrator = Niharika (library). Picked by the founder 2026-12-19.
- **Never change an id in `voices.json`**: recorded files are named from it. After the account switch (2026-12-23) Aai,
  Chipku and Dabba have new ids; `production/elevenlabs-voice-map.json` maps old to new, and the manifest lists the new id
  to record with next to the unchanged file path.
- Every line is cached as `mp3/<role>_<hash>.mp3` (hash of voice id + text + model `eleven_v3` + stability 0.5).
  A render that finds the file spends no credits. A render that doesn't find it STOPS (no surprise full-price credits).
- New episode: `python3 eleven_manifest.py sci03` writes `lines-sci03.json` (voice_id, exact text, file path).
  Make those lines through the ElevenLabs connector (half price): model `eleven_v3`, stability 0.5, MP3 44.1 kHz 128 kbps,
  saved at exactly the listed path. Don't change the text. The same file can be listed for more than one episode (shared
  catchphrases): make it once.
- Many lines in one connector run: the status answer links only the first 20 files of a run, so make lists of at most 20
  lines. For a bigger run, `creative_execute_sandbox` can join finished files into one to download and split (it costs a
  little).
- Hindi words go to ElevenLabs in Devanagari (`sci/eleven.py` hindi_say, from `sci/hindi.py` + `production/hindi/lexicon.json`);
  captions keep Roman letters.
- If an episode would run past 5:30 even with tight pauses, `Episode.build` speeds the voices up to 1.1x (pitch kept).

## Music (`music/`)
Eleven recorded cues (intro, morning, calm, reveal, playful, teamwork, triumph, twist, discovery, home, wise; prompts in
`music/CUES.md`). A shot's `music=` starts its cue, which plays once and then leaves silence; `music='none'` is silence.
Old names map over (`sad` -> calm, `finale` -> home). Fun stings are sfx names: slide_up, slide_down, wahwah, sparkle,
tada, tiptoe.

## Story rules the engine enforces
- **Cold open -> cliffhanger -> intro.** A shot named `intro_slot` (5.5 s, `kit.series_intro()`) must come right after a
  shot named `cliffhanger` that has lines; `make.py reel` splices `intro.mp4` into the slot.
- **Big on-screen lists.** `EP.board(shots, title, [(line_id, keyword, text)])`: rows pop in as each keyword is said and
  stay up for those shots; captions move out of the way.
- **Safe zones and props.** `sci/autoframe.py` pans/zooms every shot so characters stay inside the Instagram safe zone
  (`production/safe-zones.json` key_content) and below any on-screen list; `production/tools/scene_check.py` checks it.

## Narration
Storybook narrator lines are ordinary story lines spoken by `narrator` (scripts in `production/sci/narration/`).
