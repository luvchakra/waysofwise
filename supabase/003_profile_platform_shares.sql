-- The Ways of the Wise: episodes always come from the platform, never from a person.
-- Shared episodes never carry the sharer's name. A viewer's own name and details show only to that viewer,
-- on their Account page. Run after 002_library.sql. Safe to re-run.

create or replace function public.my_library() returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object(
    'account', public.my_account() || jsonb_build_object('display_name', p.display_name, 'share_code', p.share_code),
    'history', coalesce((select jsonb_agg(jsonb_build_object('id', w.episode_id, 'p', w.position_s, 'd', w.duration_s,
                 'c', w.completed, 'n', w.plays, 'at', w.last_watched_at) order by w.last_watched_at desc)
               from (select * from public.watch_progress where user_id = auth.uid() and not hidden
                     order by last_watched_at desc limit 500) w), '[]'::jsonb),
    'shared_with_me', coalesce((select jsonb_agg(jsonb_build_object('id', s.episode_id,
                 'at_s', s.at_s, 'at', s.opened_at) order by s.opened_at desc)
               from (select * from public.share_opens where recipient_id = auth.uid() order by opened_at desc limit 200) s), '[]'::jsonb),
    'my_shares', coalesce((select jsonb_agg(jsonb_build_object('id', s.episode_id, 'times', s.times, 'at', s.last_shared_at,
                 'opens', (select count(*) from public.share_opens o where o.sharer_id = auth.uid() and o.episode_id = s.episode_id))
                 order by s.last_shared_at desc)
               from (select * from public.shares where user_id = auth.uid() order by last_shared_at desc limit 200) s), '[]'::jsonb),
    'purchases', coalesce((select jsonb_agg(jsonb_build_object('kind', e.kind, 'item', e.item_id, 'title', e.title,
                 'source', e.source, 'at', e.granted_at, 'until', e.expires_at) order by e.granted_at desc)
               from public.entitlements e where e.user_id = auth.uid()), '[]'::jsonb)
  )
  from (select 1) x left join public.profiles p on p.id = auth.uid()
$$;

-- The signed-in viewer's own profile (never anyone else's)
create or replace function public.my_profile() returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object(
    'display_name', p.display_name, 'email', p.email, 'joined', p.created_at,
    'watched', (select count(*) from public.watch_progress w where w.user_id = p.id),
    'finished', (select count(*) from public.watch_progress w where w.user_id = p.id and w.completed),
    'minutes', (select coalesce(round(sum(case when w.completed then coalesce(w.duration_s, w.position_s) else w.position_s end) / 60), 0)
                from public.watch_progress w where w.user_id = p.id),
    'shared', (select coalesce(sum(times), 0) from public.shares s where s.user_id = p.id))
  from public.profiles p where p.id = auth.uid()
$$;
revoke execute on function public.my_profile() from public, anon;
grant execute on function public.my_profile() to authenticated;
