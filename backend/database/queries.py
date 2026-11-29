"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation
"""

from typing import Dict, Any, List, Optional
import uuid
from datetime import datetime

class InMemoryDatabase:
    """
    High-performance in-memory repository for real-time operations,
    mirroring the PostgreSQL schema for local testing and zero-external-dependency execution.
    """
    def __init__(self):
        self.social_posts: Dict[str, Dict[str, Any]] = {}
        self.sentiment_records: Dict[str, Dict[str, Any]] = {}
        self.extracted_entities: List[Dict[str, Any]] = []
        self.trading_signals: List[Dict[str, Any]] = []
        self.executed_trades: List[Dict[str, Any]] = []
        self.influencers: Dict[str, Dict[str, Any]] = {}

    def insert_post(self, post_data: Dict[str, Any]) -> str:
        post_id = str(post_data.get('id', uuid.uuid4()))
        post_record = {
            'id': post_id,
            'platform': post_data.get('platform', 'unknown'),
            'post_id': post_data.get('post_id', f'ext-{uuid.uuid4().hex[:8]}'),
            'author': post_data.get('author', 'anonymous'),
            'content': post_data.get('content', ''),
            'created_at': post_data.get('created_at', datetime.utcnow().isoformat()),
            'collected_at': datetime.utcnow().isoformat(),
            'engagement_score': post_data.get('engagement_score', 0),
            'is_verified': post_data.get('is_verified', False),
            'metadata': post_data.get('metrics', {})
        }
        self.social_posts[post_id] = post_record
        return post_id

    def insert_sentiment(self, post_id: str, sentiment: Dict[str, Any]) -> str:
        s_id = str(uuid.uuid4())
        record = {
            'id': s_id,
            'post_id': post_id,
            'sentiment_score': sentiment.get('score', 0.0),
            'sentiment_label': sentiment.get('label', 'neutral'),
            'confidence': sentiment.get('confidence', 1.0),
            'model_version': 'ensemble_v1',
            'analyzed_at': datetime.utcnow().isoformat()
        }
        self.sentiment_records[s_id] = record
        return s_id

    def record_signal(self, signal: Dict[str, Any]) -> str:
        sig_id = str(uuid.uuid4())
        record = {
            'id': sig_id,
            **signal,
            'generated_at': datetime.utcnow().isoformat()
        }
        self.trading_signals.append(record)
        return sig_id

    def record_trade(self, trade: Dict[str, Any]) -> str:
        trade_id = str(uuid.uuid4())
        record = {
            'id': trade_id,
            **trade,
            'executed_at': datetime.utcnow().isoformat()
        }
        self.executed_trades.append(record)
        return trade_id

    def get_recent_signals(self, limit: int = 50) -> List[Dict[str, Any]]:
        return list(reversed(self.trading_signals[-limit:]))

    def get_recent_trades(self, limit: int = 50) -> List[Dict[str, Any]]:
        return list(reversed(self.executed_trades[-limit:]))

db_instance = InMemoryDatabase()
