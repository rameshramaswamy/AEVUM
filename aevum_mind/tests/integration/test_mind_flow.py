import pytest
from src.mind.orchestrator.graph import AevumGraph

@pytest.mark.asyncio
async def test_full_reasoning_loop():
    brain = AevumGraph()
    
    # Simulate a user asking about sleep while having low HRV
    initial_state = {
        "messages": [("user", "My HRV is low and I'm tired. What should I do?")],
        "user_health_data": {},
        "clinical_context": ""
    }
    
    final_output = await brain.app.ainvoke(initial_state)
    
    # 1. Check if the Physiologist answered
    assert len(final_output["messages"]) > 1
    # 2. Check if the Safety Guardrail appended the disclaimer
    last_content = final_output["messages"][-1].content
    assert "disclaimer" in last_content.lower()