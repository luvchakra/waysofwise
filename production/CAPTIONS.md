# Captions and on-screen text: Instagram Reels safe zones (all series)

Applies to **every series**: The Ways of Whisker, The Way of Vedas, The Ways of Superstitions, and any new one.
Every renderer, caption tool and dub overlay reads `production/safe-zones.json` instead of hard-coding margins.

## Zones (fractions of a 1080x1920 frame)

| Zone | Size | Rule |
|---|---|---|
| Top | 0-14% | No text (Reels header, profile, audio label) |
| Bottom hard | last 22% | No text (caption, buttons) |
| Below captions | 58-78% | No voiceover captions: our web player shows the season line, episode title and nugget here (cards may still use it) |
| Left | 0-6% | No text |
| Right rail | last 13% | No text (like / comment / share rail) |
| Player rail | right of 80% | No captions or card words (our player's buttons on phones down to 320 px wide) |

Captions go in one of four slots: `top` 14-25%, `upper_mid` 25-36%, `lower_mid` 36-47%, `low` 47-58%, words within x 14.8-80%.
The founder, 2026-12-15: the player's title and the line under it stay as they are; voiceover captions must never overlap
them or anything else, so captions end at `text_area.captions_y1` (58%), not at 78%.

## Placement rule

1. Per shot, take the shot's main-content box (characters, faces, diagrams, labels drawn into the art).
2. Use the first slot, in the order above (a story's `sub=` slot first), whose caption box overlaps that main content
   by under 5% and covers no face. If none qualifies, use the slot with the least overlap.
3. Keep the slot for the whole shot. Max 2 lines, 44-64 px. A line that won't fit in 2 lines is split into
   2-line pages (at sentence ends, then commas, then words), each shown for its share of the words. Never
   let a caption grow past its slot.
4. Draw a translucent backing plate (black 45%, 24 px radius) behind captions.
5. Title, source and lesson cards: art may fill the frame, words stay in the text area.

## Series notes

- **Whisker**: captions sit at about 15-30% (top slot, up to 4 lines); accepted as the series exception.
- **Superstitions, English, Science, Numbers** (wos/eng/sci/num engines): the engine picks the slot per shot from where every character and head is, and pages long lines (`caption_pages`). Until 2026-12-15 eng/sci/wos let a long line run to 3-7 lines, which pushed low-slot captions down over the player's title (English S1E1); episodes rendered before then can still show that.
- **Vedas**: the engine (production/vedas/animation-framework/bbanim/safecap.py) picks the slot per shot from the characters and busy background art, pages long lines 2 at a time, and writes a clean copy with every render.

## Characters and key props (scene check)

The founder 2026-12-19: every new video must keep to the Instagram safe zones, and characters must not cover the
props being talked about. `safe-zones.json` → `key_content` holds the rule; `production/tools/scene_guard.py`
checks one frame:

- every character's visible pixels stay inside x 0.06–0.87 (clear of the edge and the Reels / player button
  rail) and below y 0.14; the top 35% of each character (the face) stays above y 0.78 (the Reels caption band);
- a character may be hidden by characters in front of it for at most 30%, a key prop for at most 25%;
- characters fading, walking (`to=` during `move=`), or walking in or out of the picture are skipped.

Cairo series (English, Money, Numbers, Science, Superstitions, Whisker): `production/tools/scene_check.py`
draws each character and each prop of a shot on its own layer through the shot's camera, every 0.75 s, and
hands them to `scene_guard.check`. A prop is a key prop in a shot when a word of its name is said in that shot
(prop `jar` while someone says "the jar"). Where it runs:

- `make.py <story> reel | video | part` checks first and stops before rendering; `make.py <story> scene` only checks;
- the Caption guard workflow runs `scene_check.py --estimate changed` on every pull request: every story of each series with
  a changed file, or of all series when a shared file changed, one story per core (timings guessed from
  the text, no voices needed).

Episodes made before the check are listed in `production/tools/scene_baseline.json`: their problems are
printed but don't fail, so an old episode can still be re-rendered. A new episode id fails until it is fixed.
Do not add new ids to the baseline.

Computers (Blockpur): `render.py safecheck <id>` records the same items in its own renderer and runs before
every render in `.github/workflows/comp-blockpur.yml`.

## Checking

`production/tools/caption_guard.py` lays out every spoken line of every story in every cairo framework (no voicing
or rendering needed) and fails if a caption page needs more than 2 lines, goes below the minimum font, or leaves the
text area in any slot. The "Caption guard" workflow runs it on every pull request that touches production/ or
season.html. Each engine also refuses to draw such a caption at render time (`safezone.assert_inside`). A new series
framework with a `safezone.py` must be added to `FRAMEWORKS` in the guard, or the guard fails.

`production/tools/player_guard.js` (same workflow) builds the player's top bar, title block and button rail from
season.html's real CSS, fills it with every published episode's title and nugget, and measures it on reference screens
(Pixel 7, iPhone 14 Pro Max, iPhone 13 mini, Galaxy S8/S9+, iPad Mini, 1280x720, 1920x1080). It fails if the title
block starts above 58%, the rail starts left of 80% or the top bar reaches below 14% of the picture. Small 16:9 phones
(iPhone SE) are not covered: there a long title and nugget reach the middle of the picture.

`production/safe_zones.py <video.mp4>` OCRs burned-in text and fails when text enters a no-text zone.
Run it on every new or re-rendered episode before upload.

## "Full text" copies (admin download)

The admin page offers two downloads per episode: **With captions** (`<key>`, the video as it plays) and
**Full text**, made on the spot by the admin's own device (`fulltext.js`, nothing stored): the captioned video with the player's words burned in: series name,
"Season N · Episode N", title (Yatra One) and moral (Kalam Bold), bottom-left on a dark fade, inside the
text area (ends at 78%, words within tall_phone x). The block fades out whenever a caption sits in
the low slots. The times come from R2 `times/<key>.json`, which publishing makes from the caption-free render
(`production/tools/caption_times.py`) before deleting that render.
