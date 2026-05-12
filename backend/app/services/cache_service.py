import redis
import json

class CacheService:
    def __init__(self):
        self.client = redis.Redis(
            host='redis',
            port=6379,
            decode_responses=True
        )

    def get(self, key):
        value = self.client.get(key)

        if value:
            return json.loads(value)

        return None

    def set(self, key, value):
        self.client.set(
            key,
            json.dumps(value),
            ex=3600
        )