# Tareas: I0 Fundaciones

| Campo | Valor |
|---|---|
| Estado | **Aprobado v1.0** (2026-12-11) |
| Incremento | I0 Fundaciones |
| Etapa SDD | TASKS |
| Fecha | 2026-12-11 |
| Depende de | `spec.md` v1.1, `acceptance.md` v1.2, `plan.md` v1.0, ADR-0001 a ADR-0006 |

> Cada tarea es pequeña, verificable y trazable (P10): cita los requerimientos (`FND-*`) y criterios (`AC-*`) que cubre. Su ID (`T-I0-NN`) se usa en ramas, commits, PR y nombres o docstrings de las pruebas. Ninguna tarea agrega alcance: si aparece un requerimiento nuevo, primero se actualiza la spec (P5).

## 1. Forma de trabajo en IMPLEMENT (Decisión aprobada)

| Quién | Hace |
|---|---|
| **Claude** | Escribe el código, las pruebas, los workflows y los runbooks en PR pequeños; documenta la evidencia de lo que ejecuta |
| **Aaron** | Revisa y fusiona cada PR; ejecuta los pasos que requieren sus cuentas o su iPhone (GCP, Neon, configuración de GitHub, Face ID, llaves fuera de línea) siguiendo un runbook; reporta el resultado |

Claude no tiene acceso a GCP, Neon ni al iPhone: esas tareas están marcadas **[Aaron]** y llevan un runbook con comandos exactos y el resultado esperado.

**Orden por riesgo:** primero lo que puede invalidar el plan (passkeys y persistencia en la PWA instalada, S-I0-1, R-PRJ-6), después la autenticación completa y al final el respaldo, la push y la validación.

## 2. Tareas

Estimación en horas de **Aaron** (revisión, pasos manuales y pruebas en el iPhone). El tiempo de Claude no consume el presupuesto de 10 h por semana.

### Fase A: base del repositorio y esqueleto (semana 1)

| ID | Tarea | Quién | Req. | AC | Depende de | h Aaron | Hecho cuando |
|---|---|---|---|---|---|---|---|
| T-I0-01 | Activar en GitHub: escaneo de secretos, bloqueo de push, alertas y actualizaciones de Dependabot, CodeQL (configuración por defecto), `GITHUB_TOKEN` de solo lectura y aprobación para workflows de forks | Aaron (runbook de Claude) | FND-SEC-02, 03 | AC-SEC-02a, 02b, 03 | — | 0.5 | `gh api` muestra los controles activos; push de prueba con secreto ficticio bloqueado |
| T-I0-02 | Esqueleto del backend: proyecto `uv`, FastAPI, `/healthz`, middleware de cabeceras de seguridad, manejador global de errores, límite de tamaño del cuerpo, logs JSON con lista blanca, `ruff`, `mypy`, `pytest` | Claude | FND-OPS-03, FND-SEC-01, 06, 09, FND-PRV-02 | AC-OPS-03, AC-SEC-01b, 09 | — | 0.5 | Pruebas en verde localmente |
| T-I0-03 | Esqueleto del frontend: Svelte 5, Vite, TypeScript estricto, `vite-plugin-pwa` (manifest `standalone`, íconos, registro por archivo externo), `eslint`, `svelte-check`, `vitest`; verificar que el build cumple la CSP sin `unsafe-inline` en scripts | Claude | FND-APP-01, FND-SEC-01 | AC-APP-01 (parcial) | — | 0.5 | Build sin violaciones de CSP en la consola |
| T-I0-04 | `Dockerfile` multietapa y `docker compose` con Postgres local; la versión (SHA corto) se inyecta en el build | Claude | FND-OPS-01, FND-APP-07 | AC-OPS-01 | 02, 03 | 0.5 | `docker compose up` sirve la PWA y `/healthz` |
| T-I0-05 | `ci.yml`: `gitleaks`, lint, tipos, pruebas, `pip-audit`, `npm audit`, build de la imagen; permisos mínimos y acciones fijadas por SHA | Claude | FND-SEC-02, 03, 05 | AC-SEC-05 | 02, 03, 04 | 0.5 | CI en verde en el PR |
| T-I0-06 | Ruleset en `main`: PR obligatorio, CI en verde, sin push forzado ni borrado | Aaron (runbook) | FND-SEC-04 | AC-SEC-04 | 05 | 0.25 | Push directo a `main` rechazado |
| T-I0-07 | Preparar GCP: proyecto, facturación, **alerta de presupuesto en 5 USD**, APIs, Artifact Registry con limpieza, Secret Manager, bucket de respaldos (retención 30 días), 4 cuentas de servicio, Workload Identity Federation restringida a `main`. Claude entrega `infra/setup-gcp.md` con los comandos | Aaron (runbook) | FND-OPS-05, FND-SEC-08 | AC-OPS-05, AC-SEC-08 | — | 2 | Comandos de verificación del runbook con el resultado esperado |
| T-I0-08 | Preparar Neon: proyecto en `us-east-1`, roles `app_migrate`, `app_rw` y `app_backup`; cadenas de conexión en Secret Manager | Aaron (runbook) | FND-SEC-08 | AC-SEC-08 | 07 | 0.5 | Cada rol se conecta y solo tiene sus permisos |
| T-I0-09 | `deploy.yml` y job `migrate`: despliegue desde `main` con máximo 1 instancia; primer despliegue del esqueleto | Claude, Aaron verifica | FND-OPS-02 | AC-OPS-02, AC-APP-07 | 05, 07, 08 | 0.5 | La URL `run.app` sirve la PWA y `/healthz`; la versión coincide con el commit |
| T-I0-10 | **Spike temprano en el iPhone:** página de prueba (solo en esta fase, se retira en T-I0-21) que crea y usa una passkey del lado del cliente en la PWA instalada; guardar un dato de prueba en IndexedDB y pedir almacenamiento persistente; abrir sin conexión | Claude (página), Aaron (pruebas) | FND-APP-01, 04, 05; S-I0-1 | AC-APP-01, 04 (shell), 05 (inicio del conteo de 7 días) | 09 | 1 | Resultados anotados en `spike-pwa-ios.md`. **Si las passkeys fallan, se detiene la fase B y se reabre DP-5** |

### Fase B: autenticación (semana 2)

| ID | Tarea | Quién | Req. | AC | Depende de | h Aaron | Hecho cuando |
|---|---|---|---|---|---|---|---|
| T-I0-11 | Esquema y migraciones (tablas de `plan.md` §4.1) con la restricción de un solo usuario; capa de repositorio que filtra por `user_id` | Claude | FND-AUTH-08, RN-I0-01 | AC-AUTH-08 | 04 | 0.5 | Prueba con dos usuarios de prueba en verde |
| T-I0-12 | Sesiones: cookie `__Host-session`, hash del token, vencimiento de 30 días, revocación, `/api/v1/me`, cierre de sesión, verificación de `Origin`; denegación por defecto con prueba que recorre todas las rutas | Claude | FND-AUTH-03, 04, 07 | AC-AUTH-03a, 03b, 04, 07 | 11 | 0.5 | Pruebas en verde |
| T-I0-13 | Ceremonias de WebAuthn para acceso: opciones, verificación, retos de un solo uso con vencimiento de 5 minutos | Claude | FND-AUTH-02 | AC-AUTH-02 (automatizable con autenticador virtual) | 12 | 0.5 | Pruebas en verde |
| T-I0-14 | Arranque de la cuenta y generación de 10 códigos de recuperación (Argon2id), atómico, con 404 posterior | Claude | FND-AUTH-01 | AC-AUTH-01a, 01b | 13 | 0.5 | Pruebas en verde |
| T-I0-15 | Recuperación, passkey adicional y regeneración de códigos, con exigencia de acceso reciente | Claude | FND-AUTH-05 | AC-AUTH-05b, 05c | 14 | 0.5 | Pruebas en verde |
| T-I0-16 | Límite de intentos (hash de IP con sal y contador global), auditoría de todos los eventos y purga a 30 días (Cloud Run Job programado) | Claude | FND-AUTH-06, FND-SEC-07, FND-PRV-02 | AC-AUTH-06, AC-SEC-07 | 12 | 0.5 | Pruebas en verde |
| T-I0-17 | Prueba de deriva del contrato: el OpenAPI generado coincide con `contracts/auth-api.yaml` | Claude | P11 | — | 12 a 16 | 0.25 | Prueba en verde en la CI |
| T-I0-18 | Pantallas: arranque (muestra los códigos una vez), acceso, recuperación, agregar passkey, inicio con inventario vacío, versión y cierre de sesión; caché en IndexedDB, indicador "sin conexión", rechazo de escrituras sin red y borrado al cerrar sesión | Claude | FND-APP-02, 03, 04, 07, 08 | AC-APP-02, 03, 08 | 13 a 15 | 1 | Revisión visual de Aaron en el iPhone |
| T-I0-19 | Pruebas de punta a punta con Playwright y autenticador virtual: arranque, acceso, cierre, recuperación y pantalla sin sesión | Claude | FND-AUTH-*, FND-APP-02, 03 | AC-APP-02, 03 | 18 | 0.25 | En verde en la CI |

### Fase C: operación, push y cierre (semana 3)

| ID | Tarea | Quién | Req. | AC | Depende de | h Aaron | Hecho cuando |
|---|---|---|---|---|---|---|---|
| T-I0-20 | Respaldo: Aaron genera el par de llaves `age` fuera de línea (dos copias de la privada); Claude crea `backup.yml` | Aaron y Claude | FND-OPS-06 | AC-OPS-06 | 07, 08 | 0.75 | Un respaldo automático exitoso visible en el bucket; descifrado de prueba en la Mac |
| T-I0-21 | Arranque en producción: crear la cuenta desde el iPhone, guardar los códigos, agregar la passkey de la Mac, destruir el token; retirar la página del spike temprano | Aaron (runbook) | FND-AUTH-01, 02 | AC-AUTH-02 | 09, 18 | 0.5 | Acceso con Face ID en producción; token destruido |
| T-I0-22 | **Spike de push** (se recorta primero si hay atraso, C-3): llaves VAPID, suscripción y notificación de prueba | Claude, Aaron prueba | FND-APP-06 | AC-APP-06 | 21 | 0.5 | Resultado anotado, funcione o no |
| T-I0-23 | Prueba de recuperación de punta a punta en producción, simulando la pérdida del iPhone | Aaron (runbook) | FND-AUTH-05 | AC-AUTH-05a | 21 | 0.5 | Acceso recuperado; sesiones anteriores revocadas; evento en auditoría |
| T-I0-24 | Informe del spike completo: instalación, passkeys, sin conexión, persistencia a 7 días y push | Aaron, Claude redacta | FND-DOC-06 | AC-APP-01, 04, 05, 06, AC-DOC-06 | 10, 22 | 0.5 | `spike-pwa-ios.md` con resultado de cada capacidad |
| T-I0-25 | Verificación de seguridad en producción: HTTP a HTTPS, cabeceras, dominios contactados por la PWA, retención de logs, muestra de logs sin datos personales, alerta de presupuesto | Aaron y Claude | FND-SEC-01, FND-PRV-01, 02 | AC-SEC-01a, AC-PRV-01, 02 | 21 | 0.5 | Evidencia anotada |
| T-I0-26 | Costo real a la fecha de cierre y confirmación de la estimación (el mes completo se registra en el REVIEW de I1) | Aaron | FND-OPS-04 | AC-OPS-04 | 09 | 0.25 | Cifra registrada en `project-status.md` |
| T-I0-27 | VALIDATE y REVIEW: tabla de AC con evidencia, actualización de `risks-and-decisions.md`, `threat-model.md` (estados), `project-status.md` y recalibración del roadmap | Claude, Aaron aprueba | FND-DOC-08 | AC-DOC-08 | Todas | 1 | REVIEW aprobado por Aaron |

## 3. Resumen

| Fase | Tareas | h de Aaron |
|---|---|---|
| A: base y esqueleto | T-I0-01 a 10 | ~6.75 |
| B: autenticación | T-I0-11 a 19 | ~4.5 |
| C: operación y cierre | T-I0-20 a 27 | ~4.5 |
| **Total** | 27 | **~15.75 h**, unas 2 semanas a 10 h por semana, más la espera de 7 días de AC-APP-05 |

AC-APP-05 exige 7 días sin abrir la app: el conteo empieza en T-I0-10 para que no retrase el cierre.

## 4. Agrupación en PR

| PR | Tareas |
|---|---|
| 1 | T-I0-02, 03, 04, 05 (esqueleto y CI) |
| 2 | Runbooks de T-I0-01, 06, 07, 08 (`infra/`) |
| 3 | T-I0-09, 10 (despliegue y spike temprano) |
| 4 | T-I0-11, 12 |
| 5 | T-I0-13, 14, 15 |
| 6 | T-I0-16, 17 |
| 7 | T-I0-18, 19 |
| 8 | T-I0-20, 21 (retiro de la página del spike), 22 |
| 9 | T-I0-24 a 27 (documentos de cierre) |

## 5. Matriz de trazabilidad (AC → tarea)

| AC | Tarea |
|---|---|
| AC-AUTH-01a, 01b | T-I0-14 |
| AC-AUTH-02 | T-I0-13, 21 |
| AC-AUTH-03a, 03b, 04, 07 | T-I0-12 |
| AC-AUTH-05a | T-I0-23 |
| AC-AUTH-05b, 05c | T-I0-15 |
| AC-AUTH-06 | T-I0-16 |
| AC-AUTH-08 | T-I0-11 |
| AC-APP-01 | T-I0-03, 10, 24 |
| AC-APP-02, 03 | T-I0-18, 19 |
| AC-APP-04, 05 | T-I0-10, 18, 24 |
| AC-APP-06 | T-I0-22, 24 |
| AC-APP-07 | T-I0-04, 09 |
| AC-APP-08 | T-I0-18 |
| AC-SEC-01a | T-I0-25 |
| AC-SEC-01b, 09 | T-I0-02 |
| AC-SEC-02a, 02b, 03 | T-I0-01 |
| AC-SEC-04 | T-I0-06 |
| AC-SEC-05 | T-I0-05 |
| AC-SEC-06 | T-I0-02, 13 a 15 |
| AC-SEC-07 | T-I0-16 |
| AC-SEC-08 | T-I0-07, 08 |
| AC-PRV-01, 02 | T-I0-25 |
| AC-OPS-01 | T-I0-04 |
| AC-OPS-02 | T-I0-09 |
| AC-OPS-03 | T-I0-02 |
| AC-OPS-04 | T-I0-26 |
| AC-OPS-05 | T-I0-07 |
| AC-OPS-06 | T-I0-20 |
| AC-OPS-07 | Cumplido con ADR-0006 y `security.md` §6.3; se verifica en T-I0-27 |
| AC-DOC-01 a 05, 07 | Cumplidos en PLAN (PR #6); se verifican en T-I0-27 |
| AC-DOC-06 | T-I0-24 |
| AC-DOC-08 | T-I0-27 |

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 0.1 | 2026-12-11 | Borrador inicial. |
| 1.0 | 2026-12-11 | Aprobado por Aaron: reparto de trabajo, spike temprano como punto de corte y costo a la fecha (acceptance v1.2). |
