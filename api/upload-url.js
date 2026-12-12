/* TEMPORARY (preview branch only, never merged): hands out a 1-hour R2 upload link for a Ways of Science video.
   GET /api/upload-url?k=<secret>&key=science/wos01.mp4 -> {url}. The secret is checked by its SHA-256 hash. */
const crypto = require('crypto');
const {presign} = require('../lib/shared.js');
const HASH = '0375ae70a554f7ba7118d0e89968545195839db648460ca6fe19a31efbecc66d';
module.exports = (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  const k = String(req.query.k || ''), key = String(req.query.key || '');
  if (crypto.createHash('sha256').update(k).digest('hex') !== HASH) return res.status(403).json({error: 'no'});
  if (!/^science\/wos\d{2,3}\.mp4$/.test(key)) return res.status(400).json({error: 'bad key'});
  const E = process.env;
  const url = presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key, expires: 3600, method: 'PUT'});
  res.status(200).json({url});
};
