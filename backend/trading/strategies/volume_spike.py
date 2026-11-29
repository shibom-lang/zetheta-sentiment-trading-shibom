"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Strategy: Social Volume Spike Strategy
Reference: Training Guide Section 2.5 (Page 22, 37)
"""

from typing import Dict, Any, Optional

class VolumeSpikeStrategy:
    def __init__(self, spike_threshold: float = 2.0):
        self.spike_threshold = spike_threshold

    async def evaluate(self, symbol: str, metrics: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Detect unusual surges in social conversation (breakouts)
        """
        if not metrics or 'volume_spike' not in metrics:
            return None

        spike = metrics['volume_spike']
        sentiment = metrics.get('sentiment_mean', 0.0)

        if spike >= self.spike_threshold and abs(sentiment) > 0.15:
            direction = 'BUY' if sentiment > 0 else 'SELL'
            return {
                'symbol': symbol,
                'strategy': 'volume_spike',
                'direction': direction,
                'strength': min(1.0, spike / 4.0),
                'confidence': 0.88
            }
        return None
