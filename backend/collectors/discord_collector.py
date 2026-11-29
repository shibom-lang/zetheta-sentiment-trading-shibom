"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Collector: Discord Webhook & Trading Community Bot
Reference: Training Guide Part 2 (Page 1)
"""

import uuid
from datetime import datetime
from typing import Dict, Any

class DiscordCollector:
    def __init__(self):
        self.channel_name = "vip-crypto-signals"

    def create_mock_message(self, symbol: str, alert_text: str) -> Dict[str, Any]:
        return {
            'platform': 'discord',
            'post_id': f"ds-{uuid.uuid4().hex[:10]}",
            'author': 'WhaleAlertsBot',
            'content': f"[Discord #{self.channel_name}] ${symbol} ALERT: {alert_text}",
            'created_at': datetime.utcnow().isoformat(),
            'metrics': {'reactions': 88}
        }
