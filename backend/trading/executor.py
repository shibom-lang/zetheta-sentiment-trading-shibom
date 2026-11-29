"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Trading Engine: Execution & Position Lifecycle Manager
Reference: Training Guide Section 2.5 & Phase 4 (Pages 37-40)
"""

import uuid
from datetime import datetime
from typing import Dict, Any, Optional
from backend.trading.risk_manager import RiskManager
from backend.database.queries import db_instance

class TradingEngine:
    def __init__(self, initial_capital: float = 100000.0):
        self.account_value = initial_capital
        self.risk_manager = RiskManager()
        self.positions: Dict[str, Dict[str, Any]] = {}
        self.trade_history: list = []

    def get_account_value(self) -> float:
        return self.account_value

    def get_position(self, symbol: str) -> float:
        if symbol in self.positions:
            pos = self.positions[symbol]
            return pos['quantity'] if pos['side'] == 'BUY' else -pos['quantity']
        return 0.0

    async def execute_signal(self, signal: Dict[str, Any], current_price: float) -> Optional[Dict[str, Any]]:
        """
        Execute trading signal with comprehensive pre-trade risk validation
        """
        symbol = signal['symbol']
        action = signal['action']

        # 1. Pre-trade risk validation
        is_valid = await self.risk_manager.validate_trade(signal)
        if not is_valid:
            return None

        # 2. Position sizing via Kelly Criterion
        position_usd = self.risk_manager.calculate_position_size(signal, self.account_value)
        quantity = max(1, int(position_usd / current_price))

        # 3. Execution logic
        current_qty = self.get_position(symbol)

        if action == 'BUY':
            stop_loss = round(current_price * 0.98, 2)     # 2% stop-loss
            take_profit = round(current_price * 1.04, 2)   # 4% take-profit (1:2 ratio)

            order = {
                'order_id': str(uuid.uuid4()),
                'symbol': symbol,
                'action': 'BUY',
                'quantity': quantity,
                'price': current_price,
                'stop_loss': stop_loss,
                'take_profit': take_profit,
                'executed_at': datetime.utcnow().isoformat(),
                'status': 'FILLED'
            }

            self.positions[symbol] = {
                'symbol': symbol,
                'side': 'BUY',
                'quantity': quantity,
                'entry_price': current_price,
                'current_price': current_price,
                'stop_loss': stop_loss,
                'take_profit': take_profit,
                'unrealized_pnl': 0.0
            }

            self.risk_manager.open_positions[symbol] = self.positions[symbol]
            self.trade_history.append(order)
            db_instance.record_trade(order)
            return order

        elif action == 'SELL':
            if symbol in self.positions:
                pos = self.positions[symbol]
                pnl = round((current_price - pos['entry_price']) * pos['quantity'], 2)
                self.account_value += pnl

                order = {
                    'order_id': str(uuid.uuid4()),
                    'symbol': symbol,
                    'action': 'SELL',
                    'quantity': pos['quantity'],
                    'price': current_price,
                    'pnl': pnl,
                    'executed_at': datetime.utcnow().isoformat(),
                    'status': 'CLOSED'
                }

                del self.positions[symbol]
                if symbol in self.risk_manager.open_positions:
                    del self.risk_manager.open_positions[symbol]

                self.trade_history.append(order)
                db_instance.record_trade(order)
                return order

        return None
