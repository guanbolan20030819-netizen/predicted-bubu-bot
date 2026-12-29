"""Low-volatility EMA48/168 trend strategy for BTC and ETH (dry-run only)."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Sequence

ASSETS = ("BTC", "ETH")
FAST_EMA_PERIOD = 48
SLOW_EMA_PERIOD = 168
LEVERAGE_PER_COIN = 0.15
DAILY_TAKE_PROFIT = 0.02   # +2.0%
DAILY_STOP_LOSS = -0.01    # -1.0%


@dataclass(frozen=True)
class SignalDecision:
    asset: str
    action: str  # "LONG" or "FLAT"
    target_leverage: float
    fast_ema: float | None
    slow_ema: float | None
    reason: str


def compute_ema(prices: Sequence[float], period: int) -> float:
    """Return the final EMA value over `prices` using standard smoothing."""
    if period <= 0:
        raise ValueError("period must be positive")
    if len(prices) < period:
        raise ValueError(f"need at least {period} prices, got {len(prices)}")
    if any(not math.isfinite(p) or p <= 0.0 for p in prices):
        raise ValueError("all prices must be finite and positive")

    alpha = 2.0 / (period + 1)
    ema_val = sum(prices[:period]) / period
    for price in prices[period:]:
        ema_val = alpha * price + (1.0 - alpha) * ema_val
    return ema_val


def signal(
    asset: str,
    closes: Sequence[float],
    daily_pnl_pct: float = 0.0,
) -> SignalDecision:
    """Compute a low-vol EMA48/168 position signal for a single coin."""
    symbol = asset.upper()
    if symbol not in ASSETS:
        raise ValueError(f"unsupported asset: {asset}")
    if not math.isfinite(daily_pnl_pct):
        raise ValueError("daily_pnl_pct must be finite")

    has_history = len(closes) >= SLOW_EMA_PERIOD
    fast = compute_ema(closes, FAST_EMA_PERIOD) if has_history else None
    slow = compute_ema(closes, SLOW_EMA_PERIOD) if has_history else None

    if daily_pnl_pct >= DAILY_TAKE_PROFIT:
        return SignalDecision(
            asset=symbol,
            action="FLAT",
            target_leverage=0.0,
            fast_ema=fast,
            slow_ema=slow,
            reason="daily take-profit (+2%) reached",
        )

    if daily_pnl_pct <= DAILY_STOP_LOSS:
        return SignalDecision(
            asset=symbol,
            action="FLAT",
            target_leverage=0.0,
            fast_ema=fast,
            slow_ema=slow,
            reason="daily stop-loss (-1%) reached",
        )

    if not has_history or fast is None or slow is None:
        return SignalDecision(
            asset=symbol,
            action="FLAT",
            target_leverage=0.0,
            fast_ema=fast,
            slow_ema=slow,
            reason=f"insufficient history ({len(closes)}/{SLOW_EMA_PERIOD} bars)",
        )

    if fast > slow:
        return SignalDecision(
            asset=symbol,
            action="LONG",
            target_leverage=LEVERAGE_PER_COIN,
            fast_ema=fast,
            slow_ema=slow,
            reason="EMA48 above EMA168",
        )

    return SignalDecision(
        asset=symbol,
        action="FLAT",
        target_leverage=0.0,
        fast_ema=fast,
        slow_ema=slow,
        reason="EMA48 at or below EMA168",
    )
