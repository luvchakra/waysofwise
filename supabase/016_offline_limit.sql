-- The Ways of the Wise: "Watch offline" limit (offline.js). Safe to run more than once.
-- * app_settings: one row of site-wide settings edited on the admin page. offline_max = how many episodes one
--   account may keep for offline at a time, across all its devices (default 3; 0 switches the feature off).
--   No policies: the site reads it only through the functions below.
-- * offline_saves: which episodes each account keeps offline, on which device (a random id made by that browser).
--   offline_claim() is asked before a save starts and refuses past the limit. A row whose device hasn't checked in
--   for 30 days (lost phone, cleared browser) stops counting: offline.js won't play a copy that old either.
create table if not exists public.app_settings (
  id smallint primary key default 1 check (id = 1),
  offline_max int not null default 3 check (offline_max between 0 and 50),
  updated_at timestamptz not null default now(),
  updated_by uuid references auth.users(id) on delete set null
);
alter table public.app_settings enable row level security;  -- no policies on purpose
insert into public.app_settings (id) values (1) on conflict do nothing;

create table if not exists public.offline_saves (
  user_id uuid not null references auth.users(id) on delete cascade,
  device text not null check (device ~ '^[a-z0-9-]{8,64}$'),
  episode text not null check (episode ~ '^[a-z0-9]{2,12}$'),
  lang text not null default 'en' check (lang ~ '^[a-z]{2}$'),
  saved_at timestamptz not null default now(),
  seen_at timestamptz not null default now(),
  primary key (user_id, device, episode, lang)
);
alter table public.offline_saves enable row level security;  -- no policies: only the functions below touch it

create or replace function public.offline_max() returns int
language sql stable security definer set search_path = '' as $$
  select coalesce((select s.offline_max from public.app_settings s where s.id = 1), 3)
$$;

-- what this account keeps offline (rows still counting), plus the limit
create or replace function public.offline_state(dev text default null) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare uid uuid := auth.uid();
begin
  if uid is null then raise exception 'sign in first' using errcode = '42501'; end if;
  return jsonb_build_object('max', public.offline_max(),
    'used', (select count(*) from public.offline_saves o where o.user_id = uid and o.seen_at > now() - interval '30 days'),
    'here', coalesce((select jsonb_agg(o.episode || ':' || o.lang) from public.offline_saves o where o.user_id = uid and o.device = dev and o.seen_at > now() - interval '30 days'), '[]'::jsonb),
    'elsewhere', (select count(*) from public.offline_saves o where o.user_id = uid and o.device is distinct from dev and o.seen_at > now() - interval '30 days'));
end $$;

-- ask before saving: {ok, max, used} or {ok: false, reason: 'full' | 'off', max, used}
create or replace function public.offline_claim(dev text, episode text, lang text default 'en') returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); m int := public.offline_max(); n int;
begin
  if uid is null then raise exception 'sign in first' using errcode = '42501'; end if;
  perform pg_advisory_xact_lock(hashtext(uid::text));
  delete from public.offline_saves o where o.user_id = uid and o.seen_at <= now() - interval '30 days';
  if exists (select 1 from public.offline_saves o where o.user_id = uid and o.device = dev and o.episode = offline_claim.episode and o.lang = coalesce(offline_claim.lang, 'en')) then
    update public.offline_saves o set seen_at = now() where o.user_id = uid and o.device = dev and o.episode = offline_claim.episode and o.lang = coalesce(offline_claim.lang, 'en');
    return jsonb_build_object('ok', true, 'max', m, 'used', (select count(*) from public.offline_saves o where o.user_id = uid));
  end if;
  select count(*) into n from public.offline_saves o where o.user_id = uid;
  if m <= 0 then return jsonb_build_object('ok', false, 'reason', 'off', 'max', m, 'used', n); end if;
  if n >= m then return jsonb_build_object('ok', false, 'reason', 'full', 'max', m, 'used', n); end if;
  insert into public.offline_saves (user_id, device, episode, lang) values (uid, dev, offline_claim.episode, coalesce(offline_claim.lang, 'en'));
  return jsonb_build_object('ok', true, 'max', m, 'used', n + 1);
end $$;

-- a copy removed on this device (or every copy on it when keys is null)
create or replace function public.offline_release(dev text, keys text[] default null) returns void
language sql security definer set search_path = '' as $$
  delete from public.offline_saves o where o.user_id = auth.uid() and o.device = dev and (keys is null or (o.episode || ':' || o.lang) = any(keys))
$$;

-- this device still holds these copies: keep them counting; rows for copies it no longer has are dropped.
-- Answers offline_state() so the device learns which of its copies the server still counts.
create or replace function public.offline_sync(dev text, keys text[]) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid();
begin
  if uid is null then raise exception 'sign in first' using errcode = '42501'; end if;
  delete from public.offline_saves o where o.user_id = uid and o.device = dev and not ((o.episode || ':' || o.lang) = any(coalesce(keys, '{}')));
  update public.offline_saves o set seen_at = now() where o.user_id = uid and o.device = dev;
  return public.offline_state(dev);
end $$;

-- free the places held by the account's other devices (a lost or reset phone). Their copies are deleted the next
-- time those devices go online.
create or replace function public.offline_release_others(dev text) returns jsonb
language plpgsql security definer set search_path = '' as $$
begin
  if auth.uid() is null then raise exception 'sign in first' using errcode = '42501'; end if;
  delete from public.offline_saves o where o.user_id = auth.uid() and o.device is distinct from dev;
  return public.offline_state(dev);
end $$;

create or replace function public.admin_app_settings() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return (select jsonb_build_object('offline_max', s.offline_max, 'updated_at', s.updated_at,
    'offline_in_use', (select count(*) from public.offline_saves o where o.seen_at > now() - interval '30 days'),
    'offline_viewers', (select count(distinct o.user_id) from public.offline_saves o where o.seen_at > now() - interval '30 days'))
    from public.app_settings s where s.id = 1);
end $$;

create or replace function public.admin_set_offline_max(n int) returns jsonb
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  if n is null or n < 0 or n > 50 then raise exception 'choose 0 to 50' using errcode = '22023'; end if;
  update public.app_settings s set offline_max = n, updated_at = now(), updated_by = auth.uid() where s.id = 1;
  return public.admin_app_settings();
end $$;

revoke execute on function public.offline_max(), public.offline_state(text), public.offline_claim(text, text, text), public.offline_release(text, text[]),
  public.offline_sync(text, text[]), public.offline_release_others(text), public.admin_app_settings(), public.admin_set_offline_max(int) from public, anon;
grant execute on function public.offline_max(), public.offline_state(text), public.offline_claim(text, text, text), public.offline_release(text, text[]),
  public.offline_sync(text, text[]), public.offline_release_others(text), public.admin_app_settings(), public.admin_set_offline_max(int) to authenticated;
