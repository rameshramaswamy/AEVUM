def test_normalization_engine_mapping():
    engine = NormalizationEngine()
    mock_dexcom = {"egvs": [{"systemTime": "2023-10-27T10:00:00", "value": 110, "unit": "mg/dL"}]}
    
    results = engine.normalize("dexcom", "user_test", mock_dexcom)
    
    assert len(results) == 1
    assert results[0].value == 110.0
    assert results[0].source == "dexcom"