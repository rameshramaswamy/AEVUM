from sqlalchemy.dialects.postgresql import insert
from sqlmodel import Session
from src.nexus.models.uhs import HealthMetric

class HealthRepository:
    def __init__(self, engine):
        self.engine = engine

    def upsert_metrics(self, metrics: list[HealthMetric]):
        """
        Performs a batch UPSERT. If a metric for the same user/timestamp/type 
        exists, it updates the value (or ignores), preventing duplicates.
        """
        with Session(self.engine) as session:
            for metric in metrics:
                statement = insert(HealthMetric).values(metric.dict())
                # Define conflict target (Requires a Unique Constraint in DB)
                statement = statement.on_conflict_do_update(
                    index_elements=['timestamp', 'user_id', 'metric_type'],
                    set_={'value': statement.excluded.value, 
                          'metadata': statement.excluded.metadata}
                )
                session.exec(statement)
            session.commit()