/* Watch progress, history and sharing for The Ways of the Wise. Needs config.js and auth.js first. No libraries.

   Local first: every position is kept in this browser (localStorage "wotw.prog"), so resume is instant and works
   signed out. Signed-in viewers also sync to the server, in batches: every 20 s while
   something changed, on pause / end / episode change, and when the page is hidden or closed. One call carries
   every changed episode. Anything not yet sent waits in "wotw.dirty" and goes with the next sync.
   What this device keeps belongs to one account (see own() below): signing in as someone else, or signing out,
   starts it empty, and a signed-in viewer's history comes back from the server with pull().

   window.WOTW_PROG
     .get(id)                 -> {p, d, c, t, n, title, poster, pg} or null   (p position s, d duration s, c finished, t ms)
     .tick(e, pos, dur)       call from timeupdate (cheap: writes at most every 5 s)
     .played(e, {l, a})       count one play (call when an episode starts playing; l language, a audio only)
     .done(e, dur)            mark finished
     .flush({keepalive})      send changes now
     .pull()                  merge the server's progress into this browser (signed in only) -> Promise<boolean>.
                              The player waits for it before a story starts, so a new device starts at the saved place
     .recent(n)               newest local entries [{id, ...}]
     .resumeAt(id)            seconds to resume from, or 0 (finished, barely started or near the end)
     .hide(id)                remove one episode from history, or everything without an id (resume points stay). Signed in,
                              the account goes first: rejects when it can't be reached, and then nothing has changed
     .rpc(fn, args, {keepalive}) call a server function as the viewer
     .shareUrl(id, at, code)  short link with link preview: /e/<id>?t=<s>&r=<code>
     .claim()                 record share links opened while signed out, once signed in */
(function(){
  const C = window.WOTW || {}, A = window.WOTW_AUTH, K = 'wotw.prog', KD = 'wotw.dirty', KC = 'wotw.claims', MAX = 400;
  const SB = (C.SUPABASE_URL || '').replace(/\/$/, ''), now = () => Date.now();
  const load = k => { try { return JSON.parse(localStorage.getItem(k) || 'null') || {}; } catch(e){ return {}; } };
  const save = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} };
  /* Progress on this device belongs to one account only ("wotw.owner": the signed-in user's id, '' when signed out).
     When someone else signs in, or the owner signs out, everything kept here is dropped before anything is shown or
     sent, so one viewer's history never appears on, or uploads into, another viewer's account. Copies saved before
     this rule existed have no owner and are dropped the same way. */
  const KO = 'wotw.owner';
  function uid(){
    try { const ref = SB.replace(/^https:\/\//, '').split('.')[0], s = JSON.parse(localStorage.getItem(`sb-${ref}-auth-token`) || 'null');
      return (s && s.refresh_token && s.user && s.user.id) || ''; } catch(e){ return ''; }
  }
  function own(){
    const me = uid(); let was = null; try { was = localStorage.getItem(KO); } catch(e){}
    if (was === me) return false;
    try { [K, KD, KC].forEach(k => localStorage.removeItem(k)); localStorage.setItem(KO, me); } catch(e){}
    P = {}; D = {}; return true;
  }
  let P = {}, D = {}, lastWrite = 0, timer = 0;
  own(); P = load(K); D = load(KD);
  /* An episode only just opened here (under 5 s) is not sent until the account has said where the viewer was: on a new device it
     would otherwise replace the saved place with "0:00". pull() then puts the account's place in. */
  let asked = false; const bare = x => !!x && !x.c && !(x.p >= 5);
  const sentIds = new Set();   // episodes in a save call right now (so another tab's queue copy isn't re-added)

  function trim(){
    const ids = Object.keys(P); if (ids.length <= MAX) return;
    ids.sort((a, b) => (P[b].t || 0) - (P[a].t || 0)).slice(MAX).forEach(id => { delete P[id]; delete D[id]; });
  }
  function write(force){
    if (own()) return;   // the account changed: what was in memory belonged to the last viewer
    if (!force && now() - lastWrite < 5000) return;
    lastWrite = now();
    // another tab may have saved since: keep whichever copy of each episode is newer
    const S = load(K), SD = load(KD);
    for (const id in S) if (!P[id] || (S[id].t || 0) > (P[id].t || 0)) P[id] = S[id]; else if (S[id].h && S[id].t === P[id].t) P[id].h = 1;   // removed from history in that tab
    for (const id in SD) if (!D[id] && !sentIds.has(id)) D[id] = SD[id];
    trim(); save(K, P); save(KD, D);
  }
  function entry(e){
    const x = P[e.id] || (P[e.id] = {p: 0, d: 0, c: false, t: 0, n: 0});
    // remember enough to show the episode on the home and library pages without loading any episode list
    if (e.title) x.title = e.title; if (e.poster) x.poster = e.poster;
    x.pg = location.pathname.replace(/^\//, '') + location.search.replace(/[?&](t|r)=[^&]*/g, '').replace(/^&/, '?') + '#' + e.id;
    return x;
  }
  function mark(id, plays){ const d = D[id] || (D[id] = {n: 0}); d.n += plays || 0; arm(); }
  function arm(){ if (!timer) timer = setTimeout(() => { timer = 0; flush(); }, 20000); }

  function tick(e, pos, dur){
    if (!e || !isFinite(pos)) return;
    const x = entry(e), was = x.p;
    x.p = Math.round(pos * 10) / 10; if (dur && isFinite(dur)) x.d = Math.round(dur * 10) / 10; x.t = now(); x.h = 0;
    if (x.d && pos >= x.d - Math.min(15, x.d * 0.05)) x.c = true;
    if (Math.abs(x.p - was) >= 1) { mark(e.id, 0); write(); }
  }
  function played(e, m){ const x = entry(e); if (m){ x.l = m.l || 'en'; x.a = !!m.a; } x.n = (x.n || 0) + 1; x.t = now(); x.h = 0; mark(e.id, 1); write(true); }
  function done(e, dur){ const x = entry(e); x.c = true; if (dur && isFinite(dur)) { x.d = dur; x.p = dur; } x.t = now(); mark(e.id, 0); write(true); flush(); }

  /* the viewer's token without waiting: '' when there is none or it has expired (then the next page load refreshes it) */
  function tokenNow(){
    try {
      const ref = SB.replace(/^https:\/\//, '').split('.')[0], s = JSON.parse(localStorage.getItem(`sb-${ref}-auth-token`) || 'null');
      return s && s.access_token && s.expires_at * 1000 > now() + 30000 ? s.access_token : '';
    } catch(e){ return ''; }
  }
  const signedIn = () => { try { const ref = SB.replace(/^https:\/\//, '').split('.')[0]; return !!localStorage.getItem(`sb-${ref}-auth-token`); } catch(e){ return false; } };

  async function rpc(fn, args, opt = {}){
    if (!SB) throw new Error('no backend');
    const t = opt.keepalive ? tokenNow() : (A ? await A.token() : '');
    if (!t) throw Object.assign(new Error('signed out'), {status: 401});
    const r = await fetch(`${SB}/rest/v1/rpc/${fn}`, {method: 'POST', keepalive: !!opt.keepalive,
      headers: {apikey: C.SUPABASE_KEY, Authorization: 'Bearer ' + t, 'Content-Type': 'application/json'}, body: JSON.stringify(args || {})});
    if (!r.ok) throw Object.assign(new Error(`${fn} ${r.status}`), {status: r.status});
    const txt = await r.text(); return txt ? JSON.parse(txt) : null;
  }

  let sending = null;
  async function flush(opt = {}){
    clearTimeout(timer); timer = 0; if (own()) return; write(true);
    const ids = Object.keys(D).filter(id => asked || !bare(P[id])); if (!ids.length || !signedIn()) return;
    if (sending && !opt.keepalive) return sending;
    const batch = ids.sort((a, b) => ((P[b] || {}).t || 0) - ((P[a] || {}).t || 0)).slice(0, 100);
    const items = batch.filter(id => P[id]).map(id => { const x = P[id]; const it = {id, p: x.p, d: x.d || null, c: !!x.c, n: D[id].n || 0, t: x.t || now()}; if (x.l) { it.l = x.l; it.a = !!x.a; } return it; });
    const sent = {}; batch.forEach(id => sent[id] = D[id].n || 0);
    // take them off the queue now; put them back if the call fails
    batch.forEach(id => { delete D[id]; sentIds.add(id); }); write(true);
    const back = () => { for (const id of batch){ const d = D[id] || (D[id] = {n: 0}); d.n += sent[id]; } write(true); };
    sending = (items.length ? rpc('save_progress', {items}, opt) : Promise.resolve())
      .then(() => { if (Object.keys(D).length) arm(); })
      .catch(err => { back(); if (err && err.status !== 401 && err.status !== 404) arm(); })
      .finally(() => { sending = null; batch.forEach(id => sentIds.delete(id)); });
    return sending;
  }

  async function pull(){
    if (!signedIn()) return false;
    try {
      await flush();
      const m = await rpc('my_progress'); if (!m || typeof m !== 'object') return false;
      for (const [id, [p, d, c, t, h]] of Object.entries(m)){
        const x = P[id];
        if (!x || (t || 0) > (x.t || 0)) P[id] = {...(x || {n: 0}), p, d: d || (x && x.d) || 0, c: !!c || !!(x && x.c), t: t || 0};
        else if (D[id] && bare(x) && p >= 5) Object.assign(x, {p, d: d || x.d || 0, c: !!c});   // only just opened here: the account's place counts
        else if (c && !x.c) x.c = true;
        // removed from history on any device: hidden here too, unless it was watched here since and that isn't sent yet
        if (h && !D[id]) P[id].h = 1; else if (h === 0 && (!x || (t || 0) > (x.t || 0))) P[id].h = 0;
      }
      asked = true; write(true); if (Object.keys(D).length) arm(); return true;
    } catch(e){ return false; }
  }

  function get(id){ return P[id] || null; }
  function recent(n = 20){ return Object.entries(P).filter(([, x]) => x.t && !x.h).sort((a, b) => b[1].t - a[1].t).slice(0, n).map(([id, x]) => ({id, ...x})); }
  function resumeAt(id){ const x = P[id]; if (!x || x.c || !x.p || x.p < 5) return 0; if (x.d && x.p > x.d - 8) return 0; return x.p; }
  async function hide(id){
    if (signedIn()){ await flush(); await rpc('hide_history', {episode: id || null}); }   // waiting positions first: they are older than this
    for (const k of id ? [id] : Object.keys(P)) if (P[k]) P[k].h = 1;
    write(true);
  }

  function shareUrl(id, at, code){
    const q = []; if (at >= 1) q.push('t=' + Math.floor(at)); if (code) q.push('r=' + code);
    return location.origin + '/e/' + encodeURIComponent(id) + (q.length ? '?' + q.join('&') : '');
  }
  /* A share link brought this viewer here (?r=code): remember it, and record it once they are signed in */
  function noteRef(id, code, at){
    if (!/^[a-z0-9]{8}$/.test(code || '') || !id) return;
    const c = load(KC); c[id + ':' + code] = {id, code, at: Math.floor(at || 0), t: now()}; save(KC, c); claim();
  }
  async function claim(){
    if (own()) return; const c = load(KC), keys = Object.keys(c); if (!keys.length || !signedIn()) return;
    for (const k of keys){
      try { await rpc('claim_share', {code: c[k].code, episode: c[k].id, at_s: c[k].at}); delete c[k]; }
      catch(e){ if (e.status === 401) break; if (now() - c[k].t > 30 * 864e5) delete c[k]; }
    }
    save(KC, c);
  }

  addEventListener('pagehide', () => { write(true); flush({keepalive: true}); });
  document.addEventListener('visibilitychange', () => { if (document.hidden){ write(true); flush({keepalive: true}); } });
  // sync anything left over from last time (or from before signing in) shortly after the page settles
  setTimeout(() => { flush(); claim(); }, 3000);

  window.WOTW_PROG = {get, tick, played, done, flush, pull, recent, resumeAt, hide, rpc, shareUrl, noteRef, claim, signedIn};
})();
