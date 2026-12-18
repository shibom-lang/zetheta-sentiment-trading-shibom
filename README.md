# ZeTheta Project 2 — Social Sentiment Trading Platform

> **STRICTLY CONFIDENTIAL — PROPRIETARY PROPERTY OF ZETHETA ALGORITHMS PRIVATE LIMITED**  
> **Company:** ZeTheta Algorithms Private Limited  
> **CIN:** U62012MH2023PTC410415  
> **Registered Office:** F2307 Oberoi Splendor JVLR, Mumbai – 400060, Maharashtra, India  
> **Specification:** `docs/452520B_Social-Sentiment-Trading-Platform.pdf` (72 Pages)  
> **Handover & Review Contact:** `@ZethetaIntern`

---

## 1. System Architecture Diagram

![ZeTheta System Architecture](docs/architecture_diagram.png)

```mermaid
flowchart LR
    subgraph Ingestion ["1. Multi-Platform Ingestion"]
        X["Twitter/X Collector"]
        RD["Reddit Collector"]
        ST["StockTwits & Discord"]
        SN["StockNet Corpus (119,844 Tweets)"]
    end

    subgraph Streaming ["2. Streaming & Cache"]
        KF["Apache Kafka Consumer (47k+ msg/s)"]
        RD_CACHE["Redis Sentiment ZSet & Volume Cache"]
    end

    subgraph NLP ["3. NLP & ML Ensemble"]
        PP["Text Cleaning & Ticker NER"]
        FIN["FinBERT / Logistic / RF / XGBoost"]
        SARC["Sarcasm Inversion & Emotion Weights"]
    end

    subgraph AlphaRisk ["4. Alpha Signal & Kelly Risk"]
        SIG["Multi-Factor Alpha Composite"]
        KELLY["Fractional Kelly Sizing (Cap <= 25%)"]
        CB["-5% Daily Loss & VIX > 30 Breaker"]
    end

    subgraph Delivery ["5. Execution, Backtesting & UI"]
        API["FastAPI Service & WebSocket"]
        BT["3-Year Real OHLCV Backtester"]
        UI["Retina Interactive Terminal (90 Assets)"]
    end

    Ingestion --> Streaming --> NLP --> AlphaRisk --> Delivery
```

---

## 2. Exact Section 2.7 Repository Architecture (Spec Pages 26–29)

Every module strictly mirrors the official ZeTheta repository blueprint:

```text
zetheta-sentiment-trading-platform/
├── .github/
│   ├── workflows/
│   │   ├── test.yml                  # Python automated test suite CI
│   │   ├── deploy.yml                # FastAPI microservice container build
│   │   └── ml-training.yml           # Scheduled weekly model retraining & evaluation
│   └── CODEOWNERS                    # @ZethetaIntern review enforcement
├── backend/
│   ├── api/
│   │   ├── main.py                   # FastAPI application entrypoint
│   │   ├── endpoints/                # sentiment.py, signals.py, trading.py, analytics.py
│   │   ├── middleware/               # auth.py (JWT verification)
│   │   └── schemas/                  # Pydantic v2 request/response contracts
│   ├── collectors/                   # twitter, reddit, stocktwits, discord collectors
│   ├── nlp/
│   │   ├── preprocessing.py          # Cashtag normalization & spam filtering
│   │   ├── sentiment_classifier.py   # Ensemble scoring + sarcasm inversion
│   │   ├── entity_extractor.py       # Financial NER for ticker symbols
│   │   └── models/                   # NLP model loaders
│   ├── trading/
│   │   ├── signal_generator.py       # Multi-factor weighted alpha generator
│   │   ├── strategies/               # contrarian.py, influencer.py, momentum.py, volume_spike.py
│   │   ├── risk_manager.py           # Fractional Kelly sizing, VIX & daily loss breaker
│   │   ├── executor.py               # Simulated & Alpaca order router
│   │   └── game.py                   # Chapter 3 Sentiment Divergence Challenge engine
│   ├── streaming/                    # kafka_consumer.py, stream_processor.py, redis_cache.py
│   ├── database/                     # schema.sql, migrations/001_initial.sql, models.py, queries.py
│   └── tests/                        # Unit, signal, risk, and throughput tests
├── frontend/
│   ├── public/
│   │   └── index.html                # Institutional 90-Asset Terminal (Retina Canvas + All 87 StockNet + BTC/NVDA/TSLA)
│   ├── src/
│   │   ├── components/               # SentimentDashboard/, TradingSignals/, SocialFeed/, Analytics/
│   │   ├── hooks/                    # useSentimentStream.ts
│   │   ├── services/                 # apiClient.ts
│   │   └── store/                    # sentimentStore.ts
│   ├── index.html
│   └── package.json
├── ml_training/
│   ├── datasets/
│   │   ├── stocknet_financial_tweets.csv  # 18.04 MB | 119,844 real StockNet tweets (87 S&P 500 tickers)
│   │   ├── historical_prices_3yr.csv      # 226 KB | 4,109 real 3-yr daily OHLCV bars (Yahoo Finance)
│   │   └── README.md                      # Exact dataset sources, schemas & citation URLs
│   ├── notebooks/
│   │   ├── data_exploration.ipynb         # Executed EDA across 119,844 tweets & 3-yr prices
│   │   ├── model_training.ipynb           # Executed NLP + XGBoost/RF/LR training & ROC-AUC
│   │   └── backtesting.ipynb              # Executed 3-yr walk-forward strategy backtest
│   ├── scripts/
│   │   ├── fine_tune_bert.py              # Reads StockNet corpus & writes finbert_config.json
│   │   ├── train_ensemble.py              # Trains TF-IDF + LR + RF + XGBoost ensemble & saves artifacts
│   │   └── evaluate_model.py              # Evaluates persisted sentiment_ensemble.pkl metrics
│   └── models/                            # sentiment_ensemble.pkl, training_metrics.json, finbert_config.json
├── backtesting/
│   ├── engine.py                          # SentimentBacktester simulation engine
│   ├── data_loader.py                     # Real CSV loader for historical_prices_3yr & StockNet
│   ├── strategies/                        # sentiment_divergence.py
│   └── reports/                           # ZeTheta_Social_Sentiment_Trading_Engine_Project_Report.pdf
├── infrastructure/
│   ├── docker/                            # Dockerfile.backend, Dockerfile.frontend, Dockerfile.ml
│   ├── kubernetes/                        # sentiment-api-deployment.yaml
│   ├── terraform/                         # main.tf
│   └── monitoring/                        # grafana_dashboard.json
├── scripts/
│   ├── setup.sh                           # Environment & Python dependency setup
│   ├── deploy.sh                          # Docker Compose orchestration launcher
│   ├── start_collectors.sh                # Collector verification launcher
│   └── run_tests.sh                       # Automated verification entrypoint
├── docs/
│   ├── 452520B_Social-Sentiment-Trading-Platform.pdf
│   ├── API.md / API_DOCUMENTATION.md
│   ├── ARCHITECTURE.md
│   ├── NLP_MODELS.md
│   ├── TRADING_STRATEGIES.md
│   ├── HANDOVER_CHECKLIST.md
│   └── postman_collection.json
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
├── run_tests.py
└── README.md
```

---

## 3. Core Formulas Implemented

1. **Multi-Factor Alpha Composite:**
   $$\text{Signal Score} = 0.30 \cdot S_{\text{sentiment}} + 0.25 \cdot S_{\text{volume}} + 0.25 \cdot S_{\text{momentum}} + 0.20 \cdot S_{\text{influencer}}$$
2. **Contrarian Reversal Signal:** Triggers `SELL` override when crowd bullish consensus exceeds `95%`.
3. **Fractional Kelly Position Sizing:**
   $$f^* = \min\left(0.25,\ \frac{p \cdot b - (1 - p)}{b}\right)$$
4. **Hard Circuit Breakers:** Halts trading at `-5%` daily portfolio drawdown (`-2%` configurable threshold) or `VIX > 30`.

---

## 4. Verified Data, Training & Test Metrics

### A. Real Historical Corpus & Walk-Forward Backtest (Executed Notebooks)
* **Tweet Corpus:** `ml_training/datasets/stocknet_financial_tweets.csv` — **119,844 real tweets** across **87 S&P 500 tickers** (`GOOG`, `AMZN`, `AAPL`, `MSFT`, `WMT`, `FB`, `JPM`, etc.) from `yumoxu/stocknet-dataset`.
* **Historical Prices:** `ml_training/datasets/historical_prices_3yr.csv` — **4,109 real daily OHLCV bars** (`NVDA`, `AAPL`, `TSLA`, `MSFT`, `BTC`).
* **Out-of-Sample NLP Ensemble (`model_training.ipynb` & `train_ensemble.py`):** **60% directional accuracy** and **0.642 ROC-AUC** across 40,000 stratified directional StockNet tweets (`sentiment_ensemble.pkl`).
* **3-Year Walk-Forward Strategy (`backtesting.ipynb`, 752 real trading days):** Ending Capital **$161,086.29** (**+61.09%** total return, **17.37%** annualized, **0.80 Sharpe**, **1.21 Sortino**).

### B. Automated Unit & Throughput Verification (`python3 run_tests.py`)
* **Unit Tests:** **8/8 tests passed** (`test_sentiment.py`, `test_signals.py`, `test_risk_execution.py`, `test_performance.py`).
* **Stream Throughput:** **47,000+ messages/second** verified in-memory stream processing loop (Target: `10,000+/s`).
* **Risk Guardrails:** Verified Fractional Kelly cap, daily drawdown circuit breaker trigger, and sarcasm polarity inversion.

---

## 5. Quick Start & Verification Commands

```bash
# 1. Run automated unit tests & backtest validation
python3 run_tests.py

# 2. Train & evaluate real ML ensemble on StockNet corpus
python3 ml_training/scripts/train_ensemble.py
python3 ml_training/scripts/evaluate_model.py

# 3. Execute all 3 Jupyter notebooks end-to-end
jupyter nbconvert --to notebook --execute --inplace ml_training/notebooks/*.ipynb

# 4. Launch interactive 90-Asset Web Terminal
open frontend/public/index.html
```

---

## 6. Repository Management & Confidentiality
* **Strict Isolation:** Track B (`452520B`) is maintained completely standalone from Project 1 (`452520A`).
* **Private Access & Branch Hygiene:** Protected `main` release branch, automated CI workflows under `.github/workflows/`, zero committed credentials (configure keys via local `.env` from `.env.example`), and `@ZethetaIntern` review ownership via `.github/CODEOWNERS`.
