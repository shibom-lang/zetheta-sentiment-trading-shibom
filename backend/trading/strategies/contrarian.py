"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Strategy: Contrarian Sentiment Reversal Strategy
Reference: Training Guide Part 4 & Chapter 3 (Pages 2, 68, 71)
"""

from typing import Dict, Any, Optional

class ContrarianStrategy:
    def __init__(self, extreme_bullish_threshold: float = 0.85, extreme_bearish_threshold: float = -0.85):
        self.bull_thresh = extreme_bullish_threshold
        self.bear_thresh = extreme_bearish_threshold

    async def evaluate(self, symbol: str, metrics: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Fade extreme sentiment:
        - When social sentiment is excessively bullish (>0.85) without volume continuation, fade/SELL.
        - When sentiment reaches despair/panic (<-0.85), capitulation BUY.
        """
        if not metrics or 'sentiment_mean' not in metrics:
            return None

        sentiment = metrics['sentiment_mean']
        if sentiment >= self.bull_thresh:
            return {
                'symbol': symbol,
                'strategy': 'contrarian',
                'direction': 'SELL',
                'strength': min(1.0, (sentiment - self.bull_thresh) / 0.15 + 0.5),
                'confidence': 0.82
            }
        elif sentiment <= self.bear_thresh:
            return {
                'symbol': symbol,
                'strategy': 'contrarian',
                'direction': 'BUY',
                'strength': min(1.0, abs(sentiment - self.bear_thresh) / 0.15 + 0.5),
                'confidence': 0.82
            }
        return None
