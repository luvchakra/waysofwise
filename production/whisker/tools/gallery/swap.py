"""swap.py epNN /_blob/ID : point the episode at its new (source-card) encode; prints the old asset id."""
import json, sys, subprocess
G = '/mnt/project-files/whisker-reels/gallery'
eid, url = sys.argv[1:3]
st = json.load(open(f'{G}/state.json'))
d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'/home/claude/reels/g2/{eid}.mp4']))
for r in st:
    if r['id'] == eid:
        old = r['src']; r['src'] = url; r['len'] = f'{int(d // 60)}:{int(d % 60):02d}'; r['card'] = 1
json.dump(st, open(f'{G}/state.json', 'w'), indent=1)
print('OLD', old.split('/')[-1])
