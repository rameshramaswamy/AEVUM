from fastapi import FastAPI, Depends, HTTPException
from src.corpus.search.aggregator import ContextAggregator
from src.corpus.models.clinical import ReasoningPacket

app = FastAPI(title="AEVUM-CORPUS API", version="2.0.0")
aggregator = ContextAggregator()

@app.post("/v1/context/assemble", response_model=ReasoningPacket)
async def assemble_medical_context(user_data: dict):
    """
    Primary interface for the Phase 4 Agent.
    Combines user health state with medical literature.
    """
    try:
        packet = await aggregator.assemble_reasoning_packet(
            user_id=user_data["user_id"],
            lab_results=user_data["lab_results"]
        )
        return packet
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Context assembly failed: {str(e)}")