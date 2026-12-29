-- 046: each feedback message or complaint becomes a customer ticket in the WonderApps portal (the founder, 2026-12-29). Safe to run more than once.
-- * Off until app_settings.customer_tickets is true (switched on by hand once /privacy says it). Only messages sent after that are handed over, never older ones.
-- * The message is saved and its sender thanked first; send-email (handOver) then sends it, with the portal's key. What leaves is
--   a random reference, the kind, the text, the time and a link to our own admin page: never who wrote it.
-- * claim_customer_tickets() gives out what is due and puts it off for an hour, so a failed try waits for the next run: the next
--   message, or the daily "Site awake" job. After 7 days it stops and the admins get an alert.
-- * A deleted message (or account) leaves only its random reference in feedback_forgets, until the portal has removed the text too.
alter table public.app_settings add column if not exists customer_tickets boolean not null default false;
alter table public.feedback add column if not exists ref uuid not null default gen_random_uuid();
alter table public.feedback add column if not exists ticket text;                 -- the portal's number, like WISE-95
alter table public.feedback add column if not exists ticket_due timestamptz;      -- when to try (again); empty: nothing to send
alter table public.feedback add column if not exists ticket_tried_at timestamptz;
create unique index if not exists feedback_ref on public.feedback (ref);

create table if not exists public.feedback_forgets (
  ref uuid primary key,
  due timestamptz not null default now(),
  created_at timestamptz not null default now()
);
alter table public.feedback_forgets enable row level security;  -- no policies on purpose
revoke all on public.feedback_forgets from anon, authenticated;

-- Members from before /privacy said so (2026-12-29) see one short note on Home, with nothing to agree to (the founder, 2026-12-29)
alter table public.profiles add column if not exists tickets_told_at timestamptz;
create or replace function public.tickets_told() returns void
language sql volatile security definer set search_path = '' as $$ update public.profiles p set tickets_told_at = now() where p.id = auth.uid() $$;
revoke execute on function public.tickets_told() from public, anon;
grant execute on function public.tickets_told() to authenticated;

-- as in 044, plus "tickets_note": show that note
create or replace function public.my_account() returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('signed_in', auth.uid() is not null, 'email', p.email, 'is_admin', coalesce(p.is_admin,false),
    'is_member', public.is_member(), 'membership_status', coalesce(p.membership_status,'none'), 'member_until', p.member_until,
    'tier', case when coalesce(p.is_admin,false) then 'admin' when it.id is not null then it.id
                 when p.membership_status = 'active' then coalesce(p.membership_plan, 'member') else 'free' end,
    'tier_name', it.name,
    'tier_until', (select i.access_until from public.invites i where i.email = lower(p.email) and i.revoked_at is null),
    'privacy', case when p.id is null or p.is_admin then null
      when public.joined_with_google_only(p.id) then case when a.page is distinct from public.privacy_page() then 'ask' when a.agreed then 'yes' else 'no' end
      when a.page is distinct from public.privacy_page() and (p.created_at at time zone 'Asia/Kolkata')::date <= public.privacy_page() then 'tell' end,
    'tickets_note', p.id is not null and not coalesce(p.is_admin, false) and p.tickets_told_at is null and p.created_at < timestamptz '2026-12-29 06:00+00')
  from (select 1) x left join public.profiles p on p.id = auth.uid()
  left join public.privacy_answers a on a.user_id = p.id
  left join public.tiers it on it.id = public.my_invite_tier()
$$;

create or replace function public.feedback_ticket_due() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if (select s.customer_tickets from public.app_settings s where s.id = 1) then new.ticket_due := now(); end if;
  return new;
end $$;
drop trigger if exists on_feedback_ticket on public.feedback;
create trigger on_feedback_ticket before insert on public.feedback for each row execute function public.feedback_ticket_due();

create or replace function public.feedback_forget() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  -- a minute after the last try at the earliest, so that "forget" can't overtake a message still on its way
  if old.ticket_tried_at is not null then
    insert into public.feedback_forgets (ref, due) values (old.ref, greatest(now(), old.ticket_tried_at + interval '1 minute')) on conflict do nothing;
  end if;
  return null;
end $$;
drop trigger if exists on_feedback_forget on public.feedback;
create trigger on_feedback_forget after delete on public.feedback for each row execute function public.feedback_forget();

-- For the send-email Edge Function only (all three below)
create or replace function public.claim_customer_tickets() returns jsonb
language plpgsql volatile security definer set search_path = '' as $$
declare on_ boolean := coalesce((select s.customer_tickets from public.app_settings s where s.id = 1), false); sends jsonb; forgets jsonb; late int;
begin
  perform pg_advisory_xact_lock(hashtextextended('customer_tickets', 0));   -- two runs at once never take the same message
  update public.feedback f set ticket_due = null where f.ticket_due is not null and f.created_at < now() - interval '7 days';
  get diagnostics late = row_count;
  late := late + (select count(*) from public.feedback_forgets g where g.created_at < now() - interval '7 days');   -- these are never given up
  if on_ then
    with x as (update public.feedback f set ticket_due = now() + interval '1 hour', ticket_tried_at = now()
      where f.id in (select y.id from public.feedback y where y.ticket_due <= now() order by y.id limit 10) returning f.*)
    select jsonb_agg(jsonb_build_object('ref', x.ref, 'kind', x.kind, 'text', x.message, 'at', x.created_at) order by x.id) into sends from x;
  end if;
  with x as (update public.feedback_forgets g set due = now() + interval '1 hour'
    where g.ref in (select y.ref from public.feedback_forgets y where y.due <= now() order by y.created_at limit 10) returning g.ref)
  select jsonb_agg(x.ref) into forgets from x;
  return jsonb_build_object('send', coalesce(sends, '[]'::jsonb), 'forget', coalesce(forgets, '[]'::jsonb), 'late', late);
end $$;

-- what the portal said: a ticket number, or "wait" seconds before the next try, or neither: never send it again
create or replace function public.customer_ticket_done(message_ref uuid, ticket_no text default null, wait integer default null) returns void
language sql volatile security definer set search_path = '' as $$
  update public.feedback f set ticket = coalesce(left(ticket_no, 40), f.ticket),
      ticket_due = case when ticket_no is null and wait is not null then now() + make_interval(secs => least(greatest(wait, 60), 86400)) end
    where f.ref = message_ref
$$;
create or replace function public.customer_ticket_forgotten(message_ref uuid) returns void
language sql volatile security definer set search_path = '' as $$ delete from public.feedback_forgets g where g.ref = message_ref $$;

-- as in 029, plus the reference (for the ticket's link) and the ticket number
create or replace function public.admin_feedback() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return jsonb_build_object(
    'counts', (select coalesce(jsonb_object_agg(c.status, c.n), '{}'::jsonb) from (select f.status, count(*) n from public.feedback f group by f.status) c),
    'items', (select coalesce(jsonb_agg(jsonb_build_object('id', f.id, 'kind', f.kind, 'area', f.area, 'message', f.message, 'episode', f.episode_id, 'ref', f.ref, 'ticket', f.ticket,
        'device', f.device, 'status', f.status, 'created_at', f.created_at, 'email', case when f.reply_ok then u.email end) order by f.created_at desc, f.id desc), '[]'::jsonb)
      from (select * from public.feedback x order by x.created_at desc, x.id desc limit 300) f join auth.users u on u.id = f.user_id));
end $$;

revoke execute on function public.feedback_ticket_due(), public.feedback_forget(), public.claim_customer_tickets(), public.customer_ticket_done(uuid, text, integer), public.customer_ticket_forgotten(uuid) from public, anon, authenticated;
grant execute on function public.claim_customer_tickets(), public.customer_ticket_done(uuid, text, integer), public.customer_ticket_forgotten(uuid) to service_role;
revoke execute on function public.admin_feedback() from public, anon;
grant execute on function public.admin_feedback() to authenticated;
notify pgrst, 'reload schema';
