/* Who may watch. Signed-out visitors get only the public pages (landing /, /parents, /privacy, /terms, /account
   to join or log in) and can't play anything; api/video.js refuses them too. A members-only page with no active
   sign-in goes straight to the log-in page (/account), remembering the page, and signing in comes straight back to it.
   That also happens mid-use: when the sign-in runs out or is ended on the server (signed out everywhere, password
   changed, removed by an admin), or when this browser signs out in another tab.
   Needs config.js first. Tiny and synchronous, so a gated page never flashes before it moves on.
   <script src="gate.js" data-guard></script>   on a members-only page: signed out -> the log-in page
   window.WOTW_GATE.in            true when this browser holds a sign-in
   window.WOTW_GATE.setNext(url)  where to go after the next sign-in (kept for an hour)
   window.WOTW_GATE.pending()     the remembered page, or ''
   window.WOTW_GATE.toLogin(ended) send the viewer to the log-in page now (ended: say their sign-in ended)
   On /account (load it after auth.js) a fresh sign-in goes on to the remembered page, except from
   a "choose a new password" link: that page stays until the password is saved, then account.html moves on.
   A link that waits for the viewer's yes (WOTW_AUTH.link) also stays; account.html moves on after it. */
(function(){
  var C = window.WOTW || {}, ref = (C.SUPABASE_URL || '').replace(/^https:\/\//, '').split('.')[0], KEY = 'sb-' + ref + '-auth-token', NK = 'wotw.next', HOUR = 36e5;
  function has(){ try { return C.session ? !!C.session() : !!localStorage.getItem(KEY); } catch(e){ return false; } }
  var signed = has(), ACCOUNT = /\/account(\.html)?$/.test(location.pathname), me = document.currentScript, guard = !!(me && me.hasAttribute('data-guard'));
  function setNext(u){ try { if (/^\/(?!\/)/.test(u)) localStorage.setItem(NK, JSON.stringify({u: u, t: Date.now()})); } catch(e){} }
  function pending(){ try { var x = JSON.parse(localStorage.getItem(NK) || 'null'); return x && x.u && Date.now() - x.t < HOUR ? x.u : ''; } catch(e){ return ''; } }
  /* after signing in, go back to the episode or series page the viewer came from; a saved Account or Library
     sends them Home instead (every sign-in lands on Home). With nothing saved, account.html sends them Home. */
  function goNext(){ var u = pending(); try { localStorage.removeItem(NK); } catch(e){} if (!u) return false; if (/^\/(account|library)(\.html)?([?#]|$)/.test(u)) u = '/'; location.replace(u); return true; }
  var gone = false;
  function toLogin(ended){
    if (gone) return; gone = true;
    /* a link's own tags (utm_...) go along to the log-in page, where source.js reads them; nothing is read or kept on a page with stories */
    var q = new URLSearchParams(location.search), tags = '';
    ['utm_source', 'utm_medium', 'utm_campaign'].forEach(function(k){ var v = q.get(k); if (v !== null){ q.delete(k); if (/^[a-z0-9-]{1,40}$/.test(v)) tags += '&' + k + '=' + v; } });
    if (q.get('utm_content') === 'link_in_bio') tags += '&utm_content=link_in_bio'; q.delete('utm_content');
    setNext(location.pathname + (/[?&]utm_/.test(location.search) ? (String(q) ? '?' + q : '') : location.search) + location.hash);
    var had = false; try { had = ended || !!localStorage.getItem('wotw.hasAccount'); } catch(e){}
    document.documentElement.style.visibility = 'hidden';
    top.location.replace('/account' + ((had ? '&mode=login' + (ended ? '&ended=1' : '') : '') + tags).replace('&', '?'));
  }
  window.WOTW_GATE = {in: signed, setNext: setNext, pending: pending, toLogin: toLogin};
  if (guard && !signed){ toLogin(false); return; }
  // links marked data-next="/page" (Join / Sign in buttons) remember where to come back to
  document.addEventListener('click', function(ev){ var a = ev.target.closest && ev.target.closest('[data-next]'); if (a) setNext(a.getAttribute('data-next')); }, true);
  if (ACCOUNT){
    var A0 = window.WOTW_AUTH;
    if (A0 && !(A0.recovering && A0.recovering()) && !(A0.link && A0.link())) A0.onChange(function(ev, s){ if (s && (ev === 'SIGNED_IN' || ev === 'INITIAL_SESSION')) goNext(); });
    return;
  }
  if (!signed) return;   // a signed-out visitor on the landing page stays there
  /* Live check while signed in: is the session still alive on the server? Runs once the page is up, whenever the
     tab comes back into view (at most once a minute) and every 5 minutes while it is visible. Offline or a server
     hiccup never signs anyone out; only a clear "this session is gone" does. */
  var last = 0, busy = false;
  function dead(){ try { localStorage.removeItem(KEY); localStorage.removeItem('wotw.tier'); } catch(e){} toLogin(true); }
  function live(force){
    var A = window.WOTW_AUTH;
    if (gone || busy || !A || document.visibilityState === 'hidden' || (!force && Date.now() - last < 6e4)) return;
    if (!has()) return toLogin(true);
    busy = true; last = Date.now();
    A.token().then(function(t){
      if (!t){ if (!has()) toLogin(true); return; }   // the refresh was refused and the session cleared
      return fetch(C.SUPABASE_URL + '/auth/v1/user', {headers: {apikey: C.SUPABASE_KEY, Authorization: 'Bearer ' + t}, cache: 'no-store'})
        .then(function(r){ if (r.status === 401 || r.status === 403) dead(); });
    }).catch(function(){}).then(function(){ busy = false; });
  }
  // signed out (or ended) in another tab of this browser
  addEventListener('storage', function(e){ if ((e.key === KEY || e.key === null) && !has()) toLogin(true); });
  document.addEventListener('visibilitychange', function(){ live(false); });
  addEventListener('pageshow', function(e){ if (e.persisted) live(true); });
  setInterval(function(){ live(true); }, 3e5);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', function(){ live(true); }); else setTimeout(function(){ live(true); }, 0);
})();
