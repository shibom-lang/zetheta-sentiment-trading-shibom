# ZeTheta Social Sentiment Trading Engine — System Architecture
**CIN:** U62012MH2023PTC410415  
**Confidentiality:** Strictly Private & Confidential

## 1. System Overview

```
                      [ Social Data Sources ]
           (Twitter API v2, Reddit PRAW, StockTwits, Discord)
                                  │
                                  ▼
                     [ Data Collection Service ]
                   (Rotating Proxies, PII Redaction)
                                  │
                                  ▼
               [ Apache Kafka Stream: 10K+ msg/sec ]
                                  │
            ┌─────────────────────┴─────────────────────┐
            ▼                                           ▼
 [ Real-Time NLP Pipeline ]                    [ InfluxDB / MinIO ]
 (FinBERT, RoBERTa, VADER)                     (Historical Archive)
            │
            ▼
 [ Multi-Factor Signal Generator ] ◄── [ Redis Cache (1 hr TTL) ]
 (Sentiment + Volume + Momentum)
            │
            ▼
   [ Risk Management Engine ]
 (Kelly Sizing, -2% Loss Limit, VIX<30)
            │
            ▼
  [ Trading Execution Engine ] ─────► [ PostgreSQL (ACID Ledger) ]
  (Alpaca, Interactive Brokers)
            │
            ▼
 [ High-Performance Trading Terminal (HTML5 / Canvas / WebSockets) ]
```

## 2. Core Components

1. **Ingestion Layer:** Asynchronous collectors streaming from social APIs with automated backoff, rate limiting, and spam filtering.
2. **NLP Engine:** Sarcasm detection regex engine paired with a 4-model weighted ensemble (87%+ domain accuracy).
3. **Signal Generation:** Multi-factor combination engine with Z-score normalized sentiment and volume anomaly ratios.
4. **Risk Manager:** Strict circuit breaker rules including -2% daily loss limit, max 10 positions, and Kelly Criterion sizing.
5. **Storage Layer:** PostgreSQL for transactional ledger and user profiles; Redis for sub-millisecond hot caching; InfluxDB for time-series sentiment metrics.
