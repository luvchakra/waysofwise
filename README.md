# The Ways of the Wise

Static website for the animated story series of The Ways of the Wise: old wisdom (**The Ways of Whisker**, **The Way of Vedas**, **The Ways of Superstitions**) and school lessons as stories (**The Ways of English**, **The Ways of Science**, **The Ways of Computers**, **The Ways of Numbers**).
It is a copy of the claude.ai artifact pages, adapted to run on GitHub Pages.

**Rules for anyone (or any Claude session) working here: [CLAUDE.md](CLAUDE.md) and [docs/rules/](docs/rules/).** Read them before changing the site or making or updating any video.

## Deploys

Only `main` deploys. `vercel.json` sets `git.deploymentEnabled` to `{"**": false, "main": true}`, so pushes to work branches (including `claude/*`) make no Vercel preview. This keeps the project under the free plan's 100 deployments a day. Test changes locally, then merge; the merge to `main` is the deploy. Temporary preview-only commits (upload helpers and the like) no longer get a deployment, so run such helpers from `main` briefly or another way.

Scripts, `.json` and `.css` are served with `max-age=0, must-revalidate`, and `sw.js` fetches them with `cache: 'no-cache'`, so a new page never runs with an older copy of a shared script such as `browse.js` or `config.js`. (A stale `browse.js` with no key for a new series throws in `load()` and leaves that series page on the loader.) The `?v=` on the shared `<script>` tags was bumped once for that change; it doesn't need bumping on every edit.

## Pages

| File | What it is |
| --- | --- |
| `/` | Home page: pick a series |
| `/whisker` | Whisker season shelf |
| `/season?s=N` | Reels-style feed for Whisker season N (swipe up, seek bar, full screen, Auto next and Audio only toggles remembered per browser, lock-screen controls). Add `#ep05` to open an episode |
| `/vedas` | Vedas season shelf. Episodes play in `/season?series=vedas&s=N` (`VEDAS_ON_SITE` in `config.js`; false sends them back to claude.ai) |
| `/superstitions` | The Ways of Superstitions season shelf (Kaalu and Tara). Episodes play in `/season?series=superstitions&s=N` (`SCIENCE_ON_SITE` in `config.js`). Inside the code the series key is still `science` (`science.json`, R2 `science/<id>.mp4`, ids `wos01`...). `?series=science` is an old address and still opens Superstitions |
| `/science` | The Ways of Science season shelf (Mili, Gappu, Chipku the gecko and Dabba the robot; school science as stories). Episodes play in `/season?series=sci&s=N` (`SCI_ON_SITE` in `config.js`). Series key `sci` (`sci.json`, R2 `sci/<id>.mp4` and `clean/sci/<id>.mp4`, ids `sci01`..., posters `img/sci/`) |
| `/english` | The Ways of English season shelf (Rumi, Bittu and Myna Ma'am at Shabdpur Junction; school English as stories). Episodes play in `/season?series=eng&s=N` (`ENG_ON_SITE` in `config.js`). Series key `eng` (`eng.json`, R2 `eng/<id>.mp4` and `clean/eng/<id>.mp4`, ids `eng01`..., posters `img/eng/`) |
| `/computers` | The Ways of Computers season shelf (Kabir, his sister Chutki, Mausa-ji the mouse and Pixel the screen sprite; school computer studies as stories). Episodes play in `/season?series=comp&s=N` (`COMP_ON_SITE` in `config.js`). Series key `comp` (`comp.json`, R2 `comp/<id>.mp4` and `clean/comp/<id>.mp4`, ids `cmp01`..., posters `img/comp/`). Episodes are made with `production/comp/framework` |
| `/numbers` | The Ways of Numbers season shelf (Noor, her brother Babloo, Gilli the palm squirrel and Shunya the talking zero at Dadi's Ek Number Kirana Store; school maths as stories). Episodes play in `/season?series=num&s=N` (`NUM_ON_SITE` in `config.js`). Series key `num` (`num.json`, R2 `num/<id>.mp4` and `clean/num/<id>.mp4`, ids `num01`..., posters `img/num/`). Episodes are made with `production/num/framework` |
| `/money` | The Ways of Money season shelf (Chavanni, a retired 25-paise coin who lives in Nani's gullak, with Ira and her brother Monty; money and personal finance as stories, from the finance Olympiads and school books). Episodes play in `/season?series=mon&s=N` (`MON_ON_SITE` in `config.js`). Series key `mon` (`mon.json`, R2 `mon/<id>.mp4` and `clean/mon/<id>.mp4`, ids `mon01`..., posters `img/mon/`) |
| `/library` | Your library: Continue watching, Shared with you, History (by day, remove or clear), Your shares, Purchases |
| `/e/<id>` | Short share link (`api/e.js`): link preview for WhatsApp/Instagram/X, then opens the episode. `?t=42` starts at 0:42, `?r=<code>` says who shared it |
| `/admin` | Paywall settings: per episode, video and audio can each be Free (default) or Members. Password protected |

## Data

- `episodes.json`: every Whisker episode. `season` picks its season page, `video` is the file name of its video, `poster` its still, and optional `audio` a smaller audio-only file (e.g. `ep05.m4a`) used by Audio only mode.
- `vedas.json`: Vedas episodes. `id` is `v01`...`v10` (Season 1) and `s2e01`... (Season 2); the video API serves them from `vedas/<id>.mp4` in R2. `artifact` keeps the old claude.ai link.
- `science.json`: The Ways of Superstitions episodes. `id` is `wos01`, `wos02`, ...; the video API serves them from `science/<id>.mp4` in R2.
- `eng.json`: The Ways of English episodes. `id` is `eng01`, `eng02`, ... (3 seasons of 10 planned); the video API serves them from `eng/<id>.mp4` in R2. Database id checks for `eng` ids: `supabase/020_eng_series.sql`. Render kit: `production/eng/`.
- `sci.json`: The Ways of Science episodes. `id` is `sci01`, `sci02`, ... (3 seasons of 10 planned); the video API serves them from `sci/<id>.mp4` in R2. Database id checks for `sci` ids: `supabase/020_eng_series.sql` (it covers both new series).
- `comp.json`: The Ways of Computers episodes. `id` is `cmp01`, `cmp02`, ... (3 seasons of 10 planned); the video API serves them from `comp/<id>.mp4` in R2. Database id checks for `cmp` ids: `supabase/021_comp_series.sql` (run after 020). Render kit: `production/comp/`.
- `num.json`: The Ways of Numbers episodes. `id` is `num01`, `num02`, ... (3 seasons of 10 planned); the video API serves them from `num/<id>.mp4` in R2. Database id checks for `num` ids: `supabase/022_num_series.sql` (run after 021). Render kit: `production/num/`.
- `mon.json`: The Ways of Money episodes. `id` is `mon01`, `mon02`, ... (3 seasons of 10 planned); the video API serves them from `mon/<id>.mp4` in R2. Database id checks for `mon` ids: `supabase/024_mon_series.sql` (run after 022).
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
4. Burned-in captions must sit in the Instagram Reels safe zones (Whisker: `production/whisker/SAFE-ZONES.md`). Check the video first with `python3 production/safe_zones.py epNN.mp4`; it exits 1 if any text falls where Instagram covers the frame.

## Differences from the claude.ai version

- The Instagram Post button is left out: it needs the Claude desktop app.
- Download HD opens the video file in a new tab instead of using the Claude save dialog.

## Player controls (all series, all episodes)

- **One tap** on the video plays or pauses it straight away (also in full screen). A quick **double tap** on the left or right third skips 10 s back or forward and keeps playing.
- A YouTube-style **control bar** sits at the bottom of every episode: play/pause button, elapsed time, a large seek bar you can drag, and the episode length.
- These live in `/season` (`.ctl`, `tapAt()`, `ppIcon()`), which every series feed uses, so new episodes and new series get them automatically.

## Audio only and background play

- **Audio only** (headphones button) plays the soundtrack over the poster. It uses `audio` when an episode lists one, otherwise the video file.
- Lock-screen and notification controls (title, poster, play/pause, 10 s skips, next/previous) come from the Media Session API.
- In video mode, when the page goes to the background the feed switches to the soundtrack at the same moment and back to video on return. Auto next keeps going in the background.
- iPhone Safari often pauses video when the phone locks, before the page can switch; Audio only mode is the reliable way to listen with the screen off there.

## Paywall, sign-in and members

- Viewers sign in on `/account` with an emailed link (Supabase Auth). `auth.js` holds the session and sends its token to the API.
- Signed-out visitors get only the public pages (landing `/`, `/parents`, `/privacy`, `/terms`, and `/account` to join or log in) and can't play anything. `gate.js data-guard` sends them from the series, episode, library and admin pages straight to the log-in page (`/account`), remembering the page; a shared `/e/<id>` link keeps its preview and works the same way, and signing in on `/account` goes straight back to the remembered page. While signed in, `gate.js` also checks the session with Supabase when the page opens, when the tab comes back into view and every 5 minutes: if the sign-in ran out or was ended on the server (or this browser signed out in another tab), the viewer is sent to the log-in page with `?ended=1` and comes back to where they were after logging in.
- `api/video.js` gives each episode a short-lived signed R2 link (`<id>.mp4` or `<id>.m4a`), 401 when the viewer is not signed in (token checked against Supabase's JWT keys, or `/auth/v1/user`), or 402 when that part is for members.
- `api/paywall.js` reads the flags (public) and saves them (Supabase admins only, from `/admin`).
- Supabase project `uunbndrocnohsicgiqdm`: table `profiles` (one row per signed-in viewer: `is_admin`, `membership_status`, `member_until`, payment provider ids), table `paywall` (per-episode `video_locked`, `audio_locked`), functions `is_member()`, `is_admin()`, `get_paywall()`, `set_paywall()`, `my_account()`.
- `isMember()` in `lib/shared.js` is the single subscriber check. It asks Supabase `is_member()`: an active membership (or admin). When Razorpay/Stripe is added, its webhook only needs to set `membership_status = 'active'` and `member_until` on the viewer's profile.
- Videos live in the private R2 bucket `waysofwise-media-apac` (Asia-Pacific, close to viewers in India).
- Environment variables on Vercel: `R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, `R2_BUCKET`.

## Watch history, resume and sharing

- `progress.js` keeps every episode's position in the browser (`wotw.prog`), so resume is instant and works signed out. The feed picks up where you left off, the episode list shows red progress bars and "Watched", and the home page shows "Continue watching".
- Signed-in viewers sync to Supabase in batches: every 20 s while something changed, on pause, end and swipe, and when the page is hidden or closed (`keepalive`). One call carries every changed episode; history from before signing in goes up on the first sign-in.
- Supabase (`supabase/002_library.sql`, applied to the live project): `watch_progress` (one row per viewer per episode: position, duration, finished, plays, first and last watched, hidden), `shares`, `share_opens`, `entitlements` (purchases, filled by the payment webhook later), plus `profiles.share_code`; `003_profile_platform_shares.sql` keeps sharer names out of shares and adds `my_profile()` (the viewer's own name, email, join date and watch stats, shown only to them on the Account page, with an Admin portal button for admins). Functions: `save_progress(items)`, `my_progress()`, `my_library()`, `note_share()`, `claim_share()`, `hide_history()`. `030_cleared_history.sql` makes cleared history stay cleared on every device. Row-level security everywhere; viewers only see their own rows.
- Share button on every episode (and a "Share this lesson" prompt with a 5 s pause before Auto next): a grown-up check first (a sum, `share.js`), then WhatsApp, the phone's own share sheet (or email), or copy the link, optionally starting at the current time. The message is the episode's one-line lesson. Episodes are always presented as coming from The Ways of the Wise: shared episodes never show who sent them.
- Every page has Open Graph tags; `/e/<id>` previews show the episode poster, title and lesson (posters need a `.jpg` beside the `.webp`).

## Join and log in (/account)

- **Join free** (name, email, password) and **Log in** tabs, plus **Continue with Google**, "Email me a magic link instead" and "Forgot password?". Child-friendly wording and big buttons, and friendly error messages.
- The Google button only appears when Google is switched on in Supabase: the page reads Supabase's public `/auth/v1/settings`.
- Every sign-in returns to `/account`. The name typed on the Join form, or the one Google gives, becomes the profile name on the first visit.
- Supabase settings this needs: Authentication -> URL Configuration -> Site URL `https://waysofwise.com` and Redirect URLs `https://waysofwise.com/**` (plus `https://*-ways-of-wise.vercel.app/**` for previews). For Google, see the steps in PR 33.

## Moving sign-ins to waysofwise.com

Browsers keep sign-ins per web address. `waysofwise.vercel.app` now sends pages through `/handoff` (a temporary redirect, see `vercel.json`), which carries a signed-in viewer's session and resume points to `waysofwise.com` in the URL fragment. `config.js` stores them there and cleans the address bar. Share links (`/e/`) and `/api/` still redirect straight to waysofwise.com.

## Profile pictures

Signed-in viewers tap the round picture on the Account page and pick one of 12 original animal faces (`img/avatars/*.svg`, listed in `config.js` `AVATARS`), or their first letter. The choice is saved in the account's Supabase user metadata (`avatar`), so it follows them to every device without a database change. It shows on the Account page, the top-bar account icon on every page and the Library header. There are no photo uploads, which keeps it safe for children.
