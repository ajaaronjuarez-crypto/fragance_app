# Copy to ~/fragrance-env.sh in Cloud Shell, fill in the two blanks and run:
#   source ~/fragrance-env.sh
# None of these values is a secret (they are identifiers), but keep the file out of Git.
export PROJECT_ID="fragrance-app-CHANGE-ME"      # globally unique, 6-30 chars, lowercase
export BILLING_ACCOUNT="XXXXXX-XXXXXX-XXXXXX"     # from: gcloud billing accounts list
export REGION="us-east1"
export AR_REPO="fragrance-app"
export BACKUP_BUCKET="${PROJECT_ID}-backups"
export GITHUB_REPO="ajaaronjuarez-crypto/fragance_app"
export GITHUB_REPO_ID="1493110441"                # numeric id: immune to repo renames/squatting
export GITHUB_OWNER_ID="244582006"
export WIF_POOL="github"
export WIF_PROVIDER="fragance-app"
gcloud config set project "$PROJECT_ID" >/dev/null 2>&1 || true
