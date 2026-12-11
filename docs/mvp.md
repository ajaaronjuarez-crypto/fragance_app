# Definición del MVP: Personal Fragrance Advisor

| Campo | Valor |
|---|---|
| Estado | **Aprobado v1.1** (2026-12-11) |
| Fase | 0 (SPECIFY: MVP) |
| Autor | Aaron, con asistencia de Claude |
| Fecha | 2026-12-11 |
| Depende de | `vision.md` v1.1, `constitution.md` v1.0 |

> Las secciones marcadas **Decisión aprobada** recogen respuestas explícitas de Aaron (2026-12-11). Lo marcado **Propuesta** está pendiente de revisión. Este documento define *qué* entra al MVP, no *cómo* se implementa: no fija tecnologías ni arquitectura (eso es la fase PLAN).

## 1. Objetivo del MVP

Responder cada mañana, en menos de 30 segundos, **"¿qué perfume de mi colección me pongo hoy y por qué?"**, y registrar qué usé y qué tal me fue, sobre un inventario con datos de calidad y procedencia.

El MVP valida tres hipótesis:

| # | Hipótesis | Se valida con |
|---|---|---|
| H-1 | Una recomendación con contexto predefinido y clima es lo bastante útil para usarla a diario | CE-1 (≥ 4 de cada 5 salidas) |
| H-2 | Las opciones predefinidas bastan para capturar el contexto sin fricción (supuesto S-1) | Tiempo de uso < 30 s; contextos que no encajan en las opciones, anotados en el registro |
| H-3 | Explicaciones generadas por plantillas, sin LLM, son suficientemente claras | Revisión de calidad de explicaciones tras 4 semanas de uso (ver §7) |

## 2. Alcance (Decisión aprobada)

| Incluido | Excluido del MVP (va a incrementos posteriores) |
|---|---|
| Inventario de la colección con ficha y procedencia de cada dato factual | Asesor de compras y valor marginal |
| Recomendación diaria explicada, con clima automático y rotación | Análisis de similitud, redundancia y diversidad |
| Registro de uso y satisfacción con retroalimentación simple | Asistente conversacional |
| Ontología núcleo v0 con validación SHACL | Razonamiento OWL e inferencias avanzadas |
| PWA instalable en el iPhone | App nativa SwiftUI y widget de iOS |
| Un solo usuario | Amigos o multiusuario |

### Exclusiones explícitas adicionales
- **Sin LLM** en el MVP. Si la evaluación de H-3 muestra explicaciones pobres, se evalúa un modelo pequeño mediante una actualización de esta spec y un ADR.
- **Sin fotografías** de perfumes. Se buscará después un catálogo de imágenes con licencia adecuada (P15).
- **Sin vestimenta** como factor de contexto.
- **Sin geolocalización:** la ciudad se configura manualmente (S-2).
- **Sin modelos de Machine Learning:** la retroalimentación es un ajuste determinista.
- **Sin importación automática** desde sitios de terceros.

## 3. Historias de usuario

### Inventario (incremento I1)
- **HU-01** Como usuario, quiero registrar un perfume con marca, nombre, concentración, volumen, precio y fecha de adquisición, para tener mi colección en un solo lugar.
- **HU-02** Como usuario, quiero capturar familia olfativa, acordes y notas (salida, corazón, fondo) eligiendo de un vocabulario controlado, para que los datos sean consistentes y comparables.
- **HU-03** Como usuario, quiero registrar la fuente de cada dato factual (origen, URL, licencia, fecha de consulta y nivel de confianza), para saber de dónde viene y si puedo confiar en él.
- **HU-04** Como usuario, quiero registrar mi experiencia personal (valoración, duración y proyección percibidas, contextos donde funciona) por separado de los datos publicados, para que prevalezca sobre el consenso cuando difieran.
- **HU-05** Como usuario, quiero marcar un perfume como activo, agotado o retirado, para que solo se recomienden los que tengo disponibles.
- **HU-06** Como usuario, quiero ver qué fichas están incompletas o sin fuente, para alcanzar CE-3.

### Recomendación diaria (incremento I2)
- **HU-07** Como usuario, quiero indicar el contexto de mi salida con opciones predefinidas, para recibir una recomendación en menos de 30 segundos.
- **HU-08** Como usuario, quiero poder indicar **dos ocasiones en secuencia** (por ejemplo, trabajo y después una cita), para que el perfume funcione en ambas.
- **HU-09** Como usuario, quiero que el clima del día (temperatura, humedad, condición) se obtenga automáticamente para mi ciudad.
- **HU-10** Como usuario, quiero recibir una recomendación principal y dos alternativas, cada una con su explicación, para decidir con información.
- **HU-11** Como usuario, quiero que las sugerencias tengan **variedad** y no sean siempre las mismas ante el mismo contexto, sin perder la capacidad de reproducirlas.
- **HU-12** Como usuario, quiero pedir "otra opción" si la recomendación no me convence.
- **HU-13** Como usuario, quiero ver la última recomendación y mi inventario aunque no tenga conexión.

### Registro y retroalimentación (incremento I3)
- **HU-14** Como usuario, quiero registrar con un toque qué perfume usé (el recomendado u otro), para llevar el historial.
- **HU-15** Como usuario, quiero calificar mi satisfacción con opciones predefinidas al final del día o al día siguiente.
- **HU-16** Como usuario, quiero que mi satisfacción influya en futuras recomendaciones para ese tipo de contexto.
- **HU-17** Como usuario, quiero saber qué perfumes llevo más de 4 semanas sin usar, para mejorar la rotación (CE-4).

## 4. Requerimientos funcionales

| ID | Requerimiento | HU | Incremento |
|---|---|---|---|
| MVP-INV-01 | Alta, edición y baja lógica de perfumes con los campos de HU-01 y HU-05 | 01, 05 | I1 |
| MVP-INV-02 | Familias, acordes y notas solo desde vocabulario controlado de la ontología v0; agregar un término nuevo es una acción explícita | 02 | I1 |
| MVP-INV-03 | Cada dato factual guarda fuente, URL opcional, licencia, fecha y confianza (alta, media, baja) | 03 | I1 |
| MVP-INV-04 | La experiencia personal se guarda como entidad separada del dato publicado y marcada como tal | 04 | I1 |
| MVP-INV-05 | Validación de calidad (SHACL) que reporta fichas incompletas o datos sin procedencia | 06 | I1 |
| MVP-REC-01 | Contexto con 3 preguntas: ocasión (trabajo, casual, cita, evento formal), espacio (cerrado, abierto, mixto), duración (< 4 h, 4 a 8 h, > 8 h) | 07 | I2 |
| MVP-REC-02 | Ocasión admite una segunda ocasión opcional en secuencia; el perfume debe ser adecuado para ambas y la duración cubre el día completo | 08 | I2 |
| MVP-REC-03 | Las opciones aparecen preseleccionadas con el contexto más probable (día de la semana y último uso) para que el caso típico requiera 1 toque | 07 | I2 |
| MVP-REC-04 | Clima obtenido automáticamente para la ciudad configurada; si falla, se recomienda sin clima y se indica en la explicación | 09 | I2 |
| MVP-REC-05 | Puntuación multicriterio determinista por perfume: adecuación a ocasión, espacio, duración y clima, experiencia personal y penalización por uso reciente | 10 | I2 |
| MVP-REC-06 | **Variedad reproducible:** entre los candidatos con puntuación cercana a la mejor se elige con aleatoriedad controlada por una semilla registrada; misma semilla, mismas entradas y misma versión producen el mismo resultado | 11 | I2 |
| MVP-REC-07 | Se muestran recomendación principal y hasta 2 alternativas, cada una con explicación generada por plantilla que lista los factores y su peso | 10 | I2 |
| MVP-REC-08 | "Otra opción" genera una nueva selección cambiando la semilla, sin repetir las ya mostradas ese día | 12 | I2 |
| MVP-REC-09 | Inventario (solo lectura) y última recomendación disponibles sin conexión | 13 | I2 |
| MVP-LOG-01 | Registro de uso de un toque, ligado a la recomendación y al contexto si existe | 14 | I3 |
| MVP-LOG-02 | Satisfacción con escala predefinida de 3 a 5 opciones, editable hasta 48 h después | 15 | I3 |
| MVP-LOG-03 | La satisfacción ajusta de forma determinista la puntuación del perfume para ese tipo de contexto; el ajuste es visible en la explicación | 16 | I3 |
| MVP-LOG-04 | Indicador de rotación: perfumes activos sin uso en más de **4 semanas** | 17 | I3 |

### Sobre la variedad (respuesta a la preocupación de "creatividad")
La propuesta separa **qué tan buena es una opción** (puntuación determinista y explicable) de **cuál se elige entre opciones parecidas** (aleatoriedad controlada). Así hay variedad real día a día, pero cada recomendación sigue siendo auditable: la semilla se guarda con la recomendación y permite reproducirla exactamente (P7). La explicación dice cuando un perfume se eligió entre varios candidatos casi empatados. Los parámetros concretos (umbral de cercanía, temperatura) se definen en PLAN y se ajustan con datos de uso.

## 5. Requerimientos no funcionales

| ID | Requerimiento |
|---|---|
| MVP-NFR-01 | Recomendación en < 30 s desde abrir la PWA; caso típico ≤ 3 toques (doble ocasión puede sumar 1) |
| MVP-NFR-02 | Acceso autenticado; ningún dato personal accesible sin sesión válida |
| MVP-NFR-03 | Todo el tráfico cifrado (HTTPS); ningún secreto en el cliente ni en el repositorio |
| MVP-NFR-04 | Datos personales mínimos: ciudad (no coordenadas precisas), inventario, uso y satisfacción. Ninguno se envía a terceros salvo la ciudad al servicio de clima |
| MVP-NFR-05 | Respaldo exportable de todos los datos del usuario |
| MVP-NFR-06 | Costo operativo ≤ 10 USD al mes; objetivo realista del MVP: cercano a 0 USD |
| MVP-NFR-07 | Componente de recomendación con pruebas automatizadas de reproducibilidad |
| MVP-NFR-08 | Validación de entradas en cliente y servidor |

## 6. Criterios de aceptación de alto nivel

Cada incremento se considera terminado cuando:

- **I1 (Inventario):** los 11 a 12 perfumes actuales están capturados; la validación SHACL no reporta errores bloqueantes; el 100 % de los datos factuales tiene fuente y licencia registradas.
- **I2 (Recomendación):** durante 2 semanas de uso real, la recomendación se obtiene en < 30 s; con la misma semilla y entradas el resultado es idéntico (prueba automatizada); ante el mismo contexto repetido varios días, no se recomienda siempre el mismo perfume; funciona sin conexión para inventario y última recomendación.
- **I3 (Registro):** el registro de uso toma ≤ 2 toques; la satisfacción modifica la puntuación y el cambio aparece en la explicación; el indicador de rotación lista correctamente los perfumes sin uso en 4 semanas.

Los criterios detallados y verificables de cada requerimiento se escriben en `acceptance.md` de cada funcionalidad durante su SPECIFY.

## 7. Evaluación de explicaciones (H-3)

Tras 4 semanas de uso del incremento I2, Aaron califica una muestra de explicaciones (claridad y utilidad). Si la calidad no es suficiente, se abre una spec para evaluar un modelo de lenguaje pequeño que **solo redacte** la explicación a partir de los factores calculados, sin aportar hechos (P7). El criterio exacto se define en `evaluation.md`.

## 8. Trazabilidad con los criterios de éxito

| Criterio de éxito | Cubierto en el MVP por |
|---|---|
| CE-1 Uso diario | MVP-REC-*, MVP-LOG-01 |
| CE-2 Evitar compra redundante | No cubierto (asesor de compras, incremento posterior) |
| CE-3 Conocer la colección | MVP-INV-* |
| CE-4 Rotación (N = 4 semanas) | MVP-REC-05, MVP-LOG-04 |
| CE-5 Costo ≤ 10 USD | MVP-NFR-06 |
| CE-6 Ontología y preguntas de competencia | Ontología v0 (solo las preguntas que el MVP necesita) |

## 9. Riesgos específicos del MVP

> **Estado vigente:** el estado actualizado de estos elementos se lleva en `docs/risks-and-decisions.md`. Esta tabla se conserva como registro de cuándo se identificaron.

| ID | Riesgo | Mitigación propuesta |
|---|---|---|
| R-MVP-1 | Capturar notas y acordes a mano de 12 perfumes toma más de lo previsto | Vocabulario controlado y fuentes oficiales de las marcas como referencia preferente |
| R-MVP-2 | Fuentes de datos con licencia incierta | Registrar licencia desde el día uno; preferir datos de la marca o observación propia |
| R-MVP-3 | Puntuación mal calibrada al inicio, por pocos datos de experiencia | Pesos iniciales configurables y explicaciones visibles para detectarlo pronto |
| R-MVP-4 | Doble ocasión incumple la meta de 3 toques | Preselección del contexto probable; medir tiempos reales |
| R-MVP-5 | Limitaciones de las PWA en iPhone (almacenamiento local, sin conexión) | Verificar en el spike técnico de la fase PLAN |
| R-MVP-6 | La ontología consume el tiempo del MVP | Limitarla a lo que exige el MVP; ampliar después |

## 10. Decisiones pendientes para la fase PLAN

> **Estado vigente:** el estado actualizado de estos elementos se lleva en `docs/risks-and-decisions.md`. Esta tabla se conserva como registro de cuándo se identificaron.

| ID | Decisión |
|---|---|
| DP-3 | Proveedor de hosting del backend (ya registrada en la visión) |
| DP-5 | Mecanismo de autenticación de la PWA (por ejemplo, passkeys con Face ID) |
| DP-6 | Almacenamiento de datos y de la ontología (relacional, triple store o híbrido) |
| DP-7 | Servicio de clima (candidato: Open-Meteo) |
| DP-8 | Parámetros de la variedad reproducible y pesos iniciales de la puntuación |
| DP-9 | Fuentes preferentes para datos factuales y su licencia |

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 0.1 | 2026-12-11 | Borrador inicial con las respuestas de Aaron a las preguntas de clarificación. |
| 1.0 | 2026-12-11 | Aprobado por Aaron. |
| 1.1 | 2026-12-11 | Notas que remiten a `risks-and-decisions.md` para el estado de riesgos y DP. Sin cambios de alcance. |
