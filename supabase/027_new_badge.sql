-- The Ways of the Wise: when each feature flag was switched on, for the "New episode" badge. Safe to run more than once.
-- Episodes carry "added" (UTC time they reached the site) in their series list and show a New episode badge for 7 days
-- after it (config.js WOTW.isNew). An episode behind a flag reaches viewers only when its flag goes on, so its 7 days
-- count from then. feature_flags.on_at keeps that moment: set when a flag goes from off to on, kept while it stays on
-- (saving it again doesn't restart the 7 days), cleared when it goes off.
alter table public.feature_flags add column if not exists on_at timestamptz;
update public.feature_flags set on_at = updated_at where enabled and on_at is null;
update public.feature_flags set on_at = null where not enabled and on_at is not null;

create or replace function public.feature_flags_stamp_on() returns trigger
language plpgsql set search_path = '' as $$
begin
  if new.enabled and (tg_op = 'INSERT' or not old.enabled) then new.on_at := now();
  elsif new.enabled then new.on_at := old.on_at;
  else new.on_at := null; end if;
  return new;
end $$;
drop trigger if exists feature_flags_stamp_on on public.feature_flags;
create trigger feature_flags_stamp_on before insert or update on public.feature_flags
  for each row execute function public.feature_flags_stamp_on();

-- {"<key>": "<UTC ISO time it went on>"} for each flag that is on. Every viewer, signed in or not; nothing secret.
create or replace function public.feature_flags_on_at() returns jsonb
language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_object_agg(f.key, to_char(coalesce(f.on_at, f.updated_at) at time zone 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS"Z"')), '{}'::jsonb)
  from public.feature_flags f where f.enabled
$$;
revoke execute on function public.feature_flags_on_at() from public;
grant execute on function public.feature_flags_on_at() to anon, authenticated;
