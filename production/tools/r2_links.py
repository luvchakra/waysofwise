#!/usr/bin/env python3
"""Moves video files between R2 and a cloud session without putting them in git (the founder, 2026-12-24).

The R2 keys live only in GitHub Actions. A session asks for links by pushing a branch links/<name> with
  links/cert.pem      made by "keygen" (public half only; the private key stays in the session)
  links/request.txt   one per line:  get phone/num11.mp4   or   put rerender/vedas/s5e01.mp4
"R2 links" (.github/workflows/r2-links.yml) commits links/links.cms back: 12-hour links that only the session's private
key can open, so nobody reading the repository can use them. "put" is limited to rerender/ and phone/, never a live file.

  python3 production/tools/r2_links.py keygen DIR                      in the session: DIR/key.pem (keep) and DIR/cert.pem
  python3 production/tools/r2_links.py fetch DIR links/links.cms OUT   download every "get" into OUT/<key>
  python3 production/tools/r2_links.py send DIR links/links.cms SRC    upload SRC/<key> for every "put"
  python3 production/tools/r2_links.py make CERT REQUEST OUT.cms       in Actions (needs the R2 secrets)
"""
import datetime, hashlib, hmac, json, os, re, subprocess, sys
from urllib.parse import quote

KEY = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_./-]*\.(mp4|m4a|jpg|webp|json|tar)$')
HOURS = 12


def presign(method, key, now=None):
    acc, kid, sec = (os.environ[k] for k in ('R2_ACCOUNT_ID', 'AWS_ACCESS_KEY_ID', 'AWS_SECRET_ACCESS_KEY'))
    host, now = f'{acc}.r2.cloudflarestorage.com', now or datetime.datetime.now(datetime.timezone.utc)
    stamp, scope = now.strftime('%Y%m%dT%H%M%SZ'), now.strftime('%Y%m%d') + '/auto/s3/aws4_request'
    path = '/' + quote(os.environ.get('R2_BUCKET', 'waysofwise-media-apac') + '/' + key)
    q = {'X-Amz-Algorithm': 'AWS4-HMAC-SHA256', 'X-Amz-Credential': f'{kid}/{scope}', 'X-Amz-Date': stamp,
         'X-Amz-Expires': str(HOURS * 3600), 'X-Amz-SignedHeaders': 'host'}
    qs = '&'.join(f'{quote(k, safe="")}={quote(v, safe="")}' for k, v in sorted(q.items()))
    canon = '\n'.join([method, path, qs, f'host:{host}\n', 'host', 'UNSIGNED-PAYLOAD'])
    text = '\n'.join(['AWS4-HMAC-SHA256', stamp, scope, hashlib.sha256(canon.encode()).hexdigest()])
    k = ('AWS4' + sec).encode()
    for part in scope.split('/'):
        k = hmac.new(k, part.encode(), hashlib.sha256).digest()
    return f'https://{host}{path}?{qs}&X-Amz-Signature={hmac.new(k, text.encode(), hashlib.sha256).hexdigest()}'


def parse(text):
    rows = []
    for line in text.splitlines():
        line = line.split('#')[0].strip()
        if not line:
            continue
        op, _, key = line.partition(' ')
        key = key.strip()
        if op not in ('get', 'put') or not KEY.match(key) or '..' in key:
            sys.exit(f'bad request line: {line}')
        if op == 'put' and not key.startswith(('rerender/', 'phone/')):
            sys.exit(f'put is only for rerender/ and phone/, not {key}')
        rows.append((op, key))
    return rows or sys.exit('nothing asked for')


def opened(d, cms):
    out = subprocess.run(['openssl', 'cms', '-decrypt', '-binary', '-inform', 'PEM', '-in', cms, '-inkey', f'{d}/key.pem', '-recip', f'{d}/cert.pem'],
                         check=True, capture_output=True).stdout
    return json.loads(out)


def main(a):
    if len(a) == 2 and a[0] == 'keygen':
        os.makedirs(a[1], mode=0o700, exist_ok=True)
        subprocess.run(['openssl', 'req', '-x509', '-newkey', 'rsa:3072', '-nodes', '-days', '30', '-subj', '/CN=session',
                        '-keyout', f'{a[1]}/key.pem', '-out', f'{a[1]}/cert.pem'], check=True, stderr=subprocess.DEVNULL)
        print(f'commit {a[1]}/cert.pem, never key.pem')
    elif len(a) == 4 and a[0] == 'make':
        rows = [{'op': op, 'key': key, 'url': presign(op.upper(), key)} for op, key in parse(open(a[2]).read())]
        subprocess.run(['openssl', 'cms', '-encrypt', '-binary', '-aes256', '-outform', 'PEM', '-out', a[3], a[1]],
                       input=json.dumps(rows).encode(), check=True)
        print(f'{len(rows)} link(s), sealed')
    elif len(a) == 4 and a[0] in ('fetch', 'send'):
        want = 'get' if a[0] == 'fetch' else 'put'
        for r in opened(a[1], a[2]):
            if r['op'] != want:
                continue
            f = os.path.join(a[3], r['key'])
            if want == 'get':
                os.makedirs(os.path.dirname(f), exist_ok=True)
            subprocess.run(['curl', '-sSf', '--retry', '3', *(['-o', f] if want == 'get' else ['-T', f]), r['url']], check=True)
            print(a[0], r['key'], os.path.getsize(f), 'bytes')
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
