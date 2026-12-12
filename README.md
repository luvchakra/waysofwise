# The Ways of the Wise

Static website for two animated story series: **The Ways of Whisker** and **The Way of Vedas**.
It is a copy of the claude.ai artifact pages, adapted to run on GitHub Pages.

## Pages

| File | What it is |
| --- | --- |
| `index.html` | Home page: pick a series |
| `whisker.html` | Whisker season shelf |
| `season.html?s=N` | Reels-style feed for Whisker season N (swipe up, seek bar, full screen, Auto next on/off remembered per browser). Add `#ep05` to open an episode |
| `vedas.html` | Vedas season shelf (episodes still open on claude.ai) |

## Data

- `episodes.json`: every Whisker episode. `season` picks its season page, `video` is the file name of its video, `poster` its still.
- `vedas.json`: Vedas episodes (links to claude.ai pages).
- `img/`: posters.

## Videos

The videos are not in this repository. `config.js` decides where they come from:

- `VIDEO_BASE`: a public URL folder holding `ep01.mp4`, `ep02.mp4`, ...
- `VIDEO_API`: for a paywall later. When set, the page asks this endpoint for each episode
  (`?id=ep05`) and expects `{"url": "...", "ttl": 300}` with a short-lived signed link, or 401/402
  when the viewer may not watch. Videos can then sit in a private bucket.

## Adding an episode

1. Upload `epNN.mp4` to the video host.
2. Add `img/epNN.jpg`.
3. Add a row to `episodes.json` with `id`, `n`, `title`, `len`, `poster`, `nugget`, `season` and `video`.

## Differences from the claude.ai version

- The Instagram Post button is left out: it needs the Claude desktop app.
- Download HD opens the video file in a new tab instead of using the Claude save dialog.
