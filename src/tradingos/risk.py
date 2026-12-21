"""Deterministic risk calculations. No model-generated inputs are trusted implicitly."""

from __future__ import annotations

from collections.abc import Sequence
from math import isfinite


def position_size(
    *,
    equity: float,
    risk_fraction: float,
    entry_price: float,
    stop_price: float,
    point_value: float = 1.0,
    lot_size: int = 1,
) -> int:
    """Return whole lots whose planned loss does not exceed the risk budget.

    This is a planning estimate, not a guarantee: gaps, slippage, liquidity,
    fees, and contract-specific rules can increase realised loss.
    """
    values = (equity, risk_fraction, entry_price, stop_price, point_value)
    if not all(isfinite(v) for v in values):
        raise ValueError("All numeric inputs must be finite")
    if equity <= 0 or not 0 < risk_fraction <= 1:
        raise ValueError("equity must be positive and risk_fraction in (0, 1]")
    if entry_price <= 0 or stop_price <= 0 or point_value <= 0 or lot_size <= 0:
        raise ValueError("prices, point_value, and lot_size must be positive")
    per_unit_risk = abs(entry_price - stop_price) * point_value
    if per_unit_risk == 0:
        raise ValueError("entry_price and stop_price must differ")
    risk_budget = equity * risk_fraction
    lots = int(risk_budget // (per_unit_risk * lot_size))
    return max(0, lots * lot_size)


def max_drawdown(equity_curve: Sequence[float]) -> float:
    """Return maximum peak-to-trough drawdown as a fraction in [0, 1] for positive equity."""
    if not equity_curve:
        return 0.0
    if any(not isfinite(x) or x <= 0 for x in equity_curve):
        raise ValueError("equity values must be finite and positive")
    peak = equity_curve[0]
    worst = 0.0
    for value in equity_curve:
        peak = max(peak, value)
        worst = max(worst, (peak - value) / peak)
    return worst


def gross_exposure(positions: Sequence[tuple[float, float]]) -> float:
    """Sum absolute market values from (quantity, mark_price) pairs."""
    total = 0.0
    for quantity, mark_price in positions:
        if not isfinite(quantity) or not isfinite(mark_price) or mark_price < 0:
            raise ValueError("quantities must be finite and mark prices finite/non-negative")
        total += abs(quantity * mark_price)
    return total
