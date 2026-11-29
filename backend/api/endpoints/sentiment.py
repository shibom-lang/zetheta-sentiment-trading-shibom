"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

API Endpoint: Sentiment Analysis
Reference: Training Guide Page 53-54
"""

from fastapi import APIRouter, Query
from typing import Dict, Any, List
from backend.api.schemas import SentimentAnalyzeRequest, SentimentResponse
from backend.nlp.sentiment_classifier import AdvancedSentimentAnalyzer
from backend.streaming.redis_cache import redis_cache

router = APIRouter(prefix="/sentiment", tags=["Sentiment"])
analyzer = AdvancedSentimentAnalyzer()

@router.post("/analyze", response_model=SentimentResponse)
async def analyze_sentiment(payload: SentimentAnalyzeRequest):
    """
    Run multi-model ensemble sentiment classification on arbitrary financial text
    """
    result = analyzer.analyze_ensemble(payload.text)
    return SentimentResponse(**result)

@router.get("/current")
async def get_current_sentiment(symbol: str = Query(..., description="Ticker symbol")):
    """
    Get cached sentiment metrics for a specific ticker
    """
    cached = redis_cache.get_recent_sentiment(symbol)
    if not cached:
        # Default mock live reading
        return {
            'symbol': symbol,
            'score': 0.68,
            'label': 'positive',
            'confidence': 0.88,
            'volume': 1420
        }
    return {'symbol': symbol, **cached}

@router.get("/heatmap")
async def get_sentiment_heatmap():
    """
    Market Sentiment Heatmap across tracked assets
    """
    return [
        {'id': 'AAPL', 'data': [{'x': 'Sentiment', 'y': 0.72}, {'x': 'Volume', 'y': 0.85}]},
        {'id': 'TSLA', 'data': [{'x': 'Sentiment', 'y': 0.45}, {'x': 'Volume', 'y': 0.90}]},
        {'id': 'NVDA', 'data': [{'x': 'Sentiment', 'y': 0.88}, {'x': 'Volume', 'y': 0.95}]},
        {'id': 'BTC', 'data': [{'x': 'Sentiment', 'y': 0.65}, {'x': 'Volume', 'y': 0.80}]},
        {'id': 'ETH', 'data': [{'x': 'Sentiment', 'y': 0.52}, {'x': 'Volume', 'y': 0.70}]}
    ]
