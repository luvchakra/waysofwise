/* Who may watch. Signed-out visitors get only the landing page (index.html) and can't play anything; api/video.js
   refuses them too. A shared /e/<id> link still shows its preview, then lands here: the episode is remembered,
   and signing in goes straight back to it.
   Needs config.js first. Tiny and synchronous, so a gated page never flashes before it moves on.
   <script src="gate.js" data-guard></script>   on a members-only page: signed out -> back to the landing page,
                                                remembering the page so sign-in can bring them straight back
   window.WOTW_GATE.in            true when this browser holds a sign-in
   window.WOTW_GATE.setNext(url)  where to go after the next sign-in (kept for an hour)
   window.WOTW_GATE.pending()     the remembered page, or ''
   On account.html (load it after auth.js) a fresh sign-in goes on to the remembered page. */
(function(){
  var C = window.WOTW || {}, ref = (C.SUPABASE_URL || '').replace(/^https:\/\//, '').split('.')[0], NK = 'wotw.next', HOUR = 36e5;
  var signed = false; try { signed = C.session ? !!C.session() : !!localStorage.getItem('sb-' + ref + '-auth-token'); } catch(e){}
  function setNext(u){ try { if (/^\/(?!\/)/.test(u)) localStorage.setItem(NK, JSON.stringify({u: u, t: Date.now()})); } catch(e){} }
  function pending(){ try { var x = JSON.parse(localStorage.getItem(NK) || 'null'); return x && x.u && Date.now() - x.t < HOUR ? x.u : ''; } catch(e){ return ''; } }
  function goNext(){ var u = pending(); if (!u) return false; try { localStorage.removeItem(NK); } catch(e){} location.replace(u); return true; }
  window.WOTW_GATE = {in: signed, setNext: setNext, pending: pending};
  var me = document.currentScript;
  if (me && me.hasAttribute('data-guard') && !signed){
    setNext(location.pathname + location.search + location.hash);
    document.documentElement.style.visibility = 'hidden';
    location.replace('/');
    return;
  }
  // links marked data-next="/page" (Join / Sign in buttons) remember where to come back to
  document.addEventListener('click', function(ev){ var a = ev.target.closest && ev.target.closest('[data-next]'); if (a) setNext(a.getAttribute('data-next')); }, true);
  if (/\/account(\.html)?$/.test(location.pathname) && window.WOTW_AUTH){
    window.WOTW_AUTH.onChange(function(ev, s){ if (s && (ev === 'SIGNED_IN' || ev === 'INITIAL_SESSION')) goNext(); });
  }
})();
