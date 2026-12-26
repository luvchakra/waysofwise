-- The Ways of the Wise: the counts behind GET /api/stats (the WonderApps dashboard). Safe to run more than once.
-- * Numbers only: no names, emails, ids or feedback text. Admins are left out, as in Admin -> Usage (028).
-- * Days are India days, today included. null means "was not recorded", never "none": each daily count starts on the
--   first day that thing was recorded for anyone.
-- * An "episode watched" is one play, as in Admin -> Usage (a second viewing counts again). Plays from before
--   activity_days existed have no day, so a period that reaches back before the first counted day gives the all-time total.
-- * Only the stats Edge Function may call this, after it has checked the caller's signature.
create or replace function public.site_stats() returns jsonb
language sql stable security definer set search_path = '' as $$
  with t as (select (now() at time zone 'Asia/Kolkata')::date today),
  p as (select (x.created_at at time zone 'Asia/Kolkata')::date d from public.profiles x where not x.is_admin),
  a as (select x.user_id, x.day, x.plays from public.activity_days x where not public.usage_is_admin(x.user_id)),
  -- first day recorded, for anyone
  f as (select (select min((x.created_at at time zone 'Asia/Kolkata')::date) from public.profiles x) acc,
               (select min(x.day) from public.activity_days x) act,
               (select min(x.day) from public.activity_days x where x.plays > 0) pl),
  -- the larger of the two, so a viewer who deleted their progress can't make the total smaller than a week
  n as (select greatest((select coalesce(sum(w.plays), 0) from public.watch_progress w where not public.usage_is_admin(w.user_id)),
                        (select coalesce(sum(a.plays), 0) from a))::bigint total)
  select jsonb_build_object(
    'accounts', jsonb_build_object(
      'total', (select count(*) from p),
      'new7d', (select count(*) from p where p.d > t.today - 7),
      'new30d', (select count(*) from p where p.d > t.today - 30)),
    'activeViewers', jsonb_build_object(
      'd7', (select count(distinct a.user_id) from a where a.day > t.today - 7),
      'd30', (select count(distinct a.user_id) from a where a.day > t.today - 30)),
    'episodesWatched', jsonb_build_object(
      'total', n.total,
      'last7d', case when f.pl > t.today - 7 then n.total else (select coalesce(sum(a.plays), 0) from a where a.day > t.today - 7) end,
      'last30d', case when f.pl > t.today - 30 then n.total else (select coalesce(sum(a.plays), 0) from a where a.day > t.today - 30) end),
    'feedback', (select jsonb_build_object('received', count(*), 'open', count(*) filter (where b.status in ('new', 'planned'))) from public.feedback b),
    'daily', (select jsonb_agg(jsonb_build_object('day', to_char(g.d, 'YYYY-MM-DD'),
        'newAccounts', case when g.d >= f.acc then (select count(*) from p where p.d = g.d) end,
        'activeViewers', case when g.d >= f.act then (select count(*) from a where a.day = g.d) end,
        'episodesWatched', case when g.d >= f.pl then (select coalesce(sum(a.plays), 0) from a where a.day = g.d) end) order by g.d)
      from (select t.today - i d from generate_series(0, 89) i) g))
  from t, f, n
$$;
revoke execute on function public.site_stats() from public, anon, authenticated;
grant execute on function public.site_stats() to service_role;
notify pgrst, 'reload schema';
