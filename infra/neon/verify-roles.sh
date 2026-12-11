#!/usr/bin/env bash
# T-I0-08 · AC-SEC-08: prove each role connects and has only its own permissions.
# Reads the connection strings from Secret Manager (or from DB_URL_* variables for a local
# test) and prints only PASS/FAIL lines.
set -uo pipefail
cd "$(dirname "$0")" || exit 1
# shellcheck source=_common.sh
source ./_common.sh
require psql

secret() {
  local var="$1" name="$2"
  if [[ -n "${!var:-}" ]]; then printf '%s' "${!var}"; return; fi
  require gcloud
  gcloud secrets versions access latest --secret="$name"
}
MIGRATE="$(secret DB_URL_MIGRATE db-url-migrate)"
RW="$(secret DB_URL_APP db-url-app)"
BACKUP="$(secret DB_URL_BACKUP db-url-backup)"

failures=0
q() { psql "$(client_url "$1")" -X -q -t -A -v ON_ERROR_STOP=1 -c "$2" >/dev/null 2>&1; }
expect_ok()   { if q "$2" "$3"; then echo "PASS  $1"; else echo "FAIL  $1"; failures=$((failures + 1)); fi; }
expect_deny() { if q "$2" "$3"; then echo "FAIL  $1 (was allowed)"; failures=$((failures + 1)); else echo "PASS  $1"; fi; }

tls_note="(TLS: verify-full)"
[[ "$RW" == *"sslmode=verify-full"* ]] || tls_note="(WARNING: not verify-full; local test only)"
echo "Connections $tls_note"
expect_ok   "app_migrate connects"                          "$MIGRATE" "SELECT 1"
expect_ok   "app_rw connects"                               "$RW"      "SELECT 1"
expect_ok   "app_backup connects"                           "$BACKUP"  "SELECT 1"
expect_ok   "app_migrate can create a table in schema app"  "$MIGRATE" "CREATE TABLE app.zz_verify (id int PRIMARY KEY)"
expect_ok   "app_rw can INSERT/UPDATE/DELETE/SELECT"        "$RW"      "INSERT INTO app.zz_verify VALUES (1); UPDATE app.zz_verify SET id = 2; SELECT * FROM app.zz_verify; DELETE FROM app.zz_verify; INSERT INTO app.zz_verify VALUES (3)"
expect_ok   "app_backup can SELECT"                         "$BACKUP"  "SELECT count(*) FROM app.zz_verify"
expect_deny "app_rw cannot create tables"                   "$RW"      "CREATE TABLE app.zz_rw (id int)"
expect_deny "app_rw cannot ALTER tables"                    "$RW"      "ALTER TABLE app.zz_verify ADD COLUMN x int"
expect_deny "app_rw cannot DROP tables"                     "$RW"      "DROP TABLE app.zz_verify"
expect_deny "app_rw cannot create tables in public"         "$RW"      "CREATE TABLE public.zz_rw (id int)"
expect_deny "app_backup cannot INSERT"                      "$BACKUP"  "INSERT INTO app.zz_verify VALUES (4)"
expect_deny "app_backup cannot DELETE"                      "$BACKUP"  "DELETE FROM app.zz_verify"
expect_deny "app_backup cannot create tables"               "$BACKUP"  "CREATE TABLE app.zz_bk (id int)"
expect_deny "app_migrate cannot create other schemas"       "$MIGRATE" "CREATE SCHEMA zz_other"
expect_deny "app_rw cannot create roles"                    "$RW"      "CREATE ROLE zz_role"
expect_ok   "cleanup (app_migrate drops the test table)"    "$MIGRATE" "DROP TABLE app.zz_verify"

echo
if (( failures == 0 )); then echo "RESULT: all checks passed"; else echo "RESULT: $failures check(s) failed"; exit 1; fi
