import pytest
from src.sentinel.guardrails.phi_scrubber import PHIScrubber

def test_scrubbing_removes_phi():
    pii_payload = {
        "user_name": "John Doe",
        "notes": "Patient can be reached at 555-123-4567 regarding his labs on 10/12/1985.",
        "glucose_value": 110
    }
    
    scrubbed = PHIScrubber.scrub_dict(pii_payload)
    
    # 1. Checks that phone and date are gone
    assert "555-123-4567" not in scrubbed["notes"]
    assert "[PHONE_REDACTED]" in scrubbed["notes"]
    assert "10/12/1985" not in scrubbed["notes"]
    
    # 2. Checks that non-PHI data (biomarker value) is preserved
    assert scrubbed["glucose_value"] == 110