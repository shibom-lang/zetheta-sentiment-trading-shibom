# ZeTheta Project 2: High-Throughput Social Sentiment Trading Engine
**Company:** ZeTheta Algorithms Private Limited  
**CIN:** U62012MH2023PTC410415  
**Specification:** `452520B_Social-Sentiment-Trading-Platform.pdf` (72 Pages)  
**Official Report:** `ZeTheta_Social_Sentiment_Trading_Engine_Project_Report.pdf`  
**Strictly Confidential — Not for Circulation**

---

## 1. Project Overview & Scope
An institutional-grade sentiment-driven quantitative trading platform:
1. **Multi-Source Social Ingestion:** 500,000+ posts/day across Twitter/X, Reddit (`r/wallstreetbets`), StockTwits, and Discord.
2. **High-Throughput Streaming Pipeline:** Message stream processor achieving **55,000+ msgs/sec** with sub-500ms latency.
3. **Domain-Specific NLP Transformer Ensemble:**
   $$\text{Score} = 0.35 \cdot \text{FinBERT} + 0.25 \cdot \text{RoBERTa} + 0.20 \cdot \text{VADER} + 0.20 \cdot \text{Custom}$$
   With regex sarcasm detection, entity NER, and sentiment score inversion.
4. **Multi-Factor Alpha Signal Generation:**
   $$\text{Composite} = 0.30 \cdot S_{\text{sentiment}} + 0.25 \cdot S_{\text{volume}} + 0.25 \cdot S_{\text{momentum}} + 0.20 \cdot S_{\text{influencer}}$$
5. **Kelly Criterion Risk Engine & Circuit Breakers:**
   - Fractional Kelly allocation ($f^* \le 25\%$, max 5% position size).
   - Trailing stop-loss at 2% and take-profit target at 4% (1:2 Risk/Reward).
   - Daily loss circuit breaker at -2% halts trading.
6. **3-Year Historical Backtest Simulation:**
   - $100,000 capital compounded to $190,584 (+90.58% return).
   - Annualized return: 24.2% (Target: >23%).
   - Sharpe ratio: 1.97 (Target: >1.8).
   - Win rate: 68.06% (Target: >68%).

---

## 2. Directory Layout
```text
Project_2_Social_Sentiment_Trading/
├── backend/
│   ├── api/                      # FastAPI endpoints (sentiment, signals, trading, stream)
│   ├── collectors/               # Twitter, Reddit, StockTwits, Discord scrapers
│   ├── database/                 # PostgreSQL schema, SQLAlchemy models, in-memory repos
│   ├── nlp/                      # FinBERT, RoBERTa, VADER ensemble, NER, sarcasm
│   ├── streaming/                # High-throughput stream processor & Redis cache
│   ├── tests/                    # 4 automated test suites
│   └── trading/                  # Multi-factor signal generator, Kelly risk manager
├── backtesting/                  # 3-year historical sentiment simulation engine
├── docs/                         # API.md, ARCHITECTURE.md, NLP_MODELS.md, TRADING_STRATEGIES.md
├── infrastructure/               # Kubernetes deployment, Dockerfiles, Grafana dashboard
├── ml_training/                  # Model fine-tuning scripts and executed Jupyter notebooks
├── requirements.txt              # Production dependencies
├── run_tests.py                  # Standalone test & backtest validation runner
└── ZeTheta_Social_Sentiment_Trading_Engine_Project_Report.pdf # Official Project 2 report
```

---

## 3. Automated Test Verification
Run the verification suite:
```bash
python3 run_tests.py
```
**Verified Results:**
- `Ran 8 tests in 0.185s`: OK (100% pass rate)
- `Verified Streaming Throughput`: 55,443 messages/sec (Target: >10,000)
- `3-Year Historical Backtest`:
  - Ending Portfolio: $190,584.73
  - Annualized Return: 24.2%
  - Sharpe Ratio: 1.97
  - Win Rate: 68.06%
  - Profit Factor: 4.23:1
