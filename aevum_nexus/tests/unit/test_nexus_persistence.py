import pytest
from datetime import datetime
from src.nexus.models.uhs import HealthMetric, MetricType
from src.nexus.persistence.manager import NexusPersistence

def test_metric_creation():
    metric = HealthMetric(
        user_id="user_123",
        timestamp=datetime.utcnow(),
        metric_type=MetricType.HRV,
        value=65.5,
        source="oura"
    )
    assert metric.user_id == "user_123"
    assert metric.value == 65.5

@pytest.mark.asyncio
async def test_normalization_logic():
    # Test that Oura raw JSON maps correctly to UHS
    pass