# Plan técnico: I0 Fundaciones

| Campo | Valor |
|---|---|
| Estado | **Aprobado v1.0** (2026-12-11) |
| Incremento | I0 Fundaciones |
| Etapa SDD | PLAN |
| Fecha | 2026-12-11 |
| Depende de | `spec.md` v1.1, `acceptance.md` v1.1, ADR-0001 a ADR-0006 |

> Este plan define *cómo* se cumple `spec.md`. Las decisiones tecnológicas se justifican en los ADR de `docs/adr/`; aquí solo se resumen. Las decisiones marcadas **Decisión aprobada** recogen respuestas de Aaron en el PLAN del 2026-12-11; el resto quedó aprobado con este documento el 2026-12-11. Los detalles marcados "verificar en TASKS" son límites de proveedores que se confirman contra la documentación oficial al implementar.

## 1. Decisiones del PLAN

| # | Tema | Decisión | Estado | ADR |
|---|---|---|---|---|
| PL-1 | Distribución | PWA primero, app nativa después | Decisión aprobada (Fase 0) | ADR-0001 |
| PL-2 | Hosting | Google Cloud Run, región `us-east1`, un contenedor que sirve API y PWA en el mismo origen; máximo 1 instancia | Decisión aprobada | ADR-0002 |
| PL-3 | Datos y ontología | Neon Postgres (capa gratuita) como fuente de verdad; ontología en Turtle versionado; proyección RDF en memoria para SHACL y SPARQL | Decisión aprobada | ADR-0003 |
| PL-4 | Autenticación | Passkeys (WebAuthn), sesión en servidor con cookie, token de arranque de un solo uso, 10 códigos de recuperación y segunda passkey en la Mac | Decisión aprobada | ADR-0004 |
| PL-5 | Respaldo | `pg_dump` diario cifrado con `age` hacia Cloud Storage, retención 30 días | Decisión aprobada | ADR-0005 |
| PL-6 | Dominio | URL gratuita de Cloud Run en I0; dominio propio antes de compartir con otros usuarios | Decisión aprobada | ADR-0006 |
| PL-7 | Backend | Python con FastAPI | Decisión aprobada | Este plan §3 |
| PL-8 | Frontend | TypeScript con Svelte y Vite, con plugin PWA | Decisión aprobada | Este plan §3 |
| PL-9 | Repositorio | Público (Aaron lo cambió el 2026-12-11) para tener gratis escaneo de secretos con bloqueo de push y protección de `main` | Decisión aprobada | Este plan §6.2 |

## 2. Arquitectura resumida

El detalle (diagramas, flujos y límites de confianza) va en `docs/architecture.md` (lote 2).

```
iPhone (PWA instalada)
  ├─ Service worker: caché del shell de la app
  ├─ IndexedDB: último estado conocido (sin conexión)
  └─ HTTPS (mismo origen)
        │
Google Cloud Run (us-east1, máx. 1 instancia, escala a cero)
  └─ Contenedor único
       ├─ FastAPI: /api/v1/*  (auth, meta, push de prueba)
       ├─ Archivos estáticos de la PWA (build de Svelte)
       └─ /healthz
        │ TLS
Neon Postgres (us-east-1)          Secret Manager (GCP)
                                    Cloud Storage: respaldos cifrados
GitHub Actions ── Workload Identity Federation ──> GCP (desplegar, respaldar)
```

Un solo origen evita CORS, simplifica la política de seguridad de contenido y hace que la passkey, la cookie y el service worker compartan dominio.

## 3. Stack

### 3.1 Backend
| Elemento | Elección | Motivo |
|---|---|---|
| Lenguaje | Python 3.13 | Dominio de Aaron; RDFLib y pySHACL para I1 |
| Framework | FastAPI con Pydantic v2 | Validación de entradas declarativa (FND-SEC-06) y OpenAPI generado (P11) |
| Acceso a datos | SQLAlchemy 2 con psycopg 3; migraciones con Alembic | Estándar, portable a cualquier Postgres |
| WebAuthn | `webauthn` (py_webauthn, Duo Labs) | Biblioteca mantenida; verifica las ceremonias en el servidor |
| Hash de códigos | `argon2-cffi` (Argon2id) | Hash lento y resistente para códigos de recuperación |
| Push (spike) | `pywebpush` con llaves VAPID | Solo para AC-APP-06 |
| Gestor de paquetes | `uv` | Rápido, con lockfile |
| Calidad | `ruff` (lint y formato), `mypy`, `pytest`, `pip-audit` | CI mínima (FND-SEC-05) |

### 3.2 Frontend
| Elemento | Elección | Motivo |
|---|---|---|
| Lenguaje | TypeScript estricto | Errores detectados antes de llegar al iPhone |
| Framework | Svelte 5 con Vite (sin SvelteKit) | Curva de aprendizaje baja, bundle pequeño, sin servidor propio |
| PWA | `vite-plugin-pwa` (Workbox) | Manifest y service worker generados; registro por archivo externo para no romper la CSP |
| WebAuthn en cliente | `@simplewebauthn/browser` | Codifica las opciones y respuestas de WebAuthn |
| Almacenamiento local | IndexedDB con un envoltorio mínimo (`idb-keyval`) | Persistencia sin conexión (FND-APP-04, 05) |
| Calidad | `eslint`, `svelte-check`, `vitest`, `npm audit` | CI mínima |

### 3.3 Pruebas de punta a punta
Playwright con Chromium y su **autenticador virtual de WebAuthn**, para automatizar arranque, acceso, cierre de sesión y recuperación sin un iPhone. Lo que depende de iOS (instalación, Face ID, persistencia, push) se verifica a mano en el spike.

## 4. Diseño por requerimiento

### 4.1 Modelo de datos (Postgres)

Todas las tablas con datos personales llevan `user_id` (FND-AUTH-08). Identificadores UUID v4. Tiempos en UTC.

| Tabla | Campos principales | Notas |
|---|---|---|
| `app_user` | `id`, `created_at`, `display_name` | RN-I0-01: restricción que impide más de una fila mientras no exista spec multiusuario |
| `bootstrap_state` | `id` (fijo = 1), `consumed_at` | Marca atómica de que el arranque ya ocurrió (FND-AUTH-01) |
| `webauthn_credential` | `id`, `user_id`, `credential_id` (único), `public_key`, `sign_count`, `transports`, `nickname`, `created_at`, `last_used_at` | Solo llave pública; nunca secretos |
| `webauthn_challenge` | `id`, `challenge`, `purpose`, `user_id` nulo, `expires_at`, `consumed_at` | Un solo uso, vence en 5 minutos |
| `session` | `id`, `user_id`, `token_hash` (SHA-256, único), `created_at`, `expires_at`, `revoked_at` | El token en claro solo existe en la cookie (FND-AUTH-03, 04) |
| `recovery_code` | `id`, `user_id`, `code_hash` (Argon2id), `used_at` | RN-I0-02 |
| `auth_attempt` | `bucket_key` (hash), `window_start`, `failures`, `locked_until` | Límite de intentos (FND-AUTH-06) |
| `audit_event` | `id`, `occurred_at`, `event_type`, `outcome`, `user_id` nulo | FND-SEC-07; se purga a los 30 días (FND-PRV-02) |
| `push_subscription` | `id`, `user_id`, `endpoint`, `p256dh`, `auth`, `created_at` | Solo para el spike; se borra si el spike concluye que la push no se usará |

### 4.2 Autenticación (FND-AUTH-*)
Detalle en ADR-0004 y en `contracts/auth-api.yaml`.

- **Arranque (AUTH-01):** el endpoint de arranque exige el token guardado en Secret Manager (comparación en tiempo constante). En una sola transacción crea el usuario, registra la passkey, genera los 10 códigos de recuperación, que se muestran una sola vez, y marca `bootstrap_state.consumed_at`. Cualquier intento posterior responde 404 y se audita. Después se destruye la versión del secreto (procedimiento en `security.md`).
- **Passkeys (AUTH-02):** `rp_id` igual al host de producción; `userVerification: required` (Face ID); `residentKey: required` (passkey detectable, sin nombre de usuario); `attestation: none`; algoritmos ES256 y RS256. El reto se guarda en el servidor y se consume una sola vez.
- **Sesión (AUTH-03, 04):** token aleatorio de 256 bits en la cookie `__Host-session` (`Secure`, `HttpOnly`, `SameSite=Strict`, `Path=/`). En la base solo se guarda su SHA-256. Vence de forma absoluta a los 30 días. Cerrar sesión marca `revoked_at`; toda petición verifica la sesión contra la base.
- **Protección CSRF:** `SameSite=Strict` más una verificación del encabezado `Origin` en todo método que modifique datos.
- **Recuperación (AUTH-05):** un código válido abre una ceremonia de registro de una passkey nueva. Al completarla, el código queda usado y se revocan todas las sesiones. Con sesión válida y una verificación reciente de passkey se pueden regenerar los códigos (invalida los anteriores).
- **Límite de intentos (AUTH-06):** se aplica a acceso, recuperación y arranque. La llave del contador es un hash con sal de la IP (la IP en claro no se guarda) más un contador global. Parámetros iniciales: 5 fallos en 15 minutos por llave bloquean esa llave 15 minutos; 20 fallos globales en 15 minutos bloquean el endpoint 15 minutos. Se configuran por variable de entorno.
- **Denegación por defecto (AUTH-07):** una dependencia de FastAPI exige sesión en el router `/api/v1`; las excepciones (endpoints de autenticación, `/healthz`) están en una lista explícita que la prueba AC-AUTH-07 compara con las rutas registradas.
- **Propiedad del recurso (AUTH-08):** todo acceso a datos filtra por `user_id` de la sesión en la capa de repositorio, no en el endpoint.

### 4.3 Aplicación (FND-APP-*)
- **Instalación (APP-01):** manifest con `display: standalone`, íconos y `start_url`. Se verifica en el iPhone (AC-APP-01).
- **Pantalla inicial (APP-02, 03):** al abrir, la app consulta `GET /api/v1/me`. Con 401 muestra la pantalla de acceso; con 200 muestra el inventario vacío, el botón de cerrar sesión y la versión.
- **Sin conexión (APP-04):** el service worker precarga el shell. La última respuesta de `/api/v1/me` y del inventario (vacío en I0) se guarda en IndexedDB junto con la fecha de vencimiento de la sesión. Sin red, se muestra ese estado con el indicador "sin conexión" solo si la sesión no ha vencido localmente y no se cerró. Las escrituras sin red se rechazan en el cliente.
- **Persistencia (APP-05):** la app pide `navigator.storage.persist()` y el spike anota su resultado.
- **Push (APP-06):** un endpoint protegido registra la suscripción y otro envía una notificación de prueba. Si al terminar la semana 1 hay atraso, se recorta (C-3).
- **Versión (APP-07):** el SHA corto del commit se inyecta en el build del frontend. `/healthz` no lo expone (FND-OPS-03).
- **Cierre de sesión (APP-08):** borra IndexedDB y las cachés de datos de la API, y conserva solo el shell.

### 4.4 Seguridad (FND-SEC-*)
| Req. | Implementación |
|---|---|
| SEC-01 | Cloud Run solo sirve HTTPS. Un middleware agrega `Strict-Transport-Security: max-age=31536000`, `Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: no-referrer` y `Permissions-Policy` restrictiva. Verificar en TASKS que el build de Svelte no requiere estilos en línea; si los requiere, usar hashes, nunca `unsafe-inline` en scripts |
| SEC-02 | Escaneo de secretos y bloqueo de push activados en GitHub (gratis al ser público); `gitleaks` en la CI como segunda capa |
| SEC-03 | Alertas y actualizaciones de seguridad de Dependabot; `pip-audit` y `npm audit` en la CI; CodeQL (gratis en repositorios públicos) |
| SEC-04 | Ruleset en `main`: exige PR, CI en verde e historial lineal; bloquea push forzado y borrado |
| SEC-05 | Workflow `ci.yml` en cada PR (ver §6.1) |
| SEC-06 | Modelos Pydantic con tipos, longitudes y formatos; tamaño máximo del cuerpo de la petición; validación espejo en el cliente |
| SEC-07 | Función `audit()` invocada en cada evento listado; prueba por tipo de evento |
| SEC-08 | Cuentas de servicio separadas (§5.2); roles de Postgres separados (§5.3); secretos solo en Secret Manager |
| SEC-09 | Manejador global de excepciones que devuelve `{"error": "internal_error"}` y registra la traza solo en el log del servidor |

### 4.5 Privacidad (FND-PRV-*)
- Sin analítica, fuentes ni CDN externos: todo se sirve desde el mismo origen (AC-PRV-01).
- Logs en JSON con lista blanca de campos: ruta, método, estado, duración e ID de petición. Sin cuerpos, cookies, IP ni encabezados de autorización. Cloud Run registra la IP en su log de peticiones: se documenta en `security.md` y la retención del bucket `_Default` de Cloud Logging es de 30 días (verificar en TASKS).
- Un job de limpieza diario borra filas de `audit_event` y `auth_attempt` de más de 30 días.

### 4.6 Operación y costo (FND-OPS-*)
- **Ambientes (OPS-01):** local con `docker compose` (Postgres local) y producción. Sin staging.
- **Despliegue (OPS-02):** `deploy.yml` corre solo con push a `main` tras la CI en verde: construye la imagen, la sube a Artifact Registry, ejecuta las migraciones como Cloud Run Job y despliega el servicio. La federación de identidad solo acepta tokens del repositorio `ajaaronjuarez-crypto/fragance_app` y de la rama `refs/heads/main`.
- **Salud (OPS-03):** `GET /healthz` responde `{"status":"ok"}` sin consultar la base ni revelar versiones.
- **Costo (OPS-04, 05):** ver §7. Alerta de presupuesto de GCP en 5 USD con avisos al 50, 90 y 100 %. Una alerta de presupuesto **no detiene** el gasto; el gasto se acota con máximo 1 instancia, escala a cero y límites de la capa gratuita (ADR-0002).
- **Respaldo (OPS-06):** ADR-0005.
- **Dominio (OPS-07):** ADR-0006.

## 5. Infraestructura

### 5.1 Recursos de GCP (proyecto único)
Cloud Run (servicio `fragrance-app` y job `migrate`), Artifact Registry (un repositorio, limpieza de imágenes con más de 5 versiones), Secret Manager, Cloud Storage (bucket de respaldos con retención de 30 días y acceso uniforme), Cloud Logging, Workload Identity Federation y presupuesto con alerta.

### 5.2 Cuentas de servicio (mínimo privilegio)
| Cuenta | Uso | Permisos |
|---|---|---|
| `run-app` | Identidad del servicio en ejecución | Leer solo los secretos de la app (cadena de conexión `app_rw`, llaves VAPID) |
| `run-migrate` | Job de migraciones | Leer solo el secreto de `app_migrate` |
| `gh-deploy` | GitHub Actions: desplegar | Subir imágenes al repositorio de Artifact Registry, desplegar el servicio y el job, actuar como `run-app` y `run-migrate` |
| `gh-backup` | GitHub Actions: respaldar | Leer el secreto de `app_backup`; crear objetos en el bucket de respaldos, sin permiso de borrarlos |

### 5.3 Roles de Postgres
| Rol | Permisos |
|---|---|
| `app_migrate` | Dueño del esquema (DDL) |
| `app_rw` | `SELECT`, `INSERT`, `UPDATE` y `DELETE` sobre las tablas de la app; sin DDL |
| `app_backup` | Solo lectura para `pg_dump` |

### 5.4 Secretos
| Secreto | Dónde vive |
|---|---|
| Cadenas de conexión de los 3 roles | Secret Manager |
| Token de arranque | Secret Manager; se destruye tras usarse |
| Llave privada VAPID | Secret Manager |
| Sal del hash de IP | Secret Manager |
| Llave privada de `age` | **Fuera de línea**, con Aaron (gestor de contraseñas y copia impresa); nunca en GCP ni en GitHub |

La CI no tiene secretos de GitHub: obtiene credenciales temporales por federación de identidad.

## 6. Repositorio y CI

### 6.1 Estructura
```
backend/        app FastAPI, pruebas, migraciones Alembic
frontend/       PWA Svelte
ontology/       vacío en I0 (I1)
docs/           specs, ADR y documentos transversales
.github/workflows/  ci.yml, deploy.yml, backup.yml, cleanup.yml
Dockerfile      multietapa: build del frontend con Node y runtime Python que sirve todo
```

`ci.yml` en cada PR y en `main`: `gitleaks`, `ruff`, `mypy`, `pytest`, `pip-audit`, `eslint`, `svelte-check`, `vitest`, `npm audit` (altas y críticas), build de la imagen, prueba de deriva del contrato OpenAPI (el OpenAPI generado debe coincidir con `contracts/auth-api.yaml`) y Playwright de punta a punta contra la imagen con Postgres de servicio.

### 6.2 Implicaciones del repositorio público
- Los workflows usan permisos mínimos (`permissions:` explícito) y no corren con secretos en PR de forks; la federación de identidad solo acepta `main`.
- Los logs de Actions son públicos: ningún paso imprime cadenas de conexión ni datos. Los respaldos no se guardan como artefactos de Actions.
- Las acciones de terceros se fijan por SHA.
- El modelo de amenazas público no debe contener detalles explotables no mitigados; los hallazgos abiertos de severidad alta se registran como issue privado de seguridad o fuera del repositorio hasta corregirse.

## 7. Estimación de costo mensual (FND-OPS-04)

| Servicio | Uso esperado | Capa gratuita | Costo estimado |
|---|---|---|---|
| Cloud Run | Pocos cientos de peticiones al día | 2 M peticiones, 180 000 vCPU-s, 360 000 GiB-s | 0 USD |
| Artifact Registry | Menos de 0.5 GB | 0.5 GB | 0 USD |
| Secret Manager | Unos 7 secretos | Verificar en TASKS (cobro por versión activa por encima de la capa gratuita) | 0 a 0.5 USD |
| Cloud Storage | Respaldos de pocos MB, 30 días | 5 GB-mes en `us-east1` | 0 USD |
| Cloud Logging | Muy por debajo del límite | 50 GiB de ingesta | 0 USD |
| Neon | Menos de 1 GB, pocas horas de cómputo | 1 GB, 100 CU-hora | 0 USD |
| GitHub Actions | Repositorio público | Minutos ilimitados en runners estándar | 0 USD |
| Dominio | No se compra en I0 | — | 0 USD |
| **Total** | | | **0 a 0.5 USD** (techo del presupuesto: 10 USD) |

## 8. Estrategia de pruebas

| Nivel | Herramienta | Cubre |
|---|---|---|
| Unitarias | `pytest`, `vitest` | Hash de tokens, vencimientos, límite de intentos, auditoría, validación |
| API e integración | `pytest` con `httpx` y Postgres real en contenedor | AC-AUTH-*, AC-SEC-01b, 06, 07, 09, AC-OPS-03 |
| Contrato | Prueba de deriva del OpenAPI | P11 |
| Punta a punta | Playwright con autenticador virtual | Arranque, acceso, cierre, recuperación, AC-APP-02, 03, 08 |
| Manual en iPhone | Spike con lista de verificación | AC-APP-01, 04, 05, 06, AC-AUTH-02, 05a |
| Configuración | Revisión con evidencia (capturas o salida de `gh api` y `gcloud`) | AC-SEC-02 a 04, AC-OPS-02, 05, 06, AC-PRV-02 |

Ningún criterio se marca como cumplido sin evidencia real; la evidencia se enlaza en el REVIEW.

## 9. Trazabilidad

| Requerimiento | Diseño | Verificación |
|---|---|---|
| FND-AUTH-01 a 08 | §4.1, §4.2, ADR-0004 | AC-AUTH-* |
| FND-APP-01 a 08 | §4.3 | AC-APP-* |
| FND-SEC-01 a 09 | §4.4, §5, §6 | AC-SEC-* |
| FND-PRV-01, 02 | §4.5 | AC-PRV-* |
| FND-OPS-01 a 07 | §4.6, §5, §7, ADR-0002, 0005, 0006 | AC-OPS-* |
| FND-DOC-01 a 08 | Lote 2 de documentos, ADR-0001 a 0006 | AC-DOC-* |

Los ID de tareas se asignan en `tasks.md` (TASKS) y se citan en commits, PR y pruebas (P10).

## 10. Riesgos del plan

| Riesgo | Mitigación |
|---|---|
| Passkeys fallan de forma intermitente en la PWA instalada (reportes en foros de Apple, S-I0-1) | Probar en el spike en los primeros días; alternativa documentada en ADR-0004 |
| La CSP estricta choca con estilos en línea del framework | Verificar en el primer build; usar hashes |
| Arranque en frío de Cloud Run más reactivación de Neon | Medir en el spike; el shell en caché carga al instante y solo la consulta espera |
| Dos semanas son justas para todo I0 (R-PRJ-1) | Orden de tareas por riesgo; push se recorta primero (C-3) |

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 0.1 | 2026-12-11 | Borrador con las respuestas de PLAN de Aaron. |
| 1.0 | 2026-12-11 | Aprobado por Aaron. |
