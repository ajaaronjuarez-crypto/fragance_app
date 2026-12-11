"""Entry point of the Cloud Run job ``migrate`` (T-I0-09).

Run with ``python -m fragrance_app.migrate``. In I0 phase A there is no schema yet, so it
only proves that the job can read its secret and open a TLS connection to Postgres with
the ``app_migrate`` role. Alembic migrations are added in T-I0-11.

The connection string is read from ``APP_DATABASE_URL`` (Secret Manager in production) and
is never logged; neither are driver error messages, which may echo connection details.
"""

from __future__ import annotations

import os
import sys

import psycopg

from fragrance_app.logging_config import configure_logging

CONNECT_TIMEOUT_SECONDS = 20  # Neon may need a few seconds to wake its compute.


def main() -> int:
    log = configure_logging(os.environ.get("APP_LOG_LEVEL", "INFO"))
    url = os.environ.get("APP_DATABASE_URL", "")
    if not url:
        log.error("migrate_missing_database_url")
        return 2
    try:
        with psycopg.connect(url, connect_timeout=CONNECT_TIMEOUT_SECONDS) as conn:
            conn.execute("SELECT 1")
    except psycopg.Error as exc:
        log.error("migrate_connection_failed", extra={"exc_type": type(exc).__name__})
        return 1
    log.info("migrate_ok_no_migrations_yet")
    return 0


if __name__ == "__main__":
    sys.exit(main())
