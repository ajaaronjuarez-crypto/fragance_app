-- T-I0-08 · FND-SEC-08: least-privilege Postgres roles (plan.md §5.3).
-- Run as the Neon project owner role through create-roles.sh, never by hand:
-- passwords come from environment variables and are never printed.
\set ON_ERROR_STOP on
\getenv pw_migrate PW_MIGRATE
\getenv pw_rw PW_RW
\getenv pw_backup PW_BACKUP
\getenv dbname DB_NAME

-- Create each role, or rotate its password when it already exists (idempotent).
SELECT format(
         CASE WHEN EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r.name)
              THEN 'ALTER ROLE %I WITH LOGIN PASSWORD %L'
              ELSE 'CREATE ROLE %I WITH LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS PASSWORD %L'
         END, r.name, r.pw)
FROM (VALUES ('app_migrate', :'pw_migrate'),
             ('app_rw',      :'pw_rw'),
             ('app_backup',  :'pw_backup')) AS r(name, pw)
\gexec

-- Only the three app roles (and the owner) may connect to the app database.
REVOKE ALL ON DATABASE :"dbname" FROM PUBLIC;
GRANT CONNECT ON DATABASE :"dbname" TO app_migrate, app_rw, app_backup;
-- Temporary: lets app_migrate create its schema; revoked by 03-owner-finalize.sql.
GRANT CREATE ON DATABASE :"dbname" TO app_migrate;

-- Nobody uses the public schema.
REVOKE ALL ON SCHEMA public FROM PUBLIC;

ALTER ROLE app_migrate SET search_path = app;
ALTER ROLE app_rw      SET search_path = app;
ALTER ROLE app_backup  SET search_path = app;
-- Defensive limits for the runtime role.
ALTER ROLE app_rw SET statement_timeout = '15s';
ALTER ROLE app_rw SET idle_in_transaction_session_timeout = '60s';
