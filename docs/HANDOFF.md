# The Ways of the Wise: handoff to Claude Duet

Written 2026-12-19 15:30 UTC; refreshed 2026-12-20 02:10 UTC (07:40 India time) from the project threads, project notes
and the repo at `main` 5392578. No project thread is running any more: every open item below is Duet's.
This is a snapshot. Where it disagrees with the repo (`CLAUDE.md`, `docs/rules/`, the series JSONs), the repo wins.

---

## 1. Paste this into Claude Duet

> You are taking over all work on **The Ways of the Wise** (repo `luvchakra/waysofwise`, site https://waysofwise.com),
> not just Vedas. Until now several Claude project threads did the other series; from now on you own everything.
>
> 1. Pull the latest `main`. Read `CLAUDE.md`, then `docs/HANDOFF.md` (full project status, open work, how rendering
>    and publishing work), then `docs/rules/workflow.md`. Before touching any episode, read `docs/rules/episodes.md`
>    and that series' file in `docs/rules/series/` (the repo hook blocks render/publish until you have).
> 2. Follow the founder's standing rules in those files without asking him to repeat them. The most important: merge your
>    own PRs once checks pass and verify on waysofwise.com; own branch only, never force-push, update from `main`
>    before pushing; cold open, then a good cliffhanger, then the series intro, then the story; new episodes use
>    ElevenLabs and spend as few credits as possible; render on GitHub Actions; publish straight to the site unless
>    the founder says to hold; new episodes get an `"added"` time and **no** `"flag"` unless the founder asks for one (the founder, 2026-12-19 15:53 UTC).
> 3. Before starting any item, check open PRs and the last day of commits for the same files, and tell the founder about any
>    overlap instead of resolving it yourself. All the other Claude threads have finished (last merge PR 222, 2026-12-19
>    17:05 UTC), so nobody else is working in the repo. Two jobs were handed to you by the founder (2026-12-19 15:55):
>    the Whisker story-only ending for the remaining episodes, **starting with ep04, whose publish was cut off**
>    (item 1), and Computers episodes 6-10 (item 3). Numbers eps 1-5 are finished and live with the new intro.
> 4. Then give the founder a short status in plain sentences and ask which open item (section 5 of HANDOFF.md) he wants
>    first. Items marked "waiting on the founder" need his answer before you start them.
> 5. Any new rule the founder gives goes into `CLAUDE.md` / `docs/rules/` in the same PR. The repo is public: never commit
>    emails, tokens, keys or personal paths.

---

## 2. Where the rules live

| File | What's in it |
|---|---|
| `CLAUDE.md` | Top 12 rules and the index. Auto-read by every session. |
| `docs/rules/workflow.md` | Git, PRs, merging, branches, rendering, publishing, credits, talking to the founder. |
| `docs/rules/site.md` | Website, player, admin portal, sign-in, privacy, flags, downloads. |
| `docs/rules/episodes.md` | Every episode of every series: story shape, narration, sound, voices, captions, length, publish steps. |
| `docs/rules/series/*.md` | One per series: whisker, vedas, superstitions, science, english, computers, numbers, money. |
| `docs/rules/ops.md` | R2, Vercel, Supabase, GitHub Actions, ElevenLabs. |
| `.claude/hooks/rules_gate.py` | Blocks render/publish commands and `production/` edits until episodes.md + the series file are read. |
| `docs/rules/check.py` | CI "Quick checks": links, series coverage, hook wiring. A new series JSON fails CI until it has a rules file. |

### Standing rules, short form (all from the founder; full text in the files above)
1. Merge your own PRs to `main` once checks pass, without asking, then verify on waysofwise.com.
2. Own branch only; check recent commits/open PRs for the same files; update from `main` just before pushing; never
   touch another session's branch or PR; never force-push; tell the founder about overlap.
3. Every episode: cold open, then a good cliffhanger (a shot named `cliffhanger` with lines), then the 5.5 s series
   intro, then the story.
4. Storybook narrator: warm, asks the child questions, last line is a heart-to-heart to the child. Heartfelt, never
   preachy. Wise characters are a caring big brother/sister and say how they feel.
5. Captions in the Instagram Reels safe zones (`production/safe-zones.json`), at most 2 lines, never over the
   player's title. Characters never cover the prop being talked about. Nobody stands in front of a screen.
6. Hindi words from `production/hindi/lexicon.json` (Devanagari to the voice, Roman in captions). New episodes only.
7. Music cues play once at a mood change, then silence. Clean sound: no needless filters, no noise. Clear voices:
   never slow TTS much below natural speed; make pace with pauses.
8. Render on GitHub Actions, not in a container. New episodes always use ElevenLabs (voices + music). Live
   episodes keep their voices unless the founder asks. Minimise credits: cache, one take, never retry.
9. Publish straight to the website unless the founder says to hold. Then share a ~540 px, ~13 MB phone copy (his Android
   can't preview 60 MB files). Keep the old file at R2 `orig/`.
10. Every change to an episode or the player also goes into the framework/templates. New rules go into the docs in
    the same PR.
11. Signed-out visitors can't play anything; no individual's name on episodes; downloads only for admins in the admin
    portal (Reel copy at most 2:59). No feature flag on new episodes unless the founder asks; never switch a flag on yourself.
12. **No Message toggle any more**: every video plays to its own end (the founder, 2026-12-22). Quality, Auto next and Watch
    offline are inside the player's gear.
13. Write to the founder in plain, short, full sentences. Lead with the result. Times in India time. When he asks for hourly
    updates, give them until the work is done. Resolve finished threads without asking. DPDP work is on hold.

---

## 3. Status of every series (2026-12-19, from `main`)

Published = entries in the series JSON. Planned = `const SEASONS` in the series page. Supabase has no episode table.

| Series (JSON, ids) | Published | Planned total | Notes |
|---|---|---|---|
| The Ways of Whisker (`episodes.json`, `ep01`..) | 48 (S1-S4, 12 each) | 60 (S5 = 12, first one made) | `ep49` comes out by itself on Sunday 17 January 2027 (added 2026-12-29). S4E1 (ep37) remade with the new rules, live v8 (5:18, Reel 2:57, Message toggle). Story-only ending rolled out to ep01, ep02 (live, storyEnd set); the other 45 are Duet's (item 1). Hindi audio for S1 at R2 `hi/`. |
| The Way of Vedas (`vedas.json`, `v01`.., `s2e01`..) | 33 (S1 10, S2 8, S3 8, S4 7), plus 15 (S5E1-9, S6E1-6) that come out one each Sunday, 3 January to 11 April 2027 | S6E7 onward has no script | Duet's series. Narration scripts written (PR 184), not voiced. |
| The Ways of Superstitions (`science.json`, `wos01`..) | 28 (S1 8, S2 10, S3 10) | 100 (S4-S10 not started) | `wos09` and `wos10` come out by themselves on Sundays 3 and 10 January 2027, 10 AM India time (added 2026-12-28). All 28 videos show and say the new name (published 2026-12-15, checked 2026-12-24). |
| The Ways of Science (`sci.json`, `sci01`..) | 40 (all three levels complete, plus How Nature Built It 10) | 40, and new How Nature Built It films | `sci41` comes out by itself on Sunday 10 January 2027 (added 2026-12-29). All 10 remade with the ElevenLabs framework and live. Flag `sci-season1` (eps 2-10) switched ON 2026-12-19 11:20 UTC. Intermediate (sci11-20) live 2026-12-23, no flag, full length (5:18 to 5:30). Advanced (sci21-30) live 2026-12-23, no flag, full length (5:13 to 5:26). |
| The Ways of English (`eng.json`, `eng01`..) | 30 (Basic, Intermediate and Advanced complete) | 30 | All 30 made and live: eng11-22 and eng23-30 on 2026-12-23, full length (5:03 to 5:29), ElevenLabs voices (every line committed in `production/eng/framework/eleven/mp3/`, never regenerate). |
| The Ways of Computers (`comp.json`, `cmp01`..) | 30 (all three levels complete) | 30 | Finished 2026-12-23. cmp01-10 Basic, cmp11-20 Intermediate, cmp21-30 Advanced: all public, no flags, 5:02 to 9:56 each. The new levels are staged from data (`story_<id>.py`, `stage.py`); voices are long ElevenLabs takes cut into lines (never order them again), see `docs/rules/series/computers.md`. |
| The Ways of Numbers (`num.json`, `num01`..) | 30 (all three levels complete) | 30, and new Sunday Stories | `num31`, the first of the Sunday Stories, comes out by itself on Sunday 24 January 2027 (added 2026-12-29). Finished 2026-12-23. num01-10 Basic, num11-20 Intermediate, num21-30 Advanced: all public, no flags, series intro and sums with tap-to-answer (four sums in num11-30). The older levels use `num/lesson.py` and `num/figs.py`; voices are long ElevenLabs takes cut into lines (about 19,700 credits, never order them again), see `docs/rules/series/numbers.md`. |
| The Ways of Money (`mon.json`, `mon01`..) | 30 (all three levels complete) | 30 | Finished 2026-12-23. mon01-10 Basic, mon11-20 Intermediate, mon21-30 Advanced: all public, no flags, the older levels 4:11 to 5:02. They use `mon/lesson.py`, `mon/figs.py` and `mon/town.py`; voices are long ElevenLabs takes cut into lines (about 24,500 credits, never order them again), see `docs/rules/series/money.md`. mon01 narration script (PR 183) not voiced. |
| **Total** | **269** | **416** | |

Nothing new was published or merged between 2026-12-19 17:05 UTC and this refresh.

Behind flags right now: none that are off (`sci-season1` and `num-sums` were switched on, then removed). So all 264 are visible to everyone.

---

## 4. What happened today (2026-12-19)

- **Rules in the repo** (PR 204): `CLAUDE.md` + `docs/rules/` + the rules gate hook. Later PRs added: publish straight
  to the site; new episodes always ElevenLabs; nobody in front of a screen (PR 211); Message toggle Whisker-only (PR 216).
- **Science (sci)**: ElevenLabs framework (PR 190); all 10 episodes remade (cold open, cliffhanger, intro, big lists,
  ElevenLabs voices) and published (PRs 194, 195, 197, 198, 202, 203, 205, 208); flag `sci-season1` turned on by the founder.
- **Whisker**: Science rules framework for Whisker (PR 200), S4E1 remade through v8 (PRs 201, 206, 209, 212, 215):
  slower website copy, Reel copy for admin downloads, clear voices, smooth music, Message toggle + smooth ending.
- **Computers (Blockpur)**: eps 1-5 live (PRs 191, 207, 213); screen-blocking fix re-rendered eps 1-3.
- **Numbers**: Season 1 complete (num01-10). num02-10 have sums and tap-to-answer on the site (PR 214), all public, no flags.
- **Narration scripts** for every series (PRs 179-185), scripts only.
- **Hindi pronunciation framework** (PRs 186-188): one lexicon, Hindi words guard on PRs, ear-check workflow.
- **Site**: New-episode badge (PRs 177, 178, 192), feature flags (PR 176), Usage stats without admins (PR 196),
  media audit tool (PR 210: all 146 copies matched after fixes), Kaalu & Tara tagline "myth busters" (PR 193).
- **R2 cleanup**: 5 GB of leftovers deleted with the founder's OK (now ~18 GB).

---

## 5. Open work

| # | Item | State | Next step |
|---|---|---|---|
| 1 | ~~Whisker story-only ending + Message toggle for the remaining 45 episodes~~ | Done 2026-12-20 by Duet: all 48 Whisker episodes end with the story; `storyEnd` and the new `len` are in `episodes.json` (ep04 PR 224, the rest in the PR after it). ep04's cut-off publish was re-run (`orig/` kept the true originals). The scene check now lets old episodes ep28-ep36, ep38-ep48 re-render with their live framing (PRs 225, 227; they are in `scene_baseline.json`). Rollout branches left on GitHub: `rollout/whisker-ep04-redo-1220`, `rollout/whisker-rest-1220`, `rollout/whisker-s3s4-1220`, `rollout/whisker-ep38-ep39-1220`. | The founder checks one episode on his phone with Message off and on. |
| 2 | ~~Numbers series intro + cliffhanger rewrite~~ | Done 2026-12-19 (PR 221, publish run 50513858838): `series_intro(EP)` in `num/intro.py` (7 s, all five characters, jingle `eleven/music/num_intro.mp3`) in num01-05; eps 2-5 have new cliffhanger shots. Every new Numbers episode must call `series_intro(EP)` after its cliffhanger (docs/rules/series/numbers.md). | Nothing, unless the founder asks for changes to the intro. |
| 3 | **Computers eps 6-10** | **Done 2026-12-20** (Duet): all five live (PRs 226, 228 and the eps 7/9/10 PR). The Blockpur kit is on `main` (`production/comp/blockpur/`); `claude/project-thread-bxmao1` is no longer needed for it. About 10k ElevenLabs credits. | Eps 1, 2, 3 and 5 have Mausa-ji partly in front of the PC screen in the last shop scene: the founder decides whether to re-render them. |
| 4 | ~~Flag `num-sums` is OFF~~ | Done 2026-12-19: the founder said new episodes need no flag, so the flag was removed and num02-05 are public. | Nothing. |
| 5 | **Narration scripts awaiting the founder's review** | Scripts only, nothing voiced: Whisker (PR 182), Vedas (PR 184), Superstitions (PR 185), English (PR 180), Numbers num01 (PR 179), Money mon01 (PR 183), Science (PR 181, now used in the remakes). Each has review doc + 3-4 intro ideas. | Ask the founder which to voice next. Voicing live episodes needs his OK (they keep their voices otherwise). |
| 6 | **eng06 "Haaye" question** | Aunty's "Hai!" (eng06, line a3) is read as "है" because the lexicon maps "hai". Fix = change the story line to "Haaye!". eng06 is live; changing it means a re-voice/re-render. | Ask the founder whether to fix it (new-episode-only rule means it stays unless he says). |
| 7 | **Delete my account** (blocked since 12-17) | Built and live (PR 173, SQL 025 applied). Not tested end to end. | The founder tests with a throwaway account (not the admin one). Then close. |
| 8 | **Admin usage stats refresh** (blocked since 12-15) | The 3 test pilot invites were revoked by the founder on 2026-12-19 with SQL 028. Probably done. | Confirm with the founder that Pilot activity looks right, then close. |
| 9 | **Instagram one-click publish** (blocked since 12-14) | Waiting for the founder to sign in to Instagram/Facebook in the desktop app's browser pane. | Ask if he still wants it. |
| 10 | **Science intro sign-off / sci01 "Kyun"** | Science intro is in every remade episode now; sci01 remade (says "Why"). | Nothing unless the founder raises it. |
| 11 | `wos09`/`wos10` (Superstitions) unpublished | Scheduled 2026-12-28: Sundays 3 and 10 January 2027. | The founder can move or cancel a date before then (`added` in `science.json`). |
| 12 | **Payments** (Razorpay/Stripe) | Not wired; account page says "Memberships open soon". Privacy/Terms must update when they go live. | Only when the founder asks. |
| 13 | **Leftover branches** to delete (the cloud proxy couldn't): `render/sci-season1`, `review/sci-season1`, `posters/sci-season1`, `publish/sci-season1`, `media/cmp02-cmp03`, `publish/whisker-ep37-audio`, `rollout/whisker-batch1`, `rollout/whisker-batch2`, `claude/whisker-ending-rollout-1797693538`, `claude/project-thread-xvn5bw` (merged), `audit/num-sums-2`, `audit/site-media-1219`, old PR 23 `science-ep17-poster` (stale since 12-14). The Blockpur kit is copied (item 3), so `claude/project-thread-bxmao1` can go too, with `render/comp-blockpur-cmp06`, `render/comp-blockpur-cmp07-10`, `media/cmp06`, `media/cmp08` and `media/cmp07-09-10` (Computers eps 6-10, all live). | Housekeeping. | Ask the founder before deleting; never delete another live session's branch. |

---

## 6. How rendering and publishing work

**Pipeline per episode** (`docs/rules/episodes.md` §7): read rules → write story + narration → make missing voice lines
(ElevenLabs) → render on GitHub Actions → checks (scene check 0, caption guard, safe zones, audio check, length) →
publish → phone copy to the founder → JSON `len` (+ `added`, `flag` if new) → HLS rebuild → media audit.

**Workflows** (`.github/workflows/`, all on `main`):

| Series | Render | Publish |
|---|---|---|
| Whisker | `whisker-rules-render.yml` (push `render/whisker-<name>`, ids in `framework/rules-episodes.txt`; videos go to R2 `rerender/whisker/`) | `whisker-rules-publish.yml` (push `publish/whisker-<name>`; old file to `orig/`, cuts `<id>.m4a`, Reel copy) |
| Science, English, Numbers | `series-rerender.yml` (push `render/sci-*`, `render/eng-*`, `render/num-*` with ids in `episodes.txt`; uploads to R2 `rerender/`) | `sci-publish.yml`, `eng-publish.yml`, `num-publish.yml` (push `publish/<series>-*`) |
| Superstitions | `superstitions-rerender.yml` (`render/superstitions-*`) | `superstitions-publish.yml` |
| Computers | `comp-blockpur.yml` on the kit branch (renders ids in `episodes.txt`; `[skip ci]` skips) | `comp-publish.yml` (`publish/comp-*`), new episodes and remakes |
| Vedas | Duet's own pipeline (`production/vedas/`) | — |
| All | `hls.yml` (HLS 360p and full; runs after every publish and once a day, starting machines only when an episode is out of date, or dispatch `only=<ids> force=true`), `media-audit.yml` (push `audit/<name>`; report committed back), `caption-guard.yml`, `hindi-guard.yml`, `rules-docs.yml`, `hindi-earcheck.yml`, `num-phone.yml` (phone copies) | |

Gotchas: pushing the trigger file again cancels a running render (cancel-in-progress). A workflow needs to be on
`main` to be dispatched. Cloud containers can't download Actions artifacts; workflows commit small results (posters, timings) back to the
branch, and videos come from R2 through "R2 links" (`production/tools/r2_links.py`), never through git.

**R2** (private bucket `waysofwise-media-apac`, past the 10 GB free tier): `<series>/<id>.mp4`, `hls/`,
`times/` (when captions sit low), `reel/` (≤2:59 admin copies), `orig/` (replaced originals; Whisker
`orig/epNN.mp4` must stay), `hi/` (Whisker Hindi). Videos never go in git. Publishing deletes its own render leftovers;
ask the founder before other bulk deletes. GitHub Actions holds the R2 secrets.

**Site serving**: `/api/video` checks sign-in, paywall and flags, then signs R2 links (180 s); `?hls=1` adds
`/api/hls` (HMAC-signed playlists, pieces load straight from R2 via bucket CORS). Player `season.html` uses hls.js
(Safari native), falls back to mp4. Offline viewing keeps the 360p level encrypted in the app.

**Vercel**: only `main` deploys (no previews), 100 deploys a day; a rate-limited deploy goes live with the next one.
Check the deploy status on the merge commit before saying something is live. The cloud proxy blocks waysofwise.com;
the Vercel MCP can't see the site's team either, so the deploy status on GitHub + publish logs were used as proof.

**ElevenLabs**: Creator plan (~121k credits/month), connector at half price until 2026-12-31. Use the connector's
`creative_generate_speech` (model `eleven_v3`, stability 0.5, `generations_count` 1, one flow per batch), download from
`fallback_download_url` (elevenlabs.io and its content host are blocked in the cloud), save to the series cache path
(`production/sci/framework/eleven/mp3/`, `production/num/framework/eleven/mp3/`, Blockpur `voices/<id>/`). About
0.5 credit per character, ~30-45 per line. Today's logged spend was roughly 25k+ credits (Science ~16k, Computers eps 4-5
~5k plus earlier episodes, Numbers ~4.4k). Never retry a generation (charges again); the status view cuts prompts at ~200 characters, so
match by prefix; check each mp3 for long silence. `python3 eleven_manifest.py <ids>` lists missing lines; renders stop
if a line is missing rather than paying full price. Voice choices are in each kit's `voices.json`. Voice Design refuses
child-voice prompts.

**Supabase**: migrations `supabase/NNN_*.sql` (latest 028). Applying one: see docs/rules/ops.md. The cloud
Supabase MCP can't see this project, and approval prompts time out when he's away. The route that works: the founder pastes
the SQL into the Supabase SQL editor (or a session drives the built-in browser pane on his PC, where he's signed in).
Edits to `admin_usage`/`admin_planning` start from 028. Settings (SMTP, keys) live in the admin portal / Vault, never
in Vercel env.

---

## 7. Branch and overlap rules

- Work on your own branch; name render/publish branches uniquely (never reuse a branch name; never force-push).
- Before pushing: `git fetch origin main`, check `gh api repos/luvchakra/waysofwise/pulls?state=open` and the last
  day of commits for the files you touch, merge latest `main`.
- Never touch another session's branch or PR. No other session is active now (2026-12-20). `claude/project-thread-bxmao1`
  is the finished Computers thread's branch: copy the Blockpur kit from it, don't push to it.
- If two pieces of work overlap, stop and tell the founder; don't resolve it yourself.
- PRs that only change the video framework can merge as soon as checks pass; that does not publish any video.
