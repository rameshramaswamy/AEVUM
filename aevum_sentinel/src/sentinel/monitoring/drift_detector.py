import logging
from google.cloud import bigquery
from src.sentinel.monitoring.alert_manager import AlertManager

logger = logging.getLogger(__name__)

class HealthDriftMonitor:
    """
    Analyzes the delta between 'AI Predicted Impact' and 'Actual Biological Impact'.
    Triggers alerts if the reasoning accuracy drops below the 80% threshold.
    """
    def __init__(self, project_id: str, threshold: float = 0.20):
        self.bq_client = bigquery.Client(project=project_id)
        self.threshold = threshold
        self.alerter = AlertManager()

    async def check_population_drift(self):
        query = """
        SELECT 
            intervention_type,
            AVG(predicted_delta) as avg_pred,
            AVG(actual_delta) as avg_actual
        FROM `aevum_production.intervention_outcomes`
        WHERE timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 7 DAY)
        GROUP BY intervention_type
        """
        results = self.bq_client.query(query).to_dataframe()
        
        for _, row in results.iterrows():
            # Calculate Absolute Error
            drift = abs(row['avg_pred'] - row['avg_actual'])
            
            if drift > self.threshold:
                message = (f"🚨 HEALTH DRIFT DETECTED: {row['intervention_type']}. "
                           f"Predicted: {row['avg_pred']:.2f}, Actual: {row['avg_actual']:.2f}")
                logger.warning(message)
                self.alerter.send_critical_alert(message)