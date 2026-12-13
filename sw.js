/* Minimal service worker so the site can be installed as an app.
   Only touches same-origin page, script, style and image requests.
   Never touches /api/, share links (/e/), videos, Supabase or anything on another origin. */
const C = 'wotw-v2';
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(C).then(c => c.addAll(['/', '/site.css', '/browse.js', '/img/app/icon-192.png', '/img/logo/mark.svg']).catch(() => {}))); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== C).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin || u.pathname.startsWith('/api/') || u.pathname.startsWith('/e/') || r.headers.has('range')) return;
  if (r.mode === 'navigate' || /\.(html|js|css|json)$/.test(u.pathname)){
    /* network first, so new versions show straight away; cached copy only when offline */
    e.respondWith(fetch(r).then(res => { if (res.ok){ const cp = res.clone(); caches.open(C).then(c => c.put(r, cp)); } return res; }).catch(() => caches.match(r).then(m => m || caches.match('/'))));
  } else if (u.pathname.startsWith('/img/')){
    e.respondWith(caches.match(r).then(m => m || fetch(r).then(res => { if (res.ok){ const cp = res.clone(); caches.open(C).then(c => c.put(r, cp)); } return res; })));
  }
});
