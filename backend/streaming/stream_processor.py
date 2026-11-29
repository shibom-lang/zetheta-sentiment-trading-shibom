"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

Streaming Layer: Real-Time Stream Processor
Reference: Training Guide Section 2.6 (Pages 25-26, 46)
"""

import json
import time
from typing import Dict, Any, Optional

from backend.nlp.preprocessing import TextPreprocessor
from backend.nlp.entity_extractor import EntityRecognizer
from backend.nlp.sentiment_classifier import AdvancedSentimentAnalyzer
from backend.trading.signal_generator import AdvancedSignalGenerator
from backend.streaming.redis_cache import redis_cache
from backend.database.queries import db_instance

class StreamProcessor:
    def __init__(self):
        self.preprocessor = TextPreprocessor()
        self.ner = EntityRecognizer()
        self.classifier = AdvancedSentimentAnalyzer()
        self.signal_generator = AdvancedSignalGenerator()
        self.redis_client = redis_cache

    async def process_post(self, post_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Complete NLP & Sentiment Pipeline for a single social post
        """
        raw_content = post_data.get('content', '')
        cleaned_text = self.preprocessor.clean(raw_content)

        # Entity extraction
        entities = await self.ner.extract_entities(cleaned_text)

        # Sentiment analysis
        sentiment = self.classifier.analyze_ensemble(cleaned_text)

        # Record in database
        post_id = db_instance.insert_post(post_data)
        db_instance.insert_sentiment(post_id, sentiment)

        return {
            'post_id': post_id,
            'entities': entities,
            'sentiment': sentiment,
            'cleaned_text': cleaned_text
        }

    async def process_message(self, post_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Main streaming execution pipeline for incoming social event
        """
        try:
            result = await self.process_post(post_data)
            symbol = result['entities'].get('ticker')

            if symbol:
                # Update Redis real-time cache
                self.redis_client.zadd(
                    f"sentiment:{symbol}",
                    {json.dumps(result['sentiment']): time.time()}
                )
                self.redis_client.expire(f"sentiment:{symbol}", 3600)
                self.redis_client.hincrby(f"volume:{symbol}", "count", 1)
                self.redis_client.expire(f"volume:{symbol}", 300)

                # Generate signals
                signal = await self.signal_generator.generate_composite_signal(
                    symbol,
                    {
                        'sentiment_score': result['sentiment']['score'],
                        'social_volume': self.redis_client.get_volume_count(symbol) + 100
                    }
                )

                if signal:
                    db_instance.record_signal(signal)
                    return signal

            return None
        except Exception as e:
            return None
