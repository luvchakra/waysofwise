-- 037: the bright Feedback button on every page, with a switch in Admin -> Feedback (WISE-26). Safe to run more than once.
-- On unless an admin switches it off. The feedback page itself and its quiet links (Account, Home, the player's gear) always stay.
alter table public.app_settings add column if not exists feedback_button boolean not null default true;

-- public on purpose, like robot_key(): the pages ask with the site's public key (config.js), so an old sign-in never delays them
create or replace function public.feedback_button() returns boolean
language sql stable security definer set search_path = '' as $$
  select coalesce((select s.feedback_button from public.app_settings s where s.id = 1), true)
$$;

create or replace function public.admin_set_feedback_button(show_it boolean) returns boolean
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  if show_it is null then raise exception 'on or off' using errcode = '22023'; end if;
  update public.app_settings s set feedback_button = show_it, updated_at = now(), updated_by = auth.uid() where s.id = 1;
  return public.feedback_button();
end $$;

revoke execute on function public.admin_set_feedback_button(boolean) from public, anon;
grant execute on function public.feedback_button() to anon, authenticated;
grant execute on function public.admin_set_feedback_button(boolean) to authenticated;
notify pgrst, 'reload schema';
