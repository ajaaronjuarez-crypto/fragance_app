# Runbook: configuración de seguridad de GitHub (T-I0-01 y T-I0-06)

| Campo | Valor |
|---|---|
| Tareas | T-I0-01 (controles de seguridad), T-I0-06 (ruleset de `main`) |
| Requerimientos | FND-SEC-02, FND-SEC-03, FND-SEC-04 |
| Criterios | AC-SEC-02a, AC-SEC-02b, AC-SEC-03, AC-SEC-04 |
| Quién | Aaron (Claude no tiene permiso para cambiar la configuración del repositorio) |
| Tiempo | ~45 minutos |
| Costo | 0 USD (repositorio público) |

> Los comandos usan la CLI de GitHub (`gh`) en la Terminal de tu Mac. Cada paso indica también dónde está la opción en la interfaz web, por si prefieres hacerlo con clics. Al final hay una sección **"Qué reportar"**: pega esa salida en el hilo y Claude la anota como evidencia.

## 0. Preparación (una sola vez)

La Terminal de macOS usa `zsh`, que por defecto no acepta comentarios (`# ...`) al final de un comando pegado. Ejecuta esto primero en cada ventana nueva:

```bash
setopt interactivecomments
```

```bash
brew install gh          # si no lo tienes
gh auth login            # GitHub.com → HTTPS → navegador
gh auth status           # debe mostrar tu usuario ajaaronjuarez-crypto

# Copia local del repositorio (fuera de OneDrive/iCloud: la sincronización corrompe .git)
mkdir -p ~/dev && cd ~/dev
gh repo clone ajaaronjuarez-crypto/fragance_app   # si ya existe: cd fragance_app && git pull
cd ~/dev/fragance_app
export REPO=ajaaronjuarez-crypto/fragance_app
```

Todos los comandos siguientes se ejecutan dentro de `~/dev/fragance_app`. Si abres otra ventana de la Terminal, repite las dos últimas líneas.

## 1. Escaneo de secretos, bloqueo de push y Dependabot (T-I0-01)

Interfaz: **Settings → Advanced Security** (o *Code security*).

```bash
# Alertas de vulnerabilidades de Dependabot (debe ir antes de las actualizaciones de seguridad)
gh api -X PUT "repos/$REPO/vulnerability-alerts"

# Escaneo de secretos, bloqueo de push y actualizaciones de seguridad de Dependabot
gh api -X PATCH "repos/$REPO" --input - <<'JSON'
{
  "security_and_analysis": {
    "secret_scanning": { "status": "enabled" },
    "secret_scanning_push_protection": { "status": "enabled" },
    "dependabot_security_updates": { "status": "enabled" }
  }
}
JSON
```

Las actualizaciones de versión semanales las define `.github/dependabot.yml`, que llega con este PR.

## 2. CodeQL con la configuración por defecto (T-I0-01)

Interfaz: **Settings → Advanced Security → Code scanning → CodeQL analysis → Set up → Default**.

```bash
gh api -X PATCH "repos/$REPO/code-scanning/default-setup" \
  -f state=configured -f query_suite=default
```

La primera ejecución tarda unos minutos y aparece en la pestaña **Actions**.

## 3. Permisos de GitHub Actions (T-I0-01)

Interfaz: **Settings → Actions → General**.

```bash
# GITHUB_TOKEN de solo lectura por defecto; Actions no puede aprobar PR
gh api -X PUT "repos/$REPO/actions/permissions/workflow" \
  -f default_workflow_permissions=read -F can_approve_pull_request_reviews=false

# Workflows de PR de forks: requieren tu aprobación para cualquier colaborador externo
gh api -X PUT "repos/$REPO/actions/permissions/fork-pr-contributor-approval" \
  -f approval_policy=all_external_contributors

# Exigir que toda acción de terceros esté fijada por SHA
gh api -X PUT "repos/$REPO/actions/permissions" \
  -F enabled=true -f allowed_actions=all -F sha_pinning_required=true
```

Si el último comando responde que `sha_pinning_required` no es un parámetro válido, repítelo sin esa opción y avísalo en el reporte: la CI ya fija todas las acciones por SHA.

## 4. Ruleset de `main` (T-I0-06)

Hazlo **después** de que el PR 1 esté fusionado (ya lo está), porque el ruleset exige los 4 checks de la CI.

Qué impone `infra/github/ruleset-main.json`:

| Regla | Efecto |
|---|---|
| `pull_request` | Todo cambio a `main` entra por PR; 0 aprobaciones requeridas (eres el único desarrollador y GitHub no deja aprobar tu propio PR); los comentarios de revisión deben resolverse |
| `required_status_checks` | Los 4 jobs de `ci.yml` deben estar en verde |
| `required_linear_history` + fusión `squash` | Historial lineal: **a partir de ahora, los PR se fusionan con "Squash and merge"** |
| `non_fast_forward`, `deletion` | Sin push forzado ni borrado de `main` |
| Sin `bypass_actors` | Ni siquiera tú como administrador puedes saltarte las reglas sin editar el ruleset (queda registrado) |

```bash
cd ~/dev/fragance_app && git pull       # para tener el archivo JSON
gh api -X POST "repos/$REPO/rulesets" --input infra/github/ruleset-main.json --jq '.id,.enforcement'
```

Interfaz equivalente: **Settings → Rules → Rulesets → New branch ruleset** con las mismas reglas.

## 5. Verificación

### 5.1 Controles activos (AC-SEC-02a, AC-SEC-03)

```bash
gh api "repos/$REPO" --jq '.security_and_analysis'
gh api "repos/$REPO/vulnerability-alerts" -i 2>&1 | head -1      # esperado: HTTP/2.0 204
gh api "repos/$REPO/code-scanning/default-setup" --jq '.state'   # esperado: configured
gh api "repos/$REPO/actions/permissions/workflow"
gh api "repos/$REPO/actions/permissions/fork-pr-contributor-approval"
gh api "repos/$REPO/rulesets" --jq '.[] | {name, enforcement}'
```

Esperado: `secret_scanning`, `secret_scanning_push_protection` y `dependabot_security_updates` en `enabled`; `default_workflow_permissions: read`; `approval_policy: all_external_contributors`; ruleset `protect-main` en `active`.

### 5.2 Bloqueo de push con un secreto ficticio (AC-SEC-02b)

El token lo genera `infra/github/fake_github_token.py`: tiene el formato de un token de GitHub (con su checksum) pero es aleatorio, nunca fue emitido y no da acceso a nada. Nunca llega a `main`.

```bash
cd ~/dev/fragance_app
git switch -c test/push-protection
echo "token = $(python3 infra/github/fake_github_token.py)" > push-protection-test.txt
git add push-protection-test.txt && git commit -m "test: push protection (must be blocked)"
git push origin test/push-protection 2>&1 | tee /tmp/push-protection.txt | head -20
```

Esperado: el push **falla** con `GH013: Repository rule violations` o `Push cannot contain secrets`. **No** uses el enlace para permitir el secreto. Si el push **no** se bloquea, borra la rama remota con `git push origin --delete test/push-protection` (el token es ficticio, no hay riesgo) y repórtalo: el criterio queda pendiente y Claude ajusta la prueba. Después limpia:

```bash
git switch main && git branch -D test/push-protection && rm -f /tmp/push-protection.txt
```

### 5.3 Push directo a `main` rechazado (AC-SEC-04)

```bash
git switch main && git pull
git commit --allow-empty -m "test: direct push to main (must be rejected)"
git push origin main 2>&1 | head -10
git reset --hard origin/main   # descarta el commit de prueba local
```

Esperado: el push falla con `GH013: Repository rule violations` y menciona que los cambios deben hacerse por PR.

## 6. Qué reportar en el hilo

1. La salida de los comandos de §5.1.
2. Las primeras líneas del rechazo de §5.2 y de §5.3 (no contienen nada sensible: el token de prueba aparece redactado o es ficticio).
3. Cualquier comando que haya fallado, con su mensaje.

## 7. Reversión

Cada control se desactiva en la misma pantalla de **Settings** o repitiendo el comando con `disabled`. El ruleset se puede pasar a `"enforcement": "disabled"` en **Settings → Rules** si alguna vez bloquea una emergencia; esto queda en el registro de auditoría del repositorio y debe anotarse en `project-status.md`.
