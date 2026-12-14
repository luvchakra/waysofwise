-- The Ways of the Wise: calmer email wording, so spam filters see a normal service email, not a promotion.
-- No exclamation marks in headings, plainer pilot invite subject and copy. Saved edits are kept: a template
-- changes only where it still matches the old default. Also fixes the sender name typo "The Ways of Wise".
-- Safe to run more than once.

create or replace function pg_temp.wotw_calm(h text) returns text language sql immutable as $f$
  select replace(replace(replace(replace(h,
    '>You''re invited to be a Pilot!</h1>', '>You''re invited to be a Pilot</h1>'),
    '>Welcome to The Ways of the Wise!</h1>', '>Welcome to The Ways of the Wise</h1>'),
    '>You''re invited!</h1>', '>You''re invited</h1>'),
    'As a Pilot, every video and every audio story in every series is open for you to try. Sign in with <b>{{ .Email }}</b> and everything unlocks by itself.',
    'As a Pilot, you can watch and listen to every story in every series. Sign in with <b>{{ .Email }}</b> to start.')
$f$;

update public.email_templates set
  html = case when html = default_html then pg_temp.wotw_calm(html) else html end,
  subject = case when subject = default_subject and kind = 'pilot_invite' then 'Your invitation to The Ways of the Wise' else subject end,
  default_html = pg_temp.wotw_calm(default_html),
  default_subject = case when kind = 'pilot_invite' then 'Your invitation to The Ways of the Wise' else default_subject end;

update public.email_settings set from_name = 'The Ways of the Wise' where from_name = 'The Ways of Wise';
