import httpx
from typing import List
from src.nexus.ingestion.connectors.base import BaseConnector
from src.nexus.models.uhs import HealthMetric, MetricType

class OuraConnector(BaseConnector):
    API_URL = "https://api.ouraring.com/v2/usercollection"

    def __init__(self, access_token: str):
        self.headers = {"Authorization": f"Bearer {access_token}"}

    async def fetch_data(self, user_id: str, start_date: str) -> List[HealthMetric]:
        async with httpx.AsyncClient() as client:
            # Example: Fetching Sleep data
            response = await client.get(
                f"{self.API_URL}/sleep", 
                headers=self.headers, 
                params={"start_date": start_date}
            )
            data = response.json()
            return self._normalize(user_id, data)

    def _normalize(self, user_id: str, raw_data: dict) -> List[HealthMetric]:
        metrics = []
        for entry in raw_data.get('data', []):
            metrics.append(HealthMetric(
                user_id=user_id,
                timestamp=entry['timestamp'],
                metric_type=MetricType.SLEEP_SCORE,
                value=entry['readiness']['score'],
                source="oura"
            ))
        return metrics
    
    async def handle_webhook(self, payload: dict):
        # Implementation for Oura webhooks
        pass