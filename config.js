/* Site settings for The Ways of the Wise.
   VIDEO_API:  '/api/video' (the video endpoint). For each episode it checks the paywall
               flags set on /admin and answers {"url": "<short-lived link>", "ttl": 600}, or 402 when
               that episode's video or audio is for members. The page never sees a permanent video URL.
   VIDEO_BASE: used only when VIDEO_API is '' (e.g. a plain static host): a public folder URL (ending in /)
               holding ep01.mp4, ep02.mp4 ... (the "video" names in episodes.json).
   SUPABASE_URL / SUPABASE_KEY: the service used for sign-in and memberships. The key is the
               public "publishable" key; it is safe in the page (the server decides what each account can see). */
window.WOTW = {
  VIDEO_API: '/api/video',
  VIDEO_BASE: '',
  VEDAS_ON_SITE: true, // true once the Vedas videos are uploaded (vedas/<id>.mp4, e.g. vedas/v01.mp4, vedas/s2e01.mp4)
  ENG_ON_SITE: true, // The Ways of English (key eng, eng.json): plays on the site; videos stored as eng/<id>.mp4, e.g. eng/eng01.mp4
  SCIENCE_ON_SITE: true, // true once the Science videos are uploaded (science/<id>.mp4, e.g. science/wos01.mp4)
  NUM_ON_SITE: true, // The Ways of Numbers (key num, num.json): plays on the site; videos stored as num/<id>.mp4, e.g. num/num01.mp4
  MON_ON_SITE: true, // The Ways of Money (key mon, mon.json): plays on the site; videos stored as mon/<id>.mp4, e.g. mon/mon01.mp4
  COMP_ON_SITE: true, // The Ways of Computers (key comp, comp.json): plays on the site; videos stored as comp/<id>.mp4, e.g. comp/cmp01.mp4
  SCI_ON_SITE: true, // The Ways of Science (key sci, sci.json): plays on the site; videos stored as sci/<id>.mp4, e.g. sci/sci01.mp4
  SUPABASE_URL: 'https://uunbndrocnohsicgiqdm.supabase.co',
  SUPABASE_KEY: 'sb_publishable_nd3-B_p48ErIHqVgA9-D6w_Al_xJkoi'
};

/* Crash alerts: when one of our own scripts breaks on a page, the admins get an email (send-email, kind "site_error";
   lib/alert.js does the same for the server). Sent: the error, the code line, the page's path and the browser's name.
   Never who the viewer is. Left out: browser extensions, lost connections, blocked autoplay, and anything that isn't
   the live site. At most 3 per page; the email service sends each problem once a day. */
(function(){
  if (typeof document === 'undefined' || location.hostname !== 'waysofwise.com' || navigator.webdriver) return;
  var sent = [], OWN = location.origin + '/';
  function report(err, message, place){
    try {
      var stack = String(err && err.stack || ''), name = String(err && err.name || '');
      message = String(message || '');
      if (!message || sent.length >= 3 || sent.indexOf(message) >= 0 || navigator.onLine === false) return;
      if (/-extension:\/\//.test(stack + place) || (place + stack).indexOf(OWN) < 0) return;
      if (/^(AbortError|NotAllowedError)$/.test(name) || /failed to fetch|load failed|networkerror|network connection|ResizeObserver loop/i.test(message)) return;
      sent.push(message);
      fetch(window.WOTW.SUPABASE_URL + '/functions/v1/send-email', {method: 'POST', keepalive: true, headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({kind: 'site_error', source: 'browser', message: message.slice(0, 300), place: place.slice(0, 200),
          stack: stack.slice(0, 800), page: location.pathname.slice(0, 100), device: navigator.userAgent.slice(0, 200)})}).catch(function(){});
    } catch(e){}
  }
  window.addEventListener('error', function(e){ if (e.message) report(e.error, e.message, (e.filename || '') + ':' + (e.lineno || 0)); });
  window.addEventListener('unhandledrejection', function(e){ var r = e.reason; if (r && r.stack) report(r, (r.name || 'Error') + ': ' + r.message, ''); });
})();

/* Sign-in state shared by every page (no libraries, runs before anything else). The account icon in the top bar shows
   the viewer's initial when signed in, so it matches the Account page.
   Never take a session from the address bar here: only auth.js does that, and it asks first (see "Sign-in links" there). */
(function(){
  var C = window.WOTW, REF = C.SUPABASE_URL.replace(/^https:\/\//, '').split('.')[0], KEY = 'sb-' + REF + '-auth-token';
  function session(){ try { var s = JSON.parse(localStorage.getItem(KEY) || 'null'); return s && s.refresh_token ? s : null; } catch(e){ return null; } }
  C.session = session;
  /* AVATAR_SECTIONS: written by production/avatars/make_avatars.py (edit CAST/SECTIONS there, then re-run) */
  C.AVATAR_SECTIONS = [{"title": "The Ways of Whisker", "items": [["whisker", "Whisker, the wise grey cat"], ["tiger", "Tiger, the orange kitten"], ["megh", "Megh, the thin grey cat"], ["mithu", "Mithu, the white kitten"], ["sultan", "Sultan, the fluffy house cat"], ["bruno", "Bruno, the big brown cat"]]}, {"title": "The Way of Vedas", "items": [["baby", "Baby"], ["baba", "Baba"], ["ma", "Ma"]]}, {"title": "The Ways of Superstitions", "items": [["tara", "Tara, with the Lab Book"], ["pappu", "Pappu chacha"], ["dadi", "Dadi"], ["kaalu", "Kaalu, the lab cat"]]}, {"title": "Animals", "items": [["owl", "Owl"], ["elephant", "Elephant"], ["monkey", "Monkey"], ["panda", "Panda"], ["bunny", "Bunny"], ["fox", "Fox"], ["frog", "Frog"], ["lion", "Lion"], ["puppy", "Puppy"]]}];
  C.AVATARS = [].concat.apply([], C.AVATAR_SECTIONS.map(function(s){ return s.items.map(function(i){ return i[0]; }); }));   // img/avatars/<id>.svg
  C.avatarSrc = function(id){ return C.AVATARS.indexOf(id) >= 0 ? '/img/avatars/' + id + '.svg' : ''; };
  /* Membership badge: a small emblem and ring colour on the viewer's picture, by the kind of member they are.
     The tier comes from my_account() and is remembered on this device (wotw.tier) so every page can
     draw it at once; it is checked again in the background every 10 minutes, so a change of tier shows by itself.
     Paid plans (monthly, annual, family) get their badge as soon as payments set membership_plan. */
  C.TIERS = {
    admin:  {e: '\u{1F451}', label: 'Admin',  c: '#ffd166', about: 'You run the site. Every episode is open.'},
    pilot:  {e: '\u{1F680}', label: 'Pilot',  c: '#a594ff', about: 'You are one of our first testers. Every episode is open for you.'},
    member: {e: '\u2B50',    label: 'Member', c: '#f6a540', about: 'Thank you for being a member. Every episode is open.'},
    family: {e: '\u{1F3E1}', label: 'Family', c: '#ff8fb1', about: 'Your family membership opens every episode.'},
    free:   {e: '\u{1F331}', label: 'Free',   c: '#6fd3c4', about: 'Free episodes are open for you.'}
  };
  C.tierKey = function(a){
    if (!a || !a.signed_in) return '';
    if (a.is_admin) return 'admin';
    if (a.tier_name) return 'pilot';                       // an active invite tier (Pilot)
    var t = String(a.tier || '');
    if (t === 'family') return 'family';
    if (a.is_member || /^(member|monthly|annual)$/.test(t)) return 'member';
    return 'free';
  };
  function myEmail(){ var s = session(); return (s && s.user && s.user.email || '').toLowerCase(); }
  C.tier = function(){
    try { var t = JSON.parse(localStorage.getItem('wotw.tier') || 'null'); return t && t.email === myEmail() && C.TIERS[t.k] ? t : null; } catch(e){ return null; }
  };
  C.setTier = function(a){
    var k = C.tierKey(a); if (!k) return;
    var was = C.tier();
    /* an admin whose tier wasn't known yet when this page drew its episodes: draw again so flagged episodes show */
    if (k === 'admin' && !(was && was.k === 'admin') && C._flagHid) setTimeout(function(){ location.reload(); }, 50);
    try { localStorage.setItem('wotw.tier', JSON.stringify({k: k, name: a.tier_name || '', email: myEmail(), at: Date.now()})); } catch(e){}
    paintIcon();
    try { document.dispatchEvent(new CustomEvent('wotw:tier', {detail: k})); } catch(e){}
  };
  /* ask the server for the tier without loading its library: the saved token goes straight to /rest/v1/rpc */
  C.refreshTier = function(force){
    var s = session(), t = C.tier();
    if (!s || !s.access_token || !(s.expires_at * 1000 > Date.now() + 30000)) return;
    if (!force && t && Date.now() - t.at < 6e5) return;
    fetch(C.SUPABASE_URL + '/rest/v1/rpc/my_account', {method: 'POST', cache: 'no-store',
      headers: {apikey: C.SUPABASE_KEY, Authorization: 'Bearer ' + s.access_token, 'Content-Type': 'application/json'}, body: '{}'})
      .then(function(r){ return r.ok ? r.json() : null; }).then(function(a){ if (a) C.setTier(a); }).catch(function(){});
  };
  /* Feature flags (switched on the admin page, Settings tab). An episode with
     "flag": "<key>" in its series list is shown only to admins until that flag is on; a flag the database doesn't
     know, or can't be asked about, counts as off. /api/video applies the same rule, so this only decides the lists.
     C.shown(list) -> Promise of the episodes this viewer may see; admins get every one, flagged-off ones marked flagOff.
     An episode whose "added" time is still to come is hidden the same way until that moment (Sunday releases: the founder,
     2026-12-28, "every Sunday morning 10 am"); it needs no flag, and admins see it marked flagOff and dueAt. */
  var FLAGS = null;
  C.flags = function(){
    return FLAGS || (FLAGS = fetch(C.SUPABASE_URL + '/rest/v1/rpc/feature_flags', {method: 'POST', cache: 'no-store',
      headers: {apikey: C.SUPABASE_KEY, Authorization: 'Bearer ' + C.SUPABASE_KEY, 'Content-Type': 'application/json'}, body: '{}'})
      .then(function(r){ return r.ok ? r.json() : {}; }).then(function(f){ return f && typeof f === 'object' ? f : {}; }).catch(function(){ return {}; }));
  };
  /* When each flag that is on was switched on, {"<key>": "<ISO time>"}. A flagged episode
     counts as new from then, not from when it was uploaded. A database without that function gives {}. */
  var FLAG_ON = null;
  C.flagsOnAt = function(){
    return FLAG_ON || (FLAG_ON = fetch(C.SUPABASE_URL + '/rest/v1/rpc/feature_flags_on_at', {method: 'POST', cache: 'no-store',
      headers: {apikey: C.SUPABASE_KEY, Authorization: 'Bearer ' + C.SUPABASE_KEY, 'Content-Type': 'application/json'}, body: '{}'})
      .then(function(r){ return r.ok ? r.json() : {}; }).then(function(f){ return f && typeof f === 'object' ? f : {}; }).catch(function(){ return {}; }));
  };
  /* "New episode" badge, Netflix style: for NEW_DAYS days after an episode reached viewers. That is its "added" time in
     the series list (UTC, ISO), or for a flagged episode the later of that and when its flag went on (C.shown sets
     e.newFrom). An episode with no "added", or one an admin sees only because its flag is still off, is never new. */
  C.NEW_DAYS = 7;
  /* Only episodes that reach viewers on 19 Dec 2026 (India time) or later count as new; everything
     already on the site before the badge existed is not. */
  C.NEW_SINCE = Date.parse('2026-12-18T18:30:00Z');
  C.isNew = function(e, now){
    if (!e || e.flagOff) return false;
    var t = Date.parse(e.newFrom || e.added || ''); if (!t || t < C.NEW_SINCE) return false;
    var age = (now || Date.now()) - t;
    return age >= -36e5 && age < C.NEW_DAYS * 864e5;
  };
  /* What a season is called on the site. The series that follow the school classes call theirs Basic, Intermediate and Advanced
     (the founder, 2026-12-23); the others say "Season 1". Links, ids and the "season" field in the lists stay numbers.
     C.epTag is the short form on small labels: "S1 E4", or "Basic E4". */
  var BIA = ['Basic', 'Intermediate', 'Advanced'];
  C.LEVELS = {sci: BIA.concat('How Nature Built It'), eng: BIA, comp: BIA, num: BIA.concat('Sunday Stories'), mon: BIA};
  C.seasonName = function(series, n){ return (C.LEVELS[series] || [])[n - 1] || 'Season ' + n; };
  C.epTag = function(series, s, ep){ return ((C.LEVELS[series] || [])[s - 1] || 'S' + s) + ' E' + ep; };
  /* Age guide (2026-12-25): the age a story is made for, and up, per season or level; a season not listed takes the last one.
     School levels: the lowest class on the series page + 3, two years ahead of the class itself (Class 1 = age 6), because a
     story is easier than the lesson (the founder, 2026-12-25: "age shown could be lower"). The others go by how hard the story is to follow
     and the feelings in it: Whisker's later seasons touch on loss and growing old. It is our own advice, not an official rating.
     Explained to parents on /parents#ages. AGE_BANDS are the buttons on /search: each story sits in exactly one, by its starting age. */
  C.AGES = {whisker: [2, 3], vedas: [5], science: [5], eng: [4, 9, 12], sci: [6, 9, 12, 3], comp: [4, 9, 12], num: [4, 9, 12, 4], mon: [4, 9, 12]};
  C.AGE_BANDS = [[2, 3, '2 to 3'], [4, 8, '4 to 8'], [9, 11, '9 to 11'], [12, 99, '12 and up']];
  C.ageFrom = function(series, n){ var a = C.AGES[series] || []; return a[(n || 1) - 1] || a[a.length - 1] || 0; };
  C.ageLabel = function(series, n){ var a = C.ageFrom(series, n); return a ? 'Ages ' + a + '+' : ''; };
  C.isAdminViewer = function(){ var t = session() && C.tier(); return !!(t && t.k === 'admin'); };
  C.dueAt = function(e, now){ var t = Date.parse(e && e.added || ''); return t > (now || Date.now()) ? t : 0; };
  C.shown = function(list){
    list = Array.isArray(list) ? list : [];
    var boss = C.isAdminViewer();
    list = list.map(function(e){
      var t = C.dueAt(e); if (!t) return e;
      if (!boss) return null;
      var d = {}; for (var k in e) d[k] = e[k]; delete d.flag; d.flagOff = true; d.dueAt = t; return d;
    }).filter(Boolean);
    if (!list.some(function(e){ return e && e.flag; })) return Promise.resolve(list);
    return Promise.all([C.flags(), C.flagsOnAt()]).then(function(r){
      var F = r[0], ON = r[1], adm = C.isAdminViewer(), out = [];
      for (var i = 0; i < list.length; i++){
        var e = list[i];
        if (!e || !e.flag){ out.push(e); continue; }
        if (F[e.flag] === true){
          var on = Date.parse(ON[e.flag] || ''), up = Date.parse(e.added || '');
          if (on && !(up > on)){ var y = {}; for (var j in e) y[j] = e[j]; y.newFrom = ON[e.flag]; e = y; }
          out.push(e); continue;
        }
        if (adm){ var x = {}; for (var k in e) x[k] = e[k]; x.flagOff = true; out.push(x); } else C._flagHid = true;
      }
      return out;
    });
  };
  /* the small emblem: sits on the bottom-right (or top-right) of a round picture of the given size */
  C.tierBadge = function(k, size, top){
    var T = C.TIERS[k]; if (!T) return '';
    var d = Math.max(16, Math.round(size * (top ? 0.36 : 0.46)));
    return '<span class="tierdot" title="' + T.label + '" style="position:absolute;right:' + (-Math.round(d * 0.22)) + 'px;' + (top ? 'top' : 'bottom') + ':' + (-Math.round(d * 0.22)) + 'px;width:' + d + 'px;height:' + d +
      'px;border-radius:50%;background:#1d1220;box-shadow:0 0 0 2px ' + T.c + ';display:grid;place-items:center;font-size:' + Math.round(d * 0.62) + 'px;line-height:1;pointer-events:none">' + T.e + '</span>';
  };
  C.paintIcon = function(){ paintIcon(); };
  function paintIcon(){
    var s = session(), u = s && s.user, a = document.querySelectorAll('a.icon[href$="/account"]');
    paintChips(); paintFeedback();
    if (!a.length) return;
    /* signed out: put back the plain person outline the page was served with (kept on first paint), so no picture,
       badge or initial of the last viewer stays in the top bar */
    if (!s){
      for (var j = 0; j < a.length; j++){
        if (a[j].hasAttribute('data-plain')){ a[j].innerHTML = a[j].getAttribute('data-plain'); a[j].setAttribute('aria-label', 'Account'); }
      }
      return;
    }
    var md = (u && u.user_metadata) || {}, nm = md.display_name || md.given_name || md.full_name || (u && u.email) || '?';
    var av = C.avatarSrc(md.avatar), t = C.tier(), T = t && C.TIERS[t.k];
    var ring = T ? 'box-shadow:0 0 0 2px ' + T.c + ';' : '';
    var label = 'Your account' + (T ? ' (' + T.label + ')' : ' (signed in)');
    for (var i = 0; i < a.length; i++){
      if (!a[i].hasAttribute('data-plain')) a[i].setAttribute('data-plain', a[i].innerHTML);
      var pic = av ? '<img src="' + av + '" alt="" width="32" height="32" style="width:32px;height:32px;border-radius:50%;display:block;' + ring + '">'
        : '<span style="width:32px;height:32px;border-radius:50%;background:#ffd166;color:#3a2400;display:grid;place-items:center;font:800 16px/1 \'Baloo 2\',Inter,sans-serif;' + ring + '">' + String(nm).trim().charAt(0).toUpperCase().replace(/[<&>"']/g, '?') + '</span>';
      a[i].innerHTML = '<span style="position:relative;display:block">' + pic + (T ? C.tierBadge(t.k, 32) : '') + '</span>';
      a[i].setAttribute('aria-label', label);
    }
  }
  /* any element with data-tier-chip shows the viewer's tier as a small label (e.g. under the greeting on Home) */
  function paintChips(){
    var els = document.querySelectorAll('[data-tier-chip]'), t = session() && C.tier(), T = t && C.TIERS[t.k];
    for (var i = 0; i < els.length; i++){
      els[i].hidden = !T; if (!T) continue;
      els[i].textContent = T.e + ' ' + (t.k === 'pilot' && t.name ? t.name : T.label);
      els[i].style.cssText = 'display:inline-flex;align-items:center;gap:4px;margin-left:8px;padding:3px 10px;border-radius:99px;vertical-align:middle;font:700 12.5px/1.3 Inter,sans-serif;color:' + T.c + ';background:rgba(255,255,255,.06);border:1px solid ' + T.c + '55';
    }
  }
  /* The bright "Feedback / complaints" button (the founder, 2026-12-26 and 29), for signed-in viewers: floating at the bottom right of every browsing page, in the
     top bar on a TV, and beside the video on a wide screen (there it attaches the story). Admin -> Feedback switches it off for everyone.
     The last answer is kept on the device, so the button doesn't jump in or out; only a clear "no" hides it. */
  var FB_KEY = 'wotw.fbtn', FB_ICON = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 01-8 8H4l2-3.2A8 8 0 1121 12z"/><path d="M9 10.5h8M9 14h5"/></svg>';
  function paintFeedback(){
    var off = false, b = document.querySelectorAll('.fbk')[0], tv;
    try { off = localStorage.getItem(FB_KEY) === '0'; } catch(e){}
    if (off || !session() || /^\/(feedback|admin|invite)(\.html)?$/.test(location.pathname)){ if (b) b.remove(); return; }
    if (b) return;
    tv = document.documentElement.classList.contains('tv');
    var bar = document.querySelector('.appbar'), gob = document.querySelector('header.top .gob');
    if (!bar && (!gob || tv)) return;
    b = document.createElement('a'); b.className = 'fbk'; b.href = '/feedback'; b.innerHTML = FB_ICON + '<span>Feedback / complaints</span>';
    if (gob){ b.addEventListener('click', function(){ var id = location.hash.slice(1); b.href = '/feedback' + (/^[a-z0-9]{2,16}$/.test(id) ? '?ep=' + id : ''); }); gob.appendChild(b); }
    else if (tv) bar.insertBefore(b, bar.querySelector('a.icon'));
    else document.body.appendChild(b);
  }
  function askFeedback(){
    if (!session()) return;
    fetch(C.SUPABASE_URL + '/rest/v1/rpc/feedback_button', {method: 'POST', cache: 'no-store',
      headers: {apikey: C.SUPABASE_KEY, Authorization: 'Bearer ' + C.SUPABASE_KEY, 'Content-Type': 'application/json'}, body: '{}'})
      .then(function(r){ return r.ok ? r.json() : null; }).then(function(on){
        if (on !== true && on !== false) return;
        try { if (on) localStorage.removeItem(FB_KEY); else localStorage.setItem(FB_KEY, '0'); } catch(e){}
        paintFeedback();
      }).catch(function(){});
  }
  function boot(){ paintIcon(); C.refreshTier(); askFeedback(); }
  /* signing out in another tab (or the session being dropped there) clears this tab's top bar too */
  window.addEventListener('storage', function(e){ if (e.key === null || e.key === KEY || e.key === 'wotw.tier') paintIcon(); });
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();

/* Series sheet: the Series tab at the bottom of a phone opens all eight series, with their faces (site.css .sersh). A <dialog>, so
   the phone's Back button and Esc close it. Without it (a very old browser) the tab's own link opens /search, which lists them too.
   A new series gets a line here. */
(function(){
  if (typeof document === 'undefined') return;
  var ALL = [['whisker', 'Whisker', '#f7882f'], ['vedas', 'Vedas', '#7b61ff'], ['superstitions', 'Superstitions', '#14a89a'], ['english', 'English', '#e5533d'],
    ['science', 'Science', '#2ea043'], ['computers', 'Computers', '#e85d9a'], ['numbers', 'Numbers', '#3b82f6'], ['money', 'Money', '#c99a2e']], d;
  function build(){
    var here = location.pathname.replace(/^\/|\.html$/g, '');
    d = document.createElement('dialog'); d.className = 'sersh'; d.setAttribute('aria-label', 'All series');
    d.innerHTML = '<header><h2>Pick a series</h2><button type="button" aria-label="Close"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></header><nav aria-label="Series">' +
      ALL.map(function(s){ return '<a href="/' + s[0] + '" style="--c:' + s[2] + '"' + (s[0] === here ? ' aria-current="page"' : '') + '><img src="/img/home/' + s[0] + '.webp" alt="" width="52" height="52">' + s[1] + '</a>'; }).join('') + '</nav>';
    d.addEventListener('click', function(e){ if (e.target === d || e.target.closest('button')) d.close(); }); /* the dark part around it, or the cross */
    document.body.appendChild(d);
  }
  document.addEventListener('click', function(e){
    var a = e.target.closest && e.target.closest('.tabbar .ser');
    if (!a || !window.HTMLDialogElement || e.ctrlKey || e.metaKey || e.shiftKey) return;
    e.preventDefault(); if (!d) build(); if (!d.open) d.showModal();
  });
  /* coming back to a page the browser kept: not with the sheet still open */
  window.addEventListener('pageshow', function(e){ if (e.persisted && d && d.open) d.close(); });
})();

/* TV mode (tv.js, tv.css): the site driven by a TV remote. On inside the Android TV app (tv-app/, which adds
   "WaysOfWiseTV" to its browser name), or on any browser after opening /?tv=1 (/?tv=0 turns it off). Nobody else
   downloads those two files. document.write keeps them ahead of the page, so it never flashes the phone layout. */
(function(){
  if (typeof document === 'undefined') return;
  var on = /WaysOfWiseTV/.test(navigator.userAgent), q = /[?&]tv=([01])\b/.exec(location.search);
  try { if (q) localStorage.setItem('wotw.tv', q[1]); on = on || localStorage.getItem('wotw.tv') === '1'; } catch(e){}
  if (!on) return;
  document.documentElement.classList.add('tv');
  document.write('<link rel="stylesheet" href="/tv.css"><script src="/tv.js"><\/script>');
})();

/* The player opens on top of the page that was tapped, in a frame, instead of replacing it (the founder, 2026-12-26: a video "should
   always open automatically in unmuted state"). A browser allows sound only after a tap, and Firefox forgets the tap when the
   page changes, so there every story opened silent. The address, Back, Forward and refresh work as for a page of its own.
   In the frame, a link to another season or series opens a new frame here and all others leave it. Not on a TV (its app allows sound), nor on an
   iPhone or iPad (a tap counts there only for the video that was tapped). Checked by production/tools/play_check.js. */
(function(){
  if (typeof document === 'undefined' || !window.top) return;   // no window: a check that only reads the settings
  var H = document.documentElement, UA = navigator.userAgent, frame = null, shown, before;
  function story(u){ return u.origin === location.origin && /^\/season(\.html)?$/.test(u.pathname); }
  function link(e){ var a = e.target.closest && e.target.closest('a[href]'); return a && !a.target && !a.hasAttribute('download') ? a : null; }
  function plain(e){ return !e.button && !e.ctrlKey && !e.metaKey && !e.shiftKey && !e.altKey; }
  function same(u){ return u.pathname === location.pathname && u.search === location.search; }
  if (window !== window.top){
    window.addEventListener('click', function(e){
      var a = link(e), u = a && new URL(a.href);
      if (!u || a.getAttribute('href').charAt(0) === '#') return;
      if (!story(u) || !top.WOTW.openStory) a.target = '_top'; else if (plain(e) && !same(u)){ e.preventDefault(); top.WOTW.openStory(u.href); }
    }, true);
    return;
  }
  if (H.classList.contains('tv') || /iP(hone|ad|od)/.test(UA) || (/Macintosh/.test(UA) && navigator.maxTouchPoints > 1)) return;
  /* a refreshed player is a page of its own, not one on top of another */
  if (story(location) && history.state && history.state.player) history.replaceState(null, '', location.href);
  var css = document.createElement('style');
  css.textContent = '.playerf{position:fixed;inset:0;width:100%;height:100%;border:0;z-index:9999;background:#170f19}html.playing{overflow:hidden}html.playing body>:not(.playerf){visibility:hidden!important}';
  document.head.appendChild(css);
  /* the player pauses first: it must not carry on as sound alone, or change this page's address on its way out */
  function drop(){ var f = frame; frame = null; try { f.contentDocument.dispatchEvent(new CustomEvent('wotw:player')); } catch(e){} f.remove(); }
  function open(){
    var color = document.querySelector('meta[name=theme-color]');
    if (frame) drop(); else before = {title: document.title, color: color && color.content};
    document.querySelectorAll('dialog[open]').forEach(function(d){ d.close(); });
    document.dispatchEvent(new CustomEvent('wotw:player'));   // a story already playing on this page pauses
    frame = document.createElement('iframe'); frame.className = 'playerf'; frame.title = 'Video player';
    frame.allow = 'autoplay; fullscreen; picture-in-picture; web-share; clipboard-write; screen-wake-lock'; frame.allowFullscreen = true;
    frame.addEventListener('load', function(){
      if (this !== frame) return;
      var w = frame.contentWindow, here;
      try { here = w.location; if (here.href === 'about:blank') return; if (!story(here)) return location.replace(here.href); document.title = w.document.title; } catch(e){ return; }   // signed out, or offline: that page takes over
      w.focus();
    });
    shown = history.state.player; frame.src = location.href; H.classList.add('playing'); document.body.appendChild(frame); frame.focus();
  }
  function close(){
    if (!frame) return;
    var color = document.querySelector('meta[name=theme-color]');
    drop(); H.classList.remove('playing'); document.title = before.title; if (color) color.content = before.color;
  }
  window.addEventListener('click', function(e){
    var a = link(e), u;
    if (!a || e.defaultPrevented || !plain(e)) return;
    u = new URL(a.href); if (!story(u) || same(u)) return;
    e.preventDefault(); window.WOTW.openStory(u.href);
  });
  window.WOTW.openStory = function(url){ history.pushState({player: Date.now()}, '', url); open(); };
  /* the player moved on to another episode: this page's address follows */
  window.WOTW.storyAt = function(w, url){ if (frame && w === frame.contentWindow) history.replaceState(history.state, '', url); };
  /* Back out of full screen in the frame may arrive here too: that player stays */
  window.addEventListener('popstate', function(e){ var id = e.state && e.state.player; if (!id) close(); else if (!frame || id !== shown) open(); });
})();

/* No internet: the browsing pages (Home and the series pages) have nothing that plays, so a signed-in viewer goes straight
   to the saved videos in Library (the founder, 2026-12-23). Checked when such a page opens, when the app comes back to the front,
   and when the connection drops while it is open. sw.js does the same when a page can't be fetched at all. The player is left
   alone: it plays saved episodes, and pauses and carries on by itself for the others. Not on a TV (nothing is saved there). */
(function(){
  if (typeof document === 'undefined' || document.documentElement.classList.contains('tv')) return;
  if (!/^\/(index|whisker|vedas|superstitions|science|english|computers|numbers|money|search)?(\.html)?$/.test(location.pathname)) return;
  var busy = false;
  function check(){
    if (busy || document.documentElement.classList.contains('playing') || navigator.onLine !== false || document.visibilityState === 'hidden' || !window.WOTW.session()) return;
    busy = true;
    /* some computers say "offline" while the internet works: make sure with one tiny request (HEAD never comes from a cache here) */
    fetch('/favicon.svg', {method: 'HEAD', cache: 'no-store'}).then(function(){ busy = false; }, function(){
      busy = false; if (navigator.onLine === false) location.replace('/library#s-off');
    });
  }
  check();
  addEventListener('popstate', check);   // the player that was open on top is closed
  addEventListener('offline', function(){ setTimeout(check, 2000); });   // a blip of a second or two moves nobody
  addEventListener('pageshow', function(e){ if (e.persisted) check(); });
  document.addEventListener('visibilitychange', check);
})();
