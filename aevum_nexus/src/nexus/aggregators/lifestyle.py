import numpy as np
from typing import List
from src.nexus.models.uhs import HealthMetric

class LifestyleAggregator:
    @staticmethod
    def calculate_sleep_consistency(metrics: List[HealthMetric]) -> float:
        """
        Calculates a score (0-100) based on the variance of bedtime.
        High variance = Low consistency (Social Jetlag).
        """
        # Filter for sleep start events
        bedtimes = [m.timestamp.hour + (m.timestamp.minute / 60) for m in metrics]
        
        if len(bedtimes) < 3:
            return 0.0

        # Standard deviation of bedtime in hours
        std_dev = np.std(bedtimes)
        
        # Score calculation: 1 hour SD = 70/100, 0 hour SD = 100/100
        score = max(0, 100 - (std_dev * 30))
        return round(score, 2)

    @staticmethod
    def calculate_activity_volume(metrics: List[HealthMetric]) -> float:
        """Aggregates step counts or movement calories."""
        steps = [m.value for m in metrics if m.metric_type == "steps" or m.metadata.get("hk_id") == "HKQuantityTypeIdentifierStepCount"]
        return sum(steps) if steps else 0.0