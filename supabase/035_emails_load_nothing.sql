-- The Ways of the Wise: emails load nothing from the web, so no mail app hides pictures behind a "Show images" warning
-- (the founder, 2026-12-25). The logo picture in every template becomes the name in styled text, in the defaults and in saved
-- templates, and a template that would load something can't be saved. Safe to run more than once.

create or replace function pg_temp.wotw_no_pictures(h text) returns text language sql immutable as $f$
  select regexp_replace(regexp_replace(h,
    '<img [^>]*waysofwise\.com/img/logo/[^>]*>', '<p style="margin:0;font-size:15px;line-height:1.3;font-weight:bold;color:#f6eadb">The Ways of the Wise</p>', 'gi'),
    '<img\M[^>]*>', '', 'gi')
$f$;

update public.email_templates set html = pg_temp.wotw_no_pictures(html), default_html = pg_temp.wotw_no_pictures(default_html)
where html ~* '<img\M' or default_html ~* '<img\M';

-- true when a mail app would have to fetch something to show this email. Links (href) are fine: nothing loads until a tap.
create or replace function public.email_loads_something(html text) returns boolean
language sql immutable set search_path = '' as $$
  select html ~* '<\s*(img|image|link|script|iframe|video|audio|source|object|embed)\M|\m(src|srcset|background|poster)\s*=|\murl\s*\(|@import'
$$;
revoke execute on function public.email_loads_something(text) from public, anon, authenticated;

-- as in 008, plus the refusal
create or replace function public.admin_save_email_template(kind text, subject text default null, html text default null, reset boolean default false) returns jsonb
language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  if not exists (select 1 from public.email_templates t where t.kind = admin_save_email_template.kind) then raise exception 'no such template' using errcode = '22023'; end if;
  if reset then
    update public.email_templates t set subject = t.default_subject, html = t.default_html, updated_at = now(), updated_by = auth.uid() where t.kind = admin_save_email_template.kind;
  else
    if coalesce(btrim(subject), '') = '' or coalesce(btrim(html), '') = '' then raise exception 'subject and body are needed' using errcode = '22023'; end if;
    if public.email_loads_something(html) then raise exception 'Pictures and other files from the web make mail apps show a warning. Use text only.' using errcode = '22023'; end if;
    update public.email_templates t set subject = btrim(admin_save_email_template.subject), html = admin_save_email_template.html, updated_at = now(), updated_by = auth.uid()
    where t.kind = admin_save_email_template.kind;
  end if;
  return public.admin_email_templates();
end $$;
revoke execute on function public.admin_save_email_template(text, text, text, boolean) from public, anon;
grant execute on function public.admin_save_email_template(text, text, text, boolean) to authenticated;
