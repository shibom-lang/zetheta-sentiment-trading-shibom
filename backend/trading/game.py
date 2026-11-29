"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Game Mechanics: Sentiment Monitoring & Divergence Challenge
Reference: Training Guide Chapter 2 (Pages 69-70)
"""

from typing import Dict, Any, List

class SentimentTradingGame:
    def __init__(self):
        self.challenges: List[Dict[str, Any]] = [
            {
                'id': 'chal-01',
                'ticker': 'NVDA',
                'current_sentiment_score': 0.78,
                'historical_sentiment': [0.45, 0.52, 0.61, 0.70, 0.78],
                'price_movement': 'falling', # Divergence!
                'correct_direction': 'BULLISH',
                'divergence_type': 'ACCUMULATION'
            },
            {
                'id': 'chal-02',
                'ticker': 'TSLA',
                'current_sentiment_score': -0.65,
                'historical_sentiment': [-0.10, -0.25, -0.40, -0.55, -0.65],
                'price_movement': 'rising', # Divergence!
                'correct_direction': 'BEARISH',
                'divergence_type': 'DISTRIBUTION'
            }
        ]

    def evaluate_player_prediction(
        self,
        challenge_id: str,
        predicted_direction: str,
        predicted_confidence: float
    ) -> Dict[str, Any]:
        """
        Score based on accuracy and confidence calibration (Pages 69-70)
        """
        chal = next((c for c in self.challenges if c['id'] == challenge_id), self.challenges[0])
        is_correct = (predicted_direction.upper() == chal['correct_direction'])

        score = 0
        if is_correct:
            score += 50
            if predicted_confidence >= 0.80:
                score += 50 # Bonus for confidence calibration
        else:
            score -= 25 # Penalty for incorrect prediction

        return {
            'challenge_id': challenge_id,
            'ticker': chal['ticker'],
            'predicted_direction': predicted_direction,
            'actual_direction': chal['correct_direction'],
            'divergence_type': chal['divergence_type'],
            'score': score,
            'is_correct': is_correct
        }
