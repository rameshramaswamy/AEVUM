def test_metabolic_variability_logic():
    # Simulate unstable glucose
    metrics = [
        HealthMetric(value=80, metric_type="glucose", user_id="u1", timestamp=datetime.now(), source="d"),
        HealthMetric(value=180, metric_type="glucose", user_id="u1", timestamp=datetime.now(), source="d"),
        HealthMetric(value=60, metric_type="glucose", user_id="u1", timestamp=datetime.now(), source="d")
    ]
    
    stats = MetabolicAggregator.calculate_glucose_stats(metrics)
    
    assert stats["mean"] == 106.67
    assert stats["cv"] > 40  # Highly variable
    assert stats["tir"] == 33.33 # Only 1 in 3 in range