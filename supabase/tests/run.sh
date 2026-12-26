#!/usr/bin/env bash
# Builds a throwaway database from supabase/*.sql, checks it, and deletes it. Free: nothing is hosted anywhere.
#   sudo bash supabase/tests/run.sh          (needs Postgres 15 or newer installed; the live project runs 17)
# It can't touch the live database: the server it starts lives in a temporary folder, has no network port, and is
# the only one the commands below can reach (a socket inside that folder). Web calls made by the SQL are only recorded.
set -euo pipefail
cd "$(dirname "$0")/../.."
unset ${!PG@} DATABASE_URL SUPABASE_URL SUPABASE_KEY
bin=$(ls -d /usr/lib/postgresql/*/bin | sort -V | tail -1)
tmp=$(mktemp -d /tmp/wotw-db.XXXXXX)
as() { if [ "$(id -u)" = 0 ]; then runuser -u postgres -- "$@"; else "$@"; fi; }
trap 'as "$bin/pg_ctl" -D "$tmp/data" -m immediate stop >/dev/null 2>&1 || true; rm -rf "$tmp"' EXIT
if [ "$(id -u)" = 0 ]; then chown postgres "$tmp"; fi
as "$bin/initdb" -D "$tmp/data" -U supabase_admin -A trust -E UTF8 --locale=C.UTF-8 >/dev/null
as "$bin/pg_ctl" -D "$tmp/data" -w -l "$tmp/data/log" -o "-k $tmp -c listen_addresses='' -c fsync=off" start >/dev/null
chmod 755 "$tmp"
db() { local u=$1; shift; "$bin/psql" -X -q -v ON_ERROR_STOP=1 -h "$tmp" -U "$u" -d wotw "$@"; }
"$bin/createdb" -h "$tmp" -U supabase_admin wotw
db supabase_admin -f supabase/tests/stand_in.sql

# Every file in order, each one twice, because each says it is safe to run again. The pg_net line is left out:
# that extension exists only on Supabase, and stand_in.sql has the recording version.
for f in supabase/setup.sql supabase/[0-9][0-9][0-9]_*.sql; do
  for pass in first second; do
    if ! sed '/^create extension if not exists pg_net /d' "$f" | db postgres -o /dev/null -f - 2>"$tmp/err"; then
      echo "::error file=$f::$f fails on its $pass run"; cat "$tmp/err"; exit 1
    fi
  done
done
echo "ok   every file in supabase/ applies in order, twice"

# Emails written in code load nothing from the web and hide nothing (the templates in the database are checked in checks.sql)
if grep -niE '<(img|image|link|script|iframe|video|audio|source|object|embed)\b|\b(src|srcset|background|poster)=|[:,] *url\(|@import|display: *none' \
  supabase/email-templates/*.html supabase/functions/send-email/index.ts api/invite.js lib/mail.js | grep -v 'src="cid:logo"'; then   # cid: the logo inside the email itself
  echo "::error::an email must not load anything from the web or hide text: mail apps then show a warning"; exit 1
fi
echo "ok   emails written in code load nothing"

# The database functions the site calls, read from its code
grep -hoE "\b(rpc|call)\(\s*['\"][a-z_]+['\"]" ./*.html ./*.js api/*.js lib/*.js supabase/functions/*/*.ts |
  grep -oE "['\"][a-z_]+['\"]" | tr -d "'\"" | sort -u > "$tmp/calls"
[ "$(wc -l < "$tmp/calls")" -ge 40 ] || { echo "::error::found only $(wc -l < "$tmp/calls") database calls in the site's code: the search in run.sh needs an update"; exit 1; }
# Every series list the site knows (LISTS in lib/shared.js), as one JSON array of lists
lists=$(grep '^const LISTS' lib/shared.js | grep -oE '[a-z]+\.json')
{ echo '['; sep=''; for l in $lists; do echo "$sep"; cat "$l"; sep=','; done; echo ']'; } > "$tmp/lists.json"
export WOTW_LISTS="$tmp/lists.json"

db supabase_admin -v calls="$(cat "$tmp/calls")" -f supabase/tests/checks.sql 2>&1 | sed -E 's/^psql:[^ ]+ (NOTICE|WARNING):  //'
