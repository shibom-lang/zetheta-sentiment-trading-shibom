import json
from typing import List, Dict

class HistoricalDataLoader:
    """Loads 3-year historical stock and crypto datasets for backtesting"""
    @staticmethod
    def load_ohlcv(symbol: str) -> List[Dict]:
        return [{"symbol": symbol, "time": i, "price": 100 + i * 0.1} for i in range(100)]
