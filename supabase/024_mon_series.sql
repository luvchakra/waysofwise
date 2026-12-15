-- The Ways of Money (series key mon, mon.json, episode ids mon01..mon30, R2 mon/<id>.mp4).
-- Lets the database save progress, likes and shares for mon.. episode ids, and counts them as their own
-- series ('mon') in Admin -> Usage. Each definition below is copied from 022_num_series.sql (the latest
-- one), with only mon[0-9]{2,3} added to the id pattern and '^mon' -> 'mon' added to the series mapping.
-- It keeps every earlier id (Science, English, Computers, Numbers), so run it after 022: running 022 again
-- after this one would drop the Money ids, and then this one should be run again.
--
-- Safe to run more than once. Run after 022 (023_series_story_emails.sql touches only email templates, so the order between them does not matter).

-- ---------- id checks on tables (paywall from 005; watch_progress, share_opens, shares from 002) ----------
alter table public.paywall drop constraint if exists paywall_episode_id_check;
alter table public.paywall add constraint paywall_episode_id_check
  check (episode_id ~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3}|sci[0-9]{2,3}|eng[0-9]{2,3}|cmp[0-9]{2,3}|num[0-9]{2,3}|mon[0-9]{2,3})$');

-- 002 declared these checks inline, so Postgres named them itself (normally <table>_episode_id_check).
-- Drop whichever check on episode_id still has the old pattern, then add the wider one under that usual name.
do $m$
declare t text; c record;
begin
  foreach t in array array['watch_progress', 'share_opens', 'shares'] loop
    for c in select con.conname from pg_constraint con
             where con.conrelid = format('public.%I', t)::regclass and con.contype = 'c'
               and pg_get_constraintdef(con.oid) like '%episode_id%' and pg_get_constraintdef(con.oid) like '%wos[0-9]%'
    loop
      execute format('alter table public.%I drop constraint %I', t, c.conname);
    end loop;
    execute format('alter table public.%I drop constraint if exists %I', t, t || '_episode_id_check');
    execute format('alter table public.%I add constraint %I check (episode_id ~ %L)', t, t || '_episode_id_check',
                   '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3}|sci[0-9]{2,3}|eng[0-9]{2,3}|cmp[0-9]{2,3}|num[0-9]{2,3}|mon[0-9]{2,3})$');
  end loop;
end $m$;

-- ---------- set_paywall (latest: 005_tiers_pilots.sql) ----------
create or replace function public.set_paywall(flags jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare k text; v jsonb;
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  delete from public.paywall where true;
  for k, v in select * from jsonb_each(coalesce(flags, '{}'::jsonb)) loop
    if k ~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3}|sci[0-9]{2,3}|eng[0-9]{2,3}|cmp[0-9]{2,3}|num[0-9]{2,3}|mon[0-9]{2,3})$' and ((v->>'video') = 'true' or (v->>'audio') = 'true') then
      insert into public.paywall (episode_id, video_locked, audio_locked)
      values (k, coalesce((v->>'video')::boolean,false), coalesce((v->>'audio')::boolean,false));
    end if;
  end loop;
  return public.get_paywall();
end $$;
revoke execute on function public.set_paywall(jsonb) from public, anon;
grant execute on function public.set_paywall(jsonb) to authenticated;

-- ---------- save_progress (latest: 013_usage_planning.sql) ----------
create or replace function public.save_progress(items jsonb) returns integer
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); x jsonb; n integer := 0; at timestamptz; lg text; au boolean; np integer;
begin
  if uid is null then raise exception 'sign in first' using errcode = '28000'; end if;
  if jsonb_typeof(items) <> 'array' or jsonb_array_length(items) > 100 then raise exception 'bad items' using errcode = '22023'; end if;
  for x in select * from jsonb_array_elements(items) loop
    continue when coalesce(x->>'id','') !~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3}|sci[0-9]{2,3}|eng[0-9]{2,3}|cmp[0-9]{2,3}|num[0-9]{2,3}|mon[0-9]{2,3})$';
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

-- ---------- note_share (latest: 002_library.sql) ----------
create or replace function public.note_share(episode text) returns text
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); code text;
begin
  if uid is null then return null; end if;
  if episode ~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3}|sci[0-9]{2,3}|eng[0-9]{2,3}|cmp[0-9]{2,3}|num[0-9]{2,3}|mon[0-9]{2,3})$' then
    insert into public.shares as s (user_id, episode_id) values (uid, episode)
    on conflict (user_id, episode_id) do update set times = s.times + 1, last_shared_at = now();
  end if;
  select share_code into code from public.profiles where id = uid;
  return code;
end $$;
revoke execute on function public.note_share(text) from public, anon;
grant execute on function public.note_share(text) to authenticated;

-- ---------- claim_share (latest: 002_library.sql) ----------
create or replace function public.claim_share(code text, episode text, at_s integer default 0) returns boolean
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); sid uuid;
begin
  if uid is null or code !~ '^[a-z0-9]{8}$' or episode !~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3}|sci[0-9]{2,3}|eng[0-9]{2,3}|cmp[0-9]{2,3}|num[0-9]{2,3}|mon[0-9]{2,3})$' then return false; end if;
  select id into sid from public.profiles where share_code = code;
  if sid is null or sid = uid then return false; end if;
  insert into public.share_opens (recipient_id, sharer_id, episode_id, at_s)
  values (uid, sid, episode, least(greatest(coalesce(at_s, 0), 0), 35999))
  on conflict (recipient_id, episode_id, sharer_id) do update set opened_at = now(), at_s = excluded.at_s;
  return true;
end $$;
revoke execute on function public.claim_share(text, text, integer) from public, anon;
grant execute on function public.claim_share(text, text, integer) to authenticated;

-- ---------- admin_usage (latest: 007_usage.sql): 'series' counts sci, eng, cmp, num and mon ids as 'sci', 'eng', 'comp', 'num' and 'mon' ----------
create or replace function public.admin_usage(days integer default 30) returns jsonb
language plpgsql stable security definer set search_path = '' as $$
declare d integer := least(greatest(coalesce(days, 30), 1), 365); since timestamptz;
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  since := date_trunc('day', now()) - make_interval(days => d - 1);
  return jsonb_build_object(
    'days', d,
    'totals', (select jsonb_build_object(
        'accounts', (select count(*) from public.profiles),
        'new_accounts', (select count(*) from public.profiles where created_at >= since),
        'viewers_7', (select count(distinct user_id) from public.watch_progress where last_watched_at >= now() - interval '7 days'),
        'viewers_30', (select count(distinct user_id) from public.watch_progress where last_watched_at >= now() - interval '30 days'),
        'viewers', (select count(distinct user_id) from public.watch_progress where last_watched_at >= since),
        'episodes_started', count(*), 'finished', count(*) filter (where w.completed),
        'plays', coalesce(sum(w.plays), 0),
        'minutes', coalesce(round(sum(case when w.completed then coalesce(w.duration_s, w.position_s) else w.position_s end) / 60), 0),
        'shares', (select coalesce(sum(times), 0) from public.shares where last_shared_at >= since),
        'share_opens', (select count(*) from public.share_opens where opened_at >= since),
        'pilots', (select count(*) from public.invites where revoked_at is null and (access_until is null or access_until > now()))
      ) from public.watch_progress w where w.last_watched_at >= since),
    'daily', (select coalesce(jsonb_agg(jsonb_build_object('day', g.day::date,
        'viewers', (select count(distinct user_id) from public.watch_progress w where w.last_watched_at >= g.day and w.last_watched_at < g.day + interval '1 day'),
        'episodes', (select count(*) from public.watch_progress w where w.last_watched_at >= g.day and w.last_watched_at < g.day + interval '1 day'),
        'joined', (select count(*) from public.profiles p where p.created_at >= g.day and p.created_at < g.day + interval '1 day')) order by g.day), '[]'::jsonb)
      from generate_series(since, date_trunc('day', now()), interval '1 day') g(day)),
    'episodes', (select coalesce(jsonb_agg(x order by (x->>'viewers')::int desc, (x->>'plays')::int desc), '[]'::jsonb) from (
        select jsonb_build_object('id', w.episode_id, 'viewers', count(*), 'plays', sum(w.plays), 'finished', count(*) filter (where w.completed),
          'minutes', round(sum(case when w.completed then coalesce(w.duration_s, w.position_s) else w.position_s end) / 60)) x
        from public.watch_progress w where w.last_watched_at >= since group by w.episode_id
        order by count(*) desc, sum(w.plays) desc limit 15) t),
    'series', (select coalesce(jsonb_object_agg(s, jsonb_build_object('viewers', v, 'episodes', e, 'finished', f, 'minutes', m)), '{}'::jsonb) from (
        select case when w.episode_id ~ '^ep' then 'whisker' when w.episode_id ~ '^wos' then 'science' when w.episode_id ~ '^sci' then 'sci' when w.episode_id ~ '^eng' then 'eng' when w.episode_id ~ '^cmp' then 'comp' when w.episode_id ~ '^num' then 'num' when w.episode_id ~ '^mon' then 'mon' else 'vedas' end s,
          count(distinct w.user_id) v, count(*) e, count(*) filter (where w.completed) f,
          round(sum(case when w.completed then coalesce(w.duration_s, w.position_s) else w.position_s end) / 60) m
        from public.watch_progress w where w.last_watched_at >= since group by 1) t),
    'shared', (select coalesce(jsonb_agg(jsonb_build_object('id', episode_id, 'times', t, 'opens', o) order by t desc), '[]'::jsonb) from (
        select s.episode_id, sum(s.times) t, (select count(*) from public.share_opens o where o.episode_id = s.episode_id and o.opened_at >= since) o
        from public.shares s where s.last_shared_at >= since group by s.episode_id order by sum(s.times) desc limit 10) t),
    'pilots', (select coalesce(jsonb_agg(jsonb_build_object('email', i.email, 'status',
          case when i.revoked_at is not null then 'revoked' when i.access_until is not null and i.access_until <= now() then 'expired'
               when u.email_confirmed_at is not null then 'joined' else 'invited' end,
          'last_seen', u.last_sign_in_at, 'last_watched', a.last_at, 'episodes', coalesce(a.eps, 0), 'finished', coalesce(a.fin, 0),
          'minutes', coalesce(a.mins, 0), 'plays', coalesce(a.plays, 0)) order by a.last_at desc nulls last, i.invited_at desc), '[]'::jsonb)
      from public.invites i
      left join auth.users u on lower(u.email) = i.email
      left join lateral (select max(w.last_watched_at) last_at, count(*) eps, count(*) filter (where w.completed) fin, sum(w.plays) plays,
            round(sum(case when w.completed then coalesce(w.duration_s, w.position_s) else w.position_s end) / 60) mins
          from public.watch_progress w where w.user_id = u.id) a on true)
  );
end $$;
revoke execute on function public.admin_usage(integer) from public, anon;
grant execute on function public.admin_usage(integer) to authenticated;

-- ---------- admin_planning (latest: 013_usage_planning.sql): 'depth' counts sci, eng, cmp, num and mon ids as 'sci', 'eng', 'comp', 'num' and 'mon' ----------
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
          select case when episode_id ~ '^ep' then 'whisker' when episode_id ~ '^wos' then 'science' when episode_id ~ '^sci' then 'sci' when episode_id ~ '^eng' then 'eng' when episode_id ~ '^cmp' then 'comp' when episode_id ~ '^num' then 'num' when episode_id ~ '^mon' then 'mon' else 'vedas' end s, user_id, count(*) n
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
