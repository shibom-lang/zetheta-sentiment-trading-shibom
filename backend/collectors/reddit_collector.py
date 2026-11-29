"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Collector: Reddit Community Collector (r/wallstreetbets, r/stocks)
Reference: Training Guide Phase 1 (Pages 30-31)
"""

import uuid
from datetime import datetime
from typing import Dict, Any, List

class RedditCollector:
    def __init__(self):
        self.subreddits = ['wallstreetbets', 'stocks', 'investing', 'cryptocurrency']

    def create_mock_submission(self, subreddit: str, symbol: str, title: str, body: str) -> Dict[str, Any]:
        return {
            'platform': 'reddit',
            'post_id': f"rd-{uuid.uuid4().hex[:10]}",
            'author': f"redditor_{uuid.uuid4().hex[:4]}",
            'content': f"[{subreddit}] ${symbol} {title} - {body}",
            'created_at': datetime.utcnow().isoformat(),
            'score': 1250,
            'num_comments': 340,
            'subreddit': subreddit,
            'metrics': {'upvotes': 1250, 'awards': 5}
        }

    async def collect_subreddit_posts(self, symbol: str) -> List[Dict[str, Any]]:
        return [
            self.create_mock_submission('wallstreetbets', symbol, "DD on upcoming earnings", "Gamma squeeze potential is massive here."),
            self.create_mock_submission('stocks', symbol, "Quarterly revenue review", "Cash flows remain robust despite broader headwinds.")
        ]
