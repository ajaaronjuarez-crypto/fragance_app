# Roadmap preliminar

| Campo | Valor |
|---|---|
| Estado | **Aprobado v1.1** (2026-12-11) |
| Fase | 0 (cierre) |
| Fecha | 2026-12-11 |
| Depende de | `vision.md` v1.2, `mvp.md` v1.1, `risks-and-decisions.md` |

> **Sin fechas comprometidas** (Decisión aprobada). Las duraciones son estimaciones en semanas de unas 10 horas, contadas desde el inicio de I0 (semana S0). Se recalculan en el REVIEW de cada etapa con la velocidad real.

## 1. Vista general

| Etapa | Contenido | Estimación | Semanas acumuladas | Entregable usable en el iPhone |
|---|---|---|---|---|
| Fase 0 | Visión, constitución, MVP, CQ, riesgos, roadmap | Hecha | — | (documentos) |
| **I0 Fundaciones** | PLAN transversal y spike técnico | 2 semanas | S0 a S2 | PWA instalada, con inicio de sesión y un inventario vacío |
| **I1 Inventario** | MVP-INV-* | 2 a 3 semanas | hasta S5 | Mis 11 a 12 perfumes con ficha y procedencia |
| **I2 Recomendación** | MVP-REC-* | 3 a 4 semanas | hasta S9 | Recomendación diaria explicada con clima |
| **I3 Registro** | MVP-LOG-* | 2 a 3 semanas | hasta S12 | Registro de uso, satisfacción y rotación |
| **Evaluación del MVP** | 4 semanas de uso real | 4 semanas (en paralelo con trabajo ligero) | hasta S16 | Informe de H-1, H-2, H-3 y CE-1 |
| Análisis de colección | Similitud, redundancia, diversidad | Sin estimar | — | — |
| Asesor de compras | Valor marginal (CE-2) | Sin estimar | — | — |
| App nativa con widget | SwiftUI, widget, DP-4 | Sin estimar | — | — |
| Asistente conversacional | LLM con tool calling (DP-2) | Sin estimar | — | — |

La evaluación de H-3 (explicaciones) empieza a contar al terminar I2, así que puede solaparse con I3.

## 2. Etapas del MVP

Cada etapa recorre el ciclo SDD completo (SPECIFY → CLARIFY → PLAN → TASKS → IMPLEMENT → VALIDATE → REVIEW) y no avanza sin aprobación de Aaron.

### I0 Fundaciones
- **Objetivo:** decidir la arquitectura base y probar en el iPhone lo que más riesgo tiene, antes de construir funcionalidades.
- **Documentos:** `architecture.md`, `security.md`, `threat-model.md`, `glossary.md` (inicial), ADR de DP-1, DP-3, DP-5, DP-6, DP-14 y DP-15. Spec: `docs/specs/foundations/` (DP-7 se difiere a I2).
- **Spike:** PWA instalada en la pantalla de inicio: almacenamiento local, funcionamiento sin conexión, notificación push y autenticación (R-PRJ-6).
- **Criterio de salida:** PWA instalada en el iPhone con inicio de sesión funcional sobre el backend en la nube; ADR aprobados; escaneo de secretos activo en el repositorio; modelo de amenazas inicial aprobado; costo mensual estimado ≤ 10 USD.

### I1 Inventario
- **Documentos:** `docs/specs/inventory/` (spec, plan, tasks, acceptance), `data-sources.md`; resuelve DP-9, DP-11 y DP-12.
- **Criterio de salida:** los criterios de I1 de `mvp.md` §6, las CQ de I1 en verde y el respaldo probado con una restauración (DP-14).

### I2 Recomendación
- **Documentos:** `docs/specs/daily-recommendation/`, `evaluation.md`; resuelve DP-7, DP-8, DP-10 y DP-13.
- **Criterio de salida:** los criterios de I2 de `mvp.md` §6 y las CQ de I2 en verde.

### I3 Registro
- **Documentos:** `docs/specs/usage-log/`.
- **Criterio de salida:** los criterios de I3 de `mvp.md` §6 y las CQ de I3 en verde.

### Evaluación del MVP
- **Criterio de salida:** informe en `evaluation.md` con CE-1 medido, H-1, H-2 y H-3 evaluadas, supuestos S-1 a S-3 validados o refutados, y la decisión de qué etapa sigue.

## 3. Después del MVP (orden propuesto, sin estimar)

1. **Análisis de colección:** base del asesor de compras.
2. **Asesor de compras (CE-2).** No se prioriza: la próxima compra se estima para junio de 2027 (Decisión aprobada). Ver R-PRJ-9.
3. **App nativa SwiftUI con widget:** solo con CE-1 validado y DP-4 resuelta.
4. **Asistente conversacional:** el último, al ser deseable y no prioritario (`vision.md` §5).

El orden se revisa al cerrar la evaluación del MVP.

## 4. Criterios de éxito del proyecto

Se mantienen los criterios CE-1 a CE-6 de `vision.md` §6, medidos a 6 meses del primer uso real. Se agrega:

| # | Criterio | Cómo se mide |
|---|---|---|
| CE-7 | **Seguridad:** ningún secreto en el repositorio, modelo de amenazas revisado en cada incremento y ningún hallazgo alto abierto de OWASP MASVS o API Security Top 10 al cerrar un incremento | Escaneo de secretos activo y sin alertas; sección de seguridad en el REVIEW de cada incremento |

| Criterio | Etapa donde se habilita | Etapa donde se mide |
|---|---|---|
| CE-1 Uso diario | I2 e I3 | Evaluación del MVP |
| CE-2 Compra evitada o justificada | Asesor de compras (o análisis manual, R-PRJ-9) | Antes de la próxima compra |
| CE-3 Conocer la colección | I1 | Salida de I1 |
| CE-4 Rotación (N = 4 semanas) | I2 e I3 | Evaluación del MVP |
| CE-5 Costo ≤ 10 USD | I0 | Mensual desde I0 |
| CE-6 Ontología y CQ | I1 a I3 | Salida de cada incremento |
| CE-7 Seguridad | I0 | Salida de cada incremento |

> CE-7 fue aceptado por Aaron el 2026-12-11. En el mismo PR, `vision.md` pasa a v1.2 para incluirlo en su §6.

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 0.1 | 2026-12-11 | Borrador inicial con las respuestas de Aaron del cierre de la Fase 0. |
| 1.0 | 2026-12-11 | Aprobado por Aaron. |
| 1.1 | 2026-12-11 | SPECIFY de I0: DP-7 pasa a I2, se agrega DP-15 a I0 y las specs viven en `docs/specs/`. |
