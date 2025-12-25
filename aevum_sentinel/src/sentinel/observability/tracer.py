import os
from langsmith import Client
from functools import wraps
import time

class SentinelTracer:
    def __init__(self):
        self.client = Client()
        self.project_name = os.getenv("LANGCHAIN_PROJECT", "Aevum_Production")

    def trace_reasoning(self, func):
        """Decorator to wrap Agent reasoning for LangSmith tracing."""
        @wraps(func)
        async def wrapper(*args, **kwargs):
            start_time = time.perf_counter()
            try:
                result = await func(*args, **kwargs)
                # In production, we send custom metadata to LangSmith
                # e.g. user_id (hashed), latency, success
                return result
            except Exception as e:
                # Log errors as failures in LangSmith
                raise e
        return wrapper