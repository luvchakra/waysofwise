#!/usr/bin/env node
/* Password reset check: opens the real Account page the way a "choose a new password" email link does and fails when the
   new-password form doesn't show, or doesn't stay until the password is saved. The sign-in service is pretend, so it
   needs no account and never touches the live site.   node production/tools/reset_check.js   (needs Playwright) */
const fs = require('fs'), path = require('path'), http = require('http'), {chromium} = require('playwright');
const ROOT = path.join(__dirname, '..', '..'), TYPES = {html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml', webp: 'image/webp', png: 'image/png', woff2: 'font/woff2'};
const USER = {id: '00000000-0000-0000-0000-000000000000', aud: 'authenticated', email: 'reset@example.com', user_metadata: {display_name: 'Tara'}, identities: []};
const b64 = x => Buffer.from(JSON.stringify(x)).toString('base64url'), EXP = Math.floor(Date.now() / 1000) + 3600;
const JWT = `${b64({alg: 'HS256', typ: 'JWT'})}.${b64({sub: USER.id, email: USER.email, exp: EXP, role: 'authenticated'})}.sig`;
const LINK = type => `/account#access_token=${JWT}&expires_at=${EXP}&expires_in=3600&refresh_token=r&token_type=bearer&type=${type}`;
const REF = /SUPABASE_URL: 'https:\/\/([^.']+)\./.exec(fs.readFileSync(path.join(ROOT, 'config.js'), 'utf8'))[1];
const server = http.createServer((req, res) => {
  let p = path.posix.normalize(decodeURIComponent(new URL(req.url, 'http://localhost').pathname));
  if (p.startsWith('/api/')){ res.writeHead(200, {'Content-Type': 'application/json'}); return res.end('{}'); }
  if (p === '/') p = '/index'; if (!path.extname(p)) p += '.html';
  const f = path.join(ROOT, p); if (!f.startsWith(ROOT) || !fs.existsSync(f)){ res.writeHead(404); return res.end(); }
  res.writeHead(200, {'Content-Type': TYPES[path.extname(f).slice(1)] || 'application/octet-stream'});
  res.end(fs.readFileSync(f));
});
// the pretend sign-in service, at the real one's address so the page keeps the session under its real name
async function service(route, p){
  const q = route.request(), u = new URL(q.url()).pathname, headers = {'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': '*', 'Access-Control-Allow-Methods': '*'};
  if (q.method() === 'OPTIONS') return route.fulfill({status: 204, headers});
  if (u.endsWith('/auth/v1/user') && q.method() === 'PUT') p.saved = q.postDataJSON().password;
  const json = u.endsWith('/auth/v1/user') ? USER : u.endsWith('/settings') ? {external: {google: true, email: true}} : u.endsWith('my_account') ? {signed_in: true, email: USER.email} : u.endsWith('my_profile') ? {display_name: 'Tara'} : {};
  return route.fulfill({status: 200, headers, json});
}
server.listen(0, async () => {
  const O = `http://localhost:${server.address().port}`, b = await chromium.launch({executablePath: process.env.CHROMIUM || undefined}); let bad = 0;
  const ok = (name, v, more) => { if (!v) bad++; console.log(`${v ? 'ok  ' : 'FAIL'} ${name}${v ? '' : ' ' + JSON.stringify(more)}`); };
  const open = async (link, next, signedIn, asked = true) => {
    const c = await b.newContext({viewport: {width: 412, height: 800}, serviceWorkers: 'block'}), p = await c.newPage();
    p.errs = []; p.saved = ''; p.setDefaultTimeout(8000); await c.route(u => u.hostname.endsWith('.supabase.co'), r => service(r, p)); p.on('pageerror', e => p.errs.push(e.message));
    await p.goto(O + '/terms', {waitUntil: 'commit'});
    await p.evaluate(([n, s, k, a]) => {
      if (a) localStorage.setItem('wotw.asked', JSON.stringify({k: 'reset', e: a, t: Date.now()}));   // this browser asked for the email
      if (n) localStorage.setItem('wotw.next', JSON.stringify({u: n, t: Date.now()}));
      if (s) localStorage.setItem(k, JSON.stringify(s));
    }, [next, signedIn && {access_token: JWT, refresh_token: 'r', token_type: 'bearer', expires_in: 3600, expires_at: EXP, user: USER}, `sb-${REF}-auth-token`, asked && USER.email]);
    await p.goto(O + link, {waitUntil: 'commit'}); await p.waitForTimeout(2500); return p;
  };
  const at = p => { const u = new URL(p.url()); return u.pathname + u.search; }, form = async p => at(p) === '/account' && await p.isVisible('#rec') && !(await p.isVisible('#in')) && !(await p.isVisible('#out')) && !(await p.isVisible('#loading'));
  const resets = [['nothing remembered', '', false, '/'], ['Home remembered', '/', false, '/'], ['an episode page remembered', '/whisker?s=2', false, '/whisker?s=2'], ['Library remembered', '/library', false, '/'], ['already signed in', '/', true, '/']].map(async ([name, next, signedIn, lands]) => {
    const p = await open(LINK('recovery'), next, signedIn);
    ok(`${name}: the new-password form shows`, await form(p), p.url());
    if (await form(p)){
      // coming back from another app (a password manager) makes the sign-in library say SIGNED_IN again
      await p.fill('#npw', 'half'); await p.evaluate(() => document.dispatchEvent(new Event('visibilitychange'))); await p.waitForTimeout(700);
      ok(`${name}: the form stays, with what was typed`, await form(p) && await p.inputValue('#npw') === 'half', p.url());
      await p.click('#rf .go'); await p.waitForTimeout(200); ok(`${name}: a short password is refused`, !p.saved && await form(p), p.saved);
      await p.fill('#npw', 'new-pass-123'); await p.click('#rf .go'); await p.waitForTimeout(600);
      ok(`${name}: the password is saved and the page says so`, p.saved === 'new-pass-123' && await form(p) && /Saved/.test(await p.textContent('#rmsg')), p.saved);
      await p.waitForURL(u => u.pathname !== '/account', {timeout: 5000}).catch(() => {}); ok(`${name}: then on to ${lands}`, at(p) === lands, p.url());
    }
    ok(`${name}: no page errors`, !p.errs.length, p.errs); await p.context().close();
  });
  const magic = [['', '/'], ['/whisker?s=2', '/whisker?s=2']].map(async ([next, lands]) => {
    const p = await open(LINK('magiclink'), next); await p.waitForURL(u => u.pathname !== '/account', {timeout: 5000}).catch(() => {});
    ok(`a magic link still goes straight to ${lands}`, at(p) === lands, p.url()); await p.context().close();
  });
  const strange = [['magiclink', async p => at(p) === '/'], ['recovery', form]].map(async ([type, after]) => {   // opened in another browser, or sent by a stranger
    const p = await open(LINK(type), '/', false, false), stored = () => p.evaluate(k => !!localStorage.getItem(k), `sb-${REF}-auth-token`);
    ok(`a ${type} link nobody asked for here says whose account it is, and doesn't sign in`, await p.isVisible('#lnk') && (await p.textContent('#lnkwho')) === USER.email && !(await stored()), p.url());
    await p.click('#lnky'); await p.waitForTimeout(2500); ok(`${type}: after a yes it goes on`, await stored() && await after(p), p.url()); ok(`${type}: no page errors`, !p.errs.length, p.errs); await p.context().close();
  });
  await Promise.all([...resets, ...magic, ...strange]);
  await b.close(); server.close(); console.log(bad ? `${bad} failed` : 'all good'); process.exit(bad ? 1 : 0);
});
