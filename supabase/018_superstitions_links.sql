-- The Ways of Superstitions moved from /science to /superstitions (the old address still redirects for now).
-- Point the saved email templates (footer from 009, welcome email from 014) at the new address.
-- Safe to run more than once.
update public.email_templates set
  html = replace(html, 'https://waysofwise.com/science"', 'https://waysofwise.com/superstitions"'),
  default_html = replace(default_html, 'https://waysofwise.com/science"', 'https://waysofwise.com/superstitions"')
where html like '%https://waysofwise.com/science"%' or default_html like '%https://waysofwise.com/science"%';
