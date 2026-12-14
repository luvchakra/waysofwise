# Season 3 + Season 4 (Eps 1-2): render handoff (2026-12-12)

Framework: /mnt/project-files/baba-and-baby/animation-framework/ (updated today; read the README sections
"Added for Season 3 and Season 4" and "Rendering in parallel threads"). Previous code: animation-framework/archive/pre-s3-2026-12-12/.

| id | Episode JSON | Season page (slug) | Master filename |
| --- | --- | --- | --- |
| s3e01 | episodes/s3e01.json | S3 eb2c9038-473b-460e-b33f-5a8c44aee9c7 | videos/s3e01-the-dog-detective.mp4 |
| s3e02 | episodes/s3e02.json | S3 | videos/s3e02-talking-to-rivers.mp4 |
| s3e03 | episodes/s3e03.json | S3 | videos/s3e03-the-battle-of-ten-kings.mp4 |
| s3e04 | episodes/s3e04.json | S3 | videos/s3e04-the-boy-tied-to-the-post.mp4 |
| s3e05 | episodes/s3e05.json | S3 | videos/s3e05-the-three-brothers.mp4 |
| s3e06 | episodes/s3e06.json | S3 | videos/s3e06-girls-who-wrote-the-veda.mp4 |
| s3e07 | episodes/s3e07.json | S3 | videos/s3e07-the-song-everyone-knows.mp4 |
| s3e08 | episodes/s3e08.json | S3 | videos/s3e08-the-healing-chant.mp4 |
| s4e01 | episodes/s4e01.json | S4 45ce3b3b-809c-4650-b6c0-8f60afbbf1e3 | videos/s4e01-same-lyrics-new-beat.mp4 |
| s4e02 | episodes/s4e02.json | S4 | videos/s4e02-where-music-was-born.mp4 |

Season 3 page: https://claude.ai/artifact/W3LZX2bkL8KXT6CGpEUEdc  ·  Season 4 page: https://claude.ai/artifact/9cxKNV34oNd3MMbknJEpFc
Both pages exist with vedas.json = [] and are listed (count 0) in seasons.json on all four season pages.

wiring-kit.json (this folder) has, per episode, the ready-made entries: season vedas.json entry, hub vedas.json entry,
admin ig-episodes.json row with a 5-hashtag caption. Fill in "len" after rendering.

Per-episode steps for a render thread:
1. Copy the framework to local disk, ./setup.sh, render: python3 -m bbanim.compose episodes/<id>.json out/<id>.mp4 (expect about 8 min of video, roughly 20-30 min of render time).
2. Spot-check frames. Copy the master to the filename above.
3. Make the page copy (CRF 28 recipe in the README) and a 540x960 poster. Publish mp4 + jpg alone to the season page (patch), then re-read and publish vedas.json with your entry appended (sorted by n).
4. Re-read and bump the season's "count" in seasons.json on every season page (S1, S2, S3, S4).
5. Hub (slug 3739c992-6a62-4df7-96a4-820625f11971): append the hub entry to vedas.json. The hub shows one poster per season: the s3e01 and s4e01 threads also upload vedas/s3e01.jpg / vedas/s4e01.jpg there.
6. Admin (slug d3f39873-a758-4446-94b1-bcf4d5f2fa54): append the ig-episodes.json row and posters/<id>.jpg.
Hub and admin entries are added only when the video exists, so nothing shows as released before it is.
