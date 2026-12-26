-- The Ways of the Wise: where new members come from (WISE-56). Adds only; safe to run more than once.
-- * One record per account, written once at joining and never changed: what kind of place (source), the link's own tags
--   (medium, campaign) and the first public page opened (landing). Never an address, a search, a device, or anything about a child.
--   What the browser sends is in source.js; the same rules are checked again here. It is on /privacy: keep the two the same.
-- * Email sign-ups carry it with the sign-up itself (the link in the email may be opened on another device); the trigger moves it
--   here, out of the sign-in data. Google sign-ups call save_member_source() once, right after the first sign-in.
-- * No record means unknown. Nothing here may ever stop or slow a sign-up: every error is swallowed.
-- * WonderApps' portal reads totals only, through one view, with a role that can read nothing else. Keep the names; only add columns.

create table if not exists public.member_sources (
  user_id uuid primary key references auth.users(id) on delete cascade,
  source text not null check (source in ('google','search','ai','youtube','instagram','facebook','linkedin','whatsapp','x','reddit','email','wonderapps','share','other','direct')),
  medium text not null default '' check (medium ~ '^[a-z0-9-]{0,40}$'),
  campaign text not null default '' check (campaign ~ '^[a-z0-9-]{0,40}$'),
  landing text not null check (landing in ('/','/parents','/privacy','/terms','/account','/invite','/e','other')),
  created_at timestamptz not null default now()
);
alter table public.member_sources enable row level security;  -- no policies on purpose
revoke all on public.member_sources from anon, authenticated;

-- The one place that writes. Anything that doesn't fit is left out; without a known source nothing is saved.
create or replace function public.keep_member_source(uid uuid, j jsonb) returns void
language plpgsql volatile security definer set search_path = '' as $$
begin
  if jsonb_typeof(j) is distinct from 'object' then return; end if;
  insert into public.member_sources (user_id, source, medium, campaign, landing)
  select u.id, j->>'source',
    case when j->>'medium' ~ '^[a-z0-9-]{1,40}$' then j->>'medium' else '' end,
    case when j->>'campaign' ~ '^[a-z0-9-]{1,40}$' then j->>'campaign' else '' end,
    case when j->>'landing' in ('/','/parents','/privacy','/terms','/account','/invite','/e') then j->>'landing' else 'other' end
  from auth.users u where u.id = uid and u.created_at > now() - interval '24 hours'
    and j->>'source' in ('google','search','ai','youtube','instagram','facebook','linkedin','whatsapp','x','reddit','email','wonderapps','share','other','direct')
  on conflict (user_id) do nothing;
exception when others then
  raise warning 'member source not saved: %', sqlerrm;
end $$;
revoke execute on function public.keep_member_source(uuid, jsonb) from public, anon, authenticated;

create or replace function public.take_member_source() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  perform public.keep_member_source(new.id, new.raw_user_meta_data->'join_source');
  begin   -- no second copy in the sign-in data
    update auth.users set raw_user_meta_data = raw_user_meta_data - 'join_source' where id = new.id;
  exception when others then
    raise warning 'join_source not cleared: %', sqlerrm;
  end;
  return new;
exception when others then
  raise warning 'member source skipped: %', sqlerrm;
  return new;
end $$;
revoke execute on function public.take_member_source() from public, anon, authenticated;
drop trigger if exists on_auth_user_source on auth.users;
create trigger on_auth_user_source after insert on auth.users for each row
  when (new.raw_user_meta_data ? 'join_source') execute function public.take_member_source();

-- the sign-in server writes its own copy of that data again while someone joins or asks for a link: leave ours out each time
create or replace function public.drop_join_source() returns trigger
language plpgsql set search_path = '' as $$
begin new.raw_user_meta_data := new.raw_user_meta_data - 'join_source'; return new; end $$;
revoke execute on function public.drop_join_source() from public, anon, authenticated;
drop trigger if exists on_auth_user_source_copy on auth.users;
create trigger on_auth_user_source_copy before update of raw_user_meta_data on auth.users for each row
  when (new.raw_user_meta_data ? 'join_source') execute function public.drop_join_source();

create or replace function public.save_member_source(source text, medium text, campaign text, landing text) returns void
language sql volatile security definer set search_path = '' as $$
  select public.keep_member_source(auth.uid(), jsonb_build_object('source', source, 'medium', medium, 'campaign', campaign, 'landing', landing))
$$;
revoke execute on function public.save_member_source(text, text, text, text) from public, anon;
grant execute on function public.save_member_source(text, text, text, text) to authenticated;

-- ---------- WonderApps' portal ----------
-- The role can't log in until someone sets that up, with a password, straight in the database: never in a file or a chat.
do $$ begin
  if not exists (select 1 from pg_roles where rolname = 'wonderapps_dashboard') then create role wonderapps_dashboard nologin; end if;
end $$;
alter role wonderapps_dashboard set default_transaction_read_only = on;
create schema if not exists wonderapps_dashboard;   -- not one of the schemas the public API serves
revoke all on schema wonderapps_dashboard from public, anon, authenticated;
grant usage on schema wonderapps_dashboard to wonderapps_dashboard;

-- accounts to leave out of the portal's numbers, such as our own test ones: ids only, never an email. The portal's role can't read it.
create table if not exists wonderapps_dashboard.excluded_accounts (
  account_id text primary key, note text, added_at timestamptz not null default now()
);
alter table wonderapps_dashboard.excluded_accounts enable row level security;  -- no policies on purpose
revoke all on wonderapps_dashboard.excluded_accounts from public, anon, authenticated, wonderapps_dashboard;

-- Who counts (the same in all of WonderApps' apps): a grown-up's account that can be used (email confirmed, or Google), once, on the
-- India day it became usable. Not: admins, addresses that can't be real, accounts on the list above. Deleted accounts are gone.
create or replace view wonderapps_dashboard.new_members_by_source as
  select (u.email_confirmed_at at time zone 'Asia/Kolkata')::date as day, coalesce(s.source, 'unknown') as source, coalesce(s.medium, '') as medium,
    coalesce(s.campaign, '') as campaign, coalesce(s.landing, '') as landing, count(*)::integer as members
  from public.profiles p join auth.users u on u.id = p.id left join public.member_sources s on s.user_id = p.id
  where u.email_confirmed_at is not null and not p.is_admin
    and not exists (select 1 from public.admin_emails a where lower(a.email) = lower(u.email))
    and coalesce(u.email, '') !~* '(@|\.)example\.(com|org|net)$|(@|\.)(example|test|invalid|localhost)$'
    and not exists (select 1 from wonderapps_dashboard.excluded_accounts x where x.account_id = u.id::text)
  group by 1, 2, 3, 4, 5;
revoke all on wonderapps_dashboard.new_members_by_source from public, anon, authenticated;
grant select on wonderapps_dashboard.new_members_by_source to wonderapps_dashboard;
notify pgrst, 'reload schema';
