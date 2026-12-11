# Criterios de aceptación: I0 Fundaciones

| Campo | Valor |
|---|---|
| Estado | **Aprobado v1.2** (2026-12-11) |
| Spec | `spec.md` v1.1 (mismo directorio) |
| Fecha | 2026-12-11 |

> Cada criterio tiene un método de verificación (P9): **Auto** (prueba automatizada en la CI), **Manual** (verificación en el iPhone o en la consola del proveedor, con evidencia anotada en el REVIEW) o **Doc** (documento aprobado por Aaron). Los nombres concretos de pruebas se asignan en `tasks.md` durante TASKS. Ningún criterio se marca como cumplido sin evidencia real (constitución §3.5).

## 1. Autenticación y autorización

| ID | Requerimiento | Criterio (dado / cuando / entonces) | Verificación |
|---|---|---|---|
| AC-AUTH-01a | FND-AUTH-01 | Dado que la cuenta inicial ya existe, cuando se intenta repetir el procedimiento inicial, entonces se rechaza y queda un evento de auditoría | Auto |
| AC-AUTH-01b | FND-AUTH-01 | No existe ningún endpoint ni pantalla de registro público | Auto + Manual |
| AC-AUTH-02 | FND-AUTH-02 | Dado el iPhone registrado, cuando Aaron abre la PWA sin sesión, entonces entra solo con Face ID, sin escribir contraseña | Manual |
| AC-AUTH-03a | FND-AUTH-03 | Una sesión con más de 30 días es rechazada por el servidor | Auto |
| AC-AUTH-03b | FND-AUTH-03 | Una sesión revocada en el servidor es rechazada en la siguiente petición | Auto |
| AC-AUTH-04 | FND-AUTH-04 | Después de cerrar sesión, reutilizar el identificador de la sesión anterior devuelve "no autorizado" | Auto |
| AC-AUTH-05a | FND-AUTH-05 | El procedimiento de recuperación se ejecuta una vez de punta a punta (simulando pérdida del dispositivo) y Aaron recupera el acceso; la fecha y el resultado se anotan | Manual |
| AC-AUTH-05b | FND-AUTH-05 | Una credencial de recuperación ya usada es rechazada | Auto |
| AC-AUTH-05c | FND-AUTH-05 | Tras usar la recuperación, las sesiones previas quedan revocadas | Auto |
| AC-AUTH-06 | FND-AUTH-06 | Al exceder el límite de intentos fallidos, las peticiones siguientes se rechazan durante el bloqueo y se registra el evento | Auto |
| AC-AUTH-07 | FND-AUTH-07 | Una prueba recorre todos los endpoints registrados y confirma que, sin sesión, todos salvo los de autenticación y salud responden "no autorizado" | Auto |
| AC-AUTH-08 | FND-AUTH-08 | Con dos usuarios de prueba, el usuario A no puede leer ni modificar recursos del usuario B | Auto |

## 2. Aplicación (PWA) y spike

| ID | Requerimiento | Criterio | Verificación |
|---|---|---|---|
| AC-APP-01 | FND-APP-01 | La PWA se agrega a la pantalla de inicio del iPhone 16 Pro Max y abre sin barra del navegador | Manual (spike) |
| AC-APP-02 | FND-APP-02 | Tras iniciar sesión se ven el estado vacío del inventario, la opción de cerrar sesión y la versión | Manual + Auto |
| AC-APP-03 | FND-APP-03 | Sin sesión, la app muestra solo la pantalla de acceso y no hace peticiones que devuelvan datos personales | Auto |
| AC-APP-04 | FND-APP-04 | En modo avión, la PWA instalada abre, muestra la pantalla de inventario con el último estado conocido y el indicador "sin conexión"; un intento de escritura se rechaza con mensaje claro | Manual (spike) |
| AC-APP-05 | FND-APP-05 | Un dato de prueba guardado localmente sigue presente tras cerrar la app, tras reiniciar el iPhone y tras 7 días sin abrirla; el informe del spike indica el resultado de cada caso | Manual (spike) |
| AC-APP-06 | FND-APP-06 | El informe del spike indica si se recibió una notificación push en la PWA instalada, con permisos requeridos y limitaciones. No bloquea | Doc |
| AC-APP-07 | FND-APP-07 | La versión visible coincide con el commit desplegado de `main` | Manual |
| AC-APP-08 | FND-APP-08 | Tras cerrar sesión, el almacenamiento local de la app no contiene datos de la sesión anterior | Auto o Manual |

## 3. Seguridad y privacidad

| ID | Requerimiento | Criterio | Verificación |
|---|---|---|---|
| AC-SEC-01a | FND-SEC-01 | Una petición HTTP a producción se redirige a HTTPS o se rechaza | Manual |
| AC-SEC-01b | FND-SEC-01 | Las respuestas incluyen política de seguridad de contenido, HSTS y protección contra incrustación | Auto |
| AC-SEC-02a | FND-SEC-02 | El escaneo de secretos y el bloqueo de push aparecen activos en la configuración del repositorio, sin alertas abiertas | Manual |
| AC-SEC-02b | FND-SEC-02 | Un push de prueba con un secreto ficticio en un formato reconocido es bloqueado | Manual |
| AC-SEC-03 | FND-SEC-03 | Las alertas de dependencias están activas, sin alertas altas o críticas abiertas al cerrar I0 | Manual |
| AC-SEC-04 | FND-SEC-04 | Un push directo a `main` es rechazado; un PR con la CI en rojo no puede fusionarse | Manual |
| AC-SEC-05 | FND-SEC-05 | Cada PR de I0 muestra la ejecución de la CI | Manual |
| AC-SEC-06 | FND-SEC-06 | Entradas inválidas (tipo, longitud, formato) en los endpoints de autenticación se rechazan con error de validación | Auto |
| AC-SEC-07 | FND-SEC-07 | Cada tipo de evento listado genera un registro de auditoría con fecha, tipo y resultado, y sin datos personales más allá del identificador | Auto |
| AC-SEC-08 | FND-SEC-08 | `security.md` lista cada credencial de servicio, dónde vive y sus permisos; ninguna tiene permisos de administración que no necesite | Doc |
| AC-SEC-09 | FND-SEC-09 | Un error forzado en el servidor devuelve un mensaje genérico sin traza | Auto |
| AC-PRV-01 | FND-PRV-01 | La PWA cargada en el navegador no hace peticiones a dominios distintos de los documentados en `security.md` | Manual |
| AC-PRV-02 | FND-PRV-02 | La retención de logs configurada es ≤ 30 días; una revisión de una muestra de logs no encuentra datos personales | Manual |

## 4. Operación y costo

| ID | Requerimiento | Criterio | Verificación |
|---|---|---|---|
| AC-OPS-01 | FND-OPS-01 | `architecture.md` documenta los dos ambientes y cómo levantar el local | Doc |
| AC-OPS-02 | FND-OPS-02 | El despliegue a producción solo se dispara desde `main`; no hay ruta documentada ni configurada para desplegar otra rama | Manual |
| AC-OPS-03 | FND-OPS-03 | La verificación de salud responde sin sesión y sin revelar datos ni versiones de componentes | Auto |
| AC-OPS-04 | FND-OPS-04 | Existe una estimación del costo mensual del MVP ≤ 10 USD, con supuestos, y el registro del costo real a la fecha de cierre de I0. El costo del primer mes completo se registra en el REVIEW de I1 | Doc |
| AC-OPS-05 | FND-OPS-05 | Para cada proveedor con tarjeta registrada hay alerta o tope de 5 USD configurado y la aprobación de Aaron anotada | Manual |
| AC-OPS-06 | FND-OPS-06 | La consola del proveedor muestra al menos un respaldo automático exitoso con la frecuencia y retención del ADR de DP-14 | Manual |
| AC-OPS-07 | FND-OPS-07 | El ADR de DP-15 está aprobado, producción responde en el dominio que decide y el procedimiento de cambio de dominio está en `security.md` | Doc + Manual |

## 5. Documentación

| ID | Requerimiento | Criterio | Verificación |
|---|---|---|---|
| AC-DOC-01 | FND-DOC-01 | `architecture.md` aprobado, con diagrama de componentes y límites de confianza | Doc |
| AC-DOC-02 | FND-DOC-02 | `threat-model.md` aprobado, sin amenazas altas sin mitigación o aceptación explícita | Doc |
| AC-DOC-03 | FND-DOC-03 | `security.md` aprobado, con mapeo a MASVS y API Top 10 y lista de datos que salen a terceros | Doc |
| AC-DOC-04 | FND-DOC-04 | `glossary.md` aprobado | Doc |
| AC-DOC-05 | FND-DOC-05 | Seis ADR aprobados en `docs/adr/` (DP-1, DP-3, DP-5, DP-6, DP-14, DP-15) y marcados como resueltos en `risks-and-decisions.md` | Doc |
| AC-DOC-06 | FND-DOC-06 | `spike-pwa-ios.md` con resultado (funciona, funciona con limitaciones, no funciona) de cada capacidad, dispositivo, versión de iOS y fecha | Doc |
| AC-DOC-07 | FND-DOC-07 | Procedimiento de recuperación documentado y referenciado en `security.md` | Doc |
| AC-DOC-08 | FND-DOC-08 | `project-status.md` y `risks-and-decisions.md` reflejan el cierre de I0 | Doc |

## 6. Criterio de salida de I0

I0 se cierra cuando, con evidencia en el REVIEW:

1. Todos los criterios de §1 a §5 están cumplidos, **excepto AC-APP-06**, que solo exige el resultado documentado (puede ser "no funciona").
2. AC-APP-01, AC-APP-04 y AC-APP-05 tienen resultado "funciona" o "funciona con limitaciones aceptadas por Aaron". Un "no funciona" en cualquiera de ellos abre una DP y bloquea el inicio de I1 hasta resolverla.
3. CE-7 se cumple: escaneo de secretos sin alertas y ningún hallazgo alto abierto de MASVS o API Top 10.
4. Aaron aprueba el REVIEW de I0.

## Historial de cambios

| Versión | Fecha | Cambio |
|---|---|---|
| 0.1 | 2026-12-11 | Borrador inicial. |
| 1.0 | 2026-12-11 | Aprobado por Aaron. |
| 1.1 | 2026-12-11 | AC-OPS-07 alineado con la enmienda de `spec.md` v1.1 (ADR-0006). |
| 1.2 | 2026-12-11 | AC-OPS-04: costo real a la fecha de cierre de I0; el mes completo pasa al REVIEW de I1 (I0 dura menos de un mes). Aprobado por Aaron en TASKS. |
