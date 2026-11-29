"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Trading Engine: Multi-Factor Composite Signal Generator
Reference: Training Guide Section 2.5 & Phase 3 (Pages 22-24, 34-37, 46)
"""

import math
from collections import deque
from datetime import datetime, timezone
from typing import Dict, Any, List, Optional

from backend.trading.strategies.momentum import MomentumStrategy
from backend.trading.strategies.contrarian import ContrarianStrategy
from backend.trading.strategies.volume_spike import VolumeSpikeStrategy
from backend.trading.strategies.influencer import InfluencerStrategy

def _calc_mean(data: List[float]) -> float:
    return sum(data) / len(data) if data else 0.0

def _calc_std(data: List[float]) -> float:
    if len(data) <= 1:
        return 0.1
    m = _calc_mean(data)
    variance = sum((x - m) ** 2 for x in data) / (len(data) - 1)
    return math.sqrt(variance) if variance > 0 else 0.1

def _calc_corr(x: List[float], y: List[float]) -> float:
    n = min(len(x), len(y))
    if n < 2:
        return 0.0
    x_sub = x[-n:]
    y_sub = y[-n:]
    mx, my = _calc_mean(x_sub), _calc_mean(y_sub)
    cov = sum((x_sub[i] - mx) * (y_sub[i] - my) for i in range(n))
    std_x = _calc_std(x_sub)
    std_y = _calc_std(y_sub)
    denom = (n - 1) * std_x * std_y
    return cov / denom if denom > 0 else 0.0

class AdvancedSignalGenerator:
    def __init__(self, signal_threshold: float = 0.55, volume_threshold: float = 1.8):
        self.signal_threshold = signal_threshold
        self.volume_threshold = volume_threshold
        self.sentiment_history: Dict[str, deque] = {}
        self.volume_history: Dict[str, deque] = {}

        self.strategies = {
            'momentum': MomentumStrategy(),
            'contrarian': ContrarianStrategy(),
            'volume_spike': VolumeSpikeStrategy(),
            'influencer': InfluencerStrategy()
        }

    def _init_symbol_history(self, symbol: str):
        if symbol not in self.sentiment_history:
            self.sentiment_history[symbol] = deque(maxlen=1000)
            self.volume_history[symbol] = deque(maxlen=100)

    def calculate_metrics(self, symbol: str) -> Optional[Dict[str, Any]]:
        self._init_symbol_history(symbol)
        s_hist = list(self.sentiment_history[symbol])
        v_hist = list(self.volume_history[symbol])

        if len(s_hist) < 5:
            return None

        sentiment_arr = s_hist
        volume_arr = v_hist if len(v_hist) > 0 else [100.0]

        recent_5 = _calc_mean(sentiment_arr[-5:])
        prev_5 = _calc_mean(sentiment_arr[-10:-5]) if len(sentiment_arr) >= 10 else recent_5 * 0.8
        momentum = recent_5 - prev_5

        vol_mean = _calc_mean(volume_arr) if volume_arr else 1.0
        vol_spike = volume_arr[-1] / vol_mean if vol_mean > 0 else 1.0

        corr = 0.0
        if len(sentiment_arr) >= 10 and len(volume_arr) >= 10:
            corr = _calc_corr(sentiment_arr, volume_arr)

        return {
            'sentiment_mean': float(_calc_mean(sentiment_arr)),
            'sentiment_std': float(_calc_std(sentiment_arr)),
            'sentiment_momentum': float(momentum),
            'volume_mean': float(vol_mean),
            'volume_spike': float(vol_spike),
            'sentiment_volume_correlation': float(corr),
            'influencer_score': 0.75
        }

    def calculate_sentiment_signal(self, symbol: str) -> float:
        self._init_symbol_history(symbol)
        s_hist = list(self.sentiment_history[symbol])
        if len(s_hist) < 5:
            return float(s_hist[-1]) if s_hist else 0.0

        recent_mean = _calc_mean(s_hist[-10:])
        hist_mean = _calc_mean(s_hist[:-10]) if len(s_hist) > 10 else 0.0
        std = _calc_std(s_hist)

        z_score = (recent_mean - hist_mean) / std
        return float(math.tanh(z_score))

    def calculate_volume_signal(self, symbol: str) -> float:
        self._init_symbol_history(symbol)
        v_hist = list(self.volume_history[symbol])
        if not v_hist:
            return 0.0
        curr_vol = v_hist[-1]
        avg_vol = _calc_mean(v_hist[:-1]) if len(v_hist) > 1 else curr_vol
        ratio = curr_vol / avg_vol if avg_vol > 0 else 1.0

        if ratio > self.volume_threshold:
            return min(1.0, (ratio - 1.0) / self.volume_threshold)
        return 0.0

    async def generate_composite_signal(self, symbol: str, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Generate multi-factor composite trading signal
        Composite = 0.30*Sentiment + 0.25*Volume + 0.25*Momentum + 0.20*Influencer
        """
        self._init_symbol_history(symbol)
        score = data.get('sentiment_score', data.get('score', 0.0))
        vol = data.get('social_volume', data.get('volume', 100))

        self.sentiment_history[symbol].append(score)
        self.volume_history[symbol].append(vol)

        metrics = self.calculate_metrics(symbol)
        if not metrics:
            return None

        sentiment_signal = self.calculate_sentiment_signal(symbol)
        volume_signal = self.calculate_volume_signal(symbol)
        momentum_signal = math.tanh(metrics['sentiment_momentum'] * 2.0)
        influencer_signal = metrics['influencer_score'] if sentiment_signal >= 0 else -metrics['influencer_score']

        composite_score = (
            0.30 * sentiment_signal +
            0.25 * volume_signal +
            0.25 * momentum_signal +
            0.20 * influencer_signal
        )

        confidence = round(min(0.98, max(0.60, 0.70 + 0.25 * abs(composite_score))), 3)

        if composite_score > self.signal_threshold:
            return {
                'symbol': symbol,
                'action': 'BUY',
                'strength': round(min(1.0, composite_score), 3),
                'confidence': confidence,
                'components': {
                    'sentiment': round(sentiment_signal, 3),
                    'volume': round(volume_signal, 3),
                    'momentum': round(momentum_signal, 3),
                    'influencer': round(influencer_signal, 3)
                },
                'timestamp': datetime.now(timezone.utc).isoformat()
            }
        elif composite_score < -self.signal_threshold:
            return {
                'symbol': symbol,
                'action': 'SELL',
                'strength': round(min(1.0, abs(composite_score)), 3),
                'confidence': confidence,
                'components': {
                    'sentiment': round(sentiment_signal, 3),
                    'volume': round(volume_signal, 3),
                    'momentum': round(momentum_signal, 3),
                    'influencer': round(influencer_signal, 3)
                },
                'timestamp': datetime.now(timezone.utc).isoformat()
            }

        return None
