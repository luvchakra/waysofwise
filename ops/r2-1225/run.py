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
def stamp():
    """Add the live video's etag to each times file, only when that video is older than the times."""
    live = {k: o for k, o in listing('').items() if not k.startswith(('hls/', 'archive/'))}; T = [k for k in live if k.startswith('times/')]
    def one(k):
        v = live[k[6:-5] + '.mp4']; assert v['LastModified'] < live[k]['LastModified'], k
        j = json.loads(C.aws('s3', 'cp', f's3://{B}/{k}', '-').stdout)
        if j.get('of'): return len(j['low'])
        j['of'] = v['ETag'].strip('"'); f = '/tmp/' + k.replace('/', '_'); json.dump(j, open(f, 'w'), separators=(',', ':'))
        C.aws('s3', 'cp', f, f's3://{B}/{k}', '--content-type', 'application/json'); return len(j['low'])
    with ThreadPoolExecutor(8) as ex: n = list(ex.map(one, T))
    print('times files', len(T), 'spans min/avg/max', min(n), sum(n) / len(n), max(n))
def cut(go=0):
    """Delete only what was approved, only when what replaces it is there. go=0 just reports."""
    A = listing(''); size = lambda ks: f'{len(ks)} files {sum(A[k]["Size"] for k in ks) / 1e9:.2f} GB'
    bases = {k[4:-12] for k in A if k.startswith('hls/') and k.endswith('/master.m3u8')}
    def ok(b): t = C.aws('s3', 'cp', f's3://{B}/hls/{b}/master.m3u8', '-').stdout; return b if '\n1/index' not in t and '\n0/index' in t and '\n2/index' in t and f'hls/{b}/2/index.m3u8' in A else None
    with ThreadPoolExecutor(12) as ex: good = {b for b in ex.map(ok, bases) if b}
    print('masters without 540p', len(good), 'of', len(bases))
    mid = [k for k in A if (m := re.match(r'hls/(.+)/1/[^/]+$', k)) and m[1] in good]
    clean = [k for k in A if k.startswith('clean/') and f'times/{k[6:-4]}.json' in A and k[6:] in A]
    clean += [k for k in A if k.startswith(('orig/clean/', 'rerender/clean/')) and 'mon11' not in k]
    text = [k for k in A if (k.startswith('text/') and k[5:] in A) or (k.startswith('reel/text/') and 'reel/' + k[10:] in A)]
    for n, ks in (('540p', mid), ('clean', clean), ('text', text)): print(n, size(ks))
    left = [k for k in A if k.startswith(('clean/', 'text/', 'reel/text/', 'orig/clean/', 'rerender/clean/')) and k not in set(clean + text)]; print('kept back', left)
    if go: delete(mid + clean + text)
    A = listing(''); print('bucket now', size(list(A)))

def left(go=0):
    """rerender/ files that are byte for byte the live file: delete (Kunal's card, 2026-12-25)."""
    import hashlib
    sys.path.insert(0, os.path.join(H, '..', '..', 'production', 'tools')); from tidy_rerender import render_of
    A = {k: o for k, o in listing('').items() if not k.startswith(('hls/', 'archive/', 'orig/', 'times/'))}
    pairs = [(render_of(k), k) for k in A if not k.startswith(('rerender/', 'phone/')) and render_of(k) in A]
    def md5(k):
        p = subprocess.Popen(['aws', '--endpoint-url', f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com", '--region', 'auto', 's3', 'cp', f's3://{B}/{k}', '-'], stdout=subprocess.PIPE)
        h = hashlib.md5(); [h.update(b) for b in iter(lambda: p.stdout.read(1 << 20), b'')]; assert p.wait() == 0, k; return h.hexdigest()
    same = lambda t: t if A[t[0]]['Size'] == A[t[1]]['Size'] and md5(t[0]) == md5(t[1]) else None
    with ThreadPoolExecutor(12) as ex: ok = [t for t in ex.map(same, pairs) if t]
    ks = [a for a, _ in ok]; print('text same bytes as live', len(ks), round(sum(A[k]['Size'] for k in ks) / 1e9, 2), 'GB; kept back', [k for k in A if k.startswith('rerender/') and k not in ks])
    if go: delete(ks)
    A2 = listing(''); print('bucket now', len(A2), round(sum(o['Size'] for o in A2.values()) / 1e9, 2), 'GB')
if __name__ == '__main__': globals()[sys.argv[1]](*map(int, sys.argv[2:]))
