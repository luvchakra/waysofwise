-- Worker access for Claude: lets Claude's cloud sessions run media jobs (make dub lines with the saved Sarvam key,
-- get short-lived R2 links to upload or fetch media) without an admin's browser.
-- * Only a SHA-256 hash of the worker token is stored. Claude sets it (for example through the Supabase
--   connector), keeps the token in its own session, and can rotate it any time; nothing else can read it back.
-- * The founder can see whether it is on, and turn it off, in Admin > Voices (admin_worker_status / admin_worker_off).
-- * worker_ok() and worker_voice_key() are callable by the server with the public key; both answer only when
--   given the token itself.
-- Safe to run more than once.

create table if not exists public.worker_access (
  id smallint primary key default 1 check (id = 1),
  token_hash text,
  updated_at timestamptz not null default now()
);
alter table public.worker_access enable row level security;  -- no policies on purpose
insert into public.worker_access (id) values (1) on conflict do nothing;

create or replace function public.worker_ok(p_token text) returns boolean
language sql stable security definer set search_path = '' as $$
  select coalesce(length(p_token) >= 32, false) and exists (
    select 1 from public.worker_access w
    where w.id = 1 and w.token_hash is not null
      and w.token_hash = encode(extensions.digest(convert_to(p_token, 'UTF8'), 'sha256'), 'hex'));
$$;

create or replace function public.worker_voice_key(p_token text) returns text
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.worker_ok(p_token) then raise exception 'not allowed' using errcode = '42501'; end if;
  return (select d.decrypted_secret from public.voice_settings s join vault.decrypted_secrets d on d.id = s.secret_id where s.id = 1);
end $$;

create or replace function public.admin_worker_status() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return (select jsonb_build_object('on', w.token_hash is not null, 'updated_at', w.updated_at) from public.worker_access w where w.id = 1);
end $$;

create or replace function public.admin_worker_off() returns void
language plpgsql volatile security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  update public.worker_access set token_hash = null, updated_at = now() where id = 1;
end $$;

revoke execute on function public.worker_ok(text), public.worker_voice_key(text), public.admin_worker_status(), public.admin_worker_off() from public;
grant execute on function public.worker_ok(text), public.worker_voice_key(text) to anon, authenticated;
grant execute on function public.admin_worker_status(), public.admin_worker_off() to authenticated;
