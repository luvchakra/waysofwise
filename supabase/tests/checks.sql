-- Checks on the throwaway database that run.sh builds. All people here are made up. Run by run.sh, never on the live project.
\set QUIET on
\t on
\a
\o /dev/null
create schema t;
grant usage on schema t to public;

-- Run a query as a visitor ('anon'), or as the signed-in person with this email, the way the site's requests arrive
create function t.become(who text) returns void language plpgsql as $$
begin
  perform set_config('request.jwt.claims', case when who = 'anon' then '' else
    (select jsonb_build_object('sub', u.id, 'role', 'authenticated')::text from auth.users u where u.email = who) end, true);
  if who <> 'anon' and coalesce(current_setting('request.jwt.claims'), '') = '' then raise exception 'no test person %', who; end if;
  execute 'set local role ' || case when who = 'anon' then 'anon' else 'authenticated' end;
end $$;
create function t.run(who text, q text) returns text language plpgsql as $$
declare r text;
begin
  perform t.become(who); execute q into r; reset role; perform set_config('request.jwt.claims', '', true);
  return r;
end $$;
create function t.is(what text, got text, want text) returns void language plpgsql as $$
begin
  if got is distinct from want then raise exception 'FAILED: %: expected %, got %', what, coalesce(want, 'nothing'), coalesce(got, 'nothing'); end if;
  raise notice 'ok   %', what;
end $$;
-- the query must be turned away with this error code (42501: not allowed)
create function t.refused(what text, who text, q text, code text default '42501') returns void language plpgsql as $$
declare got text := 'no error';
begin
  begin perform t.run(who, q); exception when others then got := sqlstate; end;   -- the error also undoes the role change
  if got <> code then raise exception 'FAILED: %: expected refusal %, got %', what, code, got; end if;
end $$;

-- ---------- people ----------
insert into public.admin_emails values ('boss@example.test');
insert into auth.users (email, email_confirmed_at, raw_app_meta_data) values
  ('boss@example.test', now(), '{"provider":"email"}'), ('asha@example.test', now(), '{"provider":"google"}'),
  ('ravi@example.test', now(), '{"provider":"email"}'), ('unconfirmed@example.test', null, '{"provider":"email"}');
insert into auth.identities (user_id, provider) select id, 'email' from auth.users;

select t.is('joining makes a profile for each person', (select count(*)::text from public.profiles where share_code is not null), '4');
select t.is('only an address on the admin list becomes an admin', (select string_agg(email, ',') from public.profiles where is_admin), 'boss@example.test');
select t.is('joining asks for one alert each, and one welcome once confirmed',
  (select string_agg(k || ' ' || n, ', ' order by k) from (select body->>'kind' k, count(*) n from net.calls group by 1) x), 'new_user 4, welcome 3');

-- ---------- what the site calls exists, and strangers can't call more than they should ----------
select t.is('every database function the site calls exists',
  (select string_agg(c, ', ') from regexp_split_to_table(:'calls', '\s+') c
    where c <> '' and not exists (select 1 from pg_proc where pronamespace = 'public'::regnamespace and proname = c)), null);

-- Functions a signed-out visitor may start. The worker ones need the worker's token or an admin. Adding a name here is
-- a decision: a new function that shows up in this check probably forgot "revoke execute ... from public, anon".
select t.is('signed-out visitors can start only the listed functions',
  (select string_agg(p.proname, ', ' order by p.proname) from pg_proc p
    where p.pronamespace = 'public'::regnamespace and p.prorettype <> 'trigger'::regtype and has_function_privilege('anon', p.oid, 'execute')
      and p.proname <> all (array['get_paywall', 'feature_flags', 'feature_flags_on_at', 'branding', 'branding_file', 'is_admin', 'is_member', 'my_account', 'robot_key', 'feedback_button',
        'worker_ok', 'worker_voice_key', 'admin_worker_status', 'admin_worker_off'])), null);
select t.is('signed-in viewers can''t start the server-only functions',
  (select string_agg(n, ', ') from unnest(array['email_settings_secret()', 'claim_signup_alert(uuid)', 'claim_welcome_email(uuid)', 'claim_goodbye_email(uuid)', 'claim_error_alert(text,text,text,text)', 'claim_feedback_alert(bigint)', 'claim_email_list()', 'claim_customer_tickets()', 'customer_ticket_done(uuid,text,integer)', 'customer_ticket_forgotten(uuid)', 'check_branding(jsonb)', 'start_deploy()', 'usage_is_admin(uuid)', 'site_stats()', 'privacy_page()', 'joined_with_google_only(uuid)', 'second_step_ok()', 'new_share_code()', 'keep_member_source(uuid,jsonb)', 'take_member_source()']) n
    where has_function_privilege('authenticated', ('public.' || n)::regprocedure, 'execute')), null);

do $$
declare f record; n int := 0; q text;
begin
  for f in select p.proname, (select string_agg('null::' || format_type(a, null), ', ' order by i) from unnest(p.proargtypes::oid[]) with ordinality x(a, i)) args
    from pg_proc p where p.pronamespace = 'public'::regnamespace and (p.proname like 'admin\_%' or p.proname = 'set_paywall')
  loop
    q := format('select public.%I(%s)::text', f.proname, coalesce(f.args, ''));
    perform t.refused(f.proname || ' for a viewer', 'asha@example.test', q);
    perform t.refused(f.proname || ' signed out', 'anon', q);
    n := n + 1;
  end loop;
  if n < 23 then raise exception 'FAILED: found only % admin functions', n; end if;
  raise notice 'ok   all % admin functions turn away viewers and signed-out visitors', n;
end $$;

-- ---------- tables ----------
select t.is('row-level security is on for every table',
  (select string_agg(relname, ', ') from pg_class where relnamespace = 'public'::regnamespace and relkind in ('r', 'p') and not relrowsecurity), null);
select t.is('no table has an access policy beyond the listed ones',
  (select string_agg(tablename || ': ' || policyname, ', ') from pg_policies where schemaname = 'public' and tablename || ':' || cmd not in
    ('entitlements:SELECT', 'paywall:SELECT', 'profiles:SELECT', 'share_opens:SELECT', 'shares:SELECT', 'tiers:SELECT', 'watch_progress:SELECT', 'watch_progress:DELETE')), null);

-- ---------- every published episode works with progress, the paywall and sharing ----------
\set lists `cat "$WOTW_LISTS"`
create table t.eps as select distinct e->>'id' id from jsonb_array_elements(:'lists'::jsonb) l, jsonb_array_elements(l) e;
grant select on t.eps to public;
select t.is('the episode lists were read', ((select count(*) from t.eps where id is not null) > 200)::text, 'true');

select t.run('asha@example.test', $$select count(public.save_progress(b)) from (select jsonb_agg(jsonb_build_object('id', id, 'p', 10, 'd', 100)) b
  from (select id, row_number() over (order by id) / 100 g from t.eps) x group by g) y$$);
select t.is('watching progress saves for every episode of every series',
  (select string_agg(id, ', ') from t.eps where id not in (select episode_id from public.watch_progress)), null);
select t.run('boss@example.test', $$select public.set_paywall((select jsonb_object_agg(id, '{"video":true}'::jsonb) from t.eps))$$);
select t.is('the paywall can lock every episode of every series', (select string_agg(id, ', ') from t.eps where id not in (select episode_id from public.paywall)), null);
select t.is('signed-out visitors can read which episodes are locked', t.run('anon', $$select (public.get_paywall() -> 'ep05')::text$$), '{"video": true}');
select t.run('asha@example.test', $$select count(public.note_share(id)) from t.eps$$);
select t.is('every episode can be shared', (select string_agg(id, ', ') from t.eps where id not in (select episode_id from public.shares)), null);
select t.run('ravi@example.test', format($$select count(public.claim_share(%L, id, 5)) from t.eps$$, (select share_code from public.profiles where email = 'asha@example.test')));
select t.is('every shared episode reaches the other viewer', (select string_agg(id, ', ') from t.eps where id not in (select episode_id from public.share_opens)), null);

-- ---------- one viewer never sees or changes another's things ----------
select t.is('a viewer''s library has their own history only', t.run('ravi@example.test', $$select jsonb_array_length(public.my_library() -> 'history')::text$$), '0');
select t.is('a shared episode never says who sent it',
  (t.run('ravi@example.test', $$select public.my_library() ->> 'shared_with_me'$$) ~ 'asha|"from"')::text, 'false');
select t.is('a viewer reads only their own profile', t.run('ravi@example.test', 'select string_agg(email, '','') from public.profiles'), 'ravi@example.test');
select t.is('a viewer reads none of another''s progress', t.run('ravi@example.test', 'select count(*)::text from public.watch_progress'), '0');
select t.is('signed-out visitors read no profiles', t.run('anon', 'select count(*)::text from public.profiles'), '0');
select t.run('ravi@example.test', 'with x as (delete from public.watch_progress returning 1) select count(*) from x');
select t.is('a viewer can''t delete another''s progress', ((select count(*) from public.watch_progress) = (select count(*) from t.eps))::text, 'true');
select t.run('ravi@example.test', $$with x as (update public.profiles set is_admin = true, membership_status = 'active' returning 1) select count(*) from x$$);
select t.is('a viewer can''t make themselves an admin or a member', t.run('ravi@example.test', 'select (public.is_admin() or public.is_member())::text'), 'false');
select t.refused('adding an admin email', 'ravi@example.test', $$insert into public.admin_emails values ('ravi@example.test') returning email$$);
select t.refused('giving yourself a purchase', 'ravi@example.test', $$insert into public.entitlements (user_id, kind, item_id) values (auth.uid(), 'season', 'whisker:1') returning item_id$$);
select t.refused('inviting yourself', 'ravi@example.test', $$insert into public.invites (email, tier_id) values ('ravi@example.test', 'pilot') returning email$$);
select t.refused('unlocking an episode', 'ravi@example.test', $$insert into public.paywall (episode_id) values ('ep99') returning episode_id$$);
select t.refused('saving progress signed out', 'anon', $$select public.save_progress('[]')$$);

-- ---------- cleared history stays cleared, on every device ----------
create function t.saw(p int, mins int) returns text language sql as $$   -- Ravi watched ep01 up to p seconds, this many minutes from now
  select t.run('ravi@example.test', format('select public.save_progress(%L)::text',
    jsonb_build_array(jsonb_build_object('id', 'ep01', 'p', p, 'd', 100, 't', (extract(epoch from now()) * 1000)::bigint + mins * 60000)))) $$;
create function t.hist() returns text language sql as $$
  select t.run('ravi@example.test', $q$select jsonb_array_length(public.my_library() -> 'history') || ' shown, removed ' || (public.my_progress() #>> '{ep01,4}')
    || ', at ' || (public.my_progress() #>> '{ep01,0}')$q$) $$;
select t.saw(10, -30);
select t.is('a watched episode is in the history', t.hist(), '1 shown, removed 0, at 10');
select t.run('ravi@example.test', 'select public.hide_history()::text');
select t.is('clearing the history hides it for every device and keeps the resume point', t.hist(), '0 shown, removed 1, at 10');
select t.is('clearing touches nobody else''s history', ((select count(*) from public.watch_progress where hidden and user_id <>
  (select id from auth.users where email = 'ravi@example.test')))::text, '0');
select t.saw(20, -5);
select t.is('an older position arriving late doesn''t bring it back', t.hist(), '0 shown, removed 1, at 20');
update public.watch_progress set hidden_at = null where hidden;
select t.saw(5, -20);
select t.is('nor for history cleared before the time was kept', t.hist(), '0 shown, removed 1, at 20');
update public.watch_progress set hidden_at = now() - interval '1 minute' where hidden;
select t.saw(30, 0);
select t.is('watching it again shows it again', t.hist(), '1 shown, removed 0, at 30');
delete from public.watch_progress where user_id = (select id from auth.users where email = 'ravi@example.test');

-- ---------- who counts as a member ----------
select t.is('a Pilot invite opens everything', (t.run('boss@example.test', $$select public.admin_invite('Ravi@Example.test', 'pilot', 30)$$) is not null)::text
  || t.run('ravi@example.test', 'select public.is_member()::text'), 'truetrue');
select t.run('boss@example.test', $$select public.admin_revoke_invite('ravi@example.test')$$);
select t.is('taking the invite back closes it at once', t.run('ravi@example.test', 'select public.is_member()::text'), 'false');
select t.run('boss@example.test', $$select public.admin_invite('ravi@example.test', 'pilot', 30)$$);
update public.invites set access_until = now() - interval '1 minute' where email = 'ravi@example.test';
select t.is('an invite past its end date opens nothing', t.run('ravi@example.test', 'select public.is_member()::text'), 'false');
select t.run('boss@example.test', $$select public.admin_invite('unconfirmed@example.test')$$);
select t.is('an invite does nothing until the email is confirmed', t.run('unconfirmed@example.test', 'select public.is_member()::text'), 'false');
update public.profiles set membership_status = 'active', member_until = now() + interval '1 day' where email = 'asha@example.test';
select t.is('a paid membership counts while it lasts', t.run('asha@example.test', 'select public.is_member()::text'), 'true');
update public.profiles set member_until = now() - interval '1 minute' where email = 'asha@example.test';
select t.is('a paid membership stops when it ends', t.run('asha@example.test', 'select public.is_member()::text'), 'false');
select t.is('signed-out visitors are never members or admins', t.run('anon', 'select (public.is_member() or public.is_admin())::text'), 'false');
select t.refused('a paid tier can''t be switched on before payments work', 'boss@example.test', $$select public.admin_set_tier('monthly', true)$$, '22023');

-- ---------- secrets, flags, offline, feedback ----------
select t.run('boss@example.test', $$select public.admin_save_voice_key('made-up-key')$$);
select t.refused('voice key with a wrong worker token', 'anon', $$select public.worker_voice_key(repeat('x', 40))$$);
insert into public.worker_tokens (token_hash) values (encode(extensions.digest(repeat('k', 40), 'sha256'), 'hex'));
select t.is('the worker token opens the voice key', t.run('anon', $$select public.worker_voice_key(repeat('k', 40))$$), 'made-up-key');
select t.run('boss@example.test', 'select public.admin_worker_off()');
select t.is('the worker off switch stops that token', t.run('anon', $$select public.worker_ok(repeat('k', 40))::text$$), 'false');

select t.run('boss@example.test', $$select public.admin_set_feature_flag('test-flag', true)$$);
select t.is('a flag switched on shows for everyone', t.run('anon', $$select public.feature_flags() ->> 'test-flag'$$), 'true');

select t.run('asha@example.test', $$select count(public.offline_claim('device-one', 'ep0' || i)) from generate_series(1, 3) i$$);
select t.is('offline saves stop at the limit', t.run('asha@example.test', $$select public.offline_claim('device-two', 'ep04') ->> 'reason'$$),
  case when (select offline_max from public.app_settings) = 3 then 'full' end);

select t.run('asha@example.test', $$select count(public.send_feedback('idea', 'More cats ' || i)) from generate_series(1, 10) i$$);
select t.refused('an 11th message in a day', 'asha@example.test', $$select public.send_feedback('idea', 'More cats')$$, 'P0001');
update public.feedback set kind = 'complaint' where id = (select max(id) from public.feedback);   -- the table takes a complaint
select t.is('a viewer sees none of another''s feedback', t.run('ravi@example.test', 'select public.my_feedback()::text'), '[]');
select t.is('admins see an email only when a reply is welcome', (t.run('boss@example.test', 'select public.admin_feedback()::text') ~ 'asha@')::text, 'false');

select t.is('each message asks for one alert', (select count(*)::text from net.calls where body->>'kind' = 'new_feedback'), '10');
create function t.fb(n int) returns bigint language sql as $$ select id from public.feedback order by id offset n - 1 limit 1 $$;
select t.is('the alert goes to the admins, without the message or its writer', (select (x->'to' ? 'boss@example.test')::text || ' ' || (x::text ~ 'cats|asha')::text from public.claim_feedback_alert(t.fb(1)) x), 'true false');
select t.is('a complaint''s alert says so', public.claim_feedback_alert(t.fb(10))->>'kind', 'complaint');
select t.is('and only once', public.claim_feedback_alert(t.fb(1))::text, null);
select t.is('a made-up message sends nothing', public.claim_feedback_alert(999999)::text, null);
select t.refused('a viewer at the alert switch', 'asha@example.test', 'select public.admin_feedback_alerts(false)', '42501');
select t.is('an admin can switch the alerts off', t.run('boss@example.test', 'select public.admin_feedback_alerts(false)::text'), 'false');
select t.is('then none goes out', public.claim_feedback_alert(t.fb(2))::text, null);
select t.is('and on again', t.run('boss@example.test', 'select public.admin_feedback_alerts(true)::text'), 'true');
insert into public.feedback (user_id, kind, message, alerted_at) select user_id, 'idea', 'filler', now() from public.feedback, generate_series(1, 2) limit 19;
select t.is('at most 20 a day', public.claim_feedback_alert(t.fb(2))::text, null);
delete from public.feedback where message = 'filler';

-- ---------- the list of owner emails for the WonderApps portal ----------
select t.is('the list starts with the admins'' addresses', public.claim_email_list()::text, (select jsonb_agg(lower(email) order by email)::text from public.admin_emails));
select t.is('once an hour', public.claim_email_list()::text, null);
update public.email_settings set email_list_at = now() - interval '61 minutes';
select t.is('and again after that', (public.claim_email_list() is not null)::text, 'true');

-- ---------- crash alerts ----------
create function t.crash(n int, src text default 'browser') returns text language sql as $$
  select (public.claim_error_alert(md5(src || n), src, 'Error ' || n, '/config.js:1') is not null)::text $$;
select t.is('a new problem is mailed, the same one again is not', t.crash(1) || t.crash(1), 'truefalse');
select t.is('the alert goes to the admins', public.claim_error_alert(md5('to'), 'browser', 'x', '')->>'to',
  (select jsonb_agg(lower(email))::text from public.admin_emails));
select t.is('browsers get 5 alerts a day', t.crash(2) || t.crash(3) || t.crash(4) || t.crash(5), 'truetruetruefalse');
select t.is('the server has its own 5', t.crash(1, 'server'), 'true');
update public.site_errors set emailed_at = now() - interval '25 hours';
select t.is('a problem that is still there is mailed again the next day', t.crash(1), 'true');
select t.run('boss@example.test', 'select public.admin_set_error_alerts(false)');
select t.is('switched off, nothing is mailed', t.crash(6, 'server'), 'false');
select t.run('boss@example.test', 'select public.admin_set_error_alerts(true)');
select t.is('switched on again, that problem is mailed', t.crash(6, 'server'), 'true');

-- ---------- the admin page's reports work, and leave admins out ----------
select t.run('boss@example.test', $$select public.save_progress('[{"id":"ep01","p":50,"d":100}]')$$);
select t.is('the usage report counts viewers, not admins', t.run('boss@example.test', $$select public.admin_usage(30) #>> '{totals,viewers}'$$), '1');
select t.is('every admin report opens', t.run('boss@example.test', $$select (public.admin_planning(30) is not null and public.admin_tiers() is not null and public.admin_invites() is not null
  and public.admin_email_settings() is not null and public.admin_email_templates() is not null and public.admin_app_settings() is not null and public.admin_voice_settings() is not null)::text$$), 'true');

-- ---------- the numbers for the WonderApps dashboard ----------
-- (addresses that can't be real are not counted, so asha and ravi get a made-up one while these run)
update auth.users set email = replace(email, 'example.test', 'made-up.local') where email like any (array['asha@%', 'ravi@%', 'unconfirmed@%']);
create function t.stat(path text) returns text language sql as $$ select public.site_stats() #>> path::text[] $$;
select t.is('the dashboard counts confirmed viewers, not admins', t.stat('{accounts,total}') || t.stat('{activeViewers,d7}') || t.stat('{activeViewers,d30}'), '222');
select t.is('and their plays only', t.stat('{episodesWatched,total}'), (select sum(plays)::text from public.activity_days a join public.profiles p on p.id = a.user_id where not p.is_admin));
select t.is('feedback received and open', t.stat('{feedback,received}') || ' ' || t.stat('{feedback,open}'), '10 10');
select t.is('90 India days, today last', jsonb_array_length(public.site_stats()->'daily') || ' ' || t.stat('{daily,89,day}'), '90 ' || (now() at time zone 'Asia/Kolkata')::date);
select t.is('today''s row is counted', t.stat('{daily,89,newAccounts}') || t.stat('{daily,89,activeViewers}'), '22');
select t.is('days before anything was recorded say null, not 0', ((public.site_stats()->'daily'->0) - 'day')::text, '{"newAccounts": null, "activeViewers": null, "episodesWatched": null}');
insert into public.activity_days (user_id, day, plays) select id, (now() at time zone 'Asia/Kolkata')::date - 40, 7 from auth.users where email = 'asha@made-up.local';
select t.is('an old day stays out of the last 30, and a quiet day after it is a real 0', (t.stat('{episodesWatched,last30d}')::int
  = (select sum(plays) from public.activity_days a join public.profiles p on p.id = a.user_id where not p.is_admin) - 7)::text || t.stat('{daily,60,episodesWatched}'), 'true0');
select t.is('no names, emails or feedback text', (public.site_stats()::text ~ '@|asha|ravi|cats')::text, 'false');
insert into wonderapps_dashboard.own_addresses values ('ravi@made-up.local'), ('ravi+%@made-up.local');
select t.is('an account on our own list is not counted', t.stat('{accounts,total}'), '1');
delete from wonderapps_dashboard.own_addresses;
update auth.users set email = replace(email, 'made-up.local', 'example.test') where email like '%@made-up.local';

-- ---------- where new members come from ----------
create function t.src(who text) returns text language sql as $$ select concat_ws('|', s.source, s.medium, s.campaign, s.landing) from public.member_sources s join auth.users u on u.id = s.user_id where u.email = who $$;
create function t.came(who text, j jsonb, ok boolean default true) returns text language plpgsql as $$   -- joins by email with this; is the person there?
begin
  insert into auth.users (email, email_confirmed_at, raw_app_meta_data, raw_user_meta_data) values (who, case when ok then now() end, '{"provider":"email"}', jsonb_build_object('display_name', 'N', 'join_source', j));
  return coalesce(t.src(who), 'nothing');
end $$;
select t.is('an email sign-up keeps where it came from', t.came('s1@made-up.local', '{"source":"youtube","medium":"video","campaign":"ep-12","landing":"/"}'), 'youtube|video|ep-12|/');
select t.is('and leaves no copy in the sign-in data', (select raw_user_meta_data::text from auth.users where email = 's1@made-up.local'), '{"display_name": "N"}');
update auth.users set raw_user_meta_data = raw_user_meta_data || '{"join_source":{"source":"x"}}' where email = 's1@made-up.local';
select t.is('not even when it is written again', (select raw_user_meta_data::text from auth.users where email = 's1@made-up.local') || t.src('s1@made-up.local'), '{"display_name": "N"}youtube|video|ep-12|/');
select t.is('tags with capitals, spaces or an email, and unknown pages, are not kept', t.came('s2@made-up.local', '{"source":"email","medium":"Big News","campaign":"a@b.test","landing":"/season?s=1"}'), 'email|||other');
select t.is('nor one of 100 characters', t.came('s3@made-up.local', jsonb_build_object('source', 'direct', 'medium', repeat('a', 100), 'landing', '/')), 'direct|||/');
select t.is('an unknown source saves nothing, and the person still joins', t.came('s4@made-up.local', '{"source":"tiktok","landing":"/"}'), 'nothing');
select t.is('nor does nonsense stop anyone', t.came('s5@made-up.local', '["x"]'), 'nothing');
select t.is('someone not confirmed yet has a record', t.came('s6@made-up.local', '{"source":"reddit","landing":"/"}', false), 'reddit|||/');
select t.run('s1@made-up.local', $$select public.save_member_source('x', '', '', '/')$$);
select t.is('a later visit never changes it', t.src('s1@made-up.local'), 'youtube|video|ep-12|/');
select t.run('s4@made-up.local', $$select public.save_member_source('google', '', '', '/parents')$$);
select t.is('a new Google member is saved after signing in', t.src('s4@made-up.local'), 'google|||/parents');
update auth.users set created_at = now() - interval '25 hours' where email = 's5@made-up.local';
select t.run('s5@made-up.local', $$select public.save_member_source('google', '', '', '/')$$);
select t.is('but not an account older than a day', t.src('s5@made-up.local'), null);
select t.refused('saving a source signed out', 'anon', $$select public.save_member_source('google', '', '', '/')$$);
select t.refused('a viewer reading the sources', 's1@made-up.local', 'select count(*) from public.member_sources');
select t.refused('a viewer reading the portal''s view', 's1@made-up.local', 'select count(*) from wonderapps_dashboard.new_members_by_source');
alter table public.member_sources rename to gone_for_a_test;
insert into auth.users (email, email_confirmed_at, raw_user_meta_data) values ('s7@made-up.local', now(), '{"join_source":{"source":"google","landing":"/"}}');
alter table public.gone_for_a_test rename to member_sources;
select t.is('with the table broken, joining still works', (select count(*)::text from public.profiles where email = 's7@made-up.local'), '1');

create function t.portal(q text) returns text language plpgsql as $$
declare r text; begin set local role wonderapps_dashboard; execute q into r; reset role; return r; exception when others then return sqlstate; end $$;
select t.is('the portal''s role reads the totals', t.portal('select members::text from wonderapps_dashboard.new_members_by_source where source = ''youtube'''), '1');
select t.is('which add up to the confirmed members, without admins and test addresses', t.portal('select sum(members)::text from wonderapps_dashboard.new_members_by_source'),
  (select count(*)::text from public.profiles p join auth.users u on u.id = p.id where not p.is_admin and u.email_confirmed_at is not null and u.email like '%.local'));
select t.is('members from before are "unknown"', (t.portal('select sum(members)::text from wonderapps_dashboard.new_members_by_source where source = ''unknown'''))::int::text,
  (select count(*)::text from public.profiles p join auth.users u on u.id = p.id left join public.member_sources s on s.user_id = p.id where s.user_id is null and not p.is_admin and u.email_confirmed_at is not null and u.email like '%.local'));
update auth.users set email_confirmed_at = '2026-12-20 20:00+00' where email = 's1@made-up.local';
select t.is('the day is the India day the account became usable', t.portal('select day::text from wonderapps_dashboard.new_members_by_source where source = ''youtube'''), '2026-12-21');
insert into wonderapps_dashboard.excluded_accounts (account_id, note) select id::text, 'test' from auth.users where email = 's1@made-up.local';
select t.is('an account on the leave-out list is not counted', t.portal('select count(*)::text from wonderapps_dashboard.new_members_by_source where source = ''youtube'''), '0');
select t.is('and the portal''s role can''t read that list', t.portal('select count(*)::text from wonderapps_dashboard.excluded_accounts'), '42501');
delete from wonderapps_dashboard.excluded_accounts;
select t.is('the agreed columns', (select string_agg(column_name || ' ' || data_type, ', ' order by ordinal_position) from information_schema.columns where table_schema = 'wonderapps_dashboard' and table_name = 'new_members_by_source'),
  'day date, source text, medium text, campaign text, landing text, members integer');
select t.is('and is refused on the records themselves', t.portal('select count(*)::text from public.member_sources'), '42501');
select t.is('and on every other table and view', (select string_agg(c.oid::regclass::text, ', ') from pg_class c join pg_namespace n on n.oid = c.relnamespace where c.relkind in ('r', 'v', 'm', 'p')
  and n.nspname in ('public', 'auth', 'vault', 'wonderapps_dashboard') and c.relname <> all (array['new_members_by_source', 'daily_totals', 'active_accounts', 'totals_now', 'weekly_retention', 'signup_steps', 'left_out_check', 'users_list']) and has_table_privilege('wonderapps_dashboard', c.oid, 'select')), null);
select t.is('it can''t ask who an account is, and starts only what every visitor may see', (select string_agg(p.proname, ', ' order by p.proname) from pg_proc p where p.pronamespace = 'public'::regnamespace
  and p.prorettype <> 'trigger'::regtype and has_function_privilege('wonderapps_dashboard', p.oid, 'execute')), 'feedback_button, get_paywall, robot_key');
select t.is('read-only unless asked, 8 seconds, 5 connections', (select array_to_string(rolconfig, ' ') || ' ' || rolconnlimit from pg_roles where rolname = 'wonderapps_dashboard'), 'default_transaction_read_only=on statement_timeout=8s 5');
delete from auth.users where email like 's_@made-up.local';
select t.is('a deleted account takes its record with it', (select count(*)::text from public.member_sources), '0');

-- ---------- the other totals for the portal ----------
-- p1 joined two Mondays ago, watched then and again a week later; p2 joined that day and only looked; own+x is one of ours
create function t.day(n int) returns date language sql as $$ select date_trunc('week', now() at time zone 'Asia/Kolkata')::date - 14 + n $$;
create function t.noon(n int) returns timestamptz language sql as $$ select (t.day(n) + time '12:00') at time zone 'Asia/Kolkata' $$;
insert into auth.users (email, email_confirmed_at, raw_app_meta_data) select e, t.noon(0), '{"provider":"email"}' from unnest(array['p1@made-up.local', 'p2@made-up.local', 'own+x@made-up.local']) e;
insert into wonderapps_dashboard.own_addresses values ('own+%@made-up.local');
insert into public.watch_progress (user_id, episode_id, position_s, duration_s, completed, plays, first_watched_at, last_watched_at)
  select u.id, x.ep, 60, 120, x.done, 1, t.noon(x.n), t.noon(x.n) from auth.users u, (values ('ep01', true, 0), ('sci02', false, 7)) x(ep, done, n) where u.email like any (array['p1@%', 'own+x@%']);
insert into public.activity_days (user_id, day, plays, hi_plays) select u.id, t.day(n), 2, 1 from auth.users u, unnest(array[0, 7]) n where u.email like any (array['p1@%', 'own+x@%']);
select t.is('totals by day', t.portal('select string_agg(concat_ws('' '', day - (select min(day) from wonderapps_dashboard.daily_totals), metric, nullif(series, ''''), value), '', '' order by day, metric) from wonderapps_dashboard.daily_totals where metric not in (''feedback'')'),
  '0 episodes_started whisker 1, 0 plays 2, 0 plays_hindi 1, 0 signups 2, 7 episodes_started science 1, 7 plays 2, 7 plays_hindi 1');
select t.is('200 days of active accounts, today last', t.portal('select count(*) || '' '' || max(day) from wonderapps_dashboard.active_accounts'), '200 ' || (now() at time zone 'Asia/Kolkata')::date);
select t.is('active in 1, 7 and 30 days', t.portal(format('select string_agg(d1 || '' '' || d7 || '' '' || d30, '', '' order by day) from wonderapps_dashboard.active_accounts where day in (%L, %L, %L)', t.day(6), t.day(7), t.day(13))), '0 1 1, 1 1 1, 0 1 1');
select t.is('the first day with a number is the first recorded day', (select min(day)::text from wonderapps_dashboard.active_accounts where d7 is not null), (select min(day)::text from public.activity_days));
select t.is('totals now', t.portal('select string_agg(concat_ws('' '', metric, nullif(label, ''''), value::float), '', '' order by metric, label) from wonderapps_dashboard.totals_now where metric <> ''site_errors_7d'''),
  'accounts 2, episodes_finished science 0, episodes_finished whisker 1, episodes_started science 1, episodes_started whisker 1, open_feedback 0, plan free 2, watch_minutes science 1, watch_minutes whisker 2');
select t.is('who came back, by week of joining', t.portal('select string_agg(week || '' '' || active || ''/'' || size, '', '' order by week) from wonderapps_dashboard.weekly_retention'), '0 1/2, 1 1/2, 2 0/2');
select t.is('steps after joining', t.portal('select string_agg(step || '' '' || value, '', '' order by step) from wonderapps_dashboard.signup_steps'), '1 2, 2 1, 3 1, 4 1');
select t.is('who is left out, and why', (select string_agg(u.email || ' ' || l.kind, ', ' order by u.email) from wonderapps_dashboard.left_out l join auth.users u on u.id::text = l.id where u.email ~ '^(boss|own|gita)'), 'boss@example.test admin, own+x@made-up.local own address');
select t.is('the portal finds no table read without leaving them out', t.portal('select count(*)::text from wonderapps_dashboard.left_out_check'), '0');
select t.is('and can''t read who they are', t.portal('select count(*)::text from wonderapps_dashboard.left_out') || t.portal('select count(*)::text from wonderapps_dashboard.own_addresses'), '4250142501');
select t.is('all six say nothing of who', (select string_agg(table_name || '.' || column_name, ', ') from information_schema.columns where table_schema = 'wonderapps_dashboard'
  and table_name in ('new_members_by_source', 'daily_totals', 'active_accounts', 'totals_now', 'weekly_retention', 'signup_steps') and column_name ~ 'id$|email|name|account'), null);
-- the list of accounts
update public.profiles set display_name = 'Pia' where email = 'p1@made-up.local';
insert into auth.identities (user_id, provider) select u.id, k from auth.users u, unnest(array['email', 'google']) k where u.email = 'p1@made-up.local';
insert into auth.identities (user_id, provider) select id, 'google' from auth.users where email = 'p2@made-up.local';
update public.profiles set display_name = 'Gopal' where email = 'p2@made-up.local';
select t.is('the list has the accounts that count, once each', t.portal('select count(*) || '' '' || count(distinct id) || '' '' || string_agg(email, '','') from wonderapps_dashboard.users_list'), '2 2 p1@made-up.local');
select t.is('its ten columns', (select string_agg(column_name || ' ' || data_type, ', ' order by ordinal_position) from information_schema.columns where table_schema = 'wonderapps_dashboard' and table_name = 'users_list'),
  'id text, name text, email text, joined_at timestamp with time zone, last_seen_at timestamp with time zone, sign_in_method text, source text, plan text, status text, details jsonb');
select t.is('one account', t.portal('select concat_ws(''|'', name, joined_at = ' || quote_literal(t.noon(0)) || ', last_seen_at = ' || quote_literal(t.noon(7)) || ', sign_in_method, source, plan, status) from wonderapps_dashboard.users_list where email = ''p1@made-up.local'''),
  'Pia|t|t|Email and Google|unknown|free|active');
select t.is('no name or email of someone who joined with Google only', t.portal('select string_agg(concat_ws(''|'', name is null, email is null, last_seen_at is null, u::text !~* ''gopal|p2@''), '','') from wonderapps_dashboard.users_list u where sign_in_method = ''Google'''), 't|t|t|t');
create function t.acct(who text) returns text language sql as $$ select t.run(who, 'select public.my_account()->>''privacy''') $$;
create function t.shown() returns text language sql as $$ select t.portal('select concat_ws(''|'', name, email) from wonderapps_dashboard.users_list where sign_in_method = ''Google''') $$;
update public.profiles set created_at = '2026-12-01' where email in ('p1@made-up.local', 'p2@made-up.local', 'boss@example.test');   -- members from before the change, whatever today is
select t.is('a Google member is asked, someone with an email is told, an admin neither', concat_ws(' ', t.acct('p2@made-up.local'), t.acct('p1@made-up.local'), coalesce(t.acct('boss@example.test'), '-')), 'ask tell -');
select t.run('p2@made-up.local', 'select public.answer_privacy(false)');
select t.is('"no" keeps name and email out', t.acct('p2@made-up.local') || t.shown(), 'no');
select t.run('p2@made-up.local', 'select public.answer_privacy(true)');
select t.is('"yes" shows them', t.acct('p2@made-up.local') || ' ' || t.shown(), 'yes Gopal|p2@made-up.local');
update public.privacy_answers set page = page - 1;
select t.is('a yes to an older page is asked again', t.acct('p2@made-up.local'), 'ask');
select t.run('p2@made-up.local', 'select public.answer_privacy(false)');
select t.is('and can be taken back', t.shown(), '');
select t.run('p1@made-up.local', 'select public.answer_privacy(true)');
select t.is('told once', t.acct('p1@made-up.local'), null);
create function t.note(who text) returns text language sql as $$ select t.run(who, 'select public.my_account()->>''tickets_note''') $$;
select t.run('p1@made-up.local', 'select public.tickets_told()::text');
update public.profiles set created_at = '2027-01-05' where email = 'ravi@example.test';
select t.is('the note about tickets: once, for members from before, not for admins', concat_ws(' ', t.note('p1@made-up.local'), t.note('p2@made-up.local'), t.note('boss@example.test'), t.note('ravi@example.test')), 'false true false false');
select t.refused('answering signed out', 'anon', 'select public.answer_privacy(true)');
select t.refused('reading the answers', 'p1@made-up.local', 'select count(*) from public.privacy_answers');
select t.is('the labels, all with simple values', t.portal('select string_agg(distinct k, '', '' order by k) || '' '' || bool_and(jsonb_typeof(v) in (''string'', ''number'')) from wonderapps_dashboard.users_list, jsonb_each(details) e(k, v)'),
  'Days active, Email confirmed, Episodes finished, Episodes shared, Episodes started, Feedback sent, Minutes watched (estimate) true');
select t.refused('a visitor reading the list', 'anon', 'select count(*) from wonderapps_dashboard.users_list');
select t.refused('a viewer reading the list', 'p1@made-up.local', 'select count(*) from wonderapps_dashboard.users_list');
select t.is('nor may the server''s own key', has_table_privilege('service_role', 'wonderapps_dashboard.users_list', 'select')::text, 'false');
delete from wonderapps_dashboard.own_addresses;
delete from auth.users where email like '%@made-up.local';

-- ---------- emails load nothing from the web ----------
select t.is('no email template loads anything, saved or default', (select coalesce(string_agg(kind, ','), 'none') from public.email_templates
  where public.email_loads_something(html) or public.email_loads_something(default_html)), 'none');
select t.is('every template with a dark card names the site on it', (select count(*)::text from public.email_templates where html like '%>{{ .Logo }}{{ .SiteName }}</p>%'), '8');
select t.refused('a template with a picture', 'boss@example.test', format('select public.admin_save_email_template(%L, %L, %L)', 'welcome', 'Hi', h), '22023')
  from unnest(array['<img src="https://x.test/a.png">', '<IMG SRC=//x.test/a.png>', '<td background="https://x.test/a.png">', '<p style="background:url(https://x.test/a.png)">', '<style>@import "https://x.test/a.css"</style>']) h;
select t.is('a template with links and colours is fine', t.run('boss@example.test', $$select (public.admin_save_email_template('welcome', 'Hi', '<p style="background:#fff"><a href="https://waysofwise.com">Go</a></p>') is not null)::text$$), 'true');
select t.run('boss@example.test', $$select public.admin_save_email_template('welcome', reset => true)$$);

-- ---------- robot check ----------
select t.is('the robot check starts switched off', t.run('anon', 'select public.robot_key()'), '');
select t.refused('a robot check key that isn''t one', 'boss@example.test', $$select public.admin_set_robot_key('hello')$$, '22023');
select t.run('boss@example.test', $$select public.admin_set_robot_key('0xAAAAtestkey_1')$$);
select t.is('the log-in page can read the key', t.run('anon', 'select public.robot_key()'), '0xAAAAtestkey_1');

-- ---------- customer tickets ----------
select t.is('switched off, no message waits for the portal', public.claim_customer_tickets()::text, '{"late": 0, "send": [], "forget": []}');
update public.app_settings set customer_tickets = true where id = 1;
select t.is('switched on, older messages stay here', public.claim_customer_tickets()::text, '{"late": 0, "send": [], "forget": []}');
insert into public.feedback (user_id, kind, message) select id, 'complaint', 'Ticket one' from auth.users where email = 'ravi@example.test';
select t.is('a new one is given out once, with nothing about its writer', (select string_agg(k, ',' order by k) from jsonb_object_keys(public.claim_customer_tickets()->'send'->0) k) || jsonb_array_length(public.claim_customer_tickets()->'send'), 'at,kind,ref,text0');
update public.feedback set ticket_due = now() - interval '1 minute' where message = 'Ticket one';
select t.is('and again when its next try is due', public.claim_customer_tickets()->'send'->0->>'text', 'Ticket one');
select public.customer_ticket_done((select ref from public.feedback where message = 'Ticket one'), 'WISE-1');
select t.is('done: a number, and nothing more to send', (select ticket || coalesce(ticket_due::text, '') from public.feedback where message = 'Ticket one'), 'WISE-1');
insert into public.feedback (user_id, kind, message, created_at) select id, 'idea', 'Ticket two', now() - interval '8 days' from auth.users where email = 'ravi@example.test';
select t.is('after 7 days it stops, and says so once', (public.claim_customer_tickets()->>'late') || (public.claim_customer_tickets()->>'late'), '10');
delete from public.feedback where message in ('Ticket one', 'Ticket two');
select t.is('only what was handed over has to be forgotten', (select count(*)::text from public.feedback_forgets), '1');
select t.is('not in the first minute after its last try', jsonb_array_length(public.claim_customer_tickets()->'forget')::text, '0');
update public.feedback_forgets set due = now();
select t.is('then it is', jsonb_array_length(public.claim_customer_tickets()->'forget')::text, '1');
delete from public.feedback_forgets; update public.app_settings set customer_tickets = false where id = 1;

-- ---------- feedback button ----------
select t.is('the feedback button starts switched on', t.run('anon', 'select public.feedback_button()::text'), 'true');
select t.is('an admin can switch it off', t.run('boss@example.test', 'select public.admin_set_feedback_button(false)::text'), 'false');
select t.is('and every page hears it', t.run('asha@example.test', 'select public.feedback_button()::text'), 'false');
select t.run('boss@example.test', 'select public.admin_set_feedback_button(true)::text');

-- ---------- branding ----------
select t.is('everyone can read the branding, which starts empty', t.run('anon', $$select public.branding()::text$$), '{"files": {}, "version": 0, "settings": {}}');
select t.is('the templates carry the name as a placeholder', (select string_agg(kind, ', ') from public.email_templates
  where concat(subject, html, default_subject, default_html) ~ 'The Ways of the Wise' or html !~ '\{\{ \.SiteName \}\}'), null);
create function t.brand(s text, f text default '{}') returns text language sql as $$
  select t.run('boss@example.test', format('select public.admin_save_branding(%L::jsonb, %L::jsonb)::text', s, f)) $$;
select t.is('saving without the deploy address still saves', t.brand('{"name":"Tom & Co’s Tales","colors":{"bg":"#101820"}}', '{"logo":"iVBORw0KGgoAAAA="}')::jsonb ->> 'publishing', 'false');
select t.is('everyone sees the new name and logo', t.run('anon', $$select (public.branding() #>> '{settings,name}') || ' ' || public.branding_file('logo')$$), 'Tom & Co’s Tales iVBORw0KGgoAAAA=');
select t.is('the email service gets it', public.email_settings_secret() #>> '{brand,name}', 'Tom & Co’s Tales');
select vault.create_secret('https://api.vercel.com/v1/integrations/deploy/made/up', 'waysofwise_deploy_hook');
select t.is('with the address, saving starts a deploy', t.brand('{}', '{"logo":null}')::jsonb ->> 'publishing', 'true');
select t.is('just one', (select count(*)::text from net.calls where url like '%/deploy/made/up'), '1');
select t.is('a picture can be taken away', public.branding() ->> 'files', '{}');
do $$
declare b text;
begin
  foreach b in array array['{"name":"<b>x</b>"}', '{"name":"It''s"}', '{"name":"a\"b"}', '{"name":"${x}"}', '{"name":"a\nb"}', '{"name":"x"}', '{"name":5}', '{"nmae":"Typo"}', '{"colors":{"bg":"red"}}',
    '{"colors":{"bg":null}}', '{"colors":{"other":"#000000"}}', '{"fonts":{"name":"Comic Sans"}}', '{"support_email":"me@here"}', '{"email_logo":"yes"}', '[]']
  loop perform t.refused('branding ' || b, 'boss@example.test', format('select public.admin_save_branding(%L::jsonb)', b), '22023'); end loop;
  foreach b in array array['{"logo":"PHN2Zz4="}', '{"other":"iVBORw0KGgoAAAA="}', '{"share":"iVBORw0KGgoAAAA="}']
  loop perform t.refused('picture ' || b, 'boss@example.test', format('select public.admin_save_branding(''{}'', %L::jsonb)', b), '23514'); end loop;
  raise notice 'ok   settings that could break a page, and files that aren''t PNG or JPEG, are refused';
end $$;

-- ---------- two-step sign-in for admins ----------
create function t.step2(q text) returns text language plpgsql as $$   -- the admin, after typing the code from the authenticator app
declare r text;
begin
  perform t.become('boss@example.test'); perform set_config('request.jwt.claims', (current_setting('request.jwt.claims')::jsonb || '{"aal":"aal2"}')::text, true);
  execute q into r; reset role; perform set_config('request.jwt.claims', '', true); return r;
end $$;
select t.is('an admin without two-step sign-in works as before', t.run('boss@example.test', 'select public.is_admin()::text'), 'true');
create table t.codes as select jsonb_array_elements_text(t.run('boss@example.test', 'select public.admin_new_recovery_codes()')::jsonb) c;
select t.is('8 recovery codes, none kept readable', (select count(distinct c) || ' ' || (select count(*) from public.admin_recovery_codes r join t.codes x on r.code_hash in (x.c, replace(x.c, '-', ''))) from t.codes), '8 0');
insert into auth.mfa_factors (user_id, status) select id, 'unverified' from auth.users where email = 'boss@example.test';
select t.is('a half-finished set-up locks nobody out', t.run('boss@example.test', 'select public.is_admin()::text'), 'true');
update auth.mfa_factors set status = 'verified';
select t.is('once on, a password alone is not enough', t.run('boss@example.test', 'select public.is_admin()::text'), 'false');
select t.refused('the admin reports with only a password', 'boss@example.test', 'select public.admin_usage(30)');
select t.refused('new recovery codes with only a password', 'boss@example.test', 'select public.admin_new_recovery_codes()');
select t.refused('deleting the admin account with only a password', 'boss@example.test', $$select public.delete_my_account('DELETE')$$);
select t.is('with the second step it is', t.step2('select public.is_admin()::text'), 'true');
select t.is('a wrong recovery code does nothing', t.run('boss@example.test', $$select public.use_recovery_code('0000-0000-0000-0000')::text$$) || t.run('boss@example.test', 'select public.is_admin()::text'), 'falsefalse');
select t.refused('a viewer using an admin''s recovery code', 'ravi@example.test', format('select public.use_recovery_code(%L)', (select c from t.codes limit 1)));
select t.is('a recovery code lets a locked-out admin back in', t.run('boss@example.test', format('select public.use_recovery_code(%L)::text', (select upper(c) from t.codes limit 1)))
  || t.run('boss@example.test', 'select public.is_admin()::text'), 'truetrue');
select t.is('and works once', t.run('boss@example.test', format('select public.use_recovery_code(%L)::text', (select c from t.codes limit 1))), 'false');

-- ---------- deleting an account ----------
select t.refused('an admin deleting themselves', 'boss@example.test', $$select public.delete_my_account('DELETE')$$);
select t.refused('deleting without typing DELETE', 'asha@example.test', $$select public.delete_my_account('yes')$$, '22023');
create table t.gone as select id from auth.users where email = 'asha@example.test';
select t.run('asha@example.test', $$select public.delete_my_account('DELETE')$$);
select t.is('it asks for one goodbye email', (select count(*)::text from net.calls where body->>'kind' = 'goodbye'), '1');
select t.is('the address is handed out once', concat_ws(',', public.claim_goodbye_email((select id from public.goodbye_emails)), public.claim_goodbye_email(gen_random_uuid())), 'asha@example.test');
select t.is('and then forgotten', (select count(*)::text from public.goodbye_emails), '0');
-- looks in every table that points at a person, so a new table that keeps a deleted viewer's rows is caught too
do $$
declare c record; n bigint;
begin
  for c in select conrelid::regclass tab, a.attname col from pg_constraint k join pg_attribute a on a.attrelid = k.conrelid and a.attnum = k.conkey[1]
    where k.contype = 'f' and k.confrelid = 'auth.users'::regclass union all select 'auth.users'::regclass, 'id'
  loop
    execute format('select count(*) from %s where %I in (select id from t.gone)', c.tab, c.col) into n;
    if n > 0 then raise exception 'FAILED: deleting an account leaves % rows in %', n, c.tab; end if;
  end loop;
end $$;
select t.is('deleting an account removes everything of theirs, and nobody else''s',
  (select string_agg(split_part(email, '@', 1), ',' order by email) from public.profiles), 'boss,ravi,unconfirmed');
