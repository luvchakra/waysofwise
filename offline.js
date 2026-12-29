/* Watch offline: a signed-in viewer can keep up to 10 episodes inside the app (for a trip, a flight, no signal).
   Needs config.js and auth.js first. No libraries.

   Episodes with an adaptive-streaming (HLS) copy are kept at its smallest level, 360p (about a quarter of the mp4's
   size); others are kept as the mp4. Either way the pieces glue back into one ordinary video.

   NOT A DOWNLOAD. Nothing is saved as a file on the phone or computer, and nothing goes to the gallery or the
   Downloads folder. The video is fetched in pieces with the viewer's normal short-lived link, each piece is
   encrypted (AES-GCM, 256-bit) with a key this browser made for this viewer and can never export, and the pieces
   are kept in the site's private browser storage (IndexedDB). Only this site's player, signed in as the same
   person, can turn them back into a video, and only for as long as the page is open.
   Honest limit: a copy kept in a browser can't be made 100% proof against a determined expert with developer
   tools. This keeps out every ordinary route (no file, no "save video as", no copy that plays elsewhere).

   Rules:
   - signed in only; at most N episodes per account at a time, across all its devices. N is set by platform admins
     (Admin -> Settings -> Watch offline; app_settings.offline_max, default 3, 0 = off) and checked by the
     server before every save (offline_claim). Until that is set up, 3 per device.
   - each copy belongs to the viewer who saved it; signing out (auth.js) deletes every copy on this device
   - online, every copy is re-checked with the server at most once every 12 h (same sign-in and paywall rules
     as streaming): one that is no longer open to this viewer is deleted
   - a copy that hasn't been re-checked for DAYS days doesn't play until the device goes online once

   Saving in the background: where the browser has Background Fetch (Chrome, Edge and Samsung Internet, on Android
   and on computers, also as the installed app) the pieces are handed to the browser's own download manager. It shows
   a notification with progress and carries on when this page, the app or the browser is closed, and picks up again
   after the internet drops. When it finishes, sw.js encrypts the pieces into the same storage with the same key, in
   the same way as the loop below. Browsers without it (Safari on iPhone and iPad, Firefox) save from the page,
   so there the page has to stay open; a copy left half-saved finishes from where it stopped when tapped again.

   window.WOTW_OFFLINE
     .max()                       -> the limit as last heard from the server (3 until then)
     .state()                     -> Promise<{max, used, elsewhere}>  (elsewhere: places held by the account's other devices)
     .releaseOthers()             free the places held by other devices (a lost phone); their copies go when they're next online
     .list()                      -> Promise<[{k, id, lang, series, title, poster, len, page, size, at, checked, ready, stale}]>
     .has(id, lang)               -> Promise<'ready'|'saving'|''>
     .url(id, lang)               -> Promise<blob: URL to play, or ''>   (only for the viewer who saved it, not stale)
     .save(e, {lang, series, page, onProgress})  -> Promise   (e: the episode from episodes/vedas/science/eng/sci/comp/num/mon.json)
     .background()                -> Promise<bool>  this browser can carry on saving with the page closed
     .progress(id, lang)          -> how far a save has got (0..1), or null
     .onProgress(fn)              fn(k, f) while a save goes on, also one the browser carries on in the background
     .cancel(id, lang)
     .remove(id, lang)
     .wipe()                      delete every copy on this device
     .recheck()                   re-check copies with the server (runs by itself when online)
     .onChange(fn)                called after a save, removal or re-check */
(function(){
  const C = window.WOTW || {}, A = window.WOTW_AUTH, DEF = 3, DAYS = 30, RECHECK = 12 * 36e5, PIECE = 2 * 1048576;
  const DB = 'wotw-offline', SHELL = 'wotw-offline-shell';
  /* the pages and files the player needs with no internet (cached when the first episode is saved) */
  const PAGES = ['/', '/season', '/library', '/whisker', '/vedas', '/superstitions', '/science', '/english', '/computers', '/numbers', '/money', '/config.js', '/auth.js', '/progress.js', '/gate.js', '/install.js',
    '/share.js', '/quiz.js', '/browse.js', '/offline.js', '/freenote.js', '/privacyask.js', '/site.css', '/loader.css', '/fonts/fonts.css', '/vendor/qrcode.js',
    '/episodes.json', '/vedas.json', '/science.json', '/eng.json', '/sci.json', '/comp.json', '/num.json', '/mon.json', '/img/logo/mark.svg', '/manifest.webmanifest'];
  const subs = new Set(), busy = new Map();
  const changed = () => subs.forEach(f => { try { f(); } catch(e){} });
  const kOf = (id, lang) => id + ':' + (lang || 'en');
  let MAX = DEF; try { const x = parseInt(localStorage.getItem('wotw.offmax'), 10); if (x >= 0) MAX = x; } catch(e){}
  const setMax = n => { if (typeof n === 'number' && n >= 0){ MAX = n; try { localStorage.setItem('wotw.offmax', n); } catch(e){} } };
  function me(){ const s = C.session ? C.session() : null; return (s && s.user && s.user.id) || ''; }

  /* ---------- storage ---------- */
  let dbp = null;
  function db(){
    if (!dbp) dbp = new Promise((ok, no) => {
      const r = indexedDB.open(DB, 1);
      r.onupgradeneeded = () => { const d = r.result; d.createObjectStore('meta', {keyPath: 'k'}); d.createObjectStore('parts'); d.createObjectStore('keys'); };
      r.onsuccess = () => { r.result.onversionchange = () => { r.result.close(); dbp = null; }; ok(r.result); };
      r.onerror = () => no(r.error); r.onblocked = () => no(new Error('storage busy'));
    });
    return dbp;
  }
  async function tx(stores, mode, fn){
    const d = await db();
    return new Promise((ok, no) => { const t = d.transaction(stores, mode); let out; t.oncomplete = () => ok(out); t.onerror = t.onabort = () => no(t.error);
      out = fn(...[].concat(stores).map(s => t.objectStore(s))); });
  }
  const req = r => new Promise((ok, no) => { r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); });
  const getMeta = async k => { const d = await db(); return req(d.transaction('meta').objectStore('meta').get(k)); };
  const allMeta = async () => { const d = await db(); return req(d.transaction('meta').objectStore('meta').getAll()); };
  const putMeta = m => tx('meta', 'readwrite', s => { s.put(m); });

  /* one key per viewer per device. extractable:false: script can use it but never read it out */
  async function key(uid){
    const d = await db(); let k = await req(d.transaction('keys').objectStore('keys').get(uid));
    if (k) return k;
    k = await crypto.subtle.generateKey({name: 'AES-GCM', length: 256}, false, ['encrypt', 'decrypt']);
    await tx('keys', 'readwrite', s => { s.put(k, uid); });
    return k;
  }
  /* a random id for this browser, so the server can count places per device; a new one after every sign-out */
  async function device(){
    const d = await db(); let id = await req(d.transaction('keys').objectStore('keys').get('#device'));
    if (!id){ id = (crypto.randomUUID ? crypto.randomUUID() : Array.from(crypto.getRandomValues(new Uint8Array(16)), b => b.toString(16).padStart(2, '0')).join('')).toLowerCase(); await tx('keys', 'readwrite', s => { s.put(id, '#device'); }); }
    return id;
  }
  /* Server functions as the viewer. Answers undefined when the database doesn't have them yet (404). */
  async function rpc(fn, args){
    if (navigator.onLine === false) throw new Error('offline');   // at once: refreshing an old sign-in would hold the saved list up
    const t = A ? await A.token() : ''; if (!t) throw Object.assign(new Error('sign in first'), {status: 401});
    const r = await fetch(`${C.SUPABASE_URL}/rest/v1/rpc/${fn}`, {method: 'POST', cache: 'no-store',
      headers: {apikey: C.SUPABASE_KEY, Authorization: 'Bearer ' + t, 'Content-Type': 'application/json'}, body: JSON.stringify(args || {})});
    if (r.status === 404) return undefined;
    if (!r.ok) throw Object.assign(new Error(fn + ' ' + r.status), {status: r.status});
    const x = await r.text(); return x ? JSON.parse(x) : null;
  }
  const aad = (k, i) => new TextEncoder().encode(k + '#' + i);

  /* ---------- links and bytes ---------- */
  async function ask(id, lang, hls){
    const t = A ? await A.token() : ''; if (!t) throw Object.assign(new Error('sign in first'), {status: 401});
    const r = await fetch((C.VIDEO_API || '/api/video') + '?id=' + encodeURIComponent(id) + (hls ? '&hls=1' : '') + (lang && lang !== 'en' ? '&lang=' + lang : ''), {headers: {Authorization: 'Bearer ' + t}, cache: 'no-store'});
    if (!r.ok) throw Object.assign(new Error('link ' + r.status), {status: r.status});
    return r.json();
  }
  const link = async (id, lang) => (await ask(id, lang)).url;
  /* Episodes with an adaptive-streaming copy (see season.html) are kept at its smallest level (360p): a fraction of the
     data and space of the full mp4, and plenty for a phone on a trip. Answers that level's pieces as signed links,
     the start piece first (glued back together they make one ordinary video), or null when there is no HLS copy. */
  async function hlsPieces(id, lang){
    const j = await ask(id, lang, true); if (!j.hls) return null;
    const get = async u => { const r = await fetch(u, {cache: 'no-store', credentials: 'same-origin'}); if (!r.ok) throw Object.assign(new Error('playlist ' + r.status), {status: r.status}); return r.text(); };
    const mu = new URL(j.hls, location.href), master = (await get(mu)).split(/\r?\n/);
    let best = '', bw = Infinity, avg = 0;
    master.forEach((l, i) => { const m = /^#EXT-X-STREAM-INF:.*?\bBANDWIDTH=(\d+)/.exec(l); if (m && +m[1] < bw){ const u = master.slice(i + 1).find(x => x && x[0] !== '#'); if (u){ bw = +m[1]; best = u.trim(); avg = +((/AVERAGE-BANDWIDTH=(\d+)/.exec(l) || [])[1] || 0); } } });
    if (!best) return null;
    const lu = new URL(best, mu), lv = (await get(lu)).split(/\r?\n/), out = [], secs = [];
    const map = lv.map(l => /^#EXT-X-MAP:URI="([^"]+)"/.exec(l)).find(Boolean); if (map){ out.push(new URL(map[1], lu).href); secs.push(0); }
    let d = 0;
    for (const l of lv){ const x = /^#EXTINF:([\d.]+)/.exec(l); if (x) d = +x[1]; else if (l.trim() && l[0] !== '#'){ out.push(new URL(l.trim(), lu).href); secs.push(d); d = 0; } }
    out.secs = secs; out.rate = (avg || bw) / 8;   // bytes a second: only for showing progress while the browser saves in the background
    return out.length > 1 ? out : null;
  }
  /* Pieces come straight from storage when its CORS rule lets this site read them (no load on the site's server).
     Without that rule the browser refuses, and the pieces come through the site's own /r2/ path instead
     (it leads to the same signed link). Which one works is remembered for the visit. */
  let viaSite = false;
  const via = u => { try { const x = new URL(u); return /\.r2\.cloudflarestorage\.com$/.test(x.hostname) ? '/r2' + x.pathname + x.search : u; } catch(e){ return u; } };
  async function piece(u, a, b, signal){
    let last;
    for (const href of viaSite ? [via(u)] : [u, via(u)]){
      try {
        const r = await fetch(href, {headers: {Range: `bytes=${a}-${b}`}, cache: 'no-store', signal, credentials: 'omit'});
        if (r.status === 206 || r.status === 200){
          const total = r.status === 206 ? +((r.headers.get('content-range') || '').split('/')[1] || 0) : +(r.headers.get('content-length') || 0);
          let buf = await r.arrayBuffer();
          if (r.status === 200 && (a > 0 || buf.byteLength > b - a + 1)) buf = buf.slice(a, b + 1);   // no range support: cut it here
          if (href !== u) viaSite = true;
          return {buf, total};
        }
        if (href !== u) viaSite = true;
        last = Object.assign(new Error('piece ' + r.status), {status: r.status});
        if (r.status === 403 || r.status === 400) break;   // link ran out: the caller fetches a fresh one
      } catch(e){ if (e.name === 'AbortError') throw e; last = e; if (href === u) viaSite = true; }
    }
    throw last || new Error('network');
  }

  async function whole(u, signal){
    let last;
    // straight from storage first (its CORS rule allows this site), through the site's /r2/ path only if that fails
    for (const href of [...new Set(viaSite ? [via(u)] : [u, via(u)])]){
      try {
        const r = await fetch(href, {cache: 'no-store', signal, credentials: 'omit'});
        if (r.ok){ if (href !== u) viaSite = true; return r.arrayBuffer(); }
        last = Object.assign(new Error('piece ' + r.status), {status: r.status});
        if (r.status === 403 || r.status === 400) break;
      } catch(e){ if (e.name === 'AbortError') throw e; last = e; if (href === u && via(u) !== u) viaSite = true; }
    }
    throw last || new Error('network');
  }

  async function keepShell(e){
    try {
      const c = await caches.open(SHELL), have = new Set((await c.keys()).map(r => new URL(r.url).pathname));
      const want = PAGES.concat(e && e.poster ? ['/' + String(e.poster).replace(/^\//, '')] : []).filter(p => !have.has(p));
      await Promise.all(want.map(p => fetch(p, {cache: 'no-store'}).then(r => r.ok && c.put(p, r)).catch(() => {})));
    } catch(err){}
  }

  /* ---------- saving in the background (Background Fetch; see the note at the top) ---------- */
  const BGTAG = 'wotw-off|', PROG = {}, PSUBS = new Set(), WAIT = new Map(), WATCHED = new Set();
  let swr = null;
  async function bgReg(){
    if (!('serviceWorker' in navigator) || !('BackgroundFetchManager' in window)) return null;
    if (!swr) swr = Promise.race([navigator.serviceWorker.ready, new Promise(ok => setTimeout(() => ok(null), 4000))]).catch(() => null);
    const r = await swr; if (!r) swr = null;   // not ready yet: ask again next time
    return r && r.backgroundFetch ? r : null;
  }
  /* the browser's download for this copy while it is still going (or being stored by sw.js), else null */
  async function bgGet(m){ if (!m || !m.bg) return null; const r = await bgReg(); if (!r) return null; try { return (await r.backgroundFetch.get(m.bg)) || null; } catch(e){ return null; } }
  const bgFrac = (m, r) => { const f0 = m.bgFrom || 0, est = m.bgEst || 0; return est ? Math.min(.99, f0 + (1 - f0) * (r.downloaded || 0) / est) : f0; };
  function report(k, f){ PROG[k] = f; PSUBS.forEach(fn => { try { fn(k, f); } catch(e){} }); }
  /* sw.js says a background save has been stored (finished, stopped part way, or cancelled from the notification) */
  if ('serviceWorker' in navigator) navigator.serviceWorker.addEventListener('message', ev => {
    const x = ev.data; if (!x || x.wotw !== 'offline') return;
    const w = WAIT.get(x.k); if (w){ WAIT.delete(x.k); w(); }
    delete PROG[x.k]; changed();
  });
  /* wait for a background save to be stored. Progress comes from the browser's download. */
  function follow(k, m, r, onP, ctl){
    return new Promise((ok, no) => {
      let gone = null;
      const done = async () => {
        clearInterval(gone); r.removeEventListener('progress', tick);
        const n = await getMeta(k).catch(() => null);
        if (n && n.ready) ok();
        else no(Object.assign(new Error(navigator.onLine === false ? 'The internet went away. Tap again to carry on saving.' : 'Saving stopped part way. Tap again to finish.'), {code: 'net'}));
      };
      const tick = () => {
        if (onP) onP(bgFrac(m, r));
        // downloaded: sw.js now stores it and says so; check by hand too, in case that message is missed
        if (r.result && !gone) gone = setInterval(async () => { if (!(await bgGet(m))){ const w = WAIT.get(k); if (w){ WAIT.delete(k); w(); } } }, 2000);
      };
      WAIT.set(k, done);
      r.addEventListener('progress', tick);
      if (ctl) ctl.signal.addEventListener('abort', () => { WAIT.delete(k); clearInterval(gone); r.abort().catch(() => {}); no(new DOMException('Saving cancelled', 'AbortError')); });
    });
  }
  /* hand the remaining pieces to the browser. Answers the download, or null when this browser can't (it then saves from the page). */
  async function bgStart(m, e, H, from, signal){
    const reg = await bgReg(); if (!reg || m.nobg) return null;
    const abs = u => new URL(viaSite ? via(u) : u, location.href).href;
    let urls, est, reqs;
    if (H){
      urls = H.slice(from).map(abs);
      est = H.rate ? Math.round(H.rate * (H.secs || []).slice(from).reduce((a, b) => a + b, 0)) : 0;
      reqs = urls.map(u => new Request(u, {mode: 'cors', credentials: 'omit'}));
    } else {
      // the mp4 in one go, from where an earlier save stopped. Its full size is needed first, to know when it is all there.
      const u = await link(e.id, m.lang);
      const probe = await piece(u, 0, 0, signal).catch(() => null);
      if (!probe || !probe.total) return null;
      m.size = probe.total; m.parts = Math.ceil(probe.total / PIECE);
      urls = [abs(u)]; est = probe.total - from * PIECE;
      reqs = [new Request(urls[0], {mode: 'cors', credentials: 'omit', headers: from ? {Range: `bytes=${from * PIECE}-`} : {}})];
    }
    const id = BGTAG + m.k + '|' + Date.now();
    Object.assign(m, {bg: id, bgUrls: urls, bgStart: from, bgFrom: m.parts ? from / m.parts : 0, bgEst: est, touched: Date.now()});
    await putMeta(m);
    try {
      return await reg.backgroundFetch.fetch(id, reqs, {title: `Saving "${e.title || 'episode'}" for offline`,
        icons: [{src: '/img/app/icon-192.png', sizes: '192x192', type: 'image/png'}]});
    } catch(err){
      delete m.bg; delete m.bgUrls; await putMeta(m).catch(() => {});
      return null;
    }
  }
  /* a page opened while the browser is saving in the background: show its progress */
  async function watchBg(){
    if (!PSUBS.size) return;
    for (const m of await list().catch(() => [])){
      if (m.ready || !m.bg || WATCHED.has(m.bg)) continue;
      const r = await bgGet(m); if (!r) continue;
      WATCHED.add(m.bg);
      r.addEventListener('progress', () => report(m.k, bgFrac(m, r)));
      report(m.k, bgFrac(m, r));
    }
  }

  /* ---------- public ---------- */
  async function list(){
    const uid = me(); if (!uid) return [];
    const now = Date.now(), out = (await allMeta()).filter(m => m.uid === uid).map(m => ({...m, stale: now - (m.checked || 0) > DAYS * 864e5})).sort((a, b) => b.at - a.at);
    // saving: this page is saving it, or the browser is, in the background (bgLive)
    for (const m of out) if (!m.ready){ m.bgLive = !!(m.bg && await bgGet(m)); m.saving = busy.has(m.k) || m.bgLive; if (PROG[m.k] != null) m.pct = PROG[m.k]; }
    return out;
  }
  async function has(id, lang){
    const k = kOf(id, lang); if (busy.has(k)) return 'saving';
    const m = await getMeta(k).catch(() => null); if (!m || m.uid !== me()) return '';
    return m.ready ? 'ready' : m.bg && await bgGet(m) ? 'saving' : 'part';
  }
  const full = (n, other) => Object.assign(new Error(`You can keep ${n} episode${n === 1 ? '' : 's'} offline at a time${other > 0 ? ` (${other} on your other devices)` : ''}. Remove one in Library first.`), {code: 'full'});
  async function save(e, o = {}){
    const uid = me(); if (!uid) throw Object.assign(new Error('Sign in to keep episodes for offline.'), {code: 'signin'});
    if (!window.indexedDB || !window.crypto || !crypto.subtle) throw Object.assign(new Error('This browser cannot keep episodes offline. Try Chrome, Edge or Safari.'), {code: 'browser'});
    const lang = o.lang || 'en', k = kOf(e.id, lang);
    if (busy.has(k)) return busy.get(k).p;
    const mine = await list(), old = mine.find(m => m.k === k);
    if (old && old.ready) return;
    if (!old){
      if (navigator.onLine === false) throw Object.assign(new Error('Connect to the internet to save this episode for offline.'), {code: 'net'});
      let c; try { c = await rpc('offline_claim', {dev: await device(), episode: e.id, lang}); } catch(err){ if (err.status === 401) throw Object.assign(new Error('Sign in to keep episodes for offline.'), {code: 'signin'}); c = undefined; }
      if (c === undefined || c === null){ if (mine.length >= MAX) throw full(MAX); }   // server not set up yet: count on this device
      else {
        setMax(c.max);
        if (!c.ok) throw c.reason === 'off' ? Object.assign(new Error('Watching offline is switched off for now.'), {code: 'off'}) : full(c.max, c.used - mine.filter(m => m.ready || m.saving).length);
      }
    }
    if (navigator.storage && navigator.storage.persist) navigator.storage.persist().catch(() => {});   // ask the browser not to clear it when space runs low
    const ctl = new AbortController(), job = {ctl}, rep = f => { report(k, f); if (o.onProgress) o.onProgress(f); };
    job.p = (async () => {
      const ck = await key(uid);
      // the browser is already saving it in the background (started from another page, or before the app was closed)
      if (old && old.bgLive){ const r = await bgGet(old); if (r) return follow(k, old, r, rep, ctl); }
      const keep = old && (({stale, saving, bgLive, pct, ...x}) => x)(old);
      const m = keep || {k, id: e.id, lang, uid, series: o.series || 'whisker', title: e.title, poster: e.poster, len: e.len, page: o.page || '', size: 0, parts: 0, done: 0, at: Date.now(), checked: Date.now(), ready: false};
      const locked = x => { throw x.status === 402 ? Object.assign(new Error('This episode is for members.'), {code: 'locked'}) : x; };
      // the 360p HLS level when the episode has one (a half-saved mp4 carries on as an mp4)
      let H = old && old.done && !old.hls ? null : await hlsPieces(e.id, lang).catch(x => { if (x.status === 401 || x.status === 402) locked(x); return null; });
      if (old && old.hls && !H){ m.done = 0; m.size = 0; m.parts = 0; }
      m.hls = !!H;
      await putMeta(m); changed();
      let i = m.done || 0, fails = 0;
      if (H) m.parts = H.length;
      // where the browser can, it saves the rest itself, carrying on with this page closed
      const bg = await bgStart(m, e, H, i, ctl.signal).catch(err => { if (err && err.name === 'AbortError') throw err; return null; });
      if (bg){ keepShell(e); changed(); return follow(k, m, bg, rep, ctl); }
      if (H){
        while (i < H.length){
          let buf;
          try { buf = await whole(H[i], ctl.signal); fails = 0; }
          catch(err){
            if (err.name === 'AbortError') throw err;
            if (++fails > 4) throw Object.assign(new Error(navigator.onLine === false ? 'The internet went away. Tap again to carry on saving.' : 'Could not save this episode. Try again.'), {code: 'net'});
            const fresh = await hlsPieces(e.id, lang).catch(locked);   // links ran out: same pieces, fresh links
            if (fresh && fresh.length === H.length) H = fresh;
            continue;
          }
          const iv = crypto.getRandomValues(new Uint8Array(12));
          const data = await crypto.subtle.encrypt({name: 'AES-GCM', iv, additionalData: aad(k, i)}, ck, buf);
          m.size = (i ? m.size : 0) + buf.byteLength; m.done = i + 1;
          m.touched = Date.now();
        await tx(['parts', 'meta'], 'readwrite', (p, s) => { p.put({iv, data}, k + '#' + i); s.put(m); });
          i++;
          rep(i / H.length);
        }
      }
      let u = H ? '' : await link(e.id, lang), total = H ? 1 : m.size || 0;
      while (!H && (!total || i * PIECE < total)){
        const a = i * PIECE, b = a + PIECE - 1;
        let got;
        try { got = await piece(u, a, total ? Math.min(b, total - 1) : b, ctl.signal); fails = 0; }
        catch(err){
          if (err.name === 'AbortError') throw err;
          if (++fails > 4) throw Object.assign(new Error(navigator.onLine === false ? 'The internet went away. Tap again to carry on saving.' : 'Could not save this episode. Try again.'), {code: 'net'});
          u = await link(e.id, lang).catch(locked);
          continue;
        }
        if (!total) total = got.total || got.buf.byteLength;
        const iv = crypto.getRandomValues(new Uint8Array(12));
        const data = await crypto.subtle.encrypt({name: 'AES-GCM', iv, additionalData: aad(k, i)}, ck, got.buf);
        m.size = total; m.done = i + 1; m.parts = Math.ceil(total / PIECE);
        m.touched = Date.now();
        await tx(['parts', 'meta'], 'readwrite', (p, s) => { p.put({iv, data}, k + '#' + i); s.put(m); });
        i++;
        rep(Math.min(1, (i * PIECE) / total));
      }
      m.ready = true; m.checked = Date.now(); await putMeta(m);
      await keepShell(e);
      changed();
    })();
    busy.set(k, job);
    try { await job.p; } finally { busy.delete(k); delete PROG[k]; changed(); }
  }
  function cancel(id, lang){ const j = busy.get(kOf(id, lang)); if (j) j.ctl.abort(); }
  async function remove(id, lang, o = {}){
    const k = kOf(id, lang); cancel(id, lang);
    const m = await getMeta(k); if (!m) return;
    const r = await bgGet(m); if (r) r.abort().catch(() => {});   // stop the browser's download too
    if (!o.quiet) device().then(dev => rpc('offline_release', {dev, keys: [k]})).catch(() => {});
    await tx(['parts', 'meta'], 'readwrite', (p, s) => { for (let i = 0; i < Math.max(m.parts, m.done) + 1; i++) p.delete(k + '#' + i); s.delete(k); });
    if (URLS[k]){ URL.revokeObjectURL(URLS[k]); delete URLS[k]; }
    changed();
  }
  const URLS = {};
  async function url(id, lang){
    const k = kOf(id, lang), uid = me(); if (!uid || !window.indexedDB) return '';
    if (URLS[k]) return URLS[k];
    let m; try { m = await getMeta(k); } catch(e){ return ''; }
    if (!m || !m.ready || m.uid !== uid) return '';
    if (Date.now() - (m.checked || 0) > DAYS * 864e5) return '';   // go online once to keep it
    const ck = await key(uid), d = await db(), out = [];
    for (let i = 0; i < m.parts; i++){
      const x = await req(d.transaction('parts').objectStore('parts').get(k + '#' + i));
      if (!x) return '';
      out.push(await crypto.subtle.decrypt({name: 'AES-GCM', iv: x.iv, additionalData: aad(k, i)}, ck, x.data));
    }
    // a blob URL lives only inside this page; only a few at a time, so memory stays small
    const ks = Object.keys(URLS); if (ks.length >= 3){ URL.revokeObjectURL(URLS[ks[0]]); delete URLS[ks[0]]; }
    return (URLS[k] = URL.createObjectURL(new Blob(out, {type: 'video/mp4'})));
  }
  async function wipe(){
    for (const k of Object.keys(URLS)){ URL.revokeObjectURL(URLS[k]); delete URLS[k]; }
    for (const j of busy.values()) j.ctl.abort();
    try { for (const m of await allMeta()){ const r = await bgGet(m); if (r) r.abort().catch(() => {}); } } catch(e){}
    try { if (navigator.onLine !== false && me()) await Promise.race([device().then(dev => rpc('offline_release', {dev, keys: null})), new Promise(ok => setTimeout(ok, 2500))]); } catch(e){}
    if (dbp){ try { (await dbp).close(); } catch(e){} dbp = null; }
    await new Promise(ok => { const r = indexedDB.deleteDatabase(DB); r.onsuccess = r.onerror = r.onblocked = () => ok(); });
    changed();
  }
  let checking = null;
  function recheck(){
    if (checking || navigator.onLine === false || !me()) return checking || Promise.resolve();
    checking = (async () => {
      const uid = me();
      // copies saved by someone else on this device (an older sign-in) are never kept
      for (const m of await allMeta()) if (m.uid !== uid) await remove(m.id, m.lang, {quiet: true});
      // tell the server what this device holds; a copy whose place was freed from another device is deleted
      try {
        const dev = await device(), mine = await list(), st = await rpc('offline_sync', {dev, keys: mine.filter(m => m.ready || m.saving).map(m => m.k)});
        if (st){
          setMax(st.max); STATE = st;
          for (const m of mine) if ((m.ready || m.saving) && !(st.here || []).includes(m.k)){
            const c = await rpc('offline_claim', {dev, episode: m.id, lang: m.lang}).catch(() => null);
            if (c && !c.ok) await remove(m.id, m.lang, {quiet: true});
          }
        }
      } catch(e){}
      for (const m of await list()){
        if (!m.ready && !m.saving && Date.now() - (m.touched || m.at) > 2 * 36e5){ await remove(m.id, m.lang); continue; }   // half-saved and left for 2 hours: cleared, so it doesn't hold a place
        if (!m.ready || Date.now() - (m.checked || 0) < RECHECK) continue;
        try { await link(m.id, m.lang); m.checked = Date.now(); await putMeta(m); }
        catch(e){ if (e.status === 402 || e.status === 400 || e.status === 404) await remove(m.id, m.lang); if (e.status === 401) break; }
      }
      changed();
    })().catch(() => {}).finally(() => { checking = null; });
    return checking;
  }
  if (window.indexedDB){ addEventListener('online', () => recheck()); setTimeout(recheck, 4000); }
  let STATE = null;
  async function state(){
    try { const st = await rpc('offline_state', {dev: await device()}); if (st){ setMax(st.max); STATE = st; } } catch(e){}
    const mine = await list().catch(() => []);
    return STATE ? {max: STATE.max, used: STATE.used, elsewhere: STATE.elsewhere} : {max: MAX, used: mine.length, elsewhere: 0};
  }
  async function releaseOthers(){ const st = await rpc('offline_release_others', {dev: await device()}); if (st){ setMax(st.max); STATE = st; } changed(); }
  window.WOTW_OFFLINE = {max: () => MAX, state, releaseOthers, list, has, url, save, cancel, remove, wipe, recheck, onChange: f => subs.add(f),
    background: async () => !!(await bgReg()), progress: (id, lang) => PROG[kOf(id, lang)] ?? null, onProgress: f => { PSUBS.add(f); watchBg(); }};
})();
