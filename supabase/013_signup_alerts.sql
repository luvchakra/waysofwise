-- The Ways of the Wise: email the admins every time a new user joins.
-- * A trigger on auth.users queues a row in signup_alerts and pings the send-email Edge Function (pg_net, async),
--   so sign-up never waits on the mailbox. Any error in the ping is swallowed: sign-up must never fail because of it.
-- * send-email claims the row with claim_signup_alert() (service role only), once, and mails every address in
--   public.admin_emails. A forged ping can at most send the alert for a real new user that has not been alerted yet.
-- * On/off: email_settings.signup_alerts, switched on the admin page (Admin portal -> Email -> New user alerts).
-- Safe to run more than once.

create extension if not exists pg_net with schema extensions;

alter table public.email_settings add column if not exists signup_alerts boolean not null default true;

create table if not exists public.signup_alerts (
  user_id uuid primary key references auth.users(id) on delete cascade,
  created_at timestamptz not null default now(),
  sent_at timestamptz
);
alter table public.signup_alerts enable row level security;  -- no policies on purpose

create or replace function public.queue_signup_alert() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  begin
    insert into public.signup_alerts (user_id) values (new.id) on conflict do nothing;
    perform net.http_post(
      url := 'https://uunbndrocnohsicgiqdm.supabase.co/functions/v1/send-email',
      body := jsonb_build_object('kind', 'new_user', 'user_id', new.id),
      headers := '{"Content-Type": "application/json"}'::jsonb,
      timeout_milliseconds := 10000);
  exception when others then
    raise warning 'signup alert not queued: %', sqlerrm;
  end;
  return new;
end $$;
drop trigger if exists on_auth_user_signup_alert on auth.users;
create trigger on_auth_user_signup_alert after insert on auth.users for each row execute function public.queue_signup_alert();

-- For the send-email Edge Function only: marks the alert as sent and returns what the email needs,
-- or null when there is nothing to send (unknown user, already sent, older than a day, or alerts switched off).
create or replace function public.claim_signup_alert(uid uuid) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare u record; on_ boolean;
begin
  select coalesce(s.signup_alerts, true) into on_ from public.email_settings s where s.id = 1;
  update public.signup_alerts a set sent_at = now()
    where a.user_id = uid and a.sent_at is null and a.created_at > now() - interval '1 day';
  if not found then return null; end if;
  if not coalesce(on_, true) then return null; end if;
  select x.email, x.created_at, coalesce(x.raw_app_meta_data->>'provider', 'email') as provider,
         x.raw_user_meta_data->>'full_name' as full_name, x.email_confirmed_at is not null as confirmed
    into u from auth.users x where x.id = uid;
  if not found then return null; end if;
  return jsonb_build_object('email', u.email, 'created_at', u.created_at, 'provider', u.provider, 'name', u.full_name,
    'confirmed', u.confirmed,
    'total', (select count(*) from auth.users),
    'today', (select count(*) from auth.users x where x.created_at >= date_trunc('day', now() at time zone 'Asia/Kolkata') at time zone 'Asia/Kolkata'),
    'invited', exists (select 1 from public.invites i where lower(i.email) = lower(u.email)),
    'to', (select coalesce(jsonb_agg(lower(a.email)), '[]'::jsonb) from public.admin_emails a));
end $$;

create or replace function public.admin_set_signup_alerts(enabled boolean) returns jsonb
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  update public.email_settings set signup_alerts = coalesce(enabled, true) where id = 1;
  return public.admin_email_settings();
end $$;

create or replace function public.admin_email_settings() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return (select jsonb_build_object('host', s.host, 'port', s.port, 'username', s.username, 'from_name', s.from_name,
      'from_email', s.from_email, 'has_password', s.secret_id is not null, 'has_hook_secret', s.hook_secret_id is not null,
      'signup_alerts', s.signup_alerts, 'alert_to', (select coalesce(jsonb_agg(lower(a.email) order by a.email), '[]'::jsonb) from public.admin_emails a),
      'updated_at', s.updated_at)
    from public.email_settings s where s.id = 1);
end $$;

revoke execute on function public.queue_signup_alert() from public, anon, authenticated;
revoke execute on function public.claim_signup_alert(uuid) from public, anon, authenticated;
grant execute on function public.claim_signup_alert(uuid) to service_role;
revoke execute on function public.admin_set_signup_alerts(boolean) from public, anon;
grant execute on function public.admin_set_signup_alerts(boolean) to authenticated;
