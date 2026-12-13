"""Gallery ingest helper.
  python3 ingest.py pending          -> list inbox episodes not yet in state.json
  python3 ingest.py add epNN /_blob/ID -> add the inbox row with that asset url to state.json, copy poster to site/
  python3 ingest.py build            -> write site/episodes.json from state.json
"""
import json, sys, os, shutil
G = '/mnt/project-files/whisker-reels/gallery'
IN = '/mnt/project-files/whisker-reels/gallery-inbox'
SITE = '/home/claude/reels/site'
st = json.load(open(f'{G}/state.json'))
have = {r['id'] for r in st}
cmd = sys.argv[1]
if cmd == 'pending':
    for f in sorted(os.listdir(IN)):
        if f.endswith('.json') and f[:-5] not in have:
            print(f[:-5], json.load(open(f'{IN}/{f}'))['master'])
elif cmd == 'add':
    eid, url = sys.argv[2], sys.argv[3]
    r = json.load(open(f'{IN}/{eid}.json'))
    row = {k: r[k] for k in ('id', 'n', 'title', 'len', 'blurb', 'nugget', 'source')}
    row['src'], row['poster'] = url, f'{eid}.jpg'
    shutil.copy(f'{IN}/{eid}.jpg', f'{SITE}/{eid}.jpg')
    st = [x for x in st if x['id'] != eid] + [row]
    json.dump(sorted(st, key=lambda x: x['n']), open(f'{G}/state.json', 'w'), indent=1)
    print('added', eid)
elif cmd == 'build':
    json.dump(sorted(st, key=lambda x: x['n']), open(f'{SITE}/episodes.json', 'w'), ensure_ascii=False)
    print(len(st), 'episodes')
