-- The Ways of the Wise: episodes always come from the platform, never from a person.
-- Shared episodes no longer carry the sharer's name, and viewers no longer set a display name.
-- Run after 002_library.sql. Safe to re-run.

drop function if exists public.set_display_name(text);

create or replace function public.my_library() returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object(
    'account', public.my_account() || jsonb_build_object('share_code', p.share_code),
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

alter table public.profiles drop column if exists display_name;
