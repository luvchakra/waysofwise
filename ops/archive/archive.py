"""Copies files that exist only on old GitHub branches to private R2 archive/github-2026-12/<git blob sha>. Overwrites nothing else."""
import base64, concurrent.futures as cf, hashlib, json, os, subprocess, sys, boto3
from botocore.exceptions import ClientError
n, of = int(sys.argv[1]), int(sys.argv[2])
c = boto3.client('s3', endpoint_url=f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com", region_name='auto')
B, P = 'waysofwise-media-apac', 'archive/github-2026-12/'
def one(row):
    sha, size, path = row
    try:
        if c.head_object(Bucket=B, Key=P + sha)['ContentLength'] == size: return size
    except ClientError as e:
        if e.response['ResponseMetadata']['HTTPStatusCode'] != 404: raise
    for t in range(4):
        d = subprocess.run(['git', 'cat-file', 'blob', sha], capture_output=True).stdout
        if hashlib.sha1(b'blob %d\0' % len(d) + d).hexdigest() == sha: break
    else: raise SystemExit(f'could not read {sha} {path}')
    # R2 refuses the upload if the bytes it got don't match this MD5
    c.put_object(Bucket=B, Key=P + sha, Body=d, ContentMD5=base64.b64encode(hashlib.md5(d).digest()).decode(), Metadata={'path': path.encode('ascii', 'replace').decode()[:900]})
    assert c.head_object(Bucket=B, Key=P + sha)['ContentLength'] == size
    return size
rows = json.load(open('ops/archive/todo.json'))[n::of]
with cf.ThreadPoolExecutor(4) as ex: done = list(ex.map(one, rows))
if n == 0: c.upload_file('ops/archive/index.json', B, P + 'index.json')
print(f'archived {len(done)} of {len(rows)} files, {sum(done)} bytes')
