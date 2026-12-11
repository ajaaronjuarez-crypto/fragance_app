# Runbook: preparar Neon Postgres (T-I0-08)

| Campo | Valor |
|---|---|
| Tarea | T-I0-08 |
| Requerimientos | FND-SEC-08 |
| Criterios | AC-SEC-08 (mínimo privilegio) |
| Quién | Aaron (Claude no tiene acceso a Neon) |
| Depende de | T-I0-07 (`infra/setup-gcp.md`): los secretos `db-url-*` ya existen |
| Tiempo | ~30 minutos |
| Costo | 0 USD (plan Free: 1 GB por proyecto, 100 CU-hora al mes, ADR-0003) |

> Lo único que harás a mano en Neon es crear el proyecto y copiar una cadena de conexión. Los roles, sus contraseñas y su registro en Secret Manager los hace `infra/neon/create-roles.sh` en Cloud Shell, **sin mostrar ni guardar en disco ninguna contraseña**. El script se probó contra Postgres 17 local (incluida la rotación y un `pg_dump` con `app_backup`); lo único que no se pudo probar localmente es la verificación TLS contra el certificado real de Neon, que el paso 4 comprueba.

## 1. Cuenta y proyecto

1. Entra a <https://neon.com> → **Sign up** (con tu cuenta de GitHub o Google). Elige el plan **Free**. Si en algún momento pide tarjeta o un plan de pago, **detente y avisa**.
2. **Create project** con estos valores:

| Campo | Valor |
|---|---|
| Project name | `fragrance-app` |
| Postgres version | 17 |
| Cloud provider | AWS |
| Region | **AWS US East 1 (N. Virginia)**, `aws-us-east-1` (junto a Cloud Run en `us-east1`) |
| Database name (si lo pregunta) | `fragrance` (si no lo pregunta, `neondb` también sirve: los scripts lo detectan) |

3. Si el asistente ofrece extras (Neon Auth, Data API, integraciones), **no los actives**: no están en el plan.

## 2. Copiar la cadena de conexión del dueño

En el panel del proyecto: **Connect** (o *Connection details*):

- Branch: `main` · Database: la del paso anterior · Role: el rol dueño (`neondb_owner`).
- **Connection pooling: desactivado** (conexión directa; el script lo comprueba).
- Pulsa **Show password** y copia la cadena completa. Empieza con `postgresql://` y termina con `sslmode=require` (puede incluir `&channel_binding=require`).

No la pegues en ningún otro lado: solo en el paso 3.

## 3. Crear los roles (Cloud Shell)

```bash
cd ~/fragance_app && git pull && source ~/fragrance-env.sh
read -rs NEON_OWNER_URL && export NEON_OWNER_URL   # pega la cadena y pulsa Enter (no se ve en pantalla)
bash infra/neon/create-roles.sh
unset NEON_OWNER_URL
```

Salida esperada:

```
1/4 Creating or rotating roles in database 'fragrance'...
2/4 Creating schema 'app' and default privileges as app_migrate...
3/4 Revoking CREATE on the database from app_migrate...
4/4 Storing connection strings in Secret Manager...
   db-url-migrate -> version 1
   db-url-app -> version 1
   db-url-backup -> version 1
Done. Now run: bash infra/neon/verify-roles.sh
```

Si dice `psql >= 15 is required`, ejecuta `sudo apt-get install -y postgresql-client` y repite.

Qué crea (`plan.md` §5.3):

| Rol | Permisos | Secreto |
|---|---|---|
| `app_migrate` | Dueño del esquema `app` (DDL solo dentro de `app`); no puede crear otros esquemas | `db-url-migrate` |
| `app_rw` | `SELECT`, `INSERT`, `UPDATE`, `DELETE` en `app`; sin DDL; `statement_timeout` de 15 s | `db-url-app` |
| `app_backup` | Solo `SELECT` en `app` (para `pg_dump`) | `db-url-backup` |

Ninguno es superusuario ni puede crear roles o bases. El esquema `public` queda sin permisos para nadie. Las contraseñas son de 256 bits y las cadenas guardadas exigen TLS con verificación del certificado y del nombre del servidor (`sslmode=verify-full`, `threat-model.md` TM-21) y `channel_binding=require`.

## 4. Verificar (AC-SEC-08)

```bash
bash infra/neon/verify-roles.sh
```

Esperado: la línea `Connections (TLS: verify-full)`, 16 líneas `PASS` y al final `RESULT: all checks passed`. El script crea y borra una tabla de prueba `app.zz_verify`.

## 5. Recomendado: cambiar la contraseña del dueño

La cadena del dueño pasó por tu portapapeles. En Neon: **Roles → `neondb_owner` → Reset password**, y **no** la guardes en ningún lado: la app nunca la usa. Si algún día necesitas rotar las contraseñas de la app, obtienes una nueva desde la consola de Neon y repites el paso 3 (el script rota las tres contraseñas y destruye las versiones anteriores de los secretos; después hay que redesplegar).

## 6. Qué reportar en el hilo

1. La salida de `create-roles.sh` (solo números de versión; no contiene secretos).
2. La salida completa de `verify-roles.sh`.
3. El nombre de la base y la región que elegiste (no son secretos).

## 7. Limitaciones aceptadas

- El plan Free de Neon no permite restringir por IP: el acceso depende de contraseñas de 256 bits y TLS (riesgo ya contemplado en `threat-model.md`).
- La restauración nativa de Neon cubre solo 6 horas; los respaldos diarios cifrados llegan en T-I0-20 (ADR-0005).
