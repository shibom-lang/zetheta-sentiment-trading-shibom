# ZeTheta Sentiment Trading Platform — Curated Datasets

## 1. `stocknet_financial_tweets.csv`
* **Source:** Official StockNet Benchmark Corpus ([yumoxu/stocknet-dataset](https://github.com/yumoxu/stocknet-dataset)), referenced on Page 11 of `452520B_Social-Sentiment-Trading-Platform.pdf`.
* **Size:** 18.04 MB
* **Record Count:** 119,844 real financial tweets across 87 S&P 500 / Nasdaq tickers (`AAPL`, `AMZN`, `TSLA`, `MSFT`, `BAC`, `BA`, etc.).
* **Columns:** `date`, `ticker`, `platform`, `text`, `followers`, `retweets`, `favorites`, `next_day_return`, `label` (`bullish`, `bearish`, `neutral`).

## 2. `historical_prices_3yr.csv`
* **Source:** Yahoo Finance v8 Market History API (`query1.finance.yahoo.com/v8/finance/chart/`), referenced on Page 10 of the specification.
* **Record Count:** 4,109 real daily OHLCV market bars spanning 3 years (`NVDA`, `AAPL`, `TSLA`, `MSFT`, `BTC`).
* **Columns:** `Date`, `Symbol`, `Open`, `High`, `Low`, `Close`, `Volume`.
