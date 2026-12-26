/* Checks the members-only locks for every series: who gets which file from /api/video for each mix of locks, and what the
   player and the admin page do with it. Runs on every PR (.github/workflows/release-checks.yml); needs no keys and no network.
     node production/tools/paywall_check.js */
const fs = require('fs'), path = require('path'), root = path.join(__dirname, '..', '..');
Object.assign(process.env, {R2_ACCOUNT_ID: 'acc', R2_ACCESS_KEY_ID: 'k', R2_SECRET_ACCESS_KEY: 's', R2_BUCKET: 'b'});
const shared = require(path.join(root, 'lib/shared.js'));
let locks = {}, who = 'out', haveM4a = true, boss = false;
shared.getPaywall = async () => locks; shared.signedIn = async () => who !== 'out'; shared.isMember = async () => who === 'member';
shared.isAdmin = async () => boss; shared.flaggedOff = async () => false;
global.fetch = async u => { if (/\/times\//.test(String(u))) return {ok: true, status: 200, json: async () => ({low: [[1, 2, 0.7]]})}; const ok = !/\.m4a\?/.test(String(u)) || haveM4a; return {ok, status: ok ? 200 : 404}; };
const api = require(path.join(root, 'api/video.js'));
const ask = (id, kind, more = {}) => new Promise((ok, no) => { const r = {setHeader(){}, status(c){ this.c = c; return this; }, json(j){ ok({status: this.c, ...j}); }}; Promise.resolve(api({query: {id, kind, ...more}, headers: {}}, r)).catch(no); });

let bad = 0, n = 0; const is = (what, got, want) => { n++; if (got !== want){ bad++; console.error(`FAIL ${what}: got ${got}, want ${want}`); } };
const file = r => r.status === 200 ? r.url.split('?')[0].split('.').pop() : r.preparing ? 'preparing' : String(r.status);
(async () => {
  for (const id of ['ep01', 'v01', 's2e01', 'wos01', 'eng01', 'sci01', 'cmp01', 'num01', 'mon01']){
    const W = id === 'ep01', snd = W ? 'm4a' : 'mp4';
    for (const [name, L] of [['no lock', {}], ['audio locked', {audio: true}], ['video locked', {video: true}], ['both locked', {video: true, audio: true}]]){
      locks = {[id]: L};
      for (who of ['out', 'free', 'member']) for (const kind of ['video', 'audio']){
        const want = who === 'out' ? '401' : who === 'free' && L[kind] ? '402' : kind === 'video' ? 'mp4' : who === 'free' && L.video ? 'm4a' : snd;
        is(`${id}, ${name}, ${who}, ${kind}`, file(await ask(id, kind)), want);
      }
    }
    if (!W){ locks = {[id]: {video: true}}; who = 'free'; haveM4a = false; is(`${id}, free audio not made yet`, file(await ask(id, 'audio')), 'preparing'); haveM4a = true; }
  }
  // "Full text" is made on the admin's device: the plain video (the Reel for Whisker) and when captions sit low
  locks = {}; who = 'member'; const T = {download: '1', variant: 'text'};
  is('full text, not an admin', (await ask('num01', 'video', T)).status, 403); boss = true;
  const x = await ask('num01', 'video', T), y = await ask('ep01', 'video', T), key = r => r.url.split('?')[0].split('/b/')[1];
  is('full text starts from the full video', key(x), 'num/num01.mp4'); is('with the caption times', JSON.stringify(x.low), '[[1,2,0.7]]'); is('and its file name', x.name, 'waysofwise-num01-full-text.mp4');
  is('Whisker from its Reel copy', key(y), 'reel/ep01.mp4'); is('With captions is the Reel copy', key(await ask('num01', 'video', {download: '1'})), 'reel/num/num01.mp4'); boss = false;
  const season = fs.readFileSync(path.join(root, 'season.html'), 'utf8'), admin = fs.readFileSync(path.join(root, 'admin.html'), 'utf8');
  const cut = (a, b) => { const i = season.indexOf(a); return season.slice(i, season.indexOf(b, i)); };
  // the player's own videoUrl and lockMsg, for an episode that has no "audio" field
  const urls = [];
  const P = new Function('fetch', `const OFF = null, BADOFF = {}, VAPI = '/api/video', VBASE = '', vcache = {}, offNow = () => false, authHeader = async () => ({}), LOCK = {both: {video: true, audio: true}, vid: {video: true}, aud: {audio: true}};
    ${cut('async function videoUrl', '/* Adaptive streaming')} ${cut('function lockMsg', 'function lockChip')} return {videoUrl, lockMsg};`)(async u => { urls.push(u); return {ok: true, json: async () => ({url: 'x'})}; });
  await P.videoUrl({id: 'mon01', video: 'mon01.mp4'}, 'audio'); await P.videoUrl({id: 'mon01', video: 'mon01.mp4'}, 'video');
  is('player asks for sound as sound', /kind=audio/.test(urls[0]), true); is('player asks for the video as video', urls.length === 2 && !/kind=audio/.test(urls[1]), true);
  for (const id of ['both', 'vid', 'aud']) for (const a of [true, false]) is(`message for ${id}, audio ${a}, says "sign in"`, /sign in/i.test(P.lockMsg({id}, a)), false);
  is('admin audio switch depends on the "audio" field', /e\.audio\b/.test(admin), false);
  console.log(bad ? `${bad} of ${n} checks failed` : `all ${n} checks passed`); process.exit(bad ? 1 : 0);
})();
