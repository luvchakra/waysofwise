/* Daily check that the live site and its database are awake (.github/workflows/awake.yml; WISE-24).
   Supabase pauses a free project after a quiet week. The database calls below are the ones every visitor's browser makes,
   only read, and count as use. Public key only, no secrets, no personal details.
     node production/tools/awake_check.js            checks the live site; exit 1 and a report when something is down
     node production/tools/awake_check.js --selftest checks this file against a pretend site; no network */
const fs = require('fs');
const {SB_URL, SB_KEY} = require('../../lib/shared.js');

function checks(site, db){
  const h = {apikey: SB_KEY, 'Content-Type': 'application/json'};
  const rpc = fn => ({name: `Database (${fn})`, url: `${db}/rest/v1/rpc/${fn}`, opt: {method: 'POST', headers: h, body: '{}'}, ok: isObject});
  return [
    {name: 'Home page', url: site + '/', ok: t => t.includes('The Ways of the Wise')},
    {name: 'Site reaching the database', url: site + '/api/paywall?fresh=1', ok: isObject},
    rpc('get_paywall'), rpc('feature_flags'),
    {name: 'Sign-in', url: db + '/auth/v1/health', opt: {headers: h}, ok: isObject}
  ];
}
function isObject(t){ try { const v = JSON.parse(t); return !!v && typeof v === 'object' && !Array.isArray(v); } catch(e){ return false; } }

/* '' when fine, else what went wrong. Tried 3 times, so a short hiccup is not an alert. */
async function one(c, wait){
  let why = '';
  for (let i = 0; i < 3; i++){
    if (i) await new Promise(r => setTimeout(r, wait));
    try {
      const r = await fetch(c.url, {...c.opt, signal: AbortSignal.timeout(20000)}), t = await r.text();
      if (r.ok && c.ok(t)) return '';
      why = r.ok ? 'answered, but not with what we expect' : `answered ${r.status}`;
    } catch(e){ why = e.name === 'TimeoutError' ? 'no answer in 20 seconds' : 'could not be reached'; }
  }
  return why;
}
async function run(site, db, wait = 30000){
  const out = await Promise.all(checks(site, db).map(async c => ({name: c.name, why: await one(c, wait)})));
  return {bad: out.some(o => o.why), text: out.map(o => `- ${o.why ? '❌' : '✅'} ${o.name}: ${o.why || 'working'}`).join('\n')};
}

async function selftest(){
  const http = require('http'), assert = require('assert');
  let mode = 'up', calls = 0;
  const srv = http.createServer((q, s) => {
    calls++;
    const down = mode === 'paused' ? q.url !== '/' : mode === 'hiccup' ? calls <= 5 : false;
    s.statusCode = down ? 540 : 200;
    s.end(down ? 'paused' : q.url === '/' ? (mode === 'wrong page' ? 'parked' : '<title>The Ways of the Wise</title>') : '{}');
  });
  await new Promise(r => srv.listen(0, '127.0.0.1', r));
  const u = 'http://127.0.0.1:' + srv.address().port;
  for (const [m, bad] of [['up', false], ['hiccup', false], ['paused', true], ['wrong page', true]]){
    mode = m; calls = 0; const r = await run(u, u, 10);
    assert.strictEqual(r.bad, bad, m + '\n' + r.text);
    if (m === 'paused') assert.strictEqual((r.text.match(/answered 540/g) || []).length, 4);
  }
  srv.closeAllConnections(); await new Promise(r => srv.close(r));
  assert((await run(u, u, 10)).bad, 'nothing there');
  console.log('awake_check: 5 cases right');
}

if (process.argv.includes('--selftest')) selftest().catch(e => { console.error(e); process.exit(1); });
else run('https://waysofwise.com', SB_URL).then(r => {
  console.log(r.text);
  if (process.env.REPORT) fs.writeFileSync(process.env.REPORT, r.text + '\n');
  process.exitCode = r.bad ? 1 : 0;
});
