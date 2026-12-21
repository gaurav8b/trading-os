import pytest

from tradingos.risk import gross_exposure, max_drawdown, position_size


def test_position_size_rounds_down_to_whole_lots():
    assert position_size(
        equity=100_000, risk_fraction=0.01, entry_price=200,
        stop_price=190, lot_size=25
    ) == 100


def test_position_size_returns_zero_when_budget_too_small():
    assert position_size(
        equity=1_000, risk_fraction=0.01, entry_price=200,
        stop_price=190, lot_size=25
    ) == 0


def test_position_size_rejects_equal_entry_and_stop():
    with pytest.raises(ValueError):
        position_size(equity=10_000, risk_fraction=0.01, entry_price=100, stop_price=100)


def test_max_drawdown():
    assert max_drawdown([100, 120, 90, 110]) == pytest.approx(0.25)


def test_gross_exposure_uses_absolute_quantity():
    assert gross_exposure([(10, 100), (-2, 50)]) == 1_100
