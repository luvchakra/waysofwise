# Way of Vedas (Baba and Baby): production kit

Everything used to make the Baba and Baby / Way of Vedas episodes, copied from the Claude project's shared files on 2026-12-13.

## What's here

| Path | What it is |
|---|---|
| `animation-framework/` | The `bbanim` render engine (compose, characters, backgrounds, voice, audio, checks, mood tagger), per-episode extensions in `bbanim/ext/`, fonts in `assets/`, `setup.sh`, and the full how-to in its `README.md`. `archive/` is the pre-Season-3 engine. |
| `animation-framework/episodes/` | One JSON per episode (the source of truth for rendering): S1 `ep01`-`ep10`, S2 `s2e01`-`s2e08`, and S3-S6 episodes. `build/` holds the Python generators used to write the S3-S6 JSONs. |
| `stories/` | The prose story file for every episode (S1-S6). |
| `ep01-05.md`, `series-roadmap.md` | Early S1 scripts and the 10-season roadmap. |
| `admin/` | Voice-casting page generator, Hindi pronunciation test scripts, Instagram admin page (captions in `site/ig-episodes.json`, posters). |
| `instagram-helper/` | Local Instagram posting helper (`wotw_instagram.py`, installer, setup guide). It asks for tokens at runtime; none are stored here. |
| `instagram/` | Profile picture generator, profile images and bio. |
| `gallery/` | Season page template and the Vedas hub page. |
| `s3s4-handoff/`, `s4s6-handoff/` | Render handoff kits (wiring JSON, outlines, preview images). |
| `videos/voice-tests/ma/` | Voice audition clips for Ma. |

## Notes

- The request named Season 1 and 2 scripts. Seasons 3-6 scripts are included too because they live in the same framework and are part of the same kit.
- Music and sound effects are generated in code (`bbanim/audio.py`), and character and scene art is drawn in code (`bbanim/characters.py`, `bbanim/backgrounds.py`), so there are no separate music or art files.
- Voices are synthesized at render time (Kokoro models are downloaded by `setup.sh`; Edge voices are fetched online), so there are no voice clip folders beyond the auditions above.
- Not included: Python caches (`__pycache__`), and four screenshots the founder uploaded to the project chat (reference images, not production assets).
- Secrets: the files were scanned for API keys, tokens, passwords and credential files. None were found, so nothing was redacted. Cloudflare and Buffer credentials were never stored in the project files.

## Skipped files

No file was over 90 MB. All rendered videos (`.mp4`) were skipped, as requested. They stay in the project files under `baba-and-baby/videos/`:

| File | Size |
|---|---|
| `videos/ep01-who-switched-on-the-universe-v2.mp4` | 27.4 MB |
| `videos/ep01-who-switched-on-the-universe-v3.mp4` | 27.0 MB |
| `videos/ep01-who-switched-on-the-universe-v4.mp4` | 28.3 MB |
| `videos/ep01-who-switched-on-the-universe-v5.mp4` | 27.9 MB |
| `videos/ep01-who-switched-on-the-universe-v6.mp4` | 27.9 MB |
| `videos/ep01-who-switched-on-the-universe.mp4` | 25.0 MB |
| `videos/ep02-the-loot-box-trap-v2.mp4` | 25.8 MB |
| `videos/ep02-the-loot-box-trap.mp4` | 23.4 MB |
| `videos/ep03-the-tiffin-box-rule-v2.mp4` | 26.3 MB |
| `videos/ep03-the-tiffin-box-rule.mp4` | 24.2 MB |
| `videos/ep04-one-truth-many-names-v2.mp4` | 26.4 MB |
| `videos/ep04-one-truth-many-names.mp4` | 24.1 MB |
| `videos/ep05-same-vibe-same-team-v2.mp4` | 22.3 MB |
| `videos/ep05-same-vibe-same-team.mp4` | 20.9 MB |
| `videos/ep06-operation-sunrise-v2.mp4` | 25.2 MB |
| `videos/ep06-operation-sunrise.mp4` | 22.4 MB |
| `videos/ep07-the-river-roll-call-v2.mp4` | 26.4 MB |
| `videos/ep07-the-river-roll-call.mp4` | 23.7 MB |
| `videos/ep08-whos-out-there-v2.mp4` | 27.7 MB |
| `videos/ep08-whos-out-there.mp4` | 23.9 MB |
| `videos/ep09-the-frog-choir-v2.mp4` | 26.7 MB |
| `videos/ep09-the-frog-choir.mp4` | 24.2 MB |
| `videos/ep10-the-first-word-v2.mp4` | 25.9 MB |
| `videos/ep10-the-first-word.mp4` | 23.2 MB |
| `videos/ready/ep06-v2-page.mp4` | 14.4 MB |
| `videos/ready/ep07-v2-page.mp4` | 15.1 MB |
| `videos/ready/ep08-v2-page.mp4` | 16.1 MB |
| `videos/s2e01-heard-not-written-v3.mp4` | 26.3 MB |
| `videos/s2e01-heard-not-written.mp4` | 23.3 MB |
| `videos/s2e02-the-worlds-oldest-hard-drive-v2.mp4` | 22.5 MB |
| `videos/s2e02-the-worlds-oldest-hard-drive.mp4` | 20.6 MB |
| `videos/s2e03-how-old-is-old-v3.mp4` | 21.7 MB |
| `videos/s2e03-how-old-is-old.mp4` | 19.9 MB |
| `videos/s2e04-one-veda-four-boxes-v2.mp4` | 21.0 MB |
| `videos/s2e04-one-veda-four-boxes.mp4` | 19.3 MB |
| `videos/s2e05-the-four-floors-of-a-veda-v2.mp4` | 23.9 MB |
| `videos/s2e05-the-four-floors-of-a-veda.mp4` | 21.5 MB |
| `videos/s2e06-mandala-sukta-rik-v2.mp4` | 24.5 MB |
| `videos/s2e06-mandala-sukta-rik.mp4` | 22.2 MB |
| `videos/s2e07-six-helpers-of-the-veda-v2.mp4` | 25.3 MB |
| `videos/s2e07-six-helpers-of-the-veda.mp4` | 23.2 MB |
| `videos/s2e08-from-palm-leaf-to-pixel-v2.mp4` | 29.0 MB |
| `videos/s2e08-from-palm-leaf-to-pixel.mp4` | 25.6 MB |
| `videos/s3e01-the-dog-detective.mp4` | 30.0 MB |
| `videos/s3e02-talking-to-rivers.mp4` | 29.4 MB |
| `videos/s3e03-the-battle-of-ten-kings.mp4` | 30.2 MB |
| `videos/s3e04-the-boy-tied-to-the-post-v2.mp4` | 25.7 MB |
| `videos/s3e04-the-boy-tied-to-the-post.mp4` | 24.4 MB |
| `videos/s3e05-the-three-brothers.mp4` | 25.2 MB |
| `videos/s3e06-girls-who-wrote-the-veda.mp4` | 26.2 MB |
| `videos/s3e07-the-song-everyone-knows.mp4` | 24.5 MB |
| `videos/s3e08-the-healing-chant.mp4` | 27.4 MB |
| `videos/s4e01-same-lyrics-new-beat.mp4` | 24.9 MB |
| `videos/s4e02-where-music-was-born.mp4` | 27.8 MB |
| `videos/s4e03-the-dogs-who-sang-for-food.mp4` | 29.5 MB |
| `videos/s4e04-the-boy-who-told-the-truth.mp4` | 32.6 MB |
| `videos/s4e05-the-man-under-the-cart.mp4` | 29.6 MB |
| `videos/s4e06-the-salt-in-the-water.mp4` | 31.1 MB |
| `videos/s4e07-the-mystery-spirit.mp4` | 35.1 MB |
| `videos/s5e01-the-partridge-problem.mp4` | 30.4 MB |
| `videos/s5e02-the-fish-that-grew.mp4` | 34.1 MB |
| `videos/s5e03-dont-be-greedy-bro.mp4` | 33.7 MB |
| `videos/s5e04-graduation-day.mp4` | 37.0 MB |
| `videos/s5e05-five-layers-of-baby.mp4` | 31.7 MB |
| `videos/s5e06-lead-me-from-fake-to-real.mp4` | 25.1 MB |
| `videos/s5e07-the-cow-prize-debate.mp4` | 36.4 MB |
| `videos/s5e08-da-da-da.mp4` | 36.1 MB |
| `videos/s5e09-the-boy-who-argued-with-death.mp4` | 35.8 MB |
| `videos/s6e01-mother-earths-biggest-fan.mp4` | 34.7 MB |
| `videos/s6e02-family-group-chat-peace-treaty.mp4` | 29.3 MB |
| `videos/s6e03-varuna-is-the-third-person-in-the-room.mp4` | 28.6 MB |
| `videos/s6e04-the-plant-doctors.mp4` | 30.7 MB |
| `videos/s6e05-what-is-time.mp4` | 31.2 MB |
| `videos/s6e06-truth-alone-wins.mp4` | 30.6 MB |
| `videos/voice-tests/ep01-option-B-indian-neural-adults.mp4` | 27.1 MB |
