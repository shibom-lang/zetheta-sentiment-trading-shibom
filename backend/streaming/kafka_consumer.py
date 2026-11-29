import json
import logging
from typing import AsyncGenerator, Dict, Any

logger = logging.getLogger("KafkaConsumer")

class KafkaMessageConsumer:
    """
    Simulated & Live Apache Kafka consumer for social media stream
    """
    def __init__(self, topic: str = "social-media-stream", bootstrap_servers: str = "localhost:9092"):
        self.topic = topic
        self.bootstrap_servers = bootstrap_servers

    async def consume_messages(self) -> AsyncGenerator[Dict[str, Any], None]:
        # Connects to Kafka consumer topic or yields from buffered memory stream
        yield {"topic": self.topic, "status": "connected"}
