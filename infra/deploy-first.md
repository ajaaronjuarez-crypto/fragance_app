# Runbook: primer despliegue (T-I0-09)

| Campo | Valor |
|---|---|
| Tarea | T-I0-09 |
| Requerimientos | FND-OPS-02, FND-APP-07 |
| Criterios | AC-OPS-02, AC-APP-07 |
| Quién | Claude escribió `deploy.yml`; Aaron verifica y concede el acceso público una sola vez |
| Depende de | `setup-gcp.md` (con las 9 variables cargadas en GitHub) y `setup-neon.md` |
| Tiempo | ~20 minutos |

## Cómo funciona

`deploy.yml` se dispara cuando la CI termina en verde para un push a `main` (es decir, al fusionar un PR). Construye la imagen con el SHA del commit, la sube a Artifact Registry, ejecuta el job `migrate` (en I0 solo comprueba que puede conectarse a Neon con TLS verificado) y despliega el servicio `fragrance-app` con **máximo 1 instancia** y escala a cero.

Si las variables de GCP aún no existen, el workflow no falla: muestra el aviso "GCP is not configured yet" y no hace nada.

## 1. Disparar el primer despliegue

Si las variables ya estaban cargadas al fusionar este PR, el despliegue ya corrió: ve a **Actions → deploy**. Si no, dispáralo volviendo a ejecutar la CI del último commit de `main`: **Actions → ci → (último run de `main`) → Re-run all jobs**. Al terminar en verde, arranca `deploy`.

Resultado esperado del primer run: todo en verde, con la advertencia `403 from Cloud Run: public access not granted yet`. Es normal: la identidad de despliegue no tiene permiso para cambiar el IAM (mínimo privilegio).

## 2. Conceder el acceso público (una sola vez, Cloud Shell)

La app es pública en la red, pero todo lo que no sea el shell de la PWA y `/healthz` exigirá sesión (FND-AUTH-07, fase B).

```bash
source ~/fragrance-env.sh
gcloud run services add-iam-policy-binding fragrance-app \
  --region="$REGION" --member=allUsers --role=roles/run.invoker
gcloud run services describe fragrance-app --region="$REGION" --format='value(status.url)'
```

## 3. Verificación

```bash
URL="$(gcloud run services describe fragrance-app --region="$REGION" --format='value(status.url)')"
curl -s "$URL/healthz"; echo                         # {"status":"ok"}
curl -sI "$URL/" | grep -iE "^(HTTP|content-security-policy|strict-transport)"
curl -sI "http://${URL#https://}/healthz" | head -1  # HTTP→HTTPS: redirección o rechazo (AC-SEC-01a, se anota en T-I0-25)
gcloud run services describe fragrance-app --region="$REGION" \
  --format='value(spec.template.metadata.annotations."autoscaling.knative.dev/maxScale",spec.template.spec.serviceAccountName)'
gcloud run jobs executions list --job=migrate --region="$REGION" --limit=1 --format='table(name,status.succeededCount,status.failedCount)'
```

Esperado: `{"status":"ok"}`; cabeceras CSP y HSTS; máximo `1`; cuenta `run-app@...`; la ejecución de `migrate` con `1` exitosa.

**AC-APP-07:** abre la URL en Safari del iPhone o de la Mac. El pie de la pantalla dice `Versión xxxxxxx`: debe coincidir con los primeros 7 caracteres del commit de `main` que aparece en el run de `deploy`.

## 4. Qué reportar en el hilo

1. La URL `https://...run.app` (no es secreta).
2. La salida del paso 3.
3. La versión que muestra la app y el SHA del run de `deploy`.

## Si algo falla

| Síntoma | Causa probable |
|---|---|
| `auth` falla con `unauthorized_client` o `Permission 'iam.serviceAccounts.getAccessToken' denied` | El workflow no se llama `deploy`, el run no viene de `main` o falta la vinculación del paso 8 de `setup-gcp.md` |
| `migrate` termina con `migrate_connection_failed` | Falta la versión del secreto `db-url-migrate` (correr `setup-neon.md`) o Neon tarda en despertar (reintenta) |
| `Permission denied on secret` | Falta la vinculación de `run-migrate` o `run-app` al secreto (paso 7 de `setup-gcp.md`) |
