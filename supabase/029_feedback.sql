-- The Ways of the Wise: feedback from viewers (page /feedback, read in Admin portal -> Feedback). Safe to run more than once.
-- * A signed-in viewer sends an idea, a problem, a note about a feature, or a comment. Only the platform's admins read it;
--   the viewer sees their own messages with a status (new, planned, done, closed). Nothing is ever shown to other viewers.
-- * No policies on the table: it is reached only through the functions below. At most 10 messages a day per account.
-- * Deleting an account deletes its feedback (on delete cascade), so delete_my_account needs no change.
create table if not exists public.feedback (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  kind text not null check (kind in ('idea', 'issue', 'feature', 'comment')),
  area text not null default 'other' check (area in ('stories', 'player', 'account', 'app', 'other')),
  message text not null check (char_length(message) between 3 and 2000),
  episode_id text check (episode_id ~ '^[a-z0-9]{2,16}$'),
  device text not null default '' check (char_length(device) <= 120),
  reply_ok boolean not null default false,
  status text not null default 'new' check (status in ('new', 'planned', 'done', 'closed')),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists feedback_user on public.feedback (user_id, created_at desc);
create index if not exists feedback_status on public.feedback (status, created_at desc);
alter table public.feedback enable row level security;  -- no policies on purpose
revoke all on public.feedback from anon, authenticated;

-- the viewer's own messages, newest first
create or replace function public.my_feedback() returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(jsonb_build_object('id', f.id, 'kind', f.kind, 'message', f.message, 'status', f.status, 'created_at', f.created_at)
      order by f.created_at desc, f.id desc), '[]'::jsonb)
    from (select * from public.feedback x where x.user_id = auth.uid() order by x.created_at desc, x.id desc limit 30) f
$$;

create or replace function public.send_feedback(kind text, message text, area text default 'other', episode text default null,
  device text default '', reply_ok boolean default false) returns jsonb
language plpgsql volatile security definer set search_path = '' as $$
declare uid uuid := auth.uid(); msg text := btrim(coalesce(send_feedback.message, ''), E' \t\r\n');
begin
  if uid is null then raise exception 'sign in first' using errcode = '42501'; end if;
  if char_length(msg) not between 3 and 2000 then raise exception 'message must be 3 to 2000 characters' using errcode = '22023'; end if;
  perform pg_advisory_xact_lock(hashtextextended('feedback:' || uid::text, 0));   -- two taps at once can't slip past the limit
  if (select count(*) from public.feedback f where f.user_id = uid and f.created_at > now() - interval '1 day') >= 10
    then raise exception 'too many messages today' using errcode = 'P0001'; end if;
  insert into public.feedback (user_id, kind, area, message, episode_id, device, reply_ok)
    values (uid, send_feedback.kind, coalesce(send_feedback.area, 'other'), msg, nullif(send_feedback.episode, ''),
      left(coalesce(send_feedback.device, ''), 120), coalesce(send_feedback.reply_ok, false));
  return public.my_feedback();
end $$;

-- the admin page: how many of each status, and the newest 300 messages. The email comes along only when the sender said we may reply.
create or replace function public.admin_feedback() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return jsonb_build_object(
    'counts', (select coalesce(jsonb_object_agg(c.status, c.n), '{}'::jsonb) from (select f.status, count(*) n from public.feedback f group by f.status) c),
    'items', (select coalesce(jsonb_agg(jsonb_build_object('id', f.id, 'kind', f.kind, 'area', f.area, 'message', f.message, 'episode', f.episode_id,
        'device', f.device, 'status', f.status, 'created_at', f.created_at, 'email', case when f.reply_ok then u.email end) order by f.created_at desc, f.id desc), '[]'::jsonb)
      from (select * from public.feedback x order by x.created_at desc, x.id desc limit 300) f join auth.users u on u.id = f.user_id));
end $$;

create or replace function public.admin_set_feedback(feedback_id bigint, new_status text) returns jsonb
language plpgsql volatile security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  update public.feedback f set status = new_status, updated_at = now() where f.id = feedback_id;
  if not found then raise exception 'that message is gone (its account was deleted)' using errcode = 'P0002'; end if;
  return public.admin_feedback();
end $$;

revoke execute on function public.my_feedback(), public.send_feedback(text, text, text, text, text, boolean), public.admin_feedback(), public.admin_set_feedback(bigint, text) from public, anon;
grant execute on function public.my_feedback(), public.send_feedback(text, text, text, text, text, boolean), public.admin_feedback(), public.admin_set_feedback(bigint, text) to authenticated;
notify pgrst, 'reload schema';
