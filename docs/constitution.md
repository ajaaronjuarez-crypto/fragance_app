# Constitución del proyecto: Personal Fragrance Advisor

| Campo | Valor |
|---|---|
| Estado | **Aprobado v1.0** (2026-12-11) |
| Fase | 0 |
| Fecha | 2026-12-11 |

La constitución define los principios no negociables del proyecto. Toda especificación, plan, tarea, implementación y revisión debe respetarla. Si algo la contradice, gana la constitución hasta que se enmiende según §5.

## 1. Principios

Cada principio incluye una regla verificable para que sea auditable y no solo aspiracional.

| # | Principio | Significado | Regla verificable |
|---|---|---|---|
| P1 | **Security by Design** | La seguridad se diseña desde la especificación, no se agrega al final. | Cada `plan.md` tiene una sección de seguridad con referencia a OWASP MASVS o API Security Top 10 y al modelo de amenazas. |
| P2 | **Privacy by Design** | Todo dato personal o de comportamiento es sensible. Se recolecta el mínimo necesario. | Cada spec lista qué datos personales usa y por qué. Ningún dato personal sale a un tercero sin estar documentado en `security.md`. Ubicación solo a nivel ciudad. |
| P3 | **Data Quality First** | Los datos tienen procedencia, fecha y nivel de confianza. | Todo dato factual registra fuente, licencia y fecha. Se distinguen hechos, opiniones, experiencias personales, inferencias y predicciones. |
| P4 | **Simplicity First** | La solución más simple que cumpla el requerimiento. | Toda tecnología o componente nuevo requiere un ADR que justifique por qué una alternativa más simple no basta. |
| P5 | **Specification First** | Las especificaciones son la fuente de verdad. | No hay código sin `spec.md` y `plan.md` aprobados. Un requerimiento nuevo descubierto durante la implementación actualiza primero la spec. |
| P6 | **Explainable AI** | Cada recomendación se explica con factores concretos. | Toda recomendación expone los factores y pesos que la produjeron. |
| P7 | **Determinismo donde importa** | Los cálculos y decisiones cuantificables los hacen componentes deterministas; el LLM interpreta y explica. | Con las mismas entradas y la misma versión, el componente determinista produce el mismo resultado (prueba automatizada). El LLM nunca es fuente de hechos sobre perfumes. |
| P8 | **Human Oversight** | La IA no ejecuta acciones destructivas o irreversibles sin confirmación. | Las herramientas del LLM tienen una lista explícita de permisos; las de escritura o borrado requieren confirmación del usuario. |
| P9 | **Testability** | Lo que no se puede probar no se considera terminado. | Cada criterio de aceptación tiene al menos una prueba o verificación manual documentada. |
| P10 | **Traceability** | Requerimiento → tarea → código → prueba. | Cada requerimiento tiene un ID referenciado en `tasks.md`, en los commits o PR y en las pruebas. |
| P11 | **Modularity** | Componentes con responsabilidades claras y contratos explícitos. | Las interfaces entre app, backend, motor de recomendación, ontología y LLM se definen en `contracts/`. |
| P12 | **Cost Awareness** | Costo operativo mensual ≤ 10 USD mientras no se apruebe otro límite. | Ningún servicio de pago se contrata sin aprobación explícita. Las llamadas al LLM tienen límite de uso y alerta de gasto. |
| P13 | **Incremental Delivery** | Entregar valor usable en incrementos pequeños. | Cada incremento cabe en 2 a 4 semanas a unas 10 horas por semana y deja algo usable en el iPhone. |
| P14 | **Maintainability** | Un solo desarrollador debe poder entender y mantener el sistema. | Documentación actualizada en el mismo PR que el cambio; `project-status.md` refleja el estado real. |
| P15 | **Portabilidad futura** | No cerrar la puerta a amigos o a una comercialización futura, sin diseñar para ello ahora. | Los datos factuales solo provienen de fuentes cuya licencia permita su uso; los datos personales se modelan asociados a un usuario. |

## 2. Prioridad entre principios

Cuando dos principios entren en conflicto, se aplica este orden (aprobado):

1. Security by Design y Privacy by Design
2. Data Quality First
3. Simplicity First
4. Todos los demás, resueltos caso por caso con un ADR

Ejemplo: si una función útil exige enviar el historial completo de uso a un LLM externo, gana Privacy by Design. Se minimizan o anonimizan los datos aunque la solución sea menos simple.

## 3. Reglas del proceso (Spec-Driven Development)

1. Cada funcionalidad pasa por SPECIFY → CLARIFY → PLAN → TASKS → IMPLEMENT → VALIDATE → REVIEW.
2. **No se avanza de etapa sin aprobación explícita de Aaron.**
3. No se genera código durante SPECIFY ni CLARIFY.
4. Las decisiones arquitectónicas importantes se documentan como ADR en `docs/adr/`.
5. No se inventan resultados de pruebas; se reporta lo que realmente se ejecutó.
6. Se distingue siempre entre **propuesta**, **decisión aprobada** e **implementación**.
7. Ninguna decisión aprobada se modifica sin documentar el cambio y su motivo.

## 4. Flujo de aprobación de documentos (aprobado)

1. Claude comparte el borrador en el hilo del proyecto.
2. Aaron revisa y pide cambios o escribe "aprobado".
3. Tras la aprobación, Claude abre un PR en el repositorio `fragance_app`.
4. Aaron fusiona el PR. El repositorio es la fuente de verdad de los documentos aprobados.

## 5. Enmiendas

- La constitución solo cambia mediante un PR que modifique este archivo, con un ADR que explique el motivo.
- Cada enmienda incrementa la versión (v1.0 → v1.1 para ajustes, v2.0 para cambios de principios).
- Las enmiendas no son retroactivas: las specs ya aprobadas se revisan solo si la enmienda lo indica.

## 6. Convenciones

- Documentación y conversación en **español**; código, identificadores y nombres técnicos en **inglés**.
- Documentos en Markdown, versionados en Git.
- Referencias de seguridad: OWASP MASVS y OWASP API Security Top 10.
- Ningún secreto (claves de API, tokens) se almacena en la app móvil ni en el repositorio.
