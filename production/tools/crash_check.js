/* Checks the crash alerts (config.js in the browser, lib/alert.js on the server): real problems are reported, everyday
   noise isn't, and a report never changes what the viewer gets. Runs on every PR (.github/workflows/release-checks.yml); no network.
     node production/tools/crash_check.js */
const fs = require('fs'), path = require('path'), vm = require('vm'), root = path.join(__dirname, '..', '..');
let bad = 0, n = 0; const is = (what, got, want) => { n++; if (got !== want){ bad++; console.error(`FAIL ${what}: got ${got}, want ${want}`); } };

/* ---- browser: the crash alert part of config.js ---- */
const cfg = fs.readFileSync(path.join(root, 'config.js'), 'utf8');
const part = cfg.slice(cfg.indexOf('/* Crash alerts:'), cfg.indexOf('/* Sign-in state shared'));
function page({host = 'waysofwise.com', webdriver = false, onLine = true} = {}){
  const on = {}, sent = [], w = {WOTW: {SUPABASE_URL: 'https://db'}, addEventListener: (k, f) => { on[k] = f; }};
  vm.runInNewContext(part, {window: w, document: {}, location: {hostname: host, origin: 'https://' + host, pathname: '/season'},
    navigator: {webdriver, onLine, userAgent: 'Test'}, fetch: (u, o) => { sent.push(JSON.parse(o.body)); return Promise.resolve(); }});
  const own = 'at x (https://waysofwise.com/season:9:1)';
  return {sent, err: (message, o = {}) => on.error && on.error({message, filename: o.file ?? 'https://waysofwise.com/season', lineno: 9, error: {name: o.name || 'TypeError', stack: o.stack ?? own}}),
    rej: r => on.unhandledrejection && on.unhandledrejection({reason: r}), own};
}
const count = (o, f) => { const p = page(o); f(p); return p.sent.length; };
{
  const p = page(); p.err('TypeError: a is undefined');
  is('a broken script is reported', p.sent.length, 1); is('with the page, without its ?query', p.sent[0] && p.sent[0].page, '/season');
  p.err('TypeError: a is undefined'); is('the same one only once', p.sent.length, 1);
  for (let i = 0; i < 9; i++) p.err('other ' + i); is('at most 3 per page', p.sent.length, 3);
}
is('a rejected promise is reported', count({}, p => p.rej({name: 'TypeError', message: 'x', stack: p.own})), 1);
is('a lost connection is not', count({}, p => p.rej({name: 'TypeError', message: 'Failed to fetch', stack: p.own})), 0);
is('blocked autoplay is not', count({}, p => p.rej({name: 'NotAllowedError', message: 'play()', stack: p.own})), 0);
is('a browser extension is not', count({}, p => p.err('x', {file: 'chrome-extension://abc/a.js', stack: 'at chrome-extension://abc/a.js'})), 0);
is('another site\'s script is not', count({}, p => p.err('Script error.', {file: '', stack: ''})), 0);
is('nothing offline', count({onLine: false}, p => p.err('x')), 0);
is('nothing from a test copy', count({host: 'localhost'}, p => p.err('x')), 0);
is('nothing from a robot browser', count({webdriver: true}, p => p.err('x')), 0);

/* ---- server: guard() ---- */
const {guard} = require(path.join(root, 'lib/alert.js'));
let calls = [], down = false;
global.fetch = async (u, o) => { calls.push(JSON.parse(o.body)); if (down) throw new Error('down'); return {ok: true}; };
console.error = (e => (...a) => /^FAIL/.test(a[0]) && e(...a))(console.error);
const run = async (name, h) => { const r = {n: 0, headersSent: false, setHeader(){}, status(c){ this.code = c; return this; }, json(b){ this.n++; this.body = b; return this; }, send(b){ return this.json(b); }, end(){ return this; }};
  calls = []; await guard(name, h)({query: {}, headers: {}}, r); return r; };
(async () => {
  process.env.VERCEL_ENV = 'production';
  let r = await run('a', async (q, s) => s.status(200).json({ok: 1})); is('a good answer', r.code + '/' + r.n + '/' + calls.length, '200/1/0');
  r = await run('b', async (q, s) => s.status(404).json({error: 'x'})); is('404 is no crash', r.code + '/' + calls.length, '404/0');
  r = await run('c', async () => { throw new Error('boom'); }); is('a crash: 500 and one report', r.code + '/' + r.n + '/' + calls.length, '500/1/1'); is('it says where', calls[0].place + ' ' + calls[0].message, '/api/c boom');
  r = await run('c', async () => { throw new Error('boom'); }); is('the same crash again: no second report', r.code + '/' + calls.length, '500/0');
  r = await run('d', async (q, s) => s.status(503).json({error: 'storage'})); is('answering 503 is reported, and still answered once', r.code + '/' + r.n + '/' + calls.length + '/' + r.body.error, '503/1/1/storage');
  down = true; r = await run('e', async (q, s) => s.status(502).send('no')); is('the answer goes out when the report fails', r.code + '/' + r.n + '/' + r.body, '502/1/no'); down = false;
  process.env.VERCEL_ENV = ''; r = await run('f', async () => { throw new Error('x'); }); is('nothing sent off the live site', r.code + '/' + calls.length, '500/0');
  for (const f of fs.readdirSync(path.join(root, 'api'))) is(`api/${f} is guarded`, new RegExp(`guard\\('${f.slice(0, -3)}',`).test(fs.readFileSync(path.join(root, 'api', f), 'utf8')), true);
  console.log(bad ? `${bad} of ${n} checks failed` : `all ${n} checks passed`); process.exit(bad ? 1 : 0);
})();
