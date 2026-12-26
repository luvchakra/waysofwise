/* Sign-in for viewers (email + password, emailed magic link, or Google). Needs config.js first.
   The sign-in library (~220 KB) is loaded only when needed: video pages just read the saved session token,
   and load the library only to refresh an expired token. /account and /admin load it up front.
   window.WOTW_AUTH.token()   -> the viewer's access token, or '' when signed out
   window.WOTW_AUTH.account() -> {signed_in, email, is_admin, is_member, membership_status, member_until}
   window.WOTW_AUTH.signIn(email)              -> emails a magic sign-in link
   window.WOTW_AUTH.signUp(name, email, pw)    -> {needsConfirm}  (needsConfirm: a confirmation email was sent)
   window.WOTW_AUTH.logIn(email, pw), .google(), .resetPassword(email), .setPassword(pw)
   window.WOTW_AUTH.changePassword(now, pw, code) -> a new password for someone signed in, only when `now` is their current one
   window.WOTW_AUTH.settings()                 -> {google, signup, autoconfirm} from the server (which sign-in ways are switched on)
   window.WOTW_AUTH.user()                     -> the signed-in user (with user_metadata), or null
   window.WOTW_AUTH.signOut(), .onChange(fn)
   window.WOTW_AUTH.deleteAccount()            -> deletes the account and all its data on the server (delete_my_account), then wipes this device
   window.WOTW_AUTH.check()                    -> false (and signed out on this device) when the server has ended the session
   window.WOTW_AUTH.arrived()                  -> true when this page was opened by a sign-in link
   window.WOTW_AUTH.link()                     -> {email, accept()} when a sign-in link this browser didn't ask for is waiting for the viewer's yes, or null
   window.WOTW_AUTH.linkError()                -> {code, kind, email} when the page was opened by a link that no longer works, or null
   window.WOTW_AUTH.recovering()               -> true when this page was opened by a "choose a new password" link
   window.WOTW_AUTH.secondStep()               -> {admin, on, ok, codes}: two-step sign-in of an admin (supabase/033_two_step_admin.sql)
   window.WOTW_AUTH.secondCode(code)           -> finishes it with the 6-digit code, or with a recovery code (which switches it off)
   Every sign-in comes back to /account (it must be on the sign-in service's list of redirect addresses). */
(function(){
  const C = window.WOTW || {}, LIB = '/vendor/supabase.js';
  const REF = (C.SUPABASE_URL || '').replace(/^https:\/\//, '').split('.')[0], KEY = `sb-${REF}-auth-token`;
  let sbp = null;
  /* Sign-in links (email confirmation, magic link, new password, Google) come back with the session in the address (#access_token=...).
     Anyone can make such a link for their OWN account and send it to somebody, who would then watch inside a stranger's account.
     So a link signs in by itself only when this browser asked for it (wotw.asked, kept when the email was requested) or already
     holds that account. Any other link waits for the viewer's yes on /account, which shows whose account it is. */
  const HASH = new URLSearchParams(location.hash.slice(1)), QUERY = new URLSearchParams(location.search), NOW = Date.now(), ASK = 'wotw.asked';
  const ARRIVED = HASH.has('access_token'), HERE = /\/account(\.html)?$/.test(location.pathname);
  const ERR = HASH.get('error_code') || HASH.get('error') || (HERE && (QUERY.get('error_code') || QUERY.get('error'))) || '';
  // the link in a "forgot password" email also signs the viewer in, but they still have to choose the new password
  const RECOVERING = ARRIVED && HASH.get('type') === 'recovery';
  // links always belong on the account page, the only one that can ask
  if ((ARRIVED || (ERR && HASH.has('error_description'))) && !HERE) location.replace('/account' + location.hash);
  function claims(t){ try { return JSON.parse(decodeURIComponent(escape(atob(t.split('.')[1].replace(/-/g, '+').replace(/_/g, '/'))))); } catch(e){ return {}; } }
  function asked(){ try { const a = JSON.parse(localStorage.getItem(ASK) || 'null'); return a && NOW - a.t < (a.k === 'google' ? 9e5 : 432e4) ? a : null; } catch(e){ return null; } }   // email links live an hour
  function ask(kind, email){ try { localStorage.setItem(ASK, JSON.stringify({k: kind, e: String(email || '').trim().toLowerCase(), t: Date.now()})); } catch(e){} }
  let LINK = null, WAITING = false, DEADLINK = null;
  if (ARRIVED){
    const c = claims(HASH.get('access_token')), a = asked(), s = saved(), email = String(c.email || '').toLowerCase();
    if (!HASH.get('refresh_token') || !c.exp || c.exp * 1000 < NOW) DEADLINK = {code: 'otp_expired', kind: '', email: ''};
    else {
      LINK = {email, tokens: {access_token: HASH.get('access_token'), refresh_token: HASH.get('refresh_token')}};
      WAITING = !((a && (a.k === 'google' || (a.e && a.e === email))) || (s && s.user && s.user.id && s.user.id === c.sub));
    }
  } else if (ERR){ const a = asked() || {}; DEADLINK = {code: ERR, kind: a.k || '', email: a.e || ''}; }
  if (HERE && (ARRIVED || ERR)) try { history.replaceState(null, '', location.pathname); } catch(e){}   // no session or old error left in the address bar
  /* stores the link's session; the server checks it, so a made-up one is refused */
  async function adopt(sb){
    const l = LINK, google = (asked() || {}).k === 'google', j = from().join_source; LINK = null; WAITING = false; if (!l) return;
    let bad = true; try { const {error} = await sb.auth.setSession(l.tokens); bad = !!error; } catch(e){}
    if (bad) DEADLINK = {code: 'otp_expired', kind: RECOVERING ? 'reset' : '', email: l.email}; else try { localStorage.removeItem(ASK); } catch(e){}
    if (!bad && google && j){ sent(); rpc('save_member_source', j, l.tokens.access_token); }   // nobody waits for it; the server keeps only a new account's first one
  }
  async function accept(){ const s = saved(); if (s && s.user && LINK && (s.user.email || '').toLowerCase() !== LINK.email) await forget(); await adopt(await need()); }
  /* Where a new member came from (source.js keeps it in this tab): goes with the sign-up, once, and is then forgotten here */
  const FROM = 'wotw.from';
  function from(){ try { const j = JSON.parse(sessionStorage.getItem(FROM) || 'null'); return j ? {join_source: j} : {}; } catch(e){ return {}; } }
  function sent(){ try { sessionStorage.removeItem(FROM); } catch(e){} }
  const rpc = (f, body, t) => fetch(`${C.SUPABASE_URL}/rest/v1/rpc/${f}`, {method: 'POST', keepalive: true, headers: {apikey: C.SUPABASE_KEY, Authorization: 'Bearer ' + t, 'Content-Type': 'application/json'}, body: JSON.stringify(body)}).catch(() => {});
  function client(){
    if (!C.SUPABASE_URL) return Promise.resolve(null);
    if (!sbp) sbp = new Promise((ok, no) => {
      if (window.supabase) return ok();
      const s = document.createElement('script'); s.src = LIB; s.async = true; s.onload = () => ok(); s.onerror = no; document.head.append(s);
    }).then(() => window.supabase.createClient(C.SUPABASE_URL, C.SUPABASE_KEY, {auth: {persistSession: true, autoRefreshToken: true, detectSessionInUrl: false, flowType: 'implicit'}}))
      .then(async sb => { if (LINK && !WAITING) await adopt(sb); return sb; })
      .catch(() => null);
    return sbp;
  }
  function saved(){ try { return JSON.parse(localStorage.getItem(KEY) || 'null'); } catch(e){ return null; } }
  async function token(){
    if (LINK && !WAITING) await client();   // a link this browser asked for: signed in once it is stored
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
    if (!saved()) return {signed_in: false};   // signed out while the answer was on its way: keep nothing from it
    if (data && C.setTier) C.setTier(data);   // keeps the membership badge on the picture up to date
    return data || {signed_in: true};
  }
  async function signIn(email){
    const sb = await client(); if (!sb) throw new Error('Sign-in is not available');
    ask('magic', email);
    const {error} = await sb.auth.signInWithOtp({email, options: {emailRedirectTo: location.origin + '/account', shouldCreateUser: true, data: from(), captchaToken: await robot()}});
    if (error) throw error;
    sent();
  }
  /* Robot check (Cloudflare Turnstile): on once an admin saves its site key (supabase/034_robot_check.sql). Nothing of it is loaded
     before the viewer sends the form, and almost everybody passes without seeing it. When it can't load, the form is sent without it
     and the server decides. */
  async function robot(){
    let key = ''; try { const r = await fetch(`${C.SUPABASE_URL}/rest/v1/rpc/robot_key`, {method: 'POST', headers: {apikey: C.SUPABASE_KEY, 'Content-Type': 'application/json'}, body: '{}'}); if (r.ok) key = await r.json(); } catch(e){}
    if (!key || typeof key !== 'string') return undefined;
    try {
      if (!window.turnstile) await new Promise((ok, no) => { const s = document.createElement('script'); s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit'; s.onload = ok; s.onerror = no; setTimeout(no, 10000); document.head.append(s); });
      const box = document.createElement('div'), at = [...document.querySelectorAll('.robot')].find(e => e.offsetParent) || document.body;   // the form in view
       at.append(box); let id, late;
      try {
        return await new Promise((ok, no) => {
          late = setTimeout(no, 15000);
          id = window.turnstile.render(box, {sitekey: key, appearance: 'interaction-only', callback: ok, 'error-callback': () => { no(); return true; },
            'before-interactive-callback': () => { clearTimeout(late); late = setTimeout(no, 120000); box.scrollIntoView({block: 'center'}); }});   // a tap is wanted: give them time
        });
      } finally { clearTimeout(late); try { window.turnstile.remove(id); } catch(e){} box.remove(); }
    } catch(e){ return undefined; }
  }
  const BACK = () => location.origin + '/account';
  async function need(){ const sb = await client(); if (!sb) throw new Error('Sign-in is not available right now. Check your internet and try again.'); return sb; }
  async function signUp(name, email, password){
    const sb = await need();
    ask('signup', email);
    const {data, error} = await sb.auth.signUp({email, password, options: {emailRedirectTo: BACK(), data: {display_name: name || '', ...from()}, captchaToken: await robot()}});
    if (error) throw error;
    sent();
    // The server answers a sign-up for an email that already has an account with a user that has no identities
    if (data && data.user && Array.isArray(data.user.identities) && !data.user.identities.length) throw Object.assign(new Error('already registered'), {code: 'user_already_exists'});
    return {needsConfirm: !(data && data.session)};
  }
  async function logIn(email, password){ const sb = await need(); const {error} = await sb.auth.signInWithPassword({email, password, options: {captchaToken: await robot()}}); if (error) throw error; }
  async function google(){ const sb = await need(); ask('google'); const {error} = await sb.auth.signInWithOAuth({provider: 'google', options: {redirectTo: BACK(), queryParams: {prompt: 'select_account'}}}); if (error) throw error; }
  async function resetPassword(email){ const sb = await need(); ask('reset', email); const {error} = await sb.auth.resetPasswordForEmail(email, {redirectTo: BACK(), captchaToken: await robot()}); if (error) throw error; }
  /* A session can end on the server while this device still holds a token that looks fine (signing out "everywhere"
     on another device, a password change, an admin removing it). Reads keep working until the token expires, but
     account changes answer 403 session_not_found. Then forget the session here and ask the viewer to log in again. */
  const DEAD = e => !!e && (['session_not_found', 'refresh_token_not_found', 'bad_jwt', 'user_not_found'].includes(e.code) || /session.*(not found|missing)|invalid jwt/i.test(e.message || ''));
  /* episodes kept for offline (offline.js) belong to the viewer who saved them: signing out deletes them from this device */
  async function dropOffline(){ try { if (window.WOTW_OFFLINE) await window.WOTW_OFFLINE.wipe(); else if (window.indexedDB) indexedDB.deleteDatabase('wotw-offline'); } catch(e){} }
  /* Everything this device remembers about the viewer. Signing out (or the server ending the session) removes all of it,
     so nothing of theirs (picture, badge, name, email, watch history, offline copies) stays on a shared phone.
     Device settings that say nothing about the person (language, quality, captions, autoplay) stay. */
  const MINE = [ASK, 'wotw.tier', 'wotw.lastEmail', 'wotw.pendingName', 'wotw.prog', 'wotw.dirty', 'wotw.claims', 'wotw.offmax', 'wotw.admin.series', 'wotw.owner', 'wotw.next'];
  function wipeLocal(){
    try { MINE.concat([KEY, KEY + '-code-verifier', KEY + '-user']).forEach(k => localStorage.removeItem(k)); } catch(e){}
    try { Object.keys(localStorage).filter(k => /^sb-.*-auth-token/.test(k)).forEach(k => localStorage.removeItem(k)); } catch(e){}
    try { sessionStorage.clear(); } catch(e){}
    try { C.paintIcon && C.paintIcon(); } catch(e){}
  }
  /* Signing out never waits long for the internet: on a connection that hangs, each step gets 3 s, and then this device forgets anyway */
  const within = (f, ms = 3000) => Promise.race([Promise.resolve().then(f).catch(() => {}), new Promise(ok => setTimeout(ok, ms))]);
  const endSession = () => within(async () => { const sb = await client(); if (sb) await sb.auth.signOut({scope: 'local'}); });
  async function forget(){ await within(dropOffline); await endSession(); wipeLocal(); }
  async function fail(error){ if (DEAD(error)){ await forget(); throw Object.assign(new Error('Your sign-in ended. Please log in again.'), {code: 'signed_out'}); } throw error; }
  /* true when the server still knows this device's session; false (and signed out here) when it has ended */
  async function check(){ const sb = await client(); if (!sb) return true; try { const {error} = await sb.auth.getUser(); if (DEAD(error)){ await forget(); return false; } } catch(e){} return true; }
  async function setPassword(password){ const sb = await need(); const {error} = await sb.auth.updateUser({password}); if (error) await fail(error); }
  /* Change password while signed in. The current password is checked by logging in with it on the side (that sign-in is never kept on
     this device), so an unlocked phone is not enough to take over the account. The server then ends the sign-in on every other
     device, the one made for the check included. code: only for an admin with two-step sign-in. */
  async function changePassword(now, password, code){
    const sb = await need(), me = await user(); if (!me || !me.email) await fail({code: 'session_not_found'});
    const post = (path, body, t) => fetch(`${C.SUPABASE_URL}/auth/v1/${path}`, {method: 'POST', headers: {apikey: C.SUPABASE_KEY, 'Content-Type': 'application/json', ...(t ? {Authorization: 'Bearer ' + t} : {})}, body: JSON.stringify(body)});
    const r = await post('token?grant_type=password', {email: me.email, password: now, gotrue_meta_security: {captcha_token: await robot()}}), j = await r.json().catch(() => ({}));
    if (!r.ok || !j.user || j.user.id !== me.id){ const c = j.error_code || j.code || ''; throw Object.assign(new Error(j.msg || j.message || 'server error'), {code: c === 'invalid_credentials' ? 'wrong_password' : c}); }
    try {
      if (code) await secondCode(code);
      const {error} = await sb.auth.updateUser({password, current_password: now}); if (error) await fail(error);
    } catch(e){ within(() => post('logout?scope=local', {}, j.access_token)); throw e; }
  }
  async function secondStep(){ const sb = await need(); const {data, error} = await sb.rpc('my_second_step'); if (error) throw error; return data || {}; }
  async function secondCode(code){
    const sb = await need(), c = String(code || '').replace(/[^0-9a-z]/gi, ''), wrong = () => Object.assign(new Error('That code is not right. Check it and try again.'), {code: 'wrong_code'});
    if (!/^\d{6}$/.test(c)){ const {data, error} = await sb.rpc('use_recovery_code', {code: c}); if (error) await fail(error); if (!data) throw wrong(); return 'recovery'; }
    const {data, error} = await sb.auth.mfa.listFactors(); if (error) await fail(error);
    for (const f of data.totp){ const r = await sb.auth.mfa.challengeAndVerify({factorId: f.id, code: c}); if (!r.error) return 'code'; if (!/invalid|verification_failed/i.test((r.error.code || '') + r.error.message)) await fail(r.error); }
    throw wrong();
  }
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
    await within(() => window.WOTW_PROG && window.WOTW_PROG.flush());   // send up the last positions while the token still works
    await forget();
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
  window.WOTW_AUTH = {client, token, account, signIn, signUp, logIn, google, resetPassword, setPassword, changePassword, secondStep, secondCode, user, settings, setAvatar, signOut, deleteAccount, onChange, check, arrived: () => ARRIVED, link: () => WAITING && LINK ? {email: LINK.email, accept} : null, linkError: () => DEADLINK, recovering: () => RECOVERING};
})();
