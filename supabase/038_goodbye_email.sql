-- The Ways of the Wise: one last email after "Delete my account", saying it is done (Kunal, 2026-12-26).
-- * delete_my_account() keeps the address in goodbye_emails just long enough to send it: claim_goodbye_email() (service role
--   only) takes the row out as it reads it, so nothing of the person stays and a forged call can't mail anyone.
-- * The text is the "Account deleted" template in Admin portal -> Email -> Templates.
-- * A row that was never collected (the ping failed) is not sent late: it is removed by the next deletion or claim after an hour.
-- * Any error here is swallowed: deleting an account must never fail because of an email.
-- Safe to run more than once.

create table if not exists public.goodbye_emails (
  id uuid primary key default gen_random_uuid(),
  email text not null,
  created_at timestamptz not null default now()
);
alter table public.goodbye_emails enable row level security;  -- no policies on purpose
revoke all on public.goodbye_emails from anon, authenticated;

alter table public.email_templates drop constraint if exists email_templates_kind_check;
alter table public.email_templates add constraint email_templates_kind_check
  check (kind in ('signup','magiclink','recovery','invite','email_change','reauthentication','pilot_invite','welcome','account_deleted'));

insert into public.email_templates (kind, name, subject, html, default_subject, default_html, sort)
select 'account_deleted', 'Account deleted', s, h, s, h, 80 from (values (
'Your account for {{ .SiteName }} is deleted',
$tpl$<div style="margin:0;background:#fff7ec;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto;padding:28px 20px">
 <div style="background:#2a1b2e;border-radius:24px;padding:28px 24px;color:#f6eadb">
  <p style="margin:0;font-size:15px;line-height:1.3;font-weight:bold;color:#f6eadb">{{ .Logo }}{{ .SiteName }}</p>
  <h1 style="margin:14px 0 8px;font-size:28px;line-height:1.15;color:#ffd166">Your account is deleted</h1>
  <p style="margin:0 0 14px;font-size:16px;line-height:1.55">The account for {{ .Email }} is gone, with its name and picture, watch history, shares and feedback. This is the last email we send you.</p>
  <p style="margin:0;font-size:16px;line-height:1.55">Thank you for watching with us. You are welcome back any time with a new account.</p>
 </div>
 <p style="margin:16px 4px 0;font-size:13px;line-height:1.5;color:#7a6a78">Didn't delete it yourself? Reply to this email and tell us.</p>
 <!--wotw-footer-->
 <p style="margin:22px 4px 0;font-size:13px;line-height:1.5;color:#7a6a78">{{ .SiteName }}. {{ .Tagline }}<br><a href="https://waysofwise.com" style="color:#c2410c;text-decoration:none">waysofwise.com</a></p>
</div></div>$tpl$)) v(s, h)
on conflict (kind) do update set name = excluded.name, default_subject = excluded.default_subject, default_html = excluded.default_html, sort = excluded.sort;

-- For the send-email Edge Function only: hands out the address once and forgets it, or null.
create or replace function public.claim_goodbye_email(gid uuid) returns text
language plpgsql volatile security definer set search_path = '' as $$
declare e text;
begin
  delete from public.goodbye_emails where created_at < now() - interval '1 hour';
  delete from public.goodbye_emails g where g.id = gid returning lower(g.email) into e;
  return e;
end $$;
revoke execute on function public.claim_goodbye_email(uuid) from public, anon, authenticated;
grant execute on function public.claim_goodbye_email(uuid) to service_role;

-- as in 025, plus the goodbye
create or replace function public.delete_my_account(confirm text) returns boolean
language plpgsql volatile security definer set search_path = '' as $$
declare uid uuid := auth.uid(); mail text; gid uuid;
begin
  if uid is null then raise exception 'sign in first' using errcode = '42501'; end if;
  if confirm is distinct from 'DELETE' then raise exception 'type DELETE to confirm' using errcode = '22023'; end if;
  if public.is_admin() or exists (select 1 from public.admin_emails a join auth.users u on lower(u.email) = lower(a.email) where u.id = uid)
    then raise exception 'admin accounts cannot be deleted here' using errcode = '42501'; end if;
  select u.email into mail from auth.users u where u.id = uid;
  -- belt and braces: clear the viewer's rows by hand too, in case a table was made without the cascade
  delete from public.watch_progress where user_id = uid;
  delete from public.activity_days where user_id = uid;
  delete from public.offline_saves where user_id = uid;
  delete from public.share_opens where recipient_id = uid or sharer_id = uid;
  delete from public.shares where user_id = uid;
  delete from public.entitlements where user_id = uid;
  delete from public.signup_alerts where user_id = uid;
  delete from public.profiles where id = uid;
  delete from auth.users where id = uid;
  if mail is not null then
    begin
      delete from public.goodbye_emails where created_at < now() - interval '1 hour';
      insert into public.goodbye_emails (email) values (mail) returning id into gid;
      perform net.http_post(   -- goes out only once this deletion is really saved
        url := 'https://uunbndrocnohsicgiqdm.supabase.co/functions/v1/send-email',
        body := jsonb_build_object('kind', 'goodbye', 'id', gid),
        headers := '{"Content-Type": "application/json"}'::jsonb,
        timeout_milliseconds := 10000);
    exception when others then
      raise warning 'goodbye email not queued: %', sqlerrm;
    end;
  end if;
  return true;
end $$;
revoke all on function public.delete_my_account(text) from public, anon;
grant execute on function public.delete_my_account(text) to authenticated;
notify pgrst, 'reload schema';
