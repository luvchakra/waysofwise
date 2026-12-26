/* Story search, on the device: nothing typed is sent anywhere. Used by search.html after config.js; no libraries.
   const find = WOTW_SEARCH(episodes, WOTW);   episodes as browse.js load() gives them ({series, s, ep, title, ...})
   find('moon') -> {list, close, like}
     list   the episodes, best first: words in the title count most, then the lesson and the story, then series and school class
     close  true when no story has every word, so these have only some of them
     like   the word used instead of a misspelt one ('elefant' -> 'elephant'), else ''
   Checked by production/tools/search_check.js on every PR. */
(function(root){
  'use strict';
  /* what people call each series, and who is in it */
  const ALSO = {whisker: 'whisker tiger series', vedas: 'vedas veda baba baby hindu sanskrit series', science: 'superstitions superstition myths myth kaalu tara pappu series',
    eng: 'english grammar spelling rumi bittu series', sci: 'science mili gappu chipku dabba series', comp: 'computers computer coding kabir chutki series',
    num: 'numbers number maths math mathematics sums noor babloo series', mon: 'money rupees ira monty chavanni series'};
  const SKIP = new Set('a an and are at by do does episode episodes for from in is it of on or season show stories story the to video videos with'.split(' '));
  /* lower case, accents and apostrophes off, plural s off; Hindi letters stay as they are */
  const words = t => (String(t || '').toLowerCase().replace(/[\u2019']/g, '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').normalize('NFC').match(/[\p{L}\p{M}\p{N}]+/gu) || [])
    .map(w => w.length > 3 && /[^s]s$/.test(w) ? w.slice(0, -1) : w);
  /* how many letters differ (added, missing, changed or swapped), giving up above max */
  function apart(a, b, max){
    if (Math.abs(a.length - b.length) > max) return max + 1;
    let p2 = [], p = Array.from({length: b.length + 1}, (_, i) => i);
    for (let i = 1; i <= a.length; i++){
      const c = [i];
      for (let j = 1; j <= b.length; j++){
        c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) c[j] = Math.min(c[j], p2[j - 2] + 1);
      }
      p2 = p; p = c;
    }
    return p[b.length];
  }
  function make(eps, C){
    const vocab = new Map();   // word -> in how many places it stands
    const docs = eps.map(e => {
      const w = new Map(), put = (t, n) => { for (const x of words(t)) if ((w.get(x) || 0) < n) w.set(x, n); };
      put(e.source, 1); put(C.seasonName(e.series, e.s) + ' ' + e.s + ' ' + e.ep, 1); put(ALSO[e.series], 4); put(e.blurb, 3); put(e.nugget, 3); put(e.title, 9);
      for (const k in e.langs || {}) put(e.langs[k].title, 9);
      for (const x of w.keys()) vocab.set(x, (vocab.get(x) || 0) + 1);
      return {e, w, title: ' ' + words(e.title).join(' ') + ' '};
    });
    /* the words of the catalogue a typed word stands for: itself and longer ones, else the nearest spelling */
    function means(q){
      if (/^\d+$/.test(q)) return {m: new Map(vocab.has(q) ? [[q, 1]] : [])};
      const m = new Map(); for (const v of vocab.keys()) if (v === q) m.set(v, 1); else if (v.startsWith(q)) m.set(v, 0.6);
      if (m.size || q.length < 4) return {m};
      let best = q.length < 7 ? 1 : 2, near = [];
      for (const v of vocab.keys()){ if (v.length < 4 || v[0] !== q[0]) continue;   // the first letter is nearly always right
        const d = apart(q, v, best); if (d < best){ best = d; near = [v]; } else if (d === best) near.push(v); }
      near.sort((a, b) => vocab.get(b) - vocab.get(a));
      return near.length ? {m: new Map([[near[0], 0.8]]), like: near[0]} : {m};
    }
    return function find(text){
      let q = words(text); const real = q.filter(w => !SKIP.has(w)); if (real.length) q = real;
      const M = q.map(means), like = M.map(x => x.like || '').filter(Boolean).join(' '), phrase = ' ' + q.join(' ') + ' ';
      const hits = docs.map((d, i) => {
        let n = 0, score = 0;
        for (const {m} of M){ let b = 0; for (const [v, k] of m) b = Math.max(b, (d.w.get(v) || 0) * k); if (b){ n++; score += b; } }
        if (q.length > 1 && d.title.includes(phrase)) score += 20;
        return {e: d.e, i, n, score};
      }).filter(h => h.n);
      const most = hits.reduce((a, h) => Math.max(a, h.n), 0);
      const list = hits.filter(h => h.n === most).sort((a, b) => b.score - a.score || a.i - b.i).map(h => h.e);
      return {list, close: !!most && most < q.length, like};
    };
  }
  if (typeof module !== 'undefined') module.exports = make; else root.WOTW_SEARCH = make;
})(typeof window !== 'undefined' ? window : globalThis);
