"""Dry-run bot runner for predicted.gg low-vol BTC+ETH strategy.

Out-of-scope guard: strictly simulation/dry-run only. No live orders and no secrets.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping, Sequence

from strategy import ASSETS, SignalDecision, signal


@dataclass
class PredictedLowVolBot:
    """Stateless dry-run evaluator for BTC and ETH hourly close series."""

    dry_run: bool = True
    daily_pnl_pct: float = 0.0
    history: list[SignalDecision] = field(default_factory=list)

    def __post_init__(self) -> None:
        if not self.dry_run:
            raise RuntimeError("Live trading is disabled; dry_run must remain True.")

    def evaluate_all(
        self,
        price_map: Mapping[str, Sequence[float]],
        daily_pnl_pct: float | None = None,
    ) -> dict[str, SignalDecision]:
        """Evaluate signals for all supported assets without placing any orders."""
        pnl = self.daily_pnl_pct if daily_pnl_pct is None else daily_pnl_pct
        decisions: dict[str, SignalDecision] = {}

        for asset in ASSETS:
            closes = price_map.get(asset)
            if closes is None:
                continue
            decision = signal(asset=asset, closes=closes, daily_pnl_pct=pnl)
            decisions[asset] = decision
            self.history.append(decision)

        return decisions
