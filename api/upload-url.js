/* TEMPORARY (preview branch only, never merged): 1-hour R2 upload links for re-rendered Science videos.
   GET /api/upload-url?k=<secret>&key=science/wos01.mp4 | clean/science/wos01.mp4 -> {url}. */
const crypto = require('crypto');
const {presign} = require('../lib/shared.js');
const HASH = 'f8aba04e1933cea0200a9443c9cc34f6b1d1231c2d8b3cf5c0b960028a0cbfaf';
module.exports = (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  const k = String(req.query.k || ''), keys = String(req.query.key || '').split(',');
  if (crypto.createHash('sha256').update(k).digest('hex') !== HASH) return res.status(403).json({error: 'no'});
  if (!keys.every(key => /^(clean\/)?science\/wos\d{2,3}\.mp4$/.test(key))) return res.status(400).json({error: 'bad key'});
  const E = process.env, out = {};
  for (const key of keys) out[key] = presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key, expires: Math.min(604800, Math.max(600, Number(req.query.ttl) || 3600)), method: req.query.get === '1' ? 'GET' : 'PUT'});
  res.status(200).json(out);
};
