# GKE Autopilot: Reduces security surface area
resource "google_container_cluster" "aevum_cluster" {
  name     = "aevum-shield-autopilot"
  location = var.region
  enable_autopilot = true

  # Enforce release channel for stability
  release_channel {
    channel = "STABLE"
  }
}

# Cloud Armor: WAF to prevent Prompt Injection attempts
resource "google_compute_security_policy" "aevum_waf" {
  name = "aevum-waf-policy"

  rule {
    action   = "deny(403)"
    priority = "1000"
    match {
      expr {
        expression = "evaluatePreconfiguredExpr('sqli-v33-stable')"
      }
    }
    description = "OWASP SQLi prevention"
  }
}

# Create a 'Limited' Service Account
resource "google_service_account" "limited_engine" {
  account_id   = "aevum-limited-engine"
  display_name = "Minimalist service account for JIT access"
}

# Only allow the GKE Workload Identity to 'impersonate' this account
resource "google_service_account_iam_member" "impersonation_member" {
  service_account_id = google_service_account.limited_engine.name
  role               = "roles/iam.serviceAccountTokenCreator"
  member             = "serviceAccount:${var.project_id}.svc.id.goog[aevum-ns/aevum-ksa]"
}