"""Delete exactly the files in delete-approved.tsv (key, size, etag), which Kunal approved on 2026-12-22.
Stops before deleting anything if a file changed since the list was made or its live copy is missing or differs."""
import json, os, re, subprocess
B = 'waysofwise-media-apac'; D = os.path.dirname(os.path.abspath(__file__))
def aws(*a): return subprocess.run(['aws', '--endpoint-url', f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com", '--region', 'auto', 's3api', *a, '--bucket', B, '--output', 'json'], check=True, capture_output=True, text=True).stdout
now = {o['Key']: (str(o['Size']), o['ETag']) for o in json.loads(aws('list-objects-v2'))['Contents']}
todo, bad = [], []
for line in open(os.path.join(D, 'delete-approved.tsv')):
    key, size, etag = line.rstrip('\n').split('\t')
    assert re.match(r'(rerender/|redraw/|orig/(clean/)?(sci|num|comp)/)', key), key
    if key not in now: print('already gone', key); continue
    live = key.split('/', 1)[1]
    if now[key] != (size, etag): bad.append('changed: ' + key)
    elif live not in now: bad.append('no live copy: ' + key)
    elif key.startswith('rerender/') and now[live][0] != size: bad.append('differs from live: ' + key)
    todo.append(key)
if bad: raise SystemExit('Nothing deleted.\n' + '\n'.join(bad))
for k in todo: aws('delete-object', '--key', k); print('deleted', k, flush=True)
print(len(todo), 'deleted')
