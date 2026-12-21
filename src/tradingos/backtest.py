"""Small, deterministic close-signal/next-open-fill backtest reference engine.

A strategy returns a target signed quantity after observing a completed bar.
The target is filled at the next bar's open, avoiding same-bar look-ahead.
This intentionally omits portfolio margin, corporate actions and options
contract mechanics; it is a teaching/validation baseline, not production OMS.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Protocol, Sequence


@dataclass(frozen=True)
class Bar:
    timestamp: str
    open: float
    high: float
    low: float
    close: float

    def __post_init__(self) -> None:
        prices = (self.open, self.high, self.low, self.close)
        if not self.timestamp or not all(isfinite(p) and p > 0 for p in prices):
            raise ValueError("bar requires a timestamp and finite positive OHLC prices")
        if self.high < max(self.open, self.close, self.low):
            raise ValueError("high must be >= open, close, and low")
        if self.low > min(self.open, self.close, self.high):
            raise ValueError("low must be <= open, close, and high")


class TargetQuantityStrategy(Protocol):
    def target_quantity(self, history: Sequence[Bar]) -> float:
        """Return desired signed units using only bars in history (ending at latest close)."""


@dataclass(frozen=True)
class BacktestResult:
    initial_cash: float
    final_equity: float
    total_return: float
    max_drawdown: float
    trades: int
    fees_paid: float
    equity_curve: tuple[float, ...]


def run_backtest(
    bars: Sequence[Bar],
    strategy: TargetQuantityStrategy,
    *,
    initial_cash: float = 100_000.0,
    fee_bps: float = 1.0,
    slippage_bps: float = 2.0,
) -> BacktestResult:
    """Run a long/short target-quantity strategy with next-open fills.

    Fees and slippage are charged on traded notional. On final bar, any open
    position is liquidated at its close. No leverage/margin model is implied.
    """
    if len(bars) < 2:
        raise ValueError("at least two bars are required")
    if initial_cash <= 0 or not isfinite(initial_cash):
        raise ValueError("initial_cash must be finite and positive")
    if fee_bps < 0 or slippage_bps < 0:
        raise ValueError("fee_bps and slippage_bps cannot be negative")
    cash = initial_cash
    quantity = 0.0
    fees_paid = 0.0
    trades = 0
    equity_curve: list[float] = [initial_cash]

    def execute(target: float, reference_price: float) -> None:
        nonlocal cash, quantity, fees_paid, trades
        if not isfinite(target):
            raise ValueError("strategy target quantity must be finite")
        delta = target - quantity
        if delta == 0:
            return
        direction = 1.0 if delta > 0 else -1.0
        fill = reference_price * (1.0 + direction * slippage_bps / 10_000.0)
        notional = abs(delta * fill)
        fee = notional * fee_bps / 10_000.0
        cash -= delta * fill + fee
        fees_paid += fee
        quantity = target
        trades += 1

    for index in range(len(bars) - 1):
        desired = strategy.target_quantity(tuple(bars[: index + 1]))
        execute(desired, bars[index + 1].open)
        equity_curve.append(cash + quantity * bars[index + 1].open)

    execute(0.0, bars[-1].close)
    final_equity = cash
    equity_curve.append(final_equity)
    peak = equity_curve[0]
    drawdown = 0.0
    for equity in equity_curve:
        peak = max(peak, equity)
        drawdown = max(drawdown, (peak - equity) / peak)
    return BacktestResult(
        initial_cash=initial_cash,
        final_equity=final_equity,
        total_return=(final_equity / initial_cash) - 1.0,
        max_drawdown=drawdown,
        trades=trades,
        fees_paid=fees_paid,
        equity_curve=tuple(equity_curve),
    )
