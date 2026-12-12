# Estado del proyecto

| Campo | Valor |
|---|---|
| Última actualización | 2026-12-11 |
| Fase actual | **I0 Fundaciones:** IMPLEMENT en curso desde 2026-12-11 (fase A) |
| Siguiente paso | Aaron ejecuta los runbooks de `infra/` (T-I0-01, 06 a 10); el resultado del spike de passkeys decide si arranca la fase B |

> Este documento se actualiza en cada PR que cambie el estado del proyecto (P14). Refleja el estado real, no el deseado.

## 1. Documentos

| Documento | Versión | Estado |
|---|---|---|
| `docs/vision.md` | 1.2 | Aprobado |
| `docs/constitution.md` | 1.0 | Aprobado |
| `docs/mvp.md` | 1.1 | Aprobado |
| `docs/ontology/competency-questions.md` | 1.1 | Aprobado |
| `docs/risks-and-decisions.md` | 1.2 | Aprobado |
| `docs/roadmap.md` | 1.1 | Aprobado |
| `docs/specs/foundations/spec.md` | 1.1 | Aprobado |
| `docs/specs/foundations/acceptance.md` | 1.2 | Aprobado |
| `docs/specs/foundations/plan.md` | 1.0 | Aprobado |
| `docs/specs/foundations/tasks.md` | 1.0 | Aprobado (27 tareas) |
| `docs/specs/foundations/spike-pwa-ios.md` | 0.1 | En curso (T-I0-10) |
| `docs/specs/foundations/contracts/auth-api.yaml` | 1.0 | Aprobado |
| `docs/adr/` (ADR-0001 a 0006) | — | Aprobados |
| `docs/architecture.md` | 1.1 | Aprobado (v1.1: ambiente local) |
| `docs/security.md` | 1.0 | Aprobado |
| `docs/threat-model.md` | 1.0 | Aprobado |
| `docs/glossary.md` | 1.0 | Aprobado (inicial) |
| `docs/project-status.md` | — | Este documento |

### Documentos pendientes de crear

| Documento | Se crea en |
|---|---|
| `data-sources.md` | SPECIFY de I1 |
| `evaluation.md` | SPECIFY de I2 |
| `docs/specs/<funcionalidad>/` (spec, plan, tasks, acceptance, contracts) | SPECIFY de cada incremento |

## 2. Resumen de decisiones pendientes

9 abiertas y 6 resueltas (ADR-0001 a 0006). Detalle y estado en `risks-and-decisions.md` §4.

| Se resuelven en | DP |
|---|---|
| I0 Fundaciones | Resueltas: DP-1, DP-3, DP-5, DP-6, DP-14, DP-15 |
| I1 Inventario | DP-9, DP-11, DP-12 |
| I2 Recomendación | DP-7, DP-8, DP-10, DP-13 |
| Después del MVP | DP-2, DP-4 |

## 3. Riesgos principales

Los de impacto alto y probabilidad media o alta. Detalle en `risks-and-decisions.md` §2.

| ID | Riesgo | Mitigación inmediata |
|---|---|---|
| R-PRJ-1 | Abandono o pérdida de ritmo | Incrementos cortos y usables |
| R-PRJ-3 | Backend expuesto con datos sensibles | Modelo de amenazas en I0 |
| R-PRJ-4 | Pérdida de datos | Respaldo y restauración probados (DP-14) |
| R-MVP-6 | La ontología consume el tiempo del MVP | Limitarla a las CQ del incremento |
| R-CQ-2 | Inferencias erróneas con apariencia de hecho | Reglas aprobadas por Aaron, con confianza baja y visibles |

## 4. REVIEW de la Fase 0

### Resultados
- Visión, constitución, MVP y preguntas de competencia aprobados y fusionados en `main` (PR #1, #2 y #3); riesgos, roadmap y estado aprobados el 2026-12-11.
- Decisión clave: **PWA primero**, app nativa con widget después (DP-1).
- MVP acotado a inventario, recomendación con clima y registro de uso, sin LLM, en 3 incrementos más I0.
- Riesgos, supuestos y DP consolidados en un registro único; CE-7 de seguridad agregado.

### Deuda y pendientes
- DP-1 está decidida pero falta su ADR (I0).
- Las calificaciones de los riesgos heredados son propuestas iniciales; se recalibran en el REVIEW de I0.
- Ninguna tecnología está decidida todavía: es intencional, se decide en PLAN con ADR.

### Lecciones
- El flujo borrador → "aprobado" → PR → fusión funcionó bien para documentos; se mantiene.

## Historial de cambios

| Fecha | Cambio |
|---|---|
| 2026-12-11 | Creación al cierre de la Fase 0. |
| 2026-12-11 | SPECIFY y CLARIFY de I0 Fundaciones aprobados; DP-7 pasa a I2; nuevas DP-15, R-PRJ-10 y S-I0-1. |
| 2026-12-11 | PLAN de I0 aprobado: plan, contrato de autenticación, 6 ADR, arquitectura, seguridad, modelo de amenazas y glosario; spec v1.1 (dominio); repositorio público. |
| 2026-12-11 | TASKS de I0 aprobado: 27 tareas en 3 fases; acceptance v1.2 (AC-OPS-04). |
| 2026-12-11 | IMPLEMENT de I0 iniciado: PR 1 con esqueleto de backend y frontend, imagen de contenedor, `docker compose` y CI (T-I0-02 a 05). |
| 2026-12-11 | PR 1 fusionado (#8). PR 2: runbooks de GitHub, GCP y Neon en `infra/` y `dependabot.yml` (T-I0-01, 06, 07, 08). |
| 2026-12-11 | PR 2 fusionado (#9). PR 3: `deploy.yml`, job `migrate`, pantalla temporal del spike y `spike-pwa-ios.md` (T-I0-09, 10). |
