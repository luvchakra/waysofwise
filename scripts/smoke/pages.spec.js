const {test, expect} = require('./entry.js');

/* The pages a parent opens first, signed out. */
for (const path of ['/', '/account?mode=login', '/account?mode=signup', '/parents', '/privacy', '/terms'])
  test(`${path} opens, with a heading and no script error${path === '/' || path === '/account?mode=login' ? ' @phone' : ''}`, async ({page}) => {
    const faults = [];
    page.on('pageerror', e => faults.push(e.message)); page.on('console', m => { if (/Content Security Policy/.test(m.text())) faults.push(m.text()); });
    const r = await page.goto(path);
    expect(r.status()).toBe(200);
    await expect(page.locator('h1:visible, h2:visible').first()).toBeVisible();
    expect(faults).toEqual([]);
  });

/* Signed-out visitors can't play anything (docs/rules/site.md). */
for (const path of ['/library', '/whisker', '/search', '/season?s=1#ep03'])
  test(`${path} asks a visitor to join or log in`, async ({page}) => {
    await page.goto(path);
    await expect(page).toHaveURL(/\/account\b/);
  });
