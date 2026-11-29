"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Strategy: Momentum Trading Strategy
Reference: Training Guide Section 2.5 (Page 24)
"""

from typing import Dict, Any, Optional

class MomentumStrategy:
    def __init__(self, threshold: float = 0.30):
        self.threshold = threshold

    async def evaluate(self, symbol: str, metrics: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Generate signal based on sentiment momentum
        """
        if not metrics or 'sentiment_momentum' not in metrics:
            return None

        momentum = metrics['sentiment_momentum']
        corr = metrics.get('sentiment_volume_correlation', 0.0)

        if momentum > self.threshold:
            return {
                'symbol': symbol,
                'strategy': 'momentum',
                'direction': 'BUY',
                'strength': min(momentum / self.threshold, 1.0),
                'confidence': round(min(0.95, 0.70 + (0.30 * max(0.0, corr))), 3)
            }
        elif momentum < -self.threshold:
            return {
                'symbol': symbol,
                'strategy': 'momentum',
                'direction': 'SELL',
                'strength': min(abs(momentum) / self.threshold, 1.0),
                'confidence': round(min(0.95, 0.70 + (0.30 * abs(corr))), 3)
            }

        return None
