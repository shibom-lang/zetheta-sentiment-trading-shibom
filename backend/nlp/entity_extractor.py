"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

NLP Pipeline: Entity Extractor (NER for Financial Assets)
Reference: Training Guide Section 2.4 (Page 20)
"""

import re
from typing import Dict, Any, List, Optional

class EntityRecognizer:
    def __init__(self):
        # Prominent equities and crypto tickers tracked by default
        self.common_tickers = {
            'AAPL', 'MSFT', 'NVDA', 'TSLA', 'AMZN', 'GOOGL', 'META',
            'AMD', 'SPY', 'QQQ', 'GME', 'AMC', 'PLTR', 'COIN',
            'BTC', 'ETH', 'SOL', 'XRP', 'DOGE', 'BNB',
            'NIFTY', 'BANKNIFTY', 'RELIANCE', 'TCS', 'INFY', 'HDFCBANK'
        }
        self.crypto_keywords = {'bitcoin', 'ethereum', 'solana', 'doge', 'crypto'}

    async def extract_entities(self, text: str) -> Dict[str, Any]:
        """
        Extract financial tickers, cryptocurrencies, and context
        """
        found_tickers: List[str] = []

        # Find words matching uppercase symbols (e.g. AAPL, TSLA)
        words = re.findall(r'\b[A-Z]{2,6}\b', text)
        for w in words:
            if w in self.common_tickers:
                found_tickers.append(w)

        # Fallback to keyword matching
        lower_text = text.lower()
        if 'bitcoin' in lower_text or 'btc' in lower_text:
            found_tickers.append('BTC')
        if 'tesla' in lower_text:
            found_tickers.append('TSLA')
        if 'apple' in lower_text:
            found_tickers.append('AAPL')
        if 'nvidia' in lower_text:
            found_tickers.append('NVDA')

        primary_ticker = found_tickers[0] if found_tickers else 'SPY'

        return {
            'ticker': primary_ticker,
            'all_tickers': list(set(found_tickers)),
            'entity_type': 'CRYPTO' if primary_ticker in {'BTC', 'ETH', 'SOL', 'DOGE'} else 'EQUITY',
            'confidence': 0.95 if found_tickers else 0.50
        }
