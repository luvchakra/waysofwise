#!/usr/bin/env node
/* Checks the story search (search.js) and the age guide (config.js AGES) against the real episode lists: a new episode or series
   must be findable by its own title and have an age. Runs on every PR (.github/workflows/release-checks.yml); no network.
     node production/tools/search_check.js */
const fs = require('fs'), path = require('path'), vm = require('vm'), root = path.join(__dirname, '..', '..');
const read = f => fs.readFileSync(path.join(root, f), 'utf8');
let bad = 0, n = 0; const ok = (what, v, more = '') => { n++; if (!v){ bad++; console.error(`FAIL ${what} ${JSON.stringify(more)}`); } };

/* config.js in a pretend page that has nothing in it */
const w = {addEventListener(){}, document: undefined}; w.window = w;
vm.runInNewContext(read('config.js'), {window: w, document: {readyState: 'complete', querySelectorAll: () => [], addEventListener(){}, documentElement: {classList: {contains: () => true}}}, location: {hostname: 'localhost', origin: '', pathname: '/x', search: ''}, navigator: {userAgent: ''}, localStorage: {getItem: () => null}, addEventListener(){}, setTimeout(){}, Promise, Date});
const C = w.WOTW, FILES = {};
for (const m of read('browse.js').matchAll(/^ {4}(\w+): \{name: .*?file: '([\w.]+)'/gm)) FILES[m[1]] = m[2];
ok('all the series of browse.js are read', Object.keys(FILES).length >= 8, FILES);
const eps = Object.entries(FILES).flatMap(([k, f]) => JSON.parse(read(f)).filter(e => e && e.video)
  .map(e => ({...e, series: k, s: k === 'whisker' ? Math.ceil(e.n / 12) : e.season || 1, ep: k === 'whisker' ? (e.n - 1) % 12 + 1 : e.n})));

for (const e of eps){
  const a = C.ageFrom(e.series, e.s), b = C.AGE_BANDS.filter(b => a >= b[0] && a <= b[1]).length;
  ok(`${e.id} has an age, under exactly one age button`, a > 0 && b === 1, {a, b});
}
for (const [from, , name] of C.AGE_BANDS) ok(`the button ${name} (${from}) finds something`, eps.some(e => C.ageFrom(e.series, e.s) >= from));

const find = require(path.join(root, 'search.js'))(eps, C), ids = q => find(q).list.map(e => e.id), top = q => ids(q)[0];
for (const e of eps) ok(`${e.id} is found first by its title`, find(e.title).list[0]?.title === e.title, [e.title, top(e.title)]);
ok('moon: titles come first', ids('moon').slice(0, 2).sort().join() === 'ep03,sci10', ids('moon'));
ok('one or many is the same', ids('frogs').join() === ids('frog').join() && ids('frog').length > 0);
ok('capitals and spaces don\'t matter', ids('  MOON ').join() === ids('moon').join());
ok('half a word is enough while typing', ids('eleph').includes('sci36'));
ok('a misspelt word is understood', find('elefant').like === 'elephant' && ids('elefant').includes('sci36') && find('wisker').like === 'whisker');
ok('maths leads to Numbers', find('maths').list.slice(0, 10).every(e => e.series === 'num'), ids('maths').slice(0, 10));
ok('a series and a season number', find('whisker season 2').list.slice(0, 12).every(e => e.series === 'whisker') && ids('whisker season 2').length >= 12, ids('whisker season 2'));
ok('words no story has together: the closest ones, and it says so', find('giraffe owl zebra').close && ids('giraffe owl zebra').includes('sci33'));
ok('nonsense finds nothing', !ids('qqxqq').length && !ids('').length && !ids('?!').length, ids('qqxqq'));
console.log(`${n - bad} of ${n} search and age checks passed`); process.exit(bad ? 1 : 0);
