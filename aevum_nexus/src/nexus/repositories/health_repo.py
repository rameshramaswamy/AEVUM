from typing import List
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession
from src.nexus.models.uhs import HealthMetric

class HealthRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def batch_upsert(self, metrics: List[HealthMetric], batch_size: int = 500):
        """
        Enterprise-grade atomic batch upsert.
        Handles high-volume time-series data with conflict resolution.
        """
        if not metrics:
            return

        # Partition metrics into chunks to avoid memory spikes
        for i in range(0, len(metrics), batch_size):
            batch = [m.model_dump() for m in metrics[i:i + batch_size]]
            
            stmt = insert(HealthMetric).values(batch)
            stmt = stmt.on_conflict_do_update(
                constraint="unique_metric_per_time", 
                set_={
                    "value": stmt.excluded.value,
                    "metadata": stmt.excluded.metadata
                }
            )
            await self.session.execute(stmt)
        
        await self.session.commit()