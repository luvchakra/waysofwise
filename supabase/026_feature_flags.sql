-- The Ways of the Wise: feature flags (admin page, Settings tab). Safe to run more than once.
-- An episode in any series list (episodes.json, sci.json, ...) can carry "flag": "<key>". While that flag is off,
-- the episode is shown and played only for platform admins (is_admin): the browsing pages leave it out for everyone
-- else and /api/video refuses its links. Switching the flag on in the admin page shows it to every viewer at once.
-- * feature_flags: one row per flag. A flag that the episode lists use but that has no row here counts as OFF,
--   so a new flag is hidden until an admin switches it on. No policies: read only through the functions below.
create table if not exists public.feature_flags (
  key text primary key check (key ~ '^[a-z0-9][a-z0-9-]{1,40}$'),
  label text not null default '',
  enabled boolean not null default false,
  updated_at timestamptz not null default now(),
  updated_by uuid references auth.users(id) on delete set null
);
alter table public.feature_flags enable row level security;  -- no policies on purpose

insert into public.feature_flags (key, label) values
  ('sci-season1', 'The Ways of Science, Season 1, Episodes 2 to 10')
on conflict (key) do nothing;

-- {"<key>": true|false, ...} for every viewer, signed in or not (nothing secret: the names and whether they're on)
create or replace function public.feature_flags() returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_object_agg(f.key, f.enabled), '{}'::jsonb) from public.feature_flags f
$$;

-- the admin page's list: [{key, label, enabled, updated_at}]
create or replace function public.admin_feature_flags() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('key', f.key, 'label', f.label, 'enabled', f.enabled, 'updated_at', f.updated_at) order by f.key)
    from public.feature_flags f), '[]'::jsonb);
end $$;

-- switch a flag on or off (makes the row when the episode lists name a flag the table doesn't have yet)
create or replace function public.admin_set_feature_flag(flag text, enabled boolean, label text default null) returns jsonb
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  if flag is null or flag !~ '^[a-z0-9][a-z0-9-]{1,40}$' then raise exception 'bad flag name' using errcode = '22023'; end if;
  insert into public.feature_flags as f (key, label, enabled, updated_at, updated_by)
    values (admin_set_feature_flag.flag, coalesce(left(admin_set_feature_flag.label, 120), ''), coalesce(admin_set_feature_flag.enabled, false), now(), auth.uid())
  on conflict (key) do update set enabled = coalesce(excluded.enabled, false), updated_at = now(), updated_by = auth.uid(),
    label = case when admin_set_feature_flag.label is null or admin_set_feature_flag.label = '' then f.label else excluded.label end;
  return public.admin_feature_flags();
end $$;

revoke execute on function public.feature_flags(), public.admin_feature_flags(), public.admin_set_feature_flag(text, boolean, text) from public;
grant execute on function public.feature_flags() to anon, authenticated;
revoke execute on function public.admin_feature_flags(), public.admin_set_feature_flag(text, boolean, text) from anon;
grant execute on function public.admin_feature_flags(), public.admin_set_feature_flag(text, boolean, text) to authenticated;
