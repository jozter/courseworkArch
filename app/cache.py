import json
from typing import Optional, Dict, Any
import redis
from .settings import settings

r = redis.Redis(host=settings.redis_host, port=settings.redis_port, decode_responses=True)

def cache_get(key: str) -> Optional[Dict[str, Any]]:
    val = r.get(key)
    if not val:
        return None
    return json.loads(val)

def cache_set(key: str, value: Dict[str, Any], ttl_seconds: int = 60) -> None:
    r.setex(key, ttl_seconds, json.dumps(value, ensure_ascii=False))
