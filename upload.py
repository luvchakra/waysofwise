"""Decrypts sealed/<course>/<file>.box and puts each in the Skill Up media bucket. With no files it only checks access."""
import base64, hashlib, os, pathlib, re, sys
import boto3
from botocore.exceptions import ClientError
from nacl.public import PrivateKey, SealedBox

BUCKET = "skillup-courses-media-apac"
secret = os.environ["AWS_SECRET_ACCESS_KEY"]
if not secret or not os.environ["R2_ACCOUNT_ID"]:
    sys.exit("::error::The R2 secrets are not set")
key = PrivateKey(hashlib.sha256(b"skillup-media-v1:" + secret.encode()).digest())
print("::notice title=public-key::" + base64.b64encode(bytes(key.public_key)).decode())
s3 = boto3.client("s3", endpoint_url=f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com", region_name="auto")
try:
    s3.list_objects_v2(Bucket=BUCKET, MaxKeys=1)
except ClientError as e:
    sys.exit(f"::error title=access::{e.response['Error']['Code']}: these keys can't open {BUCKET}")

def size(k):
    try:
        return s3.head_object(Bucket=BUCKET, Key=k)["ContentLength"]
    except ClientError:
        return -1

box, up, same = SealedBox(key), 0, 0
for f in sorted(pathlib.Path("sealed").rglob("*.box")) if os.path.isdir("sealed") else []:
    k = str(f.relative_to("sealed"))[:-4]
    if not re.fullmatch(r"[a-z0-9-]+/[a-z0-9-]+\.(mp4|vtt|tar\.gz)", k):
        sys.exit(f"::error::Unexpected name {k}")
    data = box.decrypt(f.read_bytes())
    if size(k) == len(data):
        same += 1
        continue
    s3.put_object(Bucket=BUCKET, Key=k, Body=data, ContentType={"mp4": "video/mp4", "vtt": "text/vtt; charset=utf-8"}.get(k[-3:], "application/gzip"))
    if size(k) != len(data):
        sys.exit(f"::error::{k} has the wrong size after upload")
    up += 1
# A renamed lesson's first copy, uploaded by mistake on 2026-12-23.
for k in ("iam-season-3/1-1-control-powerful-access.mp4", "iam-season-3/1-1-control-powerful-access.vtt"):
    s3.delete_object(Bucket=BUCKET, Key=k)
n = sum(p["KeyCount"] for p in s3.get_paginator("list_objects_v2").paginate(Bucket=BUCKET))
c = {}
for p in s3.get_paginator("list_objects_v2").paginate(Bucket=BUCKET):
    for o in p.get("Contents", []):
        c[o["Key"].split("/")[0]] = c.get(o["Key"].split("/")[0], 0) + 1
print("::notice title=courses::" + ", ".join(f"{a} {b}" for a, b in sorted(c.items())))
print(f"::notice title=result::uploaded {up}, already there {same}, files in bucket {n}")
