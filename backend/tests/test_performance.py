"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Performance Tests: Real-time Message Throughput
Reference: Training Guide Pages 46-47
"""

import unittest
import time
import asyncio
from backend.streaming.stream_processor import StreamProcessor

class TestSystemPerformance(unittest.TestCase):
    def test_throughput(self):
        async def run_throughput():
            processor = StreamProcessor()

            messages = [
                {
                    'id': f"mock-msg-{i}",
                    'content': "NVDA surges higher following massive cloud AI demand! Buy calls now 🚀",
                    'platform': 'twitter'
                }
                for i in range(10000)
            ]

            start_time = time.time()
            for msg in messages:
                # Fast processing path
                cleaned = processor.preprocessor.clean(msg['content'])
                sentiment = processor.classifier.analyze_ensemble(cleaned)

            end_time = time.time()
            processing_time = end_time - start_time

            # Should process 10,000 messages in under 60 seconds
            self.assertLess(processing_time, 60.0)

            throughput = len(messages) / max(0.001, processing_time)
            print(f"\\nVerified Throughput: {throughput:.2f} messages/second (Time: {processing_time:.2f}s)")

        asyncio.run(run_throughput())

if __name__ == '__main__':
    unittest.main()
