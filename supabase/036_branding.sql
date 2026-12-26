-- The Ways of the Wise: branding, edited in Admin -> Branding (Kunal, 2026-12-25). Safe to run more than once.
-- * branding: one row. Only what differs from the starting values in brand.js. version goes up with every save.
-- * branding_files: the logo, app icons and share picture, made ready on the admin page (PNG or JPEG only, never SVG).
-- * Everyone may read both: they are what the site shows. Only admins change them.
-- * Saving asks Vercel for a new deploy (pg_net), which writes the branding into the pages (lib/brand-build.js). The
--   address for that is a secret in Vault, named waysofwise_deploy_hook. Without it, the next deploy picks the change up.
-- * Emails: the templates say {{ .SiteName }}, {{ .Tagline }} and {{ .Logo }}; send-email fills them in at once.

create table if not exists public.branding (
  id smallint primary key default 1 check (id = 1),
  settings jsonb not null default '{}'::jsonb check (jsonb_typeof(settings) = 'object'),
  version integer not null default 0,
  updated_at timestamptz not null default now(),
  updated_by uuid references auth.users(id) on delete set null
);
alter table public.branding enable row level security;  -- no policies on purpose: read through branding()
revoke all on public.branding from anon, authenticated;
insert into public.branding (id) values (1) on conflict do nothing;

create table if not exists public.branding_files (
  name text primary key check (name in ('logo', 'icon', 'icon-512', 'icon-192', 'icon-180', 'icon-48', 'maskable-512', 'email-logo', 'share')),
  data text not null check (char_length(data) <= 1400000 and data ~ '^[A-Za-z0-9+/]+={0,2}$'
    and case when name = 'share' then left(data, 4) = '/9j/' else left(data, 11) = 'iVBORw0KGgo' end)
);
alter table public.branding_files enable row level security;  -- no policies on purpose: read through branding_file()
revoke all on public.branding_files from anon, authenticated;

-- What the site shows now: the settings, and a short fingerprint of each picture
create or replace function public.branding() returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('version', b.version, 'settings', b.settings,
    'files', (select coalesce(jsonb_object_agg(f.name, left(md5(f.data), 10)), '{}'::jsonb) from public.branding_files f))
  from public.branding b where b.id = 1
$$;
create or replace function public.branding_file(name text) returns text
language sql stable security definer set search_path = '' as $$
  select f.data from public.branding_files f where f.name = branding_file.name
$$;

-- Refuses anything that could break a page: unknown settings, wrong types, and characters that end a text or a script.
create or replace function public.check_branding(s jsonb) returns void
language plpgsql immutable set search_path = '' as $$
declare k text; v jsonb; lim int; t text;
begin
  if s is null or jsonb_typeof(s) <> 'object' then raise exception 'no settings' using errcode = '22023'; end if;
  for k, v in select * from jsonb_each(s) loop
    lim := case k when 'name' then 60 when 'short_name' then 30 when 'legal_name' then 80 when 'headline' then 40 when 'headline2' then 40
      when 'tagline' then 140 when 'description' then 300 when 'support_email' then 120 end;
    if lim is not null then
      t := v #>> '{}';
      if jsonb_typeof(v) <> 'string' or char_length(btrim(t)) < 2 or char_length(t) > lim then raise exception '% must have 2 to % characters', k, lim using errcode = '22023'; end if;
      if t ~ '[<>"''`\\{}$[:cntrl:]\u2028\u2029]' then raise exception '% has a character that can''t be used: < > " '' ` \ { } $', k using errcode = '22023'; end if;
      if k = 'support_email' and t !~ '^[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+$' then raise exception 'that support email does not look right' using errcode = '22023'; end if;
    elsif k in ('email_logo', 'share_own') then
      if jsonb_typeof(v) <> 'boolean' then raise exception '% must be on or off', k using errcode = '22023'; end if;
    elsif k = 'colors' then
      if jsonb_typeof(v) <> 'object' or exists (select 1 from jsonb_each_text(v) c where c.value is null or c.value !~ '^#[0-9a-f]{6}$'
        or c.key not in ('bg', 'card', 'text', 'muted', 'accent', 'button', 'button_ink', 'second', 'email_bg', 'email_link')) then raise exception 'a colour is not right' using errcode = '22023'; end if;
    elsif k = 'fonts' then
      if jsonb_typeof(v) <> 'object' or exists (select 1 from jsonb_each_text(v) c where c.key not in ('name', 'heading', 'note', 'text')
        or c.value is null or c.value not in ('Yatra One', 'Baloo 2', 'Fredoka', 'Kalam', 'Inter')) then raise exception 'a font is not right' using errcode = '22023'; end if;
    else raise exception 'unknown setting %', k using errcode = '22023';
    end if;
  end loop;
end $$;

-- Asks for a new deploy. true when it was asked. Never fails: the settings are saved either way.
create or replace function public.start_deploy() returns boolean
language plpgsql volatile security definer set search_path = '' as $$
declare u text;
begin
  select d.decrypted_secret into u from vault.decrypted_secrets d where d.name = 'waysofwise_deploy_hook';
  if u is null or u not like 'https://api.vercel.com/v1/integrations/deploy/%' then return false; end if;
  perform net.http_post(url := u, body := '{}'::jsonb, headers := '{"Content-Type": "application/json"}'::jsonb, timeout_milliseconds := 10000);
  return true;
exception when others then
  raise warning 'deploy not started: %', sqlerrm; return false;
end $$;

-- files: {"logo": "<base64>", "share": null}; null takes a picture away, a name left out stays as it is
create or replace function public.admin_save_branding(settings jsonb, files jsonb default '{}'::jsonb) returns jsonb
language plpgsql volatile security definer set search_path = '' as $$
declare k text; v text;
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  perform public.check_branding(admin_save_branding.settings);
  for k, v in select * from jsonb_each_text(coalesce(admin_save_branding.files, '{}'::jsonb)) loop
    if v is null then delete from public.branding_files f where f.name = k;
    else insert into public.branding_files as f (name, data) values (k, v) on conflict (name) do update set data = excluded.data; end if;
  end loop;
  update public.branding b set settings = admin_save_branding.settings, version = b.version + 1, updated_at = now(), updated_by = auth.uid() where b.id = 1;
  return public.branding() || jsonb_build_object('publishing', public.start_deploy());
end $$;

revoke execute on function public.check_branding(jsonb), public.start_deploy() from public, anon, authenticated;
revoke execute on function public.admin_save_branding(jsonb, jsonb) from public, anon;
grant execute on function public.admin_save_branding(jsonb, jsonb) to authenticated;
revoke execute on function public.branding(), public.branding_file(text) from public;
grant execute on function public.branding(), public.branding_file(text) to anon, authenticated, service_role;

-- as in 008_email_templates.sql, plus the branding and the logo for emails
create or replace function public.email_settings_secret() returns jsonb
language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('host', s.host, 'port', s.port, 'username', s.username, 'from_name', s.from_name, 'from_email', s.from_email,
    'password', (select d.decrypted_secret from vault.decrypted_secrets d where d.id = s.secret_id),
    'hook_secret', (select d.decrypted_secret from vault.decrypted_secrets d where d.id = s.hook_secret_id),
    'templates', (select jsonb_object_agg(t.kind, jsonb_build_object('subject', t.subject, 'html', t.html)) from public.email_templates t),
    'brand', (select b.settings from public.branding b where b.id = 1), 'brand_logo', public.branding_file('email-logo'))
  from public.email_settings s where s.id = 1
$$;
revoke execute on function public.email_settings_secret() from public, anon, authenticated;
grant execute on function public.email_settings_secret() to service_role;

-- The name typed into the templates becomes the placeholder, in the defaults and in saved ones. The logo stands before the name at the top.
create or replace function pg_temp.wotw_brand_tokens(h text) returns text language sql immutable as $f$
  select replace(replace(replace(h,
    'color:#f6eadb">The Ways of the Wise</p>', 'color:#f6eadb">{{ .Logo }}{{ .SiteName }}</p>'),
    'The Ways of the Wise: short animated stories for kids and families, from old wisdom to school lessons.', '{{ .SiteName }}. {{ .Tagline }}'),
    'The Ways of the Wise', '{{ .SiteName }}')
$f$;
update public.email_templates set subject = pg_temp.wotw_brand_tokens(subject), default_subject = pg_temp.wotw_brand_tokens(default_subject),
  html = pg_temp.wotw_brand_tokens(html), default_html = pg_temp.wotw_brand_tokens(default_html)
where concat(subject, default_subject, html, default_html) like '%The Ways of the Wise%';
-- an empty sender name means the site's name
update public.email_settings set from_name = null where from_name = 'The Ways of the Wise';
notify pgrst, 'reload schema';
