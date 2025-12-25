from datetime import datetime
from src.nexus.models.uhs import HealthMetric, MetricType

class DexcomMapper:
    @staticmethod
    def map_to_uhs(user_id: str, raw_data: Dict) -> List[HealthMetric]:
        metrics = []
        # Dexcom EGVs (Estimated Glucose Values) usually come in a list
        for entry in raw_data.get("egvs", []):
            metrics.append(HealthMetric(
                user_id=user_id,
                timestamp=datetime.fromisoformat(entry["systemTime"]),
                metric_type=MetricType.GLUCOSE,
                value=float(entry["value"]),
                source="dexcom",
                metadata={"unit": entry.get("unit", "mg/dL"), "trend": entry.get("trend")}
            ))
        return metrics