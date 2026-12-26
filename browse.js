/* Shared helpers for the browsing pages: the episode catalogue, safe links and the 9:16 episode card.
   Needs config.js first; progress.js is optional (resume bars and "seen" badges show when it is there). No libraries. */
(function(){
  const C = window.WOTW || {};
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const SERIES = {
    whisker: {name: 'The Ways of Whisker', short: 'Whisker', file: 'episodes.json', page: '/whisker', on: true, per: 12,
      line: "Psst! Meet Whisker, a sleepy, clever alley cat, and Tiger, the little cat with a hundred questions. What will they get up to today?"},
    vedas: {name: 'The Way of Vedas', short: 'Vedas', file: 'vedas.json', page: '/vedas', on: !!C.VEDAS_ON_SITE,
      line: "Baby asks the BIG questions. Baba knows the really, really old stories. Hop up to the rooftop and listen!"},
    science: {name: 'The Ways of Superstitions', short: 'Superstitions', file: 'science.json', page: '/superstitions', slug: 'superstitions', on: !!C.SCIENCE_ON_SITE,
      line: "A black cat in lab glasses! Kaalu and Tara poke, count and test every spooky story, and ask: how do we know?"},
    eng: {name: 'The Ways of English', short: 'English', file: 'eng.json', page: '/english', on: !!C.ENG_ON_SITE,
      line: "A hungry goat keeps eating the words at Shabdpur station! Help Rumi, Bittu and Myna Ma'am put them back."},
    sci: {name: 'The Ways of Science', short: 'Science', file: 'sci.json', page: '/science', on: !!C.SCI_ON_SITE,
      line: "Kyun? Kyun? Kyun? Mili, Gappu, a talking gecko and a cardboard robot try things out to see what happens!"},
    comp: {name: 'The Ways of Computers', short: 'Computers', file: 'comp.json', page: '/computers', on: !!C.COMP_ON_SITE,
      line: "Whoosh! Kabir and Chutki tumble inside a computer, into a blocky world of robots, buttons and one busy mouse."},
    num: {name: 'The Ways of Numbers', short: 'Numbers', file: 'num.json', page: '/numbers', on: !!C.NUM_ON_SITE,
      line: "A talking zero, a cheeky squirrel and a shop full of laddoos. Can you count faster than Babloo?"},
    mon: {name: 'The Ways of Money', short: 'Money', file: 'mon.json', page: '/money', on: !!C.MON_ON_SITE,
      line: "Chavanni is a very old coin with a lot of stories! Join Ira and Monty and find out where money comes from and where it runs off to."}
  };
  /* the one round picture of each series, its leads together */
  for (const k in SERIES) SERIES[k].face = 'img/home' + SERIES[k].page + '.webp';
  /* where an episode plays: the site's own player, or (until a series is on the site) nowhere yet */
  const okSite = (key, u) => (key === 'whisker' ? /^\/season\?s=\d+(#[a-z0-9]+)?$/ : new RegExp('^\\/season\\?series=' + (SERIES[key].slug || key) + '&s=\\d+(#[a-z0-9]+)?$')).test(u || '');
  function season(key, e){ return key === 'whisker' ? Math.ceil(e.n / 12) : (e.season || 1); }
  function url(key, e){
    const S = SERIES[key];
    if (key === 'whisker') return `/season?s=${season(key, e)}#${e.id}`;
    if (S.on) return okSite(key, e.src) ? e.src : `/season?series=${S.slug || key}&s=${season(key, e)}#${e.id}`;
    return '';
  }
  const cache = {};
  function load(key){
    const S = SERIES[key];
    return cache[key] || (cache[key] = fetch(S.file).then(r => r.json()).then(l => C.shown ? C.shown(l) : l).then(l => l.filter(e => e && e.video)
      .map(e => ({...e, series: key, s: season(key, e), ep: key === 'whisker' ? e.n - (season(key, e) - 1) * 12 : e.n, url: url(key, e)}))
      .sort((a, b) => a.s - b.s || a.n - b.n)).catch(() => []));
  }
  const mmss = t => { t = Math.max(0, Math.floor(t || 0)); return Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0'); };
  /* one episode card; sub is the grey line under the title, opt.tag a short series · season · episode line above it */
  function card(e, sub, opt = {}){
    const P = window.WOTW_PROG, x = P && P.get(e.id), href = e.url;
    if (!href) return '';
    const pct = x && !x.c && x.d && x.p > 5 ? Math.min(100, x.p / x.d * 100) : 0;
    const ext = /^https:/.test(href) ? ' target="_blank" rel="noopener"' : '';
    return `<a class="ep" href="${esc(href)}"${ext}><span class="th"><img src="${esc(e.poster)}" alt="" loading="${opt.eager ? 'eager' : 'lazy'}" decoding="async">`
      + (x && x.c ? '<em class="seen">Watched</em>' : C.isNew && C.isNew(e) ? '<em class="new">New</em>' : '') + (e.len ? `<em>${esc(e.len)}</em>` : '')
      + (pct ? `<span class="pb"><i style="width:${pct.toFixed(1)}%"></i></span>` : '')
      + `</span><b>${esc(e.title)}</b>${e.flagOff ? '<i class="tag" style="color:#c9bfff">Hidden · only admins see this</i>' : ''}${opt.tag ? `<i class="tag">${esc(opt.tag)}</i>` : ''}${sub ? `<small>${esc(sub)}</small>` : ''}</a>`;
  }
  /* "Superstitions · S2 E4": the short label shown on Continue watching and History cards */
  const tag = e => `${SERIES[e.series].short} · ${C.epTag(e.series, e.s, e.ep)}`;
  /* how many of a series' episodes carry the New episode badge right now */
  const newCount = l => C.isNew ? l.filter(e => C.isNew(e)).length : 0;
  /* <span data-age="whisker"></span> shows the age guide of that series' first season (config.js AGES) */
  const ages = () => document.querySelectorAll('[data-age]').forEach(n => { n.textContent = C.ageLabel(n.dataset.age); });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ages); else ages();
  window.WOTW_BROWSE = {SERIES, load, card, esc, mmss, tag, newCount};
})();
