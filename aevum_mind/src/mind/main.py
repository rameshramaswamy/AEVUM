from fastapi import FastAPI, Header, BackgroundTasks
from src.mind.orchestrator.graph import ProductionAevumMind
from src.mind.core.telemetry import MindObservability

app = FastAPI(title="AEVUM MIND Engine")
brain = ProductionAevumMind(redis_url="redis://localhost:6379")

@app.post("/v1/reason")
async def process_health_query(
    query: str, 
    x_thread_id: str = Header(...),
    background_tasks: BackgroundTasks = None
):
    """
    Enterprise Endpoint:
    1. Resumes state from Redis based on Thread-ID.
    2. Executes multi-agent reasoning.
    3. Tracks performance telemetry.
    """
    # 1. Check if user's biomarkers have changed since last reasoning
    current_hash = await nexus_client.get_data_hash(user_id)
    
    # 2. Check Semantic Cache (Redis)
    cached_insight = await semantic_cache.get_reasoning(query, current_hash)
    if cached_insight:
        return {"insight": cached_insight, "source": "cache"}

    result, telemetry = await MindObservability.run_traced_query(
        brain.app, x_thread_id, query
    )
    
    # Log telemetry in background for Phase 5 BigQuery
    return {
        "insight": result["messages"][-1].content,
        "telemetry": telemetry
    }