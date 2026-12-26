-- 033: two-step sign-in for admins (WISE-21). Safe to run more than once.
-- Supabase keeps the authenticator app itself (auth.mfa_factors). This file makes it count:
-- * is_admin(), which every admin function, the API and send-email ask, also wants the second step once the admin has switched
--   it on. An admin who hasn't switched it on works as before, so nobody is locked out by this file.
-- * recovery codes: 8 one-time codes, only their hashes kept. Using one switches two-step sign-in off, so a lost phone
--   never locks an admin out. Last resort, by the project owner: delete the person's rows in auth.mfa_factors (docs/rules/ops.md).
create table if not exists public.admin_recovery_codes (
  user_id uuid not null references auth.users(id) on delete cascade,
  code_hash text not null,
  made_at timestamptz not null default now(),
  primary key (user_id, code_hash)
);
alter table public.admin_recovery_codes enable row level security;  -- no policies: only the functions below touch it
revoke all on public.admin_recovery_codes from anon, authenticated;

-- true unless this person has an authenticator app and this sign-in hasn't used it yet
create or replace function public.second_step_ok() returns boolean
language sql stable security definer set search_path = '' as $$
  select coalesce(nullif(current_setting('request.jwt.claims', true), '')::jsonb ->> 'aal', '') = 'aal2'
    or not exists (select 1 from auth.mfa_factors f where f.user_id = auth.uid() and f.status = 'verified')
$$;

create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = '' as $$
  select coalesce((select p.is_admin from public.profiles p where p.id = auth.uid()), false) and public.second_step_ok()
$$;

-- what the admin page needs to know: {admin, on, ok, codes}
create or replace function public.my_second_step() returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('admin', coalesce((select p.is_admin from public.profiles p where p.id = auth.uid()), false),
    'on', exists (select 1 from auth.mfa_factors f where f.user_id = auth.uid() and f.status = 'verified'),
    'ok', public.second_step_ok(),
    'codes', (select count(*) from public.admin_recovery_codes c where c.user_id = auth.uid()))
$$;

-- 8 new codes, shown once; the old ones stop working
create or replace function public.admin_new_recovery_codes() returns jsonb
language plpgsql security definer set search_path = '' as $$
declare codes text[] := '{}'; c text;
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  delete from public.admin_recovery_codes r where r.user_id = auth.uid();
  for i in 1..8 loop
    c := encode(extensions.gen_random_bytes(8), 'hex');
    insert into public.admin_recovery_codes (user_id, code_hash) values (auth.uid(), encode(extensions.digest(c, 'sha256'), 'hex'));
    codes := codes || regexp_replace(c, '(.{4})(.{4})(.{4})(.{4})', '\1-\2-\3-\4');
  end loop;
  return to_jsonb(codes);
end $$;

-- a right code switches two-step sign-in off for this admin and uses up all their codes; a wrong one answers false
create or replace function public.use_recovery_code(code text) returns boolean
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); h text := encode(extensions.digest(regexp_replace(lower(coalesce(code, '')), '[^0-9a-f]', '', 'g'), 'sha256'), 'hex');
begin
  if uid is null or not exists (select 1 from public.profiles p where p.id = uid and p.is_admin) then raise exception 'admins only' using errcode = '42501'; end if;
  if not exists (select 1 from public.admin_recovery_codes r where r.user_id = uid and r.code_hash = h) then return false; end if;
  delete from public.admin_recovery_codes r where r.user_id = uid;
  delete from auth.mfa_factors f where f.user_id = uid;
  return true;
end $$;

revoke execute on function public.second_step_ok() from public, anon, authenticated;
revoke execute on function public.my_second_step(), public.admin_new_recovery_codes(), public.use_recovery_code(text) from public, anon;
grant execute on function public.my_second_step(), public.admin_new_recovery_codes(), public.use_recovery_code(text) to authenticated;
