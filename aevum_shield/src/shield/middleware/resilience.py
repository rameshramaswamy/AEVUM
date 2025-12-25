import time
import redis
from fastapi import HTTPException

class ShieldResilience:
    """
    Prevents 'Thundering Herd' problems using Redis-based 
    Rate Limiting and Circuit Breaking.
    """
    def __init__(self, redis_url: str):
        self.r = redis.from_url(redis_url)

    def check_rate_limit(self, user_id: str, limit: int = 10, window: int = 60):
        key = f"rate_limit:{user_id}"
        current = self.r.get(key)
        if current and int(current) > limit:
            raise HTTPException(status_code=429, detail="Too many health queries. Please wait.")
        
        pipe = self.r.pipeline()
        pipe.incr(key)
        pipe.expire(key, window)
        pipe.execute()