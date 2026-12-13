-- The Ways of the Wise: usage numbers for the admin page (Admin portal -> Usage). Admins only, one call.
-- Built from watch_progress (one row per viewer per episode), shares, share_opens, profiles and invites.
-- "Minutes" are estimates: the resume point, or the full length for finished episodes.
-- Safe to run more than once.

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
        select case when w.episode_id ~ '^ep' then 'whisker' when w.episode_id ~ '^wos' then 'science' else 'vedas' end s,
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
