import os
from celery import Celery

# Enterprise config: Using RabbitMQ as broker, Redis as result backend
celery_app = Celery(
    "aevum_nexus_tasks",
    broker=os.getenv("CELERY_BROKER_URL", "pyamqp://guest@localhost//"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/0")
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=3600, # 1 hour max for huge historical imports
)