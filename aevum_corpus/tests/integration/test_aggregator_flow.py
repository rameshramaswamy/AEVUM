import pytest
from src.corpus.search.aggregator import ContextAggregator

@pytest.mark.asyncio
async def test_full_context_assembly():
    aggregator = ContextAggregator()
    
    # Mock user lab results
    mock_labs = [
        {"marker": "ApoB", "value": 110},      # This is 'high'
        {"marker": "Vitamin D", "value": 65}   # This is 'optimal'
    ]
    
    packet = await aggregator.assemble_reasoning_packet("user_001", mock_labs)
    
    # Assertions
    assert packet["user_id"] == "user_001"
    # ApoB should trigger status 'high'
    apob_finding = next(f for f in packet["clinical_findings"] if f["marker"] == "ApoB")
    assert apob_finding["status"] == "high"
    
    # Check that literature was actually pulled (if Vector DB is seeded)
    # assert len(packet["medical_literature_context"]) > 0