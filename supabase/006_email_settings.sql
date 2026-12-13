-- The Ways of the Wise: outgoing email (SMTP) settings, kept in the database and edited on the admin page.
-- * email_settings: one row. Host, port, login, sender name and address. No policies, so the site cannot read it.
-- * The password lives in Supabase Vault (encrypted at rest). The table only keeps the Vault secret's id.
-- * Admins read the settings with admin_email_settings(), which never returns the password, only whether one is saved.
-- * Only the send-email Edge Function (service role) can read the password, through email_settings_secret().
-- Safe to run more than once.

create table if not exists public.email_settings (
  id smallint primary key default 1 check (id = 1),
  host text check (host ~ '^[A-Za-z0-9.-]{3,253}$'),
  port integer not null default 465 check (port between 1 and 65535),
  username text check (char_length(username) <= 200),
  from_name text check (char_length(from_name) <= 80),
  from_email text check (from_email is null or (char_length(from_email) <= 200 and from_email ~ '^[^@\s<>]+@[^@\s<>]+\.[^@\s<>]+$')),
  secret_id uuid,
  updated_at timestamptz not null default now(),
  updated_by uuid references auth.users(id) on delete set null
);
alter table public.email_settings enable row level security;  -- no policies on purpose
insert into public.email_settings (id) values (1) on conflict do nothing;

create or replace function public.admin_email_settings() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return (select jsonb_build_object('host', s.host, 'port', s.port, 'username', s.username, 'from_name', s.from_name,
      'from_email', s.from_email, 'has_password', s.secret_id is not null, 'updated_at', s.updated_at)
    from public.email_settings s where s.id = 1);
end $$;

-- password: null or '' keeps the saved one
create or replace function public.admin_save_email_settings(host text, port integer, username text, from_name text default null,
  from_email text default null, password text default null) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare sid uuid;
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  if char_length(coalesce(password, '')) > 500 then raise exception 'password too long' using errcode = '22023'; end if;
  select s.secret_id into sid from public.email_settings s where s.id = 1;
  if coalesce(password, '') <> '' then
    if sid is null then
      sid := vault.create_secret(password, 'waysofwise_smtp_password', 'SMTP password for invite emails');
    else
      perform vault.update_secret(sid, password);
    end if;
  end if;
  update public.email_settings s set host = nullif(btrim(admin_save_email_settings.host), ''), port = coalesce(admin_save_email_settings.port, 465),
    username = nullif(btrim(admin_save_email_settings.username), ''), from_name = nullif(btrim(admin_save_email_settings.from_name), ''),
    from_email = nullif(lower(btrim(admin_save_email_settings.from_email)), ''), secret_id = sid, updated_at = now(), updated_by = auth.uid()
  where s.id = 1;
  return public.admin_email_settings();
end $$;

-- For the send-email Edge Function only (service role): the settings with the password
create or replace function public.email_settings_secret() returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('host', s.host, 'port', s.port, 'username', s.username, 'from_name', s.from_name, 'from_email', s.from_email,
    'password', (select d.decrypted_secret from vault.decrypted_secrets d where d.id = s.secret_id))
  from public.email_settings s where s.id = 1
$$;

revoke execute on function public.admin_email_settings(), public.admin_save_email_settings(text, integer, text, text, text, text) from public, anon;
grant execute on function public.admin_email_settings(), public.admin_save_email_settings(text, integer, text, text, text, text) to authenticated;
revoke execute on function public.email_settings_secret() from public, anon, authenticated;
grant execute on function public.email_settings_secret() to service_role;
