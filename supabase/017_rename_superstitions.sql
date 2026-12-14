-- Rename the series "The Ways of Science" to "The Ways of Superstitions" in saved email templates
-- (the footer from 009 and the welcome email from 014). Links (/science) stay the same.
-- Safe to run more than once.
update public.email_templates set
  html = replace(replace(replace(html, '&#128300; Science</b>', '&#128300; Superstitions</b>'), '>Science</a>', '>Superstitions</a>'), 'The Ways of Science', 'The Ways of Superstitions'),
  default_html = replace(replace(replace(default_html, '&#128300; Science</b>', '&#128300; Superstitions</b>'), '>Science</a>', '>Superstitions</a>'), 'The Ways of Science', 'The Ways of Superstitions')
where html ~ '(Science</b>|>Science</a>|The Ways of Science)' or default_html ~ '(Science</b>|>Science</a>|The Ways of Science)';
