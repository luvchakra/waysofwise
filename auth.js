/* Sign-in for viewers (Supabase email link). Needs config.js first.
   The Supabase library (~220 KB) is loaded only when needed: video pages just read the saved session token,
   and load the library only to refresh an expired token. account.html and admin.html load it up front.
   window.WOTW_AUTH.token()   -> the viewer's access token, or '' when signed out
   window.WOTW_AUTH.account() -> {signed_in, email, is_admin, is_member, membership_status, member_until}
   window.WOTW_AUTH.signIn(email), .signOut(), .onChange(fn) */
(function(){
  const C = window.WOTW || {}, LIB = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.120.0/dist/umd/supabase.js';
  const REF = (C.SUPABASE_URL || '').replace(/^https:\/\//, '').split('.')[0], KEY = `sb-${REF}-auth-token`;
  let sbp = null;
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
    return data || {signed_in: true};
  }
  async function signIn(email){
    const sb = await client(); if (!sb) throw new Error('Sign-in is not available');
    const {error} = await sb.auth.signInWithOtp({email, options: {emailRedirectTo: location.origin + '/account.html', shouldCreateUser: true}});
    if (error) throw error;
  }
  async function signOut(){ const sb = await client(); if (sb) await sb.auth.signOut(); }
  async function onChange(f){ const sb = await client(); if (sb) sb.auth.onAuthStateChange(f); }
  // pages that already loaded the library (account, admin) start the client now so an emailed sign-in link is picked up
  if (window.supabase) client();
  window.WOTW_AUTH = {client, token, account, signIn, signOut, onChange};
})();
