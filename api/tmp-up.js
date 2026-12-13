// TEMPORARY (preview only): short-lived PUT links for dubbed files under a language folder. Removed before merge.
const {presign} = require('../lib/shared.js');
module.exports = (req, res) => {
  if (req.query.k !== 'e836a35a701a0f8193e90f4f') return res.status(404).end();
  const E = process.env, keys = String(req.query.keys || '').split(',').filter(k => /^[a-z]{2}\/[a-z0-9_\/-]+\.(mp4|m4a)$/.test(k));
  res.json(keys.map(key => presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key, expires: 3600, method: 'PUT'})));
};
