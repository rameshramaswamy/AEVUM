from aevum_nexus.src.nexus.core.database import AsyncSessionLocal
from src.nexus.tasks.celery_app import celery_app
from src.nexus.normalization.engine import NormalizationEngine
from src.nexus.processing.deduplication import DeDuplicator
from src.nexus.persistence.repositories import HealthRepository
from src.nexus.persistence.manager import NexusPersistence
import logging
from google.cloud import pubsub_v1

logger = logging.getLogger(__name__)

@celery_app.task(bind=True, max_retries=3)
def process_provider_sync(self, user_id: str, provider: str, raw_payload: dict):
    """
    Enterprise Pipeline: Ingest -> Normalize -> Deduplicate -> Persist
    """
    try:
        persistence = NexusPersistence()
        repo = HealthRepository(persistence.engine)

        # 1. Normalization (e.g., Apple Health JSON -> UHS)
        metrics = NormalizationEngine.normalize(provider, user_id, raw_payload)
        
        # 2. Application-Layer Deduplication (Remove redundancy in the batch)
        clean_metrics = DeDuplicator.purge_batch_duplicates(metrics)
        
        # 3. Persistence (Database-Layer UPSERT for cross-batch integrity)
        repo.upsert_metrics(clean_metrics)
        
        return {"status": "success", "processed": len(clean_metrics)}

    except Exception as exc:
        raise self.retry(exc=exc, countdown=60)
    

@celery_app.task(
    bind=True, 
    max_retries=5, 
    acks_late=True, # Ensure task isn't lost if worker crashes
    prefetch_limit=1
)
async def process_provider_sync_v2(self, user_id: str, provider: str, raw_payload: dict):
    """
    Production logic with async database handling and structured error recovery.
    """
    try:
        # 1. Normalize
        metrics = NormalizationEngine.normalize(provider, user_id, raw_payload)
        
        # 2. Scoped Async Session for Database IO
        async with AsyncSessionLocal() as session:
            repo = HealthRepository(session)
            await repo.batch_upsert(metrics)
            
        logger.info(f"Sync complete for {user_id} via {provider}. Metrics: {len(metrics)}")
        
    except Exception as exc:
        logger.error(f"Critical Ingestion Failure: {exc}", exc_info=True)
        # Exponential backoff: 2, 4, 8, 16... minutes
        raise self.retry(exc=exc, countdown=2 ** self.request.retries * 60)
    
async def notify_reasoning_engine(user_id: str, metric_type: str):
    """
    Notifies the AI that fresh data has arrived for an active intervention.
    """
    publisher = pubsub_v1.PublisherClient()
    topic_path = publisher.topic_path(settings.PROJECT_ID, "data-arrival-events")
    
    data = json.dumps({"user_id": user_id, "type": metric_type}).encode("utf-8")
    publisher.publish(topic_path, data)