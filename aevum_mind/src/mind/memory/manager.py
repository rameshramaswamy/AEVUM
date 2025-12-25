import redis
import json
from langchain_core.messages import messages_from_dict, messages_to_dict

class MindMemory:
    def __init__(self, redis_url: str):
        self.client = redis.from_url(redis_url)

    def save_session(self, session_id: str, messages: list):
        """Persists chat history to Redis."""
        data = json.dumps(messages_to_dict(messages))
        self.client.set(f"session:{session_id}", data, ex=3600) # 1 hour expiry

    def load_session(self, session_id: str) -> list:
        """Retrieves chat history."""
        data = self.client.get(f"session:{session_id}")
        if data:
            return messages_from_dict(json.loads(data))
        return []