-- The parts of a Supabase project that supabase/*.sql leans on, for the throwaway test database only (run.sh).
-- Never run this on the live project. It copies the live project's roles and default grants (read 2026-12-24):
-- Supabase lets anon and authenticated use every NEW table and function in public unless a file revokes it,
-- so a forgotten "revoke" shows up here exactly as it would on the site.
create role anon nologin;
create role authenticated nologin;
create role service_role nologin bypassrls;
create role postgres login createdb createrole bypassrls;   -- like Supabase's: runs the SQL files, not a superuser
grant anon, authenticated, service_role to postgres;
do $$ begin execute format('grant create on database %I to postgres', current_database()); end $$;   -- as on Supabase
alter schema public owner to postgres;
grant usage on schema public to anon, authenticated, service_role;
alter default privileges for role postgres in schema public grant all on tables to anon, authenticated, service_role;
alter default privileges for role postgres in schema public grant all on sequences to anon, authenticated, service_role;
alter default privileges for role postgres in schema public grant all on functions to anon, authenticated, service_role;

create schema extensions;
create extension pgcrypto with schema extensions;
grant usage on schema extensions to public;

-- sign-in: only the columns the site's SQL reads. The journeys check (journeys/stack.js) leaves this block out: it runs the
-- real sign-in server, which makes these itself. Keep the two marker lines.
-- SIGN-IN BEGIN
create schema auth;
create table auth.users (
  id uuid primary key default gen_random_uuid(), email varchar(255), email_confirmed_at timestamptz, banned_until timestamptz, last_sign_in_at timestamptz,
  raw_app_meta_data jsonb, raw_user_meta_data jsonb, created_at timestamptz default now(), updated_at timestamptz default now());
create table auth.identities (
  id uuid primary key default gen_random_uuid(), user_id uuid not null references auth.users(id) on delete cascade,
  provider text not null, created_at timestamptz default now());
create table auth.mfa_factors (
  id uuid primary key default gen_random_uuid(), user_id uuid not null references auth.users(id) on delete cascade, status text not null);
create function auth.uid() returns uuid language sql stable as $$
  select nullif(nullif(current_setting('request.jwt.claims', true), '')::jsonb->>'sub', '')::uuid
$$;
grant usage on schema auth to postgres, anon, authenticated, service_role;
-- Supabase lets postgres add and drop triggers on these two; owning them is the plain-Postgres way to allow that
alter table auth.users owner to postgres;
alter table auth.identities owner to postgres;
grant select, delete on auth.mfa_factors to postgres;
-- SIGN-IN END

-- Vault: same calls, but nothing is encrypted (only made-up secrets are ever stored here)
create schema vault;
create table vault.decrypted_secrets (id uuid primary key default gen_random_uuid(), decrypted_secret text, name text unique, description text);
create function vault.create_secret(s text, n text default null, d text default '') returns uuid language sql as $$
  insert into vault.decrypted_secrets (decrypted_secret, name, description) values (s, n, d) returning id
$$;
create function vault.update_secret(i uuid, s text) returns void language sql as $$
  update vault.decrypted_secrets set decrypted_secret = s where id = i
$$;
grant usage on schema vault to postgres;
grant all on vault.decrypted_secrets to postgres;

-- pg_net: web calls are written down, never sent
create schema net;
create table net.calls (id bigint generated always as identity, url text, body jsonb);
create function net.http_post(url text, body jsonb default '{}', params jsonb default '{}', headers jsonb default '{}',
  timeout_milliseconds integer default 5000) returns bigint language sql as $$
  insert into net.calls (url, body) values (url, body) returning id
$$;
grant usage on schema net to postgres;
grant all on net.calls to postgres;
