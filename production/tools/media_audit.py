"""Check that every episode on the site serves its newest render (run by .github/workflows/media-audit.yml).

  python3 production/tools/media_audit.py [--out docs/media-audit.md]

For every episode in the series JSON files it reads, from R2:
    <key>                 the captioned video the player plays (mp4 fallback)
    clean/<key>           the no-text copy (admin download)
    text/<key>            the Full text copy (admin download)
    hls/<base>/master.m3u8 + its smallest level, the adaptive-streaming copy the player prefers
    reel/<key>            the Reel copy (admin download), where there is one
    <id>.m4a              Whisker's audio-only copy
and reports each one's time and length next to the episode's "len" in the JSON, plus when its poster last changed in
git. A row is flagged when a copy is OLDER than the mp4 it was made from (stale), when a length differs from the mp4
by more than 2 s, or when "len" differs from the mp4 by more than 2 s. Needs ffmpeg (ffprobe), the aws CLI and env
R2_ACCOUNT_ID, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY, R2_BUCKET."""
import os, sys, json, subprocess, argparse, re, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SERIES = [('episodes.json', ''), ('vedas.json', 'vedas/'), ('science.json', 'science/'), ('eng.json', 'eng/'), ('sci.json', 'sci/'),
          ('comp.json', 'comp/'), ('num.json', 'num/'), ('mon.json', 'mon/')]
EP = f"https://{os.environ['R2_ACCOUNT_ID']}.r2.cloudflarestorage.com"; B = os.environ['R2_BUCKET']

def aws(*args, check=True): return subprocess.run(['aws', '--endpoint-url', EP, '--region', 'auto', *args], check=check, capture_output=True, text=True)

def listing(prefix=''):
    out, tok = {}, None
    while True:
        args = ['s3api', 'list-objects-v2', '--bucket', B, '--prefix', prefix, '--output', 'json'] + (['--continuation-token', tok] if tok else [])
        j = json.loads(aws(*args).stdout or '{}')
        for o in j.get('Contents', []): out[o['Key']] = (o['LastModified'][:19], o['Size'])
        tok = j.get('NextContinuationToken')
        if not tok: return out

def url(key): return aws('s3', 'presign', f's3://{B}/{key}', '--expires-in', '3600').stdout.strip()

def probe(key):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', url(key)], capture_output=True, text=True)
    try: return float(r.stdout.strip().split('\n')[0])
    except ValueError: return None

def hls_len(base):
    """Length of the smallest level, from its playlist (sum of EXTINF)."""
    try:
        txt = urllib.request.urlopen(url(f'hls/{base}/0/index.m3u8'), timeout=30).read().decode()
        return sum(float(x) for x in re.findall(r'#EXTINF:([\d.]+)', txt))
    except Exception: return None

def poster_time(path):
    r = subprocess.run(['git', '-C', ROOT, 'log', '-1', '--format=%ct', '--', path], capture_output=True, text=True)
    import datetime
    return datetime.datetime.fromtimestamp(int(r.stdout.strip()), datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S') if r.stdout.strip() else ''

def mmss(s): return '' if s is None else f'{int(s // 60)}:{int(round(s % 60)):02d}' if round(s % 60) < 60 else f'{int(s // 60) + 1}:00'
def secs(l):
    try: m, s = l.split(':'); return int(m) * 60 + int(s)
    except Exception: return None

def main():
    p = argparse.ArgumentParser(); p.add_argument('--out', default='media-audit.md'); a = p.parse_args()
    objs = listing()
    eps = []
    for f, pre in SERIES:
        for e in json.load(open(os.path.join(ROOT, f))):
            if not e.get('video'): continue
            eps.append((f, e, f"{pre}{e['id']}.mp4"))
            for lang in (e.get('langs') or {}): eps.append((f, {**e, 'id': f"{e['id']}:{lang}", 'len': ''}, f"{lang}/{pre}{e['id']}.mp4"))

    def one(t):
        f, e, key = t; base = key[:-4]
        row = {'file': f, 'id': e['id'], 'len': e.get('len', ''), 'flag': e.get('flag', ''), 'key': key, 'issues': []}
        for name, k in (('mp4', key), ('clean', 'clean/' + key), ('text', 'text/' + key), ('reel', 'reel/' + key), ('hls', f'hls/{base}/master.m3u8')):
            row[name + '_t'] = objs.get(k, ('', 0))[0]
        if f == 'episodes.json' and ':' not in e['id']: row['m4a_t'] = objs.get(f"{e['id']}.m4a", ('', 0))[0]
        if not row['mp4_t']: row['issues'].append('NO mp4 in R2'); return row
        row['mp4_s'] = probe(key)
        row['clean_s'] = probe('clean/' + key) if row['clean_t'] else None
        row['text_s'] = probe('text/' + key) if row['text_t'] else None
        row['reel_s'] = probe('reel/' + key) if row['reel_t'] else None
        row['hls_s'] = hls_len(base) if row['hls_t'] else None
        if row.get('m4a_t'): row['m4a_s'] = probe(f"{e['id']}.m4a")
        m = row['mp4_s'] or 0
        dub = ':' in e['id']
        for name in ('clean', 'text', 'hls', 'm4a'):
            t = row.get(name + '_t')
            if t is None: continue
            # Whisker has no clean copies, and dubs have neither clean nor Full text copies (by design)
            if not t:
                if not (name == 'clean' and f == 'episodes.json') and not (dub and name in ('clean', 'text')): row['issues'].append(f'no {name}')
                continue
            # clean is uploaded with the mp4 (seconds apart); Whisker m4a audio outlives redraws of the picture, so
            # for those two only the length counts
            if name not in ('clean', 'm4a') and t < row['mp4_t']: row['issues'].append(f'{name} older than mp4')
            s = row.get(name + '_s')
            if s and m and abs(s - m) > 2: row['issues'].append(f'{name} {mmss(s)} vs mp4 {mmss(m)}')
        if row['len'] and m and abs((secs(row['len']) or 0) - m) > 2: row['issues'].append(f'len {row["len"]} vs mp4 {mmss(m)}')
        if row['reel_s'] and row['reel_s'] > 179.5: row['issues'].append(f'reel {mmss(row["reel_s"])} over 2:59')
        if row['reel_t'] and row['reel_t'] < row['mp4_t']: row['issues'].append('reel older than mp4 (check)')
        if ':' not in e['id']:
            row['poster_t'] = poster_time(e.get('poster', ''))
            if row['poster_t'] and row['poster_t'] < row['mp4_t'] and row['mp4_t'][:10] >= '2026-12-15':
                row['issues'].append('poster older than mp4 (check)')
        return row

    with ThreadPoolExecutor(16) as ex: rows = list(ex.map(one, eps))
    out = ['# Media audit', '', f'{len(rows)} episodes (dubs included). Times are UTC from R2. Flagged rows first.', '',
           '| file | id | flag | len | mp4 | mp4 time | clean | text | hls | reel | m4a | poster time | issues |', '|' + '---|' * 13]
    rows.sort(key=lambda r: (not r['issues'], r['file'], r['id']))
    for r in rows:
        out.append('| ' + ' | '.join([r['file'], r['id'], r['flag'], r['len'], mmss(r.get('mp4_s')), r['mp4_t'],
            f"{mmss(r.get('clean_s'))} {r.get('clean_t', '')}", f"{mmss(r.get('text_s'))} {r.get('text_t', '')}",
            f"{mmss(r.get('hls_s'))} {r.get('hls_t', '')}", f"{mmss(r.get('reel_s'))} {r.get('reel_t', '')}",
            f"{mmss(r.get('m4a_s'))} {r.get('m4a_t', '')}" if 'm4a_t' in r else '', r.get('poster_t', ''), '; '.join(r['issues'])]) + ' |')
    open(a.out, 'w').write('\n'.join(out) + '\n')
    json.dump(rows, open(a.out[:-3] + '.json', 'w'), indent=1)
    print('\n'.join(out[:6 + sum(1 for r in rows if r['issues'])]))

if __name__ == '__main__': main()
