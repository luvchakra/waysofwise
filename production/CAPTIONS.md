# Captions and on-screen text: Instagram Reels safe zones (all series)

Applies to **every series**: The Ways of Whisker, The Way of Vedas, The Ways of Superstitions, and any new one.
Every renderer, caption tool and dub overlay reads `production/safe-zones.json` instead of hard-coding margins.

## Zones (fractions of a 1080x1920 frame)

| Zone | Size | Rule |
|---|---|---|
| Top | 0-14% | No text (Reels header, profile, audio label) |
| Bottom hard | last 22% | No text (caption, buttons) |
| Bottom soft | 65-78% | Text only if no higher slot is free |
| Left | 0-6% | No text |
| Right rail | last 13% | No text (like / comment / share rail) |

Captions go in one of four slots inside the text area: `top` 14-27%, `upper_mid` 27-40%, `lower_mid` 52-65%, `low` 65-78%.

## Placement rule

1. Per shot, take the shot's main-content box (characters, faces, diagrams, labels drawn into the art).
2. Use the first slot, in the order above, whose caption box overlaps that main content by under 5%.
   If none qualifies, use the slot with the least overlap.
3. Keep the slot for the whole shot. Max 2 lines, 44-64 px. A line that won't fit in 2 lines is split into
   2-line pages (at sentence ends, then commas, then words), each shown for its share of the words. Never
   let a caption grow past its slot: below 78% is where Reels/Shorts and our own player draw the title.
4. Draw a translucent backing plate (black 45%, 24 px radius) behind captions.
5. Title, source and lesson cards: art may fill the frame, words stay in the text area.

## Series notes

- **Whisker**: captions sit at about 15-30% (top slot, up to 4 lines); accepted as the series exception.
- **Superstitions, English, Science, Numbers** (wos/eng/sci/num engines): the engine picks the slot per shot from where every character and head is, and pages long lines (`caption_pages`). Until 2026-12-15 eng/sci/wos let a long line run to 3-7 lines, which pushed low-slot captions down over the player's title (English S1E1); episodes rendered before then can still show that.
- **Vedas**: the engine (production/vedas/animation-framework/bbanim/safecap.py) picks the slot per shot from the characters and busy background art, pages long lines 2 at a time, and writes a clean copy with every render.

## Checking

`production/tools/caption_guard.py` lays out every spoken line of every story in every cairo framework (no voicing
or rendering needed) and fails if a caption page needs more than 2 lines, goes below the minimum font, or leaves the
text area in any slot. The "Caption guard" workflow runs it on every pull request that touches production/ or
season.html. Each engine also refuses to draw such a caption at render time (`safezone.assert_inside`). A new series
framework with a `safezone.py` must be added to `FRAMEWORKS` in the guard, or the guard fails.

The web player (season.html) keeps its title block inside the bottom 22% of the picture once an episode plays
(`META_BAND`, dropping the nugget, then wrapping, then the season line if needed); the guard fails if `META_BAND` and
safe-zones.json disagree.

`production/safe_zones.py <video.mp4>` OCRs burned-in text and fails when text enters a no-text zone.
Run it on every new or re-rendered episode before upload.

## "Full text" copies (admin download)

The admin page offers two downloads per episode: **With captions** (`<key>`, the video as it plays) and
**Full text** (`text/<key>`): the captioned video with the player's words burned in: series name,
"Season N · Episode N", title (Yatra One) and moral (Kalam Bold), bottom-left on a dark fade, inside the
text area (ends at 78%, words within tall_phone x). Made by `production/tools/fulltext.py <id> captioned.mp4 out.mp4
[--clean clean.mp4]`; with the clean copy it fades the block out whenever a caption sits in the low slots.
The "Full text videos" workflow runs every 2 hours and re-makes any episode whose captioned or clean video in R2 is newer than its Full text copy.
