# Architecture Decision Records

Cada decisión arquitectónica importante se documenta aquí (constitución §3.4). Un ADR aprobado no se edita: si la decisión cambia, se crea uno nuevo que lo reemplaza y el anterior pasa a "Reemplazado por ADR-XXXX".

## Formato
`ADR-NNNN-titulo-corto.md` con: Estado, Fecha, Decisión pendiente que resuelve, Contexto, Decisión, Alternativas consideradas, Consecuencias y Referencias.

Estados: Propuesto, Aprobado, Reemplazado, Obsoleto.

## Índice

| ADR | Título | Resuelve | Estado |
|---|---|---|---|
| [ADR-0001](ADR-0001-pwa-first.md) | PWA primero, app nativa después | DP-1 | Aprobado |
| [ADR-0002](ADR-0002-hosting-cloud-run.md) | Backend y PWA en Google Cloud Run | DP-3 | Aprobado |
| [ADR-0003](ADR-0003-data-storage-hybrid.md) | Postgres como fuente de verdad y ontología en RDF versionado | DP-6 | Aprobado |
| [ADR-0004](ADR-0004-authentication-passkeys.md) | Autenticación con passkeys y sesión en servidor | DP-5 | Aprobado |
| [ADR-0005](ADR-0005-backup.md) | Respaldo diario cifrado en Cloud Storage | DP-14 | Aprobado |
| [ADR-0006](ADR-0006-domain.md) | URL gratuita de Cloud Run hasta tener nombre de producto | DP-15 | Aprobado |
