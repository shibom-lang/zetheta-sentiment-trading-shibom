# ZeTheta Social Sentiment Trading Engine — API Documentation
**CIN:** U62012MH2023PTC410415  
**Confidentiality:** Strictly Private & Confidential

## 1. Overview
The Social Sentiment Trading API is built with high-performance asynchronous Python (FastAPI). It delivers real-time sentiment metrics, trading signal alerts, portfolio execution, and performance analytics.

## 2. Base URL
`http://localhost:8000` or `https://api.sentiment-trading.private`

## 3. Endpoints

### 3.1 Sentiment Analysis
- **POST `/sentiment/analyze`**
  - Analyzes arbitrary social text using the 4-model weighted ensemble (FinBERT, RoBERTa, VADER, Custom).
  - *Request Body:* `{"text": "AAPL breaking out to the moon!"}`
  - *Response:* `{"label": "positive", "score": 0.78, "confidence": 0.92, "is_sarcastic": false, "individual_scores": {...}}`
- **GET `/sentiment/current?symbol=AAPL`**
  - Retrieves real-time rolling sentiment score, velocity, and volume metrics from Redis cache.
- **GET `/sentiment/heatmap`**
  - Returns cross-asset sentiment matrix across tracked equities and cryptocurrencies.

### 3.2 Trading Signals
- **GET `/signals/active`**
  - Returns currently active high-confidence trading signals.
- **POST `/signals/generate`**
  - Triggers on-demand evaluation of multi-factor composite signal.

### 3.3 Trading & Execution
- **POST `/trading/execute`**
  - Validates pre-trade risk controls and executes trade via Kelly Criterion position sizing.
  - *Request Body:* `{"symbol": "NVDA", "action": "BUY", "strength": 0.88, "confidence": 0.92, "current_price": 220.0}`
- **GET `/trading/positions`**
  - Returns open positions, leverage margins, and live unrealized P&L.
- **GET `/trading/history`**
  - Immutable execution audit trail.

### 3.4 Telemetry & Metrics
- **GET `/metrics`**
  - Prometheus scrape endpoint with latency histograms, processed post counters, and portfolio gauges.
- **WebSocket `/stream`**
  - Real-time continuous WebSocket feed for terminal charts and signal alerts.
