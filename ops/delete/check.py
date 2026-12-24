# Every saved file must still be in R2 at its size, or nothing is deleted.
import json, os, sys, boto3
s3 = boto3.client('s3', endpoint_url=f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com", region_name='auto')
size = {}
for page in s3.get_paginator('list_objects_v2').paginate(Bucket='waysofwise-media-apac'):
    for o in page.get('Contents', []): size[o['Key']] = o['Size']
bad = []
for keys, want in json.load(open('ops/delete/plan.json'))['need']:
    keys = [keys] if isinstance(keys, str) else keys
    if not any(size.get(k) == want for k in keys): bad.append((keys, want))
print('objects', len(size), 'not safe', len(bad), bad[:20])
sys.exit(1 if bad else 0)
