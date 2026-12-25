"""One-off storage cut, 2026-12-25 (approved by Kunal in the thread). python3 run.py <step> [shard shards]"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'production', 'tools'))
import caption_times as C
B = os.environ['R2_BUCKET'] = os.environ['B']
def listing(prefix):
    j = json.loads(C.aws('s3api', 'list-objects-v2', '--bucket', B, '--prefix', prefix, '--output', 'json').stdout or '{}')
    return {o['Key']: o for o in j.get('Contents') or []}
def delete(keys):
    keys = sorted(keys)
    def one(part):
        r = json.loads(C.aws('s3api', 'delete-objects', '--bucket', B, '--delete', json.dumps({'Objects': [{'Key': k} for k in part], 'Quiet': True})).stdout or '{}')
        return r.get('Errors') or []
    with ThreadPoolExecutor(8) as ex: errs = [e for x in ex.map(one, [keys[i:i + 500] for i in range(0, len(keys), 500)]) for e in x]
    print('deleted', len(keys) - len(errs), 'errors', errs[:5]); assert not errs
def archive():
    have = listing('archive/'); want = dict(l.rstrip('\n').split('\t') for l in open(f'{H}/archive-delete.tsv'))
    bad = [k for k, s in want.items() if k in have and have[k]['Size'] != int(s)]; assert not bad, bad
    delete([k for k in want if k in have]); print('left in archive', len(listing('archive/')))
def times(i, n):
    keys = sorted(k[6:] for k in listing('clean/')); done = listing('times/'); fail = []
    for k in keys[i::n]:
        if f'times/{k[:-4]}.json' in done: continue
        try: print(k, len(C.store(k, 'clean/' + k)['low']), flush=True)
        except Exception as x: print('FAILED', k, x, getattr(x, 'stderr', ''), flush=True); fail.append(k)
    sys.exit(1 if fail else 0)
def masters():
    ks = [k for k in listing('hls/') if k.endswith('/master.m3u8')]
    def one(k):
        t = C.aws('s3', 'cp', f's3://{B}/{k}', '-').stdout
        if '\n2/index.m3u8' not in t: return k, 'no big level, left alone'
        new = re.sub(r'#EXT-X-STREAM-INF:[^\n]*\n1/index\.m3u8\n*', '', t)
        if new == t: return k, 'done before'
        assert new.count('#EXT-X-STREAM-INF') == 2 and '\n0/index.m3u8' in new, (k, new)
        subprocess.run(['aws', '--endpoint-url', f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com", '--region', 'auto', 's3', 'cp', '-', f's3://{B}/{k}',
                        '--content-type', 'application/vnd.apple.mpegurl'], input=new, text=True, check=True, capture_output=True)
        assert C.aws('s3', 'cp', f's3://{B}/{k}', '-').stdout == new, k
        return k, 'rewritten'
    from collections import Counter
    with ThreadPoolExecutor(12) as ex: r = list(ex.map(one, ks))
    print(Counter(x for _, x in r), [k for k, x in r if x.startswith('no')]); print(C.aws('s3', 'cp', f's3://{B}/{ks[0]}', '-').stdout)
if __name__ == '__main__': globals()[sys.argv[1]](*map(int, sys.argv[2:]))
