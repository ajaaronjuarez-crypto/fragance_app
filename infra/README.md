# Infraestructura (runbooks de I0)

Pasos que Aaron ejecuta con sus cuentas, en este orden. Cada runbook termina con **"Qué reportar"**: esa salida es la evidencia de los criterios de aceptación.

| Orden | Runbook | Tareas | Dónde se ejecuta | Tiempo |
|---|---|---|---|---|
| 1 | [setup-github.md](setup-github.md) | T-I0-01, T-I0-06 | Terminal de la Mac (`gh`) o interfaz web de GitHub | ~45 min |
| 2 | [setup-gcp.md](setup-gcp.md) | T-I0-07 | Cloud Shell (navegador) | ~2 h |
| 3 | [setup-neon.md](setup-neon.md) | T-I0-08 | Consola de Neon y Cloud Shell | ~30 min |
| 4 | [deploy-first.md](deploy-first.md) | T-I0-09 | GitHub Actions y Cloud Shell | ~20 min |
| 5 | [spike-pwa-ios.md](../docs/specs/foundations/spike-pwa-ios.md) | T-I0-10 | iPhone | ~30 min + 7 días de espera |

Reglas comunes:

- Ningún comando imprime ni guarda en disco un secreto. Si una salida muestra algo que parece una contraseña o token, no la pegues: avisa.
- Si algún paso ofrece un servicio de pago o pide tarjeta fuera de lo aprobado (GCP, ADR-0002), detente y avisa.
- Los runbooks se pueden repetir: si un recurso ya existe, el error `ALREADY_EXISTS` se puede ignorar.

| Carpeta | Contenido |
|---|---|
| `github/` | Ruleset de `main` y generador del token ficticio para probar el bloqueo de push |
| `gcp/` | Plantilla de variables, política de limpieza de Artifact Registry y ciclo de vida del bucket |
| `neon/` | SQL de roles y scripts `create-roles.sh` y `verify-roles.sh` |
