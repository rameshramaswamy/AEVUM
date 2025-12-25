from src.nexus.core.window_utils import WindowUtils # Integrated
from src.nexus.aggregators.metabolic import MetabolicAggregator
from src.nexus.aggregators.cardiovascular import CardioAggregator
from src.nexus.aggregators.lifestyle import LifestyleAggregator
from src.nexus.models.insights import HealthSnapshot

class AggregationEngine:
    def __init__(self, repo):
        self.repo = repo

    async def get_short_term_memory(self, user_id: str) -> HealthSnapshot:
        # Use WindowUtils to get a consistent 7-day lookback
        start_date, end_date = WindowUtils.get_last_n_days(7)
        
        raw_metrics = self.repo.get_metrics_range(user_id, start_date, end_date)
        
        # Domain-specific aggregations
        glucose_data = [m for m in raw_metrics if m.metric_type == "glucose"]
        hrv_data = [m for m in raw_metrics if m.metric_type == "hrv"]
        lifestyle_data = [m for m in raw_metrics if m.source in ["apple_health", "oura"]]

        m_stats = MetabolicAggregator.calculate_glucose_stats(glucose_data)
        c_stats = CardioAggregator.calculate_hrv_trends(hrv_data, [])
        
        # Lifestyle integration
        sleep_score = LifestyleAggregator.calculate_sleep_consistency(lifestyle_data)
        activity_vol = LifestyleAggregator.calculate_activity_volume(lifestyle_data)

        return HealthSnapshot(
            user_id=user_id,
            generated_at=WindowUtils.get_iso_now(),
            window_days=7,
            avg_hrv=c_stats["avg_hrv"],
            hrv_trend=c_stats["trend"],
            resting_hr=c_stats["resting_hr"],
            mean_glucose=m_stats["mean"],
            glucose_variability_cv=m_stats["cv"],
            time_in_range_pct=m_stats["tir"],
            avg_sleep_duration_hrs=0.0, # Derived from SleepAnalysis
            sleep_consistency_score=sleep_score, 
            total_activity_volume=activity_vol    
        )