-- 043: the list of accounts the WonderApps portal shows its owner (the founder, 2026-12-29). Safe to run more than once.
-- * One row per grown-up's account, the same accounts as the totals (counted_members in 042). Read live; the portal keeps no copy.
-- * Never here: passwords, codes, links, IP addresses, what someone wrote, or anything about a child, such as which stories were watched.
--   Not stored is null, or no label in details.
-- * Name and email are null for an account that joined with Google only: Google's rules allow only the uses /privacy names, and it
--   doesn't name this one. Don't fill them in before /privacy says so and those members have agreed.
-- * Only the portal's role may read it.
create or replace view wonderapps_dashboard.users_list as
  select m.id::text as id, case when i.by_email then nullif(btrim(p.display_name), '') end as name, case when i.by_email then u.email::text end as email, u.email_confirmed_at as joined_at,
    greatest(w.last_at, u.last_sign_in_at) as last_seen_at, i.methods as sign_in_method, coalesce(s.source, 'unknown') as source, x.plan,
    case when u.banned_until > now() then 'blocked' else 'active' end as status,
    jsonb_strip_nulls(jsonb_build_object(
      'Email confirmed', 'Yes', 'Story language', l.lang,
      'Episodes started', coalesce(w.started, 0), 'Episodes finished', coalesce(w.finished, 0), 'Minutes watched (estimate)', coalesce(w.minutes, 0),
      'Days active', (select count(*) from public.activity_days a where a.user_id = m.id),
      'Episodes shared', (select count(*) from public.shares h where h.user_id = m.id),
      'Feedback sent', (select count(*) from public.feedback f where f.user_id = m.id),
      'Came by', nullif(s.medium, ''), 'Campaign', nullif(s.campaign, ''), 'First page', nullif(s.landing, ''),
      'Access until', to_char(x.until at time zone 'Asia/Kolkata', 'YYYY-MM-DD'))) as details
  from wonderapps_dashboard.counted_members m join public.profiles p on p.id = m.id join auth.users u on u.id = m.id
  left join public.member_sources s on s.user_id = m.id
  left join lateral (select string_agg(distinct initcap(d.provider), ' and ') as methods, bool_or(d.provider = 'email') as by_email from auth.identities d where d.user_id = m.id) i on true
  left join lateral (select max(y.last_watched_at) as last_at, count(*) as started, count(*) filter (where y.completed) as finished,
      round(sum(case when y.completed then coalesce(y.duration_s, y.position_s) else y.position_s end) / 60)::integer as minutes
    from public.watch_progress y where y.user_id = m.id) w on true
  left join lateral (select case y.lang when 'en' then 'English' when 'hi' then 'Hindi' else y.lang end as lang from public.watch_progress y
    where y.user_id = m.id and y.lang is not null order by y.last_watched_at desc limit 1) l on true
  left join lateral (select t.name, v.access_until from public.invites v join public.tiers t on t.id = v.tier_id
    where lower(v.email) = m.email and v.revoked_at is null and (v.access_until is null or v.access_until > now()) and t.enabled limit 1) v on true
  cross join lateral (select p.membership_status = 'active' and (p.member_until is null or p.member_until > now()) as paid) k
  cross join lateral (select case when k.paid then coalesce(p.membership_plan, 'member') else coalesce(v.name, 'free') end as plan,
    case when k.paid then p.member_until else v.access_until end as until) x
  where not exists (select 1 from wonderapps_dashboard.left_out o where o.id = m.id::text);
revoke all on wonderapps_dashboard.users_list from public, anon, authenticated, service_role;
grant select on wonderapps_dashboard.users_list to wonderapps_dashboard;
