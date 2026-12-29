-- The Ways of the Wise: leave admins out of Admin -> Usage (and its Planning numbers). Safe to run more than once.
-- The founder 2026-12-19: "in this analysis, don't include activities from admin emails".
-- An admin is a profile with is_admin = true (the same rule as public.is_admin()). Every table the two reports read
-- (watch_progress, activity_days, shares, share_opens, profiles, entitlements, auth.users, auth.identities) is read
-- through a filter that drops rows belonging to an admin, so viewers, minutes, plays, finished episodes, new accounts,
-- shares, the daily chart, top episodes, series, funnel, cohorts, drop-off and account counts all count non-admins only.
-- Pilot activity lists only active invites (revoked or ended ones drop off), matching the active pilots count.
-- Top episodes is the top 10 (was 15). Definitions are copied from 022_num_series.sql with 'mon' (024) kept.

create or replace function public.usage_is_admin(uid uuid) returns boolean
language sql stable security definer set search_path = '' as $$
  select coalesce((select p.is_admin from public.profiles p where p.id = uid), false)
$$;
revoke execute on function public.usage_is_admin(uuid) from public, anon, authenticated;

-- ---------- admin_usage (latest: 028_usage_without_admins.sql, admins left out): 'series' counts sci, eng, cmp, num and mon ids as their own series ----------
create or replace function public.admin_usage(days integer default 30) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare d integer := least(greatest(coalesce(days, 30), 1), 365); since timestamptz;
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  since := date_trunc('day', now()) - make_interval(days => d - 1);
  return jsonb_build_object(
    'days', d,
    'totals', (select jsonb_build_object(
        'accounts', (select count(*) from (select * from public.profiles where not public.usage_is_admin(id)) profiles),
        'new_accounts', (select count(*) from (select * from public.profiles where not public.usage_is_admin(id)) profiles where created_at >= since),
        'viewers_7', (select count(distinct user_id) from (select * from public.watch_progress where not public.usage_is_admin(user_id)) watch_progress where last_watched_at >= now() - interval '7 days'),
        'viewers_30', (select count(distinct user_id) from (select * from public.watch_progress where not public.usage_is_admin(user_id)) watch_progress where last_watched_at >= now() - interval '30 days'),
        'viewers', (select count(distinct user_id) from (select * from public.watch_progress where not public.usage_is_admin(user_id)) watch_progress where last_watched_at >= since),
        'episodes_started', count(*), 'finished', count(*) filter (where w.completed),
        'plays', coalesce(sum(w.plays), 0),
        'minutes', coalesce(round(sum(case when w.completed then coalesce(w.duration_s, w.position_s) else w.position_s end) / 60), 0),
        'shares', (select coalesce(sum(times), 0) from (select * from public.shares where not public.usage_is_admin(user_id)) shares where last_shared_at >= since),
        'share_opens', (select count(*) from (select * from public.share_opens where not public.usage_is_admin(recipient_id) and not public.usage_is_admin(sharer_id)) share_opens where opened_at >= since),
        'pilots', (select count(*) from public.invites where revoked_at is null and (access_until is null or access_until > now()))
      ) from (select * from public.watch_progress where not public.usage_is_admin(user_id)) w where w.last_watched_at >= since),
    'daily', (select coalesce(jsonb_agg(jsonb_build_object('day', g.day::date,
        'viewers', (select count(distinct user_id) from (select * from public.watch_progress where not public.usage_is_admin(user_id)) w where w.last_watched_at >= g.day and w.last_watched_at < g.day + interval '1 day'),
        'episodes', (select count(*) from (select * from public.watch_progress where not public.usage_is_admin(user_id)) w where w.last_watched_at >= g.day and w.last_watched_at < g.day + interval '1 day'),
        'joined', (select count(*) from (select * from public.profiles where not public.usage_is_admin(id)) p where p.created_at >= g.day and p.created_at < g.day + interval '1 day')) order by g.day), '[]'::jsonb)
      from generate_series(since, date_trunc('day', now()), interval '1 day') g(day)),
    'episodes', (select coalesce(jsonb_agg(x order by (x->>'viewers')::int desc, (x->>'plays')::int desc), '[]'::jsonb) from (
        select jsonb_build_object('id', w.episode_id, 'viewers', count(*), 'plays', sum(w.plays), 'finished', count(*) filter (where w.completed),
          'minutes', round(sum(case when w.completed then coalesce(w.duration_s, w.position_s) else w.position_s end) / 60)) x
        from (select * from public.watch_progress where not public.usage_is_admin(user_id)) w where w.last_watched_at >= since group by w.episode_id
        order by count(*) desc, sum(w.plays) desc limit 10) t),
    'series', (select coalesce(jsonb_object_agg(s, jsonb_build_object('viewers', v, 'episodes', e, 'finished', f, 'minutes', m)), '{}'::jsonb) from (
        select case when w.episode_id ~ '^ep' then 'whisker' when w.episode_id ~ '^wos' then 'science' when w.episode_id ~ '^sci' then 'sci' when w.episode_id ~ '^eng' then 'eng' when w.episode_id ~ '^cmp' then 'comp' when w.episode_id ~ '^num' then 'num' when w.episode_id ~ '^mon' then 'mon' else 'vedas' end s,
          count(distinct w.user_id) v, count(*) e, count(*) filter (where w.completed) f,
          round(sum(case when w.completed then coalesce(w.duration_s, w.position_s) else w.position_s end) / 60) m
        from (select * from public.watch_progress where not public.usage_is_admin(user_id)) w where w.last_watched_at >= since group by 1) t),
    'shared', (select coalesce(jsonb_agg(jsonb_build_object('id', episode_id, 'times', t, 'opens', o) order by t desc), '[]'::jsonb) from (
        select s.episode_id, sum(s.times) t, (select count(*) from (select * from public.share_opens where not public.usage_is_admin(recipient_id) and not public.usage_is_admin(sharer_id)) o where o.episode_id = s.episode_id and o.opened_at >= since) o
        from (select * from public.shares where not public.usage_is_admin(user_id)) s where s.last_shared_at >= since group by s.episode_id order by sum(s.times) desc limit 10) t),
    'pilots', (select coalesce(jsonb_agg(jsonb_build_object('email', i.email, 'status',
          case when i.revoked_at is not null then 'revoked' when i.access_until is not null and i.access_until <= now() then 'expired'
               when u.email_confirmed_at is not null then 'joined' else 'invited' end,
          'last_seen', u.last_sign_in_at, 'last_watched', a.last_at, 'episodes', coalesce(a.eps, 0), 'finished', coalesce(a.fin, 0),
          'minutes', coalesce(a.mins, 0), 'plays', coalesce(a.plays, 0)) order by a.last_at desc nulls last, i.invited_at desc), '[]'::jsonb)
      from public.invites i
      left join (select * from auth.users where not public.usage_is_admin(id)) u on lower(u.email) = i.email
      left join lateral (select max(w.last_watched_at) last_at, count(*) eps, count(*) filter (where w.completed) fin, sum(w.plays) plays,
            round(sum(case when w.completed then coalesce(w.duration_s, w.position_s) else w.position_s end) / 60) mins
          from (select * from public.watch_progress where not public.usage_is_admin(user_id)) w where w.user_id = u.id) a on true
      -- only pilots whose invite is still active (revoked or ended invites drop off the list)
      where i.revoked_at is null and (i.access_until is null or i.access_until > now()))
  );
end $$;
revoke execute on function public.admin_usage(integer) from public, anon;
grant execute on function public.admin_usage(integer) to authenticated;

-- ---------- admin_planning (latest: 028_usage_without_admins.sql, admins left out): 'depth' counts sci, eng, cmp, num and mon ids as their own series ----------
create or replace function public.admin_planning(days integer default 30) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare d integer := least(greatest(coalesce(days, 30), 1), 365);
        today date := (now() at time zone 'Asia/Kolkata')::date; since date; since_ts timestamptz;
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  since := today - (d - 1);
  since_ts := since::timestamp at time zone 'Asia/Kolkata';
  return jsonb_build_object(
    'days', d, 'today', today,
    -- active viewers (India days)
    'active', jsonb_build_object(
      'dau', (select count(*) from (select * from public.activity_days where not public.usage_is_admin(user_id)) activity_days where day = today),
      'wau', (select count(distinct user_id) from (select * from public.activity_days where not public.usage_is_admin(user_id)) activity_days where day > today - 7),
      'mau', (select count(distinct user_id) from (select * from public.activity_days where not public.usage_is_admin(user_id)) activity_days where day > today - 30),
      'prev_wau', (select count(distinct user_id) from (select * from public.activity_days where not public.usage_is_admin(user_id)) activity_days where day > today - 14 and day <= today - 7),
      'avg_daily', (select round(coalesce(avg(c), 0), 1) from (select g::date dd, (select count(*) from (select * from public.activity_days where not public.usage_is_admin(user_id)) a where a.day = g::date) c
                      from generate_series(since, today, interval '1 day') g) t)),
    'daily', (select coalesce(jsonb_agg(jsonb_build_object('day', g::date,
        'active', (select count(*) from (select * from public.activity_days where not public.usage_is_admin(user_id)) a where a.day = g::date),
        'plays', (select coalesce(sum(plays), 0) from (select * from public.activity_days where not public.usage_is_admin(user_id)) a where a.day = g::date),
        'joined', (select count(*) from (select * from public.profiles where not public.usage_is_admin(id)) p where (p.created_at at time zone 'Asia/Kolkata')::date = g::date)) order by g), '[]'::jsonb)
      from generate_series(since, today, interval '1 day') g),
    -- growth: new accounts per week (Monday weeks, India time), last 12 weeks, with running total
    'weekly', (select coalesce(jsonb_agg(jsonb_build_object('week', w, 'joined', j, 'total', tot) order by w), '[]'::jsonb) from (
        select w, j, (select count(*) from (select * from public.profiles where not public.usage_is_admin(id)) p where (p.created_at at time zone 'Asia/Kolkata')::date < w + 7) tot from (
          select g::date w, (select count(*) from (select * from public.profiles where not public.usage_is_admin(id)) p where (p.created_at at time zone 'Asia/Kolkata')::date >= g::date
                               and (p.created_at at time zone 'Asia/Kolkata')::date < g::date + 7) j
          from generate_series(date_trunc('week', today) - interval '11 weeks', date_trunc('week', today), interval '1 week') g) t) t2),
    -- funnel for people who joined in the period
    'funnel', (select jsonb_build_object(
        'joined', count(*),
        'confirmed', count(*) filter (where u.email_confirmed_at is not null),
        'watched', count(*) filter (where s.eps > 0),
        'finished', count(*) filter (where s.fin > 0),
        'three', count(*) filter (where s.eps >= 3),
        'returned', count(*) filter (where s.dd >= 2),
        'shared', count(*) filter (where s.sh > 0))
      from (select * from public.profiles where not public.usage_is_admin(id)) p join (select * from auth.users where not public.usage_is_admin(id)) u on u.id = p.id
      left join lateral (select (select count(*) from (select * from public.watch_progress where not public.usage_is_admin(user_id)) w where w.user_id = p.id) eps,
                                (select count(*) from (select * from public.watch_progress where not public.usage_is_admin(user_id)) w where w.user_id = p.id and w.completed) fin,
                                (select count(*) from (select * from public.activity_days where not public.usage_is_admin(user_id)) a where a.user_id = p.id) dd,
                                (select count(*) from (select * from public.shares where not public.usage_is_admin(user_id)) x where x.user_id = p.id) sh) s on true
      where p.created_at >= since_ts),
    -- weekly sign-up groups: share of each group that watched in week 0..4 after joining
    'cohorts', (select coalesce(jsonb_agg(c order by c->>'week' desc), '[]'::jsonb) from (
        select jsonb_build_object('week', wk, 'size', count(*),
          'w', jsonb_build_array(
            count(*) filter (where exists (select 1 from (select * from public.activity_days where not public.usage_is_admin(user_id)) a where a.user_id = x.id and a.day >= x.jd and a.day < x.jd + 7)),
            count(*) filter (where x.jd + 7 <= today and exists (select 1 from (select * from public.activity_days where not public.usage_is_admin(user_id)) a where a.user_id = x.id and a.day >= x.jd + 7 and a.day < x.jd + 14)),
            count(*) filter (where x.jd + 14 <= today and exists (select 1 from (select * from public.activity_days where not public.usage_is_admin(user_id)) a where a.user_id = x.id and a.day >= x.jd + 14 and a.day < x.jd + 21)),
            count(*) filter (where x.jd + 21 <= today and exists (select 1 from (select * from public.activity_days where not public.usage_is_admin(user_id)) a where a.user_id = x.id and a.day >= x.jd + 21 and a.day < x.jd + 28)),
            count(*) filter (where x.jd + 28 <= today and exists (select 1 from (select * from public.activity_days where not public.usage_is_admin(user_id)) a where a.user_id = x.id and a.day >= x.jd + 28 and a.day < x.jd + 35))),
          'due', jsonb_build_array(1, (max(x.jd) + 7 <= today)::int, (max(x.jd) + 14 <= today)::int, (max(x.jd) + 21 <= today)::int, (max(x.jd) + 28 <= today)::int)) c
        from (select p.id, (p.created_at at time zone 'Asia/Kolkata')::date jd, date_trunc('week', (p.created_at at time zone 'Asia/Kolkata'))::date wk
              from (select * from public.profiles where not public.usage_is_admin(id)) p where p.created_at >= (date_trunc('week', today) - interval '7 weeks')::timestamp at time zone 'Asia/Kolkata') x
        group by wk) t),
    -- when episodes are started: weekday (0 = Monday) x hour, India time
    'when', (select coalesce(jsonb_agg(jsonb_build_array(dw, hr, c)), '[]'::jsonb) from (
        select (extract(isodow from (first_watched_at at time zone 'Asia/Kolkata'))::int - 1) dw,
               extract(hour from (first_watched_at at time zone 'Asia/Kolkata'))::int hr, count(*) c
        from (select * from public.watch_progress where not public.usage_is_admin(user_id)) watch_progress where first_watched_at >= since_ts group by 1, 2) t),
    -- how deep viewers go into each series (all time)
    'depth', (select coalesce(jsonb_object_agg(s, jsonb_build_object('viewers', v, 'avg', a, 'two', t2, 'five', f5, 'ten', t10)), '{}'::jsonb) from (
        select s, count(*) v, round(avg(n), 1) a, count(*) filter (where n >= 2) t2, count(*) filter (where n >= 5) f5, count(*) filter (where n >= 10) t10 from (
          select case when episode_id ~ '^ep' then 'whisker' when episode_id ~ '^wos' then 'science' when episode_id ~ '^sci' then 'sci' when episode_id ~ '^eng' then 'eng' when episode_id ~ '^cmp' then 'comp' when episode_id ~ '^num' then 'num' when episode_id ~ '^mon' then 'mon' else 'vedas' end s, user_id, count(*) n
          from (select * from public.watch_progress where not public.usage_is_admin(user_id)) watch_progress group by 1, 2) t group by s) t3),
    -- episodes people leave early (at least 2 starters in the period)
    'dropoff', (select coalesce(jsonb_agg(x order by (x->>'fin')::numeric, (x->>'starts')::int desc), '[]'::jsonb) from (
        select jsonb_build_object('id', episode_id, 'starts', count(*),
          'fin', round(100.0 * count(*) filter (where completed) / count(*)),
          'watched', round(100 * avg(case when completed then 1 when duration_s > 0 then least(position_s / duration_s, 1) end))) x
        from (select * from public.watch_progress where not public.usage_is_admin(user_id)) watch_progress where last_watched_at >= since_ts group by episode_id having count(*) >= 2
        order by count(*) filter (where completed)::numeric / count(*), count(*) desc limit 10) t),
    -- language and audio-only use in the period
    'listen', (select jsonb_build_object(
        'plays', coalesce(sum(plays), 0), 'hi_plays', coalesce(sum(hi_plays), 0), 'audio_plays', coalesce(sum(audio_plays), 0),
        'hi_viewers', count(distinct user_id) filter (where hi_plays > 0), 'audio_viewers', count(distinct user_id) filter (where audio_plays > 0),
        'tracked_since', (select min(day) from (select * from public.activity_days where not public.usage_is_admin(user_id)) activity_days where hi_plays > 0 or audio_plays > 0))
      from (select * from public.activity_days where not public.usage_is_admin(user_id)) activity_days where day >= since),
    -- accounts: how they sign in, who never watched, who stopped coming
    'accounts', jsonb_build_object(
      'total', (select count(*) from (select * from public.profiles where not public.usage_is_admin(id)) profiles),
      'unconfirmed', (select count(*) from (select * from auth.users where not public.usage_is_admin(id)) users where email_confirmed_at is null),
      'never_watched', (select count(*) from (select * from public.profiles where not public.usage_is_admin(id)) p where not exists (select 1 from (select * from public.watch_progress where not public.usage_is_admin(user_id)) w where w.user_id = p.id)),
      'lapsed', (select count(*) from (select user_id from (select * from public.activity_days where not public.usage_is_admin(user_id)) activity_days group by user_id having max(day) <= today - 14) t),
      'providers', (select coalesce(jsonb_object_agg(provider, c), '{}'::jsonb) from (select provider, count(distinct user_id) c from (select * from auth.identities where not public.usage_is_admin(user_id)) identities group by provider) t),
      'paid', (select count(distinct user_id) from (select * from public.entitlements where not public.usage_is_admin(user_id)) entitlements),
      'pilots', (select count(*) from public.invites where revoked_at is null and (access_until is null or access_until > now())))
  );
end $$;
revoke execute on function public.admin_planning(integer) from public, anon;
grant execute on function public.admin_planning(integer) to authenticated;

-- Check: how many progress rows belong to admins (these are now left out):
-- select count(*) filter (where public.usage_is_admin(user_id)) admin_rows, count(*) all_rows from public.watch_progress;
