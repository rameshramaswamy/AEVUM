import numpy as np
from pydantic import BaseModel

class ProjectionResult(BaseModel):
    metric: str
    current: float
    projected: float
    confidence: float
    insight: str

class StochasticProjectionTool:
    """
    Simulates physiological changes based on behavioral deltas.
    Example: 'What if I sleep 1 more hour?' -> Project HRV change.
    """
    
    @staticmethod
    def simulate_sleep_impact(avg_sleep: float, avg_hrv: float, delta_hours: float) -> ProjectionResult:
        # Simplified Stochastic Model: HRV typically improves 3-7% per extra hour of optimal sleep
        # based on user's current baseline.
        improvement_factor = np.random.normal(0.05, 0.02) # Mean 5% improvement
        new_hrv = avg_hrv * (1 + (improvement_factor * delta_hours))
        
        return ProjectionResult(
            metric="HRV",
            current=avg_hrv,
            projected=round(new_hrv, 2),
            confidence=0.85,
            insight=f"An extra {delta_hours}h of sleep is projected to shift your autonomic balance toward recovery."
        )

    @staticmethod
    def simulate_glucose_impact(current_a1c: float, weight_loss_kg: float) -> ProjectionResult:
        # Correlation: Weight loss of 1kg can reduce HbA1c by ~0.1% in metabolic-compromised individuals.
        reduction = weight_loss_kg * 0.1
        return ProjectionResult(
            metric="HbA1c",
            current=current_a1c,
            projected=max(4.0, current_a1c - reduction),
            confidence=0.70,
            insight="Weight reduction directly improves insulin sensitivity."
        )