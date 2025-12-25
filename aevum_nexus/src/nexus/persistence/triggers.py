# Logic to monitor the 'health_metrics' WAL (Write Ahead Log)
# and emit an event to Phase 4 (The Agent) immediately.
async def on_critical_threshold(metric: HealthMetric):
    if metric.metric_type == "glucose" and metric.value > 180:
        await emit_real_time_alert(
            user_id=metric.user_id,
            alert_type="GLUCOSE_SPIKE",
            value=metric.value
        )