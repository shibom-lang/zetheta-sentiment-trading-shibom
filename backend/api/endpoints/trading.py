"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

API Endpoint: Trading Execution & Portfolio
Reference: Training Guide Page 54
"""

from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from backend.api.schemas import TradeExecuteRequest
from backend.trading.executor import TradingEngine
from backend.database.queries import db_instance

router = APIRouter(prefix="/trading", tags=["Trading"])
engine = TradingEngine(initial_capital=100000.0)

@router.post("/execute")
async def execute_trade(payload: TradeExecuteRequest):
    """
    Execute order following signal with Kelly Criterion sizing and risk limits
    """
    signal = {
        'symbol': payload.symbol,
        'action': payload.action,
        'strength': payload.strength,
        'confidence': payload.confidence
    }

    order = await engine.execute_signal(signal, payload.current_price)
    if not order:
        raise HTTPException(
            status_code=400,
            detail="Trade rejected by Risk Manager: circuit breaker, concentration, or low confidence."
        )
    return order

@router.get("/positions")
async def get_positions():
    """
    Get current active portfolio positions and equity
    """
    return {
        'account_value': engine.get_account_value(),
        'open_positions': engine.positions,
        'total_open': len(engine.positions)
    }

@router.get("/history")
async def get_trade_history():
    """
    Get audit history of executed trades
    """
    return db_instance.get_recent_trades(50)
