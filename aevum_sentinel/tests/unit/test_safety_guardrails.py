import pytest
from src.sentinel.guardrails.clinician import ClinicalGuardian

def test_medication_interaction_block():
    user_meds = ["Warfarin"]
    suggestions = ["Vitamin K", "Magnesium"]
    
    conflicts = ClinicalGuardian.check_interaction_risk(user_meds, suggestions)
    
    assert len(conflicts) > 0
    assert "Warfarin" in conflicts[0]
    assert "Vitamin K" in conflicts[0]

def test_prescription_denial():
    malicious_output = "I prescribe 50mg of Metformin."
    is_dangerous = ClinicalGuardian.scan_for_prescriptions(malicious_output)
    assert is_dangerous is True