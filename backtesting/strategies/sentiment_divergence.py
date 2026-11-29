class SentimentDivergenceStrategy:
    """Trades price-sentiment divergence using Kelly Criterion position sizing"""
    def evaluate(self, price_change: float, sentiment_score: float) -> str:
        if price_change < -0.02 and sentiment_score > 0.70:
            return "ACCUMULATION_BUY"
        elif price_change > 0.02 and sentiment_score < -0.70:
            return "DISTRIBUTION_SELL"
        return "HOLD"
