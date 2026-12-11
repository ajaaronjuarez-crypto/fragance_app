# Glosario

| Campo | Valor |
|---|---|
| Estado | **Aprobado v1.0** (2026-12-11) |
| Alcance | Términos de los documentos aprobados hasta el PLAN de I0; se amplía en cada incremento |
| Fecha | 2026-12-11 |

> Los términos técnicos se mantienen en inglés cuando así se usan en el código. Si un término cambia de significado, se actualiza aquí en el mismo PR.

## 1. Dominio de perfumería

| Término | Definición |
|---|---|
| Acorde | Impresión olfativa que resulta de combinar varias notas (por ejemplo, "amaderado", "ambarado"). |
| Concentración | Proporción de aceites aromáticos del producto: extrait, eau de parfum, eau de toilette, eau de cologne. |
| Duración percibida | Tiempo que Aaron percibe el perfume sobre la piel. Es experiencia personal (`EXP`); su escala se define en DP-11. |
| Familia olfativa | Clasificación general de un perfume (por ejemplo, cítrica, amaderada, oriental). En el MVP tiene un solo nivel de agrupación. |
| Nota | Ingrediente u olor identificable. Se clasifica por pirámide: salida, corazón y fondo. |
| Proyección | Distancia a la que otros perciben el perfume. Es experiencia personal cuando la registra Aaron. |
| Rotación | Uso equilibrado de la colección; el MVP mide perfumes activos sin uso en más de 4 semanas (CE-4). |

## 2. Conocimiento y ontología

| Término | Definición |
|---|---|
| Ontología | Modelo formal de entidades, relaciones, restricciones y reglas del dominio. En el MVP es la ontología núcleo v0, sin razonamiento OWL. |
| Pregunta de competencia (CQ) | Pregunta que la ontología debe poder responder; cada CQ del MVP se convierte en prueba automatizada (CE-6). |
| Tipo de conocimiento | Clasificación de cada dato: `HV-PUB` (hecho verificable publicado), `HV-USR` (hecho registrado por el usuario), `OPI` (opinión de terceros), `EXP` (experiencia personal), `INF` (inferencia por regla versionada) y `PRE` (predicción). Además, `META` para metadatos de procedencia. |
| Procedencia | Fuente, URL, licencia, fecha de consulta y confianza de un dato factual. |
| Hueco de conocimiento | Falta de experiencia personal y de regla aplicable para un factor; la explicación lo declara. |
| Vocabulario controlado | Lista cerrada de familias, acordes y notas; agregar un término es una acción explícita (MVP-INV-02). |
| RDF | Modelo de datos de grafos de tripletas (sujeto, predicado, objeto) del W3C. |
| Turtle | Sintaxis de texto para escribir RDF; formato de los archivos de `ontology/`. |
| OWL | Lenguaje de ontologías del W3C con razonamiento lógico; fuera del MVP. |
| SHACL | Lenguaje del W3C para validar que un grafo RDF cumple restricciones (por ejemplo, fichas completas). |
| SPARQL | Lenguaje de consulta para grafos RDF; se usa para probar las CQ. |
| Proyección RDF | Grafo en memoria construido desde Postgres para validar o consultar (ADR-0003). |

## 3. Recomendación

| Término | Definición |
|---|---|
| Contexto | Entradas predefinidas de la recomendación: ocasión (una o dos en secuencia), espacio, duración y clima. |
| Puntuación multicriterio | Cálculo determinista de adecuación de cada perfume al contexto (MVP-REC-05). |
| Variedad reproducible | Elección con aleatoriedad controlada por una semilla registrada entre candidatos casi empatados (MVP-REC-06). |
| Semilla | Número que fija la aleatoriedad; con la misma semilla, entradas y versión, el resultado es idéntico (P7). |
| Explicación por plantilla | Texto generado sin LLM que lista los factores y pesos de una recomendación (H-3). |

## 4. Proceso

| Término | Definición |
|---|---|
| SDD | Spec-Driven Development: SPECIFY → CLARIFY → PLAN → TASKS → IMPLEMENT → VALIDATE → REVIEW, con aprobación de Aaron entre etapas. |
| ADR | Architecture Decision Record: documento que registra una decisión, sus alternativas y consecuencias (`docs/adr/`). |
| DP | Decisión pendiente, registrada en `risks-and-decisions.md`. |
| CE | Criterio de éxito del proyecto (`vision.md` §6). |
| Incremento | Etapa del roadmap que entrega algo usable en el iPhone (I0 a I3 en el MVP). |
| Spike | Experimento acotado para reducir incertidumbre técnica; su resultado se documenta. |
| Criterio de aceptación (AC) | Condición verificable de un requerimiento, con método de verificación (`acceptance.md`). |

## 5. Plataforma y seguridad

| Término | Definición |
|---|---|
| PWA | Progressive Web App: aplicación web instalable en la pantalla de inicio, con funcionamiento sin conexión. |
| Service worker | Script del navegador que intercepta peticiones y sirve la caché sin conexión. |
| IndexedDB | Base de datos local del navegador; guarda el último estado conocido. |
| Web Push | Estándar para enviar notificaciones a una PWA; en iOS requiere la PWA instalada. |
| VAPID | Par de llaves que identifica al servidor que envía notificaciones Web Push. |
| Passkey | Credencial de WebAuthn guardada en el dispositivo (y sincronizada por el Llavero de iCloud) que se desbloquea con Face ID; resistente a phishing. |
| WebAuthn | Estándar del W3C para autenticación con llaves públicas; base de las passkeys. |
| `rp_id` | Identificador de la parte que confía en WebAuthn; es el dominio al que queda ligada la passkey. |
| Ceremonia | Intercambio de reto y respuesta de WebAuthn para registrar o usar una passkey. |
| Token de arranque | Secreto de un solo uso que permite crear la única cuenta (FND-AUTH-01). |
| Código de recuperación | Código de un solo uso que permite registrar una passkey nueva si se pierde el acceso. |
| Sesión | Acceso autenticado representado por una cookie con token opaco; vence a los 30 días o al cerrarla. |
| CSP | Content Security Policy: cabecera que limita de dónde puede cargar código y recursos la PWA. |
| HSTS | Cabecera que obliga al navegador a usar siempre HTTPS. |
| CSRF | Ataque que hace que el navegador envíe una petición con la sesión del usuario sin su intención. |
| XSS | Inyección de código que se ejecuta en la PWA. |
| STRIDE | Clasificación de amenazas: suplantación, manipulación, repudio, divulgación, denegación de servicio y elevación de privilegios. |
| Límite de confianza | Frontera donde cambia el nivel de confianza en los datos o el código (`architecture.md` §5). |
| WIF | Workload Identity Federation: GitHub Actions obtiene credenciales temporales de GCP por OIDC, sin llaves guardadas. |
| `age` | Herramienta de cifrado de archivos con llave pública; cifra los respaldos. |
| Argon2id | Función de hash lenta para guardar códigos de recuperación. |
| Escala a cero | Cloud Run apaga las instancias sin tráfico; la siguiente petición sufre un arranque en frío. |
| MASVS | OWASP Mobile Application Security Verification Standard. |
| API Security Top 10 | Lista de OWASP de los riesgos más frecuentes en APIs (edición 2023). |

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 0.1 | 2026-12-11 | Borrador inicial (PLAN de I0). |
| 1.0 | 2026-12-11 | Aprobado por Aaron. |
