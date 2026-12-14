/* Service worker: lets the site be installed as an app, and keeps the pages the player needs for watching offline.
   Only touches same-origin page, script, style, font and image requests.
   Never touches /api/, share links (/e/), videos (/r2/ or any range request), Supabase or anything on another origin.
   Episodes kept for offline are NOT here: offline.js keeps them encrypted in IndexedDB. offline.js also fills the
   "wotw-offline-shell" cache with the player pages when the first episode is saved; it is never cleared here. */
const C = 'wotw-v4', SHELL = 'wotw-offline-shell';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(C).then(c => c.addAll(['/', '/site.css', '/browse.js', '/img/app/icon-192.png', '/img/logo/mark.svg']).catch(() => {}))); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C && k !== SHELL).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
/* offline: the exact page if it was seen before, else the same page with any ?query (e.g. /season?s=2 -> /season), else home */
const fallback = r => caches.match(r).then(m => m || (r.mode === 'navigate' ? caches.match(r, {ignoreSearch: true}) : null)).then(m => m || (r.mode === 'navigate' ? caches.match('/') : Response.error()));
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || u.pathname.startsWith('/api/') || u.pathname.startsWith('/e/') || u.pathname.startsWith('/r2/') || r.headers.has('range')) return;
  if (r.mode === 'navigate' || /\.(html|js|css|json|webmanifest)$/.test(u.pathname)){
    /* network first, so new versions show straight away; cached copy only when offline */
    e.respondWith(fetch(r).then(res => { if (res.ok){ const cp = res.clone(); caches.open(C).then(c => c.put(r, cp)); } return res; }).catch(() => fallback(r)));
  } else if (u.pathname.startsWith('/img/') || u.pathname.startsWith('/fonts/')){
    e.respondWith(caches.match(r).then(m => m || fetch(r).then(res => { if (res.ok){ const cp = res.clone(); caches.open(C).then(c => c.put(r, cp)); } return res; })));
  }
});
