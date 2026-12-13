/* GET /api/video?id=ep05&kind=video|audio
   Answers {url, ttl} with a short-lived link. 401 when the viewer is not signed in (signed-out visitors
   can't play anything), 402 when that episode's video or audio is behind the paywall and the
   viewer is not a member. Files: <id>.mp4 for video, <id>.m4a for audio. */
const {getPaywall, isMember, signedIn, presign} = require('../lib/shared.js');
const TTL = 600;

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  const id = String(req.query.id || ''), kind = req.query.kind === 'audio' ? 'audio' : 'video';
  // Whisker: ep05 -> ep05.mp4. Vedas: v01 / s2e01 -> vedas/v01.mp4. Paywall switches work for every series (supabase/004)
  // Science: wos01 -> science/wos01.mp4
  const whisker = /^ep\d{2,3}$/.test(id), vedas = /^(v\d{2}|s\d{1,2}e\d{2})$/.test(id), science = /^wos\d{2,3}$/.test(id);
  if (!whisker && !vedas && !science) return res.status(400).json({error: 'bad id'});
  let flags = {};
  try { flags = await getPaywall(); } catch(e){ return res.status(503).json({error: 'paywall settings unavailable'}); }
  if (flags[id] && flags[id][kind]){ if (!(await isMember(req))) return res.status(402).json({error: 'members only', locked: true, kind}); }
  else if (!(await signedIn(req))) return res.status(401).json({error: 'join free or sign in to watch', join: true});
  const key = `${vedas ? 'vedas/' : science ? 'science/' : ''}${id}.${kind === 'audio' ? 'm4a' : 'mp4'}`, E = process.env;
  if (E.R2_ACCOUNT_ID && E.R2_ACCESS_KEY_ID && E.R2_SECRET_ACCESS_KEY && E.R2_BUCKET){
    const url = presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key, expires: TTL});
    return res.status(200).json({url, ttl: TTL});
  }
  if (E.PUBLIC_VIDEO_BASE) return res.status(200).json({url: E.PUBLIC_VIDEO_BASE.replace(/\/?$/, '/') + key, ttl: TTL});
  return res.status(503).json({error: 'video storage not configured'});
};
