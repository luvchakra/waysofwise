-- The Ways of the Wise: watch history, resume progress, sharing and purchases ("My library").
-- Run after setup.sql, once, in Supabase -> SQL Editor (project uunbndrocnohsicgiqdm). Safe to re-run.
--
-- Design notes (kept small and fast on purpose):
-- * watch_progress has ONE row per viewer per episode (not one row per play), so it never grows past
--   viewers x episodes. It holds the resume point, the duration, finished or not, how many times played,
--   and when it was last watched. "Continue watching", "History" and "last played" are all just this
--   table sorted by last_watched_at, served by one index.
-- * The site keeps progress in the browser first (instant resume, works signed out) and sends it here in
--   batches: every ~20 s while playing, on pause, when the episode changes and when the page closes.
--   save_progress() takes many episodes in one call and ignores anything older than what is stored, so
--   two phones never overwrite each other with stale positions.
-- * my_library() returns everything the library page needs in ONE round trip.
-- * Row-level security on every table; viewers only ever see their own rows.

-- ---------- profiles: a public-safe display name and a share code ----------
alter table public.profiles add column if not exists display_name text check (char_length(display_name) <= 40);
alter table public.profiles add column if not exists share_code text unique;

create or replace function public.new_share_code() returns text
language sql volatile set search_path = '' as $$
  select string_agg(substr('abcdefghjkmnpqrstuvwxyz23456789', 1 + floor(random() * 31)::int, 1), '')
  from generate_series(1, 8)
$$;

update public.profiles set share_code = public.new_share_code() where share_code is null;
alter table public.profiles alter column share_code set default public.new_share_code();

-- ---------- watch progress (one row per viewer per episode) ----------
create table if not exists public.watch_progress (
  user_id uuid not null references auth.users(id) on delete cascade,
  episode_id text not null check (episode_id ~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3})$'),
  position_s real not null default 0 check (position_s >= 0 and position_s < 36000),
  duration_s real check (duration_s is null or (duration_s > 0 and duration_s < 36000)),
  completed boolean not null default false,
  plays integer not null default 1 check (plays >= 0),
  first_watched_at timestamptz not null default now(),
  last_watched_at timestamptz not null default now(),
  hidden boolean not null default false,          -- "remove from history" keeps the resume point
  primary key (user_id, episode_id)
);
create index if not exists watch_progress_recent on public.watch_progress (user_id, last_watched_at desc);
alter table public.watch_progress enable row level security;
drop policy if exists "own progress read" on public.watch_progress;
create policy "own progress read" on public.watch_progress for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists "own progress delete" on public.watch_progress;
create policy "own progress delete" on public.watch_progress for delete to authenticated using ((select auth.uid()) = user_id);
-- inserts and updates go only through save_progress()/hide_history() below

-- ---------- sharing ----------
-- A share link carries the sharer's share_code (?r=abc23xyz). When a signed-in viewer opens it,
-- claim_share() records it here, so the episode shows under "Shared with you" (and the sharer sees a count).
create table if not exists public.share_opens (
  recipient_id uuid not null references auth.users(id) on delete cascade,
  sharer_id uuid not null references auth.users(id) on delete cascade,
  episode_id text not null check (episode_id ~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3})$'),
  at_s integer not null default 0 check (at_s >= 0 and at_s < 36000),
  opened_at timestamptz not null default now(),
  primary key (recipient_id, episode_id, sharer_id),
  check (recipient_id <> sharer_id)
);
create index if not exists share_opens_sharer on public.share_opens (sharer_id, opened_at desc);
alter table public.share_opens enable row level security;
drop policy if exists "own share opens" on public.share_opens;
create policy "own share opens" on public.share_opens for select to authenticated
  using ((select auth.uid()) = recipient_id or (select auth.uid()) = sharer_id);

-- What the viewer shared (one row per episode; times counts repeat shares)
create table if not exists public.shares (
  user_id uuid not null references auth.users(id) on delete cascade,
  episode_id text not null check (episode_id ~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3})$'),
  times integer not null default 1,
  last_shared_at timestamptz not null default now(),
  primary key (user_id, episode_id)
);
create index if not exists shares_recent on public.shares (user_id, last_shared_at desc);
alter table public.shares enable row level security;
drop policy if exists "own shares" on public.shares;
create policy "own shares" on public.shares for select to authenticated using ((select auth.uid()) = user_id);

-- ---------- purchases (entitlements) ----------
-- Filled by the payment webhook (service role) or by hand. Viewers can only read their own.
-- kind: 'episode' (item_id ep05), 'season' (item_id whisker:1), 'series' (item_id science), 'gift' ...
create table if not exists public.entitlements (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  kind text not null check (kind in ('episode','season','series','membership','gift')),
  item_id text not null,
  title text,
  source text not null default 'purchase' check (source in ('purchase','gift','promo','manual')),
  provider text check (provider in ('razorpay','stripe','manual')),
  provider_ref text,
  amount_minor integer,
  currency text,
  granted_at timestamptz not null default now(),
  expires_at timestamptz,
  unique (user_id, kind, item_id)
);
create index if not exists entitlements_user on public.entitlements (user_id, granted_at desc);
alter table public.entitlements enable row level security;
drop policy if exists "own entitlements" on public.entitlements;
create policy "own entitlements" on public.entitlements for select to authenticated using ((select auth.uid()) = user_id);

-- ---------- functions ----------
-- items: [{"id":"ep05","p":83.2,"d":148,"c":false,"n":1,"t":1765612345678}, ...]
--   p position (s), d duration (s), c completed, n plays to add, t client time (ms) of that position
create or replace function public.save_progress(items jsonb) returns integer
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); x jsonb; n integer := 0; at timestamptz;
begin
  if uid is null then raise exception 'sign in first' using errcode = '28000'; end if;
  if jsonb_typeof(items) <> 'array' or jsonb_array_length(items) > 100 then raise exception 'bad items' using errcode = '22023'; end if;
  for x in select * from jsonb_array_elements(items) loop
    continue when coalesce(x->>'id','') !~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3})$';
    -- client time, but never in the future and never older than 60 days
    at := least(now(), greatest(now() - interval '60 days', coalesce(to_timestamp((x->>'t')::double precision / 1000), now())));
    insert into public.watch_progress as w (user_id, episode_id, position_s, duration_s, completed, plays, first_watched_at, last_watched_at)
    values (uid, x->>'id',
            least(greatest(coalesce((x->>'p')::real, 0), 0), 35999),
            nullif(least(greatest(coalesce((x->>'d')::real, 0), 0), 35999), 0),
            coalesce((x->>'c')::boolean, false),
            least(greatest(coalesce((x->>'n')::int, 1), 0), 50), at, at)
    on conflict (user_id, episode_id) do update set
      position_s = case when excluded.last_watched_at > w.last_watched_at then excluded.position_s else w.position_s end,
      duration_s = coalesce(excluded.duration_s, w.duration_s),
      completed = w.completed or excluded.completed,
      plays = least(w.plays + excluded.plays, 100000),
      last_watched_at = greatest(w.last_watched_at, excluded.last_watched_at),
      hidden = false;
    n := n + 1;
  end loop;
  return n;
end $$;

-- Progress only, for the player page: {"ep05": [83.2, 148, false, 1765612345678], ...}
create or replace function public.my_progress() returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_object_agg(episode_id, jsonb_build_array(position_s, duration_s, completed,
           (extract(epoch from last_watched_at) * 1000)::bigint)), '{}'::jsonb)
  from public.watch_progress where user_id = auth.uid()
$$;

-- Everything the library page shows, in one call
create or replace function public.my_library() returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object(
    'account', public.my_account() || jsonb_build_object('display_name', p.display_name, 'share_code', p.share_code),
    'history', coalesce((select jsonb_agg(jsonb_build_object('id', w.episode_id, 'p', w.position_s, 'd', w.duration_s,
                 'c', w.completed, 'n', w.plays, 'at', w.last_watched_at) order by w.last_watched_at desc)
               from (select * from public.watch_progress where user_id = auth.uid() and not hidden
                     order by last_watched_at desc limit 500) w), '[]'::jsonb),
    'shared_with_me', coalesce((select jsonb_agg(jsonb_build_object('id', s.episode_id, 'from', coalesce(sp.display_name, 'A friend'),
                 'at_s', s.at_s, 'at', s.opened_at) order by s.opened_at desc)
               from (select * from public.share_opens where recipient_id = auth.uid() order by opened_at desc limit 200) s
               left join public.profiles sp on sp.id = s.sharer_id), '[]'::jsonb),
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

-- The viewer pressed Share: count it, and hand back their share code for the link
create or replace function public.note_share(episode text) returns text
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); code text;
begin
  if uid is null then return null; end if;
  if episode ~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3})$' then
    insert into public.shares as s (user_id, episode_id) values (uid, episode)
    on conflict (user_id, episode_id) do update set times = s.times + 1, last_shared_at = now();
  end if;
  select share_code into code from public.profiles where id = uid;
  return code;
end $$;

-- A signed-in viewer opened someone's share link
create or replace function public.claim_share(code text, episode text, at_s integer default 0) returns boolean
language plpgsql security definer set search_path = '' as $$
declare uid uuid := auth.uid(); sid uuid;
begin
  if uid is null or code !~ '^[a-z0-9]{8}$' or episode !~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3})$' then return false; end if;
  select id into sid from public.profiles where share_code = code;
  if sid is null or sid = uid then return false; end if;
  insert into public.share_opens (recipient_id, sharer_id, episode_id, at_s)
  values (uid, sid, episode, least(greatest(coalesce(at_s, 0), 0), 35999))
  on conflict (recipient_id, episode_id, sharer_id) do update set opened_at = now(), at_s = excluded.at_s;
  return true;
end $$;

-- Remove one episode from history (keeps its resume point), or everything when episode is null
create or replace function public.hide_history(episode text default null) returns integer
language sql security definer set search_path = '' as $$
  with u as (update public.watch_progress set hidden = true
             where user_id = auth.uid() and (episode is null or episode_id = episode) returning 1)
  select count(*)::int from u
$$;

create or replace function public.set_display_name(name text) returns text
language sql security definer set search_path = '' as $$
  update public.profiles set display_name = nullif(left(btrim(name), 40), ''), updated_at = now()
  where id = auth.uid() returning display_name
$$;

revoke execute on function public.save_progress(jsonb), public.my_progress(), public.my_library(), public.note_share(text),
  public.claim_share(text, text, integer), public.hide_history(text), public.set_display_name(text) from public, anon;
grant execute on function public.save_progress(jsonb), public.my_progress(), public.my_library(), public.note_share(text),
  public.claim_share(text, text, integer), public.hide_history(text), public.set_display_name(text) to authenticated;
revoke execute on function public.new_share_code() from public, anon, authenticated;
