-- 034: robot check on joining, logging in and sign-in emails (WISE-20). Safe to run more than once.
-- Cloudflare Turnstile (free). Its public site key is kept here, set in Admin -> Settings; while it is empty the site sends
-- no check. The matching secret key goes into Supabase (Authentication -> Attack Protection), never here.
alter table public.app_settings add column if not exists robot_key text not null default '' check (robot_key ~ '^[A-Za-z0-9_-]{0,100}$');

-- public on purpose: the log-in page needs it before anyone is signed in
create or replace function public.robot_key() returns text
language sql stable security definer set search_path = '' as $$
  select coalesce((select s.robot_key from public.app_settings s where s.id = 1), '')
$$;

create or replace function public.admin_set_robot_key(site_key text) returns text
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  if coalesce(site_key, '') !~ '^(0x[A-Za-z0-9_-]{10,98})?$' then raise exception 'a site key starts with 0x' using errcode = '22023'; end if;
  update public.app_settings s set robot_key = coalesce(site_key, ''), updated_at = now(), updated_by = auth.uid() where s.id = 1;
  return public.robot_key();
end $$;

revoke execute on function public.admin_set_robot_key(text) from public, anon;
grant execute on function public.robot_key() to anon, authenticated;
grant execute on function public.admin_set_robot_key(text) to authenticated;
