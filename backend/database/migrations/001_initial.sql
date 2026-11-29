-- ZeTheta Sentiment Trading Platform Migration 001
CREATE TABLE IF NOT EXISTS social_posts (
    id VARCHAR(64) PRIMARY KEY,
    platform VARCHAR(32) NOT NULL,
    ticker VARCHAR(16) NOT NULL,
    content TEXT,
    sentiment_score FLOAT NOT NULL,
    sentiment_label VARCHAR(16) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS trading_signals (
    id VARCHAR(64) PRIMARY KEY,
    ticker VARCHAR(16) NOT NULL,
    direction VARCHAR(8) NOT NULL,
    signal_score FLOAT NOT NULL,
    kelly_fraction FLOAT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
