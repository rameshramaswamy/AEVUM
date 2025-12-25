-- Partitioning by user_id for enterprise isolation
ALTER TABLE health_metrics DETACH PARTITION ...; 
-- (Implemented via TimescaleDB multi-node or standard PG partitioning)