from typing import List
from src.nexus.models.uhs import HealthMetric

class DeDuplicator:
    """
    Identifies and removes duplicate metrics within a single batch 
    before database ingestion.
    """
    
    @staticmethod
    def purge_batch_duplicates(metrics: List[HealthMetric]) -> List[HealthMetric]:
        """
        Uses a hash-map approach to filter duplicates based on the 
        Uniqueness Triad: (user_id, timestamp, metric_type).
        """
        unique_map = {}
        for m in metrics:
            # Create a unique key for the record
            key = (m.user_id, m.timestamp.isoformat(), m.metric_type)
            
            # If exists, keep the most recent one (or the one with higher source priority)
            unique_map[key] = m
            
        return list(unique_map.values())
    
class SourcePriorityResolver:
    """
    Resolves conflicts when multiple sources provide data for the same window.
    Priority: Dexcom (CGM) > Oura (Sleep) > Apple Watch (General)
    """
    PRIORITY_MAP = {
        "dexcom": 100,
        "oura": 80,
        "apple_health": 60,
        "manual_entry": 40
    }

    @classmethod
    def resolve(cls, existing_metric: HealthMetric, new_metric: HealthMetric) -> HealthMetric:
        existing_priority = cls.PRIORITY_MAP.get(existing_metric.source, 0)
        new_priority = cls.PRIORITY_MAP.get(new_metric.source, 0)

        # Keep the record with the higher trust score
        return new_metric if new_priority >= existing_priority else existing_metric