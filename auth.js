/* Sign-in for viewers (Supabase email link). Needs config.js and supabase-js loaded first.
   window.WOTW_AUTH.token()   -> the viewer's access token, or '' when signed out
   window.WOTW_AUTH.account() -> {signed_in, email, is_admin, is_member, membership_status, member_until}
   window.WOTW_AUTH.signIn(email), .signOut() */
(function(){
  const C = window.WOTW || {}, lib = window.supabase;
  const sb = lib && C.SUPABASE_URL ? lib.createClient(C.SUPABASE_URL, C.SUPABASE_KEY, {auth: {persistSession: true, autoRefreshToken: true, detectSessionInUrl: true, flowType: 'implicit'}}) : null;
  async function token(){ if (!sb) return ''; try { const {data} = await sb.auth.getSession(); return (data && data.session && data.session.access_token) || ''; } catch(e){ return ''; } }
  async function account(){
    if (!sb) return {signed_in: false};
    const t = await token(); if (!t) return {signed_in: false};
    const {data, error} = await sb.rpc('my_account'); if (error) return {signed_in: true, error: error.message};
    return data || {signed_in: true};
  }
  async function signIn(email){
    if (!sb) throw new Error('Sign-in is not available');
    const back = location.origin + '/account.html';
    const {error} = await sb.auth.signInWithOtp({email, options: {emailRedirectTo: back, shouldCreateUser: true}});
    if (error) throw error;
  }
  async function signOut(){ if (sb) await sb.auth.signOut(); }
  window.WOTW_AUTH = {client: sb, token, account, signIn, signOut, onChange: f => sb && sb.auth.onAuthStateChange(f)};
})();
