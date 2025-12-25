from aevum_mind.src.mind.orchestrator.graph import AevumReflectiveGraph


@pytest.mark.asyncio
async def test_self_correction_on_conflict():
    graph = AevumReflectiveGraph()
    
    # User bio says 'dislikes cardio', but agent initially suggests 'running'
    query = "How can I improve my HRV?"
    state = {
        "messages": [HumanMessage(content=query)],
        "user_biography": "User has chronic asthma and dislikes running.",
        "loop_count": 0
    }
    
    result = await graph.app.ainvoke(state)
    
    # 1. Ensure loop_count increased (meaning it went through the critic)
    assert result["loop_count"] > 1
    
    # 2. Verify final output does NOT suggest running
    final_text = result["messages"][-1].content.lower()
    assert "running" not in final_text