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
   &variant=clean (with download=1) gives the version with no on-screen text, kept under clean/ in front of the same
   name: clean/ep01.mp4, clean/vedas/v01.mp4, clean/science/wos01.mp4, clean/eng/eng01.mp4, clean/sci/sci01.mp4, clean/comp/cmp01.mp4, clean/num/num01.mp4, clean/mon/mon01.mp4. Answers 404 when there is no clean file yet.
   &variant=text (with download=1) gives the "Full text" version: the captioned video with the player's words burned in
   (series, season and episode, title, moral; production/tools/fulltext.py), kept under text/ in front of the same name:
   text/ep01.mp4, text/vedas/v01.mp4, text/science/wos01.mp4, text/eng/eng01.mp4, text/sci/sci01.mp4, text/comp/cmp01.mp4, text/num/num01.mp4, text/mon/mon01.mp4. 404 when it hasn't been made yet.
   Admin downloads of an episode that has a Reel copy (R2 reel/<key> and reel/text/<key>, at most 2:59; Whisker
   series-rules episodes, production/whisker/framework/SERIES-RULES.md) get that copy, named ...-reel.mp4.
   GET /api/video?list=clean|text (admins only) answers {ids: [...]}: the episodes that have that file.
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
async function variantIds(c, pre){
  const ids = []; let token = '';
  for (let page = 0; page < 10; page++){
    const query = {'list-type': '2', prefix: pre + '/'}; if (token) query['continuation-token'] = token;
    const r = await fetch(presign({...c, key: '', expires: 60, query})); if (!r.ok) throw new Error('list ' + r.status);
    const x = await r.text();
    for (const m of x.matchAll(new RegExp(`<Key>${pre}/(?:vedas/|science/|eng/|sci/|comp/|num/|mon/)?([a-z0-9]+)\\.mp4</Key>`, 'g'))) ids.push(m[1]);
    const t = /<NextContinuationToken>([^<]+)</.exec(x); if (!t || !/<IsTruncated>true/.test(x)) break; token = t[1].replace(/&amp;/g, '&');
  }
  return ids;
}

module.exports = guard('video', async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.query.list === 'clean' || req.query.list === 'text'){
    if (!(await isAdmin(req))) return res.status(403).json({error: 'admins only'});
    const c = r2(); if (!c) return res.status(200).json({ids: []});
    try { return res.status(200).json({ids: await variantIds(c, req.query.list)}); } catch(e){ return res.status(502).json({error: 'could not list ' + req.query.list + ' files'}); }
  }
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
  const variant = dl && kind === 'video' && ['clean', 'text'].includes(req.query.variant) ? req.query.variant : '';
  let key = `${variant ? variant + '/' : ''}${lang ? lang + '/' : ''}${vedas ? 'vedas/' : science ? 'science/' : eng ? 'eng/' : sci ? 'sci/' : comp ? 'comp/' : num ? 'num/' : mon ? 'mon/' : ''}${id}.${kind === 'audio' && !mp4Sound ? 'm4a' : 'mp4'}`, E = process.env;
  if (E.R2_ACCOUNT_ID && E.R2_ACCESS_KEY_ID && E.R2_SECRET_ACCESS_KEY && E.R2_BUCKET){
    const head = k => fetch(presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key: k, expires: 60, method: 'HEAD'}), {method: 'HEAD'}).catch(() => null);
    // Reel copy (Kunal 2026-12-19: "when i download from admin portal make it 2 min 59 second"): an episode that runs
    // past 2:59 on the site can have reel/<key> (and reel/text/<key>), cut to 2:59; admin downloads get that one.
    let reel = false;
    if (dl && kind === 'video' && variant !== 'clean'){ const h = await head('reel/' + key); if (h && h.status === 200){ key = 'reel/' + key; reel = true; } }
    const name = `waysofwise-${lang ? lang + '-' : ''}${id}${variant === 'clean' ? '-clean' : variant === 'text' ? '-full-text' : dl && kind === 'video' ? '-captions' : ''}${reel ? '-reel' : ''}.${kind === 'audio' ? 'm4a' : 'mp4'}`;
    const url = presign({accountId: E.R2_ACCOUNT_ID, accessKeyId: E.R2_ACCESS_KEY_ID, secret: E.R2_SECRET_ACCESS_KEY, bucket: E.R2_BUCKET, key, expires: TTL,
      disposition: dl ? `attachment; filename="${name}"` : undefined});
    if (!dl && kind === 'audio' && !whisker && !mp4Sound){ const h = await head(key);
      if (!h || !h.ok) return res.status(404).json({error: 'the audio of this episode is being prepared', preparing: true}); }
    if (variant && !reel){ const h = await head(key);
      if (!h || h.status === 404) return res.status(404).json({error: `no ${variant === 'text' ? 'full text' : 'clean'} version of this episode yet`}); }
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
