/* Sign-in for viewers (email + password, emailed magic link, or Google). Needs config.js first.
   The sign-in library (~220 KB) is loaded only when needed: video pages just read the saved session token,
   and load the library only to refresh an expired token. /account and /admin load it up front.
   window.WOTW_AUTH.token()   -> the viewer's access token, or '' when signed out
   window.WOTW_AUTH.account() -> {signed_in, email, is_admin, is_member, membership_status, member_until}
   window.WOTW_AUTH.signIn(email)              -> emails a magic sign-in link
   window.WOTW_AUTH.signUp(name, email, pw)    -> {needsConfirm}  (needsConfirm: a confirmation email was sent)
   window.WOTW_AUTH.logIn(email, pw), .google(), .resetPassword(email), .setPassword(pw)
   window.WOTW_AUTH.settings()                 -> {google, signup, autoconfirm} from the server (which sign-in ways are switched on)
   window.WOTW_AUTH.user()                     -> the signed-in user (with user_metadata), or null
   window.WOTW_AUTH.signOut(), .onChange(fn)
   window.WOTW_AUTH.deleteAccount()            -> deletes the account and all its data on the server (delete_my_account), then wipes this device
   window.WOTW_AUTH.check()                    -> false (and signed out on this device) when the server has ended the session
   window.WOTW_AUTH.arrived()                  -> true when this page was opened by a sign-in link
   window.WOTW_AUTH.recovering()               -> true when this page was opened by a "choose a new password" link
   Every sign-in comes back to /account (it must be on the sign-in service's list of redirect addresses). */
(function(){
  const C = window.WOTW || {}, LIB = '/vendor/supabase.js';
  const REF = (C.SUPABASE_URL || '').replace(/^https:\/\//, '').split('.')[0], KEY = `sb-${REF}-auth-token`;
  let sbp = null;
  // true when this page was opened by a sign-in link (email confirmation, magic link, Google): read before the library clears the address bar
  const ARRIVED = /(^#|&)access_token=/.test(location.hash);
  // the link in a "forgot password" email also signs the viewer in, but they still have to choose the new password
  const RECOVERING = ARRIVED && /(^#|&)type=recovery(&|$)/.test(location.hash);
  function client(){
    if (!C.SUPABASE_URL) return Promise.resolve(null);
    if (!sbp) sbp = new Promise((ok, no) => {
      if (window.supabase) return ok();
      const s = document.createElement('script'); s.src = LIB; s.async = true; s.onload = () => ok(); s.onerror = no; document.head.append(s);
    }).then(() => window.supabase.createClient(C.SUPABASE_URL, C.SUPABASE_KEY, {auth: {persistSession: true, autoRefreshToken: true, detectSessionInUrl: true, flowType: 'implicit'}}))
      .catch(() => null);
    return sbp;
  }
  function saved(){ try { return JSON.parse(localStorage.getItem(KEY) || 'null'); } catch(e){ return null; } }
  async function token(){
    const s = saved();
    if (s && s.access_token && s.expires_at * 1000 > Date.now() + 60000) return s.access_token;
    if (!s || !s.refresh_token) return '';
    const sb = await client(); if (!sb) return '';
    try { const {data} = await sb.auth.getSession(); return (data && data.session && data.session.access_token) || ''; } catch(e){ return ''; }
  }
  async function account(){
    const t = await token(); if (!t) return {signed_in: false};
    const sb = await client(); if (!sb) return {signed_in: true};
    const {data, error} = await sb.rpc('my_account'); if (error) return {signed_in: true, error: error.message};
    if (data && C.setTier) C.setTier(data);   // keeps the membership badge on the picture up to date
    return data || {signed_in: true};
  }
  async function signIn(email){
    const sb = await client(); if (!sb) throw new Error('Sign-in is not available');
    const {error} = await sb.auth.signInWithOtp({email, options: {emailRedirectTo: location.origin + '/account', shouldCreateUser: true}});
    if (error) throw error;
  }
  const BACK = () => location.origin + '/account';
  async function need(){ const sb = await client(); if (!sb) throw new Error('Sign-in is not available right now. Check your internet and try again.'); return sb; }
  async function signUp(name, email, password){
    const sb = await need();
    const {data, error} = await sb.auth.signUp({email, password, options: {emailRedirectTo: BACK(), data: {display_name: name || ''}}});
    if (error) throw error;
    // The server answers a sign-up for an email that already has an account with a user that has no identities
    if (data && data.user && Array.isArray(data.user.identities) && !data.user.identities.length) throw Object.assign(new Error('already registered'), {code: 'user_already_exists'});
    return {needsConfirm: !(data && data.session)};
  }
  async function logIn(email, password){ const sb = await need(); const {error} = await sb.auth.signInWithPassword({email, password}); if (error) throw error; }
  async function google(){ const sb = await need(); const {error} = await sb.auth.signInWithOAuth({provider: 'google', options: {redirectTo: BACK(), queryParams: {prompt: 'select_account'}}}); if (error) throw error; }
  async function resetPassword(email){ const sb = await need(); const {error} = await sb.auth.resetPasswordForEmail(email, {redirectTo: BACK()}); if (error) throw error; }
  /* A session can end on the server while this device still holds a token that looks fine (signing out "everywhere"
     on another device, a password change, an admin removing it). Reads keep working until the token expires, but
     account changes answer 403 session_not_found. Then forget the session here and ask the viewer to log in again. */
  const DEAD = e => !!e && (['session_not_found', 'refresh_token_not_found', 'bad_jwt', 'user_not_found'].includes(e.code) || /session.*(not found|missing)|invalid jwt/i.test(e.message || ''));
  /* episodes kept for offline (offline.js) belong to the viewer who saved them: signing out deletes them from this device */
  async function dropOffline(){ try { if (window.WOTW_OFFLINE) await window.WOTW_OFFLINE.wipe(); else if (window.indexedDB) indexedDB.deleteDatabase('wotw-offline'); } catch(e){} }
  /* Everything this device remembers about the viewer. Signing out (or the server ending the session) removes all of it,
     so nothing of theirs (picture, badge, name, email, watch history, offline copies) stays on a shared phone.
     Device settings that say nothing about the person (language, quality, captions, autoplay) stay. */
  const MINE = ['wotw.tier', 'wotw.lastEmail', 'wotw.pendingName', 'wotw.prog', 'wotw.dirty', 'wotw.claims', 'wotw.offmax', 'wotw.admin.series', 'wotw.owner', 'wotw.next'];
  function wipeLocal(){
    try { MINE.concat([KEY, KEY + '-code-verifier', KEY + '-user']).forEach(k => localStorage.removeItem(k)); } catch(e){}
    try { Object.keys(localStorage).filter(k => /^sb-.*-auth-token/.test(k)).forEach(k => localStorage.removeItem(k)); } catch(e){}
    try { sessionStorage.clear(); } catch(e){}
    try { C.paintIcon && C.paintIcon(); } catch(e){}
  }
  async function forget(){ await dropOffline(); const sb = await client(); if (sb) try { await sb.auth.signOut({scope: 'local'}); } catch(e){} wipeLocal(); }
  async function fail(error){ if (DEAD(error)){ await forget(); throw Object.assign(new Error('Your sign-in ended. Please log in again.'), {code: 'signed_out'}); } throw error; }
  /* true when the server still knows this device's session; false (and signed out here) when it has ended */
  async function check(){ const sb = await client(); if (!sb) return true; try { const {error} = await sb.auth.getUser(); if (DEAD(error)){ await forget(); return false; } } catch(e){} return true; }
  async function setPassword(password){ const sb = await need(); const {error} = await sb.auth.updateUser({password}); if (error) await fail(error); }
  /* Profile picture: one of the preset animals in img/avatars/ (kept in the account's user metadata, so it follows the viewer to every device) */
  async function setAvatar(id){ if (!/^[a-z]{2,16}$/.test(id)) throw new Error('bad avatar'); const sb = await need(); const {error} = await sb.auth.updateUser({data: {avatar: id}}); if (error) await fail(error); }
  async function user(){ const sb = await client(); if (!sb) return null; try { const {data} = await sb.auth.getSession(); return (data && data.session && data.session.user) || null; } catch(e){ return null; } }
  /* Which sign-in ways are on. Public endpoint; kept for the visit so the Google button never shows when Google is off. */
  let SET = null;
  function settings(){
    if (!SET) SET = fetch(`${C.SUPABASE_URL}/auth/v1/settings`, {headers: {apikey: C.SUPABASE_KEY}}).then(r => r.ok ? r.json() : {})
      .then(j => ({google: !!(j.external && j.external.google), signup: !j.disable_signup, autoconfirm: !!j.mailer_autoconfirm, email: !(j.external && j.external.email === false)}))
      .catch(() => ({google: false, signup: true, autoconfirm: false, email: true}));
    return SET;
  }
  // signs out this device only, so signing out on one phone never ends the session on another
  async function signOut(){
    try { if (window.WOTW_PROG) await window.WOTW_PROG.flush(); } catch(e){}   // send up the last positions while the token still works
    await dropOffline();
    const sb = await client(); if (sb) try { await sb.auth.signOut({scope: 'local'}); } catch(e){}
    wipeLocal();
  }
  /* Deletes the signed-in account for good (removes the auth user, and every table of
     theirs goes with it). Then this device forgets everything, exactly as on sign out, plus the "has an account" hints. */
  async function deleteAccount(){
    const sb = await need();
    const {error} = await sb.rpc('delete_my_account', {confirm: 'DELETE'});
    if (error) await fail(error);
    await forget();
    try { ['wotw.hasAccount', 'wotw.lastEmail'].forEach(k => localStorage.removeItem(k)); } catch(e){}
  }
  async function onChange(f){ const sb = await client(); if (sb) sb.auth.onAuthStateChange(f); }
  // pages that already loaded the library (account, admin) start the client now so an emailed sign-in link is picked up
  if (window.supabase) client();
  window.WOTW_AUTH = {client, token, account, signIn, signUp, logIn, google, resetPassword, setPassword, user, settings, setAvatar, signOut, deleteAccount, onChange, check, arrived: () => ARRIVED, recovering: () => RECOVERING};
})();
