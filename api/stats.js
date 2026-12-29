/* GET /api/stats   counts for the WonderApps dashboard: episodes, accounts, viewers, plays and feedback. Numbers only.
   Authorization: Bearer <unix seconds>.<base64url Ed25519 signature of "GET /api/stats <unix seconds>">, 5 minutes at most.
   The signature is checked by the Supabase function supabase/functions/stats, which holds the public key and reads the
   database; this file adds the episode counts. 401 for everyone else. null means "can't be counted", never 0.
     live     episodes a viewer can open now (an episode behind a feature flag that is off, or waiting for its Sunday, is not live)
     planned  episodes still to come: the seasons on the series page (its SEASONS list) minus the live ones */
const fs = require('fs'), path = require('path');
const {rpc, SB_URL, SB_KEY} = require('../lib/shared.js');
const {guard} = require('../lib/alert.js');
const SERIES = [
  ['whisker', 'The Ways of Whisker', 'episodes.json', 'whisker.html'],
  ['vedas', 'The Way of Vedas', 'vedas.json', 'vedas.html'],
  ['superstitions', 'The Ways of Superstitions', 'science.json', 'superstitions.html'],
  ['sci', 'The Ways of Science', 'sci.json', 'science.html'],
  ['eng', 'The Ways of English', 'eng.json', 'english.html'],
  ['comp', 'The Ways of Computers', 'comp.json', 'computers.html'],
  ['num', 'The Ways of Numbers', 'num.json', 'numbers.html'],
  ['mon', 'The Ways of Money', 'mon.json', 'money.html']
];
const read = f => { try { return fs.readFileSync(path.join(__dirname, '..', f), 'utf8'); } catch(e){ return ''; } };
const sum = l => l.some(x => x === null) ? null : l.reduce((a, b) => a + b, 0);

/* {season number: episodes} from the page's SEASONS list, or null when it no longer looks as expected */
function seasons(html){
  const list = (/const SEASONS = \[([\s\S]*?)\];\s*\n/.exec(html) || [])[1]; if (!list) return null;
  const rows = list.split('\n').filter(l => l.trim()), out = {};
  for (const l of rows){ const m = /^\s*\{n: (\d+),(?:.*\beps: (\d+)\b)?/.exec(l); if (!m) return null; out[m[1]] = +m[2] || 0; }   // no eps: an open-ended season, nothing to count as planned
  return Object.keys(out).length ? out : null;
}
function count([id, name, file, page], flags){
  let l = null; try { l = JSON.parse(read(file)); } catch(e){}
  if (!Array.isArray(l)) return {id, name, live: null, planned: null};
  const live = l.filter(e => e && e.video && !(Date.parse(e.added) > Date.now()) && (!e.flag || flags[e.flag] === true)), by = {}, S = seasons(read(page));
  for (const e of live){ const s = id === 'whisker' ? Math.ceil(e.n / 12) : e.season || 1; by[s] = (by[s] || 0) + 1; }
  return {id, name, live: live.length, planned: S && sum(Object.keys(S).map(s => Math.max(0, S[s] - (by[s] || 0))))};
}
function episodes(flags){
  const series = SERIES.map(s => count(s, flags));
  return {live: sum(series.map(s => s.live)), planned: sum(series.map(s => s.planned)), series};
}

module.exports = guard('stats', async (req, res) => {
  res.setHeader('Cache-Control', 'no-store'); res.setHeader('X-Robots-Tag', 'noindex');
  if (req.method !== 'GET') return res.status(405).json({error: 'method'});
  const auth = String(req.headers.authorization || '');
  if (!/^Bearer \d{10}\.[A-Za-z0-9_-]{86}(==)?$/.test(auth)) return res.status(401).json({error: 'not allowed'});
  const r = await fetch(`${SB_URL}/functions/v1/stats`, {headers: {Authorization: auth, apikey: SB_KEY}, cache: 'no-store'});
  if (r.status === 401) return res.status(401).json({error: 'not allowed'});
  if (!r.ok) return res.status(503).json({error: 'counts unavailable'});
  const [db, flags] = await Promise.all([r.json(), rpc('feature_flags')]);
  const {accounts, activeViewers, episodesWatched, feedback, daily} = db;
  return res.status(200).json({asOf: new Date().toISOString(), episodes: episodes(flags || {}), accounts, activeViewers, episodesWatched, feedback, daily});
});
module.exports.episodes = episodes;
