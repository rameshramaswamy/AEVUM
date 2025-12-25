from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class HealthSnapshot(BaseModel):
    """
    A distilled summary of a user's health over a specific window (e.g., 7 days).
    This is what the LLM 'sees' as context.
    """
    user_id: str
    generated_at: datetime = datetime.utcnow()
    window_days: int = 7

    # Cardiovascular Insights
    avg_hrv: float
    hrv_trend: str  # "improving", "declining", "stable"
    resting_hr: float

    # Metabolic Insights
    mean_glucose: Optional[float]
    glucose_variability_cv: Optional[float] # Coefficient of Variation
    time_in_range_pct: Optional[float]

    # Sleep Insights
    avg_sleep_duration_hrs: float
    sleep_consistency_score: float # 0-100 based on bedtime variance

class HealthSnapshot(HealthSnapshot): # Extending the model
    # Meta-analysis: How much do we trust this insight?
    data_density_score: float  # 1.0 = 24/24h coverage, 0.5 = 12h coverage
    confidence_interval: dict = Field(default_factory=lambda: {"score": 1.0, "reason": "optimal"})

    def calculate_confidence(self, actual_points: int, expected_points: int):
        self.data_density_score = min(1.0, actual_points / expected_points)
        if self.data_density_score < 0.3:
            self.confidence_interval = {"score": 0.2, "reason": "Insufficient data coverage"}