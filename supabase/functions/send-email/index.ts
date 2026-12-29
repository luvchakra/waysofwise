// send-email: sends the site's emails through the SMTP mailbox saved on the admin page (Admin portal -> Email settings).
// Admins only: the caller's Supabase token must belong to an admin (public.is_admin()).
// The SMTP password is read here with the service role from Supabase Vault (public.email_settings_secret()) and
// never leaves the server. Supabase Edge Functions block outgoing ports 25 and 587, so use port 465 (SSL).
//
// Also the Supabase Auth "Send Email" hook: when Supabase calls this with a signed webhook (webhook-signature header,
// secret saved on the admin page), it sends that sign-in email (confirm sign-up, magic link, reset password, invite,
// change email, code) with the matching template from Admin portal -> Email -> Templates. Supabase never sends mail.
//
// POST body (admins, with their Supabase token):
//   {"kind": "test", "to": "optional@address"}   a short test email (defaults to the admin's own email)
//   {"kind": "invite", "to": "a@b.com", "link": "https://.../invite", "access": "free for 30 days, until 12 January 2027"}
//      the Pilot invite email (template pilot_invite; access fills {{ .Access }})
//   {"kind": "template_test", "template": "recovery", "to": "optional"}   that template with sample values
// Answers {sent: true} or {sent: false, error: "<short plain reason>", code}.
//
// New user alert: {"kind": "new_user", "user_id": "<uuid>"} comes from the database trigger in 013_signup_alerts.sql
// (no token). public.claim_signup_alert() hands out each new user once, so a forged call can't spam anyone. The email
// goes to the addresses recipients() gives, in the background, unless switched off in Admin -> Email.
// Welcome: {"kind": "welcome", "user_id": "<uuid>"} from the trigger in 014_welcome_email.sql when a new user is confirmed
// (Google: at once; email: after they confirm). public.claim_welcome_email() hands each user out once. Template "welcome".
// Goodbye: {"kind": "goodbye", "id": "<uuid>"} from delete_my_account() in 038_goodbye_email.sql once an account is deleted.
// public.claim_goodbye_email() gives the address once and forgets it. Template "account_deleted".
// Crash alert: {"kind": "site_error", "source": "browser" | "server", "message", "place", "stack", "page", "device"} from
// config.js and lib/alert.js (no token: a page can break before anyone signs in). public.claim_error_alert() lets each
// problem through once a day and at most 5 a day from browsers and 5 from the server, so forged calls can't flood anyone.
// Feedback alert: {"kind": "new_feedback", "id": 12} from the trigger in 039_feedback_alerts.sql when a viewer sends feedback or a complaint.
// public.claim_feedback_alert() hands each message out once, at most 20 a day. The email doesn't hold the message itself.
// Who gets the owner's emails (new user, crash, feedback): the WonderApps portal says, just before each one (recipients()), so the founder
// can change the address or switch the email off there. No answer, no key or an error: public.admin_emails, as before. The portal
// never decides who is an admin, and emails to members never ask it.
// Email list: {"kind": "email_list"} from the daily "Site awake" job tells the portal which emails there are (OWNER_EMAILS).
// public.claim_email_list() (041_email_list.sql) lets it through once an hour, so a forged call does nothing.
// Customer tickets (046_customer_tickets.sql): each new_feedback, goodbye and email_list call also hands waiting messages to the WonderApps
// portal, and asks it to forget deleted ones (handOver()). Off until app_settings.customer_tickets is true; without the key nothing is sent.
import nodemailer from "npm:nodemailer@6.10.1";
import { createClient } from "jsr:@supabase/supabase-js@2";
import { Buffer } from "node:buffer";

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

// Branding (Admin -> Branding, supabase/036_branding.sql): the name, tagline, colours and logo of every email, read at each send.
// The starting values are the ones in brand.js. The logo travels inside the email as an attachment (cid:), so nothing is
// loaded from the web and no mail app asks to "show images" (the founder, 2026-12-25); it can be switched off there.
const NAME = "The Ways of the Wise", TAGLINE = "Short animated stories for kids and families, from old wisdom to school lessons.";
const LOGO = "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";
const COLOR: Record<string, string> = { "#fff7ec": "email_bg", "#c2410c": "email_link", "#2a1b2e": "card", "#f6eadb": "text", "#ffd166": "button", "#3a2400": "button_ink" };
const paint = (cfg: any, html: string) => html.replace(/#[0-9a-f]{6}\b/gi, (h) => (cfg.brand?.colors || {})[COLOR[h.toLowerCase()]] || h);
const siteName = (cfg: any) => String(cfg.brand?.name || NAME);
const supportEmail = (cfg: any) => String(cfg.brand?.support_email || "");
const LOGO_TAG = '<img src="cid:logo" alt="" width="40" height="40" style="width:40px;height:40px;border:0;vertical-align:middle;margin:0 10px 0 0">';

// Supabase-style placeholders: {{ .SiteName }} {{ .Tagline }} {{ .Logo }} and {{ .ConfirmationURL }} {{ .Token }} {{ .Email }} {{ .NewEmail }} {{ .SiteURL }} {{ .TokenHash }} {{ .RedirectTo }}
function fill(tpl: string, v: Record<string, string>, html: boolean) {
  return String(tpl || "").replace(/\{\{\s*\.(\w+)\s*\}\}/g, (_m, k) => (k === "Logo" && html ? v[k] || "" : k in v ? (html ? esc(v[k]) : v[k]) : ""));
}
function textOf(html: string) {
  return html.replace(/<style[\s\S]*?<\/style>/gi, "").replace(/<a [^>]*href="([^"]+)"[^>]*>([\s\S]*?)<\/a>/gi, "$2: $1")
    .replace(/<br\s*\/?>|<\/(p|div|h1|h2|li)>/gi, "\n").replace(/<[^>]+>/g, "").replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">")
    .replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&#\d+;/g, "").replace(/[ \t]+/g, " ").replace(/\n\s*\n+/g, "\n\n").trim();
}
const b64bytes = (s: string) => Buffer.from(s, "base64");
const b64 = (u8: Uint8Array) => btoa(String.fromCharCode(...u8));
// Standard Webhooks signature, as Supabase Auth hooks send it
async function verifyHook(req: Request, body: string, secret: string) {
  const id = req.headers.get("webhook-id") || "", ts = req.headers.get("webhook-timestamp") || "", sig = req.headers.get("webhook-signature") || "";
  if (!id || !ts || !sig || !secret) return false;
  if (Math.abs(Date.now() / 1000 - Number(ts)) > 300) return false;
  const raw = secret.replace(/^v1,/, "").replace(/^whsec_/, "");
  const key = await crypto.subtle.importKey("raw", Uint8Array.from(atob(raw), (c) => c.charCodeAt(0)), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const mac = b64(new Uint8Array(await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(`${id}.${ts}.${body}`))));
  return sig.split(" ").some((p) => p.split(",")[1] === mac);
}
const TPL_FOR: Record<string, string> = { signup: "signup", magiclink: "magiclink", email: "magiclink", recovery: "recovery", invite: "invite", email_change: "email_change", reauthentication: "reauthentication" };

function reason(e: any): [string, string] {
  const c = String(e?.code || "");
  if (c === "EAUTH") return ["auth", "The mailbox refused the login. Check the email address (user) and password."];
  if (c === "ETIMEDOUT" || c === "ECONNECTION" || c === "ESOCKET" || c === "EDNS") return ["connect", "Could not reach the email server. Check the host and use port 465."];
  if (c === "EENVELOPE") return ["address", "The email server refused that address. The From address usually has to be the mailbox itself."];
  return ["send", "The email server did not accept the message."];
}

async function settings() {
  const svc = createClient(Deno.env.get("SUPABASE_URL")!, serviceKey(), { auth: { persistSession: false } });
  const { data, error } = await svc.rpc("email_settings_secret");
  if (error) throw Object.assign(new Error("Could not read the email settings."), { status: 500, code: "settings" });
  return data || {};
}
// Spam filters score bare HTML fragments, missing plain text and unusual headers, so every email goes out as a
// full HTML document with a plain-text part and Reply-To. No hidden preview text (a spam sign), and nothing that loads
// from the web: mail apps hide such pictures behind a "Show images" warning (supabase/035_emails_load_nothing.sql).
// No List-Unsubscribe: these are one-to-one service emails, and that header makes Gmail file them under Promotions.
function documentOf(html: string, subject: string) {
  if (/^\s*(<!doctype|<html)/i.test(html)) return html;
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">` +
    `<meta name="color-scheme" content="light"><title>${esc(subject)}</title></head><body style="margin:0;padding:0;background:#fff7ec">` +
    `${html}</body></html>`;
}
async function deliver(cfg: any, to: string, subject: string, html: string) {
  if (!cfg.host || !cfg.username || !cfg.password) throw Object.assign(new Error("Email is not set up yet. Fill in Email settings on the admin page."), { status: 409, code: "not_configured" });
  const port = Number(cfg.port) || 465;
  if (port === 25 || port === 587) throw Object.assign(new Error(`Port ${port} is blocked here. Use port 465 (SSL).`), { status: 400, code: "port" });
  const fromAddr = cfg.from_email || cfg.username;
  const from = `"${String(cfg.from_name || siteName(cfg)).replace(/["\\\r\n]/g, "")}" <${fromAddr}>`;
  const t = nodemailer.createTransport({
    host: cfg.host, port, secure: port === 465, auth: { user: cfg.username, pass: cfg.password },
    connectionTimeout: 10000, greetingTimeout: 10000, socketTimeout: 15000, disableFileAccess: true, disableUrlAccess: true,
  });
  const subj = subject.replace(/[\r\n]+/g, " ");
  const headers: Record<string, string> = { "Auto-Submitted": "auto-generated" };
  const attachments = html.includes("cid:logo") ? [{ filename: "logo.png", content: b64bytes(cfg.brand_logo || LOGO), contentType: "image/png", cid: "logo", contentDisposition: "inline" }] : [];
  try { await t.sendMail({ from, to, replyTo: supportEmail(cfg) || fromAddr, subject: subj, html: paint(cfg, documentOf(html, subj)), text: textOf(html), headers, attachments }); }
  catch (e) {
    const [code, error] = reason(e);
    console.error("send-email failed:", code, String((e as any)?.code || ""), String((e as any)?.responseCode || ""));
    throw Object.assign(new Error(error), { status: 502, code });
  }
}
function render(cfg: any, kind: string, v: Record<string, string>) {
  const t = (cfg.templates || {})[kind];
  if (!t) throw Object.assign(new Error("No template for " + kind), { status: 500, code: "template" });
  const all = { ...v, SiteName: siteName(cfg), Tagline: String(cfg.brand?.tagline || TAGLINE), Logo: cfg.brand?.email_logo === false ? "" : LOGO_TAG };
  return { subject: fill(t.subject, all, false), html: fill(t.html, all, true) };
}

// Gmail puts emails with the same subject in one conversation and folds away what they repeat ("..."), the button included. So an
// email someone can ask for again carries its time, to the second.
const stamped = (subject: string) => `${subject} (${new Date().toLocaleString("en-IN", { timeZone: "Asia/Kolkata", day: "numeric", month: "short", hour: "numeric", minute: "2-digit", second: "2-digit" })} IST)`;

// The owner's emails and the WonderApps portal (see the header). PORTAL_EMAIL_KEY is an Edge Function secret (docs/settings.md).
const PORTAL = "https://wonderapps.biz/api/app-emails";
const OWNER_EMAILS = [
  { id: "new-signup", category: "accounts", name: "New user", subject: "New user joined: their email address", about: "Someone made an account on the site.", often: "Each time someone joins" },
  { id: "crash-alert", category: "alerts", name: "Crash alert", subject: "Site error: what went wrong", about: "A page or the server broke.", often: "Each problem at most once a day, at most 5 a day from pages and 5 from the server" },
  { id: "new-feedback", category: "messages", name: "New feedback or complaint", subject: "New complaint, or New feedback: an idea, a problem or a comment", about: "A viewer sent feedback or a complaint. The email doesn't hold the message itself.", often: "Each time someone sends one, at most 20 a day" },
];
const FIXED_EMAILS = [
  { id: "test-email", category: "copies", name: "Test email", subject: "Test email, or [Test] and the subject of a template", about: "A test sent from the admin page.", often: "Each time an admin asks for one", fixed: "Goes to the address typed on the admin page" },
  { id: "account-emails", category: "signin", name: "Account emails", subject: "Confirm your email, sign-in link, new password, welcome, account deleted", about: "Emails about a person's own account.", often: "Each time an account needs one", fixed: "Goes to the address of the account" },
];
async function portal(body: unknown): Promise<any> {
  const key = Deno.env.get("PORTAL_EMAIL_KEY");
  if (!key) return null;
  try {
    const r = await fetch(PORTAL, { method: "POST", redirect: "error", signal: AbortSignal.timeout(4000), headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" }, body: JSON.stringify(body) });
    const j = r.ok ? await r.json() : null;
    if (j?.ok === true) return j;
    console.error("portal:", r.status);
  } catch (e) { console.error("portal:", (e as Error).name); }
  return null;
}
async function recipients(id: string, own: string[]): Promise<string[]> {
  const j = await portal({ send: id });
  if (!Array.isArray(j?.to)) return own;
  const to = [...new Set<string>(j.to.map((x: unknown) => String(x).trim().toLowerCase()))].filter((x) => EMAIL.test(x) && x.length <= 200);
  return to.length || !j.to.length ? to : own; // an empty list: switched off in the portal
}
async function emailList() {
  const svc = createClient(Deno.env.get("SUPABASE_URL")!, serviceKey(), { auth: { persistSession: false } });
  const { data: to, error } = await svc.rpc("claim_email_list");
  if (error) { console.error("email list claim failed:", error.message); return json({ listed: false, error: "claim" }, 500); }
  if (!Array.isArray(to)) return json({ listed: false, skipped: true });
  const key = Deno.env.get("PORTAL_EMAIL_KEY"), ping = key ? (await ticketCall(key, { ping: true })).status : 0;   // is the tickets address there, and our key good?
  return json({ listed: !!(await portal({ emails: [...OWNER_EMAILS.map((e) => ({ ...e, to })), ...FIXED_EMAILS] })), tickets: ping });
}

// Customer tickets in the WonderApps portal (see the header). Runs in the background: whoever sent the message never waits for it.
const TICKETS = "https://wonderapps.biz/api/customer-tickets";
const TICKET_KIND: Record<string, string> = { idea: "idea", issue: "problem", complaint: "complaint", feature: "feedback", comment: "feedback" };
async function ticketCall(key: string, body: unknown): Promise<{ status: number; wait: number; data: any }> {
  try {
    const r = await fetch(TICKETS, { method: "POST", redirect: "error", signal: AbortSignal.timeout(8000), headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" }, body: JSON.stringify(body) });
    return { status: r.status, wait: Number(r.headers.get("Retry-After")) || 3600, data: await r.json().catch(() => null) };
  } catch { return { status: 0, wait: 3600, data: null }; }
}
async function handOver() {
  const key = Deno.env.get("PORTAL_EMAIL_KEY");
  if (!key) return;
  const svc = createClient(Deno.env.get("SUPABASE_URL")!, serviceKey(), { auth: { persistSession: false } });
  const { data: due, error } = await svc.rpc("claim_customer_tickets");
  if (error || !due) { console.error("customer tickets claim failed:", error?.message); return; }
  const tell = (message: string) => siteError({ source: "server", message, place: "send-email, customer tickets" });
  if (due.late) await tell("Some feedback could not be handed to the WonderApps portal for 7 days");
  // false: the portal can't take anything now, so the rest waits for the next run
  const goesOn = async (status: number, ref: string) => {
    if (status === 400 || status === 413) { console.error("customer ticket refused:", status, ref); await tell("The WonderApps portal refused a feedback message as wrongly made"); return true; }
    console.error("customer tickets:", status || "no answer");
    if (status === 401) await tell("The WonderApps portal doesn't accept our key for customer tickets");
    return false;
  };
  for (const ref of due.forget) {
    const r = await ticketCall(key, { forget: ref });
    if (r.status === 200 && r.data?.ok === true) await svc.rpc("customer_ticket_forgotten", { message_ref: ref });
    else if (!(await goesOn(r.status, ref))) return;
  }
  for (const m of due.send) {
    const r = await ticketCall(key, { ref: m.ref, kind: TICKET_KIND[m.kind] || "other", text: m.text, at: m.at, link: `https://waysofwise.com/admin#feedback=${m.ref}` });
    if (r.status === 200 && r.data?.ok === true && r.data.ticket) { await svc.rpc("customer_ticket_done", { message_ref: m.ref, ticket_no: String(r.data.ticket) }); continue; }
    const refused = r.status === 400 || r.status === 413;
    await svc.rpc("customer_ticket_done", { message_ref: m.ref, wait: refused ? null : Math.ceil(r.wait) });
    if (!(await goesOn(r.status, m.ref))) return;
  }
}

// Supabase Auth Send Email hook
async function hook(req: Request, body: string) {
  const fail = (status: number, message: string) => new Response(JSON.stringify({ error: { http_code: status, message } }), { status, headers: { "Content-Type": "application/json" } });
  let cfg: any;
  try { cfg = await settings(); } catch (e) { return fail(500, (e as Error).message); }
  if (!(await verifyHook(req, body, cfg.hook_secret || ""))) return fail(401, "bad hook signature");
  let p: any; try { p = JSON.parse(body); } catch { return fail(400, "bad body"); }
  const user = p.user || {}, d = p.email_data || {}, type = String(d.email_action_type || "");
  const kind = TPL_FOR[type]; if (!kind) return fail(400, "unknown email type " + type);
  const base = (Deno.env.get("SUPABASE_URL") || "").replace(/\/$/, "");
  const site = d.site_url || "https://waysofwise.com", back = d.redirect_to || site;
  const link = (hash: string, t: string) => `${base}/auth/v1/verify?token=${encodeURIComponent(hash)}&type=${encodeURIComponent(t)}&redirect_to=${encodeURIComponent(back)}`;
  const vtype = type === "email" ? "magiclink" : type;
  // Secure email change sends two emails: token_hash_new goes to the current address, token_hash to the new one
  const jobs: { to: string; token: string; hash: string }[] = [];
  if (type === "email_change") {
    if (user.new_email && d.token_hash) jobs.push({ to: user.new_email, token: d.token, hash: d.token_hash });
    if (user.email && d.token_hash_new) jobs.push({ to: user.email, token: d.token_new, hash: d.token_hash_new });
  } else jobs.push({ to: user.email, token: d.token, hash: d.token_hash });
  // Supabase gives this hook 5 seconds, and an SMTP send to the mailbox often takes 4-8 s, so a slow send used to fail
  // the whole sign-up ("hook_timeout"). Check and render now, answer Supabase at once, and send in the background.
  if (!cfg.host || !cfg.username || !cfg.password) return fail(503, "Email is not set up yet.");
  const out: { to: string; subject: string; html: string }[] = [];
  try {
    for (const j of jobs) {
      if (!j.to) continue;
      const m = render(cfg, kind, { ConfirmationURL: link(j.hash, vtype), Token: j.token || "", TokenHash: j.hash || "", Email: user.email || "", NewEmail: user.new_email || "", SiteURL: site, RedirectTo: back });
      out.push({ to: j.to, html: m.html, subject: stamped(m.subject) });
    }
  } catch (e) { return fail(500, (e as Error).message); }
  const send = (async () => {
    for (const m of out) {
      try { await deliver(cfg, m.to, m.subject, m.html); }
      catch (e) { console.error("hook email not sent:", kind, (e as any).code || "send"); }
    }
  })();
  const rt = (globalThis as any).EdgeRuntime;
  if (rt?.waitUntil) rt.waitUntil(send); else await send;
  return new Response("{}", { status: 200, headers: { "Content-Type": "application/json" } });
}

// New user alert to the admins (see the header). Answers at once and sends in the background.
const PROVIDER: Record<string, string> = { email: "Email", google: "Google", apple: "Apple", phone: "Phone" };
async function newUser(body: any) {
  const uid = String(body.user_id || "");
  if (!/^[0-9a-f-]{36}$/i.test(uid)) return json({ sent: false, error: "bad user" }, 400);
  const svc = createClient(Deno.env.get("SUPABASE_URL")!, serviceKey(), { auth: { persistSession: false } });
  const { data: a, error } = await svc.rpc("claim_signup_alert", { uid });
  if (error) { console.error("signup alert claim failed:", error.message); return json({ sent: false, error: "claim" }, 500); }
  if (!a || !Array.isArray(a.to) || !a.to.length) return json({ sent: false, skipped: true });
  const when = new Date(a.created_at).toLocaleString("en-IN", { timeZone: "Asia/Kolkata", day: "numeric", month: "short", year: "numeric", hour: "numeric", minute: "2-digit" });
  const how = PROVIDER[a.provider] || esc(a.provider);
  const row = (k: string, v: string) => `<tr><td style="padding:6px 14px 6px 0;color:#7a6a78">${k}</td><td style="padding:6px 0"><b>${v}</b></td></tr>`;
  const html = (cfg: any) => `<div style="font-family:Arial,sans-serif;font-size:15px;color:#2b1d2a;max-width:520px;margin:0 auto;padding:24px">` +
    `<p style="font-size:18px;margin:0 0 14px">&#127881; A new user just joined ${esc(siteName(cfg))}.</p><table style="border-collapse:collapse;font-size:15px">` +
    row("Email", esc(a.email)) + (a.name ? row("Name", esc(a.name)) : "") + row("Joined with", how) + row("When", esc(when) + " IST") +
    row("Email confirmed", a.confirmed ? "Yes" : "Not yet") + (a.invited ? row("Pilot invite", "Yes") : "") +
    row("Joined today", String(a.today)) + row("Users in total", String(a.total)) + `</table>` +
    `<p style="margin:20px 0 0"><a href="https://waysofwise.com/admin#usage" style="color:#c2410c">Open the admin portal</a></p>` +
    `<p style="margin:18px 0 0;font-size:12px;color:#7a6a78">You get this because you look after the site. Change who gets it in the WonderApps portal, under Email, or switch it off in Admin, Email, New user alerts.</p></div>`;
  const subject = `New user joined: ${String(a.email || "").replace(/[\r\n]+/g, " ")}`;
  const send = (async () => {
    let cfg: any; try { cfg = await settings(); } catch { console.error("signup alert: settings"); return; }
    for (const to of await recipients("new-signup", a.to)) {
      if (!EMAIL.test(String(to))) continue;
      try { await deliver(cfg, String(to), subject, html(cfg)); } catch (e) { console.error("signup alert not sent:", (e as any).code || "send"); }
    }
  })();
  const rt = (globalThis as any).EdgeRuntime;
  if (rt?.waitUntil) rt.waitUntil(send); else await send;
  return json({ sent: true }, 202);
}

// Welcome email to a new user (see the header). Answers at once and sends in the background.
async function welcome(body: any) {
  const uid = String(body.user_id || "");
  if (!/^[0-9a-f-]{36}$/i.test(uid)) return json({ sent: false, error: "bad user" }, 400);
  const svc = createClient(Deno.env.get("SUPABASE_URL")!, serviceKey(), { auth: { persistSession: false } });
  const { data: w, error } = await svc.rpc("claim_welcome_email", { uid });
  if (error) { console.error("welcome claim failed:", error.message); return json({ sent: false, error: "claim" }, 500); }
  if (!w || !EMAIL.test(String(w.email || ""))) return json({ sent: false, skipped: true });
  const send = (async () => {
    try {
      const cfg = await settings();
      const name = String(w.first_name || "").replace(/[^\p{L}\p{M}' .-]/gu, "").slice(0, 40) || "there";
      const m = render(cfg, "welcome", { Name: name, Email: w.email, SiteURL: "https://waysofwise.com", ConfirmationURL: "https://waysofwise.com" });
      await deliver(cfg, w.email, m.subject, m.html);
    } catch (e) { console.error("welcome not sent:", (e as any).code || "send"); }
  })();
  const rt = (globalThis as any).EdgeRuntime;
  if (rt?.waitUntil) rt.waitUntil(send); else await send;
  return json({ sent: true }, 202);
}

// The last email, after someone deleted their account (see the header). Answers at once and sends in the background.
async function goodbye(body: any) {
  const id = String(body.id || "");
  if (!/^[0-9a-f-]{36}$/i.test(id)) return json({ sent: false, error: "bad id" }, 400);
  const svc = createClient(Deno.env.get("SUPABASE_URL")!, serviceKey(), { auth: { persistSession: false } });
  const { data: to, error } = await svc.rpc("claim_goodbye_email", { gid: id });
  if (error) { console.error("goodbye claim failed:", error.message); return json({ sent: false, error: "claim" }, 500); }
  if (!EMAIL.test(String(to || ""))) return json({ sent: false, skipped: true });
  const send = (async () => {
    try {
      const cfg = await settings(), m = render(cfg, "account_deleted", { Email: to, SiteURL: "https://waysofwise.com" });
      await deliver(cfg, to, m.subject, m.html);
    } catch (e) { console.error("goodbye not sent:", (e as any).code || "send"); }
  })();
  const rt = (globalThis as any).EdgeRuntime;
  if (rt?.waitUntil) rt.waitUntil(send); else await send;
  return json({ sent: true }, 202);
}

// Crash alert to the admins (see the header). Answers at once and sends in the background.
// Anything that could point at a person or open something is taken out before it is stored or mailed.
const scrub = (s: unknown, max: number) => String(s ?? "").slice(0, max * 2).replace(/[\u0000-\u0009\u000b-\u001f]/g, " ")
  .replace(/https?:\/\/(?:www\.)?waysofwise\.com/gi, "").replace(/(?:https?|wss?|ftp):\/\/\S+/gi, "[link]").replace(/\?[^\s:)]*/g, "")
  .replace(/[^\s@]+@[^\s@]+\.[^\s@]+/g, "[email]").replace(/[A-Za-z0-9_.-]*\d[A-Za-z0-9_-]{31,}/g, "[code]").trim().slice(0, max);
async function siteError(b: any) {
  const server = b.source === "server";
  const e = { message: scrub(b.message, 300), place: scrub(b.place, 200), stack: scrub(b.stack, 800), page: scrub(b.page, 100), device: scrub(b.device, 200) };
  if (!e.message) return json({ sent: false, error: "no message" }, 400);
  // the same problem = the same message (whatever the numbers in it) in the same file
  const key = `${server}|${e.message.replace(/\d+/g, "#")}|${e.place.replace(/:\d+/g, "")}`;
  const fp = [...new Uint8Array(await crypto.subtle.digest("SHA-256", new TextEncoder().encode(key)))].slice(0, 16).map((x) => x.toString(16).padStart(2, "0")).join("");
  const svc = createClient(Deno.env.get("SUPABASE_URL")!, serviceKey(), { auth: { persistSession: false } });
  const { data: a, error } = await svc.rpc("claim_error_alert", { fp, src: server ? "server" : "browser", msg: e.message, at_place: e.place });
  if (error) { console.error("error alert claim failed:", error.message); return json({ sent: false, error: "claim" }, 500); }
  if (!a || !Array.isArray(a.to) || !a.to.length) return json({ sent: false, skipped: true });
  const when = (t: string) => new Date(t).toLocaleString("en-IN", { timeZone: "Asia/Kolkata", day: "numeric", month: "short", hour: "numeric", minute: "2-digit" }) + " IST";
  const row = (k: string, v: string) => v ? `<p style="margin:0 0 8px"><span style="color:#7a6a78">${k}:</span> ${esc(v)}</p>` : "";
  const html = (cfg: any) => `<div style="font-family:Arial,sans-serif;font-size:15px;color:#2b1d2a;max-width:560px;margin:0 auto;padding:24px">` +
    `<p style="font-size:18px;margin:0 0 14px">Something broke on ${esc(siteName(cfg))}${server ? " server" : ", on a viewer's screen"}.</p>` +
    row("Error", e.message) + row("Page", e.page) + row("Where", e.place) + row("Device", e.device) + row("First seen", when(a.first_at)) + row("Times so far", String(a.times)) +
    (e.stack ? `<p style="margin:14px 0 4px;color:#7a6a78">Code lines:</p><pre style="white-space:pre-wrap;font-size:12px;background:#fff7ec;padding:12px;border-radius:8px">${esc(e.stack)}</pre>` : "") +
    `<p style="margin:18px 0 0;font-size:13px;color:#7a6a78">To get it fixed, copy this email into the project chat. The same problem is mailed at most once a day.` +
    (a.last_today ? " This is the last one of its kind for now: 5 went out in the past 24 hours." : "") + `</p>` +
    `<p style="margin:10px 0 0;font-size:12px;color:#7a6a78">You get this because you look after the site. Change who gets it in the WonderApps portal, under Email, or switch it off in Admin, Email, Crash alerts.</p></div>`;
  const subject = `Site error: ${e.message.replace(/\s+/g, " ").slice(0, 90)}`;
  const send = (async () => {
    let cfg: any; try { cfg = await settings(); } catch { console.error("error alert: settings"); return; }
    for (const to of await recipients("crash-alert", a.to)) {
      if (!EMAIL.test(String(to))) continue;
      try { await deliver(cfg, String(to), subject, html(cfg)); } catch (x) { console.error("error alert not sent:", (x as any).code || "send"); }
    }
  })();
  const rt = (globalThis as any).EdgeRuntime;
  if (rt?.waitUntil) rt.waitUntil(send); else await send;
  return json({ sent: true }, 202);
}

// Feedback alert to the admins (see the header). Answers at once and sends in the background.
const FB_KIND: Record<string, string> = { idea: "an idea", issue: "a problem", complaint: "a complaint", feature: "a note about a feature", comment: "a comment" };
const FB_AREA: Record<string, string> = { stories: "Stories", player: "Video player", account: "Account", app: "App and offline", other: "Something else" };
async function newFeedback(body: any) {
  if (!Number.isSafeInteger(body.id) || body.id < 1) return json({ sent: false, error: "bad id" }, 400);
  const svc = createClient(Deno.env.get("SUPABASE_URL")!, serviceKey(), { auth: { persistSession: false } });
  const { data: a, error } = await svc.rpc("claim_feedback_alert", { feedback_id: body.id });
  if (error) { console.error("feedback alert claim failed:", error.message); return json({ sent: false, error: "claim" }, 500); }
  if (!a || !Array.isArray(a.to) || !a.to.length) return json({ sent: false, skipped: true });
  const when = new Date(a.created_at).toLocaleString("en-IN", { timeZone: "Asia/Kolkata", day: "numeric", month: "short", hour: "numeric", minute: "2-digit" });
  const what = FB_KIND[a.kind] || "feedback";
  const html = (cfg: any) => `<div style="font-family:Arial,sans-serif;font-size:15px;color:#2b1d2a;max-width:520px;margin:0 auto;padding:24px">` +
    `<p style="font-size:18px;margin:0 0 14px">A viewer of ${esc(siteName(cfg))} sent ${what}.</p>` +
    `<p style="margin:0 0 8px"><span style="color:#7a6a78">About:</span> ${esc(FB_AREA[a.area] || a.area)}${a.episode ? `, episode ${esc(a.episode)}` : ""}</p>` +
    `<p style="margin:0 0 8px"><span style="color:#7a6a78">Sent:</span> ${esc(when)} IST</p>` +
    `<p style="margin:0 0 8px"><span style="color:#7a6a78">New messages waiting:</span> ${esc(a.waiting)}</p>` +
    `<p style="margin:20px 0 0"><a href="https://waysofwise.com/admin#feedback" style="color:#c2410c">Read it in the admin portal</a></p>` +
    `<p style="margin:18px 0 0;font-size:12px;color:#7a6a78">You get this because you look after the site. Change who gets it in the WonderApps portal, under Email, or switch it off in Admin, Feedback.</p></div>`;
  const send = (async () => {
    let cfg: any; try { cfg = await settings(); } catch { console.error("feedback alert: settings"); return; }
    for (const to of await recipients("new-feedback", a.to)) {
      if (!EMAIL.test(String(to))) continue;
      try { await deliver(cfg, String(to), a.kind === "complaint" ? "New complaint" : `New feedback: ${what}`, html(cfg)); } catch (e) { console.error("feedback alert not sent:", (e as any).code || "send"); }
    }
  })();
  const rt = (globalThis as any).EdgeRuntime;
  if (rt?.waitUntil) rt.waitUntil(send); else await send;
  return json({ sent: true }, 202);
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  if (req.method !== "POST") return json({ sent: false, error: "method" }, 405);
  const raw = await req.text();
  if (req.headers.get("webhook-signature")) return hook(req, raw);
  if (raw.length < 300 && /"(new_user|welcome|goodbye|new_feedback|email_list)"/.test(raw)) {
    let b: any = {}; try { b = JSON.parse(raw); } catch { /* */ }
    if (["new_feedback", "goodbye", "email_list"].includes(b.kind)) {
      const run = handOver().catch((e) => console.error("customer tickets:", (e as Error).name)), rt = (globalThis as any).EdgeRuntime;
      if (rt?.waitUntil) rt.waitUntil(run); else await run;
    }
    if (b.kind === "new_user") return newUser(b);
    if (b.kind === "welcome") return welcome(b);
    if (b.kind === "goodbye") return goodbye(b);
    if (b.kind === "new_feedback") return newFeedback(b);
    if (b.kind === "email_list") return emailList();
  }
  if (raw.length < 6000 && raw.includes('"site_error"')) {
    let b: any = {}; try { b = JSON.parse(raw); } catch { /* */ }
    if (b?.kind === "site_error") return siteError(b);
  }
  const auth = req.headers.get("Authorization") || "";
  if (!/^Bearer\s+\S{20,}$/.test(auth)) return json({ sent: false, error: "Sign in first." }, 401);
  const url = Deno.env.get("SUPABASE_URL")!;
  const asUser = createClient(url, anonKey(), { global: { headers: { Authorization: auth } }, auth: { persistSession: false } });
  const { data: isAdmin } = await asUser.rpc("is_admin");
  if (isAdmin !== true) return json({ sent: false, error: "Admins only." }, 403);

  let body: any = {};
  try { body = JSON.parse(raw || "{}"); } catch { /* empty */ }
  const kind = body.kind === "invite" ? "invite" : body.kind === "template_test" ? "template_test" : "test";
  let to = String(body.to || "").trim().toLowerCase();
  if (!to && kind !== "invite") { const { data } = await asUser.auth.getUser(); to = (data?.user?.email || "").toLowerCase(); }
  if (!EMAIL.test(to) || to.length > 200) return json({ sent: false, error: "That email address does not look right." }, 400);
  const link = String(body.link || "");
  if (kind === "invite" && !/^https:\/\/[a-z0-9.-]+(:\d+)?\/[^\s<>"]*$/i.test(link)) return json({ sent: false, error: "bad link" }, 400);
  try {
    const cfg = await settings();
    const fromAddr = cfg.from_email || cfg.username || "";
    let m: { subject: string; html: string };
    const accessText = String(body.access || "").replace(/[^\p{L}\p{N} ,.\-]/gu, "").slice(0, 120) || "free, with no end date";
    if (kind === "invite") m = render(cfg, "pilot_invite", { ConfirmationURL: link, Email: to, SiteURL: new URL(link).origin, Access: accessText });
    else if (kind === "template_test") {
      const tk = String(body.template || "");
      m = render(cfg, tk, { ConfirmationURL: "https://waysofwise.com/account.html#sample-link", Token: "123456", TokenHash: "sample", Email: to, NewEmail: to, SiteURL: "https://waysofwise.com", RedirectTo: "https://waysofwise.com/account.html", Access: "free for 30 days, until 12 January 2027", Name: "Asha" });
      m.subject = "[Test] " + m.subject;
    } else m = { subject: `Test email from ${siteName(cfg)}`, html: `<p style="font-family:Arial,sans-serif;font-size:16px">&#127775; Your email settings work. Emails will be sent from <b>${esc(fromAddr)}</b>.</p>` };
    await deliver(cfg, to, m.subject, m.html);
    return json({ sent: true, to });
  } catch (e) {
    return json({ sent: false, code: (e as any).code || "send", error: (e as Error).message }, (e as any).status || 500);
  }
});
