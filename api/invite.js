/* POST /api/invite   (admins only: Authorization: Bearer <Supabase token>)
   body {"email": "a@b.com", "tier": "pilot", "days": 30 | null, "note": "school pilot", "send": true}
   Saves the invite in Supabase (admin_invite), then, when send is true, emails it:
   * RESEND_API_KEY set (Vercel env, plus optional INVITE_FROM like "The Ways of the Wise <hello@yourdomain>"):
     a friendly invite email through Resend.
   * otherwise: a Supabase sign-in link to that address (Supabase's own mailer, which is rate limited and,
     without custom SMTP, only delivers to the project's team members). The admin page always also offers
     WhatsApp, the admin's own email app and a copyable link, so an invite never depends on this.
   Answers {invite, link, email: {sent, via, error}}. */
const {rpc, bearer, SB_URL, SB_KEY} = require('../lib/shared.js');

const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

function emailHtml(link, email){
  return `<!DOCTYPE html><html><body style="margin:0;background:#fff7ec;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto;padding:28px 20px">
 <div style="background:#2a1b2e;border-radius:24px;padding:28px 24px;color:#f6eadb">
  <div style="font-size:40px;line-height:1">&#127775;</div>
  <h1 style="margin:12px 0 6px;font-size:28px;line-height:1.15;color:#ffd166">You're invited to be a Pilot!</h1>
  <p style="margin:0 0 14px;font-size:16px;line-height:1.5">The Ways of the Wise is a home for short animated stories with big little lessons. As a Pilot, every video and every audio story in every series is open for you to try.</p>
  <p style="margin:0 0 20px;font-size:16px;line-height:1.5">Sign in with <b>${esc(email)}</b> and everything unlocks by itself.</p>
  <a href="${esc(link)}" style="display:inline-block;background:#ffd166;color:#3a2400;text-decoration:none;font-weight:bold;font-size:18px;padding:14px 26px;border-radius:999px">Start watching</a>
 </div>
 <p style="margin:16px 4px 0;font-size:13px;color:#7a6a78">You got this because the team at The Ways of the Wise invited this address. Not expecting it? You can ignore this email.</p>
</div></body></html>`;
}

async function viaResend(to, link){
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: {Authorization: `Bearer ${process.env.RESEND_API_KEY}`, 'Content-Type': 'application/json'},
    body: JSON.stringify({
      from: process.env.INVITE_FROM || 'The Ways of the Wise <onboarding@resend.dev>',
      to: [to], subject: "You're invited to be a Pilot of The Ways of the Wise",
      html: emailHtml(link, to),
      text: `You're invited to be a Pilot of The Ways of the Wise! Every video and audio story is open for you. Sign in with ${to} here: ${link}`
    })
  });
  if (!r.ok) throw new Error(`email service ${r.status} ${(await r.text()).slice(0, 160)}`);
}

async function viaSupabase(to, origin){
  const r = await fetch(`${SB_URL}/auth/v1/otp?redirect_to=${encodeURIComponent(origin + '/account.html')}`, {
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
  const host = String(req.headers['x-forwarded-host'] || req.headers.host || 'waysofwise.vercel.app').replace(/[^a-z0-9.:-]/gi, '');
  const origin = `${req.headers['x-forwarded-proto'] === 'http' ? 'http' : 'https'}://${host}`;
  const link = `${origin}/invite.html`;
  const out = {invite, link, email: {sent: false, via: null}};
  if (b.send){
    try {
      if (process.env.RESEND_API_KEY){ await viaResend(email, link); out.email = {sent: true, via: 'resend'}; }
      else { await viaSupabase(email, origin); out.email = {sent: true, via: 'supabase'}; }
    } catch(e){ out.email = {sent: false, via: process.env.RESEND_API_KEY ? 'resend' : 'supabase', error: e.message}; }
  }
  return res.status(200).json(out);
};
