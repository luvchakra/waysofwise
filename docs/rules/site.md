# Website, player and admin rules

Kunal's rules for waysofwise.com. Keep them when changing any page, API or database function.

## Who sees what
- **Signed-out visitors can't play any video**, shared `/e/` links included. They see only the landing page (info in
  the footer). Public pages: `/`, `/parents`, `/privacy`, `/terms`, `/account`. (2026-12-13)
- **No active session → automatic redirect to the log-in page** (`/account`, `?mode=login&ended=1` when a session
  dies mid-use), returning to the page after login. `gate.js data-guard` on every gated page. (2026-12-14)
- **Every sign-in lands on Home**, never Account or Library (the return-to-episode link is kept). (2026-12-15)
- **After sign-out nothing of the user remains** (`auth.js wipeLocal()`); a new account never sees old history; watch
  progress is per account. Device prefs (language, quality, auto next, audio) may stay. (2026-12-15)
- **Episodes are always presented as from the platform.** Never show an individual's name (no "from <name>" on
  shares). The platform takes no external uploads. A user's own Account page may show their own name. (2026-12-13)
- **Tap-to-answer sums** (Numbers, Kunal 2026-12-19): an episode with a `"quiz"` list gets tap targets over the sum
  card's A/B/C choices while the video waits (`quiz.js`, loaded by `season.html`). A tap jumps straight to the answer,
  says right or wrong, and a right answer gets applause and confetti. No tap: the video waits 10 s and goes on by itself.
  `quiz.js` QUIZ_BOX must match `production/num/framework/num/quiz.py` OPT_BOX.
- **Downloads only for platform admins, only in the admin portal.** Never add a download button to the player.
  Admin downloads per episode: "With captions" and "Full text" (captions + series, season/episode, title, moral).
  Where a Reel copy exists (R2 `reel/<key>`), admin downloads give it: **Reel copy must be 2:59 or less**, while the
  website keeps the full-length episode. (2026-12-13, 2026-12-14, 2026-12-19)
- **Watch offline** keeps videos encrypted inside the app only, "under no circumstances" a download to the device;
  limit per account set in Admin → Settings. (2026-12-14)
- Admins' own activity is never counted in Admin → Usage; top 10 episodes show season + episode; only active pilot
  invites count. Edits to `admin_usage`/`admin_planning` start from `supabase/028_usage_without_admins.sql`. (2026-12-19)

## New episodes on the site
- Every episode entry needs `"added": "YYYY-MM-DDTHH:MM:SSZ"` (UTC go-live). CI (`added_guard.js`) fails without it.
- The red **NEW** tag shows for 7 days; only episodes added on/after 2026-12-19 (India) count (`C.NEW_SINCE`). Behind
  a flag, the 7 days start when the flag goes on.
- **Feature flags: no flag on new episodes** (Kunal, 2026-12-19 15:53 UTC: "no need for feature flag for the new
  episodes being created, unless told otherwise"). New episodes go public straight away. Add `"flag": "<key>"` only
  when Kunal asks for one; it then stays admin-only until he switches it on in Admin → Settings → Feature flags.
  Never switch a flag on yourself.

## Look and feel
- Phone first, YouTube-like, child friendly, fast; no heavy libraries. Clean URLs only (`/whisker`, never `/index.html`).
- Player notices (toasts, gesture hint) sit in the vertical middle, left of the button rail, in a solid box.
- The player's title and the nugget line under it stay as they are; captions move instead (see `production/CAPTIONS.md`).
- Link preview card: brief and genuine ("Ages 2 to 16 · Free · No ads"). Don't add query tags to share links. When
  the card changes, use a new image filename so WhatsApp refetches.
- **Message toggle, Whisker only** (Kunal 2026-12-19: "keep the message toggle feature for whisker episodes only";
  rail button, off by default, remembered per device as `wotw.msg`): an episode with `storyEnd`
  stops at the end of the story, fading picture and sound over the last 2.5 s (`END_FADE`); with Message on it plays
  on to the closing message. Kunal 2026-12-19: "by default
  keep it off ... to ensure that these videos don't sound too preachy". (2026-12-19)
  Only the English video has the story-only ending: a dubbed copy (Hindi ep01-ep12) plays its full ending and shows
  no Message button (`storyEndOf` in `season.html`), until that dub is re-cut with the new ending (2026-12-20).
- "Auto next" is on by default: never claim "no autoplay". Never show a badge or certificate the site hasn't earned.

## Settings and security
- **Avoid Vercel env vars for config.** Put settings (SMTP, voices, keys) in the admin portal, stored admin-only in
  Supabase, secrets in Vault. (2026-12-13)
- Any new external host (script, font, API, media) must be added to the CSP in `vercel.json` or browsers block it.
- The Supabase Send Email hook must answer at once (5 s limit); never make it wait on SMTP.
- Emails: slim one-line footer, plain personal tone, no List-Unsubscribe; pilot invite is a plain letter.
- Update `/privacy` and `/terms` when payments go live or new data/providers are added. DPDP work is on hold.
- New series: add its cast to `production/avatars/make_avatars.py`. Never rename or remove an avatar id in use.
