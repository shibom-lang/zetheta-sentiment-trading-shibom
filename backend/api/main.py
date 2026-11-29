"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

FastAPI Main Application & Gateway
Reference: Training Guide Page 47, 50, 53
"""

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response, JSONResponse
import asyncio
import json
import time

from prometheus_client import Counter, Gauge, Histogram, generate_latest, CONTENT_TYPE_LATEST

from backend.api.endpoints.sentiment import router as sentiment_router
from backend.api.endpoints.signals import router as signals_router
from backend.api.endpoints.trading import router as trading_router
from backend.api.endpoints.analytics import router as analytics_router
from backend.streaming.stream_processor import StreamProcessor

app = FastAPI(
    title="ZeTheta Social Sentiment Trading Engine",
    description="Institutional Real-Time Social Media Sentiment Analytics & Execution System",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Prometheus Metrics Definitions (Page 50 of Guide)
posts_processed = Counter(
    'sentiment_posts_processed_total',
    'Total number of social posts processed',
    ['platform']
)
sentiment_score_gauge = Gauge(
    'sentiment_score_current',
    'Current sentiment score',
    ['symbol']
)
signal_generated = Counter(
    'trading_signals_generated_total',
    'Total trading signals generated',
    ['symbol', 'direction']
)
processing_latency = Histogram(
    'sentiment_processing_latency_seconds',
    'Latency of sentiment analysis',
    buckets=[0.1, 0.25, 0.5, 1.0, 2.5, 5.0]
)
trades_executed = Counter(
    'trades_executed_total',
    'Total trades executed',
    ['symbol', 'action', 'status']
)
portfolio_value = Gauge(
    'portfolio_value_usd',
    'Current portfolio value in USD'
)

# Mount Routers
app.include_router(sentiment_router)
app.include_router(signals_router)
app.include_router(trading_router)
app.include_router(analytics_router)

stream_processor = StreamProcessor()

@app.get("/")
async def root():
    return {
        "organization": "ZeTheta Algorithms Private Limited",
        "system": "Social Sentiment Trading Engine",
        "status": "OPERATIONAL",
        "sla": "99.95%",
        "confidentiality": "STRICTLY PROPRIETARY"
    }

@app.get("/metrics")
async def metrics():
    """
    Prometheus telemetry endpoint
    """
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)

@app.websocket("/stream")
async def websocket_endpoint(websocket: WebSocket):
    """
    Real-time streaming WebSocket endpoint for Terminal Dashboard
    """
    await websocket.accept()
    try:
        symbols = ['AAPL', 'TSLA', 'NVDA', 'BTC', 'SPY']
        while True:
            for s in symbols:
                # Emit simulated real-time stream packet
                sentiment_data = {
                    'type': 'sentiment',
                    'symbol': s,
                    'score': round(0.50 + 0.35 * (hash(time.time() + hash(s)) % 100) / 100.0, 2),
                    'volume': 1200 + int((time.time() % 60) * 15),
                    'timestamp': time.time()
                }
                await websocket.send_text(json.dumps(sentiment_data))
                await asyncio.sleep(0.5)
    except WebSocketDisconnect:
        pass
