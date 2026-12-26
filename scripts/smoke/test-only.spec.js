const {test, expect} = require('./entry.js');

/* Only on the test site: these try things, so they must never run where the live database is. */
const TEST = 'waysofwise-test.vercel.app';
test.skip(new URL(process.env.SMOKE_URL).hostname !== TEST, 'Only on the test site.');

test('it is the test copy, with the test database', async ({page}) => {
  await page.goto('/');
  await expect(page.locator('#test-site')).toHaveText('TEST');
  expect(await page.evaluate(() => window.WOTW.SUPABASE_URL)).toContain('ditneatukwvhcfbwaqag');
});

test('a wrong password is refused, in plain words', async ({page}) => {
  await page.goto('/account?mode=login');
  await page.fill('#email', 'nobody@example.com'); await page.fill('#pw', 'not-a-password'); await page.click('#sub');
  await expect(page.locator('#msg')).toContainText("don't match");
});

test('joining with a short password is refused', async ({page}) => {
  await page.goto('/account?mode=signup');
  await page.fill('#email', 'nobody@example.com'); await page.fill('#pw', 'short'); await page.click('#sub');
  await expect(page.locator('#msg')).toContainText('at least 8');
});
