"""GrandExchange schemas."""

from datetime import datetime

from pydantic import BaseModel

from .common import GEOrderSchema


class GEOrderResponseSchema(BaseModel):
    """GEOrderResponseSchema"""

    data: GEOrderSchema


class GETradingTotalsSchema(BaseModel):
    """GETradingTotalsSchema"""

    trades: int
    units: int
    gold: int


class GETradingStatsSchema(BaseModel):
    """GETradingStatsSchema"""

    trades: int
    units: int
    gold: int
    low: int | None = None
    high: int | None = None
    average: float | None = None


class GEItemStatsSchema(BaseModel):
    """GEItemStatsSchema"""

    code: str
    name: str
    type: str | None = None
    level: int | None = None
    sell_orders: int = 0
    buy_orders: int = 0
    available: int = 0
    requested: int = 0
    lowest_ask: int | None = None
    best_bid: int | None = None
    spread: int | None = None
    last_price: int | None = None
    last_trade_at: datetime | None = None
    stats_24h: GETradingStatsSchema
    stats_7d: GETradingStatsSchema
    daily_trades: list[int]


class GEStatsSchema(BaseModel):
    """GEStatsSchema"""

    updated_at: datetime
    expires_at: datetime
    listed_items: int
    sell_orders: int
    buy_orders: int
    stats_24h: GETradingTotalsSchema
    stats_7d: GETradingTotalsSchema
    items: list[GEItemStatsSchema]


class GEStatsResponseSchema(BaseModel):
    """GEStatsResponseSchema"""

    data: GEStatsSchema
