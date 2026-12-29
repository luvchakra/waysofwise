-- 044: members answer the updated privacy page (the founder, 2026-12-29: "ok update privacy page"). Safe to run more than once.
-- * Someone who joined with Google only is asked on the site whether their name and email may show in our team's list of accounts
--   (users_list). Until they say yes both stay empty; "no" or no answer changes nothing else, and Account can change it any time.
-- * Everyone else who joined before the change is told once. Answers are saved with the date of the page they were given to.
create table if not exists public.privacy_answers (
  user_id uuid primary key references auth.users(id) on delete cascade,
  page date not null, agreed boolean not null, answered_at timestamptz not null default now()
);
alter table public.privacy_answers enable row level security;  -- no policies: only the functions below touch it
revoke all on public.privacy_answers from public, anon, authenticated;

-- The "Last updated" date on /privacy that people are asked about. Change it only when members have to be asked or told again.
create or replace function public.privacy_page() returns date language sql immutable set search_path = '' as $$ select date '2026-12-29' $$;
revoke execute on function public.privacy_page() from public, anon, authenticated;

create or replace function public.joined_with_google_only(uid uuid) returns boolean
language sql stable security definer set search_path = '' as $$
  select exists (select 1 from auth.identities i where i.user_id = uid and i.provider = 'google')
    and not exists (select 1 from auth.identities i where i.user_id = uid and i.provider = 'email')
$$;
revoke execute on function public.joined_with_google_only(uuid) from public, anon, authenticated;

create or replace function public.answer_privacy(agree boolean) returns text
language plpgsql volatile security definer set search_path = '' as $$
declare uid uuid := auth.uid();
begin
  if uid is null then raise exception 'sign in first' using errcode = '42501'; end if;
  if agree is null then raise exception 'yes or no' using errcode = '22023'; end if;
  insert into public.privacy_answers as a (user_id, page, agreed) values (uid, public.privacy_page(), agree)
    on conflict (user_id) do update set page = excluded.page, agreed = excluded.agreed, answered_at = now();
  return case when agree then 'yes' else 'no' end;
end $$;
revoke execute on function public.answer_privacy(boolean) from public, anon;
grant execute on function public.answer_privacy(boolean) to authenticated;

-- my_account (latest: here, before that 005): "privacy" is ask, yes or no for someone who joined with Google only, tell for
-- someone else who joined before the change and hasn't seen it, and null when there is nothing to show
create or replace function public.my_account() returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('signed_in', auth.uid() is not null, 'email', p.email, 'is_admin', coalesce(p.is_admin,false),
    'is_member', public.is_member(), 'membership_status', coalesce(p.membership_status,'none'), 'member_until', p.member_until,
    'tier', case when coalesce(p.is_admin,false) then 'admin' when it.id is not null then it.id
                 when p.membership_status = 'active' then coalesce(p.membership_plan, 'member') else 'free' end,
    'tier_name', it.name,
    'tier_until', (select i.access_until from public.invites i where i.email = lower(p.email) and i.revoked_at is null),
    'privacy', case when p.id is null or p.is_admin then null
      when public.joined_with_google_only(p.id) then case when a.page is distinct from public.privacy_page() then 'ask' when a.agreed then 'yes' else 'no' end
      when a.page is distinct from public.privacy_page() and (p.created_at at time zone 'Asia/Kolkata')::date <= public.privacy_page() then 'tell' end)
  from (select 1) x left join public.profiles p on p.id = auth.uid()
  left join public.privacy_answers a on a.user_id = p.id
  left join public.tiers it on it.id = public.my_invite_tier()
$$;

-- ---------- the list of accounts: as in 043, now with the name and email of Google members who said yes ----------
create or replace view wonderapps_dashboard.users_list as
  select m.id::text as id, case when i.by_email or c.agreed then coalesce(nullif(btrim(p.display_name), ''), case when not i.by_email then nullif(btrim(u.raw_user_meta_data->>'full_name'), '') end) end as name,
    case when i.by_email or c.agreed then u.email::text end as email, u.email_confirmed_at as joined_at,
    greatest(w.last_at, u.last_sign_in_at) as last_seen_at, i.methods as sign_in_method, coalesce(s.source, 'unknown') as source, x.plan,
    case when u.banned_until > now() then 'blocked' else 'active' end as status,
    jsonb_strip_nulls(jsonb_build_object(
      'Email confirmed', 'Yes', 'Story language', l.lang,
      'Episodes started', coalesce(w.started, 0), 'Episodes finished', coalesce(w.finished, 0), 'Minutes watched (estimate)', coalesce(w.minutes, 0),
      'Days active', (select count(*) from public.activity_days a where a.user_id = m.id),
      'Episodes shared', (select count(*) from public.shares h where h.user_id = m.id),
      'Feedback sent', (select count(*) from public.feedback f where f.user_id = m.id),
      'Came by', nullif(s.medium, ''), 'Campaign', nullif(s.campaign, ''), 'First page', nullif(s.landing, ''),
      'Access until', to_char(x.until at time zone 'Asia/Kolkata', 'YYYY-MM-DD'))) as details
  from wonderapps_dashboard.counted_members m join public.profiles p on p.id = m.id join auth.users u on u.id = m.id
  left join public.member_sources s on s.user_id = m.id
  left join public.privacy_answers c on c.user_id = m.id
  left join lateral (select string_agg(distinct initcap(d.provider), ' and ') as methods, bool_or(d.provider = 'email') as by_email from auth.identities d where d.user_id = m.id) i on true
  left join lateral (select max(y.last_watched_at) as last_at, count(*) as started, count(*) filter (where y.completed) as finished,
      round(sum(case when y.completed then coalesce(y.duration_s, y.position_s) else y.position_s end) / 60)::integer as minutes
    from public.watch_progress y where y.user_id = m.id) w on true
  left join lateral (select case y.lang when 'en' then 'English' when 'hi' then 'Hindi' else y.lang end as lang from public.watch_progress y
    where y.user_id = m.id and y.lang is not null order by y.last_watched_at desc limit 1) l on true
  left join lateral (select t.name, v.access_until from public.invites v join public.tiers t on t.id = v.tier_id
    where lower(v.email) = m.email and v.revoked_at is null and (v.access_until is null or v.access_until > now()) and t.enabled limit 1) v on true
  cross join lateral (select p.membership_status = 'active' and (p.member_until is null or p.member_until > now()) as paid) k
  cross join lateral (select case when k.paid then coalesce(p.membership_plan, 'member') else coalesce(v.name, 'free') end as plan,
    case when k.paid then p.member_until else v.access_until end as until) x
  where not exists (select 1 from wonderapps_dashboard.left_out o where o.id = m.id::text);
revoke all on wonderapps_dashboard.users_list from public, anon, authenticated, service_role;
grant select on wonderapps_dashboard.users_list to wonderapps_dashboard;
notify pgrst, 'reload schema';
