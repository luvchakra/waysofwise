-- More than one worker token at a time: each Claude session that runs media jobs can add its own token
-- (hash only) without replacing the token another session is still using. worker_access (011) keeps working.
-- The founder's off switch (Admin > Voices, admin_worker_off) now clears every token. Safe to run more than once.

create table if not exists public.worker_tokens (
  token_hash text primary key,
  label text,
  created_at timestamptz not null default now()
);
alter table public.worker_tokens enable row level security;  -- no policies on purpose

create or replace function public.worker_ok(p_token text) returns boolean
language sql stable security definer set search_path = '' as $$
  select coalesce(length(p_token) >= 32, false) and (
    exists (select 1 from public.worker_access w where w.id = 1 and w.token_hash is not null
            and w.token_hash = encode(extensions.digest(convert_to(p_token, 'UTF8'), 'sha256'), 'hex'))
    or exists (select 1 from public.worker_tokens t
            where t.token_hash = encode(extensions.digest(convert_to(p_token, 'UTF8'), 'sha256'), 'hex')));
$$;

create or replace function public.admin_worker_status() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  return (select jsonb_build_object('on', w.token_hash is not null or exists (select 1 from public.worker_tokens),
    'updated_at', greatest(w.updated_at, (select max(created_at) from public.worker_tokens))) from public.worker_access w where w.id = 1);
end $$;

create or replace function public.admin_worker_off() returns void
language plpgsql volatile security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'admins only' using errcode = '42501'; end if;
  update public.worker_access set token_hash = null, updated_at = now() where id = 1;
  delete from public.worker_tokens where true;
end $$;

revoke execute on function public.worker_ok(text), public.admin_worker_status(), public.admin_worker_off() from public;
grant execute on function public.worker_ok(text) to anon, authenticated;
grant execute on function public.admin_worker_status(), public.admin_worker_off() to authenticated;
