-- T-I0-08: run as the owner after 02. app_migrate keeps DDL inside schema "app" only.
\set ON_ERROR_STOP on
\getenv dbname DB_NAME
REVOKE CREATE ON DATABASE :"dbname" FROM app_migrate;
