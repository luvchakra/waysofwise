# Whisker captions: Instagram safe zones

Every Whisker episode is a 1080x1920 (9:16) video with the English captions burned in. Episodes are
posted to Instagram Reels as well as played on the site, so the captions must stay clear of the parts of the
frame that Instagram covers, and off the characters.

## The rule (all new and re-made episodes)

| Zone | Height | Width | What goes there |
| --- | --- | --- | --- |
| Top | 0-14% | full | Nothing. Instagram shows the profile, follow button and title here. |
| Caption band | 14-31% | 14.8-85.2% (x 160-920 px) | Captions: at most 4 lines, centred, white with a dark outline/shadow. First line at 14.8% (y = 284 px). |
| Picture | 31-65% | full | The characters and the action. No captions. Keep faces out of the right 13% between 40% and 65%. |
| Right rail | 40-65% | 87-100% | Nothing important. Instagram's like/comment/share buttons sit here. |
| Bottom | 65-100% | full | Background only. Instagram's caption, audio line and labels cover it. |

- Narrator lines in italics, character lines upright (the Hindi captions follow the same split).
- Longer lines wrap to a fourth line rather than growing into the picture; split a line that needs five.
- Title card and closing lesson card are full-frame designs and may use 14-56%, still never the top 14% or bottom 35%.
- Stage the scene so characters stand in the 31-65% picture band, with props (not faces) under the caption band.

## Where the renderer enforces it

`production/whisker/framework/whisker/engine.py`:

- `SAFE` (text margins) starts at top 270, bottom 1248, left 160, right 920 px (left/right = `tall_phone`: a 20:9 phone filling the screen crops about 15% per side) and is tightened, never loosened, by
  `production/safe-zones.json` when the engine loads (`_load_safe()`).
- Captions in `sub='top'` mode start at `CAP_TOP_Y` = 330 px (baseline of the first line), the same place as the 48
  published episodes. `sub='bottom'` puts the last line at the bottom of the lower picture band (65%), never lower.
- `caption_size()` keeps every caption within `CAP_MAX_LINES` = 4 lines: a longer line shrinks the font from 48 px
  (down to 40 px) instead of growing into the picture.

## Checking an episode before upload

```
pip install rapidocr_onnxruntime pillow
python3 production/safe_zones.py ep49.mp4 --series whisker
```

It reads the margins from `production/safe-zones.json` (shared by all series, see `production/CAPTIONS.md`), reads the
burned-in text once a second and lists any text under Instagram's UI (error, exit code 1) or in the soft bottom band
(warning). `--series whisker` allows 4 caption lines instead of the shared 2; moments with more lines are listed but
don't fail (the title and lesson cards always show up there). Shop signs and other painted text also show up; check
those by eye.

## Status of the existing 48 episodes (checked 2026-12-13)

All 48 published episodes were measured (episode 1 frame by frame, the rest from their posters): captions sit at
14.8-30.5% of the height and 6-86% of the width, inside the caption band, with the cats below. A few long
narrator lines run to 5 lines (still above 31%); new episodes should split those. No re-render
was needed. Whisker has no caption-free masters in the cloud, so moving burned-in text would mean painting it out
of every frame.

## Site player

`season.html` `capPlace()` puts the Hindi caption band over the English one at 12.5-32% of the displayed
picture (closing card 23.5-55.5%). If the caption band above changes, change `capPlace()` and the Hindi
`.vtt` `line:` settings with it.

## Tall phones (added 2026-12-13)

Instagram fills a 20:9 phone screen with a 9:16 video by cropping about 15% off each side, so words must stay inside
x 14.8-85.2% (`tall_phone` in `production/safe-zones.json`). The renderer wraps captions to that width; `safe_zones.py`
warns about text outside it. The 48 published episodes were made before this: their longest caption lines reach
6-86% of the width, so the first and last letters can be cut on tall phones in Instagram (not on the site, which shows the
whole frame).
