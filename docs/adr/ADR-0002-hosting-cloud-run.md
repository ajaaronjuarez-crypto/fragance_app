# ADR-0002: Backend y PWA en Google Cloud Run

| Campo | Valor |
|---|---|
| Estado | **Aprobado** (Aaron, 2026-12-11) |
| Fecha | 2026-12-11 |
| Resuelve | DP-3 |

## Contexto
El backend vive en la nube (no en la Mac), con presupuesto ≤ 10 USD al mes (P12) y meta de recomendación en < 30 s (MVP-NFR-01). Debe ejecutar Python por el ecosistema de ontologías (RDFLib, pySHACL). El uso es de un solo usuario, con pocas peticiones al día.

## Decisión
**Google Cloud Run**, región `us-east1`, con un solo contenedor que sirve la API FastAPI y los archivos de la PWA en el **mismo origen**. Configuración: mínimo 0 instancias (escala a cero), **máximo 1 instancia**, alerta de presupuesto en 5 USD.

Aaron aprobó registrar una tarjeta en GCP (C-11) el 2026-12-11.

## Alternativas consideradas
| Alternativa | Por qué no |
|---|---|
| Render (capa gratuita) | El servicio se suspende sin tráfico y su arranque en frío puede superar los 30 s; su Postgres gratuito expira a los 30 días |
| Fly.io | Sin capa gratuita para cuentas nuevas; también requiere tarjeta |
| Cloudflare Workers | Gratis y sin arranque en frío, pero Python en Workers no garantiza RDFLib ni pySHACL; obligaría a reescribir la lógica de ontología en TypeScript |
| VM e2-micro gratuita de GCP | Aaron tendría que parchear, endurecer y monitorear un servidor completo: más trabajo y más superficie de ataque |
| Frontend separado (Pages o Firebase Hosting) | Dos orígenes: CORS, cookies entre sitios y CSP más compleja, sin beneficio a esta escala |

## Consecuencias
- **Positivas:** capa gratuita amplia (2 M peticiones y 180 000 vCPU-s al mes); HTTPS gestionado; contenedor estándar que se puede mover a otro proveedor (R-PRJ-5); integración con Secret Manager e IAM.
- **Negativas:** arranque en frío de unos segundos tras inactividad, que se mide en el spike. **Una alerta de presupuesto de GCP no detiene el gasto:** el gasto se acota con el máximo de 1 instancia y la ausencia de servicios de pago por capacidad. Si alguna vez se requiere un tope duro, se automatiza deshabilitar la facturación con una función disparada por el presupuesto (requiere su propio ADR).
- **Riesgo:** GCP puede cambiar su capa gratuita (R-PRJ-5); la salida es cualquier plataforma que ejecute contenedores.

## Referencias
[Precios de Cloud Run](https://cloud.google.com/run/pricing); [Render: capa gratuita](https://render.com/docs/free); `plan.md` §2, §5 y §7.
