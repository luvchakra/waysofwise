#!/usr/bin/env python3
"""Writes production/instagram/plan.json: what goes on Instagram, in posting order (the founder, 2026-12-27: from every season
of every series the first episode and two random ones, nothing more).

  python3 production/tools/insta_plan.py <media-audit.json>     from the last Media audit (it knows which Reel copies exist)

One season a day, its three episodes in order: Instagram's profile shows three posts to a row, so each row is one season.
Seasons whose three videos are all within 2:59 come first. The random picks never change for a season already in the plan;
a new season is added at the end of its group. "whole": false = longer than 2:59 with no Reel copy, so insta_reel.js
makes its opening part with a "watch the whole story" card."""
import json, os, random, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); OUT = os.path.join(ROOT, 'production', 'instagram', 'plan.json')
SERIES = [('whisker', 'episodes', ''), ('science', 'science', 'science/'), ('sci', 'sci', 'sci/'), ('num', 'num', 'num/'), ('eng', 'eng', 'eng/'),
          ('mon', 'mon', 'mon/'), ('vedas', 'vedas', 'vedas/'), ('comp', 'comp', 'comp/')]
audit = {(r['file'], r['id']): r for r in json.load(open(sys.argv[1]))}
old = {}
if os.path.exists(OUT):
    for p in json.load(open(OUT)): old.setdefault((p['series'], p['season']), []).append(p['id'])
seasons = []
for i, (s, f, pre) in enumerate(SERIES):
    eps = json.load(open(os.path.join(ROOT, f + '.json')))
    for n in sorted({e['season'] for e in eps}):
        l = [e for e in eps if e['season'] == n]
        ids = old.get((s, n)) or [l[0]['id']] + [e['id'] for e in random.Random(f'instagram {s} {n}').sample(l[1:], 2)]
        rows = []
        for k, e in enumerate(l):
            if e['id'] not in ids: continue
            a = audit[(f + '.json', e['id'])]; reel = bool(a.get('reel_s'))
            rows.append({'series': s, 'season': n, 'episode': k + 1, 'id': e['id'], 'title': e['title'], 'r2': ('reel/' if reel else '') + f"{pre}{e['id']}.mp4",
                         'times': '' if reel or s == 'whisker' else f"times/{pre}{e['id']}.json", 'whole': reel or a['mp4_s'] <= 179.5})
        seasons.append((not all(r['whole'] for r in rows), n, i, rows))
plan = [{'day': d + 1, **r} for d, (*_, rows) in enumerate(sorted(seasons, key=lambda x: x[:3])) for r in rows]
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w').write('[\n' + ',\n'.join(json.dumps(p, ensure_ascii=False) for p in plan) + '\n]\n')
print(len(seasons), 'seasons,', len(plan), 'videos,', sum(p['whole'] for p in plan), 'whole,', sum(not p['whole'] for p in plan), 'opening parts')
