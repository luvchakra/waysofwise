-- The Ways of Money (series key mon, episode ids mon01..mon30): lets the database save progress, likes
-- and shares for mon.. ids, and counts them as their own series ('mon') in Admin -> Usage and Planning.
-- Short version: part 1 widens the four id checks; part 2 patches the six functions as they are in the
-- database, adding mon to their id list (and 'mon' to the series names), so nothing newer is lost.
-- Safe to run more than once. Run after 022.

-- ---------- part 1: id checks on the four tables ----------
alter table public.paywall drop constraint if exists paywall_episode_id_check;
alter table public.paywall add constraint paywall_episode_id_check check (episode_id ~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3}|sci[0-9]{2,3}|eng[0-9]{2,3}|cmp[0-9]{2,3}|num[0-9]{2,3}|mon[0-9]{2,3})$');
alter table public.watch_progress drop constraint if exists watch_progress_episode_id_check;
alter table public.watch_progress add constraint watch_progress_episode_id_check check (episode_id ~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3}|sci[0-9]{2,3}|eng[0-9]{2,3}|cmp[0-9]{2,3}|num[0-9]{2,3}|mon[0-9]{2,3})$');
alter table public.share_opens drop constraint if exists share_opens_episode_id_check;
alter table public.share_opens add constraint share_opens_episode_id_check check (episode_id ~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3}|sci[0-9]{2,3}|eng[0-9]{2,3}|cmp[0-9]{2,3}|num[0-9]{2,3}|mon[0-9]{2,3})$');
alter table public.shares drop constraint if exists shares_episode_id_check;
alter table public.shares add constraint shares_episode_id_check check (episode_id ~ '^(ep[0-9]{2,3}|v[0-9]{2}|s[0-9]{1,2}e[0-9]{2}|wos[0-9]{2,3}|sci[0-9]{2,3}|eng[0-9]{2,3}|cmp[0-9]{2,3}|num[0-9]{2,3}|mon[0-9]{2,3})$');

-- ---------- part 2: the six functions (skips any that already know mon) ----------
do $patch$
declare f record; def text;
begin
  for f in select p.oid from pg_proc p
           where p.pronamespace = 'public'::regnamespace
             and p.proname in ('set_paywall', 'save_progress', 'note_share', 'claim_share', 'admin_usage', 'admin_planning')
  loop
    def := pg_get_functiondef(f.oid);
    continue when def like '%mon[0-9]{2,3}%' or def like '%''^mon''%';
    def := replace(def, 'num[0-9]{2,3})$', 'num[0-9]{2,3}|mon[0-9]{2,3})$');
    def := regexp_replace(def, '(\S+) ~ ''\^num'' then ''num'' else', '\1 ~ ''^num'' then ''num'' when \1 ~ ''^mon'' then ''mon'' else', 'g');
    execute def;
  end loop;
end $patch$;

-- ---------- check (changes nothing): every row should say true ----------
-- select 'table ' || conrelid::regclass::text as what, pg_get_constraintdef(oid) like '%mon[0-9]%' as knows_money
-- from pg_constraint where connamespace = 'public'::regnamespace and conname like '%episode_id_check'
-- union all
-- select 'function ' || proname, prosrc like '%mon[0-9]{2,3}%' or prosrc like '%''^mon''%'
-- from pg_proc where pronamespace = 'public'::regnamespace
--   and proname in ('set_paywall', 'save_progress', 'note_share', 'claim_share', 'admin_usage', 'admin_planning')
-- order by 1;
