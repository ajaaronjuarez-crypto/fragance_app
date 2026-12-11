# Estado del proyecto

| Campo | Valor |
|---|---|
| Última actualización | 2026-12-11 |
| Fase actual | **I0 Fundaciones:** SPECIFY y CLARIFY aprobados (2026-12-11) |
| Siguiente paso | PLAN de **I0 Fundaciones**, solo cuando Aaron lo indique |

> Este documento se actualiza en cada PR que cambie el estado del proyecto (P14). Refleja el estado real, no el deseado.

## 1. Documentos

| Documento | Versión | Estado |
|---|---|---|
| `docs/vision.md` | 1.2 | Aprobado |
| `docs/constitution.md` | 1.0 | Aprobado |
| `docs/mvp.md` | 1.1 | Aprobado |
| `docs/ontology/competency-questions.md` | 1.1 | Aprobado |
| `docs/risks-and-decisions.md` | 1.1 | Aprobado |
| `docs/roadmap.md` | 1.1 | Aprobado |
| `docs/specs/foundations/spec.md` | 1.0 | Aprobado |
| `docs/specs/foundations/acceptance.md` | 1.0 | Aprobado |
| `docs/project-status.md` | — | Este documento |

### Documentos pendientes de crear

| Documento | Se crea en |
|---|---|
| `architecture.md`, `security.md`, `threat-model.md`, `docs/adr/` | I0 Fundaciones |
| `glossary.md` | I0 (inicial), se amplía en cada incremento |
| `data-sources.md` | SPECIFY de I1 |
| `evaluation.md` | SPECIFY de I2 |
| `docs/specs/<funcionalidad>/` (spec, plan, tasks, acceptance, contracts) | SPECIFY de cada incremento |
| `docs/specs/foundations/plan.md`, `tasks.md`, `contracts/`, `spike-pwa-ios.md` | PLAN e IMPLEMENT de I0 |

## 2. Resumen de decisiones pendientes

14 abiertas y 1 resuelta con ADR pendiente. Detalle y estado en `risks-and-decisions.md` §4.

| Se resuelven en | DP |
|---|---|
| I0 Fundaciones | DP-1 (ADR), DP-3, DP-5, DP-6, DP-14, DP-15 |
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
