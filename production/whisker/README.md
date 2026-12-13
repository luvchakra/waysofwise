# Whisker & Tiger: the whole project's code

This is a copy of everything that makes the Whisker & Tiger reels and The Ways of the Wise website, as of 12 December 2026. It covers the code, tools, configs and notes. It leaves out the videos. Use it as a starting point for other series: swap the cast, sets and stories, and keep the engine, voices and pipeline.

## Layout
| Folder | What it is |
|---|---|
| `framework/` | The reel engine. Story file in, finished 1080x1920 reel out. Read `framework/README.md` first, then `framework/NOTES.md` for the voices. **Rename `make.py.txt` to `make.py`.** |
| `framework/whisker/` | The engine package: `art.py` (characters drawn in code), `sets.py` (the alley and other scenes), `engine.py` (shots, cameras, captions, title, lesson and source cards, `CAST`), `voices.py` (TTS, casting, emotion), `score.py` (music, effects, final mix), `quotes.py` (Tao Te Ching / Zen source quotes per episode). |
| `framework/stories/` | All 48 episode scripts (`ep01_mud.py` ... `ep48_fluff.py`). Each is a full example. Later ones double as libraries of props and sets (see `docs/reusable-pieces.md`). |
| `tools/gallery/` | Scripts that encoded episodes and built the claude.ai gallery pages: `enc.sh` (1080p 2-pass ~23 MB encode with a length check), `ingest.py` / `next.sh` (inbox to gallery), `retro.py` / `one.sh` (add a source card to an old master), `calm.py` (fade controls in full screen), `mkpage4.py` (per-season pages), `swap.py`, `state.json` and `seasons/*.json` (episode lists with titles, captions, posters). |
| `tools/episode-metadata/` | One `epNN.json` (title, season, length, blurb, nugget, source quotes) and `epNN.jpg` poster for episodes 6-48. Episodes 1-5 are in `tools/gallery/seasons/s1-episodes.json`. |
| `website/` | The Ways of the Wise site (hub, Whisker seasons feed, Vedas). See `docs/website.md`. |
| `docs/` | `stories-and-captions.md` (all 48 titles and topics, seasons, caption and YouTube title style, cast), `reusable-pieces.md` (what to borrow from which episode, plus lessons), `website.md`. |

## Making a new series from it
1. Run `bash framework/setup.sh` on Linux or WSL. It installs the Python packages, fonts and Kokoro voice models.
2. Characters: add palettes in `whisker/art.py` and entries in `CAST` (`engine.py`) and `VOICES` (`voices.py`). A story file can also add them for one episode only, as ep38 and ep40 do.
3. Scenes: build on `whisker/sets.py`, or put a set function in the story file.
4. Copy `stories/ep01_mud.py`, write the lines (with `[mood]` tags if you want them) and shots. Then run `python3 make.py stories/epNN_x.py sheet` to check framing, and `python3 make.py stories/epNN_x.py reel 4` to render.
5. Everything is free: art by pycairo, music by numpy, voices by Kokoro (offline) and edge-tts (online, for child voices). No paid APIs.

## Not included
- **Videos (about 9.5 GB):** 48 full masters in the project's whisker-reels folder (8.6 GB; episodes 1-35 there have no source card), 37 smaller 1080p encodes with the source card in whisker-reels/with-source (792 MB), and the voice test clips in whisker-reels/clean-voices (103 MB). They can be copied on request.
- `clean-voices/framework-pending/`: an older draft of the voice code, already merged into `framework/`.
- Screenshots uploaded to the project chat, and the Kokoro model files (`setup.sh` downloads them).
- Secrets: none are in the code. Cloudflare and Vercel keys live in the cloud environment settings.
