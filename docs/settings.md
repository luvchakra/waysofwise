# Settings of the site: names and what they are for

Every setting and secret the site, its database, its emails and its GitHub jobs use.

- **Names only. Never write a value here**, not even an old one or part of one.
- Adding, renaming or removing a setting? Change this list in the same PR.
- New settings go in the admin portal (secrets in Supabase Vault), not in Vercel ([rules/site.md](rules/site.md)).

"Secret" means that anyone who has the value could get in or spend money. The others are not dangerous if seen.
Checked against the code and the live Vercel and Supabase projects on 2026-12-25 (names only).

## 1. Vercel (Project → Settings → Environment Variables)

A change here takes effect at the next deploy.

| Name | What it is for | Secret? | Without it |
|---|---|---|---|
| `R2_ACCOUNT_ID` | Which Cloudflare account holds the videos | No | No video plays |
| `R2_ACCESS_KEY_ID` | Name of the storage key that signs the short-lived video links | Yes | No video plays |
| `R2_SECRET_ACCESS_KEY` | The storage key itself | Yes | No video plays |
| `R2_BUCKET` | Name of the storage bucket | No | No video plays |

The code also reads these. They are **not set** on the live site, and it works without them:

| Name | What it is for | Secret? |
|---|---|---|
| `SUPABASE_URL`, `SUPABASE_KEY` | Point the server at another Supabase project. The normal public values are in `lib/shared.js` and `config.js` | No |
| `PUBLIC_VIDEO_BASE` | Plays videos from a public folder if R2 is not set up. The members-only check still runs first, but anyone with the folder address could open the files | No |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_FROM` | A mailbox for invite emails, used instead of the one saved in the admin portal | No |
| `SMTP_PASSWORD` | That mailbox's password | Yes |

`VERCEL_ENV` is filled in by Vercel. Crash emails go out only when it says production. So is `VERCEL_GIT_COMMIT_SHA`, which
`/api/version` shows.

## 2. Admin portal (waysofwise.com/admin)

Saved in the Supabase database. Secrets are encrypted in Supabase Vault and never shown again.

| Setting | What it is for | Stored as | Secret? |
|---|---|---|---|
| Mail server, port, user name, sender name and address | The mailbox that sends every email from the site | `email_settings`: `host`, `port`, `username`, `from_name`, `from_email` | No |
| Mailbox password | Logs in to that mailbox | Vault: `waysofwise_smtp_password` | Yes |
| Sign-in emails secret | Proves that a request to send a sign-in email came from Supabase. It must match the one in Supabase (section 3) | Vault: `waysofwise_send_email_hook` | Yes |
| New user alerts | Email the admins when someone joins | `email_settings.signup_alerts` | No |
| Crash alerts | Email the admins when the site breaks | `email_settings.error_alerts` | No |
| Sarvam API key | Makes Hindi and other voices in Voices | Vault: `waysofwise_tts_key` | Yes |
| Assistant's worker access | Lets a Claude session run voice and video jobs. Only a fingerprint of each token is kept. The admin portal can only switch it off | `worker_access`, `worker_tokens` | Yes (the token) |
| New feedback and complaint alerts | Email the admins when a viewer sends feedback or a complaint (Admin → Feedback / complaints) | `email_settings.feedback_alerts` | No |
| Customer tickets | Hands each new message to the WonderApps portal as a customer ticket. Off until Kunal agrees to the wording on `/privacy` and the portal is live. No switch on a page: set it in SQL | `app_settings.customer_tickets` | No |
| Feedback / complaints button | The bright button on every page, on or off (Admin → Feedback / complaints) | `app_settings.feedback_button` | No |
| Robot check site key | Cloudflare Turnstile on joining and logging in. Its secret half is in section 3 | `app_settings.robot_key` | No |
| Watch offline | How many episodes an account may keep offline | `app_settings.offline_max` | No |
| Feature flags | Hide episodes from everyone but admins until switched on | `feature_flags` | No |
| Branding | The site's name, words, logo, app icon, share picture, colours and fonts (`brand.js` has the starting ones) | `branding`, `branding_files` | No |
| Deploy address | Starts a new deploy when the branding is saved. It is a Vercel deploy hook for `main` (Project → Settings → Git); not on the admin page | Vault: `waysofwise_deploy_hook` | Yes |
| Paywall | Which episodes' video or audio is for members | `paywall` | No |

The `admin_emails` table, which is not on the admin page, holds the admins' email addresses. Alerts go to them when the WonderApps portal doesn't say who gets them, and an
account that joins with one of them becomes an admin. Adding an address later does not change an account that already exists.

## 3. Supabase dashboard

| Setting | Where | What it is for | Secret? |
|---|---|---|---|
| Site URL and Redirect URLs | Authentication → URL Configuration | Where sign-in links may lead | No |
| Google client ID | Authentication → Sign In / Providers → Google | The "Continue with Google" button | No |
| Google client secret | The same page | The same button | Yes |
| Send Email hook: address and secret | Authentication → Hooks | Hands sign-in emails to our `send-email` function. The secret must match the one in section 2 | Yes (the secret) |
| Minimum password length | Authentication → Sign In / Providers → Email | 8, the same as the site asks for | No |
| Turnstile secret key | Authentication → Attack Protection | The secret half of the robot check (on since 2026-12-25). Save the site key in the admin portal first, or nobody can log in | Yes |
| `PORTAL_EMAIL_KEY` | Edge Functions → Secrets | Lets `send-email` ask the WonderApps portal who gets the owner's emails, and hand it customer tickets. Live only, never on the test site. The portal keeps only its SHA-256. Without it the alerts go to `admin_emails` | Yes |
| `WONDERAPPS_STATS_PUBLIC_KEY` | Edge Functions → Secrets | Checks that a request for `/api/stats` came from WonderApps. **Not set yet**, so every request is refused | No (a public key) |

Supabase fills these in for our functions by itself; nobody sets them:
`SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_PUBLISHABLE_KEYS` (public), and
`SUPABASE_SERVICE_ROLE_KEY`, `SUPABASE_SECRET_KEYS` (secret: they open the whole database).
It also provides `SUPABASE_DB_URL` (secret) and `SUPABASE_JWKS`, which our code does not use.

## 4. GitHub (repository → Settings → Secrets and variables → Actions)

Used by the jobs that render and publish videos, not by the site. This list comes from the job files; the
GitHub page itself could not be checked from a Claude session.

| Name | What it is for | Secret? |
|---|---|---|
| `R2_ACCOUNT_ID` | Which Cloudflare account holds the videos | No, but kept as a secret |
| `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY` | Read, save and delete videos in storage | Yes |
| `ELEVENLABS_API_KEY` | Fetches voice lines already made, for Computers episodes (`comp-blockpur.yml`) | Yes |

The job files pass the two storage keys on as `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`, the names the storage
tool expects. They are the same keys, not extra ones. `R2_BUCKET` is written in the job files.

## 5. In the code, open to everyone

`config.js` holds the site's public settings: `VIDEO_API`, `VIDEO_BASE`, `SUPABASE_URL`, `SUPABASE_KEY` (Supabase's
public key, safe in a page) and one switch per series that shows or hides it (`VEDAS_ON_SITE`, `SCIENCE_ON_SITE` for
Superstitions, `SCI_ON_SITE` for Science, `ENG_ON_SITE`, `COMP_ON_SITE`, `NUM_ON_SITE`, `MON_ON_SITE`).

## 6. The test site

Its own Vercel and Supabase projects ([test-site.md](test-site.md)). `PUBLIC_VIDEO_BASE` (not secret) is its only Vercel setting and points at the
test film. Its mail settings and Send Email hook secret are made up by `production/tools/test_site.py`. No live value belongs there.

## Not in this list

Switches for a single render, such as `NUM_REEL` or `SCI_CLEAN`, are not settings of the site. They are explained in
each series' kit under `production/`.

## If a secret leaks

Make a new one at the service it belongs to, save it in **every** place listed above, check that the site works, then
switch the old one off. The storage keys are in both Vercel and GitHub, and Vercel needs a new deploy to pick them up.
