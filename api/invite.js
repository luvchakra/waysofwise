/* POST /api/invite   (admins only: Authorization: Bearer <Supabase token>)
   body {"email": "a@b.com", "tier": "pilot", "days": 30 | null, "note": "school pilot", "send": true}
   Saves the invite in Supabase (admin_invite), then, when send is true, emails it:
   * normally: the mailbox saved on the admin page (Admin portal -> Email settings), sent by the Supabase Edge
     Function supabase/functions/send-email (it alone reads the password, from Supabase Vault).
   * optional fallback: SMTP_HOST, SMTP_USER, SMTP_PASSWORD in Vercel env (lib/mail.js) take over when set.
   * otherwise: a Supabase sign-in link to that address (Supabase's own mailer, which is rate limited and,
     without custom SMTP, only delivers to the project's team members). The admin page always also offers
     WhatsApp, the admin's own email app and a copyable link, so an invite never depends on this.
   Answers {invite, link, email: {sent, via, error}}. */
const {rpc, bearer, SB_URL, SB_KEY} = require('../lib/shared.js');
const {guard} = require('../lib/alert.js');
const mail = require('../lib/mail.js');
const {brand} = require('../lib/brand.js'), {emailColors} = require('../brand.js');

const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

/* how long the free Pilot access lasts, said in the invite: "free for 30 days, until 12 January 2027" */
function accessText(days){
  if (!days) return 'free, with no end date';
  const until = new Date(Date.now() + days * 864e5).toLocaleDateString('en-IN', {day: 'numeric', month: 'long', year: 'numeric', timeZone: 'Asia/Kolkata'});
  return `free for ${days} days, until ${until}`;
}

function emailHtml(link, email, access, b){
  const name = esc(b.name);
  return emailColors(`<!DOCTYPE html><html><body style="margin:0;background:#fff7ec;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto;padding:28px 20px">
 <div style="background:#2a1b2e;border-radius:24px;padding:28px 24px;color:#f6eadb">
  <p style="margin:0;font-size:15px;line-height:1.3;font-weight:bold;color:#f6eadb">${name}</p>
  <h1 style="margin:12px 0 6px;font-size:28px;line-height:1.15;color:#ffd166">You're invited to be a Pilot</h1>
  <p style="margin:0 0 14px;font-size:16px;line-height:1.5">${name} is a home for short animated stories with big little lessons. As a Pilot, every video and every audio story in every series is open for you to try.</p>
  <p style="margin:0 0 14px;font-size:16px;line-height:1.5">Your Pilot access is <b>${esc(access)}</b>.</p>
  <p style="margin:0 0 20px;font-size:16px;line-height:1.5">Sign in with <b>${esc(email)}</b> to start.</p>
  <a href="${esc(link)}" style="display:inline-block;background:#ffd166;color:#3a2400;text-decoration:none;font-weight:bold;font-size:18px;padding:14px 26px;border-radius:999px">Start watching</a>
 </div>
 <p style="margin:16px 4px 0;font-size:13px;color:#7a6a78">You got this because the team at ${name} invited this address. Not expecting it? You can ignore this email.</p>
 <!--wotw-footer-->
 <p style="margin:22px 4px 0;font-size:13px;line-height:1.5;color:#7a6a78">${name}. ${esc(b.tagline)}<br><a href="https://waysofwise.com" style="color:#c2410c;text-decoration:none">waysofwise.com</a></p>
</div></body></html>`, b);
}

async function viaSmtp(to, link, access){
  const b = await brand();
  await mail.send({to, name: b.name, subject: `Your invitation to ${b.name}`, html: emailHtml(link, to, access, b),
    text: `You're invited to be a Pilot of ${b.name}. Every video and audio story is open for you, ${access}. Sign in with ${to} here: ${link}`});
}

async function viaEdge(token, to, link, access){
  const c = new AbortController(), t = setTimeout(() => c.abort(), 25000);
  try {
    const r = await fetch(`${SB_URL}/functions/v1/send-email`, {method: 'POST', signal: c.signal,
      headers: {Authorization: `Bearer ${token}`, apikey: SB_KEY, 'Content-Type': 'application/json'},
      body: JSON.stringify({kind: 'invite', to, link, access})});
    const j = await r.json().catch(() => ({}));
    return r.status === 404 ? {sent: false, code: 'not_configured'} : j;
  } catch(e){ return {sent: false, error: 'the email service did not answer'}; }
  finally { clearTimeout(t); }
}

async function viaSupabase(to, origin){
  const r = await fetch(`${SB_URL}/auth/v1/otp?redirect_to=${encodeURIComponent(origin + '/account')}`, {
    method: 'POST', headers: {apikey: SB_KEY, 'Content-Type': 'application/json'},
    body: JSON.stringify({email: to, create_user: true})
  });
  if (!r.ok){
    const t = (await r.text()).slice(0, 200);
    throw new Error(r.status === 429 || /rate/i.test(t) ? 'Supabase email limit reached, send it by WhatsApp or your email app' : `Supabase email ${r.status}`);
  }
}

module.exports = guard('invite', async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).json({error: 'method'});
  const token = bearer(req); if (!token) return res.status(401).json({error: 'sign in first'});
  let b = req.body; if (typeof b === 'string') try { b = JSON.parse(b); } catch(e){ b = null; }
  if (!b || typeof b.email !== 'string') return res.status(400).json({error: 'email missing'});
  const email = b.email.trim().toLowerCase(), tier = /^[a-z][a-z0-9_]{1,30}$/.test(b.tier || '') ? b.tier : 'pilot';
  const days = Number.isInteger(b.days) && b.days > 0 ? b.days : null, note = typeof b.note === 'string' ? b.note.slice(0, 80) : null;
  let invite;
  try { invite = await rpc('admin_invite', {email, tier, days, note}, token); }
  catch(e){
    const m = /admins only|42501/.test(e.message) ? 'admins only' : (e.message.match(/"message":"([^"]+)"/) || [])[1] || 'could not save the invite';
    return res.status(/admins only/.test(m) ? 403 : e.status === 401 ? 401 : 400).json({error: m});
  }
  const host = String(req.headers['x-forwarded-host'] || req.headers.host || 'waysofwise.com').replace(/[^a-z0-9.:-]/gi, '');
  const origin = `${req.headers['x-forwarded-proto'] === 'http' ? 'http' : 'https'}://${host}`;
  const link = `${origin}/invite?utm_source=email&utm_medium=invite&utm_campaign=${tier.replace(/_/g, '-')}`;   // tags: docs/rules/site.md, "Where new members come from"
  const out = {invite, link, email: {sent: false, via: null}};
  if (b.send){
    try {
      if (mail.ready()){ await viaSmtp(email, link, accessText(days)); out.email = {sent: true, via: 'smtp'}; }
      else {
        // the mailbox saved on the admin page (Email settings), sent by the send-email Edge Function
        const r = await viaEdge(token, email, link, accessText(days));
        if (r.sent) out.email = {sent: true, via: 'admin-smtp'};
        else if (r.code === 'not_configured'){ await viaSupabase(email, origin); out.email = {sent: true, via: 'supabase'}; }
        else out.email = {sent: false, via: 'admin-smtp', error: r.error || 'email not sent'};
      }
    } catch(e){ out.email = {sent: false, via: mail.ready() ? 'smtp' : 'supabase', error: e.message}; }
  }
  return res.status(200).json(out);
});
