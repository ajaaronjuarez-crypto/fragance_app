# Modelo de amenazas

| Campo | Valor |
|---|---|
| Estado | **Aprobado v1.0** (2026-12-11) |
| Alcance | I0 Fundaciones |
| Método | STRIDE por límite de confianza, proporcional a un sistema de un solo usuario |
| Fecha | 2026-12-11 |
| Revisión | Obligatoria en el REVIEW de cada incremento (CE-7) y al agregar un servicio externo |

> Este documento es público, igual que el repositorio. Describe amenazas y controles de diseño. Un hallazgo de severidad alta **sin mitigar** no se detalla aquí: se registra en privado (aviso de seguridad privado de GitHub o nota fuera del repositorio) hasta corregirse, y después se resume en este archivo.

## 1. Activos

| ID | Activo | Por qué importa |
|---|---|---|
| A-1 | Datos personales y de comportamiento (desde I1: inventario, precios, uso, horarios, ciudad) | Todos son sensibles (P2) |
| A-2 | Sesiones y credenciales de acceso (passkeys registradas, códigos de recuperación, token de arranque) | Dan acceso a A-1 |
| A-3 | Secretos de infraestructura (cadenas de conexión, llave VAPID, sal del hash de IP) | Dan acceso directo a la base o suplantan el servicio |
| A-4 | Respaldos y llave privada de `age` | Copia completa de A-1 |
| A-5 | Cadena de suministro: repositorio, workflows, dependencias, imagen | Quien la controle controla producción |
| A-6 | Presupuesto (cuenta de GCP con tarjeta) | CE-5 y P12 |
| A-7 | Disponibilidad del acceso para Aaron | Sin acceso no hay app (R-PRJ-10) |

## 2. Actores de amenaza

| ID | Actor | Capacidad supuesta |
|---|---|---|
| T-1 | Atacante oportunista en internet | Escaneo automatizado, fuerza bruta, explotación de configuraciones débiles |
| T-2 | Atacante que lee el repositorio público | Conoce la arquitectura, abre PR y forks, busca secretos en el historial |
| T-3 | Persona con acceso físico al iPhone | Teléfono bloqueado o, en el peor caso, desbloqueado |
| T-4 | Dependencia o acción de terceros comprometida | Código malicioso en el build o la CI |
| T-5 | Proveedor (GCP, Neon, GitHub) | Acceso a datos en reposo; fallas o cambios de condiciones |
| T-6 | Error propio de Aaron | Borrado, mala configuración, pérdida de llaves |

## 3. Amenazas y mitigaciones

Severidad: **Alta, Media o Baja** (probabilidad por impacto, como en `risks-and-decisions.md`). Estado: Diseñada (en el plan), Implementada, Verificada (con evidencia en el REVIEW) o Aceptada.

### TB-1: Internet → Cloud Run

| ID | STRIDE | Amenaza | Sev. | Mitigación | Req. | Estado |
|---|---|---|---|---|---|---|
| TM-01 | S | Alguien crea una cuenta propia | Alta | Sin registro público; arranque de un solo uso, atómico, con token secreto; 404 posterior | FND-AUTH-01 | Diseñada |
| TM-02 | S | Fuerza bruta sobre acceso, recuperación o arranque | Media | Passkeys (sin secreto que adivinar); códigos de ≥ 80 bits con Argon2id; límite de intentos por IP y global | FND-AUTH-02, 05, 06 | Diseñada |
| TM-03 | S | Phishing de credenciales | Media | Passkeys ligadas al dominio: no se pueden usar en un sitio falso | FND-AUTH-02 | Diseñada |
| TM-04 | S | Robo y reuso de la cookie de sesión | Media | `__Host-`, `Secure`, `HttpOnly`, `SameSite=Strict`; vencimiento de 30 días; revocación en servidor; CSP estricta contra XSS | FND-AUTH-03, 04, FND-SEC-01 | Diseñada |
| TM-05 | T | CSRF sobre operaciones con sesión | Media | `SameSite=Strict` y verificación del encabezado `Origin` | FND-SEC-01 | Diseñada |
| TM-06 | T | XSS que ejecuta código en la PWA | Media | CSP sin `unsafe-inline` en scripts; Svelte escapa por defecto; sin HTML de usuario en I0 | FND-SEC-01 | Diseñada |
| TM-07 | T | Repetición de una respuesta de WebAuthn | Baja | Reto de un solo uso con vencimiento de 5 minutos; verificación de origen y `rp_id` | FND-AUTH-02 | Diseñada |
| TM-08 | I | Endpoint olvidado sin autenticación (API5) | Alta | Denegación por defecto en `/api/v1`; prueba que recorre todas las rutas | FND-AUTH-07 | Diseñada |
| TM-09 | I | Acceso a recursos de otro usuario (API1) | Baja hoy, Alta con amigos | Filtro por `user_id` en la capa de datos; prueba con dos usuarios | FND-AUTH-08 | Diseñada |
| TM-10 | I | Mensajes de error que revelan internos | Baja | Manejador global con error genérico | FND-SEC-09 | Diseñada |
| TM-11 | I | Enumeración del estado del arranque | Baja | La misma respuesta 404 para "no existe" y "ya consumido" | FND-AUTH-01 | Diseñada |
| TM-12 | D | Inundación de peticiones que agota la capa gratuita o eleva el costo (API4) | Media | Máximo 1 instancia; tamaño máximo de cuerpo; límite de intentos; alerta de presupuesto en 5 USD | FND-OPS-05 | Diseñada |
| TM-13 | D | Bloqueo deliberado del acceso de Aaron mediante el límite global | Baja | El bloqueo dura 15 minutos y se audita; parámetros ajustables por variable de entorno | FND-AUTH-06 | Aceptada |
| TM-14 | R | No poder reconstruir qué pasó en un incidente | Media | Auditoría de eventos de acceso con tipo, resultado y fecha | FND-SEC-07 | Diseñada |
| TM-15 | E | Regenerar códigos o agregar passkeys con una sesión robada | Media | Exigen acceso con passkey en los últimos 5 minutos | FND-AUTH-05 | Diseñada |

### TB-2: Dispositivo → PWA

| ID | STRIDE | Amenaza | Sev. | Mitigación | Req. | Estado |
|---|---|---|---|---|---|---|
| TM-16 | I | Con el teléfono desbloqueado, alguien ve los datos guardados sin conexión | Media | Dependemos del bloqueo con Face ID de iOS; los datos se borran al cerrar sesión; sin conexión no se valida la sesión con el servidor | FND-APP-04, 08 | **Aceptada** (riesgo residual) |
| TM-17 | I | Datos de la sesión anterior quedan en el dispositivo | Baja | Borrado de IndexedDB y cachés de API al cerrar sesión | FND-APP-08 | Diseñada |
| TM-18 | D | iOS borra el almacenamiento local | Media | No es fuente de verdad: los datos viven en el servidor; el spike mide la persistencia | FND-APP-05 | Diseñada |

### TB-3: Cloud Run → Neon

| ID | STRIDE | Amenaza | Sev. | Mitigación | Req. | Estado |
|---|---|---|---|---|---|---|
| TM-19 | I | Fuga de la cadena de conexión | Alta | Solo en Secret Manager; rol `app_rw` sin DDL; ningún log la imprime; escaneo de secretos | FND-SEC-02, 08 | Diseñada |
| TM-20 | T | Inyección SQL | Media | Consultas parametrizadas de SQLAlchemy; sin SQL construido con texto | FND-SEC-06 | Diseñada |
| TM-21 | I | Intercepción del tráfico entre proveedores | Baja | TLS obligatorio (`sslmode=verify-full`) | FND-SEC-01 | Diseñada |

### TB-4: GitHub Actions → GCP (cadena de suministro)

| ID | STRIDE | Amenaza | Sev. | Mitigación | Req. | Estado |
|---|---|---|---|---|---|---|
| TM-22 | E | Un PR desde un fork ejecuta código con credenciales de GCP | Alta | La federación de identidad solo acepta el repositorio y `refs/heads/main`; los workflows de PR no tienen permisos de despliegue; sin `pull_request_target` | FND-SEC-04, 08 | Diseñada |
| TM-23 | I | Secreto subido por error al repositorio | Alta | Escaneo con bloqueo de push de GitHub; `gitleaks` en la CI; la CI no tiene secretos de GitHub | FND-SEC-02 | Diseñada |
| TM-24 | T | Dependencia o acción comprometida | Media | Lockfiles; acciones fijadas por SHA; Dependabot; `pip-audit` y `npm audit`; CodeQL | FND-SEC-03 | Diseñada |
| TM-25 | T | Cambio en `main` sin revisión | Media | Ruleset: solo por PR, CI en verde, sin push forzado | FND-SEC-04 | Diseñada |
| TM-26 | I | Datos o secretos en los logs públicos de Actions | Media | Ningún paso imprime secretos; respaldos fuera de artefactos | FND-PRV-02 | Diseñada |

### Respaldo, presupuesto y operación

| ID | STRIDE | Amenaza | Sev. | Mitigación | Req. | Estado |
|---|---|---|---|---|---|---|
| TM-27 | I | Lectura de un respaldo por el proveedor o por un atacante con acceso al bucket | Media | Cifrado con `age`; la llave privada nunca toca la nube | FND-OPS-06 | Diseñada |
| TM-28 | D | Borrado de respaldos con la cuenta de respaldo comprometida | Media | `gh-backup` no puede borrar; retención por política del bucket | FND-OPS-06 | Diseñada |
| TM-29 | D | Pérdida de la llave privada de `age` | Media | Dos copias fuera de línea; se verifican en la prueba de restauración de I1 | FND-OPS-06 | Diseñada |
| TM-30 | D | Aaron pierde el acceso (iPhone perdido y recuperación fallida) | Media | Passkey sincronizada en iCloud; segunda passkey en la Mac; códigos fuera del teléfono; prueba en I0 | FND-AUTH-05 | Diseñada (R-PRJ-10) |
| TM-31 | D | Gasto inesperado en GCP | Baja | Máximo 1 instancia; alerta en 5 USD; sin servicios de pago por capacidad. La alerta no detiene el gasto | FND-OPS-05 | Diseñada |
| TM-32 | I | El proveedor de logs guarda la IP de cada petición | Baja | Documentado en `security.md` §4; retención de 30 días | FND-PRV-02 | **Aceptada** |

## 4. Riesgos aceptados

| ID | Por qué se acepta | Se revisa |
|---|---|---|
| TM-13 | Un bloqueo de 15 minutos es tolerable para un solo usuario; quitar el límite global debilita TM-02 | REVIEW de I0 |
| TM-16 | Bloquear la vista sin conexión anula FND-APP-04; el iPhone ya exige Face ID para desbloquearse | Al compartir con amigos |
| TM-32 | Inherente a cualquier hosting; no hay alternativa gratuita sin ese registro | Anual |

## 5. Fuera del alcance de I0
- Amenazas del LLM (inyección de prompt, abuso de herramientas): se modelan en el PLAN del asistente (DP-2).
- Servicio de clima: PLAN de I2 (DP-7).
- Multiusuario: se reevalúan TM-09 y TM-16 antes de compartir la app.

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 0.1 | 2026-12-11 | Borrador inicial (PLAN de I0). |
| 1.0 | 2026-12-11 | Aprobado por Aaron. |
