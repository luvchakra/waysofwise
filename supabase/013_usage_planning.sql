-- The Ways of the Wise: planning numbers for Admin -> Usage (growth, retention, funnel, when people watch,
-- language and audio-only use, where viewers drop off). Admins only.
--
-- Adds:
--   watch_progress.lang / .audio   the language and audio-only choice last used for that episode
--   activity_days                  one row per viewer per day (India time) they watched anything, so daily,
--                                  weekly and monthly active viewers and return rates can be counted.
--                                  Back-filled (roughly) from first/last watch times already stored.
--   save_progress()                same call as before; also fills the two above (items may carry l and a)
--   admin_planning(days)           everything the planning cards need, in one call
-- Safe to run more than once.

alter table public.watch_progress add column if not exists lang text check (lang is null or lang ~ '^[a-z]{2}$');
alter table public.watch_progress add column if not exists audio boolean;

create table if not exists public.activity_days (
  user_id uuid not null references auth.users(id) on delete cascade,
  day date not null,                        -- India date
  plays integer not null default 0,
  hi_plays integer not null default 0,      -- plays in a dubbed language (Hindi today)
  audio_plays integer not null default 0,   -- plays with Audio only on
  primary key (user_id, day)
);
create index if not exists activity_days_day on public.activity_days (day);
alter table public.activity_days enable row level security;   -- no policies: written by save_progress, read by admin functions

-- rough history from what is already stored (first and last watch of each episode)
insert into public.activity_days (user_id, day, plays)
select user_id, d, 0 from (
  select user_id, (first_watched_at at time zone 'Asia/Kolkata')::date d from public.watch_progress
  union select user_id, (last_watched_at at time zone 'Asia/Kolkata')::date from public.watch_progress) t
on conflict do nothing;

-- items: [{"id":"ep05","p":83.2,"d":148,"c":false,"n":1,"t":1765612345678,"l":"hi","a":false}, ...]
--   p position (s), d duration (s), c completed, n plays to add, t client time (ms), l language, a audio only
create or replace function public.save_progress(items jsonb) returns integer
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); x jsonb; n integer := 0; at timestamptz; lg text; au boolean; np integer;
begin
  if uid is null then raise exception 'sign in first' using errcode = '28000'; end if;
  if jsonb_typeof(items) <> 'array' or jsonb_array_length(items) > 100 then raise exception 'bad items' using errcode = '22023'; end if;
  for x in select * from jsonb_array_elements(items) loop
    continue when coalesce(x->>'id','') !~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3})$';
    -- client time, but never in the future and never older than 60 days
    at := least(now(), greatest(now() - interval '60 days', coalesce(to_timestamp((x->>'t')::double precision / 1000), now())));
    lg := case when coalesce(x->>'l', '') ~ '^[a-z]{2}$' then x->>'l' end;
    au := case when jsonb_typeof(x->'a') = 'boolean' then (x->>'a')::boolean end;
    np := least(greatest(coalesce((x->>'n')::int, 1), 0), 50);
    insert into public.watch_progress as w (user_id, episode_id, position_s, duration_s, completed, plays, first_watched_at, last_watched_at, lang, audio)
    values (uid, x->>'id',
            least(greatest(coalesce((x->>'p')::real, 0), 0), 35999),
            nullif(least(greatest(coalesce((x->>'d')::real, 0), 0), 35999), 0),
            coalesce((x->>'c')::boolean, false), np, at, at, lg, au)
    on conflict (user_id, episode_id) do update set
      position_s = case when excluded.last_watched_at > w.last_watched_at then excluded.position_s else w.position_s end,
      duration_s = coalesce(excluded.duration_s, w.duration_s),
      completed = w.completed or excluded.completed,
      plays = least(w.plays + excluded.plays, 100000),
      last_watched_at = greatest(w.last_watched_at, excluded.last_watched_at),
      lang = coalesce(excluded.lang, w.lang),
      audio = coalesce(excluded.audio, w.audio),
      hidden = false;
    insert into public.activity_days as a (user_id, day, plays, hi_plays, audio_plays)
    values (uid, (at at time zone 'Asia/Kolkata')::date, np,
            case when lg is not null and lg <> 'en' then np else 0 end, case when au then np else 0 end)
    on conflict (user_id, day) do update set
      plays = least(a.plays + excluded.plays, 100000),
      hi_plays = least(a.hi_plays + excluded.hi_plays, 100000),
      audio_plays = least(a.audio_plays + excluded.audio_plays, 100000);
    n := n + 1;
  end loop;
  return n;
end $$;
revoke execute on function public.save_progress(jsonb) from public, anon;
grant execute on function public.save_progress(jsonb) to authenticated;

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
      'dau', (select count(*) from public.activity_days where day = today),
      'wau', (select count(distinct user_id) from public.activity_days where day > today - 7),
      'mau', (select count(distinct user_id) from public.activity_days where day > today - 30),
      'prev_wau', (select count(distinct user_id) from public.activity_days where day > today - 14 and day <= today - 7),
      'avg_daily', (select round(coalesce(avg(c), 0), 1) from (select g::date dd, (select count(*) from public.activity_days a where a.day = g::date) c
                      from generate_series(since, today, interval '1 day') g) t)),
    'daily', (select coalesce(jsonb_agg(jsonb_build_object('day', g::date,
        'active', (select count(*) from public.activity_days a where a.day = g::date),
        'plays', (select coalesce(sum(plays), 0) from public.activity_days a where a.day = g::date),
        'joined', (select count(*) from public.profiles p where (p.created_at at time zone 'Asia/Kolkata')::date = g::date)) order by g), '[]'::jsonb)
      from generate_series(since, today, interval '1 day') g),
    -- growth: new accounts per week (Monday weeks, India time), last 12 weeks, with running total
    'weekly', (select coalesce(jsonb_agg(jsonb_build_object('week', w, 'joined', j, 'total', tot) order by w), '[]'::jsonb) from (
        select w, j, (select count(*) from public.profiles p where (p.created_at at time zone 'Asia/Kolkata')::date < w + 7) tot from (
          select g::date w, (select count(*) from public.profiles p where (p.created_at at time zone 'Asia/Kolkata')::date >= g::date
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
      from public.profiles p join auth.users u on u.id = p.id
      left join lateral (select (select count(*) from public.watch_progress w where w.user_id = p.id) eps,
                                (select count(*) from public.watch_progress w where w.user_id = p.id and w.completed) fin,
                                (select count(*) from public.activity_days a where a.user_id = p.id) dd,
                                (select count(*) from public.shares x where x.user_id = p.id) sh) s on true
      where p.created_at >= since_ts),
    -- weekly sign-up groups: share of each group that watched in week 0..4 after joining
    'cohorts', (select coalesce(jsonb_agg(c order by c->>'week' desc), '[]'::jsonb) from (
        select jsonb_build_object('week', wk, 'size', count(*),
          'w', jsonb_build_array(
            count(*) filter (where exists (select 1 from public.activity_days a where a.user_id = x.id and a.day >= x.jd and a.day < x.jd + 7)),
            count(*) filter (where x.jd + 7 <= today and exists (select 1 from public.activity_days a where a.user_id = x.id and a.day >= x.jd + 7 and a.day < x.jd + 14)),
            count(*) filter (where x.jd + 14 <= today and exists (select 1 from public.activity_days a where a.user_id = x.id and a.day >= x.jd + 14 and a.day < x.jd + 21)),
            count(*) filter (where x.jd + 21 <= today and exists (select 1 from public.activity_days a where a.user_id = x.id and a.day >= x.jd + 21 and a.day < x.jd + 28)),
            count(*) filter (where x.jd + 28 <= today and exists (select 1 from public.activity_days a where a.user_id = x.id and a.day >= x.jd + 28 and a.day < x.jd + 35))),
          'due', jsonb_build_array(1, (max(x.jd) + 7 <= today)::int, (max(x.jd) + 14 <= today)::int, (max(x.jd) + 21 <= today)::int, (max(x.jd) + 28 <= today)::int)) c
        from (select p.id, (p.created_at at time zone 'Asia/Kolkata')::date jd, date_trunc('week', (p.created_at at time zone 'Asia/Kolkata'))::date wk
              from public.profiles p where p.created_at >= (date_trunc('week', today) - interval '7 weeks')::timestamp at time zone 'Asia/Kolkata') x
        group by wk) t),
    -- when episodes are started: weekday (0 = Monday) x hour, India time
    'when', (select coalesce(jsonb_agg(jsonb_build_array(dw, hr, c)), '[]'::jsonb) from (
        select (extract(isodow from (first_watched_at at time zone 'Asia/Kolkata'))::int - 1) dw,
               extract(hour from (first_watched_at at time zone 'Asia/Kolkata'))::int hr, count(*) c
        from public.watch_progress where first_watched_at >= since_ts group by 1, 2) t),
    -- how deep viewers go into each series (all time)
    'depth', (select coalesce(jsonb_object_agg(s, jsonb_build_object('viewers', v, 'avg', a, 'two', t2, 'five', f5, 'ten', t10)), '{}'::jsonb) from (
        select s, count(*) v, round(avg(n), 1) a, count(*) filter (where n >= 2) t2, count(*) filter (where n >= 5) f5, count(*) filter (where n >= 10) t10 from (
          select case when episode_id ~ '^ep' then 'whisker' when episode_id ~ '^wos' then 'science' else 'vedas' end s, user_id, count(*) n
          from public.watch_progress group by 1, 2) t group by s) t3),
    -- episodes people leave early (at least 2 starters in the period)
    'dropoff', (select coalesce(jsonb_agg(x order by (x->>'fin')::numeric, (x->>'starts')::int desc), '[]'::jsonb) from (
        select jsonb_build_object('id', episode_id, 'starts', count(*),
          'fin', round(100.0 * count(*) filter (where completed) / count(*)),
          'watched', round(100 * avg(case when completed then 1 when duration_s > 0 then least(position_s / duration_s, 1) end))) x
        from public.watch_progress where last_watched_at >= since_ts group by episode_id having count(*) >= 2
        order by count(*) filter (where completed)::numeric / count(*), count(*) desc limit 10) t),
    -- language and audio-only use in the period
    'listen', (select jsonb_build_object(
        'plays', coalesce(sum(plays), 0), 'hi_plays', coalesce(sum(hi_plays), 0), 'audio_plays', coalesce(sum(audio_plays), 0),
        'hi_viewers', count(distinct user_id) filter (where hi_plays > 0), 'audio_viewers', count(distinct user_id) filter (where audio_plays > 0),
        'tracked_since', (select min(day) from public.activity_days where hi_plays > 0 or audio_plays > 0))
      from public.activity_days where day >= since),
    -- accounts: how they sign in, who never watched, who stopped coming
    'accounts', jsonb_build_object(
      'total', (select count(*) from public.profiles),
      'unconfirmed', (select count(*) from auth.users where email_confirmed_at is null),
      'never_watched', (select count(*) from public.profiles p where not exists (select 1 from public.watch_progress w where w.user_id = p.id)),
      'lapsed', (select count(*) from (select user_id from public.activity_days group by user_id having max(day) <= today - 14) t),
      'providers', (select coalesce(jsonb_object_agg(provider, c), '{}'::jsonb) from (select provider, count(distinct user_id) c from auth.identities group by provider) t),
      'paid', (select count(distinct user_id) from public.entitlements),
      'pilots', (select count(*) from public.invites where revoked_at is null and (access_until is null or access_until > now())))
  );
end $$;
revoke execute on function public.admin_planning(integer) from public, anon;
grant execute on function public.admin_planning(integer) to authenticated;
