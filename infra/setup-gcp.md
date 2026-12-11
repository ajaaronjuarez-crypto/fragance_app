# Runbook: preparar Google Cloud (T-I0-07)

| Campo | Valor |
|---|---|
| Tarea | T-I0-07 |
| Requerimientos | FND-OPS-05, FND-SEC-08 |
| Criterios | AC-OPS-05 (alerta de presupuesto), AC-SEC-08 (mínimo privilegio) |
| Quién | Aaron (Claude no tiene acceso a GCP) |
| Tiempo | ~2 horas la primera vez |
| Costo esperado | 0 a 0.5 USD al mes (`plan.md` §7) |
| Decisiones | ADR-0002 (Cloud Run, `us-east1`), ADR-0005 (respaldos), `plan.md` §5 |

> Todo se ejecuta en **Cloud Shell** (la terminal del navegador de la consola de GCP): ya trae `gcloud`, `psql` y `git`, y no instala nada en tu Mac. Ningún comando de este runbook imprime un secreto. Al final, la sección **"Qué reportar"** dice qué salida pegar en el hilo.

## 0. Antes de empezar

1. **Aprobación de costo.** La tarjeta en GCP está aprobada (ADR-0002). Si en algún paso GCP ofrece un plan de pago, un "trial" con condiciones o un servicio no listado aquí, **detente y avisa**.
2. Abre <https://console.cloud.google.com/> con la cuenta de Google que vas a usar para el proyecto y pulsa el ícono **Activate Cloud Shell** (`>_`, arriba a la derecha).
3. Clona el repositorio en Cloud Shell (es público, no pide credenciales):

```bash
git clone https://github.com/ajaaronjuarez-crypto/fragance_app.git ~/fragance_app
cd ~/fragance_app
```

4. Variables de trabajo. Cloud Shell conserva tu carpeta personal, así que se guardan en un archivo y se cargan en cada sesión:

```bash
gcloud billing accounts list          # anota el ACCOUNT_ID (formato XXXXXX-XXXXXX-XXXXXX)
cp infra/gcp/env.example.sh ~/fragrance-env.sh
nano ~/fragrance-env.sh               # llena PROJECT_ID y BILLING_ACCOUNT; guarda con Ctrl+O, Enter, Ctrl+X
source ~/fragrance-env.sh
```

Sugerencia para `PROJECT_ID`: `fragrance-app-` más 4 caracteres al azar (`openssl rand -hex 2`). Debe ser único en todo GCP y no se puede cambiar después.

> Si Cloud Shell se reinicia, vuelve a ejecutar `cd ~/fragance_app && source ~/fragrance-env.sh` antes de continuar. Todos los pasos se pueden repetir: si un recurso ya existe, el comando responde `ALREADY_EXISTS` y puedes seguir.

## 1. Proyecto y facturación

```bash
gcloud projects create "$PROJECT_ID" --name="Fragrance App"
gcloud billing projects link "$PROJECT_ID" --billing-account="$BILLING_ACCOUNT"
gcloud config set project "$PROJECT_ID"
export PROJECT_NUMBER="$(gcloud projects describe "$PROJECT_ID" --format='value(projectNumber)')"
echo "export PROJECT_NUMBER=\"$PROJECT_NUMBER\"" >> ~/fragrance-env.sh
```

## 2. APIs

```bash
gcloud services enable \
  run.googleapis.com \
  artifactregistry.googleapis.com \
  secretmanager.googleapis.com \
  storage.googleapis.com \
  iam.googleapis.com \
  iamcredentials.googleapis.com \
  sts.googleapis.com \
  cloudresourcemanager.googleapis.com \
  billingbudgets.googleapis.com \
  logging.googleapis.com
```

## 3. Alerta de presupuesto en 5 USD (FND-OPS-05)

```bash
gcloud billing budgets create \
  --billing-account="$BILLING_ACCOUNT" \
  --display-name="fragrance-app 5 USD" \
  --budget-amount=5USD \
  --filter-projects="projects/$PROJECT_ID" \
  --threshold-rule=percent=0.5 \
  --threshold-rule=percent=0.9 \
  --threshold-rule=percent=1.0 \
  --threshold-rule=percent=1.0,basis=forecasted-spend
```

Los avisos llegan por correo a los administradores de la cuenta de facturación (tú). **Recordatorio (ADR-0002):** una alerta de presupuesto avisa, no detiene el gasto. El gasto se acota con máximo 1 instancia de Cloud Run y escala a cero.

## 4. Artifact Registry con limpieza

```bash
gcloud artifacts repositories create "$AR_REPO" \
  --repository-format=docker --location="$REGION" \
  --description="Fragrance app images"

# Conserva las 5 versiones más recientes y borra las demás (plan.md §5.1; capa gratuita de 0.5 GB)
gcloud artifacts repositories set-cleanup-policies "$AR_REPO" \
  --location="$REGION" --policy=infra/gcp/artifact-cleanup-policy.json --no-dry-run
```

## 5. Bucket de respaldos (ADR-0005)

```bash
gcloud storage buckets create "gs://$BACKUP_BUCKET" \
  --location="$REGION" \
  --default-storage-class=STANDARD \
  --uniform-bucket-level-access \
  --public-access-prevention

# Borrado automático a los 30 días
gcloud storage buckets update "gs://$BACKUP_BUCKET" --lifecycle-file=infra/gcp/backup-lifecycle.json
```

El bucket conserva el borrado suave por defecto de GCP (7 días): si algo borra un respaldo, se puede recuperar. Con respaldos de pocos MB el costo es despreciable.

## 6. Secretos (contenedores)

Se crean vacíos; los valores de las cadenas de conexión los agrega el runbook de Neon (`infra/setup-neon.md`). Los datos quedan replicados solo en `us-east1`.

```bash
for s in db-url-app db-url-migrate db-url-backup ip-hash-salt; do
  gcloud secrets create "$s" --replication-policy=user-managed --locations="$REGION"
done

# Sal del hash de IP (FND-AUTH-06): se genera y se guarda sin mostrarse en pantalla
openssl rand -base64 32 | tr -d '\n' | gcloud secrets versions add ip-hash-salt --data-file=-
```

El token de arranque (T-I0-21) y la llave VAPID (T-I0-22) se crean en sus propios runbooks, para no tener versiones activas que todavía no se usan (la capa gratuita cubre 6).

## 7. Cuentas de servicio y permisos mínimos (FND-SEC-08, `plan.md` §5.2)

```bash
gcloud iam service-accounts create run-app     --display-name="Cloud Run service (runtime)"
gcloud iam service-accounts create run-migrate --display-name="Cloud Run job (migrations)"
gcloud iam service-accounts create gh-deploy   --display-name="GitHub Actions deploy"
gcloud iam service-accounts create gh-backup   --display-name="GitHub Actions backup"

SA() { echo "$1@$PROJECT_ID.iam.gserviceaccount.com"; }
```

> `SA` es una función auxiliar de la sesión: si Cloud Shell se reinicia, vuelve a definirla con la última línea del bloque anterior.

```bash
# run-app: solo su cadena de conexión y la sal
for s in db-url-app ip-hash-salt; do
  gcloud secrets add-iam-policy-binding "$s" \
    --member="serviceAccount:$(SA run-app)" --role=roles/secretmanager.secretAccessor
done

# run-migrate: solo la cadena de conexión de migraciones
gcloud secrets add-iam-policy-binding db-url-migrate \
  --member="serviceAccount:$(SA run-migrate)" --role=roles/secretmanager.secretAccessor

# gh-backup: leer la cadena de solo lectura y CREAR objetos en el bucket (sin borrar ni leer)
gcloud secrets add-iam-policy-binding db-url-backup \
  --member="serviceAccount:$(SA gh-backup)" --role=roles/secretmanager.secretAccessor
gcloud storage buckets add-iam-policy-binding "gs://$BACKUP_BUCKET" \
  --member="serviceAccount:$(SA gh-backup)" --role=roles/storage.objectCreator

# gh-deploy: subir imágenes a ESTE repositorio, desplegar en Cloud Run y actuar solo como run-app y run-migrate
gcloud artifacts repositories add-iam-policy-binding "$AR_REPO" --location="$REGION" \
  --member="serviceAccount:$(SA gh-deploy)" --role=roles/artifactregistry.writer
gcloud projects add-iam-policy-binding "$PROJECT_ID" \
  --member="serviceAccount:$(SA gh-deploy)" --role=roles/run.developer --condition=None
for target in run-app run-migrate; do
  gcloud iam service-accounts add-iam-policy-binding "$(SA $target)" \
    --member="serviceAccount:$(SA gh-deploy)" --role=roles/iam.serviceAccountUser
done
```

Ninguna cuenta recibe llaves JSON: GitHub obtiene credenciales temporales por federación (paso 8).

## 8. Workload Identity Federation para GitHub Actions

Solo se aceptan tokens del repositorio (por su ID numérico, que no cambia si alguien recrea un repositorio con el mismo nombre), de su dueño y de la rama `main`. Además, cada cuenta de servicio solo la puede usar el workflow con su nombre: `deploy` para `gh-deploy` y `backup` para `gh-backup`.

```bash
gcloud iam workload-identity-pools create "$WIF_POOL" \
  --location=global --display-name="GitHub Actions"

gcloud iam workload-identity-pools providers create-oidc "$WIF_PROVIDER" \
  --location=global \
  --workload-identity-pool="$WIF_POOL" \
  --display-name="fragance_app main" \
  --issuer-uri="https://token.actions.githubusercontent.com" \
  --attribute-mapping="google.subject=assertion.sub,attribute.repository_id=assertion.repository_id,attribute.ref=assertion.ref,attribute.workflow=assertion.workflow" \
  --attribute-condition="assertion.repository_id=='$GITHUB_REPO_ID' && assertion.repository_owner_id=='$GITHUB_OWNER_ID' && assertion.ref=='refs/heads/main'"

POOL_PRINCIPAL="principalSet://iam.googleapis.com/projects/$PROJECT_NUMBER/locations/global/workloadIdentityPools/$WIF_POOL"
gcloud iam service-accounts add-iam-policy-binding "$(SA gh-deploy)" \
  --role=roles/iam.workloadIdentityUser --member="$POOL_PRINCIPAL/attribute.workflow/deploy"
gcloud iam service-accounts add-iam-policy-binding "$(SA gh-backup)" \
  --role=roles/iam.workloadIdentityUser --member="$POOL_PRINCIPAL/attribute.workflow/backup"
```

> Contrato con los workflows futuros: `deploy.yml` (T-I0-09) debe llamarse `name: deploy` y `backup.yml` (T-I0-20), `name: backup`. Cambiar esos nombres rompe la federación a propósito.

## 9. Variables del repositorio en GitHub

Son **identificadores, no secretos** (el repositorio es público y la condición del paso 8 impide que otro repositorio los use). Imprímelos en Cloud Shell:

```bash
cat <<EOF2
GCP_PROJECT_ID=$PROJECT_ID
GCP_REGION=$REGION
GCP_AR_REPO=$AR_REPO
GCP_BACKUP_BUCKET=$BACKUP_BUCKET
GCP_WIF_PROVIDER=projects/$PROJECT_NUMBER/locations/global/workloadIdentityPools/$WIF_POOL/providers/$WIF_PROVIDER
GCP_DEPLOY_SA=$(SA gh-deploy)
GCP_BACKUP_SA=$(SA gh-backup)
GCP_RUN_APP_SA=$(SA run-app)
GCP_RUN_MIGRATE_SA=$(SA run-migrate)
EOF2
```

Cárgalos como **variables** (no secretos) desde la Terminal de tu Mac, pegando cada valor:

```bash
export REPO=ajaaronjuarez-crypto/fragance_app
gh variable set GCP_PROJECT_ID     --repo "$REPO" --body "<valor>"
# ... repite para cada una de las 9 líneas
gh variable list --repo "$REPO"
```

Interfaz equivalente: **Settings → Secrets and variables → Actions → Variables → New repository variable**.

## 10. Verificación

```bash
source ~/fragrance-env.sh
echo "== budget";   gcloud billing budgets list --billing-account="$BILLING_ACCOUNT" \
                      --format="table(displayName,amount.specifiedAmount.units,thresholdRules)"
echo "== apis";     gcloud services list --enabled --format="value(config.name)" | sort
echo "== registry"; gcloud artifacts repositories describe "$AR_REPO" --location="$REGION" \
                      --format="yaml(name,format,cleanupPolicies)"
echo "== bucket";   gcloud storage buckets describe "gs://$BACKUP_BUCKET" \
                      --format="yaml(location,uniform_bucket_level_access,public_access_prevention,lifecycle_config)"
echo "== secrets";  gcloud secrets list --format="table(name,replication.userManaged.replicas[0].location)"
echo "== logs";     gcloud logging buckets describe _Default --location=global --format="value(retentionDays)"
echo "== iam project"; gcloud projects get-iam-policy "$PROJECT_ID" --flatten="bindings[].members" \
                      --filter="bindings.members:gserviceaccount.com AND bindings.members~'(run-app|run-migrate|gh-deploy|gh-backup)@'" \
                      --format="table(bindings.role,bindings.members)"
for s in db-url-app db-url-migrate db-url-backup ip-hash-salt; do
  echo "== secret $s"; gcloud secrets get-iam-policy "$s" --format="value(bindings.members)"
done
echo "== bucket iam"; gcloud storage buckets get-iam-policy "gs://$BACKUP_BUCKET" \
                      --format="json(bindings)" | grep -A2 gh-backup
echo "== wif"; gcloud iam workload-identity-pools providers describe "$WIF_PROVIDER" \
                      --location=global --workload-identity-pool="$WIF_POOL" --format="value(attributeCondition)"
for a in gh-deploy gh-backup; do
  echo "== wif binding $a"; gcloud iam service-accounts get-iam-policy "$(SA $a)" --format="value(bindings.members)"
done
echo "== keys (debe estar vacío)"
for a in run-app run-migrate gh-deploy gh-backup; do
  gcloud iam service-accounts keys list --iam-account="$(SA $a)" --managed-by=user --format="value(name)"
done
```

Resultado esperado:

| Bloque | Esperado |
|---|---|
| budget | Un presupuesto de 5 USD con umbrales 0.5, 0.9, 1.0 y 1.0 pronosticado |
| registry | `DOCKER`, con las políticas `keep-5-most-recent` y `delete-older` |
| bucket | `US-EAST1`, acceso uniforme, `enforced`, regla de borrado a 30 días |
| secrets | 4 secretos en `us-east1` |
| logs | `30` (FND-PRV-02; si muestra otro valor, repórtalo) |
| iam project | Solo `gh-deploy` con `roles/run.developer` |
| secret / bucket iam | Cada secreto tiene una sola cuenta; el bucket solo da `objectCreator` a `gh-backup` |
| wif | La condición con el ID del repositorio, el dueño y `refs/heads/main` |
| wif binding | `.../attribute.workflow/deploy` y `.../attribute.workflow/backup` |
| keys | Vacío: ninguna llave de larga duración |

## 11. Qué reportar en el hilo

1. La salida completa del paso 10 (no contiene secretos).
2. Cualquier comando que haya fallado, con su mensaje.
3. Confirmación de que llegó (o no) el correo de creación del presupuesto, si GCP lo envía.

## 12. Reversión

Todo vive en un solo proyecto: `gcloud projects delete "$PROJECT_ID"` elimina todos los recursos (queda 30 días en estado recuperable). Para retirar un solo permiso, usa el mismo comando de este runbook con `remove-iam-policy-binding`.
