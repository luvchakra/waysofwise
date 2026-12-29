# The Ways of the Wise: rules for every Claude session

This file is read automatically by every Claude session that opens this repository (Claude Code, Claude Duet,
project threads). It holds **the founder's standing rules** so nobody has to repeat them. The founder is the owner
(GitHub `luvchakra`). If the founder says something different in the conversation, his newest words win; then
update the rule here in the same PR so the next session gets it too.

**Before any work, read the rule file(s) for what you are touching:**

| You are working on | Read |
|---|---|
| Anything (git, PRs, merging, threads, updates, rendering, credits) | [docs/rules/workflow.md](docs/rules/workflow.md) |
| The website, player, admin portal, sign-in, privacy, payments | [docs/rules/site.md](docs/rules/site.md) |
| Any episode of any series (story, narration, voices, music, captions, length, publishing) | [docs/rules/episodes.md](docs/rules/episodes.md) |
| One series | its file in [docs/rules/series/](docs/rules/series/) (whisker, vedas, superstitions, science, english, computers, numbers, money) |
| Servers and storage (R2, Vercel, Supabase, GitHub Actions, ElevenLabs) | [docs/rules/ops.md](docs/rules/ops.md) |

**Before any new video is created or an existing video is updated, read `docs/rules/episodes.md` and the series
file first** (the founder, 2026-12-19). The hook in `.claude/settings.json` (`.claude/hooks/rules_gate.py`) blocks
render, re-render, publish and `production/` edits until this session has read them.

## The rules that matter most (short form)

1. **Merge your own PRs to `main` once checks pass, without asking**, then verify the change on https://waysofwise.com.
2. **Own branch only.** Check recent commits and open PRs for the same files first, update from latest `main` just
   before pushing, never touch another session's branch or PR, **never force-push**. Tell the founder about any overlap
   instead of resolving it yourself.
3. **Every episode, every series:** cold open, then a **good cliffhanger**, then the series intro, then the story.
4. **Storybook narration**: a warm storyteller who has a heart-to-heart talk with the child. Heartfelt, never preachy.
5. **Captions** stay in the Instagram Reels safe zones (`production/safe-zones.json`), at most 2 lines, never over the
   player's title. **Characters never cover the prop being talked about.**
6. **Hindi words** come from `production/hindi/lexicon.json` (Devanagari to the voice, Roman letters in captions).
7. **Music cues play once at a mood change, then silence.** Clean sound: no needless filters, no noise.
8. **Render on GitHub Actions** where possible, not in the cloud container. **Minimise ElevenLabs credits.**
   **Never commit a video to git, on any branch**: videos live only in R2 (the founder, 2026-12-24; [ops.md](docs/rules/ops.md)).
   **New episodes always use ElevenLabs** for voices and music, in every series (the founder, 2026-12-19), except Vedas and Science's "How Nature Built It", which keep their free voices (the founder, 2026-12-29 and 2026-12-23). Live episodes
   keep their voices unless the founder asks.
9. **Publish straight to the website** (the founder, 2026-12-19: "from now on directly upload to website unless i say
   otherwise"). No waiting for a review OK: render, check, publish, then share the phone copy so he can watch it.
   Hold back only when the founder says so. New episodes come out on a **Sunday at 10 AM India time** (the founder, 2026-12-28): one a week in each series (the founder, 2026-12-29), as far as the ElevenLabs credits reach: their `"added"` time is that Sunday, `T04:30:00Z`, and **no feature flag** unless the founder
   asks for one (the founder, 2026-12-19: "no need for feature flag for the new episodes being created, unless told otherwise").
10. **Every change to an episode or the player also goes into the framework/templates**, so future episodes follow it.
    A new rule from the founder goes into these docs in the same PR.
11. Signed-out visitors can't play anything; no individual's name on episodes; downloads only for admins in the admin portal.
12. Write to the founder in plain, short, full sentences. Lead with the result.
13. **The owner's name stays out of GitHub** (the founder, 2026-12-29): write "the founder" in files, comments, pull requests and commit
    messages, and leave out the "Requested by" line ([workflow.md](docs/rules/workflow.md)). `luvchakra` stays.

## Where things are

- Site: static pages at the repo root + Vercel functions in `api/` + `lib/`. Only `main` deploys (no previews),
  through the release pipeline: [docs/releases.md](docs/releases.md).
- Episode lists: `episodes.json` (Whisker), `vedas.json`, `science.json` (Superstitions, ids `wos..`), `sci.json`
  (Science), `eng.json`, `comp.json`, `num.json`, `mon.json`.
- Project status snapshot and open work (handoff to Claude Duet, 2026-12-19): [docs/HANDOFF.md](docs/HANDOFF.md).
- Test site (own database, no real emails): [docs/test-site.md](docs/test-site.md).
- Production kits: `production/` (start with `production/README.md`). Database: `supabase/NNN_*.sql`.
- Guards that run on every PR: `.github/workflows/caption-guard.yml` (captions, player title, scene/props, `added`),
  `release-checks.yml` (all quick checks on one machine: Hindi words, search and ages, rule files, leaked keys, locks, branding), `database.yml` (the SQL and who can see what, on a throwaway database),
  `journeys.yml` (joining, logging in, watching, sharing and the rest, on a throwaway copy of the site).
