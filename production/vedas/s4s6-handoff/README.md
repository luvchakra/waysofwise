# Next 20 episodes: S4 Eps 3-7, S5 Eps 1-9, S6 Eps 1-6 (handoff, 2026-12-12)

The founder: "create next 20 episodes in parallel threads, upload to website once done". One thread per episode. His request is
the approval to write, render and publish these (no extra review gate before publishing), but every video must pass the
audio check first.

## Read first
1. Memory: baba-and-baby-series.md (series bible), voices.md, animation-framework.md, vedas-gallery.md, season3-4-production.md.
2. Framework README: /mnt/project-files/baba-and-baby/animation-framework/README.md, especially "Voices", "Added for
   Season 3 and Season 4", "Rendering in parallel threads" and "Added for Seasons 4 (Eps 3-7), 5 and 6" (audio fix,
   audio check, per-episode extensions).
3. S5/S6 threads: season5-6-outlines.md in this folder (your episode's outline + rules for writing the story).
4. wiring-kit.json in this folder: your episode's ready-made entries (season vedas.json, hub vedas.json, admin row).

## Pages
| Season | Page | Slug |
| --- | --- | --- |
| 4 | https://claude.ai/artifact/9cxKNV34oNd3MMbknJEpFc | 45ce3b3b-809c-4650-b6c0-8f60afbbf1e3 |
| 5 | https://claude.ai/artifact/KVTix3tqTeFXtNBWX5VrVA | 95bdca4c-cf35-4eab-bd0b-f0851e81dce5 |
| 6 | https://claude.ai/artifact/FvnBPoasSnsCn4V1mpetRt | 78e23426-c242-4f97-8275-2ab2311f1007 |
| Hub | https://claude.ai/artifact/7pXq1MiUiW5LX5GK6ioovQ | 3739c992-6a62-4df7-96a4-820625f11971 |
| Admin | (Instagram tab) | d3f39873-a758-4446-94b1-bcf4d5f2fa54 |
Season pages 1-6 all list each other in seasons.json (S5/S6 count 0 to start).
Other season page slugs (for the seasons.json count bump): S1 d662632d-3306-4ebe-aa2f-41134df5d26e, S2 6c69f640-e170-4135-94c9-23cffeef9ace, S3 eb2c9038-473b-460e-b33f-5a8c44aee9c7.

## Steps for an episode thread
A. Story (S5/S6 only; S4 Eps 3-7 already have stories in /mnt/project-files/stories/).
   - Write it from your outline in season5-6-outlines.md. Verify every quoted verse at the source; never invent one.
   - Save /mnt/project-files/stories/<id>-<slug>.md (path in wiring-kit.json).
   - Send the full story (text, Veda Drop, Nugget, Explore with Baby) to the "Write Baba and Baby stories" thread
     (cmsg_01LrhpKPRqtEjtZBXGVmwB7JQnkS3Bsy973J3Sfa6HRZS5) with message_thread, asking it to post it there in full and add
     the index row in the Story Index doc. Don't post the full story in your own thread.
B. Script: write episodes/build/<id>.py with the DSL (copy a recent one, e.g. s4e02.py) -> episodes/<id>.json. 550-650
   spoken words, every line mood-tagged by hand (Ep 1 is the model; run bbanim/tagmoods.py only as a starting point),
   Veda Drop cards (one half-verse per card, Devanagari + IAST + meaning), a "Sources" text card, then a "Next" card.
   Test any new Sanskrit/Indian word for pronunciation (voices.md; /ipa/ overrides for schwa-dropping names). Keep chants
   on Kokoro speakers (Baba, Baby, narrator, priest).
C. New scenes/props/cast go ONLY in bbanim/ext/<id>.py with <id>_ prefixed names. Never edit the shared bbanim/*.py
   files; if you think the shared code has a bug, tell the lead thread ("Create the next 20 episodes").
D. Render on local disk: cp -r the framework, `bash setup.sh`, `python3 -m bbanim.compose episodes/<id>.json out/<id>.mp4`.
   Copy your ext file and JSON into the local copy if you wrote them on the share after copying.
E. CHECK before publishing:
   - compose must print `AUDIO OK`. If it prints AUDIO FAIL, fix and re-render; never publish a failing video.
   - Spot-check frames (captions readable, nothing outside the safe zone, nobody on screen before their entrance).
   - Make the page copy (CRF 28 recipe in the README) and run `python3 -m bbanim.audiocheck` on it too.
F. Save the master to the wiring-kit filename (never overwrite an existing file; add -v2 if one exists).
G. Publish (re-read the live version right before each publish; patch mode; 409 = re-read and retry):
   1. Season page: vedas/<id>.mp4 + vedas/<id>.jpg (540x960 poster) alone first, then vedas.json with your entry
      appended (sorted by n). Fill "len", "blurb" (and "nugget" for S5/S6).
   2. seasons.json on ALL six season pages: bump your season's count by 1 (edit_version with path "seasons.json",
      replacing just your season's "count" line, is the safest).
   3. Hub: append the hub entry to vedas.json. The s5e01 and s6e01 threads also upload vedas/s5e01.jpg / vedas/s6e01.jpg
      to the hub (one poster per season). Hub and admin entries go in only once the video is live.
   4. Admin: append the ig-episodes.json row (caption = hook line + exactly 5 hashtags, first #BabaAndBaby) and
      posters/<id>.jpg. Keep the admin page's declaration; re-read before publishing.
H. Save a one-line note to memory season5-6-production.md (create it if missing): id, length, live time, any lesson.
I. Tell the founder in your thread with the page link (#<id>). Keep any older files as archive; never delete without the founder.
