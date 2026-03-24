from __future__ import annotations

import json
import logging
from typing import Any

import redis

from backend.config import get_settings

logger = logging.getLogger(__name__)


def get_redis_client() -> redis.Redis:
    settings = get_settings()
    if not settings.REDIS_HOST:
        raise RuntimeError("Chưa cấu hình REDIS_HOST")
    return redis.Redis(
        host=settings.REDIS_HOST,
        port=settings.REDIS_PORT,
        decode_responses=True,
    )


class RedisCache:
    def __init__(self) -> None:
        self._client = get_redis_client()

    def get_json(self, key: str) -> Any | None:
        val = self._client.get(key)
        if val is None:
            return None
        try:
            return json.loads(val)
        except Exception:
            logger.exception("Redis JSON parse failed for key=%s", key)
            return None

    def set_json(self, key: str, value: Any, ttl_seconds: int | None = None) -> None:
        payload = json.dumps(value, ensure_ascii=False)
        if ttl_seconds is None:
            self._client.set(key, payload)
        else:
            self._client.set(key, payload, ex=ttl_seconds)

