# Preguntas de competencia de la ontología

| Campo | Valor |
|---|---|
| Estado | **Aprobado v1.1** (2026-12-11) |
| Fase | 0 (SPECIFY: ontología) |
| Autor | Aaron, con asistencia de Claude |
| Fecha | 2026-12-11 |
| Depende de | `vision.md` v1.1, `constitution.md` v1.0, `mvp.md` v1.0 |

> Este documento define **qué preguntas debe poder responder la ontología**, no cómo se modela ni con qué tecnología. No contiene consultas, clases OWL ni formas SHACL: eso se escribe en la fase PLAN. Los nombres de entidades son **candidatos** para orientar el diseño, no el modelo final.

## 1. Propósito

Las preguntas de competencia (CQ, *competency questions*) son los requisitos de la ontología: si la ontología responde correctamente todas sus CQ con datos de prueba, cumple su función (CE-6). Sirven además para:

- Limitar la ontología v0 a lo que el MVP necesita (riesgo R-MVP-6).
- Trazar cada pregunta a un requerimiento del `mvp.md` (P10).
- Convertirse, en la fase PLAN, en pruebas automatizadas (P9).

## 2. Decisiones aprobadas (Aaron, 2026-12-11)

| # | Decisión |
|---|---|
| D-1 | Las CQ viven en `docs/ontology/competency-questions.md`, con ID, pregunta, tipo de conocimiento, entidades, ejemplo de respuesta, traza y alcance. En PLAN cada CQ del MVP se convierte en una prueba automatizada. |
| D-2 | Las CQ del MVP se detallan; las posteriores (similitud, redundancia, asesor de compras, asistente) se listan de forma breve para que la ontología v0 no les cierre la puerta. |
| D-3 | Se distinguen cinco tipos de conocimiento: hecho verificable, opinión, experiencia personal, inferencia y predicción (§3). |
| D-4 | La adecuación de un perfume a un clima, ocasión, espacio o duración sale de **la experiencia personal** cuando existe. Si no existe, sale de una **inferencia por regla documentada y versionada, con confianza baja**, y la explicación lo indica. Las opiniones de terceros **no** se usan para puntuar en el MVP. |
| D-5 | Las opiniones de terceros (duración y proyección publicadas, por ejemplo) se pueden registrar de forma opcional con fuente y licencia. No son obligatorias para que una ficha esté completa (CE-3). |
| D-6 | El vocabulario de notas y familias tiene **un solo nivel de agrupación** en el MVP (bergamota y limón dentro de cítricos). Jerarquías más profundas, después. |
| D-7 | El MVP detecta datos con fuentes en conflicto y registra cuál valor se usa y por qué. El historial de cambios y las reformulaciones quedan para después. |

## 3. Tipos de conocimiento

| Código | Tipo | Definición | Ejemplo | ¿Puntúa en el MVP? |
|---|---|---|---|---|
| `HV-PUB` | Hecho verificable publicado | Afirmación que una fuente externa publica y que se puede comprobar en esa fuente. Requiere fuente, licencia, fecha de consulta y confianza. | "La marca lista bergamota como nota de salida." | Sí, como insumo de las reglas de inferencia |
| `HV-USR` | Hecho verificable registrado por el usuario | Dato objetivo de la colección que solo el usuario conoce. Su fuente es el propio usuario. | "Compré 100 ml el 2026-03-15 por 2,400 MXN." | Sí (estado activo, uso) |
| `OPI` | Opinión | Juicio subjetivo de terceros, con fuente. | "La comunidad reporta una duración de 8 h." | **No** (solo informativa) |
| `EXP` | Experiencia personal | Percepción subjetiva del usuario. Prevalece sobre `OPI` y sobre `INF` cuando difieren. | "A mí me dura 5 h y me funciona en la oficina." | Sí, con prioridad |
| `INF` | Inferencia | Conclusión derivada de otros datos por una regla explícita, identificada y versionada. Hereda una confianza **baja** en el MVP. | "Es apto para calor porque su familia es cítrica (regla R-CLIMA-01 v1)." | Sí, solo si no hay `EXP` |
| `PRE` | Predicción | Estimación sobre una situación futura: puntuaciones y recomendaciones. Nunca se almacena como hecho. | "Para hoy, trabajo y espacio cerrado, puntúa 0.82." | Es el resultado |

Además, las preguntas sobre procedencia y calidad usan el código `META` (metadatos sobre un dato, no un dato del dominio).

**Regla de precedencia para la adecuación (D-4):** `EXP` > `INF`. `OPI` se muestra pero no entra en la puntuación. Si no hay `EXP` ni regla aplicable, el perfume tiene un **hueco de conocimiento** para ese factor y la explicación lo dice.

### Frontera entre ontología y motor de recomendación
La ontología guarda hechos, experiencias, opiniones, reglas e inferencias, y el **registro** de cada recomendación emitida. El cálculo numérico de la puntuación y la selección con semilla los hace el motor determinista (P7). Por eso las CQ de recomendación preguntan por **qué se recomendó, con qué entradas y por qué**, no piden a la ontología recalcular la puntuación.

## 4. Formato de cada CQ

| Columna | Contenido |
|---|---|
| ID | `CQ-<grupo>-<nn>`. Grupos: `INV` inventario, `PRV` procedencia y calidad, `EXP` experiencia y opinión, `INF` adecuación e inferencias, `REC` recomendación, `LOG` uso y retroalimentación, `PRIV` privacidad |
| Pregunta | En lenguaje natural, como la haría el usuario o el sistema |
| Tipo | Códigos de §3 que intervienen en la respuesta |
| Entidades | Conceptos candidatos (nombres técnicos en inglés) |
| Ejemplo | Forma de la respuesta esperada, con datos ficticios ("Perfume A", "Marca X"). No contiene información real de perfumes |
| Traza | Requerimiento, historia o criterio del `mvp.md` / `vision.md` / `constitution.md` |
| Inc. | Incremento del MVP donde se necesita: I1, I2 o I3 |

## 5. Preguntas de competencia del MVP

### 5.1 Inventario (`INV`)

| ID | Pregunta | Tipo | Entidades | Ejemplo | Traza | Inc. |
|---|---|---|---|---|---|---|
| CQ-INV-01 | ¿Qué perfumes tengo activos (disponibles para usar)? | HV-USR | Perfume, OwnershipStatus | Perfume A, Perfume B, … (10 de 12) | MVP-INV-01, HU-05 | I1 |
| CQ-INV-02 | ¿Cuál es la marca, concentración y volumen de un perfume? | HV-PUB, HV-USR | Perfume, Brand, Concentration, Acquisition | Perfume A · Marca X · Eau de Parfum · 100 ml | MVP-INV-01, HU-01 | I1 |
| CQ-INV-03 | ¿Cuándo compré un perfume y cuánto pagué? ¿Cuánto he invertido en total? | HV-USR | Acquisition | 2026-03-15 · 2,400 MXN · total 21,000 MXN | MVP-INV-01, HU-01 | I1 |
| CQ-INV-04 | ¿Qué notas de salida, corazón y fondo tiene un perfume? | HV-PUB | Perfume, Note, PyramidLevel | Salida: nota 1, nota 2 · Corazón: nota 3 · Fondo: nota 4 | MVP-INV-02, HU-02 | I1 |
| CQ-INV-05 | ¿Qué acordes y qué familia olfativa tiene un perfume? | HV-PUB | Perfume, Accord, OlfactoryFamily | Acordes: acorde 1, acorde 2 · Familia: familia 1 | MVP-INV-02, HU-02 | I1 |
| CQ-INV-06 | ¿Qué perfumes contienen una nota o un grupo de notas (por ejemplo, cítricos)? | HV-PUB | Note, NoteGroup, Perfume | Grupo "cítricos": Perfume A (bergamota), Perfume C (limón) | MVP-INV-02, D-6 | I1 |
| CQ-INV-07 | ¿Qué perfumes pertenecen a una familia olfativa o tienen un acorde dado? | HV-PUB | OlfactoryFamily, Accord, Perfume | Familia 1: Perfume A, Perfume D | MVP-INV-02 | I1 |
| CQ-INV-08 | ¿Un término pertenece al vocabulario controlado? ¿A qué grupo pertenece y cuándo se agregó? | META | ControlledTerm, NoteGroup | "bergamota": sí · grupo cítricos · agregado 2026-12-20 por el usuario | MVP-INV-02 | I1 |
| CQ-INV-09 | ¿Qué perfumes están agotados o retirados y desde cuándo? | HV-USR | Perfume, OwnershipStatus | Perfume E · agotado · desde 2026-11-02 | MVP-INV-01, HU-05 | I1 |

### 5.2 Procedencia y calidad (`PRV`)

| ID | Pregunta | Tipo | Entidades | Ejemplo | Traza | Inc. |
|---|---|---|---|---|---|---|
| CQ-PRV-01 | ¿De qué fuente viene un dato, con qué licencia, fecha de consulta y nivel de confianza? | META | Claim, Source, License | "Perfume A tiene nota bergamota" · sitio oficial de Marca X · licencia L · 2026-12-15 · confianza alta | MVP-INV-03, HU-03, P3 | I1 |
| CQ-PRV-02 | ¿Qué datos factuales no tienen fuente o licencia registrada, o tienen confianza baja? | META | Claim, Source, License | 3 datos sin licencia: … · 2 con confianza baja: … | MVP-INV-03, MVP-INV-05, CE-3 | I1 |
| CQ-PRV-03 | ¿Qué fichas están incompletas y qué campos les faltan? | META | Perfume, Claim | Perfume B: falta familia y notas de fondo | MVP-INV-05, HU-06 | I1 |
| CQ-PRV-04 | ¿Qué datos provienen de fuentes con licencia desconocida o que no permite uso comercial? | META | Claim, License | 4 datos con licencia "desconocida" | P15, R-MVP-2 | I1 |
| CQ-PRV-05 | ¿Qué datos tienen valores en conflicto entre fuentes? ¿Cuál se usa y por qué? | META, HV-PUB | Claim, Source | Perfume A, notas de fondo: Fuente 1 dice X, Fuente 2 dice Y · se usa Fuente 1 (confianza alta, sitio oficial) | D-7, P3 | I1 |
| CQ-PRV-06 | ¿De qué tipo de conocimiento es un dato dado? | META | Claim y sus subtipos | "Dura 5 h" → EXP · "La marca lista bergamota" → HV-PUB | P3, D-3 | I1 |
| CQ-PRV-07 | ¿Qué porcentaje de la colección tiene ficha completa con procedencia? | META | Perfume, Claim | 10 de 12 (83 %) | CE-3, criterio de aceptación de I1 | I1 |

### 5.3 Experiencia personal y opinión (`EXP`)

| ID | Pregunta | Tipo | Entidades | Ejemplo | Traza | Inc. |
|---|---|---|---|---|---|---|
| CQ-EXP-01 | ¿Cuál es mi valoración, duración y proyección percibidas de un perfume? | EXP | PersonalExperience, Perfume | Perfume A · 4/5 · 5 h · proyección moderada | MVP-INV-04, HU-04 | I1 |
| CQ-EXP-02 | ¿En qué ocasiones, espacios y climas he declarado que un perfume me funciona o no me funciona? | EXP | PersonalExperience, Occasion, SpaceType, WeatherCondition | Perfume A: funciona en trabajo y espacio cerrado; no en calor > 30 °C | MVP-INV-04, D-4 | I1 |
| CQ-EXP-03 | ¿Dónde difiere mi experiencia de la opinión o del dato publicado, y qué valor prevalece? | EXP, OPI, HV-PUB | PersonalExperience, Opinion, Claim | Duración: publicada 8 h (OPI) vs. mía 5 h (EXP) · prevalece EXP | HU-04, vision §9.5 | I1 |
| CQ-EXP-04 | ¿Qué opiniones de terceros hay registradas sobre un perfume, con qué fuente y licencia? | OPI, META | Opinion, Source, License | Duración 8 h · Fuente 3 · licencia L · solo informativa | D-5 | I1 |

### 5.4 Adecuación e inferencias (`INF`)

| ID | Pregunta | Tipo | Entidades | Ejemplo | Traza | Inc. |
|---|---|---|---|---|---|---|
| CQ-INF-01 | ¿Para qué clima, ocasión, espacio y duración es adecuado un perfume, y de dónde sale cada adecuación (experiencia o regla)? | EXP, INF | Suitability, PersonalExperience, Inference, Rule | Perfume A · calor: apto (INF, regla R-CLIMA-01 v1, confianza baja) · trabajo: apto (EXP) | MVP-REC-05, D-4 | I2 |
| CQ-INF-02 | ¿Qué regla, en qué versión y a partir de qué datos produjo una inferencia? | INF, META | Inference, Rule, Claim | "Apto para calor" ← R-CLIMA-01 v1 ← familia cítrica (HV-PUB, Fuente 1) | P6, P7, D-4 | I2 |
| CQ-INF-03 | ¿Qué perfumes activos no tienen experiencia ni regla aplicable para algún factor de contexto (huecos de conocimiento)? | META | Perfume, Suitability | Perfume D: sin dato para espacio abierto | D-4, R-MVP-3 | I2 |

### 5.5 Recomendación (`REC`)

| ID | Pregunta | Tipo | Entidades | Ejemplo | Traza | Inc. |
|---|---|---|---|---|---|---|
| CQ-REC-01 | Dado un contexto (ocasión, espacio, duración, clima), ¿qué perfumes activos son candidatos y qué evidencia de adecuación tiene cada uno? | HV-USR, EXP, INF | Context, Perfume, Suitability | Candidatos: A (EXP en 3 factores), C (INF en 2 factores, EXP en 1) | MVP-REC-01, MVP-REC-05 | I2 |
| CQ-REC-02 | Para dos ocasiones en secuencia, ¿qué perfumes son adecuados para ambas y cubren la duración total? | EXP, INF | Context, Occasion, DurationRange | Trabajo → cita, > 8 h: Perfume A, Perfume F | MVP-REC-02, HU-08 | I2 |
| CQ-REC-03 | ¿Qué recomendación se emitió en una fecha: contexto, clima (o su ausencia), semilla, versión del motor, recomendación principal y alternativas? | PRE, META | Recommendation, Context, WeatherSnapshot | 2027-02-03 · trabajo, cerrado, 4-8 h · 24 °C, 60 % · semilla 8812 · motor v1.0 · A; alternativas C, F | MVP-REC-04, MVP-REC-06, MVP-REC-07, MVP-NFR-07 | I2 |
| CQ-REC-04 | ¿Qué factores, pesos y tipo de conocimiento sustentan la puntuación de un perfume en una recomendación? ¿Se eligió entre candidatos casi empatados? | PRE, EXP, INF | Recommendation, ScoreFactor | A: ocasión 0.30 (EXP) · clima 0.25 (INF) · uso reciente −0.10 · elegido entre 2 casi empatados | MVP-REC-07, MVP-LOG-03, P6 | I2 |
| CQ-REC-05 | ¿Qué perfumes ya se mostraron hoy (para que "otra opción" no los repita)? | PRE | Recommendation | Hoy: A, C, F | MVP-REC-08, HU-12 | I2 |
| CQ-REC-06 | ¿Cuál es el contexto más probable para hoy según el día de la semana y mi último uso? | HV-USR | Usage, Context | Viernes: trabajo, cerrado, 4-8 h (usado 6 de 8 viernes) | MVP-REC-03 | I2 |

### 5.6 Uso y retroalimentación (`LOG`)

| ID | Pregunta | Tipo | Entidades | Ejemplo | Traza | Inc. |
|---|---|---|---|---|---|---|
| CQ-LOG-01 | ¿Qué perfume usé en una fecha, era el recomendado, en qué contexto y con qué satisfacción? | HV-USR, EXP | Usage, Recommendation, Context, Satisfaction | 2027-02-03 · Perfume C (alternativa 1) · trabajo · satisfacción 4/5, registrada 2027-02-04 | MVP-LOG-01, MVP-LOG-02, HU-14, HU-15 | I3 |
| CQ-LOG-02 | ¿Cuál es mi satisfacción con un perfume por tipo de contexto, y qué ajuste produce en su puntuación? | EXP, PRE | Satisfaction, Context, ScoreFactor | Perfume A en cita: promedio 4.5 (4 usos) · ajuste +0.05 | MVP-LOG-03, HU-16 | I3 |
| CQ-LOG-03 | ¿Qué perfumes activos llevan más de 4 semanas sin usarse? | HV-USR | Usage, Perfume, OwnershipStatus | Perfume D (último uso 2026-12-28), Perfume G (nunca) | MVP-LOG-04, HU-17, CE-4 | I3 |
| CQ-LOG-04 | ¿En qué proporción de los días de salida usé la recomendación del sistema? | HV-USR, PRE | Usage, Recommendation | 17 de 20 días (85 %) | CE-1, H-1 | I3 |
| CQ-LOG-05 | ¿Qué salidas registré con contextos que no encajaban en las opciones predefinidas? | HV-USR | Usage, Context | 2 de 20: "boda al aire libre por la noche" | H-2, S-1 | I3 |

### 5.7 Privacidad (`PRIV`)

| ID | Pregunta | Tipo | Entidades | Ejemplo | Traza | Inc. |
|---|---|---|---|---|---|---|
| CQ-PRIV-01 | ¿Qué datos son personales, a qué usuario pertenecen y cuáles entran en el respaldo exportable? | META | User, Acquisition, PersonalExperience, Usage, Satisfaction | Usuario 1: 12 adquisiciones, 12 experiencias, 85 usos · todos exportables | P2, P15, MVP-NFR-04, MVP-NFR-05 | I1 |

**Total MVP: 35 CQ** (9 INV, 7 PRV, 4 EXP, 3 INF, 6 REC, 5 LOG, 1 PRIV). Es algo más de lo estimado (25 a 30) porque cada requerimiento del MVP que toca datos necesita al menos una.

## 6. Preguntas de competencia posteriores (fuera del MVP)

Se listan para que el modelo v0 no les cierre la puerta. Se detallan en el SPECIFY de su funcionalidad.

| ID | Pregunta | Tipo | Funcionalidad |
|---|---|---|---|
| CQ-SIM-01 | ¿Qué perfumes de mi colección se parecen más a uno dado y por qué (notas, acordes y familia compartidos)? | INF | Análisis de colección |
| CQ-SIM-02 | ¿Qué pares de perfumes son redundantes entre sí? | INF | Análisis de colección |
| CQ-SIM-03 | ¿Qué familias, acordes o grupos de notas están sobre o subrepresentados en mi colección? | INF | Análisis de colección |
| CQ-SIM-04 | ¿Qué contextos (clima, ocasión, espacio) cubre mal mi colección? | INF, EXP | Análisis de colección |
| CQ-BUY-01 | Para un perfume candidato que no tengo, ¿qué tan parecido es a mi colección y a qué perfume en particular? | INF, HV-PUB | Asesor de compras |
| CQ-BUY-02 | ¿Qué hueco de mi colección cubre un candidato (valor marginal)? | INF, PRE | Asesor de compras |
| CQ-BUY-03 | ¿Cuándo fue mi última compra y un candidato cabe en el presupuesto y en el ritmo de 1 compra cada 6 meses? | HV-USR | Asesor de compras |
| CQ-BUY-04 | ¿Por qué el asesor concluye que una compra es innecesaria o redundante? | PRE, INF | Asesor de compras |
| CQ-BUY-05 | ¿Qué datos de un candidato provienen de terceros y con qué confianza? | META, OPI | Asesor de compras |
| CQ-HIS-01 | ¿Cómo y cuándo cambió un dato, y quién lo cambió? | META | Historial de datos |
| CQ-HIS-02 | ¿Existe una reformulación del perfume y cuál versión tengo? | HV-PUB, HV-USR | Historial de datos |
| CQ-SEA-01 | ¿Cómo varía mi satisfacción con un perfume según la estación del año? | EXP, PRE | Personalización avanzada |
| CQ-AST-01 | ¿Qué datos y fuentes respaldan cada afirmación factual de una respuesta del asistente? | META | Asistente conversacional |
| CQ-AST-02 | ¿Qué afirmación de una respuesta del asistente no está respaldada por un dato con procedencia? | META | Asistente conversacional (anti-alucinación, P7) |
| CQ-IMG-01 | ¿Qué imagen tiene un perfume, de qué fuente y con qué licencia? | META | Catálogo de imágenes |
| CQ-USR-01 | ¿Qué datos son compartidos entre usuarios (catálogo) y cuáles son privados de cada uno? | META | Multiusuario (P15) |

## 7. Matriz de trazabilidad (requerimientos del MVP → CQ)

| Requerimiento | CQ |
|---|---|
| MVP-INV-01 | INV-01, INV-02, INV-03, INV-09 |
| MVP-INV-02 | INV-04, INV-05, INV-06, INV-07, INV-08 |
| MVP-INV-03 | PRV-01, PRV-02 |
| MVP-INV-04 | EXP-01, EXP-02 |
| MVP-INV-05 | PRV-02, PRV-03 |
| MVP-REC-01 | REC-01 |
| MVP-REC-02 | REC-02 |
| MVP-REC-03 | REC-06 |
| MVP-REC-04 | REC-03 |
| MVP-REC-05 | INF-01, REC-01 |
| MVP-REC-06 | REC-03 |
| MVP-REC-07 | REC-03, REC-04 |
| MVP-REC-08 | REC-05 |
| MVP-REC-09 | No aplica: es un requerimiento del cliente (sin conexión), no de la ontología |
| MVP-LOG-01 | LOG-01 |
| MVP-LOG-02 | LOG-01 |
| MVP-LOG-03 | LOG-02, REC-04 |
| MVP-LOG-04 | LOG-03 |
| MVP-NFR-04, MVP-NFR-05 | PRIV-01 |
| MVP-NFR-07 | REC-03 |
| CE-1 / CE-3 / CE-4 | LOG-04 / PRV-07 / LOG-03 |
| H-2 | LOG-05 |

Los requerimientos no listados (NFR-01, 02, 03, 06, 08) no dependen de la ontología.

## 8. Criterios de aceptación de la ontología v0

1. Cada CQ del MVP tiene, en PLAN, una consulta o validación asociada y un conjunto de datos de prueba con su respuesta esperada.
2. Todas las CQ del incremento en curso responden correctamente antes de cerrar ese incremento (I1, I2 o I3).
3. CQ-PRV-02 y CQ-PRV-03 se cubren con validación SHACL (MVP-INV-05).
4. Ningún dato de prueba contiene información real de perfumes sin fuente: los datos de prueba son ficticios.
5. Las CQ posteriores (§6) no requieren rehacer las entidades del MVP; se revisa en el REVIEW de I1.

## 9. Riesgos y supuestos

> **Estado vigente:** el estado actualizado de estos elementos se lleva en `docs/risks-and-decisions.md`. Esta tabla se conserva como registro de cuándo se identificaron.

| ID | Tipo | Descripción | Mitigación propuesta |
|---|---|---|---|
| R-CQ-1 | Riesgo | 35 CQ más sus pruebas consumen tiempo del MVP (R-MVP-6) | Implementar las CQ por incremento, no todas en I1 |
| R-CQ-2 | Riesgo | Las reglas de inferencia (D-4) son conocimiento de dominio que alguien debe escribir y justificar; reglas mal definidas producen inferencias erróneas con apariencia de hecho | Reglas pocas, versionadas, con confianza baja y visibles en la explicación; Aaron aprueba el conjunto inicial |
| R-CQ-3 | Riesgo | Al inicio casi no hay experiencia personal, así que la recomendación dependerá mucho de inferencias | CQ-INF-03 hace visibles los huecos; capturar experiencia en I1 para los perfumes más usados |
| S-CQ-1 | Supuesto | Un nivel de agrupación de notas basta para las consultas del MVP (D-6) | Revisar en el REVIEW de I1 |

## 10. Decisiones pendientes

> **Estado vigente:** el estado actualizado de estos elementos se lleva en `docs/risks-and-decisions.md`. Esta tabla se conserva como registro de cuándo se identificaron.

| ID | Decisión | Cuándo |
|---|---|---|
| DP-10 | Conjunto inicial de reglas de inferencia de adecuación (clima, ocasión, espacio, duración) y quién las respalda | SPECIFY de I2 |
| DP-11 | Escala y vocabulario de proyección y duración percibidas (para que EXP y OPI sean comparables) | SPECIFY de I1 |
| DP-12 | Criterio para elegir el valor que se usa cuando hay fuentes en conflicto (confianza, tipo de fuente, fecha) | SPECIFY de I1 |

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 0.1 | 2026-12-11 | Borrador inicial con las respuestas de Aaron a las preguntas de clarificación. |
| 1.0 | 2026-12-11 | Aprobado por Aaron. |
| 1.1 | 2026-12-11 | Notas que remiten a `risks-and-decisions.md` para el estado de riesgos, supuestos y DP. Sin cambios en las CQ. |
