const {test, expect, closed} = require('./entry.js');

/* The parts behind the pages. */
test('it is the version being released', async ({ask}) => {
  test.skip(!process.env.RELEASE_SHA, 'No version to compare with.');
  const {version} = await (await ask('/api/version')).json();
  expect(version).toBe(process.env.RELEASE_SHA.slice(0, 12));
});

test('a build that is not live yet is closed to everyone else', async ({playwright}) => {
  test.skip(!closed, 'This address is open to everyone.');
  const c = await playwright.request.newContext(); const r = await c.get(process.env.SMOKE_URL + '/', {maxRedirects: 0});
  expect([302, 307, 401, 403]).toContain(r.status()); await c.dispose();
});

test('the site reads its database', async ({ask}) => {
  const r = await ask('/api/paywall?fresh=1');
  expect(r.status()).toBe(200);
  expect(typeof await r.json()).toBe('object');
});

for (const path of ['/api/video?id=ep01', '/api/paywall?check=1', '/api/stats'])
  test(`${path} is refused without signing in`, async ({ask}) => { expect((await ask(path)).status()).toBe(401); });

test('every episode list can be read, and a newest episode has a page to share', async ({ask}) => {
  for (const list of ['episodes', 'vedas', 'science', 'sci', 'eng', 'comp', 'num', 'mon']){
    const r = await ask(`/${list}.json`); expect(r.status(), list).toBe(200);
    const all = (await r.json()).filter(e => e.video), out = e => !e.added || Date.parse(e.added) <= Date.now();   // later ones wait for their Sunday
    const live = all.filter(out), later = all.find(e => !out(e) && Date.parse(e.added) > Date.now() + 36e5); expect(live.length, list).toBeGreaterThan(0);
    if (later) expect((await ask('/e/' + later.id)).status(), later.id + ' is not out yet').not.toBe(200);
    if (list !== 'episodes' && list !== 'mon') continue;   // one page makes them all: the first and the last list are enough
    const e = await ask('/e/' + live.at(-1).id); expect(e.status(), list).toBe(200); expect(await e.text(), list).toContain('og:image');
  }
});

test('nothing private is on the site', async ({ask}) => {
  for (const path of ['/supabase/setup.sql', '/CLAUDE.md', '/docs/settings.md', '/scripts/release.mjs', '/lib/shared.js', '/vercel.json']) expect((await ask(path)).status(), path).toBe(404);
});

test('the log-in page reaches the sign-in service', async ({page, request}) => {
  await page.goto('/account?mode=login');
  const {SUPABASE_URL: db, SUPABASE_KEY: key} = await page.evaluate(() => window.WOTW);
  expect((await request.get(db + '/auth/v1/health', {headers: {apikey: key}})).status()).toBe(200);
  await expect(page.locator('#email')).toBeVisible(); await expect(page.locator('#pw')).toBeVisible();
});
