# ADR-0003: Postgres como fuente de verdad y ontología en RDF versionado

| Campo | Valor |
|---|---|
| Estado | **Aprobado** (Aaron, 2026-12-11) |
| Fecha | 2026-12-11 |
| Resuelve | DP-6 |

## Contexto
La app necesita escrituras transaccionales pequeñas y rápidas (sesiones, códigos de un solo uso, inventario, registro de uso) con integridad garantizada. La ontología es un componente central (CE-6): vocabulario controlado, validación SHACL y preguntas de competencia que deben ser pruebas automatizadas. El MVP no usa razonamiento OWL. El volumen es mínimo (unos 12 perfumes y cientos de registros).

## Decisión
Esquema **híbrido**:
1. **Neon Postgres** (capa gratuita, `us-east-1`) es la **fuente de verdad** de todos los datos de la app.
2. La **ontología** (clases, propiedades, vocabulario controlado y formas SHACL) vive como archivos **Turtle versionados** en `ontology/`, revisados por PR.
3. Cuando se necesita (validación de calidad, preguntas de competencia), el backend **proyecta** los datos del usuario a un grafo RDFLib **en memoria** y lo valida con pySHACL o lo consulta con SPARQL.
4. Sin triple store en el MVP.

En I0 solo se crea el esquema de autenticación; la ontología empieza en I1.

## Alternativas consideradas
| Alternativa | Por qué no |
|---|---|
| Firestore (capa gratuita de GCP) | NoSQL propietario: difícil salir (R-PRJ-5); sin SQL para análisis; los datos son relacionales |
| Cloud SQL | Sin capa gratuita; la instancia mínima consume casi todo el presupuesto |
| BigQuery | Analítico, no transaccional: latencia de segundos por consulta, restricciones de llaves no aplicadas, cuotas en modificaciones pequeñas |
| Postgres en VM propia | Parches, respaldos y endurecimiento a cargo de Aaron |
| Triple store (Fuseki, GraphDB) o Neo4j | Otro servicio que operar y pagar, sin valor a esta escala; se reevalúa si las consultas de análisis lo justifican |
| SQLite en Cloud Run | El disco del contenedor es efímero; la replicación externa agrega complejidad |

## Consecuencias
- **Positivas:** integridad transaccional; SQL estándar y portable; la ontología queda versionada y revisable como código; las CQ se prueban con SPARQL real.
- **Negativas:** dos representaciones (relacional y RDF) que deben mantenerse alineadas: el mapeo se prueba en la CI desde I1. Un segundo proveedor (Neon) con su propia credencial, guardada en Secret Manager.
- **Límites de Neon gratuito:** 1 GB, 100 CU-hora al mes, suspensión tras 5 minutos sin uso e historial de restauración de 6 horas, que no sustituye el respaldo (ADR-0005).

## Referencias
[Plan gratuito de Neon](https://neon.com/docs/introduction/free-plan); `ontology/competency-questions.md`; `mvp.md` §2.
