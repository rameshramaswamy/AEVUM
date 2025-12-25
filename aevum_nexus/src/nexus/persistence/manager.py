from sqlmodel import create_engine, Session, text
from src.nexus.core.config import settings

class NexusPersistence:
    def __init__(self):
        self.engine = create_engine(settings.DATABASE_URL, echo=False)

    def init_timescale(self):
        """Converts standard tables into TimescaleDB Hypertables."""
        with Session(self.engine) as session:
            # Create hypertable for metrics based on 'timestamp'
            session.exec(text(
                "SELECT create_hypertable('health_metrics', 'timestamp', if_not_exists => TRUE);"
            ))
            # Set retention policy: 2 years for wearable data
            session.exec(text(
                "SELECT add_retention_policy('health_metrics', INTERVAL '730 days', if_not_exists => TRUE);"
            ))
            session.commit()

    def save_metric(self, metric: HealthMetric):
        with Session(self.engine) as session:
            session.add(metric)
            session.commit()

    async def setup_continuous_aggregates(self):
        """
        Creates materialized views that automatically refresh.
        Reduces Snapshot generation time from seconds to milliseconds.
        """
        query = """
        CREATE MATERIALIZED VIEW daily_health_summary
        WITH (timescaledb.continuous) AS
        SELECT time_bucket('1 day', timestamp) AS day,
            user_id,
            metric_type,
            avg(value) as avg_value,
            stddev(value) as stddev_value
        FROM health_metrics
        GROUP BY day, user_id, metric_type;
        """
        async with self.engine.begin() as conn:
            await conn.execute(text(query))