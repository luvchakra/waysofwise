/* Site settings for The Ways of the Wise.
   VIDEO_API:  '/api/video' (the Vercel function in api/video.js). For each episode it checks the paywall
               flags set on /admin and answers {"url": "<short-lived link>", "ttl": 600}, or 402 when
               that episode's video or audio is for members. The page never sees a permanent video URL.
   VIDEO_BASE: used only when VIDEO_API is '' (e.g. a plain static host): a public folder URL (ending in /)
               holding ep01.mp4, ep02.mp4 ... (the "video" names in episodes.json).
   SUPABASE_URL / SUPABASE_KEY: the Supabase project used for sign-in and memberships. The key is the
               public "publishable" key; it is safe in the page (row-level security protects the data). */
window.WOTW = {
  VIDEO_API: '/api/video',
  VIDEO_BASE: '',
  VEDAS_ON_SITE: true, // true once the Vedas videos are uploaded to R2 (vedas/<id>.mp4, e.g. vedas/v01.mp4, vedas/s2e01.mp4)
  SCIENCE_ON_SITE: true, // true once the Science videos are uploaded to R2 (science/<id>.mp4, e.g. science/wos01.mp4)
  SUPABASE_URL: 'https://uunbndrocnohsicgiqdm.supabase.co',
  SUPABASE_KEY: 'sb_publishable_nd3-B_p48ErIHqVgA9-D6w_Al_xJkoi'
};

/* Sign-in state shared by every page (no libraries, runs before anything else):
   1. Domain move: waysofwise.vercel.app/handoff passes a signed-in viewer's session (and resume points)
      to waysofwise.com in the URL fragment (#...&wotw_handoff=...; a fragment never reaches any server).
      Here it is stored the way Supabase stores it and removed from the address bar, so nobody has to sign in again.
   2. The account icon in the top bar shows the viewer's initial when signed in, so it matches the Account page. */
(function(){
  var C = window.WOTW, REF = C.SUPABASE_URL.replace(/^https:\/\//, '').split('.')[0], KEY = 'sb-' + REF + '-auth-token';
  try {
    var m = location.hash.match(/(?:^#|&)wotw_handoff=([A-Za-z0-9_-]+)/);
    if (m){
      var data = JSON.parse(decodeURIComponent(escape(atob(m[1].replace(/-/g, '+').replace(/_/g, '/')))));
      if (data.s && data.s.refresh_token && !localStorage.getItem(KEY)) localStorage.setItem(KEY, JSON.stringify(data.s));
      if (data.p && !localStorage.getItem('wotw.prog')) localStorage.setItem('wotw.prog', JSON.stringify(data.p));
      if (data.e) localStorage.setItem('wotw.hasAccount', '1');
      var rest = location.hash.replace(/(^#|&)wotw_handoff=[A-Za-z0-9_-]+/, '').replace(/^#?&?/, '');
      history.replaceState(null, '', location.pathname + location.search + (rest ? '#' + rest : ''));
    }
  } catch(e){}
  function session(){ try { var s = JSON.parse(localStorage.getItem(KEY) || 'null'); return s && s.refresh_token ? s : null; } catch(e){ return null; } }
  C.session = session;
  /* AVATAR_SECTIONS: written by production/avatars/make_avatars.py (edit CAST/SECTIONS there, then re-run) */
  C.AVATAR_SECTIONS = [{"title": "The Ways of Whisker", "items": [["whisker", "Whisker, the wise grey cat"], ["tiger", "Tiger, the orange kitten"], ["megh", "Megh, the thin grey cat"], ["mithu", "Mithu, the white kitten"], ["sultan", "Sultan, the fluffy house cat"], ["bruno", "Bruno, the big brown cat"]]}, {"title": "The Way of Vedas", "items": [["baby", "Baby"], ["baba", "Baba"], ["ma", "Ma"]]}, {"title": "The Ways of Science", "items": [["tara", "Tara, with the Lab Book"], ["pappu", "Pappu chacha"], ["dadi", "Dadi"], ["kaalu", "Kaalu, the lab cat"]]}, {"title": "Animals", "items": [["owl", "Owl"], ["elephant", "Elephant"], ["monkey", "Monkey"], ["panda", "Panda"], ["bunny", "Bunny"], ["fox", "Fox"], ["frog", "Frog"], ["lion", "Lion"], ["puppy", "Puppy"]]}];
  C.AVATARS = [].concat.apply([], C.AVATAR_SECTIONS.map(function(s){ return s.items.map(function(i){ return i[0]; }); }));   // img/avatars/<id>.svg
  C.avatarSrc = function(id){ return C.AVATARS.indexOf(id) >= 0 ? '/img/avatars/' + id + '.svg' : ''; };
  C.paintIcon = function(){ paintIcon(); };
  function paintIcon(){
    var s = session(), u = s && s.user, a = document.querySelectorAll('a.icon[href$="/account"]');
    if (!s || !a.length) return;
    var md = (u && u.user_metadata) || {}, nm = md.display_name || md.given_name || md.full_name || (u && u.email) || '?';
    var av = C.avatarSrc(md.avatar);
    for (var i = 0; i < a.length; i++){
      if (av){ a[i].innerHTML = '<img src="' + av + '" alt="" width="34" height="34" style="width:34px;height:34px;border-radius:50%;display:block">'; a[i].setAttribute('aria-label', 'Your account (signed in)'); continue; }
      a[i].innerHTML = '<span style="width:32px;height:32px;border-radius:50%;background:#ffd166;color:#3a2400;display:grid;place-items:center;font:800 16px/1 \'Baloo 2\',Inter,sans-serif">' + String(nm).trim().charAt(0).toUpperCase().replace(/[<&>"']/g, '?') + '</span>';
      a[i].setAttribute('aria-label', 'Your account (signed in)');
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', paintIcon); else paintIcon();
})();
