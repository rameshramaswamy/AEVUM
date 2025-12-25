import pytest
import asyncio
from src.nexus.repositories.health_repo import HealthRepository
from src.nexus.models.uhs import HealthMetric
from datetime import datetime

@pytest.mark.asyncio
async def test_high_volume_batch_upsert(db_session):
    repo = HealthRepository(db_session)
    
    # Simulate 2,000 metrics from a high-frequency sensor
    large_batch = [
        HealthMetric(
            user_id="perf_test",
            timestamp=datetime.utcnow(),
            metric_type="hr",
            value=70.0 + i,
            source="benchmark"
        ) for i in range(2000)
    ]
    
    import time
    start = time.perf_counter()
    await repo.batch_upsert(large_batch)
    end = time.perf_counter()
    
    # Requirement: 2,000 records in under 500ms
    assert (end - start) < 0.5