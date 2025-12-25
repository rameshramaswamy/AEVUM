-- Enable compression for the metrics table
ALTER TABLE health_metrics SET (
  timescaledb.compress,
  timescaledb.compress_segmentby = 'user_id',
  timescaledb.compress_orderby = 'timestamp DESC'
);

-- Add a policy to compress data older than 7 days
SELECT add_compression_policy('health_metrics', INTERVAL '7 days');