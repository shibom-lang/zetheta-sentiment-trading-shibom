"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Risk Management Engine: Kelly Criterion & Multi-Layer Circuit Breakers
Reference: Training Guide Part 5 & Phase 4 (Pages 3, 38-40)
"""

from typing import Dict, Any, List

class RiskManager:
    def __init__(
        self,
        max_daily_loss: float = 0.02, # 2% daily loss limit
        max_positions: int = 10,
        max_correlation: float = 0.70,
        vix_threshold: float = 30.0
    ):
        self.max_daily_loss = max_daily_loss
        self.max_positions = max_positions
        self.max_correlation = max_correlation
        self.vix_threshold = vix_threshold
        self.daily_trades: List[Dict[str, Any]] = []
        self.open_positions: Dict[str, Dict[str, Any]] = {}

    def calculate_position_size(self, signal: Dict[str, Any], account_value: float = 100000.0) -> float:
        """
        Kelly Criterion-based Position Sizing
        f* = (p*W - (1-p)*L) / W
        """
        # Base position size (2% of portfolio)
        base_size = account_value * 0.02

        # Adjust for signal strength and confidence
        size_multiplier = signal.get('strength', 0.5) * signal.get('confidence', 0.7)

        # Historical parameters
        win_rate = 0.55
        avg_win = 0.015
        avg_loss = 0.010

        kelly_fraction = (win_rate * avg_win - (1 - win_rate) * avg_loss) / avg_win
        kelly_fraction = max(0.05, min(kelly_fraction, 0.25)) # Capped at 25%

        position_size = base_size * size_multiplier * (kelly_fraction / 0.25)

        # Hard ceiling at 5% of account
        max_position = account_value * 0.05
        return float(min(position_size, max_position))

    async def validate_trade(
        self,
        signal: Dict[str, Any],
        current_vix: float = 18.5,
        portfolio_daily_pnl_pct: float = 0.0
    ) -> bool:
        """
        Multi-Layer Pre-Trade Risk Validations
        """
        # 1. Market Volatility Circuit Breaker (VIX > 30)
        if current_vix > self.vix_threshold:
            return False

        # 2. Maximum Daily Loss Limit (-2%)
        if portfolio_daily_pnl_pct <= -self.max_daily_loss:
            return False

        # 3. Maximum Open Positions (<= 10)
        if len(self.open_positions) >= self.max_positions:
            return False

        # 4. Signal Confidence Quality Filter (>= 0.60)
        if signal.get('confidence', 0.0) < 0.60:
            return False

        # 5. Asset Correlation Check
        symbol = signal.get('symbol', '')
        if await self.check_correlation(symbol):
            return False

        return True

    async def check_correlation(self, symbol: str) -> bool:
        """
        Verify portfolio concentration in correlated pairs
        """
        crypto_group = {'BTC', 'ETH', 'SOL', 'DOGE'}
        tech_group = {'AAPL', 'MSFT', 'NVDA', 'GOOGL'}

        if symbol in crypto_group:
            existing_crypto = sum(1 for s in self.open_positions if s in crypto_group)
            if existing_crypto >= 2:
                return True

        if symbol in tech_group:
            existing_tech = sum(1 for s in self.open_positions if s in tech_group)
            if existing_tech >= 3:
                return True

        return False
