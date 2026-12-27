"""How much of the free monthly allowances the site uses, and whether that climbs. Reads only; about 6 small requests.

  python3 production/tools/usage_check.py             a table; exit 1 when something needs a look
  python3 production/tools/usage_check.py --selftest  checks the sums; no network

For a Claude session of this project: the keys for Vercel and Supabase are added on the way out (docs/rules/ops.md), none is
stored here. Vercel counts the last 30 days and pauses the site at 100%. Its free plan doesn't tell us the CPU time itself, so this
shows the most it can have been: the functions' run time. R2's size comes from the last "Adaptive streaming" run."""
import datetime, json, re, statistics, subprocess, sys

TEAM, DB = 'team_VubEyPTC32h0Yn4CFdiGT4SZ', 'uunbndrocnohsicgiqdm'
HLS = 'repos/luvchakra/waysofwise/actions'
LOOK, JUMP, BUSY = 50, 3, 10000   # % of an allowance; times the usual day; requests a day below which a jump is no news

def curl(*a):
    r = subprocess.run(['curl', '-sSf', '-m', '60', *a], capture_output=True, text=True)
    if r.returncode: raise RuntimeError(r.stderr.strip()[:200])
    return json.loads(r.stdout)

def vercel(kind, days=30):
    now = datetime.datetime.now(datetime.timezone.utc); day = lambda d: d.strftime('%Y-%m-%dT00:00:00.000Z')
    return curl(f'https://api.vercel.com/v2/usage?type={kind}&teamId={TEAM}&from={day(now - datetime.timedelta(days))}&to={day(now + datetime.timedelta(1))}')['data']

def hosting(rows, builds):
    """[(what, used, allowed, unit)] and the requests of each day."""
    n = lambda *ks: sum(r.get(k) or 0 for r in rows for k in ks)
    days = [(r['date'][:10], (r.get('request_hit_count') or 0) + (r.get('request_miss_count') or 0)) for r in rows]
    gbh = n('function_execution_successful_gb_hours', 'function_execution_error_gb_hours', 'function_execution_timeout_gb_hours')
    return [('Vercel requests', sum(c for _, c in days), 1e6, ''),
            ('Vercel function calls', n('function_invocation_successful_count', 'function_invocation_error_count', 'function_invocation_timeout_count'), 1e6, ''),
            ('Vercel CPU, at most', gbh / 2 * 60, 240, ' min'),   # every function has 2 GB
            ('Vercel function memory', gbh, 360, ' GB-hours'),
            ('Vercel traffic', n('bandwidth_outgoing_bytes') / 1e9, 100, ' GB'),
            ('Vercel builds in a day, most', max([b.get('build_completed_count') or 0 for b in builds[-7:]] or [0]), 100, '')], days

def verdict(rows, days):
    """What needs a look, in words."""
    out = [f'{what} is at {100 * used / cap:.0f}% of its free allowance' for what, used, cap, _ in rows if used >= cap * LOOK / 100]
    full = [c for _, c in days[:-1]]   # today isn't over yet
    if len(full) > 7:
        usual = statistics.median(full[-8:-1])
        if full[-1] > max(BUSY, JUMP * usual): out.append(f'{days[-2][0]} had {full[-1]:,} requests, the week before about {usual:,.0f} a day')
        pace = sum(full[-7:]) / 7 * 30
        if pace > 1e6 * LOOK / 100: out.append(f'at the pace of the last 7 days, a month has {pace:,.0f} of 1,000,000 requests')
    return out

def storage():
    gh = lambda p: subprocess.run(['gh', 'api', p], capture_output=True, text=True, check=True).stdout
    run = json.loads(gh(f'{HLS}/workflows/hls.yml/runs?status=success&branch=main&per_page=1'))['workflow_runs'][0]['id']
    job = next(j['id'] for j in json.loads(gh(f'{HLS}/runs/{run}/jobs'))['jobs'] if j['name'] == 'plan')
    m = re.search(r'R2 storage: ([\d.]+) GB in (\d+) files', gh(f'{HLS}/jobs/{job}/logs'))
    return f'R2 storage: {m[1]} GB in {int(m[2]):,} files (10 GB are free; more costs about $0.015 a GB each month)' if m else 'R2 storage: not in the last run'

def main():
    rows, days = hosting(vercel('requests'), vercel('builds'))
    size = curl('-X', 'POST', f'https://api.supabase.com/v1/projects/{DB}/database/query/read-only', '-H', 'Content-Type: application/json', '-d', '{"query":"select pg_database_size(current_database()) b"}')[0]['b']
    rows.append(('Supabase database', size / 1e6, 500, ' MB'))
    for what, used, cap, unit in rows: print(f'{what:<30}{used:>12,.1f} of {cap:,.0f}{unit}  {100 * used / cap:.1f}%')
    print('Requests a day:', ', '.join(f'{d[5:]} {c:,}' for d, c in days[-8:]))
    try: print(storage())
    except Exception as e: print('R2 storage: could not be read,', str(e)[:120])
    bad = verdict(rows, days)
    print('\n'.join('LOOK: ' + b for b in bad) or 'All well.')
    return 1 if bad else 0

def selftest():
    day = lambda i, c, **k: {'date': f'2026-12-{i:02d}T00:00:00.000Z', 'request_hit_count': c, 'request_miss_count': 0, **k}
    calm = [day(i, 2000) for i in range(1, 12)]
    assert verdict(*hosting(calm, [])) == []
    assert len(verdict(*hosting(calm[:9] + [day(10, 12000), day(11, 5)], []))) == 1, 'a jump yesterday'
    assert verdict(*hosting(calm[:10] + [day(11, 90000)], [])) == [], 'today is not over'
    assert 'Vercel CPU' in verdict(*hosting(calm + [day(12, 1, function_execution_successful_gb_hours=4.5)], []))[0]
    assert any('pace' in v for v in verdict(*hosting([day(i, 20000) for i in range(1, 12)], [])))
    print('ok')

if __name__ == '__main__': sys.exit(selftest() if '--selftest' in sys.argv else main())
