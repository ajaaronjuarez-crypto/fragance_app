# Especificación: I0 Fundaciones

| Campo | Valor |
|---|---|
| Estado | **Aprobado v1.1** (2026-12-11) |
| Incremento | I0 Fundaciones |
| Etapa SDD | SPECIFY + CLARIFY (aprobados) |
| Autor | Aaron, con asistencia de Claude |
| Fecha | 2026-12-11 |
| Depende de | `vision.md` v1.2, `constitution.md` v1.0, `mvp.md` v1.1, `risks-and-decisions.md` v1.0, `roadmap.md` v1.0 |
| Criterios de aceptación | `acceptance.md` (mismo directorio) |

> Lo marcado **Decisión aprobada** recoge respuestas explícitas de Aaron en el CLARIFY del 2026-12-11. Las **Propuestas** del borrador (DP-15, R-PRJ-10, S-I0-1 y FND-OPS-03) quedaron aprobadas con el documento. Esta spec define *qué* debe cumplir I0, no *cómo*: **no fija tecnologías, proveedores ni mecanismos concretos**. Eso se decide en PLAN con ADR.

## 1. Objetivo

Dejar lista la base técnica, de seguridad y de operación sobre la que se construyen I1 a I3, y probar en el iPhone lo que más riesgo tiene **antes** de construir funcionalidades (R-PRJ-6).

Al cerrar I0, Aaron abre desde la pantalla de inicio de su iPhone una PWA instalada, inicia sesión con la biometría del dispositivo y ve su inventario vacío, servido por un backend en la nube protegido, monitoreado en costo y respaldado.

### Por qué un incremento sin funcionalidades de perfumería
I0 no entrega valor de recomendación, pero reduce los riesgos de impacto alto que más tarde serían caros de corregir: backend expuesto (R-PRJ-3), pérdida de datos (R-PRJ-4), limitaciones de la PWA en iOS (R-PRJ-6) y la ligadura de la autenticación al dominio (§6, DP-15). Cumple P13 porque deja algo usable en el iPhone: la PWA instalada con acceso seguro.

## 2. Alcance

| Incluido | Excluido de I0 |
|---|---|
| PWA instalable con pantalla autenticada de inventario vacío | Alta, edición o consulta de perfumes (I1) |
| Autenticación de un solo usuario, sin contraseña, con recuperación | Registro público, multiusuario, invitación de amigos |
| Backend en la nube con un solo ambiente de producción | Ambiente de staging |
| Spike de capacidades de la PWA en iOS | Notificación matutina funcional (solo se documenta su viabilidad) |
| Línea base de seguridad del repositorio, CI y backend | Clima y su ADR (DP-7 pasa a PLAN de I2) |
| Respaldo automático configurado | Prueba de restauración con datos reales (criterio de salida de I1) |
| `architecture.md`, `security.md`, `threat-model.md`, `glossary.md` inicial y ADR | Clases de la ontología, vocabulario controlado o archivos TTL (I1) |
| Estimación y control del costo mensual | LLM de cualquier tipo |

## 3. Decisiones aprobadas en CLARIFY (2026-12-11)

| # | Tema | Decisión aprobada |
|---|---|---|
| C-1 | Directorio | `docs/specs/foundations/`; los incrementos siguientes usan `docs/specs/<funcionalidad>/` |
| C-2 | Entregable visible | Pantalla autenticada con estado vacío del inventario, cierre de sesión y versión de la app; sin altas ni ediciones |
| C-3 | Tamaño de I0 | Un solo I0. DP-7 (clima) se difiere a PLAN de I2. Si al terminar la semana 1 hay atraso, se recorta primero la notificación push |
| C-4 | Registro | Sin registro público; la única cuenta se crea con un procedimiento inicial de un solo uso; los datos se asocian a un usuario (P15) |
| C-5 | Acceso | Biometría del iPhone, resistente a phishing, sin contraseñas; sesión de hasta 30 días en el dispositivo; cierre de sesión inmediato |
| C-6 | Recuperación | Mecanismo documentado, probado una vez en I0 y no más débil que el acceso normal (por ejemplo, códigos guardados fuera del teléfono) |
| C-7 | Spike | Instalación, persistencia local, sin conexión y push. Bloquean la salida las tres primeras; la push solo exige resultado documentado |
| C-8 | Seguridad | Escaneo de secretos con bloqueo de push, alertas de dependencias, `main` protegida, CI mínima, HTTPS con cabeceras de seguridad, límite de intentos en autenticación y auditoría de accesos |
| C-9 | Privacidad operativa | Cero analítica o telemetría de terceros; logs sin datos personales, retenidos como máximo 30 días |
| C-10 | Ambientes | Local y producción en la nube, sin staging; solo se despliega lo fusionado en `main` |
| C-11 | Costo | Preferir servicios sin tarjeta; si alguno la exige, alerta o tope en 5 USD y aprobación de Aaron antes del alta |
| C-12 | Respaldo | En I0 se decide la estrategia (ADR DP-14) y se configura el respaldo automático; la restauración con datos reales se prueba en I1 |
| C-13 | Dominio | *(v1.1, ADR-0006)* Mientras haya un solo usuario se usa la URL gratuita del proveedor; el dominio propio se fija cuando exista nombre de producto y siempre antes de compartir la app con otra persona. El procedimiento de cambio de dominio se documenta desde I0. *(v1.0 decía: fijarlo antes de capturar datos reales en I1)* |

## 4. Historias de usuario

- **HU-I0-01** Como usuario, quiero instalar la app en la pantalla de inicio de mi iPhone y abrirla en un toque, para usarla como una app más.
- **HU-I0-02** Como usuario, quiero entrar con Face ID sin recordar contraseñas, para que el acceso no me quite tiempo por la mañana.
- **HU-I0-03** Como usuario, quiero que nadie más pueda crear una cuenta ni ver mis datos, aunque el backend esté en internet.
- **HU-I0-04** Como usuario, quiero recuperar el acceso si pierdo o cambio de iPhone, sin abrir una puerta más débil que el acceso normal.
- **HU-I0-05** Como usuario, quiero cerrar sesión y que el cierre surta efecto de inmediato.
- **HU-I0-06** Como usuario, quiero que la app abra aunque no tenga conexión, para confiar en que I2 podrá mostrar la última recomendación sin red.
- **HU-I0-07** Como desarrollador único, quiero que ningún secreto pueda llegar al repositorio y que las dependencias vulnerables me avisen, para cumplir CE-7 sin depender de mi memoria.
- **HU-I0-08** Como desarrollador único, quiero que solo se despliegue lo aprobado en `main`, para que producción siempre corresponda a un estado revisado.
- **HU-I0-09** Como responsable del presupuesto, quiero conocer el costo mensual estimado y recibir alerta antes de pasar el límite (CE-5).
- **HU-I0-10** Como usuario, quiero que mis datos se respalden automáticamente desde el primer día, para no perderlos (R-PRJ-4).
- **HU-I0-11** Como desarrollador único, quiero saber con evidencia qué puede y qué no puede hacer una PWA en mi iPhone, para no comprometer I2 con supuestos falsos.

## 5. Requerimientos funcionales

### 5.1 Autenticación y autorización

| ID | Requerimiento | HU | Origen |
|---|---|---|---|
| FND-AUTH-01 | No existe registro público. La única cuenta se crea con un procedimiento inicial de un solo uso que queda inhabilitado después de usarse | 03 | C-4 |
| FND-AUTH-02 | El acceso usa la biometría del dispositivo, es resistente a phishing y no usa contraseñas | 02 | C-5, DP-5 |
| FND-AUTH-03 | La sesión dura como máximo 30 días en el dispositivo; al vencer, se pide autenticación de nuevo. El servidor puede revocar cualquier sesión | 02 | C-5 |
| FND-AUTH-04 | El cierre de sesión invalida la sesión en el servidor de inmediato, no solo en el dispositivo | 05 | C-5 |
| FND-AUTH-05 | Existe un mecanismo de recuperación documentado y no más débil que el acceso normal. Usarlo permite registrar un dispositivo nuevo y revoca las sesiones activas. Cada credencial de recuperación es de un solo uso | 04 | C-6 |
| FND-AUTH-06 | Los intentos de autenticación y recuperación tienen un límite por intervalo; al excederlo se bloquean temporalmente y se registra el evento | 03 | C-8 |
| FND-AUTH-07 | Todo endpoint, salvo los de autenticación y la verificación de salud, exige sesión válida (denegación por defecto) | 03 | MVP-NFR-02 |
| FND-AUTH-08 | Todo dato personal se asocia a un identificador de usuario y el servidor verifica en cada acceso que el recurso pertenece a la sesión, aunque hoy exista un solo usuario | 03 | C-4, P15 |

### 5.2 Aplicación (PWA)

| ID | Requerimiento | HU | Origen |
|---|---|---|---|
| FND-APP-01 | La PWA se instala en la pantalla de inicio del iPhone y abre en modo de app (sin barra del navegador) | 01 | C-7 |
| FND-APP-02 | Tras iniciar sesión se muestra la pantalla de inventario con su estado vacío, la opción de cerrar sesión y la versión de la app | 01 | C-2 |
| FND-APP-03 | Sin sesión válida no se muestra ningún dato personal; la app lleva a la pantalla de acceso | 03 | MVP-NFR-02 |
| FND-APP-04 | La app abre sin conexión: muestra la pantalla de inventario con el último estado conocido y un indicador visible de "sin conexión". Ninguna escritura se acepta sin conexión en I0 | 06 | C-7, MVP-REC-09 |
| FND-APP-05 | Los datos guardados localmente persisten tras cerrar la app y reiniciar el teléfono; el spike documenta en qué condiciones iOS podría borrarlos | 06, 11 | C-7, R-PRJ-6 |
| FND-APP-06 | El spike documenta si la PWA instalada puede recibir una notificación push, con qué permisos y limitaciones. No bloquea la salida de I0 | 11 | C-7 |
| FND-APP-07 | La versión mostrada permite identificar el commit de `main` desplegado | 08 | P10 |
| FND-APP-08 | Los datos guardados en el dispositivo se eliminan al cerrar sesión | 05 | P2 |

## 6. Requerimientos no funcionales

### 6.1 Seguridad

| ID | Requerimiento | Origen |
|---|---|---|
| FND-SEC-01 | Todo el tráfico usa HTTPS; HTTP se redirige o rechaza; se envían cabeceras de seguridad (al menos política de seguridad de contenido, HSTS y protección contra incrustación) | C-8, MVP-NFR-03 |
| FND-SEC-02 | Ningún secreto en el repositorio ni en el cliente. El repositorio tiene escaneo de secretos con bloqueo de push activo | C-8, CE-7 |
| FND-SEC-03 | El repositorio tiene alertas de dependencias vulnerables activas | C-8 |
| FND-SEC-04 | `main` está protegida: solo cambia mediante PR y con la CI en verde | C-8, C-10 |
| FND-SEC-05 | Cada PR ejecuta una CI mínima con pruebas automatizadas y verificaciones estáticas | C-8, P9 |
| FND-SEC-06 | Toda entrada del cliente se valida en el servidor (tipo, longitud, formato) y se rechaza lo que no cumple | MVP-NFR-08 |
| FND-SEC-07 | Se registran en auditoría: creación de la cuenta inicial, registro de credenciales, accesos exitosos y fallidos, bloqueos, cierres de sesión y uso de la recuperación. Cada evento guarda fecha, tipo y resultado, sin datos personales más allá del identificador de usuario | C-8 |
| FND-SEC-08 | Los secretos del backend viven en el gestor de secretos del proveedor; cada credencial de servicio tiene el mínimo privilegio necesario | Constitución §6 |
| FND-SEC-09 | Los errores devueltos al cliente no exponen detalles internos (trazas, consultas, rutas) | OWASP API Top 10 |

### 6.2 Privacidad

| ID | Requerimiento | Origen |
|---|---|---|
| FND-PRV-01 | Ninguna analítica, telemetría ni script de terceros en la PWA ni en el backend | C-9 |
| FND-PRV-02 | Los logs de aplicación y de auditoría no contienen datos personales y se retienen como máximo 30 días | C-9 |

### 6.3 Operación y costo

| ID | Requerimiento | Origen |
|---|---|---|
| FND-OPS-01 | Existen dos ambientes: local y producción en la nube. No hay staging | C-10 |
| FND-OPS-02 | Solo se despliega a producción lo fusionado en `main` | C-10 |
| FND-OPS-03 | El backend expone una verificación de salud que no revela datos ni versiones de componentes | Aprobada en SPECIFY |
| FND-OPS-04 | Hay una estimación documentada del costo mensual ≤ 10 USD para el MVP completo; se registra el costo real de cada mes desde I0 | C-11, CE-5 |
| FND-OPS-05 | Se prefieren servicios sin tarjeta registrada. Si alguno la exige, se configura alerta o tope de gasto en 5 USD y Aaron aprueba antes del alta | C-11, P12 |
| FND-OPS-06 | El respaldo automático de la base de datos está configurado según el ADR de DP-14, con destino, frecuencia, retención y cifrado definidos | C-12 |
| FND-OPS-07 | El dominio de producción está decidido en un ADR (DP-15) y existe un procedimiento documentado para cambiarlo sin perder datos. El dominio propio se fija antes de compartir la app con otra persona; cambiarlo después de eso exige una spec y un ADR | C-13, DP-15 |

### 6.4 Documentación

| ID | Requerimiento | Origen |
|---|---|---|
| FND-DOC-01 | `architecture.md` describe componentes, flujos de datos y límites de confianza | Roadmap |
| FND-DOC-02 | `threat-model.md` contiene un modelo de amenazas proporcional (activos, actores, límites de confianza, amenazas con mitigación y estado), aprobado por Aaron | Roadmap, CE-7 |
| FND-DOC-03 | `security.md` mapea los controles de I0 contra OWASP MASVS y API Security Top 10 y lista qué datos personales salen a terceros (P2) | P1, P2 |
| FND-DOC-04 | `glossary.md` inicial con los términos usados en los documentos aprobados | Roadmap |
| FND-DOC-05 | ADR aprobados para DP-1 (PWA primero), DP-3 (hosting), DP-5 (autenticación), DP-6 (almacenamiento de datos y ontología), DP-14 (respaldo) y DP-15 (dominio) | Roadmap, C-3, C-13 |
| FND-DOC-06 | Informe del spike en `docs/specs/foundations/spike-pwa-ios.md` con resultado de cada capacidad (FND-APP-01, 04, 05, 06), dispositivo, versión de iOS y fecha | C-7 |
| FND-DOC-07 | Procedimiento de recuperación de acceso documentado | C-6 |
| FND-DOC-08 | `project-status.md` y `risks-and-decisions.md` actualizados al cerrar I0 | P14 |

## 7. Datos personales que usa I0 (P2)

| Dato | Para qué | Dónde vive | Sale a terceros |
|---|---|---|---|
| Identificador de usuario | Asociar datos y sesiones (FND-AUTH-08) | Backend | No |
| Credencial pública de acceso y metadatos del dispositivo registrado | Autenticación | Backend | No |
| Credenciales de recuperación (solo en forma no reversible en el servidor) | Recuperación | Backend; el original lo guarda Aaron fuera del teléfono | No |
| Eventos de auditoría | Seguridad | Backend, 30 días | No |
| Dirección IP en logs del proveedor | Límite de intentos y diagnóstico | Proveedor de hosting | Sí, implícito en el hosting: se documenta en `security.md` |

No se usan ciudad, inventario, uso ni satisfacción en I0.

## 8. Reglas de negocio

- **RN-I0-01** Solo puede existir una cuenta mientras no se apruebe una spec de multiusuario.
- **RN-I0-02** Una credencial de recuperación usada no puede volver a usarse.
- **RN-I0-03** Ningún servicio de pago se da de alta sin aprobación explícita de Aaron (P12).
- **RN-I0-04** Ninguna tecnología, proveedor o mecanismo se adopta sin ADR aprobado (P4).

## 9. Cambios que esta spec hace en documentos aprobados

Se aplican en el mismo PR, con motivo documentado:

| Documento | Cambio | Motivo |
|---|---|---|
| `risks-and-decisions.md` | DP-7 pasa a "PLAN de I2"; nueva **DP-15** "Dominio definitivo de producción", se resuelve en PLAN de I0; nuevo riesgo **R-PRJ-10** (ver §10) | C-3, C-13 |
| `roadmap.md` | I0 lista ADR de DP-1, DP-3, DP-5, DP-6, DP-14 y DP-15; DP-7 pasa a I2 | C-3, C-13 |
| `project-status.md` | Etapa actual: SPECIFY de I0 aprobado; siguiente paso: PLAN de I0 | P14 |

## 10. Riesgos, supuestos y decisiones afectadas

| ID | Elemento | Tratamiento en I0 |
|---|---|---|
| R-PRJ-3 | Backend expuesto | FND-AUTH-*, FND-SEC-*, `threat-model.md` |
| R-PRJ-4 | Pérdida de datos | FND-OPS-06; restauración en I1 |
| R-PRJ-5 | Cambios en capas gratuitas | ADR de DP-3 y DP-6 con alternativa de salida |
| R-PRJ-6 | Limitaciones de la PWA en iOS | Spike (FND-DOC-06) |
| **R-PRJ-10 (nuevo)** | Pérdida de acceso: si se pierde el iPhone y la recuperación falla, Aaron queda fuera de sus datos | Prob. Baja, impacto Alto. Mitigación: FND-AUTH-05 probado en I0 y respaldo exportable (MVP-NFR-05) |
| **S-I0-1 (nuevo)** | El acceso biométrico sin contraseña funciona en una PWA instalada en iOS sin cuenta de Apple Developer | Se valida en el spike; si se refuta, se reabre DP-5 |

## 11. Trazabilidad con el criterio de salida del roadmap

| Criterio de salida de I0 (`roadmap.md`) | Requerimientos |
|---|---|
| PWA instalada en el iPhone con inicio de sesión funcional sobre el backend en la nube | FND-APP-01 a 03, FND-AUTH-01 a 08, FND-OPS-01, 02 |
| ADR aprobados | FND-DOC-05 |
| Escaneo de secretos activo en el repositorio | FND-SEC-02 |
| Modelo de amenazas inicial aprobado | FND-DOC-02 |
| Costo mensual estimado ≤ 10 USD | FND-OPS-04 |

Criterios agregados en este CLARIFY: spike documentado (FND-DOC-06), sin conexión y persistencia (FND-APP-04, 05), recuperación probada (FND-AUTH-05), respaldo configurado (FND-OPS-06) y dominio decidido con procedimiento de cambio (FND-OPS-07).

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 0.1 | 2026-12-11 | Borrador con las 12 respuestas de CLARIFY de Aaron y la observación del dominio. |
| 1.0 | 2026-12-11 | Aprobado por Aaron. |
| 1.1 | 2026-12-11 | Enmienda en PLAN (ADR-0006): C-13 y FND-OPS-07 permiten la URL gratuita mientras haya un solo usuario. Motivo: Aaron aún no tiene nombre de producto y, con un solo usuario, cambiar de dominio no pierde datos. |
