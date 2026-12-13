-- The Ways of the Wise: email templates edited on the admin page (Admin portal -> Email), and the Supabase
-- "Send Email" hook secret. With the hook on, Supabase hands every sign-in email (confirm sign-up, magic link,
-- reset password, invite, change email, codes) to our send-email function, which sends it through the SMTP
-- mailbox in Email settings using these templates. Supabase's own mailer is then never used.
-- Placeholders, same as Supabase's: {{ .ConfirmationURL }} {{ .Token }} {{ .Email }} {{ .NewEmail }} {{ .SiteURL }}
-- Safe to run more than once: saved edits are kept; defaults are refreshed.

create table if not exists public.email_templates (
  kind text primary key check (kind in ('signup','magiclink','recovery','invite','email_change','reauthentication','pilot_invite')),
  name text not null,
  subject text not null check (char_length(subject) between 1 and 200),
  html text not null check (char_length(html) between 1 and 100000),
  default_subject text not null,
  default_html text not null,
  sort integer not null default 100,
  updated_at timestamptz not null default now(),
  updated_by uuid references auth.users(id) on delete set null
);
alter table public.email_templates enable row level security;  -- no policies: admin functions and the send-email function only

insert into public.email_templates as t (kind, name, subject, html, default_subject, default_html, sort)
select kind, name, subject, html, subject, html, sort from (values
  ('signup', 'Confirm sign-up', $tpl$Confirm your email for The Ways of the Wise$tpl$, $tpl$<div style="margin:0;background:#fff7ec;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto;padding:28px 20px">
 <div style="background:#2a1b2e;border-radius:24px;padding:28px 24px;color:#f6eadb">
  <img src="https://waysofwise.com/img/logo/mark-192.png" width="72" height="72" alt="The Ways of the Wise" style="display:block;width:72px;height:72px;border:0">
  <h1 style="margin:14px 0 6px;font-size:28px;line-height:1.15;color:#ffd166">Welcome to The Ways of the Wise!</h1>
  <p style="margin:0 0 20px;font-size:16px;line-height:1.5">Tap the button to confirm your email. Then every story keeps your place, on every device.</p>
  <a href="{{ .ConfirmationURL }}" style="display:inline-block;background:#ffd166;color:#3a2400;text-decoration:none;font-weight:bold;font-size:18px;padding:14px 26px;border-radius:999px">Confirm my email</a>
 </div>
 <p style="margin:16px 4px 0;font-size:13px;color:#7a6a78">Didn't make an account? You can ignore this email.</p>
</div></div>$tpl$, 10),
  ('magiclink', 'Magic link', $tpl$Your sign-in link for The Ways of the Wise$tpl$, $tpl$<div style="margin:0;background:#fff7ec;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto;padding:28px 20px">
 <div style="background:#2a1b2e;border-radius:24px;padding:28px 24px;color:#f6eadb">
  <img src="https://waysofwise.com/img/logo/mark-192.png" width="72" height="72" alt="The Ways of the Wise" style="display:block;width:72px;height:72px;border:0">
  <h1 style="margin:14px 0 6px;font-size:28px;line-height:1.15;color:#ffd166">Here is your magic link</h1>
  <p style="margin:0 0 20px;font-size:16px;line-height:1.5">Tap the button to sign in. No password needed. The link works once and expires soon.</p>
  <a href="{{ .ConfirmationURL }}" style="display:inline-block;background:#ffd166;color:#3a2400;text-decoration:none;font-weight:bold;font-size:18px;padding:14px 26px;border-radius:999px">Sign me in</a>
 </div>
 <p style="margin:16px 4px 0;font-size:13px;color:#7a6a78">Didn't ask to sign in? You can ignore this email.</p>
</div></div>$tpl$, 20),
  ('recovery', 'Reset password', $tpl$Reset your password for The Ways of the Wise$tpl$, $tpl$<div style="margin:0;background:#fff7ec;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto;padding:28px 20px">
 <div style="background:#2a1b2e;border-radius:24px;padding:28px 24px;color:#f6eadb">
  <img src="https://waysofwise.com/img/logo/mark-192.png" width="72" height="72" alt="The Ways of the Wise" style="display:block;width:72px;height:72px;border:0">
  <h1 style="margin:14px 0 6px;font-size:28px;line-height:1.15;color:#ffd166">Choose a new password</h1>
  <p style="margin:0 0 20px;font-size:16px;line-height:1.5">Tap the button to pick a new password for your account.</p>
  <a href="{{ .ConfirmationURL }}" style="display:inline-block;background:#ffd166;color:#3a2400;text-decoration:none;font-weight:bold;font-size:18px;padding:14px 26px;border-radius:999px">Choose a new password</a>
 </div>
 <p style="margin:16px 4px 0;font-size:13px;color:#7a6a78">Didn't ask for this? Your password stays the same, and you can ignore this email.</p>
</div></div>$tpl$, 30),
  ('invite', 'Invite (Supabase)', $tpl$You're invited to The Ways of the Wise$tpl$, $tpl$<div style="margin:0;background:#fff7ec;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto;padding:28px 20px">
 <div style="background:#2a1b2e;border-radius:24px;padding:28px 24px;color:#f6eadb">
  <img src="https://waysofwise.com/img/logo/mark-192.png" width="72" height="72" alt="The Ways of the Wise" style="display:block;width:72px;height:72px;border:0">
  <h1 style="margin:14px 0 6px;font-size:28px;line-height:1.15;color:#ffd166">You're invited!</h1>
  <p style="margin:0 0 20px;font-size:16px;line-height:1.5">The Ways of the Wise is a home for short animated stories with big little lessons. Tap the button to accept and start watching.</p>
  <a href="{{ .ConfirmationURL }}" style="display:inline-block;background:#ffd166;color:#3a2400;text-decoration:none;font-weight:bold;font-size:18px;padding:14px 26px;border-radius:999px">Accept and start watching</a>
 </div>
 <p style="margin:16px 4px 0;font-size:13px;color:#7a6a78">You got this because the team at The Ways of the Wise invited this address. Not expecting it? You can ignore this email.</p>
</div></div>$tpl$, 40),
  ('email_change', 'Change email', $tpl$Confirm your new email for The Ways of the Wise$tpl$, $tpl$<div style="margin:0;background:#fff7ec;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto;padding:28px 20px">
 <div style="background:#2a1b2e;border-radius:24px;padding:28px 24px;color:#f6eadb">
  <img src="https://waysofwise.com/img/logo/mark-192.png" width="72" height="72" alt="The Ways of the Wise" style="display:block;width:72px;height:72px;border:0">
  <h1 style="margin:14px 0 6px;font-size:28px;line-height:1.15;color:#ffd166">Confirm your new email</h1>
  <p style="margin:0 0 20px;font-size:16px;line-height:1.5">Tap the button to use this address for your account from now on.</p>
  <a href="{{ .ConfirmationURL }}" style="display:inline-block;background:#ffd166;color:#3a2400;text-decoration:none;font-weight:bold;font-size:18px;padding:14px 26px;border-radius:999px">Confirm new email</a>
 </div>
 <p style="margin:16px 4px 0;font-size:13px;color:#7a6a78">Didn't ask for this? You can ignore this email.</p>
</div></div>$tpl$, 50),
  ('pilot_invite', 'Pilot invite', $tpl$You're invited to be a Pilot of The Ways of the Wise$tpl$, $tpl$<div style="margin:0;background:#fff7ec;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto;padding:28px 20px">
 <div style="background:#2a1b2e;border-radius:24px;padding:28px 24px;color:#f6eadb">
  <img src="https://waysofwise.com/img/logo/mark-192.png" width="72" height="72" alt="The Ways of the Wise" style="display:block;width:72px;height:72px;border:0">
  <h1 style="margin:14px 0 6px;font-size:28px;line-height:1.15;color:#ffd166">You're invited to be a Pilot!</h1>
  <p style="margin:0 0 20px;font-size:16px;line-height:1.5">Short animated stories with big little lessons. As a Pilot, every video and every audio story in every series is open for you to try. Sign in with <b>{{ .Email }}</b> and everything unlocks by itself.</p>
  <a href="{{ .ConfirmationURL }}" style="display:inline-block;background:#ffd166;color:#3a2400;text-decoration:none;font-weight:bold;font-size:18px;padding:14px 26px;border-radius:999px">Start watching</a>
 </div>
 <p style="margin:16px 4px 0;font-size:13px;color:#7a6a78">You got this because the team at The Ways of the Wise invited this address. Not expecting it? You can ignore this email.</p>
</div></div>$tpl$, 60),
  ('reauthentication', 'Confirm it is you (code)', $tpl$Your code for The Ways of the Wise$tpl$, $tpl$<div style="margin:0;background:#fff7ec;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto;padding:28px 20px">
 <div style="background:#2a1b2e;border-radius:24px;padding:28px 24px;color:#f6eadb">
  <img src="https://waysofwise.com/img/logo/mark-192.png" width="72" height="72" alt="The Ways of the Wise" style="display:block;width:72px;height:72px;border:0">
  <h1 style="margin:14px 0 6px;font-size:28px;line-height:1.15;color:#ffd166">Your code</h1>
  <p style="margin:0 0 20px;font-size:16px;line-height:1.5">Type this code to confirm it's you:</p>
  <div style="display:inline-block;background:#ffd166;color:#3a2400;font-weight:bold;font-size:28px;letter-spacing:6px;padding:12px 22px;border-radius:16px">{{ .Token }}</div>
 </div>
 <p style="margin:16px 4px 0;font-size:13px;color:#7a6a78">Didn't ask for this? You can ignore this email.</p>
</div></div>$tpl$, 70)
) v(kind, name, subject, html, sort)
on conflict (kind) do update set name = excluded.name, default_subject = excluded.default_subject, default_html = excluded.default_html, sort = excluded.sort;

alter table public.email_settings add column if not exists hook_secret_id uuid;

create or replace function public.admin_email_settings() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return (select jsonb_build_object('host', s.host, 'port', s.port, 'username', s.username, 'from_name', s.from_name,
      'from_email', s.from_email, 'has_password', s.secret_id is not null, 'has_hook_secret', s.hook_secret_id is not null, 'updated_at', s.updated_at)
    from public.email_settings s where s.id = 1);
end $$;

-- The secret Supabase shows when the Send Email hook is set up ("v1,whsec_...")
create or replace function public.admin_save_hook_secret(secret text) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare sid uuid; v text := btrim(coalesce(secret, ''));
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  if v !~ '^(v1,)?whsec_[A-Za-z0-9+/=]{16,}$' then raise exception 'that does not look like a hook secret (v1,whsec_...)' using errcode = '22023'; end if;
  select s.hook_secret_id into sid from public.email_settings s where s.id = 1;
  if sid is null then
    sid := vault.create_secret(v, 'waysofwise_send_email_hook', 'Supabase Send Email hook secret');
    update public.email_settings set hook_secret_id = sid where id = 1;
  else
    perform vault.update_secret(sid, v);
  end if;
  return public.admin_email_settings();
end $$;

create or replace function public.email_settings_secret() returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('host', s.host, 'port', s.port, 'username', s.username, 'from_name', s.from_name, 'from_email', s.from_email,
    'password', (select d.decrypted_secret from vault.decrypted_secrets d where d.id = s.secret_id),
    'hook_secret', (select d.decrypted_secret from vault.decrypted_secrets d where d.id = s.hook_secret_id),
    'templates', (select jsonb_object_agg(t.kind, jsonb_build_object('subject', t.subject, 'html', t.html)) from public.email_templates t))
  from public.email_settings s where s.id = 1
$$;

create or replace function public.admin_email_templates() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return (select jsonb_agg(jsonb_build_object('kind', t.kind, 'name', t.name, 'subject', t.subject, 'html', t.html,
      'edited', t.subject <> t.default_subject or t.html <> t.default_html, 'updated_at', t.updated_at) order by t.sort)
    from public.email_templates t);
end $$;

-- reset true puts the template back to its default
create or replace function public.admin_save_email_template(kind text, subject text default null, html text default null, reset boolean default false) returns jsonb
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  if not exists (select 1 from public.email_templates t where t.kind = admin_save_email_template.kind) then raise exception 'no such template' using errcode = '22023'; end if;
  if reset then
    update public.email_templates t set subject = t.default_subject, html = t.default_html, updated_at = now(), updated_by = auth.uid() where t.kind = admin_save_email_template.kind;
  else
    if coalesce(btrim(subject), '') = '' or coalesce(btrim(html), '') = '' then raise exception 'subject and body are needed' using errcode = '22023'; end if;
    update public.email_templates t set subject = btrim(admin_save_email_template.subject), html = admin_save_email_template.html, updated_at = now(), updated_by = auth.uid()
    where t.kind = admin_save_email_template.kind;
  end if;
  return public.admin_email_templates();
end $$;

revoke execute on function public.admin_save_hook_secret(text), public.admin_email_templates(), public.admin_save_email_template(text, text, text, boolean) from public, anon;
grant execute on function public.admin_save_hook_secret(text), public.admin_email_templates(), public.admin_save_email_template(text, text, text, boolean) to authenticated;
revoke execute on function public.email_settings_secret() from public, anon, authenticated;
grant execute on function public.email_settings_secret() to service_role;
