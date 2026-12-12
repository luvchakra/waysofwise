/* GET  /api/paywall            -> {"ep05": {"video": true, "audio": false}, ...} (locked parts only; the rest is free)
   GET  /api/paywall?check=1    -> 200 when the x-admin-key header holds the admin password, else 401
   POST /api/paywall            -> admin only; body {"flags": {...}} replaces all paywall settings */
const {getPaywall, setPaywall, isAdmin} = require('../lib/shared.js');

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method === 'GET'){
    if (req.query.check) return isAdmin(req) ? res.status(200).json({ok: true}) : res.status(401).json({error: 'wrong password'});
    try { return res.status(200).json(await getPaywall()); } catch(e){ return res.status(503).json({error: 'paywall settings unavailable'}); }
  }
  if (req.method !== 'POST') return res.status(405).json({error: 'method'});
  if (!isAdmin(req)) return res.status(401).json({error: 'wrong password'});
  let body = req.body; if (typeof body === 'string') try { body = JSON.parse(body); } catch(e){ body = null; }
  const inp = body && body.flags; if (!inp || typeof inp !== 'object') return res.status(400).json({error: 'flags missing'});
  const out = {};
  for (const [id, v] of Object.entries(inp)){
    if (!/^ep\d{2,3}$/.test(id) || !v || typeof v !== 'object') continue;
    const f = {}; if (v.video === true) f.video = true; if (v.audio === true) f.audio = true;
    if (f.video || f.audio) out[id] = f;
  }
  try { await setPaywall(out); } catch(e){ return res.status(e.status || 502).json({error: e.message}); }
  return res.status(200).json(out);
};
