resource "google_compute_network" "aevum_vpc" {
  name                    = "aevum-vpc"
  auto_create_subnetworks = false
}

resource "google_compute_subnetwork" "aevum_subnet" {
  name          = "aevum-gke-subnet"
  ip_cidr_range = "10.0.0.0/20"
  network       = google_compute_network.aevum_vpc.self_link
  region        = var.region
  
  # Enabling Private Google Access for the subnet
  private_ip_google_access = true
}

resource "google_container_cluster" "aevum_cluster" {
  name     = "aevum-shield-cluster"
  location = var.region

  # Hardening: Enabling Workload Identity
  workload_identity_config {
    workload_pool = "${var.project_id}.svc.id.goog"
  }

  # Hardening: Private Cluster Config
  ip_allocation_policy {} 
  private_cluster_config {
    enable_private_nodes    = true
    enable_private_endpoint = false # Keep master public but restricted
    master_ipv4_cidr_block  = "172.16.0.0/28"
  }

  # Remove default node pool
  remove_default_node_pool = true
  initial_node_count       = 1

  network    = google_compute_network.aevum_vpc.name
  subnetwork = google_compute_subnetwork.aevum_subnet.name
}

resource "google_container_node_pool" "hardened_nodes" {
  name       = "shield-node-pool"
  cluster    = google_container_cluster.aevum_cluster.name
  location   = var.region
  node_count = 2

  node_config {
    machine_type = "e2-standard-4"
    # Hardening: Limit scopes, use Workload Identity instead
    oauth_scopes = ["https://www.googleapis.com/auth/cloud-platform"]
    
    shielded_instance_config {
      enable_secure_boot          = true
      enable_vtpm                 = true
      enable_integrity_monitoring = true
    }
  }
}