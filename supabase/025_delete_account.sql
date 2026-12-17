-- 025: viewers can delete their own account (Account page -> "Delete my account", behind a grown-up check).
-- delete_my_account('DELETE') removes the signed-in user from auth.users. Everything of theirs goes with it through
-- "on delete cascade": profiles (name, membership), watch_progress, activity_days, shares, share_opens, entitlements,
-- offline_saves, signup_alerts, and Supabase's own sessions/identities. Rows that only name them as the admin who
-- changed a setting (updated_by, invited_by) are set to null. Pilot invites are the admin's records (by email) and stay.
-- Admin accounts can't delete themselves here, so the site never loses its last admin by a stray tap.
-- Run once in Supabase -> SQL Editor. Safe to run again.
create or replace function public.delete_my_account(confirm text) returns boolean
language plpgsql volatile security definer set search_path = '' as $$
declare uid uuid := auth.uid();
begin
  if uid is null then raise exception 'sign in first' using errcode = '42501'; end if;
  if confirm is distinct from 'DELETE' then raise exception 'type DELETE to confirm' using errcode = '22023'; end if;
  if public.is_admin() or exists (select 1 from public.admin_emails a join auth.users u on lower(u.email) = lower(a.email) where u.id = uid)
    then raise exception 'admin accounts cannot be deleted here' using errcode = '42501'; end if;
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
  return true;
end $$;
revoke all on function public.delete_my_account(text) from public, anon;
grant execute on function public.delete_my_account(text) to authenticated;
