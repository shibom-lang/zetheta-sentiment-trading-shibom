-- ==============================================================================
-- ZeTheta Algorithms Private Limited
-- CIN No. U62012MH2023PTC410415
-- Project: Social Sentiment Trading Engine
-- Strictly Private and Confidential – Not for Circulation
-- ==============================================================================

-- 1. Social media posts
CREATE TABLE IF NOT EXISTS social_posts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    platform VARCHAR(20) NOT NULL,
    post_id VARCHAR(100) UNIQUE NOT NULL,
    author VARCHAR(100),
    content TEXT,
    created_at TIMESTAMPTZ,
    collected_at TIMESTAMPTZ DEFAULT NOW(),
    engagement_score INT DEFAULT 0,
    is_verified BOOLEAN DEFAULT FALSE,
    metadata JSONB
);

-- 2. Sentiment analysis results
CREATE TABLE IF NOT EXISTS sentiment_analysis (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    post_id UUID REFERENCES social_posts(id) ON DELETE CASCADE,
    sentiment_score DECIMAL(5,2),
    sentiment_label VARCHAR(20),
    confidence DECIMAL(5,2),
    model_version VARCHAR(20),
    processing_time_ms INT,
    analyzed_at TIMESTAMPTZ DEFAULT NOW()
);

-- 3. Extracted entities (tickers, companies)
CREATE TABLE IF NOT EXISTS extracted_entities (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    post_id UUID REFERENCES social_posts(id) ON DELETE CASCADE,
    entity_type VARCHAR(20),
    entity_value VARCHAR(50),
    confidence DECIMAL(5,2),
    context TEXT,
    sentiment_score DECIMAL(5,2)
);

-- 4. Trading signals
CREATE TABLE IF NOT EXISTS trading_signals (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    symbol VARCHAR(10) NOT NULL,
    signal_type VARCHAR(20),
    direction VARCHAR(10),
    strength DECIMAL(5,2),
    sentiment_score DECIMAL(5,2),
    social_volume INT,
    confidence DECIMAL(5,2),
    generated_at TIMESTAMPTZ DEFAULT NOW(),
    expires_at TIMESTAMPTZ
);

-- 5. Executed trades
CREATE TABLE IF NOT EXISTS trades (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    signal_id UUID REFERENCES trading_signals(id) ON DELETE SET NULL,
    symbol VARCHAR(10),
    action VARCHAR(10),
    quantity INT,
    price DECIMAL(10,2),
    executed_at TIMESTAMPTZ DEFAULT NOW(),
    pnl DECIMAL(10,2) DEFAULT 0.00,
    status VARCHAR(20)
);

-- 6. Influencer tracking
CREATE TABLE IF NOT EXISTS influencers (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    platform VARCHAR(20),
    username VARCHAR(100) UNIQUE,
    follower_count INT,
    accuracy_score DECIMAL(5,2),
    influence_score DECIMAL(5,2),
    last_updated TIMESTAMPTZ DEFAULT NOW()
);

-- 7. Performance metrics
CREATE TABLE IF NOT EXISTS performance_metrics (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    strategy_name VARCHAR(50),
    period_start TIMESTAMPTZ,
    period_end TIMESTAMPTZ,
    total_trades INT,
    winning_trades INT,
    total_pnl DECIMAL(12,2),
    sharpe_ratio DECIMAL(7,3),
    max_drawdown DECIMAL(7,4),
    sentiment_accuracy DECIMAL(5,2),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- High-performance database indexes
CREATE INDEX IF NOT EXISTS idx_social_posts_platform_time ON social_posts(platform, created_at DESC);
CREATE INDEX IF NOT EXISTS idx_sentiment_post ON sentiment_analysis(post_id);
CREATE INDEX IF NOT EXISTS idx_entities_symbol ON extracted_entities(entity_value) WHERE entity_type = 'TICKER';
CREATE INDEX IF NOT EXISTS idx_signals_symbol_time ON trading_signals(symbol, generated_at DESC);
CREATE INDEX IF NOT EXISTS idx_trades_time ON trades(executed_at DESC);
