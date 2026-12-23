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
    if not re.fullmatch(r"[a-z0-9-]+/[a-z0-9-]+\.(mp4|vtt|tar\.gz|json|pdf|sql|csv|zip)", k):
        sys.exit(f"::error::Unexpected name {k}")
    data = box.decrypt(f.read_bytes())
    # Study files are small and may change without changing size, so they always go up.
    if size(k) == len(data) and not re.search(r"\.(json|pdf|sql|csv|zip)$", k):
        same += 1
        continue
    s3.put_object(Bucket=BUCKET, Key=k, Body=data, ContentType={"mp4": "video/mp4", "vtt": "text/vtt; charset=utf-8", "json": "application/json", "pdf": "application/pdf", "sql": "text/plain; charset=utf-8", "csv": "text/csv; charset=utf-8", "zip": "application/zip"}.get(k.rsplit(".", 1)[1], "application/gzip"))
    if size(k) != len(data):
        sys.exit(f"::error::{k} has the wrong size after upload")
    up += 1
# A course sent whole replaces the one before it: a lesson file no longer in it (a renamed lesson) goes.
kept = {}
for f in pathlib.Path("sealed").rglob("*.mp4.box") if os.path.isdir("sealed") else []:
    kept.setdefault(f.parent.name, set()).add(f.name[:-8])
gone = []
for course, names in kept.items():
    if len(names) < 8:
        continue
    for o in s3.list_objects_v2(Bucket=BUCKET, Prefix=course + "/").get("Contents", []):
        if o["Key"].rsplit(".", 1)[1] in ("mp4", "vtt") and o["Key"].split("/")[1].rsplit(".", 1)[0] not in names:
            s3.delete_object(Bucket=BUCKET, Key=o["Key"])
            gone.append(o["Key"])
if gone:
    print("::notice title=removed::" + ", ".join(gone))
n = sum(p["KeyCount"] for p in s3.get_paginator("list_objects_v2").paginate(Bucket=BUCKET))
c = {}
for p in s3.get_paginator("list_objects_v2").paginate(Bucket=BUCKET):
    for o in p.get("Contents", []):
        c[o["Key"].split("/")[0]] = c.get(o["Key"].split("/")[0], 0) + 1
print("::notice title=courses::" + ", ".join(f"{a} {b}" for a, b in sorted(c.items())))
print(f"::notice title=result::uploaded {up}, already there {same}, files in bucket {n}")
