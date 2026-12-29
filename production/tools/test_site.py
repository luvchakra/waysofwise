#!/usr/bin/env python3
"""The test site: https://waysofwise-test.vercel.app (docs/test-site.md; WISE-02, the founder 2026-12-25).

A full copy of the site with its own Supabase project and its own Vercel project. It holds no live key, no live data and
no episode video, and it can't send an email, so nothing done there reaches the live site or a real person.

  python3 production/tools/test_site.py db       SQL files the test database doesn't have yet (or that changed)
  python3 production/tools/test_site.py server   sign-in settings, the send-email and stats functions, the test film
  python3 production/tools/test_site.py seed F   made-up accounts and activity; new passwords are saved to file F
  python3 production/tools/test_site.py admin E  makes E an admin here, with an account; a password on standard input is set, else none
  python3 production/tools/test_site.py deploy   put the files of this checkout (any branch) on the test site
  python3 production/tools/test_site.py copy D   write those files to folder D instead (the release pipeline puts them on the branch test-site)
  python3 production/tools/test_site.py applied  does the test database have every SQL file of this checkout? (needs no key)
  python3 production/tools/test_site.py check    is it up, separate from the live site, and unable to send email?
  python3 production/tools/test_site.py selftest builds the test copy only, no network (runs on PRs)

Run from a Claude session: api.supabase.com and api.vercel.com are signed in there by the network, no key needed.
"""
import base64, concurrent.futures as cf, hashlib, json, os, re, secrets, subprocess, sys, tempfile, time, urllib.error, urllib.request, uuid

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.join(ROOT, 'production/tools/test_site')
REF = 'ditneatukwvhcfbwaqag'                                    # Supabase project waysofwise-test
KEY = 'sb_publishable_Ed738d8H4NqVvER1Swwn0Q_LfnI61bb'  # public, like the one in config.js
SITE = 'https://waysofwise-test.vercel.app'
TEAM, PROJECT = 'team_VubEyPTC32h0Yn4CFdiGT4SZ', 'waysofwise-test'
BRANCH = 'test-site'                                            # the test copy of main, written by .github/workflows/release.yml
LIVE = 'https://waysofwise.com'
LIVE_REF, LIVE_KEY = 'uunbndrocnohsicgiqdm', 'sb_publishable_nd3-B_p48ErIHqVgA9-D6w_Al_xJkoi'
ADMIN = 'test-admin@example.com'                                # example.com belongs to nobody and receives no mail
DB, API = f'https://{REF}.supabase.co', f'https://api.supabase.com/v1/projects/{REF}'
assert REF != LIVE_REF and KEY != LIVE_KEY


def http(method, url, body=None, headers=None, ok=(200, 201, 204)):
    h = dict(headers or {})
    if body is not None and not isinstance(body, bytes):
        body = json.dumps(body).encode(); h.setdefault('Content-Type', 'application/json')
    h.setdefault('User-Agent', 'curl/8')
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=body, method=method, headers=h), timeout=90) as r:
            code, raw = r.status, r.read()
    except urllib.error.HTTPError as e:
        code, raw = e.code, e.read()
    if code not in ok:
        raise SystemExit(f'{method} {url.split("?")[0]} answered {code}: {raw[:600].decode("utf8", "replace")}')
    try: return json.loads(raw)
    except ValueError: return raw


def sql(q): return http('POST', API + '/database/query', {'query': q})
def lit(s): return "'" + str(s).replace("'", "''") + "'"
def read(*p): return open(os.path.join(ROOT, *p), encoding='utf-8').read()
def secret_key(): return next(k['api_key'] for k in http('GET', API + '/api-keys?reveal=true') if k.get('type') == 'secret')


def to_test(text):
    """Every live address and key becomes the test one. Mail addresses such as hello@waysofwise.com stay as they are."""
    return text.replace(LIVE_REF, REF).replace(LIVE_KEY, KEY).replace(LIVE, SITE)


# ---------------------------------------------------------------- database
def db_files():
    d = os.path.join(ROOT, 'supabase')
    names = ['setup.sql'] + sorted(f for f in os.listdir(d) if re.match(r'\d{3}_.*\.sql$', f))
    return [(n, to_test(re.sub(r"(insert into public\.admin_emails values \()'[^']+'", r'\1' + lit(ADMIN), read('supabase', n)))) for n in names]


def db():
    sql(read('production/tools/test_site/extra.sql').split('create or replace function')[0])
    have = {r['file']: r['sha'] for r in sql('select file, sha from test_site.applied')}
    n = 0
    for name, text in db_files():
        assert LIVE_REF not in text
        sha = hashlib.sha256(text.encode()).hexdigest()
        if have.get(name) == sha: continue
        if name in have: print('changed since it was applied, applying again:', name)
        sql(text + f'\n;insert into test_site.applied (file, sha) values ({lit(name)}, {lit(sha)}) on conflict (file) do update set sha = excluded.sha, at = now();')
        n += 1; print('applied', name)
    sql(read('production/tools/test_site/extra.sql'))
    print(f'database: {n} file(s) applied')


# ---------------------------------------------------------------- sign-in, functions, film
def send_email_source():
    """send-email with its mail library taken out: it saves each email in public.test_mailbox and has no way to send one."""
    src = to_test(read('supabase/functions/send-email/index.ts'))
    src, n = re.subn(r'^import nodemailer from "npm:nodemailer@[^"]+";\n', '', src, flags=re.M)
    box = '''
const nodemailer = { createTransport: (_: unknown) => ({ sendMail: async (m: any) => {
  const svc = createClient(Deno.env.get("SUPABASE_URL")!, serviceKey(), { auth: { persistSession: false } });
  const { error } = await svc.from("test_mailbox").insert({ to_email: m.to, subject: m.subject, html: m.html });
  if (error) throw new Error(error.message);
} }) };
'''
    src, k = re.subn(r'^(import \{ createClient \} from [^\n]+\n)', lambda m: m.group(1) + box, src, flags=re.M)
    if n != 1 or k != 1 or re.search(r'npm:|smtp:|Deno\.connect', src):
        raise SystemExit('send-email changed how it sends: update send_email_source() before the test site gets it')
    return src


def function(slug, src):
    b = uuid.uuid4().hex
    part = lambda head, data: f'--{b}\r\nContent-Disposition: form-data; {head}\r\n\r\n'.encode() + data + b'\r\n'
    meta = json.dumps({'name': slug, 'entrypoint_path': 'index.ts', 'verify_jwt': False}).encode()
    body = part('name="metadata"', meta) + part('name="file"; filename="index.ts"\r\nContent-Type: application/typescript', src.encode()) + f'--{b}--\r\n'.encode()
    http('POST', f'{API}/functions/deploy?slug={slug}', body, {'Content-Type': f'multipart/form-data; boundary={b}'})
    print('function', slug)


def server():
    function('send-email', send_email_source())
    function('stats', to_test(read('supabase/functions/stats/index.ts')))
    hook = 'v1,whsec_' + base64.b64encode(secrets.token_bytes(32)).decode()
    # "mailbox" settings that lead nowhere (.invalid never exists); the function above ignores them
    sql(f'''do $$ declare a uuid; b uuid; begin
      select secret_id, hook_secret_id into a, b from public.email_settings where id = 1;
      if a is null then a := vault.create_secret('not-a-password', 'waysofwise_smtp_password'); end if;
      if b is null then b := vault.create_secret({lit(hook)}, 'waysofwise_send_email_hook'); else perform vault.update_secret(b, {lit(hook)}); end if;
      update public.email_settings set host = 'mailbox.invalid', port = 465, username = 'test@mailbox.invalid', from_email = 'test@mailbox.invalid', secret_id = a, hook_secret_id = b where id = 1;
    end $$;''')
    # the live project's sign-in settings; no Google (it needs a Google client of its own), no text messages
    http('PATCH', API + '/config/auth', {'site_url': SITE, 'uri_allow_list': SITE + '/**', 'external_email_enabled': True, 'mailer_autoconfirm': False,
        'mailer_otp_exp': 3600, 'mailer_otp_length': 8, 'password_min_length': 8, 'mailer_secure_email_change_enabled': True, 'jwt_exp': 3600, 'rate_limit_email_sent': 100,
        'mfa_totp_enroll_enabled': True, 'mfa_totp_verify_enabled': True, 'mfa_max_enrolled_factors': 10,
        'hook_send_email_enabled': True, 'hook_send_email_uri': DB + '/functions/v1/send-email', 'hook_send_email_secrets': hook})
    print('sign-in settings')
    k = secret_key(); h = {'apikey': k, 'Authorization': 'Bearer ' + k}
    if not any(b['name'] == 'film' for b in http('GET', DB + '/storage/v1/bucket', headers=h)):
        http('POST', DB + '/storage/v1/bucket', {'id': 'film', 'name': 'film', 'public': True}, h)
    with tempfile.TemporaryDirectory() as t:
        f = os.path.join(t, 'film.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc2=size=360x640:rate=12:duration=60', '-f', 'lavfi', '-i', 'sine=frequency=220:duration=60',
            '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'veryfast', '-crf', '32', '-g', '24', '-af', 'volume=0.15', '-c:a', 'aac', '-b:a', '48k', '-movflags', '+faststart', f], check=True)
        data = open(f, 'rb').read()
    http('POST', DB + '/storage/v1/object/film/film.mp4', data, {**h, 'Content-Type': 'video/mp4', 'x-upsert': 'true', 'cache-control': 'max-age=3600'})
    print(f'test film: {len(data) // 1024} KB')


# ---------------------------------------------------------------- made-up people
PEOPLE = [(ADMIN, 'Test Admin'), ('test-parent@example.com', 'Asha Test'), ('test-member@example.com', 'Ravi Test'), ('test-pilot@example.com', 'Meera Test')]


def seed(out):
    if os.path.realpath(out).startswith(os.path.realpath(ROOT) + os.sep): raise SystemExit('the passwords must not be saved inside the repository')
    k = secret_key(); h = {'apikey': k, 'Authorization': 'Bearer ' + k}
    sql(f"insert into public.admin_emails values ({lit(ADMIN)}) on conflict do nothing;")
    sql("insert into public.invites (email, tier_id, note) select 'test-pilot@example.com', 'pilot', 'made up' where not exists (select 1 from public.invites where email = 'test-pilot@example.com')")
    ids, lines = {}, []
    have = {r['email']: r['id'] for r in sql('select id, email from auth.users')}
    for mail, name in PEOPLE:
        pw = '-'.join(secrets.token_hex(3) for _ in range(3))
        body = {'email': mail, 'password': pw, 'email_confirm': True, 'user_metadata': {'display_name': name}}
        if mail in have: http('PUT', f'{DB}/auth/v1/admin/users/{have[mail]}', body, h); ids[mail] = have[mail]
        else: ids[mail] = http('POST', DB + '/auth/v1/admin/users', body, h)['id']
        lines.append(f'| {name} | {mail} | `{pw}` |')
    p, m = lit(ids['test-parent@example.com']), lit(ids['test-member@example.com'])
    sql(f'''update public.profiles set membership_status = 'active', membership_plan = 'monthly', payment_provider = 'manual', member_until = now() + interval '5 years' where id = {m};
      insert into public.watch_progress (user_id, episode_id, position_s, duration_s, completed, last_watched_at) values
        ({p}, 'ep01', 20, 60, false, now() - interval '1 hour'), ({p}, 'ep02', 60, 60, true, now() - interval '1 day'), ({p}, 'v01', 30, 60, false, now() - interval '2 days'),
        ({m}, 'ep03', 10, 60, false, now() - interval '3 hours') on conflict do nothing;
      insert into public.feedback (user_id, kind, area, message) select {p}, 'idea', 'stories', 'Made-up feedback: more stories about the moon, please.' where not exists (select 1 from public.feedback);
      insert into public.paywall (episode_id, video_locked, audio_locked) values ('ep05', true, true) on conflict do nothing;''')
    with open(out, 'w', encoding='utf-8') as f:
        f.write(f'# Logins for the test site\n\nOnly for {SITE}. They open nothing on the live site. Everyone here is made up.\n\n| Who | Email | Password |\n|---|---|---|\n' + '\n'.join(lines) +
                f'\n\n- Test Admin opens {SITE}/admin and the test mailbox, {SITE}/test-mail.\n- Asha is a free viewer with some history. Ravi is a member. Meera is a pilot. Whisker episode 5 is locked for members.\n')
    print(f'{len(PEOPLE)} made-up accounts; passwords in {out}')


def admin(mail):
    """One more admin, for the owner's own use. The address and password are never written down: this repository is public."""
    mail = mail.strip().lower(); pw = '' if sys.stdin.isatty() else sys.stdin.read().strip('\r\n')
    if not re.fullmatch(r'[^@\s<>]+@[^@\s<>]+\.[^@\s<>]+', mail): raise SystemExit('that is not an email address')
    k = secret_key(); h = {'apikey': k, 'Authorization': 'Bearer ' + k}
    sql(f'insert into public.admin_emails values ({lit(mail)}) on conflict do nothing')
    have = sql(f'select id from auth.users where email = {lit(mail)}')
    body = {'email': mail, 'email_confirm': True, **({'password': pw} if pw else {})}
    if not have: http('POST', DB + '/auth/v1/admin/users', body, h)
    elif pw: http('PUT', f"{DB}/auth/v1/admin/users/{have[0]['id']}", body, h)
    sql(f'update public.profiles set is_admin = true where lower(email) = {lit(mail)}')
    print('admin on the test site,', 'password set' if pw else 'no password set by this run')


# ---------------------------------------------------------------- the site itself
def build():
    """{path: bytes}: the files the live site would get, turned into the test copy."""
    skip = ('scripts/', *(l.strip() for l in read('.vercelignore').splitlines() if l.strip()))
    names = subprocess.run(['git', 'ls-files', '-z'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\0')
    out = {}
    for n in names:
        if not n or n.startswith(skip) or not os.path.isfile(os.path.join(ROOT, n)): continue
        data = open(os.path.join(ROOT, n), 'rb').read()
        if n.endswith(('.js', '.html', '.json', '.webmanifest', '.css', '.txt', '.xml', '.svg')): data = to_test(data.decode('utf-8')).encode()
        out[n] = data
    v = json.loads(out['vercel.json'])
    v['redirects'] = [r for r in v['redirects'] if not any(h.get('value') == 'waysofwise.vercel.app' for h in r.get('has', []))]
    v['rewrites'] = [r for r in v['rewrites'] if not r['source'].startswith('/r2/')] + [{'source': '/film/:path*', 'destination': f'{DB}/storage/v1/object/public/film/film.mp4'}]
    v['git'] = {'deploymentEnabled': {'**': False, BRANCH: True}}
    del v['ignoreCommand']   # each copy put there is meant to be built, and its scripts/ are left out
    v['headers'][0]['headers'].append({'key': 'X-Robots-Tag', 'value': 'noindex, nofollow'})
    out['vercel.json'] = json.dumps(v, indent=2).encode()
    m = json.loads(out['manifest.webmanifest']); m['name'], m['short_name'] = 'TEST ' + m['name'], 'TEST Wise'
    out['manifest.webmanifest'] = json.dumps(m, indent=2).encode()
    out['config.js'] += read('production/tools/test_site/badge.js').encode()
    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    ver = out['api/version.js'].decode()
    if ver.count('process.env.VERCEL_GIT_COMMIT_SHA') != 1: raise SystemExit('api/version.js changed how it knows its commit: update build()')
    out['api/version.js'] = ver.replace('process.env.VERCEL_GIT_COMMIT_SHA', repr(commit)).encode()
    out['test-mail.html'] = read('production/tools/test_site/test-mail.html').encode()
    for n, d in out.items():
        if any(x.encode() in d for x in (LIVE_REF, LIVE_KEY, LIVE + '/', LIVE + "'", LIVE + '"')): raise SystemExit(f'{n} still points at the live site')
    for n in ('config.js', 'lib/shared.js', 'vercel.json'):
        if REF.encode() not in out[n]: raise SystemExit(f'{n} does not point at the test database')
    return out


def copy(to):
    """The folder is made the test copy: files that are no longer part of it go, .git stays."""
    files = build(); to = os.path.realpath(to)
    if to == os.path.realpath(ROOT): raise SystemExit('that is this checkout itself')
    for d, dirs, names in os.walk(to):
        dirs[:] = [x for x in dirs if x != '.git']
        for n in names:
            if n != '.git' and os.path.relpath(os.path.join(d, n), to) not in files: os.remove(os.path.join(d, n))
    for n, data in files.items():
        f = os.path.join(to, n); os.makedirs(os.path.dirname(f), exist_ok=True)
        with open(f, 'wb') as o: o.write(data)
    print(f'{len(files)} files in {to}')


def applied():
    have = http('POST', DB + '/rest/v1/rpc/test_site_files', {}, {'apikey': KEY})
    late = [n for n, t in db_files() if have.get(n) != hashlib.sha256(t.encode()).hexdigest()]
    if late: raise SystemExit('the test database does not have ' + ', '.join(late) + ' as in this version. From a Claude session: python3 production/tools/test_site.py db')
    print('the test database has every SQL file of this version')


def vercel(method, path, body=None, headers=None):
    return http(method, f'https://api.vercel.com{path}{"&" if "?" in path else "?"}teamId={TEAM}', body, headers)


def deploy():
    files = build(); refs = [{'file': n, 'sha': hashlib.sha1(d).hexdigest(), 'size': len(d)} for n, d in files.items()]
    env = vercel('GET', f'/v9/projects/{PROJECT}/env')['envs']
    if any(e['key'].startswith(('R2_', 'SMTP_')) for e in env): raise SystemExit('the test project holds a storage or mail key: remove it first')
    if not any(e['key'] == 'PUBLIC_VIDEO_BASE' for e in env):
        vercel('POST', f'/v10/projects/{PROJECT}/env', {'key': 'PUBLIC_VIDEO_BASE', 'value': SITE + '/film/', 'type': 'plain', 'target': ['production']})
    # the last deployment's files are already at Vercel: ask what is missing by trying, then send only that
    git = lambda *a: subprocess.run(['git', *a], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    branch = [git('branch', '--show-current') or 'detached', git('log', '-1', '--format=%h')]
    body = {'name': PROJECT, 'project': PROJECT, 'target': 'production', 'files': refs, 'meta': {'from': ' '.join(branch)}, 'projectSettings': {'framework': None}}
    r = http('POST', f'https://api.vercel.com/v13/deployments?teamId={TEAM}', body, ok=(200, 201, 400))
    if (r.get('error') or {}).get('code') == 'missing_files':
        by = {hashlib.sha1(d).hexdigest(): d for d in files.values()}; want = r['error']['missing']
        print(f'sending {len(want)} of {len(by)} files')
        with cf.ThreadPoolExecutor(12) as ex:
            list(ex.map(lambda s: vercel('POST', '/v2/files', by[s], {'x-vercel-digest': s, 'Content-Type': 'application/octet-stream'}), want))
        r = http('POST', f'https://api.vercel.com/v13/deployments?teamId={TEAM}', body)
    if r.get('error'): raise SystemExit(json.dumps(r['error'])[:600])
    while r['readyState'] not in ('READY', 'ERROR', 'CANCELED'):
        time.sleep(3); r = vercel('GET', '/v13/deployments/' + r['id'])
    print('deploy', r['readyState'], r.get('errorMessage') or '', SITE)
    if r['readyState'] != 'READY': raise SystemExit(1)


def check():
    bad = []
    def want(name, good):
        print('ok  ' if good else 'BAD ', name)
        if not good: bad.append(name)
    cfg = http('GET', SITE + '/config.js').decode()
    want('pages use the test database only', REF in cfg and LIVE_REF not in cfg)
    want('server reaches the test database', isinstance(http('GET', SITE + '/api/paywall?fresh=1'), dict))
    names = {e['key'] for e in vercel('GET', f'/v9/projects/{PROJECT}/env')['envs']}
    want('no storage, mail or database key on the test server', names <= {'PUBLIC_VIDEO_BASE'})
    want('no SQL points at the live site', sql(f"select count(*)::int n from pg_proc p join pg_namespace s on s.oid = p.pronamespace where s.nspname = 'public' and p.prosrc like '%{LIVE_REF}%'")[0]['n'] == 0)
    fn = http('GET', API + '/functions/send-email/body')
    want('send-email cannot send', b'test_mailbox' in fn and b'npm:nodemailer' not in fn) if isinstance(fn, bytes) and b'claim_welcome' in fn else print('--   send-email: packed, not readable here')
    a = http('GET', API + '/config/auth')
    want("Supabase's own mail is off", a['hook_send_email_enabled'] is True and REF in a['hook_send_email_uri'] and not a.get('smtp_host'))
    live = re.search(r"insert into public\.admin_emails values \('([^']+)'", read('supabase', 'setup.sql')).group(1)
    want('the live admin list was not copied', sql(f'select count(*)::int n from public.admin_emails where email = {lit(live)}')[0]['n'] == 0)
    if bad: raise SystemExit(1)


def selftest():
    f = build(); send_email_source(); s = db_files()
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, 'gone.html'), 'w').close(); copy(d)
        assert not os.path.exists(os.path.join(d, 'gone.html')) and os.path.isfile(os.path.join(d, 'api/version.js'))
    assert not any(LIVE_REF in t or 'luvchakra' in t for _, t in s)
    print(f'test_site: {len(f)} files, {len(s)} SQL files and send-email all point at the test site')


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'seed' and len(sys.argv) == 3: seed(sys.argv[2])
    elif cmd == 'admin' and len(sys.argv) == 3: admin(sys.argv[2])
    elif cmd == 'copy' and len(sys.argv) == 3: copy(sys.argv[2])
    elif cmd in ('db', 'server', 'deploy', 'applied', 'check', 'selftest'): globals()[cmd]()
    else: raise SystemExit(__doc__)
