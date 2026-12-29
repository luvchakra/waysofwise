-- 042: the totals the WonderApps portal shows for this site (the founder, 2026-12-28). Safe to run more than once.
-- * Totals only, India days, nothing about one account or a child. The portal's role reads the five views below,
--   new_members_by_source (040) and left_out_check. What was never recorded is left out or null, never 0; a day without a row had none.
-- * counted_members says who counts, once, for these views and for GET /api/stats (site_stats, first in 032).
-- * Its login and password are set straight in the database, never here.
alter role wonderapps_dashboard set default_transaction_read_only = on;
alter role wonderapps_dashboard set statement_timeout = '8s';
alter role wonderapps_dashboard connection limit 5;

-- These three answer for whichever account the session claims to be, and a database login can claim any. Only the site's roles use them.
revoke execute on function public.my_account(), public.is_member(), public.is_admin() from public;
grant execute on function public.my_account(), public.is_member(), public.is_admin() to anon, authenticated, service_role;

-- Our own addresses to leave out, as LIKE patterns in lower case, so a later "+something" account is left out too.
-- Filled in straight in the database, never in a file. Nobody but the owner can read it.
create table if not exists wonderapps_dashboard.own_addresses (pattern text primary key);
alter table wonderapps_dashboard.own_addresses enable row level security;  -- no policies on purpose
revoke all on wonderapps_dashboard.own_addresses from public, anon, authenticated, wonderapps_dashboard;

-- ---------- who counts (the rules are explained in 040) ----------
-- left_out: one row per account that is an admin, has an address that can't be real, or is our own (the same names in all of
-- WonderApps' apps). It holds ids, so the portal's role can't read it. Every view starts from the accounts not in it.
create or replace view wonderapps_dashboard.left_out as
  select x.id, x.kind from (
    select u.id::text as id, case
      when coalesce(p.is_admin, false) or exists (select 1 from public.admin_emails a where lower(a.email) = lower(u.email)) then 'admin'
      when u.email ~* '(@|\.)example\.(com|org|net)$|(@|\.)(example|test|invalid|localhost)$' then 'test address'
      when exists (select 1 from wonderapps_dashboard.own_addresses o where lower(u.email) like o.pattern) then 'own address'
      when exists (select 1 from wonderapps_dashboard.excluded_accounts e where e.account_id = u.id::text) then 'on the list' end as kind
    from auth.users u left join public.profiles p on p.id = u.id) x
  where x.kind is not null;
revoke all on wonderapps_dashboard.left_out from public, anon, authenticated, wonderapps_dashboard;

create or replace view wonderapps_dashboard.counted_members as
  select p.id, lower(u.email) as email, (u.email_confirmed_at at time zone 'Asia/Kolkata')::date as joined
  from public.profiles p join auth.users u on u.id = p.id
  where u.email_confirmed_at is not null and not exists (select 1 from wonderapps_dashboard.left_out x where x.id = p.id::text);
revoke all on wonderapps_dashboard.counted_members from public, anon, authenticated, wonderapps_dashboard;

-- One row per counted member and episode. Minutes are the furthest point reached, so an estimate.
create or replace view wonderapps_dashboard.counted_watching as
  select w.user_id, (w.first_watched_at at time zone 'Asia/Kolkata')::date as started, w.completed,
    case when w.completed then coalesce(w.duration_s, w.position_s) else w.position_s end / 60 as minutes,
    case when w.episode_id ~ '^ep' then 'whisker' when w.episode_id ~ '^wos' then 'superstitions' when w.episode_id ~ '^sci' then 'science'
      when w.episode_id ~ '^eng' then 'english' when w.episode_id ~ '^cmp' then 'computers' when w.episode_id ~ '^num' then 'numbers'
      when w.episode_id ~ '^mon' then 'money' else 'vedas' end as series
  from public.watch_progress w join wonderapps_dashboard.counted_members m on m.id = w.user_id;
revoke all on wonderapps_dashboard.counted_watching from public, anon, authenticated, wonderapps_dashboard;

-- ---------- what the portal reads ----------
create or replace view wonderapps_dashboard.new_members_by_source as
  select m.joined as day, coalesce(s.source, 'unknown') as source, coalesce(s.medium, '') as medium,
    coalesce(s.campaign, '') as campaign, coalesce(s.landing, '') as landing, count(*)::integer as members
  from wonderapps_dashboard.counted_members m left join public.member_sources s on s.user_id = m.id
  group by 1, 2, 3, 4, 5;

-- Not here, because no day is recorded for them: episodes finished and minutes watched (see totals_now)
create or replace view wonderapps_dashboard.daily_totals as
  select m.joined as day, 'signups'::text as metric, ''::text as series, count(*)::numeric as value
    from wonderapps_dashboard.counted_members m group by 1
  union all
  select w.started, 'episodes_started', w.series, count(*) from wonderapps_dashboard.counted_watching w group by 1, 3
  union all
  select a.day, k.metric, '', sum(k.n)
    from public.activity_days a join wonderapps_dashboard.counted_members m on m.id = a.user_id
    cross join lateral (values ('plays', a.plays), ('plays_hindi', a.hi_plays), ('plays_audio', a.audio_plays)) k(metric, n)
    where k.n > 0 group by 1, 2
  union all
  select (o.opened_at at time zone 'Asia/Kolkata')::date, 'shared_links_opened', '', count(*)
    from public.share_opens o join wonderapps_dashboard.counted_members r on r.id = o.recipient_id
    join wonderapps_dashboard.counted_members s on s.id = o.sharer_id group by 1
  union all
  select (f.created_at at time zone 'Asia/Kolkata')::date, 'feedback', f.kind, count(*)
    from public.feedback f join wonderapps_dashboard.counted_members m on m.id = f.user_id group by 1, 3;

-- Active = watched something that day. Null before the first day this was recorded for anyone.
create or replace view wonderapps_dashboard.active_accounts as
  with a as (select x.user_id, x.day from public.activity_days x join wonderapps_dashboard.counted_members m on m.id = x.user_id),
  f as (select min(x.day) as first_day from public.activity_days x),
  g as (select (now() at time zone 'Asia/Kolkata')::date - i as day from generate_series(0, 199) i)
  select g.day,
    case when g.day >= f.first_day then (select count(*) from a where a.day = g.day) end::integer as d1,
    case when g.day >= f.first_day then (select count(distinct a.user_id) from a where a.day > g.day - 7 and a.day <= g.day) end::integer as d7,
    case when g.day >= f.first_day then (select count(distinct a.user_id) from a where a.day > g.day - 30 and a.day <= g.day) end::integer as d30
  from g, f;

-- Not here, because the episode lists are files and not in the database: episodes live (GET /api/stats has them)
create or replace view wonderapps_dashboard.totals_now as
  select 'accounts'::text as metric, ''::text as label, count(*)::numeric as value from wonderapps_dashboard.counted_members
  union all
  select 'plan', x.label, count(*) from (
    select case when p.membership_status = 'active' and (p.member_until is null or p.member_until > now()) then coalesce(p.membership_plan, 'member')
      else coalesce((select t.name from public.invites i join public.tiers t on t.id = i.tier_id
        where lower(i.email) = m.email and i.revoked_at is null and (i.access_until is null or i.access_until > now()) and t.enabled), 'free') end as label
    from wonderapps_dashboard.counted_members m join public.profiles p on p.id = m.id) x group by 2
  union all
  select k.metric, w.series, sum(k.n) from wonderapps_dashboard.counted_watching w
    cross join lateral (values ('episodes_started', 1::numeric), ('episodes_finished', w.completed::integer::numeric), ('watch_minutes', w.minutes::numeric)) k(metric, n) group by 1, 2
  union all
  select 'open_feedback', '', count(*) from public.feedback f join wonderapps_dashboard.counted_members m on m.id = f.user_id where f.status in ('new', 'planned')
  union all
  select 'site_errors_7d', '', count(*) from public.site_errors e where e.last_at > now() - interval '7 days';

-- Monday weeks. Week 0 is the week of joining. Only weeks recorded from their first day are listed; the current week is still filling.
create or replace view wonderapps_dashboard.weekly_retention as
  with t as (select date_trunc('week', now() at time zone 'Asia/Kolkata')::date as this_week, (select min(x.day) from public.activity_days x) as first_day),
  m as (select c.id, date_trunc('week', c.joined::timestamp)::date as cohort from wonderapps_dashboard.counted_members c),
  s as (select m.cohort, count(*)::integer as size from m, t where m.cohort > t.this_week - 56 group by 1)
  select s.cohort, w.week, (select count(distinct a.user_id) from public.activity_days a join m on m.id = a.user_id
      where m.cohort = s.cohort and a.day >= s.cohort + 7 * w.week and a.day < s.cohort + 7 * w.week + 7)::integer as active, s.size
  from s cross join t cross join generate_series(0, 7) w(week)
  where s.cohort + 7 * w.week <= t.this_week and s.cohort + 7 * w.week >= t.first_day;

-- Accounts by the day they joined. Steps 2 to 4 are each counted out of step 1; "came back" is watching on a later day than joining.
create or replace view wonderapps_dashboard.signup_steps as
  select m.joined as day, k.step, k.label, count(*) filter (where k.done)::numeric as value
  from wonderapps_dashboard.counted_members m cross join lateral (values
    (1, 'Signed up', true),
    (2, 'Started an episode', exists (select 1 from wonderapps_dashboard.counted_watching w where w.user_id = m.id)),
    (3, 'Finished an episode', exists (select 1 from wonderapps_dashboard.counted_watching w where w.user_id = m.id and w.completed)),
    (4, 'Came back another day', exists (select 1 from public.activity_days a where a.user_id = m.id and a.day > m.joined))) k(step, label, done)
  group by 1, 2, 3;

revoke all on wonderapps_dashboard.new_members_by_source, wonderapps_dashboard.daily_totals, wonderapps_dashboard.active_accounts,
  wonderapps_dashboard.totals_now, wonderapps_dashboard.weekly_retention, wonderapps_dashboard.signup_steps from public, anon, authenticated;
grant select on wonderapps_dashboard.new_members_by_source, wonderapps_dashboard.daily_totals, wonderapps_dashboard.active_accounts,
  wonderapps_dashboard.totals_now, wonderapps_dashboard.weekly_retention, wonderapps_dashboard.signup_steps to wonderapps_dashboard;

-- The portal says "Includes test accounts" unless this is there and empty: it names tables the portal's role reads directly with no
-- account left out. Ours reads finished views only.
create or replace view wonderapps_dashboard.left_out_check as
  select format('%I.%I', n.nspname, c.relname) as table_name
  from pg_catalog.pg_policy p join pg_catalog.pg_class c on c.oid = p.polrelid join pg_catalog.pg_namespace n on n.oid = c.relnamespace
  where p.polname = 'wonderapps_dashboard_read' and pg_catalog.pg_get_expr(p.polqual, p.polrelid) = 'true'
    and coalesce(pg_catalog.obj_description(p.oid, 'pg_policy'), '') <> 'no accounts here';
revoke all on wonderapps_dashboard.left_out_check from public, anon, authenticated;
grant select on wonderapps_dashboard.left_out_check to wonderapps_dashboard;

-- ---------- GET /api/stats: as in 032, now with the same people ----------
create or replace function public.site_stats() returns jsonb
language sql stable security definer set search_path = '' as $$
  with t as (select (now() at time zone 'Asia/Kolkata')::date today),
  p as (select m.id, m.joined d from wonderapps_dashboard.counted_members m),
  a as (select x.user_id, x.day, x.plays from public.activity_days x join p on p.id = x.user_id),
  -- first day recorded, for anyone
  f as (select (select min((u.email_confirmed_at at time zone 'Asia/Kolkata')::date) from auth.users u) acc,
               (select min(x.day) from public.activity_days x) act,
               (select min(x.day) from public.activity_days x where x.plays > 0) pl),
  -- the larger of the two, so a viewer who deleted their progress can't make the total smaller than a week
  n as (select greatest((select coalesce(sum(w.plays), 0) from public.watch_progress w join p on p.id = w.user_id),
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
    'feedback', (select jsonb_build_object('received', count(*), 'open', count(*) filter (where b.status in ('new', 'planned'))) from public.feedback b join p on p.id = b.user_id),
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
