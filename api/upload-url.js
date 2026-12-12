/* Temporary helper for loading episode files into the private R2 bucket.
   POST /api/upload-url?key=ep05.mp4 with header x-upload-key: <UPLOAD_KEY env var>
   -> {"url": "<presigned PUT link, 15 min>"}. Off (404) unless UPLOAD_KEY is set (32+ characters).
   Remove the UPLOAD_KEY env var when uploads are done. */
const crypto = require('crypto');
const {presign} = require('../lib/shared.js');
module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  const E = process.env, want = E.UPLOAD_KEY || '';
  if (want.length < 32) return res.status(404).json({error: 'not found'});
  const a = crypto.createHash('sha256').update(want).digest(), b = crypto.createHash('sha256').update(String(req.headers['x-upload-key'] || '')).digest();
  if (req.method !== 'POST' || !crypto.timingSafeEqual(a, b)) return res.status(401).json({error: 'no'});
  const key = String(req.query.key || '');
  if (!/^(ep\d{2,3}|vedas\/(v\d{2}|s\d{1,2}e\d{2}))\.(mp4|m4a)$/.test(key)) return res.status(400).json({error: 'bad key'});
  if (!(E.R2_ACCOUNT_ID && E.R2_ACCESS_KEY_ID && E.R2_SECRET_ACCESS_KEY && E.R2_BUCKET)) return res.status(503).json({error: 'R2 not configured'});
  return res.status(200).json({url: presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key, expires: 900, method: 'PUT'})});
};
