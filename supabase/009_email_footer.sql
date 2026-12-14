-- The Ways of the Wise: branded footer on every email template (logo, tagline, why we exist, the three series,
-- share on WhatsApp / email a friend, free to join and no ads). Platform-only: no personal names.
-- Adds the footer to the defaults AND to saved templates (edits are kept; the footer goes just before the
-- closing tags). Safe to run more than once: templates that already have the <!--wotw-footer--> marker are skipped.

create or replace function pg_temp.wotw_add_footer(h text) returns text language sql immutable as $f$
  select case
    when h like '%<!--wotw-footer-->%' then h
    when h ~ '</div>\s*</div>\s*$' then regexp_replace(h, '</div>\s*</div>\s*$', E'\n' || $ft$ <!--wotw-footer-->
 <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:22px 0 0;background:#ffffff;border-radius:20px;border:1px solid #f1dfc8">
  <tr><td style="padding:22px 22px 6px;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
   <table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>
    <td style="vertical-align:middle;padding:0 12px 0 0"><a href="https://waysofwise.com"><img src="https://waysofwise.com/img/logo/mark-192.png" width="44" height="44" alt="" style="display:block;width:44px;height:44px;border:0;border-radius:12px"></a></td>
    <td style="vertical-align:middle;font-family:Arial,Helvetica,sans-serif"><a href="https://waysofwise.com" style="font-size:17px;font-weight:bold;color:#2b1a2e;text-decoration:none">The Ways of the Wise</a><br><span style="font-size:13px;color:#7a6a78">Old wisdom, told as short animated stories</span></td>
   </tr></table>
   <p style="margin:16px 0 8px;font-size:14px;line-height:1.5;color:#4a3a48">We exist to pass the world's oldest wisdom to young minds, one short story at a time.</p>
  </td></tr>
  <tr><td style="padding:4px 22px 0;font-family:Arial,Helvetica,sans-serif">
   <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
    <tr><td style="padding:6px 0;border-top:1px solid #f4e7d6"><a href="https://waysofwise.com/whisker" style="font-size:14px;color:#2b1a2e;text-decoration:none"><b style="color:#e8833a">&#128049; Whisker</b> &nbsp;the Taoist alley cat</a></td></tr>
    <tr><td style="padding:6px 0;border-top:1px solid #f4e7d6"><a href="https://waysofwise.com/vedas" style="font-size:14px;color:#2b1a2e;text-decoration:none"><b style="color:#c2410c">&#128293; Vedas</b> &nbsp;Baba and Baby in the Rig Veda</a></td></tr>
    <tr><td style="padding:6px 0;border-top:1px solid #f4e7d6;border-bottom:1px solid #f4e7d6"><a href="https://waysofwise.com/superstitions" style="font-size:14px;color:#2b1a2e;text-decoration:none"><b style="color:#2563eb">&#128300; Superstitions</b> &nbsp;Kaalu tests superstitions</a></td></tr>
   </table>
  </td></tr>
  <tr><td style="padding:18px 22px 4px;font-family:Arial,Helvetica,sans-serif">
   <p style="margin:0 0 10px;font-size:15px;font-weight:bold;color:#2b1a2e">Know a curious kid? Share the stories &#10024;</p>
   <a href="https://wa.me/?text=Short%20animated%20stories%20of%20old%20wisdom%20for%20kids%3A%20a%20Taoist%20alley%20cat%2C%20the%20Rig%20Veda%2C%20and%20science%20vs%20superstition.%20Free%2C%20no%20ads.%20https%3A%2F%2Fwaysofwise.com" style="display:inline-block;margin:0 6px 8px 0;background:#25d366;color:#ffffff;text-decoration:none;font-weight:bold;font-size:14px;padding:10px 18px;border-radius:999px">Share on WhatsApp</a>
   <a href="mailto:?subject=Stories%20of%20old%20wisdom%20for%20kids&amp;body=Short%20animated%20stories%20of%20old%20wisdom%20for%20kids.%20Free%20to%20join%2C%20no%20ads%3A%20https%3A%2F%2Fwaysofwise.com" style="display:inline-block;margin:0 6px 8px 0;background:#2a1b2e;color:#ffd166;text-decoration:none;font-weight:bold;font-size:14px;padding:10px 18px;border-radius:999px">Email a friend</a>
  </td></tr>
  <tr><td style="padding:8px 22px 20px;font-family:Arial,Helvetica,sans-serif">
   <p style="margin:0;font-size:13px;color:#7a6a78"><b style="color:#2b1a2e">Free to join &middot; No ads &middot; Made for kids and families</b><br><a href="https://waysofwise.com" style="color:#c2410c;text-decoration:none;font-weight:bold">waysofwise.com</a></p>
  </td></tr>
 </table>
 <p style="margin:14px 4px 0;font-size:12px;color:#9a8a98;text-align:center">You got this email because of an action on waysofwise.com.</p>$ft$ || E'\n</div></div>')
    else h || E'\n' || $ft$ <!--wotw-footer-->
 <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:22px 0 0;background:#ffffff;border-radius:20px;border:1px solid #f1dfc8">
  <tr><td style="padding:22px 22px 6px;font-family:Arial,Helvetica,sans-serif;color:#2b1a2e">
   <table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>
    <td style="vertical-align:middle;padding:0 12px 0 0"><a href="https://waysofwise.com"><img src="https://waysofwise.com/img/logo/mark-192.png" width="44" height="44" alt="" style="display:block;width:44px;height:44px;border:0;border-radius:12px"></a></td>
    <td style="vertical-align:middle;font-family:Arial,Helvetica,sans-serif"><a href="https://waysofwise.com" style="font-size:17px;font-weight:bold;color:#2b1a2e;text-decoration:none">The Ways of the Wise</a><br><span style="font-size:13px;color:#7a6a78">Old wisdom, told as short animated stories</span></td>
   </tr></table>
   <p style="margin:16px 0 8px;font-size:14px;line-height:1.5;color:#4a3a48">We exist to pass the world's oldest wisdom to young minds, one short story at a time.</p>
  </td></tr>
  <tr><td style="padding:4px 22px 0;font-family:Arial,Helvetica,sans-serif">
   <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
    <tr><td style="padding:6px 0;border-top:1px solid #f4e7d6"><a href="https://waysofwise.com/whisker" style="font-size:14px;color:#2b1a2e;text-decoration:none"><b style="color:#e8833a">&#128049; Whisker</b> &nbsp;the Taoist alley cat</a></td></tr>
    <tr><td style="padding:6px 0;border-top:1px solid #f4e7d6"><a href="https://waysofwise.com/vedas" style="font-size:14px;color:#2b1a2e;text-decoration:none"><b style="color:#c2410c">&#128293; Vedas</b> &nbsp;Baba and Baby in the Rig Veda</a></td></tr>
    <tr><td style="padding:6px 0;border-top:1px solid #f4e7d6;border-bottom:1px solid #f4e7d6"><a href="https://waysofwise.com/superstitions" style="font-size:14px;color:#2b1a2e;text-decoration:none"><b style="color:#2563eb">&#128300; Superstitions</b> &nbsp;Kaalu tests superstitions</a></td></tr>
   </table>
  </td></tr>
  <tr><td style="padding:18px 22px 4px;font-family:Arial,Helvetica,sans-serif">
   <p style="margin:0 0 10px;font-size:15px;font-weight:bold;color:#2b1a2e">Know a curious kid? Share the stories &#10024;</p>
   <a href="https://wa.me/?text=Short%20animated%20stories%20of%20old%20wisdom%20for%20kids%3A%20a%20Taoist%20alley%20cat%2C%20the%20Rig%20Veda%2C%20and%20science%20vs%20superstition.%20Free%2C%20no%20ads.%20https%3A%2F%2Fwaysofwise.com" style="display:inline-block;margin:0 6px 8px 0;background:#25d366;color:#ffffff;text-decoration:none;font-weight:bold;font-size:14px;padding:10px 18px;border-radius:999px">Share on WhatsApp</a>
   <a href="mailto:?subject=Stories%20of%20old%20wisdom%20for%20kids&amp;body=Short%20animated%20stories%20of%20old%20wisdom%20for%20kids.%20Free%20to%20join%2C%20no%20ads%3A%20https%3A%2F%2Fwaysofwise.com" style="display:inline-block;margin:0 6px 8px 0;background:#2a1b2e;color:#ffd166;text-decoration:none;font-weight:bold;font-size:14px;padding:10px 18px;border-radius:999px">Email a friend</a>
  </td></tr>
  <tr><td style="padding:8px 22px 20px;font-family:Arial,Helvetica,sans-serif">
   <p style="margin:0;font-size:13px;color:#7a6a78"><b style="color:#2b1a2e">Free to join &middot; No ads &middot; Made for kids and families</b><br><a href="https://waysofwise.com" style="color:#c2410c;text-decoration:none;font-weight:bold">waysofwise.com</a></p>
  </td></tr>
 </table>
 <p style="margin:14px 4px 0;font-size:12px;color:#9a8a98;text-align:center">You got this email because of an action on waysofwise.com.</p>$ft$
  end
$f$;

update public.email_templates
   set default_html = pg_temp.wotw_add_footer(default_html),
       html = pg_temp.wotw_add_footer(html);
