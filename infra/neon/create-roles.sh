#!/usr/bin/env bash
# T-I0-08: create (or rotate) app_migrate, app_rw and app_backup in Neon and store their
# connection strings in Secret Manager. Nothing secret is printed or written to disk.
#
# Usage (Cloud Shell, from the repository root):
#   source ~/fragrance-env.sh
#   read -rs NEON_OWNER_URL && export NEON_OWNER_URL     # paste the owner URL, press Enter
#   bash infra/neon/create-roles.sh
#
# Re-running rotates the three passwords: redeploy Cloud Run afterwards (it reads "latest").
set -euo pipefail
cd "$(dirname "$0")"
# shellcheck source=_common.sh
source ./_common.sh

require psql python3 openssl gcloud
check_psql_version
: "${NEON_OWNER_URL:?Set NEON_OWNER_URL first (read -rs NEON_OWNER_URL && export NEON_OWNER_URL)}"

HOST="$(url_part "$NEON_OWNER_URL" host)"
DB_NAME="$(url_part "$NEON_OWNER_URL" db)"
QUERY="$(url_part "$NEON_OWNER_URL" query)"
require_tls "$QUERY"
if [[ "$HOST" == *"-pooler."* ]]; then
  echo "ERROR: use the DIRECT connection string (turn off 'Connection pooling' in the Neon dialog)." >&2
  exit 1
fi
export DB_NAME
# Stored URLs always use verify-full TLS; only a local test may reuse a plaintext query.
STORE_QUERY="$APP_QUERY"
[[ "${ALLOW_INSECURE_LOCAL:-0}" == "1" ]] && STORE_QUERY="$QUERY"

PW_MIGRATE="$(openssl rand -hex 32)"
PW_RW="$(openssl rand -hex 32)"
PW_BACKUP="$(openssl rand -hex 32)"
export PW_MIGRATE PW_RW PW_BACKUP

echo "1/4 Creating or rotating roles in database '$DB_NAME'..."
psql "$NEON_OWNER_URL" -X -q -f 01-roles-owner.sql >/dev/null

MIGRATE_URL="$(build_url app_migrate "$PW_MIGRATE" "$HOST" "$DB_NAME" "$STORE_QUERY")"
RW_URL="$(build_url app_rw "$PW_RW" "$HOST" "$DB_NAME" "$STORE_QUERY")"
BACKUP_URL="$(build_url app_backup "$PW_BACKUP" "$HOST" "$DB_NAME" "$STORE_QUERY")"
unset PW_MIGRATE PW_RW PW_BACKUP

echo "2/4 Creating schema 'app' and default privileges as app_migrate..."
psql "$(client_url "$MIGRATE_URL")" -X -q -f 02-schema-migrate.sql >/dev/null

echo "3/4 Revoking CREATE on the database from app_migrate..."
psql "$NEON_OWNER_URL" -X -q -f 03-owner-finalize.sql >/dev/null

echo "4/4 Storing connection strings in Secret Manager..."
store() {
  local secret="$1" value="$2" new old
  new="$(printf '%s' "$value" | gcloud secrets versions add "$secret" --data-file=- --format='value(name)')"
  new="${new##*/}"
  # Destroy older versions: the old passwords no longer work and the free tier counts active versions.
  for old in $(gcloud secrets versions list "$secret" --filter="state=ENABLED OR state=DISABLED" --format='value(name)'); do
    old="${old##*/}"
    [[ "$old" == "$new" ]] || gcloud secrets versions destroy "$old" --secret="$secret" --quiet >/dev/null
  done
  echo "   $secret -> version $new"
}
store db-url-migrate "$MIGRATE_URL"
store db-url-app "$RW_URL"
store db-url-backup "$BACKUP_URL"
unset MIGRATE_URL RW_URL BACKUP_URL

echo "Done. Now run: bash infra/neon/verify-roles.sh"
