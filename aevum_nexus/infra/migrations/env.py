-- Migration to ensure unique constraint for UPSERT logic
ALTER TABLE health_metrics 
ADD CONSTRAINT unique_metric_per_time 
UNIQUE (timestamp, user_id, metric_type);