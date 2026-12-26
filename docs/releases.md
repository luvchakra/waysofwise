# Releases: from a pull request to waysofwise.com

Kunal, 2026-12-26: all six apps join WonderApps' automatic release pipeline. Every change goes through five stages and goes live
by itself when they pass. Each has a change request (`CHG-12`) in the private WonderApps portal (`/dashboard/cicd`), with its
tickets, version number, test results and history. The full guide is `docs/releases.md` in `luvchakra/wonder-apps`.

| Stage | What happens here | Where |
|---|---|---|
| Checks | The pull request's own checks; their results are copied to the change request | `release-checks.yml`, `scripts/pr-checks.mjs` |
| Test site | The main journeys on a throwaway copy, then the version is put on [the test site](test-site.md) and checked there | `release.yml`, `scripts/to-test-site.sh` |
| Final check | The read-only checks in `scripts/smoke/` on the version that will go live, before visitors can reach it | `release.yml` |
| Go live | The commit status "Release gate" turns green and Vercel switches waysofwise.com | `release.yml` |
| Live check | The same read-only checks on waysofwise.com; then the tickets are closed | `release.yml` |

A failure stops the change, and before "Go live" the live site is untouched. A docs-only or video-only merge goes through too.

## What a pull request says

- `Fixes WISE-12` closes the ticket once live. `Refs WISE-12` only comments on it.
- `Founder check:` followed by steps, one per line, holds the change until Kunal answers in the portal.
- Ticket numbers only, never ticket text: the repository and its logs are public.

It also waits for Kunal when a new SQL file removes or changes stored data. After his Approve it goes live at the next look of
`release-approved.yml`; GitHub can start that hours late, so run the workflow by hand if it is urgent. There is no one-click rollback:
it needs a hosting key Kunal hasn't approved.

## Not switched on yet

- **`TEST_SITE: "off"`** in `release.yml`: the test site's Vercel project still has to be connected ([test-site.md](test-site.md)).

## When something is stuck

- **A new version isn't live.** The commit status "Release gate" says why. Pending: tests are running, or it waits for an answer.
  Missing: `release.yml` didn't start. Run it by hand with the commit and the address Vercel gave the build.
- **The test database lacks an SQL file.** Run `python3 production/tools/test_site.py db`, then run the release again.
- **Several merges at once** are tested one at a time; if more wait, only the newest runs and carries the others.
- **The portal is down.** Vercel → `waysofwise` → Deployments → the version → Promote. It skips the gate: for emergencies only.

## How it is built

- `scripts/release.mjs` is WonderApps' file with one change, named at its top. Take over fixes made there. It reports with the identity
  GitHub signs for each run; there is no shared secret.
- Vercel must send events to GitHub (`gitProviderOptions.disableRepositoryDispatchEvents: false` on `waysofwise`) and hold builds back
  with the deployment check "Release gate" (production only). Events of the test site's project are ignored.
- Vercel keeps new builds behind its sign-in. One Trusted Sources rule on `waysofwise` (Kunal, 2026-12-27) lets in this repository's
  `release.yml` on `main`, to production builds only, with a pass GitHub signs for each run (`scripts/smoke/entry.js`); no key is stored. The
  final check also proves that a visitor without it is refused. If the rule ever breaks, `FINAL_CHECK: copy` in `release.yml` checks a
  temporary copy made by the same build step instead (`scripts/smoke/serve.js`).
- `/api/version` says which commit answers. `scripts/smoke/test-only.spec.js` tries things, so it runs on the test site alone; everything
  else in `scripts/smoke/` must stay safe on the live site: no signing in, sending or saving.
