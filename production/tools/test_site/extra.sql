-- Only on the test database (production/tools/test_site.py). Never run this on the live one.
-- The test mailbox: the test copy of send-email saves every email here instead of sending it. Admins read it at /test-mail.
create schema if not exists test_site;
revoke all on schema test_site from public;
create table if not exists test_site.applied (file text primary key, sha text not null, at timestamptz not null default now());

create table if not exists public.test_mailbox (
  id bigint generated always as identity primary key,
  at timestamptz not null default now(),
  to_email text not null, subject text not null, html text not null
);
alter table public.test_mailbox enable row level security;  -- no policies on purpose
revoke all on public.test_mailbox from anon, authenticated;
grant select, insert, delete on public.test_mailbox to service_role;

create or replace function public.admin_test_mailbox() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return (select coalesce(jsonb_agg(to_jsonb(m) order by m.id desc), '[]'::jsonb)
    from (select * from public.test_mailbox x order by x.id desc limit 50) m);
end $$;
revoke execute on function public.admin_test_mailbox() from public, anon;
grant execute on function public.admin_test_mailbox() to authenticated;

-- which SQL files this database has, so the release pipeline can tell without a key (test_site.py applied). The files are public anyway.
create or replace function public.test_site_files() returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_object_agg(a.file, a.sha), '{}'::jsonb) from test_site.applied a;
$$;
revoke execute on function public.test_site_files() from public;
grant execute on function public.test_site_files() to anon, authenticated;
