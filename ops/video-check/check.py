"""Read-only: which videos on git branches are byte for byte in R2 (git blob sha1 of every R2 object with a matching size)."""
import concurrent.futures as cf, hashlib, json, os, boto3
from botocore.config import Config
c = boto3.client('s3', endpoint_url=f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com", region_name='auto', config=Config(max_pool_connections=32))
B = 'waysofwise-media-apac'
objs = [o for p in c.get_paginator('list_objects_v2').paginate(Bucket=B) for o in p.get('Contents', [])]
u = json.load(open('ops/video-check/git-videos.json')); sizes = {v[0] for v in u.values()}
def sha(o):
    h = hashlib.sha1(b'blob %d\0' % o['Size'])
    for part in c.get_object(Bucket=B, Key=o['Key'])['Body'].iter_chunks(1 << 20): h.update(part)
    return h.hexdigest(), o['Key']
cand = [o for o in objs if o['Size'] in sizes and not o['Key'].startswith('hls/')]
print(len(objs), 'objects,', len(cand), 'to hash', sum(o['Size'] for o in cand) / 1e9, 'GB', flush=True)
hit = {}
with cf.ThreadPoolExecutor(16) as ex:
    for s, k in ex.map(sha, cand):
        if s in u: hit.setdefault(s, []).append(k)
json.dump({'hit': hit, 'r2': {o['Key']: [o['Size'], o['LastModified'].isoformat()] for o in objs if not o['Key'].startswith('hls/')},
           'bytes': sum(o['Size'] for o in objs)}, open('ops/video-check/result.json', 'w'), indent=0)
print(len(hit), 'of', len(u), 'git videos are in R2 byte for byte')
