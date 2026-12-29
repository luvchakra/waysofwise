-- 041: the list of emails the site sends its owner, for the WonderApps portal (the founder, 2026-12-27). Safe to run more than once.
-- * Who gets those emails is set in the portal; send-email asks it before each one and falls back to public.admin_emails.
-- * Once a day the "Site awake" job asks send-email to tell the portal which emails there are. claim_email_list() (service role only)
--   gives the starting addresses, once an hour at most, so forged calls can't flood the portal.
alter table public.email_settings add column if not exists email_list_at timestamptz;

create or replace function public.claim_email_list() returns jsonb
language plpgsql volatile security definer set search_path = '' as $$
begin
  update public.email_settings s set email_list_at = now()
    where s.id = 1 and (s.email_list_at is null or s.email_list_at < now() - interval '1 hour');
  if not found then return null; end if;
  return (select coalesce(jsonb_agg(lower(a.email) order by a.email), '[]'::jsonb) from public.admin_emails a);
end $$;
revoke execute on function public.claim_email_list() from public, anon, authenticated;
grant execute on function public.claim_email_list() to service_role;
notify pgrst, 'reload schema';
