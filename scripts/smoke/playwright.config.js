/* Quick checks of a site that is already running: the test site, then the version about to go live, then the live site.
   They only read: two of the three use the live database. Nothing here signs in, sends or saves (docs/releases.md).
     npm i --no-save --no-package-lock @playwright/test@1.56.1
     SMOKE_URL=https://waysofwise.com npx playwright test -c scripts/smoke     (CHROMIUM: another browser to use;
   SMOKE_CHANNEL=chrome: the Chrome that is already on the machine, as on GitHub's) */
const path = require('path'), {defineConfig, devices} = require('@playwright/test');
if (!process.env.SMOKE_URL) throw new Error('SMOKE_URL is not set.');

module.exports = defineConfig({
  testDir: __dirname, fullyParallel: true, forbidOnly: !!process.env.CI, retries: 1, timeout: 45000, expect: {timeout: 10000}, globalTimeout: 5 * 60000,
  outputDir: '../../test-results/smoke',
  reporter: [['list'], ['json', {outputFile: path.resolve(process.env.SMOKE_REPORT || 'test-results/smoke.json')}]],
  use: {baseURL: process.env.SMOKE_URL, serviceWorkers: 'block', channel: process.env.SMOKE_CHANNEL || undefined, launchOptions: {executablePath: process.env.CHROMIUM || undefined}},
  projects: [
    {name: 'desktop', use: {...devices['Desktop Chrome']}},
    {name: 'phone', use: {...devices['Pixel 7']}, testMatch: /pages\.spec\.js/, grep: /@phone/}   // the rest of the pages differ only in width
  ]
});
