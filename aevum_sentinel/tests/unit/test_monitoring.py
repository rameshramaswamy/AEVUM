import pytest
from unittest.mock import MagicMock
from src.sentinel.monitoring.drift_detector import HealthDriftMonitor

@pytest.mark.asyncio
async def test_drift_trigger():
    monitor = HealthDriftMonitor(project_id="test-proj", threshold=0.1)
    
    # Mock BigQuery to return drifting data
    # (Predicted 0.5 change vs Actual 0.1 change)
    monitor.bq_client.query = MagicMock()
    
    # Verify that the alert manager is called when drift > threshold
    monitor.alerter.send_critical_alert = MagicMock()
    
    # Manual trigger for test
    # ... logic to execute monitor ...