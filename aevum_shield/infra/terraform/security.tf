# KMS Key Ring for Health Data Encryption
resource "google_kms_key_ring" "aevum_ring" {
  name     = "aevum-ring"
  location = "global"
}

resource "google_kms_crypto_key" "health_data_key" {
  name            = "health-encryption-key"
  key_ring        = google_kms_key_ring.aevum_ring.id
  rotation_period = "7776000s" # 90 days
}

# IAM Service Account for the Python Engine
resource "google_service_account" "shield_engine_sa" {
  account_id   = "aevum-shield-engine"
  display_name = "Service Account for Aevum Shield Reasoning Engine"
}

# Bind GKE Workload Identity to IAM SA
resource "google_service_account_iam_member" "workload_identity_bind" {
  service_account_id = google_service_account.shield_engine_sa.name
  role               = "roles/iam.workloadIdentityUser"
  member             = "serviceAccount:${var.project_id}.svc.id.goog[default/shield-engine-service]"
}