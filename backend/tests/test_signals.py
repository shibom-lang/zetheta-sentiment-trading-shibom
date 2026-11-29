"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Integration Tests: Composite Signal Generation
Reference: Training Guide Page 46
"""

import unittest
import asyncio
from backend.trading.signal_generator import AdvancedSignalGenerator

class TestSignalGeneration(unittest.TestCase):
    def test_signal_generation_flow(self):
        async def run_flow():
            generator = AdvancedSignalGenerator(signal_threshold=0.40)
            signals = []

            # Stream consecutive bullish signals with volume expansion
            for i in range(15):
                score = 0.50 + (i * 0.03)
                vol = 1000 + (i * 200)
                sig = await generator.generate_composite_signal('AAPL', {'score': score, 'volume': vol})
                if sig:
                    signals.append(sig)

            self.assertGreater(len(signals), 0)
            self.assertIn('action', signals[0])
            self.assertIn('confidence', signals[0])
            self.assertIn(signals[0]['action'], ['BUY', 'SELL'])

        asyncio.run(run_flow())

if __name__ == '__main__':
    unittest.main()
