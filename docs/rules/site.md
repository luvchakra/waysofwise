# Website, player and admin rules

The founder's rules for waysofwise.com. Keep them when changing any page, API or database function.

## Who sees what
- **Signed-out visitors can't play any video**, shared `/e/` links included. They see only the landing page (info in
  the footer). Public pages: `/`, `/parents`, `/privacy`, `/terms`, `/account`. (2026-12-13)
  A new public page also goes in `sitemap.xml`. `404.html` is shown for an address that doesn't exist.
- **No active session → automatic redirect to the log-in page** (`/account`, `?mode=login&ended=1` when a session
  dies mid-use), returning to the page after login. `gate.js data-guard` on every gated page. (2026-12-14)
- **Every sign-in lands on Home**, never Account or Library (the return-to-episode link is kept). (2026-12-15)
  The one exception is the "choose a new password" email link: it always shows the new-password form first, and moves on only
  once the password is saved. `production/tools/reset_check.js` tests it on every PR that touches sign-in.
- **Change password** (the founder, 2026-12-25, HUB-18) is on `/account`. It always asks for the current password and checks it before the new one is
  saved (`auth.js changePassword()`), and other devices are signed out. Someone without a password (Google, magic link) gets the
  "choose a new password" email from the same place. `journeys.yml` tests it with the robot check off and on, and with two-step sign-in.
- **A link never signs anyone in by surprise** (2026-12-24). An emailed or crafted sign-in link works by itself only in the browser that
  asked for it; anywhere else `/account` shows whose account it is and waits for a yes (`auth.js`, "Sign-in links"). No other
  script may take a session from the address bar. An expired or used link says so and offers a new one.
- **Admins have two-step sign-in** (2026-12-24), each switching it on in Admin → Settings; nobody is forced before that. The database decides:
  `is_admin()` wants the code once it is on (`supabase/033_two_step_admin.sql`), so check admins with `is_admin()`, never
  `profiles.is_admin`, for anything an admin may do. Recovery codes always come before the switch.
- **Robot check** (Cloudflare Turnstile, free) on joining, logging in and sign-in emails: site key in Admin → Settings, secret key in
  Supabase. Every new sign-in call needs `captchaToken: await robot()` (`auth.js`), or it fails once the check is on; its form
  needs an empty `.robot` box, where Cloudflare's question shows if it has one.
- **After sign-out nothing of the user remains** (`auth.js wipeLocal()`); a new account never sees old history; watch
  progress is per account. Device prefs (language, quality, auto next, audio) may stay. (2026-12-15)
  It also works on a connection that hangs: no step waits more than 3 s for the server. A page still loading when Sign out is tapped writes nothing back (2026-12-26). `journeys.yml` tests signing out as a family and
  as an admin, on phone and computer sizes; a new Sign out button gets a test there too (the founder, 2026-12-25).
- **Episodes are always presented as from the platform.** Never show an individual's name (no "from <name>" on
  shares). The platform takes no external uploads. A user's own Account page may show their own name. (2026-12-13)
- **Tap-to-answer sums** (Numbers, the founder 2026-12-19): an episode with a `"quiz"` list gets tap targets over the sum
  card's A/B/C choices while the video waits (`quiz.js`, loaded by `season.html`). A tap jumps straight to the answer,
  says right or wrong, and a right answer gets applause and confetti. No tap: the video waits 10 s and goes on by itself.
  `quiz.js` QUIZ_BOX must match `production/num/framework/num/quiz.py` OPT_BOX.
- **Downloads only for platform admins, only in the admin portal.** Never add a download button to the player.
  Admin downloads per episode: "With captions" and "Full text" (captions + series, season/episode, title, moral).
  **Full text is made on request, on the admin's own device** (`fulltext.js`), and no copy is stored (the founder, 2026-12-25: "Just make
  them on request"). `production/tools/fulltext_check.js` makes a real one in Chrome on every PR that touches it.
  Where a Reel copy exists (R2 `reel/<key>`), admin downloads give it: **Reel copy must be 2:59 or less**, while the
  website keeps the full-length episode. (2026-12-13, 2026-12-14, 2026-12-19)
- **Watch offline** keeps videos encrypted inside the app only, "under no circumstances" a download to the device;
  limit per account set in Admin → Settings. (2026-12-14)
- **No internet → straight to the saved videos** (the founder, 2026-12-23: "when network is not available, directly route to library to
  the saved videos section"). Home and the series pages go to `/library#s-off` when they open, come back to the front or lose
  the connection (`config.js`, and `sw.js` when the page can't be fetched). The player stays put: it plays saved episodes and
  waits for the internet for the others. The saved list must never wait for the server.
- Admins' own activity is never counted in Admin → Usage; top 10 episodes show season + episode; only active pilot
  invites count. Edits to `admin_usage`/`admin_planning` start from `supabase/028_usage_without_admins.sql`. (2026-12-19)

- **Cleared history stays cleared on every device** (2026-12-24). Removing from history hides, it doesn't delete: resume points
  and Watched marks stay. The account is changed first (`progress.js hide()`), so the page never says "cleared" when it
  wasn't. An episode shows again only when watched after that. Database: `supabase/030_cleared_history.sql`.

- **A story starts at the viewer's saved place on every device** (2026-12-25). The player asks the account for it as the page opens and
  waits for the answer (4 s at most) before the first story starts (`SYNCED` in `season.html`). A story only just opened is not
  sent to the account before that answer, so "0:00" never replaces the saved place (`progress.js`). `journeys.yml` tests both.

## Members-only locks (Admin → Paywall)
- **Free for everyone until 31 March 2027** (the founder, 2026-12-25: "Mention clearly that the application is free for use till 31st March 2027, and
  after that ... any payment plans will be published. So till then we are expecting people to use the applications and enjoy and provide
  feedback"). **Keep it subtle** (the founder, 2026-12-26: "keep this free message subtle not in middle of pages"): one small grey line at the very
  bottom (`.freeline`) of the landing page, Home, Account, the invite page and feedback, plus a plain section in `/parents#cost` and `/terms`.
  Never a box, banner or badge in the page content.
  Never write a price, "memberships open soon" or an earlier end date. Notices marked `data-free` go away by themselves after that day (`freenote.js`
  `END`); the sentences in `/parents` and `/terms` need an edit then. `journeys.yml` tests the notice.
- Never lock an episode yourself.
- **Video and audio lock separately, the same way in every series.** Audio only always asks `/api/video` with `kind=audio`, so
  the audio lock counts and a video lock doesn't stop free audio. A viewer who may not watch never gets the mp4, not even
  for its sound: they get an `.m4a` (Whisker has them all; for other series `production/tools/audio_batch.py` makes one only
  when an episode's video is locked and its audio is free, so no storage is used until then).
- A signed-out viewer gets 401 and goes to the log-in page. A signed-in free member gets 402 and is told the episode is for
  members, never to "sign in". `production/tools/paywall_check.js` checks all of this on every PR.

## New episodes on the site
- Every episode entry needs `"added": "YYYY-MM-DDTHH:MM:SSZ"` (UTC go-live). CI (`added_guard.js`) fails without it.
- Every episode poster needs a `.jpg` beside its `.webp` (540x960, same name): link previews and the lock screen use the
  `.jpg`. The same CI check fails without it.
- **New stories come out on Sundays at 10 AM India time, in every series that has one ready** (the founder, 2026-12-28: "make it every Sunday morning
  10 am for each series"). Give a finished episode a free Sunday: `"added": "<Sunday>T04:30:00Z"`, one per series per Sunday. Merge any time
  before, with its video already in R2: it stays hidden (lists, `/api/video`, share page; admins see it marked) and appears by itself at
  that moment. The line at the bottom of Home names the next Sunday and its series only when a story is waiting; otherwise it promises
  nothing, and never write "every week" by hand. Episodes already out are not pulled back. `added_guard.js` and `sunday_check.js` test it.
- **One new episode a week in each series** (the founder, 2026-12-29: "one per series"), about eight a week, within the ElevenLabs credits the plan
  already has: buy nothing and keep 3,000 credits aside. When the credits don't reach, a series waits; never fill the gap with a shorter episode.
- The red **NEW** tag shows for 7 days; only episodes added on/after 2026-12-19 (India) count (`C.NEW_SINCE`). Behind
  a flag, the 7 days start when the flag goes on.
- **Feature flags: no flag on new episodes** (the founder, 2026-12-19 15:53 UTC: "no need for feature flag for the new
  episodes being created, unless told otherwise"). New episodes go public straight away. Add `"flag": "<key>"` only
  when the founder asks for one; it then stays admin-only until he switches it on in Admin → Settings → Feature flags.
  Never switch a flag on yourself.

## Look and feel
- Phone first, YouTube-like, child friendly, fast; no heavy libraries. Clean URLs only (`/whisker`, never `/index.html`).
- Player notices (toasts, gesture hint) sit in the vertical middle, left of the button rail, in a solid box.
- The player's title and the nugget line under it stay as they are; captions move instead (see `production/CAPTIONS.md`).
- **Basic, Intermediate and Advanced, not Season 1, 2 and 3** (the founder 2026-12-23), in the series that follow the school
  classes: Science, English, Computers, Numbers and Money. Everywhere people see them: site, player, admin, Instagram and
  YouTube text, Full text downloads and the closing card. The names live in `config.js` `LEVELS`,
  `admin.html` (Full text) and each kit's `engine.py`. Links, ids and `"season"` in the lists stay numbers. New
  stories and blurbs in these series don't say "Season 1". Science has a fourth one, the short films "How Nature Built It", and Numbers has a fourth one, "Sunday Stories" (`num31` on). Neither has a fixed number of episodes. Whisker, Vedas and Superstitions keep Season N.
- **One round picture per series** (the founder 2026-12-22): the leads together, `img/home/<page>.webp` from
  `production/home-cards/make_cards.py`, the same faces as on the share card. Used on the home cards, the shelf headings
  and the avatar at the top of the series page. Never an episode poster crop that hides the characters.
- **A video that won't load never leaves a frozen picture** (2026-12-24). After the quiet repairs, a child-friendly box stays on the
  player with **Try again**, which really loads it again from the same moment, with sound; play and a tap on the picture do the
  same, and on a TV the highlight is already on it (`failGone` in `season.html`). Never a short notice that vanishes.
  `tv_check.js` tests it for phone and TV.
- **Every home card says its series at the top** (the founder 2026-12-23: "Just by looking at the card, it is clear what it is
  about"): a band across the top of the card with Whisker, Veda, Superstitions, English, Science, Computer, Maths or Money
  + "Series" (`.pal .ser` in `index.html`). The count / "new" badge sits below the band, never on it. A new series gets one too.
- **Every story has an age guide and can be found by search** (2026-12-25, WISE-23). The ages are in one place, `config.js` `AGES`, per season or
  level: "Ages 4+" means made for about 4 and up. School levels are the lowest class + 3 (the founder, 2026-12-25: "age shown could be lower"); the others go by how hard the story is and the
  feelings in it. A new series or season gets its age there, and `/parents#ages` must say the same. It is our own guide: never call it a rating
  or certificate. Shown on Home, series pages, search and the player (as "6+", which keeps the line short).
- **Search** (`/search`, `search.js`) runs on the device over the episode lists: what a viewer types or picks is never sent or put in the address,
  and we never ask a child's age. It opens from the magnifying glass on every browsing page (on phones, the Search tab), and a new page gets one too.
  `production/tools/search_check.js` checks on every PR that each episode has an age and is found by its title.
- Link preview card: brief and genuine ("Ages 2 to 16 · Free · No ads"). Don't add query tags to share links. When
  the card changes, use a new image filename so WhatsApp refetches.
- **No Message button** (the founder 2026-12-22: "remove that feature completely because now the videos are better"; the ending
  of the MP4 he was sent "should be good enough"). It replaces his 2026-12-19 Message toggle: every video in every series
  plays to its own end, and the player ignores `storyEnd` in `episodes.json`.
- **A story plays by itself when its page opens** (the founder, 2026-12-25: "by default it should play, and if user wants, they can click and
  pause"), with sound, on every device and in every series. Where the browser refuses sound before a tap (iPhones, links opened from
  another app), it starts without it and a **Tap for sound** button takes the nugget's place, clear of the captions, until the sound is
  on. The first tap anywhere on the picture brings the sound and the story plays on; the next tap pauses (the founder, 2026-12-26: it
  "should open unmute by default", and this is the closest a browser allows). A tab opened in the background waits until it is looked at. A story paused, or Share opened,
  while it is still loading stays paused. `production/tools/play_check.js` tests it on phone, computer and TV on every PR.
- **Four tabs at the bottom of a phone, never ten** (the founder, 2026-12-26, about ten squeezed tabs with cut-off names: "doesn't look good, think of
  better ways"): Home, Series, Search, Library, each word in full, the open one in an orange pill. **Series** opens a sheet with all the series
  and their faces (`config.js` "Series sheet", `.sersh` in `site.css`); on a series page that tab shows its own face and name. A new series
  goes in the sheet, never as a tab. Search is a tab there, so its top-bar icon shows only on computers. `tv_check.js` tests it on every PR.
- **The way Home is easy to find on every page** (the founder, 2026-12-25: "very easy to identify, locate, and click ... change it everywhere"): a bright
  orange button with a house and the word **Home**, first in the top left corner (`.homeb` in `site.css`). On phones the word is dropped only
  where the bottom tabs already say Home. A new page gets it too. In the player (`.hm`) it always shows, also while a story plays, with
  **All stories** (the series page) next to it: on wide screens big, with words, in the empty space left of the video; on phones and in full
  screen two round buttons in the top bar. Not on a TV, whose remote has Back. `play_check.js` and `player_guard.js` test it on every PR.
- **Sound is on when a video opens** (the founder, 2026-12-25), unless the viewer switched it off: that choice is kept on the device for every
  video in every series until they switch it on again (`wotw.mute`). A start without sound that the browser forced (a page that was
  reloaded, or opened from a link outside the site) is never kept as a choice: the next video tries with sound again.
- **The player works with a keyboard.** An open menu takes the up and down arrows, and Escape closes the menu before it leaves the player.
  Space presses a button reached with Tab; otherwise it plays and pauses. A new menu uses `openMenu` in `season.html`, which gives it all
  this. Checked by `play_check.js`.
- **The player opens on top of the page that was tapped**, in a frame (`config.js`, "The player opens on top"), never by replacing the page
  (the founder, 2026-12-26: a video "should always open automatically in unmuted state"). Browsers allow sound only after a tap, and Firefox
  forgets the tap when the page changes, so every story there opened silent. Link to a story with a plain `<a href="/season?...">`; don't
  set `location` to one. In the player, leave with `top.location`. A page refreshed, or opened from a link outside the site, can't start
  with sound in any browser; nor can an iPhone. The Firefox check (`sound-real.yml`) opens stories in real Firefox on every player change.
- **Few buttons on the video** (the founder 2026-12-22: "so that there are less buttons on the screen"). The rail holds only
  Sound, Language (dubbed episodes), Audio only, Share and Settings (gear), in that order: Share sits just above the gear. **Full screen** sits at the right end of the
  bottom bar, after the length, and its icon changes while full screen is on, as on YouTube. **Quality, Auto next and Watch
  offline live inside the gear** (`settingsMenu` in `season.html`). A new player option goes in the gear, not on the rail.
- **No captions switch where it can't work** (2026-12-24). The Language menu shows "Captions: on/off" only for a dub that has its
  own captions (`vtt` in `langs`). Otherwise the English words are part of the picture, and the menu says "Words on the picture
  stay in English" instead. `tv_check.js` tests this.
- **Audio only is its own screen**, like an audiobook app but in our own style (the founder 2026-12-22: "all the information
  about the episode is given along with the ... controls"): cover (the poster's lower part, no caption), season and
  episode, title, nugget, blurb, and big controls with previous, 10 s back, play, 10 s forward, next, speed, sleep timer,
  Video, Share, Settings. Never show a video frame there. "Video" goes back to the normal player at the same moment.
- **Double-tap is shown, not hidden** (the founder 2026-12-22, "similar to how it is done in YouTube"): both sides show a
  double-tap hint when the page opens, until the viewer has used it once on that device; a paused video shows 10 s
  buttons on both sides; a double tap shows a ripple with the seconds added up.
- **Switching apps is seamless** (the founder 2026-12-22: "make all switching seamless with pip mode as well"). Leaving while a
  video plays: a floating window where the browser allows it (Android: full screen, then Home; or gear → Floating window
  first), else the sound goes on with the phone's media controls, and coming back returns to the video at the same moment.
  A page can't open the floating window by itself without a tap. Never swap a video that is still playing while hidden:
  Chrome's own full-screen floating window doesn't show up in `document.pictureInPictureElement` (`leaving()`).
- **Full screen in the installed app** (the founder 2026-12-22): on a phone, the installed app fills the screen inside the page and never
  calls `requestFullscreen`, so Chrome's "Drag from top…" message can't appear. Back leaves full screen first. A browser tab
  keeps the browser's own full screen (and its message). Trade-off: Chrome floats the video on Home by itself only from its
  own full screen, so in the app the floating window is gear → Floating window.
- **Suggested videos** (the founder 2026-12-22: "at the bottom show all the related videos, previous videos and next videos,
  upcoming and other related videos ... Only when the user selects full screen, then the whole screen should go full, and no
  bottom video should be showing"): this season (previous, up next), other seasons, then every other series; one tap plays.
  Upright screens: a row under the player. Wide screens: a column in the empty space on the right. Hidden in full screen and
  on the audio screen. The row must leave the title below the captions (`player_guard.js` checks both modes).
  A card shows the picture, length, Watched or progress, season and episode, title, and the lesson in whatever room is left
  (the founder: "empty space that can be used with meta data").
  Never size the player with `100dvh`: the installed app on the founder's phone reports it ~28px too tall, which hid the bottom bar
  under the row. Use the measured `--vh`; `player_guard.js` tests that phone too.
- **The share message can be edited** before sending (the founder 2026-12-22), with a pencil icon; the link stays separate.
- **A grown-up check before every share** (2026-12-24, WISE-18): anything that leads a viewer out to WhatsApp, another app, email or
  a copied link asks a sum first (`share.js`: `WOTW_SHARE.open`, or `WOTW_SHARE.ask` for one button), every time. Never add a direct
  share link to a page. The check stores and sends nothing. `supabase/tests/journeys/check.js` tests it on every PR.
- "Auto next" is on by default: never claim "no autoplay". Never show a badge or certificate the site hasn't earned.

## The landing page (the founder, 2026-12-27)
- What a signed-out visitor sees at `/` (`#landing` in `index.html`): "very up to date, compact", "don't make it too technical", "don't make it very
  pitchy", "tell how the features or the application is valuable for the end customer and user. That should be the main focus."
- It leads with his theme: cartoons are an engaging way to learn science, maths, computers, English and more, instead of endless scrolling.
- Say each thing once, and what it does for the family, not how it works. Claim only what works on the live site today; the story count is read
  from the episode lists. A new series gets a card there. The headline and description are also in `brand.js` (`brand_check.js` compares them).

## Our social accounts (the founder, 2026-12-27)
- "Every time a new social handle is created, automatically go and update the landing page": **in the same piece of work that makes a new Ways of
  the Wise account (or renames or closes one), without being asked**, change `LIST` in `social.js`, the only place on the site that holds
  them, raise its `?v=` on the pages, check the live landing page, and **tell WonderApps the name and address** for its own landing and tools pages.
- They show on the pages for grown-ups: the landing page's footer, `/parents#follow`, `/privacy`, `/terms` and the "not found" page (an empty
  `<div data-social></div>` plus the script). **Never on a page with stories, in the player or on a TV.**
- Each link leads out of the site, so it asks the grown-up check first, like Share. Add only accounts that exist, and none of another WonderApps app.

## Feedback and complaints from viewers
- **It is called "Feedback / complaints" wherever people see it, and Complaint is one of the choices** (the founder, 2026-12-29: "make it feedback/complaints").
  A complaint has a red label in the admin tab, and its alert email has the subject "New complaint" (`supabase/045_complaints.sql`).
- Signed-in viewers can send an idea, a problem, a note about a feature or a comment (the founder 2026-12-23: "create option for users
  to provide feedback on the features, functionalities, idea, issues, comments of the application"). Page `/feedback`, reached
  from Account, the end of Home and the player's gear (which attaches the episode). Admins read it in Admin → Feedback.
- It is private: never show one viewer's feedback to another. Ask for no personal details; the sender's email reaches the
  admin page only when they tick "You may reply". Database: `supabase/029_feedback.sql`.
- **Each new message also becomes a customer ticket in the WonderApps portal** (the founder, 2026-12-29), while `app_settings.customer_tickets` is on.
  The founder agreed to its wording on `/privacy` that day; members from before are told by the one-line bar on Home (`tickets_note`). The person is thanked first and never waits for the portal. Only `send-email` (`handOver`) sends it, with
  a random reference, the kind, the text, the time and a link to our admin page: never a name, email or user id. What fails is tried again with the next
  message or the daily "Site awake" job, for 7 days, then the admins get an alert. A deleted message or account sends "forget", which is
  never given up (`supabase/046_customer_tickets.sql`). `journeys.yml` tests all of this.
- The admins get an email for each new message, at most 20 a day, with a switch in Admin → Feedback (the founder, 2026-12-26). It never holds
  the message or its sender, so deleting an account still removes the feedback everywhere (`supabase/039_feedback_alerts.sql`).
- **A bright "Feedback / complaints" button on every page, with an off switch** (the founder, 2026-12-26, WISE-26: "the prominent feedback option, with an off
  switch"). Yellow, with the words, for signed-in viewers: bottom right above the tabs on phones, bottom right on computers, in the top
  bar on a TV, and in the player beside the video on wide screens (it attaches the story). On a phone the player keeps it in the gear,
  because of "few buttons on the video". `config.js` (`paintFeedback`) adds it, so a new page with the top bar and `config.js` gets it by
  itself. The switch is in Admin → Feedback (`supabase/037_feedback_button.sql`); off hides only this button, never the page or its
  other links. `play_check.js`, `tv_check.js`, `player_guard.js` and `journeys.yml` test it on every PR.

## Crash alerts (2026-12-24)
- When a page or an `/api` function breaks, the admins get an email, from the site's own mailbox. It must stay free: no paid or
  outside service. `config.js` reports browser errors and `lib/alert.js` `guard()` wraps every file in `api/` (a new one needs
  it too; `production/tools/crash_check.js` checks on every PR). The send-email function mails it; `supabase/031_error_alerts.sql`
  holds the limits: each problem once a day, at most 5 a day from browsers and 5 from the server. Switch: Admin → Email.
- A report never says who the viewer is. No email when the database or the mailbox itself is down: the alert travels through them.
- **A file lost on the way must not break a page** (2026-12-28, the first real alert: `gate.js` never arrived). Home, Search and every series
  page ask once more for each shared script that is missing (the same lines in each, a new series page too), and Home works without `gate.js`. A new
  shared script these pages can't draw without goes in that list; `play_check.js` tests it.

## Who gets the owner's emails (2026-12-27)
- The founder: "if I update the email address there, the recipient should change". New user, crash and feedback alerts go to the addresses set in the
  WonderApps portal, under Email. `send-email` asks it just before each one (`recipients()`); an empty list means switched off there. On an error, or no
  answer in 4 seconds, they go to `admin_emails`, so an alert never depends on the portal.
- The portal never decides who is an admin, and emails to members never ask it. A new kind of email to the owner goes in `OWNER_EMAILS` in
  `send-email` and through `recipients()`. "Site awake" sends that list to the portal every day (`supabase/041_email_list.sql`).

## Numbers for the WonderApps dashboard (2026-12-24)
- `GET /api/stats` gives WonderApps' dashboard counts only: never a name, email, id or feedback text. The people counted are the same as in the portal's views below.
  `null` means "can't be counted", never 0. An episode watched is one play. "Planned" is episodes still to come: each series page's
  `SEASONS` minus what is live, so keep `SEASONS` right, one season per line. A new series also goes in `api/stats.js` and `vercel.json`.
- Every request is signed (Ed25519, 5 minutes at most). The Supabase function `supabase/functions/stats` checks it against its secret
  `WONDERAPPS_STATS_PUBLIC_KEY` and reads the counts (`site_stats()`, latest in `supabase/042_portal_totals.sql`); with no key set, everyone gets 401.

## Where new members come from (WISE-56, 2026-12-27)
- One record per account, saved once at joining: the kind of place (`google`, `youtube`, `share`, `direct`...), the link's tags and the first
  public page opened. Never anything about a child, a full address, a search or an IP address. `/privacy` says exactly this: change
  the two together. A grown-up who asks for a copy of their information gets this record too (`public.member_sources`).
- `source.js` decides it, in the visitor's tab, on the public pages and share links only. **Never load it on a page with stories.** `gate.js`
  passes a link's tags on to the log-in page. `auth.js` sends it with the sign-up; `supabase/040_member_sources.sql` checks it again. It
  may never stop or slow a sign-up. No record means unknown: don't guess.
- Links we place ourselves carry `utm_source`, `utm_medium` and `utm_campaign` (lower case, a-z 0-9 -, at most 40 characters, never a person or
  code): invites `email/invite/pilot`, a video's description `youtube/video/<episode id>`, a profile `instagram/profile/bio`. Share links
  stay clean ("Look and feel"): `/e/...?r=` counts as `share/member/<episode id>` by itself. A new public page goes in the lists in `source.js` and the SQL.
- WonderApps' portal reads `wonderapps_dashboard.new_members_by_source` and the views below. Keep the names; only add columns.

## What the WonderApps portal reads (2026-12-28, the list of accounts 2026-12-29)
- The founder: "connect the users numbers and all other data required, similar to other apps". `supabase/042_portal_totals.sql` has the views, in the
  schema `wonderapps_dashboard`: `daily_totals`, `active_accounts`, `totals_now`, `weekly_retention`, `signup_steps`. Totals and India days
  only. Something we don't record is left out or null, never 0.
- The founder: "I want actually list of users with all the possible metadata". `users_list` (`supabase/043_portal_users.sql`) has one row per grown-up's account: name,
  email, joining, last seen, plan and counts. **Never in it**: passwords, codes, links, IP addresses, what someone wrote, or anything about a child,
  such as which stories were watched. Name and email stay empty for accounts that joined with Google only until that member agrees:
  Google allows only the uses `/privacy` names, and a new use needs a yes first.
- The founder, 2026-12-29: "Update privacy notice with minimum words required". **Every privacy note to members is one short line with the link**, now and later (the founder, 2026-12-29: "Keep the short
  version only"); details go on `/privacy`. `privacyask.js` shows it as **a bar at the bottom of Home that looks like a cookie notice, worded as a statement, not a question**
  (the founder, 2026-12-29: "show this pop-up at the bottom of the page, similar to how the cookies pop-up appear", "without a question mark"): "Please agree to our updated privacy page.", or "We've updated our privacy page." with OK. Never two. It never darkens or blocks the page, and sits above a phone's tabs.
  Only the agree button is a yes: closing the bar, or "No, thank you", isn't, and the stories stay open either way. It asks Google members (behind the grown-up sum) and Account can
  change the answer; others who joined before are told once. The line for Google members links to `/privacy#google-use`, the sentence on how their name and email are used: the line doesn't say it, so keep that sentence plain. `supabase/044_privacy_answers.sql` saves the answer, the date and the page's date. Saying no
  changes nothing else. When `/privacy` changes so that members must be asked again, change its date and `privacy_page()` together. No email goes out for this.
- `counted_members` says who counts, for these views and `/api/stats`: a confirmed account that isn't an admin, a test address or one of our
  own (all three: `left_out`). Our own go in `excluded_accounts` (ids) or `own_addresses` (LIKE patterns), straight in the database, never in a file. A new series also goes in `counted_watching`.
- The portal's role `wonderapps_dashboard` can read those seven views, `left_out_check` (must stay empty) and none of our tables. Its login and password are set straight in the
  database, never in a file or a chat. A new function a visitor may start needs `revoke ... from public`, or that role can start it too.
- Known limit: Supabase opens its own `net` schema (two tables, 12 functions that send web requests) to every role, and we can't close it.

## Branding (Admin → Branding, 2026-12-25)
- The founder: "I should be able to just enter the name in that branding section, and all the places should replace" the old one; logo, colours
  and "any other specification" too, for "the entire application, emails, etc.". The name, short and legal name, headline, tagline,
  description, support email, logo, app icon, share picture, colours and fonts are all set there. Never add a second place for one.
- **Write pages as usual**, with the starting name, address, logo and colours in them (`brand.js` `DEFAULTS`). The build
  (`lib/brand-build.js`, run by Vercel on every deploy) writes the saved ones in; saving starts a deploy, about a minute. With nothing
  changed in the admin page, the live files are exactly the ones in the repository. The live site is the `public/` folder that build makes.
- A colour that carries a meaning stays: write a series' colour as `--c:#...`, and badge or chart colours as quoted strings in a script.
- Server code asks `lib/brand.js`; emails use `{{ .SiteName }}`, `{{ .Tagline }}` and `{{ .Logo }}`, filled in by send-email at each send.
- `production/tools/brand_check.js` fails a PR when a page keeps an old name, logo or colour, or when the starting words on a page
  and in `brand.js` differ. Changing one of those words? Change both.
- Not covered, because they are made elsewhere: names drawn inside videos, the web address, the Android TV app's icon and name
  (`tv-app/`, Google Play), Google's sign-in page.

## Settings and security
- **Avoid Vercel env vars for config.** Put settings (SMTP, voices, keys) in the admin portal, stored admin-only in
  Supabase, secrets in Vault. (2026-12-13)
- Any new external host (script, font, API, media) must be added to the CSP in `vercel.json` or browsers block it.
- The Supabase Send Email hook must answer at once (5 s limit); never make it wait on SMTP.
- Emails: slim one-line footer, plain personal tone, no List-Unsubscribe; pilot invite is a plain letter.
- **No email loads anything from the web** (the founder, 2026-12-25: "none of the emails face this issue"), so no mail app shows a "Show images"
  warning. The logo beside the site's name travels inside the email itself (`cid:logo`, switched off in Admin → Branding), and there is no
  hidden preview text. The admin page refuses a template
  with a picture (`supabase/035_emails_load_nothing.sql`); the Database and Main journeys checks fail on one.
- **An email someone can ask for again has its time, to the second, in the subject** (2026-12-26, HUB-35): confirm, reset, magic link, email change. With the same
  subject Gmail joins them in one conversation and hides the button of the newer one behind "...". `send-email` adds it (`stamped`).
- **The logo is an inline part of the email** (HUB-36): `cid:logo` with `contentDisposition: "inline"`, next to the HTML, never an ordinary attachment.
- **Deleting an account sends one last email** saying it is done (the founder, 2026-12-26). The address is forgotten the moment it is sent
  (`supabase/038_goodbye_email.sql`, template "Account deleted"). `journeys.yml` tests it.
- Update `/privacy` and `/terms` when payments go live or new data/providers are added. DPDP work is on hold.
- New series: add its cast to `production/avatars/make_avatars.py`. Never rename or remove an avatar id in use.

## TV mode and the Android TV app (the founder 2026-12-23)
- The TV app (`tv-app/`) is a thin wrapper that opens waysofwise.com full screen, so a site change reaches TVs at once and
  the app itself rarely needs an update. TV mode is `tv.js` + `tv.css`, loaded by `config.js` only inside that app or after
  opening `/?tv=1` on a computer (`/?tv=0` turns it off). Phones and computers never download it.
- **Everything must work with the remote alone**: arrows, OK, Back, play/pause. A new button, menu, sheet or page needs to be
  reachable that way, with the bright highlight, or be hidden in `tv.css`. `production/tools/tv_check.js` tests it on every PR.
- Player on a TV: OK plays or pauses, left/right skip 10 s, up opens the suggested stories, down the controls. The title,
  buttons and stories sit beside the video, never on it, and fade while it plays. Sums (`quiz.js`) are answered with OK.
- Back goes up one level (player, the page it was opened from, Home, out of the app), never through the browser history.
- Google Play's TV rules: a story pauses when the viewer switches to another app (no background sound on a TV); nothing opens
  a browser or another site; black beside the video; nothing important within 48 px of the sides.
- Not on the TV: share, downloads, watch offline, floating window, install, admin, and Google sign-in (Google blocks it
  inside TV apps). Viewers log in with email and password.
