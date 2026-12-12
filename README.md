# The Ways of the Wise

Static website for two animated story series: **The Ways of Whisker** and **The Way of Vedas**.
It is a copy of the claude.ai artifact pages, adapted to run on GitHub Pages.

## Pages

| File | What it is |
| --- | --- |
| `index.html` | Home page: pick a series |
| `whisker.html` | Whisker season shelf |
| `season.html?s=N` | Reels-style feed for Whisker season N (swipe up, seek bar, full screen, Auto next and Audio only toggles remembered per browser, lock-screen controls). Add `#ep05` to open an episode |
| `vedas.html` | Vedas season shelf (episodes still open on claude.ai) |
| `admin.html` | Paywall settings: per episode, video and audio can each be Free (default) or Members. Password protected |

## Data

- `episodes.json`: every Whisker episode. `season` picks its season page, `video` is the file name of its video, `poster` its still, and optional `audio` a smaller audio-only file (e.g. `ep05.m4a`) used by Audio only mode.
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

## Audio only and background play

- **Audio only** (headphones button) plays the soundtrack over the poster. It uses `audio` when an episode lists one, otherwise the video file.
- Lock-screen and notification controls (title, poster, play/pause, 10 s skips, next/previous) come from the Media Session API.
- In video mode, when the page goes to the background the feed switches to the soundtrack at the same moment and back to video on return. Auto next keeps going in the background.
- iPhone Safari often pauses video when the phone locks, before the page can switch; Audio only mode is the reliable way to listen with the screen off there.

## Paywall (Vercel functions)

- `api/video.js` gives each episode a short-lived link (`<id>.mp4` or `<id>.m4a`), or 402 when that part is for members.
- `api/paywall.js` reads the flags (public) and saves them (admin password only).
- Flags live in Vercel Edge Config under the key `paywall`, e.g. `{"ep05": {"video": true}}`. Anything not listed is free.
- `lib/shared.js` lists the environment variables. `isMember()` there is where a login/subscription check goes; for now nobody is a member, so a part marked Members is closed to everyone.
