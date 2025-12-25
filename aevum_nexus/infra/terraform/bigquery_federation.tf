# BigQuery Table for long-term health archives
resource "google_bigquery_table" "health_archive" {
  dataset_id = "aevum_data_warehouse"
  table_id   = "health_metrics_cold"
  
  # Partition by month for massive cost savings
  time_partitioning {
    type = "MONTH"
    field = "timestamp"
  }
}

# External Connection from Postgres to BigQuery
# Allows: SELECT * FROM health_metrics_cold WHERE user_id = '...'