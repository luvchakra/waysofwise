# The Ways of Computers (Blockpur: Kabir, Chutki, Mausa-ji, Pixel, Jeebo)

Read [../episodes.md](../episodes.md) first. List: `comp.json`, ids `cmp01`..., R2 `comp/<id>.mp4`. Old kit:
`production/comp/framework/`. Blockpur kit: `production/comp/blockpur/` on `main` (copied from the finished branch
`claude/project-thread-bxmao1` on 2026-12-20; its `out/` and eps 1-5 voices were left there).

## Rules (Kunal, 2026-12-19)
- **Blockpur** (a blocky world inside the Fix-It Point computer) is the look of the whole series.
- **No Mojang/Minecraft IP**: no Steve, Alex, Creeper, Enderman, villagers, golems, redstone, Nether, crafting table,
  name, logo, font or sounds. Original cast only: Kabir, Chutki, Mausa-ji, Pixel (glowing cube), Jeebo (builder-bot,
  "Jee!", does exactly what's said), Gadbads (fuzzy purple bug cubes), Rafiq Chacha, Oont.
- Kids are drawn round/human in the real shop; the scanner pulls them into blocks.
- Cliffhanger before the intro; music cues once at mood changes (gain 0.22) with silences; narrator audible and
  carrying the story; Hindi words to ElevenLabs in Devanagari (`hindi_say.py`), Roman captions.
- Safe zones + characters never cover props: `render.py safecheck <id>` must be 0 (runs in CI).
- **Kabir (and everyone) stays clear of the PC screen in the real shop** (Kunal, 2026-12-19). Layout: Mausa-ji on the
  desk left of the screen, Chutki (short) under it, Kabir to its right; Rafiq Chacha far left. The screen is a key prop
  in every real-shop shot, so `safecheck` fails if anyone covers it.
- Voices: `voices.json` in the Blockpur kit (ElevenLabs, chosen by Kunal). One take per line, cached.
- Render: workflow `comp-blockpur.yml` runs on a push to a `render/comp-blockpur-*` branch that changes `episodes.txt`
  (one job per id listed there, or run it by hand). Each job fetches any missing voice from the ElevenLabs history,
  runs `safecheck` and the audio check, renders, makes web copies under 95 MB (`out/<id>_web.mp4`,
  `out/<id>_clean_web.mp4`) plus `_phone.mp4`, `_poster.jpg`, `_sheet.jpg`, `_len.json`, and commits them to that
  render branch. A render branch is never merged; delete it once the episode is live.
- Voices for new lines: the ElevenLabs connector (`creative_generate_speech`, `eleven_v3`, stability 0.5, one take),
  spoken text = `hindi_say.spoken(text)`, saved as `voices/<id>/<line>.mp3` and committed; never regenerate a cached line.
- New sets for one episode go in that episode's hook: `S.EXTRA['name'] = fn` (fn returns the same dict as `sets.build`). Publish straight to the site once rendered and checked (Kunal, 2026-12-19: "from now on directly upload to website
  unless i say otherwise"). A new episode: upload `comp/<id>.mp4` and `clean/comp/<id>.mp4` with a `media/` branch
  (copy the two web copies out of the render branch with `git show`, then `git push`; the API can't make branches here), add it
  to `comp.json` with `"added"` and a poster at `img/comp/<id>.webp`/`.jpg`. A remake of a live one: the render puts it at R2 `rerender/...`, then
  `publish/comp-*` → "Computers publish" (old files kept at `orig/comp/`).
- Live: all 30, Basic (cmp01-10), Intermediate (cmp11-20) and Advanced (cmp21-30), since 2026-12-23. In the last shop scene (with Rafiq Chacha) Mausa-ji sits on the
  desk just right of the PC screen at `(612, 1162, 0.5)` (eps 6, 7, 9, 10; in ep 8 he sits left of it); eps 1, 2, 3 and 5 still have him at `(455, 1162, 0.5)`,
  partly in front of the screen. `safecheck` lets a small character cover part of a prop, so check shop shots by eye too.
- Per-episode hooks: `ep_<id>.py` in the kit (props, gags, sounds, poster frame).

## How Intermediate and Advanced are made (started 2026-12-23)
- **Full length, like Basic: 5 to 6 minutes. Never shorten an episode to save credits** (Kunal, 2026-12-23: "don't shrink the
  episodes", "don't compromise on episodes length"). A first 2-minute version was made and never published.
- Order: cold open, cliffhanger, 5.5 s intro, title, story, a "how it works" part (`x1`..`x4`), spoken Tech Words, a
  "Now you try" game, heart-to-heart (`nh`), sign-off. Lines `e01`.. are the ones added for full length;
  every line is staged in `SHOTS`. In shop shots nobody stands past the left edge of the screen (x about 7.4), and the
  "Now you try" game uses `now_you_try('eA eB eC', cast, props)`.
- **Stage from data, not code**: `story_<id>.py` lists shots with `stage.py`: `shot(set, 'n1 c1 wait:0.8', cast, cue, props)`,
  `P(picture, (x, y), 'n1@word', off)`, `acts`, `tint`, `grey`, `sfx`. No `ep_<id>.py` needed. Times are moments in a line
  (`'n1'`, `'n1@word'`, `'n1.end-0.3'`), never seconds, so a new voice take moves everything with it.
- Pictures: `icons.py` (pixel-art icons) and the arts in `stage.py` (code window, table, card, phone, browser, gate, hut,
  plates, bulbs...). Extra cast in `voxel.py`: Nani, Golu, a lady, a man, Seekho, the coach, the AI helper, the fake Pixel.
- Keep prop tops below about y 500 (captions sit above) and characters' `gz` at 5.2 or more for Mausa-ji.
- **Fewest ElevenLabs credits**: `takes.json` puts all of one voice's lines for five episodes in one long take, and
  `cut_takes.py` cuts them into lines (about 1,600 credits an episode instead of about 2,500). Raw takes are in the project files,
  `comp-blockpur/takes/`; never generate them again. "Tech Words!" and the
  sign-off are shared (`voices/common/`); intro and music are reused. All takes are recorded (2026-12-23; the longer ones are in
  `comp-blockpur/takes-long/`). The narrator's later takes start with `[warmly, smiling]` (Kunal: "a bit of smile in the voice").
- **Measure the length with the real voices before rendering** (`render.Ep(id).total`): estimates ran up to 20 seconds long, and
  seven episodes needed a few more lines (`f1`..) to stay over 5 minutes.
- **Cut by word times, not by guessing pauses** (guessing was wrong for about a third of the lines): "Computers take timings"
  (`time_takes.py`) listens to each take and gives every line's start, which goes in `cuts.json`. It often misses a short first
  word ("Jee!", a Hindi name, a giggle) and then starts the line too late: check those starts against the pauses.
- "Computers voice check" (`comp-voice-check.yml`) listens to every line and compares it with its caption.
- Look at every episode by eye before rendering: `python3 render.py sheet <id>`.
