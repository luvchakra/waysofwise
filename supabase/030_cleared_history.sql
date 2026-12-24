-- Cleared history stays cleared. "Clear all history" (and removing one episode) hides rows of watch_progress, but the
-- site was never told which rows are hidden, so on another device, or after signing in again, the episodes came back
-- in the Library and in Keep watching.
-- Short version: my_progress() now also says whether an episode is hidden; watch_progress remembers when it was hidden;
-- save_progress() shows an episode again only when it was watched after that, not when an older position arrives late.
-- Nothing is deleted: resume points, watched marks and the admin numbers stay as they are. Works with the older pages
-- too (they ignore the extra value). Safe to run more than once. Run after 029.

alter table public.watch_progress add column if not exists hidden_at timestamptz;   -- null: hidden before this file, or never

-- Progress only, for every page: {"ep05": [83.2, 148, false, 1765612345678, 0], ...}   the last one is 1 when removed from history
create or replace function public.my_progress() returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_object_agg(episode_id, jsonb_build_array(position_s, duration_s, completed,
           (extract(epoch from last_watched_at) * 1000)::bigint, hidden::int)), '{}'::jsonb)
  from public.watch_progress where user_id = auth.uid()
$$;

-- Remove one episode from history (keeps its resume point), or everything when episode is null
create or replace function public.hide_history(episode text default null) returns integer
language sql security definer set search_path = '' as $$
  with u as (update public.watch_progress set hidden = true, hidden_at = now()
             where user_id = auth.uid() and (episode is null or episode_id = episode) returning 1)
  select count(*)::int from u
$$;

revoke execute on function public.my_progress(), public.hide_history(text) from public, anon;
grant execute on function public.my_progress(), public.hide_history(text) to authenticated;

-- save_progress(): one line changes, in the function as it is in the database, so nothing newer is lost
do $patch$
declare def text := pg_get_functiondef('public.save_progress(jsonb)'::regprocedure); was text := def;
begin
  if def like '%hidden_at%' then return; end if;
  def := regexp_replace(def, 'hidden\s*=\s*false;',
    'hidden = w.hidden and excluded.last_watched_at <= coalesce(w.hidden_at, w.last_watched_at);');
  if def = was then raise exception 'save_progress() is not as expected: nothing was changed'; end if;
  execute def;
end $patch$;

-- ---------- check (changes nothing): every row should say true ----------
-- select proname, prosrc like '%hidden%' and (proname = 'my_progress' or prosrc like '%hidden_at%') as ok
-- from pg_proc where pronamespace = 'public'::regnamespace and proname in ('my_progress', 'hide_history', 'save_progress');
