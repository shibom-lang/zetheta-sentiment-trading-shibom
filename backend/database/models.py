"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation
"""

import uuid
from datetime import datetime
from sqlalchemy import (
    Column, String, Text, Integer, Float, Boolean, DateTime, ForeignKey, Index
)
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class SocialPost(Base):
    __tablename__ = 'social_posts'

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    platform = Column(String(20), nullable=False)
    post_id = Column(String(100), unique=True, nullable=False)
    author = Column(String(100))
    content = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    collected_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    engagement_score = Column(Integer, default=0)
    is_verified = Column(Boolean, default=False)
    metadata_json = Column("metadata", JSONB, default=dict)

    sentiments = relationship("SentimentAnalysis", back_populates="post", cascade="all, delete-orphan")
    entities = relationship("ExtractedEntity", back_populates="post", cascade="all, delete-orphan")


class SentimentAnalysis(Base):
    __tablename__ = 'sentiment_analysis'

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    post_id = Column(UUID(as_uuid=True), ForeignKey('social_posts.id', ondelete='CASCADE'))
    sentiment_score = Column(Float, nullable=False)
    sentiment_label = Column(String(20), nullable=False) # positive, negative, neutral
    confidence = Column(Float, default=1.0)
    model_version = Column(String(20), default='ensemble_v1')
    processing_time_ms = Column(Integer, default=0)
    analyzed_at = Column(DateTime(timezone=True), default=datetime.utcnow)

    post = relationship("SocialPost", back_populates="sentiments")


class ExtractedEntity(Base):
    __tablename__ = 'extracted_entities'

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    post_id = Column(UUID(as_uuid=True), ForeignKey('social_posts.id', ondelete='CASCADE'))
    entity_type = Column(String(20), nullable=False) # TICKER, CRYPTO, COMPANY
    entity_value = Column(String(50), nullable=False) # e.g. AAPL, TSLA
    confidence = Column(Float, default=1.0)
    context = Column(Text)
    sentiment_score = Column(Float, default=0.0)

    post = relationship("SocialPost", back_populates="entities")


class TradingSignal(Base):
    __tablename__ = 'trading_signals'

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    symbol = Column(String(10), nullable=False)
    signal_type = Column(String(20), nullable=False) # momentum, contrarian, volume_spike
    direction = Column(String(10), nullable=False) # BUY, SELL
    strength = Column(Float, nullable=False) # 0.0 to 1.0
    sentiment_score = Column(Float, nullable=False) # -1.0 to 1.0
    social_volume = Column(Integer, default=0)
    confidence = Column(Float, nullable=False)
    generated_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    expires_at = Column(DateTime(timezone=True))

    trades = relationship("Trade", back_populates="signal")


class Trade(Base):
    __tablename__ = 'trades'

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    signal_id = Column(UUID(as_uuid=True), ForeignKey('trading_signals.id', ondelete='SET NULL'))
    symbol = Column(String(10), nullable=False)
    action = Column(String(10), nullable=False) # BUY, SELL
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)
    executed_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    pnl = Column(Float, default=0.0)
    status = Column(String(20), default='FILLED')

    signal = relationship("TradingSignal", back_populates="trades")


class Influencer(Base):
    __tablename__ = 'influencers'

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    platform = Column(String(20), nullable=False)
    username = Column(String(100), unique=True, nullable=False)
    follower_count = Column(Integer, default=0)
    accuracy_score = Column(Float, default=0.5)
    influence_score = Column(Float, default=0.5)
    last_updated = Column(DateTime(timezone=True), default=datetime.utcnow)
