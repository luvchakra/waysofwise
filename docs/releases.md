# Releases: from a pull request to waysofwise.com

The founder, 2026-12-26: all six apps join WonderApps' automatic release pipeline. The release starts at the merge, beside
Vercel's build, and the merge goes live by itself as soon as it is built,
unless it could lose stored data ([below](#when-the-founder-is-asked)). Its change request (`CHG-12`) in the private WonderApps portal (`/dashboard/cicd`) has the tickets,
version number, test results and history. The full guide is `docs/releases.md` in `luvchakra/wonder-apps`.

| Stage | What happens here | Where |
|---|---|---|
| Checks | The pull request's own checks, always before a merge; their results are copied to the change request | `release-checks.yml`, `scripts/pr-checks.mjs` |
| Test site | Only when tests can stop a release: the main journeys on a throwaway copy, then [the test site](test-site.md) | `release.yml`, `scripts/to-test-site.sh` |
| Final check | Only when tests can stop a release: the read-only checks in `scripts/smoke/` on the version that will go live | `release.yml` |
| Go live | The commit status "Release gate" turns green, Vercel switches waysofwise.com, and the version gets its number | `release.yml` |
| Live check | Beside the live version, holding nothing: the same read-only checks on waysofwise.com | `release-tests.yml` |

**The switches** are per app on the portal's CI/CD page, for the founder to change; they apply from the next release:

| Switch | Default | On |
|---|---|---|
| Run automatic tests | off | The main journeys run for a release, beside it in `release-tests.yml` |
| Tests can stop a release | off | They run first instead, in `release.yml`, with the test site and the final check; a failure stops the release |
| Check the live site | on | The live check runs after each release |

A build that fails always stops the change, and the live site is untouched. A failure beside a live version undoes nothing: the founder is told.
**A merge that changes nothing on the site isn't built** (2026-12-27, to keep hosting use low): it gets no release and no live check, and its
tickets go out with the next merge that is built. `ignoreCommand` in `vercel.json` decides: `scripts/site-changed.mjs` (WonderApps' file) skips the
build when only `docs/`, `production/`, `tv-app/`, `.github/`, `.claude/`, root Markdown files or the pipeline's own scripts changed since the
version built last. Any doubt builds, and so do an SQL file, an episode list and a redeploy. `scripts/branding-changed.mjs` runs first and builds
when Admin → Branding was saved and isn't live yet. Hosting then says "Canceled by Ignored Build Step". `scripts/` isn't in `.vercelignore`,
because Vercel deletes what is listed there before it asks; `lib/brand-build.js` keeps it off the site.
After such a merge `/api/version` keeps showing the older commit. That is right: don't wait for it, and don't redeploy.

## What a pull request says

- `Fixes WISE-12` closes the ticket once live. `Refs WISE-12` only comments on it.
- `Founder check:` followed by steps, one per line, shows them on the change request as "Worth a look". It holds nothing.
- Ticket numbers only, never ticket text: the repository and its logs are public.

## When the founder is asked

Only when a rollback can't undo it (the founder, 2026-12-27: "remove all these dependencies on me, unless it can destroy the website"): a new
SQL file that can lose or break stored data (drop, truncate, delete, rename, change of type, `set not null`). Everything else goes live by
itself. Spending money and messaging people are still asked first, before the work.

- **It is asked before the merge.** Open the pull request first. Its check "Stored data" (`release-checks.yml`) is red until the founder says yes
  in the portal; it then runs again by itself. **Until it is green, don't merge and don't run that SQL on the live database, by hand
  either.** Main has no branch protection, so nothing but this rule stops you.
- The yes covers those very files: editing one asks again.
- SQL that only adds needs no answer. Rights and function names don't count. These do: `do $$ … $$` blocks, an `update` of a column the same
  file didn't add, and an insert that overwrites rows already there (`on conflict do update`), also inside a function
  that the same file creates and runs.
- **Changing only the wording of our emails needs no yes** (the founder, 2026-12-28, in the WonderApps chat). `scripts/wording.json` names what
  that covers: `subject`, `html`, `default_subject` and `default_html` of `email_templates`. An `update` or `on conflict do update` that
  sets only those goes live by itself; setting any other column too (`name`, `sort`, `updated_at`) asks, and so does deleting rows or changing
  the table. The list counts as it stood before the pull request. **A new entry needs the founder's yes.**
- **The check can't see what a function already in the database does.** When a new SQL file calls one that could change or remove stored
  rows, say so in the PR and wait for the founder's yes before running it.

**Rolling back:** the WonderApps portal has a Roll back button. The founder approved the hosting key it needs; it works for the live
Vercel project only, and the portal has it. **The key runs out on 2027-12-28** (the founder, 2026-12-28: one-year keys, not keys that never end),
and the button stops working then unless WonderApps has a new one. The button needs two versions listed in the portal. **Tested on the live site on
2026-12-28:** v31 was live for 23 seconds, then "Put v32 back" returned the same build, without a new one. A rollback brings back the site's
files, not the database. Don't merge or save Admin -> Branding between the two buttons: a new build gets in the way.

## Not switched on yet

- **`TEST_SITE: "off"`** in `release.yml`: the test site's Vercel project still has to be connected ([test-site.md](test-site.md)).

## When something is stuck

- **A new version isn't live.** The commit status "Release gate" says why. Pending: tests are running, or it waits for an answer.
  Missing: `release.yml` didn't start at the merge. Vercel's "ready" signal then starts it (`release-start.yml`), and after that the clock of
  `release-approved.yml`; if all fail the founder is told. Or run `release.yml` by hand with the commit.
- **The test database lacks an SQL file.** Run `python3 production/tools/test_site.py db`, then run the release again.
- **Several merges at once** are released one at a time; if more wait, only the newest runs and carries the others.
- **The portal is down.** Vercel → `waysofwise` → Deployments → the version → Promote. It skips the gate: for emergencies only.

## How it is built

- `scripts/release.mjs` is WonderApps' file, unedited. Take over fixes made there. It reports with the identity
  GitHub signs for each run; there is no shared secret.
- Vercel must send events to GitHub (`gitProviderOptions.disableRepositoryDispatchEvents: false` on `waysofwise`) and hold builds back
  with the deployment check "Release gate" (production only). `release-start.yml` sees that a held version is
  built from Vercel's status on the commit ("Waiting for checks to complete"). Events of the test site's project are ignored.
- Vercel keeps new builds behind its sign-in. One Trusted Sources rule on `waysofwise` (the founder, 2026-12-27) lets in this repository's
  `release.yml` on `main`, to production builds only, with a pass GitHub signs for each run (`scripts/smoke/entry.js`); no key is stored. `release-tests.yml`
  isn't in the rule because it opens only waysofwise.com. The final check also proves that a visitor without it is refused. If the rule ever breaks, `FINAL_CHECK: copy` in `release.yml` checks a
  temporary copy made by the same build step instead (`scripts/smoke/serve.js`).
- The release jobs download only `scripts/` and the files at the root (`sparse-checkout`): all of this repository is about 860 MB, which took a
  minute and sometimes hung. A job that needs the rest runs `git sparse-checkout disable` first.
- `/api/version` says which commit answers. `scripts/smoke/test-only.spec.js` tries things, so it runs on the test site alone; everything
  else in `scripts/smoke/` must stay safe on the live site: no signing in, sending or saving.
