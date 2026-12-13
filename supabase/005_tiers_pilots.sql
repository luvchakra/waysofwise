-- The Ways of the Wise: offers and tiers, and Pilot invites.
-- * tiers: the kinds of access we offer. Pilot (by invite, every episode open) is on now. Free is on.
--   Paid tiers (Monthly, Annual, Family) are defined but stay off until payments are connected.
-- * invites: emails the admin invited, with their tier. An invite works the moment that person signs in
--   with that email (the email must be confirmed: magic link, Google, or a confirmed password sign-up).
--   No trigger is needed: is_member() looks the invite up by the signed-in email, so revoking is instant.
-- * Includes 004_paywall_all_series.sql (paywall switches for Vedas and Science), so it can run on its own.
-- Run after setup.sql, 002 and 003. Safe to run more than once.

-- ---------- 004: paywall switches for every series ----------
alter table public.paywall drop constraint if exists paywall_episode_id_check;
alter table public.paywall add constraint paywall_episode_id_check
  check (episode_id ~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3})$');

create or replace function public.set_paywall(flags jsonb) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare k text; v jsonb;
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  delete from public.paywall where true;
  for k, v in select * from jsonb_each(coalesce(flags, '{}'::jsonb)) loop
    if k ~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3})$' and ((v->>'video') = 'true' or (v->>'audio') = 'true') then
      insert into public.paywall (episode_id, video_locked, audio_locked)
      values (k, coalesce((v->>'video')::boolean,false), coalesce((v->>'audio')::boolean,false));
    end if;
  end loop;
  return public.get_paywall();
end $$;
revoke execute on function public.set_paywall(jsonb) from public, anon;
grant execute on function public.set_paywall(jsonb) to authenticated;

-- ---------- tiers ----------
create table if not exists public.tiers (
  id text primary key check (id ~ '^[a-z][a-z0-9_]{1,30}$'),
  name text not null check (char_length(name) <= 40),
  tagline text check (char_length(tagline) <= 140),
  kind text not null check (kind in ('invite','free','paid')),
  grants_all boolean not null default false,      -- every video and audio, whatever the paywall says
  price_minor integer check (price_minor is null or price_minor >= 0),
  currency text not null default 'INR',
  period text check (period in ('month','year')),
  enabled boolean not null default false,
  sort integer not null default 100,
  updated_at timestamptz not null default now()
);
alter table public.tiers enable row level security;
drop policy if exists "anyone reads tiers" on public.tiers;
create policy "anyone reads tiers" on public.tiers for select to anon, authenticated using (true);

insert into public.tiers (id, name, tagline, kind, grants_all, period, enabled, sort) values
  ('pilot',   'Pilot',   'Invited testers. Every video and audio in every series is open.', 'invite', true,  null,    true,  10),
  ('free',    'Free',    'Everything not behind the paywall. Sign in to keep your place.',  'free',   false, null,    true,  20),
  ('monthly', 'Monthly', 'Every episode, billed each month.',                               'paid',   true,  'month', false, 30),
  ('annual',  'Annual',  'Every episode for a year, at a lower price.',                     'paid',   true,  'year',  false, 40),
  ('family',  'Family',  'Every episode for the whole family, for a year.',                 'paid',   true,  'year',  false, 50)
on conflict (id) do nothing;

-- ---------- invites ----------
create table if not exists public.invites (
  id bigint generated always as identity primary key,
  email text not null unique check (email = lower(email) and email ~ '^[^@\s]+@[^@\s]+\.[^@\s]+$' and char_length(email) <= 200),
  tier_id text not null references public.tiers(id),
  note text check (char_length(note) <= 80),       -- admin-only label, e.g. "school pilot"
  access_until timestamptz,                         -- null: no end date
  invited_at timestamptz not null default now(),
  invited_by uuid references auth.users(id) on delete set null,
  revoked_at timestamptz
);
alter table public.invites enable row level security;  -- no policies: only the functions below touch it

-- The signed-in viewer's active invite tier (or null)
create or replace function public.my_invite_tier() returns text
language sql stable security definer set search_path = '' as $$
  select t.id from auth.users u
    join public.invites i on i.email = lower(u.email)
    join public.tiers t on t.id = i.tier_id
  where u.id = auth.uid() and u.email_confirmed_at is not null
    and i.revoked_at is null and (i.access_until is null or i.access_until > now()) and t.enabled
  order by t.sort limit 1
$$;

-- THE single subscriber check: admins, an active paid membership, or an active invite to an all-access tier
create or replace function public.is_member() returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (
    select 1 from public.profiles p where p.id = auth.uid()
      and (p.is_admin or (p.membership_status = 'active' and (p.member_until is null or p.member_until > now())))
  ) or coalesce((select t.grants_all from public.tiers t where t.id = public.my_invite_tier()), false)
$$;

create or replace function public.my_account() returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('signed_in', auth.uid() is not null, 'email', p.email, 'is_admin', coalesce(p.is_admin,false),
    'is_member', public.is_member(), 'membership_status', coalesce(p.membership_status,'none'), 'member_until', p.member_until,
    'tier', case when coalesce(p.is_admin,false) then 'admin' when it.id is not null then it.id
                 when p.membership_status = 'active' then coalesce(p.membership_plan, 'member') else 'free' end,
    'tier_name', it.name,
    'tier_until', (select i.access_until from public.invites i where i.email = lower(p.email) and i.revoked_at is null))
  from (select 1) x left join public.profiles p on p.id = auth.uid()
  left join public.tiers it on it.id = public.my_invite_tier()
$$;

-- ---------- admin functions ----------
create or replace function public.admin_tiers() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('id', t.id, 'name', t.name, 'tagline', t.tagline, 'kind', t.kind,
      'grants_all', t.grants_all, 'price_minor', t.price_minor, 'currency', t.currency, 'period', t.period, 'enabled', t.enabled,
      'people', (select count(*) from public.invites i where i.tier_id = t.id and i.revoked_at is null
                   and (i.access_until is null or i.access_until > now()))) order by t.sort)
    from public.tiers t), '[]'::jsonb);
end $$;

-- Paid tiers stay off until payments are connected
create or replace function public.admin_set_tier(tier text, turn_on boolean) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare k text;
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  select kind into k from public.tiers where id = tier;
  if k is null then raise exception 'no such tier' using errcode = '22023'; end if;
  if k = 'paid' and turn_on then raise exception 'paid tiers turn on when payments are connected' using errcode = '22023'; end if;
  update public.tiers set enabled = turn_on, updated_at = now() where id = tier;
  return public.admin_tiers();
end $$;

create or replace function public.admin_invites() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return coalesce((select jsonb_agg(jsonb_build_object('email', i.email, 'tier', i.tier_id, 'note', i.note,
      'invited_at', i.invited_at, 'until', i.access_until, 'revoked_at', i.revoked_at, 'last_seen', u.last_sign_in_at,
      'status', case when i.revoked_at is not null then 'revoked'
                     when i.access_until is not null and i.access_until <= now() then 'expired'
                     when u.email_confirmed_at is not null then 'joined' else 'invited' end)
      order by i.revoked_at is not null, i.invited_at desc)
    from public.invites i left join auth.users u on lower(u.email) = i.email), '[]'::jsonb);
end $$;

-- Invite (or re-invite) an email. days: access length, null for no end date.
create or replace function public.admin_invite(email text, tier text default 'pilot', days integer default null, note text default null) returns jsonb
language plpgsql security definer set search_path = '' as $$
declare e text := lower(btrim(email));
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  if e !~ '^[^@\s]+@[^@\s]+\.[^@\s]+$' or char_length(e) > 200 then raise exception 'that email does not look right' using errcode = '22023'; end if;
  if not exists (select 1 from public.tiers t where t.id = tier and t.kind = 'invite' and t.enabled) then
    raise exception 'that tier is not open for invites' using errcode = '22023'; end if;
  if days is not null and (days < 1 or days > 3650) then raise exception 'days must be 1 to 3650' using errcode = '22023'; end if;
  insert into public.invites as i (email, tier_id, note, access_until, invited_by)
  values (e, tier, nullif(left(btrim(coalesce(note, '')), 80), ''), case when days is null then null else now() + make_interval(days => days) end, auth.uid())
  on conflict on constraint invites_email_key do update set tier_id = excluded.tier_id, note = coalesce(excluded.note, i.note),
    access_until = excluded.access_until, invited_at = now(), invited_by = excluded.invited_by, revoked_at = null;
  return jsonb_build_object('email', e, 'tier', tier);
end $$;

create or replace function public.admin_revoke_invite(email text) returns boolean
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  update public.invites set revoked_at = now() where invites.email = lower(btrim(admin_revoke_invite.email)) and revoked_at is null;
  return found;
end $$;

revoke execute on function public.my_invite_tier(), public.admin_tiers(), public.admin_set_tier(text, boolean), public.admin_invites(),
  public.admin_invite(text, text, integer, text), public.admin_revoke_invite(text) from public, anon;
grant execute on function public.my_invite_tier(), public.admin_tiers(), public.admin_set_tier(text, boolean), public.admin_invites(),
  public.admin_invite(text, text, integer, text), public.admin_revoke_invite(text) to authenticated;
