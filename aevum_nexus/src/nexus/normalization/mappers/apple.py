from datetime import datetime
from typing import List, Dict, Any
from src.nexus.models.uhs import HealthMetric, MetricType

class AppleHealthMapper:
    # Map HealthKit Identifiers to Aevum MetricTypes
    MAPPING_TABLE = {
        "HKQuantityTypeIdentifierHeartRate": MetricType.HEART_RATE,
        "HKQuantityTypeIdentifierHeartRateVariabilitySDNN": MetricType.HRV,
        "HKQuantityTypeIdentifierStepCount": "steps",
        "HKCategoryTypeIdentifierSleepAnalysis": MetricType.SLEEP_SCORE
    }

    @classmethod
    def map_to_uhs(cls, user_id: str, raw_data: List[Dict[str, Any]]) -> List[HealthMetric]:
        """
        Parses Apple Health JSON records into Aevum metrics.
        Handles both quantity types (HR) and category types (Sleep).
        """
        metrics = []
        for entry in raw_data:
            hk_type = entry.get("type")
            metric_type = cls.MAPPING_TABLE.get(hk_type)
            
            if not metric_type:
                continue  # Skip unmapped health markers

            # Handle time formats (Apple usually uses ISO8601)
            ts = datetime.fromisoformat(entry["startDate"].replace("Z", "+00:00"))
            
            metrics.append(HealthMetric(
                user_id=user_id,
                timestamp=ts,
                metric_type=metric_type,
                value=float(entry.get("value", 0)),
                source="apple_health",
                metadata={
                    "unit": entry.get("unit"),
                    "hk_id": hk_type
                }
            ))
        return metrics