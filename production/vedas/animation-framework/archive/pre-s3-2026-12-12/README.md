# Baba & Baby animation framework

This framework makes vertical 9:16 story reels for Instagram and YouTube Shorts, at 720x1280 and 24 fps, in the Whisker look. The style is flat vector scenes with thick outlines, big handwritten captions, voiced dialogue, procedural music and Veda Drop verse cards at the end.

A new episode is one JSON file. `python3 -m bbanim.compose episodes/epNN.json out/epNN.mp4` builds it in about 3 minutes on 4 cores.

## House rules
The founder set these rules on 2026-12-11. They are built into the code, and `bbanim/check.py` warns before every render.

| Rule | How the framework handles it |
| --- | --- |
| **Pace for kids** | Captions are slow, with a `pause` after lines. Each line stays on screen until the voice ends, plus a gap. |
| **Voiced dialogue** | Every caption is spoken by Kokoro (offline). Use `"silent": true` only for a deliberate silent caption. |
| **Baba's voice** | Like Whisker's voice: `bm_lewis` pitched to 0.93, with bass, clarity, compression and +3 dB. Indian English pronunciation is layered on top. |
| **Indian accent for Baba and Ma** | `voice.py` (`INDIAN`) phonemises their lines as British English, then reshapes them the Indian way: retroflex t/d, dental th, v/w become v, tapped r, and pure e:/o: vowels. |
| **English only in speech** | No Bengali or Hindi words, because the voices mispronounce them. Names like Baba, Ma and Kolkata are fine. `check.py` flags words such as para, cholo and ki holo. |
| **Sanskrit refs in speech** | Say "Book 10, Hymn 34, verse 7". Mandala, Sukta and Rik appear only on the silent Veda Drop cards. Use `"tts"` when the spoken words should differ from the caption. |
| **Slang pronounced right** | `voice.WORD_PH` gives exact phonemes for bruh, aura, rizz, skibidi, sus, ick and more. Add new slang there. `check.py` lists slang that has none. |
| **Instagram safe zone** | Captions and card text stay inside x 44-616 and y 170-1000 (`SAFE_*` in `compose.py`). `cap_y` is clamped automatically, and text wraps by pixel width. |
| **Ma knows as much as Baba** | Whenever Ma appears, she shares her own knowledge warmly: the other half of a verse, a related verse, a memory of learning it, or the clue. Since Season 2 (the founder, 2026-12-11) she does NOT catch Baba's mistakes ("your Baba always forgets" is retired). `check.py` warns if Ma has no Veda line or uses the old jab. |
| **Verses, then the Veda Drop** | In the story, verses are told in plain English. At the end, each card shows Devanagari, IAST and the meaning, for about 13 s. Use **one half-verse per card**, at most 2 lines of 40 characters or fewer. |
| **Music** | `mystic` (tanpura, bansuri in raag Bhupali, bells) for the calm and verse parts, `fun` (marimba, pizzicato) for comedy. Music drops in volume under speech. |
| **Continuity** | Season 2 onward: callbacks to earlier episodes (Prinsep Ghat, the frogs, the rooftop, Grandpa's trunk and palm-leaf bundle). Each episode ends with a short "Sources" card before "Next". |
| **Indian words** (the founder, 2026-12-11) | Every Hindi/Sanskrit/Bengali word is spoken from its Devanagari spelling through espeak-ng's Hindi G2P (Kokoro's own Hindi front end) via `voice.INDIC`, spliced into the English line. Write real spellings in `say`/`tts` (Samhita, not "Sum-hitaa"); add new words to `INDIC` (Devanagari, or `/ipa/` for an exact override, e.g. mantras where Hindi would drop a vowel). Sanskrit words ending in -a keep the final vowel (Veda, not Ved). |
| **Music level** (the founder, 2026-12-11) | Music must never compete with voices. `compose.duck_gain` drops music to -14 dB whenever anyone speaks (60 ms attack, 500 ms release, bridges short pauses); between lines it plays at the Season 1 level. Target: music about 18-20 dB under speech. |
| **Humour** | Running jokes are the cabbage hat, Feluda/Topshe and "Ma is the final boss" (Season 1 only: "your Baba always forgets"). |
| **Verified verses only** | Check every Sanskrit line against sacred-texts.com (rvsan) or wisdomlib. Never invent one. |

## Make a new episode
1. Copy `episodes/ep02.json` to `episodes/epNN.json`. It is the most complete template.
2. **`shots`**: one per scene. Fields:
   - `bg`: rooftop | rooftop_lit | bedroom | stairs | kitchen | ancient | cosmos | card
   - `music`: mystic | fun | none
   - `ambience`: crickets
   - `stars`, `stars_in`, `shooting`, `dark` (0..1)
   - `cam`: [[zoom,cx,cy],[zoom,cx,cy]]
   - `cap_y`: caption height, clamped to the safe zone
   - `cap_box`: true puts a dark panel behind captions (use on light scenes such as `rivermap`)
   - `lead` and `tail`: seconds of silence before and after the beats
   - `cast`: {who: {x, y, s, expr, prop, z, lit}}
   - Typical layouts:
     - Two people: Baby at x 0.29 with s 0.95, Baba at x 0.73 with s 1.0.
     - Solo: x 0.5 with s 1.2.
     - Ma behind both: x 0.52, y 0.86, z -1.
3. **`beats`**: one caption each, shown in order. Fields:
   - `who`: baby | baba | ma | narr
   - `say`: the caption, which is also spoken
   - `tts`: different spoken words, optional
   - `silent`: true for a caption with no voice
   - `pause`: extra time after the line
   - `hold`: a silent beat, in seconds
   - `set`: changes the cast mid-shot. Use `null` to remove someone, and `"enter": true` to slide someone in. Don't move x mid-shot; cut to a new shot instead.
   - `sfx`: powerdown | powerup | boing | twinkle | sting | pop | whoosh | scream | crickets | gong
   - `fx`: {"dark": 0.8} or {"swap_bg": "rooftop_lit"}
   - `hop`: true makes the speaker jump
4. **`cards`**, shown after the story:
   - a `title` card ("THE VEDA DROP")
   - shloka cards (`ref`, `refl`, `deva`, `iast`, `meaning`, `dur`)
   - a Nugget `text` card
   - an Explore with Baby `text` card
   - a "Next:" `title` card with `"music": "fun"`
5. Check the rules: `python3 -m bbanim.check episodes/epNN.json`. Fix every warning.
6. Render: `python3 -m bbanim.compose episodes/epNN.json out/epNN.mp4`.
7. Spot-check frames with `ffmpeg -ss T -i out/epNN.mp4 -frames:v 1 f.png`.
8. Publish (see below).

## Building blocks
- **`characters.py`**: busts for Baba, Baby and Ma, built from SVG.
  - Expressions: neutral, happy, smile, laugh, surprised, shock, wail, sad, think, confused, smug, grin, soft, scared, sleepy.
  - Baby's props: tablet, glass, phone_spin, phone_cabbage, phone_settings.
  - Baba's props: torch, glass, bag.
  - Ma's props: lantern.
  - Mouths flap while a character speaks, and every character blinks.
  - New prop: add an SVG helper and an `if prop == ...` branch. New character: write a function and register it in `CHARS`.
- **`backgrounds.py`**: scenes as SVG at 810x1440.
  - Scenes: rooftop (Kolkata night), rooftop_lit, bedroom, stairs (apartment stairwell), kitchen (fridge with Baby's drawing), ancient (fire-lit night with honey dice, for telling verses), cosmos (for creation and gods), card.
  - To add a scene, write a function and register it in `SCENES`.
- **`audio.py`**: procedural music and sound effects, no samples needed.
- **`voice.py`**: Kokoro voices, the `INDIAN` accent, `WORD_PH` slang phonemes and `SAY` respellings. Each line is generated once and cached in `cache/voice/`.
  - Baby: `af_bella`, pitched 1.24x
  - Baba: `bm_lewis`, pitched 0.93x, Indian phonemes
  - Ma: `hf_alpha`, Indian phonemes
  - Narrator: `bm_fable`
  - All voices play at 0.9x speed.
- **`compose.py`**: the timeline, the frame renderer (PIL), captions, the safe zone, Veda Drop cards, the audio mix and the ffmpeg output. It runs `check.py` first.
- **`check.py`**: the house-rule checker.

## Requirements
Run `./setup.sh` once. It installs `cairosvg numpy pillow kokoro-onnx soundfile` and downloads `kokoro-v1.0.onnx` and `voices-v1.0.bin` into `models/` from the kokoro-onnx GitHub releases. It also needs ffmpeg.

Fonts are in `assets/fonts`: Kalam, Yatra One, Baloo 2, Tiro Devanagari Sanskrit and Noto Sans Devanagari. Copy the folder to local disk before rendering, because the project share is slow.

## Publishing
Videos go into the artifact **The Ways of the Wise**:
- `index.html` is the hub
- `whisker.html` is the Whisker feed
- `vedas.html` is the Vedas feed

For a new episode:
1. Add `vedas/epNN.mp4` and a 540x960 poster at `vedas/epNN.jpg`.
2. Append an entry to `vedas.json` with id, n, title, len, src, poster, blurb, nugget and source.
3. Publish with `publish_files` in patch mode.

Also copy the MP4 to `/mnt/project-files/baba-and-baby/videos/`.

## Added for Season 2, episodes 6-8 (2026-12-11)
- Scenes: postoffice, shelf10 (ten Rig Veda volumes), address (PIN code vs RV 10.129.6 decoder), vedabody (the six Vedangas as a body), asiatic (Asiatic Society, Park Street), readingroom.
- Characters: `mrssen` (librarian, hf_beta, Indian phonemes, prop magnifier/book) and `clerk` (post office, hm_psi), built with `make_adult()`.
- Props: Baba book/redbook/bundle/phone_web/phone_pin; Baby notebook/letter/bundle; Ma bundle/tea.
- Beat flag `"teach": true` lets a line say Mandala/Sukta/Rik aloud on purpose (they are in `voice.INDIC` now), for the episode that teaches those words.

## Voices (ported from Whisker, tuned with the founder, 2026-12-12). These apply to every episode by default.
The voice system lives in `voice.py`. The founder chose a voice for each character on the admin page (artifact "Baba and Baby admin", Voice casting tab). His picks are stored in its db collection "picks" and copied into `voice.PICKS`.

**Casting (`voice.PICKS`).** Every Kokoro voice has a 45% Indian-accent blend (`HINDI_BLEND`, see below).
| Character | Voice |
| --- | --- |
| Baba | Kokoro bm_lewis with Whisker's settings (speed 0.84, pitch 0.93 by resample, bass + 3.2 kHz, +3 dB), Indian-English phonemes, blended with hm_omega |
| Ma | edge-tts en-IN-NeerjaExpressiveNeural, -2 Hz, -6% (a real Indian-English woman) |
| Baby | Kokoro af_bella at pitch 1.24 by clean resample, blended with hf_alpha |
| Narrator | Kokoro bm_fable at speed 0.92, blended with hm_psi |
| Rohan | Kokoro am_echo at pitch 1.2, blended with hm_omega |
| Rhea | edge Maisie +10 Hz |
| Tublu | edge Maisie -35 Hz |
| Mishti | edge Ana +18 Hz |
| Bonny | edge Maisie +24 Hz |
| Mrs Sen | Kokoro hf_beta with Indian phonemes |
| Clerk | edge en-IN-PrabhatNeural +10 Hz, +4% |

For a new character, add a key to `VOICES`/`PICKS` with a voice of the right gender and age, and its own pitch and pace so it stays distinct. Add it to the admin page's casting too: the generator is `/mnt/project-files/baba-and-baby/admin/voice_casting_gen.py`. Everything is free: Kokoro runs offline, and edge-tts needs speech.platform.bing.com.

**Hindi and Indian words: say them the everyday way** (the founder, 2026-12-12). English Kokoro voices blur Hindi sounds: Veda came out as "Vader" and Kolkata as "call cutter". The fix is tested pronunciations on the clean voices.
- `INDIC` has everyday forms: Rig Veda `ɾˈɪɡ vˈeːdaː`, Veda `vˈeːdaː`, Baba `bˈaːbaː`, Kolkata `kˈoʊlkɑːtɑː`, Ma `mˈɑː`. Other words use the Hindi G2P (write them in Devanagari, or as `/ipa/`).
- English Kokoro voices (`ENGLISH_KOKORO`: Baba, Baby, narrator, Rohan) say the Hindi ʋ as plain v, which tested better.
- `INDIC_BY` holds per-voice winners: Baba says Rig Veda `ɹˈɪɡvˌeɪdɑː`, the narrator `ɹˈɪɡ vˈɛdɑː`, and Baby says Veda `vˈeːdə`.
- They were picked by synthesising every option in English carrier sentences and scoring them with Whisper small speech recognition in English and Hindi (scripts in `/mnt/project-files/baba-and-baby/admin/pron-tests/`). Test any new Indian word the same way.
- **Do not use voice blending or denoising.** Mixing a Hindi voice style into an English voice was tried, and so was afftdn: both added hiss or crackle that the founder heard.
- edge voices only read Latin script. The en-IN voices say Indian words natively, and the US/UK kids get `EDGE_SAY` respellings.

**Emotion: every line must sound the way people really talk.**
- Tag moods in `tts` as `[mood]text`, or set `"mood"` on a beat for the whole line. Captions never show tags.
- Moods (in `MOODS`, which sets speed, pitch, gain and pause for Kokoro, and rate and pitch for edge): neutral, excited, upset, angry, whine, small, sad, wonder, thinking, sure, wail, warm, mystery, tease, whisper, proud, curious, **surprised, shocked, disappointed, laugh**.
- `PUNCT` shades every sentence by how it ends, on top of its mood. "?" rises, "!" adds energy and volume, "?!" adds more, and "..." trails off softer and slower with a longer pause.
- **Auto-tagging a whole episode:** `python3 bbanim/tagmoods.py episodes/epNN.json` writes moods into every untagged line, sentence by sentence, using the rules the founder approved in Ep 1. Screams wail; "Wait/Whoa/What" and "?!" are surprised; bad news is disappointed; teasing lines tease; parents default to warm; verse lines are mystery. It was used for S1 eps 2-10 and S2 eps 1-8 (2026-12-12). Then fix any line that reads wrong.
- Untagged lines also get moods at render time from `auto_moods()`. Still, hand-tag every line from the script, and split mixed lines into phrases, e.g. `[surprised]Wait. [excited]The Rig Veda has a Big Bang episode?!`. Use Ep 1 as the model.
- Typical moods: a shock or scream is `shocked`/`wail`; bad news to a kid is `disappointed`; "Ma, you know this?!" is `surprised`; a verse is `mystery`/`wonder`; a parent being gentle is `warm`; jokes are `tease`/`laugh`.

**Captions:** they never start above `CAP_T` = 300 px (default `cap_y` 320), because full-screen players lay the episode title over the top ~230 px. They stay inside the Instagram safe zone.

**Clean mix** (the founder 2026-12-12: "cracking noise", so keep the chain minimal). Voices are dry, with no reverb, no phase vocoder, no denoise and no blend. Each phrase goes through EQ, a compressor and a limiter, gets a 5 ms fade-in and fade-out at joins, and is levelled by speech RMS. Each line is levelled to `VO_RMS` 0.2 with a linear peak cap. There is no tanh waveshaping anywhere: the master uses `compose.limit()`, a look-ahead peak limiter at 0.84. Music ducks 14 dB under speech, at the Season 1 levels. Episodes land at about -16 LUFS.
