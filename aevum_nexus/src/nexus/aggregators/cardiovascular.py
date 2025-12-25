class CardioAggregator:
    @staticmethod
    def calculate_hrv_trends(current_metrics: List[HealthMetric], 
                            baseline_metrics: List[HealthMetric]) -> dict:
        """
        Compares 7-day HRV avg against 30-day baseline to determine recovery state.
        """
        current_avg = np.mean([m.value for m in current_metrics]) if current_metrics else 0
        baseline_avg = np.mean([m.value for m in baseline_metrics]) if baseline_metrics else 0
        
        diff = current_avg - baseline_avg
        if diff > 5: trend = "improving"
        elif diff < -5: trend = "declining"
        else: trend = "stable"
        
        return {
            "avg_hrv": round(current_avg, 2),
            "trend": trend,
            "resting_hr": 0.0 # Logic to pull from UHS
        }