# The test site

**https://waysofwise-test.vercel.app**: a full copy of the site to try things on, completely separate from the live one
(WISE-02; the founder, 2026-12-25: "set it up now and keep it ready").

**It is becoming part of the releases** (the founder, 2026-12-26: join the automatic release pipeline, [releases.md](releases.md)). Each
new version of `main` is put here and checked before it can go live, once the Vercel project is connected (below) and the founder lets
tests stop a release (a switch in the portal, off by default). A session may
still try its own branch here; the next release replaces it.

| | Live | Test |
|---|---|---|
| Address | waysofwise.com | waysofwise-test.vercel.app (hidden from search engines; a pink TEST label on every page) |
| Vercel project | `waysofwise`, deploys `main` by itself | `waysofwise-test`, built from the machine-made branch `test-site`, or updated by the command below |
| Database | Supabase `waysofwise` | Supabase `waysofwise-test` (`ditneatukwvhcfbwaqag`) |
| People | real | made up, all `@example.com`, plus admin accounts the founder asks for |
| Videos | the episodes, in R2 | one short test pattern in place of every episode |
| Emails | sent | **never sent**: kept in a test mailbox, `/test-mail`, for the test admin |

Both are on free plans. The test site holds no storage, mail or live database key, so it can't change a video, reach a real
person or touch live data. **Keep it that way:** never copy live data to it, never give it a live key.

## Logins

They are in the project's files, `test-site/logins.md`, never in this repository. `seed` makes new passwords for
the made-up people only. `admin <email>` adds an admin of the founder's (password on standard input, never on the command line or in this
repository) and `seed` leaves that account alone.

## Using it (from a Claude session)

```
python3 production/tools/test_site.py db       # SQL files the test database doesn't have yet
python3 production/tools/test_site.py deploy   # puts this checkout, any branch, on the test site (about a minute)
python3 production/tools/test_site.py check    # is it up, separate, and unable to send email?
```

To try a change before it goes live: check out its branch, run `db` (if it has SQL) and `deploy`, and test. Only one version is
there at a time, so put `main` back afterwards. `server` sets it up again (run it after a change to `send-email` or `stats`), and
`seed <file>` puts back the made-up accounts. Each deploy counts towards the same 100 a day as the live site.

The tool swaps every live address and key for the test one and stops if one is left. A PR that adds a new place with a live address or
changes how email is sent may need a line in the tool; the "Test site" check on the PR says so.

## Connecting it to releases (once)

GitHub holds no Vercel key, so the pipeline writes the test copy to the branch `test-site` and Vercel builds that. It needs:

1. Vercel → `waysofwise-test` → Settings → Git → connect `luvchakra/waysofwise` (only a person with GitHub connected to Vercel can).
2. Production branch `test-site` (Settings → Environments → Production). The project ignores every other branch, so `main`, which
   points at the live database, can never be built there.
3. `TEST_SITE: "on"` in `.github/workflows/release.yml`.
4. Vercel then names its statuses per project ("Vercel – waysofwise"): look at a commit on main and put the exact name in `VERCEL_STATUS`
   in `release.yml`, `release-start.yml` and `release-approved.yml`.

A release stops when the test database lacks one of its SQL files (`test_site.py applied`): run `test_site.py db` before merging.

## What it can't test

- Real videos, streaming quality levels and admin downloads: it has no storage key. Watching and locks work with the test pattern.
- Continue with Google (it needs a Google client of its own), the robot check, voices and `/api/stats`, until each gets its own test key.
- Whether an email arrives in a real inbox. Its words and links can be checked in the test mailbox.

Supabase pauses a free project after a quiet week. The three daily calls in `vercel.json` also run on the test site and keep it awake.
If it is paused all the same: Supabase → `waysofwise-test` → Restore.
The test site is always built: its copy of `vercel.json` has no `ignoreCommand`.
The automatic checks on PRs don't use this site; they build their own throwaway copy ([rules/ops.md](rules/ops.md)).
