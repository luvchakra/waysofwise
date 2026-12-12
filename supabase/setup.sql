-- The Ways of the Wise: sign-in members, admin and paywall flags.
-- Run once in Supabase -> SQL Editor (project uunbndrocnohsicgiqdm). Safe to re-run: it skips what exists.

create table if not exists public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  email text,
  is_admin boolean not null default false,
  membership_status text not null default 'none' check (membership_status in ('none','active','past_due','cancelled')),
  membership_plan text,
  member_until timestamptz,
  payment_provider text check (payment_provider in ('razorpay','stripe','manual')),
  provider_customer_id text,
  provider_subscription_id text,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
alter table public.profiles enable row level security;
drop policy if exists "read own profile" on public.profiles;
create policy "read own profile" on public.profiles for select to authenticated using ((select auth.uid()) = id);

-- Emails that are admins (private: no policies, so the site cannot read it)
create table if not exists public.admin_emails (email text primary key);
alter table public.admin_emails enable row level security;
insert into public.admin_emails values ('luvchakra@gmail.com') on conflict do nothing;

create or replace function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  insert into public.profiles (id, email, is_admin)
  values (new.id, new.email, exists (select 1 from public.admin_emails a where lower(a.email) = lower(new.email)))
  on conflict (id) do nothing;
  return new;
end $$;
drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users for each row execute function public.handle_new_user();

create table if not exists public.paywall (
  episode_id text primary key check (episode_id ~ '^ep[0-9]{2,3}$'),
  video_locked boolean not null default false,
  audio_locked boolean not null default false,
  updated_at timestamptz not null default now()
);
alter table public.paywall enable row level security;
drop policy if exists "anyone reads paywall" on public.paywall;
create policy "anyone reads paywall" on public.paywall for select to anon, authenticated using (true);

create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = '' as $$
  select coalesce((select p.is_admin from public.profiles p where p.id = auth.uid()), false)
$$;

-- The single subscriber check: an active membership (admins always count)
create or replace function public.is_member() returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (
    select 1 from public.profiles p where p.id = auth.uid()
      and (p.is_admin or (p.membership_status = 'active' and (p.member_until is null or p.member_until > now())))
  )
$$;

create or replace function public.my_account() returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('signed_in', auth.uid() is not null, 'email', p.email, 'is_admin', coalesce(p.is_admin,false),
    'is_member', public.is_member(), 'membership_status', coalesce(p.membership_status,'none'), 'member_until', p.member_until)
  from (select 1) x left join public.profiles p on p.id = auth.uid()
$$;

create or replace function public.get_paywall() returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_object_agg(episode_id,
    jsonb_strip_nulls(jsonb_build_object('video', case when video_locked then true end, 'audio', case when audio_locked then true end))), '{}'::jsonb)
  from public.paywall where video_locked or audio_locked
$$;

-- Admins only: replace all flags with {"ep05": {"video": true, "audio": false}, ...}
create or replace function public.set_paywall(flags jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare k text; v jsonb;
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  delete from public.paywall where true;
  for k, v in select * from jsonb_each(coalesce(flags, '{}'::jsonb)) loop
    if k ~ '^ep[0-9]{2,3}$' and ((v->>'video') = 'true' or (v->>'audio') = 'true') then
      insert into public.paywall (episode_id, video_locked, audio_locked)
      values (k, coalesce((v->>'video')::boolean,false), coalesce((v->>'audio')::boolean,false));
    end if;
  end loop;
  return public.get_paywall();
end $$;

revoke execute on function public.set_paywall(jsonb) from public, anon;
grant execute on function public.set_paywall(jsonb) to authenticated;
revoke execute on function public.handle_new_user() from public, anon, authenticated;

-- If the admin already signed in before this ran:
update public.profiles set is_admin = true where lower(email) in (select lower(email) from public.admin_emails);
