def test_smoothing_handles_gaps():
    metrics = [
        HealthMetric(timestamp="2023-10-27T10:00:00", value=60, user_id="u1", metric_type="hr", source="test"),
        HealthMetric(timestamp="2023-10-27T10:02:00", value=62, user_id="u1", metric_type="hr", source="test")
    ]
    # Gaps at 10:01:00
    smoothed = SignalProcessor.smooth_time_series(metrics, freq="1min")
    
    assert len(smoothed) == 3
    assert smoothed[1].value == 61.0 # Linear interpolation result