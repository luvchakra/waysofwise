/* A throwaway copy of the whole site on this machine, for check.js. Free, no accounts, no keys of ours:
     - Supabase's own sign-in server (GoTrue) and database API (PostgREST), in containers, on an empty Postgres built from
       supabase/*.sql. Same sign-in version and settings as the live project (read 2026-12-24; see GOTRUE below).
     - the site's pages, its api/ functions, and the send-email function, run from this repo's files, with vercel.json's
       rewrites and headers (so the Content-Security-Policy counts too).
     - a mailbox that keeps every email instead of sending it, and one short test film in place of every video.
   It answers under the site's real addresses, but only inside the test browser (every host name there leads to this
   machine) and inside this process (fetch is replaced below). Nothing can reach the live site, database or storage. */
const fs = require('fs'), os = require('os'), path = require('path'), net = require('net'), http = require('http'), https = require('https'), crypto = require('crypto');
const {execFileSync, spawnSync} = require('child_process'), {createRequire, stripTypeScriptTypes} = require('module'), {pathToFileURL} = require('url');
const ROOT = path.join(__dirname, '..', '..', '..'), read = f => fs.readFileSync(path.join(ROOT, f), 'utf8');
const SITE = 'waysofwise.com', cfg = read('config.js'), SB = /SUPABASE_URL: 'https:\/\/([^']+)'/.exec(cfg)[1], ANON = /SUPABASE_KEY: '([^']+)'/.exec(cfg)[1], R2 = 'test.r2.cloudflarestorage.com';
// [Docker Hub, the same image on Amazon's public registry]. GoTrue: keep to the live version, shown at <SUPABASE_URL>/auth/v1/health
const IMAGES = {
  db: ['postgres:17', 'public.ecr.aws/docker/library/postgres:17'],
  auth: ['supabase/gotrue:v2.200.0', 'public.ecr.aws/supabase/gotrue:v2.200.0'],
  rest: ['postgrest/postgrest:v14.1', 'public.ecr.aws/supabase/postgrest:v14.1']
};
const TYPES = {html: 'text/html; charset=utf-8', js: 'text/javascript', mjs: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml', webp: 'image/webp', png: 'image/png', jpg: 'image/jpeg', ico: 'image/x-icon', woff2: 'font/woff2', webm: 'video/webm', webmanifest: 'application/manifest+json'};
const sleep = ms => new Promise(r => setTimeout(r, ms));
const freePort = () => new Promise(ok => { const s = net.createServer().listen(0, '127.0.0.1', () => { const p = s.address().port; s.close(() => ok(p)); }); });
const docker = (args, input) => execFileSync('docker', args, {input, encoding: 'utf8', stdio: ['pipe', 'pipe', 'pipe'], maxBuffer: 1e8});
function image(names){
  for (const n of names) if (spawnSync('docker', ['image', 'inspect', n]).status === 0) return n;
  for (let i = 0; i < 3; i++) for (const n of names) if (spawnSync('docker', ['pull', '-q', n]).status === 0) return n;
  throw new Error('could not get the image ' + names[0]);
}

async function start(){
  const tag = 'wotw-journeys-' + process.pid, tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'wotw-journeys-')), names = [], servers = [];
  const stop = () => { for (const s of servers) s.close(); if (names.length) spawnSync('docker', ['rm', '-f', ...names]); fs.rmSync(tmp, {recursive: true, force: true}); };
  try { return await build(); } catch(e){ stop(); throw e; }

  async function build(){
    const [DB, AUTH, REST, PLAIN, TLS, SMTP] = await Promise.all([1, 2, 3, 4, 5, 6].map(freePort));
    // sockets of their own on 127.0.0.1 only: nothing is open to the network
    const run = (what, img, env, cmd = []) => { const n = `${tag}-${what}`; names.push(n); docker(['run', '-d', '--name', n, '--network', 'host', ...Object.entries(env).flatMap(([k, v]) => ['-e', `${k}=${v}`]), img, ...cmd]); return n; };
    const waitFor = async (what, f) => { for (let i = 0; i < 120; i++){ try { if (await f()) return; } catch(e){} await sleep(500); } let log = ''; try { log = spawnSync('docker', ['logs', '--tail', '20', `${tag}-${what}`], {encoding: 'utf8'}); log = log.stdout + log.stderr; } catch(e){} throw new Error(`${what} did not start\n${log}`); };

    /* ---- database ---- */
    const db = run('db', image(IMAGES.db), {POSTGRES_USER: 'supabase_admin', POSTGRES_DB: 'wotw', POSTGRES_HOST_AUTH_METHOD: 'trust'}, ['-p', String(DB), '-c', 'listen_addresses=127.0.0.1', '-c', 'fsync=off']);
    const psql = (q, user = 'supabase_admin') => docker(['exec', '-i', db, 'psql', '-X', '-q', '-t', '-A', '-v', 'ON_ERROR_STOP=1', '-h', '127.0.0.1', '-p', String(DB), '-U', user, '-d', 'wotw', '-f', '-'], q).trim();
    await waitFor('db', () => psql('select 1') === '1');
    const stand = read('supabase/tests/stand_in.sql'), noAuth = stand.replace(/-- SIGN-IN BEGIN[\s\S]*?-- SIGN-IN END\n/, '');
    if (noAuth === stand) throw new Error('stand_in.sql lost its SIGN-IN marker lines');
    psql(noAuth + `
      create role supabase_auth_admin login createrole noinherit; alter role supabase_auth_admin set search_path = auth;
      create role authenticator login noinherit; grant anon, authenticated, service_role to authenticator;
      create schema auth authorization supabase_auth_admin; grant usage on schema auth to postgres, anon, authenticated, service_role;`);

    /* ---- sign-in server: its own tables first, then ours ---- */
    // signing keys like the live project's (ES256, public half at /.well-known/jwks.json), made up for this run
    const kid = crypto.randomUUID(), {privateKey} = crypto.generateKeyPairSync('ec', {namedCurve: 'P-256'}), priv = {...privateKey.export({format: 'jwk'}), kid, alg: 'ES256', use: 'sig', ext: true}, {d, ...pub} = priv;
    const b64 = x => Buffer.from(JSON.stringify(x)).toString('base64url');
    const sign = body => { const h = `${b64({alg: 'ES256', typ: 'JWT', kid})}.${b64(body)}`; return `${h}.${crypto.sign('sha256', Buffer.from(h), {key: privateKey, dsaEncoding: 'ieee-p1363'}).toString('base64url')}`; };
    const now = Math.floor(Date.now() / 1000), SERVICE = sign({role: 'service_role', aud: 'authenticated', iss: 'supabase', iat: now, exp: now + 7200});
    const HOOK = 'v1,whsec_' + crypto.randomBytes(32).toString('base64');
    const GOTRUE = {
      GOTRUE_API_HOST: '127.0.0.1', PORT: AUTH, GOTRUE_DB_DRIVER: 'postgres', DATABASE_URL: `postgres://supabase_auth_admin@127.0.0.1:${DB}/wotw`, GOTRUE_DB_NAMESPACE: 'auth',
      API_EXTERNAL_URL: `https://${SB}/auth/v1`, GOTRUE_LOG_LEVEL: 'warn',
      GOTRUE_JWT_SECRET: crypto.randomBytes(32).toString('hex'), GOTRUE_JWT_KEYS: JSON.stringify([{...priv, key_ops: ['sign', 'verify']}]), GOTRUE_JWT_AUD: 'authenticated', GOTRUE_JWT_DEFAULT_GROUP_NAME: 'authenticated', GOTRUE_JWT_ADMIN_ROLES: 'service_role',
      // the live project's settings (Management API, config/auth)
      GOTRUE_SITE_URL: `https://${SITE}`, GOTRUE_URI_ALLOW_LIST: `https://${SITE}/**`, GOTRUE_JWT_EXP: 3600, GOTRUE_DISABLE_SIGNUP: false, GOTRUE_EXTERNAL_EMAIL_ENABLED: true, GOTRUE_EXTERNAL_ANONYMOUS_USERS_ENABLED: false,
      GOTRUE_MAILER_AUTOCONFIRM: false, GOTRUE_MAILER_OTP_EXP: 3600, GOTRUE_MAILER_OTP_LENGTH: 8, GOTRUE_PASSWORD_MIN_LENGTH: 8, GOTRUE_SECURITY_REFRESH_TOKEN_ROTATION_ENABLED: true, GOTRUE_SECURITY_REFRESH_TOKEN_REUSE_INTERVAL: 10,
      GOTRUE_EXTERNAL_GOOGLE_ENABLED: true, GOTRUE_EXTERNAL_GOOGLE_CLIENT_ID: 'made-up', GOTRUE_EXTERNAL_GOOGLE_SECRET: 'made-up', GOTRUE_EXTERNAL_GOOGLE_REDIRECT_URI: `https://${SB}/auth/v1/callback`,
      GOTRUE_HOOK_SEND_EMAIL_ENABLED: true, GOTRUE_HOOK_SEND_EMAIL_URI: `http://127.0.0.1:${PLAIN}/functions/v1/send-email`, GOTRUE_HOOK_SEND_EMAIL_SECRETS: HOOK,
      // different on purpose: live waits 60 s between two emails to one person and sends at most 100 an hour
      GOTRUE_SMTP_MAX_FREQUENCY: '1ms', GOTRUE_RATE_LIMIT_EMAIL_SENT: 10000
    };
    const gotrue = image(IMAGES.auth);
    docker(['run', '--rm', '--network', 'host', ...Object.entries(GOTRUE).flatMap(([k, v]) => ['-e', `${k}=${v}`]), gotrue, 'auth', 'migrate']);
    psql('grant supabase_auth_admin to postgres;');   // Supabase lets postgres put triggers on the sign-in tables
    for (const f of ['setup.sql', ...fs.readdirSync(path.join(ROOT, 'supabase')).filter(f => /^\d{3}_.*\.sql$/.test(f)).sort()]) psql(read('supabase/' + f).replace(/^create extension if not exists pg_net .*$/m, ''), 'postgres');
    run('auth', gotrue, GOTRUE);
    run('rest', image(IMAGES.rest), {PGRST_DB_URI: `postgres://authenticator@127.0.0.1:${DB}/wotw`, PGRST_DB_SCHEMAS: 'public', PGRST_DB_ANON_ROLE: 'anon', PGRST_JWT_SECRET: JSON.stringify({keys: [{...pub, key_ops: ['verify']}]}), PGRST_SERVER_HOST: '127.0.0.1', PGRST_SERVER_PORT: REST});
    const realFetch = global.fetch;
    await waitFor('auth', async () => (await realFetch(`http://127.0.0.1:${AUTH}/health`)).ok);
    await waitFor('rest', async () => (await realFetch(`http://127.0.0.1:${REST}/rpc/feature_flags`, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: '{}'})).ok);

    /* ---- mailbox ---- */
    const mails = [], every = [];   // waiting to be read; all that ever arrived
    const smtp = net.createServer(s => {
      let buf = '', data = false, m = {to: []}, login = 0; const say = t => s.write(t + '\r\n'); say('220 test mailbox');
      s.on('error', () => {}); s.on('data', x => {
        buf += x.toString('latin1');
        for (;;){
          if (data){ const i = buf.indexOf('\r\n.\r\n'); if (i < 0) return; m = {...m, ...parseMail(buf.slice(0, i).replace(/^\.\./gm, '.'))}; mails.push(m); every.push(m); buf = buf.slice(i + 5); data = false; m = {to: []}; say('250 kept'); continue; }
          const i = buf.indexOf('\r\n'); if (i < 0) return; const l = buf.slice(0, i); buf = buf.slice(i + 2);
          if (login){ say(--login ? '334 UGFzc3dvcmQ6' : '235 ok'); continue; }
          if (/^EHLO/i.test(l)) say('250-test\r\n250 AUTH PLAIN LOGIN'); else if (/^AUTH PLAIN/i.test(l)) say('235 ok'); else if (/^AUTH LOGIN/i.test(l)){ login = 2; say('334 VXNlcm5hbWU6'); }
          else if (/^RCPT TO:<([^>]+)>/i.test(l)){ m.to.push(/<([^>]+)>/.exec(l)[1].toLowerCase()); say('250 ok'); } else if (/^DATA/i.test(l)){ data = true; say('354 go on'); } else if (/^QUIT/i.test(l)){ say('221 bye'); s.end(); } else say('250 ok');
        }
      });
    });
    await new Promise(ok => smtp.listen(SMTP, '127.0.0.1', ok)); servers.push(smtp);

    /* ---- the send-email function, from its own file: only its two imports are pointed at this machine's copies ---- */
    const vars = {SUPABASE_URL: `https://${SB}`, SUPABASE_SERVICE_ROLE_KEY: SERVICE, SUPABASE_ANON_KEY: ANON}, req = createRequire(path.join(ROOT, 'x.js'));
    const edge = {}; let loading = ''; global.Deno = {env: {get: k => vars[k]}, serve: f => { edge[loading] = f; }}; global.EdgeRuntime = {waitUntil: p => { p.catch(e => console.error('send-email:', e)); }};
    global.supabaseLibrary = new Function(read('vendor/supabase.js') + ';return supabase')();
    let src = stripTypeScriptTypes(read('supabase/functions/send-email/index.ts'));
    src = src.replace(/"npm:nodemailer@[^"]+"/, () => JSON.stringify(pathToFileURL(req.resolve('nodemailer')).href)).replace(/import \{ createClient \} from "jsr:@supabase\/supabase-js@2";/, 'const { createClient } = globalThis.supabaseLibrary;');
    if (/from\s+"(npm|jsr|https?):/.test(src)) throw new Error('send-email has a new import: point it at a local copy in stack.js');
    fs.writeFileSync(path.join(tmp, 'send-email.mjs'), src);
    fs.writeFileSync(path.join(tmp, 'stats.mjs'), stripTypeScriptTypes(read('supabase/functions/stats/index.ts')));   // no imports

    /* ---- video storage: the same short film for every episode ---- */
    const film = path.join(tmp, 'film.webm'), played = [];
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc=size=180x320:rate=10:duration=120', '-f', 'lavfi', '-i', 'sine=frequency=220:duration=120', '-c:v', 'libvpx', '-deadline', 'realtime', '-b:v', '100k', '-g', '10', '-c:a', 'libopus', film]);

    /* ---- one server for every address ---- */
    const outside = [], vercel = JSON.parse(read('vercel.json')), HEAD = vercel.headers.find(h => h.source === '/(.*)').headers;
    const CORS = {'access-control-allow-origin': '*', 'access-control-allow-headers': '*, authorization, apikey, content-type, x-client-info, x-supabase-api-version', 'access-control-allow-methods': 'GET, POST, PUT, PATCH, DELETE, OPTIONS', 'access-control-expose-headers': '*'};
    const body = r => new Promise((ok, no) => { const c = []; r.on('data', x => c.push(x)).on('end', () => ok(Buffer.concat(c))).on('error', no); });
    function file(q, r, f, extra = {}){
      const size = fs.statSync(f).size, m = /bytes=(\d+)-(\d*)/.exec(q.headers.range || ''), a = m ? +m[1] : 0, z = m && m[2] ? Math.min(+m[2], size - 1) : size - 1;
      r.writeHead(m ? 206 : 200, {'Content-Type': TYPES[path.extname(f).slice(1)] || 'application/octet-stream', 'Accept-Ranges': 'bytes', 'Content-Length': z - a + 1, 'Cache-Control': 'no-store', ...(m ? {'Content-Range': `bytes ${a}-${z}/${size}`} : {}), ...extra});
      if (q.method === 'HEAD') return r.end(); fs.createReadStream(f, {start: a, end: z}).pipe(r);
    }
    async function site(q, r, u){
      let p = path.posix.normalize(decodeURIComponent(u.pathname)); const query = Object.fromEntries(u.searchParams);
      for (const h of HEAD) r.setHeader(h.key, h.value);
      const e = /^\/e\/([^/]+)$/.exec(p); if (e){ p = '/api/e'; query.id = e[1]; }
      if (p.startsWith('/r2/')) return storage(q, r, u);
      if (/^\/api\/[a-z]+$/.test(p) && fs.existsSync(path.join(ROOT, p + '.js'))){
        const raw = await body(q); q.query = query; q.body = raw.length ? raw.toString() : undefined; if (/json/.test(q.headers['content-type'] || '')) try { q.body = JSON.parse(q.body); } catch(e){}
        r.status = c => { r.statusCode = c; return r; }; r.json = j => { r.setHeader('Content-Type', 'application/json'); r.end(JSON.stringify(j)); };
        return require(path.join(ROOT, p + '.js'))(q, r);
      }
      if (p === '/') p = '/index'; if (!path.extname(p)) p += '.html';
      const f = path.join(ROOT, p); if (!f.startsWith(ROOT + path.sep) || /^\/(supabase|production|docs|\.)/.test(p) || !fs.existsSync(f)){ r.writeHead(404); return r.end('not found'); }
      file(q, r, f);
    }
    function storage(q, r, u){
      if (!u.searchParams.get('X-Amz-Signature')){ r.writeHead(403); return r.end(); }
      const key = u.pathname.replace(/^\/r2\//, '/').replace(/^\/videos\//, '');
      if (!/\.(mp4|m4a)$/.test(key)){ r.writeHead(404); return r.end(); }   // no adaptive-streaming copies here: the player falls back to the whole file
      if (q.method === 'GET') played.push(key); file(q, r, film, {'Access-Control-Allow-Origin': '*', 'Content-Type': 'video/webm'});
    }
    async function supabase(q, r, u){
      if (q.method === 'OPTIONS'){ r.writeHead(204, CORS); return r.end(); }
      const say = (c, j) => { r.writeHead(c, {...CORS, 'Content-Type': 'application/json'}); r.end(JSON.stringify(j)); }, m = /^\/(auth|rest|functions)\/v1(\/.*)$/.exec(u.pathname); if (!m) return say(404, {});
      const raw = await body(q), headers = {...q.headers};
      if (m[1] === 'functions'){
        const f = edge[m[2].slice(1)]; if (!f) return say(404, {});
        const a = await f(new Request(`https://${SB}${u.pathname}`, {method: q.method, headers: Object.entries(headers).filter(([k]) => !/^(host|connection|content-length|transfer-encoding|expect)$/.test(k)), body: raw.length ? raw : undefined}));
        r.writeHead(a.status, {...CORS, 'Content-Type': 'application/json'}); return r.end(await a.text());
      }
      // Google's own page can't be part of this: "Google" says yes at once, as a person called Gita, and comes back the same way
      if (m[2] === '/authorize' && u.searchParams.get('provider') === 'google'){
        const a = await (await admin('/admin/generate_link', {type: 'magiclink', email: 'gita@example.test', redirect_to: u.searchParams.get('redirect_to')})).json();
        r.writeHead(302, {Location: a.action_link.replace(/^https:\/\/[^/]+(\/auth\/v1)?/, `https://${SB}/auth/v1`)}); return r.end();
      }
      const open = m[1] === 'auth' && /^\/(verify|callback|authorize|\.well-known\/.*)$/.test(m[2]);
      if (!open && !headers.apikey) return say(401, {message: 'No API key found in request'});
      if (headers.authorization === 'Bearer ' + ANON) delete headers.authorization;   // Supabase's gateway: the public key alone means "signed out"
      for (const k of ['host', 'connection', 'apikey', 'accept-encoding']) delete headers[k];
      const up = http.request({host: '127.0.0.1', port: m[1] === 'auth' ? AUTH : REST, path: m[2] + u.search, method: q.method, headers: {...headers, 'content-length': raw.length}}, a => {
        const h = Object.fromEntries(Object.entries(a.headers).filter(([k]) => !k.startsWith('access-control-'))); r.writeHead(a.statusCode, {...h, ...CORS}); a.pipe(r);
      }); up.on('error', () => say(502, {})); up.end(raw);
    }
    const admin = (p, j, method = 'POST') => realFetch(`http://127.0.0.1:${AUTH}${p}`, {method, headers: {Authorization: 'Bearer ' + SERVICE, 'Content-Type': 'application/json'}, body: j && JSON.stringify(j)});
    /* ---- the WonderApps portal, which says who gets the owner's emails ---- */
    const portal = {calls: [], answer: null};   // answer(message) -> [status, body], or null for no answer at all
    async function wonderapps(q, r, u){
      const j = JSON.parse(await body(q)); portal.calls.push({path: u.pathname, key: q.headers.authorization, ...j});
      const a = portal.answer(j); if (a){ r.writeHead(a[0], {'Content-Type': 'application/json'}); r.end(JSON.stringify(a[1])); }
    }
    const answer = (q, r) => {
      const host = q.headers['x-test-host'] || (q.headers.host || '').split(':')[0], u = new URL(q.url, 'https://' + host); q.headers.host = host;
      const f = host === SITE ? site : host === SB || host === '127.0.0.1' ? supabase : host === R2 ? storage : host === 'wonderapps.biz' && portal.answer ? wonderapps : null;
      if (!f){ if (q.headers['x-test-host']) outside.push(host);   // the browser itself also tries Google for its own updates: check.js looks at what the pages ask for
        r.writeHead(502); return r.end(); }
      Promise.resolve(f(q, r, u)).catch(e => { console.error(`${q.method} ${u.pathname}:`, e); if (!r.headersSent) r.writeHead(500); r.end(); });
    };
    execFileSync('openssl', ['req', '-x509', '-newkey', 'ec', '-pkeyopt', 'ec_paramgen_curve:prime256v1', '-nodes', '-days', '2', '-subj', '/CN=test', '-keyout', path.join(tmp, 'k.pem'), '-out', path.join(tmp, 'c.pem')], {stdio: 'pipe'});
    const plain = http.createServer(answer), tls = https.createServer({key: fs.readFileSync(path.join(tmp, 'k.pem')), cert: fs.readFileSync(path.join(tmp, 'c.pem'))}, answer);
    await Promise.all([new Promise(ok => plain.listen(PLAIN, '127.0.0.1', ok)), new Promise(ok => tls.listen(TLS, '127.0.0.1', ok))]); servers.push(plain, tls);
    // everything the api/ functions and send-email fetch goes to the server above, whatever its address
    global.fetch = (x, opt) => { const q = new Request(x, opt), u = new URL(q.url), h = new Headers(q.headers); h.set('x-test-host', u.hostname); return realFetch(new Request(`http://127.0.0.1:${PLAIN}${u.pathname}${u.search}`, new Request(q, {headers: h}))); };
    Object.assign(process.env, {R2_ACCOUNT_ID: 'test', R2_ACCESS_KEY_ID: 'k', R2_SECRET_ACCESS_KEY: 's', R2_BUCKET: 'videos'}); for (const k of ['SUPABASE_URL', 'SUPABASE_KEY', 'SMTP_HOST', 'SMTP_USER', 'SMTP_PASSWORD', 'PUBLIC_VIDEO_BASE']) delete process.env[k];
    for (loading of ['send-email', 'stats']) await import(pathToFileURL(path.join(tmp, loading + '.mjs')).href);

    /* the database asks send-email for the welcome and new-user emails through pg_net; here those calls are written down
       (stand_in.sql) and handed over by this */
    async function pump(){
      const calls = psql(`with x as (delete from net.calls returning url, body) select coalesce(json_agg(x), '[]') from x`);
      for (const c of JSON.parse(calls)) await fetch(c.url, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(c.body)});
    }
    async function mail(to, subject, ms = 10000){   // the next email to this address; it is taken out of the mailbox
      for (const end = Date.now() + ms; ; await sleep(150)){
        await pump(); const i = mails.findIndex(m => m.to.includes(to) && subject.test(m.subject)); if (i >= 0) return mails.splice(i, 1)[0]; if (Date.now() > end) return null;
      }
    }
    return {stop, psql, admin, vars, portal, mail, mails, every, outside, hosts: [SITE, SB, R2], played, HOOK, SMTP, site: `https://${SITE}`, storageKey: `sb-${SB.split('.')[0]}-auth-token`,
      browser: {args: [`--host-resolver-rules=MAP * 127.0.0.1:${TLS}`, '--ignore-certificate-errors', '--no-proxy-server', '--autoplay-policy=no-user-gesture-required']}};
  }
}
function parseMail(raw){
  const cut = s => { const i = s.indexOf('\r\n\r\n'); return [s.slice(0, i).replace(/\r\n[ \t]+/g, ' '), s.slice(i + 4)]; }, h = (t, k) => (new RegExp(`^${k}:\\s*(.*)$`, 'im').exec(t) || [])[1] || '';
  const word = s => s.replace(/=\?utf-8\?([BQ])\?([^?]*)\?=\s?/gi, (_, e, t) => Buffer.from(e.toUpperCase() === 'B' ? Buffer.from(t, 'base64') : Buffer.from(t.replace(/_/g, ' ').replace(/=([0-9A-F]{2})/gi, (_, x) => String.fromCharCode(parseInt(x, 16))), 'latin1')).toString('utf8'));
  const text = (t, b) => { const e = h(t, 'Content-Transfer-Encoding').toLowerCase(); return (e === 'base64' ? Buffer.from(b, 'base64') : Buffer.from(e === 'quoted-printable' ? b.replace(/=\r\n/g, '').replace(/=([0-9A-F]{2})/gi, (_, x) => String.fromCharCode(parseInt(x, 16))) : b, 'latin1')).toString('utf8'); };
  const [top, rest] = cut(raw), edge = (/boundary="?([^";]+)"?/i.exec(h(top, 'Content-Type')) || [])[1], out = {subject: word(h(top, 'Subject')), html: '', text: '', pictures: 0};
  const parts = (rest, edge) => { for (const part of rest.split('--' + edge).slice(1, -1)) take(part.replace(/^\r\n/, '')); };   // an email with the logo inside has parts within parts
  const take = part => { const [t, b] = cut(part), type = h(t, 'Content-Type'), inner = (/boundary="?([^";]+)"?/i.exec(type) || [])[1]; if (inner) parts(b, inner); else if (/text\/html/i.test(t)) out.html = text(t, b); else if (/text\/plain/i.test(t)) out.text = text(t, b); else if (/image\//i.test(t)) out.pictures++; };
  if (edge) parts(rest, edge); else take(raw);
  out.links = [...out.html.matchAll(/href="([^"]+)"/g)].map(m => m[1].replace(/&amp;/g, '&')); return out;
}
module.exports = {start};
