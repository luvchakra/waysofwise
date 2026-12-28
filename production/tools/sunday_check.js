#!/usr/bin/env node
/* Checks the Sunday releases: an episode whose "added" time is still to come is hidden (lists, video link, share page, counts) until
   that moment and then appears by itself, and Home names a Sunday only when a finished story is waiting for one.
   Runs on every PR (.github/workflows/release-checks.yml); no network.   node production/tools/sunday_check.js */
const fs = require('fs'), path = require('path'), vm = require('vm'), root = path.join(__dirname, '..', '..');
const read = f => fs.readFileSync(path.join(root, f), 'utf8'), real = Date.now;
let bad = 0, n = 0; const is = (what, got, want) => { n++; if (JSON.stringify(got) !== JSON.stringify(want)){ bad++; console.error(`FAIL ${what}: got ${JSON.stringify(got)}, want ${JSON.stringify(want)}`); } };
const AT = Date.parse('2027-01-03T04:30:00Z'); let now = AT - 1000; Date.now = () => now;
const live = {id: 'wos01', n: 1, season: 1, video: 'wos01.mp4', added: '2026-12-12T10:00:00Z', title: 'Out'};
const next = {id: 'wos99', n: 99, season: 1, video: 'wos99.mp4', added: '2027-01-03T04:30:00Z', title: 'Waiting'};
const lists = {'science.json': [live, next], 'num.json': [{...live, id: 'num01'}, {...next, id: 'num99'}], 'mon.json': [{...live, id: 'mon01'}, {...next, id: 'mon99', added: '2027-01-10T04:30:00Z'}]};

/* a fresh page: config.js and browse.js with these lists */
function page(l, admin){
  const w = {addEventListener(){}}; w.window = w;
  const box = {window: w, document: {readyState: 'complete', querySelectorAll: () => [], addEventListener(){}, documentElement: {classList: {contains: () => true}}}, location: {hostname: 'localhost', origin: '', pathname: '/x', search: ''},
    navigator: {userAgent: ''}, localStorage: {getItem: () => null}, addEventListener(){}, setTimeout(){}, Promise, Date, Intl, fetch: async f => ({ok: true, json: async () => l[f] || []})};
  vm.createContext(box); vm.runInContext(read('config.js'), box); if (admin) w.WOTW.isAdminViewer = () => true; vm.runInContext(read('browse.js'), box); return w.WOTW_BROWSE;
}
const open = async (l, admin) => { const B = page(l, admin), out = {}; for (const k in B.SERIES) out[k] = await B.load(k); return {B, ids: out.science.map(e => e.id), out}; };

(async () => {
  let v = await open(lists);
  is('a second before, viewers do not see it', v.ids, ['wos01']);
  is('Home names the nearest Sunday and its series', v.B.nextLine(), 'New stories on Sunday 3 January, 10 AM India time: Superstitions and Numbers.');
  is('one series', (await open({'science.json': lists['science.json']})).B.nextLine(), 'New story on Sunday 3 January, 10 AM India time: Superstitions.');
  is('nothing waiting, no promise', (await open({'science.json': [live]})).B.nextLine(), '');
  is('behind a flag, no promise', (await open({'science.json': [live, {...next, flag: 'x'}]})).B.nextLine(), '');
  v = await open(lists, true); is('admins see it', v.ids, ['wos01', 'wos99']);
  is('and when it comes out', /Out Sunday 3 January, 10 AM · only admins see this/.test(v.B.card(v.out.science[1])), true);

  const file = fs.readFileSync; fs.readFileSync = (f, ...a) => lists[path.basename(String(f))] ? JSON.stringify(lists[path.basename(String(f))]) : file(f, ...a);
  const shared = require(path.join(root, 'lib/shared.js')), stats = require(path.join(root, 'api/stats.js')), sup = () => stats.episodes({}).series.find(s => s.id === 'superstitions').live;
  is('the server refuses it', [await shared.flaggedOff('wos99'), await shared.flaggedOff('wos01')], [true, false]); is('and does not count it', sup(), 1);
  now = AT;
  is('at 10 AM the same server lets it through', await shared.flaggedOff('wos99'), false); is('and counts it', sup(), 2); fs.readFileSync = file;
  v = await open(lists); is('viewers see it, with no merge needed', v.ids, ['wos01', 'wos99']); is('as new', v.B.newCount(v.out.science), 1);
  is('and Home moves on to the next one', v.B.nextLine(), 'New story on Sunday 10 January, 10 AM India time: Money.');
  Date.now = real; console.log(bad ? `${bad} of ${n} Sunday release checks failed` : `all ${n} Sunday release checks passed`); process.exit(bad ? 1 : 0);
})();
