-- The Ways of the Wise: text-to-speech (dubbing) settings, edited on the admin page (Voices tab).
-- * voice_settings: one row. The provider and the Vault id of its API key. No policies, so the site cannot read it.
-- * The key lives in Supabase Vault (encrypted at rest) and is never shown again on the page.
-- * admin_voice_settings() tells admins whether a key is saved. admin_save_voice_key() saves or replaces it.
-- * admin_voice_key() hands the key to the server (/api/dub) only when called with an admin's sign-in.
-- Safe to run more than once.

create table if not exists public.voice_settings (
  id smallint primary key default 1 check (id = 1),
  provider text not null default 'sarvam' check (provider in ('sarvam')),
  secret_id uuid,
  updated_at timestamptz not null default now(),
  updated_by uuid references auth.users(id) on delete set null
);
alter table public.voice_settings enable row level security;  -- no policies on purpose
insert into public.voice_settings (id) values (1) on conflict do nothing;

create or replace function public.admin_voice_settings() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return (select jsonb_build_object('provider', s.provider, 'has_key', s.secret_id is not null, 'updated_at', s.updated_at)
    from public.voice_settings s where s.id = 1);
end $$;

create or replace function public.admin_save_voice_key(api_key text) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare sid uuid; k text := btrim(coalesce(api_key, ''));
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  if k = '' or char_length(k) > 300 or k !~ '^[A-Za-z0-9_\-\.]+$' then raise exception 'that does not look like an API key' using errcode = '22023'; end if;
  select s.secret_id into sid from public.voice_settings s where s.id = 1;
  if sid is null then sid := vault.create_secret(k, 'waysofwise_tts_key', 'Sarvam API key for Hindi and other dubs');
  else perform vault.update_secret(sid, k); end if;
  update public.voice_settings s set secret_id = sid, updated_at = now(), updated_by = auth.uid() where s.id = 1;
  return public.admin_voice_settings();
end $$;

create or replace function public.admin_voice_key() returns text
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return (select d.decrypted_secret from public.voice_settings s join vault.decrypted_secrets d on d.id = s.secret_id where s.id = 1);
end $$;

revoke execute on function public.admin_voice_settings(), public.admin_save_voice_key(text), public.admin_voice_key() from public, anon;
grant execute on function public.admin_voice_settings(), public.admin_save_voice_key(text), public.admin_voice_key() to authenticated;
