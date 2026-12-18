import unittest
from backtesting.data_loader import HistoricalDataLoader


class TestHistoricalDataLoader(unittest.TestCase):
    def test_load_ohlcv_real_csv(self):
        rows = HistoricalDataLoader.load_ohlcv("NVDA")
        self.assertGreater(len(rows), 500)
        self.assertIn("close", rows[0])
        self.assertIn("volume", rows[0])

    def test_load_stocknet_tweets_real_csv(self):
        tweets = HistoricalDataLoader.load_stocknet_tweets("GOOG", limit=10)
        self.assertEqual(len(tweets), 10)
        self.assertEqual(tweets[0]["ticker"], "GOOG")
