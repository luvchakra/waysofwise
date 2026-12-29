"""Make the adaptive-streaming (HLS) copy of every episode and upload it to R2 hls/<base>/ (run by .github/workflows/hls.yml).

  python3 production/tools/hls_batch.py [--shard I --shards N] [--only ep01,wos03] [--force] [--plan]
--plan makes nothing: it prints the shards that have an episode to make, as JSON on the last line ("[]" = all up to date).

For each episode video in R2 (<key> = ep01.mp4, vedas/v01.mp4, science/wos01.mp4, eng/eng01.mp4, sci/sci01.mp4, comp/cmp01.mp4, num/num01.mp4, mon/mon01.mp4, and dubs such as hi/ep01.mp4) it
makes 2 quality levels, cut into 4-second pieces, so the player can switch between them as the connection
changes (no buffering on slow networks):
    0  360 x 640    the smallest: slow networks, Data Saver, and what "Watch offline" keeps
    2  the source size (1080 x 1920 for Whisker and Science, 720 x 1280 for Vedas)
(1 was 540 x 960, dropped to save storage: the founder, 2026-12-25. The top level keeps the name 2.)
Layout in R2 (base = <key> without .mp4):
    hls/<base>/master.m3u8              the list of levels (uploaded last: its presence means "ready")
    hls/<base>/<n>/index.m3u8           one level's list of pieces
    hls/<base>/<n>/init_<n>.mp4, s000.m4s, s001.m4s ...
The playlists are never served as they are: api/hls.js reads them and swaps every piece for a short-lived signed
link, after the same sign-in and paywall checks as the mp4 (api/video.js). The mp4 stays as the fallback.
Skips an episode whose master.m3u8 is newer than its mp4 (so a replaced video, e.g. a Whisker redraw, is re-made on
the next run), unless --force. Needs ffmpeg, the aws CLI and env R2_ACCOUNT_ID, AWS_ACCESS_KEY_ID,
AWS_SECRET_ACCESS_KEY, R2_BUCKET. About 2 minutes per episode on 4 cores; storage about 1.3x the mp4."""
import os, sys, json, subprocess, argparse, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SERIES = [('episodes.json', ''), ('vedas.json', 'vedas/'), ('science.json', 'science/'), ('eng.json', 'eng/'), ('sci.json', 'sci/'), ('comp.json', 'comp/'), ('num.json', 'num/'), ('mon.json', 'mon/')]
SEG = 4
NAMES = ('0', '2')   # folder of each level, smallest first

def ladder(h):
    """(height, video maxrate kbps, audio kbps) per level, from the source height. CRF 25-27 under a cap: the
    cartoons compress well, so most pieces come in well under the cap."""
    top = (h, 800 if h >= 1600 else 650, 128)
    return [(640, 230, 64)] + ([top] if h > 640 else [])

def encode(src, out):
    h = int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=height', '-of', 'csv=p=0', src],
                           check=True, capture_output=True, text=True).stdout.strip().split('\n')[0])
    L = ladder(h); n = len(L)
    fc = f"[0:v]split={n}" + ''.join(f'[i{i}]' for i in range(n)) + ';' + ';'.join(
        f"[i{i}]{'null' if lh == h else f'scale=-2:{lh}:flags=lanczos'}[v{i}]" for i, (lh, _, _) in enumerate(L))
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', src, '-filter_complex', fc]
    for i in range(n): cmd += ['-map', f'[v{i}]', '-map', '0:a:0?']
    cmd += ['-c:v', 'libx264', '-preset', 'medium', '-profile:v', 'main', '-pix_fmt', 'yuv420p',
            '-force_key_frames', f'expr:gte(t,n_forced*{SEG})', '-sc_threshold', '0', '-c:a', 'aac', '-ac', '2']
    for i, (lh, vk, ak) in enumerate(L):
        cmd += [f'-crf:v:{i}', '27' if lh > 960 else '25', f'-maxrate:v:{i}', f'{vk}k', f'-bufsize:v:{i}', f'{vk * 2}k', f'-b:a:{i}', f'{ak}k']
    cmd += ['-f', 'hls', '-hls_time', str(SEG), '-hls_playlist_type', 'vod', '-hls_segment_type', 'fmp4',
            '-hls_fmp4_init_filename', 'init.mp4', '-hls_segment_filename', os.path.join(out, '%v', 's%03d.m4s'),
            '-master_pl_name', 'master.m3u8', '-var_stream_map', ' '.join(f'v:{i},a:{i},name:{NAMES[i]}' for i in range(n)),
            os.path.join(out, '%v', 'index.m3u8')]
    subprocess.run(cmd, check=True, capture_output=True, text=True)
    return [f'{lh * 9 // 16}p' for lh, _, _ in L]

def main():
    p = argparse.ArgumentParser(); p.add_argument('--shard', type=int, default=0); p.add_argument('--shards', type=int, default=1)
    p.add_argument('--only', default=''); p.add_argument('--force', action='store_true')
    p.add_argument('--plan', action='store_true'); a = p.parse_args()
    EP = f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com"; B = os.environ['R2_BUCKET']
    def aws(*args, check=True): return subprocess.run(['aws', '--endpoint-url', EP, '--region', 'auto', *args], check=check, capture_output=True, text=True)
    size = {}   # every file seen, for the storage line
    def listing(prefix, delim=False):
        out, tok = {}, None
        while True:
            args = ['s3api', 'list-objects-v2', '--bucket', B, '--prefix', prefix, '--output', 'json'] + (['--delimiter', '/'] if delim else []) + (['--continuation-token', tok] if tok else [])
            j = json.loads(aws(*args).stdout or '{}')
            for o in j.get('Contents', []): out[o['Key']] = o['LastModified']; size[o['Key']] = o['Size']
            tok = j.get('NextContinuationToken')
            if not tok: return out

    jobs = []   # (id, key)
    for f, pre in SERIES:
        for e in json.load(open(os.path.join(ROOT, f))):
            if not e.get('video'): continue
            jobs.append((e['id'], f"{pre}{e['id']}.mp4"))
            for lang in (e.get('langs') or {}): jobs.append((f"{e['id']}:{lang}", f"{lang}/{pre}{e['id']}.mp4"))
    if a.only:
        want = set(a.only.split(','))
        jobs = [j for j in jobs if j[0] in want or j[0].split(':')[0] in want]
        missing = want - {j[0] for j in jobs}
        if missing: sys.exit(f"not in this branch's episode lists (a dub needs its langs entry): {', '.join(sorted(missing))}")
    every = jobs
    if not a.plan: jobs = [j for n, j in enumerate(jobs) if n % a.shards == a.shard]
    langs = sorted({k.split('/')[0] for _, k in jobs if k.count('/') and k.split('/')[0] not in ('vedas', 'science', 'eng', 'sci', 'comp', 'num', 'mon')})
    if a.plan and not a.only:   # everything in one go, which also gives the size of the bucket (usage_check.py reads this line)
        files = listing('')
        print(f'R2 storage: {sum(size.values()) / 1e9:.1f} GB in {len(size)} files')
        listing = lambda prefix, delim=False: {k: v for k, v in files.items() if k.startswith(prefix)}
    mod = {**listing('', True), **listing('vedas/'), **listing('science/'), **listing('eng/'), **listing('sci/'), **listing('comp/'), **listing('num/'), **listing('mon/'), **{k: v for l in langs for k, v in listing(l + '/').items()}}
    masters = {k: v for k, v in listing('hls/').items() if k.endswith('/master.m3u8')}
    def fresh(key): return not a.force and masters.get(f'hls/{key[:-4]}/master.m3u8', '') > mod[key]
    if a.plan:
        todo = [(n % a.shards, jid) for n, (jid, key) in enumerate(every) if key in mod and not fresh(key)]
        print('to make:', ', '.join(jid for _, jid in todo) or 'nothing')
        print(json.dumps(sorted({n for n, _ in todo}))); return
    done, failed = [], []
    for jid, key in jobs:
        base = key[:-4]; mk = f'hls/{base}/master.m3u8'
        if key not in mod: print('skip', jid, '(no video in R2)', flush=True); continue
        if fresh(key): print('skip', jid, flush=True); continue
        try:
            with tempfile.TemporaryDirectory() as d:
                src, out = os.path.join(d, 'src.mp4'), os.path.join(d, 'out')
                aws('s3', 'cp', f's3://{B}/{key}', src)
                levels = encode(src, out)
                # pieces first, playlists next, master.m3u8 last: the player only switches to HLS once master is there
                for n in sorted(os.listdir(out)):
                    if not os.path.isdir(os.path.join(out, n)): continue
                    aws('s3', 'cp', os.path.join(out, n), f's3://{B}/hls/{base}/{n}/', '--recursive', '--exclude', '*.m3u8', '--content-type', 'video/mp4')
                for n in sorted(os.listdir(out)):
                    if os.path.isdir(os.path.join(out, n)):
                        aws('s3', 'cp', os.path.join(out, n, 'index.m3u8'), f's3://{B}/hls/{base}/{n}/index.m3u8', '--content-type', 'application/vnd.apple.mpegurl')
                aws('s3', 'cp', os.path.join(out, 'master.m3u8'), f's3://{B}/{mk}', '--content-type', 'application/vnd.apple.mpegurl')
                # pieces left over from the copy this one replaced (a longer video, or the old 540p level)
                new = {f'hls/{base}/{os.path.relpath(os.path.join(r, f), out)}' for r, _, fs in os.walk(out) for f in fs}
                old = [k for k in listing(f'hls/{base}/') if k not in new]
                for i in range(0, len(old), 500):
                    aws('s3api', 'delete-objects', '--bucket', B, '--delete', json.dumps({'Objects': [{'Key': k} for k in old[i:i + 500]], 'Quiet': True}))
                size = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(out) for f in fs)
                print('done', jid, ' '.join(levels), f'{size / 1048576:.1f} MB', flush=True); done.append(jid)
        except Exception as x:
            print('FAILED', jid, x, getattr(x, 'stderr', ''), flush=True); failed.append(jid)
    print(f'made {len(done)}, failed {len(failed)}: {failed}')
    sys.exit(1 if failed else 0)

if __name__ == '__main__': main()
