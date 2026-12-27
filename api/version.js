/* GET /api/version -> {"version": "<first 12 characters of the commit>"}: which version answers here, so the release
   pipeline knows when a new one is in place (docs/releases.md). The test copy gets its commit written in (test_site.py).
   The answer can't change within one version, and Vercel's cache starts empty with each, so it may answer from there: a
   release asks every 3 seconds. Browsers keep nothing. */
const {guard} = require('../lib/alert.js');
const COMMIT = process.env.VERCEL_GIT_COMMIT_SHA || 'local';

module.exports = guard('version', async (req, res) => {
  res.setHeader('Cache-Control', 'public, max-age=0, s-maxage=86400'); res.setHeader('X-Robots-Tag', 'noindex');
  return res.status(200).json({version: COMMIT.slice(0, 12)});
});
