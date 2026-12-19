# Production kits

**Before any new video is made or an existing one is updated, read [../docs/rules/episodes.md](../docs/rules/episodes.md) and your series file in [../docs/rules/series/](../docs/rules/series/)** (Kunal, 2026-12-19). The repo's Claude hook blocks render, publish and production edits until a session has read them.

Everything needed to make episodes lives here, so no one needs Kunal's PC. Copied from his PC on 2026-12-13 (zips and checksums also kept in the project files under `production-kits/`).

| Folder | What it is |
|---|---|
| `CAPTIONS.md`, `safe-zones.json`, `safe_zones.py` | The caption and on-screen text rule for every series (Instagram Reels safe zones). Every renderer reads these. |
| `whisker/` | Full Whisker pipeline: engine (`framework/whisker/`), `framework/make.py.txt` (rename to `make.py`), all 48 stories (`framework/stories/`), gallery tools, episode metadata, docs. Art is drawn in code (pycairo); voices are made at render time (Kokoro / edge-tts). Start with `whisker/README.md`. |
| `science/` | Science engine (`framework/wos/`), `framework/make.py.txt`, `SCIENCE.md`, `NOTES.md`, edge-tts voice caches, `edge-fetch/`, and the `rnd-3d/` test. Only stories ep01 and ep02 were on the PC; ep03-ep30 come from the Science project's files. |
| `voice-cache/` | Voice-fetch leftovers from earlier Science and caption-fix sessions (`_edge_epNN`, `_caption_fix_edge`, ...): fetch scripts, `needed.json` and mp3/txt clips. |
| `avatars/make_avatars.py` | The Account page's profile pictures, one section per series (its cast) plus the animals. Draws each character as `img/avatars/<id>.svg` and writes the list into `config.js` (`AVATAR_SECTIONS`). **New series:** add 3-6 of its characters to `CAST` and a section to `SECTIONS`, then run it from the repo root; `sheet.html` shows a preview. Never rename or remove an id already in use. |
| `tools/wotw_instagram.py` | Instagram Reels posting tool. Tokens are never in the file; it keeps them in `~/.wotw-instagram/config.json` on the machine that runs it. |
| `tools/added_guard.js` | **Publishing an episode:** its entry in the series list (`episodes.json`, `sci.json`, ...) needs `"added": "YYYY-MM-DDTHH:MM:SSZ"`, the UTC time it goes live (`date -u +%Y-%m-%dT%H:%M:%SZ`). The site shows a red **New episode** badge for 7 days after it; behind a feature flag the 7 days start when the flag goes on. The Caption guard check fails a PR whose episode has no `added`. |
| Vedas | The Vedas renderer was never saved anywhere (no scripts or caption-free art exist, on the PC or in the cloud). The Vedas re-caption tool will live in `vedas/`. |

Finished videos are not kept in git. Science wos01-08, wos11-29 (with gaps) and their originals from the PC are archived in the project files under `production-kits/finished-videos/science/`. They live in the R2 bucket `waysofwise-media-apac` (`whisker/`, `vedas/`, `science/`; clean copies with no on-screen text under `clean/<series>/`).
