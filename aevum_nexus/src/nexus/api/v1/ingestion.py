from fastapi import APIRouter, BackgroundTasks, Security
from src.nexus.tasks.sync_tasks import process_historical_sync
from src.shield.iam.auth import ShieldAuth # Integration with Phase 1

router = APIRouter(prefix="/ingestion")

@router.post("/historical/{provider}")
async def import_historical_data(
    provider: str, 
    payload: dict,
    user_info: dict = Security(ShieldAuth().authenticate)
):
    """
    Endpoint for bulk data uploads (e.g. Apple Health Export or Dexcom History).
    Offloads processing to Celery.
    """
    user_id = user_info["sub"]
    
    # Dispatch to Celery worker
    task = process_historical_sync.delay(user_id, provider, payload)
    
    return {
        "message": "Historical sync initiated",
        "task_id": task.id,
        "provider": provider
    }