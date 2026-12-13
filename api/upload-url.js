/* TEMPORARY (removed before merge): hands out 1-hour R2 upload links for the 18 Vedas videos.
   GET /api/upload-url?k=<secret> -> {urls: {v01: "...", ...}}. The secret is checked by its SHA-256 hash. */
const crypto = require('crypto');
const {presign} = require('../lib/shared.js');
const HASH = 'b4bddc120e960dfde5ad9647b22186834d7f3cebcdea7a997b3bca86926b51b2';
const IDS = ['v01','v02','v03','v04','v05','v06','v07','v08','v09','v10','s2e01','s2e02','s2e03','s2e04','s2e05','s2e06','s2e07','s2e08'];
module.exports = (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (crypto.createHash('sha256').update(String(req.query.k || '')).digest('hex') !== HASH) return res.status(403).json({error: 'no'});
  const E = process.env, urls = {};
  for (const id of IDS) urls[id] = presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key: 'vedas/' + id + '.mp4', expires: 3600, method: 'PUT'});
  res.status(200).json({urls});
};
