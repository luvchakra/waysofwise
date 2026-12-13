-- The Ways of the Wise: the Pilot invite says how long the free access lasts ({{ .Access }}, filled by the
-- send-email function from the invite's "Access for" choice, e.g. "free for 30 days, until 12 January 2027").
-- Adds it to the "As a Pilot" sentence in the default and in the saved template (if that sentence is still there
-- and the template has no {{ .Access }} yet). Safe to run more than once.

create or replace function pg_temp.wotw_access(h text) returns text language sql immutable as $f$
  select case when h like '%{{ .Access }}%' then h
    else replace(h, 'every story in every series. Sign in with',
      'every story in every series, <b>{{ .Access }}</b>. Sign in with') end
$f$;

update public.email_templates set html = pg_temp.wotw_access(html), default_html = pg_temp.wotw_access(default_html)
 where kind = 'pilot_invite';
