"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Unit Tests: Risk Controls, Kelly Sizing & Execution
Reference: Training Guide Part 5 (Pages 38-40)
"""

import unittest
import asyncio
from backend.trading.risk_manager import RiskManager
from backend.trading.executor import TradingEngine

class TestRiskAndExecution(unittest.TestCase):
    def setUp(self):
        self.risk_manager = RiskManager()
        self.engine = TradingEngine(initial_capital=100000.0)

    def test_kelly_position_sizing(self):
        signal = {'symbol': 'AAPL', 'action': 'BUY', 'strength': 0.85, 'confidence': 0.90}
        pos_size = self.risk_manager.calculate_position_size(signal, 100000.0)

        # Must be bounded within 2% to 5% max cap
        self.assertGreater(pos_size, 0)
        self.assertLessEqual(pos_size, 5000.0)

    def test_daily_loss_circuit_breaker(self):
        async def run_check():
            signal = {'symbol': 'AAPL', 'action': 'BUY', 'strength': 0.85, 'confidence': 0.90}

            # Normal condition
            valid = await self.risk_manager.validate_trade(signal, current_vix=18.0, portfolio_daily_pnl_pct=0.0)
            self.assertTrue(valid)

            # Breached -2% loss limit
            tripped = await self.risk_manager.validate_trade(signal, current_vix=18.0, portfolio_daily_pnl_pct=-0.025)
            self.assertFalse(tripped)

            # Breached VIX threshold > 30
            vix_tripped = await self.risk_manager.validate_trade(signal, current_vix=32.5, portfolio_daily_pnl_pct=0.0)
            self.assertFalse(vix_tripped)

        asyncio.run(run_check())

    def test_trade_execution_and_positions(self):
        async def run_exec():
            signal = {'symbol': 'AAPL', 'action': 'BUY', 'strength': 0.85, 'confidence': 0.90}
            order = await self.engine.execute_signal(signal, current_price=180.0)

            self.assertIsNotNone(order)
            self.assertEqual(order['symbol'], 'AAPL')
            self.assertEqual(order['action'], 'BUY')
            self.assertIn('stop_loss', order)
            self.assertIn('take_profit', order)
            self.assertGreater(self.engine.get_position('AAPL'), 0)

        asyncio.run(run_exec())

if __name__ == '__main__':
    unittest.main()
