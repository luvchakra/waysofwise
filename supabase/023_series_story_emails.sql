-- The Ways of the Wise: the emails tell one short story of every series, from old wisdom to school lessons.
-- * Welcome: the three-series list becomes one short paragraph that covers all the series (and leaves room for more).
-- * Every template: the footer line now reads "short animated stories for kids and families, from old wisdom to school lessons".
-- Saved edits are kept: a template changes only where it still has the old wording. Safe to run more than once.

create or replace function pg_temp.wotw_story(h text) returns text language sql immutable as $f$
  select replace(replace(h,
    $o1$  <p style="margin:0 0 8px;font-size:16px;line-height:1.55">Here's where to start:</p>
  <p style="margin:0 0 6px;font-size:16px;line-height:1.5">&#128008; <a href="https://waysofwise.com/whisker" style="color:#ffd166;font-weight:bold;text-decoration:none">Whisker</a>: a calm alley cat who lives by the Tao, and Tiger, the young cat who learns from him.</p>
  <p style="margin:0 0 6px;font-size:16px;line-height:1.5">&#128218; <a href="https://waysofwise.com/vedas" style="color:#ffd166;font-weight:bold;text-decoration:none">Vedas</a>: Baba and Baby, a father and daughter, find the Rig Veda in everyday life.</p>
  <p style="margin:0 0 20px;font-size:16px;line-height:1.5">&#128300; <a href="https://waysofwise.com/superstitions" style="color:#ffd166;font-weight:bold;text-decoration:none">Superstitions</a>: Kaalu the lab cat and Tara test everyday superstitions with simple science.</p>
$o1$,
    $n1$  <p style="margin:0 0 20px;font-size:16px;line-height:1.55">It began with old wisdom: a calm alley cat, a father and daughter exploring the Vedas, and a black cat in lab glasses testing superstitions. Now new friends have joined them to turn school English, science, computers and maths into stories too, and more are on the way.</p>
$n1$),
    $o2$The Ways of the Wise: old wisdom, told as short animated stories for kids and families.$o2$,
    $n2$The Ways of the Wise: short animated stories for kids and families, from old wisdom to school lessons.$n2$)
$f$;

update public.email_templates
   set default_html = pg_temp.wotw_story(default_html),
       html = pg_temp.wotw_story(html),
       updated_at = case when html <> pg_temp.wotw_story(html) then now() else updated_at end
 where html <> pg_temp.wotw_story(html) or default_html <> pg_temp.wotw_story(default_html);
