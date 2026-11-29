"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Streaming Layer: Redis Real-Time Cache
Reference: Training Guide Section 2.6 (Page 26)
"""

import time
import json
from typing import Dict, Any, Optional

class RedisCacheManager:
    """
    Real-time caching layer with automatic TTL expiration
    """
    def __init__(self):
        self._store: Dict[str, Any] = {}
        self._expiry: Dict[str, float] = {}
        self._counters: Dict[str, int] = {}

    def zadd(self, key: str, mapping: Dict[str, float]):
        self._clean_expired()
        if key not in self._store:
            self._store[key] = []
        for val, timestamp in mapping.items():
            self._store[key].append((val, timestamp))

    def hincrby(self, key: str, field: str, amount: int = 1) -> int:
        self._clean_expired()
        full_key = f"{key}:{field}"
        self._counters[full_key] = self._counters.get(full_key, 0) + amount
        return self._counters[full_key]

    def expire(self, key: str, ttl_seconds: int):
        self._expiry[key] = time.time() + ttl_seconds

    def get_recent_sentiment(self, symbol: str) -> Optional[Dict[str, Any]]:
        self._clean_expired()
        key = f"sentiment:{symbol}"
        if key in self._store and self._store[key]:
            last_item = self._store[key][-1][0]
            try:
                return json.loads(last_item)
            except Exception:
                return None
        return None

    def get_volume_count(self, symbol: str) -> int:
        self._clean_expired()
        full_key = f"volume:{symbol}:count"
        return self._counters.get(full_key, 0)

    def _clean_expired(self):
        now = time.time()
        expired_keys = [k for k, exp in self._expiry.items() if exp < now]
        for k in expired_keys:
            self._store.pop(k, None)
            self._expiry.pop(k, None)
            to_del_counters = [ck for ck in self._counters if ck.startswith(k)]
            for ck in to_del_counters:
                self._counters.pop(ck, None)

redis_cache = RedisCacheManager()
