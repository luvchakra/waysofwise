"""Remember where an episode's captions sit, so its caption-free copy doesn't have to be stored (the founder, 2026-12-25).

The "Full text" download (admin page, fulltext.js) draws a block of words at the bottom of the picture and fades it out
while a caption is in the same place. To know when, the captioned video is compared once with the caption-free render,
and only the times are kept: R2 times/<key>.json, a few hundred bytes instead of a 50 MB video:
    {"low": [[t0, t1, y], ...], "of": "<etag of the video compared>"}    from t0 to t1 seconds a caption reaches down to y (0 = top of the picture, 1 = bottom)

  python3 production/tools/caption_times.py publish <key> [...]     used by the "... publish" workflows after the new
        video is live: compares it with rerender/clean/<key>, writes times/<key>.json and deletes rerender/clean/<key>.
        Without a caption-free render, times made for another video are removed (they no longer fit) and the block stays on.
  python3 production/tools/caption_times.py same <key> [...]     run BEFORE the swap: notes which rerender/<key> has exactly the live
        video's picture (only the sound is new), so "publish" keeps its times instead of removing them
  python3 production/tools/caption_times.py files captioned.mp4 clean.mp4      prints the JSON

Whisker needs none: its captions always sit at the top. Needs ffmpeg, numpy, the aws CLI and the R2 env variables."""
import json, os, subprocess, sys, tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r2_aws import aws

SW, SH, FPS = 135, 240, 5
FROM = 0.45      # only captions reaching the lower part matter
PIXELS = 40      # this many changed pixels (of 135 x 240) are a caption, fewer are compression noise


def frames(path):
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-vf', f'fps={FPS},scale={SW}:{SH}:flags=area,format=gray', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(SW * SH)
        if len(b) < SW * SH: break
        yield np.frombuffer(b, np.uint8).reshape(SH, SW).astype(np.int16)
    if p.wait(): raise RuntimeError(f'ffmpeg could not read {path}')


def low(captioned, clean):
    ya = int(FROM * SH); spans = []; n = 0
    for i, (a, b) in enumerate(zip(frames(captioned), frames(clean))):
        n += 1
        rows = (np.abs(a[ya:] - b[ya:]) > 40).sum(axis=1)
        below = rows[::-1].cumsum()                 # changed pixels from the bottom row up
        if below[-1] < PIXELS: continue
        y = (SH - int(np.argmax(below >= PIXELS))) / SH; t = i / FPS
        if spans and t - spans[-1][1] <= 1.2 and abs(spans[-1][2] - y) < 0.03: spans[-1][1] = t; spans[-1][2] = max(spans[-1][2], y)
        else: spans.append([t, t, y])
    if n < FPS * 5: raise RuntimeError('too few frames compared')
    return {'low': [[round(max(0, a - 0.35), 2), round(b + 0.55, 2), round(y, 3)] for a, b, y in spans]}


def etag(key):
    """The file's etag, '' when it isn't there."""
    r = aws('s3api', 'head-object', '--bucket', os.environ['R2_BUCKET'], '--key', key, '--query', 'ETag', '--output', 'text', check=False)
    if r.returncode and '404' not in r.stderr: raise RuntimeError(r.stderr)
    return r.stdout.strip().strip('"')


def store(key, clean_key):
    """times/<key>.json from the live video and its caption-free copy."""
    B = os.environ['R2_BUCKET']
    with tempfile.TemporaryDirectory() as d:
        aws('s3', 'cp', f's3://{B}/{key}', f'{d}/a.mp4'); aws('s3', 'cp', f's3://{B}/{clean_key}', f'{d}/b.mp4')
        r = {**low(f'{d}/a.mp4', f'{d}/b.mp4'), 'of': etag(key)}
        json.dump(r, open(f'{d}/t.json', 'w'), separators=(',', ':'))
        aws('s3', 'cp', f'{d}/t.json', f's3://{B}/times/{key[:-4]}.json', '--content-type', 'application/json')
    return r


SAME = os.path.join(tempfile.gettempdir(), 'same_picture.json')


def picture(key):
    """A checksum of the video frames as stored, without the sound."""
    with tempfile.TemporaryDirectory() as d:
        aws('s3', 'cp', f's3://{os.environ["R2_BUCKET"]}/{key}', f'{d}/v.mp4')
        return subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{d}/v.mp4', '-map', '0:v', '-c', 'copy', '-f', 'streamhash', '-hash', 'md5', '-'],
                              check=True, capture_output=True, text=True).stdout


def same(keys):
    B = os.environ['R2_BUCKET']; out = []
    for key in keys:
        old = aws('s3', 'cp', f's3://{B}/times/{key[:-4]}.json', '-', check=False)
        if old.returncode or json.loads(old.stdout).get('of') != etag(key) or etag(f'rerender/clean/{key}'): continue
        if picture(key) == picture(f'rerender/{key}'): out.append(key)
    json.dump(out, open(SAME, 'w'))
    print(f'{len(out)} of {len(keys)} have the live picture with new sound: their caption times stay')


def publish(key):
    B = os.environ['R2_BUCKET']; clean = f'rerender/clean/{key}'
    if os.path.exists(SAME) and key in json.load(open(SAME)):
        with tempfile.TemporaryDirectory() as d:
            aws('s3', 'cp', f's3://{B}/times/{key[:-4]}.json', f'{d}/t.json')
            r = {**json.load(open(f'{d}/t.json')), 'of': etag(key)}
            json.dump(r, open(f'{d}/t.json', 'w'), separators=(',', ':'))
            aws('s3', 'cp', f'{d}/t.json', f's3://{B}/times/{key[:-4]}.json', '--content-type', 'application/json')
        print(f'{key}: only the sound changed, caption times kept')
        return
    if etag(clean):
        r = store(key, clean); aws('s3api', 'delete-object', '--bucket', B, '--key', clean)
        print(f'{key}: {len(r["low"])} caption times kept, caption-free render removed')
        return
    old = aws('s3', 'cp', f's3://{B}/times/{key[:-4]}.json', '-', check=False)
    if old.returncode == 0 and json.loads(old.stdout).get('of') == etag(key): print(f'{key}: same video as before, its caption times still fit')
    else:
        aws('s3api', 'delete-object', '--bucket', B, '--key', f'times/{key[:-4]}.json')
        print(f'::warning::{key}: no caption-free render, so the Full text block will not step aside for low captions')


if __name__ == '__main__':
    if len(sys.argv) == 4 and sys.argv[1] == 'files': print(json.dumps(low(*sys.argv[2:])))
    elif len(sys.argv) > 2 and sys.argv[1] == 'same': same(sys.argv[2:])
    elif len(sys.argv) > 2 and sys.argv[1] == 'publish': [publish(k) for k in sys.argv[2:]]
    else: sys.exit(__doc__)
