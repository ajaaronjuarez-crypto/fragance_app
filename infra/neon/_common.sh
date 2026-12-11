# Shared helpers for the Neon scripts (sourced, not executed).
# shellcheck shell=bash

require() {
  for cmd in "$@"; do
    command -v "$cmd" >/dev/null 2>&1 || { echo "ERROR: '$cmd' is not installed." >&2; exit 1; }
  done
}

check_psql_version() {
  local major
  major="$(psql_major)"
  if (( major < 15 )); then
    echo "ERROR: psql >= 15 is required (found $major). In Cloud Shell: sudo apt-get install -y postgresql-client" >&2
    exit 1
  fi
}

# url_part <url> <host|db|query>: parse a postgres URL without printing credentials.
url_part() {
  python3 -I - "$1" "$2" <<'PY'
import sys
from urllib.parse import urlsplit
u = urlsplit(sys.argv[1])
part = sys.argv[2]
if part == "host":
    print(u.hostname + (f":{u.port}" if u.port else ""))
elif part == "db":
    print(u.path.lstrip("/"))
elif part == "query":
    print(u.query)
PY
}

# build_url <user> <password> <host> <db> <query>
build_url() {
  python3 -I - "$1" "$2" "$3" "$4" "$5" <<'PY'
import sys
from urllib.parse import quote
user, pw, host, db, query = sys.argv[1:6]
print(f"postgresql://{quote(user, safe='')}:{quote(pw, safe='')}@{host}/{quote(db, safe='')}"
      + (f"?{query}" if query else ""))
PY
}

# Connection options stored for the app roles (threat-model TM-21: verify-full TLS).
# sslrootcert=system uses the OS trust store (libpq >= 16); Neon uses a public CA.
export APP_QUERY="sslmode=verify-full&sslrootcert=system&channel_binding=require"
SYSTEM_CA_FILE="/etc/ssl/certs/ca-certificates.crt"

psql_major() { psql --version | sed -E 's/[^0-9]*([0-9]+).*/\1/'; }

# client_url <url>: the URL psql in this shell should use. With libpq < 16, which does not
# understand sslrootcert=system, point to the system CA file instead (same verification).
client_url() {
  if (( $(psql_major) < 16 )) && [[ "$1" == *"sslrootcert=system"* ]]; then
    printf '%s' "${1/sslrootcert=system/sslrootcert=$SYSTEM_CA_FILE}"
  else
    printf '%s' "$1"
  fi
}

require_tls() {
  local query="$1"
  if [[ "$query" != *"sslmode=require"* && "$query" != *"sslmode=verify-full"* ]]; then
    if [[ "${ALLOW_INSECURE_LOCAL:-0}" != "1" ]]; then
      echo "ERROR: the connection string must include sslmode=require (Neon always does)." >&2
      exit 1
    fi
  fi
}
