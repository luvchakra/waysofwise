#!/usr/bin/env node
/* Episode dates guard: every published episode (one with "video") in a series list must carry "added", the UTC time it
   reached the site, as "YYYY-MM-DDTHH:MM:SSZ". The site shows a Netflix-style "New episode" badge for 7 days after it
   (config.js WOTW.isNew); an episode behind a feature flag counts from when the flag goes on instead.
   A time still to come keeps the episode hidden until then: that is how a story is given its Sunday (the founder, 2026-12-28,
   "every Sunday morning 10 am"), so it must be a Sunday at 10:00 India time, 04:30 UTC. Its video must be in R2 before the merge.
   Its poster also needs a .jpg beside the .webp: link previews (/e/<id>, api/e.js) and the lock screen show the .jpg.
   When you add an episode, set "added" to the time you publish it, e.g. `date -u +%Y-%m-%dT%H:%M:%SZ`.
   Usage: node production/tools/added_guard.js   (no dependencies). Run by the Caption guard workflow. */
const fs = require('fs'), path = require('path');
const ROOT = path.join(__dirname, '..', '..');
const OK = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$/;
let bad = 0, noPic = 0;
for (const f of ['episodes.json', 'vedas.json', 'science.json', 'eng.json', 'sci.json', 'num.json', 'comp.json', 'mon.json']) {
  const p = path.join(ROOT, f); if (!fs.existsSync(p)) continue;
  for (const e of JSON.parse(fs.readFileSync(p, 'utf8'))) {
    if (!e || !e.video) continue;
    const jpg = String(e.poster || '').replace(/\.webp$/, '.jpg');
    if (!jpg.endsWith('.jpg') || !fs.existsSync(path.join(ROOT, jpg))) {
      noPic++; console.log(`::error file=${f}::${e.id}: no share picture, needs ${jpg || 'a "poster"'} (the poster as a 540x960 .jpg beside the .webp)`);
    }
    if (!OK.test(e.added || '') || isNaN(Date.parse(e.added))) {
      bad++; console.log(`::error file=${f}::${e.id}: needs "added": "YYYY-MM-DDTHH:MM:SSZ" (UTC time it goes live), found ${JSON.stringify(e.added)}`);
    } else if (Date.parse(e.added) > Date.now() + 36e5 && !(new Date(e.added).getUTCDay() === 0 && e.added.endsWith('T04:30:00Z'))) {
      bad++; console.log(`::error file=${f}::${e.id}: "added" ${e.added} is still to come, and stories come out on Sundays at 10:00 India time (T04:30:00Z)`);
    }
  }
}
console.log(bad ? `${bad} episode(s) without a good "added" time` : 'Every published episode has its "added" time');
console.log(noPic ? `${noPic} episode(s) without a share picture` : 'Every published episode has its share picture');
process.exit(bad || noPic ? 1 : 0);
