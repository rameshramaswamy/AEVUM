@pytest.mark.asyncio
async def test_consensus_linkage():
    graph = AevumCollaborativeGraph()
    
    # Query that bridges sleep (Physiology) and blood sugar (Clinical)
    query = "Why is my fasting glucose high after a night of 4 hours sleep?"
    
    state = {
        "messages": [HumanMessage(content=query)],
        "user_biography": "History of pre-diabetes.",
        "user_health_data": {"sleep_hrs": 4, "fasting_glucose": 105}
    }
    
    result = await graph.app.ainvoke(state)
    
    # Verify the Synthesizer was called
    assistant_msgs = [m for m in result["messages"] if hasattr(m, 'name')]
    assert any(m.name == "synthesizer" for m in assistant_msgs)
    
    # Verify the synthesis mentions the link (Cortisol/Stress)
    last_msg = result["messages"][-1].content.lower()
    assert "cortisol" in last_msg or "insulin resistance" in last_msg