import pytest
from src.mind.orchestrator.router import MindSupervisor

@pytest.mark.asyncio
async def test_routing_logic():
    supervisor = MindSupervisor()
    
    # Test 1: Clinical
    state_cl = {"messages": [HumanMessage(content="What does my high ApoB mean?")]}
    res_cl = await supervisor.route(state_cl)
    assert res_cl == "clinical_expert"
    
    # Test 2: Simulation
    state_sim = {"messages": [HumanMessage(content="What if I lose 5kg, how will it affect my glucose?")]}
    res_sim = await supervisor.route(state_sim)
    assert res_sim == "simulator"