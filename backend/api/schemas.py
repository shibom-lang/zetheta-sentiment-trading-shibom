"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List

class SentimentAnalyzeRequest(BaseModel):
    text: str = Field(..., example="AAPL is breaking out! Strong buy signal, this is going to the moon!")

class SentimentResponse(BaseModel):
    label: str
    score: float
    confidence: float
    is_sarcastic: bool
    individual_scores: Dict[str, float]

class SignalRequest(BaseModel):
    symbol: str = Field(..., example="AAPL")
    sentiment_score: float = Field(..., example=0.75)
    social_volume: int = Field(default=1500)

class TradeExecuteRequest(BaseModel):
    symbol: str
    action: str # BUY or SELL
    strength: float = 0.85
    confidence: float = 0.90
    current_price: float = 220.0
