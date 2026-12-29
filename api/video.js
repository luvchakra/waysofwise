/* GET /api/video?id=ep05&kind=video|audio[&lang=hi][&download=1]
   Answers {url, ttl} with a short-lived link. 401 when the viewer is not signed in (signed-out visitors
   can't play anything), 402 when that episode's video or audio is behind the paywall and the signed-in
   viewer is not a member. The two locks are separate in every series. Files: <id>.mp4 for video, <id>.m4a for audio.
   Only Whisker keeps an .m4a of every episode. In the other series kind=audio answers the mp4 (the player plays its
   sound) to a viewer who may also watch it. When only the video is locked the mp4 would give the video away, so the
   answer is <id>.m4a, made by production/tools/audio_batch.py for just those episodes; until it is there: 404 {preparing: true}. A dubbed language lives under its
   code in front of the same name: hi/ep01.mp4, hi/vedas/v01.mp4. Same sign-in and paywall rules as English.
   download=1 is for platform admins only (is_admin, i.e. admin_emails): 403 for anyone else. It answers a link that
   saves the file (Content-Disposition: attachment). Downloads are offered only on the admin page, never in the player.
   Admin downloads of an episode that has a Reel copy (R2 reel/<key>, at most 2:59) get that copy, named ...-reel.mp4.
   &variant=text (with download=1) is for the "Full text" download. No such copy is stored (the founder, 2026-12-25): the admin
   page makes it on the spot (fulltext.js) from the plain video link answered here: {url, ttl, name, low}. low holds the
   moments a caption sits low in the picture (R2 times/<key>.json, production/tools/caption_times.py). It starts from the
   Reel copy for Whisker, whose captions always sit at the top; other series from the full-length video low was made for.
   &hls=1 (video, not downloads): when the episode's adaptive-streaming copy is ready (R2 hls/<base>/, made by the
   "Adaptive streaming" workflow) the answer also has {hls: "/api/hls?..."}, a 30-minute signed link to its playlist
   (lib/hls.js). The player prefers it and keeps {url}, the mp4, as the fallback.
   An episode with "flag" in its series list answers 404 to everyone but platform admins until that feature flag is
   switched on (supabase/026_feature_flags.sql, admin page Settings). */
const {getPaywall, isMember, isAdmin, signedIn, presign, flaggedOff} = require('../lib/shared.js');
const {guard} = require('../lib/alert.js');
const HLS = require('../lib/hls.js');
const TTL = 180; // short-lived: a copied link stops working within minutes; the player fetches a fresh one when needed

const r2 = () => { const E = process.env; return E.R2_ACCOUNT_ID && E.R2_ACCESS_KEY_ID && E.R2_SECRET_ACCESS_KEY && E.R2_BUCKET ? {accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET} : null; };

module.exports = guard('video', async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  // only the site's own pages may ask for links: browsers mark cross-site requests, so other sites can't embed or scrape it
  const sfs = req.headers['sec-fetch-site'];
  if (sfs && sfs !== 'same-origin' && sfs !== 'none') return res.status(403).json({error: 'not allowed'});
  const id = String(req.query.id || ''), kind = req.query.kind === 'audio' ? 'audio' : 'video';
  const lang = /^[a-z]{2}$/.test(req.query.lang || '') && req.query.lang !== 'en' ? req.query.lang : '';
  // Whisker: ep05 -> ep05.mp4. Vedas: v01 / s2e01 -> vedas/v01.mp4. Paywall switches work for every series (supabase/004)
  // Superstitions: wos01 -> science/wos01.mp4. The Ways of English: eng01 -> eng/eng01.mp4. The Ways of Science: sci01 -> sci/sci01.mp4.
  // The Ways of Computers: cmp01 -> comp/cmp01.mp4. The Ways of Numbers: num01 -> num/num01.mp4. The Ways of Money: mon01 -> mon/mon01.mp4
  const whisker = /^ep\d{2,3}$/.test(id), vedas = /^(v\d{2}|s\d{1,2}e\d{2})$/.test(id), science = /^wos\d{2,3}$/.test(id), eng = /^eng\d{2,3}$/.test(id), sci = /^sci\d{2,3}$/.test(id), comp = /^cmp\d{2,3}$/.test(id), num = /^num\d{2,3}$/.test(id), mon = /^mon\d{2,3}$/.test(id);
  if (!whisker && !vedas && !science && !eng && !sci && !comp && !num && !mon) return res.status(400).json({error: 'bad id'});
  // behind a feature flag that is still off (admin page, Settings): only platform admins may play it
  if (await flaggedOff(id) && !(await isAdmin(req))) return res.status(404).json({error: 'no such episode'});
  const dl = req.query.download === '1' || req.query.download === 'true';
  if (dl && !(await isAdmin(req))) return res.status(403).json({error: 'downloads are for admins only'});
  let flags = {};
  if (!dl) try { flags = await getPaywall(); } catch(e){ return res.status(503).json({error: 'paywall settings unavailable'}); }
  const lock = flags[id] || {};
  let member = null; const isMem = async () => member === null ? (member = await isMember(req)) : member;
  if (dl); // admin download: the paywall doesn't apply
  else if (lock[kind] && await isMem());
  else if (lock[kind] && await signedIn(req)) return res.status(402).json({error: 'members only', locked: true, kind});
  else if (lock[kind] || !(await signedIn(req))) return res.status(401).json({error: 'join free or sign in to watch', join: true});
  const mp4Sound = !dl && kind === 'audio' && !whisker && (!lock.video || await isMem()); // may watch too: the mp4's own sound
  const text = dl && kind === 'video' && req.query.variant === 'text';
  let key = `${lang ? lang + '/' : ''}${vedas ? 'vedas/' : science ? 'science/' : eng ? 'eng/' : sci ? 'sci/' : comp ? 'comp/' : num ? 'num/' : mon ? 'mon/' : ''}${id}.${kind === 'audio' && !mp4Sound ? 'm4a' : 'mp4'}`, E = process.env;
  if (E.R2_ACCOUNT_ID && E.R2_ACCESS_KEY_ID && E.R2_SECRET_ACCESS_KEY && E.R2_BUCKET){
    const head = k => fetch(presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key: k, expires: 60, method: 'HEAD'}), {method: 'HEAD'}).catch(() => null);
    // Reel copy (the founder 2026-12-19: "when i download from admin portal make it 2 min 59 second"): an episode that runs
    // past 2:59 on the site can have reel/<key>, cut to 2:59; admin downloads get that one.
    let reel = false;
    if (dl && kind === 'video' && !(text && !whisker)){ const h = await head('reel/' + key); if (h && h.status === 200){ key = 'reel/' + key; reel = true; } }
    const name = `waysofwise-${lang ? lang + '-' : ''}${id}${text ? '-full-text' : dl && kind === 'video' ? '-captions' : ''}${reel ? '-reel' : ''}.${kind === 'audio' ? 'm4a' : 'mp4'}`;
    const url = presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key, expires: TTL,
      disposition: dl && !text ? `attachment; filename="${name}"` : undefined});
    if (!dl && kind === 'audio' && !whisker && !mp4Sound){ const h = await head(key);
      if (!h || !h.ok) return res.status(404).json({error: 'the audio of this episode is being prepared', preparing: true}); }
    if (text){
      let low = []; try { const r = await fetch(presign({...r2(), key: `times/${key.slice(0, -4)}.json`, expires: 60})); if (r.ok) low = (await r.json()).low || []; } catch(e){}
      return res.status(200).json({url, ttl: TTL, name, low});
    }
    if (req.query.hls === '1' && kind === 'video' && !dl){
      const base = key.slice(0, -4);
      if (await HLS.ready(base)) return res.status(200).json({url, ttl: TTL, hls: HLS.link(base)});
    }
    return res.status(200).json({url, ttl: TTL});
  }
  if (dl) return res.status(503).json({error: 'downloads need R2 storage'});
  if (E.PUBLIC_VIDEO_BASE) return res.status(200).json({url: E.PUBLIC_VIDEO_BASE.replace(/\/?$/, '/') + key, ttl: TTL});
  return res.status(503).json({error: 'video storage not configured'});
});
