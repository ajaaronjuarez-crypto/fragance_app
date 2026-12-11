# Arquitectura

| Campo | Valor |
|---|---|
| Estado | **Aprobado v1.1** (2026-12-11) |
| Alcance | I0 Fundaciones; se amplía en cada incremento |
| Fecha | 2026-12-11 |
| Depende de | `specs/foundations/plan.md`, ADR-0001 a ADR-0006 |

> Describe la arquitectura **vigente**. Las razones de cada decisión están en los ADR; este documento no las repite. Cuando un incremento agrega un componente, este archivo se actualiza en el mismo PR (P14).

## 1. Vista de contexto

```mermaid
flowchart LR
    Aaron([Aaron<br/>iPhone 16 Pro Max y Mac])
    subgraph Sistema[Personal Fragrance Advisor]
        PWA[PWA instalada]
        API[Backend en Cloud Run]
    end
    Neon[(Neon Postgres)]
    GH[GitHub<br/>repositorio y Actions]
    GCP[GCP<br/>Secret Manager, Storage, Logging]
    Push[Servicio Web Push de Apple]

    Aaron --> PWA
    PWA -- HTTPS mismo origen --> API
    API -- TLS --> Neon
    API --> GCP
    API -. spike .-> Push
    Push -. spike .-> PWA
    GH -- despliegue y respaldo por OIDC --> GCP
```

Servicios externos que se agregan después: clima (I2, DP-7) y LLM (después del MVP, DP-2).

## 2. Componentes

| Componente | Responsabilidad | Tecnología | Contrato |
|---|---|---|---|
| PWA | Interfaz, sesión del lado del cliente, caché sin conexión | Svelte 5, TypeScript, Vite, Workbox | Consume `contracts/auth-api.yaml` |
| Service worker | Precarga del shell, respuesta sin conexión | Workbox (generado por `vite-plugin-pwa`) | — |
| API | Autenticación, sesión, autorización, auditoría, límite de intentos | FastAPI, Python 3.13 | `specs/foundations/contracts/auth-api.yaml` |
| Capa de datos | Acceso a Postgres filtrado por `user_id` | SQLAlchemy 2, Alembic | Esquema en `plan.md` §4.1 |
| Ontología (desde I1) | Vocabulario, validación SHACL, CQ con SPARQL | RDFLib, pySHACL, Turtle en `ontology/` | ADR-0003 |
| Job `migrate` | Migraciones de esquema antes de cada despliegue | Cloud Run Job, misma imagen | — |
| Workflows | CI, despliegue, respaldo y limpieza | GitHub Actions | `plan.md` §6 |

## 3. Despliegue

```mermaid
flowchart TB
    subgraph GitHub
        PR[Pull request] --> CI[ci.yml]
        Main[push a main] --> Deploy[deploy.yml]
        Cron[programado diario] --> Backup[backup.yml]
    end
    subgraph GCP[GCP proyecto único, us-east1]
        AR[Artifact Registry]
        Job[Cloud Run Job migrate]
        Svc[Cloud Run servicio<br/>min 0, max 1 instancia]
        SM[Secret Manager]
        GCS[(Bucket de respaldos<br/>retención 30 días)]
        Log[Cloud Logging<br/>30 días]
    end
    Neon[(Neon Postgres us-east-1)]

    Deploy -- WIF --> AR --> Job --> Svc
    Svc --> SM
    Svc --> Neon
    Job --> Neon
    Backup -- WIF --> SM
    Backup -- pg_dump solo lectura --> Neon
    Backup -- cifrado con age --> GCS
    Svc --> Log
```

### Ambientes
| Ambiente | Dónde | Base de datos | Uso |
|---|---|---|---|
| Local | Mac de Aaron con `docker compose` | Postgres en contenedor, datos ficticios | Desarrollo y pruebas |
| CI | GitHub Actions | Postgres de servicio, efímero | Pruebas automatizadas |
| Producción | Cloud Run | Neon | Uso real |

No hay staging (C-10). Producción solo recibe lo fusionado en `main`.

### Cómo levantar el ambiente local (AC-OPS-01, T-I0-04)
Requisitos: Docker Desktop en la Mac. Desde la raíz del repositorio:

```bash
docker compose up --build        # PWA y API en http://localhost:8080, Postgres en 127.0.0.1:5432
curl http://localhost:8080/healthz   # {"status":"ok"}
docker compose down              # detener (agrega -v para borrar los datos ficticios)
```

Los puertos solo escuchan en `127.0.0.1`. La contraseña de Postgres local es un valor de descarte (`local-dev-only`); se puede cambiar con la variable `LOCAL_DB_PASSWORD` en un archivo `.env` que Git ignora. Para trabajar sin contenedores, ver `backend/README.md` y `frontend/README.md`.

## 4. Flujos principales

### 4.1 Arranque de la cuenta (una sola vez)
```mermaid
sequenceDiagram
    participant A as Aaron (PWA)
    participant S as API
    participant D as Postgres
    A->>S: POST bootstrap/options (token de arranque)
    S->>D: ¿arranque consumido? no
    S-->>A: opciones de registro + challenge_id
    A->>A: Face ID crea la passkey
    A->>S: POST bootstrap/verify
    S->>D: transacción: usuario, passkey, 10 códigos (hash), arranque consumido, auditoría
    S-->>A: cookie de sesión + 10 códigos (una sola vez)
    Note over A: Aaron guarda los códigos fuera del teléfono<br/>y destruye el token en Secret Manager
```

### 4.2 Acceso diario
```mermaid
sequenceDiagram
    participant A as PWA
    participant S as API
    A->>S: GET /api/v1/me
    alt sesión válida
        S-->>A: 200 usuario
    else sin sesión
        S-->>A: 401
        A->>S: POST login/options
        S-->>A: reto (5 min, un solo uso)
        A->>A: Face ID firma con la passkey
        A->>S: POST login/verify
        S-->>A: 204 + cookie __Host-session (30 días)
    end
```

### 4.3 Sin conexión
El service worker sirve el shell desde caché. La PWA lee de IndexedDB el último estado conocido y lo muestra con el indicador "sin conexión" si la sesión no venció localmente y no se cerró. Ninguna escritura se acepta sin red.

### 4.4 Recuperación
Código de recuperación → registro de una passkey nueva → el código queda usado y se revocan todas las sesiones → nueva sesión. Procedimiento operativo en `security.md` §6.2.

## 5. Límites de confianza

| ID | Límite | Lado de confianza | Lado no confiable |
|---|---|---|---|
| TB-1 | Internet → Cloud Run | API | Cualquier cliente en internet, incluida la propia PWA |
| TB-2 | Dispositivo → PWA | Código de la PWA | Otras apps y quien tenga el teléfono desbloqueado |
| TB-3 | Cloud Run → Neon | API con rol `app_rw` | Red pública entre proveedores (cifrada con TLS) |
| TB-4 | GitHub Actions → GCP | Workflows de `main` | PR de terceros y forks del repositorio público |
| TB-5 | Backend → servicios externos | API | Servicio de push (spike); clima y LLM en el futuro |

El análisis de amenazas por límite está en `threat-model.md`.

## 6. Datos

| Dato | Dónde | Cifrado en reposo | Retención |
|---|---|---|---|
| Datos de la app (I0: usuario, passkeys, sesiones, códigos, auditoría) | Neon | Sí (proveedor) | Auditoría e intentos: 30 días; el resto mientras exista la cuenta |
| Último estado conocido | IndexedDB del iPhone | Protección de datos de iOS | Hasta cerrar sesión |
| Respaldos | Cloud Storage | Sí, con `age` (llave de Aaron) además del proveedor | 30 días |
| Logs | Cloud Logging | Sí (proveedor) | 30 días |
| Ontología y vocabulario | Repositorio | No aplica (público, sin datos personales) | Historial de Git |

## 7. Decisiones vigentes

| ADR | Decisión |
|---|---|
| ADR-0001 | PWA primero |
| ADR-0002 | Cloud Run, un contenedor, mismo origen |
| ADR-0003 | Postgres como fuente de verdad; ontología en Turtle con proyección RDF |
| ADR-0004 | Passkeys y sesión en servidor |
| ADR-0005 | Respaldo diario cifrado en Cloud Storage |
| ADR-0006 | URL gratuita de Cloud Run hasta tener nombre de producto |

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 0.1 | 2026-12-11 | Borrador inicial (PLAN de I0). |
| 1.0 | 2026-12-11 | Aprobado por Aaron. |
| 1.1 | 2026-12-11 | Cómo levantar el ambiente local (AC-OPS-01), agregado en IMPLEMENT (T-I0-04). |
