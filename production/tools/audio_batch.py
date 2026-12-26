"""Make the audio-only copy (<key>.m4a) of episodes whose video is for members while their audio is free
(run by .github/workflows/hls.yml).

  python3 production/tools/audio_batch.py --plan    print the ids to make, nothing else ("" = nothing to do)
  python3 production/tools/audio_batch.py           make them and upload them to R2

Whisker keeps an .m4a of every episode, so it is skipped. In the other series the player normally plays the sound of the
mp4, so no second file is stored. Only when an episode's video is locked and its audio is not would the mp4 give the
video away; api/video.js then serves this copy instead. Nothing is made while no episode is locked that way.
The sound is copied as it is, not re-encoded. A copy older than its mp4 is made again.
Needs ffmpeg, the aws CLI and env R2_ACCOUNT_ID, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, R2_BUCKET."""
import os, re, sys, json, subprocess, tempfile, urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SERIES = [('vedas.json', 'vedas/'), ('science.json', 'science/'), ('eng.json', 'eng/'), ('sci.json', 'sci/'), ('comp.json', 'comp/'), ('num.json', 'num/'), ('mon.json', 'mon/')]

def paywall():
    """The public list of locks, read as api/video.js reads it (address and publishable key from lib/shared.js)."""
    s = open(os.path.join(ROOT, 'lib', 'shared.js')).read()
    url = re.search(r"'(https://[a-z0-9]+\.supabase\.co)'", s).group(1); key = re.search(r"'(sb_publishable_[^']+)'", s).group(1)
    r = urllib.request.Request(f'{url}/rest/v1/rpc/get_paywall', data=b'{}', headers={'apikey': key, 'Authorization': f'Bearer {key}', 'Content-Type': 'application/json'})
    return json.load(urllib.request.urlopen(r, timeout=30)) or {}

def wanted(flags):
    """[(id, key without extension)]: video locked, audio free, not Whisker."""
    out = []
    for f, pre in SERIES:
        for e in json.load(open(os.path.join(ROOT, f))):
            x = flags.get(e['id']) or {}
            if e.get('video') and x.get('video') and not x.get('audio'): out.append((e['id'], pre + e['id']))
    return out

def main():
    plan = '--plan' in sys.argv
    jobs = wanted(paywall())
    if not jobs: print('' if plan else 'nothing to make'); return
    EP = f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com"; B = os.environ['R2_BUCKET']
    def aws(*a, check=True): return subprocess.run(['aws', '--endpoint-url', EP, '--region', 'auto', *a], check=check, capture_output=True, text=True)
    def when(key):
        r = aws('s3api', 'head-object', '--bucket', B, '--key', key, '--output', 'json', check=False)
        if r.returncode == 0: return json.loads(r.stdout)['LastModified']
        if '404' in r.stderr: return ''
        raise SystemExit(f'could not check {key}: {r.stderr.strip()}')
    todo = [(i, k) for i, k in jobs if (t := when(k + '.mp4')) and when(k + '.m4a') <= t]
    if plan: print(','.join(i for i, _ in todo)); return
    failed = []
    for i, k in todo:
        try:
            with tempfile.TemporaryDirectory() as d:
                src, out = os.path.join(d, 'a.mp4'), os.path.join(d, 'a.m4a')
                aws('s3', 'cp', f's3://{B}/{k}.mp4', src)
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-map', '0:a:0', '-vn', '-c:a', 'copy', '-movflags', '+faststart', out], check=True, capture_output=True, text=True)
                aws('s3', 'cp', out, f's3://{B}/{k}.m4a', '--content-type', 'audio/mp4')
            print('done', i, flush=True)
        except Exception as x: print('FAILED', i, x, getattr(x, 'stderr', ''), flush=True); failed.append(i)
    sys.exit(1 if failed else 0)

if __name__ == '__main__': main()
