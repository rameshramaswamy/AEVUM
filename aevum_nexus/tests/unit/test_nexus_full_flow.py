import pytest
from src.nexus.normalization.engine import NormalizationEngine
from src.nexus.processing.deduplication import DeDuplicator

def test_apple_health_to_db_flow():
    # Mock data from Apple Health
    raw_apple_data = [
        {"type": "HKQuantityTypeIdentifierHeartRate", "startDate": "2023-10-27T10:00:00Z", "value": 72},
        {"type": "HKQuantityTypeIdentifierHeartRate", "startDate": "2023-10-27T10:00:00Z", "value": 72} # Duplicate
    ]
    
    # 1. Test Mapping
    metrics = NormalizationEngine.normalize("apple_health", "user_1", raw_apple_data)
    assert len(metrics) == 2
    
    # 2. Test Deduplication
    clean_metrics = DeDuplicator.purge_batch_duplicates(metrics)
    assert len(clean_metrics) == 1 # Duplicate removed
    assert clean_metrics[0].source == "apple_health"