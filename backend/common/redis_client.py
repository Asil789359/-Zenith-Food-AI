import redis.asyncio as redis
import os
import json
from typing import Optional, Any

class RedisManager:
    def __init__(self):
        self.redis_url = os.getenv("REDIS_URL", "redis://redis:6379")
        self._redis: Optional[redis.Redis] = None

    async def connect(self):
        if not self._redis:
            self._redis = await redis.from_url(self.redis_url, decode_responses=True)

    async def disconnect(self):
        if self._redis:
            await self._redis.close()
            self._redis = None

    async def set_cache(self, key: str, value: Any, expire: int = 300):
        if not self._redis: await self.connect()
        await self._redis.set(key, json.dumps(value), ex=expire)

    async def get_cache(self, key: str) -> Optional[Any]:
        if not self._redis: await self.connect()
        data = await self._redis.get(key)
        return json.loads(data) if data else None

    async def publish(self, channel: str, message: Any):
        if not self._redis: await self.connect()
        await self._redis.publish(channel, json.dumps(message))

redis_manager = RedisManager()
