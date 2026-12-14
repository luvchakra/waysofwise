-- The Ways of the Wise: a welcome email for every new user, once.
-- * Google (and other OAuth) users are confirmed the moment they join, so they get it straight away.
-- * Email sign-ups first get the "Confirm your email" mail; the welcome goes out right after they confirm,
--   so nobody gets two emails at once.
-- * Only users that joined after 013 (they have a signup_alerts row) are welcomed, and only once (welcome_sent_at).
-- * The text is the "Welcome" template in Admin portal -> Email -> Templates ({{ .Name }} = first name or "there").
-- Safe to run more than once.

alter table public.signup_alerts add column if not exists welcome_sent_at timestamptz;

alter table public.email_templates drop constraint if exists email_templates_kind_check;
alter table public.email_templates add constraint email_templates_kind_check
  check (kind in ('signup','magiclink','recovery','invite','email_change','reauthentication','pilot_invite','welcome'));

insert into public.email_templates (kind, name, subject, html, default_subject, default_html, sort)
select 'welcome', 'Welcome (after joining)', s, h, s, h, 15 from (values (
'Welcome to The Ways of the Wise',
$tpl$<div style="margin:0;background:#fff7ec;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto;padding:28px 20px">
 <div style="background:#2a1b2e;border-radius:24px;padding:28px 24px;color:#f6eadb">
  <img src="https://waysofwise.com/img/logo/mark-192.png" width="72" height="72" alt="The Ways of the Wise" style="display:block;width:72px;height:72px;border:0">
  <h1 style="margin:14px 0 8px;font-size:28px;line-height:1.15;color:#ffd166">Welcome, {{ .Name }}!</h1>
  <p style="margin:0 0 14px;font-size:16px;line-height:1.55">We're so glad you're here. The Ways of the Wise is a home for short animated stories with big little lessons, made for kids and families to enjoy together.</p>
  <p style="margin:0 0 8px;font-size:16px;line-height:1.55">Here's where to start:</p>
  <p style="margin:0 0 6px;font-size:16px;line-height:1.5">&#128008; <a href="https://waysofwise.com/whisker" style="color:#ffd166;font-weight:bold;text-decoration:none">Whisker</a>: a calm alley cat who lives by the Tao, and Tiger, the young cat who learns from him.</p>
  <p style="margin:0 0 6px;font-size:16px;line-height:1.5">&#128218; <a href="https://waysofwise.com/vedas" style="color:#ffd166;font-weight:bold;text-decoration:none">Vedas</a>: Baba and Baby, a father and daughter, find the Rig Veda in everyday life.</p>
  <p style="margin:0 0 20px;font-size:16px;line-height:1.5">&#128300; <a href="https://waysofwise.com/superstitions" style="color:#ffd166;font-weight:bold;text-decoration:none">Superstitions</a>: Kaalu the lab cat and Tara test everyday superstitions with simple science.</p>
  <a href="https://waysofwise.com" style="display:inline-block;background:#ffd166;color:#3a2400;text-decoration:none;font-weight:bold;font-size:18px;padding:14px 26px;border-radius:999px">Start watching</a>
  <p style="margin:20px 0 0;font-size:14px;line-height:1.5;color:#d9c8d6">Every story keeps your place, so you can pick up on any device. Add the site to your home screen for one-tap stories.</p>
 </div>
 <p style="margin:16px 4px 0;font-size:14px;line-height:1.5;color:#5b4a58">Questions or ideas? Just reply to this email. We read every one.</p>
 <!--wotw-footer-->
 <p style="margin:22px 4px 0;font-size:13px;line-height:1.5;color:#7a6a78">The Ways of the Wise: old wisdom, told as short animated stories for kids and families.<br><a href="https://waysofwise.com" style="color:#c2410c;text-decoration:none">waysofwise.com</a></p>
</div></div>$tpl$)) v(s, h)
on conflict (kind) do update set name = excluded.name, default_subject = excluded.default_subject, default_html = excluded.default_html, sort = excluded.sort;

-- Fires when a user becomes confirmed (OAuth: at insert; email: when they confirm). Never blocks or fails auth.
create or replace function public.queue_welcome_email() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if new.email_confirmed_at is not null and (tg_op = 'INSERT' or old.email_confirmed_at is null) then
    begin
      perform net.http_post(
        url := 'https://uunbndrocnohsicgiqdm.supabase.co/functions/v1/send-email',
        body := jsonb_build_object('kind', 'welcome', 'user_id', new.id),
        headers := '{"Content-Type": "application/json"}'::jsonb,
        timeout_milliseconds := 10000);
    exception when others then
      raise warning 'welcome email not queued: %', sqlerrm;
    end;
  end if;
  return new;
end $$;
drop trigger if exists on_auth_user_welcome on auth.users;
create trigger on_auth_user_welcome after insert or update of email_confirmed_at on auth.users
  for each row execute function public.queue_welcome_email();

-- For the send-email Edge Function only: claims the welcome once, returns address and first name, or null.
create or replace function public.claim_welcome_email(uid uuid) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare u record;
begin
  update public.signup_alerts a set welcome_sent_at = now()
    where a.user_id = uid and a.welcome_sent_at is null and a.created_at > now() - interval '30 days';
  if not found then return null; end if;
  select x.email, coalesce(x.raw_user_meta_data->>'full_name', x.raw_user_meta_data->>'name', x.raw_user_meta_data->>'display_name') as full_name
    into u from auth.users x where x.id = uid and x.email_confirmed_at is not null;
  if not found or u.email is null then return null; end if;
  return jsonb_build_object('email', lower(u.email), 'first_name', nullif(split_part(btrim(coalesce(u.full_name, '')), ' ', 1), ''));
end $$;

revoke execute on function public.queue_welcome_email() from public, anon, authenticated;
revoke execute on function public.claim_welcome_email(uuid) from public, anon, authenticated;
grant execute on function public.claim_welcome_email(uuid) to service_role;
