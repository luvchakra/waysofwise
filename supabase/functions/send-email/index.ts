// send-email: sends the site's emails through the SMTP mailbox saved on the admin page (Admin portal -> Email settings).
// Admins only: the caller's Supabase token must belong to an admin (public.is_admin()).
// The SMTP password is read here with the service role from Supabase Vault (public.email_settings_secret()) and
// never leaves the server. Supabase Edge Functions block outgoing ports 25 and 587, so use port 465 (SSL).
//
// POST body:
//   {"kind": "test", "to": "optional@address"}   a short test email (defaults to the admin's own email)
//   {"kind": "invite", "to": "a@b.com", "link": "https://.../invite.html"}   the Pilot invite email
// Answers {sent: true} or {sent: false, error: "<short plain reason>", code}.
import nodemailer from "npm:nodemailer@6.10.1";
import { createClient } from "jsr:@supabase/supabase-js@2";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (b: unknown, status = 200) => new Response(JSON.stringify(b), { status, headers: { ...CORS, "Content-Type": "application/json" } });
const esc = (s: unknown) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]!));
const EMAIL = /^[^@\s<>]+@[^@\s<>]+\.[^@\s<>]+$/;

function serviceKey(): string {
  const k = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY");
  if (k) return k;
  try { const m = JSON.parse(Deno.env.get("SUPABASE_SECRET_KEYS") || "{}"); return m.default || Object.values(m)[0] as string || ""; } catch { return ""; }
}
function anonKey(): string {
  const k = Deno.env.get("SUPABASE_ANON_KEY");
  if (k) return k;
  try { const m = JSON.parse(Deno.env.get("SUPABASE_PUBLISHABLE_KEYS") || "{}"); return m.default || Object.values(m)[0] as string || ""; } catch { return ""; }
}

function inviteHtml(link: string, email: string) {
  return `<!DOCTYPE html><html><body style="margin:0;background:#fff7ec;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto;padding:28px 20px">
 <div style="background:#2a1b2e;border-radius:24px;padding:28px 24px;color:#f6eadb">
  <div style="font-size:40px;line-height:1">&#127775;</div>
  <h1 style="margin:12px 0 6px;font-size:28px;line-height:1.15;color:#ffd166">You're invited to be a Pilot!</h1>
  <p style="margin:0 0 14px;font-size:16px;line-height:1.5">The Ways of the Wise is a home for short animated stories with big little lessons. As a Pilot, every video and every audio story in every series is open for you to try.</p>
  <p style="margin:0 0 20px;font-size:16px;line-height:1.5">Sign in with <b>${esc(email)}</b> and everything unlocks by itself.</p>
  <a href="${esc(link)}" style="display:inline-block;background:#ffd166;color:#3a2400;text-decoration:none;font-weight:bold;font-size:18px;padding:14px 26px;border-radius:999px">Start watching</a>
  <p style="margin:18px 0 0;font-size:13px;color:#c7b3a8">Or open this link: ${esc(link)}</p>
 </div>
 <p style="margin:16px 4px 0;font-size:13px;color:#7a6a78">You got this because the team at The Ways of the Wise invited this address. Not expecting it? You can ignore this email.</p>
</div></body></html>`;
}

function reason(e: any): [string, string] {
  const c = String(e?.code || "");
  if (c === "EAUTH") return ["auth", "The mailbox refused the login. Check the email address (user) and password."];
  if (c === "ETIMEDOUT" || c === "ECONNECTION" || c === "ESOCKET" || c === "EDNS") return ["connect", "Could not reach the email server. Check the host and use port 465."];
  if (c === "EENVELOPE") return ["address", "The email server refused that address. The From address usually has to be the mailbox itself."];
  return ["send", "The email server did not accept the message."];
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return json({ sent: false, error: "method" }, 405);
  const auth = req.headers.get("Authorization") || "";
  if (!/^Bearer\s+\S{20,}$/.test(auth)) return json({ sent: false, error: "Sign in first." }, 401);
  const url = Deno.env.get("SUPABASE_URL")!;
  const asUser = createClient(url, anonKey(), { global: { headers: { Authorization: auth } }, auth: { persistSession: false } });
  const { data: isAdmin } = await asUser.rpc("is_admin");
  if (isAdmin !== true) return json({ sent: false, error: "Admins only." }, 403);

  let body: any = {};
  try { body = await req.json(); } catch { /* empty */ }
  const kind = body.kind === "invite" ? "invite" : "test";
  let to = String(body.to || "").trim().toLowerCase();
  if (!to && kind === "test") { const { data } = await asUser.auth.getUser(); to = (data?.user?.email || "").toLowerCase(); }
  if (!EMAIL.test(to) || to.length > 200) return json({ sent: false, error: "That email address does not look right." }, 400);
  const link = String(body.link || "");
  if (kind === "invite" && !/^https:\/\/[a-z0-9.-]+(:\d+)?\/[^\s<>"]*$/i.test(link)) return json({ sent: false, error: "bad link" }, 400);

  const svc = createClient(url, serviceKey(), { auth: { persistSession: false } });
  const { data: cfg, error } = await svc.rpc("email_settings_secret");
  if (error) return json({ sent: false, code: "settings", error: "Could not read the email settings." }, 500);
  if (!cfg || !cfg.host || !cfg.username || !cfg.password) return json({ sent: false, code: "not_configured", error: "Email is not set up yet. Fill in Email settings on the admin page." }, 409);
  const port = Number(cfg.port) || 465;
  if (port === 25 || port === 587) return json({ sent: false, code: "port", error: `Port ${port} is blocked here. Use port 465 (SSL).` }, 400);

  const fromAddr = cfg.from_email || cfg.username;
  const from = `"${String(cfg.from_name || "The Ways of the Wise").replace(/["\\\r\n]/g, "")}" <${fromAddr}>`;
  const msg = kind === "invite"
    ? { subject: "You're invited to be a Pilot of The Ways of the Wise", html: inviteHtml(link, to),
        text: `You're invited to be a Pilot of The Ways of the Wise! Every video and audio story is open for you. Sign in with ${to} here: ${link}` }
    : { subject: "Test email from The Ways of the Wise", html: `<p style="font-family:Arial,sans-serif;font-size:16px">&#127775; Your email settings work. Invites will be sent from <b>${esc(fromAddr)}</b>.</p>`,
        text: `Your email settings work. Invites will be sent from ${fromAddr}.` };

  const t = nodemailer.createTransport({
    host: cfg.host, port, secure: port === 465, auth: { user: cfg.username, pass: cfg.password },
    connectionTimeout: 10000, greetingTimeout: 10000, socketTimeout: 15000, disableFileAccess: true, disableUrlAccess: true,
  });
  try {
    await t.sendMail({ from, to, ...msg });
    return json({ sent: true, to });
  } catch (e) {
    const [code, error] = reason(e);
    console.error("send-email failed:", code, String((e as any)?.code || ""), String((e as any)?.responseCode || ""));
    return json({ sent: false, code, error }, 502);
  }
});
