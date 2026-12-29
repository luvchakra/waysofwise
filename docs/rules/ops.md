# Servers, storage and access (practical rules)

- **R2** bucket `waysofwise-media-apac` holds every video: `<series>/<id>.mp4`, `hls/` (360p and full),
  `reel/` (Reel copies), `times/` (when captions sit low), `orig/` (old copies kept when replaced). **Store as little as possible**
  (the founder, 2026-12-25): no ready-made Full text copies (the admin page makes them on request), no copies without captions once
  `caption_times.py` has read them, and no 540p streaming level. **Videos never go in git, not even on a
  work branch** (the founder, 2026-12-24): branches had grown to 40 GB, and anyone could download episodes from them. Workflows write
  videos only to R2 (`rerender/`, then live; phone copies at `phone/`). To move one between R2 and a session, use
  "R2 links": push a branch `links/<name>` with `links/cert.pem` and `links/request.txt`, and sealed links come back
  (steps in `production/tools/r2_links.py`). `.gitignore` and `docs/rules/check.py` refuse videos; never `git add -f` one.
  Small files that were only on the old video branches (eps 1-5 Computers voices, posters, scripts) are saved at
  `archive/github-2026-12/<git blob sha>`; `archive/github-2026-12/index.json` lists branch, path and sha (the videos in it were deleted 2026-12-25: old renders of live episodes). Storage is past the free 10 GB, so every publish workflow ends by
  deleting the renders it made live (`production/tools/tidy_rerender.py`; the founder, 2026-12-25). Ask the founder before other bulk deletes.
  Whisker `orig/epNN.mp4` must stay (the redraw workflow uses them as markers).
- **Media audit** (`.github/workflows/media-audit.yml`, `production/tools/media_audit.py`): read-only check that every
  episode's R2 copies and JSON length match its newest mp4. Push a branch `audit/<name>`; the report is committed back
  to that branch (`media-audit.md`, flagged rows first). Run it after any publish.
- **GitHub Actions** has the R2 secrets; the render / publish / HLS workflows are in `.github/workflows/`.
  Workflows triggered by a branch push need the workflow file on `main` for dispatch. Cancel-in-progress: pushing
  the trigger file again cancels a running render.
- **Vercel**: only `main` deploys; 100 deploys/day. The cloud container's proxy blocks waysofwise.com: verify live
  pages with the Vercel MCP `web_fetch_vercel_url` or the deploy status on the commit.
- **Supabase**: migrations are numbered `supabase/NNN_*.sql`. **Apply it to the live database without
  asking** (the founder, 2026-12-24: the site has no real users yet; "till then, you can do it without asking"). This ends when he
  says the site is going live. Test it on the throwaway database first, count rows before and after, and tell him what changed.
  Still no spending and no new databases (the test site's one is the only exception). Route: `curl` to the Supabase API with no Authorization header
  (`POST https://api.supabase.com/v1/projects/uunbndrocnohsicgiqdm/database/query`, body `{"query": "..."}`; add
  `/read-only` to the path to only look).
  **Add first, remove later** (release pipeline, 2026-12-26): the old and the new version of the site must both work with the database.
  Run a new SQL file on the test database (`test_site.py db`) and the live one before merging the PR that needs it, but on the live one only
  after the PR's check "Stored data" is green; remove an old column or
  function in a later release, once nothing reads it.
- **Keeping the site awake** (WISE-24, 2026-12-25): Supabase pauses a free project after a quiet week. Three daily calls in
  `vercel.json` (`crons`, to `/api/paywall?fresh=1`) and the daily "Site awake" job (`.github/workflows/awake.yml`,
  `production/tools/awake_check.js`) read from the live database, so it always has some use. The job also opens a GitHub issue for the founder
  when the site, the database or sign-in is down, and closes it when all is well. Free. Don't remove one because the other exists: GitHub
  stops schedules after 60 days without repository activity, and Vercel sends no alerts. Vercel's free plan allows each call once a day only.
- **Keep server use to a minimum** (the founder, 2026-12-27: "bring it down, control it, and let's keep it to minimum"). Free plans only; Vercel pauses
  the site at 100% of a monthly allowance (1,000,000 requests, 4 hours of CPU). Our own checks are most of the traffic, not visitors. So:
  test on a local copy (`node scripts/smoke/serve.js 4173`) or the throwaway journeys, and open waysofwise.com or the
  test site (same allowance: one afternoon of tests there made 8,000 requests) only for a last look; group small
  changes, above all docs, into one merge; no new schedule more often than daily, and no page that keeps asking Vercel, without a reason written
  beside it; anything that is the same for everyone gets a cache time, anything about a signed-in person stays `no-store`; take a feature flag out of
  the episode list once it is on for good. `python3 production/tools/usage_check.py` says "LOOK" at half of an allowance or when one would run out within 30 days; it is run once a day.
- **Tests never touch the live database** (the founder, 2026-12-24: throwaway test databases "for all the projects"). The
  "Database" check (`.github/workflows/database.yml`) builds a temporary Postgres from `supabase/setup.sql` and every
  `supabase/NNN_*.sql`, checks it with `supabase/tests/checks.sql`, and deletes it. No keys, nothing hosted, no cost.
  Run it before a PR with `sudo bash supabase/tests/run.sh` (3 seconds). A new SQL file must be safe to run twice,
  turn on row-level security, and revoke new functions from `public, anon`; add a check for what it does.
- **Test site** (the founder, 2026-12-25): https://waysofwise-test.vercel.app, with its own database, made-up people, and no way to send an
  email. Part of a release when tests can stop it ([releases.md](../releases.md)). How to use it:
  [test-site.md](../test-site.md). Never give it live data or a live key.
- **Main journeys are checked on every PR** (2026-12-24, `.github/workflows/journeys.yml`): `supabase/tests/journeys/check.js`
  joins, logs in, watches, shares, resets a password, saves offline and deletes an account in a real browser, on a throwaway copy of the site with
  Supabase's real sign-in server, database API and our own send-email function. Free, no keys, can't reach the live site.
  When you change one of these journeys, or add one, change or add its check in the same PR. Keep the sign-in version and
  settings in `stack.js` the same as the live project's. Not covered: Google's own page, real email delivery, real videos.
- **ElevenLabs**: the container can't reach elevenlabs.io; use the ElevenLabs connector (half price until
  2026-12-31) and download from the `fallback_download_url`. Account on Creator plan. Minimise credits.
  Many lines at once: one text list node per voice (up to 64 lines) into one `eleven_v3` speech node, run with 1 take.
  Account switched 2026-12-23: Aai, Chipku and Dabba (also Dadi, Shunya, Pandit) are own-made voices with new ids. Never
  change ids in a `voices.json` (file names depend on them); record with the id in `production/elevenlabs-voice-map.json`.
  Only the founder can upload a clone sample. Test a new clone with a few real lines and `production/tools/voice_match.py`
  before recording the rest: a mixed-up sample cost us two clones.
- **Worker token / presigned links**: using the worker token needs the founder's explicit OK each time. Don't turn the
  worker back on after the founder switches it off.
- Never put secrets in the repo, Vercel env, or chat. Settings live in the admin portal (Supabase, Vault).
  Every setting's name and purpose is listed in [settings.md](../settings.md) (names only, never a value); a PR that adds,
  renames or removes a setting updates it.
- `.vercelignore` keeps `production/`, `supabase/`, `docs/`, `CLAUDE.md` and `README.md` off the website, `lib/brand-build.js` keeps `scripts/` off.
- **An admin who lost both phone and recovery codes**: the project owner deletes that person's rows in `auth.mfa_factors` (Supabase SQL
  editor); two-step sign-in is then off for them. Never do this because someone asks: it must be the founder, in this project.
