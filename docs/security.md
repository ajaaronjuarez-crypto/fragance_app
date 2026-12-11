# Seguridad y privacidad

| Campo | Valor |
|---|---|
| Estado | **Aprobado v1.0** (2026-12-11) |
| Alcance | I0 Fundaciones; se amplía en cada incremento |
| Fecha | 2026-12-11 |
| Referencias | OWASP MASVS v2, OWASP API Security Top 10 (2023), `threat-model.md`, ADR-0004, ADR-0005 |

> Este documento lista los controles vigentes, los datos que salen a terceros (P2), el inventario de secretos y los procedimientos operativos de seguridad. Es público: no contiene secretos ni valores de configuración sensibles.

## 1. Principios aplicados
- Denegación por defecto: todo endpoint exige sesión salvo una lista explícita.
- Mínimo privilegio: cuentas de servicio y roles de base de datos separados por función.
- Sin secretos de larga duración fuera de Secret Manager; la CI usa credenciales temporales (OIDC).
- Datos personales mínimos; nada sale a terceros sin estar listado en §4.
- Defensa en capas: un control de GitHub y otro en la CI para secretos y dependencias.

## 2. Mapeo con OWASP API Security Top 10 (2023)

| Riesgo | Control en I0 | Req. | Amenaza |
|---|---|---|---|
| API1 Broken Object Level Authorization | Filtro por `user_id` en la capa de datos; prueba con dos usuarios | FND-AUTH-08 | TM-09 |
| API2 Broken Authentication | Passkeys con verificación de usuario; sesión en servidor revocable; límite de intentos; arranque de un solo uso | FND-AUTH-01 a 06 | TM-01 a 04 |
| API3 Broken Object Property Level Authorization | Esquemas de respuesta con `additionalProperties: false`; modelos Pydantic de salida explícitos | FND-SEC-06 | — |
| API4 Unrestricted Resource Consumption | Máximo 1 instancia; tamaño máximo de cuerpo; límite de intentos; alerta de presupuesto | FND-OPS-05, FND-AUTH-06 | TM-12 |
| API5 Broken Function Level Authorization | Denegación por defecto; operaciones sensibles con acceso reciente | FND-AUTH-07 | TM-08, TM-15 |
| API6 Unrestricted Access to Sensitive Business Flows | Arranque y recuperación con límite y auditoría | FND-AUTH-06 | TM-02 |
| API7 Server Side Request Forgery | Sin URL de usuario usada por el servidor, excepto el `endpoint` de push (spike): solo se aceptan hosts de servicios push conocidos | FND-SEC-06 | — |
| API8 Security Misconfiguration | Cabeceras de seguridad; HTTPS obligatorio; errores genéricos; sin documentación interactiva de la API en producción | FND-SEC-01, 09 | TM-10 |
| API9 Improper Inventory Management | Contrato OpenAPI versionado con prueba de deriva; un solo ambiente expuesto | P11 | TM-08 |
| API10 Unsafe Consumption of APIs | En I0 solo el servicio push (spike); clima y LLM se analizan en su PLAN | — | — |

## 3. Mapeo con OWASP MASVS v2 (aplicado a una PWA)

MASVS está pensado para apps nativas; se aplica de forma proporcional y se revisa completo al pasar a SwiftUI (ADR-0001).

| Categoría | Control en I0 | Req. |
|---|---|---|
| MASVS-STORAGE | Solo el último estado conocido en IndexedDB; borrado al cerrar sesión; ningún secreto en el cliente (la cookie es `HttpOnly`) | FND-APP-04, 08 |
| MASVS-CRYPTO | Criptografía delegada a WebAuthn, TLS y bibliotecas estándar; tokens de 256 bits de un generador seguro; Argon2id | FND-AUTH-* |
| MASVS-AUTH | Passkeys con Face ID; sesión en servidor; reautenticación para operaciones sensibles | FND-AUTH-02 a 05 |
| MASVS-NETWORK | Solo HTTPS con HSTS; mismo origen | FND-SEC-01 |
| MASVS-PLATFORM | CSP estricta; `frame-ancestors 'none'`; `Permissions-Policy` restrictiva | FND-SEC-01 |
| MASVS-CODE | Dependencias auditadas; validación de entradas en servidor | FND-SEC-03, 06 |
| MASVS-RESILIENCE | No aplica a una PWA personal (sin ofuscación ni detección de manipulación) | — |
| MASVS-PRIVACY | Sin analítica ni terceros; datos mínimos; §4 | FND-PRV-01, 02 |

## 4. Datos personales que salen a terceros (P2)

| Dato | Tercero | Para qué | Retención | Desde |
|---|---|---|---|---|
| Todos los datos de la app | Neon (procesador) | Almacenamiento | Mientras exista la cuenta | I0 |
| IP y metadatos de cada petición | Google Cloud (Cloud Run y Logging) | Operación del hosting | 30 días | I0 |
| Respaldos cifrados (ilegibles para el proveedor) | Google Cloud Storage | Respaldo | 30 días | I0 |
| Suscripción push (`endpoint`) y contenido de la notificación de prueba | Servicio Web Push de Apple | Spike de push | Según Apple | I0 (spike) |
| Ciudad | Servicio de clima | Clima | Se documenta en I2 | I2 |

Ningún otro dato sale del sistema. Un servicio nuevo que reciba datos personales exige actualizar esta tabla en el mismo PR.

## 5. Inventario de secretos

| Secreto | Dónde vive | Quién lo lee | Rotación |
|---|---|---|---|
| Cadena de conexión `app_rw` | Secret Manager | `run-app` | Al sospechar una fuga y cada 12 meses |
| Cadena de conexión `app_migrate` | Secret Manager | `run-migrate` | Igual |
| Cadena de conexión `app_backup` | Secret Manager | `gh-backup` | Igual |
| Token de arranque | Secret Manager | `run-app` | Se destruye después de usarse |
| Llave privada VAPID | Secret Manager | `run-app` | Si el spike de push se descarta, se destruye |
| Sal del hash de IP | Secret Manager | `run-app` | Cada 12 meses |
| Llave privada de `age` | Fuera de línea: gestor de contraseñas de Aaron y copia impresa | Solo Aaron, al restaurar | Nunca, salvo compromiso; los respaldos anteriores usan la llave anterior |
| Códigos de recuperación | Fuera del teléfono, con Aaron | Solo Aaron | Al usar uno, regenerar si quedan menos de 4 |

Ningún secreto vive en el repositorio, en la PWA ni como secreto de GitHub Actions.

## 6. Procedimientos

### 6.1 Arranque de la cuenta
1. Generar un token aleatorio de al menos 32 bytes y guardarlo como versión del secreto de arranque en Secret Manager.
2. Desplegar y abrir la PWA desde el iPhone; completar el arranque con Face ID.
3. Guardar los 10 códigos de recuperación en el gestor de contraseñas y en papel.
4. Agregar la segunda passkey desde la Mac.
5. Destruir la versión del secreto de arranque y anotar la fecha en el REVIEW.

### 6.2 Recuperación del acceso
1. Abrir la PWA en un dispositivo propio y elegir "recuperar acceso".
2. Escribir un código de recuperación y registrar una passkey nueva con Face ID.
3. Verificar que las sesiones anteriores quedaron revocadas (la auditoría muestra el evento).
4. Si el dispositivo se perdió, borrar su passkey del Llavero de iCloud.
5. Regenerar los códigos si quedan menos de 4.

### 6.3 Cambio de dominio (ADR-0006)
1. Aprobar el dominio nuevo (P12) y configurarlo en Cloud Run con HTTPS.
2. Cambiar `rp_id` y el origen permitido por variable de entorno; desplegar.
3. Entrar en el dominio nuevo con un código de recuperación y registrar una passkey nueva.
4. Reinstalar la PWA desde el dominio nuevo; volver a suscribirse a push si se usa.
5. Regenerar los códigos de recuperación y borrar las passkeys del dominio anterior.
6. Actualizar `architecture.md`, este documento y `threat-model.md`.

### 6.4 Restauración de un respaldo
1. Descargar el respaldo deseado del bucket.
2. Descifrarlo en la Mac con la llave privada de `age`.
3. Restaurarlo en un Postgres local y verificar el conteo de filas por tabla.
4. Para producción: restaurar en una rama nueva de Neon, verificar y cambiar la cadena de conexión. Nunca restaurar sobre la base activa sin un respaldo previo.
5. Anotar fecha, respaldo usado y resultado. La primera prueba con datos reales es criterio de salida de I1.

### 6.5 Sospecha de incidente
1. Revocar todas las sesiones (operación directa en la base con el rol de migración).
2. Rotar los secretos afectados (§5) y redesplegar.
3. Revisar la auditoría y los logs de los últimos 30 días.
4. Si hubo acceso a datos, documentarlo en el REVIEW y abrir una spec de corrección.

## 7. Configuración del repositorio (público)

| Control | Estado esperado | Verificación |
|---|---|---|
| Escaneo de secretos | Activo | AC-SEC-02a |
| Bloqueo de push de secretos | Activo | AC-SEC-02b |
| Alertas y actualizaciones de seguridad de Dependabot | Activas | AC-SEC-03 |
| CodeQL | Activo | — |
| Ruleset en `main` | PR obligatorio, CI en verde, sin push forzado ni borrado | AC-SEC-04 |
| Permisos de `GITHUB_TOKEN` por defecto | Solo lectura | — |
| Aprobación para workflows de colaboradores externos | Requerida | — |

Al 2026-12-11 el repositorio ya es público, pero los controles de esta tabla **aún no están activos**: se activan en IMPLEMENT de I0.

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 0.1 | 2026-12-11 | Borrador inicial (PLAN de I0). |
| 1.0 | 2026-12-11 | Aprobado por Aaron. |
