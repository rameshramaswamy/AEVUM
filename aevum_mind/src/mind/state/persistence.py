from langgraph.checkpoint.redis import RedisSaver
import redis.asyncio as redis

class MindStateStore:
    """
    Enterprise-grade Redis Checkpointer.
    Allows for long-running, multi-day reasoning tasks and session recovery.
    """
    def __init__(self, redis_url: str):
        self.pool = redis.ConnectionPool.from_url(redis_url)
        self.checkpointer = RedisSaver(redis.Redis(connection_pool=self.pool))

    def get_checkpointer(self):
        return self.checkpointer