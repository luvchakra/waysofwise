-- Paywall switches for every series: Whisker (ep05), Vedas (v01, s2e01) and Science (wos01).
-- Before this, the paywall table and set_paywall() only accepted Whisker ids (^ep[0-9]{2,3}$).
-- Safe to run more than once. Existing flags are kept.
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
