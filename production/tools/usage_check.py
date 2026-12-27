"""How much of the free monthly allowances the site uses, and whether that climbs. Reads only; a handful of small requests.

  python3 production/tools/usage_check.py             one line per allowance, "ok" or "LOOK"; exit 1 with a LOOK, 2 when it can't be read
  python3 production/tools/usage_check.py --selftest  checks the sums; no network

LOOK: half of it is used, or it runs out within 30 days at the present pace (the last 3 full days or today so far, whichever is
more). Vercel counts the last 30 days and pauses the site at 100%.
For a Claude session of this project: the keys for Vercel and Supabase are added on the way out (docs/rules/ops.md), none is
stored here, and the token below is only a placeholder. R2's size comes from the last "Adaptive streaming" run."""
import json, os, re, subprocess, sys, tempfile

TEAM, DB = 'ways-of-wise', 'uunbndrocnohsicgiqdm'
ACTIONS = 'repos/luvchakra/waysofwise/actions'
R2_GB = 50   # it was 36 GB on 25 December 2026; 10 are free, more costs about $0.015 a GB each month

def run(*cmd, **k):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120, **k)
    if r.returncode: raise RuntimeError(f'{cmd[0]}: {(r.stderr or r.stdout).strip()[-200:]}')
    return r.stdout

def vercel():
    env = {**os.environ, 'VERCEL_TOKEN': os.environ.get('VERCEL_TOKEN') or 'vcp_dummy' + '0' * 50, 'VERCEL_TELEMETRY_DISABLED': '1'}
    with tempfile.TemporaryDirectory() as d:   # an empty folder: the command reads the settings of the one it is in
        return json.loads(run('npx', '-y', 'vercel@latest', 'billing', 'usage', '--json', '--breakdown', 'daily', '--scope', TEAM, cwd=d, env=env))['allowances']

def judge(a):
    """(is it well, the line) for one allowance."""
    days, cap = [p['used'] for p in a['periods']], a['limit']
    pace = max(sum(days[-4:-1]) / 3, days[-1])   # the last one is today, which isn't over
    month, out = days[-30:], None
    for d in range(1, 31):
        if sum(month[d:]) + d * pace >= cap: out = d; break
    ok = a['used'] < cap / 2 and out is None
    return ok, f"{'ok  ' if ok else 'LOOK'} {a['name']}: {a['used']:,.4g} of {cap:,} {a['unit']} ({100 * a['used'] / cap:.1f}%), now {pace:,.3g} a day" + (f', runs out in {out} days' if out else '')

def database():
    j = json.loads(run('curl', '-sSf', '-m', '60', '-X', 'POST', f'https://api.supabase.com/v1/projects/{DB}/database/query/read-only', '-H', 'Content-Type: application/json', '-d', '{"query":"select pg_database_size(current_database()) b"}'))
    mb = j[0]['b'] / 1e6; ok = mb < 250
    return ok, f"{'ok  ' if ok else 'LOOK'} Supabase database: {mb:.0f} of 500 MB ({mb / 5:.1f}%)"

def storage():
    r = json.loads(run('gh', 'api', f'{ACTIONS}/workflows/hls.yml/runs?status=success&branch=main&per_page=1'))['workflow_runs'][0]['id']
    job = next(j['id'] for j in json.loads(run('gh', 'api', f'{ACTIONS}/runs/{r}/jobs'))['jobs'] if j['name'] == 'plan')
    m = re.search(r'R2 storage: ([\d.]+) GB in (\d+) files', run('gh', 'api', f'{ACTIONS}/jobs/{job}/logs'))
    if not m: raise RuntimeError('the last "Adaptive streaming" run does not say how big the storage is')
    ok = float(m[1]) < R2_GB
    return ok, f"{'ok  ' if ok else 'LOOK'} R2 storage: {m[1]} GB in {int(m[2]):,} files (10 GB are free, look from {R2_GB})"

def main():
    lines, bad = [], 0
    for part in (lambda: [judge(a) for a in vercel()], lambda: [database()], lambda: [storage()]):
        try: lines += part()
        except Exception as e: print('FAILED', e); bad = 2
    for _, l in lines: print(l)
    return bad or (0 if all(ok for ok, _ in lines) else 1)

def selftest():
    a = lambda days, cap=1000: {'name': 'x', 'unit': 'u', 'limit': cap, 'used': sum(days), 'periods': [{'used': d} for d in days]}
    assert judge(a([0] * 26 + [10] * 4))[0]
    assert not judge(a([0] * 20 + [51] * 10))[0], 'more than half is used'
    assert not judge(a([0] * 29 + [40]))[0], 'today alone is too fast'
    assert not judge(a([0] * 26 + [40, 40, 40, 1]))[0], 'the last three days are too fast'
    assert judge(a([15] * 30))[0], 'the days that drop out of the 30 count'
    print('ok')

if __name__ == '__main__': sys.exit(selftest() if '--selftest' in sys.argv else main())
