# ADR-0006: URL gratuita de Cloud Run hasta tener nombre de producto

| Campo | Valor |
|---|---|
| Estado | **Aprobado** (Aaron, 2026-12-11) |
| Fecha | 2026-12-11 |
| Resuelve | DP-15 |
| Enmienda | `spec.md` v1.1: C-13 y FND-OPS-07 |

## Contexto
Las passkeys quedan ligadas al dominio (`rp_id`), igual que el almacenamiento local de la PWA y las suscripciones push. La spec v1.0 pedía fijar el dominio definitivo antes del primer dato real de I1. Aaron aún no tiene nombre de producto ni marca, y comprar un dominio ahora podría obligar a cambiarlo después.

## Decisión
1. En I0 y mientras haya un solo usuario, producción usa la **URL gratuita de Cloud Run** (`*.run.app`), que es estable mientras exista el servicio.
2. El dominio propio se compra **cuando exista nombre de producto y siempre antes de compartir la app con otra persona**. Su compra requiere aprobación de Aaron (P12).
3. Desde I0 se documenta el **procedimiento de cambio de dominio** en `security.md`.

## Por qué cambiar de dominio es barato hoy
Con un solo usuario, los datos viven en el servidor y no se pierden. Cambiar de dominio implica: entrar en el dominio nuevo con un código de recuperación, registrar una passkey nueva, reinstalar la PWA, volver a suscribirse a push si se usa, regenerar los códigos y borrar las passkeys viejas. Se estima en menos de 15 minutos. Con varios usuarios, cada uno tendría que hacerlo; por eso el límite es compartir la app.

## Alternativas consideradas
| Alternativa | Por qué no ahora |
|---|---|
| Comprar un dominio ya (unos 10 a 12 USD al año) | Sin nombre de producto, es probable que haya que cambiarlo |
| Dominio personal neutral (por ejemplo, un subdominio del nombre de Aaron) | Válido, pero también tiene costo y no aporta mientras haya un solo usuario; queda como opción al decidir |
| Subdominio gratuito de terceros | Dependencia de un tercero sin garantías; puede desaparecer |

## Consecuencias
- **Positivas:** 0 USD; ninguna decisión de marca prematura.
- **Negativas:** la URL `run.app` es larga y poco memorable (irrelevante con la PWA instalada). El cambio futuro tiene el costo descrito arriba.
- **Cambio en la spec:** C-13 y FND-OPS-07 pasan a v1.1 con este criterio; AC-OPS-07 exige el ADR aprobado y el procedimiento de cambio documentado.

## Referencias
`spec.md` §3 y §6.3; ADR-0004.
