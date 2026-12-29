#!/usr/bin/env node
/* Main journeys, end to end: joins, logs in, watches, shares and leaves the way a person does, in a real browser, against a
   throwaway copy of the site with Supabase's real sign-in server (stack.js). Fails when a journey is broken.
     node supabase/tests/journeys/check.js [--shots DIR] [--junit FILE]     (needs Docker, ffmpeg, openssl, Node 22.13+ and
                                                             npm i --no-save --no-package-lock playwright@1.56.1)
   Not covered, because it needs the real thing: Google's own sign-in page, real email delivery, the real videos in R2,
   and whether the live project's settings still match stack.js. */
const fs = require('fs'), path = require('path'), {chromium} = require('playwright'), stack = require('./stack.js');
const i = process.argv.indexOf('--shots'), SHOTS = i < 0 ? '' : process.argv[i + 1], j = process.argv.indexOf('--junit'), JUNIT = j < 0 ? '' : process.argv[j + 1], results = [];
let bad = 0, n = 0, S, B, O; const open = new Set(), faults = [];
const ok = (what, v, more) => { n++; if (!v) bad++; results.push([what, v, more]); console.log(v ? `ok   ${what}` : `FAIL ${what}${more === undefined ? '' : ' ' + JSON.stringify(more)}`); return !!v; };
/* the results as a JUnit file, which the release pipeline reads (docs/releases.md) */
const esc = s => String(s).replace(/[&<>"]/g, c => `&#${c.charCodeAt(0)};`), junit = () => `<testsuites>\n${results.map(([w, v, m]) => `<testcase name="${esc(w)}">${v ? '' : `<failure message="${esc(m === undefined ? 'It did not happen.' : JSON.stringify(m))}"/>`}</testcase>`).join('\n')}\n</testsuites>\n`;
const at = p => { const u = new URL(p.url()); return u.pathname + u.search + u.hash; };
/* waits up to 10 s for f to be true, then records it; f runs here, and may look at the page */
async function soon(what, f, more, ms = 10000){ let v = false; for (const end = Date.now() + ms; ;){ v = await Promise.resolve().then(f).catch(() => false); if (v || Date.now() > end) break; await new Promise(r => setTimeout(r, 100)); } return ok(what, v, v || !more ? undefined : await Promise.resolve().then(more).catch(e => e.message)); }
/* one journey. Later ones lean on earlier ones, so after 8 failures the rest are left out instead of waiting for each */
const story = async (what, f) => { console.log(`\n${what}`); if (bad >= 8) return console.log('     left out: too much is broken already'); return f().catch(async e => { ok(`${what}: could be finished`, false, e.message.split('\n').slice(0, 3).join(' ')); if (SHOTS) for (const p of open) await p.screenshot({path: path.join(SHOTS, `stuck-${n}-${p.who}.png`)}).catch(() => {}); }); };
/* a phone nobody has used before */
async function phone(who){
  const c = await B.newContext({viewport: {width: 412, height: 800}}), p = await c.newPage(); c.setDefaultTimeout(10000); p.who = who; open.add(p);
  if (!/^Gita|, told$/.test(who)) await c.addInitScript(() => { try { sessionStorage.setItem('wotw.privacyask', '1'); } catch(e){} });   // the bar about the privacy page has a story of its own c.on('close', () => open.delete(p));
  c.on('request', r => { const u = new URL(r.url()); if (/^http/.test(u.protocol) && !S.hosts.includes(u.hostname)) S.outside.push(u.hostname); });
  p.on('pageerror', e => faults.push(`${who} on ${at(p)}: ${e.message}`)); p.on('console', m => { if (/Content Security Policy/.test(m.text())) faults.push(`${who} on ${at(p)}: ${m.text()}`); });
  return p;
}
const text = (p, q) => p.locator(q).first().innerText();
const session = p => p.evaluate(k => JSON.parse(localStorage.getItem(k) || 'null'), S.storageKey);
async function logIn(p, email, pw){ await p.goto(O + '/account?mode=login'); await p.fill('#email', email); await p.fill('#pw', pw); await p.click('#sub'); }
async function join(p, name, email, pw){ await p.click('#t-signup'); await p.fill('#nm', name); await p.fill('#email', email); await p.fill('#pw', pw); await p.click('#sub'); }
const home = p => () => at(p) === '/' && p.isVisible('#feat');
const film = (p, id) => p.evaluate(id => { const v = document.querySelector(`#${id} .stage video, #${id} .stage audio`); return v && {t: v.currentTime, on: !v.paused}; }, id);
/* a story starts by itself when its page opens; after a tap on a story it is in the frame on top of that page (config.js) */
async function play(page, what, id){ const f = await page.$('.playerf'), p = f ? await f.contentFrame() : page; await p.waitForSelector(`#${id} .stage video`); return soon(what, async () => { const v = await film(p, id); return v.on && v.t > 0.3; }, () => film(p, id)); }
const history = p => p.locator('#hist .card').count();
const confirmLink = m => m && m.links.find(l => /\/auth\/v1\/verify\?/.test(l));
/* the 6-digit code an authenticator app shows for this key (RFC 6238) */
function totp(key){
  const bits = [...key.replace(/\s|=/g, '')].map(c => 'ABCDEFGHIJKLMNOPQRSTUVWXYZ234567'.indexOf(c).toString(2).padStart(5, '0')).join(''), k = Buffer.from(bits.match(/.{8}/g).map(b => parseInt(b, 2))), t = Buffer.alloc(8);
  t.writeBigUInt64BE(BigInt(Math.floor(Date.now() / 30000))); const h = require('crypto').createHmac('sha1', k).update(t).digest(), o = h[19] & 15; return String((h.readUInt32BE(o) & 0x7fffffff) % 1e6).padStart(6, '0');
}
const cameFrom = email => S.psql(`select concat_ws('|', source, medium, campaign, landing) from public.member_sources where user_id = (select id from auth.users where email = '${email}')`);
const PEOPLE = {asha: 'asha@example.test', ravi: 'ravi@example.test', boss: 'boss@example.test', gita: 'gita@example.test', pilot: 'pilot@example.test'};

for (const s of ['SIGINT', 'SIGTERM']) process.on(s, () => { if (S) S.stop(); process.exit(1); });
(async () => {
  if (SHOTS) fs.mkdirSync(SHOTS, {recursive: true});
  S = await stack.start(); O = S.site; B = await chromium.launch({...S.browser, executablePath: process.env.CHROMIUM || undefined});
  S.psql(`delete from public.admin_emails; insert into public.admin_emails values ('${PEOPLE.boss}')`);
  await S.admin('/admin/users', {email: PEOPLE.boss, password: 'boss-pass-1', email_confirm: true}); S.psql('delete from net.calls');

  await story('Signed out', async () => {
    const p = await phone('visitor');
    await p.goto(O + '/'); await soon('the front page shows the welcome, not the stories', async () => await p.isVisible('#landing') && !(await p.isVisible('#feat')));
    const free = () => p.locator('[data-free]:visible').filter({hasText: /until 31 March 2027/}).count();
    ok('it says the app is free until 31 March 2027', await free() > 0); await p.goto(O + '/account?mode=signup'); await soon('and so does the joining page', async () => await free() > 0);
    await p.clock.setFixedTime(new Date('2027-04-01T00:00:00+05:30')); for (const u of ['/', '/account?mode=signup']){ await p.goto(O + u); await soon(`${u} drops the notice after that day`, async () => await p.locator('.freeline').count() > 0 && await p.locator('[data-free]:visible').count() === 0); }
    await p.clock.setFixedTime(new Date());
    for (const u of ['/library', '/whisker', '/search', '/season?s=1#ep03', '/feedback']){ await p.goto(O + u); await soon(`${u} goes to the log-in page`, () => new URL(p.url()).pathname === '/account', () => at(p)); }
    ok('the video link is refused', await p.evaluate(() => fetch('/api/video?id=ep01').then(r => r.status)) === 401);
    await p.context().close();
  });

  const boss = await phone('admin');
  await story('Admin: log in and connect the mailbox', async () => {
    await logIn(boss, PEOPLE.boss, 'boss-pass-1'); await soon('an admin logs in and lands on Home', home(boss), () => at(boss));
    await boss.goto(O + '/admin'); await boss.click('#tabMail');
    await boss.waitForFunction(() => document.getElementById('tKind').options.length > 3);
    await boss.fill('#mHost', '127.0.0.1'); await boss.fill('#mPort', String(S.SMTP)); await boss.fill('#mUser', 'hello@example.test'); await boss.fill('#mPass', 'made-up'); await boss.click('#mSave');
    await soon('the mailbox is saved', async () => /saved/i.test(await text(boss, '#mOut')), () => text(boss, '#mOut'));
    await boss.fill('#hkSecret', S.HOOK); await boss.click('#hkSave'); await soon('the sign-in email secret is saved', async () => /Secret saved/.test(await text(boss, '#hkState')), () => text(boss, '#hkOut'));
    await boss.click('#mTest'); ok('the test email arrives', !!(await S.mail(PEOPLE.boss, /test email/i)), await text(boss, '#mOut'));
  });

  await story('Our social accounts, for grown-ups', async () => {
    const p = await phone('a visitor'); await p.addInitScript(() => { window.went = []; window.open = u => { window.went.push(u); return null; }; });
    for (const page of ['/', '/parents', '/privacy', '/terms']){
      await p.goto(O + page); const links = await p.locator('[data-social] a').evaluateAll(as => as.filter(a => a.offsetHeight >= 44).map(a => a.href));
      ok(`${page} links to Instagram and YouTube`, links.includes('https://www.instagram.com/thewaysofwise/') && links.includes('https://www.youtube.com/@waysofwise'), links);
      await p.click('[data-social] a[href*="instagram"]'); await soon('a tap asks a grown-up first', () => p.isVisible('.ws .gt')); ok('and opens nothing yet', !(await p.evaluate(() => window.went)).length && p.context().pages().length === 1);
      const [a, b] = (await text(p, '.ws .q')).match(/\d+/g); await p.fill('.ws .gt input', String(a * b)); await p.click('.ws .gt .ok'); ok('then the account opens', (await p.evaluate(() => window.went)).join() === 'https://www.instagram.com/thewaysofwise/');
    }
    const stories = fs.readdirSync(path.join(__dirname, '../../..')).filter(f => /^(season|library|search|whisker|vedas|superstitions|science|english|computers|numbers|money)\.html$/.test(f) && /social\.js/.test(fs.readFileSync(path.join(__dirname, '../../..', f), 'utf8')));
    ok('no page with stories has them', !stories.length, stories); await p.context().close();
  });

  const asha = await phone('Asha');
  await story('Join with an email and password, from a shared story', async () => {
    ok('the link has a preview for WhatsApp', /og:image" content="https:\/\/waysofwise\.com\/img\/[^"]+\.jpg/.test(await (await fetch(O + '/e/ep03')).text())); await asha.goto(O + '/e/ep03');
    await soon('it leads to joining or logging in', () => new URL(asha.url()).pathname === '/account', () => at(asha));
    await asha.click('#t-signup'); await asha.fill('#email', PEOPLE.asha); await asha.fill('#pw', 'short'); await asha.click('#sub'); await soon('a short password is refused', async () => /at least 8/.test(await text(asha, '#msg')));
    await join(asha, 'Asha', PEOPLE.asha, 'asha-pass-1'); await soon('the page says to check the email', () => asha.isVisible('#sent'), () => text(asha, '#msg'));
    const m = await S.mail(PEOPLE.asha, /confirm/i), link = confirmLink(m); if (!ok('one confirmation email arrives, with a link', !!link, m && m.links)) return;
    const other = await phone('Asha, too early'); await logIn(other, PEOPLE.asha, 'asha-pass-1');
    await soon('logging in before confirming is refused, with the reason', async () => /confirm your email first/i.test(await text(other, '#msg')), () => text(other, '#msg')); await other.context().close();
    await asha.goto(link); await soon('the link signs in and opens the shared story', () => /^\/season\?s=1.*#ep03$/.test(at(asha)), () => at(asha));
    await play(asha, 'and the story plays', 'ep03'); ok('from the video storage', S.played.includes('ep03.mp4'), S.played);
    const w = await S.mail(PEOPLE.asha, /welcome/i); ok('a welcome email arrives, by name', w && /Asha/.test(w.html), w && w.text.slice(0, 80));
    const a = await S.mail(PEOPLE.boss, /New user joined/); ok('the admin hears about the new person', a && a.html.includes(PEOPLE.asha));
    await asha.goto(O + '/account'); await soon('the account page shows the name typed when joining', async () => await text(asha, '#pname') === 'Asha', () => text(asha, '#pname'));
    const late = await phone('old link'); await late.goto(link); await soon('the same link doesn\'t work twice, and the page says why', async () => !(await session(late)) && /no longer works/.test(await text(late, '#ah')), () => text(late, '#ah'));
    await late.fill('#email', PEOPLE.asha); await late.click('#sub'); const again = confirmLink(await S.mail(PEOPLE.asha, /link/i)); if (ok('a new link is one tap away', !!again)){ await late.goto(again); await soon('and it signs in', home(late), () => at(late)); } await late.context().close();
    const twice = await phone('Asha again'); await twice.goto(O + '/account?mode=signup'); await join(twice, 'Asha', PEOPLE.asha, 'another-pass-1');
    await soon('joining again with the same email says there is an account', async () => /already have an account/.test(await text(twice, '#msg')), () => text(twice, '#msg')); await twice.context().close();
  });

  const tab = await phone('Asha\'s tablet');
  await story('Watch, then carry on from another device', async () => {
    await asha.goto(O + '/season?s=1#ep02'); await play(asha, 'a story plays', 'ep02');
    await asha.evaluate(() => { document.querySelector('#ep02 .stage video').currentTime = 61; }); await soon('skipping ahead works', async () => (await film(asha, 'ep02')).t > 61.5);
    await asha.goto(O + '/'); await soon('Home offers to carry on', async () => /Carry on from 1:0/.test(await text(asha, '#fb')), () => text(asha, '#fb'));
    await logIn(tab, PEOPLE.asha, 'wrong-pass-1'); await soon('a wrong password is refused, in plain words', async () => /don't match/.test(await text(tab, '#msg')), () => text(tab, '#msg'));
    await logIn(tab, PEOPLE.asha, 'asha-pass-1'); await soon('the right one leads to Home', home(tab), () => at(tab));
    await soon('the other device knows where to carry on', async () => /Carry on from 1:0/.test(await text(tab, '#fb')), () => text(tab, '#fb'));
    await tab.click('#feat'); await tab.waitForURL(/#ep02$/); await play(tab, 'one tap plays it', 'ep02'); const shown = await (await tab.$('.playerf')).contentFrame(); ok('from the same moment', (await film(shown, 'ep02')).t > 60, await film(shown, 'ep02'));
    // a phone that has never seen the story opens it directly, while the account is slow to answer
    const p = await phone('Asha, new phone'); await logIn(p, PEOPLE.asha, 'asha-pass-1'); await soon('a new phone logs in', home(p));
    const saved = () => +S.psql(`select position_s from public.watch_progress where episode_id = 'ep02' and user_id = (select id from auth.users where email = '${PEOPLE.asha}')`);
    const slow = ms => p.route(/rpc\/my_progress/, async r => { await new Promise(f => setTimeout(f, ms)); await r.continue().catch(() => {}); });
    const forget = async () => { await p.goto(O + '/terms'); await p.evaluate(() => { localStorage.removeItem('wotw.prog'); localStorage.removeItem('wotw.dirty'); }); };
    await forget(); await slow(8000); await p.goto(O + '/season?s=1#ep02'); await p.waitForSelector('#ep02 .stage video'); await p.waitForTimeout(500); await p.goto(O + '/terms'); await p.waitForTimeout(1500);
    ok('opening it and leaving at once keeps the saved place', saved() > 60, saved());
    await p.unroute(/rpc\/my_progress/); await forget(); await slow(1500); await p.goto(O + '/season?s=1#ep02'); await p.waitForSelector('#ep02 .stage video'); await p.click('#ep02 .tap', {position: {x: 60, y: 200}});
    await soon('one early tap is enough to play it', async () => { const v = await film(p, 'ep02'); return v.on && v.t > 0.3; }, () => film(p, 'ep02')); ok('from the saved place, not from the start', (await film(p, 'ep02')).t > 60, await film(p, 'ep02')); await p.context().close();
    await tab.goto(O + '/library'); await soon('both stories are in the history', async () => await history(tab) === 2, () => history(tab));
  });

  await story('Clear the history', async () => {
    await tab.click('#clear'); await soon('one tap only asks', async () => await history(tab) > 0 && /Tap again/.test(await text(tab, '#clear'))); await tab.click('#clear'); await soon('it is empty at once', async () => await history(tab) === 0 && /Nothing yet/.test(await text(tab, '#hist')));
    await asha.goto(O + '/library'); await soon('and on the other device', async () => /Signed in as/.test(await text(asha, '#who')) && await history(asha) === 0, () => history(asha));
    const p = await phone('Asha, third device'); await logIn(p, PEOPLE.asha, 'asha-pass-1'); await soon('a new device logs in', home(p)); await p.goto(O + '/library');
    await soon('and starts with none of it', async () => /Signed in as/.test(await text(p, '#who')) && await history(p) === 0, () => history(p)); await p.context().close();
  });

  await story('A sign-in link sent by a stranger', async () => {
    const fresh = async () => (await (await S.admin('/admin/generate_link', {type: 'magiclink', email: PEOPLE.boss, redirect_to: O + '/account'})).json()).action_link.replace(/^https?:\/\/[^/]+(\/auth\/v1)?/, `https://${S.hosts[1]}/auth/v1`);
    const p = await phone('visitor with a strange link'); await p.goto(await fresh()); await soon('the page says whose account it is and waits', async () => (await text(p, '#lnkwho')) === PEOPLE.boss, () => at(p)); ok('nobody is signed in', !(await session(p)));
    ok('and the address bar holds no pass', !/access_token/.test(p.url())); await p.click('#lnkn'); await soon('No leads to the normal page', async () => await p.isVisible('#out') && !(await p.isVisible('#lnk'))); ok('still nobody is signed in', !(await session(p)));
    const s = await session(tab), pass = Buffer.from(JSON.stringify({s, e: 1})).toString('base64url'); await p.goto(O + '/#wotw_handoff=' + pass); await soon('the old move-over link does nothing', () => p.isVisible('#landing')); ok('nobody is signed in by it', !(await session(p))); await p.goto('about:blank');
    await p.goto(O + `/#access_token=${s.access_token}&refresh_token=${s.refresh_token}&token_type=bearer`); await soon('a pass in a link to any page also waits for a yes', async () => (await text(p, '#lnkwho')) === PEOPLE.asha, () => at(p)); ok('and signs nobody in', !(await session(p))); await p.context().close();
    await tab.goto(await fresh()); await soon('someone already signed in is asked before switching', async () => (await text(tab, '#lnkold')) === PEOPLE.asha, () => at(tab)); await tab.click('#lnkn'); await soon('and No keeps their account', async () => (await session(tab)).user.email === PEOPLE.asha && await tab.isVisible('#in'));
  });

  await story('The sign-in is kept, and renewed', async () => {
    const was = await session(tab); await tab.evaluate(([k, s]) => { s.expires_at = Math.floor(Date.now() / 1000) - 60; localStorage.setItem(k, JSON.stringify(s)); }, [S.storageKey, was]);
    await tab.goto(O + '/library'); await soon('an hour later the page still opens, with a new pass', async () => { const s = await session(tab); return s && s.refresh_token !== was.refresh_token && /Signed in as/.test(await text(tab, '#who')); }, () => at(tab));
  });

  let shareLink = ''; const ravi = await phone('Ravi');
  await story('Share a story with a friend', async () => {
    await asha.goto(O + '/season?s=1#ep05'); await asha.waitForSelector('#ep05 .stage video'); await asha.click('#ep05 .rail .shb');
    ok('a grown-up check comes first, with no way to share yet', await asha.isVisible('.ws .gt') && !await asha.isVisible('.ws .ch') && !await asha.getAttribute('.ws .wa', 'href') && S.psql('select count(*) from public.shares') === '0');
    await asha.fill('.ws .gt input', '1'); await asha.click('.ws .gt .ok'); ok('a wrong answer is not let through', await asha.isVisible('.ws .gt') && !await asha.isVisible('.ws .ch'));
    const [a, b] = (await text(asha, '.ws .gt .q')).split('×').map(Number); await asha.fill('.ws .gt input', String(a * b)); await asha.click('.ws .gt .ok');
    await soon('the share sheet has a short link', async () => { shareLink = ((await text(asha, '.ws .ln')).match(/https:\S+/) || [])[0] || ''; return /^https:\/\/waysofwise\.com\/e\/ep05\?r=[a-z0-9]{8}$/.test(shareLink); }, () => shareLink);
    await ravi.goto(shareLink); await soon('the friend is asked to join', () => new URL(ravi.url()).pathname === '/account', () => at(ravi));
    await ravi.click('#t-signup'); await ravi.click('#magic'); await ravi.fill('#email', PEOPLE.ravi); await ravi.click('#sub'); await soon('a magic link is sent', () => ravi.isVisible('#sent'), () => text(ravi, '#msg'));
    const m = await S.mail(PEOPLE.ravi, /confirm|link/i), link = confirmLink(m); if (!ok('it arrives', !!link, m && m.subject)) return;
    await ravi.goto(link); await soon('it signs in, without a password, and opens that story', () => /^\/season\?.*#ep05$/.test(at(ravi)), () => at(ravi)); await play(ravi, 'which plays', 'ep05'); ok('the friend counts as shared by a member', cameFrom(PEOPLE.ravi) === 'share|member|ep05|/e', cameFrom(PEOPLE.ravi));
    await soon('the site notes who got it', () => S.psql('select count(*) from public.share_opens') === '1');
    await ravi.goto(O + '/library'); await soon('it is under "Shared with you"', async () => await ravi.locator('#shared .card').count() === 1); ok('without saying who sent it', !/asha/i.test(await text(ravi, 'main')));
    await soon('only the friend\'s own history is there', async () => await history(ravi) === 1, () => history(ravi));
    await asha.goto(O + '/library'); await soon('the sender sees it was opened', async () => /opened by 1 friend/.test(await text(asha, '#mine')), () => text(asha, '#mine'));
  });

  await story('Where new members come from', async () => {
    const kept = p => p.evaluate(() => { const j = JSON.parse(sessionStorage.getItem('wotw.from') || 'null'); return j && [j.source, j.medium, j.campaign, j.landing].join('|'); });
    const visit = async (url, referer) => { const p = await phone('new visitor'); await p.goto(url[0] === '/' ? O + url : url, referer ? {referer} : {}); return p; };
    const reads = async (what, url, referer, want) => { const p = await visit(url, referer); await soon(what, async () => await kept(p) === want, () => kept(p)); await p.context().close(); };
    await reads('a typed address is direct', '/', '', 'direct|||/'); await reads('a Google search is google', '/parents', 'https://www.google.com/', 'google|||/parents'); await reads('Gmail is email', '/', 'https://mail.google.com/', 'email|||/');
    await reads('WonderApps\' own site is its ad', '/', 'https://www.wonderapps.biz/', 'wonderapps|ad||/'); await reads('one of its apps is not', '/?utm_medium=post', 'https://portal.wonderapps.biz/', 'wonderapps|||/');
    await reads('another website is other', '/', 'https://blog.example.test/post?id=7', 'other|||/'); await reads('ChatGPT is ai', '/', 'https://chatgpt.com/', 'ai|||/'); await reads('coming back from signing in is not a place', '/', 'https://accounts.google.com/', 'direct|||/');
    await reads('Instagram\'s own tag is instagram', '/?utm_source=ig&utm_medium=social', 'https://l.instagram.com/', 'instagram|social||/'); await reads('and Facebook\'s, from a link in the bio', '/whisker?utm_source=fb&utm_content=link_in_bio', '', 'facebook|profile|bio|other'); await reads('an unfamiliar tag is other', '/?utm_source=tiktok', '', 'other|||/');
    await reads('tags with capitals, a space, an email or 100 letters are ignored', `/?utm_source=YouTube&utm_medium=a%20b&utm_campaign=me@example.test`, '', 'direct|||/'); await reads('100 letters too', `/?utm_campaign=${'a'.repeat(100)}`, 'https://www.bing.com/', 'search|||/');
    await reads('a tagged link to a page with stories keeps its tags, not the page', '/whisker?utm_source=facebook&utm_medium=post&utm_campaign=p1', '', 'facebook|post|p1|other');
    const w = await visit('/whisker?utm_source=facebook&x=1'); await soon('and the page comes back without them', async () => await w.evaluate(() => JSON.parse(localStorage.getItem('wotw.next')).u) === '/whisker?x=1'); await w.goto(O + '/?utm_source=reddit'); ok('the first page of the visit counts', /^facebook/.test(await kept(w))); ok('no cookie is set', !(await w.context().cookies()).length); ok('and nothing about it outlives the tab', !/facebook/.test(await w.evaluate(() => JSON.stringify(localStorage)))); await w.context().close();
    // by email, confirmed on another device
    const a = await visit('/?utm_source=youtube&utm_medium=video&utm_campaign=ep-12'), who = 'nila@made-up.local'; await a.goto(O + '/account?mode=signup'); await join(a, 'Nila', who, 'nila-pass-1'); await soon('someone joins from a tagged link', () => a.isVisible('#sent'), () => text(a, '#msg')); ok('the tab forgets it', !(await kept(a)));
    const b = await phone('Nila, other device'), link = confirmLink(await S.mail(who, /confirm/i)); await b.goto(link); await b.click('#lnky'); await soon('and confirms on another device', home(b), () => at(b)); ok('the link is remembered', cameFrom(who) === 'youtube|video|ep-12|/', cameFrom(who));
    ok('only there, not in the sign-in data', S.psql(`select count(*) from auth.users where raw_user_meta_data ? 'join_source'`) === '0'); await a.context().close(); await b.context().close();
    const again = await visit('/?utm_source=reddit'); await again.goto(O + '/account?mode=login'); await again.click('#magic'); await again.fill('#email', who); await again.click('#sub'); await again.goto(confirmLink(await S.mail(who, /link/i))); await soon('she signs in again from another link', home(again), () => at(again)); ok('which changes nothing', cameFrom(who) === 'youtube|video|ep-12|/' && S.psql(`select count(*) from auth.users where raw_user_meta_data ? 'join_source'`) === '0', cameFrom(who)); await again.context().close();
    // Google
    const g = await visit('/?utm_source=linkedin&utm_medium=post&utm_campaign=launch', 'https://www.linkedin.com/'); await g.goto(O + '/account?mode=signup'); await g.click('#g'); await soon('someone joins with Google', home(g), () => at(g)); await soon('and counts under the link, not under Google', () => cameFrom(PEOPLE.gita) === 'linkedin|post|launch|/', () => cameFrom(PEOPLE.gita)); await g.context().close();
    // the saving itself is broken
    S.psql('alter table public.member_sources rename to member_sources_off'); const z = await visit('/'), zed = 'zed@example.test'; await z.goto(O + '/account?mode=signup'); await join(z, 'Zed', zed, 'zed-pass-12'); await soon('with the saving broken, joining still works', () => z.isVisible('#sent'), () => text(z, '#msg')); S.psql('alter table public.member_sources_off rename to member_sources');
    await z.goto(confirmLink(await S.mail(zed, /confirm/i))); await soon('all the way', home(z), () => at(z)); await z.context().close();
    ok('the portal counts her, and nobody at a test address', S.psql(`select string_agg(concat_ws('|', source, medium, campaign, landing, members), ',') from wonderapps_dashboard.new_members_by_source`) === 'youtube|video|ep-12|/|1');
  });

  await story('Forgot the password', async () => {
    const p = await phone('Asha, forgot'); await p.goto(O + '/account?mode=login'); await p.click('#forgot'); await p.fill('#email', PEOPLE.asha); await p.click('#sub'); await soon('a reset link is sent', () => p.isVisible('#sent'), () => text(p, '#msg'));
    const m = await S.mail(PEOPLE.asha, /password/i), link = confirmLink(m); if (!ok('it arrives', !!link)) return;
    ok('its subject names the site and carries the time, so Gmail never folds a second one away', /for The Ways of the Wise \(\d{1,2} \w+, \d{1,2}:\d\d:\d\d\s[ap]m IST\)$/i.test(m.subject), m.subject);
    await p.goto(link); await soon('it asks for a new password', () => p.isVisible('#rec'), () => at(p)); await p.fill('#npw', 'asha-pass-2'); await p.click('#rf .go');
    await soon('which is saved, and leads to Home', home(p), () => text(p, '#rmsg')); await p.context().close();
    const q = await phone('Asha, after'); await logIn(q, PEOPLE.asha, 'asha-pass-1'); await soon('the old password no longer works', async () => /don't match/.test(await text(q, '#msg')), () => at(q));
    await logIn(q, PEOPLE.asha, 'asha-pass-2'); await soon('the new one does', home(q), () => text(q, '#msg')); await q.context().close();
    await tab.goto(O + '/library'); await soon('devices still signed in with the old one are sent to log in, and told why', async () => /mode=login/.test(at(tab)) && /signed out/i.test(await text(tab, '#msg')), () => at(tab));
    await tab.fill('#email', PEOPLE.asha); await tab.fill('#pw', 'asha-pass-2'); await tab.click('#sub'); await soon('and can log in again', home(tab), () => at(tab));
  });

  await story('Sign out, on a shared phone', async () => {
    await tab.goto(O + '/season?s=1#ep01'); await play(tab, 'Asha watches something', 'ep01'); await tab.goto(O + '/account'); await tab.click('#out-b');
    await soon('signing out shows the log-in form', () => tab.isVisible('#out')); const left = () => tab.evaluate(() => JSON.stringify(localStorage)), clean = async () => !/asha|ep0\d|access_token/i.test(await left());
    await soon('nothing of Asha stays on the phone', clean, left); await tab.goto(O + '/library'); await soon('the library is closed', () => new URL(tab.url()).pathname === '/account'); ok('and still nothing of Asha', await clean(), await left());
    await tab.goto(O + '/account?mode=login'); await soon('the Google button shows', () => tab.isVisible('#g')); await tab.click('#g'); await soon('coming back from Google signs in and lands on Home', home(tab), () => at(tab));
    await tab.goto(O + '/library'); await soon('the next person sees their own, empty history', async () => (await text(tab, '#who')).includes(PEOPLE.gita) && await history(tab) === 0, () => text(tab, '#who')); await tab.context().close();
  });

  await story('Sign out, wherever and whoever', async () => {
    const wide = {width: 1366, height: 768}, small = {width: 320, height: 568}, closed = p => new URL(p.url()).pathname === '/account';
    const alive = (p, s) => p.evaluate(async t => (await fetch(WOTW.SUPABASE_URL + '/auth/v1/user', {headers: {apikey: WOTW.SUPABASE_KEY, Authorization: 'Bearer ' + t}})).status, s.access_token);
    for (const [who, email, pw, size, from, pages] of [['a family on a computer', PEOPLE.asha, 'asha-pass-2', wide, '/library', ['/library', '/whisker', '/feedback']], ['a family on a small phone', PEOPLE.asha, 'asha-pass-2', small, '/whisker', ['/library', '/season?s=1#ep01']], ['an admin on a computer', PEOPLE.boss, 'boss-pass-1', wide, '/admin', ['/admin', '/library']], ['an admin on a phone', PEOPLE.boss, 'boss-pass-1', null, '/admin', ['/admin', '/library']]]){
      const p = await phone(who); if (size) await p.setViewportSize(size); await logIn(p, email, pw); await soon(`${who} logs in`, home(p), () => at(p)); await p.goto(O + from); const s = await session(p), tab2 = await p.context().newPage(); await tab2.goto(O + '/library');
      await p.click('a[href$="/account"]:visible'); await p.click('#out-b'); await soon('one tap on Sign out shows the log-in form, and nothing of theirs stays', async () => closed(p) && await p.isVisible('#out') && !(await p.inputValue('#email')) && !(await p.evaluate(() => JSON.stringify(localStorage))).includes(email), () => at(p));
      await soon('the server ended the sign-in too', async () => await alive(p, s) === 403, () => alive(p, s)); await soon('another open tab closes as well', () => closed(tab2), () => at(tab2));
      for (const u of pages){ await p.goto(O + u); await soon(`${u} asks to log in`, () => closed(p), () => at(p)); } await p.context().close();
    }
    const q = await phone('Asha, quick tap'); await logIn(q, PEOPLE.asha, 'asha-pass-2'); await soon('signing out while the account page still loads', home(q), () => at(q));
    // the page asks the server twice whether the sign-in is still good; the second answer comes after the clean-up, while the fresh page is on its way
    let asks = 0, me = '', late = false; await q.route('**/auth/v1/user', async r => { if (r.request().method() !== 'GET' || !me || !asks++) return r.continue(); await q.waitForTimeout(1500).catch(() => {}); await r.fulfill({json: me, headers: {'access-control-allow-origin': '*'}}).catch(() => {}); });
    me = await q.evaluate(async () => (await (await WOTW_AUTH.client()).auth.getUser()).data.user); await q.route(u => u.pathname === '/account', async r => { if (late) await q.waitForTimeout(3000).catch(() => {}); await r.continue().catch(() => {}); });
    await q.goto(O + '/account'); await q.waitForSelector('#out-b'); late = true; await q.click('#out-b', {noWaitAfter: true}); await q.waitForTimeout(5500);
    await soon('leaves nothing of theirs behind', async () => await q.isVisible('#out') && !(await q.inputValue('#email')) && !(await q.evaluate(() => JSON.stringify(localStorage))).includes(PEOPLE.asha), () => q.evaluate(() => JSON.stringify(localStorage))); await q.context().close();
    const p = await phone('Asha, bad internet'); await logIn(p, PEOPLE.asha, 'asha-pass-2'); await soon('on a connection that hangs', home(p), () => at(p)); await p.goto(O + '/account'); await p.waitForSelector('#out-b');
    await p.evaluate(() => { WOTW_PROG.tick({id: 'ep01'}, 5, 90); }); await p.route(/\/auth\/v1\/logout|rpc\/save_progress/, () => {}); await p.click('#out-b');
    await soon('signing out still clears the phone', async () => !(await p.evaluate(() => JSON.stringify(localStorage))).includes(PEOPLE.asha) && await p.isVisible('#out') && !(await p.inputValue('#email')), () => p.evaluate(() => Object.keys(localStorage)), 15000); await p.goto(O + '/library'); await soon('and the library asks to log in', () => closed(p), () => at(p)); await p.context().close();
  });

  await story('Members-only stories and Pilot invites', async () => {
    await ravi.goto(O + '/admin'); await soon('a viewer can\'t open the admin page', async () => /not an admin/.test(await text(ravi, '#msg')) && !(await ravi.isVisible('#panel')), () => text(ravi, '#msg'));
    await boss.goto(O + '/admin'); await boss.selectOption('#series', 'whisker'); await boss.click('.tg[data-id=ep04][data-kind=video]'); await boss.click('#save'); await soon('an admin locks a video', () => S.psql(`select count(*) from public.paywall where episode_id = 'ep04'`) === '1', () => text(boss, '#dirty'));
    // this test browser can't write mp4, so the video itself is made in production/tools/fulltext_check.js
    await boss.click('button[data-full][data-id=ep01]'); await soon('Full text is made on the page, from the stored video', async () => /Full text video saved|up-to-date Chrome/.test(await text(boss, '#msg')), () => text(boss, '#msg')); ok('and the button is ready again', await boss.isEnabled('button[data-full][data-id=ep01]'));
    const got = async (p, id) => p.evaluate(async id => (await fetch('/api/video?id=' + id, {headers: {Authorization: 'Bearer ' + await WOTW_AUTH.token()}})).status, id);
    await ravi.goto(O + '/season?s=1#ep04'); await soon('a free account is told it is for members', async () => /for members/.test(await text(ravi, '#toast')), () => text(ravi, '#toast')); ok('and gets no link to it', await got(ravi, 'ep04') === 402); ok('other stories stay open', await got(ravi, 'ep06') === 200);
    await boss.click('#tabOff'); await boss.fill('#invEmail', PEOPLE.pilot); await boss.selectOption('#invDays', '30'); await boss.click('#invForm [data-go=send]');
    const m = await S.mail(PEOPLE.pilot, /invit/i); if (!ok('a Pilot invite arrives by email', m && m.links.includes(O + '/invite?utm_source=email&utm_medium=invite&utm_campaign=pilot') && /30 days/.test(m.html), m && m.links)) return;
    const p = await phone('Pilot'); await p.goto(m.links.find(l => /\/invite/.test(l))); await p.click('#go'); await p.waitForURL(/\/account/); await join(p, 'Pia', PEOPLE.pilot, 'pilot-pass-1'); await p.goto(confirmLink(await S.mail(PEOPLE.pilot, /confirm/i)));
    await soon('the Pilot joins', home(p), () => at(p)); ok('and counts as invited by email', cameFrom(PEOPLE.pilot) === 'email|invite|pilot|/invite', cameFrom(PEOPLE.pilot)); await p.goto(O + '/season?s=1#ep04'); await play(p, 'and the locked story plays', 'ep04');
    await p.goto(O + '/account'); await soon('the account page says Pilot', async () => /Pilot/.test(await text(p, '#mem')), () => text(p, '#mem'));
    ok('and never that free access ends before 31 March 2027', !(await p.isVisible('#memnote')) && !(await p.locator('.fnote').count()));
    await boss.evaluate(async e => { await (await WOTW_AUTH.client()).rpc('admin_revoke_invite', {email: e}); }, PEOPLE.pilot); await soon('taking the invite back closes it', async () => await got(p, 'ep04') === 402); await p.context().close();
  });

  await story('Feedback', async () => {
    await ravi.goto(O + '/feedback'); await ravi.fill('#t', 'More stories about the moon please'); await ravi.click('#go'); await soon('it is sent, with a thank you', () => ravi.isVisible('#ok'), () => text(ravi, '#m'));
    const fm = await S.mail(PEOPLE.boss, /^New feedback: an idea$/); ok('the admins get an email about it, without the message or its writer', !!fm && /admin#feedback/.test(fm.html) && !/moon/.test(fm.html) && !fm.html.includes(PEOPLE.ravi), fm);
    await boss.goto(O + '/admin#feedback'); await boss.click('#tabFb'); await soon('the admin reads it', async () => /about the moon/.test(await text(boss, '#fbList')), () => text(boss, '#fbList')); ok('without the sender\'s email', !(await text(boss, '#fbList')).includes(PEOPLE.ravi));
    await ravi.goto(O + '/feedback'); await ravi.check('[name=kind][value=complaint]'); await ravi.fill('#t', 'The sound stops in the river story'); await ravi.click('#go'); await soon('a complaint is sent too, and its sender sees it as one', async () => /Complaint/.test(await text(ravi, '#list')), () => text(ravi, '#m'));
    const cm = await S.mail(PEOPLE.boss, /^New complaint$/); ok('its email says it is a complaint, and nothing it says', !!cm && /sent a complaint/.test(cm.html) && !/river/.test(cm.html), cm);
    await boss.reload(); await boss.click('#tabFb'); await soon('the admin sees it marked as a complaint', async () => await boss.locator('#fbList .cp').count() === 1); await boss.click('#fbK [data-k=complaint]'); ok('and can list complaints alone', await boss.locator('#fbList .fb').count() === 1);
    S.psql(`delete from public.feedback where kind = 'complaint'`);
    const shown = () => ravi.locator('.fbk:visible').count(), asked = async u => { const r = ravi.waitForResponse(/rpc\/feedback_button/); await ravi.goto(O + u); await (await r).finished(); };
    await asked('/library'); ok('the bright Feedback button is on the page', await shown() === 1); await asked('/account'); await soon('on Account too', async () => await shown() === 1); await ravi.click('.fbk'); await soon('and opens the feedback page', () => at(ravi) === '/feedback', () => at(ravi));
    const flip = async want => { await boss.click('#fbtBtn'); await soon(`an admin switches it ${want}`, async () => (await text(boss, '#fbtState')) === want && /Saved/.test(await text(boss, '#fbtOut')), () => text(boss, '#fbtOut')); };
    await flip('Off'); await asked('/whisker'); await soon('the button is gone', async () => await shown() === 0); await asked('/'); ok('and stays gone, with the quiet link still there', await shown() === 0 && await ravi.locator('.bye a[href="/feedback"]').count() === 1);
    await flip('On'); await asked('/whisker'); await soon('and it is back', async () => await shown() === 1);
  });

  await story('Who gets the owner\'s emails, set in the WonderApps portal', async () => {
    const P = S.portal, NEW = 'owner-new@example.test', FN = 'https://' + S.hosts[1] + '/functions/v1/send-email', call = b => fetch(FN, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(b)}); let nr = 0;
    const crash = async () => { S.psql('delete from public.site_errors'); await call({kind: 'site_error', source: 'server', message: 'Portal test ' + 'abcdefghij'[nr++], place: '/api/x'}); }, SUBJ = /^Site error: Portal test/;
    const sends = () => P.calls.filter(c => c.send).length, quiet = async () => !(await S.mail(PEOPLE.boss, SUBJ, 1500)) && !S.mails.some(m => SUBJ.test(m.subject));
    P.answer = () => [200, {ok: true, to: [NEW]}]; await crash(); ok('without the key the portal isn\'t asked, and the admins get it', !!(await S.mail(PEOPLE.boss, SUBJ)) && !P.calls.length, P.calls);
    S.vars.PORTAL_EMAIL_KEY = 'made-up-key'; await crash(); ok('the address in the portal gets it, the admins don\'t', !!(await S.mail(NEW, SUBJ)) && await quiet());
    ok('asked once, by the agreed name, with the key', P.calls.length === 1 && P.calls[0].send === 'crash-alert' && P.calls[0].path === '/api/app-emails' && P.calls[0].key === 'Bearer made-up-key', P.calls);
    P.answer = () => [200, {ok: true, to: []}]; await crash(); await soon('switched off in the portal', () => sends() === 2); ok('nobody gets it', await quiet());
    for (const [what, a] of [['an error', [500, {}]], ['a refusal', [401, {ok: false}]], ['nonsense', [200, {ok: true, to: ['not an address']}]], ['no answer in 4 seconds', null]]){ P.answer = () => a; await crash(); ok(`${what}: the admins get it, as before`, !!(await S.mail(PEOPLE.boss, SUBJ))); }
    P.answer = () => [200, {ok: true, to: [NEW]}]; let before = sends(); await ravi.goto(O + '/feedback'); await ravi.fill('#t', 'More stories about the sea please'); await ravi.click('#go'); ok('feedback alerts ask too', !!(await S.mail(NEW, /^New feedback/)) && sends() === before + 1 && P.calls.at(-1).send === 'new-feedback', P.calls.at(-1));
    before = sends(); const p = await phone('forgot again'); await p.goto(O + '/account?mode=login'); await p.click('#forgot'); await p.fill('#email', PEOPLE.ravi); await p.click('#sub'); ok('an email to a member never asks', !!(await S.mail(PEOPLE.ravi, /password/i)) && sends() === before); await p.context().close();
    ok('and the portal made nobody an admin', S.psql(`select count(*) from public.admin_emails where email = '${NEW}'`) === '0');
    P.calls.length = 0; P.answer = () => [200, {ok: true}]; ok('the list goes to the portal', (await (await call({kind: 'email_list'})).json()).listed === true); const l = P.calls.find(c => c.emails).emails; ok('and the tickets address is asked if it is there', P.calls.filter(c => c.ping === true && c.path === '/api/customer-tickets').length === 1);
    ok('with the admins as the starting addresses, and account emails fixed', l.filter(e => !e.fixed).every(e => e.to.includes(PEOPLE.boss)) && l.filter(e => e.fixed).every(e => !e.to) && l.map(e => e.id).join() === 'new-signup,crash-alert,new-feedback,test-email,account-emails', l);
    ok('once an hour at most', (await (await call({kind: 'email_list'})).json()).skipped === true && P.calls.length === 2);
    delete S.vars.PORTAL_EMAIL_KEY; P.answer = null; S.psql(`delete from public.site_errors; delete from public.feedback where message like '%the sea%'`);
  });

  await story('Customer tickets in the WonderApps portal', async () => {
    const sleep = ms => new Promise(ok => setTimeout(ok, ms)), P = S.portal, FN = 'https://' + S.hosts[1] + '/functions/v1/send-email', run = () => fetch(FN, {method: 'POST', headers: {'Content-Type': 'application/json'}, body: '{"kind":"email_list"}'});
    const got = () => P.calls.filter(c => c.path === '/api/customer-tickets'), row = q => S.psql(`select ${q} from public.feedback where message like 'The bus story%'`), later = () => S.psql(`update public.feedback set ticket_due = now() where ticket_due is not null; update public.feedback_forgets set due = now()`);
    const write = async t => { await ravi.goto(O + '/feedback'); await ravi.check('[name=kind][value=complaint]'); await ravi.fill('#t', t); await ravi.click('#go'); await soon('the person is thanked', () => ravi.isVisible('#ok'), () => text(ravi, '#m')); await S.mail(PEOPLE.boss, /^New complaint$/); };
    let ans = [404, {}]; P.calls.length = 0; P.answer = j => j.ref || j.forget ? ans : [200, {ok: true, to: [PEOPLE.boss]}]; S.psql('update public.email_settings set email_list_at = now()'); S.vars.PORTAL_EMAIL_KEY = 'made-up-key';
    await write('The lamp story is too loud'); S.psql('update public.app_settings set customer_tickets = true where id = 1'); await run(); ok('switched off, nothing leaves, and it stays here afterwards', !got().length, got());
    delete S.vars.PORTAL_EMAIL_KEY; await write('The bus story stops halfway'); ok('a site without the key (the test site) sends nothing', !got().length && row('ticket_tried_at is null') === 't', got());
    S.vars.PORTAL_EMAIL_KEY = 'made-up-key'; await run(); await soon('with the portal down it is tried, and kept for later', () => got().length === 1 && row('ticket is null and ticket_due > now()') === 't', () => got());
    ok('an ordinary day of the portal being down alerts nobody', !(await S.mail(PEOPLE.boss, /^Site error/, 800))); await run(); await sleep(400); ok('not tried again before it is due', got().length === 1);
    ans = [200, {ok: true, ticket: 'WISE-901', created: true}]; later(); await run(); await soon('the next run hands it over', () => row('ticket') === 'WISE-901', () => got());
    const {path: _, key, ...b} = got()[1]; ok('the same reference both times, with the key', got()[0].ref === b.ref && key === 'Bearer made-up-key'); ok('only the agreed fields, and nothing about the writer', Object.keys(b).sort().join() === 'at,kind,link,ref,text' && b.kind === 'complaint' && b.text === 'The bus story stops halfway' && !JSON.stringify(b).includes('ravi') && !JSON.stringify(b).includes(row('user_id')), b);
    await boss.goto(b.link.replace('https://waysofwise.com', O)); await boss.reload(); await soon('the ticket\'s link opens that message, with its number', async () => /bus story[^]*WISE-901/.test(await text(boss, '#fbList .fb.at')), () => text(boss, '#fbList'));
    S.psql(`delete from public.feedback where message like 'The bus story%'`); ans = [503, {}]; later(); await run(); await soon('deleted here: the portal is asked to forget it', () => got().at(-1).forget === b.ref, () => got().at(-1)); await sleep(200); ok('and again until it has', S.psql('select count(*) from public.feedback_forgets') === '1');
    ans = [200, {ok: true, found: true}]; later(); await run(); await soon('then nothing of it is left', () => S.psql('select count(*) from public.feedback_forgets') === '0');
    ans = [400, {ok: false}]; await write('The bus story is a wrongly made one'); await soon('a refused one is not sent again', () => row('ticket_due is null and ticket_tried_at is not null') === 't'); ok('and the admins hear of it', !!(await S.mail(PEOPLE.boss, /^Site error: The WonderApps portal refused/)));
    S.psql(`update public.app_settings set customer_tickets = false where id = 1; delete from public.feedback where kind = 'complaint'; delete from public.feedback_forgets; delete from public.site_errors`); delete S.vars.PORTAL_EMAIL_KEY; P.answer = null;
  });

  await story('Watch without internet', async () => {
    const p = await phone('Ravi\'s app'); await p.goto(O + '/account?mode=login'); await p.click('#magic'); await p.fill('#email', PEOPLE.ravi); await p.click('#sub'); await p.goto(confirmLink(await S.mail(PEOPLE.ravi, /confirm|link/i))); await soon('Ravi signs in on the app', home(p), () => at(p));
    await p.evaluate(() => navigator.serviceWorker.ready.then(() => true)); await p.goto(O + '/season?s=1#ep07'); await p.waitForSelector('#ep07 .stage video'); await p.click('#ep07 .rail .qb'); await p.click('.qm [data-off]');
    await soon('a story is saved', () => p.evaluate(async () => (await WOTW_OFFLINE.list()).some(m => m.id === 'ep07' && m.ready)), () => text(p, '#ep07 .stage'), 20000); await p.goto(O + '/library'); await soon('the library shows it', async () => await p.locator('#off .card').count() === 1);
    await p.context().setOffline(true); await p.goto(O + '/').catch(() => {}); await soon('with no internet, Home leads to the saved stories', async () => at(p) === '/library#s-off' && await p.locator('#off .card').count() === 1, () => at(p));
    await p.click('#off .card a'); await p.waitForURL(/#ep07$/); await play(p, 'and the saved one plays', 'ep07'); await p.context().setOffline(false); await p.context().close();
  });

  await story('The numbers for the WonderApps dashboard', async () => {
    const {generateKeyPairSync, sign} = require('crypto'), pair = () => generateKeyPairSync('ed25519'), k = pair(), now = () => Math.floor(Date.now() / 1000);
    const ask = async (ts, key = k.privateKey, what = 'GET /api/stats ') => fetch(O + '/api/stats', {headers: ts ? {Authorization: `Bearer ${ts}.${sign(null, Buffer.from(what + ts), key).toString('base64url')}`} : {}});
    const spki = k.publicKey.export({type: 'spki', format: 'der'}), set = v => { S.vars.WONDERAPPS_STATS_PUBLIC_KEY = v; };
    ok('everyone is refused until the key is set', (await ask(now())).status === 401); set('not a key'); ok('and with a broken one', (await ask(now())).status === 401);
    for (const [form, v] of [['raw base64url', spki.subarray(12).toString('base64url')], ['hex', spki.subarray(12).toString('hex')], ['PEM', k.publicKey.export({type: 'spki', format: 'pem'})], ['SPKI base64', spki.toString('base64')]]){ set(v); ok(`the key works as ${form}`, (await ask(now())).status === 200); }
    ok('no signature: refused', (await ask()).status === 401); ok('another key: refused', (await ask(now(), pair().privateKey)).status === 401); ok('another request\'s signature: refused', (await ask(now(), k.privateKey, 'GET /api/other ')).status === 401);
    ok('6 minutes old: refused', (await ask(now() - 360)).status === 401); ok('4 minutes old: fine', (await ask(now() - 240)).status === 200); ok('dated ahead: refused', (await ask(now() + 200)).status === 401);
    // addresses that can't be real are not counted, so these people get a made-up one for this one request
    const move = (a, b) => S.psql(`update auth.users set email = replace(email, '@${a}', '@${b}') where email like '%@${a}' and email <> '${PEOPLE.boss}'`);
    ok('test addresses are not counted', (await (await ask(now())).json()).accounts.total === +S.psql("select count(*) from public.profiles p join auth.users u on u.id = p.id where not p.is_admin and u.email_confirmed_at is not null and u.email not like '%.test'"));
    move('example.test', 'made-up.local'); const r = await ask(now()); move('made-up.local', 'example.test'); const j = await r.json(), whole = v => v === null || Number.isInteger(v), nums = o => Object.values(o).every(v => typeof v === 'object' && v ? nums(v) : typeof v === 'string' || whole(v));
    ok('never kept by a cache', r.headers.get('cache-control') === 'no-store'); ok('the agreed fields', Object.keys(j).join() === 'asOf,episodes,accounts,activeViewers,episodesWatched,feedback,daily', Object.keys(j)); ok('whole numbers or null', nums(j));
    ok('8 series, adding up to the totals', j.episodes.series.length === 8 && ['live', 'planned'].every(x => j.episodes[x] > 0 && j.episodes[x] === j.episodes.series.reduce((a, s) => a + s[x], 0)), j.episodes);
    ok('the same accounts as the database: confirmed, without admins', j.accounts.total === +S.psql('select count(*) from public.profiles p join auth.users u on u.id = p.id where not p.is_admin and u.email_confirmed_at is not null') && j.accounts.total > 1, j.accounts); ok('the feedback Ravi sent', j.feedback.received === 1 && j.feedback.open === 1, j.feedback);
    ok('no emails or feedback text', !/@|moon/i.test(JSON.stringify(j)));
  });

  await story('Robot check', async () => {
    await boss.goto(O + '/admin#settings'); await boss.reload(); await soon('the settings open', () => boss.isVisible('#rkForm')); await boss.fill('#rkKey', '0xAAAAtestkey_1'); await boss.click('#rkSave'); await soon('an admin saves the site key', async () => /^Saved/.test(await text(boss, '#rkOut')), () => text(boss, '#rkOut'));
    // Cloudflare's script is pretend here: it hands out a pass at once
    const p = await phone('Ravi, checked'), sent = []; let loaded = 0; await p.route('https://challenges.cloudflare.com/**', r => { loaded++; return r.fulfill({contentType: 'text/javascript', body: `window.turnstile = {render(b, o){ setTimeout(() => o.callback('pass-for-' + o.sitekey), 20); return 1; }, remove(){}}`}); });
    p.on('request', r => { if (/\/auth\/v1\/(otp|token|signup|recover)/.test(r.url())) sent.push([/v1\/(\w+)/.exec(r.url())[1], ((r.postDataJSON() || {}).gotrue_meta_security || {}).captcha_token]); });
    await p.goto(O + '/account?mode=login'); await soon('the form shows', () => p.isVisible('#f')); ok('nothing of Cloudflare is loaded before the form is sent', !loaded);
    await logIn(p, PEOPLE.ravi, 'not-it-at-all'); await soon('logging in', async () => /don't match/.test(await text(p, '#msg'))); await p.click('#forgot'); await p.click('#sub'); await soon('a new password', () => p.isVisible('#sent'));
    await p.goto(O + '/account?mode=login'); await p.click('#magic'); await p.fill('#email', PEOPLE.ravi); await p.click('#sub'); await soon('a magic link', () => p.isVisible('#sent')); await p.goto(O + '/account?mode=signup'); await join(p, 'R', PEOPLE.ravi, 'some-pass-12'); await soon('and joining', async () => /already have/.test(await text(p, '#msg')));
    ok('each carry the pass to the sign-in server', ['token', 'recover', 'otp', 'signup'].every(k => sent.some(s => s[0] === k)) && sent.every(s => s[1] === 'pass-for-0xAAAAtestkey_1'), sent);
    await p.unroute('https://challenges.cloudflare.com/**'); await p.route('https://challenges.cloudflare.com/**', r => r.abort()); await logIn(p, PEOPLE.ravi, 'not-it-at-all'); await soon('a blocked check doesn\'t freeze the form', async () => /don't match/.test(await text(p, '#msg')), () => text(p, '#msg')); await p.context().close();
    await boss.fill('#rkKey', ''); await boss.click('#rkSave'); await soon('emptying the key stops it', async () => await text(boss, '#rkState') === 'Off'); ok('both emails arrive', !!(await S.mail(PEOPLE.ravi, /password/i)) && !!(await S.mail(PEOPLE.ravi, /link/i))); S.outside = S.outside.filter(h => h !== 'challenges.cloudflare.com');
  });

  await story('Change the password', async () => {
    const open = async p => { await p.goto(O + '/account'); await p.click('#cp-b'); await p.waitForSelector('#cpf'); }, change = async (p, now, pw) => { await p.fill('#cpo', now); await p.fill('#cpn', pw); await p.click('#cpgo'); }, says = p => text(p, '#cpmsg');
    const p = await phone('Ravi, no password yet'); await p.goto(O + '/account?mode=login'); await p.click('#magic'); await p.fill('#email', PEOPLE.ravi); await p.click('#sub'); await p.goto(confirmLink(await S.mail(PEOPLE.ravi, /link/i))); await soon('someone who joined by magic link signs in', home(p), () => at(p));
    await open(p); if (SHOTS) await p.screenshot({path: path.join(SHOTS, 'change-password.png')}); await p.click('#cpmail'); await soon('and can ask for a link to make a password', async () => /We sent a link/.test(await says(p)), () => says(p));
    await p.goto(confirmLink(await S.mail(PEOPLE.ravi, /password/i))); await soon('which asks for one', () => p.isVisible('#rec'), () => at(p)); await p.fill('#npw', 'ravi-pass-1'); await p.click('#rf .go'); await soon('and saves it', home(p), () => text(p, '#rmsg'));
    const q = await phone('Ravi, other device'); await logIn(q, PEOPLE.ravi, 'ravi-pass-1'); await soon('it works on another device', home(q), () => text(q, '#msg'));
    const signIns = () => S.psql(`select count(*) from auth.sessions where user_id = (select id from auth.users where email = '${PEOPLE.ravi}')`), hash = () => S.psql(`select encrypted_password from auth.users where email = '${PEOPLE.ravi}'`), was = hash(), had = signIns();
    await open(p); await change(p, '', 'ravi-pass-2'); ok('the current password must be typed', /current password first/.test(await says(p))); await change(p, 'ravi-pass-1', 'short'); ok('a short new one is refused', /at least 8/.test(await says(p))); await change(p, 'ravi-pass-1', 'ravi-pass-1'); ok('and the same one', /different one/.test(await says(p)));
    await change(p, 'not-it-at-all', 'ravi-pass-2'); await soon('a wrong current password is refused, in plain words', async () => /not your current password/.test(await says(p)), () => says(p)); ok('and changes nothing', hash() === was && signIns() === had);
    await change(p, 'ravi-pass-1', 'ravi-pass-2'); await soon('the right one changes it', async () => /is changed/.test(await says(p)), () => says(p)); ok('the form is gone, with what was typed', !(await p.isVisible('#cpf')) && !(await p.inputValue('#cpo')) && !(await p.inputValue('#cpn'))); ok('only this device is still signed in', signIns() === '1', signIns());
    await p.goto(O + '/library'); await soon('and it stays signed in', async () => /Signed in as/.test(await text(p, '#who')), () => at(p)); await q.goto(O + '/library'); await soon('the other device has to log in again', () => /mode=login/.test(at(q)), () => at(q));
    await logIn(q, PEOPLE.ravi, 'ravi-pass-1'); await soon('the old password no longer works', async () => /don't match/.test(await text(q, '#msg')), () => at(q)); await logIn(q, PEOPLE.ravi, 'ravi-pass-2'); await soon('the new one does', home(q), () => text(q, '#msg')); await q.context().close();
    // with the robot check on (a pretend Cloudflare): each request carries its pass, and its box shows inside this form, not in the hidden log-in form
    await boss.fill('#rkKey', '0xAAAAtestkey_1'); await boss.click('#rkSave'); await soon('with the robot check on', async () => /^Saved/.test(await text(boss, '#rkOut')), () => text(boss, '#rkOut'));
    const sent = []; await p.route('https://challenges.cloudflare.com/**', r => r.fulfill({contentType: 'text/javascript', body: `window.seen = []; window.turnstile = {render(b, o){ seen.push(!!b.closest('#cpf') && !!b.offsetParent); setTimeout(() => o.callback('pass-for-' + o.sitekey), 20); return 1; }, remove(){}}`}));
    p.on('request', r => { if (r.method() === 'POST' && /\/auth\/v1\/(token\?grant_type=password|recover)/.test(r.url())) sent.push([/v1\/(\w+)/.exec(r.url())[1], ((r.postDataJSON() || {}).gotrue_meta_security || {}).captcha_token]); });
    await open(p); await change(p, 'ravi-pass-2', 'ravi-pass-3'); await soon('the password changes too', async () => /is changed/.test(await says(p)), () => says(p)); await p.click('#cp-b'); await p.click('#cp-b'); await p.click('#cpmail'); await soon('and the link can be asked for', async () => /We sent a link/.test(await says(p)), () => says(p)); ok('it arrives', !!(await S.mail(PEOPLE.ravi, /password/i)));
    ok('each with a pass', sent.length === 2 && sent.every(s => s[1] === 'pass-for-0xAAAAtestkey_1'), sent); ok('and the box in view', (await p.evaluate(() => seen)).join() === 'true,true', await p.evaluate(() => seen));
    await boss.fill('#rkKey', ''); await boss.click('#rkSave'); await soon('the check is off again', async () => await text(boss, '#rkState') === 'Off'); S.outside = S.outside.filter(h => h !== 'challenges.cloudflare.com'); await p.context().close();
  });

  await story('Admin: branding', async () => {
    const fs2 = require('fs'), out = fs2.mkdtempSync(path.join(require('os').tmpdir(), 'wotw-brand-')), built = f => fs2.readFileSync(path.join(out, f), 'utf8'), {build} = require('../../../lib/brand-build.js');
    await boss.goto(O + '/admin#branding'); await boss.reload(); await soon('the branding opens with today\'s name', async () => await boss.inputValue('#brName') === 'The Ways of the Wise' && await text(boss, '#brState') === 'Saved', () => text(boss, '#brOut'));
    if (SHOTS) await boss.screenshot({path: path.join(SHOTS, 'branding-before.png'), fullPage: true});
    await boss.fill('#brName', 'Tom & Co\'s Tales'); await boss.fill('#brTag', 'Tales for everyone.'); await boss.fill('#brMail', 'hi@example.test'); await boss.fill('#brC_button', '#66e0ff'); await boss.selectOption('#brF_name', 'Fredoka');
    await boss.setInputFiles('#brLogo', {name: 'logo.svg', mimeType: 'image/svg+xml', buffer: Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100"><rect width="200" height="100" rx="20" fill="#0a8"/></svg>')});
    await soon('the preview follows', async () => await text(boss, '#brTopName') === 'Tom & Co’s Tales' && /^data:/.test(await boss.getAttribute('#brTopLogo', 'src')) && /^data:image\/jpeg/.test(await boss.getAttribute('#brShareNow', 'src'))); if (SHOTS) await boss.screenshot({path: path.join(SHOTS, 'branding.png'), fullPage: true});
    await boss.fill('#brC_bg', '#ffffff'); await boss.click('#brSave'); await soon('a white background is refused', async () => /must be dark/.test(await text(boss, '#brOut'))); await boss.fill('#brC_bg', '#101a2c');
    await boss.click('#brSave'); await soon('it is saved', async () => /^Saved/.test(await text(boss, '#brOut')), () => text(boss, '#brOut')); const pics = JSON.parse(S.psql('select public.branding()')).files; ok('with every picture made', ['logo', 'icon-512', 'icon-192', 'icon-180', 'icon-48', 'maskable-512', 'email-logo', 'share'].every(n => pics[n]), pics);
    await build(out); ok('the next build puts it on the pages', /<title>Tom &amp; Co’s Tales<\/title>/.test(built('index.html')) && !/Ways of the Wise/.test(built('index.html')) && /--bg:#101a2c/.test(built('site.css')) && JSON.parse(built('manifest.webmanifest')).short_name === 'Tom & Co’s Tales' && built('index.html').includes('/img/brand/logo-'));
    await boss.click('#tabMail'); await soon('the email preview has it', async () => /Tom &amp; Co’s Tales/.test(await boss.getAttribute('#tPrev', 'srcdoc')) && /#66e0ff/.test(await boss.getAttribute('#tPrev', 'srcdoc'))); await boss.selectOption('#tKind', 'recovery'); await boss.click('#tTest');
    const m = await S.mail(PEOPLE.boss, /password for Tom & Co’s Tales/); ok('emails use the new name, colour and logo at once', m && /Tom &amp; Co’s Tales/.test(m.html) && /#66e0ff/.test(m.html) && /src="cid:logo"/.test(m.html) && m.pictures === 1 && !/Ways of the Wise/.test(m.html), m && m.html.slice(0, 700));
    await boss.click('#tabBrand'); await boss.uncheck('#brMailLogo'); await boss.click('#brSave'); await soon('the logo can be left out of emails', async () => S.psql(`select settings ->> 'email_logo' from public.branding`) === 'false'); await soon('saved', async () => /^Saved/.test(await text(boss, '#brOut')));
    await boss.click('#tabMail'); await boss.click('#tTest'); const n = await S.mail(PEOPLE.boss, /password for Tom/); ok('then none is sent', n && !/cid:/.test(n.html) && n.pictures === 0);
    await boss.click('#tabBrand'); await boss.click('#brReset'); await boss.click('#brReset'); await soon('one button brings the original back', async () => S.psql(`select settings::text || (select count(*) from public.branding_files) from public.branding`) === '{}0', () => text(boss, '#brOut'));
    await soon('on the page too', async () => await boss.inputValue('#brName') === 'The Ways of the Wise' && await text(boss, '#brState') === 'Saved'); await build(out); ok('and in the build', built('index.html') === fs2.readFileSync(path.join(__dirname, '../../../index.html'), 'utf8')); fs2.rmSync(out, {recursive: true, force: true});
  });

  await story('Two-step sign-in for admins', async () => {
    const other = await phone('admin\'s phone'); await logIn(other, PEOPLE.boss, 'boss-pass-1'); await soon('the admin is signed in on two devices', home(other));
    await boss.goto(O + '/admin#settings'); await boss.reload(); await soon('the settings say where the recovery codes come from', async () => /8 recovery codes/.test(await text(boss, '#tsHow'))); await boss.click('#tsOn'); await soon('recovery codes come first, in view', async () => (await boss.evaluate(() => { const r = document.getElementById('tsList').getBoundingClientRect(), h = document.querySelector('#tsCodes h2').getBoundingClientRect(); return h.top >= 56 && r.bottom <= innerHeight; })) && (await text(boss, '#tsList')).trim().split(/\s+/).length === 8 && !(await boss.isVisible('#tsForm')), () => text(boss, '#tsOut'));
    if (SHOTS) await boss.screenshot({path: path.join(SHOTS, 'codes.png')});
    const codes = (await text(boss, '#tsList')).trim().split(/\s+/); await boss.reload(); await soon('leaving half way locks nobody out', () => boss.isVisible('#tsOn')); await boss.click('#tsOn'); await soon('starting again gives new codes', async () => (await boss.isVisible('#tsCodes')) && !(await text(boss, '#tsList')).includes(codes[0]));
    const mine = (await text(boss, '#tsList')).trim().split(/\s+/); const [file] = await Promise.all([boss.waitForEvent('download'), boss.click('#tsFile')]); const kept = fs.readFileSync(await file.path(), 'utf8'); ok('they can be kept as a file', mine.every(c => kept.includes(c))); await boss.click('#tsSaved'); ok('they stay on the page until it is on', (await text(boss, '#tsList')).includes(mine[0])); await soon('then the picture to scan', () => boss.evaluate(() => { const i = document.getElementById('tsQr'); return i.complete && i.naturalWidth > 0; }));
    if (SHOTS) await boss.screenshot({path: path.join(SHOTS, 'scan.png')});
    const key = await text(boss, '#tsKey'); await boss.fill('#tsCode', '000000'); await boss.click('#tsGo'); await soon('a wrong code doesn\'t switch it on', async () => /not right/.test(await text(boss, '#tsOut'))); await boss.fill('#tsCode', totp(key)); await boss.click('#tsGo');
    await soon('the right one does', async () => /^On · 8/.test(await text(boss, '#tsState')), () => text(boss, '#tsOut')); ok('and the codes leave the page', !(await boss.isVisible('#tsCodes'))); await boss.reload(); await soon('this device stays in', () => boss.isVisible('#atabs'));
    await other.goto(O + '/library'); await soon('the other device has to log in again', () => /mode=login/.test(at(other)), () => at(other)); await logIn(other, PEOPLE.boss, 'boss-pass-1'); await soon('which works, for watching', home(other), () => text(other, '#msg'));
    ok('but not for admin work', await other.evaluate(async () => (await (await WOTW_AUTH.client()).rpc('admin_usage', {days: 30})).error.code) === '42501' && await other.evaluate(async () => (await fetch('/api/paywall?check=1', {headers: {Authorization: 'Bearer ' + await WOTW_AUTH.token()}})).status) !== 200);
    await other.goto(O + '/admin'); await soon('the admin page asks for the code', async () => await other.isVisible('#step2') && !(await other.isVisible('#atabs'))); if (SHOTS) await other.screenshot({path: path.join(SHOTS, 'step2.png')});
    await other.fill('#s2c', '000000'); await other.click('#s2b'); await soon('a wrong one is refused', async () => /not right/.test(await text(other, '#s2o'))); await other.fill('#s2c', totp(key)); await other.click('#s2b'); await soon('the right one opens it', () => other.isVisible('#atabs'), () => text(other, '#s2o'));
    const c = await phone('admin, new password'); await logIn(c, PEOPLE.boss, 'boss-pass-1'); await soon('changing the password from the account page', home(c), () => text(c, '#msg')); await c.goto(O + '/account'); await c.click('#cp-b'); await c.fill('#cpo', 'boss-pass-1'); await c.fill('#cpn', 'boss-pass-1b'); await c.click('#cpgo');
    await soon('asks for the code', () => c.isVisible('#cpcl'), () => text(c, '#cpmsg')); await c.fill('#cpc', '000000'); await c.click('#cpgo'); await soon('refuses a wrong one', async () => /not right/.test(await text(c, '#cpmsg')), () => text(c, '#cpmsg')); await c.fill('#cpc', totp(key)); await c.click('#cpgo'); await soon('and saves with the right one', async () => /is changed/.test(await text(c, '#cpmsg')), () => text(c, '#cpmsg')); await c.context().close();
    await other.context().close(); const p = await phone('admin, lost phone'); await p.goto(O + '/account?mode=login'); await p.click('#forgot'); await p.fill('#email', PEOPLE.boss); await p.click('#sub'); await p.goto(confirmLink(await S.mail(PEOPLE.boss, /password/i))); await soon('a reset link opens the form', () => p.isVisible('#rec'));
    await p.fill('#npw', 'boss-pass-2'); await p.click('#rf .go'); await soon('changing the password needs the code too', () => p.isVisible('#rcl'), () => text(p, '#rmsg')); await p.fill('#rc', codes[0]); await p.click('#rf .go'); await soon('an old recovery code is refused', async () => /not right/.test(await text(p, '#rmsg')), () => text(p, '#rmsg'));
    await p.fill('#rc', mine[0].toUpperCase()); await p.click('#rf .go'); await soon('a current one works, and the password is saved', home(p), () => text(p, '#rmsg')); await p.goto(O + '/admin'); await soon('and the admin portal opens, with two-step sign-in off', () => p.isVisible('#atabs')); await p.click('#tabSet'); await soon('ready to be set up again', () => p.isVisible('#tsOn')); await p.context().close();
  });

  await story('The updated privacy page', async () => {
    const listed = () => S.psql(`select concat_ws('|', name, email) from wonderapps_dashboard.users_list where sign_in_method = 'Google'`), move = (a, b) => S.psql(`update auth.users set email = replace(email, '@${a}', '@${b}') where email = '${PEOPLE.gita.split('@')[0]}@${a}'`);
    const sum = async p => { await p.waitForSelector('.gt input'); const [x, y] = (await text(p, '.gt .q')).match(/\d+/g).map(Number); await p.locator('.gt input').first().fill(String(x * y)); await p.keyboard.press('Enter'); };
    // the pretend Google makes an account by email link, so give it the kind of sign-in the real one leaves
    S.psql(`delete from auth.identities where user_id = (select id from auth.users where email = '${PEOPLE.gita}'); insert into auth.identities (provider_id, user_id, identity_data, provider, created_at, updated_at) select 'g-1', id, '{"sub":"g-1"}', 'google', now(), now() from auth.users where email = '${PEOPLE.gita}'`);
    S.psql(`update public.profiles set created_at = '2026-12-01', tickets_told_at = null where email in ('${PEOPLE.gita}', '${PEOPLE.ravi}')`);   // members from before the change
    const p = await phone('Gita'); await p.goto(O + '/account?mode=login'); await p.click('#g'); await soon('a Google member is asked on Home', () => p.isVisible('.pask [data-agree=yes]'));
    const told = who => S.psql(`select tickets_told_at is not null from public.profiles where email like '${who.split('@')[0]}@%'`) === 't';
    ok('in one line, in one bar at the bottom', await p.locator('.pask.bar').count() === 1 && await text(p, '.pask .one') === 'Please agree to our updated privacy page.', await text(p, '.pask')); if (SHOTS) await p.screenshot({path: path.join(SHOTS, 'privacy-ask.png')});
    await p.click('.pask .one a'); await soon('whose link lands on how the name and email from Google are used', () => p.evaluate(() => { const e = document.querySelector(':target'), b = e && e.getBoundingClientRect(); return location.pathname === '/privacy' && !!b && b.top >= 0 && b.top < innerHeight && /if you agree, to show your name and email address to our team/.test(e.textContent); })); if (SHOTS) await p.screenshot({path: path.join(SHOTS, 'privacy-link.png')}); await p.goto(O + '/'); await p.waitForSelector('.pask [data-agree=no]');
    move('example.test', 'made-up.local'); ok('until then the list has no name or email', listed() === '', listed());
    ok('above the tabs, with Feedback clear of it and the page usable', await p.evaluate(() => { const box = s => document.querySelector(s).getBoundingClientRect(), hit = s => { const b = box(s), e = document.elementFromPoint(b.x + b.width / 2, b.y + b.height / 2); return !!e && !!e.closest(s); }; return box('.pask .bs').bottom <= box('.tabbar').top && box('.fbk').bottom <= box('.pask').top && ['.tabbar a', '.fbk', '.pask [data-agree=yes]', '.pask .x', 'main a[href]'].every(hit); })); await p.click('.pask .x'); ok('closing it is not a yes, and the stories are there', !await p.locator('.pask').count() && listed() === '' && !told(PEOPLE.gita)); await p.click('.hi'); await p.evaluate(() => sessionStorage.clear()); await p.goto(O + '/'); await p.click('.pask [data-agree=yes]'); await p.waitForSelector('.gt input'); await p.click('.ws .x'); await soon('closing the sum saves nothing, and the bar is still there', async () => await p.isVisible('.pask [data-agree=no]') && listed() === ''); await p.setViewportSize({width: 1280, height: 800}); await p.waitForTimeout(400); ok('on a computer it is one slim line at the very bottom, clear of Feedback', await p.evaluate(() => { const b = document.querySelector('.pask').getBoundingClientRect(), f = document.querySelector('.fbk').getBoundingClientRect(); return b.height < 90 && Math.round(b.bottom) === innerHeight && f.bottom <= b.top; })); if (SHOTS) { await p.screenshot({path: path.join(SHOTS, 'privacy-ask-computer.png')}); } await p.setViewportSize({width: 412, height: 800});
    await p.click('.pask [data-agree=no]'); await sum(p); await soon('no is saved', async () => /^Saved/.test(await text(p, '.pask'))); await soon('and counts as told about feedback too', () => told(PEOPLE.gita)); await p.click('.pask [data-ok]'); ok('and OK closes it', !await p.locator('.pask').count()); ok('and keeps them out', listed() === '', listed());
    move('made-up.local', 'example.test'); await p.goto(O + '/'); await p.waitForTimeout(1500); ok('nobody is asked twice', !await p.isVisible('.pask'));
    await p.goto(O + '/account'); await soon('Account shows the answer', async () => /can't see/.test(await text(p, '#privAsk'))); await p.click('#privAsk [data-agree=yes]'); await sum(p); await soon('and can change it', async () => /You agreed/.test(await text(p, '#privAsk')));
    move('example.test', 'made-up.local'); ok('then the list has the email', /gita@/.test(listed()), listed()); move('made-up.local', 'example.test'); await p.context().close();
    const r = await phone('Ravi, told'); await logIn(r, PEOPLE.ravi, 'ravi-pass-3'); await soon('someone with an email is told', () => r.isVisible('.pask [data-ok]')); ok('in one line, with nothing to agree to', await r.locator('.pask').count() === 1 && await text(r, '.pask .one') === "We've updated our privacy page." && !await r.locator('[data-agree]').count()); if (SHOTS) await r.screenshot({path: path.join(SHOTS, 'privacy-tell.png')}); await r.click('.pask [data-ok]'); await r.waitForTimeout(800); await r.goto(O + '/'); await r.waitForTimeout(1500); ok('once', !await r.isVisible('.pask')); ok('feedback included', told(PEOPLE.ravi)); S.psql(`update public.profiles set tickets_told_at = null where email = '${PEOPLE.ravi}'`); await r.goto(O + '/'); await soon('someone who only missed the feedback part gets the same line', async () => await text(r, '.pask .one') === "We've updated our privacy page."); await r.click('.pask [data-ok]'); await soon('once too', () => told(PEOPLE.ravi)); await r.context().close();
  });

  await story('Delete the account', async () => {
    await asha.goto(O + '/account'); await logIn(asha, PEOPLE.asha, 'asha-pass-2'); await soon('Asha logs in with the new password', home(asha), () => at(asha)); await asha.goto(O + '/account'); await asha.click('#del-b'); const [a, b] = (await text(asha, '#dzq')).match(/\d+/g).map(Number);
    await asha.fill('#dza', String(a * b + 1)); await asha.fill('#dzw', 'DELETE'); ok('a wrong sum keeps the button off', await asha.isDisabled('#dzgo')); await asha.fill('#dza', String(a * b)); await asha.click('#dzgo');
    await soon('the page says it is deleted', async () => /has been deleted/.test(await text(asha, '#msg')), () => text(asha, '#dzmsg')); ok('the person is gone from the sign-in server and the site', S.psql(`select (select count(*) from auth.users where email = '${PEOPLE.asha}') + (select count(*) from public.profiles where email = '${PEOPLE.asha}')`) === '0');
    const bye = await S.mail(PEOPLE.asha, /is deleted/); ok('one last email says so', bye && bye.html.includes(PEOPLE.asha) && !/\{\{/.test(bye.html), bye && bye.subject); ok('and the address is forgotten', S.psql('select count(*) from public.goodbye_emails') === '0');
    await logIn(asha, PEOPLE.asha, 'asha-pass-2'); await soon('logging in no longer works', async () => /don't match/.test(await text(asha, '#msg')), () => at(asha)); ok('the friend is untouched', S.psql(`select count(*) from public.profiles where email = '${PEOPLE.ravi}'`) === '1');
  });

  console.log(''); await S.mail('nobody@example.test', /./, 0);
  const spare = S.mails.map(m => `${m.to}: ${m.subject}`), odd = spare.filter((m, k) => !/welcome|New user joined/i.test(m) || spare.indexOf(m) !== k);   // each check above took its own email out
  ok('no email is sent twice, or without a reason', !odd.length, odd);
  const loads = S.every.filter(m => !m.html || /<\s*(img|image|link|script|iframe|video|audio|source|object|embed)\b|\b(src|srcset|background|poster)\s*=|\burl\s*\(|@import|display:\s*none/i.test(m.html.replace(/<img src="cid:logo"[^>]*>/, ''))).map(m => m.subject);
  ok(`none of the ${S.every.length} emails loads anything from the web or hides text`, S.every.length > 10 && !loads.length, [...new Set(loads)]);
  ok('no page errors, nothing blocked by the security policy', !faults.length, faults); ok('nothing tried to reach another address', !S.outside.length, [...new Set(S.outside)]);
})().catch(e => { bad++; results.push(['the run could be finished', false, e.message]); console.error(e); }).finally(async () => {
  if (B) await B.close().catch(() => {}); if (S) S.stop(); if (JUNIT) fs.writeFileSync(JUNIT, junit()); console.log(bad ? `\n${bad} of ${n} checks failed` : `\nall ${n} checks passed`); process.exit(bad ? 1 : 0);
});
