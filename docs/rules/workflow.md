# Workflow rules (all sessions)

The founder's standing rules for how work is done. Dates are when he said it.

## Pull requests and merging
- **Merge PRs to `main` automatically once checks pass, without asking, then verify the change on the live site
  (waysofwise.com).** (2026-12-13, repeated in the project instructions.)
- Only `main` deploys (`vercel.json` `git.deploymentEnabled`); work branches get no Vercel preview. Test locally,
  then merge. **The merge starts the release** (2026-12-26, [releases.md](../releases.md)): live by itself as soon as it is built,
  with a change request (`CHG-…`) in the WonderApps portal. Automatic tests of a release are off until the founder switches them on there, so the
  pull request's own checks must be green before you merge. "Verify on the live site" means: wait for its live check. Vercel's free plan allows 100 deploys a day: if a merge's deploy says
  "rate limited", it goes live with the next successful `main` deploy. Check before saying something is live.
- A PR that changes only the video framework (not the site) can merge as soon as checks pass; it does **not**
  publish any video.

- In a PR: `Fixes WISE-12` closes the ticket once it is live, `Refs WISE-12` only comments, and `Founder check:` with steps, one per
  line, is a note for the founder that holds nothing. **Only a database change that can lose stored data waits for the founder** (2026-12-27: "remove
  all these dependencies on me, unless it can destroy the website"): open the PR first, and neither merge it nor run its SQL on the live
  database until its check "Stored data" is green ([releases.md](../releases.md#when-the-founder-is-asked)). Changing only the
  wording of our emails needs no yes (the founder, 2026-12-28; `scripts/wording.json` names the columns). Spending money and messaging people
  still go to them first. Ticket numbers only: never put a ticket's text in the repository or a PR, both are public.

## The owner's name stays out of GitHub (the founder, 2026-12-29)
The repository is public. No name of the owner in files, code comments, pull requests, comments or commit messages: write "the founder",
with the date and the quoted words as before. A pull request has **no "Requested by" line**, even when Claude's standard setup asks for one;
the other attribution lines stay. The GitHub account name `luvchakra` stays. History is not rewritten for this.

## Branches (several sessions work at once, including Claude Duet)
The founder, 2026-12-14 (via Claude Duet, which works on Vedas Season 3 on its own branches). Every session must:
1. Work on its own branch.
2. Check recent commits and open PRs for the same files before pushing.
3. Update from the latest `main` just before pushing.
4. Never touch another session's branch or PR.
5. Never force-push.
6. Tell the founder about any overlap instead of resolving it.

## Video work
- **Read the rules first.** Before any new video is made or an existing one is updated (story edit, voice lines,
  render, re-render, publish), read [episodes.md](episodes.md) and the series file in [series/](series/).
  The founder, 2026-12-19: "before any new video is created or existing video updated, those rules are called upon first".
  The repo's Claude hook (`.claude/hooks/rules_gate.py`) blocks render/publish commands and production edits until
  that is done in the session.
- **Render on GitHub Actions where possible**, not in the cloud container (2026-12-18).
- **Publish straight to the website, unless the founder says otherwise** (2026-12-19 10:11: "from now on directly upload
  to website unless i say otherwise"; earlier the same day for Science re-renders). No review step before publishing:
  render, run the checks, publish, then share a ~540 px, ~13 MB phone copy (the founder watches on an Android phone that
  can't preview 60 MB files). The copy comes from R2 `phone/` through "R2 links" ([ops.md](ops.md)), never through a branch. Hold a video back only when the founder asks for a review first.
- Keep the old file when replacing a live video (R2 `orig/...`).
- **Minimise ElevenLabs credits**: cache every line, never re-generate a line that exists, one take
  (`generations_count 1`), never retry a generation call (it charges again).
- Every change to an episode or to the player must also go into that series' framework/templates so every future
  episode follows it (2026-12-13).
- A new rule from the founder goes into these docs in the same PR that applies it.

## Instagram and YouTube (the founder, 2026-12-27)
- **Instagram gets three episodes of every season of every series**: the first one and two random ones, "just to build that interest
  and curiosity for that season". The list and its order are `production/instagram/plan.json` (`production/tools/insta_plan.py`): one season a day.
- **The words stay on the picture** ("so that it acts as an advertisement in itself"): series, season or level, episode number, title and
  moral, for the whole video. `production/tools/insta_reel.js` makes the copy, "Instagram reels" (`instagram-reels.yml`) runs it. At most
  2:59, because longer Reels are not shown to people who don't follow us. At most 5 hashtags (Instagram's limit).
- **Instagram: two reels a day at most, hours apart**, from 30 December 2026 (the founder, 2026-12-27: "make it 2 reels a day", "you can continue
  posting through my browser"). On 27 December nine reels went up in four hours, and Instagram locked the new account until the founder passed a human
  check. That ends "bank first" for Instagram; YouTube still fills up within its daily limit. Stop at any warning or check, on any channel, and
  leave it to the founder.
- **Keep 5 to 6 finished videos ready, not more** (the founder, 2026-12-27: "always keep 5-6 videos in your bank which can be uploaded when schedule
  comes"; not more, so that videos are recent when they go up): each checked, with sound, cover and caption. The 37 made before this rule go up
  first; once about 6 are left, make one new video for each one posted.
- Reels stay in English: "for ways of wise no need to create Hindi version" (the founder, 2026-12-27).
- **Google Drive**: finished reels and marketing videos also go in the founder's private Drive folder "The Ways of the Wise", in "Live" or "Not live yet"
  (the founder, 2026-12-27: "use different folders for live vs not live", "once live, keep move to correct folder"). Moving a video to "Live", with where
  it is posted in its description, is the last step of every posting. Don't share the folder.
- "Instagram reels" ends with `production/tools/insta_pack.py` (copy under 10 MB, the most Chrome's upload takes, with cover and caption). AI label on.
- **Never mute the preview while uploading**: Instagram then publishes the reel without sound. Pause it instead, and check that each new post has sound.
- **No WonderApps free-tools videos on our channels** (the founder, 2026-12-27: "Don't post the tools related reels on the Ways of the Wise channels").
  Only episodes and our own series videos go up.
- **Episode reels also go on YouTube, as Shorts** (the founder, 2026-12-27, chose "Yes, as Shorts"): the same upright cuts as on Instagram, at most 2:59
  because a Short can't be longer than 3:00. Full episodes and wide versions of them stay off YouTube. Each description links to waysofwise.com. If
  YouTube shows a copyright claim, stop: a Short over one minute with a claim can be blocked.
- **YouTube audience**: episode Shorts are "made for kids" (the founder, 2026-12-27, chose "Yes, made for kids"), because they are stories for children.
  Series and parent videos speak to parents, so they are "not made for kids".
- YouTube is https://www.youtube.com/@waysofwise, Instagram is https://www.instagram.com/thewaysofwise/. A new account goes on the site at once and
  WonderApps is told ([site.md](site.md#our-social-accounts-the-founder-2026-12-27)). **Keep both accounts completely separate from WonderWorks**: no link, no mention. No individual's name.

## Finished files go to Google Drive at once (the founder, 2026-12-28)
"Always save these in Google Drive as well as soon as the artifacts are generated." This holds for every session and every finished file:
plans, guides, pictures, logos, listing texts and videos.
- Save it in the private folder "The Ways of the Wise" as soon as it is made. Logos go in "3 Brand"; videos stay in their own folders
  ("Live" and "Not live yet", see above). The folder's link is in project memory, not here, because this repository is public.
- Search the folder first and replace the older file, so that there is only one copy.
- Never put passwords, keys, test logins or any data about children or families there. Don't share the folder or any file in it.
- Drive is a second copy. The file still goes where it belongs (R2, the project files, the repository), and videos never go in git.

## Talking to the founder
- Plain, short, full sentences; lead with the result or the question. Times in India time when you know it.
- Updates: when the founder asks for hourly updates, give them every hour until the work is done (he has asked for this
  several times); confirm when all threads are completed.
- Close (resolve) threads that are finished without asking (2026-12-14).
- On hold until the founder says: DPDP work (grievance officer, consent flow, DPDP wording) (2026-12-14).
- The founder will never be asked to repeat a rule that is in these docs.
