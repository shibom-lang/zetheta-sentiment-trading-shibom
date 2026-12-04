"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Historical Market & StockNet Data Loader
Loads verified CSV archives from ml_training/datasets/.
"""

import os
import csv
from typing import List, Dict

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATASETS_DIR = os.path.join(ROOT_DIR, "ml_training", "datasets")


class HistoricalDataLoader:
    """Loads 3-year real Yahoo Finance OHLCV prices & StockNet social tweets."""

    @staticmethod
    def load_ohlcv(symbol: str = None) -> List[Dict]:
        path = os.path.join(DATASETS_DIR, "historical_prices_3yr.csv")
        if not os.path.exists(path):
            raise FileNotFoundError(f"Market prices CSV not found: {path}")

        rows = []
        with open(path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if symbol is None or row["Symbol"] == symbol.upper():
                    rows.append({
                        "date": row["Date"],
                        "symbol": row["Symbol"],
                        "open": float(row["Open"]),
                        "high": float(row["High"]),
                        "low": float(row["Low"]),
                        "close": float(row["Close"]),
                        "volume": int(float(row["Volume"])),
                    })
        return rows

    @staticmethod
    def load_stocknet_tweets(ticker: str = None, limit: int = 1000) -> List[Dict]:
        path = os.path.join(DATASETS_DIR, "stocknet_financial_tweets.csv")
        if not os.path.exists(path):
            raise FileNotFoundError(f"StockNet tweets CSV not found: {path}")

        rows = []
        with open(path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if ticker is None or row["ticker"] == ticker.upper():
                    rows.append(row)
                    if len(rows) >= limit:
                        break
        return rows
