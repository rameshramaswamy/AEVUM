import numpy as np
from typing import List, Optional
from src.nexus.models.uhs import HealthMetric
from src.nexus.models.insights import HealthSnapshot

class MetabolicAggregator:
    @staticmethod
    def calculate_glucose_stats(metrics: List[HealthMetric]) -> dict:
        """
        Calculates metabolic health markers including Coefficient of Variation (CV).
        CV > 36% is often a marker of high glucose variability (unstable).
        """
        values = [m.value for m in metrics]
        if not values:
            return {"mean": None, "cv": None, "tir": None}

        mean_val = np.mean(values)
        std_val = np.std(values)
        cv = (std_val / mean_val) * 100 if mean_val > 0 else 0
        
        # Time in Range (Target: 70-140 mg/dL)
        tir_count = sum(1 for v in values if 70 <= v <= 140)
        tir_pct = (tir_count / len(values)) * 100

        return {
            "mean": round(mean_val, 2),
            "cv": round(cv, 2),
            "tir": round(tir_pct, 2)
        }