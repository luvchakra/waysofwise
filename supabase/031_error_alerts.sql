-- The Ways of the Wise: email the admins when something breaks on the site (the founder, 2026-12-24). Safe to run more than once.
-- * The pages (config.js) and the server functions (lib/alert.js) tell the send-email Edge Function, which asks
--   claim_error_alert() whether to mail it. Each problem goes out at most once in 24 hours, and at most 5 different
--   ones from browsers and 5 from the server, so nobody can flood the mailbox with made-up errors.
-- * Nothing here says who the viewer was. Problems not seen for 30 days are deleted; at most 500 are kept.
-- * On/off: email_settings.error_alerts, switched on the admin page (Admin portal -> Email -> Crash alerts).
alter table public.email_settings add column if not exists error_alerts boolean not null default true;

create table if not exists public.site_errors (
  fingerprint text primary key check (fingerprint ~ '^[0-9a-f]{32}$'),
  source text not null check (source in ('browser', 'server')),
  message text not null check (char_length(message) <= 300),
  place text not null default '' check (char_length(place) <= 200),
  times integer not null default 1,
  first_at timestamptz not null default now(),
  last_at timestamptz not null default now(),
  emailed_at timestamptz
);
alter table public.site_errors enable row level security;  -- no policies on purpose
revoke all on public.site_errors from anon, authenticated;

-- For the send-email Edge Function only: counts the problem and returns what the email needs, or null for "don't mail it"
create or replace function public.claim_error_alert(fp text, src text, msg text, at_place text) returns jsonb
language plpgsql volatile security definer set search_path = '' as $$
declare e public.site_errors; mailed int;
begin
  perform pg_advisory_xact_lock(hashtextextended('site_errors', 0));   -- one at a time, so the limits hold
  delete from public.site_errors x where x.last_at < now() - interval '30 days';
  update public.site_errors x set times = x.times + 1, last_at = now() where x.fingerprint = fp returning * into e;
  if not found then
    if (select count(*) from public.site_errors) >= 500 then return null; end if;
    insert into public.site_errors (fingerprint, source, message, place) values (fp, src, left(msg, 300), left(coalesce(at_place, ''), 200)) returning * into e;
  end if;
  if not coalesce((select s.error_alerts from public.email_settings s where s.id = 1), true) then return null; end if;
  if e.emailed_at > now() - interval '24 hours' then return null; end if;
  select count(*) into mailed from public.site_errors x where x.source = e.source and x.emailed_at > now() - interval '24 hours';
  if mailed >= 5 then return null; end if;
  update public.site_errors x set emailed_at = now() where x.fingerprint = fp;
  return jsonb_build_object('times', e.times, 'first_at', e.first_at, 'last_today', mailed = 4,
    'to', (select coalesce(jsonb_agg(lower(a.email)), '[]'::jsonb) from public.admin_emails a));
end $$;

create or replace function public.admin_set_error_alerts(enabled boolean) returns jsonb
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  update public.email_settings set error_alerts = coalesce(enabled, true) where id = 1;
  return public.admin_email_settings();
end $$;

-- as in 013_signup_alerts.sql, plus error_alerts
create or replace function public.admin_email_settings() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return (select jsonb_build_object('host', s.host, 'port', s.port, 'username', s.username, 'from_name', s.from_name,
      'from_email', s.from_email, 'has_password', s.secret_id is not null, 'has_hook_secret', s.hook_secret_id is not null,
      'signup_alerts', s.signup_alerts, 'error_alerts', s.error_alerts,
      'alert_to', (select coalesce(jsonb_agg(lower(a.email) order by a.email), '[]'::jsonb) from public.admin_emails a),
      'updated_at', s.updated_at)
    from public.email_settings s where s.id = 1);
end $$;

revoke execute on function public.claim_error_alert(text, text, text, text) from public, anon, authenticated;
grant execute on function public.claim_error_alert(text, text, text, text) to service_role;
revoke execute on function public.admin_set_error_alerts(boolean) from public, anon;
grant execute on function public.admin_set_error_alerts(boolean) to authenticated;
notify pgrst, 'reload schema';
