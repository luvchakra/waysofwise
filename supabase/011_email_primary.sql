-- The Ways of the Wise: make emails read as personal service mail, so Gmail files them in Primary, not Promotions.
-- The big share footer (series list, share buttons, many links) becomes one quiet line with the site link, and the
-- Pilot invite becomes a short plain letter with one link. Saved edits are kept: the footer is swapped wherever
-- the <!--wotw-footer--> marker is, and the Pilot invite body changes only if it still matches the old default.
-- Safe to run more than once.

create or replace function pg_temp.wotw_slim(h text) returns text language sql immutable as $f$
  select regexp_replace(h, '<!--wotw-footer-->.*?because of an action on waysofwise\.com\.</p>', $ft$<!--wotw-footer-->
 <p style="margin:22px 4px 0;font-size:13px;line-height:1.5;color:#7a6a78">The Ways of the Wise: old wisdom, told as short animated stories for kids and families.<br><a href="https://waysofwise.com" style="color:#c2410c;text-decoration:none">waysofwise.com</a></p>$ft$)
$f$;

update public.email_templates set
  html = case when kind = 'pilot_invite' and html = default_html then $pi$<div style="margin:0;padding:24px 20px;background:#ffffff;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.55;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto">
 <p style="margin:0 0 14px">Hello,</p>
 <p style="margin:0 0 14px">You've been invited to try The Ways of the Wise as a Pilot. It's a small home for short animated stories with big little lessons, made for kids and families.</p>
 <p style="margin:0 0 14px">As a Pilot you can watch and listen to every story in every series. Sign in with <b>{{ .Email }}</b> and everything is open for you:</p>
 <p style="margin:0 0 14px"><a href="{{ .ConfirmationURL }}" style="color:#c2410c;font-weight:bold">Start watching</a></p>
 <p style="margin:0 0 14px">We'd love to hear what you and your kids think. Just reply to this email.</p>
 <p style="margin:0">Warmly,<br>The Ways of the Wise team</p>
 <!--wotw-footer-->
 <p style="margin:22px 4px 0;font-size:13px;line-height:1.5;color:#7a6a78">The Ways of the Wise: old wisdom, told as short animated stories for kids and families.<br><a href="https://waysofwise.com" style="color:#c2410c;text-decoration:none">waysofwise.com</a></p>
</div></div>$pi$ else pg_temp.wotw_slim(html) end,
  default_html = case when kind = 'pilot_invite' then $pi$<div style="margin:0;padding:24px 20px;background:#ffffff;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.55;color:#2b1a2e">
<div style="max-width:520px;margin:0 auto">
 <p style="margin:0 0 14px">Hello,</p>
 <p style="margin:0 0 14px">You've been invited to try The Ways of the Wise as a Pilot. It's a small home for short animated stories with big little lessons, made for kids and families.</p>
 <p style="margin:0 0 14px">As a Pilot you can watch and listen to every story in every series. Sign in with <b>{{ .Email }}</b> and everything is open for you:</p>
 <p style="margin:0 0 14px"><a href="{{ .ConfirmationURL }}" style="color:#c2410c;font-weight:bold">Start watching</a></p>
 <p style="margin:0 0 14px">We'd love to hear what you and your kids think. Just reply to this email.</p>
 <p style="margin:0">Warmly,<br>The Ways of the Wise team</p>
 <!--wotw-footer-->
 <p style="margin:22px 4px 0;font-size:13px;line-height:1.5;color:#7a6a78">The Ways of the Wise: old wisdom, told as short animated stories for kids and families.<br><a href="https://waysofwise.com" style="color:#c2410c;text-decoration:none">waysofwise.com</a></p>
</div></div>$pi$ else pg_temp.wotw_slim(default_html) end;
