/* Service worker: lets the site be installed as an app, and keeps the pages the player needs for watching offline.
   Only touches same-origin page, script, style, font and image requests.
   Never touches /api/, share links (/e/), videos (/r2/ or any range request), or anything on another origin.
   Episodes kept for offline are NOT here: offline.js keeps them encrypted in IndexedDB. offline.js also fills the
   "wotw-offline-shell" cache with the player pages when the first episode is saved; it is never cleared here.
   Watch offline in the background: where the browser has Background Fetch, offline.js hands an episode's pieces to the
   browser's download manager, which carries on with the app closed. When it is done, the backgroundfetch handlers at
   the end of this file encrypt the pieces into the same IndexedDB storage, with the same key, as offline.js would. */
const C = 'wotw-v7', SHELL = 'wotw-offline-shell';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(C).then(c => c.addAll(['/', '/library', '/config.js', '/gate.js', '/auth.js', '/progress.js', '/offline.js', '/install.js', '/loader.css', '/fonts/fonts.css', '/site.css', '/browse.js', '/img/app/icon-192.png', '/img/logo/mark.svg']).catch(() => {}))); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C && k !== SHELL).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
/* offline: the exact page or file if it was seen before, else the same one with any ?query (e.g. /season?s=2 -> /season,
   /browse.js?v=... -> /browse.js as the offline shell keeps it), else home. The newest copies (C) go before the shell's,
   which date from when the first episode was saved. */
const kept = async (r, o) => (await (await caches.open(C)).match(r, o)) || caches.match(r, o);
/* the browsing pages have nothing that plays without internet: with saved episodes on this device they lead to them (the founder,
   2026-12-23). With none saved the page itself is shown, and config.js decides. Signing out deletes every saved episode. */
const BROWSE = /^\/(index|whisker|vedas|superstitions|science|english|computers|numbers|money|search)?(\.html)?$/;
async function anySaved(){
  try { const d = await odb(); try { return (await oreq(d.transaction('meta').objectStore('meta').getAll())).some(m => m.ready); } finally { d.close(); } } catch(e){ return false; }
}
async function fallback(r){
  const nav = r.mode === 'navigate';
  if (nav && BROWSE.test(new URL(r.url).pathname) && await anySaved()) return Response.redirect('/library#s-off');
  return (await kept(r)) || (await kept(r, {ignoreSearch: true})) || (nav ? caches.match('/') : Response.error());
}
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || u.pathname.startsWith('/api/') || u.pathname.startsWith('/e/') || u.pathname.startsWith('/r2/') || r.headers.has('range')) return;
  if (r.mode === 'navigate' || /\.(html|js|css|json|webmanifest)$/.test(u.pathname)){
    /* network first, so new versions show straight away; cached copy only when offline. Scripts and data always ask the
       server (cache: 'no-cache'), so a page never runs with an older copy of a shared script held in the browser's cache
       (that left the new series pages stuck on the loader, Dec 2026). A page load itself can't take options. */
    e.respondWith((r.mode === 'navigate' ? fetch(r) : fetch(r, {cache: 'no-cache'})).then(res => { if (res.ok){ const cp = res.clone(); caches.open(C).then(c => c.put(r, cp)); } return res; }).catch(() => fallback(r)));
  } else if (u.pathname.startsWith('/img/') || u.pathname.startsWith('/fonts/')){
    e.respondWith(caches.match(r).then(m => m || fetch(r).then(res => { if (res.ok){ const cp = res.clone(); caches.open(C).then(c => c.put(r, cp)); } return res; })));
  }
});

/* ---------- Watch offline, saved in the background (offline.js starts it; see its note at the top) ---------- */
const ODB = 'wotw-offline', OPIECE = 2 * 1048576, OTAG = 'wotw-off|';
const oreq = r => new Promise((ok, no) => { r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); });
function odb(){
  return new Promise((ok, no) => {
    const r = indexedDB.open(ODB, 1);
    r.onupgradeneeded = () => { const d = r.result; d.createObjectStore('meta', {keyPath: 'k'}); d.createObjectStore('parts'); d.createObjectStore('keys'); };
    r.onsuccess = () => ok(r.result); r.onerror = () => no(r.error); r.onblocked = () => no(new Error('storage busy'));
  });
}
const oget = (d, store, key) => oreq(d.transaction(store).objectStore(store).get(key));
const okey = id => id.slice(OTAG.length).replace(/\|\d+$/, '');
/* store what the browser downloaded. Pieces are kept in order up to the first one missing, so a save that broke off
   carries on from there when the viewer taps it again. Answers {m, ready}, or null when the copy was removed meanwhile. */
async function keepPieces(reg){
  const k = okey(reg.id), d = await odb();
  try {
    const m = await oget(d, 'meta', k);
    if (!m || m.bg !== reg.id || m.ready) return null;   // removed, cancelled or signed out while it was downloading
    const ck = await oget(d, 'keys', m.uid); if (!ck) return null;
    const recs = await reg.matchAll(), byUrl = new Map(recs.map(r => [r.request.url, r])), urls = m.bgUrls || [];
    const abs = u => new URL(u, self.location.href).href;
    let saved = 0;
    const put = async (i, buf) => {
      const now = await oget(d, 'meta', k); if (!now || now.bg !== reg.id) throw new Error('gone');
      const iv = crypto.getRandomValues(new Uint8Array(12));
      const data = await crypto.subtle.encrypt({name: 'AES-GCM', iv, additionalData: new TextEncoder().encode(k + '#' + i)}, ck, buf);
      m.done = i + 1; m.touched = Date.now(); saved++;
      await new Promise((ok, no) => { const t = d.transaction(['parts', 'meta'], 'readwrite'); t.oncomplete = ok; t.onerror = t.onabort = () => no(t.error);
        t.objectStore('parts').put({iv, data}, k + '#' + i); t.objectStore('meta').put(m); });
    };
    const body = async u => { const r = byUrl.get(abs(u)); if (!r) return null; try { return await r.responseReady; } catch(e){ return null; } };
    try {
      if (m.hls){
        for (let j = 0; j < urls.length; j++){
          const res = await body(urls[j]); if (!res || !res.ok) break;
          const buf = await res.arrayBuffer(), i = m.bgStart + j;
          m.size = (i ? m.size || 0 : 0) + buf.byteLength;
          await put(i, buf);
        }
      } else {
        // one mp4 download: cut into pieces of the same size offline.js uses (m.size and m.parts were set before it started)
        const res = await body(urls[0]);
        if (res && (res.status === 206 || res.status === 200) && res.body){
          let i = m.bgStart || 0, skip = res.status === 200 ? i * OPIECE : 0, chunks = [], have = 0;
          const flush = async () => { const out = new Uint8Array(have); let o = 0; for (const c of chunks){ out.set(c, o); o += c.byteLength; } chunks = []; have = 0; await put(i, out.buffer); i++; };
          const rd = res.body.getReader();
          for (;;){
            const {done, value} = await rd.read(); if (done) break;
            let v = value;
            if (skip){ if (v.byteLength <= skip){ skip -= v.byteLength; continue; } v = v.subarray(skip); skip = 0; }
            while (v.byteLength){ const n = Math.min(OPIECE - have, v.byteLength); chunks.push(v.subarray(0, n)); have += n; v = v.subarray(n); if (have === OPIECE) await flush(); }
          }
          if (have) await flush();   // the last, shorter piece
        }
      }
    } catch(e){ if (e.message === 'gone') return null; }   // a broken-off download: the whole pieces before it are kept
    const now = await oget(d, 'meta', k); if (!now || now.bg !== reg.id) return null;
    const ready = m.parts > 0 && m.done >= m.parts;
    if (ready){ m.ready = true; m.checked = Date.now(); }
    if (!saved && !ready) m.nobg = true;   // nothing came through this way (e.g. storage refused it): save from the page next time
    delete m.bg; delete m.bgUrls; m.touched = Date.now();
    await new Promise((ok, no) => { const t = d.transaction('meta', 'readwrite'); t.oncomplete = ok; t.onerror = t.onabort = () => no(t.error); t.objectStore('meta').put(m); });
    return {m, ready};
  } finally { d.close(); }
}
const otell = k => self.clients.matchAll({type: 'window', includeUncontrolled: true}).then(cs => cs.forEach(c => c.postMessage({wotw: 'offline', k}))).catch(() => {});
async function ofinished(e){
  const reg = e.registration; if (!reg.id.startsWith(OTAG)) return;
  let r = null; try { r = await keepPieces(reg); } catch(err){}
  try { await e.updateUI({title: !r ? 'Not saved for offline' : r.ready ? `Saved for offline: ${r.m.title || 'episode'}` : 'Saving stopped part way. Open the app and tap the episode to finish.'}); } catch(err){}
  await otell(okey(reg.id));
}
self.addEventListener('backgroundfetchsuccess', e => e.waitUntil(ofinished(e)));
self.addEventListener('backgroundfetchfail', e => e.waitUntil(ofinished(e)));
/* cancelled from the notification: keep what is there, as a paused save */
self.addEventListener('backgroundfetchabort', e => e.waitUntil((async () => {
  const reg = e.registration; if (!reg.id.startsWith(OTAG)) return;
  const k = okey(reg.id);
  try { const d = await odb(); try { const m = await oget(d, 'meta', k); if (m && m.bg === reg.id){ delete m.bg; delete m.bgUrls;
    await new Promise((ok, no) => { const t = d.transaction('meta', 'readwrite'); t.oncomplete = ok; t.onerror = t.onabort = () => no(t.error); t.objectStore('meta').put(m); }); } } finally { d.close(); } } catch(err){}
  await otell(k);
})()));
self.addEventListener('backgroundfetchclick', e => e.waitUntil(self.clients.openWindow('/library')));
