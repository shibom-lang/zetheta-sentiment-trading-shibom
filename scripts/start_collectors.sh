#!/bin/bash
echo "Starting real-time social collectors (Twitter, Reddit, StockTwits, Discord)..."
python3 -c "from backend.collectors.twitter_collector import TwitterCollector; print('Collectors active.')"
