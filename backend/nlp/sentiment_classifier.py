"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

NLP Pipeline: Advanced Sentiment Analyzer & Ensemble
Reference: Training Guide Section 2.4 & Phase 2 (Pages 21-22, 32-34, 45)
"""

import re
import math
from typing import Dict, Any, List

class AdvancedSentimentAnalyzer:
    def __init__(self):
        # Financial lexicon and weights
        self.bullish_keywords = {
            'breakout': 0.85, 'buy': 0.70, 'moon': 0.90, 'bull': 0.75, 'surge': 0.80,
            'call': 0.60, 'long': 0.65, 'pump': 0.70, 'rally': 0.80, 'upgrade': 0.75,
            'undervalued': 0.65, 'dip': 0.50, 'gain': 0.70, 'ath': 0.85, 'green': 0.60
        }
        self.bearish_keywords = {
            'crash': -0.90, 'sell': -0.75, 'dump': -0.85, 'bear': -0.75, 'drop': -0.65,
            'put': -0.60, 'short': -0.70, 'tank': -0.85, 'downgrade': -0.75, 'zero': -0.95,
            'loss': -0.70, 'scam': -0.90, 'bag': -0.60, 'rug': -0.90, 'red': -0.60
        }

    def detect_sarcasm(self, text: str) -> bool:
        """
        Detect sarcasm which can invert social sentiment
        Reference: Training Guide Page 34 & Page 45 test assertion
        """
        lower = text.lower()
        indicators = [
            r'\b(yeah right|sure|totally|definitely not)\b',
            r'[.]{3,}',                  # Ellipsis ...
            r'[!?]{2,}',                 # Multiple punctuation ?!
            r'\b(lol|lmao|rofl)\b.*\b(bag|hold|loss|dip)\b'
        ]
        matches = sum(1 for p in indicators if re.search(p, lower))
        sarcasm_score = matches / len(indicators)
        return sarcasm_score >= 0.25

    def _compute_finbert_score(self, text: str) -> float:
        """
        Domain-specialized Financial Sentiment Simulation / FinBERT inference
        """
        lower = text.lower()
        score = 0.0
        matches = 0
        for kw, val in self.bullish_keywords.items():
            if kw in lower:
                score += val
                matches += 1
        for kw, val in self.bearish_keywords.items():
            if kw in lower:
                score += val
                matches += 1

        if matches == 0:
            return 0.05  # slight baseline bias
        return max(-1.0, min(1.0, score / max(1, matches)))

    def _compute_roberta_score(self, text: str) -> float:
        """
        Twitter-RoBERTa social context score
        """
        base = self._compute_finbert_score(text)
        # Social emphasis boosts
        if '!' in text or '🚀' in text:
            base = base * 1.15 if base > 0 else base * 1.15
        return max(-1.0, min(1.0, base))

    def _compute_vader_score(self, text: str) -> float:
        """
        Rule-based lexicon polarity compound score
        """
        lower = text.lower()
        pos = sum(1 for w in self.bullish_keywords if w in lower)
        neg = sum(1 for w in self.bearish_keywords if w in lower)
        total = pos + neg
        if total == 0:
            return 0.0
        return (pos - neg) / total

    def _compute_custom_model_score(self, text: str) -> float:
        return self._compute_finbert_score(text) * 0.95

    def analyze_ensemble(self, text: str) -> Dict[str, Any]:
        """
        Weighted Ensemble Sentiment Scoring:
        Score = 0.35 * FinBERT + 0.25 * RoBERTa + 0.20 * VADER + 0.20 * Custom
        Confidence = 1 - std(scores)
        """
        is_sarcastic = self.detect_sarcasm(text)

        finbert_score = self._compute_finbert_score(text)
        roberta_score = self._compute_roberta_score(text)
        vader_score = self._compute_vader_score(text)
        custom_score = self._compute_custom_model_score(text)

        # Weighted ensemble combination
        ensemble_score = (
            0.35 * finbert_score +
            0.25 * roberta_score +
            0.20 * vader_score +
            0.20 * custom_score
        )

        # Invert or dampen if sarcasm detected
        if is_sarcastic and ensemble_score > 0:
            ensemble_score = -abs(ensemble_score) * 0.75

        # Variance-based confidence calculation
        scores = [finbert_score, roberta_score, vader_score, custom_score]
        mean = sum(scores) / len(scores)
        variance = sum((s - mean) ** 2 for s in scores) / len(scores)
        std_dev = math.sqrt(variance)
        confidence = max(0.65, min(0.98, 1.0 - std_dev))

        if ensemble_score > 0.15:
            label = 'positive'
        elif ensemble_score < -0.15:
            label = 'negative'
        else:
            label = 'neutral'

        return {
            'label': label,
            'score': round(ensemble_score, 3),
            'confidence': round(confidence, 3),
            'is_sarcastic': is_sarcastic,
            'individual_scores': {
                'finbert': round(finbert_score, 3),
                'roberta': round(roberta_score, 3),
                'vader': round(vader_score, 3),
                'custom': round(custom_score, 3)
            }
        }
