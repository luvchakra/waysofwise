-- 039: email the admins when a viewer sends feedback (the founder, 2026-12-26). Safe to run more than once.
-- * A trigger on public.feedback pings the send-email Edge Function (pg_net, async), as 013_signup_alerts.sql does, so sending
--   feedback never waits on the mailbox and never fails because of it.
-- * send-email claims the message with claim_feedback_alert() (service role only), once. At most 20 emails in 24 hours; the rest wait in
--   Admin -> Feedback. The email holds neither the message nor who wrote it, only that there is one: /privacy promises that feedback
--   goes when its account is deleted, and an emailed copy would stay in the admins' mailboxes.
-- * On/off: email_settings.feedback_alerts, switched in Admin -> Feedback.
create extension if not exists pg_net with schema extensions;

alter table public.email_settings add column if not exists feedback_alerts boolean not null default true;
alter table public.feedback add column if not exists alerted_at timestamptz;

create or replace function public.queue_feedback_alert() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  begin
    perform net.http_post(
      url := 'https://uunbndrocnohsicgiqdm.supabase.co/functions/v1/send-email',
      body := jsonb_build_object('kind', 'new_feedback', 'id', new.id),
      headers := '{"Content-Type": "application/json"}'::jsonb,
      timeout_milliseconds := 10000);
  exception when others then
    raise warning 'feedback alert not queued: %', sqlerrm;
  end;
  return new;
end $$;
drop trigger if exists on_feedback_alert on public.feedback;
create trigger on_feedback_alert after insert on public.feedback for each row execute function public.queue_feedback_alert();

-- For the send-email Edge Function only: what the email needs, or null when there is nothing to send
-- (unknown message, already sent, older than a day, alerts switched off, or 20 sent already).
create or replace function public.claim_feedback_alert(feedback_id bigint) returns jsonb
language plpgsql volatile security definer set search_path = '' as $$
declare f public.feedback;
begin
  perform pg_advisory_xact_lock(hashtextextended('feedback_alerts', 0));   -- one at a time, so the limit holds
  if not coalesce((select s.feedback_alerts from public.email_settings s where s.id = 1), true) then return null; end if;
  if (select count(*) from public.feedback x where x.alerted_at > now() - interval '1 day') >= 20 then return null; end if;
  update public.feedback x set alerted_at = now()
    where x.id = claim_feedback_alert.feedback_id and x.alerted_at is null and x.created_at > now() - interval '1 day' returning * into f;
  if not found then return null; end if;
  return jsonb_build_object('kind', f.kind, 'area', f.area, 'episode', f.episode_id, 'created_at', f.created_at,
    'waiting', (select count(*) from public.feedback x where x.status = 'new'),
    'to', (select coalesce(jsonb_agg(lower(a.email)), '[]'::jsonb) from public.admin_emails a));
end $$;

-- the switch in Admin -> Feedback: with no value it only says how it stands
create or replace function public.admin_feedback_alerts(enabled boolean default null) returns boolean
language plpgsql volatile security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  if enabled is not null then update public.email_settings set feedback_alerts = enabled where id = 1; end if;
  return coalesce((select s.feedback_alerts from public.email_settings s where s.id = 1), true);
end $$;

revoke execute on function public.queue_feedback_alert() from public, anon, authenticated;
revoke execute on function public.claim_feedback_alert(bigint) from public, anon, authenticated;
grant execute on function public.claim_feedback_alert(bigint) to service_role;
revoke execute on function public.admin_feedback_alerts(boolean) from public, anon;
grant execute on function public.admin_feedback_alerts(boolean) to authenticated;

-- Supabase's own helper that switches on row-level security for new tables was open for anyone to call. It runs as an event
-- trigger, which needs no such right. It exists only on Supabase.
do $$ begin
  if to_regprocedure('public.rls_auto_enable()') is not null then
    revoke execute on function public.rls_auto_enable() from public, anon, authenticated;
  end if;
end $$;
notify pgrst, 'reload schema';
