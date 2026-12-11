# ADR-0004: Autenticación con passkeys y sesión en servidor

| Campo | Valor |
|---|---|
| Estado | **Aprobado** (Aaron, 2026-12-11) |
| Fecha | 2026-12-11 |
| Resuelve | DP-5 |

## Contexto
`spec.md` exige acceso con biometría, resistente a phishing y sin contraseñas (FND-AUTH-02), sin registro público (AUTH-01), sesión de hasta 30 días con revocación (AUTH-03, 04) y una recuperación que no sea más débil que el acceso normal (AUTH-05). Hay un solo usuario y un backend expuesto en internet (R-PRJ-3).

## Decisión
1. **Passkeys (WebAuthn)** como único factor de acceso: `userVerification: required` (Face ID), passkey detectable (`residentKey: required`), `attestation: none`, `rp_id` igual al host de producción. Verificación en el servidor con `py_webauthn`.
2. **Sesión en servidor:** token aleatorio de 256 bits en la cookie `__Host-session` (`Secure`, `HttpOnly`, `SameSite=Strict`); en la base solo su SHA-256; vencimiento absoluto de 30 días; revocable.
3. **Arranque:** token de un solo uso en Secret Manager; tras crear la cuenta, el endpoint queda inhabilitado de forma atómica y la versión del secreto se destruye.
4. **Recuperación:** 10 códigos aleatorios de un solo uso (al menos 80 bits de entropía cada uno), guardados con Argon2id y entregados una sola vez, para que Aaron los guarde fuera del teléfono. Además, una **segunda passkey** en la Mac. Usar un código permite registrar una passkey nueva y revoca todas las sesiones.
5. **Límite de intentos** en acceso, recuperación y arranque, y auditoría de todos los eventos.

## Alternativas consideradas
| Alternativa | Por qué no |
|---|---|
| Contraseña con TOTP | Phishing posible; contraseña que recordar; más fricción por la mañana |
| Enlace mágico por correo | Depende del correo y de un proveedor de envío; el correo pasa a ser el punto débil |
| Proveedor de identidad (Firebase Auth, Auth0, Google Sign-In) | Un tercero recibe datos de acceso (P2); más dependencias; el acceso queda atado a otra cuenta |
| Tokens JWT sin estado | No se pueden revocar de inmediato sin una lista de revocación, que equivale a una sesión en servidor |
| Proxy de identidad delante del servicio (IAP) | Exige cuenta de Google en cada acceso; peor experiencia en la PWA |

## Consecuencias
- **Positivas:** resistente a phishing por diseño; sin secretos compartidos en el servidor; las passkeys se sincronizan por el Llavero de iCloud, lo que reduce el riesgo de perder el acceso (R-PRJ-10).
- **Negativas:** la passkey queda ligada al dominio (ADR-0006). Hay reportes de fallos intermitentes de passkeys al abrir sitios desde la pantalla de inicio de iOS (S-I0-1).
- **Si el spike refuta S-I0-1:** se reabre DP-5. La alternativa preferida es abrir el acceso en Safari con una ventana de autenticación y volver a la PWA, conservando passkeys; la última opción es TOTP más códigos de recuperación.

## Referencias
[passkeys.dev: iOS](https://passkeys.dev/docs/reference/ios); [foro de Apple sobre passkeys desde la pantalla de inicio](https://developer.apple.com/forums/thread/815784); `plan.md` §4.2; `contracts/auth-api.yaml`.
