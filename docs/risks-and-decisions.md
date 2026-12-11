# Registro de riesgos, supuestos y decisiones pendientes

| Campo | Valor |
|---|---|
| Estado | **Aprobado v1.2** (2026-12-11) |
| Fase | 0 (cierre) |
| Fecha | 2026-12-11 |
| Depende de | `vision.md` v1.2, `constitution.md` v1.0, `mvp.md` v1.1, `ontology/competency-questions.md` v1.1 |

> **Fuente única del estado.** Este archivo es el único lugar donde se actualiza el estado de riesgos, supuestos y decisiones pendientes (DP). Los documentos de origen conservan sus tablas como contexto histórico de cuando se identificaron. Si hay diferencia, gana este registro (Decisión aprobada, 2026-12-11).

## 1. Cómo se usa

- **Calificación** (Decisión aprobada): probabilidad e impacto en escala **Alta, Media o Baja**. Sin matrices numéricas.
- **Responsable:** Aaron, para todos los elementos.
- **Revisión:** obligatoria en el REVIEW de cada incremento, y cuando se resuelva una DP o se materialice un riesgo.
- **Estados de un riesgo:** Abierto, Mitigado (la mitigación está implementada), Materializado, Cerrado (ya no aplica).
- **Estados de una DP:** Abierta, Resuelta (con referencia al ADR o spec que la resuelve).
- **Estados de un supuesto:** Por validar, Validado, Refutado (si se refuta, se abre una DP o se actualiza la spec afectada).
- Las DP se resuelven en la etapa indicada, normalmente PLAN, y se documentan con un ADR en `docs/adr/` (constitución §3.4).

## 2. Riesgos

### 2.1 Riesgos de proyecto

| ID | Riesgo | Prob. | Impacto | Mitigación propuesta | Revisión | Estado |
|---|---|---|---|---|---|---|
| R-PRJ-1 | Abandono o pérdida de ritmo: un solo desarrollador con unas 10 h por semana | Media | Alto | Incrementos de 2 a 4 semanas con algo usable al final (P13); `project-status.md` siempre con el siguiente paso claro; aceptar pausas sin perder contexto | Cada REVIEW | Abierto |
| R-PRJ-2 | Crecimiento del alcance por la ambición de portafolio (ontología, IA, agentes) | Alta | Medio | Alcance del MVP aprobado y cerrado; todo lo nuevo pasa por actualizar la spec; ADR obligatorio para cada tecnología nueva (P4) | Cada SPECIFY | Abierto |
| R-PRJ-3 | Backend expuesto en internet con datos sensibles, aunque sea de un solo usuario | Media | Alto | `threat-model.md` y `security.md` en I0; autenticación fuerte (DP-5); mínimo privilegio; OWASP API Security Top 10; CE-7 | I0 y cada REVIEW | Abierto |
| R-PRJ-4 | Pérdida de datos (inventario, historial) por falla del proveedor o error propio | Media | Alto | Respaldo automático y exportable (MVP-NFR-05); prueba de restauración documentada (DP-14) | I0 y REVIEW de I1 | Abierto |
| R-PRJ-5 | Las capas gratuitas de hosting, base de datos o clima cambian condiciones o desaparecen | Media | Medio | Preferir servicios con datos portables y estándares abiertos; contratos explícitos (P11); exportación de datos; ADR con alternativa de salida | PLAN de I0 | Abierto |
| R-PRJ-6 | Limitaciones de la PWA en iOS: push solo con la PWA instalada en la pantalla de inicio, almacenamiento local que el sistema puede borrar, soporte sin conexión limitado | Media | Medio | Spike en el iPhone durante I0, antes de comprometer I2; la notificación matutina es deseable, no obligatoria | I0 | Abierto |
| R-PRJ-7 | Costo del LLM cuando llegue el asistente o la redacción de explicaciones | Baja | Medio | Sin LLM en el MVP; límites de uso y alerta de gasto (P12); CE-5 | PLAN del asistente | Abierto |
| R-PRJ-8 | Curva de aprendizaje de desarrollo iOS nativo | Media | Medio | PWA primero (DP-1); la app nativa llega cuando CE-1 esté validado; acompañamiento reforzado en esa etapa | Antes de la app nativa | Mitigado parcialmente |
| R-PRJ-9 | CE-2 no se puede evaluar a tiempo: la próxima compra se estima para junio de 2027 y el asesor de compras no se prioriza | Alta | Bajo | Antes de esa compra, análisis manual asistido con las consultas de la ontología sobre el inventario (sin construir el asesor); o aceptar que CE-2 se mide con una compra posterior | Al cerrar la evaluación del MVP | Abierto |
| R-PRJ-10 | Pérdida de acceso: si se pierde el iPhone y la recuperación falla, Aaron queda fuera de sus datos | Baja | Alto | Recuperación documentada y probada en I0 (FND-AUTH-05); respaldo exportable (MVP-NFR-05) | I0 y cada REVIEW | Abierto |
| R-PRJ-11 | Repositorio público: workflows abusables desde forks, logs de Actions visibles y documentación de seguridad expuesta | Media | Medio | Federación de identidad solo para `main`; permisos mínimos en workflows; acciones fijadas por SHA; nada sensible en logs; hallazgos altos sin corregir se registran en privado (`plan.md` §6.2, `threat-model.md`) | Cada REVIEW | Abierto |

### 2.2 Riesgos del MVP (de `mvp.md` §9)

| ID | Riesgo | Prob. | Impacto | Mitigación | Revisión | Estado |
|---|---|---|---|---|---|---|
| R-MVP-1 | Capturar notas y acordes a mano toma más de lo previsto | Media | Medio | Vocabulario controlado; fuentes oficiales de las marcas | REVIEW de I1 | Abierto |
| R-MVP-2 | Fuentes de datos con licencia incierta | Media | Alto | Licencia registrada desde el día uno; datos de la marca u observación propia (DP-9) | SPECIFY de I1 | Abierto |
| R-MVP-3 | Puntuación mal calibrada al inicio por pocos datos de experiencia | Alta | Medio | Pesos configurables (DP-8); explicaciones visibles | REVIEW de I2 | Abierto |
| R-MVP-4 | La doble ocasión incumple la meta de 3 toques | Media | Bajo | Preselección del contexto probable; medir tiempos reales | REVIEW de I2 | Abierto |
| R-MVP-5 | Limitaciones de las PWA en iPhone | Media | Medio | Se absorbe en R-PRJ-6 (spike de I0) | I0 | Abierto |
| R-MVP-6 | La ontología consume el tiempo del MVP | Media | Alto | Limitarla a lo que exige el MVP | Cada REVIEW | Abierto |

### 2.3 Riesgos de la ontología (de `competency-questions.md` §9)

| ID | Riesgo | Prob. | Impacto | Mitigación | Revisión | Estado |
|---|---|---|---|---|---|---|
| R-CQ-1 | 35 CQ y sus pruebas consumen tiempo del MVP | Media | Medio | Implementar las CQ por incremento | Cada REVIEW | Abierto |
| R-CQ-2 | Reglas de inferencia mal definidas producen inferencias erróneas con apariencia de hecho | Media | Alto | Pocas reglas, versionadas, con confianza baja y visibles; Aaron aprueba el conjunto (DP-10) | SPECIFY de I2 | Abierto |
| R-CQ-3 | Poca experiencia personal al inicio; la recomendación depende de inferencias | Alta | Medio | CQ-INF-03 muestra los huecos; capturar experiencia en I1 | REVIEW de I1 | Abierto |

> Las calificaciones de §2.2 y §2.3 son **Propuesta**: los documentos de origen no las tenían.

## 3. Supuestos

| ID | Supuesto | Origen | Cómo se valida | Cuándo | Estado |
|---|---|---|---|---|---|
| S-1 | Las opciones predefinidas bastan para capturar el contexto diario sin fricción | `vision.md` | H-2: tiempos < 30 s y contextos que no encajan anotados | Evaluación del MVP | Por validar |
| S-2 | Ubicación a nivel ciudad basta para el clima | `vision.md` | Comparar recomendaciones con el clima percibido | REVIEW de I2 | Por validar |
| S-3 | 11 a 20 perfumes son manejables con captura manual | `vision.md` | Tiempo real de captura en I1 (R-MVP-1) | REVIEW de I1 | Por validar |
| S-CQ-1 | Un nivel de agrupación de notas basta para el MVP | `competency-questions.md` | Consultas de I1 respondidas sin ambigüedad | REVIEW de I1 | Por validar |
| S-I0-1 | El acceso biométrico sin contraseña funciona en una PWA instalada en iOS sin cuenta de Apple Developer | `specs/foundations/spec.md` | Spike de I0; si se refuta, se reabre DP-5 | I0 | Por validar |

## 4. Decisiones pendientes

| ID | Decisión | Origen | Se resuelve en | Estado |
|---|---|---|---|---|
| DP-1 | Distribución de la app | `vision.md` | Resuelta en PLAN de I0 (ADR-0001) | Resuelta (ADR-0001) |
| DP-2 | Proveedor de LLM en la nube y política de datos | `vision.md` | PLAN del asistente (o de H-3 si se requiere un modelo) | Abierta |
| DP-3 | Proveedor de hosting del backend | `vision.md` | Resuelta en PLAN de I0 (ADR-0002) | Resuelta (ADR-0002) |
| DP-4 | Viabilidad del widget sin cuenta de pago, o pagar Apple Developer Program | `vision.md` | Antes de la etapa de app nativa | Abierta |
| DP-5 | Autenticación de la PWA (por ejemplo, passkeys con Face ID) | `mvp.md` | Resuelta en PLAN de I0 (ADR-0004) | Resuelta (ADR-0004) |
| DP-6 | Almacenamiento de datos y de la ontología (relacional, triple store o híbrido) | `mvp.md` | Resuelta en PLAN de I0 (ADR-0003) | Resuelta (ADR-0003) |
| DP-7 | Servicio de clima (candidato: Open-Meteo) | `mvp.md` | PLAN de I2 (diferida desde I0 por `specs/foundations/spec.md` C-3) | Abierta |
| DP-8 | Parámetros de la variedad reproducible y pesos iniciales | `mvp.md` | PLAN de I2 | Abierta |
| DP-9 | Fuentes preferentes de datos factuales y su licencia | `mvp.md` | SPECIFY de I1 (alimenta `data-sources.md`) | Abierta |
| DP-10 | Reglas iniciales de inferencia de adecuación y quién las respalda | `competency-questions.md` | SPECIFY de I2 | Abierta |
| DP-11 | Escala de proyección y duración percibidas | `competency-questions.md` | SPECIFY de I1 | Abierta |
| DP-12 | Criterio ante fuentes en conflicto | `competency-questions.md` | SPECIFY de I1 | Abierta |
| DP-13 | Método y umbral para evaluar la calidad de las explicaciones (H-3) | Nueva (Propuesta), deriva de `mvp.md` §7 | `evaluation.md`, antes de terminar I2 | Abierta |
| DP-14 | Estrategia de respaldo y recuperación: frecuencia, destino, cifrado y prueba de restauración | Nueva (Propuesta), deriva de MVP-NFR-05 y R-PRJ-4 | Resuelta en PLAN de I0 (ADR-0005) | Resuelta (ADR-0005) |
| DP-15 | Dominio de producción (la autenticación queda ligada a él). Resuelta: URL gratuita de Cloud Run hasta tener nombre de producto; dominio propio antes de compartir con otra persona | `specs/foundations/spec.md` C-13 | Resuelta en PLAN de I0 (ADR-0006) | Resuelta (ADR-0006) |

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 0.1 | 2026-12-11 | Borrador: consolida riesgos, supuestos y DP de los documentos aprobados; agrega R-PRJ-1..9, DP-13 y DP-14. |
| 1.0 | 2026-12-11 | Aprobado por Aaron. |
| 1.1 | 2026-12-11 | SPECIFY de I0 aprobado: DP-7 pasa a PLAN de I2; nuevas DP-15, R-PRJ-10 y S-I0-1. |
| 1.2 | 2026-12-11 | PLAN de I0 aprobado: DP-1, 3, 5, 6, 14 y 15 resueltas con ADR-0001 a 0006; nuevo R-PRJ-11 (repositorio público). |
