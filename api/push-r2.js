/* TEMPORARY (preview branch only, never merged): copies one bundled video (_up/wosNN.mp4) to R2 science/wosNN.mp4.
   GET /api/push-r2?k=<secret>&id=wos14 -> {status, bytes}. */
const crypto = require('crypto'), fs = require('fs'), path = require('path');
const {presign} = require('../lib/shared.js');
const HASH = '0375ae70a554f7ba7118d0e89968545195839db648460ca6fe19a31efbecc66d';
module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  const k = String(req.query.k || ''), id = String(req.query.id || '');
  if (crypto.createHash('sha256').update(k).digest('hex') !== HASH) return res.status(403).json({error: 'no'});
  if (!/^wos\d{2}$/.test(id)) return res.status(400).json({error: 'bad id'});
  const E = process.env, file = path.join(process.cwd(), '_up', id + '.mp4');
  if (!fs.existsSync(file)) return res.status(404).json({error: 'not bundled'});
  const body = fs.readFileSync(file);
  const url = presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key: 'science/' + id + '.mp4', expires: 600, method: 'PUT'});
  const r = await fetch(url, {method: 'PUT', headers: {'Content-Type': 'video/mp4'}, body});
  const head = await fetch(presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key: 'science/' + id + '.mp4', expires: 600, method: 'HEAD'}), {method: 'HEAD'});
  res.status(200).json({put: r.status, bytes: body.length, head: head.status, stored: Number(head.headers.get('content-length'))});
};
