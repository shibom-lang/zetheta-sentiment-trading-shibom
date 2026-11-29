"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Unit Tests: Sentiment Analysis & Sarcasm
Reference: Training Guide Page 45
"""

import unittest
from backend.nlp.sentiment_classifier import AdvancedSentimentAnalyzer

class TestSentimentAnalysis(unittest.TestCase):
    def setUp(self):
        self.analyzer = AdvancedSentimentAnalyzer()

    def test_positive_sentiment(self):
        text = "AAPL is breaking out! Strong buy signal, this is going to the moon!"
        result = self.analyzer.analyze_ensemble(text)

        self.assertGreater(result['score'], 0.5)
        self.assertGreater(result['confidence'], 0.6)
        self.assertEqual(result['label'], 'positive')

    def test_negative_sentiment(self):
        text = "Market crash incoming, sell everything. This is going to zero."
        result = self.analyzer.analyze_ensemble(text)

        self.assertLess(result['score'], -0.5)
        self.assertEqual(result['label'], 'negative')

    def test_sarcasm_detection(self):
        text = "Yeah right, TSLA $10000 tomorrow... sure buddy"
        sarcasm = self.analyzer.detect_sarcasm(text)

        self.assertTrue(sarcasm)

if __name__ == '__main__':
    unittest.main()
