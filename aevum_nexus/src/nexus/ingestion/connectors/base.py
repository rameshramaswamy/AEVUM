from abc import ABC, abstractmethod
from typing import List
from src.nexus.models.uhs import HealthMetric

class BaseConnector(ABC):
    @abstractmethod
    async def fetch_data(self, user_id: str, start_date: str) -> List[HealthMetric]:
        pass

    @abstractmethod
    async def handle_webhook(self, payload: dict) -> List[HealthMetric]:
        pass