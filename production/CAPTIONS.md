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
3. Keep the slot for the whole shot. Max 2 lines, 44-64 px, long lines shrink rather than overflow.
4. Draw a translucent backing plate (black 45%, 24 px radius) behind captions.
5. Title, source and lesson cards: art may fill the frame, words stay in the text area.

## Series notes

- **Whisker**: captions sit at about 15-30% (top slot, up to 4 lines); accepted as the series exception.
- **Science**: the engine (production/science/framework/wos/safezone.py) picks the slot per shot from where every character and head is; very long lines may take 3 lines at 44 px.
- **Vedas**: the engine (production/vedas/animation-framework/bbanim/safecap.py) picks the slot per shot from the characters and busy background art, pages long lines 2 at a time, and writes a clean copy with every render.

## Checking

`production/safe_zones.py <video.mp4>` OCRs burned-in text and fails when text enters a no-text zone.
Run it on every new or re-rendered episode before upload.

## "Full text" copies (admin download)

The admin page offers two downloads per episode: **With captions** (`<key>`, the video as it plays) and
**Full text** (`text/<key>`): the captioned video with the player's words burned in: series name,
"Season N · Episode N", title (Yatra One) and moral (Kalam Bold), bottom-left on a dark fade, inside the
text area (ends at 78%, words within tall_phone x). Made by `production/tools/fulltext.py <id> captioned.mp4 out.mp4
[--clean clean.mp4]`; with the clean copy it fades the block out whenever a caption sits in the low slots.
The "Full text videos" workflow runs every 2 hours and re-makes any episode whose captioned or clean video in R2 is newer than its Full text copy.
