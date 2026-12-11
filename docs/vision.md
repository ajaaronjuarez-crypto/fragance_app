# Visión del producto: Personal Fragrance Advisor

| Campo | Valor |
|---|---|
| Estado | **Aprobado v1.2** (2026-12-11) |
| Fase | 0 (SPECIFY: visión) |
| Autor | Aaron, con asistencia de Claude |
| Fecha | 2026-12-11 |

> Este documento distingue entre **decisiones aprobadas** (respuestas explícitas de Aaron) y **propuestas** (marcadas como tales). Ninguna decisión tecnológica está cerrada.

## 1. Declaración de visión

Un asesor personal de perfumería para iPhone que me dice, en menos de 30 segundos, qué perfume de mi colección usar hoy y por qué; que me ayuda a conocer a fondo lo que tengo; y que me protege de compras redundantes, apoyándose en conocimiento verificable, en mi propia experiencia y en cálculos reproducibles, no en opiniones inventadas por una IA.

## 2. Problemas que resuelve (en orden de prioridad)

1. **No saber qué ponerme cada mañana.** La decisión depende de clima, ocasión, duración y rotación, y hoy se toma por intuición.
2. **No conocer bien mi colección.** Notas, acordes, familias, rendimiento real y similitudes entre perfumes no están organizados en ningún lugar.
3. **Comprar perfumes redundantes.** Sin una vista de qué cubre ya la colección, es fácil comprar algo que no aporta valor marginal.

## 3. Usuario objetivo

- **Usuario primario:** Aaron. Colección actual de 11 a 12 perfumes reunida en 18 meses; ritmo objetivo de compra de **máximo un perfume cada 6 meses**.
- **Contexto de uso:** pasa la mayor parte del tiempo en casa; la recomendación importa sobre todo **al salir**.
- **Usuarios secundarios (futuro cercano):** amigos que prueben versiones tempranas.
- **Horizonte largo:** evaluar viabilidad comercial. No es un objetivo de diseño actual, pero **las decisiones no deben cerrarle la puerta** (ver §7).

## 4. Propuesta de valor

| Para | Que | El producto | A diferencia de |
|---|---|---|---|
| Un aficionado con una colección pequeña pero creciente | Quiere decidir rápido y comprar mejor | Recomienda con base en contexto real, explica cada sugerencia y cuantifica el valor marginal de una compra | Apps y foros genéricos que muestran opiniones de terceros, sin conocer mi colección ni mi experiencia |

## 5. Experiencia objetivo

- **Recomendación diaria:** en menos de 30 segundos y un máximo de 3 toques, con contexto elegido mediante **opciones predefinidas** (ocasión, vestimenta, espacio abierto o cerrado, duración requerida). El clima se obtiene automáticamente.
- **Cliente del MVP: web app instalable (PWA)** en el iPhone, con notificación matutina de "tu perfume de hoy" y acceso en un toque desde la pantalla de inicio.
- **App nativa SwiftUI con widget de iOS** en un incremento posterior, cuando el uso diario (CE-1) esté validado y justifique la cuota de Apple Developer.
- **Registro diario ligero:** qué usé, en qué contexto y qué tan satisfecho quedé, con opciones predefinidas y no con texto libre.
- **Funcionamiento sin conexión** al menos para inventario y última recomendación.
- **Asistente conversacional:** deseable, **no prioritario**. Llega después de que las recomendaciones deterministas funcionen.

## 6. Criterios de éxito (a 6 meses del primer uso real)

| # | Criterio | Cómo se mide |
|---|---|---|
| CE-1 | Uso la recomendación diaria al menos 4 de cada 5 días que salgo de casa | Registros de uso de la app |
| CE-2 | Evito al menos una compra redundante, o confirmo con datos que una compra sí aporta valor | Decisión documentada con el análisis del asesor de compras |
| CE-3 | Conozco mi colección: inventario completo con notas, acordes, familias y procedencia de cada dato | 100 % de los perfumes con ficha completa y fuente registrada |
| CE-4 | La rotación mejora: ningún perfume queda sin usar más de N semanas sin que yo lo decida | Indicador de rotación (N se define en la especificación) |
| CE-5 | Costo operativo mensual ≤ 10 USD | Facturación de proveedores |
| CE-6 | Aprendizaje: la ontología responde sus preguntas de competencia y queda documentada como pieza de portafolio | Pruebas de preguntas de competencia en verde |
| CE-7 | Seguridad: ningún secreto en el repositorio, modelo de amenazas revisado en cada incremento y ningún hallazgo alto abierto de OWASP MASVS o API Security Top 10 al cerrar un incremento | Escaneo de secretos activo y sin alertas; sección de seguridad en el REVIEW de cada incremento (ver `roadmap.md` §4) |

## 7. Restricciones y supuestos

### Decisiones aprobadas (respuestas de Aaron)
- Presupuesto inicial máximo de **10 USD al mes** entre LLM y hosting.
- Backend y LLM **en la nube**; la Mac no actúa como servidor.
- **Todos los datos de la persona y de su comportamiento son sensibles** (fotos, precios, horarios, uso, ubicación, preferencias).
- La experiencia personal se almacena por separado de los datos publicados y **tiene prioridad** en las recomendaciones cuando se contradicen.
- Datos factuales de perfumes: **captura manual asistida con procedencia registrada**; ninguna fuente externa se usa sin verificar su licencia.
- Dedicación aproximada: **10 horas por semana**, un solo desarrollador.

### Supuestos (a validar)
- S-1: Las opciones predefinidas bastan para capturar el contexto diario sin fricción.
- S-2: Ubicación a nivel ciudad es suficiente para el clima; no se requiere ubicación precisa.
- S-3: Un catálogo de 11 a 20 perfumes es manejable con captura manual.

### Restricciones y riesgos conocidos
- **Sin cuenta Apple Developer de pago.** Con un Apple ID gratuito, la app instalada desde Xcode debe reinstalarse cada 7 días y algunas capacidades pueden no estar disponibles. Debe verificarse si el widget (que necesita compartir datos con la app mediante App Group) funciona en este esquema. **Compartir con amigos vía TestFlight requiere la cuenta de pago (99 USD al año)**, lo que entra en tensión con el presupuesto. Es una decisión pendiente.
- **Comercialización futura:** si algún día se comercializa, los datos factuales deben tener licencia que lo permita. Por eso la procedencia y la licencia de cada dato se registran desde el día uno.
- **Privacidad frente a LLM en la nube:** enviar datos personales a un proveedor externo exige minimización de datos y revisión de sus políticas de retención.

## 8. Alcance de la visión

### Dentro (a lo largo del roadmap, no todo en el MVP)
Gestión de colección, recomendación diaria explicada, widget, registro de uso y satisfacción, análisis de colección (similitud, redundancia, diversidad), asesor de compras con valor marginal, ontología como modelo de conocimiento central y asistente conversacional.

### Fuera (explícitamente)
- Red social, reseñas públicas o funciones comunitarias.
- Compras dentro de la app, afiliación o comercio electrónico.
- Scraping de sitios cuyos términos lo prohíban.
- Ubicación precisa o rastreo continuo.
- Apple Watch y Siri en las primeras versiones (pueden reevaluarse).
- Soporte multiusuario completo (la arquitectura no debe impedirlo, pero no se diseña para ello todavía).

## 9. Principios de producto

1. **La rapidez manda en la mañana:** si recomendar toma más de 30 segundos, se rediseña.
2. **Cada recomendación se explica** con factores verificables.
3. **La IA no inventa hechos:** lo factual viene de datos con procedencia; el LLM interpreta y explica.
4. **"No compres" es una respuesta válida** del asesor de compras.
5. **Mi experiencia vale más que el consenso** cuando se contradicen.

## 10. Decisiones pendientes derivadas de esta visión

> **Estado vigente:** el estado actualizado de estos elementos se lleva en `docs/risks-and-decisions.md`. Esta tabla se conserva como registro de cuándo se identificaron.

| ID | Decisión | Opciones | Cuándo |
|---|---|---|---|
| DP-1 | ~~Distribución de la app~~ **Resuelta 2026-12-11:** PWA primero, nativo después. Se formaliza como ADR en la fase PLAN. | — | — |
| DP-2 | Proveedor de LLM en la nube y política de datos | Se evaluará con costo, retención de datos y calidad | Fase PLAN del asistente |
| DP-3 | Proveedor de hosting del backend | Opciones gratuitas o de bajo costo | Fase PLAN del MVP |
| DP-4 | Viabilidad del widget sin cuenta de pago | Spike técnico, o pagar Apple Developer Program al pasar a la app nativa | Antes del incremento de app nativa |

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 1.0 | 2026-12-11 | Versión aprobada inicial. |
| 1.1 | 2026-12-11 | Aaron decide PWA primero y app nativa con widget después (resuelve DP-1). |
| 1.2 | 2026-12-11 | Se agrega CE-7 (seguridad), aprobado al cierre de la Fase 0; el estado de las DP pasa a `risks-and-decisions.md`. |
