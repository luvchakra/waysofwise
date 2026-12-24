/* GET  /api/paywall            -> {"ep05": {"video": true, "audio": false}, ...} (locked parts only; the rest is free)
   GET  /api/paywall?check=1    -> 200 when the signed-in viewer (Authorization: Bearer <Supabase token>) is an admin, else 401
   POST /api/paywall            -> admin only; body {"flags": {...}} replaces all paywall settings */
const {getPaywall, setPaywall, isAdmin} = require('../lib/shared.js');
const {guard} = require('../lib/alert.js');

module.exports = guard('paywall', async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method === 'GET'){
    if (req.query.check) return (await isAdmin(req)) ? res.status(200).json({ok: true}) : res.status(401).json({error: 'not an admin'});
    // public list: let Vercel's edge serve it for 30 s, then refresh in the background
    try { const v = await getPaywall(!!req.query.fresh); res.setHeader('Cache-Control', req.query.fresh ? 'no-store' : 'public, max-age=0, s-maxage=30, stale-while-revalidate=600'); return res.status(200).json(v); } catch(e){ return res.status(503).json({error: 'paywall settings unavailable'}); }
  }
  if (req.method !== 'POST') return res.status(405).json({error: 'method'});
  let body = req.body; if (typeof body === 'string') try { body = JSON.parse(body); } catch(e){ body = null; }
  const inp = body && body.flags; if (!inp || typeof inp !== 'object') return res.status(400).json({error: 'flags missing'});
  const out = {};
  for (const [id, v] of Object.entries(inp)){
    if (!/^(ep\d{2,3}|v\d{2}|s\d{1,2}e\d{2}|wos\d{2,3}|eng\d{2,3}|sci\d{2,3}|cmp\d{2,3}|num\d{2,3}|mon\d{2,3})$/.test(id) || !v || typeof v !== 'object') continue;
    const f = {}; if (v.video === true) f.video = true; if (v.audio === true) f.audio = true;
    if (f.video || f.audio) out[id] = f;
  }
  let saved;
  try { saved = await setPaywall(out, req); } catch(e){ return res.status(e.status || 502).json({error: e.message}); }
  return res.status(200).json(saved || out);
});
