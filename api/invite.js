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
const mail = require('../lib/mail.js');

const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

function emailHtml(link, email){
  return `<!DOCTYPE html><html><body style="margin:0;background:#fff7ec;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto;padding:28px 20px">
 <div style="background:#2a1b2e;border-radius:24px;padding:28px 24px;color:#f6eadb">
  <img src="https://waysofwise.com/img/logo/mark-192.png" width="72" height="72" alt="The Ways of the Wise" style="display:block;width:72px;height:72px;border:0">
  <h1 style="margin:12px 0 6px;font-size:28px;line-height:1.15;color:#ffd166">You're invited to be a Pilot!</h1>
  <p style="margin:0 0 14px;font-size:16px;line-height:1.5">The Ways of the Wise is a home for short animated stories with big little lessons. As a Pilot, every video and every audio story in every series is open for you to try.</p>
  <p style="margin:0 0 20px;font-size:16px;line-height:1.5">Sign in with <b>${esc(email)}</b> and everything unlocks by itself.</p>
  <a href="${esc(link)}" style="display:inline-block;background:#ffd166;color:#3a2400;text-decoration:none;font-weight:bold;font-size:18px;padding:14px 26px;border-radius:999px">Start watching</a>
 </div>
 <p style="margin:16px 4px 0;font-size:13px;color:#7a6a78">You got this because the team at The Ways of the Wise invited this address. Not expecting it? You can ignore this email.</p>
 <!--wotw-footer-->
 <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:22px 0 0;background:#ffffff;border-radius:20px;border:1px solid #f1dfc8">
  <tr><td style="padding:22px 22px 6px;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
   <table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>
    <td style="vertical-align:middle;padding:0 12px 0 0"><a href="https://waysofwise.com"><img src="https://waysofwise.com/img/logo/mark-192.png" width="44" height="44" alt="" style="display:block;width:44px;height:44px;border:0;border-radius:12px"></a></td>
    <td style="vertical-align:middle;font-family:Arial,Helvetica,sans-serif"><a href="https://waysofwise.com" style="font-size:17px;font-weight:bold;color:#2b1a2e;text-decoration:none">The Ways of the Wise</a><br><span style="font-size:13px;color:#7a6a78">Old wisdom, told as short animated stories</span></td>
   </tr></table>
   <p style="margin:16px 0 8px;font-size:14px;line-height:1.5;color:#4a3a48">We exist to pass the world's oldest wisdom to young minds, one short story at a time.</p>
  </td></tr>
  <tr><td style="padding:4px 22px 0;font-family:Arial,Helvetica,sans-serif">
   <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
    <tr><td style="padding:6px 0;border-top:1px solid #f4e7d6"><a href="https://waysofwise.com/whisker" style="font-size:14px;color:#2b1a2e;text-decoration:none"><b style="color:#e8833a">&#128049; Whisker</b> &nbsp;the Taoist alley cat</a></td></tr>
    <tr><td style="padding:6px 0;border-top:1px solid #f4e7d6"><a href="https://waysofwise.com/vedas" style="font-size:14px;color:#2b1a2e;text-decoration:none"><b style="color:#c2410c">&#128293; Vedas</b> &nbsp;Baba and Baby in the Rig Veda</a></td></tr>
    <tr><td style="padding:6px 0;border-top:1px solid #f4e7d6;border-bottom:1px solid #f4e7d6"><a href="https://waysofwise.com/science" style="font-size:14px;color:#2b1a2e;text-decoration:none"><b style="color:#2563eb">&#128300; Science</b> &nbsp;Kaalu tests superstitions</a></td></tr>
   </table>
  </td></tr>
  <tr><td style="padding:18px 22px 4px;font-family:Arial,Helvetica,sans-serif">
   <p style="margin:0 0 10px;font-size:15px;font-weight:bold;color:#2b1a2e">Know a curious kid? Share the stories &#10024;</p>
   <a href="https://wa.me/?text=Short%20animated%20stories%20of%20old%20wisdom%20for%20kids%3A%20a%20Taoist%20alley%20cat%2C%20the%20Rig%20Veda%2C%20and%20science%20vs%20superstition.%20Free%2C%20no%20ads.%20https%3A%2F%2Fwaysofwise.com" style="display:inline-block;margin:0 6px 8px 0;background:#25d366;color:#ffffff;text-decoration:none;font-weight:bold;font-size:14px;padding:10px 18px;border-radius:999px">Share on WhatsApp</a>
   <a href="mailto:?subject=Stories%20of%20old%20wisdom%20for%20kids&amp;body=Short%20animated%20stories%20of%20old%20wisdom%20for%20kids.%20Free%20to%20join%2C%20no%20ads%3A%20https%3A%2F%2Fwaysofwise.com" style="display:inline-block;margin:0 6px 8px 0;background:#2a1b2e;color:#ffd166;text-decoration:none;font-weight:bold;font-size:14px;padding:10px 18px;border-radius:999px">Email a friend</a>
  </td></tr>
  <tr><td style="padding:8px 22px 20px;font-family:Arial,Helvetica,sans-serif">
   <p style="margin:0;font-size:13px;color:#7a6a78"><b style="color:#2b1a2e">Free to join &middot; No ads &middot; Made for kids and families</b><br><a href="https://waysofwise.com" style="color:#c2410c;text-decoration:none;font-weight:bold">waysofwise.com</a></p>
  </td></tr>
 </table>
 <p style="margin:14px 4px 0;font-size:12px;color:#9a8a98;text-align:center">You got this email because of an action on waysofwise.com.</p>
</div></body></html>`;
}

async function viaSmtp(to, link){
  await mail.send({to, subject: "You're invited to be a Pilot of The Ways of the Wise", html: emailHtml(link, to),
    text: `You're invited to be a Pilot of The Ways of the Wise! Every video and audio story is open for you. Sign in with ${to} here: ${link}`});
}

async function viaEdge(token, to, link){
  const c = new AbortController(), t = setTimeout(() => c.abort(), 25000);
  try {
    const r = await fetch(`${SB_URL}/functions/v1/send-email`, {method: 'POST', signal: c.signal,
      headers: {Authorization: `Bearer ${token}`, apikey: SB_KEY, 'Content-Type': 'application/json'},
      body: JSON.stringify({kind: 'invite', to, link})});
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

module.exports = async (req, res) => {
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
  const link = `${origin}/invite`;
  const out = {invite, link, email: {sent: false, via: null}};
  if (b.send){
    try {
      if (mail.ready()){ await viaSmtp(email, link); out.email = {sent: true, via: 'smtp'}; }
      else {
        // the mailbox saved on the admin page (Email settings), sent by the send-email Edge Function
        const r = await viaEdge(token, email, link);
        if (r.sent) out.email = {sent: true, via: 'admin-smtp'};
        else if (r.code === 'not_configured'){ await viaSupabase(email, origin); out.email = {sent: true, via: 'supabase'}; }
        else out.email = {sent: false, via: 'admin-smtp', error: r.error || 'email not sent'};
      }
    } catch(e){ out.email = {sent: false, via: mail.ready() ? 'smtp' : 'supabase', error: e.message}; }
  }
  return res.status(200).json(out);
};
