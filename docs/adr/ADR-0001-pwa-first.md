# ADR-0001: PWA primero, app nativa después

| Campo | Valor |
|---|---|
| Estado | **Aprobado** (Aaron, 2026-12-11) |
| Fecha | 2026-12-11 |
| Resuelve | DP-1 |

## Contexto
El objetivo final es una app para iPhone con widget. Aaron no tiene cuenta de pago de Apple Developer: con un Apple ID gratuito, una app instalada desde Xcode caduca cada 7 días, y compartirla con amigos por TestFlight exige la cuenta de 99 USD al año. Además, Aaron tiene poca experiencia en desarrollo iOS (R-PRJ-8) y la hipótesis central (CE-1, uso diario) aún no está validada.

## Decisión
El MVP se entrega como **PWA instalable** en la pantalla de inicio del iPhone. La app nativa SwiftUI con widget se construye después, solo con CE-1 validado y DP-4 resuelta.

## Alternativas consideradas
| Alternativa | Por qué no ahora |
|---|---|
| App nativa SwiftUI desde el inicio | Reinstalación cada 7 días sin cuenta de pago; curva de aprendizaje alta antes de validar el uso |
| Pagar Apple Developer Program ya | 99 USD al año, casi el presupuesto de un mes completo, antes de saber si la app se usa a diario |
| App híbrida (Capacitor, React Native) | Mismo problema de firma y distribución que la nativa |

## Consecuencias
- **Positivas:** sin costo de distribución; un solo código para iPhone y Mac; despliegue inmediato.
- **Negativas:** sin widget; límites de iOS para PWA en almacenamiento, sin conexión y push (R-PRJ-6), que el spike de I0 mide.
- **Para después:** el backend expone una API con contrato (P11) que la app nativa reutilizará sin cambios.

## Referencias
`vision.md` §5 y §7; `risks-and-decisions.md` DP-1, DP-4, R-PRJ-6, R-PRJ-8.
