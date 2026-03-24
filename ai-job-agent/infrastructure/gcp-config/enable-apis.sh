#!/usr/bin/env bash
set -euo pipefail

# Ví dụ chạy:
#   export GCP_PROJECT_ID="your-project-id"
#   bash enable-apis.sh

: "${GCP_PROJECT_ID:?GCP_PROJECT_ID is required}"

APIS=(
  "aiplatform.googleapis.com"
  "run.googleapis.com"
  "alloydb.googleapis.com"
  "pubsub.googleapis.com"
  "cloudscheduler.googleapis.com"
  "eventarc.googleapis.com"
  "documentai.googleapis.com"
  "storage-component.googleapis.com"
  "cloudresourcemanager.googleapis.com"
)

for api in "${APIS[@]}"; do
  echo "Enabling: ${api}"
  gcloud services enable "${api}" --project "${GCP_PROJECT_ID}"
done

