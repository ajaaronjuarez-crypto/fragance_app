# ADR-0005: Respaldo diario cifrado en Cloud Storage

| Campo | Valor |
|---|---|
| Estado | **Aprobado** (Aaron, 2026-12-11) |
| Fecha | 2026-12-11 |
| Resuelve | DP-14 |

## Contexto
La pérdida de datos (R-PRJ-4) tiene impacto alto. Neon gratuito solo permite restaurar las últimas 6 horas y un snapshot manual. Todos los datos personales son sensibles (P2), así que un respaldo no debe ser legible por el proveedor de almacenamiento ni por GitHub. La prueba de restauración con datos reales es criterio de salida de I1 (C-12).

## Decisión
| Parámetro | Valor |
|---|---|
| Frecuencia | Diaria, más una ejecución manual a demanda |
| Mecanismo | Workflow programado de GitHub Actions: `pg_dump` con el rol de solo lectura `app_backup` |
| Cifrado | `age` con la **llave pública** en el repositorio; la **llave privada** fuera de línea con Aaron (gestor de contraseñas y copia impresa) |
| Destino | Bucket de Cloud Storage en `us-east1`, acceso uniforme, sin acceso público |
| Retención | 30 días por política de ciclo de vida; la cuenta `gh-backup` puede crear objetos pero no borrarlos |
| Credenciales | Workload Identity Federation desde `main`; sin llaves de larga duración |
| Verificación | El workflow falla si el dump está vacío o no se puede descifrar su encabezado; la falla llega por notificación de GitHub |
| Restauración | Procedimiento en `security.md`; probado con datos reales al cierre de I1 |

## Alternativas consideradas
| Alternativa | Por qué no |
|---|---|
| Solo el historial de Neon | 6 horas no cubren errores descubiertos días después ni la falla del proveedor |
| Artefactos de GitHub Actions | En un repositorio público, los artefactos los puede descargar cualquier usuario con sesión en GitHub; retención limitada |
| Cloud Scheduler con un Cloud Run Job | Funciona, pero agrega recursos de GCP sin ventaja sobre Actions |
| Cifrado solo del lado del proveedor | El proveedor podría leer los datos; no cumple P2 |

## Consecuencias
- **Positivas:** respaldo fuera del proveedor de la base (protege de la falla de Neon); cifrado de extremo a extremo; costo de 0 USD dentro de la capa gratuita de Cloud Storage.
- **Negativas:** si se pierde la llave privada de `age`, los respaldos son irrecuperables: el procedimiento exige dos copias fuera de línea. Los workflows programados de GitHub pueden retrasarse o desactivarse tras 60 días sin actividad en el repositorio: el REVIEW de cada incremento verifica la fecha del último respaldo.
- La exportación de datos para el usuario (MVP-NFR-05) es otro requerimiento y se diseña en I1.

## Referencias
[Plan gratuito de Neon](https://neon.com/docs/introduction/free-plan); `plan.md` §5; `risks-and-decisions.md` R-PRJ-4.
