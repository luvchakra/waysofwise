"""Make the "Full text" copy of every episode and upload it to R2 text/<key> (run by .github/workflows/fulltext.yml).

  python3 production/tools/fulltext_batch.py [--shard I --shards N] [--only ep01,wos03] [--force] [--plan]
--plan makes nothing: it prints the shards that have an episode to make, as JSON on the last line ("[]" = all up to date).

Reads <key> (and clean/<key> for Vedas/Science) from R2, renders with fulltext.py, uploads text/<key>.
Skips episodes whose text/<key> is newer than both <key> and clean/<key> (so a replaced captioned or clean
video is re-made on the next run), unless --force. Needs the aws CLI and env R2_ACCOUNT_ID,
AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, R2_BUCKET."""
import os, sys, json, subprocess, argparse, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fulltext as F

p = argparse.ArgumentParser(); p.add_argument('--shard', type=int, default=0); p.add_argument('--shards', type=int, default=1)
p.add_argument('--only', default=''); p.add_argument('--force', action='store_true')
p.add_argument('--plan', action='store_true'); a = p.parse_args()
EP = f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com"; B = os.environ['R2_BUCKET']
def aws(*args, check=True): return subprocess.run(['aws', '--endpoint-url', EP, '--region', 'auto', *args], check=check, capture_output=True, text=True)

ids = []
for f in ('episodes.json', 'vedas.json', 'science.json', 'eng.json', 'sci.json', 'comp.json', 'num.json', 'mon.json'):
    ids += [e['id'] for e in json.load(open(os.path.join(F.ROOT, f))) if e.get('video')]
if a.only: ids = [i for i in ids if i in a.only.split(',')]
if not a.plan: ids = [i for n, i in enumerate(ids) if n % a.shards == a.shard]
def listing(prefix, delim=False):
    out, tok = {}, None
    while True:
        args = ['s3api', 'list-objects-v2', '--bucket', B, '--prefix', prefix, '--output', 'json'] + (['--delimiter', '/'] if delim else []) + (['--continuation-token', tok] if tok else [])
        j = json.loads(aws(*args).stdout or '{}')
        for o in j.get('Contents', []): out[o['Key']] = o['LastModified']
        tok = j.get('NextContinuationToken')
        if not tok: return out
mod = {**listing('', True), **listing('vedas/'), **listing('science/'), **listing('eng/'), **listing('sci/'), **listing('comp/'), **listing('num/'), **listing('mon/'), **listing('clean/'), **listing('text/')}
def fresh(key):
    t = mod.get(f'text/{key}')
    return bool(t) and t > mod.get(key, '') and t > mod.get(f'clean/{key}', '')
if a.plan:
    keys = [(n % a.shards, i, F.episode(i)['key']) for n, i in enumerate(ids)]
    todo = [(n, i) for n, i, key in keys if key in mod and (a.force or not fresh(key))]
    print('to make:', ', '.join(i for _, i in todo) or 'nothing')
    print(json.dumps(sorted({n for n, _ in todo}))); sys.exit(0)
done, failed = [], []
for i in ids:
    e = F.episode(i); key = e['key']
    if key not in mod: print('skip', i, '(no captioned video in R2)', flush=True); continue
    if fresh(key) and not a.force: print('skip', i, flush=True); continue
    try:
        with tempfile.TemporaryDirectory() as d:
            cap, out = os.path.join(d, 'cap.mp4'), os.path.join(d, 'out.mp4'); clean = None
            aws('s3', 'cp', f's3://{B}/{key}', cap)
            if e['series'] != 'whisker':
                c = os.path.join(d, 'clean.mp4')
                if aws('s3', 'cp', f's3://{B}/clean/{key}', c, check=False).returncode == 0: clean = c
                else: print('warn: no clean copy for', i, '(block will not dodge low captions)', flush=True)
            r = F.render(e, cap, out, clean)
            aws('s3', 'cp', out, f's3://{B}/text/{key}', '--content-type', 'video/mp4')
            print('done', i, json.dumps(r), flush=True); done.append(i)
    except Exception as x:
        print('FAILED', i, x, getattr(x, 'stderr', ''), flush=True); failed.append(i)
print(f'made {len(done)}, failed {len(failed)}: {failed}')
sys.exit(1 if failed else 0)
