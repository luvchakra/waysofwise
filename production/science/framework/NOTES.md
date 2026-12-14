# Voice upgrade notes (December 2026)

This folder is a copy of the Whisker reel framework as it was on 12 December 2026, after the voice upgrade you approved. Start with README.md for how to make an episode. These notes cover only the voices.

**One thing to do first:** rename `make.py.txt` to `make.py`. The copy tool isn't allowed to write a file called make.py on your PC, so it was saved under that name.

## Which files hold the voice code
You asked for voice.py and audio.py. The framework doesn't have files with those names. These are the real ones:

| What you asked for | Real file | What it does |
|---|---|---|
| voice.py | `whisker/voices.py` | Voice casting (`VOICES`), the TTS engines, `[mood]` tags (`MOODS`, `EDGE_MOODS`), automatic emotion (`auto_moods`), and the per-line clean-up chain |
| audio.py | `whisker/score.py` | Music, sound effects and the final mix: line levelling, ducking, the dry voice bus, the master |
| voice-casting config | `whisker/engine.py` (`CAST`) | Maps each character to a voice key, size and caption colour |
| (setup) | `setup.sh`, `make.py`, `README.md` | Install, model download, render commands |

There is no separate emotion or casting config file: emotion settings live at the top of `voices.py` and casting lives in `CAST` in `engine.py`. Some episodes add one-off characters in their own story file (for example `VOICES['kamla']`, `CAST['rani']`, `VOICES['pandit']`). All 48 story files are in `stories/`.

## What changed in the upgrade
You had three complaints: the voices sounded like they were "in a bathroom", Tiger sounded "like a lady speaking through him", and the voices weren't loud and clear enough. The fix came in three rounds.

1. **Echo removed.** The old mix put a 0.9 s reverb on every voice. Voices are now completely dry. Only music and effects get reverb.
2. **No more phasey pitch shifting.** Voices used to be pitch-shifted with ffmpeg rubberband (a phase vocoder), which made them sound hollow. Now, when a voice has to be higher or lower, Kokoro speaks it faster or slower and it is resampled (`asetrate`). That shifts pitch and voice size together, with no artifacts. Rubberband is only kept for a few voices that need pitch moved without changing voice size.
3. **Real child voices.** Tiger and the other kids now use real recorded-child voices from Microsoft's free edge-tts service, with no pitch shifting at all.
4. **Louder and more even.** Every phrase goes through a compressor and limiter, every line is levelled to the same speech loudness, and music and rain dip under speech. Reels now sit at about -12 to -12.5 LUFS (they were about -19).

## TTS engines and voices for each character
Two engines are used, and both are free.

- **Kokoro** (kokoro-onnx, runs offline on your CPU) for adults and the narrator.
- **edge-tts** (Microsoft neural voices, needs internet) for every child. There are only two English child voices (Ana, US, and Maisie, UK), so each child also gets its own pitch offset (Hz) and pace (%) to keep them distinct.

Global pace: `PACE = 0.9` slows every Kokoro voice by 10%, and `EDGE_PACE = -6` slows every edge voice by 6%.

| Character (CAST key → voice key) | Engine and voice | Speed | Pitch | Level / EQ notes |
|---|---|---|---|---|
| Narrator | Kokoro `bm_fable` | 0.92 | 1.0 | presence boost at 3 kHz |
| Whisker | Kokoro `bm_lewis` | 0.84 | 0.93 (deeper, resampled) | bass + 3.2 kHz boost, compressor, +3 dB |
| Tiger | edge `en-US-AnaNeural` | normal (-6%) | no shift | +0.5 dB |
| Mithu (`kitten`) | edge `en-GB-MaisieNeural` | +6% | +22 Hz | bright and tiny |
| Megh | edge `en-GB-MaisieNeural` | -8% | -28 Hz | quieter boy |
| Naya (ep22) | edge `en-US-AnaNeural` | +4% | +26 Hz | little cream cat |
| Tea boy (`boy`, ep36) | edge `en-US-AnaNeural` | +2% | -45 Hz | +2 dB |
| Little girl (`girl`, ep42) | edge `en-GB-MaisieNeural` | -4% | 0 | |
| Bruno | Kokoro `am_fenrir` | 0.95 | 0.82 (resampled) | +1 dB |
| Sultan | Kokoro `bm_daniel` | 0.95 | 1.06 | |
| Kaalu | uses Bruno's voice by default; some episodes give him `am_michael` | | | |
| Kesar | Bruno's voice, or `am_puck` at pitch 1.05 in later episodes | | | |
| Auntie / Amma / Kamla | Kokoro `hf_alpha` (Amma pitch 0.9, Kamla 0.95) | | | |
| Rani (ep40) | Kokoro `af_heart` | 0.88 | 0.97 | |
| Pandit-ji (ep23) | Kokoro `am_puck` | 1.2 | 1.2 (resampled) | |

"Speed" for Kokoro is multiplied by `PACE`. "Pitch" above 1 is higher, below 1 deeper.

## How emotion is picked
Kokoro and edge-tts have no emotion setting, so feeling comes from pace, pitch and loudness, changed phrase by phrase.

**Hand tags.** Inside any line, write a mood in square brackets. It lasts until the next tag:

```python
('t3', 'tiger', "[upset]Bruno took my fish head! [small]But... he's bigger than me."),
```

Moods: `neutral`, `excited`, `upset`, `angry`, `whine`, `small`, `sad`, `wonder`, `thinking`, `sure`. Captions never show the tags (`strip_moods`). Each phrase is spoken separately and joined with a short pause that depends on the mood.

**Kokoro voices** use `MOODS` in voices.py: speed multiplier, pitch multiplier, gain in dB, pause after the phrase. For example `sad` = 0.84x speed, 0.95x pitch, -1.5 dB, 0.36 s pause; `upset` = 1.12x, 1.06x, +1.5 dB, 0.14 s.

**Edge (child) voices** use `EDGE_MOODS`: rate %, pitch Hz, volume %. A real voice needs gentler moves, for example `excited` = +8%, +12 Hz; `sad` = -18%, -14 Hz, -20% volume; `wonder` = -16%, +4 Hz, -35% volume.

**Automatic moods.** Child lines with no tags get a mood per sentence from `auto_moods()`:
- a sentence with words like lost, sorry, alone, scared, hurt (and no "!") → `sad`
- ends with "!" and has words like took, stole, not fair, mine, thief → `upset`
- any other "!" → `excited`
- starts or ends with "..." → `small`
- everything else → `neutral`

Any hand tag in a line switches the automatic moods off for that line.

## How a line is processed (voices.py)
1. Text is split at mood tags.
2. Each phrase is spoken (Kokoro, or edge-tts as an MP3).
3. ffmpeg chain: pitch (resample or rubberband) → the character's EQ → `LEVEL` (compressor threshold -20 dB, ratio 2.5, then a limiter at 0.9) → 44.1 kHz.
4. Silence is trimmed, the phrase is levelled by RMS and the mood's gain is applied.
5. Phrases are joined with mood pauses and saved to `cache/vo/`. The cache key covers the text and all settings, so changing a voice re-renders only the lines it affects. Bump `CLEAN` to force everything to re-render.

## How the mix works (score.py)
- **Line levelling:** each line is set to the same speech loudness, `VO_RMS = 0.2` (RMS of the voiced part, not just the peak), plus the character's `gain_db`.
- **Dry voice bus:** no reverb or room on speech. A soft `tanh` ceiling catches the rare peak.
- **Ducking:** while anyone speaks, music drops to 32% (`MUSIC_DUCK = 0.68`) and rain and effects drop to 50% (`SFX_DUCK = 0.5`). The ducking curve is smoothed so it doesn't pump.
- Music (3 s reverb, 40% wet) and effects (1.4 s, 20% wet) keep their room sound.
- Final master: fade in and out, normalise the peak to 0.89. Result is about -12 to -12.5 LUFS.

## Setup on your PC
The framework was built for a Linux cloud container. On Windows it is easiest inside WSL (Ubuntu). Native Windows may also work if Python 3, ffmpeg and Cairo are installed, but that hasn't been tried.

1. Install Python 3.10+ and ffmpeg (with rubberband support; it is only needed for a few voices).
2. From this folder run `bash setup.sh`. It installs `kokoro-onnx edge-tts soundfile pycairo scipy pillow numpy`, downloads the fonts, and downloads the two Kokoro model files into `models/`:
   - `kokoro-v1.0.onnx` (about 310 MB)
   - `voices-v1.0.bin` (about 27 MB)
   Both come from https://github.com/thewh1teagle/kokoro-onnx/releases (tag `model-files-v1.0`).
3. edge-tts needs internet access to `speech.platform.bing.com`. No account or key is needed.
4. On a normal home connection, `_edge_raw()` uses your system's certificates. In the cloud container it also trusts the proxy certificate at `~/.ccr/ca-bundle.crt`. That file won't exist on your PC, so that step is simply skipped.
5. Render: `python3 make.py stories/ep01_mud.py reel 4` (one ~21 MB 1080p file in `out/ep01/`).

The `models/` and `cache/` folders are not included in this copy. setup.sh fetches the models, and the cache refills on the first render.
