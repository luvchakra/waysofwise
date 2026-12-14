"""Redraw published Whisker episodes straight from R2 (run by .github/workflows/whisker-redraw.yml).

  python3 rerender/batch_r2.py [--shard I --shards N] [--only ep02,ep03] [--force] [--review]

For each episode: download R2 epNN.mp4, read its captions (measure.py), retime the story to them (retime.py),
redraw with the current engine keeping the published audio (render.py), run the safe-zone checker, then
keep the old file at orig/epNN.mp4 (first time only) and upload the new one as epNN.mp4.
--review uploads to redraw/epNN.mp4 instead and leaves the live file alone.
Skips episodes that already have orig/epNN.mp4, unless --force. Run from production/whisker/framework.
Needs the aws CLI and env R2_ACCOUNT_ID, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, R2_BUCKET."""
import os, sys, glob, subprocess, argparse
HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE)
CHECK = os.path.join(FW, '..', '..', 'safe_zones.py')
p = argparse.ArgumentParser(); p.add_argument('--shard', type=int, default=0); p.add_argument('--shards', type=int, default=1)
p.add_argument('--only', default=''); p.add_argument('--force', action='store_true'); p.add_argument('--review', action='store_true')
p.add_argument('--work', default='work'); a = p.parse_args()
EP = f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com"; B = os.environ['R2_BUCKET']
def aws(*args, check=True): return subprocess.run(['aws', '--endpoint-url', EP, '--region', 'auto', *args], check=check, capture_output=True, text=True)
def exists(key): return aws('s3api', 'head-object', '--bucket', B, '--key', key, check=False).returncode == 0
def run(cmd, log):
    with open(log, 'w') as f: r = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT)
    if r.returncode: print(open(log).read()[-1500:])
    return r.returncode

eps = sorted(os.path.basename(s).split('_')[0] for s in glob.glob(os.path.join(FW, 'stories', 'ep[0-9][0-9]_*.py')))
if a.only: eps = [e for e in eps if e in a.only.split(',')]
eps = [e for n, e in enumerate(eps) if n % a.shards == a.shard]
os.makedirs(a.work, exist_ok=True); failed = []
for ep in eps:
    if not a.force and not a.review and exists(f'orig/{ep}.mp4'): print(ep, 'already redrawn (orig/ exists), skip'); continue
    story = glob.glob(os.path.join(FW, 'stories', f'{ep}_*.py'))[0]
    w = lambda s: os.path.join(a.work, f'{ep}{s}'); pub, ocr, out = w('_pub.mp4'), w('_ocr.json'), w('.mp4')
    print('==', ep, flush=True)
    aws('s3', 'cp', f's3://{B}/{ep}.mp4', pub)
    py = [sys.executable, '-I']
    if run(py + [os.path.join(HERE, 'measure.py'), pub, ocr, '8'], w('.measure.log')): failed.append(ep + ' measure'); continue
    run(py + [os.path.join(HERE, 'retime.py'), FW, story, ocr, pub], w('.retime.log'))
    rt = open(w('.retime.log')).read(); print(rt.strip().splitlines()[-1] if rt.strip() else '(no retime output)')
    if 'no caption found' in rt: failed.append(ep + ' retime'); continue
    if run(py + [os.path.join(HERE, 'render.py'), FW, story, ocr, pub, out, str(os.cpu_count() or 4)], w('.render.log')):
        failed.append(ep + ' render'); continue
    run(py + [CHECK, out, '--series', 'whisker'], w('.check.log')); print(open(w('.check.log')).read().splitlines()[1:2])
    if a.review:
        aws('s3', 'cp', out, f's3://{B}/redraw/{ep}.mp4', '--content-type', 'video/mp4')
    else:
        if not exists(f'orig/{ep}.mp4'): aws('s3', 'cp', pub, f's3://{B}/orig/{ep}.mp4', '--content-type', 'video/mp4')
        aws('s3', 'cp', out, f's3://{B}/{ep}.mp4', '--content-type', 'video/mp4')
    print(ep, 'uploaded', flush=True)
    for s in ('_pub.mp4', '.mp4'):
        try: os.remove(w(s))
        except OSError: pass
if failed: print('FAILED:', ', '.join(failed)); sys.exit(1)
